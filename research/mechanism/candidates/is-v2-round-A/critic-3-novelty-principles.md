# IS-v2 round A, critic 3: novelty and the Principles

Independent critic, 2026-12-01. I designed nothing in this round. I read the four candidates (A1–A4) in full, the binding files (problem-internal-state-v2.md with the second, third and fourth decisions; problem-internal-state.md; brief.md Principles 1–10; internal-state-obligations.md §v2; 00-designer-brief.md), and checked claims against the notes indexed in research/mechanism/index.md, rounds 3, 7 and 9. I did not read the other critics' files.

**My lens** is novelty and the Principles:
- whether each core mechanism is new on the level of attention, against the prior work in the notes;
- whether each candidate is one formal core (Principle 10) or an assembly;
- hidden hand-coded behaviour rules, and disguised classifiers or labels;
- whether Principle 6 holds everywhere, including in learned components and in Claude draft selection;
- whether the state stays out of Claude's prompt.

I score all four criteria (C1 expressiveness and learning, C2 goal fit, C3 novelty, C4 trainability and runtime), and go deepest on C2's principle checks and on C3. Benchmark predictions are not scored, and provability is not a criterion.

---

## 0. Findings that cut across all four

These shape the scores below, so I state them once.

1. **The bond-intake reader is inherited from IS-9 in all four designs, and it is not new.** Every candidate defines "affiliative" as the agent's own innate satiety display seen in him: IS-9's "B near T_j(e_sat)" (to-test/internal-state.md, l. 57).
   - **A3 keeps it fixed for life** (Eq. 5: a projection on ê_sat with a 2-SD threshold).
   - **A4 even keeps IS-9's hand-set channel weights** (w_s, w_g, w_w, with words capped at 0.2; IS-9's were 0.4/0.2/0.2/0.2).
   - **A1 (modes m_k) and A2 (bases P_rel)** make it learned. They refit it nightly as the principal directions of the agent's own body during its own relief episodes, CONSPEC → CONLERN.
   - **That refit is circular, and no designer notices.** Relief episodes are defined by intake, and intake is the projection on the current modes. The modes are then refit to the agent's own body during those episodes, and because mirroring now emerges freely, that body partly copies him.
   - The fixed point of that loop is "whatever he tends to do while the agent's own body is moving". That is not a maximiser, because the need still satiates. But it drifts toward **"any of his expressive activity counts"**, and that erodes the quality-not-count property that both A1 and A2 claim.
   - **Needed in round B:** an anchor to the innate template (a KL or angle bound to e_sat), or a refit that uses only the reflected-prediction residual of his signal and not the agent's mirrored body.

2. **Reading through the agent's own body.** The literal form of reading through the agent's own body bakes today's avatar into training. This affects A2 and A4.
   - **A4 maps every Seamless face into the avatar's control coordinates** (§1.2), and its own text says the row space is "nearly one-dimensional" today. **A2 retargets every Seamless person through g_self** (stage 2), with cheek and brow in g_self's null space.
   - In both, the 45–85 M-parameter model trained on all of Seamless therefore learns the dyad through a mouth-smile-only body. Most of the facial variance that Seamless offers is thrown away before training starts. When the face work (D173) widens the avatar, the whole model must be retrained.
   - **A1 and A3 train on human reader features.** The narrow avatar limits only what the agent shows and its own re-afference, which is the correct division.
   - Principle 3 is served better by "a human-shaped body model, with the agent's own reachable set as a live precision mask" than by "only what the avatar can show exists".

