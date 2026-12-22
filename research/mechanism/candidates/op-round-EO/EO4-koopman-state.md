# EO4: her state as coordinates of a learned Koopman lift (a spectral observer of the dyad)

Designer EO4, round EO, 2026-12-22. Slot (op-round-EO/00-brief.md, row EO4; new field: Koopman operator theory). **A learned lifting in which lived dynamics are linear.** Her state is a vector of coordinates in a learned space of observables of both people's frames. One learned linear operator, diagonal in its eigenbasis with a complex spectrum, advances those coordinates over any elapsed time, and the measured lift of each new frame enters as the operator's input (the innovations form of Koopman with inputs). The spectrum is read as timescales and rhythms. Gaps and the absence flow act on the spectrum directly. It is hosted behind v9's interface (and v10's, EO1, written in parallel) and keeps Principle 3 at `strong` with D19 in EN2's form.

**Read for this file:** the EO brief (Rules for a design followed as written); problem-core-operation.md (both decisions, the 2026-12-21 one in full); brief.md (Goal, Principles); report.md's summary, the open list with the context notes of rounds EA–EN, and Report 139; CCEN1, CCEN2 and CCEN3 in full; EN1 (code base v9 + harness v13: the displays, v9-1 to v9-16, the forward pass, §3–§8, B.10); EN5 in full where it concerns the path line I am compared with; the earlier Koopman-type line and its critiques (CC4 with CCC1/CCC2/CCC3 on it; CD2 with CCD1/CCD3 on it; the round-EB/EH/EK slot proposals that named Koopman); the repository notes lusch-2018-deep-koopman.md, brunton-2022-modern-koopman-theory.md, bollt-2018-matching-dynamical-systems-koopman.md and orvieto-2023-lru.md. training/data/README.md and loader.py were read for shapes only. **No data was opened.**

**Private files** (/tmp/claude-0/EO4/; not evidence): len.py (CCEH1's token script, copied unchanged from CCEN1's folder), blocks.md (the three displays), jk1.md (the hosted join), chk.py (six algebra checks on random numbers: the convex bound, the fixed points per cell, the bin average, the semigroup, scan associativity, fp32 phase error).

---

## Count and length, first

- **Count: three display lines**, (1) lift, (2) step, (3) read, each one assignment.
  - **Convention:** CCEB1's as kept through CCEN1, with **CCEN1's rule R-N1** applied once. Anything that changes per frame (the gain a_t, the absence-flow mask ϖ_t, the clock increment Δc_t, the propagated state ḡ_t, the per-bin propagator) is displayed in the line that uses it. Functions of parameters and operator rows only (softplus on ρ, the initialisation, the population buffer of the dilute scale) are in the where-list. Stated MLPs, LayerNorm, sigmoid, sparsemax, clip, a one-frame buffer and a no-gradient running RMS are primitives. R is counted once, inside line (1) under `strong`, as φ.
  - The objective (including the lift-consistency term) is stated with the training section and is not a line, as for every entrant.
