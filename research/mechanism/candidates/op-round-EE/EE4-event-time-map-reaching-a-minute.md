# EE4: the event-time map, bounded and reaching a minute

Designer EE4, round EE, 2026-12-21. Slot (00-brief.md, EE4 row): **ED5 with ED4's per-slot convex write** (so the write no longer feeds on its own output without bound), **event keys delayed by about 0.5, 5 and 30 s** (so the lasting map reaches a minute), **chunks in observed seconds for the whole event family, with ragged batching**, and **the K = 1 nesting stated correctly** (EC4 with tied gates).

**What I read.**
- The EE brief.
- problem-core-operation.md (both decisions and the coordinator's note).
- Report 129 and Report 128 in report.md, plus report.md's K4 lines for rounds CH and CI (lines 248 and 261).
- ED5 in full.
- ED4's three equations and §9 (its write and its K4 paragraph).
- ED1's layout and its J-E line (§1, the "J-E" item).
- All three ED critiques in full for ED5 and their shared sections (CCED1 §7–9; CCED2 G1–G9 and §4–6; CCED3 G1–G3, the checklist and §7).
- EC4's three equations.
- The X-file entries cited in §6.
- training/data/README.md and loader.py, only as ED5 already reports their shapes. I re-read neither and opened no data.

**Primary sources.** As in ED5: Mei and Eisner (arXiv 1612.09328, eqs. 5–8) as read by EC4 and CCEC1; NTM's erase-and-add as read by ED4 (research/graves-2014-neural-turing-machine.md); Gated Slot Attention eq. 6 as read by CCED1; DeltaNet and Gated DeltaNet by name; sparsemax (Martins and Astudillo 2016). I did not re-read any of them for this file.

**No data was opened. Nothing was trained or simulated.** Private algebra checks are in /tmp/claude-0/EE4/ (chk.py, len.py). They are not evidence. They confirm five things:
- the per-entry write keeps every entry in the hull of C₀ and (−1, 1) over 2·10⁵ random writes, with window-mean keys, the evidence clock, a random keep mask and random decay. No violation was found;
- at K = 1 with one lag group, line (3) equals EC4's line (3) with f̄ tied to 1 − ῑ and the value measured from the rest (error 6·10⁻¹⁷). The independent-gate arm equals EC4's line (3) exactly (error 10⁻¹⁶);
- the flow still solves its ODE (residual 2·10⁻¹¹);
- the parameter, state and multiply-add counts below;
- the line lengths.

---

## The three equations

For each seat σ ∈ {her, him} (shared weights; the seat index is dropped), after merged event i at time t_i and until event i + 1, with τ = t − t_i and q_i = sparsemax(ℓ_i / T) the key of event i:

**(1) flow:**  c(t) = C₀q_i + e^{−δ_i τ} ⊙ (c_i − C₀q_i) + δ_i τ ⊙ φ((δ_i − ε) τ) ⊙ e^{−ε τ} ⊙ (C_i − C₀) q_i

**(2) fast jump:**  c_{i+1} = f_{i+1} ⊙ c(t_{i+1}) + ι_{i+1} ⊙ z_{i+1}

**(3) map jump:**  C_{i+1} = C̄ + diag(ῑ_{i+1}) Q̃_{i+1} ⊙ (v_{i+1}𝟏ᵀ − C̄),  C̄ = C₀ + e^{−ε (t_{i+1} − t_i)} ⊙ (C_i − C₀)

**Objects.**
- c ∈ ℝ^D are the fast cells (D = 256).
- C ∈ ℝ^{D×K} is the **lived map** (K = 128, the frozen layout's slot count).
- C₀ ∈ ℝ^{D×K} is the population map, a trained parameter.
- **The D cells form n_h = 4 lag groups of 64 cells each**, h(d) ∈ {0, 1, 2, 3}. All groups are read by the same present key q_i in (1). Each group is written under its own **delayed key** in (3).
- **Q̃_{i+1} ∈ [0, 1]^{D×K} is the write-key matrix.** Row d is the key of its group: Q̃_{dj} = φ_{h(d)} · q̄_{h(d), j} / ‖q̄_{h(d)}‖∞ · (1 − κ_{h(d), j}), where:
  - q̄_0 = q_i, the previous event's key (ED5's write key);
  - q̄_h for h = 1, 2, 3 is the **lived-time mean of the key in force** over the lag window [t_{i+1} − b_h, t_{i+1} − a_h], with (a_h, b_h) = (0.5, 5), (5, 30) and (30, 60) s, taken over observed time only, from a ring of stored key logits sized in seconds;
  - φ_h = min(1, ΔT_h / (b_h − a_h)) is the evidence clock: ΔT_h is the observed time that entered window h since the last write, and φ_0 = 1;
  - κ_{h,j} ∈ {0, 1} is the `keep_singular` mask (§8.2), 0 unless the operator sets it.
  - The matrix is never formed: the rows of a group share one key.
- **The written value v_{i+1} = tanh(W_v [x̃_{i+1}; log(τ_{i+1} + 0.01 s)] + b_v) ∈ (−1, 1)^D is the event's own content.** x̃ is the event's mark and content embedding, after K4's write mask (§8.1). It reads neither h nor C. Group h's 64 rows of v are what is written under the key of moments a_h to b_h seconds earlier.
- **Per entry, (3) is** C_{dj} ← (1 − g_{dj}) C̄_{dj} + g_{dj} v_d, with g_{dj} = ῑ_d Q̃_{dj} ∈ [0, 1]. This is ED4's per-slot convex write (NTM's erase-and-add with the add tied to the erase; GSA eq. 6 with the slot gate given by the key), here with per-row delayed keys.

