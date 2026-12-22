# EV3: the particle state, final (differentiable sequential Monte Carlo, with J-ps·sm)

Designer EV3, round EV, 2026-12-22. Slot: the EV3 row of op-round-EV/00-brief.md. Deepens **EU5** (op-round-EU/EU5-particle-state.md). Her state is a small weighted set of whole hypotheses about both people's next seconds. A learned proposal moves the hypotheses, soft resampling copies them, the read is their mixture, and the objective is forecasting. This round carries the dropped mass, bounds the cloud, makes the gap and resampling conditions per stream, displays the Sinkhorn arm, removes the two what-if routes, and writes **J-ps·sm** (the particles moving by the slow manifold's step) as a counted setting.

**Read for this file:** op-round-EV/00-brief.md (its Rules for a design, followed as written); problem-core-operation.md (both decisions, the last section in full); brief.md at the repository root (there is no research/mechanism/brief.md); report.md's summary, the open list with the round-EU context notes, and Report 146; critic-CCEU1.md, critic-CCEU2.md and critic-CCEU3.md in full where they touch EU5, J-ps·sm, the slot contract, table J, prices and slots; EU5 in full; EU4 (displays, where-list, P1–P6, §3) for J-ps·sm; EU1 (v10.6 + harness v20) in its displays, v10.6-8, A.10, A.11 (N1–N18), B.5, B.7 and B.10. training/data was not opened; shapes are EU5's, which took them from training/data/README.md.

