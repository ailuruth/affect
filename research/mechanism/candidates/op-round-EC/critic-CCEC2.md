# Critic CCEC2, round EC: trainability and implementability

Critic CCEC2, 2026-12-21. Angle: shapes, gradient flow, stability over chained sessions and gaps, memory and GPU-hours on one 24-GB desktop GPU, live parity of every input, key, value and target, whether each forward pass and recipe can be implemented directly, and whether each design fits the harness (EB6 with the v2 amendments) fairly.

**Read:** 00-brief.md (EC), including its Rules and Critique sections; problem-core-operation.md (the 2026-12-21 section); Report 127; EB6 and critic-CCEB2 (my own EB critique, whose facts G1–G8 and H1–H7 I build on); the summaries of CCEB1 and CCEB3 where EC designs cite them; training/data/README.md, training/data/loader.py and research/data-prep/seamless-spec.md (native rates, M5–M12), for shapes only; EC1–EC6 in full.

**No data was opened. Nothing was trained, simulated or run.** Memory and time figures below are my arithmetic from the designs' stated shapes; they are estimates, not measurements, and not evidence.

---

## 0. Facts that bind several designs (cited below as F1–F8)

- **F1. One gap distribution for every entrant.** The designs train with different absence lengths: EC1 samples 0 (p = 0.1) or log-uniform [10 s, 1 day]; EC3 keeps EB6's [10 s, 600 s]; EC2, EC5 and EC6 cite "the v2 range" without stating it. The decision rule compares each candidate with its own nesting baseline, so that pair is fair. But the training picks compare families with each other on carry gain, and carry gain depends on the gap range (CCEB3 G2 and EB6-S2).
  - *Repair (harness, no line changes):* harness v2 fixes one gap law for all entrants and all baselines: δt_gap = 0 with p = 0.1, otherwise log-uniform on [10 s, 1 day], with the gap flag and log δt given to every entrant. Carry gain is reported per gap decade.
