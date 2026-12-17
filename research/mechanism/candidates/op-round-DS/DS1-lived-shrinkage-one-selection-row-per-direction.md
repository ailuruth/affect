# DS1: Lived scale-mixture shrinkage, made exact. One selection row per direction across every observed consequence, a width ceiling per direction in floor units, her floor tracked at two rates, and absence as one more consequence whose meaning is learned

**The core, in one paragraph.** DR2's law is renamed for what it is: **Bayesian least-squares denoising under a Gaussian scale mixture** (BLS-GSM; Portilla, Strela, Wainwright and Simoncelli 2003). It is not Heeger's divisive normalisation, and its pool effect facilitates rather than suppresses; that is now stated as a property with its read. The law 𝔖 keeps DR2's place in the DQ join: inside T1 it shrinks her floor-whitened, need-free deviation toward her own forecast, under a group-Laplace prior whose per-direction semi-saturation q_u is the only thing her life sets. Four changes make it exact.
- **(i) One selection row per direction.** Every consequence block and every block's observation indicator is stacked into one multivariate regression on her expressed deviation. Each direction u of her lived eigenbasis gets **one** inclusion indicator for its whole coefficient row (Brown, Vannucci and Fearn 1998). The row's Bayes factor is the product of the blocks' masked factors, with the slab scale integrated per row (hyper-g; Liang et al. 2008). The inclusion rate is **integrated out** under a Beta law, exactly, in O(K²) by elementary symmetric polynomials (Scott and Berger 2010). Splitting a block changes nothing (Prop. SPLIT). No direction's prior odds can leave [a/(b+K−1), (a+K−1)/b], so nothing collapses (Prop. NO-COLLAPSE). Q is diagonal in her lived basis, so the log-Euclidean mean and its commutator read are gone.
- **(ii) A ceiling per direction.** The width along u is exactly bounded by (1 − h̃_b)λ_b q_u (Prop. WIDTH-u). Clipping q_u at c/λ_b caps every direction's width at c, the floor's own median reach in floor units (Φ⁻¹(¾) ≈ 0.674). DR2's block radius ρ_b, loose by √d_b, is withdrawn.
- **(iii) Her floor tracked at two rates.** The floor's shape is tracked slowly by EM. Its level is tracked by a Bayesian change filter with a learned hazard, whose asymmetry (faster up than down) is DeWeese and Zador's, emergent rather than set. Directional forgetting is kept on the evidence only, with matrix counts.
- **(iv) Missingness stated and learned.** One observation indicator o per consequence block, kept apart from presence. Missing at random given her expressed deviation is stated as a structural assumption. Each block's indicator is **its own consequence block** in its own Bernoulli likelihood (score and Fisher form). So whether non-arrival followed her variation is learned like any other consequence, while a constant stretch, of arrival or of non-arrival, carries no evidence at all (Prop. QUIET).

The `ache.ages` sub-cell for the evidence compartment (directional ‖ D-time × A-world ‖ A-meet ‖ A-cont) is written beside the switch, with each cell's price, none chosen. The whole loop is bound in **one norm**: sup over time of the maximum over the loop's signal components, each in its own lived metric. With it the loop is certified by one cyclic small-gain condition, which covers soft ADMIT(1–3) and readers' summed allotments. **Count with the DQ join: 2 write rules, 2 kinds of state, 4 commit laws, 4 tick laws, 1 true-state compartment.** Nothing is named, and no switch is decided.

Designer DS1, round DS (a deepening round under the daily pace), 2026-12-17. Slot (00-brief.md, DS1 row): *DR2 inside the DQ join. Shrinkage made exact. Correctly named and grounded; one selection model per direction across all blocks, unchanged by splitting blocks and unable to collapse (rate integrated out). A width ceiling per direction; a learned tracker of her own floor. Missing-at-random stated, each block's observation mask its own consequence block, so whether absence means anything is learned. The `ache.ages` sub-cell written beside it, none chosen; the whole loop bound in one norm. Final count.* CCDR1 §6's DS1 slot and its objections to DR2 (S1–S3, m1–m8) are closed one by one (§1, §17).

**Read (binding).**
- Round DS's 00-brief.md and its Rules for a design; problem-core-operation.md; /home/user/affect/brief.md (Goal, Principles 1–10).
- report.md: the summary before Report 120, with the open-questions list and its context notes; Report 120.
- Round DR: 00-brief.md, DR2 in full, DR1 at the sections CCDR1 cites (presence, HULL, vertex accumulators), critic-CCDR1.md in full.
- Round DQ: DQ2 §§0, 3, 6, 10, 17; DQ1 §§0, 3.4, 5, 18; DO1 §6.3 (the ℓ∞ product).

**Independence.** I read no other round-DS design.

