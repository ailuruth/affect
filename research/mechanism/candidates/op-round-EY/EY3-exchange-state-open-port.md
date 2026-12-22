# EY3: the exchange state with a port that can open, rotations that last, and its body join

Designer EY3, round EY, 2026-12-22. Slot: the EY3 row of op-round-EY/00-brief.md; deepens EX3 (op-round-EX/EX3-port-hamiltonian-state.md). Hosted as **[P-EY3]**, superseding [P-EX3], on v10.10 (EY1, written in parallel and not read; §12 says what is needed). **PH** is the main setting, **PH-u** the own-source cell, **ph·𝒮** the join with EW5's body. **Nothing was trained, simulated or opened; no data was read.**

## Count and length, first

- **Equations: three display lines per setting, each one assignment** (a tuple counts as one, CCES1's R-S1).
- **PH is longer than its parent EX3: 354 against 267, +87 tokens on every footing.** Of these, 37 write out two definitions EX3 kept in its where-list (shr, and the encoder ξ). The other 50 are the split step and the pair (J, R). No repair of the port, the gradient or the drain adds a token.
- **Counting convention:** CCEH1's `len.py`, unchanged, labels included. PH: R sym. = weak + 20, R wr. = R sym. + 83. Join: weak = displayed − 27, R sym. = displayed + 20, R wr. = displayed + 103, as EW2 counts J-sm·𝒮. A private count, not evidence.

| Setting | Lines | Weak / R sym. / R wr. | Against | State rules |
|---|---|---|---|---|
| **PH** | (1) 180, (2) 117, (3) 57 | **354 / 374 / 457** | EX3 267 / 287 / 370: **longer, +87**; J-sm (EW2) 312 on R wr.: +145 | 1 |
| **PH-u** (cell) | 180, (2·u) 165, 57 | 402 / 422 / 505 | PH: +48 | 1 |
| **ph·𝒮** | (1·𝒮) 394, (2) 117, (3·n) 137 | **621 / 668 / 751** | J-sm·𝒮 612 on R wr.: longer, +139; first exact count (the critics estimated about 670 from EX3's shorter lines) | 2 |

## The three equations

$$
\textbf{(1) exchange and loss}\qquad \big(J_t,\ R_t\big)=\Big(I_2\otimes(PQ^{\top}-QP^{\top})+\Omega\otimes B^{\top}\mathrm{diag}(\omega_t)B,\ \ C^{\top}\mathrm{diag}(\rho_t)\,C\Big),\quad \omega_t=\mathrm{shr}\big(g(s^{\circ},s^{\bullet})-g(s^{\bullet},s^{\circ})\big),\quad \mathrm{shr}(a)=a-\operatorname{clip}(a,-1,1),\quad \rho_t=\big[f(s^{\circ});\ f(s^{\bullet});\ k(s^{\circ},s^{\bullet})+k(s^{\bullet},s^{\circ})\big]_+,\quad s^r=[x^r_{t-1};\ \xi^r_t],\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big)
$$

$$
\textbf{(2) step}\qquad x_t=\bar x_0+e^{-r_{\min}\Delta t_t}\Big((I+\Delta t^{f}_tR_t)^{-1}\,\mathrm{cay}(\Delta t^{f}_tJ_t)\big(x_{t-1}+\Delta t^{f}_t(1-\|x_{t-1}\|^2)\,v_t\big)-\bar x_0\Big),\quad \mathrm{cay}(K)=(I-\tfrac12K)^{-1}(I+\tfrac12K),\quad v^r_t=\tfrac{5}{\sqrt{32}}\tanh(W\xi^r_t)
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,x_t;\ \xi^{\circ}_t;\ \xi^{\bullet}_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**The own-source cell PH-u** replaces line (2) only:

$$
\textbf{(2·u) step with an own source}\qquad x_t=\bar x_0+e^{-r_{\min}\Delta t_t}\bigg(\big((1+\Delta t^{f}_t\lambda)I+\Delta t^{f}_tR_t\big)^{-1}\Big(\mathrm{cay}(\Delta t^{f}_tJ_t)\big(x_{t-1}+\Delta t^{f}_t(1-\|x_{t-1}\|^2)\,v_t\big)+\Delta t^{f}_t\lambda\,(u;u)\Big)-\bar x_0\bigg),\quad \mathrm{cay}(K)=(I-\tfrac12K)^{-1}(I+\tfrac12K),\quad v^r_t=\tfrac{5}{\sqrt{32}}\tanh(W\xi^r_t),\quad \lambda=[\tilde\lambda]_+
$$

**The join ph·𝒮** keeps line (2) above and replaces (1) and (3). The body's strings and the need-keyed read are EW2's (1·𝒮) and (3·n), copied by script, with x_t for z_t.

$$
\textbf{(1·𝒮) exchange, loss and body}\qquad \big(J_t,\ R_t,\ b_t\big)=\Big(I_2\otimes(PQ^{\top}-QP^{\top})+\Omega\otimes B^{\top}\mathrm{diag}(\omega_t)B,\ \ C^{\top}\mathrm{diag}(\rho_t)\,C,\ \mathcal S_{\Delta t^b_t}\big(b_{t-1};\,\hat g_t,\,\mathbb 1^{\rm gap}_t\big)\Big),\quad \omega_t=\mathrm{shr}\big(g(s^{\circ},s^{\bullet})-g(s^{\bullet},s^{\circ})\big),\quad \mathrm{shr}(a)=a-\operatorname{clip}(a,-1,1),\quad \rho_t=\big[f(s^{\circ});\ f(s^{\bullet});\ k(s^{\circ},s^{\bullet})+k(s^{\bullet},s^{\circ})\big]_+,\quad s^r=[x^r_{t-1};\ \xi^r_t],\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\quad \hat g_t=\big[\hat g^{\circ}_t;\ \hat g^{\bullet}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

$$
\textbf{(3·n) need-keyed read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,x_t;\ \xi^{\circ}_t;\ \xi^{\bullet}_t;\ \mathbf 1_r\,]+\Pi_d\big(x_t\odot(q_t-q_t\big|_{\hat d=0})\big)\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad q_t=\mathrm{nrm}\big(W_k\big[\xi^{\circ}_t;\ \xi^{\bullet}_t\big]+W_d\,\hat d_t\big),\quad \hat d_t=\big[\theta-b_t\odot e^{-T_a\odot\ell(\hat g_t,0)}\big]_+
$$

### Where-list (EX3's holds, except where marked ▲)

- **State.** x = [x°; x•] ∈ ℝ^{2×16}: her seat, and her running model of him in the same coordinates under the same weights. Carried across gaps, in fp64 ▲. H(x) = ½‖x‖² is the stored quantity; it is in no loss, read or act.
- **Inputs.** ξ^r ∈ ℝ³²: E is J-sm's causal convolution over 8 frames, one window per seat, cleared at gaps; exactly 0 for an absent seat.
- **J_t, lossless part.** P, Q ∈ ℝ^{16×4}; Ω = [[0, 1], [−1, 0]]; B ∈ ℝ^{8×16}; ω_t ∈ ℝ⁸.
- **R_t, loss.** C ∈ ℝ^{40×32} stacks I₂ ⊗ L (L ∈ ℝ^{16×16}) and [1, −1] ⊗ B; ρ_t ∈ ℝ^{40}, at least 0, with exact zeros.
- **Gates.** f: 48 → 64 → 16, one MLP for both seats. (g, k): one MLP 96 → 64 → 16, split 8/8.
- **Drive.** W ∈ ℝ^{16×32}, no bias, so ‖v‖ ≤ 5 s⁻¹ and v^r = 0 at ξ^r = 0.
- ▲ **Step.** The lossless part and the loss are applied one after the other: a Cayley rotation, then backward Euler (§2).
- ▲ **Backward of shr:** the identity. In code `a - a.clamp(-1, 1).detach()` (§1). ρ keeps EW5's `DeadZone` (β = 10).
- ▲ **Durations.** 0.1 s on every real frame, whatever the stance. Only gap seconds pass through `W.own_time`.
- **Birth, pull, floor.** x₀ = x̃₀/max(1, ‖x̃₀‖); x̄₀ = x₀ at pull on, 0 at pull off; r_min the permanence-floor row. All levels are the operator's.
- **PH-u.** u ∈ ℝ¹⁶ with ‖u‖ ≤ 1/√2, the same in both seats so that one law still serves both people; λ ≥ 0 in s⁻¹. 17 parameters.
- **ph·𝒮.** b ∈ (0, 1)⁸, her body, stepped by `engine.body.law.BodyLaw`. Π_d ∈ ℝ^{256×32}, W_k ∈ ℝ^{32×64}, W_d ∈ ℝ^{32×8}. Nothing carried reads the lack.

### In words

- Two copies of one learned system stand side by side, one driven by her readings and one by his. Each turns its content over and loses some of it at rates that depend on where it is.
- They touch through a learned port. It can pass content across without losing any, or wear the difference down.
- The port starts shut and awake: it does nothing yet, but training can feel which way it would help to open it.
- What turns or crosses is no longer worn away by the arithmetic. Only the learned loss, or the operator's floor, removes anything.

---

## 1. A port that can open

### 1.1 Why the obvious repair is not enough

EX3's ω = shr(g − g′) is exactly 0 with zero derivative for |g − g′| < 1. The critics asked for "the surrogate ρ already has, on both edges". That surrogate is σ(10·z). **At the middle of the zone it passes 2σ(−10) = 9.1·10⁻⁵ of the gradient.** The port would be open to training in name only, and the small gradient would be swamped in the trunk that g shares with k.

**Repair:** pass the gradient through unchanged. shr(a) = a − clip(a, −1, 1), with the clip treated as a constant in the backward pass (the straight-through estimator).

### 1.2 What this guarantees

Write a_p = g_p(s°, s•) − g_p(s•, s°). From §6's adjoint, with m = z + w (the state before and after the rotation) and a the adjoint vector there:

> ∂ℒ/∂ω_p = ½h·[(Ba°)_p(Bm•)_p − (Ba•)_p(Bm°)_p]

This is generally nonzero at ω = 0.

- **P1 (a shut port is stationary only when opening does not help, to first order).** With the identity backward, g receives ∂ℒ/∂ω itself, open or shut. So if every a_p stays inside the zone and g's expected update is zero, then no change of g changes the expected loss to first order through ω *as if there were no threshold*. *Proof:* g's gradient is then E[Σ_p ∂ℒ/∂ω_p·∂a_p/∂θ_g], which is the derivative of the expected loss of the threshold-free port at ω = 0. ∎
- **P2 (it opens to the side that helps).** For a single gate output, gradient descent moves a_p against ∂ℒ/∂ω_p; when it crosses ±1, ω_p has the sign that lowers the loss to first order. A crossed gate is pushed back if the sign reverses.
- **Limits.** The estimator is biased: inside the zone the true derivative is 0. P1 concerns first order, the current B and the other weights as they stand. Neither says training will open the port.

ρ keeps `DeadZone`. A one-sided gate with an identity backward would keep being pushed further below 0 and reopen late; ω has two sides, so this does not happen to it. The share of loss gates deeper than 0.5 below 0 (surrogate weight below 0.007) is printed as `ph.loss_stuck`.

### 1.3 Start, and whether one gate is long enough

- **Start.** g's output layer is scaled once, on the first training batch, so that RMS(a) = 1/3. If a were Gaussian, 0.3 % of values would then be open. This is shut, but not at the edge, so an open port at the end was learned and not inherited. Rows of B start at unit norm.
- **Own optimiser group for g's output layer:** learning rate × 3, no weight decay (decay would pull the port shut).
- **Reach (an upper bound on speed, not a prediction).** Under Adam each output weight moves at most about one learning rate per step, so a_p moves at most lr·‖Δφ‖₁, where Δφ is the change of the 64 hidden units when the seats are swapped. At a mean |Δφ| of 0.1 and distance 1, that is 521 steps at 3·10⁻⁴ and 174 with the group's × 3. A gate has about 760–1,520 steps. Without the group, a slow port could miss the gate.

### 1.4 The alive bar, and how each outcome is read

Two figures, on validation real frames, at the end of the gate. Neither reads a loss; neither is chosen by one.

| Figure | Definition | Bar |
|---|---|---|
| `ph.open_share` | share of (frame, channel) with ω ≠ 0 | ≥ 5 % |
| `ph.port_moves` | RMS of the tick's change when ω is set to 0 on that one tick, over the RMS of ‖x_t − x_{t−1}‖ | ≥ 1 % |

| Main run | What follows |
|---|---|
| both bars met | cells (a) and (e) are read as written in §9 |
| a bar missed | (e) prints **"not tried"**, never "not needed"; (a) prints "tests the lossy exchange only". The **open-start arm** runs: PH with RMS(a) = 2 at birth (about 62 % open if Gaussian), at gate scale |
| open-start arm: open at birth, below the bar at the end | **a real negative:** a port that was open was shut by training. "Lossless exchange not used on this data" |
| open-start arm: stays open | PH and (e) are both rerun from the open start at gate scale, and (e) is read there |

The same two figures are printed for the lossy exchange (k), whose surrogate weight at 0 is one half; if it fails its bar, (f) prints "not tried".

---

## 2. A step that keeps rotations, with its own bound

### 2.1 The step

With h = Δt^f, room = 1 − ‖x_{t−1}‖², and no floor:

> z = x_{t−1} + h·room·v, w = cay(hJ)z, y = (I + hR)⁻¹w.

EX3 solved (I − h(J − R))y = z in one piece. That damps a rotation although no loss is open. Here only R can remove anything.

### 2.2 Proofs (one step, any weights; by hand)

- **B1 (well defined).** I − ½hJ has eigenvalues 1 − iμ with μ real, so it is invertible for any h. I + hR is symmetric with eigenvalues at least 1.
- **B2 (the ball).** ‖x_t‖ ≤ 1 for ever, for h = 0.1 s on driven frames and **any h on undriven ones**. *Proof.* If ‖x‖ = s ≤ 1, then ‖z‖ ≤ s + 5h(1 − s²) ≤ 1, because 5h(1 + s) ≤ 1 at h ≤ 0.1. J is skew, so cay(hJ) is orthogonal and ‖w‖ = ‖z‖. ‖(I + hR)⁻¹‖ ≤ 1. The pull is a convex combination of two points of the ball. ∎
- **B3 (lossless means lossless).** With v = 0 and ρ = 0, ‖y‖ = ‖x‖ exactly, at any h, whatever S and ω are.
- **B4 (the account, exact):**

> H(x_t) − H(x_{t−1}) = h·room·(x_{t−1} + ½h·room·v)ᵀv − h·yᵀRy − ½h²‖Ry‖²

  Supply minus loss. EX3's third term, ½‖Δx‖², which charged rotations for turning, is gone.
- **B5 (what crossed, exact).** With m̄ = (z + w)/2 and K = Bᵀdiag(ω)B, the rotation raises her seat's H by exactly h·m̄°ᵀK m̄• and lowers his by the same. It is 0 when ω = 0.
- **B6 (no false rests).** At v = 0 and any h > 0, y = x if and only if Jx = 0 and Rx = 0. *Proof.* If y = x then ‖(I + hR)y‖ = ‖w‖ = ‖y‖, so yᵀRy = 0 and Ry = 0. Then w = y = x, so cay(hJ)x = x, so Jx = 0. The converse is direct. ∎
- **B7 (the floor keeps its meaning).** At pull off, over an absence of D seconds of clock, ‖x_D‖ ≤ e^{−r_min D}‖x‖ exactly, on any grid. *Proof.* Each tick is non-expansive at v = 0 and then multiplies by e^{−r_min Δt}. ∎

**Not guaranteed.** Two pasts can separate inside the ball, because the gates read x. Gradients through the gates on real frames have no useful bound (§6.3). With pull on and a floor above 0, the pull can add quantity.

### 2.3 A shorter way to see the exchange

Write ψ = x° + i·x• ∈ ℂ¹⁶. Then Jx is (S − iK)ψ, with S = PQᵀ − QPᵀ real and skew and K real and symmetric. So S − iK is skew-Hermitian, and **the whole lossless part is one 16 × 16 unitary map**. Turning over inside each seat is the real part; passing between her and him is the imaginary part. The code solves this 16 × 16 complex system instead of a 32 × 32 real one.

### 2.4 What is and is not held over a long absence

Undriven, "moves", floor 0. The grid is EX3's doubling grid.

| Content | EX3 (backward Euler) | This file | Status |
|---|---|---|---|
| in ker S, with ω = 0 and ρ = 0 there (EX3's held set) | exact, any length | **the same** | proved (B6) |
| turning or crossing, with no loss open on the way | shrinks: about 3 % left after 1,000 s at 0.01 rad/s (CCEX1) | **total size kept exactly** | proved (B3) |
| … the size of each turning pair separately | shrinks | kept if J is constant over the absence; otherwise only the total | proved |
| … *where* on its circle | — | follows the grid, not true time, once θ·h exceeds about 1 | §2.5 |
| anything on an open loss gate ρ | shrinks by 1/(1 + hρ‖c‖²) per tick along c | the same | by the form |
| with a floor above 0 | fades at least at r_min (pull off) | the same (B7) | proved |
| whether training uses any of this | — | — | **open** |

**Label for the settings table:** "over an absence at floor 0, resting content is held exactly; turning content keeps its size but not a clock-true position; only an open loss gate or the floor removes anything."

### 2.5 Two things the grid changes

1. **The angle runs on a logarithmic clock.** A tick of length h turns a pair of rate θ by 2·atan(hθ/2), at most half a turn. On ticks that double, the total angle grows by about half a turn per doubling once Dθ is large. So the angle after an absence depends smoothly on its length, coarsely for long ones. It is also trainable: the angle's sensitivity to θ is at most **9/θ however long the absence**, against D for the true rotation. *Proof.* With u_k = h_kθ/2 it is (2/θ)Σ u_k/(1 + u_k²). The doubling ticks with u ≤ 1 sum to at most 2, those with u > 1 to at most 2, and the last cut tick adds at most ½. ∎ (For J constant over the absence.)
2. **Long ticks can keep what the true flow would lose.** If a pair turns and only one of its two axes is lossy, the true flow drains both axes in time. A tick with hθ ≫ 1 is nearly a half turn, which returns each axis to itself, so the lossless axis is barely fed into the loss. The grid therefore holds some content that continuous time would not.

Both are properties of the learned absence, since training runs on the same grid. Neither is a claim about real time. Cell **(g)** (EX3's undivided step) and the finer grid `ph.grow` = 1.25 test whether they matter.

### 2.6 Why this integrator

| Option | Verdict |
|---|---|
| EX3's backward Euler in one piece | bounded, but damps every rotation; kept as cell (g) |
| Cayley on J − R in one piece (CCEX1's suggestion) | non-expansive, but at long ticks a strong loss gives nearly −x instead of 0 |
| exact exponential of the rotation | also norm-keeping and clock-true; but its sensitivity grows with D, and each long tick costs tens of squarings |
| **Cayley for J, backward Euler for R** | bounded by B2, rotations kept, strong losses removed, two small factorisations |

---

## 3. The own-source cell, PH-u

EX3 forbids growth of the total in an absence. CCEX3 offered a learned source that lifts this and ruled the property a context note, not a question. Adopted as a **cell**.

- **Bound.** ‖x_t‖ ≤ 1 still holds, for any λ ≥ 0 and any h on undriven ticks, and under B2's condition on driven ones. *Proof.* The symmetric matrix (1 + hλ)I + hR has all eigenvalues at least 1 + hλ, and its right side has norm at most ‖w‖ + hλ‖(u; u)‖ ≤ 1 + hλ. ∎
- **It can grow with nobody there.** From x = 0, ξ = 0, one tick gives hλ((1 + hλ)I + hR)⁻¹(u; u), which is not 0 when λ > 0 and u ≠ 0.
- **λ = 0 is PH exactly**, and the dead zone makes 0 reachable. λ̃ starts at 0.01 s⁻¹, above 0, for the reason in §1; its movement is printed, and "λ closed" is a result.
- **What it costs.** B3, B4 and B6 no longer hold: every resting state is pulled toward one learned balance, so the held sets go. Where the balance lies depends on the tick length unless Ju = 0.
- **Labels.** "u comes from recordings of other people." "Not a level of `ache.ages`: it is a drift of the state, not a lack, and it has no level at which it is enough."
- **What would refute it:** PH-u no better than PH after absences. Then the no-growth property cost nothing on this data.

---

## 4. The his-only drain, with his half of the window

One operation on one tick, between two frames or at a gap:

1. x• ← x₀•·min(1, √(1 − ‖x°‖²)/‖x₀•‖), which is 0 if x₀• is 0; x° is untouched bit for bit.
2. **His half of E's 8-frame window is cleared**, values and validity, as at a gap. Her half stays. This is possible because E runs per seat.
3. In ph·𝒮, her body's past intake from him is a separate row: EU2's two forms, offered, none chosen.

**After it,** nothing carried in his seat or his window depends on his past frames (`ph.drain_blind`: two lives that differ only in his frames before the drain, with x° copied from one to the other, give equal outputs on the next frame). This checks the code on untrained copies.

**Two levels, neither chosen:**

| Level | What happens next |
|---|---|
| port free | if ω or k is open, her seat starts exchanging with the emptied one at once and can lose content into it |
| port shut for **8 real frames** | ω = 0 and k = 0 until his window has refilled; the count pauses in a gap |

**Labels beside the operator's row:** "It empties her running model of him. What he has already changed in her seat remains." "Emptying his seat enlarges the shared room 1 − ‖x‖², so her next inputs write harder." "Her body keeps what he changed unless its own drain is also used."

---

## 5. ph·𝒮: the join with the body

- **Construction.** Line (1·𝒮) computes (J, R, b) as one tuple. Line (2) is unchanged. Line (3·n) tilts the read of x by her lack.
- **B1–B7 hold word for word**, because neither J, R, v nor the durations read b, the lack or the key. **The body is outside the stored quantity.**
- **EW5's U1–U4 hold for b.** When nothing is short, the key equals its twin and the read is PH's bit for bit (`nest.phs_ph` at W_d ≡ 0).
- **Why it is needed.** PH has no need. Its room 1 − ‖x‖² is saturation, not satiation. The body supplies what Principle 6 asks for: a level at which it is enough, and a pull that ends there.
- **One stance per stream** covers x and b in training. Live, the operator's change applies from the next absence and is logged.
- **Ladder.** EX2's `ladder_share`; read group: Π_d, W_k and Π's x-columns. The walk is printed at the end of the full run.
- **Cells at 40 carried numbers:** **V-N-ph** (the lack from another stream, `need.derange`) and **PH at two seats of 20**. The need-keyed claim stands only if ph·𝒮 beats both by more than the seed spread on lives of at least 4 interactions.
- **Capacity check.** The read's key has 32 numbers and x has 32, so x ⊙ (q − q⁰) is defined as in J-sm·𝒮.

---

## 6. The solve, its adjoint and gradients over gaps

### 6.1 Forward, per tick and stream

(I − ½h(S − iK))w = (I + ½h(S − iK))z in ℂ¹⁶ by LU; then (I + hR)y = w in ℝ³² by Cholesky. Both in fp64 on every tick, so no tick changes precision. The gates and the drive are fp32.

### 6.2 Adjoint (written out; it reuses both factorisations)

Given λ_y = ∂ℒ/∂y, in this order:

> λ_w = (I + hR)⁻¹λ_y; a = (I + ½hJ)⁻¹λ_w; λ_z = (I − ½hJ)a
>
> ∂ℒ/∂ρ_m = −h(Cλ_w)_m(Cy)_m; ∂ℒ/∂J = ½h·a(z + w)ᵀ, projected on S's and K's forms; ∂ℒ/∂ω_p as in §1.2

(I + ½hJ) is the transpose of the matrix already factorised. ‖λ_z‖ ≤ ‖λ_y‖ exactly, so **with the gates held, the backward pass cannot grow at any h**. The gradient into C follows from ∂ℒ/∂R = −½h(λ_w yᵀ + yλ_wᵀ).

### 6.3 A defect of EX3 that no critic named: long ticks swamp the clip

Every parameter-side gradient carries the factor h. On the last ticks of a day, the longest gap in training, h is about 3·10⁴ s, against 0.1 s on a frame. For an open gate the solve's own shrinking offsets this. **For a shut loss gate it does not:** the forward effect is 0, but the surrogate passes up to half of −h(Cλ_w)(Cy). One long gap could then use up the whole gradient clip and silence every other stream. S has the same factor along the directions it holds.

**Repair (a backward rule; 0 tokens; forward unchanged):**
- On gap ticks, the cotangents of ρ, ω, S, B, L (and λ, u in PH-u) are multiplied by min(1, 10 s/h). No gap tick then weighs more than ten seconds at the same rates. The sign of each tick's contribution is unchanged; **the sum is no longer the exact gradient of the loss**, and this is labelled.
- On gap ticks the gates read x through a stop-gradient. The state's cotangent across a gap is then exactly §6.2's and cannot grow. What is lost is the credit for *how x sets the gates during an absence*.
- `ph.gap_grad_share` prints how much of each parameter group's gradient comes from gap ticks, with and without the weight.
- **On real frames** the full gradient is kept. If the global clip scales a step by less than 0.1 on more than 20 % of the steps between 5 % and 10 % of the gate, every PH run in the block restarts with the stop-gradient on real frames too. The rule reads no loss.

10 s, 0.1 and 20 % are engineering, fixed before any run, never by loss.

---

## 7. Forward pass

```python
# M = B streams; x [M,2,16] fp64; xi [M,L+1,2,32] with slot L = 0 (absent); pl: the owner's Plan, per-stream ticks [M,K]
def gen(x, xi, gap):                                             # gates fp32; gap [M] bool
    xg = where(gap[:, None, None], x.detach(), x).float()        # 6.3
    s  = cat([xg, xi], -1)                                       # [M,2,48]
    a  = GK(cat([s[:, 0], s[:, 1]], -1)); b = GK(cat([s[:, 1], s[:, 0]], -1))         # [M,16] each
    d  = a[:, :8] - b[:, :8]
    om = d - d.clamp(-1, 1).detach()                             # [M,8] shr, identity backward
    rho = DeadZone.apply(cat([F(s).flatten(1), a[:, 8:] + b[:, 8:]], -1), 10.)        # [M,40]
    return om, rho
def tick(x, xi, h, dr, pad, gap, zb, r_min):                     # h, dr [M] seconds of flow and of clock
    w8 = where(gap, (10. / h.clamp_min(1e-9)).clamp_max(1.), 1.)                      # gradient weight, 6.3
    om, rho, S, Bx, Cx = (gscale(t, w8) for t in expand(*gen(x, xi, gap), P @ Q.T - Q @ P.T, B, C()))   # -> [M,...] fp64
    v = 5 / 32**.5 * tanh(xi @ W.T).double()                     # [M,2,16]; 0 where absent
    z = x + h[:, None, None] * (1 - x.pow(2).sum((1, 2), keepdim=True)) * v
    U = torch.complex(S, -einsum('mpi,mp,mpj->mij', Bx, om, Bx)) * (h / 2)[:, None, None]    # [M,16,16] = h/2 (S - iK)
    psi = torch.complex(z[:, 0], z[:, 1])[..., None]             # [M,16,1]
    w = solve(eye(16) - U, psi + U @ psi)[..., 0]                # LU; unitary
    A = eye(32) + h[:, None, None] * einsum('mki,mk,mkj->mij', Cx, rho, Cx)
    y = cholesky_solve(cat([w.real, w.imag], -1)[..., None], cholesky(A)).view_as(x)
    y = where(gap[:, None, None], y * (norm(x) / norm(y).clamp_min(1e-300)).clamp_max(1.), y)   # rounding only: never above ||x||
    c = exp(-r_min * dr)[:, None, None]
    return where(pad[:, None, None], x, c * y + (1 - c) * zb)
def chunk(bt, st, Wh, cfg):                                      # one [P-EY3] setting
    xi = cat([E(st.win, bt.xo, bt.xb), zeros(M, 1, 2, 32)], 1); X, x = [], st.x
    pl = Wh.tick_plan(bt, cfg, part='x')                         # doubling grid from durations only
    for k in range(pl.src.shape[1]):
        x = tick(x, xi[arange(M), pl.src[:, k]], pl.df[:, k], pl.dr[:, k], pl.pad[:, k], pl.src[:, k] == L, zb, r_min); X.append(x)
    xf = take(stack(X, 1), pl.frame_tick).flatten(2).float()     # [M,L,32] at real frames
    return D(vib(Pi(cat([xf, xi[:, :L].flatten(2), seat], -1))), kappa, phi), st.replace(x=x, win=E.window(bt))
```

29 lines. The norm line is skipped in PH-u. `gscale(t, w)` is the identity with its gradient multiplied by w. Under "only fades" the plan gives one gap tick with h = 0, so x is returned as it was, up to the floor. ph·𝒮 adds EW2 §9's body and port lines with EX2's shape contract.

---

## 8. Training

- **Data.** Seamless Interaction **train** split: both people's 65 cleaned channels (face 52, head 3, voice 9, words 1) and validity per 100 ms, as training/data/README.md and the parents describe. Lives are chained by the harness with labelled synthetic gaps (0 with probability 0.1, else log-uniform from 10 s to 1 day). Similar real interaction data with the same features may be added.
- **Objective.** L_pred, the harness's masked Gaussian NLL of both people's observed features 2–30 s ahead, plus the VIB term. Nothing else, in any setting: no penalty on H, loss, exchange, source, body or lack.
- **Settings.** AdamW, learning rate {3·10⁻⁴, 10⁻³}, batch 64, 600 frames, cosine to 10 %, clip 1.0, state detached between chunks, reset only at a birth.
- **Start.** As §1.3; S small; losses spanning 0.01–10 s⁻¹ with f's bias slightly positive; Π's x-columns × 10; x̃₀ = 0; W_d as its module sets it.
- **Why this serves the Principles.** The state holds only what in the lived past helps forecast either person's next half minute (2). He is read through her own body map and by her own law (3). No label (1), one objective (10), no term that rewards his expressions (6). In ph·𝒮 the need is satiable by its form.

## 9. Cells, with refuting outcomes written before any run

Equal state (32 numbers) unless marked. "Loses" means worse held-out L_pred on lives of at least 4 interactions by more than the seed spread. No cell or level is chosen by loss.

| Cell | Change | What refutes the claim |
|---|---|---|
| **(a) no port** | B = 0 | PH does not beat it: exchange is idle |
| **(a′) two separate seats** | B = 0, and each seat has its own room 1 − ‖x^r‖² with ‖v^r‖ ≤ 5 | (a) does not beat it: the shared room carries nothing |
| **(b) his input shuffled** | his ξ in (1) and (2) from another stream (`need.derange`); (3) keeps his own | PH does not beat it: the state holds nothing about this partner |
| **(c) state-blind gates** | f, g, k read ξ only | PH does not beat it: a selective SSM with a saturating input is enough |
| **(d) no form** | ρ of either sign, J unconstrained, radius projected to 1 | (d) wins: the form costs accuracy. It ties without failures: the form buys nothing in practice |
| **(e) lossy port only** | ω = 0 | tie **with §1.4's bars met**: lossless exchange not needed |
| **(f) lossless port only** | k = 0 | tie with k's bars met: lossy exchange not needed |
| **(g) EX3's step** | backward Euler on J − R in one piece | tie: keeping rotations buys nothing; return to EX3's shorter line |
| **GRU-32** | 16 per seat, same ξ and gaps | GRU ≥ PH: a gated cell is enough |
| **J-sm** | from EW2's block, or + 2.7 | J-sm ≥ PH: drop PH, after one level with gate width 256 |
| *beside:* **PH-u**; open-start arm (only by §1.4); room = 1 with the radius projected; `ph.grow` 1.25 | | as §3, §1.4, EX3 §8 |

**When the line should end.** If (a) and (c) both tie with the bars met, PH is two gated cells and adds nothing to the record: drop it.

**Held-set claim.** Refuted if, on validation absences over 1 h under "moves" at floor 0, x keeps less than 5 % of its spread across streams. Total size is not enough here: B3 can keep the size while every stream lands in one place.

**A correction to the record.** EX3 and the critics call (c) a *linear* selective SSM. It is linear only on undriven ticks: the room 1 − ‖x‖² still reads the state.

**Diagnostics (validation only, read by nothing):** B4's terms; B5's crossing; the shares of ω = 0 and ρ = 0; `ph.loss_stuck`; `ph.grad_ratio`; `ph.gap_grad_share`; `ph.drain_rescale`. The crossing describes her model. It is not an estimate of anyone's influence.

## 10. Size and price, derived

**Parameters.** PH 92,160, as EX3: E 54,336; Π 25,344; the step 12,480. PH-u + 17. **ph·𝒮 171,680** (+ body 69,024, W_k 2,048, W_d 256, Π_d 8,192). The harness's VIB and D_θ come on top. **State:** 32 numbers (40 in the join), plus E's window of 784. **Inputs:** both people's readings and validity per 100 ms. **Outputs:** (μ, σ²) per person and horizon.

**Work per tick and stream (multiply-adds):** gates 22 k; K and R 10 k; complex LU with its solves 8 k; Cholesky with its solves 7 k; drive 1 k: **about 48 k forward**, about 60 k for the adjoint. Live, with E and Π: about 0.2 M per frame.

**Ticks.** n = ⌈log₂(D/0.1 + 1)⌉: 7 at 10 s, 20 at a day, 25 at 30 days. Under the synthetic gap law with one gap per 3,000 frames: 12.3 ticks per gap on average, and **626 sequential ticks per chunk** (the longest of 64 streams; 95th percentile 638). J-sm needs 1,246. These are sums over the gap law; no state is involved.

**Memory.** Eager: about 50 kB of saved matrices per tick and stream, so about 2 GB, at most about 4 GB with autograd's copies. At least 10 GiB of headroom on a 24-GB card by shapes.

**Time (assumptions named; nothing measured).** Eager loop: about 160 kernel launches per tick, forward and backward, and 8 batched small factorisations or solves.

| | Launch | Batched solve | Rest of a step | Per tick | Per step | One pass, one person as "her" (3,811 steps) | **Both people (7,622)** |
|---|---|---|---|---|---|---|---|
| low | 6 µs | 50 µs | 0.1 s | 1.4 ms | 1.0 s | 1.0 h | 2.0 h |
| central | 10 µs | 150 µs | 0.3 s | 2.8 ms | 2.1 s | 2.2 h | **4.3 h** |
| high | 20 µs | 500 µs | 1.0 s | 7.2 ms | 5.5 s | 5.8 h | **11.6 h** |

A fused kernel (one launch per chunk) would bring the whole run to about 0.7 h, at an assumed 30 µs per tick. It is not needed first.

**Booked: the high figure, 11.6 GPU-h per run, until phase 0a replaces it.** EX3's 14.9 was borrowed from J-sm and is withdrawn. **J-sm's 13.5 stands on another footing, so the two must not be compared as speeds.** κ̂ 1.05 / 1.45 on a 4090 / 3090, the prior for launch-bound loops.

| Item | GPU-h, booked (central) | 4090 h | 3090 h |
|---|---|---|---|
| PH main | 11.6 (4.3) | 12.2 | 16.8 |
| nine cells (a)–(g), (a′), GRU at 0.2 | 20.9 (7.8) | 21.9 | 30.3 |
| **PH block** | **32.5 (12.1)** | **34.1** | **47.1** |
| ph·𝒮 with V-N-ph and seats of 20 (1.4 runs, + 0.65 body per run) | 17.2 (6.9) | 18.0 | 24.9 |
| *beside, each:* PH-u; open-start; room; grid; width | 2.3 (0.9) | 2.4 | 3.4 |

| Set, not ranked, on the base (184.10) | GPU-h | Home days at κ 1.3 / 1.6 / 2.0 |
|---|---|---|
| + PH block | 216.6 | 11.7 / 14.4 / 18.1 |
| + PH block + ph·𝒮 | 233.8 | 12.7 / 15.6 / 19.5 |

**Phase 0a must time, on the home card:** (1) one `tick`, forward and adjoint, at M = 64; (2) batched complex LU at 16 and real Cholesky at 32 in fp64, library call against a written-out loop; (3) launches per tick from the profiler; (4) one whole step without the loop. Then price = steps × (626·t_tick + t_rest).

## 11. Every objection from the EX critics against EX3

| Critic, item | Objection | Repair | Where |
|---|---|---|---|
| **CCEX1 S1; CCEX2 §3.1 (serious)** | the lossless port starts shut with zero gradient; cells test something never tried | identity backward (the suggested surrogate passes 9·10⁻⁵ at the centre); start; own group; alive bar; open-start arm | §1 |
| CCEX1 m1 | rotations damped over long absences; a Cayley step needs its own bound | Cayley for J only, bound proved; what is held, in a table; labels | §2 |
| CCEX1 m2 | "two separate gated cells" ignores the shared room | "two gated cells coupled by one scalar"; cell (a′) in the block | §9 |
| CCEX1 m3; CCEX2 | integer 0 passed as ξ; mixed precision | an absent slot of zeros; solves in fp64 on every tick | §7 |
| CCEX1 m4 | 5·10⁻³ at λD = 10 quoted as a property | withdrawn; "about 5–7·10⁻³ by where the last step is cut" for a plain decay | here |
| CCEX2 §3.1 | the listing waits for every stream's gap | per-stream ticks from the plan | §7 |
| CCEX2 §3.1, §4 | the solve is unpriced; 14.9 is a guess | launches, solves, ticks and steps written out; what 0a must time | §10 |
| CCEX2 §1.3 item 4 | "only fades" would stop her in session | 0.1 s outside the stance | where-list; §12 |
| CCEX2 items 12, 13, 15 | trajectory tolerance wrong for expansive steps; planner; kernels in `det_mode` | one-step tests only; own planner; kernels registered | §12 |
| CCEX2 §3.5 | a claim quoted from 2,000 steps | the bound rests on B2's proof alone | §2.2 |
| CCEX2 §4 | rivals differ between blocks | GRU in the block; J-sm shared or + 2.7 | §9, §10 |
| **CCEX3 E3-5 (serious)** | his last 0.8 s re-enter after a drain | his half of the window cleared on the same tick | §4 |
| **CCEX3 E1-7 (serious)** | a leaf check on a trained copy would compute what she believes of him after a changed frame of hers | `leaf_scope = untrained_only`; route labels extended | §12, §13 |
| CCEX3 §5.2 | no growth in absence: a note; offer an own source | PH-u, with its bound; EX3's open question reworded as a note | §3, §13 |
| CCEX3 E3-1, E3-3 | the shared room; a drain enlarges it | labels; (a′) and room = 1 | §4, §13 |
| CCEX3 E3-2 | what he changed in her stays | the sentence beside the operator's row | §4, §13 |
| CCEX3 E3-4 | "the same drain time" undefined | 8 real frames | §4 |
| CCEX3 E3-6 | the lossy exchange can only draw the seats together | label extended | §13 |
| CCEX3 E3-7; H1; H2; G1 | missing cells; logs; floor levels | filled | §13 |
| CCEX3, iterations | EX3's looped decay and rollout | neither is used here | closing lines |

**Found here, named by no critic:** the 9·10⁻⁵ surrogate (§1.1); long ticks swamping the clip (§6.3); (c) not linear (§9); EX3's swap symmetry fails when the floor is above 0 with the pull on, because x₀ differs between seats (the test now runs at floor 0, seat offset removed).

## 12. What is needed from v10.10 (EY1)

| # | Item | Test |
|---|---|---|
| Y-1 | `engine/ph/step.py` as the one text of `gen`, `tick`, `shr`, `gscale` and the doubling planner; owner [P-EY3]; [P-EX3] raises and names it. No other file defines them | `ph.module_of_record`; `owner_call_sites` |
| Y-2 | `W.tick_plan` dispatches to `slot.planner`; the plan depends on durations only, so no snapshot. Fields as EW2's `Plan` | `plan.wrapper_equal` |
| Y-3 | gap seconds only through `W.own_time(Δ, cfg, part)`, parts `x` [.., 1] and `body` [.., 8]; 0.1 s added after it on real frames. Clock seconds are divided over ticks in proportion to flow; one tick with h = 0 under "only fades" | in-session frames equal under "moves", "only fades" and "stopped" |
| Y-4 | one stance per stream in training only; live, a change applies from the next absence and is logged | `rows.one_stance_per_stream` with the live exemption |
| Y-5 | fp64 carried state in snapshots and seals; the two factorisations and §6.2's adjoint under `det_mode` | `ph.adjoint_fd` (one tick, fp64 finite differences at smooth points); `det.control_equal` |
| Y-6 | tolerances: `one_step` only; `trajectory` and `backward` refused | `num.tol_forms` |
| Y-7 | unit tests on independent single ticks: ball (B2), account (B4), crossing (B5), swap at floor 0, unitary form, rests (B6), PH-u's ball | `ph.ball`, `ph.ledger`, `ph.crossing`, `ph.swap`, `ph.rests` |
| Y-8 | a gradient hook on gap ticks (§6.3); per-group gradient share; the clip-share rule in the rule registry | `ph.gap_weight` (forward bit-equal with it on and off) |
| Y-9 | `partner_drain` as an event that reaches the state **and** the encoder window per seat; an 8-frame counter of real frames | `ph.drain_blind` |
| Y-10 | one data-scaled initial value (g's output) recorded in the run header; an optimiser group for it | `opt.groups_applied` |
| Y-11 | the alive bars and §1.4's outcome words printed with cells (a), (e), (f) | `ph.cells_readable` |
| Y-12 | body calls by EX2's shape contract; `need.derange`; `ladder_share` | `body.call_sites`; `nest.phs_ph`; `nest.phu_ph` (λ = 0) |
| Y-13 | `requires_cells`: (a), (a′), (b)–(g), GRU, J-sm; join: V-N-ph, seats of 20. `sets.equal_state`: 32 and 40 | `sets.*` |
| Y-14 | `leaf_scope = untrained_only`; `max_delay` 0; acts refused; routes O15-1 to O15-4 | `guard.leaf_scope`; `slot.conform.routes` |
| Y-15 | **never by loss:** the shr threshold and backward; RMS 1/3 and 2; both bars; the gap weight; the clip rule; `ph.grow`; the step form; room; drain levels; PH-u as a main; every cell | B.6 |
| Y-16 | **the floor sentence for this state kind:** "applied at every tick on the clock; at pull off nothing is larger than e^{−r_min D} of what it was; at pull on the end point also depends on the flow between ticks" | B.8 |

## 13. Settings rows: the [P-EY3] column (nothing decided; no default)

n.r. = not representable; n.s. = not separable. PH and ph·𝒮 share a cell unless said.

| Switch | Cell |
|---|---|
| `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates | no place: no partner-specific parameter, no release, no acts. Join: "a body level is not a name" |
| `attn.feeds` | no place; a mask on his half of ξ would be its site (described, not built) |
| **`ache.ages`** | no place. "With both absent at floor 0 the total stored cannot grow; single readings can." "The angle of turning content depends on how long an absence lasted. That is elapsed time, not how long a lack lasted; no lack enters the state." PH-u lifts the first sentence and is no level of this row. Join: the lack enters the read only |
| Erasing or overlaying; `cause_birth`; `write_depth` | overwrites only; overlay n.r.; the others n.r. |
| **Prior pull; joint row** | birth and full drain at x₀ at either pull; (on, 0) ≡ (off, 0), drawn once; (on, > 0): "the pull can add stored quantity". The body is not reached |
| **Permanence floor** | §12's sentence; levels are the record's list (none, 1/week, 1/day, 1/hour), none chosen; it collapses held sets. The body is not reached |
| **`seek.forecast`** | no act path; "on" n.r. O15-1 (his forecast through the port from her input), O15-2 (the read's direct ξ° path), O15-3 (diagnostic projections), O15-4 (join: his forecast at the twin key beside the key, validation only). Each: "encodes no act path; predictive, not causal; a guard, not a decision; **never computed under a changed frame of hers**" |
| **`own.time`** | both stances, live, no default. "Only fades": at floor 0 she returns exactly as she left. "Moves": §2.4's label. PH-u: the source runs only under "moves" |
| … clock {raw; warped; stopped} | reaches gap flow and gap fades; stopped = identity |
| … `gap_replay`; `self_nonarrival` | no replay; not stated, not drawn |
| **`mourn.drains`, `drain_scope`** | full: x → x₀, both windows cleared. His-only: exact on his seat and his window, two port levels, none chosen, with §4's labels |
| `partner_drain` | the full and the his-only drain are both representable on a partner change; none chosen |
| `partner_maps` | no place |
| `omission.stings` | n.s.: his silence moves the state as learned |
| Singular evening; `keep_singular`; keep criterion | levels n.s.: the gates read the moment itself, so "off" is n.r. (G1); `keep_singular` n.r. G5: "one real frame's input moves the state by at most 0.5 of the radius; how long that lasts is the learned flow's". H1: the loss gates read the present; logged |
| ϑ_N | no site (no acts) |
| K4 and readings; K4b; K9/Q36; `send_snippets`; habit exponents | masks act before E (and at `k4_write` for the body); the rest no place |
| Principle 3; D171 | `strong` live; `complete` beside, labelled broader. "The lossy exchange draws the two seats together inside her model **and can never push them apart**; the lossless port and the inputs can. It neither forces nor prevents copying him in what she shows." |
| The shared room | "What fills his seat leaves less room for hers" |
| Training set | the operator's; "Seamless is other people" |
| **What reaches Claude** | nothing: no number, name or text |

**Context note (nothing is asked):** a state that can only give back what it took in is a property of PH, one optional candidate. PH-u shows it can be lifted by one learned term.

## 14. Comparison

| Operation | Relation |
|---|---|
| **Attention** | fetches a past moment by content; PH cannot. PH carries 32 numbers over any absence at a cost that grows with the logarithm of its length |
| **S4, Mamba** | linear in the state, so they scan in parallel; PH's matrices read the state, so it runs tick by tick. Cell (c) is the nearest corner. A damped mode there forgets; here a mode with its loss gates shut does not |
| **Linear attention, fast weights, Kalman fast weights** | store key–value pairs, some with certainty; PH stores neither |
| **LSTM, GRU** | hold by saturating a gate on a coordinate; PH holds on learned directions, or keeps turning content, and can pass content between two people without creating any. The GRU remains the most serious simple rival |
| **NTM, DNC** | addressed external memory; PH has none |
| **Orthogonal and unitary RNNs** (scaled Cayley: Helfrich, Willmott and Ye 2018) | a *fixed* norm-keeping matrix. Here the map changes with the state and the two people, has a loss beside it, and covers any duration |
| **Port-Hamiltonian splitting** (Frommer, Günther and others) | splitting energy-keeping from dissipative parts is known there; B2's use with a learned state-dependent generator, a bounded drive and doubling ticks is what this file adds |
| **J-sm (EW2)** | a richer map with a proved forgetting ceiling and rests away from 0; it cannot hold one alternative instead of another, and has no seats |
| **EX4, EX6** | hold separate conditions or positions by form; PH has seats and an exact his-only drain |

**Special cases:** ω = 0 and k = 0: two gated cells coupled by one scalar. State-blind gates: §9 (c). J = 0: a pure learned decay. ph·𝒮 at W_d ≡ 0: PH. PH-u at λ = 0: PH. **What it does not add:** breadth of memory.

## 15. Ingredients and what was left out

- **From the record:** X3-A8/A9 (one law for both seats), X3-A2 (skew generator), X3-B7/B8 (elapsed-time step; absence as an input), X3-B12 (implicit step), X3-D1/D3 (forecast both; VIB), X3-D6 and X2-I23 (need tilts a read, never a write), X2-I2/I3 (two coupled seats), X1-K3 (norm-keeping mixing), through EX3, EW2 and EW5.
- **Checked by web search today (search results only, papers not opened):** Helfrich, Willmott and Ye 2018, arXiv 1707.09520; Operator splitting for port-Hamiltonian systems, arXiv 2304.01766, with 2405.17106 on higher orders; Bengio, Léonard and Courville 2013, arXiv 1308.3432 (straight-through). The other field sources are EX3 §13's.
- **Left out:** a second-order (Strang) split, which needs a third solve; the exact exponential; a learned non-quadratic store; energy shaping; a source that reads the state; the need or the body inside J or R; particles over seats; a fused kernel before the loop is timed.

**What could reach Claude:** nothing. **No fixed text for Claude is proposed.**

## 16. Left open, with the home-card test that would settle each

1. Whether the port opens, and whether that helps: §1.4's bars, then (e).
2. Whether training shuts loss gates in absences and uses the held sets: the held-set reading in §9.
3. Whether kept rotations carry anything the read can use, given that it is not told how long the absence was: cell (g).
4. Whether the grid's extra holding (§2.5) misleads the first forecasts after an absence: `ph.grow` 1.25.
5. Whether the gap weight costs learning over absences: `ph.gap_grad_share`, then one gate-scale run with 100 s instead of 10 s.
6. Gradient growth through the gates on real frames: `ph.grad_ratio` and the clip rule.
7. S has no cell of its own; P = Q = 0 at gate scale would supply one (2.3 GPU-h beside).
8. Every time in §10: phase 0a.

## 17. What was read, and private checks

**Read in full:** the instructions, the EY brief, brief.md, the three EX critiques, EX3, EX1, EW2, EW5; problem-core-operation.md's last section; report.md's summary and Report 149. **In part:** report.md's open list (its context notes for the recent rounds, some cut short); EX2 (all but part of its last sections); training/data/README.md; loader.py by its definitions only; EX4 and EX6 by search for ticks and leaf scope. **Not read:** EX5; EY1 and the other EY files; EW3, EW4, EW6; the X-files; research/data-prep; the cited papers.

**Private checks, all in /tmp/claude-0/EY3/; none is evidence:**
- `eqs.py`, `len.py`: the display blocks assembled from the owners' strings, and token counts.
- `one.py`: **one step, evaluated once on each of 400 independent random draws, never fed back.** It compared B2, B4, B5, PH-u's bound and §2.3's complex form with direct arithmetic, and §6.2's formulas for ω, ρ and z with finite differences of that one step. The first four agreed to rounding, the gradients to about 10⁻⁹. Swap symmetry (Y-7) was not checked this way.
- `sums.py`: tick counts and their distribution under the gap law (sums over probabilities, no state); two Gaussian tail areas; the surrogate's value at 0; steps, hours and learning-rate arithmetic.

No operation was run over more than one step.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