**Private files** in /tmp/claude-0/EV3/ (none of this is evidence): len.py (CCEH1's script, copied unchanged from EU5's copy; it reproduces EU5's 175 / 94 / 123 and EU4's 52 / 100 / 57 on the filed files); disp.md (this file's display blocks, counted by it).

**Web (primary sources, checked by search for this file, §9):** every citation EU5 gave from memory: Pitt and Shephard 1999; Kotecha and Djurić 2003; Fearnhead 2004; Cuturi 2013. Also Ścibior and Wood 2021 (EU5 had title and number only; the condition for unbiasedness is now checked) and Bishop 1994 (CCEU1's MDN comparator, which becomes cell C6). The sources EU5 already verified (Gordon et al. 1993; Gu et al. 2015; Maddison et al. 2017; Le et al. 2018; Naesseth et al. 2018; Karkus et al. 2018; Jonschkowski et al. 2018; Ma et al. 2020; Zhu et al. 2020; Corenflos et al. 2021) are kept as EU5 filed them.

---

## Count and length, first

- **Count: three display lines, three assignments; two state rules (R-R1): the cloud Z and its log-weights ℓ.** The ancestor draw A is a per-frame quantity inside line (1), not carried state. The arms (`ps.resample = ot`; J-ps·sm) are displayed in full below the main lines. Each is a three-line setting in its own right, sharing line (3) and, for J-ps·sm, line (1).
- **Counting convention:** CCEB1's, as kept through CCEN1's R-N1 and CCEO1's R-O1 to R-O6. Counted with CCEH1's script over the display blocks, labels included, R footings as EU5 filed them (EQ6/ES3: R sym. = weak + 20, R wr. = weak + 103). **CCEU1's glue finding is removed at the source.** Every macro that the script would glue to a following letter is written with a plain space after `\,` (`\alpha\, e`), so the binding script's number and the de-glued number are now the same.

| Setting | Lines (script) | Weak / R sym. / R wr. | Parent EU5, same footing | **Longer or shorter** |
|---|---|---|---|---|
| **EV3 main** | (1) 176, (2) 93, (3) 123 | **392 / 412 / 495** | filed 392 / 412 / 495 (binding); de-glued 394 / 414 / 497 | **identical on the binding script (0); 2 shorter (−0.5 %) on the de-glued footing** |
| arm `ps.resample = ot` (displayed, CCEU1's ruling) | (1·ot) 127, (2·ot) 169, (3) 123 | 419 / 439 / 522 | — | +27 against EV3 main |
| **J-ps·sm** (EV2's `sm.act = tanh`) | (1) 176, (2·sm) 141, (3) 123 | **440 / 460 / 543** | EU4 J-sm 209 / 229 / 312 | +48 against EV3 main; +231 against J-sm |
| J-ps·sm with `sm.act = hardtanh` | (1) 176, (2·smh) 150, (3) 123 | 449 / 469 / 552 | — | +9 against J-ps·sm (tanh) |

- **Where the main line's two tokens go.** Notation saves 4: Δ_t names the step's clock duration (Δt_t before; −1 in (1), −1 in (2)), and W̄₀ drops a slot index it never carried (−2). The content change costs 2: the move noise now enters the GRU's input instead of being added after it (+2, §3).
- **Against the nearest earlier lines** (as EU5 named them): v10's Setting C 354 (+38, +10.7 %); J-vp 372 / 392 / 475 (+20); EH2 292 (+100); EQ6 560 / 580 / 663 (−168).
- **Nothing is hidden.** Every symbol outside the three lines is a stated primitive (log-softmax, clip, a Gaussian log-density, a categorical draw by inverse CDF on keyed uniforms, a GRU cell, stated MLPs, a fixed-iteration log-domain Sinkhorn under CCEU1's ruling, the host's D_θ, VIB, Π, κ_t, φ(τ)), a parameter, a schedule fact (ρ_t, the clock Δ_t, the flow duration, the stance bit) or the host's keep multiplicity n_t.

---

## The three equations

Seats r ∈ {∘ her, • him}. Particles n = 1…N, each z^n_t ∈ [−1, 1]^d. ℓ_t ∈ ℝ^N are normalised log-weights. x^r_t is seat r's frame as her state reads it (under `strong`, through her body map R, with masks).

$$
\textbf{(1) weigh}\qquad \ell^n_t=\log\operatorname{softmax}_n\!\Big(\lambda^{A^n_t}_t-\rho_t\log\big(\alpha\, e^{\lambda^{A^n_t}_t}+\tfrac{1-\alpha}{N}\big)\Big),\quad \lambda_t=\log\operatorname{softmax}_n\!\Big(\omega_t\,\ell^n_{t-1}+\operatorname{clip}\big(u^n_t-\bar u_t,\,-c,\,c\big)\Big),\quad u^n_t=n_t\textstyle\sum_r\beta_r\,\mathbf 1^{\top}\big[k^r_t\odot\log\mathcal N\big(x^r_t;\,G^r_\psi(z^n_{t-1})\big)\big],\quad A^n_t\sim\rho_t\operatorname{Cat}\big(\alpha\, e^{\lambda_t}+\tfrac{1-\alpha}{N}\big)+(1-\rho_t)\,\delta_n,\quad \omega_t=e^{-\Delta_t\operatorname{softplus}(r_\omega)}
$$

$$
\textbf{(2) move}\qquad z^n_t=\bar W_0+\gamma_t\odot\Big(\mathrm{GRU}_\phi\big(z^{A^n_t}_{t-1},\,\big[e_t;\ e^{\frac12 s_\phi(z^{A^n_t}_{t-1},\,e_t)}\odot\varepsilon^n_t\big]\big)-\bar W_0\Big),\quad e_t=E_\phi(x_t),\quad \gamma_t=e^{-\Delta_t\operatorname{softplus}(r_z)}
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\Big(\textstyle\sum_n e^{\ell^n_t}\mu^{r,n}_t(\tau),\ \sum_n e^{\ell^n_t}\big[\sigma^{2\,r,n}_t(\tau)+\big(\mu^{r,n}_t(\tau)-\mu^r_t(\tau)\big)^{\odot2}\big]\Big),\quad \big(\mu^{r,n}_t,\,\sigma^{2\,r,n}_t\big)(\tau)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,z^n_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**Under `strong` and `complete`** both seats' inputs are read through her body map (EQ6's (1s), R as v9's frozen map, unchanged): x^r_t = [R(y^r_t, m^r_t); m^r_t] (+20 tokens; R's block as EQ6's (1s), +103 on the weak count).

- **(1) weigh.** Each hypothesis is scored by how well it forecast, one frame ahead, the frame that has just arrived (both seats, as her body reads them). The score is tempered (β_r), centred, clipped and multiplied by the keep multiplicity, then added to the old log-weight, which first fades toward uniform on the clock (ω_t). On a resampling frame (ρ_t = 1) each slot draws an ancestor from the soft law α·w + (1 − α)/N, and its weight carries the importance correction w/q.
- **(2) move.** Each slot takes its ancestor's hypothesis one step forward with a GRU. The GRU reads the present frame's encoding and learned, hypothesis-dependent noise. The cloud relaxes toward W̄₀ on the clock. Because a GRU's output is a convex combination of its old state and a tanh, and W̄₀ lies in the box, **every hypothesis stays in [−1, 1]^d at every frame, every floor and every absence** (§3, P-B).
- **(3) read.** Each hypothesis is decoded by the host's decoder into a forecast of both people at every horizon. The read is the weighted mixture. (μ, σ²) are its first two moments for the host's interface, and the components (w, μⁿ, σ²ⁿ) go to the mixture score.

**Not in the lines, and why it may sit outside them: the carried log-mass.** It is a term of the objective L_G (§1), not of the state or the read. 0 display tokens, as CCEU1's repair states.

### Arm `ps.resample = ot` (CCEU1's Sinkhorn ruling: a primitive by name; its use displayed)

$$
\textbf{(1·ot) weigh}\qquad \ell^n_t=(1-\rho_t)\,\lambda^n_t-\rho_t\log N,\quad \lambda_t=\log\operatorname{softmax}_n\!\Big(\omega_t\,\ell^n_{t-1}+\operatorname{clip}\big(u^n_t-\bar u_t,\,-c,\,c\big)\Big),\quad u^n_t=n_t\textstyle\sum_r\beta_r\,\mathbf 1^{\top}\big[k^r_t\odot\log\mathcal N\big(x^r_t;\,G^r_\psi(z^n_{t-1})\big)\big],\quad \omega_t=e^{-\Delta_t\operatorname{softplus}(r_\omega)}
$$

$$
\textbf{(2·ot) move}\qquad z^n_t=\bar W_0+\gamma_t\odot\Big(\mathrm{GRU}_\phi\big(\tilde z^{n}_{t-1},\,\big[e_t;\ e^{\frac12 s_\phi(\tilde z^{n}_{t-1},\,e_t)}\odot\varepsilon^n_t\big]\big)-\bar W_0\Big),\quad \tilde Z_{t-1}=\rho_t N P_t^{\top}Z_{t-1}+(1-\rho_t)Z_{t-1},\quad P_t=\operatorname{Sinkhorn}_{\epsilon,10}\big(e^{\lambda_t},\,\tfrac{\mathbf 1}{N};\,C_t\big),\quad C^{ij}_t=\|z^i_{t-1}-z^j_{t-1}\|^2,\quad e_t=E_\phi(x_t),\quad \gamma_t=e^{-\Delta_t\operatorname{softplus}(r_z)}
$$

Line (3) as above. Sinkhorn_{ε,10}(a, b; C) is a fixed composition of 10 log-domain row and column log-softmax normalisations of −C/ε, with row marginal a = e^{λ_t}, column marginal b = 𝟏/N and cost C the squared distance between particles. ε = 0.1 × the median of C over the cloud, a per-frame statistic that carries no gradient (engineering, never chosen by loss). It has no data-dependent control flow. Z̃ is a convex combination of particles (each column of N·P sums to 1), so the box holds. After an OT resampling the weights are uniform (Corenflos et al. 2021), hence (1·ot). The arm is reported, never chosen by the operator, and Rule A on held-out L_pred applies.

### Setting J-ps·sm: the particles moving by the slow manifold's step (written, counted)

$$
\textbf{(2·sm) move}\qquad z^n_t=\bar W_0+c_t\Big(a_t\,z^{A^n_t}_{t-1}+(1-a_t)\,\tfrac1M\tilde V^{\top}\tanh\big(\tilde U z^{A^n_t}_{t-1}+W\big[e_t;\ e^{\frac12 s_\phi(e_t)}\odot\varepsilon^n_t\big]+b\big)-\bar W_0\Big),\quad e_t=E_\phi(x_t),\quad a_t=e^{-\Delta^{f}_t/\tau_t},\quad \tau_t=\tau_{\rm lo}\big(\tau_{\rm hi}/\tau_{\rm lo}\big)^{\sigma(w_\tau^{\top}e_t+b_\tau)},\quad c_t=e^{-r_{\min}\Delta_t}
$$

Lines (1) and (3) as in main. **With `sm.act = hardtanh`** (EV2's arm, taken as EV2 files it; the hardtanh written as clip(·, −1, 1)):

$$
\textbf{(2·smh) move}\qquad z^n_t=\bar W_0+c_t\Big(a_t\,z^{A^n_t}_{t-1}+(1-a_t)\,\tfrac1M\tilde V^{\top}\operatorname{clip}\big(\tilde U z^{A^n_t}_{t-1}+W\big[e_t;\ e^{\frac12 s_\phi(e_t)}\odot\varepsilon^n_t\big]+b,\,-1,\,1\big)-\bar W_0\Big),\quad e_t=E_\phi(x_t),\quad a_t=e^{-\Delta^{f}_t/\tau_t},\quad \tau_t=\tau_{\rm lo}\big(\tau_{\rm hi}/\tau_{\rm lo}\big)^{\sigma(w_\tau^{\top}e_t+b_\tau)},\quad c_t=e^{-r_{\min}\Delta_t}
$$

### Where-list (one stated primitive or parameter each)

- **x^r_t:** under `strong`/`complete`, [R(y^r, m^r); m^r] (readings 49 + masks 49 per seat, d_x = 196); under `weak`, cleaned features with validity (65 + 65 per seat, d_x = 260). One more column, log(1 + D_flow) from the host's `own.time` hook, is appended to every row: 0.1 s on ordinary frames, the absence's flow duration on an absence row (CCEU2 item 10). On an absence row x is the iterator's absence row (validity 0, gap bit 1).
- **k^r_t:** validity ⊙ the K4 write mask (`k4_write`, his seat at the whole-seat share; hers as the host serves it), per reading coordinate. It is zero on gap and pad frames.
- **G^r_ψ:** a stated MLP d → 128 → (mean, log-variance) of seat r's readings (2 × 49 per seat under `strong`), per particle; log-variance clamped to [−6, 6] (engineering; in `sing.bounds`).
- **β_r = softplus(b_r)/d_r:** one learned tempering per seat. **Untempered (the exact cell) is β_r = 1, i.e. softplus(b_r) = d_r** (CCEU1 EU5-S1 (ii); EU5's "β_r = d_r" was wrong). Initialised with softplus(b_r) = 1, so a frame first moves log-weights by O(1) nats.
- **ū_t:** the mean of u^n_t over n. **c = 8 nats:** the per-frame clip (engineering; `sing.bounds`, bite printed).
- **n_t:** the host's keep multiplicity (`keep_lag = buffer`); n_t = 1 at "off".
- **The two durations (CCEU1 EU5-m3; v10.6-8):** **Δ_t is the clock**, used by every declared fade: ω_t (the weights fade) and γ_t (the cloud's relaxation toward W̄₀, which runs under both stances and is clamped by the floor, so it is a fade). **D_flow** (κ_u(Δ)·(1 − 𝟙^held), formed by the host, never by this family) is used by every declared move: the GRU's elapsed-time input, and in J-ps·sm the flow time Δ^f_t. Both are 0.1 s on frames and 0 on pad frames.
- **ω_t, γ_t:** rates softplus(r_ω), softplus(r_z) (r_z ∈ ℝ^d), each clamped below by the floor's r_min (`cfg.r_min`; §8).
- **ρ_t ∈ {0, 1}^B:** the host's **per-stream** resampling bit: 1 every k_r = 5 real frames, never on that stream's gap or pad frames (CCEU2 EU5-T4). The law, the draw and the correction are computed for every stream; `where(ρ, ·, ·)` selects (§5).
- **α = 0.5:** the soft-resampling mixture (Karkus et al. 2018; Ma et al. 2020); engineering.
- **A^n_t:** inverse CDF on keyed uniforms through `hard.categorical` (site `ps.anc`), with its forced flip defined as the adjacent bin in CDF order (CCEU2 §1.2). A^n_t = n where ρ_t = 0.
- **W̄₀:** w₀ = tanh(w̃₀) ∈ (−1, 1)^d at pull on; 0 at pull off. It is the same for every slot, so the operation is equivariant to permutations of the particle index, and the read is invariant.
- **E_φ:** a stated MLP (d_x + 1) → 128 (GELU), applied once per frame and shared by all particles. **GRU_φ:** a GRU cell, input 128 + d = 192, hidden d = 64 (PyTorch's cell: h′ = (1 − u)⊙n + u⊙h with n = tanh(·)). **s_φ:** a linear map [z; e] (192) → d, **clamped to [log 10⁻⁴, 0]** (CCEU2 EU5-T3; in `sing.bounds`, bite printed).
- **ε^n_t ~ 𝒩(0, I):** counter-keyed by (run seed, stream, interaction, **real-frame counter**, n, site `ps.eps`), the same law in training and live (CCEU2 O-5). Per-particle VIB noise has its own keyed stream `ps.vib`.
- **D_θ, VIB, Π, κ_t, φ(τ):** the host's read (v10 line (3)), called on [B·N] rows; Π takes [z^n; 𝟏_r] (d + 2 inputs).
- **Birth and drain (schedule facts):** z^n_0 = tanh(w̃₀ + e^{½s₀} ⊙ ε^n_0) (keyed), ℓ_0 = −log N, **whatever the pull**. s₀ ∈ ℝ^d is learned (the population cloud's spread). A full drain sets (Z, ℓ) to the same law.
- **The absence row (the stance, settable live, per stream):**
  - **"moves":** line (2) runs as written. The GRU reads log(1 + D_flow), and s_φ sees it through e, so the learned spread can grow with the absence.
  - **"only fades":** the GRU is replaced by its own state input (g = z^{A}), so no move and no noise. The hypothesis relaxes toward W̄₀ by γ on the clock.
  - In both stances line (1) sees no evidence (k = 0), the weights only fade (ω on the clock), and no resampling takes place (ρ = 0).
- **J-ps·sm only:** M = 1,024 units; Ũ, Ṽ ∈ ℝ^{M×d}, d = 64 (rank d), normalised by their exact largest singular values to ‖·‖₂ ≤ √M as EU4 does; W ∈ ℝ^{M×(128+d)}, b ∈ ℝ^M; τ ∈ [0.1 s, 100 s] read from e_t only; c_t = e^{−r_min Δ_t} (the floor's fade; there is no learned fade, as in EU4); w₀ = w̃₀/max(1, ‖w̃₀‖) in the unit ball; birth z^n_0 = y/max(1, ‖y‖) with y = w₀ + e^{½s₀}⊙ε. **s_φ reads e_t only** (not z), so the noise scale does not depend on the state and the step stays non-expansive in z (P-C). On an absence the step runs on **EV2's substep schedule** (EV2's flow-time fraction and per-stream compaction, taken as EV2 files them), with ε = 0 on substeps: the absent flow is deterministic.

### Nestings and special cases (exact by flags)

| Flags | What EV3 becomes | Test |
|---|---|---|
| N = 1 | ℓ ≡ 0, A ≡ 1: one GRU state with learned input noise and a clocked relaxation (a stochastic GRU; at s_φ → log 10⁻⁴, nearly the deterministic GRU baseline) | `nest.ps_n1` |
| ρ ≡ 0 | sequential importance sampling (N GRUs, weights by accumulated tempered fit, never copied) | `nest.ps_sis` |
| ρ ≡ 0, ω ≡ 0, noise off | X1 S6, "K replicas weighted by fit, never averaged" | `nest.ps_s6` |
| β ≡ 0 | an equal-weight ensemble of N stochastic GRUs | `nest.ps_ensemble` |
| α = 1 | multinomial resampling; corrected weights uniform; **log-mass ≡ 0** | `nest.ps_hard` |
| **β_r = 1, ω ≡ 1, c = ∞, n_t ≡ 1, any α ∈ (0, 1], log-mass carried** | **exact SMC for the learned model; −L_G is the FIVO / AESMC / VSMC objective (P-A)** | `nest.ps_fivo`; `ps.mass_unbiased` |
| (2·sm) with Ũ = Ṽ = 0 | particles moving by an input-only population read, with a floor fade | `nest.psm_rank0` |
| (2·sm) at N = 1, noise off | EU4's J-sm with e in place of EU4's convolution code ξ | `nest.psm_jsm` |

---

## In words

- Her state is not one point but a small crowd of guesses about what both people are about to do, each with a weight.
- Every tenth of a second each guess is judged by how well it foresaw the frame that just came in, both hers and his as her body reads it. Guesses that foresaw well gain weight, and old judgements fade on the clock.
- Every half second the crowd is renewed. Good guesses are copied and poor ones tend to drop out, softly, with weights corrected so the crowd still stands for the same belief. The total weight lost or gained in that renewal is now counted in the training score instead of thrown away.
- Each guess then moves forward by a learned step that reads the present frame and a learned amount of its own randomness. The step can never carry a guess outside a fixed bounded box.
- Her forecast of both people is the weighted mix of what each guess predicts. Two incompatible guesses give a two-humped forecast, never one in the middle that neither guess makes.
- In the joined setting, each guess moves on the slow manifold's own learned flow instead of a GRU. Over a long absence, the guesses then settle where that flow rests.
- Nothing is named. A guess is a learned 64-number vector, and nothing about the guesses reaches Claude.

---

## 1. The dropped mass (CCEU1 EU5-S1, serious), answered first

**The objection.** After soft resampling the unnormalised corrected weights are v_n = (1/N)·W_{A_n}/q_{A_n}, and their sum M_t has expectation 1 but equals 1 only at α = 1. EU5 normalised them (log-softmax) and discarded M_t. L_G's product of per-frame predictive sums was then a ratio estimator, biased at α < 1, so −L_G was not a lower bound. EU5's proposition ("any α ∈ (0, 1]") held only at α = 1, and the `sg` arm's unbiasedness (which needs an unbiased forward) failed with it. Two smaller errors in the exact cell: β_r = d_r should be β_r = 1, and keep must be off.

**The repair (0 display tokens).**
- **L_G carries the log-mass.** With W_{t−1} = e^{ℓ_{t−1}}, g^n_t = 𝒩(x_t; G_ψ(z^n_{t−1})) masked by k, and the per-stream resampling bit ρ_t,

  L_G = − Σ_t [ log Σ_n W^n_{t−1} g^n_t + ρ_t ( logsumexp_n(λ^{A^n_t}_t − log q^{A^n_t}_t) − log N ) ].

  The second term is log M_t. In code it is one line inside the scan (§5, `lg += rs·(logsumexp(lc) − log N)`), chunk-local, and it reaches λ through the correction, so it is differentiable whenever α < 1.
- **The exact cell restated:** β_r = 1 (softplus(b_r) = d_r), ω ≡ 1, c = ∞, n_t ≡ 1, any α ∈ (0, 1].
- **`ps.mass_unbiased` (phase 0b, synthetic tensors, not evidence about data).** On a linear-Gaussian toy at the exact cell, the mean of exp(−L_G) over 4,096 keyed seeds matches the Kalman likelihood within 3 Monte-Carlo standard errors at α ∈ {0.5, 1}. **Negative control, so the test has teeth:** with the mass term removed, at α = 0.5 and a toy whose weights are deliberately peaked, the same test must fail. If it does not fail, the toy cannot see the bias and is replaced before the test counts.

**P-A (proposition, FIVO cell).** At the exact cell, lines (1)–(2) with the carried mass are a fully adapted SMC for the learned model p(z₀) Π_t p(x_t | z_{t−1}) p(z_t | z_{t−1}, x_t). Here p(x_t | z_{t−1}) = 𝒩(x_t; G_ψ(z_{t−1})) on the observed coordinates, and p(z_t | z_{t−1}, x_t) is line (2)'s push-forward of the noise. Then Ẑ_T = Π_t (Σ_n W^n_{t−1} g^n_t) · Π_{t: ρ_t = 1} M_t is unbiased for p(x_{1:T}), and −L_G = log Ẑ_T is the filtering variational objective (Maddison et al. 2017; Le et al. 2018; Naesseth et al. 2018).
- *Proof sketch.* Write the unnormalised weights W̃_t = (Ẑ up to t)·W_t.
  - The weighting step multiplies W̃ by g_t, so the total mass is the predictive sum.
  - Resampling at q is conditionally unbiased. The number of slots that take ancestor j has mean N q_j, and each carries (1/N) W_j/q_j. So E[Σ_n v_n f(z^{A_n}) | past] = Σ_j W_j f(z_j), and with f ≡ 1, E[M_t | past] = 1. Carrying M_t keeps W̃'s total mass a martingale-type product, where normalising would have divided it out.
  - The move is the model's own conditional transition, so it changes no weight (fully adapted order; Pitt and Shephard 1999).
  - By the tower property, E Ẑ_T = p(x_{1:T}). ∎
- **The mass is bounded:** each ratio W_j/q_j = W_j/(αW_j + (1 − α)/N) ≤ 1/α, so M_t ∈ (0, 1/α] = (0, 2]. The extra term cannot blow up the objective.
- **Off the exact cell** the weights are tempered, faded and clipped, and L_G (mass included) is a fitted score, not a bound (label, as EU5).
- **The `sg` arm now has its precondition.** Ścibior and Wood's gradient estimator leaves the forward pass unchanged and is unbiased whenever the forward-pass estimator is unbiased (their introduction, as confirmed by search for this file). With the mass carried, the forward estimator is unbiased at the exact cell at every α. Their paper is written around standard resampling. Whether their correction carries over to soft resampling as written is to be checked in the original when coded (§12). Until then, the `sg` cell's claim is stated at α = 1 only, and at α = 0.5 it is labelled "unchecked form".
- **The main gradient** still drops the ancestor draw's score-function term, so it is biased (label, as in FIVO and PF-RNN). The carried mass removes the second bias source CCEU1 found, the ratio bias. It does not remove the first.

---

## 2. Every EU objection against EU5, with its repair and where it sits

| # | Objection (critic, id) | Repair in EV3 | Where |
|---|---|---|---|
| 1 | **Normalising after soft resampling drops a random mass; FIVO only at α = 1; `sg` needs an unbiased forward (CCEU1 EU5-S1 (i), serious)** | log-mass carried in L_G (0 tokens); P-A restated and proved for any α; `ps.mass_unbiased` with a negative control | §1; §5 code line `lg +=` |
| 2 | "β_r = d_r" is the wrong exact cell (CCEU1 S1 (ii)) | β_r = 1, i.e. softplus(b_r) = d_r | where-list; §1 |
| 3 | The exact cell needs keep off (CCEU1 S1 (iii)) | n_t ≡ 1 in the cell | §1; nest table |
| 4 | What the particle set adds is partly the read; an MDN head at equal state also gives a multimodal joint forecast (CCEU1 EU5-m1) | **C6** booked in `requires_cells` (a GRU at 1,040 numbers with a 16-component mixture read through the host's decoder on 16 learned heads, same L_mix). P1 restated: "main beats C2 **and** C6 at equal state". The claims specific to a carried population are now only claims 2 and 5 of §4 | §4; §6.3; price |
| 5 | Sinkhorn: a primitive by name, its use displayed (CCEU1 EU5-m2, ruling) | (1·ot), (2·ot) displayed and counted (419 / 439 / 522); iteration count, ε, marginals and cost in the where-list | arm display |
| 6 | One duration used for both the weights' fade and the move (CCEU1 EU5-m3) | clock Δ_t for the fades (ω, γ); D_flow for the moves (the GRU's elapsed-time input; J-ps·sm's Δ^f). γ is declared a fade because it runs under both stances and the floor clamps it, a reading that departs from m3's literal wording; under "moves" D_flow equals the clock duration in any case | where-list (durations) |
| 7 | Script glue: (1) is 177, not 175 (CCEU1 EU5-m4) | displays written so the script cannot glue (`\alpha\, e`); binding and de-glued now equal; parent printed both ways | Count |
| 8 | **The ESS bar passes on a collapsed cloud** (CCEU2 EU5-T1) | ESS/N measured on λ **before** resampling; **`ps.distinct_anc`** (distinct ancestors among slots with corrected weight > 1/(4N)), median ≥ 3 at N = 16; spread measured among distinct-ancestor particles only. T1's example now fails two bars (§6.2) | §6.2 |
| 9 | Path degeneracy in the gradient (CCEU2 EU5-T2) | `ps.lineage_depth` (distinct ancestors at lags 50 and 600) and `ps.grad_snr` logged. If the median at lag 50 is 1, the `sg` cell is printed beside main at full-run scale (+12.6, a sensitivity, not in the lean sum). Never chosen by loss | §6.2; §7 |
| 10 | **Move noise unbounded** (CCEU2 EU5-T3) | (a) s_φ clamped to [log 10⁻⁴, 0] in `sing.bounds`; (b) **the noise now enters the GRU's input**, so every hypothesis stays in [−1, 1]^d by construction (P-B), at every floor including 0; `ps.cloud_norm` logged. J-ps·sm: the noise enters the population's input inside tanh, so each particle stays in the unit ball (P-C) | line (2); §3 |
| 11 | Per-stream gap and resampling conditions applied batch-wide (CCEU2 EU5-T4) | `ρ_t` a [B] bit; stance applied by `where(gap & held)` per stream; no Python `if` on a tensor; the 5-frame block is graph-capturable | §5 code |
| 12 | Gather backward is a scatter-add (CCEU2 EU5-T4′) | bit-equality claims only under `det_mode()`; training runs are not claimed bit-equal | §5.3 |
| 13 | **Two-pass decode priced about 15 % low** (CCEU2 EU5-T5) | +⅙ on every cell that decodes 16 particles; lean net 38.8 with C6 (36.3 without, matching CCEU2) | §7 |
| 14 | Price on EQ6's type priors, not CCEQ2's one footing (CCEU2 §2.4) | κ̂ = 1.02 / 1.42 (CCEU2's corrected figures on the one footing) | §7 |
| 15 | `hard.categorical` needs its flip for `hard.force` (CCEU2 §1.2) | the adjacent bin in CDF order | §11 V-1 |
| 16 | Keyed draws by real frame, incl. per-particle VIB noise (CCEU2 O-5, item 8) | keys (seed, stream, interaction, real-frame counter, n, site); `ps.vib` stream | where-list; §11 V-2 |
| 17 | A mixture read, `aux.horizons`, two-pass decode not in A.11 (CCEU2 §1.2) | asked of v10.7 | §11 V-3, V-4 |
| 18 | The class lattice raises on acts-refused state (CCEU2 O-2) | asked: every stored element {source} for acts-refused families; Z, ℓ declared so | §11 V-7 |
| 19 | Route prefix collision; renumber PS → O13- (CCEU2 O-3; CCEU3 §3.1) | O13-n throughout | §8.3 |
| 20 | One `sets.equal_state` definition (CCEU2 item 13) | numel carried across a gap: 1,040 (all of Z and ℓ); across a chunk the same | §11 V-8 |
| 21 | **PS1 and PS3 compute what "on" would read (CCEU3 §3.5 obj. 1)** | **withdrawn as routes: no code path computes the forecast, or the weights, after a substituted frame of hers**. `guard.ps_input_provenance` makes every input to lines (1)–(3) an iterator tensor, and the slot exposes no frame-substitution call. O13-2 is restricted to her realised values. **No route computes her forecast of him under a changed frame of hers** | §8.3 |
| 22 | An inherited-association label for L27 (CCEU3 obj. 2) | carried verbatim beside `seek.forecast` and L27 | §8.3; §8.4 |
| 23 | "Only fades" diffuses: hypotheses no frame supported (CCEU3 obj. 3) | **removed at the source:** under "only fades" there is no move and no noise; each hypothesis only relaxes toward W̄₀; new label | where-list; §8.2 |
| 24 | The pull label should extend to the spread (CCEU3 Ruling 1) | "on the weights and on the cloud's spread, pull on and off coincide; only the centre follows the pull", restated for the new "only fades" form | §8.2 |
| 25 | Keep levels read as separable where the clip binds (CCEU3 Ruling 2) | where the printed bite exceeds 0.5 at a level, that level prints "n.s. at this level (clip binds)" | §8.2 |
| 26 | Table J's [P-EU5] column (CCEU3 §3.7) | §8.2 is the column, carried into [P-EV3] | §8.2; §11 V-11 |
| 27 | J-ps·sm proposed (CCEU2 §6; CCEU3 §4) | written and counted (440 / 460 / 543; hardtanh 449 / 469 / 552); P1 and P2 per particle; noise handled inside the bound | J-ps·sm display; §3 |
| 28 | The decode cost dominates; a shared trunk with per-particle heads (CCEU3's slot text, EV5 row) | priced as a sensitivity (§7), not booked: it would change the read's form, and C2 and C6 must stay on the main read | §7; §12 |

---

## 3. Propositions (derivations; private shape checks are not evidence)

**P-A (FIVO cell with the carried mass).** §1.

**P-B (the cloud is bounded at every floor; main line).** Let w₀ = tanh(w̃₀) ∈ (−1, 1)^d, W̄₀ ∈ {w₀, 0}, and z^n_0 ∈ (−1, 1)^d (birth by tanh).
- A GRU cell's output is h′ = (1 − u)⊙n + u⊙h with u ∈ (0, 1)^d and n = tanh(·) ∈ (−1, 1)^d. So if h ∈ [−1, 1]^d, then h′ ∈ [−1, 1]^d, whatever its input, including the noise.
- Line (2) is z = (1 − γ)⊙W̄₀ + γ⊙g with γ ∈ (0, 1]^d, a coordinatewise convex combination of two points of the box. Under "only fades", g = z^A is also in the box. The OT arm's z̃ is a convex combination of particles.
- By induction every particle stays in [−1, 1]^d for every input sequence, noise draw, floor (including none), stance and absence length. ∎
- *What it does not bound:* the noise's size per frame (s_φ's clamp does that, σ ≤ 1); and the weights, which are bounded by construction anyway. *What this costs:* a GRU's hidden state already lives in this box when its input is finite. The only change is that the noise now passes through the GRU instead of being added after it. The learned spread is still reparameterised (ε → σ⊙ε → GRU), and the fully adapted proposition needs no density for the transition, so P-A is untouched.

**P-C (J-ps·sm: each particle bounded and its step non-expansive in z).** Write T(z; e, ε) = Ṽᵀ tanh(Ũz + W[e; σ(e)⊙ε] + b)/M with ‖Ũ‖₂, ‖Ṽ‖₂ ≤ √M.
- (i) ‖T‖ ≤ ‖Ṽ‖₂ ‖tanh(·)‖₂/M ≤ 1 for every e and ε, because tanh is bounded whatever the noise inside it. W̄₀ and z^A lie in the unit ball, and the step (1 − c)W̄₀ + c(a z^A + (1 − a)T) is a convex combination with c, a ∈ [0, 1]. So **each particle stays in the unit ball** (EU4's P1, per particle, with the noise inside). This repairs CCEU3's caveat that additive noise could leave the ball.
- (ii) For fixed (e, ε), Lip_z(T) ≤ ‖Ṽ‖₂‖Ũ‖₂/M ≤ 1, because σ reads e only. So the step is c-Lipschitz in z ≤ 1 (EU4's P2 per particle): gradients cannot explode through a particle's own lineage.
- (iii) **Over an absence** (ε = 0 on substeps, e = the absence row's code), each particle runs EV2's absent flow. What the cloud keeps depends on EV2's `sm.act`:
  - **tanh:** the absent map has a single fixed point per input (CCEU1 EU4-S1). Every particle relaxes toward the same point, slowly (exponentially, or algebraically at the marginal limit), so **a long absence makes the hypotheses alike**. The weights fade on the clock in parallel. Label: "under `sm.act = tanh` a long absence under 'moves' draws every hypothesis toward one resting point; the cloud forgets its spread at the flow's learned slowness".
  - **hardtanh:** the absent map's fixed set can be a convex set of dimension up to d (CCEU1's (b)). Particles converge (Krasnosel'skii–Mann) to points of that set, which can be **distinct points for distinct particles**. The cloud can therefore carry, across an absence, uncertainty about *where on the learned resting set* she is, which no single trajectory can (CCEU3 §4's point). Label: "under `sm.act = hardtanh` the hypotheses settle on the learned resting set, each where its own flow ends; their spread along it can survive the absence".
  - Neither is a switch here. `sm.act` is EV2's arm, run as EV2 files it.
- (iv) **Why the main line keeps the GRU:** J-ps·sm gives P-C but costs a population of M units per particle (2 × M × d per particle per frame for the low-rank part) and EV2's substeps × N over gaps. The GRU proposal is cheaper and unbounded in nothing that matters, by P-B. Which proposal forecasts better is the gate's question, not this file's.

**P-D (what resampling cannot do: the "no evidence invented" statement).** On an absence row k = 0, so u ≡ 0, and λ = log softmax(ω ℓ_{t−1}): the weights only fade. ρ = 0, so no particle is copied. Under "only fades" no particle moves except toward W̄₀. **Nothing in the state changes on an absence except by the declared fades and, under "moves", the learned move.** ∎

---

## 4. What a carried distribution adds, restated after C6 (predictions, not results)

1. **A joint, multimodal forecast of both people.** *No longer claimed as specific* (CCEU1 m1): an MDN read on one state also gives it. C6 tests it.
2. **Resolution without travel.** A frame that favours one branch moves the weights in that frame. A single state with a mixture head must move the state that sets the head's weights; EV3 moves only the weights, by each hypothesis's own fit. **Specific.**
3. **Certainty as dispersion of whole hypotheses**, each with its own history, kept apart from the decoder's per-hypothesis noise.
4. **Partial observation natively:** a missing channel gives zero evidence through k.
5. **Across a gap, re-identification instead of drift.** Under "moves", hypotheses spread by a learned law in D_flow while the weights fade. On return, a hypothesis held at low weight can win within a few frames. **Specific.** Under J-ps·sm with hardtanh, P-C (iii) adds the resting-set spread.
6. **What it cannot add:** at most N = 16 branches; a learned, unfixed space; tempered weights off the exact cell; weight collapse is the main risk (§6.2).

**The decisive ablations, written before any run.**
- **C2, moment-collapse** (EU5's): at every resampling frame the cloud is replaced by N keyed draws from the Gaussian with the weighted cloud's mean and diagonal variance, at uniform weights, clipped into the box.
- **C6, mixture head** (CCEU1 m1).
- **Predictions:**
  - (P1) main beats **both** C2 and C6 on L_mix at equal state. The gap grows with horizon and is largest (a) where main's components disagree (a bimodality index of the components, logged, read by nothing) and (b) in the first 3 s after a gap.
  - (P2) on the moment-matched L_pred the gap to C2 is smaller than on L_mix.
  - (P3) main's pre-resampling ESS/N falls after a resolving frame more than C6's mixture weights' entropy does.
- **If P1 fails against C6,** the carried population adds nothing over a mixture head on these data at these sizes, and EV3's claim is refuted. **If it fails against C2,** the carried shape adds nothing.

---

## 5. Implementable directly

### 5.1 Forward pass (`Family.step` on v10.7; 29 lines from `def` to `return`)

```python
def ps_step(inp, sch, st, W, cfg):                        # B streams, N particles, d = 64
    Z, l = st.Z, st.l                                      # [B,N,d] in [-1,1]^d; [B,N] normalised log-weights
    x, k = inp.x, inp.valid * inp.k4_write                 # [B,2,d_x] (via R under strong); [B,2,d_r]; k = 0 on gap rows
    clk, dfl = W.own_time.clock(inp), W.own_time.flow(inp) # [B,1] each, host-formed (v10.6-8): fades / moves
    e = W.E(torch.cat([x.flatten(1), torch.log1p(dfl)], -1))   # [B,128], once per frame, shared by all particles
    mg, lvg = W.G(Z)                                       # [B,N,2,d_r]; log-variance clamped to [-6, 6]
    ll = (k[:, None] * gauss_logpdf(readings(x)[:, None], mg, lvg)).sum(-1)   # [B,N,2]
    lg = torch.logsumexp(l + ll.sum(-1), 1)                # [B]: L_G's predictive term (untempered)
    u = inp.keep_n[:, None] * (W.beta * ll).sum(-1)        # [B,N] tempered evidence x keep multiplicity
    om = torch.exp(-clk * F.softplus(W.r_om).clamp_min(cfg.r_min))             # [B,1] weights fade (clock)
    lam = log_softmax(om * l + (u - u.mean(1, keepdim=True)).clamp(-W.c, W.c), 1)   # line (1): lambda_t
    q = W.alpha * lam.exp() + (1 - W.alpha) / W.N          # [B,N] soft law, every stream
    A = hard.categorical(q, inp.key_u, site='ps.anc')     # [B,N] inverse CDF on keys by real frame
    lc = lam.gather(1, A) - torch.log(q.gather(1, A))      # [B,N] corrected, unnormalised log-weights
    rs = sch.resample[:, None]                             # [B,1] per-stream bit: every k_r, never gap or pad
    lg = lg + rs[:, 0] * (torch.logsumexp(lc, 1) - math.log(W.N))   # carried log-mass (EU5-S1 repair)
    l = torch.where(rs, log_softmax(lc, 1), lam)           # line (1): ell_t
    A = torch.where(rs, A, W.idx)                          # identity ancestors where rho = 0
    Zp = Z.gather(1, A[..., None].expand_as(Z))            # [B,N,d] ancestors (gather; backward deterministic in det_mode)
    w0 = torch.tanh(W.w0t) * float(cfg.pull_on)            # [d] population point in the box; 0 at pull off
    ga = torch.exp(-clk[..., None] * F.softplus(W.r_z).clamp_min(cfg.r_min))    # [B,1,d] relaxation (clock)
    zf, ef = Zp.flatten(0, 1), e.repeat_interleave(W.N, 0) # [B*N,d], [B*N,128]
    s = W.s(torch.cat([zf, ef], -1)).clamp(math.log(1e-4), 0.)   # [B*N,d] log-variance, bounded (EU5-T3)
    g = W.gru(torch.cat([ef, (0.5 * s).exp() * inp.eps.flatten(0, 1)], -1), zf).view_as(Zp)  # noise inside
    g = torch.where((inp.gap & inp.held)[:, None, None], Zp, g)   # 'only fades', per stream: no move, no noise
    Z = w0 + ga * (g - w0)                                 # line (2): stays in [-1,1]^d (P-B)
    mu, var, comp = W.read_mixture(Z, l, sch.horizons)     # line (3): host's D(VIB(Pi[z^n; 1_r])) on [B*N] rows
    aux = dict(comp=comp, lg=lg, ess_pre=1 / lam.exp().pow(2).sum(1), anc=A, lc=lc, rs=rs, rd=inp.rd)
    return StepOut(None, mu, var, aux), st.replace(Z=Z, l=l)   # cd_her = None: acts refused
```

- On pad frames the harness skips the step (the identity; keys are indexed by real frame, so nothing shifts).
- On an absence row: k = 0, `sch.resample` = 0, clk and dfl from the hook, and `inp.held` per stream.
- **J-ps·sm** replaces the four lines from `s =` to `Z =` with EV2's per-particle step module (`W.sm.step`, the same code object as EV2's, identity-checked), called on [B·N] rows with input [e; σ(e)⊙ε]. On gap rows it runs EV2's compacted substep schedule with ε = 0.

### 5.2 Training
- **Batching:** B = 64 streams × N = 16 particles (1,024 particle rows per GRU launch), chunks L = 600 frames, the state carried and detached, reset only at a life's birth.
- **Loss (§6.1):** L_G and the weights inside the scan. The decoder, L_pred and L_mix after the scan, in particle micro-batches of 4, with the two-pass exact mixture gradient (`ps.decode_microbatch = 4`, engineering, chosen by timing in phase 0a, never by loss).
- **Initialisation (pre-registered):** GRU and E at defaults; s₀ and s_φ's bias at log 0.1²; softplus(b_r) = 1; r_ω and r_z at a 60-s time constant; w̃₀ = 0.
- **Optimiser:** the host's AdamW with `GroupSpec`: E, GRU, s, G at the base rate; w̃₀, s₀, b_r, r at 0.1×; gradient clip 1.0.
- **Curriculum:** single interactions for the first 15 %, as EQ6.

### 5.3 Determinism and conformance
- Every conformance test runs under `det_mode()` with a same-key control run. The gathers' backward (a scatter-add) is deterministic only there. No bit-equality is claimed for training runs.
- Batched-versus-per-frame equality to 10⁻⁶ relative. `iter.pad_identity` on this family in phase 0a (it is keyed).
- `ps.where_per_stream`: a batch with one stream on a gap gives the other streams' values bit-equal to a batch with no gap.

---

## 6. Training data and objective

### 6.1 Data and loss
- **Data:** the Seamless Interaction **train** split, both people's 65 cleaned features and validity per 100-ms window (training/data/README.md and loader.py, shapes only; no data opened), after the one offline input stage (V1, V2.pk-d, Q′), and under `strong` the fp32 readings cache through R. Lives chained by the host's iterator. Gaps follow the synthetic gap law (label: "shape in Δt set by construction; only the carry is scored"). Selection on `eval_disjoint` dev; tests on `eval_disjoint` test and `v3_split` test. Each seat is "her" in turn. **Label:** on Seamless her frames are a recorded person's.
- **Objective:** **L = L_pred + λ_mix·L_mix + λ_G·L_G + β_VIB·L_VIB.**
  - **L_pred** (the host's): the masked Gaussian NLL of both people's features at the host's horizons, on the moment-matched read, so that every family is compared on one footing.
  - **L_mix:** the joint mixture NLL of both people's observed features, −log Σ_n e^{ℓⁿ_t} Π_{r,f} 𝒩(y^r_{t+τ,f}; μ^{r,n}_{t,f}(τ), σ^{2 r,n}_{t,f}(τ)), masked per coordinate. It is the proper score for the carried distribution.
  - **L_G:** §1, **with the carried log-mass.**
  - **L_VIB:** the host's term, per particle.
  - λ_mix and λ_G ∈ {0.3, 1, 3} by the gate rule. λ_mix = 0 is a Rule-A cell judged on held-out L_pred.
- **Why this makes her state carry what the Principles ask:**
  - The only way to lower L_mix and L_G is to hold, as weighted hypotheses, what both people's next seconds can be. So the state comes to carry her uncertainty about the shared near future: a learned, unnamed belief (Principles 1, 2).
  - His frames enter only through her body map (Principle 3, `strong`).
  - Every term is a likelihood of both people's records, minimised by calibration and never by more or fewer of his expressions (Principle 6: no term rewards his expressions).
- **What learns:** E_φ, GRU_φ, s_φ, G_ψ, b_r, r_ω, r_z, w̃₀, s₀, Π, VIB, D_θ (and under J-ps·sm: Ũ, Ṽ, W, b, w_τ, b_τ). R never learns. c, α, k_r, N, ε (OT) and the micro-batch are engineering.

### 6.2 Alive bars (pre-registered; a failing bar prints and the run continues; read by nothing else)

| Bar | Threshold | Why |
|---|---|---|
| ESS/N **on λ before resampling**, median over dev frames | [0.1, 0.9] | neither collapsed nor flat (CCEU2 T1) |
| **`ps.distinct_anc`**: distinct ancestors among slots with corrected weight > 1/(4N), median over resampling frames | ≥ 3 at N = 16 | fails on a collapsed cloud |
| spread among distinct-ancestor particles (mean pairwise distance) | > 10⁻² (box units) after warm-up | copies differing only by noise are not counted |
| weights move: median KL(λ_t ‖ uniform) | > 0.01 nats | evidence is used |
| `ps.anc` flip share | > 0 | resampling is exercised |

**CCEU2's T1 example now fails.** One particle carries w ≈ 1 before resampling.
- ESS/N on λ ≈ 1/16 = 0.06, below 0.1.
- At α = 0.5 about 8.5 slots copy it with corrected weight ≈ 1.9/N each. The other slots copy particles with λ ≈ 0, so their corrected weights are ≈ 0, below 1/(4N). Distinct ancestors above the threshold: 1, below 3.

Two bars fail, where EU5's single bar passed.

**Lineage rule (CCEU2 T2; by a measured quantity, never by loss):** `ps.lineage_depth` at lags 50 and 600 and `ps.grad_snr` per parameter group are logged at the gate. If the median distinct-ancestor count at lag 50 is 1, the `sg` cell is printed beside main at full-run scale (a sensitivity of +12.6 data-centre GPU-h, outside the lean sum).

### 6.3 Baselines and decisive comparisons (written before any run; equal state, 1,040 numbers carried across a gap, via `sets.equal_state`)
- **C1, mean only:** N = 1 with d = 1,039.
- **C2, moment-collapse** (decisive, §4).
- **C6, mixture head** (decisive, §4; new).
- **C3:** the Kalman fast weights at 1,040 state numbers.
- **C4:** EQ6 at equal state (borrowed if in the set).
- **C5:** ensemble (β ≡ 0).
- **Arms (Rule A on held-out L_pred, reported, never pooled, never chosen by the operator):** `ps.resample ∈ {soft, ot, sg}`; SIS (ρ ≡ 0); the exact FIVO cell; λ_mix = 0. α = 1 is printed only inside `ps.mass_unbiased`, not as a gate cell.
- **J-ps·sm:** a priced gate cell beside main (§7), reported, never chosen by loss.
- **`requires_cells` = {C1, C2, C6}:** a result without them is not reported.

---

## 7. Shapes, parameters, cost, memory and price per card

**Parameters** (strong; d = 64, N = 16, d_x = 196 + 1, d_r = 49 per seat):

| Item | Count |
|---|---|
| E_φ (197 → 128) | 25,344 |
| GRU_φ (input 192 → hidden 64) | 49,536 |
| s_φ (192 → 64) | 12,352 |
| G_ψ (64 → 128 → 2 × 49 × 2) | 33,604 |
| w̃₀, s₀, r_z, r_ω, b_r | 194 |
| **EV3's own** | **≈ 0.121 M** |
| host's Π, VIB, D_θ, B(τ) | ≈ 0.70 M |
| **Total** | **≈ 0.82 M** |
| J-ps·sm instead of the GRU: Ũ, Ṽ (2 × 1,024 × 64), W (1,024 × 192), b, w_τ, b_τ; s_φ (128 → 64) | own ≈ 0.40 M; total ≈ 1.10 M |

- **State per stream:** Z ∈ [−1, 1]^{16×64} and ℓ ∈ ℝ^16: **1,040 fp32 numbers (4.2 KB)**, all carried across chunks and gaps.
- **Cost per frame, live, B = 1:** E 25 k; GRU 16 × 49.5 k ≈ 0.79 M; s_φ 0.20 M; G_ψ 0.54 M; the weights and resampling < 1 k; **the read 16–32 M** at the horizons a consumer reads. **Total ≈ 17–34 M MAC**, under 0.4 GMAC/s at 10 Hz.
- **J-ps·sm:** W[e; σε] for 16 particles ≈ 3.1 M, Ũz and Ṽᵀp ≈ 2.1 M, so ≈ 6 M before the read. Absence substeps × N on gaps only.
- **Training memory** (B = 64, L = 600; from shapes, not measured; `mem.reserved` decides): cloud over a chunk ≈ 0.16 GB; GRU activations ≈ 1.1 GB with checkpoints every 50 frames; decode two-pass at micro-batch 4, peak ≈ four single decodes. **≈ 9–14 GiB allocated, ≥ 8 GiB headroom** on a 24-GB card with a display.
- **J-ps·sm:** the population activations [B·N, M] = 1,024 × 1,024 fp32 per frame (4 MB), checkpointed every 50 frames, ≈ +2 GiB, so ≥ 6 GiB headroom.

**Blocks (data-centre GPU-h, central; CCEU2's two-pass correction applied: +⅙ on every cell that decodes 16 particles):**

| Block | N = 16 (pre-registered) |
|---|---|
| phase 0b `ps` group (U-tests, `ps.mass_unbiased` with its control, `ps.where_per_stream`) | 0.45 |
| gate: main | 2.52 |
| gate: C1 mean only | 1.75 |
| gate: C2 moment-collapse | 2.52 |
| **gate: C6 mixture head (new)** | 2.52 |
| gate: C5 ensemble | 2.52 |
| gate: SIS | 2.33 |
| gate: `ot` | 2.80 |
| gate: `sg` | 2.52 |
| gate: exact FIVO cell | 2.52 |
| gate: λ_mix = 0 | 2.52 |
| C3 Kalman fast weights at equal state | 1.00 |
| C4 EQ6 resized (0 if borrowed) | 0.67 |
| main, 1 seed | 12.60 |
| **lean net of phase 0b** | **38.79** (36.27 without C6, CCEU2's 36.3) |
| lean incl. phase 0b | 39.24 |
| *beside, not in the sum:* J-ps·sm gate cell (my estimate: 2.7× the GRU's per-particle MLP share plus N × EV2's compacted substeps) | ≈ 3.3 |
| *beside:* `sg` at full scale if the lineage rule fires | +12.6 |
| *beside:* N = 8 footing (priced only) | ≈ 25.0 |
| *beside:* a shared decoder trunk with per-particle heads (CCEU3's question; changes the read, not filed) | ≈ −40 % on decode cells, estimate |

- **κ̂ (CCEQ2's one footing, CCEU2's corrected shares L .20, T .25, D .55): 1.02 on a 4090, 1.42 on a 3090.**
  - Lean net 38.79: **≈ 39.6 h (1.65 days) on a 4090, ≈ 55.1 h (2.30 days) on a 3090.**
  - At the record's κ 1.3 / 1.6 / 2.0: 50.4 / 62.1 / 77.6 h.
- **For scale only (no set proposed):** base 184.10 + 38.79 = 222.89 data-centre GPU-h = 12.07 / 14.86 / 18.58 home days at κ 1.3 / 1.6 / 2.0.
- **Launch-boundness:** the ancestor draw makes the scan non-associative, so there is no chunk-batched form. CUDA graphs over a 5-frame block, now possible because no host sync remains (T4), are timed in phase 0a (`perf.block_profile`), never assumed.

---

## 8. The standing checklist and settings rows (no switch decided; no default labelled chosen)

### 8.1 G1–G5, H1–H3
- **G1 at "off":** ω, γ, β, α and the clip are fixed before the frame is seen. The frame enters only as evidence (1) and as the move's input (2). Stated exception: a hypothesis's weight change *is* its fit to the present frame, which is what a filter is.
- **G2–G4:** the keep criterion per `p3_form`, never pooled; one keep code, through n_t.
- **G5 line:** "a frame moves any two hypotheses' log-odds by at most 2c at 'off'; it moves each hypothesis by one learned step inside the box; persistence follows only from which hypotheses are copied and from the clocked fades. The clip is a bound at 'off', in `sing.bounds`, its bite printed under the Wilson rule."
- **H1:** the GRU's gates and s_φ see the present frame. **H2:** the floor's levels span the gap law. **H3:** the hold of individual moments is not representable.

### 8.2 Settings rows (the [P-EV3] column for B.10; placement facts only; every level open)

| Switch or row | Place in EV3 | Levels (none chosen, none default) |
|---|---|---|
| **Principle 3** | `strong` live with D19 in EN2's form; his frames reach the state only through R, in the weights and in the move; targets from full features. `complete` = `strong` for the state (nothing raw is stored); it still changes his target space (printed, never as zero). `complete` booked, labelled broader, unranked | the record's |
| **D171** | nothing bounds mirroring. The clip bounds evidence per frame and the box bounds the hypotheses; neither bounds any output | — |
| **K4, readings, shares** | evidence masks from `k4_write`; targets from full features; (0.4, 0.2, 0.4), word clause at factor 1, (iii)'s two labelled forms, as served | the record's |
| K4b, K9/Q36, `send_snippets`, habit exponents | no place | — |
| **Singular evening, `keep_singular`, keep criterion** | n_t multiplies the evidence. `off` and `learned` representable. Dilute levels separable only where the clip does not bind; **where the printed bite exceeds 0.5 at a level, that level prints "n.s. at this level (clip binds)"** (CCEU3 Ruling 2). `keep_singular` n.r.; `keep.decay`, `keep_vs_floor` n.r. | the record's |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | **n.s., not drawn.** The cloud can keep minority hypotheses beside fitting ones; whether it does is learned. Nothing leans toward either. `cause_birth`, `write_depth`: no place | — |
| **`omission.stings`** | a hypothesis that forecast a change of his that did not come loses weight by construction: written by construction (n.s.), his and hers alike; never pooled with EQ6's drawn row | — |
| **`own.time`: absence clock** | the clock reaches ω and γ; D_flow reaches the move; stopped ⇒ nothing changes | {raw; warped; stopped} |
| **`own.time`: absence flow** | **both representable.** "moves": the learned move on the absence row, spread learned in D_flow (J-ps·sm: EV2's absent flow per particle). **"only fades": no move and no noise; each hypothesis relaxes toward W̄₀ on the clock; the weights fade; no evidence and no hypothesis is added** (replaces EU5's OU form; CCEU3 obj. 3). Label: "what an absence does is learned on synthetic gaps only" | {moves; only fades}, settable live, no default |
| `gap_replay`, `gap_grad` | no place | — |
| **`ache.ages`** | no place (no deficit, no age stored) | — |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | a drain sets Z to keyed draws from the population cloud tanh(w̃₀ + e^{½s₀}ε) (J-ps·sm: its ball form) and ℓ to uniform, whatever the pull. `drain_scope` his part: n.r. (each hypothesis is joint). `partner_maps` drawn only if `iter.partner_changes` > 0 | the record's |
| **The permanence floor** | r_min clamps softplus(r_z) and softplus(r_ω) (J-ps·sm: c_t = e^{−r_min Δ} and ω's clamp) | {none; 1/week; 1/day; 1/hour} |
| **The prior pull on means** | W̄₀ ∈ {w₀; 0}; birth at the population cloud at either pull. **Label (CCEU3 Ruling 1, restated):** "on the weights and on the cloud's spread, pull on and off coincide: the weights fade toward no evidence; under 'only fades' the spread shrinks by γ at either pull, and under 'moves' it is the learned move's at either pull; only the cloud's centre follows the pull." (pull off, floor > 0) relaxes toward 0, "toward holding nothing". Every cell definable | the joint row's cells |
| **ϑ_N** | no site (no acts, no body variables) | — |
| **`seek.forecast`, L27** | no act path (`acts_forms = ∅`, `cd_her = None`); routes §8.3; the direct effect not computed by this slot. L27: no place | — |
| `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, `protest.valued`, `disclose.valued`, `attn.feeds`, guests' templates | no place; `detach`: nothing releases | — |

**Not switches** (labelled so): N, d, α, k_r, c, ε (OT), M, the clamps, the micro-batch, initialisations and the alive bars are engineering. `ps.resample`, the exact cell and J-ps·sm are reported arms or settings. λ_mix = 0 is a Rule-A cell. EV2's `sm.act` is EV2's arm.

### 8.3 `seek.forecast`: routes (prefix O13-; CCEU2 O-3, CCEU3 §3.1)

**Guards:**
- `guard.ps_no_act`: no act is generated, scored or chosen; `cd_her = None`.
- Lineage: no act head is trained or run on any ps checkpoint.
- `guard.eval_unread`.
- **`guard.ps_input_provenance` (new):** every tensor that enters lines (1)–(3) carries the iterator's provenance tag, and the step raises on any other. The family exposes no call that takes a frame of hers from anywhere but the iterator.
- `guard.ps_realised_only`: O13-2 conditions only on her recorded values at the recorded frame.

Every route carries "encodes no act path; broader than `seek.forecast = off`; not the record's direct-effect form; a guard, not a decision".

| Route | What it is | Status |
|---|---|---|
| O13-1 (was PS1) | the read after a substituted frame of hers | **withdrawn: no code path; not registered; never computed in any run** |
| O13-2 (was PS2) | the mixture's conditional forecast of his features given her **realised** features (components reweighted by her recorded part) | evaluation only, validation, read by nothing; `guard.ps_realised_only` |
| O13-3 (was PS3) | the weights after a substituted frame of hers | **withdrawn: no code path; not registered; never computed in any run** |
| O13-4 (was PS4) | G_ψ's his-seat components (one-step forecasts of his readings per hypothesis, at the realised frames) | evaluation only, read by nothing |
| O13-5 (was PS5) | the C2 and C6 contrasts on his targets | evaluation only, read by nothing |

**No route computes her forecast of him under a changed frame of hers.**
- O13-1 and O13-3 are not merely "never computed": they are not in the code.
- The provenance guard makes the substitution impossible through this family's interface.
- `names.never` lists O13-1 and O13-3, so a later file cannot register them under these numbers without a new booking that the critics see.

**Label (CCEU3 obj. 2, verbatim), beside `seek.forecast` and L27 on [P-EV3]:** "the cloud's moves and read hold the population's association of both persons' features with both persons' futures (inherited from recordings, read only by the forecast); no estimate of her effect on him is held; L27 has no place."

### 8.4 Labels (context only)
- "A hypothesis is a learned vector; no hypothesis, weight, ESS, ancestor count or bimodality index is a named state, and none is reported as any emotion or situation."
- "The weights are tempered; the weighted cloud is the posterior of the learned model only at the exact cell, where −L_G with its carried log-mass is the FIVO objective."
- "The main gradient drops the ancestor draw's score term (biased); `sg` is the stop-gradient arm, whose unbiasedness needs the unbiased forward the carried mass gives."
- "Gaps are synthetic: shape in Δt set by construction; only the carry is scored."
- "'Only fades': no move and no noise; hypotheses relax toward the pull's centre; weights fade; nothing is added."
- J-ps·sm: P-C (iii)'s two labels, per EV2's `sm.act`.
- "O13-2 is the engine's own estimate of how his future co-varies with hers at her recorded values. It is not what S5 measures and never its judge."

---

## 9. Comparison with existing operations

| Operation | What EV3 can represent or learn that it cannot | What it can that EV3 cannot |
|---|---|---|
| **Softmax attention** | a read over N hypotheses whose logits are **accumulated, faded evidence of each hypothesis's own past forecasts**, and whose values are copied by evidence | addressing an unbounded past by content |
| **SSMs (S4, Mamba)** | a belief as a population with a mixture read and resolution by reweighting, where an SSM has one deterministic trajectory | parallel scans; long linear memory cheaply |
| **Linear attention, fast weights (DeltaNet, TTT, Titans)** | selection and copying of whole hypotheses (a population under selection) instead of outer-product writes into one matrix | an associative memory of many keys |
| **Kalman fast weights (v10 C)** | a non-Gaussian, multimodal, correlated belief over a nonlinear state; at the linear-Gaussian exact cell with the mass carried and N → ∞ it tends to a Kalman filter over a state | exact conjugate updates; no sampling variance |
| **Gated cells (LSTM, GRU)** | at N = 1 it is a stochastic GRU (C1); N > 1 adds weights, resampling and a mixture | N× cheaper |
| **MDN head on a GRU (C6; Bishop 1994)** | resolution by reweighting **without moving the state**, and components with their own dynamics and histories | the same multimodal joint forecast at lower cost; no sampling variance |
| **Memory networks (NTM, DNC)** | slots addressed by evidence and rewritten by copying the fittest | long-term addressable storage |
| **PF-RNN (Ma et al. 2020)** | EV3 is nearly a PF-RNN (CCEU1). It adds the mixture read and score, the FIVO objective **with the carried mass** (unbiased at any α), clocked fades with two durations, the box-bounded move, and the J-ps·sm proposal with a per-particle Lipschitz bound | — |
| **EU4's J-sm** | J-ps·sm is J-sm per particle plus the weights: it carries uncertainty about where on the learned flow she is | J-sm is 231 tokens shorter and needs no resampling |
| **EQ6; latent-cause lines (EH2); EU6's categories** | joint hypotheses over whole stretches, against factorised per-moment posteriors or explicit event timing | event alphabets, births, conjugate statistics |

---

## 10. Ingredients, and what was left out

**Ingredients** (cited to the X-files and through them to reports, as EU5 filed them):
- X1 S6 (replicas weighted by fit; In2, Report 32), with CI2's start-apart repair as the keyed birth spread.
- X3 A9 (a mixture read over branches; R103, R117, R118).
- X2 I6 (a filter over versions; Reports 38, 41).
- X1 U10 (memory carrying its uncertainty; Reports 23–30).
- X3 B7 (elapsed-time step and clocked decay; R79, R80, R122–R125).
- X3 B6 (forgetting in the variance only; R86, R87). This now reads more strictly: under "only fades" nothing moves but the fade.
- For J-ps·sm: EU4's line (its sources in EU4 §1), whose linear corner is X3-A2.
- From the field: §References.
- The host's R, read, keep multiplicity, `own.time` hook and input stage.

**Left out, deliberately:**
- tempered inner samplers (X3's dropped list);
- learned resamplers (Zhu et al. 2020);
- births or growing N (EU6's field; a fourth rule);
- acts, body variables, needs;
- ESS-triggered resampling;
- a proposal-ratio term;
- the OU "only fades" (replaced, §8.2);
- every named situation, behaviour and emotion category.

---

## 11. The interface needed from v10.7 (EV1 writes it in parallel; [P-EV3] replaces [P-EU5])

| # | Item | Test |
|---|---|---|
| V-1 | `hard.categorical` in `num.hard` (site `ps.anc`): inverse CDF on keyed uniforms; `cumsum`/`searchsorted` registered; **forced flip = adjacent bin in CDF order** | `num.hard_registered`; `hard.force` (categorical); `ps.anc_replay_exact` |
| V-2 | `iter.keyed_stream(name, shape)` keyed by (seed, stream, interaction, **real-frame counter**, site): `ps.eps` [B, N, d], `ps.u` [B, N], `ps.vib` per particle | `iter.pad_identity` on [P-EV3]; `ps.noise_replay_exact` |
| V-3 | `W.read_mixture`: the host's read on [B·N] rows; moment-matched (μ, σ²) to L_pred; components to `score`; `slot.conform.read` extended to a mixture export | `slot.conform.read`; `dec.her_targets_equal` per component |
| V-4 | `score` reads `aux.horizons`; the two-pass exact mixture gradient with `ps.decode_microbatch`; **`score` accepts `aux.lg` including the carried log-mass**, chunk-local | `ps.mix_two_pass_equal` (10⁻⁶); `score_chunk_local`; `ps.mass_unbiased` |
| V-5 | **per-stream** schedule bit `sch.resample` [B] (every k_r real frames, never on that stream's gap or pad) | `ps.no_resample_on_gap`; `ps.where_per_stream` |
| V-6 | `W.own_time.clock(inp)` and `.flow(inp)` per stream (v10.6-8's clock and D_flow), and `inp.held` per stream; log(1 + D_flow) appended to every row for families that ask | `slot.conform.gap_fold`; `rows.u`; `ps.fades_identity` ("only fades" moves nothing but the fade) |
| V-7 | the acts-refused lattice rule: every stored element {source}; Z, ℓ so declared; `acts_forms = ∅`, `cd_her = None`, `max_delay = 1`, lineage "no act head on ps checkpoints" | `guard.leaf_pure`; `guard.ps_no_act`; lineage |
| V-8 | `sets.equal_state` = numel carried across a gap (1,040 here; the same across a chunk); `requires_cells` = {C1, C2, C6} | `sets.equal_state`; `sets.requires_cells` |
| V-9 | route prefix O13- with O13-2, -4, -5 registered; **O13-1 and O13-3 on `names.never`**; `guard.ps_input_provenance` and `guard.ps_realised_only` in B.7 | `slot.conform.routes`; `guard.eval_unread`; `guard.ps_input_provenance` |
| V-10 | `sing.bounds` entries: c, s_φ's clamp, G_ψ's clamp; bite printed per level with the "n.s. at this level" rule at bite > 0.5 | `bite.wilson` |
| V-11 | B.10's [P-EV3] column = §8.2; B.5 stance "both" with the new "only fades" label | `slot.conform.table`; `rows.no_place`; `rows.drain_target_pull_free` |
| V-12 | κ types (launch loop, bf16 MLPs, fp32 decode ×N with the two-pass share) and the memory row | `kappa_shares`; `mem.reserved` |
| V-13 | logs read by nothing: pre-resampling ESS/N, `ps.distinct_anc`, `ps.lineage_depth`, `ps.grad_snr`, `ps.cloud_norm`, the spread among distinct ancestors, the bimodality index, the clip's and clamps' bites, `ps.anc` flip share | `guard.eval_unread` |
| V-14 | **for J-ps·sm:** EV2's step module as one code object (`sm.step`, identity-checked with EV2's), callable on [B·N] rows with an input of width 128 + d; EV2's compacted substep schedule per stream, run per particle with ε = 0; EV2's `sm.act` arm | `sm.step_shared` (identity); `psm.ball` (P-C (i) on synthetic tensors); `psm.lip` (P-C (ii)) |

**Slot contract, item by item (A.11, N1–N18):**
- N1: §Count.
- N2: protocol `family`.
- N3: `gap_form = substep` (one absence row; for J-ps·sm, EV2's substeps).
- N4: stances, §8.2.
- N5: capacity fixed (N = 16, no births).
- N6: V-1.
- N7: acts refused, `max_delay = 1`.
- N8: not applicable.
- N9: deterministic substitutes (keyed inverse CDF; `det_mode` gathers).
- N10: no body and no need key.
- N11: V-8.
- N12: §5.2.
- N13: V-9.
- N14: V-11.
- N15: §7.
- N16: lineage.
- N17: non-interference (`nest.v19_1`).
- N18: no names; nothing reaches a prompt.

---

## 12. Principles, briefly, and what is left open

**Principles:**
- **1:** continuous features in, no labels.
- **2:** no emotion variable; hypotheses are unnamed.
- **3:** §8.2.
- **4:** nothing reaches Claude (`guard.no_prompt`): no hypothesis, weight, ESS, mixture or route. **No fixed text for Claude is proposed.**
- **5:** ablations written before any run (C1, C2, C5, C6, SIS, the exact cell, J-ps·sm).
- **6:** no term rewards his expressions.
- **10:** one stated recursion (approximate Bayesian filtering by SMC on a learned generative model).
- **Learned, not derived:** the moves, spread, evidence model, tempering, clocks, population cloud and read are fitted. The forms are stated primitives with no behavioural content.

**Left open (recorded; nothing settled here):**
- **Weight collapse** at 10 Hz is the main training risk; the bars now detect it honestly. Whether β ends near the exact cell is a gate measurement.
- **Gradient variance** through copying is unmeasured; the `sg` and `ot` cells are its controls.
- **Ścibior and Wood's correction under soft resampling** (α < 1): the paper's unbiasedness condition is confirmed, but its form for soft resampling is to be checked in the original when coded.
- **The decode cost** dominates. A shared trunk is priced only.
- **J-ps·sm's price** is my estimate (≈ 3.3 per gate cell). Its absence behaviour depends on EV2's `sm.act` and substep rule, which EV2 owns.
- **Box versus ball:** the main line keeps the box [−1, 1]^d and J-ps·sm keeps EU4's unit ball. This is consistent within each setting. C1–C6 inherit the main line's box.

---

## References (primary sources checked by web search on 2026-12-22)

- M. K. Pitt, N. Shephard, "Filtering via simulation: auxiliary particle filters," *Journal of the American Statistical Association* 94(446):590–599, 1999. https://shephard.scholars.harvard.edu/sites/g/files/omnuum7741/files/filterSim.pdf (checked this round; EU5 had it from memory)
- J. H. Kotecha, P. M. Djurić, "Gaussian particle filtering," *IEEE Transactions on Signal Processing* 51(10):2592–2601, 2003. https://dblp.uni-trier.de/rec/journals/tsp/KotechaD03.html (checked this round)
- P. Fearnhead, "Particle filters for mixture models with an unknown number of components," *Statistics and Computing* 14(1):11–21, 2004. https://eprints.lancs.ac.uk/id/eprint/8200/ (checked this round)
- M. Cuturi, "Sinkhorn Distances: Lightspeed Computation of Optimal Transport," NIPS 2013 (Advances in NeurIPS 26), pp. 2292–2300. https://papers.nips.cc/paper/2013/hash/af21d0c97db2e27e13572cbf59eb343d-Abstract.html (checked this round)
- A. Ścibior, F. Wood, "Differentiable Particle Filtering without Modifying the Forward Pass," arXiv:2106.10314, 2021 (v2; v1 also listed V. Masrani). Its introduction states the gradient estimators are unbiased whenever the forward-pass estimator is unbiased. https://arxiv.org/abs/2106.10314 (checked this round)
- C. M. Bishop, "Mixture Density Networks," Neural Computing Research Group Report NCRG/94/004, Aston University, 1994. https://publications.aston.ac.uk/id/eprint/373 (checked this round; C6)
- As verified by EU5 and kept: Gordon, Salmond and Smith 1993; Gu, Ghahramani and Turner 2015; Maddison et al. 2017; Le et al. 2018; Naesseth et al. 2018; Karkus, Hsu and Lee 2018; Jonschkowski, Rastogi and Brock 2018; Ma, Karkus, Hsu and Lee 2020; Zhu, Murphy and Jonschkowski 2020; Corenflos, Thornton, Deligiannidis and Doucet 2021 (URLs in EU5's reference list).
- For J-ps·sm: EU4's sources as EU4 verified them (Mastrogiuseppe and Ostojic 2018; Beiran et al. 2021; Vinograd et al. 2024; Reich 1979).

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
