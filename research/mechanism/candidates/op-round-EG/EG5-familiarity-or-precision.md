# EG5: familiarity or precision, neutral at "off"

**Count first.** **Three equations per arm**: (1) read, (2) values, (3) precision, each assigning exactly one stored quantity (o, V, n). The precision line has two written forms, `precision_write = count` (3c) and `precision_write = kdn` (3k). An arm uses one of them, so every arm is three lines; this is the "three per setting" convention CCEF1 and CCEF2 applied to EF1. The clock F and the stream's mean gate γ̄ are cumulative sums (primitives) in the where-list.
**Against EF2 (its parent), in one convention** (LaTeX tokens of the display lines, counted by the same script for both files; /tmp/claude-0/EG5/eq.txt): EF2 365, EG5-count 377 (**+3.3 %**), EG5-kdn 375 (**+2.7 %**). Lines (1) and (2) are EF2's symbol for symbol; all growth is line (3): +15 % (count, the scale tie μβ/(1 + μβ) in place of β^n) and +13 % (kdn, the harmonic relaxation in place of the convex one). In EF2's own convention (283 display tokens) that is ≈ 292 (+3 %). The where-list loses b_n and the box input of the eviction gate, and gains γ̄ and ζ. **Slightly longer; no line added.**

## The three equations

Two streams σ ∈ {∘ her, • him}; a reading seat s ∈ {∘, •} with the same weights in both seats; per head and layer (indices dropped). Memory of stream σ: values V^σ ∈ ℝ^{d_v×d_φ} and a precision row n^σ ∈ ℝ^{d_φ}_{>0}. The entry leaving the window at tick t has unit key â, peak-normalised key a, value ṽ and gate β_t (where-list).

$$
\textbf{(1) read}\quad o^s_t=\frac{A^s_{t,1:d_v}}{A^s_{t,d_v+1}},\;\; A^s_t=\sum_{\sigma}e^{q^s_t\cdot e_{s\sigma}}\Big[\sum_{i\in(t-W,t]}\pi^\sigma_i\, e^{q^s_t\cdot k^\sigma_i/\sqrt{d_k}+F^\sigma_t-F^\sigma_i}\,\tilde v^\sigma_i+e^{\omega}\big(n^{\sigma\top}_t\phi(q^s_t)\big)\begin{bmatrix}V^\sigma_t\,\hat a(q^s_t)\\1\end{bmatrix}\Big]
$$

$$
\textbf{(2) values}\quad V^\sigma_t=\bar V^\sigma_t-\frac{\mu\,\beta^\sigma_t\,\big(\bar V^\sigma_t\hat a-\tilde v_{1:d_v}\big)\big(\hat a\oslash\bar n^\sigma_t\big)^{\!\top}}{1+\mu\,\beta^\sigma_t\,\hat a^{\top}\big(\hat a\oslash\bar n^\sigma_t\big)},\qquad \underbrace{\bar V^\sigma_t=V^\sigma_0+e^{\kappa_V\Delta F^\sigma_t\,\mathbf 1\varrho^\top}\odot\big(V^\sigma_{t-1}-V^\sigma_0\big)}_{\text{not stored}}
$$

$$
\textbf{(3c) count}\quad n^\sigma_t=\bar n^\sigma_t+\frac{\mu\beta^\sigma_t}{1+\mu\beta^\sigma_t}\,\zeta_t\,a\odot\big(\mathbf 1-\bar n^\sigma_t\big),\qquad \underbrace{\bar n^\sigma_t=n^\sigma_0+e^{\kappa_n\Delta F^\sigma_t\,\varrho}\odot\big(n^\sigma_{t-1}-n^\sigma_0\big)}_{\text{not stored}}
$$

$$
\textbf{(3k) kdn}\quad n^\sigma_t=\bar n^\sigma_t+\mu\beta^\sigma_t\,\hat a\odot\hat a,\qquad \underbrace{\bar n^\sigma_t=\Big(e^{2\kappa_n\Delta F^\sigma_t\,\varrho}\oslash n^\sigma_{t-1}+\big(\mathbf 1-e^{2\kappa_n\Delta F^\sigma_t\,\varrho}\big)\oslash n^\sigma_0\Big)^{\odot-1}}_{\text{not stored}}
$$

Order at each tick: the clock F (cumulative sum), then (3), then (2), then (1). Line (2) uses the **prior** n̄_t (the Kalman predict value); line (1) uses the posterior n_t and V_t.

**In one sentence.** EF2's two towers, whose memory's correcting write is the diagonal Kalman step of the Kalman Delta Network in the memory's own precision metric, with that precision written either as a bounded familiarity count whose scale is tied to the gain (3c) or as KDN's own variational precision with process noise that relaxes it to a learned prior (3k); which of the two the operation is, is decided by a rule fixed before training.

---

Designer EG5, round EG, 2026-12-21. Slot (00-brief.md, EG5 row): **"Familiarity or precision, neutral at 'off'."** Deepens EF2 on CCEF1 EF2-S1 (both arms written fully, the scale tie, KDN's arm decisive, a rule to choose by data; the amplification number per head from parameters), CCEF3 S1/G1–G5 (the stream's mean gate as the "off" override; the keep code; the size-and-persistence column; one permanence-floor row), CCEF2 S1 (K4 per stream lifetime) and every minor objection (§13).

Read for this file: the EG brief; problem-core-operation.md (the 2026-12-21 decision); brief.md (Goal, Principles); the summary, the open list with its round-EA–EF context notes and Report 131 of report.md; CCEF1, CCEF2 and CCEF3 in full where they bear on EF2, and their shared sections (F1–F8, G1–G5); EF2 in full; EE5 (structure, §3, §7); harness v5 (EF3) §2–§3 for the keep code, the common criterion and the compliance tests. **In the original:** Kalman Delta Networks (Bui, Huang, Ying 2026, arXiv 2609.07816, HTML version: eqs. 11, 12, 17–18, 21, 22, 24–25 and the training-setup text; Table 5 not reached in my reading, so μ's tabled values are quoted from EF2's reading). training/data/README.md and loader.py signatures for shapes only. No data was opened.

**Private checks** (/tmp/claude-0/EG5/chk.py, chk2.py; not evidence):
- line (2)'s gain equals KDN eq. 12 with p̂ = 1/n̄, r = 1/(μβ) (error 7·10⁻¹⁶ over 1,000 draws);
- line (3k)'s posterior precision equals KDN eq. 17 with the same p̂ and r (error 9·10⁻¹⁶): **the precision the (3k) arm stores is the one its gain assumed**;
- (3k) as a Möbius (projective linear) recurrence equals the direct form (3·10⁻¹⁶); n ≥ n₀ held over 3,000 random steps (min n/n₀ = 1.000);
- the closed-form stationary precision of §2.3 against iteration (agreement to 10⁻¹² at three settings);
- the scale tie: at full coverage on a one-hot key, β_eff = μβ/(1 + μβ) exactly;
- the amplification probe of §4 for both arms (results quoted there, including where the closed form fails);
- token counts.

---

## Where-list (projections, data and named sub-expressions; none is a further equation)

Unchanged from EF2 unless marked **new** or **changed**.

- **Clock** (as EF2). F^σ_t = F^σ_0 − Σ_{τ≤t}[(1 − g_τ)δt_τ softplus(w^σ_f·[x̂^∘_τ; x̂^•_τ; c_τ] + b^σ_f) + g_τ(δt̃_τ softplus(ρ^σ) + δt_τ r^σ_drain)], a cumulative sum of a projection with no state feedback; ΔF_t = F_t − F_{t−1} ≤ 0; re-based per chunk. **Changed:** under the permanence floor (§7.8), rate ← max(rate, r_floor) on ordinary columns.
- **Streams, queries, lags, values, feature map** (as EF2): q = W_q x + G_need d (G_need zero, frozen on Seamless); lagged keys at d_h ∈ (0, 0.1, 0.5, 2, 10, 30) s; ṽ = [W_v h̄; 1] from causal box means; φ(x) = ½[softmax(W_φx); softmax(−W_φx)] ∈ Δ^{63}.
- **Addresses:** â = φ(k)/‖φ(k)‖₂; a = φ(k)/‖φ(k)‖∞; â(q) = φ(q)/‖φ(q)‖₂.
- **Prior variance along the key:** s_t = âᵀ(â ⊘ n̄_t). Count: s ∈ [1, 1/n₀]. Kdn: s ∈ (0, 1/n₀] (§2.3).
- **Observation precision μβ:** μ = softplus(θ_μ) per head, stream and layer (init 4). μβ is KDN's 1/r_t and Longhorn's β_t.
- **Value gate (changed, G1, G2).** β_t = w_{t−W} · e^{F_t − F_{t−W}} · γ_{t−W} ∈ [0, 1], with
  - **γ_i = sigmoid(u_g·[x̂_key,i; c_i] + b_g)**: the eviction gate reads the entry's **key context and the configuration only, not its box (what followed)**. It is decided before the written content is seen (G1). The box input is the arm `gate_box` (§10), at "learned" only.
  - **Override (G2).** For an entry with the harness's override flag f°_i (below) at "off" and at every cap level: **γ_i = γ̄_t**, the stream's mean gate over unflagged entries so far, without gradient:
    γ̄_t = Σ_{j≤t} γ_j(1 − f°_j) / Σ_{j≤t}(1 − f°_j), two cumulative sums per head and stream carried across chunks (initial value sigmoid(b_g)). At "learned" the gate acts freely on every entry. **γ = 1 only on the keep side.**
