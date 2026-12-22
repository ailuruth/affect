# EU5: her state as a weighted set of hypotheses (differentiable sequential Monte Carlo)

Designer EU5, round EU, 2026-12-22. Slot: the EU5 row of op-round-EU/00-brief.md. **New field: differentiable sequential Monte Carlo** (learned proposals, variational SMC, particle-filter recurrent networks, soft and optimal-transport resampling). Her state is a small weighted set of hypotheses over unnamed latent causes of both people's next seconds. A learned proposal moves them, a soft rule resamples them, and the objective is forecasting. The particle count is engineering. Written as a family on v10.5's slot interface (ET1, A.10), so that v10.6 can host it as [P-EU5].

**Read for this file:** op-round-EU/00-brief.md; problem-core-operation.md (the decisions of 2026-12-13 and 2026-12-21); brief.md at the repository root (there is no research/mechanism/brief.md); the top of report.md (the summary, the open list with its context notes through round ET, Report 145); critic-CCET1.md and critic-CCET2.md in full, and critic-CCET3.md in its count, summary, checklist, slots, rulings and context notes. **ET1** (v10.5 + harness v19) was read in its displays, where-list items 1–7, forward pass, guard, §3–§8, A.10 and B.5–B.14, with the slot contract items 1–22 from EP1, EQ1, ER5 and ES1. **The nearest earlier lines**, read where they define state, objective, price and rows: v10's Setting C (the Kalman fast weights, in ET1's display); EQ6 (timed contingency, final: displays, §6, §11–§13); EH2 (the latent-cause line: displays and objects). Also read: the X-files' S6, U10, I6, A9, B6 and B7 entries and their "dropped" list (op-round-EA/X1–X3). training/data/README.md was read for shapes only. **No data was opened.**

