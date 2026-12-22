# EW3: the particle state, final, on the slow manifold's step (J-ps·sm on `sm.Step`, the stop-gradient-on-q arm, the keyed provenance guard)

Designer EW3, round EW, 2026-12-22, under the operator decision of 2026-12-21. Slot: the EW3 row of op-round-EW/00-brief.md. Deepens **EV3** (op-round-EV/EV3-particle-state-final.md). Reads EV2 (op-round-EV/EV2-slow-manifold-run-ready.md) for the slow manifold's step, its tick plan and its propositions. Hosted as **[P-EW3]** on v10.8 (EW1, written in parallel). The step module is EW2's `sm.Step` (written in parallel). §16 states what this file needs from each.

Her state is still a small weighted set of whole hypotheses about both people's next seconds: a learned proposal moves them, soft resampling copies them, the read is their mixture, and the objective is forecasting. This round changes no main display line. It moves J-ps·sm onto EV2's forward-Euler step and tick plan at equal count and re-proves P-C there. It displays the stop-gradient-on-q arm (+2) with a proof, a scope and an exact-enumeration test. It adds `ps.logmass`. It keys the provenance guard by stream, interaction, real frame and seat. It labels the "only fades" collapse, draws the stance in training, and prints the alive bars per stance. J-ps·sm gets its own settings column.

**Read for this file:** op-round-EW/00-brief.md (its Rules for a design, followed as written); problem-core-operation.md (the last section, the operator decision of 2026-12-21, in full); brief.md at the repository root (there is no research/mechanism/brief.md); report.md's summary, the open list with its round-EV context notes, and Report 147; critic-CCEV1.md, critic-CCEV2.md and critic-CCEV3.md (every part on EV3, J-ps·sm, `sm.Step`, W-1 to W-28, table K, joins, prices and slots); EV3 in full; EV2's displays, §1 (R1, R2, F, F1, H1–H3, the forgetting table), §4 (integrator, schedule, horizon), §5 (kernel) and §8's code; EV1's v10.7-2 to -10, A.11 and B.5 to B.10 where they touch the particle line; EV5's module headings (this family holds no body). training/data was not opened. Shapes are EV3's, which took them from training/data/README.md.

