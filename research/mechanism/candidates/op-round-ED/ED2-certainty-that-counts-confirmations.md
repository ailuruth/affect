# ED2: certainty that counts confirmations

Designer ED2, round ED, 2026-12-21. Slot: EC6 (the certainty-weighted map) deepened inside the map layout that ED1–ED3 share. It carries five repairs:
- a Student-t evidence weight on each row's normalised surprise, so certainty grows with confirmation, not with touch;
- no wind-down within a session (shorter starting lifetimes, a sampled minimum forgetting rate, a gain condition in the gate, and evidence counted per second of non-overlapping future);
- the overconfidence of the diagonal under spread keys removed per step by a moment-matched certainty line;
- `ω_min` moved onto the `innovation_bound` row;
- K4's word clause as a configuration.

No training, data or simulation was run. Private algebra checks on random numbers are in /tmp/claude-0/ED2/chk.py and cnt.py (§3 lists them). They are not evidence, and the text derives each of them.

**Layout assumption (stated once).** ED1 is being written in parallel, so I use **EC1's layout** for rows, keys and ring:
- rows are person in seat order × horizon bin × live channel, with F = 68 live channels (52 `face_bs`, 3 `head_deg`, 3 `head_xyz`, 9 `voice` including `vad_live`, and the live speech row log(1 + `stt_word_emits`));
- bins are late-half windows (b_h/2, b_h] that coincide with the harness's target windows;
- keys are sparsemax of key logits;
- a ring of key logits holds validity bits, is attached within a chunk and is invalidated at a gap;
- with CCEC2's F7 repair, up to two moments close a bin in one step.

The **bin count** is whatever ED1 fixes. I give every number at EC1's n_H = 10 (P = 1,360) and at the ED brief's 7-bin layout (P = 952). Nothing in the three lines depends on n_H or on the bin edges. Where ED1 fixes a different edge set or channel list, only the bin widths w_h used in the overlap factor φ_h change.

---

## The three equations

Frame t, elapsed step Δt_t; map rows p = 1..P; slots j = 1..K. For every row p, the **observations** o of this step are the (seat r, closing moment c) pairs whose bin, the bin that row p belongs to, closes now: n_o = 2 seats × up to 2 closings = 4, padded with zero evidence.

$$
\textbf{(1) map}\qquad M_{t,p}\;=\;\bar M_{t,p}\;+\;\bar\Sigma_{t,p}\odot\mathbf K_{t,p}^{\top}\,\underbrace{\Pi_{t,p}\big(I+\mathbf K_{t,p}\,\mathrm{diag}(\bar\Sigma_{t,p})\,\mathbf K_{t,p}^{\top}\Pi_{t,p}\big)^{-1}}_{G_{t,p}}\big(\mathbf y_{t,p}-\mathbf K_{t,p}\bar M_{t,p}\big),\qquad \underbrace{\bar\Lambda_t=\rho_t\odot\Lambda_{t-1}+(1-\rho_t)\odot\Lambda_0,\ \ \bar M_t=W_0+\tfrac{\rho_t\odot\Lambda_{t-1}}{\bar\Lambda_t}\odot(M_{t-1}-W_0)}_{\text{forgetting toward the population}}
$$

$$
\textbf{(2) certainty}\qquad \Lambda_{t,p}\;=\;\bar\Lambda_{t,p}\;\oslash\;\Big(1-\bar\Sigma_{t,p}\odot\mathrm{diag}\big(\mathbf K_{t,p}^{\top}G_{t,p}\,\mathbf K_{t,p}\big)\Big)
$$

$$
\textbf{(3) read}\qquad \mu^r_t=M_t\,k^r_t,\qquad \sigma^{2\,r}_t=\Lambda_t^{\odot-1}\big(k^r_t\odot k^r_t\big)+v^r_t
$$

Here Σ̄ = Λ̄^{⊙−1}, and diag(𝐊ᵀG𝐊) ∈ ℝ^K is the vector whose entry j is 𝐤_jᵀG𝐤_j, with 𝐤_j ∈ ℝ^{n_o} column j of 𝐊.