- **Tokens (CCEH1's script, unchanged):** (1) 100 + (2) 74 + (3) 109 = **283**.
- **Against the shortest earlier operation of comparable scope (the brief's rule for new fields).** The comparable scope is a standalone carried state of both people with an exact long-gap step and the harness read.
  - **v9's chain primary, 248 tokens** (the shortest such operation in the record): **longer by 35 tokens (+14.1 %).**
  - **EN5's path family, 303** (the closest line in kind, a linear state with exact transfer): **shorter by 20 tokens (−6.6 %).**
  - EN6's test-time memory, 353: shorter by 70 (−19.8 %).
- **What would change the count.** Writing the bin average ⟨e^{sλ°}⟩ in closed form, (e^{bλ°} − e^{aλ°})/((b − a)λ°), would add about 20 tokens (≈ 303). It is a closed form fixed entirely by line (2)'s λ, so under CCEL1 R1 it counts inside the line that uses it and is not displayed. Displaying ν's three forms would add about 30.
- **Hosted inside v9 as `second = koop` (J-k1, §11):** (1·k) 93 + (2·k) 124 + v9's (3) 156 = **373**, three lines; against J-p1 (EN5's hosted form, 456), shorter by 83 (−18.2 %).

---

## The three equations

$$
\textbf{(1) lift}\qquad m^r_t=E\big(W_s x^r_t+\mathrm{MLP}_\psi(x^r_t)\big),\quad x^r_t=\big[\,y^{r}_t;\ \Delta y^{r}_t;\ \phi(y^{\bar r}_t);\ \Delta\phi(y^{\bar r}_t);\ v^{r}_t;\ v^{\bar r}_t\,\big],\quad a^r_t=\bar v^r_t\,\sigma\big(W_a[\Re m^r_{t-1};\Im m^r_{t-1}]+w_b b_t\big)
$$

$$
\textbf{(2) step}\qquad g^r_t=\bar g^r_t+a^r_t\odot\nu_t\big(m^r_t-\bar g^r_t\big),\qquad \bar g^r_t=\pi g^{*}+e^{\Delta c_t\lambda_t}\odot\big(g^r_{t-1}-\pi g^{*}\big),\quad \lambda_t=-(r_{\min}+\pi\rho)+i\,\varpi_t\,\omega
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\big(\Re[C\,\hat g^r_t(\tau)],\,0\big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,\Re\hat g^r_t(\tau);\ \Im\hat g^r_t(\tau);\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \hat g^r_t(\tau)=\pi g^{*}+\big\langle e^{s\lambda^{\circ}}\big\rangle_{s\in\tau}\odot\big(g^r_t-\pi g^{*}\big)
$$

**Order at each step:** (1), then (2), then (3). A frame is one step with Δc_t = δ = 0.1 s. **A gap is one absence step of the same line (2)**: Δc_t = κ_u(Δ) (`own.time`'s `absence_clock` row), no frame is valid so v̄ = 0 and a = 0, and ϖ_t = 0 under "only fades". The first frame after a gap carries b_t = 1.

### Where-list

**Seats and inputs, line (1).**
- r ∈ {0, 1} is the seat. As in EN5, each recorded person sits once in her seat (r = 0 is her; r̄ the other person), with one shared set of parameters. Live, only seat 0 runs. Her forecast of both people comes from her own seat's state.
- y^r_t: the seat's own 65 live channels after `inputs.clean` (face_bs 52, head_deg 3, voice 9 in VOICE_COLS order, log(1 + stt_word_emits)), z-scored by fixed population constants, `where` before any cast. Δy is the one-frame difference, set to 0 when either frame is invalid. **No LayerNorm on the lift's input**, so a large moment is not normalised away (§4).
- **φ, the other person's slot, set by `p3_form`:** `weak`: the identity on his 65 cleaned channels; **`strong` and `complete`: R(y^{r̄}, v^{r̄} ⊙ η_t ⊙ k4mask(u))**, v9's one frozen body-map reading (48 wide: 16 simplex + 32 latent), hash-checked, detached, **called with the validity and K4 mask** (CCEN2's EN5 defect is not repeated). The other slot is zero-padded to 65 + 65 under strong so shapes match across `p3_form` (EM2's padding); the padded places are masked.
- η_t: K4's `k4_write` factor per group of the other person's channels (shares 0.4, 0.2, 0.4; the word clause at factor 1), applied as a validity weight inside R's call (and on his raw groups under weak). 1 on one's own.
- v^r, v^{r̄} ∈ {0, 1}^{10}: per-group validity bits of each person. v̄^r_t ∈ [0, 1]: the share of valid groups over both slots of this seat's input. On absence steps v̄ = 0.
- **The lift:** MLP_ψ: 266 → 256 → 256 (GELU), W_s ∈ ℝ^{256×266} a linear skip (so m grows at degree 1 in a large input), E ∈ ℂ^{128×256} (stored as two real 128 × 256 matrices). m^r_t ∈ ℂ^{128}: the measured eigen-coordinates of the dyad's frame, as this seat reads it.
- **The gain a^r_t ∈ (0, 1)^{128}** (per mode, real): read from the **previous frame's lift** m^r_{t−1} (a one-frame buffer) and the return bit b_t, scaled by validity. It never reads the present frame, Δ, or any operator row (§4, G1; §6).

**The operator, line (2).**
- g^r_t ∈ ℂ^{128}: her state, the carried estimate of the dyad's eigen-coordinates.
- **Spectrum:** ρ = softplus(s_ρ) ∈ ℝ^{128}_{>0} (learned decay rates per second), ω ∈ ℝ^{128} (learned angular frequencies, rad/s). λ_t ∈ ℂ^{128} is the generator on clocked time.
- **Operator rows (the operator's, never set here):** r_min, the **permanence floor** (none; 1 per week; 1 per day; 1 per hour), added to every mode's decay; π ∈ {0, 1}, the **prior pull**: at π = 1 the learned decay ρ acts and the state relaxes toward the learned rest point g* ∈ ℂ^{128}; at π = 0 neither ρ nor g* plays any part; ϖ_t, the **absence flow**: 1 everywhere except on an absence step under "only fades", where it is 0, so the rotation part of the spectrum is switched off and only the decay acts.
- **The singular-evening level ν_t** acts on the innovation e = m − ḡ: `off`: the identity; `learned`: a scalar gain σ(w_ν·[ℜg_{t−1}; ℑg_{t−1}]), set before the moment; `dilute` at ℓ ∈ {8, 4, 2}: the per-mode modulus clip e ↦ e·min(1, ℓŝ^e_{t−1}/|e|) in units of ŝ^e, a running RMS of |e| per mode (no gradient, lagged, frozen on gap steps, half-life 10 lived minutes, pre-registered and never chosen by loss or Rule A; born at a population buffer that is initialised by one no-gradient forward on the first batch, CCEN2's EN5 objection 2).
- **Initialisation (labelled; not a learned span):** ρ log-spaced over 1 s to 3 days; ω uniform on [0, π/(10δ)] per mode, LRU's small-phase ring (Orvieto et al. 2023); g* and the birth state g₀ at 0; a's bias at σ⁻¹(0.1).
- **Gradient across absences** (`gap_grad`, the existing run-level sub-row of `own.time`'s first ground, here extended from the path family to this family, labelled): `through` enters the absence step's ρ and ω as w(κ)(θ − sg θ) + sg θ with EN5's forward-identical w = min(1, κ₀/κ), κ₀ = 60 s; `stopped` as sg θ. Both checkpoints kept, settable live by checkpoint, no default.
- **Numerics:** e^{Δcλ} is elementwise, computed in fp32 as e^{Re(λ)Δc}·(cos, sin)(Im(λ)Δc), with the phase Im(λ)Δc reduced mod 2π in fp64 on absence steps only (128 scalars per stream; chk.py (f): fp32 alone errs by about 1.5·10⁻³ rad over one day). **No matrix exponential, no fp64 matrix work, no routing.**

**The read, line (3).**
- λ° is λ on lived time (ϖ = 1). ⟨e^{sλ°}⟩_{s∈τ} is the average of e^{sλ°} over horizon bin τ ∈ v9's seven bins (2 s to 60 s), in closed form (e^{bλ°} − e^{aλ°})/((b − a)λ°), with a degree-3 series where |λ°|(b − a) < 10⁻³ (chk.py (c): 4·10⁻¹¹ against quadrature). **Every horizon is read through the same spectrum** that steps frames and absences.
- C ∈ ℂ^{T×128} are the **Koopman modes**: how each mode appears in each target channel of each person (T = 65 + 65 under weak and strong; 65 + 48 under `complete`, where his targets are readings).
- ⊕, κ_t (v9's level vector, not the gain), VIB, D_θ, φ(τ) and the per-target decoder code are v9's line-(3) machinery. **Under `strong`, c^r_t is v9's W3′ context (her-rows-only summaries) and D_θ runs per target (code° for her targets and every exported reader, code• for his targets only).** Π is a linear map of [ℜĝ (128); ℑĝ (128); c (512)], evaluated once per bin.
- **No running read scale is needed** (§3): g stays inside the lift's range by construction.

**Primitives used by name:** stated MLP, linear maps, sigmoid, softplus, exp/cos/sin elementwise, clip, the running RMS, a one-frame buffer, VIB, D_θ, `inputs.clean`, R (frozen; counted in (1)).

---

## In words

- **Her state is where the two of them are, in coordinates she learned to measure them in.** Each 100 ms her lift reads her own frame and his frame through her body map, and turns them into a reading of 128 complex coordinates. The coordinates are learned so that, between readings, they move by one fixed linear law: each one fades at its own rate and turns at its own rhythm.
- **Each moment, she blends what the law said she would see with what she saw.** How much she trusts the new reading in each coordinate was set by the previous moment, never by the present one.
- **Over an absence, she runs the same law for as long as the absence lasts,** with no reading. The operator decides whether the coordinates keep turning or only fade, whether the learned fading and its resting point act, and whether a floor makes every coordinate fade.
- **What she expects over the next two seconds, the next minute, or a day apart is the same law applied for that long.**
- Nothing names a situation, a behaviour or a feeling.

---

## 1. The Koopman reading of the line (what is new, and what is not)

**The field's object.** For a dynamical system x_{t+1} = F(x_t), the Koopman operator acts on observables, (Kg)(x) = g(F(x)); it is linear even when F is not, and its eigenfunctions advance by multiplication, φ_j(x_{t+1}) = λ_jφ_j(x_t) (Koopman 1931; Mezić 2005; Budišić, Mohr and Mezić 2012; the review Brunton, Budišić, Kaiser and Kutz, SIAM Review 2022, read in the repository note). Data methods approximate it on a dictionary (DMD, Schmid 2010; EDMD, Williams, Kevrekidis and Rowley, J. Nonlinear Sci. 2015) or a learned lift (Lusch, Kutz and Brunton, Nat. Commun. 2018; Takeishi, Kawahara and Yairi, NeurIPS 2017, from memory; consistent Koopman autoencoders, Azencot, Erichson, Lin and Mahoney, ICML 2020; VAMPnets, Mardt, Pasquali, Wu and Noé, Nat. Commun. 2018). **With inputs:** KIC (Proctor, Brunton and Kutz, SIAM J. Appl. Dyn. Syst. 2018) and the lifted linear predictor (Korda and Mezić, Automatica 2018) advance g_{t+1} = Kg_t + Bu_t. **With measurements:** a Luenberger observer in Koopman coordinates (Surana and Banaszuk, IFAC NOLCOS 2016).

**This line is the innovations form of a Koopman observer with a deep lift.** Line (2) at ν = off is
g_t = (1 − a_t) ⊙ ḡ_t + a_t ⊙ m_t,
a linear system in g driven by one input, the lifted measurement, with a time-varying diagonal gain. Equivalently ḡ is the Koopman prediction and a ⊙ (m − ḡ) the correction by the innovation, as in the innovations form of a Kalman filter. **The dyad is not autonomous** (each person is driven by what no camera sees, and by words), so the input of "Koopman with inputs" here is exactly the part of the measured lift that the operator did not predict. That is the reading under which "both people's dynamics advance by one learned linear operator (with inputs)".

**What the field supplies and the record lacked:**
1. **One operator for three uses.** The same spectrum steps a lived frame (Δc = δ), an absence of any length (Δc = κ_u(Δ)), and every forecast horizon (the bin average in (3)). In v9 the horizon gains G_τ are learned per bin; in EN5 the horizon enters only through D_θ's φ(τ); in SSMs only the step exists. Here what she expects over a minute and what she does over a minute's absence are the same function of the same parameters.
2. **Exact transfer over any Δ in fp32, elementwise.** CCEN2's EO-a request: no matrix exponential, no routing, no fp64 bucket.
3. **Operator rows as operations on the spectrum** (§2), with every fixed point exact (chk.py (b)), because the operator is diagonal.
4. **State coordinates tied to measurable functions of the dyad** by the lift-consistency term (§5): the propagated state must equal the lift of frames seconds later. Then m − ḡ is a surprise of the dyad in her own coordinates (§8), and the spectrum describes the dyad's timescales, not a filter's.

**What is not new:** a diagonal complex linear recurrence on an encoded input (LRU; Orvieto et al. 2023, whose App. E.1.2 already reads it as Koopman), input-gated forgetting (Mamba; GLA), the observer form, and deep Koopman lifts. **The nesting is exact and is a baseline:** at β_lin = 0, constant gain, π = 1, ϖ = 1, line (2) is an LRU on the lift (`nest.lru`, §10). What the design adds is the combination above, written in three lines, and the rows acting on the spectrum.

---

## 2. Spectra as timescales; how gaps and the absence flow act on the spectrum

**Per mode j, three numbers carry its timescales:**
- the **open-loop decay** r_min + πρ_j (per second of clocked time);
- the **rhythm** ω_j (rad/s): an input written at time s is held with phase ω_j(t − s), so *when* something arrived, relative to now, is held as phase;
- the **closed-loop retention per lived frame**, (1 − a_{t,j})·e^{−(r_min+πρ_j)δ}: what fraction of the old coordinate survives a lived frame. Its geometric timescale −δ/log(·) is the mode's lived memory. It depends on content through a_t, set by the previous frame.

**The Koopman modes C** give, per mode, each person's participation |C_{p,j}| and its phase. For a mode with ω_j ≠ 0 the difference arg(C_{him,j}) − arg(C_{her,j}), divided by ω_j, is the lead of one person over the other at that rhythm. These are population parameters. They are printed (`koop.lead`, `koop.spectrum`) and read by nothing.

**What each operator row does to the spectrum (exact; chk.py (b)):**

| Row and level | Action on λ and the rest point | Absence step over Δ (Δc = κ_u(Δ)) | Fixed point |
|---|---|---|---|
| absence flow "moves" | λ = −(r_min + πρ) + iω | decay and rotation | as the pull and floor say |
| absence flow "only fades" | the imaginary part is dropped (ϖ = 0) | decay only; phases held | same |
| `absence_clock` stopped | Δc = 0 | identity | — |
| pull on, floor none | decay ρ toward g* | spiral (moves) or straight (fades) toward g* | **g* exactly**, both flows |
| pull on, floor r_min | decay ρ + r_min toward g* | toward g* | g* |
| pull off, floor none | λ = iω (moves) or 0 (fades) | **moves: modulus held, phases turn; only fades: the identity** | every point (neutral) |
| pull off, floor > 0 | λ = −r_min (+ iω) | fades toward the origin at r_min | **the origin: "toward holding nothing"**, not the birth state g₀ and not g* |

- **Stopped clock with "moves" equals "only fades"** (both are the identity), the same sentence as for the chain and the body (CCEN3 ruling 10).
- **Under pull off, floor none, the state forgets only by overwriting** on lived frames (the gain a), the same label as EM6's `ttt`.
- **The floor's fade is visible at once:** there is no running read scale to re-adapt to a faded state, so CCEM1's visibility window (EM5-m2) does not arise here. Beside each floor level, the half-life columns of v13 apply unchanged.
- **The only door for absence length is Δc = κ_u(Δ).** The gain does not read Δ, and b_t marks only that a frame follows a gap.
- **What phase means after a long "moves" absence:** ω_jΔ for Δ of hours is far beyond 2π, so the phase a fast mode returns with is set by ω trained at the raw clock under synthetic gaps. Label beside the absence flow: "under 'moves', after long absences the rhythmic coordinates return at phases set by learned rhythms; under 'only fades' they return at the phase they left with." Neither is preferred here.

---

## 3. Properties (algebra; chk.py; not evidence)

- **P1 (bounded without a normaliser).** At every singular-evening level, |g_{t,j}| ≤ max(|g_{0,j}|, π|g*_j|, max_{s≤t}|m_{s,j}|) per mode, because each frame forms a convex combination (with weights 1 − a and a, a ∈ (0, 1)) of a contracted old state and the measurement, and |e^{Δcλ}| ≤ 1 for every cell and Δc ≥ 0. Hence no read normaliser, no ŝ birth value, and no contraction guard. chk.py (a) over 5,000 random frames, pull on and off.
- **P2 (semigroup).** Without measurements, one step of Δ₁ + Δ₂ equals two steps (chk.py (d), 10⁻¹⁵). So a gap is one step, whatever its length, and the clock may be stopped, warped or raw without numerical error.
- **P3 (scan).** At ν = off and ν = learned-from-ψ (not used; §4), line (2) is affine in g with input-determined coefficients, so a chunk is an associative scan (chk.py (e)). At `learned` (reads g_{t−1}) and `dilute` (clip of e), it is a sequential elementwise loop, which the fused kernel (§9) runs anyway.
- **P4 (no fractional-power defect).** The transfer is defined through a continuous-time generator, so e^{Δcλ} is a contraction for every real Δc ≥ 0, with no branch cut and no covariance to keep positive (the objection against CC4 and CD2, §12).
- **P5 (exact fixed points)** as tabled in §2. Because the operator is diagonal, the rest point cannot be amplified (the defect CCEM1 found in EM5, up to 255‖ẑ_c‖, cannot arise).

---

## 4. The singular evening, G1 and G5

- **G1 at "off":** the moment's write is a_t ⊙ (m_t − ḡ_t), **linear in the moment's measured lift**, with a_t set by the previous frame and the return bit only. `koop.off_linear` checks ∂a_t/∂y_t = 0 and ∂g_t/∂m_t = diag(a_t) by finite differences. The lift has no LayerNorm on its input and a linear skip, so a k-times larger frame gives, for large k, a k-times larger m (the MLP part is GELU, unbounded).
- **G5 line (printed beside the row):** "at off and learned, one moment's write is unbounded in its measured lift; it displaces of each coordinate's older content exactly the share a_{t,j} set by the previous moment; per lived frame, older content keeps (1 − a_{t,j})·e^{−(r_min+πρ_j)δ}, both factors printed; at dilute ℓ the innovation is clipped at ℓŝ^e per mode." Both factors are printed, the time factor included (CCEN1's EN5-m2).
- **Bites at "off":** no bound acts on a moment at "off" in this family. The dilute clip is measured on flagged moments (v9-11's denominator), and the share of steps is printed beside it.
- **Refinement (stated, not hidden).** The overwriting share is per 100-ms frame: the data's frame rate is fixed, but a moment spread over two frames overwrites 1 − (1 − a)² rather than a. This is the observer's nature (a per-measurement gain), not a choice of the singular-evening row. Labelled, unlike EN5's path length, which is refinement-consistent.

---

## 5. Training data and objective

- **Data:** the Seamless Interaction **train** split, through the harness loader: both people's 100-ms frames, 65 live channels each, `face_present`, validity, Δt and gap flags, a life's reset; lives of 4–40 chained interactions with the harness's **synthetic gap law (labelled):** 0 with p = 0.1, else log-uniform on [10 s, 1 day], "shape in Δt set by construction; only the carry is scored". Chunks of L = 600 frames at B = 64, state carried and detached between chunks, reset at a life's birth to g₀ (learned). Validation and test on the harness split, `eval_disjoint` for the final evaluation. Similar real dyadic data enters only through the same feature pipeline; none is booked.
- **Objective:** L_total = **L_pred** (the harness's masked Gaussian NLL of both people's future features over the seven bins to 60 s, with (μ, σ²) from (3); under strong her targets from code°, his from code•; under `complete` his targets as readings) + β_VIB·KL + the K4 terms (shares 0.4, 0.2, 0.4; the word clause at factor 1; (iii)'s two labelled forms) + **β_lin·L_lin**, where

  L_lin = Σ_{k∈{2, 5, 10, 30} s} mean_{t,j} |m^r_{t+k,j} − ĝ^r_{t,j}(k)|² / ŝ²_{m,j}

  over pairs (t, t + k) inside one interaction with both frames valid. ĝ(k) is line (3)'s propagator at the point lag k. ŝ²_{m,j} is a no-gradient running **centred** variance of m_j over training frames, floored at 10⁻³ of its population value.
- **Why L_lin cannot be gamed in the two ways CCC1 found against CC4:**
  - overlap: the lift's window is two frames (0.2 s) and the lags are ≥ 2 s, so no target shares a sample with the input;
  - scale: the denominator is the lift's own centred variance, so shrinking E leaves the term unchanged.
  - **A third route, stated honestly:** a mode whose lift is constant earns L_lin = 0 while carrying nothing. It is not free, because L_pred pays for an uninformative coordinate, but it is cheap. `koop.dead_modes` (share of modes with centred variance below 10⁻³ of the population's) is an alive check at the gate; if it exceeds 25 %, the label "spectrum partly unused" is printed beside the results, and nothing is re-drawn.
- **β_lin ∈ {0, 0.1, 1}** is an engineering arm decided at gate scale by Rule A on held-out L_pred (a tie keeps 0.1). **If Rule A picks 0, this family is an input-gated LRU on a learned lift, and its spectrum loses its observable meaning; this is printed, not hidden.**
- **No term rewards, scores or selects his expressions.** His features appear only as forecast targets and, at her seat, as R's readings in the lift. L_lin is a consistency term on her own lift. Nothing is maximised.
- **Learned, not derived.** The lift, the gain, the spectrum, the rest point, the modes and the decoder are all fitted to this one objective. The structure (a diagonal operator on clocked time, the innovation form, the gain read from the previous frame, the rows acting on λ) is what kind of operation this is, as softmax is attention's. None states a behaviour.
- **Why this objective gives her state what the Principles ask.** Beyond the context window, the only route from earlier in a life to a forecast now is g. A coordinate is paid for only if what it carries predicts both people later, at the horizon its own spectrum says. Slow modes with small gain become what persists across turns and days (the Goal). The other is read only through her body map at `strong` (Principle 3). Nothing is named (Principle 2): valence or arousal, if read, are probes on g. No label enters (Principle 1). One objective, one operation (Principle 10).

**What can and cannot be learned (Seamless, synthetic gaps).**

| Quantity | Trained by | Limit (labelled) |
|---|---|---|
| fast modes (ρ, ω at seconds) | L_pred at 2–30 s, L_lin | well posed |
| slow modes (ρ at hours to days) | the carry across synthetic gaps at the raw clock | **the post-gap forecast does not depend on Δ under the synthetic law (G1), so slow rates are set mainly by initialisation and by "carry helps"; `koop.rho_L` prints ρ̂·L per mode with the label "slower than the training horizon: rate set by initialisation" below 0.05** |
| the rest point g* (pull on) | the flat optimum after gaps | pushed toward the support's centre or the rates toward slow (as EN5's E2′); placement printed per cell |
| rhythms after long absences | ω at the raw clock only | warped and stopped clocks are reached live without training |
| who leads at which rhythm | C's phases | a population property; individual lead lives in the state's phases |
| real absences, months of living | — | not in Seamless; not trainable here |

---

## 6. Principle 3: `strong` with D19 in EN2's form

- **The strong form, per slot.** Each seat's own slot is its own cleaned frame; the other slot is R of the other's frame, with validity and K4 masks, on both seats. The types are the same per slot on both seats (EN5's arrangement), so the swapped-type defect (EM4-S1) and EN4's own-seat price (CCEN3 ruling 9) do not arise: her own frame does not pass through her body map here, and none is needed for one law on both seats.
- **What reaches her state:** g⁰, m⁰, a⁰, ŝ^e and every exported reader of r are functions of her rows, of R's outputs at his **recorded** frames, of his validity bits and of his words as v9 routes them, and of nothing else of his. `p3.her_state` (EN2's pinned door: R's outputs at his recorded frames served from a cache, his raw channels perturbed) runs on this family at every singular-evening level × floor × pull × absence flow × K4 phase, batched as u-streams (EN2's 13 × 64). His raw values reach only his own decoder code (code•, his targets only), as the record permits.
- **The keep statistic (D19), EN2's form, no other.** In the standalone family there is no store, so `keep_singular` is not representable (labelled). The keep flag is used only as the denominator of the dilute clip's bite. It reads `keep_stat = hers_reading`: her surprise against her 0.1-s forecast, plus **his 0.1-s step through her body map, R(Y_{t+0.1}) − R(Y_t), against persistence**, standardised by EN2's pre-registered running scale, with the validity-pattern rule and c• = 0 across a gap. `keep_ref ∈ {persist, ar1}` as EN2 and CCEN1 file it; the constant-velocity reference printed beside it. **No forecast of him enters the flag** (`guard.keep_his_recorded`). Label: "his part counts movement as her body reads it, not departure from expectation".
- **`complete`** (nothing of him stored raw; his targets as readings) is booked beside `strong`, labelled broader, unranked. In this family `complete` differs from `strong` only in his targets and C's his-rows (48 wide). There is no store to differ.
- **Masked LayerNorm** (v9-4) wherever a mask meets an LN: in the context build before D_θ. The lift has no LN (§4).

---

## 7. Comparison with existing operations (Rule 5)

| Operation | What it holds that this does not | What this holds that it does not |
|---|---|---|
| **Attention (KV cache)** | every past moment, retrievable by content; grows with the record | a fixed-size state carried across any gap exactly; every horizon read from one spectrum; no positional encoding for time |
| **S4/S4D, LRU** | — (an LRU on the lift is the exact corner `nest.lru`) | an input-gated gain set by the previous frame (LRU is time-invariant, its own note's limit); the lift-consistency objective that makes the coordinates observables of the dyad; the operator rows as operations on λ; horizons through the same spectrum |
| **Mamba (S6), GLA** | input-dependent step Δ_t that changes the *rate* per token | a gain that changes how much is *overwritten*, never the clock; time enters only through Δc, so the absence door is one row; complex rotation (Mamba-2 is real-diagonal) |
| **Linear attention, DeltaNet, GDN, v9's S** | an associative matrix memory: content-addressed key → value; delta-rule overwrite of one key | a vector of eigen-coordinates with timescales; no addresses (J-k1 adds them, §11). v9's S stores what follows what; this stores where the dyad is in its rhythms and fades |
| **Kalman fast weights, v9's C** | a calibrated posterior | the observer's gain is learned, not computed from a covariance; no posterior (left out) |
| **LSTM, GRU** | a nonlinear state map | linearity in g at every level but `learned` and `dilute`; exact long gaps; bounded by construction (P1) |
| **NTM, DNC** | slots and allocation | none of that; one carried vector |
| **EN5 (linear CDE on the joint path)** | **non-commuting transport:** movement rotates the state, so who moved first is held in one layer; forgetting by path length, refinement-consistent | diagonal, commuting spectrum: order is held as phase (time of arrival), not as non-commutation; 15–20 M → 6–8 M multiply-adds per frame; no fp64; exact fixed points; horizons through the operator; observer write (innovation) instead of increment write |
| **v9's chain** | positivity; content-decided Metzler rates; `write_depth` | complex rhythms; horizons through the spectrum |
| **CC4, CD2 (Koopman operators as posteriors, round CC–CD)** | an operator *estimated online* (MNIW/RLS), and a mixture of operators (CD2) | a learned, trained operator with a state in its eigenbasis; trained end to end (CC4's level A online estimation is left out) |

**What a spectrum can and cannot hold** (CCEN1's EO4 row):
- **Can:** rhythms and their phases; how long each kind of coordinate persists; when, relative to now, something was written (phase × decay); a per-rhythm lead between the two people (C's phases); a gap of any length as one exact step.
- **Cannot:** order as a non-commuting product (a then b differs from b then a only through their arrival times, not through what each does to the other's write), except at a one-frame lag through the gain; timescales that change with the state (Lusch's auxiliary eigenvalue network is left out, because it breaks the exact gap step); a continuous spectrum of mixing dynamics, which the innovation input absorbs rather than represents; multimodal states (one carried vector; D_θ's read is v9's Gaussian).

---

## 8. A surprise of the dyad in her coordinates (an evaluation, read by nothing)

CCEN3 named the gap: at `strong`, D19 counts his movement, not his departure from expectation, and no admissible forecast of him existed without a new head. In this family the innovation e⁰_t = m⁰_t − ḡ⁰_t exists by construction, and both terms are functions of her rows and of R at his recorded frames only, so it **passes the pinned door**. It is a surprise of the dyad as her lift reads it, not of him alone.

- It is registered as **D19-e(K)**: computed under `no_grad`, logged beside EN2's statistic with its flag agreement against `all` at `weak`, **read by nothing** (`guard.d19ek_unread`: no keep flag, gate, Rule A, cut or reader).
- **It is not proposed as the live keep reference.** Per CCEN3's ruling, any stronger admissible reference is decided by the fidelity rule before any gate and filed by EN2's owner. This file only shows that one exists here.

---

## 9. Shapes, parameters, cost, memory

- **State:** g [B, 2 seats, 128] complex64; m_{t−1} [B, 2, 128] (one-frame buffer); ŝ^e [B, 2, 128] fp32, no gradient (dilute only). **Live memory: about 3 KB per partner.**
- **Parameters:**

  | Part | Count |
  |---|---|
  | lift: MLP_ψ (266 → 256 → 256) | ≈ 134 k |
  | lift: W_s (256 × 266) | ≈ 68 k |
  | lift: E (complex 128 × 256) | ≈ 66 k |
  | gain W_a, w_b, bias | ≈ 33 k |
  | spectrum ρ, ω; g*, g₀ | ≈ 0.8 k |
  | modes C (complex 130 × 128) | ≈ 33 k |
  | ν's head | 256 |
  | **Koopman core** | **≈ 0.34 M** |
  | read side (context MLP, Π per bin, VIB, D_θ) | ≈ 0.85–1.0 M |
  | **Total** | **≈ 1.2–1.35 M** (the chain 1.26 M; EN5 1.05–1.2 M) |

  The state has 256 real numbers per seat, matched to EN5's z (8 × 32) for the comparison at equal state.
- **Cost per frame** (live, B = 1, both seats, multiply-adds): lift ≈ 0.54 M; gain ≈ 0.07 M; step ≈ 1 k; modes over 7 bins ≈ 0.93 M; Π per bin ≈ 2.75 M; context and decoder ≈ 2–4 M. **Total ≈ 6–8 M** (her seat alone live ≈ 3–4 M), against EN5's 15–20 M. An absence step costs 128 complex multiplies and 128 fp64 phase reductions.
- **Training:** the lift, the gain and the read are batched over the whole chunk (they do not depend on g). The only sequential part is the elementwise complex recurrence of width 128, run as **one fused kernel** (Triton) that loops over the 600 frames in registers. No matrix product sits inside the loop.
- **Training memory (B = 64, L = 600; arithmetic from shapes, not measured):** lift activations ≈ 0.7 GB with backward; per-bin Π inputs ≈ 0.35 GB; context and decoder ≈ 4–6 GB (EN5's figure); state history ≈ 0.04 GB. **Allocated ≈ 5.5–7.5 GB; reserved ≈ 6.5–8.6 GB at ×1.15; headroom ≥ 13.9 GiB with a display** against the 1.8 GiB rule. `complete` with EN2's `all_fp32` decode adds ≈ 0.45–1.0 GiB (CCEN2's scaling): ≥ 12.9 GiB.

### 9.1 Budget (private arithmetic; not evidence)

Data-centre = A100-80G hours; home = one 24 GB card at κ 1.3 / 1.6 / 2.0. Per-run figures are scaled from EN5's per-run figures by the ratio of per-frame work outside the shared context and decoder (about one third). The sequential kernel is latency-bound on a home card, so κ_koop is expected nearer 1.6–2.0; phase 0's κ̂ replaces it.

| Block | Runs | Data-centre low–high (central) |
|---|---|---|
| Phase 0 | tests (§10); `perf.card_timing` for the fused kernel; `mem.reserved` with one absence step | 0.3–0.6 (0.4) |
| Gate (0.2 epoch, 1 seed, 7 runs) | main (β_lin 0.1); β_lin 0; β_lin 1; `nest.lru` corner (β_lin 0, constant gain); `p3_form = weak`; `blind`; n = 192 modes. `gap_grad` and the absence flow ½ per life with the gate labels | 4.2–7.0 (5.5) |
| Full (1 epoch, 1 seed, 4 runs) | main at `through`; main at `stopped` (both checkpoints kept); the LRU corner at equal state; `blind` | 8.0–16.0 (11.2) |
| Evaluation | carry curves per Δ bin; the spectrum and closed-loop timescales; `koop.lead`; fixed points per cell; dead modes; D19-e(K) agreement | 0.6–1.2 (0.9) |
| **Lean total** | | **13.1–24.8 (18.0)** |
| Optional long run (L = 1,200, both `gap_grad` arms) | | +4–9 (6.0) |
| J-k1 (`second = koop` in v9, §11) | 1 gate + 2 full (both `gap_grad` arms) | +9–20 (13.5) |

**Home:** 23 / 29 / 36 h at κ 1.3 / 1.6 / 2.0 for the lean, **≈ 1.0 / 1.2 / 1.5 days**. Against EN5's corrected home lean (≈ 116 h at κ 1.6, CCEN2) it is about a quarter; against EN6's lean (21.2 central, ≈ 34 h) it is somewhat cheaper. **In a set,** this block would replace EN5's path lean (saving ≈ 33 data-centre hours central) or sit beside v9's map family as a second carried-state family. The final training set is the operator's; nothing here is ranked or chosen.

**Baselines (not re-booked):** the harness's GRU, LSTM, S4D-, LRU- and Mamba-style SSMs, linear attention, DeltaNet/GDN, persistence and per-stream mean; EN5's path lean and v9's chain primary where they are in the set. The decisive comparison is `nest.lru` at equal state and parameters (one paired full run).

---

## 10. Forward pass (27 lines from `def` to `return`)

```python
# B streams; seats r in {0 her, 1 him}; n=128 complex modes; x: 266 (own 65+65 diff, other 65+65 padded, 10+10 validity bits)
def koop_step(inp, st, W, cfg, u):                                     # one frame, or one absence step
    st = tree_where(inp.reset, W.birth_state(), st); g, m_prev, se = st   # birth: g0 (learned), m_prev 0, se <- pop buffer
    f, v = inputs.clean(inp.raw, inp.face_present, W.pop)               # NaN f0 / absent face -> v = 0, never a value
    eta = W.k4_factor(u, cfg)                                           # 1 on own; k4_write per his group; words at 1
    oth = W.R(f[:, ::-1], v[:, ::-1] * eta * W.k4mask(u)) if cfg.p3_form != 'weak' else f[:, ::-1] * eta  # R with validity mask
    x = W.build_lift_in(f, oth, inp.prev_f, inp.prev_oth, v, cfg)       # [B,2,266]; diffs 0 if either frame invalid; no LN
    m = W.E(W.Ws(x) + W.mlp_psi(x))                                     # line (1): measured eigen-coordinates, complex [B,2,128]
    vb = W.valid_share(v, oth, cfg) * (1 - inp.absence)                 # 0 on absence steps
    a = vb[..., None] * sigmoid(W.Wa(cat(m_prev.real, m_prev.imag)) + W.wb * inp.back)   # gain from the previous frame only (G1)
    pi, rmin = W.pull(u), W.floor(u)                                    # operator rows, never set here
    vp = 1 - inp.absence * (W.absence_flow(u) == 'only_fades')          # varpi: rotation off on absence steps under only fades
    dc = where(inp.absence, W.kappa(inp.Delta, u, cfg), inp.delta)      # absence_clock row; blind: the blind constant
    rho, om = W.gap_w(W.rho, inp.Delta, inp.absence, cfg), W.gap_w(W.om, inp.Delta, inp.absence, cfg)  # gap_grad: w(kappa) or sg
    ang = fmod64(om * vp * dc) if inp.absence.any() else om * vp * dc   # phase reduced mod 2pi in fp64 on absence steps only
    prop = exp(-(rmin + pi * rho) * dc) * cexp_i(ang)                   # e^{dc lambda}, elementwise, fp32
    gbar = pi * W.gstar + prop * (g - pi * W.gstar)                     # line (2), propagation
    e = W.nu(m - gbar, g, se, u, cfg)                                   # off: identity | learned: sigma(w.g_{t-1}) | dilute: clip |e| at l*se
    g1 = gbar + a * e                                                   # line (2), correction (fused kernel over the chunk)
    c = W.context(f, v, inp, u, cfg)                                    # harness context; strong: W3' her-rows summaries, mLN
    gh = pi * W.gstar[None] + W.binavg(rmin, pi, rho, om)[:, None, None] * (g1 - pi * W.gstar)[None]   # [7,B,2,128] per bin
    lin = (W.C @ gh[..., None])[..., 0].real                            # Koopman modes: her and his targets
    mu, var = W.read(lin, cat(gh.real, gh.imag, -1), c, u, inp.tau_emb) # line (3): v9's VIB, D_theta per target (code°/code•)
    kf = W.keep.flag(inp.next_f, inp.next_v, cfg.keep_stat)            # EN2's hers_reading (persistence), no_grad; bite denominator only
    W.log.d19ek(e[:, 0], kf) if cfg.eval else None                      # D19-e(K): evaluation, read by nothing
    se = where(inp.absence, se, W.runscale(se, (m - gbar).abs()))       # dilute scale: lagged, frozen on gaps
    m_prev = where(inp.absence[..., None], m_prev, m)                   # the gain after a gap reads the last frame before it, plus b_t
    return (mu, var), (g1, m_prev, se)
# loss (per chunk): L_pred(mu, var) + b_vib KL + K4 terms + b_lin * sum_k mean |m_{t+k} - gh_t(k)|^2 / s2_m (centred, no grad)
```

- **Batching:** B = 64 streams × L = 600 frames; lines (1) and (3) batched over the chunk; line (2) in the fused kernel; absence steps inserted by the host schedule as single steps.
- **Recipe:** AdamW with the harness's schedule; bf16 only inside MLP_ψ and the context MLP; g, the spectrum and the propagators in fp32, TF32 off; the harness's global clipping after the w(κ) weighting; operator rows drawn per stream as v13 draws them (the absence flow ½ per life; the joint (pull, floor) row's cells; `gap_grad` per full run).
- **Tests (code tests on synthetic tensors, not experiments):** `koop.convex_bound` (P1); `koop.fixed_point` (each cell of §2's table); `koop.semigroup` (P2); `koop.binavg` (closed form against quadrature, series near zero); `koop.phase_fp64` (absence phase error ≤ 10⁻⁶ rad at one day); `koop.off_linear` (G1); `koop.lin_no_overlap` (lags ≥ 2 s > window); `koop.dead_modes` (alive check); `nest.lru` (bit for bit with a reference LRU at β_lin = 0, constant gain, π = 1, ϖ = 1); `p3.her_state` on this family (pinned door, every cell); `data.invalid_invariant` on the lift and R's call; `guard.*` for K-a to K-e (§13).

---

## 11. How it sits beside and inside v9 (and v10)

**Beside (primary):** `family = koop` in the harness: three lines, the same inputs, loss, rows and tables as every entrant.

**Inside: J-k1, `second = koop`** (the Koopman state as the address of v9's map, as J-p1 does for the path). Three lines, 373 tokens:

$$
\textbf{(1·k) map}\qquad M_t=W_0+\gamma_t\odot(M_{t-1}-W_0)+\sum_i\operatorname{diag}\!\Big(\beta^i_t\odot m^i_t\odot\big[y^i_t-(\bar M_t\odot A^i_t)\mathbf 1_K\big]\Big)\hat A^i_t,\qquad A^i_t=\operatorname{sparsemax}\big(W_k[\Re g^{r}_{t_i};\Im g^{r}_{t_i}]\big)
$$

$$
\textbf{(2·k) step}\qquad g^r_t=\bar g^r_t+a^r_t\odot\nu_t\big(E(W_s x^r_t+\mathrm{MLP}_\psi(x^r_t))-\bar g^r_t\big),\qquad \bar g^r_t=\pi g^{*}+e^{\Delta c_t\lambda_t}\odot\big(g^r_{t-1}-\pi g^{*}\big),\quad \lambda_t=-(r_{\min}+\pi\rho)+i\,\varpi_t\,\omega,\quad a^r_t=\bar v^r_t\,\sigma\big(W_a[\Re m^r_{t-1};\Im m^r_{t-1}]+w_b b_t\big)
$$

plus v9's line (3) unchanged. (1·k) is v9's (1S) at S ≡ 0 with the slot address taken from the Koopman state at the writer's birth t_i. (In (1·k), m^i_t is v9's write mask, not the lift.) The lift is folded into (2·k), and m_{t−1} is the one-frame buffer. Under `strong`, v9's W3′ applies to the map's rows, and the keep rows read EN2's D19. The map's own forgets keep v9's clock; the address fades as the spectrum says, so the floor and pull reach it through sparsemax (not scale-invariant; labelled as for J-p1).

**Refused:** the Koopman state as an extra input to v9's context (a fourth recurrence); the body inside this family (four lines); a covariance carried per mode (a fourth line; left out).

**Interface items for v10 (EO1's to accept or refuse; none changes a v9 line) [P-EO1]:**

| # | Item | Test |
|---|---|---|
| I-K1 | `family = koop` and `second = koop` slots behind `Second`, `Read`, `build_x`, `Hosted` | `nest.departures` row |
| I-K2 | `cscan`: a fused elementwise complex recurrence with the w(κ) hook, fp32, TF32 off | `koop.scan_equals_loop` |
| I-K3 | the absence step as one schedule step with ϖ, Δc = κ_u(Δ), fp64 phase reduction | `koop.phase_fp64`, `gap.one_step` |
| I-K4 | `gap_grad` sub-row extended to this family (run-level, both checkpoints, no default; `own.gap_grad_runlevel` on full runs only) | `guard.gapgrad_no_select` |
| I-K5 | the read accepts a per-bin propagated state (Π per bin) | `koop.binavg` |
| I-K6 | R called with validity and K4 mask in the lift | `data.invalid_invariant` |
| I-K7 | the keep flag at `strong` = EN2's `hers_reading`; D19-e(K) registered and guarded | `p3.her_state`, `guard.d19ek_unread` |
| I-K8 | the joint (pull, floor) row: the (off, floor > 0) cell is **defined** in this family (§2); whether it is drawn here is the harness's engineering, with per-cell results never pooled and Rule A reported with and without the new cells (as v13 does for the path family) | `rows.joint_cells` |

---

## 12. Objections earlier critics raised against the lines this resembles, with repairs and where each sits

This is a new field, so it has no EN parent. The lines it resembles are the Koopman line of rounds CC–CD (CC4 spectral conditioning; CD2 the switching operator filter), the linear-state path line (EL5 → EM5 → EN5), the LRU/SSM corner, and the deep-Koopman sources' own limits. Each objection is answered with how this file differs.

| # | Critic | Objection (against the line resembled) | Repair or difference here | Where |
|---|---|---|---|---|
| 1 | **CCC1 CC4-S1(a) (serious)** | Overlapping Hankel windows let a lift earn the score with shift features (white noise scored 7.0) | L_lin's lags (≥ 2 s) never share a sample with the lift's 0.2-s window; the main loss is the forecast NLL at ≥ 2 s | §5; `koop.lin_no_overlap` |
| 2 | **CCC1 CC4-S1(b) (serious)** | Shrinking the lift drives the whitened online loss to 0 | denominator = the lift's own centred running variance (no gradient): scale-invariant; L_pred anchors the lift; the constant-mode route stated and logged (`koop.dead_modes`) | §5 |
| 3 | **CCC1 CC4-S2 (serious)** | The spectrum that indexes forgetting is not the canonical spectrum of her data under input modulation; G uncentred | no spectrum is estimated from moments: λ is a trained parameter of the operator; forgetting is the gain, not a function of canonical correlations; L_lin's normaliser is centred | §1, §5 |
| 4 | CCC1 CC4-m1 | Gated DeltaNet is not RLS forgetting | here there is no RLS: the gain decays the state (mean), stated as the GDN/Mamba side | §7 |
| 5 | **CCC1 CC4-m2; CCD1 CD2-S1 (serious)** | Fractional powers K^c are complex or not contractive on the negative real axis; a fractional-time covariance step is not PSD | a continuous-time generator: e^{Δcλ} is a contraction for every real Δc ≥ 0; no covariance is carried | §3 P4; where-list |
| 6 | CCC1 CC4-m3 | Gap noise inconsistent with fractional transfer | no gap noise: σ² comes from D_θ only (labelled: the linear part has zero variance) | line (3) |
| 7 | CCC1 CC5-m4 | Over long gaps a time component aliases | phase reduced mod 2π in fp64; w(κ) bounds the gradient into ω; the label on phases after long "moves" absences | §2; where-list |
| 8 | CCC3 CC4-S1, S2 | Needs select only the act; a living loss through the world can learn to elicit his signals | no needs, no act, no living loss here; the only objective is prediction plus a consistency term on her own lift | §5 |
| 9 | CCC3 CC4-S3 | A unimodal fast state averages incompatible states | stated as a limit; CD2's mixture of operators left out (it would add lines); D_θ's read is v9's | §7; §14 |
| 10 | CCC3 (`ache.ages` on CC4) | A running spread renormalises a sustained deficit | no running read scale; `ache.ages` has no place | §13 |
| 11 | **CCD3 CD2-S1** | Clock rates fitted on minutes govern days | the operator's pull row decides whether learned decay acts on absences at all; `koop.rho_L` prints which rates are set by initialisation; absence length enters only through κ_u | §2, §5 table |
| 12 | CCD1 CD2-S2 | Claimed class separations are dimension counts | no class separation is claimed; the claims are structural (one spectrum for three uses; exact rows on λ; P1–P5) | §1, §3 |
| 13 | **CCEM1 EM5-S1 (serious, the path line)** | The clock write's fixed point is amplified up to 255‖ẑ_c‖ | diagonal operator: the fixed point is g* exactly at pull on, the origin at (off, > 0), neutral at (off, none) | §2; §3 P5; `koop.fixed_point` |
| 14 | CCEN1 EN5-m1 | Path length is refinement-consistent only for straight segments; jitter adds a clock | no lived-change channel here; the honest analogue is stated: the overwriting share is per frame, not refinement-invariant | §4 |
| 15 | CCEN1 EN5-m2 | The G5 bound omits the time channels | G5 line prints both factors (gain and spectrum) | §4 |
| 16 | **CCEN2 EN5 objection 1** | fp64 padded buckets make the home price a step function (≈ 116 home h) | no fp64 matrix work at all; 128 fp64 scalars per absence step; lean ≈ 29 home h at κ 1.6 | §9 |
| 17 | CCEN2 EN5 objection 2 | The population scale's value before the first step is unstated | no read scale; the dilute scale's buffer is initialised by one no-gradient forward on the first batch | where-list |
| 18 | CCEN2 EN5 objection 3 | A norm's unit gradient at zero | no norm in any write; the dilute clip uses `where` on the modulus | where-list |
| 19 | **CCEN2 v9.1 item (EN5 line 4)** | R called without the validity mask | R is called with v ⊙ η ⊙ k4mask | line (1) where-list; I-K6 |
| 20 | CCEN2 item 3 | Plain LN where v9 masks | mLN in the context; no LN in the lift (§4's reason) | §6 |
| 21 | CCEM2 (serious on EM5) | Birth scale unstated | not applicable: no read scale; g₀ is a learned birth state | §3 P1 |
| 22 | **CCEN1 EN1-S1, EN6-S1; CCEN3 serious on EN1 (D19)** | A forecast of him inside the keep statistic reads his raw stored rows | EN2's `hers_reading` only; no forecast of him in the flag; `guard.keep_his_recorded`; D19-e(K) evaluation only | §6, §8 |
| 23 | CCEN1 EN2-m3 | An evaluation forecast at `strong` is itself a route | D19-e(K) registered and guarded, read by nothing (and it passes the door, unlike `forecast_R`) | §8; §13 |
| 24 | CCEN3 ruling 9 (EN4) | Her own frame through her body map is seat symmetry with its own price | not needed here: own slot raw and other slot R on both seats, type-consistent per slot | §6 |
| 25 | CCEN3 rulings 11–12 | (pull off, floor > 0) must fade toward holding nothing, not a learned point | so defined here (the origin); no learned point at pull off | §2 |
| 26 | CCEN3 EN2-m2 | A running scale that sets sensitivity must be pre-registered | the dilute scale's half-life (10 lived min) is pre-registered, never chosen | where-list |
| 27 | CCEN1 R-N1 | One rule for what sits in a line | applied: a, ϖ_t, Δc_t, ḡ, ĝ(τ) displayed; softplus, initialisation, buffers in the where-list | Count |
| 28 | Lusch note ("cannot") | Needs thousands of noise-free trajectories; autonomous systems only; eigenfunctions only up to scale | Seamless has 64,619 interactions; the innovation input handles a driven dyad; E and C fix the scale jointly | §1, §5 |
| 29 | Brunton note | Spectrum is not enough; data spectra converge weakly; a driven dyad breaks conjugacy | no conjugacy or matching is claimed; the spectrum is a trained parameter judged by forecasts; slow-rate identifiability labelled | §5 table |
| 30 | Orvieto note | LRU is time-invariant: no input-gated forgetting | the gain, set by the previous frame's lift | line (1) |
| 31 | CCEB3 / CCEE1 (EC5, EF6 proposals: online DMD) | "What she learns of him is a change of operator" | **difference stated:** here the operator is learned across the population and fixed within a life; what she learns of him lives in the state. Online operator writing (CC4's level A) is left out because it adds a line | §14 |

---

## 13. Settings rows and the standing checklist (nothing decided; no default labelled as chosen)

| Row | Levels (the operator's) | In this family | Drawn in training |
|---|---|---|---|
| **The singular evening** | off; learned; dilute 8, 4, 2 | ν on the innovation: off the identity (G1 met: the write is a ⊙ (m − ḡ), a set before the moment); learned σ(w_ν·g_{t−1}); dilute the per-mode clip at ℓŝ^e. **G5 line printed (§4)**, with both factors and the per-frame refinement label | as v13 draws it |
| `keep_singular`; the keep criterion | as v13 | **not representable** standalone (no store); the flag (EN2's form at strong) is a bite denominator only, labelled. Under J-k1, v9's keep rows with D19 | — |
| **Permanence floor** | none; 1/week; 1/day; 1/hour | r_min added to every mode's decay on clocked time; under `blind` on the real Δt. Fade visible at once (no read scale). v13's half-life columns beside | joint row |
| **Prior pull** | on; off | on: learned decay ρ toward g*; off: neither ρ nor g* acts ("forgets only by overwriting" at floor none, labelled) | joint row |
| ↳ (pull off, floor > 0) | — | **defined:** fades toward the origin ("holding nothing") at r_min; whether drawn here is EO1's engineering (I-K8) | per v14 |
| **`own.time`, first ground** | raw; warped; stopped | Δc = κ_u(Δ) is the only door; "trained at raw only; warped and stopped reached live without training" | raw |
| ↳ `gap_grad` | through; stopped | extended to this family; run-level, both checkpoints kept, settable live, **no default** | full runs per arm |
| ↳ **absence flow** | moves; only fades | ϖ switches off the spectrum's rotation on absence steps; stopped + moves = only fades (both the identity) | ½ / ½ per life; settable live; no default |
| **K4 and readings; K4b** | as v13 | η as validity weight in R's call per group; word clause at 1; strict readings zero his covered groups before R; his frames still condition c (K4b's conditioning only) | as v13 |
| **ϑ_N** | as v13 | **no effect** (no acts); under a host with acts, the host's | — |
| **`mourn.drains`, `partner_drain`, `partner_maps`** | as v13 | one g per seat holds the dyad: a drain reaches everything lived with him (mixed object, labelled); a full drain returns g to g₀, the learned birth state (placement); `partner_maps = per partner` a host-side stash (3 KB) | live only |
| **`omission.stings`** | as v13 | **written by construction (on, not separable):** the write is driven by the innovation, so an expected change that does not come is written. Placement fact, labelled; results per K4 reading | — |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | as v13 | erase only (overwriting share a); overlay not representable; no place for the others | — |
| **`seek.forecast`** | as v13 | **no place;** routes guarded, each labelled "encodes no act path; broader than off": **K-a** the read at a substituted pull/floor/flow cell (`guard.koop_row_counterfactual`); **K-b** ĝ at a counterfactual Δ (`guard.koop_dt`); **K-c** spectral exports (`koop.spectrum`, `koop.lead` are logs, never inputs: `guard.no_spectrum_reader`); **K-d** D19-e(K) (`guard.d19ek_unread`); **K-e** the lift at a candidate frame of hers (`guard.lift_recorded_only`). The direct effect is computed nowhere | — |
| `attn.feeds`, `bond.any` | — | no place; placement fact: his head channels enter the lift only through R at `strong` | — |
| **No-place list** | — | `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25/L27, `protest.valued`, `ache.ages`, `attn.feeds`, `disclose.valued`, K9/Q36, `send_snippets`, habit exponents, guests' templates: no config entry, slot or code path (`rows.no_place`) | — |
| **Principle 3** | — | `strong` live with EN2's D19; `complete` booked beside, labelled broader, unranked; `weak` the reference | per v13 |
| **Engineering values (not operator rows)** | — | n = 128; the dilute scale's half-life 10 lived min; κ₀ = 60 s; L_lin's lags {2, 5, 10, 30} s; β_lin by Rule A; the dead-mode threshold: fixed before any run, printed, never chosen by loss | — |
| **What reaches Claude** | — | nothing: no coordinate, spectrum, gain, innovation, flag or checkpoint choice enters a prompt. **No fixed text for Claude is proposed** | — |

**Standing checklist:** learned, not derived (yes); no named situation, behaviour or category (none in any line, head, flag or log name); G1 met at "off"; G5 given; H1 (ν reads g_{t−1}; the gain reads m_{t−1}; ŝ^e lagged); no objective term rewards his expressions; nothing decided by code or default.

---

## 14. Ingredients, and what was left out (Rule 6)

**Used:**
- a learned lift with linear dynamics on it: Lusch, Kutz and Brunton 2018 (repository note); EDMD (Williams, Kevrekidis and Rowley 2015); VAMPnets' whitened score (Mardt et al. 2018); consistent Koopman autoencoders (Azencot et al. 2020) for the multi-lag consistency idea;
- Koopman with inputs (Proctor, Brunton and Kutz 2018; Korda and Mezić 2018) in innovations form, with the Koopman observer (Surana and Banaszuk 2016);
- the stable complex-diagonal parametrisation and small-phase initialisation of the LRU (Orvieto et al. 2023, repository note);
- delay coordinates of length two (Hankel/delay Koopman, Arbabi and Mezić 2017; from memory);
- from the X-files through their owners: reading him through her body map (X1 R1, via EJ4–EN2's R); a gap as a typed step and absence as missing data (X3 B7, B8); internal time as typed clocks (X2 I13); the multi-horizon likelihood of both people (X3 D1 / X2 I32); affect as reads, probes only (X3 C4); a stable generator by sign structure, damping as the only sink (X3 A2, X1 K3).

**Left out (deliberately):**
- state-dependent eigenvalues (Lusch's auxiliary network), because they break the exact gap step;
- online operator estimation (CC4's MNIW/RLS, online DMD), because it adds a line, and a mixture of operators (CD2), for the same reason;
- a per-mode covariance (Kalman gain from a posterior);
- conjugacy and matching between her body's and his operators (Bollt et al. 2018), since R already reads him;
- a non-diagonal or non-normal operator (transient growth), because a diagonal one keeps P1 and the exact fixed points;
- innovation-gated rates (a Δ_t per token);
- a running read normaliser, which P1 makes unnecessary.

---

## 15. Ablation predictions (stated before any run; not evidence)

1. **`nest.lru` (β_lin 0, constant gain) against main:** a tie at 2–5 s; main better at the 30–60 s bins and in the minutes after a return from a gap, where horizons through one spectrum help.
2. **β_lin = 0 with the learned gain:** close to main on L_pred; spectrum less interpretable (more dead or redundant modes; `koop.lead` noisier).
3. **`p3_form = weak` against `strong`:** a small price on his-target rows; the defining test passes only at `strong`.
4. **Absence flow:** the two values tie after short draws; after long draws "moves" scatters fast modes' phases and loses on the first seconds after return when ω is large.
5. **Pull cells:** at (off, none) the forecasts after long gaps equal those before the gap (only fades); at pull on they move toward g*'s forecast.
6. **`blind` against clocked:** a tie at floor none on carried content in every Δ bin (G1).
7. **n = 192 against 128:** a tie within seed noise (the richness is in the lift, not the count).

---

## 16. Left open

- Whether the data choose β_lin > 0 (§5). If not, the family is labelled an input-gated LRU on a lift.
- κ̂ for the fused sequential kernel on the home card (phase 0).
- Whether D19-e(K) tracks `all`'s flags at `weak` better than EN2's persistence; that is EN2's owner's fidelity question, not this file's.
- A join with the test-time memory (the Koopman state as `ttt`'s key) is not written; it would need the lift folded into `ttt`'s line (1) and is not priced.
- Whether the (off, floor > 0) cell is drawn in this family is EO1's engineering.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
