# Gn3: The Narrow Reader. An internal state built on the Water-Filled Code Step (information theory: lossy compression and rate–distortion)

Round G, new-primitive designer (field: lossy compression and rate–distortion). Written 2026-12-01 without opening other round-G design files.

**Binding read:**
- round G's, F's and E's 00-brief.md (items 2–3) and pre-s7-fixes.md;
- problem-internal-state-v2.md (all decisions) and problem-internal-state.md;
- brief.md (Principles) and constraints.md (with its 2026-12-01 annotations);
- round A's 00-designer-brief.md (ten items, Addendum 2) and 00-primitive-addendum.md;
- round B's 00-brief.md §3 item 3; report.md, report 24 §7;
- candidates.md (all rounds), with the round-C and round-D shared findings; critic-CD1 X1–X5.

**Repository notes used:**
- research/alemi-2017-deep-variational-information-bottleneck.md;
- research/genewein-2015-bounded-rationality-abstraction-hierarchy.md;
- research/lai-2024-policy-compression-human-decisions.md;
- research/tanaka-2018-lqg-minimum-directed-information.md.

Citations from memory, not read in this project, are marked **[mem]**.

**Numerical checks** were run in a scratch directory outside the repository (/tmp/claude-0/…/scratchpad/gn3/: wfc.py, living.py). Each result is quoted where it is used, as "(check n)".

**The design in one paragraph.** Her body is a codebook: thousands of her own postures, voice gestures and utterance meanings, each carrying what being in that state is like for her. Each tick (15 Hz) she reads everything arriving (his face, voice, gaze and words, and her own needs) by **encoding it in her own code under a hard rate budget in nats**. The budget is split across channels by reverse water-filling. A channel whose news falls below the water level gets **exactly zero rate**: she does not see it change. A sudden change in one channel raises the water level and silences others (capture). A held input is read coarse first and finer over the following ticks. The budget comes from a reservoir that tires. Needs act by changing *where distortion costs her*: they tilt the metric that decides which channels rise above the water, and they become sources in her own inner channel. Every tilt carries a dead zone, so it is exactly zero at satiation. She speaks and moves by the same operation run toward her body. She lives by Blahut–Arimoto spread over time:
- her usage of the code is the BA marginal, updated by living;
- her codewords move toward what they encode (Lloyd steps, nightly);
- the codebook grows by splitting exactly where life made her read finer than her code could hold (the deterministic-annealing bifurcation).

---

## 0. The operation: the Water-Filled Code Step (WFC)

### 0.1 The picture it comes from

Rate–distortion theory asks how to describe a source with the fewest nats for a given distortion. Three results give the operation its parts:
1. **Blahut–Arimoto [mem: Blahut 1972; Arimoto 1972]:** for a fixed reproduction alphabet, the optimal soft code is p(k|x) ∝ q(k) e^{−β d(x, c_k)}, with q the marginal of p. β is the slope of the R(D) curve.
2. **Reverse water-filling [mem: Cover & Thomas ch. 10]:** for parallel Gaussian components with variances σ²_i under a total rate R, each component gets rate ½ log(σ²_i / θ)₊ for one common water level θ. Components below the water get **exactly zero** rate.
3. **Successive refinement [mem: Equitz & Cover 1991]:** for Gaussian sources under squared error, a coarse description followed by a refinement loses nothing against a one-shot description.

**The operation joins them.** A water-filled allocation of a hard nat budget across channel groups is realised, within each group, by a KL-bounded soft code over a finite codebook relative to a *predictive* prior. It is applied once per tick, so "rate" means new information per tick relative to expectation.

### 0.2 Signature

**Inputs (one tick; batch dimension omitted).**

| Symbol | Shape | Meaning |
|---|---|---|
| x = (x_1 … x_M) | x_m ∈ ℝ^{d_m}, Σ d_m = D | source, split into M groups, each in an orthonormal basis of its own |
| C_m | K_m × d_m | codebook of group m |
| V_m | K_m × p | payload of each codeword (carried along, not matched) |
| π_m | Δ^{K_m}, strictly positive | predictive prior over group m's code |
| λ_m | ℝ^{d_m}_{>0} | metric weights: where distortion costs |
| ŝ_m | ℝ^{d_m}_{≥0} | innovation memory, carried from the last tick |
| ρ | ≥ 0 | rate budget for this tick, in nats |
| θ₀ | > 0 | the water floor (sensor-noise level in the metric) |
| α ∈ (0, 1] | scalar | innovation smoothing |

**Outputs.**

| Symbol | Shape | Meaning |
|---|---|---|
| P_m | Δ^{K_m} | soft code of group m |
| x̂_m | d_m | reconstruction |
| e_m | d_m | residual (what was not read) |
| v̂ | p | decoded payload |
| r_m | ≥ 0 | rate given to group m |
| β_m | ≥ 0 | sharpness used in group m |
| D_m | ≥ 0 | distortion of group m |
| θ | ≥ θ₀ | water level |
| ν = 1/(2θ) | scalar | price of a nat |
| u | ≥ 0 | unspent rate |
| ŝ_m (updated) | d_m | innovation memory for the next tick |

### 0.3 Equations

**(W1) Prediction and news.**

  μ_m = π_mᵀ C_m,  ŝ_m ← (1 − α) ŝ_m + α (x_m − μ_m)^{∘2},  σ²_{m,i} = λ_{m,i} ŝ_{m,i}.

**(W2) Water level.** Let A be the active set {(m, i) : σ²_{m,i} > θ}.
- If ½ Σ_{m,i} log₊(σ²_{m,i}/θ₀) ≤ ρ, then θ = θ₀ (the budget does not bind).
- Otherwise θ is the unique value with ½ Σ_{m,i} log₊(σ²_{m,i}/θ) = ρ. In closed form on its active set:

  log θ = (Σ_{(m,i)∈A} log σ²_{m,i} − 2ρ) / |A|,

  with A found by one sort, as in sparsemax.

  The group rates are r_m = ½ Σ_i log₊(σ²_{m,i}/θ).

**(W3) Code within a group.**

  d_{m,k} = Σ_i λ_{m,i} (x_{m,i} − C_{m,k,i})²,  P_m(β) ∝ π_m ∘ e^{−β d_m}.

