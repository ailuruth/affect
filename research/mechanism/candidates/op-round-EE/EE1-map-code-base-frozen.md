# EE1: the map code base, frozen

Designer EE1, round EE, 2026-12-21. Slot: ED1 with ED2's lines as its certainty setting C (evidence clock, the predictive Student-t score weight with a floor on ν, the exact per-slot certainty with the participation-ratio read correction), the size setting S unchanged, and `write_form = slot | delta` as a further setting; EB1 and the Gated DeltaNet forms by flags; every coding defect CCED2 found fixed (NaN guards, the closing schedule outside checkpointed regions, per-stream decimation). Written so it can be coded directly.

**Read:** the EE brief; problem-core-operation.md (both decisions); brief.md (Goal, Principles); Report 129; ED1, ED2 and ED4 (its per-slot write, §2.1) in full; critic-CCED1, CCED2 and CCED3 in full; EB6 (§1–§6); the EC brief's v2 amendments and the ED brief's v3 amendments; X3 B2, B11 (op-round-EA); constraints.md (K4, K4b and the 2026-12-01 annotation); report.md rounds CH and CI on K4's word clause; training/data/README.md and loader.py, for field names and shapes only. No data was opened. Nothing was trained, simulated or run on data.

**Private checks** in /tmp/claude-0/EE1/ are not evidence; the text derives what each one confirms:
- chk.py: the pooled two-seat step with the moment-matched certainty against a brute-force Gaussian posterior (2,000 random cases with zero evidence and empty seats: mean 1.3·10⁻¹⁵, marginal precision 2·10⁻¹⁵ relative); the 2 × 2 closed form against a solve, its symmetry and det ≥ 1; the participation-ratio read correction under a recurring spread key (s = 2, 4, 8) and at birth; the slot and delta forms of setting C equal for one-hot keys; the hull bound of the slot forms over 10⁵ random two-seat steps (no violation); the predictive weight below 2 for ν > 1; no reflection in S (smallest eigenvalue 0.004 over 20,000 cases); a gap equal to its substeps in C (3·10⁻¹⁷); the evidence clock per lived second at decimations 1–3.
- len.py: token counts of the lines against ED1, in one convention.
- count.py: parameters, state, memory and the GPU-hour arithmetic.

---

## The three equations

One code base. Two settings (S: size decides; C: certainty decides), each exactly three display lines and three assignments, with line (3) shared. Each setting has two write forms, selected by `write_form`: **delta** (the recall error, as in ED1 and ED2) and **slot** (each slot's own error, ED4's and ED6's write). Seats r ∈ {∘ her, • him}; processed step t with elapsed time Δt_t.

### Setting S: size decides (ED1's, unchanged)

$$
\textbf{(1S) map}\qquad M_t \;=\; \underbrace{W_0+\gamma_t\odot(M_{t-1}-W_0-S_{t-1})+\alpha_t\odot S_{t-1}}_{\bar M_t}\;+\;\underbrace{\sum_{r}\operatorname{diag}\!\Big(\beta^r_t\odot m^r_t\odot\big[\,Y^r_t-(\bar M_t\odot K^r_t)\,\mathbf 1_K\big]\Big)\,\hat K^r_t}_{U_t}
$$

$$
\textbf{(2S) elastic part}\qquad S_t \;=\; \operatorname{clip}\!\big(\sigma_t\odot S_{t-1}+U_t,\;-\tau,\;\tau\big)
$$

With `write_form = slot`, U_t in (1S) and (2S) is replaced by its per-slot form:

$$
\textbf{(1S/slot)}\qquad M_t \;=\; \bar M_t\;+\;\underbrace{\textstyle\sum_{r}\big(\operatorname{diag}(\beta^r_t\odot m^r_t)\,\hat K^r_t\big)\odot\big(Y^r_t\mathbf 1_K^{\top}-\bar M_t\big)}_{U_t}
$$

### Setting C: certainty decides (ED2's lines, in ED1's layout and pooled closings)

$$
\textbf{(1C) map}\qquad M_t \;=\; \underbrace{W_0+\frac{\rho_t\odot\Lambda_{t-1}}{\underbrace{\rho_t\odot\Lambda_{t-1}+(1-\rho_t)\odot\Lambda_0}_{\bar\Lambda_t}}\odot(M_{t-1}-W_0)}_{\bar M_t}\;+\;\bar\Sigma_t\odot\Big[\mathbf K_t^{\top}\,\underbrace{\Pi_t\big(I_2+\mathbf K_t\,\mathrm{diag}(\bar\Sigma_t)\,\mathbf K_t^{\top}\Pi_t\big)^{-1}}_{G_t}\,\big(\mathbf y_t-\mathbf K_t\bar M_t\big)\Big]_{\text{row by row}}
$$

$$
\textbf{(2C) certainty}\qquad \Lambda_t \;=\; \bar\Lambda_t\;\oslash\;\Big(\mathbf 1-\bar\Sigma_t\odot\operatorname{diag}\big(\mathbf K_t^{\top}G_t\,\mathbf K_t\big)\Big)_{\text{row by row}}
$$

With `write_form = slot`, (1C) and (2C) are replaced by their per-slot (conjugate, evidence-counted) forms:

$$
\textbf{(1C/slot)}\qquad M_t \;=\; \bar M_t\;+\;\Lambda_t^{\odot-1}\odot\textstyle\sum_{r}\big(\operatorname{diag}(\pi^r_t)\,K^r_t\big)\odot\big(Y^r_t\mathbf 1_K^{\top}-\bar M_t\big)
\qquad\qquad
\textbf{(2C/slot)}\qquad \Lambda_t \;=\; \bar\Lambda_t+\textstyle\sum_{r}\operatorname{diag}(\pi^r_t)\,K^r_t
$$

### Line (3), the read, shared by both settings and both write forms

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\ \sigma^{2\,r}_t(\tau)\big) \;=\; \big(L\,G_\tau\,M_t k^r_t,\ (L\,G_\tau)^{\odot2}\,V_t(k^r_t)\,(k^r_t\odot k^r_t)\big)\;\oplus\; D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_t k^r_t;\ R_t(k^r_t);\ M_t q^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

- **Setting S:** V_t ≡ 0, R_t(k) = S_t k.
- **Setting C:** V_t(k) = (Λ₀ + n_eff(k)^{ψ} ⊙ (Λ_t − Λ₀)₊)^{⊙−1}, the state's variance with the lived part of certainty scaled by the read key's participation ratio n_eff(k) = (Σ_j k_j²)²/Σ_j k_j⁴, ψ ∈ [0, 1] learned per row group; R_t(k) = V_t(k)(k ⊙ k).
- ⊕ adds the means and adds the variances: the shared decoder D_θ gives a residual mean and a residual variance.

### The objects

