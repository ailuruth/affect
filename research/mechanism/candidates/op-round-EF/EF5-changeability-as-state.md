# EF5: changeability as state. How changeable each association is, and a learned signal for how much a surprise rewrites that

Designer EF5, round EF, 2026-12-21. Slot: **new field, volatility and neuromodulated plasticity** (op-round-EF/00-brief.md, EF5 row: "The rate of learning as state"). The operation keeps EE1's frozen layout (rows, bins, keys, ring, closing schedule, `lived`, read). Its second state is not certainty (EE1-C, "how sure") but **changeability**: one log-volatility per association, Ā. It sets how much a surprise rewrites the association's content, how long that content lasts over elapsed time, and how wide the forecast is. A learned modulatory signal μ (a third factor) sets how much each surprise rewrites the changeability itself. Three lines.

**Read:** the EF brief; problem-core-operation.md (both decisions, the last in full); brief.md (Goal, Principles); Report 130; EE1 in full (layout, setting C and its slot form, flags, forward pass, tests, cost, training, configurations, ingredients); EE6 (harness v4: §0–§2.9, §3, §4, §7); the summaries and shared objections of CCEE1, CCEE2 (H1–H8, slots) and CCEE3 (summary, checklist, G1–G4, fit to the Principles); EE5's three lines; X1, X2, X3 in op-round-EA (write forms, read forms, signals); report.md on R78 CB2 and R79 CC1 (earlier volatility clocks) and R94 CR3 (receptor-typed eligibility); training/data/README.md, for shapes only. No data was opened. Nothing was trained, simulated or run on data.

**Primary sources, read in the original this round** (what I could read is stated, since several pages render their equations only as images):
- Mathys, Daunizeau, Friston and Stephan 2011, *A Bayesian foundation for individual learning under uncertainty* (Front. Hum. Neurosci. 5:39), the HTML text. The level-2 random walk has variance exp(κx₃ + ω). The mean update has the Rescorla–Wagner form with a learning rate proportional to σ₂. The level-3 update is driven by a volatility prediction error δ₂ that compares the uncertainty about x₂ after the input with the uncertainty predicted before it. Each update is one Newton step on a variational energy. The equation images did not render; I use the forms as the text describes them.
- Mathys et al. 2014, *Uncertainty in perception and the Hierarchical Gaussian Filter* (Front. Hum. Neurosci. 8:825), the text. "The updates of the means are precision-weighted prediction errors"; the precision ratio "is the learning rate"; the volatility prediction error is positive "whenever observed uncertainty exceeds predicted".
- Behrens, Woolrich, Walton and Rushworth 2007, *Learning the value of information in an uncertain world* (Nat. Neurosci. 10:1214), the PDF text. The probability r drifts between trials with a width set by the volatility v, which itself drifts under a control parameter k. "A history of surprising outcomes will increase estimated volatility and uncertainty, and therefore learning rate." Human learning rates were higher in volatile phases, and ACC activity tracked the learner's volatility estimate.
- Yu and Dayan 2005, *Uncertainty, neuromodulation, and attention* (Neuron 46:681), through its abstract and summaries; and their NIPS 2002 abstract, *Expected and unexpected uncertainty: ACh and NE in the neocortex*. ACh is expected uncertainty, the known unreliability of cues within a context. NE is unexpected uncertainty, which "reports the radical divergence of bottom-up inputs from prevailing top-down interpretations" and affects inference and plasticity. I did not get the full text.
- Gerstner, Lehmann, Liakoni, Corneil and Brea 2018, *Eligibility traces and plasticity on behavioral time scales* (Front. Neural Circuits 12:53), the text; its equations render as blanks. A flag set by coincident pre- and postsynaptic activity decays over τ_e, and "a non-zero third factor is needed to transform the eligibility trace into a weight change". The third factor is a phasic signal (reward minus expected reward, surprise, novelty) that can be positive or negative. Traces last about 1 s in striatum, 3–10 s in cortex and about 2 s in hippocampus.
- Miconi, Rawal, Clune and Stanley 2019, *Backpropamine* (ICLR; arXiv 2002.10585), the PDF, eqs. 1–5. Eq. 1: x_j = σ(Σ_i (w_ij + α_ij Hebb_ij) x_i). Eq. 2: Hebb ← Clip(Hebb + η x_i x_j). Eq. 3: η is replaced by a network output M(t). Eqs. 4–5: Hebb ← Clip(Hebb + M(t) E), E ← (1 − η)E + η x_i(t−1) x_j(t). The α_ij are trained between lifetimes and fixed within one; M(t) can be negative.
- Piray and Daw 2020, *A simple model for learning in volatile environments* (PLoS Comput. Biol. 16:e1007963), the text (equations as images). The volatile Kalman filter replaces the constant process variance by the estimated volatility, and learns that volatility by a second error-correcting rule with error E[(x_t − x_{t−1})²] − v_{t−1} and step size λ.
- Piray and Daw 2021, *A model for learning based on the joint estimation of stochasticity and volatility* (Nat. Commun. 12:6587), the abstract and summary. Learning should speed up as volatility rises and slow down as unpredictability (observation noise) rises. Confusing the two produces apparently contradictory effects of noise.

**From memory, not re-read this round (said so wherever used):** the steady-state gain of the local-level Kalman filter (Harvey 1989); Sutton 1992's IDBD (per-weight log step sizes learned by a meta-gradient with a trace); Miconi, Clune and Stanley 2018 (differentiable plasticity); Gated DeltaNet (Yang, Kautz and Hatamizadeh), as CCEE1 quotes its eq. 10.

**Private checks** in /tmp/claude-0/EF5/chk.py are not evidence. They confirm only algebra derived in the text:
- κ(x) of line (1) satisfies κ²/(1 − κ) = x and equals the Riccati fixed point of a local-level filter (x from 10⁻⁴ to 100, exact to print precision);
- the normalised surprise z of line (2) has mean square 1.002 at the steady state (2·10⁵ steps);
- the two-seat slot write with keep and normalisation stays in the hull of W₀, M and both targets (10⁵ random steps, no violation);
- the OU identities used for the forgetting rate and the read spread (stationary variance and conditional variance over τ, to sampling error).

---

## The three equations

