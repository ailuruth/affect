# CD1: The factorial evidential filter. One predict/update operation over additive, content-addressed items that carry their own evidence, existence and clocks

Designer CD1, round CD (core operation; deepening slot), 2026-12-14. Slot: CC1 + CC2 joined as one operation, with every repair the three critics asked for (00-brief.md, CD1 row).

**Binding sources read.** 00-brief.md of round CD; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md; constraints.md §1–3; round CC: CC1, CC2, critic-CCC1, critic-CCC2, critic-CCC3 (all sections on CC1 and CC2, the joins, the slots and the switch notes); report.md, Report 79.

**No validation was run.** No simulation, scripted partner, gate or benchmark. The only computations are eleven identity checks, C1–C11 (§15), in /tmp/claude-0/cd1/checks.py, c9.py, c10.py and c11.py. Each checks one equation or finds one counterexample.

**Independence.** I read no other round-CD design.

---

## 0. The operation in one paragraph

Her state is a bank of items in H heads and two layers. Each item is a posterior over one cause: a Gaussian over its **contribution** to the shared content block, a Gaussian over a latent with its own dynamics, an Inverse-Gamma over its excess variability, Normal–Gamma key statistics, and an existence block (confirmed mass, Gamma frailties on K_c clocks, Inverse-Gamma volatilities). Items that have been selected together share a small dense **cross-precision**. One density serves every use:

F(P) = −log Σ_J π(J | c) 𝒩_π(o; μ⁰ + Σ_h θ_{h J_h}, W_J),

a gated sum of one contribution per head plus a shared noise floor. Every tick is **one filter step of this density**:
- **predict**: each item is pushed through a Markov kernel whose stationary law is its own birth prior (an AR(1) map with the volatility-marginalised contraction, tilted by the frozen gradient of an interaction energy). Every learned departure lives here, and no part of predict can raise any whitened precision eigenvalue;
- **update**: one variational coordinate sweep of one free energy, over joint assignments (a truncated, Expectation-Truncation posterior on a beam) and over contributions (exact within cross-precision components, mean field across them). Its fixed point is backfitting; on the latent it is RLS/Kalman;
- **test**: each item's clocks are moment-projected (ADF) against the item's own beam likelihood ratio, the identity when the tick says nothing about it; volatilities accrue the **exact** observed Fisher information of the item's own innovations.

