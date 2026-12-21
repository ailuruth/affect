# EB6: the shared objective and training harness, and the handle to Claude

Designer EB6, round EB, 2026-12-21. Slot: the specification that every candidate and every baseline plugs into, and, for each EA candidate, what of its state a later coupling to Claude could use. This file is a specification, not an operation, so the three-equation rule does not apply to it. Every other rule does: no named situation or behaviour, nothing derived by hand about behaviour, no switch decided, no new fixed text for Claude, no experiments.

**Read:** 00-brief.md (EB); problem-core-operation.md (2026-12-13 and 2026-12-21 sections); brief.md (Principles, especially 1–4, 6 and 10); EA1, EA2, EA3; critiques CCEA1, CCEA2 (its facts F1–F8 and its "Training comparison on the home desktop" are the starting point), CCEA3 (G1, G2 and the switch checklist); X1 §5–6, X3 C2–C4 and D1–D4; training/data/README.md, loader.py, words.py, shards.py, index.py; research/data-prep/seamless-spec.md; engine/README.md (M6, M8), engine/omega/retrieval.py, engine/omega/scorer.py, engine/memory/retrieval_index.py, engine/boundary/embed.py, engine/config/operator.py; constraints.md (K4, K4b, K9 and the 2026-12-01 annotations); research/questions.md (Q36); report.md's open-questions list and round entries for `send_snippets`, K9, Q36 and K4. No data was opened. Nothing was trained or run. There was no private check, and none is cited.

**Contents.**
- §1 the common loss (two formulas);
- §2 live-parity inputs and targets;
- §3 the session cache and the stream iterator;
- §4 frame-rate dropout;
- §5 entrants: the shared encoder and decoder, baselines, nesting;
- §6 metrics, seeds, the learnability gate, the run plan and compute budget;
- §7 the handle to Claude, per EA candidate;
- §8 configurations, with switch-adjacent ones marked;
- §9 risks of the harness itself, each with a repair.

---

## 1. The common loss

Every entrant (candidate or baseline) exposes one thing to the loss: a **read vector** r_t ∈ ℝ^{d_r} computed causally from her state at frame t. This is the vector the entrant's own decoder would read, for example EA3's [M k; M q; c], EA1's LayerNorm([Re z; Im z]), EA2's [h; m], or a GRU's h. A shared stochastic head turns it into a code z_t ∈ ℝ^{64}: (μ_t, log σ_t) = W_z r_t + b_z, z_t = μ_t + σ_t ⊙ ε. A shared decoder D_θ reads z_t, the known inputs κ_t (turn phase and the rest, §2.3) and a horizon embedding φ(τ). It gives a distribution over both people's features at horizon τ.

**Formula 1 (masked likelihood of both people at continuous horizons).**

  L_pred = E_{stream, t, τ∼p(τ)} Σ_{p∈{her, him}} Σ_{c} m_{p,c}(t, τ) · ℓ_c( y_{p,c}(t, τ) ; D_θ(z_t, κ_t, φ(τ))_{p,c} )

**Formula 2 (the whole objective: likelihood, bottleneck, contrast on the real run only).**

  L = L_pred + β · E_t Σ_{d=1}^{64} max(λ_fb, KL( q_θ(z_{t,d} | r_t) ‖ 𝒩(0, 1) )) − α · E_t log [ exp(s_θ(μ_t, ψ⁺_t)) / Σ_{ψ ∈ {ψ⁺_t} ∪ 𝒩_t} exp(s_θ(μ_t, ψ)) ]

### 1.1 What each symbol is

- **Horizons.** τ is drawn log-uniform on [0.1 s, τ_max] (default τ_max = 30 s) and rounded to a multiple of 0.1 s. n_τ = 4 horizons are drawn per (stream, step), stratified over four log-bins. φ(τ) holds 16 sinusoidal features of log τ. No horizon set is fixed in any entrant's shape; this repairs CCEA3 m2 and EA2's fixed 4 s.
- **Targets.** y_{p,c}(t, τ) is the presence-weighted mean of channel c of person p over the frames k with t + τ/2 < 0.1·k ≤ t + τ. At τ = 0.1 s this is frame t+1. Far horizons are predicted only as averages, which is what is predictable there. Two prefix sums per stream compute it exactly in O(1) per sample (§3.4).
- **Mask.** m_{p,c}(t, τ) = 1 if the window lies inside the current interaction and the channel is present on at least half of its frames, else 0. Presence is `face_present` for face and head; a finite value for each voice column (F4: NaN is set to 0 only after masking); 1 for speech and onsets; and "a new segment ended in the window" for words. A window that crosses an interaction boundary or a gap step is masked, because the next interaction in a chain comes in a random order and is not a real future (§3.3).
- **Channels and their scores** (per person; the target set T in §2.2):

  | Group | Channels | ℓ_c |
  |---|---|---|
  | face | 52 `face_bs` | Gaussian NLL ½ log 2πσ² + (y − μ)²/2σ² |
  | head | 3 `head_deg`, 3 `head_xyz` | Gaussian NLL |
  | voice | 9 `voice` columns (VOICE_COLS) | Gaussian NLL |
  | timing | `speech` fraction, `word_onsets` fraction (clipped to {0,1} per frame, then averaged) | Bernoulli cross-entropy with soft target |
  | words (configuration `text_target`, default on) | the 64-d embedding of the next released segment of that person ending in the window | Gaussian NLL with one learned log-variance |

  That gives F = 69 continuous and timing channels per person, plus 64 word coordinates.
- **The likelihood is summed over channels.** It is the joint likelihood under a diagonal model. It is reported per group (§6.1), so the 52 face channels do not hide the others in the report.
- **Bottleneck.** q_θ(z_t | r_t) = 𝒩(μ_t, diag σ_t²) against a standard normal prior. This is the variational information bottleneck (Alemi et al. 2017) in the place X3 D3 asks for (predictive sufficiency; R109 DG2, R82 CF1, R88 CL2): the code keeps what predicts and pays per nat for everything else. Free bits λ_fb = 0.01 nats per dimension keep it from collapsing. The default is β = 0.01, with a sweep in §6.4. Every entrant gets the same β.
- **Contrast.** s_θ(μ, ψ) = (W_c μ)ᵀψ, with ψ = P · ȳ_him, where ȳ_him is his 69 standardised features averaged over (t, t + 2 s] (masked coordinates set to 0, stop-gradient on ȳ), P ∈ ℝ^{64×69} and W_c ∈ ℝ^{64×64}.
  - ψ⁺_t is his real future at the real time.
  - 𝒩_t holds 16 negatives: 8 of his own futures at shifts drawn uniformly from ±[5, 60] s inside the same interaction (or another interaction of the same session if the interaction is too short), and 8 futures of other streams at the same step.
  - Everything is computed from **the real run only**. There is no second recurrent pass, and no term pays the model for making a shifted run worse. This repairs CCEA2 EA3-S2.
  - The contrast is scored on every 5th step to save compute; α = 0.1.
  - The shifted-partner run stays an **evaluation** (§6.1).