**Private files** in /tmp/claude-0/EU5/ (none of this is evidence): len.py (CCEH1's script, copied unchanged from CCET1's copy) and disp.md (this file's display blocks), for the count; a ten-line Monte Carlo check that the soft-resampling correction keeps the unnormalised weighted mean unbiased (it does; the self-normalised mean carries the usual O(1/N) bias of SMC).

**Web (primary sources checked by search, §7):** Gordon, Salmond and Smith 1993; Gu, Ghahramani and Turner 2015; Maddison et al. 2017; Le et al. 2018; Naesseth et al. 2018; Karkus, Hsu and Lee 2018; Jonschkowski, Rastogi and Brock 2018; Ma, Karkus, Hsu and Lee 2020; Zhu, Murphy and Jonschkowski 2020; Corenflos et al. 2021; Ścibior and Wood 2021 (title and arXiv number only). Every other citation is from memory and marked so where it carries a claim.

---

## Count and length, first

- **Count: three display lines, three assignments; two state rules (R-R1): the cloud Z and its log-weights ℓ.** The ancestor draw A is a per-frame quantity inside line (1), not carried state.
- **Counting convention:** CCEB1's as kept through CCEN1, with CCEN1's R-N1 and CCEO1's R-O1 to R-O6. Counted with CCEH1's script (CCET1's copy, unchanged) over the three blocks, labels included: **(1) 175, (2) 94, (3) 123 = 392**, with x^r a symbol.
- **R footings** (the EQ6/ES3 footing, as CCET1 states it): under `strong`, x^r_t = [R(y^r_t, m^r_t); m^r_t] costs **+20** (my run on that clause), so **R sym. 412**; with R's block written once (+103 on that footing), **R wr. 495**. Printed as **392 / 412 / 495** (weak / R sym. / R wr.).
- **Longer or shorter: a new field, so against the nearest earlier lines I name** (same script, same footing):

| Nearest earlier line | Its count | EU5 | Difference |
|---|---|---|---|
| **v10 Setting C, the Kalman fast weights** (a carried mean and certainty; the closest in kind: a carried belief), weak footing | 354 (104 + 94 + 156) | 392 | **longer by 38 (+10.7 %)**; on R sym. +58 (+16.4 %) |
| EQ6 J-tc main | 560 / 580 / 663 | 392 / 412 / 495 | shorter by 168 (−30 %) |
| EH2, the latent-cause line (my run over its three displays) | 292 | 392 | longer by 100 (+34 %) |
| ET5 J-vp (the shortest new state in the record) | 372 / 392 / 475 | 392 / 412 / 495 | longer by 20 (+5.4 %) |

- **Nothing is hidden.** Every symbol outside the three lines is a stated primitive (log-softmax, clip, a Gaussian log-density, a categorical draw by inverse CDF on keyed uniforms, a GRU cell, stated MLPs, the host's D_θ, VIB, Π and κ_t, φ(τ)), a parameter, a schedule fact (ρ_t, Δt_t, the absence-flow stance) or the host's keep multiplicity n_t.

---

## The three equations

Seats r ∈ {∘ her, • him}. N particles n = 1…N, each z^n_t ∈ ℝ^d. ℓ_t ∈ ℝ^N are normalised log-weights. x^r_t is seat r's frame as her state reads it (under `strong`, through her body map R, with masks).

$$
\textbf{(1) weigh}\qquad \ell^n_t=\log\operatorname{softmax}_n\!\Big(\lambda^{A^n_t}_t-\rho_t\log\big(\alpha\,e^{\lambda^{A^n_t}_t}+\tfrac{1-\alpha}{N}\big)\Big),\quad \lambda_t=\log\operatorname{softmax}_n\!\Big(\omega_t\,\ell^n_{t-1}+\operatorname{clip}\big(u^n_t-\bar u_t,\,-c,\,c\big)\Big),\quad u^n_t=n_t\textstyle\sum_r\beta_r\,\mathbf 1^{\top}\big[k^r_t\odot\log\mathcal N\big(x^r_t;\,G^r_\psi(z^n_{t-1})\big)\big],\quad A^n_t\sim\rho_t\operatorname{Cat}\big(\alpha\,e^{\lambda_t}+\tfrac{1-\alpha}{N}\big)+(1-\rho_t)\,\delta_n,\quad \omega_t=e^{-\Delta t_t\operatorname{softplus}(r_\omega)}
$$

$$
\textbf{(2) move}\qquad z^n_t=\bar W^n_0+\gamma_t\odot\Big(\mathrm{GRU}_\phi\big(z^{A^n_t}_{t-1},\,e_t\big)-\bar W^n_0\Big)+e^{\frac12 s_\phi(z^{A^n_t}_{t-1},\,e_t)}\odot\varepsilon^n_t,\quad e_t=E_\phi(x_t),\quad \gamma_t=e^{-\Delta t_t\operatorname{softplus}(r_z)}
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\Big(\textstyle\sum_n e^{\ell^n_t}\mu^{r,n}_t(\tau),\ \sum_n e^{\ell^n_t}\big[\sigma^{2\,r,n}_t(\tau)+\big(\mu^{r,n}_t(\tau)-\mu^r_t(\tau)\big)^{\odot2}\big]\Big),\quad \big(\mu^{r,n}_t,\,\sigma^{2\,r,n}_t\big)(\tau)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,z^n_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**Under `strong` and `complete`** both seats' inputs are read through her body map (EQ6's (1s), R as v9's frozen map, unchanged):
x^r_t = [R(y^r_t, m^r_t); m^r_t] (+20 tokens; R's block as EQ6's (1s)).

- **(1) weigh.** Each hypothesis is scored by how well it forecast, one frame ahead, the frame that has just arrived (both seats, as her body reads them). The score is tempered (β_r), centred over the cloud, clipped, and multiplied by the keep multiplicity. It is added to its old log-weight, which first fades toward uniform on the clock (ω_t). On a resampling frame (ρ_t = 1) each slot draws an ancestor from the soft law α·w + (1 − α)/N (Karkus, Hsu and Lee 2018), and the weight carries the importance correction w/q, so the weighted cloud still represents the same distribution.
- **(2) move.** Each slot takes its ancestor's hypothesis one step forward with a GRU that reads the present frame's encoding (the learned proposal), plus learned, hypothesis-dependent noise, while the whole cloud relaxes toward its population point W̄₀ on the clock.
- **(3) read.** Each hypothesis is decoded by the host's own decoder into a forecast of both people at every horizon. The read is the weighted mixture; (μ, σ²) are its first two moments for the host's interface, and the slot also exports the components (w, μⁿ, σ²ⁿ) for its mixture score.

**Order at each step:** (1) on the frame's evidence against Z_{t−1}; the ancestor draw on resampling frames; (2) on the drawn ancestors with x_t; (3). This is the **fully adapted auxiliary particle filter** order (Pitt and Shephard 1999, from memory): weight by the predictive likelihood p(x_t | z_{t−1}), then move by a transition that already sees x_t. For the learned model it targets (§4.2), no proposal-to-transition ratio is needed.

### Where-list (one stated primitive or parameter each)

- **x^r_t:** under `strong`/`complete`, [R(y^r, m^r); m^r] (readings 49 + masks 49 per seat, d_x = 196); under `weak`, cleaned features with validity (65 + 65 per seat, d_x = 260). On an absence row x is the iterator's absence row (validity 0, gap bit 1), with log(1 + Δ) appended.
- **k^r_t:** validity ⊙ the K4 write mask (`k4_write`, his seat at the whole-seat share; hers as the host serves it), per reading coordinate. It is zero on gap and pad frames, so absent channels contribute no evidence.
- **G^r_ψ:** a stated MLP d → 128 → (mean, log-variance) of seat r's readings (2 × 49 per seat under `strong`), applied to each particle. The log-variance is clamped to [−6, 6] (engineering).
- **β_r = softplus(b_r)/d_r:** one learned tempering per seat, initialised so that a frame moves log-weights by O(1) nats (b_r with softplus(b_r) = 1). At β_r = 1·d_r (untempered) line (1) is exact SMC for the learned model (§4.2).
- **ū_t:** the mean of u^n_t over n (log-softmax is shift-invariant, so centring changes nothing but the clip's reference).
- **c = 8 nats:** the per-frame clip (engineering; a bound that acts at "off", registered in `sing.bounds`, bite printed; §9).
- **n_t:** the host's keep multiplicity for frame t (`keep_lag = buffer`); n_t = 1 at "off".
- **ω_t, γ_t:** clocked rates with learned r_ω ∈ ℝ, r_z ∈ ℝ^d. The permanence floor clamps softplus(r) ≥ r_min (§9). Δt_t is 0.1 s on frames and κ_u(Δ) on the absence row, per the host's clock.
- **ρ_t:** the host schedule bit for resampling: 1 every k_r = 5 frames (0.5 s), never on gap or pad frames (a host integer, exempt from `num.hard` under CCET2's O-4).
- **α = 0.5:** the soft-resampling mixture (Ma et al. 2020 use 0.5); engineering.
- **A^n_t:** drawn by inverse CDF on keyed uniforms through `hard.categorical` (site `ps.anc`; v10.6 item U-1). A^n_t = n when ρ_t = 0.
- **W̄₀:** the population point w₀ ∈ ℝ^d at pull on; 0 at pull off ("toward holding nothing", EN5's cell). It is the same for every slot, so the operation is **equivariant to permutations of the particle index**, and the read is invariant.
- **E_φ:** a stated MLP d_x → 128 (GELU), applied once per frame and shared by all particles. **GRU_φ:** a GRU cell, input 128, hidden d = 64. **s_φ:** a linear map [z; e] (192) → d, the log-variance of the move.
- **ε^n_t ~ 𝒩(0, I):** counter-keyed (run seed, stream, interaction, frame, n) from the iterator's generator, the same law in training and live (U-2).
- **D_θ, VIB, Π, κ_t, φ(τ):** the host's read (v10 line (3)), called on [B·N] rows; Π takes [z^n; 𝟏_r] (d + 2 inputs).
- **Birth and drain (schedule facts):** z^n_0 = w₀ + e^{½s₀} ⊙ ε^n_0 (keyed), ℓ_0 = −log N, **whatever the pull**; s₀ ∈ ℝ^d is learned (the population cloud's spread).
- **The absence row (the absence-flow stance, settable live):** under "moves", line (2) runs on the absence row as written (the GRU sees log(1 + Δ); s_φ learns how far hypotheses spread over Δ). Under "only fades", GRU_φ is replaced by its input z and s_φ by s₀ + log(1 − γ_t^{⊙2}): an Ornstein–Uhlenbeck relaxation whose law converges to the population cloud 𝒩(W̄₀, e^{s₀}). On both, line (1) sees no evidence (k = 0), so the weights only fade (ω_t), and no resampling takes place.

### Nestings and special cases (exact by flags)

| Flags | What EU5 becomes | Test |
|---|---|---|
| N = 1 | ℓ ≡ 0, A ≡ 1: one GRU state with learned noise and a clocked decay, read by the host's decoder (a stochastic GRU; with s_φ → −∞, the deterministic GRU baseline) | `nest.ps_n1` |
| ρ ≡ 0 | sequential importance sampling: N GRUs, weights by accumulated tempered fit, never copied (a PF-RNN without resampling) | `nest.ps_sis` |
| ρ ≡ 0, ω ≡ 0, s_φ → −∞ | **X1 S6, "K replicas, weighted by fit, never averaged"**: w_t = softmax(one-frame fit), output Σ_n w_n D(zⁿ) | `nest.ps_s6` |
| β ≡ 0 | an equal-weight ensemble of N stochastic GRUs (a sampled predictive, no evidence) | `nest.ps_ensemble` |
| α = 1 | standard multinomial resampling (weights reset to uniform; no gradient through the resampled weights) | `nest.ps_hard` |
| β_r = d_r, ω ≡ 1, c = ∞ | **exact SMC for the learned model** (§4.2); L_G is then the FIVO / AESMC / VSMC objective | `nest.ps_fivo` |
| linear GRU_φ, linear-Gaussian G_ψ, constant s_φ, the exact cell above, N → ∞ | the weighted cloud's mean and covariance converge to the Kalman filter's for the linear-Gaussian model it then defines (standard SMC consistency; from memory) | an evaluation on synthetic tensors, not a nest |

---

## In words

- Her state is not one point but a small crowd of guesses about what both people are about to do, each with a weight.
- Every tenth of a second, each guess is judged by how well it foresaw the frame that just came in, both her own and his as her body reads it. Guesses that foresaw well gain weight; old judgements fade on the clock.
- Every half second the crowd is renewed: good guesses are copied, poor ones tend to drop out. The copying is soft, so a poor guess keeps some chance to survive, and the weights are corrected so the crowd still stands for the same belief.
- Each guess then moves forward by a learned step that reads the present frame, with learned spread of its own, and the crowd drifts slowly toward where a new life starts.
- Her forecast of both people, at every horizon, is the weighted mix of what each guess predicts. Two incompatible guesses give a two-humped forecast, never a forecast in the middle that neither guess makes.
- Nothing is named: a guess is a learned 64-number vector, and what the guesses come to stand for is whatever helps forecast both people.

---

## 1. Objections from the ET critics, and where EU5 answers them

EU5 is a new-field slot with no ET parent, so no ET objection is against it. The ET critics' points that bind any new family hosted on v10.5 are answered here, each with its repair and where it sits.

| # | ET finding (critic) | What it asks of a new family | EU5's repair | Where |
|---|---|---|---|---|
| 1 | Value coverage's window and "downstream" (CCET1 ET1-S1) | declare `max_delay`; type every leaf moved by a draw | **Acts are refused** (`acts_forms = ∅`), so the act guard does not run. `max_delay = 1` is declared anyway: a frame first moves ℓ and Z at the same step. The particle noise and the ancestor draw are her engine's own randomness, not an act; they enter no act reader | §5, U-7 |
| 2 | Determinism for bit-for-bit tests (CCET2 O-3) | deterministic kernels; same-key control runs | Ancestors are drawn by inverse CDF on keyed uniforms (no `multinomial` kernel); gathers, not scatters; every conformance test under deterministic algorithms with a same-key control run; batched-versus-per-frame tests to 10⁻⁶ relative | §5, U-1, U-2 |
| 3 | `num.hard` raises on raw comparisons (CCET2 O-4) | route hard ops through `num.hard`; input-only conditions exempt | The one state-derived hard op is the ancestor draw (`hard.categorical`, site `ps.anc`, new); ρ_t, gap and pad bits are schedule inputs (exempt); clip is not zero-derivative almost everywhere | U-1 |
| 4 | Absence rows must freeze rings and FIFOs (CCET2 §1.4 item 6) | a protocol clause | EU5 holds no ring or FIFO; on the absence row the evidence is zero and no resampling happens; line (2) follows the stance | where-list; §5 |
| 5 | `inp.pad` must be the identity in every family (CCET2 item 7) | pad frames change nothing | On pad frames: no evidence, no ω or γ step (Δt = 0), no move, no resampling, no key consumed (keys are indexed by real frame) | U-5 |
| 6 | Equal-state comparisons need a traced numel (CCET2 item 10) | `sets.equal_state` | EU5's state is N(d + 1) = 1,040 numbers; every decisive comparison is at that numel (§6.3) | U-8 |
| 7 | The ghost layout collides (all three) | — | not used: EU5 holds no ghost | — |
| 8 | Labels must not overclaim (CCET3, throughout) | label what a number means | Labels in §9–§10: "the weights are tempered; the cloud is not the Bayes posterior except at the exact cell"; "a guess is not a named state" | §9, §10 |

---

## 2. What a carried distribution adds over a mean and a variance, on Seamless's 100-ms windows

The brief's question. Each claim is stated from the equations and is a prediction to test, not a result.

1. **A joint, multimodal forecast of both people at once.** Line (3)'s components each forecast her **and** his features from one hypothesis. The read's law, as a mixture, couples her future and his: p(y°, y• | ·) = Σ_n w_n p(y° | zⁿ) p(y• | zⁿ). A mean-and-variance state with a per-feature Gaussian read (the host's L_pred) can carry neither multimodality nor cross-person dependence at a horizon. It can only widen the variance. On the voice-activity and onset columns at 2–30 s, the future is often two incompatible branches (one person's channel active and the other's quiet, or the reverse). A mean predicts the half-way value that neither branch produces (X1 S6's "never g(Σ w s)"; X3 A9's "the mean of the branches can be a command that does not produce the return").
2. **Resolution without travel.** When a frame favours one branch, line (1) moves the weights in that frame, and the read becomes that branch's forecast at once. A mean state must move its mean through intermediate values, or learn a jump through its gate. EU5 gets the switch from the reweighting, by construction.
3. **Certainty as dispersion of whole hypotheses, not a per-coordinate variance.** The cloud's spread is a learned, non-Gaussian, correlated belief, kept apart from the decoder's per-hypothesis noise σ²ⁿ. The Kalman fast weights hold a diagonal certainty per map coordinate.
4. **Partial observation handled natively.** A missing channel (a face out of frame, an invalid voice window) contributes zero evidence through k; hypotheses keep their weights on that channel's account, and the move still reads what is present.
5. **Across a gap, re-identification instead of drift.** Under "moves", hypotheses spread over an absence by a learned law in Δ, and the weights fade. On return, the first frames reweight sharply, so a hypothesis held at low weight before the gap can win in a few frames. Under "only fades", the cloud relaxes in law toward the population cloud. In both stances the weights carry no evidence across the gap that the gap itself did not leave.
6. **What it cannot add** (stated before any run): at most N = 16 branches; a hypothesis is a 64-vector, so the branches live in a learned space whose meaning is not fixed; with tempered weights the cloud is not the exact posterior of any model (§4.2); weight collapse in 130 dimensions at 10 Hz is the main risk, which β, the centring and the clip address (§6.4).

**The decisive ablation, written before any run (§6.3, C2): the moment-collapse arm.** Same N, d, parameters, objective and schedule. At every resampling frame the cloud is replaced by N keyed draws from the Gaussian with the weighted cloud's mean and diagonal variance, with uniform weights (Gaussian particle filtering, Kotecha and Djurić 2003, from memory). Everything except the carried shape is kept. **Predictions:** (P1) the gap in the joint mixture score L_mix between main and C2 grows with horizon and is largest (a) in stretches where main's components disagree on the voice-activity columns (a bimodality index of the components, logged), and (b) in the first 3 s after a gap; (P2) on the host's moment-matched Gaussian L_pred the gap is smaller than on L_mix, because the moment-matched read discards shape; (P3) the ESS/N of main is below C2's after a resolving frame (the reweighting does the work). If P1 fails, the carried shape adds nothing on these data at these sizes, and EU5's claim is refuted.

---

## 3. Shapes, parameters, cost and memory

**Parameters** (strong; d = 64, N = 16, d_x = 196, d_r = 49 per seat):

| Item | Count |
|---|---|
| E_φ (196 → 128) | 25,216 |
| GRU_φ (128 → 64) | 37,248 |
| s_φ (192 → 64) | 12,352 |
| G_ψ (64 → 128 → 2 seats × 49 × 2) | 33,604 |
| w₀, s₀, r_z, r_ω, b_r | 194 |
| **EU5's own** | **≈ 0.109 M** |
| Π, VIB, D_θ, B(τ) (the host's, as in EQ6 §11.1) | ≈ 0.70 M |
| **Total learned** | **≈ 0.81 M** (weak: ≈ 0.83 M) |

**State per stream:** Z ∈ ℝ^{16×64} and ℓ ∈ ℝ^16, so **1,040 fp32 numbers (4.2 KB)**, carried across chunks and gaps, reset only at a life's birth. No ring, no FIFO, no buffer.

**Inputs and outputs:** both people's frames per 100-ms window (after the one offline input stage with V2.pk-d; through R under `strong`), validity, K4 masks, the keep multiplicity, Δt and the schedule bits; outputs (μ, σ²) per target person and horizon, and the mixture components as aux.

**Cost per frame, live, B = 1:** E 25 k; GRU 16 × 37 k ≈ 0.60 M; s_φ 0.20 M; G_ψ 16 × 34 k ≈ 0.54 M; the weight update and a resample (every 5 frames) < 1 k; **the read: D_θ on 16 particles, 16–32 M** at the horizons a consumer asks for. **Total ≈ 17–34 M multiply-adds**, above v10's 1.9–19 M range. That is still under 0.4 GMAC/s at 10 Hz, far inside the Mac's budget (`slot.conform.cost` decides). Live, only the horizons a consumer reads are decoded.

**Training memory** (B = 64, L = 600; from shapes, not measured; `mem.reserved` decides): the cloud over a chunk 64 × 600 × 16 × 65 × 4 B ≈ 0.16 GB, GRU activations ≈ 1 GB with checkpoints every 50 frames. **The decoder runs after the scan**, on stored z, in particle micro-batches of 4 with a **two-pass exact mixture gradient**: pass 1, no gradient, computes each component's log-likelihood [B, L, H, N] and the responsibilities; pass 2 back-propagates each micro-batch with its responsibilities as weights (the gradient of a log-sum-exp is the responsibility-weighted gradient of the components). Peak is about four single decodes, **≈ 9–14 GiB allocated: ≥ 8 GiB headroom** on the 24-GB card with a display. Named condition: `ps.decode_microbatch = 4` (engineering, chosen by timing in phase 0a, never by loss).

---

## 4. Training data and objective

### 4.1 Data
- The Seamless Interaction **train** split: both people's 65 cleaned features and validity per 100-ms window (training/data/README.md and loader.py, for shapes only; no data opened), **after the one offline input stage** (V1, V2.pk-d, Q′) and, under `strong`, the fp32 readings cache through R.
- Lives chained by the host's iterator. Gaps follow the **synthetic gap law (labelled: "shape in Δt set by construction; only the carry is scored")**, run by the reference absence-row sub-step on the frame after the gap.
- Chunks L = 600 at B = 64; the state detached between chunks with `carry`; selection on `eval_disjoint` dev; tests on `eval_disjoint` test and `v3_split` test. Each seat is "her" in turn. **Label:** on Seamless her frames are a recorded person's.

### 4.2 Objective
**L = L_pred + λ_mix·L_mix + λ_G·L_G + β_VIB·L_VIB.**
- **L_pred** (the host's): the masked Gaussian NLL of both people's features at the host's horizons, on the moment-matched read (3). Kept so that every family is compared on one footing.
- **L_mix** (`score`): the **joint mixture NLL** of both people's observed features at the same horizons, −log Σ_n e^{ℓⁿ_t} Π_{r,f} 𝒩(y^r_{t+τ,f}; μ^{r,n}_{t,f}(τ), σ^{2 r,n}_{t,f}(τ)), masked per coordinate (masked coordinates drop out of the product). This is the proper scoring rule for the carried distribution: it pays for shape and for cross-person dependence, which L_pred cannot see.
- **L_G** (`score`): the one-step predictive NLL of both seats' frames as her body reads them, −Σ_t log Σ_n e^{ℓⁿ_{t−1}} 𝒩(x_t; G_ψ(zⁿ_{t−1})) (untempered, masked by k). **Proposition (FIVO cell).** At the exact cell (β_r = d_r, i.e. untempered; ω ≡ 1; c = ∞) and any α ∈ (0, 1], lines (1)–(2) are a fully adapted SMC for the learned model p(z₀) Π_t p(x_t | z_{t−1}) p(z_t | z_{t−1}, x_t), with p(x_t | z_{t−1}) = 𝒩(x_t; G_ψ(z_{t−1})) and p(z_t | z_{t−1}, x_t) given by line (2). Then Π_t Σ_n w^n_{t−1} p(x_t | zⁿ_{t−1}) is an unbiased estimate of p(x_{1:T}), and L_G is the negative filtering variational objective (Maddison et al. 2017; Le et al. 2018; Naesseth et al. 2018). *Why:* the weight is the predictive likelihood and the move is the model's own conditional transition, so there is no proposal ratio; soft resampling with the w/q correction is a valid resampling scheme (unbiased in the unnormalised weights; my private check is not evidence). Off the exact cell the weights are tempered and L_G is a fitted score, not a bound (label).
- **L_VIB:** the host's bottleneck term, per particle.
- λ_mix, λ_G ∈ {0.3, 1, 3} are set by the gate rule (engineering). **λ_mix = 0 is a Rule-A cell** judged on held-out L_pred, so the mixture score cannot select itself.

**What learns from what.** E_φ, GRU_φ, s_φ, G_ψ, b_r, r_ω, r_z, w₀, s₀, Π, VIB and D_θ learn. R never learns. The ancestor draw carries no gradient (§4.3). c, α, k_r, N and the decode micro-batch are engineering.

### 4.3 The resampling gradient (what is and is not differentiated)
- **Weights:** the loss reaches ℓ_t through (3) and through L_G; ℓ reaches G_ψ, β, r_ω and the particles' past through λ. On resampling frames the soft correction λ^A − log(α e^{λ^A} + (1 − α)/N) is differentiable in λ whenever α < 1, so the gradient of a resampled weight is not zero (Karkus et al. 2018; Ma et al. 2020).
- **Particles:** z depends on ε by reparameterisation, so the loss reaches GRU_φ, s_φ and E_φ through every later frame of the chunk, through the gathers.
- **Dropped:** the score-function term of the ancestor draw, ∂ log Cat(A)/∂θ. The main gradient is therefore **biased** (label), as in FIVO, which also drops the resampling terms (Maddison et al. 2017, from memory of their §4), and in the PF-RNN.
- **Reported arms (never chosen by the operator; Rule A on held-out L_pred):** `ps.resample = ot`, entropy-regularised optimal-transport resampling (Corenflos et al. 2021), with the Sinkhorn normalisation at 10 fixed log-domain iterations as a stated primitive (Cuturi 2013, from memory). It is deterministic and differentiable in the particles, at a bias set by the regularisation. *Count ruling owed:* if CCEU1 rules the fixed-iteration Sinkhorn a sub-equation, the arm is +1 line and becomes a printed comparison only. `ps.resample = sg`: the stop-gradient estimator of Ścibior and Wood (2021), which leaves the forward pass unchanged. I confirmed its title and arXiv number (2106.10314) by search and have not read its text, so its properties are claimed only as the title states.

---

## 5. Implementable directly

### 5.1 Forward pass (`Family.step` on v10.5; 28 lines from `def` to `return`, both included)

```python
def ps_step(inp, sch, st, W, cfg):                          # B streams, N particles, d = 64
    Z, l = st.Z, st.l                                        # [B, N, d] fp32, [B, N] normalised log-weights
    x, k = inp.x, inp.valid * inp.k4_write                   # [B, 2, d_x] both seats (via R under strong); [B, 2, d_r]
    e = W.E(x.flatten(1))                                    # [B, 128], once per frame, shared by all particles
    mg, lvg = W.G(Z)                                         # [B, N, 2, d_r]: one-step forecast of both readings from z_{t-1}
    ll = (k[:, None] * gauss_logpdf(readings(x)[:, None], mg, lvg)).sum(-1)   # [B, N, 2]
    lg = torch.logsumexp(l + ll.sum(-1), 1)                  # [B]: L_G's term (untempered), aux only
    u = inp.keep_n[:, None] * (W.beta * ll).sum(-1)          # [B, N]: tempered evidence x keep multiplicity
    om = torch.exp(-inp.dt * F.softplus(W.r_om))             # [B, 1]: weights fade toward uniform on the clock
    lam = log_softmax(om * l + (u - u.mean(1, keepdim=True)).clamp(-W.c, W.c), 1)   # line (1), lambda_t
    if sch.resample:                                         # host bit rho_t: every k_r frames, never gap or pad
        q = W.alpha * lam.exp() + (1 - W.alpha) / W.N        # [B, N] soft law
        A = hard.categorical(q, inp.key_u, site='ps.anc')    # [B, N] inverse CDF on keyed uniforms
        l = log_softmax(lam.gather(1, A) - torch.log(q.gather(1, A)), 1)   # correction w/q, line (1)
        Zp = Z.gather(1, A[..., None].expand_as(Z))           # [B, N, d] ancestors
    else:
        l, Zp = lam, Z
    w0 = W.w0 if cfg.pull_on else torch.zeros_like(W.w0)     # [d] population point, the same for every slot
    ga = torch.exp(-inp.dt[..., None] * F.softplus(W.r_z).clamp_min(cfg.r_min))   # [B, 1, d]; floor clamps the rate
    zf, ef = Zp.flatten(0, 1), e.repeat_interleave(W.N, 0)   # [B*N, d], [B*N, 128]
    g = W.gru(ef, zf).view_as(Zp)                            # learned proposal, [B, N, d]
    s = W.s(torch.cat([zf, ef], -1)).view_as(Zp)             # log-variance of the move
    if inp.gap and cfg.absence_flow == 'only_fades':         # absence row: OU toward the population cloud
        g, s = Zp, W.s0 + torch.log1p(-ga ** 2)
    Z = w0 + ga * (g - w0) + torch.exp(.5 * s) * inp.eps     # line (2); eps [B, N, d] keyed N(0, I)
    mu, var, comp = W.read_mixture(Z, l, sch.horizons)       # line (3): host's D(VIB(Pi[z^n; 1_r])) on [B*N] rows
    aux = dict(comp=comp, lg=lg, ess=1 / l.exp().pow(2).sum(1), mu01_her=mu.her_at(0.1), rd=inp.rd)
    return StepOut(None, mu, var, aux), st.replace(Z=Z, l=l)  # cd_her = None: acts refused
```

On pad frames the harness skips the step (the identity, U-5). Under "moves" the absence row runs the step as written with k = 0, Δt = κ_u(Δ) and `sch.resample = 0`.

### 5.2 Training
- **Batching:** B = 64 streams × N = 16 particles (1,024 particle rows per GRU launch), chunks of 600 frames, the state carried and detached, reset only at a life's birth.
- **Loss:** §4.2. The decoder and L_mix run after the scan in particle micro-batches with the two-pass exact mixture gradient (§3); L_G and the weights run inside the scan.
- **Initialisation:** W_z and the GRU at defaults; s₀ = s_φ bias = log 0.1² (a cloud of spread 0.1, kept apart at birth by keyed draws); b_r with softplus = 1 (each frame moves log-weights by O(1) nats); r_ω and r_z at a 60-s time constant. These are pre-registered, never chosen by loss.
- **Optimiser:** the host's AdamW with `GroupSpec`: E, GRU, s, G at the base rate; w₀, s₀, b_r, r at 0.1×; gradient clip 1.0.
- **Alive bars (gate, pre-registered; failing one prints, and the run continues):** the median ESS/N over dev frames lies in [0.1, 0.9] (neither collapsed nor flat); the cloud's mean pairwise distance is above 10⁻² of ‖w₀‖ + 1 after warm-up; the weights move (median KL(λ_t ‖ uniform) > 0.01 nats); `ps.anc` flips (the resampling is exercised).
- **Curriculum:** single interactions for the first 15 %, as EQ6.

### 5.3 Baselines and decisive comparisons (written before any run; all at equal state, 1,040 numbers, through `sets.equal_state`)
- **C1, mean only:** N = 1 with d = 1,039 (one stochastic GRU state of equal numel). It tests whether a population beats one large state.
- **C2, mean and variance (the decisive one):** moment-collapse, §2.
- **C3, the Kalman fast weights:** v10's Setting C sized to 1,040 state numbers.
- **C4, EQ6 at equal state** (borrowed where EQ6 is in the set, resized otherwise).
- **C5, ensemble:** β ≡ 0 (the population without evidence).
- **Arms (Rule A on held-out L_pred, reported, never pooled):** `ps.resample ∈ {soft, ot, sg}`; α = 1; ρ ≡ 0 (SIS); the exact FIVO cell; λ_mix = 0.
- **Requires cells (`requires_cells`):** C1 and C2 are booked beside EU5 in any set that holds it; a result without them is not reported.

---

## 6. Price per card (arithmetic, not measured; κ̂ from phase 0a replaces every home figure)

### 6.1 Per-run footing
I scale from EQ6's full run (3.36 data-centre GPU-h; launch share 0.6, bf16 MLPs 0.3, fp32 decode 0.1):
- **launch-bound loop ×1.2 → 0.72.** The per-frame kernels (E, GRU, s, G, log-densities, log-softmax) match EQ6's in number. Resampling is launch-bound: about 8 kernels (law, inverse CDF, two gathers, corrections) every 5 frames.
- **bf16 MLPs ×3 → 0.90**: the GRU, s and G on 1,024 particle rows, against EQ6's MLP_c on 64.
- **fp32 decode ×16 → 1.60**: the host's decoder once per particle.
- **Factor 3.22: one full run ≈ 10.8 (7.6–15.5).** The range is ×0.7–1.45 for the decode share and launch timing. At N = 8 the factor is 1.97 (≈ 6.6 per run).

### 6.2 Blocks (data-centre GPU-h, central (low–high))

| Block | N = 16 (main, pre-registered) | N = 8 (priced only) |
|---|---|---|
| phase 0b `ps` group (U-tests) | 0.40 | 0.40 |
| gate: main | 2.16 | 1.32 |
| gate: C1 mean only at equal state | 1.75 | 1.75 |
| gate: C2 moment-collapse | 2.16 | 1.32 |
| gate: C5 ensemble | 2.16 | 1.32 |
| gate: SIS (ρ ≡ 0) | 2.00 | 1.25 |
| gate: `ps.resample = ot` (Sinkhorn launches ≈ ×1.5 on the loop) | 2.40 | 1.50 |
| gate: `ps.resample = sg` | 2.16 | 1.32 |
| gate: the exact FIVO cell | 2.16 | 1.32 |
| gate: λ_mix = 0 (Rule A) | 2.16 | 1.32 |
| C3 Kalman fast weights at equal state | 1.00 | 1.00 |
| C4 EQ6 resized (0 if borrowed) | 0.67 | 0.67 |
| main, 1 seed | 10.80 | 6.60 |
| **lean, incl. phase 0b** | **31.98 (≈ 22.4–46.4)** | **21.09** |
| **lean net of phase 0b** | **31.58** | **20.69** |

N is engineering, pre-registered at 16 and never chosen by loss. N = 8 is printed as the cheaper footing an operator may take on price alone.

### 6.3 κ̂ per card (planning type priors as EQ6 §11.3 quotes them: launch 1.1 / 1.2, bf16 1.6 / 2.5, fp32 decode 1.0 / 1.3 on 4090 / 3090)
- Shares at N = 16: launch 0.22, bf16 0.28, fp32 decode 0.50, so **κ̂ ≈ 1.19 on a 4090 and ≈ 1.61 on a 3090.** EU1 / CCEU2 put these on CCEQ2's one footing.
- **Lean net (31.58):** 4090 ≈ 37.6 h (1.57 days); 3090 ≈ 50.8 h (2.12 days); at the record's κ 1.3 / 1.6 / 2.0: 41.1 / 50.5 / 63.2 h = 1.71 / 2.11 / 2.63 days.
- **For scale only (no set proposed):** base 184.10 + EU5 lean net 31.58 = 215.68 data-centre GPU-h, 11.68 / 14.38 / 17.97 home days at κ 1.3 / 1.6 / 2.0. At N = 8: 204.79, 11.09 / 13.65 / 17.07.
- **Launch-boundness:** the resampling and the per-frame scan dominate wall time at small B·N. Chunk-batched forms are not available, because the ancestor draw makes the scan non-associative. CUDA graphs over a 5-frame block (one resampling period) are the stated engineering lever, timed in phase 0a (`perf.block_profile`), never assumed in these figures.

---

## 7. Comparison with existing operations

| Operation | What EU5 can represent or learn that it cannot | What it can that EU5 cannot (or what EU5 reduces to) |
|---|---|---|
| **Softmax attention** | Attention's weights are recomputed from scratch each query; EU5's read is attention over N hypotheses whose logits are **accumulated, faded evidence of each hypothesis's own past forecasts** (a carried, history-dependent score), and whose values are moved and copied by evidence. | Attention addresses an unbounded past by content; EU5 holds N = 16 items and no episodic past. |
| **SSMs (S4, Mamba)** | One deterministic trajectory per stream, so a belief over branches must be coded inside one vector, and the read is a function of that vector. EU5 carries the belief as a population, reads a mixture, and resolves branches by reweighting. | Parallel scans (EU5's ancestor draw is not associative); long linear memory at low cost; exact Δt discretisation for linear parts (EU5 uses B7's clocked decay only for its relaxation). |
| **Linear attention and fast weights (DeltaNet, GDN, TTT, Titans)** | They write by outer products or gradient steps into one matrix: a point estimate of a map. EU5 writes nothing by outer product; it selects and copies whole hypotheses (a population under selection, with mutation by learned noise). | An associative memory of many key–value pairs; EU5 holds no keys. |
| **Kalman fast weights (v10 Setting C; X1 U10)** | C carries a **Gaussian belief over linear map weights**, updated in closed form; its certainty is diagonal and its read is unimodal per query. EU5 carries a **non-Gaussian, multimodal, correlated belief over a nonlinear latent state**, updated by a learned proposal. At the linear-Gaussian exact cell and N → ∞ it converges to a Kalman filter over a state (not over map weights). | Exact conjugate updates at any precision; a content-addressed map over many keys; certainty without sampling noise. |
| **Gated cells (LSTM, GRU)** | EU5 at N = 1 is a stochastic GRU (C1). What N > 1 adds is the weights, the resampling and the mixture read: a GRU cannot hold two incompatible next-states at once or put probability mass on each. | Cheaper by N×; no sampling variance in the gradient. |
| **Memory networks (NTM, DNC)** | Slots addressed by content and written by learned heads; EU5's slots are addressed by **evidence** (each slot's forecast fit) and rewritten by **copying the fittest** (resampling), a selection rule no NTM write has. | Long-term addressable storage; variable allocation; EU5 forgets everything but its N hypotheses. |
| **EQ6 (timed contingency)** | EQ6 holds a decayed count table of what of his follows what of hers, with explicit waiting-time laws: deterministic counts, uncertainty only in the timing law. EU5 holds hypotheses about the joint near future; timing is implicit in the GRU and decoder; a multimodal belief about **which** change comes next is carried and resolved. | Explicit, interpretable lags and hazards; exact event timing; non-arrival as an explicit mark; a likelihood of change times. EU5 has no event alphabet. A tuple of the two would be four state rules and is not proposed. |
| **The latent-cause lines (EF4, EG2, EH2, EH3)** | These file each moment by its own posterior over K causes and keep **one** shared table of cause statistics (assumed-density filtering: a mean-field belief over assignments, point beliefs over parameters). EU5 carries **joint** hypotheses: each particle is a whole state with its own history, so it can represent "this whole stretch went one way, or the other", which a factorised per-moment posterior cannot. | A growing number of causes with a birth term (`cause_birth`); conjugate, exact statistics per cause; an episodic filing of moments. EU5 has no birth, no filing and a fixed N. The particle filter for mixture models (Fearnhead 2004, from memory) is the bridge: SMC over the cause-assignment history. |
| **X1 S6 (replicas weighted by fit)** | S6 is EU5 at ω ≡ 0, ρ ≡ 0, s_φ → −∞ (no accumulated evidence, no copying, no noise). EU5 adds accumulation, the soft copy and learned spread, which make the replicas a filter rather than a vote. | — |
| **X2 I6 (sticky mixture filter over K versions of him)** | I6 is an HMM forward filter over K fixed predictors of him; EU5 is its continuous-state, sampled counterpart over both people, with learned moves. | Exact filtering over its K versions; no sampling variance. |

**Not just one of them:** EU5 is the only operation in the record whose state is a population of whole hypotheses under selection by their own forecasts. Its read is a mixture, not a function of a mean. Its learning signal reaches the selection rule through the soft resampling correction.

---

## 8. Ingredients, and what was left out

**Ingredients, each cited to the X-files and through them to its report:**
- **Replicas weighted by fit, never averaged:** X1 S6 (op-round-EA/X1, from In2, Report 32), with CI2's repair (start replicas apart) kept as the keyed birth spread s₀.
- **A mixture read over branches, not the mean:** X3 A9 (R103 DA5, R117 DO3, R118 DP1).
- **A filter over versions:** X2 I6 (Reports 38, 41), as the discrete ancestor.
- **Memory that carries its own uncertainty:** X1 U10 (Reports 23–30), as the comparison and the N → ∞ limit.
- **Elapsed-time step and clocked decay:** X3 B7 (R79, R80, R122–R125), for ω_t and γ_t; **forgetting in the variance only:** X3 B6 (R86, R87) inspires the "only fades" OU form: the law relaxes, and no evidence is invented.
- **From the field (primary sources, §References):** the bootstrap filter (Gordon et al. 1993); learned proposals (Gu et al. 2015); filtering objectives (Maddison et al. 2017; Le et al. 2018; Naesseth et al. 2018); differentiable filters with soft resampling (Karkus et al. 2018; Jonschkowski et al. 2018; Ma et al. 2020); learned and OT resampling (Zhu et al. 2020; Corenflos et al. 2021); the stop-gradient estimator (Ścibior and Wood 2021); fully adapted auxiliary filtering (Pitt and Shephard 1999, from memory).
- **The host's:** R (v9's body map), the read D_θ(VIB(Π[·])), κ_t, φ(τ), the keep multiplicity, the absence-row sub-step, the input stage.

**Left out, deliberately:**
- the X3 "dropped" list's "tempered particle samplers inside each tick": EU5 runs **one** move and one weighting per frame, never an inner sampler;
- learned resamplers (Zhu et al. 2020), which their own successors found unstable to back-propagate (Corenflos et al. 2021, as quoted in search results);
- a cause-birth term or a growing N (EU6's field; it would decide nothing here and would need a fourth line);
- any act head, any body variable, any need;
- ESS-triggered resampling (a hard op on state; the fixed schedule is cheaper to certify);
- a proposal-ratio term (unnecessary in the fully adapted order);
- every named situation, behaviour and emotion category.

---

## 9. The standing checklist and the settings rows (no switch decided; no default labelled chosen)

### 9.1 G1–G5, H1–H3
- **G1 at "off":** ω, γ, β, α and the clip are fixed before the frame is seen. The frame enters only as evidence (line (1)) and as the GRU's input (line (2)). **Stated exception:** a hypothesis's weight change *is* its fit to the present frame. That is what a filter is, and it is not a learned weight reading the moment's size.
- **G2–G4:** the keep criterion per `p3_form`, never pooled; one keep code, through n_t.
- **G5 line:** "a frame moves each hypothesis's log-weight by its tempered, centred fit times n, clipped at ±c, so one frame shifts any two hypotheses' log-odds by at most 2c at 'off'; it moves each hypothesis by one learned step. Persistence follows only from which hypotheses are copied at the next resampling and from the clocked fades, which are the same for every moment. The clip is a bound at 'off', registered in `sing.bounds`, its bite printed under the Wilson rule."
- **H1:** the GRU's gates and s_φ see the present frame (rate-like heads see the present; stated, logged per level).
- **H2:** the floor's levels span the gap law.
- **H3:** the hold of individual moments is not representable.

### 9.2 Settings rows (placement facts only; every level open)

| Switch or row | Place in EU5 | Levels (none chosen, none default) |
|---|---|---|
| **Principle 3** | `strong` live with D19 in EN2's form (the host's keep statistic); his frames reach the state only through R, in the weights (via G_ψ's readings) and in the move; his targets from full features in L_pred and L_mix. **`complete` = `strong` for the state** (nothing of him is stored raw: Z and ℓ are latent); it still changes his target space, printed as such, never as zero. `complete` booked, labelled broader, unranked | the record's |
| **D171** | nothing bounds mirroring; the clip bounds evidence per frame, never any output | — |
| **K4, readings, shares** | evidence masks k from `k4_write` (his at the whole-seat share); targets from full features; shares (0.4, 0.2, 0.4), word clause at factor 1, (iii)'s two labelled forms, as the host serves them | the record's |
| K4b, K9/Q36, `send_snippets`, habit exponents | no place | — |
| **The singular evening, `keep_singular`, keep criterion** | n_t multiplies the evidence; `off` and `learned` representable; dilute levels separable only where the clip does not bind (logged per level); `keep_singular` n.r. (no moment is stored); `keep.decay` and `keep_vs_floor` n.r. | the record's levels |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | **n.s., not drawn.** The cloud can keep a minority of hypotheses that no longer fit the present beside those that do; whether it does is learned by the weights and the moves. Neither erase nor overlay is a setting of this slot, and nothing here leans toward either. `cause_birth`, `write_depth`: no place | — |
| **`omission.stings`** | a hypothesis that forecast a change of his that did not come loses weight by construction: **written by construction (n.s.)**, his and hers alike; his part alone not separable; never pooled with EQ6's drawn row | — |
| **`own.time`: absence clock** | κ_u(Δ) reaches ω and γ on the absence row; stopped ⇒ no gap step ⇒ everything held | {raw; warped; stopped} |
| **`own.time`: absence flow** | **both representable**: "moves" (the learned move on the absence row; spread can grow with Δ) and "only fades" (OU toward the population cloud); weights only fade in both. Stance column: both. "What an absence does is learned on synthetic gaps only" (label) | {moves; only fades}, settable live, no default |
| `gap_replay`, `gap_grad` | no place | — |
| **`ache.ages`** | no place (no deficit; no age is stored) | — |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | a drain sets Z to keyed draws from the population cloud and ℓ to uniform, **whatever the pull**; `drain_scope` his part: **n.r.** (each hypothesis is joint over both people; not drawn); `partner_maps` drawn only if `iter.partner_changes` > 0 | the record's rows |
| **The permanence floor** | r_min clamps softplus(r_z) and softplus(r_ω): the floor sets a rate | {none; 1/week; 1/day; 1/hour} |
| **The prior pull on means** | W̄₀ ∈ {w₀; 0} as the relaxation target of the cloud; **birth at the population cloud at either pull**. "Pull off" is not "no prior". (pull off, floor > 0) relaxes the cloud toward 0, "toward holding nothing". **On the weights, pull on and off coincide:** both fade toward uniform (label). Every cell definable | the joint row's cells |
| **ϑ_N** | no site (no acts, no body variables) | — |
| **`seek.forecast`, L27** | no act path (`acts_forms = ∅`, `cd_her = None`); routes PS1–PS5 below, each guarded; the direct effect not computed | — |
| `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, `protest.valued`, `disclose.valued`, `attn.feeds`, guests' templates | no place (none mapped onto a setting here); `detach`: nothing releases | — |

**Not switches** (labelled so): N, d, α, k_r, c, the decode micro-batch, the initialisations and the alive bars are engineering; `ps.resample` and the exact cell are reported arms; λ_mix = 0 is a Rule-A cell.

### 9.3 `seek.forecast`: routes named, none wired
Guards: `guard.ps_no_act` (no act generated, scored or chosen; `cd_her = None`); `guard.act_reader_formed_with` with checkpoint lineage: **no act head is trained or run on any ps checkpoint**; `guard.eval_unread`. Every route carries "encodes no act path; broader than `seek.forecast = off`; not the record's direct-effect form; a guard, not a decision".

| Route | What it is |
|---|---|
| PS1 | the read after a substituted frame of hers injected into lines (1)–(2) (her forecast of him at a counterfactual frame of hers) |
| PS2 | **the mixture's conditional forecast of his features given her realised features** (reweighting components by her part): evaluation only, read by nothing |
| PS3 | the weights λ after a substituted frame of hers (which hypotheses would gain) |
| PS4 | G_ψ's his-seat components (one-step forecasts of his readings per hypothesis) |
| PS5 | the moment-collapse contrast C2 on his targets (evaluation only) |

### 9.4 Labels (context only)
- "A hypothesis is a learned vector; no hypothesis, weight, ESS or bimodality index is a named state, and none is reported as any emotion or situation."
- "The weights are tempered; the weighted cloud is the posterior of the learned model only at the exact cell."
- "The main gradient drops the ancestor draw's score term (biased); `sg` is the stop-gradient arm."
- "Gaps are synthetic: shape in Δt set by construction; only the carry is scored."
- "PS2 is the engine's own estimate of how his future co-varies with hers. It is not what S5 measures and never its judge."

---

## 10. Principles, briefly
- **1:** continuous features in; no label anywhere. **2:** no emotion variable; the hypotheses are unnamed, and valence or arousal, if ever read, would be read out of the cloud, never set. **3:** §9.2. **4:** nothing reaches Claude: no hypothesis, weight, ESS, mixture or route enters a prompt (`guard.no_prompt`); **no fixed text for Claude is proposed.** **5:** each part has an ablation prediction written before any run (§2, §5.3: C1, C2, C5, SIS, α = 1, the exact cell). **6:** no term rewards, scores or selects his expressions: L_pred, L_mix and L_G are likelihoods of both people's records, minimised by calibration, never by more or fewer expressions of his. **10:** one stated recursion (approximate Bayesian filtering by SMC on a learned generative model) from which the weighting, the copying, the moves and the forecast all follow.
- **Learned, not derived:** the moves, their spread, the evidence model, the tempering, both clocks, the population cloud and the read are fitted to the objective. The forms (log-softmax weights, a soft categorical copy, a GRU proposal with Gaussian noise, a mixture read) are stated primitives with no behavioural content.

---

## 11. What EU5 needs from v10.6 (the [P-EU5] interface; no display change)

| # | Item | What EU5 gives / asks | Test |
|---|---|---|---|
| U-1 | **`hard.categorical`** in `num.hard` (site `ps.anc`): an inverse-CDF draw on keyed uniforms; the dispatch scan registers `cumsum`/`searchsorted` there | a deterministic ancestor draw | `num.hard_registered`; `ps.anc_replay_exact` |
| U-2 | **keyed particle noise and uniforms**: ε [B, L, N, d] and u [B, L/k_r, N] from the iterator's counter-based generator (stream ids `ps.eps`, `ps.u`), one law in both regimes | reproducible draws; never rendered | `ps.noise_replay_exact` |
| U-3 | **the per-particle read**: the host's read on [B·N] rows with the mixture reduction (3); (μ, σ²) to L_pred, components to `score`; `slot.conform.read` extended to a mixture export | `read_mixture` | `slot.conform.read`, `dec.her_targets_equal` per component |
| U-4 | **`score` reads the host's horizon draws** (`aux.horizons`), so L_mix uses the τ of L_pred; the two-pass exact mixture gradient with `ps.decode_microbatch` | L_mix, L_G chunk-local | `score_chunk_local`; `ps.mix_two_pass_equal` (10⁻⁶) |
| U-5 | **`inp.pad` identity and the resampling schedule bit** ρ_t (every k_r frames, never on gap or pad frames) | the identity on pads | `iter.pad_identity`; `ps.no_resample_on_gap` |
| U-6 | **the absence row with log(1 + Δ)**; the stance hook for "only fades" (GRU → identity, s → s₀ + log(1 − γ²)) | `gap_substep` = the reference step | `slot.conform.gap_fold`; `ps.fades_law` (the OU law's stationary moments) |
| U-7 | **acts refused**: `acts_forms = ∅`, `cd_her = None`, `max_delay = 1`, lineage "no act head on ps checkpoints" | — | `guard.ps_no_act`; lineage |
| U-8 | **`sets.equal_state`** (traced numel) and **`requires_cells`** = {C1, C2} | 1,040 per stream | `sets.equal_state`, `sets.requires_cells` |
| U-9 | **routes PS1–PS5** in B.7 with their label; **B.10's [P-EU5] column** from §9.2; **B.5 stance** "both"; `sing.bounds` entry for c | — | `slot.conform.routes`, `rows.no_place`, `rows.drain_target_pull_free`, `bite.wilson` |
| U-10 | **κ types** (launch loop, bf16 MLPs, fp32 decode ×N) and the memory row with the decode micro-batch | §3, §6 | `kappa_shares`, `mem.reserved` |
| U-11 | **logs** (read by nothing): ESS/N per frame, the cloud's spread, the bimodality index of components on the voice-activity columns, the clip's bite per level, the flip share of `ps.anc` | — | `guard.eval_unread` |

**The slot contract, item by item:** 1 Lines (§Count, three footings); 2 Protocol `family`; 3 Read (U-3); 4 Time (reference absence step, U-6); 5 Validity and R (after V2.pk-d; R(f, v · k4mask)); 6 Keep (n_t through `keep_flag` only), 6′ `buffer`; 7 "Off" (the clip in `sing.bounds`); 8 Rows (§9.2); 9 Routes (PS1–PS5; acts refused); 10 Memory (§3); 11 Price (§6); 12 Objective (§4.2; no term rewards his expressions; chunk-local); 13 Births and drains (population cloud, pull-free); 14 Comparison (§5.3); 15 Claude (nothing); 16 Negatives (none declared); 17 Aux (`mu01_her`, `rd`, components, `lg`, ess); 18 shared phase-0 constants (none read); 19–21 Acts and draws (refused; no n.r. cells drawn); 22 Evaluations (U-11, PS2, PS5); 23 Required cells (U-8); 24 Host certificate (not applicable).

---

## 12. Left open (recorded; nothing settled here)
- **Weight collapse** at 10 Hz in 98 reading dimensions is the main training risk. β, centring and the clip address it, and the alive bars detect it. Whether the learned β ends near the exact cell or far from it is a gate measurement.
- **Gradient variance** through 600 frames of copying is unmeasured; the `sg` and `ot` arms are its controls.
- **The decode cost ×N** dominates the price; whether a shared decoder trunk with per-particle heads (a cheaper read, not filed) would keep P1's gap is open.
- **The count of the OT arm** (Sinkhorn as a primitive or a sub-equation) is CCEU1's ruling.
- **A join with EQ6** (EQ6's table read by the proposal) would be four state rules; not proposed.
- **Ścibior and Wood's estimator** is cited by title only; its properties are to be checked in the original when coded.

---

## References (primary sources checked by web search on 2026-12-22)

- N. J. Gordon, D. J. Salmond, A. F. M. Smith, "Novel approach to nonlinear/non-Gaussian Bayesian state estimation," IEE Proceedings F 140(2):107–113, 1993. https://scilit.com/publications/53f99e00002ca8c0adc1ca222c0b2300
- S. Gu, Z. Ghahramani, R. E. Turner, "Neural Adaptive Sequential Monte Carlo," NeurIPS 2015, pp. 2629–2637. https://arxiv.org/abs/1506.03338
- C. J. Maddison, D. Lawson, G. Tucker, N. Heess, M. Norouzi, A. Mnih, A. Doucet, Y. W. Teh, "Filtering Variational Objectives," NeurIPS 2017. https://papers.nips.cc/paper/7235-filtering-variational-objectives
- T. A. Le, M. Igl, T. Rainforth, T. Jin, F. Wood, "Auto-Encoding Sequential Monte Carlo," ICLR 2018. https://arxiv.org/abs/1705.10306
- C. A. Naesseth, S. W. Linderman, R. Ranganath, D. M. Blei, "Variational Sequential Monte Carlo," AISTATS 2018, PMLR 84:968–977. https://proceedings.mlr.press/v84/naesseth18a.html
- P. Karkus, D. Hsu, W. S. Lee, "Particle Filter Networks with Application to Visual Localization," CoRL 2018, PMLR 87:169–178. https://proceedings.mlr.press/v87/karkus18a.html
- R. Jonschkowski, D. Rastogi, O. Brock, "Differentiable Particle Filters: End-to-End Learning with Algorithmic Priors," RSS XIV, 2018. https://arxiv.org/abs/1805.11122
- X. Ma, P. Karkus, D. Hsu, W. S. Lee, "Particle Filter Recurrent Neural Networks," AAAI 2020, 34(04):5101–5108. https://arxiv.org/abs/1905.12885
- M. Zhu, K. Murphy, R. Jonschkowski, "Towards Differentiable Resampling," arXiv:2004.11938, 2020. https://arxiv.org/abs/2004.11938
- A. Corenflos, J. Thornton, G. Deligiannidis, A. Doucet, "Differentiable Particle Filtering via Entropy-Regularized Optimal Transport," ICML 2021, PMLR 139:2100–2111. https://proceedings.mlr.press/v139/corenflos21a.html
- A. Ścibior, F. Wood, "Differentiable Particle Filtering without Modifying the Forward Pass," arXiv:2106.10314, 2021 (title and number only). https://arxiv.org/abs/2106.10314
- From memory, not checked: Pitt and Shephard 1999 (auxiliary particle filters, JASA); Kotecha and Djurić 2003 (Gaussian particle filtering, IEEE TSP); Fearnhead 2004 (particle filters for mixture models with an unknown number of components, Statistics and Computing); Cuturi 2013 (Sinkhorn distances, NeurIPS).

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
