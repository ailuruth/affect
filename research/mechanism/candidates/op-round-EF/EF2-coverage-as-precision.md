# EF2: two towers whose coverage is certainty (EE5-K)

## The three equations

Two streams σ ∈ {∘ her, • him}; a reading seat s ∈ {∘, •} with the same weights in both seats. Per head and per layer (indices dropped). The memory of stream σ is a value matrix V^σ ∈ ℝ^{d_v×d_φ} and a coverage row n^σ ∈ [n₀, 1]^{d_φ}. The entry leaving the window at tick t has unit key â = â^σ_{t−W}, peak-normalised key a = a^σ_{t−W} and value ṽ = ṽ^σ_{t−W}.

$$
\textbf{(1) read}\quad o^s_t=\frac{A^s_{t,1:d_v}}{A^s_{t,d_v+1}},\;\; A^s_t=\sum_{\sigma}e^{q^s_t\cdot e_{s\sigma}}\Big[\sum_{i\in(t-W,t]}\pi^\sigma_i\, e^{q^s_t\cdot k^\sigma_i/\sqrt{d_k}+F^\sigma_t-F^\sigma_i}\,\tilde v^\sigma_i+e^{\omega}\big(n^{\sigma\top}_t\phi(q^s_t)\big)\begin{bmatrix}V^\sigma_t\,\hat a(q^s_t)\\1\end{bmatrix}\Big]
$$

$$
\textbf{(2) values}\quad V^\sigma_t=\bar V^\sigma_t-\frac{\mu\,\beta^\sigma_t\,\big(\bar V^\sigma_t\hat a-\tilde v_{1:d_v}\big)\big(\hat a\oslash\bar n^\sigma_t\big)^{\!\top}}{1+\mu\,\beta^\sigma_t\,\hat a^{\top}\big(\hat a\oslash\bar n^\sigma_t\big)},\qquad \underbrace{\bar V^\sigma_t=V^\sigma_0+e^{\kappa_V\Delta F^\sigma_t\,\mathbf 1\varrho^\top}\odot\big(V^\sigma_{t-1}-V^\sigma_0\big)}_{\text{not stored}}
$$

$$
\textbf{(3) coverage}\quad n^\sigma_t=\bar n^\sigma_t+\beta^{n,\sigma}_t\,a\odot\big(\mathbf 1-\bar n^\sigma_t\big),\qquad \underbrace{\bar n^\sigma_t=n^\sigma_0+e^{\kappa_n\Delta F^\sigma_t\,\varrho}\odot\big(n^\sigma_{t-1}-n^\sigma_0\big)}_{\text{not stored}}
$$

Order at each tick: the clock F (a cumulative sum, in the definitions), then (3), then (2), then (1). Line (2) uses the **prior** coverage n̄_t (the Kalman "predict" value), line (1) the posterior n_t and V_t.

**In one sentence.** EE5's memory with its coverage row read as the diagonal precision of its own correcting write: the delta step on the value rows is preconditioned by 1/n̄ and normalised as Longhorn's and the Kalman Delta Network's gain, so a well-lived address moves little, a new one moves a lot, and the same bounded count that sets the memory's weight in the read sets its plasticity on the write.

---

Designer EF2, round EF, 2026-12-21. Slot (00-brief.md, EF2 row): **"Two towers whose coverage is certainty."** EE5 with its coverage row used as the diagonal certainty (precision) of its own correcting write, normalised as in Longhorn and Kalman Delta Networks, in three lines (the clock moved into the definitions); a number for the value-amplification gate; tests; the K4 word clause labelled per the correction. Every EE critic objection to EE5 is answered in §12.

Read for this file: the EF brief; problem-core-operation.md (both decisions); brief.md (Goal, Principles); Report 130 and the open list in report.md; EE5 in full; CCEE1, CCEE2, CCEE3 in full where they bear on EE5; X1 U10, X2 I9, X3 B1, B2, B5, B6 (op-round-EA). **In the original:** Longhorn (arXiv 2407.14207 v5, eqs. 5–7) and Kalman Delta Networks (arXiv 2609.07816, eqs. 7, 10–12, 17–21, 25, 26 and Table 5). training/data/README.md for shapes only. No data was opened.

**Private checks** (/tmp/claude-0/EF2/chk.py, chk2.py, len.py) confirm algebra derived below. They are not evidence:
- the gain in line (2) equals KDN's diagonal gain (eq. 12) with p = 1/n̄ and r = 1/(μβ) (error 2·10⁻¹⁶);
- the error map's eigenvalues are 1 and 1/(1 + μβs) (§2.2);
- the step is non-expansive in the coverage-weighted norm (max 1.000 over 20,000 random draws), its Euclidean norm reached 2.13 (bound √(1/n₀) = 4.47);
- the written row's norm ‖κ‖_{n̄} ≤ 1 (max 0.984);
- the kernel form of §7 (a gated delta rule with telescoping per-column gates) equals the direct recurrence over 400 random steps (error 4·10⁻¹⁵), and n stays in [n₀, 1];
- the GDN nesting at n₀ = 1;
- the amplification equilibrium of §2.5 against a simulated alternating write (within 1–6 %);
- token counts for the length comparison; the parameter count.

---

## Where-list (projections, data and named sub-expressions; none is a further equation)

Unchanged from EE5 unless marked **new** or **changed**.

