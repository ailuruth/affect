# EC1: the map family as one code base

Designer EC1, round EC, 2026-12-21. Slot: EB3 (the map of lived futures) with EB1 (the elastoplastic map) as its one-bin arm and the Gated DeltaNet arms reached by settings, with every EB repair applied. No training, no data and no simulation was run. Private algebra checks in /tmp/claude-0/EC1/ (chk.py: the exact two-rate step against a matrix exponential to 1·10⁻¹⁴; the plastic-part identity to 7·10⁻¹⁶; the write eigenvalues in [0, 1]; the τ = 0 nesting exact) are not evidence. The text derives each of them.

---

## The three equations

For seat r ∈ {∘ her, • him}, processed step t, and elapsed time Δt_t:

$$
\textbf{(1) map}\qquad M_t \;=\; \underbrace{W_0+\gamma_t\odot(M_{t-1}-W_0-S_{t-1})+\alpha_t\odot S_{t-1}}_{\bar M_t}\;+\;\underbrace{\sum_{r}\operatorname{diag}\!\Big(\beta^r_t\odot m^r_t\odot\big[\,Y^r_t-(\bar M_t\odot K^r_t)\,\mathbf 1_K\big]\Big)K^r_t}_{U_t}
$$

$$
\textbf{(2) elastic part}\qquad S_t \;=\; \operatorname{clip}\!\big(\sigma_t\odot S_{t-1}+U_t,\;-\tau,\;\tau\big)
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(h),\ \log\sigma^{2\,r}_t(h)\big) \;=\; \big(L\,G_h\,M_t k^r_t,\ 0\big) \;+\; D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_t k^r_t;\ S_t k^r_t;\ M_t q^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(h)\Big)
$$

**The objects.**
- M_t ∈ ℝ^{P×K} is the whole map and S_t ∈ ℝ^{P×K} its elastic part. The lasting (plastic) part W_t = M_t − W₀ − S_t is implied and never stored. W₀ ∈ ℝ^{P×K} is the population map, a trained parameter.
- **Rows are futures.** P = 2 × n_H × F = 2 × 10 × 68 = 1,360. A row is one live channel c (F = 68, §1), of one person o in seat order (self, then other), in one horizon bin h. **Bins double:** bin h is the window (b_h/2, b_h] after a moment, with b_h = 0.1·2^h s, h = 0…9. They tile (0.05 s, 51.2 s]. Bin 0 is the next 100-ms frame. Bin h is **exactly the common loss's target window at τ = b_h** (EB6 §1.1: the late half (τ/2, τ]), so the map's rows and the harness's targets coincide at ten horizons.
- **Columns are slots of lived context.** Keys and queries lie on the simplex with exact zeros: k^r_t = sparsemax(ℓ^r_t / T), ℓ^r_t = W_k c^r_t + b_k; q^r_t = sparsemax((W_q c^r_t + b_q + G_need d_t)/T).
- **Y^r_t ∈ ℝ^P is what actually followed, as known at t.** Row (o, h, c) is the presence-weighted mean of live channel c of person o over (s + b_h/2, s + b_h], where s = s_h(t) is the processed moment whose bin h closes at this step (the earliest processed moment with s + b_h ≤ t that has not yet written bin h). It comes from the harness's read-only `lived` handle (H3): trailing means of live channels on the 100-ms grid, cut at the interaction's start and end. It is not a function of θ.
- **K^r_t ∈ Δ^{P×K} is the delayed-key matrix.** Row (o, h, c) is k^r_{s_h(t)}, recomputed by sparsemax at the current T from the key **logits** ℓ held in a ring of 512 steps (51.2 s). A row is zero if no moment closes bin h at t.
- **m^r_t ∈ [0,1]^P is the row write weight:** the window's presence share for that person and channel × the ring validity of moment s_h(t) (0 for any moment before the last gap) × the operator's write factors (§8): `self_write` s^∘ on rows holding her features, and `k4_write` s^• (per channel group) on rows holding his. On a gap step m = 0 everywhere.
- **Read (3).** G_h ∈ ℝ^{(2F)×P} is a fixed linear interpolation, in log₂ h, between the two bins that bracket horizon h (at h = b_j it selects bin j). L is the harness's shared linear path (H1), here per person 68 → 69 target channels, initialised at the identity on matched channels. Π applies one linear map per bin (136 → 16, shared over bins) to each read. VIB and D_θ are the harness's shared 64-d code and decoder; κ_t its known inputs; φ(h) its horizon embedding.

**Where-list** (one linear head H on c, then one named primitive each; per row p, broadcast over slots, so the 2 × 2 step below is per row):
- **Context:** c^r_t = MLP_θ(LN(x^r_t)), a stated MLP 470 → 512 → 512 (GELU), **deterministic** (x in §1).
- **Rates, decided at t − 1 from both seats** (a• = head of c^•_{t−1}, a∘ of c^∘_{t−1}; row-group heads of 20 outputs, person-in-seat-order × bin, broadcast over the 68 channels, plus a static per-row bias):
  - r_γ = softplus(a_γ^∘ + a_γ^• + b_γ): the plastic rate;
  - r_λ = r_γ + softplus(a_λ^∘ + a_λ^• + b_λ): the elastic rate, **never slower than the plastic rate** (CCEB1 EB1-S1);
  - r_ζ = softplus(a_ζ^∘ + a_ζ^• + b_ζ): the consolidation rate.