The layout is ED1's, frozen (§1 gives it in full).
- **M_t ∈ ℝ^{P×K}** is the map. Its second state Z_t ∈ ℝ^{P×K} is S_t (setting S) or Λ_t (setting C). **Equal state:** both settings carry two P × K matrices. W₀ ∈ ℝ^{P×K} (the population map) is a trained parameter; so is Λ₀ in setting C (log-factorised row ⊕ slot). Σ̄ = Λ̄^{⊙−1}.
- **Rows are futures.** P = 2 × 7 × 65 = **910**. Row p = (o, h, c): person o in the reading seat's order (self, then other), bin h with edges e = (0, 0.1, 0.5, 1, 2, 5, 15, 60) s, live channel c (65).
- **Columns are K = 128 slots of lived context.** Keys and queries lie on the simplex with exact zeros: k^r_t = sparsemax(ℓ^r_t/T), q^r_t = sparsemax((q̃^r_t + G_need d_t)/T), where ℓ and q̃ are heads of the context c^r_t.
- **K^r_t ∈ Δ^{P×K}** is the pooled delayed-key matrix: row p holds k̄^r_{h(p)}(t), the keys of the moments whose bin h(p) closed in (T_{t−1}, T_t], pooled with weights proportional to the lived time each stands for (§1.5). A row is zero when nothing closed. **K̂^r_t** is K^r_t with each row divided by its own largest entry (0 where the row is zero).
- **Per row in setting C:** 𝐊_{t,p} = [K^∘_{t,p}; K^•_{t,p}] ∈ ℝ^{2×K}, 𝐲_{t,p} = (Y^∘_{t,p}, Y^•_{t,p}), Π_{t,p} = diag(π^∘_{t,p}, π^•_{t,p}). diag(𝐊ᵀG𝐊) ∈ ℝ^K has entry j equal to 𝐤_jᵀG𝐤_j, with 𝐤_j ∈ ℝ² column j of 𝐊.
- **Y^r_t ∈ ℝ^P is what actually followed:** the presence-weighted mean of live channel c of person o (seat r's order) over each closing moment's bin window, pooled the same way, from the read-only `lived` handle. It does not depend on θ. **m^r_t ∈ [0, 1]^P** is the pooled presence share × the operator's write factors (`self_write` on rows holding her features, `k4_write` per group on rows holding his); 0 where nothing closed and on a gap step. Both are precomputed per chunk outside autograd (§1.6).
- **Read (3).** G_τ ∈ ℝ^{1×7} is the fixed overlap map of the bins with the harness's late-half target window at τ. L ∈ ℝ^{69×65} is the harness's shared linear (H1) path per person, initialised at the identity on matched channels. Π applies one linear map per read (130 → 16, shared over bins). VIB and D_θ are the harness's 64-d code and decoder; κ_t its known inputs; φ(τ) its horizon embedding.

### Where-list

One linear head of c, then one named primitive each. Row-group heads have 14 outputs (person in seat order × bin), broadcast over the 65 channels, plus a static per-row bias.

**Shared**
- **Context:** c^r_t = MLP_θ(LN(x^r_t)), a stated MLP 482 → 576 → 512 (GELU), deterministic (x in §3).
- **Lived time behind a write:** ΔT_h(t) = Σ_{i closing bin h at t} Δt_i (§1.5).
- **The singular-evening factor ς** (one item; the operator's `innovation_bound` and `keep_singular` rows, §8). Per seat and row, of the moment's surprise z² (S: δ² in standardised units; C: ε̃²):
  - `off`: ς = 1;
  - `learned` (C only; in S it equals `off`): ς = (ν_g + 1)/(ν_g + ε̃²), **the predictive Student-t score weight** (the IRLS weight of the marginal Student-t predictive), with ν_g = ν_min / sigmoid(b_ν,g), ν_min = 1, so ν_g > 1 and ς < 2;
  - dilute at level ℓ ∈ {8, 4, 2}: ς = ℓ / max(|z|, ℓ), the Huber factor, written with a floor so neither the value nor its gradient is 0/0;
  - keep at (κ, n): below κ the factor of the `off` or `learned` level drawn with it; at |z| ≥ κ, ς = n (C: the moment counts as n confirmations); S: the gain becomes 1 − (1 − β)^n (the gain of n repeated writes).
  - **The operator's value always replaces the learned weight; it never multiplies it** (CCED3 G1).

**Setting S** (ED1's, unchanged)
- **Rates, decided at t − 1 from both seats:** r_γ = softplus(a_γ^∘ + a_γ^• + b_γ); r_λ = r_γ + softplus(a_λ^∘ + a_λ^• + b_λ); r_ζ = softplus(a_ζ^∘ + a_ζ^• + b_ζ).
- **The exact two-rate step:** ρ = r_λ + r_ζ − r_γ, φ₁(x) = −expm1(−x)/x (series below 10⁻⁴): γ = e^{−Δt r_γ}, σ = γe^{−Δtρ}, χ = γ r_ζ Δt φ₁(ρΔt), α = σ + χ.
- **Write gain:** β^r = (1 − e^{−ΔT_h softplus(a_ρ^r)}) ⊙ softmax_r(a_π^∘, a_π^•), then ς applied as above (gain over lived time × seat share × singular-evening factor; Σ_r β^r ≤ 1).
- **Threshold, static:** τ = τ_max · sig(b_τ) sig(b̄_τ)ᵀ ∈ [0, τ_max]^{P×K}.

**Setting C** (ED2's, with the ED critics' repairs)
- **Forgetting toward the population, exact in Δt:** ρ = exp(−Δt^clock · r), with r = r_min + softplus(a^row_g + a^slot_j + w_g E_{g,j} + b_ρ,p) (+ r_drain on the other-person rows, on gap steps only, §8):
  - a^row ∈ ℝ^{14} and a^slot ∈ ℝ^{128] are heads of both seats' c_{t−1}, summed;
  - E_{g,j} = log(1 + ε̄²_{g,j}): the key- and presence-weighted mean normalised surprise of the last step's observations on row group g and slot j, 0 where nothing touched (a cached projection of the last step, not a recurrence);
  - w_g a learned scalar per row group, initialised at 0; r_min the sampled minimum forgetting rate (`certainty_bounds`).
- **Evidence per seat and row:** π^r_p = s^r_p · m^r_p · φ_h · ς^r_p / ω^r_p, where:
  - **φ_h = min(1, ΔT_h / w_h)** is the evidence clock: w_h = e_{h+1} − e_h = (0.1, 0.4, 0.5, 1, 3, 10, 45) s, so overlapping windows count as the new seconds they add, not as fresh observations (CCED1 ED1-S1, CCED2 S3, CCED3 S1);
  - **ω^r_p = max(ω_min, softplus(a_ω,g + v_g ē^r_g + b_ω,p))** is the learned observation noise. ē^r_g = Σ_j k̄^r_{h,j} E_{g,j} gives the delayed key's cached slot surprise to the noise head, so the division of labour between ω and ς is learnable (CCED1 ED2-m2). ω_min sits on `innovation_bound` (ℓ⁻² at a dilute level, 10⁻⁶ otherwise);
  - **ε̃²** = (Y − k̄ᵀM̄)² / (k̄ᵀ diag(Σ̄) k̄ + ω), this seat's predictive normalised surprise (the diagonal of 𝐊Σ̄𝐊ᵀ + Ω, already formed for G).
- **Read correction:** n_eff(k) and ψ_g = sigmoid(b_ψ,g), as in line (3).

**Standard primitives used by name:** matrix products; sparsemax (Martins and Astudillo 2016); softmax over the two seats; softplus; sigmoid; exp, expm1, φ₁, log1p; elementwise clip, min, max and reciprocals; a closed-form 2 × 2 solve per row (one Kalman step); the predictive Student-t score weight (Agamennoni, Nieto and Nebot 2012's scale-mixture weight in its predictive form, named as a primitive as CCED1 ED1-m4 asked); LayerNorm; one stated MLP; the fixed overlap map G_τ; VIB (the harness's); a ring buffer, used as attention uses its KV cache. Nothing else.

### Honest count, and longer or shorter than ED1 (and ED2)

- **Three display lines and three assignments in each setting and write form:** (M, S, read) and (M, Λ, read). M̄, U, Λ̄ and G are underbraced, not stored. The 2 × 2 solve is one Kalman step. In the slot form of C, (1C/slot) divides by Λ_t of (2C/slot), which is computed first: two assignments, no hidden third.
- `write_form` is a choice between two complete line sets, like the setting itself. It adds no line to any run.
- **Against ED1** (token counts in one convention, len.py; the convention differs from ED1's own symbol counts, so compare only within it):

  | Line | ED1 | EE1 | |
  |---|---|---|---|
  | (1S), (2S), (3) | 37, 15, 50 | 37, 15, 50 | **identical** |
  | (1C) | 54 | 53 + G (shared with (2C)) | one shorter; G is now named |
  | (2C) | 14 (mean-field) | 16 (moment-matched) | two longer |
  | S total | 102 | 102 | **the same** |
  | C total | 118 | 119 | **+1 %** |
  | S/slot total | | 92 | 10 % shorter than S |
  | C/slot total | | 104 | 12 % shorter than C |

- **Against ED2:** (1C) and (2C) are ED2's lines (1) and (2) with M̄ written inline, as CCED1 asked; line (3) is ED1's shared read with the correction in V_t's definition. The comma clauses that CCED1 counted "at the edge" are gone.
- **The where-list is longer** by four items against ED1: φ (replacing ΔT/0.1), the singular-evening factor ς (it absorbs ED1's Student-t weight and Huber cap as one item), n_eff^ψ in V_t, and ē in the noise head. Every one was asked for by an ED critic or the EE brief. §14 lists which symbols leave once the comparison decides an arm.
- **In all: as long as ED1 in its lines (S identical, C +1 %), and its where-list a little longer.**

### Identities behind the lines

- **(1S) with (2S)** is EC1 exactly, with K̂ on the outer key: M̄ − W₀ = γW + (σ + χ)S is the exact two-rate step, and W_t = γW + χS + shrink(σS + U, τ). σ + χ − γ ≤ 0 at every Δt, so the elastic part never outlasts the plastic part.
- **No reflection (S, delta).** Per row, the error path's Jacobian is I − Σ_r β^r k̂^r k^{r⊤}, each term PSD with eigenvalue ‖k‖₂²/‖k‖∞ ≤ 1 on the simplex and Σβ ≤ 1. Pooled keys are simplex points. Every eigenvalue is in [0, 1].
- **(1C) is the exact posterior mean of both seats' pooled observations** under the diagonal prior N(M̄, diag Σ̄). Push-through: Π(I + BΠ)⁻¹ = (Π⁻¹ + B)⁻¹ when Π is invertible, with B = 𝐊Σ̄𝐊ᵀ. Π is never inverted, so π = 0 is safe, and det(I + BΠ) ≥ 1.
- **(2C) is the exact marginal posterior precision of every association** (moment matching, the forward-KL projection; Opper 1998, Minka 2001): Σ_post,jj = Σ̄_j − Σ̄_j²𝐤_jᵀG𝐤_j. Equivalently Λ_j = Λ̄_j + 𝐤_jᵀ(Π⁻¹ + 𝐊_{−j}Σ̄𝐊_{−j}ᵀ)⁻¹𝐤_j: the certainty of slot j rises by what the observations say about it once every other touched slot is treated as noise. It is never above the mean-field increment. **It is exact per step only.** Under a recurring spread key it converges to the mean-field rate (CCED1 ED2-S2): the slot certainties drift overconfident, and the read along that key underconfident by n_eff. Line (3)'s correction repairs the read (below); the slot certainties are what they are, and the `cov_form` arms measure it.
- **The read correction (3).** Under a key k spread evenly over s slots and repeated n times with evidence π, the exact read variance along k is 1/(sΛ₀ + nπ); the diagonal state gives 1/(sΛ₀ + nπ/s). Scaling the **lived part** Λ − Λ₀ by n_eff = s restores 1/(sΛ₀ + nπ) exactly (chk.py: 0.00050 against an exact 0.00050 at s = 2, 4, 8; the plain read gives 0.0010, 0.0020, 0.0039). At birth (Λ = Λ₀) it changes nothing, so the prior read stays exact. CCED1's literal form (divide the whole state term by n_eff) is exact asymptotically but overconfident by n_eff at birth (0.0625 against 0.25 at s = 4), so it is the arm, not the default. **Where it fails:** a spread read key over slots confirmed separately (two one-hot-confirmed slots read with (½, ½)) is made overconfident by up to n_eff (0.0025 against 0.0050). ψ ∈ [0, 1], learned per row group, trades the two cases, and the likelihood scores it.
- **The slot forms are the delta forms for one-hot keys.** With k = e_j the per-slot error is the recall error. In C, the product of the two seats' tempered likelihoods equals the joint Kalman step, and the per-slot certainty equals the moment-matched marginal (chk.py, exact to 10⁻¹⁰).
- **The slot forms are hull-bounded.** (1S/slot) at τ = 0 is M ← (1 − h)M̄ + Σ_r h^r Y^r per entry with Σ_r h^r ≤ 1, M̄ a convex mix of W₀ and M (ED4 §2.1). (1C/slot) is the information-form mean (Λ̄M̄ + Σ_r π^r k^r Y^r)/Λ, a convex mix of M̄ and the targets, M̄ a convex mix of W₀ and M because ρΛ/Λ̄ ∈ [0, 1]. Every entry stays in [min(W₀, Y), max(W₀, Y)] at any rate, clock, gap or order (no violation in 10⁵ random steps). With τ > 0 in S the bound widens by τ_max.
- **(1C/slot) with (2C/slot) is X3 B2 per association**, exactly: ν_j ← ρν_j + r_j π, μ_j ← μ_j + (r_jπ/ν_j)(o − μ_j), with the key share as the responsibility r_j and forgetting toward the population prior. It is the exact conjugate update under each slot's likelihood tempered by its key share. Plain k is used (not k̂), so a key conserves evidence: Σ_j of the certainty increments is π, and an encoder that spreads keys cannot manufacture certainty.
- **A gap is one step, exactly,** in every setting and form. On a gap step m = 0, so U = 0 and π = 0. (S): clip(σS) = σS (static τ, σ ≤ 1), and the 2 × 2 exponential composes. (C): stabilised forgetting composes (ρ₁ρ₂; chk.py 3·10⁻¹⁷). Rates are held over a gap (decided at the frame before it, or static under `gap_rates = static`).
- **The ceiling on certainty** (CCED1 ED1-m1). With r_min > 0: Λ ≤ Λ₀ + π_max/(1 − e^{−r_min Δt}), with π_max = φ_max · ς_max / ω_min, where ς_max = 2 at `learned` (ν > 1), 1 at `off` and dilute, n at keep. With r_min = 0 there is no ceiling, and that is the operator's `certainty_bounds`.

### Nestings, exact by flags (each pinned by a unit test, §2.7)

| Arm | Flags | What it is |
|---|---|---|
| **GDN-λ** | `second = size`, `tau = inf`, `r_zeta = 0` | W ≡ 0; S_t = σS(I − βk k̂ᵀ) + β(Y − W₀k)k̂ᵀ: Gated DeltaNet with gain β/‖k‖∞ |
| **GDN-γ** | `second = size`, `tau = 0` | S ≡ 0; M − W₀ decays at γ and takes the delta write |
| **GDN-κ** | `second = cert`, `cert_line = off` (Λ ≡ Λ₀) | two-seat normalised LMS **diagonally preconditioned by Λ₀ ∈ ℝ^{P×K}**: KDN's diagonal variant with a frozen covariance, not plain GDN (CCED1) |
| **two-rate** | `second = size`, `tau = inf`, r_ζ learned | Smith–Ghazizadeh–Shadmehr per association, exact over Δt |
| **EB1** | `reach = 1`, `rows = self` | one bin (bin 0), self rows only (P = 65) |
| **EC6** | `second = cert`, `cov_form = meanfield`, `sev = off` (ν = ∞), `evidence_clock = per_frame` | ED1's old setting C, ED2's baseline chain |
| **ED4's map on this layout** | `second = size`, `tau = 0`, `write_form = slot` (`maps = two` for ED4's two maps) | (1 − h)[W₀ + γ(M − W₀)] + hY per entry, hull-bounded (J-B's map) |
| **X3 B2 per association** | `second = cert`, `write_form = slot` | the evidence-counted conjugate slot step with forgetting toward the prior |

All GDN arms are Gated DeltaNet **on targets Y − W₀k, with delayed per-row keys and feature values**, not EB6's general GDN baseline.

---

## In words

- She keeps one map from "the lived context now" to "what each of us does in each of seven windows of the next minute". It is written late: each window, once lived, corrects the map along the key of the moment whose future it was.
- Read with the present key, the map is already a forecast of both people. In the certainty setting it also gives the spread of that forecast.
- Two answers to what lasts, in the same memory:
  - **size:** each correction is split entry by entry; what stays within a learned threshold fades in seconds, the excess lasts hours, and an exact two-rate step moves a learned share between them over any elapsed time;
  - **certainty:** every association carries its precision; it rises only by what an observation says about that association once the others it touches are treated as noise, and only as far as the observation confirms it; a confirmed association takes little from one surprise and keeps its content longer.
- And two answers to how a write lands: correct the recall (delta, which can combine slots) or move each touched slot toward what came (slot, which stays inside what was lived).
- Both seats write the one map and read it in their own seat order, so what she learns about him enters the map she acts from. Nothing names a slot, a future that matters or a lifetime.

---

## 1. The frozen layout

This is ED1's §1, frozen for every map design in round EE (EE1–EE4). Changes from ED1 are marked **[EE1]**; each is engineering, not a change of rows, bins, keys or the closing rule. A deviation is a flag with a stated reason.

### 1.1 Rows

- **P = 910,** index order **[o, h, c]**: o ∈ {self, other} in the reading seat's order (2), h bin (7), c channel (65). Tensors are [..., 2, 7, 65, K].
- **Channels:** `face_bs` 0–51; `head_deg` 52–54; `voice` 55–63 in VOICE_COLS order (f0_st, voiced_share, energy_db, vad_live, BU, r, q, BRE, a_on); the live speech row 64, log(1 + min(`stt_word_emits`, 3)).
- **Channel groups** (for `k4_write` and reports): face (52), head (3), voice (9), words (1).
- **Row groups:** (o, h), 14. Rate, noise, ν, w, v and ψ heads have 14 outputs.
- **Out of the rows:** `head_xyz` (rig-dependent; seamless-spec M1). It stays in E_in and in the loss. Arm `row_channels = 68`.
- **Standardisation:** train-split statistics over present frames; NaN → 0 after the presence bits are taken. The cache stores values unclipped; the clip is applied at load, per stream, at the sampled level (§4.3).

### 1.2 Bins

- **Edges e = (0, 0.1, 0.5, 1, 2, 5, 15, 60) s,** bins (e_h, e_{h+1}], tiling (0, 60 s] to the harness's 60-s lookahead. **Widths w = (0.1, 0.4, 0.5, 1, 3, 10, 45) s** [EE1: named, for φ].
- **Bin 0 is exactly the next 100-ms frame** at every decimation.
- **G_τ** maps bins to the harness's late-half window (τ/2, τ] by overlap; exact at τ ∈ {0.1, 1, 2} s. L_pred is also reported at the seven bin windows exactly.

### 1.3 Slots and keys

- **K = 128.** sparsemax(logits/T), T one learned scalar.
- **What is stored is the key logit** ℓ ∈ ℝ^{128} per seat, never the key; delayed keys are re-normalised at the current T.
- **Initial support** [EE1]: T is initialised so that about 8 slots are in a key's support under `write_form = delta`, and about 2 under `write_form = slot` (CCED1 ED4-S1: the slot write is a smoother of slot means unless keys are sharp). Support size is logged.
- **Arms** (`key_map`): sparsemax | top-k (K = 1,024, k_a = 8; gate only) | softmax | ReLU-L2.

### 1.4 The ring (sized in seconds) [EE1: a functional tensor]

- **The θ-dependent part is one tensor in the state:** `ring` [B, R, 2, 128] bf16, the key logits of both seats. Record i (the stream's i-th processed step) lives at position i mod R. It is written **out of place** each step (`torch.where` on one position), so a recomputed checkpoint segment writes nothing twice and no buffer is modified in place under autograd (CCED2 S2).
- **R = ⌈ring_seconds / tick⌉:** 640 at the 100-ms tick (`ring_seconds = 64`), 1,920 at 33 ms.
- **The θ-independent part** (each record's time, Δt, frame index, interaction index, validity) lives outside the step, in the iterator's per-stream metadata, carried across chunks (CPU or GPU, no gradient).
- **Gradient:** logits are attached within a chunk; the ring is detached at chunk ends with the rest of the state.
- **At a gap or a reset** nothing is done to the ring: the schedule simply never lists a record from before the gap (§1.6). That is ED1's invalidation, moved out of the step.

### 1.5 The closing rule (zero, one, two or more moments in one step)

- **Which moments close bin h at step t:** the valid records i with T_i + e_{h+1} ∈ (T_{t−1}, T_t], in time order, at most C_max = 4 per step and bin.
- **Zero:** no write to that bin's rows (m = 0, K = 0).
- **One or more: pooled** into one observation per seat and bin, with lived-time shares w_i = Δt_i/Σ_{i′}Δt_{i′}:
  - key k̄^r_h = Σ_i w_i sparsemax(ℓ^r_i/T), a point of the simplex, so both no-reflection bounds and both hull bounds hold;
  - per row, Ȳ_p = Σ_i w_i m_{i,p} Y_{i,p} / Σ_i w_i m_{i,p}, **set to 0 where Σ_i w_i m_{i,p} = 0** [EE1: CCED2 S1], and m̄_p = Σ_i w_i m_{i,p};
  - lived time ΔT_h = Σ_i Δt_i. The S gain and the C evidence clock read it.
- **Why pooling:** it is what a slower tick would have written; it is exact for one closing moment; the innovation is the weighted mean of the individual innovations at equal presence; and in setting C it keeps the solve at 2 × 2 (CCED2 ED2-S1, S2).
- **More than C_max** (only after a decimation change combined with a jitter drop, which per-stream decimation removes, §4.2): the rest stay behind and are written at the next steps against their exact windows. The backlog is bounded and logged.
- **Arm `closing = split`:** each closing moment is its own observation. In S, its own key with the share w_i of the gain. In C, a joint n_o × n_o solve with n_o ≤ 2 C_max (ED2's n_o = 4 form, generalised; gate only).

### 1.6 The closing schedule and the `lived` targets, precomputed per chunk [EE1: CCED2 S2, G3]

- **Which records close which bin at which step, with which shares and lived time, and what followed them, does not depend on θ.** So the iterator computes, for the whole chunk, before the forward pass and outside autograd:

  | Field | Shape | Type | Content |
  |---|---|---|---|
  | `pos` | [B, L, 7, 4] | int16 | ring positions of the closing records (0 where unused) |
  | `w` | [B, L, 7, 4] | fp32 | lived-time shares (0 where unused; rows sum to 1 or 0) |
  | `dT` | [B, L, 7] | fp32 | ΔT_h |
  | `Y`, `m` | [B, L, 2, 2, 7, 65] | fp16 | pooled targets and presence per seat, person in that seat's order, bin, channel; Y = 0 where m = 0; m = 0 on gap steps |
  | `head` | [B, L] | int16 | the ring position this step writes |

- **The capacity assert is a check on the schedule:** no listed record is older than R steps. It runs once per chunk, before the forward pass.
- **Training back end:** prefix sums over `tgt_buf` extended **640 frames backward** (the closing windows of the previous chunk's last minute), per interaction segment, with each window cut at its moment's interaction end and clipped at the stream's sampled clip level. At B = 64, L = 600, Y and m in fp16 are about 0.28 GB per chunk.
- **Live back end:** the same schedule computed step by step (a loop over 7 bins), with trailing sums over a 64-s ring of both people's live channel frames (640 × 2 × 65 fp16).
- **Her rows' live target is the `need_acts_stored` (ϑ_N) row** (need-free act, realised act, or a mix): `lived` takes the source as an argument. On Seamless both people are observed humans.
- **Leak test (H3):** permuting frames after T_t changes no Y, m, w or dT used at t.

### 1.7 The H1 path

mu_lin[τ] = L(Σ_h g_h(τ)(M k)_{o,h,:}) per person, and var_lin[τ] = (L ⊙ L)(Σ_h g_h(τ)²(V(k)(k ⊙ k))_{o,h,:}) in setting C. The decoder adds its residual mean and variance. Rows are independent in the model, so pushing row variances through G_τ and L with squared weights is exact given the diagonal posterior.

### 1.8 What other map designs may add, and must keep

- **Keep:** P, the row order, the bins and widths, F and its order, K, sparsemax keys from stored logits, the ring as a functional logit tensor with positions i mod R, its sizing in seconds, the precomputed schedule and its fields, the pooled closing rule (or its `split` arm), the `lived` signature, G_τ, the H1 path.
- **May add:** ring fields and a longer ring (EE2's store: pointers into the recorded stream, birth surprise, a partner tag; the closing pointers keep running over the last 64 s); observations beyond the two pooled ones in setting C, through the joint solve of `cert_write(…, n_o)` (§2.5), which is how EE2's replayed writes enter (§14).

---

## 2. Code-base structure

### 2.1 Modules

```
mapfamily/
  layout.py        Layout: edges, widths, channels and groups, P, row groups, rowexp (14 -> rows), G_tau, seat order, her/his row masks
  schedule.py      Scheduler (no grad): closing schedule per chunk (pos, w, dT, head) from dt, gap, reset, fidx, iid and carried ring
                   metadata; capacity check; backlog; the live step-by-step variant
  lived.py         Lived: training back end (prefix sums over tgt_buf with a 640-frame back-buffer) and live back end (trailing sums);
                   pooled (Y, m) with the 0/0 guard; clip at the stream's level; the need_acts_stored source argument
  keys.py          sparsemax, top-k, softmax, relu_l2; temperature
  context.py       build_x (482), LN + MLP (482 -> 576 -> 512), heads per setting
  singular.py      the singular-evening factor (off | learned | dilute(l) | keep(kappa, n)), override semantics, S and C forms
  second/size.py   forget_S (exact 2x2 step, phi1), gain_S, write_S (delta | slot), clip
  second/cert.py   forget_C (stabilised, drain), evidence (phi, omega with e-bar, singular factor), kalman2_mm (delta) and its
                   hand-written backward, slot_C, slot_surprise (E), var_read (n_eff^psi)
  second/none.py   the GDN arms: size path with tau in {inf, 0}; cert path with the certainty line off
  core.py          MapCore(Entrant): map_step (pure); chunk forward with checkpointing every 25 steps; reads; H1 outputs; logs()
  config.py        Flags (arms; one value per run) and OperatorRows (sampled per stream; u in R^11 to c)
  recipe.py        sampling of operator rows, curriculum, optimiser, gate checks, run plan, triggers
  tests/           unit tests that pin each nesting and each guard (§2.7)
```

`MapCore` implements EB6 §5.5: `init_state(B)`, `forward(e, x, mbits, kappa, dt, reset, S, sched) → (r, S)`, `extra_loss()`, `logs()`, and returns (mu_lin, var_lin) to the H1 hook. **The only addition to EB6's interface is `sched`,** the precomputed schedule and targets of §1.6.

### 2.2 Flags (arms; one value per run, chosen by the comparison, never by the operator)

| Flag | Values (default first) | What it selects |
|---|---|---|
| `second` | `size` \| `cert` \| `none` | the second state: S, Λ, or none (GDN arms) |
| `write_form` | `delta` \| `slot` | recall error, or each slot's own error (§ the equations) |
| `cert_line` (with `cert`) | on \| off | off: Λ ≡ Λ₀ (GDN-κ) |
| `reach` | 7 \| 1 | bins; 1 with `rows = self` is the EB1 arm |
| `rows` | `both` \| `self` | person rows read and written |
| `row_channels` | 65 \| 68 | 68 adds `head_xyz` |
| `tau` | static \| `inf` \| `zero` \| `context` | S's threshold; `inf` (two-rate, or GDN-λ with r_ζ = 0); `zero` (GDN-γ); EB3's context τ |
| `r_zeta` | learned \| 0 | consolidation |
| `beta_norm` | `khat` \| `plain` | S's gain over the key's largest entry, or plain |
| `key_map` | sparsemax \| topk \| softmax \| relu_l2 | §1.3 |
| `delay_source` | ring \| trace | the trace arm (multi-scale SR form, no ring) |
| `closing` | pool \| split | §1.5 |
| `gap_rates` | last \| static | rates over a gap from the last frame's heads, or from the biases |
| `cov_form` | moment \| meanfield | (2C) as written, or EC6's Λ̄ + Σ_r diag(π)(K ⊙ K) |
| `evidence_clock` | phi \| learned \| per_frame | φ_h; 1 − e^{−ΔT softplus(a_g)} per row group initialised at φ (CCED3); ED1's ΔT/0.1 |
| `t_weight` | predictive \| vb1 | the score weight of the predictive; or one VB iteration with the posterior residual, γ̄ = (δ²ω²/(b + ω)² + bω/(b + ω))/ω (CCED1) |
| `robust` | both \| certainty | ς in the mean and the certainty; or in the certainty only (ED2's arm 4) |
| `read_corr` | lived \| none \| div | n_eff^ψ on the lived part; none (ψ ≡ 0); CCED1's division of the whole state term |
| `surprise_feed` | on \| off | w_g E in the forgetting rate and v_g ē in ω; off sets both to 0 |
| `forget_form` | stabilised \| kdn_drift | KDN-type process noise |
| `cert_scope` | association \| slot | one precision per slot |
| `maps` | one \| two | one map for both seats, or one per seat |
| `context_clock` | off \| on | a diagonal linear recurrence inside c |
| `alpha_s` | 0 \| 1 | the state read's own likelihood as an extra term (GDN-κ carries it too in the arm) |
| `his_seat_loss` | 0 \| 1 | λ_•: his seat's L_pred as an extra term. **0 is the default** (CCED2 minor 1), so the main runs are harness v3's extras-off runs |
| `write_steps` | all \| events | J-E: m = 0 on steps without a unit event (EE4's arm in this code) |

### 2.3 Operator rows (configurations; sampled per stream where trainable, given to c as u ∈ ℝ^{11})

u = [s^∘ (1); s^• face, head, voice, words (4); `k4_words_input` bit (1); 1/ℓ (1; 0 when no dilute level); the learned-ν bit (1); 1/κ (1; 0 when keep is unset); log n_keep (1; 0 when unset); the r_min code (1)]. §8 gives every row, its meaning and its training range. None has a value chosen here.

### 2.4 Tensors

**State per stream** (carried across steps, chunks, interactions and, live, days)

| Tensor | Shape | Type | Numbers |
|---|---|---|---|
| M | [2, 7, 65, 128] | fp32 | 116,480 |
| Z (S or Λ) | [2, 7, 65, 128] | fp32 | 116,480 |
| ring | [640, 2, 128] | bf16 | 163,840 |
| k_{t−1} | [2, 128] | fp32 | 256 |
| E (setting C) | [14, 128] | fp32 | 1,792 |
| rates for the next step | S: [3, 2, 7, 65]; C: [14] + [128] heads (the full r is formed in the step) | fp32 | 2,730 or 142 |
| live only: feature ring for `lived`; ring metadata | [640, 2, 65] fp16; [640] × 5 | | 83,200; 3,200 |

About 0.40 M numbers (≈ 1.3 MB) per stream, plus 0.17 MB live for the feature ring. It does not grow with the life lived.

**Per step (B streams; both seats in one pass)**

| Tensor | Shape |
|---|---|
| e (harness E_in) | [B, 2, 128] |
| κ continuous part | [B, 6]: `vad_live` of both, face presence of both, the gap flag, log(δt + 0.01 s) (CCED2 G8) |
| u, dt, gap, reset | [B, 11], [B], [B], [B] |
| schedule slice | pos, w [B, 7, 4]; dT [B, 7]; Y, m [B, 2, 2, 7, 65]; head [B] |
| gathered logits | [B, 7, 4, 2, 128] |
| pooled delayed keys K | [B, 7, 2, 128] (the per-row key matrix is never formed) |
| innovation δ | [B, 2, 2, 7, 65] |
| x, c | [B, 2, 482], [B, 2, 512] |
| read vector r | [B, 2, 848] (3 × 7 × 16 + 512) → harness W_z |
| mu_lin, var_lin | [B, 2, 2, 7, 69] before G_τ |

### 2.5 Forward pass (30 lines; both settings, both write forms)

```python
# B streams; seats s=0 her, 1 him; rows (o,h,c): o person in seat order 2, bin h 7, chan c 65; K=128 slots; C=4 closings
def map_step(inp, sch, st, W, cfg):                       # pure function of (inputs, schedule slice, state): checkpoint-safe
    st = tree_where(inp.reset, W.init_state(), st)        # per-slot reset at a session start (EB6 §5.5)
    M, Z, ring, kp, E, rt = st                            # M,Z:[B,2,7,65,K]; ring:[B,R,2,K] bf16; kp:[B,2,K]; E:[B,14,K]
    Tg = cfg.absence_clock(inp.dt, inp.gap, inp.u)        # [B] Δt the decays see (own.time on gap steps)
    Mb, Zb = W.forget(M, Z, Tg, rt, inp.gap, cfg, inp.u)  # S: exact 2x2 step; C: stabilised forgetting (+ drain on gap steps)
    lg = batched_gather(ring, sch.pos).float() / W.T      # [B,7,4,2,K] logits of the closing records
    Kd = einsum('bhc,bhcsj->bhsj', sch.w, sparsemax(lg))  # pooled delayed keys [B,7,2,K]; exactly 0 where nothing closed
    inn = sch.Y - einsum('bohcj,bhsj->bsohc', Mb, Kd)     # recall innovation per seat [B,2,2,7,65]
    m = sch.m * cfg.write_factors(inp.u)                  # presence x self_write / k4_write; 0 on gap steps (schedule)
    pr = W.Pm(LN(einsum('bohcj,bsj->bsohc', Mb, kp).flatten(2)))                    # [B,2,64] prior read at the last key
    x = cat(inp.e, inp.e.flip(1), W.inn0(inn, Zb, Kd), pr, W.summ(Zb, kp), bc(inp.kap, inp.u, W.role), -1)  # [B,2,482]
    hd = W.H(W.mlp(LN(x)))                                # deterministic c [B,2,512] and its heads
    if cfg.second == 'size':                              # (also GDN-λ, GDN-γ, ED4's map)
        beta = W.gain_S(hd, sch.dT, inn, cfg, inp.u)      # gain over lived time x seat share x ς  [B,2,2,7,65]
        U = W.write_S(beta * m, inn, Mb, sch.Y, Kd, cfg.write_form)   # delta: Σ diag(βmδ)K̂ ; slot: Σ H⊙(Y1ᵀ−M̄)
        M_new, Z_new = Mb + U, clamp(Zb + U, -W.tau, W.tau)           # (1S), (2S)
    else:                                                 # (also GDN-κ: Zb ≡ Λ0, line (2C) off)
        pi, e2 = W.evidence(m, sch.dT, hd, inn, Zb, Kd, E, cfg, inp.u)       # s·m·φ·ς/ω  [B,2,2,7,65]
        M_new, Z_new = W.cert_write(Mb, Zb, Kd, inn, sch.Y, pi, cfg)         # (1C),(2C) or their slot forms
        E = W.slot_surprise(e2, m, Kd)                    # [B,14,K] log1p key-weighted mean ε̃² (cached, not a recurrence)
    k = sparsemax(hd.l / W.T); q = sparsemax((hd.q + cfg.need(inp.u) @ W.Gn.T) / W.T)       # [B,2,K]
    rk, rq = (einsum('bohcj,bsj->bsohc', M_new, v) for v in (k, q))                         # [B,2,2,7,65]
    rz = einsum('bohcj,bsj->bsohc', Z_new, k) if cfg.second == 'size' else W.var_read(Z_new, k)  # S k, or V(k)(k⊙k)
    r = cat(*[W.Pi[i](v.permute(0, 1, 3, 2, 4).flatten(3)).flatten(2) for i, v in enumerate((rk, rz, rq))], hd.c, -1)
    ring = torch.where(onehot(sch.head, W.R)[:, :, None, None], hd.l.to(ring.dtype)[:, None], ring)  # out of place
    mu_lin, var_lin = W.L(rk), (0 if cfg.second == 'size' else (W.L * W.L)(rz))             # H1 path, per bin
    return (r, mu_lin, var_lin), (M_new, Z_new, ring, k, E, W.rates(hd, E, cfg, inp.u))     # [B,2,848]; next state
```

**The helpers** (each one where-list item, written out so the code is complete):

```python
def forget(M, Z, Tg, rt, gap, cfg, u, W):
    T = Tg[:, None, None, None, None]; dr = cfg.drain(u)[:, None, None, None, None] * gap[:, None, None, None, None] * W.other_rows
    if cfg.second == 'size':                                          # exact 2x2 step; drain: extra e^{-d T} on other rows
        g = exp(-T*rt.g); sg = g*exp(-T*rt.rho); chi = g*rt.z*T*phi1(T*rt.rho); f = exp(-dr*T)
        return W.W0 + f*(g*(M - W.W0 - Z) + (sg + chi)*Z), f*sg*Z
    r = cfg.r_min(u)[:, None, None, None, None] + softplus(W.rowexp(rt.row + W.w*E) + rt.slot[:, None, None, None] + W.b_rho) + dr
    rho = exp(-T*r); Lb = rho*Z + (1 - rho)*W.L0                       # Λ̄
    return W.W0 + rho*Z/Lb*(M - W.W0), Lb                              # M̄, Λ̄

def gain_S(hd, dT, inn, cfg, u, W):                                    # β per seat and row
    base = (1 - exp(-dT[:, None, None, :, None]*softplus(W.rowexp(hd.rho)))) * softmax(W.rowexp(hd.pi), 1)
    return W.sing.S(base, inn**2, cfg, u)                              # off: base; dilute: base·ℓ/max(|δ|,ℓ); keep: 1-(1-base)^n

def write_S(gm, inn, Mb, Y, Kd, form):                                 # gm = β·m [B,2,2,7,65]
    kh = Kd / Kd.amax(-1, keepdim=True).clamp_min(1e-12)               # K̂, 0 where nothing closed (CCED2 S1)
    if form == 'delta': return einsum('bsohc,bhsj->bohcj', gm*inn, kh)
    return einsum('bsohc,bhsj->bohcj', gm*Y, kh) - Mb*einsum('bsohc,bhsj->bohcj', gm, kh)   # Σ_r H ⊙ (Y1ᵀ − M̄)

def evidence(m, dT, hd, inn, Lb, Kd, E, cfg, u, W):                    # setting C
    b = einsum('bohcj,bhsj->bsohc', 1/Lb, Kd*Kd)                       # k̄ᵀ diag(Σ̄) k̄ per seat
    eb = einsum('bhsj,bohj->bsoh', Kd, E.view(-1, 2, 7, E.shape[-1]))  # delayed key's cached slot surprise per row group
    om = softplus(W.rowexp(hd.om + W.v*eb) + W.b_om).clamp_min(cfg.om_min(u))   # ω, floor on innovation_bound
    e2 = inn**2 / (b + om); phi = (dT / W.wbin).clamp(max=1)[:, None, None, :, None]
    return cfg.s(u) * m * phi * W.sing.C(e2, cfg, u) / om, e2          # π, ε̃²

def kalman2_mm(Mb, Lb, Kd, inn, Y, pi):                                # (1C),(2C): exact mean, exact marginal certainty
    Sb = 1/Lb; k0, k1 = Kd[:, None, :, None, 0], Kd[:, None, :, None, 1]       # [B,1,7,1,K]
    B00, B01, B11 = ((Sb*a*c).sum(-1) for a, c in ((k0, k0), (k0, k1), (k1, k1)))  # [B,2,7,65]
    p0, p1 = pi[:, 0], pi[:, 1]; A00, A11 = 1 + B00*p0, 1 + B11*p1
    det = A00*A11 - B01*B01*p0*p1                                      # ≥ 1
    G00, G01, G11 = p0*A11/det, -p0*p1*B01/det, p1*A00/det             # G = Π(I + BΠ)^-1, symmetric
    z0, z1 = G00*inn[:, 0] + G01*inn[:, 1], G01*inn[:, 0] + G11*inn[:, 1]
    M = Mb + Sb*(z0[..., None]*k0 + z1[..., None]*k1)
    q = G00[..., None]*k0*k0 + 2*G01[..., None]*k0*k1 + G11[..., None]*k1*k1
    return M, Lb / (1 - Sb*q).clamp_min(1e-6)                          # clamp is numerical, its share logged

def slot_C(Mb, Lb, Kd, inn, Y, pi):                                    # (1C/slot),(2C/slot): X3 B2 per association
    a = pi.permute(0, 2, 3, 4, 1)[..., None] * Kd[:, None, :, None]    # [B,2,7,65,2(seat),K] evidence per seat and slot
    L = Lb + a.sum(-2)
    return Mb + (a*(Y.permute(0, 2, 3, 4, 1)[..., None] - Mb[..., None, :])).sum(-2) / L, L

def var_read(L, k, W):                                                 # V(k)(k⊙k), lived part scaled by n_eff^ψ
    ne = ((k*k).sum(-1)**2 / (k**4).sum(-1).clamp_min(1e-12))[:, :, None, None, None, None]
    Lr = W.L0 + ne**W.rowexp(sigmoid(W.b_psi)) * (L - W.L0).clamp_min(0)[:, None]          # [B,2,2,7,65,K]
    return einsum('bsohcj,bsj->bsohc', 1/Lr, k*k)
```

Notes on the pass:
- `cert_write` is `kalman2_mm` (delta, default `cov_form = moment`), its mean-field variant (Λ̄ + Σ_r diag(π)(K ⊙ K)), `slot_C`, or under `closing = split` the joint n_o × n_o solve (Cholesky; same two outputs). Under `cert_line = off` it returns (M, Λ₀).
- `W.sing` holds the singular-evening factor of §where-list in both forms. In C: `where(off, 1, where(learned, (ν+1)/(ν+e2), where(dilute, ℓ*rsqrt(max(e2, ℓ²)), 1)))`, then `where(keep & (e2 >= κ²), n, ·)`, all per stream. The square root is never taken at 0 (CCED2 S1).
- `W.inn0` gives the bin-0 innovation of both people (inn[:, :, :, 0, :], 2 × 65 per seat; this is the bin axis, fixing ED2's index bug, CCED2 ED2-m1). It is raw in S; in C it is normalised by √(b + softplus(b_ω,p)), the **static** noise bias only, so x does not depend on the ω head it feeds.
- `W.summ` gives 14 row-group summaries at the last key: log mean |S k| (S) or log mean state variance (C).
- `W.rates` returns the next step's rate heads from both seats, summed; under `gap_rates = static` the rates applied on a gap step come from the biases alone. The rates applied at a gap step are those decided at the frame before it.
- `bc` broadcasts κ, u and the role bit to both seats.
- **kalman2_mm has a hand-written backward** (`torch.autograd.Function`) that saves M̄, Λ̄, K, π and δ and recomputes B, G and q (CCED2 G6). The alternative is `torch.compile` with the min-cut recompute partitioner. Without either, eager autograd keeps about 13 PK per stream-step (§3).

### 2.6 Initial state and initialisation

- **Initial state** (and at a reset): M = W₀; S = 0 or Λ = Λ₀; ring zeros (never read before written: the schedule lists no record from before the reset); k_{t−1} = 0; E = 0; rates from the biases.
- **Setting S** (ED1's): r_γ ≈ 1/1 h; r_λ − r_γ ≈ 1/max(2 s, e_{h+1}) per bin; r_ζ ≈ 1/10 min; gain rate ≈ 1/max(1 s, e_{h+1}) per row group. τ from a 1,000-step pre-run with τ = ∞ on 64 sessions, at the 70th percentile of |σS + U| per row and slot; τ_max = 1 SD.
- **Setting C:** slot forgetting rates log-spaced over lifetimes 1–60 s; Λ₀ = 1 in standardised units; ω ≈ 1; ν_g = 8 (sigmoid(b_ν) = 1/8); ψ_g ≈ 0.95 (b_ψ = 3); w_g = v_g = 0.
- **Shared:** T for ~8 slots in support (delta) or ~2 (slot); W₀ at the population's mean future per bin plus small noise per column; L at the identity on matched channels.

### 2.7 Unit tests (code tests, not experiments; nothing trains until all pass)

Each pins a nesting, an identity or a guard. Tolerances in fp64 unless stated.

| # | Test | Pins |
|---|---|---|
| T1 | `tau = inf`, `r_zeta = 0`: W ≡ 0 and M − W₀ follows a reference gated delta rule with gain β/‖k‖∞ (10⁻¹²) | GDN-λ |
| T2 | `tau = 0`: S ≡ 0 and M − W₀ = γ(M − W₀) + U (10⁻¹²) | GDN-γ |
| T3 | `tau = inf`, r_ζ > 0: (S, W) after Δt equals the matrix exponential of the 2 × 2 generator, including ρ → 0 (10⁻¹²) | two-rate, φ₁ |
| T4 | `cert_line = off`: the step equals the two-seat normalised LMS preconditioned by Λ₀⁻¹, against a dense solve (10⁻¹²) | GDN-κ |
| T5 | `kalman2_mm` against a brute-force Gaussian posterior with a dense covariance: mean, and diagonal precision of the inverse posterior covariance (10⁻¹⁰), with π = 0 and empty seats included | (1C), (2C) |
| T6 | `cov_form = meanfield`, `sev = off`, `evidence_clock = per_frame` reproduce ED1's setting C line for line | EC6 |
| T7 | `reach = 1`, `rows = self` gives P = 65 and the EB1 reference step | EB1 |
| T8 | one-hot keys: `write_form = slot` equals `delta` in S and in C, mean and certainty (10⁻¹⁰) | slot ↔ delta |
| T9 | `second = size`, `tau = 0`, `write_form = slot`, `maps = two`: ED4's line (3) given the same h and Γ; random sequences stay in [min(W₀, Y), max(W₀, Y)] | ED4's map, hull bound |
| T10 | `second = cert`, `write_form = slot` equals X3 B2's step per association; the sum of certainty increments equals π | B2; evidence conserved |
| T11 | S delta: eigenvalues of the error Jacobian in [0, 1] over random pooled keys; C: in (0, 1] | no reflection |
| T12 | a gap of Δt equals n substeps of Δt/n at held rates, S and C (10⁻¹²) | a gap is one step |
| T13 | **first step after a reset, and the first step after a gap: forward finite and every gradient finite**, with zero closings, zero presence, zero innovation, every singular-evening level, and fp32 | CCED2 S1 |
| T14 | checkpointed and plain chunk forwards give bit-identical states and gradients | pure step (CCED2 S2) |
| T15 | schedule: under per-stream decimation k ∈ {1, 2, 3} exactly one closing per bin and step; under jitter ≤ 2; under a decimation change ≤ C_max with backlog ≤ 2; the pooled innovation equals the lived-time mean of the individual ones at equal presence | §1.5 |
| T16 | the capacity check: no listed record older than R steps; a forced violation raises | ring |
| T17 | `lived` leak test, including the 640-frame back-buffer and the interaction-end cut | H3 |
| T18 | recurring spread key (s = 2, 4, 8): `read_corr = lived` approaches the exact along-key variance (ψ = 1) and equals the prior at Λ = Λ₀ | (3) |
| T19 | ς < 2 for every learned ν; `off` gives ς ≡ 1 whatever b_ν; a keep level beyond κ gives ς = n whatever b_ν | override, floor on ν |
| T20 | φ: total evidence per lived second per bin is the same at decimations 1, 2, 3 for bins 1–6, and one per window in bin 0 | evidence clock |
| T21 | seat swap (persons and seats exchanged, role bit flipped) gives the same map update | tied seats |
| T22 | ring gradient attached within a chunk, zero across a chunk boundary | §1.4 |

---

## 3. Shapes, parameters, state, cost

### Context input x^r_t (482, in seat order)

- e^r_t, e^{r̄}_t: the harness's shared per-person embeddings (2 × 128);
- the bin-0 innovation of both people (2 × 65): raw (S) or normalised by the static noise (C);
- the prior read P_m(LN(M̄_t k^r_{t−1})) (910 → 64);
- 14 row-group summaries of the second state at the last key;
- the continuous κ (6), with log(δt + 0.01 s);
- the operator rows u (11) and the role bit (1).

**Never input:** offline `speech`, `word_onsets`, released VAD, `who`, `floor`, `silence_kind`, `bc_a`, `bc_b` (loss targets or evaluation covariates only).

### Parameters (P = 910, K = 128, C = 512; count.py)

| Parameter | Shape | S | C |
|---|---|---|---|
| W₀ | 910 × 128 | 116,480 | 116,480 |
| S: b_γ, b_λ, b_ζ per row; b_τ, b̄_τ | 3 × 910; 910 + 128 | 3,768 | — |
| C: log Λ₀ (row ⊕ slot); b_ρ, b_ω per row; b_ν, w, v, b_ψ per row group | 1,038; 1,820; 4 × 14 | — | 2,914 |
| LN on x; MLP 482 → 576 → 512 | | 573,152 | 573,152 |
| heads: ℓ 128, q̃ 128; S: a_ρ, a_π, a_γ, a_λ, a_ζ (5 × 14); C: a^{slot} 128, a^{row} 14, a_ω 14 | | 167,238 | 211,356 |
| P_m with its LayerNorm | | 60,124 | 60,124 |
| Π (three reads, 130 → 16) | | 6,288 | 6,288 |
| L (65 → 69) | | 4,554 | 4,554 |
| T | | 1 | 1 |
| G_need | n_d × 128 | 0 (zero, frozen on Seamless) | 0 |
| **Core total** | | **≈ 0.93 M** | **≈ 0.98 M** |

Both are within EB6's 1.0 M ± 10 %. The slot forms have the same parameters as their delta forms.

### Cost per step (both seats), PK = 116,480 multiply-adds

| | Forget | Delayed forecasts | Write and second state | Reads (Mk, Zk or V, Mq; prior read) | Map total |
|---|---|---|---|---|---|
| S, delta | 5 | 2 | 2 + 3 | 6 + 2 | ≈ 20 PK ≈ 2.3 M |
| S, slot | 5 | 2 (for x and ς) | 5 + 3 | 6 + 2 | ≈ 23 PK ≈ 2.7 M |
| C, delta (moment-matched, n_o = 2) | 8 | 2 + 3 (B) | 3 (mean) + 3 (q) + 2 + 2 (ω, E) | 2 + 6 (V with n_eff) + 2 + 2 | ≈ 35 PK ≈ 4.1 M |
| C, slot | 8 | 2 + 2 (b) | 6 + 2 (ω, E) | 12 | ≈ 32 PK ≈ 3.7 M |

Plus the encoder (2 × 0.57 M), heads (2 × 0.17–0.21 M), P_m (2 × 0.06 M), and about 60 sparsemaxes over 128. **≈ 3.6–5.6 M multiply-adds per step**, under 0.1 GFLOP/s at 10 Hz on the Mac.

### Memory and time for training (estimates from shapes, not measured)

- **These are memory-bandwidth-bound, not launch-bound (CCED2 G5).** One [B, P, K] fp32 tensor at B = 64 is 30 MB. With recomputation and backward, a step moves about 1.4 GB (S) and 2.6–3 GB (C).
- **Saved per stream-step inside a recomputed segment:**
  - S: M̄, U, pre-clip S, the clip mask, M, S ≈ 6 PK ≈ 2.8 MB (+0.1 MB);
  - C with the hand-written backward: M̄, Λ̄, M, Λ and the transient V read ≈ 7 PK ≈ 3.3 MB; **in eager autograd ≈ 13 PK ≈ 6.1 MB** (three-operand contractions keep a PK intermediate per observation, CCED2 G6).
- **Per chunk boundary:** M, Z (0.93 MB) and the ring (0.33 MB).
- **Peaks** (B = 64, L = 600, checkpoint every 25 steps; 24 boundaries; ≈ 2 GB for the encoder, the harness head with 4 horizons and transients; 0.28 GB of schedule and targets):

  | | L = 600 | L = 1,200 |
  |---|---|---|
  | S (both forms) | ≈ 9 GB | ≈ 11 GB |
  | C, hand-written backward | ≈ 10 GB | ≈ 12 GB |
  | C, eager | ≈ 14 GB | ≈ 16 GB |

  All fit one 24-GB GPU. B = 64 is the default; B = 128 only if the measured peak at B = 64 is under 12 GB.
- **Time per epoch** (1.0·10⁸ processed steps after dropout, 1.56·10⁶ sequential steps at B = 64; CCED2 G5's per-step 4–7 ms for S and 6–11 ms for C):

  | Arm | h per epoch |
  |---|---|
  | S (delta or slot) | 1.7–3.0 |
  | C, delta (moment-matched, pooled) | 2.8–4.7 |
  | C, slot | 2.0–3.5 |
  | GDN-λ, GDN-γ, ED4's map (slot) | 1.4–2.4 |
  | GDN-κ | 2.5–4.2 |
  | EB1 arm (P = 65, B = 256) | 0.5–0.8 |
  | C `closing = split` (n_o ≤ 8) | about 2× C (gate only) |

- **A gate run** is three passes over 2 % of sessions (CCED2 G9's one rule for every entrant, capped at 2 h): about 6 % of an epoch, 0.10–0.18 h (S) and 0.17–0.28 h (C).

---

## 4. Training data and objective (harness v2 and v3; v4 assumptions stated)

### 4.1 Data

- Seamless Interaction, `official_split = train`, both people of every interaction, at 100 ms, through EB6's session cache and stream iterator. Selection on `eval_disjoint` dev; test on `eval_disjoint` test and the person-disjoint `v3_split` test.
- "Similar" corpora count only if extracted by the same pipeline (training/data/), so every live channel is identical. None is named here.

### 4.2 Streams (identical for every arm and every baseline it is paired with, H5)

- A stream is one session, its interactions in a fresh random order each epoch. One person is "her" per stream per epoch; both seats run in one pass.
- **Gap step between interactions (harness v3):** presence 0, inputs 0, m = 0, the gap flag 1. δt_gap = 0 with p = 0.1, else log-uniform on [10 s, 1 day]. log δt enters as log(δt + 0.01 s) (CCED2 G8). Carry gain is reported per gap decade.
- **Frame-rate decimation is drawn per stream per epoch** (k ∈ {1, 2, 3} with p = (0.6, 0.25, 0.15)), not per chunk (CCED2 G2 (a); the EE brief). With a 2 % jitter drop and `drop_mode = aggregate`. Under this draw, at most two moments close a bin in one step, and the pooled rule (G2 (b)) remains as the code's safety; the backlog path is tested (T15) but almost never taken.
- Each stream's first chunk starts at a random offset, so gaps fall at random positions within chunks.
- **The schedule and targets for each chunk are computed by the iterator** (§1.6), with the ring metadata carried per stream.

### 4.3 Operator rows sampled per stream and given to c (§8)

- **The singular evening.** The harness owns one draw of ℓ ∈ {∞, 8, 4, 2} with p = (0.4, 0.2, 0.2, 0.2) and one data seed for every entrant; the data clip is ±2ℓ on inputs, write targets and loss targets (none at ℓ = ∞), and QC-flagged frames enter as presence 0 at every level (CCED2 G1). EE1 maps it:
  - **ℓ ∈ {8, 4, 2} → `innovation_bound` = dilute(ℓ):** ς = Huber at ℓ (S: on δ; C: on ε̃), ω_min = ℓ⁻², ν not used (the operator's value replaces the learned weight).
  - **ℓ = ∞ → a sub-draw of EE1's own:** `innovation_bound` ∈ {off, learned} with p = ½ each, and `keep_singular` ∈ {unset (p = ½); (κ = 4, n = 10); (κ = 4, n = 100); (κ = 6, n = 100)} (p = ⅙ each). ω_min = 10⁻⁶ (numerical).
  - Keep is never drawn with a dilute level: one moment is either kept or diluted, never both (no bound acts on top of another). The data each entrant sees is the same, because the sub-draw changes only EE1's own factors.
  - 1/ℓ, the learned bit, 1/κ and log n are inputs to c. The clipped share per channel and the share of evidence at the floor are logged. **u is logged on QC-clean residuals above 4 SD separately from all residuals** (CCED3 G1), so the operator sees what the learned weight discounts.
- `self_write` s^∘ ∈ {0, ½, 1}; `k4_write` s^• ∈ {0, ½, 1} per group (face, head, voice, words); all ones with p = 0.5.
- `k4_words_input` ∈ {on, off}, off with p = 0.25 (a broader setting, §8).
- Setting C: r_min ∈ {0, 1/1 h, 1/10 min} (`certainty_bounds`).

### 4.4 Objective

$$
\mathcal L=\mathcal L_{\rm pred}(\circ)\;+\;\lambda_\bullet\,\mathcal L_{\rm pred}(\bullet)\;+\;\beta\sum_{t}\sum_{d=1}^{64}\max\!\big(\lambda_{\rm fb},\mathrm{KL}_d\big)\;-\;\alpha\sum_t\log\frac{e^{s(\mu_t,\psi^+_t)}}{\sum_{\psi\in\{\psi^+_t\}\cup\mathcal N_t}e^{s(\mu_t,\psi)}}
$$

- **L_pred** is EB6's formula 1: the masked likelihood of both people's 69 channels (Gaussian on face, head and voice; Bernoulli on offline speech and onsets) and the words group, at horizons τ log-uniform on [0.1, 30] s. The Gaussian mean is μ_lin + μ_D, and the variance σ²_lin + σ²_D, from line (3). **In setting C the state's own spread is scored by the common likelihood itself:** calibrating the forecast calibrates the write gain and ψ, with no extra term.
- **λ_• = 0 and α_s = 0 by default** (CCED2 ED1-minor 1 and ED2-minor 2). The main runs are therefore harness v3's extras-off runs. λ_• = 1 (his seat's read) and α_s = 1 are arms; in the α_s arm GDN-κ carries the term too.
- β is chosen on the GRU only. There is no own KL; the VIB sample sits on the read path only. c, the keys, the gates, the ring and the schedule are deterministic. The contrast is EB6's, on the real run only.
- **The write is not a loss.** The map is regressed online by lines (1)–(2). The loss trains everything that shapes that regression (W₀, Λ₀, the encoder, keys and T, rates, gains, τ, ω, ν, w, v, ψ, L, Π) by backpropagation through time.
- **Headline metrics are reported at ℓ = ∞**, with both sub-settings (off and learned) beside each other; the dilute levels are robustness, because their loss targets are clipped (CCED2 ED1-minor 3).

### 4.5 Why this objective makes her state carry what brief.md's Principles ask

- **Expectation as the state.** Through the H1 path the forecast at a bin window is exactly L(M_t k)_h. The loss is lowest when slots group moments whose futures agree for both people up to a minute.
- **Persistence across turns and conversations (Goal).** W₀ and Λ₀ are shared by everyone. Only M − W₀ and S, or Λ − Λ₀, carry this pair. Bins at 2–60 s on later interactions are lower if what was written earlier survives the gap. That is the gradient that trains the rates, τ, ω and ν.
- **Certainty in confirmations, read in her forecast (C).** The read's spread is Λ-based and scored by the likelihood. With φ, a window counts once per new second it adds; with ς, a contradicting moment adds little certainty. Calibration therefore stays in the state, not in the decoder's residual, for contexts whose futures scatter (ED2 §3.3's g(ν, κ) ∝ κ^{−1/2}, re-derived by CCED1).
- **Others through her own body (Principle 3).** His seat reads the same map in the same body coordinates, and his lived futures write rows she forecasts and acts from. Mirroring can emerge and is not prevented (D171). How much the seats share slots is learned (the role bit lets keys separate) and measured (seat overlap, §11).
- **Contingency.** The bin-0 innovation of both people enters c, so a forecast can depend on what she did that the map did not expect. The contrast pays only for the part of the read that depends on his real future.
- **What living rewrites is named.** Her forecast decomposes exactly into population, lived and momentary parts: (W₀ + W + S)k in S; in C a population mean and certainty against a lived mean and certainty.
- **Homeostasis (Principle 6).** Every term is a proper score of a forecast or a discrimination of his real future. Nothing about him is maximised.
- **One objective (Principle 10).** One likelihood of both people's futures, one bottleneck, one contrast on the real run. No term names a situation; there is no label and no reward.

### 4.6 How slow rates get gradient under 60-s truncation

- **Within a chunk without a gap,** an hour-scale rate enters every step through e^{−Δt r}; its gradient is the first-order answer to "would a little less decay over this minute have helped?", applied to content carried in from earlier chunks (detached, but present). It is small: at r = 1/h a 60-s chunk decays content by about 1.7 %.
- **Across a gap inside a chunk,** the derivative carries the factor Δt_gap (10 s to a day), and the rest of the chunk measures what survived. **Slow rates are trained mainly by the sampled gaps inside chunks;** about one chunk in three to six contains one (an estimate from interaction lengths, not a count). At long gaps e^{−Δt r} → 0 and the derivative vanishes; beyond that the operator's `absence_clock`, `gamma_rate_bounds` and `certainty_bounds` act.
- **Far-bin key gradient** (CCED2 ED1-minor 4). At decimation 1 a 60-s bin closes 600 steps after its moment, so only a chunk's first moments get attached key gradient from bin 6; at k = 2 and 3, a third to two thirds. It is logged per decimation; the paired L = 1,200 run and the trace arm are the checks.
- **What gets no gradient:** how long content should last within one uninterrupted interaction beyond about 60 s. Learned rates are reported against their initialisation.

### 4.7 Her own side live (one named live source per channel)

| Her channel | Live source |
|---|---|
| `face_bs` (52), face presence | the renderer's ARKit blendshape weights, resampled by timestamp to the 100-ms grid as frame means |
| `head_deg` (3); `head_xyz` in E_in | the renderer's head pose, resampled the same way |
| `voice` (9, with `vad_live`) | engine/boundary/voice.frames on her Kokoro TTS audio at the output buffer |
| Mimi codes (E_in) | rustymimi on her TTS audio |
| live speech row and live text | the live recogniser and segmenter on her TTS audio, the same path as his (CCED2 G7); `own_privileged` stays off |

The parity check (data-prep open question 3) runs on both people's streams before any live claim, including **her synthesized voice leaking into his microphone** (his `vad_live`, voice columns and Mimi codes while only she speaks, after AEC). No fix is chosen here.

### 4.8 What it cannot give

- Her her-seat head on Seamless is a habit prior π₀ (X3 C2). What living rewrites is M − W₀ and the second state.
- Seamless has no body variables: valence, satiation and need are not trained. Need enters only q (X3 D6); valence is defined only once a body port exists (X3 C4).
- Days and weeks are not in the data. Rates are identified only up to session length plus sampled gaps.

---

## 5. Training recipe, gate, run plan and GPU-hour budget

### 5.1 Recipe

- **Batch:** B = 64 session streams, both seats in one pass. **Truncation:** L = 600 processed steps, the state carried and detached across chunks; a paired L = 1,200 run of S with its EB1 arm. **Checkpointing** every 25 steps (pure step; T14).
- **Precision:** bf16 matrix products; M, Z, rates, the 2 × 2 terms, reciprocals and sparsemax logits in fp32; ring logits bf16; times relative to the chunk start in fp32 inside the step (float64 only in the iterator's metadata; ED1's objection 4).
- **Kernels:** `torch.compile` of `map_step` with CUDA graphs per chunk; the hand-written backward of `kalman2_mm`. A fused Triton kernel for the [B, 2, 7, 65, K] update is optional. Every arm runs the exact sequential step; no chunk-parallel form is used in the comparison.
- **Optimiser:** AdamW, lr from the gate ({10⁻³, 3·10⁻⁴}, swept for S and C only and reused for their arms), cosine decay with 1,000 warm-up steps, weight decay 0.01 on MLP, heads, P_m, Π, L (not on W₀, Λ₀ or static biases), gradient clipping at 1.0.
- **Curriculum:** single interactions for the first 15 % of steps, then chained sessions with sampled gaps.

### 5.2 The learnability gate (EB6 §6.4)

- **Stable and competitive,** as EB6: no NaN; state norm within 10× over the longest chained stream; dev L_pred at 0.5–3 s within the GRU's seed spread.
- **Alive, setting S:** saturated share of S strictly between 0 and 1; more than 8 slots in use; non-zero far-bin gradient to the encoder; key support not correlated with the saturated share above |r| = 0.5.
- **Alive, setting C:**
  - the median gain on touched entries (1 − Λ̄/Λ) stays above 1/100 at the end of the longest chained stream, **per bin** (now meaningful in far bins, because φ stops the overcount);
  - the state read's 68 % interval covers 55–80 % per bin, **and per key-support quartile** (CCED1 ED2-S2's pre-registered test);
  - fewer than 10 % of entries have Λ > 100 Λ₀; mean ς at `learned` strictly between its bounds; more than 8 slots in use.
- **Alive, slot forms:** median key support ≤ 3; ‖M − W₀‖_max within the hull of W₀ and the clipped targets (a code check).
- **Closing rule:** the backlog never exceeds 2 records; the capacity check never fires.
- **`cov_form` gating** (CCED1 ED2-S2 repair 3): if the median key support at the gate is ≤ 2, the moment-matched and mean-field lines nearly coincide, and the meanfield arm gets no full run.
- An arm that fails stops there, with the failed condition named.

### 5.3 Run plan and GPU-hour budget (one 24-GB GPU; per-epoch times of §3)

| Phase | What | GPU-hours |
|---|---|---|
| 0 | the τ pre-run; unit tests T1–T22 (code, not experiments); the schedule's capacity check on a full epoch's draw | 0.2–0.3 |
| 1 Gate | ≈ 36 runs: S and C at 2 lrs each; GDN-λ, GDN-γ, GDN-κ; EB1; two-rate; trace; λ_• = 1; `beta_norm = plain`; softmax keys in S and in C (the dense-key arm); top-k; context τ; `gap_rates = static`; `closing = split` in S and in C; `evidence_clock` per_frame and learned; `cov_form = meanfield`; ν = ∞ (`innovation_bound` held at off); `t_weight = vb1`; `robust = certainty`; `read_corr` none and div; `surprise_feed = off`; `forget_form = kdn_drift`; `cert_scope = slot`; α_s = 1; `maps = two`; `row_channels = 68`; `write_form = slot` in S, in C and in GDN-γ (ED4's map) | 4.3–8 |
| 2 Full, 1 seed, 1 epoch | S 1.7–3.0; C 2.8–4.7; the better of GDN-λ/γ 1.4–2.4; GDN-κ 2.5–4.2; EB1 0.5–0.8; **ν = ∞ (ED2's decisive baseline 2)** 2.8–4.7 | 11.7–19.8 |
| 3 Seeds (2 more) | S, C and the better of GDN-λ/γ | 11.8–20.2 |
| 4 Extras | the extras-off runs are the main runs (λ_• = 0, α_s = 0); one full run of S with λ_• = 1 | 1.7–3.0 |
| 5 Paired long run (H5) | S and its EB1 arm at L = 1,200 (the GRU's pair is the harness's) | 2.2–3.8 |
| 6 Evaluation (the family's share) | bin-window L_pred, carry gain per gap decade, calibration per bin and per key support, seat overlap, lesions | 1.0–1.5 |
| **Total** | | **≈ 33–57, central ≈ 45** |

- **Pre-registered triggers, from the shared plan's reserve, not counted above:**
  - 2 more seeds of GDN-κ (+5.0–8.4 h), if C's one-seed margin over GDN-κ lies within three times C's seed SD;
  - a full run of the best slot setting (+1.4–3.5 h), if it is alive at the gate and within the GRU's seed spread of its delta form or better;
  - a full run of `maps = two` (+1.7–3.0 h), if the gate's seat overlap in S exceeds 0.2;
  - full runs of the two-rate and trace arms (+3.4–6 h), if S's saturated share is alive at the gate;
  - C at L = 1,200 (+2.8–4.7 h), if C's learned slow rates move more than 2× from their initialisation at the gate;
  - `evidence_clock = learned` replaces φ in every full run of C, if it beats φ at the gate by more than the GRU's seed spread (CCED3 ED2-m2).
- **Against ED1's 27–34 h:** ED1's figure assumed launch-bound steps. With CCED2's bandwidth-bound times its own plan is 35–45 h. EE1 adds ED2's decisive full run (ν = ∞) and about ten gate arms, and folds the extras-off phase into the main runs. That is about half of the first-wave envelope of 70–105 h (CCED2 §5).
- **Not in the budget:** a model trained with his words removed from the loss (`w_other_words = 0`), about 2–5 h per setting, if the operator asks for it (§8).

### 5.4 Baselines and decision rule (pre-registered)

1. **Nesting arms, decisive:** S against the better of GDN-λ/γ (*the yield*); C against GDN-κ (*certainty*); C against ν = ∞ (*confirmation, not touch*); S against EB1 (*the delayed multi-bin write*); the two-rate arm (*size against timescale*, by trigger).
2. **Design arms:** §2.2's flags at gate scale.
3. **EB6's general baselines:** GRU, Mamba-2, standard Gated DeltaNet, Transformer-XL control, whole-session Transformer; floors (partner removed, shifted, interactions reset).
4. **Across families:** EE2 (store and certainty map; its store-only arm is EE1's setting C plus the store), EE3 (the two-seat SSM over this layout's map), the vector-state entrant, under the same harness.

**The rules:**
- Each setting counts only if it beats its own nesting arm on L_pred at 2–30 s on interactions k ≥ 2, by more than both twice the seed SD and the bootstrap half-width, **at ℓ = ∞ under both `off` and `learned`**. Otherwise it is scored as that arm.
- C may also count by better calibration of the state read per bin and per key-support quartile at equal L_pred.
- The predictive Student-t weight is kept only if C beats ν = ∞ on the same comparison, or on coverage in the top quartile of contexts by ε̃ variance.
- Moment matching is kept only if it beats `cov_form = meanfield` on coverage at equal NLL, among keys with support > 2.
- `write_form = slot` replaces delta in a setting only if it beats delta there under the same rule; a slot form that ties is kept as the bounded alternative and reported.
- **Size against certainty, at equal state:** the difference is reported with its interval, and a winner is named only under the same margin. Nothing is averaged.
- Results are reported with and without the H1 path, and at the seven bin windows.

### 5.5 Mechanism-alive logs (every 1,000 steps)

- **S:** saturated share of S per bin; plastic write and consolidation separately; key support against the saturated share; r_λ − r_γ per bin.
- **C:** median gain on touched entries per bin; distribution of log(Λ/Λ₀); coverage and PIT of the state read per bin and per key-support quartile; ρ against ε̃ per slot; ω per row group against its initialisation and against ē; ψ per row group; mean ς per row group against ε̃; u on QC-clean extremes; the share of evidence at ω_min; the clamped share of (2C); information gain per frame ½ Σ log(Λ_t/Λ̄_t).
- **Slot forms:** ‖M − W₀‖_max against the hull; key support.
- **All:** slot-usage entropy and dead slots; far-bin encoder gradient per decimation; ‖M − W₀‖ against stream length; closing counts per step and the backlog; clipped share per channel at each ℓ.

---

## 6. Comparison with existing operations

| Operation | What it shares | What this code base adds or does differently |
|---|---|---|
| **Softmax attention** | a content-selected read; values can be futures | A fixed-size state. M k is linear attention over all past delayed writes with the kernel ⟨k_s, k_t⟩ of sparse simplex keys, each entry surviving by its size (S) or its certainty (C). Attention keeps every item and decides nothing about what lasts. This map cannot recall one moment exactly (Zoology bound, Arora et al. 2023) |
| **Linear attention, DeltaNet, Gated DeltaNet** (Schlag et al. 2021; Yang et al. 2024, 2025) | delta-rule write against the decayed state | delayed per-row keys; a transition that depends on the state entry by entry (S: a play operator; C: a gain and lifetime set by the entry's precision); Gated DeltaNet is inside both settings (GDN-λ, GDN-γ; GDN-κ is its diagonally preconditioned form) |
| **Gated Slot Attention / ABC** (Zhang, Yang et al. 2024, eq. 6, as read by CCED1) and **NTM's erase-and-add** (Graves et al. 2014, through the project's reading) | the slot form: a coupled-gate per-slot update whose gate is the key share | here the gate is the delayed key of the moment whose future is written, the value is lived data, and the slot relaxes toward a population prior. In C the slot form also counts evidence (X3 B2), which GSA and NTM do not |
| **Fast weights** (Ba et al. 2016) | a decaying associative matrix | hetero-associative (context → lived future), error-correcting, written late, split by size or weighted by certainty |
| **TTT, Titans, Longhorn, Mesa / MesaNet** | a fast map as online regression inside the forward pass | S: a Moreau split of the regression step with exact two-rate consolidation. C: a robust second-order step with diagonal curvature as state; its mean-field arm is a diagonal Mesa layer per association. Their targets are same-time values |
| **Kalman Delta Networks** (Bui, Huang and Ying 2026) and **Kalman Linear Attention** (Shaj et al. 2026), as CCEC1 and CCED1 read them | delta memory as a linear-Gaussian model; precision-dependent gain and forgetting | precision per association (KDN's is per key channel, shared over values); forgetting toward a population prior; moment-matched marginal certainty; data-dependent (Student-t) evidence, so certainty counts confirmations; the state spread scored inside the common likelihood with a participation-ratio correction; two seats solved jointly; delayed lived-future rows |
| **Student-t and VB-robust Kalman filters** (Agamennoni et al. 2012; Roth et al. 2013; Piché, Särkkä and Hartikainen 2012, as read by CCED1) | a scale-mixture weight on the innovation | the weight lands in the certainty of a fast-weight association, so lifetime counts confirmations; its predictive (score) form by default, the VB form as an arm; the operator can replace it |
| **EWC, online EWC, SI** | per-parameter importance | (2C) at Λ₀ = 0 with one-hot keys is online EWC's running Fisher; with ς it is the observed Fisher of a Student-t observation, SI's "importance as contribution" inside the forward pass |
| **Successor representations** (Dayan 1993; Barreto et al. 2017) | the present → expected future features at several horizons | a fast weight written by Monte-Carlo targets in the forward pass, of two people, read in two seats; the trace arm is the multi-scale SR form |
| **Two-rate models** (Smith, Ghazizadeh and Shadmehr 2006; Benna and Fusi 2016) | fast and slow processes with transfer | S's τ = ∞ arm is exactly a two-rate model per association, solved exactly over Δt |
| **S4, Mamba** | ZOH elapsed-time steps; selective gates | their state is a vector (or an additively written matrix) with linear decay; here contexts bind to futures, writes correct errors, and decay is chosen per entry by that entry's history |
| **LSTM, GRU** | gates that read the state | O(C) numbers and no binding; here P × K bindings, each written in one shot |
| **NTM, DNC, memory networks** | content addressing over slots | no heads, usage vectors or links; a column's value is what came after, to a minute. DNC's usage is per slot and decides allocation; Λ is per association and decides gain, lifetime and spread |

**Four answers to "what decides what lasts", and two to "how a write lands", on one code:**

| | How much a surprise writes | How long it lasts |
|---|---|---|
| Time (GDN arms) | a gain from the present context | a decay from the present context |
| Size (S) | the gain, normalised by the key's largest entry | the elastic part fades; the excess of accumulated elastic content over τ is plastic; a learned share consolidates |
| Certainty (C) | the Kalman gain per association, against the moment's learned, confirmation-weighted, per-second evidence | the deviation holds for about (1/a) ln(1 + Λ/Λ₀); confirmations lengthen it, contradictions do not |
| Replacement (slot form of GDN-γ, ED4's map) | the gain times the slot's key share, toward the lived value | a recency-weighted mean per slot, relaxing to W₀ |

- **Delta** can superpose slots (least-squares capacity) but has no hull bound. **Slot** stays inside what was lived but is a smoother of slot means unless keys are sharp.
- **What none can do:** recall one moment exactly; keep two branches apart within a slot. S alone gives no spread from the state. C alone cannot represent the size split, and cannot lower certainty by contradiction directly (the learned ρ that reads E is the route). **Joining S and C** (M, S, Λ, read) is four assignments, so they stay two settings.
- **New against known.** New: one code base in which time, size, certainty and replacement are settings at equal state over delayed per-row keys of lived two-person futures; the pooled closing rule, exact in elapsed time under any tick, computed outside the differentiable step; certainty that is per association, moment-matched, confirmation-weighted and counted per independent second; the participation-ratio correction applied to the lived part of certainty only. Known: the delta rule, sparsemax, Kalman filtering, stabilised forgetting, Student-t filtering, the harness.

---

## 7. Properties

### 7.1 Boundedness

- **S, delta:** |S| ≤ τ ≤ τ_max; each row of M moves by a partial projection with step ≤ 1; M stays within a finite ball set by the largest target, τ_max and the slowest r_γ.
- **S, slot:** every entry within [min(W₀, Y), max(W₀, Y)] widened by τ_max; at τ = 0 exactly the hull.
- **C, delta:** Λ ≥ min(Λ₀, Λ_init) > 0, so every reciprocal is safe; the state spread is at most the population's. The ceiling of § Identities holds with r_min > 0. For one-hot keys M_pj is a convex combination of W₀ and past targets.
- **C, slot:** every entry in the hull of W₀ and the targets; Λ as above.
- At ℓ = ∞ with r_min = 0, certainty can grow without bound over months and freeze the map. Whether to allow that is the operator's (`certainty_bounds`).

### 7.2 Over an absence (`own.time`)

- **S:** nothing crosses the threshold. W ← γW + χS; the shares consolidated, kept elastic and lost are set by the learned rates and the Δt that `absence_clock` passes.
- **C:** certainty relaxes toward Λ₀, and each mean holds in proportion to its certainty. After a gap the same association is still predicted and quickly rewritable.
- The rates over the gap are held. A gap is one step, and substeps change nothing (T12).

### 7.3 The singular evening: a keep side and a dilute side, both the operator's

- **Dilute:** the Huber factor at ℓ (with the data clip on the same draw), or the learned predictive Student-t weight, which on Seamless mostly learns the statistics of tracking glitches (CCED3 G1; X3 B11's own wording). Its effect on QC-clean extremes is logged.
- **Off:** no bound of any kind on one moment's evidence; the learned weight is replaced, not multiplied.
- **Keep:** at (κ, n), a moment beyond κ counts as n ordinary ones. In C its association's certainty rises by nπ, so later moments in the same context move it little and its deviation holds for about (1/a) ln(1 + nπ/Λ₀). In S its gain becomes 1 − (1 − β)^n, so its write crosses τ and becomes plastic at once. How permanent "kept" is, is the operator's `certainty_bounds` (C) and `gamma_rate_bounds` (S).
- **Without any setting,** S keeps large surprises by construction (the excess over τ is plastic), and C keeps nothing singular for long, because one moment adds one moment's certainty. Both are said, and both are measured by two label-free reads per slot: write count and write mass (and in C the certainty gained).
- **What the map cannot do:** keep one moment exactly, apart from what later moments in the same slot write. That needs an exact store (EE2's `keep_singular` over its ring).

---

## 8. Configurations the operator chooses, and arms the comparison chooses

**Operator rows** (nothing decided; "trained" means sampled in training and given to c, so one set of weights serves every value):

| Configuration | What it sets | Training |
|---|---|---|
| `self_write` s^∘ ∈ [0, 1] | the write factor on rows holding her features, in both seats | {0, ½, 1} |
| `k4_write` s^• ∈ [0, 1]⁴ (K4) | per group **face, head, voice, words**: whether his features write the map (S) or add content and certainty (C). At 0 they still condition c (K4b) | {0, ½, 1} per group |
| **K4's word clause** | **the two readings on record** (report.md, round CH: "two readings (learning only, or learning and the value of acts)"; round CI; constraints.md K4, K4b, and the 2026-12-01 annotation that replaced them): **(i) learning only:** `k4_write[words] = 0`, so his live speech row never writes the map, while his live text still enters E_in as conditioning; **(ii) learning and the value of acts:** as (i), and nothing more is needed, because this operation values no act (ED4's wording, adopted as CCED3 G2 asked). **Broader settings, outside the two readings, labelled as such:** `k4_words_input = off` (his live words and text masked from his E_in, so they no longer condition anything; this would also stop her learning how he speaks, the third reading CCI1 and CCI3 warned against) and `w_other_words = 0` (his words removed as a loss target) | (i) through the sampled factors; `k4_words_input` {on, off}; `w_other_words` 1 in the budgeted runs, reported with and without his words group |
| `need_acts_stored` (ϑ_N) | the live write target of her rows: need-free act, realised act, or a mix (`lived`'s source argument) | n/a on Seamless (no body) |
| `need_query` (G_need) | need enters q only, never k, a write or evidence | zero, frozen |
| `innovation_bound` (the singular evening, dilute side) | **one row, override semantics:** off (no bound); learned (C: the predictive Student-t weight; ν > 1); dilute at ℓ ∈ {8, 4, 2} (Huber cap ℓ; data clip ±2ℓ on inputs, write targets and loss targets; ω_min = ℓ⁻²). The operator's value replaces the learned one; no bound ever acts on top of another. **No default is named here;** every level is a trained setting | the harness's ℓ draw; at ℓ = ∞ off or learned with p = ½ |
| `keep_singular` (the singular evening, keep side) | unset, or (κ, n): a moment whose surprise exceeds κ counts as n ordinary ones (§7.3) | {unset; (4, 10); (4, 100); (6, 100)}, drawn only with off or learned, never with a dilute level |
| `certainty_bounds` (C) | the minimum forgetting rate r_min: how permanent anything can become | {0, 1/h, 1/10 min} |
| `gamma_rate_bounds` (S) | floor and ceiling of r_γ, **live only** | none in training |
| `absence_clock` (`own.time`) | which Δt the decays see on gap steps: raw, warped, or stopped (0) | gaps of 0 and log-uniform [10 s, 1 day], raw |
| `partner_drain` (`mourn.drains`) | **a separate row from `absence_clock`:** an extra decay e^{−dΔt_gap} on gap steps only, of the object named by `partner_maps` | not trained; none unless the operator sets it |
| `partner_maps` | **one map:** the drain's object is the lived part of the **other-person rows** (M − W₀ and S there, or M − W₀ and Λ − Λ₀ there). **Per partner:** one (M, Z) per partner over a shared (W₀, Λ₀); the object is that partner's whole lived part, which is **his alone** | both train identically (one partner per Seamless stream) |
| `map_rebuild` | whether (M, Z) is rewritten under new weights by replaying the stored live feature stream (Principle 7 allows feature streams; X3 A7) | n/a |
| `text_input`, `norm_scope` | as in EB6 | the harness's |

**What `partner_drain` acts on** (the EE brief's checklist). Under one map, every entry is written by both seats **by design**: his lived futures enter her self rows through his seat (Principle 3), and the other-person rows mix her seat's writes of his futures with his seat's writes of hers. So nothing in one shared map is his alone, and the one-map object (the other-person rows' lived part) also drains what his seat wrote there about her; that is stated, not hidden. **His alone is named: `partner_maps = per partner`,** whose object is the lived part with him, which nothing else shares. On Seamless the per-partner operation is exactly the trained one, so it is not an untrained setting; what is new live is only a second partner's birth at (W₀, Λ₀). `own.time` and `mourn.drains` stay two rows.

**Arms the comparison chooses (not operator switches):** §2.2's flags.

There is no new fixed text for Claude, and no operator switch is decided.

---

## 9. Ablation predictions (Principle 5, written before training)

| Removed or changed | Predicted change |
|---|---|
| delayed multi-bin write (EB1 arm) | L_pred at 2–30 s rises, more on later interactions than on the first; 0.1-s L_pred unchanged |
| yield (S → GDN-λ) | the later-interaction advantage at 2–30 s shrinks toward GDN-λ's |
| τ = 0 (GDN-γ) | 0.1–1-s L_pred worsens in fast exchanges, because transients persist |
| two-rate arm (size gate off) | accumulated surprise within one elastic lifetime no longer improves the next interaction's forecasts in the same context more than the same amount spread over the interaction |
| `beta_norm = plain` | the saturated share correlates with key support; contexts with spread keys carry less across interactions |
| certainty frozen (C → GDN-κ) | NLL at 5–60 s on later interactions rises; calibration worsens most on rows whose evidence varies (face rows across occlusion) |
| ν = ∞ | in contexts with high ε̃ variance the state spread falls below the real error (coverage < 68 %) and the decoder's residual variance grows to compensate; consistent contexts unchanged |
| `cov_form = meanfield` | coverage below nominal on high-support keys early in an association's life; no difference at support ≤ 2 and after many touches |
| `read_corr = none` | coverage above nominal (underconfident) on high-support keys in often-touched contexts; unchanged on one-hot keys |
| `read_corr = div` | coverage below nominal at birth on high-support keys (first interactions); about equal after many touches |
| `evidence_clock = per_frame` | far-bin (15–60 s) state spread collapses within minutes; the gate's gain condition fails on far bins first, differently at decimations 1 and 3; far-bin carry gain falls |
| `t_weight = vb1` | differences only where b ≫ ω (new, uncertain associations): vb1 discounts slightly more; otherwise equal |
| `robust = certainty` | single large surprises move the next interaction's forecast in their slot more; coverage equal |
| `surprise_feed = off` | after a sustained shift in a partner's channels the forecast returns to the new level more slowly; ω takes up inconsistency and mean ς moves toward 1 |
| `forget_form = kdn_drift` | carry gain across gaps falls in slots that held the most certainty before the gap; slots near Λ₀ unaffected |
| `cert_scope = slot` | face-row NLL right after stretches without a face worsens; voice rows unchanged |
| `write_form = slot` (S, C or GDN-γ) | with sharp keys (support ≤ 2): about equal L_pred, smaller ‖M − W₀‖_max on the longest streams; with keys of support ~8: 2–30-s L_pred worse in contexts that need a combination of slots |
| `closing = split` | differences only after a jitter drop, on far bins, small |
| `gap_rates = static` | carry gain no longer depends on how the last frame before a gap looked |
| sparsemax → softmax keys | S: the yield's gain over GDN-λ shrinks; C: coverage falls below nominal without the read correction and returns with it |
| trace arm (no ring) | 0.5–5-s bins worse; 15–60-s bins about equal |
| two maps | his-seat L_pred in a session's first minutes worsens; her forecasts no longer change after his large errors; seat overlap 0 by construction |
| K = 8 | carry gain lost on sessions whose contexts are diverse; low-entropy sessions unaffected (the brief's low-dimensional test) |
| operator rows not given to c | with s^• = 0, ℓ = 2 or a keep level forced at test, L_pred rises more than when they were inputs |
| `keep_singular` at (4, 100) forced at test | after a moment beyond 4 SD, the forecast in its context stays near that moment's future over the rest of the session and across gaps (C), or the plastic share jumps (S); L_pred on ordinary later moments in that context worsens |
| H1 path removed | the settings' advantage over the GRU shrinks more than the EB1 arm's; in C, calibration of the state read drifts |

---

## 10. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file (reports) | Where |
|---|---|---|
| Values filled in by what followed, as each horizon passes | X1 S8 (R22, R25, R27, R31) | Y and the delayed keys |
| Event-gated retroactive write | X2 I9 (R35, R39) | the write lands on the moment a bin earlier |
| Matrix fast-weight state, delta-rule write | X3 A3 (R79, R80, R95); X1 U1 | (1S), (1C) in the delta form |
| Write by innovation | X3 B1 (R123–R125) | the brackets |
| Evidence-counted gain (conjugate online-EM step) | **X3 B2** (R77, R78, R85) | the Kalman gain per association; the slot form of C is B2 exactly |
| Yield: elastic springs back, the excess is kept | X1 U2 (R23, R24, R26, R27); kin to X3 A4 | (2S) |
| Slow fed by the overflow of fast | X1 S5 (R22–R26) | χ |
| Memory that carries its own uncertainty, with a floor on certainty | X1 U10 (R23, R24, R27, R30; repair CF4) | Λ, Λ₀ |
| Bounded-influence weight on the innovation | **X3 B11** (R88, R89) | the predictive Student-t weight (`learned`); the Huber factor (dilute), with B11's caveat that censoring, not clipping, keeps a step Bayes |
| Learned forgetting hazards per slot, log-spaced | X3 B5 (R77, R78, R81) | ρ per row group and slot |
| Forgetting in the variance | kin to X3 B6 (R86, R87) | Λ relaxes to Λ₀; means move with lost certainty |
| Elapsed-time step; a gap is one step | X3 B7 (R79, R80, R122–R124) | the exact steps; ΔT and φ |
| Presence as missing data | X3 B8 (R77, R120, R121) | m; π = 0 at absence and gaps |
| Births at zero weight | kin to X3 B13 (R119) | M = W₀, S = 0 or Λ = Λ₀ |
| Consolidation gated by change | kin to X2 I19 (R46, R52–R54) | r_ζ reads δ through c; in C the information gain |
| Learned shrinkage as a width | kin to X3 B9 (R117, R119) | static τ |
| Sparse read with exact zeros | kin to X1 R3 (R29–R33) | sparsemax keys and queries |
| One law for both people; her generator read in his seat | X3 A8 (R92, R94); X2 I2; X1 S2 | one map, seat-ordered rows, tied weights |
| Population prior plus per-pair fast part; per-partner seat | X2 I5 (R53, R54); X3 D4 (R57); X1 S7 | W₀, Λ₀; `partner_maps` |
| Stored records re-encoded under current weights | X3 A7 (R111, R112) | ring of key logits; `map_rebuild` |
| Act residual | X2 I28 (R35, R36) | the bin-0 innovation in x |
| Own acts as known inputs; need-free writes | X3 B3 (R81, R124, R125); X2 I24; X1 K1 | `self_write`; `need_acts_stored` |
| Need keys a read, never shifts a mean | X3 D6; X2 I23 | G_need in q only |
| Multi-horizon likelihood; matched contrast; bottleneck | X3 D1, D2, D3; X1 T1; X2 I31, I32 | the harness loss |
| Affect as reads of the operation | X3 C4 (R89, R112) | §11, evaluation only |

**From outside the X-files:** stabilised forgetting (Kulhavý 1987; Kulhavý and Zarrop 1993); variable forgetting factors (Fortescue, Kershenbaum and Ydstie 1981) for w_g E; Student-t and VB-robust filters (Agamennoni et al. 2012; Roth et al. 2013; Piché, Särkkä and Hartikainen 2012 as read by CCED1); ADF with moment matching (Opper 1998; Minka 2001); Gated Slot Attention eq. 6 (as read by CCED1) and NTM (through research/graves-2014-neural-turing-machine.md) for the slot form; KDN, KLA, Mesa as the nearest operations (as read by CCEC1/CCED1).

**From the ED critics, not the X-files:** φ (ED2, required by CCED1, CCED2, CCED3); the participation-ratio read correction (CCED1; applied here to the lived part); the predictive weight's name and the floor on ν (CCED1); ē in the noise head (CCED1); the precomputed schedule and the functional ring, the NaN guards, per-stream decimation, the corrected times (CCED2); override semantics, the K4 readings, a keep side (CCED3; the EE brief). **New here:** the lived-part form of the read correction with a learned ψ; the slot form of setting C as an evidence-counted conjugate step; the singular-evening factor as one item with override semantics and a keep level.

**Left out, deliberately:**
- an exact episodic store and replay (EE2's);
- yield and certainty together (a fourth assignment);
- a full or low-rank covariance per row (cost; and a low-rank certainty within equal state is CCED1's EE2-slot idea, not taken here);
- a separate volatility state (a fourth line; w_g E takes its role);
- momentum; consumable key mass; a recurrent present state inside c (the `context_clock` arm);
- the mixture spread Σ_j k_j(M_j − μ)² in the slot form's read (the decoder's residual variance takes it; keys are sharp in that form);
- the point-process head (EE4's), oscillators, regime posteriors.

---

## 11. What of the state could reach Claude (named, nothing decided)

- **M_t q^∘_t:** her expected minute for both people, in her body's coordinates, at seven windows;
- **k^∘_t:** which slots of lived context are active (a sparse index), and its entropy;
- **write sizes** (S): ‖U_t‖, ‖shrink(σS + U, τ)‖ and ‖χS‖;
- **the spread of her present forecast** (C): V_t(k^∘)(k^∘ ⊙ k^∘), how sure the lived map is here, in confirmations;
- **confirmed information gained per frame** (C): ½ Σ log(Λ_t/Λ̄_t); and the information lost to forgetting over an absence;
- **the mean singular-evening factor of the present moment** (C, at `learned`): how strongly the present runs against what the map held firmly (ED2's ū);
- **the living share:** ‖(M_t − W₀)k^∘_t‖;
- **evaluation-only reads:** seat overlap of session-mean keys; per-slot write count and write mass.

They drive nothing inside the operation. Whether any is offered to the coupling, and how, is the operator's (`send_snippets`, K9, Q36; K4 untouched). A draft score by her forecast of his response to a draft ("R1-effect") sits at **`seek.forecast` / L27, the operator's switch: listed, not proposed, not wired.** No numbers or words are proposed for Claude's prompt.

---

## 12. Every ED critic objection to ED1 and ED2, with its repair here

| # | Critic, item | Objection | Repair in EE1 | Where |
|---|---|---|---|---|
| 1 | CCED1 ED1-S1; CCED2 ED1-S3 and G4; CCED3 ED1-S1 | Setting C counts a far bin's overlapping windows as independent evidence (~450× in the 15–60-s bin); the gain winds down in far bins first, differently at each decimation; the learned escape (large ω) switches the confirmation weight off there | φ_h = min(1, ΔT_h/w_h) with ED1's widths as the default; `evidence_clock = per_frame` and `learned` (initialised at φ) as arms with predictions; ω logged against its initialisation; the gate's gain condition per bin | where-list C; §2.2; §5.2; §9 |
| 2 | CCED1 ED1-m1 | The Student-t weight is unbounded as ν → 0; the ceiling lacks the factor | ν = ν_min/sigmoid(b_ν), ν_min = 1, so ν > 1 and ς < 2; the ceiling stated with ς_max | where-list; Identities; T19 |
| 3 | CCED1 ED1-m2, ED2-m1 | "One VB iteration from the prior" is a misnomer; it is the score weight of the marginal Student-t predictive | renamed the predictive Student-t score weight, named as a primitive; `t_weight = vb1` arm with CCED1's γ̄ formula | where-list; primitives; §2.2 |
| 4 | CCED1 ED1-m3, ED2-S2 | Under a recurring spread key the diagonal certainty drifts overconfident and the read along that key is underconfident by n_eff; moment matching fixes only the first touches | the claim restated (exact per step, asymptotically mean-field); the read's lived certainty scaled by n_eff^ψ (exact at birth and asymptotically under a recurring key; failure case stated; ψ learned); `read_corr = none | div` arms; coverage per key-support quartile in the gate; the `cov_form` full run only if median support > 2; the dense-key (softmax) arm in C | (3); Identities; §5.2; §5.3 |
| 5 | CCED1 ED1-m4 | The count is at the edge in C's where-list (π contains a second read of the state and a rational weight) | the predictive Student-t weight named as a primitive; ε̃ written as the diagonal of a quantity G already forms | primitives; where-list |
| 6 | CCED1 (ED1 strongest form) | GDN-κ is diagonally preconditioned by Λ₀, not plain GDN | stated in the nesting table | Nestings |
| 7 | CCED1 ED2-S1; CCED2 ED2-S1, G1; CCED3 ED2-m3, G3 | ED2 does not use ED1's layout (F = 68, other bins, unpooled closings, n_o = 4), so equal state fails | ED2's lines are setting C of ED1's frozen layout (F = 65, P = 910, ED1's edges, the pooled closing rule, n_o = 2); ED2's n_o = 4 form is `closing = split` in C (joint solve, n_o ≤ 8) | §1; §2.5 |
| 8 | CCED1 ED2 count | ED2's line (1) carries Λ̄, M̄ as comma clauses | written inline as ED1 did, G underbraced | (1C) |
| 9 | CCED1 ED2-m2 | ω and the Student-t weight compete: a context head can inflate ω where futures scatter and make u inert | the delayed key's cached slot surprise ē enters the ω head (v_g, learned, initialised at 0); ω reported against ē; `surprise_feed = off` arm | where-list C; §5.5 |
| 10 | CCED1 ED2-m3 | The clamp on 1 − Σ̄q is a numerical cap | kept at 10⁻⁶, stated as numerical, its share logged | §2.5; §5.5 |
| 11 | CCED2 ED1-S1 | NaN at the first step and after gaps: K/max(K) is 0/0; the pooled target 0/0 where presence is 0; the Huber factor's sqrt at 0 | K̂ with clamp_min(10⁻¹²); Ȳ = 0 where Σwm = 0 (in the schedule); the singular-evening factor written ℓ·rsqrt(max(z², ℓ²)), never a sqrt at 0; log1p in E; unit test T13 (forward and gradients finite at reset, after gaps, every level) | §1.5; §2.5; §2.7 |
| 12 | CCED2 ED1-S2, G3 | The ring is mutable inside a checkpointed, compiled step; no `reset` argument; float64 in the step | the closing schedule and `lived` targets precomputed per chunk outside autograd; the ring a functional tensor written out of place; `map_step` a pure function with per-slot reset by `torch.where`; float64 only in iterator metadata; T14 (checkpointed = plain) | §1.4; §1.6; §2.5 |
| 13 | CCED2 G2; the EE brief | Decimation drawn per chunk closes three to six moments per bin and step for a minute | decimation drawn per stream per epoch; the pooled rule with C_max = 4 and a bounded backlog kept as the code's safety; T15 | §4.2; §1.5 |
| 14 | CCED2 ED1-minor 1, G5, G6 | Steps are bandwidth-bound; eager autograd keeps ~13 PK in C; the family costs 35–45 h; fold the extras-off phase | per-epoch times and peaks from CCED2's arithmetic (S 1.7–3.0 h, C 2.8–4.7 h; C ≈ 10 GB with a hand-written backward, ≈ 14 GB eager); λ_• = 0 by default, so the main runs are the extras-off runs; the budget restated (33–57 h) | §3; §4.4; §5.3 |
| 15 | CCED2 ED1-minor 2 | Pseudo-code details: r_min broadcast; rates' where-list against code; batched gather; Π reshape | r_min broadcast to [B, 1, 1, 1, 1]; one form r = r_min + softplus(row + slot + wE + b) in both where-list and code; `batched_gather`; rk permuted to [B, 2, 7, 130] before Π | §2.5 |
| 16 | CCED2 ED1-minor 3 | L_pred is not comparable across clip levels | headline metrics at ℓ = ∞ (off and learned side by side), the rest as robustness; decision rules at ℓ = ∞ | §4.4; §5.4 |
| 17 | CCED2 ED1-minor 4 | Far-bin key gradient reaches only a chunk's first moments at decimation 1 | logged per decimation; paired L = 1,200 run; trace arm | §4.6; §5.3 |
| 18 | CCED2 ED1-minor 5, G8 | log δt at a zero gap | log(δt + 0.01 s), the gap flag carrying the rest | §2.4; §4.2 |
| 19 | CCED2 G9 | Gate cost rule | three passes over 2 %, capped at 2 h, for every arm (0.10–0.28 h each) | §3; §5.3 |
| 20 | CCED2 G7 | Her live words and text sources | the recogniser on her TTS audio | §4.7 |
| 21 | CCED2 ED2-S2 | ED2's cost at n_o = 4 is twice its estimate | pooled n_o = 2 by default; split only at gate scale | §1.5; §3 |
| 22 | CCED2 ED2-minor 1 | Index bug: the bin-0 innovation selected channel 0 | `inn[:, :, :, 0, :]` (the bin axis); x's normalisation uses the static noise only | §2.5 notes |
| 23 | CCED2 ED2-minor 2 | α_s and the noise head differ between ED1 and ED2 | α_s = 0 by default with the spread on the H1 path; the decoder's residual variance in place of a read-noise head; α_s = 1 an arm with GDN-κ carrying it | §4.4; §2.2 |
| 24 | CCED2 ED2-minor 3; CCED2 G1 | The `innovation_bound` triple is not one draw | the harness's one ℓ draw, mapped by a fixed function; EE1's sub-draw at ℓ = ∞ changes only its own factors | §4.3 |
| 25 | CCED2 ED2-minor 4 | Gate budget | G9's rule (#19) | §5.3 |
| 26 | CCED3 ED1-m1, ED2-m4, G1 | The learned Student-t weight stays at ℓ = ∞ and cannot be switched off; it is learned on glitch-dominated extremes | override semantics: `off` sets ς ≡ 1 for every writer, a dilute level replaces the learned weight, a keep level replaces it beyond κ; ν fitted with QC-flagged frames at presence 0; u logged on QC-clean residuals above 4 SD | where-list; §4.3; §8; T19 |
| 27 | CCED3 ED1-m2 | ED1's setting C and ED2 are two operations under one name | merged: ED2's lines are setting C, with ED1's pooling; one α_s default | the equations; §2.2 |
| 28 | CCED3 ED1-m3, ED2-m1, G2 | K4's word clause: an input mask labelled a reading; ED2 had only on/off of reading (i) | the two readings on record mapped (i), (ii) in ED4's wording, cited to report.md (rounds CH, CI) and constraints.md; `k4_words_input` and `w_other_words` labelled as broader settings | §8 |
| 29 | CCED3 ED2-m2 | φ is a fixed units choice; a learned form costs nothing | `evidence_clock = learned` (1 − e^{−ΔT softplus(a_g)} per row group, initialised at φ) gated, and it replaces φ in every full run of C if it wins at the gate (pre-registered). φ stays the default because the EE brief fixes it as a shared repair and because ω can absorb a per-bin scale but not the tick | §2.2; §5.3 |
| 30 | CCED3 (round direction) | Repairs are paid in symbols; say which could be removed once an arm is decided | §14 | §14 |
| 31 | The EE brief, checklist | A keep side wherever there is a dilute side; `keep_singular` at several levels | `keep_singular` (κ, n) with three trained levels and unset, never drawn with a dilute level; S's native keep (the yield) stated | §7.3; §8 |
| 32 | The EE brief, checklist; CCED3 G3 | `partner_drain` acts on something of his alone, or the per-partner setting is named | one map: the other-person rows' lived part, with what it also drains; his alone under `partner_maps = per partner`, named | §8 |
| 33 | ED2's own objection 1 (carried) | The Student-t weight makes a real change look like outliers at first | w_g E speeds forgetting where surprise persists; as Λ falls, ε̃ shrinks and the weight recovers; ν is learned and `off` exists; the sustained-shift metric against GDN-κ and the `robust = certainty` arm measure it | where-list C; §5.4 |
| 34 | ED1's own objections 1–6 (carried) | pooling after a decimation change; the decoder taking the spread; different gains in the two GDN nestings; float64 ring times; the words group; the decoder carrying everything in S | per-stream decimation (1); lesion Λ → Λ₀ at test and α_s arm (2); both GDN arms run and the head-to-head read against both (3); float64 out of the step (4); readings kept apart (5); lesion "zero M k at test" (6) | §4.2; §5.4; §1.4; §8 |

ED1's and EC1's earlier repair tables stand: every row still holds in setting S (the static threshold, the live speech row, the deterministic state path, gap presence 0, the attached ring, the exact step).

---

## 13. Objections I can see now, each with a repair

1. **The read correction uses the read key's n_eff, but certainty was gathered under the write keys.** When they differ (a spread read over separately confirmed slots), it is overconfident by up to n_eff. *Repair:* ψ is learned per row group and scored by the likelihood; coverage per key-support quartile is in the gate; `read_corr = none` is the arm. If neither form is calibrated, the honest next step is a per-row-group low-rank certainty within equal state (CCED1's EE2-slot idea), which this file does not take.
2. **Keep and dilute are drawn apart, so the trained weights never see "dilute below, keep above".** The operator may want that combination. *Repair:* it would be one more sampled level; it is left out to keep the row honest (one moment is either kept or diluted). If the operator asks for it, it is added to the draw, not decided here.
3. **The slot form in C ignores the mixture spread in its read.** With sharp keys it is small. *Repair:* report coverage of the slot form separately; add the term as an arm only if its coverage fails.
4. **The ring in bf16 rounds logits to about three significant digits.** Sparsemax supports can change at ties. *Repair:* the gate compares fp32 and bf16 rings on one run (a code check); fp32 costs 21 MB more per chunk boundary at B = 64.
5. **The schedule's 640-frame back-buffer doubles the target buffer's backward reach.** *Repair:* it is about 6 % more `tgt_buf` at L = 600 and needs no new data; the leak test covers it.
6. **ē in the ω head reads the last step's surprise of the slots the delayed key touches, which may belong to other moments.** *Repair:* it is a learned input initialised at 0 (v_g = 0); `surprise_feed = off` measures what it adds.

---

## 14. Joins, special cases and interfaces for the other EE designs

- **EB1 ⊂ both settings** (one bin, self rows). **Gated DeltaNet ⊂ both** (GDN-λ, GDN-γ in S; GDN-κ in C, preconditioned). **A two-rate model ⊂ S** (τ = ∞). **EC6 ⊂ C** (mean-field, `off`, per-frame evidence). **X3 B2 per association = C with `write_form = slot`.** **ED4's map = S with τ = 0 and `write_form = slot`.**
- **S and C cannot be joined in three lines** (M, S, Λ, read are four assignments). They are two settings of one code at equal state.
- **EE2 (store and certainty map).** Its store-only arm is EE1's setting C plus the store. EE1 exposes `cert_write(Mb, Lb, Kd_list, inn_list, pi_list)` for any number of observations (the joint n_o × n_o solve; n_o = 2 by default), so replayed writes enter as further observations with their own π, and the scalar-gain line CCED1 proposed for ED3 is the case in which they share one denominator. EE2 adds ring fields under §1.8.
- **EE3 (two-seat SSM, J-B).** Its map is EE1 with `second = size`, `tau = 0`, `write_form = slot` (or `delta`), and `maps = one | two`, read only by the SSM. It uses `map_step`'s write half and `schedule.py` unchanged.
- **EE4 (event time, J-E).** `write_steps = events` sets m = 0 on steps without a unit event; the exact steps already cross the stillness.
- **Symbols that leave once the comparison decides an arm** (CCED3's request):
  - if ν = ∞ wins: the learned level of ς, b_ν, and the `learned` row value;
  - if `read_corr = none` wins: n_eff^ψ and b_ψ from V_t;
  - if `cov_form = meanfield` ties at support ≤ 2: (2C) returns to Λ̄ + Σ_r diag(π)(K ⊙ K), two tokens shorter;
  - if `surprise_feed = off` ties: E, w_g and v_g (one cached tensor, two heads);
  - if `write_form = slot` wins in a setting: the slot lines, 10–12 % shorter, replace the delta lines there;
  - if `evidence_clock = learned` wins: φ's fixed widths leave, a 14-vector of rates enters.

Nothing was trained or run on data, no operator switch is decided, and no fixed text for Claude is proposed.
