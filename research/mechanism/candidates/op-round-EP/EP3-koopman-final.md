# EP3: the Koopman observer, final (her state as coordinates of a learned lift, on a scan every level keeps)

Designer EP3, round EP, 2026-12-22. Slot: row EP3 of op-round-EP/00-brief.md, deepening EO4 (op-round-EO/EO4-koopman-state.md). What this file delivers:
- a linearity term whose normaliser carries gradient;
- the centred bound in place of P1;
- a remedy for aliased phase gradients across long absences;
- singular-evening levels that keep the parallel scan when drawn per stream;
- a kernel that can be coded in plain PyTorch without a custom fused kernel, with the fallback priced;
- "moves" and `gap_grad` labelled;
- J-k1 priced against J-p1;
- the family hosted as a stand-alone `family = koop` in v10.1.

Every objection the three EO critics made against EO4 is answered with a repair, and the table in §14 says where each repair sits.

**Read for this file:**
- the EP brief (Rules for a design followed as written) and problem-core-operation.md (both decisions, the 2026-12-21 one in full);
- brief.md (Goal, Principles);
- report.md: the summary, the open list with the context notes of rounds EA–EO, and Report 140;
- CCEO1, CCEO2 and CCEO3 in full;
- EO4 in full; EO1 (code base v10 + harness v14: the counting rule, v10-1, v10-15, A.9's slot contract, B.1, B.10);
- EN5's J-p1 and its budget (§12.2, §13), for the comparison the slot asks for.

training/data/README.md and loader.py were not reopened: EO4 read them for shapes, and nothing here changes a shape that touches the data. **No data was opened.**

**Private files** (/tmp/claude-0/EP3/; none of this is evidence):
- len.py: CCEH1's token script, copied unchanged from EO4's folder;
- blocks_ep3.md and jk1_ep3.md: the display blocks; nu_disp.md: ν's three forms written out, for the count only;
- chk.py: algebra checks on random numbers:
  - the centred bound at every level and cell (worst ratio ≤ 1.000);
  - the doubling scan against the loop (relative error ≤ 5·10⁻¹⁶);
  - the dilute G5 bound (never exceeded);
  - the half-turn counterexample to EO4's P1 (|ḡ| = 2);
  - L_lin's scale gradient with and without a normaliser that carries gradient (0 against 0.3);
  - the bin average against quadrature near λ° = 0.

---

## Count and length, first

- **Count: three display lines**, (1) lift, (2) step, (3) read, each one assignment.
  - **Convention:** CCEB1's as kept through CCEN1, with **CCEN1's rule R-N1** as EO1 states it once for every file v10 hosts. Terms that change per frame (the gain a, the level factor ν, the absence-flow mask ϖ_t, the clock increment Δc_t, the propagated state ḡ, the per-bin propagator) are displayed in the line that uses it. Functions of parameters and operator rows only are in the where-list: softplus on ρ, ω's bounded parametrisation, the initialisation, the population buffers, the safe bin-average denominator. So are gradient-only rules that leave the forward pass identical (w(κ) and the phase-gradient stop).
  - As in EO4, ν^r_t is written as one symbol, with its three forms (one per singular-evening level, an operator row) in the where-list. CCEO1 accepted this footing for EO4's 283. Written out, ν's three forms would add about 60 tokens (≈ 345).
  - R is counted once, inside line (1) under `strong`, as φ (CCEO1's R-O2, symbolic footing).
  - The objective, including the linearity term and its normaliser, is stated with the training section and is not a line, as for every entrant.
- **Tokens (CCEH1's script, unchanged):** (1) 100 + (2) 76 + (3) 109 = **285 with R symbolic; 364 with R written** (+79, CCEO1's figure for R written out).
- **Longer or shorter than the EO parent: longer by 2 tokens (+0.7 %) on both footings** (EO4: 283 / 362). The two tokens are in line (2): ν_t(·) becomes ν^r_t ⊙ (·), because the level factor is now a per-seat, per-mode gain factor (§5). This change is what lets the scan hold at every level. No other display changed.
  - Every other repair is a where-list item, an objective term's normaliser, a gradient rule, a label, a test or harness code.
- **Against the shortest earlier operation of comparable scope** (unchanged in kind):
  - v9's chain primary 248: +37 (+14.9 %);
  - EN5's path 303 (382 with R written): **−18 (−5.9 %); −18 (−4.7 %) with R written**.
- **Hosted inside v10 as `second = koop` (J-k1, §13):** (1·k) 93 + (2·k) 126 + v10's (3) 156 = **375; 454 with R written** (EO4: 373 / 452, +2 for the same reason). Against J-p1 (456; ≈ 535 with R written if J-p1 writes R as a symbol, as EN5's lines do, for CCEP1 to confirm): **−81 (−17.8 %)**.

---

## The three equations

$$
\textbf{(1) lift}\qquad m^r_t=E\big(W_s x^r_t+\mathrm{MLP}_\psi(x^r_t)\big),\quad x^r_t=\big[\,y^{r}_t;\ \Delta y^{r}_t;\ \phi(y^{\bar r}_t);\ \Delta\phi(y^{\bar r}_t);\ v^{r}_t;\ v^{\bar r}_t\,\big],\quad a^r_t=\bar v^r_t\,\sigma\big(W_a[\Re m^r_{t-1};\Im m^r_{t-1}]+w_b b_t\big)
$$

$$
\textbf{(2) step}\qquad g^r_t=\bar g^r_t+a^r_t\odot\nu^r_t\odot\big(m^r_t-\bar g^r_t\big),\qquad \bar g^r_t=\pi g^{*}+e^{\Delta c_t\lambda_t}\odot\big(g^r_{t-1}-\pi g^{*}\big),\quad \lambda_t=-(r_{\min}+\pi\rho)+i\,\varpi_t\,\omega
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\big(\Re[C\,\hat g^r_t(\tau)],\,0\big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,\Re\hat g^r_t(\tau);\ \Im\hat g^r_t(\tau);\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \hat g^r_t(\tau)=\pi g^{*}+\big\langle e^{s\lambda^{\circ}}\big\rangle_{s\in\tau}\odot\big(g^r_t-\pi g^{*}\big)
$$

**Order at each step:** (1), then (2), then (3). A frame is one step with Δc_t = δ = 0.1 s.

**A gap is one absence step of the same line (2):**
- Δc_t = κ_u(Δ) (`own.time`'s `absence_clock` row);
- no frame is valid, so v̄ = 0 and a = 0;
- ϖ_t = 0 under "only fades".

The first frame after a gap carries b_t = 1.

**In training, line (2) runs as one parallel scan over the chunk at every singular-evening level and every operator cell** (§5, §6). With h = g − πg* it is h_t = (1 − a_t ⊙ ν_t) ⊙ e^{Δc_tλ_t} ⊙ h_{t−1} + a_t ⊙ ν_t ⊙ (m_t − πg*), whose coefficients depend on inputs, parameters and operator rows only, never on h.

### Where-list

**Seats and inputs, line (1)** (as EO4):
- r ∈ {0, 1} is the seat: r = 0 is her, r̄ the other person. Each recorded person sits once in her seat, with one shared set of parameters. Live, only seat 0 runs.
- y^r_t: the seat's own 65 live channels after `inputs.clean` (face_bs 52, head_deg 3, voice 9 in VOICE_COLS order, log(1 + stt_word_emits)), z-scored by fixed population constants, `where` before any cast. Δy is the one-frame difference, 0 when either frame is invalid. **No LayerNorm on the lift's input.**
- **φ, the other person's slot, set by `p3_form`:**
  - `weak`: the identity on his 65 cleaned channels;
  - `strong` and `complete`: **R(y^{r̄}, v^{r̄} ⊙ η_t ⊙ k4mask(u))**, v10's frozen body-map reading (48 wide), hash-checked, detached, called with the validity and K4 mask. It is zero-padded to 65 so shapes match across `p3_form`.
- η_t: K4's `k4_write` factor per group of the other person's channels (shares 0.4, 0.2, 0.4; the word clause at factor 1); 1 on one's own.
- v^r, v^{r̄} ∈ {0, 1}^{10}: per-group validity bits. v̄^r_t ∈ [0, 1] is the valid share over both slots; 0 on absence steps.
- **The lift:**
  - MLP_ψ: 266 → 256 → 256 (GELU);
  - W_s ∈ ℝ^{256×266}, a linear skip;
  - E ∈ ℂ^{128×256};
  - m^r_t ∈ ℂ^{128}: the measured eigen-coordinates of the dyad's frame as this seat reads it.
- **The gain a^r_t ∈ (0, 1)^{128}:** read from the previous frame's lift m^r_{t−1} (a one-frame buffer, held across absence steps) and the return bit b_t, scaled by validity. It never reads the present frame or any operator row (G1).

**The operator, line (2):**
- g^r_t ∈ ℂ^{128}: her state.
- **Spectrum** (parametrisations, R-N1 item 2):
  - ρ = softplus(s_ρ) > 0, decay per second;
  - **ω = (π/δ)·tanh(s_ω)** (new; CCEO2 Obj. 2): every rhythm lies strictly below the frame rate's Nyquist limit, so ω and ω + 2π/δ can no longer be confused, and a lived frame never turns a mode by more than π.
- **Operator rows** (the operator's, never set here):
  - r_min, the **permanence floor** (none; 1 per week; 1 per day; 1 per hour), added to every mode's decay;
  - π ∈ {0, 1}, the **prior pull**: at π = 1 the learned decay ρ acts and the state relaxes toward the learned rest point g*; at π = 0 neither acts;
  - ϖ_t, from the **absence flow**: 1 except on an absence step under "only fades", where it is 0.
- **ν^r_t ∈ [0, 1]^{128}, the singular-evening level, a factor on the gain** (new form; §5):
  - `off`: ν = 1;
  - `learned`: ν = σ(w_ν·[ℜm^r_{t−1}; ℑm^r_{t−1}]), a scalar per seat and frame, set before the moment from what the gain reads;
  - `dilute` at ℓ ∈ {8, 4, 2}: ν_j = min(1, ℓŝ^r_{t−1,j} / |ε^r_{t,j}|) per mode, with a `where` guard at ε = 0, where:
    - ε^r_t = m^r_t − πg* − e^{δλ°} ⊙ (m^r_{t−1} − πg*) is **the lift's innovation against its own previous frame stepped one frame by the operator**;
    - ŝ^r is a running RMS of |ε| per mode: no gradient, lagged, frozen on absence and invalid steps, half-life 10 lived minutes, pre-registered and never chosen by loss or Rule A, born at a population buffer set by one no-gradient forward on the first batch.
  - ε and ŝ read only inputs, parameters and rows. **No level reads the carried state, so line (2) stays a linear recurrence with input-determined coefficients at every level.**
- **Initialisation** (labelled; not a learned span): ρ log-spaced over 1 s to 3 days; s_ω set so that ω is uniform on [0, π/(10δ)] (LRU's small-phase ring); g* and g₀ at 0; a's bias at σ⁻¹(0.1).
- **Gradient across absences** (`gap_grad`, the run-level sub-row of `own.time`'s first ground, extended to this family):
  - `through`: the absence step's ρ and ω enter as w(κ)(θ − sg θ) + sg θ, with w = min(1, κ₀/κ) and κ₀ = 60 s;
  - `stopped`: as sg θ.

  Both checkpoints are kept, settable live by checkpoint, **no default**.
- **Phase-gradient stop** (new; engineering, both arms; CCEO2 Obj. 2). On an absence step, mode j's rhythm receives no gradient where |ω_j|Δc_t > π: there ω_j enters as sg ω_j. Its decay ρ_j keeps the gradient the arm gives it. The rule is forward-identical, so it decides neither `gap_grad` arm (§4).
- **Numerics:**
  - e^{Δcλ} is elementwise: e^{Re(λ)Δc}·(cos, sin)(Im(λ)Δc) in fp32;
  - the phase Im(λ)Δc is reduced mod 2π in fp64 **on every step, selected by no data branch** (128 scalars per seat and step);
  - no matrix exponential, no fp64 matrix work, no routing.

**The read, line (3)** (as EO4):
- λ° is λ on lived time (ϖ = 1). ⟨e^{sλ°}⟩_{s∈τ} is the average over horizon bin τ (v10's seven bins, 2 s to 60 s), in closed form (e^{bλ°} − e^{aλ°})/((b − a)λ°). **Safe form** (CCEO2 Obj. 4): a degree-3 series where |λ°|(b − a) < 10⁻³, and the closed form's denominator replaced by 1 in the branch `where` does not take, so no NaN reaches the gradient in any cell.
- C ∈ ℂ^{T×128} are the Koopman modes: T = 65 + 65 under weak and strong; 65 + 48 under `complete`.
- ⊕, κ_t (v10's level vector), VIB, D_θ, φ(τ) and the per-target decoder code are v10's line-(3) machinery. **Under `strong`, c^r_t is v10's W3′ context and D_θ runs per target** (code° for her targets and every exported reader, code• for his targets only). Π is a linear map of [ℜĝ; ℑĝ; c], once per bin.
- No running read scale is needed (P1′, §3).

**Primitives used by name:** stated MLP, linear maps, sigmoid, softplus, tanh, exp/cos/sin elementwise, min, the running RMS, a one-frame buffer, **a linear recurrence (run as a parallel scan)**, VIB, D_θ, `inputs.clean`, R (frozen; counted in (1)).

---

## In words

- **Her state is where the two of them are, in coordinates she learned to measure them in.** Every 100 ms her lift reads her own frame and his frame through her body map, and turns them into 128 complex coordinates. The coordinates are learned so that, between readings, they move by one fixed linear law: each one fades at its own rate and turns at its own rhythm.
- **Each moment she blends what the law said she would see with what she saw.** How far she trusts the new reading was set by the previous moment. Under the operator's singular-evening level, a moment that departs sharply from how her readings were going can be given less weight.
- **Over an absence she runs the same law for as long as the absence lasts,** with no reading. The operator's settings say whether the coordinates keep turning or only fade, whether the learned fading and its resting point act, and whether a floor makes every coordinate fade.
- **What she expects over the next two seconds or the next minute is the same law applied for that long.**
- Nothing names a situation, a behaviour or a feeling.

---

## 1. What changed from EO4, row by row of the brief

| Brief item | EO4 | EP3 | Where |
|---|---|---|---|
| Linearity normaliser | no-gradient running variance: the lift's scale is pushed down every step | **within-stream centred variance of the chunk, with gradient**: exactly scale-free per mode; near-dead modes masked and counted | §2; objective |
| Bound | P1, false with the pull on and a rotating mode | **P1′, the centred bound**, at every level and cell | §3 |
| Phase across long absences | gradient into ω aliased (period 2π/Δ) | **ω below Nyquist; no ω gradient from an absence longer than half the mode's period**; ρ's gradient kept | §4 |
| Singular-evening level and the scan | `learned` read g_{t−1}, `dilute` clipped m − ḡ: sequential; mixed per-stream draws lost the scan | **every level a gain factor read from inputs only**: the scan holds at every level, so the per-stream draw stays as v14 draws it | §5 |
| Kernel | a custom fused Triton kernel | **a doubling scan in plain PyTorch** (elementwise complex products, ten levels for 600 frames); the CUDA-graph sequential loop as the priced fallback | §6; §10 |
| Labels | "moves", `gap_grad` | the sharper "moves" label (CCEO3); `gap_grad`'s lived-dynamics label with each checkpoint's lived L_pred per bin | §4; §15 |
| J-k1 | 373, +13.5 | 375 against J-p1's 456; +14.5 against +18.3; memory row named | §13 |
| Hosting | `family = koop` without a slot kind | **`family = koop` under v10.1's Family protocol**, `score` hook, keep lag declared, κ type, O4- routes | §12 |

---

## 2. The linearity term, with a normaliser that carries gradient

**The term (objective; not a line):**

L_lin = Σ_{k ∈ {2, 5, 10, 30} s} Σ_{j ∈ 𝒜} D_{k,j} / V_j,
- D_{k,j} = mean over valid pairs of |m^r_{t+k,j} − ĝ^r_{t,j}(k)|²;
- V_j = mean over streams of the **within-stream centred variance** of m^r_{t,j} over the chunk's valid frames, **with gradient**;
- 𝒜 = {j : V_j ≥ 10⁻³ V̄}, with V̄ the mean of V over modes.

The pairs (t, t + k) lie inside one interaction, with both frames valid and no absence step between them. ĝ(k) = πg* + e^{kλ°} ⊙ (g_t − πg*) is line (3)'s propagator at the point lag k.

**Why this repairs EO4-S1 (CCEO1) and Objection 1 (CCEO2):**
- **Global scale.** Under the gauge (E, W_s, g*, g₀) → c·(E, W_s, g*, g₀), with C and Π's ĝ-columns → 1/c, every forecast is unchanged, and m, g and ĝ scale by c. So D_{k,j} and V_j both scale by c² and L_lin is homogeneous of degree 0: **its gradient along the scale direction is exactly zero**, not only at equilibrium. chk.py: dL/dc = 0 at c ∈ {0.1, 1, 10}, against 0.3 for EO4's no-gradient form.
- **Per-mode scale.** The same holds mode by mode (row j of E, g*_j, g₀_j against column j of C), because each ratio D_{k,j}/V_j is scale-free on its own. So no mode is pushed toward small magnitudes by this term.
- **Why within-stream centring.** A variance pooled over the batch would credit a mode that is constant within each stream but differs between streams: large V, near-zero D, so L_lin → 0 while carrying only a per-life constant. Within-stream centring gives that mode V ≈ 0, so it is masked out of 𝒜, not rewarded.
- **The mask.** A mode below 10⁻³ V̄ gets no L_lin gradient, so L_pred alone decides it. Nothing in L_lin pushes a mode toward the threshold, because each ratio is invariant to that mode's scale. The share of masked modes is logged as `koop.dead_modes`, with EO4's label "spectrum partly unused" printed if it exceeds 25 %; nothing is re-drawn.
- **Equivalence.** Σ_j D_{k,j}/V_j is a sum of per-mode normalised MSEs (1 − R²-type at lag k). A VAMP-2-type score (Mardt et al. 2018), with its whitening differentiated, is the other scale-free choice CCEO1 named. It is left out because its whitening is a 128 × 128 matrix inverse per chunk, which brings back the small-solve block type and a conditioning risk the elementwise term does not have.
- **The two routes CCC1 found against CC4 stay closed:**
  - no window overlap: the lift sees 0.2 s, the lags are ≥ 2 s;
  - scale: as above, now exactly.
- **Test** `koop.lin_scale_invariant`: scaling E by 10 (jointly with W_s, g*, g₀) changes L_lin by less than 10⁻⁶ relative, and its finite-difference gradient along both the global and the per-mode scale directions is zero.

**Chunk-level hook.** L_lin needs the lift k frames later, so it is computed in the family's `score(aux_seq, chunk)` (v10.1's C-2). Pairs that cross a chunk end are dropped. **Label:** "the 30-s term sees the first half of each 600-frame chunk only" (CCEO2).

**β_lin ∈ {0, 0.1, 1}** is an engineering arm decided at gate scale by Rule A on held-out L_pred (a tie keeps 0.1). **If Rule A picks 0, the family is HGRN's gated complex recurrence on clocked time on a learned lift (CCEO1), and its spectrum loses its observable meaning.** This is printed, not hidden.

---

## 3. The centred bound (P1′) and the other properties (algebra; chk.py; not evidence)

- **P1′ (centred bound; replaces P1).** At every singular-evening level, every (pull, floor) cell, both absence flows and every Δc ≥ 0, per mode j:

  |g_{t,j} − πg*_j| ≤ max(|g_{0,j} − πg*_j|, max_{s ≤ t, valid} |m_{s,j} − πg*_j|).

  - **Proof.** With h = g − πg*, line (2) is h_t = (1 − α_t)P_t h_{t−1} + α_t(m_t − πg*), with α = aν ∈ [0, 1) and |P_t| = e^{−(r_min+πρ)Δc} ≤ 1. So |h_t| ≤ (1 − α_t)|h_{t−1}| + α_t|m_t − πg*|, a convex combination. On absence steps α = 0 and |h| does not grow.
  - **Hence** |g| ≤ π|g*| + max(|g₀ − πg*|, max|m − πg*|) ≤ 2π|g*| + max(|g₀|, max|m|).
  - At π = 0 it is EO4's P1, which was true there. EO4's P1 failed at π = 1: from g = 0 with g* = 1, a half-turn gives |ḡ| = 2 (chk.py; CCEO1's p1.py found up to 2.56×). The conclusion stands: **no read normaliser, no read-scale birth value, no contraction guard.**
  - chk.py: worst ratio to the bound 0.93–1.000 over 24 (level × pull × floor × flow) cells with heavy-tailed inputs and day-long absences.
  - **If the operator changes π live within a life,** the bound restarts at the change with the state then as g₀ (labelled).
- **P2 (semigroup).** Without measurements, one step of Δ₁ + Δ₂ equals two steps. A gap is one step whatever its length.
- **P3 (scan; changed).** At every level and cell, line (2) is affine in h with coefficients (A_t, b_t) = ((1 − α_t)P_t, α_t(m_t − πg*)) that read only inputs, parameters and rows. Pairs compose associatively, (A₂, b₂)∘(A₁, b₁) = (A₂A₁, A₂b₁ + b₂), so a chunk is one parallel scan (chk.py: 5·10⁻¹⁶ against the loop, absence steps included).
- **P4 (no fractional-power defect).** e^{Δcλ} is a contraction for every real Δc ≥ 0.
- **P5 (exact fixed points)**, per cell:

| Cell | Fixed point |
|---|---|
| pull on | g* exactly, both flows |
| pull off, floor none | neutral |
| pull off, floor > 0 | the origin ("toward holding nothing") |

---

## 4. Phase across long absences; what "moves" and `gap_grad` mean here

**The defect (CCEO2 Obj. 2).**
- On an absence step, ∂(ω_jΔc)/∂ω_j = Δc. `through` bounds its size by w(κ) but not its direction.
- After a day, the loss as a function of ω_j has period 2π/Δc ≈ 7·10⁻⁵ rad/s.
- Under the synthetic gap law the post-gap target does not depend on Δ, so this gradient is aliased noise of up to 600 lived frames' weight per absence.

**The remedy (two where-list items; no line, no row):**
1. **ω below Nyquist,** ω = (π/δ)·tanh(s_ω). On lived frames ωδ < π, so the frame-step phase is never aliased, and the bin averages and absence steps see the same ω the frames trained.
2. **The phase-gradient stop.** On an absence step, mode j's rhythm gets no gradient where |ω_j|Δc > π (the absence is longer than half the mode's period); ρ_j's gradient passes as the `gap_grad` arm says. Below that threshold the phase is unambiguous and its gradient is kept, weighted by w(κ) under `through`.
   - It is forward-identical, applied the same way under both arms, and under `stopped` it changes nothing.
   - **What it does to `through`:** absences teach decays, and teach rhythms only of modes slower than twice the absence. Under the synthetic law (gaps ≥ 10 s) that is modes with periods above about 20 s.
   - Test `koop.phase_grad_wrap`: the ω-gradient from an absence step is zero where |ω|Δc > π and equals the unstopped one elsewhere; ρ's is unchanged.

**"Moves", labelled (CCEO3 minor 1; printed beside the absence flow):**
- "Under 'moves', her coordinates go on turning at the rhythms learned within sessions. After a long absence, the phase a fast mode returns with depends on the absence's exact length at sub-second scale. It is a continuation of in-session rhythms, not something learned from absences: no absence longer than half a mode's period teaches that mode's rhythm (phase-gradient stop).
- Under 'only fades', the rotation is off on absence steps and every mode returns at the phase it left with.
- Stopped clock with 'moves' equals 'only fades' (both the identity)."

Neither value is preferred; both stay settable live with no default.

**`gap_grad`, labelled (CCEO3 minor 2; printed beside the row):**
- "In the Koopman family the absence step's gradient reaches the same ρ and ω that step lived frames and read every horizon. So the two `gap_grad` checkpoints differ in her lived dynamics too, and choosing a checkpoint is not about absences alone.
- Under `through`, absences pass gradient to every decay and to the rhythms of modes slower than twice the absence."
- **Report beside the row:** each checkpoint's lived L_pred per horizon bin (the seven bins, validation, both `p3_form` values used), and `koop.spectrum` per checkpoint. This is an evaluation; nothing is chosen by it.

---

## 5. The singular evening: levels that keep the scan; G1 and G5

**The defect (CCEO2 Obj. 3).** EO4's `learned` read g_{t−1}, and its `dilute` clipped the innovation m − ḡ, which contains the state. Both made line (2) nonlinear in g, so only `off` was a scan. Because the harness draws the level per stream (0.2 each), nearly every batch mixed levels and had to run sequentially.

**The repair: every level is a factor on the gain, read only from inputs.** The level is still drawn per stream exactly as v14 draws it; no stratification is needed.

| Level | ν^r_t | What it reads | Scan |
|---|---|---|---|
| `off` | 1 | nothing | ✓ |
| `learned` | σ(w_ν·[ℜm_{t−1}; ℑm_{t−1}]), scalar per seat | the previous frame's lift (what the gain reads), set before the moment | ✓ |
| `dilute` ℓ | min(1, ℓŝ_{t−1,j}/\|ε_{t,j}\|) per mode | the lift's innovation against its previous frame stepped one frame, in units of its own lagged running RMS | ✓ |

**G1 at "off"** (unchanged): the write is a ⊙ (m − ḡ), linear in the moment's lift, with a set by the previous frame and the return bit. `koop.off_linear` checks ∂a_t/∂y_t = 0 and ∂g_t/∂m_t = diag(a_t). The lift has no LN and a linear skip, so a k-times larger frame gives, for large k, a k-times larger m.

**What each level means here (labelled; the level's meaning is the operator's, its placement is this file's):**
- **`learned`:** a learned shared factor on how much each moment writes, set before the moment. In other families it reads the carried state; **here it reads her last measurement**, which is what keeps the scan. Label: "in the Koopman family `learned` reads the previous frame's lift, the gain's own input; the gain can absorb it, so a tie with `off` is expected and is not a defect". A state-reading `learned` is admissible only on the sequential fallback (§6). It is not drawn, and not offered as a level.
- **`dilute` ℓ:** a moment's write is shrunk, mode by mode, when the lift jumps away from where its previous frame, stepped by her own operator, would have put it. The jump is measured in units of how large such jumps have lately been.
  - **Difference from EO4's dilute, labelled:** EO4 measured the moment against her carried forecast ḡ; here it is measured against the operator's one-frame step of the previous measurement. A large moment that her state already expected (because she had been tracking a drift) can still be clipped if it is a sudden jump between frames.
  - **After a gap,** the reference is the last frame before the gap, stepped one frame (labelled: "on return, a moment is measured against how she last saw them").

**G5 line (printed beside the row; CCEN1's EN5-m2 form, both factors):**
- "At off and learned, one moment's write is unbounded in its measured lift. It displaces of each coordinate's older content exactly the share a_{t,j}ν_{t,j}, set before the moment at off and learned. Per lived frame, older content keeps (1 − a_{t,j}ν_{t,j})·e^{−(r_min+πρ_j)δ}; both factors are printed.
- At dilute ℓ, a moment's write satisfies |g_t − ḡ_t| ≤ a_t ℓŝ_{t−1} + a_t|m_{t−1} − g_{t−1}| per mode on a lived frame that follows a lived frame. That is, beyond carrying forward the last frame's unabsorbed residual, one moment moves her state by at most aℓŝ. After a gap the second term is bounded by 2a times the centred bound."
- chk.py: never exceeded on random heavy-tailed runs.
- **The tie between size and persistence at dilute:** because the gain and the forget share one factor (1 − aν), a large moment that is clipped also overwrites less of what she held. The clip protects older content and does not only shrink the new.

**Bites:**
- At "off" no bound acts on a moment in this family.
- The dilute clip's bite (ν < 1) is measured on flagged moments under the Wilson rule (≥ 5,000 per person), with the share of all frames beside it.
- The flag is v10's ring at lag one (§12); the bite of moment t − 0.1 is logged at step t.

**H1:** the gain reads m_{t−1}; ν at `learned` reads m_{t−1}; ŝ is lagged. Only `dilute`'s clip reads the present moment, which is what a clip is.

**`keep_singular`** is not representable in this stand-alone family (no store), as in EO4. Under J-k1, v10's keep rows apply.

---

## 6. The kernel: a parallel scan in plain PyTorch, and the priced fallback

**Primary: a doubling (Hillis–Steele) scan over (A_t, b_t)**, written with ordinary tensor operations and autograd. There is no custom kernel and no custom backward.

```python
def cscan(A, b, h0):                       # A, b: complex64 [B, L, 2, n]; h0: [B, 2, n]; returns h: [B, L, 2, n]
    b = b.clone(); b[:, 0] = b[:, 0] + A[:, 0] * h0     # fold the carried state into the first element
    d = 1
    while d < A.shape[1]:                  # ceil(log2 L) levels: 10 for L = 600
        A_prev = F.pad(A[:, :-d], (0,0,0,0,0,0,d,0), value=1)   # A_{t-d}, identity before the start
        b_prev = F.pad(b[:, :-d], (0,0,0,0,0,0,d,0), value=0)   # b_{t-d}, zero before the start
        b = A * b_prev + b                 # (A2,b2) o (A1,b1) = (A2 A1, A2 b1 + b2)
        A = A * A_prev
        d *= 2
    return b
```

- **Numerics:**
  - only complex products of numbers of modulus ≤ 1, so no overflow, no division and no logarithm; underflow goes to 0, which is exact in the limit;
  - each step's phasor is formed from an fp64-reduced angle, so no phase is accumulated as an angle;
  - in fp32, TF32 off.
  - chk.py: 5·10⁻¹⁶ against the loop in fp64. `koop.scan_equals_loop` asserts 10⁻⁵ relative in fp32 on synthetic tensors with absence steps at 1 day, all levels, all cells.
- **Work and memory (arithmetic from shapes, not measured).** B = 64, L = 600, two seats, n = 128 is 9.8 M complex elements per tensor (78.6 MB).
  - Ten levels of two complex products each: about 0.8 G real multiply-adds forward. That is negligible beside the read, which is about 0.3 T multiply-adds per chunk forward.
  - **The scan is memory-bound:** about 4 GB of traffic forward and 12 GB with backward. That is ≈ 8 ms per chunk on an A100-class card and ≈ 12 ms on a home card, against roughly 40 ms for the rest of the step on data-centre hardware.
  - **Saved for backward: ≈ 2.4 GB without recompute; ≈ 0.2 GB with the scan under activation checkpointing** (inputs only, recomputed in backward).
  - The stand-alone family runs without recompute (headroom allows it, §10). J-k1 runs with recompute (§13).
  - `torch.compile` may fuse the levels; nothing depends on it.
- **Two-level variant (engineering, if phase 0 finds the traffic dominant):** doubling within blocks of 32 (five levels), then a sequential carry over the 19 block ends, then one elementwise fix-up. This roughly halves the traffic and is the same arithmetic. `koop.scan_two_level_equals` pins it.
- **Live:** B = 1, L = 1. The scan is one elementwise step: 128 complex multiply-adds per seat.

**Fallback F1 (priced): the sequential loop captured in a CUDA graph.**
- 600 steps of about 8 elementwise kernels forward and about 16 backward. Under a graph that is ≈ 2–3 μs each, ≈ 30–45 ms per chunk.
- **Factor on the family's blocks f ≈ 1.5–2.2** (private arithmetic). It is needed only if the doubling scan fails its equality test or its memory row on some card.
- F2, the same loop without a graph (≈ 10–15 μs per launch, 0.15–0.22 s per chunk, f ≈ 3–5), is printed for scale and not booked.

**Block type for v10.1's per-block κ̂** (C-5): "elementwise complex scan (doubling, plain PyTorch)", timed in phase 0a by `perf.card_timing` together with F1, so the fallback's real factor replaces f.

---

## 7. Training data and objective

- **Data:** the Seamless Interaction **train** split, through the harness loader:
  - both people's 100-ms frames, 65 live channels each;
  - `face_present`, validity, Δt and gap flags, a life's reset;
  - lives of 4–40 chained interactions with the harness's **synthetic gap law (labelled):** 0 with p = 0.1, else log-uniform on [10 s, 1 day], "shape in Δt set by construction; only the carry is scored";
  - chunks of L = 600 frames at B = 64, state carried and detached between chunks, reset to g₀ at a life's birth;
  - validation and test on the harness split, `eval_disjoint` for the final evaluation.

  Similar real dyadic data enters only through the same feature pipeline; none is booked.
- **Objective:** L_total = **L_pred** + β_VIB·KL + the K4 terms + **β_lin·L_lin**, where:
  - **L_pred** is the harness's masked Gaussian NLL of both people's future features over the seven bins to 60 s, with (μ, σ²) from line (3). Under strong her targets come from code° and his from code•; under `complete` his targets are readings.
  - **The K4 terms:** shares 0.4, 0.2, 0.4; the word clause at factor 1; (iii)'s two labelled forms.
  - **L_lin** is §2's term, with a normaliser that carries gradient.
- **No term rewards, scores or selects his expressions.** His features appear only as forecast targets and, at her seat, as R's readings in the lift. L_lin is a consistency term on her own lift. Nothing is maximised.
- **Learned, not derived.** The lift, the gain, the level factor at `learned`, the spectrum, the rest point, the modes and the decoder are all fitted to this one objective. The structure is what kind of operation this is, as softmax is attention's: a diagonal operator on clocked time, the innovation form, the gain read from the previous frame, the rows acting on λ. None states a behaviour.
- **Why this objective gives her state what the Principles ask:**
  - Beyond the context window, the only route from earlier in a life to a forecast now is g. A coordinate is paid for only if what it carries predicts both people later, at the horizon its own spectrum says. Slow modes with small gain become what persists across turns and days (the Goal).
  - The other person is read only through her body map at `strong` (Principle 3).
  - Nothing is named (Principle 2): valence or arousal, if read, are probes on g.
  - No label enters (Principle 1).
  - One objective, one operation (Principle 10).

**What can and cannot be learned (Seamless, synthetic gaps; EO4's table with the phase rows changed):**

| Quantity | Trained by | Limit (labelled) |
|---|---|---|
| fast modes (ρ, ω at seconds) | L_pred at 2–30 s, L_lin | well posed; ω below Nyquist |
| slow modes (ρ at hours to days) | the carry across synthetic gaps | the post-gap forecast does not depend on Δ under the synthetic law, so slow rates are set mainly by initialisation and by "carry helps". `koop.rho_L` prints ρ̂·L per mode, with "slower than the training horizon: rate set by initialisation" below 0.05 |
| rhythms of slow modes across absences | decays always; rhythms only where \|ω\|Δc ≤ π | phase-gradient stop |
| phases of fast modes after long "moves" absences | nothing (stopped) | a continuation of in-session rhythms (label, §4) |
| the rest point g* (pull on) | the flat optimum after gaps | placement printed per cell |
| real absences, months of living | — | not in Seamless; not trainable here |

---

## 8. Principle 3 and D19 (EO4 §6, with CCEO3's two wording repairs)

- **The strong form, per slot:** her own slot is her own cleaned frame; the other slot is R of the other's frame, with validity and K4 masks, on both seats. The types are the same per slot on both seats, so EN4's own-seat price does not arise.
- **What reaches her state:** g⁰, m⁰, a⁰, ν⁰, ŝ⁰ and every exported reader of r. These are functions of her rows, of R's outputs at his **recorded** frames, of his validity bits and of his words as v10 routes them, and of nothing else of his. `p3.her_state` (EN2's pinned door) runs on this family at every level × floor × pull × absence flow × K4 phase, batched as u-streams.
- **The keep statistic (D19), EN2's form, and only it, in v10's timing:**
  - `keep_stat = hers_reading`: her surprise against her 0.1-s forecast, plus **his 0.1-s step through her body map, against persistence**;
  - standardised by v10's pre-registered ŝ^{his};
  - the flag of moment t − 0.1 is computed at step t into the one-step ring.

  In this family the flag is read only as the dilute bite's denominator, so the lag changes nothing in the state. **Wording follows v10-1(e)** (CCEO3 minor 3): the live reference is `persist`; `ar1` and `cv` exist only in D19-e, read by nothing; any change only by the fidelity rule, filed by the Principle-3 owner. No forecast of him enters the flag (`guard.keep_his_recorded`). Label: "his part counts movement as her body reads it, not departure from expectation".
- **D19-e(K)**, labelled "of the dyad" (CCEO3 minor 4):
  - e⁰_t = m⁰_t − ḡ⁰_t is a surprise of the dyad as her lift reads it, not of him alone;
  - it passes the pinned door;
  - it is computed under `no_grad` on validation and **read by nothing** (`guard.d19ek_unread`).

  Beside the D19-e row (CCEO3 ruling 3): "it would count an expected change of the dyad that does not come; its flag agreement is never read as a reference for his part". Not proposed as the live reference.
- **`complete`** is booked beside `strong`, labelled broader, unranked. In this family it differs only in his targets and C's his-rows (48 wide); for the state, `strong` and `complete` coincide, and `complete` still changes his target space.

---

## 9. Comparison with existing operations (Rule 5)

| Operation | What it holds that this does not | What this holds that it does not |
|---|---|---|
| **Attention (KV cache)** | every past moment, retrievable by content; grows with the record | a fixed-size state carried exactly across any gap; every horizon read from one spectrum; no positional encoding for time |
| **S4/S4D, LRU, S5** | — (the LRU on the lift is the exact corner `nest.lru`) | an input-gated gain set by the previous frame; a consistency objective that makes the coordinates observables of the dyad; operator rows as operations on λ; horizons through the same spectrum. The parallel scan is shared with S5 (Smith, Warrington and Linderman 2023) and Martin and Cundy (2018) |
| **Mamba (S6), GLA** | an input-dependent step Δ_t that changes the rate per token | a gain that changes how much is overwritten, never the clock; time enters only through Δc, so the absence door is one row; complex rotation |
| **HGRN, Griffin's RG-LRU** | — (**at β_lin = 0, HGRN's gated complex recurrence on clocked time**, CCEO1; Griffin's family at ω = 0) | the clock as the only time door, exact over any gap; rows on the spectrum; horizons through it; the linearity term, the only thing that makes the coordinates Koopman coordinates (Rule A decides whether data keep it) |
| **Linear attention, DeltaNet, GDN, v10's S** | an associative matrix memory, content-addressed; a delta-rule overwrite | eigen-coordinates with timescales; no addresses (J-k1 adds them) |
| **Kalman fast weights, v10's C** | a calibrated posterior | a learned observer gain; no posterior (left out) |
| **LSTM, GRU** | a nonlinear state map | linear in g at every level (new in EP3); exact long gaps; P1′ |
| **NTM, DNC** | slots and allocation | none; one carried vector |
| **EN5 (linear CDE on the joint path)** | **non-commuting transport:** who moved first is held in one layer; forgetting by path length | its absence step is EN5's clock column at the commuting-normal corner (CCEO1), except the floor's centre (§15); on lived frames an observer write, not transport; no fp64 matrix work |
| **v10's chain** | positivity; content-decided Metzler rates | complex rhythms; horizons through the spectrum |
| **CC4, CD2** | an operator estimated online; a mixture of operators | a trained operator with a state in its eigenbasis, trained end to end |

**What a spectrum can and cannot hold** (unchanged from EO4):
- **Can:** rhythms and their phases; how long each coordinate persists; when, relative to now, something was written; a per-rhythm lead between the two people (C's phases); a gap of any length as one exact step.
- **Cannot:** order as a non-commuting product, except at a one-frame lag through the gain. That is the known limit of diagonal recurrences on state tracking (Merrill, Petty and Sabharwal 2024, from memory). The family also cannot hold timescales that change with the state, a continuous spectrum, or multimodal states.

**Originality, stated as CCEO1 put it:** it lies in the assembly and the rows on the spectrum, not in the operation. **What this round adds:** every level of the operator's singular-evening row is written as a factor the scan can carry, so the operator's row costs nothing in parallelism.

---

## 10. Shapes, parameters, cost, memory, budget

- **State:**
  - g [B, 2, 128] complex64;
  - m_{t−1} [B, 2, 128] (one-frame buffer);
  - ŝ [B, 2, 128] fp32 (no gradient).

  **Live: ≈ 2.5 KB per partner for her seat, 5 KB both seats.**
- **Parameters:**

  | Part | Count |
  |---|---|
  | lift: MLP_ψ (266 → 256 → 256); W_s; E (complex 128 × 256) | ≈ 134 k + 68 k + 66 k |
  | gain W_a, w_b, bias | ≈ 33 k |
  | spectrum s_ρ, s_ω; g*, g₀ | ≈ 0.8 k |
  | modes C (complex 130 × 128) | ≈ 33 k |
  | ν's head w_ν (`learned`) | 256 |
  | **Koopman core** | **≈ 0.34 M** |
  | read side (context MLP, Π per bin, VIB, D_θ) | ≈ 0.85–1.0 M |
  | **Total** | **≈ 1.2–1.35 M** |
- **Cost per frame** (live, B = 1, both seats, multiply-adds):
  - lift ≈ 0.54 M; gain ≈ 0.07 M;
  - level factor and running scale ≈ 1 k; step ≈ 1 k;
  - modes over 7 bins ≈ 0.93 M; Π per bin ≈ 2.75 M;
  - context and decoder ≈ 2–4 M.

  **Total ≈ 6–8 M (her seat alone ≈ 3–4 M), inside the 10-Hz live budget.** An absence step costs 128 complex multiplies and 128 fp64 reductions per seat.
- **Training memory** (B = 64, L = 600; from shapes, not measured):
  - EO4's allocated 5.5–7.5 GB, plus the doubling scan's saved levels ≈ 2.4 GB.
  - **Reserved ≈ 9.3–11.4 GB at ×1.15; headroom ≥ 11.1 GiB with a display** against the 1.8 GiB rule. With the scan under recompute, ≥ 13.6 GiB.
  - `complete` with `all_fp32` adds ≈ 0.45–1.0 GiB: ≥ 10.1 GiB.

### 10.1 Budget (private arithmetic; not evidence)

Data-centre = A100-80G hours; home = one 24-GB card at κ 1.3 / 1.6 / 2.0. The runs are EO4's; the changes are:
- phase 0 gains the new tests and the scan and F1 timing (CCEO2's +0.4 over EO4);
- evaluation gains the per-checkpoint lived L_pred report;
- **the plain-PyTorch scan's memory traffic is priced as a factor f_scan ∈ [1.0, 1.25] on the family's blocks** (§6), which EO4's fused kernel did not carry.

| Block | Runs | Data-centre low–high (central) |
|---|---|---|
| Phase 0 | tests (§11); `perf.card_timing` for the scan and F1; `mem.reserved` with one absence step and the doubling scan saved | 0.5–0.9 (0.7) |
| Gate (0.2 epoch, 1 seed, 7 runs) | main (β_lin 0.1); β_lin 0 (the HGRN-type corner); β_lin 1; `nest.lru` (β_lin 0, constant gain); `p3_form = weak`; `blind`; n = 192. Levels, rows, `gap_grad` and the absence flow drawn per stream as v14 draws them | 4.2–7.6 (5.9) |
| Full (1 epoch, 1 seed, 4 runs) | main at `through`; main at `stopped` (both checkpoints kept); the LRU corner at equal state; `blind` | 8.0–18.0 (12.3) |
| Evaluation | carry curves per Δ bin; spectrum and closed-loop timescales; `koop.lead`; fixed points per cell; dead modes; **each `gap_grad` checkpoint's lived L_pred per bin**; D19-e(K) agreement | 0.7–1.4 (1.0) |
| **Lean total (plain-PyTorch scan)** | | **13.4–27.9 (19.9)** |
| Lean at f_scan = 1 (a fused kernel, optional) | | 13.4–24.8 (18.4) |
| **Fallback F1 (CUDA-graph loop), if the scan fails** | lean × f ≈ 1.5–2.2 on the family's blocks | **(≈ 28–40)** |
| Optional long run (L = 1,200, both `gap_grad` arms) | | +4–10 (6.5) |
| J-k1 (`second = koop` in v10, §13) | 1 gate + 2 full (both `gap_grad` arms) | +9.5–21.5 (14.5) |

**Home:**

| Variant | At κ 1.3 / 1.6 / 2.0 | Days |
|---|---|---|
| Lean, plain scan | 26 / 32 / 40 h | **≈ 1.1 / 1.3 / 1.7** |
| Lean at f_scan = 1 | 24 / 29 / 37 h | 1.0 / 1.2 / 1.5 |
| F1 | 44–64 h at κ 1.6 | 1.8–2.7 |

- The scan is elementwise and memory-bound, so its κ on a 4090-class card may lie near 1. Phase 0a's κ̂ for the new block type replaces every figure.
- **In a set,** this block would replace EN5's path lean (≈ 30 data-centre hours less, central) or sit beside v10's map family as a second carried-state family. The final training set is the operator's; nothing here is ranked or chosen.

**Baselines (not re-booked):** the harness's GRU, LSTM, S4D-, LRU- and Mamba-style SSMs, linear attention, DeltaNet/GDN, persistence and per-stream mean; EN5's path lean and v10's chain primary where they are in the set. **The decisive comparisons:**
- `nest.lru` at equal state and parameters (one paired full run);
- β_lin = 0 at the gate (whether the Koopman reading is kept by the data).

---

## 11. Forward pass (29 lines from `def` to `return`, one chunk; live is L = 1; the 2-line loss hook below it is not part of the pass)

```python
# B streams, L rows (frames and absence rows, per stream); seats r in {0 her, 1 him}; n=128 complex; x: [B,L,2,266]
def koop_chunk(inp, st, W, cfg, u):
    st = W.births(st, inp.reset)                                         # g0 (learned), m_prev 0, s <- pop buffer; a life's birth only
    f, v = inputs.clean(inp.raw, inp.face_present, W.pop)               # NaN / absent face -> v = 0, never a value
    eta = W.k4_factor(u, cfg)                                            # 1 on own; k4_write per his group; words at 1
    oth = W.R(f.flip(-2), v.flip(-2) * eta * W.k4mask(u)) if cfg.p3_form != 'weak' else f.flip(-2) * eta
    x = W.build_lift_in(f, oth, v, inp, cfg)                             # [B,L,2,266]; diffs 0 across invalid/absent rows; no LN
    m = W.E(W.Ws(x) + W.mlp_psi(x))                                      # line (1): lift, complex [B,L,2,n], batched
    mp = W.prev_valid(m, st.m_prev, inp.absence)                         # previous frame's lift, held across absence rows
    vb = W.valid_share(v, oth, cfg) * (1 - inp.absence)                  # 0 on absence rows
    a = vb[..., None] * sigmoid(W.Wa(cat(mp.real, mp.imag)) + W.wb * inp.back)   # gain from the previous frame only (G1)
    pi, rmin, flow = W.pull(u), W.floor(u), W.absence_flow(u)           # operator rows per stream, never set here
    rho, om = softplus(W.s_rho), (PI / W.delta) * tanh(W.s_om)          # decay > 0; rhythm below Nyquist
    dc = where(inp.absence, W.kappa(inp.Delta, u, cfg), W.delta)         # the only door for absence length
    vp = 1 - inp.absence * (flow == 'only_fades')                        # varpi
    rho_g, om_g = W.gap_grad(rho, om, dc, inp.absence, cfg)              # through: w(kappa); stopped: sg; phase stop where |om| dc > pi
    ang = fmod(om_g.double() * vp * dc, 2 * PI).float()                  # fp64 reduction on every row, no data branch
    P = exp(-(rmin + pi * rho_g) * dc) * cexp_i(ang)                     # e^{dc lambda}, elementwise fp32
    eps = m - pi * W.gstar - W.step1(rmin, pi, rho, om) * (mp - pi * W.gstar)   # lift innovation vs last lift stepped one frame
    s = W.runscale(eps.detach().abs(), st.s, inp.absence, vb)           # lagged s_{t-1}, no grad, frozen on absent/invalid rows (a real scan)
    nu = W.nu(W.sing_level(u), mp, eps, s)                               # off 1 | learned sigma(w.[Re,Im] mp) | dilute min(1, l s/|eps|), where-guarded
    al = a * nu                                                          # the write share per mode, in [0,1)
    h = cscan((1 - al) * P, al * (m - pi * W.gstar), st.g - pi * W.gstar)   # line (2) as one parallel scan (sec. 6)
    g = h + pi * W.gstar                                                 # [B,L,2,n]
    gh = pi * W.gstar + W.binavg_safe(rmin, pi, rho, om)[:, None, None, None] * h[None]   # [7,B,L,2,n]
    c = W.context(f, v, inp, u, cfg)                                     # harness context; strong: W3' her-rows summaries, mLN
    mu, var = W.read((W.C @ gh[..., None])[..., 0].real, cat(gh.real, gh.imag, -1), c, u, inp.tau_emb)   # line (3)
    kf = W.keep.ring(inp, cfg.keep_stat)                                 # v10.1: flag of moment t-0.1 at step t; bite denominator only
    aux = dict(m=m, g=g, h=h, pair_ok=W.pairs(inp, vb), kf=kf, nu=nu)    # read by score(), bites and (eval only) D19-e(K)
    return (mu, var), W.carry(g, m, mp, s), aux
def score(aux, W):                                                       # v10.1 chunk-level hook: b_lin * L_lin, normaliser WITH gradient
    return W.b_lin * W.nmse_lin(aux['m'], aux['h'], aux['pair_ok'], lags=(20, 50, 100, 300))   # sec. 2
```

- **Batching:** B = 64 streams × L = 600 rows. Lines (1) and (3), the level factor and the running scale are batched over the chunk; line (2) is one scan; absence steps are rows inserted per stream by the host schedule. Mixed levels, cells and absence positions across streams need nothing special, because every coefficient is per element.
- **Recipe:**
  - AdamW with the harness's schedule;
  - bf16 only inside MLP_ψ and the context MLP; g, the spectrum, the propagators and the scan in fp32, TF32 off;
  - the harness's global clipping after the w(κ) weighting;
  - operator rows drawn per stream as v14 draws them (singular-evening levels 0.2 each; the absence flow ½ per life; the joint (pull, floor) row's cells; `gap_grad` per full run).
- **Tests (code tests on synthetic tensors, not experiments):**
  - **new in EP3:**
    - `koop.lin_scale_invariant` (§2);
    - `koop.centred_bound` (P1′, every level and cell);
    - `koop.scan_equals_loop` and `koop.scan_two_level_equals` (§6);
    - `koop.scan_every_level` (the scan's output equals the loop's at each level, mixed in one batch);
    - `koop.phase_grad_wrap` (§4);
    - `koop.omega_nyquist` (|ω|δ < π);
    - `koop.binavg_grad_finite` (finite gradients in every cell, ω → 0 and λ° → 0 included);
    - `koop.dilute_g5` (the G5 bound on synthetic heavy-tailed inputs);
    - `koop.no_data_branch` (no host sync under compile);
  - **kept from EO4:** `koop.fixed_point`, `koop.semigroup`, `koop.binavg`, `koop.phase_fp64`, `koop.off_linear`, `koop.lin_no_overlap`, `koop.dead_modes`, `nest.lru`, `p3.her_state`, `data.invalid_invariant`, and `guard.*` for O4-1 to O4-5.

---

## 12. Its place in code base v10.1: a stand-alone family

**Kind: `family = koop`** (v10.1's stand-alone slot kind, CCEO2's C-1). It runs none of the map's line (1). It shares with every family `inputs.clean`, R, the flag ring, the operator rows, the context build, D_θ and L_pred.

**The Family protocol, filled:**

| Item | Koopman family |
|---|---|
| `init_state` | g ← g₀ (learned), m_{t−1} ← 0, ŝ ← population buffer; at a life's birth only, mid-chunk included; **no reset at a partner change** (`slot.conform.birth`) |
| `step` | `koop_chunk` (§11); live at L = 1 |
| `read` | line (3) through v10's VIB and D_θ per target person; r° from code° only |
| `score` | β_lin·L_lin with the gradient-carrying normaliser (§2); declared weight; reads no frame beyond the chunk; no term reads his expressions as a reward (`slot.conform.objective`) |
| `u_map` | every B.10 row: placement or "no place" (§15); **no new u slot** |
| `ckpt_sizes` | g 1 KB, m_{t−1} 1 KB, ŝ 0.5 KB per seat |
| `needs_reading` | true under `strong` and `complete`; false under `weak` |
| keep lag | **declared one frame:** the family reads the flag of moment t − 0.1 from v10's ring at step t, as a denominator only; no state reads it |
| κ block type | "elementwise complex scan (doubling, plain PyTorch)"; F1 timed beside it (C-5) |
| memory | stand-alone B = 64: headroom ≥ 11.1 GiB (scan saved), ≥ 13.6 (recompute) |
| price | §10.1, both columns, net of phase 0 |
| routes | O4-1…O4-5 (EO4's K-a…K-e kept as aliases; CCEO2) |
| comparison | `nest.lru` at equal state; EN5's path lean; S4/Mamba-style baselines |
| Claude | nothing reaches a prompt (`guard.no_prompt`) |

**Π wiring (C-3)** does not apply to the stand-alone family, whose line (3) owns its Π. J-k1 is a `second`, not a `hosted`: the Koopman state reaches the read only through the map's address (§13). So no hosted export enters v10's Π from this file.

**Interface items for EP1 (v10.1's owner to accept or refuse; none changes a v10 line):**

| # | Item | Test |
|---|---|---|
| I-K1′ | `family = koop` under the Family protocol; `second = koop` (J-k1) under `Second` with `SecondBase` defaults | `slot.conform.protocol` (a `family` runs none of the map's line (1); a `second` leaves it running) |
| I-K2′ | `cscan` (doubling, plain PyTorch) in the shared primitives, replacing EO4's fused-kernel item; F1 behind a flag | `koop.scan_equals_loop`, `koop.scan_two_level_equals` |
| I-K3 | the absence step as one schedule row with ϖ, Δc = κ_u(Δ), fp64 phase reduction on every row | `koop.phase_fp64`, `gap.one_step`, `koop.no_data_branch` |
| I-K4′ | `gap_grad` extended to this family with the phase-gradient stop (engineering, both arms) and the lived-dynamics label and report | `guard.gapgrad_no_select`, `koop.phase_grad_wrap` |
| I-K5 | the read accepts a per-bin propagated state; the safe bin average | `koop.binavg`, `koop.binavg_grad_finite` |
| I-K6 | R called with validity and K4 mask in the lift | `data.invalid_invariant` |
| I-K7′ | keep flag at `strong` = EN2's `hers_reading`, lag one, denominator only; D19-e(K) "of the dyad", registered and guarded | `p3.her_state`, `guard.d19ek_unread`, `keep.flag_lag` |
| I-K8 | the joint (pull, floor) row: the (off, floor > 0) cell defined (the origin); whether drawn is the harness's engineering; per cell, never pooled; Rule A with and without | `rows.joint_cells` |
| I-K9 | `score` hook for L_lin (C-2) | `slot.conform.objective` |
| I-K10 | κ block type "elementwise complex scan" and its F1 timing (C-5) | `perf.card_timing` |
| I-K11 | route prefix O4- with K- aliases | `slot.conform.routes` |
| I-K12 | singular-evening level as a gain factor read from inputs; drawn per stream as v14 draws it | `koop.scan_every_level`, `bite.wilson` |

---

## 13. J-k1 (`second = koop`) priced against J-p1

**Lines (three; 375 tokens, 454 with R written):**

$$
\textbf{(1·k) map}\qquad M_t=W_0+\gamma_t\odot(M_{t-1}-W_0)+\sum_i\operatorname{diag}\!\Big(\beta^i_t\odot m^i_t\odot\big[y^i_t-(\bar M_t\odot A^i_t)\mathbf 1_K\big]\Big)\hat A^i_t,\qquad A^i_t=\operatorname{sparsemax}\big(W_k[\Re g^{r}_{t_i};\Im g^{r}_{t_i}]\big)
$$

$$
\textbf{(2·k) step}\qquad g^r_t=\bar g^r_t+a^r_t\odot\nu^r_t\odot\big(E(W_s x^r_t+\mathrm{MLP}_\psi(x^r_t))-\bar g^r_t\big),\qquad \bar g^r_t=\pi g^{*}+e^{\Delta c_t\lambda_t}\odot\big(g^r_{t-1}-\pi g^{*}\big),\quad \lambda_t=-(r_{\min}+\pi\rho)+i\,\varpi_t\,\omega,\quad a^r_t=\bar v^r_t\,\sigma\big(W_a[\Re m^r_{t-1};\Im m^r_{t-1}]+w_b b_t\big)
$$

plus v10's line (3) unchanged.
- (1·k) is v10's (1S) at S ≡ 0, with the slot address taken from the Koopman state at the writer's birth t_i. (In (1·k), m^i_t is v10's write mask, not the lift.)
- Under `strong`, W3′ applies to the map's rows, and the keep rows read EN2's D19.
- The map's own forgets keep v10's clock. The address fades as the spectrum says, so the floor and pull reach it through sparsemax (not scale-invariant; labelled as for J-p1).
- **Implementation:** g does not depend on the map, so the chunk's g is computed by one scan before `map_step` runs, and each writer's address is a gather of [ℜg; ℑg] at its birth row. No sequential coupling is added to the map's step.

**Against J-p1 (EN5's `second = path`):**

| | J-k1 (this file) | J-p1 (EN5 §12.2, v10's B.1) | Difference |
|---|---|---|---|
| Lines | 3 | 3 | — |
| Tokens, R symbolic | **375** | 456 | **−81 (−17.8 %)** |
| Tokens, R written | 454 | ≈ 535 (if J-p1 writes R as a symbol; CCEP1 to confirm) | ≈ −81 (−15.1 %) |
| Address state | 128 complex eigen-coordinates; diagonal, commuting | path state z (8 × 32); non-commuting transport | J-p1 holds order as non-commutation; J-k1 as phase |
| Gap step | elementwise fp32, exact | fp64 exponentials on routed segments | J-k1 has no fp64 matrix work |
| Data-centre GPU-h (1 gate + 2 full, both `gap_grad` arms) | **+14.5 (9.5–21.5)** | +18.3 (11–28) | **−3.8 central** |
| Home, κ 1.6 | ≈ 23 h (1.0 day) | 29 h (v10's B.1); 31–35 h with EN5's fp64 factor | ≈ −6 to −12 h |
| Memory on a C host (B = 48) | + ≈ 0.9–1.2 GiB (CCEO2) + ≈ 0.1–0.2 (scan under recompute). Passes every C row except C + acts + `complete`, where **B = 40** is named (batch-differing, reported beside, never inside a Rule A comparison) | EN5's rows | — |
| Live cost | + ≈ 0.6 M multiply-adds per frame on the host | + EN5's path step | — |

- **What J-k1 gives up against J-p1:** the order of moves as non-commutation, which only J-p1's address holds.
- **What J-k1 adds:** an address that fades exactly per cell, with horizons through the same spectrum.
- Neither is ranked. Which, if either, is trained is the operator's.

---

## 14. Every EO-critic objection against EO4, with its repair and where it sits

| # | Critic | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | **CCEO1 EO4-S1 (serious); CCEO2 Obj. 1 (serious for training)** | L_lin's no-gradient normaliser pushes the lift's scale down every step; L_pred is flat along that gauge | within-stream centred variance of the chunk, **with gradient**, per mode; exactly degree-0 in global and per-mode scale; within-stream centring closes the per-life-constant route; near-dead modes masked and counted | §2; objective; `koop.lin_scale_invariant` |
| 2 | CCEO1 EO4-m1 | P1 false with the pull on and a rotating mode (up to 2.56×) | **P1′, the centred bound**, at every level, cell and flow; P1 kept only as its π = 0 case | §3; `koop.centred_bound` |
| 3 | CCEO1 EO4-m2 | the floor's centre differs from EN5's (πg* here; the origin there) | label in the stance column: "the floor fades toward g* with the pull on and toward the origin with the pull off; in the path family toward the origin at every pull level" | §15 floor row |
| 4 | CCEO1 EO4-m3 (R-O2) | counts on both R footings | 285 / 364; J-k1 375 / 454; EO4 283 / 362; EN5 303 / 382 | Count |
| 5 | CCEO1 (special cases) | at β_lin = 0 it is HGRN's gated complex recurrence on clocked time; its absence step is EN5's commuting-normal corner | stated in the comparison; the β_lin = 0 label now names HGRN; the gate's β_lin = 0 run is that corner | §2; §9; §10.1 gate |
| 6 | **CCEO2 Obj. 2** | phase gradients across long absences are aliased noise | **ω = (π/δ)tanh(s_ω)** below Nyquist; **no ω gradient from an absence longer than half the mode's period** (forward-identical, both arms); ρ's gradient kept | §4; where-list; `koop.phase_grad_wrap`, `koop.omega_nyquist` |
| 7 | **CCEO2 Obj. 3a** | per-stream singular-evening draws mix levels, and `learned` and `dilute` break the scan | **every level a gain factor read from inputs only**; the scan holds at every level, so the per-stream draw stays as v14 draws it | §5; line (2) (+2 tokens); `koop.scan_every_level` |
| 8 | **CCEO2 Obj. 3b** | the design leans on a custom fused Triton kernel | a doubling scan in plain PyTorch; F1 (CUDA-graph loop) priced; F2 printed | §6; §10.1 |
| 9 | CCEO2 Obj. 3c | `if inp.absence.any()` is a Python branch on data | fp64 reduction on every row, no branch | §6; §11 line 15 |
| 10 | CCEO2 Obj. 4 | NaN gradients in the bin average near λ° = 0 | safe denominator in the branch `where` does not take; series below 10⁻³ | where-list; `koop.binavg_grad_finite` |
| 11 | CCEO2 (smaller) | the 30-s L_lin term sees only chunk starts | labelled | §2 |
| 12 | CCEO2 (smaller; slot item 6) | the flag read through `inp.next_f` | v10's ring at lag one, declared; a denominator only | §8; §12; §11 |
| 13 | CCEO2 (budget) | quote at κ 2.0–2.5 if neither the kernel nor the scan lands | the scan is plain PyTorch and priced with its traffic factor; F1 priced; phase 0a times both | §10.1 |
| 14 | CCEO2 C-1 | no stand-alone slot kind | `family = koop` under the Family protocol | §12 |
| 15 | CCEO2 C-2 | L_lin needs a chunk-level hook | `score` | §12; §11 |
| 16 | CCEO2 C-5 | no κ type for the complex scan | "elementwise complex scan (doubling)"; F1 timed beside it | §6; §12 |
| 17 | CCEO2 (route prefixes) | K- not O4- | O4-1…O4-5, with K- aliases | §12; §15 |
| 18 | CCEO2 (slot item 10) | J-k1's memory not stated | + ≈ 0.9–1.2 GiB + scan recompute; B = 40 on C + acts + `complete` | §13 |
| 19 | CCEO3 minor 1 | "moves" needs a sharper label | the label in §4, verbatim beside the absence flow | §4; §15 |
| 20 | CCEO3 minor 2 | `gap_grad` here also changes lived dynamics | label, and each checkpoint's lived L_pred per bin reported | §4; §10.1 evaluation; §15 |
| 21 | CCEO3 minor 3 | `keep_ref ∈ {persist, ar1}` reads as two live values | wording follows v10-1(e): live `persist`; `ar1`, `cv` in D19-e only | §8 |
| 22 | CCEO3 minor 4 | D19-e(K) is of the dyad | labelled "of the dyad"; what it would change printed (CCEO3 ruling 3) | §8 |
| 23 | CCEO3 (EO1-level ruling 5, applied) | a drain's destination must not depend on the pull | a drain moves g toward g₀, the learned birth state, whatever π | §15 |
| 24 | CCEO3 (EO1-level ruling 2, applied) | admissible forecasts are evaluation only | D19-e(K) read by nothing; any change by the fidelity rule only | §8 |
| — | (new in EP3; labelled, not objections yet) | `learned` now reads the last lift, not the state; `dilute` measures against the last lift stepped, not the forecast | both labelled at the row; a tie of `learned` with `off` expected; the state-reading `learned` admissible only on F1, not drawn | §5 |

---

## 15. Settings rows and the standing checklist (nothing decided; no default labelled as chosen)

| Row | Levels (the operator's) | In this family | Drawn in training |
|---|---|---|---|
| **The singular evening** | off; learned; dilute 8, 4, 2 | ν on the gain, read from inputs only (§5): off 1 (G1 met); learned σ(w_ν·m_{t−1}), labelled "reads her last measurement, may tie off"; dilute min(1, ℓŝ/\|ε\|) against the last lift stepped one frame. **G5 line printed** with both factors and the dilute bound. **The scan holds at every level** | per stream, as v14 draws it |
| `keep_singular`; the keep criterion | as v14 | **not representable** stand-alone (no store); the flag (EN2's form at strong, lag one) is a bite denominator only. Under J-k1, v10's keep rows with D19 | — |
| **Permanence floor** | none; 1/week; 1/day; 1/hour | r_min added to every mode's decay on clocked time; under `blind` on the real Δt. **Stance label: "fades toward g* with the pull on, toward the origin with the pull off; in the path family toward the origin at every pull level"** (CCEO1 m2). The fade is visible at once (no read scale); v14's half-life columns beside | joint row |
| **Prior pull** | on; off | on: learned decay ρ toward g*; off: neither acts ("forgets only by overwriting" at floor none, labelled) | joint row |
| ↳ (pull off, floor > 0) | — | **defined:** fades toward the origin ("holding nothing") at r_min; whether drawn here is the harness's engineering (I-K8) | per v15 |
| **`own.time`, first ground** | raw; warped; stopped | Δc = κ_u(Δ) is the only door; "trained at raw only; warped and stopped reached live without training" | raw |
| ↳ **`gap_grad`** | through; stopped | run-level, both checkpoints kept, settable live, **no default**. **Label (§4):** "in the Koopman family the two checkpoints differ in lived dynamics too; the choice is not about absences alone; under `through`, absences pass gradient to every decay and to the rhythms of modes slower than twice the absence". Each checkpoint's lived L_pred per bin reported beside | full runs per arm |
| ↳ **absence flow** | moves; only fades | ϖ switches off the rotation on absence steps. **"Moves" label (§4), verbatim.** Stopped + moves = only fades (the identity) | ½ / ½ per life; settable live; no default |
| **K4 and readings; K4b** | as v14 | η as validity weight in R's call per group; word clause at 1; strict readings zero his covered groups before R; his frames still condition c (K4b's conditioning only) | as v14 |
| **ϑ_N** | as v14 | **no site** (no acts); setting it has no effect here (warning) | — |
| **`mourn.drains`, `drain_scope`, `partner_drain`, `partner_maps`** | as v14 | one g per seat holds the dyad, so a drain reaches everything lived with him (mixed object, labelled). **A drain moves g toward g₀, the learned birth state, whatever π** (pull-free destination; `rows.drain_target_pull_free`); a full drain returns g to g₀ (placement). `drain_scope = his network only`: **not representable** (raises; labelled). `partner_maps = per partner`: a host-side stash of 2.5 KB | live only |
| **`omission.stings`** | as v14 | **written by construction (not separable):** the write is driven by the innovation, so an expected change of the dyad that does not come is written. Placement fact, labelled; results per K4 reading. His non-arrival between sessions is not representable (synthetic gaps) | — |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | as v14 | erase only (overwriting share aν); overlay not representable; no place for the others | — |
| **`seek.forecast`** | as v14 | **no place.** Routes registered, each labelled "encodes no act path; broader than off; not the record's direct-effect form": **O4-1** (K-a) the read at a substituted pull/floor/flow cell; **O4-2** (K-b) ĝ at a counterfactual Δ; **O4-3** (K-c) spectral exports as logs only; **O4-4** (K-d) D19-e(K); **O4-5** (K-e) the lift at a candidate frame of hers. Guards as EO4 filed. The direct effect is computed nowhere here | — |
| `attn.feeds`, `bond.any` | — | no place; placement fact: his head channels enter the lift only through R at `strong` | — |
| **No-place list** | — | `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25/L27, `protest.valued`, `ache.ages`, `attn.feeds`, `disclose.valued`, K9/Q36, `send_snippets`, habit exponents, guests' templates: no config entry, slot or code path (`rows.no_place`) | — |
| **Principle 3** | — | `strong` live with EN2's D19; `complete` booked beside, labelled broader, unranked ("coincide for the state only"); `weak` the reference | per v14 |
| **Engineering values (not operator rows)** | — | fixed before any run, printed, never chosen by loss: n = 128; the dilute scale's half-life (10 lived min); κ₀ = 60 s; L_lin's lags {2, 5, 10, 30} s; the mask threshold 10⁻³V̄; the phase-gradient stop (|ω|Δc > π); ω's Nyquist bound; the dead-mode threshold. β_lin by Rule A | — |
| **What reaches Claude** | — | nothing: no coordinate, spectrum, gain, level factor, innovation, flag or checkpoint choice enters a prompt. **No fixed text for Claude is proposed** | — |

**Standing checklist:**
- learned, not derived: yes;
- no named situation, behaviour or category: none in any line, head, flag or log name;
- G1 met at "off"; G5 given at every level; H1 (gain and `learned` from m_{t−1}; ŝ lagged; only the clip reads the moment); H2 (rows span the gap law, as v14); H3 (hold) not representable (no store);
- K4 at (0.4, 0.2, 0.4) with the word clause at 1;
- no objective term rewards his expressions;
- `seek.forecast` guarded on every route; the direct effect is not computed here;
- nothing decided by code or default.

---

## 16. Ingredients, and what was left out (Rule 6)

**Used:**
- **From the Koopman field:**
  - a learned lift with linear dynamics on it: Lusch, Kutz and Brunton 2018 (repository note); EDMD (Williams, Kevrekidis and Rowley 2015); consistent Koopman autoencoders (Azencot et al. 2020) for the multi-lag idea; VAMPnets (Mardt et al. 2018) as the scale-free alternative named in §2;
  - Koopman with inputs (Proctor, Brunton and Kutz 2018; Korda and Mezić 2018) in innovations form, with the Koopman observer (Surana and Banaszuk 2016).
- **From recurrent and state-space models:**
  - the stable complex-diagonal parametrisation and small-phase initialisation of the LRU (Orvieto et al. 2023, repository note);
  - HGRN's tied gate (Qin, Yang and Zhong 2023, from memory) as the named corner;
  - the parallel scan for linear recurrences (Blelloch 1990; Martin and Cundy, ICLR 2018; S5, Smith, Warrington and Linderman, ICLR 2023; all from memory);
  - delay coordinates of length two (Arbabi and Mezić 2017; from memory).
- **From the X-files, through their owners:**
  - reading him through her body map (X1 R1, via EJ4–EN2's R);
  - a gap as a typed step and absence as missing data (X3 B7, B8);
  - internal time as typed clocks (X2 I13);
  - the multi-horizon likelihood of both people (X3 D1 / X2 I32);
  - affect as reads, probes only (X3 C4);
  - a stable generator by sign structure, damping as the only sink (X3 A2, X1 K3).

**Left out (deliberately):**
- state-dependent eigenvalues (Lusch's auxiliary network), because they break the exact gap step and the scan;
- online operator estimation and a mixture of operators, because each adds a line;
- a per-mode covariance (a Kalman gain from a posterior);
- conjugacy between her body's and his operators;
- a non-diagonal or non-normal operator;
- innovation-gated rates;
- a running read normaliser, which P1′ makes unnecessary;
- **a state-reading singular-evening factor**, because it breaks the scan (§5);
- **a VAMP-2 score**, because it needs a small solve per chunk;
- **a custom fused kernel**, because it is not needed (§6).

---

## 17. Ablation predictions (stated before any run; not evidence)

1. **`nest.lru` (β_lin 0, constant gain) against main:** a tie at 2–5 s; main better at the 30–60 s bins and in the minutes after a return from a gap.
2. **β_lin = 0 (HGRN-type corner) against main:** close on L_pred. The spectrum is less interpretable: more dead or redundant modes, and a noisier `koop.lead`. With the normaliser that carries gradient, main's lift scale stays steady across training, where EO4's form would have drifted (`koop.lift_rms` logged per checkpoint).
3. **`learned` against `off`:** a tie within seed noise (the gain can absorb it; §5).
4. **`dilute` ℓ = 2 against `off`:** worse on the first seconds after large jumps, better on carried content 30–60 s after them. The bite share falls with ℓ.
5. **`p3_form = weak` against `strong`:** a small price on his-target rows; the defining test passes only at `strong`.
6. **Absence flow:** the two values tie after short draws. After long draws "moves" scatters fast modes' phases and loses on the first seconds after return when ω is large.
7. **`gap_grad` checkpoints:** their lived L_pred per bin differs by less than seed noise for fast modes (phase-gradient stop). Any difference sits in slow decays.
8. **Pull cells:** at (off, none) forecasts after long gaps equal those before the gap under "only fades"; at pull on they move toward g*'s forecast.
9. **`blind` against clocked:** a tie at floor none on carried content in every Δ bin (G1).

---

## 18. Left open

- Whether the data choose β_lin > 0 (§2). If not, the family is labelled the HGRN-type corner on a lift.
- κ̂ for the doubling scan and for F1 on the home card (phase 0a); whether the two-level variant is needed.
- **A non-commuting extension that keeps the exact gap step** (CCEO1's EP slot proposal; not in this round's EP3 row). One sketch: input-gated 2 × 2 mixing between paired modes on lived frames only. It keeps the gap step exact (no input on absence steps, so no mixing), but the scan's elements become 2 × 2 complex blocks (≈ 4× work), and P1′ needs a contraction condition on the mixing. Not written, not priced.
- **A learned absence step in place of free rotation under "moves"** (CCEO3's alternative). Not written: it would read the absence's length in a learned map, which the synthetic gap law cannot train.
- **J-k-a** (EN3's act head on this read; CCEO2's estimate ≈ 590) is not written here.
- Whether D19-e(K) tracks `all`'s flags at `weak` better than persistence; that is the Principle-3 owner's fidelity question.
- Whether the (off, floor > 0) cell is drawn in this family is v10.1's engineering.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
