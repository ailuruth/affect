# EY4: the neural field with an honest plan and price

Designer EY4, round EY, 2026-12-22, under the operator decision of 2026-12-21. Slot: row EY4 of op-round-EY/00-brief.md. It deepens EX6 (J-nf) and is hosted as **[P-EY4]** on v10.10. EY1 was filed while I wrote; §12 is aligned to its §3, §6, §7 and B.10e. Nothing was trained or simulated, and no data was opened. Numbers marked *(sums)* are single evaluations of closed formulas. They are not evidence about training or people.

## Count and length, first

- **Three equations.** Counted with CCEH1's `len.py`, unchanged, labels included. Footings are CCEW1's: weak; R sym. (+20 for x^r under `strong`; +47 for the join); R wr. (+83 more).

| Setting | Lines | weak / R sym. / R wr. | Against its parent |
|---|---|---|---|
| **J-nf** (main) | 117 / 117 / 57 | **291 / 311 / 394** | **identical to EX6: 0 tokens** |
| **nf·𝒮** (field with EW5's body and a need-keyed read) | 337 / 117 / 137 | **564 / 611 / 694** | new display; +300 on J-nf, +82 on EW2's J-sm·𝒮 (612) |

- J-nf stays longer than EW2's J-sm (312) by 82 tokens. No repair added a token or a parameter. Each sits in the schedule, a start value, a cell, a label or a proof.

## The three equations (J-nf)

$$
\textbf{(1) profile}\qquad p^f_t(s)=\operatorname{softmax}_{s\in\mathbb G\cup\{\varnothing\}}\Big(\big\langle\phi^f(s),\ z^f_{t-1}+W^f\big[\xi^{\circ}_t;\ \xi^{\bullet}_t\big]\big\rangle+\kappa_f\,\mathbb 1[s=\varnothing]\Big),\quad \phi^f(s)=\mathbb 1[s\neq\varnothing]\,\big[\alpha_f\odot\cos(Ks);\ \alpha_f\odot\sin(Ks)\big],\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big)
$$

