# IS-v2 round A, critic 3: novelty and the Principles

> **Revised under the operator's sixth decision (2026-12-01; 00-critic-brief.md, "REPLACEMENT PROCEDURE").**
> - For each candidate: its strongest form first, then objections each with a repair, then novelty, then cost.
> - Scores are kept as information only. They are not averaged and not used to drop anything.
> - The first version of this file ranked and dropped by score sums. That procedure is withdrawn.

Independent critic, 2026-12-01. I designed nothing in this round.

**What I read:**
- the four candidates, A1–A4, in full;
- the binding files: problem-internal-state-v2.md (second to fourth decisions), problem-internal-state.md, brief.md Principles 1–10, internal-state-obligations.md §v2 and 00-designer-brief.md;
- the notes indexed in research/mechanism/index.md, rounds 3, 7 and 9, against which I checked the candidates' claims.

I did not read the other critics' files.

**My lens** is novelty and the Principles:
- whether each mechanism is new on the level of attention, against the notes;
- whether each candidate is one formal core (Principle 10);
- hidden hand-coded rules and disguised classifiers;
- whether Principle 6 holds in learned components and in Claude draft selection;
- whether the state stays out of Claude's prompt.

---

## 0. Points that apply to all four (each with its repair)

These recur in the sections below. I state them once here.

**X1. The bond-intake reader is inherited from IS-9.** Every candidate defines "affiliative" as the agent's own innate satiety display seen in him (to-test/internal-state.md, l. 57, "B near T_j(e_sat)").
- **A3** keeps the projection on ê_sat fixed for life.
- **A4** keeps IS-9's hand-set channel weights.
- **A1 (m_k) and A2 (P_rel)** refit it nightly from the agent's own body during its own relief episodes.
  - **The refit is circular.** Relief is measured by projecting on the current modes, and the modes are then refit to the agent's body during that relief. Because mirroring now emerges freely, that body partly copies him.
  - **The loop drifts toward "any of his expressive activity counts".** It stays satiable, so it is not a maximiser, but it erodes quality-not-count.
- **Repair:**
  - keep learned modes within a bounded angle (or KL ball) of the innate e_sat;
  - fit them only on the part of his signal that is not explained as reflection of the agent's own acts (A1's reflected-prediction residual), not on the agent's own mirrored body.

**X2. Reading only "what the avatar can show" bakes today's avatar into training (A2, A4).**
- A4 maps every Seamless face into the avatar's control coordinates, whose row space is "nearly one-dimensional" today. A2 retargets every Seamless person through g_self, with cheek and brow in its null space.
- **Repair:**
  - train in human reader space, as A1 and A3 do;
  - use the agent's own forward and inverse model only live, as a precision mask on what it can show and see of itself.
- The principle survives the repair, because the body model stays human-shaped and the agent's own body sets the precision.

**X3. Claude coupling.**
- **All four keep the state out of Claude's prompt.** Snippets are verbatim past words, and nothing numeric, labelled or named enters.
- **The risks lie in what scores a draft** (see A2 and A3).
- **Repair available to all:** use A1's scoring, the agent's own likelihood of saying the draft, plus at most a deficit-linear bond term in A4's route-5 form, which is zero at satiety.

**X4. The continual-learning toolkit is attached, not derived from any core.** All four attach GEM, Benna–Fusi chains, continual backprop and replay mixing (A3 adds EWC and a rollback guard).
- **Repair:** list them explicitly as constraints on the core, which Principle 10 allows, and derive at least replay from the core's own objective.

**X5. No hidden emotion classifier exists in any design.** Seamless emotion fields are evaluation-only or denylisted.
- Innate items beyond physical limits should be stated as choices, because they sit at K12's edge:
  - A2's allostatic rule;
  - A3's 10-hour attachment-slot threshold;
  - A4's intake weights and its 95th-percentile safety threshold.

---

## A1: the Dyadic Mirror World Model

### 1. Strongest form

**One causal body model, run twice in the same weights:**
- **self**, generating the agent's acts;
- **other**, filtering his face, voice, words and timing.

