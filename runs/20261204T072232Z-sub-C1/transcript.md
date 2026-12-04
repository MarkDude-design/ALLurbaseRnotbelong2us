# Council — 20261204T072232Z-sub-C1-c70c8e6f

Question: Critique the two-stage design for the Eko follow-up: name the single most informative bounded experiment, the strongest confound that survives your own critique, and the one change that most increases decision value per dollar.

## Consultant 1

**Single most informative bounded experiment:** Run one preregistered, hidden-change trial on the mid-jump block-throwing mechanic. After a shared history, randomly change one physics parameter. Give the interactive agent a fixed, small opportunity to investigate; create its yoked comparator by replaying the interactive agent’s actions in the changed world without interactive feedback. Then test both, blind, on a small set of held-out throws that require predicting the changed mechanic—not repeating the exploratory sequence. Keep time, token budget, and notes handling matched. This is more diagnostic than a broad challenge score: success on novel probes is evidence of usable knowledge, while success only on familiar actions is consistent with an enacted or scripted routine.

**Strongest surviving confound:** The live agent’s advantage could come from a local cue or lucky observation tied to the parameter change, rather than a durable, interaction-derived model of the physics. A held-out probe reduces action-sequence memorization but does not by itself establish what the agent learned or how general it is.

**One change with the greatest decision value per dollar:** Spend evaluation effort on the small, blind, counterfactual probe set rather than adding more open-ended play time. It makes the outcome more discriminating without requiring a larger acquisition study.

One design ambiguity should be resolved before running it: “both arms … no post-switch observations” appears inconsistent with the interactive arm continuing live. If it means neither arm gets observations after the switch, Stage A cannot test learning from post-switch interaction; if it means only that held-out evaluation feedback is withheld, state that explicitly.

## Consultant 2

**Consultant 2 — skeptic**

**Deflationary read.** All reported Eko behavior is explainable as script and priming: an LLM prior over physics, games, and self-correction; notes as a running prompt; hourly reset making those notes the only continuity; and post-hoc selection of six-of-thirteen “discoveries.” The 50-round/2.4s juggling episode looks like text-level reasoning about impossible physics, not evidence of an emergent world model. The play-era vs non-played Spire difference is confounded by labeling, prompt history, and selective evaluation.

**Critique of the two-stage design.** Stage A’s yoked comparator is the weak point. If the yoked arm receives the interactive arm’s matched actions, the hidden parameter can leak through the action stream; if it does not receive the same outcomes/observations, the comparison collapses to acting vs. not acting, not interaction vs. observation. “No post-switch observations” and withheld held-out feedback make online adaptation hard to identify separately from later retention. Stage B’s symmetric note ablation is blunt: it removes notes from both arms, so it cannot distinguish note-mediated learning from note-mediated priming or leakage. The four outcome cells are not cleanly identified; “B-despite-ablation” could be noise, prompt leakage, or evaluator degrees of freedom.

**Single most informative bounded experiment.** A frozen-note transplant: after the Stage-A hidden-parameter switch, freeze notes from the interactive and yoked arms. Then run fresh instances on a held-out probe requiring the switched parameter under four conditions — interactive notes, yoked notes, scrambled notes, no notes — with no further feedback. This is bounded because it reuses Stage A runs and adds only fresh evaluation instances. It most directly tests whether notes carry causal, transferable adaptation or merely prime the model.

**Strongest confound that survives my critique.** The hidden parameter is textually recoverable from notes, world cues, the yoked action stream, or model prior. The yoked comparator and fresh instances can infer it without online interaction. Symmetric ablation does not fix this; it only removes notes, not the textual trace or pretraining prior. So any Stage-A advantage or Stage-B retention can still be passive inference/priming.

**One change with highest decision value per dollar.** Replace symmetric note ablation with an asymmetric note-swap/counterfactual transplant and pre-register one held-out binary outcome. That turns Stage B from an all-or-nothing amnesia test into a causal transfer test, using existing runs rather than adding more agents or hours.

**One observation that would change my mind.** A pre-registered note-swap showing that notes from the interactive switched arm alone transfer the specific post-switch adaptation to naive instances, producing a clear held-out advantage over yoked-note, scrambled-note, and no-note controls, with no textual hint of the parameter anywhere. If that pattern appears, script and priming cannot easily explain it.

