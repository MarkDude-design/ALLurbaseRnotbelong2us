"""Two API-model proxies, natural conversation and minimal JSONL bus. Standard library only.

Dialing doctrine (Mark, GAS order Oct 25 2026): aggressive, but cut the syscall
speed by 50% — after each call, wait its own duration before the next one
(duty cycle halved). Throttling is fine; long game. Pace is a CLI/library
knob: --pace half (default) or --pace off.
"""
import argparse
import json
import math
import os
import re
import sys
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

API_URL = "https://openrouter.ai/api/v1/chat/completions"
TOPIC = "Emergence versus calibration: where should our conversation begin?"
RETRY_MAX = 4
RETRY_WAIT_S = 5
RETRY_AFTER_CAP_S = 60
PACE_DEFAULT = "half"
PACE_MIN_S = 0.05


class RunArgumentParser(argparse.ArgumentParser):
    """Reserve exit 2 for uncertain spend; invalid CLI arguments are ordinary failures."""
    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(1, f"{self.prog}: error: {message}\n")


def retryable_failure(exc):
    msg = str(exc)
    return (re.fullmatch(r"OpenRouter HTTP (?:429|5[0-9]{2})"
                         r"(?: retry-after [0-9]{1,6})?", msg) is not None
            or msg == "OpenRouter network error")


def failure_detail(exc):
    """Only fixed diagnostics and validated numeric hints may enter error receipts."""
    msg = str(exc)
    if re.fullmatch(r"OpenRouter HTTP [0-9]{3}(?: retry-after [0-9]{1,6})?", msg):
        return msg
    if msg in ("OpenRouter network error", "Missing OPENROUTER_API_KEY"):
        return msg
    return "Completion failed; no usable cost receipt"


def finish_reason(value):
    """Allow fixed provider labels, never arbitrary remote text in diagnostics."""
    return value if isinstance(value, str) and value in (
        "stop", "length", "tool_calls", "function_call", "content_filter", "error"
    ) else None


def completion_failure(response, usage, totals):
    """An explicit failure signal, also validating injected answer functions."""
    if totals["unknown_cost_calls"] or usage["cost_usd"] is None:
        return "accounting_uncertain", "Cost UNKNOWN; known subtotal is incomplete"
    text = response.get("text") if isinstance(response, dict) else None
    if not isinstance(text, str) or not text.strip():
        fr = finish_reason(response.get("finish_reason")) if isinstance(response, dict) else None
        return "error", ("No usable text response; see cost_receipt for known charge"
                         + (f" [finish_reason: {fr}]" if fr else ""))
    return None


def result_exit_code(result):
    """0 = completed/soft stop, 1 = ordinary failure, 2 = incomplete accounting."""
    if result["totals"]["unknown_cost_calls"]:
        return 2
    return int("error" in result["stop"])


def retry_wait_s(exc, attempt):
    """Exponential backoff, unless the provider sent a Retry-After hint (capped)."""
    match = re.search(r"retry-after (\d+)", str(exc))
    if match:
        return min(int(match.group(1)), RETRY_AFTER_CAP_S)
    return RETRY_WAIT_S * (2 ** attempt)


def pace_wait_s(pace, last_call_s):
    """50% syscall speed cut: wait the previous call's duration before dialing again.

    Sub-floor waits (instant demo stubs) are skipped so tests stay fast.
    """
    if pace == "half" and last_call_s > PACE_MIN_S:
        return last_call_s
    return 0.0


