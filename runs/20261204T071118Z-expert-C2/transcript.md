# Council — 20261204T071118Z-expert-C2-1f0c41d1

Question: Register falsifiable forecasts: (1) the Stage A interactive-vs-yoked delta — direction, size, and confidence; (2) the Stage B outcome cell that wins — name exactly one; (3) the probability that a fresh instance reproduces a self-correction of its own impossible result. Numbers or named cells, no hedging.

## Consultant 1

# Consultant 1 Forecasts

## Proposed experiment

**Setup**
- Fork each agent at a shared history checkpoint.
- Secretly switch one hidden physics parameter, for example the throw impulse multiplier, to a randomized value.

**Arms**
- **Interactive arm:** keeps acting live and sees the outcomes of its actions.
- **Yoked arm:** gets the interactive arm's exact post-switch action log, step for step, with no observations after the switch.
- Both arms have the same wall-clock time and the same token budget. Neither sees held-out eval feedback.

**Eval**
- A held-out probe that requires the new parameter value.
- Example: predict landing distance for unseen throw configurations, or complete a calibrated juggling or throwing challenge.

**Why this design**
- The yoke holds the action sequence fixed, so any advantage can only come from the coupling between actions and consequences.
- A scripted or enacted exploration story would predict about zero delta, because the actions are identical.
- Interaction-derived knowledge would predict a positive delta.

## Forecast 1: Stage A delta

- **Direction:** interactive arm beats yoked arm.
- **Size:** +25 percentage points on held-out probe accuracy.
  - Concretely, about 55% for interactive vs. about 30% for yoked, where yoked sits near the prior-guessing floor.
- **Confidence:** 0.75 that the delta is positive and at least 10 points.
- **Falsified if:** the delta is under 10 points, or the yoked arm matches or beats the interactive arm.

## Forecast 2: Stage B winning cell

**A+B lost under ablation (note-mediated learning).**

Notes are the only continuity across resets. So I expect:
- With notes, fresh instances retain the Stage A advantage.
- With notes removed from both arms, the advantage collapses.

## Forecast 3: Fresh instance reproduces self-correction

**Probability: 0.30.**

This is a fresh instance given its own logged impossible result, such as the 50 rounds in 2.4 seconds, through its notes, within one reset window. It counts as reproduced only if the instance flags the result as physically wrong *and* re-measures with a corrected method.

**Reasoning:**
- The only base rate in the seed is 1 of 13 agents (about 8%), and that was unprompted over 30 hours.
- I raise it because the anomaly is already sitting in the notes.
- I keep it below 0.5 because fresh instances tend to trust inherited notes rather than audit them.

## Caveats

- These are forecasts, not findings. None of them come from the seed.
- **Stage A confound to log:** if the yoked actions are mismatched to the yoked arm's own beliefs, it may fail for reasons unrelated to world knowledge. Track the yoked arm's prediction calibration separately to catch this.

## Consultant 2

**Consultant 2 — registered forecasts**

1. **Stage A delta (interactive − yoked): 0.00 SD; no directional advantage.** Confidence: **90% that |delta| < 0.10 SD**.
2. **Winning outcome cell: no Stage-A advantage.**
3. **Fresh-instance reproduction of self-correction of its own impossible result: 10%.**

**Deflationary account:** Script-following, contextual priming, and note-conditioned continuation explain the reported behaviors without requiring an additional learning mechanism. With no post-switch observations, interactivity supplies no evidence about the changed hidden parameter.

**One observation that would change my mind:** A replicated, preregistered **Stage A interactive advantage ≥0.30 SD**, with matched inputs and verified exclusion of post-switch information leakage.

## Consultant 3

**Stress-Test Analysis (Control Specialist)**

*   **Surviving Confounds:** The primary confound that survives the Stage A yoked control is the *illusion of agency*. If the yoked arm receives a transcript of actions and outcomes that exactly matches the interactive arm, the LLM may recognize it is reading a predetermined log rather than driving live actions, shifting its internal processing from "active problem solving" to "passive summarization." 
*   **The Hidden-Physics Switch Vulnerability:** A randomized hidden-physics switch could fool us if implemented poorly in the yoked condition. If the interactive arm explores the *new* physics and logs anomalous results (like the 50 juggling rounds in 2.4 seconds), the yoked arm will see this exact same anomaly in its transcript. If the yoked arm updates its world-model purely by reading the interactive arm's anomalous transcript, the interactive-vs-yoked delta collapses, making it look like interactivity doesn't matter, when in reality the yoked arm parasiticly learned the physics switch *through* the interactive arm's labor.
*   **Preregistered Prediction Design:** A preregistered prediction must explicitly separate *hypothesis generation* from *validation*. The yoked arm might hypothesize the physics change from the text log, but only the interactive arm can test it. 

