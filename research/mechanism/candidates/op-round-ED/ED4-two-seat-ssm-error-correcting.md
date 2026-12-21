# ED4: the two-seat SSM made error-correcting

Round ED, slot ED4. Designer ED4, 2026-12-21. Parent: op-round-EC/EC3-two-seat-ssm-that-anticipates.md (EC3). The slot asks for EC3 deepened: the memory's rows fed into the in-loop guess so that the write corrects errors, or the lived-future arm (J-B) by default, with a bound that says something; the 60-s arm as the paired default; absences trained to a day (harness v3); K4's word clause as a configuration. This design does both of the first two. The silent map holds what followed moments like this one, for both people, over seven windows to 60 s, relative to a learned population map. Each slot corrects its own forecast by its own error. The map's next-frame rows join the seat's in-loop guess, so the surprise that moves her state is what neither the population nor this life's map expected. The default write is a convex combination per entry, so the map stays inside the range of what was lived, at every retention floor, every absence length and every clock setting.

Read: ED brief (00-brief.md); problem-core-operation.md (both decisions); brief.md (Goal, Principles); Report 128; EC3, EC1 (its Gated DeltaNet settings and layout), critic-CCEC1, critic-CCEC2, critic-CCEC3, the EC brief's harness v2 amendments; EB6 (§1–§6); EB3 (its bins); the X-files for the entries cited; research/graves-2014-neural-turing-machine.md (the project's reading of Graves, Wayne and Danihelka 2014, arXiv 1410.5401v2, Eq. for the erase-and-add write); research/data-prep/seamless-spec.md (M1, M7, M10); engine/boundary/aec.py and voice.py (names only); training/data/loader.py (field names and shapes only). Ba et al. 2016 and GLA were read in the original by EC3 and checked by CCEC1; I rely on those readings and did not re-read them. Sparsemax (Martins and Astudillo 2016) and Mamba are cited by name. Private checks in /tmp/claude-0/ED4/ (chk.py: parameter, state and cost counts; the hull bound under random sparsemax writes, 2·10⁵ steps, no violation; the delta-rule counter-example; the z ball; the Jensen inequality; len.py: symbol counts) are not evidence. The text derives each of them. No data was opened, and nothing was trained or simulated.

---

## The operation (three equations)

For each seat s ∈ {her, him}, with s̄ the other seat and **the same parameters in both seats**, at processed step t with elapsed time δt_t:

**(1) Guess and surprise: the guess includes the map's next-frame rows**

  [μ̂ˢ_t, ŝˢ_t] = G[LN(zˢ_{t−1}); φ(δt_t)] + R_{δt} Mˢ_{t−1} kˢ_t,  eˢ_t = m^{s̄}_t ⊙ (ν + 1) ⊙ rˢ_t ⊘ (ν + rˢ_t ⊙ rˢ_t),  rˢ_t = (o^{s̄}_t − μ̂ˢ_t) ⊙ exp(−ŝˢ_t)

**(2) Present state: stable coupled seats, driven by what the map expects**

  zˢ_t = aˢ_t ⊙ zˢ_{t−1} + (1 − |aˢ_t|) ⊙ π_t (C̃ z^{s̄}_{t−1} + B xˢ_t + Q Mˢ_{t−1} kˢ_t),  aˢ_t = exp(iω ⊙ Δˢ_t − max(ε δt̃⁰_t, Δˢ_t ⊙ softplus(b_κ))),  Δˢ_t = δt̃⁰_t · softplus(W_Δ[LN(zˢ_{t−1}); c] + b_Δ)

**(3) The map: each slot corrects its own forecast of what followed, written late, relaxing to the population map**

  Mˢ_t = W₀ + (𝟏𝟏ᵀ − Hˢ_t) ⊙ diag(Γˢ_t)(Mˢ_{t−1} − W₀) + Hˢ_t ⊙ (Vˢ_t 𝟏ᵀ − W₀),  Hˢ_t = diag(ηˢ_t ⊙ mˢ_t) K̃ˢ_t,  Γˢ_t = exp(−δt̃_t ⊙ max(ε_W, softplus(W_Γ[LN(zˢ_{t−1}); c] + b_Γ))),  ηˢ_t = 1 − exp(−δt_t · softplus(W_η[LN(zˢ_{t−1}); c] + b_η))

