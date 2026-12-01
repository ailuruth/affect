# Critic C11: A7, A4, P7, P8 (IS-v2 round A)

Critic C11, 2026-12-01. I designed nothing in this round. I read the four candidates in full, the critic brief (following its **replacement procedure**, the sixth decision), problem-internal-state-v2.md (decisions two to six), brief.md's Principles, the primitive addendum, and a few notes where a claim depended on them (chen-2026-evolvingavatar, the Titans/Atlas/Miras notes, eldar-2016, godara-2026, bollt-2018). I did not open other critics' files.

For each candidate the order is: strongest form, objections with repairs, novelty, then cost. Scores appear only at the end, as information. They are not averaged and not used to drop anything.

**One point cuts across three candidates, so I state it once.** The carried constraint asks that "the pull fades to **exactly** zero at satiation".
- A4 (D = A(1 − F)), P7 (tension T = Σ(1 − C)) and P8 (δ, D′ = δ) all approach zero only asymptotically while a leak keeps running, or else sit one leak-step above zero. Their pull is then tiny but not zero.
- A7 alone puts a **flat basin** (dead zone z ≥ λH) under the potential, so the pull is exactly zero over an open set of states.
- **Repair for the other three:** use the same dead zone, [x − z]₊ in place of x in every need route. The same step works in each design and keeps every core idea. I note it below and do not count it against anyone.

---

## A7: the coupled-mode dyad

### 1. Strongest form

**What it is.** The internal state is the dyad, **as lived by the agent's own body**:
- 8 × 512 modes, each a pair (me_k, you_k) ∈ ℂ²;
- each pair evolves under a 2×2 non-normal operator A = Q(q) E Q(q)^H;
- **the operator is itself state.** Its coordinates are the vocabulary of interpersonal coordination:
  - a Bloch-sphere pattern: who carries the motion, and at what relative phase;
  - lock and detuning (HKB);
  - transfer (non-normal capture).
- The operator moves in two ways: content selects it (Sel), and the dyad's own co-motion entrains it through a Hebbian (Oja) flow on CP¹.

**Three exact facts follow by construction:**
- **(a) Exchange equivariance.** "You" is computed by the network that is "me", with the roles swapped. This is a theorem of the architecture, not a training hope.
- **(b) Path-conditional source superposition.** The agent's own mode energy splits exactly into me←me, me←you, you←me and you←you.
- **(c) Satiation through ∇D only,** with a flat basin. A satiated agent is provably identical to the need-ablated one.

**What it makes possible that nothing else here does:**
- **Relational stance as state, per channel and per timescale, at once.** Within one moment the agent can:
  - mirror a smile on fast expressive modes (φ ≈ 0, strong lock);
  - alternate turns on voice modes (φ ≈ π);
  - follow him at a lag on a slow warmth mode;
  - drift apart on a minutes-scale mode (λ < 0).

  That is a native representation of mixed relational feeling. None of the other three can say "I am with you in the face and against you in the turn" as a state.
- **Locus as a native quantity.** ω = E(me←you)/E(me) separates "being moved" (contagion) from self-generated feeling. That is the self–other split that concern requires and distress lacks, and here it is not inferred.
- **Rapport that forms inside the forward dynamics.** No weight changes are needed: Oja turns the pattern toward what the two bodies actually did. The relationship is then remembered as **a coupling operator** Ξ̄_j: "I know you by how we move together".
- **The most literal reading of Principle 3 in the round.** "What you put into me" *is* the percept, and bond intake is that component projected onto the agent's own relief signature.

**Gaps I fill for its strongest form:**
- **His mood.** A7 has no "his mood" variable. Its slow you-modes are one, read only as they act on me←you. This needs no classifier.
- **Groups.** The designer's U(P) generalisation gives a natural third stream. Treating **Claude's words as a third body** in a U(3) block would let "what the conversation is doing to us" have a coupling pattern too. That partly answers limit 10.1-2 (emotions about absent things).

### 2. Objections with repairs

