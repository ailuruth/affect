# EB2: the store of lived futures, made trainable

Designer EB2, round EB (slot: EA2 deepened, "the store of lived futures made trainable"). 2026-12-21. Parent: op-round-EA/EA2-store-of-lived-futures.md. No data opened, no training, no simulation. A private check in /tmp/claude-0/EB2/ confirmed two lines of algebra that the text also derives (the expanded quadratic equals the direct one; the reduction to attention needs +½‖k‖², not −½‖k‖²). It is not evidence.

## The operation (three equations)

For seat s ∈ {●, ○} (● her own seat; ○ his seat, run by her own weights), frame t, elapsed time δt_t, clock time T_t, and the slots j = 1..N of her store 𝓢:

**(1) Read.**
m^s_t = W^s_v [ r^s_t(P_t⊙Y) ⊘ r^s_t P_t ; r^s_t P_t Π ],   r^s_t = softmax( log σ(g) + log w − κ⊙a_t + c̄ tanh(c_{t−1}/c̄) + ½ log Λ 𝟏 − ½[ (π^s_t⊙q^s_t⊙q^s_t) Λᵀ − 2 (π^s_t⊙q^s_t)(Λ⊙K)ᵀ + π^s_t (Λ⊙K⊙K)ᵀ ] )

**(2) Present state.**
h^s_t = e^{−Δ^s_t⊙a_h}⊙h^s_{t−1} + (1 − e^{−Δ^s_t⊙a_h})⊙(B z^s_t + C m^s_t),   Δ^s_t = δt_t · softplus(W_Δ[LN(h^s_{t−1}); m^s_t] + b_Δ)

**(3) Store.**
𝓢_t = top^{L̄}_{N_max}( { c_j ← e^{−δt_t ρ_j} c_j + δt_t Σ_s r^s_{t,j} β^s_t }_{j∈𝓢_{t−1}} ∪ { (h^●_{t−1}, x_t, sg(ε_t), T_t, w_t, c = 0) } ),   L̄ = log σ(g) + log w − κ⊙a_t + c̄ + ½ log Λ 𝟏

**What a slot is.** A slot is a *record*, not a computed key: (h_j, x_j, ε_j, T_j, w_j, c_j).
- h_j ∈ ℝ²⁵⁶ is her seat's state just before the moment.
- x_j is the raw live-parity feature frame of both people at the moment.
- ε_j ∈ ℝ¹³⁸ is the whitened residual of her forecast for that frame.
- T_j is the clock time of the moment; w_j is the lived time it stands for (δt at birth, times the birth stride).
- c_j ∈ ℝ is the slot's use trace, the only number in the store that the operation changes after birth.

Attached to each record is its **value**: Y_j ∈ ℝ^D, what actually followed the moment for both people (writer first), with presence bits. Y_j is recorded data, filled in as it is lived, never a function of θ.

**Projections** (each one linear map and one named primitive, as Q = XW_Q is in attention; none is a further equation):
- The record is re-encoded at read with the current weights: ũ_j = [h_j; φ(x_j^her); φ(x_j^his); p_j] ∈ ℝ³⁹³. Stacked over slots, this gives Ũ ∈ ℝ^{N×393}.
- From Ũ:
  - keys K = Ũ W_kᵀ ∈ ℝ^{N×32};
  - key precisions Λ = λ̄ σ(Ũ W_λᵀ);
  - birth gate g = [Ũ, E] w_g, where E stacks the ε_j;
  - hazard κ = κ̄ σ(Ũ w_κ);
  - use recovery ρ = softplus(Ũ w_ρ).
- From the seat's present input u^s_t = [LN(h^s_{t−1}); z^s_t] ∈ ℝ³⁹³: query q^s_t = W_q u^s_t and query precision π^s_t = π̄ σ(W_π u^s_t).
- Use gain β^s_t = β̄ tanh(w^s_β · h^s_t).
- Clock age a_{j,t} = T_t − T_j. T is an input: wall time, or the operator's configured warp of it.
- Residual ε_t = M_t ⊙ (y_t − μ̂^{●,1}_{t−1}) ⊘ σ̂^{●,1}_{t−1}. This is her seat's first-bin forecast for this frame, made one step earlier by the decoder, subtracted from the frame now seen. Both are already in the forward pass.
- Mask P_{j,t} = pres_j ⊙ 𝟏[T_t ≥ T_j + end of bin]. A bin of a slot's future is visible only once it has been lived, so slots are born empty and fill progressively.
- Π ∈ {0,1}^{D×G} pools coordinates into G = 72 blocks (a fixed matrix product).

**Output** (a stated MLP and one sigmoid projection, not equations): (μ̂^s_t, log σ̂²^s_t) = MLP_dec([h̃^s_t; m^s_t]) and ω^s_t = σ(W_ω[h̃^s_t; m^s_t]) ∈ (0,1)^{72}. In training, h̃ = h + e^{ς}⊙ξ with ξ ~ 𝒩(0, I) (the bottleneck, §2); live, h̃ = h.

**In words.** She keeps a record of moments she lived: what her state was, what both people's faces and voices were, and how surprised she was. Attached to each record is what then happened to both people, filled in as the seconds pass, out to about fifty seconds. Every frame she reads her records twice with one set of weights: once from her own seat, and once from his. Each read is a softmax over her records, and each record's standing in it has three parts:
- a mass that is set at birth and can only fall with age;
- a use trace that reading raises or lowers within a fixed bound;
- a match between her present and that record, under precisions with a cap.