The two runs are coupled by cross-stream attention and differ only by a learned role gain. The model is trained on all 8,000 Seamless person-streams, and it carries:
- a 2 × 1,024-d multi-timescale slow state;
- fast weights whose write gates are set by need and surprise;
- per-person LaCT banks that persist across days;
- nightly adapters.

**If it works, it makes possible:**
- **Living with someone changes the agent's own manner.** By the tie, every lesson about him is a lesson about its own body, so its manner of speaking and expressing drifts toward the people it lives with. This is "acquired by living, through others" as a mechanism, and no other candidate has it.
- **He is placed in states of the agent's own repertoire, including deprivation (ν^O).** So "recognising in him the state I am in" becomes measurable as co-occupancy of regions.
- **A real answer to the saccharin route.** Bond intake is only the part of his signal that the world model cannot explain as his reflection of the agent's own acts.
- **The cleanest Principle 6 coupling to Claude.** Drafts are chosen by how likely this body is to say them now. There is no term for his reaction.

**Filling a gap.** A1 does not let his deprivation move the agent. A deficit-gated empathic term, D_self + w·D̂^O clipped like the agent's own, would give care without placation, because ν^O is inferred from his body and not from the agent's effect on his face.

### 2. Objections, each with a repair

| Objection | Repair |
|---|---|
| The need field g·F_need sits inside an NLL-trained transition that also sees q^need. On Seamless, the learned part can absorb or oppose the field | Stop gradients from the NLL into the field's path, or penalise B's dependence on ν; keep A1's learnable-g diagnostic |
| The affiliation-mode refit is circular (X1) | X1's anchored, reflection-residual refit |
| The deficits are scalars per component, so the needs' own state is low-dimensional | Graft A2's multi-channel, multi-timescale bond field and its deficit-clipped energy in place of δ and Σ D′∇Φ |
| Five memory mechanisms (selective SSM, DeltaProduct, LaCT banks, sliding-window attention, episodic store) make the design an assembly | Keep only those whose ablations separate: slow state, per-person banks, episodic store. State the rest as engineering, not core |
| The need bias in episodic recall has no cap | Add IS-9's cap (needs break near-ties only) |
| His deprivation never moves the agent | The gated empathic term above |

None is fatal.

### 3. Novelty

- **New:**
  - **the reflected-prediction counterfactual intake;**
  - **need- and surprise-conditioned write gates** on DeltaProduct and LaCT. The repository's round-3 synthesis anticipated the idea (index.md, l. 138); A1 makes it concrete;
  - **person-indexed relief landscapes.**
- **Borrowed:**
  - the tied self/other streams are close to ARIG (per-party weights with shared attention) and DIM (role encoders plus a joint latent); the full tie is a modest step;
  - the field is Keramati and Laurençon, applied as a gradient field.
- **The whole** is a strong integration. Its new parts are local.

### 4. Cost

- **Training:** about $45–85 per run. Under-budgeted are the exact-counterfactual targets and the full-corpus MediaPipe pass, which means moving 27 TB.
- **Live:** about 0.8 GB and 5–15 ms per tick. Plausible.
- (Scores as information: C1 8, C2 8, C3 5, C4 7.)

---

## A2: the Homeostatic Energy Landscape

### 1. Strongest form

**One scalar energy over a learned 1,024-d latent:**

  E = E_W + E_X + Σ V_i((n_i − R_i(z))₊)

- **E_W** is a world landscape learned from all of Seamless.
- **E_X** holds the episodic basins written by living.
- **The need terms:** each V_i is a monotone, flat-bottomed input-convex network on a 176-d multi-timescale need field, with a learned, downward-closed satiety set.

The state moves by a gradient-plus-rotation (Helmholtz) flow on E, with a learned metric and a learned skew rotation.

**One energy does four jobs:**
- it is the Lyapunov function of the state;
- the agent's act is the descent of its own body coordinates on it;
- it is the prior through which his body is read, so the same energy that makes the agent's emotions interprets him;
- it scores Claude's drafts.