**O1. The bond gate biases the intake estimator (alliesthesia inside the meter).**
- The deprivation gate slows decay on layer-1 modes that overlap S_sat (§4.4.2). Intake is read from layer-1 me←you projected on S_sat (eq. 5).
- So a deprived agent counts *more* intake per unit of his warmth. The meter reads high when hungry.
- The rate identity still caps relieving intake at the leak, so nothing runs away. But the estimator is no longer need-independent, which P8 explicitly protects ("what I attend to" against "what I count").
- **Repair:** compute (5) on an **ungated shadow pass of layer 1** (frozen weights, population-default gates, partner and reflection tags only). Apply the alliesthesia gate only in the copy that drives behaviour. Layer 1 is frozen and O(N), so the shadow pass costs about one extra layer scan.

**O2. Coupling vocabulary only between same-index modes.**
- The 2×2 operator relates me_k to you_k. Complementarity across channels ("he talks, I nod") is not a pattern of any single operator.
- **Partial repair already in the design:** because B is shared, a mode can learn a mixed direction (talk − nod), and anti-phase on that mode *is* complementarity. Say so, and test it: look for anti-phase locks on mixed talk/backchannel modes.
- **Stronger repair:** pair mode k of me with a learned **involutive intertwiner** P (P² = I, PSP = S-compatible) of you, so a mode can couple to a different mode of the partner. This keeps exchange equivariance (Godara's CSA allows non-identity intertwiners), and F^{ab} already does a low-rank version of it.

**O3. Escalation is impossible by construction (stated limit 10.1-4).**
- Laughter contagion that builds, and arguments that escalate, are real dyadic phenomena. They are exactly what non-normal transfer is for. Clipping σ_max(E) ≤ ρ < 1 removes transient amplification, which is the interesting part of η.
- **Repair:**
  - allow σ_max(E) ≤ g_max > 1 while the spectral radius stays < 1 (bounded non-normal transient growth);
  - get stability under switching from a **chunk-level energy budget**: rescale h if its energy over a 16-tick chunk exceeds a bound, which gives ISS by dwell time;
  - alternatively, let escalation live only in the operator: the lock rises through χc̄ and the transfer through η*.

  The core idea survives either way.

**O4. Solo affect is thin.**
- When he is absent, the you-component runs on prediction, and most of the coordination coordinates lose meaning. Boredom, fatigue and loneliness live mainly in the reserves and the amplitudes.
- **Repair:**
  - treat the imagined you (the predicted stream while he is absent) as a legitimate partner for the *operator*, but not for intake, which is already gated by tags. Loneliness then becomes "an operator locked to a partner who does not answer": a coupling with no me←you energy, which is a distinctive trajectory;
  - add the words stream as a third body (gap fill above).

**O5. Path-conditional attribution misses influence through the operator.**
- His input also changes Ξ through Sel, so "what you put into me" omits "how you changed the way I am moved".
- **Repair:** add a first-order **operator-mediated term**, a forward-mode JVP of h with respect to u^b through Sel over the last chunk. Use it for analysis and for the locus ω, *not* for intake. Keeping intake path-conditional is the conservative choice.

**O6. The Hebbian flow may become vestigial.**
- The Sel generator Ω may dominate (2), so that rapport is selected rather than entrained.
- **Repair:**
  - give β a floor, so the Hebbian gain cannot fall to zero;
  - keep the designer's lesion (no Oja), and require a within-session lock trend in held-out repeat pairs before accepting the trained model.

**O7. Exposure bias (open 10.2-12).**
- The agent's stream is generated live but observed in training.
- **Repair:** raise free-running training beyond 20% with a schedule (scheduled sampling), and add a stationarity check on hour-long self-rollouts against Seamless amplitude statistics.

**Fatal?** None. Every objection above has a repair that keeps the core: a coupling operator as state, the exact source split, and ∇D-only needs.

### 3. Novelty

**Borrowed:**
- diagonal complex SSMs (LRU) and selective SSMs (Mamba);
- 2×2 oscillatory blocks (LinOSS-style SSMs and unitary RNNs have rotation blocks);
- the Koopman/EDMD view and the HKB coordination terms;
- Oja's rule, the gated delta rule and Benna–Fusi;
- two-stream, shared-weight dyadic models (VAP is two-channel; Siamese and agent-permutation equivariance are common).

**New, at the level of a layer:**
- an SSM whose per-mode transition is a **unitary-conjugated non-normal Schur block parametrised in coordination coordinates**;
- the conjugating unitary is **a state with its own Hebbian dynamics** on CP¹, selected by content under exact parity constraints;
- the layer's linearity is used to make **source attribution the act of perception** (me←you), and that attribution **the bond meter**.

I know of no sequence layer in which "how two streams are coupled" is a first-class, entrained state with a fixed physical vocabulary. The whole is new. The parts are well chosen and well cited.

### 4. Cost (note)

- About 60 M parameters, under 1 GB, and 4–8 ms per tick (estimated) on the M1.
- Training is about $65–100 per run. One-time feature extraction is the large item ($400–900).
- The shadow pass in O1 adds well under 1 ms.
- Nothing here threatens M1 inference.

---

## A4: the Living Learner

### 1. Strongest form

**What it is.** The state *is* a learner: four levels of deep fast-weight memories (Titans/Atlas family) at the scales of a moment, a conversation, a relationship and a self. Each always regresses **the agent's own embodied future, in its own body coordinates**. The rest of the state is:
- the optimiser state of that learning (momentum, gates, error);
- two-population satiety fields over situations and people.

**Consequences:**
- **Surprise is a bodily direction.** "What I just learned" is a vector in face, voice, timing, body and intake space.
- **Mood is the optimiser's matrix momentum.** Its singular pairs a_r b_rᵀ couple a bodily direction with a kind of situation, which gives **mood with aboutness**: "lately, with him, on this topic, my body has fared worse than predicted along a₁". The momentum keeps writing that pattern after the surprise has stopped, which yields mood-congruent prediction and recall, and inertia as 1/(1 − β), meta-learned and input-dependent.
- **Needs set what is learned hardest.** They act as the inner loss's precision, as the bias on what is recalled (the query), as the replay tags (what is kept), and as readout FiLM. All of these are linear in the deficit.
- **The bond need generalises by similarity.** A close friend partly satisfies the need for an absent other because their need keys overlap. After a brief reunion the deficit returns (the Liu–Dulac after-effect).
- **The rule itself is meta-learned.** The continual-learning protocol is the meta-objective: prequential forward transfer plus within-life backward transfer. Beyond the meta-training horizon, an analysable consolidation takes over: Benna–Fusi, GEM projection and state-tagged replay.

**What it makes possible that nothing else here does:**
- content-specific mood, i.e. mood that is about a person or a topic and leaves other situations untouched, as a structural consequence rather than a learned association;
- learning by living that is not an attachment but the very thing the state does at every tick;
- the most developed account of weeks-to-months stability in the round (S1–S8).

**Gap I fill for its strongest form.** A4 has no motor pull derived from its core (see O3). The memory already predicts need intakes as values, so the pull can be read off the learner itself.

### 2. Objections with repairs

**O1. The Muon step at level 2 flattens the mood spectrum.**
- Newton–Schulz orthogonalisation sends every singular value of S² to about 1 in the step −ηN(S). A weak, incidental momentum direction is then written into W² as strongly as the dominant one.
- The design keeps S's spectrum in the state, but its *effect* on prediction loses proportion. That undercuts "mood biases prediction in exactly the situations it is about, in proportion".
- **Repair:** use row normalisation, as at level 1, or **partial orthogonalisation** (one or two NS iterations, or spectral clipping at a ceiling) at level 2. This keeps the relative singular magnitudes below the ceiling.

**O2. "Aboutness" lives in hidden-feature space, not key space.**
- For the MLP memory, ∇_{W₁} = Σ ẽ uᵀ, where u = σ(W₂k) ⊙ W₃k are hidden features, not keys. The SVD of S¹ pairs a bodily direction with a *hidden-feature* direction. Momentum in W₂ and W₃ carries the rest.
- **Repair (either):**
  - carry the mood on the **linear P k path** of each memory, whose momentum is exactly Σ ẽ kᵀ (key × value), and treat the MLP part as capacity;
  - or map hidden directions back to keys through the slow Jacobian at the probe keys K_probe, and report b_r there.

  Either way the "mood with content" claim keeps its exact form.

**O3. The needs barely act on behaviour, and the routes they do take are unidentified.**
- Behaviour comes from readouts trained by imitation, plus FiLM terms D_iΔr_i, plus draft choice (route 5, weight ω set by the operator).
- Δr_i, G and U are fitted on Seamless, where deficits are only computed from recorded partners. The design concedes A1 may fail.
- So the homeostat has no loop of its own that regulates. Principle 10's "homeostasis follows from the core" is thin.
- **Repair from the core itself:**
  - the values already include the need intakes ι, so the memory predicts them from keys that carry the agent's own efference;
  - define the pull as Σ_i D_i · ∂M_W(k)_ι / ∂(efference), applied as a small own-input bias every few ticks, as in A7's eq. 6. It is linear in D, zero at satiation (with a dead zone), bounded by the current deficit, and made of the learner's own predictions;
  - let living refine the FiLM terms by the learner's own prediction losses, not Seamless.

**O4. What the body cannot show is discarded.**
- His face is inverted onto the row space of J, and "directions the agent's body cannot show are not read". Today that row space is nearly one-dimensional (a mouth smile).
- Principle 3 is honoured, but the agent is close to blind to his face until the face work (D173) widens the range.
- **Repair:** keep the orthogonal complement as a **residual channel in the keys only** (as P8 keeps e^o): "what I see in him that I cannot do". It conditions prediction but is never a value or an intake. Principle 3 holds for everything embodied, and the agent is not blind.

**O5. The other pass is under-specified.**
- Running the stack with roles swapped needs its own level-0 activations (Gated DeltaNet states and the KV cache). Otherwise his pass contaminates the agent's recurrent state.
- **Gap fill:** keep a parallel level-0 state for the other pass. It is read-only, and its 40 MFLOP per tick is already budgeted.

**O6. Articulation may dominate the inner loss (the designer's 10.1-12).**
- The face head is trained on the residual after innate lip-sync, but the inner loss is not.
- **Repair:** remove the viseme-predictable component (regressed on Kokoro or transcript phoneme timing) from the face values *before* the inner loss. Otherwise the momentum, and therefore the mood, may be mostly mouth shape.

**O7. Meta-learning through deep inner updates is fragile.**
- Unrolls of thousands of ticks are involved; learned-optimiser instability and short-horizon bias are well known.
- **Repair:**
  - the phased plan (A: hand-set gates, then B: meta-learn) is right;
  - add gradient clipping on meta-gradients and evolution-strategies fallbacks for the night gates;
  - keep the designer's horizon split (learned rule within about 12 sessions, fixed rule beyond).

**Fatal?** None.

### 3. Novelty

**Borrowed (most of the operation):**
- TTT, Titans, Atlas, Miras, LaCT and Nested Learning;
- Eldar's mood as momentum;
- OML and ANML (a meta-objective of continual learning);
- Benna–Fusi, GEM, CBP, and learning progress as curiosity (Schmidhuber, Oudeyer);
- EvolvingAvatar (TTT on Seamless dyadic heads), which is the closest prior.

**New:**
- making **the value space of the state's own learning the agent's body plus its need intakes**, which turns optimiser momentum into a matrix-valued, content-bearing mood;
- needs as **typed, satiable precision** of the inner loss, with per-person two-population fields keyed by similarity;
- a **read-only self-model pass** as the reading of the partner.

At the level of attention this is not a new operation: it is a new *reading* and a new *binding* of existing operations, done well. The whole is still new as an affective core. Of the four, it is the least original and the most derived from the goal "learning by living".

### 4. Cost (note)

- About 45 M slow parameters; 0.5–0.7 GB resident by day and 1.5–2 GB at night; 3–8 ms per tick (estimated).
- Training is about $55–100 per run, but meta-training throughput at 5–10% MFU is the uncertain number. It could be 2–3× higher, which is still cheap under decision three.
- Fine on the M1.

---

## P7: Cadence (language and music)

### 1. Strongest form

**The operation.** Tokens carry a few **partials** on a log axis, with phases in metric heads.
- **The score is the consonance of the harmonic spectra rendered from those partials:** an inner product of Gaussian-smoothed harmonic combs, with a phase factor cos(kθ − k′θ′).
- **Mixing** is by softmax of that score, plus a tonic-salience term that grows with a tonic's tension.
- **The same energy** (consonance − roughness + tonic tension) is then descended by the partials themselves. Positions move toward consonant intervals (voice leading, tempo entrainment) and phases toward n:m locks (Kuramoto).
- **Tonics are reference chords.** Tension is 1 − C to the tonic, with zero gradient at the tonic.

**What this gives:**
- **Harmony and meter as one inner product.**
- **Transposition equivariance in a learned content coordinate.** His fall to *his* floor reads as a close wherever his floor is.
- **A multi-well landscape whose wells sit at small-integer ratios, ordered by an innate template.** This is quantised relational structure from continuous variables.
- **Oscillators whose rate is state.** They keep beating through silence and pull to his tempo.

**The state built on it** is an ensemble of 384 voices on three staves (pulse, phrase, movement). Needs are **registers with tonics**:
- they drift out of tune by themselves;
- they can be retuned **only while a reference sounds** (the tuning fork);
- bond intake is the consonance of *his* fused chord with the bond tonic, and the bond tonic is the render of the agent's own satiety display.

**What it makes possible that nothing else here does:**
- **Affect as tension and resolution of expectation** (Meyer/Huron), made into dynamical types the operation produces:
  - suspension: the resolution is known and delayed;
  - deceptive cadence: the expected resolution comes, then lands elsewhere;
  - modulation: the home key changes;
  - drone: tension that nothing within reach resolves;
  - syncopation.

  No other candidate distinguishes *anticipated-and-delayed* from *surprised* from *unresolvable* tension as structurally different states.
- **The bond satisfied by attunement, not amount.** Spectra are normalised and the tonic sits at the agent's own moderate relief display, so an over-bright, exaggerated smile is *out of tune* and yields less intake. Of the four, only P7 has a structural anti-maximisation property in the **meter itself**, not only in the bookkeeping.
- **Channel-specific satiation.** Per head, his warm voice can satisfy while his neutral face leaves the face heads detuned (the parallel to Liu–Dulac's finding that touch satiates and sound does not).
- **Timing in his units.** "Two beats of his pulse" is a representable quantity.
- **A stability argument no other design has.** Learned placements sit on a fixed ratio lattice, so forgetting is stepwise and inspectable (a modulation) rather than erosion.

### 2. Objections with repairs

**O1. Imposed harmonicity on non-tonal channels.**
- Face blendshapes and word embeddings are not pitches. "A fifth between two smiles" has no meaning.
- If the template is forced there, the read is biased. If it is learned away (ρ → ∞, σ wide), Cadence degrades to RBF attention. ρ_h ≥ 0.5 is only a *lower* bound, so the collapse is allowed.
- **Repair, keeping the core:**
  - **restrict the harmonic template to prosody (tonal) and rhythm (metric) heads;**
  - for face and words, use a **learned comb**: a small learned set of offsets {log r_k} with weights, a "learned temperament", in place of log k. The multi-well relational structure stays, and the data decide which relations are consonant;
  - cap ρ_h ≤ ρ_max (about 2) in tonal and metric heads so the comb cannot vanish.

**O2. Satiation is asymptotic, and the sated register still exerts force.**
- (a) Tension's gradient vanishes at the tonic, so retuning slows quadratically as it approaches. Under continuous drift, the register equilibrates at a small residual detuning of about λ/(μI) and never reaches T = 0 while he is present.
- (b) (C1-iv) defines the pull *relative to* the sated colouring. The in-tune register is still a pinned source in E and still pulls free voices toward the bond tonic: a permanent warm-posture bias.
- **Repair:**
  - a flat basin, ς(T) = β_s[T − z]₊, with the same dead zone on the register's fusion weight;
  - scale the register's source strength in E by [T − z]₊ as well. Pinned need voices then exert *no* force at satiation, not merely the sated force.

  This is the A7 construction transplanted, and it costs nothing.

**O3. No reflection guard on bond intake.**
- His mirroring of the agent's satiety display resonates with τ_b and feeds the bond (stated in 4.4).
- A7 nets out a model-predicted reflection; P8 cancels an identified echo path. P7 has neither.
- **Repair (either):**
  - **innovation-based intake:** compute his fused chord from the part of his partials *not predicted* by the expectation memory M^ℓ from the agent's own last second of display. M^ℓ already exists and predicts the next chord;
  - or graft P8's NLMS echo canceller onto his partial positions before consonance.

**O4. A coordinate-frame gap in the bond meter.**
- His partials are transposed into his key, (u − loc_j)/spread_j. The frame in which τ_b, the agent's own display, is rendered is not stated. Consonance between the two is meaningful only in a common frame.
- **Gap fill:** render τ_b in the agent's own key (its fixed vocal tonic and its own display range), and compare in the key-normalised frame on both sides. This is what "sounds like my relief, relative to each of our own baselines" means.

**O5. Phase sampling for syllable-rate heads.**
- Stave-1 metric partials run at 0.5–6 Hz, and the tick is 80 ms (Nyquist 6.25 Hz).
- The input phase θ is projected from per-tick content. At 5 Hz that is 2.5 samples per cycle, which is marginal for syllable phase.
- The difference terms in the flow are slow when locked, as the designer argues. The *input* phase estimate is the weak point.
- **Repair:**
  - compute his syllable-rate phase from the 100-Hz energy envelope (band-pass and Hilbert) as an explicit input feature;
  - or run stave 1 at 25 Hz, which is cheap at this size.

**O6. Need colouring is weakly identified (shared with A4).**
- Seamless barely varies the bond need.
- **Repair:**
  - make the colouring strengths a living-learned quantity, refined by the agent's own prediction losses (as the design half-says);
  - add a deficit-scaled draft-fit term (below) so that needs have at least one behavioural route that is defined, not learned.

**O7. The lowest-E draft is the bland one (the designer's open 9).**
- **Repair:** choose the draft whose ΔE best aligns with the current **tendency** (the resolution direction), under a temperature, and only above a tension threshold. That is selection of the "line that resolves" rather than the "line that changes nothing".

**O8. Most capacity sits in ordinary content vectors.** The 512-d content per voice, updated by a gated MLP, is an ordinary recurrent state.
- **Repair (a measure, not a change):** the ablation already listed (H = 1, M = 1, K = 1) should be run against a **matched-width RBF-attention** ensemble, not only a GRU. Only that contrast shows that the comb does work the content state cannot.

**Fatal?** None. O1 is the deepest; the learned-comb repair keeps the operation's identity: relational multi-well consonance with a resolution flow.

### 3. Novelty: is Cadence useful on its own, or an existing operation renamed?

**Decomposed:**
- **(i) The score** is a kernel attention whose kernel is stationary on learned scalar coordinates: a harmonic comb of Gaussians (and a cosine of explicit feature maps, so linear-attention tricks apply). An RBF attention on a 1-D learned axis is the degenerate case. Spectral-mixture kernels are the nearest relative, but they place mixtures in the *frequency* domain, not as ratio-placed peaks in log-position.
- **(ii) The phase factor** with k = k′ is RoPE with *learned, content-dependent* phases and integer frequencies. The **cross-harmonic k ≠ k′ terms** (n:m locking) are not in RoPE or in any attention I know of.
- **(iii) The flow** is gradient descent of token states on an energy shared with the score. That resembles the Energy Transformer (Hoover et al.) and Kuramoto layers (AKOrN, Miyato et al.). The n:m coupling with template-set strengths is Large's gradient-frequency oscillator networks (GrFNN).
- **(iv) Tension with a vanishing gradient at a reference** is generic (any smooth distance with its minimum at a reference). It is not unique to Cadence.

**Verdict.**
- It is **not a renaming.** No existing operation combines a ratio-structured multi-well score with a flow on the same energy and reference tonics.
- It is **useful on its own** wherever data have ratio or periodicity structure: prosody, rhythm, music, multi-rate time series, and tempo-relative positional encoding.
- Claim 0.4-3 ("an SSM channel has a fixed eigen-frequency") is **overstated**. Selective complex SSMs modulate rotation per step through Δ_t, and A7 does so too. What Cadence adds is a **rate that is itself a state and entrains** (PLL-like): adaptive-frequency oscillators, now inside attention.
- Of the four, it is the most genuinely new *primitive*.

### 4. Cost (note)

- About 20 M trainable parameters (plus a 22 M frozen text encoder), about 0.3 GB, and 3–10 ms per tick (estimated).
- Training is about $100 per run. An unfused flow step may cost 2–5× more until a fused kernel is written.
- Running stave 1 at 25 Hz (O5) roughly doubles stave-1 compute, which is still trivial on the M1.

---

## P8: ALLOCATE (engineering)

### 1. Strongest form

**The operation.** Allocate is box-constrained regularised least squares of a **demand** onto items' **effects**, returning:
- the allocation and its payload;
- the residual (unmet demand);
- the active pattern;
- the shadow prices.

It has six properties by construction: zero in, zero out; superposition; explaining away; saturation with redistribution; prices that say what is blocking; and discrete critical regions with affine laws.

**The state** is the solution of two such programs per tick.
- **E (estimate)** explains the agent's own read-back and the partner's signal as non-negative combinations of **the agent's own mode repertoire**, bound to the avatar by babbling.
- **R (regulate)** plans the agent's next second of modes as "the default human course, tilted by deficit-weighted predicted relief".

**Emotion** is **which critical region the regulator is in** (which modes are saturated, which needs' demands are unmet, which limits bind) and the trajectory through the region graph.

**What it makes possible that nothing else here does:**
- **Exact local laws for each emotional state.** Inside a region, the closed loop is affine, so eigenvalues and time constants are *computed*, not searched for. "Action readiness" is a Jacobian J_A (Frijda made literal).
- **Arousal as how hard the regulator presses against its limits** (‖μ‖₁): high both in overwhelm (rate limits bind) and in urgent need. This is a new, principled readout.
- **"What I see in him that I cannot do".** His expression is explained through the agent's own body, and what exceeds that body is kept as a residual e^o, with the shadow prices saying which of the agent's modes he exceeds.
- **Satiation as saturation.** A sated facet is a clamped item with upper limit 0, which "takes nothing". The bond need has **learned per-person facets** with leak shares that follow history: "missing his laugh, specifically".
- **The cleanest Principle-6 engineering in the round:**
  - an echo canceller identified causally by innate dither;
  - a hard split between "what I attend to" (need-scheduled precision) and "what I count" (a fixed intake precision).
- **Consolidation by reverse water-filling under a nats budget.** Forgetting is explicit, budgeted and directional.
- **Snippets selected jointly by explaining away,** so the three recalled exchanges cover the present state rather than duplicating its nearest neighbour.

### 2. Objections with repairs

**O1. "Critical region" mostly means "sparse support".**
- With box [0, h] and about 2% activity, nearly every mode sits at its lower limit. The active pattern of E is then mostly the support set of a sparse code.
- Regions would be combinatorially many (O3) and would mean "which dictionary atoms are on", which is less than the framing promises.
- **Repair:** define emotion on **program R's active pattern only**: upper-limit saturations, binding rate limits, and the sign pattern of non-zero need prices. Treat E's support as *posture*. Then coarse-grain the region graph by metastability (transfer-operator PCCA+, as A7 does) to obtain a small set of emotional macrostates. This keeps the core idea and makes it tractable.

**O2. The echo path is slow to identify.**
- At ±3% dither, the canceller may need hours per new partner (O4). Until then, his reflections inflate intake.
- **Repair:** initialise H from the **dynamics model's own other←self block** F (trained on Seamless): the model already predicts his short-lag response to the agent's modes. Bias it toward over-cancelling (a conservative prior), and refine it by NLMS with dither. This is A7's "model-predicted reflection", used as a prior for the identified echo path.

**O3. Rate limits on the partner's estimate delay perception.**
- Program E applies |x − x_{t−1}| ≤ r to the joint x, including a^o. His startle or laugh onset is then read late, because a perceptual estimate is being held to a *motor* limit that it does not have.
- **Repair:** apply hard rate limits to a^s only, as a physical bound. For a^o, keep only the soft dynamics prior ‖x − x̂‖_Q. The hysteresis argument (§2.2) then rests on the agent's own body, where it belongs.

**O4. Training the dictionary through an unrolled solver is fragile (O2).**
- Sparse coding with dynamics at N = 2048 is known to give dead atoms, collapse and sensitivity to K.
- **Repair:** pretrain S by online dictionary learning (Mairal-style non-negative sparse coding) on Seamless frames, initialised from NMF or k-means. Then fine-tune S, F and the context jointly through the unrolled solver with learned step sizes (LISTA-style) and the leaky projection.

**O5. Within a region the response is affine; smooth nonlinear interaction lags by a tick.**
- A smooth multiplicative interaction, such as his gaze modulating how his smile is read, can only come through a region switch or through the context schedule c.
- **Repair:** let c gain-schedule Ω_o and S *within the same tick* (compute c before E, using last tick's x). The tick lag then disappears for the schedule path, which is cheap.

**O6. A small Principle-4 slip.**
- The rest need and the planned hold set a length that is "passed to Claude as an ordinary length instruction". That is state-derived text in the prompt.
- **Repair:** enforce length through max_tokens or stop criteria, or through draft selection among drafts of different lengths. The prompt then stays state-free. A7's "settings" route is the model to follow.

**O7. The pull is not exactly zero while he is present.**
- A facet refilled to zero takes a leak step the next tick, so δ ≈ λΔ and D′ is small but non-zero.
- **Repair:** use the dead zone (see the cross-cutting note at the top).

**Fatal?** None.

### 3. Novelty: is Allocate useful on its own, or an existing operation renamed?

**As an operation, Allocate is largely existing:**
- it is a differentiable box-constrained QP layer (OptNet; Amos and Kolter 2017);
- program E is non-negative sparse coding with box and rate limits, unrolled (ISTA or LISTA);
- capacity limits on attention weights exist as **constrained sparsemax** (Malaviya et al. 2018; also from translation, for fertility);
- "regress, then read" is the dual of the Mesa layer's in-context ridge regression;
- its six properties are properties of NNLS and box-constrained QP, and control allocation is cited as their source.

So the *operation* is **an existing one, recast as an attention alternative**. It is genuinely useful on its own (explaining-away and capacity-limited mixing beat softmax for superposed causes), but it is not new at the level of attention.

**New is the use:**
- **satiation as saturation** (deficits as the items' upper limits);
- **shadow prices as an affective readout;**
- **critical regions of a regulator as emotion,** with exact local laws;
- **reading the partner through the agent's own body** with a kept residual;
- **social echo cancellation identified by dither;**
- **rate–distortion (reverse water-filling) as a consolidation rule.** I know no continual-learning method that writes under a nats budget this way; it is the most novel single piece of P8.

### 4. Cost (note)

- About 75 M parameters (66 M of them in the context DeltaNet), about 0.4 GB, and 5–10 ms per tick on CPU/AMX (estimated).
- The risk is MPS kernel-launch overhead for small iterative solves. The designer's fallback (CPU/AMX, or a fused Metal kernel) is adequate.
- Training is about $27–45 per run, the cheapest of the four, though sequential over ticks.

---

## Single most original candidate: **P7 (Cadence)**

- It is the only one of the four whose *operation* is new at the level of attention. A score of ratio-structured consonance between token-borne harmonic spectra, a flow of the tokens' own positions and phases on that same energy, and reference tonics with vanishing tension are not, together, any existing layer, even though each part has a relative (kernel attention, RoPE, the Energy Transformer, AKOrN, GrFNN).
- Built into an affective state, it gives three things no other candidate here has:
  - **tension–resolution affect types** (suspension, deceptive cadence, drone, modulation) as distinct dynamics;
  - **bond satisfaction by attunement rather than amount**, a structural anti-maximiser inside the meter itself;
  - **a ratio lattice that makes long-term memory stepwise rather than eroding.**
- Its main risk (the template imposed on non-tonal channels) has a repair that keeps the idea: a learned comb outside prosody and rhythm.

A close second is **A7**. As an architecture it is new: the coupling operator is a Hebbian-entrained state in coordination coordinates, and an exact source split is the act of perception. It is the strongest fit to Principle 3 in this set, and it is the design I would cross-breed with P7. Its flat-basin needs and its reflection tag would repair P7's O2 and O3, and P7's metric heads could supply A7's operator with rate as state.

## Fatal objections

**None.** Every objection above has at least one concrete repair that keeps the candidate's core idea. The deepest are:
- P7 O1 (harmonicity imposed on face and words): repaired by a learned comb;
- A4 O3 (needs have no regulating loop of their own): repaired by a pull read from the learner's own intake predictions;
- P8 O1 (regions collapse to sparse support): repaired by defining emotion on program R's pattern, coarse-grained by metastability;
- A7 O1 (a need-biased intake meter): repaired by an ungated shadow pass.

## Scores (information only; not averaged, not used to drop)

| | C1 express/learn | C2 goal fit | C3 novelty | C4 train/run |
|---|---|---|---|---|
| A7 | 8 | 9 | 8 | 7 |
| A4 | 8 | 7 | 5 | 6 |
| P7 | 7 | 8 | 9 | 7 |
| P8 | 7 | 8 | 6 | 8 |