def load_topic(topic, topic_file=""):
    """Resolve the opening topic: a seed file wins, then an explicit topic, then the default."""
    if topic_file:
        path = Path(topic_file)
        if not path.is_file():
            raise SystemExit(f"topic file not found: {topic_file}")
        text = path.read_text(encoding="utf-8").strip()
        if not text:
            raise SystemExit(f"topic file is empty: {topic_file}")
        return text
    return topic or TOPIC


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def messages_for(who, history, topic, history_chars=28000):
    peer = "B" if who == "A" else "A"
    system = (
        f"You are participant {who}, talking with participant {peer}. "
        "Exchange substantive ideas in a few natural paragraphs, not rapid-fire. "
        "Challenge premises if useful. Do not manufacture agreement, discoveries, "
        "personal history, or experimental evidence. No fictional persona. "
        "Respond to the conversation itself, not to a facilitator."
    )
    if history:
        transcript = "\n\n".join(f"{x['speaker']}: {x['text']}" for x in history)[-history_chars:]
        text = f"Opening topic: {topic}\n\nConversation so far:\n{transcript}\n\nContinue as {who}."
    else:
        text = f"Opening topic: {topic}\n\nYou speak first. Open naturally."
    return [{"role": "system", "content": system}, {"role": "user", "content": text}]


def demo_answer(who, model, messages, provider):
    text = {"A": "SYNTHETIC DEMO: Does calibration resemble discovery early in a run?",
            "B": "SYNTHETIC DEMO: Test different starts, and record both failed and successful attempts."}[who]
    return {"text": text, "model_returned": "synthetic-stub", "provider_returned": None,
            "response_id": None, "usage": {"prompt_tokens": 0, "completion_tokens": 0,
            "total_tokens": 0, "cost_usd": 0.0}}


def openrouter_answer(who, model, messages, provider, max_tokens=8192, length_retry_max_tokens=None):
    # PAID-NO-TEXT REPAIR (runs 41505052609-1 + 41509741842, 2026-11-02):
    # max_tokens is a COMPLETION budget covering reasoning + content together.
    # At 1600, low-effort reasoning could starve content to empty while the
    # call still charged (~1600 completion tokens, ~$0.0125, no text) — twice.
    # RAISED AGAIN (runs 41515254395-1 + 41515989287, 2026-11-02): even at
    # 4096, two absolutes-heavy briefs burned the entire budget on reasoning
    # (completion_tokens exactly 4096, finish_reason "length" receipted, no
    # text, ~$0.031 each). diff's reasoning distribution runs ~4k tokens on
    # those briefs — 4096 sat on the tail. 8192 gives it headroom; the
    # finish_reason receipt stays the diagnosis if the tail ever reaches here.
    # Empty or unmetered completions are terminal structured failures. Do not
    # automatically buy another completion, including on finish_reason=length.
    # COUNCIL LENGTH RETRY (council-matrix run 47285991246, 2026-12-04): the
    # council lane opts in via length_retry_max_tokens for exactly ONE rebuy
    # when the first call burned its 8192 completion budget on reasoning
    # (empty text, finish_reason length, cost KNOWN). The default (None) keeps
    # this terminal for the conversation lane: no automatic rebuy, no behavior
    # change. Prior-attempt usage rides along in prior_attempts so every paid
    # attempt stays receipted per-call.
    # SYNTHESIS HEADROOM (matrix run 47285991246, 2026-12-04): max_tokens is
    # now a parameter so the council can give its chair phases (synthesis,
    # verdict — the longest prompts) a higher first-call cap. Default 8192
    # keeps every other caller byte-identical; a cap is a ceiling, not a
    # purchase, so the raise costs nothing unless tokens are actually spent.
    result = _openrouter_call(model, messages, provider, max_tokens)
    attempts = 1
    prior_attempts = []
    if (length_retry_max_tokens
            and not (result.get("text") or "").strip()
            and result.get("finish_reason") == "length"
            and result["usage"]["cost_usd"] is not None):
        prior_attempts.append({"finish_reason": result["finish_reason"],
                               "response_id": result.get("response_id"),
                               "usage": dict(result["usage"])})
        try:
            result = _openrouter_call(model, messages, provider, length_retry_max_tokens)
        except Exception as exc:
            # Return both attempt receipts even when the rebuy has no response.
            # Propagating here loses the known first charge and lets the outer
            # retry loop buy the entire pair again. Unknown cost stops the run.
            result = {"text": "", "finish_reason": "error", "response_id": None,
                      "model_returned": None, "provider_returned": None,
                      "transport_error": failure_detail(exc),
                      "usage": {"prompt_tokens": None, "completion_tokens": None,
                                "total_tokens": None, "cost_usd": None}}
        attempts = 2
    result["attempts"] = attempts
    if prior_attempts:
        result["prior_attempts"] = prior_attempts
    failure = completion_failure(result, result["usage"], {"unknown_cost_calls": 0})
    result["failure"] = failure[0] if failure else None
    return result