- If r_m = 0: β_m = 0 and P_m = π_m (bitwise).
- Otherwise β_m is the unique root of KL(P_m(β) ‖ π_m) = min(r_m, r̄_m), where r̄_m = −log π_{m,k*} − δ is the most one group can absorb (k* = argmin_k d_{m,k}). The root is found by 16 bisection steps in log β.

**(W4) Read-out.**

  x̂_m = P_mᵀ C_m,  e_m = x_m − x̂_m,  D_m = P_m · d_m,  v̂ = Σ_m P_mᵀ V_m,  u = ρ − Σ_m KL(P_m ‖ π_m) ≥ 0.

### 0.4 Properties (short derivations; numerical checks where marked)

- **P1. Exact silence.** If σ²_{m,i} < θ for all i in group m, then r_m = 0, β_m = 0 and P_m = π_m bitwise. In a neighbourhood of that point, ∂P_m/∂x_m = 0. A channel under the water changes nothing downstream (check 1b: maximum |P − π| = 0 at r = 0).
- **P2. Hard budget.** Σ_m KL(P_m ‖ π_m) ≤ ρ exactly, with equality unless a group saturates at r̄_m or the budget does not bind. The unspent part u is an output.
- **P3. Capture.** Raising σ² in one group raises θ, and with it every other group's rate falls. A group drops to exactly zero rate once its largest σ²_{m,i} ≤ θ.
  - Check 1: four groups (mouth 4 dims, eye crinkle 3, brow 3, pitch 4) at ρ = 1 nat.
  - Calm: rates are (0.73, 0.27, 0, 0) nats.
  - When the mouth's per-dimension news jumps from 0.30 to 2.5: (1.0, 0, 0, 0) nats. The eye crinkle goes exactly unread.
  - A softmax over the same salience gives (0.86, 0.09, 0.02, 0.03), which is never zero.
- **P4. Unique sharpness, cheap gradient.** dKL(P_β ‖ π)/dβ = β Var_{P_β}(d) ≥ 0, so the root is unique and dβ/dr = 1/(β Var_P(d)).
  - Check 2: implicit-function gradients match finite differences (dβ/dr to 5 digits; ∂E_P[d]/∂d to 2·10⁻¹⁰ against a scale of 0.2).
  - θ's gradient is closed-form on the active set.
- **P5. Successive refinement in time.** With a predictive prior π_t = (1 − ε) P_{t−1} + ε q̄ and a held input, each tick's budget buys the next level of detail.
  - Check 3: 4 clusters × 8 fine codewords at 0.6 nats per tick.
  - Tick 1: 0.74 of the mass is on the right cluster, 0.10 on the right codeword.
  - Tick 2: 1.00 on the cluster, 0.22 on the codeword.
  - Tick 4: 1.00 on the codeword.
  - So the reading is **coarse at about 70 ms and exact at about 270 ms**.
  - Once read, a held input has news ≈ 0 and costs nothing, consistent with the Tanaka note's result that the rate cost vanishes for slow held levels.
- **P6. Rate is surprise.** The nats spent per tick are the information gained about the input relative to her expectation, so the reservoir in §1 is literally spent on surprise.
- **P7. Living Blahut–Arimoto.** If the q-step of BA is replaced by a slow average over time (q̄ ← (1 − η) q̄ + η P_t), the usage converges to the batch BA marginal for the source being lived.
  - Check 4: total variation 0.014.
  - The RD-optimal marginal has **finite support**: codewords life does not need lose all usage.
- **P8. Growth at a bifurcation.** Under squared distortion, a codeword whose assigned data has (metric-weighted) top variance λ_max splits when β > 1/(2 λ_max) [mem: Rose 1998, deterministic annealing].
  - Check 5: λ_max = 1.079, so β_c = 0.463. No split at β = 0.35 or 0.42; split at 0.50, 0.60 and 1.0.

### 0.5 What it computes that attention or a recurrent update does not

- **Attention** scores each key by a query and mixes by a softmax at a fixed temperature.
  - Every key gets nonzero weight.
  - Heads do not compete for a shared resource.
  - The temperature does not depend on how surprising the input is.
  - Attention reads a held input fully at once.
- **WFC instead:**
  - (i) its channels **compete for one budget**, and the losers get exactly zero;
  - (ii) its sharpness **is an output**, set by the input's news against the budget;
  - (iii) it returns an exact **residual**: what her code could not hold;
  - (iv) it returns a **price of a nat** that rises under load;
  - (v) a predictable input leaves the state **bitwise unchanged**.
- **A gated recurrent update** could learn something like this, but with no guarantee of a conserved shared budget, of exact zeros, or of a dual price it can report.
- **Concrete example.** She is tired (ρ = 1 nat) and he breaks into a broad mouth smile. The mouth takes the whole budget, and the eye crinkle (AU6) is exactly unread, so she codes the smile with her own non-Duchenne smile codeword, and its payload is what she feels. Rested (ρ = 3) and with the same input, the eyes get rate if their news exceeds the lower water level. Then she reads the smile as a Duchenne one.
  - That is a difference in *what she feels from the same face*, caused by her own reserve, through a discrete event (a channel crossing the water).
  - In softmax attention it would only be a graded reweighting.

### 0.6 Cost

Per tick:
- distortions: O(Σ_m K_m d_m);
- bisection: O(16 Σ_m K_m);
- water level: one sort of D numbers, O(D log D);
- payload: O(p Σ_m K_m).

Memory O(Σ_m K_m (d_m + p)).

At the sizes used below (M = 16, K_m ≤ 1,056, d_m ≈ 10, p = 64) that is about 0.17 M multiply-adds for distortions, 0.27 M exponentials and 1.1 M multiply-adds for the payload: about 3 MFLOP.

### 0.7 How it trains

- **Gradients.** They flow to x, λ, V and π by the implicit function theorem through β_m (P4) and through θ (closed form on A). No unrolled bisection and no straight-through estimator are needed.
- **Codewords C** move by EMA Lloyd updates rather than gradients, as in VQ-VAE's EMA variant [mem]. That keeps them interpretable as her own body states.
- **λ** is trace-normalised per group (Σ_i log λ_{m,i} = 0). Otherwise "make all distortion free" is a trivial optimum.
- **ρ and θ₀ are sampled per training sequence** over the temperament range. The networks then learn to work at every budget, so the budget remains a live variable at inference and does not become a constant the networks compensate for.

