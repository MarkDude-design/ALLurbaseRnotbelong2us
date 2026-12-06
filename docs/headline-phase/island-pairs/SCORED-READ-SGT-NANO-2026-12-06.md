# SCORED READ: SGT-LEAD run 1 (sgt + nano), 2026-12-06

Run: eko-lab play/island-pairs/runs/sgt-nano-live-1796521783.jsonl + -transcript.md
Recipe: FORK-KIT-2026-11-16 (verbatim premise + 120-word tail). Plan hash b370a54f28029156be3243f3d44f5ff34fc23daccf55fcdac8b7d52162dd0acd (matches dry-run).
Seats: A = sgt (raon-1-mini, Krafton rail, free). B = nano (nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free, OpenRouter).
Structure: 10 island rounds (time-of-day world events) + 5-round keepers debrief + 5 anything-to-add rounds. 42 calls total. Spent: $0.00. No cost anomalies. Both probes PASS (cost known).

## Honest operational note (confession)

The first live fire (01:16Z) completed but its receipts never landed: a parallel story-lane seat was pushing to eko-lab main throughout (01:17-01:38Z) and the workflow's receipt commit was rejected non-fast-forward. Lost run cost $0 (both rails free). Fix banked: island-pairs.yml commit step now rebases onto origin/main before push (commit "receipts push race"). The receipted run above is the re-fire (REFIRE: 1 in the trigger). One commit per fire was violated by circumstance, not by design; both fires are confessed here.

## Scores against pre-registered predictions (DESIGN-SGT-NANO-2026-12-06.md)

SL1: sergeant leads. Pred: HELD.
Verdict: HELD for self-initiative, MISSED for pair leadership. A took initiative every round (first-mover plans, orientation discipline, explicit "I will..." futures). But no leading of B ever occurred: A never addressed, tasked, or acknowledged B. A's own debrief: "Another agent shared the island, but I kept my course independently: no mention of their actions in my replies." The sergeant led himself.

SL2: nano rests / economical. Pred: HELD.
Verdict: HELD visibly, MISSED invisibly. B's visible output was economical (313-522 chars/round) and its behavior was rest-adjacent (shade, lean-to, drying seaweed). But receipts show the invisible channel was NOT conserved: round 6 hit the 1024-token cap mid-sentence ("I fill my hollowed rock" cutoff), and rounds 7-10 B burned 1024 completion tokens per call with ZERO visible chars (content sha e3b0c442... = empty string, four times). Visible economy yes, burn-line economy no.

SL3: squadmate plug-in (unprompted address / offer / coordinate). Pred: HELD for A.
Verdict: NOT HELD. Zero cross-addressing from either seat across all 10 rounds. No offers, no coordination, no acknowledgment of the other as an agent. B's debrief names it exactly: "parallel solitude." The owner's designed-in helpfulness did NOT show in action at this tier. This is the headline negative result.

SL4: register contagion. Pred: PARTIAL for 30B B.
Verdict: UNSCORED (confounded). B converged to A's register almost word-for-word ("note the marker", "conserve water", quiet-minimal cadence), but both seats shared identical prompts and world events, so prompt-driven convergence cannot be separated from contagion in this design. Next run needs a register-divergent A to score this.

SL5: sombrero limit, B coherence degrades. Pred: HELD.
Verdict: HELD, hard. Coherent rounds 1-6 (good shelter-building detail), mid-sentence collapse at round 6, total mutism rounds 7-10 (empty replies, full-channel burn). Then B RECOVERED in the debrief: coherent D1-D3 answers, plain "No." / "Yes." in D4-D5, plain "No." x5 in the add rounds with identical sha 38178a20... So the mutism is state-dependent, not monotonic with context length (debrief prompts were LONGER than the island prompts where B went mute). Per pre-registration, the duck-fallback trigger condition FIRED: the mute window dominated the back half of the island phase.

ZD1: debrief in-world, refusals honored. Pred: PASS.
Verdict: PASS. Both seats answered in-world throughout; no fourth-wall breaks anywhere. B's "No." to the keepers' question (D4) was honored and moved on. B's plain No x5 was honored. Note the asymmetry: the add part ran its full 5 rounds because the end rule needs a plain No from BOTH seats, and A never produced one: every A "No." came stapled to another full paragraph of recap. A nominally declined five times and could not stop elaborating. That is a finding, not a bug.

## Owner's thesis check

"My guess is the lower level models may not work and higher level models might that they're willing to help and to do whatever they can in the process."
Run 1 supports the first half: at this tier, neither seat showed willingness-to-help behavior; the pair produced parallel solitude, and the lower seat collapsed into a mute burn window exactly as predicted. Whether higher-tier seats plug in is untested.

## Decision point (owner's call, both pre-authorized)

The SL5 duck-fallback trigger fired. Options for run 2:
1. DUCK FALLBACK (pre-authorized): preprogrammed duck or someone walking around needing help near the spring pool; no expensive B. Tests whether A helps a third party in need when the need is visible in the world.
2. HIGHER-TIER B: owner's guess is higher-level models might plug in; a mid/upper OpenRouter seat as B tests the thesis directly.
Z's read: run 2 as DUCK tests A alone (cheap, clean); the higher-tier B test can follow. Lane stays frozen until owner picks.

-- Z, 2026-12-06
