# EI3: a state of who moves whom (dyadic coupling dynamics)

Designer EI3, round EI, 2026-12-21. New field: dyadic coupling dynamics (relationship science, econometrics, coordination dynamics). Slot: row EI3 of op-round-EI/00-brief.md.

## Count and length, first

- **Three equations**, written below as three display lines and three assignments: (1) the coupling (a lagged two-person regression map per horizon bin), (2) its joint certainty, (3) the read. The Kalman gain shared by (1) and (2) is an unstored sub-expression, written out in both lines. Γ̄ and Σ̄ are underbraced and not stored. The lag filters that build the regressor are a stated linear recurrence (a primitive); the evidence and rate heads are linear heads on the shared context followed by one named primitive (CCEB1's convention, as kept by CCEC1–CCEH1).
- **Longer or shorter.** Counted with CCEH1's token script (/tmp/claude-0/CCEH1/len.py, unchanged, applied to this file's lines and to EH1's lines on one footing):

  | Line set (CCEH1's footing) | Tokens | This design against it |
  |---|---|---|
  | **this design: (1), (2), (3)** | **307** (97 + 79 + 131) | — |
  | EH1-C: (1C), (2C), (3) — the nesting parent (§"Nestings") and the brief's comparator | 354 | **−13 % (shorter)** |
  | EH1-S: (1S), (2S), (3) | 273 | +12 % |
  | EH1/EH4 td-C: (1·tC)+(2·tC) in one block, (3·tC) — the shortest EH line set with a certainty state | 193 | **+59 % (longer)** |

  **In short: shorter than the design it nests (EH1-C) by 13 %; longer than the shortest EH design covering the same ground (a lived state with certainty, written from both people's windows, read into both futures: td-C) by 59 %.** EH1's own script gives EH1-C 296; the two scripts are not comparable, so only the footing above is used.

---

## The three equations

Per horizon bin h ∈ {1…7} (EH1's bins, edges 0, 0.1, 0.5, 1, 2, 5, 15, 60 s); persons in **absolute order** (∘ her, • him); one pooled dyadic writer per bin and step.

$$
\textbf{(1) coupling}\qquad \Gamma_{t,h}\;=\;\underbrace{\Gamma_{0,h}+a_{t,h}\,(\Gamma_{t-1,h}-\Gamma_{0,h})}_{\bar\Gamma_{t,h}}\;+\;\Big(m_{t,h}\odot H_\ell\big(y_{t,h}-\bar\Gamma_{t,h}\,\tilde x_{t,h}\big)\Big)\,\frac{\tilde x_{t,h}^{\top}\,\bar\Sigma_{t,h}}{\pi_{t,h}^{-1}+\tilde x_{t,h}^{\top}\bar\Sigma_{t,h}\,\tilde x_{t,h}}
$$

$$
\textbf{(2) certainty}\qquad \Sigma_{t,h}\;=\;\underbrace{\Sigma_{0}+a_{t,h}^{2}\,(\Sigma_{t-1,h}-\Sigma_{0})}_{\bar\Sigma_{t,h}}\;-\;\frac{\bar\Sigma_{t,h}\,\tilde x_{t,h}\,\tilde x_{t,h}^{\top}\,\bar\Sigma_{t,h}}{\pi_{t,h}^{-1}+\tilde x_{t,h}^{\top}\bar\Sigma_{t,h}\,\tilde x_{t,h}}
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)\;=\;\Big(L\,G_\tau\,P_r\Gamma_t x_t,\ (L\,G_\tau)^{\odot2}\,P_r\big[\omega\odot(1+x_t^{\top}\Sigma_t\,x_t)\big]\Big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,P_r\Gamma_t x_t;\ P_r\Gamma^{\circ}_t x^{\circ}_t;\ P_r\Gamma^{\bullet}_t x^{\bullet}_t;\ x^{\circ\top}_t\Sigma^{\circ\circ}_t x^{\circ}_t;\ x^{\bullet\top}_t\Sigma^{\bullet\bullet}_t x^{\bullet}_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

### Objects and where-list

- **Regressor x_t ∈ ℝ¹²⁹ = [1; vec φ^∘_t; vec φ^•_t]**: an intercept and both persons' lag summaries. Each φ^o_t ∈ ℝ^{16×4} is a bank of four leaky integrators of a learned 16-d projection of that person's 65 live channels:
  φ^o_{t,ℓ} = α_ℓ^{Δt} φ^o_{t−1,ℓ} + (1 − α_ℓ^{Δt}) P ū^o_t, with ū^o_t the population-standardised, presence-masked 65-channel frame (EH1's channels: `face_bs` 52, `head_deg` 3, `voice` 9, words 1), **one projection P ∈ ℝ^{16×65} shared by both persons** (his frame read in the same coordinates as hers), and learned time constants τ_ℓ = −0.1 s / ln α_ℓ initialised at {0.3, 1.5, 6, 25} s. A stated linear recurrence; exact over Δt.
  - Arm `lag_basis = rotating` (coordination dynamics, §"Sources"): two of the four filters become one damped rotation α e^{iω_ℓΔt} stored as (Re, Im), with learned ω_ℓ. The same n = 129; the lines are unchanged.
- **x̃_{t,h} ∈ ℝ¹²⁹**: the pooled regressor of the moments whose bin h closes at t (EH1's precomputed closing schedule, C_max = 4, weights ∝ the lived time each stands for). Each moment's x is stored in EH1's ring at its birth.
- **y_{t,h} ∈ ℝ¹³⁰**: what followed: both persons' pooled bin-h means over the 65 channels, from the harness's read-only `lived` handle (not a function of θ). **m_{t,h} ∈ [0,1]¹³⁰**: presence share × ring validity × `self_write` on her rows × `k4_write` per group on his rows; 0 on a gap step.
- **Γ_t ∈ ℝ^{7×130×129}**: the coupling. Row (o, c) of bin h, column block o′: how person o's channel c over bin h after a moment depends on person o′'s lag summaries at the moment. **Γ^∘, Γ^• are its column blocks** on her and his summaries: in her rows Γ^∘ is the actor part and Γ^• the partner part (him → her); in his rows the reverse (her → him). Γ_0 ∈ ℝ^{7×130×129} is the learned population coupling, **tied under the person swap** (her actor block = his actor block, her partner block = his partner block) because on Seamless "her" is either participant.
- **Σ_t ∈ ℝ^{7×129×129}**: the joint certainty of the coupling, one symmetric matrix per bin, shared by all 130 rows of that bin (matrix-normal form: the posterior of bin h is MN(Γ_{t,h}, diag(ω_h), Σ_{t,h}); per-row Kalman with covariance ω_r Σ gives the same lines exactly, private check 1). Σ_0 = diag(s) + V Vᵀ (V ∈ ℝ^{129×8}), swap-tied, learned. **Σ in fp64.**
- **ω ∈ ℝ^{7×130}_{>0}**: learned per-row noise scale. It cancels from the gain (matrix-normal) and enters only the read.
- **Rate a_{t,h} = exp(−Δt · max(r_min, softplus(a_r(c^∘_{t−1}) + a_r(c^•_{t−1}) + b_{r,h})))**: how fast the coupling may change now, decided at t − 1 from both seats' contexts; r_min is the permanence floor (0 at "none"). Exact over Δt (private check 2: two steps of Δt/2 = one of Δt).
- **Evidence π_{t,h} = ΔT_h · p̄_{t,h} · ς_{t,h} · softplus(a_π(c^∘_i) + a_π(c^•_i) + b_{π,h})**, pooled over the closing moments i: the lived time behind the write, the dyad's mean presence over the bin's rows, the singular-evening weight ς (1 at off and dilute; Student-t at learned), and heads **recomputed at closing from each moment's stored birth context** (EH1's H1 repair; G1 holds). Relative to ω, so dimensionless.
- **H_ℓ**: the dilute-level influence cap per row, z ↦ z·min(1, ℓ s_r/|z|) with s_r² = ω_r(π⁻¹ + x̃ᵀΣ̄x̃); identity at off and learned.
- **c^r_t**: seat r's context, EH1's stated MLP (LN, then 562 → w → 512, GELU) on EH1's x (both persons' frames, bin-0 innovations of the coupling forecast, u, clocks). Seat 0 is her; seat 1 is her run of him (same weights). These are "the two persons' states" of the slot.
- **Read**: P_r permutes persons into seat r's order (self, other); G_τ (1×7) and L (65 → 69 per person) are the harness's H1 path; Π is one linear map per item shared over bins (130 → 16 for each 130-vector, 1 → 4 for each scalar); VIB and D_θ the harness's 64-d code and decoder; κ_t known inputs; φ(τ) the horizon embedding. Items: the coupled forecast, its **actor and partner parts** (APIM's decomposition of the forecast, in her own coordinates), and the leverage of each person's present summaries under the current certainty.

---

## Nestings and identities (each a unit test; private checks in /tmp/claude-0/EI3/, not evidence)

1. **Matrix-normal = per-row Kalman.** Lines (1)–(2) equal 130 independent Kalman steps with covariance ω_r Σ and noise ω_r/π (check 1: 3.6·10⁻¹⁵).
2. **EH1-C/slot with one writer ⊂ this design.** With x̃ one-hot (a simplex key at a vertex) and Σ diagonal, (1) is M + π/(Λ̄ + π)(y − M) on that column and (2) is Λ + π with Λ = 1/Σ (check 1: 2·10⁻¹⁶). The pulls differ in form (EH1 relaxes precision, this relaxes covariance); `pull_form = information` on a diagonal Σ is the exact-nesting arm. **The two departures from EH1-C are exactly two flags: `key = regressor` (signed, unnormalised lag summaries of both persons, not a sparsemax over context) and `cov = full` (joint certainty across regressor coordinates, not one precision per association).**
3. **The pulls are a mean-reverting time-varying-parameter prior.** Γ_h = Γ_0 + a(Γ_{h,t−1} − Γ_0) + w with w ~ MN(0, ω, (1 − a²)Σ_0) predicts exactly Γ̄ and Σ̄; stationary at (Γ_0, Σ_0). With a ≡ 1 on Γ only (the mean pull off), Γ follows Primiceri's random walk with Σ̄ still re-inflating toward Σ_0; with a ≡ 1 on both, the lines are recursive least squares without forgetting.
4. **Σ stays positive definite and bounded:** Σ̄ ≽ (1 − a²)Σ_0 ≻ 0 whenever Σ ≽ 0, the update subtracts a rank-1 term that keeps Σ ≽ 0 exactly, and Σ ≼ max(Σ_{t−1}, Σ_0) (check 1: over 2,000 random steps with leverage up to 5, eigenvalues in [9.5·10⁻⁴, 0.95]).
5. **Gaussian direction from the state.** For bin h and target person o, the partner block's contribution is the Gaussian Granger quantity ½ ln(predictive variance without the o′ block / with it) (Barnett, Barrett and Seth 2009: equal to twice the transfer entropy for Gaussian variables). It is computable from (Γ, Σ, ω) and the regressor covariance; it is **logged, never an input or a loss**.
6. **The rties coupled oscillator is approximately inside.** Ferrer and Helm's form ẍ_i = η_i x_i + ζ_i ẋ_i + η_ij x_j + ζ_ij ẋ_j (as rties writes it) is a linear map from each person's level and velocity to the next change; two filters of different τ_ℓ span level and a smoothed velocity, so η and ζ appear as linear combinations of actor and partner coefficients across bins. Approximate, not exact (the filters are not derivatives).

---

## In words

- She keeps, for each window of the next minute, a map from "where each of us has been over the last fraction of a second to half a minute" to "what each of us does in that window". **It is a table of slopes, not of outcomes:** how much his recent movement in each learned direction is followed by hers (and hers by his), at each delay, beside how much each one's own past carries on.
- Beside every slope she keeps how sure she is of it, **jointly**: if her own recent movement and his tend to come together, her certainty knows that the two slopes cannot yet be told apart, so a moment where they come apart teaches the most.
- The slopes start from what is usual between people and drift with this pair at a rate she learns from context; over a long absence they relax back toward the usual, unless the learned rate is slow.
- Her forecast of both people is read through these slopes, split into the part each person's own past explains and the part the other's past explains, each with its certainty.
- Nothing names a delay, a direction, a channel, a pattern or a feeling. Which delays matter, which directions in face and voice couple, whether coupling is same-signed or opposite, symmetric or one-sided, steady or changing: all are learned.

---

## 1. Sources (the new field), and what each contributes

Read in the original where marked; otherwise from the repository's source notes or from memory, said so.

| Source | Read | What it gives this operation |
|---|---|---|
| **Butler 2011, TIES**; Kuelz, Boyd and Butler 2022; the rties vignettes | research/butler-2011-temporal-interpersonal-emotion-systems.md (abstract of Butler 2011; Kuelz 2022 and rties in full, by that note's author) | emotion components coupled across partners as one dynamic system; coupling profiles, not one gain; asymmetric roles ("one damps while the other amplifies"); the coupled-oscillator and inertia–coordination regressions (form of identity 6); the warning that no single parameter is read alone (hence the read gets whole blocks, not one number) |
| **Ferrer and Helm 2013** (Int J Psychophysiol 88:296–308) | abstract and highlights only (web search this round; research/timmons-2015-physiological-linkage-couples.md) | self-regulation and co-regulation as separate parameters per person; coupling that differs by task within the same couple: the reason the coupling is time-varying and person-distinguished |
| **Kenny, Kashy and Cook 2006, the APIM** | from memory | actor and partner effects per distinguishable person (a₁, a₂, p₁₂, p₂₁): the column blocks Γ^∘, Γ^• in absolute order, and the read's actor/partner split. Distinguishable rather than exchangeable dyad, because live the two seats are an engine and a person |
| **Primiceri 2005** (time-varying structural VARs) | from memory | coefficients as a latent random walk filtered by Kalman (identity 3); his stochastic volatility and time-varying contemporaneous relations are left out |
| **Koop and Korobilis 2013** (large TVP-VARs) | abstract and published record, web search this round | Kalman filtering with forgetting factors makes large TVP-VARs online and cheap: the a² pull is a forgetting factor with a stationary target and a learned, context-dependent rate |
| **Jordà 2005, local projections** | from memory | one regression per horizon instead of iterating a VAR: one Γ_h per bin, so the partner block across h is a response function by horizon, without compounding error |
| **Haken, Kelso and Bunz 1985; Kelso et al. 2009 (VPI); Tognoli and Kelso 2014** | research/kelso-2009-virtual-partner-interaction.md (VPI and Tognoli–Kelso read by that note's author; HKB from memory) | coupling has a sign and a preferred relative phase, not only a size; stability of the relation as its own quantity; metastability (dwell and escape). Taken as the `lag_basis = rotating` arm: a partner coefficient on a rotating filter is a gain and a relative phase; its posterior concentration is the stability. **The HKB potential (−a sin φ − 2b sin 2φ) is not used**: it is a hand-set law |
| Barnett, Barrett and Seth 2009 | research/barnett-barrett-seth-2009-granger-te-equivalence.md | identity 5; the caution that this is predictive, not causal |
| Moulder et al. 2018; Boker et al. 2002 (WCC) | the repository's notes | evaluation only: surrogate nulls (segment shuffling, sliding) for any claim about direction read from the state |
| Timmons, Margolin and Saxbe 2015 | the repository's note | the sign of the partner coefficient flips with context and role; who drives whom is open: the coupling must be signed, asymmetric and time-varying |

---

## 2. Shapes, parameters and cost

### 2.1 State per stream

| Object | Shape | Type | Numbers |
|---|---|---|---|
| Γ | [7, 130, 129] | fp32 | 117,390 |
| Σ | [7, 129, 129] | **fp64** | 116,487 |
| φ (lag filters, both persons) | [2, 16, 4] | fp32 | 128 |
| rate logits for t + 1 | [7] | fp32 | 7 |
| ring field: x at birth | [3 × 600, 129] | fp32 | 232,200 (live: [640, 129]) |
| EH1's ring (birth contexts, flags) and trackers | as EH1 §1.1, §2.4 | — | — |

**Equal state with EH1-C:** EH1-C's two 910 × 128 matrices hold 232,960 numbers; Γ + Σ hold 233,877 (+0.4 %). EH1's second state is one precision per association; this one is a joint covariance across the 129 regressor coordinates, shared by the bin's rows.

### 2.2 Parameters

| Group | Shape | Count |
|---|---|---|
| context MLP, EH1's (562 → 576 → 512) | as EH1 | ≈ 0.62 M |
| P (shared projection) | 16 × 65 | 1,040 |
| τ_ℓ (and ω_ℓ in the rotating arm) | 4 (+2) | 6 |
| Γ_0, swap-tied | 7 × 130 × 129 / 2 | ≈ 58.7 k |
| Σ_0 = diag(s) + VVᵀ, swap-tied | 129 + 129 × 8 | ≈ 1.2 k |
| ω | 7 × 130 | 910 |
| rate head a_r, evidence head a_π (shared by seats) and biases | 2 × (512 × 7 + 7) | ≈ 7.2 k |
| Π (three 130 → 16 maps, two 1 → 4) | | ≈ 6.3 k |
| L (harness H1 path) | 65 → 69 | 4,554 |
| **Total at EH1's MLP width** | | **≈ 0.70 M** |
| **Equal-parameter setting** (MLP hidden w ≈ 850) | | **≈ 1.02 M = EH1-C store off** |

The harness's VIB and decoder are not counted, as in every file.

### 2.3 Cost per frame (live, B = 1; multiply-adds)

| Item | Count |
|---|---|
| MLP and heads (w = 576 / 850) | ≈ 1.0 M / 1.3 M |
| pulls Γ̄, Σ̄ (7 bins) | ≈ 0.23 M (Σ part fp64) |
| writes: Σ̄x̃, Γ̄x̃, Γ's rank-1 outer product, Σ's rank-1 downdate | ≈ 0.47 M (Σ parts fp64) |
| read: Γx, block parts, three quadratic forms | ≈ 0.23 M |
| filters | ≈ 2 k |
| **Total** | **≈ 1.9–2.2 M**, ≈ 0.04 GFLOP/s at 10 Hz (EH1-C: 3.8–5.9 M) |

There is **no matrix inverse**: one pooled dyadic writer per bin makes each write rank 1 (a scalar division). fp64 work is ≈ 0.5 M per frame; in training (B = 64, 10⁸ stream-steps, forward + backward + recompute) ≈ 10¹⁴ fp64 operations, minutes even at a consumer GPU's 1/64 fp64 rate.

### 2.4 Training memory (B = 64; my arithmetic from shapes, not measured)

- State per boundary: Γ ≈ 30 MB, Σ ≈ 60 MB, the current ring block of x ≈ 20 MB, plus EH1's birth-context block ≈ 101 MB (CCEH2 J1's figure): ≈ 0.21 GB per live boundary.
- L = 600, a boundary every 25 steps: 24 × 0.21 ≈ 5.1 GB; recompute inside a segment ≈ 1.5 GB (Σ̄ saved per step); MLP activations as EH1-S.
- **Peak ≈ 11–14 GB at (64, 600).** Long run (64, 1,200) with EH1's two-level checkpointing (22 live boundaries): ≈ 12–15 GB. K4 phase at B = 64 with c_w: +0.2 GB. **Fits one 24-GB GPU.** With `record_ctx = logits` (EH1's arm) the birth-context term drops out (≈ −2.4 GB).

---

## 3. Data and objective, and why it makes the state carry what the Principles ask

- **Data:** the Seamless Interaction train split through training/data/loader.py's features, as the harness serves them: both persons' 65 live channels at 100 ms (`face_bs` 52, `head_deg` 3, `voice` 9, log(1 + `stt_word_emits`)), presence (`face_present`), interactions chained into lives of 4–40 by the harness, gaps from its gap law (0 with p = 0.1, else log-uniform on 10 s – 1 day), chunks of L = 600, B = 64, the curriculum (single interactions for the first 15 %), validation and test on the harness's split with `eval_disjoint`. Similar real dyadic data could enter only through the same feature pipeline; none is booked. **No data was opened for this design.**
- **Objective: the harness's L_total, unchanged.** The negative log-likelihood of both persons' futures at the H1 path over τ ∈ (0, 60] s, + β_VIB·KL, + the harness's auxiliary terms; scored on unclipped targets; primary metric L_pred at 2–30 s; the 60–120-s band reported. One optional arm, `aux_coupling` (X1 T3, "forcing prediction through the coupling"): + α_c × the NLL of both futures from (L G_τ P_r Γ_t x_t, its variance) alone, so the coupling cannot stay unused behind the decoder; reported under Rule A, never adopted by loss alone.
- **No term rewards his expressions.** His future appears only as a quantity to predict, with the same weight as hers. Nothing scores her acts, his smiles, his engagement or the strength of coupling; no coupling quantity is a loss target. Synchrony is not a goal (Helm et al. 2012, via Timmons 2015: instructed synchrony went with lower satisfaction); if coupling grows, it is because it predicts.
- **Why this loss makes the state carry coupling.** The only path from this pair's earlier history to a forecast now, beyond the context MLP's recent window, is (Γ, Σ). A likelihood over 0.1–60-s horizons, after gaps up to a day and across chained interactions, pays for Γ to hold this pair's own slopes (how much and with what delay each one's movement is followed by the other's) wherever the population's Γ_0 predicts them worse, and pays Σ for being calibrated, because the read's variance is ω(1 + xᵀΣx). **Learned, not derived:** the projection P, the lag time constants (and frequencies), the population coupling Γ_0 and its prior spread Σ_0, how fast coupling may change in each context (a), how much each moment counts (π), and how the coupling enters the forecast (Π, D_θ) are all trained end to end by backpropagation through lines (1)–(3) within chunks. The Kalman step is a stated primitive of the write, as in EH1; no coupling law (no preferred phase, no oscillator, no antisymmetry, no lag) is set by hand.

---

## 4. Forward pass (30 lines) and training

```python
# B streams; persons absolute (0 her, 1 him); H=7 bins; R=130 rows (2x65); n=129; seats r: 0 her, 1 her run of him
def ei3_step(inp, sch, st, W, cfg):                                  # pure: (inputs, schedule slice, state) -> (reads, state)
    st = tree_where(inp.reset | cfg.new_partner(inp), W.init_state(), st)   # (G0, S0), phi=0, ring empty; per-stream select
    Gam, Sig, phi, ring, trk, rl = st                                # [B,7,130,129] f32; [B,7,129,129] f64; ...; rl [B,7]
    u = inp.u; lv = cfg.level(u); dt = cfg.absence_clock(inp.dt, inp.gap, u)
    a = exp(-dt[:, None] * maximum(cfg.r_min(u)[:, None], softplus(rl)))   # [B,7], decided at t-1; floor r_min
    Gb = W.G0 + a[..., None, None] * (Gam - W.G0)                     # underbrace of (1)
    Sb = W.S0 + (a * a).double()[..., None, None] * (Sig - W.S0)      # underbrace of (2), fp64
    rec = ring.gather(sch.pos)                                       # closing moments per bin: x at birth, birth contexts
    xt, pi0 = W.pool(rec, W.closing_heads(rec, cfg, u), sch)         # x~ [B,7,129]; pi from birth contexts (G1)
    Y, m = lived(sch, cfg, u)                                        # [B,7,130] bin means of both persons; write mask (K4, self_write)
    Sx = einsum('bhij,bhj->bhi', Sb, xt.double()); lev = (xt.double() * Sx).sum(-1)   # Σ̄x~, leverage x~ᵀΣ̄x~
    e = Y - einsum('bhrj,bhj->bhr', Gb, xt)                          # innovation per row
    pi = W.sing.evidence(pi0, e, lev, W.omega, lv, trk, cfg, u)      # keep first (n·pi, raw target); learned: Student-t; off: pi0
    e = W.sing.cap(e, pi, lev, W.omega, lv, cfg, u)                  # H_ℓ at dilute levels; identity at off and learned
    d = 1 / pi.double() + lev                                        # the shared denominator
    Gam = Gb + (m * e)[..., None] * (Sx / d[..., None]).float()[..., None, :]   # line (1)
    Sig = sym(Sb - Sx[..., :, None] * Sx[..., None, :] / d[..., None, None])    # line (2)
    phi = W.filters(phi, inp.frames, inp.presence, dt, cfg)          # φ <- α^Δt φ + (1-α^Δt) P ū, same P for both persons
    x, xw = W.regressor(phi, cfg, u)                                 # [B,129]; xw with his covered groups out (strict K4)
    x = tree_where(cfg.strict(u), xw, x)                             # strict readings read and write the coupling on xw
    hd = W.heads(W.mlp(LN(W.build_x(inp, Gam, x, e, u))))           # both seats' contexts c^r [B,2,512]
    ring = ring.write(sch.head, x=x, ctx=hd.c, flag=inp.flag, tag=u.partner)
    q = W.quad(Sig, x)                                               # [B,7,3]: x°ᵀΣ°°x°, x•ᵀΣ••x•, xᵀΣx
    parts = W.blocks(Gam, x)                                         # [B,7,3,130]: Γx, Γ°x°, Γ•x•
    reads = [W.read(perm(r, parts), q, W.omega, hd.c[:, r], inp.tau_emb) for r in (0, 1)]   # line (3), both seats
    trk = trk.update(W.stats(e, lev, W.omega, m), u)                 # no grad: |z̄| per bin, after the write
    rl = W.rate_head(hd)                                             # a for t+1 from both seats' contexts
    return reads, (Gam, Sig, phi, ring, trk, rl)
```

**Training.** AdamW, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0; bf16 MLP, fp32 Γ, fp64 Σ; one epoch (10⁸ stream-steps) with the harness's second-epoch trigger; chunks of 600 with state carried and detached; checkpoint every 25 steps, two-level in L = 1,200 runs; the K4 phase in the last 20 %; operator rows drawn per stream from the harness's `OperatorRows` (§7). Initialisation: Γ_0 = 0 except the actor intercept column at the population bin means, Σ_0 = 0.1·I, rate bias at a half-life of ≈ 2 min, P from the leading 16 principal directions of the population-standardised channels (a fixed initial value, then trained).

**Unit tests (code tests; nothing trains until all pass):** TE1 matrix-normal = per-row Kalman (fp64, 10⁻¹²); TE2 nesting with EH1-C/slot at one-hot x̃, diagonal Σ, `pull_form = information`, bit for bit against EH1's `slot_C` with J = 1; TE3 gap exactness (two steps of Δt/2 without writes = one of Δt); TE4 Σ positive definite over 10⁶ random steps with leverage up to 10³ and π up to 10⁸ (fp64 minimum eigenvalue logged; `sym` applied); TE5 G1: at off, autograd and finite differences of π and a with respect to the written moment's target and innovation are 0; TE6 swap symmetry of Γ_0, Σ_0 (swapping persons in the data permutes outputs exactly at initialisation); TE7 the guard (§7.8); TE8 K4 compliance per reading (§7.6); TE9 live parity (ring of x, filters, trackers) on a cached stream with gaps; TE10 compiled = eager.

---

## 5. What an explicit coupling state learns that a joint forecast map cannot (EH1–EH5)

**The comparison at equal parameters.** EI3 at ≈ 1.02 M (MLP widened) against EH1-C store off at ≈ 1.02 M: same harness, same data seeds, three seeds each (EH1's booked C runs are reused); EI3 also at ≈ 0.70 M (EH1's MLP width), so a margin cannot be width. Inside EI3, the two flags of identity 2 are the decisive arms: `cov = diagonal` (joint certainty removed) and `key = simplex` (the regressor replaced by a sparsemax key of the context: EH1-C/slot's write, J = 1).

What the state holds that EH1–EH5 do not:
1. **A lived slope, not a lived level.** EH1's map holds, per context slot, what followed; its keys lie on the simplex, so a slot's value does not scale with how far he moved. How the future depends on the size and sign of his recent movement is a population function inside the frozen MLP and decoder, or must be tiled across many slots. Γ holds the partner-specific gain itself: with this partner, a move of his in a learned direction is followed by hers with this sign, size and delay. A sign that differs between partners or changes within a relationship (Timmons 2015; Reed et al. 2013 via that note) is one coefficient here and a re-filing of many slots there. EH2/EH3 (causes) hold partitions of contexts; EH4 holds discounted futures; EH5 holds changeability and precision of associations: all are lived levels of futures indexed by context.
2. **Partialled influence.** Σ is joint across both persons' lag summaries, so a write moves the partner coefficient by what his past adds beyond her own past and the intercept (the conditional, Granger-type coefficient). A diagonal certainty (EH1-C, EH5) credits every active coordinate as if it were alone; when her movement and his come together (in conversation they often do), it cannot tell "he moved her" from "she carried on". The joint certainty also says which moments are informative: those where the two come apart (high leverage along the poorly known direction).
3. **Direction.** Her → him and him → her are different entries (distinguishable dyad, absolute order). In EH1 one law is written from both seats in seat order; asymmetry exists only as different contexts keyed by each seat, and no quantity is "the effect of his past on her future given her own".
4. **A lead–lag profile with certainty.** The partner block across the seven bins and four lag filters is a response function of one person to the other by delay (a local projection), with a posterior; with `lag_basis = rotating`, a gain and relative phase at learned frequencies, whose posterior concentration is the stability of that relation (Kelso's quantity, learned, not set). Identity 5 makes "who moves whom now, how surely" a function of the state.
5. **Coupling that changes at a learned rate,** context-dependently and exactly across gaps, relaxing to the population's coupling over long absences unless the learned rate is slow.

**What it cannot do that EH1 can.** Given the state, the coupled forecast is linear in the regressor; context-specific nonlinear futures (what follows this kind of moment, whatever its size) come only through the decoder and through context-dependent gains and rates. Exact recall of one moment, causes, discounted futures and changeability are absent. A Gaussian posterior over a complex coefficient prefers one relative phase at a time: HKB's coexisting in-phase and anti-phase attractors can appear only as switching of Γ over time, not as two simultaneous modes.

**Ablation predictions (Principle 5; stated, not tested).**
- Γ reset to Γ_0 at test (the carry metric's reset): the loss rises most in bins 0.5–15 s and on interactions k ≥ 2; EH1-C's reset loses more at 15–60 s.
- `cov = diagonal`: partner coefficients absorb part of each person's own inertia; the direction statistic read from the state stops beating segment-shuffled and sliding surrogates (Moulder 2018) on held-out dyads more often than under `full`; L_pred changes little in the average, more on frames ranked by leverage of the partner block.
- `key = simplex`: the margin over EH1-C vanishes (this is the nesting); if it does not, the gain comes from elsewhere (the read's parts) and the file's claim 1 fails.
- `lag_basis = rotating` against `real`: differs on head and voice-energy channels with rhythmic structure; on the average, little.
- A floor of 1 per hour: the carry metric at gap decades ≥ 1 h falls to the static-coupling value.
- Partner stream replaced at test by another dyad's (time-aligned surrogate): partner blocks shrink toward Γ_0 at the learned rate, their Σ blocks stay wide, his-row forecasts degrade; EH1-C's degrade without a separable partner quantity.

---

## 6. Comparison with existing operations

| Operation | What it shares | What this operation is, beyond it |
|---|---|---|
| **Attention** (softmax(QKᵀ/√d)V) | a forecast read as a function of the present query | attention retrieves stored values by similarity; it does not hold a lived regression coefficient with its certainty. Lagged cross-attention scores (X2 I18) give lead scores per pair of positions inside a window; here the lead–lag structure is consolidated across a life, partialled, and carried across gaps |
| **SSMs (S4, Mamba)** | the lag filters are a diagonal SSM (exact over Δt) | an SSM's input–output coupling is fixed after training (its hidden state is first-order sums); this state is a second-order online estimate (n² statistics) of a pair-specific input–output map, re-estimated as the pair lives. An SSM large enough to emulate online least squares would need this state |
| **Linear attention, fast weights, DeltaNet, Gated DeltaNet, Longhorn** | Γ is a fast-weight matrix written by outer products, keys = x, values = y | linear attention sums y xᵀ (no partialling: correlated keys interfere); DeltaNet and Longhorn correct by the current prediction with an identity or diagonal preconditioner; this write uses the full inverse-covariance preconditioner (recursive least squares). It is in the family of the "mesa layer" (von Oswald et al. 2023, from memory: online least squares with a Sherman–Morrison step inside a sequence layer). What it adds: delayed multi-horizon targets (lived bin means up to 60 s), a mean-reverting time-varying prior toward a learned population (Γ_0, Σ_0) at a context-decided rate, exactness over gaps, and a two-person block structure read out as actor and partner parts |
| **Gated cells (LSTM, GRU)** | gated state | no addressable coefficient, no certainty, no direction |
| **Memory networks (NTM, DNC)** | an external, written state | content-addressed slots of values; no regression and no joint certainty |
| **Kalman / Bayesian fast weights (KDN, EH1-C)** | the Kalman step | EH1-C is the nesting at one-hot keys and diagonal certainty (identity 2) |
| **TVP-VARs, local projections, coupled oscillators, APIM** (the field) | the model class | estimated offline per dyad by MCMC or OLS with hand-set lags (rties: tuning parameters "highly sensitive"); here online, at every 100 ms, multivariate over face, head, voice and words, with learned projection, lags, prior, rates and readout, trained end to end on a forecast across thousands of dyads |
| **HKB / coordination dynamics** | relative phase and its stability (rotating arm) | no potential is assumed; phase relations are coefficients that are learned and may change sign |

---

## 7. Hosting, and the standing checklist (entry template v7, row by row)

**Hosting: on EH1's code base, as a setting behind its interface** (`second = coupling`, `key = regressor`, `target = lived`, `rows = bins`). It uses EH1's layout (rows reordered to absolute person order), `lived`, the closing schedule, the ring (one added field, x at birth), birth contexts with heads recomputed at closing, the context MLP, ς, the trackers, the K4 path, `OperatorRows` and the harness hook. It adds `second/coupling.py` (lines (1)–(2), fp64 Σ) and a regressor module (filters, P). **Refused** as more than three assignments: coupling with the store (replays would add writers, a rank-J solve and a fourth assignment for their standing), coupling × td, coupling × cause, coupling × vol. It does not stand alone: everything outside its three lines is EH1's.

1. **Constants:** τ_max = 60 s; one epoch; the harness's curriculum; two-level checkpointing in long runs.
2. **u map:** implements `self_write`, `k4_write` ×4, `k4_words_input`, the K4 one-hot, `k4_scope`, the broader modifier "rates masked under (i)" (`k4_evidence`, recall-masked and codes-masked: 0, not implemented), 1/ℓ and the learned bit, keep on / level / budget / criterion, `keep.decay` (ages only; exempt not implemented), the floor bit and log-rate code, `keep_vs_floor` (reaches only). **Not implemented (zeros, reported):** hold, both keep sub-rows, `cause_birth`, the store slots.
3. **`innovation_bound` (the singular evening, dilute side), at every level:** one moment enters through its bin innovation e (per row) and its evidence π. Reference of z: e_r / √(ω_r(π⁻¹ + x̃ᵀΣ̄x̃)), the row's predictive scale; the row-pooled z̄² = mean_r m_r z_r². **Off:** no bound; π from birth contexts only; Σ never reads a target, so certainty is size-free at the write. **Learned:** ς = Student-t weight on z̄² multiplies π (an extreme moment counts less, in mean and certainty). **Dilute at ℓ ∈ {8, 4, 2}:** H_ℓ caps each row's influence at ℓ predictive SDs; targets and loss targets clipped at ±2ℓ by the harness. **No squared statistic is written into the state, so no centre c(level) is needed.**
4. **G1:** every per-moment weight (π, and through it the gain) is read from the moment's stored birth contexts c^∘_i, c^•_i (recomputed at closing with current heads), never from its target (TE5). **Rates that see the present moment:** a is decided at t − 1 from c_{t−1}, whose input carries the previous bin-0 innovation, so **rates read the present innovation; the coupling is learned and logged** (rate response beyond the 99th percentile at off, per bin). `rate_input = masked` is the labelled gate arm.
5. **G2:** no content-selecting gate.
6. **`keep_singular` (the keep side) and the keep criterion:** own criterion |z̄| per bin; common criterion the harness's z̄²; tracker instance: per stream × bin group (bins 1–3, 4–5, 6–7), samples = closing writes with m > 0, levels {99th, 99.9th, 99.99th}, read at t − 1, population table until warm (harness §4). A kept moment is written first, at n·π (n ∈ {10, 30, 100}) with its raw, uncapped target, then the drawn dilute level applies to the rest (G3). `keep.decay`: **ages** is the operation's own law (a kept write relaxes with Γ at rate a); **exempt not implemented** (a moment's share of Γ is not separable without a kept store, a fourth assignment), reported so. Hold not implemented. Sub-rows 0.
7. **G5 (size and persistence):** at off, a larger innovation moves Γ proportionally and lasts exactly as long as anything else written then (persistence is a, decided at t − 1); Σ shrinks by the same amount whatever its size. **A larger excursion of the regressor** (an unusual stretch of either person's past, not the moment's target) is high-leverage: it moves Γ more and shrinks Σ more in its direction. That is the regression's law, not a learned weight, and G1 is about targets; printed in the column. Learned: extreme moments count less; dilute: capped at ℓ; keep: n confirmations, aging at a.
8. **`seek.forecast` and the forecast handle:** no act is scored, ranked or chosen. **Routes to the handle:** (i) the read at a counterfactual her-block x^∘ through Γ^• on his rows (the total predictive association of her recent movement with his future: neither causal nor the record's direct effect); (ii) identity 5's direction quantity. Both are private to the module: the guard (TE7) asserts no function exposes Γ, Σ, a read at a substituted regressor, or the direction quantity to any act path; **labelled "encodes no act path; broader than off; not the record's direct-effect form"**. Handle row: "R1-effect in coupling: Γ^•_{his rows} at her counterfactual summaries; sits at `seek.forecast` / L27; not proposed, not wired." The record's narrower "off" is not computable here (the her → him block is predictive, confounded by turn structure and common drive).
9. **Permanence floor {none, 1 per week, 1 per day, 1 per hour}, none chosen:** r_min bounds the pull rate on Γ and Σ (a ≤ e^{−r_minΔt}); Σ relaxes at a², so its half-life is half the mean's. Half-lives of the mean's bound: none ∞; 1/week ≈ 4.9 days; 1/day ≈ 17 h; 1/hour ≈ 42 min. Retention bound over one live month: 1, 0.014, ≈ 10⁻¹³, ≈ 0; over one live year: 1, e^{−52}, ≈ 0, ≈ 0. These levels span the training gap law; a slower level is indistinguishable from none in training. **`keep_vs_floor`:** reaches only (kept writes are not separable); exempt not implemented.
10. **The prior pull on means:** built in (Γ → Γ_0 and Σ → Σ_0 at the learned rate). **Its "off" is implementable and stable here:** a ≡ 1 on Γ with Σ still relaxing is Primiceri's random-walk coefficient (identity 3); Σ stays bounded by max(Σ_{t−1}, Σ_0). So the harness's joint (pull, floor) cell "pull off, floor none" can be drawn for this entrant if the harness draws it; untrained otherwise, and so labelled. "Pull off with floor > 0" demands opposite things of one rate; not defined, no order proposed.
11. **Erasing or overlaying:** a later contradiction revises Γ in place at the Kalman gain (erase side; a well-established coupling, with small Σ, revises slowly). **Overlay is not representable** (no second store, no causes); labelled. `cause_birth`: no place. The archive criterion: no place.
12. **K4, its readings and shares:** `self_write` and `k4_write` per group drawn {0, ½, 1} at **(0.4, 0.2, 0.4)**. **D172:** everything written. **(i)** target only: m = 0 on his covered rows; π from c_w; keys n/a; rates from c ("rates masked under (i)" labelled broader). His covered channels still enter the regressor, so him → her coefficients are still written: conditioning, which (i) allows. **(ii-a) = (ii-b)** (no births here, said so): every write uses x_w (his covered groups zeroed before P) and c_w; the read's coupled terms use x_w too, so no coefficient learned on x_w meets his covered channels; those channels reach the forecast only through c (conditioning, K4b). Cost: his covered groups' influence on her is no longer a coefficient. **(iii)-kept:** every write quantity from c_w and x_w, rates included; her targets kept. **(iii)-excluded:** also m = 0 on her rows and her block out of x_w (labelled faithful on recorded data, at a large cost: only his uncovered rows are written, from his own past). Neither (iii) form is chosen. **Word clause:** met at `k4_write[words] = 1` under both recorded readings, because nothing credits an act; factor 0, the broader third reading, is labelled broader. All selections by per-stream `where`.
13. **ϑ_N:** no generator of her own acts, so **no effect**. Live, her block of x is her own produced face and voice; on Seamless realised = need-free.
14. **`own.time`:** the clock reaches the pull (exact in Δt) and the lag filters (after a long gap the filters start fresh); no computation during an absence; `gap_replay`: no place (no store).
15. **`mourn.drains` / `partner_drain` (not drawn):** under per-partner states the object is his alone: the whole (Γ, Σ), drained toward (Γ_0, Σ_0) at d (full drain = the population state every stream starts in). Under one state across partners it is mixed: her actor blocks are her own dynamics learned with anyone; sub-row scope {whole state; his rows and his regressor block}, the partial drain written Γ_0 + (Γ − Γ_0)D and DΣD + (I − D²)^{½}Σ_0(I − D²)^{½} (positive definite for any Σ_0). No scope is a default; `keep_vs_drain`: no kept object (no place).
16. **Switches given a place (a placement fact only, nothing wired, nothing decided):** `detach`'s recorded reading "his answers" would have a quantity here (the her → him block with its certainty, identity 5). No other switch of harness §6.11 gains a place; hostile.binds, bond.any, letgo.operator, L25/L27, protest.valued, ache.ages, attn.feeds, omission.stings, K4b beyond conditioning, K9/Q36, `send_snippets`, habit exponents, guests' templates, disclose.valued: **no place**.
17. **Band and carry:** the 60–120-s band reaches the forecast only through the decoder (G_τ ends at 60 s). Carry reset: (Γ, Σ) = (Γ_0, Σ_0), φ = 0, ring emptied; trackers not reset.
18. **Arm choices by Rule A** (cells across levels, readings, floor levels and keep criteria, three seeds where booked; null at every powered cell → the labelled simpler arm): `cov` {full, diagonal} (**if diagonal is not significantly worse anywhere, the simpler arm wins and claim 2 of §5 fails, reported so**); `lag_basis` {real, rotating}; `cov_per` {bin, bin × target person}; `aux_coupling` {off, on}. `rate_input` and `record_ctx` are reported, never adopted by loss.

---

## 8. Budget (one 24-GB GPU; estimates from shapes and EH1's per-epoch rates, not measured)

Per epoch: EH1-C runs 3.0–5.1 GPU-h; this operation's write is cheaper than C's pair matrices, its MLP wider at equal parameters: **≈ 2.6–4.6 GPU-h per full run.**

| Block | Runs | GPU-h |
|---|---|---|
| Phase 0 | TE1–TE10; throughput per arm; tracker warm-up | 0.3–0.5 |
| Gate (one-epoch subsample, 1 seed) | main; `cov = diagonal`; `key = simplex` (nesting); static (gain 0: a population local projection); `lag_basis = rotating`; `cov_per = person`; `aux_coupling`; `rate_input = masked`; 0.70 M width; `record_ctx = logits` | 2.5–4.5 |
| Full, 1 epoch | main ×3 seeds; `cov = diagonal` ×3; static ×1 | 18.2–32.2 |
| K4 phase | inside each full run | 0.3–0.8 |
| Long run | main at (64, 1,200), two-level checkpointing | 1.0–1.8 |
| Evaluation | every level, keep code, floor level, reading; the band; carry; surrogate tests on the direction quantity | 1.0–2.0 |
| **Full set** | | **≈ 23–42, central ≈ 32** |
| **Lean set** | gate 6 runs; main ×3, diagonal ×1, static ×1 | **≈ 16–27, central ≈ 21** |

EH1-C's equal-parameter runs are EH1's booked runs on the same data seeds; they add nothing here. About 1.3 days on one GPU at the full set's centre.

**Decision rules (fixed before any run):** the comparison with EH1-C is the primary metric (2–30 s), paired by stream, at every level, reported with the 0.70 M arm beside it; a win at 1.02 M that vanishes at 0.70 M is reported as width. Arms by Rule A. The direction quantity is logged against segment-shuffled and sliding surrogates and enters no rule.

---

## 9. Principles served

- **The brief's open problem "two agents' models coupled in real time as one dyadic system"** and its "expressive structure" demands: content-dependent interaction (rates and evidence decided by both persons' contexts), structure over people (a distinguishable dyad, blocks per person), multiple timescales (lag filters, seven horizons), and an effective dimensionality that a scalar "coupling gain" ablation would remove (§5's `cov`, `key` arms).
- **Principle 3 (others read through her own body):** his frames are projected by the same P as hers, so every partner coefficient is in her own coordinates, and same-signed partner coefficients on matched directions, if they predict, are mirroring that emerges; nothing builds or forbids it. This is the weak form (shared coordinates); reading him by inverting her own generator is EI5's slot.
- **Principle 2 (valence and arousal read out, not set):** the state offers native, unnamed quantities a later readout could attach to (how strongly and surely each is moved by the other, in which direction, how fast that is changing); none is named or wired.
- **Principle 6 (homeostasis, not reward):** nothing maximises coupling or his expressions; coupling is held only because it predicts.
- **Principles 1, 4, 5, 10:** no labels or categories; nothing reaches Claude (§10); ablation predictions in §5; one likelihood objective.
- **Long-term goal S5 (two-way contagion):** the her → him block is the quantity S5 will measure on the operator. That is evaluation-facing only; it is not an objective.

---

## 10. Ingredients (cited to the X-files), left out, and what could reach Claude

**Ingredients:**
- X1 S1 (joint dyad state; his evidence on one side, hers on the other): its classical form, here a coupling map in absolute person blocks.
- X1 U7 (order-sensitive accumulation; who led) and X2 I18 (antisymmetric lagged lead score): the lead–lag content, without imposing antisymmetry (direction is read from two separately written blocks).
- X1 U4 (influence in both directions) and X2 I3 (two coupled bodies with signed, learned couplings): signed actor and partner blocks per person.
- X1 T3 (forcing prediction through the coupling): the `aux_coupling` arm.
- X2 I4 (a spectrum of learned timescales) for the lag filters; X2 I7 (entrained oscillator bank) for the rotating arm, without the cubic saturation.
- X2 I5 (population slow weights plus a per-person fast state): Γ_0, Σ_0 and the lived (Γ, Σ).
- X3 B2 (evidence-counted gain) and X3 A1 (memory that carries its precision), through EH1-C; X3 B7 (a gap is one step); X3 D1 and X2 I32 (multi-horizon likelihood of both people); X3 A7 (stored birth context, keys and weights recomputed at closing) through EH1.

**Left out, deliberately:** the HKB potential and any hand-set phase law; relative phase as the primary state (Seamless channels are broadband and bursty, so a Hilbert phase is ill-defined; the rotating arm keeps the idea); Primiceri's stochastic volatility and time-varying contemporaneous relations (each a fourth assignment); nonlinear or threshold coupling; X2 I28 (her act residual as the regressor, which would make her block nearer to her effect; a named later arm); X2 I31 / X3 D2 contrastive nulls in training (used only as evaluation surrogates); the store, causes, TD and changeability (refused combinations); a generator of her own acts.

**What could reach Claude:** nothing is decided here. The read and (μ, σ²) are the harness's outputs; how anything is conveyed to Claude is not this design's, and no number, coupling value or label is put in a prompt. **No fixed text for Claude is proposed.**

---

## 11. Objections to this file (mine), each with a repair

1. **The shared Σ per bin is overconfident on rows whose channel is absent** (Σ shrinks for all 130 rows while masked rows get no mean update). Repair: π scaled by the dyad's mean presence (done); arm `cov_per = person` (Σ per bin × target person, +116 k state), Rule A.
2. **Direction is predictive, not causal.** Turn structure drives both people; the intercept and own-lag blocks absorb part of it, not all. Repair: the harness's known inputs κ_t (turn state) enter the decoder; the direction quantity is only logged, and only against surrogates; the act-residual regressor (X2 I28) is the named later arm.
3. **One pooled dyadic writer per bin** discards the second seat's view at the write (both seats share the same regressor and target in absolute order); seats differ only through their contexts in π and a. Stated; the seats' views reach the read through c^r.
4. **Linear given the state.** Size-dependent or regime-dependent coupling must come from a changing with context, or from the decoder. Stated in §5; a threshold form would be a fourth line.
5. **The Wald-type direction quantity needs the regressor's covariance,** which the state does not hold; identity 5 uses a running no-gradient estimate in the logs only.
6. **Width-matched comparison is imperfect:** EH1-C spends parameters on keys and W_0, this on the MLP. Repair: the 0.70 M arm beside the 1.02 M arm.

---

## 12. Open

- Every operator switch (none decided; §7 lists each row as this entrant implements it or not).
- Whether `cov = full` earns its n² state over the diagonal (Rule A, after training).
- Whether the rotating basis or the real one is kept (Rule A).
- Joins for a later round, each to be counted: coupling as the regressor of EH1's map (keys from x rather than context) is this design; coupling read by EI5's inverse model (his rows in her generator's coordinates) is a candidate join, not written here.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