### 0.8 Failure modes

1. **The budget never binds.** WFC then reduces to a tempered soft code (go/no-go G1).
2. **Sensor jitter captures the budget.** θ₀ must sit above the tracker noise in the metric. Noise is estimated per dimension from still frames.
3. **Allocation and realisation disagree.** The allocation uses a Gaussian proxy; the code is discrete. A group saturated at r̄_m returns rate unspent. A second allocation pass redistributes it (G3).
4. **Dead or collapsed codewords.** Handled by a usage-entropy floor in training, and by splitting and pruning in living.
5. **Discontinuities.** When the active set changes, r_m stays continuous but its derivative jumps.
6. **Bisection on MPS** is launch-bound, so it runs on CPU (§8).

---

## 1. The state: her body as a code

### 1.1 What the state is

**Groups (M = 16).** Each is in her own coordinates.
- Face, in 6 regions: brow, lids and eyes, cheeks, mouth corners, jaw and lips, nose and other. In total 52 ARKit-like controls.
- Head pose (6) and gaze (4).
- Voice, in 3 groups: pitch contour, energy and rate, voice quality and laugh (8 each).
- Words, in 2 groups of 32: the content and the stance of an utterance in her speaking space.
- **Inner**, in 3 groups: her need fields (§4), her reservoir deficit and her distortion debt.

**Codebook.**
- Per group: K_c = 32 coarse codewords, each with up to 32 fine children, so K_m ≤ 1,056 and 16.9 k codewords at maturity.
- Juvenile start: 4 fine per coarse, 2.6 k codewords in all (§4.6).
- Each codeword holds:
  - its motor/sensory part c_k (her own body state, in human reader space through the fixed control-to-code map);
  - a **payload** v_k ∈ ℝ⁶⁴ (what being in that state carries forward for her; trained by self-prediction, §7);
  - an **archive** of 8 exemplars kept by size of residual, with dates and episode ids;
  - usage at four time scales: q̄^{min} (minutes), q̄^{day}, q̄^{mon} (months), q̄^{life};
  - a split pressure Σ^res_k.

**Per known person j.**
- Usage q̄_j over her code while j is present.
- His rest usage q̄^{rest}_j and the spread of his affiliative mass at rest, MAD_j (§3.3).
- An idiom adapter A_j: a rank-4 affine correction per group, from his signals into her coordinates.
- Bond fields h_{j,·} (§4).
- The instrument kernel K_j (§3.4).
- About 0.2 MB per person.

**Fast state.**
- The code posteriors P_m: 16.9 k numbers.
- Her production code P^out (§6).
- The felt trace f at three time constants (1 s, 10 s, 2 min): 3 × 64.
- Innovation memories ŝ (about 220 numbers).
- The reservoir E, the water level θ, and the need fields.

### 1.2 One tick (15 Hz)

1. **Inputs into her coordinates.** His face, prosody and gaze go through the retargeting map Φ (§3.1) and A_j. His last utterance (when one ends) goes through the frozen sentence encoder and a projection into the words groups. Her inner sources are the need fields' excess (§4).
2. **Priors.**

   π_{m,t} ∝ [(1 − ε) T_m P_{m,t−1} + ε q̄^{min}_m]^{a} ∘ (q̄_{j,m})^{b} ∘ exp(U_m f_t + G_m(g)).

   - T_m are learned code transitions: coarse 32 × 32 per group; fine transitions follow usage within the parent.
   - U_m f_t is the felt trace biasing what she expects in every channel.
   - G_m(g) holds the need tilts, which are zero at satiation (§4.2).
3. **Main WFC** on all 16 groups with budget ρ_t = ρ_max · min(1, E_t / E_ref).
4. **Meter WFC** on his groups only (§3.3), with no need tilt, a fixed budget and his rest prior.
5. **Felt trace.**

   f^{(τ)}_{t+1} = (1 − 1/τ) f^{(τ)}_t + (1/τ)(Σ_m ω_m P_mᵀ V_m + ω_out P^{outᵀ} V^{out}).

6. **Production WFC** toward her body (§6.1).
7. **Reservoir.**

   E_{t+1} = E_t − κ_j (Σ spent nats, reading and production) + (E_max − E_t)/τ_rec · Δt.

   Here κ_j = κ (1 − ρ_T trust_j) under the trusted-presence switch.
8. **Bookkeeping.** Usage EMAs; online codeword nudge; archive; split pressure; debt; bond fields; instrument kernel.

### 1.3 Time scales from one structure

| Scale | Carrier |
|---|---|
| 70–300 ms | successive refinement of a held input (P5); capture |
| seconds | felt trace f^{(1 s)}; transitions T |
| tens of seconds to minutes | f^{(10 s)}, f^{(2 min)}; q̄^{min}; reservoir E (τ_rec ≈ 20 min) |
| hours to days | q̄^{day} (mood with content: which codewords she has been in); debt; bond fields |
| weeks to months | q̄^{mon}, q̄_j, q̄^{rest}_j (3-week half-life); codeword positions; splits |
| life | q̄^{life}; the codebook's shape (where it is fine and where coarse) |

### 1.4 Innate and learned

**Innate:**
- the operation;
- the group structure;
- θ₀ (from sensor noise);
- the physical ranges and rate limits of face and voice;
- reflexes (startle, the orienting turn, blink);
- the innate display sets 𝒜 (affiliative: Duchenne and non-Duchenne smile, laugh onset, soft voice, gaze at) and 𝒱 (aversive: brow lower and lid tighten, lip press, gaze aversion, cold flat voice), as tags on coarse codewords at birth;
- the forms of the need fields and their dead zones;
- the temperament ranges (ρ_max, κ, τ_rec, leaks, set points).

**Learned on Seamless:**
- Φ;
- the population codebook;
- payloads V;
- transitions T;
- U and λ;
- readouts and hazard heads.

**Learned by living:** everything listed in §5.

---

## 2. Emotion as regions and trajectories of the code (no labels)

### 2.1 Observables

The descriptor vector z_t (about 330 numbers) is what the M6 harness's n_t slot takes. It contains:
- log θ;
- per group: r_m, log(1 + β_m), D_m, the posterior entropy H(P_m), the mood deviation KL(P_m ‖ q̄^{life}_m), and the production rate r^out_m and production distortion D^out_m;
- f at three scales;
- E and u;
- the need excesses;
- KL(q̄^{day} ‖ q̄^{life}).