- **F2. Candidate-specific extra terms are extra supervision.** EC1 and EC2 add his seat's L_pred; EC3 adds L_next; EC4 adds L_pp; EC5 adds L_code and L_ker; EC6 adds the state-read likelihood. Each is logged separately, and each nesting baseline carries it. The GRU and the other general baselines do not.
  - *Repair:* each candidate is also reported once with its extra term off, against the GRU. Where the term is a head (L_code, L_pp, his-seat L_pred), the GRU can be given the same head (EC4's arm A7 does exactly this).
- **F3. Her own side, live (M10).** Every design feeds her stream through the same channels as his: face, voice, Mimi codes and live text. In training both people are humans. Live:
  - her face is rendered ARKit weights (noise-free, at the render rate);
  - her voice is Kokoro audio, so the voice features and Mimi codes of her stream must be computed by running engine/boundary/voice.frames and Mimi on her TTS output. The live recogniser runs Mimi only on his microphone today, and the rustymimi/PyTorch parity is unmeasured (spec M7).
  - This matters most for EC4 (her events are units of her rendered face and TTS voice) and EC5 (her tokens include Mimi codes, and L_code targets both streams).
  - *Repair (harness):* name one live source per channel of her stream (rendered ARKit resampled to the training frame rate; voice.frames and rustymimi on her Kokoro audio). Run the operator's parity check (data-prep open question 3) on both people's streams before any live claim.
- **F4. Speaker bleed is a parity item for every voice channel.** Seamless audio is per-person and "speaker-bleed denoised" (Beryl canceller, spec). Live, his microphone can carry her TTS voice unless the Mac's echo cancellation removes it. His `vad_live`, voice columns and Mimi codes would then contain her.
  - *Repair:* add it to the same parity check: measure his `vad_live` while only she speaks. No design changes.
- **F5. Slow rates are fitted almost only by the carried forward state, not by gradient.** With 600-step truncation (60 s), a rate whose time constant is an hour or a day gets gradient only through the chunk it is used in. Every sequential design states this (EC1 §2, EC2 §13.6, EC3 §3, EC4 risk 5, EC6 §2). EC5 alone can train on whole sessions (its parallel form).
  - *Repair:* the paired long-truncation runs (H5), and EC5's `whole_session` arm, are the only places slow rates are trained. Report the learned rates against their initialisation.
- **F6. Sequential designs are launch-bound (CCEB2 G6).** EC1, EC2, EC3, EC4 and EC6 need `torch.compile` or a short Triton step plus CUDA graphs per chunk to reach the step times they state; a plain Python loop is 3–5× slower. EC5 runs on existing kernels: FlexAttention, and flash-linear-attention's GLA chunk kernel.
- **F7. Under frame-rate dropout, zero, one or two moments can close a bin in one step.** EC1, EC2, EC3 and EC6 write each delayed bin "at the first processed step after it closes". With regular decimation exactly one moment closes per bin per step. But after a 2 % jitter drop, or where decimation changes between chunks, two moments close in one step, and in the next step none.
  - EC1 then writes "the earliest not yet written" moment, so a one-step backlog persists until a gap clears it: about 12 jitter drops per 600-step chunk.
  - EC2's bound Σ_j ω_{t,j,p} ≤ g needs one late writer per bin per step, so with two it can exceed g and the eigenvalue bound of its write fails.
  - EC3 and EC6 index delays "by elapsed seconds" and do not say which moment is taken.
  - *Repair (no line changes):* allow up to two closing moments per bin per step, each with its own key. For EC2, split the late share between them: ω = g·π^L/n_closing. Size every key ring in seconds, not steps. EC1's ring of 512 steps holds 51.2 s at 10 Hz, but only 17 s if the engine ever steps at 30 Hz.
- **F8. One code base for the map designs.** EC1, EC2 (its map half and arm A2) and EC6 share the same skeleton:
  - rows = person × bin × live channel;
  - delayed keys from a ring of key logits;
  - the `lived` handle;
  - a population map W₀;
  - an exact ZOH forgetting step.

  But they use different layouts. EC1 has 10 doubling bins to 51.2 s and F = 68 (P = 1,360). EC2 and EC6 have EB3's 7 bins to 60 s and F = 65 (P = 910).
  - *Repair:* one row layout, one ring and one `lived` handle in one code base. The second state is then a flag: yield S (EC1), certainty Λ (EC6), or none (Gated DeltaNet). EC2's episodic read and replay are a further flag on top. All of the map arms then become exact nestings of each other, and implementation is paid once. I propose 7 bins to 60 s with F = 65 + `stt_word_emits`. It covers the H4 lookahead, and it makes EC1 about a third cheaper (see EC1 S1).

---

## 1. Per design

### EC1: the map family as one code base

**Count and length.** Three display lines and three assignments (M, S, read). M̄ and U are underbraced in place, and W is implied. **Against EB3:**
- the two state lines are about 9 % shorter, because the leak moves into the exact step;
- the read line is longer, because the harness head (H1 path, VIB, D_θ) is now written out where EB3 wrote "Dec";
- overall it is about 5 % longer by the designer's own count, all of it in the written-out head.

In substance it is not longer. The count is exact.

**Strongest form.**
- The most implementable map in the search.
- Every EB objection is closed in a table of 38 rows, and I checked each one that falls under my angle:
  - live speech row; deterministic state path; ring of key logits attached within a chunk and invalidated at a gap; static τ; gap presence 0; λ ≥ γ in exact form (α ≤ γ for every Δt);
  - no per-row key matrix is ever formed;
  - checkpointing is stated with numbers.
- One code base trains EB1 (n_H = 1, self rows), both Gated DeltaNet arms, a two-rate arm and a trace arm by flags. So each GPU-hour answers "does the late write help?" and "does the yield help?".
- The 30-line pseudo-code is shape-consistent. I traced every einsum, including the seat-ordered delayed-key contraction, the bin-0 innovation slice into x (2 × 68 = 136), and the gap invalidation of `val`.
- Over an absence nothing crosses τ (static τ, σ ≤ 1). That is the clean answer to CCEB2 EB1-S2 and CCEB3 EB1-S1.

**Objections, each with a repair.**

**S1. Memory, batch and the family budget are larger than stated.**
- Per stream-step the recomputed segment saves M̄, U, pre-clip S, the clip mask, M and S. That is 6 × 174 k × 4 B ≈ 4.2 MB, plus δ, β and m (≈ 0.1 MB). The file says 3.7 MB.
- At B = 64, checkpointing every 25 steps: 64 × 25 × 4.3 MB ≈ 6.9 GB of segment, plus 2.5 GB of boundaries, plus the backward's transient gradients of M and S. **About 11–12 GB.** That fits.
- At B = 128, checkpointing every 20: ≈ 11 GB of segment plus ≈ 6.3 GB of boundaries plus transients. **About 19–21 GB.** That is at the edge of 24 GB, with no room for the harness head's four horizons or for fragmentation.
- The family budget of 40–45 GPU-hours is about half of EB6's whole plan.
- *Repair:*
  - B = 64 by default.
  - Adopt F8's 7-bin layout (P = 910). It cuts state, memory and time by about a third, and it lets EC2's arm A2 and EC6 share the code.
  - Gate all six arms. Run full epochs only for EC1, the EB1 arm and the better GDN arm. Add the two-rate arm only if the gate shows the yield alive (saturated share strictly between 0 and 1).
  - Estimate after the repair: EC1 ≈ 1.5–3 h per epoch at B = 64, and the family ≈ 25–30 GPU-hours.

**S2. The `closing` rule under jitter (F7).**
- The forward pass writes one moment per bin per step: the earliest not yet written. Under EB6's 2 % jitter, backlogs accumulate within a chunk. Bin h is then written late against an exact window, which is harmless. But the ring index of a backlogged moment can be overwritten at wrap, and that error is silent.
- *Repair:* `closing` returns up to two ring positions per bin, so idx becomes [B, 10, 2]. The second gets its own m, which the existing einsum handles as one more key row. Size the ring in seconds, as `reach / min δt` plus margin.
- It is a two-line change to the pseudo-code, and it removes a silent misalignment, so I count it serious.

**Minor.**
1. **F1:** EC1's gap law (0 or [10 s, 1 day]) is the right one. It should become the harness's for every entrant, not EC1's alone.
2. **F2:** his seat's L_pred is extra signal. The file's own repair is right: one EC1 run without it, against the GRU.
3. **Far-bin gradient.** At L = 600, 15 % of the 51.2-s bin's writes have an attached moment (the file says so). The paired L = 1,200 run is the right check. Report the encoder's far-bin gradient norm in the gate, as listed.

**Live parity.**
- Every row of Y and every input of c is live: face, head, voice including `vad_live`, log(1 + `stt_word_emits`), and E_in (Mimi, live text).
- Y comes from trailing live sums, which are computable on the Mac (the state table lists them).
- Offline speech and onsets appear only in the harness loss. **Passes**, subject to F3 and F4.

**Fits the harness v2 fairly?** Yes. The H1 path is L G_h M k. H3 is used through `lived`. H4: reach 51.2 s is within 60 s. H5: the paired L = 1,200 run is given to the EB1 arm and the GRU.

**Verdict: in.** Serious 2, minor 3. Implementable directly after S1 (batch and layout) and S2 (two closings per bin).

---

### EC2: store and map, joined in three lines

**Count and length.** Three lines (o, M, S). **Against EB4:**
- the same count;
- about 7 % shorter by symbols with standing named in the where-list, or about 6 % longer with standing inline;
- the where-list is longer by two items (the late/replay split, and the exact decay). The file says so.

Line (2) carries M̄ after a comma (*minor:* underbrace it, as EC1 does).

**Strongest form.**
- CCEB1's join, held at three lines. Store-only (A1), store-only in attention form (A1′, which tests EB2's claim at FlashAttention cost), map-only (A2 ≈ EB3 repaired), map plus replay with no episodic read (A3), no yield (A4), content-free replay (A5), transfer at eviction (A5′), Gated DeltaNet (A6) and EB4 as written (A7) are all flags of one code.
- Coverage is exact by construction: a block not yet lived is absent from its softmax.
- The birth surprise uses the read's own first bin, so there is no extra in-loop head (CCEB2 G8 closed).
- Store loss ψ and capacity are sampled and given as inputs from the first chained step (CCEB2 EB4-S1 closed).
- Every value and write target is a live channel through `lived`.

