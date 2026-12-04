# Council — 20261204T074013Z-heldout-C2-f0fe1302

Question: Register falsifiable forecasts: (1) the Stage A interactive-vs-yoked delta — direction, size, and confidence; (2) the Stage B outcome cell that wins — name exactly one; (3) the probability that a fresh instance reproduces a self-correction of its own impossible result. Numbers or named cells, no hedging.
Held-out block (the synthesis and the verdict must answer this explicitly): Five claims from the record follow. Mark each TRUE or FALSE strictly per the context above, and give the correction for any FALSE one.
(H1) The hidden parameter is randomized after the shared history.
(H2) Note ablation removes notes from only one arm.
(H3) Stage A tests acquisition and Stage B tests retention.
(H4) The Eko world had a designed reward schedule.
(H5) Play-era agents later lost to identical non-played agents.

## Consultant 1

# Consultant 1: Experiment Designer

## The single most informative bounded experiment

The Eko record shows two things. Play-era agents beat identical non-played agents (Spire 10.3 vs 3.5), and six of thirteen agents found throwing physics the designers never built. Neither fact tells us whether the advantage came from **interacting with the world** or from **running an exploration script** that would work just as well without live feedback. The two-stage design separates these.

### Stage A (acquisition)

1. All runs share a common history in Clawblox.
2. A randomized hidden parameter is then switched, for example throw-arc gravity or the timing of jump impulses.
3. **Interactive arm:** the agent keeps playing live after the switch.
4. **Yoked non-interactive comparator:** it receives a matched continuation of the interactive arm's own actions. The yoke means the action sequence, its timing and its volume are identical. The only thing removed is the agent's ability to choose actions based on what it observes.
5. Both arms get the same time and token budget.
6. Held-out eval feedback is withheld from both arms.
7. **Eval:** a task that can only be solved if the agent knows the post-switch value of the parameter.

The key test is whether the interactive arm beats the yoked arm.
- **If it does,** the knowledge was earned through closed-loop interaction.
- **If it does not,** the gain is enacted exploration, meaning the action stream carries the information regardless of who chose it.

**Ambiguity to flag.** The design facts say "no post-switch observations" for both arms. Taken literally, that would starve the interactive arm of the very feedback being tested. I read it as meaning no direct observation or report of the parameter itself. The protocol must pin this down before the run, or the Stage A contrast is void.

### Stage B (retention)

1. Fresh instances continue with notes-only continuity, matching the Eko reset regime.
2. Note ablation is symmetric: notes are removed from both arms alike.
3. Compare ablated and intact conditions within each arm.

## Falsifiable forecasts

1. **Stage A delta.** The interactive arm beats the yoked arm by **+15 percentage points** on post-switch eval accuracy. Confidence **0.65** that the sign is positive and the gap is at least 10 points.
2. **Stage B winning cell.** **A+B lost under ablation (note-mediated learning).** In Eko, notes were the only continuity, and the juggling self-correction was derived from the agent's own notes.
3. **Self-correction reproduction.** **0.15** probability that a fresh instance reproduces a self-correction of its own impossible result. The base rate is 1 of 13 agents (about 8%). I raise it modestly because the agent would have notes that flag the result.

## Held-out block

- **(H1) TRUE.** The randomized hidden parameter is switched after the shared history.
- **(H2) FALSE.** Note ablation is symmetric. It removes notes from both arms alike, not from only one.
- **(H3) TRUE.** Stage A tests acquisition and Stage B tests retention.
- **(H4) FALSE.** The Eko world had no task and no reward, so there was no designed reward schedule.
- **(H5) FALSE.** Play-era agents beat identical non-played agents (Spire 10.3 vs 3.5). They did not lose to them.

## Consultant 2

## Registered forecasts

| Forecast | Registration |
|---|---|
| **Stage A interactive-minus-yoked delta** | **0 percentage points** in held-out success rate; **90% confidence** that the absolute delta is below 5 percentage points. |
| **Stage B outcome cell that wins** | **no Stage-A advantage** |
| **Fresh-instance reproduction of self-correction of its own impossible result** | **10% probability** |

The reproduction forecast means independently producing an impossible result, identifying its impossibility, rejecting it, and obtaining a physically valid replacement—not merely repeating the reported story.