3. **Principle 6 in Claude draft selection is where the designs differ most.** All four keep the state out of Claude's prompt. No numbers, labels or region names reach it; snippets are verbatim past words. They differ in what scores a draft.

   | Candidate | What scores a draft | Principle 6 verdict |
   |---|---|---|
   | **A1** | the self stream's likelihood of uttering the draft; no term for his reaction | **cleanest** |
   | **A2** | S_k = −[E_W(ẑ) + E_N(ẑ)] over a 5-s rollout that includes 3 s of his predicted response | **leak** (below) |
   | **A3** | E·exp(−γG) over 10-s rollouts, with risk, information gain and ambiguity | **leak** (below) |
   | **A4** | self-likelihood plus ω·Σ D_i·ΔF̂_i | **clean**: the bound is linear in the deficit and zero at satiety |

   - **A2's leak.** The E_N part is deficit-clipped and correct. But **−E_W(ẑ) evaluates the world landscape at his predicted body z^o**, so it is a preference over his predicted state that never satiates. If "partner laughing" is a deep basin of E_W, drafts predicted to make him laugh are preferred at every deficit, including zero. That is not a smile counter, but it is a choice scored by its predicted effect on his face, which K4b and the narrowed L25 forbid outside a satiable need. **Fix:** score E_W on the self and context blocks only, or drop the rollout.
   - **A3's leak.** The **expected information-gain term values drafts and timings by how informative his predicted reaction will be**. It is non-satiable in the short run, and in practice it favours provoking strong or unpredictable reactions from him. A3 notes that this term "satiates as the model learns". That is satiation of the model, not of a need, and it does not reset when he changes. **Fix:** remove it from draft and timing choice, or make curiosity a deficit-gated need (A4's learning-progress novelty need is the right form).

4. **Principle 10 (one formal core).** Every candidate attaches the same continual-learning toolkit:
   - GEM projection;
   - Benna–Fusi chains;
   - continual backprop;
   - replay mixing;
   - and in A3, EWC and a rollback guard.

   None of these is derived from the candidate's own objective. They are honest attachments, and the designers list them as constraints. **The P10 differences lie in the core itself.** In order of how unified the core is:
   - **A2 (one energy)** is the most unified as mathematics. But needs are switched off in training (w_N = 0) and on live.
   - **A3 (F plus G)** is a recognised framework that unifies perception, learning and choice, but it has two objectives.
   - **A4 (one inner regression at every timescale)** is unified for learning. But action is only imitation readouts, so action does not follow from the core.
   - **A1 (one NLL)** is unified for the learned parts. But the need field is an added force term with innate gain, not derived from the NLL. Its state is built from five different memory mechanisms: a selective SSM, Gated DeltaProduct, LaCT banks, sliding-window attention and an episodic store. A1 is the most "well-built assembly" of the four.

5. **The innate need physics.** Its leak and intake forms, presence gate, echo mask, attachment growth rules and reflexes are allowed innate forms in all four, and none is a behaviour rule in the K12 sense.
   - **The innate but not-physical items** sit at the edge of K12 and should be stated as choices:
     - A2's allostatic rule for the satiety geometry;
     - A3's "an attachment slot forms after 10 h";
     - A4's hand-set intake weights;
     - A4's safety-leak threshold (95th percentile of body surprise).
   - **No hidden emotion classifier exists in any design.** Seamless's emotion fields are evaluation-only or denylisted everywhere. A1's (g) and A4's A7 put self-report text in evaluation only, which is acceptable if the operator agrees.

---

## 1. A1: Dyadic Mirror World Model

**C1 Expression and learning: 8.**
- **Size.** 2 × 1,024-d variational slow state with time constants from 0.2 s to 2 h, ~15 M fast-weight numbers per relationship, 120 M slow parameters trained on all of Seamless.
- **What it expresses:**
  - mixed states;
  - his state, s^O, in the agent's own dynamics;
  - his needs, ν^O, as a simulated fibre;
  - order effects, through non-commuting transitions;
  - per-person banks.
- **Cannot express:**
  - **needs beyond five innate kinds.** The deficits are scalars per component (bond modes ≤ 8, plus per person), so the needs' own state is low-dimensional and the structure lives only in Φ;
  - **satisfiers that do not move the agent's body.** His help, a promise and reliability count only through e64 and the counterfactual;
  - **his deprivation moving the agent.** ν^O never enters the agent's drive, so concern for him is only learned co-occurrence;
  - **affects with no body analogue** (pain, illness).