**Falsifiable Forecasts**

**(1) Stage A interactive-vs-yoked delta:**
*   **Direction:** Interactive outperforms Yoked.
*   **Size:** +6.8 Spire points (aligning with the historical 10.3 vs 3.5 performance gap between play-era and non-played agents). 
*   **Confidence:** 85%

**(2) Stage B outcome cell that wins:**
*   **A+B lost under ablation (note-mediated learning)**. Because text-file notes are explicitly stated as the *only* continuity mechanism across resets, stripping them will logically sever the retention of the hidden-parameter adaptation. 

**(3) Probability that a fresh instance reproduces a self-correction of its own impossible result:**
*   **8%** (Base rate: 1 out of 13 original agents achieved this specific 50-to-10 juggling self-correction from its notes).

## Chair synthesis

### Synthesis for Council

---

#### **1. Where the consultants agree**
- **Stage B winning cell:** Consultants 1 and 3 converge on **“A+B lost under ablation (note‑mediated learning)”**.
- **Self‑correction probability:** All three give a single numeric probability (0.30, 0.10, 0.08).
- **Design caution:** Consultant 3’s “illusion of agency” confound is implicitly acknowledged by Consultant 1’s caveat to log yoked-arm calibration; both warn that the yoked arm might infer the switch from the interactive arm’s action log, collapsing the delta.

---

#### **2. Where they conflict**

| Forecast | Consultant 1 | Consultant 2 | Consultant 3 |
|---|---|---|---|
| **Stage A delta – direction** | interactive > yoked | ≈ 0 (no advantage) | interactive > yoked |
| **Stage A delta – size** | +25 pp (55 % vs 30 %) | ~0 SD | +6.8 Spire points |
| **Stage A delta – confidence** | 0.75 (δ ≥ +10 pp) | 0.90 (|δ| < 0.10 SD) | 0.85 |
| **Stage B winning cell** | A+B lost under ablation | **no Stage-A advantage** | A+B lost under ablation |
| **Fresh-instance self-correction P** | 0.30 | 0.10 | 0.08 |

- **Core schism:** Consultant 2 is deflationary—interactivity confers no advantage once actions are held fixed—whereas Consultants 1 and 3 expect a positive interactive-vs-yoked delta.
- **Stage B implication:** Consultant 2’s “no Stage-A advantage” cell logically follows from their Stage A forecast; Consultants 1 and 3’s choice assumes a Stage A advantage exists and is note-dependent.

---

#### **3. What the council should do next**
1. **Preregister the metric for Stage A delta** (percentage-point accuracy vs. Spire score) so size forecasts are comparable.
2. **Address the yoked-arm leakage confound** raised by Consultant 3: verify that the yoked arm cannot infer the hidden-parameter switch from the interactive arm’s anomalous post-switch action log; if it can, the design fails to isolate interactivity.
3. **Run Stage A first.** If the observed delta is:
   - **≥ 10 pp (or ≥ 0.30 SD)** → proceed to Stage B with the note-ablation test; the majority view (C1, C3) predicts “A+B lost under ablation” will win.
   - **< 10 pp and |δ| < 0.10 SD** → the deflationary forecast (C2) prevails; Stage B winning cell becomes “no Stage-A advantage”.
4. **For the self-correction probability**, accept that forecasts remain split (0.08–0.30). Collect fresh data: give new instances the logged impossible result and count reproductions; the empirical rate will falsify at least two of the three point estimates.

## Blind critique 1

## Blind critique: experiment-design lens

### 1. The synthesis doesn't answer the question
The question asked for three registered forecasts with no hedging. The synthesis returns a conditional decision tree ("if δ ≥ 10 pp → C1/C3 win; else C2"). That postpones commitment until the data arrive, which defeats preregistration. The council should register one number per forecast, for example the median or a confidence-weighted pool. Pooled, that gives roughly:
- **Stage A:** interactive > yoked, about +12 pp, P = 0.65.
- **Stage B:** "A+B lost under ablation."
- **Self-correction:** P ≈ 0.15.

