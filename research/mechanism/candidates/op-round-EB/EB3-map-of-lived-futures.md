# EB3: the map of lived futures

Designer EB3, round EB, 2026-12-21. Slot: the join of EA3 and EA2 (CCEA1's join J1). EA3's fixed-size, elastoplastic map is written late, once the future of a moment is known. Its target is what actually followed, for both people, at horizons from 0.1 s to 60 s. EA2's central idea, "values are what followed", therefore runs at a fixed cost. No training, data or simulation was run. One private algebra check in /tmp/claude-0/EB3/ (the identity in "Honest count" below, on random tensors, to 3·10⁻¹⁵) is not evidence.

---

## The three equations

For seat r ∈ {∘ her, • him}, frame t, and elapsed step Δt_t:

$$
\textbf{(1) write}\qquad M_t \;=\; \bar M_t \;+\; \underbrace{\sum_{r}\operatorname{diag}\!\Big(\beta^r_t\odot m^r_t\odot\big[\,Y^r_t-(\bar M_t\odot K^r_t)\,\mathbf 1_K\big]\Big)\,K^r_t}_{U_t},\qquad \bar M_t = W_0+\gamma_t\odot(M_{t-1}-W_0-S_{t-1})+\lambda_t\odot S_{t-1}
$$

$$
\textbf{(2) yield}\qquad S_t \;=\; (1-\zeta_t)\odot\operatorname{clip}\!\big(\lambda_t\odot S_{t-1}+U_t,\;-\tau_t,\;\tau_t\big)
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t,\;\log\sigma^{2\,r}_t\big) \;=\; \big(M_t\,k^r_t,\;0\big) \;+\; \mathrm{Dec}_\theta\!\big[\,M_t k^r_t;\; S_t k^r_t;\; M_t q^r_t;\; c^r_t\,\big]
$$

**The objects.**
- M_t ∈ ℝ^{P×K} is the whole map; S_t ∈ ℝ^{P×K} is its elastic part. The lasting (plastic) part is M − W₀ − S and is never stored separately. W₀ ∈ ℝ^{P×K} is the population map, a trained parameter.
- **Rows of the map are futures.** P = 2 · n_H · F. A row is one channel (F = 65), of one person in seat order (self, then other), averaged over one horizon bin h (n_H = 7 bins: 0–0.1, 0.1–0.5, 0.5–1, 1–2, 2–5, 5–15 and 15–60 s after a moment).
- **Columns are slots of context.** Keys lie on the simplex: k^r_t = softmax(W_k c^r_t / T) ∈ Δ^{K−1}, and q^r_t = softmax((W_q c^r_t + G_need d_t) / T).
- **Y^r_t ∈ ℝ^P is what actually followed, as known at t.** Row block h holds the presence-weighted mean of the features over the frames (t − b_h + a_h, t], where bin h is (a_h, b_h] frames after a moment. It is read off the recorded stream by a fixed causal box filter (a stated convolution) and is not a function of θ.
- **K^r_t ∈ ℝ^{P×K} is the delayed-key matrix.** Row p of K^r_t is k^r_{t−b_h(p)}: the key of the moment whose bin h(p) has just closed. So every row block is written with its own moment, at the first frame its future is known. The keys are recomputed from contexts c held in a ring of length b_max = 600 frames (60 s).
- **m^r_t ∈ [0,1]^P is the row write weight.** It is the bin's presence share for that person and channel, times the operator's write factors (§4): `self_write` on rows that hold her features, and `k4_write` on rows that hold his face and voice.

**Gates.** Every gate is one projection of the context through a named primitive, with the elapsed step in zero-order-hold (ZOH) form.
- The context is c^r_t = MLP_θ(x^r_t), a stated two-layer MLP with a Gaussian output (reparametrised; its mean is used live).
- The gates come from one linear head H applied to c. Gates on the shared map read both seats, as EA3's did.
  - Decays: λ_t = exp(−Δt · softplus(a_λ^∘ + a_λ^• + b_λ)) and γ_t = exp(−Δt · softplus(a_γ^∘ + a_γ^• + b_γ)). These are heads of c_{t−1}, so the decayed map M̄_t exists before c_t is computed.
  - Write gate: β^r_t = (1 − exp(−Δt · softplus(a_ρ))) · softmax_r(a_π^∘, a_π^•). So Σ_r β^r ≤ 1.
  - Consolidation leak: ζ_t = 1 − exp(−Δt · softplus(a_ζ^∘ + a_ζ^•)).
  - Threshold: τ_t = (b_τ ⊙ softplus(a_o^∘ + a_o^•)) softplus(a_k^∘ + a_k^•)ᵀ ≥ 0, a per-row-group scale times a per-slot scale.
  - Row-group heads have 2·n_H = 14 outputs (person in seat order × bin), broadcast over the 65 channels. b_λ, b_γ and b_τ are static per-row parameters, so each channel can have its own rate.

**Standard primitives used.** clip is the elementwise clamp. diag(v)K scales row p of K by v_p. (A ⊙ K)𝟏_K is the row-wise dot product, which gives each row's forecast from that row's own key. softmax, softplus, exp, LayerNorm, a stated MLP, a stated box filter, a ring buffer. Nothing else.

**Honest count.**
- Three display lines: two state recurrences, for M and for S, and one read.
- Line (1) has two named sub-expressions, M̄_t and U_t. Neither assigns state; each is substituted wherever it appears, as QKᵀ is inside attention. Written out in one line, (1) is M_t = M̄_t + Σ_r diag(β ⊙ m ⊙ (Y − (M̄_t ⊙ K)𝟏)) K, with M̄_t expanded in place. Line (2) reuses U_t.
- The parents compare as follows:
  - **EA3 is longer.** It had three display lines but four assignments (E, S, W, read; CCEA1, CCEA2).
  - **EA2 is about as long, but denser.** It had three lines, and its line 3 packed five set operations (CCEA3).
  - **EB3 is strictly three.** Lines (1) and (2) are the exact (S, M) form CCEA2 asked for, with ζ added. Line (3) is EA3's read with S_t k added.
