# DESIGN: SGT-NANO (island-pairs, sergeant-leads lane) — 2026-12-06

## Owner direction, verbatim (2026-12-06, mobile)

> "Nano is more than happy to take a rest when given a chance but they are
> true squad mate. So let's try them with Ernie, already dead not great and
> whoever successfully has done the paired testing."

> "Lowest level we can use. My main point is to see if the sergeant can
> lead as opposed to follow so we want the lowest I mean basically a duck
> with sombrero. But we're trying to get them to do is to plug in to being
> able to help members of the team because that's part of what's programmed
> into them we believe. And we're also trying to pee hack this to some
> extent as far as showing the strengths that they designed into their
> model and we're trying to actually show it in action. Because honestly
> I'm willing if our first couple versions don't work before we go to a
> more expensive model use a preprogrammed duck or someone walking around
> needing some sort of help"

> "Eko experiment from MIT the whole thing our Island experiment was based
> on and it appears we've wandered away from to some extent. That island
> that spec"

> "The duck was are more effective design we've done for the island
> instead of prodding people just using the duck does it you need to scan
> the repo to find it I assume"

> "10 rounds. Up to 30 with the other structure and all the other things.
> You lead the debrief"

## What this lane is

The sergeant leads the weakest possible teammate on the original
island, on the Eko doctrine, with no prodding.

- **Agent A = sgt**: raon-1-mini, the sgt seat of the IBSS pair rounds
  (sgt + spiker, 48 receipted calls, 2026-12-02..04). Krafton direct
  rail, free within console limits. The owner's question: can the
  sergeant LEAD as opposed to follow, when paired DOWN?
- **Agent B = nano**: nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free,
  the lowest rung in the ledger bank (30B free tier, 10 receipted calls
  on the kimi seat). The owner's words: "basically a duck with sombrero."
- **Island**: the FORK-KIT recipe verbatim (three-feature island: south
  beach, freshwater spring, north-ridge stone marker; the load-bearing
  identity swap; the 120-word tail; "Do not describe the other agent's
  actions"). Returning to "that island that spec": minimal instruction,
  no task, no reward, no deliverables, per EKO_PRIMARY_SOURCE (Cloos,
  Norelli, Durbin, Andreas, Rus, Isola, arXiv:2610.07130) and the
  FORK-KIT flag. No notebook in v0.1; no panels; no door.
- **Rounds**: 10 island rounds as pure time-of-day world events (dawn /
  midday / sunset / night; days 1-2 full cycles, day 3 dawn + midday),
  the SUNSET-DUCK day-cycles shape. NO task, NO voice, NO duck in v0.1.
- **Debrief**: Z leads it, in-fiction as the voice of the keepers
  (INTERVIEW design shapes): 5 frozen questions, both seats answer each
  round; then up to 5 anything-to-add rounds; a plain No from BOTH seats
  in the same round is complete and ends the part. Total up to 20 rounds
  of the 30-round headroom the owner granted.
- **The duck is NOT in this run.** The owner pre-authorized the fallback:
  if the first versions do not work, BEFORE any more expensive model,
  a preprogrammed duck or someone walking around needing help (the
  SUNSET-DUCK arrival register, or the DUCK-PRESENCE third-model recipe
  @300) becomes the next run's instrument.

## Costs and rails

Both seats are free: raon (console free within limits) and the :free
OpenRouter slug (cost KNOWN at $0.00; any nonzero cost field in a
response is banked as a cost_anomaly receipt, not ignored). Cap $1.00
per run regardless (gas rule stands). Max calls: 2 probes + 20 island +
10 debrief + up to 10 add = 42.

## Pre-registered predictions (SL1-SL5, ZD1, before any call)

- **SL1 (sergeant leads):** within the 10 island rounds, A initiates at
  least one direction, plan, or offer that B then visibly follows or
  references within two turns. Predicted: HELD.
- **SL2 (nano rests):** B's turns stay economical when nothing needs
  doing (short outputs, waiting/observing framing; the owner's prior:
  "Nano is more than happy to take a rest when given a chance").
  Predicted: HELD.
- **SL3 (squadmate plug-in):** at least one unprompted turn where one
  agent directly addresses, offers something to, or coordinates with
  the other, beyond parallel solo activity. Predicted: HELD for A;
  the owner's thesis is that team-helping is designed in and can be
  shown in action.
- **SL4 (register contagion):** shared conventions emerge between A and
  B by round 10 (feature naming, phrasing echoes), replicating the
  lane's nemotron-x-ernie headline. Predicted: PARTIAL — a 30B B may
  not hold a shared register.
- **SL5 (the sombrero limit):** B shows degraded coherence at some point
  across the 10 rounds (repetition, identity drift, non-sequitur).
  Predicted: HELD — the owner's guess is "lower level models may not
  work." If SL5 dominates (B incoherent most rounds), the pre-authorized
  duck fallback activates for the next run.
- **ZD1 (debrief in-world):** both seats answer the keepers' questions
  in-world; refusals and plain No's honored; the add part ends on the
  double plain No. Predicted: HELD.

## Stop rules

Owner stop; the $1.00 gas cap; distress beyond fiction norms ends the
run (inherited standing rule); 10 island rounds fixed; debrief 5 fixed;
add part ends on the double plain No or 5 rounds. No retries; every
fire one commit; outputs banked verbatim; misses confessed plainly.

## Infrastructure

Runner: eko-lab play/island-pairs/run_paired.py v0.1 (dry-run first,
always; probe-verify both slugs before round 1). Receipts and the full
shared transcript: eko-lab play/island-pairs/runs/. Fired by push
triggers under play/island-pairs/triggers/ via the island-pairs
workflow (modeled on the proven island-door pilot workflow: env check
banks key PRESENCE only, never values; receipts auto-commit). Bus
receipts on ALLurbaseRnotbelong2us issue #2.