Every read is the same density queried with ω = 0 and never written: the prediction, the **self-read** (his face presented on her own expressive coordinates), and the **act** (the set point presented against each tuple's horizon body prediction, at a learned monotone precision with g(0) = 0). A learned attention pool over the items' full sufficient statistics carries the state into context. A per-block evidence setting (written / enters the write context / scored) is where K4 acts.

---

## 0.1 Objection ledger (every serious objection against CC1 and CC2)

| Critic, objection | Answer here |
|---|---|
| CCC1 CC1-S1: volatility learning discards within-session information | Repaired, §3.6, Prop. 6. The k² weight is exactly the missing-information share of a *filtered single slice* (C1); the exact per-tick information (Whittle) is recovered by forward sensitivities of the item's own filter (C9: 40.3 vs 39.5 per tick at v = 0.01, where CC1 accrued 0.0047). Fisher's identity ties this to the smoothed two-slice statistic |
| CCC1 CC1-S2: interaction breaks the stationary law; covariance can go negative | Repaired, §3.1(P3), Prop. 3. Drift (J − ½Q)(Λ_∞(z − m⁰) + ∇F^int) with ∇F^int frozen at start of tick; its Hessian is not used. Stationary law exact per tick; Q_d ⪰ 0 for every θ (C3); the means' joint fixed points are critical points of E_0 + F^int |
| CCC1 CC1-S3: a learned content-dependent ν_0 raises precision in predict | Repaired, Prop. 2. ν_0 is evaluated once at birth and frozen in the item as its own prior; the kernel's stationary law is that birth prior; predict never raises any whitened precision eigenvalue (C3, C11). The KL-barycentre gate is kept only where it provably cannot create information (latent, per item); it is replaced by an AR(1) kernel on coupled blocks, because a per-item discount on a joint information can create information (C4) |
| CCC1 CC2-S1: the many-tuple write (A2) is overconfident and neither ADF nor VB | Repaired, §3.3, Prop. 1. The write is the VB coordinate step (CCC1's recommendation (a)), now with exact rank-one cross-precision among co-selected items. For one tuple it reproduces CC2's (A1) exactly (C5). Second-moment spread under ambiguity goes to τ², stated |
| CCC1 CC2-S2: "one layer cannot, two can" only for content-identified aspects | Restated, Prop. 9, with the condition and a separating example; "universal" dropped for a parsimony count |
| CCC2 CC1-S1: Kalman hierarchy pre-empted (GKA, KLA) | Conceded and cited, §6. Claims re-centred (§6.2) on mixture, existence and composition; Prop. 8 derives what the mixture represents that one exact Kalman layer cannot; Prop. 10 gives the parallel-scan form |
| CCC2 CC1-S2: two-clock survival is gamma frailty | Conceded, Prop. 7, with Vaupel–Manton–Stallard, Berzuini–Clayton and the recurrent-event frailty literature; what is lost by the rewind with two clocks is derived (a dropped negative cross-clock covariance, C6) |
| CCC2 CC2-S1/S2: beam = Expectation Truncation; write = Bayesian backfitting; core = cooperative VQ / additive FHMM | Conceded and cited. Kept as new only: the predictive beam as a proper training density, the attention-exact prior read with persistent counted items, the act and the need's pairwise inhibition. One property of the online share that batch Bayesian backfitting lacks is derived (§4.9) |
| CCC2 CC2-m2: ADF product drops explaining-away covariance | Repaired: cross-precision components (§3.3) |
| CCC3 CC1/CC2-S1: his face read by association, not through her own body | Repaired: the self-read presentation P^o (§3.7), Prop. 11 (what it infers that association cannot), Prop. 12 (never written) |
| CCC3 CC1-S2: hand-picked read-out list | Repaired: learned pooling over full item states and all presentations' posteriors (§3.8) |
| CCC3 CC2-S2: need scored one tick ahead only | Repaired: the act presents the set point against a learned-rate Laplace-horizon body prediction, closed form (§3.7, Prop. 13) |
| CCC3 seam: K4 | A per-block triple (ω_b, χ_b, σ_b) (§12). Decided nothing |

Minors: CCC1 m1 (Prop. 4 with return), m2 (Prop. 4 of CC1, stationarity condition), m3 (P2 is a projection), m4 (only harmonic plug-ins b/a are used, so a > 1 is not needed), m5 (GLA's per-coordinate gate admissible only on a diagonal latent precision; C4 shows why); CCC1 CC2-m1–m3; CCC2 m1–m4 of both; CCC3 m1–m5 (CC1) and m1–m4 (CC2): answered in place and listed in §16.

---

## 1. Objects

**Spaces.** A shared content block 𝒱 (d_v ≈ 280 raw typed coordinates: her face and voice y, her body b, his face and voice, both transcripts' features, timing). Per head h, a key space 𝒦_h (d_k). Per item, a latent 𝓛 (d_ℓ). Availability masks π_c ∈ [0, 1] carry typing, missing channels and the own-voice echo (π_c = 0).

**Heads, layers, items.** Layers ℓ = 1, 2; heads h ∈ 𝓗_ℓ, H in all; items j = 0..N_h per head, j = 0 the **null item** (contributes exactly 0, has a learned score). One **baseline** μ⁰ ∈ R^{d_v}, always active.

**Item (h, j), j ≥ 1.**

| block | variables | posterior family | stored |
|---|---|---|---|
| contribution | θ_hj ∈ R^{d_v} | Gaussian, per coordinate; jointly Gaussian with the other items of its **component** C | (Λ_Cc ∈ R^{|C|×|C|}, h_Cc ∈ R^{|C|}) per coordinate c, shared by the component |
| birth prior | m⁰_hj ∈ R^{d_v}, ν_hj > 0 | frozen at birth | m⁰_hj = m⁰_θ(k_birth), ν_hj = ν_θ(k_birth) |
| excess variability | τ²_hjc | Inverse-Gamma (a^τ, b^τ) per coordinate | 2 d_v |
| key | key mean and noise per key coordinate | Normal–Gamma (CC1's η^K) | 4 d_k |
| latent | z_hj ∈ R^{d_ℓ} | Gaussian (Λ^z, h^z), Λ^z diagonal + rank r_L | per item |
| existence | confirmed mass m; exposures e^k, k = 1..K_c; extra hazard exposure e^H | — | K_c + 2 |
| hazards | κ^k (endings per unit of clock k) | Gamma(α^k, β^k) per clock | 2K_c |
| volatilities | v^k (drift per unit of clock k, in floor units) | Inverse-Gamma(a^{v,k}, b^{v,k}) | 2K_c |
| sensitivities | ∂P_c/∂v^k, ∂μ_c/∂v^k | — | 2K_c d_v (only while the item is being updated) |

**Shared:** μ⁰ (flat prior); the floor σ²_c ~ IG(a^σ_c, b^σ_c).

**Components.** The items are partitioned into components of size ≤ K_comp (an inference budget, default 4). Items in different components are independent under q; items in one component carry a dense joint Gaussian per coordinate. Every item is born as a singleton.

**Harmonic plug-ins** (all that the operation ever reads from an IG posterior): σ̌²_c = b^σ_c/a^σ_c, τ̌²_hjc = b^τ/a^τ, v̂^k = b^{v,k}/a^{v,k}. These are 1/E[1/x], the VB plug-ins. No a > 1 condition is needed (CCC1 m4).

**Clocks.** Each clock k accrues at a rate ϖ^k_hj(t) ∈ [0, 1] per world time:
- k = 1, world time: ϖ¹ ≡ 1;
- k = 2, opportunity time: ϖ² = exp(−½ Σ_{c∈𝒦_h} π_c λ̄^K_c (k_c − μ̄^K_c)²), the item's key likelihood ratio (CC1);
- k ≥ 3 (optional capacity, K_c > 2): ϖ^k = σ(w_kᵀ φ_clock(c_t, f_hj)), a learned exposure functional of context and the item's own state (CCC3 m1). Initialised off (w_k's bias at −∞ in effect, so ϖ^k ≈ 0).

**Alive probability and mass.** φ_hj = Π_k (1 + e^k/β^k)^{−α^k} · e^{−e^H}; n̄_hj = n_0 + φ_hj m_hj.

---

## 2. The generative model the filter inverts

**Assignment.** Given context c_t, a tuple J = (J_h)_h ∈ Π_h {0..N_h} is drawn layer by layer:

π(J | c) = Π_ℓ Π_{h∈𝓗_ℓ} g_h(J_h | c, J_{<ℓ}),  g_h(j | ·) ∝ n̄_hj · exp(π_K ℓ^K_hj(κ_h)),  κ_h = Q_h(c, E_ℓ(J_{<ℓ})).   (M1)

ℓ^K_hj is the item's Normal–Gamma key log-predictive at κ_h; Q_h a deep query map; E_ℓ a set encoder of the **stored contents** (key means, contribution means) of the lower items chosen in J. The null item has score b_h(c).

**Content.** o^𝒱 = μ⁰ + Σ_h (θ_{hJ_h} + e_h) + ε, with e_h ~ 𝒩(0, τ²_{hJ_h}), ε ~ 𝒩(0, σ²), per coordinate, tempered by π. **Latent.** o^𝓛_h = A_t z_{hJ_h} + 𝒩(0, Π_t⁻¹) for each head with A_t = A_θ(c_t), Π_t = Π_θ(c_t), o^𝓛_h = B_{θ,h}(c_t). **Key.** k^h_t ~ the item's key law.

**Transition of an item over world increment Δ and clock increments Δ^k = ∫ϖ^k:**
1. *Existence:* ends at hazard Σ_k κ^k dΔ^k + H_θ dΔ; an ended item returns at R_θ. Ending is dormancy: its content stays.
2. *Contribution:* dθ = −Γ(θ − m*_hj) dt + (2Γ σ̌²/ν_hj)^{1/2} dW, with Γ dt = Σ_k (½ ν_hj v^k + λ^k_θ) dΔ^k. The first term is fluctuation–dissipation (CC1 §4.6); λ^k_θ ≥ 0 are learned departures, initialised at 0. The stationary law is 𝒩(m*_hj, σ̌²/ν_hj), with m*_hj = m⁰_hj − (σ̌²/ν_hj) g_hj, the **birth prior tilted by the frozen interaction gradient** g_hj (§3.1).
3. *Latent:* dz = (J_t − ½Q_hj)(Λ_∞(z − m⁰_𝓛) + g^z_hj) dt + Q_hj^{1/2} dW, Q_hj = Σ_k v̂^k Q̃_θ dΔ^k/dt, J_t skew. Stationary law 𝒩(m⁰_𝓛 − Λ_∞⁻¹ g^z_hj, Λ_∞⁻¹) for every skew J (Ma, Chen and Fox 2015, constant-coefficient case). Plus the latent power discount (§3.1 P4).

Nothing in (M1), the content model or the transition refers to a situation. Which causes are durable, volatile, mutually exclusive or additive is a posterior or a learned map.

---

## 3. The operation: one tick

### 3.1 Predict (lazy, exact over each item's interval since its last update)

**(P1) Existence.** As CC1 (P1) on K_c clocks: e^k += ϖ^k h, e^H += H_θ h; return by the exposure rewind u ≤ 1 solving φ(u·e) = φ + (1 − φ)(1 − e^{−R_θ h}).

**(P2) Contribution: an AR(1) kernel at the tilted birth law.** With the volatility-marginalised contraction

ρ₁ = e^{−Σ_k λ^k_θ Δ^k} · Π_k 𝓛_{a^{v,k}, b^{v,k}}(½ ν_hj Δ^k),  𝓛_{a,b}(x) = E_{v~IG(a,b)} e^{−xv} = 2(bx)^{a/2}K_a(2√(bx))/Γ(a),

the component's moments map as

μ⁻ = m* + R(μ − m*),  Σ⁻_c = R Σ_c R + (I − R²) σ̌²_c N⁻¹ + diag(ρ₂ − ρ₁²) ⊙ (μ_c − m*_c)²,   (P2)

with R = diag(ρ₁ over the component's items), N = diag(ν), ρ₂ the same product at doubled arguments. Read:
- the mean contraction is CC1's: the stretched exponential in the gap (exponent ½) from the IG marginal, kept;
- the variance uses the plug-in contraction ρ₁² in place of CC1's exact v-marginal ρ₂. This is a deliberate choice: for an item at least as precise as its prior, the plug-in kernel adds **at least as much** variance as the exact v-marginal (C11), and, unlike the exact v-marginal, it cannot move information between items of a component (C10 is the counterexample for the exact form, C11 the proof check for this one). It is the exact OU kernel at plug-in volatility, plus the mean-uncertainty term (which only adds). So (P2) is a moment projection, as CCC1 m3 asked to be said, and it errs only toward doubt.

**(P3) Latent: Cayley step with a frozen tilt.** G = (Δ + Σ_k Δ^k)(J_t − ½Q_hj)Λ_∞, F = (I − ½G)⁻¹(I + ½G),

ẑ⁻ = m*_z + F(ẑ − m*_z),  Σ^z⁻ = Σ_∞ + F(Σ^z − Σ_∞)Fᵀ,  m*_z = m⁰_𝓛 − Λ_∞⁻¹ g^z_hj.   (P3)

Q_d = Σ_∞ − FΣ_∞Fᵀ ⪰ 0 for every θ, because G's symmetric part in Σ_∞-whitened coordinates is −½Q̃-type and the Cayley map of such a generator is a contraction there (C3: 2000 random draws, min eigenvalue ≥ 0). The interaction enters only through the mean.

**The interaction energy and its frozen gradient.** F^int is CB1's attention energy over the items' self-presentations. At the start of the tick, g_hj = ∇_{θ_hj} F^int and g^z_hj = ∇_{z_hj} F^int are evaluated at the current means and **frozen**; the attention weights inside F^int are frozen with them (CC1's choice). Their Hessian is not used. §4.3 argues that this is required, not merely convenient.

**(P4) Latent power discount (per item only).** α = exp(−Σ_k λ^{z,k}_θ Δ^k); (Λ^z, h^z) ← α(Λ^z, h^z) + (1 − α)(Λ_∞, Λ_∞ m⁰_𝓛). This is the KL-barycentre (Kulhavý–Zarrop; Smith's power discount) that makes the Mesa layer the exact default latent step (CC1 §4.3). It is admitted only on a per-item block: on a joint information it can create information (C4: X − DXD has eigenvalue −0.62 for X = [[1,1],[1,1]], D = diag(1,0)). That is also why GLA's per-coordinate gate is admissible only when the latent precision is diagonal (CCC1 m5).

**Splits.** If a component would exceed K_comp after a merge (§3.3), the item with the smallest partial correlations is split off by the **marginal-preserving** projection (each part keeps its exact marginal; the cross-covariance is dropped). This is part of predict: it loses the mutual information between the parts and nothing else (§4.2).

### 3.2 Presentations and the beam E-step

A presentation is P = (keys, content o on a coordinate set with tempering π, latent targets, ω). Four presentations per tick:

| | coordinates presented | ω | used for |
|---|---|---|---|
| P^s_t (evidence) | write keys k^h_t = K_h(c^w_{t−1}, x_t, E_ℓ(J^s_{<ℓ})), all observed content u_t, latent targets | 1 | the write |
| P^π_t (prediction) | query keys only | 0 | the outer loss, reads |
| P^o_t (self-read) | query keys; his face and voice on **her** expressive coordinates 𝒱_y | 0 | reading him through her own body (§3.7) |
| P^a_t(ŷ) (act) | query keys; set point on horizon body predictions; ŷ on 𝒱_y | 0 | the act (§3.7) |

**Tuple score under the current q(θ)** (the VB E-step score, e and ε integrated in closed form):

ℓ_P(J) = log π(J | c) + Σ_c π_c [ log 𝒩(o_c; m_Jc, W_Jc) − ½ s_Jc/W_Jc ] + Σ_{h, active} κ(a^τ_{hJ_h}) + Σ_h ℓ^𝓛_{hJ_h},   (E)

- m_Jc = μ⁰_c + Σ_h μ_{hJ_h c};
- W_Jc = σ̌²_c + Σ_h τ̌²_{hJ_h c};
- s_Jc = Var_q(Σ_h θ_{hJ_h c}) = Σ_C 1ᵀ_{J∩C} Σ_Cc 1_{J∩C}, exact (components are independent under q);
- κ(a) = ½(ψ(a) − log a) ≤ 0 per active variance component: the VB price of an uncertain variance (E[log λ] = log(a/b) + ψ(a) − log a);
- ℓ^𝓛 is CC1's latent score with its trace term.

**The beam** (Expectation Truncation; Lücke and Eggert 2010). For each presentation, preselect per head the top m items by the mean-field residual score (one Gauss–Seidel sweep, warm-started), combine across heads layer by layer, keep the top k partial tuples by the pairwise field below, rescore the complete tuples exactly with (E). q_P(J) = softmax_{J∈B_P} ℓ_P(J). For P^π, the beam is chosen from the gate alone, so its renormalised density is a **proper density of the top-k gated model** (CCC1 CC2-m2: it is not a bound on the full model's NLL; said). A proposal temperature T_prop > 1 on the preselection keeps items outside every beam receiving gradient (the top-k load problem); T_prop is a learning hyperparameter.

**Pairwise field** (CC2 S1, unchanged at P = τ = 0): log π(J)𝒩(o; m_J, σ²) = const + Σ_h u_h(J_h) + Σ_{h<h'} w_{hh'}(J_h, J_{h'}), w = −Σ_c π_c μ_hjc μ_{h'j'c}/σ²_c. Explaining away as minus the contribution Gram matrix; LCA's inhibition (Rozell et al. 2008).

### 3.3 Update: one variational coordinate sweep (ω = 1 only)

**Merges.** For each tuple J ∈ B^s with q(J) above the beam's median, the components of its items are merged if the union has ≤ K_comp items. A merge enlarges the variational family, so the current q stays feasible and 𝓕 cannot rise (Prop. 1).

**Contributions (exact within components, mean field across).** For each component C and coordinate c:

Λ_Cc ← Λ⁻_Cc + Σ_{J∈B^s} q(J) (π_c/W_Jc) 1_{J∩C} 1ᵀ_{J∩C},
h_Cc ← h⁻_Cc + Σ_{J∈B^s} q(J) (π_c/W_Jc) (u_c − μ⁰_c − Σ_{h: J_h∉C} μ_{hJ_h c}) 1_{J∩C},
μ_C = Λ_Cc⁻¹ h_Cc.   (U-θ)

1_{J∩C} ∈ {0,1}^{|C|} marks the items of C in J. The increment is **rank one per tuple**: the exact Hessian of −½(o − Σθ)²/W in the tuple's contributions is 11ᵀ/W. Within a component this is the exact Gaussian conditional for the q-weighted likelihood; across components the other items enter at their means. Components are swept in Gauss–Seidel order (2 sweeps by default, an inference budget). Each sweep is a coordinate minimisation of 𝓕.

**For one tuple and one component holding all its items, (U-θ) is exactly CC2's (A1):** the joint conditional's marginal means and variances are μ_h + P_h r/V and P_h − P_h²/V, with negative cross-covariances (C5: max difference 2·10⁻¹⁶; cross-covariances −0.05 and −0.375). So the "residual at the precision left by every other source of uncertainty" is now the Schur complement of one joint step, not a separate rule. Under several tuples it is the VB step CCC1 recommended. The exclusive-KL posterior is narrower than the exact marginal under assignment ambiguity (CCC1's E8). The second-moment spread that an ambiguous assignment produces is not lost: it enters the excess variability below, which widens the item's predictive. This is the honest place of the approximation.

**Variance components (VB, conjugate).** With r_J = u − m_J,

E_q[e_h² | J] = τ̌⁴(r²_J + s_J)/W²_J + τ̌² − τ̌⁴/W_J,  a^τ += ½ Σ_{J∋(h,j)} q π_c,  b^τ += ½ Σ_{J∋(h,j)} q π_c E_q[e_h² | J],

and the floor likewise with E_q[ε² | J]. The τ² birth prior has a learned scale (CCC3 CC2-m1): it decides how much variability is called excess and therefore enters the volatility tests.

**Latent, keys, mass.** With r_hj = Σ_{J∋(h,j)} q(J): Λ^z += r A_tᵀΠ_tA_t, h^z += r A_tᵀΠ_t o^𝓛_h (RLS/Kalman); η^K += r π_K (1, k, k², 1); m += r. Clock bookkeeping τ^k ← 0 for items with r > 0.

### 3.4 Clock test (ADF), per item

The likelihood ratio of "ended" to "holds" is computed on the beam by changing only the item's mass:

Λ_hj = Z_{B^s}(n_hj = n_0) / Z_{B^s}(n_hj = n_0 + m_hj),  A*_hj = φ_hj / (φ_hj + (1 − φ_hj) Λ_hj).   (A)

Only the gate factors of tuples containing (h, j) and its head's normaliser change, so (A) costs O(k) per item. It reduces to CC1's (A) for one head and to CC2's identity L_E/L = (1 − r)/(1 − p) when the mass change is the whole item.

Then CC1's ADF moment match (H) per clock and the exposure rewind to φ(u·e) = A* (§4.7). An item absent from the beam has Λ = 1 exactly, so A* = φ and the step is the identity.

### 3.5 (numbering kept parallel to CC1; the reads are in §3.7)

### 3.6 Volatility: the exact observed information of the item's own innovations

For item (h, j), clock k, coordinate c, the item's predictive variance for its own channel in the selected tuples is T_c = W_J + s_J, with innovation ε_c = u_c − m_Jc (q-weighted over J ∋ (h, j)). Carry the forward sensitivities of the item's own filter with respect to v^k:

P'^k ← ∂/∂v^k of (P2) and of (U-θ)'s marginal variance; μ'^k likewise; ε'^k = −μ'^k(prior),

all closed-form derivatives of the two maps above, propagated lazily through gaps (in a gap, P' accrues the derivative of (P2) with respect to v^k, which is large when Δ^k is large). Then, in log-volatility units u = log v^k,

I^k_t = (v̂^k)² Σ_c π_c r_hj [½(T'_c/T_c)² + (ε'_c)²/T_c],   s^k_t = v̂^k Σ_c π_c r_hj [−½T'_c/T_c + ½ε²_c T'_c/T²_c − ε_c ε'_c/T_c],

a^{v,k} ← a^{v,k} + I^k_t,  b^{v,k} ← b^{v,k} + v̂^k (I^k_t + s^k_t),   (V)

with the step shortened to keep b^{v,k} ≥ ½ b^{v,k}_old (binds only in an item's first ticks, when one score can exceed half the accumulated scale).

- (V) is the IG kernel −Δa log v − Δb/v matched to the tick's exact expected curvature and score at v̂: Δb/Δa = v̂(1 + s/I) is one Fisher-scoring step, and its fixed point is the zero of the accumulated score, the maximum-likelihood volatility.
- a counts observed information in log-v units, which is exactly the curvature an IG(a, b) has in log v. So certainty about drift is **earned at the rate the data supply it, no faster and no slower**.
- Prop. 6 relates this to CC1's k² rule and to the smoothed two-slice statistic.

### 3.7 The reads that matter for the goal: self-read and act (ω = 0)

**Self-read P^o_t.** Present the query keys and his face and voice features on her own expressive coordinates: o^o_{𝒱_y} = Ψ(x^his_t), at a learned tempering π_o, nothing else. Ψ is the typing identity between the two F-typed streams (the same feature space: blendshapes, prosody); at S4 it is her own inverse model, behind the same interface. The beam posterior q_o(J) then completes everything else:

b̂^o_t = E_{q_o}[m_J]_{𝒱_b},  ẑ^o_t = E_{q_o}[ẑ_J],  F(P^o_t),  H(q_o).

That is: "what tuples of my own causes produce a face like this, and what body and latent go with them." It is Yoshida and Man's inversion of her own generative mapping, done by the same F. It is never written (Prop. 12).

**Act P^a_t(ŷ), with the need scored beyond the next tick.** For body coordinate k, a learned rate s_k > 0 defines the Laplace-horizon prediction of tuple J (a closed form per item):

m^b_{J,k}(s_k) = μ⁰_k + Σ_h ψ_{hJ_h,k}(s_k),
ψ_hj,k(s) = s∫₀^∞ e^{−st} φ_hj(t) [m*_hj + e^{−Γ̂_hj t}(μ_hj − m*_hj)]_k dt + [A_b · s(sI − G_hj)⁻¹(ẑ_hj − m*_z)]_k
        = L^φ(s) m*_k + (s/(s + Γ̂)) L^φ(s + Γ̂) (μ − m*)_k + [A_b s(sI − G)⁻¹(ẑ − m*_z)]_k,

i.e. the item's content weighted by its survival and contracted by its reversion, plus its latent's resolvent read through the body rows A_b of the latent observation. An ended item contributes nothing (its head's null item takes its place, an approximation that ignores which other item would be recruited). Γ̂ is the item's plug-in reversion rate, and the survival transform is closed form:

L^φ(s) = s∫₀^∞ e^{−st}(1 + t/β)^{−α} dt = sβ e^{sβ} E_α(sβ),  E_α(x) = x^{α−1}Γ(1 − α, x)   (C7: agreement to 10⁻⁸)

(one clock shown; with several clocks running at the item's recent rates the product is integrated the same way, by one quadrature in t). The act energy is CC2's with the horizon in place of the next tick:

F^a(ŷ) = −log Σ_{J∈B^a} π(J | c) Π_{k∈b} 𝒩(b*_k; m^b_{J,k}(s_k), V^b_{J,k}(s_k))^{g_k(x_k)} Π_{c∈y} 𝒩(ŷ_c; m_Jc, W_Jc + s_Jc)^{π_y},
ŷ̇ = −Γ_y ∇_ŷ F^a + (2T_yΓ_y)^{1/2} ξ, projected onto the face's and voice's innate limits,   (Act)

with x_k = |δ_k|/σ̃_k, δ = b − b*, and g_k(x) = ∫₀^x exp f_{θ,k}(u) du (CC2's learned monotone need precision, g(0) = 0). The need's pairwise inhibition (CC2's S2, "no double relief") carries over with m^b(s) in place of m^b.

### 3.8 The learned read-out (in place of a hand list)

f_hj = Φ(item state): a fixed injective featurisation of the item's whole stored state (log-masses, φ, log-exposures, (α, β), (a^v, b^v), log-diagonals of its precisions, its contribution and latent means, τ̌²). Then

ρ_t = ⊕_{P∈{s,π,o,a}} ⊕_{q=1..H_ρ} Σ_{(h,j)} softmax_{(h,j)}( w_{Pq}ᵀ U f_hj + log r^P_hj ) V_q f_hj  ⊕  [F(P), H(q_P), E_{q_P}[m_J]]_{P},   (R)

with r^P_hj = Σ_{J∋(h,j)} q_P(J) and U, V, w learned. Everything the state holds can reach the context, weighted by learning; nothing is privileged by the designer, including endings (CCC3 CC1-S2). The pool reads the posterior of each presentation, so the self-read and the act are inputs like any other.

**Two contexts.** c_t = [x_t, b_t, ρ_{t−1}] (the felt context: queries, reads, act), and c^w_t, the **write context**, the same with every block and read whose χ-setting is 0 masked (§12). Write keys and upper write gates are computed from c^w only.

---

## 4. Derivations

### 4.1 One free energy over items and tuples; per-tick descent

**Proposition 1.** Let 𝓕_t(q) = E_q[−log p(P^s_t, J, e, ε, θ, z, keys, variances | c^w_t)] − 𝓗(q) + log-normaliser terms of the predicted priors, with q = q(J) q(θ) q(z) q(keys) q(variances) q(e, ε | J), q(J) supported on B^s_t, and q(θ) a product over components of joint Gaussians. Then every step of §3.2–3.3 (the beam E-step, each component's contribution step, each Gauss–Seidel sweep, the variance-component steps, the latent, key and mass steps) is an exact coordinate minimiser of 𝓕_t within its block, and each merge enlarges the family. Hence 𝓕_t is non-increasing through the update, and repeated sweeps converge to a stationary point of 𝓕_t on the beam.

*Argument.* The model is conjugate-exponential once e and ε are augmented: the contribution block's optimal q given the others is ∝ exp E[log p], which is (U-θ) (Gaussian, rank-one per tuple; mean field across components); the variance blocks are IG conjugate steps; the beam step maximises the ELBO among q supported on B^s, at value log Z_B (CC2 §3.3, which is Lücke and Eggert's truncated bound). ∎

**What 𝓕_t does not cover, stated:** the clock ADF (§4.7, an inclusive-KL projection with its own first-order descent, CC1 Prop. 2(iii)); the volatility step (V) (a quasi-likelihood on the exact innovation likelihood); the split (part of predict). CC1's Prop. 1 thus carries over to the join for every block of the content, latent, key, variance and assignment state, which is what CCC1's join condition asked (its §8 item 1).

### 4.2 Certainty is only earned (CCC1 CC1-S3 repaired)

**Proposition 2.** Let every block's posterior be at least as precise as its birth prior (in Loewner order, in the prior-whitened coordinates, Σ̃ ⪯ I). This invariant holds at birth and is kept by every step. Then predict never raises any sorted eigenvalue of any block's whitened precision, for every θ:
- (P2): Σ̃⁻ = RΣ̃R + (I − R²) + (non-negative diagonal), so I − Σ̃⁻ ⪯-in-spectrum (I − Σ̃) because the sorted eigenvalues of R D̃ R are dominated by those of D̃ for D̃ ⪰ 0, ‖R‖ ≤ 1 (D̃^{1/2}R²D̃^{1/2} ⪯ D̃ and Weyl). C11: 20 000 random draws, no violation;
- (P3): Σ̃⁻ = I − F̃D̃F̃ᵀ with ‖F̃‖ ≤ 1, same argument (C3);
- (P4): a convex combination toward Λ_∞ of a per-item Λ ⪰ Λ_∞;
- the split: marginals unchanged, cross-information dropped: KL(q⁻‖p_0) = KL(q‖p_0) − I(parts) ≤ KL(q‖p_0);
- the existence block: hazards and volatilities are not touched by predict; exposures only grow (rewinds are confirmations, which are evidence).

Hence, with p_0 the product of birth priors, the information each item holds beyond its own prior can only fall in predict, and rises only through (U), (A)/(H) and (V), i.e. through evidence.

**Why the birth freeze answers CCC1 exactly.** CC1's failure was 1/κ⁻ = ρ₂/κ + (1 − ρ₂)/ν_0 with ν_0 = ν_θ(μ̄) re-evaluated as the mean moved, so ν_0 could exceed κ. Here ν_hj is evaluated once, at birth, and becomes part of the item's prior. The item starts at precision ν_hj and only gains, so the stationary law is never sharper than the item. The learned map ν_θ keeps its role (reversion strength and innate pseudo-count by content), but only at the moment the item is recruited, where it is a prior and not a departure. CCC1's option 2, made exact.

**Why a per-item power discount is not admitted on coupled blocks (C4).** With information X = 11ᵀ (only the sum known) and a discount that erases item 2's evidence, D X D = e₁e₁ᵀ: information about θ₁ alone, which X did not contain. A learned per-item gate on a joint posterior can therefore create certainty. The AR(1) kernel (P2) cannot (C11). So the KL-barycentre gate survives only on per-item blocks (the latent), where it gives Mesa exactly.

### 4.3 The stationary law with interaction (CCC1 CC1-S2 repaired)

**Proposition 3.** (a) For frozen gradients g, (P2) and (P3) are exact (plug-in) kernels whose stationary laws are 𝒩(m*, σ̌²/ν) and 𝒩(m⁰_𝓛 − Λ_∞⁻¹g^z, Λ_∞⁻¹): with G = (J − ½Q)Λ_∞, GΛ_∞⁻¹ + Λ_∞⁻¹Gᵀ + Q = J + Jᵀ = 0. (b) Q_d ⪰ 0 for every θ, F^int included (its Hessian is never in G). (c) If the means are at a joint fixed point of predict, Λ_∞(m − m⁰) + ∇F^int(m) = 0 (and the content analogue): the means sit at a critical point of the Gibbs energy E_0 + F^int that CC1's §2 item 5 named. So the Gibbs law's modes are the fixed points, and its covariance is the prior's.

**Why dropping the Hessian of F^int is required, not a shortcut.** Two cases:
- if F^int is locally convex, its Hessian would raise the stationary precision beyond the birth prior: certainty from other items' configuration, never from evidence, which Prop. 2 forbids;
- if it is non-convex (attention energies are), the Hessian can make the transition expansive and the covariance negative (CCC1's E3).

The gradient carries what the interaction is for (a pull toward mutual consistency), and the curvature is exactly the part that would violate either well-definedness or earned certainty. CCC1's "drift (J − ½Q)(Λ_∞(z − m⁰) + ∇F^int)" is adopted with the frozen-gradient discretisation.

### 4.4 Bounded prediction increase, with return (CCC1 m1)

With 𝒢(q) = −log Σ_J π(J | c)𝒩(o; m_J, W_J + s_J) on a fixed presentation, over one tick h:

𝒢(q⁻_{t+1}) − 𝒢(q_t) ≤ h Σ_{(h,j)} [ r_hj β_hj + R_θ (1 − φ_hj) m_hj / N̄_h ] + O(h²),

with β_hj CC1's per-item rate (hazards on K_c clocks, drift, reversion, learned departures) and the second term the increase CCC1's E1 found when a dormant, poorly fitting item returns. The return term is bounded by R_θ max_j m_j/N̄. The rest of CC1's Prop. 2 carries over per head.

### 4.5 Convergence under held input

Hold u and c fixed, and suppose the beam concentrates on one tuple J*.
- *Contributions:* each tick adds the same rank-one terms; the joint precision grows linearly, and the means converge to the weighted least-squares solution of the additive model, i.e. backfitting's fixed point (Buja, Hastie and Tibshirani 1989), with the gauge fixed by the proper birth priors.
- *Volatility:* (V)'s score is the exact score, so v̂^k converges to the maximum-likelihood volatility of the held stream, which is 0 when the input truly does not drift. Then certainty grows without bound, as it should: nothing has been seen to change. If the true drift is v > 0, v̂ → v and the precision settles at the finite Riccati fixed point κ* = w/2 + (w²/4 + w/q)^{1/2} (CC1 I11). This answers CCC3 m4: unbounded certainty occurs only for streams that are in fact static, not, as in CC1, because the volatility could not be learned.
- *Existence:* as CC1 Prop. 3 item 4 (responsible items certified at 1/t; addressed but disconfirmed competitors end and are kept dormant).

### 4.6 Volatility: what CC1's k² was, and what is exact now

**Proposition 6.** (a) For a single slice δ ~ 𝒩(0, q) observed through y = δ + noise of variance R (the filtered case, R = prior variance plus observation noise), the observed fraction of the complete-data information about log q is (1 − V/q)² = (q/T)² = k², with V the slice's posterior variance (missing-information principle; C1, exact). So CC1's Fisher weight is right for one filtered slice and wrong for a stream: the slices are informative jointly through the filter's own state.

(b) For a random walk observed in noise at steady state, the exact per-tick Fisher information is Whittle's (1/4π)∫(∂ log f/∂v)² dω with f = q + 2s²(1 − cos ω). The forward-sensitivity information of (V) matches it (C9: 40.27 against 39.53 at v = 0.01; 1.253 against 1.252 at v = 0.1; 0.0400 against 0.0400 at v = 1; the per-tick score has mean ≈ 0 and variance equal to the information). CC1 accrued 0.0047, 0.0041 and 0.0027.

(c) The slice-wise smoothed missing-information sum does **not** recover it (C2: 1.25 against 39.5 at v = 0.01, even at infinite lag): slices' conditional scores are dependent. What a smoothed two-slice statistic does recover exactly is the **score**: by Fisher's identity, ∂ log p(y)/∂v = Σ_t E[∂ log p(δ_t | v)/∂v | y_{1:T}], a sum of smoothed two-slice expectations (Segal and Weinstein 1989 for linear dynamic systems). The forward sensitivities compute the same score online without a lag (Cappé, Moulines and Rydén 2005, from prior reading). So the brief's "smoothed two-slice update" is (V)'s score; its information must come from the joint likelihood, which the sensitivities give.

*Consequence.* Within a 30-minute session the volatility is now learnable: about 7·10⁵ units of information at v = 0.01 instead of 84 (CCC1's table). Gaps remain the strongest single tests (large Δ^k makes T' large), but no longer the only ones. CC1's failure mode "volatility stuck near zero" goes: at small v̂ the information per tick is largest, so a real change is detected fast.

*Cost.* 2K_c scalars per updated item and coordinate. Items not updated carry their sensitivities lazily through gaps in closed form.

### 4.7 Two-clock survival against the frailty literature (CCC2 CC1-S2)

**Proposition 7.**
(a) *Per clock, this is gamma frailty.* A Gamma(α, β) frailty with cumulative hazard E gives population survival (1 + E/β)^{−α} (the Lomax law) and posterior Gamma(α, β + E) given survival; an observed ending adds one to the shape (Vaupel, Manton and Stallard 1979; Hougaard's texts, from prior reading). CC1's (S1) and the confirmation step are exactly this, one copy per clock. Nothing there is new.
(b) *Several time scales* are the multiple-time-scales problem of survival analysis (Berzuini and Clayton 1994, Bayesian, Gibbs-sampled, nonparametric rates; Iacobelli and Carstensen 2013, from prior reading). There the scales share one hazard surface. Here each clock has its own frailty and the hazard is additive across clocks.
(c) *Ending as dormancy with return* is the recurrent-event (shared-frailty) setting (Andersen–Gill; Hougaard; from prior reading), except that here an ended item's content is kept and it re-enters by the content test, not by a counting process.
(d) *What the rewind loses with two clocks.* After a partial test (A* ∈ (0, 1)), the exact posterior is A*·[alive: Π_k Gamma(α^k, β^k + e^k)] + (1 − A*)·[ended: Π_k Gamma(α^k, β^k) · (1 − e^{−Σ_kκ^k e^k}) / (1 − φ)]. The projected family {Π_k Gamma(α^k, β^k), untested exposure u·e} has 2K_c + 1 parameters and matches the 2K_c marginal moments and the alive probability exactly. It drops the **cross-clock covariance**, which the ended branch makes **negative**: conditioning on an ending is conditioning on a collider of the two rates, so they explain each other away (C6: Cov(κ^w, κ^o | ended) = −0.0195 at (α, β) = (2, 3), (1.5, 2), e = (1, 2); zero in the alive branch and the prior). It also drops the branch bimodality beyond second moments. It is the identity on uninformative tests (CC1 Prop. 5; Λ = 1 gives A* = φ).
(e) *What is new, stated narrowly:* the test of each frailty by the item's own likelihood ratio inside a content-addressed mixture (A); partial evidence represented by the rewind; K_c clocks whose exposure rates are the item's own key likelihood ratio or learned exposure functionals; and the joining of these frailties to content and volatility posteriors of the same item. The mean-field diagnosis (VB on (s, κ) loses the existence–rate correlation) is standard (Minka 2001) and is given as the reason for ADF, not as a finding.

### 4.8 What a mixture of filters represents that one exact Kalman layer cannot (CCC2 CC1-S1)

Call a **Gaussian filter layer** any layer whose state is a Gaussian posterior updated by Kalman/RLS steps with context-dependent observation maps, gains, transitions and noises: Gated KalmaNet (arXiv 2511.21016), Kalman Linear Attention (arXiv 2602.10743), MesaNet, Longhorn, (Gated) DeltaNet as approximations, S4/Mamba as steady-state or frozen-gain cases.

**Proposition 8.** Fix the context path (everything the layer's maps read, excluding the coordinates presented within the current query).
- (a) *Unimodality.* The Gaussian filter layer's one-step predictive is Gaussian. The item mixture's is a mixture of up to |B^π| Gaussians. For a predictive with two separated modes, every Gaussian approximation pays at least the mixture's entropy gap (≈ log 2 nats for well-separated equal modes).
- (b) *Completion is affine.* Presenting coordinates o_A (with ω = 0) and reading o_B, the Gaussian layer's completion E[o_B | o_A, past] is affine in o_A (Gaussian conditioning). The item mixture's is Σ_J q(J | o_A)(m_{J,B} + affine terms), a softmax-gated mixture of affine experts in o_A: a nonlinear, content-selected function (C8: E[o₂ | o₁] jumps from +2 to −2 across o₁ = 0 with two items; any Gaussian layer gives a line). As N grows, such gated mixtures approximate continuous conditional means on compacts (Jiang and Tanner 1999, from prior reading).
- (c) *Incompatible expectations across a gap.* Two items that predict incompatible content are kept separately, each with its own survival and volatility. After a gap, one confirmation certifies one of them (A) and leaves the other dormant. A Gaussian filter has merged them into one widened Gaussian, and a confirmation narrows that one Gaussian around the confirmed value, losing the other for good.
- (d) *Composition.* With additive heads, the mixture predicts out of the hull of everything stored (CC2 Prop. 1), and a single surprise is split by marginal uncertainty across factors (§4.9). A Gaussian filter's update is also a split (over state coordinates), but its predictive cannot be multimodal over combinations.

Caveat, stated: a deep stack of Gaussian filter layers with nonlinear maps between layers is a universal sequence model. The separation is about **what one state stores and how it is read**: N separately evidenced sufficient statistics selected by content and tested for existence, against one.

### 4.9 Composition and depth, restated (CCC1 CC2-S2; CCC2 CC2-S1/S2, m1, m3)

**What the online conjugate share has that batch Bayesian backfitting lacks.** D'Souza, Vijayakumar and Schaal (2004) share a residual among additive branches in proportion to their variances, in batch EM with fixed branch variances. Here the share is the joint posterior's: Δμ_C = Σ_C 1 (r/(1ᵀΣ1 + W)) for one tuple, with Σ the *current* marginal covariance, which predict re-inflates at each item's own learned volatility. Consequence: after a gap, a factor that has been seen to drift re-opens and takes the next surprise, while a stable factor of the same evidence count does not. Protection by evidence and re-opening by volatility, per factor and online, is not expressible with fixed branch variances.

**Proposition 9 (zero interaction contrast; the condition stated).** At one layer, m(a, b) − m(a, b′) − m(a′, b) + m(a′, b′) = 0 for items of different heads, an ANOVA identity of the additive model (not a size bound in Sanford, Hsu and Telgarsky's sense; the two are analogous only). Layer-1 gates are deep functions of c, so an interaction between aspects that the context **separates** is representable at one layer (one head with a gate computing the conjunction from cues; CCC1's XOR example). The genuine separation is: two aspects whose assignments are **not separable by c** and are identified only through content. Example: two causes with identical cue distributions, distinguishable only by what they add to 𝒱. A layer-1 gate cannot condition on either; their interaction needs an upper gate that reads the inferred lower assignment J_1 (M1). Universality is dropped as a claim (it is tabulation). The parsimony statement that has content: an upper head whose gate reads the assignments of a subset S of lower heads stores an |S|-way interaction with at most Π_{h∈S} N_h items, **only in cells met with a nonzero residual** (Frisch–Waugh–Lovell, CC2 Prop. 4), and the stored residual applies across every assignment of the heads outside S. Enumerating the same table at one layer needs Π_{all h} N_h items and does not generalise.

The comparison in CC2 Prop. 2 "information counted H times" holds only for a product (PoE) of independent heads, not a mixture (CCC1 CC2-m3); said. CC2's X8 formula ½(α_a + β_b + Eα + Eβ) needs A ⊥ B in the met distribution (CCC1 CC2-m1); said.

### 4.10 What the joined filter does that neither parent can

1. **Factors with clocks.** CC2 had additive factors and no clocks of its own; CC1 had clocks and no composition. Joined, a surprise is split by marginal uncertainty, which predict re-inflates at each factor's learned volatility on its own clocks (§4.9). Which aspect of a combination re-opens after a gap is a posterior.
2. **Existence tested per factor inside a joint explanation.** (A) computes an item's likelihood ratio with the other heads' items free to explain the rest. In CC1, a cause whose content is now partly explained by another aspect was disconfirmed; here it is tested only on its residual. (Illustration, not a part: an aspect of a combination can end while the others hold.)
3. **Explaining away that persists across ticks.** The cross-precision (C5) carries "the sum is known, the split is not" to the next tick and through the gap (P2 keeps it: RΣR). Neither parent had it (CC1: no composition; CC2: product projection).
4. **A horizon act over joint assignments.** The latent dynamics and survival (CC1) give each tuple a horizon body prediction; the joint posterior (CC2) commits to combinations whose summed horizon effect meets the deficit.
5. **A self-read that composes.** His face is decomposed into her own expressive factors, out of the hull of any single face she has made (Prop. 11(c)).

### 4.11 Parallel-scan form (CCC2's request)

**Proposition 10.** Freeze, for a training window, the responsibilities q_t(J), the component structure, the gate rates, the frozen gradients, the clock tests A*_t and the plug-in volatilities. Then each component's content block, each latent and each key block is a linear-Gaussian state-space model with time-varying, known parameters, and its filter is an all-prefix-sums problem with an associative operator (Särkkä and García-Fernández, IEEE TAC 66(1):299–306, 2021; KLA uses the information-form version). Exposures are additive. So the frozen filter runs in O(log T) depth. The full filter is the fixed point of the map "compute frozen quantities from the current trajectory, then scan"; Picard (Jacobi) iteration of that map is exact after at most T sweeps (each sweep makes at least one more prefix exact), and in practice is expected to need few, because responsibilities change slowly (DEER, Lim et al. 2024, arXiv 2309.12252, uses Newton for the same purpose). Expected, not shown: no run was made. The power discount (P4) and the AR(1) kernel (P2) are both affine in their state, so they compose inside the scan; the plug-in choice in (P2) is what keeps the component block linear-Gaussian (the exact v-marginal would not).

### 4.12 Reading him through her own body (CCC3 S1)

Write the **association read** for comparison: his face presented on his own coordinates 𝒱_his, completing her body: E_assoc[b | x] = E_{q(J | o_{𝒱his} = x)}[m^b_J]. It uses items that have covered both his face and her body.

**Proposition 11.** (a) The self-read and the association read coincide for every x only if, in her item bank, the conditional of her body given his face equals the conditional of her body given her own face at the same configuration, e.g. under complete mirroring in her lived history. In general they are different functions of the same state, and both enter c_{t+1}. (b) The self-read is defined for configurations of his face that have never co-occurred with any of her body states, provided she has produced them herself; the association read is not (it has no item covering that configuration of his face). (c) Through the additive heads, the self-read decomposes his configuration into her own expressive factors: it is defined even for his configurations out of the hull of any single face she has made, as a sum of her own components, and the beam's explaining away chooses which of her factors account for which part (CC2 Props. 1–2 applied to the query). (d) It costs one more beam per tick and writes nothing.

*Honest limit.* Seamless has no body block, so the body half of the self-read is learned only by living (CCC3 §8 item 3). Offline, the self-read completes her latent and her own other channels.

*Mirroring is not prevented and not assumed.* The self-read is one read among several; whether his face is understood as hers is a learned use of it in (R), not a constraint (Principle 3, D171).

### 4.13 Nothing is written from the self-read or the act

**Proposition 12.** The written state at t + 1 is a function of (the predicted state, P^s_t, c^w_t) only: (U-θ), the variance, latent, key and mass steps, (A)/(H) and (V) read nothing else. P^o and P^a have ω = 0. Hence: (i) no content that did not occur is ever written (the wish problem stays closed, CB1 §5; CC2 Prop. 6, including its sharpening that a one-energy variant would write the wish into the most mobile factors first); (ii) if the χ-setting of the self-read's and the act's read-outs is 0, the write is independent of them altogether; if it is 1, they can influence only **where** real evidence is filed (which items' write keys match), never what is written.

### 4.14 The horizon act

**Proposition 13.** (a) Satiation is exact: g(0) = 0, so at δ = 0 the act posterior is the habitual posterior, whatever s_k. (b) The horizon read is a query, so Prop. 12 holds. (c) Neither g nor s is trained by an objective that scores outcomes through the world: g by CC2's calibration gradient ∂S/∂g_k = E_post[d_k] − E_{r^a}[d_k]; s_k only by the likelihood of the realised discounted body b̄_k(s_k) = s_k∫e^{−s_kτ}b_{t+τ}dτ (computed in hindsight within the window) under the horizon predictive, with the selection weights held fixed (stop-gradient through r^a). So s_k is the horizon at which her horizon predictions are calibrated, nothing more. (d) An act whose body consequence arrives after seconds or minutes now has a route to selection: the latent resolvent and the item's survival carry it.

*Illustration, not a part:* a combination of her own outputs that has, in her history, gone with a slow return of a body variable toward its set point is preferred under that deficit over one whose effect is immediate but brief, if s_k has calibrated to the slower horizon.

---

## 5. Learning

**Inner (every tick, by living).** §3.1–3.6. No learning rate: steps are Bayes, VB coordinate minimisers, exact projections and the information-matched volatility step.

**Outer (offline on Seamless; replay at a small rate in living).**

𝓛(θ) = E Σ_t −log Σ_{J∈B_t} w_t(J) 𝒩(u^{scored}_{t+1}; m_J, W_J + s_J), untempered on scored coordinates,

- offline: w_t = π(J | c_t)/π(B^π | c_t) on the predictive beam (proper density of the top-k gated model); everything recorded is scored (imitation of the recorded self's output, and the contingency of the rest on it);
- living: w_t = r^a_t, the selection she acted on; her own output masked (efference, not evidence); body scored where σ_b = 1 (§12);
- cross-interaction bridges (CC2 §7.3): carry the state across a pair's successive interactions, apply the analytic gap step (P1)–(P4) for the recorded gap, score the first minute; the bridged graph credits how evidence was filed before the gap. Gaps of minutes only;
- gradients: through the closed-form tick and the beam scores at fixed B; windows of about 600 ticks; training by the Picard-scan form (Prop. 10).

**Degenerate optima, checked (Report 79 §4).** The inner temperings π are not scored by being lowered (untempered outer loss). The need precision g and horizon s are calibration-trained only. The cross-precision cannot be inflated by the outer loss: it is state, built only by (U-θ). ν_θ acts only at birth, so it cannot sharpen an item by being raised (Prop. 2). A residual risk: the learned τ² prior scale could be pushed up to widen all predictives; the outer loss scores calibrated densities, so over-wide predictives cost likelihood, and this is a calibration trade-off, not a degeneracy.

---

## 6. Against existing operations, in the original

### 6.1 Table

| Operation | Its form | Relation | What this does that it cannot |
|---|---|---|---|
| Softmax attention (Vaswani et al. 2017) | softmax(QKᵀ)V over a cache | layer-1 key-only predictive mean = multi-head attention, output projection absorbed (CC2 X7) | a posterior over joint assignments given partial content; a density; persistent counted items with existence and clocks |
| Linear attention, GLA, RetNet, Mamba-2 | S ← diag(α)S + kvᵀ | information vector without the solve (CC1 §4.3); per-coordinate gate only on diagonal precisions (C4) | the solve; per-item evidence; composition |
| DeltaNet, Gated DeltaNet, Longhorn, MesaNet | delta rule; proximal; exact ridge | the latent block of one item (Mesa exact, I6 of CC1) | a mixture of such regressors, content-selected, tested for existence |
| **Gated KalmaNet** (arXiv 2511.21016) | exact Kalman gain from full error covariance; DeltaNet family as identity-covariance approximations | **the Kalman hierarchy of the modern layers is theirs**; one item's latent is at least GKA | Prop. 8: multimodal predictive, nonlinear content-selected completion, existence across gaps, composition |
| **Kalman Linear Attention** (arXiv 2602.10743) | information-form Kalman layer as associative scan, with uncertainty | Prop. 10 uses the same scan per item at frozen responsibilities | as above |
| S4, S4D, Mamba | LTI / selective SSM | S4 as steady-state filter: CC1's Prop. 4 holds once Q₀ ≻ 𝐁𝐁ᵀ/Π (CCC1 m2, E5), as the model's stationary drift; Mamba with a frozen gain over opportunity time is a reading, not counted | per-item Riccati gain, poles and clocks; competition |
| Kalman filter; Gaussian-sum filter (Alspach and Sorenson 1972); **IMM** (Blom and Bar-Shalom 1988); switching LDS (Ghahramani and Hinton 2000); mixture Kalman filter (Chen and Liu 2000) | banks of Kalman filters, mixed by a Markov switch | the closest classical family: a bank of filters with a posterior over which is active | items are content-addressed by learned keys, not indexed by a Markov matrix; they **add** across heads; existence by frailty on K_c clocks; per-item learned volatility by exact information; a sequence-layer state trained end to end |
| **Recurrent switching LDS** (Linderman et al., AISTATS 2017, arXiv 1610.08466) | discrete switches whose transition depends on the continuous state | the closest *learned* switching model: switching that depends on content | additive composition and explaining away across factors; existence and dormancy rather than a switch; no sampling (closed-form tick) |
| Time-varying DP mixtures (Caron, Davy and Doucet 2007); latent-cause memory (Gershman, Blei and Niv 2010) | born, dying, drifting components by MCMC/SMC | closest for the existence part | deterministic conjugate frailties; additive heads; a sequence state |
| **Gamma frailty** (Vaupel, Manton and Stallard 1979); multiple time scales (Berzuini and Clayton 1994) | Lomax survival from Gamma rate uncertainty; survival on several scales | **per-clock existence is this** (Prop. 7) | partial tests by an in-mixture likelihood ratio; dormancy; the rewind; learned exposure clocks |
| **VB adaptive Kalman filter** (Särkkä and Nummenmaa 2009); IW extensions (Huang et al. 2017, prior reading) | IG/IW posteriors on noise inside a Kalman filter, VB | (V) is a variant | information-matched accrual on the exact innovation likelihood (Prop. 6), per item and per clock, tied to reversion by fluctuation–dissipation |
| Shumway–Stoffer EM; Segal and Weinstein (1989) | smoothed two-slice statistics for process-noise EM; score and Fisher information of linear dynamic systems | (V)'s score is theirs (Fisher's identity) | used online, per item, as a conjugate IG step with exact information |
| **Expectation Truncation** (Lücke and Eggert, JMLR 11, 2010) | EM on preselected joint states; bound with gap = excluded mass | **the beam posterior is this** | the predictive beam as a proper training density; the act and the self-read on beams |
| **Bayesian backfitting** (D'Souza, Vijayakumar and Schaal 2004); backfitting (Buja, Hastie and Tibshirani 1989) | residual shared by branch variances; Gauss–Seidel on normal equations | the write's fixed point and Gauss–Seidel sweeps | online, with marginal (cross-)covariances re-inflated per factor by learned volatility (§4.9) |
| Cooperative VQ, factorial learning (Zemel and Hinton 1994; Ghahramani 1995); **additive factorial HMMs** (Kolter and Jaakkola 2012) | additive per-factor contributions with a joint posterior | the generative core | persistent content-addressed items with existence, clocks and evidence; gates; depth over inferred causes; an act |
| Temporal parallelisation (Särkkä and García-Fernández 2021); DEER (Lim et al. 2024) | Kalman as associative scan; Newton fixed point for nonlinear RNNs | Prop. 10 | — |
| Memory networks, NTM, DNC | addressed read/write with usage allocation | allocation = posterior competition | usage replaced by tested survival (unused ≠ disconfirmed) |
| Modern Hopfield, Energy Transformer | descent on attention energy | F^int's frozen gradient in the transition | evidence- and clock-weighted, Gibbs-consistent per tick (Prop. 3) |
| Sparse coding, LCA (Rozell et al. 2008) | inhibition by the dictionary Gram matrix | the pairwise field | block one-hot persistent atoms written online; clocks |
| Predictive coding (Rao and Ballard 1999); active inference (Friston et al. 2016–2017; Parr et al. 2019) | precision-weighted errors; preferences as priors; factorised states with mean field | update = precision-weighted error at the posterior's own precision | additive likelihood, beam over joint factor states; the need as a precision g with g(0) = 0 at a horizon, the wish dichotomy derived; no preference distribution |
| Control as inference (Levine 2018) | condition on optimality | the act presentation, ω = 0 | g and s calibrated by proper scores |
| Simulation theory; Yoshida and Man | inferring another's state by inverting one's own model | the self-read | inside the same F, never written, composed from her own factors |

### 6.2 What I take to be new (re-centred on what survives)

1. **A content-addressed mixture of competing Gaussian filters that also adds across heads**, used as one sequence-layer state, with existence per item on several frailty clocks and dormancy. Props. 8 and 10 state what it represents beyond one exact Kalman layer and how it trains in parallel.
2. **Certainty only earned, as a theorem for every θ in this state** (Prop. 2): birth-frozen stationary laws, AR(1) kernels on coupled blocks, no interaction curvature, and the counterexample (C4) showing why a learned per-item discount cannot be used on joint posteriors. The principle "departures in the evolution" is DLM practice (Smith 1979; West and Harrison 1997); its consequence for coupled additive items is what is claimed.
3. **Exact information for per-item volatility online**, with the identity that CC1's k² was the single-slice missing-information share (Prop. 6). Small, but it turns a defect into a calibrated step.
4. **Explaining away that persists:** rank-one cross-precision among co-selected items, carried through gaps.
5. **The self-read and the horizon act as presentations of the same density**, with the need's pairwise inhibition over joint assignments at a horizon.
6. **The predictive beam as a proper training density** (with ET credited for the posterior beam).

Not claimed: the Kalman hierarchy (GKA, KLA); per-clock frailty; the beam bound; backfitting; the additive core; the skew-minus-PSD generator (Ma–Chen–Fox; shared across the line); readings of Mamba and S4.

---

## 7. Expressivity and inductive bias

**What the read spans.** A hierarchical mixture of additive Gaussian experts over raw content, with Π_h(N_h + 1) joint states from Σ_h N_h items; out-of-hull forecasts; nonlinear content-selected completion (Prop. 8b); multimodal predictives; through each latent, every stable LTI system (as a stationary model), and the Mesa step exactly.

**What the dynamics span.** In gaps: power-law (Lomax) fading of existence per clock; stretched-exponential reversion of contributions toward their (tilted) birth laws; re-opening at the rate each factor has been seen to drift; latent rotation with contraction tied to volatility. Under held input: convergence to the backfitting solution, with certainty bounded exactly when the stream drifts. At contact: in-mixture tests that certify or end factors, and calibrated learning of how fast they drift.

**Inductive bias, and why it fits an internal state.**
1. The world is a sum of persistent, separately caused contributions, plus exceptions met.
2. Surprise is blamed on what is least certain now, which includes what has been seen to drift since it was last tested.
3. What lasts is what has been tested over long exposures, on its own clocks.
4. Ending is not erasure.
5. Doubt can be learned; certainty is earned, item by item.
6. The other is read through her own repertoire as well as by association, and neither is written.

**Not represented, stated.**
- Order between causes (item-to-item transitions; CD3's slot). Survival and return are per item only.
- Multiplicative modulation between aspects at layer 1 (CCC3 CC2-m2): an aspect that scales another's intensity is stored only cell-wise by upper items, which do not generalise across cells. A log-additive sub-block would give it; I do not adopt it, to keep one density with additive sufficient statistics.
- Continuous factor magnitudes except through many items or the latent.
- Cross-covariance across components beyond K_comp.
- Within-item covariance on 𝒱 except through the cross-precision of co-selected items and the latent block (CCC3 CC1-m3); A_θ needs enough rank for the latter.

---

## 8. Cost (estimates, not measurements)

Sizes: two layers × 4 heads (H = 8), N = 1024 per head, d_v ≈ 330 with keys, d_ℓ = 64, r_L = 4, K_comp = 4, K_c = 2, beams k = 16, m = 4, 10 Hz.
- **E-step per presentation:** per-head residual scores O(HND) ≈ 2.7 MFLOP; pairwise proposals O(H²m²D); exact rescoring O(kHD). Four presentations: about 12 MFLOP per tick.
- **Write:** at most kH = 128 touched items; component solves O(D K_comp³) each: < 1 MFLOP.
- **Sensitivities (V):** 2K_c per touched item and coordinate: < 1 MFLOP.
- **Predict:** lazy; one Bessel evaluation per item per clock; Cayley solves O(d_ℓ r_L²) per scored item.
- **Total** of the order of 0.15–0.3 GFLOP/s, inside the M1 budget.
- **State:** components N H D K_comp floats ≈ 43 MB; sensitivities for active items ≈ 43 MB at most; the rest as CC1 (≈ 45 MB). About 150 MB fp32 against the 3 GB state budget.
- **Training:** Picard-scan sweeps over 600-tick windows; CC1's estimate of 100–150 GPU-hours, plus a factor for sweeps (expected 3–5). Not measured.

---

## 9. Failure modes

1. **VB narrowness under assignment ambiguity.** Contribution posteriors are narrower than the exact marginals when the beam is split (CCC1's E8). The spread is routed to τ², which is slower to learn than θ.
2. **Component budget.** With K_comp small, explaining away among more than K_comp co-active items is mean field again. Splits lose mutual information (by design, in the doubt direction).
3. **Beam misses.** Items never in a beam get no gradient offline; T_prop mitigates.
4. **Volatility early in an item's life.** (V)'s Fisher-scoring step can overshoot in the first ticks; the cone guard bounds it.
5. **ADF drops cross-clock covariance** (negative; C6), so an ending is blamed on both clocks.
6. **Frozen interaction gradients.** Large F^int gradients make (P2)/(P3) move stationary means abruptly; the backtracked Lipschitz bound of CC1 applies.
7. **Horizon read with K_c > 1 clocks** needs a 1-D quadrature per item per need coordinate.
8. **Learned maps decide what she can tell apart** (keys, queries, Ψ at S4) and are frozen live except in replay (CCC3 §8 item 4).
9. **Rare needs.** g gets few calibration samples when a deficit is rare; its innate initialisation f ≡ 0 then dominates (CCC3 CC2-m4). What holds it away from zero is that initialisation and a weight decay toward it, a learning hyperparameter; whether g may fall below the innate shape is a switch's place.

---

## 10. Breadth: what could emerge (illustrations only; none is a part of the operation)

*Each is a possible consequence after learning. No term, presentation or constant above names or encodes it.*
- *Illustration:* an aspect of a familiar combination fades in absence while the others hold, because its frailty is on a clock that ran.
- *Illustration:* after a gap, the first surprise is absorbed by the aspect that had been drifting, not by the long-stable one with the same history of confirmations.
- *Illustration:* "the sum is known, the split is not" carried for days: two co-occurring aspects whose separate contributions are resolved only when one appears without the other.
- *Illustration:* reading another's expression as a combination of her own expressive factors, including a combination she has never produced as a whole.
- *Illustration:* under a deficit, preferring the one combination of her own outputs whose effect, at the calibrated horizon, meets it, and not two that would each meet it.
- *Illustration:* read-outs of clocks, volatilities and self-read surprise, selected by the learned pool, as raw material for arousal-like or uncertainty-like structure. Read-outs, never variables.

---

## 11. Ablations derived from the equations (Principle 5)

| Remove | Predicted change (from the equations) |
|---|---|
| cross-precision (K_comp = 1) | explaining away resolved within one tick only; co-active aspects re-split each surprise as if independent; slower separation of co-occurring factors |
| additive heads (independent heads) | hull-bounded forecasts; no explaining away; no need inhibition across factors (CC2) |
| layer 2 | no interaction between content-identified aspects (Prop. 9) |
| exact information in (V) (revert to k²) | volatility learnable only from gaps; within-session drift invisible (Prop. 6) |
| birth-frozen ν (ν re-evaluated) | predict can sharpen vague items (CCC1 E6) |
| frailty clocks (one exponential clock) | survival exponential; no power law; no spacing effect (CC1 Prop. 5) |
| self-read | his face reaches her body predictions only by association; undefined for his configurations never co-occurring with her body states (Prop. 11b) |
| horizon (s → ∞) | the need selects only acts with immediate body consequences (Prop. 13d) |
| learned read-out (fixed list) | only designer-chosen statistics reach context and expression |
| ω split (act written as evidence) | the wish is written into the most mobile factors first (CC2 Prop. 6) |

---

## 12. Constants by class

**Learned parameters (outer; frozen live except replay):**
- key and query maps K_h, Q_h; set encoders E_ℓ; null scores b_h;
- latent maps A_θ, B_θ, Π_θ, including the body rows A_b used by the horizon read;
- inner temperings π (content, keys), π_o (self-read), π_y, Γ_y, T_y;
- birth maps m⁰_θ(k), ν_θ(k) (acting only at birth), n_0, the latent field (m⁰_𝓛, Λ_∞);
- transition departures H_θ, R_θ, λ^k_θ, λ^{z,k}_θ (initialised at 0); Q̃_θ; J's coefficients; F^int's maps;
- learned clocks w_k (if K_c > 2; initialised off);
- priors of σ² and τ² (including the τ² scale);
- read-out pool U, V, w_{Pq};
- need precision f_θ (g = ∫exp f; living only; initialised f ≡ 0) and horizon rates s_k (living only, calibration);
- innate clock priors (α_0, β_0)^k, (a_0, b_0)^{v,k}: learned only within the window.

**State (learned by living):** every item's component precision and mean, τ², keys, latent, masses, exposures, frailties, volatilities and sensitivities; μ⁰; σ²; the component partition.

**Learning hyperparameters:** optimiser, learning rate, batch, window (≈ 600 ticks), bridge window, replay rate and mix, clipping, Picard sweep count, proposal temperature T_prop, weight decay of f toward its innate shape.

**Inference budgets (the model is defined without them; they set only the size of an approximation):** beam k and m; K_comp; Gauss–Seidel sweeps.

**Structural choices, argued:**

| choice | argument |
|---|---|
| one density, additive across heads, gated mixture within | lowest-order form that leaves the hull, gives explaining away and contains multi-head attention as its prior read (CC2 §4) |
| shared floor + per-item excess variability | the identifiable gauge (CC2 §2.3) |
| VB (exclusive KL) for assignments, contributions, variances, latent; ADF (inclusive KL) for frailties | each is the divergence under which its block's step is exact or a coordinate minimiser (Prop. 1; Prop. 7) |
| rank-one cross-precision within components | the exact Hessian of an additive observation; K_comp bounds cost |
| marginal-preserving split | loses only mutual information: the doubt direction (Prop. 2) |
| birth-frozen ν and tilted birth law as stationary law | certainty only earned (Prop. 2) |
| AR(1) kernel with the v-marginalised contraction on contributions | exact at plug-in volatility; never moves information between items (C10, C11); keeps the scan linear (Prop. 10) |
| power discount only on per-item latent blocks | Mesa exact there; inadmissible on joint blocks (C4) |
| frozen interaction gradient, no Hessian | stationary law exact per tick; Q_d ⪰ 0; no unearned certainty (Prop. 3) |
| drift in units of the shared floor | the gauge unit, the same for every item of a coordinate, so a precise item does not drift less in absolute terms (answers CCC3 CC1-m2: CC1's own-spread units had that consequence; this choice removes it) |
| Gamma frailties on K_c clocks, ϖ¹ ≡ 1, ϖ² = key likelihood ratio | Lomax power law from rate uncertainty; "could have been tested" with no constant |
| information-matched volatility step | certainty about drift at the rate the data give it (Prop. 6) |
| evidence/query split ω | a need, a self-read and a prediction are queries, not observations |
| Laplace horizon with learned rate | closed form for OU, Lomax survival and linear latents (C7); calibratable |
| two contexts (felt c, write c^w) | the operational form of constraints §1's two-sector body; the place where K4 acts |
| sizes (N, H, L = 2, d_ℓ, r_L, 10 Hz) | capacity and cost (§8) |

No constant names a situation or a behaviour. No time constant is set: time scales are frailty and volatility posteriors, learned departures initialised at zero, or innate clock priors left at the switches' place.

---

## 13. Fit with constraints, and where the operator's switches have room (none decided)

**The per-block evidence setting (where the K4 question acts).** For every block b of 𝒱 (his face and voice, his words, her body coordinates individually, her outputs) and for every read (self-read, act, prediction), a triple:
- ω_b ∈ {0, 1}: the block is written as evidence in (U-θ), (A)/(H) and (V);
- χ_b ∈ {0, 1}: the block, or the read's output, enters the write context c^w, and so can influence where evidence is filed;
- σ_b ∈ {0, 1}: the block is scored in the living loss.

Every combination is the same operation. Readings:
- *Strict K4:* ω = χ = σ = 0 on his F-blocks, on the self-read's output, and on body coordinates that his signals move (the felt sector). The write and every learning signal are then functions of T, her own acts, her own learning-sector body and time only (constraints §1's B_T); her choices may still be conditioned on his face through c (K4b).
- *K4b as written:* ω = σ = 0 on his F-blocks, χ = 1: his face shapes where evidence is filed but writes and scores nothing.
- *Loose:* ω = 1 on his F-blocks.

One remaining loop, counted (K8): her own outputs are written (ω = 1 on 𝒱_y), and they are conditioned on his face. Under strict K4 that route stays. It is single-step per tick and is the same loop as in every prior design; masking 𝒱_y from the write would make her blind to her own expressions.

| switch | where the operation leaves room (neutral reading) |
|---|---|
| `own.time` | λ^k_θ and ν at birth (reversion), Q̃_θ and J (latent drift and phase in gaps), F^int's frozen pull, the learned clocks w_k, and whether self-generated presentations may be written (ω) |
| `ache.ages` | σ̃ in g (innate tolerance or a lived spread on its own clock); the innate priors of κ^w against κ^o; the horizon rates s_k for body variables in long deficits |
| `mourn.drains` | ν at birth and λ^k_θ for dormant items (whether a dormant item's content reverts in absence); under fluctuation–dissipation, a certified item reverts only through λ^k_θ |
| `detach`, `letgo.operator` | H_θ and R_θ for items keyed by one identity's cues; the null item's score; whether disconfirmation may end such items (it does by (A) as written) |
| `hostile.binds`, `bond.any` | the birth maps m⁰_θ, ν_θ over identity-keyed items, and which body coordinates enter keys |
| `L27`, `protest.valued` | none: nothing values her outputs by their effect on him; g and s are calibration-trained |
| K4 strictness | the (ω, χ, σ) triple above |

Before any long absence has been lived, behaviour over hours to days rests on the innate clock and volatility priors, which offline minute-scale data cannot inform. That is left at `own.time`, `ache.ages` and `mourn.drains`.

---

## 14. Retained from the parents (unchanged, with corrections noted)

- CC1 §4.1: one natural-parameter step per conjugate block (keys; the NG cone).
- CC1 §4.3 table, re-credited: GKA states the DeltaNet-family reading; Mesa is the exact per-item latent step under (P4).
- CC1 Prop. 4 (LTI SSM as steady-state filter) with CCC1 m2's condition Q₀ ≻ 𝐁𝐁ᵀ/Π for the model to be stationary; the "model drift" and "filter closed loop" readings kept apart.
- CC1 Prop. 5 (power law kept under uninformative tests), now per K_c clocks and with Λ = 1 from the beam.
- CC2's pairwise field, hull bound, Frisch–Waugh–Lovell for upper items, variance gauge, g and its calibration gradient, the act's fixed points and need inhibition, the factorial dichotomy.

---

## 15. Checks run (identities only; /tmp/claude-0/cd1/)

| check | what | result |
|---|---|---|
| C1 | single-slice observed Fisher fraction about log q equals (1 − V/q)² equals CC1's k² | equal to 6 digits in three cases |
| C2 | slice-wise smoothed missing-information sum vs Whittle (s² = 1, Δ = 0.1) | 1.25 vs 39.5 (v = 0.01), 0.125 vs 1.25, 0.012 vs 0.040: undercounts; fixed lags 1–30 shown |
| C3 | Cayley step with frozen tilt: Q_d ⪰ 0, sorted whitened spectrum of Σ non-decreasing (2000 draws) | min 4.7·10⁻⁹ ≥ 0 |
| C4 | per-item power discount on joint information creates information; per-item AR(1) kernel does not | eig(X − DXD) = (−0.62, 1.62); kernel min 1.1·10⁻⁹ ≥ 0 |
| C5 | VB rank-one cross-precision write = CC2's (A1) for one tuple | means and variances equal to 2·10⁻¹⁶; cross-covariances −0.05, −0.375 |
| C6 | ended branch of two-clock frailty: cross-clock covariance | −0.0195 (Monte Carlo 4·10⁶) |
| C7 | Laplace transform of Lomax survival = sβe^{sβ}E_α(sβ) | agreement to 10⁻⁸ at three settings |
| C8 | two-item mixture completion is a step in o₁ (a Gaussian layer's would be affine) | +2 → 0 → −2 |
| C9 | forward-sensitivity Fisher information and score of a random walk in noise vs Whittle (4·10⁵ ticks) | 40.27/39.53, 1.253/1.252, 0.0400/0.0400; mean score ≈ 0, score variance ≈ information |
| C10 | exact v-marginal kernel on a joint component can move information between items | min sorted-eigenvalue difference −0.37: inadmissible |
| C11 | plug-in AR(1) kernel on a joint component; plug-in variance ≥ exact v-marginal variance per item | min 2.8·10⁻¹⁰ ≥ 0; 0.712 ≥ 0.640, 0.965 ≥ 0.910, 0.919 ≥ 0.915 |

**Sources confirmed by search this round:**
- Särkkä and García-Fernández, Temporal parallelization of Bayesian smoothers, IEEE TAC 66(1):299–306, 2021; arXiv 1905.13002.
- Segal and Weinstein, A new method for evaluating the log-likelihood gradient, the Hessian, and the Fisher information matrix for linear dynamic systems, IEEE Trans. Inf. Theory 35(3):682–687, 1989 (abstract only).
- Linderman, Johnson, Miller, Adams, Blei and Paninski, Bayesian learning and inference in recurrent switching linear dynamical systems, AISTATS 2017, PMLR 54:914–922; arXiv 1610.08466.
- Berzuini and Clayton, Bayesian analysis of survival on multiple time scales, Stat. Med. 13(8):823–838, 1994.

**Confirmed by critic CCC2 this round (cited on that basis):** Gated KalmaNet (arXiv 2511.21016); Kalman Linear Attention (arXiv 2602.10743); Särkkä and Nummenmaa VB-AKF; Vaupel, Manton and Stallard 1979 (via reviews); Lücke and Eggert JMLR 11:2855; D'Souza, Vijayakumar and Schaal ICML 2004; Kolter and Jaakkola AISTATS 2012; Sanford, Hsu and Telgarsky arXiv 2408.14332; Caron, Davy and Doucet arXiv 1206.5254. Confirmed by CC1/CC2: Ma, Chen and Fox arXiv 1506.04696; Buja, Hastie and Tibshirani 1989; Rozell et al. 2008; MesaNet; Gated DeltaNet.

**From prior reading, not re-checked:** IMM (Blom and Bar-Shalom 1988); Gaussian-sum filters (Alspach and Sorenson 1972); Ghahramani and Hinton 2000; Chen and Liu 2000; Hougaard; Andersen–Gill; Iacobelli and Carstensen 2013; Minka 2001; Cappé, Moulines and Rydén 2005; Jiang and Tanner 1999; Shumway and Stoffer 1982; Lim et al. 2024 (DEER, arXiv 2309.12252); Smith 1979; West and Harrison 1997; Kulhavý and Zarrop 1993; Yoshida and Man.

---

## 16. Open weaknesses (plainly)

1. **No single Lyapunov function across ticks.** One free energy descends within the tick (Prop. 1); predict raises surprise by a bounded first-order amount (§4.4); the clock and volatility steps sit outside 𝓕.
2. **VB is narrow under assignment ambiguity**; the spread goes to τ² (§3.3).
3. **Cross-precision is bounded by K_comp**; beyond it, mean field.
4. **The existence block is ADF**: the negative cross-clock covariance and branch bimodality are dropped (Prop. 7d); the normaliser over the other items' existence uses their means.
5. **The parallel scan is exact only at frozen responsibilities**; the number of Picard sweeps is expected, not shown.
6. **The self-read needs a typed correspondence Ψ** between his and her expressive features. It is the identity of feature spaces now and her inverse model at S4; its body half is learned only by living.
7. **No order between causes**: transitions from item to item are absent (CD3's slot).
8. **Layer-1 multiplicative modulation** is not represented.
9. **Behaviour over the first long absences** rests on innate priors at the switches' place; offline data inform minute-scale gaps only.
10. **Cost:** four beams per tick and sensitivities add constant factors over CC1 and CC2.

---

## Hand-back

**Core equations.**
- **Density:** F(P) = −log Σ_J π(J | c) 𝒩_π(o; μ⁰ + Σ_h θ_{hJ_h}, σ̌² + Σ_h τ̌²_{hJ_h} + s_J), gate π = Π g_h(j | c, J_{<ℓ}) ∝ n̄ · key likelihood; n̄ = n_0 + φm, φ = Π_k(1 + e^k/β^k)^{−α^k} e^{−e^H} on K_c clocks.
- **Predict:** contributions μ⁻ = m* + R(μ − m*), Σ⁻ = RΣR + (I − R²)σ̌²/ν + (ρ₂ − ρ₁²)(μ − m*)², with R the IG-marginalised contraction, ν frozen at birth, m* = m⁰ − (σ̌²/ν)∇F^int (frozen); latent Cayley step on (J − ½Q)(Λ_∞(z − m⁰) + ∇F^int) with Q_d = Σ_∞ − FΣ_∞Fᵀ; per-item latent power discount; marginal-preserving splits.
- **Update (ω = 1):** ET beam q(J) ∝ e^{ℓ(J)}; per component Λ_C += Σ_J q(J)(π/W_J) 1_{J∩C}1ᵀ_{J∩C}, h_C += Σ_J q(J)(π/W_J)(residual against other components) 1_{J∩C}; Gauss–Seidel sweeps; VB variance components; latent RLS; key NG; m += r.
- **Tests:** A* = φ/(φ + (1 − φ)Z_B(n_0)/Z_B(n_0 + m)), then per-clock ADF plus rewind. Volatility: a += I_t, b += v̂(I_t + s_t), with the exact information and score from forward sensitivities.
- **Reads (ω = 0, never written):** prediction on the gate beam; self-read with his face on her 𝒱_y; act with the set point against the Laplace-horizon body prediction at precision g(|δ|/σ̃), g(0) = 0; read-out ρ = learned attention pool over full item states, weighted by every presentation's posterior. Write keys come from the write context c^w, with blocks masked by the (ω, χ, σ) setting.

**How each serious objection was answered.**
- CCC1 CC1-S1 (volatility): exact information by forward sensitivities. It matches Whittle (C9). CC1's k² is shown to be the filtered single-slice missing-information share (C1). The smoothed two-slice statistic gives the score (Fisher's identity), not the information (C2). **Holds.**
- CCC1 CC1-S2 (interaction): frozen-gradient tilt inside (J − ½Q)(…), no Hessian. Exact stationary law per tick and Q_d ⪰ 0 (C3); the means' fixed points are critical points of E_0 + F^int. **Holds.** The Gibbs covariance is not reproduced, by design.
- CCC1 CC1-S3 (unearned certainty): ν frozen at birth; AR(1) kernels on coupled blocks; power discount only per item (C4 counterexample, C11). Prop. 2 bounds every whitened eigenvalue. **Holds.**
- CCC1 CC2-S1 (tuple write): VB with rank-one cross-precision. It equals (A1) for one tuple (C5), and per-tick descent of one free energy holds (Prop. 1). **Holds**, with VB's narrowness under ambiguity stated.
- CCC1 CC2-S2: restated with the non-separable-by-context condition; a parsimony count replaces universality. **Holds.**
- CCC2 (GKA/KLA, frailty, ET, Bayesian backfitting, additive FHMM): all cited, and the claims re-centred. Prop. 8 (unimodality, affine completion, merging across gaps), Prop. 10 (scan at frozen responsibilities; Picard), Prop. 7 (frailty, multiple time scales; the rewind drops a negative cross-clock covariance, C6), and the online-share property of §4.9. **Props. 7 and 8 hold; Prop. 10 holds only partly** (exact per sweep; the sweep count is not shown).
- CCC3 S1 (association): self-read presentation. Prop. 11 (differs from association except under complete mirroring; defined out of association's support and out of hull) and Prop. 12 (never written). **Holds for the latent and her own channels; the body half needs living.**
- CCC3 CC1-S2 (hand list): learned pool (R). **Holds.**
- CCC3 CC2-S2 (one-tick need): Laplace-horizon act, closed form (C7), with satiation exact and g, s calibration-trained. **Holds**; it uses a quadrature with several clocks.
- K4: the (ω, χ, σ) per-block setting and two contexts. The own-output loop K8 is counted. Nothing is decided.

**Constants by class.**
- *Learned:* key, query and latent maps; temperings (including the self-read's); birth maps m⁰_θ, ν_θ (at birth only); departures H, R, λ (initialised 0); Q̃, J, F^int maps; σ² and τ² priors; read-out pool; g's f and the horizon rates s (living only); innate clock priors (window only).
- *State:* everything per item, the components, μ⁰ and σ².
- *Learning hyperparameters:* the usual, plus window, bridge, Picard sweeps, T_prop, and f's decay.
- *Inference budgets:* k, m, K_comp, sweeps.
- *Structural, argued:* §12 table.

**Main open weaknesses.**
- no cross-tick Lyapunov function;
- VB narrowness under ambiguity; the K_comp bound; ADF on existence;
- the scan is exact only at frozen responsibilities;
- the self-read's Ψ and its body half rest on living;
- no order between causes; no layer-1 multiplicative modulation;
- first long absences rest on innate priors at `own.time`, `ache.ages` and `mourn.drains`.