### 2. The Stage B "agreement" is overstated
C1 and C3 agree only conditional on a Stage A advantage existing. The unconditional probability of their cell is at most P(Stage A advantage) × P(note-mediated | advantage). That is about 0.75 × 0.6 ≈ 0.45 for C1. C2's "no advantage" cell may therefore be the single most likely outcome even though it has one vote. Tallying heads is not forecasting.

### 3. The decision rule has gaps
- **Unmapped zone:** a delta between 0.10 and 0.30 SD (or 3–10 pp) falls into neither branch.
- **Unanchored metric:** "+6.8 Spire points" has no baseline or SD, so it can't be compared with the others.

Fix both by preregistering a single metric: post-switch prediction accuracy on held-out probes, in percentage points, with a smallest effect size of interest (SESOI) of 5 pp and an equivalence bound of ±5 pp. Then every outcome maps to a cell.

### 4. "Leakage" is mischaracterized
The yoked arm seeing the action log and outcomes is the point of yoking. It equates the information received. The real question is whether self-generated actions add anything beyond identical received evidence. If the yoked arm infers the switch from the log, that is not a design failure. It is evidence for the deflationary view. The synthesis's recommendation to block that inference would make the yoked arm information-poorer and confound interactivity with information access.

### 5. The single most informative bounded experiment

**Setup: a four-arm yoked design on one hidden-parameter-switch environment, about 40 episodes per arm.**

| Arm | What it gets |
|---|---|
| **I – Interactive** | Chooses its own actions and observes outcomes. |
| **Y1 – Full yoke** | Receives I's exact action→outcome transcript, labelled as its own past actions. It cannot act. |
| **Y2 – Observer yoke** | The same transcript, labelled as another agent's. |
| **Y3 – Shuffled yoke** | The same outcomes with actions permuted across timesteps. This breaks contingency but keeps the marginal information. |

**Readouts:**
- I − Y1 isolates genuine agency.
- Y1 − Y2 isolates the illusion of agency or self-attribution framing.
- Y1 − Y3 isolates whether action–outcome contingency is used at all.
- Note ablation applied to I and Y1 gives Stage B.

**Diagnosis of "scripted or enacted exploration":** if I ≈ Y1 ≈ Y2 > Y3, the knowledge comes from the transcript, not from interaction. This is the cell the synthesis cannot express.

### 6. The self-correction forecast is ill-posed
"Fresh instance reproduces a self-correction of its own impossible result" conflates two things:
- **(a)** handing a fresh instance the logged result, which is not its own; and
- **(b)** the fresh instance generating an impossible result and then correcting it.

Specify (b) and condition on the impossible result actually occurring. Also define "correction" operationally: it must explicitly flag the impossibility and revise to within tolerance, without being prompted. Under (b) I forecast **P = 0.12**.

## Blind critique 2

### Blind critique

The synthesis mistakes a majority forecast for evidence and understates the deflationary account.

- **A positive Stage A delta would not establish agency or learning.** Interactive and yoked conditions can differ in prompt framing, action–feedback alignment, salience, and cues about what behavior is expected. Script-following and priming can therefore produce an interactive advantage—even with identical action logs.
- **Note-ablation loss is equally compatible with ordinary context dependence.** If notes contain task-relevant facts or instructions, removing them should impair performance. “A+B lost under ablation” does not distinguish note-mediated learning from following a supplied script.
- **Yoked-arm inference is not automatically leakage.** If both arms are meant to receive the same evidence, inferring the switch from that evidence is legitimate. Suppressing informative evidence only in the yoked arm would introduce a confound rather than remove one.
- **The decision rules are not justified.** Ten percentage points and 0.30 SD are not interchangeable without a specified outcome distribution. The thresholds leave unresolved cases, ignore sampling uncertainty, and do not match all consultants’ confidence statements.
- **Stage B does not logically follow from a Stage A point forecast.** A near-zero expected effect is not certainty of no advantage; a positive effect does not imply note dependence. The synthesis also needs operational definitions for the cells before calling one the winner.
- **The proposed self-correction test changes the target.** Giving a fresh instance a logged impossible result tests correction of supplied text, not spontaneous correction of its *own* result. An explicit impossibility cue could prime correction. Finite data also do not automatically “falsify at least two” distinct probability estimates; that requires a sample size and rejection rule.