- **The exact two-rate step** over Δt (the closed-form exponential of the 2 × 2 block of (S, W) with dS/dt = −(r_λ + r_ζ)S, dW/dt = r_ζS − r_γW). With ρ = r_λ + r_ζ − r_γ = softplus(·) + r_ζ ≥ r_ζ:
  - γ_t = e^{−Δt·r_γ} (the plastic part's survival);
  - σ_t = γ_t·e^{−Δt·ρ} (the elastic part's survival);
  - χ_t = γ_t·(r_ζ/ρ)·(1 − e^{−Δt·ρ}) (the share of the elastic part moved into the plastic part over Δt);
  - α_t = σ_t + χ_t (what remains of the old elastic part inside the map).
  - On a gap step Δt is the operator's `absence_clock` applied to the gap's length (§8).
- **Write gain:** β^r_t = (1 − e^{−Δt·softplus(a_ρ^r)}) ⊙ softmax_r(a_π^∘, a_π^•) ⊙ min(1, c_δ/|δ^r_t|), with δ^r_t the bracket of (1). Named once, as four factors: **gain** (ZOH in Δt), **seat share** (Σ_r ≤ 1), **write factors** (inside m), **influence bound** (`innovation_bound`, ∞ by default in one arm). Per row group.
- **Threshold, static by default:** τ = τ_max · sig(b_τ) sig(b̄_τ)ᵀ ∈ [0, τ_max]^{P×K}, with b_τ ∈ ℝ^P and b̄_τ ∈ ℝ^K trained parameters. A context-dependent τ is an arm.

**Standard primitives used by name:** matrix products; sparsemax (Martins and Astudillo 2016); softmax over the two seats; softplus; exp and expm1; elementwise clip; LayerNorm; one stated MLP; a fixed linear interpolation G_h; VIB (Alemi et al. 2017, the harness's); a ring buffer, used as attention uses its KV cache. Nothing else.

### Honest count, and longer or shorter than EB3

- **Three display lines, three assignments:** M_t, S_t, the read. M̄_t and U_t are underbraced sub-expressions written in place (CCEB2's repair to EB3's comma), reused in (2). W is implied. γ, σ, χ, α are closed-form entries of a 2 × 2 matrix exponential, projections of the rates; they are where Mamba's Ā = exp(ΔA) is.
- **Against EB3, line by line** (character counts of the plain forms, /tmp/claude-0/EC1/len.py):
  - line (1): **the same length** (94 against 94). λ becomes α.
  - line (2): **shorter** (30 against 42). The leak (1 − ζ) leaves the line: consolidation is now inside the exact step, as χ.
  - line (3): **longer** (92 against 69). The whole of the growth is the shared harness head written out (L G_h for the H1 path, VIB and κ). EB3 hid the same head inside "Dec".
  - **The state lines (1)+(2) are 9 % shorter; all three are about 5 % longer.**
- **The where-list:** it loses ζ, the two context heads of τ (a_o, a_k) and the Gaussian output of c; it gains ρ, σ, χ, α (one closed form) and the influence bound. It has the same number of items as EB3's (context, keys, rates, gain, threshold), and the threshold is now a parameter, not a gate.
- **Against EB1:** EB1's three lines are this operation with n_H = 1, the delay of one step and only the self rows (§4.1). EB1's line (2) carried (1 − κ) before the clip; here that is χ in the exact step. So the code base trains EB1 as an arm at no extra line.

### The identities behind (1)–(2)

- **Plastic part.** Substituting (2) into W = M − W₀ − S:
  **W_t = γ_t W_{t−1} + χ_t S_{t−1} + shrink(σ_t S_{t−1} + U_t, τ).**
  The plastic part takes exactly three things: its own decayed past, the exact consolidation of the held elastic part over Δt, and the excess of the new elastic content beyond the threshold (the yield). Nothing else.
- **The exact step.** The 2 × 2 matrix exp(Δt·[[−(r_λ + r_ζ), 0], [r_ζ, −r_γ]]) has entries σ, 0, χ, γ as written (checked against a numerical matrix exponential over Δt from 0.1 s to 10⁵ s). χ is computed as γ·(r_ζ/ρ)·(−expm1(−Δtρ)), stable at small Δt; r_ζ/ρ ∈ [0, 1] because ρ ≥ r_ζ.
- **The elastic part's content never outlasts the plastic part's.** σ + χ − γ = −γ(1 − e^{−Δtρ})·softplus(·)/ρ ≤ 0. So α ≤ γ at every Δt, for every value of the heads: the λ ≤ γ requirement holds in its exact form.
- **Within one 100-ms frame** χ ≈ γ r_ζ Δt and σ ≈ e^{−(r_λ+r_ζ)Δt}. That is EB3's (1 − ζ)clip(λS + U) with ζ ≈ r_ζΔt, up to first order. **Across a gap** of length Δt with r_γΔt small and ρΔt large, χ → r_ζ/(r_λ + r_ζ − r_γ): the continuous system's share (CCEB3 EB1-S1, EB3-S1). What is held when an interaction ends is now consolidated or lost by **learned rates and the operator's clock**, not by where a factor sits in a line.

---

## In words

- She keeps one map from "where we are now" to "what happens to each of us in each of the ten doubling windows of the next 51 s". It is written late. 0.1 s after a moment its first bin is corrected toward what came; 0.2 s after, its second; 51.2 s after, its tenth. Each correction is written against the key of the moment whose future it is.
- Read with the present key, M_t k is already a forecast of both people at ten horizons, in the harness's own target windows. The shared decoder adds a residual and the spread.
- Each correction is split entry by entry. What stays within a fixed, learned threshold is elastic and fades within seconds. The excess is plastic and fades over hours. Between frames, and across absences, the elastic part also passes a learned share of itself into the plastic part at a learned rate, in closed form.
- Columns are slots of lived context with exact zeros. Entry (p, j) is "what row p's future has been after moments like slot j".
- Both seats write the one map and read it in their own seat order, so what she learns about him is part of the map she acts from. Nothing names what a slot is about, which futures matter or how long anything lasts.

---

## 1. Shapes, parameters, state, cost

### Inputs (harness v2; live-parity only, in the state path and out)

**Live channels of each person, f ∈ ℝ^{68}** (these are the map's rows and Y's columns):
- `face_bs` (52), `head_deg` (3), `head_xyz` (3), `voice` (9: f0_st, voiced_share, energy_db, vad_live, BU, r, q, BRE, a_on);
- **one live speech row:** the live recogniser's emission rate, log(1 + `stt_word_emits`) (clipped to 3 as in EB6 §2.1). It replaces EB3's offline "speech share" (CCEB2 EB3-S1; CCEB3 G5). `vad_live` is already in voice.
- Standardised with train-split statistics over present frames only; NaN set to 0 after the presence bits are taken (loader facts F4, F6).

Offline `speech`, `word_onsets` and released text are **loss targets only**, read by the harness decoder. They never enter x, Y or the ring.

**Context input x^r_t (470):**
- e^r_t and e^{r̄}_t, the harness's shared per-person embeddings E_in (2 × 128; they already carry the face, voice, Mimi codes, live word emissions and live text);
- the bin-0 innovation of this seat, δ^r_t restricted to bin 0, for both people (2 × 68 = 136): the next-frame surprise the pass already has (X2 I28's act residual, free);
- the map's prior read at the last key, P_m(LN(M̄_t k^r_{t−1})) (1,360 → 64);
- the continuous part of κ_t (6): `vad_live` of both people, face presence of both, the gap flag, log Δt. The coded live one-hots (`who_live`, `floor_live`) are **not** read by the core (CCEB3 G4);
- the configuration inputs (7): s^∘, s^• for four channel groups (face, head, voice, words), 1/c_δ; and the role bit (1).

### Parameters (default n_H = 10, F = 68, P = 1,360, K = 128, C = 512)

| Parameter | Shape | Count |
|---|---|---|
| W₀, the population map (innate and temperamental prior) | 1,360 × 128 | 174,080 |
| static per-row rate biases b_γ, b_λ, b_ζ | 3 × 1,360 | 4,080 |
| static threshold factors b_τ (per row), b̄_τ (per slot) | 1,360 + 128 | 1,488 |
| LN on x, MLP_θ 470 → 512 → 512 | | 504,748 |
| head H: ℓ (128), q̃ (128), a_ρ, a_π, a_γ, a_λ, a_ζ (5 × 20) | 512 × 356 + 356 | 182,628 |
| P_m with its LayerNorm (prior read 1,360 → 64) | | 89,824 |
| Π (one per read: 136 → 16, shared over the 10 bins) | 3 × 2,192 | 6,576 |
| L (H1 path, per person 68 → 69, shared over bins and seats) | 68 × 69 + 69 | 4,761 |
| sparsemax temperature T | 1 | 1 |
| G_need (configuration; zero and frozen on Seamless) | n_d × 128 | 0 trained |
| **Core total** | | **≈ 0.97 M** (EB6's 1.0 M ± 10 % budget) |

Shared and not counted (harness): E_in, Mimi and text tables, W_z (d_r = 3 × 160 + 512 = 992 → 128), D_θ, the contrast. The core has no decoder of its own and no own bottleneck (CCEB1 EB1-m2; CCEB2 EB1-m1).

### State per stream (carried across steps, interactions and, live, days)

| Item | Shape | Numbers |
|---|---|---|
| M, the whole map | 1,360 × 128 | 174,080 (fp32) |
| S, its elastic part | 1,360 × 128 | 174,080 (fp32) |
| ring of key **logits** ℓ, both seats, with validity bits | 512 × 2 × 128 | 131,072 (fp16) + 1,024 bits |
| c_{t−1}, k_{t−1}, rates for the next step | 2 × (512 + 128) + 3 × 1,360 | 5,360 |
| live trailing sums for Y (live only; in training the `lived` handle) | 513 × 2 × 68 × 2 | 139,536 |

About 0.62 M numbers, about 2 MB. **The ring is now smaller than the map** (131 k logits against 348 k map numbers; EB3's ring of contexts was 307 k against a 116 k map, CCEB1 EB3-S1). The map is 348 k numbers whatever the length of the life lived.

### Cost per step (both seats), PK = 174,080

- Exact step and M̄: ≈ 4 PK. Delayed forecasts (M̄ ⊙ K)𝟏, both seats: 2 PK, contracted per bin block ([B, 2, 10, 68, K] against [B, 10, 2, K]); the per-row key matrix is never formed (CCEB2 EB3-m1). Write U: 2 PK. Clip: 2 PK. Reads M k, S k, M q: 6 PK. Prior read: 2 PK. **Map ≈ 18 PK ≈ 3.1 M operations.**
- Sparsemax over 128 for 2 seats × (10 delays + key + query): a sort of 128, 24 times; negligible.
- Encoder 2 × 0.50 M, heads 2 × 0.18 M, P_m 2 × 0.09 M, Π 2 × 0.07 M.
- **Total ≈ 4.8 M multiply-adds per step**, plus ≈ 0.4 M for the shared head. About 0.1 GFLOP/s at 10 Hz on the Mac.

---

## 2. Training data and objective (harness v2)

**Data.** Seamless Interaction, `official_split = train`, both people of every interaction, at 100 ms, through EB6's session cache and stream iterator. Selection on `eval_disjoint` dev; test on `eval_disjoint` test and the person-disjoint `v3_split` test. "Similar" corpora count only if extracted by the same pipeline (training/data/), so that every live channel is identical.

**Streams (harness v2, the same for every arm and every baseline it is paired with, H5).**
- A stream is one session, its interactions in a fresh random order each epoch (Seamless records no order).
- **A gap step between interactions carries presence 0:** inputs zero, m = 0 on every row, the gap flag 1 (CCEB2 G2). Its length δt_gap is **sampled**, never learned (CCEB3 G2): 0 with probability 0.1 (so `absence_clock = stopped` is in distribution), otherwise log-uniform on [10 s, 1 day] (CCEB3 EB6-S2).
- **At a gap step every ring entry is invalidated.** No moment of one interaction writes a bin with frames of another; with Y cut at interaction ends by the `lived` handle, every delayed future is cut at the end of its interaction (CCEB2 G3, EB3-S4).
- One person is drawn as "her" per stream per epoch. Both seats run in one pass.
- Frame-rate dropout as EB6 §4 (decimation 1, 2, 3; aggregate). Bins and delays are in seconds; a moment writes each bin exactly once, at the first processed step after it closes; a bin window with no present frame has m = 0 (CCEB2 EB3-m3).
- Configurations drawn per stream and given to the encoder (§8): s^∘ and s^• per group from {0, ½, 1} (all ones with p = 0.5); c_δ from {∞, 8, 4, 2} SD, with the target clip on the same draw (§8, `innovation_bound`).

**Objective.** The harness's common loss on her seat, the same loss on his seat as a logged extra term, the shared bottleneck and the contrast on the real run only:

$$
\mathcal L=\mathcal L_{\rm pred}(\circ)\;+\;\mathcal L_{\rm pred}(\bullet)\;+\;\beta\sum_{t}\sum_{d=1}^{64}\max\!\big(\lambda_{\rm fb},\mathrm{KL}_d\big)\;-\;\alpha\sum_t\log\frac{e^{s(\mu_t,\psi^+_t)}}{\sum_{\psi\in\{\psi^+_t\}\cup\mathcal N_t}e^{s(\mu_t,\psi)}}
$$

- L_pred(r) is EB6's formula 1: the masked likelihood of **both** people's 69 channels (Gaussian on face, head and voice; Bernoulli on offline speech and onsets) and of the words group, at horizons τ log-uniform on [0.1, 30] s, targets the late-half windows from prefix sums, masked at interaction ends and gaps. The mean comes from line (3), so the H1 path L G_h M k is the forecast and the decoder is its residual.
- L_pred(•) uses his seat's read with κ seat-swapped. It doubles the signal at almost no cost, since his seat's map reads are computed anyway. It is logged separately, the decision rule uses L_pred(∘) only, and every nesting arm of this code base carries it identically.
- β is chosen on the GRU only (EB6 §6.4). There is **no own KL**: the harness's VIB is the one bottleneck. Its sample sits on the read path only; c, the keys, the gates and the ring are deterministic (CCEB2 G4, EB3-S2).
- The contrast is EB6's, on the real run only.
- **The write is not a loss.** The map is regressed online by line (1). The loss trains everything that shapes that regression (W₀, the encoder, keys and temperature, the rates, the gain, the static threshold, L, Π) by backpropagation through time.

**Why this objective makes her state carry what brief.md's Principles ask.**
- **Expectation as the state.** Through the H1 path the forecast at horizon b_h is exactly (L M_t k)_h. The loss is lowest when slots group moments whose futures agree for both people up to 51 s, so minute-scale expectation is held in the state, not extrapolated by a head.
- **Persistence across turns and conversations (Goal).** W₀ is shared by everyone. The only place where anything about this pair lasts is the plastic part. The 2–30-s bins on later interactions are lower if what was written earlier survives the gap. That is the signal that trains r_γ, r_ζ, r_λ and τ. τ gets it directly, because the bottleneck reads S_t k separately.
- **Others through her own body (Principle 3).** His seat reads the same map in the same body coordinates, and his lived futures write rows she forecasts and acts from. Mirroring can emerge and is not prevented (D171). How much the two seats share slots is learned (the role bit lets their keys separate) and measured (§9).
- **Contingency.** The bin-0 innovation of both people enters c, so his forecast can depend on what she did that her map did not expect. The contrast pays only for the part of the read that depends on his actual future.
- **One objective (Principle 10).** One likelihood of both people's futures, one bottleneck, one contrast on the real run. No term is about a named situation; no label; no reward.

**What it cannot give, said plainly.**
- Her her-seat head on Seamless is a habit prior π₀ (X3 C2): (W₀k + residual) after training. What living rewrites is the plastic part W. Her forecast decomposes exactly into population, lived and momentary parts: (W₀ + W + S)k.
- Seamless has no body variables, so valence, satiation and need are not trained. Valence is defined only once a body port exists (X3 C4); need enters only q (X3 D6).
- Days and weeks are not in the data. r_γ is identified only up to session length; beyond it the clock and `gamma_rate_bounds` are the operator's.

---

## 3. Comparison with existing operations

| Operation | What it shares | What EC1 adds or does differently |
|---|---|---|
| **Softmax attention** | content-selected read; values can be futures (EB2) | A fixed-size state. M k is linear attention over all past delayed writes with the positive kernel ⟨k_s, k_t⟩ of sparse simplex keys, each surviving per entry by its size. Attention keeps every item exactly and decides nothing about what lasts; its memory grows. EC1 pools into K slots and cannot recall one moment exactly (Zoology bound, Arora et al. 2023) |
| **Linear attention, DeltaNet, Gated DeltaNet** (Schlag et al. 2021; Yang et al. 2024, 2025) | delta-rule write against the decayed state; a fast-weight matrix | (a) **Delayed per-row keys:** each row block is written against the moment whose future it records, b_h after it. (b) **Size-dependent lifetime per entry:** the transition is not linear in the state. No input-gated linear recurrence of any width reproduces a per-entry play operator. (c) **Gated DeltaNet is inside it at two settings** (τ = 0; τ = ∞, r_ζ = 0), with delayed future values (§4.1) |
| **Fast weights** (Ba, Hinton, Mnih, Leibo and Ionescu 2016) | A(t) = λA(t−1) + η h hᵀ, a decaying auto-associative matrix | EC1 is hetero-associative (context → lived future), error-correcting, written late, and split in two lifetimes by size |
| **TTT-Linear, Titans, Longhorn, Mesa** | a fast map as one online-regression step per frame | (2) with the implied W is a Moreau split of that step: the box projection (clip) is elastic and the ℓ1-prox remainder (shrink) is plastic, with an exact two-rate consolidation between them. Their targets are same-time values. As far as I know none splits an update by size |
| **Successor representations and features** (Dayan 1993; Barreto et al. 2017; Momennejad and Howard 2018) | a map from the present to expected future features at several horizons | SR is a slow parametric map learned by TD. Here it is a **fast weight written in the forward pass with Monte-Carlo targets**, of two people, split elastic/plastic, read in two seats. The trace arm (§6) is the multi-scale SR form |
| **Eligibility traces, TD(λ)** | crediting a moment with a later outcome | The default writes each bin against its own moment (forward view, exact delay). The trace arm is the backward view; the comparison measures the price of exact delays |
| **Two-rate models** (Smith, Ghazizadeh and Shadmehr 2006; Benna and Fusi 2016) | a fast and a slow process with transfer | The τ = ∞, r_ζ learned arm is exactly a two-rate model with transfer per association, solved exactly over Δt. EC1 adds the size gate between the two levels |
| **S4, S4D, Mamba, Mamba-2** | ZOH elapsed-time steps; selective gates | Their state is a vector (or an additively written matrix) with linear decay. EC1 binds contexts to futures, corrects by error, and its decay is chosen per entry by that entry's history. Mamba-2's SSD is the τ → ∞ limit without error correction and without delay |
| **LSTM, GRU, sLSTM** | gates that read the state | O(C) numbers and no binding of a context to an outcome. EC1 holds P × K bindings, each written in one shot |
| **NTM, DNC, memory networks, Kanerva's SDM, product-key memory** | content addressing over slots | Sparsemax keys address slots without heads, usage vectors or links. DNC needs an N × N link matrix to read "what came after"; here a column's value *is* what came after, to 51 s. The top-k arm is product-key memory's trick (Lample et al. 2019) inside a fast-weight map. None has a size-dependent lifetime |

**What EC1 can represent that none of these does alone:** a fixed-size map whose read is a two-person forecast at ten horizons to 51 s, written from what was actually lived, with per-association retention by size, by exact consolidation over any elapsed time, and by slow decay, read in two seats by one set of weights.

**What it cannot do:** recall one moment exactly; keep two branches apart within a slot; hold a read spread from the state (the spread is the decoder's; per-entry uncertainty is EC6's slot); keep an internal clock set by the state (an arm, §6).

**New against known.** New: delayed per-row keys in a fast-weight write (EB3), joined to a size split whose consolidation is the exact solution of the two-rate system over Δt, with a static, basis-defined threshold. Known: the delta rule, sparsemax keys, the two seats, ZOH gates, the harness's loss. If the delayed write gives nothing over the EB1 arm, EC1 is scored as the EB1 arm. If the yield gives nothing over the Gated DeltaNet arms, it is scored as a Gated DeltaNet with delayed future values.

---

## 4. Properties, with the arguments

### 4.1 One code base, exact nestings (each by flags; same parameters ± the removed ones)

| Arm | Settings | What it is |
|---|---|---|
| **EC1** | defaults | the map of lived futures, exact two-rate, static τ |
| **EB1 arm** | n_H = 1 (bin 0 only), self rows only | EB1 with every EB repair: a next-frame elastoplastic map in two seats. Bin 0's delayed key is k_{t−1}, so K^r = 𝟏k^{r⊤}_{t−1} and line (1) is EB1's line (1) with α for (λ−γ)+γ. The EB3/EB1 consolidation forms (CCEB3 EB3-m1) are now one form, χ |
| **GDN-λ** | τ = ∞, r_ζ = 0 | S never clips, χ = 0, so W stays 0 and M = W₀ + S with decay σ: Gated DeltaNet in its order (decay, then error against the decayed state), per-row decay, two keys per step, delayed future values |
| **GDN-γ** | τ = 0 | S ≡ 0 and M = W₀ + W, decay γ: the same with decay γ (checked exactly, chk.py) |
| **Two-rate** | τ = ∞, r_ζ learned | two lifetimes with exact transfer, none set by size: separates "two timescales" from "size decides" |
| **λ = 0 limit** | softplus(a_λ) → ∞ | S is a one-step buffer; only the excess beyond τ lasts (CCEA1's ℓ1-prox-only) |

### 4.2 The basis is defined, and no write reflects

- **Basis.** A linear map of key space that keeps every key on the simplex is a permutation of the slots. Under a slot permutation the static τ = (row factor)(slot factor)ᵀ permutes with the map, so clip is equivariant. Entry (p, j) is the association of future-row p with slot j. Sparsemax keeps this argument and makes keys sparse by construction (CCEB1 EB1-S2).
- **No reflection.** Per row p, the error path's Jacobian is I − Σ_r β^r_p m^r_p k^r_p k^{r⊤}_p, with k^r_p the row's delayed key. Simplex keys give ‖k‖₂ ≤ 1 and the seat softmax gives Σ_r β^r ≤ 1, so the eigenvalues are in [0, 1].
- **One write's reach depends on key concentration.** A unit write with a key spread over s slots moves each of them by 1/s of the evidence. With sparsemax this is a learned property of the key, not of the primitive (ReLU-L2 had about half the coordinates active by default). The key support size and the saturated share of S are logged together; a strong correlation would mean the split reads the encoder, not the moment.

### 4.3 Boundedness

- |S| ≤ τ ≤ τ_max entrywise, by (2).
- Each row of M is updated by a convex combination of partial projections onto {w : w·k = Y} with step ≤ 1. Once the row's forecast along a key is outside the range of its targets, writing along that key cannot grow the row (EB1 §4.5, re-derived by CCEB1).
- M̄ − W₀ = γ(M − W₀) + (α − γ)S with |α − γ| ≤ γ, so ‖M̄_t − W₀‖ ≤ γ‖M_{t−1} − W₀‖ + ‖S‖. With γ < 1 for every Δt > 0 (r_γ = softplus > 0), M stays within a finite ball set by the largest target, τ_max and the slowest r_γ. The bound uses no data clip (CCEB3 G3): the targets are finite on finite data, or bounded by the configured clip if the operator sets one.
- Live, `gamma_rate_bounds` (the operator's) gives a hard bound if one is wanted.

### 4.4 What happens over an absence (`own.time`), and why it is no longer an artefact

On a gap step m = 0, so U = 0 and only the exact step acts:
- S ← σ S, then clip(σS, ±τ) = σS, because S was already within the **static** τ and σ ≤ 1. **Nothing crosses the threshold during an absence.** With a context-dependent τ (the old default) a lower τ at the gap would have pushed held content into W: that ratchet is gone (CCEB2 EB1-S2).
- W ← γ W + χ S. The share of what was held that consolidates is χ, set by the learned rates and the Δt the operator's `absence_clock` passes; σS stays elastic, χS is now plastic (already decayed at γ), and the rest, (1 − σ − χ)S, is lost; all three shares are set the same way.
- The rates over the gap are the ones decided at the last frame before it, by the context of that frame. That is learned, not a rule.

### 4.5 Room for a single singular moment, without an equation

Three properties already in the lines give a single moment a place of its own:
- the gain is a head of c, and c reads the bin-0 innovation, so a moment her map did not expect can be written with a gain up to the whole error (Σ_r β ≤ 1);
- sparsemax can put a moment's whole key on one slot (an exact one-hot is reachable, unlike softmax), and the top-k arm (K = 1,024, k_a = 8) leaves most slots unused;
- every bin of that moment's future is written against that same key as the bin closes, so one column can hold one moment's whole lived minute, both people, and the excess over τ is plastic.

So one moment can stand apart **if the trained encoder gives it a slot**. Whether that happens is learned and is measured by two label-free reads per slot: the write count and the write mass over a session. What it cannot do: protect that slot from later moments that land in it (they average in), or keep two such moments apart in one slot. How much one moment may write is the operator's `innovation_bound`, on the same row as the data clip (§8). Nothing is decided here; EC2's store is where single moments are kept exactly, and the comparison decides.

---

## 5. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file (reports) | Where |
|---|---|---|
| Values filled in by what followed, as each horizon passes | X1 S8 (R22, R25, R27, R31) | Y and the delayed keys in (1), in a map instead of a store (EB3) |
| Event-gated retroactive write | X2 I9 (R35, R39) | β reads the innovation; the write lands on the moment b_h before |
| Matrix fast-weight state, delta-rule write | X3 A3 (R79, R80, R95); X1 U1 (R22, R24, R26), without its momentum | line (1) |
| Write by innovation | X3 B1 (R123–R125) | the bracket in (1) |
| Yield: elastic springs back, the excess is kept | X1 U2 (R23, R24, R26, R27); kin to X3 A4 (R114, R115) | line (2); W by shrink |
| Slow fed by the overflow of fast | X1 S5 (R22–R26) | two levels with exact transfer χ, not a bank |
| Consolidation gated by change | kin to X2 I19 (R46, R52–R54) | r_ζ is a head of c, which reads δ |
| Learned shrinkage as a width | kin to X3 B9 (R117, R119) | static τ is a width on the write, never a gain |
| Sparse read with exact zeros | kin to X1 R3 (R29–R33) | sparsemax keys and queries; no budget or price |
| Bounded influence on the innovation | kin to X3 B11 (R88, R89) | min(1, c_δ/|δ|) in β. Huber's clip of influence, not B11's Student-t weight; B11 records that censoring, not clipping, keeps the step Bayes. c_δ = ∞ is exactly the uncapped operation |
| One law for both people; her generator read in his seat | X3 A8 (R92, R94); kin to X3 A9 (R103, R108); X2 I2; X1 S2 | one map, seat-ordered rows, tied weights |
| Population prior plus per-pair fast part | X2 I5 (R53, R54); X3 D4 (R57); X1 S7 (per-partner, `partner_maps`) | W₀ against W |
| Stored records re-encoded under current weights | X3 A7 (R111, R112) | ring of key logits, keys re-normalised at the current T; `map_rebuild` |
| Elapsed-time step; a gap is one step | X3 B7 (R79, R80, R122–R124) | exact two-rate step, ZOH gain, `absence_clock` |
| Presence as missing data | X3 B8 (R77, R120, R121) | m in (1); harness masks |
| Births at zero weight | kin to X3 B13 (R119) | M starts at W₀ and S = 0, so a new pair's first moments write from the population map with no jump |
| Act residual | X2 I28 (R35, R36) | the bin-0 innovation in x |
| Own acts as known inputs; need-free writes | X3 B3 (R81, R124, R125); X2 I24; X1 K1 | her features enter x; whether they write is `self_write`; the need-free target is ϑ_N |
| Need keys a read, never shifts a mean | X3 D6 (R89, R101, R102); X2 I23 | G_need in q only |
| Multi-horizon likelihood of both people | X3 D1 (R57, R61); X1 T1 (R24); X2 I32 | the harness loss, with the map's bins at its windows |
| Contrastive matched null | X2 I31 (R46); X3 D2 (R59) | the harness contrast, real run only |
| Predictive-sufficiency bottleneck | X3 D3 (R82, R88, R109) | the harness VIB, on the read path only |
| Controls in training | X1 T4 (R25, R26, R30) | turn phase from live input; the T4 probe; the gate |
| Affect as reads of the operation | X3 C4 (R89, R112) | §9 reads, evaluation only |

**From the EB critics, not the X-files:** r_λ = r_γ + softplus (CCEB1), sparsemax keys and the top-k capacity arm (CCEB1), the static threshold (CCEB2), the exact 2 × 2 step (CCEB3), key logits in an attached, gap-invalidated ring (CCEB1, CCEB2), the trace arm (CCEB1), the live speech row and the noise-free state path (CCEB2), the two absence rows and the clip on the influence row (CCEB3).

**Left out, deliberately:**
- An exact episodic store and recalled branches (X1 S8's store form, X3 A1, C1). They are EB2's, EB4's and EC2's, and cost a line.
- Per-entry uncertainty (X1 U10, X3 B6). It doubles the state; it is EC6's slot.
- A recurrent present state inside c (EB3 m3, the internal clock). Kept as the arm `context_clock`, a stated diagonal linear recurrence, so that the data say whether the map needs it. By default everything carried is in (M, S) and the ring.
- Consumable key mass (X1 U5): the delta rule's vanishing error does the habituation.
- The play-operator bank on a vector (EA1), oscillators, unitary transport, regime posteriors, origin splits.
- A point-process onset head (X2 I29): EC4's.

---

## 6. Forward pass (≤ 30 lines) and training recipe

```python
# B streams; seats s=0 her,1 him; rows (o,h,c): o person in seat order (2), h bin (10), c live channel (68); K=128; C=512
def ec1_step(e, kap, cfg, lived, dt, gap, st, W):    # e:[B,2,128] harness E_in; kap:[B,6] continuous κ; dt,gap:[B]
    M, S, ring, val, k_prev, (rg, rl, rz) = st           # M,S:[B,2,10,68,K]; ring:[B,512,2,K] logits; val:[B,512,2]
    T_ = cfg.absence_clock(dt, gap)[:, None, None, None] # Δt the decays see (own.time on gap steps)
    g = exp(-T_*rg); rho = rl - rg + rz                  # rates [B,2,10,68], decided at t-1; rl >= rg by construction
    sig = g*exp(-T_*rho); chi = g*(rz/rho)*(-expm1(-T_*rho))                    # exact 2x2 step of (S, W)
    Mb = W.W0 + g[..., None]*(M - W.W0 - S) + (sig + chi)[..., None]*S          # M̄_t
    idx = W.closing(dt)                                  # ring position of the moment whose bin h closes now, [B,10]
    Kd = sparsemax(gather(ring, idx)/W.T); vd = gather(val, idx)               # [B,10,2,K], [B,10,2]
    Y, pi = lived(idx)                                   # [B,2,2,10,68] seat-ordered live means, presence shares; cut at interaction ends
    delta = Y - einsum('bohcj,bhsj->bsohc', Mb, Kd)      # lived-future error, per seat; per-row keys never formed
    pr = W.Pm(LN(einsum('bohcj,bsj->bsohc', Mb, k_prev).flatten(2)))           # [B,2,64] prior read
    x = cat(e, e.flip(1), delta[:, :, :, 0].flatten(2), pr, kap[:, None].expand(-1, 2, -1), cfg.inputs(), W.role, -1)
    c = W.mlp(LN(x))                                     # [B,2,512], deterministic: no noise on the state path
    hd = W.H(c)                                          # ℓ, q̃, a_rho, a_pi, a_gam, a_lam, a_zet
    m = cfg.write_factors(pi) * vd.transpose(1, 2)[:, :, None, :, None] * (1 - gap)[:, None, None, None, None]
    beta = (1 - exp(-dt[:, None, None, None, None]*softplus(W.rowexp(hd.a_rho)))) * softmax(W.rowexp(hd.a_pi), 1) \
           * clamp(cfg.c_delta/delta.abs().clamp_min(1e-6), max=1.0)           # gain x seat share x influence bound
    U = einsum('bsohc,bhsj->bohcj', beta*m*delta, Kd)   # the write U_t
    M_new = Mb + U                                       # eq (1)
    S_new = clamp(sig[..., None]*S + U, -W.tau, W.tau)   # eq (2); W.tau static [2,10,68,K]
    k = sparsemax(hd.l/W.T); q = sparsemax((hd.q + cfg.need @ W.Gn.T)/W.T)     # [B,2,K]; Gn = 0 on Seamless
    rk, rs, rq = (einsum('bohcj,bsj->bsohc', A, v) for A, v in ((M_new, k), (S_new, k), (M_new, q)))
    r = cat(W.Pi[0](rk), W.Pi[1](rs), W.Pi[2](rq), c, -1)                     # [B,2,992] -> harness W_z, VIB, D
    mu_lin = W.L(rk)                                     # H1 path: L M k per bin; the harness applies G_h (eq 3)
    val = val*(1 - gap)[:, None, None]                   # a gap invalidates every held moment
    ring, val = push(ring, hd.l, val, 1 - gap)           # logits stay attached within the chunk; detached at chunk ends
    rg = softplus(W.rowexp(hd.a_gam.sum(1)) + W.b_gam); rl = rg + softplus(W.rowexp(hd.a_lam.sum(1)) + W.b_lam)
    rz = softplus(W.rowexp(hd.a_zet.sum(1)) + W.b_zet)   # rates for the next step, from both seats
    return (r, mu_lin), (M_new, S_new, ring, val, k, (rg, rl, rz))
```

(`rowexp` broadcasts the 20 row-group outputs over the 68 channels. `closing` gives, per bin, the ring position of the processed moment whose bin closes at this step, or an invalid index. `write_factors` applies s^∘ on her rows and s^• per group on his, in each seat's order. `absence_clock` returns dt except on gap steps.)

**Initial state.** M = W₀, S = 0, an empty ring with val = 0, k_prev = 0, rates from the biases. A reset (harness) reinitialises a slot.

**Initialisation.**
- r_γ ≈ 1/1 h; r_λ − r_γ ≈ 1/max(2 s, b_h) per bin (the elastic part of a far bin lives at least as long as its window); r_ζ ≈ 1/10 min.
- The gain rate per row group ≈ 1/max(1 s, b_h), so far rows, whose consecutive targets overlap by more than 99 %, do not converge in seconds to the last minute's mean (CCEB1 EB3-m1).
- τ: a pre-run of 1,000 steps on 64 training sessions with τ = ∞ (about one GPU-minute, before the gate); b_τ, b̄_τ set so that τ starts at the 70th percentile of |σS + U| per row and slot; τ_max = 1 SD (a scale, not a law).
- T so that about 8 of 128 slots are in a key's support; W₀ at the population's mean future per bin (≈ 0 after standardisation) plus small noise per column.
- The H1 path L at the identity on matched channels, 0 elsewhere.

### Training recipe (harness v2)

- **Batch:** B = 64 session streams, both seats in one pass. B = 128 if the GPU has the memory below.
- **Truncation (H5):** L = 600 processed steps, the state carried and detached across chunks; each stream's first chunk starts at a random offset, so gaps fall at random positions in chunks (CCEB2 EB3-m4). A **paired** run at L = 1,200 is trained together with the EB1 arm and the GRU at the same L.
- **The ring within a chunk.** Key logits are pushed attached and detached only at chunk ends (CCEB1 EB3-S2; CCEB2 EB3-S3). In a 600-step chunk at 100 ms, the share of bin-h writes whose moment lies inside the chunk is (600 − 2^h)/600: 15 % for the 51.2-s bin, 57 % for 25.6 s, over 79 % for bins up to 12.8 s; at decimation 2 and 3 it is higher. So the encoder receives gradient from every bin's delayed writes. The paired L = 1,200 run raises the far-bin share to 57 %.
- **Checkpointing:** every 25 steps (G5). Saved per stream-step inside a recomputed segment: M̄, U, the pre-clip S, the clip mask, M, S ≈ 3.7 MB; per boundary M, S and the ring ≈ 1.65 MB.
  - **B = 64:** 24 boundaries × 64 × 1.65 MB ≈ 2.5 GB, plus one segment 25 × 64 × 3.7 MB ≈ 5.9 GB, plus encoder and harness head < 1 GB: **≈ 9 GB peak.**
  - **B = 128,** checkpoint every 20: ≈ 6.3 + 9.5 ≈ **16 GB peak.** Both fit the assumed 24-GB GPU.
- **Precision:** bf16 matrix products; M, S, the rates and the sparsemax logits in fp32.
- **Optimiser:** AdamW, learning rate from the gate ({10⁻³, 3·10⁻⁴}), cosine decay with 1,000 warm-up steps, weight decay 0.01 on MLP, H, P_m, Π, L (not on W₀ or the static biases), gradient clipping at 1.0.
- **Curriculum:** (1) single interactions (no chaining); (2) chained sessions with sampled gaps. τ is learned from the start; it is static, so there is nothing to freeze.
- **Time per epoch (estimates, not measured):** about 1.0·10⁸ processed steps per epoch after dropout (EB6 §6.6).
  - B = 64: 1.56·10⁶ sequential steps at 5–10 ms each (launch-bound, fused with torch.compile and CUDA graphs per chunk; G6): **≈ 2.2–4.3 h.**
  - B = 128: 0.78·10⁶ steps at 6–12 ms: **≈ 1.3–2.6 h.**
  - EB1 arm (P = 68, B = 256): ≈ 0.4–0.9 h. GDN arms: ≈ 0.8× EC1 (no clip; GDN-λ keeps only S, GDN-γ only M). Trace arm: ≈ EC1.
  - A forward step is about 0.6 GFLOP at B = 64; FLOPs are not the limit.
- **The chunkwise form is not used for the first comparison** (CCEB2 EB1-S3). Every arm runs the exact sequential step, so truncation and gaps are identical within each pair. The 2 × 2-block WY form (EB1 §7, per row) stays a later speed option.
- **The trace arm (no ring; CCEB1 EB3-S1 B):** K^r_t row block h is the trace ē^{r,h}_t = e^{−Δt/b_h} ē^{r,h}_{t−1} + (1 − e^{−Δt/b_h}) k^r_t (a linear recurrence; a point of the simplex, so ‖ē‖₂ ≤ 1 and the eigenvalue bound holds), and the target is the present frame's live features. Row block h then holds the exponentially weighted future at timescale b_h: multi-scale successor features (Momennejad and Howard 2018). It is not exact per moment and its keys are not sparse. It costs 2 × 10 × 128 numbers of state instead of the ring.

### Mechanism-alive logs (EB6 §6.2, every 1,000 steps)

Saturated share of S per bin; plastic write ‖shrink(σS + U, τ)‖ and consolidation ‖χS‖ separately; key support size against the saturated share (CCEB1 EB1-S2); slot-usage entropy and dead slots; the encoder's gradient norm from far-bin writes (the attached ring at work); ‖M − W₀‖ against stream length; r_λ − r_γ per bin.

### The learnability gate

EB6 §6.4: 2 % of sessions, 2 GPU-hours or 3 passes; stable, competitive with the GRU at 0.5–3 s, and alive: saturated share strictly between 0 and 1, more than 8 slots in use, and non-zero far-bin gradient to the encoder. Each failing arm stops there, and the report says which condition failed.

### Baselines

1. **Its own nesting arms (§4.1), the decisive comparisons:** the EB1 arm (*decisive for the delayed write*); GDN-λ and GDN-γ (*decisive for the yield*); the two-rate arm (*size against timescale*).
2. **Its own design arms:** the trace arm (the price of exact delays); the context-τ arm (EB3's τ heads); EB3-order (ζ after the clip, no exact step; the price of the order-of-operations repair, read at long gaps); key maps softmax (EB3) and ReLU-L2 (EB1); top-k K = 1,024, k_a = 8 (capacity); `context_clock` on.
3. **EB6's general baselines:** GRU, Mamba-2, standard Gated DeltaNet, Transformer-XL control, whole-session Transformer; floors (partner removed, shifted, interactions reset).
4. **Across families:** EC2 or EB4 (single moments kept exactly), EC3 or EB5, under the same harness.

**Decision rule (EB6 §6.5, pre-registered).** EC1 counts only if it beats the EB1 arm on L_pred at 2–30 s on interactions k ≥ 2 by more than both twice the seed SD and the bootstrap half-width; otherwise it is scored as the EB1 arm. If it does not beat the better GDN arm on the same, the yield is dropped and it is scored as that arm. Results are reported with and without the H1 path.

**Budget for the family:** gate 6 arms × ≤ 2 h ≈ 12 h; full runs, one epoch, EC1 ≈ 3 h, EB1 arm ≈ 0.7 h, GDN-λ, GDN-γ, two-rate and trace ≈ 2.5–3 h each; seeds × 3 for EC1, the EB1 arm and the better GDN arm ≈ 12 h; the paired L = 1,200 run ≈ 5 h. **About 40–45 GPU-hours**, inside EB6's plan.

---

## 7. Ablation predictions (Principle 5, written before training)

| Removed or changed | Predicted change |
|---|---|
| delayed multi-bin write (EB1 arm) | L_pred at 2–30 s rises, more on later interactions than on the first; 0.1-s L_pred unchanged |
| yield (GDN-λ) | the later-interaction advantage at 2–30 s shrinks toward that of GDN-λ |
| τ = 0 (GDN-γ) | 0.1–1-s L_pred worsens in fast exchanges, because transients persist |
| size gate only (two-rate arm) | a single large surprise in one interaction no longer improves the next interaction's forecasts of the same context more than small repeated ones do |
| r_ζ = 0 | carry gain falls on row groups whose per-step corrections are small relative to τ |
| exact step replaced by EB3-order | carry gain changes with the sampled gap length on rows with large learned r_ζ; with the exact step it depends on the gap only through the clock |
| static τ replaced by context τ | the plastic write grows with frame rate (more dips per second) and with input noise |
| sparsemax replaced by softmax keys | the yield's gain over GDN-λ shrinks; the saturated share becomes unstable across seeds |
| trace arm (no ring) | 0.5–5-s bins worse; 15–30-s bins about equal |
| ring detached (EB3's) | far-bin gradient to the encoder ≈ 0; 12.8–51.2-s bins worse |
| seats forced into disjoint slots (CCEB3 m3) | his-seat L_pred in a session's first minutes worsens; her forecasts no longer change after his large errors |
| one map replaced by two (one per seat) | as above, and the seat-overlap read falls to 0 by construction |
| K = 8 | the carry gain is lost on sessions whose contexts are diverse (high slot entropy); low-entropy sessions unaffected. The brief's "low-dimensional version cannot produce" test |
| s^∘, s^•, c_δ not given to the encoder | with s^• = 0 forced at test, his-seat L_pred rises more than when s^• was an input in training |
| H1 path removed | EC1's advantage over the GRU shrinks more than the EB1 arm's does |

---

## 8. Configurations and arms (nothing decided here)

**Configurations the operator chooses.** One trained model serves every value of the rows marked "trained", because those values were sampled in training and given to the encoder.

| Configuration | What it sets | Training |
|---|---|---|
| `self_write` s^∘ ∈ [0, 1] | the live factor on map rows holding her features, in both seats | trained: {0, ½, 1} |
| `k4_write` s^• ∈ [0, 1]⁴ (K4) | per group (face, head, voice, words): whether his face, voice and words write the map she acts from. At 0 they still condition c but write nothing | trained: {0, ½, 1} per group |
| `need_acts_stored` (ϑ_N) | the live target of her rows: her need-free act, her realised act, or a mix | n/a on Seamless (no body) |
| `innovation_bound` (the singular evening) | **two entries on one row:** c_δ, the bound on one moment's influence in β; and the clip level of standardised live targets Y. Default: no cap and no clip (∞), frames flagged by the data QC entering only as presence 0 | trained: c_δ ∈ {∞, 8, 4, 2} SD, the clip drawn with it |
| `absence_clock` (`own.time`) | which Δt the exact step sees on gap steps: raw, warped, or stopped (0) | trained: gaps of 0 and log-uniform [10 s, 1 day] |
| `partner_drain` (`mourn.drains`) | an extra decay, on gap steps only, of content specific to the absent partner. Its object exists under `partner_maps = per partner` (his plastic part); with one map it has no object and is unset | not trained; default none |
| `partner_maps` | one map, or one plastic part per partner with a shared S and W₀ (X1 S7) | trained with one map |
| `gamma_rate_bounds` | floor and ceiling of r_γ, **live only**; training uses no clamp (CCEB3 EB1-m2) | none in training |
| `need_query` (G_need) | need enters only q, never k, never a write; no effect at d = 0 | zero, frozen |
| `map_rebuild` | whether M is rewritten under new weights by replaying the stored live feature stream (Principle 7 allows feature streams; X3 A7) | n/a |
| `text_input` | live text in E_in: rebuilt from `stt_words`, or released text with a lag | the harness's |

**Arms the comparison chooses (not operator switches):** `reach` (n_H; n_H = 1 with self rows is the EB1 arm), `key_map` (sparsemax | top-k | softmax | ReLU-L2), `tau_mode` (static | context), `delay_source` (ring | trace), `long_reach` (EB3's bootstrapped far bins beyond 51.2 s), `context_clock`, `size` (K, C).

`own.time` and `mourn.drains` are two rows, `absence_clock` and `partner_drain`, never merged (CCEB3 G1). Neither is set. There is no new fixed text for Claude.

---

## 9. What of the state could reach Claude (named, nothing decided)

- **M_t q^∘_t:** her expected minute for both people, in her body's coordinates, at ten horizons.
- **k^∘_t:** which slots of lived context are active (a sparse index), and its entropy.
- **Write sizes:** ‖U_t‖ (being moved now); ‖shrink(σS + U, τ)‖ and ‖χS‖ (being changed now, by size and by consolidation).
- **The living share** ‖(M_t − W₀) k^∘_t‖: how much of her present forecast comes from living rather than from the population.
- **Label-free reads for evaluation only:** the seat overlap of slots over a session, Σ_j min(k̄^∘_j, k̄^•_j) of the session-mean keys (CCEB3 EB1-m3, EB3-m2); the per-slot write count and write mass (§4.5).

They drive nothing inside the operation. Whether any is offered to the coupling, and how, is the operator's (`send_snippets`, K9, Q36; K4 untouched). A draft score by her forecast of his response to a draft ("R1-effect") would sit at **`seek.forecast` / L27, the operator's switch: listed, not proposed, not wired.** No numbers or words are proposed for Claude's prompt.

---

## 10. Every EB critic objection to EB1 and EB3, and its repair here

| # | Objection (critic, item) | Repair in EC1 | Where |
|---|---|---|---|
| 1 | Nothing makes the elastic part faster than the plastic part (CCEB1 EB1-S1; CCEB1 EB3-m2) | r_λ = r_γ + softplus(·); and in exact form α = σ + χ ≤ γ at every Δt | where-list; identities |
| 2 | The yield measures key concentration; ReLU-L2 keys are not sparse (CCEB1 EB1-S2) | Sparsemax keys and queries: exact zeros on the simplex; basis argument and eigenvalue bound kept; key support logged against the saturated share | where-list; §4.2 |
| 3 | Capacity is K contexts (CCEB1 EB1-m4; EB1-S2 repair B) | `key_map = top-k`, K = 1,024, k_a = 8: write and read cost O(P·k_a) (product-key memory) | §6 arms |
| 4 | β's where-list line is four factors; name them (CCEB1 EB1-m1) | Named once: gain, seat share, write factors, influence bound | where-list |
| 5 | Two bottlenecks under the harness (CCEB1 EB1-m2; CCEB2 EB1-m1) | No own VIB or KL; the harness's is the only one | §2 |
| 6 | EB1 forecasts only the next frame (CCEB1 EB1-m3; CCEB3 EB1-S2) | EB1 is the n_H = 1 arm of a ten-bin map; the comparison decides whether reach matters | §4.1 |
| 7 | A gap step with Δt up to 1 h and no presence rule writes the whole error (CCEB2 EB1-S1; G2) | The harness gap step: m = 0 on every row; only the exact step acts | §2, §4.4 |
| 8 | A per-frame τ ratchets the plastic part (CCEB2 EB1-S2) | Static τ by default; the context τ is an arm; "plastic write due to τ decrease" is 0 by construction in the default | where-list; §4.4 |
| 9 | The chunkwise form needs a custom kernel and stale reads (CCEB2 EB1-S3) | Exact sequential step for every arm in the first comparison; chunk form later | §6 |
| 10 | Memory without checkpointing (CCEB2 EB1-m2, EB3-m1; G5) | Checkpoint every 25 (B = 64, ≈ 9 GB) or 20 (B = 128, ≈ 16 GB); per-row keys never formed | §6 |
| 11 | Dead ReLU keys (CCEB2 EB1-m3) | Sparsemax is never all-zero; dead slots are logged; a load-balancing term only if the gate shows collapse | §6 logs |
| 12 | τ initialisation needs a pre-run (CCEB2 EB1-m4) | One-minute τ = ∞ pre-run, allowed before the gate | §6 |
| 13 | Order of operations decides what is lost over an absence (CCEB3 EB1-S1, EB3-S1) | Exact 2 × 2 step, then the clip; across a gap χ → r_ζ/(r_λ + r_ζ − r_γ), set by learned rates and the operator's clock | identities; §4.4 |
| 14 | Huber is not X3 B11's form (CCEB3 EB1-m1) | Cited as Huber, "kin to" B11, with B11's caveat stated; c_δ = ∞ is the exact uncapped operation, and the cap is the operator's | §5; §8 |
| 15 | `gamma_rate_bounds` clamps in training at unstated values (CCEB3 EB1-m2) | No clamp in training; the bounds apply live only | §8 |
| 16 | Mirroring is learned but not measured (CCEB3 EB1-m3, EB3-m2) | Seat-overlap read; ablation "seats in disjoint slots" | §7; §9 |
| 17 | One clock for `own.time` and `mourn.drains` (CCEB3 G1 in EB1-m4, EB3-m5) | Two rows: `absence_clock` and `partner_drain` | §8 |
| 18 | A fixed data clip at the singular evening (CCEB3 G3 in EB1-m5) | The clip is the second entry of `innovation_bound`, ∞ by default; boundedness argued without it | §4.3; §8 |
| 19 | The ring of contexts is larger than the map; the novelty argument uses EB3's own cost (CCEB1 EB3-S1) | The ring holds 128 key logits per seat per step: 131 k against a 348 k map. Said plainly: EC1 is a Gated DeltaNet whose key stream passes through a fixed delay line, plus the yield; the trace arm measures what exact delays cost | §1; §3; §6 |
| 20 | The encoder gets no gradient from delayed writes (CCEB1 EB3-S2; CCEB2 EB3-S3) | Logits stay attached within a chunk, detached at its end; the stored logits come from the deterministic c | §6 |
| 21 | Far rows are written by highly autocorrelated targets (CCEB1 EB3-m1) | Gain rate initialised at 1/max(1 s, b_h) per row group | §6 |
| 22 | One-shot strength needs a one-hot key (CCEB1 EB3-m3) | Stated: sparsemax can reach a one-hot; with a spread key one moment moves each slot by a fraction. This is the bias–variance bet | §3; §4.5 |
| 23 | The read's spread is only the decoder's (CCEB1 EB3-m4) | Not repaired here: per-entry uncertainty doubles the state and is EC6's slot | §5 |
| 24 | Offline "speech share" in the encoder and the write target (CCEB2 EB3-S1; CCEB3 G5 in EB3-m4; G1) | A live speech row (live word-emission rate); `vad_live` in voice; offline speech and onsets in the loss only | §1 |
| 25 | Bottleneck noise inside the recurrence (CCEB2 EB3-S2; G4) | c, keys, gates and ring deterministic; the harness's sample sits on the read path only | §2; §6 |
| 26 | Delayed writes cross a gap (CCEB2 EB3-S4; G3) | Every ring entry invalidated at a gap step; Y cut at interaction ends by the `lived` handle | §2; §6 |
| 27 | The 60-s lookahead (CCEB2 EB3-m2; H4) | Reach 51.2 s inside the harness's 60-s lookahead; the common loss keeps τ_max = 30 s | §1; §2 |
| 28 | Bins do not fall on frames under decimation (CCEB2 EB3-m3) | Bins in seconds; each moment writes each bin once, at the first processed step after it closes; empty windows have m = 0 | §2 |
| 29 | Chunks cannot be placed to straddle gaps (CCEB2 EB3-m4) | A random first-chunk offset per stream; the L = 1,200 run is paired with the EB1 arm and the GRU (H5) | §6 |
| 30 | Learned gap length fits a fiction (CCEB2 EB3-m5; CCEB3 G2 in EB3-m5) | Sampled gap, 0 or log-uniform [10 s, 1 day]; no learned scalar | §2 |
| 31 | M̄ after a comma looks like a fourth assignment (CCEB2 EB3 count) | Underbraced in place | eq. (1) |
| 32 | Branches are lost; a singular moment has no place of its own (CCEB3 EB3-S2) | Room by capacity and sparse keys, no new line (§4.5); per-slot write count and mass as reads; trained against EC2/EB4, which keep moments exactly | §4.5; §6 |
| 33 | Two consolidation laws (EB1's κ before the clip, EB3's ζ after) (CCEB3 EB3-m1) | One law: χ, the exact transfer inside the step; the EB1 arm uses it too | identities; §4.1 |
| 34 | No internal clock (CCEB3 EB3-m3) | The arm `context_clock`: a stated diagonal linear recurrence inside c; join J-B is EC3's | §5; §6 |
| 35 | The harness's 64-d code penalises map-as-forecast (CCEB1 EB6; CCEB2 H1) | Line (3) has the H1 path L G_h M k outside the code; reported with and without it | eq. (3); §6 |
| 36 | The EB3 nesting in EB6's table should be a flag (CCEB1 EB6-m3) | The EB1 arm is a flag of this code base (n_H = 1, self rows) | §4.1 |
| 37 | The harness's coded live turn one-hots (CCEB3 G4) | The core reads only the continuous part of κ (`vad_live`, face presence, gap flag, log Δt) | §1 |
| 38 | A handle list that leans on `seek.forecast` (CCEB3 EB6-S1) | R1-effect listed as the operator's `seek.forecast` / L27, not proposed | §9 |

---

## 11. Objections I can see now, each with a repair

1. **The exact step makes the rates' heads read only the last frame before a gap.** The whole absence is decayed at rates chosen by one context. Repair: the rates applied on a gap step can come from the static biases alone (an arm); the comparison against the default reads how much the last context should matter.
2. **Far bins learn mostly from detached moments at L = 600** (15 % attached for the 51.2-s bin). Repair: the paired L = 1,200 run; if the far bins gain there, raise L for the whole family and its baselines together (H5).
3. **Sparsemax at T too high gives near-dense support, at T too low dead slots.** Repair: T is learned; support size and dead slots are in the gate's "alive" condition.
4. **His seat's L_pred term is an extra the GRU does not get.** Repair: it is logged separately and the decision rule is against this code base's own arms, which all carry it. A run without it is reported once for the EC1 arm against the GRU.
5. **The map goes stale under a weight change.** Repair: `map_rebuild`; in training the map is rebuilt per stream anyway.
6. **The decoder could carry everything.** Repair: the H1 path puts M k on the path of least resistance; the lesion "zero M k at test" reports the share of the 2–30-s gain that the map carries.

---

## 12. Joins

- **EB1 ⊂ EC1** at n_H = 1 with self rows; **Gated DeltaNet ⊂ EC1** at τ = 0 or τ = ∞ with r_ζ = 0; the two-rate model at τ = ∞.
- **EC1 is the map half of CCEB1's three-line join with EB4 (EC2's slot):** with the replay weights at 0 the join's map line is line (1) here, and its yield line is line (2).
- **J-B (EC3's slot)** takes line (1) here without the yield as EB5's silent part.

Nothing was trained or run on data, no switch is decided, and no fixed text for Claude is proposed.