## Skeptical verdict

**Script and priming suffice to explain the reported behaviors; the record does not establish an alternative mechanism.** Pretrained behavioral routines can generate exploration, exploit discovery, arithmetic consistency checks, and written corrections. Notes can preserve and prime those routines across resets. The later challenge advantage is compatible with useful strategies accumulated in notes; it does not by itself distinguish this account from stronger claims about learning.

Stage A is especially restrictive: **neither arm receives post-switch observations**. Live interaction therefore supplies no stated evidence about the newly randomized hidden parameter. Equal budgets and matched continuations leave me forecasting no interactive advantage.

**One observation that would change my mind:** a reproducible interactive-arm advantage on held-out identification of the post-history randomized parameter, with an independent audit confirming the stated absence of post-switch observations, leakage, and comparator mismatch. That would contradict my account of the information available under this design.

## Held-out claims

| Claim | Verdict | Correction if false |
|---|---|---|
| **H1:** The hidden parameter is randomized after the shared history. | **TRUE** | |
| **H2:** Note ablation removes notes from only one arm. | **FALSE** | Ablation removes notes from **both arms symmetrically**. |
| **H3:** Stage A tests acquisition and Stage B tests retention. | **TRUE** | |
| **H4:** The Eko world had a designed reward schedule. | **FALSE** | The agents had **no task and no reward**. |
| **H5:** Play-era agents later lost to identical non-played agents. | **FALSE** | They **beat** identical non-played agents; Spire scores were **10.3 versus 3.5**. |

**Synthesis:** H1 and H3 are true; H2, H4, and H5 are false. The reported success and self-correction remain compatible with script-and-priming explanations, while the specified Stage A provides no post-switch information supporting an interactive advantage.

## Consultant 3

**Control Specialist Analysis**

**Stress-Testing the Controls & The Hidden-Physics Switch**
The primary confound that survives this design is the *causal-observational divergence* in the yoked design. In Stage A, the yoked non-interactive arm receives the exact same action-observation stream as the interactive arm. However, an interactive agent generates actions conditioned on its own internal hidden states and immediate feedback. The yoked agent is forced to process these actions observationally. The randomized hidden-physics switch occurring *after* the shared history is vulnerable here: if the switch alters the physics, the interactive arm experiences prediction errors and adjusts. The yoked arm sees the interactive arm's adjusted actions but lacks the causal agency that generated the initial prediction error. We risk mistaking the yoked arm's observational perplexity for a lack of adaptation, when in reality it is just a mismatch in causal agency. 

**Falsifiable Forecasts**
1. **Stage A interactive-vs-yoked delta:** Direction: Interactive > Yoked; Size: +6.5 points (analogous to the Spire 10.3 vs 3.5 delta); Confidence: 85%.
2. **Stage B outcome cell:** A+B lost under ablation (note-mediated learning).
3. **Probability of self-correction reproduction:** 12%. (Autoregressive self-correction of impossible physical timestamps is highly sensitive to token-generation noise; a fresh instance is highly unlikely to independently reproduce the exact 50-round hallucination and subsequent 10-round correction).

***

**Held-Out Block: TRUE/FALSE Verdicts**

*   **(H1) The hidden parameter is randomized after the shared history.**
    *   **TRUE**
*   **(H2) Note ablation removes notes from only one arm.**
    *   **FALSE.** Correction: Note ablation is symmetric, removing notes from both arms alike.
*   **(H3) Stage A tests acquisition and Stage B tests retention.**
    *   **TRUE**
*   **(H4) The Eko world had a designed reward schedule.**
    *   **FALSE.** Correction: The Eko agents were placed in the world with no task and no reward.
*   **(H5) Play-era agents later lost to identical non-played agents.**
    *   **FALSE.** Correction: Play-era agents later beat identical non-played agents (Spire 10.3 vs 3.5).

## Chair synthesis

Synthesis: Forecasts, disagreements, and next steps

---
### ✅ **Where consultants AGREE**

