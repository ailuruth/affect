# ED5: event time joined to a map (J-M). A two-seat continuous-time state that relaxes, between events, toward what a lived map says follows moments like the last one

Designer ED5, round ED, 2026-12-21. Slot: **EC4 ⊕ map (J-M).** EC4's two-seat continuous-time LSTM (Mei and Eisner 2017) over learned, unnamed units, with its vector target c̄ replaced by a matrix map C written at events by a delta rule, so that the target the state settles toward is read from a content-addressed map that can hold many associations for months. Still three lines.

**Read:** 00-brief.md (ED); problem-core-operation.md (both sections, especially the 2026-12-21 decision and the coordinator's note); brief.md (Goal, Long-term goal, Foundations' expressive-structure requirement, Principles); Report 128 in report.md; EC4 in full; EC1 (the three equations, §1 shapes, §8 configurations); critic-CCEC1 (EC4 section with its written J-M, §7 joins, §9 ED slots), critic-CCEC2 (F1–F8, EC4 section, §6 ED slots), critic-CCEC3 (summary, checklist, G1–G5, EC4 section, §7); the EC brief (00-brief.md in op-round-EC, harness v2 amendments); EB6 (§1, §3.3–3.5, §4, §5, §7.2); the X-file entries cited in §6 (X1 S2, S8, U10, R3; X2 I2, I9, I12, I23, I24, I29; X3 A3, A8, B1, B3, B5, B7, B8, B11, C3, C4, D1, D3, D6); training/data/README.md and training/data/loader.py (docstring and shapes only).

**Primary sources:** I rely on what EC4 and CCEC1 read in the original (Mei and Eisner, arXiv 1612.09328, eqs. (4)–(8) and Algorithm 1; Jia and Benson 2019; Zuo et al. 2020; Shchur et al. 2020). The delta rule and its gated form are cited by name (Schlag et al. 2021, DeltaNet; Yang et al. 2024, Gated DeltaNet), as the EB/EC files do; I did not re-read them for this file. Sparsemax is Martins and Astudillo 2016.

**No data was opened. Nothing was trained or simulated.** Private algebra checks in /tmp/claude-0/ED5/ (chk.py, len.py) are not evidence. They confirm: the flow (1) solves its ODE when the target is a map read that decays per row (error 4·10⁻¹²); the map's error term in (3) is exactly the target's left limit; every write's eigenvalues lie in [0, 1] with the gain divided by ‖q‖∞; the read after a write is a convex combination of the old read and z; K = 1 reduces (3) to EC4's (3); the parameter count and line lengths below.

---

## The three equations

For each seat σ ∈ {her, him} (shared weights; the seat index is dropped), after event i at time t_i, until the next event t_{i+1}, with τ = t − t_i and q_i = sparsemax(ℓ_i / T) the key of event i:

**(1) flow:**  c(t) = C₀q_i + e^{−δ_i τ} ⊙ (c_i − C₀q_i) + δ_i τ ⊙ φ((δ_i − ε) τ) ⊙ e^{−ε τ} ⊙ (C_i − C₀) q_i

**(2) fast jump:**  c_{i+1} = f_{i+1} ⊙ c(t_{i+1}) + ι_{i+1} ⊙ z_{i+1}

**(3) map jump:**  C_{i+1} = C̄ + (ῑ_{i+1} / ‖q_i‖∞) ⊙ (z_{i+1} − C̄ q_i) q_iᵀ,  C̄ = C₀ + e^{−ε (t_{i+1} − t_i)} ⊙ (C_i − C₀)

**Objects.**
- c ∈ ℝ^D: the fast cells (D = 256). C ∈ ℝ^{D×K}: the **lived map** (K = 64 slots). C₀ ∈ ℝ^{D×K}: the population map, a trained parameter (the innate and temperamental rest, now content-dependent).
- In (1), C₀q_i is the rest and C_i q_i the lived target for this interval. Both are matrix–vector products with the key fixed over the interval.
- In (3), the write key is the **previous** event's key q_i and the value is the **new** event's content z_{i+1}. So the map stores "what came next after moments like that one". Its error term z_{i+1} − C̄q_i is exactly the new content minus the target's left limit c̄(t_{i+1}⁻) (identity checked). The map is corrected by how far the moment that came was from where her state was heading.
- ε ∈ ℝ^D_{>0} is per row (cell), static. Because e^{−ετ} acts per row and q_i is fixed over the interval, (C̄ q_i) = C₀q_i + e^{−ετ} ⊙ (C_i − C₀)q_i, and (1) is the exact solution of dc/dt = −δ_i(c − c̄(t)) with dc̄/dt = −ε ⊙ (c̄ − C₀q_i).

