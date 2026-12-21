# EC6: the certainty-weighted map

Designer EC6, round EC, 2026-12-21. **New field: adaptive filtering and continual-learning consolidation.** Slot: per-association certainty, carried as state, decides how much a surprise writes and how long what it wrote lasts. This is a third answer beside "size decides" (EB1/EB3's yield) and "replay decides" (EB4). Three lines: map, certainty, read. The read's spread comes from the state.

No training, data or simulation was run. Five private algebra checks on random numbers are in /tmp/claude-0/EC6/chk.py (§4 lists them). They are not evidence.

---

## The three equations

Seats r ∈ {∘ her, • him}; frame t with elapsed step Δt_t; map rows p = 1..P (futures; see "The objects"); slots j = 1..K. For every row p:

$$
\textbf{(1) map}\qquad M_{t,p} \;=\; \bar M_{t,p} \;+\; \bar\Sigma_{t,p}\odot\Big[\mathbf K_{t,p}^{\top}\,\Pi_{t,p}\big(I_2+\mathbf K_{t,p}\,\mathrm{diag}(\bar\Sigma_{t,p})\,\mathbf K_{t,p}^{\top}\,\Pi_{t,p}\big)^{-1}\big(\mathbf y_{t,p}-\mathbf K_{t,p}\bar M_{t,p}\big)\Big],\quad \bar\Lambda_t=\rho_t\odot\Lambda_{t-1}+(1-\rho_t)\odot\Lambda_0,\ \ \bar M_t=W_0+\tfrac{\rho_t\odot\Lambda_{t-1}}{\bar\Lambda_t}\odot(M_{t-1}-W_0)
$$

$$
\textbf{(2) certainty}\qquad \Lambda_t \;=\; \bar\Lambda_t \;+\; \textstyle\sum_{r}\ \mathrm{diag}(\pi^r_t)\,\big(K^r_t\odot K^r_t\big)
$$

$$
\textbf{(3) read}\qquad \mu^r_t=M_t\,k^r_t,\qquad \sigma^{2\,r}_t=\Lambda_t^{\odot-1}\big(k^r_t\odot k^r_t\big)+v^r_t
$$

**The objects.**
- **M_t ∈ ℝ^{P×K}** is the map (the mean of each association). **Λ_t ∈ ℝ^{P×K}_{>0}** is its certainty: one precision per association (row p, slot j). Σ̄ = Λ̄^{⊙−1} is the elementwise reciprocal. W₀ ∈ ℝ^{P×K} (the population map) and Λ₀ ∈ ℝ^{P×K}_{>0} (the population's certainty about it) are trained parameters.
- **Rows are futures (EB3's layout, a configuration `reach`).** P = 2 · n_H · F: F = 65 live-parity channels of one person (52 `face_bs`, 3 `head_deg`, 9 `voice` including `vad_live`, and log(1 + `stt_word_emits`) as the live speech row), in seat order (self, then other), averaged over one of n_H = 7 horizon bins (0–0.1, 0.1–0.5, 0.5–1, 1–2, 2–5, 5–15, 15–60 s). Default P = 910. With n_H = 1 (bin 0–0.1 s), the rows are the next frame, EB1's layout.
- **Keys lie on the simplex with exact zeros:** k^r_t = sparsemax(W_k c^r_t + b_k), q^r_t = sparsemax(W_q c^r_t + G_need d_t). A column is a slot of lived context.
- **K^r_t ∈ [0,1]^{P×K} holds each row's own key** (EB3's delayed key). Row p of K^r_t is k^r_{t−b(p)}: the key of the moment whose bin, the one row p belongs to, has just closed. 𝐊_{t,p} = [K^∘_{t,p}; K^•_{t,p}] ∈ ℝ^{2×K} stacks the two seats' keys for row p.
- **y_{t,p} = (Y^∘_{t,p}, Y^•_{t,p})** is what actually followed, read from the harness's lived-value table (EB6 v2, H3): the presence-weighted bin mean, seat-ordered, of live-parity channels only. It is cut at the end of an interaction.
- **π^r_t ∈ ℝ^P_{≥0} is the evidence each seat's observation carries for each row:** π^r_t = s^r_p · m^r_{t,p} / ω^r_{t,p}. Here m is the bin's presence share (0 on a gap step), s^r_p the operator's write factor on that row (`self_write`, `k4_write`), and ω^r_t > 0 a learned observation-noise variance (a head of the present context). Π_{t,p} = diag(π^∘_{t,p}, π^•_{t,p}).
- **ρ_t ∈ (0,1)^{P×K}** is the learned forgetting factor, in elapsed time: ρ_t = exp(−Δt_t · softplus(a^{row}_{t−1} ⊕ a^{slot}_{t−1} + b_ρ)), decided at the previous frame. a^{row} has one value per row group (person × bin, 14) plus a static per-row bias; a^{slot} has one value per slot.
- **v^r_t ∈ ℝ^P_{>0}** is the irreducible spread of a forecast (a read-noise head). The state part of the spread is Λ_t^{⊙−1}(k ⊙ k).

**Standard primitives used:** elementwise products and reciprocals, matrix products, a 2 × 2 linear solve per row (closed form), sparsemax, softplus, exp, LayerNorm, one stated MLP, a ring buffer of key logits. Nothing else.

**Honest count.**
- **Three display lines and three assignments:** M_t, Λ_t, and the read (μ, σ²).
- Line (1) carries two named sub-expressions after a comma, Λ̄_t and M̄_t: the forgetting step of the same filter. Neither assigns state. Λ̄_t is reused in line (2), as EB3's U_t was reused in its line (2). Written out, line (1) is one line with Λ̄ and M̄ substituted in place.
- The bracket in line (1) is the exact posterior-mean step of two simultaneous observations under a diagonal prior. It is one Kalman update, not a second equation. Line (2) is the diagonal of the exact posterior precision.
- **Against the shortest EB design covering the same ground** (EB3, and EB1 as its one-bin case):
  - Line (1) is about as long as EB3's line (1). The 2 × 2 solve replaces β, the seat softmax and the presence product.
  - Line (2) is shorter than EB3's yield: no clip and no leak.
  - Line (3) is shorter: no decoder inside it.
  - The where-list is shorter: τ (two factors), ζ, β and the seat softmax are gone; ω, ρ (now per slot as well) and Λ₀ are added.
  - So EC6 is **not longer than EB3**, and is about EB1's length.

**What each line says, in one sentence each.**
- **(1) map.** Every row of the map is a Kalman filter on its K weights with a diagonal prior. First the map forgets toward the population: certainty relaxes toward Λ₀, and the mean relaxes toward W₀ in proportion to how little certainty it had. Then both seats' lived futures correct it at the moments whose bins just closed, each association moving by its own uncertainty.
- **(2) certainty.** Each association gains certainty by the evidence that touched it (its key weight squared, times the learned evidence π) and loses it only by forgetting.
- **(3) read.** The forecast of every row at the present key, and its spread: how uncertain the touched associations are, plus irreducible noise.

**The answer to "what decides".**
- **How much a surprise writes** into association (p, j): Σ̄_{pj}K_{pj} relative to the row's innovation variance. An association that has been confirmed often takes little from one surprise. One that is new, or has gone uncertain, takes most of it.
- **How long it lasts:** set by the same certainty. With Λ(0) = c · Λ₀ and no further evidence, the deviation from W₀ decays as
  - δ(t)/δ(0) = c e^{−at} / (1 + (c − 1) e^{−at}), where a is the learned forgetting rate (checked, §4).
  - It holds near 1 for about (1/a) ln c and then decays at rate a. **Lifetime grows with the logarithm of accumulated certainty.** An association that holds only population certainty (c = 1) decays at rate a from the start.
- **Which moments count as evidence, and how much:** the learned ω (from the present context, which sees the normalised innovation). It can come to depend on a surprise's size, on the other person's channels, or on anything else in the context. Nothing names any of these.

---

## 0. Why this third answer, and what it is not

| Operation | How much a surprise writes | How long it lasts |
|---|---|---|
| Gated DeltaNet (inside EB1/EB3) | β from the present input, the same for every association the key touches | decay from the present input (time decides) |
| EB1/EB3 yield | β from the present input; the split by the write's size per entry | elastic part fast, the excess beyond τ slow, plus a leak (size decides) |
| EB4 | the map changes only by replay | what is replayed (replay decides) |
| EB5 | a gain head; a Student-t weight on the surprise | retention head (time decides) |
| **EC6** | **Kalman gain per association: the association's own uncertainty, against the learned evidence of the observation** | **certainty decides: lifetime ≈ (1/a) ln(Λ/Λ₀), repeated confirmation lengthens it** |

What EC6 is not:
- **Not a size rule.** A single large surprise in a well-confirmed association moves it by a small fraction, whatever its size, unless the learned ω gives that moment large evidence. The ω head can learn to depend on size, so a size rule is among the things it can learn, but its form is not fixed.
- **Not replay.** Nothing is re-presented. What a replay would do (raise an association's certainty after the fact) is not available here.
- **Not a full covariance.** A row's K × K covariance would cost 910 · 128² ≈ 15 M numbers per stream. The diagonal costs P × K, the same as EB3's elastic part.

---

## 1. Shapes, parameters, state, cost

### Inputs per frame (live-parity only; harness v2)

Per person and frame (EB6 §2.1, which this design uses unchanged): face 52, face presence, head 6, voice 9 (including `vad_live`), voice mask bits, Mimi codes (8 codebooks), `stt_word_emits`, live text 64, new-text bit. These go through EB6's shared per-person encoder E_in (128 per person, outside the core budget).

**Core encoder input x^r_t (482 numbers), in seat order:**
- the two people's E_in codes (2 × 128);
- EB6's known inputs κ_t (14). EB6 as amended keeps `vad_live` of both people plus a learned causal convolution over it (CCEB3 G4). The coded live one-hots are an evaluation arm only.
- **the normalised innovation of bin 0** for this seat (130): (Y − K M̄)/√(innovation variance) on the next-frame rows of both people. This is the Kalman filter's own surprise in units of its own uncertainty. It is already computed by line (1), so it adds no equation.
- the map's prior forecast at the last key, P_m(LN(M̄_t k^r_{t−1})) (910 → 64);
- the mean log state spread of each of the 14 row groups at the last key (14);
- four scalars: role bit, `self_write` s, `k4_write` κ₄, log Δt.

**Never input:** offline `speech`, `word_onsets`, released VAD, `who`, `floor`, `silence_kind`, `bc_a`, `bc_b`. Offline streams are loss targets only (harness v2).

**Write targets** y and presence m come from the lived-value table (H3), live-parity channels only (CCEB2 G1, CCEB3 G5). The offline `speech` and `word_onsets` stay in the loss.

### Parameters (default P = 910, K = 128, C = 512; counted privately)

| Parameter | Shape | Count |
|---|---|---|
| W₀, the population map (innate and temperamental prior) | 910 × 128 | 116,480 |
| log Λ₀, the population certainty, factorised row ⊕ slot | 910 + 128 | 1,038 |
| static per-row biases b_ρ, b_ω, b_v | 3 × 910 | 2,730 |
| LayerNorm on x | 2 × 482 | 964 |
| MLP_θ: 482 → 512 GELU → 512 | | 509,952 |
| P_m (prior-forecast summary) | 910 × 64 + 64 | 58,304 |
| heads H: k̃ 128, q̃ 128, a^{slot} 128, a^{row} 14, a_ω 14, a_v 14 | 512 × 426 + 426 | 218,538 |
| G_need (configuration; zero and frozen on Seamless) | n_d × 128 | 0 trained |
| **Core total** | | **≈ 0.91 M** (EB6 core budget 1.0 M ± 10 %) |

A smaller arm (K = 64, C = 256) has about 0.37 M parameters, at EB3's size.

### State per stream

| Item | Shape | Numbers |
|---|---|---|
| M, the map | 910 × 128 | 116,480 |
| Λ, its certainty | 910 × 128 | 116,480 |
| ring of key logits, both seats (delayed keys recomputed by sparsemax) | 600 × 2 × 128 | 153,600 (fp16) |
| k_{t−1}, the forgetting rates decided at t − 1 | 2 × 128; 14 + 128 | 398 |

**How the per-association certainty stays affordable:**
- It is diagonal. It costs exactly one number per association, the same as EB3's elastic part S, and it replaces S.
- It is not a K × K covariance per row (15 M numbers) and not a parameter-sized Fisher (as in EWC on a network).
- Sparsemax keys have exact zeros. Only the slots a key touches change in (1) and (2), and for a one-hot key the diagonal posterior is exact (§4).
- The ring stores 128 key logits per seat per frame, not 256–512 contexts (CCEB1 EB3-S1 repair A).

### Cost per frame (both seats), with PK = 116,480

- Forgetting (Λ̄, M̄): about 6PK.
- Innovations for both seats, and the 2 × 2 terms 𝐊 diag(Σ̄) 𝐊ᵀ per row (three weighted dot products): about 10PK.
- Write (1) and certainty (2): about 12PK.
- Reads μ, σ² for both seats, plus the q-reads: about 16PK.
- Map subtotal: about 44PK ≈ 5 M flops (≈ 2.6 M multiply-adds).
- Encoder, heads and P_m: about 1.6 M multiply-adds for both seats. The sparsemax of 7 delayed keys per seat is negligible.
- **Total ≈ 4–5 M multiply-adds per frame**, about 0.05 GFLOP/s at 10 Hz. That is negligible on the Mac.
- **Never materialise K^r as P × K.** Rows within a bin share a key, so every contraction runs over [person, bin, channel, slot] with keys [seat, bin, slot].

---

## 2. Training data and objective

**Data.** Seamless Interaction, `official_split = train`, both people, 100-ms frames, read through EB6's session cache and stream iterator with the v2 amendments:
- interactions of a session chained in random order;
- a **gap step with presence 0** between interactions. Its Δt is sampled from EB6 v2's wide log-uniform range, with the gap flag and log Δt as inputs.
- the lived-value table masked at each interaction's end;
- a 60-s lookahead (H4), which is the `reach` default.

Evaluation uses `eval_disjoint` dev and test and the `v3_split` person-disjoint test. "Similar" data counts only through the same extraction pipeline. This file names none.

**Objective.** EB6's whole objective (formula 2), unchanged, plus one candidate term:

$$
\mathcal L=\mathcal L_{\rm pred}+\beta\,\mathbb E_t\!\sum_d\max\!\big(\lambda_{\rm fb},\mathrm{KL}_d\big)-\alpha\,\mathcal L_{\rm NCE}^{\rm real}\;+\;\alpha_s\sum_{t,r}\sum_{h}\frac{\sum_{p\in h}m^r_{t+b_h,p}\Big[\tfrac12\log 2\pi\sigma^{2\,r}_{t,p}+\tfrac{(Y^r_{t+b_h,p}-\mu^r_{t,p})^2}{2\sigma^{2\,r}_{t,p}}\Big]}{\sum_{p\in h}m^r_{t+b_h,p}}
$$

- **L_pred, the bottleneck and the contrast** are EB6's: the shared code head W_z, the decoder D, horizons to 60 s (H4), and InfoNCE on the real run only.
- **The entrant's read vector** for the harness is r_t = [μ^∘_t; log σ^{2∘}_t; M_t q^∘_t; c^∘_t]. Under H1 the shared linear path from the state to the forecast reads [μ^∘_t; log σ^{2∘}_t] outside the 64-d bottleneck. Results are reported with and without it.
- **The candidate term is the Gaussian likelihood of the state's own read** (line 3) against what actually followed, bin by bin. Its target is the write target shifted, exactly as in EB3: Y^r_{t+b_h} restricted to bin h is what line (1) will write against k^r_t when that bin closes. Default α_s = 1. It is logged separately; the comparison uses L_pred only (EB6 §1.1).
- There is no reward, no label and no emotion category.

**Why this objective makes the certainty mean certainty, and why that matters.**
- **The spread and the write gain are one quantity.** The likelihood of line (3) is lowest when σ² matches the actual squared error of μ. That forces Λ^{⊙−1}(k ⊙ k) + v to track how wrong the map actually is in this context. The same Λ sets the Kalman gain in line (1), so calibrating the read calibrates the write. In EB1 and EB3 the write gain β and the decoder's variance are separate heads, and nothing ties them.
- **Persistence across conversations (Goal).** W₀ and Λ₀ are shared by everyone. Only M − W₀ and Λ − Λ₀ can carry this pair. Later interactions' 5–60-s bins are better forecast, and more narrowly, if what was confirmed earlier keeps both its mean and enough certainty across the gap. That is the gradient that trains ρ, ω and Λ₀.
- **Learning by living.** On Seamless the her-seat read is the population's forecast at the start of a stream (M = W₀, Λ = Λ₀). That is her habit prior π₀ (X3 C2). What living rewrites is M − W₀, and how firmly it is held is Λ − Λ₀. Her seat's forecast decomposes exactly into population and lived parts: μ = W₀k + (M − W₀)k. Its spread decomposes into population certainty, lived certainty and irreducible noise.
- **Emergent structure (Principle 2).** Slots are where predictive equivalence lands: moments whose futures agree share slots, because that is what lowers both losses. Λ adds one structure the EB maps lack: **how much of her lived evidence each slot holds**, per future channel. It is unlabelled, and it is readable as a distribution over slots.
- **Read through her own body (Principle 3).** His seat reads the same map in the same body coordinates. His futures write the rows that her seat reads, unless the K4 configuration says otherwise. Mirroring may emerge and is not prevented (D171).
- **Contingency.** InfoNCE pays only for what depends on his real timing. The normalised innovation of both people enters the context, so the evidence weight of a moment can depend on what she did that the map did not expect (X2 I28).
- **Homeostasis (Principle 6).** Nothing about him is maximised. Every term is a proper score.
- **What Seamless cannot give.** There are no body variables, so no valence, satiation or need is trained. Valence is defined only once a body port exists (X3 C4). Days and weeks are not in the data, and ρ is identifiable only to about session length. Its extrapolation is the `certainty_bounds` and `absence_clock` configurations.

---

## 3. Comparison with existing operations

### The adaptive-filtering and continual-learning sources, read in the original

- **Recursive least squares with exponential forgetting**: per row, the classical full-covariance filter. In information form its forgetting is Λ̄ = ρΛ. EC6 keeps RLS's per-row optimality only under the diagonal projection (§4). It adds the stabilising term (1 − ρ)Λ₀, the classical remedy for **estimator windup**: under poor excitation the covariance blows up, and here certainty instead relaxes to a floor (Kulhavý 1987, restricted exponential forgetting; Kulhavý and Zarrop 1993, "On a general concept of forgetting", Int. J. Control 58(4): the posterior is flattened toward an alternative density, which here is the population's N(W₀, Λ₀^{−1})). The flattening is exact for any Δt, so a gap is one step (§4).
- **The Mesa layer** (von Oswald et al. 2023, "Uncovering mesa-optimization algorithms in Transformers"; MesaNet, von Oswald et al. 2025, arXiv 2506.05233, ICLR 2026). The output is G_t(H_t + Λ)^{−1}q_t, with G and H two gated linear-attention states: the exact solution of a forgetting-weighted ridge regression at every step, solved by conjugate gradient. The original sequential version used RLS, and MesaNet reports it unstable under time-dependent forget gates. **EC6's information-form arm** (`mean_form = info`, §5) is a diagonal Mesa layer per association: M = (ρ-weighted Σ π y k + Λ₀W₀ terms) ⊘ (ρ-weighted Σ π k² + Λ₀ terms). It needs no CG and stays stable because Λ ≥ min Λ₀ > 0.
  - Where EC6 differs from Mesa:
    - EC6 uses the uncertainty. Mesa uses the regularised inverse only to read the mean, and outputs no spread.
    - EC6's forgetting of the mean depends on the association's certainty.
    - EC6's evidence per observation (π) is learned per row and seat and masked by presence.
- **Kalman Linear Attention** (Shaj et al. 2026, arXiv 2602.10743): a diagonal linear-Gaussian filter on the state, in information form, whose precision recursion is a Möbius map composed by a parallel scan. The forget gate then depends on accumulated precision. Its readout is the posterior mean only. The variance is used as a diagnostic, and the paper leaves uncertainty use to future work. It has no key-to-value binding of a fast-weight matrix in the delta-rule sense.
- **Kalman Delta Networks** (Bui, Huang and Ying 2026, arXiv 2609.07816): the closest prior operation. Delta-rule memory as a linear-Gaussian state-space model. The exact Kalman gain κ = P̂k/(r + kᵀP̂k), with P̂ = diag(α²)P + diag(ω) (OU-type process noise); a diagonal (per key channel) or isotropic covariance; and DeltaNet, Gated DeltaNet and KDA as fixed-gain special cases. EC6 differs in five ways:
  1. **Per association, not per key channel.** KDN's covariance is shared across all value dimensions (a matrix-normal with one key-space covariance). Here every (row, slot) has its own precision. That is needed because rows have different presence (an occluded face writes nothing to the face rows but does write voice rows) and different evidence (ω per row group).
  2. **Forgetting toward a prior, with the mean's lifetime set by certainty.** KDN's process model decays the mean by a gate that does not depend on certainty, and inflates the variance. That is the OU arm here (`forget_form = ou`), the "time decides" control.
  3. **The read's spread comes from the state** (line 3) and is scored by a proper likelihood, so the gain is trained to be calibrated.
  4. **Two seats observed jointly** by an exact 2 × 2 update, and **delayed per-row keys** (lived futures).
  5. **A population prior (W₀, Λ₀)** as the anchor.
- **Elastic weight consolidation** (Kirkpatrick et al., PNAS 2017): after a task, parameters are anchored by ½ Σ F_i(θ_i − θ*_i)², with F the diagonal Fisher. **Online EWC** (Schwarz et al. 2018, "Progress & Compress") keeps one running Fisher F ← γF + F_new. **Synaptic Intelligence** (Zenke, Poole and Ganguli 2017): per-parameter importance as the path integral of the loss decrease, normalised by squared displacement.
  - For a linear-Gaussian association the Fisher of one observation is exactly π k_j², so **line (2) with Λ₀ = 0 is online EWC's running Fisher, per association, with γ = ρ**.
  - Line (1) is the minimiser of the current observation's loss plus the EWC anchor Σ_j Λ̄_j(θ_j − M̄_j)², computed in closed form at every frame, inside the forward pass. In EWC the anchor is applied by SGD between tasks.
  - Two things EWC sets by hand are learned here. The importance of each observation (π, through ω) is learned, which is SI's idea that importance is what a moment contributed, made a trained head. The decay of importance (ρ, per row group and slot) is learned, where online EWC fixes γ by hand. **"Importance" and "certainty" are the same object in this operation.**
- **Bayesian synapses** (Aitchison et al., Nature Neuroscience 2021): each synapse tracks a mean and a variance, learns faster when uncertain, and expresses its uncertainty as variability of its output. EC6 holds both hypotheses at the level of associations: gain by uncertainty (line 1), and spread of the read from the same uncertainty (line 3). **Online natural gradient as a Kalman filter** (Ollivier 2018) and Bayesian gradient descent (Zeno et al. 2018) give the parameter-space version. EC6 is the fast-weight version, written per frame inside the forward pass.

### Against the operations the brief names

- **Softmax attention.** It keeps every item exactly, selects by exp(q·k), has no notion of how sure a value is, and grows. EC6 is fixed-size. Its read Mk is a certainty-weighted regression over past corrections, and it reads a spread. It cannot recall one episode exactly (Zoology bound).
- **Linear attention, DeltaNet, Gated DeltaNet, Mamba-2 (SSD), GLA, mLSTM.**
  - The write strength is a function of the present input, shared by every association the key touches.
  - Forgetting is a function of the present input, independent of what the state holds.
  - EC6's gain and forgetting depend on the state's own certainty, entry by entry, so the transition is nonlinear in the state (through Λ). **Gated DeltaNet is nested exactly** when certainty is frozen to a constant (§4).
- **Test-time-regression layers** (TTT, Titans, Longhorn, Mesa). Each fast map is an online optimiser of a regression loss. TTT and Titans take first-order steps (Titans with momentum and decay). Longhorn takes an implicit step. Mesa solves exactly. EC6 takes the second-order step with a diagonal curvature that is itself state: a per-association learning rate that the history writes. To my knowledge only KDN and KLA do this, and neither reads the spread or ties forgetting to certainty.
- **S4 and Mamba.** A vector state with Δt-aware, input-selected linear decay, and no binding. EC6 keeps the ZOH discipline: ρ is exact in Δt.
- **LSTM, GRU, sLSTM.** Gates that read the state, but no per-binding confidence, and O(C) numbers. EC6's gate per entry is its own precision.
- **NTM, DNC, memory networks.** DNC's usage vector is a per-slot scalar that decides allocation. Λ is a per-association scalar that decides write strength and retention, and it is read as spread. There are no read or write heads, no allocation rule and no links.
- **EB1 and EB3 (size decides).**
  - A fixed functional form (clip) splits each write by its size.
  - EC6 has no threshold. Lifetime is continuous in accumulated evidence, which comes from count × learned reliability.
  - EB3's elastic part S and EC6's Λ occupy the same memory, so the comparison is at equal state.
  - The two cannot be joined in three lines (M, S, Λ and the read are four assignments).
- **EB4 (replay decides).** EB4 can raise a moment's weight after the fact. EC6 can only weight it when its future closes, through ω (which reads the present). That is "decided when the outcome is known", not replay.
- **EB5.** Its Student-t weight is the `innovation_bound` configuration here. Its retention head is time-decided.
- **EB2.** Per-record precision over a growing store (X3 A1). EC6 is per-association precision in a fixed map.

### What EC6 can learn that EB1–EB5 cannot

Each item is a function the operation can represent. Whether training finds it is untested.
1. **A write gain per (row, slot) that depends on that association's own history of evidence.** In EB1, EB3 and EB5 the gain is a head of the present context, the same for every entry a key touches. An association confirmed many times and one never visited take the same fraction of a surprise.
2. **A distinction the EB maps cannot draw: "never written" against "written and confirmed equal to the population".** In EB1/EB3, M − W₀ = 0 means both. Here Λ − Λ₀ tells them apart, and the read's spread shows it: a familiar context is forecast narrowly for this partner, an unfamiliar one widely.
3. **Lifetime by accumulated confirmation:** ≈ (1/a) ln(Λ/Λ₀). Many small confirmations protect an association against a later single contradiction, with no threshold (EB1/EB3), no leak (κ, ζ) and no replay (EB4). This is consolidation by repetition native to the filter.
4. **Plasticity driven by surprise relative to the state's own uncertainty.** The context reads the normalised innovation, so the forgetting head ρ can learn to raise plasticity of a row group or slot whose surprises exceed what its certainty predicts (the volatility reading of Behrens et al. 2007 and the hierarchical Gaussian filter, as a learnable function, not a law). EB designs see raw innovations but not innovations in units of the state's own spread.
5. **Over an absence, certainty fades while well-confirmed means hold** (B6's idea, here with means that hold in proportion to their certainty). After a gap the same association is both still predicted and quickly rewritable.
6. **Label-free reads that exist only because the state is probabilistic:** the information gained per frame, ½ Σ log(Λ_t/Λ̄_t) (the Bayesian surprise of the map, X3 C4's arousal as the KL of the update), and the information lost to forgetting.

### What it cannot do

- **Lower certainty by contradiction directly.** Certainty rises by evidence and falls only by forgetting. Contradiction lowers it only if the learned ρ reads the normalised innovation and speeds forgetting.
- **Keep branches apart within a slot:** one Gaussian per association.
- **Recall one rare moment exactly.**
- **Represent the size split** of EB1/EB3 exactly. ω can learn a size-dependent evidence weight, but not a clip.
- **Be exact under spread keys.** The diagonal projection is overconfident when keys spread over several slots, the known mean-field bias. Sparsemax keys limit it, and the key entropy is logged.

---

## 4. Properties (each checked privately on random numbers; not evidence)

1. **Line (1) is the exact posterior mean of both seats' observations under the diagonal prior**, and line (2) is exactly the diagonal of the exact posterior precision. Hence line (2)'s diagonal is the KL(q‖p)-optimal diagonal projection (the KDN result, here per association). Checked against a brute-force solve: 10⁻¹⁶.
2. **No reflection, two seats at once.** In the Λ̄-metric the write's Jacobian I − G𝐊 has eigenvalues in [0, 1] (checked on random draws: 0.77 to 1.0). This holds for any keys and any π ≥ 0, so no seat softmax is needed. Each seat's evidence enters with its own π, and π = 0 (absence, gap, a write factor of 0) removes that seat exactly.
3. **One-hot keys make the filter exact and the two mean forms equal.** The Kalman form (1) and the information form M = η ⊘ Λ coincide (checked: 10⁻¹⁶). Then M_{pj} is a convex combination of W₀_{pj} and past targets, so |M − W₀| ≤ max |y − W₀|, which is bounded. For spread keys the forecast along the key moves a fraction < 1 toward the target (the NLMS property), and unwritten directions only relax toward W₀.
4. **The forgetting step is exact in elapsed time.** It is the ZOH solution of dΛ/dt = −a(Λ − Λ₀), d(ΛM)/dt = −a(ΛM − Λ₀W₀). Two steps with factors ρ₁, ρ₂ equal one step with ρ₁ρ₂ (checked: 10⁻¹⁶). **A gap is therefore one step, and what happens to held content over a gap is the learned rate times the configured clock, never an artefact of operation order** (harness v2; CCEB3 EB1-S1 and EB3-S1 do not arise). The decay curve δ(t)/δ(0) = ce^{−at}/(1 + (c − 1)e^{−at}) was checked against iteration.
5. **Gated DeltaNet is nested exactly.** Freeze Λ ≡ λ_c (constant, line 2 off). Then the gain for one seat is βk with β = π/(λ_c + π‖k‖²) (checked: 10⁻¹⁷), M̄ = W₀ + ρ(M − W₀), and line (1) is Gated DeltaNet with the error against the decayed map, decay ρ and offset W₀. With two seats it is the jointly solved two-key delta rule.
6. **Bounds on certainty.**
   - Λ_{pj} ≥ min(Λ₀_{pj}, Λ_init) > 0, so every reciprocal is safe and the read's spread is at most the population's.
   - Λ_{pj} ≤ Λ₀_{pj} + 2π_max/(1 − ρ_max), with π_max = 1/ω_min. Both bounds sit in the `certainty_bounds` configuration (a minimum forgetting rate and a noise floor). Without a minimum forgetting rate, certainty can grow without bound over months, which would freeze the map. Whether to allow that is the operator's choice, not decided here.

---

## 5. Forward pass (≤ 30 lines)

```python
# B streams; seat r: 0 her, 1 him; rows = [person n (seat order) 2, bin H=7, channel F=65]; K=128; C=512
def ec6_step(e, kap, Y, m, dt, st, P, cfg):        # e:[B,2,128] E_in codes; kap:[B,14]; Y,m:[B,2(seat),2,H,F] closing now
    M, L, ring, kp, (ar, asl) = st                  # M,L:[B,2,H,F,K]; ring:[B,600,2,K] key logits; rates from t-1
    rho = torch.exp(-dt.view(-1,1,1,1,1) * F.softplus(ar[..., None, None] + P.b_rho[..., None] + asl[:, None, None, None]))
    Lb = rho * L + (1 - rho) * P.L0                                     # certainty forgets toward the population
    Mb = P.W0 + rho * L / Lb * (M - P.W0); Sb = 1 / Lb                  # mean forgets in proportion to (1 - certainty share)
    Kd = sparsemax(ring[:, P.delay_idx])                                # [B,H,2,K] each bin's own (delayed) key per seat
    inn = Y - torch.einsum('bnhfk,bhrk->brnhf', Mb, Kd)                 # [B,2,2,H,F] lived-future errors, both seats
    a = torch.einsum('bnhfk,bhrk,bhsk->brsnhf', Sb, Kd, Kd)             # K diag(Sb) K^T per row, 2x2
    s_var = a[:, [0, 1], [0, 1]] + F.softplus(P.b_om0)                  # prior innovation variance (for the encoder only)
    x = torch.cat([e, e.flip(1), kap[:, None].expand(-1, 2, -1), P.bin0(inn / s_var.sqrt()),
                   P.Pm(P.ln_m(torch.einsum('bnhfk,brk->brnhf', Mb, kp).flatten(2))),
                   P.grp(torch.log(torch.einsum('bnhfk,brk->brnhf', Sb, kp ** 2))), P.scal(dt, cfg)], -1)
    c = P.mlp(P.ln(x))                                                  # [B,2,C], no noise on the state path
    kt, qt, asl_n, ar_n, aw, av = P.H(c).split([K, K, K, 14, 14, 14], -1)
    om = F.softplus(P.rowexp(aw) + P.b_om) + cfg.om_min                 # [B,2(seat),2,H,F] learned noise of each observation
    pi = cfg.s_write * m / om                                           # evidence per seat and row (0 at absence and gaps)
    A00, A01 = 1 + a[:, 0, 0] * pi[:, 0], a[:, 0, 1] * pi[:, 1]
    A10, A11 = a[:, 1, 0] * pi[:, 0], 1 + a[:, 1, 1] * pi[:, 1]
    det = A00 * A11 - A01 * A10                                         # >= 1: I + K Sb K^T Pi is similar to an SPD+I
    z0, z1 = (A11 * inn[:, 0] - A01 * inn[:, 1]) / det, (A00 * inn[:, 1] - A10 * inn[:, 0]) / det
    w0, w1 = (pi[:, 0] * z0)[..., None], (pi[:, 1] * z1)[..., None]
    M = Mb + Sb * (w0 * Kd[:, None, :, None, 0] + w1 * Kd[:, None, :, None, 1])                       # (1)
    L = Lb + pi[:, 0, ..., None] * Kd[:, None, :, None, 0] ** 2 + pi[:, 1, ..., None] * Kd[:, None, :, None, 1] ** 2  # (2)
    k, q = sparsemax(kt), sparsemax(qt + cfg.need @ P.Gn.T)            # [B,2,K]; need only in q (zero on Seamless)
    mu = torch.einsum('bnhfk,brk->brnhf', M, k)                         # (3) mean of every row, both seats
    var = torch.einsum('bnhfk,brk->brnhf', 1 / L, k ** 2) + F.softplus(P.rowexp(av) + P.b_v) + cfg.v_min   # (3) spread
    ring = push(ring, kt)                                               # attached within the chunk; invalidated at a gap
    read = torch.cat([mu.flatten(2), var.log().flatten(2), torch.einsum('bnhfk,brk->brnhf', M, q).flatten(2), c], -1)
    return read, (mu, var), (M, L, ring, k, (ar_n.sum(1), asl_n.sum(1)))
```

Notes:
- `rowexp` broadcasts the 14 row-group gates over channels; `delay_idx` picks entries b_h frames back by elapsed time.
- `cfg.s_write` holds `self_write` and `k4_write` on the rows they govern, per seat.
- Rows whose moment lies before the stream start, or before a gap, have m = 0.
- The forgetting rates sum both seats' heads, because the map is shared.
- **Initial state:** M = W₀, Λ = Λ₀. A new partner starts at the population's map and the population's certainty (X3 B13: no jump at birth).

---

## 6. Training recipe and baselines

**Harness.** EB6 with the v2 amendments (H1 shared linear path, H3 lived-value table and leak test, H4 60-s lookahead, H5 equal truncation and gap handling within each pair). Gap steps carry presence 0. Delayed targets are cut at interaction ends. No sampled noise on the state path (the bottleneck noise is on EB6's code head only).

**Batch and truncation.**
- 64 session streams, both seats in one pass.
- Truncated backpropagation over EB6's 600-step chunks, identical for EC6 and its nesting baseline (H5). (M, Λ) are carried detached across chunks.
- The ring is attached within a chunk, so the key encoder gets gradient from delayed writes (CCEB1 EB3-S2), and invalidated at a gap.
- **Activation checkpointing every 25 steps:**
  - per stream-step saves about 8PK floats ≈ 3.7 MB;
  - 64 × 25 × 3.7 MB ≈ 6 GB, plus chunk boundaries ≈ 1.4 GB;
  - this fits a 24-GB card (arithmetic, not measured).

**Augmentation.**
- **Frame-rate dropout:** Δt ∈ {0.1, 0.2, 0.3} s per chunk.
- **Configurations sampled per stream and given to the encoder:** `self_write`, `k4_write` ∈ {0, ½, 1}; `innovation_bound` ν ∈ {∞, 8, 3}.
- The gap length is sampled, never learned (CCEB3 G2).

**Optimiser.**
- AdamW, lr 3·10⁻⁴, cosine decay.
- Weight decay 0.01 on the MLP, heads and P_m; none on W₀ or Λ₀.
- Clip 1.0. bf16 matmuls; M, Λ, the 2 × 2 solve and the reciprocals in fp32.

**Initialisation.**
- Λ₀ = 1 in standardised units (prior SD of one feature SD).
- ω ≈ 1, so one full-weight observation on a one-hot key halves the variance.
- Slot forgetting rates log-spaced over [1/2 s, 1/1 h] (X3 B5's log-spaced groups), so lifetimes start spread.
- W₀ from the population mean future per bin.
- Sparsemax key bias set so that about 4 slots are active per key.

**Phases** (a failure is located by phase):
1. **Information-form mean** (`mean_form = info`, the diagonal Mesa arm) on single interactions. Given the keys, both lines are linear in (η, Λ), so a chunk runs as two gated linear-attention scans. As in EB1's chunk form, the encoder reads the state at the chunk's first frame. For one-hot keys this equals the Kalman form (§4.3).
2. **Kalman form, chained sessions,** sequential (`torch.compile` and CUDA graphs per chunk; CCEB2 G6).
3. **Exact recurrence** with the encoder reading every frame, at a lower learning rate.

**Throughput (estimate from shapes, not measured).** About 1.4·10⁸ frames per epoch, about 2.2 M sequential steps at 64 streams. At 4–6 ms per fused step that is about 3–4 h per epoch, close to EB3. Phase 1 is several times faster.

**Learnability gate.** On 2 % of sessions, against the matched GRU and against EC6 with certainty frozen. Stop if EC6 is not better on 2–15-s bins, or if the state read's calibration (coverage of the 68 % interval) is outside 55–80 %.

**Baselines** (EB6's shared parts and budget):
1. **Nesting baseline: certainty frozen** (Λ ≡ constant, line 2 off). This is Gated DeltaNet in two seats with delayed lived-future rows and the jointly solved two-key write, in the same code. *Decisive.*
2. **OU forgetting** (`forget_form = ou`): Kalman process noise as in KDN (mean decays at ρ whatever its certainty; variance inflates). *Tells "certainty decides how long" from "certainty decides how much".*
3. **Per-slot certainty shared across rows** (KDN-diagonal): one precision per (slot), not per (row, slot). *Tests whether per-association certainty is needed.*
4. **EB3 (yield) and EB1 (n_H = 1)** at equal state numbers: S and Λ have the same shape. *Size decides against certainty decides.*
5. **EB4** (EC2's version): replay decides.
6. EB6's general baselines: GRU, Mamba-2, Gated DeltaNet (plain), the whole-session Transformer, and the Transformer-XL control.
7. **Floors:** his stream removed, his stream shifted by 30 s, the map reset per interaction.

**Metrics.**
- EB6's metrics (NLL by bin, seat and channel group; by interaction index within the session; InfoNCE; shifted-partner gap).
- Plus the **calibration of the state read** (coverage and PIT histograms per bin), the **participation ratio** of (M − W₀) weighted by Λ, the distribution of log(Λ/Λ₀) over slots, the key entropy, and the information gain per frame.

**Ablation predictions (Principle 5), written before training:**

| Removed or changed | Predicted change |
|---|---|
| certainty frozen (baseline 1) | NLL at 5–60 s on later interactions of a session rises; the state read's calibration worsens most on rows whose evidence varies most (face rows across occlusion) |
| OU forgetting (baseline 2) | the persistence gain across gaps falls in slots that held the most certainty before the gap; slots near Λ₀ are unaffected |
| per-slot certainty (baseline 3) | face-row NLL right after stretches without a face worsens (voice evidence lent them certainty they did not earn); voice rows unchanged |
| ω constant (no learned evidence weight) | a single high-surprise moment changes the next interaction's forecast in its slot less than in the full model |
| ρ without the normalised innovation as input | calibration worsens on streams whose innovation variance changes within the session |
| Kalman mean replaced by information form throughout | differences only on frames with high key entropy |
| dense keys (softmax, no zeros) | diagonal overconfidence: coverage falls below nominal |
| K = 8 | the persistence gain is lost on sessions with diverse contexts (the low-dimensional test the brief asks for) |
| map and certainty reset between interactions | the persistence curve goes flat |
| α_s = 0 (no likelihood on the state read) | calibration of σ² drifts, and the persistence gain over baseline 1 shrinks (the write gain is no longer tied to a calibrated spread) |

**Decision rule.** EC6 counts only if it beats baseline 1 by more than the seed spread on 5–60-s bins over later interactions, or on the state read's calibration at equal NLL. Otherwise it is scored as baseline 1. If it does not beat baseline 2 there, "certainty decides how long" is dropped and only the gain is kept.

---

## 7. Ingredients used (cited to the X-files) and left out

| Ingredient | X-file (reports) | Where |
|---|---|---|
| Memory that carries its own uncertainty, a diagonal Kalman step, with a floor on certainty | **X1 U10** (R27 Fn5, R30 H6, R23 F7, R24 B3; carried repair CF4) | Λ, lines (1)–(2); the floor is Λ₀ (CF4's Q > 0 in information form) |
| Evidence-counted gain: fast into uncertain slots, slow into well-evidenced ones | **X3 B2** (R77 CA1, R78 CB1, R85 CI1) | the Kalman gain; here per association, with the evidence count weighted by learned π |
| Write by innovation | X3 B1 (R123–R125) | the bracket in (1) |
| Forgetting in the variance | kin to X3 B6 (R86 CJ6, R87 CK6) | Λ relaxes to Λ₀; means move only in proportion to lost certainty, not "only by evidence" as in B6 |
| Learned forgetting hazards, log-spaced | X3 B5 (R77, R78, R81) | ρ per row group and slot, log-spaced initial rates |
| Elapsed-time step; a gap is one step | X3 B7 (R79, R80, R122–R124) | the forgetting step is exact in Δt |
| Presence as missing data | X3 B8 (R77, R120, R121) | π = s·m/ω; absence adds no evidence and no certainty |
| Bounded influence (Student-t weight) | X3 B11 (R88, R89) | `innovation_bound`, a configuration; off in one arm |
| Matrix fast-weight state | X3 A3 (R79, R80, R95); X1 U1 | M |
| Values that are what followed, delayed per row | X1 S8 (R22, R25, R27, R31) via EB3; X2 I9 (R35, R39) | K^r, y, `reach` |
| Evidential slots with precision | kin to X3 A1 / C1 (R77) | precision per association of a fixed map, not per record of a store |
| Consolidation gated by how much the model changed | kin to X2 I19 (R52–R54) | the information gained ½ log(Λ/Λ̄) is the "how much it changed"; consolidation is its accumulation |
| One law for both people, two seats | X2 I2; X3 A8 (R92, R94) | one map, both seats' futures, jointly solved |
| Population prior plus per-pair fast state | X2 I5 (R53, R54); X3 D4 (R57) | (W₀, Λ₀) against (M − W₀, Λ − Λ₀) |
| Births at zero weight | X3 B13 kin (R119) | a new partner starts at (W₀, Λ₀) |
| Own acts as known inputs | X3 B3 (R81, R124, R125) | `self_write` on her rows; her code enters as input |
| Act residual | X2 I28 (R35, R36) | the normalised innovation in x |
| Need keys a read, never shifts a mean | X3 D6; X2 I23 | G_need in q only |
| Multi-horizon likelihood; matched contrast; bottleneck | X3 D1, D2, D3; X2 I31 | EB6's loss, plus the state-read likelihood |
| Affect as reads of the operation | X3 C4 (R89, R112) | information gain per frame (the update's KL); the state spread |
| Controls in training | X1 T4 | the turn-phase test from EB6 |

**From outside the X-files (new field):** stabilised forgetting (Kulhavý; Kulhavý and Zarrop); the Mesa layer and MesaNet; Kalman Linear Attention; Kalman Delta Networks; EWC, online EWC and SI; Bayesian synapses (Aitchison et al.); online natural gradient as a Kalman filter (Ollivier).

**Deliberately left out:**
- **The yield** (EB1/EB3; a fourth assignment);
- **replay and an episodic store** (EB4, EB2);
- **full or low-rank covariance per row** (cost);
- **a separate volatility state** (an HGF level; a fourth line, its role is given to the learned ρ);
- **a mixture per association** (branches);
- **momentum** (Titans; X1 U1's momentum);
- **a present-state SSM** (EB5);
- **the point-process head** (EC4's slot).

---

## 8. Configurations the operator chooses (nothing decided)

| Configuration | What it sets | In training |
|---|---|---|
| `self_write` (s^∘) | evidence factor on rows holding her features, both seats | sampled {0, ½, 1}, input to the encoder |
| `self_target_mix` (ϑ_N) | live: her rows' write target as a mix of her need-free and realised act | n/a on Seamless (no body) |
| `k4_write` (K4) | evidence factor on rows holding his face and voice. At 0 his features condition the context but add neither content nor certainty | sampled {0, ½, 1}, input |
| `innovation_bound` | Student-t weight ν on π (bounded influence of one moment), **together with the data clip level** (a tracking-glitch level by default, ∞ allowed; CCEB3 G3). This is the singular-evening row. The learned ω has no cap of its own | ν sampled {∞, 8, 3}; the clip at its default |
| `certainty_bounds` | ω_min (how much evidence one moment can carry) and the minimum forgetting rate (how certain, and so how permanent, anything can become) | ω_min fixed small; minimum rate 0 |
| `absence_clock` (`own.time`) | which Δt the forgetting step sees on gap steps: raw, warped, or stopped | gap Δt sampled; raw |
| `partner_drain` (`mourn.drains`) | an extra forgetting factor, on gap steps only, on the per-partner part (M_partner − W₀, Λ_partner − Λ₀) under `partner_maps`. **A separate row from `absence_clock`** | none |
| `partner_maps` | one (M, Λ), or one per partner over shared (W₀, Λ₀) | one |
| `need_query` | G_need: a deficit enters q only | zero, frozen |
| `reach` | bins and the ring length (n_H = 1 gives EB1's layout) | 7 bins to 60 s |
| `map_rebuild` | whether (M, Λ) is rewritten under new weights by replaying the stored feature stream (Principle 7 allows feature streams) | n/a |
| `text_input`, `mimi_context`, `size` | as in EB6 | defaults |
| arms (not operator switches): `mean_form` (Kalman, info), `forget_form` (stabilised, OU), certainty granularity | | §6 |

The same trained weights serve every value of the first four rows, because they were sampled in training. **No new fixed text for Claude. No switch is decided.** `seek.forecast` (L27) is not used: no handle below scores her acts by his forecast response.

---

## 9. What of this state could reach Claude (named, not decided)

Principle 4: only by changing how Claude processes, never as numbers or words in its prompt. Candidate quantities, none proposed as text and none deciding `send_snippets`, K9, Q36 or K4:
- **the spread of her present forecast**, σ^{2∘}_t: how sure the lived map is about the present context;
- **the information gained per frame**, ½ Σ log(Λ_t/Λ̄_t): how much living is changing her now;
- **the information lost to forgetting** over an absence;
- **the slot activation k^∘_t and the certainty it touches:** which lived contexts are active, and how established each one is.

These are also the label-free reads for evaluation (X3 C4). They drive nothing inside the operation.

---

## 10. Objections I can see now, each with a repair

1. **Certainty can only grow with evidence, so a partner who changes is met with confident old forecasts until forgetting catches up.**
   - Repair: ρ reads the normalised innovation, so faster forgetting under persistent surprise is learnable.
   - The ablation "ρ without the normalised innovation" measures it.
   - If it is not learned, the remaining option is an HGF-style volatility level, which would be a fourth line. It is not added.
2. **ω can collapse:** tiny noise makes everything certain and freezes the map, or huge noise makes nothing written. Repair:
   - ω_min (configuration);
   - the state-read likelihood penalises overconfidence directly;
   - log the share of entries with Λ > 100 Λ₀;
   - Λ₀ is learned, so the population certainty adapts.
3. **Mean-field overconfidence under spread keys.** Repair: sparsemax keys; logged key entropy and coverage; the dense-key ablation.
4. **The decoder could carry the forecast and leave Λ unused.** Repair:
   - H1's linear path and the state-read likelihood put μ and σ² on the path of least resistance;
   - lesion test: replace Λ by Λ₀ at test time and report the loss of NLL and of calibration.
5. **His evidence writes the certainty of rows her seat reads** (Principle 3 accepted). Repair: `k4_write` at 0 removes his contribution to both content and certainty; report the seat overlap of slots.
6. **Seamless cannot identify forgetting rates beyond about a session.** Repair: `certainty_bounds` and `absence_clock` are configurations; report how the persistence gain depends on the sampled gap range.
7. **The 2 × 2 solve fails for a degenerate π.** Repair: det ≥ 1 for π ≥ 0. A^{−1} exists, because I + K Σ̄ Kᵀ Π is similar to I plus a positive semi-definite matrix. No safeguard is needed beyond fp32.

---

## 11. Joins and special cases

- **Gated DeltaNet ⊂ EC6** (Λ frozen). **Online EWC's running Fisher ⊂ line (2)** (Λ₀ = 0, one-hot keys). **A diagonal Mesa layer ⊂ EC6** (`mean_form = info`), equal to the Kalman form for one-hot keys. **KDN-diagonal ≈ EC6** with certainty shared across rows, OU forgetting, one seat and no spread read.
- **EB1 and EB3:** EC6 with n_H = 1 has EB1's layout. With Λ frozen it is EB1 with τ → ∞ and κ = 0. Joining the yield and certainty is four assignments, so it is not proposed. The trained comparison at equal state numbers decides between them.
- **EB4 / EC2:** EC6's map could be EB4's map half, with certainty replacing the yield-free delta rule (store, map, certainty, read: four lines, so not in three). The exactly three-line option is EC6's lines with replayed writes entering (1)–(2) as further observations with their own π. That needs a store, so it is EC2's to judge.
- **EB5 / EC3:** EB5's Student-t surprise weight is `innovation_bound` here.
