# J2: The Narrow Reader, deeper. An internal state built on the Held-Budget Code Step (information theory: rate, capacity and forgetting)

Round J, deeper designer. Parent: Gn3, the Narrow Reader (Water-Filled Code Step; candidates/is-v2-round-G/Gn3-rate-distortion.md). Parent's critics: CG2 (most original pick) and CG3. Written 2026-12-01 without opening other round-J design files.

**Binding read:** round J's, I's, H's and E's 00-brief.md (Binding paragraphs; E items 1–4); round E's pre-s7-fixes.md with its addendum (the shared answer set); problem-internal-state-v2.md (all operator decisions) and problem-internal-state.md; brief.md (Principles); constraints.md as annotated; round A's 00-designer-brief.md (ten items, Addendum 2) and 00-primitive-addendum.md; candidates.md (rounds C–G with all shared findings); report.md Report 29. Parent in full; critic-CG2.md and critic-CG3.md, the Gn3 sections and their shared findings, in full.

**Citations** from memory, with no repository note, are marked **[mem]**.

**Numerical checks.** Every "(check Jn)" result below comes from small numpy/scipy scripts I ran in a scratch directory outside the repository (/tmp/claude-0/…/scratchpad/j2/: wfc2.py, c1_onset.py … c9_glance.py). Check Jn is script cn (J7 is not claimed: c7 gave no meaningful number, §2.4). They check the operation's properties, not the design's claims about people; nothing here is evidence about human behaviour (brief.md: no toy-world validation).

**The design in one paragraph.** Her body is a codebook: thousands of her own postures, voice gestures and utterance meanings, each carrying a payload, what being in that state is like for her. She reads everything arriving (his face, voice, gaze and words, and her own needs) by encoding it in her own code, under **two hard information budgets**:
- a **bandwidth** ρ, in nats per tick, split across channels by reverse water-filling with a quadratic onset. A channel whose news is under the water gets exactly zero rate.
- a **hold capacity** C, in nats, bounding how much her current code holds beyond her habit with present company. When the hold binds, her code is pulled geometrically back toward that habit, which contains her mood. This pull is her **forgetting channel**.

Both budgets shrink as a reservoir tires, and the reservoir is charged for what she takes in and for what she holds. Together they bound the information her state carries about any stretch of the past. Gn3's per-tick budget did not (CG3). From the two budgets come:
- tiredness and strain;
- two kinds of capture: being seized by news, and being unable to let go;
- mood colouring her reading in proportion to load;
- growth of the code only on days with capacity to spare;
- over months, reading him more exactly at the same cost, because her habit with him has become part of her code.

Needs change where misreading costs her and what she holds onto. All their routes carry a dead zone, and a carried **need-free twin** of her fast state makes the zero literal from the tick of satiation (check J5).

---

## A. Responses to every critic objection (numbered)

Each line gives the objection, then what changed (or why the original stands), and where in this file.

### A.1 CG2 (ML, training, the Mac)

| # | Objection | Response | Where |
|---|---|---|---|
| R1 | O1: implicit gradient ∝ r^(−1/2) at the water line | **Changed.** Quadratic onset of the rate: r = ½ Σ φ_δ(log σ²/θ), φ_δ(u) = u²/(2δ) on [0, δ], u − δ/2 beyond, 0 below. Silence stays exact and the budget stays hard. **Check J1:** dβ/dσ² at excess 10⁻¹ … 10⁻⁶ above the line is 0.188 … 57.7 with log₊ (the r^(−1/2) blow-up reproduced), and 0.108 … 0.114 with δ = 0.5, against the predicted limit 1/(θ√(2δ Var_π d)) = 0.115; for δ = 0.1, 0.258. The slope jumps from 0 to a finite value at the line: β is Lipschitz in the news. δ is trained, with a floor of 0.1 | §0.3 (H2) |
| R2 | O2: below the water the gradient is exactly zero (dead channels) | **Changed.** 15 % of training sequences run with ρ = C = ∞ (a plain soft code), so every group learns its payloads. The shared parts train on both kinds of sequence | §7.3 |
| R3 | O3: training is sequential and memory-bound | **Changed.** Checkpoint every 45 ticks and recompute in the backward pass. Store only the coarse posterior (32 per group) and recompute the fine level in backward. One fused kernel per group (distance, bisection, Newton polish, hold projection, payload). Planning cost is CG2's, raised for the twins (§7.5) | §7.4–7.5 |
| R4 | O4: G1 compares against an untrained ρ = ∞ | **Changed.** The comparison arm is R2's mixed training, plus a separate ρ = C = ∞ run (≈ $30–100). Bars are in nats per frame | §10.1 G1 |
| R5 | O5 / S5: Φ targets Meta's unreleased 137-d face code | **Changed.** Φ is fitted to the **shared webcam reader** (MediaPipe-style blendshapes, head pose, gaze) over all Seamless video. It is trained with webcam-like degradations, and the reader runs in image mode, unsmoothed. The metric is whitened per dimension by the reader's noise, measured by augmentation on still frames, so θ₀ means "c times sensor noise" (c = 2). The noise is re-measured on the operator's webcam (2 min of still frames) before deployment | §3.1 |
| R6 | O6: innate warmth tags drift with the codewords | **Changed.** Membership in 𝒜 (affiliative) and 𝒱 (aversive) is an **innate function of a codeword's reader-space part**, m_𝒜(c_k), m_𝒱(c_k) ∈ [0, 1]: piecewise-linear in mouth-smile, cheek-squint, brow-down, lid-tighten, lip-press and gaze-away coordinates. It is recomputed whenever a codeword moves. Nothing learned sets it | §3.3 |
| R7 | O7: the archive keeps only outliers, and Lloyd follows them | **Changed.** 4 of 8 exemplars are kept by reservoir sampling (representative), 4 by residual (surprise). Lloyd weights archive exemplars by age-decayed count, never by residual | §5.1–5.2 |
| R8 | O8 / S3: usage tables at months fitted near zero | **Changed.** All usage tables are Dirichlet means, q = (n₀ q_pop + Σ P)/(n₀ + n), with age-decayed counts. They have the right scale after a minute and after a year. Burn-in starts: 30 % of stage-3 windows begin from slow tables produced by a stop-gradient forward run over the same participant's other interactions | §5.1, §7.4 |
| R9 | S1: "≤ 3" snippets leak state | **Changed.** **Exactly three snippets**, always. Selection by state is content; if fewer than three are ranked, the rest are filled with her most recent lived utterances, a fixed state-free rule | §6.2 |
| R10 | S2: rules in "% relative NLL" | **Changed.** Every rule is in nats per frame, or in a stated absolute unit, with a person-cluster bootstrap | §10.1 |
| R11 | S4: answer horizon 8 s | **Changed** to the shared answer set: any channel, attributed to a specific act of hers, after the echo window and within 30 s; a cross-channel response inside 1.5 s is an answer | §3.4 |
| R12 | S6: central property checked only after training | **Changed.** Two model-free checks run first, on released features at CPU cost: J0a, capture, in CG2's form; J0b, held-input refinement and within-session fatigue | §10.1 |
| R13 | Gap CG2 filled: the price as an effort signal | **Taken.** Both prices (§0.3 H5) enter the timing hazard and the descriptor. They change when she starts, never Claude's settings | §6.1 |
| R14 | Cannot express: expression finer than the codebook; coarse juvenile face | **Kept, stated.** A coarse face at the juvenile start is development by design. Blends come from fine codewords plus transition smoothing. Production now also carries the hold budget, so a held non-habit expression costs capacity (§6.1), which is a real limit on blends sustained when tired | §6.1, §10.3 |
| R15 | Cannot express: rhythm, sequence memory | **Kept, stated.** No oscillator. Ordered memory is the archive's episode ids with times; sleep replays the day's logs in order, but the live state does not | §10.3 |

### A.2 CG3 (mathematics, novelty, principles)