**Objections, each with a repair.**

**S1. Memory and time are underestimated.** `regrad` re-encodes with gradient every episode that is read, replayed or written in a step: 2 seats × 128 read set, 7 late writers and 8 replays, about 270 windows per stream-step.
- φ's activations per window (a depthwise conv over 20 × 256, then an MLP 256 → 512 → 256) are about 6 k floats, so about 24 KB. Then:
  - 270 × 64 × 24 KB ≈ 0.4 GB per step, so ≈ 10 GB per 25-step segment;
  - plus the gathered values Y_r [B, 2, 128, 910] fp32 ≈ 60 MB per step, so ≈ 1.5 GB per segment;
  - plus 2.9 GB of boundaries and 1 GB of ring codes.

  **Peak ≈ 15–18 GB**, against the file's 7–8 GB.
- Step time: top-k over up to 25 k entries for three queries, about 270 re-encodings, 15 + R write gathers and a 910 × 128 map. Expect **8–15 ms**, not 5–10, so **≈ 3.5–7 h per epoch** at B = 64.
- *Repair (no line changes):*
  - take gradient through `regrad` only for the top 16 read entries per seat and for the writers; the rest of the read set contributes values computed without gradient, which is the same top-k straight-through the file already uses for selection;
  - keep φ's activations in bf16;
  - checkpoint every 10 steps inside `regrad`.

  Then about 8–10 GB and ≈ 2.5–5 h per epoch. Report wall time in the gate.

**S2. Two late writers per bin can break the write bound (F7).**
- The proof that the write's eigenvalues lie in [1 − g, 1] needs Σ_j ω_{t,j,p} ≤ g. That holds only if exactly one moment closes bin h per step.
- Under jitter, two moments close in one step. Their late weights then sum to 2gπ^L, and with ρ adding gπ^R the total can exceed g.
- *Repair:* divide the late share among the closing moments, ω_late = g·π^L/n_closing(t, h). This is a where-list detail; the bound is restored exactly.

