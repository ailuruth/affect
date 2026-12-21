# Critic CCEA2, round EA: trainability and implementability

Critic CCEA2, 2026-12-21. Angle: shapes and parameter counts, gradient flow, stability over long sequences and chained sessions, parallelism and training cost, cost per frame live, whether every input and target can be computed from the loader, whether each file can be implemented as written, and whether baselines and ablations are fair.

Read: 00-brief.md; the last section of problem-core-operation.md; brief.md (Principles); X1–X3; EA1, EA2, EA3; training/data/README.md, loader.py, words.py, mimi.py (the `dequantize` signature only); research/data-prep/seamless-spec.md. No data was opened. No training or simulation was run. Two private algebra checks in /tmp/claude-0/CCEA2/ are not evidence: the identity in EA3 S1 below, and the steady-state gain in EA1 S1.

Every parameter table was recounted. **All three totals are correct** (EA1 1,744,016; EA2 ≈ 0.729 M; EA3 582,304). The shape errors are elsewhere and are listed per candidate.

---

## 0. Facts from the loader and the data docs that bind all three

These come from code and docs. Each candidate's objections below cite them by number.

- **F1. Interactions are short.** Mean duration is 160–282 s by vendor and label (seamless-spec §1.4), so about 2,000 frames.
  - `Windows` yields `range(0, N − L + 1, H)`. With `window_s = hop_s = 60`, it drops each interaction's trailing partial window (about 30 s on average, roughly 15 % of frames) and every interaction shorter than 60 s.
  - Anything longer than one interaction must chain the interactions of a session.
- **F2. Horizon targets fall past the window end.** A `Windows` sample has no frames after its end. The last 5 s (EA1, EA3) or 4 s (EA2) of every window therefore have no targets, and contrast negatives shifted by up to ±60 s (EA1) or 30–120 s (EA3) fall outside the window.
- **F3. Chaining sessions is not possible with `Windows`.**
  - The interactions of one session are spread across pods' shards (pod k takes interactions k, k+n, …), and shards are visited in shuffled order.
  - Interactions have no order within a session: "No dates and no interaction order within a session" (spec §1.3).
  - The window `meta` has no `session` field. It can be recovered from `file_ids` (`V<vendor>_S<session>_…`).
  - **Shared repair:** a one-off *session cache*. Decode every interaction once with `loader.interaction()`, keep the 100-ms arrays in float16, store `text_last` once per segment with an index (not per frame), and group by (vendor, session). That is about 110 values per person per frame, roughly 16 MB per dyad-hour, or about 65 GB for 4,016 dyad-hours. Train from a stream iterator over that cache: concatenate a session's interactions in a random order each epoch, carry state, give a gap step between them, and take targets from the stream, not from a window. The cache and iterator are about 60 lines. No candidate wrote them, and EA2 and EA3 need them as written.