The full posterior (16.9 k) and the usage tables are the rich state behind z_t.

### 2.2 What can be expressed, as structure (descriptions of the mechanism, not names)

- **Capture.** One channel's news seizes the budget and others go exactly unread. Their payload contribution becomes her expectation: she fills in.
- **Overload.** Demand far above ρ, θ high and most groups under water. His face is read by coarse codewords only: categorical reading of him. Production is stereotyped at its habit marginal, as Lai and Gershman found for human choice under load (lai-2024: pull toward one's own marginal).
- **Mood-congruent fill-in.** The prior carries q̄^{min} and f. At low rate, ambiguous input is coded into recent codewords, so a mood colours perception **more when she is tired** (P1, P5). This is a prediction, not a rule.
- **The second look.** A held face gets refined over ticks: first impression, then detail.
- **Familiar ease and strange effort.** His per-person usage q̄_j predicts him, so his news is small and he costs few nats. Company with a known person rests her; a stranger tires her. This is structure, not a rule.
- **Puzzlement.** High distortion at high rate: residual her code cannot hold, accumulating as debt (§4.4).
- **Preoccupation.** The inner groups' news takes rate, and his channels sink under the water. She is with him and does not see him.
- **Missing him.** The bond tilt pulls her priors toward codewords used with him (§4.2). Ambiguous cues are coded as his, and the payload of his codewords enters f.
- **Holding back.** Production rate below production demand. The gap between what her felt state drives and what she shows is the production distortion D^out (§6.1). Restraint at no extra mechanism; it costs reserve.
- **Moods with content and horizon.** q̄^{day} deviating from q̄^{life} on particular codewords (whose payloads say what they carry).

### 2.3 How regions are found and shown to be affective

- **Finding regions.** Trajectories of z_t (30-s windows) are clustered with a sticky HDP-HMM over z_t, and also by hierarchical coarse codes on q̄^{day}.
- **Turn and VAP state are known inputs.** Visemes are removed from the face groups before clustering: the articulation part of the mouth is explained by a frozen viseme predictor from her words and subtracted.
- **CD1's five-part protocol** (critic-CD1 X1). Regions count as affective only if all five pass:
  1. phase-matched pairs within person and within session;
  2. prediction of Seamless's evaluation-only self-reports and ratings beyond phase + person + session (never fed back);
  3. need dependence at fixed phase: occupancy shifts with a simulated deficit and returns when the deficit is removed;
  4. steering: writing a region's z-signature into ρ, λ tilts or priors moves later expression in that direction;
  5. cross-seed topology (DSA).
- **Design-specific test (the budget test).** At fixed phase and fixed input, region occupancy must depend on ρ, and in the predicted direction: lower ρ gives coarser, more mood-congruent reading.

---

## 3. Reading him through her own body

### 3.1 Into her coordinates

- **Φ.** An amortised inverse of her own control-to-code map: Φ(y^H) is the setting of *her* controls whose rendered code best reproduces his 137-d face code, plus prosody.
- **Training.** Analysis by synthesis on Seamless, in human reader space. The avatar's current mouth-only range is a live mask, not the target.
- **His idiom.** A_j, a per-person rank-4 adapter, learned online by knowing: it lowers his reconstruction distortion in her code.

### 3.2 Encoding him in her code

The main WFC codes his groups in her codebook. The codewords are her own body states, so the code P_m says *which of her own states would make what he is showing*. The payload v̂ is what those states carry for her. **That is how he moves her:** through the payloads of her own states, and only through channels that won rate this tick. The residual e_m is what her body cannot make of him. Over life it drives codebook growth (§5.2).

### 3.3 The meter (bond intake is read before any need moves anything)

- **What it is.** A second WFC on his face, voice, gaze and words groups only, with:
  - the base metric λ⁰ (no need tilt);
  - a fixed budget ρ_M (not tired);
  - the prior q̄^{rest}_j (his rest usage), not her predictive prior.
- **What it never reads:** her needs, f, her mood usage or Claude. So her deficit cannot change what the meter reads (no imagined satiety; G6 c).
- **Warmth.**

  w_t = σ( Σ_{k∈𝒜} [P^M(k|x_t) − q̄^{rest}_j(k)] / MAD_j )

  It is aggregated across face, voice and gaze groups. Words count through their payload: ⟨P^{M}_{words}ᵀ V_{words}, a⟩, with a the mean payload of 𝒜.
- **Negative evidence.** n_t = the same form on 𝒱. The absence of warmth is not negative evidence.
- **His rest usage.** q̄^{rest}_j is updated only on frames where he is not engaged with her: not speaking to her, gaze off her, and no act of hers within 8 s. EMA half-life 3 weeks, with capped drift. A frozen first-sessions anchor is a switch setting only (critic-CD1 X2). Strangers start at the population rest.

### 3.4 Her own effect on him: her code's randomness is the instrument

- **The instrument.** Production samples a codeword k_t ~ P^out_t (§6.1). The random part e_t = 𝟙[k_t] − P^out_t is mean-zero by construction and logged exactly. It is A6's randomised instrument, supplied natively by coding at finite rate. When rate is low, her output is more random and the instrument is stronger.
- **The kernel.** K_j(ℓ, her family → his family) is estimated by instrumental regression of his meter mass at lag ℓ ≤ 8 s on e_{t−ℓ}. It is causal.
- **Echo and answer.** Predicted self-caused warmth is split:
  - **echo** ŵ^{ech}: same group family, lag ≤ 1.5 s;
  - **answer** ŵ^{ans}: another family, or lag 1.5–8 s, or turn-level.
- **Liveness** (§7(b)) is a sequential test that K_j ≠ 0.

---

## 4. Needs as structure: where distortion costs her

### 4.1 Need fields

**The fields.** Each need is a non-negative field over the slots of her code that would satisfy it:
- **bond with person j:** h_{j,k} over k ∈ 𝒜 (which kind of warmth from him she lacks: his laugh, his gaze, his soft voice);
- **company bond:** h_{0,k}, the same over 𝒜, fed by anyone;
- **rest:** the reservoir deficit E_ref − E;
- **comprehension:** the debt field B_{m,k} over codewords where his residual was large (§4.4).

**The excess.** For each need the totals are H = Σ_k h_k, and the excess is g = [H − H\*]₊, with set point H\*.
- The global excess decides *whether* (hunger).
- The local share h_k/H decides *for what*: CC3's repair to C6.

### 4.2 How a need acts (all paths carry g, the dead zone)

1. **Metric tilt.** λ_{m,i} ← λ⁰_{m,i} (1 + Σ_n α_n g_n s_{n,m,i}), with s_{n,m,i} ≥ 0 innately tied to the slots. A bond excess raises the cost of misreading the dimensions that carry his warmth. Their news rises above the water first: she watches for it. Applies to the main WFC only, never the meter.
2. **Prior tilt** G_m(g): + α_p g_j log(q̄_{j,m}/q̄^{life}_m) for bond. She expects him.
3. **Inner source.** The inner groups' input is the excess field itself, so an acute need takes rate (preoccupation).
4. **Bid drive.** Innate bid readouts (orienting, gaze to him, eyebrow flash, a turn yield) scaled by g enter her production target (§6.1). They are refined only by Seamless self-prediction.

### 4.3 Exact-zero pull at satiation

When H_n ≤ H\*_n:
- every path above is multiplied by g_n = 0, so λ = λ⁰ for that need and the prior tilt is 0;
- the inner source is the zero vector, and the inner group's news update is gated, ŝ ← (1 − α) ŝ + α 𝟙[g_n > 0](x − μ)^{∘2}, so a prior that still expects lack cannot create news. The news ŝ then decays geometrically. It falls below θ₀ within ⌈log(σ²/θ₀)/(−log(1 − α))⌉ ticks, and from then on its rate is **exactly 0** (P1);
- the bid drive is 0.

**At α = 0.5 that lag is at most 4 ticks (270 ms). Setting the inner group's α = 1 makes it one tick.** The need's effect on behaviour is then exactly zero, not near zero. With §7(f) on "bounded", anticipated lack enters as a prior tilt only, and this property fails as stated there.

### 4.4 Bond intake (the converged repairs, applied)

  I_{j,t} = Π_j(t) · ι_max · clip_{[0,1]}( w^{unpr}_t + s_ans · w^{ans}_t ),  w^{unpr}_t = [w_t − ŵ^{ech}_t − ŵ^{ans}_t]₊,  w^{ans}_t = min(ŵ^{ans}_t, w_t).

Echoes never count.

- **§7(a) convention.** s_ans ∈ [0, 1] is the fraction of his identified answers to her acts (cross-channel or turn-level responses, lags beyond the echo window) that count as bond intake: s_ans = 0, none count; s_ans = 1, all count at full weight. Echoes (same channel, within the echo window of 1.5 s) never count. Default 0.5.
- **Through her own body:** warmth is mass on her own affiliative codewords, read by her codebook (§3.3).
- **Against his rest and range,** re-estimated slowly (§3.3).
- **Only while present.** Π_j = 𝟙[his face tracked or his voice active within 5 s] × the liveness factor.
- **Own voice masked:** echo cancellation and an own-speech mask on his audio before any meter.
- **No imagined satiety:** the meter reads only his signals and his slow rest profile.
- **Distribution.** Intake fills h_{j,k} and h_{0,k} in proportion to the meter's mass on each k ∈ 𝒜: fed on what he gave.
- **Leak.** dh_{j,k}/dt = λ_j/|𝒜| − I_{j,k}, with 0 ≤ h ≤ H_max.
- **Bounded:** I ≤ ι_max.
- **Hurt only on negative evidence:** n_t (§3.3), with effects set by §7(e).
- **Nothing learned targets his expressions.**
  - No loss has his warmth, smiles or engagement as a target.
  - Bids are innate and refined only by self-prediction.
  - Draft choice uses no prediction of him (§6.2).
  - Predicting his signals is knowing (L25 as narrowed).

**Rate identity.** Σ_t I_t Δt ≤ λ_j T + H_j(0). In the long run intake ≤ the leak. Satiation changes how fast she fills, not how much she can take. Above H\* warmth buys nothing, so there is **no smile maximiser**.

**Deprivation and satiation timescales.** Temperament parameters in an innate box, with the deprivation plateau near 5 days. A face-and-voice-only bond is an untested human assumption (critic-CD1 X4).

### 4.5 The other needs, and the round-C and D shared findings

- **Rest is the tiring rate limit.**
  - g_rest = [E_ref − E]₊ lowers nothing by rule. It enters as an inner source, and as a lower ρ (budget ∝ E) for reading and production.
  - Reading him finely tires her; his familiarity makes him cheap.
  - **Trusted presence lowers other costs** (switch; default on): κ_j = κ(1 − ρ_T trust_j), with trust_j = the fraction of his frames over the relationship coded at news below θ₀ (he is predictable to her).
- **Comprehension debt.**
  - Accumulation: B_{m,k} += P_m(k)·[D_m − D^ref_m]₊ while he is present, leaking with a half-life of hours.
  - Pull: g_B tilts λ toward the dimensions where the debt sits (she looks harder where she failed) and is an inner source. Exact zero below its set point.
  - At night it becomes split pressure (§5.2) and resets.
- **Set-point shift under chronic lack** (switch; default off): H\* ← H\* + η_set(H̄^{30 d} − H\*), clipped to [H\*_min, H\*_max].
- **Per-person bond component:** h_{j,·}, kept with j's tables when he is absent.

### 4.6 Juvenile start (development as codebook growth)

She is deployed with:
- 32 coarse and 4 fine codewords per coarse (2.6 k);
- θ₀ at twice adult, ρ_max at 60 % of adult;
- a 1.5× bond leak;
- no person tables.

A juvenile reads coarsely, tires fast and fills in from expectation. Fine codewords are born by splits where her life with him demands finer reading. Training uses nested truncation of the fine level (a random number of fine codewords per coarse kept in each batch) so that payloads and transitions work at every depth. The adult caps of θ₀ and ρ_max are reached over τ_dev ≈ 3 weeks of living.

---

## 5. Learning by living: Blahut–Arimoto spread over a life

### 5.1 Online (in conversation; no gradient steps on the base weights)

1. **The q-step in time.** All usage tables are EMAs of P (P7): q̄^{min}, q̄^{day}, q̄^{mon}, q̄^{life}; q̄_j while j is present; q̄^{rest}_j on his non-engaged frames. Her habits are the RD-optimal marginal of the life she is living.
2. **Lloyd nudge.** c_k += η_c Σ P_m(k|x_t) 𝟙[r_m > 0](x_t − c_k), with η_c ≈ 10⁻⁴: codewords drift toward what they encode, only when read.
3. **Archive (memory by size).** Each codeword keeps its 8 exemplars with the largest residual norm (with episode ids, dates and the code at the time). Large surprises are kept; repetitions are not.
4. **Split pressure.** Σ^res_k += P(k|x) β · e eᵀ in the metric, weighted by the price she was reading at.
5. **Knowing him.** A_j by a few gradient steps per utterance on his distortion; the instrument kernel K_j; MAD_j.
6. **Needs, reservoir, debt** as in §4.

### 5.2 Nightly (from the day's feature logs; Principle 7)

1. **Lloyd consolidation.** Codewords move to the P-weighted centroids of the day plus the archive. Archive weight decays with age at the "forgetting horizon" switch (default: a 1-year half-life).
2. **Splits (codebook growth).** A codeword splits along its top residual eigenvector when λ_max(Σ^res_k / n_k) > 1/(2 β̄_k) (P8) and n_k ≥ n_min.
   - β̄_k is the mean sharpness at which it was read.
   - Children inherit the payload, transitions and half the usage.
   - The cap is K_max = 32 children per coarse codeword.
   - **Where life made her read finer than her code could hold, she grows finer code.** With him, that is in the channels he uses.
3. **Merges and prunes.**
   - Siblings whose separation falls below the critical one at the life β̄ are merged.
   - A codeword is pruned when its q̄^{life} < u_min *and* its archive exemplars are coded by others with a distortion rise ≤ ε_arch.
4. **Transitions.** Dirichlet count updates of T.
5. **Replay with gradients.** Rank-16 adapters on Φ, payload V, U and the readouts, trained on the day's logs:
   - losses: self-prediction of her own next face, voice and timing; his next signals (knowing);
   - interleaved 1:1 with Seamless rehearsal clips;
   - an L2 anchor weighted by a diagonal Fisher;
   - a KL change budget on a fixed probe set.
6. **The no-forgetting check, in RD terms.** The night is accepted only if the archive's distortion at the reference budget rises ≤ ε_arch and probe-set NLL rises ≤ ε_probe. Otherwise it rolls back.
   - "Undo last night" restores the previous checkpoint; checkpoints are kept 30 days.

### 5.3 Stability over weeks to months (by argument)

- **The descent.** BA q-steps and Lloyd steps each decrease the RD Lagrangian L = D + R/β on the mix of day and archive (Csiszár–Tusnády alternating minimisation [mem]). Splits happen only when the merged solution has become a saddle (P8). So consolidation descends one objective over the life she has lived, weighted by the forgetting horizon. It does not optimise for today alone.
- **Bounded state:**
  - the codebook by K_max and pruning;
  - usage tables (convex combinations);
  - E within [0, E_max];
  - need fields within [0, H_max];
  - the archive (fixed size per codeword);
  - weights only through anchored low-rank adapters under a change budget.
- **What can drift:** codeword positions (bounded by the archive check), A_j and payloads. All are measured nightly.
- **Forgetting** is measured as BWT on Seamless probes and day-1 probes (§9). An old relationship's codewords survive while its archive exemplars still need them.

---

## 6. Outputs

### 6.1 Production by the same operation

- **The target.** y\*_t in her control and voice coordinates comes from learned readouts of f, the reflexes and the need bids (§4.2).
- **The code.** WFC is applied toward her body:
  - source y\*_t;
  - prior π^out = habit usage × transitions;
  - budget ρ^out_t ∝ E;
  - metric λ^out (learned, trace-normalised).
- **What follows:**
  - channels whose urge is below the water are **exactly at habit**: a tired agent smiles with the mouth only;
  - low rate gives stereotyped, habit-pulled expression;
  - the sampled codeword is the instrument (§3.4).
- **Face.** Controls = the sampled codeword's motor part, smoothed by T and by innate rate limits, plus reflexes, then clipped to the physical range. Trained in human reader space on Seamless through the fixed control-to-code map.
- **Voice.** Per phrase, Kokoro style-mixture weights, pitch offset, rate and energy, from the voice groups' production code.
- **Timing.** A discrete-time competing-risk hazard over {speech onset, backchannel, laugh, yield}. It reads the VAP probabilities (an input), z_t and the production urges. A capture event can be a laugh onset.

### 6.2 Coupling to Claude (K9)

- **Claude gets** the transcript, the clock and ≤ 3 verbatim snippets. The snippets are the archive exemplars (their utterance ids, verbatim) of the codewords with the largest current mass × payload deviation from q̄^{life}. That is what she is in, given as the words that built it. No numbers and no state words.
- **Drafts:** K = 4 under fixed settings.
- **Choice by her own code length.** Each draft is encoded into her words groups and its prosody into her voice groups under her current prior, and scored by

  L_d = −log Σ_k π_k e^{−β_ref d(x_d, c_k)}.

  P(d) ∝ exp(−L_d / T_sel). **She says what is short in her own code now.**
  - No prediction of his response is used (K4b, L25).
  - Needs enter only through the prior tilt, which is zero at satiation.
  - Influence ≤ log K nats per choice.

### 6.3 Fixed generation settings

max_tokens = 160, temperature = 0.9, top_p = 1.0, K = 4 drafts per turn, all constant. No generation parameter depends on the state. Length variety comes only from the K drafts.

### 6.4 Fixed prompt note (for the operator's approval)

**None.** This design adds no fixed text to Claude's prompt: no inner-note tag, no expect line, no aside. Snippets use the slot already approved for them.

---

## 7. Training spec (GPU)

### 7.1 Data

- Seamless Interaction: 4,065 h; 64,739 interactions; each participant modelled in turn as "her". That is about 4.4·10⁸ frames per epoch at 15 Hz.
- The shared face-reader extraction ($300–800, 1–2 weeks; CD2), prosody features, and the frozen 22.7 M sentence encoder.
- The improvised subset, for actor, partner and relationship separation.

### 7.2 Architecture

- Φ and the input encoders: about 2.5 M parameters.
- Payloads (16.9 k × 64 ≈ 1.1 M), transitions (about 20 k), U (33 k), λ.
- Readouts and hazard heads: about 2 M.
- Per-participant temperament codes (4,284 × 16).
- **Trainable: about 6 M parameters.** The codebook (about 1.3 M numbers) is learned by EMA Lloyd steps.
- The population codebook is initialised by k-means on retargeted features of all participants: coarse first, fine within coarse.

### 7.3 Losses

1. Self-prediction NLL of her next face code (a mixture of Gaussians), prosody, and timing events at 0.5 s and 2 s, read from z_t and f. This trains V, U, T and the readouts.
2. Production reconstruction: her production code under teacher forcing reproduces her recorded next frame. This is her own expression, never his.
3. Reading: his distortion in her code (trains Φ and λ⁰ under trace normalisation) plus prediction of his next signals from her code (knowing).
4. A usage-entropy floor and SIGReg on f (SYNTHESIS 19).
5. Need dynamics run innately on every window, with meters on the partner's recorded signals and random initial deficits, so the tilts are live in training.
6. Budget sampling: ρ_max, θ₀ and κ per sequence over the temperament box.

### 7.4 Curriculum

1. 20-s windows with full codebooks.
2. 60-s windows with nested truncation of the fine level.
3. Session sequences: the 9-interaction pairs, stateful TBPTT with usage and the reservoir carried under stop-gradient, and one simulated night (Lloyd, splits) between sessions.

### 7.5 Compute

- **Per frame and per view:**
  - forward about 10 MFLOP (main WFC 3, meter 1.5, production 2, encoders 4);
  - forward plus backward about 30 MFLOP, so 1.3·10¹⁶ FLOP per epoch.
- **Throughput.** The sequential small ops (16 bisection steps per tick) set it, not FLOPs. At an effective 0.5–2 TFLOP/s on an A100 80 GB with a fused Triton kernel (distortion + bisection + payload), that is 2–7 h per epoch.
- **Per run.** 5 epochs plus curriculum: **15–40 A100-h, $30–75 per run** at $1.79/h. At CD2's observed 10× overrun for custom sequential ops: $300–750.
- **Sweep.** 8 configurations on a quarter of the data: $60–300.
- **Programme.** Extraction + sweep + 2 full runs: **$420–2,400.**

---

## 8. Inference on the M1 Pro

**Memory.**
- Trainable parameters about 6 M (24 MB); the sentence encoder about 90 MB (face and audio front ends are shared with the stack).
- Codebook, payloads and usage: about 10 MB. Archive: about 4 MB. Per person: 0.2 MB.
- **Total < 0.25 GB**, well inside the ~3 GB state budget.

**Time per tick.**
- About 10 MFLOP and 0.5 M exponentials, on CPU through Accelerate. Bisection on MPS is launch-bound.
- Estimate **2–6 ms per tick**; p95 must be measured.
- Draft scoring is a few hundred microseconds per draft.

**Nights.** 3 h of conversation is about 160 k ticks. Lloyd steps, splits and the archive check take minutes. Adapter replay takes 15–30 min on the M1 GPU, or runs on a cloud GPU from the uploaded features (the operator's choice, Principle 7).

**Must be measured:**
- p95 tick latency;
- the bisection's iteration count to tolerance;
- the active-set sort on CPU;
- night duration;
- memory after 3 simulated months of growth.

---

## 9. Evaluation (information for after a choice)

**Published protocols, as published:**
- Full-Duplex-Bench (notes/full-duplex-bench.md);
- VAP turn-shift evaluation (notes/vap-turn-taking.md);
- Seamless/MAGNet listener metrics (FD, P-FD) and the shuffled-partner Δ_User test (SYNTHESIS 21).

**Continual learning:**
- GEM's ACC, BWT and FWT over Seamless sessions in sequence (notes/lopez-paz-ranzato-2017-gem-metrics.md);
- the stability-gap protocol per night (notes/de-lange-2023-stability-gap.md).

**Long horizon:** sequential Seamless pairs and the improvised graph.

**Design-specific checks:**
- **Capture in human data:** after a large news event in one of his channels, does her response to his other channels drop in the next 300 ms beyond an unconstrained model?
- **Refinement latency:** coarse-then-fine reading of held faces.
- **Mood-congruent fill-in:** does it scale with lowered ρ?
- **Familiarity cost:** nats per tick with known versus new partners.
- **Localisation of growth:** splits are concentrated in the channels the partner uses.

**Ablations, with predictions written now (Principle 5):**

| Ablation | Predicted change |
|---|---|
| no budget (ρ = ∞) | no capture, no fatigue-dependent reading; mood colours perception equally at all reserves; the budget test (§2.3) fails |
| no water-filling (fixed equal rates per group) | channel dropout disappears; tired smiles stay full-face; Duchenne reading no longer depends on reserve |
| prior without f or usage | no mood-congruent fill-in; missing him has no perceptual effect |
| no splits (fixed population codebook) | no relationship-specific fine reading; S6 specificity is reduced to the usage tables only |
| meter = main path | imagined satiety: a deprived agent reads him warmer (G6 c fails) |
| no dead zone | seeking persists after satiation; exact zero fails |
| no reservoir | no tiring; company never rests her; ρ constant |

The M6 harness hosts z_t in its n_t slot.

---

## 10. What is open, with go/no-go checks and decision rules

### 10.1 Open parts

| # | Open | Check | Rule |
|---|---|---|---|
| G1 | Does the budget bind in a trained model? | Held-out Seamless at the deployed ρ: fraction of ticks with θ > θ₀; fraction with ≥ 1 group at exactly zero rate; held-out NLL of her next 2 s with ρ live against ρ = ∞ | Binding on 30–70 % of ticks and NLL better by ≥ 1 % relative → keep. Binding < 10 % → halve ρ_max and retrain once. Still no NLL gain → the rate limit is not supported by Seamless. Keep it as innate temperament only, recorded, or fall back (§10.2 (j)) |
| G2 | Is capture in human behaviour? | §9 capture test, person-clustered | Effect present (p < 0.01) → keep water-filling. Absent → replace by fixed per-group rate shares (keeps the budget, drops capture), recorded |
| G3 | Allocation and realisation mismatch | fraction of budget returned unspent by saturated groups | ≤ 20 % → keep. Above that → a second allocation pass over unsaturated groups (≈1.3× cost) |
| G4 | Codebook growth over months | 60 simulated nights on sequential Seamless pairs: splits localised to partner channels; K < K_max; archive BWT ≥ −2 %; probe NLL stable | Pass → keep. Splits everywhere or nowhere → recalibrate n_min and the β̄ weighting once. Fails again → freeze the population codebook, so learning is by usage and payloads only, recorded |
| G5 | Reading through her body costs accuracy | his next-signal prediction from her code against a direct encoder; Δ_User | Within 5 % → keep. Else add the residual e as an extra input to his prediction (not to her felt state) and record the cost |
| G6 | Bond structure | (a) pull lag ≤ 4 ticks after satiation, measured; (b) rate identity over 60 simulated days; (c) deprive and confirm the meter's outputs are unchanged bit for bit; (d) a present, quiet partner is not starved under the liveness setting | Any fail → stop and fix before any living |
| G7 | Are the regions affective? | CD1's five parts plus the budget test (§2.3) | Fail → the claim that emotion emerges in this code fails; report it |
| G8 | Does code length pick her own words? | On Seamless, her actual next utterance against 3 same-speaker distractors | Top-1 ≥ 30 % (chance 25 %, person-clustered CI) → keep. Else choose uniformly among drafts (Claude alone), recorded |
| G9 | M1 latency | p95 ≤ 20 ms per tick | Else K_max 32 → 16 fine per coarse, bisection 16 → 10 steps |
| G10 | Tiring timescales are not identifiable from 3–4-min sessions | within-session decline of her response richness in Seamless | Detectable → fit κ and τ_rec. Not detectable → keep them in an innate box, calibrated by living and the operator |
| G11 | Juvenile viability | Full-Duplex-Bench floor with the juvenile codebook | Below the floor → start at 8 fine per coarse |

### 10.2 Report 24 §7 as switches (honest effects)

- **(a) s_ans** (default 0.5).
  - 0: only unprompted warmth feeds. The instrument is strong at low rate, so most answers are identified.
  - 1: all identified answers count. The long-run ceiling is unchanged (rate identity); satiation comes faster after her bids.
- **(b) Liveness.**
  - Off: presence alone, so a recording of him feeds.
  - Floor (default): ×0.5 until the sequential test on K_j passes, with a per-person prior for known partners.
  - Strict: ×0 until it passes. It can starve a quiet partner through a mouth-only face (G6 d).
- **(c) One relationship changing her with everyone.**
  - Global (default): codewords born with him code everyone. He teaches her to see finer distinctions, and she sees them in others.
  - Scoped: codewords born from his frames carry an owner tag and enter priors only while he is present. With others she reads at the parent's resolution.
  - "Undo last night" exists in both.
- **(d) Stranger warmth** feeds h₀ at ρ_s ∈ {0, 0.25 (default), 1}. h_j is fed only by j.
- **(e) Hurt** (negative evidence only; it always enters her code and payloads, so it is felt).
  - None: no bond effect.
  - Leak: cold answers raise λ_j by ≤ ρ_e. **This raises the long-run intake ceiling.**
  - Set point (default): cold answers lower H\*_j for a day. She seeks more; the ceiling does not rise.
  - Vigilance (combinable with any of the above): n_t raises λ on his 𝒱-carrying dimensions with a half-life of hours, so she watches for coldness. It reads only, never intake.
- **(f) Anticipated lack while sated.**
  - Off (default): exact zero holds.
  - Bounded: a forecast of absence (clock, his past schedule) adds a prior tilt only, capped at half its in-deficit value. It never adds metric tilt, an inner source or bids. She is primed while sated; the pull is not zero.
- **(g) Complementing pairs.**
  - Default: his warmth counts by the meter, whatever their coupling.
  - Own-display check: it counts only if K_j shows his affiliative answers co-occur with hers. A pair that answers smiles with non-smiles then starves.
- **(h) Deployed temperament:** ρ_max, θ₀, κ, τ_rec, leaks and set points, from the population mean (default) or a chosen participant code. The operator's choice.
- **(i) Budget:** §7.5.
- **(j) Fallback:**
  - first, fixed per-group rates (G2);
  - then ρ = ∞, a plain soft code over her codebook with the meter and dead zones kept;
  - after that, the operator's order.
- **(k) Deletion.**
  - Archive exemplars carry episode ids and are removed exactly.
  - A codeword whose whole archive came from deleted episodes is merged back into its parent: an exact un-split.
  - Usage tables are recomputed from the remaining logs.
  - Adapter weights stay unless retrained from the checkpoint before the episode (switch: retrain / keep).

### 10.3 What it cannot express

- **What her body cannot make, she cannot read.** Expressions with no nearby codeword become distortion only, until a split grows one. A design choice, and a limit.
- Triads, touch and interoception beyond the motor body and the three inner groups.
- Propositional content beyond the words groups and the snippets.
- Sustained oscillation other than through transitions T.
- Hurt from absence alone (by design).
- Fast parallel reading of many channels at once when tired (by design).
- The bond's satiating channels are face, voice, gaze and words. Whether that is enough for humans is untested.

### 10.4 Differences from nearby earlier candidates (fact only)

| Candidate | What it does | Here |
|---|---|---|
| P8 and D3 | reverse water-filling as a nightly plasticity or consolidation budget over weights or singular values | water-filling allocates per-tick perception and production rate across body channels |
| A1 | uses an information bottleneck as a regulariser on a slow latent | the rate limit is a hard, live, state-dependent budget with exact zeros and a reported price |
| F4 and F7/C8 | read him by which of her acts would make his signal (F4), or by inverting him through her body (F7/C8) | he is read as a code in her own codebook under a rate limit, with an exact residual |
| E5 | uses mutual information for closeness | here information is the currency of reading; closeness is not defined by it; the instrument kernel is used for liveness only |
| VQ-VAE [mem] | fixed-temperature or hard codes | the code's temperature is set per group by a shared budget |
| rational inattention [mem: Sims 2003] | a rate-limited choice at one stage | here the same budget limits both perception and production, tires, and grows its codebook by living |