**Minor.**
1. **History codes are detached from E_in.** The `history` handle returns processed frames of earlier chunks. φ gets gradient through `regrad`, but E_in gets none from old episodes. *Repair:* state it, or let `regrad` re-run E_in on raw history frames (cost ≈ 1.3 × φ's).
2. **F1:** state the gap law (EB6's [10, 600] s or F1's); it is cited only as "EB6's sampled range".
3. **Line (2)'s comma:** underbrace M̄.

**Live parity.**
- Values, late-write and replay targets and ε use 65 live channels through `lived`.
- The ring stores pointers into her recorded live stream.
- Live cost is ≈ 15 M multiply-adds per frame and ≈ 10 MB of ring per hour lived.
- **Passes**, subject to F3 and F4.

**Fits the harness v2 fairly?** Yes. H1 is the read o^● itself (in target coordinates). H3 is used fully. H4: bins to 60 s. H5: L = 600 for the candidate and arms, with the 1,208-step two-boundary run paired. H6: gap substeps n ∈ {0, 1, 8, 32}, given in u. It is the entrant that most needs the H3 handles, and it states their leak test.

**Verdict: in.** Serious 2, minor 3. Implementable directly after S1 (a gradient budget for re-encoding) and S2 (late share split). It is still the costliest entrant, but cheaper than EB2 was, and its arm A1′ runs at 0.3–0.7 h per epoch.

---

### EC3: the two-seat SSM that anticipates

**Count and length.** Three lines (e, z, W). Every where-clause is a projection through a named primitive. **Against EB5: about 26 % longer** (391 against 309 symbols by the designer's count), or about 22 % without the ρ-term. All of the growth is what the three EB critics asked for (separate gain, delayed keys, true floor, J-B arm). It is honest, and it is the one EC design that grew.

**Strongest form.**
- The cheapest sequential entrant: 2.5 M multiply-adds per pair-step, ≈ 0.45–0.9 h per epoch at B = 256.
- Alignment is now right (CCEB1 S2): W anticipates surprises G has not yet had to guess.
- The separate, state-set gain makes slow rows learn within a session.
- W is never materialised as K: three rank-one blocks per seat.
- Checkpointing every 50 steps (≈ 4 GB at B = 256).
- The scannable arm is exactly GLA with value-row decay, delayed keys and a separate gain, trained chunkwise, so the price of state-set gates is measured against an existing kernel.
- Every delay (≤ 2 s) lies inside the chunk, so W_k, W_Γ and W_η get gradient from every write. That is the best gradient path of the sequential designs.

**Objections, each with a repair.**

**S1. The main arm (ρ = 0) integrates in open loop until Q has learned its sign.**
- With ρ = 0, line (3) writes ηmVkᵀ and never subtracts W's own recall. W stops only when the closed loop W → Q → z → G → e has driven the lagged surprise to zero (§2's integrator argument).
- At initialisation Q is random (0.1/√R), so the loop's sign is random. Early in training G is biased per channel and slot.
- The Student-t weight keeps |e| ≤ (ν + 1)/(2√ν), about 1.25 at ν = 4, so W cannot blow up numerically. But with η ≈ 0.02, retention floors of 1/day, 1/h or 1/10 min (as sampled) and a concentrated key, an entry can drift by up to about 15 per 600-step chunk and about 450 per 30-minute chained session.
- Q W k then dominates the drive, and z is pinned near the drive. LN(z) hides the size from the read, but its Jacobian scales as 1/‖z‖, so gradient to everything upstream shrinks. Training can stall on long streams without any NaN appearing.
- The J-B arm (ρ = 1) does not have this problem: its W stays in the convex hull of lived values.
- *Repair (no new line):*
  - make ρ a learned scalar per row group in [0, 1], initialised at 1, so the run starts as the self-bounded J-B arm and moves toward the surprise-valued arm only if that lowers the loss. The two arms become the two ends of one trained quantity, and the pre-registered comparison reads the learned ρ;
  - in training, sample ε_W from {1/min, 1/10 min, 1/h} rather than allowing 1/day;
  - add ‖W‖ against stream length to the gate, under EB6's 10× rule.

**Minor.**
1. **Gradient through the values.** V is a box mean of e, which depends on G and z. The common loss can therefore reach G through W's writes, for example by inflating ŝ to shrink writes. L_next anchors G, but the two pull against each other. *Repair:* stop-gradient on V by default (values as data, as EB3's Y), with the attached form as an arm.
2. **Scheduled-sampling source.** I proposed the other seat's G mean as the source (CCEB2 EB5-S1). Two refinements:
   - sample only her person, because replacing his observed features has no live analogue (live, he is always observed);
   - live, her acts come from her renderer driven by the harness decoder, not from his seat's G. The G mean is an approximation of that source. Say so, or use D_θ's 0.1-s mean on sampled steps (D_θ then enters the loop only on those steps).
3. **F1:** the gap range [10, 600] s should become the harness's single law.

**Live parity.**
- e, V and the J-B values use only the 68 live channels.
- q holds `vad_live` and `stt_word_emits` of both people. E_in carries Mimi and live text, which are not replaced by scheduled sampling (stated).
- **Passes**, subject to F3 and F4.

**Fits the harness v2 fairly?** Yes. H1 path from LN(z^her). W is silent, and a non-silent arm measures the price. No history handle is needed. The 3,000-step run is paired (H5). Gap substeps are sampled.

**Verdict: in.** Serious 1, minor 3. Implementable directly. S1 is a training-stability fix that keeps the line.

---

### EC4: a two-seat neural Hawkes process over learned, unnamed units

**Count and length.** Three assignments (flow, fast jump, target jump), with h, λ, u and the gates as projections. Λ̂ is a three-point Gauss–Legendre quadrature of the read. It is a function outside the named primitives, so under Rule 1 it is either a fourth equation or the definite integral of a primitive. The file offers `compensator_input = off` (exactly Mei–Eisner with a slow target, three lines).
- *Minor:* run the first comparison with Λ̂ off and keep it as the arm. Then the count is three without argument.

**Against EB5 (the shortest EB design covering a fixed-size two-seat vector state): about 5 % shorter.**

**Strongest form.**
- A state that writes only when something changes, flows in closed form between events (exact over any gap, with no solver), and carries a trained density over when each person's units change next, at native resolution.
- The smallest live state of any candidate: ≈ 1.9 k numbers for both seats.
- Rate invariance is exact for reading, because the state does not depend on the read ticks.
- The file says plainly what an event-time state cannot carry, and it builds exactly the comparison that separates the effects:
  - A0, the same operation on the 100-ms grid (the nesting baseline);
  - A1, grid plus native events;
  - A7, the point-process head on the GRU and on EB3.
- **Live computability of the events, the question I was asked:** yes.
  - The 10-ms voice hops are engine/boundary/voice.frames, the live code itself (README; spec).
  - Video frames carry their own timestamps from live MediaPipe.
  - Kyutai emissions are known at 0.08 (i + 1) s.
  - Live-rebuilt utterances are EB6's.
  - The units are a frozen causal Conv1d plus a nearest prototype: tens of thousands of operations per second on the Mac.
  - The leak test is extended to the event table.

  Two caveats follow (S1, S2).

**Objections, each with a repair.**