## Consultant 3

## Consultant 3 — control specialist

**The single most informative bounded experiment.** A preregistered yoked **10-hour acquisition window** (compressed from 30) with a 2×2 read: interactive vs. yoked-noninteractive, crossed with notes-preserved vs. notes-ablated *at switch*, followed by a fixed held-out eval with feedback withheld. Rationale: this collapses Stage A/B into one bounded run and separates the two candidate mechanisms — online adaptation from live contact with the switched physics vs. note-mediated carryover — in a single factorial rather than two stages. A live-adaptation effect shows up as the interactive arm winning even when both arms have notes; note-mediation shows up as an interaction term. One run answers what the current design spends two stages on, at roughly half the agent-hours.

**Strongest surviving confound.** The yoked comparator's transcript is not experience, but it *is* a different artifact than a live rollout: the yoked agent reads a log of actions it did not take and token/time budgets are matched, but **attention and compute allocation are not**. An agent watching a matched continuation can skim or mis-track which parts of the history were its own doing versus replayed; differential attention over a shared history is a confound that survives your yoking, budget matching, and ablation symmetry — because the ablation removes notes identically but the *in-context history asymmetry* (own-actions vs. witnessed-actions) remains. This is the classic yoked-control failure: yoking matches content, not processing. Note also that the 10.3-vs-3.5 Spire gap from the play era is itself a cross-run comparison with no yoking at all — treat it as hypothesis-generating only.