**Where-list** (projections followed by one named primitive, the ring, and fixed factors; none of them is an equation under CCEB1's convention):
- φ(x) = (1 − e^{−x})/x, computed as −expm1(−x)/x, with φ(0) = 1. δ ≥ ε by construction.
- Read: h(t) = o_i ⊙ tanh c(t). Intensity of mark k: λ_k(t) = s_k · softplus(w_kᵀ h(t) / s_k).
- Event input: u_{i+1} = [x_{i+1}; h(t_{i+1}); h^{other seat}(t_{i+1}); log(τ_{i+1} + 0.01 s); Λ̂ or 0; κ_cfg] ∈ ℝ^{594}. x_{i+1} is the sum, over the marks merged into the event, of the role-relative mark embedding E(k, role) and the content embedding V_m(clip(v)).
- Gates: (f, ι, ῑ, o) = σ(W_g u + b_g); z = tanh(W_z u + b_z); δ = ε + softplus(W_δ u + b_δ); ℓ = W_q u + b_q; ε = softplus(ε̃).
- The ring: per seat, the stored key logits ℓ_j and observed interval lengths of the last 64 s of observed time. Keys are recomputed by sparsemax at the current T. The window mean is a difference of prefix sums (cumsum) at the window's two edges, divided by the window's observed length. Edges and fractional weights depend only on event times, so they are a **precomputed window schedule** (CCED2 G3).
- The keep mask: κ_{h,j} = 1 for the N_keep slot-groups with the largest RMS deviation ‖(C̄ − C₀)_{(h), :, j}‖/8 above the operator's level, and 0 otherwise (a top-N threshold of a norm).
- The need-keyed extra read (not state): c̄_need(t) = C₀q̃ + e^{−ετ} ⊙ (C_i − C₀)q̃, with q̃ = sparsemax((ℓ_i + G_need d_t)/T). At d = 0 it equals the target's flow.

**Standard primitives used by name:** matrix products, sigmoid, tanh, softplus, exp/expm1, sparsemax, an elementwise clip, cumsum and gather over a ring buffer, a top-N threshold, the harness's VIB and decoder, the frozen stage-0 tokenizers (a stated Conv1d plus a nearest prototype), and a 3-point Gauss–Legendre quadrature (only in the Λ̂ arm, which is off).

### Honest count, and longer or shorter than ED5

- **Three assignments:** the flow c(t), the fast jump c_{i+1}, and the map jump C_{i+1}. C̄ is a comma-named sub-expression, as accepted for EC2's M̄ and ED5's C̄. Q̃ and v are a gate matrix and a projection. Λ̂ is off by default.
- **Against ED5, line by line** (characters with spaces and combining marks removed; one convention for both, /tmp/claude-0/EE4/len.py. This convention gives ED5 190, not the 218 ED5 reported in its own convention, so compare only within one convention):

  | Line | ED5 | EE4 | Change |
  |---|---|---|---|
  | (1) flow | 69 | 69 | same |
  | (2) fast jump | 42 | 42 | same |
  | (3) map jump | 79 | 78 | −1 (the delta error term z − C̄q and the ‖q‖∞ divisor give way to the per-entry form diag(ῑ)Q̃ ⊙ (v𝟏ᵀ − C̄)) |
  | **all three** | **190** | **189** | **the same length (one symbol shorter)** |

- **The where-list is longer.** It now carries:
  - the window-mean delayed keys over the ring;
  - the evidence clock φ_h;
  - the keep mask;
  - one value head v (W_v).
  
  It loses ED5's "write key = the previous event's key" sentence, which becomes group 0 of Q̃. Against EC4 (ED5's parent), the lines are about as long as ED5's: line (3) grows for the content-addressed write.
- **Where the growth went.** Everything the slot asked for (bound, reach, evidence clock) and the checklist's keep side sit inside Q̃'s definition, not in a new line. Q̃ is the heaviest item in the where-list, and I say so.
- **Symbols that can be removed again once the comparison decides an arm** (CCED3's request):
  - if `lag_groups = 1` matches EE4 at 5–60 s, Q̃ collapses to q_i/‖q_i‖∞ and the ring leaves;
  - if `evidence_clock = per_event` matches, φ leaves;
  - if `map_value = state` matches or wins, v leaves (z is written, as in ED5);
  - `keep_singular` is an operator row, not removable by a result.

---

## In words

- **Two seats, one law.** Her seat is her state. His seat is her run of him with the same weights. Every merged event jumps both seats, with role-relative marks.
- **Between events, each seat flows in closed form.** The fast cells move from where the last event put them toward a target read from her lived map by the last event's key. The target itself relaxes, per cell, toward the population's rest for that key. Unchanged from ED5.
- **The cells come in four lag groups, and each group's target looks a different distance ahead.**
  - Group 0's slots hold what came at the next event after moments like this one (ED5's reach, about 70 ms at the middle unit rate).
  - Group 1's slots hold what came 0.5–5 s after moments like this one; group 2's, 5–30 s after; group 3's, 30–60 s after.
  - So the target her state relaxes toward after an event carries her lived expectation over the next minute, in four horizons, retrieved by the content of the present moment.
- **At an event, two things are written:**
  - the fast cells take the new content (2);
  - each group of the map is written under its delayed key, toward the event's own content. Each slot that the key touches moves its own entry part of the way toward what came, by the learned gain times the slot's share of the key. The farther groups write in proportion to the new lived seconds their window took in, so a burst of events does not count the same window many times.
- **Every entry stays between the population map and the range of what was written,** at any rate, gap, clock or key spread. The written value is the event's own embedded content, not her state, so the map's content never passes through its own read.
- **Nothing names what a slot holds,** which moments write, what counts as following, or how long anything lasts. Keys, values, gains and rates are learned from the forecasting and point-process losses. The lag windows are a layout, like ED1's bins.

---

## 1. The operation

### 1.1 Events and marks (ED5 §1.1, kept)

The dyad is one marked event stream. **No event type names a behaviour.** Every repair ED5 made for the sensor is kept verbatim, and CCED2 confirmed each one:

| Modality | Event | Live time base | Unit | Content v (dims) | In L_pp |
|---|---|---|---|---|---|
| voice | the person's voice unit changes | 10-ms hops of engine/boundary/voice.frames | one of 32 learned prototypes | 9 voice columns + 2 mask bits (11) | scored |
| face | the person's face unit changes | a fixed 30-Hz grid (timestamp resampling, causal hold, frame age) | one of 64 learned prototypes | 52 blendshapes, 6 head, presence, frame age (60) | input only (arm A11 scores it) |
| recogniser | a word is emitted | 80 ms | one type | none | scored |
| utterance | a live utterance embedding is ready | its last word's emission | one type | 64-d live text embedding | scored |
| resume | observation starts after a gap | interaction start | one type | none | never |

- Frame dropout of 0–50 % per stream and chunk is applied before resampling. Her rendered face goes through the same resampler.
- Events within 1 ms are merged into one multi-hot event, which **writes once**: one fast jump, and one write per lag group. A 10-ms live reorder buffer keeps the live order the same as training.
- Chunks are split at E_cap and no event is dropped.
- Offline `speech`, `word_onsets` and released text never enter the state. They remain harness targets.

### 1.2 Two seats, two maps (a flagged deviation from the frozen layout, §1.9)

- There are two copies of (c, δ, o, C, ℓ, key ring), one per seat, with identical weights. C₀ is shared. Roles are drawn at random per stream and epoch.
- **The seats couple only at events,** through u (each seat's gates read the other seat's h). Between events each seat flows on its own. That is correct for a jump process. It differs from ED4/EE3, whose seats couple every 100-ms frame through C̃ (CCED1 ED5-m3, stated beside it).
- **His seat's map is written only in his seat** (her run of him). Its deviation C − C₀ and his seat's c − C₀q are therefore **something of his alone**, which `partner_drain` can act on (§8.1).

### 1.3 Between events: relaxation toward a lived target (unchanged)

- After event i, the cells relax at δ_i toward c̄(t) = C₀q_i + e^{−ετ} ⊙ (C_i − C₀)q_i, which relaxes per cell at ε toward C₀q_i.
- This is exact because q_i is fixed over the interval and the map decays per row. Lag groups change none of this: a group is a set of rows, all read by q_i.
- Two effects follow from the form (Mei–Eisner §3.2.2; EC4 §1.3), now with four horizons:
  - **a delayed swing:** tanh holds h near its bound and then swings. Where group h swings to is what the map says comes a_h–b_h seconds after this key;
  - **a temporary jump with no lasting trace** (ι large, ῑ ≈ 0), or a lasting move of the map (ῑ large).
- h(t) is defined at every real t, and the state is invariant to read ticks.

### 1.4 The write: per entry, convex, toward the event's own content

**The form.** C_{dj} ← (1 − g_{dj}) C̄_{dj} + g_{dj} v_d, with g_{dj} = ῑ_d · φ_{h(d)} · q̂_{h(d), j} · (1 − κ_{h(d), j}) ∈ [0, 1] and q̂ = q̄/‖q̄‖∞.

**The bound (CCED1 ED5-S1, repaired).**
- C̄_{dj} is a convex combination of C_{dj} and C₀_{dj}, since e^{−ετ} ∈ [0, 1].
- The write is a convex combination of C̄_{dj} and v_d ∈ (−1, 1).
- By induction from C = C₀ at birth, every entry satisfies min(C₀_{dj}, −1) ≤ C_{dj} ≤ max(C₀_{dj}, 1) **at any ε (including 0), any gap, any absence clock, any key spread and any stream length.** This was checked privately on 2·10⁵ random writes and is not evidence. The text above is the argument.
- So ED5's "entries bounded only by decay" and CCED1's counter-example (two near-collinear keys driving entries to (−9, 11)) are gone. The delta write stays as an arm (A-delta) with its largest entry logged against stream length.

**The loop of the write through its own output.**
- In ED5 the value z read h, which relaxes toward Cq, so the map wrote a function of its own read.
- Two things now change this, and they are separate choices:
  1. **The convex write** bounds every entry whatever feeds it. This is the repair the brief asks for. With it alone, a state-dependent value can still feed on the map, but only inside the hull.
  2. **The value is the event's own content** by default (v reads x̃ and the elapsed time only). The map's content then never passes through its own read. The key still reads the state, as in ED1 and ED4, whose values are lived data.
- This answers CCED1's EE5 question ("what of the map's value can be lived data rather than learned z"): all of it, through a learned embedding. ED5's state-dependent value is arm A-state (`map_value = state`, v ≡ z).

**What it converges to, said plainly (CCED1 ED4-S1).**
- For a slot written under keys with mean share q̂_j, at a stationary gain, the entry tends to a recency-weighted mean of the content written while that slot was in the key. Group h of slot j then holds a smoothed "what came a_h–b_h seconds after time spent in slot j". The recall q_iᵀ-weighted sum over slots is a kernel smoother over slots: Σ_j q_ij E[v | j, lag h].
- **It cannot superpose.** A value that needs a combination of slots is fit only as a mix of slot means, which is biased where a key spreads over slots whose means differ. The delta arm has least-squares capacity and no hull bound.
- **The lever is key sharpness.** T is initialised so that the present key's support is 1–2 slots and annealed, and support size is logged (CCED1's repair to ED4).
- **The error corrected is each slot's own,** v − C̄_{dj}, not the error of the read. ED5's "error against where the state was heading" holds only in the delta arm. I say so rather than keep ED5's wording.

**No reflection and full gain on the dominant slot.** q̂ has its largest entry at 1, so the dominant slot of each group moves by ῑφ whatever the key's spread. Every g lies in [0, 1], so nothing reflects (EC1-S1's concern, met without the delta form).

### 1.5 The lag groups and their delayed keys (CCED3 ED5-S1, repaired)

**Why.** ED5's map reached one event ahead, about 70 ms at the middle rate (CCED3 S1). Here the four groups reach the next event, 0.5–5 s, 5–30 s and 30–60 s. Together they tile the minute after a moment, except the half-second right after the next event, which the fast cells and group 0 cover.

