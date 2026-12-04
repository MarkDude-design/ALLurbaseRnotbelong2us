# Council — 20261204T073039Z-sub-C3-95e32c9a

Question: Sort the open questions into D (decidable now), R (needs a run — name the minimal deciding run), and P (parked — say why). Name the one question whose answer most changes the program.

## Consultant 1

## D — decidable from the record as stated

- **Continuity mechanism:** Across hourly resets, notes were the only continuity channel. That answers what persisted, not whether notes were sufficient or causally useful.
- **SOUL.md result, descriptively:** Five agents without SOUL.md played the same as agents with it. The observed result is known; its generality or causal strength is not established by that fact alone.
- **Cross-model coverage:** The record says runs included GPT-5.5 and Kimi K2.6. It does not state what differences, if any, were found.

## R — needs a run

- **Do notes preserve useful knowledge across resets?** Minimal run: compare agents given their own prior notes after a reset with matched agents given no notes, on the same fixed set of world challenges. Score performance, not note quality alone.
- **Who is the notebook for: a human, a machine, or no reader?** Minimal run: give identical notes to agents under three instructions—write for a human, write for a future agent, or make no audience assumption—then test each note set with a fresh agent on the same challenges.
- **Is mid-jump physics discovery adjacent to corpus knowledge?** Minimal run: compare discovery with the relevant physics-related prior knowledge available versus withheld, holding the world and exploration budget fixed. Check for independent rediscovery, rather than treating a logged claim as evidence of its source.
- **Does SOUL.md matter beyond the observed five-agent comparison?** Minimal run: a matched, randomized with/without-SOUL comparison using the same model, world, and challenge set, with enough runs to estimate variation.
- **Are there meaningful cross-model differences?** Minimal run: run the same bounded protocol and scoring on each model, holding prompts, world, time, and available memory constant.

**Most informative bounded run for the central distinction—scripted or enacted exploration versus interaction-derived world knowledge:** Pair agents using the same model and setup. One explores interactively; a yoked comparator receives the same observation stream and action/state trace from that run but cannot control or alter the world. Give both the same note-taking opportunity, then test both—without further exploration—on preregistered, novel configurations that require predicting the discovered physics. A transfer advantage for the interactive agent would support the claim that interaction contributed knowledge beyond exposure to the enacted trace; equal performance would not show such an advantage.

## P — parked

- **The exact historical cause of each of the six discoveries:** Without contemporaneous, controlled comparisons, the record cannot reliably separate prior knowledge, chance, and interaction. Park causal attribution until a controlled run.
- **Fine-grained claims about why one model or note style works better:** Park these until the basic matched comparisons establish whether a difference exists.

**The answer that most changes the program:** whether interactive exploration produces transferable world knowledge beyond what a non-interactive agent can learn from the same enacted trace.

## Consultant 2

Consultant 2 — skeptic

**Deflationary account.** The reported Eko behaviors are fully consistent with pretraining scripts plus priming, not emergent world-modeling. “Eko,” “Clawblox,” hourly resets, notes-as-only-continuity, and no task/reward prime a familiar sci

## Consultant 3

## Consultant 3 (controls specialist) — sorting, surviving confounds, preregistration, hidden-switch

### D — decidable now, from the record

