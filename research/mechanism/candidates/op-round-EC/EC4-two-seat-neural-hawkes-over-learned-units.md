# EC4: the dyad as two mutually exciting marked point processes, with a two-seat continuous-time recurrent intensity over learned, unnamed units

Designer EC4, round EC, 2026-12-21. Slot: **new field, point processes in continuous time.** I start from the neural Hawkes process (Mei and Eisner 2017), its continuous-time LSTM, and the neural jump ODE. Here they model the dyad. Both people's streams are cut into events wherever a learned, unnamed unit changes; the state jumps only at events and flows in closed form between them; the intensities of the next events are read from it.

**Read:** 00-brief.md (EC); problem-core-operation.md (both sections, especially the 2026-12-21 decision and the coordinator's note); brief.md (Goal, Long-term goal, Principles); report.md (summary and Report 127); EB6 in full (the harness); the summaries, joins and EC-slot sections of critic-CCEB1, critic-CCEB2 and critic-CCEB3; the X-file entries cited in §6 (X1 S2, U10; X2 I2, I9, I12, I20, I29; X3 A8, B1, B5, B7, B8, C3, C4, D1, D3); training/data/README.md and training/data/loader.py (shapes only); seamless-spec.md (native rates, M9, M10); research/levinson-torreira-2015-turn-taking-timing.md (for the time scale of the data only).

**Primary sources read in the original:**
- Mei and Eisner, *The Neural Hawkes Process*, NeurIPS 2017 (arXiv 1612.09328v3): eqs. (4)–(8), Appendix A.2 (the BOS event), and Appendix B.2–B.3 (Monte Carlo integral, thinning).
- Zuo et al., *Transformer Hawkes Process*, ICML 2020 (arXiv 2002.09291): eq. (6), an intensity interpolated from attention states.
- Jia and Benson, *Neural Jump Stochastic Differential Equations*, NeurIPS 2019 (arXiv 1905.10403): eq. (11), dz = f dt + w dN, with continuous marks given by a Gaussian mixture on z.
- Shchur, Biloš and Günnemann, *Intensity-Free Learning of Temporal Point Processes*, ICLR 2020 (arXiv 1909.12127): a log-normal mixture for the next inter-event time.

**Not read in the original here, cited only by name:** the self-attentive Hawkes process (Zhang et al., ICML 2020), S5 (Smith et al., ICLR 2023) and the latent ODE (Rubanova et al. 2019).

**No data was opened. Nothing was trained or simulated.** One private algebra check is in /tmp/claude-0/EC4/chk.py; it is not evidence. It confirms that the closed form in eq. (1) solves its ODE, starts at c_i, reduces to Mei–Eisner eq. (7) at ε = 0, and gives the parameter count in §2.

---

## The three equations

For each seat σ ∈ {her, him} (shared weights; the seat index is dropped below), after event i at time t_i and until the next event t_{i+1}, with τ = t − t_i:

**(1) flow:** c(t) = c̄₀ + e^{−δ_i τ} ⊙ (c_i − c̄₀) + δ_i τ ⊙ φ((δ_i − ε) τ) ⊙ e^{−ε τ} ⊙ (c̄_i − c̄₀)

**(2) jump of the fast cells:** c_{i+1} = f_{i+1} ⊙ c(t_{i+1}) + ι_{i+1} ⊙ z_{i+1}

**(3) jump of the target cells:** c̄_{i+1} = c̄₀ + f̄_{i+1} ⊙ e^{−ε (t_{i+1} − t_i)} ⊙ (c̄_i − c̄₀) + ῑ_{i+1} ⊙ z_{i+1}

**Primitives and projections** (none of these is an equation, by CCEB1's counting convention):
- φ(x) = (1 − e^{−x})/x, computed as −expm1(−x)/x, with φ(0) = 1.
- c(t_{i+1}) in (2) is the flow (1) at the event time, before the jump (the left limit).
- Read: h(t) = o_i ⊙ tanh c(t).
- Intensity of mark type k: λ_k(t) = s_k · softplus(w_kᵀ h(t) / s_k). This is Mei–Eisner's scaled softplus.
- Event input: u_{i+1} = [ E(k_{i+1}, role) + V_{m} v_{i+1} ; h(t_{i+1}) ; h^{other seat}(t_{i+1}) ; log(1 + Λ̂_{i+1}) ].
  - E is a mark table indexed by (unit, role relative to the seat).
  - V_m embeds the event's continuous content v, per sensor modality m.
  - Λ̂ is the compensator since the last event (§1.4).
- Gates: (f, ι, f̄, ῑ, o)_{i+1} = σ(W_g u_{i+1} + b_g); z_{i+1} = tanh(W_z u_{i+1} + b_z); δ_{i+1} = ε + softplus(W_δ u_{i+1} + b_δ).
- ε = softplus(ε̃) ∈ ℝ^D_{>0} and c̄₀ ∈ ℝ^D are static learned parameters.

**Count and length.**
- **Three assignments:** one flow and two jumps. h, λ, u and the gates are projections followed by a named primitive, as Q = XW_Q is in attention.
- **The flow is a closed form.** It is the exact solution of dc/dt = −δ_i (c − c̄(t)) with dc̄/dt = −ε (c̄ − c̄₀). So between events there is no solver and no hidden recurrence.
- **Λ̂** is a fixed three-point quadrature of the read. If a critic counts it as a fourth line, the configuration `compensator_input = off` removes it, and the operation is exactly Mei–Eisner's continuous-time LSTM with a slow target (three lines).
- **Against the shortest EB design covering the same ground.** That is EB5, the only fixed-size vector-state recurrent pair with two tied seats. Its three lines are about 234 characters by its designer's count. These three are about 223 in the same plain-text count (with subscripts written out). That is **slightly shorter** (about 5 %). The where-list is about as long as EB5's.
- **Against Mei–Eisner.** The two jumps are their (6a) and (6b) with a resting value c̄₀ and the elapsed-time factor e^{−ετ} added to (6b). The flow (1) is their (7) with c̄ itself relaxing. At ε = 0, (1) is exactly their (7) and (3) is exactly their (6b).

---

## 1. What the operation is

### 1.1 Events and marks: learned, unnamed units of each person, at native time

The dyad is observed as one marked event stream {(t_i, p_i, m_i, k_i, v_i)}:
- t_i: time in seconds, at the native resolution of the sensor;
- p_i: the person (her or him);
- m_i: the sensor modality;
- k_i: a unit index;
- v_i: continuous content.

**No event type names a behaviour.** An event is one of the following:

| Modality m | Event | Time resolution (live) | Unit k (unnamed) | Content v |
|---|---|---|---|---|
| voice | the person's **voice unit changes** | 10 ms (100-Hz hops of engine/boundary/voice.frames) | one of K_v = 32 learned prototypes | the 9 live voice columns of the hop plus 2 mask bits (11) |
| face | the person's **face unit changes** | per video frame, about 33 ms, each with its own timestamp | one of K_f = 64 learned prototypes | 52 blendshapes, 6 head and face presence of the frame (59) |
| recogniser | the live recogniser **emits a word** | 80 ms (Kyutai emission frames, known at 0.08 (i + 1) s) | a single type | none |
| utterance | a new **live utterance embedding** is ready (STT words grouped as EB6 §3.2) | its last word's emission time | a single type | the 64-d live text embedding (EB6's frozen MiniLM and PCA) |
| resume | the sensors start observing after a gap (Mei–Eisner's BOS event, per interaction) | interaction start | a single type, conditioned on and never scored | none |

**The units.** A unit is the nearest prototype to a stated causal encoding of the modality's recent native samples:
- voice: Conv1d(11 → 32, kernel 5 hops);
- face: Conv1d(59 → 32, kernel 3 frames).

The prototypes are learned in stage 0 (§7.1) as a vector quantiser that reconstructs the native sample. A **change of unit** is an event; runs are deduplicated as in dGSLM's unit streams.

**This is the only way the stream is cut, and nobody names what a unit means.** The tokenizer is frozen after stage 0, the way the Mimi codec is frozen in EB6. So the point-process term below cannot choose easy events for itself.

**Live parity.** Every event comes from a stream the Mac computes live and causally (CCEB2 G1; harness v2):
- MediaPipe blendshapes per video frame;
- the live voice features per 10-ms hop, including `vad_live`;
- the live recogniser's emissions;
- the live-rebuilt utterance embedding.

Offline `speech`, `word_onsets` and released segments never enter the state. They stay harness targets. Optionally they can also be **loss-only** mark types (configuration `offline_marks`, default off). SwiftF0 and iris points are excluded (M9).

### 1.2 Two seats, one law (Principle 3)

- Two copies of (c, c̄, δ, o), one per seat, with **identical weights**. "Her" and "him" are assigned at random per stream and epoch (EB6 §3.3).
- **Every event jumps both seats.** The mark embedding is role-relative: the same unit is embedded as "self" in the seat of the person who produced it and as "other" in the other seat.
- **The seats are coupled** through the gate input u: each seat's jump reads the other seat's read h^{other}(t_{i+1}).
- Her seat is her state. His seat is her run of him, made with her own law: X1 S2, X2 I2 and X3 A8, here in event time.
- **Mutual excitation is learned, not given.** One of his events jumps her seat, which moves her intensities for her own units and his. There is no Hawkes kernel α_{jk} set or shaped by hand.

### 1.3 Between events: a closed-form relaxation toward a target that itself relaxes

- After event i the fast cells c relax at rate δ_i (set by the event) toward the target cells c̄.
- The target relaxes at a slow static rate ε toward the population's resting value c̄₀.
- At ε = 0 this is Mei–Eisner exactly: c̄ holds until the next event.
- The read h(t) = o_i ⊙ tanh c(t) is defined at **every real t**. So the harness reads it at whatever ticks it likes, and the state does not depend on when it is read.
- **Two effects follow from the form, not from a hand-set law** (Mei–Eisner §3.2.2):
  - **A delayed response.** When c starts far below a target of the other sign, tanh holds h near its bound for a while and then swings: an after-effect that peaks seconds later with no further input.
  - **A temporary jump with no lasting trace** (f̄ ≈ 1, ῑ ≈ 0), or a lasting move of the target (ῑ large).

  Which of these each event does is decided by the learned gates, per event and per content.

### 1.4 The compensator as an input (X3 B1, in event form, with no new line)

Λ̂_{i+1} ∈ ℝ^{8} is the integrated intensity, over the observed time in (t_i, t_{i+1}], of each (person × scored modality) group. It is computed by 3-point Gauss–Legendre on the flow, separately on each side of a gap; gap time is not observed time.

It enters u only as log(1 + Λ̂). So the jump sees how much was expected and did not come since the last event: the dN − λ dt of X3 B1, without making the flow depend on λ. If the flow did depend on λ, closed form and three lines would be lost. The read between events already depends on the elapsed time, so "nothing yet" is represented even with the input off; Λ̂ gives the jump a calibrated measure of it.

### 1.5 Gaps between interactions, and long absences

A harness gap step (EB6 §3.3, harness v2) is an interval with **no events and no observation** (presence 0):
- the flow (1) carries the state across it in one closed-form step;
- the next interaction begins with a `resume` event.

So what happens to held content over a gap is set by **learned rates**:
- δ, chosen by the last event;
- ε, static per cell, initialised log-spaced from 10 s to 30 days.

It is not set by the order of operations. Neither choice below is set here; each is a separate configuration row the operator chooses (§8):
- **`absence_clock`** (own.time): which τ the flow sees over a gap (raw, warped or stopped);
- **`partner_drain`** (mourn.drains): an extra factor on the lived deviations c − c̄₀ and c̄ − c̄₀ of his seat (and, as a second option, of her seat), applied on gap intervals only.

The compensator integral in the loss excludes gaps (§3.2). The model is therefore never taught that a gap is a stretch of silence. A gap is censored time.

---

## 2. Parameters, state, inputs, outputs and cost

Settings: D = 240 cells per seat; mark-embedding width X = 64; per person, 99 mark types (32 voice units, 64 face units, word emission, utterance, resume), so 198 role-relative types per seat. 97 types per person are scored (resume is not).

| Parameter | Shape | Count |
|---|---|---|
| gate weights W_g, W_z, W_δ (f, ι, f̄, ῑ, o, z, δ) | 7 × D × (X + 2D + 8 + 1) | ≈ 929 k (with the 8 Λ̂ inputs) |
| intensity heads w_k, s_k (self and other marks, shared by both seats) | 2 · 97 × (D + 1) | ≈ 46.8 k |
| mark table E (unit × role) | 2 · 99 × 64 | 12.7 k |
| content embeddings V_m (voice 11 → 64, face 59 → 64, text 64 → 64) | | ≈ 8.8 k |
| ε̃, c̄₀ | D, D | 480 |
| **core total** | | **≈ 0.998 M** (inside EB6's 1.0 M ± 10 %) |
| stage-0 tokenizers (frozen, outside the core; reported) | voice conv 11·32·5 + 32 × 32 prototypes; face conv 59·32·3 + 64 × 32 | ≈ 10 k |

**State per seat** (after an event): c, c̄, δ, o ∈ ℝ^{240}, plus t_i, plus the last event's content for Λ̂. Two seats: about 1,930 numbers, about 7.7 KB in fp32.
- This is the smallest live state of any candidate so far (EB1 16 k numbers, EB5 65.5 k, EB3 116 k).
- §5.2 says what that costs.

**Inputs.** The event stream of §1.1 at native times. Shapes per chunk: times [B, E] fp64 (relative to the stream); person, modality and unit [B, E] int8/int8/int16; content [B, E, 64] fp16, padded per modality.

The core does not read EB6's grid inputs or κ. κ stays the decoder's (harness). The grid content enters only through events.

**Outputs.**
- The read vector r(t) = h_her(t) ∈ ℝ^{240} at each processed harness step. d_r = 240, plus H1's linear skip from r.
- The intensities λ_k(t) of both seats, for the point-process term and for evaluation.

**Cost.**

| | Estimate |
|---|---|
| per event, both seats | 2 × 7 × 240 × 544 ≈ 1.83 M multiply-adds |
| per read (both seats' h and λ) | ≈ 0.1 M |
| Λ̂ per event (3 reads per seat) | ≈ 0.3 M |
| at ≈ 15 events per second for the dyad (to be measured in stage 0; §9 risk 1) | ≈ 3.2 M multiply-adds per 100-ms frame |
| live on the Mac | ≈ 32 M multiply-adds per second; **nothing at all while nothing changes** |

---

## 3. Training data and objective

### 3.1 Data

- The Seamless Interaction **train** split, chained into sessions by EB6's session cache and stream iterator, under the harness v2 amendments.
- Plus a **native event table** built once from the shards with loader `native=True`:
  - the 100-Hz voice arrays;
  - the per-frame video timestamps and blendshapes;
  - the STT words with their emission frames;
  - the live-rebuilt utterances.

  Each event carries its interaction, its native time and its content.
- Size: at about 15 events per second over about 4,000 dyad-hours, about 2.2·10⁸ events at about 140 bytes each, about 30 GB on NVMe beside EB6's 48 GB cache.
- Similar real interaction data (CANDOR, NoXi) can be added through the same live feature code; which, if any, is the operator's choice.
- Never read: annotations, the A13 denylist, BFI-2, prompts, relationship labels (evaluation strata only), Imitator streams (EB6 §2.4).

### 3.2 Objective: the harness loss plus a point-process term

L = L_EB6 + η_pp · L_pp, with:
- **L_EB6:** EB6's formula 2 under harness v2: the masked multi-horizon likelihood of both people's 69 channels and words, the 64-d VIB bottleneck with free bits, and InfoNCE on the real run only. It reads r(t) = h_her(t) at every processed step.
- **L_pp:** the log-likelihood of the marked point process (Mei–Eisner eq. 8), summed over both seats and both people's scored marks, normalised to nats per 0.1 s of observed time:

  L_pp = Σ_σ [ − Σ_{i scored} log λ^σ_{k_i}(t_i⁻) + Σ_{cells j observed} 0.1 · Σ_k λ^σ_k(t_j + U_j · 0.1 s) ], with U_j ∼ Unif(0, 1).

  - The first sum uses each event's left-limit intensity, already computed in the loop.
  - The second is a stratified Monte Carlo estimate of the compensator integral: one uniform time in each observed 100-ms cell. It is unbiased (Mei–Eisner Algorithm 1, stratified), and it reuses the read machinery.
  - Observed cells are the cells inside an interaction. Gap intervals and cells past the end of an interaction are excluded (censored), so no future beyond the interaction enters (harness v2).
- **η_pp** (training setting, default 1): chosen in the gate as the largest value that costs the dense arm (§7.3 A0) no more than 1 % of its dev L_pred, so it is not tuned for the candidate (as EB6 chooses β on the GRU).
- **No noise on the state path.** The flow and the jumps are deterministic. EB6's code noise sits only after r. Thinning is used only to draw sample futures in evaluation.

### 3.3 Why this objective makes her state carry what the Principles ask, and where it stops

- **When, not only what (the Long-term goal: "the timing feels right").**
  - L_pp makes her state carry a calibrated hazard, in continuous time, of each learned unit of each person changing next.
  - For example: how soon after one person's voice units change the other's voice or face units tend to change, given everything since, at 10–33-ms resolution.
  - No latency, window or echo time is written anywhere. X2 I29 asked for exactly this ("learned kernels, not windows"). Here its list of named onsets is replaced by learned units.
- **Contingency both ways, through her own law (Principle 3).**
  - Her seat scores his marks and his seat scores hers, with tied weights.
  - So her model of when he will act is her own dynamics in the other seat.
  - InfoNCE and EB6's shifted-partner evaluation measure whether this is about *this* partner.
- **No labels, nothing named (Principles 1, 2; 2026-12-13 rule).** Units are prototypes of the sensor signal fitted to reconstruct it, like Mimi codes. What they come to mean is whatever predicts. The bottleneck (EB6 §1.2) makes z a compressed predictive code; clusters of predictively equivalent moments are where unlabelled structure can form.
- **Nothing maximised about him (Principle 6).** Both terms are proper scores of forecasts. The intensity of his units is predicted, never raised.
- **Where it stops.**
  - Seamless has no body variables, so needs, satiation and valence are not trained (X3 C4; EB6 §1.2).
  - Persistence beyond a session cannot be trained (about 1.2 sessions per person). ε at day scales keeps its initialisation, and that is reported, not claimed.
  - Her own side live is a rendered face and TTS (M10), tokenised by the same frozen units; `own_privileged` stays off.

---

## 4. Does an event-time state carry what a 100-ms state cannot? (said plainly)

**Information: only sub-frame timing of inputs, and only part of it.**
- Over 100-ms frames, a recurrent state given each frame's aggregate and its δt can compute any function of the event stream rounded to 100 ms.
- So the only information an event-time state alone can carry is the **timing and order of input events inside a 100-ms frame**:
  - voice at 10 ms;
  - video at about 33 ms;
  - recogniser emissions at 80 ms.
- That matters at the scale of the data. Between-speaker gaps have a mode of about 200 ms, and 51–55 % of transitions are under 200 ms (Levinson and Torreira 2015, from Heldner and Edlund 2010). Rounding to 100 ms keeps about one bit of that.
- **It is less than it looks.** The loader's frame means already keep part of it: the `vad_live` share and `a_on` within a frame carry where in the frame the voice started.
- **What no entrant has** is targets at sub-frame resolution. A grid entrant could add a point-process head with a time-offset input and get those too. The difference that remains is in the **inputs**.

**Computation: what does differ (inductive bias and cost, not information).**
1. **What writes.** Only a change of a unit writes. A stretch of stillness, of either person or both, is one closed-form step whatever its length. A 100-ms state takes a nonlinear step every frame, each a chance to drift or to forget.
   - In EC4, survival through stillness (δ, ε, by time) and survival through activity (f, f̄, by event and content) are **separate learned quantities**. In a per-frame write they are confounded.
   - This is X2 I12 ("forgetting by competition, not by time") and X2 I20 ("an empty season preserves, a full one thins"), as two gate families of one cell.
2. **Gradient path length** is the number of events, not frames: over 30 s of stillness, 0 nonlinear steps instead of 300.
3. **Rate and jitter invariance is exact.** The state does not depend on the read ticks. Grid entrants are trained only at δt ∈ {0.1, 0.2, 0.3} s with 2 % jitter (EB6 §4).
4. **A trained density over time.** The state is shaped by the exact likelihood of when things happen. The harness's 100-ms Bernoulli timing channels are its discretisation; the two agree as the frame shrinks.
5. **Cost scales with events.** Months of living cost what happened, not wall time.

**Verdict, to be decided by training, not here.**
- An event-time state carries no information a 100-ms state with the right inputs could not, except the sub-frame timing and order of input events.
- It changes which moments write, how memory is lost, and how long the gradient paths are.
- The comparison in §7.3 is built to separate these:
  - A0, every frame an event: the 100-ms version of the same operation;
  - A1, frames plus native events: the same plus sub-frame timing;
  - EC4, native events only.

---

## 5. Comparison

### 5.1 With the general operations

- **Attention, the whole-session Transformer and THP.**
  - Attention over all past events (THP, eq. 6, interpolates an intensity from attention states) can recall any single past event by content, at a cost that grows with the history.
  - EC4 cannot recall a specific past event. Its memory is a fixed vector.
  - What it has that they lack: a state defined at every real t, a closed-form carry across any gap, and a live cost bounded per event.
  - An event-level Transformer (THP-like, with rotary positions on elapsed seconds) is the recall upper bound (§7.3).
- **State-space models (S4, S5, Mamba).**
  - **The flow (1) is linear.** For fixed (δ_i, ε) it is a 2 × 2 real block per cell, with eigenvalues −δ_i and −ε, discretised exactly over τ. So between events EC4 is in the selective-SSM class (S5 handles irregular steps the same way).
  - **It differs in three places:**
    - the jump is a nonlinear gated function of the event and of both seats' reads (an LSTM cell, not B x);
    - each event sets its own relaxation rate δ and output gate o;
    - the read is tanh-saturating, which gives the delayed swing of §1.3.
  - Arm A5 (§7.3) removes h from the gates and fixes o, which makes the operation an event-driven selective SSM that can be scanned, so the difference is tested.
- **Linear attention and fast weights (DeltaNet, Gated DeltaNet, Ba et al. 2016).** A matrix state stores O(d²) associations, retrievable by key. EC4's vector stores O(D). It cannot hold many separate lived associations retrievable by content. This is the largest thing it gives up (§5.2, and the join in §5.3).
- **Gated cells (LSTM, GRU).**
  - EC4 is a continuous-time LSTM. Its dense arm A0 is an LSTM on 100-ms steps with an exact elapsed-time relaxation.
  - EC4 adds to an LSTM:
    - the continuous-time flow with a target that itself relaxes;
    - writes only at events;
    - the intensity read trained by an exact likelihood;
    - two tied seats.
- **Memory networks (NTM, DNC).** No external memory, no addressing, no learned allocation. Left out deliberately.
- **Neural ODEs, CDEs and jump SDEs (Chen 2018; Kidger 2020; Jia and Benson 2019).**
  - EC4 is a neural jump ODE (dz = f dt + w dN, Jia and Benson eq. 11). Its flow f is restricted to a learned two-rate linear relaxation, so it has a closed form and needs no solver or adjoint. Its jump w is an LSTM cell.
  - A general learned f is an arm only if a solver is acceptable (it is not proposed).
  - Jia and Benson's Gaussian-mixture continuous marks are replaced here by two things: the harness's multi-horizon likelihood for content, and discrete learned units for timing.
- **Intensity-free models (Shchur et al. 2020)** model only the next inter-event time. They avoid the integral, but they give no intensity at arbitrary t and no state that flows between events. Here the integral costs nothing extra, because the harness already reads every 100 ms.

### 5.2 With EB1–EB5 (what they cover, and what this can learn that they cannot)

**What EB1–EB5 cover (from the EB critiques).**
- Fast-weight maps written every frame, with a yield and exact elapsed-time decay (EB1; EB3 with late writes of lived futures).
- A store of lived moments read by masked softmax (EB2).
- A store and a map joined by learned replay (EB4).
- A stable two-seat selective SSM with a plastic surprise map (EB5).
- All step on the 100-ms grid; all write (or store) every frame; none has a trained density over event times.

**What EC4 can learn that they cannot.**
1. **A calibrated continuous-time hazard of each learned unit of each person changing next, at native resolution**, as part of what the state is trained to carry.
   - EB1–EB5 meet timing only as the harness's 100-ms Bernoulli channels, and only through the shared decoder.
   - The point-process term itself can be added to any of them as a head with a time-offset input (§7.3 A7). What it cannot give them is input events timed inside a frame.
2. **Separate persistence through stillness and through activity.**
   - EB designs decay by elapsed time and write at every frame (with an error-driven gain), so a still stretch still writes small corrections and still decays per frame.
   - In EC4 a still stretch writes nothing; what survives it is set by δ and ε, and what survives activity by the gates f and f̄, per event content.
3. **Per-event timed after-effects.**
   - One event sets when its own effect peaks and how long it lasts (δ_{i+1}, o_{i+1}, the c → c̄ relaxation through tanh), with no further input.
   - EB1 and EB3 maps decay monotonically.
   - EB3's late write has fixed delay bins.
   - EB5's complex modes oscillate at learned frequencies, but they are not set per event.
4. **Exact invariance to tick rate and jitter, and live cost proportional to what happens.**

**What EB1–EB5 can learn that EC4 cannot.**
- Many separate lived associations retrievable by content: the maps (EB1, EB3, EB5's W) and the stores (EB2, EB4).
- Writing what actually followed a moment into the state (EB3's late write, EB2's and EB4's lived futures). EC4 learns what follows only through its weights, by the forecasting gradient. Live, its state can hold only what its gates choose to keep in 240 cells per seat.
- For months of living this is a real limit, stated plainly, and the reason for the join below.

### 5.3 Joins the critics may want (each three lines; proposed, not adopted)

- **J-E (event clock under the map).** EB3 (or EB1) with writes only at EC4's events and its exact decay between them. It keeps the map's capacity and EC4's sparsity and rate invariance. It drops the two-level flow and the nonlinear jump. Lines: map, yield, read; the intensity head is a projection of the read.
- **J-M (a map as the target).** Replace the vector target c̄ by a matrix C̄ ∈ ℝ^{D × d_q}, written at events by a delta rule, C̄_{i+1} = C̄₀ + e^{−ετ}(C̄_i − C̄₀) + ῑ ⊙ (z − C̄_i q) qᵀ. The flow then relaxes toward C̄_i q_i. It is still closed form, because q_i is fixed per interval.
  - Content-addressed settling: where the state goes after an event is read from a lived map by that event's key.
  - Lines (1)–(3) keep their form. Cost grows by D · d_q.
  - The bolder variant. It is listed for CCEC1 to check, not designed further here.

---

## 6. Ingredients, cited to the X-files, and what was left out

| Ingredient | Where it is in EC4 | X-file (and its report) |
|---|---|---|
| point-process likelihood of events given both histories | L_pp; intensity heads on both seats. **Changed:** I29's named onset list is replaced by learned units | X2 I29 (Report 54 AF3; Report 52) |
| event-gated write | the jump (2)–(3) happens only at unit changes. **Changed:** the event is a frozen learned unit change, not a learned sigmoid detector, so the event cannot be chosen by the loss | X2 I9 (Reports 35, 39) |
| elapsed-time step; a gap is one step | the closed-form flow (1) over any τ, including gaps | X3 B7 (R79, R80, R122–R125) |
| learned forgetting hazards, log-spaced | δ per event (state- and content-dependent), ε per cell (static, log-spaced initialisation) | X3 B5 (R77, R78, R80, R81, R98) |
| forgetting by competition, not by time | the gates f and f̄ forget per event; δ and ε per time | X2 I12; X2 I20 (Report 52 range) |
| write by innovation (dN − λ dt) | Λ̂ as an input to the jump (§1.4); not as a drift | X3 B1 (R123–R125, R87) |
| presence as a point of the domain | no events and no compensator over unobserved time; mask bits in content | X3 B8 (R73, R77, R120, R121) |
| hazard read for timing | the intensity read; R3-hazard (§8) | X3 C3 |
| one law for both people, two seats | tied seats, role-relative marks | X2 I2; X1 S2; X3 A8 |
| multi-horizon likelihood of both people, bottleneck | EB6 harness | X3 D1, D3; X1 T1 |
| affect as reads of the operation | evaluation reads only: Λ̂, the jump size ‖c_{i+1} − c(t_{i+1})‖, the target move ‖c̄_{i+1} − c̄_i‖ | X3 C4 |

**Left out deliberately.**
- A general neural ODE flow (it needs a solver; the closed form is kept).
- A drift driven by the intensity (the compensator as dynamics, not input), which breaks the closed form.
- Continuous-mark mixture densities (Jia and Benson), because the harness already scores content.
- Hand Hawkes kernels.
- Attention over events (THP), which is kept as a baseline.
- Any map or store, because of the three-line limit (see the J-E and J-M joins).
- The yield (X1 U2), for the same reason.
- Mimi codes as events: they change every 80 ms, so they are not sparse. An arm could use codebook-0 changes.
- κ's coded turn one-hots inside the core (CCEB3 G4). The core sees voice-unit changes at 10 ms instead.

---

## 7. Implementation

### 7.1 Stage 0 (once)

1. **The native event table** (CPU, hours, in parallel over shards; with EB6's cache build):
   - voice hops, video frames and STT emissions per interaction;
   - the live-rebuilt utterances (EB6 §3.2).
2. **Tokenizers** (≈ 1 GPU-hour, on 2 % of train sessions):
   - causal Conv1d encoders plus vector quantisers (K_v = 32, K_f = 64);
   - trained to reconstruct the native sample, with commitment loss and a temporal-coherence term (the next sample's unit predicted by straight-through).
   - `unit_rate` (a tokenizer setting, not a switch) is chosen to give about 2–6 unit changes per second per person per modality. The measured rates are reported.
   - The tokenizers are then frozen and applied to all interactions, which writes (t, person, modality, unit, content index).
3. **Leak test of the event table**, alongside EB6's: perturb every native sample after time t and check that the events at or before t are bit-identical. This catches a non-causal kernel or a timestamp that reads ahead.

### 7.2 Forward pass (one chunk; shapes; ≤ 30 lines)

```
# ev: t[B,E] f64, p[B,E] (0 her,1 him), m[B,E], k[B,E], v[B,E,64]; reads: tr[B,R] (processed steps), cells for L_pp
# S: c,cb,d,o [B,2,D] (seat 0 = her), tl [B] last event time; params as in §2
def flow(S, tau):                                              # eq (1), both seats, tau [B,...]
    a = (S.d - eps) * tau
    return cb0 + exp(-S.d*tau)*(S.c-cb0) + S.d*tau*phi(a)*exp(-eps*tau)*(S.cb-cb0)
def read(S, tau): return S.o * tanh(flow(S, tau))             # h [B,2,D]
hist, logl = [], []
for i in range(E):                                             # sequential over events, both seats batched
    tau  = obs_clock(ev.t[:,i] - S.tl, gap=ev.gap[:,i])        # absence_clock on gap intervals (config)
    cm   = flow(S, tau); h = S.o * tanh(cm)                    # left limits at t_i   [B,2,D]
    lam  = intensity(h)                                        # [B,2,2*97] self/other marks
    logl.append(log(lam.gather(mark_index(ev,i))))             # scored marks only (resume masked)
    Lhat = gauss_legendre3(lambda s: group_sum(intensity(read(S, s))), 0, tau, observed=ev.obs[:,i])  # [B,2,8]
    x    = E[k_role(ev,i)] + V[ev.m[:,i]](ev.v[:,i])           # role-relative mark + content [B,2,64]
    u    = cat(x, h, h.flip(1), log1p(Lhat))                   # [B,2,64+2D+8]
    f,io,fb,ib,o = sigmoid(Wg(u)).chunk(5,-1); z = tanh(Wz(u)); d = eps + softplus(Wd(u))
    io, ib = gate_configs(io, ib, ev, i)                       # self_write, k4_reading (§8); 1 by default
    c  = f*cm + io*z                                           # eq (2)
    cb = cb0 + fb*exp(-eps*tau)*(S.cb-cb0) + ib*z              # eq (3)  (partner_drain applied on gap tau)
    S  = State(c, cb, d, o, ev.t[:,i]).where(ev.valid[:,i], S); hist.append(S)
H   = stack(hist, 1)                                           # post-event states [B,E,...], checkpointed per 64 events
j   = searchsorted(ev.t, tr) - 1                               # last event before each read
r   = read(H[j], tr - H.tl[j])[:, :, 0]                        # her seat: r [B,R,D] -> EB6 (W_z, D, H1 skip)
lc  = intensity(read(H[jc], tc - H.tl[jc])).sum(-1) * 0.1      # one jittered time per observed cell [B,C,2]
L_pp = -(sum(logl) masked) + (lc * cell_observed).sum()        # §3.2, per 0.1 s observed
```

### 7.3 Training recipe and baselines

**Recipe.**
- **Streams:** EB6's iterator: chained sessions, random order, sampled gap steps (here gap *intervals* of δt_gap, with no events), random role per epoch. Harness v2 amendments throughout.
- **Chunks: 60 s of stream time** (EB6's 600 processed steps), the same truncation in seconds for every arm and for the dense nesting arm (H5).
  - Events per chunk are padded to E_cap, the 99.9th percentile measured in stage 0 (expected about 1,000–1,500).
  - State carried across chunks and detached.
  - Activation checkpointing every 64 events.
- **Batch and optimiser:** B = 256 streams; AdamW with EB6's common settings; fp32 for the flow, the exponentials and the log-intensities, bf16 for the gate products.
- **Initialisation:**
  - b_δ so that 1/δ spans 0.1–10 s;
  - ε̃ log-spaced from 10 s to 30 days, excluded from weight decay (it is not trainable at the slow end; reported);
  - s_k and the intensity biases set to each mark's empirical rate.
- **Memory:** about 13 KB saved per event per stream. At B = 256 and 1,200 events that is about 4 GB before checkpointing, under 1 GB after.
- **Throughput** (estimates, not measurements):
  - about 2.2·10⁸ events per epoch / 256 ≈ 8.5·10⁵ sequential steps, at 3–8 ms each (compiled, CUDA graphs): **0.7–1.9 h per epoch**;
  - the dense arm A0: 0.4–1 h;
  - A1: 1–2.5 h.

**Baselines and arms** (the nesting baseline first, per EB6 §6.5).

| Arm | What changes | Tests |
|---|---|---|
| **A0, dense (nesting baseline)** | every processed 100-ms step is an event, its content E_in of the frame. The same three lines and gates. Native events off. Frame-rate dropout as EB6 | whether an event-time state beats the same operation on the 100-ms grid |
| A1, dense + native | A0's frame events plus the native unit events | the value of sub-frame input timing alone |
| A2, ε = 0 | exactly Mei–Eisner's continuous-time LSTM (two seats) | the slow target relaxation, by carry gain over gaps |
| A3, one seat | one joint state, D = 340 (matched parameters), marks with person bits | two tied seats against one dyad state |
| A4, `compensator_input` off | Λ̂ removed from u | whether "expected and not come" in the jump matters (contingency gap) |
| A5, linear jump | gates from x only, o constant: an event-driven selective SSM, scannable | the nonlinear gated jump |
| A6, η_pp = 0 | no point-process term | whether the term helps L_pred |
| A7, point-process head on others | GRU and EB3 (from EC1) with an intensity head λ(t_k + s) = head(r_{t_k}, s) | whether the gain is the state or the objective |
| general | EB6's GRU, Mamba-2, Gated DeltaNet, Transformer-XL control, whole-session Transformer; optionally an event-level THP-like Transformer as the recall upper bound | — |

**Pre-registered predictions** (checked as written, no rewording afterwards).
- **P1:** EC4 ≥ A0 on L_pred at 2–30 s, k ≥ 2, within the decision margin. Strictly better on frame-rate robustness (exact invariance). Possibly worse at 0.1–0.3 s on face channels, where drift inside a unit is lost; that is the cost of sparsity.
- **P2:** A1 < A0 in timing nats at 0.1–0.3 s and in L_pp at native resolution. If not, sub-frame input timing carries nothing the frame shares did not.
- **P3:** A2 has a lower carry gain than EC4 across sampled gaps of 10 min or more.
- **P4:** A4 has a smaller contingency gap (shifted partner) than EC4.
- **P5:** A7's point-process head closes less than half of the gap between GRU and EC4 on L_pp. If it closes more, the objective and not the event state carries the result, and that is reported as such.

**Gate and budget.**
- The EB6 gate: stable, competitive, and alive. For EC4, "alive" means the share of jumps with ‖c_{i+1} − c(t_{i+1})‖ > 0.01 is neither 0 nor 100 %, and the spread of δ across events is neither collapsed nor saturated.
- The EC4 lineage adds about 3 GPU-hours (stage 0) + about 8 (gate: EC4, A0, A1) + about 6 (one full epoch each of EC4 and A0) + about 4 (A2–A7 at gate scale).
- Total about 20 GPU-hours, inside EB6's plan if it goes forward.

---

## 8. Configurations (nothing decided), handles, and the standing checklist

| Configuration | Range | What it touches | Training default |
|---|---|---|---|
| `k4_reading` | as trained; no-write (his face and voice events have ι = ῑ = 0 and f = f̄ = 1 in her seat, and his seat's h is withheld from her gates; they remain scored targets); shadow (handles from a run without them) | K4 | sampled per stream 0.5 / 0.25 / 0.25 (as EB6) |
| `w_other_face` | 0 or 1 on his face, head and voice groups in L_pred, and on his face and voice marks in L_pp | K4's reading for training | 1, both reported separately |
| `self_write` | factor ∈ [0, 1] on ι, ῑ for her own events in her seat | ϑ_N | sampled uniform per stream |
| `absence_clock` (own.time) | τ over gap intervals: raw, warped, stopped | how her whole state ages while nobody is observed | raw τ, with gaps sampled per harness v2 |
| `partner_drain` (mourn.drains) | an extra factor e^{−κ_d τ_gap} on his seat's lived deviations (c − c̄₀, c̄ − c̄₀), and optionally her seat's | content specific to him | none (κ_d = 0) |
| `innovation_bound` | the clip on standardised event content (EB6's [−8, 8] normalisation clip, moved into this row per CCEB3 G3) | the singular evening | tracker-glitch level; ∞ allowed |
| handle wiring | none, or R1-habit, R2-code, R3-hazard | `send_snippets`, K9, Q36 | none |
| `own_privileged` | off or on (her intended event times in place of her rendered ones) | M10 | off |

**Training settings (not switches):** D, K_v, K_f, `unit_rate`, E_cap, η_pp, `compensator_input`, `offline_marks`, chunk length, B, and the ε initialisation range.

**The standing checklist.**
- **Two absence rows.** `own.time` and `mourn.drains` are two separate rows (`absence_clock`, `partner_drain`). Neither is set.
- **The singular evening.**
  - One event can move the target c̄ with ῑ ≈ 1. With a small ε it then persists until later events overwrite it. So a single moment can be kept with no added device, and nothing forces it to be.
  - The only fixed bound on its size is tanh on the read and the content clip, which is in the `innovation_bound` row (CCEB3 G3). Any data clip follows that row.
- **K4 and ϑ_N** are configurations sampled in training.
- **Handles** (EB6 §7.2; none wired):
  - **R1-habit:** the draft scored by the decoder's words head from her code.
  - **R2-code:** snippet relevance by overlap of her code at the line's time and now.
  - **R3-hazard,** here directly from the state: her seat's integrated intensity of her own voice-unit events over the next 0.5 s, a closed-form integral of the read.

  A draft score by its forecast effect on him (`seek.forecast`, L27) is the operator's and is not proposed. No fixed text for Claude is proposed. Claude never sees a number from this state (Principle 4).

---

## 9. Risks, each with a repair

1. **The units flicker,** so events approach the native rates (100 Hz voice), the sparsity is lost, and cost grows 5–10×.
   - *Repair:* the temporal-coherence term and `unit_rate` in stage 0. Rates are measured and reported before any training. If the voice rate stays above 10 Hz per person, use a coarser voice hop (20 ms) for the tokenizer. That keeps sub-frame timing at 20 ms.
2. **Drift inside a unit is invisible to the state,** so near-horizon face L_pred is worse.
   - *Repair:* each event carries its continuous content. K_f is a setting. A1 bounds the loss. P1 names it in advance.
3. **The point-process term dominates or collapses** (very frequent marks; λ for rare marks driven to 0).
   - *Repair:* per-mark scale s_k and bias initialised to empirical rates; η_pp chosen on A0 by the 1 % rule; L_pp reported per modality group.
4. **Sequential cost.** This is an LSTM over events, not scannable.
   - *Repair:* compile with CUDA graphs. A5 is the scannable fallback if the gate shows time is the binding constraint.
5. **ε at day scales cannot be trained on Seamless.**
   - *Repair:* log-spaced initialisation with no weight decay. The carry gain is reported against the sampled gap range. What happens over real absences is the `absence_clock` and `partner_drain` rows, not a trained claim.
6. **The equation count,** if Λ̂'s quadrature is counted as a line.
   - *Repair:* `compensator_input` off (A4 is then the design). Three lines in either reading.
7. **Fairness of inputs.** EC4 sees native timing that grid entrants do not.
   - *Repair:* A1 gives the dense arm the same native events. A7 gives grid entrants the same objective. Results are reported both ways.
8. **The tokenizer's units become an implicit naming.**
   - *Repair:* units are fitted only to reconstruct signals and are never inspected to define anything. CCEC3 may audit that no unit is chosen, merged or labelled by hand. K is a setting.
9. **A capacity limit for months of living** (a 240-cell vector per seat).
   - *Repair:* none inside three lines without a map. J-M and J-E (§5.3) are the joins to judge.

---

## Summary

- **The three equations:**
  - (1) a closed-form two-rate relaxation, c(t) = c̄₀ + e^{−δτ}(c_i − c̄₀) + δτ φ((δ − ε)τ) e^{−ετ}(c̄_i − c̄₀);
  - (2) the fast-cell jump c_{i+1} = f ⊙ c(t_{i+1}) + ι ⊙ z;
  - (3) the target-cell jump c̄_{i+1} = c̄₀ + f̄ ⊙ e^{−ετ}(c̄_i − c̄₀) + ῑ ⊙ z.

  Read h = o ⊙ tanh c(t); intensities λ_k = s_k softplus(w_kᵀh/s_k). These are Mei and Eisner's continuous-time LSTM with a slow, learned relaxation of the target, run in two tied seats over the dyad's events. About 223 characters, slightly shorter than EB5 (234).
- **Events:** changes of frozen, learned, unnamed units of each person's live voice (10 ms) and face (about 33 ms), live recogniser emissions and live utterances, at native time.
- **Size and cost:** ≈ 1.0 M core parameters; about 7.7 KB of live state for both seats; about 1.8 M multiply-adds per event, about 3 M per 100 ms at about 15 events per second, nothing while nothing changes; about 0.7–1.9 GPU-hours per epoch; the lineage about 20 GPU-hours.
- **Objective:** EB6's harness loss (v2) plus an exact marked point-process likelihood of both people's events from both seats, with a stratified Monte Carlo compensator over observed time only. Gaps are censored.
- **Plainly:**
  - An event-time state carries no information a 100-ms state could not, except the timing and order of input events inside a frame (voice at 10 ms, video at 33 ms).
  - What it changes: only changes write; persistence through stillness and through activity are learned separately; each event sets its own timed after-effect; rate invariance is exact; cost follows events.
  - The dense arm (A0) and the dense-plus-native arm (A1) decide whether any of that matters.
- **Gives up:** content-addressed capacity (maps and stores). The joins J-E (EB3's map written at events) and J-M (a lived map as the target the state relaxes to) are left for the critics.
