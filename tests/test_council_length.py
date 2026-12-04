import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from island.runner import openrouter_answer
from island.council import run_council, COUNCIL_LENGTH_RETRY_MAX_TOKENS


def empty_length(cost_usd=0.01):
    return {"text": "", "finish_reason": "length", "response_id": "r-empty",
            "model_returned": "m", "provider_returned": "p",
            "usage": {"prompt_tokens": 10, "completion_tokens": 8192,
                      "total_tokens": 8202, "cost_usd": cost_usd}}


def good(cost_usd=0.02):
    return {"text": "usable answer", "finish_reason": "stop", "response_id": "r-ok",
            "model_returned": "m", "provider_returned": "p",
            "usage": {"prompt_tokens": 10, "completion_tokens": 500,
                      "total_tokens": 510, "cost_usd": cost_usd}}


def council():
    return {"title": "t", "question": "Q?", "context": "c",
            "chair_model": "m/chair", "blind_round": True,
            "subs": [{"model": "m/1", "brief": "alpha"},
                     {"model": "m/2", "brief": "beta"}]}


class LengthRetryTests(unittest.TestCase):
    def test_opt_in_rebuys_once_at_doubled_cap_and_receipts_both(self):
        calls = []
        def fake_call(model, messages, provider, max_tokens):
            calls.append(max_tokens)
            return empty_length() if len(calls) == 1 else good()
        with mock.patch("island.runner._openrouter_call", side_effect=fake_call):
            result = openrouter_answer("w", "m", [], None,
                                       length_retry_max_tokens=COUNCIL_LENGTH_RETRY_MAX_TOKENS)
        self.assertEqual(calls, [8192, COUNCIL_LENGTH_RETRY_MAX_TOKENS])
        self.assertEqual(result["text"], "usable answer")
        self.assertEqual(result["attempts"], 2)
        self.assertEqual(len(result["prior_attempts"]), 1)
        self.assertEqual(result["prior_attempts"][0]["finish_reason"], "length")
        self.assertEqual(result["prior_attempts"][0]["usage"]["cost_usd"], 0.01)
        self.assertIsNone(result["failure"])

    def test_default_never_rebuys_on_length(self):
        calls = []
        def fake_call(model, messages, provider, max_tokens):
            calls.append(max_tokens)
            return empty_length()
        with mock.patch("island.runner._openrouter_call", side_effect=fake_call):
            result = openrouter_answer("w", "m", [], None)
        self.assertEqual(calls, [8192])  # conversation lane: no automatic rebuy
        self.assertEqual(result["attempts"], 1)
        self.assertEqual(result["failure"], "error")
        self.assertNotIn("prior_attempts", result)

    def test_second_length_is_terminal(self):
        def fake_call(model, messages, provider, max_tokens):
            return empty_length()
        with mock.patch("island.runner._openrouter_call", side_effect=fake_call):
            result = openrouter_answer("w", "m", [], None,
                                       length_retry_max_tokens=COUNCIL_LENGTH_RETRY_MAX_TOKENS)
        self.assertEqual(result["attempts"], 2)  # one rebuy, never a third call
        self.assertEqual(result["failure"], "error")
        self.assertEqual(len(result["prior_attempts"]), 1)

    def test_unknown_cost_first_attempt_is_not_retried(self):
        calls = []
        def fake_call(model, messages, provider, max_tokens):
            calls.append(max_tokens)
            return empty_length(cost_usd=None)
        with mock.patch("island.runner._openrouter_call", side_effect=fake_call):
            result = openrouter_answer("w", "m", [], None,
                                       length_retry_max_tokens=COUNCIL_LENGTH_RETRY_MAX_TOKENS)
        self.assertEqual(calls, [8192])  # UNKNOWN cost: no rebuy, accounting stops
        self.assertEqual(result["attempts"], 1)
        self.assertEqual(result["failure"], "accounting_uncertain")

    def test_live_council_wires_the_length_retry(self):
        events_seen = []
        def fake_openrouter(who, model, messages, provider,
                            max_tokens=8192, length_retry_max_tokens=None):
            events_seen.append((who, length_retry_max_tokens))
            return good()
        old = os.environ.setdefault("OPENROUTER_API_KEY", "test-key")
        try:
            with mock.patch("island.council.openrouter_answer", side_effect=fake_openrouter):
                with tempfile.TemporaryDirectory() as tmp:
                    result = run_council("live", council(), 10.0,
                                         Path(tmp) / "council", pace="off")
        finally:
            if old == "test-key":
                os.environ.pop("OPENROUTER_API_KEY", None)
        self.assertEqual(result["stop"], "completed")
        # 6 calls (2 sub + synth + 2 crit + verdict), every one with a retry cap
        self.assertEqual(len(events_seen), 6)
        self.assertTrue(all(cap is not None for who, cap in events_seen))
        from island.council import council_caps
        for who, cap in events_seen:
            self.assertEqual(cap, council_caps(who)[1])

    def test_council_receipts_prior_attempt_cost_and_length_retry_event(self):
        def answer(who, model, messages, provider):
            out = good()
            out["prior_attempts"] = [{"finish_reason": "length",
                                      "usage": {"prompt_tokens": 10,
                                                "completion_tokens": 8192,
                                                "total_tokens": 8202,
                                                "cost_usd": 0.01}}]
            return out
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "council"
            result = run_council("demo", council(), 10.0, folder,
                                 answer=answer, pace="off")
            events = [json.loads(x) for x in (folder / "bus.jsonl").read_text().splitlines()]
        retries = [e for e in events if e["type"] == "length_retry"]
        receipts = [e for e in events if e["type"] == "cost_receipt"]
        self.assertEqual(result["stop"], "completed")
        self.assertEqual(len(retries), 6)
        self.assertTrue(all(e["finish_reason"] == "length" for e in retries))
        # role-aware retry caps: subs 16384, chair 24576
        for e in retries:
            expected = (COUNCIL_LENGTH_RETRY_MAX_TOKENS if e["speaker"].startswith("sub")
                        else 24576)
            self.assertEqual(e["retry_max_tokens"], expected)
        # 6 prior attempts + 6 main calls = 12 receipted costs, all KNOWN
        self.assertEqual(len(receipts), 12)
        self.assertAlmostEqual(result["totals"]["cost_usd"], 0.18, places=9)
        self.assertEqual(result["totals"]["unknown_cost_calls"], 0)

    def test_turn_carries_honest_truncated_flag(self):
        def answer(who, model, messages, provider):
            out = good()
            out["text"] = "cut short mid-sentence"
            out["finish_reason"] = "length"
            return out
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "council"
            result = run_council("demo", council(), 10.0, folder,
                                 answer=answer, pace="off")
            events = [json.loads(x) for x in (folder / "bus.jsonl").read_text().splitlines()]
        turns = [e for e in events if e["type"] == "turn"]
        self.assertEqual(result["stop"], "completed")
        self.assertEqual(len(turns), 6)
        self.assertTrue(all(e["truncated"] is True for e in turns))

    def test_turn_truncated_flag_false_on_stop_finish(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "council"
            result = run_council("demo", council(), 10.0, folder, pace="off")
            events = [json.loads(x) for x in (folder / "bus.jsonl").read_text().splitlines()]
        turns = [e for e in events if e["type"] == "turn"]
        self.assertEqual(result["stop"], "completed")
        self.assertEqual(len(turns), 6)
        self.assertTrue(all(e["truncated"] is False for e in turns))


if __name__ == "__main__":
    unittest.main()
