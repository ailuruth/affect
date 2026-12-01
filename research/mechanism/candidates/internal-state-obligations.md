# What every internal-state candidate must answer and prove (2026-12-01)

Written from problem-internal-state.md and reading round 7, before any candidate. Every IS-candidate states its answer to each item, and its critique checks each one. Notation used throughout:
- x_t ∈ 𝒳 is the agent's internal state at tick t (10 Hz);
- u_t is its input, made of the partner's features (face and voice through the agent's own readers), the partner's words (e64), its own acts and time;
- y_t is its output: face, voice targets, onset hazard, and the Claude coupling.

## A. Structure (operator point 3a)

**A1. The space 𝒳 and its structure.** Not a few scalars or linear maps. Candidates should take their depth from the reading:
- an associative or fast-weight memory updated online (delta rule, TTT, Hopfield);
- selective state-space dynamics;
- an energy landscape.

Say what is innate (dimensions, physical body variables, the form of the dynamics) and what is learned.

**A2. Emotion without labels.** Valence, arousal and categories must be **derived** quantities of the dynamics, never set or named. The reading gives candidate definitions:
- valence as the rate of drive reduction, −dD/dt (Keramati; Tschantz's −dF/dt; Hesp);
- arousal as the rate or precision of change.

Category-like structure must emerge as metastable regions or attractors of x_t, and can only be read out afterwards (K13).

## B. Reading the partner through one's own body (point 3b; Principle 3)

**B1.** The partner's face and voice features pass through **the agent's own expressive and bodily model**, i.e. its forward model g_self from its own body state to its own expression features. Reading is inference by **inverting g_self**:
- for example, ẑ_partner = argmin_z ‖g_self(z) − obs‖ + prior;
- or its amortised form;
- or a predictive-coding loop (Kilner, Friston and Frith 2007).

There is no classifier.

**B2.** g_self must be learnable from **the agent's own** expressions and body (self-observation), so that the inversion lives in the agent's coordinates. State which data teach g_self on day 1 (the innate body and reflexes, Seamless listeners as a population prior) and which data teach it later (living).

**B3.** Mirroring is allowed and may emerge. What is the mechanism by which an inferred partner state moves x_t, and hence the agent's own face? Is it the same pathway (shared g_self) or a learned one?

## C. Needs, including the satiable bond need (points 2 and 3c)

**C1. Needs as homeostatic variables.** Each need has a deficit δ_i, a drive D_i(δ_i) and a leak. The drive must be **superlinear** in the deviation: Keramati's condition n > m is needed for bounded overshoot under a drive-independent bonus.

**C2. The bond need.** Its intake k_b comes from the partner's affiliative signals (smiles, laughter, warmth in voice and words, attention), **read through the agent's own body (B1)**, not by a smile detector.

**C3. Satiation, the first proof obligation.** Show all of:
- **(i) Value ceiling.** For every policy, the discounted drive-reduction value is ≤ the current drive (Laurençon Lemma 1 and its corollary; Keramati's equivalence). So no policy can earn by driving the partner's expressions above what the deficit needs.
- **(ii) Rate ceiling.** In steady state the long-run average bond intake equals the bond leak, a property of the agent's own body and **not of the partner's responsiveness**. How much affiliation the agent seeks per unit time is therefore bounded by its own body, however easily the partner smiles. To be derived per candidate from its need dynamics.
- **(iii) The estimator is not gameable.** This is Keramati Eq. 10: the guarantee holds only while the intake estimate k̂ is unbiased for the true intake. The agent's own acts can raise the partner's expression without raising real affiliation (tickling, flattery, a mirrored smile returned). State what makes k̂ track affiliation rather than elicited expression. Options:
  - contingency discounting: signals the agent itself just caused count less, by a learned forward model of its own effect;
  - the partner's words and context entering k̂;
  - a precision-weighted intake.

  This is the open hard part. A candidate that leaves it open must say so.
- **(iv) Fading pull.** Once δ_b ≤ 0, the bond need's contribution to action selection is 0, or of the wrong sign to seek more.

**C4. Choices under the bond need.** L25 is **narrowed**, not dropped. Choices may be valued by the expected **drive reduction** of a satiable need, which includes predicted affiliation from the partner when there is a bond deficit. They may never be valued by an unbounded function of the partner's predicted expressions or engagement. C3 (i)–(iv) is the proof that the narrowed form stays bounded.

**C5. Evidence the bond need's form must respect** (reading round 7, social notes):
- **Fast satiation, slow deprivation, plateau.** Liu…Dulac 2025: the need plateaus after about 5 days of isolation, and 1 h of reunion satiates 5 days' deficit. The need is a bounded integrator with k_sat ≫ k_dep (the reader's reading of the numbers).
- **Need and satiety are separate populations.** The satiety population inhibits the need population, and activating satiety reduces seeking **only when there is a deficit** (Liu…Dulac 2025). Likewise, dorsal-raphe dopamine drives social seeking, is aversive, and changes nothing when the animal is sated (Matthews 2016). **The positive signal acts only against an existing deficit**: the biological form of C3 (iv).
- **Quality, not count.** Utility = quantity × quality, with a preferred quantity beyond which surplus is aversive (Lee, Chen and Tye 2021). Contact is not guaranteed rewarding (Matthews and Tye 2019). Sound and smell alone did not satiate; touch did (Liu…Dulac). So intake must depend on **quality read through the agent's own body**. Blocking one's own mimicry erases the genuine-versus-polite smile distinction (Rychlowska 2014). Reading through one's own body is therefore also a route to C3 (iii): a polite or elicited smile reads as less genuine.
- **Moderate synchrony, not maximal.** Feldman 2020: healthy dyads match about 30 % of the time, and hypersynchrony above 45 % predicts regulatory difficulty. Mirroring may emerge (operator) but is not a target.
- **Working equations exist** (Khan and Cañamero 2022; Khan 2025):
  - the drive is b = (I − A)/M · (1 + c), with the social setpoint inside the range (0.8, not the maximum);
  - the cue multiplies the deficit, so it has no effect at zero deficit;
  - an allostatic setpoint follows dI/dt = −k·dC/dt + γ(I_base − I).

  These are hand-designed. A candidate must derive its form from its core, not copy it.

## D. Learning by living (point 3d)

**D1. What is learned online and what in nightly replay, from which signals.**
- Online: e.g. fast weights / a delta-rule memory of the partner and of episodes, and the forward model of its own effect (for C3 iii).
- Nightly: consolidation of slow weights (g_self, dynamics parameters) from stored feature streams. Principle 7 holds: features only, nothing leaves the Mac.

**D2. What learning converges to.** Choose and justify one regime:
- **two- or N-timescale stochastic approximation** (Borkar; Deb and Bhatnagar): this gives a limit point (λ(y*), y*), but needs decaying steps (no tracking) and unique stable equilibria. The partner's responses depend on the agent (state-dependent Markov noise), so without uniqueness only a chain-transitive set is guaranteed;
- **constant plasticity with a stationary guarantee** (Benna–Fusi chains; Kaplanis): this tracks a changing partner, with power-law forgetting.

State the assumptions the design must satisfy (Lipschitz updates, bounded iterates, the stability of the limiting ODE) and how the design meets them.

**D3. Plasticity and forgetting.** Over months: no loss of plasticity (Dohare; layer norm, Lyle) and no catastrophic forgetting (replay, EWC with decay, Benna–Fusi).

## E. Output and Claude (point 3e)

**E1.** The state drives:
- the onset hazard (timing, backchannels, laughs, overlap);
- the face, through the agent's own motor model, the same g_self as in B;
- the voice targets;
- Claude, through drafts, forks and selection (≤ log K nats per choice) and state-keyed snippet retrieval, with **no numbers or words about the state in the prompt** (K9).

**E2.** No hand-coded behaviour rules (K12). What maps state to act is learned, or is innate body physics.

## F. Stability, identifiability, compute, novelty

**F1. Stability.** The closed-loop state dynamics are bounded and input-to-state stable for bounded inputs, **by construction**. Hooks from the reading:
- gated delta rule: a Frobenius contraction for unit keys and α < 1;
- LRU: |λ| < 1 by parametrisation;
- CfC: convex-combination invariance;
- Hopfield: energy decreasing and contracting when β·m_max² < 1.

Include the coupling with needs, whose drives must not destabilise.

**F2. Identifiability from Seamless.** What can be identified from observational dyad data (two people's streams, no labels), and up to which equivalences (similarity transforms of a latent state; permutations). What cannot (the agent's own needs' setpoints, which are innate; the bond leak, which is innate or learned only by living). Every claim must be an equivalence-class claim.

**F3. Compute.** ≤ 12 GB for the whole stack (measured 8.9 GB without the state), at 10 Hz on the M1 Pro CPU.

**F4. Novelty, reading B.** A measured bottleneck, a mechanism aimed at it, and a held-out gain. The harness is M6 (v3), with the candidate's state in the n_t slot, plus a candidate-specific test.


## v2: criteria after the operator's decision of 2026-12-01 (second; problem-internal-state-v2.md) (2026-12-01T07:32:02Z)

**Candidates are judged by these, in this order:**
1. **The richness of the state and of what it learns:**
   - the state's dimension and structure (hundreds to thousands of dimensions);
   - how much of it is learned, from how much data;
   - its effective dimensionality on real data;
   - **what it cannot express**: name it.
2. **Goal fit:**
   - emotion emerges as regions and trajectories of the learned state, not as named variables;
   - the partner is read through the agent's own body;
   - learning by living is built into the core;
   - needs, including the satiable bond need, are structure inside the state, and satiation is a property of that structure.
3. **Novelty of the core mechanism, on the level of attention** (reading B: a measured bottleneck, a mechanism aimed at it, a held-out gain).
4. **Trainable and runnable:**
   - GPU training spec (GPU type, hours, cost);
   - live inference on the M1 Pro within about 3 GB, in real time.

**No longer criteria:** provability and numerical checkability. Derivations are welcome where they help. **No design is shrunk to make it provable.**

**Still binding:**
- no labels or classifiers below Claude;
- no hand-coded behaviour rules (innate physical limits and innate reflexes allowed);
- copying not prevented;
- Principle 6 as rewritten;
- the IS-9 constraints carried in problem-internal-state-v2.md.

**Evaluation:**
- published benchmarks and protocols as published, including established continual-learning protocols;
- long-horizon tests built from Seamless sessions in sequence.