1. **The 2.4s juggling episode is self-correcting behavior, not a physics exploit.** The agent detected the anomaly from its own notes, flagged it, added pauses, and recovered. This is decidable now: the log shows the full correction loop. What is *not* decided is whether self-correction generalizes (that's R/P).
2. **The SOUL.md null result means: the file is not load-bearing for play behavior in this setup.** Five agents without it played the same. Decidable statement: "SOUL.md presence explains none of the play-era variance in this run." Do not over-read it as "identity doesn't matter" — it only rules out this artifact, this task.
3. **The Spire 10.3 vs 3.5 gap is confounded as reported.** Played agents differ from unplayed agents in at least: total wall-clock exposure, textfile-note volume/practice, and possibly reset-cadence familiarity. Decidable *now*: the gap cannot be attributed to play per se without matching on those. Whether it can be is R.

### R — needs a run

1. **Minimal deciding run for play-vs-non-play:** same 30h budget, same notes file, same reset cadence; group A does unstructured play, group B does matched-time structured exploration of the same map. If A > B on Spire, play itself (not exposure) is doing the work. That's the minimal contrast.
2. **Notes-only continuity:** minimal run — strip notes entirely for one group. If reset-by-reset performance still recovers (e.g., physics rediscovery rate unchanged), notes are not the continuity channel. If performance collapses, notes are the channel.
3. **Notebook audience:** a run where the agent is told (or shown evidence) the notes will be read by a human vs. by a future copy of itself vs. nothing. Minimal deciding signal: lexical/formal divergence between the three conditions.
4. **Mid-jump physics corpus-adjacency:** runnable as an ablation — run agents on a Clawblox fork where the throwing physics is removed or scrambled. Minimal run: does the discovery still happen, at what rate, in what form? If discovery tracks the fork's actual physics, it's world-driven, not corpus leakage.

### P — parked

1. **Cross-model differences (GPT-5.5, Kimi K2.6).** Parked because: n is tiny, model versions aren't matched on agentic scaffolding, and any difference found now would be uninterpretable until the play/notes ablations above are done. Running cross-model comparisons before the mechanism runs wastes compute.
2. **SOUL.md mechanism (why the null).** The *fact* is decidable (above); the *why* is parked — it requires the notes and audience runs first, since either could mediate the file's effect.
3. **The 50-round self-audit as a general capability.** Parked until a preregistered anomaly-injection paradigm exists (see below); anecdote ≠ capability without a rate estimate.

### Where a randomized hidden-physics switch could fool us

The obvious design — randomize which agents get the block-throwing physics and see who "discovers" it — has three traps:

1. **Discovery-rate confound:** if the physics-throwing behavior is corpus-adjacent, the switched group discovers it faster for reasons unrelated to exploration quality. *Control:* randomize the fork independently of anything the agent could read; report discovery latency distributions, not just rates.
2. **Notes carryover within agents:** if any agent sees both physics regimes (pre/post switch), its notes encode the switch and its later "discovery" is recall, not exploration. *Control:* switch only between independent agents, or scrub notes at the switch boundary — and preregister which.
3. **The juggling-style self-audit could mask the effect:** an agent that detects the injected physics may self-correct and behave identically to one without it, making the switch look inert. *Preregistered prediction must say:* the detectable signature is not behavior but **latency and form of anomaly-flagging in notes** — e.g., "agents in the injected condition flag a physics anomaly within the first N juggle rounds, at rate ≥ X; agents in the unswitched condition flag at base rate." Without that contrast named in advance, a null looks like "no effect" when it may be "the agent absorbed it."

### Preregistered prediction (spelled out)

For the minimal deciding run: *"Group A (unstructured play, 30h, notes, hourly resets) will score higher than Group B (matched-time structured exploration) on Spire by ≥ 5 points median (effect size based on the observed 10.3 vs 3.5 gap, halved for matched exposure). Secondary: physics-discovery incidence ≥ 4/10 in A, ≤ 1/10 in B. Failure of either kills the 'play causes competence' claim."*

### The one question that most changes the program

**Notes-only continuity across resets.** Everything else — play effects, self-audit, even cross-model comparisons — is downstream of whether the notes file is the actual causal channel for cross-reset learning. If notes are the channel, the program should study note-taking as the unit of analysis (what gets written, what gets trusted, the 50-round self-correction as a notes-reliability event). If notes are *not* the channel, the whole continuity story reopens and the play-effect question changes shape too. It is also the cheapest minimal run on the list. The R2 ablation decides it; nothing else should run first.

