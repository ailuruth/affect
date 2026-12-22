# EQ3: the Koopman observer, frozen (her state as coordinates of a learned lift; the gauge, the mask, the scan and the levels made exact)

Designer EQ3, round EQ, 2026-12-22. Slot: row EQ3 of op-round-EQ/00-brief.md, deepening EP3 (op-round-EP/EP3-koopman-final.md). The row asks for:
- the gauge stated correctly, with the scale test on it;
- a dead-mode mask that is scale-free per mode;
- the scan over time, not batch;
- κ per block;
- a separable `learned` singular-evening level (lagged jumpiness), or a "not separable" label;
- g₀ and g* labelled or tied;
- the floor label;
- J-k1 hosted;
- the family fitted to the protocol objections E1–E6 in CCEP2. EQ1 writes v10.2 in parallel, so §8 states the interface this family needs.

Every objection the three EP critics made against EP3 is answered with a repair. §15's table says where each repair sits.

**Read for this file:**
- the EQ brief (its Rules for a design followed as written);
- problem-core-operation.md (both decisions, the 2026-12-21 one in full);
- brief.md (Goal, Principles);
- report.md: the summary, the open list with its context notes (rounds EA–EP), and Report 141;
- CCEP1, CCEP2 and CCEP3 in full where they bear on EP3 and on the protocol;
- EP3 in full;
- EP1 (code base v10.1 + harness v15): v10.1-1 to v10.1-9, the slot contract, B.7, B.10.

training/data/README.md was opened for shapes only. Nothing here changes a shape that touches the data. **No data was opened.**

**Private files** in /tmp/claude-0/EQ3/ (none of this is evidence):
- len.py: CCEH1's token script, copied unchanged from EP3's folder;
- blocks.md, jk1.md, nu2.md: the display blocks, and ν written out for the count only;
- chk.py, numpy algebra on random numbers:
  - the per-mode gauge (complex c_j, |c_j| from 0.1 to 10, random phases) at every level and both pull values: forecasts unchanged to 6·10⁻¹⁶ relative and ν unchanged to 10⁻¹⁵. Scaling E and W_s jointly changes the forecasts by 2.4× relative, so it is not a gauge;
  - L_lin's per-mode ratios and the within/pooled mask ratio unchanged along the gauge, and the ratio ≤ 1. EP3's mask ratio for one mode moved from 1.46 to 0.002 under that mode's rescaling;
  - the time-axis scan against the loop at (B, L) = (5, 600), (1, 37), (64, 7), (3, 1): shapes equal, error ≤ 3·10⁻¹⁶, and no leakage between streams (perturbing one stream changes no other by a single bit);
  - the two-level scan against the doubling scan: 2·10⁻¹⁵;
- price.py: the arithmetic for κ per block.

---

## Count and length, first

- **Count: three display lines**, (1) lift, (2) step, (3) read, each one assignment.
  - **Convention:** CCEB1's, as kept through CCEN1, with CCEN1's R-N1 and CCEO1's rulings R-O1 to R-O6, and both R footings as CCEP1 gives them. Terms that change per frame are displayed in the line that uses them. Functions of parameters and operator rows only are in the where-list. Gradient-only rules that leave the forward pass identical are in the where-list too. ν^r_t is one symbol, with its three forms (an operator row) in the where-list. That is the footing CCEO1 and CCEP1 accepted for EO4 and EP3.
  - The objective is stated with the training section and is not a line, as for every entrant.
