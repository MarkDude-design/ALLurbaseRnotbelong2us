# Council — 20261204T070229Z-expert-C1-41362344

Question: Critique the two-stage design for the Eko follow-up: name the single most informative bounded experiment, the strongest confound that survives your own critique, and the one change that most increases decision value per dollar.

## Consultant 1

# Consultant 1: Critique of the two-stage Eko follow-up design

## The core problem: the yoked comparator's input is ambiguous

The design says the comparator "receives a matched continuation of the interactive arm's actions" and that both arms get "no post-switch observations." Those two phrases can be read two ways, and both readings break the comparison.

- **Reading 1: neither arm sees post-switch observations.** Then the interactive arm is not actually interacting after the switch. Stage A can only measure pre-switch priors.
- **Reading 2: the yoke gets the actions but not their outcomes.** Then any interactive advantage mixes up two things: having the information, and having chosen the actions that produced it. A "Stage-A advantage" would be largely guaranteed and uninformative.

The comparator that answers the question actually being asked is an **information-matched yoke**. It receives the interactive arm's complete post-switch action and observation transcript, in real time, with the same token budget. The only difference between the arms is agency: who chose the actions.

## The single most informative bounded experiment

Run Stage A only, with three arms per seed and the same hidden-parameter switch.

1. **Interactive.** The agent acts live and sees the outcomes of its actions.
2. **Information-matched yoke.** The agent reads the interactive arm's full transcript. It cannot act.
3. **Scripted-policy control.** A fixed, parameter-independent action script runs in the switched world, and the agent sees the outcomes. This matches the interactive arm on action count and timing.

**Outcome:** held-out prediction of behavior that depends on the parameter. For example, "where does a block thrown mid-jump land under the new value?"

**Secondary measure: policy sensitivity.** Can the post-switch parameter value be decoded from the interactive arm's own action choices?

How to read the results:

| Result | Interpretation |
|---|---|
| Actions do not depend on the parameter, and interactive ≈ scripted | Scripted or enacted exploration |
| Actions depend on the parameter, and interactive > yoke | Interaction-derived knowledge: the agent asked the world its own questions |
| Interactive ≈ yoke, both > scripted | The data matters, not the act of choosing |

The Eko juggling episode suggests one further coded measure: **self-detected impossibility.** That agent flagged 50 rounds in 2.4 seconds as physically impossible. The equivalent here is the rate at which each arm notices that its own post-switch results conflict with the prior physics. Yokes can only notice this about someone else's data, so a gap here is diagnostic.

The design is bounded: one parameter, one switch, short post-switch windows. Stage B is gated on Stage A showing a real effect.

## The strongest confound that survives my own critique

**Framing and engagement asymmetry.** Even with matched information, "you are acting in a world" and "you are reading a log" are different prompts.

- They plausibly change how the agent allocates tokens, how invested it is in its hypotheses, and how carefully it reasons.
- Equal budgets do not equalize how the budget gets used.
- An interactive advantage could therefore reflect role framing rather than any knowledge gained from interaction.

Partial mitigations:
- Give the yoke a first-person framing ("these were your actions").
- Report token-use and reasoning-length distributions for both arms.

Neither mitigation fully removes the confound.

A related inherited caveat: in the original Eko data, Spire 10.3 vs 3.5 compares play-era agents with non-played agents. That shows exposure helped, not that interaction did. Do not cite it as prior evidence for the interactive arm.

## The one change that most increases decision value per dollar

**Replace symmetric note ablation in Stage B with note cross-fostering.**

Fresh instances receive either their own arm's notes or the other arm's notes. This is a 2×2: writer arm × reader arm.

Symmetric ablation only tells you whether notes matter at all. It also leaves "B-despite-ablation" as an unresolvable label of "leakage." Cross-fostering instead separates two possibilities:

- **The knowledge lives in the notes.** Yoke-instances reading interactive notes recover the advantage.
- **It lives in something else.** That could be leakage, instance state, or the interactive arm simply writing more notes.

It also directly tests the most obvious Stage B confound: the volume and quality of the notes themselves.

The added cost is small: the same Stage B runs, with assignments reshuffled. Pair it with gating Stage B on a positive Stage A result, so retention is never paid for when there is nothing to retain.

## Consultant 2

## Consultant 2 — skeptical assessment

The strongest deflationary account remains that **scripts, transcript cues, and note-based priming explain the reported behaviors**. The physics discovery, self-correction, and later challenge advantage are interesting, but none alone distinguishes those mechanisms from a more substantive account of learning through play.

### Main critique: Stage A suppresses its proposed mechanism

A hidden parameter switched **after a shared history** cannot support parameter-specific adaptation if **neither arm receives post-switch observations**. “Live interaction” then offers no specified information channel for discovering the change. A null result would be unsurprising and weakly informative; an advantage would first raise questions about unintended information channels.

The yoking also needs clarification. Matching an interactive agent’s actions does not necessarily match its observations or the causal relationship between action and consequence. Those are precisely the ingredients the experiment needs to separate.