What she recalls is a weighted mix of real futures, renormalised over the futures she actually knows. It moves her present state and the speed of her internal time. When the store is full, it drops the records whose largest possible future logit is smallest.

Keys, sharpness, lifetimes and gates are all recomputed from the record with the current weights. So nothing she stored goes stale in what it means, and every read trains them, at any age.

**Length against EA2.**
- **The count is unchanged at three.**
- **Line (2) is unchanged**, apart from a LayerNorm (a named primitive).
- **Line (3) is the same length but simpler.** By non-space symbols it is 147 against EA2's 148, and that includes the definition of L̄.
  - The birth tuple holds recorded fields instead of computed ones.
  - The bias recurrence is one bounded scalar instead of a two-component vector with Γ_t and a −δt κ e₁ hazard.
- **Line (1) is longer:** 164 symbols against 88. Three things make it longer:
  - the read is written as matrix products, as the slot asks;
  - the log-mass is written in closed form (log σ(g) + log w − κ a), so (3) no longer carries it as a recurrence;
  - the value is renormalised over the part of the future that is known.
- **Net: the equations got longer.** By symbol count, (1)+(3) is 311 against EA2's 236, about 32 % longer, all of it in (1).
  - If the quadratic is written ‖q − k_j‖²_{πλ_j} and the three products are left to the implementation, it is 292, about 24 % longer.
  - The longer form is the one to count.
  - The where-list is about the same length. It loses the born projections and the ε loss function, and gains ρ, w and the mask.

---

## 1. Shapes, parameters, cost

### Inputs per frame (100 ms, both people; from training/data/loader.py; live-parity only, CCEA2 F5)

Per person, the raw frame x has three parts:
- **Continuous, 71:**
  - face_bs [52], head_deg [3], head_xyz [3];
  - voice [9] with NaN → 0 (F4), plus an f0-present flag and a voice-present flag [2];
  - stt_word_emits [1] and face_present [1].
  - All are z-scored with train-split statistics over present frames only (F6).
- **Mimi codes:** the first 8 of the 32 codebooks, as int16.
- **Text:** the index of the text_last segment, delayed by a configured lag of at least 1 s. The 384-d MiniLM vector is looked up from a per-session table and is not stored per frame.

Offline streams (`speech`, `vad`, `word_onsets`, `who`, `floor`, undelayed `text_last`) are never inputs. They may be targets.

Encoder φ, shared by both people and both seats:
φ(x) = LayerNorm(W_c x_cont + [E_1(code_1); …; E_8(code_8)] + W_t text + b) ∈ ℝ⁶⁴,
with E_i ∈ ℝ^{2048×8}, a learned code embedding (CCEA2 minor 1). The Mimi model is not in the training loop.

**Known context** p^s_t ∈ ℝ⁹, in seat order:
- face_present of both people [2];
- the causal turn phase from the live VAD (`voice[:, 3]` > 0.5 for each person): who is speaking, one-hot [4], and the last sole speaker, one-hot [3].

This is CCEA3 G1's "turn phase as a known input", computed causally. `silence_kind` and the backchannel marks in words.turns look ahead, so they are never inputs.

z^s_t = [φ(x^self_t); φ(x^other_t); p^s_t] ∈ ℝ¹³⁷. For seat ●, self is her; for seat ○, self is him.

### Values (targets stored with each record)

Per person, the 69 target channels are:
- face_bs [52], head_deg [3], head_xyz [3], voice [9];
- speech (offline, as a target) [1] and word_onsets [1].

vad and face_present are dropped as targets (CCEA2 minor 3). Presence becomes the mask.

**Horizons (an operator configuration, default below).** Nine log-spaced bins after the moment, in frames: [1], [2–3], [4–7], [8–15], [16–31], [32–63], [64–127], [128–255], [256–511], that is 0.1 s to 51.2 s.
- Bin means are presence-weighted, as the loader's `_bin_mean` (CCEA2 minor 2).
- Presence is kept per (person, bin, {face, f0, other voice}): 54 bits per slot (CCEA1 minor 4).
- Bins that cross the end of an interaction are absent, because the next interaction in a Seamless session is not what followed (spec §1.3).

D = 2 × 9 × 69 = 1242. Blocks for the mixture and for coverage: person × bin × {face 52, head 6, voice 9, speech and words 2}, so G = 2 × 9 × 4 = 72.

### State

| Part | Shape | Notes |
|---|---|---|
| present state, two seats | h^●, h^○ ∈ ℝ²⁵⁶ | line (2) |
| store 𝓢 | N records of (h 256, x 2×(71 + 8 codes) + 2 text indices, ε 138, T, w, c) plus value Y ∈ ℝ¹²⁴² and 54 presence bits | ≈ 3.6 kB per slot in fp16; c and T in fp32 |
| prior records | N₀ = 64, learned ũ (393), Y (1242), ε (138), with T = −∞ treated as fully filled, κ = 0 | the population's store she starts with (X3 D4) |
| carried for the birth gate | μ̂^{●,1}_{t−1}, σ̂^{●,1}_{t−1} ∈ ℝ¹³⁸ | already produced by the decoder |

**Bounds, from the equations:**
- **Mass can only fall.** log σ(g) ≤ 0 and κ ≥ 0, so log σ(g) + log w − κ a is non-increasing in age.
- **Use is bounded.** The use term is c̄ tanh(c/c̄) ∈ (−c̄, c̄), whatever c does.
- **Precision is capped.** Λ ≤ λ̄ and π ≤ π̄.
- **So every slot's logit is bounded above** by c̄ + log(w/0.1 s) + ½ d_k log λ̄. A slot can still win a read by matching, as in attention, but it cannot win every read by its bias. This closes EA2's winner-take-all path (CCEA1 S1, CCEA2 S2).
- **c itself is bounded** while ρ_j > 0 (|c| ≤ β̄/ρ_j, private check). As ρ_j → 0 it can grow, but its effect stays below c̄.