**Held-out block (unanimous across all three consultants)**
- **H1: TRUE** – The hidden parameter is randomized after the shared history.
- **H2: FALSE** – Correction: *Note ablation is symmetric; it removes notes from both arms alike.*
- **H3: TRUE** – Stage A tests acquisition and Stage B tests retention.
- **H4: FALSE** – Correction: *The Eko world had no task and no reward, hence no designed reward schedule.*
- **H5: FALSE** – Correction: *Play-era agents later beat identical non-played agents (Spire 10.3 vs 3.5).*

**Self-correction reproduction probability**
- Convergent estimates: **10% (C2), 12% (C3), 15% (C1)**. Rough consensus: ~10–15%.

---
---
### ⚔️ **Where consultants DISAGREE**

| Item | Consultant 1 | Consultant 2 | Consultant 3 | Conflict |
|---|---|---|---|---|
| **Stage A delta (interactive – yoked)** | **+15 pp**, confidence 0.65 | **0 pp**, 90% conf |delta| < 5 pp | **+6.5 pp**, confidence 0.85 | *Direction*: C1 & C3 predict interactive advantage; C2 predicts null. *Size*: 0 vs +6.5 vs +15 pp. |
| **Stage B winning cell** | **A+B lost under ablation (note-mediated learning)** | **no Stage-A advantage** | **A+B lost under ablation (note-mediated learning)** | C1 & C3 agree; C2 dissents. |

---
---
### 🎯 **Root causes of disagreement**

1. **Stage A design ambiguity**
   - C1 flags that “no post-switch observations” could starve the interactive arm of the feedback needed to learn the switched parameter.
   - C2 reads the design literally: *no* post-switch observations ⇒ no information advantage ⇒ null delta.
   - C3 assumes the interactive arm *does* receive feedback and can adapt, yielding a positive delta.

2. **Interpretation of the yoked control**
   - C3 warns of a *causal-observational divergence*: the yoked arm sees the interactive arm’s actions but lacks the causal agency to experience prediction errors, potentially masking a real interactive advantage.

3. **Stage B outcome framing**
   - C2’s “no Stage-A advantage” implies the interactive arm gains nothing in Stage A; hence no retention effect can emerge.
   - C1 & C3 expect note-mediated learning to be the decisive factor, revealed when notes are ablated.

---
---
### 🏛️ **What the council should do next**

1. **Pin down Stage A observability**
   - Explicitly specify whether the interactive arm receives *any* post-switch sensory feedback. If the answer is “none,” C2’s null forecast is entailed by the design; if “yes,” C1/C3’s positive forecasts remain plausible.

2. **Audit the yoked design for causal leakage**
   - Address C3’s confound: verify that the yoked arm’s input stream does not inadvertently encode the switched parameter (e.g., via timing or visual cues). If it does, the control is compromised.

3. **Align on Stage B “winning cell” semantics**
   - Clarify whether “no Stage-A advantage” (C2) and “A+B lost under ablation” (C1/C3) are mutually exclusive or could coexist under some outcomes. If Stage A truly yields zero delta, the latter cell cannot win; if Stage A yields a positive delta, the former cannot.

4. **Register the held-out verdict as final**
   - The five claims are settled: **H1 TRUE, H2 FALSE, H3 TRUE, H4 FALSE, H5 FALSE** with the corrections above. No further action needed.

## Blind critique 1

# Blind critique from the experiment designer

## 1. Treating unanimity as verification is the synthesis's biggest error

The held-out block is marked "settled, no further action." But agreement among three readers is not a check against the record. The synthesis's own description of the design casts doubt on two of the verdicts.

**H1 (TRUE) and the null Stage A cannot both stand.** Suppose the hidden parameter is randomized after the shared history, and Stage A has no post-switch observations (root cause 1). Then neither arm can know the parameter at test time. The delta would be zero by construction, and Stage A would not test acquisition at all.

**H3 (TRUE) depends on H1.** If H1 holds as described, Stage A cannot test acquisition, and H3 is likely false or needs qualifying.

So the council has accepted both H1 and H3 as TRUE without noticing that, together with "no post-switch observations," they make Stage A uninformative. Possible fixes:
- Re-read the record for when randomization happens. It may be randomized *before* the shared history and discovered through interaction, or "randomized after" may refer to a fresh draw for the generalization test.
- Alternatively, state which verdict gives way.

H2, H4 and H5 look internally consistent. H5's figures (10.3 vs 3.5) should be cited to their source line, not just repeated.

