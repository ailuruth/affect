# EJ2: the coupling state, Bayesian under masks

Designer EJ2, round EJ, 2026-12-21. Deepens EI3 (op-round-EI/EI3-dyadic-coupling-state.md). Slot: row EJ2 of op-round-EJ/00-brief.md: certainty per write group, with certainty per person as the lean arm; reset only at a life's birth, with new partners through the `partner_maps` row; validity-weighted filters and the autocast boundary; the `regressor = inverse` arm (EI5's inverse reading as the regressor), written and counted; the lattice with EH1-C written as flags; `pull_form = rw` beside stabilised forgetting; the equal-parameter comparison restated; hosted on code base v5.

## Count and length, first

- **Three equations**, written below as three display lines: (1) the coupling, (2) its certainty per write group, (3) the read. The gain shared by (1) and (2) is an unstored sub-expression, written out in both lines. Γ̄ and Σ̄ are underbraced and not stored. The lag filters are a stated linear recurrence (two of them per channel, a value sum and a validity sum, then an elementwise ratio; §"Objects"). The evidence and rate heads are linear heads on the shared context followed by one named primitive (CCEB1's convention, as kept by CCEC1–CCEI1). Nothing else is a function outside the three lines.
- **Longer than EI3.** Counted with CCEH1's token script (copied unchanged from /tmp/claude-0/CCEI1/len.py to /tmp/claude-0/EJ2/), over this file's display blocks and EI3's, on one footing:

  | Line set (CCEH1's footing) | Tokens | This design against it |
  |---|---|---|
  | **this design: (1), (2), (3)** | **360** (121 + 98 + 141) | — |
  | **EI3 as written (the parent)** | 307 (97 + 79 + 131) | **+17 % (longer)** |
  | CCEI1's ruled comparator, EH1-C/slot with its predict written out (cslot.md) + EH1's read | 269 | +34 % |
  | EH1-C, (1C), (2C), (3) | 354 | +1.7 % |
  | **the `regressor = inverse` arm**, its regressor written out as an underbraced sub-expression of (3) (block (xR) below) | 360 + 122 = **482** | +57 % against EI3; against this design's own main arm with its regressor written out the same way (block (xP), 53 tokens): 413 → 482, **+17 %** |
  | the pull-form table (sf, rw, info) as a per-setting table of closed forms that counts with line (2) | +85 if counted | (2) is displayed in its sf form; rw and info are where-list rows of the same line |

  **In short: three equations, 17 % longer than EI3.** All of the growth is the repair CCEI1 asked for: the write mask moves from the innovation into the evidence, per row in (1) and per write group in (2), and the read's variance takes each row's group certainty. No line was added. Dropping the bin index h from both files (a notation only) gives 300 against 251, the same +19 %.

---

## The three equations

Per horizon bin h ∈ {1…7} (EH1's bins, edges 0, 0.1, 0.5, 1, 2, 5, 15, 60 s); persons in absolute order (∘ her, • him); rows r = (person, channel) of both persons, 130 per bin; **write groups g**, each a set of rows that share one write weight (below); one pooled dyadic writer per bin and step.

$$
\textbf{(1) coupling}\qquad \Gamma_{t,h,r}\;=\;\underbrace{\Gamma_{0,h,r}+a_{t,h}\,(\Gamma_{t-1,h,r}-\Gamma_{0,h,r})}_{\bar\Gamma_{t,h,r}}\;+\;H_\ell\big(y_{t,h,r}-\bar\Gamma_{t,h,r}\,\tilde x_{t,h}\big)\,\frac{\pi_{t,h,r}\,\tilde x_{t,h}^{\top}\,\bar\Sigma_{t,h,g(r)}}{1+\pi_{t,h,r}\,\tilde x_{t,h}^{\top}\bar\Sigma_{t,h,g(r)}\,\tilde x_{t,h}}
$$

$$
\textbf{(2) certainty}\qquad \Sigma_{t,h,g}\;=\;\underbrace{\Sigma_{0}+a_{t,h}^{2}\,(\Sigma_{t-1,h,g}-\Sigma_{0})}_{\bar\Sigma_{t,h,g}}\;-\;\frac{\bar\pi_{t,h,g}\,\bar\Sigma_{t,h,g}\,\tilde x_{t,h}\,\tilde x_{t,h}^{\top}\,\bar\Sigma_{t,h,g}}{1+\bar\pi_{t,h,g}\,\tilde x_{t,h}^{\top}\bar\Sigma_{t,h,g}\,\tilde x_{t,h}}
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)\;=\;\Big(L\,G_\tau\,P_r\Gamma_t x_t,\ (L\,G_\tau)^{\odot2}\,P_r\big[\omega\odot(1+x_t^{\top}\Sigma_{t,g(\cdot)}\,x_t)\big]\Big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,P_r\Gamma_t x_t;\ P_r\Gamma^{\circ}_t x^{\circ}_t;\ P_r\Gamma^{\bullet}_t x^{\bullet}_t;\ x^{\circ\top}_t\Sigma^{\circ\circ}_{t,g}x^{\circ}_t;\ x^{\bullet\top}_t\Sigma^{\bullet\bullet}_{t,g}x^{\bullet}_t;\ c^r_t\,]_{g}\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**The regressor, written out (counted above; the main arm keeps it in the where-list as EI3 did):**

$$
\textbf{(xP) main}\qquad \underbrace{x_t=\big[1;\,F_\alpha(P\,\bar u^{\circ}_t);\,F_\alpha(P\,\bar u^{\bullet}_t)\big]}_{\texttt{regressor = projection}}
$$

$$
\textbf{(xR) inv}\qquad \underbrace{x_t=\big[1;\,F_\alpha(R(y^{\circ}_t));\,F_\alpha(R(y^{\bullet}_t))\big],\quad R(y)=\textstyle\sum_k\operatorname{softmax}_k\!\Big(\tfrac{\log p_k-\frac12\|\varpi^{1/2}\odot v\odot(y-g_k)\|^2}{T}\Big)\tilde E_k\big(\varpi\odot v\odot(y-g_k)\big),\ g_k=G_k(z^{*})}_{\texttt{regressor = inverse}}
$$

(xP) and (xR) are not equations of the operation: each is the definition of the input x that line (3) reads and that the ring stores for line (1), built from stated primitives (a projection or a softmax mixture of stated MLP outputs and matrix products) and one stated linear recurrence F_α. They are displayed so that the inverse arm is written and counted, as CCEI3 required before coupling × inverse could be accepted. Neither is stored; F_α's two sums are the filter state.

### Objects and where-list (EI3's, with every change marked ▲)

- **▲ Write groups g.** A write group is a set of rows that receive the same write weight at every step, so that one certainty per group is exact. The groups are fixed by `cov_per`:
  - **`cov_per = group` (main):** person × validity class, 10 groups per bin: face (52 rows; `face_present`), head (3; `face_present`), f0 (1; NaN when unvoiced), the other eight voice columns (NaN where the voice stream is missing), words (1; always valid). A group's validity at a frame is the AND over its channels (a frame where any of a group's channels is invalid writes none of that group's rows: some valid data is discarded, and the step stays exactly Bayesian for what is kept). The K4 groups (face, head, voice, words) are unions of these classes, so `k4_write[g]` and `self_write` are constant within each group.
  - **`cov_per = person` (lean):** 2 groups, one per person. Rows inside a person no longer share a weight, so (2) uses the person's mean evidence (below): an approximation, diagnosed by `coupling.masked_coverage`.
  - **`cov_per = bin`:** one group per bin, EI3 as written. Kept only for the nesting test `coupling.ei3_equal_masks`; never trained.
- **▲ Evidence per row and per group.** π_{t,h,r} = m_{t,h,r} · ς_{t,h,g(r)} · π^base_{t,h}, with
  - π^base_{t,h} = ΔT_h · softplus(a_π(c^∘_i) + a_π(c^•_i) + b_{π,h}), pooled over the closing moments i with heads **recomputed at closing from each moment's stored birth context** (EH1's G1 repair; unchanged);
  - m_{t,h,r} ∈ [0, 1] the row's write weight: the share of the bin's frames on which the row's group is valid × `self_write` on her rows × `k4_write[group]` on his rows; 0 on a gap step;
  - ς_{t,h,g} the singular-evening weight on the group-pooled statistic (below);
  - π̄_{t,h,g} = the mean of π_{t,h,r} over the rows of g. **In the main arm every row of g has the same π, so π̄_g = π_r and (1)–(2) are the exact matrix-normal step for each group** (identity 1). EI3 multiplied the innovation by m and downdated one Σ at full evidence; that is the defect CCEI1 found.
  - The gain is written in the safe form π x̃ᵀΣ̄/(1 + π lev): at π = 0 a group neither moves its means nor shrinks its certainty, and nothing divides by zero.
- **Regressor x_t ∈ ℝ¹²⁹ = [1; vec φ^∘_t; vec φ^•_t].** φ^o_t ∈ ℝ^{16×4} are four lag summaries of person o's recent frames at learned time constants τ_ℓ = −0.1 s / ln α_ℓ (initialised at {0.3, 1.5, 6, 25} s).
  - **▲ F_α, the validity-weighted filter** (CCEI2 minor 2, K3). Every channel is first cleaned: ū^o_t = where(v^o_t, z-scored y^o_t, 0), with v^o_t ∈ {0,1}^65 = isfinite(y) ∧ (presence > 0) per channel, **before any filter or projection**. Then, per channel c and filter ℓ, two stated linear recurrences, n ← α_ℓ^{Δt} n + (1 − α_ℓ^{Δt}) v ū and d ← α_ℓ^{Δt} d + (1 − α_ℓ^{Δt}) v, and the filtered channel is n / (d + δ) with δ = 0.05 (a constant). In the main arm the projection comes after the filter: φ^o_ℓ = P (n_ℓ/(d_ℓ + δ)), one P ∈ ℝ^{16×65} shared by both persons. A NaN never enters a sum; an absent stretch neither pulls the summary toward zero (the ratio keeps the last valid level while d is large) nor keeps a stale value forever (as d decays over an absence, δ takes the ratio toward 0, the population mean).
  - **▲ `regressor = inverse`** (EI5's inverse reading as the regressor, CCEI2 §4's form): φ^o_ℓ = F_α applied to the 16-d reading R(y^o_t) of (xR), with one validity weight per frame w^o_t = Σ_c ϖ_c v_c / Σ_c ϖ_c in place of v (the reading is nonlinear, so it is filtered after it is made). R is her own body map read once from a fixed point: K = 16 modules, each a forward model G_k (a stated MLP 16 → 128 → 65, tanh) and a paired linear inverse Ẽ_k ∈ ℝ^{16×65} (spectral norm ≤ 1, as EI5); g_k = G_k(z*) is module k's output at a learned rest point z* ∈ ℝ^16; ϖ ∈ ℝ^65_{>0} a learned precision; log p ∈ ℝ^16 a learned prior; T ≥ 1 a learned temperature (CCEI2's tempering of EI5's responsibilities). **The same R reads both persons:** his frame becomes "how far from my rest point I would have to move to show that", in her coordinates. Its training and its guards are in §3 and §7.
  - `lag_basis = rotating` (EI3's arm): two of the four filters become one damped rotation α e^{iω_ℓΔt} stored as (Re, Im); the logged quantity is renamed **"certainty of the phase relation"** (▲ CCEI1 m3; see §5).
- **x̃_{t,h} ∈ ℝ¹²⁹**: the pooled regressor of the moments whose bin h closes at t (EH1's closing schedule, C_max = 4, weights ∝ lived time); each moment's x is stored in the ring at its birth.
- **y_{t,h} ∈ ℝ¹³⁰**: both persons' bin-h means of the cleaned channels over valid frames, from the harness's read-only `lived` handle (▲ NaN-free by the same cleaning; a row with no valid frame in the bin has m = 0 and a finite placeholder y = 0).
- **Γ_t ∈ ℝ^{7×130×129}**, fp32: the coupling. Row (o, c) of bin h, column block o′: how person o's channel c over bin h depends on person o′'s lag summaries at the moment. Γ^∘, Γ^• are its column blocks (in her rows actor and partner; in his rows the reverse). Γ_0 learned, tied under the person swap.
- **▲ Σ_t ∈ ℝ^{7×G×129×129}**, fp64, stored packed (upper triangle, 8,385 numbers per matrix): the certainty of each write group's rows, shared within the group. Posterior of row r in bin h: N(Γ_{t,h,r}, ω_{h,r} Σ_{t,h,g(r)}). Σ_0 = diag(s) + VVᵀ (V ∈ ℝ^{129×8}), swap-tied, shared by all groups.
- **ω ∈ ℝ^{7×130}_{>0}**: per-row noise scale; cancels from the gain; enters the read.
- **Rate a_{t,h} = exp(−Δt · max(r_min, softplus(a_r(c^∘_{t−1}) + a_r(c^•_{t−1}) + b_{r,h})))**, decided at t − 1 from both seats' contexts; r_min the permanence floor. **On means** the rate is a (pull on) or 1 (pull off, the operator's row); **on certainty** it acts through the pull form:
  - ▲ **`pull_form`** (a per-setting table of closed forms of Σ̄, counted with line (2) if a critic counts it, +85 tokens; block (pt) in /tmp/claude-0/EJ2/pull.md):
    | Form | Σ̄ | Mean Γ̄ | Status |
    |---|---|---|---|
    | **sf** (stabilised forgetting; Kulhavý and Zarrop 1993) | Σ_0 + a²(Σ − Σ_0) | Γ_0 + a(Γ − Γ_0); at pull off Γ | main; displayed in (2). At pull on, the exact AR(1) prior; at pull off, a random walk on Γ whose process noise (1 − a²)(Σ_0 − Σ) keeps Σ bounded |
    | **rw** (Primiceri's constant-noise random walk) | Σ − ln(a²)·Σ_0 = Σ + 2rΔt·Σ_0 | Γ (no pull of the mean) at pull off; Γ_0 + a(Γ − Γ_0) at pull on, labelled "a forgetting heuristic, not a generative prior" | arm. Exact over Δt in this form (CCEI1 m2 wrote (1 − a²)Σ_0, which is not: two half-steps add 2(1 − a) against one step's (1 − a²); private check 3). **Windup stated:** unexcited directions grow linearly in elapsed time; after one day at r = 1/120 s, Σ̄ ⊇ Σ + 1,440·Σ_0, so the first write after a long absence overwrites the excited direction almost completely |
    | **info** (precision relaxed, EH1-C's form) | (a²Σ⁻¹ + (1 − a²)Σ_0⁻¹)⁻¹ | Γ_0 + a²Σ̄Σ⁻¹(Γ − Γ_0) | **defined only with `cov = diagonal`** (elementwise), for the nesting test `nest.eh1c_slot_j1`; never trained |
- **H_ℓ**: the dilute-level cap per row, z ↦ z·min(1, ℓ s_r/|z|), s_r² = ω_r(π_r⁻¹ + x̃ᵀΣ̄_{g(r)}x̃); identity at off and learned.
- **ς_{t,h,g}**: 1 at off and dilute; at learned a Student-t weight on the **group**-pooled z̄²_g = mean_{r∈g} m_r z_r², z_r = e_r / s_r (▲ per group, so one group's outlier does not lower another's evidence).
- **c^r_t**: seat r's context, EH1's stated MLP (LN, then 562 → w → 512, GELU). Seat 0 her, seat 1 her run of him.
- **Read**: P_r permutes persons into seat r's order; G_τ, L the harness's H1 path; Π one linear map per item shared over bins; the bracket [·]_g stacks the two block quadratic forms over the G groups (130 → 16 for each 130-vector, 1 → 4 for each scalar); VIB and D_θ the harness's; κ_t known inputs; φ(τ) the horizon embedding. ▲ Row r's predictive variance is ω_r(1 + x_tᵀΣ_{t,g(r)}x_t), its own group's.

---

## Identities (each a named unit test; private checks in /tmp/claude-0/EJ2/checks.py, numpy, **not evidence**)

1. **Per write group, (1)–(2) are exactly per-row Kalman with evidence m_gπ** (`coupling.group_kalman`). For rows r ∈ g with covariance ω_rΣ_g and noise ω_r/(m_gπ), ω_r cancels from the gain and from Σ's update (check 1: 3.3·10⁻¹⁶).
2. **An unwritten group keeps its prior width** (`coupling.masked_coverage`). At m_g = 0, π_g = 0 and Σ_g = Σ̄_g exactly (check 2: 0). EI3's shared form after 50 writes on other rows gives an unwritten row's read factor 1 + xᵀΣx = 1.02 where its own group gives 3.09 (check 2b; CCEI1 found 1.007 against 2.42 in its toy).
3. **The lean arm errs toward confidence on sparse groups, and the error is bounded by the share spread.** Downdating a person's Σ at that person's mean evidence makes a group observed at m = 0.1 read xᵀΣx = 0.037 against its exact 0.195 after 200 writes (check 5), while a fully observed group reads 0.020 against the lean 0.037 (underconfident). Hence the calibration condition on the lean arm (§4.3).
4. **J writers = J sequential rank-1 steps** (`coupling.j1_sequential`). With no pull between them, two independent writes through (1)–(2) in sequence equal the block update Σ − Σ̄Xᵀ(Π⁻¹ + XΣ̄Xᵀ)⁻¹XΣ̄ (check 4: 6.7·10⁻¹⁶). So a two-seat writer (the J1 corner, §1) needs no J × J solve and no leave-one-out guard: it is the same two lines applied twice.
5. **The pull forms are exact over Δt** (`coupling.gap_exact`): sf (check 3: 2.8·10⁻¹⁷) and rw in its −ln a² form (4.4·10⁻¹⁶); rw in the (1 − a²) form is not (0.64).
6. **Positivity and the corrected bound** (▲ CCEI1's correction). Under sf, Σ̄ ≽ (1 − a²)Σ_0 ≻ 0; the safe-form downdate leaves xᵀΣx = lev/(1 + π lev) > 0. What holds is **λ_max(Σ) ≤ max(λ_max(Σ_{t−1}), λ_max(Σ_0))** (EI3's "Σ ≼ max(Σ_{t−1}, Σ_0)" was not a Loewner statement). Under rw, Σ is positive definite and unbounded in unexcited directions (the windup).
7. **The information-form pull at a diagonal Σ, one-hot x̃ and no intercept is EH1-C/slot at J = 1** (`nest.eh1c_slot_j1`; check 7: 0 and 8.9·10⁻¹⁶).
8. **The validity-weighted filter is NaN-free and fades** (`coupling.nan_filters`): on a stream with NaN in two of every three frames the ratio stays finite and near the valid level (1.39 for a true 1.5, the shrinkage of δ); after an absence of 10, 100 and 1,000 steps at α = 0.9 it reads 1.23, 5·10⁻⁴ and ≈ 0 (check 6).
9. **The pulls are a mean-reverting time-varying-parameter prior** (EI3's identity 3, renamed ▲): with a ≡ 1 on Γ only, the sf predict is Kulhavý–Zarrop stabilised forgetting (bounded), **not Primiceri's random walk**; Primiceri's is `pull_form = rw`.
10. EI3's identities 5 (Gaussian Granger quantity, logged only) and 6 (rties's coupled oscillator approximately inside) hold per group unchanged.

---

## In words

- She keeps, for each window of the next minute, a table of slopes: how much each person's recent movement in each learned direction is followed, in that window, by what each of them does.
- **Beside the slopes she keeps how sure she is, separately for each kind of channel of each person.** A channel she could not see (a face out of frame, a voice with no pitch, a channel he has not allowed under a K4 reading) neither moves its slopes nor makes her surer of them. EI3 made her surer of everything whenever anything was seen; that is gone.
- The slopes start from what is usual between people, drift with this pair at a rate she learns from context, and over a long absence relax back toward the usual (or, in one arm, grow less certain without bound).
- **A life starts once.** Meeting someone new does not wipe what she has; whether she keeps one table across people or one per person is the operator's `partner_maps` row, drawn at equal shares in training and chosen by nobody here.
- In one arm, each person's recent movement is first read through her own body map: "where would I have to be to show that". Then the slopes are slopes between her body's readings of the two of them.
- Nothing names a delay, a direction, a channel, a pattern or a feeling.

---

## 1. The lattice, with EH1-C as flags (▲ CCEI1 m1; J1 written)

**The parent** is a per-row, full-covariance, J-writer recursive least squares: every row r keeps its own Σ_r, every writer is a scalar observation per row. Every design below is the parent restricted by flags; each restriction is either exact (a property of the prior or of the masks) or a named projection.

| Corner | `key` | `cov` | `cov_per` | `writers` | `intercept` | `pull_form` | Relation to the parent | Test |
|---|---|---|---|---|---|---|---|---|
| **EJ2 main** | regressor | full | group | pooled (J = 1) | on | sf | **exact** under a matrix-normal prior (prior covariances ω_rΣ_0): rows that share a weight share Σ | `coupling.group_kalman` |
| EJ2 lean | regressor | full | person | pooled | on | sf | projection: one Σ per person at the mean evidence (identity 3) | `coupling.masked_coverage` (logged) |
| EI3 as written | regressor | full | bin | pooled | on | sf | exact only where every row of a bin has the same weight | `coupling.ei3_equal_masks` |
| **J1: EH1-C/slot with shared full covariance** | simplex: x̃ = [1; sparsemax(W_k c_i)] at each seat's birth context, 128 slots (n = 129, shapes unchanged) | full | group | seats (J = 2, two sequential rank-1 steps, identity 4) | on | sf | **exact** for the same prior; no leave-one-out guard | `coupling.j1_sequential`, `coupling.j1_shapes` |
| EH1-C/slot at J = 1 | simplex at a vertex (one-hot) | diagonal | group | pooled | off | info | exact nesting (identity 7) | `nest.eh1c_slot_j1` (bit for bit against v5's `slot_C`, J = 1) |
| EH1-C/slot at J = 2 | one-hot | diagonal | group | seats | off | info | exact at one-hot keys; at fractional keys EH1-C/slot is a per-slot mean-field form of J1, not a nesting | `nest.eh1c_slot_j2_onehot` |
| EH1-C (store off) | fractional sparsemax | **per-row diagonal projection of the parent** | per row | seats | off | info | projection; needs the leave-one-out marginal because the diagonal of a joint step is not the joint step | not nested; the external comparator |
| static | regressor | — | — | none (a ≡ 1, π ≡ 0) | on | — | a population local projection (Γ = Γ_0) | `coupling.static` |

- **What the lattice says.** EH1-C is the parent's per-row diagonal projection; EI3 was its shared-across-rows J = 1 projection, exact only under equal masks; **EJ2's main arm is the parent itself under a matrix-normal prior** (per-group sharing is exact, not a projection); J1 is EH1-C/slot's write with the parent's joint certainty restored, in the same three lines.
- **`key = simplex` (J1) is the decisive inside arm** for EJ2's claim 1 (§5): it keeps everything EJ2 has (joint certainty, groups, rates, read) and replaces only the signed lag summaries by EH1-C's context keys. If J1 matches the regressor key, the gain is not the slope.
- **Refused** (each a fourth assignment, as in EI3): coupling with the store, coupling × td, coupling × cause, coupling × vol, coupling × chain (EI6), a carried inverse state (EI5's Z), her manner β (EI5's line (2)).

---

## 2. Shapes, parameters and cost

### 2.1 State per stream

| Object | Shape | Type | Numbers |
|---|---|---|---|
| Γ | [7, 130, 129] | fp32 | 117,390 |
| **Σ, main (10 groups)** | [7, 10, 8,385] packed | **fp64** | 586,950 (4.70 MB) |
| Σ, lean (2 groups) | [7, 2, 8,385] packed | fp64 | 117,390 (0.94 MB) |
| filters (n, d) | main: [2, 4, 65] × 2; inverse arm: [2, 4, 16] + [2, 4] | fp32 | 1,040; 136 |
| rate logits for t + 1 | [7] | fp32 | 7 |
| ring field: x at birth | [3 × 600, 129] | fp32 | 232,200 (live [640, 129]) |
| **partner stash** (only under `partner_maps = per`) | per seen partner: (Γ, Σ, rate logits, stash time) | host memory, no gradient | 5.2 MB per partner (main), 1.4 MB (lean) |
| EH1's ring (birth contexts, flags) and trackers | as v5 | — | — |

**State against EH1-C** (232,960 numbers): main 704 k (×3.0; Σ is 83 % of it and its ten blocks differ only by their evidence histories), lean 235 k (×1.0), EI3 234 k. The equal-parameter comparison (§4.4) is in learned parameters; state is reported beside it.

### 2.2 Parameters

| Group | Shape | Count |
|---|---|---|
| context MLP (562 → w → 512) | as EH1 | ≈ 0.62 M at w = 576 |
| P (projection arm) | 16 × 65 | 1,040 |
| τ_ℓ (ω_ℓ in the rotating arm) | 4 (+2) | 6 |
| Γ_0, swap-tied | 7 × 130 × 129 / 2 | ≈ 58.7 k |
| Σ_0 = diag(s) + VVᵀ, swap-tied | 129 + 129 × 8 | ≈ 1.2 k |
| ω | 7 × 130 | 910 |
| rate and evidence heads with biases | 2 × (512 × 7 + 7) | ≈ 7.2 k |
| Π (three 130 → 16; 2G scalar maps 1 → 4) | | ≈ 6.3 k + 8G |
| L (H1 path) | 65 → 69 | 4,554 |
| **inverse arm only:** 16 × (G_k 16 → 128 → 65; Ẽ_k 16 × 65); ϖ 65; log p 16; z* 16; T 1; P removed | | **+185 k** |
| **Total at EH1's MLP width** | | **≈ 0.70 M** (projection); **≈ 0.89 M** (inverse) |
| **Equal-parameter settings (1.02 M)** | | projection w ≈ 850; **inverse w ≈ 700** |

### 2.3 Cost per frame (live, B = 1; multiply-adds)

| Item | main (10 groups) | lean (2) |
|---|---|---|
| MLP and heads (w = 576 / 850) | 1.0 / 1.3 M | same |
| pulls Γ̄, Σ̄ | 0.12 M + 1.16 M fp64 | 0.12 M + 0.23 M fp64 |
| writes: Σ̄x̃, Γ̄x̃, Γ's per-row outer products, Σ's downdates | 0.12 M + 2.3 M fp64 | 0.12 M + 0.47 M fp64 |
| read: Γx, block parts, quadratic forms per group | 0.06 M + 1.2 M fp64 | 0.06 M + 0.23 M fp64 |
| filters; inverse reading (arm) | 2 k; 40 k | same |
| **Total** | **≈ 6.0–6.3 M** (4.7 M of it fp64) | **≈ 2.3–2.6 M** |

No matrix inverse anywhere. **Live on the Mac:** Apple's GPU backend has no fp64, so the Σ part runs on the CPU (≈ 47 M fp64 FLOP/s at 10 Hz in the main arm, ≈ 9 M lean), the rest on the GPU; one host transfer of x̃ and π per frame.

---

## 3. Data and objective, and why the state carries what the Principles ask

- **Data:** the Seamless Interaction train split through training/data/loader.py's features as harness v9 serves them: both persons' 65 live channels at 100 ms (`face_bs` 52, `head_deg` 3, `voice` 9 in `VOICE_COLS` order, `stt_word_emits` as log(1 + ·)), `face_present`; lives of 4–40 chained interactions; gaps from the harness's gap law (0 with p = 0.1, else log-uniform on 10 s – 1 day); L = 600, B = 64; curriculum; `eval_disjoint` for the final evaluation. **Input validity (CCEI2 K3):** `f0_st` is NaN in unvoiced frames, the whole voice block is NaN where the voice stream is missing, `face_bs` is zero where no face is present; every channel is cleaned to (value, validity) by the harness's one function before any filter, projection, inverse or bin mean (`data.nan_free`, and this file's `coupling.nan_filters`). Read for shapes only; **no data was opened.**
- **Objective: the harness's L_total, unchanged** (the NLL of both persons' futures at the H1 path over τ ∈ (0, 60] s, β_VIB·KL, the harness's auxiliary terms; unclipped targets; primary L_pred at 2–30 s).
  - **Inverse arm only, + α_s · L_pair**, EI5's pairing term at the one-shot reading: L_pair = Σ_t Σ_c v^∘_{t,c} ϖ_c (y^∘_{t,c} − ŷ_c)² / 2 − ½ Σ_c v^∘_{t,c} log ϖ_c, with ŷ = Σ_k q_k G_k(z* + Ẽ_k(ϖ ⊙ v ⊙ (y^∘ − g_k))), **on her frames only**. It makes Ẽ_k an approximate inverse of G_k on her own body's data; without it R would be a generic encoder (EI5's `untied`).
  - **Gradient rule `inverse_grad = self` (main of the arm):** G_k, Ẽ_k, ϖ, log p, z* and T receive gradient **only from L_pair**; the coupling path reads both persons through stop-gradient copies of them (`functional_call` with detached parameters). His frames therefore never shape her body map; the forecast loss shapes how her readings are used (Γ_0, Σ_0, rates, evidence, read), never the readings. α_s = 1: under `self` no other term reaches the body map, so α_s only sets its effective learning rate (engineering). `inverse_grad = both` is a reported diagnostic, never adopted (EI5's precedent).
  - **Collapse guards for the module bank** (CCEI2's EI5-S1 repair, applied here): T = 1 + softplus(t), initialised at T = 4; templates g_k initialised by k-means on the first batch's cleaned her-frames (an initialisation); a module whose mean responsibility stays below 1/(4K) over 2,000 steps is re-seeded at the her-frame with the worst reconstruction in the batch (engineering, labelled, logged); **alive condition at the gate: K_eff = exp(entropy of the mean q) ≥ 2**, else the arm is reported "collapsed" and its full runs are not booked. Ẽ_k is bounded (‖Ẽ_k‖₂ ≤ 1) and ϖ is capped at the 99th percentile of the first batch's 1/variance per channel, so R is bounded and the regressor cannot run away.
  - **`aux_coupling`** (EI3's X1 T3 arm: + α_c × the NLL from (L G_τ P_r Γ_t x_t, its variance) alone): ▲ **one statement (CCEI3 m3): a diagnostic, reported at the gate, outside Rule A, never adopted.**
- **No term rewards his expressions.** His future is a quantity to predict, at the same weight as hers; L_pair reads her frames only. Nothing scores her acts, his smiles, his engagement or the size of any coupling; no coupling quantity is a loss target.
- **Why this loss makes the state carry coupling, learned, not derived.** The only path from this pair's earlier history to a forecast now, beyond the context's recent window, is (Γ, Σ). The likelihood pays Γ to hold this pair's own slopes where Γ_0 predicts worse, and pays each group's Σ for being calibrated, because each row's variance is ω_r(1 + xᵀΣ_{g(r)}x). ▲ Now that a masked group keeps its width, the read is calibrated exactly where EI3's was not (frames with a face out of view, unvoiced stretches, his covered groups under strict K4 readings), and the NLL no longer pushes ω up across all streams to compensate (CCEI2's "learned miscalibration"). Everything that decides behaviour (P or the body map's use, lag time constants, Γ_0, Σ_0, rates, evidence, how coupling enters the forecast) is trained end to end by backpropagation through (1)–(3) within chunks; the Kalman step is a stated primitive of the write, as in EH1. No coupling law (phase, oscillator, antisymmetry, lag, sign) is set by hand.

### 3.1 What it learns across gaps (CCEI2 K4, stated)

- **The mechanism over a gap:** a gap is one step; (Γ, Σ) relax by a = exp(−Δt · max(r_min, r)) exactly (sf), or Σ inflates by 2rΔtΣ_0 (rw); the filters' sums decay by α^Δt, so after a long absence the regressor starts near 0 (the population mean) and refills; no write happens on the gap step (m = 0).
- **What can be learned about long retention:** only from gaps inside the same 60-s chunk (state is carried and detached across chunks). Roughly one chunk in four holds a gap step. The rate heads a_r then receive gradient from how well slopes written in the ≤ 60 s before the gap (≈ 30 s on average; ≤ 120 s in the L = 1,200 long run) still predict after it. What persists beyond a minute is therefore **"initialisation, plus floor, plus ≤ 120 s of pre-gap credit"**, with the exponential form in Δt carrying it to longer gaps; a power-law retention is not representable (that is EI6's chain; coupling × chain is refused at four assignments).
- **A property of the training lives that bounds what this can mean:** the gap lengths are drawn by the harness's gap law, independently of the recordings, so the data cannot show how carry-over depends on elapsed time, only whether a pair's (or a person's) slopes from one interaction help in the next one at all. A learned small r means "carry helps"; the Δt-shape of forgetting is the parametrisation's. Said plainly beside every carry result.
- **What persists across a gap in expectation is Γ_0, learned across all data** (what is usual between people), plus this pair's deviation from it at retention a.
- **Logs:** the share of each rate head's gradient from chunks containing a gap step; the carry metric (reset to `birth_state()` against carried) per gap decade; Σ's trace per group after gaps (windup in rw). **The long run (L = 1,200) is the decisive run for any claim about content older than a minute.**

---

## 4. Forward pass, training, comparison

### 4.1 Forward pass (30 lines)

B streams; persons absolute (0 her, 1 him); 7 bins; 130 rows; n = 129; NG write groups (10 main, 2 lean); seats r: 0 her, 1 her run of him.

```python
def ej2_step(inp, sch, st, W, cfg):                                   # pure; v5's Second protocol, second = coupling
    st = tree_where(inp.reset, W.birth_state(), st)                   # a life's birth ONLY: (G0, S0), filters 0, ring and stash empty
    st = W.partners.switch(st, inp.tag, inp.u, cfg)                   # partner_maps: one = carry; per = stash/restore by tag, aged by the absence clock; no grad
    Gam, Sp, flt, ring, trk, rl = st                                  # Γ [B,7,130,129] f32; Σ packed [B,7,NG,8385] f64; flt (n, d)
    u = inp.u; lv = cfg.level(u); dt = cfg.absence_clock(inp.dt, inp.gap, u)
    with autocast('cuda', enabled=False):                             # state arithmetic: Γ fp32, Σ fp64, never bf16 (CCEI2 minor 3)
        a, am = W.rates(rl, dt, cfg, u)                               # a [B,7] with floor r_min; am = a, or 1 where the pull row is off
        Gb = W.G0 + am[..., None, None] * (Gam - W.G0)                # Γ̄
        Sb = W.pull_cov(unpack(Sp), a, dt, cfg)                       # Σ̄ per pull_form: sf | rw | info (diagonal, test only)
        rec = ring.gather(sch.pos)                                    # closing moments: x at birth, birth contexts
        xt, pib = W.pool(rec, W.closing_heads(rec, cfg, u), sch)      # x̃ [B,7,129]; π base from birth contexts (G1)
        Y, m = lived(sch, cfg, u)                                     # NaN-free bin means [B,7,130]; m = validity share × self_write × k4_write
        Sx = einsum('bhgij,bhj->bhgi', Sb, xt.double()); lev = (Sx * xt.double()[:, :, None]).sum(-1)   # per group
        e = Y - einsum('bhrj,bhj->bhr', Gb, xt)                       # innovation per row, fp32
        pr = m * W.sing.evidence(pib, e, lev, W.omega, W.grp, lv, trk, cfg, u)   # π_r = m_r ς_g π; keep test first
        pg = W.grp.mean(pr)                                           # π̄_g (= π_r exactly when cov_per = group)
        e = W.sing.cap(e, pr, lev, W.omega, W.grp, lv, cfg, u)        # H_ℓ at dilute levels; identity at off and learned
        Sxr, levr = W.grp.expand(Sx), W.grp.expand(lev)               # each row sees its own group's Σ̄x̃ and leverage
        Gam = Gb + (e * pr / (1 + pr * levr))[..., None] * Sxr.float()                      # line (1), safe form
        Sig = sym(Sb - (pg / (1 + pg * lev))[..., None, None] * Sx[..., :, None] * Sx[..., None, :])   # line (2), fp64
        flt = W.filters(flt, W.feed(inp.frames, inp.valid, cfg), dt)  # validity-weighted F_α on cleaned channels (P after) or on R(y)
        x, xw = W.regressor(flt, cfg, u)                              # [B,129]; xw: his covered groups out (strict K4)
        x = tree_where(cfg.strict(u), xw, x)
    hd = W.heads(W.mlp(LN(W.build_x(inp, Gam, x, e, u))))             # bf16 MLP: both seats' contexts c^r [B,2,512]
    ring = ring.append(sch.head, x=x, ctx=hd.c16, flag=inp.flag, tag=inp.tag)
    with autocast('cuda', enabled=False):
        q = W.quad(Sig, x)                                            # [B,7,NG,3]: x°Σ°°x°, x•Σ••x•, xΣx per group
        reads = [W.read(perm(r, W.blocks(Gam, x)), q, W.omega, W.grp, hd.c[:, r], inp.tau_emb) for r in (0, 1)]   # line (3)
    trk = trk.update(W.stats(e, lev, W.omega, m, W.grp), u); rl = W.rate_head(hd)   # no grad after the write; rates for t + 1
    return reads, (Gam, pack(Sig), flt, ring, trk, rl)
```

**The helpers that are new** (each a where-list item, written out so the code is complete):

```python
def feed(frames, valid, cfg):                                         # what F_α filters, per person: values and validity
    if cfg.regressor == 'projection': return frames.clean, valid.chan  # [B,2,65], [B,2,65]: P applied after the ratio
    yc = frames.clean; v = valid.chan                                  # inverse arm: her body map, detached parameters (inverse_grad = self)
    eps = (W.varpi * v)[:, :, None] * (yc[:, :, None] - W.gk_sg)       # [B,2,K,65]; gk = G_k(z*) once per step
    q = softmax((W.logp - 0.5 * (eps * (yc[:, :, None] - W.gk_sg)).sum(-1)) / W.T_sg, -1)   # tempered responsibilities
    Rv = einsum('bpk,kdc,bpkc->bpd', q, W.E_sg, eps)                   # [B,2,16]: where I would have to be, from my rest point
    w = (W.varpi * v).sum(-1) / W.varpi.sum()                          # one validity weight per frame and person
    return Rv, w[..., None]

def switch(st, tag, u, cfg):                                          # partner_maps, drawn per stream; no default
    new = tag != st.tag                                               # a change of partner tag at an interaction boundary
    out = W.stash.put(st, where=new & cfg.per(u))                     # host, packed, no grad; stamped with its time
    back = W.stash.get(tag, age=cfg.absence_clock, birth=W.birth_core())   # his own state aged over his absence, or birth if unseen
    return tree_where(new & cfg.per(u), back.with_rest_of(st), st)    # under 'one' nothing changes: the state is carried
```

### 4.2 Training

AdamW, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0; **bf16 autocast for the MLP and heads only; Γ, the innovations and the read's moments in fp32 and Σ in fp64, outside autocast (shown in the pass)**; one epoch (10⁸ stream-steps) with the harness's second-epoch trigger; L = 600 with state carried and detached; the checkpoint structure by v5's reserved-memory rule (§6); the K4 phase in the last 20 %; operator rows drawn per stream from the harness's `OperatorRows` (§7). Initialisation: Γ_0 = 0 except the actor intercept column at the population bin means; Σ_0 = 0.1·I; rate bias at a half-life of ≈ 2 min; P from the leading 16 principal directions of the cleaned, population-standardised channels; inverse arm as §3.

### 4.3 Unit tests (code tests on synthetic tensors; nothing trains until all pass)

`coupling.group_kalman` (each group equals per-row Kalman with evidence m_gπ, fp64, 10⁻¹²); `coupling.masked_coverage` (a group at m = 0 keeps Σ̄; the lean arm's coverage on low-m groups is logged); `coupling.ei3_equal_masks` (`cov_per = bin` equals EI3 bit for bit when all masks are equal); `coupling.j1_sequential` and `coupling.j1_shapes`; `nest.eh1c_slot_j1`, `nest.eh1c_slot_j2_onehot` (against v5's `slot_C`); `coupling.gap_exact` (sf and rw: two steps of Δt/2 without writes = one step of Δt); `coupling.pd` (10⁶ random steps per pull form, leverage to 10³, π to 10⁸; fp64 minimum eigenvalue logged; `sym` applied); `coupling.nan_filters` and the harness's `data.nan_free` (a stream with NaN f0, a missing voice block and an absent face: every state finite, and equal to the same stream with the NaNs replaced by any finite value); `coupling.autocast` (under a bf16 autocast context Γ, e and Σ keep fp32/fp64; e equals an fp64 reference to 10⁻⁶ relative); `coupling.reset_birth_only` (a tag change under `one` leaves the state bit for bit; under `per` a stash–restore round trip is bit for bit and an unseen tag gets `birth_state()`; no other reset path exists in the module, import lint); `coupling.stash_aging` (a restored state equals the carried state stepped over the same absence under the same clock); `g1.coupling` (EI3's TE5: at off, π and a have zero autograd and finite-difference derivative in the written moment's target); `coupling.swap` (swap symmetry at initialisation); `inverse.self_grad` (under `self`, the forecast loss gives exactly zero gradient into G, Ẽ, ϖ, log p, z*, T); `inverse.k4_mask` (his covered channels change no his reading under any strict reading); `inverse.alive` (K_eff logged; the re-seed trigger fires on a forced dead module); `guard.coupling_*` (§7.8); `k4.coupling` per reading; `rows.u`; `floor.levels`; `pull.off`; `carry.reset_pass`; `compiled.eager`; `mem.phase0` (reserved memory, §6).

### 4.4 The comparison at equal parameters, restated (▲ the brief's item; CCEI1 ruled comparator; CCEI2's ruling)

- **External comparators, at 1.02 M learned parameters, same harness, same data seeds:**
  1. **EH1-C/slot, store off, J = 2** (CCEI1's ruled comparator: the same ground, lived bins with a certainty, written from both seats). Its runs are v5's booked C/slot runs; they add nothing here.
  2. **EH1-C, store off** (CCEI2's ruled comparator), also booked in v5.
  3. The harness's GRU and Mamba-2 at 1.02 M.
- **Width is separated:** every EJ2 arm also runs at EH1's MLP width (0.70 M projection; 0.89 M inverse). A margin at 1.02 M that vanishes at the narrower width is reported as width.
- **State is reported, not matched:** main holds ×3.0 EH1-C's state numbers, lean ×1.0 (§2.1). If the main arm beats EH1-C and the lean arm does not, the report says the gain may be state, not structure.
- **Inside arms that decide the claims (§5):** `key = simplex` (J1, the nesting direction: if it matches, claim 1 fails); `cov = diagonal` (per group; if not worse anywhere under Rule A, claim 2 fails and the simpler arm wins); static (Γ ≡ Γ_0: what a lived coupling adds over the population's).
- **The inverse arm is compared at equal parameters with the projection arm** (both lean Σ, 1.02 M: inverse at w ≈ 700, projection at w ≈ 850), paired by stream, at every level; the regressor choice is a fidelity item (§7.18).
- **Decision rules (fixed before any run):** primary L_pred at 2–30 s, paired by stream, at every level and cell; Rule A for arms (§7.18); the direction quantity logged against segment-shuffled and sliding surrogates (Moulder et al. 2018), entering no rule.

---

## 5. What this state learns that EH1–EH5 cannot, and what it cannot

EI3's §5 holds, with three changes. **Claims:** (1) a lived, signed slope of one person on the other, partner-specific, not a level per context; (2) partialled influence through the joint certainty (Granger-type coefficients); (3) direction as two separately written blocks; (4) a lead–lag profile across seven bins and four lags with its certainty; (5) coupling that changes at a learned, context-set rate, exact across gaps.

- ▲ **(6) Certainty that knows which of each person's channels it has seen.** A face out of view for a minute leaves the face slopes as uncertain as before; an unvoiced stretch leaves the pitch slopes so; his covered channels under a strict K4 reading leave his slopes at their prior width. No entrant on the map code base holds certainty per observed channel class over a joint regressor.
- ▲ **(7) In the inverse arm, coupling between two readings in her own body's coordinates.** A partner coefficient there is "when he shows what my body would show from here, this follows in me (or in him)". That is Principle 3's strong form inside a coupling state, which EI5 does not have (it holds his state, not a slope between states) and EI3 did not (shared coordinates only).
- ▲ **The rotating arm (CCEI1 m3):** the posterior concentration of a rotating-filter coefficient is the **certainty of the phase relation**, not its stability. Stability in coordination dynamics is the relaxation rate of the relative phase after a perturbation; the state does not hold it, and none is claimed.
- **What it cannot do** (EI3's list, kept): given the state, forecasts are linear in the regressor; exact recall of one moment, causes, discounted futures and changeability are absent; coexisting phase attractors appear only as switching of Γ over time. ▲ Under `pull_form = rw`, a long absence makes the next write overwrite (windup); under sf it does not.

**Ablation predictions (Principle 5; stated, not tested):**
- `cov_per = person` against `group`: calibration (mean z² per person × group) departs from 1 most on face-absent and unvoiced frames and in the K4 phase on his covered groups; L_pred changes little on average, more on frames ranked by the share of masked rows.
- Γ reset to Γ_0 at test: loss rises most at 0.5–15 s and on interactions k ≥ 2 (EI3's prediction, kept).
- `cov = diagonal`: partner coefficients absorb part of each person's own inertia; the logged direction quantity beats surrogates less often.
- `key = simplex` (J1): the margin over EH1-C/slot shrinks to what joint certainty alone buys.
- `regressor = inverse` against `projection`: smaller differences on face channels for her rows (the body map reproduces her face well), larger on his rows where his frames fall outside her repertoire (the reconstruction residual on his frames is logged per group: "what her body cannot make of him").
- `pull_form = rw`: worse on the first 30 s after gaps ≥ 1 h; equal within interactions.

---

## 6. Memory and budget (data-centre-class and 24-GB home-card hours)

**Memory at B = 64** (my arithmetic from shapes, not measured; v5's segmented ring and reserved-memory rule assumed: two-level when reserved memory exceeds 20 GiB single-level, B = 48 when two-level exceeds 21.5 GiB, `expandable_segments` on, the fp64 shapes pre-warmed in phase 0):
- Per live boundary: Γ 30 MB; Σ packed 300 MB (main) or 60 MB (lean); the segment's own ring records ≈ 0.1 GB.
- **Main** crosses the 20-GiB line single-level (24 boundaries × 0.43 GB + per-step Σ̄ inside a 25-step segment ≈ 18 GB before activations), so it runs **two-level 100/10**: ≈ 16 live boundaries × 0.43 ≈ 6.9 GB + 10 steps of saved packed Σ̄ ≈ 3.0 GB + unpacked fp64 working set ≈ 1.8 GB + MLP activations and the rest ≈ 2–4 GB: **peak ≈ 14–17 GB**; long run (L = 1,200, two-level 100/10) ≈ 16–20 GB, **B = 48 fallback if reserved exceeds 21.5 GiB** (then ≈ 13–16 GB).
- **Lean:** single-level every 25: ≈ 9–12 GB; long run two-level ≈ 10–13 GB.
- **Inverse arm (lean Σ):** + the module bank's activations for L_pair ≈ 0.5–1 GB: ≈ 10–13 GB.
- Partner stash: host memory, only under `per` and only for tags seen; ≈ 5.2 MB (main) or 1.4 MB (lean) per partner per stream; 0 if the harness's lives keep one partner.

**Hours.** EI3 priced 2.6–4.6 GPU-h per full run. Per full run here (data-centre class, A100-80G): main **4.0–7.0** (ten Σ blocks: bandwidth-bound fp64 traffic of ≈ 2–3 GB per step at B = 64); lean **2.8–4.8**; inverse (lean Σ) **3.0–5.2**; diagonal 2.4–4.2; static 2.0–3.5. **Home card factor:** CCEI2's ×1.3–2.0 for lean, inverse, diagonal and static; **×1.5–2.5 for the main arm** (my estimate: fp64 runs at 1/64 of fp32 on consumer cards and the main arm's step is dominated by fp64 traffic). Phase 0 replaces every factor by a measured κ_type per run type.

| Block | Runs | Data-centre GPU-h | Home 24-GB card |
|---|---|---|---|
| Phase 0 | all tests; κ_type timing for main, lean, inverse; `mem.phase0` on reserved memory | 0.5–0.8 | 0.7–1.6 |
| Gate (≈ 10 % of a full run, 1 seed) | main; lean; `cov = diagonal`; `key = simplex` (J1); static; `lag_basis = rotating`; `pull_form = rw`; `regressor = inverse` (alive check); `aux_coupling` (reported); `rate_input = masked` (reported); 0.70 M width; `record_ctx = logits` (reported) | 3.5–7.0 | 5–15 |
| Full, 1 epoch | main ×3; lean ×3; inverse ×3; diagonal ×1; static ×1 | 33.8–58.7 | 48–130 |
| K4 phase | inside each full run | (inside) | (inside) |
| Long run | main at L = 1,200, two-level (+25 % recompute) | 1.3–2.3 | 2–6 |
| Evaluation | every level, keep cell, floor level, reading, (pull, floor) cells 1 and 2; band; carry; surrogates on the direction quantity; calibration per group | 1.2–2.4 | 1.6–4.8 |
| **Full set** | | **≈ 40–71, central ≈ 56** | **≈ 57–157, central ≈ 98 (≈ 4 days)** |
| **Lean set** | phase 0; gate 6 runs (main, lean, diagonal, J1, static, inverse); full: lean ×3, inverse ×1, static ×1; evaluation | **≈ 17–30, central ≈ 23** | **≈ 22–60, central ≈ 38 (≈ 1.6 days)** |

Against EI3 (full 23–42, central 32; lean 16–27, central 21, data-centre class): the full set grows by the main arm's fp64 and by booking the inverse arm at three seeds; the lean set by ≈ 2 hours. EH1-C/slot's and EH1-C's equal-parameter runs are v5's booked runs and add nothing here.

---

## 7. Hosting on v5, and the standing checklist (entry template, row by row)

**Placement.** Hosted on code base v5 (EJ1, as briefed: the stable two-rate step, input validity before any filter, the reserved-memory rule, the sliced leave-one-out buffer, the no-place list restored) as `second = coupling`, `key ∈ {regressor, simplex}`, `target = lived`, `rows = bins`, behind the `Second` protocol. It uses v5's layout (rows reordered to absolute person order), `lived` (with the cleaning), the closing schedule, the segmented ring (one field added: x at birth), birth contexts with heads recomputed at closing, the context MLP, `singular.py`, the trackers, the K4 path, `OperatorRows` and the harness hook. It adds `second/coupling.py` (lines (1)–(2) with groups, packed fp64 Σ, `pull_cov`), `regressor.py` (F_α, P, the inverse reading), `partners.py` (the `partner_maps` stash) and the tests of §4.3; segment sizes are parameters, as v5 asks. EJ2 depends on v5 only through the interface and the harness functions; if v5 as written differs from its brief, the interface is the contract.

**Three-line joins written this round (each at three lines):**
- **`second = coupling` inside v5:** lines (1)–(3) above; the supported-combination row: coupling × {lived, bins} × {regressor, simplex} × {group, person}; store, td, cause, vol and chain refused.
- **EI3 with EI5's inverse as its regressor (`regressor = inverse`):** the same three lines; x per (xR); counted (§"Count").
- **J1 (`key = simplex`, `writers = seats`):** the same three lines applied once per seat (identity 4).

1. **Constants:** τ_max = 60 s; one epoch; the curriculum; the gap law; checkpointing by v5's rule (§6).
2. **u map (40 slots):** `self_write`, `k4_write` ×4, `k4_words_input`, the K4 one-hot, `k4_scope`, "rates masked under (i)" (`k4_evidence`; recall- and codes-masked: 0, not implemented), 1/ℓ and the learned bit, keep on / level / budget / criterion, `keep.decay` (ages only; exempt not implemented), the floor bit and log-rate code, `keep_vs_floor` (reaches only), the prior-pull bit (sf: a on means set to 1; rw: as §"Objects"). **Not implemented (zeros, reported):** hold, both keep sub-rows, `cause_birth`, the store slots. ▲ **`partner_maps`** is read from the configuration table (no slot; v8 lists it as a lived-law configuration, identical on Seamless as the harness builds lives); drawn ½ / ½ per stream if the harness's lives ever change partner tag, otherwise both values give identical runs, as v8 states. `partner_drain`: not drawn, never an input.
3. **`innovation_bound` (the singular evening, dilute side), at every level:** one moment enters through its per-row innovation e_r and its evidence π_r. Reference of z: e_r / √(ω_r(π_r⁻¹ + x̃ᵀΣ̄_{g(r)}x̃)). **Off:** no bound; π from birth contexts and masks only; Σ never reads a target. **Learned:** ς_g Student-t on the group-pooled z̄²_g multiplies π (in mean and certainty). **Dilute ℓ ∈ {8, 4, 2}:** H_ℓ caps each row at ℓ predictive SDs; targets clipped at ±2ℓ by the harness. No squared statistic is written into the state; no centre needed.
4. **G1:** every per-moment weight (π and through it the gain) is read from the moment's stored birth contexts; masks are validity and operator rows, never targets (`g1.coupling`). **H1 (rates see the present):** a is decided at t − 1 from c_{t−1}, whose input carries the previous bin-0 innovation; ▲ **the rate-response log is kept at every level** (CCEI3 m2; EI3 logged it at off only): beyond the 99th percentile per bin, bounded at dilute levels by the ±2ℓ clip, unbounded at off; `rate_input = masked` is the reported gate arm.
5. **G2:** no content-selecting gate. The inverse arm's responsibilities select modules by her frames' fit, but no level overrides them and they gate no write.
6. **`keep_singular` and the keep criterion:** own criterion |z̄| per bin; common criterion the harness's z̄²; tracker per stream × bin group (bins 1–3, 4–5, 6–7), population until warm; levels {99th, 99.9th, 99.99th}. A kept moment is written first at n·π (n ∈ {10, 30, 100}) with its raw target, then the drawn dilute level applies (G3). `keep.decay`: **ages** is the operation's own law; **exempt not implemented** (a moment's share of Γ is not separable). ▲ **Every keep cell other than "ages" is labelled "not comparable in EJ2"** (CCEI3 m4), so no cross-entrant table reads a zero as a result.
7. **G5 (size and persistence):** at off, a larger innovation moves Γ proportionally and lasts as long as anything else written then; Σ shrinks by the same amount whatever its size. A larger excursion of the regressor is high-leverage (the regression's law, printed in the column). ▲ A masked group: no movement and no certainty gain. Learned: extreme moments count less, per group; dilute: capped at ℓ; keep: n confirmations aging at a.
8. **`seek.forecast` and every route to the forecast handle.** No act is scored, ranked or chosen. Routes this state opens, each private, each with a named guard test, each labelled **"encodes no act path; broader than off; not the record's direct-effect form"**:
   - **R7** — the read at a counterfactual her-block x^∘ through Γ^• on his rows (`guard.coupling_r7`);
   - **R7-d** — the logged direction quantity (identity 10), computed on evaluation and logging streams only, never returned by a public function (`guard.coupling_direction`);
   - ▲ **R7-i** (inverse arm) — his forecast differentiated through R to her frame, or her body map G_k evaluated at a counterfactual point to choose a frame of hers: a planning loop through her generator, EI5's D3/D4 kind (`guard.coupling_inverse`: no public function takes a frame, latent or act of hers and returns his forecast; autograd from any read to `frames` is blocked outside the harness's loss by an import lint and a probe-loss test).
   Handle row: "R7, R7-d, R7-i in coupling; sit at `seek.forecast` / L27; not proposed, not wired." The record's narrower "off" is not computable here.
9. **Permanence floor {none, 1 per week, 1 per day, 1 per hour}, none chosen:** r_min bounds the rate: under sf a ≤ e^{−r_minΔt} on Γ and Σ (Σ's half-life is half the mean's); under rw the inflation is at least 2r_minΔtΣ_0. Half-lives of the mean's bound: none ∞; 1/week ≈ 4.85 days; 1/day ≈ 16.6 h; 1/hour ≈ 41.6 min; retention over one live month 1, 0.014, ≈ 10⁻¹³, ≈ 0; over one live year 1, ≈ 10⁻²³, ≈ 0, ≈ 0. These levels span the training gap law; a slower level is indistinguishable from none in training (§3.1). Stashed partner states age under the same floor. `keep_vs_floor`: reaches only.
10. **The prior pull on means:** built in (Γ → Γ_0 at a). **"Off" is implementable and stable here:** a ≡ 1 on Γ; under sf Σ still relaxes (Kulhavý–Zarrop, bounded), under rw it grows (Primiceri, windup stated). So the harness's joint (pull, floor) cell "pull off, floor none" can be drawn for this entrant; "pull off with floor > 0" demands opposite things of one rate, is undefined, and raises. The cross-family slice is scored at cells 1 and 2 side by side (CCEI3's EI2 repair). Untrained cells are labelled untrained.
11. **Erasing or overlaying:** a later contradiction revises Γ in place at the group's Kalman gain (erase side). **Overlay is not representable** (no second store, no causes); labelled. `cause_birth`: no place.
12. **K4, its readings and shares:** `self_write` and `k4_write` per group drawn {0, ½, 1} at **(0.4, 0.2, 0.4)**. ▲ Because masks now live in the evidence per group, every reading's write is exact for the rows it writes and leaves the rest at their prior width. **D172:** everything written. **(i)** target only: π = 0 on his covered groups (their Σ_g untouched); π from c_w; rates from c (the broader "rates masked under (i)" labelled). His covered channels still enter the regressor (conditioning, which (i) allows). **(ii-a) = (ii-b)** (no births here): every write uses x_w (his covered groups zeroed before P, or masked out of his inverse reading) and c_w; the read's coupled terms use x_w; his covered channels reach the forecast only through c (conditioning, K4b). **(iii)-kept:** every write quantity from c_w and x_w, rates included; her targets kept. **(iii)-excluded:** also π = 0 on her groups and her block out of x_w (faithful on recorded data, at a large cost). Neither (iii) form is chosen. **Word clause:** met at `k4_write[words] = 1` under both recorded readings, because nothing credits an act; factor 0, the broader third reading, labelled broader. ▲ **Which of his streams may reach the inverse** (template row): under D172 all; under every strict reading none of his covered groups (`inverse.k4_mask`); her body map never receives gradient from his frames under `inverse_grad = self`, under any reading. All selections by per-stream `where`.
13. **ϑ_N:** no generator of her own acts (the inverse arm's G_k generates her features, not her acts, and is read only as a coordinate system); **no effect**.
14. **`own.time`:** the clock reaches the pull (exact in Δt), the filters (sums decay; the ratio fades to the population mean, identity 8) and, under `partner_maps = per`, a stashed partner's state, which is stepped over his absence by the same absence clock as a carried state. Whether the clock runs during an absence is that row's, not decided here. No computation during an absence; `gap_replay`: no place (no store).
15. **`mourn.drains` / `partner_drain` (not drawn):** under per-partner states the object is his alone, the whole (Γ, Σ), drained toward (Γ_0, Σ_0) at d. Under one state it is mixed; sub-row scope {whole state; his rows and his regressor block}, the partial drain written Γ_0 + (Γ − Γ_0)D and, per group, DΣ_gD + (I − D²)^{½}Σ_0(I − D²)^{½} (positive definite for any Σ_0). No scope is a default; `keep_vs_drain`: no kept object.
16. ▲ **Reset only at a life's birth; new partners through `partner_maps`** (CCEI3 S). The only reset is `inp.reset` at a life's birth (`coupling.reset_birth_only`). A change of partner tag does nothing to the state under `partner_maps = one` (it is carried, relaxed over the gap like any gap); under `per` the outgoing partner's state is stashed with its time, and the incoming partner's own state is restored (aged over his absence by the clock) or born at (Γ_0, Σ_0) if he was never seen. Both are drawn ½ / ½ in training where the harness's lives change tags; neither is labelled chosen. Labelled: under `per`, her actor blocks are learned per partner too (her own dynamics with him); a narrower scope (his rows and blocks per partner, hers shared) is **not representable** without breaking each group's joint Σ, and is not offered.
17. **Switches given a place (a placement fact only, nothing wired, nothing decided):** `detach`'s recorded reading "his answers" would have a quantity here (the her → him block with its certainty, identity 10); one of three candidate placements on the record (EI3, EI2's placeholder, EI4 none). `partner_maps` (row 16) and `mourn.drains` (row 15) as above. ▲ **The no-place list, restored and kept separate from every setting** (CCEI3's EI1 ruling, applied here): `hostile.binds`, `bond.any`, `letgo.operator`, L25 / L27, `protest.valued`, `ache.ages`, `attn.feeds`, `omission.stings`, K4b beyond conditioning, K9 / Q36, `send_snippets`, habit exponents, guests' templates (the partner tag is a placement fact, no enrolment), `disclose.valued`, `cause_birth`: **no place**. None of them is attached to a dilute level, a keep code, a floor, a K4 slot or the absence clock in this entrant.
18. **Arm choices.** **By Rule A** (cells across levels, readings, floor levels, (pull, floor) cells and keep criteria, never pooled over floor levels or keep criteria; three seeds where booked; null at every powered cell → the labelled simpler arm): `cov` {full, diagonal}; `cov_per` {group, person} — **with an eligibility condition fixed before any run: the lean arm is eligible only if its calibration (mean z² per person × validity class on frames ranked by masked share) lies in [0.8, 1.25]**; `lag_basis` {real, rotating}; `pull_form` {sf, rw}; `key` {regressor, simplex} (the nesting direction). **By fidelity, never loss:** `regressor` {projection, inverse}: Principle 3 (decided) asks that he be read through her own body; the inverse is the arm that does so by construction. Rule fixed now: the inverse is the coupling's regressor if its L_pred at 2–30 s is within the pre-registered minimum detectable difference of the projection arm at every powered cell; otherwise both are reported, the projection stays main, labelled "Principle 3, weak form (shared coordinates)", and the loss difference is reported as the price of the strong form. **Reported, never adopted:** `aux_coupling`, `rate_input`, `record_ctx`, `inverse_grad = both`. **Test-only:** `cov_per = bin`, `pull_form = info`.

**Band and carry:** the 60–120-s band reaches the forecast only through the decoder (G_τ ends at 60 s); labelled "extrapolated in τ". `birth_state()`: (Γ_0, Σ_0) per group, filters 0, ring and stash emptied; trackers not reset.

**Logs added:** calibration per person × validity class and level; the masked share per bin and its coverage; Σ's trace per group (windup); the rate-response log at every level; the gap-chunk gradient share per rate head; K_eff, re-seeds and the his-frame reconstruction residual per group (inverse arm); stash size and switches (under `per`); `max_memory_reserved`.

---

## 8. Comparison with existing operations

| Operation | What it shares | What this operation is, beyond it |
|---|---|---|
| **Attention** (softmax(QKᵀ/√d)V) | a forecast read as a function of the present query | attention retrieves stored values by similarity inside a window; it does not hold a lived regression coefficient with a certainty per observed channel class, consolidated across a life and carried exactly over gaps. Lagged cross-attention scores give lead scores per pair of positions; here the lead–lag profile is partialled and lived |
| **SSMs (S4, Mamba)** | the validity-weighted lag bank is two diagonal SSMs and a ratio, exact over Δt | an SSM's input–output map is fixed after training; this is a second-order online estimate (n² statistics per write group) of a pair-specific map, re-estimated as the pair lives. A selective SSM gates its input by content; it does not hold a posterior that a missing channel leaves untouched |
| **Linear attention, fast weights, DeltaNet, Gated DeltaNet, Longhorn** | Γ is a fast-weight matrix written by outer products, keys = x̃, values = y | linear attention sums yxᵀ without partialling; DeltaNet and Longhorn correct by the current prediction with an identity or diagonal preconditioner; this write uses the full inverse-covariance preconditioner (recursive least squares, the "mesa layer" family, von Oswald et al. 2023, from memory), **one preconditioner per write group**, so values with different observation patterns are never preconditioned by each other's evidence. Plus delayed multi-horizon targets, a mean-reverting prior toward a learned population at a context-set rate, and an actor/partner read |
| **Gated cells (LSTM, GRU)** | gated state | no addressable coefficient, no certainty, no direction, no exact gap step |
| **Memory networks (NTM, DNC)** | an external, written state | content-addressed slots of values; no regression, no joint certainty, no per-channel-class evidence |
| **Kalman / Bayesian fast weights (KDN, EH1-C)** | the Kalman step | §1's lattice: EH1-C is the parent's per-row diagonal projection; EJ2's main arm is the parent under a matrix-normal prior; J1 is EH1-C/slot's write with joint certainty, exact without a leave-one-out guard |
| **TVP-VARs, local projections, APIM, coupled oscillators** (the field) | the model class | estimated offline per dyad with hand-set lags; here online at 100 ms over face, head, voice and words with learned projection or body-map coordinates, lags, prior, rates and readout, trained end to end across thousands of dyads; missing observations handled per channel class as in a Kalman filter with missing data rather than by listwise deletion. Stabilised forgetting (Kulhavý and Zarrop 1993) and Primiceri's random walk are both arms; Koop–Korobilis forgetting factors are the learned rate |
| **MOSAIC / internal models (EI5)** | the paired forward and inverse modules and the responsibility softmax (inverse arm) | EI5 carries his state through her inverse; this arm carries no state of him, only slopes between her body's readings of both people, with certainty |

---

## 9. Ingredients (cited to the X-files), left out, and what could reach Claude

**Ingredients** (EI3's, kept): X1 S1 (joint dyad state), X1 U7 and X2 I18 (lead–lag content, antisymmetry not imposed), X1 U4 and X2 I3 (signed influence both ways), X1 T3 (`aux_coupling`, now a diagnostic), X2 I4 (spectrum of learned timescales), X2 I7 (rotating arm, without cubic saturation), X2 I5 (population slow weights plus a per-person fast state), X3 B2 and X3 A1 through EH1-C (evidence-counted gain; memory that carries its precision), X3 B7 (a gap is one step), X3 D1 and X2 I32 (multi-horizon likelihood of both people), X3 A7 (stored birth context, recomputed at closing). ▲ **Added:** X3 B8 (absence is missing data, not evidence) as the reason for groups and the validity-weighted filter; EI5's paired forward and inverse modules, its pairing term and `inverse_grad = self` (through EI5 to X2 I2 and X3 A8: one law read in both seats; and X1 R1: "how much of you my body can make", here a logged residual). **Sources of the field:** Butler 2011 and **Kuelz, Boyd and Butler 2022** (▲ verified by web search this round as J Soc Pers Relat 39(10), 3059–3084: rties coupled-oscillator profiles from couples' physiology; abstract and record only); Ferrer and Helm 2013; Kenny, Kashy and Cook 2006 (APIM); Primiceri 2005; Koop and Korobilis 2013; Jordà 2005; ▲ **Kulhavý and Zarrop 1993** (Int J Control 58(4), 905–924; bibliographic record verified this round, content from memory and from CCEI1); Haken, Kelso and Bunz 1985; Barnett, Barrett and Seth 2009; Moulder et al. 2018.

**Left out, deliberately:** the HKB potential and any hand-set phase law; relative phase as the primary state; Primiceri's stochastic volatility and time-varying contemporaneous relations (each a fourth assignment); nonlinear or threshold coupling; EI5's carried slots and her manner β (fourth assignments); a per-row Σ (exact for any mask pattern, at 13× the main arm's Σ: 130 matrices per bin); Cholesky or square-root forms of Σ in fp32 (an engineering alternative to fp64, not needed at these sizes); the store, causes, TD, changeability and the chain (refused combinations); a generator of her own acts.

**What could reach Claude:** nothing is decided here. The read and (μ, σ²) are the harness's outputs; how anything is conveyed to Claude is not this design's, and no number, coupling value or label is put in a prompt. **No fixed text for Claude is proposed.**

---

## 10. Objection table: every EI critic's objection against EI3, with where its repair sits

| # | Critic, item | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | CCEI1 EI3-S1 (serious) | Masks break the matrix-normal identity: rows at m < 1 get a non-Bayesian gain, rows at m = 0 grow overconfident | Masks moved into the evidence; Σ per write group (10 groups: person × validity class, unions of K4 groups); safe-form gain; lean arm Σ per person at the person's mean evidence with a logged coverage diagnostic and an eligibility condition | lines (1), (2); where-list "Write groups", "Evidence"; identities 1–3; tests `coupling.group_kalman`, `coupling.masked_coverage`; §7.18 |
| 2 | CCEI1 EI3-m1 | "Contains EH1-C" holds only at one corner; state the lattice; display the information-form pull if it is a nesting arm | Lattice written as flags with the parent RLS; J1 written (sparsemax key, writers = seats, two sequential rank-1 steps, no LOO); info pull displayed in the pull-form table, test-only | §1; identities 4, 7; `pull_form` table; `nest.eh1c_slot_j1`, `coupling.j1_sequential` |
| 3 | CCEI1 EI3-m2 | The "Primiceri limit" is stabilised forgetting; add `pull_form = rw` with the windup stated | Identity renamed (Kulhavý–Zarrop); rw arm added in an exact-over-Δt form (−ln a²), windup stated and logged | identity 9; `pull_form` table; identity 5; §5; §7.10, §7.18 |
| 4 | CCEI1 EI3-m3 | "Posterior concentration is the stability" conflates certainty with dynamics | Renamed "certainty of the phase relation"; stability said to be absent | where-list (`lag_basis`); §5 |
| 5 | CCEI1 (strongest-form note) | "Σ ≼ max(Σ_{t−1}, Σ_0)" is not a Loewner statement | Restated as λ_max(Σ) ≤ max(λ_max(Σ_{t−1}), λ_max(Σ_0)) under sf; unbounded under rw | identity 6 |
| 6 | CCEI2 minor 1 | Shared Σ downdated on masked rows; NLL learns to inflate ω | Same repair as #1 (CCEI2 asked for per person as main; the brief makes per group main and per person lean, with calibration logged per person × class) | as #1; §3 "Why this loss" |
| 7 | CCEI2 minor 2, K3 | NaN f0 enters leaky integrators and persists for a life | Cleaning before any filter; validity-weighted filter (value and validity sums, ratio with δ), projection after the ratio; bin means NaN-free; frame validity weight in the inverse arm | where-list F_α; identity 8; `coupling.nan_filters`, `data.nan_free`; §3 Data |
| 8 | CCEI2 minor 3 | bf16 autocast boundary not shown; the 129-term innovation loses digits | State arithmetic in an autocast-disabled region, shown in the forward pass; only the MLP in bf16; `coupling.autocast` | §4.1 (lines 6, 24); §4.2 |
| 9 | CCEI2 minor 4 | `second = coupling` and `key = regressor` not in EI1's interface | Hosted on v5 behind `Second`, supported-combination row written, TE2 as `nest.eh1c_slot_j1` against v5's `slot_C` | §7 Placement; §4.3 |
| 10 | CCEI2 K1 | Budgets in data-centre hours only | Both columns, with the factor per arm stated (×1.3–2.0; ×1.5–2.5 for the fp64-heavy main arm), κ_type measured in phase 0 | §6 |
| 11 | CCEI2 K2 | Memory rule must read reserved memory with headroom | v5's reserved-memory rule applied; main arm two-level; B = 48 fallback; fp64 shapes pre-warmed; packed Σ | §6; `mem.phase0` |
| 12 | CCEI2 K4 | Persistence beyond a minute is learned only from gaps inside a chunk | Stated what is learned across gaps, the synthetic-gap caveat, the gap-chunk gradient log, the long run as decisive | §3.1 |
| 13 | CCEI2 K6 | The coupling opens more doors than v8's R7 placeholder (the direction quantity) | R7, R7-d and the inverse arm's R7-i, each private with a guard test and the label | §7.8 |
| 14 | CCEI2 §4 (join) | `regressor = inverse`: EI5's per-frame inverse as the regressor, no carried Z | Written (xR), counted (482 tokens with the regressor written out; +17 % over the main arm written the same way), trained with L_pair under `inverse_grad = self`, collapse guards, K4 masks, equal-parameter comparison, fidelity rule | §"Count"; (xR); where-list; §3; §4.4; §7.12, §7.18 |
| 15 | CCEI3 S (serious) | The new-partner reset decides `partner_maps` and `mourn.drains` by code | Reset only at a life's birth; partner tags through `partner_maps` {one, per}, drawn ½ / ½, no default; stash aged by the absence clock; drain rows unchanged | §4.1 (lines 3–4), `switch`; §7.14–7.16; `coupling.reset_birth_only`, `coupling.stash_aging` |
| 16 | CCEI3 m2 | H1 rate log at "off" only | Logged at every level | §7.4; logs |
| 17 | CCEI3 m3 | `aux_coupling` both "never adopted by loss" and under Rule A | One statement: a diagnostic, reported, outside Rule A | §3; §7.18 |
| 18 | CCEI3 m4 | Keep rows comparable only at "ages" | Other keep cells labelled "not comparable in EJ2" | §7.6 |
| 19 | CCEI3 provenance | Kuelz, Boyd and Butler 2022 unverified | Verified by web search (record and abstract) | §9 |
| 20 | CCEI3 §5 | Coupling × inverse refused until shown in three lines | Shown: the same three lines, the inverse as an underbraced, unstored definition of x | (xR); §"Count"; §7 joins |
| 21 | Report 134 (EI3, stated) | Direction is predictive, not causal | Kept stated; the direction quantity logged only, against surrogates; κ_t enters the decoder | §4.4; §7.8 |

## 11. Own objections (mine), each with a repair

1. **The main arm triples the state and is dominated by fp64 traffic.** Repair: the lean arm is booked at three seeds with a calibration eligibility condition, so Rule A can drop the main arm on evidence; packed storage halves Σ; a per-step Cholesky fp32 form is a named engineering fallback if phase 0's κ for the main arm exceeds 2.5.
2. **The AND rule inside a validity class discards valid data** (an eight-column voice group with one NaN column writes nothing on that frame). Repair: logged per class (share of frames discarded by the AND); if above 5 %, the class is split by the harness's validity pattern counts in phase 0 (a static regrouping, engineering, not an arm).
3. **Under `inverse_grad = self` the body map is not shaped for coupling at all.** That is the point of Principle 3's strong form, and it may cost loss. Repair: the `both` diagnostic measures the cost; the fidelity rule (§7.18) decides with the cost reported.
4. **The inverse reading from a fixed rest point is one step of an inverse, not an inference.** A frame far from z* is read with the error of a linearisation around each template. Repair: stated; the reconstruction residual on his frames is logged per group; a second step would need G_k's Jacobian per frame (×K cost) and is not offered.
5. **`partner_maps = per` cannot be contrasted on Seamless if lives keep one partner.** Repair: both paths are tested on synthetic tag switches; the contrast is reported as absent, as v8 states, and nothing is inferred from its absence.

## 12. Open

- Every operator switch (none decided; §7 lists each row as this entrant implements it, or "no place").
- Whether certainty per write group earns its state over certainty per person (Rule A, subject to calibration).
- Whether J1's context keys match the signed regressor (the nesting direction; Rule A).
- Whether the inverse regressor costs loss against the projection (the fidelity rule).
- Whether rw's windup ever helps after long gaps (Rule A, reported per gap decade).
- Joins for a later round, each to be counted: coupling × chain (four assignments as written); coupling with EJ4's tempered bank at d = 32 through a shared 16 × 32 map (`inv_dim = 32`), which stays three lines if the map is a projection.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