- **Candidate-specific terms** (for example EA2's recalled-futures mixture, a candidate's own him-seat forecasts, a decay or saturation regulariser) may be added to L by a candidate. They are logged separately, and the comparison uses L_pred only, computed with z = μ (no sampling) at evaluation.

### 1.2 Why this objective makes her state carry what the Principles ask, and where it stops

- **Both people at many horizons, from her state (X1 T1, X3 D1).** To lower L_pred at 2–30 s, the state must carry where the exchange is heading for both people. Her forecast of him is read from her own code through the same decoder rows that forecast her (two-seat candidates add his seat on top). This is Principle 3 at the level of the feature space.
- **Turn phase is given, so the state does not have to be it (X1 T4; CCEA3 G1).** κ_t gives the decoder (and the core) the live turn phase directly (§2.3). Information that κ_t already supplies costs KL nats in z and buys no likelihood, so the bottleneck pushes it out of z. Whatever structure forms in z is therefore what predicts beyond who holds the floor. The T4 test in §6.1 checks this.
- **Emergent structure, nothing named (Principle 2; X3 D3).** The KL term makes z a compressed predictive code. Clusters of predictively equivalent moments are the place where unlabelled categories can form. Nothing in the loss names one.
- **Her output head is a habit prior, named as such (X3 C2; CCEA3 G1.3).** After Seamless training, D_θ(z, κ, φ(0.1 s))_{her} is π₀: the population's next act given her state. Live, only what changes z can move her act away from π₀. What changes z live is candidate-specific (EA3: the plastic map W; EA2: the store; EA1 as written: nothing lasting; see §7). The harness does not hide this behind the word "her".
- **Contingency without rewarding a worse null (X3 D2, corrected).** The InfoNCE term adds mutual information between her code and his real future at a 2-s scale. Gaussian NLL weights that scale weakly. Whether the code carries the dependence on *this* partner at *this* time is measured, not trained, by the shifted-partner evaluation.
- **Nothing optimises his face, smiles or engagement (Principle 6).** Every term is a proper score of a forecast or a discrimination of his real future. Nothing is maximised about him.
- **Where it stops.** Seamless has no body variables. So valence, satiation and needs are not trained here (X3 C4, D6 caveats), and no affect read in this harness is fitted to an external label. Day-scale persistence cannot be trained, because about 1.2 sessions per person exist (X1 §6).

---

## 2. Live parity: inputs and targets

The rule (CCEA2 F5; seamless-spec M5, M6, M9, M10): **an input is only a stream the Mac computes live, causally, at the same delay. Offline streams may be targets or evaluation covariates, never inputs.**

### 2.1 Inputs per person per 100-ms frame (both people, the same form)

| Input | Source in the loader or cache | Width | Notes |
|---|---|---|---|
| face | `face_bs` | 52 | live MediaPipe model file. 0 where no face; the mask bit carries absence |
| face presence | `face_present` | 1 | fraction of video frames with a face |
| head | `head_deg`, `head_xyz` | 6 | normalised per vendor over present frames (§3.2). Live: the engine's per-person calibration (M1) |
| voice | `voice` (VOICE_COLS, including `vad_live`) | 9 | the live voice features. NaN → 0 after the mask bits are taken |
| voice mask bits | from `voice` | 2 | f0 finite; any audio hop in the frame |
| Mimi codes | `mimi`, first 8 codebooks (configuration: 8 or 32) | 8 ints | causal: the last 80-ms code frame complete by the frame's end. −1 → padding |
| live word emissions | `stt_word_emits` (clipped to 3) | 1 | the live recogniser's emissions, about 0.57 s after speech |
| live text | the 64-d embedding of the last **live** utterance, built from `stt_words` (§3.2) | 64 | the same MiniLM and the same frozen 64-d PCA the engine uses (engine/boundary/embed.py). Fallback configuration: released `text_last` delayed by `text_lag_s` (default 1.5 s ≥ the p90 emission delay 0.75 s plus a segmenter margin) |
| new-text bit | 1 when the live text changed in this frame | 1 | |

### 2.2 Targets only (never inputs)

| Target | Why it is not an input |
|---|---|
| `speech` = VAD ∪ timed words (D154) | released Silero VAD and forced-aligned words: offline, and they look slightly ahead |
| `word_onsets` | released WhisperX word starts: offline, about 0.5 s ahead of live |
| released text segments (for the words group) | released segment ends; live text arrives later |
| `vad` (released) | redundant with `speech` as a target (CCEA2 EA2-m3); used only in evaluation |
| `face_present` | not a target: forecasting it would forecast the tracker (CCEA2 EA2-m3). It is the mask |

### 2.3 Known inputs κ_t (shared by the core and the decoder; 14 numbers)

- `vad_live` of both people (2, continuous).
- **Live turn phase**, computed causally from the live VAD only:
  - s_p(t) = 1[vad_live_p(t) ≥ 0.5];
  - `who_live` one-hot of (none, her, him, both) (4);
  - `floor_live` one-hot of (none yet, her, him) (3), the last sole speaker;
  - log(1 + seconds since `floor_live` changed) (1).
  
  This is `words.turns` applied to live masks instead of the offline ones. `silence_kind` is excluded, because it looks ahead (it is decided by who speaks next). `bc_a` and `bc_b` are excluded, because they name an act.
- Both people's face presence (2).
- Gap flag (1).
- log δt (1), the elapsed time since the last processed frame.

Seat roles are relative: "her" and "him" are fixed per stream by the iterator (§3.3). The offline `who`, `floor` and `silence_kind` are kept in the cache only for the T4 evaluation.

### 2.4 Never read, by input, target or weight

- Annotations (1P/3P: text labels of states, Principle 1).
- Every stream in the A13 denylist (emotion scores, valence and arousal tokens; never fetched).
- BFI-2 scores.
- Prompt texts and `ipc_a` / `ipc_b`.
- Relationship labels. They are allowed only as evaluation strata.
- SwiftF0 and iris points, which are not live yet (M9).
- Imitator reference streams. They are allowed only in QC filtering.

### 2.5 Her own side live (M10), kept open