**The objects.**
- **M_t ∈ ℝ^{P×K}** is the map: the mean of each association. **Λ_t ∈ ℝ^{P×K}_{>0}** is its certainty, one precision per association (row p, slot j). W₀ ∈ ℝ^{P×K} (the population map) and Λ₀ ∈ ℝ^{P×K}_{>0} (the population's certainty about it, log-factorised as row ⊕ slot) are trained parameters.
- **Keys** lie on the simplex with exact zeros: k^r_t = sparsemax(ℓ^r_t/T) with ℓ^r_t = W_k c^r_t + b_k, and q^r_t = sparsemax((W_q c^r_t + b_q + G_need d_t)/T).
- **𝐊_{t,p} ∈ [0,1]^{n_o×K}** stacks the delayed keys of the observations. Row o = (r, c) is the key of the moment c whose bin closes now, from seat r's ring, recomputed by sparsemax from the stored logits. Rows within a bin share 𝐊, so the per-row key matrix is never formed (contractions run over [person, bin, channel, slot] against [bin, obs, slot]).
- **𝐲_{t,p} ∈ ℝ^{n_o}** is what actually followed: the presence-weighted mean of row p's channel, for row p's person in seat r's order, over moment c's window. It comes from the harness's read-only `lived` handle (H3), uses live channels only, and is cut at interaction ends.
- **Π_{t,p} = diag(π_{t,p}) ∈ ℝ^{n_o×n_o}_{≥0}** is the evidence of each observation (the where-list below). π = 0 removes an observation exactly. Π is never inverted.
- **ρ_t ∈ (0,1)^{P×K}** is the learned forgetting factor in elapsed time, decided at t − 1 (where-list).
- **v^r_t ∈ ℝ^P_{>0}** is the irreducible spread of a forecast (a read-noise head plus `v_min`).

**Where-list.** Each item is one linear head of the context c, followed by one named primitive, or a closed form of quantities the lines already compute. Per row p and observation o:
- **Context:** c^r_t = MLP_θ(LN(x^r_t)), a stated MLP 493 → 512 → 512 (GELU). It is deterministic: no noise on the state path. x is given in §1.
- **Normalised surprise:** ε̃²_{o} = (y_o − 𝐤_oᵀM̄)² / (b_{oo} + ω_o), with b_{oo} = Σ_j Σ̄_j K²_{oj} the prior predictive variance of the association part (the o-th diagonal entry of 𝐊 diag(Σ̄) 𝐊ᵀ, already formed for G).
- **Student-t evidence weight:** u_o = (ν_g + 1)/(ν_g + ε̃²_o). This is the scale-mixture weight of a Student-t measurement, the IRLS weight of robust statistics: one VB iteration from the prior, as in Agamennoni, Nieto and Nebot 2012 and Roth, Özkan and Gustafsson 2013. ν_g is learned per row group g (person × bin) as 1/ν_g = sigmoid(b_ν,g) ∈ (0, 1), so ν = ∞ (Gaussian) is reachable continuously. The operator's `innovation_bound` row may replace it by a value (§8).
- **Evidence:** π_o = s_o · m_o · φ_{h,t} · u_o / ω_o, where:
  - s_o is the operator's write factor on the row (`self_write`; `k4_write` per group, including words);
  - m_o is the window's presence share × the ring validity of moment c × (1 − gap);
  - φ_{h,t} = min(1, Δt_t / w_h) is the overlap factor: w_h is bin h's window width, so consecutive windows that overlap count as the independent seconds they contain, not as repeated observations;
  - ω_o = softplus(a_ω + b_ω) + ω_min is the learned observation-noise variance (a head of seat r's present context, per row group, plus a static per-row bias). ω_min is on the `innovation_bound` row.
- **Forgetting:** ρ_t = exp(−Δt^clock_t · r_t), with r_t = r_min + softplus(a^row_{g} + a^slot_j + w_g · ℓ_{t−1,g,j} + b_p) + r_drain · 𝟙[gap, other-person row]. Its parts:
  - a^row ∈ ℝ^{2n_H} and a^slot ∈ ℝ^K are heads of both seats' c_{t−1}, summed, because the map is shared;
  - **ℓ_{t−1,g,j} = log ε̄²_{g,j}** is the key- and presence-weighted mean normalised surprise of the last step's observations on row group g and slot j (0 where nothing touched). This is CCEC1 m2 and CCEC3 m4: forgetting reads ε̃ per slot explicitly;
  - w_g is a learned scalar per row group, initialised at 0;
  - r_min is the minimum forgetting rate of `certainty_bounds`, sampled in training;
  - Δt^clock is the operator's `absence_clock` on gap steps;
  - r_drain is `partner_drain` (§8).

**Standard primitives used by name:** matrix products; an n_o × n_o solve per row (n_o ≤ 4, Cholesky; I + 𝐊Σ̄𝐊ᵀΠ is similar to I plus a positive semi-definite matrix, so det ≥ 1); sparsemax; softplus; sigmoid; exp; log; elementwise products and reciprocals; LayerNorm; one stated MLP; a ring buffer, used as attention uses its KV cache. Nothing else.

### Honest count, and longer or shorter than EC6

- **Three display lines and three assignments:** M_t, Λ_t, and the read (μ, σ²).
- Λ̄ and M̄ are now **underbraced**, as CCEC2 and CCEC3 asked; EC1 did the same. G is underbraced in (1) and reused in (2), as EC1's U is reused in its (2). None of them assigns state.
- Line (1) is the exact posterior mean of all n_o observations under the diagonal prior: one Kalman update, not a second equation. Line (2) is the exact marginal posterior precision of each association (§3.1).
- u, ε̃, π and ρ are where-list projections in the class of EC1's write gain β = (gain) × (seat share) × min(1, c_δ/|δ|), which all three EC critics accepted as projections. The Student-t weight is one elementwise rational function of a quantity line (1) already forms.
- **Against EC6** (plain character counts, /tmp/claude-0/ED2):
  - **The three lines:** 137 characters against EC6's 140, about 2 % shorter. Line (1) is 91 against 89, because G is named. Line (2) is 25 against 30. Line (3) is unchanged.
  - **The where-list is longer.** The definitions of π and ρ are 97 characters against 42. The Student-t weight with its normalised surprise, the overlap factor, the per-slot surprise in ρ and r_min are added; all were asked for (CCEC1 S1, m2; CCEC2 S1; CCEC3 m4) except φ, which is my repair of the same wind-down.
  - **In all, about a quarter longer than EC6** counting those two where-list items, and as short counting the lines. The line count is unchanged. EC6 was at EB3's length, so ED2 is at most EC1's length (EC1 was 5 % over EB3 with its harness head written out).

**What each line says, in one sentence each.**
- **(1) map.** Each row is a Kalman filter on its K weights with a diagonal prior. It first forgets toward the population, where the mean moves back only as far as certainty was lost. Then every observation whose bin just closed corrects it, each association by its own uncertainty, each observation by its evidence. An observation that contradicts what the row expected, in units of the row's own uncertainty, carries less evidence.
- **(2) certainty.** Each association's certainty becomes its exact marginal posterior certainty. It rises by what the observations say about that slot once the other touched slots are treated as noise, and that rise is small when the observation contradicted the association.
- **(3) read.** The forecast of every row at the present key, and its spread: how unsure the touched associations are, plus irreducible noise.

**The answer to "what decides".**
- **How much a surprise writes:** the association's uncertainty against the observation's evidence. The evidence is learned (ω), discounted by how far the moment contradicts what the row expected given its own uncertainty (u), and counted per second of non-overlapping future (φ).
- **How long it lasts:** certainty, and certainty now counts confirmations. With confirmation rate f, per-touch evidence π₀ and inconsistency κ (§3.3), the deviation's half-life after the context stops is

  t_½ = (1/a) · ln(2 + f π₀ φ g(ν, κ) / (a Λ₀)), with g(ν, κ) = (ν + 1) √(π/(2νκ)) e^{ν/(2κ)} erfc(√(ν/(2κ))).

  This is the closed form of lifetime under inconsistent evidence that CCEC1 asked for.
- **What lowers certainty:** forgetting, at a rate that now reads the per-slot normalised surprise explicitly (w_g ℓ). Sustained contradiction can speed forgetting where it occurs. Whether it does is learned (w_g starts at 0).

---

## 0. What changed from EC6, in one table

| | EC6 | ED2 |
|---|---|---|
| Evidence of an observation | s·m/ω | s·m·φ·u/ω: Student-t weight u on the row's normalised surprise; overlap factor φ |
| Certainty line | mean-field: Λ̄ + Σ_r π k² (reverse-KL projection, overconfident under spread keys) | **moment-matched**: Λ̄ ⊘ (1 − Σ̄ ⊙ diag(𝐊ᵀG𝐊)), the exact marginal (forward-KL projection); mean-field kept as an arm |
| Certainty grows with | touch (the linear-Gaussian covariance ignores the data) | confirmation: per-touch gain g(ν, κ) falls as ∝ κ^{−1/2} with inconsistency κ |
| Forgetting reads surprise | only through c, mixed with everything | explicitly, per (row group, slot): w_g · log ε̄² |
| Wind-down | Λ ≈ 10³–10⁴ Λ₀ in ten minutes in used slots (CCEC2 S1) | lifetimes start at 1–60 s; r_min sampled {0, 1/h, 1/10 min} and input; φ stops overlapping far-bin windows counting 256 times; a gain condition in the gate |
| Observations per row per step | 2 (two seats), undefined under jitter | n_o = 4: two seats × up to two closings, one joint solve, zero evidence where absent |
| Cap on one moment | ν on `innovation_bound`, ω_min fixed in `certainty_bounds`, clip fixed | ν (learned, or the operator's value), ω_min and the data clip all on `innovation_bound`, all sampled including "none" |
| K4 | face and voice | per group (face, head, voice, **words**) |
| `partner_drain` | object only under `partner_maps` | an extra rate on the other-person rows on gap steps under one map (side effect stated); that partner's lived part under `partner_maps` |
| Training phases | information-form warm start, then exact | exact sequential step from the start (the moment-matched line is not linear in (η, Λ), and CCEC2 m1) |

---

## 1. Shapes, parameters, state, cost

### Inputs per frame (live-parity only; harness v2 and v3)

Per person and frame, EB6 §2.1 unchanged: face 52, face presence, head 6, voice 9 including `vad_live`, voice mask bits, Mimi codes (8 codebooks), `stt_word_emits`, live text 64, and the new-text bit. These pass through EB6's shared per-person encoder E_in (128 per person, outside the core budget).

**Context input x^r_t (493 at n_H = 10; 487 at n_H = 7), in seat order:**
- both people's E_in codes (2 × 128);
- **the normalised bin-0 innovation** of this seat's first closing, for both people (2 × 68). It is normalised by the prior predictive variance plus a static per-row noise scale, so x does not depend on the ω head it feeds;
- the map's prior read at the last key, P_m(LN(M̄_t k^r_{t−1})) (P → 64);
- the mean log state spread of each row group at the last key (2n_H);
- the continuous part of κ_t (6): `vad_live` of both people, face presence of both, the gap flag, log Δt. The coded `who_live` and `floor_live` one-hots are not read by the core (CCEB3 G4);
- the configuration inputs (10): s^∘; s^• for four groups (face, head, voice, words); 1/ν_op and a "learned ν" bit; log ω_min; the inverse clip level; r_min;
- the role bit (1).

**Never input:** offline `speech`, `word_onsets`, released VAD, `who`, `floor`, `silence_kind`, `bc_a`, `bc_b`. These are loss targets or evaluation covariates only.

**Her live sources, one named per channel (harness v3; CCEC2 F3).** Live, her row values and inputs come from:

| Her channel | Live source |
|---|---|
| `face_bs` (52) | the renderer's ARKit blendshape weights, resampled by timestamp to the training frame grid |
| `head_deg`, `head_xyz` | the renderer's head pose, in the per-person calibration frame (M1) |
| `voice` (9, with `vad_live`) | engine/boundary/voice.frames run on her Kokoro TTS output audio |
| live speech row, Mimi codes, live text | the live recogniser (Kyutai stt-1b-en_fr, rustymimi) run on her TTS audio, so emission delays match training. The live text embedding goes through the same MiniLM and PCA (engine/boundary/embed.py) |

**Her voice in his microphone (CCEC2 F4).** The parity check measures his `vad_live`, voice columns and Mimi codes while only she speaks, after the Mac's echo cancellation (engine/boundary/aec.py). Under bleed his rows would carry evidence that is hers. The check comes before any live claim. No design change follows from it.

### Parameters (K = 128, C = 512; counted in /tmp/claude-0/ED2/cnt.py)

| Parameter | Shape | n_H = 10 (P = 1,360) | n_H = 7 (P = 952) |
|---|---|---|---|
| W₀, the population map | P × K | 174,080 | 121,856 |
| log Λ₀, row ⊕ slot | P + K | 1,488 | 1,080 |
| static per-row biases b_ρ, b_ω, b_v | 3 × P | 4,080 | 2,856 |
| ν per row group (b_ν), surprise weight w per row group | 2 × 2n_H | 40 | 28 |
| LayerNorm on x | 2 × \|x\| | 986 | 974 |
| MLP_θ: \|x\| → 512 GELU → 512 | | 515,584 | 512,512 |
| P_m with its LayerNorm (P → 64) | | 89,824 | 62,896 |
| heads H: ℓ 128, q̃ 128, a^slot 128, a^row, a_ω, a_v (2n_H each) | 512 × (384 + 6n_H) | 227,772 | 218,538 |
| Π (harness read projections: μ, log σ², M q; 136 → 16 per bin, shared over bins) | | 6,576 | 6,576 |
| L, L_σ (H1 paths for μ and log σ², per person 68 → 69) | | 9,522 | 9,522 |
| T (sparsemax temperature) | 1 | 1 | 1 |
| G_need (configuration; zero and frozen on Seamless) | n_d × 128 | 0 trained | 0 trained |
| **Core total** | | **≈ 1.03 M** | **≈ 0.94 M** |

Both totals are within EB6's 1.0 M ± 10 % core budget. ED2 has five more parameter groups than EC6's 0.91 M; the difference comes from EC1's wider rows and the H1 paths written out.

### State per stream

| Item | Shape | Numbers (n_H = 10 / 7) |
|---|---|---|
| M, the map | P × K, fp32 | 174,080 / 121,856 |
| Λ, its certainty | P × K, fp32 | 174,080 / 121,856 |
| ring of key logits, both seats, with validity bits; sized in seconds (b_max / Δt_min + 2 = 514 at 10 Hz; 1,538 if the engine ever steps at 30 Hz) | R × 2 × 128, fp16 | 131,584 / 131,584 at R = 514 (the 7-bin layout's reach decides R) |
| last-step surprise ℓ per (row group, slot) | 2n_H × K | 2,560 / 1,792 |
| k_{t−1}; the rate heads a^row, a^slot from t − 1 | 2 × 128 + 2n_H + 128 | ≈ 400 |
| live trailing sums for Y (live only; in training the `lived` handle) | as EC1 | ≈ 140 k / ≈ 100 k |

That is about 0.48 M numbers (about 1.7 MB) at n_H = 10, whatever the length of the life lived.

### Cost per frame (both seats), PK = 174,080 (n_H = 10) or 121,856 (n_H = 7)

- Forgetting (Λ̄, M̄, ρ): about 8 PK.
- 𝐊 diag(Σ̄) 𝐊ᵀ per row (10 distinct entries of a 4 × 4 symmetric matrix): 10 PK. Innovations 𝐊M̄: 4 PK. The n_o × n_o solves: P × ~100, negligible.
- Write (1): 5 PK. Certainty (2): diag(𝐊ᵀG𝐊) is 16 PK, the division 3 PK.
- Per-slot surprise ℓ: 4 PK. Reads μ, σ², M q for both seats, the prior read and the group spreads: 10 PK.
- **Map ≈ 60 PK ≈ 10 M multiply-adds at n_H = 10 (7 M at n_H = 7).** On steps where no bin has a second closing, the padded half of the observations has π = 0 and contributes nothing; a kernel can skip it, which roughly halves the 𝐊-terms.
- Encoder, heads and P_m: about 1.7 M multiply-adds for both seats. Sparsemax of 2 × (2n_H + 2) delayed keys, plus the key and query: negligible.
- **Total ≈ 9–12 M multiply-adds per frame**, about 0.2 GFLOP/s at 10 Hz. That is negligible on the Mac.

### Memory for training (estimate from shapes, not measured)

- **Per stream-step inside a recomputed segment:** M̄, Σ̄, the write increment, the certainty denominator (1 − Σ̄q), M and Λ, at fp32, which is 6 PK × 4 B, plus the per-row n_o × n_o terms (≈ 26 P numbers). That is **≈ 4.3 MB at n_H = 10 and ≈ 3.0 MB at n_H = 7**, matching CCEC2's corrected 4.3 MB for EC1's layout.
- **Per checkpoint boundary:** M, Λ and the ring ≈ 1.66 MB (1.24 MB).
- **B = 64, checkpoint every 25 steps:** segment 64 × 25 × 4.3 MB ≈ 6.9 GB; boundaries 24 × 64 × 1.66 MB ≈ 2.5 GB; transients and the harness head ≈ 2 GB. **About 11–12 GB at n_H = 10; about 8–9 GB at n_H = 7.** Both fit one 24-GB GPU with room. B = 128 is at the edge at n_H = 10 (CCEC2's EC1 S1 arithmetic applies unchanged) and fits at n_H = 7 (≈ 16 GB).

---

## 2. Training data and objective

**Data.** Seamless Interaction, `official_split = train`, both people of every interaction, 100-ms frames, through EB6's session cache and stream iterator. Selection uses `eval_disjoint` dev. Tests use `eval_disjoint` test and the person-disjoint `v3_split` test. "Similar" corpora count only if they are extracted by the same pipeline (training/data/), so every live channel is identical. Shapes were read from training/data/README.md and the EC designs; no data was opened.

**Streams (harness v2 and v3; identical for ED2 and every arm and baseline it is paired with, H5).**
- A stream is one session, its interactions chained in a fresh random order each epoch.
- **One absence distribution for every entrant** (harness v3, CCEC2 F1, CCEC3 G2): a gap step between interactions has length 0 with probability 0.1, otherwise log-uniform on [10 s, 1 day]. The gap flag and log Δt are inputs. The gap step carries presence 0: m = 0 on every row, so π = 0 and only the forgetting step acts. Every ring entry is invalidated, so no moment writes a bin with frames of another interaction.
- One person is drawn as "her" per stream per epoch. Both seats run in one pass.
- Frame-rate dropout as EB6 §4 (decimation 1, 2, 3, plus a 2 % jitter drop). Bins and delays are in seconds.
- **Configurations drawn per stream and given to the encoder (§8):**
  - s^∘ and s^• per group from {0, ½, 1} (all ones with p = 0.5);
  - the `innovation_bound` triple, drawn jointly: ν_op ∈ {learned (p = 0.5), ∞, 8, 3}; ω_min ∈ {10⁻⁴ (numerical), 10⁻², 10⁻¹}; the target clip ∈ {∞, 8, 4} SD. The clip is drawn with the cap, as EC1 does (CCEC3 G1). Frames flagged by the data QC enter as presence 0 at every clip level;
  - r_min ∈ {0, 1/h, 1/10 min} (CCEC2 S1).

**Objective.** EB6's whole objective (formula 2), plus one candidate term, the likelihood of the state's own read (EC6's, unchanged):

$$
\mathcal L=\mathcal L_{\rm pred}+\beta\,\mathbb E_t\!\sum_d\max(\lambda_{\rm fb},\mathrm{KL}_d)-\alpha\,\mathcal L^{\rm real}_{\rm NCE}+\alpha_s\sum_{t,r,h}\frac{\sum_{p\in h}m^r_{t+b_h,p}\big[\tfrac12\log2\pi\sigma^{2\,r}_{t,p}+(Y^r_{t+b_h,p}-\mu^r_{t,p})^2/2\sigma^{2\,r}_{t,p}\big]}{\sum_{p\in h}m^r_{t+b_h,p}}
$$

- L_pred, the bottleneck and the contrast are EB6's: the shared code head W_z, decoder D, horizons to 30 s in the loss with the 60-s lookahead (H4), and InfoNCE on the real run only.
- **The read vector** for the harness is r_t = [Π₀μ^∘_t; Π₁ log σ^{2∘}_t; Π₂M_t q^∘_t; c^∘_t].
  - Under H1 the mean is L G_h μ^∘ and the log variance is L_σ G_h log σ^{2∘}. Both lie outside the 64-d bottleneck, and the decoder adds its residual to each.
  - So the state's spread is on the shared linear path, as the state's mean is. Results are reported with and without H1.
- **The candidate term** scores the state's own read against what followed, bin by bin. Its target is the write target, shifted. Default α_s = 1, logged separately.
  - **F2 (harness v3):** ED2 is also reported with α_s = 0, against the GRU.
  - The nesting baseline (Λ frozen) carries the term too, with σ² = λ_c⁻¹‖k‖² + v.
- There is no reward, no label and no emotion category.

**Why this objective makes certainty mean confirmation, and why that matters for the Principles.**
- **The spread and the gain are one quantity, and now both read confirmation.** The read's likelihood is lowest when Λ^{⊙−1}(k ⊙ k) + v matches the actual squared error of μ. The same Λ sets the gain. Under EC6, a context touched often with inconsistent futures had a shrinking state spread while its real error stayed large, so calibration had to move into v and away from the state (CCEC1 S1). Under ED2, inconsistent futures carry little certainty (u small, §3.3), so the state spread can stay calibrated on its own. The likelihood term is the gradient that tunes ν_g, ω and w_g toward that.
- **Persistence across conversations (Goal).** W₀ and Λ₀ are shared by everyone. Only M − W₀ and Λ − Λ₀ carry this pair. Later interactions' 5–60-s bins are forecast better, and more narrowly, if what was confirmed before keeps its mean and enough certainty across the gap. That is the gradient that trains ρ (§3.6 says how slow rates receive it).
- **Learning by living.** At a stream's start her seat reads the population (M = W₀, Λ = Λ₀): the habit prior π₀ (X3 C2). What living rewrites is M − W₀. How firmly it is held, now in units of confirmations, is Λ − Λ₀. The forecast decomposes exactly as μ = W₀k + (M − W₀)k. The spread decomposes into population certainty, lived certainty and irreducible noise.
- **Emergent structure (Principle 2).** Slots are where predictive equivalence lands. Λ adds how much confirmed lived evidence each slot holds, per future channel. It is unlabelled.
- **Read through her own body (Principle 3).** His seat reads the same map in the same body coordinates. His futures write rows her seat reads, unless K4's configuration says otherwise. Mirroring may emerge and is not prevented (D171).
- **Contingency.** InfoNCE pays only for what depends on his real timing. The normalised innovation of both people enters c, and the Student-t weight makes "what she did that the map did not expect" also decide how much a moment counts.
- **Homeostasis (Principle 6).** Nothing about him is maximised. Every term is a proper score.
- **What Seamless cannot give.** There are no body variables, so valence, satiation and need are not trained. Valence is defined only once a body port exists (X3 C4). Need enters only q (X3 D6). Days and weeks are not in the data. Rates slower than a session are fitted only through sampled gap steps (§3.6); beyond that, `certainty_bounds` and `absence_clock` are the operator's.

---

## 3. Properties (each checked privately on random numbers; not evidence)

### 3.1 The two state lines are the exact mean and the exact marginal certainty

- **Line (1)** is the exact posterior mean of n_o simultaneous observations with precisions π under the diagonal prior N(M̄, diag Σ̄). By the push-through identity, Σ̄𝐊ᵀΠ(I + 𝐊Σ̄𝐊ᵀΠ)⁻¹ = Σ̄𝐊ᵀ(𝐊Σ̄𝐊ᵀ + Π⁻¹)⁻¹, so G = (Π⁻¹ + 𝐊Σ̄𝐊ᵀ)⁻¹ is symmetric. Π is never inverted, so π = 0 is safe. Checked against a brute-force posterior with n_o = 4 and random zero evidence: maximum error 9·10⁻¹⁵.
- **Line (2)** is the exact marginal posterior precision of every association. The marginal posterior variance of slot j is Σ̄_j − Σ̄_j² 𝐤_jᵀG𝐤_j, so 1/(that) = Λ̄_j/(1 − Σ̄_j q_j) with q_j = 𝐤_jᵀG𝐤_j. Checked: relative error 2·10⁻¹³.
- **An equivalent reading** (Sherman–Morrison): Λ_j = Λ̄_j + 𝐤_jᵀ(Π⁻¹ + 𝐊_{−j}Σ̄𝐊_{−j}ᵀ)⁻¹𝐤_j. The certainty of slot j rises by the observations' Fisher information about slot j once every other touched slot is treated as noise. EC6's mean-field line drops the 𝐊_{−j} term and so credits every slot as if it alone had been observed.
- **Together**, (1) and (2) are assumed-density filtering with the **forward-KL (moment-matching) projection** onto diagonal Gaussians (Opper 1998; Minka 2001's ADF step). EC6's line (2) was the reverse-KL (mean-field) projection, which is overconfident (CCEC1).

### 3.2 The overconfidence under spread keys, removed per step

- **The moment-matched increment is never larger than the mean-field one.** Equality holds iff one slot is touched. Checked on 2,000 random cases: the median ratio of total increments is 0.95, and the minimum is 0 when the touched slots fully confound each other.
- **Worked case.** A perfect observation (π → ∞) with a key spread evenly over s slots:
  - mean-field sends each slot's variance to ≈ 0 (s² / π);
  - moment matching leaves Σ̄(1 − 1/s): 0.5 at s = 2 and 0.875 at s = 8, the exact marginal.
  - **One sum observed exactly tells little about each addend.** EC6 claimed it told everything.
- **What remains.** Within a step, the marginals are exact. Across steps the dropped correlations are still an approximation:
  - ADF under one repeated spread key drives each marginal toward 0, while the exact posterior keeps uncertainty orthogonal to the key;
  - this matters only when a later key reads a subset of those slots.
  - The key entropy, the coverage per bin and the PIT histograms are logged, and the mean-field arm and a dense-key arm measure the effect (§6).
- **Why I do not divide the gain by ‖k‖∞** (ED1's repair for the yield). For a Kalman write the spread of a key is evidence about a combination, and the posterior already scales the write by it. Rescaling would break exactness (§3.1) and would credit a spread moment with certainty it did not give. The confound CCEC1 named for the yield (lifetime reading the encoder's spread) is, here, the correct inference: a spread moment is not a confirmation of any one slot. Whether spread keys are calibrated is scored by the read's likelihood.

### 3.3 Certainty counts confirmations, with a closed form

Take a one-hot key, one seat and per-touch evidence π₀φ/ω before weighting. Let the actual innovation variance be κ times what the row expects, so ε̃² = κz² with z standard normal; κ = 1 is a calibrated, consistent stream, and κ > 1 means the futures after this context disagree more than the row believes. The expected weight per touch is

g(ν, κ) = E[(ν + 1)/(ν + κz²)] = (ν + 1) √(π/(2νκ)) e^{ν/(2κ)} erfc(√(ν/(2κ))).

It was checked against a fine quadrature to 6 digits for ν ∈ {1, 3, 8, 30} and κ ∈ {0.5, 1, 4, 25}.

- **For large κ, g ≈ (ν + 1)√(π/(2νκ))**, so certainty per touch falls as κ^{−1/2}. Under EC6 (ν = ∞), g ≡ 1 whatever κ.
  - ν = 3: g = 1.08 at κ = 1, 0.81 at κ = 4, 0.45 at κ = 25.
  - ν = 1: g = 1.31, 0.88 and 0.43.
  - A context whose futures scatter five SDs beyond what the row expects gains certainty at about 40 % of the rate of a consistent one, against 100 % in EC6.
- **Under calibration, g(ν, 1) ∈ [1, 1.31].** Confirmations count slightly more than one Gaussian observation. The learned scale of ω absorbs this. No normalisation is added.
- **Steady state.** For a slot touched at rate f per second with forgetting rate a: Λ* = Λ₀ + f π₀ φ g(ν, κ)/a. Here κ is strictly the effective κ_eff = (κω + Σ*)/(ω + Σ*), which equals κ when the association's own variance Σ* is small against ω, a fixed point otherwise.
- **The lifetime of what it holds.** After evidence stops, the deviation decays as δ(t)/δ(0) = c e^{−at}/(1 + (c − 1)e^{−at}), with c = Λ*/Λ₀ (EC6, re-derived by CCEC1). Its **half-life is exactly t_½ = (1/a) ln(1 + c)** (checked: 0.5 at c = 1, 10, 10³). So

  **t_½(κ) = (1/a) ln(2 + f π₀ φ g(ν, κ)/(a Λ₀)).**

  Consistent contexts confirmed often last longest. Inconsistent ones, touched equally often, last less, by the logarithm of g's ratio. This is the closed form of lifetime under inconsistent evidence (CCEC1's ED2 slot).
- **A single contradiction moves the mean boundedly.** The step along the key is ∝ uε = (ν + 1)ε/(ν + ε̃²). This is redescending, with its largest influence at ε̃ = √ν, equal to (ν + 1)/(2√ν) prior SDs. So the learned ν is also a learned bound on one moment's influence on the mean. The operator can replace it, including ν = ∞, which removes it (§8).

### 3.4 No reflection, any number of observations

In the Λ̄-metric the mean's Jacobian with respect to M̄ is I − Σ̄𝐊ᵀG𝐊. It is similar to (I + Σ̄^{½}𝐊ᵀΠ𝐊Σ̄^{½})⁻¹, so its eigenvalues lie in (0, 1] for any keys, any π ≥ 0 and any n_o. It was checked with n_o = 4 on 2,000 random cases. **Two moments closing one bin in one step therefore cannot break stability.** They are two more observations with their own π, not a shared budget. So EC2's late-share problem (CCEC2 F7) does not arise here.

### 3.5 Boundedness and the wind-down, in closed form

- **Floor:** Λ_{pj} ≥ min(Λ₀_{pj}, Λ_init) > 0, so every reciprocal is safe and the read's state spread is at most the population's. The denominator 1 − Σ̄q lies in (0, 1]. It is clamped at 10⁻⁶ in fp32 (a 10⁶-fold rise in one step), and the clamped share is logged; it can bind only where mean-field would have Σ̄π > 10⁶.
- **Ceiling:** with r_min > 0, Λ ≤ Λ₀ + π_max u_max/(1 − e^{−r_min Δt}), where π_max = 1/ω_min and u_max = (ν + 1)/ν. With r_min = 0 there is no ceiling. That is the operator's `certainty_bounds` choice, and it is sampled in training.
- **The steady gain is the forgetting.** For an entry touched every step, once Λ* ≫ Λ₀, the share of its certainty contributed by the newest touch is 1 − Λ̄/Λ = (1 − ρ)(1 − Λ₀/Λ*) ≈ rΔt. For an entry touched at rate f, the per-touch gain is ≈ r/f. So "the map stops learning in the slots used most" is exactly "those slots' certainty lifetime is long against their touch interval". With EC6's initialisation (lifetimes to one hour), a slot touched every second ended near a gain of 1/3600: CCEC2's wind-down, in closed form.
- **The repairs act on each factor:**
  - **lifetimes start at 1–60 s** (log-spaced over slots), so r/f starts at 1/60–1. Training lengthens a rate only if the later forecasts pay for it;
  - **r_min sampled** and given to the encoder;
  - **the overlap factor φ:** without it, the 51.2-s bin's rows (window 25.6 s) took 256 nearly identical observations per window, each as fresh evidence. With φ = Δt/w_h they take the evidence of the seconds the window holds, so Λ* in far bins stays near Λ₀ unless the context recurs across windows;
  - **the Student-t weight:** inconsistent contexts gain certainty at rate g(ν, κ) < 1, so their gain stays higher;
  - **the gate condition** (§6).

### 3.6 Gaps, slow rates and gradient under 60-s truncation

- **The forgetting step is exact in elapsed time.** It is the ZOH solution of dΛ/dt = −a(Λ − Λ₀), d(ΛM)/dt = −a(ΛM − Λ₀W₀), Kulhavý–Zarrop's stabilised forgetting, and it composes (EC6 §4, re-derived by CCEC1). A gap is one step. What held content does over a gap is the learned rate times the operator's clock, never operation order. The rates over a gap are the ones decided at the last frame before it (rates held over a gap).
- **How slow rates get gradient (harness v3).** A gap of any length is one step inside a 600-step chunk.
  - Chunks start at random offsets. Interactions run a few thousand steps, so roughly one chunk in four to six contains a gap step (an estimate from interaction lengths, not measured).
  - At that step ∂ρ/∂r = −Δt e^{−Δt r}. Gaps log-uniform over four decades put each slot rate's sensitivity at its own decade, and the post-gap frames of the same chunk score what survived.
  - So rates from 10 s to a day receive direct gradient within 60-s truncation, through gap steps. Within interactions, rates slower than about 1/min receive only the small per-frame derivative (≈ Δt per step, summed over the chunk).
  - What is **not** trained is a rate's effect across several gaps or several sessions: about 1.2 sessions per person exist (EB6 §1.2). The paired L = 1,200 run (H5) is the only longer check. Learned rates are reported against their initialisation (CCEC2 F5).
- **Frame jitter (harness v3, F7):**
  - **zero** closings of a bin in a step give its observations π = 0, which is exact and writes nothing;
  - **one** is the normal case;
  - **two** enter as two observations per seat in the same joint solve (n_o = 4), each with its own key, window and π. Nothing is backlogged, and no ring index can be overwritten silently: the ring is sized in seconds, with two positions of margin.

---

## 4. Comparison with existing operations

### The adaptive-filtering sources, read in the original or from the original from prior knowledge

- **Recursive least squares with exponential forgetting** (per row, full covariance) and its windup under poor excitation. ED2 keeps EC6's stabilised form. Certainty relaxes to Λ₀ (Kulhavý 1987, restricted exponential forgetting, Automatica 23(5); Kulhavý and Zarrop 1993, Int. J. Control 58(4), the posterior flattened toward an alternative density, here the population's N(W₀, Λ₀⁻¹)).
- **Variable forgetting factors** (Fortescue, Kershenbaum and Ydstie 1981, Automatica 17(6)). The forgetting factor is set by the prediction error so that the filter's information content stays constant: large errors forget faster. ED2's w_g · log ε̄² is the learned, per-(row group, slot) form of that rule. w_g starts at 0, and its sign and size are trained, not set.
- **Student-t and outlier-robust Kalman filters.**
  - Agamennoni, Nieto and Nebot 2012 (IEEE Trans. Signal Process. 60(10)): heavy-tailed measurement noise as a Gaussian scale mixture, with a variational update in which each measurement's precision is scaled by E[u] = (ν + d)/(ν + ε²), ε² the squared Mahalanobis residual.
  - Roth, Özkan and Gustafsson 2013 (ICASSP): a Student-t filter.
  - Särkkä and Nummenmaa 2009 (IEEE TAC 54(3)): VB-adaptive noise.
  - ED2 takes one VB iteration from the prior (ε̃ against the prior predictive variance) rather than iterating to convergence. An arm takes two iterations. What is new here is where the weight lands: in the certainty of a fast-weight association, so lifetime counts confirmations.
- **ADF and the two projections** (Opper 1998; Minka 2001). Moment matching (forward KL) gives exact marginals per step; the mean-field (reverse KL) projection is overconfident. ED2 uses the first by default and keeps the second as EC6's arm.
- **The Mesa layer and MesaNet** (von Oswald et al. 2023; arXiv 2506.05233, ICLR 2026). Forgetting-weighted ridge regression solved exactly at each step, read by its mean only. EC6's information-form arm was a diagonal Mesa per association. ED2's moment-matched certainty is not linear in (η, Λ), so ED2 is not a Mesa layer except in its mean-field arm. This is why the information-form warm start is dropped (§6).
- **Kalman Linear Attention** (Shaj et al., arXiv 2602.10743, ICML 2026). Diagonal precision with a Möbius recursion run as a parallel scan; a forget gate that depends on accumulated precision; keys bound to values in its state-expanded form; an NLL term that trains the variances; KLA+ decodes by marginalising over the posterior (CCEC1's correction to EC6, accepted). Against ED2, KLA has no per-association robust evidence, no forgetting toward a prior, and no delayed lived-future values.
- **Kalman Delta Networks** (Bui, Huang and Ying, arXiv 2609.07816). Delta-rule memory as a linear-Gaussian SSM with the exact Kalman gain; a diagonal (per key channel) or isotropic uncertainty, shared across value dimensions; generic process noise (CCEC1: not "OU"; the arm is renamed **KDN-type process noise**); DeltaNet, Gated DeltaNet and KDA as fixed-gain cases. The abstract (checked) states one uncertainty per key channel or per head. Against ED2, KDN has:
  1. no per-association certainty;
  2. no forgetting toward a prior with certainty-set mean lifetime;
  3. no read spread scored by a likelihood;
  4. no two seats with delayed per-row keys;
  5. no data-dependent evidence (its gain is linear-Gaussian, so its covariance counts touches, which is EC6's S1);
  6. no moment-matched marginal.
- **EWC, online EWC, SI** (Kirkpatrick et al. 2017; Schwarz et al. 2018; Zenke, Poole and Ganguli 2017). EC6's line (2) at Λ₀ = 0 with one-hot keys was online EWC's running Fisher. ED2's line (2) is the **observed** Fisher of a Student-t observation, which depends on the residual. So importance is now what a moment confirmed, SI's idea of importance as contribution, applied per association inside the forward pass.
- **Bayesian synapses** (Aitchison et al., Nat. Neurosci. 2021): mean and variance per synapse, learning faster when uncertain, uncertainty expressed as output variability. ED2 holds both, per association, with robust evidence.

### Against the operations the brief names

- **Softmax attention.** It keeps every item exactly and has no notion of how sure a value is, nor of whether later items confirmed an earlier one. ED2 is fixed-size, and its read is a confirmation-weighted regression over past lived futures with a spread. It cannot recall one episode exactly (Zoology bound, Arora et al. 2023).
- **Linear attention, DeltaNet, Gated DeltaNet, Mamba-2/SSD, GLA, mLSTM.**
  - Their write strength is a function of the present input, shared by every association a key touches.
  - Their forgetting is independent of what the state holds.
  - ED2's gain, its certainty increment and its forgetting depend on each entry's own certainty and on how far the moment contradicts that entry. The transition is nonlinear in the state through Λ and through u.
  - Gated DeltaNet is nested exactly (Λ frozen, ν = ∞): the gain is π/(λ_c + π‖k‖²), normalised LMS (EC6 §4.5, re-derived by CCEC1).
- **Fast weights** (Ba et al. 2016). Their write is Hebbian and auto-associative with a fixed decay. ED2 is hetero-associative (context → lived future), error-correcting with a per-entry second-order gain, and written late.
- **Test-time-regression layers** (TTT, Titans, Longhorn, Mesa). First-order, implicit or exact solvers of a squared loss. ED2 is the robust (Student-t) second-order step with a diagonal curvature that is itself state and counts confirmations.
- **S4, Mamba.** ED2 shares their exact ZOH discipline in Δt, but its state binds contexts to futures and decays per entry by that entry's certainty.
- **LSTM, GRU.** Gates read the state, but nothing in them is a per-binding confidence that also sets the read's spread.
- **NTM, DNC, memory networks.** DNC's usage vector is per slot and decides allocation. Λ is per association and decides gain, lifetime and read spread, and it is written only by confirmed evidence. There are no heads, no allocation rule and no links.
- **The EB/EC/ED map family.** Size decides in EC1 (the yield), replay in EC2 and ED3, time in Gated DeltaNet, and **confirmation decides** here. Λ has the same shape as EC1's S, so the comparison runs at equal state in one code base.

### What ED2 can learn that EC6 could not

Each item is a function the operation can represent. Whether training finds it is untested.
1. **Tell a frequent but inconsistent context from a frequent consistent one.** Both are touched equally, but only the second gains certainty, keeps its mean long and is forecast narrowly. In EC6, frequency alone decided.
2. **Keep the read's spread in the state for contexts whose futures scatter.** EC6 had to push that spread into v (CCEC1 S1).
3. **Bound one moment's influence by a learned amount** (ν_g, per row group), or not at all where the operator sets ν = ∞.
4. **Speed forgetting exactly where surprise persists** (w_g · ℓ per slot), a learned variable forgetting factor.
5. **Treat a spread moment as weak evidence about each slot it touches** (moment matching), so certainty cannot be manufactured by an encoder that spreads keys.
6. **Hold the same evidence rate at any frame rate and any bin width** (φ): a learned ω means the same thing at decimation 1 and 3.

### What it still cannot do

- Lower certainty in one step by contradiction (contradiction stops raising it, and can speed forgetting).
- Keep two branches apart within a slot (one Gaussian per association).
- Recall one rare moment exactly.
- Represent EC1's size split.
- Raise certainty after the fact by replay (ED3's J-C).
- Be exact across steps under spread keys (§3.2).

---

## 5. Forward pass (30 lines)

```python
# B streams; seats r (0 her, 1 him); obs o=(r,c), c in {1st, 2nd closing}: n_o=4; rows [person 2, bin H, chan F=68]; K=128, C=512
def ed2_step(e, kap, cfg, lived, dt, gap, st, W):           # e:[B,2,128] E_in; kap:[B,6]; dt,gap:[B]
    M, L, ring, val, kp, ar, asl, ell = st                   # M,L:[B,2,H,F,K]; ring:[B,R,2,K] logits; ell:[B,2H,K]
    r = cfg.r_min + softplus(W.grp(ar + W.w*ell) + asl[:, None, None, None] + W.b_rho)   # [B,2,H,F,K], decided at t-1
    r = r + cfg.r_drain * gap[:, None, None, None, None] * W.other_rows                   # partner_drain, gap steps only
    rho = exp(-cfg.absence_clock(dt, gap)[:, None, None, None, None] * r)
    Lb = rho * L + (1 - rho) * W.L0; Sb = 1 / Lb; Mb = W.W0 + rho * L * Sb * (M - W.W0)  # forgetting (underbraced)
    idx, vd = W.closing(dt, val)                             # [B,H,2(seat),2(closing)] ring positions, validity
    Kd = sparsemax(gather(ring, idx) / W.T).flatten(2, 3)    # [B,H,4,K] delayed keys of the 4 observations
    Y, pres = lived(idx)                                     # [B,4,2,H,F] seat-ordered live means, presence shares
    eps = Y - einsum('bnhfk,bhok->bonhf', Mb, Kd)            # innovations of every observation on every row
    Bm = einsum('bnhfk,bhok,bhpk->bnhfop', Sb, Kd, Kd)       # K diag(Sb) K^T per row: [B,2,H,F,4,4]
    b_oo = diagonal(Bm, -2, -1).permute(0, 4, 1, 2, 3)       # [B,4,2,H,F] prior predictive variances
    nz = eps[:, [0, 2], :, :, 0] / sqrt(b_oo[:, [0, 2], :, :, 0] + W.om0[:, 0])         # bin-0, first closing, per seat
    x = cat(e, e.flip(1), nz.flatten(2), W.Pm(LN(einsum('bnhfk,brk->brnhf', Mb, kp).flatten(2))),
            W.lgs(log(einsum('bnhfk,brk->brnhf', Sb, kp ** 2))), kap[:, None].expand(-1, 2, -1), cfg.inputs(), W.role, -1)
    c = W.mlp(LN(x)); hd = W.H(c)                            # [B,2,512]; no noise on the state path
    om = (softplus(W.grp(hd.a_om) + W.b_om) + cfg.om_min).repeat_interleave(2, 1)        # [B,4,2,H,F] by writer seat
    e2 = eps ** 2 / (b_oo + om); nu = cfg.nu(W.nu_g)                                       # normalised surprise; nu learned or set
    pi = cfg.s_write * pres * vd.flat_obs() * W.phi(dt) * (nu + 1) / (nu + e2) / om * (1 - gap).view(-1, 1, 1, 1, 1)
    Pi = pi.permute(0, 2, 3, 4, 1); G = Pi[..., :, None] * inverse(eye(4) + Bm * Pi[..., None, :])  # Π(I+BΠ)^-1, [B,2,H,F,4,4]
    M = Mb + Sb * einsum('bnhfo,bhok->bnhfk', einsum('bnhfop,bpnhf->bnhfo', G, eps), Kd)   # (1)
    L = Lb / (1 - Sb * einsum('bhok,bnhfop,bhpk->bnhfk', Kd, G, Kd)).clamp_min(1e-6)     # (2) moment-matched marginal
    k = sparsemax(hd.l / W.T); qq = sparsemax((hd.q + cfg.need @ W.Gn.T) / W.T)          # [B,2,K]
    mu = einsum('bnhfk,brk->brnhf', M, k)                    # (3) mean, both seats
    var = einsum('bnhfk,brk->brnhf', 1 / L, k ** 2) + softplus(W.grp(hd.a_v) + W.b_v) + cfg.v_min  # (3) spread
    ell = W.slot_surprise(e2, pi > 0, Kd)                    # [B,2H,K] log key-weighted mean e2 per (row group, slot)
    val = val * (1 - gap)[:, None, None]; ring, val = push(ring, hd.l, val, 1 - gap)     # attached within a chunk
    return (cat(W.Pi[0](mu), W.Pi[1](var.log()), W.Pi[2](einsum('bnhfk,brk->brnhf', M, qq)), c, -1), W.L(mu), W.Lv(var.log())), \
           (M, L, ring, val, k, hd.a_row.sum(1), hd.a_slot.sum(1), ell)
```

Notes:
- `grp` broadcasts the 2n_H row-group values over channels (and over slots, for the rates).
- `closing` returns, per bin and seat, up to two ring positions of moments whose bin closes now, plus their validity bits (0 if none or before the last gap). It works by elapsed time, so the ring is sized in seconds.
- `phi(dt)` is min(1, Δt/w_h) per bin.
- `cfg.nu` returns the learned ν_g or the operator's value.
- `cfg.s_write` applies s^∘ on rows holding her features and s^• per group (face, head, voice, words) on rows holding his, in each seat's order.
- **Initial state:** M = W₀, Λ = Λ₀, an empty ring, ℓ = 0. A new partner starts at the population's map and certainty, with no jump at birth (X3 B13).

---

## 6. Training recipe, gate, baselines, budget

**Harness.** EB6 with the v2 amendments (H1 shared linear paths, here for μ and log σ²; H3 `lived` with the leak test; H4 60-s lookahead; H5 equal truncation and gaps within each pair) and the v3 amendments (one absence law; extra term off against the GRU; named live sources and the bleed check; jitter rule §3.6; the shared map layout). There is no sampled noise on the state path. The VIB sample is on the code head only.

**Batch and truncation.**
- B = 64 session streams, both seats in one pass.
- L = 600 processed steps. (M, Λ, ring, ℓ) are carried detached across chunks, and each stream's first chunk starts at a random offset.
- A **paired** L = 1,200 run with the frozen-Λ arm and the GRU.
- The ring is attached within a chunk (key encoder gradient from delayed writes) and invalidated at gaps.
- Checkpointing every 25 steps (§1: ≈ 11–12 GB at n_H = 10, ≈ 8–9 GB at n_H = 7).
- Compiled step (`torch.compile`, CUDA graphs per chunk; CCEC2 F6). A plain Python loop is 3–5× slower.

**Optimiser.**
- AdamW, learning rate from the gate ({10⁻³, 3·10⁻⁴}), cosine decay with 1,000 warm-up steps.
- Weight decay 0.01 on the MLP, heads, P_m, Π, L and L_σ; none on W₀, Λ₀, b_ν or w.
- Gradient clip 1.0.
- bf16 matrix products. M, Λ, G, the n_o × n_o solves and all reciprocals in fp32.

**Initialisation.**
- Λ₀ = 1 in standardised units. ω ≈ 1, so a full-weight one-hot observation on bin 0 halves the variance.
- **Slot forgetting rates log-spaced over lifetimes of 1–60 s** (CCEC2 S1), not EC6's 0.5 s–1 h. The row-group biases are equal.
- ν_g = 8 (1/ν = sigmoid(b_ν) = 1/8). w_g = 0.
- W₀ at the population's mean future per bin, plus small noise per column.
- T so that about 8 slots are in a key's support.
- L and L_σ at the identity on matched channels.

**Curriculum** (failures are located by phase):
1. single interactions;
2. chained sessions with sampled gaps.

Both use the exact sequential step. EC6's information-form phase is dropped: the moment-matched line is not linear in (η, Λ), and CCEC2 m1 showed that phase trains a different operation. The mean-field arm could still use it as a warm start; it is not used in the comparison.

**Time per epoch (estimate from shapes, not measured).**
- About 1.0·10⁸ processed steps after dropout (EB6 §6.6), so 1.56·10⁶ sequential steps at B = 64.
- At 5–9 ms per compiled step: **≈ 2–3.5 h at n_H = 7 and ≈ 3–4.5 h at n_H = 10.**
- That is EC6's 2–3 h (CCEC2), plus the n_o = 4 padding and the moment-matched line.

**Mechanism-alive logs (every 1,000 steps).**
- the distribution of log(Λ/Λ₀) per bin;
- the median information share 1 − Λ̄/Λ on touched entries per bin;
- the mean Student-t weight u per row group, against ε̃;
- the learned ν_g and w_g;
- ρ against ℓ (CCEC1 m2);
- the share of observations with ω at ω_min;
- the clamped share of (2);
- key support size and entropy;
- slot usage and dead slots;
- the encoder's gradient norm from far-bin writes;
- the share of steps with a second closing.

**The learnability gate** (EB6 §6.4: 2 % of sessions, ≤ 2 GPU-hours). The run must be stable and competitive with the GRU at 0.5–3 s, and alive:
- **the gain condition:** the median information share on touched entries stays above 1/100 at the end of the longest chained stream, per bin. By §3.5 this is r/f ≥ 1/100. A failure says which rates are too slow for their touch rate;
- more than 8 slots in use;
- non-zero far-bin gradient to the encoder;
- the state read's 68 % coverage within 55–80 % per bin;
- mean u strictly between its bounds (the Student-t weight neither always 1 nor always 0).

A failing arm stops there, with the failed condition named.

**Baselines** (all in the shared map code, at equal state unless noted):
1. **Certainty frozen** (Λ ≡ λ_c, line 2 off, ν = ∞). This is Gated DeltaNet in two seats with delayed lived-future rows and the jointly solved four-observation write; it is ED1's GDN arm. *Decisive.*
2. **ν = ∞** (no Student-t; certainty counts touches). *Decisive for this slot's claim.*
3. **Mean-field certainty** (`cov_form = meanfield`, EC6's line 2). *Decides the overconfidence repair.*
4. **Student-t in certainty only** (`robust = certainty`). The mean is written with Gaussian π, the certainty with u. This separates "contradiction should not confirm" from "contradiction should not move the mean".
5. **KDN-type process noise** (`forget_form = process_noise`). The mean decays at ρ whatever its certainty, and the variance inflates. This separates "certainty decides how long" from "certainty decides how much".
6. **Per-slot certainty** (one precision per slot, shared across rows; KDN-diagonal).
7. **ED1's yield arm** (EC1; S has Λ's shape): size decides against confirmation decides, at equal state.
8. ED3 (replay over certainty) and EB6's general baselines (GRU, Mamba-2, Gated DeltaNet, Transformer-XL, the whole-session Transformer); the floors (partner removed, shifted by 30 s, map reset per interaction).

**Metrics.**
- EB6's metrics: NLL by bin, seat and channel group; by interaction index within the session; InfoNCE; the shifted-partner gap; carry gain **per gap decade** (F1).
- Plus the calibration of the state read: 68 % and 95 % coverage and PIT histograms **per bin** (CCEC1's ED2 slot).
- Plus the lesion "Λ replaced by Λ₀ at test".
- Plus the forecast change after a sustained shift in a partner's channels (identified label-free, as stretches where his bin-0 normalised innovation stays above 2 for ≥ 30 s), against baseline 1 (CCEC3 m4).

**Decision rule (pre-registered).**
- ED2 counts only if it beats baseline 1 on L_pred at 5–60 s on interactions k ≥ 2 by more than twice the seed SD and the bootstrap half-width, or on the state read's coverage per bin at equal NLL. Otherwise it is scored as baseline 1.
- The Student-t weight is kept only if ED2 beats baseline 2 on the same comparison, or on coverage in the top quartile of contexts by ε̃ variance.
- Moment matching is kept only if it beats baseline 3 on coverage at equal NLL.
- If ED2 does not beat baseline 5, "certainty decides how long" is dropped and only the gain is kept.
- Results are reported with and without H1, and with α_s = 0 against the GRU (F2).

**Budget.** Inside ED1's family, ED2's main arm is ED1's certainty setting, and baseline 1 is its GDN arm. ED2 adds:
- the gate for arms 2–6 (5 × ≤ 2 h ≈ 10 h);
- one full epoch of baseline 2 (≈ 2–3.5 h);
- two more seeds of ED2 (≈ 4–7 h).

That is **≈ 16–20 GPU-hours beyond ED1's 25–30**. Arms 3–6 get full runs only if the gate shows their mechanism alive and different.

**Ablation predictions (Principle 5, written before training).**

| Removed or changed | Predicted change |
|---|---|
| certainty frozen (baseline 1) | NLL at 5–60 s on later interactions rises; coverage worsens most on rows whose evidence varies (face rows across occlusion) |
| ν = ∞ (baseline 2) | in contexts with high ε̃ variance, the state spread falls below the real error (coverage < 68 %) and v grows to compensate; carry gain on consistent contexts unchanged |
| mean-field certainty (baseline 3) | coverage falls below nominal on high-entropy keys; no change on near-one-hot keys |
| Student-t on certainty only (arm 4) | single large surprises move the next interaction's forecast in their slot more than in ED2, and coverage is equal |
| KDN-type process noise (baseline 5) | carry gain across gaps falls in slots that held the most certainty before the gap; slots near Λ₀ unaffected |
| per-slot certainty (baseline 6) | face-row NLL after stretches without a face worsens (voice evidence lent them certainty) |
| w_g ≡ 0 (forgetting blind to surprise) | after a sustained shift in a partner's channels, the forecast returns to the new level more slowly; calibration in the shifted stretch worsens |
| φ ≡ 1 (overlapping windows counted per frame) | far-bin (≥ 12.8 s) state spread collapses within minutes, the gate's gain condition fails on far bins, and far-bin carry gain falls |
| EC6's initial lifetimes (to 1 h) | the gain condition fails on chained streams in the most-used slots |
| r_min not given to the encoder | at r_min = 1/10 min forced at test, NLL at 15–60 s on later interactions rises more than when it was an input |
| one closing per bin only (backlog, EC1-style) | no measurable change at decimation 1; at 2 % jitter, a rise in bin-0–1 NLL near dropped frames |
| K = 8 | carry gain lost on sessions whose contexts are diverse (high slot entropy); low-entropy sessions unaffected. This is the brief's low-dimensional test |
| map and certainty reset between interactions | the persistence curve goes flat |
| α_s = 0 | coverage drifts and the gain over baseline 1 shrinks (the gain is no longer tied to a calibrated spread) |

---

## 7. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file (reports) | Where |
|---|---|---|
| Memory that carries its own uncertainty, a diagonal Kalman step, with a floor on certainty | **X1 U10** (R27 Fn5, R30 H6, R23 F7, R24 B3; carried repair CF4) | Λ, lines (1)–(2); the floor is Λ₀ |
| Evidence-counted gain | **X3 B2** (R77 CA1, R78 CB1, R85 CI1) | the gain; here counting confirmations, not touches |
| Bounded influence (Student-t weight) | **X3 B11** (R88, R89) | u inside π, learned ν_g; B11's Student-t form, now default, with the operator's override |
| Write by innovation | X3 B1 (R123–R125) | the innovation in (1) |
| Forgetting in the variance | kin to X3 B6 (R86 CJ6, R87 CK6) | Λ relaxes to Λ₀; means move only in proportion to lost certainty |
| Learned forgetting hazards, log-spaced | X3 B5 (R77, R78, R81) | ρ per row group and slot; log-spaced initial lifetimes (now 1–60 s) |
| Elapsed-time step; a gap is one step | X3 B7 (R79, R80, R122–R124) | the exact forgetting step; φ in Δt |
| Presence as missing data | X3 B8 (R77, R120, R121) | m in π |
| Matrix fast-weight state | X3 A3 (R79, R80, R95); X1 U1 | M |
| Values that are what followed, delayed per row | X1 S8 (R22, R25, R27, R31) via EB3/EC1; X2 I9 (R35, R39) | 𝐊, 𝐲, the ring |
| Consolidation gated by change | kin to X2 I19 (R52–R54) | the information gain ½ log(Λ/Λ̄), now of confirmed evidence |
| One law for both people, two seats | X2 I2; X3 A8 (R92, R94) | one map, all observations jointly solved |
| Population prior plus per-pair fast state | X2 I5 (R53, R54); X3 D4 (R57); X1 S7 | (W₀, Λ₀) against (M − W₀, Λ − Λ₀); `partner_maps` |
| Births at zero weight | kin to X3 B13 (R119) | initial state (W₀, Λ₀) |
| Own acts as known inputs; need-free targets | X3 B3 (R81, R124, R125); X2 I24; X1 K1 | `self_write`; `need_acts_stored` |
| Act residual | X2 I28 (R35, R36) | the normalised bin-0 innovation in x, and ε̃ in u |
| Need keys a read, never shifts a mean | X3 D6; X2 I23 | G_need in q only |
| Multi-horizon likelihood; matched contrast; bottleneck | X3 D1, D2, D3; X2 I31 | EB6's loss, plus the state-read likelihood |
| Affect as reads of the operation | X3 C4 (R89, R112) | information gain per frame; state spread |
| Controls in training | X1 T4 | EB6's turn-phase test |

**From outside the X-files (adaptive filtering):**
- Student-t and VB-robust Kalman filters (Agamennoni et al. 2012; Roth et al. 2013; Särkkä and Nummenmaa 2009);
- variable forgetting factors (Fortescue et al. 1981);
- stabilised forgetting (Kulhavý 1987; Kulhavý and Zarrop 1993);
- ADF with moment matching (Opper 1998; Minka 2001);
- Mesa/MesaNet, KLA and KDN as the nearest operations;
- EWC, online EWC, SI; Bayesian synapses.

**Deliberately left out:**
- **a volatility level** (an HGF tier). It would be a fourth line; its role goes to w_g · ℓ;
- **directional forgetting** (Kulhavý 1987 in its direction-restricted form: forget only along excited directions). Under diagonal certainty with sparse keys, per-slot rates already forget per direction. A key-gated rate would be a second gate;
- **a full or low-rank covariance per row** (≈ 22 M numbers at n_H = 10);
- **iterating the VB step to convergence.** It is an arm (two iterations), not the default;
- **the yield** (EC1; a fourth assignment);
- **replay and a store** (ED3);
- **momentum**;
- **a present-state SSM**;
- **a point-process head.**

---

## 8. Configurations the operator chooses (nothing decided)

One trained model serves every value of the rows marked "trained", because those values were sampled and given to the encoder.

| Configuration | What it sets | In training |
|---|---|---|
| `self_write` (s^∘) | evidence factor on rows holding her features, both seats | trained: {0, ½, 1} |
| `need_acts_stored` (ϑ_N) | the live target of her rows: her need-free act, her realised act, or a mix. This is how need can enter the stored evidence, beside `need_query` | n/a on Seamless (no body) |
| `k4_write` (K4) | evidence factor per group on rows holding his features: **face, head, voice, words** (his live speech row log(1 + `stt_word_emits`)). At 0 a group still conditions c (K4b's conditioning) but adds neither content nor certainty. **Both readings of K4's word clause are configurations of this row**: words learnable (words = 1) or excluded (words = 0). On the loss side, the harness's `w_other_words` scores his words group both ways | trained: {0, ½, 1} per group |
| `innovation_bound` (the singular evening) | **every bound on one moment's evidence, on one row:** ν (the learned ν_g, or a value: ∞ removes the Student-t weight; 8; 3); **ω_min** (moved from `certainty_bounds`, CCEC3 m1: how much evidence one moment can carry at most); and the **data clip** of standardised targets Y (∞ allowed; QC-flagged frames as presence 0). No other cap on one moment exists in the operation | trained, drawn jointly: ν_op ∈ {learned, ∞, 8, 3}; ω_min ∈ {10⁻⁴, 10⁻², 10⁻¹}; clip ∈ {∞, 8, 4} SD |
| `certainty_bounds` | the minimum forgetting rate r_min: how certain, and so how permanent, anything can become | trained: r_min ∈ {0, 1/h, 1/10 min} |
| `absence_clock` (`own.time`) | which Δt the forgetting step sees on gap steps: raw, warped, or stopped (0) | gaps of 0 (p = 0.1) or log-uniform [10 s, 1 day]; raw |
| `partner_drain` (`mourn.drains`) | **a separate row from `absence_clock`**: an extra forgetting rate r_drain on gap steps only. Its object: under `partner_maps = per partner`, that partner's lived part (M_P − W₀, Λ_P − Λ₀), which is his alone. Under one map, the lived part of the other-person rows, where her seat writes what followed in him. Said plainly: **under one map nothing is his alone**, because his seat writes his futures and her seat's other-person rows are the rows his seat writes her futures into. The shared body coordinates (Principle 3) make every entry a mix, so the drain on those rows also drains what his seat wrote there | not trained; default none |
| `partner_maps` | one (M, Λ), or one per partner over shared (W₀, Λ₀) (≈ 1.4 MB per partner) | one (on Seamless a session is one pair, so both train identically) |
| `need_query` (G_need) | need enters q only, never a key or a write | zero, frozen |
| `reach` | bins and the ring length in seconds (n_H = 1 with self rows is EB1's layout) | ED1's layout |
| `map_rebuild` | whether (M, Λ) is rewritten under new weights by replaying the stored live feature stream (Principle 7 allows feature streams) | n/a |
| `text_input`, `mimi_context`, `size` | as in EB6 | defaults |

**Arms the comparison chooses (not operator switches):**
- `cov_form` (moment | meanfield);
- `robust` (both lines | certainty only | off = ν ∞);
- `vb_iters` (1 | 2);
- `forget_form` (stabilised | process_noise);
- `certainty_granularity` (association | slot);
- `evidence_clock` (φ | per frame);
- `key_map` (sparsemax | softmax).

`seek.forecast` (L27) is not used: no handle scores her acts by his forecast response. **No new fixed text for Claude. No switch is decided.**

---

## 9. What of this state could reach Claude (named, not decided)

Principle 4: only by changing how Claude processes, never as numbers or words in its prompt. These are candidates; none is proposed as text, and none decides `send_snippets`, K9, Q36 or K4.
- **The spread of her present forecast,** σ^{2∘}_t: how sure the lived map is about the present context, now in confirmations.
- **The confirmed information gained per frame,** ½ Σ log(Λ_t/Λ̄_t): how much living is confirming her now. Contradictions add little to it.
- **The mean evidence weight of the present moment,** ū_t: how far the present runs against what the map held firmly. It is label-free, and it is the quantity a curiosity or arousal read could later be built on (X3 C4).
- **The information lost to forgetting** over an absence.
- **The active slots and how established each one is,** k^∘_t with log(Λ/Λ₀) along it.

These are also the label-free reads for evaluation. They drive nothing inside the operation.

---

## 10. Every EC critic objection to EC6, with its repair here

| # | Critic, item | Objection | Repair in ED2 | Where |
|---|---|---|---|---|
| 1 | CCEC1 count; CCEC2 count; CCEC3 count | Line (1)'s comma clauses (Λ̄, M̄) should be underbraced | underbraced; G underbraced and reused in (2) | equations |
| 2 | **CCEC1 S1** | certainty counts visits, not confirmations; inconsistent frequent contexts become rigid and calibration moves into v | Student-t weight u = (ν+1)/(ν+ε̃²) inside π, ν learned per row group; closed form g(ν, κ) ∝ κ^{−1/2}; ν = ∞ is baseline 2 (decisive); the operator's override on `innovation_bound` | where-list; §3.3; §6; §8 |
| 3 | CCEC1 m1 | mean-field overconfidence under spread keys | moment-matched line (2) by default: the exact marginal per step, never above mean-field; mean-field as arm 3; coverage per bin | (2); §3.1–3.2 |
| 4 | CCEC1 m2 | certainty is lowered only by forgetting; ρ should read ε̃ explicitly | w_g · log ε̄²_{g,j} in the rate, per (row group, slot); ρ logged against ℓ; w ≡ 0 ablation | where-list; §6 |
| 5 | CCEC1 m3 | KLA does bind keys to values and trains variances; KDN's process noise is not "OU" | descriptions corrected; arm renamed KDN-type process noise | §4; §6 |
| 6 | CCEC1 ED2 slot | moment-matching arm; ρ reading ε̃; calibration per bin (PIT); closed form of lifetime under inconsistent evidence | moment matching is the default (stronger than an arm); PIT and coverage per bin; t_½(κ) = (1/a) ln(2 + fπ₀φg(ν,κ)/(aΛ₀)) | §3.3; §6 |
| 7 | **CCEC2 S1** | the gain winds down within a chained session; the gate cannot see it | lifetimes start at 1–60 s; r_min sampled {0, 1/h, 1/10 min} and input; the overlap factor φ (far bins no longer take 256 copies per window); the gain condition in the gate; closed form "steady gain ≈ r/f" | §3.5; §6 |
| 8 | CCEC2 m1 | phase 1 (information form) trains a different operation | dropped: exact sequential step from the start for ED2 and every paired arm | §6 |
| 9 | CCEC2 m2 (F2) | the state-read likelihood is extra supervision | the nesting baseline carries it (σ² = λ_c⁻¹‖k‖² + v); ED2 also reported with α_s = 0 against the GRU | §2; §6 |
| 10 | CCEC2 m3 (F1); CCEC3 G2 | the gap range was unstated | one law: 0 (p = 0.1) or log-uniform [10 s, 1 day]; carry gain per gap decade | §2 |
| 11 | CCEC2 F3 | her own side live | one named live source per channel | §1 |
| 12 | CCEC2 F4 | speaker bleed | parity check of his channels while only she speaks, after AEC | §1 |
| 13 | CCEC2 F5 | slow rates get gradient only within 60 s | stated: through gap steps inside chunks (∂ρ/∂r = −Δt e^{−Δt r}, gaps over four decades), the paired L = 1,200 run; learned rates reported against initialisation | §3.6 |
| 14 | CCEC2 F6 | sequential designs are launch-bound | compiled step with CUDA graphs per chunk; step times stated under that assumption | §6 |
| 15 | CCEC2 F7 | zero, one or two closings per bin; EC6 did not say which moment | n_o = 4 joint solve: zero means π = 0, two means two observations each with its own key, window and π; no shared budget, stability holds for any n_o; ring sized in seconds | §3.4; §3.6; §5 |
| 16 | CCEC2 F8 | one layout for the map designs | EC1's rows, keys and ring, with n_H as ED1 fixes it; numbers given at 10 and 7 bins | header; §1 |
| 17 | CCEC2 throughput | EC6 counted frames before dropout | 1.0·10⁸ processed steps; 2–3.5 h per epoch at n_H = 7 | §6 |
| 18 | CCEC3 m1 | ω_min is a second fixed cap on one moment's evidence, in another row | moved onto `innovation_bound` with ν and the clip, all sampled including "none"; share at the floor logged | §8 |
| 19 | CCEC3 m2 (G3) | `partner_drain` has no object under one map | an extra rate on gap steps on the other-person rows' (M − W₀, Λ − Λ₀) under one map, with the side effect stated; that partner's lived part under `partner_maps`; why nothing is his alone under one map | §8 |
| 20 | CCEC3 m3 (G1) | ν sampled, but the clip trained at one level | clip ∈ {∞, 8, 4} drawn with ν and ω_min | §2; §8 |
| 21 | CCEC3 m4 | entrenchment is the default; slot forgetting should read per-slot normalised innovation; report the change after a sustained shift | per-slot ℓ in the rate (row 4); and certainty no longer grows on contradicting moments (row 2); the sustained-shift metric against baseline 1 | where-list; §6 |
| 22 | CCEC3 m5 (G5) | `k4_write` silent on his words | per-group factor with a words group; both readings as values of the row | §8 |
| 23 | CCEC3 G4 / checklist | low-dimensional ablation | K = 8 kept, with its prediction | §6 |
| 24 | ED brief checklist | ϑ_N via a `need_acts_stored` row | the row is present | §8 |
| 25 | EC6's own objection 2 | ω can collapse | ω_min on `innovation_bound`; the state-read likelihood penalises overconfidence; the gate's coverage and gain conditions | §6; §8 |

---

## 11. Objections I can see now, each with a repair

1. **The Student-t weight makes a real change look like outliers at first.** A partner who changes is discounted until forgetting catches up.
   - Repairs that are already in the lines: w_g lets persistent surprise speed forgetting where it occurs. As Λ falls, b_oo grows, ε̃ shrinks and u recovers, which is the Student-t filter's own recovery. ν is learned, and ν = ∞ is reachable.
   - The sustained-shift metric and the `robust = certainty` arm measure it.
   - If both fail, the remaining option is a volatility level, a fourth line, not added.
2. **u uses one VB iteration against the prior.** A huge surprise on an uncertain association is judged against the prior predictive variance, which already includes that uncertainty. So new associations are not discounted, which is the intent. Iterating can change u where several observations conflict. Repair: the `vb_iters = 2` arm.
3. **φ is a fixed units choice.** Its form min(1, Δt/w_h) counts independent seconds, in the class of ZOH's Δt in a gate, not a behavioural law. The learned ω takes everything else. Repair: the `evidence_clock = per frame` arm, with its prediction.
4. **n_o = 4 padding doubles the 𝐊-terms on every step for a 2 % event.** Repair: a kernel that skips bins whose second closing has π = 0; or run every arm at n_o = 4, so the comparison stays fair either way.
5. **The clamp on 1 − Σ̄q is a numerical cap on one step's certainty rise.** It binds only beyond a 10⁶-fold rise, it is logged, and ω_min on `innovation_bound` makes it unreachable at the two non-numerical values. It is stated here so that it is not a hidden second cap.
6. **The learned ω could absorb inconsistency (ω large in scattered contexts), making u redundant.** ω is a head of the present context. It cannot know an association's history of disagreement unless c encodes it, while u is per moment and per row. Baseline 2 shows whether u adds anything once ω is learned.

---

## 12. Joins and special cases

- **Gated DeltaNet ⊂ ED2** (Λ frozen, ν = ∞): the jointly solved four-observation delta rule with delayed lived-future rows. It is ED1's GDN arm. **EC6 ⊂ ED2** (`cov_form = meanfield`, ν = ∞, φ ≡ 1, w ≡ 0, n_o = 2). **KDN-diagonal ≈ ED2** with per-slot certainty, process-noise forgetting, ν = ∞, one seat and no spread read.
- **ED1 (EC1's yield).** Same rows, keys, ring and state size (S ↔ Λ). The join (M, S, Λ, read) is four assignments, so it is not proposed. They are two settings of one code base, compared at equal state.
- **ED3 (J-C).** ED3's replayed writes are further observations in ED2's joint solve, each with its own π. The Student-t weight then also bounds how much a replayed moment can confirm, because a replay that disagrees with the association now carries little evidence. With moment matching, a moment replayed under the same key adds diminishing marginal certainty only if its π is shared across the replays. So pseudo-evidence from repeated replay is still possible, and ED3's guard is still needed. ED3's mean-field information form is ED2's `cov_form = meanfield` arm.
- **EB5 / EC3.** Their Student-t surprise weight is now inside ED2's evidence by default, with the operator's override.

Nothing was trained, simulated or run; no data was opened; no switch is decided; no fixed text for Claude is proposed.