- **The identity behind (1)–(2).** With W = M − W₀ − S, lines (1) and (2) are the same as:
  - E = λS + U;
  - S ← (1 − ζ) clip(E, ±τ);
  - W ← γW + shrink(E, τ) + ζ clip(E, ±τ).

  So the plastic part takes the excess beyond the threshold, plus a learned leak of the elastic part (CCEA3's consolidation repair). ζ is a *transfer*, not a copy, which is why it appears only in line (2) and leaves line (1) unchanged.
- **The delayed keys.** If every row block used the same delay, K = 𝟏kᵀ, and line (1) would be the familiar delta rule M̄ + β(Y − M̄k)kᵀ. The per-row delay is the only new thing in the write.

---

## In words

- **What the map is.** She keeps one map from "where we are now" to "what happens to each of us over the next minute". The map is not filled in by guessing. It is written late:
  - 0.1 s after a moment, its 0.1-s row block is corrected toward what actually came;
  - 2 s after, its 1–2-s block;
  - a minute after, its 15–60-s block.
- **Who writes it.** Both seats write the same map. Her seat writes [her future; his future] against her context key. His seat writes [his future; her future] against his context key.
- **Read and write use the same rows.** Read with the present key, the map is directly a forecast of both people from 0.1 s to 60 s ahead. The decoder only refines that forecast and adds its spread.
- **How each correction is kept.** It is split by size, entry by entry:
  - the part within a learned threshold springs back within seconds;
  - the excess becomes lasting, and fades over hours;
  - a learned leak can also move part of what keeps recurring below the threshold into the lasting part.
- **Columns are slots.** Keys lie on the simplex, so each column is a soft slot of lived context. Entry (p, j) is "what row p's future has been after moments like slot j", and the split acts on that association itself, not on an arbitrary basis.
- **What is learned and what is named.** Nothing names what a slot is about, which futures matter, or how long anything lasts. All of it is trained.

---

## 1. Shapes, parameters, state, cost

### Inputs per frame (100 ms; loader.py fields; live-parity only, as CCEA2 F5 asks)

Per person, the forecast channels f ∈ ℝ^{65} are:
- `face_bs` (52);
- `head_deg` (3, scaled by the face map's spans);
- `voice` (9: f0_st, voiced_share, energy_db, vad_live, BU, r, q, BRE, a_on);
- speech share (1).

Each channel is z-scored with train-split statistics over **present frames only** (CCEA2 F6). NaN is set to 0 after masking (F4). Presence per channel is `face_present` on the face and head channels, the f0-present and audio-present flags on voice, and 1 on speech.

**Encoder input** x^r_t, 554 dimensions:
- f of self and other (2 × 65);
- presence of self and other (2 × 65);
- Mimi code embedding of self and other (2 × 16). Each is a learned embedding of the first 8 codebooks (8 × 2048 × 16), summed; −1 maps to 0. This follows CCEA2 EA2-m1: no Mimi model in the loop.
- the block-1 innovation of this seat, [Y^r_t − (M̄_t ⊙ K^r_t)𝟏] on its 130 rows of bin 0–0.1 s. This is the next-frame surprise of both people, which the forward pass already has (X2 I28's act residual comes free);
- the map's prior forecast at the last key, P_m(LN(M̄_t k^r_{t−1})) (910 → 64);
- live-parity text (2 × 32, with P_w: 384 → 32). Configuration `text_input`; it uses EB6's lagged text;
- four scalars: role bit e_r, `self_write` s, `k4_write` κ, and log Δt.

**Not input.**
- `who`, `floor` and `silence_kind`. These are coded categories built from offline speech, and `silence_kind` looks ahead (CCEA3 m3; CCEA2 F5). Turn phase is still known at every frame, because vad_live of both people is input, so the map does not have to carry it (G1). The coded turn is kept only for the T4 evaluation.
- `bc_a` and `bc_b`, which name an act.

**Targets** Y (and the loss's targets) use the same 65 channels. Offline `speech` is allowed as a target (CCEA2 F5).

### Parameters (default: F = 65, n_H = 7, P = 910, K = 64, C = 256)

| Parameter | Shape | Count |
|---|---|---|
| W₀, the population map (innate and temperamental prior) | 910 × 64 | 58,240 |
| b_λ, b_γ, b_τ (static per-row rate and threshold scale) | 3 × 910 | 2,730 |
| Mimi embedding (8 codebooks) | 8 × 2048 × 16 | 131,072 |
| P_w (text, shared by seats) | 32 × 384 + 32 | 12,320 |
| P_m (prior-forecast summary) | 64 × 910 + 64 | 58,304 |
| MLP_θ: LN(554) → 256 GELU → 512 (mean and log-variance of c) | | 274,772 |
| H heads: k̃ 64, q̃ 64, a_ρ 14, a_π 14, a_ζ 14, a_λ 14, a_γ 14, a_o 14, a_k 64 | 256 × 276 + 276 | 70,932 |
| key temperature T | 1 | 1 |
| Dec_θ, shared over the 7 bins: [Mk⁽ʰ⁾ 130; Sk⁽ʰ⁾ 130; Mq⁽ʰ⁾ 130; c 256; e_h 8] → 256 GELU → 260 (130 mean residuals, 130 log-variances), plus e_h | | 234,556 |
| W_c (InfoNCE bilinear, loss only) | 65 × 65 | 4,225 |
| G_need (configuration; zero and frozen on Seamless) | K × n_d | 0 trained |
| **Total** | | **≈ 0.85 M** |

### State per stream

| Item | Shape | Numbers |
|---|---|---|
| M, the whole map | 910 × 64 | 58,240 |
| S, the elastic part | 910 × 64 | 58,240 |
| ring of contexts c, both seats (delayed keys are recomputed from it) | 600 × 2 × 256 | 307,200 (fp16) |
| cumulative sums of presence-weighted features and presence, both people (the box filters for Y) | 601 × 2 × 130 | 156,260 |
| c_{t−1} and k_{t−1}, both seats | 2 × (256 + 64) | 640 |

About 0.58 M numbers, roughly 1.6 MB. **The map itself is 116 k numbers whatever the length of the life lived**: about 1/40 of EA2's store at N_max = 4096, and 7× EA3's map.

### Cost per frame (both seats), with PK = 58,240

- Decay to M̄: about 3PK.
- Delayed forecasts (M̄ ⊙ K)𝟏 and writes: 4PK.
- Yield (clip and leak): about 4PK.
- Reads Mk, Sk, Mq and the prior read M̄k_{t−1}: 8PK.
- Map subtotal: about 1.1 M operations.
- Delayed keys from the ring: 2 seats × 7 delays × 256 × 64 ≈ 0.23 M multiply-adds (live, cache each key once).
- Encoder 0.55 M, heads 0.14 M, decoder 2 × 7 × 0.23 M ≈ 3.3 M.
- **Total ≈ 5.3 M multiply-adds per frame**, about 0.1 GFLOP/s at 10 Hz. This is negligible on the Mac.

The recurrence is sequential in time (clip is not associative), as in EA3. See §7 for the training form.

---

## 2. Training data and objective

**Data.** Seamless Interaction, `official_split = train`, both people of every interaction, at 100 ms. Evaluation uses `eval_disjoint` dev and test and the person-disjoint `v3_split` test. "Similar" corpora count only if extracted with the same pipeline (training/data/), so that the features are identical.

**Streams.**
- A stream is one (vendor, session) pair. Its interactions are concatenated in a **random order each epoch**, since Seamless records no order within a session (seamless-spec §1.3; CCEA2 F3, CCEA3 m2).
- A learned scalar gap step Δt_gap separates the interactions. Its range is a configuration.
- The stream is read from EB6's session cache and stream iterator, not from `Windows`, which cannot chain sessions or give targets past a window's end (CCEA2 F1–F3).
- Per stream, one person is drawn as "her". s and κ are drawn from {0, ½, 1} each, and given to the encoder. The forward pass runs both seats.

**Objective.** One likelihood, one bottleneck term, and one contrast:

$$
\mathcal L=\sum_t\sum_r\sum_{h}\frac{\sum_{p\in h}\pi^r_{t+b_h,p}\,\big[\tfrac12\log2\pi\sigma^{2\,r}_{t,p}+\tfrac{(Y^r_{t+b_h,p}-\mu^r_{t,p})^2}{2\sigma^{2\,r}_{t,p}}\big]}{\sum_{p\in h}\pi^r_{t+b_h,p}}\;+\;\beta_{\rm IB}\sum_{t,r}\mathrm{KL}\big(q(c^r_t)\,\|\,\mathcal N(0,I)\big)\;+\;\alpha\,\mathcal L_{\rm NCE}
$$

- **The loss target is the write target, shifted.** Y^r_{t+b_h} restricted to bin h is exactly the future that line (1) will write against k^r_t at frame t + b_h. One target tensor serves the read (as a loss, looking ahead offline) and the write (causally, when the bin closes).
- π is the presence share of each row's person and channel (CCEA2 F6).
- The loss is reported in nats per frame per channel group, by horizon and by seat. Speech share may instead take a Bernoulli term, following EB6's common loss.
- **The bottleneck term is X3 D3** (the CCEA3 G1 repair). It is a KL on the context c, the only place where the present is coded. It makes predictive equivalence the place where unlabelled structure forms. β_IB is a training hyperparameter, with the sweep stated in §7.
- **L_NCE is an InfoNCE on the real pass only** (the CCEA2 EA3-S2 repair; X2 I31). It scores his true 1–2-s bin, ψ_t, against the same person's bin shifted by 5–30 s within the stream and against other sessions' bins, through ψᵀ W_c (his rows of M_t q^∘_t). There is no second recurrent pass, and nothing in the loss rewards making a null worse. The shifted-partner run is an evaluation only.
- **The write is not a loss.** The map is regressed online by line (1) inside the forward pass. The loss trains everything that shapes that regression (W₀, the keys, the gates, the threshold, the leak, the decoder) end to end by backpropagation through time.

**Why this objective makes her state carry what brief.md's Principles ask.**
- **Expectation, written from what was lived.** The forecast her state holds is M_t k_t itself: the futures that followed moments like this one, averaged by slot and weighted by how lasting each correction was. The loss is lowest when the slots group moments whose futures agree, across both people and up to a minute ahead. A minute-scale expectation is therefore part of the state, not something a decoder extrapolates from it. This is EA2's anticipation, traceable to slot j instead of to single moments.
- **Persistence across turns and conversations (Goal).** W₀ is shared by everyone, so the only place anything about this pair can be kept beyond seconds is the plastic part of M. The 5–60-s bins on later interactions of a session are lower if what was written in earlier ones survives the gap. That is the signal that trains γ, τ and ζ. It reaches τ directly, because the decoder reads S_t k_t separately from M_t k_t (CCEA1 EA3-m2).
- **Others through her own body (Principle 3).**
  - His seat reads the same map in the same body coordinates. "What followed, for the one in the self rows, when someone was where he is now" was written by both seats' lived futures.
  - The self/other row correspondence is a starting point, not a law. The mean is M k plus a learned decoder residual, so training can keep it or move away from it, which is the CCEA3 EA2-S1 repair in the form of a residual.
  - His futures write rows of the map she forecasts herself from, which is where her manner can drift toward his. Mirroring may emerge and is not prevented (D171).
- **Contingency.** The InfoNCE pays only for the part of the read that depends on his actual timing. The block-1 innovation of both people enters the context, so his forecast can depend on what she did that her own map did not expect (X2 I28).
- **One objective (Principle 10).** A single likelihood of both people's futures, a bottleneck on the code of the present, and a contrast on the real pass. No term is about a named situation, and there is no label and no reward.

**What it cannot give, said plainly** (the CCEA3 G1 consequences, not repaired by wording):
- **Her her-seat head on Seamless is a habit prior π₀** (X3 C2): the population's next face.
  - It is written as W₀k + Dec. What living rewrites is the plastic part of M, written from her and his lived futures. What moves her moment to moment is S. Her seat's forecast therefore decomposes exactly into population, lived and momentary parts: (W₀ + W + S)k + Dec.
  - The claim that her expressions "come from living" is limited to what W can carry. It is untested.
- **Valence has no source in Seamless.** There are no body variables. What Seamless trains is perception, expectation and coupling. Valence is defined only through the body port, once the operator attaches one (X3 C4: the forecast drop of an innate deficit). Until then, the only reads are label-free quantities of the operation (§9), never a fitted probe.
- **Days and weeks are not in the data.** γ is identifiable only up to about session length. Its extrapolation is a configuration.

---

## 3. Comparison with the parents, and with EA3's map plus plain future-valued attention

### Against EA2 (store of lived futures)

EA2 and EB3 estimate the same conditional, E[both people's future | the present moment], by the two classical routes (CCEA1 "two estimators"):
- **EA2 is kernel regression over single moments.** Its read is softmax over N stored moments, with values that are recorded futures.
- **EB3 is online regression over K learned soft cells.**
  - With one-hot keys (T → 0) and β = 1/n_j, column j is exactly the running mean of the futures that followed moments assigned to slot j. That is a regressogram: kernel regression with a learned partition kernel.
  - With soft keys and a constant β, it is the least-mean-squares (LMS) regression of futures on a positive learned feature map φ(c) = softmax(W_k c/T). The read M k is linear attention over every past correction with the kernel ⟨k_τ, k_t⟩, under per-entry survival set by the yield.

| | EA2 | EB3 |
|---|---|---|
| State size | grows to N_max × (key, precision, hazard, value 730, bias): about 3.3 M numbers at 4096 | fixed 2 × 910 × 64 = 116 k numbers |
| Cost per frame | O(N) per read, about 8 M multiply-adds; a 26-GB read tensor unless rewritten | O(PK), about 5 M multiply-adds in all, of which the map is 1.1 M |
| One-shot recall of one rare moment | exact, if its slot survives | partial. One write moves the slot's value by β k_j of the error, up to the whole error when β k_j → 1, but it overwrites what the slot held |
| Branches after one context | kept apart as a mixture (if the mixture trains, CCEA2 EA2-S3) | averaged within a slot. Only the decoder's spread, or different slots, can carry them |
| What decides how long something lasts | per-moment gate, hazard and use | per-entry size (the yield), recurrence (ζ) and slow decay γ, all learned |
| Horizon | one fixed 4-s delay | per-bin delays to 60 s (a configuration of reach); bootstrapped bins beyond (§4) |
| Stale keys | old keys detached; trained within 60 s | contexts stored, keys recomputed (X3 A7). But the map's values were written in the old key coordinates, so a weight change needs a rebuild by replay (configuration) |
| Traceable to | single lived moments | slots of lived context |
| Escapes the fixed-state recall bound (Zoology) | yes | no |

- **EB3 bets that on scarce dyadic data, partial pooling into K cells generalises better than exact recall.** The bias–variance trade-off favours EB3 when the futures after a context are noisy and repeat, and favours EA2 when single rare moments matter and recur exactly.
- **The trained comparison decides this.** The prediction: EA2 wins on frames whose recent past closely resembles one earlier stretch of the same session; EB3 wins on 5–60-s bins and on persistence across interactions at equal state bytes.

### Against EA3's map plus plain future-valued attention (CCEA2's J2)

J2 keeps EA3's map with a next-frame target and adds causal softmax attention whose values are the H-frame futures of past frames, over a FIFO window, with no learned retention.
- **At equal state bytes, J2's cache is tiny.** 116 k numbers hold about 116 k / (32 + 910) ≈ 120 moments, which is 12 s of frames. Its exact recall then covers less than the 60-s reach of EB3's delayed write.
- **At a 60-s window or a full-session cache, J2 costs O(window).** It still forgets everything beyond the window, while EB3's plastic part keeps whatever crossed the threshold or leaked in by recurrence.
- **J2's map learns only next-frame contingencies.** Minute-scale expectation lives only in the cache. In EB3 it lives in the map.
- **What J2 has that EB3 lacks: exact, branch-preserving recall inside its window.** If J2 beats EB3 on 0.5–5-s bins, the averaging within slots is what costs. EB3's repair would then be K larger, or a sharper T, not an attention cache.
- **J2 is four lines unless its attention replaces the decoder input**, as CCEA2 wrote it. EB3 is three in any case.

### EA objections: inherited, closed, or new

| Objection (critic) | In EB3 |
|---|---|
| EA3 split depends on the key basis (CCEA1 S1) | **Closed.** Simplex keys make columns slots, so the yield acts per (row, slot) |
| EA3 durability depends on frame rate (CCEA1 S2, CCEA2 m1) | **Closed.** β, ζ, λ and γ are all in ZOH form in Δt; frame-rate dropout in training (§7) |
| EA3 two seats writing reach eigenvalue −1 (CCEA2 S3) | **Closed.** Σ_r β^r ≤ 1 by the seat softmax, and ‖k‖₂ ≤ 1, so I − Σβ kkᵀ has eigenvalues in [0, 1]. This still lets one seat write a moment's whole error |
| EA3 contrast rewards worsening the null (CCEA2 S2) | **Closed.** InfoNCE on the real pass |
| EA3 no consolidation by repetition (CCEA3 S1) | **Closed by a learned ζ** (ζ = 0 is an ablation) |
| EA3 four assignments (all three critics) | **Closed.** The (S, M) form |
| EA3 error against the undecayed map (CCEA1 m1) | **Closed.** The error is against M̄_t |
| EA3 τ trained only through λ − γ (CCEA1 m2) | **Closed.** S_t k is a decoder input |
| EA3 boundedness asserted from a run (CCEA1 m3) | **Argued** (§8, objection 3) |
| EA3 τ calibration (CCEA2 m6) | **Inherited.** Initialise τ at the expected elastic size; log the saturated share |
| EA3 self-write train/live mismatch (CCEA3 S3; CCEA2 m4) | **Closed.** s sampled per stream and given as input |
| EA3 coded turn input (CCEA3 m3) | **Closed.** Continuous vad_live; coded turn only for T4 |
| EA2 use collapse (all) | **Not applicable.** No use term. Habituation can appear as the delta rule's vanishing error on what is already expected |
| EA2 older keys learn only within 60 s (CCEA1 S2, CCEA2 S1) | **Partly closed.** Keys are recomputed from stored contexts, so W_k gets gradient from every delayed write, even across chunks. **Inherited** in a milder form: map values from earlier chunks are detached. Repair in §7 (chunks that straddle the gap between interactions) |
| EA2 eviction ignores precision (CCEA1 S3) | **Not applicable.** No eviction |
| EA2 mixture will not train in 730 dimensions (CCEA2 S3) | **Not applicable**, and its benefit is lost: no recalled branches |
| EA2 26-GB read (CCEA2 S4) | **Closed.** Fixed P × K |
| EA2 fixed 4-s horizon (CCEA3 S2) | **Closed.** Per-bin delays to 60 s, as a configuration; bootstrapped reach beyond |
| EA2 sign in the reduction to attention (CCEA1 m1, CCEA3 m1) | **Not applicable.** The reduction here is to the delta rule (K = 𝟏kᵀ) and to linear attention with a learned positive feature map |
| EA2 hidden birth-gate term (CCEA2, CCEA3 m3) | **Closed.** β reads c, which reads the block-1 innovation, a residual the pass already has |
| EA2 self-projection in the recall branch (CCEA3 S1) | **Softened.** The seat-ordered rows are a residual default that the decoder can move away from. The ablation in §10 tests this |
| Shared: forecaster is not yet her state (G1) | **Repaired as far as words and terms can:** D3 bottleneck, turn phase known from input, her head named a habit prior with W as what living rewrites, valence only through the body port |
| Shared: K4 decided by construction | **Closed.** A configuration (`k4_write`), trained across its range |
| Shared: offline streams leak future (CCEA2 F5) | **Closed** on inputs; offline streams appear only as targets |
| Shared: no handle to Claude named (G2) | §9 |
| New to EB3 | Delayed writes need 60 s of context ring; the map goes stale under a weight change; no branches. Each is in §8 with a repair |

---

## 4. Configurations the operator chooses (nothing decided here)

| Configuration | What it sets | Default for Seamless training |
|---|---|---|
| `reach` | the bin edges and b_max (which futures a row holds) | 7 bins to 60 s |
| `long_reach` | bins beyond b_max written with a bootstrapped target instead of the realised one: Y⁽ʰ⁾_t = (1 − e^{−Δt/T_h}) f_t + e^{−Δt/T_h} sg(M̄⁽ʰ⁾_t k_t), written with key k_{t−1}. This is X1 T1's bootstrapped horizon and the multi-scale successor-feature form; it costs no ring | off |
| `self_write` s ∈ [0, 1] | live factor on map rows holding her features, in both seats | drawn from {0, ½, 1} per stream and given as input |
| `k4_write` κ ∈ [0, 1] | live factor on map rows holding his face and voice. Under K4's strictest reading, κ = 0: his features still condition c but write nothing | drawn from {0, ½, 1} per stream and given as input |
| `need_acts_stored` (ϑ_N) | live: the her-rows' write target as a mix of her need-free and realised features | n/a (no body in Seamless) |
| `need_query` | G_need: a deficit enters only q, never k, never a write, and has no effect at d = 0 (X3 D6, X2 I23) | zero, frozen |
| `absence_clock` (`own.time`, `mourn.drains`) | what Δt the decays see across a long gap: raw, warped (X3 B7), or stopped | learned Δt_gap between interactions |
| `gamma_rate_bounds` | floor and ceiling of γ's rate; the floor may be 0 | none in training |
| `map_rebuild` | whether M is rewritten under new weights by replaying the stored feature stream (Principle 7 allows feature streams; X3 A7) | n/a |
| `partner_maps` | one map, or one plastic part per partner with a shared S and W₀ | one map |
| `text_input` | lagged live text in x | on, with EB6's lag |
| `size` | (K, C) | (64, 256) |

**On the singular-event question.**
- No cap on influence is fixed here. How much of one moment is kept is β · (error) beyond τ, and all three factors are learned.
- Σ_r β ≤ 1 is the delta rule's non-expansiveness for two simultaneous writes. It still allows a moment's whole error to be written in one step.

There is no new fixed text for Claude.

---

## 5. Comparison with existing operations

| Operation | What it shares | What EB3 adds or does differently |
|---|---|---|
| **Softmax attention** | content-selected read; values can be futures (EA2) | A fixed-size state instead of a growing cache. The read M k is linear attention over past corrections with a learned positive kernel ⟨softmax(W_k c_τ/T), softmax(W_k c_t/T)⟩, so selection is by content at constant cost. Attention keeps every item exactly; EB3 pools items into K slots and decides survival per entry by size |
| **Linear attention, DeltaNet, Gated DeltaNet** (Schlag et al. 2021; Yang et al. 2024, 2025) | the delta-rule write; a fast-weight matrix | (a) **Delayed, per-row keys.** Each row block is written against the moment whose future it records, b_h frames after it. A standard layer writes (k_t, v_t) at the same time. To associate a moment with what followed 30 s later, it must carry the key in state for 30 s, which costs K numbers per frame of delay. (b) **Size-dependent forgetting per entry** (EA3's yield). No input-gated linear recurrence can express it. (c) **Gated DeltaNet is nested:** τ → ∞ with ζ = 0 gives it with decay λ, and τ = 0 gives it with decay γ, both with delayed future values |
| **Successor representations and features** (Dayan 1993; Barreto et al. 2017; multi-scale SR, Momennejad and Howard 2018) | a map from the present to expected future features at several horizons; "a predictive map" | SR is learned by temporal-difference (TD) bootstrapping, as a slow parametric map. Here it is a **fast weight written in the forward pass by Monte-Carlo targets** (what actually followed), of two people, split elastically and plastically, read in two seats. `long_reach` turns the far bins into the TD form |
| **Titans, TTT-Linear, Longhorn** | a fast map as one online-optimiser step per frame | The ℓ∞/ℓ1 split (Moreau: clip + shrink = identity) with separate decays and a learned leak. As far as CCEA1 found, none splits an update by size. Their targets are same-time values, not delayed futures |
| **S4, S4D, Mamba, Mamba-2** | ZOH elapsed-time steps; selective gates | Their state is a vector, or a matrix written additively, with input-selected linear decay. EB3's transition depends on the state's own entries (clip), and its write is error-correcting against delayed targets. Mamba-2's SSD form is the τ → ∞ limit without error correction |
| **LSTM, GRU, sLSTM** | gates that read the state | A gated cell holds O(C) numbers with no binding of context to outcome. EB3 holds P × K bindings, written in one shot |
| **NTM, DNC, memory networks** | content addressing; DNC's temporal links give a successor | DNC needs an N × N link matrix to read "what came after", and fixed usage rules. Here a slot's value *is* its future, to 60 s, at O(PK). Allocation is the softmax key, and retention is the yield. There are no read or write heads, no usage vector, no links |
| **Eligibility traces / TD(λ)** | crediting a moment with a later outcome | The backward view writes the current error against a decaying trace of past keys, a linear recurrence. EB3 uses the forward view with exact delays: each bin's own moment, not a blur of moments. `long_reach` is where the two meet |

**What EB3 can represent that none of these does alone:**
- a fixed-size map whose read is a two-person forecast up to a minute ahead, written from what was actually lived;
- with per-entry retention by size and by recurrence;
- read in two seats with one set of weights.

**What it cannot do:**
- recall one rare moment exactly (EA2 can);
- keep branches apart within a slot;
- exceed the associative-recall bound of a fixed-size state (Arora et al. 2023, "Zoology").

**New versus known.**
- New: delayed per-row keys in a fast-weight write (the map of lived futures), joined to EA3's yield with a leak.
- Known: the delta rule, simplex keys (a learned positive feature map), the two seats, ZOH gates, the multi-horizon likelihood and InfoNCE.
- If the delayed write gives no gain over EA3's next-frame map, EB3 reduces to EB1 and should be scored as that. If the yield gives no gain, it reduces to a Gated DeltaNet with delayed future values.

---

## 6. Ingredients used (cited to the X-files) and left out

| Ingredient | X-file (reports) | Where |
|---|---|---|
| Episodic values filled in by what followed, written as each horizon passes | X1 S8 (R22 A8, R25 C10, R27 Fx2, R31 J4) | Y and the per-row delayed keys in (1): S8's progressive fill, in a map instead of a store |
| Event-gated retroactive write | X2 I9 (R35 Kn1, R39 Q1) | β reads the innovation. The write lands on the moment b_h before, so it is retroactive. An expected future that does not come writes too (the same subtraction) |
| Matrix fast-weight state, delta-rule write | X3 A3 (R79 CC5, R80 CD4, R95 CS5); X1 U1 (R22 A4, R24 B3, R26 D3) | line (1) |
| Write by innovation | X3 B1 (R123 DU1, R124 DV1, R125 DW1) | the bracket in (1) |
| Yield: elastic springs back, the excess is kept | X1 U2 (R23 F5, R24 B3, R26 D3, R27 Fx2); X3 A4 kin (R114 DL2, R115 DM2) | line (2) |
| Learned shrinkage as a width, not a gain | X3 B9 kin (R117 DO4, R119 DQ2) | τ is a width on the write. Cited as "kin to" (CCEA3 m4) |
| Consolidation leak | CCEA3 EA3-S1 repair | ζ in (2) |
| One law for both people; her generator read in his seat | X3 A8 (R92 CP5, R94 CR1); X3 A9 kin (R103 DA5, R108 DF6); X2 I2 and X1 S2 via EA3 | one map, seat-ordered rows, tied weights |
| Population prior plus per-pair fast part | X2 I5 (R53 AE1, R54 AF1); X3 D4 (R57 AI6) | W₀ against M − W₀ |
| Stored records re-encoded under current weights | X3 A7 (R111 DI3, R112 DJ1) | ring of contexts; keys recomputed; `map_rebuild` |
| Elapsed-time step | X3 B7 (R79, R80 CD4, R122–R124) | ZOH gates, Δt_gap, `absence_clock` |
| Presence as missing data | X3 B8 (R77 CA1, R120 DR1, R121 DS2) | m in (1); π in the loss |
| Births at zero weight | X3 B13 kin (R119 DQ1) | M starts at W₀ and S = 0, so a new pair's first moments write from the population map with no jump |
| Act residual | X2 I28 (R36 L4, R35 Kx3) | the block-1 innovation in x |
| Own acts as known inputs; need-free writes | X3 B3 (R81 CE6, R124, R125 DW1); X2 I24; X1 K1 | her features enter x as inputs. Whether they write is `self_write`; the need-free mix is `need_acts_stored` |
| Need keys a read, never shifts a mean | X3 D6 (R89, R101 CY2, R102 CZ2); X2 I23 | G_need in q only |
| Multi-horizon likelihood of both people | X3 D1 (R57 AI6, R61 AM2); X1 T1 (R24); X2 I32 | the loss. T1's bootstrapped target is `long_reach` |
| Contrastive matched null | X2 I31 (R46 X2); X3 D2 (R59 AK2) | InfoNCE on the real pass |
| Predictive-sufficiency bottleneck | X3 D3 (R109 DG2, R82 CF1, R88 CL2) | the KL on c |
| Controls in training | X1 T4 (R25 CC1, R26 CD1, R30 CH2) | the turn-phase test; the matched-GRU learnability gate |
| Affect as reads of the operation | X3 C4 (R89 CM6, R112 DJ1) | §9 reads, for evaluation only |

**Deliberately left out.**
- **An exact episodic store** (X1 S8's store form, X3 A1, C1). It is EA2's and EB4's. Adding it costs an equation.
- **A recalled-branch mixture.** Its only home is a store.
- **A separate recurrent present state** (EA1, EA2's h). c is an MLP of the inputs, the innovation and the map's own prior read. Everything carried is in (S, M) and the ring, so the map is not bypassed by a vector state. A GRU-context variant is an ablation.
- **Per-entry uncertainty** (X1 U10, X3 B6). It would double the state.
- **Consumable key mass** (X1 U5). The delta rule's vanishing error does the habituation.
- **Play-operator bank on a vector** (EA1), **oscillators**, **unitary transport**, **regime posterior**, **origin split** (exact only for linear writes).
- **Point-process onset head** (X2 I29). An extra loss head, not an equation; listed for a later round.

---

## 7. Forward pass (≤ 30 lines) and training recipe

```python
# B streams; seats r=0 her, 1 him; P=910 rows (person-in-seat-order x 7 bins x 65 ch); K=64; C=256
def eb3_step(x_in, Y, pres, dt, st, P_):           # Y,pres:[B,2,P] seat-ordered realised futures closing now
    M, S, ring, c_prev, k_prev = st                 # M,S:[B,P,K]; ring:[B,600,2,C]; c_prev:[B,2,C]
    g = P_.H(c_prev)                                # gates of the decay come from c_{t-1}
    lam = exp(-dt[:,None]*softplus(P_.rowexp(g.al.sum(1)) + P_.b_lam))[..., None]     # [B,P,1]
    gam = exp(-dt[:,None]*softplus(P_.rowexp(g.ag.sum(1)) + P_.b_gam))[..., None]
    Mb = P_.W0 + gam*(M - P_.W0 - S) + lam*S                           # decayed map  M̄_t
    Kd = softmax(P_.Wk(ring[:, P_.delay_idx]) / P_.T, -1)              # [B,2,7,K] delayed keys, recomputed
    Kr = P_.rowexp_keys(Kd)                                            # [B,2,P,K]: row p -> key of its bin
    delta = Y - einsum('bpk,bspk->bsp', Mb, Kr)                        # [B,2,P] lived-future error
    xin = cat(x_in, delta[..., P_.bin0], P_.Pm(LN(einsum('bpk,bsk->bsp', Mb, k_prev))), -1)
    cm, clv = P_.mlp(xin).chunk(2, -1)                                 # [B,2,C] each
    c = cm + exp(.5*clv)*randn_like(cm) if training else cm            # D3 bottleneck
    h = P_.H(c)
    beta = (1-exp(-dt[:,None,None]*softplus(P_.rowexp(h.ar)))) * softmax(P_.rowexp(h.api), 1)  # [B,2,P], sum_r<=1
    U = einsum('bsp,bspk->bpk', beta*pres*delta, Kr)                   # write U_t
    zeta = (1-exp(-dt[:,None]*softplus(P_.rowexp(h.az.sum(1)))))[..., None]
    tau = (P_.b_tau*P_.rowexp(softplus(h.ao.sum(1))))[..., None] * softplus(h.ak.sum(1))[:, None, :]
    S_new = (1-zeta)*clamp(lam*S + U, -tau, tau)                       # eq (2)
    M_new = Mb + U                                                     # eq (1)
    k = softmax(h.kt/P_.T, -1); q = softmax((h.qt + need @ P_.Gneed.T)/P_.T, -1)       # [B,2,K]
    rk = einsum('bpk,bsk->bsp', M_new, k); rs = einsum('bpk,bsk->bsp', S_new, k)
    rq = einsum('bpk,bsk->bsp', M_new, q)
    d = P_.dec(blocks(rk, rs, rq), c, P_.e_h)                          # shared over 7 bins -> [B,2,P,2]
    mu, logvar = rk + d[..., 0], d[..., 1]                             # eq (3)
    ring = push(ring, c)
    return (mu, logvar, rq), (M_new, S_new, ring, c, k)
```

(`rowexp` broadcasts the 14 row-group gates over the 65 channels. `delay_idx` picks the ring entries b_h frames back, by elapsed time when Δt varies. `pres` already includes the `self_write` and `k4_write` factors. The ring holds detached contexts.)

**Initial state.** M = W₀, S = 0, an empty ring. Rows whose moment lies before the stream start have m = 0.

**Initialisation.**
- λ rate about 1/2 s and γ rate about 1/1 h, far apart, as CCEA3 asked.
- ρ such that β ≈ 0.1 per frame.
- τ at the expected elastic size, about 0.2 SD (CCEA2 m6).
- ζ rate about 1/10 min.
- T = 1.
- W₀ from the population mean future per bin, plus small noise.

**Training recipe.**
- **Batch.** 64 session streams (both seats in one pass), from EB6's session cache and iterator.
- **Chunks.** Truncated backpropagation over 1,200-frame chunks (2 min), with activation checkpointing every 100 frames. Memory is about 0.4 GB of boundaries plus about 1.5 GB per recomputed segment.
  - (M, S, ring) carry across chunks, detached.
  - **Half of the chunks are placed to straddle a gap between interactions.** Gradient to γ, τ, ζ and Δt_gap then comes from persistence across conversations, not only within one (the EA2-S2 repair, inherited here).
- **Frame-rate dropout** (CCEA2 F8). Per chunk, Δt ∈ {0.1, 0.2, 0.3} s, by dropping frames. Bins and delays are in seconds.
- **Optimiser.** AdamW, lr 3·10⁻⁴, cosine decay, weight decay 0.01 on the MLP, H and Dec (not on W₀), clip 1.0. Matmuls in bf16; M, S and the logits in fp32.
- **Loss weights.** β_IB is swept over {0, 10⁻³, 10⁻²} on the learnability gate; α = 0.1.
- **Throughput (estimate, not measured).**
  - The train split is about 1.4·10⁸ frames.
  - At 64 streams that is about 2.2 M sequential steps, at a few ms each fused: a few hours to a day per epoch.
  - 128 streams halves it if memory allows.
- **Curriculum.**
  1. Single interactions, τ frozen.
  2. Unfreeze τ and ζ.
  3. Chained sessions.
  A failure is then located by stage.
- **Learnability gate** (X1 T4). On 2 % of sessions, against the matched GRU and against EB3 with n_H = 1. Stop if it is not better at 2–15 s.
- **Controls in training.** Turn phase is known from input. The T4 test asks whether the same coded turn phase lands in different slots (argmax k) across sessions.

---

## 8. Objections I can see now, each with a repair

1. **The 60-s delay means the far bins learn only from moments at least a minute old,** and early in a stream nothing has been written to them.
   - This is inherent in "what actually followed".
   - Repair: `long_reach` writes the far bins by bootstrapping at once, with no delay, at the cost of bias. The learnability gate compares the two.
2. **Slot capacity and interference.** K = 64 cells must cover all contexts of a session. Interference between soft keys blends futures.
   - Repair: K is a size configuration, and the key temperature T is learned.
   - The ablation "K = 8" is in §10. It is the brief's "a low-dimensional version cannot produce" test.
3. **Boundedness of the lasting part.**
   - S is bounded by τ.
   - For a column written with a one-hot key, (1) gives D_t = (1 − β)(γW + λS) + βỸ, with D = M − W₀ and Ỹ = Y − W₀k. So |W_t| ≤ (1 − β)|W_{t−1}| + (2 − β)τ + β|Ỹ|, bounded by |Ỹ|_max + 2τ/β.
   - Unwritten columns only decay. The leak adds at most Σ_n ζλⁿτ, which is finite.
   - For soft keys, the error-correcting write moves only the k direction toward a bounded target. With γ < 1, the rest decays.
   - Repair if drift appears: `gamma_rate_bounds` with a positive floor (the operator's choice). A private random-input check stayed bounded; it is not evidence.
4. **The map goes stale when weights change** (live upgrades).
   - Repair: `map_rebuild` replays the stored feature stream through the new weights.
   - In training the map is rebuilt per stream anyway.
5. **His seat's forecast starts from "what followed for the self rows"**, a self-projection default.
   - Repair: the decoder's mean residual can move it. The ablation (the decoder's mean residual removed from his seat) measures how much training moves away from the default.
6. **The decoder could carry everything, leaving M unused.**
   - Repair: the mean is M k plus a residual, so M is on the path of least resistance.
   - Report the share of the 2–60-s NLL gain lost when the decoder's input M k is zeroed at test time (a lesion).

---

## 9. What of its state could reach Claude (G2; nothing decided)

- **The q-read M_t q^∘_t:** her expected minute for both people, in her body's coordinates.
- **The slot assignment k^∘_t:** which slots of lived context are active, and its entropy.
- **Write sizes:** ‖U_t‖ (being moved now) and ‖shrink(λS + U, τ)‖ + ‖ζ clip(·)‖ (being changed).

These are also the label-free affect reads for evaluation (X3 C4). They drive nothing inside the operation.
- Whether any of them is offered to the coupling, and how, is the operator's (`send_snippets`, K9, Q36, K4 untouched).
- No numbers or words are proposed for Claude's prompt.

---

## 10. Baselines and ablation predictions (Principle 5, written before training)

**Baselines.** All use EB6's common harness: the same inputs, common loss, decoder head (shared-over-bins form), carried session context, and parameter budget ±10 % excluding the head.
1. **EB3 with n_H = 1** (next-frame map of both people) = EA3 repaired, the EB1 kind. *Decisive for the delayed write.*
2. **Gated DeltaNet with delayed future values** (τ → ∞, ζ = 0; and τ = 0). *Decisive for the yield.*
3. **J2:** EA3's map plus causal future-valued attention, at equal state bytes and at a 60-s window.
4. **EA2 repaired** (EB2).
5. **GRU, Mamba-2, sLSTM**, with state carried across the session.
6. **Causal Transformer with a full-session KV cache** (upper bound for recall).
7. **Floors:** partner-free, and time-shuffled partner.

**Metrics.**
- Common NLL by bin, seat, channel group, and interaction index within the session (persistence).
- InfoNCE accuracy and the shifted-partner gap (evaluation only).
- Participation ratio of M − W₀.
- Saturated share of S.
- Wall time per epoch; live µs per frame.

Confidence intervals come from a person bootstrap on `eval_disjoint` and v3 test.

**Ablations, each with its predicted change:**

| Removed | Predicted change |
|---|---|
| delayed multi-bin write (n_H = 1) | NLL at 5–60 s rises, more on later interactions of a session than on the first; 0.1-s NLL unchanged |
| yield (τ → ∞) | the later-interaction advantage at 5–60 s shrinks toward baseline 2 with decay λ |
| τ = 0 | 0.1–1-s NLL worsens in fast exchanges, because transients persist |
| leak (ζ = 0) | persistence gain falls on channel groups whose per-frame corrections are small relative to τ |
| simplex keys, replaced by dense unit keys | the yield's gain over baseline 2 shrinks, and the saturated share becomes unstable across seeds |
| contexts stored, replaced by keys stored | 15–60-s bins worse; gradient norm on W_k from far bins drops to that of the near bins |
| one shared map, replaced by two maps (one per seat) | his-seat NLL in a session's first minutes worsens; her-seat forecasts no longer change after his large errors |
| decoder mean residual removed in his seat (self-projection frozen) | his-seat NLL worsens most on channels whose dynamics differ between the two people (voice f0) and least on shared ones (head) |
| K = 8 | the persistence gain is lost on sessions whose contexts are diverse (high slot entropy); low-entropy sessions are unaffected |
| s and κ not given to the encoder | with κ = 0 forced at test, his-seat NLL rises more than when κ was an input during training |

**Decision rule** (as CCEA2 proposed). EB3 counts only if it beats baseline 1 by more than the seed spread on 5–60-s bins over later interactions. Otherwise it is scored as that baseline. If it does not beat baseline 2 on the same, the yield is dropped.
