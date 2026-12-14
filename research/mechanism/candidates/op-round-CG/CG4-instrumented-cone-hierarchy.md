# CG4: The instrumented cone hierarchy. CF6's bank of causes is the top of a hierarchy of cone predictive blocks through which she observes; one positive map per tick; every lived effect of her command, on every route, is learned only from observable outcomes regressed on the known residual of her own held act

Designer CG4, round CG (deepening), 2026-12-14. Slot (00-brief.md, CG4 row): *the instrument and the predictive layer. CF1's act-noise instrument on every route of her command, so that what her commands do is identified even under strict K4; the cone predictive state as the layer through which she observes, with the cone condition in its convex form (Hildebrand 2007) and block cones with separate margins so that some state lasts across days; what hidden causes add over prediction and the reverse, stated exactly; closed-loop identification cited.*

**Binding sources read.** Round CG's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); the summary, Report 82 and the open list in report.md (K4 and its round notes CB–CF); CF6 and CF1 in full; critic-CCF1.md (summary, X1–X6, §3 on CF1, §8 on CF6, §§9–10); critic-CCF2.md (§2 on CF1, §7 on CF6, §§8–11); critic-CCF3.md (summary, §2 on CF1, §7 on CF6, §§8, 11–13).

**Read in the original this round.** Hildebrand, *An LMI description for the cone of Lorentz-positive maps II* (Optimization Online, 2007; version of 6 October 2008), pages 1–7: Definitions 2.3–2.4, Lemma 2.5, Theorem 3.1, Corollaries 5.3–5.4, Theorems 5.5–5.6 and the references. Its reference [3], part I (Linear and Multilinear Algebra 55(6):551–573, 2007), gives the exponential-size LMI that part II reduces. I use part II's Theorem 5.6.

**No validation was run.** I ran no simulation, scripted partner, gate or benchmark. There are eight short checks of equations (C1–C8, §15), in /tmp/claude-0/cg4/checks.py and check2.py.

**Independence.** I read no other round-CG design.

---

## 0. The operation in one paragraph

Her state S = (π, q) lives in one **typed product cone**:
- π is CF6's bank: per head, a beam message over items. These are causes with identity, contents, ages, and rows with dwell, order and lived command modulation. It lives in **orthant** cones.
- q = (q^H, q^1, …, q^B) are **Lorentz predictive blocks**, CF1's states made scale-specific.
  - q^b predicts the coefficients of an innate causal multi-resolution transform of the world-caused stream at scale b, and it is touched only at its own scale's events. Block 1 runs every tick; block B runs once per many hours.
  - q^H predicts his channels, and only where K4 lets his channels be scored.
  - Each block has its own learned margin α_b.

The bank's items index the blocks' operators: which causes hold selects how predictions are carried forward. The blocks' predictive densities are the bank's likelihoods: she observes through the predictive layer. One tick is **one positive multilinear map followed by normalisation**:

  S_{t+1} = 𝒩 ∘ 𝒜_{o_{t+1}, u_t}(S_t),   𝒜 = (bank Bayes step) ⊗ (convex mixture, over the bank's prior, of each block's observe-and-carry operator),   (O)

with her command u_t an **index** that is never scored, drawn from a distribution she knows exactly. The bank, CF6's act, its clock and its satiation habit are CF6's. Three things change:
1. **Laws.** CF6's matrix-normal laws over a latent dynamic part are replaced by each item's operator deltas on the Lorentz blocks. They are learned by regression on observable features, so certainty about laws is counted from observed quantities only (CCF1 X1, CF6 S3).
2. **Every lived effect of her command is learned by one instrumented observable regression (IOR).** This covers the chain's η, every block's command operators, her effect on him, and her influence on the language layer. The regressors are her act's known residual times history-measurable Jacobians of her own model, and the outcomes are the world-caused coordinates that K4 admits. It is identified whatever else is misspecified, including under strict K4, with no adjustment set (Theorem I).
3. **The cone condition is exact and convex.** A change of coordinates and Hildebrand's Theorem 5.6 hold the shared operators; convex norm budgets hold the command and item parts. With per-scale blocks, some predictive state lasts across days at a well-conditioned margin. Long memory comes from rare events, not from α → 1.

**The one-line form.**

  S_{t+1} = 𝒩[𝒜_{o_{t+1}, u_t}(S_t)],  u_t ~ p̃_t (known),  θ_{lived} ← IOR(θ_{lived}; ε_t ⊗ G_t, ϕ_{t+1}),  ε_t = ψ(u_t) − E_{p̃_t}ψ.   (O′)

---

## 0.1 Objection ledger

**Against CF1** (my parent for the layer and the instrument):