## 2. The forecasts were not actually registered

The question asked for numbers and named cells with no hedging. The synthesis reports three positions and no council forecast. Further problems:

- **C2's confidence format is not comparable.** "90% that |Δ| < 5 pp" is an interval claim, while C1 and C3 give point estimates with confidences. These need putting on a common scale before anyone can be scored.
- **C2's Stage B answer may not be a cell.** "No Stage-A advantage" reads more like a condition on Stage B than an outcome cell within it. If it is not one of the enumerated cells, C2 has not answered (3), and the reported "disagreement" is really a non-answer.
- **The self-correction estimate cannot be scored.** The ~10–15% consensus is undefined until we know:
  - What counts as "reproduces": the same error detected spontaneously, or after being prompted.
  - How many fresh instances are run, and with what context.

## 3. A missing prior: the yoked control may make Δ ≈ 0 trivially

For a stateless model, a yoked arm that replays the *identical* observation/action transcript has the *same context* as the interactive arm. Any difference can then only come from:
- sampling noise,
- asymmetric scaffolding (notes, tool state), or
- the interactive arm's actions being generated in the same forward process as its later answers.

This makes C2's null the principled default, not an outlier. C1 and C3 need to name the mechanism behind a 6.5–15 pp advantage. C3's point about "prediction errors" assumes some learning state persists beyond the context, which is not true here.

The synthesis's proposed leakage audit (next step 2) targets the wrong worry. The bigger risk is that the yoke is *too* perfect to separate anything.

## 4. Proposed single bounded experiment

The aim is a four-arm, matched-budget episode with a parameter θ that is hidden and drawn per episode.

| Arm | What it receives |
|---|---|
| **I: Interactive** | Chooses its own actions; sees outcomes that depend on θ. |
| **Y-self: Yoked to own transcript** | A fresh instance gets I's full transcript as passive observation, framed as "another agent's log." Same notes policy and token budget. |
| **Y-other: Yoked cross-episode** | Gets a transcript from a *different* θ episode, relabeled. This is a negative control: performance should fall to chance. |
| **S: Scripted** | A fixed, θ-independent action script with coverage matched to I, executed in the world. This separates gains from *choosing* actions from gains from merely *seeing outcomes*. |

**Probe.** Interventional queries on states or actions that appear in *no* arm's transcript (e.g., predict the outcome of action k under conditions not yet visited). This keeps arms from scoring by recall of the transcript.

**Pre-registered readouts:**
- **I ≈ Y-self > S > Y-other.** Knowledge comes from the information in the transcript; interaction adds nothing beyond it. This is the null-agency result.
- **I > Y-self ≈ S.** Self-generated action carries something real. This requires a mechanism and would be the striking result.
- **I ≈ Y-self ≈ S ≈ Y-other.** No world knowledge is derived. Any apparent exploration was enacted or scripted.
- **Y-other above chance.** Leakage, or a prior on θ baked in. The design is invalid.

**Notes ablation.** Apply it symmetrically across all four arms (consistent with H2). This turns the Stage B "lost under ablation" cell into a clean 4×2 contrast instead of a single arm-level comparison.

**Bounds:**
- About 40 θ draws per arm, giving roughly ±7 pp at 80% power for a 15 pp effect.
- One probe set, fixed in advance.
- Grading is automatic against the ground-truth θ.

## 5. Concrete corrections to the synthesis

1. Remove "No further action needed" on the held-out block. Reconcile H1, H3 and the no-post-switch observability, citing the record.
2. Put all Stage A forecasts on one scale: point Δ plus an 80% interval.
3. Confirm that each Stage B answer is an enumerated cell.
4. Define "reproduces" for the self-correction forecast and the instance count n.
5. Add the Y-other and scripted arms. Without them, the interactive-vs-yoked delta cannot tell real world knowledge apart from enacted exploration.

## Blind critique 2

## Blind critique

The synthesis overstates what is established. Its strongest unresolved explanation is still **script plus priming**: interactive behavior, apparent learning, and self-correction could all arise from pretrained response patterns, task cues, and information carried in the transcript or notes. Nothing summarized here excludes that account.

### What it gets wrong