- **F4. NaN.** `voice` is NaN where f0 is unvoiced, and every voice column is NaN where a frame has no audio hops. `m ⊙ o` with o = NaN gives NaN. Replace NaN with 0 before masking.
- **F5. Live parity of inputs.**
  - These streams come from the offline released VAD and the forced-aligned transcript: `speech`, `vad`, `word_onsets`, `who`, `floor`, and `text_last` (released segments, embedded at the segment's end).
  - Live, words arrive about 0.5 s later from the recogniser (`stt_word_emits`; loader docstring), and VAD is the live one (`voice[:, 3]`, `vad_live`).
  - These streams are fine as **targets**. As **inputs** they leak a little future and will not match live.
  - Shared repair: inputs use only live-parity streams (`vad_live`, `stt_word_emits`, `mimi`, and a text embedding delayed by a configured lag of at least 1 s, or computed from `stt_words`). Targets may use the offline streams.
- **F6. Absent faces read as zero.** `face_bs` and `head_*` are 0 where no face is present, and `face_present` is a fraction. Z-scoring statistics must be computed over present frames only, or the zeros bias the means.
- **F7. Training is bound by sequential steps, not by FLOPs.**
  - The train split is about 62,474 interactions, roughly 3,900 dyad-hours or about 1.4·10⁸ frames.
  - None of the three is a parallel scan. An epoch is therefore 1.4·10⁸ / (number of streams) sequential steps: about 2.2 M steps with 64 streams, about 0.55 M with 256.
  - At roughly 3–10 ms per fused forward-and-backward step, that is 0.5–6 h per epoch for EA1 and EA3. Recommend 256 streams wherever memory allows.
- **F8. Frame rate.** All training is at δt = 0.1 s except gap steps. Claims that the same weights run at any live frame rate are untrained unless frames are dropped at random during training (δt ∈ {0.1, 0.2, 0.3} s). This is a cheap augmentation, and I recommend it for all three.

---

## EA1: the two-seat innovation SSM with a hysteretic bank

### Equation count

**Three. It passes.**
- Line (1) carries two expressions: the read-out [μ̂, ŝ] = D_θ(h) and the innovation e. D_θ is a stated MLP, so the read-out is a projection, in the way Q = XW_Q is in attention.
- λ and Δ in (2) and v in (3) are each one linear map through a named primitive.
- Nothing else is computed.
- The S1 repair below makes line (2) shorter.

### Strongest form

- A small, fixed-size, constant-cost state that moves only by surprise about the other person.
- That surprise is bounded by tanh, and the bound is what actually makes the whole closed loop bounded-input bounded-output.
- It is weight-tied across two seats, so one forward pass over a Seamless pair trains both.
- It has a hidden part that sets the poles, and a play-operator memory.
- Its scannable ablation (Δ and λ from the input only) is a clean Mamba-like control. Of the three, it is the easiest to compare with existing SSMs.

### Serious objections (3)

**S1. The zero-order-hold input gain makes slow modes huge, and the coupled pair can expand.**
- The steady-state gain of a mode under eq. 2 is 1/|λ|. At initialisation that is up to 3,600 for the 1-h modes (checked privately), and up to 10⁵ at the floor ε = 10⁻⁵ s⁻¹.
- h is fed to D_θ unnormalised.
- The cross-seat block [[a, φC], [φC, a]] with φ = (a − 1)/λ ≈ Δ contracts only if ‖C‖ < |λ|, which means ‖C‖ ≪ 10⁻⁴ for the slow modes. The file's repair (spectral normalisation with a ceiling) does not reach that.
- Repair, one line and shorter: use a normalised gain, z ← a⊙z + (1 − |a|)⊙(B[u; e] + C z^{s̄}), as LRU and EA2 do, with ‖C‖₂ ≤ c_C < 1. The pair then contracts, |a| + (1 − |a|)c_C < 1, at every timescale. Add LayerNorm on h before D_θ.

**S2. Training never sees more than one interaction (F1).**
- State is zeroed at each interaction's start, and interactions last 3–5 min.
- The 1-h modes, ten-minute timescales and "the largest excursion two hours ago" receive no gradient.
- The bank ablation's prediction ("loses most … late in conversations") can be tested only inside about 3 min.
- Repair: train on session streams (F3) with a random order and a learned scalar δt_gap, as EA2 does, carrying z and p across the roughly 9 interactions of a session. No equation changes.

**S3. The bank learns almost nothing as specified.**
- Inside the band, p's dependence on v and r is zero except through creep, δt·κ = 10⁻⁴ per frame. W_p and r̃ get gradient only on frames where the bank sits at a bound.
- With r initialised up to 2 SD of v, most coordinates rarely reach a bound early.
- W_ρ = 0 at init and ∂L/∂W_ρ ∝ p ≈ 0 until p moves, so the poles barely learn to depend on the bank.
- The file's own repair misdescribes clip: clip passes gradient 1 to its argument inside the band; it is the **bounds** that get 0. A 0.05 straight-through slope on the bounds is a biased estimator with no stated target.
- Repair, one line: a smooth play operator, p = v + r⊙tanh((p_c − v) ⊘ r). Far inside the band it holds (tanh(x) ≈ x gives p ≈ p_c). Near the bound it saturates smoothly, and v and r get nonzero gradient everywhere. Also initialise r between 0.05 and 0.5 SD so that bound contacts are common early.

### Minor objections (8)

1. **NaN.** The pseudo-code computes `M*O` before any NaN handling, so voice NaNs propagate (F4). Repair: `nan_to_num` first.
2. **Bernoulli rows.** For speech and word onset, μ̂ is a logit, but e computes (o − logit)·e^{−ŝ}. Repair: for those two rows use o − σ(μ̂) and no whitening. A row mask inside eq. 1 does this without a new line.
3. **Targets and negatives fall outside the window (F2).** Repair: the stream iterator; draw shifts of ±5–30 s inside the stream.
4. **Live parity (F5).** `speech`, `word_onsets` and `text_last` enter u and e. Repair as in F5.
5. **Complex dtype.** torch.compile and Triton support complex numbers poorly. Repair: the same math as real 2×2 rotation blocks on (Re, Im). Also use `expm1` if the ZOH form is kept (fp32 cancellation for |Δλ| ≈ 10⁻⁶).
6. **Scheduled sampling across seats.** When A's input is replaced by A's prediction in seat A, the file does not say whether seat B's evidence about A uses the real or the sampled A. Repair: use the same sampled A in both seats within a sequence, and state it.
7. **Cost.** D_θ (1.12 M parameters, 65 % of the model) sits inside the recurrent loop only to make the next-frame guess that e needs. Repair: compute e from a linear head of h, and keep D_θ outside the loop for the multi-horizon loss. This cuts the per-step latency about three times (F7) without changing the equations.
8. **Fairness of baselines.** Give every baseline the same D_θ head, the same inputs and the same carried context (GRU and Mamba with state carried; a Transformer with a memory of the previous chunk, or a full-session cache). Otherwise the head, not the memory operation, is what gets compared. Add frame-rate augmentation (F8).

**Implementable directly?** Yes, after S1, S3 and F3. The pseudo-code is 26 lines with correct shapes, apart from minor 1 and minor 2.

---

## EA2: a store of lived futures, read from both seats

### Equation count

**Three display lines, with one hidden function. It passes after a repair.**
- The birth gate reads sg(ε_τ), the per-person prediction loss incurred for frame τ. That is the objective's NLL formula computed inside the forward pass: a function, not a projection, so it is a hidden fourth equation.
- Repair: g_τ = w_g·[h^●_τ; Y_τ − μ̂_τ]. This is a linear projection of a residual the forward pass already has (μ̂ was predicted at τ, and Y_τ is known at birth). The count is then three.
- Eq. 3 is long (a top-N over a set union with a bias update), but it is one line of primitives, and attention's own KV-cache append is not counted either.

### Strongest form

- One-shot recall of *what followed* a moment, in one hop, at bounded cost.
- Stored values are recorded data, not functions of θ, so they never go stale when the weights change.
- The read is exactly softmax attention in a special case.
- It is the only candidate whose prediction can be literally a recalled branch.
- The state update (2) is already gain-normalised and stable.

### Serious objections (4; the count repair above is a fifth, rule-level one)

**S1. Learned retention gets no gradient beyond one chunk.**
- k, λ, κ and the born log-mass log σ(g) of any slot born in an earlier chunk are stored, detached tensors. So w_g, w_κ, W_k and W_λ learn only "useful within the next ≤ 60 s". The candidate's claim is recall across interactions.
- top-N eviction also gives no signal to keep a slot that would have been useful after it was dropped.
- Repair, with no equation change:
  - (a) Store each slot's birth input u_τ (386 numbers). In every chunk, recompute k, λ, κ and g from it with the current weights (the "key refresh" configuration, here used in training). The first bias component has the closed form b₁ = log σ(g) − κ·age plus the accumulated use term (kept detached), so any read at any age sends gradient to w_g and w_κ.
  - (b) Do not evict during training. A whole session is about 18,000 slots × (797 + 386) × 2 B ≈ 43 MB per stream, so about 2.7 GB for 64 streams. N_max then acts only live. Measure its cost by evaluating dev with the live N_max.

**S2. The use term runs away.**
- The update adds Σ_s r^s_{t,j} β^s_t every frame. β = W_β h is unbounded, and the log-mass component (component 1 of b) never recovers.
- With β₁ > 0, a slot that wins the read raises its own logit every frame and wins more. Over 18,000 frames, the softmax collapses onto it permanently.
- Repair, inside eq. 3: β = c·tanh(W_β h / c), and cap component 1 at 0 from above, as at birth (log-mass ≤ 0, `clamp(max=0)`). Component 2 is then bounded by c/(1 − e^{−δtρ}).

**S3. The recalled-futures mixture will not train in 730 dimensions.**
- 𝒩(Y; v_j, σ²_mem) over 730 coordinates around one stored future is almost never competitive with the parametric component. ω then goes to 0, and r gets no gradient from the mixture. The "branches kept apart" claim rests on that term.
- Stored v_j also holds coordinates that were absent at birth (face zeros, F6), which are scored as if real.
- Repair, in the loss only: factorise the mixture by block (person × horizon bin × channel group, 2 × 5 × 4 = 40 blocks), with the same r̃ in each block. Store a 10-bit presence mask with every v, and leave masked coordinates out of both W_v's sum (renormalised) and the density.

**S4. The read as written does not fit in memory.**
- The term Σ_c π λ (q − k)² materialises a [B, S, N, 32] tensor per step. With B = 64, N ≈ 2,648 and 600 steps, about 6.5·10⁹ floats (26 GB in fp32) are saved for backward, and far more with S1(b).
- Repair: expand the square into three matrix products, (π⊙q²)·λᵀ − 2(π⊙q)·(λ⊙k)ᵀ + π·(λ⊙k²)ᵀ, which never forms the 4-D tensor. Add activation checkpointing every 50 frames. This is the same equation, implemented exactly.

### Minor objections (7)

1. **Mimi inputs.** Dequantised 512-d Mimi embeddings need the Mimi model in the training loop, or a cache of about 300 GB. Repair: a learned code embedding (EA1's E_mimi, 131 k parameters), or cache the dequantised sum of 8 codebooks only.
2. **Bin means include absent frames.** The Y bin means average absent frames (F6). Repair: presence-weighted bin means, as the loader's `_bin_mean`, with bin presence as the mask.
3. **Discrete channels and redundancy.** Y treats speech, vad, word_onsets, stt_word_emits and face_present as Gaussian. That is acceptable for bin fractions, but speech and vad are nearly redundant, and face_present as a target makes the model predict tracking. Repair: drop vad and face_present from Y, and keep presence as the mask.
4. **Live parity (F5)** and **frame-rate augmentation (F8).**
5. **Pair episodes need the session cache (F3).** The random order and the learned δt_gap are right.
6. **Missing upper-bound baseline.** Add a causal Transformer with a full-session KV cache (18 k frames fits with flash attention). It is the upper bound for recall, and it tells whether learned retention earns its bias dynamics.
7. **Throughput.** Throughput is quoted as "a few hours" per epoch without a basis. Each step reads N slots in 4 seat-reads (2 seats × 2 "her" runs). Expect it to be the slowest of the three by 3–10×. Budget for it.

**Implementable directly?** Only after S1, S2 and S4. As written, it would train only one-minute recall, and could collapse or run out of memory. The 30-line pseudo-code is otherwise faithful.

---

## EA3: elastoplastic fast weights in two seats

### Equation count

**Four as written, three after a repair that is exactly equivalent. It passes.**
- Line (2) stacks two different state updates, S_t = clip(E_t) and W_t = γW + shrink(E_t), in one bracket. An LSTM written that way would also be "one line".
- E_t is a further named update in line (1).
- Exact three-line form (identity checked privately to 10⁻¹⁵ with random tensors; not evidence). Keep (S, M) as the state, with M = W₀ + W + S:
  - (1) S_t = clip(λ_t⊙S_{t−1} + U_t, −τ_t, τ_t)
  - (2) M_t = W₀ + γ_t⊙(M_{t−1} − W₀) + (λ_t − γ_t)⊙S_{t−1} + U_t
  - (3) the read, unchanged
- Here U_t = Σ_r β^r ⊙ m^r ⊙ (f^r − M_{t−1}k^r_{t−1}) k^{r⊤}_{t−1} is the delta-rule write, one product of projections, as δ already was.
- This form also states plainly that gradient reaches the split only through (λ − γ).

### Strongest form

- The cheapest candidate: about 1.2 M multiply-adds per frame and 16 k state numbers.
- A matrix (associative) state written by prediction error from both people.
- Per-entry forgetting set by the size of what was written, which no input-gated linear recurrence can express.
- It nests its decisive baseline: τ → ∞ and τ = 0 give a Gated-DeltaNet-like map, up to the order of decay and error and the W₀ offset.
- It has a pre-stated criterion for dropping its own novelty.
- Its gradient paths are healthy: when S saturates, its path through time dies, but M's path carries γ·(I − Σβkkᵀ). The delta-rule Jacobian is non-expansive with unit keys.

### Serious objections (3)

**S1. Equation count.** See above. The repair is the (S, M) form.

**S2. The contrast term rewards making the null pass worse.**
- −log σ(ℓ[𝒟̃] − ℓ[𝒟]) sends gradient into ℓ[𝒟̃] that *raises* the NLL of the shifted-partner run. The cheapest way to raise it is to over-weight the partner stream. Partner dependence, which the evaluation then measures as contingency, becomes a training target, and the contingency metric is contaminated.
- It also costs a second recurrent pass on half the batch.
- Repair: an InfoNCE on the real pass only, scoring his real next 2 s against shifted and other-session futures by a bilinear read ψᵀW_c(M_t q_t), with no second recurrence. Keep the shifted-partner run as an **evaluation** only.

**S3. Two simultaneous delta writes can reflect.**
- Both seats write in every frame. The Jacobian of M's error path is I − Σ_r β^r k^r k^{r⊤}. Each β ≤ 1, so the sum reaches 2 when the seats' keys align, and they will, since both come from one MLP of the same pair context, swapped. That gives an eigenvalue of −1: an undamped oscillation of M along that key over a 30-min session and, live, months.
- Repair, inside the β head: normalise across seats, β^r ← σ(b^r) / 2, or a per-channel softmax over the two seats times σ(b). Then ‖I − Σβkkᵀ‖ ≤ 1 with no reflection.

### Minor objections (7)

1. **The write is not scaled by Δt.** λ and γ use exp(−Δt·rate), but U_t is added once per frame. At a live 30 Hz, three times as many writes per second cross the threshold sooner, so the "frame rate free" claim (B7) fails. Repair: β ← β·min(1, Δt/0.1 s), and frame-rate augmentation (F8).
2. **"File-id order" is not a time order (F3).** Repair: a random order each epoch, as EA2 does. The "NLL by interaction index" curve then reads as "after k other conversations of this pair", which is still the persistence measure.
3. **The chaining iterator is "not written in this round".** It is the session cache and iterator of F3, and it must exist before any run.
4. **Train–live mismatch on self-writing.** Trained with self-writing at 1 on human data, the live `self_write = 0` configuration is out of distribution. Repair: draw the her-seat write factor from {0, 1} per training sequence.
5. **Live parity (F5).** `turn` (who, floor) is built from the offline `speech`, and `text_last` from released segments. Repair as in F5.
6. **τ calibration.** At init (β ≈ 0.1, unit keys over 128 dimensions, λ rate 1/2 s), the steady elastic size per entry is about 0.18 SD, against τ ≈ 0.05. Most entries saturate from the start, and W fills quickly. Repair: initialise τ near the expected steady elastic size (≈ 0.2) and log the share of saturated entries during the learnability gate.
7. **Training cost.** No chunk-parallel form exists, because clip breaks the WY chunk form of DeltaNet. At 1.2 M multiply-adds per step this is fine (F7). With 256 streams, an epoch is about 0.55 M fused steps. Activation memory is about 2 GB per 600-step chunk with 32 streams; checkpoint at larger batches.

**Implementable directly?** Yes. It is the most directly implementable of the three. The 23-line pseudo-code has correct shapes, and its parameter table is exact. It needs F3, S2 and S3.

---

## Picks

- **Most promising: EA3.**
  - Three equations after an exact rewrite.
  - Cheapest per frame and per training step.
  - Stable after a one-token repair (S3).
  - It nests its decisive baseline, so a training run gives a yes-or-no answer about its one new mechanism.
- **Boldest: EA2.**
  - Values are lived futures.
  - The other person is read through the outcomes of her own life, from his seat.
  - Prediction can be a recalled branch.
  - It is also the hardest to train: it needs S1–S4 before it is a fair entrant.

## Joins (each at most three equations)

- **J1 (EA1 into EA3).** EA1's bounded, whitened innovation becomes EA3's write error: δ^r = m^r ⊙ c·tanh((f^r − M k^r) ⊙ e^{−ŝ^r} / c), with ŝ from the decoder head. It sits inside U_t, so there is no new line. This gives EA3 robustness to tracking glitches and per-channel trust. EA1's own fixed vector becomes redundant, because EA3's encoder already reads M's k-read.
- **J2 (EA3 + a future-valued cache).** Lines (1) and (2) of the EA3 (S, M) form, plus the read: (μ, log σ²) = M k 𝟏_μ + Dec[M k; M q; softmax(q̃ K_{≤t−H}ᵀ/√d) Y_{≤t−H}; c].
  - This is plain causal attention whose values are the H-frame futures of past frames, with a fixed window and no bias dynamics.
  - It keeps EA2's strongest idea (values are what followed) and drops its learned retention.
  - Comparing J2 with EA2 measures exactly what EA2's learned retention adds.
- **Special cases.** EA2's eq. 2 is EA1's eq. 2 with real decays, normalised gain, the read m in place of the innovation, and no bank. EA1's bank and EA3's yield are the same play-operator family: on learned projections of a vector (EA1), and on map entries (EA3). EA3 with one constant key reduces to a vector state with an elementwise play, close to EA1's bank.

## Slots for round EB (deepening; up to 6 designers and 3 critics)

| Slot | Designer task |
|---|---|
| EB1 | **EA3 deepened.** The exact three-line (S, M) form. Seat-normalised β. Δt-scaled write. Contrast as InfoNCE on the real pass. J1's bounded innovation as an option. A complete forward pass and training step, and the gated-DeltaNet nesting stated exactly (order of decay and error, W₀). |
| EB2 | **EA1 repaired.** Normalised-gain modes with ‖C‖ < 1. Session-chained training. The smooth play operator. e from a linear head so that D_θ leaves the loop. Real 2×2 blocks instead of complex numbers. Keep the scannable Mamba-like ablation as its control. |
| EB3 | **EA2 repaired.** Birth-input storage with key, gate and hazard recomputed per chunk. No eviction in training. Bounded use term, with log-mass ≤ 0. Block-factorised recall mixture with stored presence masks. Read by the expanded quadratic. Gate on residuals (the count repair). |
| EB4 | **J2 as its own candidate**: the EA3 map plus a future-valued attention cache. Three equations; the control that tells whether EA2's learned retention is worth its cost. |
| EB5 | **A parallel-trainable variant of the most promising candidate.** For example, apply the yield only at chunk boundaries every 16 frames, so that inside a chunk the map is gated DeltaNet in its WY chunk form. State the cost of the approximation as an ablation. This addresses F7. |
| EB6 | **The shared training harness**, a design file, not a mechanism: the session cache and stream iterator (F3), live-parity inputs (F5), present-frame normalisation (F6), frame-rate augmentation (F8), one common target set and loss, the baselines, the metrics, and the run plan below, with code-level shapes. Every candidate then plugs into one comparison. |

**Critics:** CCEB1 (mathematics and expressivity), CCEB2 (trainability and implementability, including the harness of EB6), CCEB3 (principles, learned against derived).

## What the training comparison on the home desktop should look like

0. **Preparation, once.**
   - Build the session cache (F3, about 65 GB).
   - Compute train-split normalisation over present frames only.
   - From the index alone, count the `eval_disjoint` sessions that have two or more interactions. The persistence metric needs them. If too few exist, use `v3_split` test sessions.
1. **A common loss for every model.**
   - Masked Gaussian NLL of both people's face (52), head (3) and voice (9) channels, plus Bernoulli speech.
   - Horizons {0.1, 0.5, 2, 5} s.
   - Reported in nats per frame per channel group, by horizon and by seat.
   - Candidate-specific terms (EA1's InfoNCE, EA2's mixture) are trained, but the comparison uses the common NLL.
2. **Entrants.**
   - The 2–3 repaired candidates.
   - Each candidate's nesting baseline: Gated DeltaNet for EA3, the scannable Mamba-like ablation for EA1, a FIFO future-valued cache (J2) for EA2.
   - Plus a GRU, Mamba-2, and a causal Transformer with a full-session cache.
   - All entrants get the same encoder, decoder head, live-parity inputs, carried session context and parameter budget (±10 %, not counting the shared head).
3. **Learnability gate.**
   - About 2 GPU-hours per entrant on 2 % of sessions.
   - An entrant that does not beat the GRU at 0.5–2 s stops there.
   - Log the bank, yield and saturation shares, and ω for EA2.
4. **Full runs.**
   - Equal frame budget (one epoch, about 1.4·10⁸ frames per seat pair).
   - 256 streams where memory allows (64 for EA2).
   - 3 seeds for the final two.
   - Select on `eval_disjoint` dev; score test once; confidence intervals by person bootstrap.
5. **Measures.**
   - Common NLL by horizon, seat and interaction index within a session (persistence).
   - Contingency gap: real partner minus partner shifted by 30 s, as an **evaluation only**.
   - Participation ratio of the state.
   - Wall time per epoch, and live microseconds per frame on the Mac.
6. **Decision rule.** A candidate counts only if it beats its own nesting baseline by more than the spread across seeds on the 2–5-s horizons over later interactions. Otherwise it is scored as that baseline, as EA3 already proposes. The ablation predictions each file wrote before training are checked as pre-registered.
