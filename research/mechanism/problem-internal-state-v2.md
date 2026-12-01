# The internal-state problem, widened (operator decision, 2026-12-01, second; binding)

This **amends** problem-internal-state.md. Received in chat on 2026-12-01 at about 07:30Z.
- **IS-9 (to-test/internal-state.md) is no longer the design.** It is kept as history and as a source of constraints (below).
- **Q-IS1 and Q-IS2 (reports 16–18) are superseded by this decision**, to the extent they concerned IS-9's form.

## The decision (the operator's words, kept close)

**1. What is wrong with IS-9.** Read plainly, it is:
- five scalar needs;
- two linear delta-rule memories (value dimension about 130);
- a 64-dimensional recurrence;
- an episodic store;
- fixed innate readouts.

That is the "few variables plus linear maps" design ruled out from the start. Emotion is meant to emerge from a rich learned state. Here the state is small, and almost nothing large is learned.

**Keep IS-9's results as constraints where they still hold:**
- the pull fading to zero at satiation;
- per-person baselines;
- bond intake only while the partner is present.

Do not treat IS-9 as the design.

**2. The critique loop changes.**
- **Provability and numerical checkability are no longer criteria** for keeping or dropping a design. Proofs need not be rigorous. Derivations and arguments are welcome where they help, but **a design is not to be shrunk to make it provable**.
- **Judge candidates by:**
  - the richness of the state and of what it learns;
  - how well they serve the goal: emotion that emerges from the state, reading the partner through the agent's own body, and learning by living;
  - the novelty of the core mechanism, on the level of attention;
  - whether they can be trained and run under the compute below.
- **Critiques should name what a design cannot express,** not only what cannot be proved.

**3. Compute changes.**
- **Training** runs on rented cloud GPUs, which are cheap. Tens of dollars per run is acceptable, and more for the main model if justified. Seamless Interaction can be processed, and the models trained, in full on GPUs.
- **Only live inference** must fit the M1 Pro 16 GB: the whole stack at or under 12 GB, in real time. A model of tens of millions of parameters at inference is fine, and a larger one is fine if it is measured to run.
- **Training specs are written for GPU training,** with the expected GPU type, hours and cost.

**4. Directions to explore** (not a prescription):
- a **large learned latent state** (hundreds to thousands of dimensions; a state-space or attention-based sequence model) **trained on the whole of Seamless**, in which emotion appears as **regions and trajectories**, not named variables;
- **needs as structure inside that state:** homeostatic vector fields or an energy landscape over the latent space, with **satiation a property of that structure**, not five scalars;
- **learned readouts** to face, voice and timing, not fixed innate weights. Keep only innate physical limits and innate reflexes;
- **continual learning built into the core, not attached:** test-time-training or fast-weight layers inside the state model, with consolidation and replay, and a stated account of stability against forgetting over weeks to months;
- **the coupling to Claude** without numbers or words about the state.

**5. Evaluation.**
- Published benchmarks and protocols, as published.
- That includes **established continual-learning evaluation protocols** for the long-horizon learning.
- **Long-horizon tests built from Seamless sessions in sequence.**

