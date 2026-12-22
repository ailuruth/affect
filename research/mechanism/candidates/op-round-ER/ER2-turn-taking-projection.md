# ER2: voice-activity projection as her timing state (new field: spoken-dialogue turn-taking)

Designer ER2, round ER, 2026-12-22. Slot: row ER2 of op-round-ER/00-brief.md. **New field:** spoken-dialogue turn-taking, i.e. voice-activity projection (VAP) and the models before and after it. Conversation analysis is read for timing only, and no named act enters anything. **Nearest earlier lines:** EQ6 (timed contingency, J-tc, final) and the events line (EJ3 → EK3; EO3's point process). Both are compared at equal state below.

## Count and length, first

- **Three equations, three display lines, three assignments:** (1) projection, (2) memory, (3) read. Under `strong` and `complete` the block (1s) is EQ6's, byte for byte. It is the shared reading R, counted on both R footings as the record does. It is not a fourth line.
- **Counting convention.** CCEB1's convention as kept through CCEN1, with R-N1: every state- or input-dependent term is displayed; parameter-only terms, operator rows, schedule facts, primitives and logs read by nothing go in the where-list. CCEO1's rulings R-O1 to R-O6 apply, and R is given on both footings (R-O2). Tokens come from CCEH1's script, copied unchanged from /tmp/claude-0/CCEQ1/len.py to /tmp/claude-0/ER2/len.py and run over this file's display blocks. The script is private and is not evidence.

| Setting | Lines | Weak | Strong, R symbolic | Strong, R written | Nearest earlier line (same footing) | Longer or shorter |
|---|---|---|---|---|---|---|
| **J-vp (main)** | (1) 145, (2) 156, (3) 60 | **361** | **381** | **464** | **EQ6 main 560 / 580 / 663** | **shorter by 199 tokens (−35.5 % weak; −30.0 % R written)** |
| same, against the events line | | 361 | | | EK3 268 | longer by 93 (+34.7 %) |

- **Against its nearest line (EQ6), it is shorter.** Every one of its three lines is displayed in full. The strong-form increment (+20 symbolic, +103 written) is taken on EQ6's footing, because (1s) is the same block.
- Nothing is hidden. Each of the following is a stated primitive, a schedule fact or a parameter-only term, listed in the where-list: the bin sets β_j, the horizon H = 20, the class map `onehot(·)` over 2⁸ joint patterns, the no-gap-in-window indicator, the keep flag n_s and the operator's per-moment factor ς_s.

---

## The three equations

$$
\textbf{(1) projection}\qquad \pi_t=\operatorname{softmax}\big(U_\pi h_t+U_r^{\top}M_{t-1}^{\top}k_t\big),\quad h_t=a_t\odot h_{t-1}+(1-g_t)(1-a_t)\odot W_h\big[\xi^{\circ}_t;\ \xi^{\bullet}_t;\ \xi^{\circ}_t\odot\xi^{\bullet}_t\big],\quad a_t=e^{-\Delta t_t\,\mathrm{softplus}(W_a[\xi^{\circ}_t;\,\xi^{\bullet}_t]+b_a)},\quad k_t=\mathrm{nrm}(W_k h_t),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big)
$$

$$
\textbf{(2) memory}\qquad M_t=\bar M_0+a^M_t\,(M_{t-1}-\bar M_0)+m_s\,k_s\big(U_r(\hat y_s-\pi_s)\big)^{\top},\quad s=t-H-1,\quad \hat y_s=\mathrm{onehot}\Big(\big[\mathbb 1\big[\tfrac{1}{|\beta_j|}\textstyle\sum_{i\in\beta_j}\sigma(w_v^{\top}x^r_{s+i}+b_v)>\tfrac12\big]\big]_{r,j}\Big),\quad m_s=\varsigma_s\,n_s\,\sigma(w_\eta^{\top}h_{s-1}+b_\eta),\quad a^M_t=e^{-\Delta t_t\max(\mathrm{softplus}(w_M^{\top}h_{t-1}),\,r_{\min})}
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h_t;\ U_r\pi_t;\ M_t^{\top}k_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**Under `strong` and `complete`**, both seats' code inputs are read through her body map. This is EQ6's (1s), unchanged:

$$
\textbf{(1s)}\qquad x^{r}_t=\big[R(y^{r}_t,m^{r}_t);\ m^{r}_t\big],\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\quad \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big)
$$

(The π_k inside R are R's component weights. They are not the projection π_t, and R's notation is kept as filed.)

**Order at each step t:**
1. Line (2) writes moment s = t − 21. Its two-second future (frames s+1 … s+20 = t−20 … t−1) has just closed.
2. Line (1) forms the projection at t from M_{t−1}.
3. Line (3) reads from M_t.

A gap is one absence step: g_t = 1, ξ = 0, Δt_t = κ_u(Δ), and every pending write whose window touches the gap is dropped.

### Where-list

**Line (1): the projection**
- **Seats:** r ∈ {∘ her, • him}. x^r_t is the code input of seat r: the 49-dimensional reading under `strong` / `complete`, the 68 raw features under `weak`, with validity, exactly as EQ6.
- **E** is EQ6's encoder: a causal convolution over 8 frames, in → 128, GELU, 128 → 32, one weight set per input type, shared by both seats, with a learned seat offset of 2 × 32. ξ^r_t = 0 for an absent seat (pres^r_t = 0) and on gap steps.
- **h_t ∈ ℝ¹²⁸** is a diagonal linear recurrence whose decay depends on the input. a_t reads only the inputs, so the recurrence is linear in h and can be scanned. The product term ξ°⊙ξ• is the only cross-person interaction before the head. It stands in the place of VAP's cross-attention between channels.
- **The projection π_t ∈ Δ²⁵⁵** is over the 2⁸ = 256 joint voice-activity patterns of both persons. Each person has four bins over the next 2 s, β₁ = {1, 2}, β₂ = {3 … 6}, β₃ = {7 … 12}, β₄ = {13 … 20} frames ahead (0–0.2, 0.2–0.6, 0.6–1.2 and 1.2–2.0 s). These are VAP's bins, written from memory of Ekstedt and Skantze 2022 (arXiv 2205.09812) and exact on the 100-ms grid. H = 20.
- **U_π ∈ ℝ^{256×128}** is the population head.
- **The dyad tilt U_rᵀMᵀk:**
  - U_r ∈ ℝ^{d_c×256} is a learned class embedding. It is tied between the write and the read, so the write is exactly one gradient step of the cross-entropy on the tilt (§1.3).
  - M ∈ ℝ^{d_k×d_c}, with d_k = 32 and d_c = 50 in the main setting.
  - k_t = nrm(W_k h_t), with nrm the unit-L2 normalisation.
- **Precision:** the logits and the softmax run in fp32.

**Line (2): the memory**
- **The realised pattern ŷ_s** is her own reading of both persons' voice activity over moment s's window:
  - σ(w_vᵀx^r + b_v) is one linear reader shared by both seats. It reads the code input, so under `strong` his part is R-clean.
  - A bin is active when its mean reading exceeds ½, VAP's rule.
  - ŷ_s is the one-hot of the joint class. It is not differentiable and carries no gradient.
  - The reader's parameters learn from L_read (§2). Live, her state receives only the reading.
- **Why the reading and not the label.** The loss targets are the recorded speech labels. The write uses the reading, so no recorded label of his and no raw channel of his enters her state (Principle 3, §3).
- **The write weight** m_s = ς_s n_s σ(w_ηᵀh_{s−1} + b_η):
  - ς_s is the harness's singular-evening factor (an operator row; v10's);
  - n_s is moment s's own keep flag, computed by the harness from aux_s (v10's `keep_flag`);
  - the learned rate reads h_{s−1}.

  Every factor is fixed by the time moment s is written (G1, H1). **m_s = 0 if any step in s … t − 1 is a gap step** (a schedule fact): no outcome is ever paired across an absence.