**Notation (projections, fixed embeddings and primitives only; no further equations).**
- **Key of the moment.** kˢ_t = sparsemax(W_k LN(zˢ_{t−1}) / T) ∈ Δ^{K−1}, with exact zeros (Martins and Astudillo 2016). It is read at step t and filed as moment t. A softmax key is an arm.
- **Rows of M.** M ∈ ℝ^{R×K}, R = n_b · 2 · F, F = 68 live channels, rows in seat order (own person, then other person) within each **bin**. Bin h of moment t is the window (T_{t−1} + a_h, T_{t−1} + b_h] in seconds after the time T_{t−1} of the state that made the key. **Default bins (EB3's seven, the layout CCEC2 F8 proposed for the map family):** 0–0.1, 0.1–0.5, 0.5–1, 1–2, 2–5, 5–15 and 15–60 s. n_b = 7, R = 952. **Paired default:** EC3's three bins (0–0.1, 0.1–0.5, 0.5–2 s), R = 408 (§7).
- **Delayed keys K̃ˢ_t ∈ [0, 1]^{R×K}.** Row p holds the key of the moment whose bin h(p) closed at this step (the first processed step with T_t ≥ T_{τ−1} + b_h), divided by its largest entry: k_τ / ‖k_τ‖∞. Keys come from a ring of key **logits** with their timestamps, 60 s long (600 entries at 10 Hz), recomputed by sparsemax at the current T, attached to the graph within a chunk, invalidated at a gap step. The matrix is never formed: the rows of a bin share one key.
- **Several or no closings in one step (harness v3, CCEC2 F7).** If no moment closes bin h, the bin's rows have m = 0. If two (or, rarely, more) moments close bin h in the same step, they are **merged into one write**: the key is the mean of their keys (still on the simplex), the value the presence-weighted mean of their windows, m their mean weight. The write stays one convex step (§2).
- **Values Vˢ_t ∈ ℝ^R: what actually followed.** Row (o, h, f) is the presence-weighted mean of live channel f of person o over the window of the moment that closed bin h. In training it is read from the harness's read-only `lived` handle (H3, prefix sums on the 100-ms grid, every frame, not only processed steps); live, from trailing sums of the last 60 s. A window that runs past the end of its interaction is closed at the interaction's last frame, and its covered share enters m. Values are data: no gradient flows into them.
- **Row weight mˢ_t ∈ [0, 1]^R:** the presence share of that person and channel over the window × the key's ring validity × the configured write factors (§9): `self_write` s_self on rows holding her features; `k4_write` per channel group (face, head, voice, words) on rows holding his. On a gap step m = 0.
- **Guess map R_{δt} ∈ ℝ^{136×R}.** A fixed selection of the other-person rows of the bins covering (0, δt], weighted by overlap (at δt = 0.1 s it is bin 0 exactly), placed in the μ̂ half; zero on the ŝ half. G's word-emission row passes through a sigmoid with ŝ = 0, as in EC3.
- **Presence gate π_t ∈ {0, 1}:** 1 on ordinary steps, 0 on the harness's gap step. It is the harness v2 rule "a step across a gap carries presence 0" applied to the whole bracket.
- **Gates.** W_Γ and W_η output one value per row group (2 n_b = 14 groups: person × bin), broadcast over the 68 channels, plus a static per-row bias b_Γ, b_η ∈ ℝ^R.
- **Clocks.** δt is the step's elapsed time. δt̃⁰ is the time the present state sees: δt on ordinary steps, the `absence_clock` on gap steps. δt̃ ∈ ℝ^R is the time each map row sees: δt̃⁰, plus the `partner_drain` time on rows holding his features, on gap steps only (§9).
- **Floors.** ε and ε_W are true floors (max leaves every faster rate unchanged). In this design neither is needed for boundedness (§2); both are `own.time`-adjacent configurations.
- **As in EC3:** xˢ_t = [uˢ_t; eˢ_t; q_t] with uˢ_t ∈ ℝ^{128} the harness's shared encoder E_in on that seat's own person, q_t the four live turn channels (`vad_live`, `stt_word_emits`, own then other); φ a 16-d sinusoidal embedding of log δt; c ∈ ℝ^{10} the configuration vector (§9); ν = exp(ν̃) per channel (∞ when the `innovation_bound` row says off); C̃ = c_C · C / max(1, max_i Σ_j |C_ij|) with c_C ≤ 0.9 an architecture constant; complex quantities (z, a, B, C, Q) run as real (Re, Im) pairs.
- **Q** is one linear map ℝ^R → ℂ^{320}, stored factored as Q₂(I_{n_b} ⊗ Q₁), with Q₁ ∈ ℝ^{48×136} shared over bins and Q₂ ∈ ℂ^{320×336}.
- D_θ, the harness's read-out, reads LN(z^her_t) only, outside the loop. **M is silent:** it is read only by the guess of line (1) and the drive of line (2).

**Count.** Three display lines, each assigning one new quantity: e (1), z (2), M (3). μ̂, ŝ and r are projections of z and M through named primitives; H, Γ and η are gates (one linear map through one named primitive, times the delayed-key matrix). Every other item is a fixed embedding, a fixed selection, a ring buffer or the `lived` handle.

**Longer or shorter than EC3. Longer, by about 10 %.**
- In one convention (whitespace, `_`, braces, the seat superscript and combining marks removed; the key's where-clause included), EC3's three lines are 350 symbols and ED4's are 385 (/tmp/claude-0/ED4/len.py). EC3's own convention gave EC3 391; compare only within one convention.
- Line (1): **+10**, the map's rows in the guess (CCEC1 S1 repair A; the brief).
- Line (2): **+2**, the presence gate π_t, which makes absence exact (§2).
- Line (3): **+21**. The ρ-term of EC3 is gone (CCEC1: "the ρ flag then leaves line (3)"). The population map W₀ and the convex per-entry form are added.
- Key: **+2** (sparsemax for softmax).
- No new function kind is added; sparsemax replaces softmax.

**In words.**
- **Line 1.** Each seat guesses the other's next live features from its own present state (G) plus what its map says followed moments like this one in the next 0.1 s. What it failed to guess, whitened by its own predicted spread and down-weighted by a learned Student-t weight when implausibly large, is the surprise e. An unseen face is missing data, not evidence.
- **Line 2.** The present state z holds 320 damped rotating modes per seat with a clock it sets itself. It moves toward its drive by the fraction (1 − |a|), so neither seat nor the coupled pair can grow without bound. The drive is the other seat, her own known input with her surprise and the turn channels, and **what the map expects of both people over the next minute**. Over an absence the drive is off and every mode keeps its content at its own rate.
- **Line 3.** The map is written late: when 5 s have passed since a moment, what both people did 2–5 s after it is written against that moment's key, and likewise for each bin. Each slot that the key touches moves **its own** forecast toward what actually came, by a fraction set by the row's learned gain and the slot's share of the key. Between writes every entry relaxes toward the population map W₀ at the row's learned rate. So M − W₀ is what living with this partner taught her beyond the population, held per slot of lived context.

---

## 1. Shapes, parameters, state, cost

**Dimensions:** n = 320 complex modes (640 real); K = 64 slots; F = 68; n_b = 7; R = 952; d_x = 128 + 68 + 4 = 200; c ∈ ℝ^{10}.

**Live-parity channels** (loader.py fields, as EC3 and EC1): `face_bs` 52; `head_deg` (scaled) and `head_xyz` 6; `voice`, the 9 VOICE_COLS including `vad_live`; `stt_word_emits` clipped to {0, 1} for e and as log(1 + ·) for values. F = 68 per person. These are the only channels in e, V and the guess. Offline `speech`, `word_onsets` and released text are loss targets only (harness v2).

**Parameters** (one set θ, shared by both seats; E_in, the Mimi and text embeddings, W_z and D_θ belong to the harness):

| Name | Shape | Count | Role |
|---|---|---|---|
| B | ℂ^{320×200} | 128,000 | known input into modes |
| C, c_C | ℂ^{320×320}, scalar | 204,801 | coupling between seats (c_C ≤ 0.9) |
| W_Δ, b_Δ | (640 + 10) → 320 | 208,320 | state-set clock |
| ω, b_κ | 320, 320 | 640 | frequencies, per-mode damping |
| LN on z | 2 × 640 | 1,280 | one LayerNorm before every read of z |
| W_k, b_k, T | 640 → 64, scalar | 41,025 | key of the moment |
| Q₁, Q₂ | 136 → 48 (shared over bins); 336 → ℂ^{320} | 6,576 + 215,040 | the map's read into mode space |
| W_Γ, b_Γ (group), b_Γ (row) | 650 → 14, 952 | 10,066 | state-set retention per row |
| W_η, b_η (group), b_η (row) | 650 → 14, 952 | 10,066 | state-set write gain per row |
| G | (640 + 16) → 68 × 2 | 89,352 | in-loop guess of the other's next frame |
| ν̃ | 68 | 68 | Student-t degrees of freedom per channel |
| W₀ | 952 × 64 | 60,928 | the population map: what followed moments in each slot, for anyone (X3 D4) |
| G_need | n_d × 64 | 0 trained | need port into the read query; zero and frozen on Seamless (§9) |
| **core total** | | **976,162** | inside EB6's 1.0 M ± 10 % (EC3: 941,906) |

The three-bin paired default has R = 408 and the same total with Q₁'s width raised to 112 (§7).

**State per seat:** z ∈ ℂ^{320} (640 numbers); M ∈ ℝ^{952×64} (60,928); a ring of 600 key logits with timestamps (38,400, fp16). Shared by the pair, live only: trailing sums of both people's 68 channels and presences over 601 frames (163,472; training uses the `lived` handle instead). **About 0.36 M numbers for the pair, about 1.2 MB, fixed for ever** (EC3: 66,944 numbers). M starts at W₀ at her birth; in training at each session stream.

**Inputs per step:** both people's live features and presence (2 × 68 each); E_in output (2 × 128); q (4); δt, δt̃⁰, δt̃ per row group (2 × 14); the gap flag; c (10); the scheduled-sampling flag; the values of windows that closed (training: `lived`; live: trailing sums).

**Outputs per step:** zˢ_t and eˢ_t for both seats; r_t = LN(z^her_t) ∈ ℝ^{640} to the harness (W_z, D_θ and the H1 linear path).

**Cost per pair-step** (multiply-adds; private count): per seat, C 0.41 M, Q 0.26 M, W_Δ 0.21 M, B 0.13 M, G 0.09 M, W_k 0.04 M, gates 0.02 M, and the map (decay, read, write) 0.30 M. **About 2.9 M per pair-step** (EC3: 2.5 M); about 60 MFLOP/s at a live 10 Hz. Memory per step is constant.

**Saved activations** (CCEB2 G5; CCEC2): M is 0.49 MB per stream-step for both seats (fp32), and the backward of line (3) needs the decayed map once per step.
- B = 128, checkpoint every 50 steps: about 0.75 GB of boundaries plus about 6 GB for the recomputed segment. **About 8 GB peak.**
- B = 256, checkpoint every 25 steps: about 3 GB plus about 6 GB. **About 11–12 GB peak.**
- Both fit one 24-GB card. These are arithmetic from the shapes, not measurements.

**Time per epoch** (EB6 §6.6 arithmetic; an estimate): about 1.0·10⁸ processed steps per epoch, so 3.9·10⁵ sequential steps at B = 256. At 6–10 ms per fused step (torch.compile or a short Triton step plus CUDA graphs per chunk, CCEC2 F6), **0.65–1.1 h per epoch at B = 256**, 1.1–2 h at B = 128. A plain Python loop is 3–5× slower.

---

## 2. What the write does, what it converges to, and the bounds

### 2.1 The per-entry form, and why it corrects errors

Line (3) is, entry by entry,

  M_pj ← (1 − h_pj) · [W₀_pj + Γ_p (M_pj − W₀_pj)] + h_pj · V_p,  with h_pj = η_p m_p k̃_j ∈ [0, 1],

since η ∈ [0, 1], m ∈ [0, 1] and k̃ = k/‖k‖∞ ∈ [0, 1]^K. It is a decay toward W₀, then a move of each touched slot toward what actually followed, by a fraction h.
- **Each slot corrects its own error.** The error of slot j on row p is V_p − M̄_pj. A write multiplies it by (1 − h_pj). This is the online M-step of a mixture whose responsibilities are the key (X3 B2's form, without its evidence count, which is ED2's slot).
- **It descends a bound on the guess's error.** Per row, the write reduces ℓ_p(M) = Σ_j k̃_j (V_p − M_pj)², each term by the factor (1 − h_pj)². By Jensen, (V_p − (Mk)_p)² ≤ Σ_j k_j (V_p − M_pj)² ≤ ℓ_p(M), since k is on the simplex and k_j ≤ k̃_j. So every write lowers an upper bound of the squared error of the very recall that line (1) adds to the guess and line (2) adds to the drive. The sign of the step does not depend on any learned closed loop: the value is data, and the error is the slot's own. This is the repair of CCEC1 S1 and CCEC2 S1 in its strongest form: the write cannot feed on its own output.
- **The guess sees the map.** The bin-0 other-person rows of Mk are the map's forecast of the other's next frame. Line (1) adds them to G's guess (CCEC1 S1 repair A). So e is what neither the population (G and W₀) nor this life's map (M − W₀) expected, and the same rows are corrected by the same frame one step later. As living makes the slot means right, e shrinks where lived context predicts him, and the state is moved less by what it has come to expect.
- **The delta arm.** Replacing the per-slot error by the recall's error, M̄ + diag(ηm)[V − (M̄ ⊙ K)𝟏]K̃ (EC1's GDN-γ with seven bins, gain over ‖k‖∞ as CCEC1 asked of EC1), descends the recall's error itself and can superpose slots. It loses the hull bound below: with M = (1, −1), k = (½, ½) and V = 1, three unit writes give M = (2, 0), outside the range of everything written (private check). It is kept as an arm, with ‖M‖ against stream length in the gate.

### 2.2 What M converges to

Fix a row p and a slot j, and take h̄_j, the average write fraction per step that slot j receives (η times its average key share). For stationary lived futures, the expected lived part D = M − W₀ satisfies D* = h̄_j (E[V_p | j] − W₀_pj) / (1 − (1 − h̄_j) Γ_p), so to first order

  M*_pj − W₀_pj ≈ [h̄_j / (h̄_j + 1 − Γ_p)] · (E_j[V_p] − W₀_pj).

- **With Γ → 1** the slot holds the recency-weighted, key-weighted mean of what followed moments filed in it: an integrator with zero residual (CCEC1 m3).
- **With a floor**, the lived deviation is shrunk toward the population map by the ratio of forgetting to writing. That is an empirical-Bayes shrinkage, and nothing in the line names it. Numbers at the trained floors (private arithmetic, 0.1-s steps):

| retention floor ε_W | slot written every step (h̄ = 0.02) | slot touched 1/16 of the time (h̄ = 0.00125) |
|---|---|---|
| 1/day | 0.006 % lost | 0.09 % lost |
| 1/h | 0.14 % | 2.2 % |
| 1/10 min | 0.8 % | 12 % |
| 1/min | 8 % | 57 % |

  These residuals are what the floor costs. They are written beside the claim, as CCEC1 m3 asked.
- **Extinction.** A regularity that stops is overwritten by what comes instead, at the slot's gain. An expected burst that does not come writes the quiet that came. No rule names omission.
- **Order and content.** Keys from her state mean the same outward moment is filed differently in different inner contexts, and the write is order-dependent (later moments overwrite). Two seats keep two maps, each in its own seat order.

### 2.3 Bounds that say something at the training floor and over day-long absences

**(a) The map, at any floor, any clock, any absence.** Each step is a convex combination of the old entry, W₀ and the new value (decay: Γ ∈ (0, 1]; write: h ∈ [0, 1]; merged closings stay one convex step). By induction from M = W₀,

  min(W₀_pj, min_τ V_p,τ) ≤ M_pj,t ≤ max(W₀_pj, max_τ V_p,τ)  for every t.

- This holds for ε_W = 0, for any `absence_clock` (raw, scaled, stopped), any gap length, any `partner_drain`, any rates the gates produce, and any order of steps. The floor is no longer what bounds the map. The private check ran 2·10⁵ random sparsemax writes with random gates and found no violation.
- **In numbers.** V is a presence-weighted mean of standardised live features. With the data clip of the `innovation_bound` row at c SD, |M_pj| ≤ max(|W₀_pj|, c): 8 at the 8-SD setting. At the "off" setting it is the largest lived bin mean, which is finite on finite data, with QC-flagged frames entering only as presence 0. **EC3's bound at the same floor was about 2·10⁴** (CCEC1), and CCEC2 estimated a drift of up to about 450 per chained session; this bound is the data's own range.
- The recall Mk is a convex combination of entries, so it obeys the same bound. So do the guess correction R_{δt}Mk and the drive Q M k up to ‖Q‖.

**(b) The present state.** With d_max = sup_t ‖B x_t + Q M_{t−1} k_t‖∞, every mode obeys |z_i,t| ≤ |a_i| Z + (1 − |a_i|)(c_C Z + d_max) when Z bounds both seats. So the ball ‖z‖∞ ≤ max(‖z₀‖∞, d_max / (1 − c_C)) is invariant (private check with random complex a and coupling at c_C = 0.9: no excursion).
- d_max is finite and depends only on θ and the clip: u is LayerNorm output; e is bounded by the Student-t weight ((ν + 1)/(2√ν), 1.25 at ν = 4), or with the cap off by the clip and ŝ (a linear read of a LayerNormed state); q ∈ [0, 1]; M is bounded by (a).
- It does not depend on Δ, the floors, the clocks or the gap length. The gate logs ‖z‖∞ / d_max.
- **What LayerNorm hides is now small.** CCEC1 noted that EC3's large QWk could take over z's direction silently. Here QMk is bounded by the data range, and its share of the drive is logged (§7).

**(c) A day-long absence (harness v3).** On the gap step π_t = 0, m = 0, e = 0, and the ring is invalidated:
- z ← a ⊙ z: each mode keeps its content at its own rate over δt̃⁰, decided at the last frame before the gap. Nothing drives it, so the step is exact for any length. Splitting a gap into substeps with rates held gives the same result, because exp is a semigroup and the bracket is 0. EC3's `gap_substeps` is no longer needed. Absence does not depend on operation order (harness v2).
- M ← W₀ + diag(Γ)(M − W₀): each row's lived part relaxes toward the population map at its own rate over δt̃. Rows with retention of days keep most of it over a day; the rest return toward W₀. With `partner_drain`, rows holding his features see extra time.
- After a day, modes initialised at damping times up to one day keep about e^{−1} of their content; faster modes are near 0. LN rescales what survives, so the first key after the gap is set by the direction of what survived. If nothing survives above LN's ε, the key is the learned default sparsemax(b_k/T). Both regimes are in training, because gaps are sampled to a day (§3).
- **Numerics:** on gap steps the phase ω·Δ is computed in float64 and reduced mod 2π before the complex exponential (Δ can reach 10⁵ s); exp of a large negative argument underflows to 0, which is the right limit.
- **Live**, a run of presence-0 steps is one gap step at the return, with rates from the last present frame, or equivalently ticks with rates held. Where a conversation ends live is the engine's boundary, the same one the harness marks as an interaction's end.

---

## 3. Training data and objective (harness v2 and v3)

**Data.**
- Seamless Interaction, `official_split = train`, both people, through the loader's per-person fields at 100 ms, served by EB6's session cache and stream iterator. A session's interactions come in a fresh random order each epoch, with one **gap step** between them.
- **One absence law for every entrant (harness v3, F1):** δt_gap = 0 with probability 0.1, otherwise log-uniform on [10 s, 1 day]. The gap flag and log δt are given to every entrant. Carry gain is reported per gap decade.
- **Frame-rate dropout** per EB6 §4 (decimation 1, 2, 3 and 2 % jitter, same seed for every entrant). Bins, delays and the ring are in seconds; closings follow the merge rule in the notation.
- Validation and test: `eval_disjoint` and the person-disjoint `v3_split` test. Similar two-person corpora count only if extracted by the same pipeline. Nothing is scripted or simulated.

**Objective** (EB6's common loss with the v2 amendments, plus one logged term of ED4's own):

  L = L_pred + β Σ_d max(λ_fb, KL_d) − α · InfoNCE + L_next

- L_pred: the masked likelihood of both people's 69 channels and the words group at horizons τ log-uniform on [0.1, 30] s, from the shared 64-d code of r_t = LN(z^her_t), with the **H1 shared linear path** from r_t outside the bottleneck. Reported with and without the path. 60-s lookahead (H4). Bottleneck noise on the decoder input only, never on the state path.
- L_next: per seat, the Gaussian NLL (Bernoulli on the word-emission row) of the other's next live features under (μ̂, ŝ) of line (1). It trains G (and, through the guess, W₀ and the map's use). It is logged separately. Every comparison uses L_pred.
- **Harness v3 (F2):** ED4 is also reported once with L_next off, against the GRU. G then learns only through e's effect on z; the prediction is a small loss at 0.1–0.5 s and none beyond 2 s.
- Targets are cut at the end of each interaction. Values are cut likewise (notation), and the ring is invalidated at the gap, so nothing written spans two interactions.