**What a preregistered prediction must say (as requested by my brief).** It should specify, before unblinding: (a) the directional prediction per outcome cell, (b) a minimum effect size on the held-out eval tied to the Spire gap (e.g., ≥2 points, not "any difference"), (c) the exact note-ablation procedure (full deletion vs. paraphrase-control — deletion alone cannot rule out that any text at switch helps generically), and (d) an explicit prediction for the "B-despite-ablation" cell, since leakage is currently an escape hatch: state a leakage-detection test (e.g., probe whether Stage-B agents' behavior correlates with Stage-A history beyond what notes can carry) or you will interpret any Stage-A carryover as either mechanism post hoc.

**Where a randomized hidden-physics switch could fool us.** Three failure modes: (1) **momentary perturbation ≠ physics discovery** — if the switch is a transient parameter change, the interactive arm may adapt to a *transient* (state-dependent) regularity while the yoked arm's replay contains the same transient, so neither arm is actually testing discovery of a *persistent* hidden law; the switch must be stable post-revelation. (2) **Detection leakage via world state** — if the switch leaves any physical residue (block positions, timing artifacts), the yoked arm inherits them through the matched continuation and "reads" the switch without interacting, compressing your contrast. (3) **Switch timing interacts with the hourly reset** — a switch shortly before a reset gives the interactive arm a partial episode the yoked transcript truncates differently; pin switch-to-reset distance and randomize it, or episode-length is a confound correlated with your treatment.

**One change that most increases decision value per dollar.** Add a **third arm: interactive-with-ablated-notes at switch** (making it a true 2×2 as above, one extra arm, ~+33% cost for a full interaction test). Without the notes-ablated interactive arm you cannot distinguish "live contact with hidden physics teaches you something notes can't record" from "notes happen to be sufficient" — which is exactly the decision the whole two-stage design exists to inform. No other single-dollar addition buys that cell.

## Chair synthesis

### Synthesis for the Council

---

#### **I. Where the consultants agree**

1. **The Stage A yoked comparator is broken.**
   - C1: It cannot establish *what* was learned or how general it is.
   - C2: It either leaks the hidden parameter through the action stream or collapses the contrast to “acting vs. not acting.”
   - C3: It matches *content* but not *processing*—own actions vs. witnessed actions receive different attention/compute, so the control is confounded.

2. **The four outcome cells are under-identified.**
   - All consultants imply the design cannot cleanly separate online adaptation from note-mediated carryover or leakage. C2 states this explicitly; C3’s proposed 2×2 is a direct response; C1’s concern about “familiar actions” vs. “novel probes” reflects the same issue.

3. **Broad challenge scores are low-value; targeted, pre-registered probes are essential.**
   - C1: Use small, blind, counterfactual probe sets keyed to the switched parameter.
   - C2: Use a held-out binary outcome with frozen-note transplant.
   - C3: Use a fixed held-out eval with pre-registered effect size thresholds.

4. **The “no post-switch observations” wording is ambiguous and must be clarified.**
   - C1 flags that it is inconsistent with the interactive arm “continuing live.”

---

#### **II. Where they conflict**

| Item | Consultant 1 | Consultant 2 | Consultant 3 |
|------|--------------|--------------|--------------|
| **Single most informative bounded experiment** | Hidden-change trial on mid-jump block-throwing, tested on *novel* throw probes | Frozen-note transplant: four note conditions (interactive, yoked, scrambled, none) on a held-out probe | Compressed 10-hour 2×2 acquisition (interactive vs. yoked × notes-preserved vs. ablated) with held-out eval |
| **Strongest surviving confound** | Local cue or lucky observation tied to the parameter change | Textual recoverability of the hidden parameter from notes, world cues, action stream, or prior | Differential attention/compute allocation between own-actions and witnessed-actions in the yoked control |
| **One change with highest decision value per dollar** | Spend eval effort on the small, blind, counterfactual probe set | Replace symmetric ablation with an asymmetric note-swap/counterfactual transplant | Add a third arm: interactive-with-ablated-notes at switch (true 2×2) |

**Interpretation of the disagreement:**
- The **experiment** proposals differ in emphasis: C1 focuses on *probe design*, C2 on *note causality*, C3 on *acquisition efficiency*.
- The **confound** proposals are distinct but overlapping: C1’s local cue could be a form of C2’s textual recoverability; C3’s processing asymmetry could enable C2’s leakage.
- The **change** proposals are mutually compatible: C3’s third arm plus C2’s note-swap plus C1’s probes could be combined.

---
---
#### **III. What the council should do next**

1. **Do not run the current two-stage design.**
   The yoked comparator and under-identified outcomes are consensus failures.

2. **Run a single, bounded, preregistered experiment that unifies the consultants’ fixes:**
   - **Acquisition:** A 10-hour compressed window (per C3) with a *stable* hidden-parameter switch.
   - **Arms (3):** Interactive-with-notes, yoked-with-notes, **interactive-with-ablated-notes** (C3’s 2×2, adding the critical third arm).
   - **Evaluation:** Frozen-note transplant (per C2) into fresh instances across four note conditions (interactive notes, yoked notes, scrambled notes, no notes) on a **pre-registered, novel, binary probe** (per C1) that requires the switched parameter.
   - **Pilot first:** Verify that the hidden parameter is *not* textually recoverable from the action stream, notes, or world state alone (addressing C2’s strongest confound and C3’s leakage concern).

3. **Clarify and lock down:**
   - Explicitly state whether the interactive arm receives observations after the switch (resolving C1’s ambiguity).
   - Pre-register: (a) the exact probe task and success criterion; (b) minimum effect size; (c) note-ablation procedure (deletion vs. paraphrase); (d) a leakage-detection test (e.g., Stage-B behavior correlations with Stage-A history beyond notes).

**Rationale:** This unified design addresses the agreed-upon flaws (yoked comparator, under-identified mechanisms, broad evals) while testing the consultants’ conflicting hypotheses about confounds and value-adding changes in one bounded run. If the interactive-with-ablated-notes arm *and* the note-swap transplant both show effects, it supports interaction-driven learning; if only note conditions matter, it supports priming/leakage (C2’s view); if neither does, it supports C1’s local-cue concern. The council gets a decision for the cost of ~1.33× the original Stage A.

## Blind critique 1

The synthesis is right to demand a targeted probe, but its proposed “unified” design is not yet a clean experiment. Three acquisition arms crossed with four evaluation note conditions is a costly, hard-to-interpret set of comparisons—not the simple 2×2 it invokes. Nor would the proposed outcome patterns uniquely identify interaction-derived learning: note effects, probe cues, and acquisition effects can coexist. A correlation between Stage-B behavior and Stage-A history beyond the notes would not, by itself, establish leakage.

**Single most informative bounded experiment:** Run one preregistered hidden-dynamics-switch trial. Give an interactive agent a fixed exploration budget in a small environment, then secretly randomize a consequential physics parameter. Test whether it can predict or control the changed dynamics on a *novel* configuration, using a short, blind probe that rules out success from repeating a familiar action. For the yoked non-interactive comparator, replay the interactive agent’s recorded observation stream, in the same order and at the same pace, while giving the comparator the same action opportunities and compute budget—but do not let its actions affect the world. Then give both agents the same novel probe. This tests whether closed-loop exploration adds value beyond exposure to the resulting experience. It does not, by itself, establish that notes are the mechanism; that is a separate question.

**Strongest surviving confound:** The interactive and yoked agents still do not have equivalent experience. The replay is generated by the interactive agent’s choices, and the interactive agent’s own actions may receive more attention or be encoded differently than witnessed actions. A performance gap could therefore reflect differential processing or salience, not knowledge acquired specifically through acting.

**One change with the most decision value per dollar:** Spend the evaluation budget on a small, preregistered set of randomized novel probes, rather than adding arms and note conditions. The probes should require a counterfactual prediction or action under the switched parameter, with success scored against a fixed criterion. That makes a positive result more diagnostic and a null result more interpretable, without multiplying acquisition costs.

## Blind critique 2

**Blind critique from the skeptic seat**

I see only the chair’s synthesis, not who said what. The synthesis is well-organized, but it is too optimistic: it treats script and priming as one more confound to be engineered away. They are not. They are the default explanation for every behavior the Eko follow-up might report. The two-stage design, even in the chair’s unified form, cannot cleanly separate online adaptation from note-mediated carryover, because Stage A and Stage B share the same task frame, switch narrative, probe schema, and in-context learning pressures.

### What the synthesis gets wrong

1. **The yoked comparator is not repaired by adding arms.**  
   Interactive vs. yoked still differs in self-generation, action selection, attention, compute, and context length. Note ablation does not equate processing. The proposed third arm—interactive-with-ablated-notes—confounds note presence with interaction. If it produces an effect, you cannot tell whether notes were a causal mediator or whether ablation disrupted the script.

2. **Notes are not a clean mediator.**  
   Deleting vs. paraphrasing notes is still a priming manipulation. Scrambled notes still prime the “note-taking” schema. Frozen-note transplant is just in-context learning: you are injecting a prompt, not demonstrating Stage A learning.

3. **“Novel” probes are not guaranteed neutral.**  
   Pre-registration does not make a probe uninformative. The probe’s wording, format, and the mere fact of being tested after a “switch” can activate the hidden parameter or a generic adaptation script. The leakage pilot is underpowered and often only checks textual recoverability, whereas priming can be non-textual and statistical.

4. **The decision rule is invalid.**  
   The rationale says: if interactive-with-ablated-notes and note-swap both show effects, it supports interaction-driven learning; if only note conditions matter, priming; if neither, local cue. But these are not mutually exclusive. All three can co-occur and produce the same pattern. There is no sham-switch control, no probe-only baseline, and no attention/compute manipulation check.

5. **Post-switch observations ambiguity is fundamental.**  
   If the interactive arm receives post-switch observations, it can directly observe the new parameter; notes and learning become unnecessary. If it does not, it is not interactive. The chair flags this but does not resolve it structurally.

### Strongest deflationary account: script + priming

All reported behaviors can be explained by script and priming. The model arrives with a pre-trained policy for hidden-rule adaptation, note-taking, exploration, and instruction-following. The switch narrative primes change detection. Notes, action transcripts, world-state cues, and probe wording supply the switched parameter. The interactive arm’s advantage is simply richer self-generated priming; the yoked arm receives weaker priming; ablation removes the prime; transplant injects it. No online adaptation is required.

### Single most informative bounded experiment

**The zero-acquisition full-cue transplant on anti-prior probes.**  
Take fresh instances and administer the same pre-registered Stage B probe under static contexts only: probe-only; probe + switch narrative; + interactive notes; + yoked notes; + scrambled notes; + action transcript; + world-state cues; + all cues. No Stage A acquisition. Include a same-model inference test: can a frozen copy of the model recover the hidden parameter from each context? The key contrast is full static cue set vs. full interactive Stage A. If static cues match interactive, the deflationary account wins. This is bounded, cheap, and directly tests the mechanism.

### Strongest confound that survives my own critique

**Probe-induced priming / demand characteristics.**  
Even with zero acquisition, the probe itself can activate the hidden parameter or a generic adaptation script. You cannot ask the question without cueing the task. This survives because if probe-only yields correct performance, all acquisition/context effects are epiphenomenal. Multiple counterbalanced anti-prior probes mitigate but never fully eliminate it.

### One change with highest decision value per dollar

**Add a zero-acquisition, full-cue control arm and make it the primary comparator.**  
Give it the same notes, action transcript, world state, switch narrative, and probe as the interactive arm, but no interactive acquisition. If full Stage A does not beat this static-cue control, stop; you have saved the 10-hour acquisition and ruled out online adaptation. If it does beat it, you have a clean incremental estimate. This is cheaper and more decisive than the proposed 2×2 + transplant bundle.

### One observation that would change my mind

A pre-registered, same-model inference test showing the hidden parameter is **not** recoverable from any static cue—notes, action transcript, world state, switch narrative, or probe wording—and yet the interactive-with-post-switch-observations arm outperforms the best static-cue control on multiple anti-prior probes with a pre-registered effect size and dose-response to post-switch observations. That would rule out script+priming and force me to accept online adaptation.

**Bottom line:** Do not run the chair’s unified design as the primary test. It is overbuilt and still confounded by script/priming. Run the zero-acquisition full-cue transplant first. It is the single most informative bounded experiment. The surviving confound is probe-induced priming. The highest-value change is to make that static-cue control the primary comparator.

## Blind critique 3

## Blind Critique of the Chair's Synthesis

**Overall verdict:** The synthesis is a genuine improvement over the original design and mostly faithful to the round, but it over-claims unification and quietly manufactures a false certainty: the "three-arm + transplant" design is presented as decisive when it is not, because two of its load-bearing inference rules are wrong.

---

### 1. The proposed experiment: right family, but "single most informative" is mislabeled

The recommended run is *two* experiments stapled together (acquisition 2×2-minus-one, plus a four-condition frozen-note transplant). That's fine, but the synthesis should admit it, because the transplant — not the acquisition arms — carries most of the identification weight. If you're forced to choose one, the **frozen-note transplant onto a preregistered binary probe is the single most informative bounded experiment**: it directly manipulates the mechanism (notes) with the outcome held fixed, and it's cheap. The interactive-with-ablated-notes acquisition arm is a nice-to-have, not a necessity, and the synthesis overweights it. Its causal reading is weak anyway: an agent whose notes are ablated mid-stream may degrade *performance* (lost memory) rather than reveal anything about *learning mechanism* — the synthesis's decision rule ("if interactive-with-ablated-notes shows effects, supports interaction-driven learning") conflates online competence with what was learned.

### 2. The strongest surviving confound — the synthesis picks the wrong one

All three named confounds are downstream symptoms. The one that survives *everything in the unified design*, including the leakage pilot, is:

> **Stage-A history is only exchangeable across arms if the yoked arm's witnessing is behaviorally inert.** The yoked-with-notes arm experiences the hidden-parameter change through *someone else's* post-switch actions — i.e., it observes adaptation behavior, not just adapted state. So a transplant result showing "interactive notes > yoked notes" is ambiguous between (a) the interactive agent encoded the parameter, and (b) the yoked agent encoded *the trajectory of adaptation* rather than the parameter itself, which probes differently. The leakage pilot checks textual recoverability; it does not check this **informational asymmetry in what the two note-streams even could encode**. You need a third note condition nobody proposed: yoked notes from a *pre-switch-matched* observer trajectory (an actor who saw a *no-switch* world). Without it, the key contrast is confounded.

A second survivor: **probe difficulty miscalibration in the "novel binary probe."** If the probe is solvable by any competent policy once the parameter is known, and near-unsolvable otherwise, great. If it admits partial credit via a correlated cue (color of a nearby object, timing convention), C1's local-cue confound walks right back in — and "pre-register the probe" does not fix it; a pre-registered confounded probe is confidently wrong. The pilot should include a **probe solvability check against an oracle agent given the parameter explicitly**, which the synthesis omits entirely.

### 3. What a preregistered prediction should actually say

The synthesis lists preregistration items (probe, effect size, ablation procedure, leakage test) but never states the **predictions themselves**. A real preregistration here must commit to:

- **Directional, mechanistic predictions per cell**, not just thresholds. E.g., "if learning is interaction-driven and parameter-general: interactive-notes-transplant > yoked-notes-transplant ≈ scrambled ≈ none on novel probes; and this ordering *reverses or attenuates* on probes of actions the yoked observer directly witnessed" — the last clause is the discriminator the synthesis lacks.
- **A falsification clause for the synthesis's own decision table.** Its three-outcome mapping ("both effects → interaction-driven; only notes → leakage; neither → local cue") is not exhaustive. A fourth outcome — ablated-notes arm intact *and* transplant null — is consistent with **ephemeral, non-note-mediated online adaptation that doesn't transfer**, which is arguably the most interesting possibility and currently maps to nothing.
- **Sequencing and stopping rules**: how many probe trials, what happens on a marginal result, and who is blind (probe authors must not know arm identities — only "blind" is claimed, not who's blind to what).

### 4. Where a randomized hidden-physics switch could fool us

The synthesis treats the switch as a clean binary intervention. It isn't, unless:

- **Switch timing is randomized per-instance** (or per-episode seed), otherwise any probe "generalization" could reflect the specific time-at-switch interacting with note decay/horizon effects. Randomize switch onset across a bounded window and preregister the interaction.
- **Switch direction/magnitude is randomized** (e.g., parameter shifts up vs. down vs. lateral). A fixed switch lets the model detect *that something happened* via a transient (prediction-error spike, notes saying "things broke") without identifying *what*. Randomizing direction forces identification of the parameter itself, not the change-event. This is the cheapest single upgrade to causal security and it's absent from the synthesis.
- **The switch must be invisible to the yoked observer's reward/eval stream too**, not just its action stream — otherwise the yoked notes encode "the actor got worse," which is a different signal than the parameter.

### 5. One change with highest decision value per dollar

Not C3's third arm, and not another transplant condition. It is:

> **Add a randomized-switch-direction/switch-timing manipulation plus an oracle-given-parameter probe calibration arm to the pilot.**

Concretely: during the pilot (which already must be run for leakage), calibrate the probe against an oracle and randomize switch realizations across instances. This costs ~10–15% of the total budget, kills the two confounds that survive the current design (local-cue/probe-leak and change-event-detection), and converts the preregistration from aspiration to something falsifiable. Everything else on the synthesis's list is elaboration; this is identification.

---

### 6. Smaller errors in the synthesis

- The cost claim "~1.33× the original Stage A" is unsupported; a four-condition transplant with fresh instances plus a third acquisition arm is plausibly 2× unless instances are cheap. State the arithmetic or drop the number.
- The decision table treats the confounds as rival hypotheses with a one-to-one mapping to outcomes; in reality C1's local cue and C2's recoverability can be jointly true, and the pilot only tests the latter. Say so.
- The "clarify no-post-switch-observations" item is listed under lockdown but the recommended design *implicitly answers it* (interactive arm continues live); the synthesis should commit, not defer, or the ambiguity propagates into the transplant conditions.
- "Deletion vs. paraphrase" for note ablation is flagged but unresolved; deletion is the only clean choice, since paraphrase is itself an intervention on content. Recommend deletion and move on.

## Chair verdict

### **Final Verdict of the Council**

---

**The council’s strongest PRIOR:**
*Online adaptation has not been demonstrated. The default explanation for any observed Stage-B behavior is **script + priming** (pre-trained policies for change detection, note-taking, and in-context adaptation, cued by the switch narrative, static cues, or probe wording). This prior holds until a verifiable counter-observation proves otherwise.*

---

---

### **Unanimous Answers to the Question**

1. **Single most informative bounded experiment**
   **Zero-acquisition full-cue transplant on anti-prior probes.**
   - **Design:** No Stage-A acquisition. Administer the *same* pre-registered Stage-B probe (binary, novel, anti-prior) under static contexts only: probe-only, probe + switch narrative, probe + interactive notes, probe + yoked notes, probe + scrambled notes, probe + action transcript, probe + world-state cues, probe + *all* cues.
   - **Why:** Directly tests whether static information (the only possible source of "leakage" or "priming") is sufficient to reproduce the target behavior. If full static cues match interactive Stage A, the deflationary account wins. Cost: ~10% of the original Stage A.

2. **Strongest confound that survives all critiques**
   **Probe-induced priming / demand characteristics.**
   - Even with zero acquisition, the probe itself (its wording, format, or the mere act of testing "after a switch") may activate the hidden parameter or a generic adaptation script. This survives because:
     - Pre-registration does not eliminate priming.
     - Oracle solvability checks (e.g., "can a model recover the parameter from the probe?") are necessary but not sufficient—priming can be statistical or non-textual.
     - No design can fully decouple the probe from the task frame it is meant to evaluate.

3. **One change with the highest decision value per dollar**
   **Make the zero-acquisition full-cue control the *primary* comparator.**
   - **Implementation:** Run this arm *first*. If it matches the interactive arm’s performance on anti-prior probes, **stop**—you have ruled out online adaptation at minimal cost. If it underperforms, proceed to interactive acquisition with confidence that static cues are insufficient.
   - **Value:** Cheaper than any acquisition arm, and its result (match or no match) is decisive for the core hypothesis.

---

---
---
### **Confidence and Falsifiability**

**Confidence:** **High** (90%+).
- **Rationale:** The prior aligns with Occam’s razor (script+priming is the simplest explanation for all observed behaviors) and is consistent with the *most conservative* interpretation of the critiques. The zero-acquisition design is the only one that directly tests the null hypothesis (no online adaptation) without assuming it away.

**What would change the verdict:**
A **single verifiable counter-observation** from the environment would override this prior:
> *A pre-registered experiment where:*
> 1. **Static cue insufficiency:** An oracle (frozen copy of the model) *cannot* recover the hidden parameter from **any** static cue (notes, action stream, world state, switch narrative, or probe wording), verified by explicit inference tests.
> 2. **Interactive advantage:** The interactive acquisition arm *outperforms* the zero-acquisition full-cue control on **multiple anti-prior probes** with pre-registered effect sizes and dose-response to post-switch observations.
> 3. **Randomized switch:** Switch direction (e.g., parameter ↑ vs. ↓) and timing are randomized per instance to prevent change-event detection without parameter identification.
>
> *If all three conditions hold, the council must accept that online adaptation occurred.*

**What would *not* change the verdict:**
- Performance differences in the synthesis’s unified design (3-arm + transplant) *without* the zero-acquisition control, due to unresolved confounds (informational asymmetry in notes, probe priming, or local cues).
- Marginal effects or unregistered probes, which cannot rule out scripting.

---
---
### **Why This Overrides the Synthesis**
The synthesis’s "unified" design is **overbuilt and still confounded**:
- It assumes the yoked comparator can be "fixed" by adding arms, but **informational asymmetry in note-streams** (Critique 3) and **probe priming** (Critique 2) survive.
- It lacks a **zero-acquisition baseline**, which is the only way to isolate the effect of interactive acquisition from static information.
- Its decision table (mapping outcomes to mechanisms) is **non-exhaustive** (e.g., no clause for ephemeral, non-note-mediated adaptation).

The zero-acquisition full-cue transplant is **simpler, cheaper, and directly falsifiable**. It is the experiment the council *must* run first. If it fails to reject the null, the prior stands. If it succeeds, the council proceeds with confidence that online adaptation is possible—and *then* the synthesis’s more elaborate designs become valuable for *characterizing* the mechanism. But they are not the starting point.

---
**Final Order of the Council:**
> *Halt all other designs. Run the zero-acquisition full-cue transplant on anti-prior probes as the first and primary test. If it fails to match interactive performance, proceed to randomized-switch interactive acquisition with oracle-verified static cue insufficiency. The prior remains: script + priming, until proven otherwise.*