**If it works, it makes possible:**
- **Emotion as literal geometry.** Basins, saddles, slow manifolds and circulations move, deepen and vanish as needs change, and that can be shown to the operator as a landscape.
- **Satiation and the value ceiling as properties of the energy, holding for any learned relief predictor.** A situation promising more than the deficit is worth exactly as much as one promising just enough.
- **Quality, not count, as geometry.** The bond field has 8 channels × 8 timescales, and the shape of the satiety set decides which mixes of being laughed with, listened to and looked at satisfy.
- **Daytime learning cannot make the state diverge,** for any weights.
- **"No imagined satiety" as structure.** The need coordinates are excluded from the flow, so a need falls only through intake.

**Filling gaps:**
- give him a simulated need fibre in z^o, evaluated with the same V and clipped;
- let his words act on z^o through the inversion prior (3.1), so words are read through the body;
- give the temperature per-block factors through G.

### 2. Objections, each with a repair

| Objection | Repair |
|---|---|
| **Principle 6 leak:** the draft score −E_W(ẑ) is evaluated on 3 s of his predicted body (z^o), a preference over his predicted state that never satiates | Score E_W only on the self and context blocks of the rollout, or drop E_W from scoring and keep only the deficit-clipped E_N (zero at satiety) |
| **Needs are bolted on:** w_N = 0 in training and 1 live, so the decoders never saw a need-tilted self-body | Train with simulated needs and a small learnable w_N > 0, as in A1's learnable-g test; fine-tune the decoders on Langevin samples under E_N |
| Training goes through the avatar's degenerate g_self (X2) | X2: train in reader space; use g_self only as a live precision mask |
| The P_rel refit is circular (X1) | X1 |
| **Overclaimed:** "E is the stationary density" holds only for the input-free, continuous-time flow at fixed temperature | Restate it as Lyapunov plus input-to-state boundedness, which is what the design uses; drop the density claim, or add a Metropolis correction for analysis runs only |
| A 1,024-d latent EBM with short-run Langevin inside a sequential recurrence, with double backprop, may not train | Fallbacks that keep the core: a denoising score-matching or flow-matching estimate of ∇E_W, kept a gradient field through a scalar output; train E_W on a slower subspace; JSLDS as the comparison arm. The need term (the core of the idea) does not depend on the EBM training method |
| His needs are not represented, and words do not go through the body | The gap-fills above |

None is fatal. The core, a deficit-clipped flat-bottomed need energy that shapes one landscape, survives every repair.

### 3. Novelty

- **New at the level of attention:**
  - **The need energy E_N = Σ V_i((n_i − R_i(z))₊),** with a monotone, flat-bottomed ICNN and a downward-closed satiety set. Exact zero pull and the value ceiling follow pointwise for any learned R. Manek–Kolter (one equilibrium, no inputs), Keramati–Gutkin and Laurençon (scalar drives; the ceiling as a theorem about returns) and Khan (a hand-designed cue × deficit) have none of this.
  - **One energy as Lyapunov function, action objective, reading prior and draft score.** It is the most Principle-10-like object in the round.
  - **The inversion prior is the agent's own affective landscape.** Kilner's unspecified prior becomes concrete.
- **Borrowed:** Pang's latent EBM, the Ramsauer Hopfield energy, Ma–Chen–Fox's complete recipe, and motor babbling (Emo; Chen 2026).
- **The whole is new.**

### 4. Cost

- **Training:** about $45–72 per run, perhaps 2–3× more for the sequential step and the EBM chains. The risk is whether it trains, not the money.
- **Live:** about 1.1 GB and 3–8 ms. Plausible.
- (Scores as information: C1 7, C2 7, C3 8, C4 5.)

---

## A3: the Deep Self-Model (deep active inference)

### 1. Strongest form

**One weight-tied hierarchical self-model of a body in conversation:**
- five timescales, from 33 ms to the relationship;
- 64 switching modes;
- fast weights at every level.

It is run as self and as other. Perception, learning at three speeds, and choice all descend one free energy plus expected free energy.

**The cross-perspective term.** Seamless records both bodies, so B's own first-person posterior about B teaches A's third-person inversion of the same network.