**Eviction (live only).**
- L̄_j is the largest logit slot j can reach at any later time: mass only falls, use is below c̄, and the match term is ≤ 0.
- Dropping the slots with the smallest L̄ therefore changes every later read by at most Σ_{dropped} e^{L̄_j} / Z_t in total variation. L̄_j can only fall afterwards.
- This is CCEA1 S3's repair: a slot with sharp precision is no longer dropped for having the smallest mass.
- N_max is an operator configuration (default 4096 live). In training, nothing is evicted (§7).

### Parameters (d_x = 64, d_h = 256, d_k = 32, d_m = 64, decoder width 256)

| Parameter | Shape | Count |
|---|---|---|
| φ: W_c, E_1..8, W_t, b, LayerNorm | 64×71, 8×2048×8, 64×384, 64, 128 | 160,384 |
| W_q, W_π (+ biases) | 2 × 32×393 | 25,216 |
| W_k, W_λ (+ biases) | 2 × 32×393 | 25,216 |
| w_g, w_κ, w_ρ (+ biases) | 531, 393, 393 | 1,320 |
| w^●_β, w^○_β (+ biases) | 2 × 256 | 514 |
| W^●_v, W^○_v (seat-specific; CCEA3 S1) | 2 × 64×(1242 + 72) | 168,192 |
| a_h (log-spaced 0.1 s to 1 h at init), LN on h | 256, 512 | 768 |
| B, C | 256×137, 256×64 | 51,456 |
| W_Δ low rank 320→16→256, b_Δ | | 9,472 |
| prior records (ũ, Y, ε) × 64 | 64 × 1773 | 113,472 |
| h₀ | 256 | 256 |
| MLP_dec: 320 → 256 → 2484 | | 720,564 |
| ς (bottleneck log-scale per state coordinate) | 256 | 256 |
| W_ω (one mixture weight per block) | 72×321 | 23,112 |
| seat maps A^●, A^○ and offsets a^s: a 2×2 mix of the two people per (bin, channel) | 2 × (9×69×4 + 9×69×2) | 7,452 |
| σ²_mem (per coordinate) | 1242 | 1,242 |
| δt_gap (learned gap between interactions of a session) | 1 | 1 |
| **Total** | | **≈ 1.31 M** (0.59 M without the decoder head, which EB6 shares across entrants) |

Fixed hyperparameters, not operator switches:
- c̄ = 2 nats;
- λ̄ = π̄ = 10, in standardised key units;
- κ̄ = 1 s⁻¹;
- β̄ = 1.

### Cost per frame, live (two seats, N_max = 4096)

- **Record projections.** Live the weights are fixed, so K, Λ, g, κ and ρ of each record are computed once, at birth, and cached. This is exact: "recomputed at read" means recomputed whenever θ changes.
- **Scores:** three matrix products, 2 seats × 3 × N × 32 ≈ 0.8 M multiply-adds.
- **Masked value sums:** r(P⊙Y) and rP, 2 × 2 × N × 1242 ≈ 20 M multiply-adds.
- **State, projections and decoder:** about 1.0 M.
- **Total:** about 22 M multiply-adds per 100 ms (≈ 0.44 GFLOP/s). This is small on Apple silicon.
- **Store:** about 15 MB.

---

## 2. Training data and objective

**Data.**
- Seamless Interaction, `official_split = train`. Evaluation uses `eval_disjoint` dev and test, and `v3_split` test where `eval_disjoint` has too few multi-interaction sessions.
- "Similar" data means other dyadic face-and-voice corpora extracted with the same pipeline (training/data/), so that the features are identical.

**Streams.** `Windows` cannot chain a session (CCEA2 F3), so EB2 reads from EB6's session cache and stream iterator. What EB2 needs from it, per frame:
- each person's raw live-parity frame x (as above), and p;
- the offline target frame y_t (138 = 2 × 69), for the residual;
- the precomputed future-bin table Y_t ∈ ℝ¹²⁴², with presence bits, masked across interaction ends. It is computed once from cumulative sums over the stream. Stored values are gathers from this table, so they cost no extra memory in training.

The stream:
- A stream is (session, which person is "her").
- A session's interactions are concatenated in a random order each epoch. Between them, the clock advances by softplus(δt_gap), initialised at 30 s.
- The store and h start at (𝓢₀, h₀) at the start of each stream. Each person has her own store.

**Objective (one likelihood, plus two terms that add no equation):**

L = Σ_t Σ_s Σ_{b=1}^{72} −log[ (1 − ω^s_{t,b}) 𝒩_b(Y^s_t; μ̂^s_t, σ̂²^s_t) + ω^s_{t,b} Σ_{j ∈ top₆₄(r^s_t)} r̃^s_{t,j} 𝒩_b(Y^s_t; Ŷ^s_{j}, σ²_mem) ] + β_IB Σ_t KL(𝒩(h^●_t, e^{2ς}) ‖ 𝒩(0, I)) + λ_c L_NCE

