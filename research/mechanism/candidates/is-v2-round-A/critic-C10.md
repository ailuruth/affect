# Critic C10: review of A7, A3, P7 and P8 (IS-v2 round A)

Critic C10, 2026-12-01. I designed nothing. I read 00-critic-brief.md and followed its **replacement procedure** (the sixth decision), which overrides the scoring-and-ranking procedure at the top of that brief. Binding context read: problem-internal-state-v2.md (decisions two to six), the primitive addendum, and brief.md Principles 1–10. I did not open any other critic's file or any other candidate. For novelty I checked the notes on AKOrN (miyato-2025-akorn.md) and complex-valued / rotating-feature networks (lowe-2022-2023-…); everything else I name as prior work comes from field knowledge, and I say so where it matters.

For each candidate, in order: (1) strongest form, (2) objections with repairs, (3) novelty, (4) cost last. Then my single most original pick, and the fatal list.

**A pattern shared by all four.** All four anchor "affiliative" in the same place: the agent's own innate satiety display, carried through its own reader or model, and projected onto what the partner does. This is IS-9's anchor in four new forms (A7: S_sat in layer-1 mode space; A3: ê_sat in reader space against an inferred act; P7: the bond tonic τ_b; P8: σ_sat over modes). So none of the four gets credit for novelty in the bond anchor itself. Each gets credit for what it does around it. All four also carry the same three limits: the agent's own stream live is a "Seamless person" generator; the avatar today reads back only a mouth smile; and replays or third parties can feed the bond. I do not repeat these limits under each candidate unless the candidate makes one of them worse or better.

---

## A7: the coupled-mode dyad

### 1. Strongest form

The relationship is a first-class dynamical object with its own state. In every layer, each of 512 modes holds a 2×2 complex joint operator Ξ = (q ∈ CP¹, ν_p, ν_q, η). Its coordinates have a fixed meaning:
- the joint pattern (who carries the motion, and at what relative phase);
- the persistence and rhythm of "us";
- the lock (how fast deviation from the pattern dies);
- the detuning (how fast the relative phase slips);
- the non-normal transfer (being drawn in).

That operator is selected by content, entrained by the realised co-motion through Oja's rule on the sphere, remembered per person (Ξ̄_j, consolidated in a Benna–Fusi chain), and restored at a reunion.

**What this makes possible that nothing else among my four does:**
- **"I know you by how we move together", as state rather than inference.** A3 and P8 infer a partner state and then couple to it. In A7 the coupling is the state. Rapport, drifting apart, leading, following, and complementing are positions and paths of Ξ. A relationship is a remembered operator field.
- **Mixed relational states.** One mode can mirror a smile in phase while the turn modes alternate in anti-phase, a slow warmth mode lets him lead, and a minutes-scale mode disperses. Those states differ per mode and per timescale, at the same tick. No other candidate here expresses "with you on one channel, against you on another" this directly.
- **Exact source attribution as the reading.** Given the operator path, layer 1 is linear in its inputs, so the agent's own mode field splits exactly into me←you, me←me, you←me and you←you. "What you put into my body" is computed, not inferred. The self–other locus ω = E(me←you)/E(me) is then a native quantity, the distinction Hoehl and Gallese require between being moved and producing one's own state.
- **The partner is read with "me", with roles exchanged.** Exact exchange equivariance comes from the parity construction (S A(q, ν, η) S = A(Sq, ν, −η)), so the same weights are "my body" and "your body".
- **Stability for every switching sequence,** by construction: the SU(2) factor is unitary and the Schur block is clipped. The operator can wander freely without the amplitudes blowing up.

**Gaps I fill.**
- **The alliesthesia gate.** It is written as "a-modes … decay more slowly", but the dynamics have no per-person decay: A is a joint 2×2 operator with pattern and deviation rates. The best reading that keeps the Schur form is to lengthen ν_p (pattern persistence) on modes whose pattern q overlaps S_sat with θ ≥ π/4. The other reading is to raise the input gate g on the partner source for those modes. Either keeps (P1).
- **Absence.** While he is absent, the you-stream should run on its own predictions (the free-running 20 % segments train this). Ξ̄_j then gives the agent a way to *anticipate* him: an expectation of how we would move. That is the closest any candidate here comes to a felt absence of a particular person, beyond a per-person reserve.

### 2. Objections with repairs