**How slow rates get gradient under 60-s truncation (harness v3, F5).** Within a 600-step chunk, the gradient of a slow rate r through Γ^n is about −n δt Γ^n: it says whether decay helps within a minute, and it cannot tell one day from one week. The informative path is the **gap step inside a chunk**. There ∂Γ/∂ log r = −δt̃ r Γ, which is of order 1 whenever δt̃ r is of order 1. Because gaps are log-uniform from 10 s to a day, every rate between about 1/day and 1/(10 s) meets gaps that inform it. The loss after the gap pays for content written before it, in the same pair. The same holds for the slow modes of z (|a| over δt̃⁰).
- **Recipe consequence:** the iterator draws a random chunk phase per stream per epoch (a code change, no line), so a gap falls anywhere in its chunk; about half the gaps then have at least 15 s of their chunk on each side. In the paired L = 1,200 run, at least 30 s.
- **What is still not trained:** rates slower than a day (no gap is longer), and keys of the far bins through their own writes. A moment's 15–60-s bin closes about 600 steps later, so it lies in the same chunk only for the chunk's first moments. W_k is trained mostly by reads, which use the same slots, and by the near bins. The L = 1,200 run gives the far bins' writes gradient for half their moments. EC1's trace arm is the cheaper alternative and is not repeated here.