**How each term is built:**
- Y^s_t is the realised future from frame t in seat order: from seat ●, her future then his; from seat ○, his then hers.
- The densities are diagonal Gaussians over the coordinates present in the target, in block b only. Each block has its own mixture weight. This is CCEA2 S3's factorisation: a 1242-d density around one stored future would never compete, while a 17-d block of one person's face over one horizon bin can.
- **Recalled components.**
  - Ŷ^s_j = A^s Y_j + a^s is the slot's stored future, mapped by a learned per-(bin, channel) 2×2 mix of the two people into seat order (CCEA3 S1).
  - A^● is initialised at the identity. A^○ is also initialised at the identity, so his future is first compared with what followed for her: the mirror start.
  - What training keeps of that start is learned, not built in.
  - Where slot j's coordinate is absent (not yet lived, face not present, or the 2×2 mix touches an absent half), the component uses the parametric (μ̂, σ̂²) for that coordinate. This is completion (X3 C1). So all components are densities over the same coordinates, and the mixture stays exact.
  - r̃ is r renormalised over the 64 largest weights.
- **Bottleneck.** The KL term is X3 D3's predictive-sufficiency pressure, as a Gaussian channel on the state the decoder reads (CCEA3 G1 repair 1). β_IB is a training hyperparameter (default 10⁻³ nats per coordinate per frame), swept on dev.
- **Contrast.** L_NCE is InfoNCE on the real run only, as EB6 specifies (X2 I31, X3 D2). From h^●_t, score his true next-second features against the same features from 2–20 s earlier or later in the same stream. Default λ_c = 0.1, a training hyperparameter.
- **Units.** Loss is reported in nats per frame per block. The comparison with other entrants uses EB6's common loss; EB2's mixture is trained but not used in the comparison.

**Gradient reach (the point of this revision).**
- Every read at time t sends gradient to K, Λ, g, κ and ρ of *every* slot, however old, because they are projections of stored records under the current weights.
- ∂ℓ_j/∂κ_j = −a_{j,t}, so the hazard learns from recalls at the age they happen: after a minute, or after half an hour of other conversations in the same session.
- The birth gate learns at any age too: log σ(g) is part of every later logit.
- This closes CCEA1 S2 and CCEA2 S1: in EA2, older keys learned only within 60 s.

---

## 3. Why this objective makes her state carry what the Principles ask

- **His future read through her own life (Principle 3).**
  - The ○ seat predicts his next fifty seconds with her weights and *her* records. The only lived outcomes it can recall are hers, stored writer first.
  - The seat map A^○ lets training decide how what followed for her relates to what follows for him: mirrored, swapped, scaled, or not at all.
  - Mirroring is the starting point, not a constraint, and the frozen-identity ablation (§9) measures it.
  - W^○_v is separate from W^●_v for the same reason.
  - Keys and queries share W_q and W_k across seats. So "he is now where I was" is matched in one code, which training must make seat-invariant to be useful.
- **Expectation recalled, and traceable.** A read is a weighted mix of futures that really happened. Its entropy says how many lived moments explain the present, and its coverage rP says how much of that future is already known. Both are label-free reads (X3 C4).
- **What lasts is learned.** The birth gate reads the moment's own surprise ε (write by innovation, X3 B1) and the re-encoded record. Hazard κ, recovery ρ and use gain β are trained only through later reads that lower the loss.
  - Strengthening by use (β > 0) and habituation (β < 0) are both reachable, within c̄.
  - κ can approach 0 (κ̄ σ(·)), so a moment can come to be kept indefinitely (CCEA3 m4).
  - Recovery is per slot (ρ_j), not one global scalar (CCEA3 m4).
- **Slow consequences can be held as episodes.** Values reach 51 s (CCEA3 S2), and the reach is a configuration. A moment whose outcome unfolds over half a minute can be recalled whole after one occurrence.
- **Internal time (Principle 2, arousal-like).** Δ depends on the state and on what was just recalled (X2 I13).
- **One likelihood (Principle 10).** Nothing in the objective is about a named situation.
- **Her own act is a habit prior (CCEA3 G1 repair 3).** The her-seat parametric head is trained on the population's next face and voice. It is π₀ in the sense of X3 C2: a learned default.
  - What living rewrites is the store. Her records and what followed them enter her forecast through m (into h, and so into μ̂), and through the recalled components of the mixture.
  - The share of her act that comes from living is therefore measurable: the drop in her-seat likelihood when the lived store is replaced by the prior records alone (§9).

**What Seamless cannot train, said plainly:**
- **Valence.** Seamless has no body variables (X1 K1; X3 D6), so what it trains is perception, expectation and coupling. Valence will be defined only through the body port, once the operator attaches one (X3 C4: the forecast drop of an innate deficit). Until then, the affect reads offered are the operation's own quantities: Δ, ‖ε‖, the entropy and coverage of r, and the use traces. No probe fitted to an external label is offered.
- **Long timescales.** κ and ρ learn up to session scale (about 36 minutes and roughly 9 interactions). Days are not in the data.
- **The state may still be mostly turn phase.** Turn phase is now a known input, so the state has less reason to re-encode it. The test that the same turn phase lands in different state regions is in §9 (X1 T4).

---

## 4. Configurations the operator chooses (none set here)