- **Keep (as EF2, written without infinities, CCEF1 m2).** For an entry with the keep flag f^k under a set keep code: it is routed to the R reserved columns; γ = 1; the value gain is the zero-noise limit κ = (â ⊘ n̄)/s, selected by a `where` on the flag (never computed as μβ = ∞), so V_tâ = ṽ exactly; its ṽ is built from the unclipped box. Line (3) sees it as an ordinary entry at γ = 1 (finite μβ).
- **Evidence clock (count arm):** ζ_t = min(1, δt_t/w_h), w_h the head's box width. **Scale tie (new, CCEF1 S1(d)):** the count's increment is μβ/(1 + μβ)·ζ, which replaces EF2's β·sigmoid(b_n). b_n is gone.
- **Process noise (kdn arm, new):** ω_t = (1 − e^{2κ_nΔF_tϱ}) ⊘ n₀: the process noise accumulates with the clock and its stationary precision is the learned prior n₀ (§2.3). KDN's free noise head is the sub-arm `kdn_noise = free`.
- **Rates:** κ_V, κ_n = softplus(·) > 0 per head and stream; ϱ_j = 0 on reserved columns under `keep.decay = exempt`, 1 elsewhere.
- **Priors:** V₀ (learned), n₀ = sigmoid(θ_n) ∈ (0, 1) per column, ω learned log-scale.
- **Configuration vector** c_t ∈ ℝ^{17} (changed): EF2's 12 (`self_write`, `k4_write` × 4, log(δt + 0.01 s), g_t, r_drain, 1/ℓ, keep level, k4 key-source bit, rates-source bit) plus the "learned" bit, the keep budget code, the `keep_criterion` bit, the `keep.decay` bit and the permanence-floor code (harness v5's u, mapped).
- **Harness flags (changed, data and decoder side, never from the memory):**
  - **override flag f°:** the harness's **common statistic** (the shared decoder's 0.1-s normalised surprise z̄², harness v5 §3.2) at or above the stream's running 99th percentile at any frame of the entry's key moment or box. Defined at every level, keep set or not (CCEF3 m1). Logged.
  - **keep flag f^k:** the drawn criterion statistic (common z̄², or the **own** statistic: the largest |standardised value| of any QC-passed channel in the key moment or box, before the clip) at or above the drawn level's percentile (§7.3). Both are available at eviction, 30 s after the key moment (CCEF2 m3).
- **Read vector to the harness:** r_t = LN(h^{∘,L}_t).

**Standard primitives.** Matrix products, exp, log, softmax, sigmoid, softplus, max, LayerNorm, L2 and L∞ normalisation, elementwise division and reciprocal, a stated MLP (128 → 768 → 128, GELU, pre-LN residual), linear interpolation in time, a causal box mean, a ring buffer of W ticks, cumulative sums, an affine scan (3c) and a 2×2 projective linear scan (3k, KDN eqs. 19–20).

**Honest count.**
- Three display lines per arm, each assigning one stored quantity: o, V, n. V̄ and n̄ are underbraced and not stored.
- γ̄ is a stored statistic without gradient written by a cumulative sum, as F is. It enters only the gate of flagged entries at "off" and caps. Under CCEB1's convention a cumulative sum is a primitive; I count it with F, not as a line. CCEG1 should rule; if it is counted, the repair costs nothing: γ̄ becomes the constant sigmoid(b_g) at the stream's start (the gate's prior value), which is also "an ordinary moment's gate" but less exactly.
- The write stream is the same lines on filtered inputs, not a fourth line.

---

## In words

- **Two weight-tied towers with an exact recent past** (EF2, EE5): over the last 30 s each head matches the present against moments d_h ago in both people's streams and returns what followed, under a per-stream forget clock.
- **What lasts is corrected by a Kalman step in the memory's own metric.** When an entry leaves the window, the memory reads its expectation at the entry's address and moves it toward what followed; the step is divided by the prior precision at that address. Where much has been lived, the step is small; where little, large.
- **The one open question of the family is what that precision is.**
  - **Familiarity (3c):** a bounded count in [n₀, 1] that rises each time an address is written, by an amount tied to the write's own Kalman gain at a fully covered address, and relaxes toward a learned floor. Plasticity never falls below μβ/(1 + μβ).
  - **Precision (3k):** the Kalman Delta Network's posterior precision: each write adds its observation precision along its key, and process noise returns the variance toward the prior's on the clock. Plasticity falls like one over the number of writes until process noise balances it, at a level the clock sets per head.
  - The trained data decides between them by a rule written below (§3).
- **The same row is the memory's mass in the read.** Under (3k) the read is then a precision-weighted fusion of the window's estimate and the memory's; under (3c) it is a familiarity-weighted one.
- **What the operator may keep out or in** is unchanged from EF2 (K4 readings; a reserved block where a flagged moment is written whole). What changed: at "off" a flagged moment now counts as an ordinary one (γ̄), not more.

---

## 1. Primary sources, read in the original

- **Kalman Delta Networks** (arXiv 2609.07816, read this round in the HTML version).
  - Eq. 11 (diagonal predict): p̂_t = α_t² ⊙ p_{t−1} + ω_t.
  - Eq. 12: κ_t = (p̂_t ⊙ k_t)/(r_t + Σ_i p̂_{t,i} k²_{t,i}); eq. 24 restates it with the pre-write predictive covariance.
  - Eqs. 17–18 (reverse-KL projection onto diagonal Gaussians, "online mean-field variational update"): p_{t,i} = (p̂⁻¹_{t,i} + k²_{t,i}/r_t)⁻¹, i.e. p_t = (p̂_t⁻¹ + u_t)⁻¹ with u_t = k_t ⊙ k_t / r_t.
  - Eq. 21 (information scaling): u_t = (μ/r_t) k_t ⊙ k_t; μ = 1 is the variational update; μ = d_k offsets the 1/d_k dilution of normalised dense keys.
  - Eqs. 19–20: the per-channel covariance scan as a Möbius recurrence.
  - Eq. 22: α_t = σ(W_α x_t + b_α); **ω_t = softplus(W_ω x_t + b_ω)**; r_t = r_min + softplus(w_rᵀx_t + b_r), with **r_min = 0.01** and W_ω = 0 at initialisation (isotropic process noise) in their training setup; a learned scalar initial covariance per head.
  - Eq. 25: S_t = (I − κ_tk_tᵀ) diag(α_t) S_{t−1} + κ_t v_tᵀ.
  - **On boundedness, in their words:** process noise "places a floor under the uncertainty, so the gain never vanishes"; without it (GKA) "the covariance contracts monotonically, the gain along observed directions shrinks toward zero". No formal steady-state result is given.
  - **Consequence (CCEF1 S1 confirmed in the original):** EF2's statement that KDN's precision write is "unbounded above" is wrong whenever ω > 0. In precision form the predict step is n̂ = 1/(α²/n + ω) < 1/ω for every n, so n_t < 1/ω_t + μ/r_t. KDN's noise head is a softplus with no floor, so the bound is per step and can be loose; (3k) ties ω to the clock and the prior (§2.3), which gives both a lower bound (n ≥ n₀) and a finite stationary value.
- **Longhorn** (arXiv 2407.14207 v5, eqs. 5–7), as EF2 read it: the normalised gain β/(1 + βkᵀk) and the proximal regression reading.
- **Gated DeltaNet** eq. 10, **Gated Slot Attention** eq. 6, **Forgetting Transformer**, **Schlag et al. 2021**, **Infini-attention**: as read and cited in EE5 §1 and EF2 §1; not re-read.

---

## 2. The two precision forms, each written fully

Line (2) is the same in both arms. With P̄ = diag(1/n̄) and r = 1/(μβ), κ = μβP̄â/(1 + μβs) is KDN eq. 12 exactly (checked), and line (2) is the minimiser of ‖(V − V̄)diag(n̄)^{½}‖²_F + μβ‖Vâ − ṽ‖² (Longhorn eq. 5 in the n̄-metric; EF2 §2.1, re-derived by CCEF1). The error map's non-unit eigenvalue is 1/(1 + μβs) ∈ (0, 1]: no reflection. These hold for any positive n̄, so they hold in both arms.

### 2.1 Arm K (3k): KDN's precision, the self-consistent arm

- **What it is.** Variance form, p = 1/n, p₀ = 1/n₀, α = e^{κ_nΔFϱ}:
  - predict: p̂ = α²p + (1 − α²)p₀, i.e. p̂ = p₀ + α²(p − p₀). This is KDN eq. 11 with **ω = (1 − α²)p₀**: an Ornstein–Uhlenbeck predict in which the variance relaxes toward the prior's variance on the memory's own clock;
  - update: 1/p = 1/p̂ + μβ â ⊙ â. This is KDN eqs. 17–18 with r = 1/(μβ) and information scale μ′ = 1.
  - In precision form these are line (3k).
- **Self-consistency (CCEF1 S1(c)).** After the write, the Gaussian posterior precision along each column is n̄ + μβâ² (KDN eq. 17). Line (3k) stores exactly that (checked to 9·10⁻¹⁶). So the precision line (2) assumed at this write is the precision the next write will use: "coverage is certainty" holds as a filter, not only as a metric.
- **Information scale μ′.** KDN finds μ′ = d_k best in its language-model setting. Here μ′ = 1, because μ already scales the observation precision against the prior precision (EF2 §7), and a second scale would let the stored precision differ from the posterior again. The sub-arm `kdn_mu = learned` (μ′ = softplus(θ′), init 1) is run at gate scale only and labelled "information-scaled, not self-consistent at μ′ ≠ 1".
- **Free process noise.** KDN's eq. 22 noise head is the sub-arm `kdn_noise = free`: ω_t = δt_t·softplus(w_ω·[x̂; c] + b_ω) per head, added to the tied term. Gate scale only.
- **Value decay against variance decay.** KDN's eq. 25 decays the values and the variance by one α. Here κ_V and κ_n are separate (EF2's "forgetting in the variance only", X3 B6). KDN's tie, κ_n = κ_V, is reachable by learning and is the unit test T-E3.