**Private files** in /tmp/claude-0/EW3/ (none of this is evidence): len.py (CCEH1's script, copied unchanged from EV3's copy; it reproduces EV3's 176 / 93 / 123, 127 / 169 and 141 / 150 on the filed file); disp.md (this file's display blocks, generated from EV3's by two scripted substitutions, and counted by len.py).

**Web:** none needed this round. The two primary sources this file leans on for new claims (Ścibior and Wood 2021; Pitt and Shephard 1999) were checked by EV3 and CCEV1; P-SG below is proved here, not cited.

---

## Count and length, first

- **Count: three display lines, three assignments, in every setting; two state rules (R-R1): the cloud Z and its log-weights ℓ.** The ancestor draw A is a per-frame quantity inside line (1), not carried state. Arms are displayed in full below the main lines; each is a three-line setting sharing the unchanged lines.
- **Counting convention:** CCEB1's, as kept through CCEN1's R-N1 and CCEO1's R-O1 to R-O6, with CCER1's state-rule column. Counted with CCEH1's script over the display blocks, **labels included** (as EV2 counted its "·h" and EV3 its "·ot"), on EV3's R footing (EQ6/ES3: R sym. = weak + 20, R wr. = weak + 103). No macro is glued to a following letter, so the binding and de-glued numbers are equal.

| Setting | Lines (script) | Weak / R sym. / R wr. | Parent (EV3), same footing | **Longer or shorter** |
|---|---|---|---|---|
| **EW3 main** | (1) 176, (2) 93, (3) 123 | **392 / 412 / 495** | 392 / 412 / 495 | **identical (0); display blocks byte-identical** |
| arm `ps.grad = sg` (sg on the whole proposal q; CCEV1 EV3-m1) | (1·sg) **181**, (2) 93, (3) 123 | 397 / 417 / 500 | — | **+5 on the script: +2 for "sg" in the line, +3 for the label "·sg"**; CCEV1's +2 (178) counted the line without the label |
| arm `ps.resample = ot` | (1·ot) 127, (2·ot) 169, (3) 123 | 419 / 439 / 522 | 419 / 439 / 522 | identical |
| **J-ps·sm** on EV2's step (`sm.act = tanh`) | (1) 176, (2·sm) **141**, (3) 123 | **440 / 460 / 543** | 440 / 460 / 543 | **identical count** (a_t = e^{−Δ^f/τ} → 1 − Δ^f/τ, token for token; CCEV1 checked 141 / 150 unchanged) |
| J-ps·sm with `sm.act = hardtanh` | (1) 176, (2·smh) 150, (3) 123 | 449 / 469 / 552 | 449 / 469 / 552 | identical count |

- **So this file is the same length as its parent in every setting it inherits**, and the one new display (the sg arm) costs 2 tokens of content.
- **What changed in the displays:** in (2·sm) and (2·smh), only a_t's form (EV2's forward-Euler share). τ's range moved to [0.125 s, 100 s] in the where-list (0 tokens). Nothing else.
- **Against the nearest earlier lines** (as EV3 named them): v10's Setting C 354 (+38); J-vp 372 / 392 / 475 (+20); EH2 292 (+100); EQ6 560 / 580 / 663 (−168); EV2's J-sm 209 / 229 / 312 (J-ps·sm is +231 on it).
- **Nothing is hidden.** Every symbol outside the three lines is a stated primitive (log-softmax, clip, a Gaussian log-density, a categorical draw by inverse CDF on keyed uniforms, stop-gradient `sg`, a GRU cell, stated MLPs, a fixed-iteration log-domain Sinkhorn, the host's D_θ, VIB, Π, κ_t, φ(τ)), a parameter, a schedule fact (ρ_t, the clock Δ_t, the flow duration Δ^f_t, the stance bit, the tick kind) or the host's keep multiplicity n_t. `sg` is the standard stop-gradient primitive (identity forward, zero Jacobian backward).

---

## The three equations

Seats r ∈ {∘ her, • him}. Particles n = 1…N, each z^n_t ∈ [−1, 1]^d (main) or in the unit ball (J-ps·sm). ℓ_t ∈ ℝ^N are normalised log-weights. x^r_t is seat r's frame as her state reads it (under `strong`, through her body map R, with masks).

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

- **(1) weigh.** Each hypothesis is scored by how well it forecast, one frame ahead, the frame that has just arrived (both seats, as her body reads them). The score is tempered (β_r), centred, clipped and multiplied by the keep multiplicity, then added to the old log-weight, which first fades toward uniform on the clock (ω_t). On a resampling frame (ρ_t = 1) each slot draws an ancestor from the soft law q = α·w + (1 − α)/N, and its weight carries the importance correction w/q.
- **(2) move.** Each slot takes its ancestor's hypothesis one step forward with a GRU that reads the present frame's encoding and learned, hypothesis-dependent noise; the cloud relaxes toward W̄₀ on the clock. Every hypothesis stays in [−1, 1]^d at every frame, floor and absence (P-B, unchanged).
- **(3) read.** Each hypothesis is decoded by the host's decoder into a forecast of both people at every horizon; the read is the weighted mixture, with its first two moments for the host's interface and the components for the mixture score.

**Outside the lines, as in EV3: the carried log-mass** is a term of the objective L_G (§10), not of the state or the read (0 display tokens).

### Arm `ps.grad = sg`: the stop-gradient on the whole proposal (CCEV1 EV3-m1; displayed, +2)

$$
\textbf{(1·sg) weigh}\qquad \ell^n_t=\log\operatorname{softmax}_n\!\Big(\lambda^{A^n_t}_t-\rho_t\log\operatorname{sg}\big(\alpha\, e^{\lambda^{A^n_t}_t}+\tfrac{1-\alpha}{N}\big)\Big),\quad \lambda_t=\log\operatorname{softmax}_n\!\Big(\omega_t\,\ell^n_{t-1}+\operatorname{clip}\big(u^n_t-\bar u_t,\,-c,\,c\big)\Big),\quad u^n_t=n_t\textstyle\sum_r\beta_r\,\mathbf 1^{\top}\big[k^r_t\odot\log\mathcal N\big(x^r_t;\,G^r_\psi(z^n_{t-1})\big)\big],\quad A^n_t\sim\rho_t\operatorname{Cat}\big(\alpha\, e^{\lambda_t}+\tfrac{1-\alpha}{N}\big)+(1-\rho_t)\,\delta_n,\quad \omega_t=e^{-\Delta_t\operatorname{softplus}(r_\omega)}
$$

Lines (2) and (3) as main. **The forward pass is bit-identical to main** (sg is the identity forward). The same detach goes on log q inside L_G's mass term (0 display tokens). §2 proves what this arm's gradient is unbiased for, and for what it is not.

### Arm `ps.resample = ot` (unchanged from EV3)

$$
\textbf{(1·ot) weigh}\qquad \ell^n_t=(1-\rho_t)\,\lambda^n_t-\rho_t\log N,\quad \lambda_t=\log\operatorname{softmax}_n\!\Big(\omega_t\,\ell^n_{t-1}+\operatorname{clip}\big(u^n_t-\bar u_t,\,-c,\,c\big)\Big),\quad u^n_t=n_t\textstyle\sum_r\beta_r\,\mathbf 1^{\top}\big[k^r_t\odot\log\mathcal N\big(x^r_t;\,G^r_\psi(z^n_{t-1})\big)\big],\quad \omega_t=e^{-\Delta_t\operatorname{softplus}(r_\omega)}
$$

$$
\textbf{(2·ot) move}\qquad z^n_t=\bar W_0+\gamma_t\odot\Big(\mathrm{GRU}_\phi\big(\tilde z^{n}_{t-1},\,\big[e_t;\ e^{\frac12 s_\phi(\tilde z^{n}_{t-1},\,e_t)}\odot\varepsilon^n_t\big]\big)-\bar W_0\Big),\quad \tilde Z_{t-1}=\rho_t N P_t^{\top}Z_{t-1}+(1-\rho_t)Z_{t-1},\quad P_t=\operatorname{Sinkhorn}_{\epsilon,10}\big(e^{\lambda_t},\,\tfrac{\mathbf 1}{N};\,C_t\big),\quad C^{ij}_t=\|z^i_{t-1}-z^j_{t-1}\|^2,\quad e_t=E_\phi(x_t),\quad \gamma_t=e^{-\Delta_t\operatorname{softplus}(r_z)}
$$

Line (3) as main. Sinkhorn_{ε,10}(a, b; C) is a fixed composition of 10 log-domain row and column log-softmax normalisations of −C/ε (a = e^{λ_t}, b = 𝟏/N, C the squared distance between particles, ε = 0.1 × the per-frame median of C under stop-gradient; engineering). Z̃ is a convex combination of particles, so the box holds. **Label (CCEV3 obj. 4):** "under `ot` hypotheses are averaged, not copied; neither form is a reading of erasing or overlaying".

### Setting J-ps·sm: the particles moving by the slow manifold's step (restated on EV2's step at equal count)

$$
\textbf{(2·sm) move}\qquad z^n_t=\bar W_0+c_t\Big(a_t\,z^{A^n_t}_{t-1}+(1-a_t)\,\tfrac1M\tilde V^{\top}\tanh\big(\tilde U z^{A^n_t}_{t-1}+W\big[e_t;\ e^{\frac12 s_\phi(e_t)}\odot\varepsilon^n_t\big]+b\big)-\bar W_0\Big),\quad e_t=E_\phi(x_t),\quad a_t=1-\Delta^{f}_t/\tau_t,\quad \tau_t=\tau_{\rm lo}\big(\tau_{\rm hi}/\tau_{\rm lo}\big)^{\sigma(w_\tau^{\top}e_t+b_\tau)},\quad c_t=e^{-r_{\min}\Delta_t}
$$

Lines (1) and (3) as main. **With `sm.act = hardtanh`** (EV2's arm, taken as EV2 files it; hardtanh written as clip(·, −1, 1)):

$$
\textbf{(2·smh) move}\qquad z^n_t=\bar W_0+c_t\Big(a_t\,z^{A^n_t}_{t-1}+(1-a_t)\,\tfrac1M\tilde V^{\top}\operatorname{clip}\big(\tilde U z^{A^n_t}_{t-1}+W\big[e_t;\ e^{\frac12 s_\phi(e_t)}\odot\varepsilon^n_t\big]+b,\,-1,\,1\big)-\bar W_0\Big),\quad e_t=E_\phi(x_t),\quad a_t=1-\Delta^{f}_t/\tau_t,\quad \tau_t=\tau_{\rm lo}\big(\tau_{\rm hi}/\tau_{\rm lo}\big)^{\sigma(w_\tau^{\top}e_t+b_\tau)},\quad c_t=e^{-r_{\min}\Delta_t}
$$

**(2·sm) is EV2's line (2) applied per particle, with EV2's line (1) inside it** (the population p = tanh(Ũz + C + b) and z ↦ z̄₀ + c(a z + (1 − a)Ṽᵀp/M − z̄₀)). The drive is C = W[e_t; σ(e_t)⊙ε^n_t] in place of EV2's Wξ; everything else is EV2's: a_t = 1 − Δ^f_t/τ_t (the forward-Euler share), τ ∈ [0.125 s, 100 s], h = Δ^f/τ ≤ 0.8 on every tick, c_t the floor's exact fade, and the tick plan over absences (§1). In code it is one call of EW2's `sm.Step` on [B·N] rows (§1.1, §16).

### Where-list (EV3's holds item for item, except where marked ▲)

- **x^r_t:** under `strong`/`complete`, [R(y^r, m^r); m^r] (readings 49 + masks 49 per seat, d_x = 196); under `weak`, cleaned features with validity (65 + 65 per seat). One more column, log(1 + D_flow) from the host's `own.time` hook, is appended to every row: 0.1 s on ordinary frames, the absence's flow duration on the main line's absence row. ▲ **On J-ps·sm's substep ticks this column is 0** (the flow enters through the tick count and Δ^f, not through e; §1.2).
- **k^r_t:** validity ⊙ the K4 write mask (`k4_write`), per reading coordinate; zero on gap, substep and pad rows.
- **G^r_ψ:** a stated MLP d → 128 → (mean, log-variance) of seat r's readings, per particle; log-variance clamped to [−6, 6] (`sing.bounds`).
- **β_r = softplus(b_r)/d_r:** one learned tempering per seat; initialised with softplus(b_r) = 1.
- **ū_t:** the mean of u^n_t over n. **c = 8 nats:** the per-frame clip (`sing.bounds`, bite printed).
- **n_t:** the host's keep multiplicity; n_t = 1 at "off".
- **Durations (v10.7-3, kept by v10.8):** **Δ_t = D_clock's share** reaches every declared fade: ω_t, γ_t (main) and c_t (J-ps·sm). **Δ^f_t = D_flow's share** reaches every declared move: the GRU's log(1 + D_flow) input (main) and a_t (J-ps·sm). Both are 0.1 s on real frames and 0 on pads; on J-ps·sm's substep ticks they are D_clock/n and D_eff/n (EV2's schedule).
- **ω_t, γ_t:** rates softplus(r_ω), softplus(r_z) (r_z ∈ ℝ^d), each clamped below by the floor's r_min.
- **ρ_t ∈ {0, 1}^B:** the host's per-stream resampling bit (`sch.resample`): every k_r = 5 real frames, never on that stream's gap, substep or pad tick.
- **α = 0.5:** the soft-resampling mixture (engineering).
- **A^n_t:** inverse CDF on keyed uniforms through `hard.categorical` (site `ps.anc`), forced flip the adjacent bin in CDF order. A^n_t = n where ρ_t = 0.
- **sg (arm only):** stop-gradient on q in the correction and in L_G's mass term. ▲
- **W̄₀:** main w₀ = tanh(w̃₀) at pull on, 0 at pull off; J-ps·sm w₀ = w̃₀/max(1, ‖w̃₀‖) at pull on, 0 at pull off. The same for every slot: the operation is equivariant to particle permutations and the read invariant.
- **E_φ:** a stated MLP (d_x + 1) → 128 (GELU), once per frame, shared by all particles. **GRU_φ:** a GRU cell, input 192, hidden d = 64. **s_φ:** main a linear map [z; e] → d; J-ps·sm a linear map e → d (reads e only, so the noise scale does not depend on z and P-C (ii) holds); clamped to [log 10⁻⁴, 0].
- **ε^n_t ~ 𝒩(0, I):** counter-keyed by (run seed, stream, interaction, real-frame counter, n, site `ps.eps`); per-particle VIB noise on `ps.vib`. ▲ **Substep and pad ticks take no draw** (ε = 0 there).
- **D_θ, VIB, Π, κ_t, φ(τ):** the host's read on [B·N] rows; Π takes [z^n; 𝟏_r].
- **Birth and drain (schedule facts):** main z^n_0 = tanh(w̃₀ + e^{½s₀}⊙ε^n_0); J-ps·sm z^n_0 = y/max(1, ‖y‖), y = w₀ + e^{½s₀}⊙ε^n_0; ℓ_0 = −log N; **whatever the pull**. A full drain sets (Z, ℓ) to the same law.
- **The absence (the stance, settable live, one stance per stream for Z and ℓ together):**
  - main, **"moves":** one absence row: line (2) runs with the GRU reading log(1 + D_flow); the learned spread can grow with the absence.
  - main, **"only fades":** the GRU is replaced by its own state input (no move, no noise); each hypothesis relaxes toward W̄₀ by γ on the clock.
  - ▲ J-ps·sm, **"moves":** EV2's tick plan: n substeps of (2·sm) at the absent input with ε = 0, then the real frame.
  - ▲ J-ps·sm, **"only fades":** D_flow = 0, so one substep with a = 1 carries the floor alone (EV2's rule).
  - In every case line (1) sees no evidence (k = 0) and no resampling takes place (ρ = 0); the weights only fade.
- ▲ **The stance in training:** drawn per stream per synthetic gap, ½ each, keyed (site `ps.stance`, at the key of the first real frame after the gap), and passed as the schedule bit `sch.held` (§5).
- **J-ps·sm only:** M = 1,024 units; Ũ, Ṽ ∈ ℝ^{M×d} (rank d = 64), normalised by their exact largest singular values (Gram form, on the host; W-14) to ‖·‖₂ ≤ √M; W ∈ ℝ^{M×(128+d)}, b ∈ ℝ^M; ▲ **a_t = 1 − Δ^f_t/τ_t, τ ∈ [τ_lo, τ_hi] = [0.125 s, 100 s]** read from e_t only (so a_t ∈ [0.2, 1] on every tick); c_t = e^{−r_min Δ_t} (the floor's fade; no learned fade on z). ▲ **n = max(1, min(⌈D_flow/(0.8 τ̂_∅)⌉, n_cap))** with τ̂_∅ = τ(e_∅), e_∅ = E_φ(x_∅) at the absent row with its log(1 + D) column 0, read on the host once per optimiser step (§1.2); n_cap = 512 in training, 4,096 live and in a validation print beside; D_eff = min(D_flow, 0.8·n_cap·τ̂_∅).

### Nestings and special cases (exact by flags)

| Flags | What EW3 becomes | Test |
|---|---|---|
| N = 1 | ℓ ≡ 0, A ≡ 1: a stochastic GRU with a clocked relaxation | `nest.ps_n1` |
| ρ ≡ 0 | sequential importance sampling | `nest.ps_sis` |
| ρ ≡ 0, ω ≡ 0, noise off | X1 S6, "K replicas weighted by fit, never averaged" | `nest.ps_s6` |
| β ≡ 0 | an equal-weight ensemble of N stochastic GRUs | `nest.ps_ensemble` |
| α = 1 | multinomial resampling; corrected weights uniform; log-mass ≡ 0 | `nest.ps_hard` |
| **`ps.exact_cell`** (β_r = 1, ω ≡ 1 by a flag that bypasses the fade, c = ∞, n_t ≡ 1), any α ∈ (0, 1], log-mass carried | exact SMC for the learned model; −L_G is the FIVO objective (P-A) | `nest.ps_fivo`; `ps.mass_unbiased` |
| `ps.grad = sg` | main's forward, bit for bit; the gradient of P-SG | `nest.ps_sg_forward_equal` (bit-equal forward under `det_mode`) |
| (2·sm) with Ũ = Ṽ = 0 | particles moved by an input-only population read, with the floor's fade | `nest.psm_rank0` |
| **(2·sm) at N = 1, noise off** | **EV2's J-sm, exactly** (e in place of ξ; same a_t, τ range and tick plan) | `nest.psm_jsm` (now exact, CCEV3) |


---

## In words

- Her state is a small crowd of guesses about what both people are about to do, each with a weight.
- Every tenth of a second each guess is judged by how well it foresaw the frame that just came in. Guesses that foresaw well gain weight, and old judgements fade on the clock.
- Every half second the crowd is renewed. Good guesses are copied and poor ones tend to drop out, softly, with weights corrected so the crowd still stands for the same belief. The total weight gained or lost in that renewal is counted in the training score.
- In the joined setting each guess moves on the slow manifold's own learned flow, the same code as the slow manifold uses, now stepping exactly as that line does over long absences.
- A new, separate training option stops the gradient from flowing through the renewal's sampling law. It changes nothing the state does, only how it learns, and this file proves what that option is unbiased for.
- Nothing she reads can be a frame from another conversation, another moment or another person standing in for her own: the code checks each frame's origin.
- Nothing is named. A guess is a learned 64-number vector, and nothing about the guesses reaches Claude.

---

## 1. J-ps·sm on `sm.Step` (CCEV1 EV3-m2, CCEV2 EV3-T1 and W-16, CCEV3 obj. 3), first

### 1.1 The restatement
- (2·sm) and (2·smh) now use **EV2's forward-Euler share a_t = 1 − Δ^f_t/τ_t with τ ∈ [0.125 s, 100 s]**. On a real frame Δ^f = 0.1 s ≤ 0.8·0.125 s, so a_t ≥ 0.2; on a substep tick h = Δ^f/τ_∅ ≤ 0.8 by the schedule; on a pad tick Δ^f = 0, a = 1. Slow directions advance the clock's flow time to first order (EV2 §4.1); EV3's exponential share advanced 63–79 % of it.
- **One code object.** J-ps·sm calls EW2's `sm.Step` (engine/sm/step.py), its own parameter copy, on [B·N] rows: `sm.Step.step(z, C=…, tau=…, dt_flow=…, dt_clock=…, zb=…, r_min=…)` with keyword-only durations (S-1's rule, applied to the step module too). The drive C is passed in: J-ps·sm passes C = `drive`([e; σ(e)⊙ε]) = W[e; σ(e)⊙ε] + b; J-sm passes Wξ + η. `sm.module_of_record` checks that both families import the same class.
- **The exact identity tick (W-12).** The step is computed as z′ = c·(a z + (1 − a)T) + (1 − c)·zb, which at a = c = 1 returns z exactly in fp32, at either pull. The weights' line is not exact at a pad tick (log-softmax of a normalised vector can move in the last bit), so the pad tick is applied as `where(sch.pad, (Z, ℓ), ·)` on the schedule-tagged bit. **`iter.pad_identity` then holds bit for bit on (Z, ℓ) per tick** (§9.3).
- **The tick plan (W-11).** Each stream's chunk is expanded on the host into its substep ticks and real-frame ticks and padded with identity ticks; all streams run in lockstep. **J-ps·sm repeats each stream's plan over its N particle rows**, so the sequential length is EV2's (mean ≈ 1,246 ticks per 600-frame chunk, p95 ≈ 1,624, EV2's planning arithmetic, not measured), not N times it. On a substep tick: k = 0, ρ = 0, ε = 0, no draw, the fades at D_clock/n, the move at D_eff/n. `sch.resample` fires only on real-frame ticks.

### 1.2 A finding: the absent input must not carry the absence's length (0 tokens)
EV3's E_φ reads log(1 + D_flow) as an input column. If substep ticks carried it, e_∅ and therefore τ_∅ = τ(e_∅) would depend on each gap's length. Then τ_∅ is no longer one scalar per model, the snapshot n = ⌈D_flow/(0.8 τ̂_∅)⌉ no longer bounds h ≤ 0.8 for every gap, and EV2's Proposition F1 (stated at one τ_∅) does not apply. **Repair:** on J-ps·sm's substep ticks the column is 0. e_∅ = E_φ(x_∅) is then one vector per model, τ̂_∅ is one host float per optimiser step (W-10's snapshot kind, with J-ps·sm's own expression declared: τ(E_φ(x_∅))), and the flow's length enters only through n and Δ^f, as in EV2. The main line keeps the column on its one absence row (its GRU reads it; it has no τ).

### 1.3 P-C re-proved on the forward-Euler share
Write T(z; C) = Ṽᵀφ(Ũz + C)/M with φ ∈ {tanh, clip(·, −1, 1)}, ‖Ũ‖₂, ‖Ṽ‖₂ ≤ √M, C = W[e; σ(e)⊙ε] + b. One step is z′ = (1 − c)W̄₀ + c(a z^A + (1 − a)T(z^A; C)) with a ∈ [0.2, 1] and c ∈ (0, 1].
- **(i) Each particle stays in the unit ball.** ‖T‖ ≤ ‖Ṽ‖₂‖φ(·)‖₂/M ≤ √M·√M/M = 1, whatever C (the noise is inside φ). W̄₀ and z^A lie in the ball, and z′ is a convex combination of three points of the ball (weights 1 − c, ca, c(1 − a), all ≥ 0, summing to 1). By induction over ticks (substep, real and pad alike), every particle stays in the ball for every input, noise draw, floor, stance and absence length. ∎
- **(ii) Non-expansive in z.** For fixed C (s_φ reads e only), Lip_z(T) ≤ ‖Ṽ‖₂‖Ũ‖₂/M ≤ 1, so Lip_z(z′) ≤ c(a + (1 − a)) = c ≤ 1. Gradients cannot grow along a particle's own lineage. ∎ (EV3's proof used a = e^{−h} ∈ (0, 1]; the same convex-combination argument needs only a ∈ [0, 1], which the forward-Euler share gives with h ≤ 0.8.)
- **(iii) Over an absence, per particle, with EV2's propositions (CCEV1 EV3-m4).** On substeps every particle sees the same drive C_∅ = W[e_∅; 0] + b (ε = 0), so any two particles are two trajectories of EV2's line (2) under the same inputs and schedule.
  - **tanh:** EV2's Proposition F applies to every pair. **After an absence of flow D_eff, any two particles are at most √(8.39·τ_∅/D_eff) apart** (and never farther than they started), and all converge to EV2's one resting point z*_∅ (R1). Label: "under `sm.act = tanh`, a long absence under 'moves' draws every hypothesis toward one resting point; the cloud's spread after D seconds of flow is at most √(8.39 τ_∅/D) of the radius (at the training horizon at most 0.143, live at most 0.051)".
  - **hardtanh, floor 0:** EV2's H1 gives Fejér monotonicity toward the convex resting set, and each particle converges to a point of it. **Distinct particles settle at distinct points only where that set is a flat, which is non-generic (EV2's H3);** where H2's region holds, each particle keeps exactly its projection onto the flat. Label: "under `sm.act = hardtanh` at floor 0, the hypotheses settle on the learned resting set, each at its own projection where the set is a flat (non-generic, H3); otherwise they too meet at one point".
  - ▲ **hardtanh, floor > 0 (new):** the floored step is a c-contraction (EV2's forgetting table, row "moves, r_min > 0"), so the resting set collapses to one point (EU4's P3b) and **every particle converges to it at rate e^{−r_min D_clock}**. Label: "the spread along a resting set survives an absence only at floor 0; any floor > 0 draws every hypothesis to one point, whose position depends on the pull".
- **(iv) The weights over the tick plan (P-E, new).** On a substep tick u ≡ 0 (k = 0), so ℓ_k = log softmax(ω_k ℓ_{k−1}). Because log-softmax is invariant to adding a constant, log softmax(ω_k · log softmax(v)) = log softmax(ω_k v). By induction ℓ after n substeps = log softmax((Π_k ω_k) ℓ_0), and Π_k ω_k = e^{−softplus(r_ω)·Σ_k Δ_k} = e^{−softplus(r_ω)·D_clock}. **So the weights after the tick plan equal, in exact arithmetic, the main line's one-row absence fade at the same D_clock.** In fp32 they agree within W-15's length-scaled tolerance (`ps.tick_fade_equal`). ∎

### 1.4 What J-ps·sm does not do over an absence
- **It adds no noise and no evidence over an absence** (ε = 0, k = 0, ρ = 0). The cloud's spread over an absence is the flow's alone, never a learned diffusion (the main line's "moves" learns its spread in D_flow; J-ps·sm does not). Label beside [P-EW3·sm]'s `own.time` row.
- **The absence horizon is EV2's:** flow beyond H = 0.8·n_cap·τ̂_∅ is not advanced (EV2's label); `sm.trunc_move` and `sm.horizon_hit` are printed for the cloud (median over particles).

---

## 2. The stop-gradient-on-q arm (CCEV1 EV3-m1): what it is unbiased for, proved, and what it is not

**Setting.** Write F_t for everything up to the pre-resampling weights at t, and Ẑ_T for the carried-mass estimator of P-A (at `ps.exact_cell`). The resampling law is q_t = αW_t + (1 − α)/N with W_t = e^{λ_t}, and the correction is v_n = W_{A_n}/(N q_{A_n}).

**P-SG (proposition).** At `ps.exact_cell`, for any α ∈ (0, 1], with reparameterised moves (ε fixed, the moves differentiable in θ), the estimator that differentiates Ẑ_T pathwise with **every q_t detached** (in the correction and in L_G's mass term) and drops the ancestor draw's score term is **unbiased for ∇_θ E[Ẑ_T] = ∇_θ p_θ(x_{1:T})**. The same estimator applied to log Ẑ_T (that is, to −L_G) is **biased for ∇_θ E[log Ẑ_T] at every α, including α = 1**.

*Proof.* Fix t and condition on F_t. Resampling with any full-support law q and correction W/q is conditionally unbiased for every integrand: E[Σ_n v_n f(z^{A_n}) | F_t] = Σ_j W_j f(z_j), whatever q is (P-A's step 2). Take f = V_t, the conditional expectation of the rest of the product given the resampled cloud. Then E[Ẑ_T | F_t] does not depend on q_t, for every value of q_t with full support. Its derivative in q_t is therefore zero:

0 = ∂/∂q_t E[Ẑ_T | F_t] = E[∂Ẑ_T/∂q_t | F_t] + E[Ẑ_T ∂ log P(A_t | q_t)/∂q_t | F_t].

The full gradient ∇_θ E[Ẑ_T] is the sum of (a) the pathwise term with q held, (b) the pathwise term through q_t's dependence on θ, and (c) the score term of A_t through q_t. Multiplying the zero above by ∂q_t/∂θ shows that (b) + (c) has conditional mean zero at every t. By the tower property over t, ∇E[Ẑ_T] = E[(a)]: the sg estimator. For log Ẑ_T the first step fails, because E[log Ẑ_T | F_t] depends on q_t (log is strictly concave and the correction's spread depends on q), so (b) + (c) no longer cancels. ∎

- **Scope, as labels (CCEV1's wording, kept):** "the `sg` arm's gradient is unbiased for the expected likelihood estimate at every α at the exact cell; for −L_G (its log) it is biased at every α, as FIVO's own gradient is". Off the exact cell (tempered, faded, clipped weights) neither claim applies.
- **What this means for training.** The trained objective is −L_G = −log Ẑ. The arm therefore does **not** remove the bias of the trained gradient; it removes the bias of the gradient of Ẑ, and it removes the score-function variance that full differentiation would bring. It is a control of the gradient path through copying, not a correction of FIVO's bias. Label: "`ps.grad = sg` is a gradient-path control; neither it nor main is an unbiased gradient of the trained objective".
- **At α = 1** it is Ścibior and Wood's w/sg(w) form; P-SG extends it to soft resampling at every α (CCEV1's private enumeration matched it to 8 digits; that is CCEV1's private check, not evidence for this file).

**Test `ps.sg_grad_unbiased` (phase 0b, synthetic tensors, CPU, fp64; not evidence about data).**
- A toy with N = 3 particles, three weighting steps and two soft resamplings, deterministic moves (noise off, so the expectation over ancestors is an exact finite sum of 3⁶ = 729 terms), Gaussian evidence, at α ∈ {0.5, 1}.
- The true gradient ∇E[Ẑ] by central differences on the exact sum; the arm's mean as the probability-weighted sum of its per-draw gradients. Pass: equal to 10⁻⁸ relative.
- **Negative controls, so the test has teeth:** (a) main's gradient (q attached, score dropped) and (b) a partial detach (q detached at the current step's weights only, still following the moved particles; CCEV1's "naive" variant) must each differ from the true gradient by more than 10⁻⁴ relative. If either does not, the toy cannot see the bias and is replaced before the test counts.
- **Scope check:** the same arm on log Ẑ must differ from ∇E[log Ẑ] by more than 10⁻⁴ relative at both α (it documents the label; a pass here would mean the toy is degenerate).
- Cost < 0.01 data-centre GPU-h (CPU).

**Where the arm sits: `ps.resample` split (CCEV3's seam, CCEV2 W-28).** The forward and the gradient are two knobs:
- **`ps.resample ∈ {soft, ot}`** changes the forward pass. Reported arm under Rule A on held-out L_pred; never pooled; never an operator level.
- **`ps.grad ∈ {full, sg}`** changes only the gradient; the forward is bit-identical. It is on the **never-by-loss** list (an estimator is not chosen by the loss it estimates). Its gate cell is printed beside main, and at full-run scale only under the lineage rule (§10.2).
- So EV1's never-list entry (`ps.resample = sg`) becomes `ps.grad = sg`, and EV3's `ot` level stays under Rule A. Asked of v10.8 (§16, V-15).

---

## 3. `ps.logmass` (CCEV2 EV3-T2)

- **Log only, read by nothing:** per resampling frame, log M_t = logsumexp_n(lc) − log N, its median and 1 % quantile over dev frames, printed beside `ps.grad_snr`; and **the share of λ's gradient norm that arrives through the mass term** (`ps.logmass_grad_share`), measured on a probe batch at each gate print.
- **Bounds that make it interpretable:** log M_t ≤ log(1/α) = 0.69 nats at α = 0.5 (P-A's bound). It has no finite lower bound in general, but when one slot copies a heavy particle (CCEV2's collapse case) −log M_t ≈ 2 nats or less. A 1 % quantile below −5 nats is printed as "the mass term carries rare large corrections" (a label, deciding nothing).
- Under `ps.grad = sg` the term still enters L_G's value; its gradient reaches λ only through the numerator λ^A.

---

## 4. The provenance guard keyed by stream, interaction, real frame and seat (CCEV3 §3.3 obj. 2)

**The gap.** EV3's `guard.ps_input_provenance` raised on any tensor that was not an iterator tensor. A frame of hers from another stream, another interaction or another time is also an iterator tensor (a sham derangement, a shifted dyad, a batch-row swap). Fed into her seat, it would compute her forecast of him at a substituted frame of hers: exactly what the guard forbids.

**The repair (0 tokens).**
- **The tag:** every input row carries (run seed, stream id, interaction id, real-frame counter, seat role, site). The iterator writes it after its seat assignment ("each seat is her in turn" is the iterator's, before tagging). Substep ticks carry the tag of the first real frame after the gap with site `absence`; pad ticks carry none and are skipped by `where`.
- **The check, inside the step:** her seat's tag equals the step's own (stream, interaction, real-frame counter) and seat role ∘; his seat's tag equals the same (stream, interaction, real-frame counter) and seat role •. Both seats of one row come from one dyad at one moment. A mismatch raises. The check runs on every real tick (a comparison of integer keys: < 1 k operations per frame).
- **Where substitutions may enter:** deranged or shifted inputs enter only in a named sham or evaluation cell registered under its own name, run on a non-ps family or on synthetic data. **Never on her seat of a ps checkpoint's read.** O13-1 and O13-3 stay on `names.never`; this family registers no frame-substitution call.
- **Phase-0b tests** (`ps.mass_unbiased`, `ps.sg_grad_unbiased`, `psm.ball`, `psm.lip`) run on fresh, untrained instances under their test names, on inputs tagged by `iter.synthetic` (its own provenance), never on a ps checkpoint. Without this, the keyed guard would raise on the synthetic tests.
- **Negative controls (`guard.ps_provenance_keyed`, phase 0b):** (a) a stub that feeds row b+1's her-frame into row b raises; (b) her frame shifted by one real frame raises; (c) her frame from another interaction of the same stream raises; (d) a seat swap inside the step (not by the iterator) raises; (e) the unmodified batch passes. All five must behave so before any ps gate cell runs.
- **Ruling kept (CCEV3):** no guard, bar or comparison in this file decides `seek.forecast` or any switch.

---

## 5. "Only fades": the collapse label, the stance drawn in training, per-stance bars (CCEV3 Ruling 1)

**Labels (0 tokens), beside B.5's stance column and the alive bars:**
- **Main:** "[P-EW3] 'only fades': no move and no noise; each hypothesis relaxes toward the pull's centre at the learned rate softplus(r_z) (≥ r_min); at floor 0 this is a learned fade, not the identity; a long absence leaves N copies of the centre at uniform weights; the weights only fade; nothing is added."
- **J-ps·sm (its own column; corrects CCEV3's "holds exactly"):** "[P-EW3·sm] 'only fades': at floor 0 every hypothesis is held exactly (a = c = 1); the weights still fade toward uniform at the learned rate softplus(r_ω) (≥ r_min); so after a long absence she keeps every hypothesis but not which one was favoured; at floor > 0 every hypothesis relaxes toward the pull's centre by e^{−r_min D_clock}; nothing is added." CCEV3 wrote that "only fades" at floor 0 "holds exactly" under J-ps·sm. That is true of the cloud, not of the weights, whose fade ω is learned and kept in J-ps·sm's line (1).

**The stance drawn in training (CCEV3 Fact 3).**
- r_z (main) and r_ω (both settings) serve both stances. If training ran one stance only, the other stance's rates would be inherited from it.
- **Repair:** on synthetic gaps, the stance is drawn per stream per gap, ½ each, by a keyed draw (site `ps.stance`), and passed as `sch.held` [B]. It is applied to Z and ℓ together (one stance per stream, `rows.one_stance_per_stream`). Real gaps between recordings in a chained life are drawn the same way.
- **This draws both levels as training data; it chooses no level.** Live, the operator's row sets the stance per stream, settable live, with no default. Label: "both stances were seen in training at ½ each; the share is engineering, not a level of `own.time`".
- Under J-ps·sm the drawn bit also selects the tick plan's form (n substeps under "moves"; one floor-only tick under "only fades"), so the tick plan is built after the stance draw, on the host.

**Per-stance alive bars (printed, never read by a row or a level).**
- Every bar of §10.2 is printed three ways: on real frames with no recent gap, after gaps under "moves", after gaps under "only fades".
- **Exclusion window (pre-registered):** the spread and distinct-ancestor bars exclude the first 50 frames after a gap longer than 1/softplus(r_z) (main) or with D_eff > τ̂_∅ (J-ps·sm, "moves"). The excluded frames are printed apart, as "re-identification frames", with the spread they show.
- A bar that fails only under one stance prints "fails under <stance>"; it cuts nothing.

---

## 6. Every objection from the EV critics against EV3, with its repair and where it sits

| # | Objection (critic, id) | Repair in EW3 | Where |
|---|---|---|---|
| 1 | **Ścibior and Wood carries over to soft resampling only with the whole q stop-gradiented; unbiased for Ẑ, biased for log Ẑ; EV3's "unchecked form" label wrong (CCEV1 EV3-m1)** | arm (1·sg) displayed (+2 content, +3 label); **P-SG proved** (conditional independence of E[Ẑ \| F_t] from q_t); labels scoped; `ps.sg_grad_unbiased` with two negative controls and a scope check | (1·sg); §2 |
| 2 | **J-ps·sm written on EU4's exponential share with τ_lo = 0.1 s while claiming EV2's schedule (CCEV1 EV3-m2; CCEV2 EV3-T1 and W-16; CCEV3 obj. 3)** | (2·sm), (2·smh) on a_t = 1 − Δ^f/τ, τ ∈ [0.125, 100] s, at equal count; EV2's tick plan per particle row; one `sm.Step` object with the drive passed in; P-C re-proved | displays; §1.1, §1.3; §16 S-1 to S-9 |
| 3 | The exact cell is a flag, not a parameter value (ω < 1 for finite r_ω) (CCEV1 EV3-m3) | **`ps.exact_cell`**: one flag setting β_r = 1, bypassing ω's fade, c = ∞, keep off | nest table; §10.1 |
| 4 | P-C (iii) should cite EV2's H3 and F; the spread after an absence has a number (CCEV1 EV3-m4) | tanh: spread ≤ √(8.39 τ_∅/D_eff) (F per pair); hardtanh: distinct limits only on a flat (H3); **new: floor > 0 collapses the hardtanh resting set, so spread survives only at floor 0** | §1.3 (iii) |
| 5 | The gradient's variance after the carried mass (CCEV2 EV3-T2) | `ps.logmass` (median, 1 % quantile) and `ps.logmass_grad_share` beside `ps.grad_snr` | §3 |
| 6 | `sg` at full scale priced +12.6, not +2.16 (CCEV2 EV3-T3) | kept beside, under the lineage rule; the gate cell (2.52) is now the sg-on-q form | §11 |
| 7 | **The provenance guard admits another stream's or time's recorded frame (CCEV3 obj. 2, closest to serious)** | tag (seed, stream, interaction, real frame, seat, site); both seats checked against the step's own key; substitutions only in named cells on non-ps or synthetic data; `iter.synthetic` for 0b tests; five negative controls | §4 |
| 8 | "Only fades" at floor 0 is a learned fade; a long absence collapses the cloud; which stance fitted r_z (CCEV3 Ruling 1, Facts 1–3) | the collapse label; the stance drawn ½ per stream per gap in training (`sch.held`, keyed); bars per stance with a pre-registered exclusion window | §5 |
| 9 | J-ps·sm needs its own column: (on, 0) ≡ (off, 0) per particle; "only fades" at floor 0; inherited flow (CCEV3 obj. 3) | **[P-EW3·sm] column** (§12.2), with one correction: at floor 0 "only fades" holds the cloud exactly but the weights still fade at a learned rate | §5; §12.2 |
| 10 | Erasing or overlaying under `ot` (CCEV3 obj. 4) | label "under `ot` hypotheses are averaged, not copied; neither form is a reading of erasing or overlaying" | `ot` display; §12.1 |
| 11 | `ps.resample` on EV1's never-list while EV3 put `ot` under Rule A (CCEV3 §3.1; CCEV2 W-28) | split: `ps.resample ∈ {soft, ot}` (Rule A, reported) and `ps.grad ∈ {full, sg}` (never by loss) | §2; §16 V-15 |
| 12 | `sm.Step` must be one object shared with J-sm; the drive as an argument (CCEV2 W-16) | asked of EW2 in exactly that form, with keyword-only durations | §16 S-1, S-2 |
| 13 | The tick plan, not compaction, for sequential time (CCEV2 W-11) | J-ps·sm runs EV2's per-stream tick plan, repeated over particle rows; sequential length EV2's (≈ 1,246 mean) | §1.1; §11 |
| 14 | A substep count from a parameter snapshot (CCEV2 W-10) | the `sched` snapshot kind with J-ps·sm's own expression τ(E_φ(x_∅)); **new finding: the absent input's log(1 + D) column must be 0 on substeps**, else τ_∅ varies per gap | §1.2; §16 V-17 |
| 15 | An exact identity tick (CCEV2 W-12) | W-12's exact form in the step; `where(sch.pad, ·)` on (Z, ℓ) because the weights' log-softmax is not bit-exact at a pad | §1.1; §9.3 |
| 16 | Fixed-order parameter gradients in the reverse kernel (CCEV2 W-13) | at [B·N] = 1,024 rows the full-length adjoint would be ≈ 6.8 GB, so J-ps·sm books the unfused footing; if fused, the GEMMs run per 64-tick segment in a fixed segment order (≈ 0.5 GB) | §11; §16 S-7 |
| 17 | Gram σ_max on the host (CCEV2 W-14) | J-ps·sm's Ũ, Ṽ use EW2's host Gram form, read in the same once-per-step host read as τ̂_∅ | where-list; §16 S-4 |
| 18 | Length-scaled tolerances (CCEV2 W-15) | `ps.tick_fade_equal` and `sm.kernel_vs_loop` per particle against an fp64 loop at K·c·u(1 + \|z\|) | §1.3 (iv); §9.3 |
| 19 | `requires_cells` and the block are stale in v10.7 (CCEV2 W-22, W-23) | {C1, C2, C6}; lean 38.79; `sg` +12.6 beside; J-ps·sm cell re-priced ≈ 3.6 beside | §10.3; §11 |
| 20 | `max_delay = 0` allowed (CCEV2 W-26) | her frame reaches the read on its own frame (lag 0); declared **0** if v10.8 adopts W-26's definition, else EU5's 1; the window is max_delay + 20 either way | §16 V-18 |
| 21 | `gap_form` per component (CCEV2 W-27) | main: Z and ℓ `substep`; J-ps·sm: Z and ℓ `own_line(n)` with `plan = per_stream_ticks` (P-E makes ℓ's ticks exact) | §16 V-6 |
| 22 | One stance per stream (CCEV3 §3.2, for every join) | Z and ℓ under one `sch.held` bit per stream | §5; §16 V-19 |
| 23 | Silent sub-cells print "not stated" (CCEV3 T-items for v10.8) | every sub-cell of both columns filled; none silent | §12 |


---

## 7. Propositions, in one place (derivations; private shape checks are not evidence)

- **P-A (FIVO cell with the carried mass):** unchanged from EV3 §1. At `ps.exact_cell`, Ẑ_T is unbiased for p(x_{1:T}) at every α ∈ (0, 1], and −L_G = log Ẑ_T is the FIVO objective. M_t ∈ (0, 1/α].
- **P-B (main: the cloud stays in [−1, 1]^d):** unchanged (the noise enters the GRU's input; a GRU's output is a convex combination of its state and a tanh).
- **P-C (J-ps·sm: unit ball; non-expansive; the absence by F, H1–H3, floor):** re-proved on the forward-Euler share (§1.3).
- **P-D (no evidence invented over an absence):** unchanged, and it holds per tick under the tick plan: k = 0 and ρ = 0 on every substep tick, so the weights only fade and nothing is copied.
- **P-E (new; the weights over the tick plan):** equal in exact arithmetic to the one-row fade at the same D_clock (§1.3 (iv)).
- **P-SG (new; the sg-on-q arm):** unbiased for ∇E[Ẑ] at every α at the exact cell; biased for ∇E[log Ẑ] (§2).

---

## 8. What a carried distribution adds (carried from EV3; predictions, not results)

1. A joint, multimodal forecast of both people: not specific (C6 tests it).
2. **Resolution without travel:** a frame that favours one branch moves the weights in that frame; a mixture head on one state must move the state. **Specific.**
3. Certainty as dispersion of whole hypotheses, each with its own history.
4. Partial observation natively (a missing channel gives zero evidence through k).
5. **Across a gap, re-identification instead of drift.** Main "moves": a learned spread in D_flow while the weights fade. J-ps·sm: no spread is added; under hardtanh at floor 0, spread along a resting flat can survive. **Specific.** Under "only fades" on the main line a long absence loses it (the collapse label); under J-ps·sm "only fades" at floor 0 keeps every hypothesis but forgets their weights.
6. What it cannot add: at most N = 16 branches; tempered weights off the exact cell; weight collapse is the main risk.

**Decisive ablations, written before any run:** C2 (moment-collapse at every resampling frame), C6 (a GRU with a 16-component mixture read at equal state). (P1) main beats both on L_mix at equal state, most where components disagree and in the first 3 s after a gap; (P2) the gap to C2 is smaller on L_pred; (P3) pre-resampling ESS/N falls after a resolving frame more than C6's mixture entropy does. **If P1 fails against C6, the carried population adds nothing at these sizes; if against C2, the carried shape adds nothing.** For J-ps·sm: (P4) under hardtanh at floor 0, `sm.fix_dim`'s distinct-limit share per cloud is > 0 on validation gaps, and where it is, L_mix in the first 3 s after the gap is lower than under tanh. If it is 0, the resting-set argument for running J-ps·sm has no support on these data.

---

## 9. Implementable directly

### 9.1 Forward pass (`Family.step` on v10.8; main and both arms; 30 lines from `def` to `return`)

```python
def ps_step(inp, sch, st, W, cfg):                        # B streams, N particles, d = 64
    Z, l = st.Z, st.l                                      # [B,N,d] in [-1,1]^d; [B,N] normalised log-weights
    W.prov.check(inp.tag, sch.key)                         # her seat == (stream, interaction, real frame, seat o); his likewise
    x, k = inp.x, inp.valid * inp.k4_write                 # [B,2,d_x] (via R under strong); k = 0 on gap rows
    clk, dfl = W.own_time.clock(inp), W.own_time.flow(inp) # [B,1] each, host-formed: fades / moves
    e = W.E(torch.cat([x.flatten(1), torch.log1p(dfl)], -1))   # [B,128], once per frame, shared by all particles
    mg, lvg = W.G(Z)                                       # [B,N,2,d_r]; log-variance clamped to [-6, 6]
    ll = (k[:, None] * gauss_logpdf(readings(x)[:, None], mg, lvg)).sum(-1)   # [B,N,2]
    lg = torch.logsumexp(l + ll.sum(-1), 1)                # [B]: L_G's predictive term (untempered)
    u = inp.keep_n[:, None] * (W.beta * ll).sum(-1)        # [B,N] tempered evidence x keep multiplicity
    om = W.fade(clk, W.r_om, cfg)                          # [B,1]; 1 exactly under ps.exact_cell
    lam = log_softmax(om * l + (u - u.mean(1, keepdim=True)).clamp(-W.c, W.c), 1)   # line (1): lambda_t
    q = W.alpha * lam.exp() + (1 - W.alpha) / W.N          # [B,N] soft law, every stream
    qc = q.detach() if cfg.ps_grad == 'sg' else q          # arm (1.sg): the whole proposal stop-gradiented
    A = hard.categorical(q, inp.key_u, site='ps.anc')     # [B,N] inverse CDF on keys by real frame
    lc = lam.gather(1, A) - torch.log(qc.gather(1, A))     # [B,N] corrected, unnormalised log-weights
    rs = sch.resample[:, None]                             # [B,1] per-stream bit: real ticks only
    lm = rs[:, 0] * (torch.logsumexp(lc, 1) - math.log(W.N))   # [B] carried log-mass (ps.logmass)
    l = torch.where(rs, log_softmax(lc, 1), lam)           # line (1): ell_t
    Zp = Z.gather(1, torch.where(rs, A, W.idx)[..., None].expand_as(Z))   # [B,N,d] ancestors
    w0 = torch.tanh(W.w0t) * float(cfg.pull_on)            # [d]; 0 at pull off
    ga = W.fade(clk[..., None], W.r_z, cfg)                # [B,1,d] relaxation (clock; floor-clamped)
    zf, ef = Zp.flatten(0, 1), e.repeat_interleave(W.N, 0) # [B*N,d], [B*N,128]
    s = W.s(torch.cat([zf, ef], -1)).clamp(math.log(1e-4), 0.)   # [B*N,d] log-variance, bounded
    g = W.gru(torch.cat([ef, (0.5 * s).exp() * inp.eps.flatten(0, 1)], -1), zf).view_as(Zp)  # noise inside
    g = torch.where(sch.held[:, None, None], Zp, g)        # 'only fades', per stream (drawn in training)
    Z = w0 + ga * (g - w0)                                 # line (2): stays in [-1,1]^d (P-B)
    mu, var, comp = W.read_mixture(Z, l, sch.horizons)     # line (3) on [B*N] rows
    aux = dict(comp=comp, lg=lg + lm, logmass=lm, ess_pre=1 / lam.exp().pow(2).sum(1), anc=A, rs=rs)
    return StepOut(None, mu, var, aux), st.replace(Z=Z, l=l)   # cd_her = None: acts refused
```

- `W.fade(Δ, r, cfg)` = exp(−Δ·softplus(r).clamp_min(r_min)), returning 1 under `ps.exact_cell` for ω.
- `sch.held` is the stance bit on gap rows (the operator's row live; the keyed ½ draw in training); `False` on ordinary frames.
- Pad frames are skipped by the harness on the main line (one absence row; keys by real frame).

### 9.2 J-ps·sm: the chunk on the tick plan (`run_chunk`, `gap_form = own_line(n)`, `plan = per_stream_ticks`; 21 lines)

```python
def psm_chunk(inp, pl, st, W, cfg):                       # pl: host tick plan per stream [B,K]: kind, df, dc, frame
    Z, l = st.Z, st.l                                      # [B,N,d] in the unit ball; [B,N]
    ub, vb = W.sm.normalised()                             # [M,d] each; Gram sigma_max on host, once per step
    e_abs = W.E(inp.x_abs0)                                # [128]: absent row, log1p column 0 (one vector/model)
    zb = W.w0_ball * float(cfg.pull_on)                    # [d]
    outs = []
    for t in range(pl.K):                                  # lockstep over ticks; each tick real, substep or pad
        real = pl.kind[:, t] == REAL                       # [B] schedule-tagged
        lam, Anc, l_new, lm, e, eps = ps_weigh(inp, pl, t, Z, l, W, cfg)   # lines (1)/(1.sg) as 9.1, on real ticks
        e = torch.where(real[:, None], e, e_abs)           # [B,128]; substeps read the absent input
        eps = eps * real[:, None, None]                    # [B,N,d]; substeps and pads: no noise, no draw
        Zp = Z.gather(1, Anc[..., None].expand_as(Z))      # identity ancestors off resampling ticks
        C = W.sm.drive(torch.cat([e.repeat_interleave(W.N, 0), (0.5 * W.s(e)).exp().repeat_interleave(W.N, 0) * eps.flatten(0, 1)], -1))
        tau = W.sm.tau(e).repeat_interleave(W.N, 0)        # [B*N]; in [0.125, 100] s
        dfl = torch.where(sch_held(pl, t), 0., pl.df[:, t]).repeat_interleave(W.N, 0)   # 'only fades': no flow
        Zn = W.sm.step(Zp.flatten(0, 1), C=C, tau=tau, dt_flow=dfl, dt_clock=pl.dc[:, t].repeat_interleave(W.N, 0),
                       zb=zb, r_min=cfg.r_min).view_as(Z)  # (2.sm): c(a z + (1-a)T) + (1-c) zb; exact at pads
        pad = (pl.kind[:, t] == PAD)[:, None]
        Z, l = torch.where(pad[..., None], Z, Zn), torch.where(pad, l, l_new)   # exact identity tick
        outs.append((t, real, Z, l, lm))                   # the read (line (3)) gathers real ticks only
    return read_real_ticks(outs, W, pl), st.replace(Z=Z, l=l)
```

- On a substep tick `ps_weigh` sees k = 0 and ρ = 0, so l_new = log softmax(ω l) and Anc = identity (P-D, P-E).
- The read (line (3)) and the mixture score are applied after the scan on the gathered real ticks, in particle micro-batches of 4 (two-pass exact gradient), as main.

### 9.3 Determinism and conformance
- Every conformance test runs under `det_mode()` with a same-key control run. Bit-equality claims only there.
- `iter.pad_identity` per tick on (Z, ℓ), bit for bit (W-12's form and `where(sch.pad, ·)`).
- `ps.where_per_stream`: a batch with one stream on a gap gives the other streams' values bit-equal to a batch with no gap.
- `nest.ps_sg_forward_equal`: the sg arm's forward bit-equal to main's.
- `ps.tick_fade_equal`: ℓ after a tick plan against the one-row fade at the same D_clock, within K·c·u(1 + |ℓ|) against an fp64 loop (W-15).
- `sm.step_shared`: J-ps·sm's step is EW2's class (`is`-identical import); `psm.ball` (P-C (i), synthetic) and `psm.lip` (P-C (ii)); `nest.psm_jsm` (N = 1, noise off, equals EW2's J-sm on the same plan, within W-15's tolerance).
- `guard.ps_provenance_keyed` with its five controls (§4).

### 9.4 Training
- **Batching:** B = 64 streams × N = 16 particles, chunks of L = 600 frames (60 s), the state carried and detached across chunks, reset only at a life's birth. J-ps·sm: the same, on the tick plan.
- **Loss (§10):** L_G (with the carried mass) and the weights inside the scan; the decoder, L_pred and L_mix after it, in particle micro-batches of 4 with the two-pass exact mixture gradient.
- **Initialisation (pre-registered):** GRU and E at defaults; s₀ and s_φ's bias at log 0.1²; softplus(b_r) = 1; r_ω and r_z at a 60-s time constant; w̃₀ = 0. J-ps·sm: EV2's initialisation for Ũ, Ṽ, W, b, w_τ, b_τ (taken as EW2 files it); Π's z-columns at ×10 their default scale (EV2's reason: ‖z‖ is small at birth).
- **Optimiser:** the host's AdamW with `GroupSpec`: E, GRU, s, G (and J-ps·sm's population) at the base rate; w̃₀, s₀, b_r, r at 0.1×; gradient clip 1.0.
- **Curriculum:** single interactions for the first 15 %, as EQ6. **The stance draw (§5) runs from the first chained life on.**

---

## 10. Training data and objective

### 10.1 Data and loss
- **Data:** the Seamless Interaction **train** split, both people's 65 cleaned features and validity per 100-ms window (training/data/README.md and loader.py, shapes only; no data opened), after the one offline input stage (V1, V2.pk-d, Q′), and under `strong` the fp32 readings cache through R. Lives chained by the host's iterator; gaps follow the synthetic gap law (label: "shape in Δt set by construction; only the carry is scored"); the stance on each gap drawn ½ per stream (§5). Selection on `eval_disjoint` dev; tests on `eval_disjoint` test and `v3_split` test. Each seat is "her" in turn. **Label:** on Seamless her frames are a recorded person's.
- **Objective:** **L = L_pred + λ_mix·L_mix + λ_G·L_G + β_VIB·L_VIB**, unchanged from EV3.
  - L_pred: the host's masked Gaussian NLL of both people's features at the host's horizons, on the moment-matched read.
  - L_mix: the joint mixture NLL of both people's observed features, −log Σ_n e^{ℓⁿ_t} Π_{r,f} 𝒩(y^r_{t+τ,f}; μ^{r,n}_{t,f}(τ), σ^{2 r,n}_{t,f}(τ)), masked per coordinate.
  - L_G = − Σ_t [ log Σ_n W^n_{t−1} g^n_t + ρ_t ( logsumexp_n(λ^{A^n_t}_t − log q^{A^n_t}_t) − log N ) ], with the carried log-mass (and log sg(q) under `ps.grad = sg`). On J-ps·sm it sums over real ticks only.
  - L_VIB: the host's term, per particle.
  - λ_mix, λ_G ∈ {0.3, 1, 3} by the gate rule; λ_mix = 0 a Rule-A cell judged on held-out L_pred.
- **Why this makes her state carry what the Principles ask:** the only way to lower L_mix and L_G is to hold, as weighted hypotheses, what both people's next seconds can be. So the state comes to carry her uncertainty about the shared near future as a learned, unnamed belief (Principles 1, 2). His frames enter only through her body map (Principle 3, `strong`). Every term is a likelihood of both people's records, minimised by calibration and never by more or fewer of his expressions (Principle 6: no term rewards his expressions).
- **What learns:** E_φ, GRU_φ, s_φ, G_ψ, b_r, r_ω, r_z, w̃₀, s₀, Π, VIB, D_θ (J-ps·sm: Ũ, Ṽ, W, b, w_τ, b_τ in place of GRU_φ and r_z). R never learns. c, α, k_r, N, ε (OT), M, n_cap, the stance share, the exclusion window and the micro-batch are engineering.

### 10.2 Alive bars (pre-registered; printed per stance, §5; a failing bar prints and the run continues; read by nothing else)

| Bar | Threshold | Why |
|---|---|---|
| ESS/N on λ before resampling, median over dev frames | [0.1, 0.9] | neither collapsed nor flat |
| `ps.distinct_anc` (distinct ancestors among slots with corrected weight > 1/(4N)), median over resampling frames | ≥ 3 at N = 16 | fails on a collapsed cloud |
| spread among distinct-ancestor particles (mean pairwise distance) | > 10⁻² after warm-up, outside the exclusion window | copies differing only by noise are not counted |
| weights move: median KL(λ_t ‖ uniform) | > 0.01 nats | evidence is used |
| `ps.anc` flip share | > 0 | resampling is exercised |
| J-ps·sm, hardtanh: `sm.clip_share` per particle | printed only | a dead-unit share can weaken the arm for a reason unrelated to its resting set (CCEV2 EV2-T3) |

**Lineage rule** (by a measured quantity, never by loss): `ps.lineage_depth` at lags 50 and 600 and `ps.grad_snr` per parameter group are logged at the gate. If the median distinct-ancestor count at lag 50 is 1, the `sg` cell is printed beside main at full-run scale (+12.6 data-centre GPU-h, a sensitivity outside the lean sum).

### 10.3 Baselines and decisive comparisons (equal state: 1,040 numbers carried across a gap, via `sets.equal_state`)
- **C1** mean only (N = 1, d = 1,039); **C2** moment-collapse (decisive); **C6** mixture head (decisive); C3 Kalman fast weights at 1,040; C4 EQ6 at equal state (borrowed if in the set); C5 ensemble (β ≡ 0).
- **Arms:** `ps.resample ∈ {soft, ot}` and λ_mix = 0 under Rule A on held-out L_pred (reported, never pooled, never chosen by the operator); SIS (ρ ≡ 0); `ps.exact_cell`; **`ps.grad = sg`** (never by loss; §2).
- **J-ps·sm:** a priced gate cell beside main (tanh); the hardtanh cell beside it if a set books it. Reported, never chosen by loss.
- **`requires_cells` = {C1, C2, C6}:** a result without them is not reported. J-ps·sm's cell additionally requires EW2's J-sm gate cell in the same set (the N = 1 corner), or it prints "J-sm not in this set".

---

## 11. Shapes, parameters, cost, memory and price per card

**Parameters** (strong; d = 64, N = 16, d_x = 196 + 1, d_r = 49 per seat):

| Item | Count |
|---|---|
| E_φ (197 → 128) | 25,344 |
| GRU_φ (192 → 64) | 49,536 |
| s_φ (192 → 64) | 12,352 |
| G_ψ (64 → 128 → 2 × 49 × 2) | 33,604 |
| w̃₀, s₀, r_z, r_ω, b_r | 194 |
| **EW3's own (main)** | **≈ 0.121 M** |
| host's Π, VIB, D_θ, B(τ) | ≈ 0.70 M |
| **Total (main)** | **≈ 0.82 M** |
| J-ps·sm instead of GRU_φ and r_z: Ũ, Ṽ (2 × 1,024 × 64 = 131,072), W (1,024 × 192 = 196,608), b (1,024), w_τ, b_τ (129); s_φ (128 → 64: 8,256) | own ≈ 0.40 M; total ≈ 1.10 M |

- **State per stream:** Z (16 × 64) and ℓ (16): **1,040 fp32 numbers (4.2 KB)**, all carried across chunks and gaps, in every setting.
- **Cost per frame, live, B = 1:** main ≈ 1.6 M MAC before the read, **the read 16–32 M**: ≈ 17–34 M MAC. J-ps·sm ≈ 5.8 M before the read on a real frame, plus ≈ 2.1 M per substep tick (Ũz and Ṽᵀp for 16 particles; the absent drive is one constant vector). Under 0.4 GMAC/s at 10 Hz in every setting.
- **Training memory** (B = 64, L = 600; from shapes, not measured; `mem.reserved` decides):
  - main ≈ 9–14 GiB allocated, ≥ 8 GiB headroom on a 24-GB card with a display (EV3's).
  - **J-ps·sm on the tick plan (re-derived):** z per tick saved, [1,024, 64] fp32 × K ≤ 1,624 ≈ 0.42 GB; p recomputed in the backward. **The drive is formed per real tick inside the scan, not precomputed** (precomputing [B·N, 601, 1,024] fp32 would take ≈ 2.5 GB). Unfused autograd with checkpoint segments of 50 ticks: ≈ 0.4 GB live per segment. **≈ +2.5 GiB over main, ≥ 5.5 GiB headroom.** Pass (rule ≥ 1.8 GiB with a display).
  - **Why not EV2's fused reverse kernel as filed (W-13):** its per-tick adjoint δ_t [rows, K, M] is ≈ 425 MB at 64 rows; at 1,024 particle rows it is ≈ 6.8 GB, and p_t as much again. If fused, the parameter-gradient GEMMs run per 64-tick segment in a fixed segment order (≈ 0.5 GB). The unfused loop is the booked footing.

**Blocks (data-centre GPU-h, central; A100-80G class; net of phase 0b unless stated):**

| Block | N = 16 |
|---|---|
| phase 0b `ps` group (U-tests, `ps.mass_unbiased` with its control, `ps.where_per_stream`, **`ps.sg_grad_unbiased`, `guard.ps_provenance_keyed`, `ps.tick_fade_equal`**) | **0.47** (EV3 0.45; +0.02) |
| gate: main / C1 / C2 / C6 / C5 / SIS / `ot` / **`sg` (on q)** / exact cell / λ_mix = 0 | 2.52 / 1.75 / 2.52 / 2.52 / 2.52 / 2.33 / 2.80 / 2.52 / 2.52 / 2.52 |
| C3 Kalman fast weights at equal state; C4 EQ6 resized (0 if borrowed) | 1.00; 0.67 |
| main, 1 seed | 12.60 |
| **lean net of phase 0b** | **38.79** (unchanged) |
| lean incl. phase 0b | 39.26 |
| *beside, not in the sum:* **J-ps·sm gate cell on the tick plan** (re-priced: launch share ×1,246/600 on L .20, compute ×1.26 on the rest; 2.52 × 1.42) | **≈ 3.6** (range 3.2–4.3) |
| *beside:* J-ps·sm hardtanh cell, if a set books it | ≈ 3.6 |
| *beside:* `sg` at full scale if the lineage rule fires | +12.6 |
| *beside:* N = 8 footing (priced only) | ≈ 25.0 |

- **κ̂ (CCEQ2's one footing):** lean (L .20, T .25, D .55) **1.02 / 1.42** → **39.6 h (1.65 days) on a 4090, 55.1 h (2.30 days) on a 3090**; at the record's κ 1.3 / 1.6 / 2.0: 50.4 / 62.1 / 77.6 h.
- **J-ps·sm cell** (my shares on the tick plan: L .35, D .45, T .20): **≈ 1.00 / 1.36 → ≈ 3.6 h on a 4090, ≈ 4.9 h on a 3090**; at κ 1.6, ≈ 0.24 home days. (CCEV2's 0.99 / 1.35 on L .3 was for EU4's step without the tick plan.)
- **For scale only (no set proposed):** base 184.10 + 38.79 = 222.89 data-centre GPU-h = 12.07 / 14.86 / 18.58 home days at κ 1.3 / 1.6 / 2.0; + J-ps·sm cell 226.5 (12.27 / 15.10 / 18.87).
- **Launch-boundness:** the ancestor draw makes the scan non-associative; CUDA graphs over a 5-frame block (main) and over a tick segment (J-ps·sm) are timed in phase 0a (`perf.block_profile`), never assumed. The tick plan for batch k + 1 is built on the host after optimiser step k (it reads τ̂_∅ and the stance draw); its CPU time is inside `perf.block_profile`.

---

## 12. Settings rows (placement facts only; every level open; no default labelled chosen)

### 12.1 The [P-EW3] column, main line (for v10.8's B.10)

| Switch or row | Place in EW3 main | Levels (none chosen, none default) |
|---|---|---|
| **Principle 3** | `strong` live (D19 in EN2's form); his frames reach the state only through R, in the weights and in the move; targets from full features. `complete` = `strong` for the state; it still changes his target space (printed, never as zero); booked, labelled broader, unranked | the record's |
| **D171** | nothing bounds mirroring; the clip bounds evidence per frame and the box bounds hypotheses; neither bounds an output | — |
| **K4, readings, shares** | evidence masks from `k4_write`; targets from full features; (0.4, 0.2, 0.4), word clause at factor 1, (iii)'s two labelled forms, as served | the record's |
| K4b, K9/Q36, `send_snippets`, habit exponents | no place | — |
| **Singular evening, `keep_singular`, keep criterion** | n_t multiplies the evidence. `off` and `learned` representable. Dilute levels separable only where the clip does not bind; where the printed bite exceeds 0.5 at a level, "n.s. at this level (clip binds)". `keep_singular` n.r.; `keep.decay`, `keep_vs_floor` n.r. | the record's |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | n.s., not drawn (soft and `ot` alike; `ot` averages, soft copies; neither is a reading of either). `cause_birth`: no place. `write_depth`: no place | — |
| **`omission.stings`** | a hypothesis that forecast a change of his that did not come loses weight by construction: n.s., his and hers alike; never pooled | — |
| **`own.time`: absence clock** | the clock reaches ω and γ; D_flow reaches the GRU's input; stopped ⇒ nothing changes | {raw; warped; stopped} |
| **`own.time`: absence flow** | both representable; one stance per stream for Z and ℓ. "moves": the learned move on the absence row, spread learned in D_flow. "only fades": **the collapse label (§5)**. Both drawn ½ in training; the share is engineering | {moves; only fades}, settable live, no default |
| `gap_replay`, `gap_grad` | no place | — |
| **`ache.ages`** | no place (no deficit, no age stored) | — |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | a drain sets Z to keyed draws from the population cloud and ℓ to uniform, whatever the pull. `drain_scope` his part: n.r. (each hypothesis is joint). `partner_maps` drawn only if `iter.partner_changes` > 0 | the record's |
| **The permanence floor** | r_min clamps softplus(r_z) and softplus(r_ω) | {none; 1/week; 1/day; 1/hour} |
| **The prior pull on means** | W̄₀ ∈ {w₀; 0}; birth at the population cloud at either pull. "On the weights and on the cloud's spread, pull on and off coincide; only the cloud's centre follows the pull." (pull off, floor > 0) relaxes toward 0, "toward holding nothing". Every cell definable | the joint row's cells |
| **ϑ_N** | no site (no acts, no body variables) | — |
| **`seek.forecast`, L27** | no act path (`acts_forms = ∅`, `cd_her = None`); routes §13; the inherited-association label; the keyed provenance guard. L27: no place | — |
| `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, `protest.valued`, `disclose.valued`, `attn.feeds`, guests' templates | no place; `detach`: nothing releases | — |
| `send_snippets`, `mourn.drains`' levels, any switch not named above | as above, or "not stated" printed (never silent) | — |

### 12.2 The [P-EW3·sm] column, J-ps·sm (its own; CCEV3 obj. 3)

| Switch or row | Place in J-ps·sm | Levels |
|---|---|---|
| **Principle 3, D171, K4** | as main; P-C bounds each particle's step, not any output | the record's |
| **Singular evening, keep** | as main (line (1) shared) | the record's |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | n.s., not drawn; no place; no place | — |
| **`omission.stings`** | n.s., as main | — |
| **`own.time`: absence clock** | the clock reaches ω and c_t; D_flow reaches a_t through the tick plan; stopped ⇒ nothing changes | {raw; warped; stopped} |
| **`own.time`: absence flow** | both representable; one stance per stream. **"moves":** EV2's absent flow per particle, no noise, no evidence; tanh: spread ≤ √(8.39 τ_∅/D) (F); hardtanh at floor 0: projections on a resting flat where one exists (H2, H3). **"only fades":** at floor 0 the cloud is held exactly and **the weights still fade at the learned rate** (she keeps every hypothesis but not which was favoured); at floor > 0 every hypothesis relaxes toward the pull's centre. Label: "the flow's absence behaviour is inherited from synthetic gaps (EV2's inherited-flow label, per particle)" | {moves; only fades}, settable live, no default |
| **The permanence floor** | c_t = e^{−r_min Δ} on z (the only fade on z) and ω's clamp. **Any floor > 0 collapses a hardtanh resting set to one point** (§1.3 (iii)) | {none; 1/week; 1/day; 1/hour} |
| **The prior pull on means** | W̄₀ enters only through (1 − c_t). **(on, 0) ≡ (off, 0): n.s., drawn once** (EV2's fact, per particle; the weights never read the pull). With a floor, where a long absence leaves the cloud depends on the pull (EV2's (moves, > 0) cell, per particle) | the joint row's cells |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | a drain sets Z to keyed draws from the ball-form population cloud and ℓ to uniform, whatever the pull; his part n.r. | the record's |
| **`ache.ages`, ϑ_N** | no place; no site | — |
| **`seek.forecast`, L27** | as main (O13-, the keyed guard, the inherited-association label); the flow adds no route. L27: no place | — |
| No-place list | no place; nothing releases | — |
| `sm.act` | EV2's arm, run as EW2 files it; not a switch | — |

**Not switches** (labelled so): N, d, α, k_r, c, ε (OT), M, n_cap, the clamps, the micro-batch, the stance share in training, the exclusion window, initialisations and the alive bars are engineering. `ps.resample` (Rule A), `ps.grad` (never by loss), `ps.exact_cell` and J-ps·sm are reported arms or settings. λ_mix = 0 is a Rule-A cell.

---

## 13. `seek.forecast`: routes (prefix O13-; J-ps·sm adds none)

**Guards:**
- `guard.ps_no_act`: no act is generated, scored or chosen; `cd_her = None`. Lineage: no act head is trained or run on any ps checkpoint. `guard.eval_unread`.
- **`guard.ps_input_provenance`, keyed (§4):** every input row's tag must match the step's own (stream, interaction, real frame) and the seat's role, on both seats; five negative controls.
- `guard.ps_realised_only`: O13-2 conditions only on her recorded values at the recorded frame.

Every route carries "encodes no act path; broader than `seek.forecast = off`; not the record's direct-effect form; a guard, not a decision".

| Route | What it is | Status |
|---|---|---|
| O13-1 | the read after a substituted frame of hers | **not in the code; on `names.never`; never computed** |
| O13-2 | the mixture's conditional forecast of his features given her realised features | evaluation only, read by nothing; `guard.ps_realised_only` |
| O13-3 | the weights after a substituted frame of hers | **not in the code; on `names.never`; never computed** |
| O13-4 | G_ψ's his-seat components at the realised frames | evaluation only, read by nothing |
| O13-5 | the C2 and C6 contrasts on his targets | evaluation only, read by nothing |

**No route computes her forecast of him under a changed frame of hers.** O13-1 and O13-3 have no code path; the keyed guard makes a substitution impossible through this family's interface, including a frame of hers from another stream, interaction, time or seat; no comparison cell, bar or test feeds a substituted frame of hers to a ps checkpoint.

**Label (CCEU3, verbatim), beside `seek.forecast` and L27 on both columns:** "the cloud's moves and read hold the population's association of both persons' features with both persons' futures (inherited from recordings, read only by the forecast); no estimate of her effect on him is held; L27 has no place."

**Labels (context only):** "A hypothesis is a learned vector; no hypothesis, weight, ESS, ancestor count, log-mass or bimodality index is a named state, and none is reported as any emotion or situation." "O13-2 is the engine's own estimate of how his future co-varies with hers at her recorded values; it is not what S5 measures and never its judge."

---

## 14. Comparison with existing operations

| Operation | What EW3 can represent or learn that it cannot | What it can that EW3 cannot |
|---|---|---|
| **Softmax attention** | a read over N hypotheses whose logits are accumulated, faded evidence of each hypothesis's own past forecasts, and whose values are copied by evidence | addressing an unbounded past by content |
| **SSMs (S4, Mamba)** | a belief as a population with a mixture read and resolution by reweighting, where an SSM has one deterministic trajectory | parallel scans; long linear memory cheaply |
| **Linear attention, fast weights (DeltaNet, TTT, Titans)** | selection and copying of whole hypotheses instead of outer-product writes into one matrix | an associative memory of many keys |
| **Kalman fast weights (v10 C)** | a non-Gaussian, multimodal, correlated belief over a nonlinear state; at the linear-Gaussian exact cell with N → ∞ it tends to a Kalman filter | exact conjugate updates; no sampling variance |
| **Gated cells (LSTM, GRU)** | at N = 1 it is a stochastic GRU (C1); N > 1 adds weights, resampling and a mixture | N× cheaper |
| **MDN head on a GRU (C6; Bishop 1994)** | resolution by reweighting without moving the state; components with their own dynamics and histories | the same multimodal forecast at lower cost; no sampling variance |
| **Memory networks (NTM, DNC)** | slots addressed by evidence and rewritten by copying the fittest | long-term addressable storage |
| **PF-RNN (Ma et al. 2020); differentiable PFs** | the mixture read and score, FIVO with the carried mass, clocked fades on two durations, a box-bounded move, and **a stop-gradient form proved unbiased for ∇E[Ẑ] under soft resampling at every α (P-SG)** | — |
| **EV2's J-sm** | J-ps·sm is J-sm per particle plus the weights: uncertainty about where on the learned flow she is, with F bounding how much of that uncertainty an absence keeps under tanh | J-sm is 231 tokens shorter, needs no resampling, and runs a fused kernel at 64 rows |
| **EQ6; latent-cause lines (EH2); EV4's categories** | joint hypotheses over whole stretches, against factorised per-moment posteriors or explicit event timing | event alphabets, births, conjugate statistics |

**Is it a special case of an earlier line?** At N = 1 it is a stochastic GRU; J-ps·sm at N = 1 with the noise off is EV2's J-sm exactly. No earlier line in the record carries a weighted population of joint hypotheses.

---

## 15. Ingredients, and what was left out

**Ingredients** (cited to the X-files and through them to reports, as EV3 filed them):
- X1 S6 (replicas weighted by fit; In2, Report 32), with CI2's start-apart repair as the keyed birth spread.
- X3 A9 (a mixture read over branches; R103, R117, R118).
- X2 I6 (a filter over versions; Reports 38, 41).
- X1 U10 (memory carrying its uncertainty; Reports 23–30).
- X3 B7 (elapsed-time step and clocked decay; R79, R80, R122–R125).
- X3 B6 (forgetting in the variance only; R86, R87).
- For J-ps·sm: EV2's line (its sources in EU4 §1 and EV2 §11), whose linear corner is X3-A2.
- From the field: Gordon et al. 1993; Pitt and Shephard 1999; Maddison et al. 2017; Le et al. 2018; Naesseth et al. 2018; Karkus et al. 2018; Ma et al. 2020; Corenflos et al. 2021; Ścibior and Wood 2021; Bishop 1994 (as EV3 verified them).
- The host's R, read, keep multiplicity, `own.time` hook, tick plan and input stage.

**Left out, deliberately:** tempered inner samplers; learned resamplers (Zhu et al. 2020); births or growing N; acts, body variables, needs (so EV5's ladder rule on body-gradient share has no object here: no join in this file holds a body); ESS-triggered resampling; a proposal-ratio term; a learned diffusion over absences in J-ps·sm; the OU "only fades"; every named situation, behaviour and emotion category.

---

## 16. The interface needed (written in parallel)

### 16.1 From EW2's `sm.Step` (the module J-ps·sm imports)

| # | Item | Test |
|---|---|---|
| S-1 | **One class** `sm.Step` in engine/sm/step.py, owned by [P-EW2]; each family instantiates its own parameter copy; constructor (M, R, d_drive_in, d_tau_in, act ∈ {tanh, hardtanh}). J-ps·sm: (1,024, 64, 192, 128, `sm.act`) | `sm.module_of_record`; `sm.step_shared` |
| S-2 | **`step(z, *, C, tau, dt_flow, dt_clock, zb, r_min)`**, durations keyword-only, any leading batch shape ([B·N, R] here), the drive C passed in, computed in W-12's exact form c·(a z + (1 − a)T) + (1 − c)·zb with a = 1 − dt_flow/tau | `iter.pad_identity` per tick; `body.call_sites`-style arity lint extended to `sm.*` |
| S-3 | `drive(u)` = W u + η, and `tau(v)` = τ_lo(τ_hi/τ_lo)^{σ(w_τᵀv + b_τ)} with τ ∈ [0.125, 100] s, on inputs the caller supplies (J-sm: ξ; J-ps·sm: [e; σ(e)⊙ε] and e) | `psm.ball`; `psm.lip` |
| S-4 | Ũ, Ṽ normalised by σ_max from the R × R Gram matrix, eigendecomposed in fp64 on the host inside the once-per-step host read (W-14) | `num.sigma_exact_forms` |
| S-5 | **`tau_snapshot(v_abs)`**: τ at the caller's absent input, read on the host once per optimiser step, as `num.hard` kind `sched` with the snapshot declared and hashed into the step log (W-10). J-ps·sm's v_abs = E_φ(x_∅) with the log(1 + D) column 0 (§1.2); J-sm's is ξ = 0 | `sm.n_schedule_only` |
| S-6 | **`tick_plan(D_flow, D_clock, held, tau_hat, n_cap)`** per stream on the host: tick kind {real, sub, pad}, Δ^f and Δ per tick, each real frame's tick; J-ps·sm repeats a stream's plan over its N particle rows | `gap.own_line_equal` (per particle row) |
| S-7 | The reverse pass's parameter gradients in a fixed order (W-13), **with a segment length argument** so that J-ps·sm's [B·N] rows can accumulate per 64-tick segment in a fixed segment order; the unfused autograd loop as the booked fallback | `det.control_equal`; `sm.kernel_vs_loop` at W-15's tolerance |
| S-8 | `sm.clip_share` per row (hardtanh) | printed per particle |
| S-9 | n_cap 512 / 4,096; H = 0.8·n_cap·τ̂_∅; `sm.trunc_move`, `sm.horizon_hit`, `sm.fix_dim` callable on [B·N] rows | printed for the cloud (median over particles) |

**If EW2 files a different signature,** J-ps·sm follows EW2's text (the owner's file governs unconditionally, S-1's rule) and this file's call in §9.2 is restated to it at 0 display tokens. If EW2 files no step module, J-ps·sm is pending and configurable only after it is filed (v10.7-2's rule).

### 16.2 From v10.8 (EW1; [P-EW3] replaces [P-EV3])

| # | Item | Test |
|---|---|---|
| V-1 | `hard.categorical` (site `ps.anc`), forced flip the adjacent bin in CDF order | `num.hard_registered`; `hard.force` |
| V-2 | `iter.keyed_stream` by real frame: `ps.eps`, `ps.u`, `ps.vib`, **`ps.stance`**; substep and pad ticks take no draw | `iter.pad_identity`; `iter.key_chunk_invariant` |
| V-3, V-4 | `W.read_mixture`; `aux.horizons`; the two-pass exact gradient; `score` accepts `aux.lg` with the carried log-mass (and log sg(q) under the arm) | `ps.mix_two_pass_equal`; `ps.mass_unbiased` |
| V-5 | `sch.resample` [B] on real ticks only | `ps.no_resample_on_gap`; `ps.where_per_stream` |
| V-6 | `W.own_time(Δ, cfg, part)` with `.clock` and `.flow` accessors (W-9); **`gap_form` per component (W-27):** main Z, ℓ `substep`; J-ps·sm Z, ℓ `own_line(n)` with `plan = per_stream_ticks` (W-11) | `slot.conform.gap_fold`; `gap.own_line_equal`; `ps.tick_fade_equal` |
| V-7 | the acts-refused lattice: {source} on Z, ℓ; `acts_forms = ∅`, `cd_her = None`; lineage | `guard.leaf_pure_acts_refused`; `guard.ps_no_act` |
| V-8 | `sets.equal_state` = 1,040; `requires_cells` = {C1, C2, C6} (W-22) | `sets.requires_cells` |
| V-9 | O13-2, -4, -5 registered; O13-1, -3 on `names.never`; **`guard.ps_input_provenance` keyed by (seed, stream, interaction, real frame, seat, site)**; `iter.synthetic` provenance for phase-0b tests | `guard.ps_provenance_keyed` (five controls) |
| V-10 | `sing.bounds`: c, s_φ's clamp, G_ψ's clamp; bites printed with "n.s. at this level" at bite > 0.5 | `bite.wilson` |
| V-11 | B.10's **two columns, [P-EW3] and [P-EW3·sm]** (§12), every sub-cell filled ("not stated" printed where a file is silent) | `slot.conform.table`; `rows.no_place` |
| V-12 | κ types and memory rows: lean (L .20, T .25, D .55); J-ps·sm (L .35, D .45, T .20), memory ≥ 5.5 GiB headroom | `kappa_shares`; `mem.reserved` |
| V-13 | logs read by nothing: pre-resampling ESS/N, `ps.distinct_anc`, `ps.lineage_depth`, `ps.grad_snr`, **`ps.logmass`, `ps.logmass_grad_share`**, `ps.cloud_norm`, spread among distinct ancestors, bimodality index, bites, `ps.anc` flip share; all **per stance** | `guard.eval_unread` |
| V-14 | B.2's block: 38.79 lean; 0b 0.47; `sg` +12.6 beside; J-ps·sm ≈ 3.6 beside (W-23) | `sets.block_sum` |
| **V-15** | **the split:** `ps.resample ∈ {soft, ot}` under Rule A (reported arm), `ps.grad ∈ {full, sg}` on the never-by-loss list; EV1's entry `ps.resample = sg` renamed `ps.grad = sg` (`names.aliases`) | `rules.never_by_loss`; `names.aliases` |
| **V-16** | **`ps.exact_cell`** as one flag (β_r = 1, ω bypassed, c = ∞, keep off) | `nest.ps_fivo` |
| **V-17** | the `sched` snapshot kind admits a declared per-family expression (J-ps·sm: τ(E_φ(x_∅))) | `sm.n_schedule_only` |
| **V-18** | `max_delay` per W-26's definition: 0 here (her frame reaches the read on its own frame); EU5's 1 if v10.8 keeps the older meaning | `guard.window_covers` |
| **V-19** | `rows.one_stance_per_stream` binds Z and ℓ; **`sch.held` drawn in training ½ per stream per gap (site `ps.stance`)**, the operator's row live | `rows.one_stance_per_stream`; `own_time.three` |
| V-20 | **`body.call_sites`:** this family makes no body or port call (the lint passes vacuously); EV5's ladder rule has no object here | `body.call_sites` |

**Slot contract, item by item (A.11, N1–N23 as v10.8 carries them):** N1 §Count; N2 protocol `family`; N3 V-6; N4 §5, §12; N5 capacity fixed (N = 16, no births); N6 V-1, V-17; N7 V-7, V-18; N8 not applicable; N9 keyed inverse CDF, `det_mode` gathers; N10 no body, no need key (V-20); N11 V-8; N12 §9.4; N13 V-9; N14 V-11; N15 §11, V-12; N16 lineage; N17 non-interference (`nest.v19_1`); N18 no names, nothing reaches a prompt; N19 V-2; N20 V-3; N21 V-5, V-19; N22 drains (§12); N23 none declared `cleared_at_gap` (E_φ reads one frame, no window).

---

## 17. Principles, briefly, and what is left open

**Principles:**
- **1:** continuous features in, no labels. **2:** no emotion variable; hypotheses are unnamed.
- **3:** `strong` live; §12.
- **4:** nothing reaches Claude (`guard.no_prompt`): no hypothesis, weight, ESS, log-mass, mixture or route. **No fixed text for Claude is proposed.**
- **5:** ablations written before any run (C1, C2, C5, C6, SIS, the exact cell, `ot`, `sg`, J-ps·sm with P4).
- **6:** no term rewards his expressions.
- **10:** one stated recursion (approximate Bayesian filtering by SMC on a learned generative model), in every setting.
- **Learned, not derived:** the moves, spread, evidence model, tempering, clocks, population cloud and read are fitted. The forms are stated primitives with no behavioural content. P-SG and P-E are theorems about the estimator and the schedule, not behaviours put in.

**Left open (recorded; nothing settled here):**
- **Weight collapse** at 10 Hz is still the main training risk; the bars detect it per stance.
- **Gradient variance** through copying is unmeasured; `ps.grad = sg`, `ot` and `ps.logmass_grad_share` are its controls. Neither gradient is unbiased for the trained objective (P-SG's scope).
- **J-ps·sm's absence behaviour** rests on EV2's propositions and on EW2's step as filed; under tanh the cloud's spread over a long absence is bounded by F, so the J-ps·sm cell's main reason to run is the hardtanh arm at floor 0 (P4), whose resting flats are non-generic (H3).
- **J-ps·sm's price** (≈ 3.6) is my estimate on the tick plan; `perf.block_profile` replaces it.
- **The decode cost** dominates every cell; a shared trunk with per-particle heads stays priced only (≈ −40 % on decode cells, estimate; it would change the read).
- **Box versus ball:** the main line keeps [−1, 1]^d, J-ps·sm EV2's unit ball. C1–C6 inherit the main line's box.

---

## References

- M. K. Pitt, N. Shephard, "Filtering via simulation: auxiliary particle filters," *JASA* 94(446):590–599, 1999 (checked by EV3).
- A. Ścibior, F. Wood, "Differentiable Particle Filtering without Modifying the Forward Pass," arXiv:2106.10314, 2021 (checked by EV3 and CCEV1: unbiased gradient estimates for the marginal likelihood when the forward estimator is unbiased). P-SG's extension to soft resampling is proved in §2, not taken from the paper.
- C. M. Bishop, "Mixture Density Networks," NCRG/94/004, Aston University, 1994 (checked by EV3).
- M. Cuturi, "Sinkhorn Distances," NIPS 2013 (checked by EV3).
- As verified by EU5 and EV3 and kept: Gordon, Salmond and Smith 1993; Kotecha and Djurić 2003; Fearnhead 2004; Gu, Ghahramani and Turner 2015; Maddison et al. 2017; Le et al. 2018; Naesseth et al. 2018; Karkus, Hsu and Lee 2018; Jonschkowski, Rastogi and Brock 2018; Ma, Karkus, Hsu and Lee 2020; Zhu, Murphy and Jonschkowski 2020; Corenflos, Thornton, Deligiannidis and Doucet 2021.
- For J-ps·sm: EV2's sources (Edelstein 1962 and Reich 1979 for the fixed-point results; EU4's Mastrogiuseppe and Ostojic 2018, Beiran et al. 2021, Vinograd et al. 2024).

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