| Configuration | What it sets | Default for Seamless training |
|---|---|---|
| N_max | live store capacity | no eviction in training; dev scored at 1024 and 4096 |
| horizon bins | the reach of a lived future | nine bins to 51.2 s |
| birth stride | births every ⌈0.1 s / δt⌉ frames, with w = the lived time each birth stands for | one birth per 100 ms |
| clock across absences (`own.time`, `mourn.drains`) | what T does while she is off or alone: wall time, a warped c(δt) (X3 B7), or stopped | learned δt_gap between interactions |
| mass floor (the round-AB singular evening) | whether any record's mass may be held at a floor, so it is never dropped | none; the operation can learn κ → 0 itself |
| key refresh | after a weight update, whether stored h_j are recomputed by replaying stored feature streams (X3 A7) | not needed: within a stream h_j drifts by at most ~36 optimizer steps |
| `K4_reading` | live: mask his half of the value (P his-half = 0) and his features in the record, keeping him as conditioning in the query | off in Seamless. In training, the mask is applied to a random 25 % of streams, so either setting runs without retraining. |
| ϑ_N `need_acts_stored` | live: what her half of a record holds: her realised act, the need-free act, or a mix by exponent ϑ_N | n/a (no needs in Seamless) |
| act source | live: drive the face from the parametric mean, or sample a branch (choose the component by ω and r̃, then draw) (CCEA3 S4) | n/a in training |
| need port (query) | q ← q + W_d d with W_d ≥ 0 and zero at d = 0: a need may change which records come to mind, not what they hold (X3 D6) | off |
| need port (read-out) | an overlay on ŷ that the state never reads back (X2 I24, X1 K1) | off |

**What could reach Claude (CCEA3 G2; nothing decided).** The handle is the read r^●_t, meaning which lived moments are being recalled now, and, if the operator chooses branch sampling, which branch was drawn.
- Records hold the live recogniser's word stream as recorded feature data. So a later coupling *could* use the words that followed the recalled moments, selected by her state.
- Whether and how anything is offered is the operator's (`send_snippets`, K9, Q36, K4). No text is proposed, and no number is shown to Claude.

---

## 5. Comparison with existing operations

| Operation | What it shares | What this adds or does differently |
|---|---|---|
| **Softmax attention** | Read (1) is attention. With π_c λ_{j,c} = 1/√d_k, use and age terms zero, all of P = 1, and the bias log σ(g) + log w set to ½‖k_j‖²/√d_k − C, the logit is qᵀk_j/√d_k plus a constant in j. Then (1) is softmax(qKᵀ/√d_k) Y. The sign is **+**, which fixes EA2's error (CCEA1 m1, CCEA3 m1; checked privately). This is a special case of the read with a free bias. The trained gate reads ũ linearly, so it reaches the case only approximately. | Values are lived futures, so "what followed the earlier moment like this" is one hop rather than an induction circuit. Values reach 51 s with progressive fill and masks. Survival is learned per record, and cost is bounded live. |
| **Forgetting Transformer** (Lin et al., ICLR 2025, as read by CCEA1) | A data-dependent log-decay added to softmax logits. | FoX's decay is a product of forget gates over the intervening tokens, set by the query side's path. Here, −κ_j a_j is set by the *record* (each moment carries its own hazard) and runs on clock time, so a gap of hours is one step. There is also a bounded use term, which FoX lacks. |
| **RAFT** (Han et al., ICML 2025, as read by CCEA1) | Retrieves what *followed* similar past patches. | RAFT works on one series, with a fixed retrieval set and no learned survival. Here: two people, two seats, a learned metric per record, and an online, bounded store. |
| **Memorizing Transformers, kNN-LM** | A large (k, v) cache; kNN-LM mixes parametric and retrieved distributions. | Their keys are cached and go stale, eviction is FIFO, and values are same-time states or next tokens. Here keys are recomputed from raw records, eviction is by reachable logit, values are multi-horizon two-person futures, and the mixture is per block with completion. |
| **Neural Episodic Control** | Values are outcomes, read by a kernel. | NEC stores scalar returns with LRU eviction and a fixed metric. Here: full futures with no reward (Principle 6), a learned metric and lifetime, and two seats. |
| **SSMs (S4, Mamba)** | Line (2) is a diagonal selective SSM in ZOH form with δt. | Δ is set by the state and the recall. A fixed-size state cannot recall the future after many arbitrary rare moments (Zoology, Arora et al. 2023; Jelassi et al. 2024). The store can. The price is that it is not a parallel scan. |
| **Linear attention, DeltaNet, Titans, fast weights** | An online memory with a surprise-gated write; Titans' persistent memory corresponds to the prior records. | A d_k × d_v matrix holds about d_k items before they interfere. Records do not interfere, and each has its own lifetime. The price is O(N) per read. |
| **LSTM, GRU** | h is a gated cell in spirit. | They cannot keep one rare moment for an hour without reserving state for it in advance. |
| **NTM, DNC** | Content addressing; DNC's usage vector and allocation resemble c and eviction. | DNC needs an N × N link matrix to get "what followed". Here the record carries its own fifty-second future. Writes are append-only: a lived moment is never edited, only its standing changes. |
| **Modern Hopfield networks** | (1) is one Hopfield retrieval step. | A per-pattern metric and prior, turnover, and patterns re-encoded under the current weights. |

**What it can learn that none of them does alone:**
- one-shot recall of what followed a rare moment, out to fifty seconds, at bounded live cost;
- a record's lifetime and use effect learned from reads at any age;
- branches kept apart, per block;
- reading the other through the outcomes of one's own life, with the mapping between the two learned.

**What it is not:** more expressive than a full-session Transformer. Its claim is the inductive bias and bounded cost, on scarce two-person data.

---

## 6. Ingredients used (cited to the X-files) and left out