- In training both people are humans, so her inputs take the observed form.
- Live, her own face is rendered and her words are known before they are spoken.
- The configuration `own_privileged` (default off) would later feed her intended act or words in place of the observed ones. Training with it on needs her stream in that form, which Seamless does not have. It is listed, not designed.

---

## 3. The session cache and the stream iterator

`Windows` cannot chain a session's interactions (CCEA2 F1–F3): it cuts each interaction into windows, drops the tail, visits shards in shuffled order, and has no future beyond the window for targets. The cache and the iterator replace it for training. Both read only what loader.interaction() already produces.

### 3.1 What the cache reads, and the grouping

- **Input.** Every finished shard, through `shards.iter_samples` → `loader.interaction(s)`, once. This is the loader's own alignment, so parity with the tested code is kept.
- **Kept splits.**
  - `official_split = train`, for training;
  - `eval_disjoint` dev and test, for selection and the final test;
  - `v3_split` is kept in the index for the alternative evaluation.
- **QC filter at build time, recorded, not silent.**
  - Drop interactions with `audio_silent` in either person, or with N < 600 frames.
  - Keep a list of what was dropped, with the reason.
  - Interactions shorter than 60 s are **not** dropped otherwise (F1). They are chained like the rest.
- **Grouping.**
  - A session is the key (vendor, session, sorted pair of persons) from `meta.index`. Requiring the same persons guards against a session field that holds more than one pair.
  - Within a session, person slots are aligned by person id, not by A/B. A is the lower file id, which in Seamless is the lower participant id for both of a session's interactions, but the cache checks this and swaps if needed.
- **Order.** None is stored, because none exists (spec §1.3).

### 3.2 Layout, shapes and size

One directory, memory-mapped. N_tot is the total number of frames over kept interactions, about 1.45·10⁸ (4,016 dyad-hours × 36,000 frames per hour).

| File | Shape and type | Content |
|---|---|---|
| `cont.f16` | [N_tot, 2, 68] float16 | per person: face_bs 52, face_present 1, head_deg 3, head_xyz 3, voice 9. NaN kept, as fp16 NaN |
| `codes.i16` | [N_tot, 2, 8] int16 | Mimi codebooks 0–7, −1 kept (configuration: 32 codebooks, [N_tot, 2, 32]) |
| `ev.u8` | [N_tot, 2, 4] uint8 | speech, vad (released), word_onsets (clipped to 255), stt_word_emits |
| `turn_off.i8` | [N_tot, 3] int8 | offline who, floor and silence_kind (evaluation only) |
| `txt_live.i32`, `txt_rel.i32` | [N_tot, 2] int32 | index of the last live utterance (the live-rebuilt table) and of the last released segment ended by the frame's end; −1 before the first |
| `utt_live.f16` | [U_live, 64] float16 | 64-d embeddings of live-rebuilt utterances, with an end time per row |
| `seg_rel.f16` | [U_rel, 64] float16 | 64-d embeddings of released segments (from `text.parquet`'s 384-d MiniLM, through the engine's frozen PCA). Optionally the 384-d version as well |
| `index.parquet` | one row per interaction | key, frame offset, N, session key, persons (slot order), official_split, v3_split, eval_disjoint, label, vendor, relationship (evaluation strata only), QC flags |
| `stats.json` | | normalisation statistics (below), the git revision of the loader, and the PCA file's digest |

- **Size.** 2 × (136 + 16 + 4 + 8) + 3 ≈ 331 bytes per frame, so about 48 GB. With all 32 Mimi codebooks, about 62 GB. The text tables are under 1 GB at 64-d (about 4 GB with 384-d kept).
  - This matches CCEA2's estimate of about 65 GB once its 110 values per person are counted.
  - An NVMe disk is needed. RAM is not, because the iterator reads by memory map.
- **Live-rebuilt text.**
  - Group each person's `stt_words` (emission times) into utterances at pauses of at least `utt_gap_s`. That value is set to the endpointing rule the live engine uses for his utterances, read from the engine at build time; this file does not choose it.
  - Normalise with the live ASR normaliser, embed with MiniLM, and project with the engine's frozen 64-d PCA.
  - Stamp each utterance with the emission time of its last word.
  - This needs the MiniLM model already on the home desktop. The operator's model downloads were approved (Q34 item 4). Nothing is downloaded by this specification.
