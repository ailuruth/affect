# EF1: the map code base, final

Designer EF1, round EF, 2026-12-21. Slot (00-brief.md, EF1 row): **one code base, final.** EE1, with EE2's store and EE3's keep side as flags: one ring interface and one write function for any number of observations. It carries every repair the brief lists:
- the two seats' gains normalised by their sum in the size setting;
- the write factor applied once;
- the determinant in its always-positive form;
- the Huber factor in rsqrt form;
- the read correction in the delta form only;
- the missing tests (a gradient check of the hand-written backward, live against precomputed schedule, store-off identity with EE2's arm);
- flags without a code path pruned, and the map gate cut to 30 runs;
- EE3's keep per row with a top-n cap;
- EE2's replay cap floored;
- a write context that can carry K4's readings (i) and (ii);
- decision rules at every singular-evening level.

**Read:** the EF brief; problem-core-operation.md (both decisions); brief.md (Goal, Principles); Report 130 and the open list's context notes (rounds EA–EE) in report.md; EE1, EE2 and EE6 in full; EE3's equations, §2, §8 and §9; critic-CCEE1, CCEE2 and CCEE3 on EE1, EE2, EE3 and EE6, with their joins, picks and EF slots; training/data/README.md, for shapes only. No data was opened. Nothing was trained, simulated or run on data.

**Private checks** are in /tmp/claude-0/EF1/. They are not evidence. The text derives what each one confirms.
- chk.py:
  - (a) the hold side in setting C (zero prior variance on held entries) against the exact posterior with held entries as known constants: 4·10⁻¹⁵ over 2,000 cases;
  - (b) the size setting's delta write with J writers, the hold mask and gains normalised after the keep transform: on the unheld subspace the Jacobian is symmetric, eigenvalues in [0.10, 1.00] over 20,000 cases. Without the normalisation, two seats at keep reach −0.9996, which is CCEE1 and CCEE2's reflection;
  - (c) the always-positive determinant in fp32;
  - (d) the read of C/slot against C/delta under a recurring spread key: the plain slot read is exact (CCEE1 EE1-S1), and the delta read is exact only with the correction;
  - (e) the replay weight's peak with ν_d ≥ 1: at most 0.98;
  - (f) the Huber influence: monotone and capped at ℓ.
- len.py: token counts of the lines against EE1, in one convention.

---

## The three equations

**One code base.** It has two settings, S (size decides) and C (certainty decides). Each setting has two write forms (`write_form = delta | slot`), and each line set is three display lines and three assignments. Line (3) is shared.

**Writers.** Per row, the writers i ∈ 𝒲_t of step t are:
- the two seats' pooled closing moments (r ∈ {∘ her, • him}), J = 2, when the store is off;
- plus 2R replayed records (each in both seats' orders), J = 2 + 2R = 10, when the store is on.

**What the flags do to the lines.**
- `store` changes only J and the read set 𝓡 in line (3).
- The keep side `hold` changes only definitions in the where-list: masked addresses, forgetting factor 1 and zero prior variance on held entries.
- The write context changes only which context the heads are taken from.

So no flag adds a line.

### Setting S: size decides

$$
\textbf{(1S) map}\qquad M_t \;=\; \underbrace{W_0+\gamma_t\odot(M_{t-1}-W_0-S_{t-1})+\alpha_t\odot S_{t-1}}_{\bar M_t}\;+\;\underbrace{\sum_{i}\operatorname{diag}\!\Big(\beta^i_t\odot m^i_t\odot\big[\,y^i_t-(\bar M_t\odot A^i_t)\,\mathbf 1_K\big]\Big)\,\hat A^i_t}_{U_t}
$$

$$
\textbf{(2S) elastic part}\qquad S_t \;=\; \operatorname{clip}\!\big(\sigma_t\odot S_{t-1}+U_t,\;-\tau,\;\tau\big)
$$

With `write_form = slot`, U_t in (1S) and (2S) is its per-slot form:

$$
\textbf{(1S/slot)}\qquad M_t \;=\; \bar M_t\;+\;\underbrace{\textstyle\sum_{i}\big(\operatorname{diag}(\beta^i_t\odot m^i_t)\,\hat A^i_t\big)\odot\big(y^i_t\mathbf 1_K^{\top}-\bar M_t\big)}_{U_t}
$$

### Setting C: certainty decides

$$
\textbf{(1C) map}\qquad M_t \;=\; \underbrace{W_0+\frac{\rho_t\odot\Lambda_{t-1}}{\underbrace{\rho_t\odot\Lambda_{t-1}+(1-\rho_t)\odot\Lambda_0}_{\bar\Lambda_t}}\odot(M_{t-1}-W_0)}_{\bar M_t}\;+\;\bar\Sigma_t\odot\Big[\mathbf A_t^{\top}\,\underbrace{\Pi_t\big(I_J+\mathbf A_t\,\mathrm{diag}(\bar\Sigma_t)\,\mathbf A_t^{\top}\Pi_t\big)^{-1}}_{G_t}\,\big(\mathbf y_t-\mathbf A_t\bar M_t\big)\Big]_{\text{row by row}}
$$

$$
\textbf{(2C) certainty}\qquad \Lambda_t \;=\; \bar\Lambda_t\;\oslash\;\Big(\mathbf 1-\bar\Sigma_t\odot\operatorname{diag}\big(\mathbf A_t^{\top}G_t\,\mathbf A_t\big)\Big)_{\text{row by row}}
$$

With `write_form = slot`, the per-slot (conjugate, evidence-counted) forms:

$$
\textbf{(1C/slot)}\qquad M_t \;=\; \bar M_t\;+\;\Lambda_t^{\odot-1}\odot\textstyle\sum_{i}\big(\operatorname{diag}(\pi^i_t)\,\check A^i_t\big)\odot\big(y^i_t\mathbf 1_K^{\top}-\bar M_t\big)
\qquad\qquad
\textbf{(2C/slot)}\qquad \Lambda_t \;=\; \bar\Lambda_t+\textstyle\sum_{i}\operatorname{diag}(\pi^i_t)\,\check A^i_t
$$

### Line (3), the read, shared by both settings, both write forms and both store settings

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big) \;=\; \big(L\,G_\tau\,o^r_t,\ (L\,G_\tau)^{\odot2}\,v^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \varrho^r_t;\ M_t q^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \underbrace{\big(o^r_t,\ v^r_t+o^{r\,\odot2}_t\big)=\textstyle\sum_{i\in\{0\}\cup\mathcal R^r_t}\operatorname{softmax}_i\big(s^r_{i,t}\big)\,\big(V^r_{i,t},\ V^{r\,\odot2}_{i,t}+\hat\Sigma^r_{i,t}\big)}_{\text{per block } b}
$$

- **Item 0 is the map,** read at seat r's present key: V_0 = M_t k^r_t and Σ̂_0 = V_t(k^r_t)(k^r_t ⊙ k^r_t) in C (0 in S).
- **Items in 𝓡^r_t are stored records** (store on): V_j = Y^r_j, what followed record j for both people in seat r's order, with Σ̂_j = 0.
- **With the store off,** 𝓡 = ∅. The softmax over one item is 1, so o = M k and v = Σ̂_0; ϱ = S k (S) or v (C); κ̄ = 0. **The line is then EE1's line (3) exactly.**
- ⊕ adds the means and adds the variances: the shared decoder D_θ gives a residual mean and a residual variance.

### The objects

The layout is EE1's §1, frozen. §1 below lists only what changes.
- **M_t ∈ ℝ^{n_m×P×K}** is the map. n_m = 1 for one map (`maps = one`); n_m = 2 for one map per seat (`maps = two`). Its second state Z_t is S_t (S) or Λ_t (C), of the same shape. **Equal state across S and C:** two P × K matrices per map. W₀ (and Λ₀ in C, log-factorised row ⊕ slot) are trained parameters.
- **Rows are futures:** P = 2 × 7 × 65 = 910. Row p = (o, h, c): person o in the reading seat's order, bin h with edges (0, 0.1, 0.5, 1, 2, 5, 15, 60) s, live channel c.
- **Columns are K = 128 slots.** Keys and queries are sparsemax over stored logits at a learned temperature T.
- **A^i_t ∈ [0, 1]^{P×K}:** row p holds writer i's key for bin h(p).
  - For a late writer r, it is the pooled delayed key K^r_{h(p)} (EE1 §1.5).
  - For a replayed record j in seat order r, it is sparsemax(ℓ^r_j / T) on rows of bins the record has lived, and 0 elsewhere.
  - **𝐀_{t,p} ∈ ℝ^{J×K}** stacks row p of every writer.
- **y^i_t ∈ ℝ^P is what actually followed,** from the read-only `lived` handle. It is data, with no gradient.
- **m^i_t ∈ [0, 1]^P** is presence × validity × the operator's write factors (`self_write` on rows holding her features, `k4_write` per group on rows holding his). **The factors are applied here, once, and nowhere else** (CCEE2 EE1-minor 2). m is 0 for late writers on a gap step, and 0 on the other seat's map under `maps = two`.
- **Masked addresses.** Ǎ^i = (1 − ℍ_t) ⊙ A^i (the slot forms). Â^i = Ǎ^i ⊘ max_j A^i_{·j}, per row, clamped at 10⁻¹² (the size setting's write; 0 where the row is zero). The recall in (1S) and the innovation in (1C) use the **unmasked** A: held entries enter the recall as known constants.
- **ℍ_t ∈ {0, 1}^{n_m×P×K}, the held entries** (the keep side of `keep_singular`; 0 unless its `hold` coordinate is on):
  - ℍ_t = 𝟙[|M_{t−1} − W₀| ≥ κ_k] ⊙ 𝟙[rank_j |M_{t−1} − W₀|_{p,j} ≤ n_k];
  - κ_k is the keep level and n_k the per-row budget;
  - it is computed from the state, so it has **no state of its own**;
  - it is per row, with a top-n cap (CCEE1 EE3-S1).
- **Σ̄_t = (1 − ℍ_t) ⊘ Λ̄_t** in C. A held entry has zero prior variance in the gain, so (1C) and (2C) leave it unchanged.

### Where-list

Each item is one linear head of a context followed by one named primitive, recorded data, a fixed selection, or a closed form of quantities the lines already compute. Row-group heads have 14 outputs (person in seat order × bin), broadcast over 65 channels, plus a static per-row bias.

**Contexts (shared)**
- **Read context:** c^r_t = MLP_θ(LN(x^r_t)), a stated MLP 556 → 576 → 512 (GELU), deterministic. x is EE1's 482 inputs, plus κ̄_{t−1} (56) and 18 more operator codes (§2.3).
- **Write context:** c^r_{w,t} = MLP_θ(LN(x^r_{w,t})), **the same MLP and the same head weights**, on x_w. x_w is x with his K4-covered groups removed:
  - his E_in recomputed with those groups absent;
  - his covered channels zeroed in the bin-0 innovation;
  - his face presence and `vad_live` zeroed when in scope;
  - the prior read and the summaries taken at the write-context key k_w,t−1;
  - innovations taken along the write-context logits;
  - κ̄ zeroed;
  - the ē feed into ω off.
  
  **Under D172, c_w ≡ c:** no second pass is made, and the ring stores one logit set. Which heads take c_w under each reading is in §8.2.
- **Keys:** k^r = sparsemax(ℓ^r/T) for the read, from c. The write key is ℓ_w from c_w under (ii) and (iii), and ℓ from c otherwise. q^r = sparsemax((q̃^r + G_need d)/T). The ring stores the write-key logits, plus ℓ_w when a strict reading is active.

**Lived time and evidence clocks (shared)**
- **ΔT_h(t)** = Σ_{i closing bin h at t} Δt_i (EE1 §1.5).
- **φ_h = min(1, ΔT_h / w_h)** with w = (0.1, 0.4, 0.5, 1, 3, 10, 45) s.
- **Replays use φ^R_h = min(1, Δt^clock_t / w_h).**

**The singular-evening factor ς (one item, override semantics; computed per writer, seat and row)**

It reads the writer's normalised surprise z: in S, the standardised recall error δ; in C, ε̃. The operator's value always **replaces** the learned weight and never multiplies it. The levels (`innovation_bound`):
- **`off`:** ς = 1.
- **`learned`** (C only; in S it equals `off`): ς = (ν_g + 1)/(ν_g + ε̃²), the predictive Student-t score weight, with ν_g = 1/sigmoid(b_ν,g) > 1, so ς < 2.
- **dilute at ℓ ∈ {8, 4, 2}:** ς = ℓ · rsqrt(max(z², ℓ²)), **the Huber factor in rsqrt form in both settings** (CCEE2 EE1 table), so neither the value nor the gradient is ever 0/0. This is **the one function for every dilute level**: the influence |z|ς = min(|z|, ℓ) is monotone and capped at ℓ (CCEE1 EE6-S1; CCEE3 EE6-S4; the EF brief).
- **`discount` at ℓ** (a separately labelled level; code path only, drawn only if harness v5 draws it): ς = (ν + 1)/(ν + z²) with ν = 4ℓ², the redescending form. Its peak influence is about ℓ, at |z| = 2ℓ (CCEE1 EE6-m2).

The keep side (`keep_singular`) is checked **first**, by its criterion statistic:
- `common`: |z| ≥ κ_k, the moment's surprise against **her own** forecast (CCEE3 G3);
- `own`: |y^i_p − (W₀ ⊙ A^i)_p 𝟏| ≥ κ_k, the departure from the population at the moment's key, EE3's statistic.

At or beyond κ_k:
- in C, ς = n (the moment counts as n confirmations);
- in S, the gain becomes 1 − (1 − β)^n.

Below κ_k, the level drawn with it applies. Every combination of a keep level with off, learned or dilute is therefore defined (CCEE3 EE1-m3).

**Setting S**
- **Rates, decided at t − 1 from both seats:** r_γ = softplus(a_γ^∘ + a_γ^• + b_γ); r_λ = r_γ + softplus(a_λ^∘ + a_λ^• + b_λ); r_ζ = softplus(a_ζ^∘ + a_ζ^• + b_ζ).
- **The exact two-rate step:** ρ = r_λ + r_ζ − r_γ; φ₁(x) = −expm1(−x)/x (series below 10⁻⁴); γ = e^{−Δt r_γ}; σ = γe^{−Δtρ}; χ = γr_ζΔtφ₁(ρΔt); α = σ + χ.
  - **On held entries, γ = α = σ = 1** (no decay).
  - On gap steps, the rows named by `partner_drain` carry an extra factor e^{−dΔt} (live only). Whether it reaches held entries is set by `keep_vs_drain`.
- **Gains:**
  - late seat r: β^r = (1 − e^{−ΔT_h softplus(a_ρ^r)}) ⊙ softmax_r(a_π^∘, a_π^•);
  - a replay (store on, the A8 arm): β^R_g χ_j d_j g_t (1 − e^{−Δt^clock softplus(a_ρ)});
  - then ς per writer;
  - **then β^i ← β^i / max(1, Σ_{i′} β^{i′}) per row and map** (CCEE1 EE1-m1; CCEE2 EE1-S1; the EF brief). Σ_i β^i ≤ 1 at every keep level.
- **Threshold, static:** τ = τ_max · sig(b_τ) sig(b̄_τ)ᵀ.

**Setting C**
- **Forgetting toward the population, exact in Δt:**
  - ρ = exp(−Δt^clock · r), with r = r_min + softplus(rowexp(a^row + w ⊙ E) + a^slot + b_ρ);
  - **ρ = 1 on held entries**; plus the drain rate on the named rows, on gap steps, live only.
  - a^row ∈ ℝ^{14} and a^slot ∈ ℝ^{128} are heads of both seats' contexts, summed.
  - E_{g,j} = log(1 + ε̄²_{g,j}) is the cached key- and presence-weighted mean surprise of the **late** writers at the last step, per row group and slot.
- **Evidence:**
  - late writer: π = m · φ_h · ς / ω;
  - replay: π = m · β^R_g · χ_j · φ^R_h · ς_R · d_j · g_t / ω (store on).
  - **No second write factor anywhere:** m already carries it.
- **Observation noise:** ω = max(ω_min, softplus(a_ω,g + v_g ē_g + b_ω,p)), where ē_g = Σ_j a_j E_{g,j} is the address's cached slot surprise. ω_min = ℓ⁻² at a dilute level and 10⁻⁶ otherwise. The v_g ē term is off under strict K4 readings (§8.2).
- **Normalised surprise:** ε̃² = (y − aᵀM̄)² / (aᵀdiag(Σ̄)a + ω). This is the diagonal of 𝐀Σ̄𝐀ᵀ + Ω, already formed for G.
- **The state's read variance, by write form** (CCEE1 EE1-S1; the EF brief):
  - **delta:** V_t(k) = (Λ₀ + n_eff(k)^ψ ⊙ (Λ_t − Λ₀)₊)^{⊙−1}, with n_eff(k) = (Σk_j²)²/Σk_j⁴ and ψ = sigmoid(b_ψ,g), initialised at 0.95;
  - **slot:** V_t(k) = Λ_t^{⊙−1}. The plain read is already exact along a recurring spread key (chk.py (d)), so ψ ≡ 0.
  - `read_corr` is an arm on top of these defaults.

**Store** (`store = on`; EE2's, through EE1's modules)
- **Records.** One per processed step: the write-key logits of both seats (and ℓ_w under a strict reading), time, Δt, frame and interaction index, the birth surprise ε_j ∈ ℝ^{130}, and a partner tag.
  - ε_j is the normalised bin-0 innovation of both people at that step. It is formed for x, and from x_w under a strict reading.
  - A record is **alive** while it is younger than `ring_seconds`, or while it is kept. Kept means: among the N_keep records with the largest keep statistic at or above the keep level. The statistic is ‖ε_j‖_∞ (`common`) or EE2's learned age-free standing (`own`).
  - Alive is **a function of stored fields**. Eviction itself happens at chunk boundaries, outside autograd (§1.2).
- **Episode keys and scores (EE2's):**
  - k̃^r_j = W_e ℓ^r_j and Γ^r_j = Γ_min + (Γ̄ − Γ_min)σ(W_Γ ℓ^r_j), from stored logits;
  - s^r_j = −½‖q̂^r − k̃^r_j‖²_{γ^r ⊙ Γ^r_j} + β_j(t), with standing β_j(t) = c_Γ · ½𝟏ᵀlog Γ_j + c_w log(Δt_j/0.1 s) + w_b · z_j − a_j(t) κ_j;
  - the age term a_j(t) = T_t − T_j, which is 0 for kept records under `ages = none`;
  - z_j = LN([ℓ^∘_j; ε_j]) and κ_j = softplus(w_κ · z_j + b_κ).
- **The map item's score:** s_0 = b^M_b + ζ_b ⟨log(Λ_t ⊘ Λ₀) k⟩_b in C, and b^M_b + ζ_b ⟨log(1 + |(M_t − W₀)k|)⟩_b in S (the A8 arm), with ζ_b ≥ 0 per block b = (o, h, group), 56 blocks.
- **The read set 𝓡^r_t:** the top 64 settled and top 64 filling alive records per seat whose block is lived (EE2). Scores are computed over the whole store without gradient; the selected ones are recomputed with gradient (CCEE2 EE2-minor 2).
- **κ̄^r_t = 1 − softmax_0** per block.
- **ϱ^r_t, the second-state read:** S_t k^r (S), or v^r_t (C).
- **Replay:**
  - query q̂^ρ = W_ρ c^∘_w (her write context, since a replay weight is a weight);
  - the top R = 4 alive records not closing at this step are selected, with weights χ = softmax over the top R;
  - β^R_g = σ(head of c^∘_w);
  - **ς_R** is ς with its own ν_R per row group (CCEE1 EE2-S1).
- **The drift weight** d = ε̃²/(ν_d + ε̃²), **with ν_d = 1 + softplus(b_νd) ≥ 1** (CCEE1 EE2-m1). The peak of ς_R · d at learned is then (ν_R + 1)/(√ν_R + √ν_d)² < 1.
- **Replay over an absence** (CCEE1 EE2-m2):
  - the gap is **one step** (never split);
  - replay on it is a function of the clock's Δt only: φ^R = min(1, Δt^clock/w_h) and g_t = sigmoid(a_g + b_g log(Δt^clock + 0.01 s)) per row group;
  - g_t = 1 on ordinary steps, and g_t = 0 when `gap_replay = off`.

**Standard primitives used by name:** matrix products; sparsemax; softmax; top-k and rank (per row and over the store); softplus; sigmoid; exp, expm1, φ₁, log1p, rsqrt; elementwise clip, min, max and reciprocals; a closed-form 2 × 2 solve (J = 2) or a J × J Cholesky solve per row, which is one Kalman step; the predictive Student-t score weight; LayerNorm; one stated MLP; the fixed overlap map G_τ; VIB and the decoder (the harness's); a Mahalanobis kernel; a ring of fixed blocks, used as attention uses its KV cache. Nothing else.

### Honest count, and longer or shorter than EE1

- **Three display lines and three assignments in every setting, write form and flag:** (M, S, read) or (M, Λ, read).
  - M̄, U, Λ̄, G and the read's mixture are underbraced, not stored.
  - ℍ, Ǎ, Â, Σ̄, ς, π and the scores are where-list items in the class the EE critics accepted (CCEE1's convention).
  - ℍ is a comparison of the state with a level and a rank. It assigns nothing.
- **No flag adds a line.**
  - `store` sets J and 𝓡.
  - `hold` changes definitions (masked address, unit forgetting, zero prior variance).
  - The write context changes which context a head reads.
  - `write_form` and the setting choose between complete line sets.
- **Against EE1, line by line** (one token convention, len.py; compare only within it):

  | Line set (lines 1, 2 and 3) | EE1 | EF1, store off | EF1, store on |
  |---|---|---|---|
  | S (delta) | 180 | **180, identical** | 224 (+24 %) |
  | C (delta) | 201 | **201, identical** | 245 (+22 %) |
  | S/slot | 152 | **152, identical** | 196 (+29 %) |
  | C/slot | 150 | 152 (+1 %: the accent of the masked address Ǎ) | 196 (+31 %) |

  - With the store off, every line is EE1's: 𝐊 is renamed 𝐀, I₂ becomes I_J, and the hold side lives in the definitions.
  - With the store on, the whole growth is line (3)'s mixture, which is EE2's read. Lines (1C) and (2C) are EE2's lines (1) and (2) symbol for symbol.
- **The where-list is longer** than EE1's by four items: ℍ with its masked addresses; the write context; the writer list with replay evidence; and the store's scores (EE2's). §14 says which leave once arms are decided.
- **In all: as long as EE1 in every store-off line set (C/slot +1 %). The store-on set is as long as EE2's lines with EE1's head written out.**

### Identities behind the lines

EE1's identities hold unchanged for J = 2 with the hold side off. The new ones are below; each is pinned by a unit test (§2.7).
- **(1C) and (2C) for any J** are the exact posterior mean and the exact marginal (moment-matched) precision of all writers' observations under N(M̄, diag Σ̄).
  - Push-through: G = Π(I + BΠ)⁻¹ = (Π⁻¹ + B)⁻¹, with B = 𝐀 diag(Σ̄) 𝐀ᵀ. Π is never inverted, so π = 0 is safe.
  - At J = 2, the code uses the closed form with det = 1 + B₀₀π₀ + B₁₁π₁ + π₀π₁ · max(B₀₀B₁₁ − B₀₁², 0) ≥ 1 in floating point (CCEE2 EE1-minor 4). For J > 2 it uses the Cholesky factor of I + Π^½BΠ^½, whose eigenvalues are all ≥ 1. The two agree at J = 2 (T28).
- **The hold side in C is exact.** With Σ̄ = 0 on held entries and the innovation taken with the unmasked address, (1C) is the posterior of the unheld entries given y − 𝐀_held M_held: the held entries act as known constants. (2C) leaves a held entry's certainty at Λ̄ = Λ (ρ = 1). chk.py (a) gives 4·10⁻¹⁵.
- **No reflection in S with J writers and the hold side.**
  - Per row, the error path on the unheld subspace has Jacobian I − Σ_i β^i (Dk̂_i)(Dk_i)ᵀ, with D = diag(1 − ℍ_p).
  - Since k̂_i = k_i/‖k_i‖∞, each term is β^i Dk_ik_iᵀD/‖k_i‖∞: symmetric PSD with norm ≤ β^i ‖k_i‖₂²/‖k_i‖∞ ≤ β^i.
  - With Σ_i β^i ≤ 1 (the normalisation), every eigenvalue is in [0, 1] (chk.py (b)).
  - Held entries are not dynamic; their constant contribution to the recall shifts the unheld fixed point and does not grow.
  - This replaces EE3's restricted recall, whose fitted row ignored a held top slot and double-counted at the read (EE3 §2.3(b)). The symmetric form needs only that held entries are constants.
- **The slot forms stay in the hull** of W₀ and the lived targets at every keep level:
  - per entry, M ← (1 − Σ_i h_i)M̄ + Σ_i h_i y_i, with Σ_i h_i ≤ 1 (S, normalised) or the information-form convex mix (C);
  - held entries keep a value that was already inside the hull.
- **C/slot needs no read correction** (CCEE1 EE1-S1). Under (2C/slot), a key spread evenly over s slots adds π/s per slot per touch, so Λ_j = Λ₀ + nπ/s, and Σ_j k_j²/Λ_j = 1/(sΛ₀ + nπ), which is exact. C/delta adds π/s² per touch, so it needs the n_eff^ψ correction (chk.py (d)).
- **The replay cap, stated as it holds** (CCEE1 EE2-m1):
  - Per row and seat order, Σ_replays β^R χ φ^R ≤ φ^R ≤ 1, and ς_R · d < 1 at every level (at learned with ν_d ≥ 1; at off ς_R = 1 and d < 1; at dilute ς_R ≤ 1).
  - So all replays together add at most one step's evidence clock per seat order, divided by ω.
  - Each record writes in both seat orders, so a row receives at most two such shares per step.
- **The ceiling on certainty** (CCEE1 EE1-m2): with r_min > 0, Λ ≤ Λ₀ + (2π_max + 2/ω_min)/(1 − e^{−r_min Δt}).
  - π_max = ς_max/ω_min, with ς_max = 2 at learned, 1 at off, dilute and discount, and n at keep.
  - The 2 is the two seats.
  - The second term is replay, at most one evidence clock per seat order.
  - At r_min = 0 there is no ceiling; that is the operator's `certainty_bounds`.
- **A gap is one step.** With replay off, a gap of Δt equals n substeps of Δt/n at held rates, in S and C (T12). With replay on, replay over a gap is defined as a function of the clock's Δt alone, and the harness never splits a gap (T34).

### Nestings, exact by flags (each pinned by a unit test)

| Arm | Flags | What it is |
|---|---|---|
| **EE1** | `store = off`, `hold` not drawn, D172 (c_w ≡ c) | EE1's step, bit for bit (T27), with EE1's defects repaired |
| **GDN-λ** | `second = size`, `tau = inf`, `r_zeta = 0` | Gated DeltaNet with gain β/‖k‖∞ on targets Y − W₀k |
| **GDN-γ** | `second = size`, `tau = zero` | S ≡ 0; M − W₀ decays at γ and takes the delta write |
| **GDN-κ** | `second = cert`, `cert_line = off` | two-seat normalised LMS diagonally preconditioned by Λ₀; with one seat and Λ₀ = λI, **Longhorn's eq. 6** (CCEE1 EE1-m4) |
| **two-rate** | `second = size`, `tau = inf`, r_ζ learned | Smith–Ghazizadeh–Shadmehr per association, exact over Δt |
| **EB1** | `reach = 1`, `rows = self` | one bin, self rows (P = 65) |
| **EC6** | `second = cert`, `cov_form = meanfield`, ς ≡ 1, `evidence_clock = per_frame` | ED1's old setting C |
| **X3 B2 per association** | `second = cert`, `write_form = slot` | the evidence-counted conjugate slot step |
| **ED4's map; EE3's map** | `second = size`, `tau = zero`, `write_form = slot`, `maps = two`, `hold` | EE3's line (3) with the repaired keep (row-level, top-n, recall with held constants) |
| **EE2 A2 (store off)** | `second = cert`, `store = off` | EE1's setting C (T27) |
| **EE2 A0 (J-C)** | `second = cert`, `store = on`, `gain = joint` | EE2 with EE1's modules |
| **EE2 A4** | `replay_evidence = mean_only` | replays move means; line (2C) receives only the late writers |
| **EE2 A4′** | `replay_evidence = full` (d ≡ 1, ς_R ≡ 1) | the naive join, no guard |
| **EE2 A1 / A1′** | `store = on`, Π ≡ 0 (map at W₀, Λ₀); A1′ also drops c's map-dependent inputs and trains in parallel | the store alone (EB2's claim) |
| **EE2 A8** | `second = size`, `store = on` | size with the store |
| **`gain = scalar`** | G = Π/(1 + tr(ΠB)) | CCED1's (3′), EE2's fallback |

---

## In words

- She keeps one map from "the lived context now" to "what each of us does in each of seven windows of the next minute". It is written late: each window, once lived, corrects the map along the key of the moment whose future it was. Read with the present key, it is a forecast of both people. In the certainty setting it also gives how sure that forecast is.
- **What lasts is decided in one of two ways, in the same memory.**
  - **Size:** a correction is split between a part that fades and an excess that lasts.
  - **Certainty:** each association carries its precision, rises only as far as an observation confirms it, and a firm association moves little and keeps its content longer.
- **How a write lands is also decided in one of two ways:** correct the recall (delta), or move each touched slot toward what came (slot).
- **Three further flags, on the same lines.**
  - **The store** keeps the lived moments themselves. A learned query re-writes a few of them into the map, as further observations in the same Kalman step, and the read lets those moments compete with the map.
  - **The hold side** lets the operator keep an entry whole: no later write moves it and no clock fades it.
  - **The write context** lets the operator decide that his face may not set how much a moment counts, or where it is filed.
- Nothing names a slot, a future that matters, a lifetime, a situation or a feeling.

---

## 1. The frozen layout, and what changes

EE1 §1 is kept verbatim: rows, channels, groups, bins and widths, K, sparsemax keys from stored logits, the pooled closing rule with C_max = 4, the precomputed closing schedule and `lived` targets, G_τ and the H1 path. Two engineering changes follow.

### 1.1 One ring interface: fixed blocks, written out of place (CCEE2 H3)

- **The ring is a list of fixed blocks.** One block per chunk, [B, L, 2, K] bf16 logits (×2 under a strict K4 reading), preallocated.
  - Step i of a chunk writes position i of the current block out of place (`torch.where` on one position), as EE1's ring did at i mod R.
  - Earlier blocks are detached and held **by reference**. A checkpoint boundary holds references plus one version of the current block (≈ 20 MB at B = 64), never a concatenated copy.
  - No tensor grows by concatenation inside a chunk.
- **Global record index i ↦ (block, offset).** The schedule emits global indices. `gather` reads across blocks.
- **Store off:** blocks older than 64 s (the closing horizon) are dropped at chunk boundaries. With L = 600 this is the current and at most two earlier blocks. This is EE1's 64-s ring in a different container, and T27 pins it.
- **Store on:** blocks are kept while any of their records is alive. At each chunk boundary, outside autograd, kept records from old blocks are compacted into a kept block, and dead blocks are dropped.
  - Within a chunk, "alive" is a mask, so the store may briefly hold up to one chunk more than `ring_seconds`. That is stated, harmless, and logged.
- **Live:** the same blocks (600 steps each). The store's blocks persist across sessions under `store_persistence`.
- **EE3's reader can use this ring directly** (CCEE2 EE3-minor 1, 2).

### 1.2 Store fields (ED1 §1.8's permitted additions)

| Field | Shape per record | Type | Notes |
|---|---|---|---|
| write-key logits | 2 × 128 (× 2 under a strict reading) | bf16 | ℓ, and ℓ_w |
| time, Δt, frame and interaction index, validity bit | 5 | f64 (iterator only), fp32 | outside the step |
| birth surprise ε_j | 130 | fp16 | from x, or from x_w under a strict reading |
| partner tag | 1 | int16 | |
| episode key cache k̃, Γ | 2 × (32 + 32) | fp16 | recomputed when θ changes |

The recorded live channels that `lived` reads stay session-resident, and frames that no alive record points into are pruned (EE2 §2.2).

### 1.3 Semantics pinned (CCEE2 EE1-minor 6)

- **A window cut at an interaction's end is dropped, not flushed.** The last minute of every interaction never writes its far bins. T17 covers it.
- **`write_steps = events` masks records, not steps.** A validity bit on the record, set by the event iterator, makes the schedule list only moments that were events. A non-event moment is then never written because an event happened to close its bin.

---

## 2. Code-base structure

### 2.1 Modules

```
mapfamily/
  layout.py        Layout: edges, widths, channels and groups, P, row groups, rowexp (14 -> rows), G_tau, seat order, her/his row masks
  ring.py          Blocks: fixed blocks written out of place; gather by global index; drop/compact at chunk boundaries (no grad)
  schedule.py      Scheduler (no grad): closing schedule per chunk (pos, w, dT, head) over Blocks; capacity check; backlog;
                   the live step-by-step variant (the same code, one step at a time; T24)
  lived.py         Lived: prefix sums (training) and trailing sums (live); pooled (Y, m) with the 0/0 guard; clip; ϑ_N source argument
  keys.py          sparsemax, softmax, relu_l2; temperature
  context.py       build_x (556) and build_xw (K4 masks, write key, zeroed kappa-bar); LN + MLP (556 -> 576 -> 512); heads;
                   one call per context, shared weights
  singular.py      ς: off | learned | dilute(l) | discount(l) | keep(kappa, n, criterion); override semantics; rsqrt forms; S and C
  writers.py       late writers from the schedule; replay writers (store on); stacking to A [B,7,J,K], y, m [B,nm,J,2,7,65]
  hold.py          the held mask H (level, top-n_k per row; no state); masked addresses; keep_vs_drain
  second/size.py   forget_S (exact 2x2 step, phi1, held entries at 1), gain_S (+ normalisation), write_S (delta | slot)
  second/cert.py   forget_C, evidence (late, replay), cert_write: kalman2 (closed form, det >= 1, hand-written backward),
                   kalman_joint (J x J Cholesky), scalar_gain; slot_C; slot_surprise (E); var_read (per write form)
  store/scores.py  episode keys and precisions from stored logits; standing; replay and read scores (no-grad scan, top-k, regrad)
  store/read.py    block_mix: the map item + top-64 settled + top-64 filling per seat; second moments; kappa-bar; k4_reading masks
  core.py          MapCore(Entrant): ef1_step (pure); chunk forward with checkpointing every 25 steps; reads; H1 outputs; logs()
  config.py        Flags (arms; one value per run) and OperatorRows (sampled per stream; u in R^29)
  recipe.py        operator-row draws (harness v5's table), curriculum, optimiser, gate checks, run plan, triggers
  tests/           T1-T38 (§2.7)
```

`MapCore` implements EB6 §5.5: `init_state(B)`, `forward(e, e_w, x, mbits, kappa, dt, reset, S, sched) → (r, S)`, `extra_loss()`, `logs()`, and it returns (mu_lin, var_lin) to the H1 hook. **Additions to EB6's interface:** `sched` (EE1's), and `e_w`, his E_in with the covered groups absent, which the harness computes only on strict-reading streams.

### 2.2 Flags: arms the comparison chooses (one value per run), each with its code path

| Flag | Values (default first) | Code path | What it selects |
|---|---|---|---|
| `second` | `size` \| `cert` | second/size.py, second/cert.py | S or Λ |
| `write_form` | `delta` \| `slot` | `write_S`, `cert_write` / `slot_C` | the recall error, or each slot's own error |
| `cert_line` | on \| off | `cert_write` returns (M, Λ₀) | GDN-κ |
| `tau` | static \| `inf` \| `zero` | `clamp` bounds | S's threshold; GDN-λ / two-rate, GDN-γ |
| `r_zeta` | learned \| 0 | `forget_S` | consolidation |
| `beta_norm` | `khat` \| `plain` | `write_S` | the gain over the key's largest entry |
| `reach`, `rows` | (7, both) \| (1, self) | layout | the EB1 arm |
| `row_channels` | 65 \| 68 | layout | 68 adds `head_xyz` |
| `key_map` | sparsemax \| softmax \| relu_l2 | keys.py | the dense-key arm |
| `closing` | pool \| split | writers.py (J ≤ 2C_max late writers), `kalman_joint` | each closing moment its own writer |
| `gap_rates` | last \| static | `rates` | rates over a gap |
| `cov_form` | moment \| meanfield | `cert_write` | (2C), or Λ̄ + Σ_i diag(π^i)(A^i ⊙ A^i) |
| `evidence_clock` | phi \| learned \| per_frame | `evidence` | φ_h; 1 − e^{−ΔT softplus(a_g)}; ΔT/0.1 |
| `t_weight` | predictive \| vb1 | singular.py | the score weight at learned, or one VB iteration (CCED1's γ̄) |
| `robust` | both \| certainty | `cert_write` | ς in mean and certainty, or in certainty only |
| `read_corr` | **auto** \| lived \| none \| div | `var_read` | auto = lived for delta, none for slot (CCEE1 EE1-S1) |
| `slot_var` | linear \| mixture | `var_read` | the slot form's read variance Σ_j k_jV_j + Σ_j k_j(M_j − μ)² (CCEE1 EE1-m3) |
| `surprise_feed` | on \| off | `forget_C`, `evidence` | w_g E and v_g ē |
| `maps` | one \| two | leading n_m axis; m masks other-seat writers | one map, or one per seat (now coded; CCEE2 EE1-minor 5, EE3-minor 3) |
| `alpha_s` | 0 \| 1 | loss | the state read's own likelihood |
| `his_seat_loss` | 0 \| 1 | loss | λ_• |
| `write_steps` | all \| events | record validity bit (§1.3) | J-E, EE4's A8 |
| `store` | off \| on | writers.py, store/ | EE2's store, replay and episodic read |
| `gain` (store on) | joint \| scalar | `kalman_joint`, `scalar_gain` | EE2's fallback |
| `replay_evidence` | drift \| mean_only \| full | `evidence`, `cert_write` | A0, A4, A4′ |
| `replay_conf` | learned \| off | singular.py | ς_R's ν_R; `off`: ς_R ≡ 1 at every level (R-off) |
| `store_reader` | map \| recurrent \| attention | core.py | A0; A1 (Π ≡ 0); A1′ (Π ≡ 0, parallel) |
| `replays` | 4 \| 2 | writers.py | R; R = 2 is the speed arm (CCEE2 EE2-minor 1) |

**Pruned: no code path in this file; moved to the second wave** (CCEE2 EE1-minor 5): `delay_source = trace`; `key_map = topk` (K = 1,024 changes every shape); `forget_form = kdn_drift`; `cert_scope = slot`; `context_clock`; `tau = context`; EE2's `key_source = stream` (`regrad`) and `map_items = columns`. Each returns with its code if a second-wave slot takes it.

**Not flags:** the hold side, the keep criterion and the write context are reached through operator rows (§2.3). Choosing them by loss would decide what "kept" or a K4 reading means. They are coded in every run and drawn per stream.

### 2.3 Operator rows (configurations; sampled per stream where trainable, given to c as u ∈ ℝ^{29})

u = [
- s^∘ (1); s^• for face, head, voice, words (4);
- K4 reading one-hot {D172, (i), (ii), (iii)} (4); the (i) sub-bits "recall masked" and "rates masked" (2); scope one-hot (3); `k4_words_input` (1);
- 1/ℓ (1); the learned bit (1); the discount bit (1);
- keep: 1/κ_k (1), log n (1), log n_k (1), log N_keep (1), criterion bit (1), hold bit (1), ages bit (1);
- the r_min code (1);
- store: `ring_seconds` code (1), ψ (1), `gap_replay` bit (1)
].

Every code is 0 when its row is unset. §8 gives each row, its meaning and its training range. **None has a value chosen here.**

### 2.4 Tensors

**State per stream** (carried across steps, chunks, interactions and, live, days)

| Tensor | Shape | Type | Numbers |
|---|---|---|---|
| M | [n_m, 2, 7, 65, 128] | fp32 | 116,480 × n_m |
| Z (S or Λ) | [n_m, 2, 7, 65, 128] | fp32 | 116,480 × n_m |
| ring blocks, store off | ≤ 3 × [600, 2, 128] (× 2 strict) | bf16 | ≤ 460,800 |
| k_{t−1}, k_{w,t−1} | [2, 128] × 2 | fp32 | 512 |
| E (C) | [14, 128] | fp32 | 1,792 |
| κ̄_{t−1} | [2, 56] | fp32 | 112 |
| rates for the next step | S: [3, 2, 7, 65]; C: [14] + [128] | fp32 | 2,730 or 142 |
| store (on) | records ≈ 0.8 kB each; key cache; recorded channels | | ≈ 50 MB per lived hour (EE2 §2.2) |

Store off: about 0.7 M numbers (≈ 2 MB) per stream at n_m = 1, mostly ring blocks. That is within 1 MB of EE1, and it does not grow with the life lived.

**Per step (B streams; both seats in one pass)**

| Tensor | Shape |
|---|---|
| e, e_w (harness E_in; e_w only on strict streams) | [B, 2, 128] each |
| κ continuous part | [B, 6] |
| u, dt, gap, reset | [B, 29], [B], [B], [B] |
| schedule slice | pos, w [B, 7, 4]; dT [B, 7]; Y, m [B, 2, 2, 7, 65]; head [B] |
| pooled late keys | [B, 7, 2, K] |
| writers: A; y, m; inn | [B, 7, J, K]; [B, n_m, J, 2, 7, 65]; same |
| held mask ℍ | [B, n_m, 2, 7, 65, K] bool (only when drawn) |
| x, x_w; c, c_w | [B, 2, 556]; [B, 2, 512] |
| pair products (C, J > 2) | [B, 7, J², K] (no [P, J, K] tensor is formed) |
| read r | [B, 2, 864] (3 × 7 × 16 + 16 + 512) → harness W_z |
| mu_lin, var_lin | [B, 2, 2, 7, 69] before G_τ |

### 2.5 Forward pass (28 lines; both settings, both write forms, every flag)

```python
# B streams; seats s=0 her, 1 him; nm maps; rows (o,h,c): 2 x 7 x 65; K=128 slots; J writers per bin (2 late; +2R replays)
def ef1_step(inp, sch, st, W, cfg):                                    # pure function of (inputs, schedule slice, state)
    st = tree_where(inp.reset, W.init_state(), st)                     # per-stream reset (EB6 §5.5)
    M, Z, ring, kp, kw, E, rt, kb = st                                 # M,Z [B,nm,2,7,65,K]; ring: Blocks; kp,kw [B,2,K]; kb [B,2,56]
    u = inp.u; Tg = cfg.absence_clock(inp.dt, inp.gap, u)              # [B] Δt the decays see (own.time)
    H = W.hold(M, u)                                                   # [B,nm,2,7,65,K] held: |M-W0| >= κ_k, top n_k per row; None if off
    Mb, Zb = W.forget(M, Z, Tg, rt, inp.gap, H, E, cfg, u)             # S: exact 2x2; C: stabilised; held entries factor 1
    lg = ring.gather(sch.pos)                                          # [B,7,4,2,K] (x2 under a strict reading: read and write logits)
    Kl = einsum('bhc,bhcsj->bhsj', sch.w, sparsemax(lg.write / W.T))   # pooled late write keys [B,7,2,K]; 0 where nothing closed
    x = W.build_x(inp, Mb, Zb, Kl, sch, kp, kb, u)                     # [B,2,556] read context input
    hd = W.heads(W.mlp(LN(x)))                                         # c and every head
    hw = W.heads(W.mlp(LN(W.build_xw(inp, Mb, Zb, lg, sch, kw, u)))) if cfg.strict(u) else hd   # write context, same weights
    A, y, m, rp = W.writers(Kl, sch, ring, hw, Tg, inp.gap, cfg, u)     # A [B,7,J,K]; y,m [B,nm,J,2,7,65]; rp: χ, φ^R, g, record ids
    inn = y - einsum('bnohck,bhik->bniohc', Mb, A)                     # recall innovation per writer; held entries as constants
    if cfg.second == 'size':                                           # (also GDN-λ/γ, two-rate, ED4/EE3 map, A8)
        beta = W.gain_S(hw, sch.dT, inn, rp, cfg, u)                   # gain × share × ς (keep: 1-(1-β)^n), then / max(1, Σ_i β)
        U = W.write_S(beta * m, inn, Mb, y, A, H, cfg.write_form)      # delta: Σ_i diag(βmδ) Â_i ; slot: Σ_i (βm Â_i) ⊙ (y_i 1ᵀ − M̄)
        M1, Z1 = Mb + U, clamp(Zb + U, -W.tau, W.tau)                  # (1S), (2S)
    else:                                                              # (also GDN-κ, EC6, X3 B2, A0, A4, A4′)
        pi, e2 = W.evidence(m, sch.dT, hw, inn, Zb, A, H, E, rp, cfg, u)   # late m·φ·ς/ω; replay m·β^R·χ·φ^R·ς_R·d·g/ω
        M1, Z1 = W.cert_write(Mb, Zb, A, H, inn, y, pi, cfg)           # (1C),(2C) for any J, or the slot forms
        E = W.slot_surprise(e2[:, :, :2], m[:, :, :2], A[:, :, :2])    # [B,14,K] late writers only (not a recurrence)
    k, q = sparsemax(hd.l / W.T), sparsemax((hd.q + cfg.need(u) @ W.Gn.T) / W.T)          # read key, query [B,2,K]
    o, v, rho2, kb = W.read(M1, Z1, k, ring, hd, inp, cfg, u)          # (3): map item (+ episodes when the store is on)
    r = cat(W.Pi[0](o), W.Pi[1](rho2), W.Pi[2](W.mread(M1, q)), W.Pk(kb), hd.c, -1)          # [B,2,864] -> W_z, VIB, D
    ring = ring.write(sch.head, hd.l, hw.l, eps=W.eps(inn, m, x, cfg), tag=u.partner)       # out of place in the current block
    st1 = (M1, Z1, ring, k, sparsemax(hw.l / W.T), E, W.rates(hd, E, cfg, u), kb)          # rates from c ((i), (ii)); from c_w in (iii)
    return (r, W.L(o), (W.L * W.L)(v)), st1                            # H1 path: mean and variance per bin
```

**The helpers** (each one where-list item, written out so the code is complete; shapes asserted in T30):

```python
def hold(M, u, W):                                                     # ℍ: no state of its own
    if not W.hold_drawn(u): return None
    d = (M - W.W0).abs(); nk = W.n_k(u)                                # [B,nm,2,7,65,K]; [B] in {1,4,16}
    kth = d.topk(16, -1).values.gather(-1, bcl(nk - 1, d))             # each row's n_k-th largest deviation
    return (d >= bcl(W.kappa_k(u), d)) & (d >= kth)                    # at most n_k per row (ties logged)

def forget(M, Z, Tg, rt, gap, H, E, cfg, u, W):
    T = Tg.view(-1, 1, 1, 1, 1, 1); f = exp(-cfg.drain(u).view(-1, 1, 1, 1, 1, 1) * gap.view(-1, 1, 1, 1, 1, 1) * W.drain_rows * T)
    if cfg.second == 'size':                                           # rt.g, rt.rho, rt.z: [B,nm,2,7,65] -> [...,1]
        g = exp(-T * rt.g[..., None]); sg = g * exp(-T * rt.rho[..., None]); chi = g * rt.z[..., None] * T * phi1(T * rt.rho[..., None])
        Mb, Zb = W.W0 + f * (g * (M - W.W0 - Z) + (sg + chi) * Z), f * sg * Z
    else:                                                              # rt.row [B,14]; W.w [14]; E [B,14,K]; rt.slot [B,K]
        r = W.r_min(u).view(-1, 1, 1, 1, 1, 1) + softplus(W.rowexp(rt.row[..., None] + W.w[:, None] * E) + rt.slot[:, None, None, None, None] + W.b_rho)
        rho = exp(-T * r) * f; Zb = rho * Z + (1 - rho) * W.L0; Mb = W.W0 + rho * Z / Zb * (M - W.W0)
    if H is None: return Mb, Zb
    Hk = H & ~W.drain_reaches_kept(u, gap)                             # keep_vs_drain: live only
    return where(Hk, M, Mb), where(Hk, Z, Zb)                          # held entries: factor 1

def gain_S(hw, dT, inn, rp, cfg, u, W):                                # β per writer and row [B,nm,J,2,7,65]
    late = (1 - exp(-bcl(dT) * softplus(W.rowexp(hw.rho)))) * softmax(W.rowexp(hw.pi), 1)   # seats share Σ_r ≤ 1
    b = cat(late, W.replay_gain_S(hw, rp, inn)) if cfg.store else late
    b = W.sing.S(b, inn, cfg, u)                                       # off; dilute ℓ·rsqrt(max(δ², ℓ²)); keep 1-(1-β)^n beyond κ_k
    return b / b.sum(2, keepdim=True).clamp_min(1)                     # Σ_i β_i ≤ 1 per row and map (no reflection, hull)

def write_S(gm, inn, Mb, y, A, H, form):                               # gm = β·m [B,nm,J,2,7,65]
    Ah = A / A.amax(-1, keepdim=True).clamp_min(1e-12)                 # Â before masking [B,7,J,K]
    if form == 'delta': U = einsum('bniohc,bhik->bnohck', gm * inn, Ah)
    else: U = einsum('bniohc,bhik->bnohck', gm * y, Ah) - Mb * einsum('bniohc,bhik->bnohck', gm, Ah)
    return U if H is None else U * ~H                                  # masked address: held entries never written

def evidence(m, dT, hw, inn, Lb, A, H, E, rp, cfg, u, W):              # setting C; m already carries the write factors (once)
    Sb = (1 / Lb) if H is None else (~H) / Lb                          # Σ̄ with zero prior variance on held entries
    b = einsum('bnohck,bhik->bniohc', Sb, A * A)                       # aᵀ diag(Σ̄) a per writer
    eb = 0 if cfg.strict(u) else einsum('bhik,bgk->bigh', A[:, :, :2], E.view(-1, 2, 7, E.shape[-1]).flatten(1, 2))  # ē (off under strict)
    om = softplus(W.rowexp(hw.om) + W.v * W.rowexp_ij(eb) + W.b_om).clamp_min(cfg.om_min(u))   # ω [B,nm,J,2,7,65]
    e2 = inn ** 2 / (b + om); phi = (bcl(dT) / W.wbin).clamp(max=1)
    pi = m * phi * W.sing.C(e2, cfg, u) / om                           # late writers; ς: off|learned|dilute|discount|keep
    if cfg.store: pi = cat(pi[:, :, :2], W.replay_pi(m, e2, om, hw, rp, cfg, u), 2)   # β^R χ φ^R ς_R d g / ω (d with ν_d >= 1)
    return pi, e2

def cert_write(Mb, Lb, A, H, inn, y, pi, cfg, W):                      # (1C),(2C) for J writers; held entries as constants
    if cfg.write_form == 'slot': return slot_C(Mb, Lb, A, H, y, pi)
    if not cfg.cert_line: return Mb + W.lms(Mb, A, inn, pi), W.L0      # GDN-κ
    Sb = (1 / Lb) if H is None else (~H) / Lb
    PA = einsum('bhik,bhjk->bhijk', A, A).flatten(2, 3)                # [B,7,J*J,K] pair products
    Bp = einsum('bnohck,bhqk->bnohcq', Sb, PA).unflatten(-1, A.shape[2:3] * 2)   # B per row [B,nm,2,7,65,J,J]
    G = kalman2(Bp, pi) if A.shape[2] == 2 else (scalar_gain if cfg.gain == 'scalar' else kalman_joint)(Bp, pi)
    z = (G @ inn.movedim(2, -1)[..., None])[..., 0]                    # [B,nm,2,7,65,J]
    M = Mb + Sb * einsum('bnohci,bhik->bnohck', z, A)
    q = einsum('bnohcq,bhqk->bnohck', G.flatten(-2), PA)               # diag(Aᵀ G A) per row
    return M, Lb / (1 - Sb * q).clamp_min(1e-6)                        # clamp numerical; its share logged

def kalman2(Bp, pi):                                                   # G = Π(I + BΠ)^-1, closed form; hand-written backward (T23)
    B00, B01, B11 = Bp[..., 0, 0], Bp[..., 0, 1], Bp[..., 1, 1]; p0, p1 = pi.movedim(2, -1).unbind(-1)
    det = 1 + B00 * p0 + B11 * p1 + p0 * p1 * (B00 * B11 - B01 * B01).clamp_min(0)          # >= 1 in floating point
    G01 = -p0 * p1 * B01 / det
    return stack2x2(p0 * (1 + B11 * p1) / det, G01, G01, p1 * (1 + B00 * p0) / det)

def kalman_joint(Bp, pi):                                              # J > 2: Cholesky of I + Π½ B Π½ (eigenvalues >= 1)
    s = pi.movedim(2, -1).sqrt(); C = eye(Bp.shape[-1]) + s[..., :, None] * Bp * s[..., None, :]
    return s[..., :, None] * cholesky_inverse(cholesky(C)) * s[..., None, :]

def slot_C(Mb, Lb, A, H, y, pi):                                       # (1C/slot),(2C/slot): X3 B2 per association
    a = pi.movedim(2, -1)[..., None] * A.permute(0, 1, 2, 3)[:, None, None, :, None]          # [B,nm,2,7,65,J,K]... (shape asserted)
    a = a if H is None else a * ~H[..., None, :]                       # Ǎ: held entries take no evidence
    L = Lb + a.sum(-2)
    return Mb + (a * (y.movedim(2, -1)[..., None] - Mb[..., None, :])).sum(-2) / L, L

def var_read(L, k, cfg, W):                                            # V(k)(k⊙k): correction by write form (CCEE1 EE1-S1)
    if cfg.read_corr_eff == 'none': return einsum('bnohcj,bsj->bsohc', 1 / L[:, W.map_of_seat], k * k)
    ne = ((k * k).sum(-1) ** 2 / (k ** 4).sum(-1).clamp_min(1e-12))[:, :, None, None, None, None]
    Lr = W.L0 + ne ** W.rowexp(sigmoid(W.b_psi)) * (L[:, W.map_of_seat] - W.L0).clamp_min(0)
    return einsum('bsohcj,bsj->bsohc', 1 / Lr, k * k)
```

**Notes on the pass.**
- **`writers`.**
  - Late writers come from the schedule. A is Kl moved to [B, 7, 2, K]. y and m are sch.Y and sch.m × the write factors, made once, with m set to 0 on the other seat's map under `maps = two`.
  - With the store on, replay scores are computed over the alive records without gradient (her write context's query q̂^ρ). The top R are selected and their scores recomputed with gradient. χ is their softmax.
  - Record keys are sparsemax(ℓ^r_j/T) in both seat orders, broadcast over bins and zeroed on bins the record has not lived. y and m for replays come from `lived` at the records' frame indices. rp carries χ, φ^R and g_t.
  - Records closing a bin at this step are excluded from replay.
- **`read`.**
  - Item 0 is M1 k per seat on its own map (n_m = 2: seat s reads map s), with Σ̂_0 = `var_read` in C and 0 in S.
  - With the store on, `store/read.py` mixes the map item with the top-64 settled and top-64 filling records per block.
  - It returns o, v, ϱ (S: S k; C: v) and κ̄.
  - `k4_reading` masks his rows of stored values only in the labelled "(i) with recall masked" sub-setting and under (ii-a).
- **`build_x`:** EE1's x (e, e flipped, the bin-0 innovation × m (CCEE2 EE1-minor 7), the prior read at k_{t−1}, 14 summaries, κ, the role bit), plus u (29) and κ̄_{t−1} (56).
- **`build_xw`** is the same with his covered groups removed (§ where-list). It uses e_w, the write logits in `lg`, k_{w,t−1}, and κ̄ = 0.
- **`eps`:** ε_j is the bin-0 innovation of both people normalised by the static noise (EE1's x normalisation). It is taken from x_w under a strict reading.
- **`W.sing`:** ς for S and C, and ς_R with ν_R. The order is keep, then the drawn level. The square root is never taken at 0.
- **`kalman2`** has a hand-written backward (`torch.autograd.Function`) that saves M̄, Λ̄, A, π and δ and recomputes B, G and q (EE1). `kalman_joint` uses autograd through `cholesky` (J ≤ 10). Both are gradient-checked (T23).

### 2.6 Initial state and initialisation

- **Initial state** (and at a reset): M = W₀; S = 0 or Λ = Λ₀; empty blocks; k, k_w = 0; E = 0; κ̄ = 0; rates from the biases; an empty store.
- **Setting S:** as EE1 (r_γ ≈ 1/1 h; r_λ − r_γ ≈ 1/max(2 s, e_{h+1}); r_ζ ≈ 1/10 min; the gain rate ≈ 1/max(1 s, e_{h+1}); τ from a 1,000-step pre-run at the 70th percentile of |σS + U|; τ_max = 1 SD).
- **Setting C:** slot forgetting rates log-spaced over lifetimes of 1–60 s; Λ₀ = 1; ω ≈ 1; ν_g = 8; **ψ: 0.95 in delta, 0 (not used) in slot**; w_g = v_g = 0.
- **Store:** EE2's (ν_R = ν; ν_d = 1 + softplus(b_νd) at about 2; β^R = 0.5; ζ_b = ½; b^M so that a newly lived record starts 3 logits below the map item; record lifetimes 10 s–10 h; Γ and γ floors 0.1, ceilings 10). The gap factor g starts at sigmoid(0) = ½ for any gap length.
- **Shared:** T for about 8 slots in support (delta) or about 2 (slot); W₀ at the population's mean future per bin plus small noise per column; L at the identity on matched channels.

### 2.7 Unit tests (code tests, not experiments; nothing trains until all pass)

Tolerances are fp64 unless stated. **T1–T22 are EE1's,** kept: GDN-λ, GDN-γ, two-rate, GDN-κ, `kalman2` against a brute-force posterior, EC6, EB1, slot = delta for one-hot keys, ED4's map and its hull, X3 B2 and evidence conservation, no reflection, gap = substeps, finiteness at reset and after gaps, checkpointed = plain, the schedule, ring capacity, the leak test, the read correction, ς bounds, φ per lived second, seat swap, ring gradient across chunks.
- T15 is restated as "≤ 3 closings per bin and step under jitter, ≤ C_max always" (CCEE2 EE1-minor 3).
- T9 and T11 now include keep levels (T25).
- T18 runs in the delta form only. Its slot counterpart is T35.

New tests:

| # | Test | Pins |
|---|---|---|
| T23 | `torch.autograd.gradcheck` of `kalman2`'s hand-written backward and of `kalman_joint` (fp64; π = 0; empty seats; J ∈ {2, 6, 10}) | the backward (CCEE2) |
| T24 | **live = training schedule:** the live step-by-step scheduler and trailing sums, run over a cached stream with jitter, gaps and interaction ends, reproduce the precomputed (pos, w, dT, Y, m, head) bit for bit | live parity of the late write (CCEE2) |
| T25 | keep at every level in both seats and with replays: Σ_i β^i ≤ 1; T11's eigenvalues in [0, 1]; T9's hull | seat normalisation (CCEE1 EE1-m1; CCEE2 EE1-S1) |
| T26 | `kalman2` in fp32 with k^∘ = k^•, π up to 10⁶, ω at 10⁻⁶: det ≥ 1, outputs finite, Λ ≥ Λ̄ | det form (CCEE2 EE1-minor 4) |
| T27 | **store-off identity:** `store = on` with an emptied store (R = 0, 𝓡 = ∅, κ̄ = 0) equals `store = off` bit for bit, outputs, state and gradients over 600 steps with gaps and jitter; `store = off` with D172 and no hold equals a frozen copy of EE1's reference step (with EE1's repairs) | EE2's A2 ≡ setting C (CCEE1, CCEE2, CCEE3 EE2-S1) |
| T28 | `kalman_joint` against a brute-force posterior (mean and marginal precision; J ≤ 10; random zero evidence); equal to `kalman2` at J = 2 | one write function for any J |
| T29 | hold: (a) C equals the exact posterior with held entries as constants; (b) S delta: symmetric Jacobian on the unheld subspace with eigenvalues in [0, 1]; (c) slot hull with hold; (d) held entries unchanged by any write and decay under `keep_vs_drain = exempt`; (e) at most n_k held per row | EE3's keep, repaired (CCEE1 EE3-S1) |
| T30 | a shape assert in every helper at B ∈ {1, 3}, n_m ∈ {1, 2}, J ∈ {2, 10} (no silent broadcast) | CCEE2 EE1-minor 1 |
| T31 | K4 row compliance: (i) every weight head (gains, seat shares, ω, β^R, χ, standing) invariant to his covered inputs, and the lasting state invariant to his covered targets; (ii) and (iii) the lasting state invariant to his covered inputs; under D172, c_w ≡ c bitwise | the write context (CCEE2 H5; CCEE3 §7) |
| T32 | one dilute function: at 8, 4 and 2 the influence |z|ς is monotone and ≤ ℓ; at off ς ≡ 1 for every b_ν; at learned ς < 2; beyond κ_k, ς = n whatever the lower level; `discount` peaks near ℓ | override; one function (CCEE1 EE6-S1) |
| T33 | replay cap: ς_R · d < 1 for every ν_R > 1, ν_d ≥ 1; Σ_replays β^R χ φ^R ≤ φ^R per row and seat order | floored cap (CCEE1 EE2-m1) |
| T34 | a gap with replay on is one step whose output depends on the clock's Δt and the state only; with replay off, T12 holds | replay over absence (CCEE1 EE2-m2) |
| T35 | C/slot with `read_corr = auto`: the plain read equals the exact along-key variance under a recurring spread key (s = 2, 4, 8) and at birth | slot read (CCEE1 EE1-S1) |
| T36 | `maps = two`: each map written only by its seat's writers; T21 per map | coded maps (CCEE2) |
| T37 | blocks: a checkpoint recompute gives identical blocks and store; no block is copied per boundary; eviction at a chunk boundary equals the alive mask | ring interface (CCEE2 H3) |
| T38 | the bin-0 innovation in x is 0 where presence is 0 | CCEE2 EE1-minor 7 |


---

## 3. Shapes, parameters and cost

### 3.1 Parameters (n_m = 1; under `maps = two`, W₀ and Λ₀ stay shared and the state doubles)

| Block | S | C | Notes |
|---|---|---|---|
| MLP 556 → 576 → 512 (+ LN) | 616,000 | 616,000 | EE1's 482 inputs plus u (18 more codes) and κ̄ (56) |
| key and query heads (512 → 128, ×2), need G_n | 132,000 | 132,000 | |
| row-group heads (14 each): S γ, λ, ζ, ρ, π (5); C row-forget, ω, ν (3) | 36,000 | 22,000 | biases per row |
| slot-forget head 512 → 128 (C) | — | 66,000 | |
| W₀ (P × K) | 116,480 | 116,480 | |
| Λ₀ (row ⊕ slot, log) or τ factors | 1,040 | 1,040 | |
| readout projections Π₀, Π₁, Π₂ (7 × 16 each per block), P_κ (56 → 16), L, G_n | 62,000 | 62,000 | |
| static per-row biases, w_g, v_g, ψ, g (a_g, b_g) | 3,000 | 3,000 | |
| **Total, store off** | **≈ 0.97 M** | **≈ 1.02 M** | EE1: S 0.93 M, C 0.98 M |
| store (W_e, W_Γ, standing, W_ρ, β^R, ν_R, ν_d, ζ_b, b^M) | +70,000 | +70,000 | EE2's |
| **Total, store on** | ≈ 1.04 M | **≈ 1.09 M** | EE2: ≈ 1.07 M |

The harness's VIB and decoder are not counted, as in EE1 and EE2.

### 3.2 Cost per frame (live, B = 1, both seats; multiply-adds)

| Item | Store off | Notes |
|---|---|---|
| MLP and heads | ≈ 1.0 M | ×2 seats |
| late write (J = 2) and decay | 1.5–3.5 M | support of the keys; the C slot-forget step dominates |
| read (both seats) | ≈ 0.6 M | |
| hold mask (when drawn) | ≈ 0.12 M | top-16 per row |
| **Total** | **3.6–5.6 M** | EE1's figure; +0.1 M for the hold side |
| strict K4 reading | +1.3 M | the second context pass and its heads |
| store on, one lived hour | 30–42 M | dominated by the no-grad score scan; R = 2 saves ≈ 15 % |

At 10 frames per second this is under 0.06 GFLOP/s with the store off, which is far inside a phone's budget. A one-hour store needs under 0.5 GFLOP/s.

### 3.3 Training memory (B = 64, L = 600, checkpoint every 25 steps)

- S: 9 GB peak.
- C: 10–14 GB.
- A0 (store on): 16–18.5 GB.
- A strict reading adds 1–2 GB.

Every arm fits a 24-GB GPU.

---

## 4. Data and objective, and why it carries the Principles

- **Data:** the Seamless train split as the harness serves it (training/data/README.md): paired streams of two people's face, head and voice features at 10 Hz, interactions grouped per person, with gaps drawn from the harness's gap law (0 with p = 0.1, else log-uniform from 10 s to 1 day).
  - **Chunks:** L = 600 (one minute).
  - **Streams:** B = 64, carried across chunks and interactions, reset per stream at a new life.
  - **Lives:** 4–40 interactions long.
  - **Validation:** the harness's split. No data was opened for this design.
- **Objective:** the harness's loss L_total = negative log-likelihood of both people's futures at H1 across τ ∈ (0, 60] s, plus β_VIB · KL, plus α_s · the state read's own likelihood (arm), plus λ_• · his-seat loss (arm), plus the harness's auxiliary terms. Targets are clipped at ±2ℓ at dilute levels (harness v4). Nothing more.
- **Why this makes her state carry what brief.md's Principles ask** (EE1 §4, unchanged except for the store and the hold side):
  - The only path from a moment long ago to a forecast now is the state: the map, its second state, and the store's records. The loss over 2–60 s horizons after gaps of up to a day pays only for state that keeps what predicts these two people. Nothing else can carry it.
  - **Learned, not derived:** what lasts (rates), how much a moment counts (gains or evidence), where it is filed (keys), and, with the store, which moments are re-lived (replay query) are all heads trained by that loss.
  - **The operator** decides only the rows of §8, through u. It never fixes a learned function to a value it was not trained over.
  - **The hold side** is the operator's, not the loss's. The keep criterion is a statistic of her own forecast, and the loss never sees a "kept" label.

---

## 5. Recipe, gate, budget, decision rules and logs

### 5.1 Training recipe (per run)

- AdamW, lr ∈ {3·10⁻⁴, 1·10⁻³} at the gate, cosine to 10 %; weight decay 0.01 (not on W₀, Λ₀ or the biases); bf16 MLP, fp32 state.
- Gradient clip 1.0.
- 3 epochs for full runs.
- Curriculum: the first 10 % of steps at gaps ≤ 10 min.
- **Operator rows drawn per stream** from harness v5's table (§8), including the ℓ draw (off 0.25, learned 0.15, 8/4/2 at 0.2 each).
- **The K4 phase** is the last 20 % of each run, with equal shares of 0.25 for D172, (i), (ii) and (iii) (CCEE3 EE6-S3). The scope is drawn over the harness's three options.
- **Phase 0:** all tests pass; τ pre-run; a 1,000-step throughput run per arm. 0.3–0.5 GPU-hours.

### 5.2 Gate (one epoch subsample, 1 seed; ≈ 30 map runs plus 9 store runs plus 3 K4 runs)

**Map runs (30):**
- S and C at 2 learning rates each (4);
- S/slot; C/slot (2);
- GDN-λ; GDN-γ; GDN-κ; EB1; two-rate (5);
- `beta_norm = plain`; softmax keys in S and in C (3);
- `gap_rates = static`; `closing = split` in C (2);
- `evidence_clock` per_frame and learned (2);
- `cov_form = meanfield`; ν = ∞ (fixed off-level weight, i.e. `t_weight` dropped); `t_weight = vb1`; `robust = certainty` (4);
- `read_corr` none and div (2);
- `surprise_feed = off`; `maps = two`; `slot_var = mixture` (3);
- the delta form at support 2 (T for about 2 slots; CCEE1 EE3-m1) (1);
- `row_channels = 68`; λ_• = 1 (2).

**Store runs (9):** A0, A1′, A1, A4, A4′, R-off, `gain = scalar`, R = 2, A8.

**K4 gate runs (3):** C with the K4 phase at strict shares; S likewise; A0 likewise. Checks: T31 holds in training, the strict-reading loss at each reading, and the cost of c_w.

**Gate cost:** ≈ 0.18–0.3 GPU-hours per map run and 0.3–0.5 per store run gives **7–12.5 GPU-hours**.

### 5.3 Full runs and budget

| Phase | Runs | GPU-hours |
|---|---|---|
| Phase 0 | tests, τ pre-run, throughput | 0.3–0.5 |
| Gate | §5.2 | 7–12.5 |
| Full runs, 1 seed, 3 epochs | S, C, C/slot, the better of GDN-λ/γ, GDN-κ, EB1, ν = ∞, A0, A4, A1′ (the store arms only if they pass the gate) | 23.2–40.1 |
| K4 phase | inside each run, +5–9 % | 2–3.5 |
| Whole-run K4 bias run on EF1-C | equal shares from step 0 (CCEE3 EE6-S3) | 3.9–6.6 |
| Seeds | S, C, the better GDN, 2 more each; A0, 1 more | 16.3–28.2 |
| Long runs | S and EB1 at L = 1,200; A0 at L = 1,208 with checkpoints every 10 steps (CCEE2 EE2-minor 4) | 7.4–13 |
| Evaluation | every level, every reading, every keep level | 1.5–2.5 |
| **Total** | | **≈ 61–107, central ≈ 82** |

- Per-epoch figures are CCEE2's (H6): S 1.7–3.0, C 2.8–4.7, GDN 1.4–2.4, GDN-κ 2.5–4.2, EB1 0.5–0.8, A0 4.5–8.
- **About 3.5 days on one 24-GB GPU at the centre.**
- The GRU and the general baselines are the harness's and are not booked here.
- **Against the parents:** EE1 alone was 33–57 and EE2 24–41 (28–48 by CCEE2's estimate), so one code base costs less than the two booked apart (57–105), even with the K4 phase, the bias run and the replay speed arm added.
- **EE3's arm**, as ED4/EE3 map, runs inside this code base at eager figures. Its fused kernel is unwritten, so it is booked at 20–35 GPU-hours (CCEE2 EE3-S1) in EF3's budget, not here.

### 5.4 Decision rules (fixed before any run)

1. **A setting counts only if it beats its nesting arm** on the primary metric at horizons of 2–30 s, on interactions k ≥ 2 of a life, by more than both twice the seed SD and the bootstrap half-width (interactions resampled).
   - S against GDN-λ/γ and two-rate.
   - C against GDN-κ.
   - C against S.
   - slot against delta, per setting.
2. **Every level side by side** (harness v4; CCEE3 G1):
   - The primary metric is the per-stream mixture of the log-likelihood on unclipped targets.
   - It is reported at each innovation_bound level (off, learned, 8, 4, 2) and at each keep level (unset, κ_k ∈ {4, 6, 8} × n), for each arm.
   - **No level is the headline.** A rule that holds at some levels and flips sign at another is reported as "level-dependent", with the levels named.
   - "ν = ∞ differs from C" is tested only at learned, since that is the only level where they differ.
3. **slot replaces delta** in a setting only if rule 1 holds at every level. Otherwise both stay, labelled.
4. **The store:**
   - A0 counts if it beats A2 (store off) under rule 1 at every level, and beats A1 and A1′ under the store-loss test (records deleted at mid-life) and under `ring_seconds` = 64.
   - **A4 decides whether replay raises certainty:** if A0 does not beat A4 under rule 1, replays move means only (`replay_evidence = mean_only` becomes the default).
   - R-off follows EE2's rule.
   - R = 2 replaces R = 4 if it loses less than the seed SD.
5. **Across families,** comparisons use the slice every baseline can represent (harness v4): D172, no hold, `partner_drain` unset, store off for the map's non-store baselines. Strict K4 readings and keep levels are compared **within the family only**.
6. **Strict-readings table:** for each reading (D172, (i), (i) with recall masked, (i) with rates masked, (ii-a), (ii-b), (iii)), report the loss on his-covered and her rows separately, with c_w per the §7 ruling (§8.2). A reading whose cost is under the seed SD is reported as "free at this scope".
7. **Logs that decide nothing** (§5.5) are reported, not used to pick an arm.

### 5.5 Logs

Per run and level:
- the share of held entries per row, and the share **held without a keep trigger** (delta form, from overshoot). Above a pre-registered 1 % of held entries, hold is reported as slot-only for that run (CCEE1 EE3-S1);
- Σβ before normalisation (how often the normalisation binds);
- the determinant's clamp share; the (2C) clamp share;
- ψ per row group; n_eff at reads;
- replay: χ entropy, d, ς_R and g_t against log Δt;
- κ̄ and the map item's share per block;
- store size and kept share;
- c_w against c distance under each reading.

---

## 6. Comparison with standard mechanisms

| Mechanism | What it shares with EF1 | What EF1 adds or differs in |
|---|---|---|
| **Attention (Transformer with KV cache)** | the store's read is attention over stored records with a learned standing; the ring of fixed blocks is a KV cache | the map item competes in the same softmax; the cache keeps lived **futures** (Y_j), not keys and values of the past; records are evicted by a learned standing, so memory is bounded and stated; written late, when the future is lived |
| **S4 / Mamba (selective SSMs)** | input-dependent decay of a matrix state (γ, ρ); exact discretisation over Δt (φ₁) | decays toward a learned population W₀; per-entry certainty (C); the write is late, to delayed keys, with targets the stream supplies; the hold side; 7 horizons |
| **Linear attention / DeltaNet / Gated DeltaNet** | (1S) with `tau = zero` and one seat **is** GDN-γ; `tau = inf` is GDN-λ (nested, tested) | two seats with normalised gains; consolidation (S); certainty (C); key-normalised gain; held entries |
| **Longhorn** | (1C)'s mean is Longhorn's eq. 5 with a Λ̄ metric; GDN-κ with one seat is eq. 6 (CCEE1 EE1-m4) | the certainty line (2C) is moment-matched and carried; forgetting toward Λ₀; J writers jointly |
| **Fast weights** | a matrix written by outer products of keys and targets | targets are lived futures, not the next input; gains learned per row; bounded |
| **LSTM / GRU** | gated state; the harness's GRU is the baseline | the state is addressable (K slots × rows) and its read gives a variance; gates are per association and exact over Δt |
| **NTM / DNC** | content addressing; a separate read and write; usage-based allocation | sparsemax addresses; no learned allocation (eviction by standing is the store's analogue of DNC's usage); hold replaces DNC's "free gates" by an operator row; no temporal link matrix (the ring's order plays that role) |
| **Kalman / RLS / X3 B2** | (1C)/(2C) are one exact Kalman step for J observations; (1C/slot) is X3 B2 per association | forgetting toward a population; learned observation noise; the singular-evening factor; delayed observations |

---

## 7. Properties

- **Bounds.**
  - S: |S| ≤ τ; M stays within the hull in slot form, and the delta form has no reflection (Σβ ≤ 1).
  - C: Λ₀-floored and ceilinged with r_min > 0 (the factor 2 for two seats; §Identities).
  - The store's memory is bounded by `ring_seconds` + N_keep records.
- **Absence.** A gap is one step:
  - rates act over its Δt (exact);
  - the drain acts only on named rows and only live;
  - replay over a gap is a function of Δt alone (g);
  - held entries do not fade unless `keep_vs_drain` says the drain reaches them.
- **The singular evening.**
  - **off:** a moment counts as one, whatever its size.
  - **learned:** the trained Student-t weight.
  - **dilute at ℓ:** its influence is capped at ℓ (one monotone function).
  - **keep:** beyond κ_k it counts as n (C) or with gain 1 − (1 − β)^n (S). With hold it is also never overwritten or faded, at most n_k entries per row. In the store, the record survives eviction (N_keep).
  - **Below κ_k** the drawn level applies. **Off overrides every learned or fixed bound on one moment** (harness v4): with `innovation_bound = off` and no keep, ς ≡ 1 and ω_min = 10⁻⁶. With `off` plus a keep level, beyond κ_k the keep applies, since it is the operator's own row.
- **Determinism and parity:** the live step equals the training step (T24, T27), and the step is pure.

---

## 8. Configuration table (operator rows; none decided here)

### 8.1 Rows

| Row | Codes (training range) | What it does in EF1 | Code path |
|---|---|---|---|
| `self_write` s^∘ | [0, 1] | multiplies m on her rows, once | `writers` |
| `k4_write[group]` s^• | [0, 1] per face, head, voice, words | multiplies m on his rows of that group, once | `writers` |
| `k4_reading` | D172, (i), (ii-a), (ii-b), (iii); (i) sub-bits | which heads read c_w (§8.2) | `build_xw`, `heads`, `read` |
| `k4_scope` | 3 harness options | which of his groups are covered | `build_xw` |
| `k4_words_input` | 0/1 | whether words reach x_w | `build_xw` |
| `innovation_bound` | off 0.25, learned 0.15, 8/4/2 at 0.2 each; `discount` at ℓ only if v5 draws it | ς's level (one dilute function) | `singular.py` |
| **`keep_singular`** | unset p = 0.4; level κ_k ∈ {4, 6, 8} SD; budget n ∈ {10, 30, 100}, n_k ∈ {1, 4, 16}, N_keep ∈ {16, 64, 256}; `criterion` ∈ {common, own}; `hold` ∈ {off, on}; `ages` ∈ {learned, none} | keep factor beyond κ_k; held entries; kept records | `singular.py`, `hold.py`, `store/` |
| `keep_vs_drain` | exempt / reaches (live only) | whether the drain reaches held entries and kept records | `forget`, store eviction |
| `certainty_bounds` | r_min ∈ {0, 10⁻⁴, 10⁻³} | the ceiling on Λ | `forget` |
| `ring_seconds` | {∞, 409.6, 64} | the store's recent window | store eviction |
| `store_persistence` ψ_s | {0, .1, .25, .5, 1} | the share of the store carried across sessions (live) | store |
| `gap_replay` | off / on | g_t = 0 on gaps | `writers` |
| `own.time` / absence clock | the harness's | Δt the decays see | `absence_clock` |
| `partner_drain` | **not drawn in training**; live only | e^{−dΔt} on named rows on gap steps | `forget` |
| `partner_maps` | one / per partner (live) | which maps a partner tag reads and writes | state indexing |
| `map_rebuild` | live only | rebuild M from the store's kept records (A0) | store |
| ϑ_N | — | **no effect**: there is no generator of her own acts in this design | — |
| `seek.forecast` | listed, **not wired** | — | — |

**Keep criterion** (CCEE3 G3; the "keep-criterion column"):

| Where | `common` (default) | `own` |
|---|---|---|
| Map (keep factor, hold) | normalised surprise z against **her own** forecast | departure from the population at the key, \|y − W₀k̄\| (EE3's statistic) |
| Store (kept records) | birth surprise ‖ε_j‖_∞, which is also her own forecast's surprise | EE2's learned age-free standing |

`common` is one statistic across the map and the store, so a moment that is singular for the map is singular for the store. `own` gives each its parent's statistic. Which "counts as singular" is the operator's, so the criterion is a coordinate of the row, never chosen by loss.

**Object of the drain** (what `partner_drain` reaches):
- under `maps = one`, the rows of the other person in her map (rows that mix his effect on her map);
- under `maps = two`, his seat's map;
- under `partner_maps = per partner`, that partner's whole lived part;
- in the store, the records tagged with him.

**Erasing or overlaying** (the row the checklist says is owed):
- **The erasing side:** in-place revision at a learned gain. Every write moves M toward what followed, and the old content is gone in proportion.
- **The overlaying side:** store records (the old moment stays and competes at the read) and held entries (the old content stays and new writes go elsewhere).
- An operator row choosing between them is the combination of `hold`, `store` and `keep_singular` above. No separate switch is invented.

**Switches with no place in EF1** (CCEE3 EE6-m5): `ache.ages` (beyond `ages`), `detach`, `letgo.*`, `hostile.binds`, `protest.valued`, L25. They are listed so that nobody assumes they are wired.

### 8.2 K4 readings and the write context (CCEE2 H5; CCEE3 §7 and G2)

| Reading | Read context c | Write context c_w | Label |
|---|---|---|---|
| **D172** | everything | ≡ c (no second pass) | the base reading |
| **(i)** | everything | gains, seat shares, evidence (ω, without ē), replay weights (β^R, the query W_ρ → χ), eviction (ε_j, standing); **keys and rates from c**; `k4_reading` = 1 | strict |
| (i) with recall masked | his rows of stored values masked at the read | as (i) | **broader** |
| (i) with rates masked | as (i) | rates also from c_w | **labelled variant** |
| **(ii-a)** | his rows masked at the read | (i) plus the write-key logits ℓ_w | strict |
| **(ii-b)** | everything | (i) plus ℓ_w; ℓ also stored | strict |
| **(iii)** | everything | every write quantity, rates included | strict. Her rows' live targets would need a shadow act generator, which does not exist (as for ϑ_N) |

- **The word clause** (corrected): w-L and w-V are both met at `k4_write[words]` = 1 in this design, since it credits no act. `k4_write[words]` = 0 is the third reading and is labelled **broader**.
- **"Weight" in (i)** covers per-moment weights only: evidence, write gains, replay weights and eviction weights. It does not cover forgetting rates.

---

## 9. Ablation predictions (stated, not tested)

- C beats S at 2–30 s after gaps on k ≥ 2, at off and learned. The two converge at ℓ = 2.
- slot ≈ delta in C (the read correction closes most of the gap). slot < delta in S at support > 4.
- The store helps most at k ≥ 4 and after day-long gaps. A4 is within the seed SD of A0, because replay mostly moves means.
- Hold moves little on the average metric. It shows in the keep-level columns and in the logged held share.
- The strict readings cost more on his rows than hers. (i) is nearly free at the narrow scope.

---

## 10. Ingredients and what was left out

**Ingredients (X-files cited by the parents):**
- X3 (Kalman / RLS; B2 per association): (1C), (2C), (1C/slot).
- X2 (two-rate consolidation, Smith et al.): (1S), (2S).
- X5 (delta rule, Gated DeltaNet, Longhorn): the delta form and the nestings.
- X6 (episodic stores, replay): EE2's store.
- X1 (predictive coding / surprise): ε̃, z and the keep criterion.
- X4 (Student-t, robust filtering): ς at learned and dilute.
- EE3's keep masks (repaired).

**Left out:**
- EE3's restricted recall (replaced by held entries as constants);
- EE3's two-seat SSM read beyond `maps = two`;
- the 8 pruned flags (§2.2);
- per-slot certainty scope;
- a learned allocator;
- a generator of her own acts (so ϑ_N has no effect, and (iii)'s targets on her rows have no shadow);
- `seek.forecast`.

---

## 11. What could reach Claude

Nothing is decided here. The read r and (μ, σ²) are the harness's outputs, and how they are worded for Claude is not this design's. **No fixed text for Claude is proposed.** No switch is decided: every row in §8 is a configuration with its training range, and the operator chooses.

---

## 12. Objections to EE1, EE2 and EE3, and their repairs

| Critic | Objection | Repair in EF1 | Where |
|---|---|---|---|
| CCEE1 EE1-S1 | the read correction belongs to the delta form; C/slot's plain read is exact | `read_corr = auto` (lived for delta, none for slot); T35 | where-list, `var_read`, T35 |
| CCEE1 EE1-m1 | S keep gain sums past 1 over two seats | gains normalised by max(1, Σβ) after ς | `gain_S`, T25 |
| CCEE1 EE1-m2 | the certainty ceiling needs a factor 2 for two seats | ceiling stated with 2 (and the replay share) | Identities |
| CCEE1 EE1-m3 | state the slot-C model; add `slot_var = mixture` | the slot-C model: a tempered likelihood mixture with fixed responsibilities A; arm `slot_var = mixture` | §2.2, gate |
| CCEE1 EE1-m4 | add a Longhorn row | Longhorn eq. 5 and 6 in the nestings and the comparison | Nestings, §6 |
| CCEE1 EE2-S1 | the store-off identity fails (n_eff, u·h double bound, ω without ē, x 479, ν at 5) | EE2 imports EE1's modules; one ω with ē; x 556 for both; ν init shared; replay factor ς_R; T27 bit for bit | where-list, T27 |
| CCEE1 EE2-m1 | floor ν_d; the replay peak; the factor 2 for seat orders | ν_d = 1 + softplus; peak < 1; bound stated with two seat orders | where-list, Identities, T33 |
| CCEE1 EE2-m2 | replay during substepped gaps depends on n_gap | a gap is one step; replay a function of Δt (g_t); `gap_replay` row | where-list, T34 |
| CCEE1 EE3-S1 | σ row-level; κ by top-n per row; log overshoot holds | ℍ per row with top-n_k; overshoot holds logged with a slot-only rule | `hold`, §5.5, T29 |
| CCEE1 EE3-m1 | a gate cell for delta at support 2 | gate run "delta at support 2" | §5.2 |
| CCEE1 EE3-m2 | state the keep statistic | keep criterion table | §8.1 |
| CCEE1 EE6-S1 / finding 4 | one dilute function | Huber in rsqrt form for every dilute level; T32 | `singular.py` |
| CCEE1 EE6-m2 | ν = 4ℓ² if a redescending level is kept | `discount` at ℓ with ν = 4ℓ², separately labelled, drawn only by v5 | where-list |
| CCEE1 join "EE5-K" | — | EF2's slot, not this file's | — |
| CCEE2 H1 | one keep code per stream; keep × ℓ | one `keep_singular` row; keep and ℓ drawn independently; every combination defined | §8.1, where-list |
| CCEE2 H2 | one off/learned split; one bound per moment | ς with override semantics; off overrides | where-list, §7 |
| CCEE2 H3 | one ring interface | fixed blocks, out of place, by reference | §1.1, T37 |
| CCEE2 H4 | representable slice across families | decision rule 5 | §5.4 |
| CCEE2 H5 | a write context for K4 (i)/(ii) | c_w with the same weights; §8.2; T31 | where-list, §8.2 |
| CCEE2 H6 | per-epoch figures and peaks | used in §5.3 and §3.3 | §3.3, §5.3 |
| CCEE2 EE1-S1 | seat-normalise the gain | as CCEE1 EE1-m1 | `gain_S` |
| CCEE2 EE1-minor 1 | broadcast slips in `forget` and `evidence` | explicit views; shape asserts T30 | §2.5, T30 |
| CCEE2 EE1-minor 2 | the write factor applied twice | applied once, in m | where-list, `evidence` |
| CCEE2 EE1-minor 3 | tests T23–T26; T15 wording | added; T15 restated | §2.7 |
| CCEE2 EE1-minor 4 | determinant in positive form | det ≥ 1 form; T26 | `kalman2` |
| CCEE2 EE1-minor 5 | 8 flags without code paths; gate ≈ 30 | pruned to the second wave; maps = two and closing split coded; 30 map runs | §2.2, §5.2 |
| CCEE2 EE1-minor 6 | windows cut at interaction end; `write_steps = events` | dropped, stated; record mask | §1.3 |
| CCEE2 EE1-minor 7 | inn0 multiplied by m | done; T38 | `build_x`, T38 |
| CCEE2 EE2-S1 | import modules; list-of-blocks store | done | §1.1, §2.1 |
| CCEE2 EE2-minor 1 | cost; an R = 2 speed arm | §3.2; `replays = 2` | §2.2 |
| CCEE2 EE2-minor 2 | score without gradient, then recompute top-k with gradient | done | `writers`, store/scores.py |
| CCEE2 EE2-minor 3 | gap substeps counted outside L | no substeps (a gap is one step) | where-list |
| CCEE2 EE2-minor 4 | checkpoints every 10 at L = 1,208 | long run so booked | §5.3 |
| CCEE2 EE3-S1 | the fused kernel is unwritten; eager figures | EE3's arm booked at 20–35 in EF3 | §5.3 |
| CCEE2 EE3-minors | growing LG concat; interface with EE1; maps = two; phase precision | blocks, no concat; keep mask in `write_S`; ring global indices; maps = two coded; Δt phases in fp64 in the iterator | §1.1, §2.5 |
| CCEE3 G1 | decision at every level | rule 2 | §5.4 |
| CCEE3 G2 | word clause; factor 0 broader | §8.2 | §8.2 |
| CCEE3 G3 | keep-criterion column; common statistic | §8.1 criterion table, `common` default | §8.1 |
| CCEE3 G4 | `partner_drain` not drawn | not drawn; live only | §8.1 |
| CCEE3 EE1-m2 | strict-readings table with c_w per §7 | rule 6; §8.2 | §5.4, §8.2 |
| CCEE3 EE1-m3 | keep defined with dilute | dilute below κ_k, keep above | where-list |
| CCEE3 EE2-m1 | (i) with recall masked broader; k4_reading 1 under (i) | §8.2 | §8.2 |
| CCEE3 EE2-m3 | birth surprise as a keep statistic; `keep_vs_drain` row | `common` store criterion; row | §8.1 |
| CCEE3 EE3-m3 | relabel w-L/w-V; `k4_evidence` broader | relabelled; broader at factor 0 | §8.2 |
| CCEE3 EE3-m4 | keep probabilities; the surprise criterion | unset p = 0.4; levels drawn uniformly; `common` | §8.1 |
| CCEE3 EE6-S1 | rows for `keep_vs_drain`, `ages`, erasing-or-overlaying | all three in §8.1 | §8.1 |
| CCEE3 EE6-S3 | equal shares in the K4 phase; a whole-run bias run on EE1-C | 0.25 each; bias run booked on EF1-C | §5.1, §5.3 |
| CCEE3 EE6-S4 | one dilute function | as CCEE1 EE6-S1 | `singular.py` |
| CCEE3 §7 ruling | (i): gains, evidence, replay, eviction from c_w; keys and rates from c | §8.2 | §8.2 |
| CCEE3 EE6-m4 | ϑ_N has no effect | stated | §8.1 |
| CCEE3 EE6-m5 | switches with no place | listed | §8.1 |
| CCEE3 EE6-m7 | `map_rebuild`, `ring_seconds`, `store_persistence` as rows | rows | §8.1 |

---

## 13. Own objections

1. **The write context doubles the MLP under strict readings.** That is +30–50 % in training on those streams, and +1.3 M multiply-adds live. *Repair:* the second pass runs only on strict-reading streams, which are 15 % of steps (the last 20 % of each run, three of four readings) outside the bias run.
2. **Holding in the delta form by mask is not EE3's restricted recall.** A held entry still shifts the recall. *Why it stands:* this is the only form that is both symmetric (no reflection) and free of double counting at the read. EE3's form is reachable as the slot form with hold.
3. **The top-n_k cap needs a top-16 per row each step** (≈ 0.12 M multiply-adds and one sort). *Repair:* it is computed only on streams where `hold` is drawn.
4. **A gap as one step under replay** loses EE2's "replay on every substep". *Why it stands:* it was the only way to make replay independent of n_gap, which was CCEE1's objection. g(log Δt) learns how much an absence re-lives.
5. **`kalman_joint` with autograd through Cholesky at J = 10** is the store's cost centre. *Repair:* `gain = scalar` is gated, and R = 2 is a speed arm.
6. **The where-list is longer than EE1's.** *Repair:* if the store loses rule 4, its items and line (3)'s mixture leave, and EF1 is EE1 again by T27.

## 14. Joins

- **EF2** (slot-form base, CCEE1's "EE5-K"): EF2's slot step is reachable here as `write_form = slot` with hold. EF2 can import `hold.py`, `singular.py` and `ring.py` unchanged.
- **EF3** (the harness): it needs `e_w` from the harness for strict readings, the K4 phase shares, the representable slice, and the note that "gap = substeps" holds only with replay off (an own.time interaction).
- **The second wave:** the 8 pruned flags, EE3's fused kernel, and `seek.forecast`.

**No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.**