| Critic, objection | Answer | Where |
|---|---|---|
| **CCF1 S1:** "infinite gap" over hidden-cause models is false; the gap is finite, exponential in d | Restated exactly. A finite HMM realisation always exists under a margin, and its size has a lower bound by sphere covering, *given* that the reachable predictions fill a ball. Two new exact separations in the other direction come from the bank: power-law dwell, and exchangeable learning inside the state | §8, Theorem R |
| **CCF1 S2, CCF2 S2:** the cone condition is not an LMI as written | T maps 𝒦 into 𝒦_α iff S_αT is Lorentz-positive, S_α = diag(1, αI), which is linear in T. Hildebrand's Theorem 5.6 gives an exact LMI of size (d − 1)², and it is convex. Command and item parts are kept inside by a convex norm budget at a stated margin | §4, Prop. 2 |
| CCF1 m1 (vertex count), m2 (projection cadence), m3 (Prop. 3's proof), m4 (positivity margin), m5 (gain per unit time), m6 (estimand; projection onto Y), m7 (gaps against masked ticks) | m1 is gone: the norm budget needs no vertices. m2: the filter runs on the last projected copy. m3: the semigroup argument. m4: an SOC constraint Tᵀσ − cσ ∈ 𝒦. m5: per-block events, and the small gain is stated per period (Theorem S′). m6: ε is computed from the distribution actually sampled (projection included), and the estimand is the average derivative (Stein). m7: within session, block b moves only at its own events, so ticks and gaps differ only by Bernoulli versus Poisson thinning in operational time, with the same per-event contraction | §§4–7 |
| **CCF2 S1:** Prop. 6 is closed-loop identification | Cited (Söderström–Stoica; Van den Hof–Schrama; Forssell–Ljung; Gilson–Van den Hof). The residual-on-residual regression is exactly the likelihood-ratio derivative estimator, and the neural form is node perturbation (Fiete–Seung). What is new is narrowed to three things: the held option makes multi-step moments exact without importance weights; the regressors are the filter's own Jacobians, so the information count is exact; and one estimator serves every route under strict K4 | §7.5 |
| CCF2 m2–m4 (SSMs with complex eigenvalues; WFA–transformer work; RFF-PSR) | Cited; the separation is "rotation with probabilistic meaning" | §12 |
| **CCF3 S1:** nothing in the state lasts across days | Scale blocks: block b is touched once per 2^{b−1} ticks, so its per-tick forgetting is (1/α_b)^{2^{−(b−1)}} at a margin α_b ≈ 1.5. Days-long predictive state sits in the coarse blocks, and identity-bearing state sits in the bank. Off-time is per block | §5, Prop. 3 |
| **CCF3 S2:** the self-read is wrongly typed | CF3's port swap: his face in her command slot, her emitted efference in the H block's emission port, her body coefficients masked | §10 |
| **CCF3 S3:** the "off" form conditions on co-effects | His responses are a node: the H block (lax K4) or his channels as an input index (strict K4), upstream of her fast block. "Off" is the randomised interventional analogue: the H index path is drawn from the habit world, and the bank and every other index stay at their do(u) law, unconditioned | §9, Prop. 6 |
| CCF3 m1 (P_m from others), m2 (transcript leak), m3 (offline lift), m4 (habit from need-tilted acts) | m1: refined by living with him, under lax K4 only. m2: her words enter as an index through the same encoder that reads his turn. m3: CF6's innate actuator-synergy lift ψ. m4: the ϑ place | §§1, 10 |

**Against CF6, where it touches the join:**

| Critic, objection | Answer | Where |
|---|---|---|
| **CCF1 S3 / X1:** the law updates add complete-data information | The latent-regressor laws are retired. Item laws are operator deltas on predictive blocks, regressed on observed features. Where a regressor is still latent (which item held), the increment is the attenuated expected-regressor information, rank-one across items. Command effects use IOR, whose regressors are all observed | §11, §7.2(c) |
| **CCF1 S1, CCF2 S2, CCF3 S2:** (J-NDE) conditions on a co-effect; its name is wrong | Replaced by the randomised interventional analogue on an explicit node (VanderWeele–Vansteelandt–Robins 2014). What the instrument identifies (the total effect) is separated from what needs sequential ignorability (the split) | §9 |
| **CCF1 S4, X3:** Theorem S holds per block, not for the filter run | Theorem S′: a weighted max-metric contraction of the filter actually run (beam with floor, every Lorentz block, the bank–block cycle). The bank–block coupling constant is bounded by a cross-ratio form of Birkhoff's theorem, tanh(δ/4), where δ is how far the competing causes' predictive functionals are apart. The condition is stated, and where it fails it is named | §6 |
| **X2, CCF1 m6:** a drawn act is not Lipschitz | TV-coupled closed-loop bound (CCF1's form) | §6.3 |
| **CF6 §10.1 (strict K4 back-door; residual confounding through her own compression)** | Closed by IOR on every route (Theorem I), with no adjustment set | §7 |
| **CCF2 S1:** (M) is a common quadratic Lyapunov function; the command modulation is covariates in intensities | (M) is replaced by a common invariant cone with margin (cited beside CQLFs and copositive functions for positive switched systems). The modulation is cited (Kalbfleisch–Lawless; Bengio–Frasconi; Ashwood et al.). What is kept as new: identification by her own excitation within the row | §§4, 12 |
| **CCF1 S2, X4, CCF3 S1:** the satiation habit is never learned; it decides an open question | The weight (Z e^{𝒥})^ϑ, ϑ left open; the habit's three sources named; the instrument needs only the sampling law, not the habit's provenance | §10.2 |
| CCF1 m1 (the weight needs exact draws) | IOR needs only that the law actually sampled is known, which holds for Gauss–Newton plus projection. The habit weight uses CCF1's rejection draw | §7.1, §10.2 |

---

## 1. Objects

**Coordinates (as CF6 §1).** 𝒱_b her body; 𝒱_p his face, head, gaze and prosody; 𝒱_T his words; timing; and 𝒱_y, 𝒱_w her face, voice and words, which are cut (computed from her state, never scored). **His words** enter as features of a frozen contextual encoder of his turn given the transcript, with no Claude description (CCF3 §8.2, option (a)). That keeps labels out and needs no new fixed prompt. **Her words** enter the command index as the same encoder's embedding of her turn (CCF3 m2/m4), so whatever the encoder reads of her own words is an index, never evidence.

**K4 flags.** Per block of his channels (𝒱_p, 𝒱_T): χ ∈ {score, index}. Under **lax K4** his channels are scored (emitted by the H block). Under **strict K4** they are an input index only (never a regression target and never a likelihood term), as round CB's note allows. Nothing here sets χ.

**Command and its excitation.** u = (u^y, ρ):
- u^y ∈ Y, a box (face and voice actuators), lifted by CF6's **innate** synergy projection ψ(u) = W_0u ∈ R^{d_u}, which is not learned from anyone's face (CCF3 m3);
- ρ ∈ R^{d_ρ}, her state's influence on the language layer's processing (brief.md, "Coupling to Claude").

**Every emission has a known exogenous part.** u^y is one draw from the act's law p̃_t, which is what was actually sampled: Gauss–Newton components, the drawn component index, then projection onto Y. ρ_t = ρ̄(S_t) + ε^ρ_t, with ε^ρ_t ~ 𝒩(0, Σ_ρ) injected and recorded. Reflex outputs are habit components with their own spread. *Structural rule:* **a route may carry a lived effect only if its emission has a known exogenous part.** That is the positivity condition of §7, made a typing rule.

**The multi-resolution transform (structural).** Let w_t be the world-caused stream with his channels removed when χ = index. 𝒲 is a causal Haar decomposition with B scales:
- the scale-1 detail every tick;
- the scale-b detail at the end of each 2^{b−1}-tick window, the difference of window means at scales b − 1 and b, for b = 2..B − 1;
- the scale-B mean.

𝒲 is linear and invertible on each completed window. So scoring every coefficient once scores the stream once (up to a constant Jacobian), and certainty is never counted twice across scales. **Why Haar:** it is the simplest causal, invertible and scale-separating transform. A learned transform would put an offline map in charge of what is "slow", which CCF3 §8.6 warns against. B ≈ 20 spans 0.1 s to about 29 h at 10 Hz.

**Blocks.**

| block | cone | emits | indexed by | events |
|---|---|---|---|---|
| bank 𝔅 (H_b heads) | orthant per head, beam with floor ε_θ | nothing directly; it explains every emitted coefficient through its contents and its operator choice | her command through η (lived, centred) | every tick (CF6's chain and clock) |
| H (lax K4) | Lorentz L^{d_H}, margin α_H | his channels at scale 1 | bank tuple J; her command u_{t−1} | every tick |
| E_1 | Lorentz L^{d_1}, margin α_1 | scale-1 coefficients of w | J; the H state (lax) or his channels (strict); u_{t−1} | every tick |
| E_b, b ≥ 2 | Lorentz L^{d_b}, margin α_b | scale-b coefficients | J; the window-mean command ψ̄^{(b)} | once per 2^{b−1} ticks |

Sizes: d_H ≈ 32, d_1 ≈ 32, d_b ≈ 12 for b ≥ 2, and B ≈ 20, so the Lorentz part has about 300 coordinates.

**Operators of a Lorentz block b** (CF1 (T), indexed):

  T^b_k(ψ, ι) = T^{b,0}_k + Σ_{j=1}^{d_u} ψ̃_j T^{b,j}_k + Σ_{s} ι_s Δ^{b,s}_k,   (T)

- ψ̃ = ψ − ψ̄ is the command's deviation from her current mean command.
- ι is the index vector, convex weights over index sources s:
  - for the bank, ι_{(h,j)} = λ_h·1{J_h = j}, mixed over heads with learned convex weights λ_h;
  - for H, ι_m = e_mᵀq^H, with dual-cone functionals e_m ∈ 𝒦* that sum to σ_H;
  - under strict K4, ι = g(o^p), an innate softmax over a fixed partition of his-channel space.
- The kernels κ^b_k are Gaussian densities over block b's coefficient space, shifted by the bank's additive content mean m^b_J (CF6's contributions, projected onto scale b).

The **normalisation** constraints (C-norm) are CF1's: σᵀΣ_kT^{b,0}_k = σᵀ, and the command and index parts sum to zero under σ.

**Bank.** CF6 §1 unchanged: items with contributions, keys written with 𝒱_u masked, rows (Gamma total, Dirichlet shares, Beta loadings, centred η), ages, CE2's clock, the beam carried as a mixture of products over gaps. **Removed:** the MNIW law and the latent z, and CF6's (M) with them. An item's way of changing is now its deltas Δ^{b,(h,j)}_k on the blocks.

---

## 2. The generative model the filter inverts (one DAG per tick)

At tick t + 1, given the history D_t (the past o and u, and with them every statistic of the state):
1. **Causes.** J_{t+1} ~ bank chain (CF6 (G)), with lived modulation m_ij(u_t).
2. **His node** (lax K4). The H block emits his channels o^p_{t+1} with density Σ_kκ^H_k(o^p)σᵀT^H_k(ψ_t, ι_J)q^H_t, and its state is carried by the observed operator.
3. **Her world-caused coefficients.** E_1 emits the scale-1 coefficient with operators indexed by J, by the H state after step 2 (or by o^p under strict K4) and by ψ_t. Each E_b with an event emits its scale-b coefficient with operators indexed by J and ψ̄^{(b)}.
4. **Her command** is drawn from p̃_t, a known function of S_t and an independent draw. It is an index only and is never emitted (CE6 Prop. 3; CF1 Prop. 5).

**Edges, and what they mean.** Causes → his node → her fast block is the mediated path. Causes → her blocks is the co-emission path. Her command → (rows, H, E operators) are the lived routes. The order inside a tick (H before E_1) is a structural choice, argued: his face at t + 1 can depend on her face at t through the H operators' u-columns, but not on her body at t + 1. Her body can depend on what he showed at t + 1. That is the brief's "each side's expression moves the other's state", sampled at the tick.

**Predictive density of the tick:**

  p(o_{t+1} | D_t, do(u_t)) = Σ_J π⁻(J) · ℓ^H_J · Π_{b ∈ ev(t+1)} ℓ^b_J,   ℓ^b_J = σᵀA^b_{J}q^b_t,   A^b_J = Σ_kκ^b_k(c^b_{t+1} − m^b_J)T^b_k(ψ, ι_J),   (P)

where ev(t + 1) is the set of blocks with an event at t + 1 (always E_1 and H). This is the **only** quantity the outer loss needs (§11).

**Nothing in it names a situation.** The objects are which cause holds and what it adds, how predictions at each scale are carried, his channels as a node, and her command as an index.

---

## 3. The operation: one tick

### 3.1 The tick as one positive map

Per head, the bank's prior message π⁻ is CF6's predict: the chain at m(u_t), the clock and the age-conditioned stay. Then:

- **Bank update (Bayes, a diagonal rescaling):** π(J) ∝ π⁻(J)·ℓ^H_J·Π_{b∈ev}ℓ^b_J, followed by CF6's content update on responsibilities and the four-branch row test.
- **Block update (collapsed):** for each block b with an event,

    q^b_{t+1} = Ā^b q^b_t / σᵀĀ^b q^b_t,   Ā^b = Σ_J π⁻(J)·w^{(b)}_J·A^b_J,   (U)

  where w^{(b)}_J collects the likelihoods of the blocks emitted earlier in the tick (ℓ^H_J for E_1; 1 otherwise). Blocks without an event are not touched.

**Prop. 1 (the collapse is one positive map, and it is Bayes for a defined model).**
- (a) Σ_J π_post(J)·𝒩(A^b_Jq) = 𝒩(Σ_J π⁻(J)w_JA^b_Jq) whenever π_post(J) ∝ π⁻(J)w_Jσᵀ A^b_Jq. That is the same algebra as CF1 Prop. 1(a), applied over tuples instead of kernels.
- (b) Ā^b is a nonnegative combination of maps of 𝒦^b into 𝒦^b_{α_b}. So it maps into 𝒦^b_{α_b}, for **every** bank message, observation and command (the convex cone of positive maps, §4).
- (c) (P) is the exact predictive of the generative model in which each block's predictive state is a statistic of D_t shared across causes: causes switch the transport of a common predictive state. Per-cause predictive states (the tensor R_+^N ⊗ L^d) would be the exact switching OOM. The collapse is its IMM-type projection, and it is the model I define, not an approximation to a different one. The tensor form costs N_support·d per block and is listed under §13 as the exact alternative.

So (U) is CF1's update with operators averaged over the bank's prior. It keeps CF1's attention reading, and the bank enters exactly as a prior over transports: **the logit of key k in block b is its fit plus the log of the prediction, averaged over the causes she believes hold, that key k comes next.**

### 3.2 Gaps and off-time

Each block is carried by its own uniformised averaged operator in its own operational time: q^b(Δ) = exp(Λ^b(T̄^b(u_rest, ι̅) − I))q^b, with Λ^b = n^b_on + σ^{off}_b·Δ_off/(2^{b−1}h). Here n^b_on is the number of its events in session, and σ^{off}_b ∈ [0, 1] is **innate per block type** (the `own.time` place, §14). The bank uses CF6's gap map (mixture of products). Within a session, block b moves only at its events: a Bernoulli thinning of operational time, against Poisson thinning across gaps. Both stay in the cone and contract per unit of operational time with the same bound (CCF1 m7, Prop. 3(b)).

### 3.3 Reads (never written)

- **Next coefficient means and second moments** per block: Σ_k f̄_kσᵀT^b_kq^b (CF1 §3.4), mapped back through 𝒲⁻¹ to body coordinates at each horizon.
- **Horizon occupations:** per block, CF1's (O) at its own event rate. For the bank, CF6's (Occ). The act combines them **mean-field across blocks**, with the bank's occupation weights as the index (stated as an approximation, §13).
- **Read-outs:** an attention pool over item summaries (CF6), block states and block surprises −log ℓ^b. Valence and arousal are learned maps of these, and nothing is named.
- **The self-read** (§10).

### 3.4 The act

CF6's (Act), with its cost read from the blocks' horizon predictions of her body. Risk-neutral and linear in the predictive states (CF1 Prop. 4(a)), it is a draw from p̃_t ∝ π_{hab}·e^{−𝒥^σ}, σ ∈ {TE, IDE}, with the commitment T_c ~ Exp(λ_c). Its two forms are §9's.

---

## 4. The cone condition in its convex form

**Prop. 2 (exact convex description of "T maps 𝒦 into 𝒦_α").** Let S_α = diag(1, αI_{d−1}). Then
- (a) S_α maps 𝒦_α onto 𝒦, so T𝒦 ⊆ 𝒦_α ⇔ (S_αT)𝒦 ⊆ 𝒦 ⇔ S_αT ∈ P_{d,d}. The condition is linear in T.
- (b) **Hildebrand (part II, Theorem 5.6; read in the original).** For min(n, m) ≥ 3, a linear map M: R^m → R^n is Lorentz-positive iff there exists X ∈ 𝒜(n − 1) ⊗ 𝒜(m − 1) with (𝒲_n ⊗ 𝒲_m)(M) + X ⪰ 0. Here 𝒲_r: R^r → 𝒮(r − 1) sends x to the arrow matrix [[x_0 + x_1, x_2 … x_{r−1}], [x_2 …, (x_0 − x_1)I]], and 𝒜 denotes skew-symmetric matrices. The LMI has size (n − 1)(m − 1). So the set of T with T𝒦 ⊆ 𝒦_α is **{T : ∃X, (𝒲_d ⊗ 𝒲_d)(S_αT) + X ⪰ 0}**: one LMI of size (d − 1)², jointly convex in (T, X). Projection onto it is a convex SDP with a unique solution.
- (c) **Why the stated quadratic form failed** (CCF1 S2): the Loewy–Schneider and S-lemma description TᵀJT − μJ ⪰ 0 characterises "T or −T" and is quadratic in T. Hildebrand's lifting replaces it by a linear one: by his identity (4), the quadratic form of (𝒲⊗𝒲)(M) on product vectors [1; ỹ] ⊗ [1; x̃] equals 4yᵀMx on parabolic sections of the two cones' boundaries, and the skew–skew term X vanishes there (C1). Separable maps Σyxᵀ satisfy it with X = 0, because 𝒲_r(x) ⪰ 0 ⇔ x ∈ L_r (C1b, C1c). The X term is what admits positive maps that are not separable, the identity among them.

**Positivity margin (CCF1 m4).** σᵀT^{b,0}_kx ≥ c_b σᵀx on 𝒦 ⇔ T^{b,0ᵀ}_kσ − c_bσ ∈ 𝒦* = 𝒦: one second-order-cone constraint, convex.

**Command and item parts by a convex budget (replaces CF1 §4.4's vertex enumeration and CF6's (M)).** Hold T^{b,0}_k at a tighter margin α^0_b > α_b by Prop. 2(b). For a normalised x (x_0 = 1, ‖x_{1:}‖ ≤ 1) and any perturbation D with ‖Dx‖ ≤ √2‖D‖_2:

  √2(1 + 1/α_b)·[Σ_j sup_{u∈Y}|ψ̃_j(u)|·‖T^{b,j}_k‖_2 + Σ_s‖Δ^{b,s}_k‖_2] ≤ c_b(1/α_b − 1/α^0_b)   (B)

implies T^b_k(ψ, ι)𝒦 ⊆ 𝒦_{α_b} for every command in Y and every index in the simplex. *Proof:* T^0x = (a, w) with ‖w‖ ≤ a/α^0, a ≥ c. Adding δ = Dx keeps ‖w + δ_{1:}‖ ≤ (a + δ_0)/α when ‖δ_{1:}‖ + |δ_0|/α ≤ a(1/α − 1/α^0), and (B) gives that. ∎ (B) is a norm budget, convex and cheap. It needs no vertex enumeration (CCF1 m1), and it holds for every switching sequence of commands and causes (CF6 C3b's danger is excluded by construction). It caps efficacy, as (M) did. The cap is the gap between two learned margins, not a designer's value (§15, constants).

**Enforcement.** After each refresh epoch of the operator posteriors, the means are projected onto (C-norm) ∩ Prop. 2(b) at α^0 ∩ (margin) ∩ (B). The filter runs on the last projected copy (CCF1 m2). Projecting a command part toward 0 errs toward "no known effect", the zero-mean prior. The displacement is kept as a read of misfit (CF1 F4).

**Cost.** One LMI of size (d_b − 1)² per shared kernel operator: 121 at d_b = 12, and 961 at d = 32 for H and E_1, with X of dimension (31·30/2)² ≈ 2.2·10⁵ there. That is solved at refresh, off the fast loop. Small blocks are what make the exact LMI affordable. At CF1's single d = 256, X would have about 10⁹ entries.

---

## 5. Block cones with separate margins: state that lasts across days

**Prop. 3 (per-block forgetting).**
- (a) At each of its events, block b's map q ↦ 𝒩(Ā^bq) maps the cross-section into the ball of radius 1/α_b. By Birkhoff's theorem (CF1 Prop. 2(a), re-derived by CCF1), it contracts Hilbert's metric d_H^b by θ_b = 1/α_b for every observation, command and bank message (Prop. 1(b)).
- (b) Between events the block is untouched. Over N ticks of a session, block b contracts by θ_b^{⌊N/2^{b−1}⌋}. Over a gap, the uniformised map contracts by at most e^{−(1−θ_b)Λ^b} (CCF1's semigroup argument for CF1 Prop. 3, which replaces CF1's wrong proof).
- (c) **Days without α → 1.** With α_b = 1.5 at every scale, block b's forgetting time is about 2^{b−1}/(1 − 1/α_b) = 3·2^{b−1} ticks. At b = 20 that is about 1.6·10⁶ ticks, roughly 44 hours of session time. Every guarantee holds at a well-conditioned margin. The slow time scale comes from rare events, which are scale-specific coefficients, not from a cone near its boundary (CF1 F1, CCF3 S1).

**What a slow block holds that the bank does not.** A coarse coefficient's prediction is an expectation about the slow structure of the stream (how the next many hours' mean will differ from this window's) that is **not** any one cause. The bank holds which causes held and for how long, with identity. The coarse blocks hold slow, unnamed expectation. Both persist across days.

**Off-time is per block (CCF3 S1, §13).** σ^{off}_b is innate by block type. Ageing (the bank's clock and dwell ages under CE2's off-step list) and draining (a predictive block relaxing toward its rest q^{b*}(u_rest)) are **separate innate quantities**. In CF1 one constant did both. Here a cause can stay held (bank) while a block's predictions relax, or the reverse.

---

## 6. Stability of the filter actually run

### 6.1 The coupling between bank and blocks

**Lemma 4 (cross-ratio Birkhoff).** For f, g ∈ int 𝒦* and x, y ∈ int 𝒦,

  |log(f(x)/g(x)) − log(f(y)/g(y))| ≤ tanh(d_{𝒦*}(f, g)/4)·d_{𝒦}(x, y).

*Proof.* The map x ↦ (f(x), g(x)) is positive from 𝒦 into R²_+. The Hilbert distance in R²_+ between its images is exactly the left side. The projective diameter of its image is sup_{x,y} log[f(x)g(y)/(g(x)f(y))] = d_{𝒦*}(f, g) (M(f/g) = sup_x f(x)/g(x)). Birkhoff's theorem gives the factor tanh(diam/4). ∎ Checked on 20 000 random Lorentz cases with the sharper bilinear form 4·artanh(tanh(δ/4)tanh(d/4)) (C7: worst slack −8·10⁻⁵).

**Consequence.** The bank's log-likelihood ratio between tuples J and J′ moves, as block b's state moves, by at most tanh(δ^b_{JJ′}/4)·d^b_H. Here δ^b_{JJ′} is the Hilbert distance between the two causes' predictive functionals A^{bᵀ}_Jσ and A^{bᵀ}_{J′}σ at this observation. **Causes that agree on how block b's predictions go do not let block b push the bank around.**

### 6.2 Theorem S′ (one contraction for the filter run, beam, blocks and cycle included)

Metrics:
- the bank, per head, in Hilbert's metric on the beam's simplex, **with a floor**: pruned tuples are carried as a teleport residual, so supports never vanish (CCF1 X3(i));
- each Lorentz block in its d^b_H.

Per tick, define the nonnegative gain matrix Γ_t:
- **bank diagonal** τ_B: Birkhoff's factor of the bank predict with teleport ε_θ. The Bayes step is a diagonal rescaling, an isometry;
- **block diagonal** θ_b = 1/α_b if b has an event at t, and 1 otherwise;
- **bottom-up** (block b → bank): τ_B·tanh(δ̄^b_t/4) if b has an event, else 0, with δ̄^b_t the largest δ^b_{JJ′} over the beam;
- **top-down** (bank → block b): Birkhoff's factor of π ↦ Σ_Jπ_JA^b_Jq from the orthant into 𝒦_{α_b}, at most 1/α_b, if b has an event, else 0;
- **H → E_1**: by Lemma 4 again, at most tanh(δ^{E}_H/4), with δ^E_H the spread of E_1's index operators over H's modes;
- **across heads:** CF6's mean-field sweep couples heads through shared content. Its gain L_× enters off the diagonal between bank heads.

Let P = 2^{B−1}, the period of the event pattern, and Γ̂ = Γ_{t+P}⋯Γ_{t+1}.

**Theorem S′.**
- (a) If ρ(Γ̂) < 1, there is a positive weight vector w (Collatz–Wielandt) such that the weighted max-metric D_w(S, S′) = max_c d^c(S, S′)/w_c contracts over each period by ρ(Γ̂) + δ, for every observation sequence, every command sequence drawn by any policy, and every learned operator that meets §4. Two copies of her filter fed the same world and the same draws forget their starting states geometrically.
- (b) The bound decomposes. Coarse blocks enter Γ̂ with gains proportional to their event rate, both bottom-up and top-down, while their self-contraction per period is θ_b^{P/2^{b−1}}. Their contribution to the cycle gain is therefore O(2^{−(b−1)}), and coarse blocks cannot destabilise the run. The binding term is the fast cycle, bank ↔ (H, E_1): (1 − τ_B)(1 − θ_1) > τ_B·tanh(δ̄^1/4)·θ_1 (plus the H term), for a single head.
- (c) **When it fails, the failure is named.** Sticky causes (τ_B near 1) that disagree strongly about transport (δ̄ large) can sustain two self-consistent readings of the same stream: the bank holds a cause because the predictions it shaped fit, and the predictions fit because the bank holds it. That is where hysteresis lives in this operation (CF1 Prop. 2(c); CF6 weakness 2). Even then, (d) and (e) hold.
- (d) **Bounded state, always.** Every Lorentz block stays in its compact cross-section, the bank is a probability vector with floor, and contents and rows obey CF6 Theorem S(b). This holds for every policy, with no condition.
- (e) **Rest in silence, per block.** With all blocks masked and the command held, each block relaxes to its rest q^{b*}(u, ι̅) at its own rate (Prop. 3), and the bank relaxes as CF6 Theorem S(d). The efficacy hull ℛ of CF6 is unchanged: at birth every command part and η is zero, so every rest coincides (§7.4).

*Argument.* (a) is the vector small-gain lemma for contractions in a product of metric spaces, with Γ̂ nonnegative and the weights from Perron–Frobenius (Lemmens and Nussbaum's nonlinear Perron–Frobenius theory, from prior reading). The entries are from Prop. 3(a), Lemma 4, Birkhoff on positive maps, and the isometry of diagonal rescaling. (b) is direct: an event-rate factor multiplies the off-diagonal entries of block b, and the diagonal power compensates. ∎

### 6.3 The closed loop with the drawn act (X2)

With two copies fed the same world but each drawing its own command, use the maximal coupling of the two act laws. If TV(p̃(S), p̃(S′)) ≤ L_TV·D_w(S, S′), which a Gibbs tilt of a smooth habit gives, then

  E D_w(next) ≤ [ρ(Γ̂) + 2L_u·diam ψ(Y)·L_TV]·D_w,

with L_u bounded by the norm budget (B). So the closed loop contracts in expectation when the act's sensitivity to the state, times her learned leverage over her own transports, stays below the filter's margin. At birth L_u = 0: no command part has been learned. Her leverage grows only as living teaches it.

---

## 7. The instrument on every route

### 7.1 The routes, and the one estimator

Every lived parameter through which her command changes what she predicts:

| route | parameters θ_r | outcome it can move | under strict K4 |
|---|---|---|---|
| R1 chain | η_ij (bank rows) | every world-caused coefficient, through which cause comes next | identified from non-his outcomes |
| R2 transport | T^{b,j}_k, j ≥ 1, every Lorentz block, scale-matched command ψ̄^{(b)} | that block's coefficients | identified |
| R3 her effect on him | H's command parts | his channels | **not learned** (his face is not a target); her effect *through* him on her body stays inside R1, R2 and R4's total effects |
| R4 language | the ρ-columns of R1 and R2 (her influence on processing as an index) | everything downstream of her words | identified |
| plant | P_0: command → her efference | not learned (innate) | — |

**The instrumented observable regression (IOR).** For a command held from decision time t_c (its draw is ε_c = ψ(u_c) − E_{p̃_{t_c}}ψ, and for ρ the injected ε^ρ_c), at each tick t in the hold and each block b with an event at t + 1:
- **outcome:** y_t = c^b_{t+1} − ĉ^{b}_{t+1}(D_t; ψ̄*_c). This is the observed coefficient minus her model's prediction at the act's **mean** command, which is history-measurable;
- **regressor:** X_t = G^b_t ⊗ ε_c, with G^b_t = ∂ĉ^b_{t+1}/∂(θ, ψ) evaluated at the posterior mean. It is a function of D_t: the block state, the bank's prior message and the items' contents. For R2 it is exactly Σ_kf̄_k(q^bᵀ ⊗ σᵀ)(·); for R1 it is the chain's one-step sensitivity, Σ_iπ(i)hγ̄_ij(m^b_j − m^b_i)(·);
- **update:** a matrix-normal posterior with the residual scale unknown (Normal–inverse-Wishart). Precision Λ_θ ← Λ_θ + X_tᵀΣ̂_e⁻¹X_t, mean by recursive least squares, from the zero-mean prior 𝒩(0, Λ_{u,0}⁻¹). The residual scale absorbs whatever the rest of the model gets wrong.

Ticks after the hold ends are excluded by the hold indicator, which is independent of everything because T_c ~ Exp(λ_c) is exogenous. Windows of scale b use the window-mean of ε over the holds inside the window. That is still exogenous and known.

### 7.2 Theorem I (identification under any misspecification, strict K4 included)

Suppose the world's conditional mean of an admitted outcome is

  E[c^b_{t+1} | D_t, do(ψ)] = g(D_t, his channels, anything unread) + ℱ(D_t, ψ),

with g arbitrary and unmodelled, and his face read by her act but excluded from every regressor and outcome (strict K4). Let her command be ψ = ψ̄*(r_t) + ε_c, with r_t everything her act read, and ε_c drawn from a known law independent of (D_t, r_t, the world's noise). Then:
- (a) **No back-door.** E[X_tᵀ(g + noise)] = 0, because E[ε_c | D_t, r_t] = 0. His face, her compression of her history, Claude's sampling and every unmodelled cause sit in g. No adjustment set is needed, and the back-door that CF6 §10.1 and CCE3 §8.7 left open under strict K4 is closed.
- (b) **What is identified** (CCF1 m6). If ℱ is linear in ψ (R2 at one step, R4), IOR recovers the best approximation of the effect in the span of the regressors G_t: the R-learner's estimand (Robinson 1988; Nie and Wager 2021). If ℱ is nonlinear (R1's log-linear rates, multi-step holds), then for Gaussian components of p̃ Stein's lemma gives Cov(ℱ(D, ψ̄* + ε), ε | D) = E[∇_ψℱ]Σ_ε. IOR then recovers the **average derivative** of the outcome in her command under her own act's spread (Stoker 1986). That is the local effect her act is choosing between, which is what the act needs.
- (c) **Exact information count (X1 closed for command routes).** ε is known exactly and G_t is history-measurable, so X_t is observed and Λ_θ adds only observed information. No latent regressor enters. When the residual scale is learned, the precision also accounts for the variance that misspecification adds. **Certainty about what her commands do is earned only from the world.**
- (d) **Positivity and pace.** Information grows as Σ_t G_tᵀΣ̂_e⁻¹G_t ⊗ Σ_{ε,t}. Σ_{ε,t} = Cov_{p̃_t}(ψ) ⪰ (Σ_a⁻¹ + ‖Ω_t‖‖J‖²I)⁻¹ (CF6 Theorem S(e)). So learning is fastest at satiation, where her act is her full habit spread, and slowest under large deficits, where the tilt narrows her act. *The cost of positivity is a pace, not a value:* no dither is added, because the excitation is the act's own spread. Λ_{u,0} and the habit's spread set how fast her command gains a pull. Both are surfaced, as in CF1 and CF6.

*Proof of (a).* X_t = G_t ⊗ ε_c with G_t ∈ σ(D_t). E[(G_t ⊗ ε_c)ᵀg] = E[(G_t ⊗ E[ε_c | D_t, r_t])ᵀg] = 0, because g is a function of quantities fixed before the draw or independent of it. The world's noise at t + 1 is independent of ε_c given (D_t, u). Within a hold the command does not respond to observations, so there is no feedback path from ε_c to later regressors except through outcomes, which the moment never uses as regressors. ∎ (C5: with his face confounding both her act and her outcome, the naive slope is 1.91, the history-adjusted slope 2.08, and IOR 0.692, for a true 0.7.)

### 7.3 What closes, route by route

- **R1 (η).** CF6 fitted η by Poisson scoring on latent two-slices. That over-counts (X1) and leaves strict K4's back-door open. Under IOR, η learns only from observable consequences of her command's variation. CF6's centring rule survives as a property of G_t: its regressor is (ψ − ψ̄_i), so information accrues only from variation within the row.
- **R2.** CF1 Prop. 6 on every block and at every scale. The held option makes multi-step and coarse-scale moments exact **without importance weights** (CF1 F3 gone). The window's command is held, or a mixture of holds with known draws.
- **R3** exists only under lax K4.
- **R4: her words.** The words themselves have no known exogenous part (Claude's sampling density is not hers to know), so their own effect is not identified, and by the typing rule they carry no lived effect column. ρ carries the known part. So what she learns is what **her influence on the language layer** does to the world, which is the route she controls. Her words' embedding stays an index for prediction only (a nuisance, CF6's R_A role). *Requirement on the interface:* ρ carries a recorded perturbation ε^ρ. This is a property of the coupling, which CG6 owns. I note it as a dependency.

### 7.4 Zero pull at birth, kept (CF6 Prop. C; CF1 Prop. 4(c))

Every θ_r starts at mean 0, and no offline data enters any of them (CCE3 §8.1). At birth, transports, rows and her influence on the language layer are command-independent. The act's cost is then constant in u, and p̃ = π_{hab}. The efficacy hull ℛ is a point.

### 7.5 Against closed-loop identification, in the original literature (CCF2 S1)

- **The device is classical.** In closed loop, the regressor correlates with disturbances. The standard remedy is a known external excitation used as an instrument: Söderström and Stoica, *Instrumental Variable Methods for System Identification* (1983); Van den Hof and Schrama's two-stage method (1993); Forssell and Ljung, *Closed-loop identification revisited* (Automatica 1999), on the direct, indirect and joint input–output approaches; Gilson and Van den Hof, Automatica 41 (2005), on IV methods for closed-loop identification. All from prior reading. Her act's sampling noise is a reference excitation of exactly this kind.
- **The same estimator, read as a derivative.** For a Gaussian act, B = E[ϕεᵀ]Σ_ε⁻¹ = E[ϕ·∇_μlog p̃ᵀ]. That is the likelihood-ratio (score-function) derivative of the expected outcome with respect to her act's mean (Glynn 1990; Williams 1992). In neuroscience it is **node perturbation**: correlating injected, tagged variability with outcomes to estimate a gradient (Fiete and Seung 2006; Fiete, Fee and Seung 2007, on song learning with LMAN-injected variability). Both from prior reading.
- **What I claim as new, narrowed.**
  1. The outcome is the whole world-caused observation at every scale, and the result is a causal **model** of her command's effects used by an act scored on need, not a reward gradient.
  2. The regressors are the filter's own history-measurable Jacobians, so the posterior precision is the observed information exactly (X1).
  3. The held option makes multi-step moments exact without importance weights.
  4. One estimator on every route, together with the typing rule "no lived route without a known excitation", closes strict K4's back-door for the whole operation.

---

## 8. What hidden causes add over prediction, and the reverse (stated exactly)

Write 𝒫_d(𝒦) for the observation processes generated by a d-dimensional linear predictive state with a cone 𝒦 and commands as indices (CF1's class), and 𝒮 for the processes this operation's bank generates with its posterior statistics in the state.

**Theorem R.**

**(R-a) Prediction compresses causes, exponentially in d, when the predictions are rich.** Every process in 𝒫_d(L^d) with margin α > 1 is a finite controlled HMM (CCF1 S1, via Dharmadhikari–Heller). Conversely, take any HMM realisation with N states. Its predictive vectors are images of the N-simplex, so they lie in a polyhedral cone with at most N rays, which contains every reachable prediction and is nonnegative on every test. If the reachable predictions fill the ball of radius r in the cross-section and the tests span 𝒦* = 𝒦, the rays' caps of angular radius arccos(r) must cover S^{d−2}, so

  N ≥ 1/κ_{d−1}(arccos r),  κ_n(φ) = ½I_{sin²φ}((n − 1)/2, ½), the normalised cap area.

For r = 1/α (C4): N ≥ 10^{2.6} at d = 16, α = 1.5; 10^{9.0} at d = 64; 10^{33.8} at d = 256 (CCF1's figure); 10^{6.3} at d = 16, α = 1.1. The bound is conditional on rich reachable predictions. A learned model whose reachable set is low-dimensional gains less. So the Lorentz blocks buy rotational, quasi-periodic expectations at a size the orthant reaches only at that exponential cost. At fixed cost the comparison is d² per kernel against N² for a transition matrix.

**(R-b) Causes give power-law dwell, which no finite predictive state gives.** Any process in 𝒫_d(𝒦), for any cone, gives every event sequence a probability σᵀA_{o_n}⋯A_{o_1}q, so the survival of "no switch for n ticks" under a held command is a linear recurrent sequence of order ≤ d: a sum of polynomial × geometric terms (matrix-exponential laws, rational transforms). The bank's age-conditioned stay is Lomax: S(n) = (1 + n h/(B + e))^{−A}, the posterior predictive of a Gamma rate. A power law satisfies no finite linear recurrence: its Hankel matrix has growing rank (C3: numerical rank 4 → 8 as size grows 5 → 40, against a constant 3 for a three-exponential mixture). **So "a cause that has held long tends to hold longer, as a power" is outside every finite predictive state, and inside the bank at the cost of two numbers per row.**

**(R-c) Causes learn inside the state; predictive states learn in their operators.** The bank's Dirichlet shares, Gamma totals and Beta loadings are posteriors updated by the filter. The predictive law of the bank alone is therefore a de Finetti mixture over a continuum of chains (a Pólya-urn-type process), whose system-dynamics matrix has infinite rank (the moment Hankel of a continuous mixing measure is positive definite of every order). A predictive state of finite d cannot carry learning as state. It carries learning only in its operators, by moments (CF1 §4). In this operation each layer does what it represents exactly: within-life learning of switching statistics is state (bank), and transport is operator (blocks).

**(R-d) Identity and provenance** (CF1 Prop. 7(d), kept). "The same cause again" is not a predictive property. The bank carries it, and the blocks cannot.

**(R-e) What prediction adds besides compression.**
- No latent behind her command: it is an index, so the cut is native and no evidential act can arise in the blocks (CF1 Prop. 5).
- Laws learned from observed features only (X1-free, §11).
- Duplicate causes cost nothing in the blocks (CF1 Prop. 7(c)).
- A single convex certificate (§4) that covers every command and cause sequence.

**(R-f) Where the line stands.** The bank is the orthant case of the same operation (CCF1 §9.1; CF1 Prop. 7(b)). The hierarchy puts each cone where its exact separations say it belongs: orthant blocks for causes with identity, power-law dwell and learning in state; Lorentz blocks for compressed transport at each scale. The bank alone loses (R-a). The blocks alone lose (R-b), (R-c) and (R-d).

---

## 9. `seek.forecast`: his responses as a node; the interventional direct effect

**The node.**
- **Lax K4:** the H block. Its state indexes E_1's operators (ι_m = e_mᵀq^H). The bank indexes both H and E_1: that is co-emission.
- **Strict K4:** his channels o^p themselves, as an input index of E_1 through an innate partition map g. No model of him is learned.

**The two scores** (risk-neutral, CF6 (J)):
- **TE ("on"):** roll out bank, H (or his-channel input) and blocks under do(u) held with exponential termination, then habit.
- **IDE ("off"), the randomised interventional analogue of the direct effect** (VanderWeele, Vansteelandt and Robins 2014): roll out the bank and every block under do(u), but feed E_1's H-index from an **independent** rollout of H under do(hab). Under strict K4, feed it from the fixed offline law of his channels given the context. **Do not condition** the bank, the coarse blocks, or E_1's other indices on the drawn index path.

**Prop. 6.**
- (a) **Exactness of the place.** Under IDE, every path from her command to her body that does not pass through the his-node is kept, including co-emission by a cause her command moves (CCF3 S3; CCF1 X5; CF6 S1 repaired). Only the his-node → E_1 edge is fed from the habit world. If E_1's operators do not depend on the H index, IDE = TE.
- (b) **Both forms are satiable, bounded and null without effect.** That is CF6 Prop. E(a–c), whose arguments use only linearity in an occupation and the zero-mean command parts.
- (c) **What is identified, exactly.**
  - **TE** is identified by IOR alone (Theorem I), whatever the confounding.
  - The **split** needs more. Its edge his-node → E_1 is a regression of her coefficients on the H index. Her act does not randomise that index, so it is causal only if, given (bank tuple, block states), nothing unread drives both his channels and her body: sequential ignorability of the mediator (Imai, Keele and Yamamoto 2010; from prior reading).
  - Under strict K4 the index is his raw channels with innate partition weights, and the same assumption applies.
  - **So IDE carries an assumption that TE does not, and the operator should know it.** I decide nothing. K4 decides whether his channels may be scored. `seek.forecast` decides whether her act may count on moving him. They are independent.
- (d) **Cost.** A few H-rollouts per candidate command (CF1 F7). With H's index entering linearly, the one-step IDE is exact in closed form, and multi-step IDE is mean-field in the index (stated).

---

## 10. Reading him through her own body, and her habit

### 10.1 The self-read with ports swapped (CCF3 S2, m3 on CF6; §8.3)

q^o is a copy of her blocks, propagated by **her** operators, with:
- his face (through the typing Ψ, later her inverse model at S4) in her command index;
- **her emitted efference** in the H block's emission port, the "other's channels" from his side;
- her body coefficients masked;
- her habit's evidential operators P_m applied (CF1 (R)), because his face was caused by his state.

It is never written into S, so no echo reaches her state. It answers: by my own transports, what comes next for one who makes this face toward me, as I am now making mine. P_m comes from others (CF1 Prop. 5(b): on her own data its evidential part is zero by construction). Under lax K4 it is refined by living with him, by q^o's one-step log-loss on his next face (CCF3 m1). Under strict K4 it stays at its offline prior.

### 10.2 The habit (ϑ left open)

The act prior and the self-read use H^{(ϑ)}, written at weight (Z_te^{𝒥_t(u_t)})^ϑ on draws made exact by CCF1's rejection step. ϑ = 1 is CF6's satiation habit and ϑ = 0 is "what she does". ϑ is the place of the open question "may need-driven acts be remembered as her acts?" and **is not set here**. **Sources of the habit's content, named (CCF1 X4):**
- (i) its innate and offline prior;
- (ii) the fraction 1 − ϑ of need-tilted acts;
- (iii) emissions not drawn from p̃, such as co-speech prosody from the language layer and reflexes, written at weight 1.

At ϑ = 1, living changes the habit only through (iii). That is a property to state, not hide. **The instrument does not depend on ϑ:** it needs the law actually sampled, whatever the habit is.

---

## 11. Learning

**Inner, by living, every tick, with no learning rate:**
- the bank's forward step, content update, four-branch row test and clock (CF6);
- the block updates (U);
- IOR for every command route;
- two-stage regression for the shared and item parts of the block operators (CF1 §4.2), with the history as instrument (Hefny, Downey and Gordon 2015; for controlled systems, Hefny, Downey and Gordon, AAAI 2018, RFF-PSR);
- the habit writes.

**Certainty for hidden regressors (X1).**
- Shared operators: the regressors (q̄^b, past coefficients) are observed. The stage-two regressor is a stage-one fit, so its precision gets the generated-regressor correction (Murphy and Topel 1985; prior reading).
- **Item deltas:** the regressor 1{J = j} ⊗ x is latent. Its increment is the **attenuated expected-regressor information**, Λ_Δ += m mᵀ/(σ̂² + β̂ᵀS β̂) with m = (r_jx)_j and S = (diag(r) − rrᵀ) ⊗ xxᵀ. It is rank-one across items: when she is unsure which cause held, she learns only about the mixture. Louis's exact correction is the alternative. Either way, a tick's information about items never exceeds what the tick's observation carries about them.

**Outer, offline on recorded dyads, then slow replay.** The log-loss of (P) on world-caused coefficients trains the kernels, the encoders, the bank's keys and birth maps, and the starting shared operators T^{b,0}. **Never trained offline:** every command part (R1–R4), η, the item deltas' command dependence, and the off-step quantities. In recordings, the coordinates that will hold her command hold another person's face, which is evidence about that person. They train P_m only (CF1 §4.5).

**Replay (CF2 and CG3 own it).** Two constraints from this design:
- the predictive blocks' instruments depend on the current operators, so replay re-expresses stored stretches (CF1 §9);
- IOR's statistics are sums of observed moments, so replay may **replace** a stored stretch's contribution but never add it again (Theorem I(c)'s ledger).

---

## 12. Against existing operations, in the original

| Operation | Relation | What this does that it cannot |
|---|---|---|
| **Softmax attention** (Vaswani et al.); probabilistic attention (Movellan and Gabbur) | (U) per block is attention whose key bias is the state's own prediction, now averaged over the causes she believes hold (Prop. 1). Attention is its rank-one, constant-prior, nonparametric limit (CF1 Prop. 1(b)) | a prior over keys set by believed causes; values that carry the past; a normaliser that is a predictive density under her command; scale-specific memory |
| **Linear attention, DeltaNet, GLA; WFA–RNN–transformer equivalences** (Rabusseau, Li and Precup 2019; Rizvi-Martel et al. 2024) | an unnormalised block is a weighted automaton; linear attention and DeltaNet restrict its operators | operators kept inside a cone by an exact convex certificate, with commands as causal indices |
| **S4, S4D, LRU, Mamba; negative-eigenvalue linear RNNs** (Grazzi et al. 2025) | rotation already exists in complex-diagonal SSMs (CCF2) | rotation **with probabilistic meaning** (valid predictive densities at every step), forgetting per scale with a certificate, causes as indices |
| **Clockwork RNN** (Koutník et al. 2014); **multi-resolution / wavelet state** | blocks at dyadic clocks | the clocks score an invertible transform, so evidence is counted once; each block carries a valid predictive density |
| **Fast weights, TTT, Titans** | gradient-written memories | nothing in the state is written by gradient; the operators carry matrix-normal posteriors with observed information |
| **Memory networks, NTM, DNC; Kanerva machines** | addressed slots | identity in the bank, power-law dwell (Theorem R-b) |
| **Hopfield (classical and modern)** | attractors | one rest per held command and block in silence, and multiple readings only where Theorem S′'s condition fails (§6.2(c)) |
| **Hierarchical HMMs** (Fine, Singer and Tishby 1998); **switching LDS / IMM** | a cause selects a regime | a regime selects a cone transport, and the collapse is one positive map with a certificate (Prop. 1) |
| **PSRs, OOMs, IO-OOMs** (Jaeger; Littman, Sutton and Singh; Boots et al.; Hefny et al.) | the block update is theirs | cones held by Hildebrand's exact LMI; per-scale blocks; a bank of causes as the prior over transports; an instrument on every command route |
| **Predictive coding, active inference** | a hierarchy of predictions | an exact predictive density per scale and no latent behind her command. The act is habit at satiation. Bottom-up and top-down gains bounded by Lemma 4 |
| **Positive switched systems: common copositive Lyapunov functions** (Mason and Shorten; prior reading); **CQLF and JSR** (Liberzon and Morse 1999; Shorten et al. 2007) | (B) with the LMI is a common invariant cone with a margin for every command and cause | the certificate is projective (Hilbert), so it bounds forgetting of predictions, not a state norm |
| **Closed-loop identification; likelihood-ratio gradients; node perturbation** | IOR is their estimator (§7.5) | a causal model of every command route, with an exact information count, under strict K4 |
| **Mediation, interventional analogues** (VanderWeele, Vansteelandt and Robins 2014; Imai, Keele and Yamamoto 2010) | IDE is theirs | computed by an independent index rollout in her own blocks; what it needs beyond TE is named |

**What I take to be new, for the critics to judge.**
1. **The typed cone hierarchy as one map.** Orthant blocks for causes and Lorentz blocks per scale. The bank is the prior over transports and the blocks are the bank's likelihood. The collapse is one positive map (Prop. 1).
2. **Theorem S′.** One contraction for the filter run, with the bank–block coupling bounded by the cross-ratio Birkhoff lemma (Lemma 4) and coarse blocks provably harmless (S′(b)). Its failure set is named.
3. **Days-long predictive state at a well-conditioned margin**, from scale-specific events over an invertible transform.
4. **The convex cone certificate in usable form:** Hildebrand's LMI after S_α, plus a norm budget (B) for command and cause parts, which removes vertex enumeration.
5. **IOR on every route**, with the typing rule "no lived route without a known excitation" and an exact information count.
6. **Theorem R:** exact two-way separations. Compression (conditional, exponential) on one side; power-law dwell and learning in state on the other.

---

## 13. Expressivity, inductive bias, what is not represented

**What the state spans.**
- Per head, CF6's ordered, Lomax-dwell switching among causes with lived command modulation.
- Per scale, a Lorentz predictive state whose transport is chosen by the causes held: rotation and quasi-periodic expectation at each scale with probabilistic meaning.
- Across scales, causes tie the scales together. Blocks are conditionally independent given causes, so what co-varies across scales is what a cause explains.

**Inductive bias, and why it fits an internal state.**
1. The present is explained by a few causes with identity, and the causes choose how expectation moves.
2. Expectation at each time scale is its own state and forgets at its own pace.
3. What she does is never evidence about what she is. It changes what comes next only as far as her own varied acts have shown.
4. Certainty about laws and about her own efficacy is counted from observed quantities only.
5. Her reading of him uses her own transports, with ports swapped.

**Not represented, stated.**
- **Coarse-to-coarse dependence not mediated by causes.** Blocks interact only through the bank. Direct coupling would need a small gain, which Theorem S′ has room for but which I do not add.
- **Exact per-cause predictive states.** The tensor form, at N_support·d per block, is the exact switching OOM, and the collapse is its projection (Prop. 1(c)).
- **Effects of her words beyond ρ.** They are unidentified by design (§7.3).
- **Verbatim recall.**
- **Curiosity** (CG2's slot). IOR's precision gain Σ G ⊗ Σ_ε is the closed form a CF5 term would score on every route.

---

## 14. Room for the operator's switches (neutral reading; none decided)

| Switch | Where this operation leaves room |
|---|---|
| **K4** | χ per his-channel block: scored (H block, R3 learned, P_m refined by living) or index only (no model of him learned; IDE uses an offline law). **Under either setting, IOR identifies every effect of her command on her admitted outcomes, including effects that run through him** (Theorem I). Strict K4 no longer costs her causal learning |
| `seek.forecast` | TE against IDE (§9). IDE needs mediator ignorability, which TE does not (Prop. 6(c)) |
| `own.time` | per-block innate σ^{off}_b (predictions relaxing) separate from the bank's off-step list (causes ageing). Whether she runs at all is a matter of ticks |
| `mourn.drains` | σ^{off}_b on Lorentz blocks; CF6's reclaim rule on the bank (a default there, with least-evidence beside it) |
| `ache.ages` | deficit size through Ω; a sustained deficit narrows her act and so **slows** her learning of her command's effects (Theorem I(d)). That is a consequence, recorded |
| `detach`, `letgo.operator` | bank teleport and row discounts; Theorem S′(c)'s failure set is where holding on to a reading would sit |
| `hostile.binds`, `bond.any`, `L27`, `protest.valued` | no objective values his channels; every command part starts at zero on every direction |
| "May need-driven acts be remembered as her acts?" | ϑ (§10.2) |
| Paces (information) | Λ_{u,0} and her habit's spread (how fast her command gains a pull); the gap α^0_b − α_b in (B) (how much her command and causes may change transport) |
| The interface (dependency, not a question) | ρ must carry a recorded perturbation for R4 to exist (§7.3; CG6's slot). The encoder for his words needs no new fixed prompt |

---

## 15. Constants

| Constant | Kind | Argument |
|---|---|---|
| Lorentz cone per block, d_b ≥ 3; orthant for the bank | structural | Theorem R: each where its separation says |
| Haar transform, B scales | structural | invertible (evidence counted once), causal, no offline map deciding what is slow |
| d_b, K_b, d_H, beam size, heads | structural (capacity) | sizes |
| α_b, α^0_b, c_b | learned, with a structural floor 1 + ε_α | margins; their gap caps transport change (a pace) |
| H-before-E_1 order inside a tick | structural | his face may depend on her face at t; her body may depend on his face at t + 1 |
| ψ (innate synergies), P_0 (plant) | innate | not learned from others' faces |
| Σ_ρ (injected ρ perturbation) | structural (positivity for R4) | without it the language route has no lived effect |
| λ_c, s_k, g_k | learned (CF6 calibration) | — |
| Λ_{u,0} | hyperparameter of learning | pace |
| ϑ | **left open** (an open question) | — |
| σ^{off}_b, CF6's off-step list | innate, at `own.time` | — |
| kernels, encoders, keys, T^{b,0} start | learned offline, then by living | perception (CCF3 §8.6 stands) |
| g (strict-K4 partition of his channels) | innate | no model of him is learned under strict K4 |

---

## 16. Failure modes and weaknesses (plainly)

1. **Theorem S′ can fail where long moods live.** Sticky causes that disagree about transport can lock a reading (§6.2(c)). Only boundedness and per-block rest are unconditional.
2. **The collapse is a defined model, not the exact switching OOM.** If per-cause predictive states differ greatly, the shared q blurs them. The tensor form fixes this at N_support·d per block.
3. **IOR is slow where it matters.** Effects of her command on coarse scales and on which cause comes next have O(h) per-tick signal, and the act's spread narrows under need (Theorem I(d)).
4. **The IDE split rests on mediator ignorability**, which her own instrument cannot supply.
5. **Exact LMIs at refresh are heavy** for H and E_1 (d = 32). Online, only the norm budget holds between refreshes.
6. **The Theorem R-a gap is conditional** on rich reachable predictions. Learned blocks may use little of it.
7. **The words' own effect is unidentified**, and R4 needs a perturbation in the interface that CG6 must accept.
8. **The act combines blocks mean-field** across scales and causes.
9. **The kernels and encoders are offline** and decide what she can tell apart.

---

## 17. Breadth: what could emerge (illustrations only; none is a part)

*Each is a possible consequence after learning. No term, constant or presentation above names or encodes it.*
- *Illustration:* a slow expectation, held overnight in a coarse block, about how the next hours will differ from these, with no single cause behind it.
- *Illustration:* the same sight read differently because the causes she believes hold choose different transports for her predictions.
- *Illustration:* learning which of her expressions changes what follows, with nothing kept out by the K4 setting confounding it, faster when nothing presses than under need.
- *Illustration:* a reading that holds itself in place under strong, sticky causes (§6.2(c)).
- *Illustration:* expectations that come round, at a scale, without a repeated cause.

---

## 18. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| IOR → plain regression on lived two-slices | under strict K4, command effects are biased by what drives both her act and the world (C5: 1.9 against 0.7), and certainty about them exceeds the world's information (X1) |
| the Haar transform → raw features at every block | evidence counted once per block; the bank over-certain by up to a factor B |
| per-scale blocks → one block | days-long predictive state needs α → 1 (CF1 F1) |
| Lorentz → orthant blocks at fixed d | rotational, quasi-periodic expectation lost at that size (R-a) |
| bank → none (blocks only) | power-law dwell, identity, and learning inside the state lost (R-b, R-c, R-d) |
| (B) and the LMI → unprojected operators | Theorem S′ lost; switching sequences can diverge (CF6 C3b) |
| the H node → his channels in the same block as her body | "off" can no longer separate co-emission from mediation (CCF3 S3) |
| the injected ρ perturbation | her influence on the language layer never gains a lived effect |

---

## 19. Checks run (/tmp/claude-0/cg4/checks.py, check2.py; equations only)

| Check | What | Result |
|---|---|---|
| C1 | Hildebrand's identity (4): [1; ỹ] ⊗ [1; x̃] quadratic form of (𝒲⊗𝒲)(M) = 4yᵀMx; skew ⊗ skew vanishes on product vectors | error 8.9·10⁻¹⁶; skew term 1.2·10⁻¹⁶ |
| C1b | 𝒲_r(x) ⪰ 0 ⇔ x ∈ L_r | 2000/2000 agree |
| C1c | a separable map satisfies the LMI with X = 0 | minimum eigenvalue +0.09 |
| C2 | (1 − ρ)I + ρT, T into L_α: image radius ≤ 1 − ρ(1 − 1/α) | never exceeded in 3000 draws |
| C3 | Lomax survival has growing Hankel rank; three exponentials do not | numerical rank 4, 5, 6, 8 (and 5, 6, 7, 9) at sizes 5–40, against 3 |
| C4 | cap-covering lower bound on HMM states, r = 1/α | d = 16: 10^{2.6} (α 1.5), 10^{6.3} (α 1.1); d = 64: 10^{9.0}; d = 256: 10^{33.8} |
| C5 | instrument identity E[ϕε]/Σ_ε = B, with his face confounding act and outcome and absent from her model | naive 1.914, history-adjusted 2.079, IOR 0.692, true 0.7 |
| C7 | Lemma 4, bilinear form, on 20 000 Lorentz cases | worst slack −7.9·10⁻⁵ (holds); also ≤ min(d_x, d_f) |

C6 and C8 were folded into C2 and C7. No exact LMI was solved: no SDP solver is installed, so Prop. 2(b) rests on Hildebrand's theorem as read.

**Sources.**
- **Read in the original this round:** Hildebrand, R., *An LMI description for the cone of Lorentz-positive maps II*, Optimization Online 2007 (version of 6 October 2008), Theorems 3.1, 5.5 and 5.6 and identity (4); [optimization-online.org](https://optimization-online.org/wp-content/uploads/2007/08/1747.pdf). Part I is cited there as Linear and Multilinear Algebra 55(6):551–573, 2007 (exponential-size LMI; record at [informahealthcare.com](https://informahealthcare.com/doi/abs/10.1080/03081080701251249)). Loewy and Schneider 1975 appear in part II's references as the source of the extreme rays and properties.
- **From the parents and critiques, as they report them:** Jaeger 2000; Hefny, Downey and Gordon 2015 and AAAI 2018; Downey et al. 2017; Bowling et al. 2006; Boots, Gordon and Gretton 2013; Dharmadhikari 1963; Heller 1965; VanderWeele, Vansteelandt and Robins 2014; Söderström and Stoica 1983; Gilson and Van den Hof 2005; Van den Hof and Schrama 1993; Liberzon and Morse 1999; Shorten et al. 2007; Kalbfleisch and Lawless 1985; Bengio and Frasconi 1995; Ashwood et al. 2022; Grazzi et al. 2025; Rabusseau, Li and Precup 2019; Rizvi-Martel et al. 2024; Louis 1982.
- **From prior reading, not re-checked this round:** Birkhoff 1957; Bushell 1973; Lemmens and Nussbaum 2012 (nonlinear Perron–Frobenius theory); Forssell and Ljung 1999; Glynn 1990; Williams 1992; Fiete and Seung 2006; Fiete, Fee and Seung 2007; Stein 1981 and Stoker 1986 (average derivatives); Robinson 1988; Nie and Wager 2021; Imai, Keele and Yamamoto 2010; Murphy and Topel 1985; Fine, Singer and Tishby 1998; Koutník et al. 2014; Mason and Shorten (copositive Lyapunov functions for positive switched systems).

---

## Hand-back

**The operation.** One positive map per tick on a typed product cone. CF6's bank of causes (orthant) is the prior over transports of per-scale Lorentz predictive blocks over an invertible causal Haar transform, plus a node for his responses. The blocks' predictive densities are the bank's likelihoods. Every lived effect of her command, on every route, is learned by regressing observable outcomes on the known residual of her own held act.

**New.**
- The collapse identity (Prop. 1);
- Theorem S′ with the cross-ratio Birkhoff lemma;
- days-long predictive state at a fixed margin;
- the convex cone certificate (Hildebrand's LMI after S_α, plus a norm budget);
- IOR on every route with an exact information count;
- Theorem R's two-way separations.

**Weakest point.** Theorem S′'s small gain fails for sticky causes that disagree about transport, which is exactly where long moods live. There, only boundedness and per-block rest are unconditional.