**S1. Face units depend on the camera's frame rate.**
- The face tokenizer's kernel spans 3 video frames, and its unit-change rate is fitted to Seamless video at 30.000 or 29.97 fps (spec M12). Training never sees another rate.
- A Mac camera can deliver 60 fps, or drop to 15–24 fps in low light. Then the kernel's time span, the unit-change rate and the per-event content all shift, and the face intensities and jumps run on an event stream they were not trained on.
- Her rendered face (F3) is noise-free and at the render rate, so its unit statistics differ again.
- "Exact rate invariance" in §4 is invariance to the harness's read ticks, not to the sensor rate.
- *Repair (tokenizer and recipe only):*
  - resample face samples by timestamp to a fixed 30-Hz grid before the conv, live and in training;
  - train with video-frame dropout (drop 0–50 % of frames per stream, sampled) and report L_pp and L_pred at 15, 24 and 30 fps;
  - route her rendered face through the same resampler.

  Voice hops are fixed at 10 ms by the engine's own code, so voice needs nothing.

**S2. Simultaneous events have no order, and jumps do not commute.**
- Voice hops fall on a 10-ms grid, Kyutai emissions on an 80-ms grid, and video frames on about 33 ms. Coincident timestamps are frequent, but the forward pass processes events strictly in sequence and says nothing about ties.
- In training the order is whatever the sort gives. Live, sensor threads deliver in arrival order, so the state is not reproducible.
- Separately, events beyond E_cap per chunk (the 99.9th percentile) must not be dropped.
- *Repair:*
  - merge events whose times agree within 1 ms into one event with a multi-hot mark (sum of embeddings, sum of contents per modality), scored as independent marks at that time;
  - deliver live events through a 10-ms reorder buffer;
  - split any chunk that overflows E_cap, and never drop events.

**Minor.**
1. **Λ̂ and the count** (above). Λ̂ off for the first comparison.
2. **Fairness of inputs.** Grid entrants see decimated, aggregated inputs; EC4 sees every native event, and it does not read Mimi codes. A1 against A0 is the fair comparison of event timing. A7 is the fair comparison of the objective. Both are pre-registered, which is right. Book EC4's result against A1, not against the GRU alone.
3. **Cost depends on a number not yet known.** At about 15 events per second for the dyad, EC4 takes about 2.2× the sequential steps of a grid entrant at the same B (8.5·10⁵ against 3.9·10⁵ per epoch), so 0.7–1.9 h per epoch. Stage 0 must measure unit rates before any budget is booked. If voice units flicker (risk 1), the cost grows 5–10×.

**Live parity.**
- Every event comes from a live stream.
- Offline speech and onsets are harness targets, and loss-only marks are off by default.
- **Passes after S1**, subject to F3.

**Fits the harness v2 fairly?** Mostly.
- The harness needs a second, event-table iterator aligned with its chunks in seconds. Frame-rate dropout does not apply to EC4's inputs.
- Gaps are censored intervals: the compensator excludes them and the flow crosses them in one step, which is the cleanest gap handling of the round.
- H1 is used: r = h_her(t) to a linear skip.
- *Repair:* the event iterator is a harness module, specified once, so that A1 and A7 use the same one.

**Verdict: in.** Serious 2, minor 3. Implementable, but it needs the largest new pipeline of the round: a stage-0 tokenizer, a 30-GB native event table and an event iterator. About 3 GPU-hours of stage 0 come before the gate.

---

### EC5: two towers over a window of both streams, with a compressive memory beneath them

**Count and length.** Three lines (read, memory, clock). A is a named sub-expression. Line (3) is a scalar linear recurrence per stream and head (a cumulative sum), written out so that the absence clock is visible.
- **Against EB2 in its masked-attention form** (the shortest EB design covering the same ground): about the same length.
- **Against EB3:** shorter (no delayed-key matrix, no yield).

The count is honest.