- **The relaxation target:** M̄₀ ∈ {M₀ (pull on); 0 (pull off)}.
  - A life is born at M₀ at either pull.
  - A drain returns M to M₀ whatever the pull.
  - M = 0 means "no dyad tilt": the projection is then the population head's. It is the population's timing, not "holding nothing" about him (label).
- **The rate:** r_min is the permanence-floor row's clamp, and the decay runs in the increment form, M̄₀ + expm1(·)(M − M̄₀) + (M − M̄₀). M is fp32.
- **Ring:** 21 pending moments, each with (k_s 32, U_rπ_s 50, m_s 1, and the two readings of frame s 2) = 85 numbers per moment. The ring is frozen on gaps and cleared at a life's birth.

**Line (3): the read**
- D_θ, VIB, Π, κ_t and φ(τ) are the harness's (v10, as EQ6's line (3) decoder).
- Π's input is [h 128; U_rπ_t 50; Mᵀ_t k_t 50; seat 2] = 230.
- Read under `p3.kappa_inverse` with `strong`, as EQ6.

---

## In words

- **Her state holds, at every moment, a calibrated projection of who of the two will be vocalising in each of four bins over the next two seconds.** It is one distribution over the 256 joint patterns, so overlap and shared silence are each a single outcome. The projection is her timing component. It is computed from a short recurrent summary of both persons' recent behaviour, read through her own body map.
- **Beside it she keeps a small memory of how this partner's turns have differed from the population's projection.** Each moment is written when its two-second future has closed. What is written is the difference between what she read happened and what she had projected, keyed by where the dyad stood when she projected it. A moment that went as projected writes nothing.
- **The memory tilts every later projection.** It fades at a learned, clocked rate across turns and absences, and so carries timing across days.
- **What the projection and the memory hold** (gap lengths after her offsets, overlap tolerance, whether he resumes after a pause of his, how her own timing follows his) **is learned and never named.**
- **Nothing in the operation names a partner, a situation, an act, a behaviour or a feeling.** The loader's turn fields are not read by any line, loss or flag. `bc_a` and `bc_b` are named acts; `silence_kind` uses the future and names its classes. The bins are the field's fixed grid.

---

## 1. The field, what is taken from it, and how this differs from earlier lines

### 1.1 The field, read for timing only
- **Continuous turn-taking models.** Skantze 2017 (SIGDIAL; from memory) trained an LSTM on both speakers' features to predict each speaker's future voice activity over a 3-s window, frame by frame, with no labelled events.
- **VAP** (Ekstedt and Skantze, Interspeech 2022, arXiv 2205.09812): a self-supervised objective that predicts the joint future voice activity of both interlocutors as one discrete state. That the output is such a distribution, and that the public implementation adds a current-VAD objective per channel, are confirmed from the paper's abstract and the authors' later descriptions. The four bins and the 256 states are from memory.
- **Successors** (from memory): prosody probes of VAP (Ekstedt and Skantze, SIGDIAL 2022); stereo, real-time and multilingual VAP (Inoue, Ekstedt, Kawahara, Skantze and colleagues, 2024); and full-duplex spoken-dialogue models that predict both channels' speech jointly (dGSLM, Nguyen et al. 2023; Moshi, Défossez et al. 2024).
- **Timing facts from conversation analysis and corpus phonetics** (research/levinson-torreira-2015-turn-taking-timing.md; research/stivers-2009-turn-taking-universals.md):
  - floor-transfer offsets have a mode near 200 ms;
  - gaps or overlaps under about 120 ms are not perceived;
  - responders must project ends of turns;
  - **individuals accommodate their gap length to a new partner** (ten Bosch et al. 2004, 2005, via Levinson and Torreira).

  These justify a fixed-horizon projection with a partner-specific part, and nothing more: no turn-unit, act or category enters.
- **Entrainment vocabulary** (research/levitan-2011-2012-acoustic-prosodic-entrainment.md): proximity, convergence and synchrony, at session level and at turn level on adjacent inter-pausal units (IPUs). Used only in §4's measures, never in the mechanism.

### 1.2 What is new here against the field
- **Persistence.** VAP and its successors condition on a window of the last tens of seconds and keep nothing after it. J-vp keeps a dyad memory M that is born at a learned population point, written only by closed outcomes and faded at a clocked, learned rate. So the projection of this partner's timing persists across turns and across absences.
- **Learning from what she reads happened.** The field's models adapt only through their weights. J-vp's memory is a fast weight on the projection's logits, written at test time by her own reading of the closed future (§1.3).
- **Principle 3.** The field reads each channel raw. Here both channels pass through her body map, and the realised outcome she writes is her reading.

### 1.3 The write is one step of the field's own objective, delayed to the horizon (an identity, not a law)
- With the logits ℓ = U_πh + U_rᵀMᵀk, the cross-entropy of a one-hot outcome ŷ has gradient ∂/∂M [−log π_ŷ] = −k (U_r(ŷ − π))ᵀ.
- So line (2)'s write is one gradient step of VAP's loss on the dyad tilt, with a learned step m_s, a learned key and a learned class embedding, applied at the moment the label exists (H + 1 frames later). I checked the identity privately on random numbers (/tmp/claude-0/ER2/; not evidence).
- What is learned:
  - how far a closed outcome moves the tilt (η);
  - in which directions of class space (U_r);
  - for which dyad states (W_k);
  - how long it lasts (w_M, r_min);
  - where lives start (M₀).
- No behavioural law is written by hand: the field's loss is the only inner objective.

### 1.4 Against the nearest earlier lines (the brief asks this)

| Line | What it holds | What J-vp holds instead | Special-case relation |
|---|---|---|---|
| **EQ6 (J-tc)** | a decayed table of pairs of learned change events (any modality) of two people at lags, with per-person clocks and a log-normal survival law; non-arrival as a timed mark | **no events and no clocks.** Time is a fixed grid of future bins, and the distribution is **joint over both persons**, so overlap and mutual silence are outcomes in their own right. The persistent part is a delayed-outcome fast weight in class space, not a count table | neither is a special case of the other. EQ6 cannot represent the joint bin pattern except through two marginal laws addressed by one table; J-vp cannot represent a waiting time past 2 s, a non-voice change type or Watson's two indices |
| **EK3 / EJ3 (events line)**, EO3 (point process) | compensators of learned change marks in continuous time; an intensity of his onsets | a discrete-time joint projection over a fixed horizon, trained by the field's 256-way loss; voice activity only | at M ≡ M₀ and with one bin per person J-vp is a discrete-time two-person hazard of vocal onset; the events line's learned marks are absent |
| **EQ2 (test-time memory)** | a network per conversation fitted at test time to next features | a test-time fast weight on **projection logits only**, written by the projection loss with a **label delayed exactly to the horizon** | same family by form (TTT / fast weights); J-vp is a one-step, low-rank, delayed-target instance with a fixed population head |
| **Skantze 2017; VAP** | a recurrent or attention predictor of future VA per window | the same head on a linear recurrence, plus the dyad memory | **J-vp at M ≡ M₀ (no write) is a VAP head on a gated linear recurrence**: the no-memory corner of §6.4, a decisive baseline |

---

## 2. Training data and objective

**Data.**
- The Seamless Interaction `official_split = train`, both people per 100-ms window, through the harness's session cache and stream iterator over training/data/loader.py's features, after `inputs.clean` and the shared offline input stage (§4).
- **Features that exist, and their rates** (from training/data/README.md, loader.py and research/data-prep/; shapes only, no data opened):
  - **at 100 ms:** `voice[N, 9]` = (f0_st, voiced_share, energy_db, **vad_live** share, BU, r, q, BRE, a_on) as bin means; **`speech[N]`** = released VAD ∪ timed words (D154), binary; `vad[N]` released Silero only; `word_onsets[N]`; `stt_word_emits[N]`;
  - **native, at 100 Hz** (`native=True`): energy_db, vad (the live energy VAD), voiced, f0_semitones, BU, r, q, BRE and a_on per 10-ms hop;
  - Mimi codes at 12.5 Hz;
  - pair-level `turns` (who, floor, silence_kind, bc_a, bc_b).