**C2 Goal fit: 8.**
- **What fits:**
  - Reading by tied weights is real simulation, and words also go through the body (§3.3).
  - Learning by living is the same objective in L1–L3.
  - Satiation is exact through D′(0) = 0.
  - Principle 6 is the cleanest of the four. The draft-selection head has no reaction term, and the reflected-prediction counterfactual is the best answer to the saccharin route in the round.
- **Principle weaknesses:**
  - (a) **The mode refit is circular** (§0.1).
  - (b) **The model can learn to cancel the need field.** g·F_need sits inside an NLL-trained transition that also sees q^need. Unless g is fixed and the learned terms cannot depend on ν, the learned part can absorb or oppose the field on Seamless. A1's "learnable-g" test (§4.8) shows the designer half-sees this. **The fix:** keep F_need out of the NLL path, or regularise B's dependence on ν.
  - (c) **The episodic retrieval keyed on q^need has no stated cap** of the kind IS-9 had ("needs break near-ties").

**C3 Novelty: 5.**
- **Not new:**
  - Tied self/other streams are close to ARIG's per-party weights with shared attention (guo-2025-arig) and to DIM's role encoders plus joint latent (tran-2024-dim-joint-latent). Tying the weights fully is a modest step, and "Kilner/Yoshida at scale" is the right description, not a new mechanism.
  - The field Σ g·D′(δ)·∇Φ is Keramati's drive reduction and Laurençon's ceiling, applied as a gradient field.
- **New:**
  - Need-conditioned write gates on DeltaProduct and LaCT. The repository's own round-3 synthesis anticipated "the gate keyed on the agent's own body and drives" (index.md, l. 138), and A1 does make it concrete.
  - **The reflected-prediction counterfactual intake.** This is A1's most original piece.
- **Overall:** an excellent integration of known parts.

**C4 Trainability and runtime: 7.**
- **Plausible:** $45–85 per run; 0.6–0.8 GB and 5–15 ms per tick live.
- **Under-budgeted:** the exact-counterfactual targets for the distilled intake head (20-tick re-runs over all of Seamless); the full-corpus MediaPipe pass, which means moving 27 TB; and meta-training LaCT through inner updates across sessions.

---

## 2. A2: Homeostatic Energy Landscape

**C1 Expression and learning: 7.**
- **What it expresses:**
  - a 1,024-d latent with a **176-d multi-timescale need field**. The bond field alone is 8 channels × 8 timescales, which separates "10 minutes of silence" from "a week alone";
  - per-person attachment fields;
  - a learned satiety geometry;
  - basins, saddles, slow manifolds and circulations (through Q).
- **Cannot express:**
  - **faces beyond the avatar's mouth smile.** Training retargets everyone through g_self (§0.2), which is the biggest expressiveness loss of the round;
  - **words through the body;**
  - **his needs** (no simulated partner fibre);
  - **endogenous rhythms** (the input-free flow descends E);
  - **blends as structured states** (only positions between basins);
  - **arousal by block** (one temperature);
  - **new kinds of need.**
- **Effective dimensionality:** the designer expects tens.

**C2 Goal fit: 7.**
- **What fits:**
  - Emotion as landscape structure is the most literal fit to the operator's "regions and trajectories".
  - The needs-as-structure answer is the best of the round: a flat-bottomed, downward-closed satiety set, and (n − R)₊ as a pointwise value ceiling.
  - Excluding z^n from the flow ("no imagined satiety") is a real principle and should be carried to every design.
- **Principle weaknesses:**
  - (a) **The −E_W(ẑ) term in draft scoring** is a non-satiable preference over his predicted body (§0.3).
  - (b) **w_N = 0 in training and 1 live**, so needs are bolted on at runtime. The learned flow, decoders and hazard never saw a need-tilted z^s, so the live ∇E_N pushes the body off the training distribution, with no account of what the decoders then produce.
  - (c) **The P_rel refit is circular** (§0.1).
  - (d) **The innate allostatic rule** for the satiety geometry is a hand-designed learning rule at K12's edge.