- **Tokens (CCEH1's script, unchanged):** (1) 100 + (2) 76 + (3) 109 = **285 with R symbolic; 364 with R written.**
- **Longer or shorter than the EP parent: the same, to the token, on both footings** (EP3: 285 / 364).
  - The only display change is g* → g₀ (the tie, §5), which is two tokens for two in each place.
  - Every other repair is a where-list item, a mask in the objective, a feature inside ν's `learned` form, code, a test, a label or a price.
- **On the written-out footing for ν:** ν's three forms with the jumpiness features and ε written once are 107 tokens (nu2.md), against 72 for EP3's ν block. The whole operation written that way is ≈ 385, against EP3's ≈ 350, so +35 tokens. That is the price of making `learned` separable, and it stays inside the where-list on the accepted footing.
- **J-k1 (`second = koop`, §9):** (1·k) 93 + (2·k) 126 + v10's (3) 156 = **375; 454 with R written**, identical to EP3's J-k1. Against J-p1: **−81 tokens, which is −17.8 % (R symbolic, 375 / 456) and −15.1 % (R written, 454 / 535)**. These are CCEP1's recounts, which correct EP3's "−17.8 % on both".

---

## The three equations

$$
\textbf{(1) lift}\qquad m^r_t=E\big(W_s x^r_t+\mathrm{MLP}_\psi(x^r_t)\big),\quad x^r_t=\big[\,y^{r}_t;\ \Delta y^{r}_t;\ \phi(y^{\bar r}_t);\ \Delta\phi(y^{\bar r}_t);\ v^{r}_t;\ v^{\bar r}_t\,\big],\quad a^r_t=\bar v^r_t\,\sigma\big(W_a[\Re m^r_{t-1};\Im m^r_{t-1}]+w_b b_t\big)
$$

$$
\textbf{(2) step}\qquad g^r_t=\bar g^r_t+a^r_t\odot\nu^r_t\odot\big(m^r_t-\bar g^r_t\big),\qquad \bar g^r_t=\pi g_0+e^{\Delta c_t\lambda_t}\odot\big(g^r_{t-1}-\pi g_0\big),\quad \lambda_t=-(r_{\min}+\pi\rho)+i\,\varpi_t\,\omega
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\big(\Re[C\,\hat g^r_t(\tau)],\,0\big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,\Re\hat g^r_t(\tau);\ \Im\hat g^r_t(\tau);\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \hat g^r_t(\tau)=\pi g_0+\big\langle e^{s\lambda^{\circ}}\big\rangle_{s\in\tau}\odot\big(g^r_t-\pi g_0\big)
$$

**Order at each step:** (1), then (2), then (3). A frame is one step with Δc_t = δ = 0.1 s.

**A gap is one absence step of the same line (2):**
- Δc_t = κ_u(Δ) (`own.time`'s `absence_clock` row);
- no frame is valid, so v̄ = 0 and a = 0;
- ϖ_t = 0 under "only fades".

The first frame after a gap carries b_t = 1.

**In training, line (2) runs as one parallel scan over the time axis of each chunk, at every singular-evening level and every operator cell** (§4, §6). With h = g − πg₀ it is h_t = (1 − a_t ⊙ ν_t) ⊙ e^{Δc_tλ_t} ⊙ h_{t−1} + a_t ⊙ ν_t ⊙ (m_t − πg₀). Its coefficients depend on inputs, parameters, operator rows and lagged statistics of the lift only, never on h.

### Where-list (EP3's unless marked new or changed)

**Seats and inputs, line (1):**
- r ∈ {0, 1} is the seat: r = 0 is her, r̄ the other person. Each recorded person sits once in her seat, with one shared set of parameters. Live, only seat 0 runs.
- y^r_t: the seat's own 65 live channels after `inputs.clean` (face_bs 52, head_deg 3, voice 9 in VOICE_COLS order, log(1 + stt_word_emits)), z-scored by fixed population constants, with `where` before any cast. Δy is the one-frame difference, 0 when either frame is invalid. No LayerNorm on the lift's input.
- **φ, the other person's slot, set by `p3_form`:**
  - `weak`: the identity on his 65 cleaned channels;
  - `strong` and `complete`: R(y^{r̄}, v^{r̄} ⊙ η_t ⊙ k4mask(u)), v10's frozen body-map reading (48 wide), hash-checked, detached, called with the validity and K4 masks, and zero-padded to 65.
- η_t: K4's `k4_write` factor per group of the other person's channels (shares 0.4, 0.2, 0.4; the word clause at factor 1); 1 on one's own channels.
- v^r, v^{r̄} ∈ {0, 1}^{10}: per-group validity bits. v̄^r_t ∈ [0, 1] is the valid share over both slots; 0 on absence steps.
- **The lift:** MLP_ψ: 266 → 256 → 256 (GELU); W_s ∈ ℝ^{256×266}, a linear skip; E ∈ ℂ^{128×256}; m^r_t ∈ ℂ^{128}.
- **The gain a^r_t ∈ (0, 1)^{128}:** read from the previous frame's lift m^r_{t−1} (a one-frame buffer, held across absence steps) and the return bit b_t, scaled by validity. It never reads the present frame, any operator row or any jumpiness statistic (G1; §4).

**The operator, line (2):**
- g^r_t ∈ ℂ^{128}: her state.
- **Spectrum:** ρ = softplus(s_ρ) > 0, decay per second; ω = (π/δ)·tanh(s_ω), so every rhythm lies strictly below the frame rate's Nyquist limit.
- **g₀ ∈ ℂ^{128}, the one population point (changed; §5):** where a life is born, where a drain goes, and, at π = 1, where content relaxes to. EP3's separate rest point g* is tied to it: g* ≡ g₀.
- **Operator rows** (the operator's, never set here):
  - r_min, the permanence floor (none; 1 per week; 1 per day; 1 per hour), added to every mode's decay;
  - π ∈ {0, 1}, the prior pull: at π = 1 the learned decay ρ acts and the state relaxes toward g₀; at π = 0 neither acts;
  - ϖ_t, from the absence flow: 1 except on an absence step under "only fades", where it is 0.
- **ν^r_t ∈ [0, 1]^{128}, the singular-evening level, a factor on the gain** (`learned` changed; §4):
  - `off`: ν = 1;
  - **`learned`: ν = σ(W_ν[ℜm^r_{t−1}; ℑm^r_{t−1}; log(ŝ^r_{t−1} ⊘ s̄); |ε^r_{t−1}| ⊘ ŝ^r_{t−1}] + b_ν), per mode.** It reads the previous lift (as the gain does) and **lagged jumpiness**, which the gain does not read:
    - log(ŝ_{t−1}/s̄) is how large her lift's one-frame jumps have lately been in each mode, against the population's;
    - |ε_{t−1}|/ŝ_{t−1} is the last frame's jump in those units.
  - `dilute` at ℓ ∈ {8, 4, 2}: ν_j = min(1, ℓŝ^r_{t−1,j}/|ε^r_{t,j}|) per mode, with a `where` guard at ε = 0.
  - **Shared statistics:**
    - ε^r_t = m^r_t − πg₀ − e^{δλ°} ⊙ (m^r_{t−1} − πg₀) is the lift's innovation against its own previous frame, stepped one frame by the operator;
    - ŝ^r is a running RMS of |ε| per mode: no gradient, lagged (ŝ_{t−1} includes ε_{t−1}), frozen on absence and invalid steps, half-life 10 lived minutes. It is pre-registered and never chosen by loss or Rule A. It is born at s̄;
    - s̄ ∈ ℝ^{128}_{>0} is a population buffer set by one no-gradient forward on the first batch. Along the gauge it scales with its mode (§2);
    - |ε_{t−1}| is held in a one-frame buffer across absence steps, and like ŝ it carries no gradient.
  - **No level reads the carried state, so line (2) stays a linear recurrence with input-determined coefficients at every level.**
- **Initialisation** (labelled; not a learned span): ρ log-spaced over 1 s to 3 days; s_ω set so that ω is uniform on [0, π/(10δ)]; g₀ at 0; a's bias at σ⁻¹(0.1); W_ν at small random values and b_ν at σ⁻¹(0.9).
- **Gradient across absences** (`gap_grad`, the run-level sub-row of `own.time`'s first ground):
  - `through`: the absence step's ρ and ω enter as w(κ)(θ − sg θ) + sg θ, with w = min(1, κ₀/κ) and κ₀ = 60 s;
  - `stopped`: as sg θ.
  - Both checkpoints are kept, settable live by checkpoint, **no default**.
- **Phase-gradient stop** (engineering, both arms): on an absence step, mode j's rhythm receives no gradient where |ω_j|Δc_t > π; ρ_j keeps the gradient its arm gives it. The rule is forward-identical.
- **Numerics:** e^{Δcλ} elementwise in fp32; the phase Im(λ)Δc reduced mod 2π in fp64 on every step, selected by no data branch; no matrix exponential, no fp64 matrix work, no routing.

**The read, line (3):**
- λ° is λ on lived time (ϖ = 1).
- ⟨e^{sλ°}⟩_{s∈τ} is the average over horizon bin τ (v10's seven bins, 2 s to 60 s), in closed form, with the safe form: a degree-3 series where |λ°|(b − a) < 10⁻³, and the denominator replaced by 1 in the branch that `where` does not take.
- C ∈ ℂ^{T×128} are the Koopman modes: T = 130 under weak and strong; 65 + 48 under `complete`.
- ⊕, κ_t, VIB, D_θ, φ(τ) and the per-target decoder code are v10's line-(3) machinery. Under `strong`, c^r_t is v10's W3′ context, and D_θ runs per target (code° for her targets and every exported reader, code• for his targets only).

**Primitives used by name:** stated MLP, linear maps, sigmoid, softplus, tanh, log, exp/cos/sin elementwise, min, the running RMS, one-frame buffers, a linear recurrence (run as a parallel scan over time), VIB, D_θ, `inputs.clean`, R (frozen; counted in (1)).

---

## In words

- **Her state is where the two of them are, in coordinates she learned to measure them in.** Every 100 ms her lift reads her own frame, and his frame through her body map, into 128 complex coordinates. They are learned so that between readings they move by one fixed linear law: each fades at its own rate and turns at its own rhythm.
- **Each moment she blends what the law said she would see with what she saw.** How far she trusts the new reading was set by the previous moment. Under the operator's singular-evening level the trust can be lowered:
  - at `learned`, by how jumpy her readings have lately been;
  - at `dilute`, when a moment jumps sharply away from how her readings were going.
- **Over an absence she runs the same law for as long as the absence lasts,** with no reading. The operator's settings say:
  - whether the coordinates keep turning or only fade;
  - whether the learned fading toward where a life starts acts;
  - whether a floor makes every coordinate fade.
- **What she expects over the next two seconds or the next minute is the same law applied for that long.**
- Nothing names a situation, a behaviour or a feeling.

---

## 1. What changed from EP3, row by row of the brief

| Brief item (EQ3 row) | EP3 | EQ3 | Where |
|---|---|---|---|
| The gauge and the scale test | "scale (E, W_s, g*, g₀) by c": not a gauge, so the test scaled the wrong direction | **the true per-mode gauge:** row j of E, g₀_j and s̄_j by c_j (s̄ by \|c_j\|); the columns of W_a, W_ν and Π that read mode j by the inverse 2 × 2 real map of c_j; column j of C by 1/c_j. The test runs along it, and a negative control (E with W_s) must fail | §2 |
| Dead-mode mask | V_j ≥ 10⁻³ V̄ (mean over modes): not per-mode scale-free | **V_j^within / V_j^pooled ≥ 10⁻³**, the within-stream share of each mode's variance: degree 0 per mode, ≤ 1, no gradient | §3 |
| Scan over time | `F.pad(…, (0,0,0,0,0,0,d,0))` padded the batch axis | **concatenation along dim 1 (time)**, with identity and zero blocks; two tests that a batch-axis error cannot pass | §6 |
| κ per block | the whole block at the scan's κ; F1 at κ 1.6–2.0 | **κ_block = Σ time share × κ̂_type**, with 3090 and 4090 apart; F1 at κ ≈ 1.0–1.3 | §7 |
| `learned` level | read m_{t−1} only, which the gain reads: not separable from `off` | **reads lagged jumpiness** (log(ŝ_{t−1}/s̄), \|ε_{t−1}\|/ŝ_{t−1}), which the gain does not read. Input-only, set before the moment, scan kept, separable by a structural test | §4 |
| g₀ and g* | two learned points | **tied: g* ≡ g₀**, one population point, as W₀, C₀ and S₀ are in the other families; labelled | §5 |
| Floor label | "toward g* with the pull on, toward the origin with the pull off" | CCEP3's joint-row label with the tie and the origin wording | §5; §16 |
| J-k1 | priced, no `prepass` | hosted as `second = koop` with `prepass`; lines, memory and κ stated | §9 |
| Protocol (E1–E6) | `koop_chunk(inp, st, W, cfg, u)`, no `run_chunk`, `read` outside the protocol | `run_chunk` = the chunk pass; `step` is its L = 1 case; `read` a member; `keep_lag = reader_only`; flag from `aux` post hoc; score chunk-local with no negatives | §8 |
| P1′'s wording | "max over valid s" | "max over s with α_s > 0" | §5 |

---

## 2. The gauge, stated correctly, and the scale test on it

**The symmetry (CCEP1 EP3-m1).** Take, for each mode j, any c_j ∈ ℂ* (a scale and a phase), and write M(c) for the 2 × 2 real matrix of multiplication by c on [ℜ; ℑ]. The transformation is:

| Object | Transformation |
|---|---|
| row j of E | × c_j (so m_j → c_j m_j; **W_s and MLP_ψ are unchanged**, because they sit inside E(·)) |
| g₀_j (birth, drain and rest point) | × c_j |
| s̄_j (the jumpiness buffer) | × \|c_j\| |
| the two columns of W_a that read (ℜm_j, ℑm_j) | right-multiplied by M(c_j)⁻¹ |
| the same two columns of W_ν | right-multiplied by M(c_j)⁻¹ |
| the two columns of Π that read (ℜĝ_j, ℑĝ_j) | right-multiplied by M(c_j)⁻¹ |
| column j of C | × 1/c_j |
| state: g_j, m_{t−1,j}, h_j | × c_j (they follow) |
| state: ŝ_j, \|ε_{t−1,j}\| | × \|c_j\| (they follow by their running updates) |

**Along it, every output is unchanged:**
- ε_j → c_j ε_j. So dilute's ν (a ratio of |ε| to ŝ) is unchanged, and so are learned's jumpiness features log(ŝ/s̄) and |ε|/ŝ.
- The gain and learned's m-features are unchanged, because their column pairs counter-rotate.
- The diagonal λ commutes with c_j, so g → c g on every frame and absence step, at every cell.
- Re[Cĝ] and Π[ℜĝ; ℑĝ; c] are unchanged, so μ, σ², L_pred and the K4 terms are unchanged.
- In L_lin (§3), D_{k,j} and V_j both scale by |c_j|², so each ratio and the mask ratio are of degree 0.

chk.py: forecasts and ν unchanged to 10⁻¹⁵ at every level and both pull values; L_lin's ratios and the mask ratio unchanged to 10⁻¹⁵.

**What is not a gauge.** Scaling E and W_s jointly does not scale m, because m = E(W_s x + MLP_ψ(x)) has an MLP part. It also changes the gain non-homogeneously. chk.py: the forecasts move by 2.4× relative. EP3's test checked that direction, so it tested nothing.

**The tests (code tests on synthetic tensors, not experiments):**
- **`koop.gauge_invariant`** (replaces `koop.lin_scale_invariant`). Draw c_j with |c_j| log-uniform on [0.1, 10] and uniform phase. Apply the table above. Run a chunk with absence steps of 1 day, at every level, every (pull, floor) cell and both flows. Assert:
  - μ, σ², L_pred, L_lin and ν unchanged to 10⁻⁵ relative in fp32;
  - finite-difference derivatives of L_total along each mode's two gauge generators (log-scale and phase) equal to zero within 10⁻⁵;
  - the same with all c_j equal (the global gauge).
- **`koop.not_gauge_E_Ws`** (negative control). Scaling E and W_s jointly by 2 must change μ by more than 10⁻² relative. If it does not, the test above is not reaching the code it should.

**What the gauge means for training.** L_total is exactly flat along each mode's orbit, so the optimiser alone never pushes a mode's scale anywhere. AdamW's weight decay is the only force along the orbit. Applied to E, W_a, W_ν, C and Π's ĝ-columns alike (`koop.decay_groups` asserts the grouping), it has one balanced, finite point on each orbit: shrinking row j of E inflates the matching columns of W_a, W_ν, Π and C. So no mode is driven to zero or to infinity, and `koop.lift_rms` (logged per checkpoint) should stay steady. g₀ and s̄ follow the orbit and are not decayed.

---

## 3. The linearity term with a per-mode scale-free dead-mode mask

**The term (objective; not a line):**

L_lin = Σ_{k ∈ {2, 5, 10, 30} s} Σ_{j ∈ 𝒜} D_{k,j} / V_j, where:
- D_{k,j} is the mean over valid pairs of |m^r_{t+k,j} − ĝ^r_{t,j}(k)|²;
- V_j = V_j^within is the mean over streams of the within-stream centred variance of m^r_{t,j} over the chunk's valid frames, **with gradient**;
- **𝒜 = { j : V_j^within / V_j^pooled ≥ 10⁻³ }** (changed; CCEP1 EP3-m2), computed under `no_grad`:
  - V_j^pooled is the variance of m_j over every valid frame of the chunk, centred at the batch mean;
  - a mode with V_j^pooled = 0 is masked by `where`, not by an absolute threshold.

The pairs (t, t + k) lie inside one interaction and one chunk, with both frames valid and no absence step between them. ĝ(k) = πg₀ + e^{kλ°} ⊙ (g_t − πg₀) is line (3)'s propagator at the point lag k.

**Why the mask is right:**
- **Per-mode scale-free.** Numerator and denominator are both variances of the same mode, so the ratio is of degree 0 in c_j and in every other mode's scale. EP3's V_j/V̄ compared a mode with the mean over modes, so rescaling one mode moved it across the threshold (chk.py: 1.46 → 0.002). That is a direction L_pred is flat in, and a mode could leave L_lin along it.
- **It measures what the mask is for.** By the law of total variance (with consistent frame weights), V^within/V^pooled ∈ [0, 1] is the share of a mode's variance that lies within streams. A mode that is constant within each stream but differs between them has share ≈ 0 and is masked. A mode that carries within-stream movement is kept, however small it is.
- **Bounded ratios on kept modes.** On 𝒜, D/V ≤ 10³·D/V^pooled, so a kept mode cannot produce an unbounded term from a tiny within-stream variance.
- **No gradient through the mask.** A mode cannot be pushed out of or into 𝒜 by L_lin's own gradient: the indicator is constant, and each kept ratio is invariant to its mode's scale.
- **Logged:** `koop.dead_modes`, the share masked per chunk. EP3's label "spectrum partly unused" prints if the share exceeds 25 %. Nothing is re-drawn.

**Equivalence and the alternative left out** (as EP3): Σ_j D_{k,j}/V_j is a sum of per-mode normalised MSEs at lag k. VAMP-2 with differentiated whitening is the other scale-free choice. It is left out because it needs a 128 × 128 solve per chunk.

**Test `koop.mask_scale_free`:** rescale one mode by 10⁻³ and by 10³ along its gauge; 𝒜 is bit-identical. A synthetic mode that is constant within streams and varies between them is masked; a mode with within-stream noise at 10⁻⁶ of the others' scale is kept.

**Chunk hook:** L_lin is computed in the family's `score(aux_seq, chunk, carry)` and reads no frame beyond the chunk. Pairs that cross a chunk end are dropped. Label kept: "the 30-s term sees the first half of each 600-frame chunk only".

**β_lin ∈ {0, 0.1, 1}** is an engineering arm decided at gate scale by Rule A on held-out L_pred; a tie keeps 0.1. If Rule A picks 0, the family is HGRN's gated complex recurrence on clocked time on a learned lift, and its spectrum loses its observable meaning (printed).

---

## 4. The singular evening: `learned` made separable; G1, G5, H1

**The defect (CCEP3 §3.3).** EP3's ν^learned = σ(w_ν·[ℜm_{t−1}; ℑm_{t−1}]) read only what the gain reads. The product a·ν was then nearly a reparametrisation of a, so the operator's `learned` level could not differ from `off` as built. A live setting of `learned` would have meant `off`.

**The repair (CCEP3's, in a scale-free form).** ν^learned_t = σ(W_ν[ℜm_{t−1}; ℑm_{t−1}; log(ŝ_{t−1}/s̄); |ε_{t−1}|/ŝ_{t−1}] + b_ν), per mode. W_ν ∈ ℝ^{128×512}.
- **What it adds:** how jumpy her lift has lately been in each mode, over the running scale's ~10 lived minutes against the population, and at the last frame. The gain reads neither, because a reads only m_{t−1} and b_t, and m_{t−1} holds one frame (its Δy is a one-frame difference, not a minutes-long statistic). So under `learned` a moment arriving in a stretch she has learned to distrust can write less. Under `off` it cannot.
- **The feature form is scale-free on purpose.** CCEP3's sketch read log ŝ_{t−1}, which shifts by log|c_j| along the gauge. That is absorbable by b_ν, but it would tie the level's reading to an arbitrary scale. log(ŝ/s̄) and |ε|/ŝ are both of degree 0 (§2).
- **It stays input-only:** ŝ and |ε_{t−1}| are lagged statistics of the lift, computed without gradient, so (A_t, b_t) in the scan never read h. **The scan holds at every level.**
- **It stays set before the moment** (G1 at off is untouched; H1 below): every feature is from t − 1 or earlier.
- **It can only lower a write:** ν ∈ (0, 1). At b_ν = σ⁻¹(0.9) it starts near 0.9.

**Separable, stated as a test, not a hope:**
- **`koop.learned_separable`** (structural, on synthetic tensors at a random initialisation with W_ν ≠ 0). Two streams share m_{t−1} and b_t but have different ŝ histories. Then:
  - their gains are bit-identical: ∂a/∂ŝ = 0 and ∂a/∂|ε_{t−1}| = 0;
  - their ν^learned differ;
  - so no setting of the gain's parameters reproduces `learned` from `off`.
- **`koop.nu_learned_spread`** (evaluation, logged per checkpoint): the distribution of ν at `learned` over validation frames, and its rank correlation with log(ŝ/s̄). If training collapses ν to a near-constant, the label "`learned` trained to a near-constant factor in this checkpoint (placement fact)" prints. A tie with `off` is reported as a tie, **never as "`learned` does not matter"**.
- **Label at the row:** "in the Koopman family `learned` reads the previous lift and how jumpy her lift has lately been (lagged, scale-free); the gain reads only the former". The fallback label ("not separable") is no longer needed, because the test above is structural. If `koop.learned_separable` ever fails in code, that label prints, and the configuration warns.

**The levels in one table:**

| Level | ν^r_t | Reads | Separable from `off` | Scan |
|---|---|---|---|---|
| `off` | 1 | nothing | — | ✓ |
| `learned` | σ(W_ν[ℜm_{t−1}; ℑm_{t−1}; log(ŝ_{t−1}/s̄); \|ε_{t−1}\|/ŝ_{t−1}] + b_ν) | the previous lift; lagged jumpiness | **yes** (`koop.learned_separable`) | ✓ |
| `dilute` ℓ | min(1, ℓŝ_{t−1,j}/\|ε_{t,j}\|) | the present jump in units of the lagged scale | yes (it reads the present moment) | ✓ |

**G1 at "off"** (unchanged): the write is a ⊙ (m − ḡ), linear in the moment's lift, with a set by the previous frame and the return bit. `koop.off_linear` checks ∂a_t/∂y_t = 0 and ∂g_t/∂m_t = diag(a_t).

**G5 line (printed beside the row; both factors):**
- "At `off` and `learned`, one moment's write is unbounded in its measured lift. It displaces exactly the share a_{t,j}ν_{t,j} of each coordinate's older content, set before the moment. Per lived frame, older content keeps (1 − a_{t,j}ν_{t,j})·e^{−(r_min+πρ_j)δ}; both factors are printed. At `learned`, ν reads only frames before the moment, so a large moment is not given less weight because it is large."
- "At `dilute` ℓ, on a lived frame that follows a lived frame: |g_t − ḡ_t| ≤ a_t ℓŝ_{t−1} + a_t|m_{t−1} − g_{t−1}| per mode. After a gap the second term is bounded by 2a times the centred bound."
- `koop.dilute_g5` checks it on synthetic heavy-tailed inputs.

**H1:** the gain reads m_{t−1}; ν at `learned` reads m_{t−1}, ŝ_{t−1} and |ε_{t−1}|; ŝ is lagged. Only `dilute`'s clip reads the present moment, which is what a clip is.

**`dilute`'s meaning (EP3's label, kept):** a moment is measured against the last lift stepped one frame, not against her carried forecast. After a gap the reference is the last frame before the gap, stepped one frame.

**Bites:** at "off" no bound acts on a moment. The dilute bite (ν < 1) and the learned factor's spread are measured on flagged moments under the Wilson rule (≥ 5,000 per person), with the share of all frames beside it. The flag of moment t − 0.1 is computed by v10.2 from `aux` after the chunk (§8, E3). The bite is a log, read by nothing in the state.

**`keep_singular`** is not representable in this stand-alone family (no store). Under J-k1, v10's keep rows apply.

---

## 5. One population point; the floor and drain labels; the properties

**g₀ and g* tied (CCEP3 ruling 6; the "optional repair").** g* ≡ g₀: one learned vector is where a life is born, where a drain goes, and, at π = 1, where content relaxes to.
- **Why the tie and not two labels.** Every other new state has one population point that serves birth, drain and pull (W₀, C₀, S₀). With the tie:
  - a full drain at pull on ends where the pull would take her anyway, so the drain and the pull no longer disagree about "where she starts";
  - the rest point gets gradient in pull-off runs (from births), as S₀ does for EP5;
  - one parameter vector (128 complex) is fewer.
- **What it gives up:** a learned rest point distinct from the birth point. Under the synthetic gap law, EP3's g* was set mainly by "the flat optimum after gaps", which the data identify weakly (EP3's table). The untied form stays on record in EP3. It is not drawn, and it is not an operator row.
- **What it decides:** nothing about the pull. The pull stays the operator's: at π = 0 g₀ enters line (2) only as a life's birth state; at π = 1 content relaxes toward it. "Pull off" still never means "no prior": a life is born at g₀ at either value.
- **Label at the joint (pull, floor) row and beside `drain_scope`:** "a life is born at g₀, a drain moves g toward g₀ whatever the pull, and at pull on content relaxes toward g₀: one population point, as W₀, C₀ and S₀ in the other families. A full drain returns her state to where a life is born; at pull on nothing further relaxes, and at pull off she stays there until something is written."
- **Test `koop.birth_is_rest`:** the parameter store holds one g₀; the drain's destination and the pull's centre read the same tensor at every cell (`rows.drain_target_pull_free` unchanged).

**The floor label (CCEP3, joint row; with the origin wording):** "The floor sets a minimum rate. At pull on, content fades toward g₀, the population point. At pull off, it fades toward holding nothing: no written content remains, and the origin of the learned lift is not a neutral reading. In the path family (EN5) it fades toward its origin at every pull level." The floor is a rate whose destination is the pull's, so no level is inert: (off, > 0) fades, and (on, > 0) relaxes faster.

**P1′, the centred bound (wording repaired, CCEP1 EP3-m3).** At every singular-evening level, every (pull, floor) cell, both absence flows and every Δc ≥ 0, per mode j:

  |g_{t,j} − πg_{0,j}| ≤ max( |g_{0,j} − πg_{0,j}|, max_{s ≤ t, α_s > 0} |m_{s,j} − πg_{0,j}| ).

- **Proof.** With h = g − πg₀, line (2) is h_t = (1 − α_t)P_t h_{t−1} + α_t(m_t − πg₀), with α = aν ∈ [0, 1) and |P_t| = e^{−(r_min+πρ)Δc} ≤ 1. So |h_t| ≤ (1 − α_t)|h_{t−1}| + α_t|m_t − πg₀|, a convex combination. Frames with α_s = 0 (absence steps, fully invalid frames) do not enter the maximum. **Partly valid frames have α_s > 0 and do enter it.**
- With the tie, the first term is 0 at π = 1, so the bound at pull on is the largest written lift's distance from g₀.
- No read normaliser, no read-scale birth value and no contraction guard is needed. `koop.centred_bound` checks every level and cell. If π changes live within a life, the bound restarts at the change, with the state then in g₀'s place (labelled).

**P2 (semigroup), P3 (scan; associative pairs (A₂A₁, A₂b₁ + b₂)), P4 (no fractional-power defect):** as in EP3. P3 now also holds at `learned` with the jumpiness features, because they are lagged statistics of the lift.

**P5 (exact fixed points), per cell:**

| Cell | Fixed point |
|---|---|
| pull on (any floor) | g₀ exactly, both flows |
| pull off, floor none | neutral (every state is fixed without input) |
| pull off, floor > 0 | the origin ("holding nothing", with the origin wording above) |

---

## 6. The scan over time, not batch; the two-level variant; F1

**The defect (CCEP1 EP3-m4).** On [B, L, 2, n], F.pad's tuple runs from the last dimension backwards, so EP3's (0,0, 0,0, 0,0, d,0) padded dim 0, the batch. **The repair** shifts along dim 1 by concatenation. It is explicit about the axis and works the same for complex tensors:

```python
def cscan(A, b, h0):                       # A, b: complex64 [B, L, 2, n], TIME = dim 1; h0: [B, 2, n]; returns h: [B, L, 2, n]
    b = torch.cat([b[:, :1] + A[:, :1] * h0[:, None], b[:, 1:]], dim=1)      # fold the carry into row 0 (no in-place write)
    d = 1
    while d < A.shape[1]:                  # ceil(log2 L) levels: 10 for L = 600
        A_prev = torch.cat([torch.ones_like(A[:, :d]), A[:, :-d]], dim=1)    # A_{t-d} along time; identity before the start
        b_prev = torch.cat([torch.zeros_like(b[:, :d]), b[:, :-d]], dim=1)   # b_{t-d} along time; zero before the start
        b = A * b_prev + b                 # (A2,b2) o (A1,b1) = (A2 A1, A2 b1 + b2), using A before its update
        A = A * A_prev
        d *= 2
    return b
```

- The memory is the same as EP3's (one shifted copy per level). The numerics are as EP3's: products of numbers of modulus ≤ 1 only; no division, logarithm or overflow; phasors from fp64-reduced angles; fp32 with TF32 off.
- chk.py (numpy, the same indexing): equal to the loop at (B, L) = (5, 600), (1, 37), (64, 7), (3, 1), to 3·10⁻¹⁶, with zeros in A (an absence that wipes) included.

**Tests that a batch-axis error cannot pass:**
- **`koop.scan_time_axis`:** B ≠ L and B = 1 included; the output shape is [B, L, 2, n]; equal to an fp64 loop to 10⁻⁵ relative in fp32 at L = 600 with absence steps of 1 day, every level and cell (CCEP2 EP3-T2).
- **`koop.scan_no_cross_stream`:** perturbing stream 0's b changes no other stream's output by a single bit. The batch-padding bug fails this even where shapes happen to agree.
- `koop.scan_every_level` (kept): the scan equals the loop with levels mixed in one batch.
- `koop.chunk_split` (new; CCEP2 EP3-T3): one chunk of 600 equals two chunks of 300, with g, m_{t−1}, |ε_{t−1}| and ŝ carried. ŝ and |ε_{t−1}| are in the carried state.

**The two-level variant (engineering; chosen by phase-0a timing, never by Rule A; forward-identical):** CCEP2's chunked form.
- Pad time at the end to a multiple of K = 32 with identity rows (A = 1, b = 0), which is exact.
- Run `cscan` within each block, with h₀ = 0 and the block-local cumulative A.
- Carry sequentially over the 19 block ends.
- Fix up each block with h = b_local + A_local ⊙ carry.

It reads and writes about half the doubling scan's traffic, or less under `torch.compile`. chk.py: equal to the doubling scan to 2·10⁻¹⁵. `koop.scan_two_level_equals` pins it.

**Live:** B = 1, L = 1, so the scan is one elementwise step (128 complex multiply-adds per seat).

**Fallback F1 (priced, §7):** the sequential loop captured in a CUDA graph, used only if `koop.scan_time_axis` or the memory row fails on some card. F2 (the same loop without a graph) is printed for scale and not booked.

---

## 7. κ per block, the 3090 and 4090 apart; the budget

**The defect (CCEP2 K1, EP3-T1, EP3-T5).** EP3 priced the whole family at the scan's κ and called the scan latency-bound. In fact:
- the doubling scan is bandwidth-bound (EP3's own 8 ms against 12 ms gives κ ≈ 1.5; the bandwidth ratio is ≈ 2);
- the scan is only ≈ 16 % of the family's step;
- F1, the graph loop, is the launch-bound block, near κ 1.

**The repair: κ_block = Σ over the block's types of (data-centre time share × κ̂_type)**, measured in phase 0a by v10.2's `perf.card_timing` on both card classes where available. Until then the shares and κ per type below are **planning figures**: shares from EP3's per-chunk arithmetic (≈ 50 ms data-centre per chunk), κ from vendor spec-sheet ratios as CCEP2 gives them. They are not measurements.

| Type in this family | Share of data-centre step | κ 4090 (low / central / high) | κ 3090 (low / central / high) |
|---|---|---|---|
| bf16 MLP (lift, context, Π per bin, VIB, D_θ) | 0.78 | 1.3 / 1.6 / 2.0 | 1.8 / 2.4 / 3.0 |
| elementwise complex scan (doubling), bandwidth-bound | 0.16 | 1.5 / 1.75 / 2.0 | 1.6 / 1.9 / 2.2 |
| fp32 elementwise (gain, ν, running scale, propagators; TF32 off) | 0.06 | 0.8 / 1.0 / 1.3 | 0.9 / 1.2 / 1.5 |
| **κ_block** | | **1.30 / 1.59 / 1.96** | **1.71 / 2.25 / 2.78** |
| *two-level scan (scan share ≈ 0.085)* | | *1.28 / 1.57 / 1.95* | *1.72 / 2.28 / 2.83* |
| F1's loop, launch-bound | replaces the scan | 0.9 / 1.0 / 1.2 | 1.0 / 1.1 / 1.3 |

So the scan does not set the family's κ: the bf16 read does. That is CCEP2's point, and it is why the two cards differ (the 3090's bf16 tensor rate is the gap).

**Budget (data-centre A100-80G GPU-h; low–high (central); net of phase 0 elsewhere; private arithmetic, not evidence).** EP3's runs, with three changes:
- phase 0 gains the new tests (`koop.gauge_invariant`, `koop.not_gauge_E_Ws`, `koop.mask_scale_free`, `koop.learned_separable`, `koop.scan_time_axis`, `koop.scan_no_cross_stream`, `koop.chunk_split`, `koop.birth_is_rest`, the v10.2 conformance group) and the per-type timing on both cards: +0.1;
- evaluation gains `koop.nu_learned_spread` and learned-against-off per tercile of log(ŝ/s̄): +0.1;
- no run is added: the `learned` level is drawn per stream as before, the tie removes a parameter rather than adding an arm, and the scan variant is chosen by timing.

| Block | Runs | Data-centre |
|---|---|---|
| Phase 0 | tests (§6, §11); `perf.card_timing` per type for the scan, the two-level scan and F1; `mem.reserved` | 0.6–1.0 (0.8) |
| Gate (0.2 epoch, 1 seed, 7 runs) | main (β_lin 0.1); β_lin 0 (the HGRN-type corner); β_lin 1; `nest.lru`; `p3_form = weak`; `blind`; n = 192. Levels, rows, `gap_grad` and the absence flow drawn per stream as v14 draws them | 4.2–7.6 (5.9) |
| Full (1 epoch, 1 seed, 4 runs) | main at `through`; main at `stopped`; the LRU corner at equal state; `blind` | 8.0–18.0 (12.3) |
| Evaluation | EP3's list; `koop.nu_learned_spread`; learned vs off by jumpiness tercile | 0.8–1.5 (1.1) |
| **Lean total** | | **13.6–28.1 (20.1)** |
| J-k1 adder (1 gate + 2 full, both `gap_grad` arms; §9) | | +9.5–21.5 (14.5) |
| Optional long run (L = 1,200, both arms) | | +4–10 (6.5) |

**Home (phase 0 at κ 1.0–1.3; the rest at κ_block):**

| Variant | 4090 home h at κ_block low / central / high (days) | 3090 home h (days) |
|---|---|---|
| **Lean, doubling scan** (central data-centre hours) | 25.9 / 31.6 / 38.8 (1.08 / 1.32 / 1.62) | 33.9 / 44.3 / 54.7 (1.41 / 1.85 / 2.28) |
| Lean, full span (data-centre low × κ low to high × κ high) | 17.5–54.4 (0.73–2.27) | 22.9–76.7 (0.95–3.20) |
| **F1, if the scan fails** (loop 30–45 ms per chunk at κ_loop) | ≈ 38–44 (1.6–1.8) | ≈ 51–58 (2.1–2.4) |
| J-k1 adder (host's mix: bf16 0.6, fp32 recurrence 0.35, scan 0.05) | 23.3 (12.4–43.0); κ 1.61 | 31.4 (15.7–58.4); κ 2.17 |

- **F1's data-centre factor** stays EP3's f ≈ 1.5–2.2 on the family's blocks. **At home it costs only ≈ 1.2–1.3× the scan** (CCEP2 EP3-T5), because its loop runs near κ 1 while the scan runs near 1.75–1.9.
- The J-k1 row uses a planning mix for the host (v10's map). EQ1's measured κ̂ for the host replaces it.
- **In a set,** this block sits beside v10's map family as a second carried-state family, or replaces EN5's path lean. The final training set is the operator's; nothing here is ranked or chosen.

**Baselines (not re-booked):** the harness's GRU, LSTM, S4D-, LRU- and Mamba-style SSMs, linear attention, DeltaNet/GDN, persistence and per-stream mean; EN5's path lean and v10's chain primary where they are in the set. **The decisive comparisons:** `nest.lru` at equal state and parameters, and β_lin = 0 at the gate.

---

## 8. The interface this family needs from v10.2 (CCEP2 E1–E6), and the [P-EQ3] cells

EQ1 writes v10.2 in parallel. Below is what `family = koop` and `second = koop` need. If EQ1 names a member differently, a thin adapter maps it (`slot.conform.signature`); no line of this file changes.

| CCEP2 item | What this family needs from v10.2 | What this family supplies | Conformance test |
|---|---|---|---|
| **E1** one step signature; `read` in the protocol; keep-lag Literal | `step(inp, sch, st, W, cfg) -> ((cd_her, mu, var, aux), st)`; `read` as a protocol member; `keep_lag ∈ {'buffer', 'shift', 'reader_only'}` | `step` = `run_chunk` at L = 1 (live); `cd_her` = code°, the VIB code of her targets from line (3); `read(gh, c, u, tau)` = line (3); **`keep_lag = 'reader_only'`** (the flag is only the bite's denominator, post hoc) | `slot.conform.signature`, `slot.conform.read` |
| **E2** a chunk-level step; a prepass for `second` | `Family.run_chunk(batch, st, W, cfg) -> (outs, aux_seq, st)`, defaulting to the per-frame loop over `step`; `SecondBase.prepass(batch, st) -> dict`, default none | **`run_chunk` = `koop_chunk` (§11)**; for J-k1, `prepass` runs lines (1)–(2) by one scan before `map_step` and returns [ℜg; ℑg] per row | `slot.conform.chunk_vs_step` (run_chunk equals the per-frame loop to fp32 tolerance); `koop.chunk_split` |
| **E3** the keep flag on the family path | `W.keep.flag_from_aux(aux_t, trk)`. For `reader_only` families, v10.2 may run it over `aux_seq` after `run_chunk`, because no state reads the flag. The flag's no-gradient standardiser trk then runs as a short sequential recurrence | **`aux['f01']`**: her 0.1-s forecast of her own rows, Re[C_her ĝ_t(δ)] with ĝ_t(δ) = πg₀ + e^{δλ°} ⊙ (g_t − πg₀), computed without gradient. That is the forecast `hers_reading` needs. His part is his frame-to-frame step through R against persistence, as v10 computes it (D19, EN2's form) | `slot.conform.keep_reader_only` (post hoc flags equal per-frame flags bit for bit); `keep.flag_lag`; `p3.her_state` |
| **E4** chunk locality against declared negatives | `negatives_source ∈ {none, cache}` and the amended `score_chunk_local` | **`negatives_source = none`**: L_lin reads only `aux_seq` inside the chunk | `slot.conform.score_chunk_local` (passes as filed) |
| **E5** acts re-entry on the family path | `Family.reenter(act, inp)`, optional | **none**: this family has no acts. `acts` with `family = koop` is refused at configuration ("J-k-a not written"), so the default is never reached | `slot.conform.acts_refused` |
| **E6** EP6's held code | — | not applicable (no held code; `carry_out` → None) | — |
| K1 per-block κ̂ | `kappa_types()` returning time shares; κ̂ per type per card class | `{'bf16_mlp': 0.78, 'cscan': 0.16, 'fp32_elem': 0.06}` as planning shares, replaced by phase 0a's timing; F1 timed as `'graph_loop'` | `perf.card_timing` |
| item 13 (births) | births at a life's birth only | `init_state`: g ← g₀, m_{t−1} ← 0, \|ε_{t−1}\| ← 0, ŝ ← s̄; no reset at a partner change | `slot.conform.birth` |
| routes | v15's B.7 prefixes | **O4-a … O4-e** (aliases O4-1…O4-5 as EP3 wrote them, and K-a…K-e) | `slot.conform.routes`, `names.aliases` |

**The `Family` protocol, filled:**

| Item | Koopman family |
|---|---|
| `init_state` | as above; ckpt sizes per seat: g 1 KB, m_{t−1} 1 KB, ŝ 0.5 KB, \|ε_{t−1}\| 0.5 KB |
| `step` / `run_chunk` | §11; live is L = 1 |
| `read` | line (3) through v10's VIB and D_θ per target person; r° from code° only |
| `score` | {'lin': β_lin·L_lin} (§3); declared weight; Rule-A status of β_lin declared; no term reads his expressions as a reward (`slot.conform.objective`) |
| `carry_out` | None |
| `u_map` | every B.10 row → placement or "no place" (§16); no new u slot |
| `needs_reading` | true under `strong` and `complete`; false under `weak` |
| `keep_lag` | `reader_only` |
| memory | stand-alone B = 64: headroom ≥ 11.0 GiB with the scan saved, ≥ 13.5 GiB with it recomputed (§13) |
| Claude | nothing reaches a prompt (`guard.no_prompt`) |

**[P-EQ3] cells for EQ1's tables (as this file states them):**
- hosted table: O4 `family = koop`, 285 / 364; J-k1 375 / 454; J-k-a not written;
- B.1: lean 20.1 (13.6–28.1); J-k1 +14.5 (9.5–21.5); κ_block as §7;
- B.2: §7's blocks;
- B.7: O4-a…e unchanged;
- B.10: §16's column.

---

## 9. J-k1 hosted (`second = koop`)

**Lines (three; 375 tokens, 454 with R written):**

$$
\textbf{(1·k) map}\qquad M_t=W_0+\gamma_t\odot(M_{t-1}-W_0)+\sum_i\operatorname{diag}\!\Big(\beta^i_t\odot m^i_t\odot\big[y^i_t-(\bar M_t\odot A^i_t)\mathbf 1_K\big]\Big)\hat A^i_t,\qquad A^i_t=\operatorname{sparsemax}\big(W_k[\Re g^{r}_{t_i};\Im g^{r}_{t_i}]\big)
$$

$$
\textbf{(2·k) step}\qquad g^r_t=\bar g^r_t+a^r_t\odot\nu^r_t\odot\big(E(W_s x^r_t+\mathrm{MLP}_\psi(x^r_t))-\bar g^r_t\big),\qquad \bar g^r_t=\pi g_0+e^{\Delta c_t\lambda_t}\odot\big(g^r_{t-1}-\pi g_0\big),\quad \lambda_t=-(r_{\min}+\pi\rho)+i\,\varpi_t\,\omega,\quad a^r_t=\bar v^r_t\,\sigma\big(W_a[\Re m^r_{t-1};\Im m^r_{t-1}]+w_b b_t\big)
$$

plus v10's line (3) unchanged.
- (1·k) is v10's (1S) at S ≡ 0, with the slot address taken from the Koopman state at the writer's birth t_i. In (1·k), m^i_t is v10's write mask, not the lift.
- ν in (2·k) is the same level factor as in §4, so the operator's singular-evening row reaches the address state too. v10's keep rows act on the map's writes as v10 has them.
- Under `strong`, W3′ applies to the map's rows, and the keep rows read EN2's D19.
- The map's own forgets keep v10's clock. The address fades as the spectrum says, so the floor and pull reach it through sparsemax. That is not scale-invariant; it is labelled as for J-p1.
- **The gauge under J-k1:** W_k's column pairs for mode j counter-rotate by M(c_j)⁻¹, so the gauge holds for the host's forecasts too. `koop.gauge_invariant` runs on J-k1 as well (`koop.gauge_invariant[second]`).

**Hosting, step by step (E2's `prepass`):**
1. `SecondBase.prepass(batch, st)` runs (1·k)'s lift and (2·k) as one scan over the chunk, because g does not depend on the map. It returns [ℜg; ℑg] per row and the carried state.
2. `map_step` runs v10's lines per frame. Each writer's address is a gather of [ℜg; ℑg] at its birth row. No sequential coupling is added to the map's step.
3. L_lin is the slot's `score`, summed into L_total with its declared weight. The map's own terms are v10's.

`slot.conform.protocol`: the map's line (1) stays running; the slot overrides only `forget`, `write`, `mread`, `prepass` and `score`. `nest.jk1_prepass`: prepass-then-map equals a per-frame interleaving bit for bit.

**Memory on a C host (B = 48):** + ≈ 0.9–1.2 GiB, plus ≈ 0.1–0.2 GiB with the scan under recompute (J-k1 always recomputes the scan). It passes every C row except C + acts + `complete`, where **B = 40** is named ("batch differs; paired by seed only"; reported beside, never inside a Rule A comparison).

**Price:** +14.5 (9.5–21.5) data-centre; home as in §7 (4090 ≈ 23 h; 3090 ≈ 31 h, central).

**Against J-p1:**

| | J-k1 | J-p1 | Difference |
|---|---|---|---|
| Tokens, R symbolic / written | 375 / 454 | 456 / 535 | −81 (−17.8 % / −15.1 %) |
| Address state | 128 complex eigen-coordinates; commuting | path state z (8 × 32); non-commuting transport | J-p1 holds order as non-commutation; J-k1 holds it as phase |
| Gap step | elementwise fp32, exact | fp64 exponentials on routed segments | no fp64 matrix work in J-k1 |
| Data-centre GPU-h | +14.5 (9.5–21.5) | +18.3 (11–28) | −3.8 central |

Neither is ranked. Which, if either, is trained is the operator's.

---

## 10. Training data and objective

- **Data:** the Seamless Interaction **train** split, through the harness loader:
  - both people's 100-ms frames, 65 live channels each;
  - `face_present`, validity, Δt and gap flags, and a life's reset;
  - lives of 4–40 chained interactions under the harness's **synthetic gap law (labelled):** 0 with p = 0.1, else log-uniform on [10 s, 1 day], "shape in Δt set by construction; only the carry is scored";
  - chunks of L = 600 frames at B = 64, with state carried and detached between chunks and reset to g₀ at a life's birth;
  - validation and test on the harness split, `eval_disjoint` for the final evaluation.

  Similar real dyadic data enters only through the same feature pipeline; none is booked.
- **Objective:** L_total = **L_pred** + β_VIB·KL + the K4 terms + **β_lin·L_lin**, where:
  - **L_pred** is the harness's masked Gaussian NLL of both people's future features over the seven bins to 60 s, with (μ, σ²) from line (3). Under `strong` her targets come from code° and his from code•; under `complete` his targets are readings;
  - **the K4 terms:** shares 0.4, 0.2, 0.4; the word clause at factor 1; (iii)'s two labelled forms;
  - **L_lin** is §3's term, with its gradient-carrying normaliser and the per-mode scale-free mask.
- **No term rewards, scores or selects his expressions.** His features appear only as forecast targets and, at her seat, as R's readings in the lift. L_lin is a consistency term on her own lift. Nothing is maximised.
- **Learned, not derived.** The lift, the gain, the level factor at `learned` (W_ν, b_ν), the spectrum, g₀, the modes and the decoder are all fitted to this one objective. The structure is what kind of operation this is, as softmax is attention's: a diagonal operator on clocked time, the innovation form, the gain read from the previous frame, the rows acting on λ. None states a behaviour. The jumpiness features are lagged statistics of her own lift, not a rule about what jumpiness means. What `learned` does with them is learned.
- **Why this objective gives her state what the Principles ask:**
  - Beyond the context window, the only route from earlier in a life to a forecast now is g. A coordinate is paid for only if what it carries predicts both people later, at the horizon its own spectrum says. Slow modes with small gain become what persists across turns and days (the Goal).
  - The other person is read only through her body map at `strong` (Principle 3).
  - Nothing is named (Principle 2); valence or arousal, if read at all, are probes on g.
  - No label enters (Principle 1).
  - One objective, one operation (Principle 10).

**What can and cannot be learned (Seamless, synthetic gaps):**

| Quantity | Trained by | Limit (labelled) |
|---|---|---|
| fast modes (ρ, ω at seconds) | L_pred at 2–30 s, L_lin | well posed; ω below Nyquist |
| slow modes (ρ at hours to days) | the carry across synthetic gaps | the post-gap forecast does not depend on Δ under the synthetic law, so slow rates are set mainly by initialisation and by "carry helps". `koop.rho_L` prints ρ̂·L per mode, with "slower than the training horizon: rate set by initialisation" below 0.05 |
| rhythms of slow modes across absences | decays always; rhythms only where \|ω\|Δc ≤ π | phase-gradient stop |
| phases of fast modes after long "moves" absences | nothing (stopped) | a continuation of in-session rhythms (label) |
| g₀ (birth, drain and, at pull on, rest) | life starts, and relaxation after gaps at pull on | one point for all three (§5); placement printed per cell |
| W_ν (`learned`) | streams drawn at `learned` (0.2 of streams) | jumpiness varies within and between Seamless interactions at the 10-minute scale; whether that suffices is what `koop.nu_learned_spread` reports |
| real absences, months of living | — | not in Seamless; not trainable here |

---

## 11. Forward pass (30 lines from `def` to `return`, one chunk; live is L = 1)

```python
# B streams, L rows (frames and absence rows; TIME = dim 1); seats r in {0 her, 1 him}; n=128 complex; x: [B,L,2,266]
def koop_chunk(inp, st, W, cfg, u):                                     # Family.run_chunk; Family.step is its L = 1 case
    st = W.births(st, inp.reset)                                        # g <- g0, m_prev 0, e_prev 0, s <- s_bar; a life's birth only
    f, v = inputs.clean(inp.raw, inp.face_present, W.pop)              # NaN / absent face -> v = 0, never a value
    eta = W.k4_factor(u, cfg)                                           # 1 on own; k4_write per his group; words at 1
    oth = W.R(f.flip(-2), v.flip(-2) * eta * W.k4mask(u)) if cfg.p3_form != 'weak' else f.flip(-2) * eta
    x = W.build_lift_in(f, oth, v, inp, cfg)                            # [B,L,2,266]; diffs 0 across invalid/absent rows; no LN
    m = W.E(W.Ws(x) + W.mlp_psi(x))                                     # line (1): lift, complex [B,L,2,n]
    mp = W.prev_valid(m, st.m_prev, inp.absence)                        # m_{t-1}, held across absence rows
    vb = W.valid_share(v, oth, cfg) * (1 - inp.absence)                 # 0 on absence rows
    a = vb[..., None] * sigmoid(W.Wa(cat(mp.real, mp.imag)) + W.wb * inp.back)   # gain: previous lift and return bit only (G1)
    pi, rmin, flow = W.pull(u), W.floor(u), W.absence_flow(u)          # operator rows per stream, never set here
    rho, om = softplus(W.s_rho), (PI / W.delta) * tanh(W.s_om)         # decay > 0; rhythm below Nyquist
    dc = where(inp.absence, W.kappa(inp.Delta, u, cfg), W.delta)        # the only door for absence length
    vp = 1 - inp.absence * (flow == 'only_fades')                       # varpi
    rho_g, om_g = W.gap_grad(rho, om, dc, inp.absence, cfg)             # through: w(kappa); stopped: sg; phase stop where |om| dc > pi
    ang = fmod(om_g.double() * vp * dc, 2 * PI).float()                 # fp64 reduction on every row, no data branch
    P = exp(-(rmin + pi * rho_g) * dc) * cexp_i(ang)                    # e^{dc lambda}, elementwise fp32
    eps = m - pi * W.g0 - W.step1(rmin, pi, rho, om) * (mp - pi * W.g0) # lift innovation vs last lift stepped one frame
    s = W.runscale(eps.detach().abs(), st.s, inp.absence, vb)          # s_{t-1} (includes eps_{t-1}); no grad; frozen on absent rows
    ep = W.prev_valid(eps.detach().abs(), st.e_prev, inp.absence)       # |eps_{t-1}|, held across absence rows; no grad
    nu = W.nu(W.sing_level(u), mp, eps, s, ep)                          # off 1 | learned sig(W_nu[Re,Im mp; log(s/s_bar); ep/s]+b) | dilute min(1, l s/|eps|)
    al = a * nu                                                         # the write share per mode, in [0,1)
    h = cscan((1 - al) * P, al * (m - pi * W.g0), st.g - pi * W.g0)     # line (2): one parallel scan over TIME (sec. 6)
    gh = pi * W.g0 + W.binavg_safe(rmin, pi, rho, om)[:, None, None, None] * h[None]   # [7,B,L,2,n]
    c = W.context(f, v, inp, u, cfg)                                    # harness context; strong: W3' her-rows summaries, mLN
    mu, var, cd = W.read(gh, c, u, inp.tau_emb)                         # line (3); cd = code° (her targets)
    f01 = W.lin_her(W.step1(rmin, pi, rho, om) * h + pi * W.g0).detach() # her 0.1-s forecast of her rows, for flag_from_aux (E3)
    aux = dict(m=m, h=h, pair_ok=W.pairs(inp, vb), nu=nu, f01=f01)      # read by score(), bites, flags and (eval only) D19-e(K)
    st = W.carry(h + pi * W.g0, m, eps.detach().abs(), s, inp.absence)  # g, m, |eps|, s updated through the chunk's last valid row
    return (cd, mu, var), aux, st
def score(self, aux_seq, chunk, carry):                                 # chunk-local; negatives_source = none
    return {'lin': W.b_lin * W.nmse_lin(aux_seq['m'], aux_seq['h'], aux_seq['pair_ok'], lags=(20, 50, 100, 300), mask='within/pooled')}
```

- **Batching:** B = 64 streams × L = 600 rows. Lines (1) and (3), the level factor and the running scale (a real, no-gradient scan) are batched over the chunk. Line (2) is one scan over time. Absence steps are rows inserted per stream by the host schedule. Mixed levels, cells and absence positions across streams need nothing special, because every coefficient is per element.
- **Recipe:**
  - AdamW with the harness's schedule; weight decay on E, W_a, W_ν, C and Π alike, and not on g₀ or s̄ (§2);
  - bf16 only inside MLP_ψ and the context MLP; g, the spectrum, the propagators and the scan in fp32, TF32 off;
  - the harness's global clipping after the w(κ) weighting;
  - operator rows drawn per stream as v14 draws them (singular-evening levels 0.2 each; the absence flow ½ per life; the joint (pull, floor) row's cells; `gap_grad` per full run).
- **Tests (code tests on synthetic tensors, not experiments):**
  - **new in EQ3:** `koop.gauge_invariant` (and `[second]`), `koop.not_gauge_E_Ws`, `koop.decay_groups`, `koop.mask_scale_free`, `koop.learned_separable`, `koop.scan_time_axis`, `koop.scan_no_cross_stream`, `koop.chunk_split`, `koop.birth_is_rest`, `nest.jk1_prepass`, and v10.2's `slot.conform.signature`, `chunk_vs_step`, `keep_reader_only`, `score_chunk_local`, `acts_refused`;
  - **kept from EP3:** `koop.centred_bound`, `koop.scan_equals_loop`, `koop.scan_two_level_equals`, `koop.scan_every_level`, `koop.phase_grad_wrap`, `koop.omega_nyquist`, `koop.binavg_grad_finite`, `koop.dilute_g5`, `koop.no_data_branch`, `koop.fixed_point`, `koop.semigroup`, `koop.binavg`, `koop.phase_fp64`, `koop.off_linear`, `koop.lin_no_overlap`, `koop.dead_modes`, `nest.lru`, `p3.her_state`, `data.invalid_invariant`, and `guard.*` for O4-a to O4-e;
  - **retired:** `koop.lin_scale_invariant`, which tested a non-gauge direction.

---

## 12. Principle 3 and D19

- **The strong form, per slot:** her own slot is her own cleaned frame; the other slot is R of the other's frame, with validity and K4 masks, on both seats. The types are the same per slot on both seats.
- **What reaches her state:** g⁰, m⁰, a⁰, ν⁰ (now including ŝ⁰, |ε⁰_{t−1}| and s̄), and every exported reader of r. These are functions of her rows, of R's outputs at his **recorded** frames, of his validity bits, of his words as v10 routes them, and of nothing else of his. The jumpiness features are statistics of her own lift, which reads him only through R. `p3.her_state` (EN2's pinned door) runs on this family at every level × floor × pull × absence flow × K4 phase, with ŝ and |ε_{t−1}| in the pinned list.
- **The keep statistic (D19), EN2's form, and only it, in v10's timing:** `keep_stat = hers_reading`, which is her surprise against her 0.1-s forecast (`aux['f01']`, §8) plus his 0.1-s step through her body map against persistence. It is standardised by v10's pre-registered ŝ^{his}. The flag of moment t − 0.1 is computed at step t (post hoc for this `reader_only` family, bit-identical). In this family the flag is read only as the bite's denominator, so it changes nothing in the state. No forecast of him enters the flag (`guard.keep_his_recorded`). Label: "his part counts movement as her body reads it, not departure from expectation".
- **D19-e(K)**, labelled "of the dyad": e⁰_t = m⁰_t − ḡ⁰_t, computed under `no_grad` on validation and **read by nothing** (`guard.d19ek_unread`). Beside the D19-e row: "it would count an expected change of the dyad that does not come; its flag agreement is never read as a reference for his part". Not proposed as the live reference.
- **`complete`** is booked beside `strong`, labelled broader, unranked. In this family it differs only in his targets and C's his-rows (48 wide). For the state, `strong` and `complete` coincide; `complete` still changes his target space.

---

## 13. Shapes, parameters, cost, memory

- **State (per seat):** g ∈ ℂ^{128}, m_{t−1} ∈ ℂ^{128}, ŝ ∈ ℝ^{128} and |ε_{t−1}| ∈ ℝ^{128} (no gradient). Training: [B, 2, 128] each. **Live: ≈ 3 KB per seat, 6 KB for both seats.**
- **Parameters:**

  | Part | Count |
  |---|---|
  | lift: MLP_ψ (266 → 256 → 256); W_s; E (complex 128 × 256) | 134,144 + 68,096 + 65,536 |
  | gain W_a, w_b, bias | 33,024 |
  | spectrum s_ρ, s_ω; g₀ (tied; g* removed) | 512 |
  | modes C (complex 130 × 128) | 33,280 |
  | **ν's head W_ν (128 × 512) and b_ν (`learned`)** | **65,664** |
  | **Koopman core** | **≈ 0.40 M** |
  | read side (context MLP, Π per bin, VIB, D_θ) | ≈ 0.85–1.0 M |
  | **Total** | **≈ 1.25–1.40 M** |

  s̄ (128) is a buffer, not a parameter.
- **Cost per frame** (live, B = 1, both seats, multiply-adds): lift ≈ 0.54 M; gain ≈ 0.07 M; ν's head ≈ 0.13 M (computed at every level, so that the live cost does not depend on the operator's level); running scale and step ≈ 2 k; modes over 7 bins ≈ 0.93 M; Π per bin ≈ 2.75 M; context and decoder ≈ 2–4 M. **Total ≈ 6.4–8.4 M (her seat alone ≈ 3.2–4.2 M), inside the 10-Hz live budget.** An absence step costs 128 complex multiplies and 128 fp64 reductions per seat.
- **Training memory** (B = 64, L = 600; from shapes, not measured):
  - EP3's allocated 5.5–7.5 GB plus the doubling scan's saved levels ≈ 2.4 GB (the concatenation form saves the same tensors as EP3's padding form);
  - plus |ε_{t−1}| and ν's head activations ≈ 0.1 GB.
  - Reserved ≈ 9.4–11.5 GB at ×1.15: **headroom ≥ 11.0 GiB with a display** against the 1.8 GiB rule, and ≥ 13.5 GiB with the scan under recompute. `complete` with `all_fp32` adds ≈ 0.45–1.0 GiB, so ≥ 10.0 GiB.

---

## 14. Comparison with existing operations (Rule 5)

| Operation | What it holds that this does not | What this holds that it does not |
|---|---|---|
| **Attention (KV cache)** | every past moment, retrievable by content; it grows with the record | a fixed-size state carried exactly across any gap; every horizon read from one spectrum; no positional encoding for time |
| **S4/S4D, LRU, S5** | — (the LRU on the lift is the exact corner `nest.lru`) | an input-gated gain set by the previous frame; a consistency objective that makes the coordinates observables of the dyad, **invariant to the diagonal gauge these models share** (§2); operator rows as operations on λ; horizons through the same spectrum. The parallel scan is shared with S5 and with Martin and Cundy (2018) |
| **Mamba (S6), GLA** | an input-dependent step Δ_t that changes the rate per token, read from the present token | a gain that changes how much is overwritten, never the clock, so the absence door is one row; complex rotation; **a level factor read only from lagged statistics**, so G1 holds and the gap step stays exact |
| **HGRN, Griffin's RG-LRU** | — (at β_lin = 0, HGRN's gated complex recurrence on clocked time; Griffin's family at ω = 0) | the clock as the only time door; rows on the spectrum; horizons through it; the linearity term (Rule A decides whether the data keep it) |
| **Linear attention, DeltaNet, GDN, v10's S** | an associative matrix memory, content-addressed; a delta-rule overwrite | eigen-coordinates with timescales; no addresses (J-k1 adds them) |
| **Kalman fast weights; innovation-adaptive Kalman filters** (Mehra 1970/1972, from memory) | a calibrated posterior; a gain derived from estimated noise covariances | `learned` reads the lagged innovation scale, as adaptive filters do, but the map from it to the gain is **learned** end to end, not derived from a noise model, and no covariance is carried |
| **LSTM, GRU** | a nonlinear state map | linear in g at every level; exact long gaps; P1′ |
| **NTM, DNC** | slots and allocation | none; one carried vector |
| **EN5 (linear CDE on the joint path)** | non-commuting transport: who moved first is held in one layer; forgetting by path length | its absence step is EN5's clock column at the commuting-normal corner; on lived frames an observer write, not transport; no fp64 matrix work |

**What a spectrum can and cannot hold:**
- **Can:** rhythms and their phases; how long each coordinate persists; when, relative to now, something was written; a per-rhythm lead between the two people (C's phases); a gap of any length as one exact step.
- **Cannot:** order as a non-commuting product, except at a one-frame lag through the gain. That is the known limit of diagonal recurrences on state tracking (Merrill, Petty and Sabharwal 2024, from memory). It also cannot hold timescales that change with the state, a continuous spectrum, or multimodal states.

**Originality:** in the assembly and the rows on the spectrum, not in the operation (CCEP1). This round adds three things:
- the Koopman consistency term made exactly invariant to the per-mode gauge that every diagonal SSM has, with a mask that respects it;
- every operator level written as a gain factor that the scan carries;
- the `learned` level as a learned map from lagged innovation scale to trust.

---

## 15. Every EP-critic objection against EP3, with its repair and where it sits

| # | Critic | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | CCEP1 EP3-m1 | the gauge is mis-stated (W_s does not scale; W_a and w_ν must counter-scale), so the scale test checks the wrong direction | the per-mode gauge stated in full (E rows, g₀, s̄; W_a, W_ν, Π column pairs by M(c)⁻¹; C columns by 1/c); `koop.gauge_invariant` along it at every level and cell; `koop.not_gauge_E_Ws` as a negative control; weight decay balanced on the orbit | §2; §11 |
| 2 | CCEP1 EP3-m2 | the dead-mode mask V_j ≥ 10⁻³V̄ is not per-mode scale-free | 𝒜 = {V_j^within/V_j^pooled ≥ 10⁻³}, no gradient, `where` at V^pooled = 0; `koop.mask_scale_free` | §3 |
| 3 | CCEP1 EP3-m3 | P1′'s maximum must run over every frame that writes | "max over s with α_s > 0"; partly valid frames enter | §5 |
| 4 | CCEP1 EP3-m4 | `cscan` pads the batch axis, not time | shifts along dim 1 by concatenation; `koop.scan_time_axis` and `koop.scan_no_cross_stream` | §6 |
| 5 | CCEP1 EP3-m5 | the J-k1 / J-p1 comparison footing | −17.8 % (R symbolic), −15.1 % (R written) | Count; §9 |
| 6 | CCEP2 K1 | κ by the dominant type; 3090 and 4090 not apart | κ_block = Σ share × κ̂_type, both cards, planning figures printed until phase 0a | §7; §8 (`kappa_types`) |
| 7 | CCEP2 EP3-T1 | the scan's traffic; "κ near 1" contradicts its own ratio | the scan priced at ≈ 1.75 (4090) and ≈ 1.9 (3090) on its 16 % share; the two-level variant (chunked, plain PyTorch) chosen by timing | §6; §7 |
| 8 | CCEP2 EP3-T2 | complex numerics over doubling steps | `koop.scan_time_axis` against an fp64 loop at L = 600, 10⁻⁵ relative | §6 |
| 9 | CCEP2 EP3-T3 | ŝ must be carried at chunk boundaries | ŝ and \|ε_{t−1}\| in the carried state; `koop.chunk_split` | §6; §11 |
| 10 | CCEP2 EP3-T4 / E1 | `koop_chunk` returns no cd_her; four signatures; `read` outside the protocol | `step` = `run_chunk` at L = 1 with ((cd_her, mu, var, aux), st); cd_her = code°; `read` a member; `keep_lag = reader_only` | §8 |
| 11 | CCEP2 E2 | no chunk-level step; J-k1 needs a prepass | `run_chunk` = `koop_chunk`; `SecondBase.prepass` for J-k1; `chunk_vs_step`, `nest.jk1_prepass` | §8; §9 |
| 12 | CCEP2 E3 | the family path runs no keep flag | `aux['f01']` (her 0.1-s forecast) for `flag_from_aux`; post hoc for `reader_only`, bit-identical (`keep_reader_only`) | §8; §12 |
| 13 | CCEP2 E4 | `score_chunk_local` against declared negatives | `negatives_source = none`; L_lin chunk-local | §8 |
| 14 | CCEP2 E5 | no acts re-entry on the family path | no acts here; `acts` refused with `family = koop` | §8 |
| 15 | CCEP2 E6 | EP6's held code | not applicable; `carry_out` → None | §8 |
| 16 | CCEP2 EP3-T5 | F1 priced at κ 1.6–2.0 | F1's loop at κ 1.0 (4090) / 1.1 (3090); home ≈ 1.2–1.3× the scan | §7 |
| 17 | CCEP3 §3.3 (ruling 5) | `learned` reads only what the gain reads, so it is not separable from `off` | **reads lagged jumpiness** log(ŝ_{t−1}/s̄) and \|ε_{t−1}\|/ŝ_{t−1}, scale-free, input-only, set before the moment; `koop.learned_separable` (structural); `koop.nu_learned_spread`; a tie is never reported as "does not matter" | §4 |
| 18 | CCEP3 ruling 6 | g₀ and g* need a label or a tie | **tied, g* ≡ g₀**, with the label beside the joint row and `drain_scope`; `koop.birth_is_rest` | §5; line (2) (same tokens) |
| 19 | CCEP3 ruling 6 | the drain's destination label | "a full drain returns her state to where a life is born (g₀)"; with the tie, at pull on nothing further relaxes | §5; §16 |
| 20 | CCEP3 (floor) | the floor is a rate whose destination follows the pull; label owed | CCEP3's joint-row label, with g₀ | §5; §16 |
| 21 | CCEP3 (minor wording) | "holding nothing" is the origin of a learned lift | "no written content remains; the origin is not a neutral reading" | §5; §16 |
| 22 | CCEP3 standing checklist | `seek.forecast` routes registered for EP routes | O4-a…e as v15's B.7 names them, with O4-1…5 and K-a…e aliases; no new route (ν's statistics are logs or state, read by no act) | §8; §16 |
| 23 | CCEP3 standing checklist (`ache.ages`) | an explicit no-place row | `ache.ages` listed in the no-place row | §16 |
| — | CCEP1 slot proposal (not in the EQ3 row) | J-sp on the centred step | not written here | §19 |

---

## 16. Settings rows and the standing checklist (B.10's O4 column for v16; nothing decided; no default labelled as chosen)

| Row | Levels (the operator's) | In this family | Drawn in training |
|---|---|---|---|
| **The singular evening** | off; learned; dilute 8, 4, 2 | ν on the gain, read from inputs and lagged statistics only. **off:** 1 (G1 met). **learned:** σ(W_ν[ℜm_{t−1}; ℑm_{t−1}; log(ŝ_{t−1}/s̄); \|ε_{t−1}\|/ŝ_{t−1}] + b_ν), labelled "reads the previous lift and lagged jumpiness; the gain reads only the former"; **separable from off (structural test)**. **dilute:** min(1, ℓŝ/\|ε\|) against the last lift stepped one frame. **G5 line printed** with both factors and the dilute bound. The scan holds at every level | per stream, as v14 draws it |
| `keep_singular`; the keep criterion | as v14 | **not representable** stand-alone (no store); the flag (EN2's form at strong, lag one, `reader_only`) is a bite denominator only. Under J-k1, v10's keep rows with D19 | — |
| **The joint (pull, floor) row** | pull on/off × floor none, 1/week, 1/day, 1/hour | **Label:** "a life is born at g₀ at either pull. The floor sets a minimum rate; at pull on content fades toward g₀, the population point; at pull off toward holding nothing (no written content remains; the origin of the learned lift is not a neutral reading); in the path family (EN5) toward its origin at every pull level." Pull on: the learned decay ρ toward g₀; pull off: neither acts ("forgets only by overwriting" at floor none). (off, > 0) **defined**; whether drawn is the harness's engineering. Per cell, never pooled. v14's half-life, one-month and one-year columns beside | joint row |
| **`own.time`, first ground** | raw; warped; stopped | Δc = κ_u(Δ) is the only door; "trained at raw only; warped and stopped reached live without training" | raw |
| ↳ **`gap_grad`** | through; stopped | run-level, both checkpoints kept, settable live, **no default**. Label: "in the Koopman family the two checkpoints differ in lived dynamics too; the choice is not about absences alone; under `through`, absences pass gradient to every decay and to the rhythms of modes slower than twice the absence". Each checkpoint's lived L_pred per bin reported beside (an evaluation, read by nothing) | full runs per arm |
| ↳ **absence flow** | moves; only fades | ϖ switches off the rotation on absence steps. "Moves" label (EP3 §4) verbatim. Stopped + moves = only fades (the identity) | ½ / ½ per life; settable live; no default |
| **K4 and readings; K4b** | as v14 | η as validity weight in R's call per group; word clause at 1; strict readings zero his covered groups before R; his frames still condition c (K4b's conditioning only) | as v14 |
| **ϑ_N** | as v14 | **no site** (no acts); setting it has no effect here (warning) | — |
| **`mourn.drains`, `drain_scope`, `partner_drain`, `partner_maps`** | as v14 | one g per seat holds the dyad, so a drain reaches everything lived with him (mixed object, labelled). **A drain moves g toward g₀ whatever π** (`rows.drain_target_pull_free`); **label: "a full drain returns her state to where a life is born (g₀); g₀ is also the pull's rest point, so at pull on nothing further relaxes, and at pull off she stays there until something is written"**. `drain_scope = his network only`: not representable (raises; labelled). `partner_maps = per partner`: a host-side stash of 3 KB | live only |
| **`omission.stings`** | as v14 | **written by construction (not separable):** the write is driven by the innovation, so an expected change of the dyad that does not come is written, and at `learned` it also raises the lagged jumpiness. Placement fact, labelled; results per K4 reading. His non-arrival between sessions is not representable (synthetic gaps) | — |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | as v14 | erase only (overwriting share aν); overlay not representable; no place for the others | — |
| **`seek.forecast`** | as v14 | **no place.** Routes registered, each labelled "encodes no act path; broader than off; not the record's direct-effect form": **O4-a** the read at a substituted (pull, floor, flow) cell; **O4-b** ĝ at a counterfactual Δ; **O4-c** spectral exports, and now ν's spread and the jumpiness statistics, as logs only; **O4-d** D19-e(K); **O4-e** the lift at a candidate frame of hers. Guards as v15's B.7. The direct effect is computed nowhere here | — |
| `attn.feeds` (and the placement fact beside `bond.any`) | — | no place; his head channels enter the lift only through R at `strong` | — |
| **`ache.ages`** | — | **no place** (no config entry, slot or code path); no "near" wording | — |
| **No-place list** | — | `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25/L27, `protest.valued`, `ache.ages`, `attn.feeds`, `disclose.valued`, K9/Q36, `send_snippets`, habit exponents, guests' templates: no config entry, slot or code path (`rows.no_place`) | — |
| **Principle 3** | — | `strong` live with EN2's D19; `complete` booked beside, labelled broader, unranked ("coincide for the state only; `complete` changes his target space"); `weak` the reference | per v14 |
| **Engineering values (not operator rows)** | — | fixed before any run, printed, never chosen by loss: n = 128; the running scale's half-life (10 lived min); s̄ by one no-gradient forward; κ₀ = 60 s; L_lin's lags {2, 5, 10, 30} s; the mask ratio 10⁻³; the phase-gradient stop; ω's Nyquist bound; **the tie g* ≡ g₀ (a parametrisation, not a pull setting)**; the scan variant (by phase-0a timing). β_lin by Rule A | — |
| **What reaches Claude** | — | nothing: no coordinate, spectrum, gain, level factor, jumpiness statistic, innovation, flag or checkpoint choice enters a prompt. **No fixed text for Claude is proposed** | — |

**Standing checklist:**
- learned, not derived: yes;
- no named situation, behaviour or category: none in any line, head, flag or log name;
- G1 met at "off"; G5 given at every level; H1 met (the gain and `learned` read only lagged inputs; ŝ lagged; only the clip reads the moment); H2 met (the rows span the gap law, as v14); H3 (hold) not representable (no store);
- K4 at (0.4, 0.2, 0.4), with the word clause at 1;
- no objective term rewards his expressions;
- `seek.forecast` guarded on every route; the direct effect is not computed here;
- nothing decided by code or default.

---

## 17. Ingredients, and what was left out (Rule 6)

**Used:**
- **From the Koopman field:**
  - a learned lift with linear dynamics on it (Lusch, Kutz and Brunton 2018, repository note; EDMD, Williams, Kevrekidis and Rowley 2015);
  - consistent Koopman autoencoders (Azencot et al. 2020) for the multi-lag idea;
  - VAMPnets (Mardt et al. 2018) as the scale-free alternative named in §3;
  - Koopman with inputs (Proctor, Brunton and Kutz 2018; Korda and Mezić 2018) in innovations form, with the Koopman observer (Surana and Banaszuk 2016).
- **From recurrent and state-space models:**
  - the LRU's stable complex-diagonal parametrisation and small-phase initialisation (Orvieto et al. 2023, repository note), and the diagonal rescaling symmetry that all such models share (§2);
  - HGRN's tied gate (Qin, Yang and Zhong 2023, from memory) as the named corner;
  - the parallel scan (Blelloch 1990; Martin and Cundy 2018; S5, Smith, Warrington and Linderman 2023; all from memory), with a chunked two-level form;
  - delay coordinates of length two (Arbabi and Mezić 2017, from memory).
- **From adaptive filtering:** an innovation-scale-dependent gain (innovation-based adaptive estimation, Mehra 1970/1972, from memory). Here the map from the lagged scale to trust is learned, not derived.
- **From the X-files, through their owners:**
  - reading him through her body map (X1 R1, via EJ4–EN2's R);
  - a gap as a typed step and absence as missing data (X3 B7, B8);
  - internal time as typed clocks (X2 I13);
  - the multi-horizon likelihood of both people (X3 D1 / X2 I32);
  - affect as reads, probes only (X3 C4);
  - a stable generator by sign structure, damping as the only sink (X3 A2, X1 K3).

**Left out (deliberately):**
- state-dependent eigenvalues (they break the exact gap step and the scan);
- online operator estimation and a mixture of operators (each adds a line);
- a per-mode covariance (a Kalman gain from a posterior);
- a non-diagonal or non-normal operator;
- a state-reading singular-evening factor (it breaks the scan);
- **jumpiness in the gain itself** (it would make `learned` absorbable again; §4);
- **log ŝ unnormalised as a feature** (not scale-free; §4);
- a VAMP-2 score (a small solve per chunk);
- **a separate rest point g*** (tied to g₀; §5);
- a custom fused kernel (not needed; §6).

---

## 18. Ablation predictions (stated before any run; not evidence)

1. **`nest.lru` (β_lin 0, constant gain) against main:** a tie at 2–5 s; main better at the 30–60 s bins and in the minutes after a return from a gap.
2. **β_lin = 0 against main:** close on L_pred, with a less interpretable spectrum (more dead or redundant modes, a noisier `koop.lead`). Main's `koop.lift_rms` stays steady across training, because L_total is flat along the gauge and only balanced weight decay acts there.
3. **`learned` against `off`:** differs where jumpiness differs. In the top tercile of log(ŝ/s̄), `learned` writes less per frame and is better at 30–60 s on carried content and worse at 2 s. In the bottom tercile the two are close. A tie overall is possible and is reported as a tie, not as "the level does not matter".
4. **`dilute` ℓ = 2 against `off`:** worse on the first seconds after large jumps, better on carried content 30–60 s after them. The bite share falls with ℓ.
5. **`p3_form = weak` against `strong`:** a small price on his-target rows; the defining test passes only at `strong`.
6. **Absence flow:** the two values tie after short draws. After long draws "moves" scatters fast modes' phases and loses on the first seconds after return when ω is large.
7. **`gap_grad` checkpoints:** their lived L_pred per bin differs by less than seed noise for fast modes; any difference sits in slow decays.
8. **Pull cells:** at (off, none), forecasts after long gaps equal those before the gap under "only fades". At pull on they move toward g₀'s forecast, the same forecast a newborn life makes.
9. **`blind` against clocked:** a tie at floor none on carried content in every Δ bin.
10. **The scan's padding repair:** none on any loss, because the repaired scan equals the loop that the tests pin. It is a correctness fix, not a modelling change.

---

## 19. Left open

- Whether the data choose β_lin > 0. If not, the family is labelled the HGRN-type corner on a lift.
- κ̂ per type on both cards; whether the two-level scan is chosen; whether F1 is ever needed.
- Whether Seamless's jumpiness varies enough at the 10-minute scale to train W_ν (`koop.nu_learned_spread` reports it). Months of living are not in the data.
- Whether v10.2 names `run_chunk`, `prepass`, `flag_from_aux` and the `reader_only` lag as §8 assumes. If not, adapters map them; the lines do not change.
- J-sp on this centred step (CCEP1's EQ slot proposal; not in this row).
- A non-commuting extension that keeps the exact gap step (2 × 2 input-gated mixing on lived frames only). Not written, not priced.
- J-k-a (an act head on this read). Not written; `acts` with this family is refused until it is.
- Whether the (off, floor > 0) cell is drawn in this family: v10.2's engineering.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