**O1. The coupling is not only Ξ: W_o mixes the partner into "me" before the mode step.**
u^a = W_s x̂^a + W_o x̂^b is a static, content-independent cross-input in every layer. So part of "how you move me" runs through a fixed matrix rather than through the operator whose coordinates are supposed to *be* the relationship. Attribution survives (P3 still splits by source, because W_o's output is partner-sourced). The interpretive claim "emotion is above all the trajectory of Ξ" weakens, because a share of coupling never shows in Ξ.
- *Repair A.* Drop W_o from layer 1, so that all partner influence on "me" in layer 1 passes through the off-diagonal of A(Ξ). Keep it in higher layers.
- *Repair B.* Gate W_o per mode by Sel, so it becomes part of the operator state, with its gain logged as a sixth coordinate.
- *Measure* the share of me←you energy that arrives via W_o rather than via A's off-diagonal. If it dominates, Ξ is decorative.

**O2. The attribution is path-conditional, and the path itself is driven by him.**
Sel reads σ = u^a + u^b and δu = u^a − u^b, so his input chooses the operator, and the operator determines how much of him gets into me. me←you counts only the linear part. "He changed how open I am to him" is not attributed to him. The designer states this (§1.1 P3, §10.1.10).
- *Repair.* Add a second-order attribution of the operator path: the integrated-gradient or Shapley share of Ξ's change due to u^b, computed once per chunk (the feedback is per chunk anyway). Report it as a separate tag, "you changed our coupling". Keep intake on the exact linear tag only, so the satiation derivations are untouched.

**O3. A deprived agent can make itself more movable, so the same partner yields more intake.**
- The bond gate lengthens persistence on S_sat-overlapping modes when ‖∇D_b‖ > 0, so the same partner input produces more me←you energy, hence more intake.
- The pull (6) enters layer 1 as an own input. By superposition it cannot enter the me←you tag directly. It can, however, change Ξ through Sel, because Sel reads the own stream. Through Ξ it raises the partner tag's energy.

So under deficit the agent learns to "open up". That is arguably right (seeking contact is becoming receptive), and the rate identity still caps the relieving intake at λ_b. It does mean intake is not a pure measure of what he does. It is a measure of what he does *to a body that has chosen how open to be*.
- *Repair, if wanted.* Compute intake under the population-default operator for layer 1 (Ξ_pop), rather than the live one, so "how much warmth he gave" and "how open I was" separate. Use the live-operator projection only for the satiety display. This also makes ablation "Intake from you-component" cleaner.

**O4. Is a 2×2 per-mode coupling rich enough?**
"Your mode k couples only to my mode k" is the composition-operator assumption. Cross-mode transfer ("your brow flash moves my warmth mode") exists only through:
- W_o;
- higher layers' MLPs;
- the low-rank fast weights F^{ab}.

Within a layer, the operator cannot express that his tempo couples to my face.
- *Repair.* Allow a learned, slowly varying permutation-plus-mixing between your mode index and mine per layer: a block-sparse cross-mode operator on top of the 2×2 blocks, with its own stability clip. Alternatively, the U(P) generalisation the designer mentions, applied to small mode groups (4×4 blocks over two modes of each person), lets cross-mode coupling be part of Ξ.

**O5. Does Seamless supervise the coupling coordinates enough for them to mean anything?**
- The loss is pure prediction, and D129 found cross-person face coupling weak.
- The risk is that most modes settle to λ ≈ 0, near-free and uncoupled, with coupling living in a few modes, so Ξ is 4,096 points of which a handful move.
- *Repair.* Add an auxiliary cross-prediction loss in which the you-stream's future is predicted *only* through the off-diagonal of A (a "coupling-only" readout). This forces information into the coupling coordinates, and checks they carry it.
- *Diagnostic,* before any affect test: the entropy of λ and φ across modes on held-out dyads, against a partner-shuffled control. This test is cheap and decides whether the central object is alive.

**O6. Bounded escalation is built in, so "runaway" (panic, rage spirals, euphoric contagion) cannot occur.**
The designer states this as a limit (§10.1.4). It is real: some human affect is self-amplifying, and A7 can show it only as slowly decaying, non-normal transient growth through η.
- *Repair.* Permit ρ_k = 1 (marginal stability) on a few slow modes, with a hard amplitude saturation (a tanh on |h|) instead of the contraction. Escalation then becomes a bounded *transient regime* rather than impossible. The global bound is kept, because the saturation bounds it.

**O7. Emotions about absent things, and the partner's mind.**
A7 has no goal, event or belief structure below Claude. Pride, guilt, embarrassment and "what he thinks of me" exist only as words moving modes.
- *Repair (partial, keeps the core).* Let the episodic store's retrieved moment re-enter as an input on a "remembered you" source tag. A remembered exchange then drives the modes as a ghost partner, and attribution keeps it separate from the present him (presence gate: no intake). That gives emotions about absent things in the same currency as present coupling. It does not give theory of mind. That remains a limit.

**Fatal?** None. Every objection keeps the operator-as-state core.

### 3. Novelty

**Borrowed parts:**
- complex diagonal and selective SSMs (LRU, S4D, Mamba-type selectivity);
- unitary and orthogonal recurrences;
- Schur forms of 2×2 blocks;
- Oja's rule;
- the HKB and Kuramoto coordination vocabulary;
- Koopman and EDMD language;
- two-tower, shared-weight dialogue models (dGSLM's dual towers with cross-attention, from field knowledge) and dual-stream models of the Moshi kind;
- Butler's rties-style fitted coupled oscillators;
- AKOrN's oscillators on the sphere (AKOrN uses unit vectors on S^{N−1} with Kuramoto flow; A7 puts the *coupling pattern*, not the unit, on CP¹);
- Benna–Fusi;
- gated DeltaNet fast weights.

**New:**
- **A selective SSM whose per-mode transition is a 2×2 joint operator between two people, parametrised so that its coordinates are coordination quantities, and which is itself a state with its own Hebbian dynamics.** I know of no sequence layer that does this.
- **Exact exchange equivariance by a parity construction on SU(2)** (S Q(q) = Q(Sq) diag(1, −1)), so one network is both roles.
- **Exact source-tag superposition used as the perception of the other.** Linear-SSM superposition is textbook; using it as "what you put into me", with intake read off that tag, is new.

**At the level of attention:** this is a strong *layer* (a dyadic selective SSM), below attention in generality, because it presumes two exchangeable streams. It is general within that domain: any two-party signal (dialogue, duets, sparring, joint action). It is a real new mechanism, not a renaming.

### 4. Cost (note)

- About 60 M parameters, < 1 GB, an estimated 4–8 ms per tick at 15 Hz. Plausible on the M1.
- The SU(2) exponential and the 2×2 Schur clip are closed-form.
- Training: about $65–100 per run, plus a large, uncertain one-time video pass ($400–900).
- The chunk-sequential Oja feedback (169 steps per 3 minutes) is a small sequential cost.
- Per-tick feedback (open item 6) would multiply training by about 10, which is still affordable.
- No cost problem.

---

## A3: the Deep Self-Model (active inference, weight-tied self/other)

### 1. Strongest form

One generative model of *being a body in a conversation*. It has:
- five temporal levels, from 33 ms to the person and the relationship;
- self, other and dyad stacks that share every weight;
- perception, action, attention and fast learning all as descent on one variational free energy.

The design's most powerful idea is the **cross-perspective free energy**. Seamless records both people. A's posterior about B can therefore be trained toward B's *own* self-posterior, computed by the same network from B's seat. This makes "reading through one's own body" a **trainable, label-free, gauge-fixed objective at scale**. "His smile-region" is forced to be the region the agent's own self occupies when it smiles.

**What this makes possible that nothing else among my four does:**
- **A trained answer to "where would I have to be, inside, to look like that?"**, with a measured residual: the part of B's self-posterior that A's view cannot reach is a per-level estimate of *privacy*.
- **Need-conditioned attention as inference itself.** Prediction-error tokens are attended with queries that include −∇U, so deficits raise the precision of cues predicting relief. This is the brief's "hunger makes food cues salient", placed literally in the attention weights. It is the cleanest motivational-salience mechanism of the four.
- **Context-split readings of identical signals.** A smile after his own joke and a smile after my disclosure land in different L3–L4 posteriors, feed the bond differently, and are recalled differently.
- **A principled allostatic field.** U_k(z) is the expected future deficit through the *innate* integrator with a *learned* non-negative intake predictor. It is high-dimensional and context-specific, and exactly zero in deep satiety, whatever is learned (C1). The proof of C1 is the cleanest of the four, because the zero comes from the innate integrator, not from a network.
- **Claude's own words as observations of the agent's own body.** This is Barrett's conceptual act made into a mechanism: Claude regulates the state without reading it.

**Gap I fill.** The designer leaves the "teacher" posterior as B's filtering posterior. Its strongest version is B's **smoothing** posterior (§O1 repair below). That turns the cross-perspective term from a consistency check into a way of learning intentions.

### 2. Objections with repairs

**O1. As specified, the cross-perspective KL may be nearly trivial.**
From B's seat, B's "self" observations are:
- B's face as seen by the reader;
- B's prosody;
- B's VAD and words;
- the innate body b.

b is *computed from those same features* (breath from VAD and inhalation, load from VAD, effort from face motion, startle from audio). From A's seat, B's "other" observations are the same face, the same prosody (Seamless has a separate channel per participant), the same words and the same VAD. Only a_{t−1} (efference) and g_ext's viewpoint and noise differ. With weight tying, the teacher and student therefore see almost the same evidence. The KL will be small without teaching much, and the "privacy" residual will mostly measure reader noise. The core claim, that first person teaches third person, needs the first person to know something the third person does not.
- *Repair A (keeps the idea, and strengthens it).* Make the teacher **B's smoothing posterior**, q_B^self(z_t | o^B_{≤t+Δ}), with Δ of 2–10 s at L2–L4, which sees what B went on to do and say. Make the student A's *filtering* posterior about B. The KL then trains A to infer, from B's present, what B's own model knows only in hindsight: **intentions and where B is heading**. This is the precise sense in which B's first person contains what A lacks. It is still label-free, and still the same network.
- *Repair B.* Give the self stack genuinely privileged channels in Seamless, and keep them out of the other stack. Examples: B's own close-mic breath and inhalation detail, voice-source measures (jitter, shimmer, HNR, breathiness) from B's own clean track, and B's own head-mounted motion where it exists. The other stack must reconstruct them from far-field cues.
- *Measure:* the KL with repair A against a matched filter-only teacher. If the smoothing gap is large, the term is doing real work.

**O2. The interoceptive grounding is thin: emotion is grounded in breath, vocal load, startle, effort, rest and the bond.**
The "affective subspace" is the row space of ∂ĝ_intero/∂z. If most of the variation in Seamless affect (amusement, interest, unease, warmth) does not change predicted breath, load, startle or effort, that subspace will be low-dimensional. "Emotion" would then reduce to "fatigue, alarm and loneliness", and the rich latent would be affectively mute. The designer's own list (§10.1.1–2) says as much.
- *Repair A.* Widen b with further *physical* variables that can be measured in Seamless from each person's own clean audio and face, and that are known autonomic or arousal correlates:
  - F0 jitter and shimmer;
  - HNR and breathiness;
  - speech-rate tension;
  - laughter-respiration (the laugh-breath cycle);
  - blink rate;
  - micro-motion energy.

  These are still physical facts, not emotion names, and they give g_intero something affect-relevant to predict.
- *Repair B.* Count **precision itself** as part of the body. Hesp's γ dynamics and the sensory-precision field are already latents. Include them in the "affective content" A_t, so that confidence and uncertainty about one's own action contribute to affect even when breath and effort do not move.
- *Diagnostic:* the rank and spectrum of the accumulated Jacobian on held-out sessions. If it is under about 5, the affect claim fails as specified.

**O3. Self-other weight tying is borrowed, and the inversion is a standard amortised posterior.**
- Modelling others with one's own network and inferring their hidden state by optimisation is Raileanu et al. 2018's "Self-Other Modeling" (field knowledge), and Yoshida and Man.
- "Precision as attention" is Feldman and Friston 2010.
- D1 (the gated delta rule as one free-energy gradient step) is the standard derivation of DeltaNet and TTT as online regression.

This is a novelty objection, not a design flaw (see §3). *Repair:* none needed for function. In the novelty claim, lean on repair A of O1, the hindsight teacher, which I have not seen in that prior work.

**O4. Gaussian posteriors with 64 discrete L4 modes limit what ambiguity can be held.**
"He is joking *or* hurt" can only be a mode split at L4, every 5 s. Below that, ambiguity is a widened Gaussian.
- *Repair.* Make L3 a small mixture (4 components) or keep 4 particles of the other-stack posterior at L3, each refined by the same 𝓕 step. This is cheap at 2 Hz.

**O5. The policy space is small, and choice is by short rollouts.**
Five timing continuations and 3 drafts, with G evaluated over 2–10 s. Allostasis beyond that lives only in the amortised Î fields. "It cannot plan a reunion" (stated).
- *Repair.* Accept this, since planning reunions belongs to Claude. Alternatively, add an L4/L5 "option" level whose policies are episode-scale (stay, wind down, re-engage) with G evaluated through Î at 10-minute horizons. That costs almost nothing.

**O6. Live inference uses gradient refinement (K = 2) at 30 Hz.**
That means backward passes through the emission and transition at frame rate.
- *Repair.* Already partly given: amortised encoders plus nightly wake–sleep distillation. If the latency budget is tight, set K = 0 at L1 and K = 1 at L2–L3, and rely on distillation.

**O7. Anthropomorphic self-model, avatar body.**
The self-model is a human body. A3 is the only one of my four that reads him through the *human* body model rather than the avatar's narrow one: "its reading is not limited by what it can show". The cost is a gap between the body it simulates others with and the body it has (stated, §10.1.4). I count this as a *strength* for reading, and a stated weakness for "its own" body. It is not repairable without the face work. No repair needed beyond D173.

**Fatal?** None. O1 is the most serious, and repair A keeps, and sharpens, the core.

### 3. Novelty

**Borrowed:**
- deep hierarchical active inference (Fountas; Millidge);
- RSSM and DreamerV3 machinery (KL balancing, free bits, overshooting);
- rSLDS switching;
- gated DeltaNet fast weights and their derivation;
- Kilner–Friston–Frith mirror inversion;
- Raileanu et al.'s self-other modelling;
- Hesp's precision-valence;
- Benna–Fusi;
- GEM;
- Hopfield retrieval.

**New:**
- **the cross-perspective KL across two-sided recordings**, which becomes considerably more novel with the hindsight-teacher repair;
- **need fields lifted from innate boxes through a learned intake predictor**, with an exact zero set;
- **the need gradient as part of the inference query** (motivational salience as precision attention);
- **Claude's own words as own-body observations.**

**At the level of attention:** A3 is the most *coherent* design of the four, and the one most likely to train as specified. It is mostly a skilful synthesis. Its one attention-level candidate is the cross-perspective term, which is an objective rather than an operation.

### 4. Cost (note)

- About 95 M parameters, < 1 GB live.
- The worst coinciding frame is an estimated 20 ms against 33 ms. Plausible, with the K-step refinement as the main risk (O6).
- Training: about $55–125 per run, $400–700 for the programme.
- No cost problem.

---

## P7: Cadence, and the state as an ensemble of voices

### 1. Strongest form

**The operation.** Each token carries a few partials (log-position or log-rate, phase, amplitude). Each token is rendered to a harmonic spectrum. Scores are the cosine of spectra (consonance) minus a Plomp–Levelt roughness, plus a *tonic salience* term that grows with the tension of a strained reference. Content is mixed by these scores. Then the tokens' own partials take a gradient step down the same energy, towards resolution (voice leading) and n:m phase-locking (entrainment).

**What the operation gives, by construction:**
- **A multi-well relational landscape with an innate depth order and learned placement.** Wells sit at small-integer ratios, ordered unison > octave > fifth > …, from the harmonic template alone.
- **One inner product for harmony and meter.** In metric heads, a ratio is a polyrhythm, and the phase factor is n:m Kuramoto coupling.
- **Tempo- and phase-adaptive continuation through silence.** A metric partial keeps beating at its *state* rate, pulled to his tempo, so "his next stress is 400 ms out" is represented after he stops.
- **Reference-relative tension with a vanishing gradient at the reference.** This is exactly the geometry a satiable need requires, and here it is a property of the operation.

**What this makes possible that nothing else among my four does:**
- **An affect theory with a new, label-free vocabulary of dynamical types, generated by the operation:**
  - *cadence*: tension, then resolution;
  - *suspension*: resolution known and delayed;
  - *deceptive cadence*: an expected resolution replaced by another landing, with a surprise spike;
  - *modulation*: the governing home changes;
  - *drone*: tension with nothing in reach;
  - *syncopation*: expectancy violated on a strong beat;
  - *entrainment, and its loss.*

  This is Meyer and Huron's expectation–tension–resolution account of musical emotion, made into a running mechanism. It gives first-class representations of **anticipation, relief, frustrated expectation, suspense and longing**: trajectory types that A3, A7 and P8 can only find post hoc as generic regions.
- **Turn-taking read as cadence, relative to his own key.** His fall to the floor of *his* range closes a phrase; a stop on another degree leaves it open (antecedent and consequent). Transposition-relativity makes the per-person baseline a property of the reading, not a preprocessing step.
- **Needs as tonics, with a tuning-fork law.** A need's register drifts out of tune by itself and can be pulled back only while its reference source sounds. That gives *channel-specific satiation*: his warm voice tunes the voice-carrying heads of the bond register while his flat face leaves the face heads detuned. That parallels Liu…Dulac's modality-specific satiety. Satiation is "being in tune".
- **Homes learned by dwelling.** Free tonics drift toward where the ensemble repeatedly comes to rest. That is Krumhansl's tonal hierarchy acquired by exposure: a relationship acquires a "key", and returning to it is going home.
- **A long-term stability argument from the lattice itself.** A placement locked at a ratio position is held by its basin. Forgetting is a stepwise, inspectable modulation, not erosion. No other candidate offers an innate coordinate system that learning cannot rotate.

**Gap I fill.** The design is silent on what the partials of *non-acoustic* content (face blendshapes, words) should mean. Its strongest version is the following.
- Harmonic templates are used only where the coordinate *is* physically a log-frequency or log-rate: F0, syllable rate, phrase rate, turn rate, breathing rate, nod and blink rates.
- Face and word heads use K_h = 1, which gives a plain RBF kernel on a learned axis but keeps the tension, tonic and resolution-flow machinery.

The design then claims harmonic structure exactly where human prosody and timing have it (F0 intervals at phrase ends, rhythmic ratios between partners' syllable and turn rates). Elsewhere it uses Cadence as reference-relative kernel attention with tonics, which is still distinctive because of the tonics and the flow.

### 2. Objections with repairs

**O1. Imposed quantisation on content that has no ratio structure.**
- u = P^u x projects 512-d content onto a log axis, and the template then rewards small-integer ratios between, say, two blendshape projections. Nothing in face or word data has that structure.
- Either the learned ρ_h → ∞ and σ_h grows (the head degrades to RBF attention, as the designer says), or the head keeps the harmonic wells and biases the read.
- *Repair.* The one in "gap I fill": harmonic templates restricted to physically rate- or pitch-valued heads, and K_h = 1 elsewhere. This turns the first post-training check (open item 1) into a design decision.
- *Diagnostic:* the learned σ_h and ρ_h per head, and the transposition and entrainment tests the designer lists (§9).

**O2. The need register is a deficit vector in costume.**
- Bond voices are pinned in the fusion term, and drift with an *innate* sharp/flat sign per partial.
- They are tuned back by the tonic gradient only when intake sounds.
- So the register's 16 × 8 × 3 positions are a deterministic function of (time since intake per head, intake per head). The "direction" of detuning is innate and carries no information about *what* is missing.
- In effect it is 8 per-head deficits with redundancy. That is still structure (channel-specific), but less than "the configuration of the register's partials" suggests.
- *Repair A.* Let the drift **direction** be learned and remembered. On relief, record the configuration of his fused chord that did the tuning. Drift then moves the register *away from* that configuration, so that it becomes detuned in the shape of what last satisfied it. "Missing his laugh" and "missing his quiet attention" then detune the register differently, and the colouring of the ensemble differs.
- *Repair B.* Give the bond register a per-person tonic offset (bounded, like the allostatic offsets), so that the same deficit has a person-specific shape (P8's facets per person, in P7's currency).

**O3. Normalised spectra discard amplitude, so intensity can be read as pitch, or lost.**
- â = a/‖a‖ removes overall amplitude. Intensity then enters only through u = P^u x. A neutral or near-zero expressive input has a well-defined, *arbitrary* position, which could sit near τ_b.
- (C4 i) argues this protects against over-bright smiles. The same normalisation can make a faint display of the right shape give full intake.
- *Repair.* Multiply intake by an amplitude-above-baseline factor: I_{b,h} = π_t · min(1, ‖a^{his}_h‖/a₀) · [C_h(·, τ_b) − θ_dz]₊. Intake is then zero for no expression, saturates at a moderate one, and still does not grow with exaggeration. C1–C4 are unchanged, because the factor is bounded and does not enter any gradient toward him.

**O4. The coupled flow with time-varying inputs has no stability claim, and long unrolls of n:m oscillators can be chaotic.**
- *Repair A.* Bound the step by η ≤ 1/L(E), where L is the Lipschitz constant of ∇E, computable from σ_min, K_h and the clip.
- *Repair B.* Add a small damping on the rate coordinates (u̇ includes −ε(u − ū_band)), so a voice that loses its partner relaxes to its band centre rather than wandering.
- *Repair C.* Train with the stochastic-depth trick of unrolling S ∈ {1, 2, 3} at random, which regularises against reliance on chaotic transients.
- Monitor the position entropy and the largest Lyapunov exponent on held-out sessions.

**O5. Draft selection by lowest energy may pick bland drafts.**
This is stated (open item 9). Lowest E is the most resolved continuation; good conversation often *raises* tension.
- *Repair.* Select by **expected tension trajectory**, not by lowest E. Choose the draft whose post-draft T best matches the tension the state's own cadence predicts next (if the state is mid-suspension, the draft that holds it; if it predicts a cadence, the draft that resolves). This uses M^ℓ's prediction and is still never a prediction of his reaction.

**O6. Cold or hostile signals cannot worsen the bond need (intake ≥ 0).**
This is a stated expressiveness gap: rejection hurts in humans.
- *Repair.* Dissonance as a *drift accelerator* rather than signed intake. Roughness between his fused chord and τ_b raises the register's drift rate λ_b up to a bound, for as long as it lasts. The rate identity then becomes relieving intake ≤ λ_b,max, which is still a bound. Nothing in this rewards his expressions, so Principle 6 holds.

**O7. "Self-intake through his mirroring."**
The agent's satiety display, reflected in his face, resonates with τ_b. There is no echo-cancelling or reflection tag here, unlike A7 and P8. The designer leaves it to live measurement.
- *Repair.* Import P8's social echo canceller, or A7's reflection tag. Predict his partials from the agent's own last second of display via the expectation memory M¹, restricted to same-head and same-ratio prediction within 1 s. Subtract that prediction from his fused chord before the consonance with τ_b. This fits the operation: a predicted reflection is a known partial, and it can be cancelled in the spectrum.

**O8. Seamless barely varies the bond need; the colouring strengths are weakly identified.**
This is common to all four designs, but P7 states it most clearly (open item 7). *Repair:* the same as the others. Set them at initialisation, and refine them by lived prediction losses. Alternatively, define the colouring as tonic-salience only (which has no free strength beyond β_s, learned on the tonic-salience term for free tonics), so that one learned constant serves both.

**Fatal?** None. O1 is the deepest, and its repair keeps the operation where it has physical meaning and the tonic and tension machinery everywhere.

### 3. Novelty

The test the operator set: is the operation useful on its own, or an existing one renamed?

**Pieces with prior forms:**
- **The score** C = Re⟨S̄_i, S̄_j⟩ of rendered harmonic spectra is Milne et al.'s spectral pitch-class similarity, made into an attention kernel. As a kernel on positions, it is a stationary, multi-modal kernel on a 1-D learned coordinate. With K_h = 1 it is RBF or kernel attention with a learned axis (field knowledge: kernel attention, RBF attention). Its explicit feature map also makes it a random-feature/Fourier-feature style linearisable kernel (the designer notes this).
- **The phase factor** cos(kθ − k′θ′) and the flow −∂E/∂θ are n:m Kuramoto coupling, as in Large's gradient-frequency oscillator networks, and in neural-network form in AKOrN (miyato-2025-akorn.md). AKOrN uses unit vectors with learned J and 1:1 coupling. Cadence's ratios and strengths come from the template, not from J. Complex-valued and rotating-feature networks (lowe-2022-2023-…) also bind by phase.
- **The position flow** down an energy shared by mixing is in the family of the Energy Transformer and Hopfield updates, and of AKOrN's energy.
- **Roughness** is Sethares' fit to Plomp–Levelt.
- **Tonics** with gates resemble inducing points or anchors in slot or set models.

**What is not in any of those:**
- a **fixed harmonic template** that gives an *innate depth order* of relational wells over *learned* coordinates;
- **one inner product for pitch intervals and rhythmic ratios**;
- **tension relative to a gated, learned reference** that enters the scores as salience and vanishes, with its gradient, at the reference;
- **reference placement learned by dwelling.**

**Verdict on usefulness alone.**
- It is **useful on its own** where the data have pitch or rate structure: prosody modelling, turn and backchannel timing, music, entrainment and tempo tracking. "Tempo is state, not weight" is a real advantage over LRU/SSM channels with fixed eigen-frequencies.
- Outside those domains it degrades gracefully to RBF attention with tonics.
- So it is **not** an existing operation renamed, though its parts are known. As a general sequence primitive it is narrower than attention.
- The *design built on it* (needs as tonics, affect as cadential trajectory types, homes by dwelling) is the most original affect theory among my four.

### 4. Cost (note)

- About 20 M trainable parameters (plus a 22 M frozen text encoder), about 0.3 GB live, an estimated 3–10 ms per tick at 12.5 Hz. Fine on the M1.
- The O(N² B) spectral scores and the unrolled flow need a fused kernel. Otherwise there is a 2–5× slowdown (stated), and a linear-kernel variant exists.
- Training is about $100 per run.
- One real engineering risk: fp32 phase accumulation over hours (wrap θ every tick, as stated).
- No cost problem.

---

## P8: ALLOCATE, and the self-tuning regulator

### 1. Strongest form

**The operation** is box-constrained, regularised least squares as a layer. Given a demand, items with effects and payloads, limits, and costs, it finds how much of each item to use. It returns:
- the allocation;
- the payload;
- the residual (unmet demand);
- the active pattern (which items are saturated, free or off);
- the **shadow prices** (KKT multipliers of the binding limits).

**Properties it has by construction, off-distribution included:**
- exactly zero output for zero demand;
- homogeneity below the limits;
- superposition of blended demands at full strength;
- explaining away of duplicate items;
- redistribution when an item saturates;
- a continuous, piecewise-affine solution over polyhedral critical regions.

**The state.** Two Allocate programs run per tick:
- **E** explains the agent's own body and the partner as non-negative combinations of the agent's own learned repertoire of 2,048 modes;
- **R** plans the agent's next second of modes: follow the default (Seamless) course, tilted by need gradients, within the body's limits.

**What this makes possible that nothing else among my four does:**
- **"What is blocking me" as a native quantity.** Shadow prices say which limits bind and by how much: a saturated mode, a rate limit, an unmet need facet. Read through appraisal theory, the multipliers are **goal obstruction** and the slack is **coping potential**. The design gets an appraisal-like structure (I am pushing against my limits; I cannot change fast enough; this need is unmet and nothing I can do now meets it) out of the optimiser's own dual variables, with no named variable. "Arousal = ‖μ‖₁" is the first-pass reading. The strongest reading is that the *pattern* of μ over needs, modes and rate limits is a structured appraisal vector, high in overwhelm and urgent need, zero in ease.
- **Emotion regions that are not fitted after the fact.** Critical regions are the operation's own discrete structure. Inside each, the closed-loop law is affine. Time constants, attractors and "action readiness" (Frijda) are therefore *exact*: the region's Jacobian.
- **"What I see in him that I cannot do."** The residual e^o of explaining him with the agent's own body is kept and has meaning. "His states beyond my body" are represented as a separate, named-by-structure part of perception.
- **Satiation as saturation, with structure.** Intake is *allocated* onto 16 learned facets per need (per known person for the bond), with each facet's remaining deficit as its upper limit. A sated facet takes nothing, and surplus is residual and worthless. Leak shares follow each facet's history, so "missing his laugh specifically" emerges as an under-filled facet. This is the most structured need representation of my four.
- **Social echo cancellation.** An NLMS-identified echo path, with a tiny innate dither as persistent excitation, removes same-mode reflection within 1 s from bond intake. A *different-mode* response (a laugh after my joke) passes. This is the cleanest answer among my four to "his reflection of my smile should not feed me, but his response should".
- **Consolidation as reverse water-filling under a nightly rate budget.** Weak new evidence relative to the past is not written at all. Strong evidence is written, shrunk, at most R_night nats per night. Forgetting is explicit and budgeted.
- **Snippets selected by Allocate,** so the three recalled exchanges *jointly* cover the present state instead of being three near-duplicates.

**Gap I fill.** The design's region count is combinatorial (O3). Its strongest form defines an emotion region on the **quotient that ignores lower-bound sparsity**. A region is then the pattern of *upper* limits and rate limits that bind, plus the sign pattern of unmet facets and their shadow prices, plus the top modes. Which of 2,048 modes happen to be zero is not part of the region. This is the "coarse-graining" of §2.4, made principled: it keeps exactly what carries meaning in the operation (saturation, obstruction, unmet need).

### 2. Objections with repairs

**O1. Reading the partner only through what the avatar can show embodies almost none of him today.**
After babbling, his face is explained "only by what my face can show". With a mouth-smile-only avatar, his cheek raise, frown and eye widening go to the residual e^o. The bond's intake σ_sat ⊙ ã^o then leans on voice, gaze and laughter (stated: §3.2, O11). Principle 3 is honoured strictly, at a large cost in reading.
- *Repair.* Keep two signature sets, as A3 implicitly does. Use S_h, the human-body repertoire learned on Seamless, for **reading** ("the body I can imagine having"). Use S_a, the babbled avatar repertoire, for **acting**. Add a learned map S_h → S_a and a per-mode "can I do this?" flag. His expression beyond the avatar's range is then still read in the agent's modes, as "a way of being I know but cannot show". e^o keeps only what neither repertoire explains. When the face widens (D173), modes move from "imagined" to "own" with no other change. This keeps the core (explanation by one's own repertoire), and turns the stated limit into structure.

**O2. Within a region, responses are affine; the nonlinear richness lives in the context latent.**
- The 66 M gated DeltaNet c carries almost all the parameters, and schedules F (and Ω_o).
- The worry is that c is where the state really is, and Allocate is a thin, interpretable shell around an ordinary recurrent net, so regions would be mostly a function of c.
- The designer states the affine limit (§10.1.1).
- *Repair A.* Make the gain schedule enter Allocate's *data* richly but keep c small (for example 256-d, about 8 M parameters), so the mode state (2 × 2,048, sparse) carries the dynamics. Measure how much of next-step prediction is lost against the large-c version.
- *Repair B.* Accept the split, and define regions jointly over (active pattern, cluster of c). Mood is then explicitly "which schedule I am in", and emotion is "which constraints bind under it".
- Either way, report the effective dimensionality of a^s and a^o separately from c's.

**O3. The region count, and its stability across retraining.**
The visited set may be huge and noisy, and the active pattern may chatter at boundaries.
- *Repair A.* The quotient in "gap I fill".
- *Repair B.* A minimum dwell for region read-out (already given).
- *Repair C.* Hysteresis from rate limits (already given).
- Stability across retraining: match regions by their affine laws (J_A) under mode permutation, rather than by mode indices.

**O4. The operation is not new.**
Box-constrained least squares as a differentiable layer is OptNet (Amos and Kolter 2017, cited by the designer), and differentiable convex-optimisation layers more generally. Non-negative regularised least-squares coding with explaining away is sparse coding; its dynamical solver is Rozell's locally competitive algorithm; its unrolled form is ISTA/LISTA (Gregor and LeCun 2010). All of these are field knowledge. Sparsemax is the simplex-projection cousin, and is also piecewise affine. The listed properties (zero for zero demand, superposition, explaining away, redistribution at saturation) are the known properties of this family.
- *Repair (for the claim, not the design).* Claim novelty for what the design *does* with the dual variables and the region structure: shadow prices as appraisal, saturation-as-satiation with deficit limits, social echo cancellation and water-filling consolidation. Do not claim novelty for the operation (see §3).

**O5. A 1-s planning horizon, and a linearised tilt.**
Program R looks 10 ticks ahead with a linearised predicted intake (O12). Goal-directed regulation beyond 1 s lives in Claude.
- *Repair.* A two-rate R: the existing 1-s horizon at 10 Hz, plus a 30-s horizon at 1 Hz over the top-64 modes, with the same Allocate form. Its first step sets a soft price c on the fast program. Cost is small, because the slow program is tiny.

**O6. Training a 2,048-mode dictionary with dynamics through an unrolled solver is finicky** (stated, O2 of the designer). Dead modes, collapse and K sensitivity are all likely.
- *Repair A.* Stage it. First learn S as a top-k or non-negative sparse autoencoder over reader features, which is the well-trodden recipe of recent sparse-autoencoder work. Then learn F with S frozen. Then fine-tune jointly through K = 12 unrolled steps with the leaky projection.
- *Repair B.* Use a learned unrolled solver (LISTA-style per-step matrices), which converges in fewer steps and trains more stably.

**O7. Program E rate-limits perception: |x − x_{t−1}| ≤ r applies to his modes too.**
A sudden partner change then saturates perception, and arrives over several ticks.
- *Repair.* Rate-limit only a^s, which is physical. For a^o, use the dynamics prior's precision Q, which is soft, with a precision schedule that drops on surprise (an innovation gate). This keeps hysteresis for "me" and lets "him" jump.

**O8. Words are read through the repertoire of speaking, which is a weak form of Principle 3** (stated).
- *Repair.* Route words through A3's idea: the *expressive and body state* that would make me say such words, learned from Seamless people's own co-occurrence of words with their faces and voices. That is the word block of S, trained jointly with the face and voice blocks rather than as a separate encoder projection, plus a contrastive loss tying each mode's word signature to its face and voice signature.

**Fatal?** None. O1 is the most consequential for goal fit, and its repair keeps the core.

### 3. Novelty

**The operation is an existing one, well chosen and renamed from the aircraft:** control allocation equals box-QP as a layer, which equals OptNet, non-negative sparse coding, LCA or LISTA, depending on how it is solved. It is useful on its own, but it is already known to be. On the operator's test ("useful on its own, or only an existing one renamed"), Allocate is **the latter, though the renaming brings a real, transferable idea**: read the dual variables and the active pattern as meaningful outputs of a layer, rather than discarding them. In ML, OptNet layers are used for their primal solution. Using **shadow prices and critical regions as first-class outputs** that downstream computation and analysis read is, as far as I know, new as a deep-learning practice.

**The design around it carries several genuinely new mechanisms:**
- emotion as critical region with exact per-region closed-loop analysis;
- shadow prices as structured appraisal (obstruction and coping);
- need facets with deficits as allocation limits, giving satiation as saturation;
- social echo cancellation with dither for causal identification;
- reverse water-filling as a nightly consolidation rule;
- sigma-delta event emission.

Each part is borrowed from engineering. Their use for an affective state is new.

### 4. Cost (note)

- About 75 M parameters, about 0.4 GB, an estimated 5–10 ms per 100-ms tick, with CPU/AMX preferred to MPS for small iterative solves (stated).
- Training: an estimated $27–45 per run, the cheapest here. The sequential dependence on x_{t−1} is the main slowdown.
- The nightly Fisher eigendecomposition on adapter subspaces is small.
- No cost problem.

---

## Single most original candidate: **P7 (Cadence)**

**Why P7.** Among my four it is the only one whose core *operation* is neither a known layer renamed (unlike P8's Allocate = OptNet or sparse coding) nor a structured variant of a known layer family (unlike A7's dyadic selective SSM). Its parts are known, but in separate fields: Milne's spectral similarity, Large's and AKOrN's n:m oscillators, and energy flows. The whole is new:
- an attention whose wells sit at relations with an innate depth order;
- one inner product for harmony and meter;
- tempo carried as state;
- tension relative to gated, learned references that vanish with their gradient at the reference.

The affect theory built on it is also the most original I reviewed. It has trajectory types for anticipation, suspension, frustrated expectation (the deceptive cadence), relief and modulation. Its needs are tonics with a tuning-fork intake law and channel-specific satiation. Its relationships acquire "keys" by dwelling. Its long-term memory is placement on an innate lattice that learning cannot rotate. If it works, it gives the operator a state whose dynamics he could *hear*, with suspense and resolution, which none of the others offers.

**The honest caveat.** P7 is also the riskiest. Its central bet (that Seamless teaches the heads to use the harmonic template rather than degrade to RBF attention) is untested. My O1 repair (harmonic templates only on pitch- and rate-valued heads) should be adopted before round B.

**Runner-up, for the record (not a second pick).** A7 is the strongest of my four on goal fit. It makes the dyad's coupling a state, it gives exact attribution as the reading, and the remembered relationship is an operator. It is a good host for P7's tonic and tension machinery as a cross-breed: needs as tonics over A7's coupling coordinates, or cadential tension of the relative phase φ against a learned "home" pattern.

## Fatal objections

**None** among the four. Every objection above has a repair that keeps the candidate's core idea. The three most serious, and in my view the first things each must fix:

1. **A3 O1:** the cross-perspective KL is near-trivial while teacher and student see almost the same evidence. Repair: a hindsight (smoothing) teacher, or privileged self channels.
2. **P7 O1:** harmonic quantisation is imposed on content without ratio structure. Repair: templates only on pitch- and rate-valued heads.
3. **P8 O1:** reading through the avatar-only body embodies almost none of the partner today. Repair: separate repertoires for reading (human) and acting (avatar).

A7's most serious objection (O5: the coupling coordinates may stay inert under a pure prediction loss) has a cheap diagnostic and an auxiliary-loss repair.

## Scores (information only; not averaged, not used to drop)

| | C1 express/learn | C2 goal fit | C3 novelty | C4 train/run |
|---|---|---|---|---|
| A7 | 8 | 8 | 7 | 8 |
| A3 | 7 (low if O2 unrepaired) | 8 | 5 | 8 |
| P7 | 7 | 7 | 9 | 7 |
| P8 | 7 | 7 | 6 (operation 3; design 7) | 8 |
