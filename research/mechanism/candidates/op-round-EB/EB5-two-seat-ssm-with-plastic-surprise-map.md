# EB5: the two-seat SSM with a plastic surprise map (EA1 rebuilt)

Round EB, slot EB5 (EA1 rebuilt). Designer EB5, 2026-12-21. Parent: op-round-EA/EA1-two-seat-innovation-ssm.md. It takes CCEA3's join J2 (EA1 with a plastic input map in place of the bank) and adds every repair the three EA critics asked of EA1. No experiments. A private parameter count and a character count in /tmp/claude-0/EB5/ are not evidence.

## The operation (three equations)

For each seat s ∈ {her, him} (s̄ is the other seat), with **the same parameters in both seats**, at frame t, elapsed time δt_t:

**(1) Read and surprise**
  [μ̂^s_t, ŝ^s_t] = G [LN(z^s_{t−1}); φ(δt_t)],  e^s_t = m^{s̄}_t ⊙ (ν + 1) ⊙ r^s_t ⊘ (ν + r^s_t ⊙ r^s_t),  r^s_t = (o^{s̄}_t − μ̂^s_t) ⊙ exp(−ŝ^s_t)

**(2) Present state: stable coupled seats with a normalised gain**
  z^s_t = a^s_t ⊙ z^s_{t−1} + (1 − |a^s_t|) ⊙ ( C̃ z^{s̄}_{t−1} + B x^s_t + W^s_{t−1} k^s_t ),  a^s_t = exp(Δ^s_t ⊙ (iω − ε − softplus(b_κ))),  Δ^s_t = δt̃_t · softplus(W_Δ [LN(z^s_{t−1}); c] + b_Δ)

**(3) Silent part: a plastic map from moments to the surprises that followed them**
  W^s_t = Γ^s_t ⊙ W^s_{t−1} + (1 − Γ^s_t) ⊙ (P (μ ⊙ e^s_t)) (k^s_t)ᵀ,  Γ^s_t = exp(−δt̃_t · (ε_W + softplus(W_Γ [LN(z^s_{t−1}); c] + b_Γ))),  k^s_t = LN(W_k z^s_{t−1})