- **Normalisation** (F6).
  - Means and SDs come from train-split frames only.
  - For face and head channels, only frames with `face_present` > 0 are used. For each voice column, only finite values.
  - head_xyz and energy_db are normalised **per vendor**, because the camera and microphone rigs differ (seamless-spec M1, M4). Configuration `norm_scope`: global | per vendor (default) | causal per person (an exponential running median and spread with a 60-s time constant, which is closest to the engine's live calibration).
  - Standardised values are clipped to [−8, 8].
- **Build cost.** CPU-bound. loader.interaction's f0 median loop runs once per frame. Build in parallel over shards (one process per core) and write by offset. Expect hours, not days, on a 16-core desktop. This is not measured.

### 3.3 The stream iterator (specification)

**Streams.**
- A stream is one session, chained.
- At each epoch, the interactions of a session are put in a fresh random permutation, seeded by (seed, epoch, session).
- One **gap step** is inserted between consecutive interactions:
  - inputs are zero;
  - all mask bits are 0;
  - the gap flag is 1;
  - δt_gap is drawn log-uniform on [10 s, 600 s] (configuration `gap_dt`: sampled (default) | a fixed value | a learned scalar).

  The true gap is not released, so a range is trained rather than one guess. Entrants without a time input still see the gap flag and log δt in κ.
- Roles: each stream gets "her" = one of its two persons at random, per epoch.
  - Two-seat candidates run both seats in the same pass.
  - The common loss uses her seat's code (§1).
  - Over epochs, each person is "her" about half the time.
- Training uses only the train interactions of a session. Evaluation streams chain only eval interactions of eval sessions.

**Batch.**
- B parallel stream slots (B = 256 for fixed-state entrants, 64 for a growing store).
- Each slot runs its stream to the end, then takes the next session from the epoch's shuffled session list, with `reset = 1` on its first step (the vectorised-environment pattern). An epoch ends when the session list is exhausted; the last partial slots are padded with `valid = 0`.

**Chunks.** Truncated back-propagation over L = 600 processed steps (configuration 256–1200). The state is carried across chunks and detached at chunk boundaries. Whole-session entrants (§5.3) take the whole stream instead.

**Yield per chunk** (shapes; B slots, L processed steps, Λ = τ_max/0.1 = 300 lookahead frames):

```
x        [B, L, 2, 68]  f16   standardised inputs, NaN -> 0 (after mask bits are taken)
mbits    [B, L, 2, 4]   u8    face_present>0, f0 finite, audio present, new live text
codes    [B, L, 2, 8]   i16   Mimi codes (-1 = pad)
emit     [B, L, 2]      u8    stt word emissions
txt      [B, L, 2, 64]  f16   live text embedding (zeros before the first utterance)
kappa    [B, L, 14]     f16   known inputs (§2.3), her-relative
dt       [B, L]         f32   seconds since the previous processed step (0.1, 0.2, 0.3, or δt_gap)
reset    [B, L]         bool  first step of a new session: the entrant zeroes or initialises its state here
valid    [B, L]         bool  0 on padding
fidx     [B, L]         i64   global frame index of each processed step (−1 at gap steps)
tgt_buf  [B, L_raw+Λ, 2, 69+64+1] f16  targets of the frames this chunk spans plus Λ lookahead, with the
                              interaction-end mask applied (m = 0 beyond the end of each frame's own interaction)
```

**Leak test (run once, before any training).** For random chunks, permute every frame after step t in the source arrays and check that x, mbits, codes, emit, txt and kappa up to step t are bit-identical. This catches any input that reads ahead: the released text, the turn features, a mis-set lag.

### 3.4 Targets from prefix sums (exact, O(1) per sample)

- On the GPU, per chunk, form the prefix sums P_y = cumsum(m ⊙ y) and P_m = cumsum(m) along the frames of `tgt_buf`, separately per interaction segment.
- For a processed step at frame k and horizon n = τ/0.1 frames, set a = k + ⌈n/2⌉ and b = k + n. Then:
  - y(t, τ) = (P_y[b] − P_y[a]) / (P_m[b] − P_m[a]);
  - m(t, τ) = 1[P_m[b] − P_m[a] ≥ ½ (b − a)];
  - for n = 1, a = k and b = k + 1.
- Words: y is the embedding of the first released segment that ends in (a, b]. m = 0 if none ends there.

### 3.5 Pseudo-code of one training step (any entrant)

```
for chunk in SessionStreams(cache, split="train", B, L, seed, epoch):           # §3.3
    e    = E_in(chunk.x, chunk.mbits, chunk.codes, chunk.emit, chunk.txt)          # [B,L,2,128] shared encoder
    r, S = entrant(e, chunk.x, chunk.mbits, chunk.kappa, chunk.dt, chunk.reset, S) # [B,L,d_r]; state S carried
    S    = detach(S)
    mu, ls = W_z(r).chunk(2, -1)                                                   # [B,L,64] each
    z    = mu + exp(ls) * randn_like(mu)
    tau  = sample_log_uniform(B, L, n_tau=4, lo=0.1, hi=30.0)                      # [B,L,4]
    Y, M = targets_from_prefix_sums(chunk.tgt_buf, chunk.fidx, tau)                # [B,L,4,2,F'], masks
    out  = D(z[:,:,None].expand(-1,-1,4,-1), chunk.kappa[:,:,None].expand(-1,-1,4,-1), phi(tau))
    L_pred = masked_nll(out, Y, M).sum(-1).mean()                                  # formula 1
    L_kl   = clamp(kl_std_normal(mu, ls), min=0.01).sum(-1).mean()                 # per-dim free bits
    L_nce  = info_nce(mu[:, ::5], his_future_2s(chunk), shifts=8, batch_negs=8)    # real run only
    loss = L_pred + beta * L_kl + alpha * L_nce + entrant.extra_loss()             # formula 2 (+ logged extras)
    loss.backward(); clip_grad_norm_(params, 1.0); opt.step(); opt.zero_grad()
```

---

## 4. Frame-rate dropout

The cache is on a 100-ms grid. Live, the Mac runs faster (30 Hz) and irregularly. A candidate's claim that one set of weights runs at any frame rate is untrained unless training varies δt (CCEA2 F8; CCEA1 EA3-S2).

- **Per chunk and per stream, draw a decimation k ∈ {1, 2, 3}** with probabilities (0.6, 0.25, 0.15). Draw independently a jitter drop: each remaining frame is skipped with probability 0.02.
- **A processed step aggregates what it skipped** (configuration `drop_mode`):
  - `aggregate` (default): the inputs of a processed step are the presence-weighted means over the frames since the last processed step, as a slower tick would see them. Codes take the last complete code frame, and emissions are summed.
  - `snapshot`: only the current frame is used.
- **δt** is the true elapsed time (0.1·k, or longer after a jitter drop).
- **Targets do not change.** Horizons are in seconds on the 100-ms grid, so a forecast made at a processed step is scored against the same future at every rate.
- **Equal budgets.** The same dropout schedule (same seed) is used for every entrant. Steps are counted in processed steps, and frames seen are equal across entrants.
- **Faster than 10 Hz is not trained by this.** Two configurations cover live parity:
  - `live_tick = 100 ms` (default for evaluation claims): the engine aggregates its 30-Hz inputs into 100-ms frames, as the loader does, and steps the operation every 100 ms.
  - A native-rate cache variant (33-ms frames rebuilt from the per-frame video timestamps and the 100-Hz voice) at about 3× the size, used only if a candidate must step at 30 Hz.
  
  Which tick the engine uses is an engineering choice for the build, not an operator switch, and not decided here.
- **Evaluation at δt ∈ {0.1, 0.2, 0.3} s and with irregular drops** is part of §6.1.

---

## 5. Entrants: shared parts, baselines, nesting

### 5.1 Shared by every entrant (not counted in the core budget)

| Part | Shape | Parameters |
|---|---|---|
| E_in, per person | Linear(68 + 4 + 16 + 1 + 32 → 128) + LayerNorm, applied to both persons with shared weights | ≈ 15.9 k |
| Mimi embedding | 8 tables of 2048 × 16, summed → 16 | ≈ 262 k |
| text projection | 64 → 32 | ≈ 2 k |
| code head W_z | d_r → 128 (μ, log σ) | d_r·128 + 128 |
| decoder D | MLP (64 + 14 + 16 → 256 → 256 → 2 × (69 means + 67 log-variances + 64 word means) + 2 word log-variances), GELU | ≈ 0.21 M |
| contrast | P 69 → 64, W_c 64 × 64 | ≈ 8.5 k |

A candidate may read the standardised raw features x and the masks directly, as EA3 writes f into its map and EA1 forms innovations. A candidate may also keep its own decoder for its own extra terms. The common loss always goes through W_z and D, so the head is never what is being compared (CCEA2 EA1-m8).

### 5.2 Core budget

- The **core** is everything between E_in and W_z.
- Every entrant's core has **1.0 M ± 10 % parameters**. Candidates scale their widths (EA3's K and C, EA1's n, EA2's d_h and d_k) to meet it.
- Live state bytes are reported next to the parameters, not matched. A growing store and a fixed map are compared at equal parameters, and their state sizes are shown.
- A second, optional comparison at **equal live state bytes** applies to fixed-state entrants only. For example, Gated DeltaNet and Mamba-2 sized to EA3's 16 k state numbers.