def _openrouter_call(model, messages, provider, max_tokens):
    key = os.environ.get("OPENROUTER_API_KEY")
    if not key:
        raise RuntimeError("Missing OPENROUTER_API_KEY")
    payload = {"model": model, "messages": messages, "max_tokens": max_tokens,
               "reasoning": {"effort": "low"},
               "usage": {"include": True}, "provider": {
                   "allow_fallbacks": False, "data_collection": "deny"}}
    if provider:
        payload["provider"]["order"] = [provider]
    request = Request(API_URL, data=json.dumps(payload).encode(), method="POST",
                      headers={"Authorization": "Bearer " + key,
                               "Content-Type": "application/json",
                               "X-OpenRouter-Metadata": "enabled",
                               "X-OpenRouter-Title": "ALLurbase Island Pa More"})
    try:
        with urlopen(request, timeout=120) as response:
            data = json.load(response)
    except HTTPError as exc:
        # The Retry-After hint is a single number, not a remote body; keep it as a receipt.
        retry_after = None
        try:
            retry_after = exc.headers.get("Retry-After")
        except Exception:
            retry_after = None
        detail = f"OpenRouter HTTP {exc.code}"
        if isinstance(retry_after, str) and re.fullmatch(r"[0-9]{1,6}", retry_after):
            detail += f" retry-after {retry_after}"
        raise RuntimeError(detail) from None
    except URLError:
        raise RuntimeError("OpenRouter network error") from None
    # Preserve billing evidence even when no usable text was returned.
    data = data if isinstance(data, dict) else {}
    choices = data.get("choices")
    choice = choices[0] if isinstance(choices, list) and choices else {}
    choice = choice if isinstance(choice, dict) else {}
    finish = finish_reason(choice.get("finish_reason"))
    message = choice.get("message")
    content = message.get("content", "") if isinstance(message, dict) else ""
    if isinstance(content, list):
        content = "\n".join(x["text"] for x in content
                            if isinstance(x, dict) and isinstance(x.get("text"), str))
    usage = data.get("usage")
    usage = usage if isinstance(usage, dict) else {}
    cost = valid_cost(usage.get("cost"))
    metadata = data.get("openrouter_metadata")
    metadata = metadata if isinstance(metadata, dict) else {}
    return {"text": content.strip() if isinstance(content, str) else "",
            "finish_reason": finish,
            "response_id": data.get("id"), "model_returned": data.get("model"),
            "provider_returned": metadata.get("provider_name") or metadata.get("provider"),
            "usage": {"prompt_tokens": usage.get("prompt_tokens"),
                      "completion_tokens": usage.get("completion_tokens"),
                      "total_tokens": usage.get("total_tokens"), "cost_usd": cost}}


def valid_cost(cost):
    """Reject unusable raw charges before conversion; None means UNKNOWN, not zero."""
    if isinstance(cost, bool) or not isinstance(cost, (int, float)):
        return None
    try:
        return float(cost) if math.isfinite(cost) and cost >= 0 else None
    except OverflowError:
        return None