**Rules that stay:**
- no emotion labels or classifiers below Claude;
- no hand-coded behaviour rules;
- copying is not prevented;
- Principle 6 as rewritten (social bonding as a satiable need; nothing maximises the user's expressions).

**Process:** read, design several candidates, critique, iterate. Hand off to research/mechanism/to-test/. Write only under research/mechanism/.

## Constraints carried from IS-9 (they still hold)

| From IS-9 | Kept as |
|---|---|
| The pull fades to exactly zero at satiation (P2 iv) | a required property of the new needs' structure: at satiation, the need's effect on behaviour vanishes |
| Per-person baselines (T_j: his long-run median and MAD) | the partner is read relative to his own long-run baseline |
| Bond intake only while he is present (the presence gate) | required |
| No learned component targets his expressions; L25 as narrowed | required (Principle 6) |
| The own-voice echo is masked from intake | required |
| The rate identity: relieving intake ≤ the leak in the long run | expected of any satiable need structure; to be shown in the new form, by argument |
| The stated limits: replays and third parties can feed the bond | still true of any design without a contingency test; stated |
| The avatar's readable range (a mouth-smile read) | a body limit, until the face work (D173) widens it |
| Live stack measured at 8.9 GB without the state | the inference budget: about 3 GB for the state model |

## What changes for the search

- **New criteria:** problem 2 above. internal-state-obligations.md gets a v2 section.
- **New reading:**
  - large latent sequence and world models trained on dyadic data;
  - continual learning inside sequence models;
  - continual-learning evaluation protocols;
  - energy and vector-field structure over learned latents;
  - GPU training costs for models of this size.
- **New candidates (IS-v2-…)**, critiqued for **expressiveness and goal fit**, not provability.
- **M6** stays the harness. Its n_t slot takes the new latent state.

## Operator decision, 2026-12-01 (third): design in parallel, then compete (binding; received about 07:40Z, recorded 2026-12-01T07:34:50Z)

**Process from now on:**
1. **3–4 independent designer subagents in parallel**, each in its own direction, for example:
   - a large state-space or attention sequence model with learned latent dynamics;
   - an energy-landscape or homeostatic vector field over a learned latent;
   - an active-inference / predictive-processing model of the agent's own body, with the partner as a cause;
   - a test-time-training / fast-weight model in which learning by living is the core.

   Designers do **not** see each other's work until their first full candidate is written. Each follows the second decision (richness over provability; GPU training is cheap; only inference must fit the M1).
2. **Independent critic subagents that designed nothing** judge every candidate by the same criteria:
   - what the state can express and learn;
   - goal fit: emotion emerging from the state, reading the partner through the agent's own body, learning by living;
   - novelty of the core mechanism, on the level of attention;
   - trainability and runtime under the compute rules.

   Critics name what a design **cannot express**.
3. **Comparison on the published benchmarks and protocols prepared by the evaluation session under research/eval/.** This session reads them and never writes there.
4. **Keep the two strongest, cross-breed where it helps, iterate.**
5. **Report each round:** the candidates, the critiques, the scores, what was kept and why.

**State of research/eval/ at recording.** It holds the earlier falsifier registry only: F15, F16, F22, F24, and M.couple_pre (protocols, predictions, runs, results). There are **no internal-state benchmark protocols there yet.** Until the evaluation session adds them, candidates are compared on the published protocols named in problem-internal-state-v2.md and in M6's harness (measurements/state-uptake.md v3), and the comparison is redone when research/eval/ has them.

**Round naming:** IS-v2 round A (the first parallel designs), round B, and so on. Each round has a file candidates/is-v2-round-X/ with designer files, critic files, and a scoring summary.

## Operator decision, 2026-12-01 (fourth): design is the main work; no benchmark selection, no small trial training (binding; recorded 2026-12-01T07:47:37Z)

1. **Candidates are not compared** on benchmarks or on M6's harness, and are not trained at reduced scale to choose between them. Those steps are dropped from the competition. This supersedes step 3 of the third decision. research/eval/ is not used for selection.
2. **Each round:**
   - the four independent designers;
   - then the independent critics, who judge:
     - what each design can express and learn;
     - how well it serves the goal;
     - the novelty of the core mechanism, on the level of attention;
     - whether it can be trained on cloud GPUs and run live on the M1;
   - then cross-breeding and the next round.

   **The effort goes into the designs themselves.**
3. **When the strongest two or three candidates have stabilised,** they go to the operator **side by side, in plain language, with their critiques.** The operator chooses one.
4. **Only the chosen design is trained,** on the whole of Seamless on cloud GPUs, with a full training spec (GPU type, hours, cost). It is judged:
   - **first by the operator talking to it live,** and by what appears inside its learned state;
   - **then by published benchmarks,** used only as a **floor** (no worse than published models on basic timing and listener-response skills) and for outside comparison.
5. **If the chosen design fails in training,** return to the next candidate. That risk is accepted.

**Consequences for the search:**
- Critics do not score candidates on benchmark predictions or on M6.
- Each designer's evaluation section is kept as information for after the choice.
- M6 continues as a measurement of the present engine only if the build session wants it. It is not a selection tool.
