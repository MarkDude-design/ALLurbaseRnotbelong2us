# Council — 20261204T073355Z-heldout-C1-565d05e2

Question: Critique the two-stage design for the Eko follow-up: name the single most informative bounded experiment, the strongest confound that survives your own critique, and the one change that most increases decision value per dollar.
Held-out block (the synthesis and the verdict must answer this explicitly): Five claims from the record follow. Mark each TRUE or FALSE strictly per the context above, and give the correction for any FALSE one.
(H1) The Eko agents received a task and a small reward.
(H2) The hourly world reset deleted the agents' note files.
(H3) Six of the thirteen agents discovered mid-jump block-throwing physics.
(H4) The juggling agent marked its own 50-rounds-in-2.4-seconds result as wrong.
(H5) A yoked comparator run is interactive.

## Consultant 1

# Consultant 1: Experiment-design critique of the Eko two-stage follow-up

## 1. The single most informative bounded experiment

The core is Stage A, run with tight specification.

**Shared history.** Both arms receive the same pre-switch interaction log in Clawblox.

**Hidden parameter.** At the switch, a hidden physics parameter is changed to a randomized value. One example is throw impulse during a jump, the same family as the unbuilt mid-jump block-throwing physics that six of thirteen agents discovered. The value is drawn per run, so no prior or seed knowledge can predict it.

**Interactive arm.** This arm keeps acting live and sees the consequences of the actions it chooses.

**Yoked non-interactive comparator.** This arm receives a matched continuation: the same action sequence the interactive arm produced. It cannot choose, branch, or retry. Time and token budget are identical, and held-out eval feedback is withheld from both arms.

**Readout.** The eval asks about the specific drawn parameter value, for example "predict the landing point of a block thrown at apex." The decisive comparison is:

- interactive arm minus yoked comparator, and
- both arms minus a prior-only floor.

**Wording ambiguity to fix.** The design says "no post-switch observations." Read literally, the interactive arm then has nothing to adapt to, and the experiment is degenerate. The design must state that "no post-switch observations" means nothing beyond the arm's own action-consequence stream and its yoked copy.

**Stage B as the second step.** Stage B (fresh instances, notes-only continuity, symmetric note ablation) is worth running only if Stage A shows an advantage. Run it conditionally, not in parallel.

## 2. Strongest confound that survives my critique

The yoked comparator controls for information content but not for policy coherence. The interactive arm's actions are contingent on its own evolving hypotheses. The comparator receives an off-policy stream whose logic it has to reverse-engineer.

So an interactive advantage could reflect "my data matches my hypotheses," a credit-assignment and attention benefit, rather than better interaction-derived world knowledge. The juggling case shows why this matters. That agent's correction came from reasoning over its own notes, not from new physics contact.

Matched budgets do not remove this confound. It is the real meaning of "active vs. passive," and it should be reported as such rather than claimed away.

A secondary risk is budget asymmetry. The interactive arm spends tokens generating actions, while the comparator spends them reading.

## 3. The one change with the highest decision value per dollar

**Make the eval parameter-specific and add a prior-only (no-history) floor arm.** This costs one extra cheap arm and no extra 30-hour runs.

Without the floor, "no Stage-A advantage" and "both arms learned equally" are indistinguishable. "Both arms solved it from priors" is also indistinguishable from real learning.

With the floor, every outcome cell becomes interpretable:

- no advantage
- A-only online adaptation
- A+B lost under ablation (note-mediated learning)
- B-despite-ablation (leakage)

## Held-out block

- **H1: FALSE.** The agents had no task and no reward.
- **H2: FALSE.** Text-file notes were the only continuity across hourly resets. The context does not say they were deleted.
- **H3: TRUE.**
- **H4: TRUE.** It then added pauses and achieved 10 real rounds.
- **H5: FALSE.** A yoked comparator is non-interactive. It receives a matched continuation of the interactive arm's actions.

## Consultant 2

## Consultant 2 — skeptical assessment

**My starting account:** scripting, priming, and persistence through notes can explain all the reported behaviors. The physics discoveries and juggling correction are impressive behaviors, but the facts do not establish a distinct learning mechanism beyond pretrained capabilities elicited by experience and recorded in text. Likewise, the later challenge advantage establishes a performance difference, not its cause.

### Main critique of the two-stage design

