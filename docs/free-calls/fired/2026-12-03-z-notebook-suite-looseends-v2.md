# z-notebook-suite-looseends-v2-2026-12-03

Honest congestion re-fire (lane precedent: congested-route re-tests are new labeled fires; NOT a per-call retry — the prior run made zero model contact).
Prior run: 47152411525 (bus commit c10b46a2): BOTH calls error_http_429, baidu upstream shared-pool tpm_rate_limit_exceeded ("temporarily rate-limited upstream... retry shortly"); 0 completed / 2 errored, $0.000000. That receipt stays first-class data (congestion datum: shared pool hot on 2026-12-03, many seats firing).
Spec: docs/free-calls/proposals/z-notebook-suite-looseends-v2-2026-12-03.json — prompts and caps IDENTICAL to the v1 spec (OC3 r2-CR with M1-M3; LBN r3-CR with LBN5/LBN6; design pre-registered in DESIGN-NOTEBOOK-LOOSEENDS-100KEY-2026-12-03.md, commit 994edea6).
If this also 429s: stop, report congestion, queue the re-fire for a cooler window; no hammering.
Complete fire rule: spec + full-path CURRENT-BATCH repoint + marker in this ONE commit.
Free-only live catalog price gate; serial; no retries/fallback; all failures preserved. Expected $0.000000.