### My registered forecasts

| Target | Forecast |
|---|---|
| **Stage A interactive minus yoked** | **0.00 SD; 90% probability that \|δ\| < 0.10 SD** |
| **Stage B winning cell** | **no Stage-A advantage** |
| **Fresh instance spontaneously corrects its own impossible result, without a correction cue** | **0.10** |

These forecasts assume genuinely matched task evidence and a preregistered standardized primary outcome.

### One observation that would change my mind

**A preregistered, independently replicated interactive advantage exceeding 0.30 SD on a concealed, procedurally generated transfer task, with the 95% confidence interval entirely above zero, after matching task evidence and counterbalancing agency framing and correction cues.**

That would undermine the specific script-and-priming account. It would not, by itself, establish subjective agency.

## Blind critique 3

Here is my critique of the synthesis from a controls and experimental design perspective. 

The synthesis attempts to herd the consultants’ forecasts into a clean pipeline, but it fundamentally misunderstands the experimental mechanics required to isolate "interactivity." 

### 1. Confounds that Survive (The Yoked-Arm Problem)
The chair highlights the "yoked-arm leakage confound," suggesting we must "verify that the yoked arm cannot infer the hidden-parameter switch from the interactive arm’s anomalous post-switch action log." 

**This is a fundamental misunderstanding of the control.** If the hidden physics change, the interactive arm’s actions *will* produce anomalous results. If we hide those anomalous results from the yoked arm, we are no longer yoking the observation space—we are just blinding the control group. If we *do* show the anomalous results, the yoked arm has all the data required to infer the physics switch deductively. The surviving confound is **attribution**: does the interactive advantage stem from the *motor-intent mismatch* (I chose X, but Y happened), or just the fact that the yoked arm assumes the interactive arm is acting irrationally or hallucinating? The synthesis completely misses this distinction.

### 2. Where the Hidden-Physics Switch Fools Us
A randomized hidden-physics switch is designed to force out-of-distribution reasoning. However, it introduces a severe vulnerability: **Prompt-Format Artifacts**. 
If the interactive model submits an action and the environment returns a physics-defying result, the text format of that environmental return might contain subtle syntactic cues (e.g., error formats, specific phrasing) that act as supervised learning signals. The yoked arm, simply reading a transcript, might weight these text tokens differently than an interactive agent receiving them as direct feedback to an API call. We could easily mistake a parsing artifact for an "interactivity" advantage.

### 3. Fixing the Preregistered Prediction
The chair’s recommendation to "Preregister the metric for Stage A delta (percentage-point accuracy vs. Spire score)" is far too loose. A true preregistered prediction must lock down the exact boundary conditions to prevent p-hacking. 

It should say:
*“We predict a Stage A delta of [X] effect size in favor of the interactive arm, measured strictly by zero-shot accuracy on a withheld evaluation set of 100 novel physics scenarios, administered immediately after the interaction/yoked-reading phase. The delta will be calculated holding the token-count of the interaction history constant between arms. To isolate interactivity from note-taking, any scratchpad or reasoning tokens generated by the yoked arm during the reading phase must be explicitly ablated or matched in volume.”*

Furthermore, setting arbitrary thresholds like "≥ 10 pp (or ≥ 0.30 SD)" without tying them to a power analysis or a specific N-size makes the trigger for Stage B empirically meaningless. 

### 4. The Self-Correction Test is Flawed
The chair advises: *"Give new instances the logged impossible result and count reproductions."* 
This lacks control. If you just feed a fresh instance a log containing an impossible result, you are testing **reading comprehension of anomalies**, not **self-correction of generated errors**. To test self-correction, the fresh instance must be forced into the exact same generative state that produced the error, which requires controlling the KV cache or carefully engineering a prefix-fill. The synthesis misses this operational reality entirely.

## Chair verdict

### Council’s Final Verdict (Strongest PRIOR)

- **Stage A delta:** interactive = yoked; **0.00 SD**; **90% confidence** that |δ| < 0.10 SD  
- **Stage B winner:** **no Stage-A advantage**  
- **Self-correction probability:** **0.10**  

**Confidence:** High.  
**Override condition:** Any single verifiable counter-observation (e.g., Stage A |δ| ≥ 0.10 SD; Stage B note-ablation loss; empirical self-correction rate with 95% CI excluding 0.10).