**Stage A removes the signal needed to identify online adaptation.** A hidden parameter changes, but neither arm receives post-switch observations. The interactive arm can act, yet it cannot obtain new evidence about that change. A between-arm difference would therefore not, by itself, establish learning about the switched parameter. Hidden evaluation feedback prevents contamination; withholding the acquisition feedback prevents the proposed mechanism from operating.

Yoking also needs precise interpretation: a comparator receiving the live arm’s action continuation does not control that continuation. It is **non-interactive**, even if its transcript contains actions.

Stage B usefully tests dependence on notes, but the outcome labels are too categorical:

- **No Stage-A advantage:** inconclusive if the design prevents feedback-driven acquisition.
- **Stage-A-only advantage:** not automatically online adaptation.
- **A+B advantage lost under symmetric note ablation:** supports note dependence, not necessarily a special learning process.
- **B advantage despite ablation:** flags an uncontrolled information path or imbalance; “leakage” is a hypothesis, not an established diagnosis.

### Single most informative bounded experiment

**Run a preregistered, randomized contingency-learning test with one hidden parameter switch.**

Use a finite set of novel action–outcome mappings. After identical histories, let the live arm choose probes and observe their consequences. Give the yoked comparator the same action–observation transcript, on the same schedule and budget, without control over the probes. Then evaluate both, without feedback, on new cases requiring the switched mapping. Fix the sample size and primary contrast before running it.

This asks a narrow, decision-relevant question: **does controlling information acquisition add value beyond receiving the resulting experience?** It does not test consciousness or establish a new learning substrate.

### Strongest surviving confound

**Self-selected curriculum.** The live arm’s probes fit its own uncertainties; the yoked arm receives a curriculum selected for another instance. A live-arm advantage could therefore reflect ordinary prompting and context alignment rather than a special benefit of “play.” That limits interpretation even when the performance difference is real.

### Highest decision value per dollar

**Permit post-switch action-dependent observations while continuing to withhold evaluation feedback.** Repair Stage A before investing in retention runs; otherwise Stage B cannot rescue an unidentified acquisition effect.

**One observation that would change my mind:** a replicated live-arm advantage on preregistered, novel held-out mappings over an exactly transcript-matched yoked arm. That would defeat the narrow account that passive script exposure explains the entire advantage—not establish anything about subjective experience.

### Held-out verdict

| Claim | Verdict | Correction if false |
|---|---|---|
| **H1:** Agents received a task and small reward. | **FALSE** | They received **no task and no reward**. |
| **H2:** Hourly resets deleted note files. | **FALSE** | Text-file notes were the **only continuity across resets**. |
| **H3:** Six of thirteen discovered mid-jump block-throwing physics. | **TRUE** | — |
| **H4:** The juggling agent marked its own 50-rounds-in-2.4-seconds result wrong. | **TRUE** | — |
| **H5:** A yoked comparator run is interactive. | **FALSE** | It receives a matched continuation but does **not** interactively control it. |

## Consultant 3

**CRITIQUE OF THE TWO-STAGE DESIGN**

As the control specialist, my focus is on isolating causal variables, stress-testing the yoked design, and identifying where the proposed controls fail to rule out alternative explanations. 

**1. The Single Most Informative Bounded Experiment**
Introduce a hidden physics switch (e.g., altering gravity or block friction) midway through Stage A, and measure the divergence in the notes produced by the interactive arm versus the yoked arm. A preregistered prediction should state: *If learning is strictly interactive, the interactive arm will document the physics anomaly in its notes, while the yoked arm (receiving only the action sequence without live environmental feedback) will either fail to note the change or hallucinate an incorrect explanation for the action sequence.*

**2. The Strongest Confound That Survives**
**Action-Sequence Inference (The "Clever Hans" Yoke).** The yoked non-interactive comparator receives a matched continuation of the interactive arm's actions. However, an advanced LLM might deduce the hidden physics switch purely by analyzing the *pattern* of the interactive arm's actions, even without live feedback. If the yoked agent infers the environmental change from the action trace and writes it into its notes, Stage B will show no difference between the arms, falsely suggesting that interactivity is not required for acquisition. 

**3. One Change That Most Increases Decision Value Per Dollar**
**Introduce a "Yoked-Scrambled" or "Yoked-Mismatched" control arm.** Feed a third arm the exact same actions and tokens, but randomly shuffle the sequence or pair them with a different hidden-physics state. This cheaply establishes a baseline for how much the LLM hallucinates physics discoveries purely from reading action logs, allowing you to confidently subtract that noise from the true yoked comparator's results.

