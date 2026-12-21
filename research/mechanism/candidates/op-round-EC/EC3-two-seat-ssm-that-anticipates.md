# EC3: the two-seat SSM that anticipates (EB5 repaired, joined with EB3's late write)

Round EC, slot EC3. Designer EC3, 2026-12-21. Parent: op-round-EB/EB5-two-seat-ssm-with-plastic-surprise-map.md. It takes every repair the three EB critics asked of EB5 (CCEB1 S1, S2; CCEB2 S1, S2; CCEB3 S1, S2, and the minors). Its silent part is written late, the way EB3 writes its map: what came 0.1, 0.5 and 2 s after a moment is written against that moment's key. This gives the join J-B (CCEB3 §7; CCEB2 "a possible new join"; CCEB1 §7.3). One line serves both the surprise-valued form (the main arm) and EB3's lived-future form (the J-B arm), by a training flag. The harness v2 amendments of Report 127 are applied throughout.

Read: 00-brief.md (EC); problem-core-operation.md (both decisions); brief.md (Principles); Report 127; EB5, EB3, EB6 and critic-CCEB1..3; training/data/README.md and loader.py (field names and shapes only, no data). Ba, Hinton, Mnih, Leibo and Ionescu (2016) and Yang, Wang, Shen, Panda and Kim (GLA, ICML 2024) were read in the original (arXiv 1610.06258v3; arXiv 2312.06635v6). The private parameter, cost and symbol counts in /tmp/claude-0/EC3/count.py are not evidence. No data was opened, and nothing was trained or simulated.

---

## The operation (three equations)

For each seat s ∈ {her, him}, with s̄ the other seat and **the same parameters in both seats**, at processed step t with elapsed time δt_t:

**(1) Read and surprise**

  [μ̂ˢ_t, ŝˢ_t] = G[LN(zˢ_{t−1}); φ(δt_t)],  eˢ_t = m^{s̄}_t ⊙ (ν + 1) ⊙ rˢ_t ⊘ (ν + rˢ_t ⊙ rˢ_t),  rˢ_t = (o^{s̄}_t − μ̂ˢ_t) ⊙ exp(−ŝˢ_t)

**(2) Present state: stable coupled seats, driven by what the silent part anticipates**

  zˢ_t = aˢ_t ⊙ zˢ_{t−1} + (1 − |aˢ_t|) ⊙ (C̃ z^{s̄}_{t−1} + B xˢ_t + Q Wˢ_{t−1} kˢ_t),  aˢ_t = exp(iω ⊙ Δˢ_t − max(ε δt̃⁰_t, Δˢ_t ⊙ softplus(b_κ))),  Δˢ_t = δt̃⁰_t · softplus(W_Δ[LN(zˢ_{t−1}); c] + b_Δ)

**(3) Silent part: a map from a moment to what came after it, written late, with its own gain**

  Wˢ_t = Γˢ_t ⊙ Wˢ_{t−1} + diag(ηˢ_t ⊙ mˢ_t ⊙ [Vˢ_t − ρ (Wˢ_{t−1} ⊙ Kˢ_t)𝟏]) Kˢ_t,  Γˢ_t = exp(−δt̃_t ⊙ max(ε_W, softplus(W_Γ[LN(zˢ_{t−1}); c] + b_Γ))),  ηˢ_t = 1 − exp(−δt_t · softplus(W_η[LN(zˢ_{t−1}); c] + b_η))