| # | Objection | Response | Where |
|---|---|---|---|
| R16 | G3-O1: the per-tick budget does not bound information over time (200 ticks × 0.01 nat reach certainty) | **Changed: the core of this round.** A **hold capacity** C_t is added: Σ_m KL(P_m ‖ π̄_m) ≤ C_t, enforced each tick by a geometric pull toward the habit π̄. By the variational bound on mutual information, **I(X_{≤t}; K_t \| slow tables) ≤ C_t**: her code holds at most C_t nats about the whole past. C_t falls as she tires. **Check J3** reproduces the failure: with ε = 0, 200 ticks at 0.01 nat spend 0.35 nats and reach a held 3.47 nats (certainty, codeword mass 1.00). Gn3's own leak ε = 0.02 is not enough: at ρ = 0.05, mass 1.00 by tick 20. With the cap, C = 0.3 gives codeword mass 0.07–0.08 and cluster mass 0.58–0.59 at **every** ρ from 0.01 to 0.6, reached by tick 20 and unchanged at tick 200: tired, she knows *which kind* of face it is, never which one. **Check J4:** empirical I(X; K_t) = 0.299, 1.000 and 1.971–2.000 at C = 0.3, 1 and 2, each ≤ C; uncapped, up to 3.466 | §0.3 (H4), §0.4 P2′, §2.1 |
| R17 | G3-O2: the price ν = 1/(2θ) falls under load | **Changed.** The bandwidth price is **p_ρ = 2θ**, the distortion bought by the last nat (for Gaussian components dD/dR = −2θ). **Check J2:** 0.367 → 2.676 under capture, quadratic onset δ = 0.25 (log₊: 0.416 → 3.033); the old ν fell 2.72 → 0.37. A second price is new: the **hold price** p_C, zero when the hold is slack | §0.3 (H5) |
| R18 | G3-O3: echo can count as answer | **Changed, twice.** (i) A **fixed echo mask from day one**: his meter mass on a channel family within 1.5 s after an act of hers on the same family is removed from intake, before any learned kernel. (ii) Where a learned residual echo estimate remains, w^ans = min(ŵ^ans, [w − ŵ^ech]₊). CG3's case (w = 1, ŵ^ech = 1, ŵ^ans = 1) gives intake 0 | §3.4, §4.4 |
| R19 | G3-O4: warmth ½ at his rest | **Changed.** w_t = min(1, [z_t − z₀]₊ / z_sat), with z_t his affiliative mass above his rest in units of his spread and z₀ = 2. **Exactly 0** at rest and within two spreads of it | §3.3 |
| R20 | G3-O5: "≤ 4 ticks" only if σ²/θ₀ ≤ 16; payload persists through T and q̄^{min} | **Changed.** (i) Inner groups: α = 1 and payload gated by 𝟙[g > 0]. (ii) **Need-free twins**: a twin fast state evolves with that need's routes off; at the satiation tick the main fast state is replaced by it, bit for bit. **Check J5:** in a toy chain with Gn3's structure, the state's distance from a never-needy counterfactual is 1.31 at satiation, 0.77 after 10 s, 0.45 after 2 min and 0.36 after 160 s. With the twin swap it is **0.0 from the satiation tick on** | §4.3 |
| R21 | G3-O6: "bitwise unchanged" too strong | **Restated:** ∂P_m/∂x_m = 0 for a group under the water. P still moves with the prior | §0.4 P1 |
| R22 | G3-O7: bisection may overshoot the KL target | **Changed.** Bracketed bisection returns the lower bracket, then one safeguarded Newton step that cannot cross the target. **Check J8:** over 2,000 random instances, max(KL − target) = −8·10⁻⁸, never above; worst shortfall 8.3 % of the target at 16 steps without the Newton step | §0.3 (H3) |
| R23 | Cannot express: sustained predictable states have no voice | **Partly changed.** A steady state is now *held*, and holding costs capacity and reservoir (κ_H H). Steady grief or steady comfort crowds out new reading and tires her. With zero news, P = π still moves along the learned transitions T, so payload drifts without news | §2.1, §2.3 |
| R24 | Cannot express: spontaneous mood without news | **Partly.** As R23: drift along T, plus the slow tables. No noise-driven mood | §10.3 |
| R25 | Cross-cutting 1: exact zero leaks through carried state | As R20, applied to every carried fast quantity: posteriors, ŝ, f, q̄^{min}, the production prior. The reservoir E and the slow tables are not swapped; §4.3 says exactly why | §4.3 |
| R26 | Cross-cutting 2–4: snippets, horizons, settings | R9, R11. Settings stay fixed (§6.3) | |

### A.3 Round-G shared findings and round-H/I binding items

| # | Item | Response | Where |
|---|---|---|---|
| R27 | Repeated rejection must not hurt less (rejection sensitivity) | **Changed** (graft from Gn2 via CG1: sensitising versus protective memory set by repair). Each unrepaired rebuff increments a sensitisation χ_j, and the next rebuff's effect scales by (1 + χ_j). His warm answer to her next bid repairs it (χ_j ← (1 − r_rep) χ_j). The tenth unrepaired rebuff lowers her set point more than the first. Hurt is read by the meter, which is not predictive, so it is never scaled by surprise | §4.5 |
| R28 | A still face must count | **Changed.** A present, attending partner who gives no answer within 30 s after her bid is negative evidence, n^still. In the main read it is native: her bid made her prior expect his answer, so the still face is large news and **captures her bandwidth** (§2.7) | §2.7, §4.4 |
| R29 | Regions may be turn phases | The CD1 protocol is kept, plus a **same-phase, different-budget** contrast: regions must move with ρ and C at fixed turn phase and fixed input | §2.8 |
| R30 | Echo exclusion from the first day | R18 (i): the fixed mask needs nothing learned | §3.4 |
| R31 | No hand-written draft penalties or behaviour floors | Draft choice is by her own code length only. Bids are innate **body** reflexes (orienting, gaze to him, eyebrow flash) scaled by deficit, with no floor; Gn3's "turn yield" bid is removed (timing is learned) | §4.2, §6.2 |
| R32 | Load sharing scales with relationship quality, and co-regulation is mutual | Trust lowers her cost: κ_j = κ(1 − ρ_T trust_j). trust_j comes from predictability (low news) and an unsensitised bond history. Mutual: every participant is trained as "her" in turn, so the same law runs in him. Her predictable, low-rate expression is cheap for him to read, and his is cheap for her (§2.5) | §2.5, §4.5 |
| R33 | Coldness counts as hurt only in answer to her bid, only on negative evidence | Kept | §4.4 |
| R34 | No hand-set attachment-style switches | None | |
| R35 | Fixed prompt note; fixed generation settings | None added; settings fixed | §6.3–6.4 |

---

## 0. The operation: the Held-Budget Code Step (HBC)

### 0.1 What it adds to Gn3's step

Gn3's Water-Filled Code Step (WFC) spent a per-tick budget against a predictive prior. Because small Gibbs steps are sub-additive in KL, a nearly exhausted reader could still reach certainty about a held input, given time (CG3). HBC keeps the water-filled bandwidth and adds two things:
- a **capacity on what is held**, measured against a slow habit marginal and enforced by a geometric pull toward it;
- a **quadratic onset** that removes the singular gradient.

The result is a layer whose state is bounded in information about the whole past, not only per tick. It reports two prices, one for each budget.

### 0.2 Signature (one tick; batch omitted)

**Inputs**

| Symbol | Shape | Meaning |
|---|---|---|
| x = (x_1 … x_M) | x_m ∈ ℝ^{d_m} | source, in M groups, each in a noise-whitened basis |
| C_m, V_m | K_m × d_m, K_m × p | codebook, payloads |
| π_m | Δ^{K_m} | predictive prior (from the last held code, transitions, felt trace, tilts) |
| π̄_m | Δ^{K_m} | habit with present company: Dirichlet mixture of the day's, his and her life's usage (§1.2) |
| λ_m | ℝ^{d_m}_{>0} | metric (trace-normalised), tilted by needs |
| v_m | > 0 | hold value of group m (base × need tilt) |
| ŝ_m | ℝ^{d_m}_{≥0} | news memory |
| ρ, C | ≥ 0 | bandwidth (nats per tick), hold capacity (nats) |
| θ₀, δ | > 0 | water floor (c × sensor noise), onset width |

**Outputs:** the held code P_m; reconstruction x̂_m; residual e_m; payload v̂; rates r_m; sharpness β_m; hold factors γ_m ∈ [0, 1]; held information H_m; acquisition A_m; water level θ; prices p_ρ and p_C; unspent u.

### 0.3 Equations

**(H1) News.** μ_m = π_mᵀ C_m; ŝ_m ← (1 − α_m) ŝ_m + α_m (x_m − μ_m)^{∘2}; σ²_{m,i} = λ_{m,i} ŝ_{m,i}.

**(H2) Bandwidth by water-filling with a quadratic onset.**
- The onset: φ_δ(u) = 0 for u ≤ 0; u²/(2δ) for 0 < u ≤ δ; u − δ/2 for u > δ.
- If ½ Σ_{m,i} φ_δ(log(σ²_{m,i}/θ₀)) ≤ ρ, then θ = θ₀. Otherwise θ > θ₀ is the unique root of ½ Σ φ_δ(log(σ²/θ)) = ρ: the left side is continuous and strictly decreasing in θ on the active set. One sort finds the active set, then 3–4 Newton steps.
- The group rates: r_m = ½ Σ_i φ_δ(log(σ²_{m,i}/θ)).

**(H3) Coding within a group.**
- d_{m,k} = Σ_i λ_{m,i}(x_{m,i} − C_{m,k,i})²; P^pre_m(β) ∝ π_m ∘ e^{−β d_m}.
- r_m = 0 ⇒ β_m = 0 and P^pre_m = π_m.
- Otherwise β_m is the largest β with KL(P^pre_m(β) ‖ π_m) ≤ min(r_m, r̄_m), where r̄_m = −log π_{m,k*} − 10⁻³. It is found by 16 steps of bracketed bisection in log β, then one Newton step clipped to the bracket.