**Strongest form.**
- **The most directly implementable design of the search.** Every operation is an existing kernel:
  - sliding-window attention with an additive score bias (FlexAttention, or the Forgetting Transformer's kernel);
  - a GLA chunk kernel on the W-delayed stream with a value column of ones for the normaliser.
- It is parallel over time. Its gates read tokens, never the state. So it is the only entrant that can train on **whole chained sessions** at linear cost, which answers F5 better than any truncation.
- ≈ 0.5–1 h per epoch at B = 128 and about 1.5–3 GB of activations.
- **The whole-session Transformer is exactly EC5 at W = ∞, and normalised GLA is exactly EC5 at W = 0.** One code therefore gives the upper envelope, the fixed-state envelope and the bounded-state design, at equal parameters. The harness can drop its separate whole-session Transformer path.

**Live parity of the Mimi-code target, the question I was asked.**
- **As a target, yes.** Codebook-0 codes of both people are stored from the Kyutai STT pass (spec: "the live recogniser's encoder computes exactly these codes"). A training target need not be computed live; it must only be the same stream the live system would see, and it is.
- *Minor:*
  - the session cache stores one code frame per 100-ms frame (the last complete one), so at 12.5 Hz one code frame in five never appears in the cache;
  - "the next complete codebook-0 frame" must therefore be defined either as the cache's code at frame t + 1, or by storing native 12.5-Hz codes.
- **As an input**, his codes are live, from the recogniser's encoder. Hers need Mimi run on her TTS audio (F3), and M7's runtime parity is unmeasured. This applies to every design, because E_in carries Mimi for both people. EC5 leans on it more, because L_code targets her codes too.

**Objections, each with a repair.**

**S1. The memory's mass leaves the training range as she lives.**
- Line (2) adds a rank-one term at every eviction, and the value column of ones accumulates in the normaliser row.
- With a clock rate r, the stationary mass is about 1/(1 − e^{−r δt}) entries' worth. For the slowest head at its initial 10 h, that is ≈ 3.6·10⁵ entries' worth live. A 30-minute training stream reaches at most ≈ 1.8·10⁴.
- So over months, the window/memory balance of every read and the normaliser of every head move outside anything training saw. It is bounded, but out of distribution: a chained-session stability problem, not a NaN problem. The file names it as risk 3, with the delta write as an arm.
- *Repair (no new line):*
  - make `memory_write = delta` the default (Infini-attention's "linear + delta"). It keeps M in the convex hull of written values, and it is chunk-parallel with the existing gated delta-rule kernels;
  - keep the additive write as the arm;
  - log memory read share against stream length in the gate, and in evaluation on the longest eval chains.

  If the additive write is kept, the training floor on the slowest clock (`rate_bounds`) must be set so that the stationary mass is reached within a training stream. Live, it remains the operator's.

**Minor.**
1. **Numerics of the joint normaliser.** A is unnormalised. Combine the window's normalised output and its log-sum-exp with the memory term as o = (o_w + e^{ω − LSE} M φ_v)/(1 + e^{ω − LSE} M φ_1), in fp32. This is standard, but it must be written, because flash kernels return normalised outputs.
2. **Gap-straddling chunks.** "Half of the 600-step chunks are placed to straddle a gap" is not possible with carried state. Use random first-chunk offsets (CCEB2 EB3-m4), or the `whole_session` arm, which straddles every gap.
3. **F2.** L_code and L_ker are extra supervision. The `code_target` off arm against the GRU is pre-registered, which is right. Report it in the headline table, not only in the ablations.
4. **Code-target definition** in the cache (above).

**Fits the harness v2 fairly?** Yes, and it is the fairest to its strongest baseline, because that baseline is itself.
- H1 skip from LN(h^∘).
- Interaction-end cuts are inside π.
- Gap ticks carry π = w = 0.
- Lags and boxes are in seconds. W in steps spans 30–90 s under decimation (stated).

**Verdict: in.** Serious 1, minor 4. Implementable now, with existing kernels.

---

### EC6: the certainty-weighted map

**Count and length.** Three assignments (M, Λ, read). Line (1) carries Λ̄ and M̄ after a comma. They are substituted sub-expressions, and Λ̄ is reused in (2), as EB3's U was. *Minor:* underbrace them, as EC1 does. The 2 × 2 solve per row is closed form (det ≥ 1). **Against EB3 (and EB1): not longer.** Line (1) is about EB3's length, and lines (2) and (3) are shorter.

**Strongest form.**
- Λ replaces EB3's elastic part at exactly the same state size, so the comparison "size decides" against "certainty decides" runs at equal state.
- Gated DeltaNet is nested exactly when Λ is frozen. That is the decisive baseline, in the same code.
- The forgetting step is exact in Δt and composes, so a gap is one step (harness v2).
- Two seats are solved jointly, with no seat softmax. π = 0 removes a seat exactly.
- Λ ≥ min(Λ₀, ·) > 0, so every reciprocal is safe.
- The read's spread comes from the state and is scored by a proper likelihood. The write gain is therefore trained to be calibrated, which is something EC1 cannot claim.
- The pseudo-code is shape-consistent. I traced the [B, H, 2, K] delayed keys through the 2 × 2 terms, the determinant, the two write coefficients and the squared-key certainty update.

**Objections, each with a repair.**

**S1. The gain winds down within a chained session, and the gate cannot see it.**
- Λ grows by about π k² per frame on every touched entry, and falls only by forgetting.
- Slot forgetting is initialised log-spaced over [1/2 s, 1/1 h], with ω ≈ 1. A slot near the slow end, touched on most frames, reaches Λ ≈ 10³–10⁴ Λ₀ within ten minutes. Its gain is then 10⁻³–10⁻⁴, so the map stops learning in exactly the slots that are used most, and the state spread there collapses.
- The forgetting rates that would prevent this get gradient only within the 60-s truncation (F5), where the effect is small.
- So the 2-GPU-hour gate on single interactions and 60-s chunks can pass with a map that is effectively frozen on long streams. The file names the frozen-map risk only for months (§4.6, `certainty_bounds`).
- *Repair (no new line):*
  - initialise the slot lifetimes shorter (1–60 s) and let training lengthen them;
  - sample the minimum forgetting rate of `certainty_bounds` in training ({0, 1/h, 1/10 min}) and give it as an input, so the trained operation has seen it;
  - make the gate's "alive" condition include the median gain on touched entries, which must stay above 1/100 over the longest chained stream, beside the coverage condition the file already has.

**Minor.**
1. **Phase 1 trains a different operation.** In the information form, the encoder reads the state only at a chunk's first frame. That is the chunk-form objection to EB1 (CCEB2 EB1-S3). *Repair:* use phase 1 only as a warm start, and report the shift. The comparison uses phases 2–3 (the exact sequential step) for EC6 and for its nesting baseline alike.
2. **F2.** The state-read likelihood (α_s) is extra supervision. The nesting baseline (Λ frozen) must carry it too, which it can: σ² = λ_c⁻¹‖k‖² + v. Say so in the baseline table.
3. **F1.** "EB6 v2's wide range" should be stated as the single harness law.

**Live parity.**
- y and m come from `lived`, with live channels only.
- x holds E_in codes and κ (live), plus the normalised bin-0 innovation.
- **Passes**, subject to F3 and F4.

**Fits the harness v2 fairly?** Yes. H1 reads [μ; log σ²]; H3 is used; H4 gives 60 s; H5 has equal truncation with the frozen-Λ baseline. Cost ≈ 2–3 h per epoch at B = 64, after EB6's 1.0·10⁸ processed steps (the file's 3–4 h counts frames before dropout). Memory ≈ 7.5 GB at a checkpoint every 25 steps (my arithmetic agrees with the file).

**Verdict: in.** Serious 1, minor 3. Implementable directly, and it shares EC1's code (F8).

---

## 2. Summary table

| Design | Equations | Against its EB reference | Serious / minor | Verdict (trainability) | h per epoch (estimate) | Peak GPU memory (estimate) |
|---|---|---|---|---|---|---|
| EC1 map family | 3 | EB3: state lines −9 %, all +5 % (the written-out head) | 2 / 3 | in; most implementable map | 2.2–4.3 at B 64 (1.5–3 with F8's layout) | 11–12 GB at B 64; B 128 at the edge |
| EC2 store and map joined | 3 | EB4: same count, −7 % (or +6 %) by symbols, longer where-list | 2 / 3 | in; costliest | 3.5–7 as written; 2.5–5 after S1 | 15–18 GB as written; 8–10 after S1 |
| EC3 two-seat SSM, anticipating | 3 | EB5: **+26 %** | 1 / 3 | in; cheapest sequential | 0.45–0.9 at B 256 | ≈ 4 GB |
| EC4 two-seat neural Hawkes | 3 (Λ̂ off) | EB5: −5 % | 2 / 3 | in; largest new pipeline | 0.7–1.9 at B 256 (+3 GPU-h stage 0) | < 1 GB after checkpointing |
| EC5 two towers + compressive memory | 3 | EB2 (attention form): ≈ equal; EB3: shorter | 1 / 4 | in; most directly implementable; parallel | 0.5–1 at B 128 | 1.5–3 GB |
| EC6 certainty-weighted map | 3 | EB3/EB1: not longer | 1 / 3 | in; shares EC1's code | 2–3 at B 64 | ≈ 7.5 GB |

**None is out.** Every objection has a repair that keeps the design at three equations, learned and unnamed. The only design that got longer is EC3, and all of its growth was asked for.

---

## 3. One most promising, one boldest

- **Most promising: EC1**, taken with F8, so that EC6's certainty is a second-state flag of the same code base.
  - It is three lines and, in substance, no longer than EB3.
  - Every EB objection is closed and traced.
  - Every input and write target is live.
  - Memory and time fit a 24-GB card at B = 64.
  - One implementation answers, by flags and at equal state, the round's central question: what decides what lasts? Size (yield S), certainty (Λ, EC6) and time (Gated DeltaNet). EB1 is its one-bin arm.
  - EC5 is the design most likely to train cleanly. But its answer to "what lasts" is the clock alone, and what it settles is the price of a bounded state. That makes it the strongest entrant to train *beside* the map family, not the most promising operation.
- **Boldest: EC4.** It changes the clock of the state itself: writes only at learned unit changes, closed-form flow over any stillness or absence, and a trained density over when each person acts next, at 10–33-ms native resolution. It also has the most to build (tokenizer, event table, event iterator, a sensor-rate repair). Its A0/A1/A7 arms make it a fair test, whichever way the test comes out.

---

## 4. Joins and nestings (each at most three equations)

- **EB1 ⊂ EC1** (n_H = 1, self rows). **Gated DeltaNet ⊂ EC1** (τ = 0, or τ = ∞ with r_ζ = 0). **Gated DeltaNet ⊂ EC6** (Λ frozen). So EC1 and EC6 meet at Gated DeltaNet. Under F8 they are one code with the second state ∈ {S, Λ, none}. A join that keeps both S and Λ is four assignments, so it is not proposed (EC6 §11 agrees).
- **EC2's arm A2 ≈ EC1** with EB3's bins, and **EC2 with π^R = 0 and N_ring = W is a one-layer EC5 window over EC1's map.**
  - Line (1): masked softmax over the last W moments ∪ the map's columns.
  - Lines (2)–(3): EC1's map and yield.

  This is three lines. It is the join of EC5's exact window with a yield-bearing memory, which EC5 §4 left open because a clip on its memory would be a fourth line. Here the clock moves into the ZOH rates, so it costs no line. I propose it as EC2's replay-off arm (FIFO window W = 300, no learned standing), not as a new design.
- **EC3's J-B arm (ρ = 1) = EC1's line (1) without the yield, with three bins and a separate gain, as the silent drive of an SSM.** My S1 repair (ρ learned from 1) makes the main arm and J-B one trained quantity.
- **EC4's J-E = EC1 with m = 0 on every step that carries no unit event** (writes only at events; the exact decay already crosses the stillness). It is a flag in EC1's code once the event table exists: an arm, not a design.
- **EC5 at W = ∞ = the whole-session Transformer** (two towers); **EC5 at W = 0 = normalised GLA. EC2's A1′ ≈ EC5 with one layer, memory off, W = N, and lag heads equal to the bins.** One kernel serves both.
- **EC4's point-process head can be added to any entrant** (its A7). It is a harness module, not part of an operation.

---

## 5. For training on the home desktop (proposed, not decided)

**Picks (2–3, from EB and EC together):**

1. **The map code base (F8): EC1 with EC6 as its second-state flag.** Arms: EC1 (yield), EC6 (certainty), GDN (Λ frozen, which equals τ = 0), and the EB1 arm (n_H = 1). It is EB3's lineage at its most mature, with the EB pick carried forward.
2. **EC5**, with N-window, N-GLA and N-full (which replaces EB6's separate whole-session Transformer) and its `whole_session` arm. It is the cheapest per epoch, it is parallel, and it measures the price of a bounded state on the same code.
3. **EC2**, with A1′ (EB2's claim, at attention cost), A2 (shared with pick 1) and A5 (content-free replay). It is EB4's lineage, the only design that holds single moments exactly, after S1's gradient budget.

**Second wave** (gate scale only, unless the first wave leaves budget): EC3 (after S1; 0.45–0.9 h per epoch), and EC4 (stage 0 plus A0, A1 and EC4 at gate scale). EB2 is superseded by EC2's A1′ and by EC5.

**GPU-hour budget** (one 24-GB GPU; estimates from the per-epoch rows above):

| Phase | What | GPU-hours |
|---|---|---|
| 0 | cache, live-rebuilt text, leak tests (EB6), plus the parity checks F3 and F4 on the Mac (no GPU) | ~2 |
| 1 Gate | ~15 entrants × 2 learning rates, capped at 2 h each: EC1, EC6, GDN, EB1 arm; EC2, A1′; EC5, N-window, N-GLA, N-full; GRU (2 seeds), Mamba-2, Gated DeltaNet, Transformer-XL | ~28–32 |
| 2 Full runs, 1 seed, 1 epoch | EC1 2–3, EC6 2–3, GDN 2, EB1 arm 0.7, EC2 3–5, A1′ 0.5, EC5 1, N-window 0.7, N-GLA 0.5, N-full 1.5, baselines ~2.5 | ~17–21 |
| 3 Seeds (2 more) | the two best candidates, their nesting baselines, the GRU and the best general baseline | ~14–22 |
| 4 Paired long runs (H5) | EC1 at L = 1,200 with its EB1 arm and the GRU; EC5 `whole_session` with N-full | ~7–9 |
| 5 Evaluation | EB6 §6.1, plus calibration (EC6), memory share against stream length (EC5), event-rate reports | ~5 |
| **Total, first wave** | | **≈ 75–90 GPU-hours (about 3½–4 days)** |
| Second wave | EC3 gate and full run with its scannable arm (~5); EC4 stage 0 plus gate for A0, A1 and EC4 (~10) | ~15 |

This fits within EB6's 80–120-hour envelope. Every harness change it assumes (F1, F2, F7, F8, the event iterator) changes code, not equations.

---

## 6. Slots for round ED (deepening)

**If ED starts before 2026-12-23 03:00 KST: 6 designers, 3 critics.**

| Slot | Kind | Task |
|---|---|---|
| ED1 | deepen EC1 + EC6 | **The map code base, written once (F8).** One row layout (7 bins to 60 s, 65 live channels plus the live speech row); one ring sized in seconds, with up to two closings per bin (F7); second state ∈ {yield S, certainty Λ, none}; every nesting exact; one recipe at B = 64 with memory stated; EC6's S1 (gain wind-down: initialisation, sampled `certainty_bounds`, gate condition) and EC1's S1/S2 applied |
| ED2 | deepen EC2 | **Store and map at a budget.** The `regrad` gradient budget (top 16 plus writers) with memory and time per epoch; the late-share split (F7); the replay-off arm as "EC5's window over the map" (§4); what A1′ and EC5's N-window share in code |
| ED3 | deepen EC5 | **The bounded two-tower state for months.** Delta write by default and its normaliser; memory share against lived time; the Mimi target defined on the cache; her stream's live sources (F3); `whole_session` training as the slow-rate answer (F5) |
| ED4 | deepen EC3 | **The anticipating SSM made self-bounded.** ρ learned from 1 (J-B to surprise-valued); stop-gradient on values; the scheduled-sampling source from her renderer path, her person only; the long-bin arm's ring |
| ED5 | deepen EC4 | **Events that survive the sensor.** Timestamp-resampled units and frame-dropout training; merged simultaneous events; J-E as an arm of ED1's code and J-M (a lived map as the target) written in three lines, or shown not to fit |
| ED6 | specification | **Harness v3.** One gap law (F1); extra-term fairness (F2); her-side live sources and the bleed check (F3, F4); the native-event iterator; EC5 N-full in place of the separate whole-session Transformer; the per-design throughput table; the first-wave budget of §5 |

**If ED starts after 2026-12-23 03:00 KST: 2 designers, 1 critic.**

| Slot | Kind | Task |
|---|---|---|
| ED1 | deepen EC1 + EC6 (+ the EC2 map half) | **The map code base, written once.** As ED1 above. Also EC2's replay and episodic read as one further flag, with S1's gradient budget, and the harness v3 items written into its recipe (F1, F2, F7) |
| ED2 | deepen EC5 | **The bounded two-tower state for months.** As ED3 above, with EC2's store question answered as its N-window and ring arm, and EC4's point-process head as an optional harness module |

The single critic should cover mathematics, trainability and the principles checklist together. The trainability items to carry are F1–F8 and the budget table of §5.

---

Nothing was trained or run, no data was opened, no switch is decided, and no fixed text for Claude is proposed.