### 2.2 Arm C (3c): the bounded familiarity count, scale tied to the gain

- **What it is.** EF2's convex count, with its increment's scale tied to the gain at a fully covered address: β^n = μβ/(1 + μβ)·ζ (CCEF1 S1(d)). At n̄ ≡ 1 and a one-hot key, β_eff = κᵀâ = μβ/(1 + μβ) (checked). The count therefore rises, at most, by the fraction of the address that a fully covered write would itself revise. b_n, EF2's free scale, is gone; EF2's untied form is the arm N-count-free (gate scale).
- **What it is not (CCEF1 S1(a)).** It is not the posterior precision the gain assumes: after a write the posterior along the key is n̄ + μβâ², while (3c) adds at most μβ/(1 + μβ)·ζ·(1 − n̄) and saturates at 1. The count is a **familiarity metric**: a bounded, lived row that sets the step (the proximal reading is exact) and the read's mass. The Kalman reading is exact for the gain at the step, not for line (3c). The file says so wherever it says "precision" of this arm.
- **Its advantage over K is not boundedness** (both are bounded, §2.3). It is that the floor on plasticity, μβ/(1 + μβ), does not depend on the clock, so a head with a slow clock stays plastic on its familiar addresses; and that one row in [n₀, 1] serves the read and the write with no scale to learn.

### 2.3 Bounds in each arm