**Why this objective makes her state carry what the Principles ask (and where it does not).**
- **Anticipation acquired by living, to a minute.** M pays only by making later forecasts better, through the drive and the guess. The loss rewards a map whose slots hold what followed moments like this one, for both people, up to 60 s. It also rewards that this improves over a session and survives gaps, which the comparison by interaction index and gap decade measures. Nothing names what is anticipated.
- **What lasts is defined against the population.** W₀ is shared by everyone. Only M − W₀ is about this pair. What living rewrites is therefore a deviation from the population, per slot of lived context, and it is bounded by what was lived.
- **Others through her own body (Principle 3).** Both seats run one law. Her model of him is her seat run on his features, and her map's other-person rows hold his lived futures in her body's channel coordinates. Mirroring can emerge and is not prevented (D171). The NTM note's warning applies: a store whose content is his features and whose read reaches her expression invites a delayed-copy program. Whether it is learned is measured (§7, lag correlation), and K4 decides what of his may write (§9).
- **Surprise is what this life did not expect.** Because the map's next-frame rows sit in the guess, e measures what neither the population nor this life's map predicted. Her state moves less by what she has come to expect from him, and the learned Student-t weight bounds any one moment's influence, unless the `innovation_bound` row turns it off.
- **Predictive sufficiency** (the harness's bottleneck) keeps in z only what predicts. Clusters of predictively equivalent states are where unlabelled categories could form (X3 D3).
- **Nothing optimises his face or engagement (Principle 6).** Every term is a proper score or a discrimination of a real future.

**Honest limits.**
- Sessions are about 30 minutes, with about 1.2 sessions per person. Retention beyond a day is extrapolated, and retention beyond a session is trained only through sampled gaps between a session's interactions, whose true order and spacing Seamless does not record.
- Seamless has no body, so no valence and no need is trained; the need port is zero and frozen.
- Partners co-vary mostly in turn timing and smiles. The map may hold mostly turn-level structure at 0.1–2 s and slower conversational structure at 5–60 s; the bins only say where it could.

---

## 4. Comparison with existing operations

**Neural Turing Machine (Graves, Wayne and Danihelka 2014; through the project's reading).** NTM writes each memory location i by erase-then-add, M_t(i) = M_{t−1}(i)[1 − w_t(i) e_t] + w_t(i) a_t.
- **Line (3) is this write with the add vector tied to the erase vector**, a_t = e_t ⊙ V_t, with e_t = η ⊙ m per row and w = k̃ per slot. That tie is what makes every step convex and gives §2.3's bound. NTM leaves a and e free.
- What line (3) adds: keys **delayed per row block**, so a moment's future is written when it has happened; exact elapsed-time decay toward a trained population map; gates set by a recurrent state. What it lacks: NTM's location addressing (shifts, sharpening, interpolation with the previous weighting), which it does not need, because it never iterates over its memory.
- NTM's controller reads its memory into outputs. Here the read is silent, into a guess and a drive.

**Gated cells (LSTM, GRU, sLSTM).** Entry by entry, line (3) is a GRU update, h ← (1 − u) ⊙ h + u ⊙ h̃, with the update gate factored as row gain × delayed slot key (u_pj = η_p m_p k̃_j) and the candidate h̃ = V, lived data rather than a learned function. A gated cell of width C holds C numbers and no binding of context to outcome; this holds R × K = 60,928 bindings per seat, written in one shot by a fixed form. sLSTM is the closest gated cell with recurrent gate inputs, and it has neither the delayed keys nor the two seats.

**S4, S4D, LRU, Mamba.**
- Line (2) with M = W₀, C = 0 and Δ fixed is LRU's normalised diagonal form. The clock is set by the state, not by the input (Mamba's Δ).
- **Line (3) is itself an elementwise selective SSM over R × K channels**: transition (1 − H) ⊙ Γ, input H ⊙ (V − W₀). With gates and keys from the current input, it is a Mamba-form diagonal recurrence and runs as a parallel scan. That is the **scannable nesting arm** (§7, baseline 8): the per-slot write is exactly scannable, which EC3's main arm was not. What differs from Mamba: the selection is factored (row × slot) and delayed per row, its input is a future b_h after the key, its fixed point is W₀, and the gates read the recurrent state.

**Linear attention, fast weights, DeltaNet, Gated DeltaNet.**
- Ba et al. (2016) write A ← λA + η h hᵀ: auto-associative and additive, bounded only by λ. GLA writes S ← Diag(α)S + kᵀv: additive, decay per key column from the input, write gain 1. Both are additive, so their bound needs the decay. The per-slot write is not additive: it **replaces** a share of the entry, so its bound needs none.
- DeltaNet and Gated DeltaNet correct the error of the **mixture recall**, V − M̄k; that is ED4's delta arm (EC1's GDN-γ restricted to seven bins, read only through an SSM's guess and drive). It can superpose slots and loses the hull bound (§2.1).
- The per-slot write corrects each **slot's** error, V − M̄_j. It descends a Jensen upper bound of the recall's error. It is X3 B2's online-EM step without the evidence count, and the arm comparison decides between them.

**Attention.** Softmax attention recalls any past frame exactly, at a cost that grows. M k is a fixed-size read over per-slot conditional means of what followed. It cannot recall a single moment exactly (EB2's, EC2's and ED3's store does). What it has that attention lacks: constant cost for months; content relative to a population prior; exact elapsed-time decay; and a write that keeps the memory inside the range of what was lived.

**KalmanNet (Revach et al. 2022).** A learned recurrent gain on innovations; line (1) with B e has its shape. KalmanNet keeps no lasting, content-addressed association, has no two tied seats, and its innovation is not measured against a lived map.

**Titans, TTT.** Those update a memory by the gradient of a memory-local loss. ED4's write is the gradient step of ℓ_p with a per-entry step h ∈ [0, 1], a closed form; the memory's output is a guess and a drive, not a read-out.

**What none of them has in one operation:** one law in two seats, so he is read through her own body; evidence only as surprise, measured after her lived map; a stable coupled pair with a state-set clock; and a silent, content-addressed map **of what followed moments like this one over the next minute**, written late, in which every write is convex, so that what lasts is bounded by what was lived.

**What ED4 can learn that EC3 cannot:** anticipation at 5–60 s by default; a map that cannot swamp the present state whatever the floor or the absence length; lived content as a deviation from a population map; surprise measured after this life's map. **What EC3 had that ED4's default drops:** surprise as the stored value (now the EC3-main arm, gate only) and the ρ flag. **What EC1 has that ED4 does not:** the yield (size decides what lasts), ten doubling bins aligned to the loss, one map written by both seats.

---

## 5. Ingredients (cited to the X-files) and what was left out

| Ingredient | Where | X-file entry (and through it) |
|---|---|---|
| One law in two seats, weight-tied | both seats | X2 I2; X1 S2 |
| Read him through her own body | shared G; her map's other rows | X1 R1 |
| Signed, bounded coupling between two bodies | C̃ in (2) | X2 I3 |
| Write by innovation | e, measured after the map | X3 B1 |
| Own acts as known input | u in x | X3 B3; X2 I24 |
| Presence as missing data | m in (1) and (3); π on gap steps | X3 B8 |
| Bounded-influence (Student-t) weight, ν learned | (1) | X3 B11 |
| Damped complex modes, normalised gain | (2) | X1 S4; X3 A2 |
| Log-spaced timescales | init of b_κ, b_Γ | X1 S5; X2 I4 |
| State-set clock | Δ | X1 U6; X2 I13 |
| Elapsed-time step, configured absence clock | δt̃⁰, δt̃ | X3 B7 |
| A silent part that changes response, not display | M read only by guess and drive | X1 S3 (its property) |
| Values filled in by what followed, written as each window passes | delayed keys, bins, `lived` | X1 S8 (in a map, as EB3) |
| Per-slot correction toward the observation (online-EM step, without the evidence count) | (3) | X3 B2 |
| Matrix fast-weight state with gated decay | (3) | X3 A3; X1 U1 (without its momentum line) |
| Population prior with per-person adaptation | W₀ and M − W₀ | X3 D4 |
| Learned forgetting rate per row, log-spaced groups | Γ | X3 B5 |
| Event-gated retroactive write; unwriting by what came instead | late write | X2 I9 |
| Need keys a read, never shifts a mean | need port (configuration) | X3 D6 |
| Multi-horizon likelihood of both people | L_pred | X3 D1; X1 T1 |
| Contrast with a shifted partner | InfoNCE | X3 D2; X2 I31 |
| Predictive-sufficiency bottleneck | the harness's KL | X3 D3 |
| Habit prior named | her own-act rows of D_θ | X3 C2 |
| Affect as reads of the operation | §8 | X3 C4 |

Outside the X-files: NTM's erase-and-add write (through research/graves-2014-neural-turing-machine.md); sparsemax by name.

**Left out, on purpose:**
- **EC3's surprise-valued Hebbian write as the default.** It is kept as a gate-only arm (§7). Its bound needs the floor, and its sign needs a learned loop.
- **A learned ρ between the arms (CCEC2 S1).** It is not needed: the default is self-bounded from initialisation, and a fourth quantity between two value types would make line (3) longer.
- **The yield** (EC1; a fourth line here) and **per-association certainty** (EC6/ED2; a fourth line here). Both are the map family's answers, and ED1 compares them at equal state.
- **An exact episodic store and replay** (EC2/ED3): a line each.
- **EC3's `gap_substeps`:** no longer needed (§2.3c).
- **Momentum on M**, regime posteriors, energy descent, unitary transport, and everything on the X-files' dropped lists.

---

## 6. Forward pass (≤ 30 lines, shapes)

```python
# b streams; seats 0 her, 1 him; sw=[1,0]; n=320 complex modes; R=952 rows (7 bins x [own 68; other 68]); K=64
def ed4_chunk(O, Mk, U, q, dt, dt0, dtw, gap, now, cfg, ss, lived, dec_her, st):  # O,Mk:[b,T,2,68] dtw:[b,T,2,14]
    z, M, Lr = st                        # z:[b,2,n]c  M:[b,2,R,K]  Lr: ring of key logits + times [b,2,600,K+1]
    Ct = c_C*C/clamp(C.abs().sum(1).max(), min=1); Zs = []
    for t in range(T):                   # checkpoint every 50 steps (B=128) or 25 (B=256)
        lz = LN_z(ri(z)); h = cat(lz, cfg)                                      # [b,2,650]
        lg = W_k(lz); k = sparsemax(lg/T_k)                                     # [b,2,K] key of moment t
        rd = einsum('bsrk,bsk->bsr', M, k)                                      # M_{t-1} k_t   [b,2,R]
        mh, s = G(cat(lz, phi(dt[:,t]))).view(b,2,68,2).unbind(-1)
        mh = mh + R_dt(rd, dt[:,t]); mh, s = bern_rows(mh, s)                   # guess incl. the map's next rows
        O_t = O[:,t].clone(); O_t[:,0] = where(ss[:,t,None], dec_her(lz[:,0]).detach(), O[:,t,0])  # her only
        r = (O_t[:,sw] - mh)*exp(-s); nu = nu_of(cfg)                           # nu = inf when the cap is off
        e = Mk[:,t,sw]*k4_evid(cfg)*(nu+1)*r/(nu+r*r)                           # eq 1   [b,2,68]
        x = cat(U_of(O_t, U[:,t], ss[:,t], cfg), e, q[:,t]*k4_q(cfg))           # [b,2,200]
        D = dt0[:,t,None,None]*softplus(W_D(h))                                 # [b,2,n]
        a = cexp_phase64(omega*D, -maximum(eps(cfg)*dt0[:,t,None,None], D*softplus(b_kap)))
        pi = (~gap[:,t]).float()[:,None,None]
        z = a*z + (1-a.abs())*pi*(z[:,sw]@Ct.T + x@B.T + Q2(Q1(rd.view(b,2,7,136)).flatten(-2)))  # eq 2
        Lr = push(Lr, lg, now[:,t], gap[:,t])                                   # timestamped; a gap invalidates
        Kd, V, m = closings(Lr, lived, now[:,t], bins, cfg, T_k)                # [b,2,7,K],[b,2,R],[b,2,R]; merged
        Kt = Kd/Kd.amax(-1, keepdim=True).clamp(min=1e-6)                       # each key over its largest entry
        Gm = exp(-rowexp(dtw[:,t])*maximum(epsW(cfg), softplus(rowexp(W_G(h)) + b_G)))   # [b,2,R]
        eta = 1 - exp(-dt[:,t,None,None]*softplus(rowexp(W_eta(h)) + b_eta))           # [b,2,R]
        H = (eta*m)[...,None]*blockexp(Kt)                                      # [b,2,R,K] (formed per bin block)
        M = W0 + (1-H)*Gm[...,None]*(M - W0) + H*(V[...,None] - W0)             # eq 3 (convex per entry)
        Zs.append(z)
    return stack(Zs, 1), (z, M, Lr)      # r_t = LN_z(ri(z[:,0])) -> W_z, D_theta, H1 path
```

`closings` returns, per bin, the merged key of the moments whose window closed in (now_{t−1}, now_t] (zero key and m = 0 if none), their values from `lived` with presence share, ring validity and the write factors (`self_write`, `k4_write`) in m; it never reaches past an invalidated entry. `rowexp` broadcasts the 14 row-group gates over 68 channels; `blockexp` broadcasts a bin's key over its 136 rows. `dec_her` is the harness decoder's 0.1-s mean of her features from her current code (her renderer path, CCEC2 m2), detached. `k4_evid` and `k4_q` zero his groups under the strict K4 reading (§9). `cexp_phase64` reduces the phase in float64. On a gap step every input and mask is 0, `pi` = 0, and dt0, dtw carry the configured clocks.

---

## 7. Training recipe, baselines, ablations

**Initialisation.**
- b_κ: damping times log-spaced over 0.1 s to 1 day; ω: half 0, half log-spaced in [0.1, 4π] rad/s.
- W_Δ = 0, b_Δ = softplus⁻¹(1), so Δ = δt at the start.
- b_Γ: retention log-spaced over the 14 row groups from 1 min (bin 0) to 1 day (bin 6), row biases 0; W_Γ = 0.
- b_η: η ≈ 0.02 per 0.1 s; W_η = 0.
- W_k orthogonal, T = 1; W₀ = 0 (the train-split mean of standardised features) plus noise of 0.01; Q at 0.1/√336 scale; C × 0.1; c_C at 0.45 of its 0.9 ceiling; ν̃ = log 4.
- M = W₀ at each stream start.

**Recipe.**
- **Streams and chunks.** B = 256 session streams (128 if memory is short), truncated BPTT over **L = 600** steps (EB6 default, H5), with state (z, M, ring) carried and detached at chunk boundaries. Random chunk phase per stream per epoch (§3).
- **Paired long-truncation run (H5):** L = 1,200, given equally to ED4's no-map nesting and to the GRU.
- **Configuration sampling per stream** (§9): `k4_write` per group from {0, ½, 1} (all ones with p = 0.5) and the strict bit with p = 0.2; s_self uniform on [0, 1]; ε on {0, 1/day, 1/h}; ε_W on {0, 1/day, 1/h, 1/10 min}; the `innovation_bound` pair (cap, clip) drawn as (learned ν, ∞) 0.4, (learned ν, 8 SD) 0.2, (learned ν, 4 SD) 0.1, (learned ν, 2 SD) 0.05, (off, ∞) 0.25, with the clipped share logged per channel. All are given in c.
- **Scheduled sampling (CCEC2 m2).** Her person only, because live he is always observed. With probability ramped from 0 to 0.25 per step, her observed features are replaced by the harness decoder's 0.1-s mean of her features from her current code: her renderer path, as live. It is detached; it is a draw from the decoder only on streams whose renderer configuration is "draw". Mimi codes and text are not replaced; that remains the parity gap (EB6 M10).
- **Optimiser.** AdamW, lr from the gate (3·10⁻⁴ expected), cosine, weight decay 0.01 (none on ω, b_κ, b_Γ, b_η, ν̃, W₀), gradient clip 1.0, bf16 matrix products, fp32 recurrence and map.
- **Logs (EB6 §6.2 plus):** ‖M − W₀‖ per row group against stream length (flat by §2.3a; a rise means a bug); ‖z‖∞/d_max; the share of the drive from QMk against Bx; the share of μ̂ from R_{δt}Mk against G; write size ‖H ⊙ (V − M̄)‖ by bin over a session; key support size and slot-usage entropy; the gradient norm through e → z → G → e; per-gap-decade carry gain.
- **Curriculum:** (1) single interactions; (2) chained sessions with the v3 absence law; (3) the paired L = 1,200 run. A failure is located by stage.

**The 60-s and 2-s layouts are paired defaults** (CCEC1 m1, CCEC3 S1). Both are trained with the same budget, seeds and recipe; the three-bin layout raises Q₁'s width to 112 to stay at 0.98 M. The decision rule (below) chooses between them on L_pred at 2–30 s on interactions k ≥ 2.

**Baselines it must beat** (EB6's harness: same E_in, D_θ, H1 path, carried state, ±10 % core; the v3 absence law for all):
1. Persistence and a per-channel linear AR (floors).
2. GRU (two seeds).
3. sLSTM.
4. Mamba-2.
5. Gated DeltaNet.
6. Whole-session Transformer (upper bound for recall), with the Transformer-XL control.
7. KalmanNet-style: a GRU fed ED4's e (without the map's guess rows) and no map.
8. **Scannable nesting (Mamba-form):** G from the current input only; Δ, Γ, η and k from the current input only; line (3) is then an elementwise selective scan (§4), trained with a parallel scan. The gap is the worth of state-set gates. For the delta arm the scannable form is GLA-form with value-row decay and a delta rule (chunkwise WY), named as such (CCEC1 m2).
9. **ED4's own nesting baseline, decisive: no lived map** (η ≡ 0, so M ≡ W₀: the population map is still read by the key, and nothing of this pair is kept). The gap is the worth of living.
10. **EC3 exactly by flags:** three bins, W₀ = 0, no guess rows, softmax keys, one-step key lead, value = box-mean surprise with the Hebbian bracket (ρ = 0) or EC3's J-B (ρ = 1). Gate only, with ε_W sampled from {1/min, 1/10 min, 1/h} as CCEC2 asked, stop-gradient on its surprise values (CCEC2 m1), and ‖W‖ against stream length under EB6's 10× rule.

**Decision rule (EB6 §6.5, pre-registered).** ED4 counts only if it beats baseline 9 on L_pred at 2–30 s on interactions k ≥ 2 by more than both twice the across-seed SD and the bootstrap half-width; otherwise it is scored as baseline 9. Then the layout (7 against 3 bins) is chosen by the same test, then the write form (per-slot against delta). Results are reported with and without the H1 path, and with L_next off against the GRU (F2).

**Ablations, each with its prediction written now (Principle 5):**
- **No lived map (η = 0).** Loses at 2–30 s on k ≥ 2, the loss growing with interaction index and shrinking with gap decade; little difference at 0.1 s.
- **No guess rows (R_{δt} = 0).** L_next and ‖e‖² worse late in sessions; small L_pred loss at 0.1–0.5 s; none beyond 5 s.
- **No drive read (Q = 0, the map only in the guess).** Loses at 0.5–30 s, where only the drive carries anticipation into the state.
- **Three bins against seven.** Equal at ≤ 2 s; seven bins win at 5–30 s on k ≥ 2 if minute-scale regularities are in the data.
- **Delta arm.** Wins only if slots must superpose (it should help most at small K). Its ‖M‖ rises with stream length where per-slot stays flat; more spread across seeds.
- **Softmax keys.** The per-slot write blurs every slot toward the global mean: 2–30-s gain on k ≥ 2 shrinks; key entropy high.
- **W₀ = 0 (no population map).** Worse 2–30-s L_pred on the first interaction of a session (k = 1); little difference later.
- **Γ constant per row** (no state-set retention). Worse late-session NLL after the context changes, measured by interaction index.
- **ε_W high (1/10 min) against 0.** Carry gain falls in the gap decades above 10 min; no change below.
- **s_self = 0 fixed.** Her own-row forecasts at 2–30 s worse late in sessions; her habit prior moves less.
- **M in the H1 path (not silent).** Measures what silence costs; if it wins, silence is a stated price.
- **Low-dimensional version (CCEC3 G4): n = 16 modes and K = 8 slots.** Prediction: the carry gain over the no-map nesting vanishes on sessions whose interactions are diverse (high key entropy across interactions) and survives on homogeneous ones; the participation ratio of z drops below 8.
- **Untied seats; C = 0; ν = ∞.** Worse on eval-disjoint people; his seat stops improving her self-prediction; worse on low `face_present` frames.

**Measures:** EB6's list, plus carry gain per gap decade, write size by bin over a session, the lag correlation of e with past slot occupancy (should fall over a session), the lag correlation of her forecast with his features 0.5–5 s earlier (the copy program, measured, not prevented), slot-usage entropy, wall time per epoch and live µs per step.

**GPU-hours (estimates, one 24-GB card):** gate, six entrants ≤ 2 h each (ED4-60 s, ED4-2 s, delta arm, no-map nesting, scannable nesting, EC3 by flags) ≈ 12; full runs, one epoch, ED4-60 s ≈ 1, ED4-2 s ≈ 0.8, no-map ≈ 0.7, scannable ≈ 0.4, delta ≈ 1, L_next off ≈ 1 → ≈ 5; two more seeds for the chosen layout and its nesting ≈ 3.5; the paired L = 1,200 run with the GRU ≈ 3. **About 23–25 GPU-hours**, within the second-wave allowance the EC critics proposed for this line (CCEC2 ~15 for EC3 and EC4 together; CCEC3 10–15 for EC3). A lean version (no delta arm, one extra seed) is about 15.

---

## 8. Label-free reads, habit prior, handles (nothing decided)

**Reads (Principle 2; never set, driving nothing):** innovation energy ‖e‖² (after the map); the mean clock Δ̄; the write size per bin (how much she is learning now, and at what reach); the living share ‖(M − W₀)k‖ (how much of her present expectation comes from living rather than the population); the anticipated drive ‖Q M k‖ against ‖B x‖. No fitted probe stands for valence; valence is defined only through a body port the operator may attach later (X3 C4).

**Habit prior.** Her own-act rows of D_θ at τ = δt are a population habit prior π₀. What rewrites it by living is M, through the drive into z. With s_self > 0 this includes what her own acts were like after such moments.

**Handles a later coupling with Claude could use** (Principle 4; nothing decided): R2-code from LN(z^her) (EB6 §7.2); R1-habit (her forecast of her own words); R3-hazard; the key k with the living share and the anticipated drive (what this moment recalls, and how much of it is lived). **R1-effect**, a score of her drafts by her forecast of his response, sits at **`seek.forecast` / L27, the operator's switch: listed, not proposed, not wired** (CCEC3 m3). None of `send_snippets`, K9, Q36 or K4 is decided. No fixed text for Claude is proposed.

---

## 9. Configurations the operator chooses (no switch decided)

| Configuration | Settings | Switch it sits beside | How training prepares for every setting |
|---|---|---|---|
| `absence_clock` (δt̃⁰, and δt̃ on all rows) | raw δt; scaled α·δt; stopped (0) | **`own.time`** | the v3 absence law (0 with p = 0.1, log-uniform 10 s–1 day); the clock enters exact decays, so any setting uses trained rates |
| `partner_drain` (extra δt̃ on gap steps) | none (default); a configured extra time; full (his rows to W₀) | **`mourn.drains`** | not trained (no partner is lost in Seamless). Its object is **something of his alone**: the rows holding his features in both seats' maps (her map's other-person block, the him seat's own block), whose values are only his features. Its effect is exact given the rates, and it returns those rows toward W₀, which is the state every training stream starts in. A separate row from `own.time`, never merged |
| `partner_drain_scope` | his map rows (default); also the him seat's slow modes of z | `mourn.drains` | as above |
| Damping floor ε (z), true floor | 0 or a rate | `own.time`-adjacent | sampled {0, 1/day, 1/h}, given in c |
| Retention floor ε_W (M), true floor | 0 or a rate | `own.time`-adjacent | sampled {0, 1/day, 1/h, 1/10 min}, given in c. **0 live is in distribution, and the map stays bounded at 0** (§2.3a) |
| `innovation_bound` (the singular evening): **one row** holding the Student-t cap on e (learned ν with its floor ν_min, or off: ν = ∞) **and** the clip level of standardised live inputs and values | default: learned ν, no clip (QC-flagged frames as presence 0); off: no cap, no clip | the singular evening | sampled jointly per stream, including fully off (0.25) and clips at 8, 4, 2 SD; the clipped share logged per channel (CCEC3 G1). **No other cap on one moment's evidence exists in ED4**: the write is linear in V, and h ≤ 1 limits the fraction of an entry replaced, not the size of what is written |
| K4: `k4_write` | per group (face, head, voice, **words**) ∈ [0, 1]: whether his features of that group write the rows holding them, in both seats. At 0 they still condition the state and the key | K4 | sampled per group {0, ½, 1} |
| K4: `k4_evidence` (the strict reading) | off; on: his groups whose `k4_write` is 0 are also removed from her e, from her q (his `vad_live`, his `stt_word_emits` for the words group), and from the him seat's own input u | K4, K4b | sampled (p = 0.2), given in c |
| K4's **word clause** (CCEC3 G5) | the two readings on record: (i) learning only: `k4_write[words]` = 0 (his `stt_word_emits` rows never written; his live text still enters E_in as conditioning); (ii) learning and the value of acts: as (i), and nothing more is needed here, because ED4 values no act. A third, broader reading (his words also removed as conditioning) is `k4_evidence` with the words group, plus his live text removed from E_in | K4 | (i) and the broader reading are reached by the sampled factors; the E_in text removal is a harness flag, sampled with the strict bit |
| `self_write` s_self | [0, 1] on rows holding her features | ϑ_N-adjacent | sampled uniform per stream |
| `need_acts_stored` (ϑ_N) | live values of her rows: her need-free act, her realised act, or a mix | **ϑ_N** | none trained (no need in Seamless); her rows are written from whichever stream this row names |
| `need_query` (need port) | none (default); G_need d_t added to the logits of the **read** query only (drive and guess), never to the write key, never to a value (X3 D6); or precision scaling of e by need | Principle 6 | zero and frozen on Seamless; not trainable without a body |
| Renderer | mean or draw | — | the scheduled sample follows it per stream |
| Text lag / live text | EB6's live-rebuilt text or lagged released text | live parity | as EB6 |

**Architecture constants, not configurations:** the coupling ceiling 0.9, the bins (7 or 3, chosen by the decision rule), n, K.

**Arms the comparison chooses (not switches):** `write_form` (per-slot | delta), `key_map` (sparsemax | softmax), `bins` (7 | 3), `seat_maps` (one per seat | one shared map in seat order, as ED1's layout), `gap_drive` (off | held at the gap's start, to measure the π gate).

**Her own side, live (harness v3, F3): one named source per channel.**

| Her channel | Training source | Live source |
|---|---|---|
| `face_bs` (52) | MediaPipe ARKit means of a recorded person | the renderer's commanded ARKit weights, averaged over the render frames inside each 100-ms frame |
| `face_present` | share of video frames with a face | 1 while her face is shown, 0 when it is not |
| `head_deg`, `head_xyz` (6) | MediaPipe pose | the renderer's head pose, in the same units, through the per-person calibration (spec M1) |
| `voice` (9, incl. `vad_live`) | engine/boundary/voice.py `frames` on her audio | the same `frames` on her Kokoro output, taken digitally before the speaker |
| `stt_word_emits` | the live recogniser on her audio | the same recogniser run on her Kokoro output, so that the emission delay matches training |
| Mimi codes (E_in) | Mimi on her audio | rustymimi on her Kokoro output (PyTorch–rustymimi parity unmeasured, spec M7) |
| live text (E_in) | MiniLM of live-rebuilt `stt_words` | the same, rebuilt from the recogniser on her Kokoro output |

**Her voice in his microphone (harness v3, F4).** If her synthesized voice leaks into his microphone, his `vad_live`, voice columns, word emissions and Mimi codes contain her, and two things break in ED4: her seat counts her own voice as surprise about him, against X3 B3; and her map's other-person rows store her voice as his. The Mac parity check measures his channels while only she speaks, with engine/boundary/aec.py's LiveAEC on. If residual bleed remains, a harness presence gate on his voice channels during her speech is the measured remedy. It is a data-quality mask, like the QC flags, not a mechanism, and it is not decided here.

**On the singular evening.** One very large moment, with the cap and clip off, writes its whole size into the slots its key touches, at the row's gain. It lasts as long as those rows' Γ keeps it and until later moments filed in the same slots replace it. A slot cannot protect one moment from later ones. Whether such a moment may be kept is the operator's question; the `innovation_bound` row is where it is answered. No room is built for it.

No switch is decided, and no fixed text for Claude is proposed.

---

## 10. Every EC critic objection to EC3, and its repair here

| Objection (source) | Repair in ED4 |
|---|---|
| **The main arm is a Hebbian integrator; whether it limits itself depends on the sign of a learned closed loop (G ∘ (1 − \|a\|) ∘ Q); Q is read-side and does not precondition the write** (CCEC1 S1) | The default write corrects each slot's own error against lived data (§2.1). Its sign depends on no learned loop, and each write lowers a Jensen bound of the recall's error. The Hebbian arm survives only as baseline 10, gate only |
| **Its bound ηV_max/(1 − Γ_max) ≈ 2·10⁴ at ε_W = 1/day is vacuous** (CCEC1 S1) | The map stays inside [min(W₀, V), max(W₀, V)] entrywise, for every floor including 0 (§2.3a). In numbers: \|M\| ≤ max(\|W₀\|, c), 8 at the 8-SD clip |
| **LN hides a large QWk, which silently takes over z's direction** (CCEC1 S1) | QMk is bounded by the data range (§2.3a–b); the drive share of QMk against Bx and ‖z‖∞/d_max are logged |
| **The innovation fixed point is a characterisation, not a convergence proof** (CCEC1 S1) | The per-slot fixed point is derived (§2.2): the shrunk, recency- and key-weighted slot mean of what followed, with the shrinkage factor h̄/(h̄ + 1 − Γ). Convergence of an entry is that of a convex EMA |
| **Repair A: W's bin-0 other rows into the in-loop guess** (CCEC1 S1) | Adopted in line (1): R_{δt} M k, with overlap weights when δt > 0.1 s. e is measured after the map |
| **Repair B: J-B as default, shortening line (3)** (CCEC1 S1) | Adopted: values are what followed (lived features of both people), relative to W₀. The ρ flag is gone |
| **Log the closed-loop gain per row group** (CCEC1 S1) | Logged as the change in next-step ‖e‖² per unit write along the written key, per row group; plus the guess and drive shares |
| **Three bins reach 2 s; give the long-bin arm the main arm's budget** (CCEC1 m1) | Seven bins to 60 s are the default and three bins the paired default, at equal budget; the decision rule chooses (§7) |
| **The scannable nesting is GLA with value-row decay; name it "GLA-form"** (CCEC1 m2) | The default's scannable nesting is an exact elementwise selective scan (Mamba-form, §4). The delta arm's is named "GLA-form with value-row decay and a delta rule" |
| **"Zero residual" needs Γ → 1; state the floor's numbers** (CCEC1 m3) | §2.2's table: 0.006 %–57 % of the lived deviation lost, by floor and slot use |
| **Open-loop integration until Q learns its sign; drift ~15 per chunk and ~450 per session; Jacobian 1/‖z‖ stalls training** (CCEC2 S1) | The default cannot drift: \|M\| ≤ the data range from the first step, so z's scale is bounded and LN's Jacobian does not collapse. ‖M − W₀‖ against stream length is a gate condition (flat expected) |
| **Make ρ a learned scalar from 1** (CCEC2 S1) | Not adopted, with the reason: the default is self-bounded from initialisation, and a learned blend would add a quantity to line (3). The two value types are compared as arms (default and baseline 10) |
| **Sample ε_W from {1/min, 1/10 min, 1/h} rather than 1/day** (CCEC2 S1) | For the default the floor no longer bounds anything, so ε_W is sampled {0, 1/day, 1/h, 1/10 min} as the `own.time`-adjacent row it is. CCEC2's grid is used for the Hebbian baseline 10 |
| **‖W‖ against stream length in the gate, under the 10× rule** (CCEC2 S1) | Added for every write form |
| **Gradient through the values (V a box mean of e; ŝ inflated to shrink writes)** (CCEC2 m1) | Default values are data (no gradient). Stop-gradient on the surprise values of baseline 10 |
| **Scheduled sampling: her person only; source from her renderer path** (CCEC2 m2) | Her person only, from the harness decoder's 0.1-s mean of her features (detached), a draw only under "draw" (§7) |
| **Gap range [10, 600] s** (CCEC2 m3; CCEC3 m1, G2) | The v3 law: 0 with p = 0.1, else log-uniform 10 s–1 day; carry gain per gap decade (§3) |
| **F1 one absence law** (CCEC2) | As above, for every entrant |
| **F2 the extra term (L_next) is extra supervision** (CCEC2) | Reported with L_next off against the GRU; every nesting baseline carries it (§3, §7) |
| **F3 her side live, one source per channel** (CCEC2) | Table in §9 |
| **F4 her voice in his microphone** (CCEC2) | Added to the Mac parity check with LiveAEC on; what bleed would break in ED4 is stated (§9) |
| **F5 slow rates under 60-s truncation** (CCEC2) | Gradient through gap steps inside chunks; random chunk phase; what is still not trained is stated (§3) |
| **F6 compiled kernels for step-by-step designs** (CCEC2) | Stated; time per epoch is given for a fused step (§1) |
| **F7 zero, one or two closings per step** (CCEC2) | Closings found by timestamp; none: m = 0; several: merged into one convex write (notation) |
| **F8 one layout for the map designs** (CCEC2) | ED4 uses EB3's seven bins, the layout F8 proposed, with a timestamped ring of key logits; F and bins follow ED1's final layout by flag; `seat_maps = shared` is an arm |
| **Breadth: what lasts is anticipation of the next 2 s** (CCEC3 S1) | Seven bins to 60 s by default; the 2-s layout is the paired default (§7) |
| **G1: the clip sits on the singular-evening row but is trained at one level** (CCEC3 m2) | Cap and clip sampled jointly, including fully off (0.25), given in c, clipped share logged (§7, §9) |
| **`seek.forecast` wording leaned toward "off"** (CCEC3 m3) | "Principle 6's territory" dropped; R1-effect listed as a row at the switch, not proposed, not wired (§8) |
| **G4: no low-dimensional ablation** (CCEC3 m4) | n = 16, K = 8, with its prediction (§7) |
| **G5: K4 says nothing of his word-emission row** (CCEC3 m5) | `k4_write` has a words group; the word clause's readings are written as configuration settings (§9) |
| **Need entry: options listed, none given a place** (CCEC3, fit table) | `need_query` (into the read query only, X3 D6) and `need_acts_stored` (ϑ_N) are rows (§9) |
| **Structurally impossible in EC3: minute-scale bindings** (CCEC3, breadth) | Now possible (seven bins). Still impossible, stated: exact recall of one episode, size-dependent lifetimes, a read spread from the state |
| **Under K4 lasting-masked his face still moves z, which keys W** (EC3's own objection 8, carried) | Kept as stated: the key is conditioning. `k4_evidence` removes his groups from every input path of both seats for the strict reading |
| **ED brief: absences trained to a day** | §3 (law), §2.3c (what a day does, exactly), §3 (how the day-scale rates get gradient) |
| **ED brief checklist: no second fixed cap outside `innovation_bound`** | Stated in §9: none exists; h ≤ 1 bounds a fraction, not a size |
| **ED brief checklist: `partner_drain` must act on something of his alone** | His map rows in both seats, whose values are only his features (§9) |
| **ED brief checklist: the clip sampled in training** | §7 |

---

## 11. Objections I expect to ED4, each with a repair

1. *A per-slot write cannot superpose: one slot holds one mean.*
   - Granted; that is the price of the bound. K = 64 slots with sparsemax supports of a few slots give mixtures at read time. If superposition matters, the delta arm wins on the decision rule, and ED4 is then scored with the delta write and its weaker bound, stated. Raising K is the cheaper alternative (the map is 0.49 MB per stream-step at K = 64).
2. *Slot collapse: the drive moves z toward keys whose slot it recalls, so a few slots may take every moment.*
   - The loss pays for slots whose futures differ. Slot-usage entropy and support size are logged. Repair if usage collapses: a per-slot temperature from usage, or top-k keys (EC1's arm). Neither adds a line.
3. *G and W₀ both forecast the population's next frame, so they are identified only up to their sum.*
   - Harmless for the forecast; the guess share of R_{δt}Mk is logged, and only M − W₀ is read as "lived".
4. *The π gate is a choice: during an absence, the expectation could keep driving the state.*
   - It is the harness v2 rule (presence 0) applied to the whole bracket, and it is what makes absence exact and order-free (§2.3c). The `gap_drive = held` arm measures the alternative.
5. *Far-bin keys get little gradient from their own writes.*
   - Granted (§3). Reads train W_k on the same slots; the L = 1,200 run gives the far bins' writes gradient for half their moments; EC1's trace arm is the next step if the far bins stay dead.
6. *The map is 2.3× EC3's W, and the step is ~15 % dearer.*
   - B = 256 fits with checkpointing every 25 steps (§1); the three-bin paired default costs EC3's size. The decision rule says whether the minute reach is worth it.
7. *His features stored as content and read toward her expression invite a delayed copy (the NTM note's warning).*
   - Mirroring is allowed (Principle 3, D171). The lag correlation of her forecast with his past features is measured. K4's rows decide what of his may write.
8. *The merge rule loses the difference between two moments closing in one step.*
   - About 2 % of steps after jitter; the alternative (two convex writes in sequence) keeps the bound and costs one more block write in those steps; it is a code flag.

No switch is decided in this file, and no fixed text for Claude is proposed.