$$
\textbf{(2) field state}\qquad z^f_t=\bar z^f_0+e^{-r_{\min}\Delta t_t}\Big(a^f_t\,z^f_{t-1}+(1-a^f_t)\textstyle\sum_s p^f_t(s)\,\phi^f(s)-\bar z^f_0\Big),\quad a^f_t=1-\Delta t^{\rm m}_t/\tau^f_t,\quad \tau^f_t=\tau_{\rm lo}\big(\tau_{\rm hi}/\tau_{\rm lo}\big)^{\sigma(w_f^{\top}[\xi^{\circ}_t;\,\xi^{\bullet}_t]+b_f)}
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,z_t;\ \xi^{\circ}_t;\ \xi^{\bullet}_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**nf·𝒮**, the same field with the satiable body beside it (CCEX1's construction, recounted):

$$
\textbf{(1·𝒮) profile and body}\qquad \big(p^f_t(s),\ b_t\big)=\Big(\operatorname{softmax}_{s\in\mathbb G\cup\{\varnothing\}}\Big(\big\langle\phi^f(s),\ z^f_{t-1}+W^f\big[\xi^{\circ}_t;\ \xi^{\bullet}_t\big]\big\rangle+\kappa_f\,\mathbb 1[s=\varnothing]\Big),\ \mathcal S_{\Delta t^b_t}\big(b_{t-1};\,\hat g_t,\,\mathbb 1^{\rm gap}_t\big)\Big),\quad \phi^f(s)=\mathbb 1[s\neq\varnothing]\,\big[\alpha_f\odot\cos(Ks);\ \alpha_f\odot\sin(Ks)\big],\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\quad \hat g_t=\big[\hat g^{\circ}_t;\ \hat g^{\bullet}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

$$
\textbf{(2) field state}\qquad z^f_t=\bar z^f_0+e^{-r_{\min}\Delta t_t}\Big(a^f_t\,z^f_{t-1}+(1-a^f_t)\textstyle\sum_s p^f_t(s)\,\phi^f(s)-\bar z^f_0\Big),\quad a^f_t=1-\Delta t^{\rm m}_t/\tau^f_t,\quad \tau^f_t=\tau_{\rm lo}\big(\tau_{\rm hi}/\tau_{\rm lo}\big)^{\sigma(w_f^{\top}[\xi^{\circ}_t;\,\xi^{\bullet}_t]+b_f)}
$$

$$
\textbf{(3·n) need-keyed read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,z_t;\ \xi^{\circ}_t;\ \xi^{\bullet}_t;\ \mathbf 1_r\,]+\Pi_d\big(z_t\odot(q_t-q_t\big|_{\hat d=0})\big)\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad q_t=\mathrm{nrm}\big(W_k\big[\xi^{\circ}_t;\ \xi^{\bullet}_t\big]+W_d\,\hat d_t\big),\quad \hat d_t=\big[\theta-b_t\odot e^{-T_a\odot\ell(\hat g_t,0)}\big]_+
$$

**In words.** She carries four small spaces. In each, at most a few peaks of activity can stand, and the places compete. What she holds is where each space's activity stands, or that nothing stands there. Training decides what a place means, how strongly activity supports itself, how much support "nothing" has, and how fast each field moves. What happened in this life decides where the activity stands. In nf·𝒮 a separate bounded body fills and empties, and its unmet need changes how the field is read, never how it is written.

### Where-list (changes from EX6 marked ▲)

- f = 1…4. Each field is a 2-D torus with 𝔾 = 24 × 24 fixed sites and one rest site ∅. K = (1,0), (0,1), (1,1), (1,−1). z^f ∈ ℝ⁸, z ∈ ℝ³².
- ▲ **α_f ∈ (0, 1.8]⁴ is a plain parameter.** After each optimiser step it is clipped to [0.05, 1.8]. EX6 used 1.8·σ(α̃). κ_f = log 576 + κ̃_f, ρ_f = e^{κ̃_f}.
- ▲ **Birth: α = 1.5 and κ̃ = 0** (EX6: 1.7 and log 4). §3 gives the reason.
- τ_lo = 0.5 s, τ_hi = 100 s; at birth τ^f at the absent input (τ^f_∅) is 1, 3, 10, 30 s. W, w, E, z̃₀ and Π are as EX6.
- ▲ **Tick lengths are per field** (§2). Δt is the fade's duration.
- ▲ **Under the placement `each`, Δt^m is the corrected duration** Δt^f·(eˣ − 1)/x, with x = r_min Δt (§4). Under `end` and at floor 0 it is the flow's duration itself.
- nf·𝒮: 𝒮, b, θ, T_a and ĝ are EW5's body of record. W_k ∈ ℝ^{32×64}, W_d ∈ ℝ^{32×8}, Π_d ∈ ℝ^{256×32}. In (3·n), q_t|_{d̂=0} is the key with no need.

---

## 1. What changed, in one table

| Asked in the EY4 row | Answer | Where |
|---|---|---|
| One tick plan per field | Done. Same tick count as EX6's shared plan, and each field gets the same horizon in units of its own time constant | §2 |
| An unsaturated start | α is a plain parameter, starting at 1.5, 0.11 above where a peak can first stand and 0.3 below the cap | §3 |
| Grid and cap by hand | 24 × 24 and 1.8 are kept, now with a bound. 16 and 20 fail it at the cap; a cap of 2.0 fails it at 24 | §5 |
| `nf.synthetic_hold` | Specified, priced at about 0.2 h, rules fixed. **Not run** | §6 |
| Both floor placements labelled | `end` matches the recorded label; `each` is a reported arm. EX6's `each` had an error on long absences, repaired | §4 |
| nf·𝒮 displayed and counted | 694, with calls, cells and price | above, §7 |
| Beside EX4 at equal state | The field holds *where*; EX4 holds *which* | §8 |
| An honest price | Block 32.4 GPU-h on the record's borrowed unit; about 9.8 (7–16) by my own count of kernels | §9 |

---

## 2. One plan per field

**What was wrong.** The fields never meet inside lines (1)–(2). Yet EX6 cut every absence by the fastest field, n = ⌈D/(0.8·min_f τ̂^f_∅)⌉, capped at n_cap. With the fastest field at 1 s and n_cap = 512, *every* field stops being advanced after 410 s, including the one whose time constant is 30 s. To give all fields EW2's horizon (1,311 s), the shared plan needs n_cap ≈ 1,640 and costs twice as much. That is the mismatch CCEX2 found.

**Repair.** The field's rows are M = B·F = 256. EW2's `plan` is called once per field with that field's own τ̂^f_∅, all four are padded to one length K, and one kernel runs all rows. A pad is an exact identity. The snapshot is four floats instead of one.

**What it costs.** n is non-increasing in τ, so in every stream the fastest field's row is the longest. **K is therefore exactly the K of the shared plan at the same n_cap.** The change adds horizon, not ticks.

Exact law of K over a batch of 64 streams and 600 frames, under the record's gap law (one gap per 3,000 frames; none with probability 0.1, else log-uniform from 10 s to a day). *Schedule arithmetic only; no state.*

| Plan | Mean K | 95 % | Horizon per field |
|---|---|---|---|
| EW2's J-sm, τ = 3.2 s, n_cap 512 | 1,251 | 1,624 | 1,311 s |
| EX6, shared, n_cap 512 | 1,308 | 1,624 | 410 s for all four |
| **EY4, per field, n_cap 512** | **1,308** | **1,624** | **410; 1,229; 4,096; 12,288 s** |
| shared, n_cap raised to match J-sm's horizon | 2,686 | 3,880 | 1,312 s for all four |

- So the ratio to J-sm is **1.05**, not 2.1. If training drives a field to the 0.5 s limit, the mean is 1,343 (1.07). The cap keeps K from growing further.
- Each capped field is advanced by the same 410 of its own time constants. Live, n_cap is 4,096: 3,277 of them.
- `nf.trunc_move` (EX6) is printed **per field**: what one more horizon would have changed.
- The fastest field could be capped at 256 (a mean of about 970 if it applied to all). I do not book this. It would need `nf.trunc_move` first, and is never chosen by loss.

---

## 3. Where a peak can stand, and the start

### 3.1 A comparison map (new; it replaces most of EX6's open interval)

At ξ = 0, write z^f_m = r_m e^{iψ_m} for the four modes (cosine and sine parts), M(z) for the grid mean of e^{⟨φ,z⟩}, and let F(r) be T evaluated at the *aligned* state (all ψ_m = 0): F_m(r) = α_m·mean[cos(K_m s)·e^{v}]/(mean[e^{v}] + ρ), with v = Σ_j α_j r_j cos(K_j s).

**Proposition D.** On the grid itself, for every α, ρ and z:
1. |T_m(z)| ≤ F_m(|z|), and F is non-decreasing in every r_j.
2. A settled state other than "nothing" exists **if and only if** F(r) ≥ r for some r ≠ 0.
3. If a box [0, r̄] holds no non-zero fixed point of F and F(r̄) < r̄, every state with |z| ≤ r̄ goes to "nothing" as the flow continues, for every tick plan with h ≤ 1.
4. If F(r̲) ≥ r̲, every aligned state with |z| ≥ r̲, and every grid shift of one, stays above r̲ for ever.

*Proof.*
- **Item 1, bound.** Compare the state's weight e^{v(t)} with the aligned one e^{v₀(s)} on two independent grid points s, t. Set u = s + t, w = s − t. Then v₀(s) + v(t) = 2Σα_j r_j cos((K_j·u − ψ_j)/2)·cos((K_j·w + ψ_j)/2), and cos(K_m s) − cos(K_m t − ψ_m) = 2 sin((K_m·u − ψ_m)/2)·sin((−K_m·w − ψ_m)/2). After w → −w both factors are the same function, once of u and once of w. Pairs (u, w) of equal parity cover the grid pairs evenly, so every term of the expanded double sum is a square, summed over parity classes. Hence |Ĉ_m(z)|·M₀ ≤ C₀·M(z), where C is the numerator without α. All Fourier coefficients of e^{v₀} are non-negative, so also ρ|Ĉ_m(z)| ≤ ρC₀. Add the two and divide.
- **Item 1, growth.** The same substitution makes C₀/M₀ non-decreasing. The remaining term ρ·∂C₀ is non-negative.
- **Item 2.** If z* is settled, |z*| ≤ F(|z*|). Conversely, if F(r) ≥ r, the sequence r, F(r), F(F(r)), … rises, is bounded by α, and has a limit, which is an aligned settled state.
- **Items 3 and 4.** The step is an average, so |z′| ≤ (1 − h)|z| + hF(|z|), which is non-decreasing in |z|. For aligned states it is an equality. ∎

This is a correlation inequality of the Ginibre type. I know that literature from memory and looked up no source, so the proof above is meant to stand alone. (On 20,000 independent draws of α, ρ and z, one evaluation each, neither inequality failed.)

**What it gives, by sums at equal amplitudes.** An aligned pair (r_axis, r_diagonal) with F ≥ r shows that a peak stands. A finite cover of the square by boxes, using only that F is increasing, shows that none does. The sums are fp64, not interval arithmetic.

| ρ | No peak stands at (cover) | A peak stands from about (witness) |
|---|---|---|
| 0.5 | α = 1.25 | 1.33 |
| **1** | **1.35** | **1.39** |
| 2 | 1.40 | 1.46 |
| 4 | 1.50 | 1.53 |
| 8 | 1.50 | 1.60 |

EX6 knew only that the onset lies between 0.5 and 1.67. **Unequal amplitudes are still open** as a map, though Proposition D covers them: each point needs four numbers instead of two.

### 3.2 The start

- **Slope.** 1.8·σ(α̃) passes 0.094 of the gradient at 1.7. The plain parameter passes 1 everywhere below the cap.
- **Place.** α = 1.5, ρ = 1. A peak can stand (best margin F/r − 1 = 0.17), and "nothing" is stable too, since α² = 2.25 < 2(1 + ρ) = 4. The energy of one aligned state is 0.23 below that of "nothing", so by EX6's energy argument the least-energy peak is stable. The least-energy state is never a single mode here, so it holds two coordinates.
- **The basin of "nothing" at the start** *(sums)*. Any state whose axis modes are at most 0.42 and diagonal modes at most 0.39 in modulus goes to "nothing". Any aligned state with at least 0.54 and 0.42 keeps a peak. EX6 could say only "close to zero". States between the two, and unaligned larger ones, are open.
- **Distance to travel.** α must fall by about 0.11 to lose every peak, or rise 0.3 to the cap. With α and κ̃ in their own AdamW group (learning rate 10⁻³ for both gate settings, no weight decay, clipped separately), a steady gradient moves α by about 0.4 in a gate of ≈ 730 steps. At 3·10⁻⁴ it would be about 0.12, so the group does not follow the main learning rate. Both are planning sums.

### 3.3 Inherited or learned: a rule written now

A start that already has peaks cannot show that training wanted them. So:
- Print the movement of α and κ̃ from birth, and `nf.stands` = max_r min_m F_m(r)/r_m − 1 per field, beside `nf.held_share`. All validation only, read by nothing.
- **New cell C-low:** born at α = 1.2, ρ = 1, where the cover shows no peak can stand. Everything else is equal.
- **Rule.** Peaks may be called *learned* only if C-low ends its gate with `nf.stands` > 0 and `nf.held_share` > 5 % in at least one field. If only the main run holds peaks, the report says **"kept from the start, not found by training"**. If neither does, EX6's withdrawal applies: "alive as a leaky state; no standing peaks".

---

## 4. The floor: two placements, both labelled, neither chosen

**A correction to EX6.** Its Proposition L said that under `each` a small floor never ends a peak, "however long the absence". With a capped plan that is false. EX6 set the fade per substep to D_clock/n. Once n is capped, the fade per substep grows with the absence while the flow does not. In EX6's own example (α = 1.8, τ = 10 s, 1/r = 1,000 s, n_cap 512) its condition fails beyond about 13 hours.

**Repair, 0 tokens.** Under `each`, the fade advances only with the flow: Δt = k·Δt^f on each substep, with k = D_clock/D_flow, and beyond the horizon neither is advanced. The flow's duration is corrected as CCEX1 did for EX4: Δt^m = Δt^f(eˣ − 1)/x, x = r_min Δt.

**Proposition L′.** With this schedule a substep of any length is z′ = z − η(z − z_γ(z)), with z_γ(z) = (T(z) + r_min kτ·z̄₀)/(1 + r_min kτ) and η = 1 − e^{−x}(1 − h̃) ∈ (0, 1]. So its resting points solve **(1 + r_min kτ)·z = T(z) + r_min kτ·z̄₀, whatever the tick length.**
*Proof.* Put h̃ = (Δt^f/τ)(eˣ − 1)/x into line (2) and use (eˣ − 1)/h̃ = xτ/Δt^f = r_min kτ. ∎
At the strongest recorded level (1/hour) and τ = 100 s, h̃ ≤ 0.809, so the planner does not change. If h̃ > 1 the schedule raises.

At pull off, Proposition D applies with F/(1 + r_min kτ) in place of F. *(sums)*

| α, ρ | `each` leaves a peak standing for ever if r_min kτ ≤ | …and ends every peak if ≥ |
|---|---|---|
| 1.4, 1 | 0.029 | 0.065 |
| **1.5, 1 (birth)** | **0.173** | **0.225** |
| 1.6, 1 | 0.339 | 0.400 |
| 1.8, 4 | 0.401 | 0.460 |

The recorded floor levels are none, 1/week, 1/day and 1/hour. Their largest r_min·τ is 0.028. **So at birth no recorded level ends a peak under `each`.** Near the onset one can.

| `nf.floor_at` | Schedule over an absence | Label |
|---|---|---|
| **`end`** | Δt = 0 on substeps, D_clock on the last | **Matches what the record's floor row says.** At reunion ‖z − z̄₀‖ ≤ e^{−r_min D_clock}·2R |
| **`each`** | above | **A reported arm, "not the record's floor".** "A slow floor does not end a standing peak" |

Neither is chosen. There is no default: a run with a floor above 0 and no placement raises. **Neither bounds what a peak does while the two are together.** Under "only fades" both are one exact fade. At floor 0 both are the same bits.

---

## 5. Grid and cap, argued by hand

**The only thing that breaks the held continuum is aliasing.** On an n × n grid, the grid mean differs from the integral only through Fourier coefficients of e^v at the nonzero frequencies (np, nq).

**Bound.** For a state with |drive_m| ≤ x = α² on each mode, expand each e^{x cos} in exponentials. Three of the eight signed wave vectors advance one axis by +1, three by −1, two by 0. So for every θ > 0 the coefficient at (n, 0) is at most **exp(−θn + (x/2)(3e^θ + 3e^{−θ} + 2))**, whatever the phases. At x = 3.24 the best θ gives about 4·10⁻⁵ at n = 24, 0.02 at n = 20 and 4.9 at n = 16. EX6's cruder bound gave 0.24 of the peak's own weight at 24. Mine gives about 2·10⁻⁸ of it (four such points against M ≈ 7,000).

**The aligned coefficient is the largest, so it can also be summed directly.** Upper size of the error in T per unit of h, over all states, using only denominator ≥ 1 + ρ = 2; in brackets, near a full-size peak *(sums, against a 256 × 256 grid)*:

| Cap | n = 16 | n = 20 | **n = 24** | n = 32 |
|---|---|---|---|---|
| 1.5 (birth) | 6·10⁻⁴ (5·10⁻⁶) | 6·10⁻⁷ | 3·10⁻¹⁰ | below fp64 |
| **1.8** | 0.9 (3·10⁻⁴) | 4·10⁻³ (1·10⁻⁶) | **7·10⁻⁶ (2·10⁻⁹)** | 10⁻¹¹ |
| 2.0 | 10² (2·10⁻³) | 0.9 (2·10⁻⁵) | 4·10⁻³ (6·10⁻⁸) | 10⁻⁸ |

**The criterion, stated once:** summed over the longest live horizon (3,277 time constants), the worst-case error must stay below one tenth of a grid step (0.026). The tenth is my engineering choice, made for this file.
- 24 at 1.8: 3,277 × 7·10⁻⁶ ≈ 0.024. **It passes, just.** Near a peak the figure is 7·10⁻⁶.
- 20 at 1.8 and 24 at 2.0 give about 12. They fail.
- **So 24 is the smallest even grid of those tried that supports a cap of 1.8, and 1.8 is about the largest cap a 24 grid supports.** A cap of 2.0 needs 32 × 32 (1.8 times the sites).

**Limits of this argument.** The sum counts first-order steps. It is not a proof about many steps, because it assumes the shape relaxes faster than the position drifts. For ρ below 1 the worst case at most doubles, to about a fifth of a grid step, so the criterion holds only for ρ ≥ 1. It also says nothing about fp32 rounding: a logit of size 13 carries about 10⁻⁶ relative error, larger than the aliasing near a peak. Rounding over 4,096 ticks could reach a few thousandths of a radian if it all pushed one way. **Drift over many steps is open, and is what §6 measures.**

**Two more facts.**
- *A tighter gain.* For two sites the squared distance is 2α²Σ_m(1 − cos K_m·δ) ≤ 12α², because Σ_m cos K_m·δ ≥ −2. So every eigenvalue of T's Jacobian is ≤ 3α² (EX6: 4α²). One real frame stretches a difference by at most 1 + 0.2(3α² − 1): 2.2 at birth, **2.7 at the cap** (EX6 said 3.4).
- *Too weak to hold.* No peak can stand for α < 0.577, for any ρ (EX6: 0.5). C-weak's cap moves from 0.49 to 0.57, a slightly fairer rival.

---

## 6. `nf.synthetic_hold`: a home-card test, specified and priced, **not run**

**When and on what.** Phase 0a, before any gate. Untrained kernels, no data, no person, no partner. ξ = 0 throughout. It reads no loss.

| Part | Setting | Measured |
|---|---|---|
| **A. Standing** | α from 1.2 to 1.8 in 13 steps; ρ ∈ {0.25, 0.5, 1, 2, 4, 8, 16}; equal, plus 8 fixed unequal patterns; 32 starts of different size and phase | which settled states exist; agreement with Proposition D |
| **B. Drift** | every standing case of A, started off the grid points; n = 16, 24, 32; fp32 and fp64; 4,096 ticks at h = 0.8 | movement of the peak in radians |
| **C. Edge of "nothing"** | birth and four standing cases; 32 sizes by 32 phase patterns | the smallest state that survives; its loss of alignment |
| **D. Floor** | the four recorded levels and r·τ ∈ {0.05, 0.1, 0.2, 0.4}; `each` and `end`; absences of 1 h, 1 day, 30 days | whether a peak survives; Proposition L′'s two bounds |

**Rules, fixed now, never by loss:**
1. If fp64 drift at n = 24 exceeds 0.026 rad in any standing case, the grid becomes 32 × 32 and the block is re-priced (§9).
2. If fp64 passes and fp32 exceeds 0.026 rad, the softmax reduction runs in fp64. The grid stays.
3. If Proposition D and part A disagree in any case, no gate starts until the cause is found. One of them is wrong.
4. If a peak does not stand at birth, the birth moves to the smallest α on A's list that stands at ρ = 1 with margin ≥ 0.1.
5. Parts C and D change nothing. They fill the labels.

**Price.** A and B: 13 × 7 × 9 × 32 = 26,208 field rows. One tick at 24 × 24 is about 2.4·10⁸ multiply-adds. For the six grid and precision pairs, 4,096 ticks each at an assumed 1–4 ms per tick, that is 25–100 s per pair. With C and D, **about 0.2 h of a 4090 (0.1–0.5), about twice that on a 3090.** The time per tick is assumed, not measured.

---

## 7. nf·𝒮: calls, guarantees, cells

- **Calls:** EW2 §8.1's, unchanged, with this field's step in place of `sm.Step`: `F.body.composed`, `.run`, `.lack`, `F.port`, `need.derange`. The body folds on the real frame, and the field runs on its own plan. One stance per stream sets both.
- **EW2's U1–U4 carry over**, because their proofs use only that z and b are written without the need: the writes do not see the need; at d̂ = 0 the read is J-nf's read bit for bit; the need's effect is bounded by ‖Π_d‖‖z‖·min(2, 2‖W_d d̂‖/‖W_k[ξ°; ξ•]‖). Here ‖z‖ ≤ ‖α‖ ≤ 3.6 per field.
- **What it adds.** J-nf serves no satiable need: a peak can stand without limit. The body does satiate, and its need reaches exactly zero. **The peak never stands in for the body.** The need changes what is read *from* a peak; it does not end one.
- **A risk of its own.** The need acts through z ⊙ (q − q₀). In a field where "nothing" stands, z ≈ 0 and the need cannot be read there. In EW2 this is a matter of small norms; here it is all or nothing per field. Printed: `port.need_active_share` split by standing and empty fields. If all fields are empty, the join says so instead of reporting a weak need.
- **Parameters 161,560; state 40** (32 + 8).
- **Cells at equal state 40:** V-N-nf (another stream's need, one derangement per chunk) and J-nf at 40 (F = 5). J-nf main is nf·𝒮 with W_d ≡ 0 (`nest.nfs_nf`).

---

## 8. Beside EX4 at equal state

EX4 stores 40 numbers, 32 of them free. J-nf stores 32. "Held" means kept through a long absence under "moves", at floor 0.

| | J-nf (32) | EX4 (40 stored, 32 free) |
|---|---|---|
| **What can last** | *Where:* up to **8 held positions** (S/4) and **4 on/off facts** (S/8). The other 20 numbers relax | *Which:* one of several resting mixtures. For a generic pool these are separate points (S − 1 equations in S − 1 unknowns), so no graded position is held |
| **What makes it last** | Symmetry of the form, for every α and κ at which a peak stands (Propositions S and D) | Catalysis with saturation. Proved for one pool of two quantities; more than two is EY2's |
| **Can training miss it** | Yes: α below the onset | Yes: `rn.n_rests` = 1 withdraws the claim |
| **Conserved, positive** | no | yes, at every step |
| **Ticks and horizon** | 1,308 mean per chunk; a horizon and a snapshot | duration-only grid, 71 ticks for 30 days, about 667 per chunk; neither needed |
| **One step can widen a difference** | up to 2.7 | its own bound is loose; EX4 §4 |
| **Length** | 394 | 291 |
| **Satiable; his-only drain** | no; not representable | no; not representable |

**Said plainly:** EX4 is shorter, cheaper in ticks and conserves its total. The field's one advantage is graded memory without decay. If C-phase or C-pin ties, that advantage is worth nothing, and EX4 is the better of the two at this state. At 40 stored numbers the field has F = 5: 10 positions and 5 on/off facts.

---

## 9. Price, derived

**Steps.** About 4,016 dyad-hours of recordings (data-prep README), 0.967 of it train, at 10 frames a second in chunks of 64 × 600: **≈ 3,640 chunks per pass**. If both people take the "her" seat, twice that.

**Arithmetic is not the cost.** One tick of 256 rows is about 2.4 M multiply-adds forward and three times that backward: under 1.5·10¹⁰ per chunk, a few milliseconds.

**Launches are.** Unfused, I count 14 kernels per tick forward, 14 recomputed inside 64-tick segments, and about 25 backward: 53. At an assumed 10 µs each (6–15):

| | per tick | per chunk (1,308 ticks) | scan, one pass | both seats |
|---|---|---|---|---|
| **central** | 0.53 ms | 0.69 s | **0.70 GPU-h** | 1.40 |
| range | 0.32–0.80 ms | 0.42–1.04 s | 0.42–1.05 | 0.84–2.1 |

**The rest of a run** (E, Π, D_θ, body map, loading) I cannot derive from this file. As a ceiling I use EQ6's complete run, 3.36 (2.9–4.6), which already contains a 600-step loop of its own.

| J-nf, one main run | GPU-h |
|---|---|
| **Derived here** | **4.1 (2.9–6.7)** |
| Borrowed unit used for every hosted field (EU4's 13.5) | 13.5 (11–17) |

**Both are printed, and the sets keep the borrowed one.** Swapping only this field's price would make it look three times cheaper than its rivals for no reason but bookkeeping. At n = 32 the launch count is unchanged, so the derived price barely moves; only memory grows.

**Phase 0a must time:** one unfused and one fused tick, forward and adjoint, at 256 rows, n = 24 and 32; the same tick for J-sm; and one whole chunk without the scan. Those three numbers replace this whole section.

| Block | borrowed | derived | 4090 h / 3090 h (borrowed, κ̂ 1.05 / 1.45) |
|---|---|---|---|
| J-nf main | 13.5 | 4.1 | 14.2 / 19.6 |
| C-weak, C-free, J-sm, C-pin, C-phase (0.2 each) | 13.5 | 4.1 | 14.2 / 19.6 |
| GRU-32 (the record's common baseline) | 2.7 | 0.8 | 2.8 / 3.9 |
| **C-low** (new) | 2.7 | 0.8 | 2.8 / 3.9 |
| **J-nf block** | **32.4** | **9.8 (7–16)** | **34.0 / 47.0** |
| *beside:* nf·𝒮 adder (14.15 + V-N-nf 2.7 + J-nf at 40 2.7), κ̂ 1.08 / 1.48 | 19.55 | — | 21.1 / 28.9 |
| *beside:* C-1040; C-1728; the gate's τ_lo restart (EX6) | 3; 4.05; 2.7 | — | — |

EX6 filed 27.0 and EY1 lists 29.7 on common baselines. The 2.7 above EY1 is C-low.

| Set (a price, not a proposal; the training set is the operator's; none ranked) | GPU-h | Home days at κ 1.3 / 1.6 / 2.0 |
|---|---|---|
| base 184.10 + J-nf block | 216.50 | 11.73 / 14.43 / 18.04 |
| the same + nf·𝒮 | 236.05 | 12.79 / 15.74 / 19.67 |
| s1 (base + J-sm block, 209.75) + J-nf block, two cells shared (27.0) | 236.75 | 12.82 / 15.78 / 19.73 |
| the same + nf·𝒮 | 256.30 | 13.88 / 17.09 / 21.36 |

**Memory (B = 64).** States over all ticks ≈ 13 MB. Profiles are kept for one 64-tick segment only, ≈ 38 MB, a few hundred MB with autograd's copies. EX6 mentioned segments but its code lacked them. Headroom on 24 GB is EW2's ≥ 11 GiB.

---

## 10. Forward pass

`NFStep.forward` is EX6's, with `A = s.al.repeat(1, 2)`. Its map per tick is z ← c·(z + h(T − z)) + (1 − c)·z̄₀.

```python
def nf_plan(gaps, L, *, tau0, n_cap, floor_at, r_min):             # host, before the chunk; tau0: 4 floats (the snapshot)
    P = [sm.plan(gaps, L, tau0=t, n_cap=n_cap) for t in tau0]      # EW2's planner, once per field
    P = stack_rows(pad_to(P, max(p.src.shape[1] for p in P)))      # rows (stream, field): [M,K], M = 4B; pads exact
    if any(r > 0 for r in r_min) and floor_at is None: raise FloorPlacementMissing
    return floor_schedule(P, gaps, r_min, floor_at)                # 'end': dr = 0, then D_clock on the last substep
                                                                   # 'each': dr = k*df; then df *= expm1(x)/x, x = r_min*dr; raises if h > 1

def nf_chunk(F_, bt, st, W, cfg):                                  # st.z [B,4,8]; B = 64, L = 600; every branch is a run-level flag
    u, L, B = W.rows(bt), bt.L, st.z.shape[0]
    xi = F_.E(st.win, bt.xo, bt.xb)                                # [B,L,64]; window cleared at a gap
    pl = W.tick_plan(bt, cfg, part='z', snap=F_.snap)              # -> slot.planner = nf_plan; [M,K]
    xs = cat([xi, zeros_like(xi[:, :1])], 1)                       # [B,L+1,64]; slot L = the absent input
    I = einsum('bls,fks->bflk', xs, F_.W).flatten(0, 1)            # [M,L+1,8]; no bias: exactly 0 when absent
    tau = nf_tau(xs @ F_.w.T + F_.b).transpose(1, 2).flatten(0, 1) # [M,L+1]
    zb = where(u.pull_on[:, None, None], F_.z0(), zeros_like(F_.z0())).flatten(0, 1)            # [M,8]
    Z = checkpointed_scan(F_.step, st.z.flatten(0, 1), I, tau, pl, zb, u.floor_rate, seg=64)    # [M,K,8]
    Zf = Z.gather(1, pl.frame_tick[..., None].expand(-1, -1, 8))   # [M,L,8] at real frames
    Zf = Zf.view(B, 4, L, 8).transpose(1, 2).flatten(2)            # [B,L,32]
    h = F_.Pi(cat([Zf, xi, seat], -1))                             # [B,L,2,256] line (3)
    b = None
    if F_.body:                                                    # nf.S: the module of record
        gh = F_.readings(bt); D = W.own_time(bt.gap_s, cfg, part='body')      # seconds of absence only; 0.1 s added by the body
        A_, B_, l = F_.body.composed(gh, bt.gap, D_flow=D.flow)
        b = F_.body.run(st.b, A_, B_); dn = F_.body.lack(b, l)     # [B,L,8]
        pBL = sham_perm(need.derange(B, bt.key('sham')), L) if cfg.sham == 'V-N-nf' else None
        q, q0 = F_.port((xi @ F_.Wk.T).flatten(0, 1)[:, None], dn.flatten(0, 1), perm=pBL)
        h = h + F_.Pi_d(Zf * (q - q0).view_as(Zf))[:, :, None]     # (3.n)
    st = st.replace(z=Z[:, -1].view(B, 4, 8), b=b[:, -1] if F_.body else None, win=F_.E.window(bt))
    return F_.D(VIB(h, key=bt.frame_keys), bt.kappa, bt.phi), st
```

The backward pass per tick is EX6's; only the constant (eˣ − 1)/x enters through h. The listing was not executed. `composed` adds the real frame's 0.1 s itself, as EY1 §3.1 requires.

**State** 32 (nf·𝒮: 40). **Parameters 82,040** (E 54,336; W 2,048; α 16; κ̃ 4; w, b 260; z̃₀ 32; Π 25,344), beside the harness's read. **In:** both people's 65 readings and validity per 100 ms. **Out:** mean and variance per person and horizon. **Per live frame:** ≈ 0.04 M multiply-adds and 2,308 exponentials for the field. An absence costs at most 4,096 ticks, once.

## 11. Training, data, objective, refutation

- **Data:** the Seamless Interaction train split: both people's 65 cleaned features and validity per 100-ms window, in lives that chain interactions, with the harness's labelled synthetic gaps. Similar two-person recordings may be added. **No data contains the truth about a long absence.** Across a gap, only the kernel, the rest level and the time constants are trained.
- **Objective:** L = masked Gaussian log-likelihood of **both** people's features 2–30 s ahead + the VIB term. No reward for a peak, no penalty on α, no target place. No expression of his is scored, rewarded or selected.
- **Why this fits brief.md's Principles.** To forecast the next half minute, z must keep what still matters after its cause has passed. Places have no names, he is read through her own body, and one objective trains everything. Needs that can be met come only with nf·𝒮's body.
- **Recipe:** AdamW, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0; B = 64, L = 600; z detached between chunks; one pass; field in fp32. α and κ̃ in their own group (§3.2). EX6's restart rule and three alive bars hold, plus §3.3's rule.

| Cell (gate scale, paired streams, equal state) | If it ties or beats J-nf within the seed spread |
|---|---|
| **C-weak**, α ≤ 0.57 (z-columns of Π scaled by 1.5/0.57) | standing peaks are worth nothing here; **the field is refuted** |
| **C-low**, born at α = 1.2 | not a rival; decides "learned" or "kept" (§3.3) |
| **C-free**, EW2 at `sm.lip = free` | the kernel's structure adds nothing to a free low-rank network |
| **J-sm** | selection and held places do not help; EW2 is shorter |
| **C-pin**, a learned bias per site | an exact continuum is not needed |
| **C-phase**, 16 one-mode rings | the profile is only a bank of phases |
| **GRU-32** | no advantage over a gated cell |

A gain should appear after gaps and more than 10 s after a brief event, not in the first 2 s. Under "only fades" at floor 0 the advantage across a gap should vanish; if it does not, it did not come from holding.

---

## 12. What this needs from v10.10

EY1 is filed. *Has* means its text already gives it.

| # | Need | In EY1 |
|---|---|---|
| 1 | `W.tick_plan` dispatches to `slot.planner`; `sm.plan` callable without `sm.Step` | has (§3.2) |
| 2 | **A plan whose rows are (stream, field), M = 4B** | **asks:** `W.tick_plan` hands back whatever the planner returns; tests must not assume M = B |
| 3 | **A snapshot of four floats**, τ̂^f_∅, taken on EW2's four events and **after the clip on α** | **asks** (EY1's `Snap` holds one τ) |
| 4 | **`slot.after_step_project`**, a hook that clips α before the snapshot, registered so weight averaging and loading pass through it | **asks** |
| 5 | **Floor rates passed to the planner**, since the corrected duration is schedule, not model | **asks** |
| 6 | `slot.floor_at` with no default; one floor sentence per state kind | has (§7). `each`'s label there should add "holds only when the fade advances with the flow" (§4) |
| 7 | Gap seconds alone go through `own_time` | has (§3.1) |
| 8 | `sm.lip = free` for C-free; tolerances `expansive`, one step only | has (§4, §6.1). n_red = (577, 576); S includes the logit |
| 9 | Own optimiser and clip group for {α, κ̃} | **asks** (`GroupSpec` as for the body) |
| 10 | `leaf_scope`: movement of z's bits on any copy; anything reading a forecast on untrained copies only | has (§6.5) |
| 11 | Phase 0a stage `nf.synthetic_hold`, with its rules hashed before it runs | **asks** |
| 12 | `requires_cells` + C-low, GRU-32; nf·𝒮: V-N-nf, J-nf at 40. `sets.equal_state` 32 and 40 | **asks** to add |
| 13 | Price rows of §9 replacing [P-EX6]'s; the "≈ 55" line dropped | **asks** |
| 14 | Route **O18-3** for nf·𝒮: his forecast with and without the need in the key, with the family's standing label | **asks** |

**Tests:** EX6's seven, plus `nf.plan_rows` (each field's rows equal its own single-field plan; pads identity), `nf.dominance` (|T(z)| ≤ F(|z|), one evaluation per draw), `nf.floor_rest` (Proposition L′, one step from a constructed rest), `nf.clip_before_snapshot`, `nest.nfs_nf`.

**Never by loss:** the number of fields, grid, frequencies, cap, birth values, n_cap, `nf.floor_at`, §6's rules, the τ_lo restart, every cell.

## 13. Every objection from round EX against EX6, with its repair

| Objection | Repair | Where |
|---|---|---|
| **CCEX2 (serious): plan and price do not match; up to ≈ 55 GPU-h** | per-field plans keep K at 1,308 and restore each field's horizon; the 2.1-fold cost arises only for a shared plan with a raised cap | §2, §9 |
| **CCEX2 (serious): grid 24 and cap 1.8 have no support** | a tail bound, a table, one criterion; both kept. Drift over many steps stays open, with a test | §5, §6 |
| CCEX1 EX6-m1: peaks may be inherited from a saturated start | plain α, birth at 1.5, own group; C-low and a rule for the word "learned" | §3.2, §3.3 |
| CCEX1 EX6-m2: drift, basins, cap and grid open; 32 as the fallback | basin of "nothing" bounded at equal amplitudes; onset bracketed; 32 is rule 1's outcome | §3, §5, §6 |
| CCEX1 EX6-m3: floor label false under `each`; one sentence per state kind | labels printed; EX6's capped-plan error corrected; EY1 §7 carries the sentence | §4 |
| CCEX1 EX6-m4: print 8 held and 4 on/off | printed beside the equal-state table and as a log header | §8 |
| CCEX1: nf·𝒮 and the basin of "nothing" asked of this slot | both given | displays, §3.2, §7 |
| CCEX2: α needs its own parameter group | done, with its learning rate stated | §3.2 |
| CCEX2: 64-tick segments missing from the code | `checkpointed_scan(..., seg=64)` | §10 |
| CCEX2: C-free needs `sm.lip = free` | EY1 §4 has it | §12 |
| CCEX2: J-sm and a GRU in every block | GRU-32 added | §9, §11 |
| CCEX2 items 12, 13, 17: one-step tolerances; planner dispatch; floor owned by the family | declared | §12 |
| CCEX2: four prices are borrowed | derived here, printed beside the borrowed unit; what must be timed is named | §9 |
| CCEX3 E6-1: say which placement matches the record | `end` does; `each` is a reported arm; neither chosen | §4 |
| CCEX3 E6-2: a peak must not stand in for the body | printed in the settings column; nf·𝒮 supplies the body | §7, §14 |
| CCEX3 E6-3: keep the fact beside `detach`, never as a level | kept | §14 |
| CCEX3 E6-4: a change of partner drains everything | labelled "this also clears what is hers" | §14 |
| CCEX3 G1, H2, H3: "off" unrepresentable; list the floor levels; name the placement when something is said to be held | done | §4, §14 |
| Brief: designers iterated their map in private | not done here. See the last section | end |

## 14. Settings rows ([P-EY4]; nothing decided; no default)

n.r. = not representable; n.s. = not separable. Rows not listed are EX6 §14's, word for word. nf·𝒮 takes the body's and the port's rows from EW2's J-sm·𝒮 column.

| Switch | J-nf and nf·𝒮 |
|---|---|
| No-place list (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates); `attn.feeds` | no place. Fact beside `detach` and `letgo.operator`: "a standing peak does not end by itself in an absence under 'moves' at floor 0; that is not a level of either row" |
| Satiation | "A standing peak never ends by itself and **never stands in for the body's need**." ϑ_N: J-nf has no site; nf·𝒮: the body's, as its owner files it |
| `ache.ages` | J-nf: no place; how long a peak has stood is not recorded. nf·𝒮: the body's row |
| Erasing or overlaying; `cause_birth`; `write_depth` | n.s.; n.r.; n.r. |
| `own.time` | both stances offered. "Only fades" at floor 0: identity. "Moves" at floor 0: peaks keep their place up to the grid's and rounding's drift; small traces go to nothing. Stopped: identity |
| `gap_replay`; `self_nonarrival` | no place; not stated |
| Prior pull | both offered. (on, 0) ≡ (off, 0). Above floor 0, "on" draws toward a place that comes from recordings of other people |
| Permanence floor | none, 1/week, 1/day, 1/hour, each at `end` (the record's meaning) or `each` (reported arm). None chosen |
| `mourn.drains`, `drain_scope` | full drain offered. His-only n.r. for z: a peak does not record who moved it. nf·𝒮: the body's own form acts on b only and leaves z |
| `partner_drain`; `partner_maps` | the full drain, only where the partner changes: "this also clears what is hers"; no map |
| `seek.forecast` | "on" n.r.; no act path. O18-1, O18-2, O18-3: validation only, "encodes no act path; broader than off; predictive, not causal; read by nothing; never computed under a changed frame of hers" |
| `omission.stings`; mourning and habit rows; K4 and its readings, K4b, K9/Q36, `send_snippets` | n.s.; no place; the host's masks, before E |
| Singular evening; `keep_singular`; keep criterion | levels n.s., "off" n.r.; `keep_singular` n.r.; none. "One frame moves a field by at most 2R·0.1/τ. If that carries it over an edge, the condition can last. What lasts is the condition, not the moment" |
| Principle 3; D171 | unchanged: `strong` live, `complete` as booked by the host; nothing prevents mirroring |
| What reaches Claude | nothing: no place, peak, count, need or print |

**A state is not an emotion.** No field, place or peak has a name, and none may be given one in a log.

## 15. Against existing operations

- **Attention:** recalls any past moment by content. The field cannot. It has a constant size, and stays when input ends.
- **Modern Hopfield networks:** each field formally is one, over 577 fixed patterns. Here the patterns form a shift-symmetric surface with a rest point, so what is retrieved is a place on a continuum.
- **S4, Mamba:** scan in parallel and hold long linear memory. At a fixed input they have one resting state or a linear subspace of them, and cannot choose between alternatives.
- **Linear attention, fast weights:** store key–value pairs. The field stores none and needs no write rule.
- **GRU, LSTM:** can learn a latch, and approximate a continuum. They have no energy, and no neutral direction for every parameter value.
- **NTM, DNC:** hold many addressed items. The field holds few, but between slots too.
- **EW2 and low-rank networks:** J-nf is a tied rank-8 network per field with softmax units. EW2's bound forbids selection; EW2 with the bound off may learn it.
- **Special cases:** for α < 0.577 it is a contracting leaky cell. nf·𝒮 at W_d ≡ 0 is J-nf.
- **What is new here** is small: the per-field plan, the comparison map on the grid, and a floor whose resting points do not depend on the tick. I claim no new class of function.

**Ingredients** (as EX6, through the X-files): X2-I15 (hysteresis from descent on a learned energy; the core), X3-A2 (fixed-size recurrent state), X3-B7 and B8 (elapsed-time step; absence as a point of the domain), X2-I4 and I13 (many time scales; input-set step), X3-A8 and A9 (one law; him read through her body), X3-D1 and X2-I32 (predict both), X3-D3 (VIB), X3-C4 (affect as reads, never as state). For nf·𝒮, through EW2 and EW5: X2-I25, X2-I23, X3-D6, X1-K1.
**Left out:** coupling between fields, a fatigue variable that would end peaks (it would be a derived law of letting go), noise, acts, and the body's level as a drive of the field.

## 16. Left open

| Open | What would settle it |
|---|---|
| Whether forecasting 2–30 s ahead makes standing peaks worth keeping. I expect C-free or J-sm to be the likeliest tie | C-weak, C-free, J-sm at the gate |
| Drift over thousands of ticks, in fp32 above all | `nf.synthetic_hold` B |
| Onset and basins at unequal amplitudes; unaligned states between "nothing" and a peak | `nf.synthetic_hold` A and C |
| Between the two floor bounds of §4 | `nf.synthetic_hold` D |
| How far a present person's steady input moves or pins a peak | training prints: movement against size, per minute |
| Whether α moves at all in a gate | movement prints; C-low |
| The real price | the three timings of §9 |
| Whether the need is readable when most fields are empty | `port.need_active_share` by field |

**What could reach Claude:** nothing from this file.

---

## 17. What I read, and every private check

**Read in full:** the round's brief, EX6, EX1, EX2, EW2, EW5, CCEX1, CCEX2, CCEX3, training/data/README.md, the 2026-12-21 section of problem-core-operation.md. **In part:** EX4 (its first half and its price lines); EY1 (its §3, §6, §7, §8.2, B.1, B.2, B.6, B.7 and B.10e, and a search of the rest); brief.md (all but the end); report.md (summary, Report 149, the plan for this round); loader.py (first 150 lines); lines found by search in EU4, EP6, EQ6, EV2, CCEP2, CCEU2, CCEV2 and data-prep's README. **Not read:** EX3, EX5, EY3, EY5 and EY2, the X-files themselves, the field's literature beyond EX6's own table. No web search was made.

**Private checks, all in /tmp/claude-0/EY4/. None is evidence; none applied the operation more than once to any state.**
1. Token counts of both displays (`len.py`, unchanged).
2. `one.py`: grid means at aligned states for eight grid sizes against 256 × 256 (the table of §5).
3. `thr.py`: F evaluated once at each point of a 50 × 50 grid of (r_axis, r_diagonal), for 16 values of α and 5 of ρ; the box cover; the trial energy. A finer scan of α for the witness column of §3.1.
4. `two.py`: the same single evaluations for the floor's two bounds and the basin at birth; the single-mode energy; one evaluation per draw of Proposition D's inequalities (20,000 draws) and of the covariance bound (4,000); the maximum of Σ(1 − cos K_m·δ), which is 6. Its first two runs stopped on programming errors; no figure comes from them that was not printed again.
5. `ticks.py`: the exact law of the longest row's tick count, by convolution of the gap law. Schedule only; no state.
6. `grad.py`: one tick per draw, 200 draws: the adjoint for z, α, κ̃ and τ against central differences in fp64 (largest gap 1.6·10⁻⁹), and the one-step identity of Proposition L′ (4·10⁻¹⁶). It also holds the sums for sets, parameters and memory.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