**The keys.**
- Group 0 uses q_i (held in the state as ℓ_i).
- Groups 1–3 use the lived-time mean of the key in force over their window. The key in force at time s is that of the last event before s. Its time-weighted mean is a difference of prefix sums over the ring, divided by the window's observed length.
- This is **ED1's pooled closing rule carried to event time:**
  - each group writes once per event, so at most 4 writes per event (ED1: at most 4 closings per step);
  - each write's key is the lived-time pool of the moments its window covers;
  - one write per group per event means that a jitter-doubled or dropped face event changes at most one write per group, never two (harness v3's frame-jitter item).
- The single-lag form CCED3 wrote (the key of the last event at least b_h before) is arm A3′ (`lag_key = point`). It gives sharper far keys but reaches only the instant b_h ahead, not the window.

**The evidence clock φ_h** (the brief's shared repair).
- Consecutive events see windows that overlap by all but τ_{i+1} seconds. Without φ, a group would write the same window once per event, about 14 times per second at the middle rate and 40 at rate 10. Its effective gain would then depend on the unit rate, not on lived time.
- φ_h = min(1, ΔT_h/w_h) counts each lived second of a window once, as ED2's φ counts overlapping far-bin windows.
- Group 0's "window" is the one previous event, so φ_0 = 1.
- `evidence_clock = per_event` (φ ≡ 1) is an arm. The learned ῑ, which reads log τ, could learn part of this itself.

**Gaps, the stream start, and 0/0 guards.**
- Window time inside a gap carries no key mass. A window with no observed time gives q̄ = 0 and φ = 0, so there is no write.
- After a day's gap, group h starts writing again only once the new interaction has run a_h seconds. What came after a day's absence is not filed as "what came 30 s after".
- At a stream's first event the ring is empty, so groups 1–3 do not write and group 0 writes under the first event's key. ‖q̄‖∞ is clamped below at 10⁻⁶, so q̂ = 0 when q̄ = 0. Every factor is finite at the first step and after any gap (unit test U6).
- The resume event's key is produced by the gates like any other key. ED5 forced it to zero logits, which is a uniform key, and with the ‖·‖∞ divisor that would overwrite every slot of group 0 at the next event. That forcing is removed.

**The ring, outside the checkpointed step (CCED2 G3).**
- Per seat, the ring holds the key logits and observed interval lengths of the last 64 s of observed time.
- Within a chunk, keys are an **append-only tensor**: the carried ring (detached, keys recomputed once at the chunk start at the current T) followed by this chunk's keys as produced. It is committed in blocks of 8 events, with an open block of at most 8 kept functionally.
- Each event gathers its six window edges (three groups × two edges) by the precomputed schedule. The shortest lag is 0.5 s, so every key a far write needs has already been produced.
- Nothing mutable sits inside activation checkpointing: a recomputed segment re-gathers and never appends twice.
- Live, the ring stores sparse keys (support ≤ 16 at the trained T, logged) and three running window sums.

### 1.6 Gaps between interactions, and long absences (ED5 §1.5, kept)

- The flow (1) and the decay C̄ carry both seats across a gap in one closed-form step. The next interaction begins with a `resume` event.
- What happens to held content over a gap is set by the learned rates (δ from the last event; ε per cell, initialised log-spaced from 10 s to 30 days, interleaved so that every lag group spans the whole range) and by two separate configuration rows, `absence_clock` (own.time) and `partner_drain` (mourn.drains).
- The compensator excludes gap time.
- The gap law is harness v3's: 0 with p = 0.1, otherwise log-uniform on [10 s, 1 day].

### 1.7 Need (ϑ_N), unchanged

- The need port d_t keys **one read only**, c̄_need. It never enters the gates, the values, any write key or the carried state (X3 D6 with X2 I23). G_need is zero and frozen on Seamless.
- `need_acts_stored` (ϑ_N) says which of her acts write her map: realised, need-free (efference, X2 I24) or a mix.
- `need_entry = gate` is an arm only, because it lets need into the carried state against I23 (CCED3 called ED5's handling the model).

### 1.8 What it nests, stated correctly (CCED1 ED5-m1; the brief)

| Setting | Becomes | Checked |
|---|---|---|
| K = 1, `lag_groups = 1`, `map_value = state`, keep unset (default `write_form = slot`) | **EC4 with tied target gates:** c̄_{i+1} = c̄₀ + (1 − ῑ) e^{−ετ}(c̄_i − c̄₀) + ῑ(z − c̄₀). This is EC4's line (3) with f̄ = 1 − ῑ (a CIFG-type coupling) and the written value z − c̄₀ in place of z. It is identical to EC4 under the tie when c̄₀ = 0; otherwise the value's range is shifted by the rest. **It is not EC4, and it is not Mei–Eisner**, whose (f̄, ῑ̄) are independent | chk.py, 6·10⁻¹⁷ |
| the same with `write_form = ec4` (arm A9: C_{i+1} = C̄ − (𝟏 − f̄)q̂ᵀ ⊙ (C̄ − C₀) + (ῑ ⊙ z) q̂ᵀ, with an independent per-event gate f̄) | **EC4 exactly** at K = 1. With C₀ = 0 and ε = 0 as well, Mei–Eisner's continuous-time LSTM (eqs. 5–7) run in two tied seats. The arm loses the hull bound: a slot's deviation can reach ῑ/(1 − f̄) | chk.py, 10⁻¹⁶ |
| K = 1 with the default convex write, C₀ = 0, ε = 0 | Mei–Eisner **with coupled target gates** (f̄ = 1 − ῑ) | by substitution |
| `fast_cells = off` (δ → ∞, f = ι = 0, so c = c̄) | an **event-time slot memory** (GSA-type coupled-gate slots, delayed keys, a prior C₀, per-row exact decay, two seats). With `write_form = delta`, `lag_groups = 1`, C₀ = 0, ε = 0 and A9's f̄ as a scalar, it is **Gated DeltaNet written at events** | by substitution |
| `write_form = delta`, `lag_groups = 1`, `map_value = state` | ED5 as written (with K = 128) | by substitution |
| every 100-ms frame an event (A0) | a continuous-time LSTM with a lived four-horizon map on the grid | — |

### 1.9 The frozen layout: what is adopted, and each deviation as a flag with its reason

| Frozen item (ED1's, the brief) | EE4 | Flag and reason |
|---|---|---|
| K = 128 sparsemax slots | **adopted** (ED5 had 64) | — |
| keys from stored key logits | **adopted**: a ring of logits, recomputed by sparsemax at the current T | — |
| a ring sized in seconds | **adopted**: 64 s of observed time per seat | — |
| pooled closing rule (by lived time, at most 4 per step) | **adopted in event time**: one write per group per event (at most 4), each key pooled by lived time over its window | — |
| bins with edges 0, 0.1, 0.5, 1, 2, 5, 15, 60 s | **coarsened** to lag windows (0⁺), (0.5, 5), (5, 30), (30, 60) s | `lag_windows`, a training setting. Reason: the brief's 0.5, 5 and 30 s; 0.5, 5 and 60 are ED1 edges, and 30 replaces 15 so that the last group is the second half of the minute. Four groups of 64 cells keep D = 256 |
| 910 rows = 2 people × 7 bins × 65 channels | **not adopted**: rows are the state's cells | `map_rows = cells`. Reason: the flow relaxes the cells toward the map's read, so the rows must be the cells (ED5 §6). Body-channel rows mean values that are per-bin lived means, which is J-E. **J-E is arm A8, wired to EE1's code**, the place where the frozen layout meets the event clock |
| one map, seat-ordered rows | **one map per seat** | `maps = per_seat`. Reason: his seat's map is the only thing of his alone for `partner_drain` (the checklist). `maps = shared` (one map written by both seats) is arm A12′ |

---

## 2. Parameters, state, inputs, outputs, cost

Settings: D = 256 in 4 groups × 64; K = 128; mark embedding X = 64; 99 mark types per person (198 role-relative per seat); 34 scored marks per person.

| Parameter | Shape | Count |
|---|---|---|
| W_g, W_z, W_δ, W_q with biases (f, ι, ῑ, o, z, δ; ℓ) | (6D + K) × u, u = 64 + 2D + 1 + 8 + 9 = 594 | 990,080 |
| W_v, b_v (the map value from the event's own content) | D × (64 + 1) + D | 16,896 |
| C₀, the population map | D × K | 32,768 |
| intensity heads w_k, s_k (self and other, shared by the seats) | 2 · 34 × (D + 1) | 17,476 |
| mark table E (type × role) | 2 · 99 × 64 | 12,672 |
| content embeddings V_m (voice 11 → 64, face 60 → 64, text 64 → 64) | | 8,832 |
| ε̃; T | D; 1 | 257 |
| G_need (configuration) | n_d × K | 0 trained |
| **core total** | | **1,078,981 ≈ 1.08 M** (EB6's 1.0 M + 8 %) |
| stage-0 tokenizers (frozen, outside the core) | as ED5 | ≈ 10 k per rate |

**κ_cfg (9 inputs):**
- `self_write`;
- `k4_write` for face (with head), voice and words (3);
- the `k4_evidence` bit;
- 1/ℓ of the `innovation_bound` draw;
- `keep_singular` level and N_keep codes (2; 0 when unset);
- the role bit.

The 8 Λ̂ inputs are zero unless arm A4 is on.

**State per seat** (after an event):
- c, δ, o ∈ ℝ^{256};
- C ∈ ℝ^{256×128};
- ℓ ∈ ℝ^{128};
- t_i;
- the key ring.

**Without the ring: 33,664 numbers per seat, 67,328 for both** (269 KB fp32). The live ring at the middle rate holds about 900 records per seat with sparse keys (≤ 16 values and indices, plus time), about 30 k numbers per seat. **Live total ≈ 127 k numbers ≈ 0.5 MB.** That is about 3.7× ED5's 34 k (K doubled and the ring added). It is still about a third of EC1's map-plus-elastic state (348 k).

**Inputs.**
- The merged event stream: t [B, E] fp64; multi-hot marks [B, E, 2·198] bit-packed; content [B, E, 3, 64] fp16; gap and observed flags.
- The precomputed window schedule [B, E, 3, 2] (edge indices, fractional weights) and φ [B, E, 4].

**Outputs.**
- The read r(t) = [h_her(t); c̄_need,her(t)] ∈ ℝ^{512} at each processed harness step, to EB6's W_z and the H1 skip.
- Both seats' intensities λ_k(t).

**Cost (multiply-adds; chk.py):**

| | Per merged event, both seats |
|---|---|
| gates 2 × 1,664 × 594 | 1.98 M |
| value head 2 × 256 × 65 | 0.03 M |
| map: decay, two reads, keep norms, write (≈ 7 D·K per seat) | 0.46 M |
| intensities | 0.03 M |
| **total** | **≈ 2.50 M** (ED5: 2.06 M) |

- About 3.5 M per 100-ms frame at about 14 merged events per second (the middle unit rate; measured in stage 0 before booking).
- About 35 M per second live, and **nothing while nothing changes.** The lag windows advance in lived time and are evaluated only at the next event.

---

## 3. Training data and objective

### 3.1 Data

- The Seamless Interaction **train** split, chained into sessions by EB6's iterator under harness v2 and v3 (v4 when EE6 is fixed).
- The two native caches built once with loader `native=True`, as ED5 §3.1 describes: voice events per unit rate, and the native face cache (≈ 55 GB) for per-chunk GPU tokenisation after frame dropout. Word emissions come from the live recogniser; utterances are rebuilt live.
- Similar real interaction data (CANDOR, NoXi) through the same live feature code, if the operator chooses.
- **Never read:** annotations, the A13 denylist, BFI-2, prompts, relationship labels (evaluation strata only), Imitator streams.

### 3.2 Objective

L = L_EB6 + η_pp · L_pp, exactly as ED5 §3.2:
- **L_EB6:** EB6's masked multi-horizon likelihood of both people's live channels and words (horizons to 60 s), the VIB with free bits, and InfoNCE on the real run, reading r(t) at every processed step.
- **L_pp:** the marked point-process log-likelihood of both people's voice-unit, word and utterance events from both seats, with the stratified one-sample compensator over observed time. Gaps and post-interaction cells are censored.
- η_pp: the largest value that costs the dense arm A0 at most 1 % of its dev L_pred, chosen on A0.
- No extra loss on the map. Keys, values, gains and rates get gradient only through later flows, jumps, reads and intensities inside the chunk.

### 3.3 Why this objective makes the state carry what the Principles ask, and where it stops

- **What comes over the next minute, held by content (brief: expressive structure; Long-term goal).**
  - L_EB6 scores horizons to 60 s. To lower them, the cells the decoder reads after an event should hold what tends to come 0.5–60 s after such moments for this dyad.
  - The lag groups are the only place a dyad-specific answer can be kept for many kinds of moment at once, at each horizon. A relationship specific to the partner can form as C − C₀, per seat and horizon, retrievable by content.
  - ED5 could hold this only through the learned value. EE4 files it directly.
- **When, not only what.** L_pp makes the state carry a calibrated hazard of each person's next unit change, word and utterance, with no latency or window written anywhere (X2 I29).
- **Others through her own law (Principle 3).** His seat is her law in his position, and its map is her model of what follows moments as he lives them.
- **Nothing labelled or named (Principles 1 and 2; the 2026-12-13 rule).** Units are reconstruction prototypes, slots are columns of a learned key space, and the lag windows are a layout.
- **Nothing maximised about him (Principle 6).** Both terms are proper scores.
- **Where it stops.**
  - Seamless has no body variables, so the need port is zero and frozen.
  - About 1.2 sessions per person means persistence beyond a session is barely trainable (§3.5).
  - Her live side is a rendered face and TTS; `own_privileged` stays off.
  - The map has no count of how often a slot was confirmed (no certainty; that is a fourth line, EE1's and EE2's family).

### 3.4 The segmentation is measured, not decided (ED5 §3.4, kept)

- `unit_rate` is sampled over {1, 3, 10} changes per second per person and modality. The middle rate is named now as the decision rate, and the gate trains EE4 at all three.
- **A1 (every 100-ms frame an event, plus the native unit events) is decisive.** If A1 ≥ EE4 at the middle rate, A1 is the form carried forward, with the same three lines and the same map.
- A10 fine-tunes the encoders on L_EB6 only, with L_pp stop-gradient.

### 3.5 Chunks in observed seconds for the whole event family, ragged batching (CCED2 ED5-S1, minor 1)

**One chunk rule for every entrant in this lineage's comparison.**
- Chunks are **60 s of observed time** (gap intervals do not count) for EE4, A0, A1, A8 (J-E) and the paired GRU.
- The grid entrants (A0, A1, A8, GRU) draw their frame-rate decimation k **per stream per epoch** (CCED2 G2(a)), so a chunk is 600/k processed steps and always 60 s.
- The H5 pair is EE4 and A0 at 600 s of observed time (B = 64).
- So every decisive pair sees the same lived span per chunk, and slow rates and cross-chunk credit differ only by the clock. The shared event iterator owns this rule (one implementation for all five).

**Ragged batches.**
- Events per 60-s chunk vary by stream (about 840 on average at the middle rate; E_cap at the measured 99.9th percentile, about 1,100).
- Streams carry state across chunks, so the iterator keeps a **state bank** per stream: the carried state and the detached ring, ≈ 1.2 MB per stream in pinned CPU memory, with an in-flight pool of 4B streams.
- Each batch takes B streams whose next chunks have the closest event counts (a sorted window over the pool), gathers their states, runs, and scatters them back. Each stream's chunks run strictly in order.
- Padding waste is about 5 %, against about 20 % unbucketed.
- Event times, merges and padding are known only per chunk on the GPU (face tokenisation after dropout), so **the leak test covers the GPU path** and the window schedule (§7.1).

### 3.6 How slow rates and far keys get gradient

- A gap inside a chunk is one closed-form step. ε gets gradient at the scale of the sampled gap (up to a day) through the flow and C̄ (ED5 §3.5, unchanged).
- **Far keys.** The key of an event at chunk time s gets gradient from group 3 only if a write it keys (at s + 30 to s + 60 s) is read later in the same chunk. In a 60-s chunk that is about the first quarter of the chunk's events. Groups 1 and 2 credit almost all keys.
  - The H5 pair at 600 s gives group 3 full credit, as CCED2 asked for ED4's far bins.
  - Keys carried in from earlier chunks are detached.
- The values v need no credit across time: they are the event's own content.

---

## 4. What the event clock and the lag groups add (said plainly)

- **Information:** nothing beyond the timing and order of events within a frame (EC4 §4, re-derived by CCEC1). Event time changes capacity, timing and cost, not information.
- **Against J-E (A8: EE1's code with its write mask zero on 100-ms steps without one of EE4's events, fed by the same event iterator, at full scale; CCED1 ED5-m2, CCED2's EE5 slot):**

  | | J-E (EE1 at events) | EE4 |
  |---|---|---|
  | map rows | 910 body-channel futures: person × 7 bins × 65 channels | the state's cells, in 4 lag groups |
  | value written | lived feature means over each bin, data | the event's own content through a learned embedding v |
  | keys of far writes | the key of the moment whose bin closed, pooled per step | the lived-time mean of the key over a lag window |
  | between writes | decay only; read = M q | the cells flow toward the read through a two-rate relaxation, with timed after-effects through tanh |
  | timing | none of its own | a trained intensity from the flowing state |
  | readable in body channels | yes, directly | only through the decoder (§7.4's evaluation read) |

- **Pre-registered expectation (P6, revised):** EE4 ≥ J-E at 0.1–2 s and on L_pp. **EE4 within the margin of J-E at 10–60 s.** ED5 expected to lose there; the lag groups are the repair.
- **Against the reach of one event (A-reach, `lag_groups = 1`):** the same operation with ED5's reach. It tests the repair directly.

---

## 5. Comparison with existing operations

- **Attention (and the whole-session Transformer, THP).**
  - Attention recalls single past events by content, at a cost that grows with history. EE4 keeps a fixed D × K map per seat and recalls slot means per horizon.
  - What EE4 has that attention lacks: a state defined at every real t, a closed-form carry across any gap, a bounded live cost per event, an exact intensity, and a horizon-indexed lived future written without storing the events.
  - An event-level THP-like Transformer stays the recall upper bound.
- **State-space models (S4, S5, Mamba).**
  - Between events the flow is linear: a 2 × 2 real block per cell, exact over τ.
  - It differs from a selective SSM in that the relaxation's target is a content-addressed matrix read, the jump is a gated nonlinear cell reading both seats, each event sets its own δ and o, and the tanh read swings late.
  - Line (3) alone, for fixed keys, is an elementwise selective recurrence over D × K channels with factored, delayed selection and a fixed point at C₀ (as CCED1 read ED4's line (3)). Mamba has no delayed, content-pooled selection.
- **Linear attention and fast weights (DeltaNet, Gated DeltaNet, Ba et al. 2016).**
  - The default write is not the delta rule: it is per entry, convex and non-superposing. The delta rule is the arm. With the fast cells off and `write_form = delta`, it is event-time Gated DeltaNet.
  - What EE4 adds: (i) the map is the *target* of a continuous-time flow, not only something read; (ii) key and value are separated by learned lag windows, pooled by lived time, so the fast weight is a horizon-indexed transition memory; (iii) writes happen only at events; (iv) a hull bound at any decay.
- **Gated cells (LSTM, GRU).**
  - EE4 is a continuous-time LSTM whose cell target is a matrix memory read, at four horizons.
  - Its capacity for separate associations is about K value vectors per group and seat, against O(D) for the LSTM.
- **Memory networks (NTM, DNC; GSA/ABC).**
  - The write is NTM's erase-and-add with the add tied to the erase, which is GSA eq. 6's coupled-gate slot update with the key as the gate.
  - It is content addressing only: no location addressing, no usage-based allocation (that would decide by hand what gets a new slot), no temporal link matrix.
  - The DNC's time-ordered link is replaced by keys delayed by learned lag windows, which store transitions at four horizons in content space.
- **Neural Hawkes, neural jump ODEs, intensity-free TPPs.**
  - EE4 is a neural jump ODE whose flow is a closed-form two-rate relaxation toward a bounded content-addressed memory read. Its intensity is defined at every t.
  - Mei–Eisner is its K = 1 case only with coupled target gates. With the A9 write form it is exactly Mei–Eisner (§1.8).

---

## 6. Ingredients, cited to the X-files, and what was left out

| Ingredient | Where in EE4 | X-file (and its report) |
|---|---|---|
| point-process likelihood of both people's events, learned kernels | L_pp; intensity heads on both seats; learned units in place of the named onset list | X2 I29 (Report 54 AF3; Report 52) |
| values filled in by what followed, at several horizons | lag groups: the content of the present event written under keys of 0.5–60 s before | X1 S8 (R22, R25, R27, R31). **Changed:** in a slot map, not an episodic store, and the horizons are pooled windows |
| stored records with keys recomputed under the current encoder | the ring of key logits, keys recomputed at the current T | X3 A7 |
| matrix fast-weight state | C, line (3) | X3 A3 (R79, R80, R94, R95) |
| event-gated write | (3) at events only | X2 I9 (Reports 35, 39). **Changed:** the event is a unit change, not a learned detector |
| forgetting by new experience, local overwrite | the per-entry convex write: a slot's old content is replaced as new content arrives under its key. **Kin to** I12; no total is conserved | X2 I12 (kin) |
| population prior with per-person adaptation | C₀, and decay toward it | X3 D4 |
| budgeted sparse read with exact zeros | sparsemax keys | X1 R3 (R22–R33) |
| elapsed-time step; a gap is one step | closed-form (1) and C̄ over any τ | X3 B7 (R79, R80, R122–R125) |
| learned forgetting hazards, log-spaced | δ per event; ε per cell, log-spaced in every group | X3 B5 (R77, R78, R80, R81, R98) |
| presence as a point of the domain | no events or compensator over unobserved time; window time in gaps carries no key mass | X3 B8 (R73, R77, R120, R121) |
| hazard read for timing | the intensity read; R3-hazard | X3 C3 |
| one law in two seats | tied seats, role-relative marks, a map per seat | X2 I2; X1 S2; X3 A8 |
| need keys a read only; the carried state never reads it | c̄_need; G_need zero | X3 D6; X2 I23 |
| need-free act stored | `need_acts_stored` | X2 I24; X3 B3 |
| bounded influence on one moment, as an operator row | the data clip in `innovation_bound` only | X3 B11 (a row, not a fixed weight) |
| multi-horizon likelihood, bottleneck | EB6 harness | X3 D1, D3; X1 T1 |
| affect as reads of the operation | evaluation reads: write size, the living share per horizon, key entropy | X3 C4 |

- **Not from an X-file:** the per-entry convex write itself (NTM's tied erase-and-add, as ED4 introduced it to the round and CCED1 identified with GSA eq. 6), and the evidence clock φ (ED2's, adopted round-wide by the EE brief).

**Left out deliberately.**
- The delta rule as the default (an arm: capacity against the bound).
- Certainty and the yield (each a fourth line; EE1's settings).
- An episodic store and replay (EE2's; exact keeping of one moment belongs there).
- Usage-based allocation.
- Per-slot rates ε ∈ ℝ^{D×K} (the flow would sum over slots at D·K per read).
- A general neural ODE.
- Hand Hawkes kernels.
- Mimi codes as events.
- κ's coded turn one-hots in the core.
- ED1's body-channel rows for C (J-E carries them, §1.9).

---

## 7. Implementation

### 7.1 Stage 0 (once), and the measurement plan

1. **Native caches** (CPU): voice hops, word emissions, utterances, and the native face cache.
2. **Tokenizers at three rates** (≈ 1 GPU-hour each, on 2 % of train sessions), with the face tokenizer on the resampled grid under frame dropout.
3. **Measured before any budget is booked** (CCED2 minor 4; its EE5 slot):
   - merged event rates per modality, person and rate;
   - E_cap (99.9th percentile per 60-s chunk);
   - the ring's record count per 64 s;
   - the bucket histogram of events per chunk;
   - the observed-time share of each lag window per stream.
   
   §7.5's budget is then re-priced from these numbers.
4. **Leak test** (EB6's plus this pipeline's): perturb every native sample after t, including frame dropout's random draws after t. Merged events, their content, and the window schedule (edges, weights, φ) at or before t must be bit-identical. It runs on the **GPU tokenisation path**, not only the CPU caches (CCED2 minor 1).

### 7.2 Forward pass (one chunk; shapes; 30 lines)

```
# ev: t[B,E] f64; mh[B,E,2,198]; v[B,E,3,64]; gap,valid[B,E]; sch: window edges/weights [B,E,3,2], phi[B,E,4]  (precomputed, θ-free)
# S: c,d,o [B,2,D]; C [B,2,D,K]; l [B,2,K]; tl [B]; ring [B,2,Nr] (detached logits, obs lengths). C0 [D,K]; eps [D]; grp [D] in 0..3
def keys(l):  return sparsemax(l / T)                                                    # [...,K]
def flow(c, d, r, m, tau): return r + exp(-d*tau)*(c-r) + d*tau*phi((d-eps)*tau)*exp(-eps*tau)*(m-r)
def targets(S): q = keys(S.l); return q @ C0.T, (S.C @ q[...,None])[...,0]                 # rest, lived target [B,2,D]
KB = KeyBuffer(cumsum_obs(keys(ring.l), ring.dt))                                         # append-only, blocks of 8
hist, logl = [], 0.
for i in range(E):                                                                       # compiled step; ckpt every 32
    tau = absence_clock(ev.t[:,i] - S.tl, ev.gap[:,i], cfg)[:,None,None]                 # [B,1,1], own.time
    S   = partner_drain(S, tau, ev.gap[:,i], cfg)                                        # gaps only; scope row
    r, m = targets(S); cm = flow(S.c, S.d, r, m, tau); h = S.o * tanh(cm)                 # left limits [B,2,D]
    logl = logl + (log(intensity(h)) * ev.scored(i)).sum()
    x   = Emb(ev.mh[:,i]) + V(clip(ev.v[:,i], 2*cfg.ell))                                # [B,2,64]
    lt  = log(tau[...,0] + 0.01)                                                         # [B,1] -> broadcast to seats
    u   = cat(x, h, h.flip(1), lt, lhat_or_zero(), cfg.vec)                              # [B,2,594]
    f, io, ib, o = sigmoid(Wg(u)).chunk(4,-1); z = tanh(Wz(u)); d = eps + softplus(Wd(u)); l = Wq(u)
    v   = tanh(Wv(cat(k4_mask(x, ev, i, cfg), lt)))                                      # map value: own content [B,2,D]
    f, io, ib = write_factors(f, io, ib, ev, i, cfg)                                     # self_write, k4_write, k4_evidence
    c   = f*cm + io*z                                                                    # eq (2)
    qg  = cat(keys(S.l)[:,:,None], KB.window_means(sch.edges[:,i]), 2)                   # [B,2,4,K]; group 0 = q_i
    qh  = sch.phi[:,i,None,:,None] * qg / qg.amax(-1, keepdim=True).clamp_min(1e-6)       # [B,2,4,K] in [0,1]
    Cb  = C0 + exp(-eps[:,None] * tau[...,None]) * (S.C - C0)                            # [B,2,D,K] (seat axis kept)
    qh  = qh * (1 - keep_mask(Cb - C0, grp, cfg))                                        # keep_singular; unset: no-op
    C   = Cb + ib[...,None] * qh[:,:,grp] * (v[...,None] - Cb)                           # eq (3), per entry convex
    KB  = KB.append(keys(l), tau); S = State(c, d, o, C, l, ev.t[:,i]).where(ev.valid[:,i], S)
    hist.append((c, d, o) + targets(S) + (S.tl,))                                        # vectors only
H  = stack(hist, 1); j = searchsorted(ev.t, tr) - 1                                      # last event before each read tick
hr = H.o[j] * tanh(flow(H.c[j], H.d[j], H.r[j], H.m[j], tr - H.tl[j])); cb = H.r[j] + exp(-eps*(tr-H.tl[j]))*(H.m[j]-H.r[j])
r_out = cat(hr[:,:,0], cb[:,:,0]); L_pp = -logl + (intensity(read_at(H, cells)) * 0.1 * cell_observed).sum()
```

- Shapes include the seat axis everywhere (CCED2 ED5-minor 3).
- `KB.append` is functional: a new open block every 8 events, committed by out-of-place concatenation, which saves nothing for backward.
- A fused step with a hand-written backward for line (3) saves only C_i per event and recomputes C̄ and the gain (as CCED2 asked for ED4). Without it, eager autograd keeps about three D×K tensors per event.
- Live, the need-keyed read uses C₀q̃ + e^{−ετ}(C − C₀)q̃. In training d = 0, so it equals `cb`.

### 7.3 Unit tests that pin each nesting and guard

| Test | Asserts |
|---|---|
| U1 hull | 10⁵ random writes with gaps, keep masks and ε → 0: every entry stays in [min(C₀, −1), max(C₀, 1)] |
| U2 K = 1 tie | K = 1, `lag_groups = 1`, `map_value = state`: line (3) equals c̄₀ + (1 − ῑ)e^{−ετ}(c̄ − c̄₀) + ῑ(z − c̄₀) to 10⁻⁶ |
| U3 EC4 | the same with `write_form = ec4`: equals EC4's line (3) to 10⁻⁶; with C₀ = 0 and ε = 0, Mei–Eisner (6b) |
| U4 GDN | `fast_cells = off`, `write_form = delta`, `lag_groups = 1`, C₀ = 0, ε = 0, scalar f̄: equals a Gated DeltaNet step at each event |
| U5 window key | a constant key over the window gives q̄ = that key; a window wholly in a gap gives no write; φ sums to 1 per lived second of a quiet stretch |
| U6 first step and gaps | the first event of a stream, an empty ring, and a day gap give finite values and gradients |
| U7 gap = substeps | splitting an event-free interval into two steps gives the same flow and the same C̄ |
| U8 read ticks | reading at any set of ticks leaves the state bit-identical |
| U9 one write | a merged event of k marks writes once per group |
| U10 leak | §7.1 item 4 |

### 7.4 Training recipe, arms, decision rule, predictions

**Recipe.**
- **Streams:** EB6's iterator under harness v2 and v3 (v4 when fixed): gap law, random roles, interaction-end masks. One `innovation_bound` draw per stream, owned by the harness, with one data seed for every entrant (CCED2 G1).
- **Chunks:** 60 s of observed time for the whole family (§3.5), bucketed and ragged. The state bank is on pinned CPU memory.
- **Batch and optimiser:** B = 256 (B = 128 if eager), AdamW with EB6's settings. fp32 for the flow, exponentials, log-intensities and the map; bf16 for gate products. The step is compiled (`torch.compile` with CUDA graphs per bucket length, or one fused Triton step).
- **Initialisation:**
  - b_δ so that 1/δ spans 0.1–10 s;
  - ε̃ log-spaced from 10 s to 30 days, interleaved across groups, with no weight decay;
  - ῑ's bias at −2;
  - C₀ from N(0, 0.01);
  - T such that the present key's support is 1–2 slots, then annealed;
  - intensity biases at each mark's empirical rate.
- **Memory** (estimates):
  - saved event vectors ≈ 2.8 GB;
  - map checkpoints every 32 events ≈ 2.4 GB;
  - in-segment recomputation ≈ 2.2 GB with the fused backward (≈ 6.5 GB eager);
  - the key buffer and its gradient ≈ 1 GB;
  - **≈ 9–10 GB fused, ≈ 14 GB eager, at B = 256**, inside one 24-GB GPU.
- **Throughput** (estimates, to be re-priced after stage 0): about 7.9·10⁵ sequential steps per epoch at 5–10 ms each, plus about 5 % padding, so **≈ 1.2–2.5 GPU-hours per epoch at the middle rate**. Rate 10 costs about 3× that.

**Arms** (decisive ones first; each a flag in one code base).

| Arm | What changes | Tests | Wave |
|---|---|---|---|
| **A1, frames + native events** | every 100-ms frame an event plus the native unit events | whether the frozen segmentation earns its place | first, full |
| **A0, dense** | every frame an event, no native events | event time against the same operation on the grid | first, full |
| **A8, J-E** | EE1's code, write mask 0 on steps without one of EE4's events, same iterator and chunks | the flow and learned values against body-channel lived futures at the same clock | **first, full** (CCED1 ED5-m2) |
| **A-reach** | `lag_groups = 1` (ED5's reach, K = 128, convex write) | whether the lag groups reach what ED5 could not | first, full |
| **A-delta** | `write_form = delta` per group (ED5's write; error against the group's read) | capacity against the hull bound; largest \|C − C₀\| against stream length | first, full |
| A-state | `map_value = state` (v ≡ z) | lived content against a state-computed value | gate |
| A2, A2′ | K = 1; D = 16 | whether the map's capacity matters (CCEC3 G4) | gate |
| A3′ | `lag_key = point` | pooled windows against single-lag keys | gate |
| A-clock | `evidence_clock = per_event` | whether φ matters across unit rates | gate, at rates 1 and 10 |
| A4 | Λ̂ on | "expected and not come" as an input | gate |
| A5 | `fast_cells = off` | what the relaxation adds over the event-time slot memory | gate |
| **A6** | η_pp = 0, reported against the GRU | whether the extra term carries the result (extras off) | first, full |
| A7 | a point-process head on the GRU and on EE1 | the state or the objective | gate |
| A9 | `write_form = ec4` | the exact EC4 nesting, independent f̄ | gate |
| A10, A11 | tokenizer fine-tuning on L_EB6; face units scored | as ED5 | gate |
| A12, A12′ | one joint seat; `maps = shared` | tied seats; one map against two | gate |
| H5 | EE4 and A0 at 600 s observed, B = 64 | slow rates and far-key credit | first |
| general | EB6's GRU (same chunk rule), Mamba-2, Gated DeltaNet, Transformer-XL, whole-session Transformer; an event-level THP-like Transformer as the recall bound | — | shared with EE6 |

**Decision rule (pre-registered, at the middle rate).**
1. **Segmentation.** If A1 ≥ EE4 within EB6's margin on L_pred (2–30 s) and carry gain, A1 is the form carried forward, and the units are kept only as timing inputs.
2. **Event time.** If A0 ≥ EE4 and A1 ≤ A0, event time adds nothing, and the operation is carried on the grid as A0.
3. **Reach.** The lag groups earn their place only if EE4 > A-reach on L_pred at 5–60 s and on carry gain across sampled gaps.
4. **The map against J-E.** If A8 > EE4 at 10–60 s beyond the margin and A8 ≥ EE4 at 0.1–2 s, the event-time line yields to the frozen layout written at events (EE1's code).
5. **The write.** If A-delta > EE4 beyond the margin and its largest |C − C₀| stays below 4 on the longest evaluation chains, the delta write becomes the default. Otherwise the convex write stays.
6. **Extras.** If A6 ≈ EE4 on L_pred, L_pp is extra supervision and is reported as such.

**Predictions (checked as written).**
- **P1:** EE4 ≥ A0 at 2–30 s within the margin; better at 15 and 24 fps.
- **P2:** A1 < A0 in timing nats at 0.1–0.3 s and in L_pp.
- **P3:** A2 and A2′ lose carry gain, more with higher session key entropy.
- **P4:** A-reach is worse than EE4 at 5–60 s and equal at 0.1–2 s.
- **P5:** A5 is worse on L_pp and at 0.1–2 s.
- **P6:** EE4 ≥ A8 at 0.1–2 s and on L_pp; within the margin at 10–60 s.
- **P7:** A-delta's largest entry grows with stream length; EE4's stays inside the hull by construction.
- **P8:** A-clock's result changes with the unit rate while EE4's does not.

### 7.5 Gate, mechanism-alive logs and budget

**EB6's gate,** with "alive" meaning:
- jump shares are neither 0 nor 100 %;
- δ is neither collapsed nor saturated;
- **the map is used in every group:** session-mean key entropy is between 1 and log K, more than 4 slots per group take over 1 % of the write mass, and the living share ‖(C − C₀)q‖ / ‖Cq‖ per group rises over a session;
- the present key's support is logged (target 1–3).

**Logged every 1,000 steps:**
- the largest |C − C₀| (EE4 and A-delta);
- the write size ‖v − C̄q̂‖ per group;
- φ's mean per group;
- the kept share (when `keep_singular` is on);
- ῑ against standardised content magnitude on QC-clean frames above 4 SD, so the operator sees whether the learned gain discounts real extremes (CCED3 G1's log);
- the clipped share;
- event rates after merging.

**Evaluation read in body channels (CCED3 ED5-m3):** the living share through the harness decoder, D(Cq) − D(C₀q) per horizon (0.1–2 s from group 0, and the 2–60-s decoder horizons from groups 1–3), beside the code-space read.

**Budget** (estimates; gate under CCED2 G9's rule of three passes over 2 %, capped at 2 h; re-priced after stage 0):

| Phase | GPU-hours |
|---|---|
| stage 0 (three tokenizer pairs) | ≈ 3 |
| gate: EE4 at three rates; the gate-scale arms; A7 | ≈ 4 |
| first wave, one epoch each: EE4 (1.2–2.5), A1 (1.5–3.5), A0 (0.6–1.2), A8 J-E (2.5–4.5), A-reach (1.2–2.5), A-delta (1.2–2.5), A6 (1.0–2.2), paired GRU (0.3–0.6) | ≈ 9.5–19.5 |
| H5 pair | ≈ 3–5 |
| two more seeds of EE4 and the better of A1/A8 | ≈ 5–10 |
| evaluation | ≈ 1–2 |
| **total** | **≈ 25–43, central ≈ 33** (ED5: ≈ 24) |

The critics placed this lineage in the second wave (CCED1, CCED2, CCED3). This budget is that wave's share.

---

## 8. Configurations (nothing decided), the singular evening, live sources, harness items, handles

### 8.1 Configurations the operator chooses

One trained model serves every value of a "sampled" row, because the values were drawn in training and given to u.

| Configuration | What it sets in EE4 | Switch beside | Training |
|---|---|---|---|
| `innovation_bound` (the singular evening) | the harness's one level ℓ ∈ {∞, 8, 4, 2}: the data clip at ±2ℓ SD on event content (hence on inputs and on the written values) and on loss targets. **"Off" (ℓ = ∞) means no clip.** EE4 has **no learned confirmation or replay weight**, so "off" has nothing to override. The learned gain ῑ reads 1/ℓ and is trained under "off" as one of the draws; it is a gate on every write, not a weight on top of the row (§8.2) | the singular evening | the harness draw p = (0.4, 0.2, 0.2, 0.2), one data seed for all entrants (CCED2 G1). QC-flagged frames enter as presence 0. **No default** |
| `keep_singular` (the keep side) | unset; or (level, N_keep): slot-groups whose RMS deviation from C₀ exceeds the level are exempt from later overwrites (their write gain is 0), at most N_keep per seat. They still decay at their rows' ε (the floor is `slow_rate_bounds`) | the singular evening | sampled per stream: unset (p = 0.5); else level ∈ {0.25, 0.5, 1.0} (value units; deviations lie in (−2, 2)) and N_keep ∈ {8, 32, 128} of 512 slot-groups. Codes given to u. Kept share logged |
| `k4_write` | per group (face with head, voice, words) ∈ [0, 1]: a factor on what his events of that group write into **either seat's map**. ῑ is scaled by the largest factor among the event's marks, and his masked marks are removed from x̃ in v. At 0 they still jump the fast cells, still condition the state, and still shape the keys | K4 | sampled per group {0, ½, 1}, given to u |
| `k4_evidence` (the strict, broader setting) | his groups whose `k4_write` is 0 also do not jump her seat's fast cells (f ← 1, ι ← 0 for those marks), and his seat's h is withheld from her gates | K4, K4b | sampled (p = 0.2), given to u |
| K4's **word clause**, mapped to the record | the two readings on record (report.md, round CH, CCH3, line 248; round CI, CCI1 and CCI3, line 261): **(i) learning only:** `k4_write[words]` = 0, so his word emissions and utterances never write either map, while his words still condition the state and the key. **(ii) learning and the value of acts:** as (i), and nothing more is needed, **because EE4 values no act.** **Broader settings, outside the record's two readings, labelled as such:** `k4_evidence` with the words group (his words removed as conditioning), and `w_other_words` = 0 (his words removed as a loss target) | K4 | (i) and the broader settings are reached by the sampled factors; `w_other_*` is reported both ways |
| `w_other_face`, `w_other_voice`, `w_other_words` | weights on his groups in L_pred and L_pp (at 0: a broader setting, see above) | K4 | 1 by default; each reported both ways |
| `self_write` | factor on ῑ for her own events in her seat | ϑ_N-adjacent | sampled uniform per stream |
| `need_acts_stored` (ϑ_N) | which of her acts write her map: realised, need-free (efference copy, d = 0, X2 I24) or a mix | ϑ_N | n/a on Seamless |
| `need_query` | need keys c̄_need only | Principle 6 | zero, frozen |
| `absence_clock` (own.time) | which τ the flow and the map decay see over a gap: raw, scaled α·τ, or stopped | **own.time** | raw τ under the v3 gap law; the decays are exact, so any setting uses trained rates |
| `partner_drain` (mourn.drains) | an extra factor e^{−κ_d τ_gap} on **his seat's** c − C₀q and C − C₀, on gap intervals only | **mourn.drains** | sampled: none (p = 0.8), else κ_d ∈ {1/h, 1/day}, given to u. **Never merged with `absence_clock`** |
| `partner_drain_scope` (CCED3 ED5-m1) | his seat (default); or also her seat's C − C₀ and c − C₀q, said plainly: **this drains everything she lived with him in her seat, her own acts included**, because her seat's rows are cells, not roles | mourn.drains | as above |
| `slow_rate_bounds` | floor and ceiling on ε, live only | own.time-adjacent | none in training |
| `own_privileged` | her intended event times in place of her rendered ones | M10 | off |
| handle wiring | none, R1-habit, R2-code, R2-key, R3-hazard | K9, Q36 | none |

**Training settings, not switches:**
- D, K, `lag_windows`, `lag_groups`, `lag_key`, `evidence_clock`, `write_form`, `map_value`, `fast_cells`, `maps`;
- K_v, K_f, `unit_rate`, E_cap, η_pp;
- `need_entry`, `tokenizer_finetune`;
- chunk length, B, the ε range.

`own.time` and `mourn.drains` are two rows. Neither is set.

### 8.2 The singular evening, the dilute side and the keep side

**One moment can own a slot.** At ῑ = 1, the dominant slot of each group takes v wholly: its entry becomes what that moment brought, at that horizon. Sparse keys mean unrelated later moments do not touch it. Nothing forces this, and nothing prevents it.

**The dilute side is the write form.**
- Later moments filed under overlapping keys move the slot toward their content. So a singular moment is diluted by recency within its slot, and by ε over time.
- The map has no count, so it cannot tell a slot that one moment wrote from a slot that many moments wrote.

**The keep side is `keep_singular`** (the checklist's "a keep side wherever there is a dilute side").
- At the operator's level, a slot-group that stands out from the population by more than the level stops being overwritten.
- Said plainly: the criterion is how far a slot stands from C₀, not "one moment". It keeps whatever extreme lived content holds a slot, singular or repeated. An exact keep of one moment belongs to a store (EE2).
- It is sampled at several levels and N_keep values (CCED3 ED3-m2's pattern), and is unset half the time.

**No learned bound sits outside the row.**
- EE4 has no Student-t or replay weight (CCED3 G1).
- What remains are properties of the write, each stated:
  - ῑ ≤ 1 limits the fraction of an entry replaced, not the size of what is written;
  - the ‖q̄‖∞ divisor raises a spread key's gain and never lowers it;
  - φ counts lived seconds once and never lowers a single moment's write relative to a window of ordinary ones;
  - **tanh on v** bounds how far beyond the usual range a written code goes. A moment of 20 SD and one of 6 SD may both write near ±1 if W_v places them in saturation. That is the price of the hull bound. W_v is learned and sees the "off" draws, so it can place extremes inside tanh's range. It is reported through the ῑ-against-magnitude log and a saturation share of v on QC-clean extremes. No fixed weight is added.

### 8.3 Her side live: one named source per channel (ED5 §8.3, kept)

| Her channel | Live source |
|---|---|
| face units | the renderer's ARKit weights and head pose through the 30-Hz resampler |
| voice units | engine/boundary/voice.frames on her Kokoro output |
| word emissions | the live recogniser on her TTS audio (CCED2 G7's path for every entrant) |
| utterances | rebuilt from those words |

The bleed check (her voice alone, his `vad_live`, unit rate and word emissions measured) stays in the Mac parity check.

### 8.4 Harness items, one by one

| Item | EE4 |
|---|---|
| one `innovation_bound` draw (G1) | taken from the harness; ℓ maps to the clip only |
| decimation per stream (G2) | for the grid arms A0, A1, A8 and the GRU |
| precomputed schedule outside checkpoints (G3) | the window schedule and φ; an append-only key buffer |
| evidence clock (G4) | φ_h per lag group |
| her words from the recogniser (G7) | yes |
| log δt at a zero gap (G8) | log(τ + 0.01 s) in u and v |
| gate cost rule (G9) | used in §7.5 |
| frame jitter closing several bins | no bins. A dropped or doubled frame changes one face event; each event writes once per group |
| chunks in observed seconds | §3.5, for the whole event family |
| shared layout | §1.9: adopted where the flow allows; deviations flagged; J-E carries the rest |

### 8.5 Handles (none wired)

- R1-habit, R2-code, R2-key (her key q with each line), and R3-hazard (her integrated intensity over the next 0.5 s, in closed form).
- Evaluation reads only: write size per group, the living share per group (in code units and through the decoder), and key entropy.
- A draft score by its forecast effect on him (`seek.forecast`, L27) is the operator's: listed, not proposed, not wired.
- **No fixed text for Claude is proposed.** Claude never sees a number from this state (Principle 4).

---

## 9. Every ED critic objection to ED5, and its repair here

| # | Objection (critic, item) | Repair in EE4 | Where |
|---|---|---|---|
| 1 | The map's value is a learned function of the state, so the write feeds on its own output; entries bounded only by decay; near-collinear keys reach (−9, 11) (CCED1 ED5-S1) | ED4's per-entry convex write by default: every entry stays in the hull of C₀ and (−1, 1) at any ε. Also the value is the event's own content (v reads x̃ and τ only). The delta write and the state value are arms | Eq. (3); §1.4; A-delta, A-state; U1 |
| 2 | "Mei–Eisner is its K = 1, ε = 0 case" is wrong; keep EC4 with independent f̄ as an arm (CCED1 ED5-m1; the brief) | K = 1 with one group is **EC4 with f̄ tied to 1 − ῑ and the value measured from the rest**, not EC4 or Mei–Eisner; `write_form = ec4` (A9) is EC4 exactly, and Mei–Eisner at C₀ = 0, ε = 0; pinned by U2–U3 | §1.8; §7.3 |
| 3 | The map reaches one event ahead; J-E is the decisive comparison at 10–60 s; run it at full scale (CCED1 ED5-m2) | four lag groups reaching 60 s; A8 J-E at full scale in the first wave, wired to EE1's code; decision rule 4; P6 revised | §1.5; §4; §7.4 |
| 4 | Seats couple only at events; say so beside ED4 (CCED1 ED5-m3) | stated against ED4/EE3's per-frame coupling | §1.2 |
| 5 | With the fast cells off it is an event-time GDN "or, after S1, an event-time slot memory" (CCED1 §7.5) | stated: the default is an event-time slot memory; GDN under the delta arm with scalar f̄ | §1.8; U4 |
| 6 | The decisive pairs are not truncated equally: 60 s against 60–180 s (CCED2 ED5-S1) | 60 s of observed time for EE4, A0, A1, A8 and the GRU; decimation per stream per epoch; one iterator owns the rule; H5 at 600 s | §3.5 |
| 7 | Ragged batches waste about 20 %; the leak test must cover the GPU path; price 1.1–2.5 h (CCED2 ED5-minor 1) | bucketing by events per chunk over a state bank (≈ 5 % waste); leak test on the GPU tokenisation path and the window schedule; re-priced at 1.2–2.5 h per epoch | §3.5; §7.1; §7.4 |
| 8 | Entries of C are not bounded by the write (CCED2 ED5-minor 2) | bounded by the convex write; largest \|C − C₀\| logged for EE4 and A-delta against stream length | §1.4; §7.5 |
| 9 | Pseudo-code lacks the seat axis (CCED2 ED5-minor 3) | `exp(-eps[:,None]*tau[...,None])` broadcasts over [B, 2, D, K] | §7.2 |
| 10 | The budget depends on unmeasured rates (CCED2 ED5-minor 4; its EE5 slot) | stage 0 measures rates, E_cap, ring size, buckets and window shares before booking; the budget is re-priced from them | §7.1; §7.5 |
| 11 | One `innovation_bound` draw for all entrants (CCED2 G1) | taken from the harness; ℓ maps to the clip only | §8.1; §8.4 |
| 12 | Decimation per chunk breaks closings (CCED2 G2) | EE4 has no bins; the grid arms draw decimation per stream | §3.5; §8.4 |
| 13 | Ring updates inside checkpointed regions (CCED2 G3, shared) | precomputed window schedule; an append-only key buffer, committed out of place | §1.5; §7.2 |
| 14 | log δt at a zero gap (CCED2 G8) | log(τ + 0.01 s) | §2; §7.2 |
| 15 | A8 must be wired to EE1's code (CCED2's EE5 slot) | A8 is EE1's code with the write mask 0 on steps without one of EE4's events, same iterator | §4; §7.4 |
| 16 | Live parity subject to the bleed check (CCED2 F3, F4) | kept: one source per channel; bleed in the Mac parity check | §8.3 |
| 17 | What lasts reaches about 70 ms (CCED3 ED5-S1) | lag groups under delayed event keys from a ring in seconds (0.5–5, 5–30, 30–60 s), keys pooled by lived time; the single-lag form as A3′; J-E as a full-scale pair; A-reach tests the repair | §1.5; §4; §7.4 |
| 18 | `partner_drain` never touches what she expects of him from her own seat (CCED3 ED5-m1) | `partner_drain_scope`: his seat (default) or also her seat's lived part, with the plain statement that it drains everything she lived with him | §8.1 |
| 19 | K4's readings not named (CCED3 ED5-m2, G2) | ED4's mapping, cited to report.md rounds CH and CI: (i) `k4_write[words]` = 0; (ii) the same, since EE4 values no act; `k4_evidence` and `w_other_words` labelled broader. ED5's `k4_reading` at 0 withheld his seat's h, a broader setting under a reading's name; that is now split out | §8.1 |
| 20 | The living share is in drifting code units, not body channels (CCED3 ED5-m3) | the evaluation read D(Cq) − D(C₀q) per horizon through the decoder, beside the code read | §7.5 |
| 21 | A learned bound the singular-evening row cannot switch off (CCED3 G1; the brief's override rule) | EE4 has no learned confirmation or replay weight; "off" is a trained draw; ῑ against magnitude is logged on QC-clean extremes; tanh's saturation of v is stated with its log | §8.1; §8.2 |
| 22 | A keep side wherever there is a dilute side; `keep_singular` at several levels (the brief; CCED3 ED4-m1, ED3-m2) | `keep_singular` as a write-gain mask, sampled unset or at 3 levels × 3 N_keep, with the plain statement of what it keeps | §8.1; §8.2 |
| 23 | Say which symbols could be removed once the comparison decides (CCED3 summary) | listed under the count | Count |
| 24 | Structurally impossible: minute-scale associations in the map (CCED3 ED5 breadth) | now possible, per horizon and per slot. Still impossible: exact recall of one event, counts or certainty (fourth line), content-chosen replay | §1.5; §10 |
| 25 | The main form writes only when a quantiser changes unit (CCED3 ED5, learned or derived) | kept as measured: `unit_rate` sampled, A1 decisive, A10 | §3.4 |
| 26 | Payoff rests on the frozen units (CCED1 ED5 originality) | the same as 25. The lag groups add value independent of the units: A1 carries the same map | §3.4; §7.4 rule 1 |
| 27 | Shared layout not shared (CCED3 G3; the brief's frozen layout) | adopted where the flow allows (K = 128, logits, 64-s ring, pooled writes at ≤ 4 per event); rows, bins and per-seat maps flagged with reasons | §1.9 |

---

## 10. Breadth, and risks with repairs

**Can emerge.**
- Response latencies both ways at native timing.
- Timed after-effects toward content-addressed targets at four horizons.
- Expectation of what a conversation with this partner tends to become over the next minute after moments like this one, kept for months.
- Persistence through stillness separate from persistence through activity.
- A singular moment owning a slot, kept at the operator's level.

**Structurally impossible.**
- Exact recall of one event.
- Superposition across slots (under the default write).
- How often an association was confirmed.
- Content-chosen replay.
- Writing when nothing changed: in the main form, *when* she is written follows the units, and A1 tests that.

**Risks, each with a repair.**
1. **Far keys blur.** Lived-time means over 25–30 s windows have wide support, so the far groups smooth over many slots.
   - *Repair:* A3′ (single-lag keys); support size of each group's key logged; a sharper T for the far groups as a training setting if the gate shows group 3's slots unused.
2. **Slot collapse.**
   - *Repair:* the "used in every group" gate criteria. No load-balancing loss unless the gate fails, and then only as a reported arm.
3. **The convex write's smoother bias** limits capacity (§1.4).
   - *Repair:* A-delta in the first wave, with decision rule 5.
4. **tanh saturation of extreme content in v** (§8.2).
   - *Repair:* the saturation log. If extremes saturate on QC-clean frames, a `value_range` training setting (v = 2·tanh) widens the hull at no cost to the bound.
5. **Group 3 has little credit in a 60-s chunk** (§3.6).
   - *Repair:* the H5 pair at 600 s; report group 3's living share against chunk length.
6. **Memory if the fused backward slips.**
   - *Repair:* B = 128 eager (≈ 7 GB), or checkpoints every 16 events.
7. **The decisive arms win** (A1, or A8 at every horizon).
   - *Repair:* none needed. The rules say what is carried forward.

---

## Summary

- **The three equations:**
  - (1) **flow:** c(t) = C₀q_i + e^{−δ_iτ}(c_i − C₀q_i) + δ_iτ φ((δ_i − ε)τ) e^{−ετ}(C_i − C₀)q_i (ED5's, unchanged);
  - (2) **fast jump:** c_{i+1} = f ⊙ c(t_{i+1}) + ι ⊙ z;
  - (3) **map jump:** C_{i+1} = C̄ + diag(ῑ) Q̃ ⊙ (v𝟏ᵀ − C̄), with C̄ = C₀ + e^{−ετ}(C_i − C₀). This is ED4's per-entry convex write. Q̃'s rows are each lag group's delayed key: the previous event's for group 0, and the lived-time mean of the key 0.5–5, 5–30 and 30–60 s back for groups 1–3, scaled to a maximum of 1 and by the evidence clock φ = min(1, ΔT/w). The value v is the event's own embedded content.
- **Length:** the same as ED5 (189 against 190 symbols in one convention: lines (1) and (2) identical, line (3) one symbol shorter). The where-list is longer (window keys, φ, keep mask, the v head).
- **Size and cost:**
  - ≈ 1.08 M core parameters (D = 256 in 4 groups × 64, K = 128);
  - live state ≈ 67 k numbers plus the key ring, ≈ 127 k in all (≈ 0.5 MB, ~3.7× ED5);
  - ≈ 2.5 M multiply-adds per merged event, ≈ 3.5 M per 100 ms at the middle rate, nothing in stillness;
  - ≈ 1.2–2.5 GPU-hours per epoch; ≈ 9–10 GB at B = 256 with a fused backward;
  - the lineage ≈ 25–43 GPU-hours (central 33), second wave.
- **Main choices:**
  - per-entry convex write by default (hull bound at any decay), with the delta write as a full-scale arm;
  - the written value is the event's own content, not the state;
  - four lag groups reaching 60 s, with keys pooled by lived time from a 64-s ring of logits (ED1's pooled rule in event time);
  - the evidence clock per group;
  - one map per seat (his is `partner_drain`'s object), with a scope row;
  - `keep_singular` as the keep side;
  - K4's word clause mapped to the readings on record;
  - 60-s observed chunks and per-stream decimation for the whole event family;
  - ragged bucketing over a state bank;
  - J-E at full scale.
- **Nests:** EC4 with tied target gates at K = 1 (EC4 exactly under `write_form = ec4`); Mei–Eisner with coupled target gates (exactly under the arm, at C₀ = 0, ε = 0); an event-time slot memory with the fast cells off (Gated DeltaNet at events under the delta arm); ED5 itself under `write_form = delta`, `lag_groups = 1`, `map_value = state`.
- **Nothing decided:** every switch is a row, `own.time` and `mourn.drains` are separate, and there is no fixed text for Claude. No data, training or simulation.