**Where-list** (projections followed by one named primitive; none is an equation by CCEB1's convention):
- φ(x) = (1 − e^{−x})/x, computed as −expm1(−x)/x, φ(0) = 1. δ ≥ ε by construction, so φ's argument is ≥ 0.
- Read: h(t) = o_i ⊙ tanh c(t). Intensity of mark k: λ_k(t) = s_k · softplus(w_kᵀ h(t) / s_k) (Mei–Eisner's scaled softplus).
- Event input: u_{i+1} = [x_{i+1}; h(t_{i+1}); h^{other seat}(t_{i+1}); log(1 + τ_{i+1}); log(1 + Λ̂_{i+1}) or 0; κ_cfg], with x_{i+1} the sum, over the marks merged into this event (§1.1), of the role-relative mark embedding E(k, role) plus the content embedding V_m(clip_c(v)).
- Gates: (f, ι, ῑ, o)_{i+1} = σ(W_g u + b_g); z_{i+1} = tanh(W_z u + b_z); δ_{i+1} = ε + softplus(W_δ u + b_δ); ℓ_{i+1} = W_q u + b_q (the next key's logits).
- ε = softplus(ε̃). T: a trained sparsemax temperature.
- The extra read for the harness (not state): c̄_need(t) = C₀q̃ + e^{−ετ} ⊙ (C_i − C₀)q̃ with q̃ = sparsemax((ℓ_i + G_need d_t)/T). Need keys this read only (§1.6). At d = 0 it equals the target's flow.

**Standard primitives used by name:** matrix products, sigmoid, tanh, softplus, exp/expm1, sparsemax, an elementwise clip, the harness's VIB and decoder, a fixed 3-point Gauss–Legendre quadrature (only in the Λ̂ arm, off by default), and frozen stage-0 tokenizers (a stated Conv1d plus nearest prototype).

### Honest count, and longer or shorter than EC4

- **Three assignments:** the flow c(t), the fast jump c_{i+1}, the map jump C_{i+1}. C̄ in (3) is a named sub-expression after a comma, as EC2's M̄ was accepted (CCEC1). h, λ, u, q and the gates are projections. Λ̂ is **off by default** (CCEC2 EC4-minor 1; CCEC3 m6), so the count is three without argument; with Λ̂ on, it is a stated quadrature of an existing read.
- **Against EC4, line by line** (characters with spaces removed, same plain convention for both; /tmp/claude-0/ED5/len.py):

  | Line | EC4 | ED5 | Change |
  |---|---|---|---|
  | (1) flow | 80 | 85 | +6 % (c̄₀ → C₀q_i, c̄_i → C_i q_i) |
  | (2) fast jump | 43 | 43 | same |
  | (3) target / map jump | 72 | 90 | +25 % (the delta-rule error term and the ‖q‖∞ gain) |
  | **all three** | **195** | **218** | **about 12 % longer** |

- **The where-list is about as long:** it loses f̄ (one gate) and gains the key logits ℓ (one head), log(1 + τ) (one input), and the need-keyed read (one line, outside the state).
- **Why longer, and why not shorter:** the whole growth is the content-addressed write that CCEC1 S1 and CCEC3 S2 asked for. The ‖q‖∞ divisor is CCEC1's repair to sparsemax keys (EC1 S1). Without it, line (3) would be 84 characters (+17 %), but the dominant slot would get only part of the gain when the key spreads.
- **If C_i q_i and C₀q_i are named in the where-list** (as CCEC1 wrote J-M), line (1) is EC4's (1) character for character, and only (3) grows.

---

## In words

- **Two seats, one law.** Her seat is her state; his seat is her run of him with the same weights (EC4 §1.2). Every event jumps both seats, with role-relative marks.
- **Between events, each seat flows in closed form.** The fast cells move from where the last event put them toward a target. The target is read from her lived map by the last event's key: what, in her living so far, came next after moments like this one. The target itself relaxes, per cell, toward the population's rest for that key at slow learned rates.
- **At an event, two things are written:**
  - the fast cells take the new content (2), as in an LSTM;
  - the map is corrected under the previous event's key, toward the new content, by the difference between what came and where her state was heading (3). This is a delta rule; it overwrites only the slots the key touches.
- **Nothing names what a slot holds,** which moments write, what counts as a continuation or how long anything lasts. Keys, values, gains and rates are learned from the forecasting and point-process losses.
- **What it gains over EC4:** many separate associations retrievable by content (K slots of D-dim continuations per seat), held at per-cell rates initialised from seconds to a month. What she keeps about this partner over months is no longer one 240-vector but a map.
- **What it keeps from EC4:** writes only at events, a closed-form state at every real t, persistence through stillness (δ, ε) separate from persistence through activity (f, ῑ by content), per-event timed after-effects through tanh, a trained density of when each person's next unit changes, exact invariance to read ticks, and cost that follows events.

---

## 1. The operation

### 1.1 Events and marks, repaired for the sensor (CCEC2 S1, S2; CCEC1 m1)

The dyad is one marked event stream {(t_i, marks_i, content_i)}. **No event type names a behaviour.**

| Modality | Event | Live time base | Unit (unnamed) | Content v | In L_pp |
|---|---|---|---|---|---|
| voice | the person's voice unit changes | 10-ms hops of engine/boundary/voice.frames | one of K_v = 32 learned prototypes | 9 voice columns + 2 mask bits (11) | **scored** |
| face | the person's face unit changes | **a fixed 30-Hz grid on the engine clock** (resampled, below) | one of K_f = 64 learned prototypes | 52 blendshapes, 6 head, presence, **frame age** (60) | input only (arm A11 scores it) |
| recogniser | the live recogniser emits a word | 80 ms (emission frames, known at 0.08 (i + 1) s) | one type | none | **scored** |
| utterance | a live utterance embedding is ready (EB6 §3.2) | its last word's emission time | one type | 64-d live text embedding | **scored** |
| resume | observation starts after a gap | interaction start | one type | none | never |

**Repair 1, face units robust to the camera's frame rate (CCEC2 S1).**
- Every face sample, live and in training, is first **resampled by timestamp** onto a fixed 30-Hz grid on the engine clock: grid point g takes the latest frame with timestamp ≤ g (a causal hold, no lookahead). Its **frame age** g − t_frame enters the content. A grid point whose latest frame is older than 0.1 s has presence 0.
- The tokenizer's Conv1d (60 → 32, kernel 3 grid points) runs on the grid, so its time span is 100 ms whatever the camera delivers.
- **Frame dropout in training:** per stream and chunk, a drop rate is drawn uniformly in [0, 0.5], and native video frames are dropped independently at that rate **before** resampling. So held grid points, longer frame ages and slower unit changes are in the training distribution.
- **Her rendered face** goes through the same resampler (ARKit weights and head pose of her rendered head, at the render rate, onto the same grid).
- Reported: L_pred and L_pp at 15, 24, 30 and 60 fps (60 is resampled down; 15 and 24 by dropout of a 30-fps stream, as in training).
- Voice needs nothing: its hop is fixed at 10 ms by the engine's own code.
- Because dropout must happen before tokenisation, the face tokenizer runs on the GPU per chunk from a native face cache (§7.1). Voice events can be precomputed.

**Repair 2, simultaneous events merged (CCEC2 S2).**
- Events whose times agree within 1 ms are **one event** with a multi-hot mark. The grids are 10 ms, 33⅓ ms and 80 ms, so distinct grids are never closer than 3⅓ ms, and 1 ms merges only true coincidences (both people on the same hop, or a hop and a grid point at a multiple of 100 ms).
- A merged event's input x is the sum of its marks' role-relative embeddings and the sum of their content embeddings per modality. It is scored as independent marks at one time: Σ log λ_k over its scored marks.
- It writes **once**: one fast jump and one map write. Jumps and delta writes do not commute, so merging also removes any order dependence from the map.
- **Live:** events pass through a 10-ms reorder buffer on the engine clock and are merged by the same rule, so the live state is reproducible.
- **E_cap:** a chunk whose merged events exceed E_cap (its 99.9th percentile, measured in stage 0) is split at the cap; the remainder starts the next chunk with the carried state. No event is ever dropped.

**Repair 3, scoring restricted (CCEC1 m1).** L_pp scores voice units, word emissions and utterances only. Face units are inputs with content and unscored by default, because the time a continuous face signal crosses a Voronoi boundary is mostly the speed of movement. Arm A11 scores them.

**Repair 4, the frozen units no longer decide alone (CCEC3 S1).** See §3.4: `unit_rate` sampled on a grid, the frames-plus-events arm decisive, optional fine-tuning on L_pred only.

**Live parity.** Every event comes from a stream the Mac computes live and causally (harness v2). Offline `speech`, `word_onsets` and released segments never enter the state; they remain harness targets. SwiftF0 and iris points are excluded (M9). Her side: one named live source per channel, §8.3.

### 1.2 Two seats, two maps

- Two copies of (c, δ, o, C, ℓ), one per seat, with identical weights; C₀ is shared. Roles are assigned at random per stream and epoch (EB6 §3.3).
- The seats couple only at events, through u (each seat's gates read the other seat's h). Between events each seat flows on its own. That is correct for a jump process; EB5 and EC3, by contrast, couple their seats every frame (CCEC1 m3, stated).
- **Each seat has its own map.** Her seat's map is written under her seat's keys and holds what followed moments as she lives them (both people's events, role-relative). His seat's map is written in his seat and holds her model of what follows moments as he lives them. It is written only in her run of him, so it is **something of his alone** that `partner_drain` can act on (§8.1, CCEC3 checklist).
- Mutual excitation is learned. No Hawkes kernel is set or shaped by hand.

### 1.3 Between events: relaxation toward a lived continuation

- After event i, the fast cells relax at the event-set rate δ_i toward the target c̄(t) = C₀q_i + e^{−ετ} ⊙ (C_i − C₀)q_i, which itself relaxes per cell at ε toward the rest C₀q_i.
- **At ε = 0 and K = 1 this is Mei–Eisner exactly.**
- **Two effects follow from the form** (Mei–Eisner §3.2.2; EC4 §1.3), now content-addressed:
  - **a delayed swing:** when c starts far from a target of the other sign, tanh holds h near its bound and then swings, an after-effect that peaks seconds later with no further input. Where it swings to is what the map says comes next after this key;
  - **a temporary jump with no lasting trace** (ι large, ῑ ≈ 0), or a lasting correction of the map (ῑ large).
- The read h(t) is defined at every real t, so the harness reads it at whatever ticks it likes.
- The intensities λ_k(t) read h(t). As c moves toward the lived target, the intensity of the units that usually come next after this key rises. Anticipation of the next event is a property of the flow, learned through the map, with no latency or window written anywhere.

### 1.4 At events: a prediction-error write under the previous key

- Line (3), per row d: C_d ← C̄_d (I − g_d q_i q_iᵀ) + g_d z_d q_iᵀ, with g_d = ῑ_d / ‖q_i‖∞.
- **No reflection:** the eigenvalues of I − g q qᵀ are 1 (on q's complement) and 1 − g‖q‖². Since ‖q‖² ≤ ‖q‖∞‖q‖₁ = ‖q‖∞ on the simplex, g‖q‖² ≤ ῑ ≤ 1. So every write's eigenvalues lie in [0, 1] (CCEC1's EC1-S1 repair; checked on 1,000 random sparsemax keys).
- **Full gain for the dominant slot:** the update of slot j* = argmax q is ῑ (z − C̄q) whatever the key's spread. So the encoder's key spread no longer decides how much the main slot learns (EC1 S1).
- **The read is bounded:** after a write, C_{i+1}q_i = (1 − s) C̄q_i + s z with s = ῑ‖q‖²/‖q‖∞ ∈ [0, 1], a convex combination of the old read and z ∈ (−1, 1)^D.
- **Entries are not bounded uniformly by this argument.** Components of a row orthogonal to q are unchanged by a write, and a spread key can push single entries past 1. In 2·10⁵ random unit-value writes with no decay, entries stayed below 4 (a private check, not evidence). The decay toward C₀ bounds them over time. The largest |C − C₀| entry and ‖C − C₀‖_F per seat are mechanism-alive logs (§7.4).
- **Why the previous key (default) rather than the current one.** With the current key (CCEC1's written J-M; arm A3), the map stores "where to settle after an event like this", and the slot's read moves toward z, exactly EC4's target move. With the previous key, the map stores "what came after moments like that one", written against the target the state was actually heading to. Then:
  - the map is a lived transition memory over learned event codes;
  - its write is error-correcting (what the ED4 slot asks of EC3);
  - it answers CCEC3's "structurally impossible: writing what actually followed a moment into the state" (EC4 Breadth).

  At K = 1 the two coincide (q ≡ 1).
- **Only one event ahead per write.** ED5's map reaches one event ahead per write. Longer reach comes through the learned value z (which reads both seats' h and so can carry anything the state carries), and through the harness decoder. It does not come from fixed horizon bins. J-E (arm A8) is the map with bins to 60 s; §4 compares them.

### 1.5 Gaps between interactions, and long absences

A harness gap is an interval with no events and presence 0 (harness v2 and v3):
- the flow (1) and the map's decay C̄ carry both seats across it in one closed-form step; the next interaction begins with a `resume` event;
- what happens to held content over a gap is set by **learned rates** (δ from the last event; ε per cell, initialised log-spaced from 10 s to 30 days) and by **two separate configuration rows**, `absence_clock` (own.time) and `partner_drain` (mourn.drains) (§8.1). It is never set by the order of operations;
- the compensator in L_pp excludes gap time, so a gap is censored time, not silence;
- the gap law is harness v3's: no gap with probability 0.1, otherwise log-uniform on [10 s, 1 day] (CCEC2 F1; CCEC3 G2).

### 1.6 Need, and where it may enter (ϑ_N; CCEC3 m1)

- **A need port** d_t ∈ ℝ^{n_d} keys **one read only:** the need-keyed map read c̄_need(t), appended to the harness read r(t) (§2). It never enters the gates, the values, the write key, or the carried state. This is X3 D6 ("need may key a read, never shift a mean") and X2 I23 ("the carried state never reads the deficit") together. At d = 0 it has exactly no effect. G_need is zero and frozen on Seamless (no body variables).
- **`need_acts_stored` (ϑ_N),** a configuration row, live only: which of her acts write her map. Either her realised act, as rendered; or her need-free act, the efference copy rendered from the act head with d = 0 (X2 I24) and tokenised by the same units; or a mix. n/a on Seamless.
- **`self_write`** is a separate row: whether her own events write at all (a factor on ι, ῑ for her events in her seat). Sampled in training.
- **An arm, not the default:** `need_entry = gate` (d into u with stop-gradient). CCEC3 m1 offered this; it is kept only as an arm because it lets need into the carried state, which I23 warns against.

### 1.7 What it nests (each by a flag, same parameters ± the removed ones)

| Setting | Becomes | Checked |
|---|---|---|
| K = 1 (q ≡ 1) | EC4's (3), with f̄ tied to 1 − ῑ and z measured from the rest (a bias shift) | chk.py, exact |
| K = 1, `map_event_forget` on (arm A9: an extra per-event gate f̄ on C̄ − C₀) | EC4 with its target forget gate equal to f̄(1 − ῑ). The delta rule couples the two gates, so EC4's independent (f̄, ῑ) are reached only where f̄_EC4 + ῑ ≤ 1. With ε = 0 and C₀ = 0 as well, Mei–Eisner's continuous-time LSTM (two seats) under the same coupling | by substitution |
| `fast_cells = off` (δ → ∞, f = ι = 0: c = c̄) | an **event-time gated delta-rule memory** with a population prior, exact per-row decay and two seats. With C₀ = 0, ε = 0 and A9's f̄ as a scalar, it is Gated DeltaNet written at events | by substitution |
| `write_key = current` | CCEC1's J-M as written | — |
| every 100-ms frame an event (A0) | a continuous-time LSTM with a lived map on the grid | — |

---

## 2. Parameters, state, inputs, outputs, cost

Settings: D = 256, K = 64, mark embedding X = 64; 99 mark types per person (32 voice, 64 face, word, utterance, resume), 198 role-relative per seat; scored: 34 per person (32 voice, word, utterance).

| Parameter | Shape | Count |
|---|---|---|
| W_g, W_z, W_δ, W_q with biases (f, ι, ῑ, o, z, δ; ℓ) | (6D + K) × u, u = 64 + 2D + 1 + 8 + 6 = 591 | ≈ 947.2 k |
| C₀, the population map | D × K | 16.4 k |
| intensity heads w_k, s_k (self and other, shared by the seats) | 2 · 34 × (D + 1) | 17.5 k |
| mark table E (type × role) | 2 · 99 × 64 | 12.7 k |
| content embeddings V_m (voice 11 → 64, face 60 → 64, text 64 → 64) | | 8.8 k |
| ε̃; T | D; 1 | 257 |
| G_need (configuration) | n_d × K | 0 trained |
| **core total** | | **≈ 1.003 M** (EB6's 1.0 M ± 10 %) |
| stage-0 tokenizers (frozen, reported, outside the core) | voice Conv1d 11·32·5 + 32 × 32; face 60·32·3 + 64 × 32 | ≈ 10 k per rate |

The 8 Λ̂ inputs are zero unless arm A4 is on. The 6 configuration inputs κ_cfg are `self_write`, three `k4_reading` factors (face, voice, words), 1/c of the content clip, and the role bit.

**State per seat** (after an event): c, δ, o ∈ ℝ^{256}; C ∈ ℝ^{256×64}; ℓ ∈ ℝ^{64}; t_i. Two seats: **34,434 numbers, about 135 KB in fp32.**
- Against EC4: 7.7 KB, so about 17× larger.
- Against other maps: EC1's map and elastic part (348 k numbers) are about 10× larger, and EB1's state was 16 k numbers. Still a small map. The added 16 k numbers per seat are the capacity.

**Inputs.** The merged event stream at native times: t [B, E] fp64; multi-hot marks [B, E, 2·99] (bit-packed); content [B, E, 3, 64] fp16 (one slot per modality, summed when merged); gap and observed flags. The core does not read EB6's grid inputs or κ's coded one-hots. κ stays the decoder's.

**Outputs.**
- The read r(t) = [h_her(t); c̄_need,her(t)] ∈ ℝ^{512} at each processed harness step: to EB6's W_z and to the H1 linear skip.
- The intensities λ_k(t) of both seats, for L_pp and evaluation.

**Cost.**

| | Multiply-adds |
|---|---|
| per event, both seats: gates 2 × 1,600 × 591; map decay, read, write 2 × 4 × D·K; intensities | ≈ 2.06 M |
| per harness read (both seats' h, c̄, λ; from cached vectors) | ≈ 0.1 M |
| at about 14 merged events per second at the middle unit rate (§3.4; measured in stage 0) | ≈ 2.9 M per 100-ms frame |
| live on the Mac | ≈ 29 M per second; **nothing while nothing changes** |

---

## 3. Training data and objective

### 3.1 Data

- The Seamless Interaction **train** split, chained into sessions by EB6's iterator under harness v2 and v3.
- Plus two native caches built once from the shards with loader `native=True`:
  - **voice events per unit rate:** about 8 bytes plus a content index per event, a few GB per rate;
  - **the native face cache:** per video frame its timestamp, 52 blendshapes in uint8 and 6 head values in fp16, both people. About 3.8 KB/s, **≈ 55 GB** for about 4,000 dyad-hours. Face tokenisation happens per chunk on the GPU after frame dropout (§1.1).
- Word emissions and live-rebuilt utterances as in EC4.
- Similar real interaction data (CANDOR, NoXi) through the same live feature code, if the operator chooses.
- **Never read:** annotations, the A13 denylist, BFI-2, prompts, relationship labels (evaluation strata only), Imitator streams.

### 3.2 Objective

L = L_EB6 + η_pp · L_pp.
- **L_EB6:** EB6's formula 2 under harness v2: the masked multi-horizon likelihood of both people's 69 channels and words, the 64-d VIB with free bits, InfoNCE on the real run only. It reads r(t) at every processed step.
- **L_pp:** the marked point-process log-likelihood (Mei–Eisner eq. 8), from both seats, over both people's scored marks, per 0.1 s of observed time:

  L_pp = Σ_σ [ − Σ_{events i} Σ_{scored k ∈ marks_i} log λ^σ_k(t_i⁻) + Σ_{observed cells j} 0.1 · Σ_k λ^σ_k(t_j + U_j · 0.1 s) ], U_j ∼ Unif(0, 1).

  - The second sum is the stratified one-sample Monte Carlo compensator, which is unbiased.
  - Gap intervals and cells past an interaction's end are censored.
- **η_pp** (training setting, default 1): the largest value that costs the dense arm A0 at most 1 % of its dev L_pred, chosen on A0 and not tuned for ED5 (EC4's rule).
- **No noise on the state path.** EB6's code noise sits only after r.
- **No extra term for the map.** The map is trained only through what its reads do to L_EB6 and L_pp. Its value z, key ℓ and gain ῑ get gradient through every later flow, jump and read inside the chunk.

### 3.3 Why this objective makes her state carry what the Principles ask, and where it stops

- **What comes next, held by content (brief: expressive structure; Long-term goal S6).** To lower L_pp and the near horizons of L_pred, the target the state flows toward after an event should be what tends to follow such moments for this dyad. The map is the only place a dyad-specific answer can be kept for many different kinds of moment at once. A relationship specific to the partner can then form as C − C₀, per seat, retrievable by content.
- **When, not only what.** L_pp makes the state carry a calibrated hazard of each person's next voice-unit change, word emission and utterance, at 10–80-ms resolution, with no latency or window written anywhere (X2 I29, its named onset list replaced by learned units).
- **Others through her own law (Principle 3).** His seat is her law in his position. Its map is her model of what follows moments as he lives them. InfoNCE and EB6's shifted-partner evaluation measure whether this is about this partner.
- **Nothing labelled or named (Principles 1, 2; 2026-12-13 rule).** Units are prototypes fitted to reconstruct signals; slots are columns of a learned key space; nothing is inspected to define anything.
- **Nothing maximised about him (Principle 6).** Both terms are proper scores of forecasts.
- **Where it stops.**
  - Seamless has no body variables, so need, satiation and valence are not trained; the need port is zero and frozen (§1.6).
  - Persistence beyond a session is barely trainable (about 1.2 sessions per person). §3.5 says exactly what gradient slow rates get.
  - Her live side is a rendered face and TTS (M10); `own_privileged` stays off.

### 3.4 The segmentation is measured, not decided (CCEC3 S1; CCEC2 minor 3)

- **`unit_rate` sampled over a grid.** Stage 0 trains three tokenizer pairs, at about 1, 3 and 10 unit changes per second per person per modality. Each is reported with its measured rates, before any budget is booked.
  - The **middle rate (3/s) is named now** as the one the decision rule uses; it is never chosen after results.
  - The gate trains ED5 at all three rates, and results are reported as a function of the rate.
  - Expected merged event rates for the dyad: about 7, 14 and 40 per second.
- **The frames-plus-events arm A1 is decisive** (§7.3): every 100-ms frame is an event, plus the native unit events. There the learned gates decide what writes, and the units add only sub-frame timing. If A1 matches or beats ED5 at the middle rate, the frozen segmentation is not earning its place, and A1 becomes the main form carried forward.
- **Optional fine-tuning on the forecast loss only (arm A10).**
  - The tokenizer encoders are unfrozen with gradient from L_EB6 only. The quantised prototype vector replaces E's unit row for voice and face marks, passed straight-through to the encoder output (VQ-VAE style).
  - L_pp is stop-gradient into the tokenizer, so the point-process term still cannot choose its own events.
  - Said plainly: event *times* get no gradient (an argmin change is not differentiable). The forecast loss moves the encoder, and the boundaries move with it from one chunk to the next, because tokenisation runs per chunk on the GPU. Voice events must then also be tokenised per chunk, from a native voice cache of about 4.4 KB/s (≈ 63 GB more in fp16).

### 3.5 How slow rates get gradient under 60-s truncation (harness v3)

- **Chunks are 60 s of observed time.** Gap intervals do not count toward a chunk's length, so a chunk that contains an interaction boundary carries the end of one interaction, a gap of up to one day, and the start of the next interaction of the same session.
- **Inside such a chunk, the gap is one closed-form step.** The forecasts and intensities after it depend on e^{−ε τ_gap} through both the flow (1) and the map decay C̄. So ε gets a true gradient at the scale of the sampled gap, up to a day, from a 60-s chunk. That is the one structural advantage of an exact-flow design here.
- **The signal is weak.** It is "how much of what was carried before the gap still helps after it" for the same pair in a random interaction order. With 1.2 sessions per person, day-scale content specific to one partner is barely in the data.
- **Content held from earlier chunks** is detached. It shapes forward computation but gets no gradient: what the map should keep for hours is learned only from within-chunk spans and gap crossings.
- **The paired long-truncation run** (H5: ED5 and A0 at 600 s of observed time, B = 64) is the place slow rates get more. Learned ε is reported against its initialisation per decade.
- **Live,** ε can be bounded by the operator's `slow_rate_bounds` row (§8.1).

---

## 4. What the event clock adds to a map, and what the map adds to the event clock (said plainly)

**Information.**
- As EC4 §4 showed (re-derived by CCEC1), an event-time state carries no information a 100-ms state with the right inputs could not, except the timing and order of input events inside a frame.
- The map does not change that. It changes **capacity:** how many separate associations the fixed state can hold and retrieve by content.

**Against J-E (arm A8: ED1's map code written only at ED5's events).** Both write a content-addressed map only when something changes, both decay exactly in elapsed time, and both cost nothing in stillness. They differ in four ways:

| | J-E (ED1 at events) | ED5 (J-M) |
|---|---|---|
| map rows | futures: person × bin × live channel, bins to 60 s | the state's own cells (learned D-dim continuation codes) |
| value written | lived feature means over each bin, written late as each bin closes | the next event's learned content z, written one event late |
| between writes | nothing moves except decay; read = M q | the fast state flows toward the map's read through a two-rate relaxation, with timed after-effects through tanh |
| timing | none of its own | a trained intensity from the flowing state |

Pre-registered expectation (P6): **ED5 ≥ J-E at 0.1–2 s and on L_pp; J-E ≥ ED5 at 10–60 s.** J-E's bins carry far futures directly; ED5's map reaches one event ahead per write.

**Against EC4 (arm A2, K = 1).**
- With one slot, everything EC4 keeps is one vector. Every new kind of moment overwrites it in place.
- With K slots under sparse keys, a write touches only the slots the key selects. The rest are kept at their per-cell rates. Forgetting is then by competition between keys that share slots (kin to X2 I12, not its conserved total), and by time.

**Against the map alone (arm A5, `fast_cells = off`).** Without the fast cells the state is the map read itself, an event-time gated delta-rule memory. What the relaxation adds is a state between the present and the expected continuation, the delayed swing, and per-event rates δ.

---

## 5. Comparison

- **Attention (and the whole-session Transformer, THP).**
  - Attention recalls any single past event by content, at a cost that grows with history.
  - ED5 keeps a fixed D × K map per seat. It recalls slot contents (what followed moments that share key slots), not single events.
  - What it has that attention lacks: a state defined at every real t, a closed-form carry across any gap, a live cost bounded per event, and an exact intensity.
  - An event-level THP-like Transformer stays the recall upper bound.
- **State-space models (S4, S5, Mamba).**
  - Between events, for fixed (δ_i, ε, q_i), the flow is linear: a 2 × 2 real block per cell, discretised exactly over τ.
  - It differs from a selective SSM in four ways: the relaxation's target is a content-addressed matrix read; the jump is a gated nonlinear cell reading both seats; each event sets its own δ and o; and the tanh read swings late.
  - A selective SSM's state is a fixed linear function of the input history. ED5's map is a state-dependent, error-correcting function of it (the delta rule's error term).
- **Linear attention and fast weights (DeltaNet, Gated DeltaNet, Ba et al. 2016).**
  - Line (3) is a delta-rule fast-weight write, with per-row exact time decay toward a learned prior C₀ (not toward 0) and sparse simplex keys with ‖q‖∞ gain. With the fast cells off, ED5 is an event-time Gated DeltaNet (§1.7).
  - What ED5 adds: (i) the map is the *target* of a continuous-time flow, not only something read; (ii) the write key and value are one event apart, so the map is a transition memory whose error is the gap between where the state was heading and what came; (iii) writes happen only at events, at native time; (iv) a trained intensity reads the flowing state.
  - Fast weights read at the present key. ED5's state *moves toward* the read over a learned time course, so the same association produces an after-effect whose timing is set per event.
- **Gated cells (LSTM, GRU).**
  - ED5 is a continuous-time LSTM whose cell target is a matrix memory read.
  - An LSTM's target is its own cell vector. Its capacity for separate associations is O(D); ED5's is about O(K) value vectors of size D per seat.
- **Memory networks (NTM, DNC).**
  - Content addressing only: sparse keys, a delta (erase-and-add) write, as NTM's erase/add with the erase vector tied to the key.
  - No location addressing, no usage-based allocation, no temporal link matrix. The time-ordered link is replaced by the one-event-delayed key–value pairing, which stores transitions in content space.
  - Left out deliberately: allocation would decide by hand what gets a new slot.
- **Neural Hawkes, neural jump ODEs, intensity-free TPPs** (as EC4 §5.1).
  - ED5 is a neural jump ODE whose flow is a closed-form two-rate relaxation toward a memory read. Its intensity is defined at every t.
  - Mei–Eisner's model is its K = 1, ε = 0 case.

---

## 6. Ingredients, cited to the X-files, and what was left out

| Ingredient | Where in ED5 | X-file (and its report) |
|---|---|---|
| point-process likelihood of both people's events, learned kernels | L_pp; intensity heads on both seats. **Changed:** the named onset list is replaced by learned units | X2 I29 (Report 54 AF3; Report 52) |
| event-gated, error-correcting delta-rule write | (3) at events, error against the decayed map, write key one event back | X2 I9 (Reports 35, 39). **Changed:** the event is a unit change, not a learned detector; the "trace" is the previous event's key |
| matrix fast-weight state, delta rule | C, line (3) | X3 A3 (R79, R80, R94, R95) |
| store whose values are filled in by what followed | the value z_{i+1} written under the key of event i | X1 S8 (R22, R25, R27, R31), here in a map, one event late |
| budgeted sparse read with exact zeros | sparsemax keys q | X1 R3 (R22–R33) |
| elapsed-time step; a gap is one step | closed-form (1) and C̄ over any τ | X3 B7 (R79, R80, R122–R125) |
| learned forgetting hazards, log-spaced | δ per event; ε per cell, log-spaced initialisation | X3 B5 (R77, R78, R80, R81, R98) |
| forgetting by new experience | f per event; local overwrite in (3). **Kin to** I12; no total is conserved (CCEC3 m5: I20 no longer cited) | X2 I12 (kin) |
| write by innovation | the error z − c̄(t⁻) in (3); Λ̂ as an input in arm A4 | X3 B1 (R87, R123–R125) |
| presence as a point of the domain | no events and no compensator over unobserved time; frame age and presence in content | X3 B8 (R73, R77, R120, R121) |
| hazard read for timing | the intensity read; R3-hazard | X3 C3 |
| one law in two seats | tied seats, role-relative marks, a map per seat | X2 I2; X1 S2; X3 A8 |
| need keys a read only; the carried state never reads it | c̄_need appended to r; G_need zero | X3 D6; X2 I23 |
| need-free act stored (efference) | `need_acts_stored` | X2 I24; X3 B3 |
| bounded influence on one moment | only the content clip in `innovation_bound` | X3 B11 (as a row, not a fixed weight) |
| multi-horizon likelihood, bottleneck | EB6 harness | X3 D1, D3; X1 T1 |
| affect as reads of the operation | evaluation reads: write error ‖z − c̄(t⁻)‖, jump size, living share ‖(C − C₀)q‖ | X3 C4 |

**Left out deliberately.**
- A general neural ODE flow (needs a solver).
- An intensity-driven drift (breaks the closed form).
- Per-slot rates ε ∈ ℝ^{D×K}: possible in closed form, but the flow then sums over slots at D·K per read. Kept as an idea, not an arm.
- The yield (X1 U2) and certainty (X1 U10): both would be a fourth line. They are ED1's and ED2's answers on the map family.
- Replay and an episodic store (EC2's); usage-based allocation (DNC).
- Hand Hawkes kernels.
- Mimi codes as events (not sparse).
- κ's coded turn one-hots in the core (CCEB3 G4).
- ED1's row layout for C: ED5's map rows must be the state's cells, because the flow relaxes the cells toward the read. J-E (A8) is the place ED1's layout meets the event clock.

---

## 7. Implementation

### 7.1 Stage 0 (once)

1. **Native caches** (CPU, with EB6's cache build): voice hops, word emissions and utterances per interaction; the native face cache (§3.1).
2. **Tokenizers at three rates** (≈ 1 GPU-hour each, on 2 % of train sessions): causal Conv1d encoders plus vector quantisers (K_v = 32, K_f = 64), trained to reconstruct the sample with a commitment term and a temporal-coherence term. The face encoder is trained on the resampled 30-Hz grid with frame dropout. `unit_rate` sets 1, 3 or 10 changes per second. Measured rates are reported per modality and person before any budget is booked.
3. **Precompute voice events per rate.** Face events are made per chunk on the GPU (§1.1).
4. **Leak test** of the event pipeline alongside EB6's: perturb every native sample after t (including frame dropout's random draws after t) and check that merged events at or before t are bit-identical. This catches a non-causal kernel, a resampler that interpolates forward, or a reorder buffer that reads ahead.

### 7.2 Forward pass (one chunk; shapes; ≤ 30 lines)

```
# ev: t[B,E] f64, mh[B,E,2,198] role-relative multi-hot per seat, v[B,E,3,64], gap,obs,valid[B,E]; tr[B,R] read ticks
# S: c,d,o [B,2,D]; C [B,2,D,K]; l [B,2,K]; tl [B]. Seat 0 = her. C0 [D,K], eps [D] shared.
def q_of(l): return sparsemax(l / T)                                                  # [B,2,K]
def targets(S):                                                                       # rest C0 q, lived target C q
    q = q_of(S.l); return (C0 @ q[...,None])[...,0], (S.C @ q[...,None])[...,0]        # [B,2,D] each
def flow(c, d, r, m, tau):                                                            # eq (1), elementwise
    return r + exp(-d*tau)*(c - r) + d*tau*phi((d - eps)*tau)*exp(-eps*tau)*(m - r)
hist, logl = [], 0.
for i in range(E):                                                                    # compiled step + CUDA graphs
    tau  = absence_clock(ev.t[:,i] - S.tl, ev.gap[:,i], cfg)[:,None,None]             # own.time on gap intervals
    S    = partner_drain(S, tau, ev.gap[:,i], cfg)                                    # his seat's deviations, gaps only
    r, m = targets(S); cm = flow(S.c, S.d, r, m, tau); h = S.o * tanh(cm)              # left limits [B,2,D]
    logl = logl + (log(intensity(h)) * ev.scored(i)).sum()                            # merged marks: sum of scored
    x    = Emb(ev.mh[:,i]) + V(clip(ev.v[:,i], cfg.clip))                             # [B,2,64]
    u    = cat(x, h, h.flip(1), log1p(tau[...,0]), lhat_or_zero(S, tau), cfg.vec)      # [B,2,591]
    f, io, ib, o = sigmoid(Wg(u)).chunk(4,-1); z = tanh(Wz(u)); d = eps + softplus(Wd(u)); l = Wq(u)
    f, io, ib = write_factors(f, io, ib, ev, i, cfg)                                  # self_write, k4_reading (§8)
    c    = f*cm + io*z                                                                # eq (2)
    q    = q_of(S.l); Cb = C0 + exp(-eps*tau[...,0])[...,None]*(S.C - C0)             # previous event's key
    err  = z - (Cb @ q[...,None])[...,0]                                              # = z - target left limit
    C    = Cb + ((ib / q.amax(-1, keepdim=True)) * err)[...,None] * q[...,None,:]      # eq (3)
    S    = State(c, d, o, C, l, ev.t[:,i]).where(ev.valid[:,i], S)
    hist.append((c, d, o) + targets(S) + (S.tl,)); ckpt(S, every=35)                   # vectors only; C checkpointed
H  = stack(hist, 1); j = searchsorted(ev.t, tr) - 1                                   # last event before each read
hr = H.o[j] * tanh(flow(H.c[j], H.d[j], H.r[j], H.m[j], tr - H.tl[j]))                 # [B,R,2,D]
cb = H.r[j] + exp(-eps*(tr - H.tl[j]))*(H.m[j] - H.r[j])                              # target flow = c̄_need at d = 0
r_out = cat(hr[:,:,0], cb[:,:,0])                                                     # [B,R,512] -> EB6 W_z, H1 skip
lc = (intensity(read_at(H, cells)) * 0.1 * cell_observed).sum()                       # stratified compensator
L_pp = -logl + lc
```

Live, the need-keyed read replaces `cb` by C₀q̃ + e^{−ετ}(C − C₀)q̃ from the current map. In training d = 0, so it equals `cb` and needs no map at read time.

### 7.3 Training recipe, arms and baselines

**Recipe.**
- **Streams:** EB6's iterator, harness v2 and v3 (gap law 0 w.p. 0.1, else log-uniform [10 s, 1 day]; random roles; interaction-end masks). A harness **event iterator**, specified once and shared with A1, A7 and A8 (CCEC2), aligns events with the harness's chunks in seconds.
- **Chunks:** 60 s of observed time. Merged events padded to E_cap (expected about 900–1,100 at the middle rate). Chunks are split at E_cap, never dropped. State carried and detached.
- **Batch and optimiser:** B = 256; AdamW with EB6's settings; fp32 for the flow, exponentials, log-intensities and the map; bf16 for gate products. The per-event step is compiled (`torch.compile` plus CUDA graphs per chunk, or one fused Triton step; CCEC2 F6). A plain Python loop is 3–5× slower.
- **Initialisation:**
  - b_δ so that 1/δ spans 0.1–10 s;
  - ε̃ log-spaced from 10 s to 30 days, with no weight decay;
  - ῑ's bias at −2 (writes start small);
  - C₀ from N(0, 0.01);
  - T = 1;
  - ℓ at a resume event = 0, so q is uniform;
  - intensity biases at each mark's empirical rate.
- **Memory** (estimates):
  - vectors saved per event per stream about 10 KB, 1,000 events × 256 streams ≈ 2.6 GB;
  - the map is 2 × 64 KB per stream per checkpoint, with √E checkpointing (every 35 events) ≈ 0.6 GB of checkpoints plus ≈ 0.6 GB transient in recomputation;
  - **≈ 4–5 GB in all**, inside one 24-GB GPU.
- **Throughput** (estimates, not measurements):
  - middle rate: about 2.0·10⁸ merged events per epoch / 256 ≈ 7.9·10⁵ sequential steps at 4–9 ms each, **≈ 0.9–2.0 h per epoch**;
  - rate 10: about 3× that (gate scale only);
  - A0: 0.5–1 h; A1: 1.2–2.8 h.

**Arms** (the decisive ones first; each by a flag in one code base).

| Arm | What changes | Tests |
|---|---|---|
| **A1, frames + native events (decisive)** | every 100-ms frame is an event (content: E_in of the frame) plus the native unit events | whether the frozen segmentation earns its place (§3.4) |
| **A0, dense (nesting baseline)** | every frame an event; no native events; EB6 frame-rate dropout | whether event time beats the same operation on the grid |
| ED5 at `unit_rate` 1 and 10 | tokenizers at other rates | the dependence on segmentation (reported as a curve) |
| **A2, K = 1** (EC4's vector form) and **A2′, D = 16** | the low-dimensional versions (CCEC3 G4) | whether the map's capacity matters |
| A3, `write_key = current` | CCEC1's J-M as written | the lived-transition write against the settle-point write |
| A4, Λ̂ on | 3-point Gauss–Legendre on each piece of the interval split at e-folds of δ (at most 3 pieces; CCEC1 m2) | "expected and not come" as an input |
| **A5, `fast_cells = off`** | the event-time gated delta-rule memory (§1.7) | what the relaxation adds over the map |
| **A6, η_pp = 0** | no point-process term; reported against the GRU (harness v3, CCEC2 F2) | whether the extra term carries the result |
| A7, point-process head on others | GRU and ED1 with an intensity head λ(t_k + s) = head(r_{t_k}, s) | whether the gain is the state or the objective |
| **A8, J-E** | ED1's map code with `write_on = events`, fed by ED5's event iterator | what the CT relaxation adds over the map at the same clock (§4) |
| A9, `map_event_forget` | a per-event gate f̄ on C̄ − C₀ | the exact EC4 / Gated DeltaNet nesting |
| A10, `tokenizer_finetune` | encoders unfrozen with L_EB6 only, straight-through; L_pp stop-gradient | whether forecast-trained boundaries help |
| A11, face units scored | face marks in L_pp | CCEC1 m1 |
| A12, one seat | one joint state with D matched by parameters, one map | two tied seats against one |
| H5 pair | ED5 and A0 at 600-s chunks, B = 64 | slow rates under longer truncation |
| general | EB6's GRU, Mamba-2, Gated DeltaNet, Transformer-XL, whole-session Transformer; an event-level THP-like Transformer as the recall upper bound | — |

**Decision rule (pre-registered, at the middle rate).**
1. **Segmentation.** If A1 ≥ ED5 within EB6's margin on L_pred (2–30 s) and on carry gain, then A1 is the main form carried forward; the native units are kept only as timing inputs. (Booked against A1, not against the GRU alone; CCEC2 minor 2.)
2. **Event time.** If A0 ≥ ED5 and A1 ≤ A0, event time adds nothing, and the map-target operation is carried on the grid as A0.
3. **The map.** The map earns its place only if ED5 > A2 on carry gain across sampled gaps and on later interactions of a session.
4. **The relaxation.** The relaxation earns its place only if ED5 > A5 on L_pp and L_pred at 0.1–2 s.
5. **The point-process term.** If A6 ≈ ED5 on L_pred, L_pp is extra supervision and is reported as such.

**Pre-registered predictions** (checked as written).
- **P1:** ED5 ≥ A0 on L_pred at 2–30 s within the margin; strictly better on sensor-rate robustness at 15 and 24 fps. Possibly worse at 0.1–0.3 s on face channels (drift inside a unit).
- **P2:** A1 < A0 in timing nats at 0.1–0.3 s and in L_pp.
- **P3, the low-dimensional ablation (CCEC3 G4):** A2 (K = 1) and A2′ (D = 16) lose carry gain against ED5, and the loss grows with the number of distinct key slots active in the session (the entropy of session-mean q). On streams of a single interaction with low key entropy they are within the margin.
- **P4:** A3 (current key) is worse than ED5 at 0.3–5 s, where knowing what follows matters, and equal at 10–30 s.
- **P5:** A5 (map only) is worse than ED5 on L_pp and at 0.1–2 s, and within the margin at 10–30 s.
- **P6:** ED5 ≥ J-E (A8) at 0.1–2 s and on L_pp; J-E ≥ ED5 at 10–60 s.
- **P7:** A7's head on the GRU closes less than half the GRU–ED5 gap on L_pp. If it closes more, the objective and not the state carries the result.

### 7.4 Gate, mechanism-alive logs and budget

- **EB6's gate:** stable, competitive, alive. For ED5 "alive" means:
  - the share of jumps with ‖c_{i+1} − c(t_{i+1})‖ > 0.01 is neither 0 nor 100 %;
  - the spread of δ is neither collapsed nor saturated;
  - **the map is used:** session-mean key entropy is between 1 and log K nats, the number of slots with write mass above 1 % of the total is more than 4, and the living share ‖(C − C₀)q‖ / ‖C q‖ rises over a session.
- **Logged every 1,000 steps:** the largest |C − C₀| entry and ‖C − C₀‖_F per seat; the write error ‖z − c̄(t⁻)‖; the clipped share per modality at each sampled clip level; event rates per modality after merging.
- **Budget** (estimates):
  - stage 0: ≈ 3 GPU-hours (three rates);
  - gate: ED5 at three rates ≈ 4; A0, A1, A8 ≈ 4.5; A2, A2′, A3, A5, A6, A9, A11 at gate scale ≈ 4; A7 ≈ 1;
  - one full epoch each of ED5, A1, A0: ≈ 5;
  - H5 pair: ≈ 3;
  - **≈ 24 GPU-hours**, against EC4's ≈ 20. A10 (fine-tune) adds ≈ 2 if run.

---

## 8. Configurations (nothing decided), her live sources, harness v3, handles, the checklist

### 8.1 Configurations the operator chooses

One trained model serves every value of the rows marked "sampled", because those values were drawn in training and given to u.

| Configuration | What it sets | Training |
|---|---|---|
| `k4_reading` (K4), **per group: face (with head), voice, words** (word emissions and utterances) | factor s_g ∈ [0, 1] on his events of group g in her seat: ι ← s ι, ῑ ← s ῑ, f ← 1 − s(1 − f); at 0, his seat's h is also withheld from her gates. His events remain scored targets | sampled {0, ½, 1} per group, given to u |
| `w_other_face`, `w_other_voice`, `w_other_words` | weights on his groups in L_pred and L_pp (**the word clause as its own row**, CCEB3 EB6-m3, CCEC3 G5) | 1 by default; each reported both ways |
| `self_write` | factor on ι, ῑ for her own events in her seat | sampled uniform per stream |
| `need_acts_stored` (ϑ_N) | which of her acts write her map: realised, need-free (efference copy, d = 0), or a mix | n/a on Seamless (no body) |
| `need_query` (G_need) | need keys the read c̄_need only; never the state, gates, write key or values | zero, frozen |
| `innovation_bound` (the singular evening) | the clip level c of standardised event content, the **only** bound on one moment's input | **sampled per stream from {∞, 8, 4, 2} SD**, 1/c given to u; QC-flagged frames enter as presence 0 (CCEC3 G1) |
| `absence_clock` (own.time) | which τ the flow and the map decay see over a gap: raw, warped, or stopped | raw τ, gaps per harness v3 |
| `partner_drain` (mourn.drains) | an extra factor e^{−κ_d τ_gap} on **his seat's** lived deviations, c − C₀q and C − C₀, on gap intervals only. Her seat's map has no part that only his events wrote (its rows are cells, not roles), so the drain has no object there and does not touch it | none (κ_d = 0) |
| `slow_rate_bounds` | floor and ceiling on ε, **live only**; training uses no clamp (CCEC3 m2) | none in training |
| `own_privileged` | her intended event times in place of her rendered ones (M10) | off |
| handle wiring | none, R1-habit, R2-code, R2-key, R3-hazard | none |

**Training settings, not switches:** D, K, K_v, K_f, `unit_rate`, E_cap, η_pp, `compensator_input`, `write_key`, `fast_cells`, `map_event_forget`, `tokenizer_finetune`, `need_entry`, chunk length, B, the ε range.

`own.time` and `mourn.drains` are two rows (`absence_clock`, `partner_drain`), never merged. Neither is set.

### 8.2 The singular evening, and no second cap

- One event can take a slot wholly: at ῑ = 1 the dominant slot's read becomes z. With a small ε on the cells that hold it, it persists until a later write under an overlapping key changes it. Sparse keys mean unrelated later moments do not touch it.
- So one moment can be kept, with no added device, and nothing forces it to be.
- **No second fixed cap on one moment's evidence exists outside `innovation_bound`.**
  - ῑ ≤ 1 is a gate on a convex write: the most any write can do is replace a slot's read.
  - tanh on z is the state's range, not a limit on how much one moment counts relative to others.
  - The ‖q‖∞ divisor raises the gain of a spread key; it never lowers it.
  - The content clip is sampled in training, including ∞, as above.

### 8.3 Her side live: one named source per channel (harness v3; CCEC2 F3, F4)

| Her channel | Live source | Same path as training? |
|---|---|---|
| face units | the renderer's ARKit 52 weights and her rendered head pose, through the 30-Hz resampler of §1.1 | the resampler and tokenizer, yes; noise-free (frame dropout covers rate, not noise) |
| voice units | engine/boundary/voice.frames on her Kokoro TTS output audio, 10-ms hops | yes |
| word emissions | the Kyutai recogniser on her TTS audio (a second instance) | yes (training ran it on her recorded audio) |
| utterances | rebuilt from those recognised words (EB6 §3.2) | yes |

- **Bleed in the Mac parity check:** her TTS voice can leak into his microphone. The operator's parity check (data-prep open question 3) adds: play her voice alone and measure his `vad_live`, his voice-unit event rate and his word emissions. Nonzero rates mean his seat is being written by her voice, and the echo cancellation must remove it before any live claim.
- No design change; reported.

### 8.4 Harness v3 items, one by one

| Item | ED5 |
|---|---|
| one absence distribution | 0 w.p. 0.1, else log-uniform [10 s, 1 day]; carry gain per gap decade |
| extra loss term off, against the GRU | arm A6 |
| one live source per her channel; bleed | §8.3 |
| slow rates under 60-s truncation | §3.5 |
| frame jitter closing zero, one or two delayed bins | **ED5 has no delayed bins.** A dropped or doubled camera frame can only delay, remove or add a face-unit event on the 30-Hz grid. Coincident events are merged into one write, so no step ever writes twice. Each write uses exactly one key, the previous merged event's. Harness tick jitter changes nothing, because the state does not depend on read ticks. Arm A8 (J-E) inherits ED1's rule |
| shared map layout (ED1–ED3) | not applicable to ED5's own map (its rows are the state's cells, §6). A8 uses ED1's layout exactly |

### 8.5 Handles (EB6 §7.2; none wired)

- **R1-habit:** the decoder's words head from her code.
- **R2-code:** overlap of her code at a line's time and now.
- **R2-key:** her seat's key q stored with each line; relevance = overlap of sparse key slots.
- **R3-hazard,** directly from the state: her seat's integrated intensity of her own voice-unit and word events over the next 0.5 s, a closed-form integral of the read.
- **Evaluation reads only:** the write error ‖z − c̄(t⁻)‖ (how far what came was from where her state was heading, a quantity curiosity or arousal could later be built on, X3 C4); the living share ‖(C − C₀)q‖; key entropy.
- A draft score by its forecast effect on him (`seek.forecast`, L27) is the operator's, listed and not proposed. **No fixed text for Claude is proposed.** Claude never sees a number from this state (Principle 4).

---

## 9. Every EC critic objection to EC4, and its repair here

| # | Objection (critic, item) | Repair in ED5 | Where |
|---|---|---|---|
| 1 | A 2 × 240 vector cannot hold many lived associations retrievable by content (CCEC1 S1) | J-M: the target is a D × K delta-rule map per seat; EC4 is the K = 1 arm | Eqs; §1.4; §1.7; A2 |
| 2 | Events depend on a frozen tokenizer; L_pp partly scores the tokenizer (CCEC1 m1) | L_pp scores voice units, word emissions and utterances only; face units are unscored inputs (A11 scores them); rates measured before training | §1.1 repair 3; §7.1 |
| 3 | Three Gauss–Legendre nodes are inaccurate over long intervals (CCEC1 m2) | Λ̂ off by default; in A4, split at e-folds of δ (≤ 3 pieces), three nodes each | §2; A4 |
| 4 | Seats couple only at events (CCEC1 m3) | stated, against EB5 and EC3's per-frame coupling | §1.2 |
| 5 | Λ̂ makes the count arguable (CCEC1 count; CCEC2 minor 1; CCEC3 m6) | `compensator_input = off` is the default; three lines without argument | Count; A4 |
| 6 | Face units depend on the camera's frame rate; her rendered face differs (CCEC2 S1) | timestamp resampling onto a fixed 30-Hz grid with a causal hold and frame age; frame dropout 0–50 % before tokenisation; her face through the same resampler; reported at 15/24/30/60 fps | §1.1 repair 1 |
| 7 | Simultaneous events have no order; jumps do not commute; E_cap overflow (CCEC2 S2) | merge within 1 ms into one multi-hot event with one write; 10-ms live reorder buffer; split chunks at E_cap, never drop | §1.1 repair 2; §7.3 |
| 8 | Fairness of inputs (CCEC2 minor 2) | booked against A1; A7 gives others the objective; A6 reports it without L_pp against the GRU | §7.3 |
| 9 | Cost depends on unmeasured event rates (CCEC2 minor 3) | rates measured per grid point in stage 0 before booking; budget per rate | §3.4; §7.4 |
| 10 | Needs a second iterator aligned in seconds (CCEC2 harness fit) | one harness event iterator, shared with A1, A7, A8 | §7.3 |
| 11 | Her side live is unspecified per channel (CCEC2 F3); bleed (F4) | one named source per channel; bleed in the parity check | §8.3 |
| 12 | Slow rates get no gradient under 60-s truncation (CCEC2 F5) | chunks in observed time; gaps inside a chunk give ε gradient at the gap's scale; H5 pair; learned ε reported | §3.5 |
| 13 | Sequential, launch-bound (CCEC2 F6) | compiled step with CUDA graphs or a fused Triton step; A5 is cheaper (no fast cells), though still sequential over events | §7.3 |
| 14 | One gap law (CCEC2 F1; CCEC3 G2) | 0 w.p. 0.1, else log-uniform [10 s, 1 day], stated | §1.5; §8.4 |
| 15 | A frozen stage with a hand-set rate decides when the state is written (CCEC3 S1) | `unit_rate` sampled on {1, 3, 10}/s with the decision rate named in advance; A1 decisive; A10 fine-tunes encoders on L_EB6 only (L_pp stop-gradient) | §3.4; §7.3 rule 1 |
| 16 | A vector fails the brief's expressive-structure requirement (CCEC3 S2) | the map per seat, content-addressed, with the low-dimensional ablation and its prediction (P3) | §1.4; §4; P3 |
| 17 | ϑ_N mislabelled; need has no entry (CCEC3 m1) | `need_query` keys a read only (D6, I23); `need_acts_stored` row; `self_write` separate; `need_entry = gate` only as an arm | §1.6; §8.1 |
| 18 | Day-scale rates are initialisation with no configuration (CCEC3 m2) | `slow_rate_bounds`, live only | §8.1 |
| 19 | Content clip fixed in training (CCEC3 m3 = G1) | clip sampled {∞, 8, 4, 2} SD per stream, given to u | §8.1 |
| 20 | No low-dimensional ablation (CCEC3 m4 = G4) | A2 (K = 1) and A2′ (D = 16), with P3 | §7.3 |
| 21 | Provenance: I20 mis-cited (CCEC3 m5) | I12 cited as kin; I20 dropped | §6 |
| 22 | K4's word clause (CCEC3 G5; ED brief checklist) | `k4_reading` with a words group; `w_other_words` row | §8.1 |
| 23 | `partner_drain` needs something of his alone (ED brief checklist) | his seat's c − C₀q and C − C₀, which only his seat writes | §1.2; §8.1 |
| 24 | No second fixed cap on one moment's evidence (ED brief checklist) | none exists outside `innovation_bound` (argued) | §8.2 |
| 25 | Frame jitter closing zero, one or two bins (harness v3) | no bins; merged events write once with one key | §8.4 |
| 26 | Persistence through stillness rests on an untrained segmentation (CCEC3 S1, the coordinator's question) | the same repairs as 15. The map's content is written by learned keys, values and gains, so what lasts is decided by learned quantities; only *when* writes happen depends on the units, and A1 tests that | §3.4 |

---

## 10. Risks, each with a repair

1. **Slot collapse:** keys concentrate on one or two slots, and ED5 degenerates toward EC4.
   - *Repair:* the "map is used" gate criteria (§7.4); T trained; a sparsemax temperature floor as a training setting. Report the key entropy curve. Do not add a load-balancing loss (it would decide by hand how slots are used) unless the gate fails, and then only as a reported arm.
2. **Entry growth under spread keys** (§1.4).
   - *Repair:* logged; decay toward C₀ bounds it over time. If entries exceed tanh's useful range, use the gain ῑ without the ‖q‖∞ divisor as the arm (entries stayed below 2.7 in the same private check), at the cost of EC1-S1's repair.
3. **Map memory in backprop.**
   - *Repair:* √E checkpointing (§7.3); B = 128 if a 24-GB card is short. The map is never stored per event.
4. **Units flicker** (EC4 risk 1).
   - *Repair:* the coherence term, rates measured per grid point, a 20-ms voice hop if the voice rate stays above 10 Hz per person.
5. **Day-scale ε untrainable on Seamless.**
   - *Repair:* §3.5; `slow_rate_bounds` live; no trained claim of persistence over real absences.
6. **The one-event-late write misattributes** when the previous event is unrelated to what came (for example, a merged event of both people).
   - *Repair:* A3 (current key) tests it. The value z reads both seats and the elapsed time, so the gain ῑ can learn to be small for such pairs.
7. **The decisive arm wins** (A1 ≥ ED5).
   - *Repair:* none needed. A1 is then the form carried forward, with the same three lines and the same map.

---

## Summary

- **The three equations:**
  - (1) **flow:** c(t) = C₀q_i + e^{−δ_iτ}(c_i − C₀q_i) + δ_iτ φ((δ_i − ε)τ) e^{−ετ}(C_i − C₀)q_i: a closed-form two-rate relaxation of the fast cells toward a lived target read from the map by the last event's key, the target itself relaxing per cell toward the population map's read;
  - (2) **fast jump:** c_{i+1} = f ⊙ c(t_{i+1}) + ι ⊙ z;
  - (3) **map jump:** C_{i+1} = C̄ + (ῑ/‖q_i‖∞) ⊙ (z − C̄q_i)q_iᵀ, with C̄ = C₀ + e^{−ετ}(C_i − C₀). A delta-rule write, under the previous event's key, of what came, against where the state was heading.

  Read h = o ⊙ tanh c(t); intensities λ_k = s_k softplus(w_kᵀh/s_k); keys sparsemax(ℓ/T).
- **Length:** three assignments, **about 12 % longer than EC4** (218 against 195 characters, same convention): line (1) +6 %, line (2) equal, line (3) +25 %, all from the content-addressed write. The where-list is about as long.
- **Size and cost:** ≈ 1.00 M core parameters (D = 256, K = 64); live state ≈ 34 k numbers (≈ 135 KB) for both seats; ≈ 2.1 M multiply-adds per merged event, ≈ 2.9 M per 100 ms at the middle unit rate, nothing while nothing changes; ≈ 0.9–2.0 GPU-hours per epoch; ≈ 4–5 GB training memory at B = 256; the lineage ≈ 24 GPU-hours.
- **Objective:** EB6's harness loss (v2, v3) plus the exact marked point-process likelihood of both people's voice-unit, word and utterance events from both seats, over observed time only. The map has no loss of its own.
- **Main choices:**
  - the write key is the previous event's, so the map holds what followed and its write corrects errors;
  - gain divided by ‖q‖∞ (no reflection, full gain on the dominant slot);
  - one map per seat (his seat's map is `partner_drain`'s object);
  - face resampled onto a 30-Hz grid with frame dropout;
  - coincident events merged into one write;
  - face units unscored;
  - Λ̂ off;
  - `unit_rate` on a grid with A1 decisive;
  - need keys one read only.
- **Nests:** EC4 at K = 1 (its target forget gate tied to 1 − ῑ, or to f̄(1 − ῑ) with A9); Mei–Eisner at K = 1, ε = 0, C₀ = 0 under the same coupling; an event-time Gated DeltaNet exactly (fast cells off, A9's f̄ as a scalar); CCEC1's J-M (current key).
- **Nothing decided:** every switch is a configuration row, with `own.time` and `mourn.drains` separate. No fixed text for Claude. No data, training or simulation.