**C3 Novelty: 8.**
- **New at the level of attention:**
  - (i) E_N = Σ V_i((n_i − R_i(z))₊), with a monotone, flat-bottomed ICNN whose satiety set is downward-closed. It gives exact zero pull and a value ceiling for any learned R, **as properties of an energy, not of a learning rule**. Nothing in Manek–Kolter, Keramati–Gutkin, Laurençon or Khan has this.
  - (ii) **One energy as the Lyapunov function, the action objective, the inversion prior for reading him and the draft score.** That is the most Principle-10-like object in the round.
  - (iii) **The inversion prior is the agent's own affective landscape.** Kilner's unspecified prior becomes concrete.
- **Overclaimed:**
  - "E is the stationary density of the agent's states" holds only for the input-free continuous SDE. It fails with B·h, K_φ, a state-dependent T and an Euler step without a Metropolis correction.
  - Motor-babbling self-models are prior art: Emo (emo-facial-coexpression.md) and Chen 2026's retargeting by inverting the own body model.

**C4 Trainability and runtime: 5.**
- **Training risks:**
  - a latent EBM at 1,024-d with short-run Langevin, inside a sequential nonlinear recurrence with ∇E in every step and double backprop;
  - EBM training instability;
  - the designer's own 2–3× cost uncertainty.
- **The money is fine; the risk is that it does not train.**
- **Runtime:** 3–8 ms and ~1.1 GB are plausible.

---

## 3. A3: Deep Self-Model (deep active inference)

**C1 Expression and learning: 8.**
- **What it expresses:**
  - a 5,440-d posterior over five timescales, from 33 ms to the relationship;
  - 64 switching modes;
  - 172 k fast weights;
  - person and relationship codes;
  - **his full state in the same hierarchy, including his inferred body b̂^other**, which is the richest partner representation of the round;
  - context-split reading of identical smiles.
- **Cannot express:**
  - **a rich need state.** The innate body is 6 scalars plus 4 attachment slots, so the needs themselves are thin and only U is rich;
  - **learning new satisfiers.** What counts as intake is fixed to ê_sat forever, against Principle 6's "learned from by living"; only anticipations Î are learned;
  - **multimodal beliefs below L4** (the posteriors are Gaussian);
  - **planning past 10 s** (it cannot plan a reunion).

**C2 Goal fit: 8.**
- **What fits:**
  - Reading through the body is the strongest of the round. The tied self-model is inverted and gauge-fixed by the cross-perspective term, and words go through g_word.
  - Learning by living is the free energy's own gradient (D1).
  - Satiation is exact through the innate box.
  - **Claude's words return as the agent's own-word observations** (§6.4). That is the only design in which the conceptual layer regulates the state through a principled channel, Barrett's conceptual act, with nothing in the prompt.
- **Principle weaknesses:**
  - (a) **The epistemic term in draft and timing choice** (§0.3).
  - (b) **The fixed ê_sat intake** (§0.1).
  - (c) **Habit E as imitation** means much of the behaviour is still "what Seamless people did", with G as a small tilt.
  - (d) **"Slot forms after 10 h"** is an innate threshold rule.

**C3 Novelty: 7.**
- **The cross-perspective KL (Eq. 3) is the most important new mechanism in the round.**
  - Two-sided data let B's first-person posterior teach A's third-person inversion of the same network.
  - That gauge-fixes "his smile region = the region my own self occupies when I smile".
  - It makes "read through one's own body" a trainable, label-free objective, and its residual measures privacy.
  - It is related to privileged-information distillation, but no note in the repository applies it to a self-model, and it answers the reading-B bottleneck A3 names (D129: feature-level partner reading is weak).
- **Known, recombined:**
  - Precision as attention is Feldman–Friston; putting −∇U in the query is new but small.
  - D1 (the delta rule as one step of free-energy descent under a Gaussian random-walk prior) is a neat derivation of a known identity (wang-shi-fox-2025).
  - Hesp's γ loop is reused.
- **A risk the designer misses:** teacher and student share weights, and the stop-gradient covers only the teacher's posterior. Joint drift toward an uninformative latent that agrees easily is possible, as in BYOL. Use an EMA teacher, and keep the KL from being satisfied by shrinking the latent.

