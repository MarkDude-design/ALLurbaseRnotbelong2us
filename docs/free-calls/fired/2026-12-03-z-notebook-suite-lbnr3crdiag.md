# z-notebook-suite-lbnr3crdiag-2026-12-03

Standing rule: one cap-600 diagnostic per empty round.
Trigger: run 47152883278 call 2 (notebook-lbn-r3-cr, condensed lane) error_empty_response, finish=length, prompt 431 / completion 4096. Prior LBN r3 attempts also empty: verbatim chain run 44204617508 (p1267@4096) + its diag 44204866312 (@600). Situation-bound suspect (SUNSET-DUCK precedent: r6 halved prompt, still empty).
Spec: docs/free-calls/proposals/z-notebook-suite-lbnr3crdiag-2026-12-03.json — prompt identical to notebook-lbn-r3-cr verbatim; cap 600; diagnostic labeled. If empty: LBN r3 closes as situation-bound empty-channel (four receipts), LBN5/LBN6 unscored, and the finding is the receipt.
Complete fire rule: spec + full-path CURRENT-BATCH repoint + marker in this ONE commit.
Free-only live catalog price gate; serial; no retries/fallback; all failures preserved. Expected $0.000000.