**If it works, it makes possible:**
- **"His smile-region" is, by training, the region the agent's own self occupies when it smiles.** Reading through one's own body becomes a gauge-fixed, label-free objective, not an analogy.
- **His inferred body (b̂^other) is meaningful.** His breath, startle and load are inferred in the agent's own interoceptive terms.
- **The privacy residual is measurable:** what one body cannot know of another, level by level.
- **Claude's spoken words return as the agent's own-word observations.** When it says "I missed you", its state moves toward where humans who say that are. This is Barrett's conceptual act as a mechanism, the only principled return path from the conceptual layer in the round.
- **The fast-weight update is the free energy's own gradient (D1),** so learning by living is not attached.

**Filling gaps:**
- learned satisfiers (X1 repair);
- a richer need state (A2's field);
- an EMA teacher for the cross-perspective term.

### 2. Objections, each with a repair

| Objection | Repair |
|---|---|
| **Principle 6 leak:** expected information gain values drafts and timings by how informative his predicted reaction will be. It is non-satiable in the short run, and it favours provoking him | Remove the epistemic term from draft and timing choice, or make curiosity a deficit-gated satiable need. A4's learning-progress novelty need is the right form |
| What counts as intake is fixed to ê_sat for life, against Principle 6's "learned from by living" | X1's anchored, learned modes |
| The innate body is 6 scalars plus slots, so the needs themselves are thin | Replace the bond scalar with A2's multi-channel, multi-timescale field and deficit-clipped energy; U becomes the expected V |
| Teacher and student share weights, so the cross-perspective term could collapse to an easy-agreement latent, as in BYOL | An EMA teacher; free bits per level; a variance floor on the student's latent |
| A 5-level, two-seat hierarchical VAE at 30 Hz with refinement steps risks posterior collapse at L4–L5 | Three levels (100 ms / 1 s / episode); per-level free bits and KL balancing; the person and relationship codes as plain amortised posteriors |
| Habit E is imitation, so G is only a tilt | Accept and state it. Ablating G is the test |
| F and G are two objectives (Principle 10) | State G as a constraint on F, which is the standard active-inference reading, and list the attached continual-learning tools (X4) |
| The plan horizon of 2–10 s cannot plan a reunion | Accept as stated; the learned intake predictions (Î) carry the anticipation |

None is fatal.

### 3. Novelty

- **New at the level of attention:**
  - **The cross-perspective free energy with a weight-tied self-model.** It is related in spirit to privileged-information distillation, but no note applies it to a self-model, and it targets the bottleneck A3 names (D129: weak feature-level partner reading). The operation is useful on its own and can be grafted onto A1 and A2.
  - **Claude's words as own-body observations.**
  - **−∇U inside the precision-as-attention query** (a smaller step).
- **Borrowed:**
  - precision as attention (Feldman–Friston);
  - the delta rule as one regression step (D1 re-derives wang-shi-fox-2025 under a free-energy prior);
  - Hesp's γ loop;
  - the RSSM-style training tricks.
- **The whole** is active inference recombined, around one genuinely new term.

### 4. Cost

- **Training:** 30–70 A100-h, likely about 2× more. Cheap either way.
- **Live:** a worst frame of about 20 ms against a 33-ms budget is tight. It depends on Mimi tokens being available from Kyutai STT, which is unconfirmed.
- (Scores as information: C1 8, C2 8, C3 7, C4 5.)

---

## A4: the Living Learner

### 1. Strongest form

**The state is a learner.** Deep fast-weight memories at four timescales (moment, conversation, relationship, self) keep regressing the agent's own embodied future. Its value space is the agent's own body and need intakes.

**If it works, it makes possible:**
- **Mood with aboutness.** The optimiser's matrix momentum S, through its SVD, pairs a bodily direction with a kind of situation: "lately, with him, on this topic, my body has fared worse than I predicted along a₁". It is mood-congruent in prediction, retrieval and expression, and only near that situation. No scalar-mood model has this.
- **Needs shape what is learned, not only what is done.** The deficit sets the precision of the inner loss, so "hunger makes food cues salient" is a property of the update.
- **Needs as fields over situations and people,** with Liu–Dulac after-effects: a short reunion's satiety fades while the accumulated need returns.
- **A learning rule meta-trained by the continual-learning protocol itself,** with a fixed, analysable rule beyond its horizon.
- **The fast levels stay within a fixed radius of the consolidated self.**

**Filling gaps:**
- train in reader space (X2);
- give the other pass a persistent partner state (a slow decaying trace of his simulated surprise and signature), so he is modelled over time;
- learn the intake weights by the X1 repair.

### 2. Objections, each with a repair

| Objection | Repair |
|---|---|
| Training through the avatar's nearly one-dimensional face (X2) | X2 |
| Intake uses IS-9's hand-set weights (K12 edge) | X1's learned and anchored modes, with channel weights learned from the agent's own relief |
| **Action does not follow from the core:** the readouts are imitation with deficit-scaled FiLM fitted on simulated deficits, so needs may barely reach behaviour | Let the readouts be conditioned on the memory reads under the need-weighted precision, so needs act through what is learned; add a deficit-linear drive-reduction term to the timing hazards (route-5 form, bounded) |
| Emotion sits in a derived feature space (fixed PCA of momenta), not in visited attractors | Let the slow-point analysis run on (h, W¹, S¹), which A4 already proposes, and report regions there; accept the "present but unlocatable" risk as a stated limit |
| "Mood as momentum" holds exactly only for a linear memory | Use a linear (or linear-plus-gated) memory at level 1, where the mood reading matters; keep the MLP memories at levels 2–4 |
| GPICL's regime: it may learn which type of person he is, not him | Accept and test it: FWT against a nearest-type baseline (A4 states this) |
| The partner is a read-only, stateless pass | The gap-fill above |

None is fatal.

### 3. Novelty

- **New:**
  - **Matrix-valued, content-bearing mood as Titans-style momentum in a body-coordinate value space.** The repository's round-3 reader synthesis (index.md, l. 138) named the direction, so the idea is not new to this project, but it is new against the literature.
  - **Needs as the precision of the inner loss.**
  - **Two-population satiety fields over keys.**
- **Borrowed:**
  - Titans, Atlas and Miras;
  - LaCT;
  - meta-continual learning (OML, ANML);
  - Eldar.
- **The whole is new.** The momentum-as-mood operation is useful on its own and can be grafted into A3's fast weights.

### 4. Cost

- **Training:** about $55–100 per run, with meta-gradients running at low GPU utilisation.
- **Live:** about 0.6 GB and 3–8 ms. Plausible.
- (Scores as information: C1 6, C2 6, C3 7, C4 6.)

---

## Verdict

**Single most original candidate: A2, the Homeostatic Energy Landscape.**
- It is the only candidate whose core is a new mathematical object rather than a recombination around one new term: a deficit-clipped, flat-bottomed, downward-closed need energy, inside one landscape that is at once Lyapunov function, action objective, reading prior and draft score.
- Exact satiation and the value ceiling hold pointwise for any learned relief predictor.
- **Runner-up for a single mechanism:** A3's cross-perspective free energy. It is the most important new operation of the round, and it is graftable.

**Fatal objections: none.** Every objection above has a repair that keeps the candidate's core idea. The most serious ones, each repairable:
- **Principle 6 leaks in draft scoring:** A2's E_W over his predicted body, and A3's information gain.
- **Training in avatar coordinates:** A2 and A4.
- **The circular refit of affiliation modes:** A1 and A2.
- **Needs absent from training:** A2's w_N = 0.

---

## Cross-breeds (information for round B)

1. **A3's cross-perspective term → A1's tied streams and A2's z^o** (EMA teacher).
2. **A2's need energy, satiety set and "need coordinates outside the flow" → A1's scalar δ and A3's thin body.**
3. **A1's draft selection by self-likelihood → A2 and A3,** with a deficit-linear bond term at most.
4. **A4's need-weighted precision and matrix momentum → A3's fast-weight step (D1),** making content-bearing mood part of the free-energy descent.
5. **A1's reflected-prediction intake → A2 and A3.**
6. **A3's return path for Claude's words → all.**
7. **Train in reader space; use the agent's own body model as a live precision mask → A2 and A4.**
8. **Anchored, reflection-residual affiliation modes → all.**