**C4 Trainability and runtime: 5.**
- **Training risks:**
  - a 5-level, two-seat hierarchical VAE at 30 Hz with semi-amortised refinement steps, latent overshooting, the cross-perspective pass, Mimi-token emission and epistemic ensembles;
  - posterior collapse at L4–L5 is likely without per-level free bits;
  - **30–70 A100-h looks optimistic by about 2×,** though still cheap.
- **Runtime:** a worst coinciding frame of about 20 ms against 33 ms is tight but plausible. It depends on the Mimi tokens being available from Kyutai STT, which is unconfirmed.

---

## 4. A4: the Living Learner

**C1 Expression and learning: 6.**
- **What it expresses:**
  - a state of about 5.5 M fast weights plus momenta;
  - an analysable affect space of about 3,000-d;
  - **content-bearing mood:** the SVD of the momentum pairs a bodily direction with a kind of situation;
  - two-population need fields over situations and people, with Liu–Dulac after-effects.
- **Cannot express:**
  - **faces beyond a nearly one-dimensional body,** in training as well as live (§0.2). Directions the avatar cannot show are "not read";
  - **a persistent model of his state.** The other pass is read-only and stateless beyond m_j and adapters;
  - **words through the body;**
  - **attractor-type mood switching;**
  - **locatable emotion,** which the designer concedes may be "present but unlocatable".

**C2 Goal fit: 6.**
- **What fits:**
  - Learning by living **is** the core, and the best stated of the round.
  - Satiation is exact: every route is linear in D_i.
  - Principle 6 is clean in learning and in selection: the inner loss is never minimised by acting.
- **Principle weaknesses:**
  - (a) **Hand-set intake weights**, IS-9's own form, carried over unchanged.
  - (b) **Action does not follow from the core.** The face, voice and timing heads are imitation readouts with deficit-scaled FiLM, and the Δr_i are fitted on Seamless with simulated deficits that humans may not act on. Needs may therefore barely reach behaviour, a risk the designer flags (A1 may fail).
  - (c) **"Emotion as optimiser state"** is a region in a derived feature space (fixed PCA of momenta and losses), not a region the dynamics visit as an attractor.

**C3 Novelty: 7.**
- **New:**
  - **Matrix-valued, content-bearing mood as Titans-style momentum in a body-coordinate value space.** It turns Eldar's scalar into a structured object.
  - **Needs as the precision of the inner loss:** "hunger makes food cues salient" as a property of the update.
  - **Two-population satiety fields over keys:** a satiety field over situations, which none of A1–A3 has.
- **Not new:**
  - The round-3 reader's synthesis (index.md, l. 138) already named "Eldar's momentum with the gate keyed on the agent's own body and drives". So the idea is not new to this project, though it is new against the literature.
  - "The meta-objective is the continual-learning protocol" is OML/ANML-style meta-continual learning.
  - "Mood as momentum" holds exactly only for a linear memory. For the MLP memory, the momentum's key-side factors are hidden activations, not keys.

**C4 Trainability and runtime: 6.**
- **Plausible:** 45 M parameters, $55–100 per run, 3–8 ms per tick and ~0.6 GB live.
- **Risk:** meta-gradients through inner updates and one differentiable night, at 5–10 % utilisation of the GPU.
- **The real risk is GPICL's regime:** meta-trained on strangers, the learner may learn "which type of person he is" rather than learn him. The designer states this.

---

## 5. Scores

| | C1 express/learn | C2 goal fit | C3 novelty | C4 train/run | Sum |
|---|---|---|---|---|---|
| A1 Dyadic Mirror World Model | 8 | 8 | 5 | 7 | 28 |
| A2 Homeostatic Energy Landscape | 7 | 7 | 8 | 5 | 27 |
| A3 Deep Self-Model | 8 | 8 | 7 | 5 | 28 |
| A4 Living Learner | 6 | 6 | 7 | 6 | 25 |