- **Inputs:** the harness's code inputs, whose voice group carries `vad_live` (the live energy VAD) and `energy_db`. This follows the data spec's M5 advice: feed the live energy VAD as an input, and train on VAD ∪ words as the speech target.
- **Targets of L_VAP and L_read:** `speech` per person (D154; timing numbers only).
- **Never read:** the `turns` fields; the native 100-Hz arrays (except by phase 0a's measures in §4, offline); Mimi.
- **Lives:** 4–40 interactions chained by the harness, with gaps by its synthetic law, one step each. Label: "shape in Δt set by construction; only the carry is scored". Each seat is "her" in turn. Label: on Seamless her voice activity is a recorded person's.
- **Splits:** selection on `eval_disjoint` dev; tests on `eval_disjoint` test and `v3_split` test.

**Objective.**

L = L_harness + λ_V L_VAP + λ_r L_read + β L_VIB

- **L_harness:** the harness's terms. These are the masked Gaussian NLL of both persons' features at τ log-uniform on (0.1, 60] s through line (3), the mismatched-partner contrast, λ_• times his seat's loss, and the K4 terms at (0.4, 0.2, 0.4), with the word clause at factor 1 and (iii)'s two labelled forms.
- **L_VAP:** −log π_s(y_s), the field's 256-way cross-entropy.
  - y_s is the joint class of both persons' recorded `speech` over moment s's bins.
  - It is masked where either seat is absent in the window or a gap lies inside it.
  - Projections made in a chunk's last 20 frames are carried (`carry_out`) and scored in the next chunk, so the score reads no frame beyond the chunk.
- **L_read:** the binary cross-entropy of σ(w_vᵀx^r_t + b_v) against `speech^r_t`, for both seats. This is the per-channel current-VAD objective the VAP implementation also carries. It trains only (w_v, b_v), and λ_r = 0.1 is an engineering constant.
- **λ_V ∈ {0.3, 1, 3}:** a Rule-A arm on held-out L_pred (L_VAP cannot select itself).
- **What learns:** E, W_h, W_a, W_k, U_π, U_r, w_η, w_M, M₀, w_v, Π, VIB and D_θ. R never learns (`vap.R_isolated`). r_min and ς are rows, n is the harness's flag, and H and the bins are the field's grid.

**Why this objective gives her state what the Principles ask.**
- **No term rewards his expressions.** L_VAP and L_read are likelihoods of both persons' recorded voice activity. They are maximised by calibrated projection, never by more or less speech of his. No act of hers is generated, scored or chosen. Watson's contingency maximising and engagement stay out (Principle 6).
- **Timing as state (the Goal: "the timing feels right").** The cheapest way to minimise L_VAP over a life is to carry in h who is vocalising and how the floor has been moving, and in M how this dyad's turns depart from the population. M is the only path by which a closed two-second outcome reaches any later projection, and it fades only by the learned clocked rate. So persistence is trained by the carry across chunks and gaps.
- **Two agents as one system** (the brief's open problem): the projection is joint by construction, so its state is a property of the pair, not of either person.
- **Principles 1 and 2:** continuous features in, no label in any input, no emotion variable; the bins are timing, not categories.
- **Principle 3:** §3. **Principle 6:** as above. **Principle 10:** one objective; the write is that objective's own gradient step (§1.3).

---

## 3. Principle 3 and D171

- **`strong` is live,** with D19 in EN2's form. `complete` is booked beside it, "equal to `strong` for the state; changes his target space", labelled broader. `weak` is the third form.
- **What of him reaches each part under `strong`:**
  - ξ• comes from E(x•), with x• = R(y•, m•);
  - the realised pattern ŷ_s comes from her reader on x•;
  - k, η, the rate and the read come from h.

  His recorded `speech` labels enter **only** the losses (targets), as his features do in every family.
- **The pinned door `p3.her_state[vap]`:**
  - serve R's outputs from the fp32 cache (after the offline input stage);
  - perturb his raw body channels over a 64-frame window with a forced gap step;
  - M, the ring, h, π, k, both (μ, σ²) and the keep flag must be bit-identical;
  - a power check unpins R and must see M move.
- **The offline bound test** (CCEQ3's repair, applies to every family): `p3.debleed_bound` is inherited from the shared stage (ER5 or ER6), unchanged.
- **D171: nothing bounds mirroring.**
  - No term penalises her projection, her timing or her features for following his.
  - Her own bins in π are free to come to track his (gap accommodation is exactly what M can learn).
  - The offline input stage removes recording artefacts only (§4). It bounds no output and is not there to prevent copying.
  - The shared dead time δ does not enter any line. The projection's first bin (0–0.2 s) lies inside δ (≥ 3 frames), so cross-person structure there may carry a clock offset. That is printed (`vap.lag_profile`), and the reported arm `vap.skip_dead` (bins start at t + δ) shows its size. Nothing is clipped from any output. Label: "δ is printed beside bin 1; it limits no output and is not there to prevent copying".

---

## 4. A recording leak against genuine vocal accommodation, answered with the field's own measures (EQ4's open question)

### 4.1 The question
EQ4's V2 flags a voice column when, inside his speech with no timed words of hers, her column co-modulates with his at the acoustic lag or shifts in level. CCEQ3 found that neither criterion separates a leak from a listener's genuine vocal behaviour: prosodic accommodation, and short non-word vocalisations, co-vary with the speaker. CCEQ3 offered a lag-signature repair at 100-ms resolution (r̂ at ô ± 1 frame against lags of 3–10 frames).

### 4.2 The field's answer: a leak and accommodation live in disjoint regions of (who holds the floor, lag, modulation rate)
- **Who is vocalising: VAP's four states.** From the per-person speech labels (released VAD ∪ timed words) every frame is none, his only, hers only or both. Each label is computed by Meta's per-person pipeline on that person's own bleed-suppressed channel plus the transcript.
  - A **leak** is his voice in her channel, so it lives in **his-only** frames, where her label is off.
  - **Accommodation**, in the field's own vocabulary (Levitan and Hirschberg 2011), is measured on each speaker's **own** IPUs: her IPU after a floor transfer against his IPU before it (turn level), and her sessions' IPU statistics against his (session level). These are **hers-only** frames, where he is silent and nothing of his can leak.
  - **Overlap** ("both") frames are ambiguous and are used by neither criterion. They are printed apart.
- **Lag.**
  - A leak is acoustic. It sits in her channel within tens of milliseconds of his sound, on one clock.
  - No human vocal response follows a partner's syllables that fast. Close shadowing of speech runs at about 250 ms (Marslen-Wilson 1973, Nature 244; from memory), and an auditory simple reaction is about 150 ms (from memory).
  - The field's turn-level measures pair IPUs across a floor transfer, at offsets of a gap (mode about 200 ms, Heldner and Edlund via Levinson and Torreira) or more.
  - So **co-modulation concentrated at |lag| ≤ 50 ms cannot be a human response** of any kind.
- **Modulation rate.**
  - A leak copies his **syllabic** envelope (2–8 Hz). The native r column is already the 4–6 Hz modulation depth.
  - Accommodation moves IPU-level means, slower than 0.5 Hz.
- **Resolution.** The loader's native 100-Hz voice arrays (every voice column, per 10-ms hop) allow the lag to be measured at 10 ms, not at the 100-ms frame.

### 4.3 The criterion V2′ (pre-registered; phase 0a, CPU, dev split, per vendor; engineering thresholds, never chosen by loss)

**Leak signatures.** Measured in **his-only spans**: at least 1 s, her speech label off throughout and within ±0.5 s, both faces present, QC-admitted. Each signature is compared with a **placebo**: his series from a different his-only span of the same vendor, which is the field's shifted-partner negative. Bootstrap intervals are taken over interactions.
- **L1 (syllabic co-modulation at the acoustic lag), per voice column c.**
  - Band-pass both persons' native series of c at 2–8 Hz and take the cross-correlation r_c(ℓ) for ℓ ∈ [−500, 500] ms in 10-ms steps.
  - L1 fires if the peak |r_c| at |ℓ| ≤ 50 ms exceeds the placebo's peak there by the bootstrap interval, **and** it exceeds max |r_c| at 150 ≤ |ℓ| ≤ 500 ms by the bootstrap interval (lag concentration).
- **L2 (pitch identity; f0 only).** The share of his-only hops where her channel is voiced and |f0°(t) − f0•(t − ℓ*)| ≤ 0.5 semitone (ℓ* the L1 peak lag of `energy_db`) exceeds the placebo's share by the bootstrap interval.
  - A leak makes her channel report his pitch.
  - Accommodation never makes her silent channel voiced at his f0, hop by hop.
- **L3 (gate step).** Her column's mean step within ±50 ms of his onsets and offsets, in her-silent spans, exceeds the placebo onsets' step by the bootstrap interval. This catches a suppression gate that carries his speech timing at the floor (CCEQ3 kept negative d̂ for this; L3 is its lag-resolved form).

**Rule.** Column c is removed on vendor v (validity 0 at every frame, both seats, as EQ4's V2) **iff L1, L2 (for f0) or L3 fires.** The level shift d̂ is printed as a diagnostic and never removes a column, as CCEQ3 asked.

**Accommodation, measured beside the rule and read by nothing:**
- **A1–A4** are the Levitan–Hirschberg measures per column and vendor:
  - turn-level synchrony (Pearson r between her first IPU after a floor transfer and his last IPU before it);
  - turn-level proximity (adjacent pairs against 10 random non-adjacent);
  - session convergence (first half against second);
  - session proximity (partner against non-partner of the same vendor).
- They are computed on sole-speaker IPUs only, with IPUs from the per-person released VAD segments (timing numbers only, D154).
- They are printed beside the kept-column table **before and after V1 and V2′**, so the accommodation a removed column carried is visible. That is CCEQ3's "report the removed columns' lagged co-modulation, read by nothing", in the field's terms.

**Two further diagnostics:**
- **VAD under crosstalk:** her live-VAD on-rate in his-only spans against none spans, per vendor. A leak makes the energy VAD fire on his speech.
- **The trained operation's own probe**, `vap.cross_lag_profile` (validation only, read by nothing): the increase in L_VAP on his bins when her channel's inputs are replaced by a same-vendor placebo, per bin. A leak can tell the projection only that he is vocalising **now**, which his own channel already says, so it should show as a gain concentrated in bin 1 with none beyond. Gains in bins 2–4 are timing information about him that her own channel carries (accommodation or response).

### 4.4 What this answers and what it does not
- **Answered.** A column is removed only where its co-modulation with his same column sits where no human vocal response can be: in his-only frames, at under 50 ms, in the syllabic band, or as his pitch or onset timing copied into her channel. Every one of the field's own accommodation measures sits in a disjoint region (her own IPUs, across a floor transfer, at IPU rate). So the rule cannot fire on accommodation as the field measures it, and it removes what it removes for a reason a person cannot produce.
- **Not answered.**
  - **A column carrying both.** It is removed whole (EQ4's reason holds: a per-frame mask would put his speech timing into her exposure). The accommodation it carried is then not seen on that vendor. A1–A4 printed before removal show what is lost. Label: "a removed column may still have carried genuine vocal accommodation, which is then not seen on that vendor".
  - **Overlap frames** stay ambiguous: in "both" frames a leak and her own simultaneous voice cannot be told apart by these measures. They are printed apart.
  - **V1's fit spans** (CCEQ1 EQ4-m1, ER6's item). The per-person speech labels already exclude her labelled vocalisations from V1's spans. Her unlabelled sounds (breaths, laughs Silero misses) can still bias β̂ upward. Since they are not syllable-locked to his at 50 ms, they cannot make V2′ fire.
- **Placement.** V2′ is offered to the **one shared offline stage** (ER5's v10.3 `inputs.debleed = phase0`, decided once for every set, before R's pre-fit). If ER6's 100-ms lag-signature form is adopted instead, this family reads that stage unchanged. **One stage for every family; this file does not run its own.**
- **Live.** Her seat's channels are her own commands, so no leak reaches them. Nothing of V2′ is carried live.

---

## 5. Equal-state comparison with EQ6

**Held equal:**
- the encoder E (the same receptive field of 8 frames and widths), R, the readings cache, the decoder (Π, VIB, D_θ), the targets of L_harness, the validity rule, the iterator, chunking, the harness, the shared δ and the offline input stage;
- the Rule-A cells and the operator-row draws;
- h ∈ ℝ¹²⁸ in both.

**What differs, and is the object of the comparison:**
- a joint fixed-horizon projection of both persons' voice activity with a delayed-outcome fast weight, against a contingency table of learned change events with per-person survival laws;
- L_VAP and L_read against L_time, L_type, L_dist and L_pair.

**Sizes** (per stream; private arithmetic in /tmp/claude-0/ER2/; EQ6's footing of its §9: the code window of 784 is carried by both and left out):

| Cell | Persistent part: J-vp M against EQ6 C | Rest of the carried state | Total | Note |
|---|---|---|---|---|
| **V-E2: memory equal to EQ6 main (∅ on)** | 32 × 50 = **1,600** against 20 × 20 × 4 = **1,600** (0 %) | J-vp: h 128, ring 21 × 85 = 1,785. EQ6: traces 80, held codes 64, ages 2, previous law 66, h 128, buffer ≈ 100, ring 60 (δ = 3) | **3,513 against 2,100 (+67 %)** | the main gate cell |
| **V-E1: memory equal to EQ6 ∅-off** | 36 × 36 = **1,296** against 18 × 18 × 4 = **1,296** (0 %) | J-vp 128 + 21 × 75 = 1,703 | 2,999 against 1,773 (+69 %) | gate cell |
| **V-T: total equal** | 24 × 32 = 768 | 128 + 21 × 59 = 1,239 | **2,135 against 2,100 (+1.7 %)** | gate cell; the fair cell for "what the carried numbers buy" |

- **Parameters:** J-vp ≈ 0.83 M against EQ6 ≈ 1.27 M. An equal-parameter cell widens h to 256 (≈ 0.88 M) and E to 192 hidden (≈ 1.25 M). It is printed, never adopted by itself.
- **The ring is the price of horizon-exact labels.** It is the part EQ6 does not pay. V-T shows whether that price is worth paying at a fixed total.

**Common evaluation (validation and test; read by nothing):**
- the harness's L_pred at 2–30 s;
- **L_VAP for both families.** EQ6 is given a 256-way probe head on its frozen h, at equal head size, trained on validation-disjoint dev and scored on test;
- **NLL_time of his next change** for both families. J-vp gets a hazard probe on its frozen h, which is EQ6's own probe form reversed;
- **the field's zero-shot timing events, defined by timing only:**
  - at mutual silences of at least 200 ms after a sole speaker, whether the same person or the other is next to vocalise (balanced accuracy);
  - during sole speech, whether the floor changes within the next 0.5 s (AUC).

  These are computed from the speech labels on test. The loader's `silence_kind` uses the future and is never an input; no act name is used.

**Predictions** (written before anything is built; evaluation, not mechanism):
1. **J-vp better** on L_VAP and on both timing events at every cell, and on his-target L_pred at 0.2–2 s around floor changes, because only J-vp holds the joint pattern and is trained on it.
2. **EQ6 better** on NLL_time of his face changes, at waiting times beyond 2 s, and after expected changes that did not come (the non-arrival column), none of which J-vp represents.
3. **The memory matters across a life.** J-vp's advantage over its own no-memory corner (M ≡ M₀) grows with the number of interactions lived with the same partner, and after a synthetic day's gap it lies between the life's and M₀'s.
4. **Decisive negative.** If EQ6's frozen h with the probe head matches J-vp's L_VAP and both timing events at V-T, then a projection as state adds nothing over a contingency table of the same carried size. That is printed as such.

**Booked:** V-E2 (J-vp's main gate cell), V-E1, V-T, the probe heads (≈ 0.2), and EQ6's ∅-off and main gate cells (borrowed when EQ6 is in the set).

---

## 6. Implementable directly

### 6.1 Forward pass (`Family.step` under v10.2; 26 lines from `def` to `return`, both included)

```python
def vap_step(inp, sch, st, W, cfg):                                        # -> (StepOut(None, mu, var, aux), st); B rows, both seats; no pair rows
    st = tree_where(inp.reset, W.init_state(), st)                         # a life's birth only: M <- M0 at either pull; h, win, ring <- 0
    M, h, win, ring = st                                                   # M [B,dk,dc] f32; h [B,128]; win [B,2,8,49]; ring: k [B,21,dk], up [B,21,dc], m [B,21], v [B,21,2]
    f, v = inputs.clean(inp.f_raw, inp.face_present)                       # voice inputs cleaned once offline (shared stage, sec. 4); nothing subtracted here
    win = cat([win[:, :, 1:], p3.code_input(f, v, inp.rd, inp.u, cfg)[:, :, None]], 2)   # (1s): both seats through R under strong
    live = (1 - sch.gap)[:, None, None] * inp.pres[..., None]              # zero on gap steps and for an absent seat
    xi = W.E(win) * live                                                   # [B,2,32]
    vread = sigmoid(W.wv(win[:, :, -1])).squeeze(-1) * live[..., 0]        # [B,2]: her reading of each person's voice activity now
    ring = ring.set_flag(lag=1, n=inp.keep_n)                              # moment t-1's own keep flag, served by the harness (keep_lag 'buffer')
    ks, up_s, m_s, ok = ring.oldest()                                      # moment s = t-21: key, U_r pi_s, write weight; ok = no gap in s..t-1
    cls = W.joint_class(ring.v_window() > 0.5)                             # [B]: VAP bins over frames s+1..t-1, both persons -> one of 256
    r = W.Ur[:, cls].T - up_s                                              # [B,dc]: U_r(yhat_s - pi_s)
    M0 = W.M0() if cfg.pull_on(inp.u) else 0.0
    rate = clamp_min(softplus(W.wM(h)), W.rmin(inp.u))                     # reads h_{t-1}; r_min is the floor row's clamp
    m_t = cfg.sing(h, inp.u) * sigmoid(W.weta(h))                          # moment t's write weight from h_{t-1}; its flag joins at t+1
    M_prev = M
    M = M + expm1(-inp.dt * rate)[:, None, None] * (M - M0) + (m_s * ok)[:, None, None] * ks[:, :, None] * r[:, None, :]   # line (2)
    a = exp(-inp.dt[:, None] * softplus(W.Wa(xi.flatten(1))))              # dt = kappa_u(Delta) on a gap step
    h = a * h + (1 - sch.gap)[:, None] * (1 - a) * W.Wh(cat([xi[:, 0], xi[:, 1], xi[:, 0] * xi[:, 1]], -1))
    k = F.normalize(W.Wk(h), dim=-1)
    pi = softmax((W.Upi(h) + einsum('bkc,bk->bc', M_prev, k) @ W.Ur).float(), -1)    # line (1): population head + dyad tilt, M_{t-1}
    up = pi @ W.Ur.T                                                       # [B,dc]
    mu, var = W.read(cat([h, up, einsum('bkc,bk->bc', M, k), seat_onehot(inp)], -1), inp.tau, p3.kappa(inp.kappa, inp.u))   # line (3)
    ring = ring.push(k, up, m_t, vread, gap=sch.gap)                       # a gap step invalidates every pending window that contains it
    aux = dict(pi=pi, vread_logit=W.wv(win[:, :, -1]).squeeze(-1), rd=inp.rd_index, mu01_her=W.mu01_her(h, up), pres=inp.pres)
    return StepOut(None, mu, var, aux), (M, h, win, ring)
```

Notes:
- The rate and moment t's write weight m_t are computed before h is updated, so both read h_{t−1} as line (2) states; `vap.rate_reads_prev` checks it.
- `cd_her = None`, so the acts path refuses this family.

**Score (`Family.score`; training only; reads no frame beyond the chunk):**

```python
def vap_score(self, aux_seq, chunk, carry):                               # projections whose 2-s future closes in this chunk; the previous tail via carry
    pi = cat([carry.pi_tail, aux_seq.pi[:, :-20]], 1)                      # [B, L, 256] aligned with closed windows
    y = joint_class(bins(chunk.speech_both_with_prev_tail) > 0.5)          # recorded speech labels (VAD u words), both persons
    msk = window_present(aux_seq.pres) * window_no_gap(chunk.gap)
    L_VAP = -(log(pi.gather(-1, y[..., None]).squeeze(-1)) * msk).sum() / msk.sum()
    L_read = bce_with_logits(aux_seq.vread_logit, chunk.speech_both, mask=aux_seq.pres)
    return {'L_VAP': L_VAP, 'L_read': L_read}
```

### 6.2 The chunk step: a block scan of length H + 1 (training only)
- **The dependence structure.** The write at t uses π_s, k_s, m_s and n_s with s = t − 21. π_s needs M_{s−1} and n_s needs aux_s, both with index ≤ t − 21.
- **So within a block of 21 frames** every write is known once the previous block is done, and M is a linear recurrence over the block: a decay plus known outer products, scannable. The block's projections then need M_{t−1} inside the block, and are batched after the scan.
- **h is a linear recurrence over the whole chunk**, since a reads only inputs. It is scanned once.
- **`run_chunk` = for each block:**
  1. form the block's writes from the ring;
  2. scan M;
  3. batch π, k and the read over the block.

  That is 29 block launches per 600-frame chunk in place of 600 frame launches.
- `slot.conform.chunk_vs_step` checks `run_chunk` against the per-frame loop above to 10⁻⁵ relative at L = 600, with an fp64 loop beside it.
- The keep flag's inputs (aux_s) close one block before they are needed, so the family path's flag needs no change (`slot.conform.keep_flag_family`).

### 6.3 Training
- **Run order:**
  1. phase 0a (shared: R's pre-fit, `qc.dead_time` with M2 leading and the QC clock-lag input null as filed, the one offline input stage with V2′ if adopted, the readings cache);
  2. phase 0b (the `vap` group);
  3. the gate (20 % runs);
  4. freeze 2;
  5. main.
- **Recipe:**
  - AdamW at v9's settings, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0;
  - E's body in bf16; logits, softmax, M, the decoder and the read in fp32; TF32 off for the M scan;
  - B = 64, L = 600, state carried and detached, a single-interaction curriculum for the first 15 %, one epoch, and the K4 phase in the last 20 %;
  - operator rows drawn as the harness draws them.
- **Phase 0b tests** (code tests on synthetic tensors, not experiments):
  - `vap.write_is_ce_step`: the write equals −m_s times the autograd gradient of −log π_s(ŷ_s) with respect to M, to fp32 tolerance;
  - `vap.horizon_exact`: no write pairs a projection with an outcome frame outside its bins; no window spans a gap;
  - `vap.block_scan`;
  - `vap.R_isolated`; `vap.rate_reads_prev`;
  - `vap.no_turn_fields`: no function reachable from `step` or `score` reads `turns`;
  - `p3.her_state[vap]`; `p3.debleed_offline` (inherited);
  - `keep.flag_family`; `slot.conform.*` (signature, chunk_vs_step, aux_fields, routes, `act_reader_formed_with` with lineage);
  - `mem.reserved`; `perf.card_timing`.

### 6.4 Arms, corners, baselines, decision rules
- **Rule-A arms** (engineering; at gate scale on held-out L_pred; cells over every operator-row draw, never pooled; K4 flip check applied): λ_V ∈ {0.3, 1, 3}; lr.
- **Reported only:**
  - `vap.skip_dead` (bins start at t + δ);
  - `head = independent` (VAP's eight independent Bernoulli bins in place of the joint 256);
  - d_c ∈ {32, 50, 64} at fixed d_k;
  - the equal-parameter cell.
- **Never by loss:** H and the bins (the field's grid), λ_r, the V2′ thresholds, δ, r_min, ς.
- **Corners that test the mechanism** (each must be beaten or priced):
  - **no memory** (M ≡ M₀, η ≡ 0): the VAP-head-on-a-recurrence corner, the decisive one;
  - **no tilt at birth** (M₀ ≡ 0);
  - **no product term** (ξ°⊙ξ• removed);
  - **undelayed write**: the write uses the reading of frame t as a one-bin outcome. It is a diagnostic, never adopted, and measures what the horizon-exact delay buys.
- **Baselines:**
  - the harness's GRU, Mamba-2 and GDN at ≈ 1 M, each with the same 256-way head;
  - **a VAP-style causal transformer** on the same inputs with a 20-s context (the field's model at equal parameters);
  - **EQ6 at equal state** (§5);
  - EK3's events line where the set holds it.
- **Decision rules** (fixed before training). J-vp earns a wave slot if all three hold:
  - its 2–30-s L_pred is within one seed SD of the best ≈ 1 M baseline;
  - its L_VAP beats the no-memory corner and the VAP-style transformer by more than the seed spread on lives of at least 4 interactions with one partner;
  - §5's decisive negative does not hold at V-T.

  Otherwise it is a reported diagnostic family. **No operator row is chosen by loss.**
- **Ablation predictions** (Principle 5; written before anything is built):
  1. **Memory:** with M frozen at M₀, L_VAP on the later interactions of a life rises toward the first interaction's level, and the per-partner calibration curve of floor changes flattens.
  2. **Horizon:** the undelayed-write diagnostic lowers bin-1 cross-entropy and raises bins 3–4.
  3. **Joint head:** `head = independent` loses most on overlap and mutual-silence outcomes.
  4. **Product term:** removing it raises L_VAP most at frames of overlap.
  5. **Across gaps:** under the clocked rate, the tilt after a day's gap lies between the life's and M₀'s; with the floor at none and the pull off it goes toward the population head's projection.

---

## 7. Shapes, parameters, cost, memory and price

### 7.1 Parameters (main, `strong`; R not counted; arithmetic in /tmp/claude-0/ER2/)

| Item | Count |
|---|---|
| E (reading type, EQ6's) + seat offset | 54,432 + 64 |
| W_h (96 → 128), W_a (64 → 128) | 12,416 + 8,320 |
| W_k (128 → 32) | 4,128 |
| U_π (128 → 256) | 33,024 |
| U_r (50 × 256, tied) | 12,800 |
| w_η, w_M, w_v (+ biases) | 129 + 129 + 50 |
| M₀ | 1,600 |
| Π, VIB, D_θ, B(τ) (harness) | ≈ 0.7 M |
| **Total learned** | **≈ 0.83 M** (EQ6 main ≈ 1.27 M) |

### 7.2 State, cost per frame, memory
- **State per stream:** M 1,600, h 128, ring 1,785 and the code window 784, ≈ 17 KB in fp32. V-T: ≈ 12 KB.
- **Cost per frame, live, B = 1:** R ≤ 0.3 M (shared); E on both seats ≈ 0.11 M; the recurrence ≈ 21 k; the head 33 k; the tilt read 14 k; the write 14 k; D_θ 1–2 M. **Total ≈ 1.5–2.5 M**, inside the 10-Hz Mac budget with a large margin.
- **Training memory** (B = 64, L = 600; from shapes; `mem.reserved` measures):
  - E windows ≈ 0.2 GB;
  - logits and softmax ≈ 0.12 GB with the backward;
  - M at block boundaries ≈ 0.01 GB (recomputed inside blocks);
  - h ≈ 0.02 GB;
  - the decoder as v9's.

  Peak ≈ 5–8 GiB allocated, ≈ 6–9 GiB reserved: **≥ 12 GiB headroom** on the 24-GB card with a display.

### 7.3 GPU-hours (arithmetic, not measured; κ̂ from phase 0a replaces every home figure)
- **One full run: 2.9 data-centre (A100-80G-class) GPU-h, range 2.2–4.2.** The basis is EQ6's 3.36: the same encoder and decoder dominate, there are no pair rows (−5 %), the M path is block-scanned (29 launches per chunk), and the 256-way head and the probe add about 3 %. The launch-bound share is lower than EQ6's.
- **Gate:** 10 cells at 20 % (0.58 each): main (= V-E2); λ_V at 0.3 and 3; no memory; `head = independent`; V-T; V-E1; equal parameters; `vap.skip_dead`; no product term. Total 5.8.

| Block | Data-centre GPU-h, central |
|---|---|
| phase 0a additions (V2′ and A1–A4 on CPU over dev; booked with the shared stage) | ≈ 0 GPU (0.1–0.3 data-centre-equivalent of CPU, as EQ4's phase 0a) |
| phase 0b `vap` group | 0.30 |
| gate, 10 cells | 5.80 |
| EQ6 at equal state (tc main and ∅-off gate cells; borrowed if EQ6 is in the set) | 1.36 |
| probe heads (both families) | 0.20 |
| main, 1 seed | 2.90 |
| **lean (incl. 0b)** | **10.56 (8.0–15.3)** |
| lean net of 0b | 10.26 |
| **lean with EQ6 in the same set** | **8.90** |
| full set adds: a second seed, the long run (2×), the two strongest corners as full runs, four gate cells for d_c | + ≈ 22.6 (full ≈ 33.2) |

- **κ per card on CCEQ2's one footing** (EQ1's type priors × this block's time shares: latency-bound L 0.4, tensor T 0.4 (E and D_θ in bf16), decode D 0.2): **1.16 on a 4090 and 1.68 on a 3090.**
- **The lean on the home card:** 4090 ≈ 12.2 h (0.51 days); 3090 ≈ 17.7 h (0.74 days). At the record's κ 1.3 / 1.6 / 2.0 it is 13.7 / 16.9 / 21.1 h, i.e. 0.57 / 0.70 / 0.88 days.

**Inside the EQ critics' sets** (prices only; none ranked; the final set is the operator's; adding J-vp net of 0b, with EQ6's cells borrowed where EQ6 is in the set):

| Set (not a ranking) | Data-centre central | Home days at κ 1.3 / 1.6 / 2.0 |
|---|---|---|
| CCEQ3's set (anchor + EN2 + EQ6 + g3 + cache) + J-vp | 196.16 | 10.63 / 13.08 / 16.35 |
| CCEQ2 K2 (anchor + EN2 + EQ6 + cache) + J-vp | 192.30 | 10.42 / 12.82 / 16.02 |
| CCEQ1 P2 (anchor + EN2 + EQ2 + EQ6 + cache) + J-vp | 226.20 | 12.25 / 15.08 / 18.85 |
| for scale: anchor + EN2 + cache + J-vp (its own EQ6 cells) | 178.66 | 9.68 / 11.91 / 14.89 |

---

## 8. Hosting: the interface this file needs (v10.2 as filed; v10.3 is ER5's)

| Item | What `vap` needs | What it gives |
|---|---|---|
| signature | `StepOut(None, mu, var, aux)`; `cd_her = None`, refused by the acts path | `keep_lag = 'buffer'` (a late writer at 2.1 s, as EP2's "late writer" alias); `needs_reading = True` under `strong` or `complete` |
| chunk step | `run_chunk` with block length H + 1 = 21 (§6.2) | `slot.conform.chunk_vs_step` |
| keep flag | the family path's flag, served as `inp.keep_n` at t + 1 for moment t | aux: `mu01_her`, `rd`, `pres` |
| negatives / pair rows | none (`negatives = 'none'`, `pair_rows = 0`) | no L_pair. The harness's mismatched-partner contrast is the only contrast |
| carry | `carry_out` holds the last 20 projections (B × 20 × 256 fp32 ≈ 1.3 MB) | scored in the next chunk |
| shared phase 0a | `qc.dead_time` (printed beside bin 1; enters no line); the one offline input stage (V1, V2 or V2′, kept-column table), before R's pre-fit | V2′ and A1–A4 offered to that stage (§4) |
| running normalisers | none | — |
| κ types | latency 0.4, tensor 0.4, decode 0.2 | `kappa_shares` |
| guard | item 9's form (a) (not formed with her source: no act reader exists); `guard.act_reader_formed_with` with lineage | lineage: no act head on any `vap` checkpoint |
| routes | prefix VP- | VP1–VP6 (§10) |
| price | O8 block | lean 10.56 (8.90 with EQ6 in the set); κ 1.16 / 1.68 |
| count cell [P-ER2] | — | 361 / 381 / 464 |

---

## 9. The EQ critics' objections that bear on this family, with the repair and where it sits

ER2 deepens no EQ file, so no parent's objections are owed. The cross-cutting EQ objections that any new family hosted on v10.2 meets are answered here.

| EQ objection (critic) | What it would mean here | Repair | Where it sits |
|---|---|---|---|
| EQ6-m2: the null needs the write weight fixed given the past; m read her own surprise one frame late (CCEQ1) | a write weight that read the outcome it writes would bias the step | **By construction:** m_s reads h_{s−1}, ς_s and moment s's own flag n_s, all fixed before moment s's window opens. The outcome ŷ_s is never an input to m_s | line (2), m_s; `vap.horizon_exact` |
| one offline debleed for every family, decided once, before R's pre-fit (all three) | this family must not clean at step time | reads the one shared stage; nothing is subtracted in `step`; V2′ is offered to the stage, not run here | §4.4; §6.1 line 4; §8 |
| V2 cannot tell a leak from accommodation (CCEQ3) | the question of this slot | V2′ by the field's measures (VA partition, 10-ms lag, syllabic band, pitch identity, gate step) with a placebo; A1–A4 printed beside | §4.3 |
| V2's level test fires on the clipped energy column (CCEQ1 EQ4-m2) | a level criterion is fragile after subtraction | d̂ is a printed diagnostic only; V2′'s criteria are co-modulation and step shapes against a placebo passed through the same V1 | §4.3 |
| the QC clock-lag field does not exist (all three) | δ cannot come from QC | δ from M2 or the fallback 3, as shared; it enters no line and is printed beside bin 1 | §3; §8 |
| item 9's guard forms (CCEQ1, CCEQ2, CCEQ3) | which guard this family meets | form (a), trivially: no act reader, `cd_her = None`, lineage | §8; §10 |
| static shapes for extra rows (CCEQ2 EQ6-T2) | none: no pair rows | — | §8 |
| chunk constants only in `after_backward` (CCEQ2) | none: no running normalisers | — | §8 |
| κ on one footing (CCEQ2) | price on EQ1's priors × owner shares | 1.16 / 1.68 printed | §7.3 |
| "self_nonarrival" and expected-but-absent mass (CCEQ3 on EQ6) | her projected-but-absent voice activity is written as a negative residual | label in §10's `omission.stings` row: hers is her own non-arrival, outside the switch, written by construction | §10 |
| the cut order never selects a set (CCEQ3) | — | the sets in §7.3 are prices, none ranked | §7.3 |

---

## 10. The standing checklist and the settings rows (no switch decided; no default labelled chosen)

**G1–G5, H1–H3**
- **G1 at "off":**
  - m_s, the rate and the key read h before moment s's content;
  - π_s is formed before its window;
  - the outcome enters only the written content.
- **G2–G4:** keep criteria per `p3_form`, never pooled.
- **G5 line:** "a moment's write is m_s‖k_s‖‖U_r(ŷ_s − π_s)‖ ≤ m_max·‖U_r‖₂·√2 at every level. The outcome is a joint binary pattern, so nothing is written more because it was large. A moment is written more only if it departed from her projection (surprise, not size), and a moment that went as projected writes nothing. Every moment fades at the same learned rate."
- **H1:** m sees the present only through n and h_{s−1}. **H2:** the floor's levels span the gap law. **H3:** the hold of individual moments is not representable.

| Switch or row | Place in J-vp | Levels (none chosen, none default) |
|---|---|---|
| **Principle 3** | `p3_form`: `strong` live with D19 in EN2's form; `complete` booked beside it ("equal for the state; changes his target space"), labelled broader; `weak` | as the record |
| **K4, its readings, shares** | his writing codes, his VA reading in ŷ_s, and his exposure come from the write copy (k4mask before R); his targets (L_VAP's his bins, L_read his seat, L_harness) from full features and labels. The word clause enters only through the speech label of his targets, at factor 1 | shares (0.4, 0.2, 0.4); word clause at 1; (iii)'s two labelled forms |
| K4b; K9/Q36; `send_snippets`; habit exponents | no place | — |
| **the singular evening, `keep_singular`** | ς_s multiplies the write; `off` and `learned` are representable. Whether the `dilute` levels are separable from `off` here is logged (`vap.sing_reach`) and labelled unchecked until the gate. `keep_singular`, `keep.decay` and `keep_vs_floor` are not representable | the record's levels |
| the keep criterion | v10's `keep_stat` through n_s; D19 an evaluation | as the record |
| **`omission.stings`** | **written by construction (not separable).** His projected voice activity that does not come enters M as a negative residual on the classes that held it. No timed mark, no row. **Her own projected-but-absent voice activity is written the same way: her own non-arrival, outside the switch.** Results are never pooled with O3's or O7's rows | — (no row on this family) |
| **`own.time`: absence clock** | κ_u(Δ) reaches h's decay and M's decay on gap steps; stopped ⇒ no gap step ⇒ held | {raw; warped; stopped} |
| **`own.time`: absence flow** | only fades, by construction; "moves" not representable (raises) | {moves; only fades} |
| `gap_grad` | no place | — |
| **`ache.ages`** | **no place** (no deficit exists) | — |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | a drain returns M to **M₀ whatever the pull**. h and the ring are the present stream's state and are not drained (labelled). `drain_scope = his part` is **not representable** (the tilt is joint over both persons; raises). `partner_maps` is drawn only if `iter.partner_changes` > 0 | the record's rows |
| **erasing or overlaying** | erase only: the write corrects toward the closed outcome (old content along the same key is overwritten) and fades by decay; overlay not representable | — |
| `cause_birth`; `write_depth` | no place | — |
| **`permanence_floor`** | r_min clamps M's rate; the floor sets a rate, and where content fades to is the pull's | {none; 1/week; 1/day; 1/hour} |
| **the prior pull on means** | M̄₀ ∈ {M₀; 0}; **birth at M₀ at either pull**; every (pull, floor) cell definable; (pull off, floor > 0) fades toward M = 0, **the population head's projection**. Label: "not 'holding nothing': the population's timing". "Pull off" is not "no prior" | the joint row's cells |
| **ϑ_N** | no site (no acts, no body variables) | — |
| **`seek.forecast`** | no act path; routes VP1–VP6 guarded; the direct effect is not computed | — |

**No place in J-vp** (the record's no-place list; none mapped onto a setting): `hostile.binds`, `bond.any`, `detach`, `letgo.operator` (and `letgo.floor`), L25, L27, `protest.valued`, `disclose.valued`, `attn.feeds`, K4b, K9/Q36, `send_snippets`, the habit exponents, guests' templates, `ache.ages`, and v13 B.10's further no-place rows.

**Not switches** (labelled so):
- δ and V2′'s outcome are measurements;
- H, the bins, λ_r and the V2′ thresholds are engineering or the field's grid;
- `head`, `vap.skip_dead` and d_c are reported arms.

**`seek.forecast` routes** (each labelled "encodes no act path; broader than `seek.forecast = off`; not the record's direct-effect form; a guard, not a decision"). Guards: `guard.vap_no_act`; `cd_her = None`; `guard.act_reader_formed_with` with checkpoint lineage (no act head on any `vap` checkpoint).

| Route | What it is |
|---|---|
| VP1 | π's her bins: a forecast of her own voice activity |
| VP2 | π's his bins after a counterfactual change of her inputs |
| VP3 | the dyad tilt Mᵀk in the read |
| VP4 | `vap.cross_lag_profile` (validation only) |
| VP5 | the her → him share of L_VAP gains in §5's evaluation: a proxy only. It may be shown to the operator beside `seek.forecast` as context, and never reaches Claude, an act head, a row, a loss or a default |
| VP6 | the phase-0a measures V2′ and A1–A4 (read by nothing) |

**Labels (context only):**
- **Predictive, not causal:** beside every her → him quantity.
- The projection holds the engine's own estimate of turn timing, which S5's measures may also look at. S5 is judged by the accepted instrument, never by this estimate.

---

## 11. Comparison with existing operations

| Operation | What J-vp does that it cannot | What it does that J-vp cannot |
|---|---|---|
| **Attention** (softmax(QKᵀ/√d)V) | a calibrated joint distribution over both persons' future voice activity as state, with a partner memory written only by closed outcomes, at constant cost per frame and across absences | direct recall of any past moment; content-addressed retrieval over an unbounded context |
| **SSMs (S4, Mamba)** | h is one, an input-gated diagonal SSM; J-vp adds a second-order memory written by the projection's own error at the horizon, and a joint discrete head | long first-order linear memory of content at many scales |
| **Linear attention, fast weights, DeltaNet / GDN, TTT, Titans** (from memory) | the write is a delta-type rule, but its error is a **softmax error in a learned class space of joint futures, available only H + 1 frames later**, and its prediction comes from the whole head (population plus tilt), not from the memory's own value read. This is test-time training of the head's tilt by the field's own loss with exact label delay | associative storage of arbitrary values; immediate self-supervised writes every frame |
| **LSTM, GRU** | an exact long-gap step (clocked decay of both h and M); partner persistence separated from the fast summary | free nonlinear per-frame content |
| **NTM, DNC** | M is a fixed-size key-by-class memory with a learned birth point and clocked fading | external addressable memory with allocation |
| **Predictive state representations; observable operator models** (Littman, Sutton and Singh 2002; Jaeger 2000; from memory) | π_t is a predictive state over a fixed set of 256 tests (joint future VA patterns at fixed horizons); J-vp learns it end to end and adapts the tests' probabilities to one partner | a model-based update with linear operators and identifiability results |
| **VAP and successors; Skantze 2017** | persistence across turns and absences; a test-time partner memory; reading both channels through her own body map | raw-audio encoders (CPC) at 50 Hz; attention over 20 s of context |
| **Full-duplex dialogue models** (dGSLM, Moshi; from memory) | a small state with an explicit timing component, not tied to generating speech | generation of both channels' speech |
| **EQ6 (J-tc)** | joint bin patterns (overlap and mutual silence as outcomes); horizon-exact delayed writes | when beyond 2 s; any modality's learned changes; non-arrival as a timed mark; Watson's two indices; per-person clocks |
| **EK3 / EO3 (events, point process)** | the field's joint discrete objective; a partner memory | continuous-time compensators; learned change marks |

**Special cases** (exact by flags):
- η ≡ 0 and M₀ ≡ 0: a VAP head on an input-gated linear recurrence (the field's model class in recurrent form).
- d_c = 256 with U_r = I: the tilt is a full key-by-class matrix and the write is the plain CE gradient on it.
- `head = independent`: VAP's independent-bin objective.

Neither EQ6 nor EK3 is a special case of J-vp, nor J-vp of either.

**Original here.** In the record, J-vp is the first state that holds a joint projection of both persons' voice activity. It is also the first whose write is the projection loss's own gradient step, taken when the projected future has closed. The field has no persistent partner state.

---

## 12. Ingredients (cited to the X-files) and what was left out

| Ingredient | Source | Where |
|---|---|---|
| predicting both people's next features | X3 D1; X2 I32 | L_harness; L_VAP is a discrete, joint instance for voice activity |
| contrast against a mismatched partner | X3 D2; X2 I31 | the harness's term; §4's placebo |
| reading him through her own generator | X3 A9; X2 I2 | (1s); the shared reader w_v |
| one law for both people, indexed by role | X3 A8 | one E, one head, one reader; seat offset |
| population slow weights plus a per-person fast state | X2 I5; X3 D4 | U_π (population) and M (per dyad) |
| write by innovation | X3 B1 | U_r(ŷ − π) |
| event-gated retroactive write (a delta-rule fast weight) | X2 I9 | line (2), delayed to the horizon |
| elapsed-time step; a gap is one step | X3 B7 | Δt_t, κ_u |
| presence as a point of the domain | X3 B8 | ξ = 0 for absent seats; masked windows |
| learned forgetting hazards | X3 B5 | a^M with r_min |
| births at the population point | X3 B13 | M ← M₀ |
| hazard read for timing | X3 C3 | the projection is its discrete, joint, fixed-horizon form |
| the dead time and the offline input stage | EQ4 §2–§3; EQ6 §4; CCEQ3 §3.4 | §3, §4 |
| the field | VAP (arXiv 2205.09812); Skantze 2017; research/levinson-torreira-2015-turn-taking-timing.md; research/stivers-2009-turn-taking-universals.md; research/levitan-2011-2012-acoustic-prosodic-entrainment.md; Marslen-Wilson 1973 (from memory) | lines (1)–(2); §4 |

**Left out, deliberately:**
- every named turn-taking category (backchannel, interruption, question, yield) and the loader's `turns` fields;
- the field's raw-audio encoders and the Mimi codes (her body map is the reader);
- attention over a long context (the memory carries persistence instead);
- sub-frame (10-ms) inputs in the state (they would be raw channels of his under `strong`; used only offline in §4);
- an L_pair term;
- any act head, value or reward;
- body variables;
- a law for waits beyond the horizon (EQ6's);
- every named paradigm.

## 13. What could reach Claude

Nothing. No projection, tilt, memory entry, reading, measure, coefficient or score produces text or enters a prompt. **No fixed text for Claude is proposed.**

## 14. Left open (recorded, nothing decided)

- **The bins.** VAP's four bins and 256 states are written from memory of the paper. They are to be checked against arXiv 2205.09812 before the run, and the grid is the field's either way.
- **The ring's cost.** At equal memory the carried state is +67 % over EQ6's. V-T tests whether that is worth it at an equal total.
- **V2′'s adoption.** It is offered to the one shared stage. Which form (ER6's 100-ms lag signature, this 10-ms field form, or both in conjunction) is decided once for every set by the harness owner, never per family.
- **Overlap frames** stay ambiguous between a leak and her simultaneous voice.
- **Whether `dilute` is separable from `off` on this write** is logged at the gate, labelled unchecked until then.
- **Live input parity.** The input is the energy VAD inside the voice group (data spec M5). The live energy VAD on the Mac's echo-cancelled audio may differ (M4), which the operator's parity check covers.
- **Joins.** A J-tc + projection join (EQ6's line (3) with J-vp's head read from h and L_VAP added) is plausible in three lines and is not written here.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