Stage B is useful but its labels overreach:

- **A+B lost under note ablation** establishes dependence on the notes, not whether their content arose through experimentation rather than ordinary prompted inference.
- **B despite ablation** is a diagnostic alarm, not uniquely evidence of leakage. It could also reflect evaluation imbalance or another uncontrolled information channel.

### Single most informative bounded experiment

Run **one preregistered hidden-physics reversal with contingent versus replayed feedback**.

After an identical shared history, randomly switch between two physics settings that require opposite choices on a held-out challenge. Give the interactive arm a short, fixed number of probes and their resulting observations. Give the yoked arm the same action–observation transcript and inference budget, but no control over which probes are made. Withhold challenge feedback and score a locked final choice.

The primary endpoint should be **correct parameter-dependent choice**, not aggregate challenge score. The result of interest is whether choosing experiments adds value beyond reading their complete record. This bounds the claim tightly: active information acquisition, not consciousness, intrinsic motivation, or an unspecified learning faculty.

### Strongest surviving confound

**Probe selection itself can instantiate a pretrained experimentation script.** Even a clean interactive advantage could arise because the model selects useful tests and reasons over their results using existing capabilities. It would not establish an enduring change beyond context and notes—or explain why unprompted play occurred.

That is a limitation of interpretation, not a reason to dismiss a genuine causal advantage.

### Highest decision value per dollar

**Replace the “no post-switch observations” rule with a small, explicitly logged feedback budget.** Keep observations out of the held-out evaluation, not out of acquisition. This makes Stage A capable of testing its central claim before spending on retention runs.

### The one observation that would change my mind

A reproducible **interaction-by-hidden-setting effect**: under otherwise matched budgets, the interactive arm selects discriminating probes and then makes the correct opposite choices across the two unseen settings, outperforming a comparator given its complete transcript.

That would change my mind about whether closed-loop interaction contributes anything beyond matched textual priming. It would **not**, by itself, overturn the broader script-based explanation of Eko.

## Consultant 3

As a control specialist, my focus is on isolating the causal mechanisms of learning and preventing experimental artifacts from masquerading as capability. Here is my critique of the two-stage Eko follow-up design.

### Where the Randomized Hidden-Physics Switch Fools Us
The fundamental vulnerability in your Stage A design is the **"curated dataset" illusion**. If the interactive arm successfully probes the world, discovers the hidden parameter switch, and adapts, its action-observation trace becomes a highly optimized, causal dataset. When you feed this exact trace to the yoked non-interactive comparator, the yoked agent is no longer facing a generic passive environment; it is reading a perfectly executed scientific experiment. 

If the yoked arm successfully learns the new physics from this trace, you might falsely conclude that *interactivity* is unnecessary for this type of learning. In reality, interactivity *was* necessary to generate the specific sequence of probing actions; the yoked arm simply free-rode on the interactive arm's epistemic labor. 

### 1. The Single Most Informative Bounded Experiment
To isolate true interactive adaptation from passive deduction, run a **Cross-Yoked Prediction Experiment**. 
*   Create a shared history, then implement the hidden physics switch. 
*   Run the Interactive Arm. 
*   Run the Yoked Arm, but force it to *predict* the environment's response before revealing the interactive arm's actual observation for that step. 
*   **Preregistered prediction:** The interactive arm will demonstrate a steeper learning curve (measured by prediction error over time) immediately following the physics switch, whereas the yoked arm will show a lagged adaptation because it cannot actively execute counterfactual interventions to resolve its specific uncertainties. If the yoked arm adapts at the exact same rate, the learning is purely a function of the data, not the interactive loop.

### 2. The Strongest Surviving Confound
**The "Alien Scratchpad" (Generation Effect) Confound.** 
Even with symmetric note ablation in Stage B, comparing an interactive agent to a yoked agent suffers from a severe distribution shift. The interactive agent generated its own reasoning trace (scratchpad/internal monologue) leading up to the notes. The yoked agent is being forced to read another agent's reasoning trace. 

Large Language Models perform fundamentally differently when conditioned on their own generated text versus text generated by a different instance, even with the same weights. If the yoked arm fails in Stage B, we cannot know if it failed because it lacked interactivity in Stage A, or because processing an "alien" cognitive trace degraded its reasoning coherence.

### 3. The One Change That Most Increases Decision Value Per Dollar
**Implement "Active-Yoking" via forced hypothesis generation.** 
Instead of spending compute letting the yoked agent passively ingest the full Stage A trace, alter the yoked condition so that it must output a hidden-state hypothesis after every $N$ tokens of the shared transcript. 
*   *Why this maximizes value:* It eliminates the confounding variable of passive context-window glazing. By forcing the yoked arm to actively compute intermediate reasoning, you equalize the cognitive compute between the two arms. This cheaply transforms a weak control (passive reading) into a strong control (active deduction from fixed data), giving you a definitive answer on whether Eko's physics discovery requires closed-loop environmental feedback or just sufficient compute applied to the right logs.