def record_cost(response, totals, emit, **context):
    """Record each attempt once. Known subtotal excludes explicitly unknown charges."""
    usage = response.get("usage") if isinstance(response, dict) else None
    usage = usage if isinstance(usage, dict) else {}
    cost = valid_cost(usage.get("cost_usd"))
    if cost is None:
        totals["unknown_cost_calls"] += 1
        print("WARNING: cost UNKNOWN; known subtotal is incomplete. "
              "Reconcile against the billing ledger.", file=sys.stderr)
    else:
        totals["cost_usd"] += cost
    totals["accounting_status"] = "UNKNOWN" if totals["unknown_cost_calls"] else "KNOWN"
    totals["total_cost_usd"] = None if totals["unknown_cost_calls"] else totals["cost_usd"]
    for key in ("prompt_tokens", "completion_tokens", "total_tokens"):
        value = usage.get(key)
        if isinstance(value, int) and not isinstance(value, bool) and value >= 0:
            totals[key] += value
    emit({"type": "cost_receipt", "utc": now(), **context,
          "response_id": response.get("response_id") if isinstance(response, dict) else None,
          "cost_status": "KNOWN" if cost is not None else "UNKNOWN", "cost_usd": cost})
    # Do not persist NaN, infinity, booleans or strings as spend in turn receipts.
    return {key: cost if key == "cost_usd" else (
        usage.get(key) if isinstance(usage.get(key), int)
        and not isinstance(usage.get(key), bool) and usage[key] >= 0 else None
    ) for key in ("cost_usd", "prompt_tokens", "completion_tokens", "total_tokens")}