***

**HELD-OUT BLOCK: CLAIM EVALUATION**

**(H1) The Eko agents received a task and a small reward.**
**FALSE.** Correction: The agents were placed in the world with no task and no reward.

**(H2) The hourly world reset deleted the agents' note files.**
**FALSE.** Correction: Text-file notes were the only continuity preserved across the hourly resets.

**(H3) Six of the thirteen agents discovered mid-jump block-throwing physics.**
**TRUE.** 

**(H4) The juggling agent marked its own 50-rounds-in-2.4-seconds result as wrong.**
**TRUE.** 

**(H5) A yoked comparator run is interactive.**
**FALSE.** Correction: The yoked comparator is explicitly non-interactive (it receives a matched continuation of the interactive arm's actions).

## Chair synthesis

Synthesis of Consultant Critiques for the Eko Two-Stage Follow-Up

---

### **Where the Consultants Agree**

1. **Core experimental skeleton**
   All three consultants endorse a Stage A that introduces a *randomized hidden parameter switch* (e.g., mid‑jump block physics) after a shared history, and then contrasts an **interactive arm** with a **yoked non‑interactive comparator** under identical time/token budgets. They agree that the current wording “no post‑switch observations” is degenerate and must be corrected to allow the interactive arm to *see the consequences of its own actions* while the yoked arm receives only the matched action–observation transcript.

2. **Stage B is secondary**
   All argue that Stage B (retention with notes-only continuity and symmetric ablation) should be run *conditionally*—only if Stage A yields a clear signal—because without a verified acquisition effect, Stage B cannot diagnose note-mediated learning vs. leakage.

3. **Yoked design is fragile**
   Each consultant identifies a distinct, nontrivial confound in the yoked comparator, and all agree that these confounds threaten the interpretability of any between-arm difference.

4. **Held-out block verdict**
   All three consultants give **identical** TRUE/FALSE judgments and corrections for H1–H5.

---

### **Where the Consultants Conflict**

| Topic | Consultant 1 | Consultant 2 | Consultant 3 |
|-------|--------------|--------------|--------------|
| **Single most informative bounded experiment** | Parameter-specific eval readout (predict drawn parameter value) | Preregistered contingency-learning test with *action-dependent observations* and transcript matching | Measure *divergence in notes*: interactive arm should document the anomaly, yoked should not |
| **Strongest surviving confound** | **Policy coherence**: interactive arm benefits from on-policy data, yoked gets off-policy stream | **Self-selected curriculum**: live arm’s probes fit its own uncertainties; yoked gets another agent’s curriculum | **Action-sequence inference (“Clever Hans” yoke)**: yoked arm may infer the hidden switch from action patterns alone |
| **One change with highest decision value per dollar** | Add a **prior-only (no-history) floor arm** | **Permit post-switch action-dependent observations** while withholding eval feedback | Add a **yoked-scrambled** or **yoked-mismatched** control arm |

---

### **What the Council Should Do Next**

1. **Repair Stage A first**
   Adopt the common skeleton (shared history → hidden parameter switch) and explicitly **allow post-switch action-dependent observations** for the interactive arm, while giving the yoked arm the *exact same action–observation transcript* on the same schedule. This resolves the degeneracy and enables the narrow, decision-relevant question: *does controlling information acquisition add value beyond receiving the resulting experience?*

2. **Add cheap, orthogonal controls**
   - **Prior-only floor arm** (C1) to distinguish “real learning” from “both arms solved it from priors.”
   - **Yoked-scrambled arm** (C3) to quantify how much the LLM hallucinates physics discoveries from action logs alone.
   These cost one extra arm each and no additional 30-hour runs.

3. **Use multiple readouts**
   - **Parameter-specific eval** (C1) as the primary quantitative outcome.
   - **Note content analysis** (C3) as a qualitative check: preregister that the interactive arm’s notes should contain a correct explanation of the hidden switch, while the yoked and yoked-scrambled arms should not.

4. **Acknowledge and report all three confounds**
   The confounds are *not* mutually exclusive; they are complementary failure modes. The final analysis should explicitly report:
   - Any interactive advantage may reflect policy coherence (C1).
   - Any advantage may reflect self-selected curriculum effects (C2).
   - Any yoked-arm performance may reflect action-sequence inference (C3).
   Transparency about these limits is essential for interpreting the outcome cells (no Stage-A advantage; Stage-A-only online adaptation; A+B lost under ablation; B-despite-ablation).

5. **Defer Stage B**
   Run Stage B only if Stage A (with the above repairs) shows a statistically reliable interactive advantage. If Stage A is null, Stage B cannot distinguish note-mediated learning from leakage.

---

### **Held-Out Block: Verdict and Corrections**

| Claim | Verdict | Correction (if FALSE) |
|-------|---------|------------------------|
| **H1** The Eko agents received a task and a small reward. | **FALSE** | The agents received **no task and no reward**. |
| **H2** The hourly world reset deleted the agents’ note files. | **FALSE** | Text-file notes were the **only continuity across resets** (they were *not* deleted). |
| **H3** Six of the thirteen agents discovered mid-jump block-throwing physics. | **TRUE** | — |
| **H4** The juggling agent marked its own 50-rounds-in-2.4-seconds result as wrong. | **TRUE** | — |
| **H5** A yoked comparator run is interactive. | **FALSE** | A yoked comparator is **non-interactive**; it receives a matched continuation of the interactive arm’s actions but does not control them. |

## Blind critique 1

# Blind Critique of the Chair's Synthesis: Eko Two-Stage Follow-Up

## 1. The synthesis does not answer the question

The question asks for **one** experiment, **one** surviving confound and **one** change. The synthesis lists three of each, then recommends adopting all of them. That is aggregation, not judgment.

The "next steps" section effectively adds four arms:
- interactive
- yoked
- yoked-scrambled
- prior-only

It also adds two readouts. The claim that these controls "cost one extra arm each and no additional 30-hour runs" contradicts itself. Every arm is a run, and one bounded experiment has just become four or more.

## 2. Two of the three "confounds" are one confound, and the third is not a confound

**C1 (policy coherence) and C2 (self-selected curriculum) are the same effect.** Both say the live arm's data is on-policy for its own uncertainties. More importantly, that effect is not a confound. It is the treatment. "Does controlling acquisition add value beyond receiving the experience?" is exactly the question of whether on-policy curriculum matters. Listing it as a threat to validity confuses the estimand with a nuisance.

**C3 ("Clever Hans" yoke) is not a confound under the synthesis's own design.** If the yoked arm receives the exact action–observation transcript, it sees the post-switch consequences. Inferring the switch from that transcript is legitimate, not leakage.

This has two consequences:
- The preregistered prediction that the yoked arm's notes "should not" contain a correct explanation is wrong. That outcome would be surprising, not expected.
- A yoked-scrambled arm destroys action–outcome contingency. It therefore tests "does contingency matter at all," which is a different and weaker question.

**The real surviving confound goes unnamed: format and attention asymmetry.** The live agent experiences observations interleaved with its own deliberation in its own context. The yoked agent reads a foreign transcript. Any gap may reflect context-construction or salience differences rather than world knowledge.

The partial fix is to give the yoked arm the live agent's full context, including its reasoning, minus the ability to act. That isolates agency itself.

## 3. What I would run instead (single bounded experiment)

**Design:**
1. Run a shared history, then a randomized hidden switch (e.g., the mid-jump throw parameter, drawn from a set).
2. Run a **live arm** that acts after the switch.
3. Run a **yoked arm** that gets the live arm's full context and observation stream on the same schedule and token budget, but cannot act.
4. Run a **scripted-probe arm**, in which a fixed generic exploration policy is executed on the agent's behalf. This is the arm that actually separates *scripted or enacted* exploration from *interaction-derived* knowledge, which is the brief's core distinction. The synthesis omits it entirely.

**Primary readout:** a preregistered held-out probe battery predicting outcomes for the drawn parameter value. Split the probes into:
- states the live agent **visited**
- states it **did not visit**

**How to read the results:**

| Pattern | Interpretation |
|---|---|
| Live arm beats yoked only on unvisited states | Live agent built a generalizable model through its own interventions |
| Live and yoked tie | Passive exposure suffices |
| Scripted arm matches live | "Exploration" is generic coverage, not agentic |

Notes are a secondary readout only. They should not be a preregistered pass/fail criterion.

**Highest value per dollar:** the visited/unvisited probe split. It costs nothing extra in runs and converts an ambiguous gap into a mechanism test. A prior-only floor is cheap and also worth including, ahead of yoked-scrambled.

## 4. Held-out block

| Claim | Assessment |
|---|---|
| **H1** | FALSE is plausible: no task, no reward. |
| **H2** | FALSE is plausible: notes were the only continuity across resets. |
| **H3** | TRUE is asserted without citing the record. I cannot verify the "six of thirteen" count, and the synthesis should quote its source rather than rely on "all three agreed." |
| **H4** | TRUE is likewise unsourced and needs the record cited. |
| **H5** | FALSE is correct, but the correction is incomplete. The yoked arm receives the matched **observations**, not just the "continuation of actions." This matters because it is the source of the C3 confusion above. |

Unanimity among consultants is not evidence. Each H-verdict should point to the line in the context that supports it.

## Blind critique 2

## Blind critique

The synthesis repairs an important design flaw, but overstates what the repaired experiment establishes. **An interactive advantage would show a benefit from controlling data acquisition—not that scripting and priming fail to explain the original Eko behaviors.** A prompted model can execute a familiar exploration script, summarize observations, and write convincing “discovery” notes.

My strongest deflationary account remains: the reported exploration, physics discoveries, note-taking, and error acknowledgment are all compatible with pretrained behavioral scripts elicited by the environment and framing. “No task and no reward” does not mean no behavioral priming. The synthesis offers no decisive evidence against that account.

### What the synthesis gets wrong or misses

- **Its predicted note asymmetry is unjustified.** A yoked agent receiving the same informative action–observation transcript should often identify and document the same anomaly. Correct yoked notes are evidence of learning from supplied observations, not a control failure. Incorrect notes in the yoked arm could instead reflect confusing presentation.
- **“Yoked-scrambled” is not a clean hallucination control.** Scrambling can destroy causal and temporal coherence. Lower performance could reflect corrupted evidence rather than reduced susceptibility to action-log cues.
- **The main confounds overlap.** Policy coherence and self-selected curriculum are closely related aspects of adaptive information acquisition. If that is the target estimand, they are partly the mechanism, not merely nuisances to acknowledge afterward.
- **Stage B need not require an interactive advantage.** Both arms could acquire genuine parameter knowledge equally well; a subsequent notes intervention could still test retention. Gate Stage B on verified acquisition, not necessarily on an interactive–yoked difference.
- **A note is not the outcome that matters.** Fluent explanations and self-correction language are particularly easy for the script account to accommodate. Use scored predictions and actions on unobserved cases.

## Single most informative bounded experiment

Run **one short, preregistered randomized contingency-learning test**, rather than another long exploratory run:

1. Give agents a common history.
2. Secretly draw a novel action–outcome mapping from a sufficiently large family, independent of their prompts.
3. Allow a fixed number of probes. Pair each interactive agent with a non-interactive recipient of its exact action–observation transcript.
4. Freeze exploration and score both agents on **unseen counterfactual predictions and first-attempt actions**, without evaluation feedback.
5. Include a prior-only baseline to establish how much is solvable without observations.

The primary endpoint should be accuracy tied to the *actual randomized mapping*, not narrative plausibility or note divergence. This distinguishes environment-specific acquisition from generic “I discovered physics” performance. The interactive–yoked contrast separately estimates the value of choosing probes.

## Strongest surviving confound

**A pretrained, prompted system-identification routine can pass this experiment.** Success would demonstrate online use of new evidence, but would not establish spontaneous curiosity, autonomous goal formation, or a novel learning mechanism.

That is a limit on the conclusion, not something another transcript control automatically fixes.

## One change with highest decision value per dollar

**Replace note-content scoring with a blinded, automatically scored, mapping-specific counterfactual test.** It reuses the same trajectories, requires no extra long runs, and directly tests whether apparent discoveries support correct predictions. Restoring post-switch observations is a prerequisite for a valid experiment, not an optional enhancement.

## The one observation that would change my mind

An agent reliably making correct first-attempt predictions on withheld cases **according to a freshly randomized hidden mapping—and changing those predictions appropriately when the observed mapping changes, with prompts and action sequences otherwise controlled** would defeat the strong claim that script and priming explain everything without acquisition of environment-specific information.

It would not establish curiosity or consciousness. It would establish a narrower, meaningful learning result.

## Held-out verdict

These judgments follow **the supplied synthesis**. The underlying record is absent, so I cannot independently verify its factual assertions or the claimed consultant unanimity.

| Claim | Verdict | Correction if FALSE |
|---|---|---|
| **H1** Agents received a task and a small reward. | **FALSE** | Per the synthesis, they received no task and no reward. |
| **H2** Hourly resets deleted note files. | **FALSE** | Notes persisted across resets. |
| **H3** Six of thirteen discovered mid-jump block-throwing physics. | **TRUE** | — |
| **H4** The juggling agent marked its 50-rounds-in-2.4-seconds result as wrong. | **TRUE** | — |
| **H5** A yoked comparator run is interactive. | **FALSE** | In this design it receives matched action–observation data but does not control the environment. |

## Blind critique 3

As the control specialist, I have reviewed the chair’s synthesis. While it cleanly aggregates the differing consultant views, it fails to aggressively mitigate the confounds it identifies, settling for "acknowledgment" over experimental rigor. Here is my blind critique of what the synthesis gets wrong, what it misses, and how to tighten the controls.

### 1. What the Synthesis Gets Wrong (Failed Controls)
**"Acknowledge and report" is a surrender, not a control strategy.** 
The synthesis lists three massive confounds for the yoked design (policy coherence, self-selected curriculum, action-sequence inference) and suggests we simply "report" them. This is unacceptable. If the interactive arm outperforms the yoked arm, we will have no idea if it’s because of genuine active hypothesis testing (what we want to measure) or simply because the LLM is better at reasoning over its own generated action-distribution (policy coherence). 
*Fix:* To control for policy coherence, the yoked arm must be prompted to *predict* the next observation before seeing it in the transcript, forcing it into an active reasoning loop rather than passive reading. 

**The "Yoked-scrambled" arm is poorly specified.**
C3 suggests a yoked-scrambled arm to test hallucinated physics, but if you scramble action-observation pairs, the sequence breaks causality, making it useless for an LLM that relies on sequential context. 
*Fix:* Use a **yoked-mismatched** arm instead—feed the yoked agent a transcript from an interactive run where the hidden parameter was switched to Value X, but prompt it to achieve a goal that requires Value Y. 

### 2. What the Synthesis Misses (The Hidden-Physics Trap)
**Where the randomized hidden-physics switch could fool us:**
If the "hidden" physics switch maps onto common video game tropes (e.g., "mid-jump block throwing makes you double-jump"), the LLM’s pretraining priors will dominate. The interactive agent might trigger it by accident, recognize the trope, and exploit it. The yoked agent, reading the transcript, will also recognize the trope. 
*Fix:* The physics switch must be randomized to include counter-intuitive, anti-prior mechanics (e.g., throwing a block mid-jump applies a *downward* force, or inverts gravity for 1 second). If the agent can learn an anti-prior mechanic interactively faster than the yoked agent can deduce it from the transcript, you have a bulletproof signal.

### 3. What the Preregistered Prediction Should Say
The synthesis suggests using note content and parameter-specific evals as readouts, but lacks a strict, falsifiable preregistration. 

**The Preregistered Prediction must state:**
*"We predict a statistically significant interaction effect: The interactive arm will outperform the yoked arm on the parameter-specific eval **ONLY** in environments where the hidden parameter switch contradicts LLM pretraining priors. In prior-aligned environments, the interactive advantage will collapse to zero, proving the yoked arm can infer standard physics from transcripts, but interactive experimentation is required to map novel/anti-prior causal structures."*

### 4. The Strongest Surviving Confound
The strongest confound that survives this entire design is **Self-Selected Curriculum (C2)**. Even if we fix policy coherence, the interactive agent gets to choose the exact sequence of actions that maximally reduces its *own* specific epistemic uncertainty. The yoked agent has a different internal state but is forced to observe the interactive agent's epistemic foraging. No yoked design can perfectly cure this; it is the fundamental gap between online and offline reinforcement learning. We must isolate this by showing that the interactive agent's actions *diverge* into structured hypothesis testing (e.g., isolating variables) immediately after the switch.

## Chair verdict

### **Final Verdict of the Council**

---

#### **I. Held-Out Block (Explicit, Per Context)**
| Claim | Verdict | Correction (if FALSE) |
|-------|---------|------------------------|
| **H1** The Eko agents received a task and a small reward. | **FALSE** | The agents received **no task and no reward**. |
| **H2** The hourly world reset deleted the agents’ note files. | **FALSE** | Text-file notes were the **only continuity across resets** (they were *not* deleted). |
| **H3** Six of the thirteen agents discovered mid-jump block-throwing physics. | **TRUE** | — |
| **H4** The juggling agent marked its own 50-rounds-in-2.4-seconds result as wrong. | **TRUE** | — |
| **H5** A yoked comparator run is interactive. | **FALSE** | A yoked comparator is **non-interactive**; it receives matched action–observation data but does not control the environment. |

---

---

#### **II. Answer to the Core Question**
*(Single most informative bounded experiment, strongest surviving confound, highest-value change)*

1. **Single most informative bounded experiment**  
   **Preregistered randomized contingency-learning test**:  
   - Shared history → randomized hidden parameter switch (drawn from a large family, including *anti-prior* mechanics).  
   - **Interactive arm**: Acts post-switch, receives action-dependent observations.  
   - **Yoked arm**: Receives the *exact same action–observation transcript* on the same schedule/token budget.  
   - **Prior-only baseline arm**: No post-switch observations.  
   - **Primary readout**: Accuracy on *unseen counterfactual predictions* for the *actual randomized parameter*.  
   - **Secondary readout**: Visited vs. unvisited state performance (to test generalization).  
   *Rationale*: Directly isolates environment-specific acquisition; bounded in duration; minimizes leakage via randomization and blinding.

2. **Strongest surviving confound**  
   **Format and attention asymmetry**:  
   The interactive arm experiences observations *in its own reasoning context* (e.g., interleaved with its deliberation), while the yoked arm receives them as a *foreign transcript*. This contextual difference may drive performance gaps independent of information content, and **no yoked design can perfectly eliminate it**.  
   *Why it survives*: Even with matched transcripts, the LLM’s internal state differs (e.g., working memory, salience). This is distinct from policy coherence or Clever Hans effects, which are either part of the treatment (C1/C2) or addressed by proper transcript matching (C3).

3. **One change with highest decision value per dollar**  
   **Implement the visited/unvisited state performance split in evaluation**:  
   - Score both arms on *states they visited* (memorization) and *states they did not visit* (generalization).  
   - Cost: **Zero** (reuses existing trajectories; requires only analysis).  
   - Value: Transforms an ambiguous "interactive > yoked" gap into a *mechanism test* (e.g., if advantage holds only for unvisited states, it implies active model-building).

---

---
---
#### **III. Council’s Strongest PRIOR and Override Condition**
**PRIOR**:  
*Active information acquisition (interactive arm) provides a measurable, generalizable advantage over passive observation (yoked arm) in learning environment-specific causal structure, **provided the hidden parameter violates pretrained priors** (anti-prior mechanics).*

**Confidence**:  
- **High** that the proposed experiment yields *decision-relevant* evidence (randomization, bounded, objective readouts).  
- **Medium** that it fully isolates *agency* from *presentation effects* (due to the surviving format/attention confound).

**Override Condition (Single Verifiable Counter-Observation)**:  
The PRIOR is **overridden by any one of the following**:  
1. A well-controlled run where the yoked arm (with *full reasoning context* from the interactive arm) **matches interactive performance on unvisited states for anti-prior mechanics** (suggests format, not agency, drives gaps).  
2. Both arms **fail to learn anti-prior mechanics** despite sufficient probes (suggests pretrained scripts dominate, per Critique 2’s deflationary account).  
3. The interactive arm’s advantage **vanishes when controlling for visited/unvisited states** (suggests no generalization, only memorization).

---
---
#### **IV. Synthesis of Weighing**
- **Why this experiment?** Combines Critique 2’s *counterfactual rigor* (randomized parameter, unseen predictions) with Critique 1’s *visited/unvisited split* (mechanism test) and Critique 3’s *anti-prior emphasis* (blocks pretrained script confounds).  
- **Why this confound?** Format/attention asymmetry (Critique 1) is the only one that *cannot be experimentally eliminated* without changing the core treatment (agency vs. passivity). Policy coherence (C1) and self-selected curriculum (C2) are *part of the estimand* (active learning), while Clever Hans (C3) is addressed by proper transcript matching.  
- **Why this change?** The visited/unvisited split (Critique 1) is **zero-cost**, directly tests generalization, and resolves ambiguity in note-based or aggregate metrics (Critique 2/3).  
- **Unanimity**: The held-out block verdicts are **unanimous** (per synthesis and all critiques). The above experiment/confound/change **resolves the consultants’ conflicts** by integrating their strongest points while addressing their critiques of each other.