### 5.3 General baselines (all with state carried across chunks and across a session's interactions)

| Baseline | Configuration at about 1.0 M core parameters | State carried | Training form |
|---|---|---|---|
| **GRU** | 1 layer, hidden 512, input [e_her; e_him; κ] (270) | h [512] | sequential, fused cell (cuDNN) |
| **Mamba-2 (SSD)** | 2 layers, d_model 256, d_state 64, expand 2, head dim 64, log δt appended to the input | conv state and SSM state per layer | chunked scan with initial and final states passed between chunks |
| **Gated DeltaNet** | 2 layers, d_model 256, 4 heads, head dim 64 | one 64 × 64 matrix per head per layer | chunkwise WY form with initial and final states |
| **Whole-session Transformer** | causal, 3 layers, d_model 160, 4 heads, FlashAttention, rotary positions on elapsed seconds (so dropout and gaps are positions in time) | the whole session (up to about 25 k steps) | one forward per session. The upper bound for recall; its live cost grows without bound |
| **Transformer-XL control** | the same weights, segment 600 steps plus a cached previous segment | the previous segment's keys and values | the same truncation as the recurrent entrants. It separates recall from full-session credit assignment (§9, risk 6) |
| **Floors** (evaluation runs of the best entrant, not separate training) | his stream removed; his stream shifted by 30 s; interactions reset (no chaining) | — | — |

Two seats are a candidate's structure, not a baseline's. Baselines read both people from one state. Their forecasts of both people come from the same code z through D, as every candidate's do.

### 5.4 Each candidate's own nesting baseline

Each one is an exact special case selected by a flag in the candidate's own code, with the same parameters (± the removed ones). The decision rule (§6.5) compares the candidate with this baseline first.

| Lineage (EB slot) | Nesting baseline | Further ablations, pre-registered by the candidate's file |
|---|---|---|
| EA3 → EB1 (elastoplastic map) | **Gated DeltaNet in two seats**: τ → ∞ (decay λ) and τ = 0 (decay γ), error against the decayed map (CCEA1 EA3-m1) so the reduction is exact | ℓ1-prox only (S ≡ 0); write gain fixed; ζ = 0 if the EB1 design has the consolidation leak |
| EA1 → EB5 (two-seat SSM) | **the scannable selective-SSM ablation**: Δ and λ from the input only, no bank, normalised gain (a two-seat LRU or Mamba-like recurrence) | constant radius; C = 0 (seats uncoupled) |
| EA2 → EB2 (store of lived futures) | **J2**: causal attention whose values are the H-frame futures, a FIFO window of the same N, no bias dynamics, no learned eviction | same-time values (a Memorizing-Transformer-like store); bias dynamics off |
| EB3 (map of lived futures) | EB1 with an immediate next-frame write (no delayed write), and EB1 + J2 | horizon of the delayed write fixed |
| EB4 (complementary pair) | each half alone (EB2's store; EB1's map), and the pair with transfer off | transfer one-way only |

### 5.5 The interface each entrant implements

```
class Entrant(nn.Module):
    d_r: int                                          # width of the read vector
    def init_state(self, B) -> State                  # zeros or a learned initial state (W_0, prior slots)
    def forward(self, e, x, mbits, kappa, dt, reset, S) -> (r [B,L,d_r], S)
        # must apply reset per slot at step granularity; must not read anything at step > t to produce r_t
    def extra_loss(self) -> Tensor                    # 0 for baselines
    def logs(self) -> dict                            # mechanism-alive statistics (§6.2)
```

---

## 6. Metrics, seeds, the learnability gate, the run plan and the compute budget

### 6.1 Metrics (all on held-out eval streams, with z = μ)

- **Selection and test sets.**
  - Selection on `eval_disjoint` dev streams. The final test on `eval_disjoint` test streams, scored once.
  - Before any training, count from `index.parquet` alone the eval sessions with at least 2 interactions. If they are fewer than 60, use `v3_split` test sessions for the persistence metric as well, and say so.
- **Primary:** L_pred in nats per frame per channel, for each group (face, head, voice, timing, words), each person (her, him), and each horizon bin (0.1–0.3, 0.3–1, 1–3, 3–10, 10–30 s). A fixed grid of 20 horizons replaces sampling at evaluation.
- **Persistence:**
  - L_pred by interaction index k in the chained stream (k = 1 … 9+). Because the order is random, k means "after k − 1 other conversations of this pair".
  - The **carry gain** is the same weights evaluated reset at every interaction minus chained, on k ≥ 2.
  - Each eval session is evaluated in two random orders. The difference between the orders is reported as order sensitivity.