Seats r ∈ {∘ her, • him}, processed step t, elapsed time Δt_t (the operator's `absence_clock` on a gap step). EE1's layout: P = 910 rows (person in the reading seat's order × 7 bins × 65 channels), K = 128 slots. Every product below is entrywise over [P, K], with row vectors broadcast over slots and slot vectors over rows.

$$
\textbf{(1) content}\qquad M_t=\underbrace{W_0+e^{-\Delta t_t\,e^{A_{t-1}}\oslash 2S_0}\odot\big(M_{t-1}-W_0\big)}_{\bar M_t}\;+\;\sum_r \underbrace{\mathcal N_r\Big[\hat K^r_t\odot\varsigma^r_t\,\kappa\big(e^{\bar A_t+u^r_{t-1}}\,\Delta t_t\,\pi^r_t\big)\Big]}_{H^r_t}\odot\big(Y^r_t\mathbf 1^\top-\bar M_t\big)
$$

$$
\textbf{(2) changeability}\qquad A_t=\operatorname{clip}_{\mathcal A}\Big(\underbrace{A_0+e^{-\Delta t_t\,r_A}\odot(A_{t-1}-A_0)}_{\bar A_t}\;+\;\sum_r \mu^r_{t-1}\odot\underbrace{\big(\phi_h m^r_t\,K^r_t\big)}_{\text{eligibility}}\odot\Big[\big(\varsigma^r_t\odot Z^r_t\big)^{\odot2}-1\Big]\Big)
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\ \sigma^{2\,r}_t(\tau)\big)=\Big(L\,G_\tau\,M_tk^r_t,\ (L\,G_\tau)^{\odot2}\,V_t\,(k^r_t\odot k^r_t)\Big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_tk^r_t;\ V_t(k^r_t\odot k^r_t);\ M_tq^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

with Z^r_t = (Y^r_t 𝟏ᵀ − M̄_t) ⊙ √(φ_h m^r_t (1 − κ(e^{Ā_t+u^r_{t−1}}Δt_t π^r_t)) ⊘ ω^r_{t−1}), each association's surprise against its own predicted spread, and V_t = S₀ ⊙ (1 − e^{−e^{A_t} τ̄_h ⊘ S₀}), the spread an association's content can drift over its bin's lag.

**Keep side (the operator's `keep_singular`, replacing the learned values on kept entries):** where |Z^r_t| ≥ κ_keep on a touched entry, the gain inside 𝒩_r becomes 1 − (1 − κ(·))^n (n repeats of the moment), and that entry's increment in (2) becomes −K̂^r_t log n (its drift variance divided by n, so under (1) its content lasts about n times longer).

### The objects

- **M_t ∈ ℝ^{P×K}:** the map, exactly EE1's. Row p = (o, h, c) is "what person o does on channel c in bin h after a moment"; column j is a slot of lived context. W₀ ∈ ℝ^{P×K} is the trained population map.
- **A_t ∈ ℝ^{P×K}:** **the changeability of each association,** a log drift variance per second in standardised units² (log q, q in the local-level and OU sense below). A₀ (log-factorised row ⊕ slot) is the population's changeability and is trained. **Equal state with EE1:** two P × K matrices, (M, A) here against (M, Λ) in EE1-C.
- **S₀ ∈ ℝ^{P×K}_{>0}:** the population spread of each association (log-factorised row ⊕ slot), trained. It is the stationary variance that ties the forgetting rate to changeability in (1), and caps the read's spread in (3).
- **Y^r_t, m^r_t, K^r_t, K̂^r_t, φ_h:** EE1's pooled lived targets, presence × the operator's write factors, the pooled delayed keys (on the simplex), the same keys divided by their largest entry, and the evidence clock φ_h = min(1, ΔT_h/w_h). The ring and the closing schedule are EE1's, unchanged (§1).
- **π^r_t = φ_h m^r_t ⊘ ω^r_{t−1}:** the information one full observation of this seat carries about a row. ω (expected uncertainty) is a learned noise head, as in EE1-C.
- **The three modulators, all heads of the context decided at t − 1,** so none of them sees the moment it weighs:
  - **ω^r_{t−1} ∈ ℝ^P_{>0}** (expected uncertainty): softplus(a_ω,g + b_ω,p), with the floor ω_min on `innovation_bound`, exactly EE1's noise head without its surprise feed;
  - **u^r_{t−1} ∈ ℝ^{14} ⊕ ℝ^{128}** (momentary plasticity, a phasic log-volatility): a head per row group plus one per slot, summed, initialised at 0;
  - **μ^r_{t−1} ∈ ℝ^{14}_{≥0}** (the third factor: how much this moment's surprise teaches about changeability): softplus of a head per row group.
- **κ(x) = 2√x / (√x + √(x + 4)):** the steady-state gain of a local-level Kalman filter whose drift-to-noise ratio per observation is x (the closed form of the Riccati fixed point; κ²/(1 − κ) = x; Harvey 1989 from memory, checked privately). It is one elementwise closed form, named here as a primitive like EE1's φ₁. Arm `gain_map = sigmoid`: κ(x) ↦ sigmoid(½ log x), which has the same asymptotes (√x for small x, 1 for large).
- **𝒩_r:** the two seats' gains on one entry divided by max(1, their sum), so Σ_r H^r ≤ 1 entry by entry. This is the CCEE2 repair, applied here from the start.
- **ς^r_t:** EE1's singular-evening factor, with override semantics. `off` 1; `learned` (ν_g + 1)/(ν_g + Z²) with ν_g > 1; dilute at ℓ: ℓ/max(|Z|, ℓ), the one monotone cap (harness v4 correction). In (1) it multiplies the gain, so at a dilute level a moment's influence on content is capped at ℓ in units of its predicted spread. In (2) it enters squared, so the volatility evidence (ςZ)² = min(Z², ℓ²) is capped at ℓ².
- **r_A ∈ ℝ^{14}_{>0}:** how fast changeability itself relaxes toward the population's, per row group (static).
- **clip_𝒜:** the operator's `volatility_bounds` [A_min, A_max] (§8), plus a numerical clamp at |A| ≤ 30 whose share is logged.
- **τ̄_h:** the midpoint lag of bin h; **G_τ, L, Π, VIB, D_θ, κ_t, φ(τ):** EE1's read and the harness's decoder, unchanged.
- **Keys and queries:** k^r_t = sparsemax(ℓ^r_t/T) and q^r_t = sparsemax((q̃^r_t + G_need d_t)/T), as in EE1. T is initialised for about 2 slots in support, as in EE1's slot forms (CCED1 ED4-S1).
- **Context:** c^r_t = MLP(LN(x^r_t)), 482 → 576 → 512. x is EE1's input, with its 14 row-group summaries now giving the mean changeability Ā at the last key (§3).

### Honest count

- **Three display lines, three assignments:** M_t, A_t, and the read.
- M̄, Ā, H, Z, π, V and the eligibility are underbraced or named, and none is stored.
- The heads ω, μ and u are decided at t − 1 and carried to t. That is EE1's "rates for the next step", which CCEE1 accepted as a cache, not a recurrence.
- The keep side replaces values inside the two lines, as EE1's (κ, n) does. It adds no assignment.
- **Against the shortest EE design covering the same ground** (the brief's rule for EF4–EF6): that design is EE1's C/slot, the per-association second-state map. Counted in EE1's token convention (len.py's rules applied by hand, so approximate):

  | | EE1 C/slot | EF5 |
  |---|---|---|
  | content line | 30 | 38 |
  | second-state line | 12 (2C/slot) | 33 |
  | read | 50 (with V(k)'s n_eff^ψ) | 46 (V without the correction) |
  | **total** | **≈ 92 (EE1's own count for its lines: 104 for C/slot)** | **≈ 117** |

  **EF5 is about 13–25 % longer than EE1's C/slot lines.** All of the growth is in line (2): a learned modulator, an eligibility and a volatility prediction error, against EE1's count of evidence. The where-list is about as long as EE1-C's: it loses ν's companion surprise feed (E, w_g, v_g) and n_eff^ψ, and gains κ, μ, u and S₀.

### Identities behind the lines

- **The gain is the Kalman gain at the association's own changeability.** For a local-level association θ (drift variance q per second, observed every Δt with noise 1/π), the stationary prior variance P solves P = (P⁻¹ + π)⁻¹ + qΔt, and the gain P/(P + 1/π) is κ(qΔtπ). So (1) is a Kalman step whose process noise is **state** (e^Ā), not a constant (EE1 X1 U10's Q_θ) and not a present-input function (GDN's β). The variance itself is not stored. It is the steady state that the stored changeability implies. This is the design's central approximation (§13 O2).
- **Opposite effects of changeability and noise, by the form** (Piray and Daw 2021): κ rises with e^Ā and falls with ω. The form fixes that much. Everything else (which contexts are noisy, which associations are changeable, by how much) is learned.
- **Z has unit mean square at the right changeability.** With the predicted innovation variance s = (1/π)/(1 − κ), Z² = δ²(1 − κ)π, and E[Z²] = 1 when e^Ā is the true q (checked privately: 1.002). So [(ςZ)² − 1] is the HGF's volatility prediction error (observed over predicted uncertainty, minus one) at a steady state, and its expectation is 0 exactly when the changeability is calibrated. A sustained shift makes it positive, and A rises. A long stretch of confirmations makes it negative, and A falls.
- **Line (2) is a three-factor rule** (Gerstner et al. 2018; Backpropamine eqs. 4–5):
  - eligibility φ_h m K: the moment's key, held exactly in EE1's ring until its window has been lived, pooled over closings and counted in new seconds;
  - postsynaptic term: the association's own volatility prediction error;
  - third factor μ: a learned, context-decided, row-group-wide signal.
  
  The ring is an **exact eligibility trace** of 0.1–60 s, within the range of measured traces. The exponential trace is EE1's `delay_source = trace` arm (§2.2).
- **Forgetting is set by changeability** (the Ornstein–Uhlenbeck identity). An OU association with stationary variance S₀ and drift variance q per second reverts at rate θ = q/(2S₀). So M̄ = W₀ + e^{−Δt e^{A}/2S₀}(M − W₀) is the exact predict step of that process over any Δt, a gap included. **Changeable associations lose content fast over an absence; stable ones hold it.** The arm `forget = free` replaces θ by an independent head (EE1-C's ρ). V in (3) is the OU conditional variance over τ̄_h: S₀(1 − e^{−qτ̄/S₀}), checked privately.
- **Hull bound.** M̄ is a convex mix of W₀ and M_{t−1} (the factor is in (0, 1]). After 𝒩, Σ_r H^r ≤ 1 entry by entry, so M_t = (1 − Σ_r H^r) M̄ + Σ_r H^r Y^r is a convex mix of W₀, M_{t−1} and the targets. Every entry stays in [min(W₀, Y), max(W₀, Y)] at any Δt, rate, keep level or seat combination (no violation in 10⁵ random steps).
- **A gap is one step.** On a gap step m = 0, so H = 0 and the eligibility is 0. Then (1) and (2) are pure exponential relaxations at rates held from the frame before the gap (A_{t−1} in (1); r_A static), and they compose exactly over substeps.
- **Rate invariance** of the Bayesian kind (EE1's φ carried over). For bins whose windows overlap (φ < 1), x ∝ Δt², so for small gains κ ≈ √x ∝ Δt, and the time constant per lived second is the same at decimations 1–3. For bin 0 (φ = 1), x ∝ Δt and κ ∝ √Δt, which is the correct steady-state Kalman gain for independent observations sampled every Δt. Finer sampling gives more independent evidence.
- **Births and gradients.** At a reset M = W₀, A = A₀ (EE1 X3 B13). Where π = 0, x = 0, and the code takes √ with a floor (`sqrt_safe`), so neither the value nor the gradient is 0/0. The gradient of κ with respect to A is ∂κ/∂A = xκ′(x) = κ(1 − κ)/(2 − κ) (from κ² = x(1 − κ)), and it vanishes smoothly as x → 0. With respect to ω it is finite. m and φ are data constants.

### Nestings (each pinned by a unit test, §2)

| Arm | Flags | What it is |
|---|---|---|
| **VOL-off** (decisive) | `vol_line = off`: A ≡ A₀ | a per-association slot write whose gain is κ(e^{A₀+u}Δtπ): the population's changeability plus a context-decided phasic gain. EE1's ED4-map arm (GDN-γ, slot form) with a learned gain map |
| **MOD-const** (decisive for μ) | μ a learned constant per row group | the HGF's fixed coupling: volatility learned at a fixed rate, no context-decided third factor |
| **PH-off** | u ≡ 0 | no momentary plasticity; all plasticity is lasting |
| **forget = free** | θ an independent head | changeability sets gain and spread, not lifetime |
| **read = none** | V ≡ 0 in (3) | changeability is trained only through its effect on later gains |
| **EE1 C/slot at equal state** | — (EE1's code) | "how sure" instead of "how changeable": the cross-setting comparison |
| **delay_source = trace** | exponential traces per bin in place of the ring | Backpropamine eq. 5's trace, at EE1's trace arm |

---

## In words

- She keeps EE1's map from "the lived context now" to "what each of us does over the next minute", written late as each window is lived. The map is unchanged.
- **Beside each association she keeps how changeable it has proved.** A changeable association takes much from a surprise, forgets fast over time and forecasts wide. A stable one takes little, holds its content through an absence and forecasts narrow.
- **Changeability is itself learned from living.** Each time an association's window closes, its surprise is compared with the spread its changeability predicted. More surprise than predicted makes it more changeable; less makes it stiffer.
- **How much one moment teaches about changeability is a learned signal of the present context** (μ). So is how plastic she is right now (u), and how noisy the present context is expected to be (ω). None of the three sees the moment it weighs.
- Nothing names a slot, a channel that matters, a kind of change or a lifetime. Which associations turn out changeable, and when a moment counts as evidence of change rather than noise, is learned end to end from the likelihood of both people's futures.

---

## 1. Layout

**EE1 §1 is kept whole:** rows, bins and widths; sparsemax keys from stored logits; the functional ring [B, 640, 2, 128] written out of place; the pooled closing rule; the closing schedule and lived targets precomputed per chunk outside autograd; the `lived` source argument; G_τ; the H1 path. Only the second state, its line, and V in the read change.

- **The slot form is the only write form.** Changeability is a property of one association, so each association needs its own error (Y − M̄_pj), not a share of the recall error. A delta form with per-association gains would make the error path's Jacobian I − Σ diag(h) k̂kᵀ with h varying across slots. CCEE1 found exactly this break in EE3's keep gain (norm 1.12). Its arm is listed in §13 but not offered.
- **EF1's code base can take EF5 as a third setting, `second = vol`.** It is EE1's `second = cert`, `write_form = slot` with `slot_C` replaced by `vol_write` and `var_read` by `drift_read`. Nothing else changes: the same ring, schedule, context, heads, read and loss.

## 2. Forward pass (30 lines) and tests

```python
# B streams; seats s=0 her,1 him; rows (o,h,c) = (2,7,65); K=128; pooled closings as EE1 §1.5
def ef5_step(inp, sch, st, W, cfg):                        # pure: (inputs, schedule slice, state) -> (reads, state)
    st = tree_where(inp.reset, W.init_state(), st)         # births at (W0, A0)
    M, A, ring, kp, (om, mu, u) = st                       # M,A [B,2,7,65,K]; heads from t-1: om [B,2,2,7,65], mu [B,2,1,7,1,1], u [B,2,1,7,1,K]
    T = cfg.absence_clock(inp.dt, inp.gap, inp.u)[:, None, None, None, None]                      # Δt the decays see
    Mb = W.W0 + exp(-T * (exp(A) / (2 * W.S0) + cfg.drain(inp.u, inp.gap) * W.oth)) * (M - W.W0)  # M̄: OU step set by A
    Ab = W.A0 + exp(-T * W.rA) * (A - W.A0)                # Ā: changeability relaxes to the population's
    Kd = einsum('bhc,bhcsj->bshj', sch.w, sparsemax(batched_gather(ring, sch.pos).float() / W.T))  # [B,2,7,K]
    Ks = Kd[:, :, None, :, None]; Kh = Ks / Ks.amax(-1, keepdim=True).clamp_min(1e-12)           # [B,2,1,7,1,K]
    e = (W.phi(sch.dT)[:, None, None, :, None] * sch.m * cfg.write_factors(inp.u))[..., None]    # φ m  [B,2,2,7,65,1]
    pi = e / om[..., None]                                 # information per full observation
    d = sch.Y[..., None] - Mb[:, None]                     # each association's own error  [B,2,2,7,65,K]
    k0 = kap(exp(Ab[:, None] + u) * inp.dt.view(-1, 1, 1, 1, 1, 1) * pi)                         # steady-state gain
    z = d * sqrt_safe(pi * (1 - k0))                       # surprise against the association's predicted spread
    s = W.sing(z, cfg, inp.u)                              # ς: off | learned | dilute(ℓ); override, never product
    kp_ = cfg.keep(z, Ks, inp.u)                           # keep mask (|z| ≥ κ on touched entries), n; never with dilute
    h = where(kp_.on, 1 - (1 - k0) ** kp_.n, (s * k0).clamp(max=1)) * Kh                         # per-seat gain
    h = h / h.sum(1, keepdim=True).clamp_min(1)            # two seats normalised by their sum
    M_new = Mb + (h * d).sum(1)                            # (1)
    dA = where(kp_.on, -log(kp_.n) * Kh, mu * e * Ks * ((s * z) ** 2 - 1))                       # three-factor write
    A_new = clamp(Ab + dA.sum(1), *cfg.vol_bounds(inp.u)).clamp(-30, 30)                         # (2)
    x = cat(inp.e, inp.e.flip(1), W.inn0(sch.Y, Mb, Kd, om), W.Pm(LN(rd(Mb, kp))), W.summ(Ab, kp), bc(inp.kap, inp.u, W.role), -1)
    hd = W.H(W.mlp(LN(x)))                                 # c [B,2,512] and its heads
    k = sparsemax(hd.l / W.T); q = sparsemax((hd.q + cfg.need(inp.u) @ W.Gn.T) / W.T)            # [B,2,K]
    V = W.S0 * (1 - exp(-exp(A_new) * W.tau_mid / W.S0))   # drift spread over each bin's lag
    rk, rq, rv = rd(M_new, k), rd(M_new, q), rd(V, k * k)  # rd: einsum('bohcj,bsj->bsohc')
    r = cat(*[W.Pi[i](v.permute(0, 1, 3, 2, 4).flatten(3)).flatten(2) for i, v in enumerate((rk, rv, rq))], hd.c, -1)
    ring = torch.where(onehot(sch.head, W.R)[:, :, None, None], hd.l.to(ring.dtype)[:, None], ring)  # out of place
    return (r, W.L(rk), (W.L * W.L)(rv)), (M_new, A_new, ring, k, W.heads(hd, cfg, inp.u))       # heads for t+1
```

Helpers (one where-list item each): `kap(x) = 2*sqrt_safe(x)/(sqrt_safe(x) + sqrt(x+4))`; `sqrt_safe(x) = sqrt(x.clamp_min(1e-12))` with the value set to 0 where x = 0; `W.heads` returns ω (softplus, floored at ω_min), μ (softplus) and u (row ⊕ slot heads). Under K4 reading (i) or (ii), the three heads come from EE1's write context c_w (CCEE2 H5), a second LN + MLP pass with his covered groups masked. `W.sing` and `cfg.keep` follow EE1 §2.5's semantics.

**Unit tests** (code tests, not experiments). EE1's T12–T17 and T19–T22 carry over unchanged: gap as one step, reset finiteness, checkpoint identity, schedule, capacity, leak, override, evidence clock, seat swap, ring gradient. New:

| # | Test | Pins |
|---|---|---|
| V1 | κ(x)²/(1 − κ(x)) = x, and κ equals the iterated Riccati gain (10⁻¹⁰, x ∈ [10⁻⁸, 10⁴]) | the gain |
| V2 | `vol_line = off`: A ≡ A₀ over random streams, and the step equals a reference slot write with gain κ(e^{A₀+u}Δtπ) | VOL-off |
| V3 | a stream generated with fixed q, ω and one-hot keys: the mean of (ςZ)² − 1 at A = log q is 0 (statistical tolerance) | the volatility prediction error is centred |
| V4 | hull bound over random two-seat steps, with keep at n ∈ {10, 100, 1000} and every ς level | (1) bounded |
| V5 | first step after a reset and after a gap: every gradient finite, with π = 0, Z = 0, every ς and keep level, in fp32 | `sqrt_safe` |
| V6 | under `off`, no factor depending on the current moment's Z multiplies the gain or the volatility write except ς ≡ 1 (the heads are pinned to c_{t−1}: perturbing Y_t leaves ω, μ, u unchanged) | "off" overrides |
| V7 | the OU step over Δt equals n substeps of Δt/n at held A | a gap is one step |

---

## 3. Shapes, parameters, state, cost

**Context input x (482, in seat order)** is EE1's, with two changes:
- the 14 row-group summaries are the mean Ā at the last key;
- the bin-0 innovation of both people is normalised by √(ω_static/(1 − κ₀)), the static noise at the population's changeability, so x does not depend on the heads it feeds.

**Parameters** (P = 910, K = 128; count by hand, checked in chk-style arithmetic):

| Parameter | Shape | Count |
|---|---|---|
| W₀ | 910 × 128 | 116,480 |
| A₀, S₀ (each row ⊕ slot) | 2 × (910 + 128) | 2,076 |
| b_ω per row; r_A, ν per row group | 910; 14; 14 | 938 |
| LN on x; MLP 482 → 576 → 512 | | 574,596 |
| heads: ℓ 128, q̃ 128, a_ω 14, μ 14, u 14 + 128 | 512 × 426 + 426 | 218,538 |
| P_m with LN; Π (three reads); L; T | | 60,124; 6,288; 4,554; 1 |
| G_need | n_d × 128 | 0 (zero, frozen on Seamless) |
| **Core total** | | **≈ 0.98 M** (EB6's 1.0 M ± 10 %) |

**State per stream:**
- M and A: 2 × 116,480 fp32;
- the ring: 163,840 bf16;
- k_{t−1}: 256;
- heads for the next step: 2 × (910 + 14 + 142).

About **0.40 M numbers (≈ 1.3 MB), the same as EE1.** It does not grow with the life lived.

**Cost per step (both seats), in PK = 116,480 elementwise multiply-adds** (estimates from shapes):

| Forget (OU exp, Ā) | Gains (π, x, κ per seat) | Write (h, normalise, M) | Volatility (z, ς, dA, clamp) | Reads (Mk, Mq, V and Vk², prior read) | Total |
|---|---|---|---|---|---|
| 5 | 8 | 6 | 8 | 10 | **≈ 37 PK ≈ 4.3 M** |

Add the encoder (2 × 0.57 M), heads and P_m: **≈ 5.8 M multiply-adds per step**, under 0.1 GFLOP/s at 10 Hz on the Mac.

**Training memory and time** (by analogy with EE1's bandwidth-bound figures, not measured):
- Saved per stream-step inside a recomputed segment: M̄, Ā, h summed over seats, M, A ≈ 6 PK.
- In eager mode the [B, 2, 2, 7, 65, K] per-seat tensors (d, k0, z) are 2 × 2 × PK each. Without `torch.compile`'s recompute partitioner, a segment keeps about 14 PK. A hand-written backward like EE1's `kalman2_mm` is not needed, because every operation is elementwise.
- Peak at B = 64, L = 600, checkpoint every 25 steps: about **10 GB compiled, 15 GB eager.**
- Time: about **2.2–3.8 h per epoch** (between EE1's C/slot 2.0–3.5 h and C/delta 2.8–4.7 h).

---

## 4. Training data and objective (harness v4 with the EF brief's corrections)

### 4.1 Data
- Seamless Interaction, `official_split = train`, both people of every interaction, at 100 ms, through training/data/loader.py's `Windows` (EB6's session cache and stream iterator). Selection on `eval_disjoint` dev; test on `eval_disjoint` test and the person-disjoint `v3_split` test.
- "Similar" corpora only if extracted by the same pipeline. None is named here.
- **Streams as EE1 §4.2:** one session per stream, interactions in a random order, gap steps between them (Δt_gap 0 with p = 0.1, else log-uniform on [10 s, 1 day]), decimation drawn per stream (k ∈ {1, 2, 3}), the schedule precomputed per chunk.

### 4.2 Operator rows sampled per stream (one draw from the harness's data seed; given to c in u ∈ ℝ^{11})
- **Singular evening:** the harness's ℓ ∈ {∞, 8, 4, 2}, one data clip of ±2ℓ for every entrant. At ℓ ∈ {8, 4, 2}: ς = Huber at ℓ (the one monotone cap) and ω_min = ℓ⁻². At ℓ = ∞: `off` or `learned`, in the harness's split.
- **Keep:** the harness's one keep code per stream (CCEE2 H1). Level {low, mid, high} → κ_keep = 4, 5, 6 (in Z units). Budget {small, mid, large} → n = 10, 100, 1,000. Drawn only at ℓ = ∞, never with a dilute level: one moment is either kept or diluted, never both.
- `self_write` {0, ½, 1}; `k4_write` per group {0, ½, 1}; `k4_words_input` off with p = 0.25 (a broader setting); the K4 phase as harness v5 sets it.
- **`volatility_bounds`** (new, the analogue of EE1's `certainty_bounds`): A_min ∈ {none, log(2S̄₀/1 h), log(2S̄₀/10 min)}, the floors that cap how permanent any content can become; A_max none in training. Its code goes in u (the slot EE1 used for r_min).
- **`partner_drain` is not drawn** (CCEE3 G4; EE6 §2.7).

### 4.3 Objective
EB6's formula 1 for every entrant, unchanged and with no new term:

$$
\mathcal L=\mathcal L_{\rm pred}(\circ)+\beta\sum_t\sum_{d}\max(\lambda_{\rm fb},\mathrm{KL}_d)-\alpha\sum_t\log\frac{e^{s(\mu_t,\psi^+_t)}}{\sum_{\psi}e^{s(\mu_t,\psi)}}
$$

- L_pred is the masked likelihood of both people's 69 channels and words at horizons τ log-uniform on [0.1, 30] s. The Gaussian mean is μ_lin + μ_D, and the variance σ²_lin + σ²_D from line (3).
- λ_• = 0 (his seat's read is an arm), as in EE1. β is chosen on the GRU only, and the contrast is on the real run only.
- **The write is not a loss.** Lines (1) and (2) regress the map and its changeability online. BPTT trains everything that shapes them: W₀, A₀, S₀, r_A, the encoder, keys, T, and the ω, μ, u and ν heads.

### 4.4 Why this objective makes the state carry what brief.md's Principles ask
- **Changeability gets two gradients, both from the one likelihood:**
  - *through its read,* V = S₀(1 − e^{−e^A τ̄/S₀}) enters the predictive variance at once, so the likelihood calibrates A as a spread (identifiable at every step);
  - *through later gains,* a higher A at t raises how much the next windows in the same association rewrite it. That pays off in later forecasts only if the change persisted, and costs only if it was noise.
  
  The second gradient is the one the HGF cannot use. Volatility and noise are confounded in a filter that sees only squared innovations (CCC1's objection to R79's volatility information; Piray and Daw 2021). Here BPTT through the outcome teaches μ to raise changeability in contexts where surprises lasted, and teaches ω to absorb them where they did not. **The split between expected and unexpected uncertainty (Yu and Dayan) is learned, not set.**
- **Persistence across turns and conversations (Goal):** what lasts over a gap is (M − W₀, A − A₀). How much lasts is set per association by its own lived changeability, through the OU step that `absence_clock` passes. Sampled gaps inside chunks train A₀, S₀ and r_A.
- **Others through her own body (Principle 3):** one map in seat order, written by both seats. His lived futures write her rows and their changeability, so how changeable he has proved enters the map she acts from. Mirroring can emerge.
- **Contingency:** the bin-0 innovations of both people enter c, so the momentary plasticity u and the modulator μ can depend on what she just did and what he answered. The contrast pays only for reads that depend on his real future.
- **Homeostasis (Principle 6):** every term is a proper score or a discrimination of his real future. Nothing maximises an expression of his, and no learning rate is rewarded for its own sake.
- **One objective (Principle 10):** one likelihood, one bottleneck, one contrast. No term names a situation; there is no label and no reward.
- **What living rewrites is named:** the population (W₀, A₀, S₀) against the lived (M − W₀, A − A₀). Her forecast's spread separates into the population's spread and the lived changeability.

### 4.5 How slow quantities get gradient under 60-s truncation (EE1 §4.6, carried over)
- Changeability at an hour scale is trained mainly by sampled gaps inside chunks (∂/∂A of the OU factor carries Δt_gap) and by its read.
- **What gets no gradient:** how changeable an association should be over weeks. A changeability that the data never contradict drifts only by μ's negative evidence. The operator's `volatility_bounds` covers what training cannot.

### 4.6 Her own side live, ϑ_N
- Her channels' live sources are EE1 §4.7's (the renderer's blendshapes and head pose, her TTS audio through the live voice features and the live recogniser).
- **ϑ_N (`need_acts_stored`)** stays `lived`'s source argument. **This design has no generator of her own acts,** so ϑ_N has no effect here (the EE checklist addition), and none is claimed.

---

## 5. Recipe, gate, run plan, baselines

**Recipe** (EE1 §5.1):
- B = 64, L = 600 processed steps, the state detached across chunks, checkpoint every 25 steps.
- bf16 matrix products; M, A, exponentials, κ and √ in fp32.
- AdamW: lr from {10⁻³, 3·10⁻⁴} at the gate; cosine schedule with 1,000 warm-up steps; weight decay 0.01 on the MLP and heads (not on W₀, A₀, S₀); gradient clip 1.0.
- Curriculum: single interactions for the first 15 %, then chained sessions.
- **Initialisation:**
  - A₀ log-spaced per slot over OU lifetimes 2S₀/e^{A₀} of 1–60 s, with S₀ = 1 (standardised units);
  - μ ≈ 0.05 (slow volatility learning, as the HGF's coupling is small);
  - u = 0; ω ≈ 1; r_A ≈ 1/10 min; ν_g = 8;
  - T for about 2 slots in support.

**Gate (EB6 §6.4 and harness v4 §5): stable, competitive, and alive.** Alive means:
- the spread of A − A₀ over touched entries is neither 0 nor at the clamp;
- the mean of (ςZ)² − 1 over touched entries lies within ±0.2 at the end of the longest chained stream (changeability calibrated, V3's statistic);
- μ is not collapsed (median above 10⁻³);
- the state read's 68 % interval covers 55–80 % per bin;
- more than 8 slots are in use, with median key support ≤ 3;
- ‖M − W₀‖_max stays within the hull.

**Run plan** (one 24-GB GPU; estimates, not measurements):

| Phase | What | GPU-hours |
|---|---|---|
| 0 | unit tests (EE1's carried over, V1–V7) | < 0.2 |
| 1 Gate | EF5 at 2 lrs; VOL-off; MOD-const; PH-off; `forget = free`; `read = none`; `gain_map = sigmoid`; signed μ (`mod_sign = signed`); `delay_source = trace` (≈ 10 runs × 0.15–0.25 h) | 1.5–2.5 |
| 2 Full, 1 seed | EF5 2.2–3.8; VOL-off 2.0–3.5; MOD-const 2.2–3.8 (EE1 C/slot is shared with EE1's runs; its own 2.0–3.5 if not) | 6.4–11.1 |
| 3 Seeds (2 more) | EF5 and VOL-off | 8.4–14.6 |
| 4 Evaluation | carry gain per gap decade; calibration per bin; A against later persistence; lesions | 0.8–1.2 |
| **Total** | | **≈ 17–30, central ≈ 23** |

**Baselines and decision rules** (pre-registered; harness v4 §7 with the EF corrections):
1. **Decisive nesting:** EF5 against **VOL-off**, which asks whether changeability as lived state beats the same gain from the present context. EF5 counts only if it beats VOL-off on L_pred at 2–30 s on interactions k ≥ 2, by more than both twice the seed SD and the bootstrap half-width. This must hold **at every level of the singular evening, side by side, scored on unclipped targets** (no headline level). A sign flip at any level makes the result level-dependent, not a win. EF5 may also count by better calibration of the state read per bin at equal L_pred.
2. **The third factor:** μ from context is kept only if EF5 beats MOD-const by the same margin; otherwise MOD-const replaces it (the HGF form, one line shorter in its where-list).
3. **How changeable against how sure, at equal state:** EF5 against EE1's C/slot (Λ instead of A). The difference is reported with its interval. A winner is named only under rule 1's margin; nothing is averaged.
4. **Design arms** (PH-off, `forget = free`, `read = none`, `gain_map`, `mod_sign`, trace) at gate scale, with triggers as in EE1 §5.3: a full run if an arm is alive and within the GRU's seed spread of EF5 or better.
5. **Across families and against EB6's general baselines** (GRU, Mamba-2, Gated DeltaNet, TXL, WST; floors), compared on the **baseline-representable slice**: `k4_write` = 1, `self_write` = 1, keep unset, the shared ℓ draw scored unclipped (CCEE2 H4). Restrictive settings are reported within the family.

**Mechanism-alive logs** (every 1,000 steps):
- the distribution of A − A₀ per row group, and the mean of (ςZ)² − 1;
- μ, u and ω per row group against their initialisation;
- **the correlation of a touched association's A with how long its next deviation persisted** (the label-free check that A means changeability, not noise);
- the share at the clamp; OU lifetimes against S₀;
- coverage and PIT of the state read per bin;
- slot usage; the gain distribution per bin and decimation.

---

## 6. Comparison with existing operations

| Operation | What it shares | What EF5 can represent or learn that it cannot, or why EF5 is not just it |
|---|---|---|
| **Softmax attention** | a content-selected read | A fixed-size state. Attention keeps every item and has no notion of how fast an item should change. EF5 cannot recall one moment exactly (the Zoology bound, as in EE1) |
| **Linear attention, DeltaNet, Gated DeltaNet** | a gated correcting write into a matrix | GDN's write S ← αS(I − βkkᵀ) + βvkᵀ has a learning rate that is one scalar per head and step, set by the present input. The gain on entry (p, j) is β k_j: the same for every row p, and with no memory of that entry's history. **EF5's gain is a full P × K matrix that is itself state:** each association's rate depends on how its own past surprises compared with its predicted spread. To mimic this, one GDN layer would have to store a second matrix and feed it back into β entry by entry, which it cannot (β is a scalar). EF5 with A frozen (VOL-off) is the slot-form, per-entry-gain relative of GDN-γ |
| **S4, Mamba** | elapsed-time steps; a selective Δ | Mamba's Δ (its timescale) is a function of the present input per channel. EF5's timescale per association (OU rate e^A/2S₀) is accumulated from that association's lived surprises, persists across gaps, and also sets its gain and spread |
| **Fast weights** (Ba et al. 2016); **differentiable plasticity and Backpropamine** (Miconi et al. 2018, 2019) | a plastic matrix with a learned plasticity and a network-controlled modulator M(t) | Their α_ij (how plastic each connection is) is trained between lifetimes and **fixed within a life**. Their Hebbian term is a correlation, not an error, and needs a clip. **In EF5 plasticity per association is lived state (A) that changes within a life by an error-driven rule,** with a modulator per row group. Backpropamine's eligibility (eq. 5, an exponential trace) is EF5's trace arm; the ring is an exact eligibility of 0.1–60 s |
| **Three-factor rules** (Gerstner et al. 2018) | eligibility × third factor | The third factor here does not write content. It writes **changeability**, the rate of the next content writes. That is a three-factor rule for metaplasticity, with the third factor learned from the context rather than a reward signal |
| **Kalman filters; Kalman Delta Networks; Gated KalmaNet / Kalman Linear Attention** (as CCEC1, CCED1 and CCC2 read them) | a precision-weighted correcting write | Their process noise is a constant or a present-input function. EF5's process noise is per-association state learned by a volatility prediction error, with forgetting tied to it by the OU identity. EF5 stores no variance; the steady state replaces it (§13 O2) |
| **HGF; volatile Kalman filter** (Mathys 2011, 2014; Piray and Daw 2020) | a volatility level driven by a volatility prediction error | Theirs is one hand-derived filter per tracked quantity with fixed coupling (κ, ω, λ) fitted per subject. EF5 holds 116,480 coupled associations under one learned encoder. Its coupling μ is a context-decided signal trained end to end, and its keys decide which associations a moment informs. MOD-const is the HGF-like nesting |
| **IDBD** (Sutton 1992, from memory) | a per-weight log step size learned online | IDBD adapts log rates by the meta-gradient δ·x·h with a third trace state h. EF5 adapts them by a volatility prediction error, which needs no third state, and lets BPTT train the modulator that IDBD's meta-rate θ fixes |
| **LSTM, GRU** | gates that read the state | O(C) numbers and no binding of context to future. EF5 holds P × K bindings, each with its own lived rate |
| **NTM, DNC, memory networks** | content addressing over slots | DNC's usage decides allocation per slot. A decides the rate, lifetime and spread per association. No heads, links or allocation |

**Against EE1's certainty setting (how sure, not how changeable), at equal state:**

| | EE1 C/slot (Λ) | EF5 (A) |
|---|---|---|
| A confirmation (small surprise) | raises certainty by πk_j whatever the content; the gain falls about as 1/n | lowers changeability only if the surprise is smaller than predicted; the gain settles where surprises match their predicted spread |
| A sustained shift | with `learned` ς each contradicting moment is discounted as an outlier, so a confirmed association is slow to follow a real change. The only route out is forgetting, raised one step at a time by EE1's cached surprise E (not a recurrence) | each moment of the shift raises A, so the shift is absorbed faster, **and the association stays easier to rewrite afterwards:** it has learned that it changes |
| Lifetime over an absence | grows with confirmations: (1/a) ln(1 + Λ/Λ₀) | falls with changeability: 2S₀/e^A |
| Forecast spread | shrinks with confirmations (1/Λ) | widens with changeability over the bin's lag (V) |
| Transient uncertainty after a birth or a long gap | yes (Λ relaxes to Λ₀) | **no** (the variance is the steady state of A; §13 O2) |
| Evidence conservation | yes (Σ_j increments = π) | the eligibility conserves (Σ_j φmK_j = φm), so a spread key cannot manufacture volatility evidence |

They do not join within three lines (M, Λ, A and the read are four assignments).

---

## 7. What it learns that EE1–EE5 cannot

1. **A rate of learning that is lived, per association, and lasting.** EE1-S and the GDN arms have gains from the present context. EE1-C, EE2 and EE5-K have gains from accumulated evidence or coverage, which only ever falls with use. EE3 and EE4 have gains from context and their own write sizes. **None can learn that one association keeps changing while another does not, and keep that difference as a property of the association across gaps.** EF5 can: an association rewritten by sustained surprises stays more plastic than its neighbours under the same key, until stable stretches lower it again.
2. **Learning to learn inside the forward pass, per pair.** The same population weights give different learning rates for different pairs, because A − A₀ is lived. How quickly she updates what she expects of someone, in each kind of context, is something she can come to differ on by living with them.
3. **Change told from noise by its consequences.** The context decides ω (expected uncertainty) and μ (how much a moment teaches about change) at t − 1. BPTT trains them on whether surprises persisted, so the operation can learn in which contexts a large surprise is noise and in which it is a change, without either being named.
4. **Content that lasts because it has proved stable,** not because it was seen often (EE1-C) or was large (EE1-S): the OU lifetime is set by changeability.
5. **A forecast that widens with changeability over its horizon:** far bins widen more for changeable associations. EE1-C's spread reflects only how few confirmations there were.
6. **A momentary plasticity u** as a learned global factor on every write (X1 R4). EE1-S's gain head is its present-context relative. What is new is that u adds to a lived log-changeability rather than replacing it.

What it **cannot** do:
- count confirmations, so there is no transient certainty after a birth or a gap;
- recall one moment exactly;
- keep two values apart within one association (an old value is revised in place);
- separate change from noise within one association's history by the order of its surprises. The lag-one term would overcount on overlapping windows (§10, left out).

---

## 8. Configurations the operator chooses (nothing decided; every one trained where it can be)

| Configuration | What it sets in EF5 | Training |
|---|---|---|
| `innovation_bound` (singular evening, dilute side) | one ς with override semantics: `off` (no bound on one moment: ς ≡ 1, and the heads never see the moment); `learned` (Student-t ν per row group, ν > 1); dilute ℓ (Huber cap in (1); min(Z², ℓ²) in (2); ω_min = ℓ⁻²) | the harness's ℓ draw; at ℓ = ∞ off or learned |
| `keep_singular` (keep side) | unset, or (κ_keep, n): beyond κ_keep the gain is that of n repeats, and changeability drops by log n on the touched entries. Sub-row `keep_changeability` {lower, unchanged} (§13 O7), neither chosen | the harness's keep code at ℓ = ∞ only |
| **Keep-criterion** (the EE checklist) | a moment is singular when **|Z| ≥ κ_keep: its surprise against her own forecast in that association, normalised by the spread that association's changeability predicts.** The common statistic CCEE3 G3 asked for, with one difference that is this design's own: the same surprise is less singular in an association that has proved changeable | — |
| `volatility_bounds` (new; EE1's `certainty_bounds` analogue) | A_min caps how permanent any content can become (lifetime ≤ 2S₀e^{−A_min}); A_max caps how plastic. "none" is a value | A_min drawn {none, 1 h, 10 min}; A_max none |
| `self_write` | the factor on rows holding her features, in m (so in both writes) | {0, ½, 1} |
| `k4_write` per group (face, head, voice, words) | his groups' factor in m: whether his features write content and changeability. At 0 they still condition c (K4b) | {0, ½, 1} |
| **K4's word clause** | **This operation credits no act** (there is no act value and no model of her acts' effects). So both readings on record (w-L, learning only; w-V, learning and act value; CCH3, CCI3) are **met with his words at full weight**, `k4_write[words] = 1`. `k4_write[words] = 0`, `k4_words_input = off` and `w_other_words = 0` are **broader settings, labelled as broader** (CCEE3 G2's correction). Under reading (i), "weight" covers the per-moment weights ω, μ, u and ς: they come from the write context c_w. The forgetting rates (the OU rate and r_A) are not per-moment weights (CCEE3's ruling) | the K4 phase, as harness v5 sets it |
| `need_acts_stored` (ϑ_N) | `lived`'s source for her rows; **no effect here (no generator of her own acts)** | n/a on Seamless |
| `need_query` | need enters q only, never a key, a write, a gain or a modulator | zero, frozen |
| `absence_clock` (`own.time`) | the Δt the OU step and Ā's relaxation see on gap steps: raw, warped, or stopped | raw; a zero gap trains "stopped" |
| `partner_drain` (`mourn.drains`; a separate row) | an extra decay e^{−dΔt} on gap steps of the object named by `partner_maps`. **One map:** the lived content of the other-person rows, M − W₀ there. Whether A − A₀ there is also drained is the operator's sub-row `drain_changeability` {no, yes}: draining it would also forget how changeable he proved. Under one map the other-person rows also hold what his seat wrote about her; stated, not hidden. **Per partner:** (M, A) per partner over a shared (W₀, A₀, S₀), his alone | not drawn (CCEE3 G4) |
| `partner_maps` | one map, or per partner | identical on Seamless |
| `map_rebuild` | rewrite (M, A) under new weights by replaying the stored feature stream | n/a |
| **Erasing or overlaying** (the owed row) | **Erase side:** every later contradiction revises the association in place, at a gain set by its changeability; stable associations are erased slowly, changeable ones fast. **Overlay side: none**, since no copy survives a revision. Keep lowers changeability, so the kept content resists erasure, but it is not an archive | — |
| `seek.forecast` / L27 | not used; listed only | — |

There is no new fixed text for Claude, and no operator switch is decided.

**Arms the comparison chooses (not operator switches):** `vol_line`, MOD-const, `phasic`, `forget`, `read`, `gain_map`, `mod_sign`, `delay_source`, and EE1's `key_map` and `closing`.

---

## 9. Ablation predictions (Principle 5, written before training)

| Removed or changed | Predicted change |
|---|---|
| VOL-off (A ≡ A₀) | 2–30-s L_pred on later interactions rises most in contexts whose lived futures shifted partway through a session; first interactions about unchanged; calibration of the state read worsens per association |
| MOD-const | changeability rises after noisy stretches as much as after real shifts; L_pred worse right after noisy stretches (over-plastic); ω takes up more |
| PH-off (u ≡ 0) | little change on average; slower adaptation in the first seconds after large bin-0 innovations of either person |
| `forget = free` | carry gain across gaps no longer differs between associations with low and high A; overall carry gain about equal or slightly better, since lifetime is free |
| `read = none` | A drifts from calibration (V3's statistic off 0); L_pred about equal, coverage of the state read lost |
| `gain_map = sigmoid` | no difference beyond the seed spread (the asymptotes agree) |
| `mod_sign = signed` | if μ learns negative values anywhere, it is in rows where large surprises predict a return to baseline; otherwise equal |
| trace instead of ring | 0.5–5-s bins worse; 15–60-s bins about equal (EE1's prediction for its trace arm) |
| EE1 C/slot in place of A | better in the first minutes of a session (transient certainty), worse after sustained shifts in late interactions |
| `volatility_bounds` A_min forced at test | after long chained streams, associations that settled stiff no longer drift back; L_pred on sessions after a shift worsens |
| `keep_singular` (5, 100) forced at test | after a moment beyond 5 SD in a stable association, its forecast stays near that moment's future for the rest of the session and across gaps; later ordinary moments in that context are forecast worse |
| K = 8 | the changeability contrast between associations is lost on diverse sessions; low-entropy sessions unaffected (the brief's low-dimensional test) |
| operator rows not given to c | with s^• = 0, ℓ = 2 or a keep level forced at test, L_pred rises more than when they are inputs |

---

## 10. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file (reports) | Where in EF5 |
|---|---|---|
| Matrix fast-weight state | X3 A3 (R79, R80, R95); X1 U1 | M |
| Values filled in by what followed; event-gated retroactive write with an eligibility trace as key | X1 S8 (R22–R31); **X2 I9** (R35, R39) | the ring as an exact eligibility; the trace arm |
| Write by innovation | X3 B1 (R123–R125) | Y − M̄ in (1) |
| Evidence tempered by responsibility; graded plasticity without a schedule | **X3 B2** (R77, R78, R85) | π, the eligibility φmK; but the rate here comes from change, not count |
| **Drift volatility on evidence** (two clocks per item) | **X3 B5** (R78 CB2; R79 CC1's volatility information, and CCC1's objection that it discards within-session information) | A, and the answer to CCC1: the modulator is trained by BPTT on outcomes |
| Learned forgetting hazards per slot, log-spaced | X3 B5 (R77, R81) | the OU rate e^A/2S₀, log-spaced at birth |
| Forgetting in the variance only | X3 B6 (R86, R87) | deliberately inverted: here content reverts at a rate set by changeability, and no variance is stored |
| Elapsed-time step; a gap is one step | X3 B7 | the OU step, Ā |
| Presence as missing data | X3 B8 | m in π and in the eligibility |
| Memory carrying its own uncertainty, Q > 0 as a floor | X1 U10 (R23–R30, CF4) | Q (process noise) is now lived state; `volatility_bounds` is the floor |
| Bounded-influence weight | X3 B11 (R88, R89) | ς |
| **Low-dimensional modulation of the operation's own learning rates** | **X1 R4** (R22, R25, R27) | u (phasic plasticity) and μ |
| **Gains from broadcast modulators through a receptor matrix** | **X3 D5** (R94 CR3 receptor-typed eligibility, R95 CS6) | μ and u as heads per row group and slot (the head weights are the receptor matrix) |
| Write gated by an observed signal as learning rate | kin to X1 U3 (R31, R33) | gains from context |
| State-dependent timescale | kin to X1 U6, X2 I13 (R25, R34, R35) | A sets each association's timescale |
| Consolidation gated by how much the model changed | kin to X2 I19 (R46, R52–R54) | stability lowers A and lengthens lifetime |
| Births at zero weight | kin to X3 B13 | (M, A) = (W₀, A₀) |
| One law for both people | X3 A8 | one map, seat order |
| Population prior plus a per-pair fast part | X2 I5; X3 D4 | (W₀, A₀, S₀) against (M − W₀, A − A₀) |
| Multi-horizon likelihood; contrast; bottleneck | X3 D1–D3 | the harness loss |
| Need keys a read, never shifts a mean | X3 D6 | G_need in q only |
| Affect as reads of the operation | X3 C4 | §11, evaluation only |

**From outside the X-files** (read this round unless marked): the HGF's volatility level and volatility prediction error (Mathys 2011, 2014); volatility setting the learning rate (Behrens 2007); expected against unexpected uncertainty (Yu and Dayan 2005); the volatile Kalman filter and volatility against stochasticity (Piray and Daw 2020, 2021); three-factor rules (Gerstner et al. 2018); Backpropamine (Miconi et al. 2019, eqs. 1–5); the local-level steady-state gain (Harvey 1989, from memory); IDBD (Sutton 1992, from memory).

**New here:**
- per-association changeability as the second state of a fast-weight map, written by a three-factor rule whose eligibility is the late-write ring, whose postsynaptic term is a volatility prediction error, and whose third factor is a learned context head;
- the steady-state Kalman gain at that changeability as the write gain;
- the OU identity tying each association's lifetime and spread to its changeability.

**Left out, deliberately:**
- **the transient variance** (EE1-C's certainty): a fourth assignment. The join with EE1-C is refused at three lines;
- **the volatility's own uncertainty** (the HGF's σ₃): a fourth line; μ stands in for its precision weighting;
- **a lag-one innovation term** (Mehra's whiteness criterion, as a second way to tell change from noise): on far bins consecutive windows overlap by up to 99.8 %, so it would read every association as changing. A lag of one window would need a ring of innovations;
- **time since an association was last touched** (it would let the gain rise after a long unobserved stretch): a fourth state;
- **a stochasticity state** (Piray and Daw's second latent): ω is a head, not a state;
- **Hebbian (correlational) plastic terms and their clip** (Backpropamine eq. 2): every write here corrects an error;
- **a delta write form:** per-entry gains break the no-reflection bound (CCEE1 on EE3);
- **a signed modulator by default:** kept as an arm.

---

## 11. What of the state could reach Claude (named, nothing decided)

- **Ā at her present key:** how changeable she has found what she expects now, per row group;
- **u:** how plastic she is now;
- **μ ⊙ [(ςZ)² − 1] at the present writes:** how far the present runs beyond what she expected to be possible (Yu and Dayan's unexpected uncertainty, as a read, not a named variable);
- **V(k⊙k):** the spread of her present forecast;
- the living share ‖(M − W₀)k‖ and ‖(A − A₀)k‖.

They drive nothing inside the operation. Whether any is offered to the coupling is the operator's (`send_snippets`, K9, Q36). `seek.forecast` / L27 is listed, not wired. No numbers or words are proposed for Claude's prompt.

---

## 12. Relation to the other EF designs and joins (each at most three lines)

- **EF1's code base:** EF5 is `second = vol` beside `size` and `cert`. It needs `vol_write`, `drift_read` and V1–V7, and nothing else.
- **EE5-K (EF2):** EE5's coverage row could be replaced by a changeability row of its delta values. That is not offered here, because a delta form with per-entry gains loses its bound (§1).
- **EF4 (a new cause instead of overwriting)** is the overlay side EF5 lacks. A high A means "rewrite this association fast". A new-cause logit would mean "start another one". They do not join within three lines (M, A, births and the read).
- **EF6 (bootstrapped discounted futures):** EF5's line (2) applies to any per-entry correcting write. On EF6's map, changeability would set the TD gain per association.

---

## 13. Objections I can see now, each with a repair

- **O1. Changeability and noise are confounded in the volatility prediction error** (CCC1 on R79; Piray and Daw 2021). *Repair:* the split is made by two learned heads (ω for expected uncertainty, μ for how much a moment teaches about change), trained by BPTT on whether surprises persisted (§4.4). It is measured by the logged correlation of A with later persistence. MOD-const tests whether the learned third factor is needed. If A does not track persistence at the gate, the design is scored as VOL-off.
- **O2. The variance is the steady state of A, so the gain does not rise after an association goes unobserved for a long time.** In a full filter the prior variance would grow with the time since its last observation. *Repair within three lines:* the OU step reverts the content of changeable associations over the same stretch, so stale content is not over-trusted; Ā relaxes toward A₀, which the data can set high if absences should reopen learning. *What is not repaired:* a stable association reopened after a long absence learns at its stable rate. That is the price of the state choice, stated against EE1-C, which has the transient.
- **O3. A single extreme moment could raise A without bound under "off"** (no ς). *Repair:* none of a moment's own weighting is learned (the heads are from t − 1, V6), so "off" truly means no bound. The state is limited by the operator's `volatility_bounds` (which can be "none") and a numerical clamp at |A| = 30 whose share is logged. At that clamp the gain is 1 and the content reverts within one step, so nothing is NaN.
- **O4. μ may collapse to 0,** reducing EF5 to VOL-off without saying so. *Repair:* the gate's alive condition (median μ > 10⁻³, A − A₀ spread above 0). If it collapses, EF5 is reported as VOL-off.
- **O5. The slot write is a smoother of slot means unless keys are sharp** (CCED1 ED4-S1). *Repair:* T initialised for about 2 slots in support; key support logged; the alive condition median ≤ 3.
- **O6. OU forgetting within a session may erase useful fast-bin content of changeable associations.** *Repair:* `forget = free` at the gate, and a full run by trigger if it wins.
- **O7. The keep side's "lower A by log n" is a semantic choice.** *Repair:* it is the operator's row with override semantics, written as "counts as n moments for content, and its association is held n times longer". Its alternative, keeping the gain only and leaving A to learn, is a value of the same row: `keep_changeability` {lower, unchanged}. Neither is chosen.

Nothing was trained, simulated or run on data, no operator switch is decided, and no fixed text for Claude is proposed.