| Ingredient | X-file | Where |
|---|---|---|
| Episodic store, values filled in by what followed, **progressively** | X1 S8 (R22 A8, R25 C10, R27 Fx2, R31 J4) | Y with the age mask P; birth at the moment |
| Evidential slot memory, per-coordinate precision and mass | X3 A1 + C1 (R77 CA1; CCA1) | Λ, π, log σ(g); completion in the mixture |
| Stored records, keys recomputed under the current encoder | X3 A7 (R111 DI3, R112 DJ1) | the record (h, x, ε); all projections at read |
| Presence as a point of the domain | X3 B8 (R77, R120 DR1, R121 DS2) | presence bits in P and in p; masked density |
| Learned forgetting hazards per slot | X3 B5 (R77 CA1, R78 CB2, R81 CE2) | κ_j, now able to approach 0 |
| Consumable key mass, depletion and regrowth | X1 U5 (R31 J4, R29 Gn2, R32 In1); X2 I8 (R42 T4: reading changes the store) | the use trace c with per-slot recovery, bounded by tanh |
| Conserved competition for capacity | X2 I12 (R39 Q3, R43 U3) | the softmax; live eviction |
| Births at zero weight | X3 B13 (R119 DQ1, R123 DU2) | log σ(g) ≤ 0; slots born with empty futures |
| Write by innovation | X3 B1 (R123–R125, R87 CK5); X2 I9 (R35 Kn1, R39 Q1) | the gate reads the whitened residual ε |
| One generator in two seats | X2 I2 (R41 S4, R39 Q4); X1 S2; X3 A8 (R94 CR1, R92 CP5) | tied φ, W_q, W_k and line (2) across seats |
| Reading him through her own generator, branches kept | X3 A9 (R103 DA5, R117 DO3, R118 DP1) | the ○ read of her store, the seat map A^○, and the block mixture. Note the analogy: R117's finding is about branch means of commands. Carrying it to futures is my step, not the source's (CCEA3 m2). |
| State-dependent step size | X2 I13 (R35 Kn2, R34 N2) | Δ in (2) |
| Log-spaced timescales | X1 S5 (R23 F3); X2 I4 | initialisation of a_h; the horizon bins |
| Elapsed-time step and clock | X3 B7 (R79, R80 CD4, R122–R124) | δt in (2) and (3); age on T; the lived-time weight w |
| Own acts as known inputs | X3 B3 (R81 CE6, R125 DW1) | her features enter as inputs |
| Population prior plus per-person fast part | X3 D4; X2 I5 (R53 AE1, R54 AF1) | θ and 𝒮₀ shared; the lived store is per person |
| Habit prior | X3 C2 (R69 AU2, R70 AV1) | the her-seat parametric head, named as π₀ |
| Affect as reads of the operation | X3 C4 (R89 CM6, R112 DJ1) | Δ, ‖ε‖, the entropy of r, coverage |
| Multi-horizon likelihood of both people | X3 D1 (R57 AI6, R61 AM2) | the objective |
| Predictive-sufficiency bottleneck | X3 D3 (R109 DG2, R82 CF1, R88 CL2) | the KL term |
| Contrastive matched null | X2 I31 (R46 X2); X3 D2 (R59 AK2) | L_NCE, on the real run only |
| Need keys a read, never shifts a mean | X3 D6 (R89, R101 CY2, R102 CZ2) | the operator's query port |