- **Contingency gap (evaluation only):** L_pred of both people's real futures with his input stream shifted by 30 s within the session (wrapping), and replaced by another session's stream, minus the real run. Reported per person and per group.
- **Contrast accuracy:** top-1 of the InfoNCE scorer on held-out streams.
- **Rate and dimensionality:**
  - mean KL per frame (the bottleneck's rate);
  - the participation ratio (Σλ)²/Σλ² of z's covariance, and of the core state where it is a vector or a matrix (flattened);
  - the share of z dimensions above the free-bits floor.
- **T4 turn test (CCEA3 G1.2; X1 T4).** Both are measured on eval streams, with probes fitted on dev and scored on test. They are evaluations only and drive nothing.
  - (a) The R² of a linear probe from z to the offline turn one-hots (`who`, `floor`, `silence_kind`). It should be low, because turn phase is given.
  - (b) Label-free k-means (k = 32) on z: the mutual information of the cluster with offline turn phase, against its mutual information with session identity and with position in the interaction.
- **Calibration:** coverage of the central 80 % interval per Gaussian group.
- **Frame-rate robustness:** L_pred at δt = 0.2 s, at 0.3 s, and with 10 % irregular drops, against 0.1 s.
- **Handle evaluations (§7.4):** draft ranking and snippet relevance, label-free.
- **Cost:**
  - wall time per epoch and peak GPU memory;
  - state bytes after one session and after 10 h of chained streams;
  - live µs per frame on the Mac, measured later by the operator's build.

### 6.2 Mechanism-alive logs (per entrant, every 1,000 steps)

- State norm: max and mean, per stream, against stream length. A growth above 10× over the longest stream fails the gate.
- Gradient norm per parameter group.
- KL per dimension.
- Candidate-specific: EA3's share of saturated entries and the plastic write size; EA1's bank-contact share and the spectral radius of the stacked seat transition; EA2's store size, the read entropy, the largest single read weight (collapse detector) and the mixture weight ω.

### 6.3 Seeds and confidence

- A seed fixes initialisation; a separate data seed fixes session order, role assignment and dropout. **All entrants share the data seeds.**
- The gate uses 1 seed (the GRU uses 2, to measure noise).
- Full runs use 1 seed for every passing entrant, and **3 seeds** for the two best candidates, their nesting baselines, the GRU, and the best of Mamba-2, Gated DeltaNet and the Transformer-XL control.
- Confidence intervals come from a person bootstrap (1,000 resamples of eval persons, with their sessions) on the seed-averaged metric.

### 6.4 The learnability gate (before any full run)

- **Data.** 2 % of train sessions (about 140 sessions, about 80 dyad-hours, about 2.9·10⁶ frames).
- **Budget.** 2 GPU-hours or 3 passes, whichever comes first. Learning rate: the better of {10⁻³, 3·10⁻⁴}, chosen on dev, for every entrant.
- **Pass conditions.** All three must hold:
  - **Stable:** no NaN, and the state-norm condition of §6.2 over the longest chained stream.
  - **Competitive:** dev L_pred at 0.5–3 s is not worse than the GRU's by more than the spread between the GRU's two seeds.
  - **Alive:** the candidate's own mechanism statistic is neither stuck at 0 nor stuck at 100 % (for example, saturated share, bank contact, or store reads beyond the most recent 60 s).
- **Bottleneck check in the gate.** β ∈ {0, 10⁻², 10⁻¹} for the GRU only. The β used for all entrants is the largest one that costs no more than 1 % of the GRU's dev L_pred. This keeps β from being tuned for a candidate.
- An entrant that fails stops there, and the report says which condition failed.

### 6.5 Decision rule (pre-registered)

- A candidate counts only if it beats **its own nesting baseline** (§5.4).
- The test metric is L_pred at horizons 2–30 s on interactions k ≥ 2.
- The margin must exceed both twice the across-seed SD and the bootstrap 95 % half-width.
- Otherwise it is scored as that baseline, as EA3 already proposes.
- Each candidate's ablation predictions, written in its own file before training, are checked as pre-registered, with no rewording afterwards.

### 6.6 Run plan and compute budget (one home desktop GPU)

**Assumptions.**
- One consumer GPU with about 24 GB and about 80–160 TFLOP/s bf16 peak; the plan scales linearly with the real numbers.
- A 16-core CPU, 64 GB RAM, and 0.5 TB of NVMe for the cache and checkpoints.
- The common settings for every entrant:
  - AdamW, lr from the gate, cosine decay with 1,000 warm-up steps, weight decay 0.01 (not on initial states such as W_0);
  - gradient clipping at 1.0;
  - bf16 matrix products, with fp32 states and fp32 softmax logits.

**Throughput reasoning (estimates, not measurements).**
- One epoch is about 1.4·10⁸ frames, about 1.0·10⁸ processed steps after dropout.
- **Sequential entrants** (EA1, EA3, EB-lineage cores, the GRU): steps ÷ B sequential steps per epoch. At B = 256 that is about 4·10⁵ steps. At 3–8 ms per fused forward and backward step (torch.compile or a short Triton kernel, CUDA graphs per chunk), that is **0.4–1 h per epoch**.
- **Growing store** (EA2 lineage) at B = 64: about 1.6·10⁶ steps at about 5–15 ms each, so **2–7 h per epoch**.
- **Chunk-parallel entrants** (Mamba-2, Gated DeltaNet, Transformer-XL): FLOP-bound at about 6 × 1 M parameters × frames ≈ 10¹⁵ FLOP, so well under 1 h per epoch.
- **Whole-session Transformer**:
  - Attention: about 7,000 sessions × 3 layers × (2.5·10⁴)² × 160 × 2 × 3 ≈ 6·10¹⁶ FLOP.
  - Projections: about 10¹⁵ FLOP.
  - **About 1–2 h per epoch** at realistic FlashAttention efficiency.
- **Decoder and loss** (4 horizons per step, about 0.2 M parameters): about 6 × 0.2 M × 4 × 10⁸ ≈ 5·10¹⁴ FLOP per epoch. Negligible.

**Plan.**

| Phase | What | GPU-hours |
|---|---|---|
| 0. Preparation (once) | build the cache (CPU, hours); live-rebuilt text (MiniLM on GPU); normalisation statistics; counts of eval sessions; the leak test (§3.3); unit tests of the iterator (masks at boundaries and gaps, the reset pattern, dropout aggregation) | ~2 |
| 1. Gate | up to 3 candidates + their 3 nesting baselines + GRU (2 seeds) + Mamba-2 + Gated DeltaNet + Transformer-XL + whole-session Transformer; 2 learning rates each, 2 h cap; plus the β check | ~25–30 |
| 2. Full runs, 1 seed | every passing entrant, one epoch of equal frames | ~20–40 |
| 3. Seeds | 2 more seeds for the two best candidates, their nesting baselines, the GRU and the best general baseline | ~25–45 |
| 4. Evaluation | chained and reset; two orders; shifted partner; T4 probes; frame-rate set; handle evaluations (§7.4) | ~5 |
| **Total** | | **~80–120 GPU-hours, about 4–5 days of one GPU** |

A second epoch for the final two candidates and their nesting baselines adds about 10–20 h, if phase 3's curves are still falling.

---

## 7. The handle to Claude, per EA candidate

### 7.1 What Principle 4 and the existing route allow

Principle 4: Claude never reads the state as numbers or words, and the state reaches Claude only by changing how it processes. K9 (constraints.md, kept by the 2026-12-01 annotations) says this influence is:
- **selection**, at most log K nats per resampled block;
- plus **composition of the context from verbatim spans only**.

The engine already has routes of exactly those kinds, built and reviewed under the approved text (engine/README.md, M6 and M8):

- **R1, draft selection.**
  - The warm pool (`pool_size` 3) drafts in parallel.
  - The scorer interface (engine/omega/scorer.py) returns one number per draft's first sentence, and the winner is the argmax. That is at most log₂ 3 ≈ 1.6 bits per turn.
  - The world model behind it is not built, so today every draft scores 0.
- **R2, snippet choice.**
  - At most 3 verbatim lines of earlier transcripts are chosen by a relevance number minus age (engine/omega/retrieval.py). The number never reaches Claude.
  - This applies only if `send_snippets` is on. It is bounded by `feature_retention_days` and `keep_slot_snippets`.
  - Relevance today is `RetrievalQuery`, untrained (0), over a key e[64] (engine/memory/retrieval_index.py).
- **R3, timing.** When a draft is requested and when the chosen reply plays. Today this is driven by his turn end and the scoring deadline.
- **Not a handle:** the Marker (from the innate template, with silence rounded to 5 s), the window rule, and the model, effort and pool switches.

**Nothing below proposes text, and nothing below decides `send_snippets`, K9, Q36 or K4.**
- Each form is a function from a candidate's state to the one number an existing interface already takes.
- Whether any form is wired, with which quantity, is the operator's.
- Any route that would need new fixed text is described only as the operator's to approve, and none is proposed. For example: a second, appraising Claude pass; a line telling Claude how to use the snippets; or a fork line keyed to her state. The history of such routes is in report.md (rounds CF, CG, CN, CT–CV).

### 7.2 Three forms that every candidate can supply, given the common harness

- **R1-habit (draft score from her own forecast of her own words).**
  - score(d) = log p_θ(e(d) | z_t, κ_t, τ = τ_next)_{her, words}.
  - e(d) is the draft's first sentence through the same MiniLM and 64-d PCA as the live text.
  - The likelihood is the words head of D trained in L_pred (`text_target` on), at her own next-segment horizon τ_next (the decoder's forecast of when her next segment ends, or a fixed 2 s; a build choice).
  - This picks the draft most like what her present state forecasts she says. That is her habit prior π₀ (§1.2), moved by whatever has changed z.
  - It scores nothing about him.
  - **Excluded deliberately:** scores built from the forecast of his face, voice or words after the draft. Those would value her acts by their forecast effect on him. That is the territory of `seek.forecast` and L27, and Principle 6 forbids optimising his expressions. They are not proposed.
- **R2-code (snippet relevance from the state's own code).**
  - At each end of a transcript line the engine stores (this is the existing `TranscriptText`), store beside it, as a recorded data field, the candidate's code at that moment: c_j = (μ_{t_j}, σ_{t_j}) of z. That is 64 + 64 fp16, never sent anywhere.
  - Relevance is rel_j = −½ Σ_d (μ_{t,d} − μ_{j,d})² / (σ²_{t,d} + σ²_{j,d}): the overlap of the present predictive code with the code at the time the line was said.
  - The existing slope by age is left as it is.
  - This replaces only the untrained key e[64] and `RetrievalQuery` (which reads body quantities that Seamless cannot train). Its effect is about log₂ C(n, 3) bits per call, carried as verbatim past text.
- **R3-hazard (timing).** h_t = the decoder's forecast of her own `speech` fraction over (t, t + τ] at τ = 0.5 s. It is a learned turn-taking read with no hand rule: on Seamless it is the population's timing given her state. It could set when the pool is asked to draft, within the existing deadlines. Whether the wire may carry calls that her state, not his turn end, times is the open K9/Q36 placement recorded in rounds CU–CV. It is described, not proposed for wiring.

### 7.3 Per candidate: what of its state could be offered, and in what form

| Candidate | Its lasting state | Best-suited handle, and its form | What it adds over §7.2 | Under K4's stricter readings |
|---|---|---|---|---|
| **EA1** (two-seat innovation SSM; EB5) | z ∈ ℂ^{256} and bank p ∈ ℝ^{64} per seat; nothing content-addressed | **R2-code** with z from LayerNorm([Re z; Im z]) of her seat; R1-habit; R3-hazard | Two scalar reads, the clock Δ̄_t and the innovation size ‖e_t‖ (CCEA3 G2). They fit no existing interface except as modulators of R3's timing, so they are evaluation reads only, not offered. The bank p is silent by design (CCEA1 S3 repair) and is not offered either | e_t is surprise about him, so every handle reads his face through it. The `K4_reading` shadow computes the handle from a run with his face and voice rows masked from e and from the seat-of-him input (about 2× the forward cost) |
| **EA2** (store of lived futures; EB2) | the store of slots (key input u_j, value Y_j, bias b_j) and h | **R2-store:** each slot keeps, as recorded data, pointers to the transcript lines that overlap its value window (τ, τ + H], that is, the words that followed that lived moment. Relevance of a line = Σ_j r^{her}_{t,j} · 1[line ∈ slot j], with r the her-seat read weights already computed in eq. 1. **R1-store:** the draft's embedding scored under the recalled words component of the slots' values, when values include the words block | Recall keyed by her state selects the verbatim words that followed moments like this one in her own life (CCEA3 G2). It is the most literal "state changes what Claude sees" of the three, and it is still selection of verbatim spans only. Slot pointers to lines past retention go dead unless `keep_slot_snippets` keeps them; that bound is the operator's | Slot values hold his futures, and his-seat reads use his features. Under a strict reading the her-seat read weights must come from keys whose inputs mask his face and voice rows (the `K4_reading` configuration of CCEA3 EA2-S3), and values keep only her half for R1-store |
| **EA3** (elastoplastic map; EB1, EB3) | the map M = W₀ + W + S; keys k^∘, q^∘ | **R2-key:** store the her-seat key k_j at each line's end (a recorded field). Relevance = q_tᵀ k_j, which with EB1's sparse non-negative keys is the overlap of context slots. Optionally weighted by the plastic write size ‖shrink(E, τ)‖ recorded at t_j, which favours lines said at moments that changed her lastingly. **R1-habit** through the map's forecast of her own words: the decoder's words head reading [M k; M q] | The plastic write size is a read of the operation (C4), not a variable. It marks what living kept, so it can rank what Claude is shown without any number reaching Claude | His surprises write M. The shadow map, with β^• = 0 on his face and voice rows (CCEA3 EA3-S2's `K4_reading`), gives keys and forecasts for the handles under strict readings. It costs one more map of 16 k numbers |
| **Joins** (EB3, EB4) | as their parts | inherit their parts' rows: EB4's store supplies R2-store, its map R1-habit | — | as their parts |

### 7.4 How the handles are evaluated on Seamless (label-free; nothing about Claude is run)

- **Draft ranking (R1).** At each end of person A's released segment in interactions k ≥ 2:
  - rank A's real next segment embedding against 7 distractors (A's segments from other sessions, and A's own segments from elsewhere in the session) by score(d);
  - report top-1 accuracy, and its difference between chained and reset streams.

  A handle that carries lasting state ranks better when chained.
- **Snippet relevance (R2).** At the same moments:
  - choose 3 lines from earlier interactions of the session by rel_j;
  - report the mean cosine between the chosen lines' embeddings and the real next segment of either person;
  - compare with recency (the current default with relevance 0) and with random choice.
- **Timing (R3).** The Brier score of h_t for her speech onset within 0.5 s, against the population base rate.
- **Strict-K4 variants.** The same three, computed from the shadow runs, report what each reading costs in these numbers. No reading is chosen.

---

## 8. Configurations (nothing decided)

**Operator's, or adjacent to an operator's open question.** Each is trained across its range where that is possible, so that whatever the operator chooses was seen in training (CCEA3 EA3-S3's logic).

| Configuration | Range | What it touches | Training default |
|---|---|---|---|
| `k4_reading` | as trained, or condition-only (his face and voice rows masked from every write and evidence path, kept as conditioning), or shadow (handles and writes from a run without them) | K4 and its readings | sampled per stream: as trained 0.5, condition-only 0.25, shadow 0.25 for the candidates that define the paths; baselines are trained once, with his stream removed reported as a floor |
| `w_other_face` | weight of his face, head and voice groups in L_pred ∈ {0, 1} | whether population pretraining with recorded partners' faces as targets falls under a reading of K4 (not decided here) | 1, with both groups always reported separately so either reading can be scored |
| `self_write` | her-seat write factor ∈ [0, 1] | ϑ_N-adjacent (whether need-driven acts may be remembered as hers), live | sampled uniform per stream, fed to the candidate as an input (CCEA3 EA3-S3) |
| `gap_dt` and long-gap clock | sampled, fixed or learned | `own.time`, `mourn.drains` (how absence ages her) | sampled on [10, 600] s; nothing beyond a session is trainable |
| handle wiring (§7) | none, or R1, R2 or R3 forms per candidate | `send_snippets`, K9, Q36 | none |
| `own_privileged` | off or on | M10 | off |

**Harness settings (training choices, not switches):** τ_max, n_τ, β, λ_fb, α, the negatives, `text_target`, `text_input` (live-rebuilt or delayed released) and `text_lag_s`, `norm_scope`, `drop_mode`, the decimation probabilities, L, B, the Mimi codebooks, the cache rate, and `utt_gap_s` (read from the engine).

---

## 9. Risks of the harness itself, each with a repair

1. **Random order invents a time structure that is not there.** The carry gain across interactions could come from sharing a pair and a day, not from any order.
   - *Repair:* that is what it measures, and it is reported as "after k − 1 other conversations of this pair". Order sensitivity (two orders) is reported. No claim of temporal ordering is made.
2. **The bottleneck collapses or does nothing.**
   - *Repair:* free bits; β chosen on the GRU only (§6.4); the rate and the share of active dimensions reported per entrant; β = 0 kept as an ablation for the final two.
3. **The InfoNCE term is too easy.** Same-stream shifted futures differ in slow drift that his own past already predicts.
   - *Repair:* the shifts start at 5 s and the batch negatives come from other people; the term is auxiliary (α = 0.1). Contingency is judged only by the shifted-partner evaluation, never by the training term.
4. **Per-vendor normalisation lets z learn the vendor.**
   - *Repair:* report a probe of vendor from z (evaluation). If it is high, switch `norm_scope` to causal per person, which is also the closest to live.
5. **Live text rebuilt from STT differs from the engine's real utterance segmentation.**
   - *Repair:* `utt_gap_s` is read from the engine. The fallback is the delayed released text. The leak test and a parity check on the operator's own clips (open question 3 of research/data-prep) cover the rest.
6. **The whole-session Transformer gets full-session gradients while recurrent entrants are truncated at 60 s.** This is unfair in credit assignment, not in memory.
   - *Repair:* the Transformer-XL control with the same truncation separates the two. The whole-session Transformer is labelled an upper bound, not a live candidate.
7. **A 1.0 M core budget may be too small or too large for one kind.** For example, EA2's parameters are mostly in its encoder, and its capacity is in the store.
   - *Repair:* equal parameters plus reported state bytes. The optional equal-state comparison applies to fixed-state entrants. A 4 M scaling point applies to the final two if phase 3 leaves budget.
8. **Frame-rate dropout cannot train ticks faster than 10 Hz.**
   - *Repair:* the default live tick of 100 ms. The native-rate cache variant exists if a candidate must step at 30 Hz (§4).
9. **Few eval sessions with several interactions.**
   - *Repair:* count before training (§6.1). Fall back to the `v3_split` test, and report the person-bootstrap width so that a null result is read as a lack of power where it is one.
10. **The handle evaluations (§7.4) use the speaker's own next words as the target.** On Seamless that rewards predicting the population's next line, not anything about Claude.
    - *Repair:* report only the chained-minus-reset difference as evidence that the handle carries lasting state. Nothing about how Claude would respond is claimed or tested here.

---

## Summary

- **One loss for everyone.** A masked joint likelihood of both people's 69 channels (plus optional words) at continuous horizons from 0.1 to 30 s. It reads a shared stochastic 64-d code through a shared decoder conditioned on live turn phase, plus a VIB bottleneck with free bits, plus InfoNCE on the real run only.
- **Live parity.** Inputs are only what the Mac computes live (live VAD, STT emissions, Mimi codes, STT-rebuilt text). Offline VAD, words and segments are targets only.
- **A session cache** of about 48 GB on a memory map, grouped by (vendor, session, persons). It is chained in a fresh random order each epoch with sampled gap steps, read by a B-slot stream iterator with resets, 600-step chunks and a 30-s target lookahead from prefix sums. A leak test runs before training.
- **Equal terms for every entrant.** Frame-rate dropout (k ∈ {1, 2, 3}, jitter, aggregation). A 1.0 M core budget. GRU, Mamba-2, Gated DeltaNet, a whole-session Transformer and a Transformer-XL control, plus each candidate's exact nesting baseline. A gate of 2 GPU-hours per entrant, 3 seeds for the finalists, and a pre-registered decision rule. About 80–120 GPU-hours on one desktop GPU.
- **The handle to Claude.** Every candidate can drive, without text or numbers, the three existing interfaces (draft score, snippet relevance, timing) from its own code. EA2's store gives the most literal one: the words that followed similar lived moments. All wiring stays with the operator, under `send_snippets`, K9, Q36 and K4.