- **Clock (changed: moved here from EE5's line (3)).** F^σ_t = F^σ_0 − Σ_{τ≤t} [(1 − g_τ) δt_τ softplus(w^σ_f·[x̂^∘_τ; x̂^•_τ; c_τ] + b^σ_f) + g_τ(δt̃_τ softplus(ρ^σ) + δt_τ r^σ_drain)]. It is a **cumulative sum of a projection with no state feedback**, which is Rule 1's "linear recurrence" primitive and the way the Forgetting Transformer itself writes it (CCEE1 EE5-S1). ΔF_t = F_t − F_{t−1} ≤ 0. F is re-based to 0 at each chunk start; the ring stores offsets.
- **Read and write streams**, queries q = W_q x + G_need d (G_need zero, frozen on Seamless), lagged keys at d_h ∈ (0, 0.1, 0.5, 2, 10, 30) s, values ṽ_i = [W_v h̄_i; 1] from causal box means, feature map φ(x) = ½[softmax(W_φx); softmax(−W_φx)] ∈ Δ^{63}: as EE5.
- **Addresses:** â = φ(k)/‖φ(k)‖₂ (unit key of the delta step), a = φ(k)/‖φ(k)‖∞ (coverage address, peak 1), â(q) = φ(q)/‖φ(q)‖₂ (value read). Arm `delta_norm` ∈ {l2, linf, sum} as EE5.
- **Prior precision (new name for an old object).** P̄ = diag(1/n̄) is the prior variance per address; s_t = âᵀ(â ⊘ n̄_t) = âᵀP̄â ∈ [1, 1/n₀] is the prior variance along the written key (s ≥ 1 because n̄ ≤ 1 and ‖â‖ = 1).
- **Information scale μ (new).** μ = softplus(θ_μ) > 0, learned per head, stream and layer. μβ is the write's **observation precision** (KDN's 1/r_t; Longhorn's β_t). It is KDN's information scaling (eq. 21) and Longhorn's β in one learned number. Initialised at μ = 4 (§7).
- **Value gate:** β_t = w_{t−W} · e^{F_t − F_{t−W}} · γ_{t−W} ∈ [0, 1], with the eviction gate γ = sigmoid(u_g·[x̂_key; x̂_box; c_t] + b_g). **Changed override (§5.3):** γ = 1 for an entry whose exceedance flag is set, at every `innovation_bound` level except "learned", and under `keep_singular` > 0 in the reserved columns.
- **Keep (changed):** for a flagged entry under `keep_singular` > 0, **μβ = ∞** in the reserved columns: zero observation noise. The gain becomes (â ⊘ n̄)ᵀ/s, so after the write V_t â = ṽ exactly (§2.4). The operator's setting replaces both the learned gate and the learned precision.
- **Coverage gain:** β^n_t = β_t · min(1, δt_t/w_h) · sigmoid(b_n) ≤ β_t (evidence clock; b_n learned per head and stream), as EE5.
- **Rates:** κ_V, κ_n = softplus(·) > 0 per head and stream; ϱ_j = 1 − λ_k on the R reserved columns, 1 elsewhere (all ones when keep is unset).
- **Priors:** V₀ (learned), n₀ = sigmoid(θ_n) ∈ (0, 1) per column, ω learned log-scale.
- **Configuration vector** c_t ∈ ℝ^{12}: EE5's 11 (`self_write`, `k4_write` × 4, log(δt + 0.01 s), g_t, r_drain, 1/ℓ, keep level, k4 key-source bit) plus a **rates-source bit** (K4 reading (i) with or without rates filtered, §5.2).
- **Exceedance flag** e_i ∈ {0, 1}: precomputed by the harness from standardised, QC-passed data, before the clip, never from θ (EE5's keep-criterion, §5.3).
- **Read vector to the harness:** r_t = LN(h^{∘,L}_t).

**Standard primitives.** Matrix products, exp, log, softmax, sigmoid, softplus, LayerNorm, L2 and L∞ normalisation, elementwise division, a stated MLP (128 → 768 → 128, GELU, pre-LN residual), linear interpolation in time, a causal box mean, a ring buffer of W ticks, a cumulative sum.

**Honest count.**
- **Three display lines per layer, each assigning exactly one stored quantity:** o (A named), V (V̄ underbraced, not stored), n (n̄ underbraced, not stored). The row masks of EE5's line (2) are gone: V and n now each have their own line. F is a cumulative-sum primitive in the where-list. This is CCEE1's EE5-S1 repair, and the count is strict under CCEB1's convention ("a line that assigns two stored state variables counts twice" no longer applies anywhere).
- Line (2) refers to n̄, which is named in line (3)'s underbrace. n̄ is not stored; it is the relaxed prior of n, the same sub-expression in both lines.
- The three layers are stacked with the standard residual block, as accepted since EC5.
- The write stream is the same lines on filtered inputs, not a fourth line.

**Longer or shorter than EE5** (token counts in one convention, σ written everywhere; /tmp/claude-0/EF2/len.py):

| | EE5 | EF2 | Change |
|---|---|---|---|
| Read line | 117 | 117 | same |
| Memory: EE5 line (2) (masked V and n) / EF2 lines (2) + (3) | 115 | 107 + 59 = 166 | the memory is now two lines |
| Clock: EE5 line (3) / EF2 where-list | 84 | (84, in the definitions) | moved |
| **Displayed lines** | **316** | **283** | **≈ 10 % shorter** |
| **Lines plus the moved clock** | 316 | 367 | **≈ 16 % longer** |

- The **value line alone (107) is ≈ 7 % shorter than EE5's masked memory line (115)**, although it now carries the normalised precision gain. The coverage line (59) is EE5's masked coverage term written on its own.
- All growth is two things: the K-denominator 1 + μβâᵀ(â ⊘ n̄) with its numerator's ⊘n̄ (≈ 25 tokens), and writing V and n as two assignments, which honesty required.
- The where-list gains the clock (moved), μ, s and the keep's μβ = ∞; it loses the row masks.
- **The file** is about EE5's length (EE5 563 lines); derivations that still hold in EE5 are cited, not repeated.

---

## In words

- **Two weight-tied towers with an exact recent past.** Over the last W = 300 ticks each head matches the present against moments d_h ago in both people's streams and returns what followed them, under a per-stream forget clock (Forgetting Transformer; dGSLM's tied towers).
- **What lasts is corrected, and how much depends on how much has been lived there.** When an entry leaves the window, a learned gate sets how strongly it is written. The memory reads its current expectation at the entry's address and moves it toward what followed. The step is divided by the coverage: on an address written for an hour the step is small, on an address barely touched it is large. This is a Kalman step with a diagonal precision that is the memory's own familiarity count.
- **Familiarity counts and sets both mass and plasticity.** The coverage row rises by a small learned fraction each time an address is written (counted in new seconds of evidence), fades on its own clock toward a learned floor, and stays in [n₀, 1]. The same number weights the memory in the read (a familiar address weighs more) and protects it on the write (a familiar address moves less). Because it is bounded above, plasticity never reaches zero: a fully covered address still moves by μβ/(1 + μβ).
- **Forgetting reopens.** As coverage relaxes over an absence (or under the operator's drain), old addresses become plastic again: what she has not lived for a long time is rewritten quickly when it recurs. Nothing names this; it follows from the coverage's own learned rate.
- **What the operator may keep out:** his groups under K4's readings, her need-laden acts (ϑ_N), with no effect here (§5). **What the operator may keep in:** a reserved block of columns where a flagged moment is written whole (zero observation noise) and does not fade at λ_k = 1.

---

## 1. Primary sources, read in the original this round

- **Longhorn** (Liu et al. 2024, arXiv 2407.14207 v5, §3.2).
  - Eq. 5: S_t = argmin_S {‖S − S_{t−1}‖²_F + ‖S k_t − x_t‖²_{diag(β_t)}}.
  - Eq. 6 (Theorem 3.1): S_{t,i} = (I − ε_{t,i} k_t k_tᵀ) S_{t−1,i} + ε_{t,i} k_t x_{t,i}, with **ε_{t,i} = β_{t,i}/(1 + β_{t,i} k_tᵀk_t)**.
  - Eq. 7: the diagonal approximation A_t = 1 − ε_t ⊗ k_t^{⊙2}.
  - **Used:** the normalised gain β/(1 + β kᵀk), here with the metric diag(1/n̄): β/(1 + β kᵀ P̄ k). Longhorn's proximal term is Euclidean; EF2's is weighted by coverage: line (2) is the solution of min_V ‖(V − V̄) diag(n̄)^{1/2}‖²_F + μβ‖Vâ − ṽ‖² (derivation in §2.1).
- **Kalman Delta Networks** (Bui, Huang, Ying 2026, arXiv 2609.07816).
  - Eq. 7 (dense): κ_t = P̂_t k_t/(r_t + k_tᵀP̂_t k_t); S_t = Ŝ_t + κ_t(v_t − Ŝ_tᵀk_t)ᵀ; P_t = (I − κ_t k_tᵀ)P̂_t.
  - Eqs. 10–12 (diagonal): P = diag(p), p̂_t = α_t² ⊙ p_{t−1} + ω_t; **κ_t = (p̂_t ⊙ k_t)/(r_t + Σ_i p̂_{t,i}k²_{t,i})**.
  - Eq. 17 (reverse-KL projection onto diagonal Gaussians): the mean is unchanged; p_{t,i} = (p̂⁻¹_{t,i} + k²_{t,i}/r_t)⁻¹.
  - Eq. 21: information scaling u_t = (μ/r_t) k_t ⊙ k_t, applied **after** the gain, so it changes later writes only; μ = 1 is the variational update. Table 5 (750 M / 50 B): μ = d_k best on WikiText and average accuracy; μ = 4d_k best on LAMBADA; a learned μ initialised at d_k best on WikiText; "small and metric-dependent".
  - Eq. 25: S_t = (I − κ_t k_tᵀ) diag(α_t) S_{t−1} + κ_t v_tᵀ (per-key-channel decay). Eq. 26: an isotropic variant.
  - **Used:** the gain of eq. 12 with p̂ = 1/n̄ and r = 1/(μβ) (§2.1). **Not used:** KDN's additive precision write (eq. 17/21), which is unbounded above; EF2 keeps EE5's convex count instead, and KDN's write is the arm `precision_write = kdn` (§3).
- **Gated DeltaNet** eq. 10, **Gated Slot Attention** eq. 6, **Schlag et al. 2021** eqs. 20–29 and **Infini-attention** eqs. 7–10: as read and cited in EE5 §1; not re-read.
- **Kalman Linear Attention** (Shaj et al. 2026): known to me only through CCEE1's indexed reading (information form; precision recursion as a Möbius map). Cited by name, not used.

---

## 2. Derivations and bounds

### 2.1 Line (2) is the diagonal Kalman / KDN step in the coverage metric

Write P̄ = diag(1/n̄), r = 1/(μβ), and κ = μβ P̄â/(1 + μβ s), s = âᵀP̄â. Then line (2) is V_t = V̄ − (V̄â − ṽ)κᵀ.
- **KDN eq. 12** with p̂ = 1/n̄ and r = 1/(μβ): κ = (p̂ ⊙ â)/(r + Σ p̂_i â_i²) = μβ(â ⊘ n̄)/(1 + μβ s). Identical (checked). KDN's S is d_k × d_v and EF2's V is d_v × d_φ, so V = Sᵀ.
- **Proximal form (Longhorn eq. 5 in the coverage metric).** min_V ‖(V − V̄) diag(n̄)^{½}‖²_F + μβ‖Vâ − ṽ‖² has stationarity (V − V̄)diag(n̄) + μβ(Vâ − ṽ)âᵀ = 0, whose solution by Sherman–Morrison is line (2). So each write is **the smallest change, measured in coverage-weighted squared distance, that moves the read at â toward what followed by precision μβ**. Changing a familiar column costs more.
- **What the coverage is in this reading:** the diagonal prior precision of each column of V (relative, with μ setting its scale against the observation). It is written by EE5's convex count, not by KDN's information increment. §2.6 states what that means.

### 2.2 Spectrum, non-reflection and non-expansion

- **Eigenvalues.** The error map I − âκᵀ (acting on rows of V from the right) fixes every row r with r·â = 0 (eigenvalue 1, multiplicity d_φ − 1) and has the one remaining eigenvalue **1 − κᵀâ = 1/(1 + μβs) ∈ (0, 1]** along the write. No reflection at any β, μ, n̄; the step never overshoots the target at â (checked).
- **Effective gain along the key:** β_eff = κᵀâ = μβs/(1 + μβs).
  - Fully covered (n̄ ≡ 1, s = 1): β_eff = μβ/(1 + μβ), **a floor on plasticity**: never zero.
  - Fresh (n̄ = n₀, s = 1/n₀ = 20 at n₀ = 0.05): β_eff = 20μβ/(1 + 20μβ), near 1 for μβ ≳ 0.5.
  - So coverage modulates the gain by up to a factor 1/n₀ when μβ is small, and by little when μβ is large: μ, learned, sets how much familiarity protects.
- **Non-expansion in the coverage metric.** With ‖r‖²_{n̄} = Σ_j n̄_j r_j² for a row r of V, the operator r ↦ r(I − âκᵀ) is self-adjoint in this inner product (diag(n̄)·P̄ââᵀ = ââᵀ is symmetric), so its norm is exactly 1 (checked: 1.000). The written term has ‖κ‖_{n̄} = μβ√s/(1 + μβs) ≤ 1/√s ≤ 1 (checked: max 0.984).
  - Hence, at a fixed metric, ‖D_t‖_{n̄} ≤ α‖D_{t−1}‖_{n̄} + ‖v′‖ with D = V − V₀, v′ = ṽ − V₀â and α = e^{κ_VΔF} < 1 at every tick with δt > 0: a bound ‖v′‖_max/(1 − α).
  - **The metric drifts** as n changes. Between metrics the norms differ by at most √(1/n₀) (the Euclidean norm of one step reached 2.13 < 4.47 in the checks). I do **not** claim a bound over arbitrarily drifting metrics; the gate's amplification number (§8) and test T-K6 watch it.
- **The coverage** is EE5's: n̄ is a convex mix of n and n₀; β^n a_j ∈ [0, 1] and the written entry is 1, so **n ∈ [n₀, 1] at every clock, gap and number of writes** (checked over 400 random steps here and 20,000 in EE5). The read's denominator is ≥ e^ω min n₀ > 0: **no 0/0**, as in EE5. s ∈ [1, 1/n₀] and 1 + μβs ≥ 1: **the gain's denominator never vanishes**.

### 2.3 Order: the prior coverage sets the gain

Line (2) uses n̄_t, the coverage relaxed by the clock but not yet raised by this write: Kalman's predicted precision, as KDN's gain uses p̂_t. Line (3) then raises it. So the first write to a fresh address gets the large gain, and its own count protects it from the next write, not from itself.

### 2.4 Keep: zero observation noise

At μβ = ∞, κ = P̄â/s and V_t â = V̄â − (V̄â − ṽ)·(âᵀP̄â/s) = ṽ: the flagged moment is written **exactly** at its address in the reserved columns, and every coverage-orthogonal direction is untouched (the minimal coverage-weighted change). A later flagged moment at the same address replaces it exactly; ordinary entries never address reserved columns (route), so an ordinary write cannot dilute it. At λ_k = 1 the reserved columns do not fade (ϱ = 0). This is EE5's keep side, now independent of the learned precision as well as the learned gate.

### 2.5 Value amplification, with a number

EE5 §2 and CCEE1/CCEE2 found that conflicting values on near-parallel keys (cosine c) drive ‖V‖ toward the interpolant x* = ‖v‖√(2/(1 − c)): 14‖v‖ at c = 0.99. **Preconditioning alone does not remove this:** the delta step at any gain converges to the least-squares interpolant when the system is consistent. What bounds it is relaxation against gain. Along the difference direction u of the two keys (â·u = √((1 − c)/2) =: s_u), alternating writes at gain g per write and relaxation α per write reach

  **x/x* ≈ 1 / (1 + (1 − α)/(g s_u²))**

(simulated: 13.38 against 13.26 predicted at α = 1 − 10⁻⁴, g = 0.3; 2.89 against 2.83 at α = 1 − 10⁻³, g = 0.05; x* = 14.14).
- **What EF2 changes:** on a well-covered address g = β_eff is smaller (down to μβ/(1 + μβ)), so the effective ridge (1 − α)/(g s_u²) is larger and the amplification smaller, by up to the factor the coverage lowers the gain. On fresh addresses, where amplification has not had time to build, g is large. So the guard becomes active rather than passive (CCEE1 EE5-m1), but it is a **reduction, not a bound**.
- **What this means at initialisation, honestly.** 1 − α per write is κ_V × (forget rate) × 0.1 s. On the fast heads (rate 1/s) the ridge (1 − α)/(g s_u²) is ≈ 0.1/(0.8 · 0.005) ≈ 25 at c = 0.99, so amplification is negligible. On the slowest heads (rate 1/(10 h)) 1 − α ≈ 3·10⁻⁶ per write, the ridge is ≈ 10⁻³ even with the coverage-lowered gain, and amplification can approach x* if conflicting near-parallel writes recur. **So the slow heads are where amplification lives, and the coverage reduces it there by at most the factor it lowers the gain.** The gate's number (§8) is set against this, and the fallbacks act there.

### 2.6 What the coverage counts, against EE1's per-slot certainty (stated plainly, CCEE2 EF2 slot)

- **n counts writes, not confirmations.** It rises by β^n a_j at every write to address j, whether the write agreed with what V held or not, and saturates at 1. Under EF2 that count is the precision, so **certainty in EF2 rises with lived amount, not with agreement**.
- **This is what a linear-Gaussian Kalman filter does.** In KDN, Longhorn and every Kalman filter without an outlier model, the posterior variance does not depend on the innovation (KDN eq. 17: p depends on k and r only). Counting agreement needs an innovation-dependent weight (EE1's Student-t ς), which EF2 does not have.
- **EE1-C/slot's Λ** adds Σ_r π^r k^r per step, unbounded, with each moment weighted by ς (agreement). **EF2's n** adds β^n a per write, bounded in [n₀, 1], relaxing toward n₀ on its own clock. Kin, as CCEE3 said; they do not join in three lines (n with Λ would be a fourth stored quantity).
- **Consequence:** in EF2 a disagreeing write moves V more than an agreeing one (larger innovation × the same gain), but it raises certainty equally. EE1-C's certainty can tell "familiar and consistent" from "familiar and contradictory"; EF2's cannot.

### 2.7 Kernel form: a gated delta rule with telescoping per-column gates

With D̃_t = D_t diag(√n̄_t) and k̃_t = â ⊘ √n̄_t, line (2) becomes (checked, error 4·10⁻¹⁵ over 400 steps):

  D̃_t = D̃_{t−1} diag(g_t) (I − c_t k̃_t k̃_tᵀ) + c_t v′_t k̃_tᵀ, g_t = α_t ϱ-masked · √(n̄_t/n̄_{t−1}), c_t = μβ/(1 + μβs_t), c_t‖k̃_t‖² = β_eff < 1,

and the memory read is D_t â(q) = D̃_t (â(q) ⊘ √n̄_t).
- This is the **delta rule with a per-key-channel decay** (KDN eq. 25's diag(α); the form of Kimi Delta Attention's chunked kernel in flash-linear-attention).
- The extra factor √(n̄_t/n̄_{t−1}) can exceed 1, but it **telescopes**: its product over any span is √(n̄_end/n̄_start) ∈ [√n₀, 1/√n₀]. Within a chunk, cumulative log-gates stay within ±½ log(1/n₀) ≈ ±1.5 of the α-only path, so the chunk kernel's exp(G_i − G_j) stays bounded.
- n does not depend on V, so line (3) is scanned first (an associative scan) and its n̄ feeds line (2)'s kernel.

---

## 3. Nestings (each pinned by a unit test, §7)

| Setting | Result |
|---|---|
| `gain_form = plain` (β â in place of κ) | **EE5 exactly** (the published form; N-plain). |
| n₀ = 1 (coverage ≡ 1, so s = 1) | the read mass is constant e^ω and line (2) is **Gated DeltaNet eq. 10** on Hedgehog features with gate μβ/(1 + μβ) ∈ [0, μ/(1 + μ)) and α = e^{κ_VΔF}. With W = 0, one stream, V₀ = 0, exactly GDN; the gate's range is GDN's [0, 1) as μ → ∞. |
| `precision_write = kdn`: line (3) replaced by n_t = 1/(α_n²/n_{t−1} + ω_n) + μ′μβ â⊙â (KDN eqs. 11, 17, 21 in precision form) | line (2) + (3) at W = 0, one stream, V₀ = 0, scalar α: **KDN's diagonal step** (eqs. 11, 12, 18, 25) with information scaling μ′ (N-kdn). Unbounded above; floored by ω_n. Still three lines (it replaces line (3)). |
| `write_form = slot`, β^n = β, κ = 1 | ED6 (via EE5). |
| `write_form = additive` | EC5. |
| W = ∞ | two-tower Forgetting-Transformer attention (the envelope; N-full). |
| κ_V → 0 (learnable) | X3 B6's "forgetting in the variance only": values held, certainty relaxes. Reachable by learning, no arm. |

**Same rules as EE1 and EE3.** The `write_form = slot | delta` flag and `delta_norm` normalisations are EE5's. EE1's setting C in its delta form (C-delta) is the closest relative: an evidence-weighted delta step whose precision is a separate stored Λ. EF2 is the form in which the precision is the read's own mass row and no fourth quantity is stored.

---

## 4. Shapes, parameters, state, cost

**Defaults.** L = 3 layers, d = 128, H = 6 heads, d_k = d_v = 32, d_φ = 64, W = 300 ticks, lags (0, 0.1, 0.5, 2, 10, 30) s, c_t ∈ ℝ^{12}; R = 4 reserved columns when `keep_singular` > 0.

| Parameter, per layer | Shape | Count |
|---|---|---|
| W_q, W_k, W_v | 3 × 128 × 192 | 73,728 |
| W_o (+ bias) | 192 × 128 + 128 | 24,704 |
| W_φ per head | 6 × 32 × 32 | 6,144 |
| e_same, e_other | 2 × 6 × 32 | 384 |
| ω | 2 × 6 | 12 |
| forget gate w_f, b_f | 2 × 6 × (256 + 11) + 12 | 3,216 |
| eviction gate u_g, b_g | 2 × 6 × (256 + 11) + 12 | 3,216 |
| ρ | 12 | 12 |
| κ_V, κ_n, b_n | 3 × 2 × 6 | 36 |
| **θ_μ (new)** | 2 × 6 | **12** |
| V₀, θ_n | 2 × 6 × 33 × 64 | 25,344 |
| two LayerNorms | 4 × 128 | 512 |
| MLP 128 → 768 → 128 | | 197,504 |
| **Per layer** | | **334,824** |
| **Core: 3 layers + c projection (12 × 128 = 1,536)** | | **≈ 1.006 M** (EB6's 1.0 M ± 10 %) |

(The rates-source bit adds one column to the c projection; the two gate inputs keep EE5's 11 configuration entries, so their counts are unchanged.) Outside the core: E_in, W_z, the decoder, the codebook-0 head (0.26 M), the optional point-process head.

**State per stream pair, live.** Memories (V, n), all that runs for months: 3 × 2 × 6 × 33 × 64 = **76,032 numbers (fp32), the same as EE5**. Window and token ring ≈ 1.18 M (fp16); clocks 36. ≈ 1.25 M numbers, 2.6 MB; with a filtered write stream ≈ 2.4 M, 4.9 MB. Nothing is added: the precision is the existing coverage row.

**Inputs / outputs.** Per tick: both people's E_in tokens [2, 128] (read stream; the write stream when filtered), c_t [12], presence π [2], weights w [2], δt, δt̃, g, exceedance flags [2]. Output r_t [128] and his top token for the harness head.

**Cost per tick (both towers, all layers).** EE5's ≈ 3.6 M multiply-adds (≈ 7.2 M with the write pass). Extra for EF2 per head and stream: s (64), κ or k̃ (64), the per-column log-gate (64), the query rescale (64 per seat): ≈ 0.01 M per layer. **≈ 3.6 M per tick**; O(W) per tick, O(1) state growth.

---

## 5. Configurations (nothing decided here)

"Training" says how a row is drawn in training; for operator rows whose effect is exact given the trained rates, it says "not drawn".

### 5.1 Rows

| Configuration | What it sets in EF2 | Training |
|---|---|---|
| `absence_clock` (`own.time`) | δt̃ on gap ticks (raw, warped, stopped): how window, values **and coverage** age while no interaction runs. Coverage relaxing over an absence reopens plasticity | harness v3/v5 gap law: 0 (p = 0.1) or log-uniform [10 s, 1 day] |
| `partner_drain` (`mourn.drains`), a separate row | r^•_drain: extra fade of **M^• = (V^•, n^•)** and his window entries on gap ticks. In EF2 the drain also lowers his coverage, so his old addresses become plastic again | **not drawn** (harness §2.7, CCEE3 G4); exact given the rates. EE5's drawn form is the `drain_trained` arm |
| `partner_drain_scope` | his memory at every layer; layer 0 only (his alone: his tower's layer-0 tokens hold only his features); or also M^∘ − M^∘₀ | not drawn |
| `partner_memories` | one M^• for all partners, or one per partner with a shared M₀ | not drawn (one partner on Seamless) |
| `self_write` | factor on w^∘ | {0, ½, 1} in c_t |
| `need_acts_stored` (ϑ_N) | her stream in the write stream: need-free, realised, or mixed. **EF2 has no generator of her own acts, so ϑ_N has no effect in EF2** (CCEE3 m4): the need-free act does not exist to write | not drawn; listed |
| `need_query` | G_need: a deficit enters q only | zero, frozen |
| `k4_reading`, `k4_write` | §5.2 | per harness v5's K4 phase (equal shares, CCEE3 S3) |
| `innovation_bound` (singular evening, dilute side) | §5.3 | harness's one per-stream draw |
| `keep_singular` (keep side) | §5.3 | harness's keep code, mapped below |
| `keep_reaches_drain` | whether `partner_drain` also reaches the reserved columns at λ_k = 1 | not drawn; both values exact |
| `keep_vs_drain` | the same coordinate as `keep_reaches_drain`, under harness v5's name | as above |
| `write_form` | `delta` (line (2)), `slot`, `additive` | delta; others as arms |
| `gain_form` | `precision` (line (2)), `plain` (EE5) | precision; plain as N-plain |
| `precision_write` | `convex` (line (3)), `kdn` (§3) | convex; kdn as N-kdn |
| `delta_norm` | `l2`, `linf`, `sum` | l2 |
| `coverage_gain` | learned b_n with evidence clock; `= β`; `per_step` | learned |
| `memory_rebuild` | replay the stored feature streams through lines (2)–(3) under new weights (Principle 7) | n/a |
| `pp_head` | EE4's point-process head on r_t | off |
| `seek.forecast` | **in no handle**: EF2 chooses no act | — |

### 5.2 K4: readings on record and where each acts (corrected)

The record, as quoted and verified in EE5 §5 and CCEE3 §7: K4's original text; H_F = his face, head, gaze, voice prosody and breathing; D172 replaced K4/K4b on 2026-12-01; whether strict K4 still binds is the operator's open question; the strict readings (i) target only, (ii) any write (DP1's (ii-a)/(ii-b) by births), (iii) original K4 (CCG3 §8.2).

| Reading | Objects computed from the filtered write stream | His groups filtered |
|---|---|---|
| D172 | none; one pass. Nothing maximises his expressions: L_pred predicts them; no act is chosen or scored | none |
| (i) target only | **per-moment weights and targets:** ṽ, γ, β (hence μβ and the gain), β^n. **From the read stream:** keys and addresses â, a (index), the clock rates (dynamics, not a weight on a moment: CCEE3 §7 ruling). Key-source bit = 1, rates-source bit = 0 | H_F at `k4_write` |
| (i) with rates also filtered | as above with the clock rates from the write stream. **Labelled a broader implementation of (i)**, not (i) | H_F |
| (ii) any write; (ii-a) = (ii-b) (no births) | every input to lines (2), (3) and the clock | H_F |
| (iii) original K4 | the same as (ii): the write stream is a whole shadow pass, so her written tokens never read his face | H_F |
| **Word clause, both readings on record** (w-L learning; w-V learning and the value of acts) | **Met at `k4_write[words]` = 1** in EF2: the readings concern credit of her acts (CCH3, CCI3); EF2 has no model of her acts' effects and no act value, so his words written as recorded futures are "recorded disturbances" and keep the knowing route | none |
| **Broader (not on record), labelled broader** | `k4_write[words]` = 0 (his words written into nothing that lasts); his words also out of keys or E_in (`k4_words_input = off`); his words out of his half of the loss | words |

- Under (i), "weight" covers per-moment weights (evidence, write gains, replay and eviction weights), not forgetting rates (CCEE3 §7). The coverage n is lived state written with read-stream addresses and write-stream gains under (i).
- The ½ factors sampled in training are interpolations, not readings.

### 5.3 The singular evening, at every level

**Keep-criterion (what makes a moment "singular" in EF2).** Raw exceedance: any QC-passed standardised channel in the entry's key moment or box beyond the threshold, before the clip (EE5's criterion, data-side, identical live). It is **extremity in the population's units, not surprise against her own forecast** (CCEE3 G3). EF2 now computes an innovation, ‖ṽ − V̄â‖, but without a scale for it (a running scale would be a fourth state), so the common surprise statistic of CCEE3 G3 is not offered as a criterion; harness v5 may table it as "not available in EF2".

**Dilute side: one monotone function** (the corrected harness rule).
- Fixed levels ℓ ∈ {8, 4, 2}: the harness's data clip at ±2ℓ on inputs, write targets and loss targets (a monotone cap on what one moment can write). **The learned gate is overridden to 1 for exceedance-flagged entries** at these levels, so no learned near-zero weight acts on top of the cap.
- `off` (ℓ = ∞): no clip; the gate is overridden to 1 for flagged entries. **"Off" overrides every learned or fixed bound on one moment.**
- `learned`: the learned eviction gate acts freely on every entry, flagged or not. This is the only level where a learned weight can discount an extreme moment ("the near-zero form only at 'learned'").
- **The precision is not a bound on one moment.** It shrinks the gain of every moment at a well-lived address equally, whatever its size, as the Kalman gain does in EE1's certainty setting, which "off" also leaves in place. I state this so the critics can rule on it; if the operator reads lived certainty as dilution, `gain_form = plain` is the configuration that removes it, and it is trained as N-plain.

**Keep side** (harness v5's keep code → EF2's map):

| Keep code | EF2 |
|---|---|
| unset | no reserved columns (equal state) |
| level low / mid / high | λ_k = ½, ½, 1 with threshold ℓ_k = 8, 4, 4 SD |
| budget small / mid / large | R = 2, 4, 8 reserved columns of 64 |

- In the reserved columns a flagged entry is written whole: γ = 1 and μβ = ∞ (§2.4).
- **Keep with dilute (CCEE3 m4, CCEE2 H1).** Under harness v5's rule "keep never with a dilute level" the conflict does not arise. If harness v5 allows both, a flagged entry writes its **unclipped** value into the reserved columns; the clip governs ordinary writes and the loss.

**Erasing or overlaying (the owed row).**
- Erase side: the in-place revision of V at the precision-weighted gain. On a familiar address a contradicting moment is absorbed partly (gain ≥ μβ/(1 + μβ)); on a fresh one it nearly replaces.
- Overlay side: the 30-s window holds exact copies until eviction; the reserved keep columns hold a flagged moment that no ordinary revision reaches. Nothing else survives a revision. Named, not chosen.

**Nothing else is decided.** No fixed text for Claude; `send_snippets`, K9, Q36 untouched; `seek.forecast` in no handle.

---

## 6. Training data and objective

**Data.** Seamless Interaction `official_split = train`, both people, 100-ms windows through training/data/loader.py's `Windows` and EB6's session cache and chained stream iterator; evaluation on `eval_disjoint` dev and test and the `v3_split` test. Live inputs only: face_bs, presence, head, voice columns with `vad_live`, Mimi codes (last complete 80-ms frame), `stt_word_emits` and live-rebuilt text. Offline speech and word onsets are targets only. Her live sources as EE5 (her avatar's rendered ARKit weights; voice, `vad_live`, Mimi and words from the live recogniser on her Kokoro TTS audio). No data was opened.

**Objective.** L = L_pred + β·KL_fb + α·L_NCE + α_code·L_code + α_ker·L_ker [+ α_pp·L_pp], EB6's formula 2 from r_t (v2/v3 amendments: H1's linear path, 60-s lookahead, τ_max = 60 s, one gap law) and EE5's two terms. **The write is not a loss.** L_pred trains the gate, φ, values, κ_V, κ_n, b_n, **μ**, ω, the clocks, ρ, V₀ and n₀ through the forward pass.

**Why this objective makes her state carry what the Principles ask.**
- **Expectation from lived content.** Each head returns what followed moments like this: exactly within 30 s; beyond, the **precision-weighted least-squares association** of this life's writes, relaxed toward the population prior.
- **Corrected by living, protected by living.** A recurring context with a different outcome moves the shared part; a context lived often moves less per moment. L_pred pays for both: the plain delta step is too jumpy on familiar addresses and too sluggish on new ones whenever later interactions repeat familiar contexts and introduce new ones. That is why μ and the coverage rates have gradient (X3 B2's "evidence protects a memory when it is re-opened", learned rather than set).
- **Familiarity as one quantity with two uses.** nᵀφ(q) is how much of this address this life has written; it weighs the memory in the read and stiffens it on the write. Both uses are trained by the same loss.
- **Persistence and reopening.** L_pred on later interactions of a chained session pays for what survives a gap and for how quickly an old association yields when it recurs changed, which trains κ_n against κ_V.
- **Others through her own body (P3).** His tower is her tower with the same weights.
- **Emergent, unnamed structure.** Addresses, gates, the VIB code, the precision; nothing names what is written.
- **Where it stops.** Seamless has no body variables; day-to-month persistence is not identifiable (gaps are sampled). Beyond a day, `absence_clock` and the learned rates extrapolate.

---

## 7. Forward pass (30 lines after a 3-line shape header) and recipe

```python
# u, uw [B,T,2,128] read/write tokens; cfg [B,T,12]; pi, w [B,T,2]; dt, dtc, gap [B,T]; ex [B,W+T,2] flags (data)
# sch: lag-interp, box (raw box for flagged keep entries) and eviction indices, built outside autograd
# st[l] = (ring, D [B,2,H,32,64] = V - V0, n [B,2,H,64], nb_last [B,2,H,64], Fp); F re-based to 0 per chunk
def ef2_chunk(u, uw, cfg, pi, w, dt, dtc, gap, ex, sch, st, P):
    h, hw = u + P.c(cfg)[:, :, None], uw + P.c(cfg)[:, :, None]
    for l, Lp in enumerate(P.layers):
        ring, D, n, nb_last, Fp = st[l]
        x, xw = LN(h), LN(hw)
        xr = where(cfg.rates_src, xw, x)                                    # K4 (i): rates from the read stream
        rate = softplus(Lp.wf(cat(xr[:, :, 0], xr[:, :, 1], cfg)) + Lp.bf)
        F = Fp[:, None] + cumsum(-(1-gap)*dt*rate - gap*(dtc*softplus(Lp.rho) + dt*cfg.drain*Lp.dmask), 1)  # clock
        dF = F - cat(Fp[:, None], F[:, :-1], 1)
        X, Xw = cat(ring.x, x, 1), cat(ring.xw, xw, 1)                      # append-only
        k, v, kw = Lp.Wk(interp(X, sch)), Lp.Wv(box(X, sch)), Lp.Wk(interp(Xw, sch))
        vw = Lp.Wv(box(Xw, sch, raw=sch.keep_raw))                          # unclipped only for kept flagged entries
        e, kp = ex[sch.ev], ex[sch.ev] & (cfg.keep > 0)                     # flagged; flagged under keep
        g_l = sigmoid(Lp.ug(gate_in(Xw, sch, cfg)) + Lp.bg)[sch.ev]
        gam = where(e & (cfg.level != LEARNED), 1., g_l)                    # off and caps override the gate
        beta = w_ring(ring, w)[sch.ev] * exp(F - F_ago(ring, F, sch)) * gam
        f = route(phi(where(cfg.keysrc, k, kw)[sch.ev], Lp), kp, cfg.R)     # reserved / ordinary columns
        ah, al = l2n(f), f / f.amax(-1, keepdim=True)
        bn = beta * minimum(1, dt[..., None] / Lp.wbox) * sigmoid(Lp.bn)
        nb, nt = cov_scan(n, al, bn, Lp.kn*dF*rho_cols(cfg), Lp.n0)          # eq (3): prior nb, posterior nt
        s = (ah*ah/nb).sum(-1)                                              # >= 1
        mb = softplus(Lp.mu) * beta
        c = where(kp, 1/s, mb / (1 + mb*s))                                 # eq (2) gain; keep: mu*beta = inf
        lg = Lp.kV*dF[..., None]*rho_cols(cfg) + 0.5*log(nb / cat(nb_last[:, None], nb[:, :-1], 1))
        qa = l2n(phi(Lp.Wq(x) + Lp.Gneed(cfg), Lp))                          # [B,T,2 seats,H,64]
        mv, Dt = kda_chunk(qa / sqrt(nb), ah / sqrt(nb), vw[sch.ev] - mm(Lp.V0, ah), lg, c, D * sqrt(nb_last))
        h = h + Lp.Wo(read(x, k, v, F, pi, nt, mv + mm(Lp.V0, qa), Lp))     # eq (1), as EE5's read, fp32 lse
        h = h + Lp.mlp(LN(h))
        hw = write_stream_read(hw, xw, kw, vw, F, nt, Dt, nb, Lp)            # skipped when uw is u
        st[l] = (keep_last(sch, X, Xw, F, pi, w), Dt / sqrt(nb[:, -1]), nt[:, -1], nb[:, -1], F[:, -1] - F[:, -1])
    return LN(h[:, :, 0]), LN(h[:, :, 1]), st
```

`read` is EE5's lines 336–340 unchanged (window attention returning output and log-sum-exp; memory mass e^ω nᵀφ(q); `combine_lse` in fp32). `write_stream_read` repeats it on the write stream with the same k̃, v, gates and c, one extra query set.

**Kernels and engineering.**
- **`cov_scan`**: n_t = c_t ⊙ n_{t−1} + b_t, an associative scan in fp32 that also returns the prior n̄_t = n₀ + e^{κ_nΔFϱ} ⊙ (n_{t−1} − n₀).
- **`kda_chunk`**: flash-linear-attention's chunked delta rule with per-key-channel log-decay (the KDA / per-channel gated delta form), with keys k̃ = â/√n̄, β = c, log-gates lg, initial state D·diag(√n̄_last) and no stored per-step state. The log-gate's coverage part telescopes (§2.7), so cumulative gates stay within ±½ log(1/n₀) of the α-only path. **If the installed kernel rejects positive per-channel log-gates** (test T-K5), subtract the chunk's running maximum of the coverage part and add it back on the output, or use the fused recurrent kernel (arbitrary gates, slower; the memory part is < 10 % of a step).
- Seats enter as two query heads sharing k̃, v, gates and β (grouped-head form), or duplicated.
- Under `keep_singular` > 0 the kernel is called twice (ordinary and reserved columns); the blocks decouple exactly because an ordinary â is zero on reserved columns.
- F re-based per chunk; precomputed schedule (interpolation, box, eviction, flags, the raw box for kept flagged entries) outside autograd; append-only ring of the previous chunk's last W rows, detached; per-stream decimation per epoch; 0/0 guards (denominators ≥ e^ω min n₀ and ≥ 1; l2n with max(‖·‖, 10⁻⁶); log(δt + 0.01 s)).

**Unit tests (all written before training).**
- *EE5's five, kept:* `write_form = slot`, β^n = β, κ = 1 reproduces ED6; W = 0, one stream, V₀ = 0 with `gain_form = plain` reproduces a reference GDN step; n ∈ [n₀, 1] after a day-long gap; first step after reset finite; EB6's leak test.
- *CCEE2's four:* (a) `kda_chunk` and `cov_scan` against a sequential reference of lines (2)–(3), including the two-block column split, β = 0 steps and flagged keep steps; (b) a chunk boundary with F re-based equals one long chunk; (c) harness v5's row-compliance tests for the write stream (each restrictive row holds exactly); (d) grouped-head path against duplicated heads.
- *New for EF2:*
  - **T-K1 (KDN nesting):** `precision_write = kdn`, W = 0, one stream, V₀ = 0, scalar α: lines (2)–(3) equal a reference implementation of KDN eqs. 11, 12, 18, 25.
  - **T-K2 (GDN nesting):** n₀ = 1: line (2) equals GDN eq. 10 with gate μβ/(1 + μβ).
  - **T-K3 (EE5 nesting):** `gain_form = plain` equals EE5's line (2) value rows bit for bit at matched inputs.
  - **T-K4 (kernel form):** the D̃ change of variables equals the direct recurrence over ≥ 1,000 random steps with varying n̄, ϱ and gaps.
  - **T-K5 (gates):** cumulative per-channel log-gates within a chunk stay within ±½ log(1/n₀) of the α path; the installed kernel's output matches the recurrent reference with such gates.
  - **T-K6 (spectrum and norm):** on random draws, eigenvalues of I − âκᵀ in (0, 1]; operator norm 1 in the n̄-metric; ‖κ‖_{n̄} ≤ 1.
  - **T-K7 (keep):** a flagged entry under keep gives V_t â = ṽ (unclipped where harness v5 allows keep with a dilute level) and leaves ordinary columns unchanged; an ordinary entry leaves reserved columns unchanged.
  - **T-K8 (override):** at `off` and fixed caps, γ = 1 on flagged entries; at `learned` the learned γ is used.
  - **T-K9 (gradients):** gradients of the chunk kernels against autograd through the sequential reference, in fp64 on small shapes (no hand-written backward is introduced).

**Batching and truncation.** **B = 128 chained streams (the paired default; harness v5 follows, CCEE2 EE5-m3)**, chunks of 600 steps with carried, detached state, random first-chunk offsets. The write pass runs only for chunks whose sampled K4 reading or ϑ_N filters (filters sampled per chunk). Arm `whole_session`: one chunk per stream at B = 32, paired with N-full. Slow rates get gradient as in EE5 §7; μ, κ_n and b_n also get gradient through the gain of every in-chunk write.

**Optimiser and initialisation.** AdamW, learning rate ∈ {10⁻³, 3·10⁻⁴} from the gate, cosine decay, 1,000 warm-up steps, gradient clip 1.0, weight decay 0.01 (not on V₀, n₀, ω, ρ, κ, b_n, μ or gate biases). Forget rates log-spaced 1/(1 s) to 1/(10 h); ρ at 1/(1 h); κ_V = 1, κ_n = 0.3; ω as ED6; V₀ = 0; θ_n = logit(0.05); eviction-gate bias +2; sigmoid(b_n) = 1/600; e_same = e_other = 0; φ at half its maximum entropy.
- **μ = 4**, so that at the initial gate (β ≈ 0.88) a fresh address gets β_eff ≈ 0.99 and a fully covered one β_eff ≈ 0.78: EE5's behaviour near the start (EE5's β_eff = β ≈ 0.88), with familiarity protecting moderately. KDN's best μ = d_k is for its additive information write with unit keys; EF2's μ multiplies an observation precision against a bounded prior precision, so d_k is not the corresponding scale. μ is learned from there.

**Memory and time (estimates, not measured).** As EE5: activations ≈ 2–3 GB at B = 128, T = 600, bf16, per-layer checkpointing; `whole_session` ≈ 6–9 GB at B = 32; the per-channel delta kernel costs at most ≈ 2× the scalar-gate one on the memory part (< 10 % of a step). **≈ 0.8–1.7 h per epoch with one pass; ≈ 1.0–2.2 h with the write pass on about half the chunks.** One 24-GB GPU.

---

## 8. Gates, baselines, arms, decision rules, predictions, budget (written before training)

**Learnability gate.** The one rule (CCED2 G9): three passes over 2 % of sessions, ≤ 2 h, ≈ 0.07–0.12 h per run, each against the GRU with 2 seeds. Pass conditions: finite loss through day-long gaps; 2–30-s L_pred gain over the GRU within the gate's noise band or better; every alive statistic away from its degenerate end; **the amplification number below**.

**The value-amplification number** (CCEE2 EE5-m1, CCEE1 EE5-m1). Both must hold over the longest chained stream in the gate's data:
1. ‖V − V₀‖_F per head ≤ **10×** its value at 10 minutes of stream (EB6's 10× rule);
2. the **amplification ratio** ρ_amp = ‖(V − V₀)â(q)‖ / max over the last hour's writes of ‖ṽ − V₀â‖, at its 99th percentile over queries, ≤ **3** (the equilibrium of §2.5 at cosine 0.99 is 14; 3 corresponds to a ridge (1 − α)/(g s_u²) ≈ 3.7).

If either fails: first `delta_norm = sum`; then κ_V's floor raised to 10× its initial value (an arm, not a setting); then N-plain and N-slot decide whether the delta write survives.

**Alive statistics:** memory read share per head against stream length; gate mean and entropy; mean n per head against stream length (rising, not stuck at n₀ or 1 by 10 min); **β_eff per head against n (does familiarity protect: β_eff on covered addresses below fresh ones?)**; learned μ, κ_V, κ_n against initialisation; ‖V − V₀‖_F and ρ_amp; overwrite size; flagged and reserved-column read shares under keep; **the gate's value on QC-clean flagged entries against all entries at `learned`** (does selection learn to discount real extremes?); his memory's write share during her-only speech.

**Nesting baselines (one code, one setting changed).**
1. **N-plain:** `gain_form = plain` = **EE5 as published. Decisive for the K-join.**
2. **N-kdn:** `precision_write = kdn`. Decisive for the convex count against KDN's additive information.
3. **N-count-off:** β^n = β, no evidence clock (ED6's coverage). Decisive for counting.
4. **N-window:** memory off. Decisive for the memory.
5. **N-lin:** W = 0. Decisive for the exact window.
6. **N-slot:** `write_form = slot` (ED6).
7. **N-full:** W = ∞, two towers, `whole_session`.

**Arms:** `delta_norm` = linf, sum; L = 1 at matched parameters (for the cross-architecture slot-against-delta comparison with EE1/EF1 and EE3); `drain_trained` (EE5's drawn drain, gate scale, CCEE2 EE5-m4).

**General baselines** (harness, run once): GRU, Mamba-2, Gated DeltaNet, one-tower whole-session Transformer, Transformer-XL.

**Decision rules (harness v5 wording, CCEE3 G1, CCEE2 H4).**
- The primary metric is L_pred at 2–30 s on interactions k ≥ 2, scored on **unclipped targets over the shared per-stream mixture**, and **reported at every level of `innovation_bound` and every keep code side by side**. A sign flip at any level makes the result level-dependent, not a win. There is no headline level.
- A margin counts only if it exceeds twice the across-seed SD and the bootstrap 95 % half-width.
- EF2 counts only if it beats N-window and N-lin. **Its claim over EE5 needs a win over N-plain**; its claim for the convex count over KDN's needs a win over N-kdn; its claim to count needs a win over N-count-off on late interactions of long chains.
- **Across families and against general baselines**, the comparison uses the **baseline-representable slice** (`k4_write` = 1, `self_write` = 1, keep unset, D172); restrictive rows are compared within family.
- Distance to N-full is reported as the price of a bounded state.

| Changed | Predicted change |
|---|---|
| N-plain (EE5) | close where addresses are visited once or evenly. Worse on later interactions that revisit familiar contexts with noisy outcomes (familiar addresses jitter) and on contexts new to the pair (new addresses learn no faster). Larger ρ_amp |
| N-kdn | close early in a chain; on long chains its precision grows without bound and the gain falls toward zero on familiar addresses, so it adapts more slowly to a changed partner after many interactions and recovers less over gaps (its floor ω_n is the only reopening) |
| N-count-off | coverage saturates in minutes, so the gain stops depending on lived amount: close to N-plain with a smaller gate |
| N-window / N-lin | as EE5 |
| `keep_singular` at test | flagged moments read back exactly across gaps; ordinary carry falls slightly (R of 64 columns) |
| `k4_reading` (i) against (ii) | (i) keeps his face in addresses, so higher carry on his face-correlated contexts; (ii) = (iii) to within seeds |
| `partner_drain` > 0 at test | his carry falls **and his memory becomes plastic again** (lower coverage); hers unchanged under scope = his memory |
| extras off | the 2–30-s comparison with the GRU holds |

**Budget (GPU-hours, one 24-GB GPU; EF2's family only; general baselines booked by the harness).**

| Phase | Runs | Hours |
|---|---|---|
| Gate | EF2, N-plain, N-kdn, N-count-off, N-window, N-lin, N-slot, linf, sum, L = 1, × 2 learning rates; `drain_trained` | ≈ 1.6–2.6 |
| Full, 1 seed, 1 epoch | EF2, N-plain, N-kdn, N-window, N-lin, N-count-off, N-full `whole_session` (≈ 2–3) | ≈ 9–15 |
| Seeds (2 more) | EF2, N-plain, N-window | ≈ 6–12 |
| Extras off | EF2 with L_code, L_ker (and L_pp) off | ≈ 1.0–2.2 |
| L = 1 matched, full | one run | ≈ 0.8–1.7 |
| K4 phase share | inside each run's last 20 %, equal shares (harness v5); no extra runs here | 0 |
| Evaluation | EB6 §6.1, plus mass, n and β_eff against stream length, carry and reopening by gap decade, every level side by side | ≈ 1 |
| **Total** | | **≈ 20–34, central ≈ 26** |

- **Lean version** (CCEE1's third pick, ≈ 15): EF2, N-plain, N-window, N-lin, 1 seed, plus 2 seeds for EF2 and N-plain.
- **Run order:** after the harness's phase 0 and the GRU gate, the EF2 gate first: its kernels exist (with T-K5's fallback), so it is the fastest end-to-end harness check. Then EF2 → N-plain → N-kdn → N-window → N-lin → N-count-off → N-full.

---

## 9. Comparison (Rule 5)

| Operation | Shares | What EF2 adds or does differently |
|---|---|---|
| Softmax attention, Forgetting Transformer | line (1) within W; the clock in the logits | a fixed state beyond W inside the same normaliser; per-stream clocks, gap and drain; two tied towers |
| Linear attention, RetNet, Mamba-2 SSD, GLA, S4, Mamba | a matrix (or vector) state with input-dependent decay | the write corrects rather than accumulates, its step size depends on how much each address has been lived, and its mass is a bounded count; exact window above it |
| DeltaNet, Gated DeltaNet | line (2) at n₀ = 1 is GDN eq. 10 with a reparametrised gate | a per-address, lived precision preconditioning the step; relaxation to a trained prior; written only at eviction under a learned gate; lagged future-valued entries |
| Longhorn | the normalised gain β/(1 + βkᵀk), the proximal-regression reading | the proximal term is weighted by the memory's own coverage, which is state, not Euclidean |
| Kalman Delta Networks (diagonal) | the gain eq. 12 exactly (p̂ = 1/n̄, r = 1/(μβ)) | precision written by a **convex, evidence-clocked count bounded in [n₀, 1]** with its own forgetting rate, instead of KDN's additive information (unbounded above, floored by process noise); so plasticity never vanishes on long streams, and the precision row is also the read's mass inside attention's normaliser |
| Kalman Linear Attention | precision-weighted least squares | diagonal, bounded, one row shared by all values (by name only; not read) |
| Infini-attention, Schlag et al. | delta-written compressive memory with a normaliser | the normaliser is convex and counting (EE5), and now also the precision |
| Gated Slot Attention, ABC | the coverage row is one GSA slot row | it gates plasticity of the value rows, not only the read |
| LSTM, GRU | gated recurrence | exact recall within W; a d_φ × d_v binding per head whose plasticity is per address |
| Fast weights, Titans | online-gradient outer-product writes | a preconditioned (natural-gradient-like) step with a lived diagonal metric; no momentum, no deep memory |
| NTM, DNC, memory networks | content-addressed write; usage | coverage acts like DNC's usage but is continuous, convex and sets the write's step, not the allocation; no link matrix; the keep block is the operator's region |
| EE1-C (certainty map) | a delta step weighted by per-association certainty | EF2's certainty is familiarity (counts writes); EE1-C's counts confirmations via ς and is a separate stored Λ |

**Expressivity.** Within W: attention's recall over 2W entries per head. Beyond W: a d_φ-dimensional associative memory per head and stream (Zoology's fixed-state bound), with up to d_φ independent associations under correction, and **a per-address learning rate that is itself lived state**: something no fixed-gate linear recurrence (GLA, GDN, Mamba) represents, since their gates are functions of the current input only, not of the memory's history at that address.

---

## 10. What EF2 can learn that EE5 cannot, and what it still cannot

**Can:**
- learn fast where the pair has lived little and slowly where it has lived much, per address, with no schedule;
- reopen old associations as their coverage fades over absence or drain;
- reduce value amplification on familiar near-parallel keys (§2.5);
- write a kept moment exactly (zero observation noise) under the operator's keep;
- everything EE5 could (it is the `gain_form = plain` arm).

**Cannot:**
- count confirmations (agreement): its certainty rises on contradiction as on agreement (§2.6); that is EE1-C;
- represent volatility (how changeable an address is) apart from how lived it is (EF5's slot);
- open a new cause instead of revising (EF4's slot);
- retain by size, choose by content what to replay;
- recall beyond the fixed-state bound past 30 s;
- guarantee value reads within the data's range (reduced, not bounded).

---

## 11. Ingredients (X-files) and what was left out

EE5 §11's ingredients carry over (X2 I1, I2, I4, I5, I20, I24, I31; X3 A3, A7, A8, B3, B7, B8, C4, D1, D3, D4, D6; X1 S8, U1).

| New or changed ingredient | Source | Where |
|---|---|---|
| Evidence-counted gain: fast into new slots, slow into well-evidenced ones | X3 B2 (R77 CA1, R78 CB1, R85 CI1; "evidence is what protects a memory when it is re-opened") | line (2)'s ⊘n̄ |
| Write by innovation with a learned gain | X3 B1 (R123–R125) | line (2) |
| Memory carrying its own uncertainty, with a floor | X1 U10 (Fn5, R27; CF4: "Q > 0 so certainty has a floor") | n ≤ 1 gives β_eff ≥ μβ/(1 + μβ) |
| Forgetting in the variance only | X3 B6 (R86 CJ6, R87 CK6) | κ_n separate from κ_V; κ_V → 0 reachable |
| Per-slot forgetting hazard | X3 B5 | κ_V, κ_n per head and stream |
| Delta writing, unwriting on omission | X2 I9; X3 A3 | line (2) |
| Normalised gain; diagonal Kalman gain; information scaling | Longhorn eqs. 5–7; KDN eqs. 12, 21, 25 (read in the original) | line (2), μ |
| Convex count as normaliser | GSA eq. 6; EE5 | line (3) |
| Coverage as precision (the join) | CCEE1 §7 join 5, Report 130 | the design |

**Deliberately left out:**
- an innovation-dependent (Student-t) weight: it would make the certainty count agreement, but needs a scale state (a fourth line);
- KDN's additive precision write as default (unbounded above; kept as N-kdn);
- a dense or low-rank key covariance (KDN eq. 7; CCEE2's streaming-GP slot): d_φ² per head, and a fourth state;
- per-column precision per value row (one coverage row is shared by all d_v values, as KDN shares P over values);
- momentum, deep memory, per-feature decay, learned eviction order, the yield, rhythm-relative forgetting, coded turn phase (as EE5).

**What could reach Claude (nothing decided):** label-free reads for evaluation only (X3 C4): familiarity nᵀφ(q) per stream; the current plasticity β_eff at the query's address; the size of the latest corrections; per-stream rates. No text is proposed.

---

## 12. Every EE critic objection to EE5, with its repair

| # | Critic | Objection to EE5 | Repair in EF2 | Where |
|---|---|---|---|---|
| 1 | CCEE1 EE5-S1 | Line (2) hides a second update rule (V and n by two rules at two rates): four assignments by the convention's letter | The clock is a cumulative-sum primitive in the where-list; V and n each have their own line. Three lines, three assignments, no masks | equations; where-list |
| 2 | CCEE1 EE5-m1 | The memory's mean is unbounded while its mass is bounded; the guards are passive | Coverage as the diagonal precision of the value step, normalised as Longhorn/KDN (the K-join): β_eff falls on covered addresses, eigenvalues in (0, 1], non-expansive in the coverage metric; amplification reduced by the formula of §2.5 and gated by a number. Stated honestly as a reduction, not a bound | line (2); §2.2, §2.5, §8 |
| 3 | CCEE1 EE5-m2 | Coverage counts writes, not confirmations | Stated plainly: under the join certainty rises with lived amount, as in a linear-Gaussian Kalman filter; counting agreement needs an innovation weight (a fourth line, left out) | §2.6, §10 |
| 4 | CCEE1 join 5 / EF2 slot | Nesting to KDN's diagonal step and to GDN stated and tested | `precision_write = kdn` arm = KDN eqs. 11, 12, 18, 25 (T-K1); n₀ = 1 = GDN (T-K2); `gain_form = plain` = EE5 (T-K3) | §3, §7 |
| 5 | CCEE2 EE5-m1 | Value amplification needs a number in the gate | ‖V − V₀‖_F ≤ 10× its 10-min value and 99th-percentile ρ_amp ≤ 3; fallback order stated | §8 |
| 6 | CCEE2 EE5-m2 | Five unit tests against EE1's 22 | CCEE2's four (a)–(d) added, plus T-K1–T-K9 (nestings, kernel form, gates, spectrum, keep, override, gradients): 18 in all | §7 |
| 7 | CCEE2 EE5-m3 | Batch and time differ from EE6 | B = 128 is the paired default; harness v5 follows | §7 |
| 8 | CCEE2 EE5-m4 | `drain_trained` arm not booked | Booked at gate scale | §8 |
| 9 | CCEE2 EF2 slot | State what the coverage counts against EE1's C/slot count | §2.6: writes (bounded, unconfirmed) against confirmations (unbounded, ς-weighted); kin, not joinable in three lines | §2.6 |
| 10 | CCEE3 m1 | Values in a "Training default" column for operator rows; "no (stated, not chosen)" contradicts itself | Column renamed "Training"; operator rows exact given the rates say "not drawn" | §5.1 |
| 11 | CCEE3 m2 / G4 | `partner_drain` drawn in training (weights learn to undo it) | Not drawn (harness §2.7); EE5's drawn form is the `drain_trained` arm | §5.1, §8 |
| 12 | CCEE3 m3 / G2 | Word clause mapped to factor 0 | Both readings on record met at `k4_write[words]` = 1 (no credit route); factor 0 and the input/loss removals labelled broader | §5.2 |
| 13 | CCEE3 m4 | Keep and dilute act on one moment (kept value is the clipped one) | Under harness v5's "never both" rule it cannot arise; if both are allowed, flagged entries write their unclipped value to reserved columns (T-K7) | §5.3, §7 |
| 14 | CCEE3 m5 | Reading (i) filters clock rates | Rates from the read stream under (i); "rates also filtered" is a labelled broader variant (rates-source bit) | §5.2, §7 |
| 15 | CCEE3 G1 | Decisions at one side of the singular evening | Every level and keep code side by side on unclipped targets; no headline level | §8 |
| 16 | CCEE3 G3 | Five meanings of "singular" | Keep-criterion stated: raw exceedance, extremity not surprise; the common surprise statistic is not available (no innovation scale) and is said so | §5.3 |
| 17 | CCEE3 checklist / EF brief | ϑ_N has no effect without a generator of her own acts | Said: EF2 has none, so ϑ_N has no effect; listed | §5.1 |
| 18 | CCEE3 EE6 S1 / EF brief | The erasing-or-overlaying row is owed | Erase: in-place precision-weighted revision; overlay: the window's copies and the reserved keep columns | §5.3 |
| 19 | CCEE1 EE6-S1 / CCEE3 S4 / EF brief | "Dilute at ℓ" must be one monotone function; the near-zero form only at "learned" | EF2's dilute side is the harness's monotone data clip; the learned gate is overridden to 1 on flagged entries at every level except "learned"; the precision is named as lived certainty, not a per-moment bound, for the critics to rule on | §5.3, §7 |
| 20 | CCEE2 H1 / CCEE3 S1 | Keep sides parameterised differently; one keep code with per-entrant maps | EF2's map from the keep code (level × budget) to (λ_k, ℓ_k, R) | §5.3 |
| 21 | CCEE2 H4 | Primary metric over the training mixture handicaps candidates | Cross-family comparisons on the baseline-representable slice | §8 |
| 22 | CCEE3 S3 | K4 phase leans | Equal shares within the phase, per harness v5 | §8 budget |
| 23 | CCEE1 / CCEE2 / CCEE3 | EE5 is the published GSA/GDN family; what is original | The mean/mass split (EE5) and now mass = precision: one bounded, lived row that weighs the memory in the read and sets its plasticity on the write; no cited source has it | §9, §10 |

---

## 13. Risks, each with a repair

1. **μ learned large** makes β_eff ≈ 1 everywhere and EF2 collapses to EE5 (familiarity no longer protects). Repair: report μ and β_eff against n; N-plain decides whether that matters; if the loss prefers it, that is a result, not a failure.
2. **μ learned small** makes all writes weak except on fresh addresses, so the memory freezes once covered. Repair: the floor μβ/(1 + μβ) and coverage relaxation keep it plastic; the alive statistic on β_eff; κ_n has gradient through every write's gain.
3. **Metric drift** lets the Euclidean norm grow beyond the coverage-metric bound. Repair: T-K6 and the ρ_amp gate; κ_V relaxation; `delta_norm = sum`.
4. **Positive per-channel log-gates** unsupported by the installed kernel. Repair: T-K5's offset trick or the recurrent kernel; cost bounded (< 10 % of a step even at 2×).
5. **The coverage stays at n₀** (b_n learned toward 0 under short chunks): then the gain is uniform and EF2 is EE5 with a reparametrised gate. Repair: `whole_session`; report b_n; N-count-off.
6. **The gate learns to discount glitch-like extremes at "learned".** Repair: QC frames at presence 0; the logged statistic; the override at every other level.
7. **Months extrapolate** beyond the sampled day: the operator's `absence_clock` and the learned rates.

No experiments were run, no data was opened, no switch is decided, and no fixed text for Claude is proposed.