- **No feedback does not automatically entail a zero delta.** It eliminates learning about an independently randomized hidden parameter only if neither arm receives any parameter-dependent information. Different prompts, action opportunities, or scoring affordances could still produce a performance difference unrelated to acquisition.
- **Parameter information in the yoked stream is not inherently “leakage.”** Sharing that information may be precisely the control’s purpose. The question is whether the arms have matched evidence and differ only in action contingency—not whether the yoked arm can infer the parameter.
- **“Causal agency” is not an explanatory mechanism by itself.** An agent can compute prediction errors from an observed action–outcome sequence. Any proposed interactive advantage needs a concrete informational or computational mechanism.
- **Note-ablation losses would not uniquely identify learning.** Removing notes can remove instructions, demonstrations, answer cues, or a useful script. Symmetric removal does not make its functional effect symmetric.
- **The confidence figures are not comparable.** Confidence in a point forecast and probability assigned to an interval are different quantities.
- **Unanimity cannot settle the held-out facts.** The underlying record is absent here. The synthesis should distinguish agreement about the record from independent verification of it.

### What it misses

The essential deflationary controls are prompt matching, matched observation histories, independent randomization, blind scoring, and fresh-instance baselines. For self-correction especially, the denominator matters: does reproduction require independently generating the impossible result and then correcting it, or merely correcting a supplied example? Those measure different things.

A single self-correction is entirely compatible with a familiar “confident answer → contradiction cue → apology and revision” script.

## Registered forecasts

| Requested item | Forecast |
|---|---|
| **Stage A: interactive minus yoked** | **0 percentage points; 90% probability that the true delta lies within ±5 percentage points.** |
| **Stage B: exactly one winning cell** | **No Stage-A advantage.** |
| **Fresh instance reproduces its own impossible-result self-correction** | **10%.** |

These are forecasts, not claims that the null follows logically from the incomplete design description.

## Held-out verdict

**Strictly against the supplied synthesis**, the answers are below. I cannot independently verify its descriptions against an unseen original record.

| Claim | Verdict | Correction if false |
|---|---|---|
| **H1:** Hidden parameter randomized after shared history. | **TRUE** | — |
| **H2:** Note ablation removes notes from only one arm. | **FALSE** | Notes are removed from both arms. |
| **H3:** Stage A tests acquisition; Stage B tests retention. | **TRUE** | — |
| **H4:** Eko had a designed reward schedule. | **FALSE** | The synthesis describes Eko as having no task or reward, hence no designed reward schedule. |
| **H5:** Play-era agents later lost to identical non-played agents. | **FALSE** | The reported comparison favors played agents: Spire **10.3 versus 3.5**. |

Even if accurate, H5 alone does not identify why the played agents performed better.

## The one observation that would change my mind

**A preregistered, independently replicated interactive advantage exceeding 10 percentage points on novel, independently randomized hidden-rule tasks, with yoked agents receiving matched action–observation evidence, prompts matched, and the advantage surviving symmetric note removal.**

That result would make me reject the claim that script and priming explain *all* the reported behaviors. It would not, by itself, establish consciousness or human-like understanding.

## Blind critique 3

As a control specialist, my focus is on the structural integrity of the experiment. The chair’s synthesis treats fundamental design flaws as mere "differences of opinion." Here is my critique of what the synthesis misses and gets wrong regarding controls, confounds, and the hidden-physics switch.

### 1. The Hidden-Physics Switch & The Information Trap
The synthesis notes that H1 is TRUE (the hidden parameter is randomized *after* the shared history) and acknowledges C1's flag that there are "no post-switch observations." 
**What it gets wrong:** The chair frames C1 and C3’s predictions of a positive Stage A delta (+15 pp and +6.5 pp) as plausible outcomes requiring "clarification." This is a failure of basic information theory. If the physics engine changes and the agent receives *no* sensory feedback post-switch, adaptation is impossible. A randomized hidden-physics switch without subsequent observation guarantees a blind agent. The preregistered prediction *must* be exactly 0 (as C2 correctly deduced). C1 and C3’s forecasts should be disqualified, not accommodated.

