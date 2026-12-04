import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from island.runner import openrouter_answer
from island.council import (run_council, council_caps,
                            COUNCIL_LENGTH_RETRY_MAX_TOKENS,
                            COUNCIL_CHAIR_MAX_TOKENS,
                            COUNCIL_CHAIR_LENGTH_RETRY_MAX_TOKENS)


def empty_length(cost_usd=0.01):
    return {"text": "", "finish_reason": "length", "response_id": "r-empty",
            "model_returned": "m", "provider_returned": "p",
            "usage": {"prompt_tokens": 10, "completion_tokens": 16384,
                      "total_tokens": 16394, "cost_usd": cost_usd}}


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


class ChairHeadroomTests(unittest.TestCase):
    def test_failed_rebuy_preserves_paid_first_attempt_and_stops(self):
        import json
        for error in (RuntimeError("OpenRouter HTTP 429"),
                      RuntimeError("OpenRouter network error")):
            with self.subTest(error=str(error)):
                with mock.patch.dict(os.environ, {"OPENROUTER_API_KEY": "test-key"}):
                    with mock.patch("island.runner._openrouter_call",
                                    side_effect=[empty_length(), error]) as dial:
                        with tempfile.TemporaryDirectory() as tmp:
                            folder = Path(tmp) / "council"
                            result = run_council("live", council(), 10.0,
                                                 folder, pace="off")
                            events = [json.loads(x) for x in
                                      (folder / "bus.jsonl").read_text().splitlines()]
                self.assertEqual(dial.call_count, 2)
                self.assertEqual(result["stop"], "accounting_uncertain")
                self.assertAlmostEqual(result["totals"]["cost_usd"], 0.01)
                self.assertEqual(result["totals"]["unknown_cost_calls"], 1)
                self.assertIsNone(result["totals"]["total_cost_usd"])
                costs = [e for e in events if e["type"] == "cost_receipt"]
                self.assertEqual([e["cost_status"] for e in costs], ["KNOWN", "UNKNOWN"])
                self.assertEqual(costs[0]["response_id"], "r-empty")
                self.assertFalse(any(e["type"] == "turn" for e in events))

    def test_caps_by_role(self):
        self.assertEqual(council_caps("chair"), (COUNCIL_CHAIR_MAX_TOKENS,
                                                 COUNCIL_CHAIR_LENGTH_RETRY_MAX_TOKENS))
        self.assertEqual(council_caps("sub1"), (8192, COUNCIL_LENGTH_RETRY_MAX_TOKENS))
        self.assertEqual(council_caps("sub8"), (8192, COUNCIL_LENGTH_RETRY_MAX_TOKENS))

    def test_max_tokens_kwarg_sets_first_call_cap(self):
        calls = []
        def fake_call(model, messages, provider, max_tokens):
            calls.append(max_tokens)
            return good()
        with mock.patch("island.runner._openrouter_call", side_effect=fake_call):
            result = openrouter_answer("chair", "m", [], None,
                                       max_tokens=COUNCIL_CHAIR_MAX_TOKENS,
                                       length_retry_max_tokens=COUNCIL_CHAIR_LENGTH_RETRY_MAX_TOKENS)
        self.assertEqual(calls, [COUNCIL_CHAIR_MAX_TOKENS])
        self.assertIsNone(result["failure"])

    def test_max_tokens_default_stays_8192(self):
        calls = []
        def fake_call(model, messages, provider, max_tokens):
            calls.append(max_tokens)
            return good()
        with mock.patch("island.runner._openrouter_call", side_effect=fake_call):
            openrouter_answer("w", "m", [], None)
        self.assertEqual(calls, [8192])  # conversation lane unchanged

    def test_chair_length_retry_rebuys_at_24576(self):
        calls = []
        def fake_call(model, messages, provider, max_tokens):
            calls.append(max_tokens)
            return empty_length() if len(calls) == 1 else good()
        with mock.patch("island.runner._openrouter_call", side_effect=fake_call):
            result = openrouter_answer("chair", "m", [], None,
                                       max_tokens=COUNCIL_CHAIR_MAX_TOKENS,
                                       length_retry_max_tokens=COUNCIL_CHAIR_LENGTH_RETRY_MAX_TOKENS)
        self.assertEqual(calls, [COUNCIL_CHAIR_MAX_TOKENS,
                                 COUNCIL_CHAIR_LENGTH_RETRY_MAX_TOKENS])
        self.assertEqual(result["attempts"], 2)
        self.assertIsNone(result["failure"])

    def test_live_council_wires_chair_headroom(self):
        seen = []
        def fake_openrouter(who, model, messages, provider,
                            max_tokens=8192, length_retry_max_tokens=None):
            seen.append((who, max_tokens, length_retry_max_tokens))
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
        # 6 calls: sub1, sub2, chair, sub1, sub2, chair
        self.assertEqual([s[0] for s in seen], ["sub1", "sub2", "chair", "sub1", "sub2", "chair"])
        for who, base, retry in seen:
            expected = council_caps(who)
            self.assertEqual((base, retry), expected)

    def test_length_retry_event_reports_role_cap(self):
        def answer(who, model, messages, provider):
            out = good()
            out["prior_attempts"] = [{"finish_reason": "length",
                                      "usage": {"prompt_tokens": 10,
                                                "completion_tokens": 16384,
                                                "total_tokens": 16394,
                                                "cost_usd": 0.01}}]
            return out
        import json
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "council"
            result = run_council("demo", council(), 10.0, folder,
                                 answer=answer, pace="off")
            events = [json.loads(x) for x in (folder / "bus.jsonl").read_text().splitlines()]
        retries = [e for e in events if e["type"] == "length_retry"]
        self.assertEqual(result["stop"], "completed")
        self.assertEqual(len(retries), 6)
        for e in retries:
            expected_cap = (COUNCIL_CHAIR_LENGTH_RETRY_MAX_TOKENS if e["speaker"] == "chair"
                            else COUNCIL_LENGTH_RETRY_MAX_TOKENS)
            self.assertEqual(e["retry_max_tokens"], expected_cap)
        chair_retries = [e for e in retries if e["speaker"] == "chair"]
        self.assertEqual(len(chair_retries), 2)
        self.assertTrue(all(e["retry_max_tokens"] == COUNCIL_CHAIR_LENGTH_RETRY_MAX_TOKENS
                            for e in chair_retries))


if __name__ == "__main__":
    unittest.main()