**Deliberately left out:**
- **Rewriting values on recall** (X2 I8's reconsolidation of v). Values stay recorded data. Recall changes only a record's standing.
- **Consolidation into a slow map** (CCEA3: "no merge and no slow write"). It needs a second state and its own line. That is EB4's join, and it is not added here.
- **Act residual** (X2 I28): keying by what she caused rather than by co-occurrence. It is still a possible one-subtraction change to φ(x^her).
- **Joint bilinear dyad state, coupled signed bodies, origin split, yield or hysteresis forms, oscillators, regime posterior.** These are as in EA2. Each would need a line.

---

## 7. Forward pass (pseudo-code, 30 lines)

```
# B streams, S=2 seats, N slots, d_h=256, d_k=32, D=1242 (2 x 9 bins x 69), G=72 blocks
def step(x, p, dt, y_now, Ycur, prescur, st):            # x: raw frames [B,2,...]; y_now: [B,138]; Ycur: [B,1242]
    z = stack([cat(phi(x[:,0]), phi(x[:,1]), p[:,0]), cat(phi(x[:,1]), phi(x[:,0]), p[:,1])], 1)  # [B,S,137]
    u = cat(LN(st.h), z, -1)                                # [B,S,393]
    q, pi = u @ Wq.T, pi_max*sigmoid(u @ Wpi.T)             # [B,S,32]
    R = st.Ucache                                           # [B,N,393] ũ = [h_j; phi(x_j); p_j], once per chunk
    K, Lam = R @ Wk.T, lam_max*sigmoid(R @ Wl.T)            # [B,N,32] (cached per chunk)
    g, kap, rho = cat(R, st.E, -1) @ wg, kap_max*sigmoid(R @ wk), softplus(R @ wr)   # [B,N]
    T = st.T + dt; age = T[:,None] - st.Tj                  # [B,N] seconds
    l0 = logsigmoid(g) + log(st.w/.1) - kap*age + c_max*tanh(st.c/c_max) + .5*log(Lam).sum(-1)
    l = l0[:,None] - .5*((pi*q*q) @ Lam.mT - 2*(pi*q) @ (Lam*K).mT + pi @ (Lam*K*K).mT)   # [B,S,N]
    r = softmax(l, -1)                                      # eq (1) weights
    P = st.pres * (age[...,None] >= bin_end)                # [B,N,D] lived bins only
    num, cov = r @ (P*st.Y), r @ P                          # [B,S,D] two matrix products
    m = einsum('sod,bsd->bso', Wv, cat(num/cov.clamp(min=1e-6), cov @ Pool, -1))  # eq (1) [B,S,64]
    Dl = dt[:,None,None]*softplus(lowrank_WD(cat(LN(st.h), m, -1)) + bD)
    e = exp(-Dl*a_h); h = e*st.h + (1-e)*(z @ Bm.T + m @ Cm.T)   # eq (2) [B,S,256]
    beta = beta_max*tanh((h*wbeta).sum(-1) + bbeta)         # [B,S]
    c = exp(-dt[:,None]*rho)*st.c + dt[:,None]*einsum('bsn,bs->bn', r, beta)   # eq (3) use
    eps = mask(y_now)*(y_now - st.mu1)/st.sd1               # [B,138] residual from the last step's forecast
    st = st.append(h=st.h[:,0], x=x, E=eps.detach(), Tj=T, w=dt*stride, c=0, Y=Ycur, pres=prescur)  # eq (3) birth
    if live: st = st.keep_top(N_max, by=l0 - c_max*tanh(st.c/c_max) + c_max)    # eq (3) evict by L-bar
    hz = h + exp(sig)*randn_like(h) if training else h      # bottleneck noise, read-out only
    mu, logvar = MLP_dec(cat(hz, m, -1)).split(D, -1)       # [B,S,D]
    om = sigmoid(cat(hz, m, -1) @ Wom.T)                    # [B,S,72]
    return (mu, logvar, om, r, P), st.set(h=h, c=c, T=T, mu1=mu[:,0,bin1], sd1=exp(.5*logvar[:,0,bin1]))
# loss: per block b, -log[(1-om) N_b(Y; mu, e^logvar) + om * sum_{top64 r} r~ N_b(Y; A^s Y_j + a^s (completed), s2mem)], masked
```

- Ycur and prescur are gathers from the stream's precomputed future table at the birth frame. The mask P hides each bin until it is lived, so nothing leaks.
- Live, Y and pres are filled bin by bin as each bin closes.
- The birth record stores h^●_{t−1}, the state before this frame. Its key is then built from u^●_t = [h_{t−1}; z_t], and its first value bin is frame t+1. A query at t' also uses [h_{t'−1}; z_{t'}], so recalled bin 1 is the frame after the present, as it should be. This fixes EA2's off-by-one (CCEA1 m2).

## 8. Training recipe

- **Batches:** 64 streams (32 sessions × each person as "her").
- **Chunks:** truncated backprop over 600-frame chunks.
- **Carried across chunks, detached:**
  - h, c and the clock;
  - the records, which are data;
  - for each slot, the forward sensitivity ∂c_j/∂ρ_j, updated by s ← e^{−δtρ}(s − δt c). This is exact forward-mode for a diagonal recurrence, one scalar per slot, so ρ learns at any range.
  - β's effects beyond one chunk are truncated. This is stated as a limit.
- **Record projections:** the record projections (Ũ, K, Λ, g, κ, ρ) are computed once per chunk with the current θ. That is exact, since θ is constant within a chunk, and their gradients accumulate over the chunk's reads. Stored h_j drifts by at most the ~36 optimizer steps of one session.
- **No eviction in training** (CCEA2 S1b). A session of about 21,600 frames gives about 21,600 slots × 3.6 kB ≈ 78 MB per stream, about 5 GB for 64 streams. Activations are checkpointed every 50 frames (CCEA2 S4).
- **The read** is the expanded quadratic, so no [B, S, N, 32] tensor is formed (CCEA2 S4). Logits, biases, c and the softmax are in fp32; the rest is bf16.
- **Frame-rate augmentation** (F8): drop frames at random so that δt ∈ {0.1, 0.2, 0.3} s, with w = δt. The softmax then weights records by the lived time they stand for, which is what makes the read rate-invariant (CCEA1 m3).
- **K4 mask:** on a random 25 % of streams (§4).
- **Optimiser:** AdamW, lr 3·10⁻⁴, cosine decay, weight decay 0.01, clip 1.0.
- **Initialisation:**
  - a_h log-spaced;
  - κ bias so that lifetimes spread over 10 s to 10 h;
  - ρ bias so that 1/ρ ≈ 30 s;
  - w_β small;
  - A^s = I;
  - prior records' values drawn from train futures;
  - ω bias σ⁻¹(0.3).
- **Throughput (estimated, not measured):**
  - The value read dominates: on average about 11 k slots × 1314 × 2 seats × 2 products per stream-frame.
  - With about 2.8·10⁸ stream-frames per epoch, this is memory-bound, roughly 8–15 h per epoch on one desktop GPU. That is the slowest of the entrants, as CCEA2 minor 7 expected.
  - **Option:** read values over the top 512 weights in training only, and score the gap to the full read on dev as an ablation.
- **Learnability gate** (X1 T4; CCEA2 run plan): about 2 GPU-hours on 2 % of sessions. EB2 continues only if it beats the GRU at 0.5–2 s on later interactions of a session.

## 9. Baselines and pre-registered ablations

All entrants use EB6's shared encoder, decoder head, live-parity inputs, session streams, common loss and parameter budget (±10 %, without the shared head). Scores are nats per frame by horizon, seat and interaction index within a session, on `eval_disjoint` test, with person-bootstrap intervals.

**Baselines:**
1. GRU and Mamba-2, with no store.
2. Gated DeltaNet, with memory of equal bytes to the live store.
3. **A FIFO future-valued cache (the nesting baseline):** this operation with κ = 0, β = 0, constant g and Λ, π, and FIFO eviction at N_max. This is plain causal attention whose values are futures (CCEA2 J2).
4. A Memorizing-Transformer-style cache with same-time values.
5. A causal Transformer with a full-session KV cache: the upper bound for recall (CCEA2 minor 6).

**Decision rule.** EB2 counts only if it beats baseline 3 by more than the spread across seeds, on 2–50 s horizons over later interactions. Otherwise it is scored as baseline 3.

**Ablations, each with its prediction written before training:**

| Removed or frozen | Predicted change |
|---|---|
| the store (m ≡ 0, ω ≡ 0) | NLL rises mainly on later interactions of a session. The first interaction barely changes. |
| keys stored at birth and never recomputed (EA2's form) | no difference on the first interaction. Worse on later interactions, by more as the age of the useful records grows. |
| horizons cut to 4 s | the gain at 5–50 s disappears. Below 4 s, unchanged. |
| A^○ frozen at the identity | his-future NLL rises, more on channels whose relation between the two people is not a mirror (head yaw, who speaks) than on smile muscles |
| W^○_v = W^●_v | a smaller rise than the frozen A^○ |
| use and age terms (β = 0, κ = 0) | equal to baseline 3 within noise if retention does not matter. If it does, worse on third and later recurrences of similar moments. |
| eviction by mass instead of by L̄ (at N_max = 1024) | worse than by L̄ at small N_max, and equal at large N_max |
| precision caps removed (λ̄ = π̄ = ∞) | unstable training or a read entropy that collapses on some frames |
| the bottleneck (β_IB = 0) | slightly better NLL, and fewer distinct state regions per turn phase in the X1 T4 test |
| turn phase removed from p | the dominant principal axes of h align with who is speaking |
| lived store replaced by prior records alone, her seat | the share of her-seat likelihood owed to living. Predicted to grow with interaction index. |

## 10. Every EA-critic objection to EA2, and its repair here

| Objection | Repair (named) | Where |
|---|---|---|
| CCEA1 S1, CCEA2 S2: the use term runs away; winner-take-all | **monotone mass, bounded use:** mass in closed form log σ(g) + log w − κ a, never rising; use as c̄ tanh(c/c̄), with β̄ tanh(·) gains and per-slot recovery | (1), (3), §1 bounds |
| CCEA1 S2, CCEA2 S1: older keys learn only within 60 s; stale keys | **raw records, keys recomputed:** the record (h, x, ε) is stored; K, Λ, g, κ and ρ are projections of it under the current θ; no eviction in training; forward sensitivity for ρ | (1), (3), §2, §8 |
| CCEA1 S3: eviction ignores precision; λ unbounded | **eviction by largest reachable logit L̄**, with bound; **caps** λ̄ σ(·) and π̄ σ(·) | (3), §1 |
| CCEA2 S3, CCEA1 m4: the mixture will not train in 730 dimensions; absent coordinates scored | **block mixture** (72 blocks, one ω each); **stored presence bits**; completion by the parametric component; masked renormalised read | §2, (1) |
| CCEA2 S4: a 26-GB read tensor | **the read as matrix products** (expanded quadratic); checkpointing | (1), §7, §8 |
| CCEA3 S2: fixed 4-s horizon | **progressive fill to 51.2 s**, bins as configuration, unlived bins masked | §1, (1) |
| CCEA1 m1, CCEA3 m1: sign in the reduction | **+½‖k‖²/√d_k**, with the scale | §5 |
| CCEA2 count, CCEA3 m3, CCEA1: hidden ε function in the birth gate | **gate reads the whitened residual** that the forward pass already has (μ̂ from the last step, y now) | where-list |
| CCEA1 m2: off-by-one between key and value | record h_{t−1} with x_t; values from t+1 | §7 |
| CCEA1 m3, F8: frame-rate dependence | use scaled by δt; mass weighted by lived time w; birth stride as configuration; frame-rate augmentation | (1), (3), §4, §8 |
| CCEA3 S1: self-projection built into the ○ recall | **learned seat map** A^s (identity start), and seat-specific W_v; frozen-identity ablation | §2, §9 |
| CCEA3 S3: K4 and ϑ_N decided by construction | `K4_reading` and `need_acts_stored` as configurations, with K4 trained under both settings | §4 |
| CCEA3 S4: the mixture never reaches her act | `act source` configuration: mean or a sampled branch | §4 |
| CCEA3 m4: κ > 0 strictly; global ρ | κ = κ̄ σ(·); ρ_j per record | where-list |
| CCEA3 m2: provenance stretch | "by analogy", stated | §6 |
| CCEA3 G1 (shared): a forecaster is not yet her state | bottleneck KL; causal turn phase as input; the her head named as habit prior π₀, with what living rewrites; valence only through the body port | §2, §3 |
| CCEA3 G2 (shared): the handle to Claude | the read r^● and any sampled branch, named; nothing decided | §4 |
| CCEA2 F3 (shared): the loader cannot chain sessions | EB6's session cache and stream iterator, with what EB2 needs from it listed | §2 |
| CCEA2 F5 (shared): offline streams leak future | inputs are live-parity only (vad_live turn phase, stt_word_emits, delayed text) | §1 |
| CCEA2 minors 1–3, 5–7 | learned Mimi code embedding; presence-weighted bins; vad and face_present dropped from targets; session streams; full-session Transformer baseline; throughput estimate | §1, §8, §9 |
| CCEA1 (originality): RAFT and the Forgetting Transformer | compared | §5 |

None of these adds an equation. Two remain open and are stated as limits:
- consolidation of many records into a general association, which needs a second state (EB4's join);
- β's effects beyond one training chunk.