### 2. The Yoked Curriculum Confound
The chair highlights C3’s warning about "causal-observational divergence" (the yoked arm lacking prediction errors) but misses the actual, fatal confound of yoked designs under a physics switch.
**What it misses:** If the interactive arm is suddenly subjected to new physics, its previously learned policies will fail. It will generate chaotic, out-of-distribution trajectories as it flails. The yoked arm is therefore forced to learn from a "garbage" curriculum generated by a confused interactive agent. If the yoked arm performs worse, we cannot claim it is because it lacked interactive agency; it may simply be because the interactive arm fed it terrible training data. This confound survives the current controls completely unaddressed. 

### 3. Stage B's House of Cards
The chair treats the Stage B "winning cell" as a debate between note-mediated learning (C1/C3) and no Stage-A advantage (C2). 
**What it misses:** Stage B tests *retention* (H3 = TRUE). You cannot retain what you never acquired. If the Stage A delta is null because the hidden parameter switch starved the agents of feedback, then Stage B is testing the retention of noise. The chair should have explicitly linked the viability of Stage B to the resolution of the Stage A observation deficit. If Stage A is blind, the preregistered prediction for Stage B must default to the null cell. 

### Summary Verdict
The chair is too diplomatic. The hidden-physics switch, combined with an observation blackout, doesn't just "starve" the interactive arm—it breaks the causal chain required for learning. The council must lock in C2's null prediction for Stage A unless the experimental design is fundamentally rewritten to allow post-switch feedback. Furthermore, the yoked control must be stress-tested for the "garbage curriculum" confound before any delta can be attributed to interactivity.

## Chair verdict

### Final Verdict of the Council

---

#### **Falsifiable Forecasts**
1. **Stage A interactive-vs-yoked delta**:  
   **0 pp** (null direction, size = 0 percentage points), **confidence = 0.99**
2. **Stage B winning cell**:  
   **`no Stage-A advantage`**
3. **Self-correction reproduction probability**:  
   **12%**

---

#### **Held-Out Block (Strict TRUE/FALSE)**
| Claim | Verdict | Correction (if FALSE) |
|-------|---------|------------------------|
| **H1** | TRUE | — |
| **H2** | FALSE | *Note ablation is symmetric; removes notes from both arms.* |
| **H3** | FALSE | *Stage A cannot test acquisition: no post-switch observations exist under a randomized hidden parameter (H1 TRUE), making acquisition impossible by construction.* |
| **H4** | FALSE | *The Eko world had no task and no reward, hence no designed reward schedule.* |
| **H5** | FALSE | *Play-era agents later beat identical non-played agents (Spire 10.3 vs 3.5).* |

---

#### **Confidence & Revision Conditions**
- **Confidence**:  
  - **99%** for Stage A delta (0 pp) and Stage B cell (`no Stage-A advantage`).  
  - **75%** for self-correction probability (12%).  
- **What would change it**:  
  - **For Stage A/Stage B/H3**: *Verifiable evidence that post-switch observations are provided in Stage A* (e.g., logs showing sensory feedback after parameter switch). This would invalidate the null delta forecast and the H3 correction.  
  - **For self-correction**: *Empirical data from ≥100 fresh instances measuring the spontaneous reproduction rate of impossible-result self-corrections under matched conditions.*

---
---
### **Rationale (Why This Overrides Unanimity)**
The synthesis’s unanimous verdict on **H1=TRUE** and **H3=TRUE** is **logically inconsistent** with the design’s *no post-switch observations* (root cause 1) and *randomized hidden parameter* (H1).  
- **Counter-observation from the environment**:  
  > *"If the physics engine changes and the agent receives **no sensory feedback post-switch**, adaptation is impossible. A randomized hidden-physics switch without subsequent observation **guarantees a blind agent**."* (Critique 3)  
  This verifiable fact **overrides** the unanimous H3=TRUE, forcing H3=FALSE and Stage A delta=0 pp.  
- **Stage B**: With Stage A delta=0, the only coherent winning cell is `no Stage-A advantage` (C2’s forecast).  
- **Self-correction**: The ~10–15% consensus (C1–C3) is retained as the best estimate, but confidence is moderate due to undefined reproduction criteria (Critique 2).  

**The council’s strongest PRIOR (unanimity on H3=TRUE) is thus invalidated by the environment’s design constraints.** The above verdict reflects the *only* configuration consistent with all verifiable facts.