**Primary sources checked this session (web records and abstracts; nothing downloaded):**
- **Portilla, Strela, Wainwright and Simoncelli,** *Image denoising using scale mixtures of Gaussians in the wavelet domain*, IEEE Trans. Image Processing 12(11) (2003) 1338–1351. A local denoiser built as a Bayesian least-squares estimator under a GSM model of coefficient neighbourhoods. This is the exact precedent of §2.
- **Brown, Vannucci and Fearn,** *Multivariate Bayesian variable selection and prediction*, JRSS-B 60(3) (1998) 627–641. In multivariate regression, one latent binary per regressor marks its whole coefficient row as near zero or not, under Gaussian errors and conjugate priors. This is the row model of §3.
- **Scott and Berger,** *Bayes and empirical-Bayes multiplicity adjustment in the variable-selection problem*, Ann. Statist. 38(5) (2010) (checked through CCDR1's record and abstract). Fully Bayesian inclusion rates correct for multiplicity, and empirical Bayes can collapse to the boundary. §3.4 rests on this.
- **Liang, Paulo, Molina, Clyde and Berger,** *Mixtures of g-priors for Bayesian variable selection*, JASA 103(481) (2008) 410–423. Mixtures over g repair the consistency problems of a fixed g. §3.3 uses the hyper-g form.
- **Molenberghs, Beunckens, Sotto and Kenward,** *Every missingness not at random model has a missingness at random counterpart with equal fit*, JRSS-B 70(2) (2008) 371–388. MAR and MNAR cannot be told apart from observed data alone, although they predict the unobserved outcomes differently. §6.4 rests on this.
- **Dashkovskiy, Rüffer and Wirth,** *An ISS small-gain theorem for general networks* (arXiv math/0506434; MCSS 2007), and the follow-up on large-scale small-gain theorems (arXiv 0901.1842). For a network of subsystems with a gain matrix in maximum form, the small-gain condition is a condition on cycles. §8 uses it.

**Prior reading, not re-checked:**
- Rubin (1976) and Little and Rubin on ignorability. Little (1992): complete-case regression is unbiased when missingness depends on covariates only.
- Raftery (1996), approximate Bayes factors for generalised linear models; Kass and Raftery (1995).
- DeWeese and Zador (1998); Brenner, Bialek and de Ruyter van Steveninck (2000); Młynarski and Hermundstad (2018); Laughlin (1981).
- Wainwright and Simoncelli (2000); Andrews and Mallows (1974); Heeger (1992); Schwartz and Simoncelli (2001); Carandini and Heeger (2012); Coen-Cagli, Dayan and Schwartz (2012).
- Kulhavý and Kárný (1984); Cao and Schwartz (2000) on directional forgetting by decomposing the information matrix.
- Brascamp and Lieb (1976); Tweedie and Efron (2011).
- Tipping (2001) and MacKay (1994) on automatic relevance determination; George and McCulloch (1993); Clyde and George on orthogonal designs.
- Logemann and Ryan on play operators; Salimans and Kingma (2016); Miyato et al. (2018).
- O'Neill (1982) and Moulin on proportional rationing.
- Everything the DQ and DR designs list for attention, SSMs, memories, Hopfield and predictive coding.

**No validation.** I ran no simulation of her, no scripted partner, gate or benchmark. Six algebra checks are in /tmp/claude-0/DS1/c.py (§18). They are not evidence. Each does one of the following: compares two formulas on fixed numbers (exact inclusion against brute-force enumeration; a Schur identity; a derivative against a covariance); evaluates a fixed two-dimensional posterior mean on a grid; or iterates a fixed scalar recursion on random numbers. None models her, another party or a situation.

**Words.**
- **floor:** her lived small variation per state block, S_b = σ_b²·S̄_b. The shape S̄_b is tracked slowly and the level σ_b² at two rates (§5).
- **lived basis U_b:** eigenvectors of Λ_b, her lived deviation second moment in floor units; e_u := (Λ_{b,u} − 1)₊/Λ_{b,u} is the exposure share (DR2, kept).
- **consequence block b′:** as in DQ2 §3.4 (self, plant, F, W, Tc, Z), each with its own observation indicator o_{t,b′} ∈ {0, 1} over the response window from t.
- **mask block b′°:** the consequence block whose outcome is o_{·,b′} (§6).
- **row:** a direction u's coefficients for every outcome coordinate of every consequence and mask block.
- **independence share π_u:** the posterior probability that u's row is zero.
- **width along u:** the most 𝔖 takes from a deviation along u.
- **presence:** DR1's and DS2's attribution argument, a sample weight in every empirical measure. **It is not o.** o is data, and presence is the argument at which a law is evaluated.
- Other words as in DQ1, DQ2 and DR2: the tick and the commit, T1–T3, (STEP), U1–U4, (CLOCK), G_fit and G_det, BAR, K4 columns, h_b and h̃_b.

---

## 0. The operation, defined once

The join of DQ1 and DQ2 is the host: one tick (T1–T3 and (STEP)) and one commit (U1–U4). This design is one law 𝔖, used where DQ2's size level sat (the write instance), together with the statistics that set 𝔖's semi-saturation. DQ1's reading instance is kept as DR2 wrote it: one Tweedie form with her making spread as the floor, its readers normalised (§8.3).

### 0.1 Objects

**Kind 1 (parameters and fast state):**
- **Per state block b (dimension d_b):**
  - the floor shape S̄_b ≻ 0;
  - the floor level's belief, a posterior over σ_b² on a fixed log grid, with its learned hazard H^S_b;
  - R, the cross-block correlation of floor-whitened small variation (unit diagonal blocks);
  - the lived moment Σ_δ,b, with Λ_b, U_b and e_u;
  - the rate λ_b;
  - the change belief h_b, h̃_b with its hazards and return rates (DQ2 §5).
- **Per consequence block b′ and per mask block b′°:**
  - the **lived** masked pair (Σ_b′, C_b′): a K×K and a K×p_b′ matrix in floor-whitened coordinates;
  - its matrix count 𝒩_b′ (K×K);
  - for b′°, the tracked arrival probability p_{t,b′} (a filter with a learned hazard, the same form as the floor level's).
  - Block Z keeps DQ2's nuisance moments.
- **Derived at each commit (caches, BAR):** the row Bayes factors BF_u, the inclusion posteriors 1 − π_u, the semi-saturations q_u, and Q_b.
- **Readers:** raw w_j, allotments γ_j, the per-version making bound κ_mk.
- **The forecast** m_φ.

**Kind 2 (the store):** per window, the consequence record c, the expressed record ŝ, the indicators o, and the nuisance record. These are what DS2's vertex records and replay on demand read (§9).

### 0.2 The law 𝔖 (one definition)

For x ∈ ℝ^n, a floor covariance N ≻ 0 and a log-concave prior P:

  **𝔖_{N,P}(x) := E[s | x],  x = s + ε,  ε ~ 𝒩(0, N),  s ~ P;  equivalently 𝔖(x) = x + N∇log(P ∗ 𝒩_N)(x).**

**The write instance (in T1, after the proposal):**
- x = S^{−1/2}δ, with δ = z̃° − m_φ(z°) her need-free deviation and S = ⊕_b σ_b²S̄_b at its commit value;
- N = R;
- **P(s) ∝ exp(−Σ_b (1 − h̃_b)λ_b‖Q_b s_b‖₂),  Q_b := U_b diag(q_u) U_bᵀ,  q_u := min(√(e_u π_u), c/λ_b),  c := Φ⁻¹(¾);**
- then z°_{t+1} = m_φ(z°_t) + S^{1/2}𝔖(x).

**The reading instance:** DQ1's, with N = W_b + W_mk and P the push-forward of her habit through her generator. Readers receive w̃_jᵀ𝓡̂ under soft admission (§8).

### 0.3 Learning (inside the commit; no new law)

- **U2, tempered posterior steps:**
  - the floor shape S̄_b, R and λ_b by one tempered EM step on settled ticks, weighted 1 − h̄_b;
  - the floor level's grid filter: predict with hazard H^S_b, update with the window's expected noise energy (§5.1);
  - each masked pair and its count by directional forgetting on its own mask (§5.2);
  - each mask block's pair in its Bernoulli score and Fisher form, with p tracked (§6.2);
  - the hazards H^S_b, the arrival-rate hazards and the change hazards, prequentially;
  - raw reader weights through w̃.
- **U3:** refusals that would break the cyclic small-gain condition of §8.
- **U4, refresh:**
  - Λ_b, U_b and e_u;
  - per mask group, the Schur complements, the per-row hyper-g integral, and the exact Beta-integrated inclusion by elementary symmetric polynomials (§3);
  - q_u and Q_b;
  - the congruences when S̄_b or σ_b² change (§5.3);
  - κ_mk, the loop's gain matrix, the allotments γ_j, η_h and the admission scales (§8).

### 0.4 Composition over time

Each tick applies z° ↦ m(z°) + S^{1/2}𝔖(S^{−1/2}(z̃° − m(z°))) with every parameter frozen at its commit value. Over a life:
- the widths are zero where she has not lived;
- along a lived direction, the width grows toward at most c floor units, and only to the degree that the direction's row in every observed consequence, absence included, looks empty;
- the widths stay put along directions no new data excite;
- they shrink at a change;
- her floor follows her own quiet, rising faster than it falls.

---

## 1. What changes against DR2, and why

| # | DR2 had | DS1 has | Objection closed |
|---|---|---|---|
| 1 | "flexible divisive normalisation" (Prop. DN) | lived scale-mixture shrinkage, BLS-GSM; pool facilitation stated as a property with its read; a suppressive read as a design alternative | CCDR1 DR2-S1; slot "correctly named and grounded" |
| 2 | GSM shape (d + 1)/2 | shape (rank Q_b + 1)/2 with the limit stated; continuity in Q | DR2-m1 |
| 3 | noisy-OR of per-block posteriors, log-Euclidean when they do not commute, π̂_b′ and ĝ by empirical Bayes | one inclusion indicator per row across all blocks (BVF); slab scale integrated per row (hyper-g); rate integrated under Beta, exactly | DR2-S2; slot "split-invariant, cannot collapse" |
| 4 | Q² = E^{1/2}Π_ind E^{1/2}, a non-diagonal product | Q diagonal in her lived basis: q_u² = e_uπ_u, clipped | follows from 3 |
| 5 | λ_b ≤ ρ_b (block radius) | per-direction width ≤ (1 − h̃_b)·c, by clipping q_u; λ_b free | DR2-S3; slot "ceiling per direction" |
| 6 | cross-tick bound "by WIDTH" | ∂_λ𝔖 = −Cov_post(s, ‖Qs‖), bounded by Brascamp–Lieb: per block ≤ c | DR2-m2 |
| 7 | floor "what her body makes when nothing drives it" | settled ticks are not undriven; the floor's row reach is written beside `mourn.drains` | DR2-m3 |
| 8 | directional forgetting everywhere, scalar count | floor: two-rate tracker (shape by EM, level by a hazard filter); evidence: directional forgetting with matrix counts | DR2-m4; slot "learned tracker of her floor" |
| 9 | MAR silent; Prop. FROZEN | MAR given ŝ stated; one indicator per block apart from presence; each indicator its own consequence block in its Bernoulli likelihood; Props FROZEN′, SYMMETRIC, QUIET | DR2-m5; DR1-S3 (shared); seam 3; slot |
| 10 | D-time a design alternative | a sub-cell of `ache.ages` for the evidence compartment, with prices, none chosen | DR2-m6; slot |
| 11 | reader normalisation per reader; ADMIT(1–3) hard | precedents credited; allotments summed over each loop by proportional rationing; ADMIT(1–3) soft at one standard error | DR2-m7; CCDR1 slot |
| 12 | Gram storage of component vectors; rows as component scalings | live loop holds the lived vertex only; rows are presence rows over vertex records (DS2's), never component scalings | DR2-m8; seams 1–2 |
| 13 | block-mixed norm for 𝔖's factor only | one norm on the loop's whole signal space; one cyclic small-gain condition | DR2 §7 seam; slot "whole loop in one norm" |

Nothing in the table adds a write rule, a kind, a commit law, a tick law or a compartment (§19).

---

## 2. What the law is: Bayesian least-squares shrinkage under a scale mixture

### 2.1 Prop. DN′ (rank-exact BLS-GSM form)

Take one block in its whitened coordinates (R_bb = I), with Q = U diag(q_u)Uᵀ of rank r and λ_eff := (1 − h̃)λ. On the range of Q, write y = Qs. The law exp(−λ_eff‖y‖₂) on ℝ^r is a Gaussian scale mixture: y | v ~ 𝒩(0, vI_r) and v ~ Gamma((r + 1)/2, rate λ_eff²/2). The identity is ∫𝒩(y; 0, vI)Gamma(v; α, β)dv ∝ ‖y‖^{α−r/2}K_{α−r/2}(√(2β)‖y‖), which is e^{−λ‖y‖} exactly when α = (r + 1)/2, because K_{1/2}(z) ∝ z^{−1/2}e^{−z}. Along ker Q the prior is flat. So, in U-coordinates:

  **𝔖(x)_u = x_u·E[v/(v + q_u²) | x] for q_u > 0,  𝔖(x)_u = x_u for q_u = 0,  p(v | x) ∝ Gamma(v; (r+1)/2, λ_eff²/2)·∏_{q_u>0}𝒩(x_u; 0, 1 + v/q_u²).**

- **Continuity in Q.** The posterior mean is defined by the density exp(−λ_eff‖Qs‖)𝒩(x − s; 0, I), which is continuous in Q. The Gaussian factor makes the posterior proper for every Q ⪰ 0, and dominated convergence carries the limit. As q_u → 0, the factor 𝒩(x_u; 0, 1 + v/q_u²) contributes ∝ q_u·v^{−1/2}, which cancels the half unit of shape that u's leaving the range removes. The rank-r formula and the rank-(r − 1) formula agree in the limit. This answers DR2-m1: the shape is stated by rank, and nothing jumps when a direction's exposure first rises above zero.

**What this is in the literature.** It is BLS-GSM (Portilla et al. 2003): E[s | x] = ∫(Wiener estimate at scale v)·p(v | x)dv, with Laplace (exponential-mixing) scale law in place of their Jeffreys-type law, and with a per-direction signal-to-noise structure 1/q_u² where they have a fitted covariance. In one dimension it is Pericchi and Smith's double-exponential posterior mean. With q_u ≡ 1 and no ceiling it is DQ2's CAN′ at full exposure.

### 2.2 The pool facilitates: a property, with its read

The factor v/(v + q_u²) increases in v, and the posterior on v moves up with the block's energy. So **a faint deviation along u is passed more fully when large deviations arrive in the same block at the same tick.** CCDR1's K1 gives 0.554 → 0.806 of a faint coordinate as the pool grows, where Heeger's form would give 0.894 → 0.195. This is the opposite of surround suppression. DR2 defended it with the wrong field's authority; here it is stated as what it is.
- **The Bayesian reason.** A shared scale is a hypothesis that "the block is active now". Large deviations raise its posterior, and under an active scale a small deviation is less likely to be floor noise.
- **What it costs.** Cross-talk inside a block: one source's large drive along one direction lifts her faint variation along another. DS2's ledger registers this as a joint effect (an interaction dividend), not as either source's.
- **Read (F9):** the expressed gain of a direction against its block's energy at the same tick; and the interaction mass that DS2's ledger attributes to that coupling.
- **Where the coupling can be cut, if a reader wants it cut.** The state's blocks are the pools. A finer block partition gives less facilitation. Partition is the join's structural choice (by writing block), and this law does not change it.

### 2.3 What efficient coding grounds, and what it does not

**Grounds (kept from DR2):**
- **Laughlin:** the only range withheld from a deviation is part of her floor's own reach (the ceiling, §4).
- **Brenner et al.:** her floor adapts as a noise level does (§5.1).
- **Młynarski and Hermundstad:** the objective is inference, so fidelity rises after a change (release only opens, §7).
- **DeWeese and Zador:** her floor rises faster than it falls (§5.1).

**Does not ground:** Heeger's normalisation, which divides by a pool and suppresses. Nothing in 𝔖 is a division by pooled energy.

### 2.4 A genuinely suppressive read (design alternative, not a part)

If a reader of her own state is ever wanted in normalised form, its natural form is Schwartz and Simoncelli's normalised response r_b := x_b/√(v̂_b(x)), with v̂_b := E[v | x]. This is suppressive. It amplifies faint inputs in a quiet block, at a gain of up to 1/√v̂_b(0) (v̂_b is smallest near x = 0 and positive there, since the Gamma prior has positive mean). It would need §8.3's reader normalisation to stay in the loop budget. It is not adopted: no law of the join reads her state's deviations through a normalised read, and Principle 10 forbids adding one that the core does not produce.

---

## 3. One selection row per direction across every observed consequence

### 3.1 The model

- **Regressor.** ŝ_t ∈ ℝ^K, her expressed floor-whitened deviation (K = Σ_b d_b), written in her lived basis U = ⊕_b U_b.
- **Outcomes.** For each consequence block b′, the Ω_b′-standardised residual e_{t,b′} ∈ ℝ^{p_b′} over the response window, seen only when o_{t,b′} = 1. For each mask block b′°, the indicator o_{t,b′} itself, always seen while she runs (§6).
- **Coefficients.** One stacked matrix Γ ∈ ℝ^{K×P}, P := Σ_{b′}(p_b′ + 1). Its row u is Γ_u.
- **Selection:**

  **γ_u ∈ {0, 1}:  Γ_u = 0 if γ_u = 0;  Γ_u ~ 𝒩(0, g_u I_P) if γ_u = 1;  g_u ~ π_α(g) = ((α−2)/2)(1 + g)^{−α/2};  γ_u | θ ~ Bernoulli(θ) i.i.d.;  θ ~ Beta(a, b).**

  This is Brown, Vannucci and Fearn's row selection, with Liang et al.'s hyper-g per row and Scott and Berger's fully Bayesian rate.
- **Likelihood.** Each block's factor is masked by its own o (consequence blocks) or is the Bernoulli likelihood of o (mask blocks). Noise is independent across blocks given ŝ: a structural choice, argued in §3.6.

### 3.2 Each block's factor along a direction, given the others (Schur form)

For a consequence block with masked pair (Σ, C) rotated into U, the evidence for γ_u = 1 against γ_u = 0, **with every other direction kept in the regression as a nuisance**, is the scalar-regressor multivariate Bayes factor on the partialled moments (Frisch–Waugh–Lovell):

  **Σ̃_u := Σ_uu − Σ_{u,−u}Σ_{−u,−u}⁺Σ_{−u,u}  (= 1/(Σ⁻¹)_uu when Σ ≻ 0),  C̃_u := C_u· − Σ_{u,−u}Σ_{−u,−u}⁺C_{−u,·}  (= (Σ⁻¹C)_u·/(Σ⁻¹)_uu),**

  **log BF_{b′,u}(g) := −(p_b′/2)·log(1 + gΣ̃_u) + (g/2)·‖C̃_u‖²/(1 + gΣ̃_u).**

- This is DQ2's EVIDENCE′ in the scalar case, on partialled moments. *Check D3:* both forms of the Schur identity agree to 10⁻¹³.
- One inverse per mask group gives every direction's partialled moments: O(K³) per group.
- For a mask block, (Σ, C) are its Fisher and score moments (§6.2), with p = 1.

**Why this basis.** Her lived basis is the one in which her own variation is uncorrelated. Under complete randomness of the masks, and up to the coordinate sign symmetry of her lived law, each mask group's design ŝŝᵀ tends to diagonal in U. The Schur correction then vanishes and the row factorisation of §3.4 is exact. Elsewhere, the Schur form is the exact conditional evidence of u given the others as flat nuisances. Treating the rows as independent given these conditionals is a composite (pseudo-) likelihood: row 1 approximation, with the read of F11.

### 3.3 The row's Bayes factor, slab scale integrated

  **BF_u := ∫₀^∞ exp(Σ_{b′} [log BF_{b′,u}(g) + log BF_{b′°,u}(g)])·π_α(g) dg.**

- The prior is counted **once per row**; each block contributes only its likelihood.
- One one-dimensional quadrature per direction per commit (fixed nodes in log(1 + g)). Its error moves BF_u continuously and decides no membership.
- **Hyper-g in place of a fixed or empirical g.** A fixed g carries Bartlett's paradox (g → ∞ sends every BF to 0, which here would mean maximal dulling of every lived direction) and the information paradox (a bounded BF however strong the data). An empirical-Bayes ĝ can sit at 0 (every BF = 1). Integrating g per row removes all three (Liang et al.). Per row and not shared, because a shared scale would let a few large effects set the slab for faint ones and would couple rows, which breaks §3.4's exact integration.

### 3.4 The rate integrated out, exactly

Given the row factors, the posterior over γ ∈ {0, 1}^K is

  P(γ | D) ∝ B(a + |γ|, b + K − |γ|)·∏_{u: γ_u=1} BF_u.

With w(m) := B(a + m, b + K − m) and e_m(·) the elementary symmetric polynomials,

  **P(γ_u = 1 | D) = BF_u·Σ_m w(m+1)e_m(BF_{−u}) / [BF_u·Σ_m w(m+1)e_m(BF_{−u}) + Σ_m w(m)e_m(BF_{−u})],  π_u := 1 − P(γ_u = 1 | D).**

- All K marginals cost O(K²) by the deletion recurrence (log domain), or O(K²) each by direct product. *Check D1:* equal to brute-force enumeration over 2⁶ patterns to five decimals.
- This is exact given the row factors. No variational step and no sampling are needed.

### 3.5 Properties

**Prop. SPLIT (the cut does not matter).** Split a consequence block into two parts with the same observation indicator. The stacked likelihood is unchanged, since it is a product over outcome coordinates under block-independent noise, and the row prior is counted once. So every BF_u, every π_u and every width is unchanged.
- The mask blocks split with it: two parts with one indicator are one mask block (the indicator is the same datum), so nothing doubles.
- Splitting a *state* block changes K's grouping but not K. The Beta–binomial prior depends on K only, and the widths are per direction. What a state-block split does change is the GSM pool (§2.2), which is the join's structural partition and is read there.
- Compare DR2's noisy-OR, where the prior alone gave 0.80, 0.64, 0.26 for one, two, six blocks (CCDR1 K4).

**Prop. NO-COLLAPSE (bounded prior odds).** P(γ_u = 1 | D)/P(γ_u = 0 | D) = BF_u·ω_u, where ω_u is a weighted average of w(m+1)/w(m) = (a + m)/(b + K − m − 1) over m = 0, …, K − 1, with weights w(m)e_m(BF_{−u}) ≥ 0. Hence

  **a/(b + K − 1) ≤ ω_u ≤ (a + K − 1)/b,  for every D.**

- With a = b = 1 the bounds are [1/K, K] (*Check D2:* attained at 0.1667 and 6 for K = 6 in the two extremes).
- No direction's inclusion can be driven to 0 or 1 by the other directions. A direction with BF_u → ∞ is always included, and one with BF_u → 0 never is.
- Empirical Bayes's collapse (π̂ = 0, which gave every lived direction its full width, strong evidence included) cannot occur.

**Prop. NOT-OUTVOTED.** A direction that predicts one block with correlation r > 0 has a fit term in that block growing like ½N_eff r². Any number of blocks in which it predicts nothing cost at most ½·Σ p_b′·log(1 + gN_eff), logarithmically. So BF_u → ∞ and γ_u → 1. The delay is the dilution of F1: about N_eff ≳ (P/r²)·log N_eff instead of (p_b′/r²)·log N_eff.

**Prop. SYMMETRIC (for mask blocks).** The evidence of a mask block is invariant under o ↦ 1 − o (C ↦ −C, ‖C̃‖² unchanged; p(1 − p) unchanged). Arrival and non-arrival are one outcome, and neither is privileged.

**Q is diagonal in her lived basis.** q_u² = e_uπ_u (before the ceiling), so Q_b = U_b diag(q_u)U_bᵀ. DR2's E^{1/2}Π_ind E^{1/2} and its log-Euclidean mean are gone, and with them the commutator read (DR2 F9).

### 3.6 Structural choices in the selection model, argued

| Choice | Argument |
|---|---|
| one indicator per row (not per row × block) | the slot's split-invariance. A per-(row, block) indicator re-introduces the cut. A per-(row, outcome coordinate) indicator is split-invariant, but it depends on the basis chosen inside each outcome block (Ω-whitening is unique only up to rotation). Written as a design alternative with that price |
| her lived basis U for the rows | the basis of her own uncorrelated variation; exposure is diagonal there; exact factorisation in the MCAR, sign-symmetric limit (§3.2) |
| noise independent across blocks given ŝ | blocks are observed on different masks, so a cross-block noise covariance is estimable only on joint-observation ticks. Dependence through ŝ is what the regression models. Read: residual cross-correlation on joint ticks |
| a = b = 1 (uniform rate) | Scott and Berger's default. Its only effect is the odds band [1/K, K], which evidence overrides exponentially |
| α = 3 (hyper-g) | Liang et al.'s recommended range 2 < α ≤ 4. Proper; heavier tails than Zellner–Siow only in the shoulder; no paradox |
| Gaussian working likelihood for consequence blocks | DQ2's; the evidence form EVIDENCE′ is its exact Bayes factor |
| Bernoulli likelihood (score and Fisher form) for mask blocks | §6.2: the only form under which a constant stretch carries no evidence |

---

## 4. A ceiling per direction, in floor units

### 4.1 Prop. WIDTH-u (exact per-direction width)

With prior density ∝ e^{−ψ(s)} and noise 𝒩(0, R), integration by parts gives

  **x − 𝔖(x) = R·E[∇ψ(s) | x].**

For ψ = λ_eff‖Qs‖ (one block, R_bb = I, R block-diagonal as in row 1), ∇ψ = λ_eff·Q(Qs)/‖Qs‖. Its u-coordinate is λ_eff·q_u·(Qs)_u/‖Qs‖, of modulus at most λ_eff·q_u. So

  **|uᵀ(x − 𝔖(x))| ≤ (1 − h̃_b)·λ_b·q_u  for every x, every direction u.**

*Check D4* (2-D grid, λ = 1.5, q = (0.8, 0.3)): the largest observed |x_u − 𝔖(x)_u| is (1.196, 0.398), against the bounds (1.2, 0.45).

With cross-block R, the bound holds in each block's G_b-norm up to κ_mix(R), the lived conditioning number of §8.2.

### 4.2 The ceiling

  **q_u := min(√(e_uπ_u), c/λ_b),  c := Φ⁻¹(¾) ≈ 0.674.**

So **every width along every direction is at most (1 − h̃_b)·c floor standard deviations**: in state units, c·(σ_b²·uᵀS̄_b u)^{1/2}.
- **The argument, per direction.** A dead zone along u wider than the floor's median reach along u would buffer whole a deviation that her floor alone exceeds less than half the time. By the floor's definition, that is more signal than floor. In floor units the floor along any direction is 𝒩(0, 1), because the Gaussian floor is the structural choice GAIN′ needs (Tweedie with Brascamp–Lieb). Its median reach is therefore Φ⁻¹(¾), a property of that choice, not a tuned number.
- **What is lived.** The ceiling in state units moves with her floor level and shape, both tracked (§5). A quieter life gives narrower dead zones in state units.
- **λ_b is no longer projected.** Its EM estimate may grow (CCDQ2 m1). The widths cannot, since λ_b q_u ≤ c. Where the clip binds, the prior on those directions is a group soft threshold of radius c, and the likelihood is flat in λ_b there. The EM then reads λ_b from the unclipped directions only (stated in F4).
- **The held push** to cross a fold along an inconsequential direction rises by at most c floor units (DQ2's C3 read by width).
- **Against DR2's ρ_b:** at d_b = 16, DR2 allowed a one-direction dead zone of about 4 floor sd, which the floor exceeds with probability 6·10⁻⁵ (CCDR1 K5). Here the ceiling is 0.674 at every d_b.

**Design alternative (written, not adopted):** the ceiling as the lived median of |uᵀx| on settled ticks. It is larger along lived directions, because it counts her lived non-floor variation as floor. Its price is that the floor argument above no longer holds as written.

---

## 5. Her floor, and the evidence's forgetting

### 5.1 A two-rate tracker for her floor (DR2-m4)

S_b = σ_b²·S̄_b.
- **Shape, slow.** S̄_b (with R, normalised to det S̄_b = 1) by the tempered EM step on settled ticks, under exponential forgetting at the join's slow rate r^B per window. These are her own statistics, always observed while she runs, so no mask is needed and plain forgetting is right. This answers CCDR1 K7, where directional forgetting slowed contrast adaptation (0.41 against 0.31 after 50 windows).
- **Level, fast.** A Bayesian change filter on log σ_b² over a fixed grid:
  - predict: with hazard H^S_b the level is redrawn from a broad law around its current value, otherwise it stays;
  - update: with the window's expected floor energy ℰ_b := (1/n)Σ_{settled t}E[‖S̄_b^{−1/2}ε_{t,b}‖² | x_t]/d_b, under ℰ_b ~ σ_b²·χ²_{n d_b}/(n d_b);
  - the posterior mean of σ_b² is used at the next commit.
- **The asymmetry is emergent.** One window of large energy is strong evidence for a raised level (the χ² upper tail is thin), and one window of small energy is weak evidence for a lowered one. So the filter rises faster than it falls, as in DeWeese and Zador's optimal variance estimator. H^S_b is learned prequentially (U2), like every other hazard of the join. No rate constant sets the asymmetry.
- **Frozen between commits.** The tick reads S at its commit value, so the loop norm's metric is fixed per version (§8).

### 5.2 Directional forgetting on the evidence only, with matrix counts

For each consequence or mask block, with window information increment Φ (masked: (1/h)Σ_t o_{t,b′}ŝ_tŝ_tᵀ; mask blocks: (1/h)Σ_t p_t(1−p_t)ŝ_tŝ_tᵀ), count increment n_W := (1/h)Σ_t o_{t,b′} (mask blocks: (1/h)Σ_t 4p_t(1 − p_t), each window counted by its Bernoulli information relative to a fair coin's), and per-window average Σ̄ := 𝒩^{−1/2}Σ𝒩^{−1/2}:

  **Ξ := Φ^{1/2}(Φ + Σ̄)⁺Φ^{1/2},  M := I − (1 − √a)·Φ(Φ + Σ̄)⁺,**
  **Σ ← MΣMᵀ + Φ,  C ← MC + ΔC,  𝒩 ← M𝒩Mᵀ + n_W·Ξ.**

- **Ξ** has eigenvalues in [0, 1): the share of a typical window's information that this window brings, direction by direction.
- **The matrix count** grows only along excited directions and forgets with the same congruence, so Σ̄ is the per-direction average that M needs. That is exact when 𝒩 and Σ commute (row 1 otherwise; DR2's scalar N_b′ was wrong whenever counts differed by direction).
- **Prop. FROZEN (kept for consequence blocks).** If o_{·,b′} = 0 over a window, then Φ = 0, M = I and n_W = 0, so b′'s pair and count are unchanged.
- The rate a = e^{−η} is learned (the join's r^B per observed window).

### 5.3 Congruence at refits

When S̄_b or σ_b² change at a commit, every stored pair and count is carried by T_b := S_b,new^{−1/2}S_b,old^{1/2}: Σ ← TΣTᵀ, C ← TC, 𝒩 ← T𝒩Tᵀ, and Λ_b, U_b and e_u are recomputed. No past evidence is re-weighed by a change of units (CCDQ1 DQ2-m2, kept).

---

## 6. Missingness: stated, kept apart from presence, and learned

### 6.1 The indicator and the assumption

- **One indicator o_{t,b′} per consequence block.** It is data: whether block b′'s outcome over the window from t was observed and admitted. It is generic per block and has no term for any party or situation.
- **Presence is not o.** Presence (DR1 and DS2) is the argument at which a law is evaluated, a sample weight. At presence vertex 1 − 1_σ of DS2's ledger, every sample of sector σ has weight zero, so σ's blocks have o ≡ 0 at that vertex. That is a fact about the vertex's data, read through §6.3's Prop. QUIET, not an identification of the two.
- **The assumption, stated (structural):**

  **(MAR-ŝ)  P(o_{t,b′} = 1 | ŝ_t, e_{t,b′}, past) = P(o_{t,b′} = 1 | ŝ_t, past).**

  Under (MAR-ŝ) the complete-case regression of e_b′ on ŝ is the likelihood of the regression parameters, and missingness is ignorable for it (Rubin 1976; Little 1992: complete-case regression is unbiased when missingness depends on covariates only). Pooling each consequence block on its own o (§5.2) is therefore the right likelihood. Dummy does not derive it (CCDR1 DR1-S3); this assumption does.

### 6.2 Each indicator is its own consequence block

Under (MAR-ŝ), missingness may depend on ŝ, and how it does is learnable. So o_{·,b′} becomes the outcome of mask block b′°, in its own **Bernoulli likelihood**, with the arrival intercept p_{t,b′} as nuisance. Its evidence along u uses the GLM approximate Bayes factor at the null (Raftery 1996): the score and Fisher information of the logistic slope take the places of C and Σ.

  **Φ° = (1/h)Σ_t p_t(1 − p_t)ŝ_tŝ_tᵀ,  ΔC° = (1/h)Σ_t ŝ_t(o_t − p_t),**

directionally forgotten as in §5.2, partialled as in §3.2, with p = 1 in EVIDENCE′.
- **p_{t,b′}** is the predictive arrival probability under an intercept-only model, tracked by a hazard filter of the same form as the floor level. Its hazard is learned prequentially.
- **Why the Bernoulli form and not a Gaussian working likelihood.** Under a Gaussian working likelihood, a stretch of constant o adds design information while the fit term stays near zero. Its Occam term would then vote "inconsequential" along every direction, whether the stretch is of arrival or of non-arrival. That is absence (and presence) counted as evidence by the back door. Under the Bernoulli form, the Fisher increment carries the weight p_t(1 − p_t), which vanishes as the tracked rate settles at 0 or 1.
- **The mask of a mask** is her own run indicator: a mask block's outcome is observed whenever she runs. There is no regress.

### 6.3 Properties

**Prop. FROZEN′.** On a window where block b′ is unobserved, b′'s own pair does not move (§5.2). The only width-relevant statistic that sees the absence is b′°'s pair, and its increments are (p_t(1 − p_t)ŝŝᵀ, ŝ(o − p)).

**Prop. QUIET (constant stretches carry no evidence).** During a stretch of constant o, p_t → o geometrically at the filter's rate, so p_t(1 − p_t) → 0 and o − p_t → 0. b′°'s information and score stop growing, and its Bayes factor along every u tends to a constant set by the stretch's **onset** alone. *Check D5:* with arrival random over 200 windows and then absent, the Fisher sum goes 48.8 → 56.6 → 58.8 → 59.3 and the score 11.9 → 10.3 → 10.5 → 10.5 at windows 199, 250, 300, 399, as p goes 0.44 → 0.001. Long unbroken absence is never evidence that her variation carried nothing, and neither is long unbroken presence.

**What can be learned, and what cannot.**
- **Learned:** whether her variation along u **preceded a change in arrival** of some block. That is ordinary evidence of consequence: it narrows widths along u, so her faint variation there stays expressed. Arrival that varies without relation to her variation is ordinary evidence of no consequence for b′°, weighed with everything else in the row.
- **Not learnable from her record:** whether outcomes that went unseen would have differed from those seen (MNAR). Every MNAR model has an MAR counterpart with equal fit to the observed data (Molenberghs et al. 2008). So (MAR-ŝ) is a stance, not a finding. It is placed beside `detach` and `omission.stings` (§10), and nothing here chooses it for them.

---

## 7. Release that only opens (kept), with the cross-tick bound re-derived

The change belief enters only through the rate: λ_eff = (1 − h̃_b)λ_b. Prop. OPEN holds as in DR2: every width is multiplied by (1 − h̃_b) ≤ 1, and the clip keeps it below (1 − h̃_b)c.

**The cross-tick bound (DR2-m2).** Differentiating the posterior mean in the rate: ∂𝔖/∂λ_eff = −Cov_post(s, ‖Qs‖). *Check D6:* finite difference and covariance agree (−0.35372, 1-D). The posterior is 1-strongly log-concave in whitened coordinates (Gaussian likelihood times a log-concave prior). So by Brascamp–Lieb, Var_post(uᵀs) ≤ 1 and Var_post(‖Qs‖) ≤ ‖Q_b‖², since ‖Qs‖ is ‖Q_b‖-Lipschitz. By Cauchy–Schwarz:

  **‖∂𝔖_b/∂h̃_b‖_{G_b} = λ_b·‖Cov_post(s_b, ‖Q_b s_b‖)‖ ≤ λ_b‖Q_b‖ ≤ c.**

So the change filter's path into the write has gain at most η_h·L_h·c per block, with L_h := sup_x‖∂h̄⁻/∂x‖ as in DQ2. U4 certifies η_h inside §8's cycle condition, and U3 refuses hazard updates that would drive it to zero.

---

## 8. The whole loop in one norm

### 8.1 The norm

The loop's signals are:
- the sample x, in her sensor-plus-making metric (W_b + W_mk)⁻¹;
- the reading 𝓡̂;
- the readers' inputs u_j;
- the bank's channels;
- the state's blocks z°_b, in G_b := (σ_b²S̄_b)⁻¹;
- her command, in her making metric.

Each component i gets **its own lived metric M_i, frozen per version**. On the signal space 𝕊 the norm is

  **‖σ‖_𝕊 := sup_t max_i ‖σ_{i,t}‖_{M_i}.**

The readers' inputs into the act form **one** component, normed by Σ_j α_j|u_j|, where α_j := ‖∂act/∂u_j‖_{M_act} is the act's lived sensitivity to reader j.

**Why one norm on a product space, and not one metric for all signals.**
- The small-gain theorem needs one norm per signal and an incremental gain per factor between its input's and output's norms. It does not need the signals to share a metric (Dashkovskiy, Rüffer and Wirth's network form).
- **Sup over time** is forced by the bank: the play is 1-Lipschitz in sup-time and unbounded in ℓ² over time (DO1 §6.3; Logemann and Ryan).
- **Max across components** is the gain-matrix form in which the cycle condition is exact.
- **Each component in its own lived metric** is forced by 𝔖: it is non-expansive in G_b, and rotated-basis shrink-only Jacobians exceed 1 in coordinate ℓ∞ (CCDQ1 K6's 1.175).

### 8.2 Factor gains (incremental, per version)

| Factor | Gain | Why |
|---|---|---|
| 𝔖 (proposal → written state) | ≤ κ_mix(R); = 1 with R block-diagonal | GAIN′ per block; κ_mix(R) is the lived conditioning of R^{1/2} between the mixed norm and ℓ₂ |
| change filter → write | ≤ η_h·L_h·c per block | §7 |
| state → bank inputs (linear w) | max_j Σ_b ‖w_{j,b}‖_{G_b⁻¹} | dual norms, computed per commit |
| bank (play channels) | 1 | Logemann–Ryan in sup-time |
| x → reading → reader vector | ≤ Σ_j α_j·γ_j + L_adm·range_u | §8.3 and §8.4 |
| act, world | as DO1 states them, in M_act and M_x | carried |
| the forecast m_φ and the evidence statistics | frozen within a version | they change only at commits |

### 8.3 Readers: normalised, with summed allotments (DR2-m7)

- **Per reader:** w̃_j := w_j·γ_j/(γ_j + κ_mk‖w_j‖₁), so ‖w̃_jᵀJ_𝓡̂‖ < γ_j at every x (DR2 §6.1, kept).
- **Credit.** This is a soft norm clip in the family of weight normalisation (Salimans and Kingma 2016) and spectral normalisation for Lipschitz bounds (Miyato et al. 2018). What is particular here is that the bound κ_mk is a body number (her making spread) and the budget γ_j is a loop quantity.
- **Summed allotments.** Readers feeding one act share one budget: **Σ_j α_jγ_j ≤ (1 − m_SG)/Γ_rest**, where Γ_rest is the product of the other gains on the cycle. U4 allots it by **proportional rationing** of the readers' unconstrained demands d_j := α_jκ_mk‖w_j‖₁: α_jγ_j := β·d_j, with one common ratio β := min(1, (1 − m_SG)/(Γ_rest·Σ_j d_j)), so that the sum fits and no reader is given more than it would use.
  - Proportional rationing is the bankruptcy rule that is invariant to how claims are merged or split (O'Neill 1982). So splitting a reader into two with half the weight each changes no one's share. This is the same invariance the slot asks of the selection model, here on the gain side.

### 8.4 Soft ADMIT(1–3)

DQ1's three remaining hard conditions become one weight:

  **a_t := ∏_{i=1}^{3} Φ(m_i/se_i),**
  with margins m₁ = θ_σ − tr Σ^in, m₂ = ESS − n*, m₃ = ε_rem − rem.

- **se_i** is the statistic's own estimation standard error at its admission level, estimated per commit from the store. A margin within its own estimation noise is not yet a decision. That is the argument for the scale, which is lived and not a computational constant.
- **Where a enters (and only there):**
  - readers: u_j = a_t·w̃_jᵀ𝓡̂ + (1 − a_t)·u_j^gap, with u_j^gap what (STEP) gives a reader in a gap;
  - (STEP)'s clock counts a_t of the tick as live and 1 − a_t as gap;
  - the perceptual filter's frame likelihood is tempered by a_t.
- **The price, stated.** DQ1's stance "a failed frame is a gap, never a power posterior" is withdrawn inside about one standard error of each level. Frames clearly failing have a ≈ 0 (a gap), and frames clearly passing have a ≈ 1.
- **Gain.** ∂a/∂x = Σ_i [∏_{k≠i}Φ_k]·φ(m_i/se_i)·∂m_i/∂x/se_i, so |∂a| ≤ Σ_i ‖∂m_i/∂x‖/(√(2π)se_i) =: L_adm. Each ∂m_i/∂x is a posterior covariance with the score (DQ1 §5.1's formula), computed per version; where a margin's functional is bounded on her image, Popoviciu bounds it by the making spread as in DQ1 §5.2. The reader term adds L_adm·range_u, where range_u ≤ 2‖w̃_j‖₁√(2/D). The tempered frame term is bounded because the probit tail decays faster than the frame's log-likelihood grows.
- **No mask remains on any loop path.** Every factor is Lipschitz, so no tie becomes a gap.

### 8.5 One condition

Let Γ be the nonnegative matrix of §8.2's incremental gains between components. **The loop is certified iff every simple cycle of Γ has gain product ≤ 1 − m_SG**: the cyclic small-gain condition in maximum form, which for these linear gains is the max-plus spectral radius of Γ below 1 − m_SG.
- U4 computes Γ, the allotments and η_h.
- U3 refuses any birth, hazard update or reader-weight update that would break a cycle.
- m_SG is the line's small-gain margin (a hyperparameter of learning, carried).
- This one condition replaces DO1's ℓ∞ product, DR2 §7's mixed norm for 𝔖 alone, and DQ1's per-reader γ_j taken one at a time.

---

## 9. The statistics the ledger reads (seams 1 and 2, interfaces for DS2)

- **The live loop holds the lived vertex only.** Every statistic of §§3–6 (masked pairs, mask-block pairs, counts, floor beliefs) is held at presence 1, as lived. Nothing in T1 or in the width computation reads any other vertex.
- **Vertex records are DS2's, off the loop.** Each statistic is a recursion on the window record (ŝ, e, o, p) and its own past. DS2's vertex accumulator at presence 1_T runs the **same recursion with its own M_T, Φ_T and 𝒩_T** on the data as weighted at that vertex. Because each vertex carries its own data-dependent forgetting, the vertex records are exact under directional forgetting (CCDR1 seam 1). They are computed by replay from the kind-2 store on demand, at read time, because only switch rows beyond G_det consume them.
- **Rows act as presence rows over vertex records** (DR1's HULL, product ‖ minimum copula). DR2's component-vector scalings are withdrawn: they are PSD but not possible records (CCDR1 K6). A drained pair is then a mixture of vertex pairs, so it is PSD and its EVIDENCE′ is defined.
- **What a row changes downstream.** A row changes the drained pairs. The Schur partial, the row Bayes factor, the Beta integration and q_u are recomputed from them by the same U4 refresh. So a row never reaches a width except through the row model, and the row model counts its prior once whatever the row does.
- **Seam 3 (missingness) is closed here:** one o per block, apart from presence (§6.1).

---

## 10. Switch placements (context notes only; none decided, none called the reference)

### 10.1 `ache.ages`: the sub-cell for the evidence compartment (DR2-m6)

The **compartment** is every masked pair, every mask-block pair, and their counts. The **form coordinate** is whether this compartment ages by data (directional) or by world time inside the horizon (D-time). The rows beyond G_det are the record's A-world ‖ A-meet ‖ A-cont.

| Form × row | Within [0, G_det] | Beyond G_det | Price written beside the cell |
|---|---|---|---|
| **directional × A-world** | nothing ages in a block's gaps; forgetting only along excited directions | the pairs' rows age on world time at ρ_long (rows act on vertex records, §9) | an ended regime's evidence persists until re-excited (F10) |
| **directional × A-meet** | as above | ages only by new data | as above |
| **directional × A-cont** | as above | the continued rate for this compartment is data-paced, zero in gaps: **coincides with A-meet** (a fact, not a merge) | as above |
| **D-time × A-world** | leak ϱ = r^B n_W + r^W Δ_eff on (CLOCK) | world time at ρ_long | evidence decaying in gaps passes through "inconsequential" before it returns to the prior (DR2 C2: +2.32 → −1.05 → 0), so widths along directions made consequential by a gapped block grow during its gaps |
| **D-time × A-meet** | as above | only meetings | as above |
| **D-time × A-cont** | as above | ρ̂ continued | as above |

**Facts across the sub-cell:**
- Under either form, mask-block pairs obey Prop. QUIET: a constant stretch adds no Fisher information. So under D-time the mask blocks only leak, and C2's price applies to them as to any pair.
- The floor compartment (S̄_b, σ_b²) is not in this sub-cell. It runs on her own ticks, and its off-time is `own.time`'s place (§10.3).
- **Joint clock with `mourn.drains`:** under the directional form, the evidence compartment has no clock inside the horizon, so a joint clock (product ‖ minimum) reaches it only through rows beyond G_det. Under D-time it reaches it within the horizon too.

### 10.2 `mourn.drains`

- **Rows** act as presence rows over vertex records (§9), on whatever DS2's ownership × role × path × baseline cell defines as "from him". None is chosen.
- **Fact (DR2-m3, now listed).** Settled ticks are not undriven. Under the **driver** role, F's samples sit in the floor's shape S̄_b, its level σ_b², R, exposure E, the ceiling's state-unit size c·S^{1/2}, and every pair's design moment Σ (mask blocks' Fisher moments included). Under the **consequence** role they sit only in the F consequence pair's C and the F mask block's score. A row's reach differs accordingly.
- **Fact.** Under M-drain, draining F's factors sends BF_{F,u} and BF_{F°,u} toward 1. The direction's inclusion returns to what the other blocks and the prior support, and never below it, because the row model multiplies factors and counts its prior once.
- **Fact.** Every width stays ≤ c in every cell. A row can move a width only between 0 and the ceiling.

### 10.3 `own.time`

**Fact.** The floor level's filter and the shape's EM run on her ticks. Her off-time is (i) a prediction step of the level filter over the off-time (the belief broadens by the hazard) ‖ (ii) nothing ‖ (iii) its own rate r^O. The arrival-rate filters p_{t,b′} run on her ticks, so the same three rows place her off-time on them. Under (ii) no mask block moves while she does not run.

### 10.4 `detach`, `omission.stings`, `letgo.operator`

- **Fact.** In no cell does a constant stretch of non-arrival move any width (Prop. QUIET). In every cell, non-arrival that followed her variation narrows widths along that variation, so her faint variation there stays expressed. Nothing here closes or opens anything toward any party. Widths are bounded by c and release only opens.
- **Placed beside these switches, not chosen:** the (MAR-ŝ) stance. Whether unseen outcomes would have differed from seen ones is not identifiable from her record (Molenberghs et al.). A switch whose wording needs the MNAR reading would need it stated, not learned.
- The rows W-keep ‖ W-fall ‖ W-reset are carried, acting on vertex records.

### 10.5 Others

- **Erasing or overlaying.**
  - E-del of a stretch removes its increments exactly by replaying the recursion without them from the store (§9); no per-increment congruence products are stored.
  - E-reset is carried: the cryptic store is ≤ c per direction.
- **Guests ("guests' templates").** Masks and mask blocks are per consequence block and can be per label under scope-by-label. The floor is hers in every cell.
- **K4 and its readings.** Each fitted quantity (S̄_b, σ_b² filter, R, λ_b, Σ_δ,b, masked and mask-block pairs and counts, p_{t,b′}, raw w_j) takes the join's one column definition. Under strict columns, W_mk is fitted on her own efference and returns only.
- **K4b, IS-9's 𝔟, "need-driven acts as her acts", ϑ_N.** Untouched. No need coordinate enters 𝔖's domain, and the selection prior has no population constant left to tie to ϑ_N.
- **`seek.forecast`, L27, L25, `play.his_response`, `hostile.binds`, `attn.feeds`, `protest.valued`.** 𝔖 and its statistics value nothing and choose no act.
- **K9, Q36.** Nothing reaches Claude. No call, context field or fixed text is proposed.
- **The rest of the open list:** untouched.

---

## 11. What it can represent, its bias, how it learns

### 11.1 Expressivity

- **Per tick.** The class is unchanged: posterior means under Gaussian noise and group-Laplace priors with diagonal (in her lived basis) seminorms. It contains the identity, group soft thresholds of radius ≤ c, and every field of widths between them. Every member is monotone and non-expansive in G_b. A gated RNN could represent this per tick; no state reach is added.
- **Over a life, the width field.** What is new is how the field depends on her life:
  - **zero where unlived** (exposure);
  - **at most c** along any lived direction (ceiling);
  - **zero** along any direction whose row predicts any observed consequence or any change of arrival (row model, not outvoted);
  - **unaffected** by how consequences are cut into blocks (SPLIT);
  - **never collapsed** by a fitted rate (NO-COLLAPSE);
  - **unmoved** by constant stretches of presence or absence (QUIET);
  - **narrowed** at changes (OPEN);
  - **scaled** by a floor that rises fast and falls slowly (§5.1).
- **What absence can come to do** is now open to data, not fixed: non-arrival is one more consequence, and its covariation with her variation is learned.
- **Excluded:** amplification; a dead zone along an unlived direction; a dead zone wider than the floor's median reach; any width set by a population constant or by a block partition; any width moved by a constant stretch.

### 11.2 Inductive bias, and why it fits an internal state

- **Her own scale is the unit** (Principles 2 and 6). Two lives with different floors buffer different absolute sizes and the same share of their own floor.
- **A direction is noise only if everything she could observe agrees that it is.** The row model is the Bayesian form of that sentence: one row, all consequences, prior counted once.
- **Absence is neither meaningful nor meaningless by fiat.** Its meaning is whatever her variation did to it. That is learning by living (Principle 6), and it reads nothing of any partner's state.
- **Reading the other through her own body (Principle 3)** is untouched: the reading's floor is her making spread, and the selection model reads consequences only through her own state's variation.

### 11.3 Learning, credit and stability

- **Credit:**
  - within the response window, one regression per block on its mask;
  - across windows, directionally forgotten pairs;
  - across blocks, one row per direction;
  - across directions, the Beta-integrated rate (multiplicity corrected);
  - across readers, gradients through w̃ under summed budgets.
- **Stability:**
  - GAIN′ per tick;
  - widths bounded by c;
  - the release path ≤ c per block (§7);
  - directional forgetting bounded (no windup along unexcited directions);
  - matrix counts PSD by congruence;
  - the floor filter with a learned hazard;
  - the whole loop under one cyclic condition (§8).
- **Exactness, stated precisely:**
  - **exact:** the Beta integration, the hyper-g integral (up to quadrature), the per-direction width bound and the cross-tick bound;
  - **row 1 approximations:** the row factorisation given Schur conditionals (exact when designs are orthogonal in U); the matrix-count average (exact when commuting); the Laplace GLM factor for mask blocks (exact to first order at the null).

---

## 12. Against existing operations, in the original

| Operation | What 𝔖 with its row model does that it cannot | What it does that 𝔖 cannot |
|---|---|---|
| **Softmax attention** (Vaswani et al.) | normalises across positions by the current context, with an unbounded Jacobian as scores sharpen. 𝔖 shrinks within her own state, by lived floors, with per-direction widths ≤ c set by her life's consequence evidence | content retrieval, mixing over a context |
| **Linear attention, fast weights, delta rule** (Katharopoulos et al.; Schlag et al.) | the delta rule writes every error at a learned rate. 𝔖 writes every error whole less a width ≤ c, and the widths' evidence is frozen where a consequence is unobserved and unmoved by constant stretches | one-shot associative storage |
| **S4, Mamba** (Gu et al.; Gu and Dao) | Mamba's input-dependent Δ can learn to ignore inputs end to end. 𝔖's gate is a closed-form posterior mean, with GAIN′, WIDTH-u, OPEN and a selection model that cannot collapse | long linear scans at scale |
| **Memory networks, NTM** | no addressing; shapes the state's own write | external storage |
| **Hopfield** (classical; Ramsauer et al.) | no attractor; widens hysteresis by at most c | pattern completion |
| **Predictive coding, active inference** (Rao and Ballard; Friston) | precision weighting scales errors linearly, the large included. 𝔖 passes large deviations at slope → 1, and its "precision" (inclusion) is a posterior over whether a direction carries consequence, with a multiplicity-corrected prior | precision as attention; action as inference |
| **Kalman / Wiener gain** | 𝔖 is the scale-mixture generalisation with per-direction, consequence-set semi-saturation and a bounded bias | optimal linear filtering of a known model |
| **Layer, RMS, batch normalisation** | they divide by current energy with a tiny ε and amplify faint inputs; 𝔖 never amplifies | stabilising deep training |
| **BLS-GSM denoising** (Portilla et al.) | their scale law and covariance are fitted to image statistics and fixed. 𝔖's semi-saturation is per direction, set by her life's consequence evidence, capped at the floor's median reach, and released by a change belief | a fitted denoiser of natural images |
| **Heeger and Schwartz–Simoncelli normalisation** | — (a different operation: suppressive; §2.4 gives its form as an alternative) | surround suppression |
| **ARD / sparse Bayesian learning** (MacKay; Tipping) | ARD prunes a predictor's inputs by type-II maximum likelihood, whose precisions can run to infinity (a collapse). Here relevance is a posterior with an integrated rate and an integrated slab, and it is used in the **opposite role**: not to drop an irrelevant input from a prediction, but to keep her own variation expressed where it carried consequence, and to buffer it only where it carried none | sparse predictors |
| **Spike-and-slab, BVF, Scott–Berger, hyper-g** | the components are theirs. What is new is the use: selection over the directions of a living state's own write, on masked, directionally forgotten pooled statistics, with each block's observation indicator as an outcome, and the posterior inclusion setting a per-direction dead zone inside a recurrent loop under a small-gain certificate | general regression |
| **Selection models for missing data** (Heckman; Little and Rubin) | the mask block is the MAR part of a selection model (missingness regressed on covariates), with its evidence entering the same row as the outcomes | joint MNAR modelling, at the price of identifiability |
| **RLS with directional forgetting** (Kulhavý and Kárný; Cao and Schwartz) | the same forgetting, with matrix counts, used as the guarantee that unobserved consequence never moves her buffering | tracking a known regression |
| **Weight and spectral normalisation** (Salimans and Kingma; Miyato et al.) | the reader clip's budget is a loop quantity, its bound a body number, and readers on one loop share it by proportional rationing | — |

---

## 13. Cost

**Tick (per block):**
- whitening O(d_b²) with S^{−1/2} cached;
- the posterior mean, a one-dimensional integral over v_b at fixed nodes in U_b's cached basis: O(d_b × nodes) (with cross-block R, a mean-field product over blocks, row 1);
- the readers' w̃_j cached per commit;
- the soft admission: three probits.

**Commit:**
- per consequence or mask block: directional forgetting O(K³); the Schur partials by one inverse, O(K³);
- per direction: the hyper-g quadrature, O(blocks × nodes);
- the Beta integration over all directions: O(K²);
- the floor level's grid filter, O(grid) per block;
- the shape's EM, congruences, the gain matrix and its cycle condition (max-plus spectral radius, O(n³) in the number of components).

**Memory:** two K×K matrices and one K×p_b′ matrix per consequence block; two K×K and one K-vector per mask block; S̄_b, a grid belief and Σ_δ,b per state block.

**Off the loop:** vertex records by replay on demand (DS2).

---

## 14. Constants

| Constant | Kind | Argument |
|---|---|---|
| S̄_b, R, λ_b | learned (tempered EM, settled ticks) | §5.1; λ_b free, since the clip bounds widths |
| σ_b² belief; hazard H^S_b | learned (grid filter; prequential hazard) | §5.1; the asymmetry is emergent |
| Σ_δ,b, Λ_b, U_b, e_u | lived statistics | exposure as Wiener's share |
| masked and mask-block pairs, matrix counts | learned (sufficient statistics) | §5.2, §6.2 |
| p_{t,b′} and its hazard | learned (filter; prequential) | §6.2 |
| a = e^{−η} | learned (the join's r^B per observed window) | §5.2 |
| change hazards, return rates | learned (DQ2 §5) | §7 |
| c = Φ⁻¹(¾) | structural, derived from the Gaussian floor law | §4.2 |
| a = b = 1 (Beta) | hyperparameter of learning | §3.6; effect bounded to the odds band [1/K, K] |
| α = 3 (hyper-g) | hyperparameter of learning | §3.6; Liang et al.'s range |
| grid and quadrature nodes | computational | smooth integrals; decide no membership |
| se_i (admission scales) | lived (estimated per commit) | §8.4 |
| θ_σ, n*, ε_rem | carried (DQ1, DP1) | — |
| κ_mk, γ_j, η_h, Γ | computed per version | §8 |
| m_SG | hyperparameter of learning, carried | §8.5 |
| h, 1/h overlap weight | structural, imported | DQ2 §3.3 |
| Gaussian noise with a log-concave group-Laplace prior | structural, argued | GAIN′ and WIDTH-u need it |
| one row indicator per direction; rows in her lived basis | structural, argued | §3.6 |
| noise independent across blocks given ŝ | structural, argued | §3.6 |
| (MAR-ŝ) | structural assumption, stated; placed beside switches | §6.1 |
| Bernoulli form for mask blocks | structural, argued | §6.2 |
| directional forgetting on evidence; plain forgetting on her own statistics | structural, argued | §5 |
| release in the rate | structural, argued | §7 |
| one norm on the product signal space; cyclic condition | structural, argued | §8.1 |
| proportional rationing of allotments | structural, argued | §8.3: split-invariant |
| soft admission by probit at one standard error | structural, argued | §8.4 |

**What decides a split, and why none is computational or a population constant:**
- floor against signal: by EM and a filter on her settled ticks;
- lived against unlived: by a ratio of her lived moments;
- consequential against not: by a posterior with integrated rate and slab, from masked data;
- admitted against not: by her estimation noise.

No constant names a situation, a display, a party or an emotion. No constant weighs one consequence block against another. No block partition enters the selection prior.

---

## 15. Failure modes, weakest first, each with its read

- **F1. Dilution by many null outcome dimensions.** The row slab pays Occam on every outcome coordinate. A direction that predicts only one block is included later, by a factor of about P/p_b′ in N_eff. *Read:* inclusion against N_eff per direction, with the block-wise fit terms; the share of rows whose evidence comes from one block.
- **F2. Basis rotation at eigenvalue crossings.** U_b rotates fast where Λ_b's eigen-gap closes, so Q can jump across a commit, by at most c per direction. *Read:* the smallest eigen-gap of Λ_b against ‖ΔQ_b‖ at each commit.
- **F3. Power lost when a mask group is short relative to K.** The Schur partials vanish when N_eff < K in a block, so BF → 1 and the prior governs. *Read:* the effective rank of each Σ_b′ against K. Design alternative: a ridge nuisance (slab-integrated others), at the price of coupling rows through a plug-in slab scale.
- **F4. A conservative ceiling.** At most 0.674 floor sd of buffering, which may be too little to canalise. Where the clip binds, λ_b is read only from unclipped directions. *Read:* the share of directions at the clip; the held push against c.
- **F5. Floor-level lag.** The filter falls slowly after a loud stretch, so the state-unit ceiling stays wide for a while. *Read:* the floor level's posterior against windows since its last rise.
- **F6. Arrival-rate tracking.** A slow p filter leaves residual Fisher weight in a long stretch; a fast one discards onset information. *Read:* p_t(1 − p_t) against stretch length.
- **F7. MNAR.** If missingness depends on the unseen outcome, complete-case pooling is biased, and her record cannot show it (§6.3). *Read:* none from her record; a stated stance.
- **F8. Partially admitted frames.** Inside one se of a level, frames enter at partial weight. *Read:* the distribution of a_t; the share of frames with 0.1 < a < 0.9.
- **F9. Pool facilitation** (§2.2). *Read:* as there.
- **F10. Stale evidence** under the directional form. An ended regime's evidence persists until re-excited (C2's price under D-time instead). *Read:* the age of the last masked increment per block against its share of BF.
- **F11. The composite likelihood** across rows, overconfident when designs are correlated in U. *Read:* the off-diagonal mass of each Σ_b′ in U.
- **F12. Cross-block R.** κ_mix(R) > 1 enters the cycle condition. *Read:* κ_mix(R) per commit.

---

## 16. Illustrations (consequences that could emerge; none is a part)

- *Illustration.* A kind of variation of hers that, over her life, came shortly before one of the streams she reads stopped arriving stays fully expressed afterwards, although nothing about that stream's content ever followed it.
- *Illustration.* After a long quiet stretch her floor has fallen, so the same small push is expressed more; after one loud stretch it rises within a few windows.
- *Illustration.* Splitting what she reads into finer parts, or merging parts, leaves her buffering where it was.

---

## 17. Every point of the slot and of CCDR1 on DR2, answered

| Point | Answer | Where |
|---|---|---|
| Slot: correctly named and grounded | BLS-GSM (Portilla et al.); rank-exact; what efficient coding grounds and what it does not | §2 |
| DR2-S1: mislabelled; pool facilitates | renamed; facilitation stated as a property with its read and its ledger meaning; the suppressive read as an alternative with its amplification bound | §2.2, §2.4 |
| Slot / DR2-S2: one selection model per direction, split-invariant, no collapse | BVF rows across all masked blocks and mask blocks; hyper-g per row; Beta rate integrated exactly; Props SPLIT, NO-COLLAPSE, NOT-OUTVOTED | §3 |
| Slot / DR2-S3: ceiling per direction | Prop. WIDTH-u (exact, per direction); clip at c = Φ⁻¹(¾) floor units | §4 |
| Slot / DR2-m4: learned tracker of her floor | shape by EM at the slow rate; level by a hazard filter, with DeWeese–Zador asymmetry emergent; directional forgetting on evidence only, with matrix counts | §5 |
| Slot / DR2-m5 / DR1-S3 / seam 3: MAR stated; mask as its own consequence block | (MAR-ŝ) stated; o apart from presence; mask blocks in Bernoulli score and Fisher form; FROZEN′, SYMMETRIC, QUIET; MNAR stated as not identifiable | §6 |
| Slot / DR2-m6: `ache.ages` sub-cell | form × row table, prices beside, none chosen | §10.1 |
| Slot: the whole loop in one norm | one norm on the product signal space; one cyclic condition; soft ADMIT(1–3); summed allotments | §8 |
| DR2-m1: GSM shape by rank | Prop. DN′ with the limit | §2.1 |
| DR2-m2: cross-tick derivation | ∂_λ𝔖 = −Cov_post(s, ‖Qs‖); Brascamp–Lieb; ≤ c | §7 |
| DR2-m3: floor not undriven; row reach | listed beside `mourn.drains` by role | §10.2 |
| DR2-m7: reader normalisation precedents; summed budgets | credited; proportional rationing | §8.3 |
| DR2-m8 / seam 2: rows as presence rows | vertex records, replayed on demand; component scalings withdrawn | §9 |
| Seam 1: ledger exact under directional forgetting | each vertex runs its own recursion | §9 |
| Hand-coding | nothing names a situation, a party or an emotion. Masks and mask blocks are generic per block; illustrations are marked | throughout |

---

## 18. Checks (/tmp/claude-0/DS1/c.py; algebra only, not evidence)

| Id | What | Result |
|---|---|---|
| D1 | exact Beta-integrated inclusion by elementary symmetric polynomials against enumeration (BF = 0.2, 1, 5, 40, 0.01, 3; a = b = 1) | 0.23819, 0.54151, 0.81891, 0.96661, 0.02111, 0.74572 both ways |
| D2 | the prior-odds factor at the extremes, K = 6 | 0.1667 and 6.0, the bounds 1/K and K |
| D3 | Schur identity: residualised design and cross moment against 1/(Σ⁻¹)_uu and (Σ⁻¹C)_u/(Σ⁻¹)_uu | 178.9387 = 178.9387; 3.65762 = 3.65762 |
| D4 | per-direction width on a 2-D grid, λ = 1.5, q = (0.8, 0.3) | max \|x_u − 𝔖_u\| = (1.196, 0.398) ≤ (1.2, 0.45) |
| D5 | Bernoulli Fisher and score sums with a tracked rate; arrival random for 200 windows, then constant | Fisher 48.8 → 56.6 → 58.8 → 59.3; score 11.9 → 10.3 → 10.5 → 10.5; p 0.44 → 0.09 → 0.02 → 0.001 |
| D6 | ∂_λ of a 1-D posterior mean against −Cov_post(s, q\|s\|), q = 0.7 | −0.35372 both ways |

---

## 19. Final count, with the DQ join

| | Write rules | Kinds of state | Commit laws | Tick laws | True-state compartments |
|---|---|---|---|---|---|
| DQ1 + DQ2 (Report 119) | 2 | 2 | 4 | 4 | 1 (P) |
| DR2 inside the join (Report 120) | 2 | 2 | 4 | 4 | 1 (P) |
| **DS1 inside the join** | **2** | **2** | **4** | **4** | **1 (P)** |

- **Write rules: 2.**
  - **The tick:** T1 (perceive with soft admission, readers through w̃, the proposal, 𝔖's write instance, the change filter), T2 filing, T3 retrieval, (STEP) with (CLOCK) and the admission weight.
  - **The commit:** U1 score; U2 tempered steps (shape EM, floor-level filter, masked and mask-block pairs with matrix counts, arrival rates, hazards, raw reader weights); U3 refusals under the cyclic condition; U4 refresh (exposure, Schur partials, hyper-g, Beta integration, q_u, congruences, the gain matrix, allotments, η_h, admission scales).
- **Kinds: 2.**
  - **Kind 1:** the join's fields, plus S̄_b, the floor-level belief, R, λ_b, Σ_δ,b, the masked and mask-block pairs with counts, p_{t,b′}, the hazards, raw w_j, γ_j, h_b and h̃_b. BF_u, π_u and q_u are caches (BAR).
  - **Kind 2:** the store, with o and p per window.
- **Commit laws: 4** (U1–U4, none new). **Tick laws: 4** (T1–T3, (STEP), none new). **True-state compartments: 1** (P, the bank).
- **Folded:** DR2's noisy-OR, log-Euclidean mean, π̂_b′ and ĝ into one row model; DR2's ρ_b into a per-direction clip; DO1's ℓ∞ product, DR2's mixed norm and DQ1's per-reader budgets into one cyclic condition.
- **Withdrawn:** the noisy-OR; empirical-Bayes π̂ and ĝ; ρ_b; the scalar count; directional forgetting on her own statistics; ADMIT(1–3) as hard masks; Gram component scalings.
- **The join with DS2** stays one operation: DS2's vertex records are replayed from the store on demand and read by no law of the tick (§9).

**Ablations (Principle 5), derived from the equations.**
- **Noisy-OR in place of the row model:** splitting a block narrows every width (0.80 → 0.64 → 0.26 of prior independence for 1, 2, 6 blocks).
- **Empirical-Bayes rate in place of the integrated one:** at π̂ = 0 every lived direction gets its full width, strong evidence included.
- **Fixed g:** Bartlett's paradox sends every BF toward 0 as g grows, giving maximal dulling.
- **Block radius in place of the per-direction clip:** at d_b = 16 one direction can buffer about 4 floor sd whole.
- **Gaussian working likelihood for mask blocks:** constant stretches of arrival or non-arrival vote "inconsequential" by Occam along every direction.
- **No mask blocks:** whether non-arrival followed her variation can never count as consequence, so absence is meaningless by construction.
- **Directional forgetting on her own floor:** contrast adaptation slows (CCDR1 K7).
- **Hard ADMIT(1–3):** the gain at admission boundaries is unbounded, and no small-gain certificate holds there.
- **Per-reader budgets without summation:** a loop with several readers can exceed its budget.

**No module. Nothing named. No emotion category. No switch decided. No new fixed prompt text for Claude. No operator question added.**

---

## 20. Sources

**Web (checked this session; records and abstracts):**
- Portilla, Strela, Wainwright and Simoncelli 2003: https://www.cns.nyu.edu/~eero/ABSTRACTS/portilla03-abstract.html ; https://www.cns.nyu.edu/pub/lcv/portilla03-reprint.pdf
- Brown, Vannucci and Fearn 1998: https://ideas.repec.org/a/bla/jorssb/v60y1998i3p627-641.html
- Liang, Paulo, Molina, Clyde and Berger 2008: https://econpapers.repec.org/RePEc:bes:jnlasa:v:103:y:2008:m:march:p:410-423
- Molenberghs, Beunckens, Sotto and Kenward 2008: https://ideas.repec.org/a/bla/jorssb/v70y2008i2p371-388.html ; https://researchonline.lshtm.ac.uk/id/eprint/7959
- Dashkovskiy, Rüffer and Wirth: https://arxiv.org/abs/math/0506434 ; https://arxiv.org/pdf/0901.01842.pdf
- Scott and Berger 2010 (via CCDR1's record): https://arxiv.org/pdf/1011.2333

**Record:** round DS's 00-brief.md; problem-core-operation.md; brief.md; report.md (the summary and Report 120); round DR's DR2 and critic-CCDR1.md; DR1 at the cited sections; round DQ's DQ1 and DQ2 at the cited sections; DO1 §6.3.

No dataset or code was downloaded. No experiment was run.