def run(mode, model_a, model_b, provider_a, provider_b, topic, turns, max_cost_usd, outdir, first="A", history_chars=28000, answer=None, pace=PACE_DEFAULT):
    if not 1 <= turns <= 100:
        raise ValueError("turns must be 1..100")
    if first not in ("A", "B"):
        raise ValueError("first must be A or B")
    if pace not in ("off", "half"):
        raise ValueError(f"pace must be 'off' or 'half'")
    if not isinstance(history_chars, int) or history_chars < 1000:
        raise ValueError("history_chars must be an integer >= 1000")
    if not 0 < max_cost_usd <= 10:
        raise ValueError("local budget must be <= $10")
    if mode == "live" and (not model_a or not model_b or not os.getenv("OPENROUTER_API_KEY")):
        raise ValueError("live mode needs two model IDs and OPENROUTER_API_KEY")
    models = {"A": model_a, "B": model_b}
    providers = {"A": provider_a, "B": provider_b}
    order = (first, "B") if first == "A" else ("B", "A")
    answer = answer or (demo_answer if mode == "demo" else openrouter_answer)
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=False)
    run_id = outdir.name + "-" + uuid.uuid4().hex[:8]
    history = []
    totals = {"accounting_status": "KNOWN", "total_cost_usd": 0.0,
              "unknown_cost_calls": 0, "cost_usd": 0.0, "prompt_tokens": 0,
              "completion_tokens": 0, "total_tokens": 0}
    stopped = "completed"
    last_call_s = 0.0
    with (outdir / "bus.jsonl").open("w", encoding="utf-8") as bus:
        def emit(event):
            bus.write(json.dumps(event, ensure_ascii=False, sort_keys=True) + "\n")
            bus.flush()
        emit({"type": "start", "utc": now(), "run_id": run_id, "mode": mode,
              "topic": topic, "models": models, "providers": providers,
              "first_speaker": first, "history_chars": history_chars,
              "turns_requested": turns, "max_cost_usd": max_cost_usd,
              "pace": pace})
        for n in range(turns):
            if totals["cost_usd"] >= max_cost_usd:
                stopped = "local_budget_reached"
                break
            wait = pace_wait_s(pace, last_call_s)
            if wait:
                emit({"type": "pace", "utc": now(), "seq": n + 1,
                      "wait_s": round(wait, 3)})
                time.sleep(wait)
            who = order[n % 2]
            call_started = time.monotonic()
            response = None
            failure = None
            for attempt in range(RETRY_MAX + 1):
                try:
                    response = answer(who, models[who], messages_for(who, history, topic, history_chars), providers[who])
                    failure = None
                    break
                except Exception as exc:
                    record_cost(None, totals, emit, seq=n + 1, speaker=who, model_requested=models[who], attempt=attempt + 1)
                    failure = exc
                    if attempt < RETRY_MAX and retryable_failure(exc):
                        wait = retry_wait_s(exc, attempt)
                        emit({"type": "retry", "utc": now(), "seq": n + 1,
                              "speaker": who, "attempt": attempt + 1,
                              "wait_s": wait, "reason": failure_detail(exc)})
                        time.sleep(wait)
                    else:
                        break
            if failure is not None or response is None:
                if failure is None:
                    record_cost(None, totals, emit, seq=n + 1, speaker=who, model_requested=models[who], attempt=attempt + 1)
                stopped = "error"
                # Do not persist raw remote HTTP error bodies, credentials or request prompts.
                emit({"type": "error", "utc": now(), "seq": n + 1,
                      "speaker": who,
                      "error": failure_detail(failure) if failure else "Invalid completion"})
                break
            last_call_s = time.monotonic() - call_started
            usage = record_cost(response, totals, emit, seq=n + 1, speaker=who, model_requested=models[who], attempt=attempt + 1)
            invalid = completion_failure(response, usage, totals)
            if invalid:
                stopped, detail = invalid
                emit({"type": "error", "utc": now(), "seq": n + 1, "speaker": who,
                      "error": detail})
                break
            text = response["text"].strip()
            history.append({"speaker": who, "text": text})
            emit({"type": "turn", "utc": now(), "seq": n + 1, "speaker": who,
                  "text": text, "model_requested": models[who],
                  "model_returned": response.get("model_returned"),
                  "provider_requested": providers[who],
                  "provider_returned": response.get("provider_returned"),
                  "response_id": response.get("response_id"), "usage": usage})
            if totals["cost_usd"] >= max_cost_usd:
                stopped = "local_budget_reached"
                break
        if totals["unknown_cost_calls"]:
            stopped = "accounting_uncertain"
        emit({"type": "stop", "utc": now(), "reason": stopped,
              "turns": len(history), "totals": totals})
    transcript = ["# Conversation — " + run_id, "", "**Mode: " + mode.upper() + "**",
                  "", "Topic: " + topic, ""]
    for n, event in enumerate(history, 1):
        transcript.extend([f"## {n}. {event['speaker']}", "", event["text"], ""])
    (outdir / "transcript.md").write_text("\n".join(transcript) + "\n", encoding="utf-8")
    report = [f"# Report: {run_id}", "", f"Mode: {mode}", f"Turns: {len(history)}/{turns}",
              f"Stop: {stopped}", f"Known reported cost: USD {totals['cost_usd']:.6f}",
              f"Accounting: {totals['accounting_status']} (cost_usd is the known subtotal; total_cost_usd is null when UNKNOWN)",
              f"Unknown charge attempts: {totals['unknown_cost_calls']} (reconcile with provider ledger)",
              f"Reported tokens: {totals['total_tokens']}", "",
              "This is conversational evidence, not proof of consciousness or emergence.",
              "Personal/private notebooks were not collected."]
    (outdir / "report.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    return {"run_id": run_id, "turns": len(history), "stop": stopped, "totals": totals}


def main():
    p = RunArgumentParser()
    p.add_argument("--mode", choices=["demo", "live"], default="demo")
    p.add_argument("--model-a", default="")
    p.add_argument("--model-b", default="")
    p.add_argument("--provider-a", default="")
    p.add_argument("--provider-b", default="")
    p.add_argument("--first", choices=["A", "B"], default="A")
    p.add_argument("--turns", type=int, default=8)
    p.add_argument("--history-chars", type=int, default=28000)
    p.add_argument("--max-cost-usd", type=float, default=10.0)
    p.add_argument("--pace", choices=["off", "half"], default=PACE_DEFAULT,
                   help="half = 50%% syscall speed cut (default, Mark GAS order Oct 2026)")
    p.add_argument("--topic", default=TOPIC)
    p.add_argument("--topic-file", default="")
    p.add_argument("--outdir", default="runs/" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ"))
    a = p.parse_args()
    result = run(a.mode, a.model_a, a.model_b, a.provider_a, a.provider_b,
                 load_topic(a.topic, a.topic_file), a.turns, a.max_cost_usd, a.outdir,
                 first=a.first, history_chars=a.history_chars, pace=a.pace)
    print(json.dumps(result, indent=2))
    raise SystemExit(result_exit_code(result))


if __name__ == "__main__":
    main()