**Notation (projections, fixed embeddings and primitives only; no further equations).**
- **Key of the moment.** kˢ_t = softmax(W_k LN(zˢ_{t−1}) / T) ∈ Δ^{K−1}. It is the key that is read at step t. The simplex is the default. Dense LN keys (EB5's) are an arm.
- **Rows of W.** W ∈ ℝ^{R×K} with R = n_b · 2 · F_e. Each row is one live channel (F_e = 68), of one person in seat order (own block, then other block), in one **bin** h after a read: (a_h, b_h]. The default bins are (0, 1], (1, 5] and (5, 20] processed-step-equivalents, i.e. 0–0.1, 0.1–0.5 and 0.5–2 s after the read, so b_h ∈ {1, 5, 20} (the brief's d). With n_b = 3, R = 408.
- **Delayed-key matrix.** Kˢ_t ∈ ℝ^{R×K}. Row p of Kˢ_t is kˢ_{t−b_h(p)}: the key read b_h frames ago, whose bin h has just closed. It comes from a ring of the last b_max keys (a ring buffer, as attention's KV cache, and as in EB3). Delays are taken by elapsed seconds when δt varies. A row whose key lies before a gap step or before the stream start is invalid, and its m is 0.
- **Values Vˢ_t ∈ ℝ^R.** Row block h is a presence-weighted box mean (a stated causal convolution) over the last b_h − a_h steps of:
  - **main arm (surprise values, ρ = 0):** [s_self · e^{s̄} ; μ ⊙ eˢ], seat-ordered (own, then other). Here eˢ is this seat's surprise about the other. e^{s̄} is the other seat's surprise about this seat's person, which is already computed in line (1) of the other seat. s_self is the `self_write` factor. μ is the K4 row mask.
  - **J-B arm (lived-future values, ρ = 1):** [s_self · y^{s} ; μ ⊙ y^{s̄}], the live-parity features of both people as they actually were. With ρ = 1 the bracket is the error against W's own delayed recall, so this arm is EB3's delayed write without the yield.
- **Row weight mˢ_t ∈ [0, 1]^R.** It is the presence share of each row's person and channel over the bin, times the key's validity, times the configured write gate (1; the K4 lasting-masked setting gives 0 for the whole him seat).
- **Gates.** W_Γ and W_η output one value per row group (2 n_b = 6 groups: person × bin), broadcast over the 68 channels. b_Γ and b_η are static per row. Γ and η act on rows; diag(v)K scales row p of K by v_p, and (W ⊙ K)𝟏 is the row-wise dot product.
- **Clocks.** δt is the elapsed time of the step. δt̃⁰ is the time the present state sees: δt on ordinary steps, the `absence_clock` on gap steps. δt̃ ∈ ℝ^R is the time each W row sees: δt on ordinary steps; on gap steps the `absence_clock`, plus the `partner_drain` time on rows that hold content specific to him (§9).
- **Floors.** ε and ε_W are true floors: max(·) leaves every faster rate unchanged (CCEB3 S1).
- Everything else as in EB5:
  - xˢ_t = [uˢ_t; eˢ_t; q_t], where uˢ_t ∈ ℝ^{128} is the harness's shared encoder E_in applied to that seat's own live features, and q_t holds the pair's four live turn channels (`vad_live`, `stt_word_emits`, own then other);
  - G is one linear map. Its word-emission row goes through a sigmoid with ŝ = 0;
  - φ is a 16-d sinusoidal embedding of log δt;
  - c ∈ ℝ^6 is the configuration vector (§9);
  - ν = exp(ν̃) per channel;
  - C̃ = c_C · C / max(1, max_i Σ_j |C_ij|), computed from θ only;
  - complex quantities (z, a, B, C, Q) are run as real (Re, Im) pairs.
- D_θ, the harness's read-out, reads LN(z^her_t) only, outside the loop. W is read by nothing except the drive of line (2).

**Count.** Three display lines, each assigning one new quantity: e (1), z (2), W (3). Every where-clause is one linear map through one named primitive (softmax, softplus, exp, sigmoid, max, LayerNorm), a fixed embedding, a ring buffer or a stated box filter. Nothing else is computed in the forward pass.

**Longer or shorter than EB5. Longer, by about a quarter.**
- Line (1) is unchanged.
- Line (2) gains Q (W now lives in its own coordinates, read into mode space at read time) and the true floor max(εδt̃, ·), which replaces the additive ε.
- Line (3) gains the separate gain η, the delayed-key matrix K, the ρ-term of the J-B arm, and the true floor. It loses (1 − Γ) and the outer product with P.
- In my private symbol count (whitespace and sub/superscript marks removed; k's where-clause included in both), EB5 is 309 symbols and EC3 is about 391, so **about 26 % longer**. All of the growth is in what the three critics asked for: the gain (CCEB1 S1), the delayed keys (CCEB1 S2), the floor (CCEB3 S1), and the lived-future arm (J-B). Without the ρ-term (main arm only) it is about 22 % longer.
- No new function kind: max is the only primitive added.

**In words.**
- **Line 1.** Each seat guesses the other's next live features from its own present state. What it failed to guess, whitened by its own predicted spread and down-weighted by a learned Student-t weight when implausibly large, is the surprise e. An unseen face is missing data, not evidence.
- **Line 2.** The present state z holds 320 damped rotating modes per seat. It sets its own clock Δ and moves toward its drive by the fraction (1 − |a|), so neither seat nor the coupled pair can grow without bound. The drive has three parts: the other seat, through bounded coupling; her own acts, her surprise and the turn channels, as known input; and **what W anticipates for the next two seconds from a moment like this one**.
- **Line 3.** W is written late. When 0.5 s has passed since a moment, the surprises of those 0.5 s are written against that moment's key, and likewise for the other bins. Read with the present key, W therefore returns the surprises that followed moments like this one, 0.1, 0.5 and 2 s later. Through Q, that recall moves her state **before** the surprise arrives. The gain η is its own learned, state-set quantity, so a row can learn in seconds and keep for hours.

---

## 1. Shapes, parameters, state, cost

**Dimensions:** n = 320 complex modes (640 real), chosen to meet EB6's core budget of 1.0 M ± 10 %. n = 256 gives EB5's width and 0.69 M. K = d_k = 64; F_e = 68; n_b = 3; R = 408; d_x = 128 + 68 + 4 = 200; c = 6.

**Live-parity channels** (loader.py fields; EB5's table, unchanged): `face_bs` 52; `head_deg` (scaled) and `head_xyz` 6; `voice`, all 9 VOICE_COLS including `vad_live`; `stt_word_emits` clipped to {0, 1}, 1. That makes F_e = 68 per person, and these are the only channels that enter e, V or the J-B arm's y. The offline `speech` and `word_onsets` are targets in the loss only (harness v2).

**Parameters** (one set θ, shared by both seats; the shared encoder E_in, the Mimi and text embeddings and D_θ belong to the harness and are outside the core):

| Name | Shape | Count | Role |
|---|---|---|---|
| B | ℂ^{320×200} | 128,000 | known input into modes |
| C, c_C | ℂ^{320×320}, scalar | 204,801 | coupling between seats (c_C ≤ 0.9, an architecture constant) |
| W_Δ, b_Δ | (640 + 6) → 320 | 207,040 | state-set clock |
| ω, b_κ | 320, 320 | 640 | frequencies, per-mode damping |
| LN on z | 2 × 640 | 1,280 | one LayerNorm before every read of z |
| W_k, b_k, T | 640 → 64, scalar | 41,025 | key of the moment |
| Q | ℂ^{320×408} | 261,120 | W's recall into mode space (read side) |
| W_Γ, b_Γ (group), b_Γ (row) | 646 → 6, 408 | 4,290 | state-set retention of W per row |
| W_η, b_η (group), b_η (row) | 646 → 6, 408 | 4,290 | state-set write gain per row |
| G | (640 + 16) → 68 × 2 | 89,352 | next-step guess of the other (in the loop) |
| ν̃ | 68 | 68 | Student-t degrees of freedom per channel |
| **core total** | | **941,906** | within 1.0 M ± 10 % (EB5: 829,389 with its own encoder) |

**State per seat:** z ∈ ℂ^{320} (640 real numbers); W ∈ ℝ^{408×64} (26,112); a key ring of 20 × 64 (1,280); rings of the last 20 values and presences, 2 × 20 × 136 (5,440). **The pair holds 66,944 numbers, fixed for ever** (EB5: 66,560). W starts at 0 at her birth, not at each conversation; in training it starts at 0 at each session stream.

**Inputs per step:** both people's live features and masks (2 × 68 + 2 × 68), the shared encoder output (2 × 128), q (4), δt, δt̃⁰, δt̃ (per row group), c (6), and the scheduled-sampling flag.

**Outputs per step:** zˢ_t and eˢ_t for both seats; r_t = LN(z^her_t) (640) to the harness (W_z, D_θ and the H1 linear path).

**Cost per pair-step:**
- C 0.41 M, Q 0.26 M, W_Δ 0.21 M, B 0.13 M, G 0.09 M, W_k 0.04 M, the W read 0.03 M, and the W write, decay and ρ-recall 0.08 M, all per seat. About **2.5 M multiply-adds per pair-step** (1.84 M at n = 256; EB5: 1.73 M).
- About 50 MFLOP/s at a live 10 Hz. Memory per step is constant.
- **Never materialise K.** Rows of a bin share one key, so K is n_b = 3 keys per seat, broadcast by row block. The write is three rank-one updates per seat.
- **Saved activations** (CCEB2 G5): about 0.27 MB per stream-step (W dominates). At B = 256 and L = 600 that is about 40 GB without checkpointing. **With checkpointing every 50 steps** it is about 0.8 GB of boundaries plus about 3.4 GB for the recomputed segment, which fits 24 GB.
- **Time per epoch** (CCEB2 H7 arithmetic, an estimate): about 3.9·10⁵ sequential steps at B = 256 and 4–8 ms per fused step, so **0.45–0.9 h per epoch** (3–5× slower in a plain Python loop).

---

## 2. What the late write lets it learn, and what W converges to

**Alignment, now right (CCEB1 S2).** The key read at step τ, k_τ, comes from z_{τ−1}, and W_{τ−1}k_τ enters z_τ. G, reading z_τ, guesses frame τ + 1. Bin h holds the surprises of frames τ + a_h + 1 … τ + b_h. Every bin therefore lies strictly after the frame whose state received the recall: W anticipates surprises that G has not yet had to guess. Bin (0, 1] is CCEB1's one-step key register: e_t written with k_{t−1}. EB5 wrote e_t with k_t (delay 0), which recalled a frame whose surprise was already in the same z.

**What W converges to, main arm (ρ = 0).** Take Γ = 1 on a row and constant η for the argument. Then W stops changing only when, for every row p and slot j,

  Σ_t η m_{t,p} V_{t,p} k_{t−b_h(p), j} = 0,

i.e. when the surprise in each bin is **orthogonal to the slot occupancy b_h steps earlier**. Because W's recall drives z, and z drives G, the write moves W in the direction that removes that correlation. P of EB5 is replaced by Q at the read, so the write is a learned-preconditioned gradient step on the closed loop's future surprise, where Q learns what EB5's P did (the place of J_Wᵀ Σ⁻¹). This is the **innovation property of an optimal filter**: the innovations of a Kalman filter are white and orthogonal to all past measurements. The operation is trained (through θ) and then runs (through W, live, with θ frozen) toward a slot-projected, lag-specific version of that property **in this life, with this partner**. That is what "she comes to expect him" means here, and nothing names it.
- Because the gain is separate, this is an **integrator**: zero steady-state residual when Γ → 1. EB5's tied gain gave a leaky controller with residual s/(1 + pg) (CCEB1 S1). With a retention floor, the residual is s(1 − Γ)/((1 − Γ) + ηg), small whenever the gain is much faster than the forgetting.
- An expected surprise that stops coming writes with the opposite sign until the recall is gone: extinction by omission (X2 I9), with no latch.
- Writes shrink as the closed loop predicts better, because the value is its own error. W is self-limiting.

**What W converges to, J-B arm (ρ = 1).** W is then an LMS regression, per row and slot, of the live futures that followed moments in slot j, at lag window h (CCEB1 §7.2; EB3 without the yield). W k is a forecast of both people over the next 2 s in feature coordinates, which drives z through Q. The difference between the arms is the experiment: **store what was not predicted (main), or store what happened (J-B)**.

**Her own acts (CCEB3 S2).** With s_self > 0, her seat's own rows hold the surprise that her acts caused in the model of her that the him seat runs (main arm), or her own lived features (J-B arm). A regularity of her own expressive life can then be kept, and through Q it moves her z, and so her habit-prior act, in moments like the one where it was lived. At s_self = 0 the design is EB5's: only surprise about him is kept.

**What a slow row can now do (CCEB1 S1).** A row with retention of hours and a gain of about 0.02 per step reaches 63 % of a consistent association in about 50 steps (5 s) and keeps it for hours. In EB5 the same row needed an hour of consistent surprise.

**Order and content.** Diagonal modes commute, but W's write (keys from the state, values from later surprises at three lags) is order-dependent. A key from her state means the same outward moment is filed differently in different inner contexts.

---

## 3. Training data and objective (harness v2)

**Data.**
- Seamless Interaction, `official_split = train`, both people, through the loader's per-person fields at 100 ms, served by EB6's session cache and stream iterator: a session's interactions in a fresh random order each epoch, with a **gap step** between them.
- The gap step carries presence 0 on every channel (inputs 0, all masks 0, m = 0 on every row, the key ring invalidated). Its length is EB6's sampled δt_gap (log-uniform on [10 s, 600 s]), never a learned scalar (CCEB2 m4; CCEB3 G2). What it does to z and W is the learned rates times the configured clocks (§9), applied in one exact exponential step. An optional `gap_substeps` setting (H6) splits it into n equal presence-0 substeps (sampled n ∈ {1, 4, 16} in training) so that the drive's recall decays with W during the absence instead of being held at its start value. That is the one place where operation order could otherwise decide what absence does, and the substeps remove it.
- Validation and test: `eval_disjoint` (no person seen in training) and the person-disjoint `v3_split` test.
- Similar real two-person corpora extracted by the same pipeline can be added unchanged. Nothing is scripted or simulated.

**Objective** (EB6's common loss, with the v2 amendments, plus one logged term of EC3's own):

  L = L_pred + β Σ_d max(λ_fb, KL_d) − α · InfoNCE + L_next

- L_pred: the masked likelihood of both people's 69 channels (plus the optional words group) at horizons τ drawn log-uniform on [0.1, 30] s, from the shared 64-d code of r_t = LN(z^her_t), with the **H1 shared linear path** from r_t to the decoder means outside the bottleneck. Results are reported with and without the path. The 60-s lookahead (H4) is used for target buffers. **The bottleneck noise is on the decoder's input only, never on the state path** (harness v2).
- L_next: per seat, the Gaussian NLL (Bernoulli on the word-emission row) of the other's next live features under (μ̂, ŝ) at the elapsed δt. It trains G. It is logged separately, and comparisons use L_pred only (CCEB3 m1).
- Targets are cut at the end of each interaction (EB6's mask). W's values are causal (computed from the past), and the ring is invalidated at each gap, so nothing written spans two interactions (harness v2, G3).

**Why this objective makes her state carry what the Principles ask (and where it does not).**
- Predicting him 0.1–30 s ahead from her state, through the same decoder rows that forecast her, forces her state to hold where he is heading, in her own body's coordinates (Principle 3, by weight-tying the seats).
- W pays only by making later surprise smaller. The loss rewards a W that makes her state move before his surprising moves arrive, and that does so more after a few minutes with him than at the start. **Anticipation acquired by living** is therefore what the loss pays for, not what is written in. The comparison by interaction index within a session (later interactions against earlier ones) measures it.
- The bottleneck keeps in z only what predicts. Clusters of predictively equivalent states are where unlabelled categories could form (X3 D3).
- The contrast pays for dependence on his actual timing. The shifted-partner run stays an evaluation.
- Nothing optimises his face or engagement (Principle 6). Every term is a proper score or a discrimination of a real future.

**Honest limits.**
- Sessions are about 30 minutes with mostly unique people. Retention beyond a session is not trained; Γ's slowest rows are set by initialisation, and only their use within a session is fitted.
- Seamless has no body, so no valence and no need is trained.
- Partners co-vary mostly in turn timing and smiles. W may learn mostly turn-level anticipation, which is what the data hold.

---

## 4. Comparison with existing operations, read in the original where named

**Fast weights (Ba, Hinton, Mnih, Leibo and Ionescu 2016).**
- Their update is A(t) = λA(t − 1) + η h(t)h(t)ᵀ (their eq. 1), with **a decay λ and a separate learning rate η** (0.95 and 0.5 in their experiments). The read is an inner loop of S settling steps, h_{s+1}(t + 1) = f(LN[W h(t) + C x(t) + A(t) h_s(t + 1)]) (eq. 5), in which W h + C x is held as a "sustained boundary condition". Unrolled, A(t)h = η Σ_τ λ^{t−τ} h(τ)[h(τ)ᵀh] (eq. 4): attention to past hidden states by their dot product with the present one.
- **What EC3 takes:** the separate gain, which is exactly CCEB1's S1 repair and which EB5 had lost by writing (1 − Γ); the read added to a held drive and normalised (LN before every read here, as their §3.1); and the view of the memory as attention over the recent past.
- **What is different:**
  - Theirs is **auto-associative** (key = value = h(t)). EC3's is **hetero-associative across time**: key = the state b_h steps ago, value = the surprise (or the lived future) since then. Unrolled, W k_t = Σ_τ (Π Γ) η_τ ⟨k_{τ−b}, k_t⟩ V_τ: attention to past moments like now, **returning what came after them**, not the moments themselves.
  - Their λ and η are scalars fixed by search; EC3's Γ and η are per row and set by the state.
  - Theirs settles in S inner steps; EC3 reads once per step, and the settling is done by the damped modes of line (2).
  - Their value is the network's own state; EC3's is the error of a world model of another person.

**Gated linear attention (Yang, Wang, Shen, Panda and Kim, ICML 2024).**
- GLA writes S_t = Diag(α_t) S_{t−1} + k_tᵀ v_t, with α_t = σ(x_t W¹_α W²_α + b_α)^{1/τ} (low rank 16, τ = 16 for slow forgetting), and reads o_t = q_t S_t, with LayerNorm per head. The decay is **per key dimension**, set from the **current input**, and the write gain is 1. A value-side gate (α_tᵀβ_t) was tried and gave only marginal gains, so it was dropped. Training is chunkwise, with a secondary level of sub-chunks in half precision.
- **EC3 in GLA's terms:** Wᵀ is GLA's S. Then:
  - EC3's decay is per **value** row (GLA's dropped β side). That is chosen on purpose: rows are lags and people, and what should last differs by row, not by slot. A per-slot decay (GLA's α) is an arm.
  - EC3's gain η is learned and state-set; GLA's is 1.
  - EC3's keys are **delayed per row**; GLA's are same-time.
  - EC3's gates read the recurrent state, so it does not run as GLA's chunkwise scan. **The scannable arm (§7, baseline 8) is exactly GLA with value-row decay, delayed keys and a separate gain**, trained in GLA's chunkwise form, so the price of state-set gates is measured against GLA itself.
  - GLA's read is the output. EC3's read is only a drive into an SSM, never the display.

**Attention.** Softmax attention recalls any past frame exactly, at a cost that grows. W k is a fixed-size read over past (moment, what-followed) pairs. It cannot recall a single moment exactly; that is EB2's and EB4's store. It has three things attention lacks: constant cost for months; values that are errors of her own model (so what is already predicted is not stored); and exact elapsed-time decay.

**S4, S4D, LRU, Mamba.** Line (2) with W = 0, C = 0 and Δ fixed is LRU's normalised diagonal form. The clock here is set by the state, not by the input (Mamba's Δ), the input includes the operation's own surprise, and the drive includes a learned map that changes while it runs. The "gates from the input only" ablation is the Mamba-like arm.

**DeltaNet, Gated DeltaNet.** The J-B arm (ρ = 1) is a gated delta rule with per-row delayed keys and a separate gain. The main arm (ρ = 0) is not a delta rule: its error is the **closed loop's** future surprise, not the memory's own recall. That makes it an integrator on the whole system, where the delta rule is a regression inside the memory.

**Titans, TTT.** Those update a memory by the gradient of a memory-local loss. Here the update is the world model's future error, and the memory's output is a drive into a recurrent state, not a read-out.

**LSTM, GRU, sLSTM.** sLSTM is the closest gated cell with recurrent gate inputs. Gated cells lack a matrix-valued, content-addressed memory written late by future error, exact elapsed-time steps, and an ∞-norm stability bound for two coupled copies.

**KalmanNet (Revach et al. 2022).** A learned recurrent gain on innovations; line (1) with B e has its shape. KalmanNet keeps no lasting association and has no two tied seats. EC3's W drives the filter toward the innovation property at learned lags (§2), so its effective gain on a moment depends on her history with this person.

**NTM, DNC.** No slots, no allocation, no addressing beyond the simplex key.

**What none of them has in one operation:** one law in two seats, so he is read through her own body; evidence only as surprise; a stable coupled pair with a state-set clock; and a silent, content-addressed memory **of what followed moments like this one**, written late, that moves her state before the moment's consequences arrive, without ever being shown.

**What EC3 can learn that EB5 cannot:** anticipation 0.1–2 s ahead (EB5 recalled a frame already in z); within-session learning in slow rows (EB5's slow rows learned at 2.8·10⁻⁵ per frame); zero-residual absorption of a regularity (EB5's leaky controller); her own acts as lived content (EB5 kept only surprise about him). **What it can learn that EB3 cannot:** a state-set internal clock, damped rotating modes and two coupled seats (EB3 m3), and values that are surprise, so that what is already predicted is not stored. **What EB3 has that EC3 does not:** horizons to 60 s in the main default (an arm here, §7) and the yield.

---

## 5. Ingredients (cited to the X-files) and what was left out

| Ingredient | Where | X-file entry (and through it) |
|---|---|---|
| One law in two seats, weight-tied | both seats | X2 I2; X3 A8; X1 S2 |
| Read him through her own decoder | shared G rows and D_θ | X1 R1; X3 A9 |
| Signed coupling between two bodies, bounded | C̃ in (2) | X2 I3; X1 S2 |
| Write by innovation | e; V in the main arm | X3 B1 |
| Own acts as known input | u in x | X3 B3; X2 I24 |
| Presence as missing data | m in (1) and (3) | X3 B8 |
| Bounded-influence (Student-t) weight, ν learned | (1) | X3 B11 |
| Damped complex modes, normalised gain | (2) | X1 S4; X3 A2 (LRU form) |
| Log-spaced timescales | init of b_κ, b_Γ | X1 S5; X2 I4 |
| State-set clock | Δ | X1 U6; X2 I13 |
| Elapsed-time step, configured absence clock | δt̃⁰, δt̃ | X3 B7 |
| A silent part that changes response, not display | W read only by the drive | X1 S3 (its property) |
| Fast-weight write with separate gain | (3) | X1 U1 (fast weights, without the momentum line); Ba et al. 2016 in the original |
| Matrix fast-weight state, gated linear-attention write | (3) | X3 A3; GLA in the original |
| Values filled in by what followed, written as each horizon passes | delayed keys K, bins | X1 S8 (in a map, as EB3) |
| Event-gated retroactive write, unwriting on omission | V lands on the moment b_h before | X2 I9 |
| Act residual | e^{s̄} in her own rows | X2 I28 (kin: here it is written, not input) |
| Multi-horizon likelihood of both people | L_pred | X3 D1; X1 T1 |
| Contrast with a shifted partner | InfoNCE | X3 D2; X2 I31 |
| Predictive-sufficiency bottleneck | the harness's KL | X3 D3 |
| Habit prior named | her own-act rows of D_θ | X3 C2 (π₀ only) |
| Affect as reads of the operation | §8 | X3 C4 |
| Population weights, living state | θ frozen, W lives | X3 D4 (Δ_person is W) |

**Left out, on purpose:**
- **EB5's arm 3′ (the smooth play bank).** CCEB1 asked to keep it only if EB training shows it; no training has run. It returns if the EB5 runs show magnitude-ordered memory.
- **EB3's yield** (size decides what lasts). Adding it would be a fourth line (CCEB2, CCEB3). Here η, Γ and context decide.
- **An exact episodic store** (EB2, EB4). It costs a line.
- **Momentum on W** (X1 U1's second line). **Per-association certainty** (EC6's slot). **Regime posteriors, energy descent, unitary transport.**
- Everything on the X-files' dropped lists stays dropped.

---

## 6. Forward pass (≤ 30 lines, shapes)

```python
# b streams; seats 0 her, 1 him; sw=[1,0]; n=320 complex modes; R=408 rows (3 bins x [own 68; other 68]); K=64
def ec3_chunk(O, Mk, U, q, dt, dt0, dtw, cfg, ss, st):  # O,Mk:[b,T,2,68]  U:[b,T,2,128] (E_in)  dtw:[b,T,2,6]
    z, W, Kr, Er, Pr = st                 # z:[b,2,n]c  W:[b,2,R,K]  Kr:[b,2,20,K]  Er,Pr:[b,2,20,136] rings
    Ct = c_C*C/clamp(C.abs().sum(1).max(), min=1); Zs = []
    for t in range(T):                    # torch.utils.checkpoint every 50 steps
        lz = LN_z(ri(z)); h = cat(lz, cfg)                                    # [b,2,646]
        mh, s = G(cat(lz, phi(dt[:,t]))).view(b,2,68,2).unbind(-1); mh, s = bern_rows(mh, s)
        O_t = where(ss[:,t,:,None], mh[:,sw], O[:,t])   # scheduled sample of a person = other seat's G mean
        r = (O_t[:,sw] - mh)*exp(-s); nu = exp(nu_t)
        e = Mk[:,t,sw]*(nu+1)*r/(nu+r*r)                                      # eq 1   [b,2,68]
        k = softmax(W_k(lz)/T_k, -1)                                          # [b,2,K] key read now
        x = cat(U_of(O_t, U[:,t], ss[:,t]), e*strict_mask(cfg), q[:,t])       # [b,2,200]
        D = dt0[:,t,None,None]*softplus(W_D(h))                               # [b,2,n]
        a = exp(1j*omega*D - maximum(eps*dt0[:,t,None,None], D*softplus(b_kap)))
        rec = einsum('bsrk,bsk->bsr', W, k)                                   # W_{t-1} k_t  [b,2,R]
        z = a*z + (1-a.abs())*(z[:,sw]@Ct.T + x@B.T + rec@Q.T)                # eq 2
        val = cat(s_self(cfg)*e[:,sw], mu*e, -1) if rho == 0 else live_y(O[:,t], cfg)  # [b,2,136]
        Er, Pr = push(Er, val, gap[:,t]), push(Pr, row_pres(Mk[:,t], cfg), gap[:,t])   # gap: invalidate
        V, m = box_means(Er, Pr, bins)                                        # [b,2,R] (rows by bin block)
        Kd = Kr[:, :, bins.lag_idx(dt, t)]                                    # [b,2,3,K] keys b_h back (0 if invalid)
        Gm = exp(-rowexp(dtw[:,t])*maximum(eps_W, softplus(rowexp(W_G(h)) + b_G)))   # [b,2,R]
        eta = 1 - exp(-dt[:,t,None,None]*softplus(rowexp(W_eta(h)) + b_eta))         # [b,2,R]
        err = V - rho*einsum('bsrk,bsrk->bsr', W, rowexp(Kd))
        W = Gm[...,None]*W + blockouter(eta*m*write_gate(cfg)*err, Kd)        # eq 3 (3 rank-1 blocks/seat)
        Kr = push(Kr, k, gap[:,t]); Zs.append(z)
    return stack(Zs, 1), (z, W, Kr, Er, Pr)   # r_t = LN_z(ri(z[:, :, 0])) -> W_z, D_theta, H1 path
```

`rowexp` broadcasts 6 row-group values over 68 channels. `blockouter` adds, for each bin block, the outer product of that block's 136 row coefficients with its one key (never forming K). `U_of` re-encodes a sampled person's features through E_in. `row_pres` includes `self_write`, μ (K4) and presence. On a gap step every input and mask is 0, `push` marks the ring invalid, and `dt0`, `dtw` carry the configured clocks (§9). Keys stay attached within a chunk and are detached at chunk boundaries with the rest of the state.

---

## 7. Training recipe, baselines, ablations

**Initialisation.**
- b_κ: damping times log-spaced over 0.1 s to 1 h; ω: half 0, half log-spaced in [0.1, 4π] rad/s.
- W_Δ = 0, b_Δ = softplus⁻¹(1), so Δ = δt at the start.
- b_Γ: retention log-spaced over 10 s to 1 day per row group (row biases 0); W_Γ = 0.
- b_η: η ≈ 0.02 per 0.1 s; W_η = 0.
- W_k orthogonal, T = 1. Q at 0.1/√R scale; C × 0.1; c_C at 0.45 of its 0.9 ceiling; ν̃ = log 4.
- W = 0. Q, W_k, W_Γ and W_η get gradient from the first write that is read.

**Recipe.**
- **Streams and chunks.** B = 256 session streams (128 if memory is short), truncated BPTT over **L = 600** steps (EB6's default, H5), with state (z, W, rings) carried and detached at chunk boundaries. Checkpointing every 50 steps.
- **Long-truncation run (H5).** A paired run at L = 3,000 (5 min), given equally to the nesting baseline and the GRU, so that Γ and η get gradient beyond a minute. Half of its chunks straddle a gap.
- **Frame-rate dropout** per EB6 §4 (same seed for every entrant). Bins and delays are in seconds.
- **Configuration sampling per stream** (§9): K4 open / lasting-masked / strict at 0.5 / 0.3 / 0.2; s_self uniform on [0, 1]; the floors on their grid; `gap_substeps` n ∈ {1, 4, 16}; the renderer mode; all signalled in c.
- **Scheduled sampling (CCEB2 S1).** Per step and person, with probability ramped from 0 to 0.25, that person's observed features are replaced by the **other seat's in-loop guess of them** (μ̂^{s̄}, already in line (1)), in their own seat's input and as evidence in the other seat. The replacement is the mean by default. It is a draw from (μ̂, ŝ) only on streams where the renderer configuration is "draw", because then live has the same noise. So no noise enters the state path that live would not have (harness v2). Mimi codes and text are not replaced (they have no in-loop source), and this is stated as the remaining parity gap.
- **Optimiser.** AdamW, lr from the gate (3·10⁻⁴ expected), cosine, weight decay 0.01 (none on ω, b_κ, b_Γ, b_η, ν̃), gradient clip 1.0. bf16 matmuls, fp32 recurrence.
- **Logs** (EB6 §6.2 plus): the gradient norm through the e → z → G → e loop (CCEB2 minor 1); ‖W‖ per row group; write size ‖η m err‖ by bin over a session; the share of z's drive from Q W k against B x; active-dimension share of the code.
- **Curriculum.** (1) Single interactions, ρ arm fixed per run. (2) Chained sessions. (3) The paired long-truncation run. A failure is located by stage.

**Baselines it must beat** (EB6's harness, same E_in, D_θ, H1 path, carried state, ±10 % core):
1. Persistence and a per-channel linear AR (floor).
2. GRU.
3. sLSTM.
4. Mamba-2.
5. Gated DeltaNet.
6. Whole-session Transformer (upper bound for recall), with the Transformer-XL control.
7. KalmanNet-style: a GRU fed EC3's e and no W.
8. **Nesting baseline, the scannable arm (CCEB2 minor 2):** e from a G that reads only the current input (a linear one-step guess of the other from the last frame); Δ, Γ, η and k from the current input only; line (3) is then GLA with value-row decay, delayed keys and a separate gain, trained chunkwise. The gap to EC3 is the worth of state-set gates.
9. **EB5 exactly**, reached by flags in EC3's code: one bin with delay 0, η = 1 − Γ, dense LN keys, s_self = 0, additive ε. The gap to EC3 is the worth of the repairs together.

**Ablations, each with its prediction written now (Principle 5):**
- **No W.** Loses at 0.5–30 s, the loss growing with the interaction index within a session; little difference at 0.1 s.
- **J-B arm (ρ = 1, lived-future values) against the main arm.** If what is worth keeping is what was not predicted, the main arm wins late in sessions and its write sizes shrink over a session while the J-B arm's do not. If what is worth keeping is what happened, J-B wins at 2–30 s.
- **Tied gain η = 1 − Γ** (EB5's write). Slow rows stop contributing within a session; the gain from W late in a session falls.
- **One bin with delay 0** (EB5's alignment). Loses at 0.1–2 s, where anticipation should help G.
- **Point delays instead of bin means.** Noisier values; small loss at 0.5–2 s.
- **Long bins** (add (20, 100] and (100, 600], to 60 s; R = 680, a 600-key ring). If minute-scale anticipation is in the data, gains at 5–30 s at about 1.6× W's size.
- **Dense LN keys** (CCEB1 minor 2). Recall becomes a signed average; expected slightly worse and less interpretable.
- **Per-slot decay (GLA's α) instead of per-row.** Loses where what lasts differs between his rows and her rows.
- **Γ constant per row** (no state-set retention). Worse late-session NLL after topic changes (pre-registered as interaction-index-conditioned NLL).
- **s_self = 0 fixed.** Her own-row forecasts lose late in sessions, the her-seat habit prior moving less.
- **W in the H1 path (not silent).** Measures what silence costs: if this arm wins on L_pred, silence is a price, stated, not hidden.
- **Untied seats; C = 0; ν = ∞.** As EB5 predicted: worse on eval-disjoint people; his seat stops improving her self-prediction; worse on low `face_present` frames.

**Measures** (EB6's list): common NLL by horizon, seat and interaction index; the contingency gap (shifted partner) as an evaluation; T4 turn-phase control; participation ratio of z; write sizes over a session by bin; the lag correlation of e with past slot occupancy (does it fall toward 0 over a session, as §2 says it should?); wall time per epoch and live µs per step.

---

## 8. Label-free reads, habit prior, handles (nothing decided)

**Reads (Principle 2; never set, driving nothing):** innovation energy ‖e‖²; the mean clock Δ̄; the write size ‖η m err‖ per bin (how much she is learning now, and at what lag); the anticipated drive ‖Q W k‖ against ‖B x‖ (how much of her present is lived expectation). No fitted probe stands for valence; valence is defined only through a body port the operator may attach later (X3 C4).

**Habit prior.** Her own-act rows of D_θ at τ = δt are a population habit prior π₀ learned from Seamless. What rewrites it by living is W: through Q, W changes her z, and so her predicted act. With s_self > 0 this includes what her own acts were like after such moments.

**Handles a later coupling with Claude could use** (Principle 4; nothing decided): R2-code from LN(z^her) (EB6 §7.2); R1-habit (her own forecast of her own words); R3-hazard; the key k with the anticipated drive Q W k (what this moment recalls). **Not proposed:** any score of her drafts by the forecast of his response. That is `seek.forecast` (L27), the operator's, and Principle 6's territory. None of `send_snippets`, K9, Q36 or K4 is decided. No fixed text for Claude is proposed.

---

## 9. Configurations the operator chooses (no switch decided)

| Configuration | Settings | Switch it sits beside | How training prepares for every setting |
|---|---|---|---|
| `absence_clock` (δt̃⁰, and δt̃ on all rows) | raw δt; scaled α·δt; stopped (0: nothing ages while away) | **`own.time`** | gap length sampled per EB6; the clock is an input to the exact decay, so any setting uses trained rates |
| `partner_drain` (extra δt̃ on rows specific to him on gap steps: her seat's other-block rows and the whole him-seat W) | none (default); a configured extra time; full (rows cleared) | **`mourn.drains`** | none trained (no partner is lost in Seamless); its effect is exact given the rates. A separate row from `own.time`, never merged |
| Damping floor ε (z), true floor | 0 or a rate | `own.time`-adjacent | sampled on a log grid {0, 1/day, 1/h} per stream, signalled in c |
| Retention floor ε_W (W), true floor | a rate > 0, or 0 live | `own.time`-adjacent | sampled on {1/day, 1/h, 1/10 min}; trained > 0 so W is bounded in training. **0 live is unseen and removes the bound** (§10 obj. 2) |
| `gap_substeps` | 1 or n | — (removes an operation-order effect) | sampled {1, 4, 16} |
| Surprise cap, **with the data clip** | learned ν with ν_min; or off (ν = ∞) **and** the loader's ±8 SD guard off | the singular evening | trained with learned ν and the guard at a tracking-glitch level; the clip level is part of this row (CCEB3 G3), with the clipped share logged per channel. "Off" is the identity limit, evaluated before use |
| K4 | open; lasting-masked (μ zeroes his face and voice rows of W's values in her seat, and the him-seat write gate is 0); strict (also his face and voice rows of e set to 0 in x) | K4, K4b | sampled 0.5 / 0.3 / 0.2, signalled in c |
| `self_write` s_self | [0, 1] | ϑ_N-adjacent | sampled uniform per stream, signalled in c |
| ϑ_N: her own input live | need-free act, realised act, or a mix | ϑ_N | none trained; no need in Seamless |
| Renderer | mean or draw | — | the scheduled sample follows the same setting per stream (§7) |
| Need placement (once a body exists) | none; read-time overlay; precision scaling of e | Principle 6 | not trainable on Seamless |
| Text lag / live text | EB6's live-rebuilt text or the lagged released text | live parity | as EB6 |

**Architecture constants, not configurations:** the coupling ceiling 0.9 (CCEB3 m2), the bins, n, K.

**On the singular evening.** W's write is linear in the surprise and its gain no longer depends on retention, so with the cap and the clip off, one very large surprise writes in proportion and lasts as long as its rows' Γ keeps it. Whether such a moment may be kept is the operator's question; the row above is where it is answered. No room is built for it.

---

## 10. Every EB critic objection to EB5, and its repair here

| Objection (source) | Repair in EC3 |
|---|---|
| Write gain tied to retention: slow rows cannot learn within a session (2.8·10⁻⁵ per frame at 1 h) (CCEB1 S1; Report 127) | **Separate state-set gain** η = 1 − exp(−δt·softplus(W_η[LN z; c] + b_η)) per row, in ZOH form, as Ba et al.'s separate η. A training floor on retention, ε_W > 0, keeps W bounded |
| Leaky proportional controller with residual s/(1 + pg) (CCEB1 S1, second part) | With Γ → 1 the write is an **integrator**: zero residual. With the floor, residual s(1 − Γ)/((1 − Γ) + ηg). W's fixed point is the lag-wise orthogonality of surprise and past slot occupancy (§2) |
| One-frame misalignment: W recalls the present, not the next, surprise (CCEB1 S2; EB5's own objection 3) | **Delayed keys** per bin, b_h ∈ {1, 5, 20}: each bin's surprises are written against the key read b_h steps earlier, so every recall precedes what it anticipates (§2). EB5's alignment is the "delay 0" ablation |
| Missing Ba et al. 2016; GLA should be cited for the write form; decay per value row vs GLA's per key column (CCEB1 minor 1) | Both read in the original and compared in §4, equation by equation. The per-row decay is kept on purpose; GLA's per-slot decay is an arm. The scannable arm is GLA with value-row decay, delayed keys and a separate gain |
| Dense LN keys give signed cross-talk; a positive key map would make W k a weighted mean (CCEB1 minor 2) | **Simplex keys** (softmax with temperature) by default; dense LN keys are an arm |
| "Exact origin split" holds only given the realised k too (CCEB1 minor 3) | Kept as stated: exact given the realised Δ, Γ, η and k sequences, and only then |
| "Transient non-normal growth" is wrong in the ∞-norm (CCEB1 correction) | Corrected: in the ∞-norm there is no transient growth; the ∞-norm contraction factor is \|a_i\| + (1 − \|a_i\|)c_C < 1. Transients exist only in the 2-norm |
| Scheduled sampling has no source once D_θ is out of the loop (CCEB2 S1) | **The other seat's in-loop guess** μ̂^{s̄} of that person; the mean by default, a draw only when the renderer draws (no noise on the state path that live lacks) |
| ~40 GB of saved state without checkpointing (CCEB2 S2; G5) | **Checkpointing every 50 steps** (≈ 4 GB at B = 256, L = 600); K never materialised (three rank-one blocks per seat) |
| Closed loop e → z → G → e can make the backward expansive (CCEB2 minor 1) | Gradient norm of that path logged; repair if it grows: smaller Q init and a spectral cap on Q, no new line |
| Scannable arm underspecified (CCEB2 minor 2) | Specified: G from the current input only; Δ, Γ, η, k from the input; line (3) in GLA's chunkwise form (§7, baseline 8) |
| 3,000-step curriculum must be given to baselines too (CCEB2 minor 3; H5) | Main runs at L = 600 for all. The L = 3,000 run is paired with the nesting baseline and the GRU at the same L |
| Learned α_gap fits a fiction (CCEB2 minor 4; CCEB3 G2, m3) | Removed. EB6's sampled gap; a learned scalar is not offered |
| ε is an additive, untrained shift, and §9 described it backwards (CCEB3 S1) | **True floors** max(ε δt̃, Δ softplus(b_κ)) and max(ε_W, softplus(·)); sampled in training on a grid and given to c; the table (§9) now says what the equation does: a floor speeds up only the modes slower than it |
| Only surprise about him is kept; her own acts cannot be rewritten by living (CCEB3 S2) | **Her own rows**: s_self · e^{s̄} (the other seat's surprise about her) in the main arm, or her own lived features in the J-B arm, through the existing `self_write` configuration |
| L_next is EB5's own term; comparison must use common L_pred (CCEB3 m1) | Kept and logged separately; every comparison uses L_pred |
| Coupling ceiling 0.9 as a configuration with unseen values (CCEB3 m2) | Stated as an **architecture constant** |
| The ±8 SD guard stays at ν = ∞ (CCEB3 m4; G3) | The clip level is part of the surprise-cap row; "off" turns both off; clipped share logged |
| `own.time` and `mourn.drains` merged in one row (CCEB3 G1) | Two rows: `absence_clock` beside `own.time`, `partner_drain` beside `mourn.drains`, with partner_drain acting only on rows specific to him |
| Harness v2: live-only streams in state, offline only in loss; gap presence 0; futures cut at interaction end; no state-path noise; H1, H3, H4, H5 (Report 127) | Values and evidence use only the 68 live channels; gap steps carry presence 0 and invalidate the key ring; the bottleneck sample feeds the decoder only; H1 path from LN(z^her) (W stays silent; a non-silent arm measures the price); no history handle is needed, and the leak test covers the forward pass; 60-s lookahead; equal L and gap within each pair |
| J-B: join EB5 with EB3's late write in three lines (CCEB3 §7; CCEB2; CCEB1 §7.3) | Line (3) is that join. The J-B arm (ρ = 1, lived-future values) and the main arm (ρ = 0, surprise values) are one line and one code base |

---

## 11. Objections I expect to EC3, each with a repair

1. *The main arm's W can drift as a random walk when a surprise is pure noise and Γ → 1.*
   - Its stationary variance with a floor is about η²σ²k_j²/(2(1 − Γ)), small for η ≈ 0.02 and simplex keys. W enters z only through the (1 − |a|) bracket, and z is LayerNormed before every read, so a drift cannot blow up the forward pass.
   - Repair if the ‖W‖ logs grow: a higher ε_W floor, or the J-B arm, whose W stays in the convex hull of lived values.
2. *ε_W = 0 live removes the bound.*
   - Granted, and stated in §9. With simplex keys, |(W k)_p| ≤ max_j |W_pj| ≤ η_max V_max/(1 − Γ_max), which is finite only with a floor. The operator's 0 is allowed, with that consequence written beside it.
3. *Q may duplicate B (B e already moves z by the present surprise).*
   - W starts at 0 and holds only lived pairs at later lags. B holds the population response to the present, Q W k this life's anticipation. The "no W" ablation measures the difference.
4. *Three bins reach only 2 s; EB3 reaches 60 s.*
   - The default follows the brief's d ∈ {1, 5, 20}. The long-bin arm reaches 60 s at 1.6× W. The slow modes of z carry the recall further in time, which the 2–30-s loss measures.
5. *Sequential training.*
   - 2.5 M multiply-adds per pair-step; 0.45–0.9 h per epoch at B = 256. The scannable (GLA-form) arm measures the price.
6. *Scheduled sampling cannot replace codes and text.*
   - Granted (§7). Live, her codes and text come from her own synthesis and words, which are known; this is EB6's `own_privileged` question (M10), kept open.
7. *Passive data confound her effect on him with his on her.*
   - Partial repair, as in EB5: own acts are known input, never evidence about herself in her own seat. Her own rows hold the other seat's surprise about her, not her seat's.
8. *Under K4 lasting-masked, his face still moves her z, which keys W.*
   - Granted: the key is conditioning. μ removes his face and voice from what W keeps as value. The strict setting removes them from her evidence too. Which reading binds is the operator's K4.

No switch is decided in this file, and no fixed text for Claude is proposed.