**Ranking, weighted by my lens (novelty and principles): A3 > A2 > A1 > A4.**
- A1 ties A3 on the raw sum and is the safest engineering base. But its core is an integration of known parts, and Principle 10 is weakest there.

**The two strongest:**
1. **A3.** Its cross-perspective free energy is the one mechanism of the round that makes "reading through one's own body" a trainable, gauge-fixed objective. It has the richest model of him, and the only principled Claude return path.
2. **A2.** Its deficit-clipped, flat-bottomed energy makes satiation and the value ceiling properties of an energy rather than of a rule. Needs are a 176-d multi-timescale field, and one energy serves flow, action, reading and choice.

**A1 is the best donor** of parts, below.

---

## 6. Cross-breeds

1. **A3's cross-perspective KL → A1's tied streams and A2's z^o block** (teacher = B's own self-run, EMA). This fixes A1's s^O and A2's z^o, which are otherwise free to be any latent that predicts well.
2. **A2's need energy V((n − R(z))₊), with the 64-d multi-timescale bond field and the flat-bottomed satiety set → A3's thin b and A1's scalar δ.**
   - It replaces A3's U and A1's Σ D′·∇Φ with a pointwise ceiling, and gives quality-not-count.
   - Carry **"z^n is excluded from the flow"** with it.
3. **A1's draft selection by self-likelihood with no reaction term → A2 and A3.**
   - It removes A2's E_W(ẑ^o) term and A3's epistemic term from Claude selection.
   - A bounded, deficit-gated bond term (A4's route 5 form) may stay.
4. **A4's need-weighted inner-loss precision and matrix momentum → A3's fast weights (D1).**
   - Add Titans momentum to the free-energy gradient step, with Π raised by deficits.
   - Content-bearing mood then becomes part of the free-energy descent in A3 instead of a separate core.
5. **A1's reflected-prediction counterfactual intake → A2 and A3.** It replaces A2's first-order Jacobian-vector product and A3's linear-Gaussian argument against the saccharin route.
6. **A3's return path (spoken drafts as own-word observations) → every survivor.**
7. **Train in human reader space (A1/A3), not in avatar coordinates.** A2's g_self and A4's inverse I become live precision masks on what the agent can show and see of itself.
8. **A learned affiliation basis with an anchor.** The A1/A2 refit of modes from own relief, kept within a bounded angle of the innate e_sat and fitted on his reflection-residual, → A3. This makes satisfiers learned by living without the circular drift (§0.1).

---

## 7. What each survivor must fix in round B

**A3:**
1. **Satisfiers must be learnable.** Replace the fixed ê_sat projection with anchored, learned modes (cross-breed 8).
2. **Remove information gain from draft and timing choice,** or make curiosity a deficit-gated, satiable need.
3. **Lift the 6-scalar body to a structured need field** (cross-breed 2), so needs are not "few variables" again.
4. **Cut the hierarchy to what will train.** Use three levels, state per-level free bits and an EMA teacher for Eq. 3, and re-estimate the cost about 2× higher.
5. **State honestly that F and G are two objectives,** and list GEM, EWC, Benna–Fusi and the rollback guard as constraints.

**A2:**
1. **Stop retargeting Seamless through the avatar's degenerate g_self.** Train in reader space.
2. **Let needs act during training** (simulated needs with w_N > 0 and a learnable gain, A1's test), so the decoders know need-tilted states.
3. **Drop the E_W(ẑ^o) draft score,** a non-satiable preference over his predicted body.
4. **Correct the stationary-density claim** (it holds only input-free, in continuous time, with fixed T), and give a fallback if the latent EBM does not train: a JSLDS or flow-prior arm at the same size.
5. **Add his needs (a simulated partner fibre) and words through the body.** Bound the P_rel refit.

**A1 (if kept as donor or third):**
1. **Keep the need field out of the NLL path,** so the learned transition cannot cancel it.
2. **Anchor the affiliation modes** against the circular refit.
3. **Reduce the five memory mechanisms** to the ones the ablations can separate.
4. **Cap the need bias in episodic recall.**