| | Arm C (3c) | Arm K (3k) |
|---|---|---|
| Range of n | [n₀, 1] at every clock, gap and number of writes (convex mix, increment ≤ 1 − n̄) | **n ≥ n₀** (n̄ is a harmonic mix of n and n₀, and the increment is ≥ 0; checked) |
| Upper bound | 1 | per step: n < n₀/(1 − α²) + μβ; under a write at full gate on one column every tick the **stationary value** is n* = ½[(n₀ + μβ) + √((n₀ + μβ)² + 4μβα²n₀/(1 − α²))] (closed form; checked). Finite at every positive clock rate. On reserved columns at `keep.decay = exempt` (α = 1) it grows by the kept writes only |
| Gain along a written key, fully lived | β_eff ≥ μβ/(1 + μβ): **a floor independent of the clock** | β_eff → μβ/(n* + μβ) at the stationary value: **a floor set by the clock**. At initialisation (μβ = 3.5, κ_n = 0.3, writes every tick): ≈ 0.45 on a 1-s head, ≈ 0.011 on a 10-h head |
| Gain at a fresh address | μβ/n₀/(1 + μβ/n₀) ≈ 0.99 at init | the same |
| Read mass nᵀφ(q) | in [n₀, 1]·‖φ‖₁: no 0/0 (as EE5) | ≥ n₀‖φ‖₁: no 0/0; above by n*; ω absorbs the scale |
| Kernel form (EF2 §2.7) | cumulative per-column log-gates within ±½ log(1/n₀) ≈ ±1.5 of the α path | within ±½ log(n*/n₀) (≈ ±4.4 at a 10-h head at init): chunk-maximum subtraction in T-K5 |
| Over a long gap | n̄ → n₀ (familiarity forgotten) | p̂ → p₀ (variance returns to the prior's) |

**Non-expansion (CCEF1 m1).** At a fixed metric, r ↦ r(I − âκᵀ) has norm exactly 1 in the n̄-metric and ‖κ‖_{n̄} ≤ 1 in both arms, so ‖V − V₀‖_{n̄} ≤ α‖·‖ + ‖v′‖ gives a bound ‖v′‖_max/(1 − α) **on columns with α < 1**. On reserved columns at `keep.decay = exempt` (α = 1) that bound does not apply; there each kept write is an exact replacement (V â = ṽ), so the reserved block's norm is bounded by the largest kept ‖ṽ‖ along its addresses. Between metrics the norms differ by at most √(n_max/n₀): √(1/n₀) under C, √(n*/n₀) under K. No bound over arbitrarily drifting metrics is claimed; §4 and the gate watch it.

### 2.4 What each arm's precision counts (the honest limit, both arms)

Neither arm counts agreement. In C the count rises per write; in K the precision rises by μβâ² per write whatever the innovation (KDN eq. 17 does not read it). A contradicting write moves V more than an agreeing one but raises precision equally. Counting confirmations needs an innovation-dependent weight (EE1-C's ς), which would make the precision read the written moment's size, and is left out here for that reason as well as for length.

---

## 3. The rule that chooses between them (written before training)

`precision_write` is an **engineering arm chosen by the comparison**, not an operator configuration (it decides how the operation is built, not how far one moment may move her). The rule:

1. **Eligibility.** An arm enters the choice only if it passes the learnability gate (finite loss through day-long gaps; every alive statistic away from its degenerate end, in particular β_eff on covered addresses below β_eff on fresh ones and n not stuck at n₀) and the data amplification number (‖V − V₀‖_F ≤ 10× its 10-minute value; ρ_amp ≤ 3, §4). If one arm fails, the other is chosen. If both fail, EF2's fallback order applies (`delta_norm = sum`, then a raised κ_V floor as an arm, then N-plain and N-slot decide whether the delta write survives).
2. **Primary.** L_pred at 2–30 s on interactions k ≥ 2 of `eval_disjoint` dev, unclipped targets, the shared per-stream mixture, 3 seeds per arm. An arm wins if its mean is better by more than **max(2 × the across-seed SD, the bootstrap 95 % half-width over interactions)** **and** the sign is the same at every `innovation_bound` level, every keep code side, and both values of `keep_criterion` and `keep.decay`. A sign flip at any of them makes the primary result level-dependent: no winner from rule 2.
3. **Secondary, only if rule 2 gives none.** On the paired long run (L = 1,200, CCEF2 m5): L_pred at 2–30 s on late interactions (k ≥ 4) of chains with at least four interactions, and the carry after gaps ≥ 10 min (the first 60 s after each such gap, by gap decade). Same margin and sign rule, both metrics in the same direction.
4. **Tie.** If neither rule 2 nor rule 3 decides, **arm K is kept**, because its stored precision is the one its gain assumed (self-consistency), so every later statement about "certainty" in this family is true as written. Arm C stays in the second wave. This tie-break is engineering and labelled; it decides no switch.
5. **What each outcome means, fixed now.** If C wins, n is a familiarity metric and the read's mass is familiarity: the file's word "precision" for arm C is withdrawn in the report. If K wins, n is a posterior precision and the read is a precision-weighted fusion of window and memory.
6. **The scale tie** (C against N-count-free) and the sub-arms `kdn_mu`, `kdn_noise` are decided at gate scale by rule 2's margin on the gate's own metric; they are not booked as full runs unless they win there.

---

## 4. Amplification per head, from parameters alone (CCEF1 m3, CCEF2 m4)

**The object.** Conflicting values on near-parallel keys (cosine c, s_u² = (1 − c)/2) drive the read along the difference direction toward x* = ‖v‖√(2/(1 − c)), 14‖v‖ at c = 0.99. EF2's approximation x/x* ≈ 1/(1 + R), R = (1 − α)/(g s_u²), gives the ridge.

**From parameters alone, per head h** (no data):
- α_h^max = exp(−κ_{V,h} · r_h^min · 0.1 s), with r_h^min = softplus(b_{f,h} − ‖w_{f,h}‖₂ · X_max) the slowest clock rate the head can produce (X_max: the bound on its input norm, LayerNorm gains times √d plus the bounded configuration entries), and r_floor if the permanence floor is set;
- g_h^max = μ_h/(n₀,h^min + μ_h): the largest effective gain at β = 1 (a fresh direction, n = n₀), valid in both arms since n ≥ n₀ in both;
- **R_h^min = (1 − α_h^max)/(g_h^max s_u²)** at c = 0.99, and Â_h = 1/(1 + R_h^min).

**What my probe found, honestly** (/tmp/claude-0/EG5/chk2.py; two alternating keys at c = 0.99, β = 1, μ = 4, iterated to equilibrium; not evidence):

| 1 − α per write | 1/(1 + R) with g^max | arm C, iterated | arm K, iterated |
|---|---|---|---|
| 10⁻⁴ | 0.98 | 0.985 | 0.983 |
| 10⁻³ | 0.83 | 0.87 | 0.94 |
| 1.6·10⁻² | 0.24 | 0.34 | 0.66 |
| 5·10⁻² | 0.09 | 0.19 | 0.36 |

- **The closed form under-predicts at moderate ridge, and badly for arm K**, because K's precision grows along the shared direction of the two keys and stays low along their difference, so the gain along the difference stays near the fresh gain while the shared direction is stiffened. Arm C saturates in both directions and is nearly isotropic. That is a real difference between the arms: **arm K is more amplification-prone on near-parallel conflicting keys at equal clock rates**, and it is a prediction (§10).
- **Repair (the number used):** the per-head amplification number Â_h is computed by **iterating that head's own lines (2)–(3) on the fixed two-key probe** (c = 0.99, unit targets of opposite sign, β = 1, the slowest clock rate α_h^max) from the trained parameters, for as many writes as the longest stream has, and reading |Vu|/x*. It uses no data and is exact for the probe; it is not a supremum over all inputs, and the file does not call it a bound. The closed-form R_h^min is reported beside it as CCEF1's object.
- **At initialisation the slow heads amplify fully in the probe** (1 − α ≈ 3·10⁻⁶ per write at 10 h; Â ≈ 1 in both arms): EF2 §2.5's finding, now per head. The probe is a worst case (a conflict at every tick for the whole stream), which data rarely produce. So the **gate's pass condition stays the data measures** (‖V − V₀‖_F ≤ 10× its 10-min value; ρ_amp ≤ 3 at the 99th percentile over queries, with ρ_amp's denominator taken over the **stream's whole history so far**, CCEF2 m4). The parameter number is reported per head beside it, for both arms, and every head with Â_h > 0.21 (the probe ratio that corresponds to ρ_amp = 3) has its memory read share reported. Rule 1 of §3 reads only the data measures.

---

## 5. Nestings (each pinned by a unit test, §9)

| Setting | Result |
|---|---|
| `gain_form = plain` (β â in place of κ) | **EE5 exactly** (N-plain). Arm, not an operator row (§7.2). |
| n₀ = 1 (both arms: n ≡ 1 under C; under K n ≥ 1 and s ≤ 1) | under C: Gated DeltaNet eq. 10 on Hedgehog features with gate μβ/(1 + μβ) (W = 0, one stream, V₀ = 0). |
| arm K, W = 0, one stream, V₀ = 0, scalar α, ω = (1 − α²)/n₀ | **KDN's diagonal step** (eqs. 11, 12, 18, 25) with tied process noise, μ′ = 1 (T-E1). With `kdn_noise = free` and κ_n = κ_V: KDN with its own noise head (T-E3). |
| arm C, N-count-free (β^n = β·sigmoid(b_n)) | **EF2 exactly.** |
| arm C, N-count-off (β^n = β, no evidence clock) | ED6's coverage (via EE5). |
| `write_form = slot`, β^n = β, κ = 1 | ED6. |
| W = ∞ | two-tower Forgetting-Transformer attention (N-full). |
| κ_V → 0 (learnable) | forgetting in the variance only (X3 B6). |

**Against EF1's code base.** EG5 is the non-map family (CCEF2: "EF2 ≈ EF1 C/delta with a bounded convex count in place of the separately stored Λ"; kin, not joinable, since n with Λ is a fourth state). Arm K makes the kinship exact in one respect: EF1-C/delta's Λ adds ς-weighted evidence without bound and relaxes by the certainty line; arm K adds μβâ² (no ς) and relaxes harmonically to n₀. It shares with EF1: the decoder, E_in, the harness's u layout, the common criterion, the K4 selection by per-stream `where`, the test conventions and a live parity test (T-L1).

---

## 6. Shapes, parameters, state, cost

**Defaults.** L = 3 layers, d = 128, H = 6 heads, d_k = d_v = 32, d_φ = 64, W = 300 ticks, lags (0, 0.1, 0.5, 2, 10, 30) s, c_t ∈ ℝ^{17}; R ∈ {2, 4, 8} reserved columns when keep is set.

| Parameter, per layer | Shape | Count |
|---|---|---|
| W_q, W_k, W_v | 3 × 128 × 192 | 73,728 |
| W_o (+ bias) | 192 × 128 + 128 | 24,704 |
| W_φ per head | 6 × 32 × 32 | 6,144 |
| e_same, e_other | 2 × 6 × 32 | 384 |
| ω | 2 × 6 | 12 |
| forget gate w_f, b_f | 2 × 6 × (256 + 17) + 12 | 3,288 |
| **eviction gate u_g, b_g (changed: key context and c only)** | 2 × 6 × (128 + 17) + 12 | **1,752** |
| ρ | 12 | 12 |
| κ_V, κ_n (b_n removed) | 2 × 2 × 6 | 24 |
| θ_μ | 2 × 6 | 12 |
| V₀, θ_n | 2 × 6 × 33 × 64 | 25,344 |
| two LayerNorms | 4 × 128 | 512 |
| MLP 128 → 768 → 128 | | 197,504 |
| **Per layer** | | **333,420** |
| **Core: 3 layers + c projection (17 × 128 = 2,176)** | | **≈ 1.002 M** (EF2 1.006 M) |

Sub-arms add: `kdn_mu` 12 per layer; `kdn_noise = free` 2 × 6 × (128 + 17 + 1) = 1,752 per layer; `gate_box` 1,536 per layer. Outside the core: E_in, W_z, the decoder, the codebook-0 head (0.26 M), as EF2.

**State per stream pair, live.** Memories (V, n): 3 × 2 × 6 × 33 × 64 = **76,032 numbers (fp32), as EF2**; γ̄'s two sums: 72; window and token ring ≈ 1.18 M (fp16); clocks 36. ≈ 1.25 M numbers, 2.6 MB (≈ 4.9 MB with a filtered write stream). Arm K stores n in fp32 like C; its range up to n* is far from fp32 limits.

**Inputs / outputs per tick.** Both people's E_in tokens [2, 128] (read stream; the write stream when filtered), c_t [17], presence π [2], weights w [2], δt, δt̃, g, override and keep flags [2] each. Output r_t [128] and his top token for the harness head.

**Cost per tick.** EF2's ≈ 3.6 M multiply-adds (≈ 7.2 M with the write pass). Arm K's projective scan is 4 multiply-adds per column against the affine scan's 2: < 0.1 % of a step. γ̄: 4 per head and stream. **≈ 3.6 M per tick, both arms.**

---

## 7. Configurations (nothing decided here)

"Training" says how a row is drawn. For operator rows whose effect is exact given the trained rates, "not drawn". No value in this section is a chosen default for any switch.

### 7.1 Rows

| Configuration | What it sets in EG5 | Training |
|---|---|---|
| `absence_clock` (`own.time`) | δt̃ on gap ticks: how window, values **and precision** age while no interaction runs. Under C familiarity relaxes to n₀; under K the variance returns to p₀. Either way plasticity reopens | the harness's gap law |
| `partner_drain` (`mourn.drains`), separate row | r^•_drain: extra fade of **M^• = (V^•, n^•)** and his window entries on gap ticks | not drawn (exact given the rates); EE5's drawn form is the arm `drain_trained` |
| `drain_precision` (sub-row of `mourn.drains`) | whether the drain also lowers his precision row (his old addresses become plastic again) or leaves n^• unchanged and fades only V^•. "Yes" is the record's neutral scope ("every memory and coefficient specific to him", CCI3; CCEF3 §2), labelled as such; neither value is chosen | not drawn; both exact |
| `partner_drain_scope` | his memory at every layer; layer 0 only (his alone); or also M^∘ − M^∘₀ | not drawn |
| `partner_memories` | one M^• for all partners, or one per partner with a shared M₀ | not drawn (one partner on Seamless) |
| `self_write` | factor on w^∘ | harness's {0, ½, 1} |
| `need_acts_stored` (ϑ_N) | her stream in the write stream: need-free, realised or mixed. **No effect in EG5** (no generator of her own acts) | not drawn; listed |
| `need_query` | G_need: a deficit enters q only | zero, frozen |
| `k4_reading`, `k4_write`, `k4_words_input` | §7.4 | the K4 phase, per stream lifetime |
| `innovation_bound` | §7.2 | the harness's draw, equal shares |
| `keep_singular` (level, budget, `keep_criterion`, `keep.decay`) | §7.3 | the harness's keep code |
| `keep_vs_drain` (= EF2's `keep_reaches_drain`) | whether `partner_drain` reaches the reserved columns of M^• | not drawn; both exact; no default |
| permanence floor, `keep_vs_floor` | §7.8 | as the harness draws it |
| prior pull on means | §7.9 | placement only |
| `pp_head` | EE4's point-process head on r_t | off (not an operator row) |
| `memory_rebuild` | replay the stored feature streams through lines (2)–(3) under new weights (Principle 7) | n/a |
| **Engineering arms, chosen by the comparison, not operator rows** | `precision_write` ∈ {count, kdn} (§3); `gain_form` ∈ {precision, plain}; `write_form`; `delta_norm`; `gate_box`; `kdn_mu`; `kdn_noise` | §10 |

**`gain_form` is struck as an operator offer** (CCEF3 m4, §7.2). EF2 offered `gain_form = plain` to the operator "if the operator reads lived certainty as dilution". CCEF3 ruled that lived precision is not a bound on one moment: the gain is linear in the moment's size, uses the prior precision, and does not discount the moment by itself. `gain_form` is an arm (N-plain), decided by §10's rule like `precision_write`. The operator's way to have a moment written whole is the keep side (zero observation noise), which exists.

### 7.2 The singular evening, dilute side (`innovation_bound`), with G1 and G2

| Level | Data side (shared with every entrant) | Write side in EG5 | Gate on override-flagged entries |
|---|---|---|---|
| **off** | no clip | identity: what is written is linear in the moment's size | **γ̄** (an ordinary moment's gate) |
| **learned** | no clip | identity | the learned gate γ (reads key context; under the `gate_box` arm also the box) |
| **8, 4, 2** | the harness's data clip at ±2ℓ on inputs, write targets and loss targets, for read and write streams alike | the same clip: a monotone cap at 2ℓ population SD on what one moment writes (Huber on the identity); kept entries excepted (§7.3) | **γ̄** |

- **Reference of z in EG5.** EG5 writes no residual in standardised units (values are learned projections), so the cap acts on the population-standardised content, as for the baselines. I take the shared ±2ℓ clip (CCEF2's recommendation in its B2 row) rather than a second clip at ±ℓ on the write stream only, so that one dilute function serves both streams and no write pass is needed at cap levels under D172. The harness's compliance test for EG5 then reads "capped at 2ℓ". This is harness engineering for EG6 to table, not an operator setting.
- **G1: no learned quantity reads the written moment's own size.**
  - The per-moment weights are γ (the gate) and the gain's dependence on n̄. The gate now reads only the entry's key context and c, not its box: it is decided before what followed is seen. n̄ is the prior, so the gain never reads the moment. μ is per head.
  - **The invariance test (T-G1, EF5's V6 for this file):** at "off", for every entry, ∂γ/∂(box) = 0; for every override-flagged entry, γ = γ̄ and ∂β/∂(the entry's key and box inputs) = 0; the written content's derivative with respect to the moment's standardised size stays away from 0 beyond 10 SD (the harness's "off" test).
  - **What is not a per-moment weight, stated:** the window's clock factor e^{F_t − F_{t−W}} and the forget rates read every frame, including the moment's own. They are dynamics shared by every entry evicted at that tick, under CCEE3 §7's ruling that rates are not "weights" for reading (i). An extreme frame can speed the clock for the whole window. That is logged (the forget rate on override-flagged frames against all frames) and listed in G5's column (§7.5); it is not removed, because masking it would remove the clock's purpose.
- **G2: an ordinary moment's gate, not 1.** EF2 set γ = 1 on flagged entries at "off", above the ≈ 0.88 an ordinary entry gets at initialisation, which made a flagged moment count for more (CCEF3 S1). Now γ̄. γ = 1 belongs to the keep side only. Because the gate reads only context, the override matters for entries whose **key moment** itself is extreme; for box-only extremes the default gate already cannot see the size.
- **Learned against off.** In EG5 "learned" differs from "off" only on override-flagged entries (γ free against γ̄) and, under `gate_box`, by the box input. This corrects harness v5's assumed "learned ≡ off" for EF2 (CCEF2 B2).
- **Logged:** γ on QC-clean override-flagged entries against all entries at "learned"; the clipped share per channel at each level.

### 7.3 The keep side (`keep_singular`), harness v5's one code (G3, G4)

| Keep code | EG5 |
|---|---|
| unset | no reserved columns (state identical to the keep-free model) |
| level low / mid / high | the stream's running **99th / 99.9th / 99.99th percentile** of the drawn criterion statistic (high = rarer), from the 15 % point of training on |
| budget small / mid / large | R = 2 / 4 / 8 reserved columns of 64 |
| `keep_criterion` common / own | common: the harness's z̄² (shared decoder's 0.1-s normalised surprise); own: the largest |standardised value| of a QC-passed channel in the key moment or box, before the clip. Both drawn ½/½; neither is a default |
| `keep.decay` exempt / ages | ϱ = 0 / 1 on the reserved columns: under "exempt" the kept values (and, in arm K, their precision) do not relax; under "ages" they relax at the head's learned rates. **The level no longer sets decay** (CCEF2 m2, CCEF3 m3) |

- **One rule for keep with a cap (G3).** Keep is drawn independently of ℓ. A moment that crosses the keep criterion is written into the reserved columns with its **unclipped** content (the raw box), at γ = 1 and the zero-noise gain; a moment below it is clipped at ±2ℓ and gated as in §7.2. One moment is kept or diluted, never both. "Keep never with dilute" is gone from this file (CCEF3 m5).
- **Erasure inside the reserved block:** a later kept moment at the same address replaces the earlier one exactly; ordinary entries never address reserved columns. In arm K the reserved columns' precision rises by μβâ² per kept write (finite), so their read mass grows with the number of kept moments; under "ages" it is bounded by n*.
- **Accumulated (non-singular) content keepable?** No: keep acts per entry.

### 7.4 K4: readings on record, drawn per stream lifetime (CCEF2 S1)

**Draw.** The reading is a lifetime setting of a stream, drawn from the data seed at equal shares among D172, (i), (ii), (iii) labelled forms, **only for streams born in the K4 phase** (the last 20 % of steps; streams alive at its start keep D172 for their remaining life, CCEF2 F4). The write pass runs for the whole life of those streams. During the phase the write pass is computed for every stream in the batch and selected per stream with `where` (a D172 stream's write output equals its read output, test T-L2), so no sub-batching is needed.

| Reading | Objects computed from the filtered write stream | His groups filtered |
|---|---|---|
| D172 | none; one pass. Nothing maximises his expressions: L_pred predicts them; no act is chosen or scored | none |
| (i) target only | per-moment weights and targets: ṽ, γ, β (hence μβ and the gain), the precision increment; **from the read stream:** keys and addresses â, a, the clock rates. Key-source bit 1, rates-source bit 0 | H_F at `k4_write` |
| (i), rates also filtered | as above with the clock rates from the write stream. **Labelled broader than (i)** | H_F |
| (ii) any write; (ii-a) = (ii-b) (no births) | every input to lines (2), (3) and the clock | H_F |
| (iii), her targets kept | as (ii): the write stream is a whole shadow pass. **Labelled narrower than (iii) in its target half:** her recorded futures, which his face moved, still enter as targets | H_F |
| (iii), her targets excluded | as (ii), and her stream's write targets are also removed (w^∘ = 0 on the write stream): **faithful on recorded data, at the cost that her memory learns nothing**. Neither (iii) form is chosen | H_F, and her targets |
| **Word clause, both readings on record** | **met at `k4_write[words]` = 1**: the readings concern credit for her acts (CCH3, CCI3); EG5 credits no act | none |
| broader (not on record), labelled broader | `k4_write[words]` = 0; `k4_words_input = off`; his words out of his half of the loss | words |

Each row has its compliance test (harness v5 §2.3), including one for each (iii) form (CCEF3 EF3-m1).

### 7.5 Size and persistence (G5), per arm

What "off" leaves to the operation, for the harness's column:

| | What a larger moment does to its own persistence at "off" |
|---|---|
| Arm C | **neutral:** its precision increment ignores its size, its content enters linearly, and it is overwritten at the gain its address's familiarity sets. At a fresh address it nearly replaces; at a familiar one it is absorbed to at least μβ/(1 + μβ) |
| Arm K | **neutral** in the same sense (KDN eq. 17 does not read the innovation). At a fresh address it nearly replaces; at a long-lived address on a slow head it is absorbed weakly (gain down to ≈ μβ/n*), so a large moment there moves her less than the same moment on a fast head |
| Both | an extreme frame can raise the forget rate for the whole window (dynamics, §7.2), which shortens every evicted entry's weight, its own included. Logged |
| At a cap level | the moment's content is capped at 2ℓ; its persistence is the same as at "off" |
| Under keep | exact in the reserved block; lasts by `keep.decay` |

### 7.6 Erasing or overlaying (the owed row; `cause_birth` has no place here)

- **Erase side:** the in-place revision of V at the precision-weighted gain, in both arms.
- **Overlay side:** the 30-s window's exact copies until eviction; the reserved keep block, which no ordinary revision reaches.
- Nothing else survives a revision. `cause_birth` (EF4's lever) has no object in EG5: there are no causes. Named, not chosen.

### 7.7 `seek.forecast`, L27, handles to Claude

- `seek.forecast` and L27: **no handle.** EG5 chooses no act and scores none. Structural guard, as for EF6: a code test that no module outside the read consumes V or n, and no gradient reaches keys or gates from any act-selection or draft-scoring path (T-S1).
- **What could reach Claude (nothing decided, no text):** label-free reads for evaluation only: familiarity or precision nᵀφ(q) per stream; the current plasticity β_eff at the query's address; the size of the latest corrections; per-stream rates. `send_snippets`, K9 and Q36 are untouched. **No fixed text for Claude is proposed.**

### 7.8 One permanence-floor row, with `keep_vs_floor` (CCEF3 EF3-m4)

- **The row** ("how permanent anything can become", under one name for every entrant). In EG5 its map: a floor r_floor on the clock rate of ordinary columns (rate ← max(rate, r_floor)), so values relax toward V₀ and precision toward n₀ at least that fast. "none" means the learned rates alone. The levels are the harness's.
- **Not on this row:** arm C's n ≤ 1 and arm K's finite stationary precision. Each is the operation's own law (G5, CCEF3 §7.2), the same in every setting of the row.
- **`keep_vs_floor`:** whether the floor also reaches the reserved columns under `keep.decay = exempt` (floor over keep) or not (keep over floor). **No default.** Both values exact given the trained rates.
- **Training:** drawn as harness v6 draws the row (one slot in c_t); if v6 does not draw it, live only, and its live effect is then outside the trained distribution, which the report states.

### 7.9 The prior pull on means (placement only)

In EG5 the pull is the relaxation of V toward V₀ (κ_V on the clock) and of n toward n₀. It is trained at its learned rate; that is the training value, not a setting chosen for the switch. With the pull removed, V − V₀ persists apart from overwrites, and the non-expansion bound of §2.3 no longer holds (α = 1 on every column), so boundedness would rest on the delta write alone. Nothing is chosen.

### 7.10 Switches with no place in EG5

`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `ache.ages`, `attn.feeds`, `omission.stings`, K4b, K9/Q36, `send_snippets`, habit exponents, `disclose.valued`, guests' templates: EG5 has no act generator, no bond variable, no need and no per-person enrolment, so none of these has an object here. Each stays open; nothing in this file is a value for any of them.

---

## 8. Training data and objective

**Data.** Seamless Interaction `official_split = train`, both people, 100-ms windows through training/data/loader.py's `Windows` and EB6's session cache and chained stream iterator; evaluation on `eval_disjoint` dev and test and the `v3_split` test. Live inputs only (face_bs, presence, head, voice columns with `vad_live`, Mimi codes of the last complete 80-ms frame, `stt_word_emits`, live-rebuilt text); offline speech and word onsets are targets only. Her live sources as EE5. No data was opened.

**Objective.** L = L_pred + β·KL_fb + α·L_NCE + α_code·L_code + α_ker·L_ker [+ α_pp·L_pp], EB6's formula 2 from r_t, with **τ_max = 60 s** for the loss horizons (CCEF2 F1), the primary metric at 2–30 s, and the **60–120 s band reported only**, not trained on (CCEF2 F8). **The write is not a loss.** L_pred trains the gate, φ, values, κ_V, κ_n, μ, ω, the clocks, ρ, V₀ and n₀ through the forward pass. **1 epoch** (1.0·10⁸ processed steps) for every run; a second epoch only for the final pick, under the pre-registered trigger (its dev L_pred falls by more than one seed SD over the last 20 % of epoch 1) (CCEF2 F2).

**Why this objective makes her state carry what the Principles ask.**
- **Expectation from lived content:** each head returns what followed moments like this, exactly within 30 s and, beyond, as the precision-weighted association of this life's writes relaxed toward the population prior.
- **Protected by living, reopened by absence:** L_pred on later interactions pays both for stability on familiar contexts and for speed on new ones, so μ, κ_n and n₀ have gradient; the two arms are two hypotheses about how that protection should accrue (bounded familiarity against Kalman precision), and the data choose (§3).
- **One quantity with two uses:** nᵀφ(q) weighs the memory in the read and stiffens it on the write; both uses are trained by the same loss.
- **Others through her own body (P3):** his tower is her tower with the same weights.
- **Emergent, unnamed structure:** addresses, gates, the VIB code, the precision. Nothing names what is written; no situation, behaviour or emotion category appears in the mechanism.
- **Where it stops:** Seamless has no body variables; persistence beyond a day is not identifiable (gaps are sampled); `absence_clock` and the learned rates extrapolate.

---

## 9. Forward pass (30 lines after a 3-line shape header) and recipe

```python
# u, uw [B,T,2,128] read/write tokens (data clip at ±2ℓ; raw box for kept entries in sch); cfg [B,T,17]; pi, w [B,T,2]; dt, dtc, gap [B,T]
# fo, fk [B,W+T,2]: harness override flag (z̄² ≥ stream p99) and keep flag (drawn criterion at drawn level); sch built outside autograd
# st[l] = (ring, D [B,2,H,32,64] = V − V0, n [B,2,H,64], nb_last, Fp, gs [B,2,H,2] sums for γ̄); P.arm ∈ {count, kdn}
def eg5_chunk(u, uw, cfg, pi, w, dt, dtc, gap, fo, fk, sch, st, P):
    h, hw = u + P.c(cfg)[:, :, None], uw + P.c(cfg)[:, :, None]
    for l, Lp in enumerate(P.layers):
        ring, D, n, nb_last, Fp, gs = st[l]
        x, xw = LN(h), LN(hw)
        rate = maximum(softplus(Lp.wf(cat(*where(cfg.rates_src, xw, x).unbind(2), cfg)) + Lp.bf), cfg.r_floor)
        F = Fp[:, None] + cumsum(-(1-gap)*dt*rate - gap*(dtc*softplus(Lp.rho) + dt*cfg.drain*Lp.dmask), 1)
        dF, X, Xw = F - cat(Fp[:, None], F[:, :-1], 1), cat(ring.x, x, 1), cat(ring.xw, xw, 1)
        k, v, kw = Lp.Wk(interp(X, sch)), Lp.Wv(box(X, sch)), Lp.Wk(interp(Xw, sch))
        kp = fk[sch.ev] & cfg.keep_on                                        # kept entries
        vw = Lp.Wv(box(Xw, sch, raw=kp))                                     # unclipped box only if kept (G3)
        gl = sigmoid(Lp.ug(cat(interp(Xw, sch)[sch.ev], cfg[sch.ev])) + Lp.bg)  # G1: key context and cfg, no box
        gbar, gs = cum_mean(gl.detach(), ~fo[sch.ev], gs)                    # γ̄: mean gate of unflagged entries
        gam = where(kp, 1., where(fo[sch.ev] & (cfg.level != LEARNED), gbar, gl))   # G2
        beta = w_ring(ring, w)[sch.ev] * exp(F - F_ago(ring, F, sch)) * gam
        f = route(phi(where(cfg.keysrc, k, kw)[sch.ev], Lp), kp, cfg.R); ah, al = l2n(f), f / f.amax(-1, keepdim=True)
        mb, rc = softplus(Lp.mu) * beta, Lp.kn * dF[..., None] * rho_cols(cfg)    # rho_cols: 0 on exempt reserved cols
        if P.arm == 'count': nb, nt = affine_scan(n, Lp.n0, rc, (mb/(1+mb))[..., None] * minimum(1, dt[..., None]/Lp.wbox) * al)  # (3c)
        else:                nb, nt = mobius_scan(n, Lp.n0, rc, mb[..., None] * ah * ah)                                          # (3k)
        s = (ah*ah/nb).sum(-1); c = where(kp, 1/s, mb/(1 + mb*s))            # (2); keep: zero-noise limit, no inf
        lg = Lp.kV*dF[..., None]*rho_cols(cfg) + 0.5*log(nb / cat(nb_last[:, None], nb[:, :-1], 1))
        qa = l2n(phi(Lp.Wq(x) + Lp.Gneed(cfg), Lp))
        mv, Dt = kda_chunk(qa/sqrt(nb), ah/sqrt(nb), vw[sch.ev] - mm(Lp.V0, ah), lg, c, D*sqrt(nb_last))
        h = h + Lp.Wo(read(x, k, v, F, pi, nt, mv + mm(Lp.V0, qa), Lp))     # (1), EE5's read, fp32 lse
        h = h + Lp.mlp(LN(h))
        hw = write_stream_read(hw, xw, kw, vw, F, nt, Dt, nb, Lp)            # selected per stream; = h for D172
        st[l] = (keep_last(sch, X, Xw, F, pi, w), Dt/sqrt(nb[:, -1]), nt[:, -1], nb[:, -1], F[:, -1]-F[:, -1], gs)
    return LN(h[:, :, 0]), LN(h[:, :, 1]), st
```

**Kernels and engineering.**
- `affine_scan` (3c): n_t = c_t ⊙ n_{t−1} + b_t in fp32, returning n̄_t.
- `mobius_scan` (3k): in variance form p = z₁/z₂ with z_t = M_t z_{t−1}, M_t = [[α², (1 − α²)p₀], [bα², 1 + b(1 − α²)p₀]], b = μβâ² (KDN eqs. 19–20); renormalise z₂ = 1 at every sub-chunk to keep fp32 range; returns n̄_t and n_t.
- `kda_chunk`: flash-linear-attention's chunked delta rule with per-key-channel log-decay, keys â/√n̄, β = c, log-gates lg, initial state D·diag(√n̄_last). **Kernel flags (CCEF2 minor 1):** in-kernel L2 normalisation of q and k **off** (‖k̃‖² = s is not 1); positive per-channel log-gates kept in fp32 inside the sub-chunk exponentials; chunk-maximum subtraction of the coverage part (needed in arm K, ±4.4). If the installed kernel fails T-K5, the fused recurrent kernel (the memory part is < 10 % of a step).
- `cum_mean` returns γ̄ per entry from the carried sums and updates them.
- Seats as two query heads sharing k̃, v, gates and β; under keep, the kernel is called on ordinary and reserved columns separately (the blocks decouple exactly).

**Unit tests (all written before training).**
- *EF2's 18, kept* (EE5's five; CCEE2's (a)–(d); T-K1…T-K9), with T-K1 now against KDN with tied noise, T-K8 replaced by T-G2, and T-K7 checked in fp64 to 10⁻¹² (CCEF1 m2).
- *New:*
  - **T-E1 (arm K = KDN):** W = 0, one stream, V₀ = 0, scalar α: lines (2)–(3k) equal a reference KDN step (eqs. 11, 12, 18, 25) with ω = (1 − α²)/n₀, μ′ = 1.
  - **T-E2 (self-consistency):** under arm K the stored n after a write equals the reverse-KL diagonal posterior precision of the step's own gain (KDN eq. 17), to 10⁻¹².
  - **T-E3 (KDN's tie):** `kdn_noise = free`, κ_n := κ_V: equals KDN with its own noise head.
  - **T-E4 (scale tie):** arm C at n̄ ≡ 1, one-hot key: the count increment's scale equals β_eff.
  - **T-E5 (bounds):** arm C: n ∈ [n₀, 1]; arm K: n ≥ n₀ and n ≤ the closed-form n* under steady writing; both over day-long gaps and 10⁵ random steps.
  - **T-E6 (Möbius scan):** `mobius_scan` equals the direct recurrence over ≥ 1,000 random steps, including gaps and exempt columns.
  - **T-G1 (invariance at "off", G1):** the derivatives of §7.2.
  - **T-G2 (override, G2):** at "off" and caps an override-flagged entry's γ equals γ̄ (the stream's mean of unflagged entries, no gradient); at "learned" it is the learned γ; γ = 1 only for kept entries.
  - **T-A1 (amplification probe):** the per-head probe of §4 reproduces a sequential reference.
  - **T-L1 (live parity):** the state after a chunked training forward equals the state after the live per-tick path, including γ̄, n, the flags' percentiles and the reserved block, over a chained stream with gaps.
  - **T-L2 (write-stream selection):** under D172 the selected write output equals the read output bit for bit.
  - **T-S1 (`seek.forecast` guard):** §7.7.
  - The harness's row-compliance tests for every row EG5 implements, including both (iii) forms, `keep.decay`, the keep-with-cap rule and `keep_vs_floor`.

**Batching and truncation.** B = 128 chained streams, chunks of 600 steps with carried, detached state, random first-chunk offsets; K4 readings per stream lifetime (§7.4). Arm `whole_session`: one chunk per stream at B = 32, paired with N-full. Long run: L = 1,200 for arm C, arm K and N-plain.

**Optimiser and initialisation.** As EF2: AdamW, learning rate ∈ {10⁻³, 3·10⁻⁴} from the gate, cosine decay, 1,000 warm-up steps, gradient clip 1.0, weight decay 0.01 (not on V₀, n₀, ω, ρ, κ, μ or gate biases). Forget rates log-spaced 1/(1 s) to 1/(10 h); ρ at 1/(1 h); κ_V = 1, κ_n = 0.3; θ_n = logit(0.05); eviction-gate bias +2; μ = 4 in both arms (at β ≈ 0.88: fresh β_eff ≈ 0.99; arm C covered ≈ 0.78; arm K after one full write ≈ 0.50, after N writes ≈ 1/(N + 1) until n*).

**Memory and time (estimates, not measured).** As EF2 (CCEF2 F6, F7): 2–4 GB at B = 128, T = 600, bf16, per-layer checkpointing; `whole_session` 6–9 GB at B = 32; **1.0–2.2 GPU-hours per epoch** on one 24-GB GPU, both arms.

---

## 10. Gates, baselines, arms, predictions, budget (written before training)

**Learnability gate** (CCED2 G9): three passes over 2 % of sessions, ≤ 2 h, ≈ 0.07–0.12 h per run, each against the GRU with 2 seeds. Pass: finite loss through day-long gaps; 2–30-s L_pred gain over the GRU within the gate's noise band or better; alive statistics away from their degenerate ends; the data amplification measures of §4 (the parameter probe reported per head).

**Alive statistics:** memory read share per head against stream length; gate mean and entropy, and γ̄; mean n per head against stream length (arm C: rising, not stuck at n₀ or 1 by 10 min; arm K: rising toward n*, not stuck at n₀); **β_eff on covered against fresh addresses**; learned μ, κ_V, κ_n against initialisation; ‖V − V₀‖_F, ρ_amp and the probe Â_h; the gate on QC-clean override-flagged entries against all entries at "learned"; the forget rate on override-flagged frames against all frames; flagged and reserved-column read shares under keep; his memory's write share during her-only speech.

**Nesting baselines (one code, one setting changed).**
1. **Arm K against arm C: the decisive pair** (§3).
2. **N-plain** (`gain_form = plain`, EE5): decisive for preconditioning.
3. **N-count-free** (EF2's untied scale): decides the scale tie (gate scale).
4. **N-count-off:** decisive for counting.
5. **N-window** (memory off), **N-lin** (W = 0): decisive for the memory and the window.
6. **N-slot**, **N-full** (W = ∞, `whole_session`).

**Arms (gate scale):** `delta_norm` = linf, sum; L = 1 at matched parameters (full run once); `gate_box` (box input at "learned" only); `kdn_mu = learned`; `kdn_noise = free`; `drain_trained`.

**General baselines** (the harness, run once): GRU, Mamba-2, Gated DeltaNet, one-tower whole-session Transformer, Transformer-XL.

**Decision rules (harness wording).** Primary metric as §3 rule 2, reported at every `innovation_bound` level, every keep code, both criteria and both `keep.decay` values side by side, with no headline level; margins as §3. EG5 counts only if its chosen arm beats N-window and N-lin; its claim for preconditioning needs a win over N-plain; across families and against general baselines, the baseline-representable slice (`k4_write` = 1, `self_write` = 1, keep unset, D172); the 60–120 s band reported beside, never in a rule.

| Changed | Predicted change (written before training) |
|---|---|
| arm K against arm C | close early in a chain. On long chains K's gain on familiar addresses of slow heads falls toward μβ/n*, so after a long lived history it follows a change in the pair's statistics more slowly on those heads, and recovers more after gaps (its variance returns to p₀). K amplifies more on near-parallel conflicting keys (§4). Which is better on the primary metric is the open bet |
| N-plain (EE5) | worse on later interactions that revisit familiar contexts with noisy outcomes and on contexts new to the pair; larger ρ_amp |
| N-count-free | close to arm C if the learned b_n lands near the tie; otherwise coverage saturates at a speed unrelated to the gain |
| N-count-off | close to N-plain with a smaller gate |
| N-window / N-lin | as EE5 |
| `keep_singular` at test | kept moments read back exactly across gaps under "exempt"; fade at the learned rate under "ages"; ordinary carry falls slightly (R of 64 columns) |
| `k4_reading` (i) against (ii) | (i) keeps his face in addresses: higher carry on his face-correlated contexts; (ii) ≈ (iii, her targets kept) within seeds; (iii, her targets excluded) loses her memory's carry |
| `partner_drain` > 0 at test | his carry falls; with `drain_precision` = yes his memory also becomes plastic again |
| "off" against "learned" | differs only on override-flagged entries (and under `gate_box`) |

**Budget (GPU-hours, one 24-GB GPU, 1 epoch; EG5's family only; general baselines and harness phase 0 booked by the harness).**

| Phase | Runs | Hours |
|---|---|---|
| Gate | arm C, arm K, N-count-free, N-plain, N-count-off, N-window, N-lin, N-slot, linf, sum, L = 1, `gate_box`, `kdn_mu`, `kdn_noise`, each × 2 learning rates; `drain_trained` (29 runs) | ≈ 2.0–3.5 |
| Full, 1 seed | arm C, arm K, N-plain, N-window, N-lin, N-count-off (6 × 1.0–2.2); N-full `whole_session` (2–3) | ≈ 8–16 |
| Seeds (2 more) | arm C, arm K, N-plain | ≈ 6–13 |
| Long pair, L = 1,200 | arm C, arm K, N-plain | ≈ 2.2–4.5 |
| Extras off | the chosen arm with L_code, L_ker (and L_pp) off | ≈ 1.0–2.2 |
| L = 1 matched, full | one run | ≈ 0.8–1.7 |
| K4 phase | write pass for phase-born streams (≈ ×1.5–1.9 on ≈ 20 % of steps) inside the runs above | ≈ 1.5–3 |
| Evaluation | EB6 §6.1, plus n and β_eff against stream length, carry by gap decade, the probe per head, every level side by side, the 60–120 s band | ≈ 1–1.5 |
| **Total** | | **≈ 23–45, central ≈ 32** |

- **Lean version (≈ 13–26, central ≈ 18):** gate; arm C, arm K, N-plain, N-window, N-lin at 1 seed; 2 more seeds for arms C and K; the K4 phase; evaluation. The long pair is cut first, then N-plain's seeds.
- Against EF2's 20–34 (central 26): +6 central, all of it arm K's seeds and the long pair, which CCEF1 and CCEF2 asked for.
- **Run order:** after the harness's phase 0 and the GRU gate, EG5's gate (existing kernels, so the fastest end-to-end check of the harness); then arm C → arm K → N-plain → N-window → N-lin → N-count-off → N-full; seeds; long pair; §3's rule; extras off with the chosen arm.

---

## 11. Comparison with existing operations (Rule 5)

| Operation | Shares | What EG5 adds or does differently |
|---|---|---|
| Softmax attention, Forgetting Transformer | line (1) within W; the clock in the logits | a fixed state beyond W inside the same normaliser, weighted by a lived familiarity or precision row; per-stream clocks, gap and drain; two tied towers |
| Linear attention, RetNet, GLA, Mamba-2 SSD, S4, Mamba | a matrix state with input-dependent decay | the write corrects rather than accumulates; its step size is a function of how much each address has been lived (state, not input); its read mass is that same row |
| DeltaNet, Gated DeltaNet | line (2) at n₀ = 1 is GDN eq. 10 | a per-address lived preconditioner; relaxation to a trained prior; written at eviction under a context gate; lagged future-valued entries |
| Longhorn | normalised gain, proximal reading | the proximal metric is lived state |
| **Kalman Delta Networks** | arm K **is** KDN's diagonal step (gain eq. 12, precision eqs. 17–18, decay eq. 25) | process noise tied to the clock and to a learned prior precision, so n ≥ n₀ and a finite stationary value per head; the precision is also the read's mass inside attention's normaliser (precision-weighted fusion of window and memory); a bounded familiarity alternative (arm C) chosen against it by data; per-stream clocks over gaps |
| Kalman Linear Attention | precision-weighted least squares | diagonal, one row shared by all values (by name only; not read) |
| Infini-attention, Schlag et al. | delta-written compressive memory with a normaliser | the normaliser is the precision (K) or a bounded count (C) |
| Gated Slot Attention, ABC | the count row is one GSA slot row | it gates the value rows' plasticity, not only the read |
| LSTM, GRU | gated recurrence | exact recall within W; a d_φ × d_v binding per head whose plasticity is per address and lived |
| Fast weights, Titans | online outer-product writes | a preconditioned (natural-gradient-like) step with a lived diagonal metric; no momentum or deep memory |
| NTM, DNC, memory networks | content-addressed writes; usage | the count or precision acts like DNC's usage but continuous and setting the write's step, not the allocation; no link matrix; the keep block is the operator's region |
| EF1-C/delta (the first pick) | a certainty-weighted delta step | EF1's Λ counts ς-weighted confirmations in a separate stored state; EG5's precision is the read's mass and counts writes; kin, not joinable in three lines |
| EF5 (changeability), EF4 (causes) | per-association rates; filing apart | EG5 cannot represent changeability apart from lived amount, nor a new cause; joins refused (four assignments) |

**Expressivity.** Within W: attention's recall over 2W entries per head. Beyond W: a d_φ-dimensional associative memory per head and stream, with a per-address learning rate that is itself lived state; no fixed-gate linear recurrence (GLA, GDN, Mamba) represents that, since their gates depend on the current input only. Arm K adds that the memory's weight against the window is its posterior precision, which no published KDN layer has (KDN has no window or mass).

---

## 12. Ingredients (X-files) and what was left out

EF2 §11's ingredients carry over (X2 I1, I2, I4, I5, I9, I20, I24, I31; X3 A3, A7, A8, B1, B2, B3, B5, B6, B7, B8, C4, D1, D3, D4, D6; X1 S8, U1, U10).

| New or changed ingredient | Source | Where |
|---|---|---|
| Evidence-counted gain: fast into new addresses, slow into well-evidenced ones | X3 B2 (R77 CA1, R78 CB1, R85 CI1) | line (2), both arms |
| Memory that carries its own uncertainty, with a floor on plasticity | X1 U10 (Fn5, R27; CF4: "Q > 0 so certainty has a floor") | arm K's process noise; arm C's μβ/(1 + μβ) |
| Forgetting in the variance only | X3 B6 (R86 CJ6, R87 CK6) | κ_n separate from κ_V |
| Write by innovation with a learned gain | X3 B1 (R123–R125) | line (2) |
| KDN's diagonal gain, variational precision, process noise, per-channel decay | KDN eqs. 11, 12, 17–18, 22, 25 (read in the original) | line (2), line (3k) |
| Convex count as normaliser | GSA eq. 6; EE5 | line (3c) |
| Coverage as precision | CCEE1 join 5 (Report 130); EF2 | the family |
| Weights decided before the moment is seen; invariance test | CCEF3 G1 (EF5's V6) | the gate's input; T-G1 |
| An ordinary moment's gate at "off" | CCEF3 G2 | γ̄ |

**Deliberately left out:** an innovation-dependent (Student-t) weight on the precision (it would make the precision read the moment's size, and needs a scale state); KDN's dense covariance (d_φ² per head, a fourth state); per-value-row precision; momentum, deep memory, learned eviction order; the box input of the gate as default (kept as an arm at "learned" only).

---

## 13. Every EF critic objection against EF2, with its repair

| # | Critic | Objection | Repair in EG5 | Where |
|---|---|---|---|---|
| 1 | CCEF1 S1(a) | The convex count is not the posterior precision its own gain assumes | Arm C is named a familiarity metric throughout; the Kalman reading is claimed only for the gain; arm K stores the posterior precision exactly (T-E2) | §2.1, §2.2, §3 rule 5 |
| 2 | CCEF1 S1(b) | KDN's precision is bounded when process noise is positive; EF2 said unbounded | Corrected from the original (KDN: process noise "places a floor under the uncertainty"); n < 1/ω + μβ per step; with tied noise, n ≥ n₀ and the closed-form stationary n* | §1, §2.3 |
| 3 | CCEF1 S1(c) | Put the KDN arm in the gate beside the count and decide by data; KDN's is the self-consistent one | Both arms written fully as (3c) and (3k); both in gate, full runs, seeds and long pair; a pre-registered rule (§3) with the tie going to K | equations; §3; §10 |
| 4 | CCEF1 S1(d) | If the count is kept, tie its scale: β^n = μβ/(1 + μβ)·min(1, δt/w) | Line (3c) carries the tie; b_n removed; EF2's untied form is N-count-free (gate) | line (3c); T-E4 |
| 5 | CCEF1 m1 | Non-expansion needs α < 1; reserved columns at exempt have α = 1 | Bound stated on columns with α < 1; reserved block bounded by the largest kept ‖ṽ‖ (exact replacement) | §2.3 |
| 6 | CCEF1 m2 | Keep as μβ = ∞ must not be computed with infinities | `where` on the keep flag selects the limit gain (â ⊘ n̄)/s; fp64 test V â = ṽ to 10⁻¹² | where-list; §9 (T-K7) |
| 7 | CCEF1 m3 | Amplification is reduced, not bounded; state a per-head number from parameters alone | CCEF1's ridge R_h^min from parameters, plus a per-head probe iterating the head's own lines from trained parameters (no data); the closed form shown to under-predict, especially in arm K, and said so | §4; T-A1 |
| 8 | CCEF2 S1 | K4 filters sampled per chunk; a reading must be a lifetime setting | Drawn per stream lifetime, only for streams born in the K4 phase; write pass for their whole life; per-stream `where` | §7.4 |
| 9 | CCEF2 minor 1 | Kernel assumptions (in-kernel L2 norm; positive gates) | Both flags in T-K5; chunk-max subtraction; recurrent fallback | §9 |
| 10 | CCEF2 minor 2; CCEF3 m3 (G4) | The keep level sets decay | Level → percentile only; `keep.decay` → ϱ ∈ {0, 1} | §7.3 |
| 11 | CCEF2 minor 3; CCEF3 m2 | The common criterion is available (harness, decoder) | Common z̄² as a precomputed flag beside the own statistic; drawn ½/½ | where-list; §7.3 |
| 12 | CCEF2 minor 4 | ρ_amp over "the last hour" | Over the stream's whole history so far | §4 |
| 13 | CCEF2 minor 5 | Long run not booked | L = 1,200 for arm C, arm K, N-plain | §10 |
| 14 | CCEF2 F1, F2, F8 | τ_max, epochs, the 60–120 s band | τ_max = 60 s; 1 epoch with the trigger; band reported, not trained | §8 |
| 15 | CCEF2 F4, F5 | K4 phase mid-life; sub-batching | Phase-born streams only; per-stream `where` | §7.4 |
| 16 | CCEF2 B2 rows | "learned ≡ off" false for EF2; ±ℓ against ±2ℓ | Stated exactly what "learned" changes (override-flagged entries, `gate_box`); one shared clip at ±2ℓ, compliance read as "capped at 2ℓ" | §7.2 |
| 17 | CCEF3 S1 (G2) | Override γ = 1 at "off" counts a flagged moment more than an ordinary one | γ̄, the stream's mean gate over unflagged entries, no gradient; γ = 1 only under keep; T-G2 | where-list; §7.2 |
| 18 | CCEF3 G1 | No learned quantity may read the written moment's own size at "off" | The gate reads key context and c only; invariance test T-G1; the clock stated as dynamics and logged | where-list; §7.2 |
| 19 | CCEF3 m1 | Flag threshold undefined when keep is unset | Override flag = common statistic at the stream's 99th percentile, at every level, harness-owned, logged | where-list |
| 20 | CCEF3 m4; §7.2 ruling | `gain_form = plain` offered as an operator configuration | Struck: an engineering arm (N-plain); the operator's whole-moment write is the keep side | §7.1 |
| 21 | CCEF3 m5 (G3) | "Never both" premise | The joint rule is the only rule: kept moments unclipped, others clipped | §7.3 |
| 22 | CCEF3 G5 | Size against persistence must be shown | A column per arm | §7.5 |
| 23 | CCEF3 EF3-m4 | One permanence-floor row with `keep_vs_floor` | EG5's map of the row (a floor on the clock rate), `keep_vs_floor` with no default; n ≤ 1 and n* stated as the operation's law, not the row | §7.8 |
| 24 | CCEF3 EF3-m1; EF1-m2 | (iii)'s target half; its test | Two labelled forms, neither chosen, each with a test | §7.4 |
| 25 | CCEF3 §2, §12 | The drain also lowers his coverage | Sub-row `drain_precision`, "yes" labelled as the record's neutral scope, nothing chosen | §7.1 |
| 26 | CCEF3 §7.5 (applied here) | `seek.forecast` "off" should hold by construction | Code guard T-S1 (no handle exists) | §7.7 |
| 27 | CCEF3 checklist | ϑ_N, Claude text | No effect (no act generator); no text | §7.1, §7.7 |

---

## 14. Risks, each with a repair

1. **Arm K's gain collapses on slow heads** (μβ/n* ≈ 0.01 at init), so the slow memory stops learning after its first hour. Repair: μ, κ_n and n₀ have gradient through every write; the alive statistic on β_eff by head; rule 1 excludes an arm with stuck statistics; `kdn_noise = free` at gate scale.
2. **Arm K amplifies more on near-parallel conflicting keys** (§4). Repair: the data measures in rule 1; the probe per head; `delta_norm = sum`; arm C if K fails.
3. **Arm C's tied count saturates within seconds on short-box heads** (ζ = 1 when δt ≥ w_h), so the gain stops depending on lived amount there. Repair: κ_n relaxation; N-count-free decides whether the tie costs anything; report n by head.
4. **γ̄ drifts with training** (the gate changes). Repair: it is a running mean of the current gate by construction, so "ordinary" always means ordinary under the current weights; logged.
5. **The key-context gate loses selection the box gave.** Repair: `gate_box` at "learned" only; if it wins there, that is reported beside the switch as what selection by outcome buys, without entering "off".
6. **Metric drift in arm K** (wider range of n). Repair: T-K6 per arm; chunk-max subtraction; κ_V relaxation.
7. **Months extrapolate** beyond the sampled day: the operator's `absence_clock` and the learned rates; stated, not repaired.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