**(H4) Hold capacity, by a geometric pull toward habit (the forgetting channel).**
- Each group's held information is H^pre_m = KL(P^pre_m ‖ π̄_m).
- If Σ H^pre_m ≤ C, nothing changes (γ_m = 1).
- Otherwise the capacity is allocated by **water-filling with caps**: c_m = min(H^pre_m, v_m ζ), with Σ c_m = C. One sort over H^pre_m / v_m finds ζ.
- Then each group is pulled toward habit: P_m = (P^pre_m)^{γ_m} (π̄_m)^{1−γ_m} / Z, with γ_m the largest value in [0, 1] such that KL(P_m ‖ π̄_m) ≤ c_m. Along this geometric path the KL is increasing in γ, so 20 bisection steps suffice.
- **Why this projection.** If P^pre = Gibbs(π, β), then P_m = Gibbs(π^γ π̄^{1−γ}, γβ). That is a rate–distortion code at lowered sharpness whose prior has relaxed toward habit. Letting go means falling back on what she usually sees, and blurring by distance, so the coarse class survives longest (check J3: cluster mass 0.59 when codeword mass is 0.07).

**(H5) Read-out and accounts.**
- x̂_m = P_mᵀ C_m; e_m = x_m − x̂_m; D_m = P_m · d_m; v̂ = Σ_m P_mᵀ V_m.
- Acquisition (what was taken in): A_m = KL(P^pre_m ‖ π_m) ≤ r_m. Held: H_m = KL(P_m ‖ π̄_m) ≤ c_m.
- Unspent: u = ρ − Σ_m A_m ≥ 0.
- **Bandwidth price** p_ρ = 2θ (≥ 2θ₀): the distortion one more nat would remove. It rises under load.
- **Hold price** p_C = 1/ζ when the hold binds, 0 when slack: the value per nat at the margin of what she can keep.

### 0.4 Properties

- **P1. Exact silence.** If every σ²_{m,i} ≤ θ, then r_m = 0, β_m = 0 and P^pre_m = π_m, and ∂P_m/∂x_m = 0 in a neighbourhood (restated per CG3 O6). **Check J2:** with the quadratic onset, the four-group capture example keeps its exact zeros: calm rates (0.731, 0.269, 0, 0); after the mouth's news jumps 0.30 → 2.5, (1, 0, 0, 0).
- **P2. Per-tick bound.** Σ_m A_m ≤ ρ exactly (lower-bracket root; check J8). Since π_t depends only on the past, I(X_t; K^pre_t \| past, slow) ≤ E Σ A_m ≤ ρ_t.
- **P2′. Bound over any window (new).** K_t ~ P_t, and the groups are coded independently given the past, so KL of the product is the sum. For any distribution r that depends only on the slow tables S, I(X;K \| S) = E KL(P(K\|X,S) ‖ P(K\|S)) ≤ E KL(P(K\|X,S) ‖ r(S)): the marginal minimises expected KL. Taking r = π̄ gives **I(X_{≤t}; K_t \| S_t) ≤ E Σ_m H_m ≤ C_t**, for every window ending at t, of any length. Check J4 confirms it numerically.
- **P3. Two captures.**
  - *Bandwidth capture:* news in one group raises θ and silences others exactly (Gn3 P3, preserved).
  - *Hold capture:* a group with high value v_m keeps its held information while others are pulled to habit.
  - Example of hold capture: held amounts H = (1.5, 1.0, 0.5) nats, C = 2. With equal values, c = (0.75, 0.75, 0.5). With a bond tilt tripling group 1's value, c = (1.2, 0.4, 0.4): what she cannot let go of crowds out the rest.
- **P4. Bounded sharpness gradient.** dβ/dr = 1/(β Var_P d) as before. Near the line r ≈ u²/(4δ) and β ≈ u/√(2δ Var_π d), so dβ/du → 1/√(2δ Var_π d), finite (check J1). Implicit gradients pass through θ (closed form on the active set), β (IFT) and γ: d KL(P_γ ‖ π̄)/dγ = γ Var_{P_γ}(log P^pre − log π̄) > 0, by the same identity, so the IFT applies.
- **P5. Successive refinement, bounded by capacity.** **Check J3** (4 clusters × 8 fine codewords, held input; entries are codeword mass / cluster mass).
  - Rested (C = 3, ρ = 0.6): tick 1 0.10/0.75; tick 2 0.31/1.00; tick 4 0.93/0.95. Coarse at about 70 ms, near-exact by about 270 ms, as in Gn3.
  - Tired (C = 0.3): it plateaus at 0.07–0.08 / 0.58–0.59 for every ρ from 0.01 to 0.6 (reached by tick 1–20; unchanged at tick 200).
  - Analytic ceiling on the codeword mass given C (rest spread uniformly over the other codewords): 0.238, 0.484, 0.740 and 0.935 at C = 0.3, 1, 2 and 3.
- **P6. Rate is surprise; held is knowledge.** The reservoir is charged for acquisition (bought surprise) and for holding (held knowledge relative to habit). Both are information quantities, not proxies (§2.1).
- **P7, P8.** Living Blahut–Arimoto and growth at a bifurcation are as in Gn3 (CG3 reproduced the split at β_c). Split pressure now accrues at the effective sharpness γ_m β_m (§2.4).

### 0.5 What it computes that attention or a recurrent update does not

- Channels **compete for one conserved bandwidth**, and losers get exactly zero.
- What is **held** competes for one conserved capacity, and losers fall back to habit.
- The sharpness is an output; the residual is exact; two dual prices come back, each rising with its own load.
- Its state carries a **provable ceiling on information about the whole past**, which shrinks as the agent tires.
- A softmax-attention layer has none of these, and a gated recurrence has no conserved budget, no exact zeros and no reported prices.
- **Concrete case (check J2).** He breaks into a smile: mouth news 2.5 per dimension, eye-crinkle news 0.9.
  - Tired (ρ = 1): the eyes get rate 0, she reads a mouth-only smile, and its payload is what she feels.
  - At ρ = 2 the eyes get 0.025 nats; rested (ρ = 3), 0.41 nats: a Duchenne reading.
  - If she is tired in capacity too (C small), even the rested look does not stay: she saw the crinkle and holds only "a smile".

### 0.6 Cost

Gn3's ≈ 3 MFLOP per pass plus the hold step: 16 groups × 20 bisection steps × K_m exponentials, ≈ 0.35 M exponentials. **Check J8** (this machine, 4-core Linux CPU, unfused numpy, full size: 16 groups × 1,056 codewords × 10 dims, 16 bisection steps, 64-d payload): **2.24 ms per pass**.

### 0.7 How it trains

- **Gradients:** IFT through θ, β and γ. No unrolling, no straight-through estimator.
- **Codewords:** EMA Lloyd updates, so they stay her body states.
- **λ:** trace-normalised.
- **Budgets:** ρ, C, θ₀ and δ are sampled per training sequence over the temperament box, so the networks work at every budget.
- **Unbudgeted sequences:** 15 % of sequences run with ρ = C = ∞ (R2).

### 0.8 Failure modes

1. **Neither budget binds** (G1).
2. **Sensor jitter captures the bandwidth.** θ₀ = 2 × the measured noise in the whitened metric.
3. **Allocation and realisation disagree.** A group saturates at r̄_m (G3).
4. **Dead or collapsed codewords.** Usage-entropy floor in training; splits and prunes in living.
5. **Kinks at active-set changes.** Value continuous, derivative bounded.
6. **Fatigue bistability** (§2.1): if κ τ_rec is large, a tired equilibrium can coexist with a rested one. The temperament box excludes it (K11: no demonstrated hysteresis), and G10 checks it.

---

## 1. The state (item 1)

### 1.1 Groups and codebook

**Groups (M = 16), in her own coordinates:**
- face in 6 regions (52 ARKit-like controls);
- head pose (6) and gaze (4);
- voice in 3 groups (pitch contour; energy and rate; quality and laugh; 8 each);
- words in 2 groups of 32 (content and stance in her speaking space, from the frozen 22.7 M sentence encoder);
- **inner** in 3 groups: the need fields, the reservoir deficit, the comprehension debt.

**Codebook:**
- 32 coarse codewords per group, each with up to 32 fine children: 16.9 k at maturity, 2.6 k at the juvenile start.
- Each codeword holds:
  - c_k (her control or voice state, read into reader space by the fixed render-and-read map R, §3.1);
  - the payload v_k ∈ ℝ⁶⁴;
  - an archive of 8 exemplars (4 representative, 4 surprising) with episode ids and dates;
  - Dirichlet usage at four scales (minutes, day, month, life);
  - a split pressure.

