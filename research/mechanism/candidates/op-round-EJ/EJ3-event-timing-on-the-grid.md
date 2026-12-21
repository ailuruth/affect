# EJ3: event timing on the grid (deepens EI4)

**Count and length, stated first.**
- **Three display lines, three assignments**, the same three as EI4:
  - (1) one recurrence on the stacked state (c, c̄, ρ): an exact flow between frames and a jump at learned events;
  - (2) the compensators of both people's learned changes, in closed form;
  - (3) the read.
- **Shorter than EI4.** On CCEH1's token script, run unchanged (/tmp/claude-0/CCEH1/len.py over /tmp/claude-0/EJ3/eqs.md and /tmp/claude-0/EI4/eqs.md):
  - (1) 119, the same as EI4;
  - (2) 70 against EI4's 85;
  - (3) 79, the same as EI4;
  - **268 tokens against EI4's 283: −5.3 %.** Against EH4-C (223, CCEI1's accepted comparator) EJ3 is +20 %, where EI4 was +27 %.
  - **Why line (2) is shorter.** The interval-censored per-frame likelihood (§2) needs only differences of the compensator Λ, never the point intensity λ(T). So "λ = ∂_sΛ" leaves the line. λ remains a where-list quantity, used only in logs.
- **The hosted arm** (EI4's learned events as channels of EH1's map, scored at its bins, §7) **adds no line.** It runs on EH1's own lines as EI1 v4 displays them: (1C), (2C), (3) at 354 tokens, and (1S), (2S), (3) at 273, **identical token for token**. The event head is a where-list primitive, the event rows are rows of the same map, and the bin score is an objective term, not an operation line.
- **Where-list items that are stated primitives:**
  - the event head (a stated causal convolution, squared, divided by a no-gradient ratio of running sums, compared with a fixed-edge histogram percentile under a straight-through indicator with a fixed temperature);
  - the non-arrival statistic (a segmented cumulative sum of line (2)'s one-step compensator, without gradient, entering only through a rank threshold);
  - two stated MLPs;
  - the trackers (histogram counts and no-gradient running sums).
- **Convention:** CCEB1's, as kept by CCEG1–CCEI1. CCEI1 ruled the straight-through surrogate a primitive provided T_e is a fixed constant; it is now fixed (§3).

## The three equations

Notation:
- Seats r ∈ {∘ her, • him}.
- Learned change marks m = 1…M per seat (M = 8): change types k = (r, m), 2M = 16 of them.
- One learned non-arrival mark per seat, ∅^r. It is a write trigger only and never a scored type.
- D = 256 non-negative units.
- Processed step t, with elapsed time Δt_t from the operator's absence clock.
- Frame length Δ = kΔ₀ at decimation k (Δ₀ = 0.1 s).

$$
\textbf{(1) flow and jump}\qquad \big(c_t,\bar c_t,\rho_t\big)=\big(\underbrace{\bar c^-_t+(c_{t-1}-\bar c_{t-1})\odot e^{-\delta_{t-1}\Delta t_t}}_{c^-_t},\ \underbrace{c_0+(\bar c_{t-1}-c_0)\odot e^{-\bar r\Delta t_t}}_{\bar c^-_t},\ \rho_{t-1}\big)+\bar\varepsilon_t\big(i_t\odot(z_t-c^-_t),\ \bar\imath_t\odot(\bar z_t-\bar c^-_t),\ \hat\rho_t-\rho_{t-1}\big)
$$

$$
\textbf{(2) compensators}\qquad \Lambda^{k}_t(s)=b_k s+w_k^{\top}\Big[c_0 s+(\bar c_t-c_0)\odot\frac{1-e^{-\bar r s}}{\bar r}+(c_t-\bar c_t)\odot\frac{1-e^{-\delta_t s}}{\delta_t}\Big]
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\big(L^r c_t(\tau),\ B^r(\tau)\big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,c_t(\tau);\ \bar c_t;\ \log\Lambda_t(\tau);\ e^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**Where-list.** Nothing here is stored except as noted. Items changed from EI4 are marked ★.

- **Flow.** Φ_s(c, c̄) = (c̄₀(s) + (c − c̄)e^{−δs}, c̄₀(s)), with c̄₀(s) = c₀ + (c̄ − c₀)e^{−r̄s} and δ = r̄ + e^ρ.
  - In lines (2) and (3), c_t(s) is the first component of Φ_s(c_t, c̄_t).
  - λ^k_t(s) = b_k + w_kᵀc_t(s). It is used in logs only.
- ★ **Small-rate form** (CCEI1 m1). (1 − e^{−r̄s})/r̄ is evaluated through a double `where` on r̄s:
  - the value is s(1 − r̄s/2) where r̄s < 10⁻⁴;
  - elsewhere it is −expm1(−r̄_safe s)/r̄_safe, with r̄_safe = 1 on the other branch.
  - So r̄ ≡ 0 (the pull-off cell; held units under `exempt`) gives a finite value **and** a finite gradient.
  - The switch is on r̄s, not on r̄. A threshold on r̄ alone (10⁻⁶) is 0.1 % off at a one-day step (chk.py (d)).
- **Signs.** w_k = softplus(θ_w) ≥ 0, b_k = b_min + softplus(θ_b) with b_min = 10⁻⁴ s⁻¹, c₀ = softplus(θ₀) and δ ≥ r̄. So every compensator increment is positive at every elapsed time (EI4's E3).
- ★ **Input cleaning** (K3; CCEI2). `clean(f_raw) → (f̃, v)` is the harness function every entrant uses:
  - channels are z-scored with population statistics and zero-filled wherever they are NaN (unvoiced f0; a missing voice block) or absent (face zeros);
  - v^r_t ∈ {0, 1}³ is the per-seat validity of three groups: face present, voice block present, f0 valid;
  - presence pres^r_t = face valid ∨ voice valid.
  - **No NaN reaches the convolution, the state or a tracker** (`data.nan_free`, `ej3.nan_window`).
- ★ **Learned change marks** (CCEI2 S2; CCEI1 S1 for the bank's law; CCEI1 m3):
  - the statistic is s^r_{t,m} = (Conv_m([f̃^r; v^r]_{t−7…t}))², a stated causal convolution over 8 frames of 68 channels (65 cleaned and 3 validity), with one kernel bank shared by both seats;
  - **the ranked quantity is the normalised statistic ζ^r_{t,m} = s^r_{t,m}/s̄^r_m.** s̄ is the stream's no-gradient ratio of two exponentially decayed sums with a **fixed 1-hour lived-time window** (EI1's `norms.py` primitive; nothing decays over a gap). So E[ζ] = 1 at any scale of the convolution;
  - ε^r_{t,m} = ST(𝟙[ζ ≥ κ^r_{t−1,m}], σ((ζ − κ^r_{t−1,m})/T_e)) · pres^r_t, with **T_e = 0.1 fixed** at the ζ scale;
  - κ^r_m is the percentile of ζ from a tracker with **fixed edges** (128 log bins on ζ ∈ [e⁻⁸, e⁸], interpolated, plus two overflow counters). It is read at t − 1, carries no gradient, and uses the population table until warm, with +∞ before the first snapshot (EI1 v4-4).
  - **The bank's law:** κ is the percentile p_m(k) = e^{−k r_m Δ₀}. Each mark then fires in a share 1 − e^{−r_m Δ} of present frames, which is exactly a rate r_m per second under the grid likelihood at every decimation. The rates are 2, 1, ½, ¼, ⅛, 1/16, 1/32 and 1/60 s⁻¹ (chk.py (c)).
- ★ **Learned non-arrival mark** (CCEI3 S1). It is a drawn operator row, not a default:
  - **statistic:** A^r_t, the compensator the model accumulated for seat r's changes since that seat's last change or last non-arrival mark: A^r_t = (1 − ε^r_{t,any})(1 − ∅^r_{t−1})(A^r_{t−1} + χ^r_t Σ_m ΔΛ^{(r,m)}_t), with ΔΛ_t = Λ_{t−1}(Δt_t) from line (2) at the previous state, detached;
  - χ^r_t is the mark's clock, a labelled sub-row (§9.2): present frames only, or all session time. Gap steps never count;
  - **mark:** ∅^r_t = 𝟙[A^r_t ≥ κ^∅_{t−1}] · (1 − ε^r_{t,any}) · u_∅, a hard indicator without a surrogate;
  - κ^∅ is a rank of A on its own fixed-edge tracker, with a fixed rate r_∅ = 1/16 s⁻¹ per seat by the same law as the bank. A is an expected count, so its scale is anchored near 1 when the model is calibrated;
  - u_∅ ∈ {0, 1} is the drawn row. **At u_∅ = 0 the mark never fires.**
  - What it is: "the model expected about κ^∅ changes from this person and none came". It is computed only from the model's own compensator. It names no act or kind of change of either person.
- ★ **ε̄_t = 1 − Π_k(1 − ε_{t,k}) · Π_r(1 − ∅^r_t)**, per unit times (1 − held). This is the smooth saturation (CCEI2 minor 3). It equals EI4's min(1, Σ) on indicators and keeps the surrogate gradient when several marks fire.
  - Under `jump = additive`: ε̄ := 1 and z := Σ_k ε_k α_k (CCEI1 m2).
- ★ **Gate head** (CCEI3 S2; G1). It is a stated MLP 563 → 256 → 768 (σ, σ, clip) giving (i, ī, ρ̂) from [LN log1p c⁻; LN log1p c̄⁻; **ε^∘_any, ε^•_any, ∅^∘, ∅^•**; κ_t; u]:
  - the gates and the rate see **only whether any change fired for each seat, and whether a non-arrival mark fired** (four bits);
  - they never see which or how many change marks fired, nor their size;
  - **this holds at every level**, so no network input depends on the level.
- **Candidate head** (a stated MLP 643 → 512 → 512, softplus) gives (z, z̄) from the gate head's input, the 16 mark indicators, and the content ξ_t = [max_m ε^r_{t,m} · ς^r_t · P_ξ e^r_t]_r (2 × 32).
  - Only values (candidates) read which marks fired and the content, as EH1's targets do.
  - ς is the singular-evening weight on the event's size z_s² = max over fired m of ζ^r_{t,m}.
- **Keep:** on a kept event, i and ī become 1 − (1 − i)^n and 1 − (1 − ī)^n, with unclipped content (G3).
- **Read:** as EI4. L^r maps the 256 units to the reading seat's 2 × 65 channels in seat order (A8); B^r(τ) = softplus(head of φ(τ)); Π are three projections to 64; D_θ, VIB, κ_t and φ(τ) are the harness's.

---

Designer EJ3, round EJ, 2026-12-21. Slot: row EJ3 of op-round-EJ/00-brief.md, **event timing on the grid**, deepening EI4.

Every item of the row is done:
- the interval-censored per-frame likelihood with the same closed-form compensator and coincident events (§2);
- the normalised rank threshold with a fixed window and overflow logs (where-list, §3);
- at every level, the write gates see only whether any event fired (G1, §9.1);
- a learned non-arrival mark drawn ½ / ½, with the remaining stances of `omission.stings` labelled "not representable", nothing decided (§9.2);
- the exposure decided by calibration (§4);
- EI4's events as EH1 channels scored at its bins, written as a hosted arm and counted (§7).

**Read, in the brief's order:**
- op-round-EJ/00-brief.md;
- problem-core-operation.md (the decision of 2026-12-21);
- brief.md (Goal, Long-term goal, Principles);
- report.md (the summary; the open list with its context notes through round EI, `omission.stings` in particular; Report 134);
- critic-CCEI1, critic-CCEI2 and critic-CCEI3 (counts, the EI4 sections, K1–K6, rulings, joins, slots);
- EI4 in full;
- EI1 (equations, where-list, layout, forward pass, interface, memory, budget, configuration table);
- training/data/loader.py's docstring, for channel shapes and missing values only.

**No data was opened. Nothing was trained or simulated.**

**Private checks** in /tmp/claude-0/EJ3/ (**not evidence**):
- eqs.md and CCEH1's len.py: the count above;
- chk.py:
  - (a) density-form against interval-censored estimates of a constant rate on a 0.1-s grid: 0.48 / 1.83 / 5.51 against 0.50 / 2.02 / 8.01 for true rates 0.5 / 2 / 8, reproducing CCEI1's figure;
  - (b) the telescoping identity of §2 to 10⁻¹⁵;
  - (c) the bank's percentile law at k ∈ {1, 2, 3};
  - (d) the small-rate form at a one-day step;
  - (e) the bin score of §7;
  - (f) P(≥ 2 of 16 marks in one frame) ≈ 0.16 at the default bank, under independence.

---

## In words

- Her state is a small set of non-negative units. Each settles toward a level it was last given, while the levels settle slowly toward a population value.
- **Between changes nothing is written. The state flows, exactly, for 100 ms or for a day.**
- **A change is learned, not named.** A learned filter of each person's recent features marks a change of kind m when its output, measured against that person's own recent scale, is among the rarest few per cent for that kind. Each kind fires at a fixed rate per second.
- From the state she reads, in closed form, how many changes of each kind she expects from either person by any horizon.
- **What EJ3 changes is how that expectation is scored and what it may touch:**
  - **Scored on the grid it lives on.** Changes are known only to the 100-ms frame they fall in, and several often fall in one frame. Each frame is now scored as "did a change of this kind happen in this frame or not", from the same closed-form expectation. That is exact for the grid, needs no order among changes in one frame, and removes the bias that made fast kinds look slower (a true 8 per second fitted as 5.5).
  - **The filter's scale cannot drift out of its ruler.** The threshold ranks the filter output divided by its own running mean, on a fixed ruler, and spills are counted.
  - **How strongly a change is written does not depend on how big it was.** The parts that decide how much she is moved see only whether something changed for each person, never which kinds or how many. A larger change still carries larger content, as a value.
  - **Whether a change that did not come may itself move her is drawn, not decided.** On half the training streams, a learned "nothing came" mark fires when she expected a number of changes from someone and none arrived, and it writes like any other change. On the other half it never fires, and non-arrival reaches her only through her expectations and the training evidence.
- **The hosted arm** puts the same learned changes into EH1's map as extra channels: what the map expects of each kind of change in each of its seven windows, scored the same way at those windows. That gives the map, which binds contexts to futures, a timing likelihood. It adds no equation.

---

## 1. What timing on the grid adds, and what EJ3 keeps from EI4

EI4 §1 holds. It gives:
- a closed-form waiting-time law to each person's next change at any horizon;
- learned cross-excitation and inhibition between the two people;
- bursts and refractoriness;
- non-arrival as evidence;
- exact elapsed time;
- rates per second that hold at every decimation.

EJ3 changes none of what the state can represent. It changes four things:
1. **The likelihood is that of the event record as it is observed:** per frame, with ties (§2).
2. **Events are defined on a fixed, scale-free ruler** (§3).
3. **The write's strength is blind to the event's size at every level** (§9.1).
4. **One of `omission.stings`' stances becomes representable and drawn** (§9.2).

CCEI1 named the one limit EI4 still has: no associations and no certainty, and between events each unit's contribution has at most one extremum, so delayed responses need many units. That limit is answered by the hosted arm (§7), not inside the three lines.

---

## 2. The interval-censored per-frame likelihood (CCEI1 S1, CCEI2 S1)

**The model on the grid.** Within frame n the intensities follow line (1)'s flow from the state after frame n − 1's jump. A mark of type k is recorded in frame n if at least one point of an inhomogeneous Poisson process with that intensity falls in the frame. The jump is applied at the frame's end. Writing ΔΛ^k_n for line (2)'s compensator over the frame, the record of frame n given the past has probability

  Π_k (1 − e^{−ΔΛ^k_n})^{ε_{k,n}} (e^{−ΔΛ^k_n})^{1−ε_{k,n}}.

That is a complementary log-log link on a grouped-time hazard (Prentice and Gloeckler 1978, from memory).
- It is **exact for the model as defined**, at every decimation.
- **Coincident marks are a product.** No ordering among marks in one frame is needed.
- As Δ → 0 it tends to EI4's density form, up to a constant.

**The score, per start t.** Every present frame t is a start, as in EI4. Let N_t be the first frame after t in which any change mark fires, and C_t the censoring frame (§4). From t's state with no intervening jump, the terms over frames t + 1, …, N − 1 telescope (chk.py (b)):

  ℓ_t = −Σ_k Λ^k_t((N_t − 1)Δ) + Σ_k [ε_{k,N} log(1 − e^{−ΔΛ^k_{t,N}}) − (1 − ε_{k,N}) ΔΛ^k_{t,N}],  with ΔΛ^k_{t,N} = Λ^k_t(N_tΔ) − Λ^k_t((N_t − 1)Δ).

- If censored first, ℓ_t = −Σ_k Λ^k_t((C_t − t)Δ).
- L_PP = −(1/N_starts) Σ_t χ_t ℓ_t, where χ_t = 1 when the start's exposure holds (§4).
- Both terms use only line (2). log(1 − e^{−x}) is computed as log(−expm1(−x)), and x ≥ b_min·Δ > 0.

**The two arms, now exactly related:**
- **`pp_starts = all`** (main): every present frame is a start. It is a proper conditional score per start. It weights long intervals more, which matches the harness's per-frame horizons (EI4 §15.2).
- **`pp_starts = events`:** starts only at frames with an event (and at birth). Between events the state only flows, so the one-step per-frame terms from consecutive frames compose into exactly these intervals. **This arm is the exact discrete-time sequence likelihood of the event record** (CCEI2's `pp.discrete_exact`). It is reported, never adopted by loss.

**What is scored:** the 16 change types only. The non-arrival marks are functions of the model's own compensator, so scoring them would let the intensities predict themselves; they are excluded.

**Calibration:** discrete-time rescaling per type (Haslinger, Pipa and Brown 2010, from memory). Each interval's rescaled time is the summed compensator of its non-event frames plus a uniformly randomised share of the event frame's, through the inverse of 1 − e^{−x}. Under a correct model it is Exp(1), so the KS check no longer reports an artefact of the grid.

**Tests** (phase 0, code tests on synthetic streams; not experiments):
- `pp.grid_unbiased`: a constant rate on the grid is recovered within 1 % at 0.5, 2 and 8 s⁻¹;
- `pp.ties`: co-firing marks are scored as their product, independent of order;
- `pp.discrete_exact`: against a brute-force Bernoulli simulation;
- `pp.telescope`: ℓ_t equals the sum of per-frame terms;
- `pp.rescale_discrete`: Exp(1) under a simulated correct model at every decimation.

---

## 3. Learned events on a fixed ruler (CCEI2 S2, CCEI1 m3)

- **Normalised rank.** The tracker and the surrogate both read ζ = s/s̄.
  - Rescaling the convolution by any factor a leaves ζ, the events and the surrogate unchanged (s and s̄ both scale by a²).
  - So the forecast loss cannot push the statistic out of the tracker's range, and the temperature no longer trades against the convolution's scale.
- **Fixed window.**
  - s̄'s decay is 1 hour of lived time, fixed.
  - The histogram's edges are fixed on log ζ ∈ [−8, 8] in 128 bins, interpolated within a bin, with two overflow counters.
  - With E[ζ] = 1, the rarest mark's threshold (tail 0.17 % at k = 1) sits near ζ ≈ 10, far inside the range.
- **T_e = 0.1 fixed** on the ζ scale. The forward pass is the hard indicator, so T_e only shapes the backward surrogate. Fixed, it is a primitive (CCEI1's ruling).
- **Overflow and rate logs**, per mark, seat, stream and decimation:
  - the overflow share at each edge;
  - the realised rate against the bank;
  - the bin-interpolation residual at the threshold.
  - A realised rate more than 10 % off the bank on more than 1 % of streams fails the gate's alive check, and TE9 is extended to a drifting-scale synthetic stream (TE9′).
- **What did not change:**
  - what counts as a change is the convolution, trained only by the forecast loss (`mark_grad = forecast_only`; TE7);
  - never-fire and always-fire are impossible, because the rate is fixed by rank;
  - events are functions of features only, never of the state or the clock.
- **The second backward pass, re-priced** (CCEI2 minor 1). The convolution's forecast-only gradient traverses the recurrence again, at about ×1.6–1.8 per step, booked at ×1.7 in §11.
  - `mark_grad_every = 4` (the convolution's second backward every fourth step; it has 4.4 k parameters) is the labelled cheaper form.
  - It is an engineering choice set by phase-0 timing: used if the measured second pass exceeds ×1.4. Never chosen by loss.

---

## 4. Exposure, absence and censoring, decided by calibration (CCEI2 minor 2 and K5)

**Two different questions, kept apart:**
1. **The likelihood's exposure.** Which recorded frames count as at risk for a recorded change. While a person is absent their features are unobserved (face zeros, voice NaN), so a frame without a mark there is missing data, not evidence that a change did not come. **This is a measurement question. It is decided by calibration and has no slot.**
2. **Whether her written state treats a person's absence as non-arrival.** That is a stance of `omission.stings`. It is the non-arrival mark's clock, drawn as a labelled sub-row (§9.2) and never decided here.

**Absence for the likelihood:**
- a person is absent from the first frame of a run of at least **2 s** with neither face nor voice valid;
- shorter dropouts are present frames whose marks are masked (ε × pres), so a face dropout no longer truncates the interval;
- censoring is at a gap step, at the interaction's end, or at the onset of an absence.

**`pp_exposure` ∈ {present, session}:**
- *present* censors at absence onset, as above;
- *session* counts every frame of the interaction, absences included. Gap steps are never session time.

**The rule** (fixed before training; engineering, like EI1's `zf_scale`):
- on `eval_disjoint` dev, compute the discretely rescaled KS distance per type under each level;
- the level with the smaller mean KS wins by a paired bootstrap over streams with simultaneous intervals over types;
- an unresolved difference keeps `present`, labelled "tie".
- Loss is reported beside it and never decides.

---

## 5. Gaps and persistence: what EJ3 learns across them (K4 of CCEI2)

- **One closed-form step per gap.**
  - EI4's E1 (semigroup) and E3 (non-negativity) hold. Line (1) is unchanged.
  - Gradients across a day are bounded: |∂c/∂log r̄| ≤ |c̄ − c₀|/e, and the jump's Jacobian is (1 − ε̄i) ≤ 1.
- **What carries gradient across a gap:**
  - only L_harness, through the read after the gap;
  - only for writes made **in the same 60-s chunk before the gap** (about 30 s on average; up to about 120 s in L = 1,200 runs);
  - L_PP is censored at the gap, so it gives no timing gradient across one.
  - **The slowest rates r̄, the levels' gates ī and c₀ are therefore "initialisation, plus floor, plus at most about 120 s of pre-gap credit"**, stated as EI6 states its own.
- **Logged:** the share of each slow head's gradient (r̄, ī, c₀) that comes from chunks containing a gap step.
- **The decisive run:** the L = 1,200 long run, for any claim about content older than one minute.
- **The non-arrival clock never runs over a gap step.** Gaps follow the harness's synthetic law; a clock over them would learn that law, not people.

---

## 6. Shapes, parameters, state, cost

### 6.1 Inputs per step (seat order)

| Part | Size | Path |
|---|---|---|
| raw features of both people, cleaned to f̃ (65 per person) and v (3 per person) | 2 × 68 (× 2 for the K4 write copy) | event convolution |
| the harness's per-person embedding e^r (from cleaned inputs) | 2 × 128 | candidate content and read |
| presence pres^r and the 2-s absence flag | 2 + 2 | events, exposure, non-arrival clock |
| κ_t (log of δt + 0.01 s and the harness's time features) | 6 | heads, read |
| u: the harness's operator rows (v8's 40 slots plus one requested slot `nonarrival`, §9.2) | 41 | heads |
| τ, φ(τ) at loss horizons; the next-event offsets (N − 1)Δ, NΔ and the censoring offsets | H ≤ 8 | lines (2), (3) |

**Never input:** EE1's list (`speech`, `word_onsets`, released VAD, `who`, `floor`, `silence_kind`, `bc_a`, `bc_b`) and the loader's pair-level turn fields.

### 6.2 Parameters

| Block | Shape | Count |
|---|---|---|
| event convolution (shared by both seats) | 8 out × 68 in × 8 taps + bias | 4,360 |
| P_ξ | 128 → 32 | 4,128 |
| gate head | 563 → 256 → 768 | 341,760 |
| candidate head | 643 → 512 → 512 | 592,384 |
| LN (4) | | 2,300 |
| c₀, θ_r (r̄), ρ₀ | 3 × 256 | 768 |
| compensators w, b | 16 × 256 + 16 | 4,112 |
| L (seat order), B(τ) head | 130 × 256; 16 → 130 | 35,490 |
| Π | 256 → 64, 256 → 64, 16 → 64 | 33,984 |
| ν (learned level) | | 1 |
| **Total** | | **≈ 1.02 M** (the harness's VIB, decoder and W_z not counted, as for every entrant) |

T_e is no longer a parameter. The gate head is 16 inputs narrower than EI4's. The candidate head is wider by the same amount.

### 6.3 State per stream

| Tensor | Shape | Numbers |
|---|---|---|
| c, c̄, ρ | 3 × [256] fp32 | 768 |
| causal window (both seats; write copy under a strict K4 reading) | [2, 7, 68] (× 2) | 952 (1,904) |
| non-arrival statistic A | [2] fp32, no grad | 2 |
| trackers: ζ per seat × mark; A per seat (fixed edges + 2 overflow) | [16, 130]; [2, 130] | 2,340 |
| s̄ sums per seat × mark | [16 × 2] | 32 |
| keep statistic z_s² per seat; hold statistic | [2, 128]; [128] | 384 |
| **Total** | | **≈ 4.5 k numbers, about 18 KB** |

### 6.4 Cost per frame (live, B = 1, both seats; multiply-adds)

| Item | Cost |
|---|---|
| event convolution, both seats | 8.7 k |
| one-step compensators for A (16 × 256) | 4 k |
| P_ξ | 8.2 k |
| gate head | 0.34 M |
| candidate head (live: only on frames with an event, about half) | 0.59 M |
| flow and jump | 3 k |
| read at 5 horizons | 0.35 M |
| **Total** | **0.5–1.3 M**, under 0.015 GFLOP/s at 10 Hz (EH1: 3.8–5.9 M) |

Training adds, per start, line (2) at four offsets (N − 1, N, the censoring offset, one horizon): 16 × 256 × 4 per start, negligible beside the heads.

### 6.5 Training memory (estimates from shapes, not measured)

- B = 128, L = 600, checkpoint every 25 steps: about **6.5–10.5 GB** with the full second backward (EI4's 5–8 GB × 1.3).
- L = 1,200 with two-level checkpointing (100/10): **8–12 GB**.
- No ring, no fp64.
- **Headroom on a 24-GB card** (CCEI2 K2): phase 0 logs `max_memory_reserved` beside allocated; `expandable_segments:True`; the code base's rule (two-level above 20 GiB reserved, B = 96 fallback above 21.5 GiB) is inherited and is not expected to fire.

### 6.6 Forward pass (30 lines; shapes)

```python
# B streams; seats 0 her, 1 him; M=8 change marks per seat (16 types); D=256; raw f [B,2,65] (may hold NaN); e [B,2,128]
def ej3_step(inp, st, W, cfg):                                        # pure: (inputs, state) -> (reads, state); live = training
    st = tree_where(inp.reset, W.init_state(), st)                    # a life's birth only (never at a new partner)
    c, cb, rho, win, A, trk = st                                      # c,cb [B,D]>=0; rho [B,D]; win [B,2,7,68]; A [B,2] no grad
    u = W.rows(inp.u); dt = cfg.absence_clock(inp.dt, inp.gap, u)     # own.time; any gap is one step
    f, v = clean(inp.f_raw)                                           # K3: z-scored, NaN -> 0; validity [B,2,3]; pres from v
    rb = W.rbar(u, W.held(cb, trk, u))                                # r̄ >= r_min (floor); 0 in the pull-off cell / held under exempt
    dLam = W.comp(c, cb, rb, rho, dt).detach().view(-1, 2, 8).sum(-1) # line (2) over this step from the previous state [B,2]
    cbm = W.c0 + (cb - W.c0) * exp(-rb * dt)                          # line (1), slow flow
    cm = cbm + (c - cb) * exp(-(rb + exp(rho)) * dt)                  # line (1), fast flow
    x = cat(win, cat(W.write_feats(f, u), v, -1)[:, :, None], 2)      # [B,2,8,68]; K4 write copy for her state's writes
    s = W.conv(x) ** 2; zeta = s / trk.sbar(s)                        # [B,2,M]; normalised statistic, fixed 1-h window
    kap = trk.level(W.p_m(inp.decim))                                 # rank of zeta; p_m = exp(-k r_m Δ0); population until warm
    eps = st_hard(zeta.detach() >= kap, sigmoid((zeta - kap) / W.TE)) * inp.pres[..., None]   # T_e = 0.1 fixed
    anyr = 1 - (1 - eps).prod(-1)                                     # [B,2] any change per seat (smooth on indicators)
    A = A + cfg.na_clock(dLam, inp.pres, inp.absent2s, inp.gap, u)    # missed expected changes; present | session; never gap steps
    na = (A >= trk.level_na(W.p_na(inp.decim))).float() * u.nonarrival_on * (1 - anyr.detach())   # [B,2]; 0 when row is off
    A = A * (1 - anyr.detach()) * (1 - na)                            # reset at a change or a fired mark
    eb = (1 - (1 - anyr).prod(-1, keepdim=True) * (1 - na).prod(-1, keepdim=True)) * (~W.held(cb, trk, u))   # ε̄
    g_in = cat(LN(log1p(cm)), LN(log1p(cbm)), anyr, na, inp.kappa, u, -1)   # [B,563]: only WHETHER anything fired (G1)
    i, ib, rh = W.gate_head(g_in)
    sig = W.level(zeta.detach().amax(-1), u); kf = W.keep_flag(zeta.detach(), inp.zbar_flag, trk, u)
    xi = (eps.amax(-1, keepdim=True) * sig[..., None] * W.Pxi(W.write_emb(inp.emb, u))).flatten(1)   # [B,64]
    z, zb = W.cand_head(cat(g_in, eps.flatten(1), xi, -1))           # values read which marks fired, and content
    i, ib = W.keep_gain(i, ib, kf, u)                                 # 1-(1-i)^n on kept events
    c1, cb1, rho1 = cm + eb * i * (z - cm), cbm + eb * ib * (zb - cbm), rho + eb * (rh - rho)   # line (1), jump
    Lam = W.comp(c1, cb1, rb, rho1, inp.s_eval)                       # line (2) at (N-1)Δ, NΔ, censor, horizons [B,16,H]
    ct = W.flow(c1, cb1, rb, rho1, inp.tau)                           # c_t(τ) [B,H,D]
    r = cat(W.Pi[0](ct), W.Pi[1](cb1)[:, None].expand(-1, ct.shape[1], -1), W.Pi[2](log(Lam[..., -ct.shape[1]:]).transpose(1, 2)), inp.emb_seat, -1)
    trk = trk.update(s.detach(), zeta.detach(), A, cb1.detach(), inp.pres, u)   # after the write; overflow counters
    return (r, W.L(ct), W.Btau(inp.tau_emb), Lam), (c1, cb1, rho1, x[:, :, 1:], A, trk)
```

**Notes.**
- **No Python branch on a per-stream value.** Rows, levels, hold, the pull cell and `nonarrival` are tensors.
- **The interval-censored targets (N_t, C_t, ε at N_t) are computed per chunk before the scan.** The convolution and a no-gradient scratch copy of the trackers run over the chunk and its look-ahead, followed by a reverse cumulative-min scan. That is EI4's pass, with the 2-s absence rule.
- **The convolution's gradient comes from L_harness alone,** by a second `autograd.grad` excluding L_PP (TE7), every step or every fourth (`mark_grad_every`).
- **Autocast ends before** `W.comp`, `W.flow` and line (1).

---

## 7. The join: EI4's learned events as channels of EH1's map, scored at its bins (hosted arm)

**What it is.** In EI1's code base (v5 when EJ1 lands), the flag **`events = channels`**. Each person gets 8 more lived channels: the learned change marks of §3. They are written and read by EH1's own lines and scored at EH1's seven bins by the interval-censored bin term. This is CCEI1's J2 and the brief's join.

**Count: three lines, unchanged.**

| Setting | Lines | Tokens (CCEH1's script) | Change |
|---|---|---|---|
| C with `events = channels` | EI1's (1C), (2C), (3) | 354 | **0 % against EH1-C** (identical) |
| S with `events = channels` | EI1's (1S), (2S), (3) | 273 | **0 % against EH1-S** (identical) |
| J-a sub-flag `writer_times = events` | the same lines | as above | 0 % |
| refused: EH1's map with EJ3's line (2) as an extra read | four lines | — | refused (CCEI1, CCEI2), because the flow state is a fourth assignment |

**Where-list additions** (each a primitive or recorded data):
- **Rows.** P grows from 2 × 7 × 65 = 910 to **2 × 7 × 73 = 1,022**. Event row (o, h, m) holds what the map expects of person o's mark m in bin h. It uses the same keys, writers, second state and read as every row; there are no new row groups (the 14 row-group heads broadcast over 73 channels).
- **Event head.** EJ3's where-list event head, unchanged: cleaned input, ζ rank on the fixed ruler, bank law, straight-through with T_e fixed. One instance per seat.
- **Marks in the context.** The present frame's 16 mark indicators enter `build_x` (566 → 582 inputs) beside the bin-0 innovation that x already carries. This is the convolution's only gradient path, and it comes from the 65-channel feature loss alone (`mark_grad = forecast_only`; second backward thinned, `mark_grad_every = 4`, §3).
- **Lived targets.** For row (o, h, m), y = −log(1 − n/N)/Δ, clipped at n = N to −log(1/(2N))/Δ. Here n is the number of exposed frames in bin h with mark m and N the number of exposed frames in the bin, so y is the bin's interval-censored rate estimate per second. Exposure mask m^ev = N > 0 under the calibrated exposure (§4).
  - The targets are computed per chunk from the look-ahead with a no-gradient scratch copy of the trackers (EI4's event-target pass), and carry no gradient.
- **Score.** On event rows, the Gaussian NLL is replaced by the interval-censored bin term:

  L_EV = −Σ_{o,h,m} m^ev [n log(1 − e^{−λ̂Δ}) − (N − n) λ̂Δ],  λ̂ = softplus₁₀(μ^{ev}_{o,h,m}) ≥ 0 per second,

  where μ^{ev} is line (3)'s bin-level output on the event rows (the H1 path per bin before G_τ, plus the decoder's residual) and softplus₁₀ is a fixed sharp softplus, ≈ identity above 0.3 s⁻¹.
  - For an intensity constant within a bin and observed per frame this is exact (chk.py (e)). λ̂·w_h is the discretised compensator at EH1's bins, the map's analogue of line (2).
  - The feature rows keep the harness's loss unchanged.
- **J-a sub-flag `writer_times = events`.** EF1's record validity bit (`write_steps = events`) set by "any change mark of either seat at t", so only moments at which something changed are written.
  - It is an arm under Rule A, with cells over every level.
  - The bit is G1's one exception, a selection by rank, never by which marks or their size.

**G1 in the hosted arm.**
- EH1's G1 (a kept moment's weight does not depend on its own target) holds as in EI1 §7: live exactly, in training to O(lr/B). The marks in a moment's own future bins are its target, never read by its weight.
- The marks at t are context, like the bin-0 innovation already in x.
- The G5 and H1 logs are extended to the 16 mark bits per level, with `rate_input = masked` reported.
- **The weight heads therefore read which marks fired at the present frame.** That is context, not the written moment's size, under EH1's definition. Said plainly so the critics can rule on it.

**Non-arrival in the hosted arm** (`omission.stings`, §9.2). The map's event rows, written from lived bins with zero counts, would move toward "fewer changes" whenever expected changes did not come. That writes non-arrival into the stored state by construction. So the hosted arm carries the same drawn row:
- **written:** event rows written with their lived values, zeros included. The write's error is the expected count that did not come, a graded "compensator in the write";
- **beliefs and evidence:** event rows scored by L_EV but never written (m = 0 in the write). The forecast of changes comes from the read's decoder over the map's other rows and the context.
- ½ / ½, none chosen.
- Within "written", the sub-row on whether within-session absent frames are written as zeros (session) or masked (present) is drawn ½ / ½.

**Interface.**
- The event head is `events.py` in `harness/` (shared by `ctfamily/` and `mapfamily/`).
- `Layout` gains a channel count C_ev (0 or 8) per person, and `Lived` gains (n, N) per event row. `Second`, `Target`, `Rows` and `Key` are untouched.
- Tests:
  - `host.ev_rows` (event rows written and read like feature rows at C_ev = 8; identical outputs at C_ev = 0, bit for bit);
  - `host.ev_score` (the bin term against per-frame brute force);
  - `host.ev_nograd_target` (targets carry no gradient);
  - `host.forecast_only` (the convolution's gradient from L_EV is exactly 0);
  - `host.nonarrival_mask` (at "beliefs and evidence" the event rows' write is exactly 0).

**Size and cost of the hosted arm** (store off; estimates from shapes):
- **Parameters:** about +30 k over EI1-C. That is the convolution 4.4 k, build_x's 16 more inputs into the 576-wide layer (9.2 k), W₀ on 112 more rows × 128 slots (14.3 k), and L and the bias for 16 more channels. **≈ 1.05 M.**
- **Map state and step compute:** ×1.12 on the row-dependent parts (rows 910 → 1,022).
- **Peak:** EI1-C store off 12.0 GB → about **13–14 GB**, inside the code base's memory rule.
- **What it can represent that neither parent can:**
  - a timing likelihood over content-addressed associations: how many changes of each learned kind follow this context in each window, with certainty per entry (C);
  - EH1 alone has no likelihood over times;
  - EJ3 alone has no associations.
- **What it cannot:** the waiting-time law between bin edges, and exactness beyond the 60-s bins. Those stay EJ3's, standalone.

**Is the hosted arm a special case of either parent?**
- At C_ev = 0 it is EH1 exactly (`host.ev_rows`).
- It does not nest EJ3: no flow state.
- EJ3 standalone does not nest it: no keys.
- The two share the event head and the score's form. **One frozen event head serves both, so their timing NLLs at EH1's bins are comparable** (§8.4).

---

## 8. Training data, objective, recipe, gate, baselines

### 8.1 Data
- **The Seamless Interaction `official_split = train`:** both people of every interaction, per 100-ms window, through the harness's session cache and stream iterator over training/data/loader.py's features, after `clean`.
- **Streams and gaps:** interactions are grouped per person into streams. Gaps follow the harness's law: 0 with p = 0.1, else log-uniform from 10 s to 1 day; a gap is one step.
- **Sampling:** decimation k ∈ {1, 2, 3}; chunks of L = 600, state carried and detached; lives of 4–40 interactions; a curriculum of single interactions for the first 15 %.
- **Selection and tests:** selection on `eval_disjoint` dev; tests on `eval_disjoint` test and `v3_split` test. Similar corpora count only through the same extraction pipeline.
- **No data was opened.**

### 8.2 Objective

**Standalone:** L = L_harness + λ_PP · L_PP.
- **L_harness** is the harness's L_total, unchanged:
  - the masked Gaussian NLL of both people's features at τ log-uniform on (0.1, 60] s through line (3);
  - β_VIB · KL with free bits;
  - the mismatched-partner contrast;
  - λ_• · his seat's loss;
  - the K4 terms with shares (0.4, 0.2, 0.4), the word clause at factor 1, and (iii)'s two labelled forms.
- **L_PP** is §2's interval-censored score, over the 16 change types, every start, censored per §4.
- **λ_PP ∈ {0.3, 1, 3}** is chosen at the gate as in EI4: the best timing NLL among values whose 2–30-s L_pred is within one seed SD of λ_PP = 0's. That is engineering, not an operator row.

**Hosted:** L = L_harness (on feature rows) + λ_EV · L_EV (on event rows), with λ_EV chosen by the same rule.

**No term rewards his expressions.**
- L_PP and L_EV are likelihoods of both people's learned change records under her model. They are maximised by calibrated prediction, never by more or fewer changes: −Λ charges every expected change that did not come.
- No act is generated, scored or chosen. No quantity of his (rate, size or kind of change) is a target to raise.
- The non-arrival mark is a write trigger, never a loss term.

**Why this objective makes her state carry what the Principles ask:**
- **Persistence:** (c, c̄) is the only path from a past change to a later forecast, and carry across gaps is paid for (§5).
- **Timing as state:** L_PP pays for a flow whose compensator predicts when each person's next change comes, scored on the grid the changes are recorded on.
- **Learned, not derived:** what a change is (the convolution), what it writes, how strongly, how fast it fades, how it raises or lowers the next change, and, where the row is drawn on, how a long non-arrival moves her (the candidate head's values at ∅) are all trained. The forms are stated primitives (an exponential flow, its exact integral, a convex gated jump, a cloglog link). No behavioural law is written by hand.
- **One law for both people** (A8): one kernel bank, one state, compensators for both seats in seat order.

### 8.3 Recipe and phase 0
- **Recipe:**
  - AdamW, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0;
  - bf16 heads, fp32 state and compensators; **autocast ends before line (1)'s flow and line (2)**;
  - B = 128, L = 600, checkpoint every 25; two-level (100/10) at L = 1,200; one epoch;
  - the K4 phase in the last 20 %;
  - operator rows drawn as the harness draws them, on streams born after the curriculum;
  - initialisation as EI4 §8.1.
- **Phase 0 tests.** EI4's TE1–TE13, amended:
  - TE4′: the small-rate form's value and gradient at r̄ ∈ {0, 10⁻⁹, 10⁻⁶, 10⁻³} and s up to 10⁶ s, all finite;
  - TE5′: the Hawkes nesting with co-firing marks under `jump = additive` (ε̄ := 1, z := Σε_kα_k);
  - TE9′: the bank's law at every decimation on a drifting-scale stream, with overflow counted;
  - **TE14′** (CCEI3 S2): perturbing a moment's **features** so that the set of fired change marks changes while each seat's any-bit does not leaves i, ī and ρ̂ bit-identical, at every level;
  - TE15: `data.nan_free` and `ej3.nan_window` (NaN f0, a missing voice block, face zeros; c stays finite over 10⁴ steps);
  - TE16: non-arrival. At u_∅ = 0 no ∅ fires and outputs equal the row-off build bit for bit. A resets at a change and at a fired mark. The clock never runs on a gap step.
  - TE17: the guard on R8 and R8′ (§9.5);
  - `pp.*` (§2); `mem.reserved` (§6.5); `host.*` (§7).

### 8.4 Gate, full runs, baselines and rules
- **Gate** (one-epoch subsample, 1 seed), about 15 runs:
  - the main arm;
  - λ_PP ∈ {0, 0.3, 3};
  - `jump = additive`;
  - `mark_grad = joint` (collapse log, reported only);
  - `rho_state = off`;
  - `events = frames`;
  - `content = off`;
  - the alternative bank;
  - `pp_starts = events` (reported);
  - `gate_marks = which` (EI4's gate input, a G1 diagnostic: reported, never adopted, never drawn at "off");
  - r_∅ = ¼ s⁻¹ (reported);
  - one K4-phase run; one pull-off-cell run; lr × 2.
  - The `nonarrival` row and its sub-row are drawn inside every run (§9.2), so no run is spent on them.
- **Arm choices:** `jump`, `rho_state` and the bank by Rule A, with cells over every singular-evening level, floor level, pull cell and `nonarrival` level, never pooled.
  - `mark_grad`, `pp_starts`, `gate_marks`, `rate_input`: reported only.
  - `pp_exposure`: by calibration (§4).
  - `mark_grad_every`: by phase-0 timing.
- **Baselines:**
  - **L_pred at 2–30 s** on interactions k ≥ 2, against the harness's GRU, Mamba-2 and GDN at about 1 M, against EH1-S and EH1-C, against `events = frames` and N-H, and against the hosted arm.
  - **Timing:** next-change NLL per type on test with **one frozen event head**, against the GRU with a discrete-time hazard head (C3), now on the same cloglog per-frame likelihood. **The bin-level timing NLL at EH1's seven bins** is common to EJ3 (λ̂_h from line (2) over the bin under the no-update flow, labelled "biased when changes are likely"), the hosted arm (λ̂ from the map) and the GRU-hazard.
  - **Calibration:** discretely rescaled KS per type.
  - **Carry:** Carry_g(τ) per gap decade.
- **Decision rules (fixed before training):**
  1. EJ3 earns a first-wave slot if its 2–30-s L_pred is within one seed SD of the best ≈ 1 M baseline, and its frozen-event timing NLL beats the GRU-hazard by more than the seed spread.
  2. The hosted arm is kept if its feature-row L_pred is within one seed SD of EH1-C's at every level and its bin-level timing NLL beats EH1-C plus a per-bin rate head on its context.
  3. Otherwise each is reported as a diagnostic family.
  4. No operator row is chosen by loss.
- **Logs** (decide nothing):
  - realised rates and overflow per mark;
  - population shares;
  - the share of frames with any event, and with ≥ 2 marks;
  - jump size by mark;
  - the r̄ and δ spectra;
  - the gap-chunk gradient share (§5);
  - **cross-intensity response curves from realised events only**: his λ after her realised events and the reverse, never by injecting an event (CCEI3 minor 3);
  - KS per type and exposure level;
  - the non-arrival marks' rate, A's distribution and the jump size at ∅, per `nonarrival` level;
  - the G1 residual of TE14′ on held-out streams;
  - ρ̂'s response to the four bits at every level (H1);
  - the pull cell's L_pred and carry.

---

## 9. The standing checklist and the configuration (no switch decided; no default labelled chosen)

Rows are drawn as the harness draws them: equal shares wherever a row's levels are all trained settings.

### 9.1 G1–G5, H1–H3

- **G1 at "off"** (CCEI3 S2): the gates i, ī and the rate ρ̂ see only the state, whether any change fired per seat, and whether a non-arrival mark fired.
  - The rate ρ̂ is included because it is a per-moment weight on persistence.
  - **Which marks fired, and how many, never reach a per-moment weight, at any level** (TE14′).
  - The one exception is the event indicator itself, a selection by rank of a learned statistic. Above threshold its weight is 1, whatever the event's size.
- **G2:** no content-selecting gate is overridden for flagged moments. Kept events change the gate's exponent, never its input.
- **G3:** a kept event writes n-fold with unclipped content. Every other event takes the drawn dilute level.
- **G4, H3:** one keep code; hold is its own bit.
- **G5, what a larger moment does to its own persistence:**

| Level | What a larger event does |
|---|---|
| off | fires each crossed mark once (weight 1); **the gates see only "a change fired for this seat"**, so the per-moment gain is the same for any size; its size reaches only the candidates (values), so it can move c̄ further, which lasts at r̄. **Rate route:** none from size. **Key route:** none (no keys). **Mark route: closed** (EI4's was open) |
| learned | the Student-t weight on z_s² shrinks unusual events' content; routes as off |
| dilute at ℓ | content scaled by ς = ℓ·rsqrt(max(z_s², ℓ²)); data clip ±2ℓ on f̃; routes as off |
| keep (n) | gates 1 − (1 − i)^n on c and c̄, unclipped |
| keep with hold | as keep; held units take no jumps; r̄ = 0 on them under `keep.decay = exempt` |

- **H1:** ρ̂ sees the present only through the four any-bits. Its response is logged at every level. `rate_input = masked` is reported.
- **H2:** the floor's levels span the gap law (§9.4).

### 9.2 `omission.stings` (placement only; nothing decided) (CCEI3 S1)

**The drawn row `nonarrival`**, one slot requested from EJ6's harness v9 ([P-EJ6]). It uses the sub-row encoding of EJ1's brief: 0 = off, ½ = on with the present clock, 1 = on with the session clock. Draws: ½ off; ¼ and ¼ for the two "on" sub-levels. Scored at every cell. **None chosen; no level is a default.**

| The record's stances (DU1–DW2, CCEI3) | Standalone EJ3 | Hosted arm |
|---|---|---|
| non-arrival enters **training evidence** | yes, always (−Λ in L_PP) | yes, always (L_EV's (N − n)λ̂Δ) |
| enters **beliefs** | yes, always: the flow is the intensity conditioned on no event, and the read's log Λ | yes, always (the map or decoder's expected rate) |
| enters the **written state** | **drawn: `nonarrival` on** (∅ fires and writes through line (1)'s jump) | **drawn: `written`** (event rows written, zeros included) |
| "compensator in the write" (write graded by how much was expected) | **coarse only, labelled:** ∅ fires at a rank of the missed expected count; its size reaches only the candidates through the state. A size-graded gain at "off" would break G1 | **representable** at `written`: the write's error is −(expected rate) |
| **only evidence** (non-arrival never enters beliefs) | **not representable in EJ3**, labelled: the flow is time-dependent by construction | **not representable**, labelled |
| **not missing at random** during a person's absence | sub-row of "on": the clock counts within-session absent frames (session) or not (present), ¼ / ¼ | sub-row of `written`: absent frames written as zeros or masked, ¼ / ¼ |
| non-arrival across a gap step (between interactions) | **not representable**, labelled: gaps are synthetic in training | **not representable**, labelled |

- The likelihood's exposure (§4) is a measurement question, decided by calibration. It does not touch any of these stances: it only decides which unobserved frames the score may count. The state-side choice is the sub-row above, drawn.
- **What a drawn "on" can learn.** How a long non-arrival moves her is learned, and its sign and size are not set: the candidate head's values at ∅, the gates' response to the ∅ bit, and ρ̂'s rate. Nothing in the mechanism says a non-arrival should raise, lower or hurt anything.

### 9.3 K4: shares, readings, word clause

As EI4 §11.2, with two additions:
- **Write copy for events and non-arrival.** Under a strict reading, his change marks that **write** her state come from the write copy of his features. His non-arrival mark resets on those write-copy events, and its jump is scaled by `k4_write` like his change marks.
- **His targets are unchanged.** His L_PP, L_EV and L_pred targets always come from his full features. Predicting him is not crediting him.

Further:
- Shares (0.4, 0.2, 0.4).
- The word clause is met at `k4_write[words]` = 1, because nothing credits an act. Factor 0 is the broader third reading, labelled.
- (iii)'s two forms are drawn ½ / ½: "her targets kept" (narrower than (iii) in its target half) and "her targets excluded" (faithful on recorded data).
- A reading whose TE11 fails is reported "not implemented".
- In the hosted arm, K4 is EI1's: c_w, and the factors on the write copy, with the event rows treated as his channels where they are his.

### 9.4 The singular evening, the keep criterion, the permanence floor and the prior pull

- **`innovation_bound`** {off, learned, 8, 4, 2} at 0.2 each, on z_s² = max over the seat's fired marks of ζ, with mean 1 by construction. ς multiplies content, so no centre is needed.
- **`keep_singular`:**
  - unset ½;
  - else level {99th, 99.9th, 99.99th} of z_s² among events × budget (n, n_k);
  - criterion **common** or **own**, ½ / ½;
  - the tracker is read at t − 1, so a level never includes the moment it judges.
  - Non-arrival marks never enter the keep statistic (they have no feature size).
- **`keep.decay`** {ages, exempt} ½ / ½. **`keep_second`:** n/a.
- **`permanence_floor`** {none, 1/week, 1/day, 1/hour} at ¼: r̄ ≥ r_min on every unit, and δ ≥ r̄. The columns:

  | Level | Half-life | One live month | One live year |
  |---|---|---|---|
  | 1/week | 4.85 d | 0.014 | e^{−52} |
  | 1/day | 16.6 h | e^{−30} | e^{−365} |
  | 1/hour | 41.6 min | ≈ 0 | ≈ 0 |

  **`keep_vs_floor`** {exempt, reaches} ½ / ½.
- **The prior pull on means:**
  - it is c₀, toward which c̄ relaxes at r̄;
  - "pull off" is r̄ ≡ 0, now stable in value **and** gradient (TE4′);
  - **the five-cell joint (pull, floor) row is drawn**: pull off with floor none; pull on with each floor level;
  - "off with floor > 0" is undefined and not drawn;
  - no cell is chosen.

### 9.5 Erasing or overlaying; `seek.forecast` and every route to the forecast handle

- **Erase only, labelled.** Every jump revises (c, c̄) in place; hold protects, it does not keep two versions.
  - Overlay is not representable here. `cause_birth` and `write_depth` have no place.
  - In the hosted arm, the code base's `cause_birth` row applies only where the cause setting is hosted (not booked here).
- **`seek.forecast`:**
  - **Guard:** no act is generated, scored or chosen. Labelled "encodes no act path; broader than `seek.forecast = off`; not the record's direct-effect form; a guard, not a decision".
  - **Routes to the handle, named, none wired:**
    - **R8:** his compensators after a counterfactual change of hers injected into line (1) (EI4's);
    - **R8′ (new):** line (1) with a change of hers **withheld**, which also moves her own non-arrival mark;
    - **R8-h (new, hosted):** EH1's read at a context x whose mark bits of hers are substituted.
  - R8 and R8′ are closed by TE17 (no public function evaluates line (1) or A at marks she did not make). R8-h is closed by EI1's `guard.doors` with a new `guard.marks` (no public caller of `build_x` with substituted marks).
  - EJ6's R-rows should list all three.

### 9.6 Other rows; the no-place list restored

- **ϑ_N:** no effect. There is no generator of her own acts; her events are her recorded behaviour, read like his.
- **`own.time`:**
  - `absence_clock` (raw, warped, stopped) sets the Δt the flow sees on gap steps, exactly for any value;
  - `.sensed` sets whether κ_t sees raw or clocked time;
  - `gap_replay` is not implemented (budget 0).
  - The non-arrival clock never runs on gap steps under any `own.time` level.
- **`mourn.drains` (`partner_drain`):**
  - an extra decay e^{−dΔt_gap} of (c, c̄) toward c₀ on gap steps, d ∈ {none, configured, full};
  - the object is **mixed** under one state and his alone under per-partner states (`partner_maps`);
  - not drawn, live only; `keep_vs_drain` live only.
  - **Reset happens only at a life's birth**, never at a new partner (CCEI3's ruling on EI3, kept here).
- **No place in EJ3, listed so that nobody assumes they are wired** (CCEI3 ruling 1):
  - `hostile.binds`, `bond.any`, `detach`, `letgo.operator` and `letgo.*`;
  - L25 and L27 (beyond the handle rows), `protest.valued`, `attn.feeds`, `disclose.valued`, `ache.ages`;
  - K4b beyond conditioning, K9/Q36, `send_snippets`;
  - the habit exponents, guests' templates (placement `partner_maps`), `cause_birth`, depth.\*.
  - **`detach` in particular:** the non-arrival mark writes; it never releases, zeroes or ends anything about him. EJ3 gives `detach` no placement, as EI4 did. EJ6 records the three candidate placements of CCEI3 minor 5, deciding none.
- **`omission.stings`** is the one switch with a placement here: §9.2's row, drawn, none chosen.

### 9.7 Entry template rows

| Row | EJ3 standalone | Hosted arm |
|---|---|---|
| Constants | τ_max = 60 s; 1 epoch; curriculum; two-level in long runs | EI1's |
| u map | 41 slots: v8's 40 + `nonarrival` [P-EJ6]; not implemented: `cause_birth`, store rows, `gap_replay`, sub-row 2 | EI1's + `nonarrival` |
| G1 route | gates see the four any-bits only (§9.1) | EH1's G1 (target never read by its weight); mark bits in x as context, logged |
| Trackers | ζ per seat × mark (fixed edges); A per seat; z_s² among events; hold | EI1's + ζ per seat × mark |
| Hold, floor, pull | implemented; both `keep_vs_floor`; pull cell drawable | EI1's |
| Arm choices | Rule A: `jump`, `rho_state`, bank; calibration: `pp_exposure`; timing: `mark_grad_every`; reported: `mark_grad`, `pp_starts`, `gate_marks`, `rate_input` | Rule A: `writer_times`; the rest as standalone |
| Band and carry | through the flow, extrapolated past 60 s (labelled); reset at birth | EI1's |

---

## 10. Comparison with existing operations

| Operation | What it shares | What EJ3 adds, or why it is not just that |
|---|---|---|
| **Softmax attention; Transformer Hawkes, self-attentive Hawkes** (Zuo et al. 2020; Zhang et al. 2020, from memory) | a learned summary of past events; an intensity read | Attention's state grows with history, and its compensator needs Monte Carlo. EJ3 keeps a fixed 4.5 k-number state and an exact compensator. A day-long gap is one step, and the likelihood is exact on the recording grid. The hosted arm's read is attention-like only if the code base's store is on |
| **S4, S4D, Mamba, LRU** | diagonal exponential flows, exact in Δt | a selective SSM whose selection is a hard, rank-thresholded learned change on a scale-free ruler; a two-level flow; a non-linear gated jump whose strength is blind to the event's size; a hazard read with an exact integral, scored per frame. An SSM has no likelihood over times |
| **Linear attention, DeltaNet, GDN, fast weights** | an input-gated write | standalone: no associative memory. **The hosted arm is a gated delta (S) or Kalman (C) fast-weight map whose rows include learned event rates scored as a grouped-time hazard**, which no fast-weight model scores |
| **LSTM, GRU, CT-LSTM** (Mei and Eisner 2017) | gated cells; per-event targets and decays | EJ3 **tracks its level's drift and relaxes to it at δ** (c follows c̄'s drift; CCEI1 m4), with non-negative cells read linearly so the integral is closed. N-C is kin, not a nesting |
| **Neural CDE and jump ODEs** (Kidger et al. 2020; Rubanova et al. 2019; Jia and Benson 2019; De Brouwer et al. 2019, from memory except Kidger) | a path-driven state with jumps | the dt part solved in closed form; the control is the counting process of learned events plus the model's own non-arrival marks; causal live |
| **Discrete-time point-process GLMs and grouped survival** (Truccolo et al. 2005; Prentice and Gloeckler 1978; Haslinger et al. 2010, from memory) | the per-bin Bernoulli likelihood with a cloglog link; discrete rescaling | their hazard is a fixed-basis function of the past. EJ3's per-frame probability comes from a learned continuous state's closed-form compensator, so the same model is exact at every decimation and across gaps |
| **Intensity-free and fully neural TPPs** (Shchur et al. 2020; Omi et al. 2019, from memory) | closed-form next-time likelihoods | they model one inter-event law. EJ3 keeps per-type compensators for both people, so cross-excitation and ties are explicit, and the same state serves the feature forecast |
| **NTM, DNC, memory networks** | — | standalone: none. Hosted: EH1's content-addressed map, now with event rows |
| **Hawkes 1971** | λ = μ + Σα e^{−β(t − t_h)} | nested by flags, now with co-firing marks (TE5′) |
| **EH1 / EI1** | the harness, A8, K4, the read's form | standalone: a likelihood over times, no associations. **Hosted: EH1 with a timing likelihood at its bins, with no new line** |

**In short:**
- **What EJ3 represents that none of these does at once:** a fixed-size, event-driven state, exact over any gap, whose closed-form compensator gives each person's next change of each learned kind, scored exactly on the grid it is recorded on, with ties.
- **What the hosted arm adds:** that timing likelihood attached to content-addressed associations with certainty.
- **What neither represents:** overlay of two versions, recall of one moment, and the within-bin waiting law inside the map.

---

## 11. Budget (estimates from shapes; data-centre class and 24-GB home card)

**Factor:** home-card hours = data-centre-class (A100-80G) hours × κ_type, estimated at **1.3–2.0** (CCEI2 K1) until phase 0 measures κ_type on the actual card. Both columns are quoted, and the cut trigger compares measured time with κ_type × the table.

**EJ3 standalone.** The per-epoch cost is EI4's 1.0–2.0 h re-priced from ×1.35 to ×1.7 for the second backward: **1.26–2.52 h** per epoch.

| Phase | Runs | Data-centre GPU-h | Home-card GPU-h |
|---|---|---|---|
| 0 | tests (incl. TE4′, TE5′, TE9′, TE14′–TE17, `pp.*`), timing of both passes, `mem.reserved` | 0.4–0.6 | 0.5–1.2 |
| Gate | §8.4, ≈ 15 runs × 0.13–0.25 | 2.0–3.8 | 2.6–7.6 |
| Full runs | main; λ_PP = 0; `events = frames`; N-H | 5.0–10.1 | 6.5–20.2 |
| Timing comparator | GRU + cloglog hazard on frozen events | 0.5–1.0 | 0.7–2.0 |
| Seeds | main, 2 more | 2.5–5.0 | 3.3–10.0 |
| Long run | L = 1,200, two-level | 0.9–1.8 | 1.2–3.6 |
| K4 | phase in each full run; bias run | 1.5–3.2 | 2.0–6.4 |
| Evaluation | every level, floor, pull and `nonarrival` cell; exposure calibration; bin-level timing; carry | 1.0–1.8 | 1.3–3.6 |
| **Total** | | **≈ 13.8–27.3, central ≈ 20.5** | **≈ 17.9–54.6, central ≈ 34** |

- With `mark_grad_every = 4` (labelled; §3): about 10–20, central ≈ 15 data-centre, and ≈ 25 home-card central.
- Against EI4's 16 central and CCEI2's re-price of 19.5: +1 GPU-h, from the extra gate arms and evaluation cells.

**Hosted arm** (EI1-C store off with `events = channels`):
- A full run is EI1's C run (3.6–6.2 h) × 1.15 (rows and x) × 1.18 (thinned second backward) = **4.9–8.4 h**.

| Phase | Runs | Data-centre GPU-h | Home-card GPU-h |
|---|---|---|---|
| Gate | 3 runs at 20 %: channels; + `writer_times = events`; `mark_grad_every = 1` (timing only) | 2.9–5.0 | 3.8–10.0 |
| Full runs | C main, 1 seed + 2 seeds (the comparator without channels is EI1's booked C run) | 14.7–25.2 | 19.1–50.4 |
| Evaluation | bin-level timing on the frozen head; every level and `nonarrival` cell | 0.5–1.0 | 0.7–2.0 |
| **Total** | | **≈ 18.1–31.2, central ≈ 24.5** | **≈ 23.6–62.4, central ≈ 40** |

**Both together:** ≈ 45 data-centre central (32–58), ≈ 74 home-card central (41–117). That is under a third of CCEI2's first-wave figure on the home card. As in CCEI2's picks, it is a second-wave item unless the operator wants timing in the first.

**Memory on the 24-GB card:**
- standalone ≤ 12 GB;
- hosted about 13–14 GB (store off);
- both within the code base's reserved-memory rule with headroom.

---

## 12. What could reach Claude (named; nothing decided)

As EI4 §12: the expected time to each person's next change of each kind, the total expected rate, whose change is expected, and the slow levels c̄. With the row on, add whether a non-arrival mark has fired recently.

They drive nothing inside the operation. Whether any is offered to a coupling is the operator's (`send_snippets`, K9, Q36). **No numbers or words are proposed for Claude's prompt, and no fixed text.**

---

## 13. Ablation predictions (Principle 5; written before training; not evidence)

| Removed or changed | Predicted change |
|---|---|
| density-form likelihood in place of §2 | fitted rates biased low: about 9 % at 2 s⁻¹, about 30 % at the next-change rate of both people (≈ 8 s⁻¹; chk.py (a)); KS on the rescaled times fails by construction; carry little changed |
| λ_PP = 0 | L_pred about equal; timing NLL and KS clearly worse; fewer units between 2 and 60 s |
| `gate_marks = which` (EI4's gates) | L_pred about equal or slightly better at "off"; TE14′ residual non-zero; at "off", larger moments persist longer through the gain (a G5 change), not only through content |
| `nonarrival` on against off | standalone: after long non-arrival spans, his compensator falls faster and carry after silences changes; within ordinary conversation about equal. Hosted: the event rows' rates follow quiet stretches at `written`, and stay at the population level at `beliefs and evidence` |
| ζ unnormalised (EI4's s) | realised rates drift from the bank over training; overflow share > 0 on some streams; the rarest marks stop firing on those streams |
| `pp_exposure = session` | KS worse where absences occur (the flow cannot see absence) |
| hosted against EH1-C | feature L_pred about equal; bin-level timing NLL better than EH1-C with a per-bin rate head; certainty on event rows lowest after rare marks |
| hosted `writer_times = events` | fewer writes; carry across gaps slightly better; L_pred within sessions about equal or slightly worse |
| `events = frames`, `content = off`, `rho_state = off`, bank, floor 1/hour | as EI4 §13 |

---

## 14. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file (reports) | Where |
|---|---|---|
| a point-process likelihood of both people's events, learned kernels | X2 I29 (R54) | line (2), L_PP |
| an event-gated write with learned events | X2 I9 (R35, R39) | line (1)'s ε̄ |
| **unwriting on omission** (I9's second half), now as a drawn row, not a default | X2 I9 (R35, R39) | the non-arrival mark |
| a hazard read for timing | X3 C3 (R91, R102, R106) | the GRU comparator, on the same cloglog likelihood |
| an elapsed-time step; a gap is one step; rate invariance | X3 B7 (R79, R80, R122–R125) | the flow; the bank's law per second |
| presence as a point of the domain | X3 B8 (R73, R77, R120, R121) | ε × pres; censoring; exposure |
| a log-spaced bank of timescales | X1 S5; X2 I4 | r̄, ρ₀, the rate bank |
| a state-dependent timescale | X1 U6 | ρ̂ at events |
| a store of "when" | X2 I7 (R34, R37, R38, R40) | the flow |
| learned forgetting hazards | X3 B5 | r̄, δ |
| one law for both people | X3 A8; X2 I2; X1 S2 | one kernel bank, one state |
| a population prior plus a per-pair fast part | X3 D4; X2 I5 | c₀ and the levels |
| births at zero weight | X3 B13 | reset to c₀ |
| a bounded-influence weight | X3 B11 | ς |
| divisive normalisation by a pooled lived scale | X3 B10 | ζ = s/s̄ |
| the map family (hosted arm) | X3 B2 | §7 |
| a multi-horizon likelihood; contrast; sufficiency | X3 D1–D3; X2 I31, I32 | the harness's loss |

**Outside the X-files:**
- Mei and Eisner 2017 (read for EI4);
- Kidger et al. 2020 (read for EI4);
- Hawkes 1971; Prentice and Gloeckler 1978 (grouped-time cloglog); Truccolo et al. 2005 (discrete-time point-process GLM); Haslinger, Pipa and Brown 2010 (discrete time rescaling); Brown et al. 2002; Bengio, Léonard and Courville 2013 — all from memory.

**Left out, deliberately:**
- named onsets;
- a return intensity across gaps (it would learn the synthetic gap law);
- a non-arrival clock across gap steps (the same reason);
- Monte-Carlo compensators;
- spline-driven CDEs;
- an attention memory over events;
- scoring the non-arrival marks (self-prediction);
- a size-graded write gain at "off" (G1);
- a learned T_e;
- any act head, value or reward.

---

## 15. Objection table: every EI critic objection against EI4, with its repair and where it sits

| Source | Objection | Repair | Where |
|---|---|---|---|
| **CCEI1 EI4-S1** | the density likelihood on a 0.1-s grid at λΔt ≈ 0.8 is biased (5.5 for 8); ties have no density; time-rescaled KS fails by construction | interval-censored per-frame likelihood from line (2)'s compensator differences, exact on the grid, ties as a product; the bank's percentile e^{−kr_mΔ₀}; discrete rescaling; `pp.grid_unbiased`, `pp.ties` | §2; where-list (bank law); §8.3 |
| CCEI1 EI4-m1 | r̄ ≡ 0 gives 0/0 and a NaN gradient through `where` | double `where` on r̄s with s(1 − r̄s/2) below 10⁻⁴; TE4′ on value and gradient | where-list (small-rate form); §8.3 |
| CCEI1 EI4-m2 | N-H exact only with at most one mark per frame | under `jump = additive`, ε̄ := 1, z := Σ_kε_kα_k; TE5′ with co-firing marks | where-list (ε̄); §8.3 |
| CCEI1 EI4-m3 | learned T_e gets a fictitious gradient | T_e = 0.1 fixed on the ζ scale; the surrogate is a primitive | where-list; §3 |
| CCEI1 EI4-m4 | kinship wording | "tracks its level's drift and relaxes to it at δ"; N-C kin | §10 |
| CCEI1 J2 / slot EJ3 | events as EH1 channels scored at its bins, as a hosted arm | `events = channels`, the bin term, the J-a sub-flag, counted at 0 % | §7 |
| CCEI1 limit (expressivity) | no associations or certainty; delayed responses need many units | the hosted arm carries the events into the map with certainty | §1, §7 |
| **CCEI2 S1** | frame-quantised, often simultaneous events treated as continuous points | as CCEI1 S1; `pp_starts = events` is the exact sequence likelihood; `pp.discrete_exact` | §2 |
| **CCEI2 S2** | unbounded statistic, fixed-range histogram, saturation, bin quantisation, T_e trades with scale | rank ζ = s/s̄ (fixed 1-h window); fixed-edge histogram with overflow counters and interpolation; T_e fixed; rate and overflow logs; an alive condition; TE9′ | where-list; §3 |
| CCEI2 minor 1 | the second backward costs ×1.6–1.8, not ×1.35 | re-priced at ×1.7; `mark_grad_every = 4` labelled, chosen by phase-0 timing | §3, §11 |
| CCEI2 minor 2 | censoring at every face dropout truncates intervals | absence = ≥ 2 s without face and voice; dropouts mask marks only; exposure by calibration | §4 |
| CCEI2 minor 3 | min(1, Σε) has zero gradient when marks co-fire | ε̄ = 1 − Π(1 − ε) | where-list |
| CCEI2 minor 4 (K3) | NaN pitch and missing voice into a convolution and a recurrence | `clean` with validity channels in the convolution; `data.nan_free`, `ej3.nan_window` | where-list; §6.1; TE15 |
| CCEI2 minor 4 (K4) | slow rates learned only from in-chunk gaps | stated: initialisation + floor + ≤ 120 s pre-gap credit; the gradient-share log; the L = 1,200 run decisive | §5 |
| CCEI2 minor 5 | a new stand-alone code path | `ctfamily/` reuses `layout`, `lived`, `levels`, `norms`, `OperatorRows`, `ckpt`, the recipe; the event head lives in `harness/events.py`, shared with the hosted arm; N-H at the gate as the end-to-end check | §7, §8.4 |
| CCEI2 K5 | exposure is a modelling choice, not an operator slot | `pp_exposure` by calibration, no slot; the state-side stance kept apart as `omission.stings`' sub-row | §4, §9.2 |
| CCEI2 K6 | the doors to the forecast handle must be named | R8, R8′ (withheld change), R8-h (substituted marks in the hosted read); TE17, `guard.marks` | §9.5 |
| CCEI2 K1, K2 | home-card hours; reserved memory | both columns with κ_type; `mem.reserved`; the code base's memory rule | §6.5, §11 |
| **CCEI3 S1** | `omission.stings` fixed by construction (no written-state level) | a learned non-arrival mark drawn ½ / ½ (row `nonarrival`), the clock sub-row ¼ / ¼; the unrepresentable stances labelled; the hosted arm carries the same row (`written` / `beliefs and evidence`), since its event rows would otherwise write non-arrival by construction; none chosen | where-list; §7; §9.2 |
| **CCEI3 S2** | G1 through the marks: the gates read which marks fired, a coarse size | the gates and ρ̂ see only the four any-bits, at every level; mark identities only in the candidates; `gate_marks = which` reported only; TE14′ perturbs features | where-list; §9.1; §8.3 |
| CCEI3 minor 3 | response curves must not inject events | realised events only; injection is R8 | §8.4 (logs); §9.5 |
| CCEI3 minor 4 | P10 "strongly" overclaimed | "one core; a two-term objective" | §16 |
| CCEI3 minor 5 | the `detach` placement | no place in EJ3; the mark never releases anything; EJ6 records the three candidate placements, none decided | §9.6 |
| CCEI3 ruling 1 (EI1, binding on every slot) | the no-place list | restored for EJ3 | §9.6 |
| CCEI2 §0 bookkeeping | td-C quoted as 193 or 223 | EJ3 quotes EH4-C at 223 (CCEI1's accepted comparator) and its own −5.3 % against EI4 on one script | head of file |

---

## 16. Principles served, and own objections

**Principles:**
- **Long-term goal:** "the timing feels right". Following with a lag is a cross-compensator, learned and scored on the grid.
- **P1:** events are learned changes in continuous features.
- **P2, partly:** the total expected rate is a candidate arousal-like **reading**, never a variable. No valence-like quantity is proposed.
- **P3, weak form only:** one law for both seats. It does not invert her generator (EJ4's slot).
- **P4:** the fast loop never waits.
- **P5:** §13.
- **P6:** not served, and no reward. The non-arrival mark is not a need.
- **P10: one core; a two-term objective** (CCEI3 minor 4). The factorisation into marks and times is not exact, because the harness scores marks at fixed horizons.

**Own objections, each with a repair or a stated limit:**
1. **The gates are now coarser.** The write gain cannot tell a large change from a small one, or two kinds from one. *Limit:* this is G1's price, paid at every level so no input depends on the level. Content still reads everything. `gate_marks = which` measures the cost and is reported only.
2. **The non-arrival mark's rate r_∅ is a design constant**, like the bank. *Repair:* the ¼ s⁻¹ arm is reported. The mark's meaning (an expected count that did not come) is model-relative and learned through Λ.
3. **The hosted arm's weight heads read the present frame's mark bits.** That is context under EH1's G1, but a critic could rule it a coarse size of the present. *Repair, if so ruled:* feed x only the per-seat any-bits (a gate arm `x_marks = any`), which keeps the convolution's gradient path. It is not adopted by loss, so as not to choose a G1 reading by loss.
4. **Every-start scoring still weights long intervals.** *Limit:* `pp_starts = events` is the exact sequence likelihood and is reported beside it.
5. **The bin-level comparison for standalone EJ3 uses the no-update flow,** which is biased when changes are likely. *Labelled:* the frame-level timing NLL is the primary timing metric. The bin-level one is the common ground with the hosted arm.

**Left open (for the critics and EJ6):**
- whether v9 gives `nonarrival` its slot (requested; until then the draw is the entrant's own, outside u, and the row is reported "not laid out");
- whether the hosted arm's mark bits in x are context or size under G1 (own objection 3);
- whether the hosted arm should also run at S in the full runs (booked at the gate only).

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