**Projections and notation (no further equations).**
- x^s_t = [u^s_t; e^s_t; q_t]. Here u^s_t = LN(W_in [m^s ⊙ o^s; m^s; E_mimi(codes^s); W_txt text^s]) embeds that seat's own live-parity features, and q_t is the pair's four live turn channels, ordered own/other.
- G is one linear map. Its word-emission row passes through a sigmoid (that row's μ̂ is a probability), and its ŝ is pinned to 0.
- φ is a fixed 16-d sinusoidal embedding of log δt.
- c is a 4-d configuration vector (§9).
- δt̃ is δt on ordinary frames and the configured absence clock on gap steps (§9).
- μ ∈ {0,1}^68 is the K4 write mask (§9).
- ν = exp(ν̃) per channel.
- C̃ = c_C · C / max(1, max_i Σ_j |C_ij|) is a reparametrisation of the weight C, in the way spectral normalisation is. It is computed once per step from θ, not from the state.
- ε and ε_W are configured floors (§9).
- Complex quantities (z, a, B, C, W, P) are run as real (Re, Im) pairs, and complex products as four real matrix products.
- D_θ, the multi-horizon read-out used by the loss, reads LN(z^s_t) only, **outside the loop** (§6). It is not part of the operation, just as attention's equation does not contain the network that reads its output.

**Count.** Three display lines, each assigning one new quantity: e (line 1), z (line 2) and W (line 3). Everything in the where-clauses is one linear map through one named primitive (softplus, exp, sigmoid, LayerNorm), or a fixed embedding. Nothing else is computed in the forward pass.

**Longer or shorter than EA1.**
- Still three equations.
- The main assignments are **shorter in (2)**: the normalised gain (1 − |a|) replaces (exp(Δλ) − 1) ⊘ λ.
- They are **shorter in (3)**: W = Γ⊙W + (1 − Γ)⊙(Pμe)kᵀ replaces clip(p + δtκ⊙(v − p), v − r, v + r).
- They are **longer in (1)**: the Student-t weight replaces c·tanh(·/c), and G has a δt input.
- Counting the where-clauses, the whole is **longer by about a quarter**: 234 against 187 characters in my private count. The extra is the cost of a state-set gate on the slow part (Γ) and of its key k, both of which the critics asked for (CCEA3 S2, S3).
- One function kind fewer: no clip and no straight-through estimator.

**In words.**
- **Line 1.** Each seat guesses the other's next live features from its own present state. What it failed to guess, whitened by its own predicted spread and down-weighted by a learned Student-t weight where it is implausibly large, is the surprise e. The mask m makes an unseen face missing data rather than evidence.
- **Line 2.** The present state z holds 256 damped rotating modes per seat. The state sets its own clock Δ. Each mode moves toward its drive by the fraction (1 − |a|), so no mode, and no pair of coupled seats, can grow without bound. The drive has three parts:
  - the other seat, through bounded coupling;
  - the seat's own acts, its surprise and the turn channels, as known input;
  - what the plastic map W recalls for the present moment.
- **Line 3.** W is written by each surprise, paired with a key of the state that came just before it. W k therefore returns, as drive, the surprises that followed moments like this one, in this conversation and in earlier ones of her life. No decoder reads W, and no gate reads W either. It changes how she responds, never what she shows directly. How long W keeps what it learned, Γ, is set by the present state.

---

## 1. Shapes, parameters, state, cost

Dimensions:
- n = 256 complex modes (512 real);
- d_k = 64 (key);
- F_e = 68 live-parity channels of the other, the evidence;
- F = 69 target channels per person;
- d_x = 128 + 68 + 4 = 200.

**Live-parity input per person and frame** (from loader.py; this closes CCEA2 F5):

| Block | Loader field | Width | In u (own) | In e (other, evidence) |
|---|---|---|---|---|
| face | `face_bs` | 52 | yes | yes (mask `face_present`) |
| head | `head_deg` (scaled), `head_xyz` | 6 | yes | yes (mask `face_present`) |
| voice | `voice`, all 9 VOICE_COLS incl. `vad_live` | 9 | yes | yes (mask: finite value) |
| live words | `stt_word_emits` clipped to {0,1} | 1 | yes | yes (Bernoulli row) |
| codes | `mimi`, first 8 codebooks, −1 → 0 vector | 8×8 | yes | no |
| text | `text_last` delayed by a configured lag ≥ 1 s | 384→64 | yes | no |
| turn | `vad_live` and `stt_word_emits` of both, own/other | 4 | q_t, known input | — |

- NaN is replaced by 0 before any mask product (CCEA2 F4).
- Z-scoring uses train-split statistics over present frames only (F6).

**Targets** (the loss only; offline streams allowed, F5): face 52, head 6, voice 9, `speech` and `word_onsets` as Bernoulli rows, for 69 channels per person.

**Parameters** (one set θ, shared by both seats):

| Name | Shape | Count | Role |
|---|---|---|---|
| W_in, b, LN | 264 → 128 | 34,176 | own embedding u |
| E_mimi | 8 × 2048 × 8 | 131,072 | code embedding |
| W_txt | 384 → 64 | 24,640 | lagged text embedding |
| B | ℂ^{256×200} | 102,400 | known input into modes |
| C, c_C | ℂ^{256×256}, scalar (σ-bounded below the configured ceiling) | 131,073 | coupling between seats |
| W_Δ, b_Δ | (512+4) → 256 | 132,352 | state-set clock |
| ω, b_κ | 256, 256 | 512 | frequencies, per-mode damping |
| LN on z | 4 × 256 | 1,024 | normalisation before every read of z |
| W_k, LN_k | 512 → 64 | 32,960 | key of the moment |
| P | ℂ^{256×68} | 34,816 | surprise into mode space (W's value map) |
| W_Γ, b_Γ | (512+4) → 256 | 132,352 | state-set retention of W, per row |
| G | (512+16) → 68 × 2 | 71,944 | next-frame guess of the other (in the loop) |
| ν̃ | 68 | 68 | Student-t degrees of freedom per channel |
| **operation total** | | **829,389** | |
| D_θ (read-out, outside the loop) | (512+16) → 512 → 512 → 2 × 69 × 2 | 675,092 | multi-horizon read of both people |
| **with read-out** | | **1,504,481** | (EA1: 1,744,016) |

Plus W_c (contrast score, training only, 512 × 128 = 65,536).

**State** per seat: z ∈ ℂ^256 (512 real numbers) and W ∈ ℂ^{256×64} (32,768 real numbers). The pair holds 66,560 numbers, fixed for ever. W starts at 0 at her birth, not at each conversation. In training it starts at 0 at the start of each session stream.

**Inputs per frame:** o, m (both people, 68 + 68), codes (2 × 8), lagged text (2 × 384), q (4), δt, c.

**Outputs per frame:** z^s_t; e^s_t; and, from D_θ outside the loop, μ̂ and ŝ for both people at any horizon τ. Live, her next act is the D_θ own-row at τ = δt. Whether the mean or a draw is rendered is the renderer's configuration.

**Cost per frame:**
- In the loop: about 0.87 M multiply-adds per seat (C 0.26 M, W_Δ and W_Γ 0.13 M each, B 0.10 M, G 0.07 M; W read, W write and W_k 0.03 M each), so 1.73 M for the pair.
- D_θ adds 0.68 M per seat per horizon. Live it is evaluated at one horizon.
- About 31 MFLOP/s at a live 10 Hz, and 93 MFLOP/s at 30 Hz.
- Memory per frame is constant.

---

## 2. Every EA objection to EA1, and its repair here

| Objection (source) | Repair in EB5 |
|---|---|
| Coupled pair unstable; ‖C‖ must be below the slowest damping (CCEA1 S1, CCEA2 S1) | **Damping-scaled coupling with bounded rows.** Coupling sits inside the (1 − \|a\|) bracket, and C̃ has absolute row sums ≤ c_C < 1 (complex modulus per entry). For any gate values, mode i of either seat obeys \|z_i,t\| ≤ \|a_i\| M + (1 − \|a_i\|)(c_C M + D), with M the largest mode modulus over both seats at t−1 and D the largest drive from input and W. So the pair is an ∞-norm contraction of the homogeneous part (factor \|a_i\| + (1 − \|a_i\|)c_C < 1), and the ball of radius D/(1 − c_C) is invariant. Escalation stays possible only as transient non-normal growth. |
| ZOH gain amplifies steady drive by up to 1/ε (≈ 3000× at init) (CCEA1 S2, CCEA2 S1) | **Normalised gain (1 − \|a\|)** (LRU/EA2 form). \|z_i\| ≤ max drive in every mode. **LN(z) before every read** (G, Δ, Γ, k, D_θ). |
| The silent part is read by the decoder (CCEA1 S3, CCEA3 m1) | **W is read by nothing except the drive of line 2.** G, D_θ, Δ, Γ and k read LN(z) only. W changes response, never display (X1 S3's property). |
| The bank gets almost no gradient; W_ρ = 0 blocks it; straight-through is biased (CCEA2 S3, CCEA1 m3) | **W is differentiable everywhere.** ∂L/∂W_{t−1} = Σ (∂L/∂z_t)(1 − \|a\|) k_tᵀ from the first step; P, W_k, W_Γ get gradient through every write that is later read. No clip, no straight-through estimator. The smooth play bank survives only as ablation arm 3′ (§10), written smoothly and exactly. |
| "Memory of the largest swings" overstated; PI grid needed (CCEA1 m1); "rate-independent" overstated (CCEA3 m3) | The claim is dropped with the bank. Arm 3′ uses the Prandtl–Ishlinskii grid (G directions × R radii) and is described as rate-dependent through its creep. |
| Size decides what lasts (CCEA3 S2) | W is a state-gated average of (surprise ⊗ moment). **Repetition accumulates** (a small association repeated every minute builds up in W while uncorrelated noise averages out); size counts linearly; **context decides retention**, because Γ is a head of the state. No magnitude threshold and no fixed radius. Ablation: Γ constant per row. |
| Learning by living is weakest; online SGD as a hidden fourth operation (CCEA3 S3) | **W is the learning by living**, inside the three lines. "This partner, in a moment like this, surprises me like that" has a place: a content-addressed association. θ stays frozen live. The old "online SGD on part of θ" configuration is removed. |
| No content-addressed selection (CCEA3 S4) | W k is a content-addressed read keyed by her present state: linear attention over her lived (moment, surprise) pairs (§4). |
| ε = 10⁻⁵ s⁻¹ fixes `own.time` / `mourn.drains` (CCEA3 S1) | **ε and ε_W are configurations**, 0 allowed, and the **absence clock** δt̃ is a configuration (§9). Training uses ε = ε_W = 0 and the learned gap step, so no floor is learned into the weights. |
| Explicit-Euler creep overshoots across gaps (CCEA3 S1) | There is no creep in the main arm. Every decay is exp(−rate · δt̃), exact for any gap. Arm 3′ writes its creep exactly: p_c = v + (p − v)e^{−δt̃ κ}. |
| c = 3 is a fixed cap on the only evidence path; B11 names the Student-t weight (CCEA3 S1) | **Student-t weight with ν learned per channel**, as B11 has it. The surprise cap is a configuration: learned ν (with a configured lower bound ν_min) or off (ν = ∞, so e = r, with only the loader-level numeric guard of ±8 SD on z-scored inputs). See §9 on the singular-event question. |
| K4 only partly open (CCEA3 S1) | The **K4 configuration** masks his face and voice rows from what W keeps: μ in line 3, plus the him-seat write gate. The strict setting also masks them from the evidence that moves z. All settings are sampled in training and signalled to the gates by c (§9). |
| Horizon-1 innovation depends on frame rate (CCEA1 m2) | **G reads φ(log δt)**, so "next frame" means "after δt", and training drops frames at random (δt ∈ {0.1, 0.2, 0.3} s, CCEA2 F8). |
| Fixed horizons {1, 5, 20, 50} (CCEA3 m2) | D_θ reads a horizon embedding φ(log τ). Per stream chunk, 8 horizons are drawn log-uniform in [0.1, 30] s. |
| Bernoulli rows whitened as Gaussians (CCEA2 m2) | The word-emission row of G is a sigmoid probability with ŝ = 0, so r = o − p. The speech and word-onset targets are Bernoulli in the loss only, not in e. |
| NaN propagates (CCEA2 m1) | `nan_to_num` before every mask product. |
| Targets and negatives fall outside the window; one interaction only (CCEA2 S2, m3, F1–F3) | Training runs on **session streams** from EB6's session cache and stream iterator. Interactions of a session are concatenated in a random order each epoch, with a gap step between them; targets and contrast negatives come from the stream. |
| Offline streams as inputs leak the future (CCEA2 F5, m4) | Inputs are live-parity only: `vad_live`, `stt_word_emits`, `mimi`, and text lagged ≥ 1 s. Offline streams are targets only. |
| Complex dtype poorly supported (CCEA2 m5) | Real (Re, Im) pairs; exp(−rate·Δ) and cos/sin computed in fp32. |
| Scheduled sampling across seats unspecified (CCEA2 m6) | One sampled A is used in both seats within a sequence: A's u in seat A and A's features as evidence in seat B. Same for B. |
| D_θ in the loop, 65 % of the cost (CCEA2 m7) | **e comes from the linear head G.** D_θ runs once after the loop over all frames and sampled horizons. |
| Baseline fairness (CCEA2 m8) | All entrants get the same encoder, D_θ, live-parity inputs, carried session state and ±10 % parameters (§10). |
| Missing KalmanNet and sLSTM (CCEA1 m4) | Both are in §4 and among the baselines. |
| "Exact origin split" overstated (CCEA3 m3) | Stated as exact **given the realised gate sequences Δ, Γ and k** (line 2 is linear in its drives given them, and W is linear in its writes given Γ). It is not exact unconditionally. |
| A good forecaster is not her state (shared G1) | (i) A bottleneck term on LN(z) (§6). (ii) Turn phase as known input q, with the T4 test as an evaluation. (iii) Her own-act head named as a **habit prior π₀** from Seamless, rewritten by living through W (§7). (iv) Valence only through a future body port; nothing here claims it. |
| Loader cannot chain sessions (shared) | EB6's session cache and stream iterator, used as specified there. Nothing in the equations depends on it. |
| K4 decided by construction (shared) | A configuration, trained at every setting (§9). |
| What could reach Claude (CCEA3 G2) | §8 names handles and decides nothing. |

---

## 3. What each part lets the trained operation learn (nothing named)

- **Surprise about the other is the only evidence (line 1).** The same move by him writes a lot when unpredicted and little when predicted. An expected move that does not come writes too, with the opposite sign. The weight (ν + 1)/(ν + r²) is learned per channel, so the operation learns how far to trust each channel's large deviations: tracking glitches can be discounted where the data show they are noise.
- **Own acts and turn channels are known input (x), never evidence.** Her state is not surprised by her own face.
- **The state sets its own clock (Δ from LN z).** It can run fast and integrate little, or slowly and integrate much, depending on what it holds. A gap of any length is one exact step.
- **Damped rotating modes.** Entrainment to a tempo, and holding (damping toward the configured floor), are both available.
- **Bounded two-seat coupling.** The pair is one system whose joint response can exceed either seat's alone, transiently. Co-regulation or amplification can then be learned as structure of C, never written in.
- **The plastic map (line 3).** W ≈ Σ_τ (decay) · P e_τ k_τᵀ, so W k_t = Σ_τ (decay) · (k_τᵀ k_t) · P e_τ: the surprises that followed moments like this one, weighted by similarity and by retention.
  - Once she has met a pattern a few times in a conversation (or across conversations, if Γ learns to hold), her state begins to move toward it as the moment recurs. That is expectation acquired by living.
  - When the expected surprise stops coming, the error turns, and W is written with the opposite sign: extinction by omission (X2 I9), without a latch.
  - Writes shrink as the model predicts better, because the write is the model's own error. So W is self-limiting.
  - Because the key is her state, the same outward moment keys differently in different inner contexts.
- **Order.** The diagonal modes commute, but W's bilinear history (keys from the state, values from later surprises) is order-dependent. Sequence enters through W and the state-set clock.

---

## 4. Comparison with existing operations

- **Attention.**
  - Softmax attention recalls any past frame exactly at a cost that grows with time.
  - W k is a fixed-size linear-attention read whose keys are her own past states and whose values are the projected surprises that followed them. It cannot recall a rare single moment exactly; that is EB2's store.
  - It has three things attention lacks: constant cost for months; values that are errors against her own model (so what is already predicted is not stored); and an exact gap step.
- **S4, S4D, LRU.**
  - Line 2 with Δ fixed, W = 0 and C = 0 is a diagonal SSM in LRU's normalised form.
  - Here the clock is set by the state, two seats are coupled with a stability bound, and the drive includes a learned, fast-changing input map. There is no parallel scan; §10's scannable arm measures that cost.
- **Mamba, Mamba-2.** Δ is set by the state, not by the current input, and the input is the operation's own prediction error. "Δ, Γ and k from the input only" is the Mamba-like ablation.
- **Linear attention, fast weights, DeltaNet, Gated DeltaNet.**
  - W is a gated fast-weight matrix: the gated linear attention write form, with a per-row, state-set decay.
  - It differs from the DeltaNet family in its error. DeltaNet writes (v − W k)kᵀ, the error of the map's own recall. Here the write is (P e)kᵀ, with e the error of the **whole world model** about the other person.
  - In effect the write is a learned-preconditioned gradient step on the prediction loss with respect to the input map: ∂½‖r‖²/∂W ∝ −(J_Wᵀ Σ⁻¹ r) kᵀ, with P learning the place of J_Wᵀ Σ⁻¹. So W does test-time training of the input map, as in Titans or TTT, but driven by a forecast of another person rather than by self-reconstruction.
  - It is the read that is silent: W feeds the dynamics, never the output.
- **Titans, TTT.** These update a memory by the gradient of a memory-local loss. Here the update is the global forecast error, mapped by a learned P, and the memory's output is an input to a recurrent state, not a read-out.
- **LSTM, GRU, sLSTM.**
  - sLSTM (xLSTM) is the closest gated cell with recurrent gate inputs (state-set forgetting, as Δ here).
  - What a gated cell lacks here: a matrix-valued, content-addressed memory written by prediction error; exact elapsed-time steps; and an ∞-norm stability bound for two coupled copies.
  - An sLSTM of equal size is a baseline.
- **KalmanNet** (Revach et al. 2022). A learned recurrent gain on innovations; line 1 plus B e has the same shape.
  - KalmanNet keeps no lasting association.
  - It has no two weight-tied seats.
  - It has no gain that depends on content and is learned while running. Here W k makes the effective gain on past surprise depend on the present moment and on her history.
- **NTM, DNC.** No slots, no allocation, no addressing beyond the linear key.
- **What none of them has in one operation:** one law run in two seats so that he is read through her own body; evidence as surprise only; a stable coupled pair; and a silent, content-addressed memory of surprise that changes how she responds without being shown.

---

## 5. Ingredients (cited to the X-files) and what was left out

| Ingredient | Where | X-file entry (and through it) |
|---|---|---|
| One law in two seats, weight-tied | both seats | X2 I2; X3 A8; X1 S2 |
| Read him through her own decoder | shared D_θ and G rows | X1 R1; X3 A9 |
| Signed coupling between two bodies, now bounded | C̃ in line 2 | X2 I3; X1 S2 |
| Write by innovation | e, the only evidence | X3 B1 |
| Own acts as known input | u in x | X3 B3; X2 I24 |
| Presence as missing data | m in line 1 | X3 B8 |
| Bounded-influence (Student-t) weight, ν learned | line 1 | X3 B11 (R88 CL5, R89 CM1) |
| Damped complex modes with normalised gain | line 2 | X1 S4; X3 A2 (LRU form, as in EA2) |
| Log-spaced timescales | init of b_κ, b_Γ | X1 S5; X2 I4 |
| State-set clock | Δ | X1 U6; X2 I13 |
| Elapsed-time step, configured absence clock | δt̃ | X3 B7 |
| A silent part that changes response, not display | W read only by the drive | X1 S3 (its property kept, its pole-setting form replaced) |
| Fast-weight write | line 3 | X1 U1 (fast weights, without the momentum line); X2 I9 (event-gated write with unwriting on omission; here the event is the surprise itself) |
| Consolidation by repetition, retention by context | Γ from the state | kin to X2 I19 (here the gate reads the state, not the write size) |
| Multi-horizon likelihood of both people | L_pred | X3 D1; X1 T1 |
| Contrast with a shifted partner | L_ctr | X3 D2; X2 I31 |
| Bottleneck on the state | L_bn | X3 D3 |
| Habit prior named | her own-act rows | X3 C2 (π₀ only; no Q term) |
| Affect as reads of the operation | §7 | X3 C4 |
| Population weights, living state | θ frozen, W lives | X3 D4 (here Δ_person is W, not an online optimiser) |
| Play operator, PI grid, exact creep | ablation arm 3′ only | X3 A4; X1 U2 |

**Left out:**
- EA1's hysteretic bank as the main arm. It is now arm 3′, so the data decide whether it earns a place.
- EA3's elastic/plastic split (its yield), because it would presume that size decides persistence.
- EA2's store (EB2's slot).
- Momentum on W (U1's second line).
- Exact adaptation (X2 I10).
- Act residual (X2 I28).
- Regime posteriors, energy descent, unitary transport and antisymmetric lead.
- Each would add a line or a state type. Everything on the X-files' dropped lists stays dropped.

---

## 6. Training data and objective

**Data.**
- Seamless Interaction, `official_split = train`, both people, read through the loader's per-person fields at 100 ms.
- They are served by EB6's session cache and stream iterator: a session's interactions concatenated in a random order each epoch, with a gap step (δt̃ = a learned positive scalar α_gap, c's gap bit set) between interactions, and state (z, W) carried across them.
- Validation and test are `eval_disjoint` (no person seen in training).
- Other real two-person corpora with the same features can be added unchanged. Nothing is scripted or simulated.

**Objective,** per seat s, frame t, sampled horizons τ ∈ 𝒯 (8 per chunk, log-uniform in [0.1, 30] s), who ∈ {own, other}, channel c:

  L_pred = Σ m_{who,c,t+τ} · ℓ_c( o_{who,c,t+τ} ; D_θ(y^s_t, φ(log τ)) ),  y^s_t = g ⊙ LN(z^s_t) + σ_tr ξ
  L_next = Σ_t Σ_c m^{s̄}_{c,t} · ℓ_c( o^{s̄}_{c,t} ; μ̂^s_t, ŝ^s_t )  (trains G at the elapsed δt)
  L_bn = ½ ‖g ⊙ LN(z^s_t)‖²  (the KL to N(0, I) of the noisy code y, unit noise σ_tr = 1 in training, none live)
  L_ctr = InfoNCE between W_c y^s_t and the other person's actual next 2 s (stop-gradient mean of u), with 16 negatives taken from the same real stream shifted by ±5–30 s, so the model is run on the real pair only
  L = L_pred + L_next + β_bn L_bn + λ_ctr L_ctr

- ℓ_c is the Gaussian NLL ½((o − μ̂)e^{−ŝ})² + ŝ for continuous channels, and the Bernoulli log-loss for `speech`, `word_onsets` and the word-emission row.
- β_bn ∈ {0, 10⁻³, 10⁻²} and λ_ctr = 0.1 are training hyperparameters, not operator switches.
- When EB6 fixes the common loss, EB5 takes it as written. L_next stays as EB5's own extra term, and the comparison uses the common NLL.

**Why this makes her state carry what the Principles ask (and where it does not).**
- Predicting him at 0.1–30 s from her state, through the decoder that in her own seat produces her face, forces an estimate of where he is heading, held in her body's coordinates (Principle 3, by tying).
- Predicting herself from a state moved only by her acts and her surprise about him forces the state to carry how he changes her.
- W is rewarded only for recalled surprise that makes later predictions better within a stream. Habituation, expectation acquired within a conversation and across a session, and extinction are therefore what the loss pays for, not what is written in.
- The bottleneck makes the state keep only what predicts, so emergent clusters of z are where unlabelled categories could form (X3 D3).
- The contrast makes the state distinguish the real contingency from co-occurrence with turn timing.
- Nothing optimises his face or engagement (Principle 6).

**Honest limits.**
- Sessions are about 30 minutes with mostly unique people, so W's retention beyond a session is untrained. Γ's slowest rows are set by initialisation (10 s to 1 h), and only their use is fitted.
- Seamless has no body, so no valence and no need are trained.
- Partners' faces co-vary mostly in smiles and turn timing, so W may learn mostly turn-level contingencies. That is what the data hold.

---

## 7. Label-free reads, the habit prior, and what living changes

- **Reads (Principle 2, never set, driving nothing):**
  - innovation energy ‖e^her_t‖²;
  - the mean clock Δ̄^her_t;
  - the plastic write size ‖(1 − Γ)⊙(Pμe)kᵀ‖, how much she is learning now;
  - the recalled drive ‖W k‖ against ‖B x‖, how much of the present is lived expectation and how much is input.
  - No fitted probe stands in for valence. Valence is defined only through a body port the operator may attach later (X3 C4).
- **Habit prior.** Her own-act rows of D_θ at τ = δt are a population habit prior π₀ learned from Seamless ("people nod there"). What rewrites it by living is **W**: her W changes her z's drive, and so her own predicted act.
- **The living share of her act**, by linearity of line 2 given the gates, is her act's prediction with the W k drive alone. It is computed on demand for evaluation and is not an equation.
- Her seat and the seat of him start identical. She becomes someone by what W accumulates in her seat. Because the seat of him runs her θ and her W of him, he is read in her coordinates and through what she has lived with him.

---

## 8. Handles a later coupling with Claude could use (nothing decided)

Principle 4: the state reaches Claude only by changing how it processes. Of this operation, the candidates are:
- the clock Δ̄ and the innovation energy (how fast and how surprised);
- the plastic write size (learning now);
- the key k together with W's recalled drive (what this moment recalls).

None of `send_snippets`, K9, Q36 or K4 is decided here. No numbers or words are shown to Claude, and no fixed text is proposed.

---

## 9. Configurations the operator chooses (no switch decided)

| Configuration | Settings | Switch it sits beside | How training prepares for every setting |
|---|---|---|---|
| Damping floor ε (z) | 0 or a configured rate (e.g. 10⁻⁵ s⁻¹) | `own.time`, `mourn.drains` | trained at 0; the floor only slows forgetting below the trained rates |
| Retention floor ε_W (W) | 0 or a configured rate | `own.time`, `mourn.drains` | as above |
| Absence clock δt̃ on gap steps | raw δt; scaled α·δt (α configured, or the learned α_gap); stopped (δt̃ = 0: nothing ages or drains while away) | `own.time`, `mourn.drains` | gap steps trained with learned α_gap; c's gap bit tells the gates a gap step happened |
| Surprise cap | learned ν per channel with configured ν_min; off (ν = ∞) | the round-AB singular-event question | trained with learned ν; "off" is the identity limit, evaluated before use |
| K4 | open; **lasting-masked** (μ zeroes his face and voice rows in line 3, and the him-seat write gate is 0: he moves her present state but is not kept); **strict** (also his face and voice rows of e^her set to 0 in x) | K4, K4b | per stream, open, lasting-masked or strict is sampled with probabilities 0.5, 0.3, 0.2, signalled in c, so Δ and Γ were trained at each |
| Self-write in the seat of him | a factor s ∈ [0, 1] on the him-seat's evidence about her (live, her acts are her own samples) | ϑ_N-adjacent | s sampled uniform per stream in training, signalled in c |
| ϑ_N: her own input live | need-free act, realised act, or a mix | ϑ_N | none trained; no need on Seamless |
| Coupling ceiling | c_C ≤ ceiling < 1 (learned below it) | — | trained at the default ceiling 0.9 |
| Need placement (once a body exists) | none; read-time overlay on her act only; precision scaling of e | Principle 6 | not trainable on Seamless |
| Her own input live | issued act, or rendered face re-measured | — | scheduled sampling to 0.25 in training |
| Text lag | ≥ 1 s | live parity | trained at the configured lag |
| Renderer | mean or draw | — | — |

**On the singular event.** The learned Student-t weight is redescending: a deviation far beyond what a channel has shown is weighted down. That is a data-learned answer to how glitches look, and it is also the place where the singular-event question sits. The operator's setting decides it, not this file. "Off" keeps every deviation at full whitened size, in z and in W.

---

## 10. Implementation

**Initialisation:**
- b_κ: 1/softplus(b_κ) log-spaced over 0.1 s to 1 h;
- ω: half 0, half log-spaced in [0.1, 4π] rad/s;
- W_Δ = 0 and b_Δ = softplus⁻¹(1), so Δ = δt at the start;
- b_Γ: retention times log-spaced over 10 s to 1 h, and W_Γ = 0;
- W_k orthogonal;
- P small (0.1 scale), C × 0.1, c_C at σ⁻¹(0.5) of the ceiling;
- ν̃ = log 4;
- W starts at 0. Because W enters the drive, P, W_k and W_Γ get gradient from the first write that is read.

**Forward pass** (shapes for b streams; seats 0, 1; `sw = [1, 0]`; `ri` = real view [Re; Im]; complex products as real pairs):

```
# O,M: [b,2,T,68]  codes: [b,2,T,8]  txt: [b,2,T,384] (lagged)  q: [b,2,T,4]  dt,dtt: [b,T]  cfg: [b,2,4]  mu: [b,2,68]
def step_all(O, M, codes, txt, q, dt, dtt, cfg, mu, z, W):       # z: [b,2,256]c  W: [b,2,256,64]c
    O = nan_to_num(O); Zs = []
    Ct = c_C * C / clamp(C.abs().sum(1).max(), min=1)            # bounded rows, from theta only
    for t in range(T):
        lz = LN_z(ri(z))                                         # [b,2,512]
        g  = G(cat(lz, phi(dt[:,t]).expand(b,2,16))).view(b,2,68,2)
        mh, s = g[...,0], g[...,1]
        mh = where(WE, sigmoid(mh), mh); s = where(WE, 0, s)     # word-emission row is Bernoulli
        r  = (O[:,sw,t] - mh) * exp(-s)
        nu = exp(nu_t)                                           # surprise cap "off": e = r
        e  = M[:,sw,t] * (nu + 1) * r / (nu + r * r)             # eq 1   [b,2,68]
        u  = LN_u(W_in(cat(M[:,:,t]*O[:,:,t], M[:,:,t], E_mimi(codes[:,:,t]).flatten(-2), W_txt(txt[:,:,t]))))
        x  = cat(u, e * k4_strict_mask(cfg), q[:,:,t])           # [b,2,200]
        k  = LN_k(W_k(ri(z)))                                    # [b,2,64]  key of the moment before e
        D  = dtt[:,t,None,None] * softplus(W_D(cat(lz, cfg)))    # [b,2,256]
        a  = exp(D * (1j*omega - eps - softplus(b_kap)))         # [b,2,256]c, |a| <= 1
        drive = z[:,sw] @ Ct.T + x @ B.T + (W @ k[...,None]).squeeze(-1)
        z  = a * z + (1 - a.abs()) * drive                       # eq 2
        Gm = exp(-dtt[:,t,None,None] * (eps_W + softplus(W_G(cat(lz, cfg)))))   # [b,2,256]
        val = (P @ (mu * e * write_gate(cfg))[...,None]).squeeze(-1)           # [b,2,256]c
        W  = Gm[...,None] * W + ((1 - Gm)[...,None] * val[...,None]) * k[...,None,:]   # eq 3
        Zs.append(z)
    Z = stack(Zs, 2)                                             # [b,2,T,256]c
    return Z, z, W          # then: Y = D_theta(LN_z(ri(Z)), phi(log tau)) for the sampled horizons, outside the loop
```

`write_gate(cfg)` is 1, or the him-seat factor s, or 0 for the him seat under K4 lasting-masked. `k4_strict_mask` is 1 except under K4 strict. Both are 0/1 or scalar masks from c, not functions of the state.

**Training recipe:**
- **Streams.** 256 session streams where memory allows (state is 66,560 numbers per pair; W's 32,768 per seat dominate). Truncated BPTT over 600-frame chunks, with (z, W) carried and detached at chunk boundaries.
- **Curriculum.** The last 20 % of steps use 3,000-frame chunks with activation checkpointing every 100 frames (about 2 GB of saved state at 256 streams), so Γ gets gradient for retention beyond one minute.
- **Augmentation and sampling.** Frame-rate dropout δt ∈ {0.1, 0.2, 0.3} s with targets re-binned by the loader's presence-weighted means. Configuration sampling per stream (§9). Scheduled sampling of each person's own input to 0.25, the same sample used in both seats.
- **Optimiser.** AdamW, lr 3·10⁻⁴ cosine, weight decay 0.01 (none on ω, b_κ, b_Γ, ν̃), gradient clip 1.0. bf16 except the recurrence (fp32).
- **Early stopping** on `eval_disjoint` common NLL at 2–30 s.

**Baselines it must beat** (EB6's harness: same encoder, D_θ, inputs, carried session state, ±10 % parameters):
1. Persistence and a per-channel linear AR (the floor).
2. GRU (2 layers).
3. sLSTM.
4. Mamba-2.
5. Gated DeltaNet (the nearest fast-weight operation).
6. A causal Transformer with a full-session cache (upper bound for recall).
7. KalmanNet-style: a GRU fed EB5's innovation e (line 1) and no W.
8. **Nesting baseline: the scannable arm.** Δ, Γ and k from the current input only (no LN(z) in any gate or key, no G in the loop: e from the previous chunk's teacher-forced head). It runs as a chunked scan, and the gap between it and EB5 is the price and the worth of state-set gates.

**Ablations, each with its prediction written now (Principle 5):**
- **No W** (line 3 removed). Loses at 2–30 s, growing with position within a session (later interactions), and little at 0.1 s.
- **Arm 3′, smooth PI play bank instead of W.** The line, with the creep written exactly, is p_t = v_t + r ⊙ tanh( (p_{t−1} − v_t) ⊙ e^{−δt̃ κ} ⊘ r ), with v_t = W_p LN(z_t), on G directions × R radii, with p read by Δ only. It loses to W late in sessions, and wins only if magnitude-ordered memory is what the data hold. This settles EA1's bank on data.
- **Γ constant per row** (no state-set retention). Loses where the same pattern should be kept in one context and dropped in another, measured as worse late-session NLL after topic changes (pre-registered as interaction-index-conditioned NLL).
- **Key from input instead of state.** Smaller gap on eval-disjoint people, larger when the same outward moment recurs in different inner contexts.
- **Value = raw other's features instead of surprise.** W stores what is already predicted. Write sizes stop shrinking over a session, and late-session NLL is worse.
- **Untied seats.** Worse on eval-disjoint people.
- **No coupling C.** The seat of him stops improving her self-prediction.
- **ν = ∞.** Worse on frames with low `face_present` (tracking glitches).
- **β_bn = 0.** Higher participation ratio of z, with no loss in NLL. If so, the bottleneck is doing what D3 claims.

**Measures** (EB6's list):
- common NLL by horizon, seat and interaction index within session;
- the contingency gap (real minus a 30-s-shifted partner) as evaluation only;
- the T4 turn-phase control (same turn phase in different state regions);
- participation ratio of z;
- write-size trajectories of W over a session (does it shrink as he becomes predictable?);
- wall time per epoch, and live µs per frame.

---

## 11. Objections I expect to EB5, each with a repair

1. *W may duplicate B (B e already moves z by the present surprise).*
   - Repair: W starts at 0 and writes only lived pairs, so B holds the population response and W holds this life's.
   - The "no W" ablation measures the difference. Weight decay on P is kept to stop P from becoming a second B.
2. *The write is a global error, not the map's own (no delta-rule guarantee of non-expansion).*
   - W is a convex combination of its past and a bounded write: ‖(Pμe)kᵀ‖ ≤ ‖P‖ · √68 (ν + 1)/(2√ν) · √64. So W is bounded for all time.
   - The drive W k is bounded because k is LayerNormed, so z is bounded by the §2 ball.
   - The backward Jacobian through e can still be expansive (the closed loop I − K H of a learned filter). Gradient clipping, the truncated chunk and the bounded forward state contain it. If the gradient norm grows, a smaller P init and a cap on ‖P‖₂ by spectral normalisation are the repair, with no new line.
3. *One-frame alignment.*
   - W k_t recalls the surprise that followed moments like z_{t−1}, and enters z_t at the same frame as the actual e_t. So the next-frame guess G at t has not yet seen W's anticipation of frame t.
   - W's drive lands mostly in slower modes that D_θ reads at 0.1–30 s, so this mostly matters for G alone.
   - Repair if the ablation shows it matters: a one-frame key register (store k_{t−1} as 64 more state numbers, write P e_t with k_{t−1}). The line is unchanged.
4. *Sequential training is slow (CCEA2 F7).*
   - The loop is 1.7 M MACs per pair-frame, with D_θ outside it, so one epoch is about 0.55 M sequential steps at 256 streams.
   - The scannable arm (baseline 8) is trained too, so the price is measured.
   - A chunkwise form with gates frozen per 16-frame chunk (the scannable case inside) can be used to train, with the exact sequential pass for evaluation.
5. *Retention beyond a session is untrained.*
   - Granted (§6). The 3,000-frame curriculum covers about 5 minutes.
   - Γ's slowest rows are set by initialisation, and the retention floor and absence clock are the operator's. Nothing claims day-scale memory from Seamless.
6. *Passive data confound her effect on him with his on her (X2 I28).*
   - Partial repair: own acts are known input, never evidence. The contrast uses negatives from the same real run.
   - The full act-residual input is a later candidate change inside x (no new line).
7. *The K4 lasting-masked setting still lets his face move her present state, which couples into her W through k.*
   - Granted, and stated: k is her state, which is conditioning. μ removes his face and voice from what W keeps as value.
   - The strict setting removes them from her evidence too.
   - Which reading binds is the operator's K4.