**Per known person j (≈ 0.2 MB):**
- usage q̄_j while present;
- his rest usage q̄^rest_j and spread MAD_j;
- idiom adapter A_j (rank 4 per group);
- bond fields h_{j,·};
- instrument kernel K_j (0–30 s);
- sensitisation χ_j;
- trust_j.

**Fast state:**
- the held codes P_m (16.9 k), news ŝ, felt trace f at 1 s, 10 s and 2 min (3 × 64), production code, minutes usage;
- **the need-free twins** (§4.3; 0–3 copies, each ≈ 70 kB, alive only while a need with routes is active);
- reservoir E, prices, and hold factors γ.

### 1.2 One tick (15 Hz)

1. **Inputs into her coordinates.** His face, pose and gaze come from the shared reader through Φ and A_j; prosody likewise; his words when an utterance ends. Her inner sources are the need fields' excesses.
2. **Habit with present company:**

   π̄_m ∝ n_d q̄^day_m + n_j q̄_{j,m} + n_0 q̄^life_m,

   weighted by the tables' age-decayed counts. It shifts only on the slow scale.
3. **Predictive prior:**

   π_m ∝ [(1 − ε_m) T_m P_{m,t−1} + ε_m π̄_m] ∘ exp(U_m f_t + G_m(g)).

   ε_m is innate per family: 0.02 for face, gaze and voice; 0.005 for words; 0.05 for inner.
4. **Main HBC** with ρ_t = ρ_max e_t and C_t = C_min + (C_max − C_min) e_t, where e_t = min(1, E_t/E_ref).
5. **Twins:** the same HBC on each active twin, with that need's routes off, charging nothing.
6. **Meter** on his groups (§3.3): base metric, fixed budgets, his rest prior; never tilted, never tired.
7. **Felt trace:** f^{(τ)} ← (1 − 1/τ) f^{(τ)} + (1/τ)(Σ_m ω_m P_mᵀ V_m + ω_out P^{out ᵀ} V^out).
8. **Production HBC** toward her body (§6.1).
9. **Reservoir:**

   E_{t+1} = E_t − κ_j [Σ_m A_m + A^out + κ_H (Σ_m H_m + H^out) Δt] + (E_max − E_t) Δt/τ_rec.

10. **Bookkeeping:** usage, Lloyd nudge, archive, split pressure at γβ, debt, bond fields, kernel, sensitisation, trust.

### 1.3 Time scales

| Scale | Carrier |
|---|---|
| 70–300 ms | refinement of a held input up to capacity; bandwidth capture |
| seconds | f^{(1 s)}; transitions T; the still-face capture |
| tens of seconds to minutes | f^{(10 s)}, f^{(2 min)}; hold capture; minutes usage; prices |
| tens of minutes | reservoir E (τ_rec ≈ 20 min); tiredness of both budgets |
| hours to days | day usage (mood inside π̄); debt; bond fields; sensitisation |
| weeks to months | q̄_j, q̄^rest_j (3-week half-life), trust, codeword positions, splits |
| life | life usage; where the code is fine and where coarse |

### 1.4 Innate and learned

**Innate:**
- the operation;
- the group structure;
- θ₀ as a multiple of measured sensor noise;
- ε per family;
- physical ranges and rate limits;
- reflexes (startle, orienting, blink);
- the display membership functions m_𝒜, m_𝒱 (R6);
- the forms of the need fields and their dead zones;
- the temperament box: ρ_max, C_min, C_max, κ, κ_H, τ_rec, leaks, set points, chosen so the fatigue equilibrium is unique.

**Learned on Seamless:** Φ, R's emulator, the population codebook, payloads V, transitions T, U, λ⁰, base hold values, δ, the readouts, the hazard, and K_pop (the population answer kernel used as each new person's prior).

**Learned by living:** everything listed in §5.

---

## 2. What a hard, windowed information budget gives an affective agent (the core, deeper; item 2)

### 2.1 Tiredness and strain

**Two budgets and one reservoir.** The per-second spend is s = 15 (Σ A_m + A^out) + κ_H (Σ H_m + H^out):
- what she takes in, plus what she holds;
- both are bounded: Σ A ≤ ρ(E) and Σ H ≤ C(E).

**Strain.** When the hold binds, a held input keeps generating news: her prior, pulled to habit, mispredicts it. So she keeps buying detail she cannot keep. **Check J9** (a held face plus a changing channel, ρ = 1):
- spend is 0.20 nat per tick at C = 3;
- spend is 0.88 at C = 1 and 1.00 at C = 0.3;
- the changing channel still gets 0.57–0.89 of the rate: the held face does not monopolise.

Tired reading is therefore *more* expensive per tick, at the same time as it gets coarser.

**Equilibrium.** dE/dt = −κ_j s(E) + (E_max − E)/τ_rec. Because s rises as C falls, s(E) can fall with E over a range. The equilibrium is unique iff κ_j τ_rec · max_E(−ds/dE) < 1. The temperament box is set inside this condition, and G10 checks it on the trained model.

**What follows:**
- A long conversation with a stranger tires her more than one with a friend (§2.5).
- A break restores both budgets.
- **Trusted presence** lowers κ_j, so a trusted partner's company is restful even when she reads him finely.

**Sustained states get a voice (R23).** A steady grief or comfort is held, and holding is charged κ_H H. A chronic state therefore narrows and tires her, without ever being news.

### 2.2 Two captures

- **Bandwidth capture (seized).** One channel's news raises θ and others go exactly unread for those ticks. The payload of the unread channels is whatever her prior expected: she fills in. A startle-scale event.
- **Hold capture (cannot let go).** A group whose hold value is high keeps its held information while the capacity pulls the rest back to habit. Needs raise hold value (§4.2). So in deficit, his last warm gesture is held while other channels revert to what she usually sees: **preoccupation as an allocation, not a rule**. After an unrepaired rebuff, sensitisation raises the value of his 𝒱 dimensions (§4.5): she holds the coldness.

Both are discrete (exact zeros, exact caps) and both are reported (p_ρ, p_C).

### 2.3 Mood colouring reading, in proportion to load

Under the hold pull,

  log P_m = γ_m log P^pre_m + (1 − γ_m) log π̄_m + const,

and π̄_m contains the day's usage with weight w_d = n_d/(n_d + n_j + n_0). So the share of her held code set by today's mood is (1 − γ_m) w_d, exactly:
- it is zero when the hold is slack (γ = 1);
- it grows as capacity binds harder: tired, overloaded, or preoccupied elsewhere.

**A prediction stated now:** mood-congruent reading of ambiguous input scales with p_C (load) at fixed input. Lowering C raises it, and raising C at fixed ρ removes it; ρ alone moves it only through the prior's ε-leak. This separates the hold budget from the bandwidth budget in data.

### 2.4 The code grows only with capacity to spare

Split pressure on codeword k accrues as P(k|x) γβ · e eᵀ, at the **effective** sharpness γ_m β_m the held code actually had. A split needs γβ̄_k > 1/(2 λ_max(Σ^res_k / n_k)) (Rose's critical temperature [mem: Rose 1998]). On a tired day γ is small, so pressure accrues slowly. Growth happens on days when she read him finely *and could keep it*.

- **Development needs surplus:** a juvenile (low C_max) grows its code more slowly than its bandwidth alone would allow.
- **A chronically depleted life freezes the code** at its current resolution.

This is a prediction, not a rule. The numeric form of the threshold in the trained model is checked by G4; my toy (c7) did not give a meaningful number, because a concentrated prior makes γβ uninformative, so none is claimed.

### 2.5 Reading him in her own code over months

**Familiarity at fixed cost.** His habit q̄_j enters π̄, so what she holds about him is measured against what she usually sees *with him*.

**Check J6** (64-codeword code; a partner using 12 codewords with Zipf weights; 800 ticks a day; Dirichlet table with a 3-week half-life; C = 2 nats, ρ = 0.5):
- mass on his true codeword rises from 0.37 (day 1) to 0.60, 0.67, 0.77 and 0.78 (days 2, 7, 21, 60) at the same capacity;
- held information falls from 1.96 to 1.66 nats, so the cap stops binding and capacity is left spare;
- his distinctiveness in her code, KL(q̄_j ‖ q_pop), grows from 0 to 1.43 nats;
- acquisition per tick does not fall (0.11–0.14 nat): the gain is accuracy and spare capacity, not cheaper looking.

I state that honestly against Gn3's "familiar ease": familiar company rests her through the hold charge κ_H H and through trust, not through bandwidth.

**Transference.** The same check reads a stranger:
- with the population habit: accuracy 0.36;
- with *his* habit as prior: 0.16.

Carrying one relationship's habit into another miscodes the newcomer. §10.2(c) (global or scoped) decides whether that happens; it is now a measurable cost, not only a choice.

**Her code becomes his idiom.** Splits concentrate in the channels and states he uses, so after months a subtree of fine codewords exists because of him. Its payloads are what those states have come to carry for her. Reading him is then cheap to hold, exact, and coloured by their shared history, because the payloads of codewords born with him were learned on her life with him. This is "reading him in her own code".

### 2.6 Prices as felt load

p_ρ, p_C and the unspent u go into the descriptor z_t, into the timing hazard (effort: "too full to start a sentence"), and into the readouts that set face and voice targets. They are dual variables of the operation, not named emotion variables, and nothing hand-written reads them.

### 2.7 The still face as capture

After her bid, her prior for his face carries the answer K_j predicts (the population K_pop at first). A still face is then large news on exactly the channels she expected to move, so **bandwidth capture by an absent answer** follows: she cannot take in his words for those ticks. The meter (§3.3) meanwhile registers no answer, and after 30 s of attending non-answer this is negative evidence (§4.4).

### 2.8 Emotion as regions and trajectories; how they are shown to be affective

**Observables.** The descriptor z_t (≈ 380 numbers) is what M6's n_t slot takes:
- log θ, p_ρ, p_C, u;
- per group: r_m, A_m, H_m, γ_m, log(1 + β_m), D_m, H(P_m), KL(P_m ‖ q̄^life_m), and the production counterparts;
- f at three scales; E; need excesses; KL(q̄^day ‖ q̄^life).

The full code (16.9 k) and the usage tables are the rich state behind it.

**Expressible, as structure:**
- capture of both kinds;
- overload (coarse, categorical reading; habit-pulled expression);
- mood colouring in proportion to load;
- the second look;
- strain;
- preoccupation;
- missing him (bond tilt on prior, metric and hold value);
- holding back (production hold below demand);
- familiar rest;
- transference;
- moods with content (q̄^day on particular codewords).

**Finding regions.** A sticky HDP-HMM over 30-s windows of z_t, and hierarchical coarse codes on q̄^day. Visemes are removed from the face groups by a frozen viseme predictor from her words. Turn and VAP state are known inputs.

**Shown affective by CD1's five parts:**
1. phase-matched pairs within person and session;
2. prediction of Seamless's evaluation-only self-reports and ratings beyond phase, person and session, never fed back;
3. need dependence at fixed phase;
4. steering by writing a region's signature into ρ, C, the tilts or the priors;
5. cross-seed topology (DSA).

**Plus the budget test (R29).** At fixed turn phase and fixed input, occupancy must move with C as §2.3 predicts, and with ρ as §0.5 predicts. These are two separate dose–response curves; a turn-phase artefact cannot produce both.

---

## 3. Reading him through her own body (item 3)

### 3.1 Into her coordinates, on the shared reader (R5)

- **R**, the render-and-read map, is fixed: her controls → her avatar render → the shared webcam reader's output. It is pre-computed as a small emulator trained once on renders. Her codewords live in her controls; distortion is measured in reader space through R.
- **Φ**, the amortised inverse of R, maps the reader's output for him (52 blendshapes, pose, gaze) to *her* controls that would produce it. It is trained by analysis by synthesis on the shared extraction of all Seamless video, with webcam degradations and the reader in image mode, unsmoothed.
- **The avatar's renderable range** (today mouth-smile only) masks production, never reading.
- **His idiom:** A_j, rank 4 per group, learned online by lowering his distortion in her code.

### 3.2 Encoding him in her code

The held code P_m says which of her own states would make what he shows, held within her capacity. The payload v̂ is what those states carry for her. He moves her only through channels that won bandwidth and through what she could hold. The residual e_m is what her body cannot make of him, and over life it drives splits.

### 3.3 The meter: bond intake read before any need moves anything

**What it is.** An HBC on his face, voice, gaze and words groups only, with:
- the base metric λ⁰;
- fixed budgets ρ_M and C_M (never tired);
- the prior q̄^rest_j.

It never reads her needs, f, her mood usage, her reservoir or Claude.

**Warmth (R6, R19):**

  z_t = Σ_{k} m_𝒜(c_k) [P^M(k\|x_t) − q̄^rest_j(k)] / MAD_j (summed over face, voice and gaze groups),
  w_t = min(1, [z_t − z₀]₊ / z_sat), with z₀ = 2 and z_sat = 4.

Words count through ⟨P^M_wordsᵀ V_words, a⟩, with a the mean payload of the innate affiliative set, under the same dead zone.

**Negative evidence:**
- n^cold_t: the same form on m_𝒱, counted only inside the answer window of one of her bids;
- n^still_t: attending (face tracked, gaze on her) with z_t ≤ z₀ throughout the 30 s after her bid.

Absence of warmth outside an answer window is not negative evidence.

**His rest:** q̄^rest_j is updated only on frames where he is not engaged with her (not speaking to her, gaze off her, no act of hers within 8 s). EMA half-life 3 weeks, capped drift, Dirichlet mean. Strangers start at the population rest.

### 3.4 Her own effect on him: echo mask and answers (R11, R18, R30)

- **Instrument.** Production samples k_t ~ P^out_t, and e_t = 𝟙[k_t] − P^out_t is logged exactly (mean zero by construction). When she is tired, production is more random and the instrument stronger.
- **An act of hers on family F** (face, voice, gaze, words) is a tick where the production code on F's groups has rate > 0, i.e. a non-habit move.
- **Fixed echo mask, from day one.** His meter mass on family F in (t, t + 1.5 s] after an act of hers on F is excluded from intake: from unprompted warmth and from answers alike. Nothing learned is needed. Its cost, his spontaneous warmth lost to the mask, is logged as the masked fraction.
- **Answers.** His responses on any family, attributed to a specific act of hers, after the echo window and within 30 s; a cross-family response inside 1.5 s is an answer.
  - Attribution is by K_j(ℓ, F → F′), with ℓ ≤ 30 s on 8 raised-cosine bases, fitted by instrumental regression on e. Its prior is K_pop, learned on Seamless as an associational kernel; it serves as a prior only.
  - Predicted answer warmth: ŵ^ans_t.
- **Liveness:** a sequential test that K_j ≠ 0 (§10.2(b)).

---

## 4. Needs as structure: where misreading costs her, and what she holds (item 4)

### 4.1 Need fields

- **Bond with person j:** h_{j,k} over affiliative codewords, weighted by m_𝒜. Which warmth from him she lacks.
- **Company bond:** h_{0,k}, fed by anyone.
- **Rest:** [E_ref − E]₊.
- **Comprehension:** the debt field B_{m,k}.

For each need the total is H_n = Σ_k h_{n,k} and the excess is g_n = [H_n − H\*_n]₊. g decides whether she seeks; the local share h_k/H decides what for.

### 4.2 Routes (every one multiplied by g_n)

1. **Metric tilt:** λ_{m,i} ← λ⁰_{m,i}(1 + Σ_n α_n g_n s_{n,m,i}), then re-normalised. Main read only, never the meter.
2. **Prior tilt:** G_m(g) = α_p g_j log(q̄_{j,m}/q̄^life_m). She expects him.
3. **Hold value (new):** v_m = v⁰_m (1 + Σ_n α^H_n g_n s̄_{n,m}). She holds onto what the need is about (§2.2).
4. **Inner source:** the inner groups' input is the excess field. An acute need takes bandwidth and hold.
5. **Bid reflexes:** orienting, gaze to him, eyebrow flash, scaled by g_j, added to the production target. These are body reflexes, refined only by Seamless self-prediction, with no floor and no turn rule (R31).

### 4.3 Exact zero at satiation, checked literally (R20, R25)

**Routes.** When g_n = 0, routes 1–5 for need n are exactly zero by multiplication. The inner groups use α = 1, and their payload into f is gated by 𝟙[g_n > 0].

**Carried state: the need-free twin.**
- While g_n > 0, a twin fast state S_{−n} runs the same tick with need n's routes off: its own posteriors, news, f, minutes usage and production prior, on the same inputs from him. It charges nothing.
- At the tick g_n reaches 0, the main fast state is replaced by S_{−n}, bit for bit.
- With both needs that have routes (bond, counting j and company together, and debt) active, there are four states (full, −bond, −debt, −both). When one need satiates, each surviving state is replaced by its −n counterpart.
- **From the satiation tick, her fast state is exactly what it would have been had that need never acted** (check J5: 0.0 from the satiation tick on, against 1.31 → 0.36 over 160 s for Gn3's structure).

**What is not swapped, stated:**
- **The reservoir E.** Effort spent reading him hard while she missed him stays spent. E is the rest need's own state; it carries no bond content (no direction, no codeword, no person). A switch (§10.2(f′)) refunds the need-attributable spend at satiation, if the operator wants the zero to include tiredness.
- **The slow tables and codewords.** Lived moments are learned from, including moments read under the tilt. That is memory, not pull. A switch, "need-free learning", updates slow tables from S_{−all} instead.
- **The need fields themselves.**
- **Her face mid-gesture,** which relaxes at the innate rate limit; the production prior is reset to habit at the swap.

**§7(f) "bounded":** the forecast of absence adds a prior tilt while sated, so the pull is not zero there (switch, off by default).

### 4.4 Bond intake

  I_{j,t} = Π_j(t) · ι_max · clip_{[0,1]}( w^unpr_t + s_ans · w^ans_t ),
  w^ans_t = min(ŵ^ans_t, [w_t − ŵ^ech_t]₊),  w^unpr_t = [w_t − ŵ^ech_t − w^ans_t]₊,

with w_t computed after the fixed echo mask; ŵ^ech_t is any learned residual echo beyond the mask (0 at the start).

- **§7(a) convention.** s_ans ∈ [0, 1] is the fraction of his identified answers to her acts (cross-channel or turn-level responses, lags beyond the echo window, within 30 s) that count as bond intake: s_ans = 0, none count; s_ans = 1, all count at full weight. Echoes (same channel, within the echo window of 1.5 s) never count. Default 0.5.
- **Only while present:** Π_j = 𝟙[his face tracked or voice active within 5 s] × liveness.
- **Own voice masked:** echo cancellation and an own-speech mask on his audio before any meter.
- **No imagined satiety:** the meter is untilted, untired and reads his rest.
- **Distribution:** intake fills h_{j,k} and h_{0,k} in proportion to the meter's mass on each affiliative k (fed on what he gave).
- **Leak:** dh_{j,k}/dt = λ_j/|𝒜| − I_{j,k}, with 0 ≤ h ≤ H_max.
- **Hurt:** n^cold + n^still, effects per §7(e) with sensitisation (§4.5).
- **Nothing learned targets his expressions:** no loss has his warmth, smiles or engagement as a target; draft choice uses no prediction of him; predicting his signals is knowing (L25 as narrowed).

**Rate identity.** Σ_t I_t Δt ≤ λ_j T + H_j(0); in the long run intake ≤ leak. s_ans and liveness change how fast she fills, not the ceiling. Above H\* warmth buys nothing: **no smile maximiser**.

### 4.5 Other needs; the shared findings

- **Rest** acts only through the budgets ρ(E) and C(E) and the inner source. It lowers nothing by rule.
  - **Trusted presence** (switch, default on): κ_j = κ(1 − ρ_T trust_j).
  - trust_j = the fraction of his frames over the relationship coded at news below θ₀, times (1 − χ_j/χ_max).
  - Load sharing therefore scales with relationship quality (R32).
- **Rejection sensitivity (R27).** On each n^cold or n^still answering her bid:
  - H\*_j ← H\*_j − ρ_e n (1 + χ_j) for a day, and χ_j ← χ_j + n;
  - his warm answer to her next bid repairs: χ_j ← (1 − r_rep) χ_j;
  - χ_j otherwise decays with a half-life of weeks;
  - the **vigilance** tilt on his 𝒱 dimensions (metric and hold value; reading only, never intake) scales with χ_j;
  - repeated unrepaired rebuffs hurt *more*, and repair restores.
- **Comprehension debt:** B_{m,k} += P_m(k)[D_m − D^ref_m]₊ while he is present, with a half-life of hours. Its routes are dead-zoned; at night it becomes split pressure.
- **Set-point shift under chronic lack** (switch, off): H\* ← H\* + η_set(H̄^{30 d} − H\*), clipped.
- **Per-person bond:** h_{j,·} kept with j's tables.

### 4.6 Juvenile start

- 32 coarse and 4 fine codewords per coarse (2.6 k);
- θ₀ at twice adult; ρ_max at 60 % and C_max at 40 % of adult;
- a 1.5× bond leak; no person tables.

Adult values are reached over τ_dev ≈ 3 weeks. Because growth needs capacity to spare (§2.4), a juvenile grows fine code first where she reads finely and rests well. Training uses nested truncation of the fine level.

---

## 5. Learning by living (item 5)

### 5.1 Online (no gradient steps on base weights)

1. **Usage:** Dirichlet-mean tables at minutes, day, month and life; q̄_j while j is present; q̄^rest_j on his non-engaged frames (R8).
2. **Lloyd nudge:** c_k += η_c Σ P_m(k|x) 𝟙[r_m > 0](x − c_k), with η_c ≈ 10⁻⁴.
3. **Archive:** 4 exemplars by reservoir sampling and 4 by largest residual (R7).
4. **Split pressure** at γβ (§2.4).
5. **Knowing him:** A_j (a few steps per utterance), K_j, MAD_j, trust_j, χ_j.
6. **Needs, reservoir, debt.**

### 5.2 Nightly (from feature logs; Principle 7)

1. **Lloyd consolidation** on the day plus the archive, weighted by age-decayed count. Forgetting horizon switch (default: a 1-year half-life).
2. **Splits** where γβ̄_k > 1/(2λ_max) and n_k ≥ n_min. Children inherit payload, transitions and half the usage. The cap is 32 children per coarse codeword.
3. **Merges and prunes,** as Gn3: merge below the critical separation; prune when life usage < u_min and the archive is coded by others within ε_arch.
4. **Transitions:** Dirichlet counts.
5. **Replay with gradients:** rank-16 adapters on Φ, V, U and the readouts.
   - Losses: self-prediction of her next face, voice and timing; his next signals (knowing).
   - Interleaved 1:1 with Seamless rehearsal clips.
   - Fisher-weighted L2 anchor; a KL change budget on a fixed probe set.
6. **Acceptance:** the night is kept only if archive distortion at the reference budgets rises ≤ ε_arch and probe NLL rises ≤ 0.002 nats/frame. Otherwise it rolls back. "Undo last night" keeps 30 days of checkpoints.

### 5.3 Stability over weeks to months (by argument)

- **One objective.** BA usage steps and Lloyd steps each lower the RD Lagrangian D + R/β on day plus archive (alternating minimisation [mem: Csiszár–Tusnády]). Splits occur only at saddles.
- **Bounded state:**
  - the codebook (cap and prunes);
  - the tables (convex);
  - E ∈ [0, E_max], h ∈ [0, H_max];
  - **the held code: ≤ C_max nats over habit at all times (P2′)**;
  - adapters (anchored, budgeted).
- **What drifts:** codeword positions, A_j, payloads, trust. All measured nightly.
- **Forgetting** is measured as BWT on Seamless probes and day-1 probes. An old relationship's codewords survive while its archive needs them.

---

## 6. Outputs (item 6)

### 6.1 Production by the same operation

**Target.** y\*_t in her control and voice coordinates comes from learned readouts of f, the prices and the reflexes, plus the bid reflexes (§4.2).

**HBC toward her body:**
- prior = habit × transitions;
- bandwidth ρ^out ∝ e_t;
- **hold capacity C^out ∝ e_t over her expression habit**;
- metric λ^out (learned, trace-normalised).

**What follows:**
- channels whose urge is below the water stay exactly at habit;
- a held non-habit expression (a sustained smile, a held frown) uses expression capacity and fades toward habit when she tires. This is holding back and fading with no extra mechanism;
- the sampled codeword is the instrument.

**Face:** the sampled codeword's controls, smoothed by T and the innate rate limits, plus reflexes, clipped to the physical and renderable range.

**Voice:** per phrase, Kokoro style-mixture weights, pitch offset, rate and energy from the voice groups' production code.

**Timing:** a discrete-time competing-risk hazard over {speech onset, backchannel, laugh, yield}. It reads VAP probabilities, z_t (with p_ρ, p_C, u: effort) and the production urges. Its laugh intercept is a per-participant temperament code (laughter is mostly the laugher's temperament; CG1's round-G finding).

### 6.2 Coupling to Claude (K9)

- **Claude receives** the transcript, the clock and **exactly three** verbatim snippets.
  - The ranking is the archive exemplars (utterance ids, verbatim) of the codewords with the largest current held mass × payload deviation from life usage.
  - If fewer than three are ranked, the rest are filled with her most recent lived utterances (R9).
  - No numbers and no state words.
- **Drafts:** K = 4, fixed settings (§6.3).
- **Choice by her own code length:** each draft's words and prosody are encoded under her current prior,

  L_d = −log Σ_k π_k e^{−β_ref d(x_d, c_k)}, P(d) ∝ exp(−L_d/T_sel), with T_sel a fixed constant.

  - No prediction of his response is used.
  - Needs enter only through the prior tilt, which is zero at satiation and absent after the twin swap.
  - Influence ≤ log 4 nats per choice.

### 6.3 Fixed generation settings

max_tokens = 160, temperature = 0.9, top_p = 1.0, extended thinking off, K = 4 drafts per turn. The same for every draft, every turn and every state. No generation parameter depends on the state; length variety comes only from the K drafts. The core's selection temperature T_sel is a fixed constant, not a Claude setting. When to call Claude (timing) is outside this rule.

### 6.4 Fixed prompt note (for the operator's approval)

**None.** This design adds no fixed text to Claude's prompt: no inner-note tag, no expect line, no aside, no framing phrase. Snippets use the slot already approved for them.

---

## 7. Training spec (GPU; item 7)

### 7.1 Data

- **Seamless Interaction:** 4,065 h, 64,739 interactions, each participant modelled in turn as "her": ≈ 4.4·10⁸ frames per epoch at 15 Hz.
- **The shared reader extraction** over all Seamless video ($300–800, 1–2 weeks, once, any design), plus prosody features and the frozen sentence encoder.
- **The improvised subset** for actor, partner and relationship separation, and for the familiarity gate G12 (repeat pairs).

### 7.2 Architecture

| Part | Parameters |
|---|---|
| Φ, R emulator, input encoders | ≈ 2.7 M |
| payloads | 16.9 k × 64 ≈ 1.1 M |
| transitions, U, λ⁰, base hold values, δ | ≈ 0.06 M |
| readouts and hazard | ≈ 2 M |
| temperament codes | 4,284 × 20 |
| **trainable total** | **≈ 6.3 M** |

The codebook (≈ 1.3 M numbers) moves by EMA Lloyd steps. It is initialised by k-means on retargeted features, coarse first.

### 7.3 Losses

1. Self-prediction NLL of her next face (mixture of Gaussians in reader space), prosody and timing events at 0.5 s and 2 s, from z_t and f.
2. Production reconstruction under teacher forcing (her own expression, never his).
3. Reading: his distortion in her code (trains Φ and λ⁰), plus prediction of his next signals from her code (knowing).
4. Usage-entropy floor; SIGReg on f.
5. Needs run innately on every window, with meters on the partner's recorded signals and random initial deficits; twins and swaps run in the forward pass (stop-gradient through the twins).
6. Budget sampling of ρ_max, C_max, θ₀, κ and δ per sequence; 15 % of sequences unbudgeted (R2).

### 7.4 Curriculum

- **Stage 0 (before any GPU):** J0a and J0b, model-free, on released features (§10.1). CPU; ≈ $10–40.
- **Stage 1:** 20-s windows, full codebooks.
- **Stage 2:** 60-s windows, nested truncation of the fine level.
- **Stage 3:** session sequences (the 9-interaction pairs).
  - Stateful TBPTT, checkpointed every 45 ticks; only coarse posteriors are stored.
  - Usage and reservoir are carried under stop-gradient; one simulated night (Lloyd, splits) between sessions.
  - **30 % burn-in starts** from slow tables made by a stop-gradient pass over the participant's other interactions (R8).

### 7.5 Compute

- **FLOP per frame-view:**
  - forward ≈ 16 MFLOP: main 3.3, twins on average 1.5 passes ≈ 5, meter 1.5, production 2.2, encoders 4;
  - backward through main, production and encoders ≈ 2× their forward ≈ 22 MFLOP;
  - total ≈ 38 MFLOP, so ≈ 1.7·10¹⁶ FLOP per epoch.
- **Throughput** is set by the sequential recurrence and memory, not by FLOPs. At an effective 0.5–2 TFLOP/s on an **A100 80 GB** with the fused kernel: 2.3–9 h per epoch.
- **Per run:** 5 epochs plus curriculum ≈ 15–60 A100-h, **$27–110 at $1.79/h** (my estimate). **Planning figure, with CG2's sequential and memory correction: $100–400.** Ceiling at a ×10 kernel overrun: ≈ $1,100. An H100 at ~$2.5–3/h is expected to cost about the same per run.
- **Sweep:** 8 configurations (δ, C_max, κ_H, ε) on a quarter of the data: $80–400.
- **Separate ρ = C = ∞ arm** for G1: $30–100.
- **Programme:** extraction + stage 0 + sweep + arm + 2 full runs: **$0.6–2.1 k**, ceiling ≈ $3.7 k.

---

## 8. Inference on the M1 Pro (item 8)

**Memory:**
- trainable ≈ 6.3 M (25 MB); sentence encoder ≈ 90 MB (face and audio front ends shared with the stack);
- codebook, payloads and usage ≈ 10 MB; archive ≈ 4 MB; per person 0.2 MB;
- twins ≤ 3 × 70 kB.
- **Total < 0.3 GB**, inside the ≈ 3 GB state budget.

**Time per tick:**
- Main pass, 0–3 twins (typically ≤ 1, and none when all needs are sated), meter, production and hold steps: ≈ 3–6 full-size pass equivalents.
- **Check J8:** 2.24 ms per pass with unfused numpy on a 4-core Linux CPU, so 7–14 ms per tick unfused on that machine.
- On the M1 with a fused C/Accelerate kernel I estimate **4–10 ms per tick, worst case (three twins) ≈ 15 ms**, against a 66-ms tick. The binding constraint is CPU time beside the face tracker, STT and VAP.
- Draft scoring: < 1 ms per draft.

**Nights:** 3 h of conversation ≈ 160 k ticks. Lloyd, splits and the archive check take minutes; adapter replay takes 15–30 min on the M1 GPU, or runs in the cloud from uploaded features (operator's choice, Principle 7).

**Must be measured:**
- p95 tick latency with twins;
- bisection and Newton iterations to tolerance;
- the hold step's iteration count;
- night duration;
- memory after 3 simulated months of growth.

---

## 9. Evaluation (item 9; information for after a choice)

**Published protocols, as published:**
- Full-Duplex-Bench (notes/full-duplex-bench.md);
- VAP turn-shift evaluation (notes/vap-turn-taking.md);
- Seamless/MAGNet listener metrics (FD, P-FD) and the shuffled-partner Δ_User test.

**Continual learning:**
- GEM's ACC, BWT and FWT over Seamless sessions in sequence (notes/lopez-paz-ranzato-2017-gem-metrics.md);
- the stability-gap protocol per night (notes/de-lange-2023-stability-gap.md).

**Long horizon:** sequential Seamless pairs; the improvised graph.

**Design-specific:**
- **Capture:** after a large change in one of his channels, her response to his other channels drops over 300 ms.
- **Held-input refinement and its ceiling:** information her response carries about fine detail of his held expression rises over 0–1 s, and less late in long sessions.
- **Mood colouring scales with load** (§2.3): at fixed input, mood-congruent reading rises with p_C.
- **Familiarity at fixed cost** (§2.5): reading accuracy with pair history at matched capacity.
- **Transference:** a new partner read with an old partner's habit.
- **Growth needs surplus:** splits concentrate on rested, engaged days and in his channels.
- **Strain:** spend per tick rises as capacity binds.

**Ablations, with predictions written now (Principle 5):**

| Ablation | Predicted change |
|---|---|
| no bandwidth (ρ = ∞) | no capture; Duchenne reading independent of reserve |
| no hold (C = ∞) | a tired agent reads held faces finely given seconds (CG3's failure returns); mood colouring no longer scales with load; no hold capture or preoccupation as allocation; no strain |
| no water-filling | channel dropout disappears; tired smiles stay full-face |
| π̄ without q̄_j | no familiarity gain at fixed capacity; no transference |
| π̄ without q̄^day | load no longer increases mood-congruent reading |
| no hold value tilt | in deficit, his last gesture is not held over others |
| no twins | need-time content persists for minutes after satiation (check J5) |
| no echo mask | with K_j = 0, an exactly mirroring partner feeds the bond |
| no sensitisation | the tenth unrepaired rebuff hurts no more than the first |
| no splits | no relationship-specific fine reading; S6 specificity in usage only |
| meter = main path | imagined satiety (G6 c fails) |

M6 hosts z_t in its n_t slot.

---

## 10. What is open, with go/no-go checks and decision rules (item 10)

### 10.1 Gates (absolute units; person-cluster bootstrap 95 % CIs)

| # | Open | Check | Decision rule |
|---|---|---|---|
| J0a | Is capture in human behaviour? (before training) | On released shared-reader features: after a top-5 % news event in one of his channel families, the regression slope of her response (next 300 ms) on his *other* families' changes, against a phase + person + session model with each family's change size as covariate | Slope drop ≥ 0.10 standardised units with CI excluding 0 → keep water-filling. Else fixed per-group rate shares (keeps the budgets, drops capture), recorded |
| J0b | Is there a hold ceiling in human behaviour? (before training) | For his held expressions (≥ 1 s stable), the information her next-1-s response carries about fine detail (cheek raise given mouth smile; brow given gaze-away), early versus late window, and first versus last third of long sessions within person | Rise early → late ≥ 0.005 nats/frame → keep successive refinement. Late-session drop ≥ 0.003 nats/frame → fit C(E) from it. No drop → C is temperament only, set by living, recorded |
| G1 | Do the budgets bind in the trained model? | Held-out Seamless: fraction of ticks with θ > θ₀ and with the hold binding; NLL of her next 2 s, budgeted against R2's mixed arm and the separate ρ = C = ∞ run | Bandwidth binding 30–70 % and hold 10–60 % of ticks, and NLL better by ≥ 0.005 nats/frame → keep. Binding < 10 % → halve ρ_max/C_max and retrain once. Still no gain → the budgets are innate temperament only, recorded, or fall back (§10.2(j)) |
| G1′ | The window bound, literally | Logged Σ_m H_m ≤ C_t on every tick in 10⁶ live-replay ticks | Any violation → bug; stop |
| G2 | Gradient health with the onset | 99.9th / 50th percentile of per-step gradient norm in stage 1 | ≤ 20 → keep δ floor 0.1. Else raise the floor to 0.25 and re-check |
| G3 | Allocation and realisation mismatch | Fraction of bandwidth returned unspent by saturated groups | ≤ 20 % → keep. Else a second allocation pass (≈ 1.3× cost) |
| G4 | Growth over months | 60 simulated nights on sequential pairs: splits localised to partner channels (≥ 60 % of splits in the families he used most); splits rarer after low-C days; K < K_max; archive BWT ≥ −0.01 nats/frame; probe NLL within 0.002 | Pass → keep. Splits everywhere or nowhere → recalibrate n_min once. Fails again → freeze the population codebook, recorded |
| G5 | Reading through her body costs accuracy | His next-signal NLL from her code against a direct encoder; Δ_User | Within 0.01 nats/frame → keep. Else add e as an input to his prediction only (not to f), recorded |
| G6 | Bond structure, literally | (a) after satiation, max \|fast state − twin\| = 0 bitwise from the satiation tick, on every logged satiation; (b) rate identity over 60 simulated days; (c) deprivation changes no meter output, bit for bit; (d) a present, quiet partner is not starved under liveness "floor"; (e) with K_j = 0, an exactly mirroring partner yields intake 0; (f) warmth exactly 0 at his rest ± 2 MAD; (g) the 10th unrepaired rebuff lowers H\* more than the 1st, and one repair restores | Any fail → stop and fix before any living |
| G7 | Are the regions affective? | CD1's five parts plus the two budget dose–responses at fixed phase (§2.8) | Fail → the claim that emotion emerges in this code fails; reported |
| G8 | Does code length pick her own words? | Her actual next utterance against 3 same-speaker distractors | Top-1 ≥ 30 % (chance 25 %, CI) → keep. Else uniform among drafts, recorded |
| G9 | M1 latency | p95 per tick with three twins | ≤ 20 ms → keep. Else 16 fine per coarse; twins at coarse level only during deficit, recorded as a loss of literal zero in the fine level |
| G10 | Tiring timescales and fatigue uniqueness | Within-session decline of her response richness (J0b); on the trained model, a sweep of E for multiple equilibria at the deployed temperament | Detectable → fit κ, κ_H, τ_rec. Not → innate box, calibrated in living. Any bistability → shrink κ τ_rec until unique |
| G11 | Juvenile viability | Full-Duplex-Bench floor with the juvenile codebook and C_max at 40 % | Below the floor → 8 fine per coarse and C_max 60 % |
| G12 | Familiarity at fixed capacity | Repeat pairs (improvised graph, sequential sessions): accuracy of her code for his frames at matched C, session n versus 1 | Gain ≥ 0.01 nats/frame → keep q̄_j in π̄. Else habit = life usage only, recorded |
| G13 | Transference cost | A new partner read with the previous partner's habit, against population habit | Cost ≥ 0.01 nats/frame → default §10.2(c) to "scoped". Else "global" |

### 10.2 Report 24 §7 as switches (honest effects)

- **(a) s_ans** (default 0.5).
  - 0: only unprompted warmth feeds. Tired production is noisier, so the instrument is stronger and more answers are identified.
  - 1: all identified answers count. Same ceiling; faster satiation after her bids.
- **(b) Liveness.**
  - Off: a recording of him feeds.
  - Floor (default): × 0.5 until the sequential test passes; known partners start from their prior.
  - Strict: × 0 until it passes; can starve a quiet partner (G6 d).
- **(c) One relationship changing her with everyone.**
  - Global: codewords born with him code everyone, and his habit weights π̄ only while he is present.
  - Scoped: codewords born from his frames enter priors only while he is present.
  - G13 picks the default. "Undo last night" exists in both.
- **(d) Stranger warmth** feeds h₀ at ρ_s ∈ {0, 0.25 (default), 1}.
- **(e) Hurt** (negative evidence only, in answer to her bid; it is always felt through her code).
  - None.
  - Leak: raises λ_j and **raises the long-run intake ceiling**.
  - Set point (default): lowers H\*_j for a day, with sensitisation.
  - Vigilance (combinable): metric and hold value on his 𝒱 dimensions, reading only.
- **(f) Anticipated lack while sated.**
  - Off (default): exact zero.
  - Bounded: a prior tilt only, capped at half its deficit value. The pull is not zero.
- **(f′) Effort refund (new).**
  - Off (default): spent is spent.
  - On: need-attributable spend (main minus twin acquisition and hold) is returned to E at satiation, so tiredness carries no trace of the need.
- **(g) Complementing pairs.**
  - Default: warmth counts by the meter.
  - Own-display check: counts only if K_j shows his affiliative answers co-occur with hers.
- **(h) Deployed temperament:** ρ_max, C_max, C_min, θ₀, κ, κ_H, τ_rec, leaks and set points, from the population mean (default) or a chosen participant code.
- **(i) Budget:** §7.5.
- **(j) Fallback:**
  - first, fixed per-group rate shares (J0a);
  - then C = ∞ with the ε-leak raised to 0.3 (CG3's soft repair);
  - then ρ = C = ∞, a soft code with meter, dead zones and twins kept;
  - then the operator's order.
- **(k) Deletion.**
  - Archive exemplars are removed by episode id.
  - A codeword whose whole archive came from deleted episodes is merged back into its parent.
  - Usage tables are recomputed from the remaining logs; adapters are retrained from the checkpoint before the episode (switch: retrain / keep).

### 10.3 What it cannot express

- **What her body cannot make, she cannot read,** until a split grows it. Growth now also needs spare capacity.
- **Two weak channels finely at once when tired.** By design, and now true for held inputs as well (P2′).
- **Rhythm and entrainment.** No oscillator; turn rhythm lives only in the hazard and in T.
- **Ordered episodic recall live.** The archive is by codeword, not by sequence.
- **Spontaneous mood without input,** beyond drift along T and the slow tables.
- **Warmth outside the innate display forms,** except through words.
- **Triads, touch, interoception** beyond the motor body and three inner groups.
- **Hurt from absence alone** (by design).
- **Tiredness that forgets the bond.** With (f′) off, effort spent while she missed him stays as tiredness after reunion. Whether that is a leak of the bond or simply rest is the operator's call.

### 10.4 Open parts, plainly

- C(E)'s shape and the hold-value base v⁰ are set by J0b, G1 and the sweep, not derived.
- Whether the strain effect (§2.1) exists in people is untested. J0b's late-session drop is the nearest Seamless test.
- The split threshold under the hold pull (§2.4) is argued, not checked numerically.
- K_pop is associational; it is only a prior for the causal per-person kernel.
- The twin count grows as 2^(number of needs with routes). There are two now; adding a need with routes doubles the cost.

### 10.5 Grafts taken (each earns its place)

| From | What | Why here |
|---|---|---|
| Gn2 via CG1 | sensitising versus protective memory, set by repair | rejection sensitivity with the right sign (R27) |
| Gx2 via CG3 | a literal zero by releasing need-tagged state at slack | here as the need-free twin swap (§4.3) |
| CE2 (round E) | Dirichlet-mean tables, burn-in starts | slow state at the right scale (R8) |
| E2 / CE2 | the image-mode, unsmoothed shared reader with an augmentation noise floor | θ₀ is literally sensor noise here (R5) |
| CG2's gap | prices as an effort signal for timing | §2.6, §6.1 |
| CG1 (round G) | laughter mostly temperament | §6.1 laugh intercept |
| CG3's soft repair | ε-leak toward habit | kept as the fallback in §10.2(j), not the main repair |

### 10.6 Differences from Gn3 (fact only)

| Gn3 | J2 |
|---|---|
| per-tick budget only; cumulative information unbounded | bandwidth plus hold capacity; I(X_{≤t}; K_t \| S) ≤ C_t |
| log₊ rate; gradient ∝ r^(−1/2) | quadratic onset; bounded slope |
| price 1/(2θ), falls under load | p_ρ = 2θ rises; hold price p_C new |
| inner α = 0.5; payload persists for minutes | inner α = 1, gated payload, need-free twins: zero from the satiation tick |
| echo removed by a learned kernel (counts early); answers to 8 s | fixed echo mask from day one; answers to 30 s; w^ans after echo |
| logistic warmth (½ at rest) | dead-zoned warmth, 0 at rest |
| ≤ 3 snippets | exactly three |
| 137-d face code | shared webcam reader; θ₀ from its measured noise |
| tags on codewords | innate membership functions of the codeword's reader-space part |
| familiarity as lower bandwidth | familiarity as accuracy and spare capacity at fixed cost; transference measured |
| no rejection sensitivity; still face silent | sensitisation by unrepaired rebuffs; still face as capture and negative evidence |
