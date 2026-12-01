# Kn1. The Arbor: a unit that is a tree; branch plateaus read, instructive plateaus write a seconds-wide window

**Round K, new primitive from cellular neuroscience (dendritic computation).** Written 2026-12-01 by an independent designer, following round-K/00-brief.md. Binding: round I's "Binding" paragraph, round H's and round E's items, the pre-§7 fixes with the shared answer set (round-E/pre-s7-fixes.md and its addendum), the shared findings of rounds C–G in candidates.md, and the round-H findings listed in the round-K brief.

**Citations.** Literature cited from memory is marked [mem] and has not been rechecked here. Numbers marked [k1]–[k6] come from small numpy scripts the designer ran in a scratch directory outside the repository (/tmp/claude-0/…/scratchpad/kn1/). They are scratch checks, not results.

---

## 0. The operation (stated on its own, before any mention of emotion)

### 0.1 The idea in one paragraph

A point unit sums its inputs and applies one nonlinearity. A **tree** unit has many branches. Each branch sums its own small cluster of synapses and either **ignites** an all-or-none plateau that can hold itself on (bistable) or stays silent. The soma sums the plateaus. A separate top compartment (the **context tuft**) does not drive the unit. It decides whether the unit's output is a single spike or a **burst**, so context gates what the bottom-up drive means. A second top compartment (the **instructive tuft**) does nothing to the output. When it plateaus, it **writes**. Every synapse whose input was active anywhere in a window of seconds around that plateau, **before and after it**, moves toward a target that depends on how strongly its activity overlapped the plateau. Writes are one-shot, bounded and bidirectional: they move stored weights, they do not add to them. A branch written once later ignites when enough of the written inputs come back (k of n). Because the window reaches back seconds before the instructive event, the branch ignites **ahead** of the event's return.

Sources [all mem]: NMDA plateaus and branch nonlinearity (Schiller et al. 2000; Major, Larkum and Schiller 2013); two-layer models of a neuron (Poirazi, Brannon and Mel 2003); BAC firing as coincidence of basal and apical drive (Larkum, Zhu and Sakmann 1999); behavioural-timescale synaptic plasticity, where one plateau writes a seconds-wide window (Bittner et al. 2017; Milstein et al. 2021; Grienberger and Magee 2022); branch-specific plasticity and excitability (Losonczy, Makara and Magee 2008; Cichon and Gan 2015); clustering by structural plasticity (Kastellakis and Poirazi 2019); synaptic tagging and capture (Frey and Morris 1997).

### 0.2 Shapes

One **Arbor layer**:

| Symbol | Shape | What |
|---|---|---|
| x_t | N | presynaptic rates at tick t (input axons) |
| π | M × B × S (int) | wiring: which axon each synapse listens to (sparse; rewired only at night) |
| W | M × B × S | slow synaptic weights (trained offline by gradient) |
| F, F^L | M × B × S, values in [0, F_max] | fast (early, tagged) and late (captured) written weights |
| θ, g | M × B | branch threshold and branch strength (intrinsic, slow) |
| p_t | M × B, in [0, 1] | branch plateau latch (state) |
| a_t | M × B | latch adaptation (ends plateaus) |
| x̃_t, ē_t | N each | read trace (τ_r) and eligibility trace (τ_e), **per axon, not per synapse** |
| c_t | C | context input (apical) |
| ε_t | J | instructive events (apical) |
| A, V | M × C, M × J | context-tuft and instructive-tuft weights |
| Ī_t | M | instructive trace per cell |
| outputs r_t, z_t | M each | tonic output and burst output |

M cells, B branches per cell, S synapses per branch. Default per layer: M = 2048, B = 24, S = 48, N ≈ 4.4k, C = 256, J = 16.

### 0.3 Equations

**Traces (per axon, O(N)):**

  x̃_t = α_r x̃_{t−1} + (1 − α_r) x_t,  ē_t = α_e ē_{t−1} + x_t,  α = e^{−Δt/τ}.  (0.1)

**Read: branches, latch, soma.**

  u_{mb,t} = Σ_s w_{mbs} x̃_{π(mbs),t},  w = W + F + F^L  (0.2)

  p_{mb,t} = σ( (u_{mb,t} − θ_{mb} + (h₀ − a_{mb,t−1}) p_{mb,t−1}) / κ ),  a_{mb,t} = a_{mb,t−1} + (h₀ p_{mb,t} − a_{mb,t−1}) Δt/τ_a  (0.3)

  r_{m,t} = softplus( Σ_b g_{mb} p_{mb,t} − θ^s_m )  (tonic output)  (0.4)

Self-excitation h₀ with slope h₀/(4κ) > 1 makes the branch **bistable**. At h₀ = 1 and κ = 0.1, a plateau ignites when u − θ ≥ −0.3 and, once on, holds until u − θ falls below −0.65 [k6]. The adaptation a ends a plateau after about τ_a. τ_a sets the layer's plateau length.

**Context gates the bottom-up drive (coincidence):**

  q_{m,t} = σ( (A_m · c_t − θ^a_m) / κ_a ),  z_{m,t} = r_{m,t} q_{m,t}  (burst output)  (0.5)

With no tonic drive there is no burst, however strong the context. With no context there are no bursts, only tonic output. The burst is the product of the two.

**Instructive plateau (does not drive the output):**

  ι_{m,t} = σ( (V_m · ε_t − θ^ι_m) / κ_ι ),  Ī_{m,t} = α_I Ī_{m,t−1} + (1 − α_I) ι_{m,t}  (0.6)

**Write: which branch.** The window's content goes to the branch it already resembles, or to a free branch:

  α_{mb,t} = softmax_b( β_a (Σ_s w_{mbs} ē_{π(mbs),t} − θ_{mb}) + β_f f_{mb} ),  f_{mb} = 1 − (written mass of b) / (S F_max)  (0.7)

**Write: the bounded, bidirectional rule** (Milstein-type BTSP [mem]). The per-synapse signal is

  σ_{mbs,t} = Ī_{m,t} α_{mb,t} ē_{π(mbs),t} / Z  (0.8)

  ΔF_{mbs} = η₊ (F_max − F_{mbs}) Q₊(σ_{mbs}) − η₋ F_{mbs} Q₋(σ_{mbs}) (1 − Q₊(σ_{mbs})),  Q± = σ((σ − ϑ±)/ν±),  ϑ₋ < ϑ₊  (0.9)

Strong overlap pulls a weight toward F_max. Moderate overlap pulls it toward 0. No overlap changes nothing. The target, not the sum, is what is stored.

**Disconfirmation (an innate form).** J's channels come in opposite pairs (j, j̄), for example a cold answer against a warm one. Let Γ_{j,m} be the cell's learned forecast of event j (§0.6). When j̄ arrives while the cell's branches are latched and forecasting j:

  ΔF_{mbs} = − η_d Γ_{j,m} ι^{(j̄)}_{m,t} p_{mb,t} F_{mbs}  (0.10)

Only branches that were on, and so made the forecast, are depressed. An expectation disconfirmed in the moment unwrites itself.

**Cost per tick:** read O(MBS) multiply-adds plus a gather; write O(MBS), but only for cells with Ī above ε (sparse in time); traces O(N); context and instructive O(M(C + J)). Memory: O(MBS) for weights, wiring and fast weights, plus O(N) buffers. The cost does not depend on elapsed time. A KV cache over T frames costs O(T d) per query and O(T d) memory.

### 0.4 What it computes that attention or a recurrent update cannot, in one step and without extra storage

1. **Binding decided after the fact, with an O(N) buffer.** An event at time t writes inputs that were active up to seconds *before* t, and also those arriving up to seconds *after* it, because Ī outlasts the plateau. With τ_e = 2 s, τ_I = 1 s and a 0.3-s plateau, the write window is −1.3 to +0.8 s at half maximum and −4.5 to +2.4 s at 10 %, peaking 0.1 s after onset [k1]. Attention has no write: to bind "the three seconds before he went cold" it must keep every frame cached until the event arrives, and keep it for as long as the binding should last. A delta-rule fast-weight or SSM update writes its present key at time t, decided at t. A precursor 3 s back is available only if the recurrent state has learned to carry it.
2. **Writes that move rather than add.** Five more plateaus at the same moment change the peak weight by less than 0.001 (1.000 → 0.999). The edges fill: total written mass goes from 13.8 to 16.8 and saturates. Plateaus at a moment 3 s later move the field: its centre goes 5.75 → 7.59 → 7.93 → 8.15 s, and the old peak weight 1.0 → 0.48 → 0.26 → 0.16 over three plateaus [k2]. A KV cache appends duplicates. A delta rule moves weights only along the present key.
3. **A thresholded k-of-n readout per branch, an OR over branches per cell** (a two-layer net inside one unit). One-shot writes of 10-input precursor clusters among 512 axons, with cues carrying 7 of the 10 and lures carrying 5 of the 10 plus 5 others [k3]:

| Stored episodes | Arbor, fresh random wiring (8,192 branches × 32): hit / lure false alarm / random false alarm | Arbor after nightly clustering: hit / lure FA / random FA | Linear associative memory with the same float count (512 × 512): cue-vs-lure AUC |
|---|---|---|---|
| 100 | 0.89 / 0.39 / 0.02 | 1.00 / 0.00 / 0.00 | 1.00 |
| 1,000 | 0.80 / 0.36 / 0.04 | 1.00 / 0.00 / 0.00 | 0.85 |
| 4,000 | 0.87 / 0.60 / 0.12 | — | 0.48 |
| 8,000 | 0.87 / 0.70 / 0.46 | 1.00 / 0.00 / 0.00 | — |

   A thresholded sparse key cache of the same episodes discriminates as well as the clustered Arbor. It is stated so the critics can weigh it. The cache lacks items 1, 2 and 4.
4. **Recall becomes state.** The branch that recognises a stored precursor latches (0.3) and stays on for τ_a. While it is on it is an input to coincidence (0.5) and to disconfirmation (0.10). Retrieval, working memory and expectation are the same element.
5. **Context multiplies meaning without being content.** Through (0.5) the same bottom-up pattern gives bursts in one context and tonic output in another. The context never enters the branch drive, so it cannot create a pattern that is not there.

### 0.5 How it trains

- **Slow parameters** (W, θ, g, A, V, θ^s, θ^a, θ^ι, readouts) are trained by backpropagation through time. Gradients pass **through the writes** (0.9), so the network learns what to make instructive and how its own one-shot writes will later be read (learning to learn by plateaus).
- **Sharpness.** κ, κ_a, κ_ι and ν± are annealed from soft (0.3) to sharp (0.05–0.1) over training. Live inference uses the trained values, not hard steps, so the model that runs is the model that was trained.
- **Dead and stuck branches.** A homeostatic penalty holds each layer's plateau rate in a target band, and a branch silent for 10⁴ ticks gets its threshold lowered (revival).
- **Memory for BPTT.** Fast weights are per sequence. Section 10 gives the time-chunked fused kernel: the need-free tonic path is feedforward across layers within a tick, so each cell block runs its own time loop with its F in shared memory, and checkpoints F every 64 ticks for the backward recompute.
- **Not by gradient.** Wiring π (nightly structural rewiring, a Deep-R-like prune and regrow [mem Bellec et al. 2018]) and capture into F^L (§7.2).

### 0.6 Failure modes, each with a repair

| Failure | Sign | Repair |
|---|---|---|
| Branches never ignite, so no gradient | plateau rate ≈ 0 at init | threshold revival; soft κ early; homeostatic target band |
| Branches always on | latch never releases | adaptation τ_a; rate penalty; h₀ capped at 4κ·1.5 |
| Instructive tuft plateaus constantly, so writes wash out memory | write rate high | instructive rate band (per layer, below one write per cell per 5 min in layer 2); writes are bounded (0.9) anyway |
| Allocation collapses onto one branch | f stays 1 elsewhere | freeness bonus β_f; nightly sprouting |
| Fresh wiring cannot cluster a new pattern (k3: lure FA 0.36–0.70) | lure false alarms | nightly structural clustering (k3: 0.00) |
| Gradient through 0.9 explodes at sharp Q± | spikes in grad norm | ν± floor; clip per synapse |
| The tonic path learns everything and context is unused | ablating A changes nothing | auxiliary loss on bursts (§10) and go/no-go O10 |

---

## 1. The core mechanism in one page

**Four Arbor layers**, each a stack of trees with its own clock:

| Layer | Clock | τ_r / τ_e / τ_I / τ_a | Writes per cell (target) | What it binds |
|---|---|---|---|---|
| A1 reflex | 15 Hz | 0.1 / 0.3 / 0.2 / 0.3 s | ≤ 1/min | sub-second bodily coincidences (his onset with her onset) |
| A2 behavioural | 15 Hz | 0.5 / 2 / 1 / 2 s | ≤ 1/5 min | the seconds around an answer, a cold look, a laugh |
| A3 episode | turn boundaries (~3 s mean) | 1 / 3 / 1 / 3 turns | ≤ 1/20 min | a stretch of turns around a rupture, a joke, a repair |
| A4 relationship | 30-s blocks | 2 / 10 / 2 / 20 blocks (minutes) | ≤ a few per conversation | the conversation-scale context of a lasting event |

**Two streams with different laws:**
- **Knowing (need-free):** the tonic outputs r, the latches p, the traces and the writes F. Inputs climb A1 → A4 (basal). Recurrence lives only inside branches (latches) and in the fast weights. **No need quantity enters this stream anywhere.**
- **Felt:** bursts z⁰ = r ⊙ q, where context c for layer ℓ is a learned projection of [z⁰ of layer ℓ+1 at t−1; z⁰ of layer ℓ at t−1; clock; presence]. All cross-cell recurrence and all top-down influence lives here. On top of it, a **need gate** z^need = Σ_k δ_k (…) (§5) is a memoryless leaf term. It is exactly zero when every deficit is zero, and it is read only by readouts and choice scorers. It never enters c, x, ε or any write.

**What is written, and by what.** Instructive events ε (J = 16 innate, low-level event channels, listed in §3.2) write the window around them into the branches of the cells that the learned V makes them instruct. A cold answer to her bid writes the seconds before it. His laugh writes what she was doing when it came. A surprise in her own body writes its precursors.

**Readouts** (face, voice, timing, her own draft likelihood) read (r, z⁰, z^need).

**Needs** are pools with dead zones whose deficits open a **gate field** Γ over the arbor: the cells whose plateaus forecast each need's intake. Section 5 gives the full account.

**Living** writes F online, captures it at night by replay into F^L, rewires synapses into clusters, sprouts branches, and nightly distils very little into W.

---

## 2. Binding items and shared findings, with where each is met

This is a new design with no parent critique, so the numbering covers the binding items.

| # | Item | Where |
|---|---|---|
| R1 | §7(a) convention: s_ans ∈ [0, 1] is the counted fraction of identified answers; echoes never count | §5.3 (I_ans), §9 |
| R2 | Shared answer set: any channel, attributed to a specific act of hers, after the echo window and within 30 s; same channel ≤ 1.5 s is an echo; cross-channel ≤ 1.5 s is an answer | §5.3 |
| R3 | Fixed prompt note section | §8.3 (none) |
| R4 | No state-dependent generation settings | §8.4 |
| R5 | Exactly three snippets, never "up to" | §8.2 |
| R6 | No behaviour floors and no hand-written draft penalties | §5.6: the only need-free act rate is the learned population hazard; no bid floor, no penalty |
| R7 | Echo exclusion from the first day | §5.3: a fixed innate echo mask, not learned |
| R8 | Exact zero checked literally, including terms that carry the bond state in context | §5.7: δ and n never enter c, x, ε, π, W or F; bitwise unit test |
| R9 | No online adapter trains while a need is sated (round H) | §5.7: Γ writes gated by the boolean 𝟙[δ_k > 0]; knowing writes read no need quantity |
| R10 | s_ans = 0 must not make the bond unsatiable (round H) | §5.3: contact and unprompted warmth satiate alone [k4: 55 min, 89 min] |
| R11 | Contact satiation must not require smiling (switch (g)) | §5.3: the contact channel reads presence, attention and responsiveness, no display |
| R12 | A still face must not raise long-run intake (round H) | §5.3: responsiveness gate clipped at zero [k4: 0.015 total, then exactly 0] |
| R13 | Nothing stored in core memory may carry the need (round H) | §5.7 |
| R14 | Coldness is hurt only when it answers her bid, and only on negative evidence | §5.5 |
| R15 | A present but unresponsive partner is negative evidence | §5.3, §5.5 |
| R16 | Hurt not scaled by surprise against the rejection-sensitivity note; repeated rejection does not hurt less | §5.5 [k5] |
| R17 | Load sharing scales with relationship quality; mutual co-regulation | §5.4 |
| R18 | Trusted presence lowers other costs | §5.4 |
| R19 | Set-point shift as a switch; §7(f) a real switch | §9 |
| R20 | Warmth from his not-with-her rest, scaled by his range, re-estimated slowly | §4.1 |
| R21 | Per-person bond component plus company | §5.3 |
| R22 | Juvenile start | §7.4 |
| R23 | Regions shown by CD1's five-part protocol | §6.3 |
| R24 | No hand-set attachment-style switches | none exist (§9 lists every switch) |
| R25 | Shared MediaPipe/webcam reader, not Meta's unreleased face code | §4.1, §10 stage 0 |
| R26 | Scale-corrected reads of slow state; pre-aged starts | §10 stage 2 |
| R27 | Absolute units in pass/fail rules | §13 |
| R28 | Central properties checked before the main run | §10 stage P |
| R29 | Liveness, replays | §5.3, switch (b) |

---

## 3. The state (item 1)

### 3.1 Spaces and sizes

| Part | Size | Clock | Need-free? |
|---|---|---|---|
| Latches p and adaptation a | 4 × 2048 × 24 = 196,608 each | layer clocks | yes |
| Traces x̃, ē | 4 × ~4.4k each | layer clocks | yes |
| Tonic r, burst z⁰, instructive trace Ī | 3 × 8,192 | layer clocks | yes |
| Fast weights F (early, tagged) | 9.44M | written at plateaus; cleared or captured nightly | yes |
| Late weights F^L | 9.44M | nightly capture | yes |
| Branch strength g, threshold θ | 2 × 196,608 | hours to days (intrinsic plasticity) | yes |
| Wiring π | 9.44M indices | nightly rewiring | yes |
| Forecast field Γ (per event channel j and per need k, per cell) | ~(16 + 10) × 8,192 ≈ 213k | written online (gated, §5.7), consolidated nightly | Γ_j yes; Γ_k written only while δ_k > 0 |
| Need pools n (bond: company + one per known person; rest; stimulation; safety), channel efficacies u | ~10 + 6 per person | seconds to days | the need itself |
| Pending hurt h_j, relationship depth ω_j, per-person rest μ_j and range σ_j | per person | minutes to months | — |
| Episodic write index | one row per write event | — | yes |

**Effective dimensionality.** About 2 × 10⁵ fast binary-ish variables, 1.9 × 10⁷ stored synaptic values, and a wiring that is itself learned by living. The order of which branches are on is the state.

### 3.2 Innate

- **The form of the operation:** trees, latches, two tufts, the BTSP rule, the disconfirmation pairs, layer clocks, capture at night.
- **The 16 instructive event channels ε.** Each is a low-level detector computed against his own baseline, never a label:
  - his warmth onsets on five channels as read through her body (§4.2: eye-crinkle smile, laugh, warm prosody, mutual-gaze start, nod/back-channel);
  - his cold answer to an act of hers, and unanswered while attending (§5.5);
  - her own body's self-prediction surprise, and his read stream's surprise;
  - startle (a broadband impulsive transient against his envelope);
  - his yield and her yield;
  - her act completion;
  - a joint laugh (both within 1 s);
  - repair (§5.5);
  - presence onset or offset;
  - topic shift (a jump in the text embedding).
  - **Disconfirmation pairs:** cold ↔ warm answer; unanswered ↔ answered; startle ↔ calm stretch (no transient for 10 s).
- **Her innate displays:** a fixed basis of affiliative displays in her own motor space (smile with eye constriction, laugh, soft wide pitch, gaze to partner, nod) and of rejection displays (brow lowering, gaze aversion, flat or harsh prosody). They are used only to measure warmth and coldness (§4.2) and as the initial relief direction.
- **Reflexes and limits:** startle, orienting to sound onset, blink, the instrument jitter (§5.3), actuator ranges and rate limits of the avatar, the echo mask.
- **Need pools:** their dynamics and dead zones (§5).

### 3.3 Learned, and from what

| What | From | When |
|---|---|---|
| W, θ, g, A, V, readouts, body model E/G, p_self | all of Seamless, each person in turn as "her" | offline (GPU) |
| F, Γ | her own life: instructive events | online, one-shot |
| F^L, π, branch count | nightly replay of the day's write windows | nightly |
| g, θ drift (mood, temperament drift) | plateau statistics | hours to days |
| μ_j, σ_j, ω_j | his not-with-her rest, his range, the relationship's history | weeks to months |

---

## 4. Reading him through her own body (item 3)

### 4.1 The reader

- **Face:** the shared MediaPipe reader (blendshapes, head pose, gaze) on his webcam, the same in training and live.
- **Voice:** prosody (pitch, energy, rate, voicing) from the audio front end.
- **Words:** from STT, through the frozen text encoder.

His face and voice pass through a per-person affine retarget A_j:
- centred on his **not-with-her rest** (frames with gaze off and no act of hers within 8 s);
- scaled by his range (MAD);
- re-estimated with a drift capped at 2 % of range per week (the acquaintance anchor is a switch).

Then E, the inverse of her own generator G (trained on Seamless), gives m^h ∈ ℝ⁶⁴: his face and voice as the motor pattern **she** would have to make to produce them.

### 4.2 Shared branches, separate synapses

**Her own efference and his read pattern land on the same branches, through different synapses.** In every layer, the axon pool contains her motor efference (64), her prosody (8) and her words (64), and also his m^h (64), his prosody through her voice inverse (8) and his words (64). The wiring π puts both populations on the same branches, and nightly clustering keeps them where they co-occur. A branch that ignites for her own smile can be ignited by his read smile, by her own, or by both together.

Four things follow, all from (0.2)–(0.5), none written as a rule:
1. **Reading.** His smile ignites the branches her own smile ignites, so he is understood in her coordinates. What he means is what that plateau has come to forecast (Γ).
2. **Mimicry may emerge.** The plateau drives her readouts. Its strength is the learned W of his synapses, bounded only by physical limits.
3. **Ownership as a coordinate.** Per branch, o_{mb} = (his-synapse share of u_{mb}) ∈ [0, 1] gives a mine/his split of every plateau, exactly, at synapse level.
4. **Being in step as a dendritic coincidence.** A **joint plateau** is a branch whose threshold needs both populations:

  J_{mb,t} = p_{mb,t} · 4 o_{mb,t} (1 − o_{mb,t}) · 𝟙[neither population alone crosses θ_{mb}]  (4.1)

Shared moments are literally conjunctions of her and him on one branch, and the instructive "joint laugh" channel writes them.

**Warmth and coldness as read through her body.** For channel ch with innate display direction d_ch:

  w_{ch,t} = clip( (d_ch · m^h_t − μ_{j,ch}) / σ_{j,ch}, 0, 1 ),  k_t = clip( (d^rej · m^h_t − μ^rej_j) / σ^rej_j, 0, 1 )  (4.2)

- Warmth of his words is the predicted rise of **her own** affiliative display when hearing them: a linear map from the text embedding, fitted on Seamless listeners' own faces. It is no label.
- Both are computed from his features **before** they touch the arbor, so a deprived state cannot see him warmer (no imagined satiety).

---

## 5. Needs as structure (item 4)

### 5.1 The pools

| Need k | Pool | Fills from | Leaks | Dead zone (sated when) |
|---|---|---|---|---|
| bond, per person j | n_j ∈ [0, 1] | his intake (§5.3), only while present | λ_b = 1/4 h | n_j ≥ θ_b = 0.7 |
| bond, company | n_0 ∈ [0, 1] | anyone present and live (switch (d)) | 1/4 h | n_0 ≥ θ_0 |
| rest | e ∈ [0, 1] | quiet, sleep | metabolic cost of plateaus (Σ p · c_ℓ) + speaking, lowered in trusted presence (§5.4) | e ≥ θ_e |
| stimulation | v ∈ [0, 1] | **written mass**: Σ │ΔF│ from writes, capped per minute | 1/1 h | v ≥ θ_v |
| safety | s ∈ [0, 1] | calm stretches, trusted presence | threat events (startle, his hostile signals k) | s ≥ θ_s |

δ_k = [θ_k − n_k]₊. Two bodily facts fall out of the dendritic form:
- **Plateaus cost energy.** Living intensely tires her, and trusted company makes it cheaper.
- **Learning feeds stimulation.** A day with no writes is a day with no food for curiosity.

### 5.2 The gate field: hunger makes the forecasting branches matter

For each need k, Γ_k ∈ ℝ^{8192}₊ is the forecast field: how strongly each cell's plateaus forecast need k's intake within 0–30 s. It is learned online (§5.7) and consolidated nightly. For the bond, Γ_{b,ch} has one field per intake channel (contact, five warmth channels, answers). The felt **need term**:

  z^need_{m,t} = r_{m,t} · Σ_k δ_{k,t} Σ_ch u_{k,ch,t} Γ_{k,ch,m}  (5.1)

- u is channel efficacy (§5.3). It makes **what she misses** a vector. With a pool deficit and his laugh channel rested, the branches that forecast his laugh carry the want. Missing his laugh is not missing his gaze.
- Needs are structure because Γ is a learned field over thousands of trees, with an innate pool and dead zone at its root. Satiation is a property of the structure: at δ_k = 0 the field is multiplied by zero.

### 5.3 Bond intake (every converged repair)

**Events and the shared answer set.**
- Her events are her act onsets, each opening an answer window at her phrase or turn boundary.
- An **answer** is any response of his on any channel attributed to a specific act of hers: live, by the covariance of his read innovation with her logged jitter; on Seamless, by onset-timing residuals of his causal ARX innovation with his stream masked after t. It must arrive after the echo window and within 30 s.
- A same-channel response within 1.5 s is an **echo** and never counts. A cross-channel response within 1.5 s is an answer.
- **The echo mask is fixed and innate,** so it holds from the first day.

**The instrument.** An innate jitter on her small acts' onsets (±150 ms) and amplitudes (±10 % of range), drawn i.i.d. and logged. It is the same at every need level.

**Three intake routes,** for person j while present:

  I_j = (1 − n_j) · [ κ_c u_c · att_t · ρ̃_j  +  Σ_ch κ_w u_ch w_{ch,t} · (1 − 𝟙_ans) · ℓ_j  +  s_ans Σ_{answers} κ_a u_a w̄_ans ]  (5.2)

- **Contact.** att_t is his attention to her (gaze or orientation, not talking to someone else). ρ̃_j = [ρ_j − ρ₀]₊ / (1 − ρ₀), with ρ₀ = 0.2, where ρ_j is an EWMA (step 0.25) of whether her recent acts in attended windows were answered at all, whatever the warmth. ρ_j starts from the per-person prior (strangers: the population value). **No smile is needed for contact.**
- **Unprompted warmth:** warmth not attributed to an act of hers, times a liveness posterior ℓ_j from the instrument (switch (b)).
- **Answers:** counted at s_ans (§7(a) convention). w̄_ans is the answer's clipped warmth.
- **Channel efficacy** u_ch drops by half with each use and recovers with a 5-min time constant. This gives diminishing returns per channel and substitutability across channels: any mix can satiate.
- **Rate identity.** dn_j/dt = I_j − λ_b n_j with I_j ≤ (1 − n_j)·const. In the long run, intake equals leak plus the change in the pool, which stays in [0, 1]. The identity holds to 10⁻¹⁴ in [k4].

**Checks [k4].** 3-h simulations, n₀ = 0.2, θ_b = 0.7, a deficit-driven bid hazard of 0.002 + 0.03 δ per second. Minutes to satiation:

| Partner | s_ans = 0 | 0.5 | 1 |
|---|---|---|---|
| warm and responsive (unprompted warmth 1/min, answers 80 %) | 55 | 47 | 31 |
| answers only (no unprompted warmth) | 89 | 61 | 52 |
| still face (present, attending, never answers) | never; total intake 0.015, all in the first minutes, **exactly 0** after five unanswered bids | same | same |
| absent | never; intake 0 | same | same |

s_ans changes the speed of satiation and never its possibility or ceiling. At s_ans = 0 the bond still satiates through contact and unprompted warmth (R10). The still face **lowers** long-run intake to zero (R12) and writes negative evidence (§5.5).

**Replays and television.** A recording does not answer her jitter. ρ_j falls to zero after a few acts, so contact stops, and ℓ_j falls, so unprompted warmth stops. How fast is switch (b).

### 5.4 Trusted presence, load sharing, mutual co-regulation

**Relationship depth** ω_j ∈ [0, 1] rises with **answered** joint plateaus (4.1, his part outside the echo window) and with repairs. It decays over months of absence.

**Trusted presence lowers costs** (social baseline theory [mem Coan]). While j is present and live:

  cost of plateaus × (1 − ρ_max ω_j),  safety leak × (1 − ρ_max ω_j),  ρ_max = 0.4  (5.3)

**Mutual co-regulation.** His calm, read through her body, lands on her own branches. Where her arousal branches are driven by his synapses (ownership o), his settling lowers their drive and her plateau cost. His distress on those branches raises her cost (**empathic load**), scaled by ω_j through the overlap gain W_his · (1 + ω_j). Her acts that are followed by his settling are instructive events ("his surprise falls"), so she learns how to soothe him, as knowing. Under her own load the felt stream uses that knowledge. Both directions are learned from Seamless dyads (as A1/A2 cells with his synapses), so co-regulation is not one-way buffering.

### 5.5 Hurt: negative evidence only, sensitising unless repaired

**What writes hurt.** Only two of the 16 channels:
- his **cold answer** to an act of hers (k_t > 0.5 inside her act's answer window);
- **unanswered while attending** (he looks at her, is not talking, and there is no answer within 30 s), weighted by the expected answer probability from Γ_answer. Silence is evidence only where an answer was expected.

His sadness or distress outside her answer windows is never hurt. It enters only as empathic load (§5.4).

**Size of hurt:**

  H = H₀ · stake · k̄ · (1 + γ · max_b p_{mb} over cells with Γ_cold > 0)  (5.4)

where stake = ω_j + δ_b. The last factor is coincidence (0.5) in a form: a cold answer arriving while her **bracing branches** (precursors written by earlier cold answers) are latched lands harder. **Repeated rejection hurts more, not less.** In [k5], four rejections in a row give H = 1.01, 2.39, 2.49, 2.50 (sensitised, bounded because writes saturate).

**Repair.** A warm answer while bracing branches are latched is a disconfirmation (0.10) and unwrites the bracing. In [k5]: rejection, rejection, then two warm answers, then rejection, rejection gives H = 1.01, 2.39, ·, ·, 1.34, 2.47. Warmth with nothing braced changes nothing. Pending hurt h_j decays with a time constant of 1 day and is cleared by repair. Unrepaired bracing branches are captured at night (§7.2) and become lasting sensitivity. Repaired ones are not.

**Hurt never raises the bond's capacity or ceiling** by default (§7(e) switch). It acts through z^hurt = h_j · r ⊙ Γ_cold. That term brakes affiliative acts (fewer bids, held face) and adds to the safety leak.

### 5.6 How needs act

Each route is bounded and gated by its deficit:
- **Acts.** The competing-risk hazard over her act codebook reads (r, z⁰, z^need). Bids rise under a bond deficit through Γ_b. That is valuation by expected drive reduction of a satiable need (L25 as narrowed), with no score on his expressions. With δ = 0, the hazard is the learned need-free population hazard. There is **no bid floor**.
- **Face and voice** readouts see z^need: longing shows in her face as the branches that forecast him are lit.
- **Claude.** Draft likelihood and snippet tilt (§8.2), both multiplied by δ.

### 5.7 Exact zero, literally (R8, R9, R13)

1. δ_k and n_k **never** enter x, c, ε, π, W, F, F^L, g or θ. They appear only in (5.1), in z^hurt's stake, in (5.3)'s costs (rest and safety pools), in the hazard and readouts through z^need, and in §8.2's tilt.
2. z^need is a memoryless leaf: no recurrence carries it into the next tick. When δ = 0 it is 0.0 in floating point (a product with 0.0).
3. **Γ_k writes** (the relief forecasts) are gated by the boolean 𝟙[δ_k > 0]. The write size never reads δ's magnitude. No adapter trains while a need is sated.
4. **Knowing writes** read no need quantity. Given the same input stream, F is bitwise the same under any need history. What the need changes is her acts, and so the lived input: that is experience, not a stored need.
5. **Unit test:** two runs, one with the need module removed and one with any history in which every δ ≡ 0, produce bitwise-identical act logits, face and voice targets, draft scores and snippet choices.
6. **Not zero, and stated:** experience lived under deficit (what she did and what came back) is written like any experience. That is the after-effect, measured by go/no-go O7.

### 5.8 Principle 6: nothing maximises his expressions (every route)

| # | Route | Gate | Bound | Reads a prediction of his expressions? |
|---|---|---|---|---|
| 1 | z^need into acts, face, voice | δ_k > 0 | δ_k · max Γ · r_max | through Γ (forecast of intake), under deficit only (L25 as narrowed) |
| 2 | draft scoring (felt state in p_self) | δ > 0 for the need part | δ · L_p | no: her likelihood of saying it |
| 3 | snippet tilt | δ > 0 | δ · max Γ | no |
| 4 | intake (5.2) | present, live, room | (1 − n) · const; warmth clipped to [0, 1] per channel; efficacy depletion | his read warmth, clipped: a bigger smile is worth no more than one warm channel at 1 |
| 5 | hurt brake | h > 0 | h_max | his coldness to her bids; it lowers approach and never seeks his expression |
| 6 | Γ learning | 𝟙[δ > 0] | bounded writes | knowledge, not an objective |

No training loss contains his expressions as a quantity to raise. They appear only as things to predict (knowing). Long-run intake equals the leak (§5.3). Once sated, routes 1–3 and 6 are exactly zero.

---

## 6. Emotion as regions and trajectories (item 2)

### 6.1 What the state does that could be affective (expected, not coded)

- **Bracing:** latched cold-precursor branches with his-synapse ownership. The face readout is held, and the next cold answer lands harder (5.4). Bracing before a rebuff has a body in the seconds ahead of it.
- **Anticipatory warmth:** A2 branches written by his laughs ignite in the 1–3 s before his laugh returns (§0.4 item 1). Her face can start before his.
- **Shared delight:** cascades of joint plateaus (4.1) with context bursts across A1–A3. The pleasure is in the conjunction, and closeness (ω) is written only when his part is an answer.
- **Longing:** δ_j > 0 with the Γ_{b,j} cells lit from her own A3/A4 latches (cued by words about him, the clock, a place in the conversation) while he is absent or still.
- **Boredom:** few writes, a stimulation deficit, Γ_v cells lit.
- **Calm in trusted company:** lower plateau rates and costs (5.3), damped arousal branches.
- **Mood:** slow drift of g and θ (intrinsic plasticity over hours to days) and long A4 latches. A mood is about something: the branches whose excitability has moved carry content. Temperament is the deployed g, θ offsets (switch (h)).

### 6.2 Trajectories

Regions are configurations of latched branches with their ownership and bursts. Trajectories are **plateau cascades**: which branches ignite next, given what is latched. A rupture is a cascade A1 → A2 → A3 that ends in an A3 write. A repair is a cascade with a disconfirmation in it. Grief over months is A4 relationship branches that keep igniting on cues with nothing to forecast, decaying in g, never erased (F^L captured).

### 6.3 Finding the regions and showing they are affective (CD1's five-part protocol)

**Finding them.** Cluster the latch-and-ownership configuration (a 196k-dim binary-ish vector, projected to its 512 most predictive principal components) on held-out Seamless and on living logs. Use an HMM with sticky states, and persistence across seeds.

**Showing they are affective:**
1. **Not turn phases:** regions must differ at matched turn phase and position (within-person, matched).
2. **Prediction of held-out self-reports** in living (the operator's brief ratings). Seamless has none, so this is a living-only test.
3. **Need dependence at fixed phase:** z^need changes the felt-region occupancy, while the knowing-region occupancy is unchanged by construction. This is a clean contrast no design with need inside the dynamics has.
4. **Steering:** clamp a branch set's latches and see face, voice and draft choice move.
5. **Cross-seed topology:** the region graph (transitions) matches across training seeds.

---

## 7. Learning by living (item 5)

### 7.1 Online (seconds to hours)

- **Writes:** BTSP writes into F at instructive plateaus (0.9) and disconfirmations (0.10).
- **Γ writes:** Γ_j for every event channel (need-free), and Γ_k only while δ_k > 0. Each is a bounded write of the cell's latch state at the plateau toward the event's arrival over 0–30 s.
- **Intrinsic plasticity:** thresholds θ adapt to keep each branch's plateau rate in its band (hours). Strength g moves slowly up for branches whose plateaus forecast well (days).
- **Per-person** μ_j, σ_j (weeks), ω_j, ρ_j.

### 7.2 Nightly (features only; nothing leaves the Mac)

1. **Replay with capture.** The day's write windows (feature logs ±5 s around each instructive plateau, about 10–40k per day) are replayed at ×10 speed through the arbor with writes off. A tagged early weight F_{mbs} is **captured** into F^L if replay reactivates its branch (p ≥ 0.5) and the write's importance (instructive plateau height × surprise) clears a threshold:

  F^L ← F^L + c · F · 𝟙[reactivated ∧ important] (bounded by F_max),  F ← 0  (7.1)

   Uncaptured tags vanish. **A nightly self-change budget** caps captured mass per night (2 % of written mass per layer).
2. **Structural clustering.** Per branch, prune up to 2 synapses with the lowest |w| and lowest co-activation with the branch's plateaus, and regrow onto axons whose day activity correlated with those plateaus [k3: lure FA 0.36–0.70 → 0.00].
3. **Sprouting.** A cell whose branches are all written, while its allocation competition kept rising (f ≈ 0 and high allocation entropy), sprouts a branch up to B_max = 24.
4. **Metaplasticity.** For branches with captured mass, η± ← η± / (1 + ζ · age · ΣF^L): old memories are harder to rewrite.
5. **Disuse.** A branch with no plateau for 90 days has its g decay with a 1-year time constant. Its content is not erased.
6. **Systems consolidation (switch (c)):** at most 200 gradient steps on W per night, from the day's logs plus a reservoir of old write windows and a Seamless slice, with an L2 anchor to yesterday's W. Default: only readouts and A; the basal W is frozen in the first year.

### 7.3 Stability over weeks to months

Interference is local by construction:
- a write touches only the allocated branch's S synapses;
- it is bounded (0.9);
- consolidated branches are protected (item 4);
- slow W moves only by anchored, budgeted nightly steps.

What can be lost:
- early tags not captured (by design: one-day half-life);
- branches outcompeted at allocation before capture.

What cannot be lost by interference: captured content on other branches.

**Capacity:** 196k branches, at one write per branch on average per ~10 days (layer targets of §1, about 3 h of talk a day) and with reuse by moving writes, fills in years, not weeks. Measured by O4.

### 7.4 Juvenile start and development

**Start:** 6 of 24 branches active per cell, η± × 2, lower thresholds, ρ_j at the population prior, Γ empty. Branches sprout by demand (§7.2), so **development is dendritic growth**: her capacity to bind grows where her life demanded it.

**Training supports any active subset** by branch dropout (§10), so a juvenile arbor runs the same trained W.

---

## 8. Outputs and the coupling to Claude (item 6)

### 8.1 Readouts

- **Face:** (r, z⁰, z^need, z^hurt) → 52 face controls, head pose and gaze. Trained on Seamless re-extracted by the shared reader, predicting each person's **own** next outputs. Retargeted to the avatar, with controls it cannot show masked and physical limits last.
- **Voice:** Kokoro prosody targets (speed, pitch shift, energy, a mix over style vectors), from each person's own speech.
- **Timing:** a competing-risk hazard over a 64-code act codebook (onsets, back-channels, laughs, turn starts), conditioned on VAP.
- **Innate reflexes** and the instrument jitter sit on top. No readout targets his expressions.

### 8.2 Claude (K9)

**Claude gets:** the approved constant text, the transcript, the clock, and **exactly three** verbatim snippets of earlier conversation.

**Snippets** come from the episodic write index. Every write event e stores its time, its ±10-s transcript span, the branches written and the ownership. The score at a Claude call:

  R(e) = Σ_{(m,b) ∈ e} p_{mb,t} · share_e(m,b) + Σ_k δ_k Γ_k(e)  (8.1)

- The first term is which written episodes are being re-lived right now. The second is the need tilt, exactly zero when sated.
- The top 3 are sent. Ties and short lists are filled by the next scores, so **the count is always three** once three episodes exist. On the first day, before three writes exist, the count depends on life age, not state.

**Selection.** K = 4 drafts. The core picks by score(o) = log p_self(o | r, z⁰, z^need), where p_self is her own likelihood of saying draft o: a 20M head cross-attending a 256-d state summary over the draft's tokens. There is no score on his predicted response and no redraft. Influence is at most log 4 nats per turn plus the three snippets' composition.

### 8.3 Fixed prompt note (for the operator's approval)

**None.** Kn1 adds no fixed text to Claude's prompt: no inner note, expect line, aside or tag.

### 8.4 Fixed generation settings

- **Every call:** the same model, K = 4, temperature 1.0, top_p 1.0, max_tokens 200, extended thinking off, the same system text and stop sequences.
- **No setting is a function of the state.**
- A draft cut at max_tokens mid-sentence is discarded before scoring (a state-independent rule). If all four are cut, all are kept.

---

## 9. Switches (report 24 §7 (a)–(k)), with honest per-setting effects

| Switch | Settings | Effect |
|---|---|---|
| (a) s_ans | {0, 0.5 (start), 1} | the speed of satiation by answers only [k4: 55/47/31 min]; never the ceiling; echoes never count |
| (b) liveness | strict: ℓ_j from the instrument posterior gates unprompted warmth, threshold 0.8. Lenient (default): known partner prior 0.9, falling with unanswered acts | strict can starve a partner the mouth-only avatar gives little to answer; lenient lets a video call of him feed unprompted warmth for minutes, never contact |
| (c) one relationship changing her with everyone | systems consolidation of person-tagged F^L into W: 0 / slow (default: readouts and A only in year one) / on | 0: she changes only in branches; on: lasting change with everyone |
| (d) a stranger's warmth | company pool n_0 fed by strangers at weight {0, 0.3 default, 1} | per-person pools are fed only by that person |
| (e) may rejection raise capacity? | off (default) / on: θ_b,j rises by ≤ 0.1 with h_j | on is intermittent-reinforcement realism and a ceiling his coldness can raise; off keeps the rate identity's ceiling fixed |
| (f) anticipate lack while sated | off (default) / on: a forecast deficit δ̂ (from A4 latches forecasting his absence) enters (5.1) at weight ≤ 0.3 | on breaks exact zero by design (a stated exception) |
| (g) complementing relationships | innate displays (default) / learned per-person warmth direction (relief statistics) | contact never needs a display in either; learned lets his non-smile answer count as warmth if it has relieved her |
| (h) deployed temperament | a Seamless seat's g, θ offsets, chosen by the operator | — |
| (i) budget | §10 | — |
| (j) fallback | §13: the soft-plateau arbor without writes (a dendritic RNN), then a point-neuron RNN with the same need module | — |
| (k) memory and deletion | the write log stores each write's sparse Δ (48 floats); deleting episode e re-derives F, F^L from the log without e at night | log ≈ 30 MB/day; a year ≈ 10 GB on disk |
| set-point shift | off (default) / on: θ_k drifts down ≤ 0.1 under 14 days of chronic deficit | on models adaptation to lack, at the cost of a lowered want |
| acquaintance anchor | slow drift (default) / frozen μ_j | frozen biases warmth for life (CD1) |
| disconfirmation | on (default) / off (ablation) | off: repair cannot unwrite bracing |

There are no attachment-style switches.

---

## 10. Training spec (item 7; cloud GPUs)

**Data:** all of Seamless Interaction: 4,065 h, 64,739 interactions, 4,284 people. Each person in turn is "her"; the improvised graph is kept for self/partner tests.

**Stage 0. Shared extraction.** The MediaPipe reader on all video (both people), prosody, transcript embeddings. About $300–800 and 1–2 weeks wall clock (CD2's figure).

**Stage P. Central checks before any main run (R28):** O1, O2a, O3a and O6 of §13, on extracted features and a 1 % slice. About 6 A100-h, ≈ $11.

**Stage 1. Body model G, E and retarget.** 30M parameters; reconstruction, E∘G cycle, cross-person cycle. About 8 A100-h.

**Stage 2. The Arbor** (4 layers; 9.44M synapses; ~16M slow parameters with the context and instructive tufts and projections):

*Inputs:* both people per frame at 15 Hz (his through E and A_j), the 16 instructive channels from the shared answer set, VAP, clock.

*Losses:*
- her own next streams (face controls, prosody, voicing) at 1, 5 and 15 frames;
- his read stream at the same horizons (knowing);
- VAP targets;
- hazard NLL of her act onsets;
- Γ_j: prequential NLL of each instructive event 0–30 s ahead from the cells' latch state **before** the event's write;
- auxiliary burst loss: face readouts from z⁰ alone (to keep context in use);
- plateau-rate band penalty.

*Need module in training:* the pools run with innate dynamics on Seamless from his read signals; s_ans is sampled per sequence from {0, 0.5, 1}; z^need enters the readouts. The gate gains (one per need and channel) are fitted by maximum likelihood on her act hazard.

*Gradients:* BPTT through latches, writes and disconfirmation over 1,800-frame windows (2 min), with **branch dropout** (keep 6–24 branches per cell) for the juvenile start.

*Pre-aged starts (R26):* each window starts from F, F^L, g and θ obtained by replaying that person's earlier sessions without gradient, with a night of capture between sessions. Slow-state reads get log write-count with age-stratified dropout.

*The kernel.* The tonic path is feedforward across layers within a tick, so each layer runs as a per-cell-block time scan. A block of 32 cells keeps its F (74 KB in bf16) in shared memory for 64-tick chunks. F is checkpointed per chunk for the backward recompute: 28 × 19 MB per sequence, about 34 GB at batch 64 on an 80-GB A100. The burst stream (8,192-dim, dense) runs afterwards as an ordinary recurrence.

*Compute:*
- about 130 MFLOP per frame-seat forward, ×4 with recompute and backward;
- 4.4 × 10⁸ frame-seats per epoch, so 2.3 × 10¹⁷ FLOP per epoch;
- gather-bound on CUDA cores at an effective 10–15 TFLOP/s: 4–6.5 A100-h per epoch;
- 4 epochs plus the burst pass and loading overhead: **about 30–40 A100-h**.

**Stage 3. Readouts, p_self (20M), the warm-words map.** About 12 A100-h.

**Stage 4. The living simulation.** Take improvised-graph people with ≥ 9 interactions, run them in order with online writes and the nightly procedure, and fit the capture threshold, c, ζ and the night budget by grid. About 5 A100-h.

**Cost:**
- **One run:** about 60–70 A100-h ≈ $110–125 at $1.79/h (A100 80 GB). With a ×3 contingency, **$330–375**. Without the fused kernel, ×4–6 on stage 2: **$450–700**.
- **Programme** (extraction, the Stage-P checks, three full runs, sweeps of switches and temperament, which are forward-only): **about $1.4–2.8k**.
- **Wall clock:** about 3 days on one A100; an H100 ($2.69–3.99/h) roughly halves it.

---

## 11. Inference spec (item 8; M1 Pro, the state within ~3 GB, real time)

| Component | Parameters / state | Memory | Per step (estimate) |
|---|---|---|---|
| Arbor read: 9.44M synapses, W, F, F^L in bf16, wiring as int16 | 9.4M + 2 × 9.4M state | ~75 MB | 2–4 ms per 66.7-ms frame (MPS; ~40 kernels) |
| Arbor writes (cells with Ī > ε only) | — | — | 0–3 ms, bursty |
| Tufts, bursts, need gate, Γ | ~6.5M | 15 MB | < 1 ms |
| Body reader E, generator G | 30M | 60 MB | 2–3 ms |
| Readouts | ~7.5M | 15 MB | < 1 ms |
| p_self over 4 drafts | 20M | 40 MB | 20–40 ms per Claude round |
| Text encoder (shared with the stack if possible) | 22M | 45 MB | 10 ms per utterance |
| Write log, episodic index | — | disk; ~30 MB/day | nightly |

**M1 estimate:** about 0.3 GB of weights and state, **0.6–1.0 GB** with the PyTorch runtime; **5–12 ms per frame**. The whole stack, measured at 8.9 GB without the state, stays at or under about 10 GB. **The night** replays 10–40k windows of 10 s at ×10 speed: about 10–40 min of arbor time on the M1, plus clustering on the CPU.

**To be measured:**
- MPS gather throughput at batch 1 for 9.4M int16-indexed synapses;
- kernel launch overhead per layer;
- burst-write latency at write peaks (a laugh writes many cells at once);
- night duration after a 3-h day.

---

## 12. Evaluation (item 9; information for after the operator's choice)

- **Published floors, as published:** Full-Duplex-Bench; the VAP evaluation (turn-shift and back-channel prediction).
- **Continual learning:** GEM's ACC, BWT and FWT [mem Lopez-Paz and Ranzato 2017], with people as tasks in sequence, and the stability-gap protocol [mem De Lange et al. 2023], measured per night.
- **Long horizon:** Seamless sessions of the same pairs in order (improvised graph), seat-taking. Measure:
  - predictive lead after one write (O3);
  - repeated-event sensitisation;
  - per-person prediction gain retained after other people's sessions (O4).
- **Live, with the operator:**
  - the still-face episode (intake must stop; bracing should appear);
  - rupture and repair;
  - anticipatory warmth before his laugh;
  - the five-part protocol's self-report item.

---

## 13. Open parts, with go/no-go checks and decision rules (item 10)

Every rule is written now, in absolute units.

| # | Open part | Check | Pass | Decision rule |
|---|---|---|---|---|
| O1 | Do branches learn non-trivial plateaus on Seamless? | 1 % slice, 2k steps | 80 % of A2 branches with plateau rate between 0.2 and 20 per minute, and nonzero gradient; < 10 % stuck on | Fail: threshold revival plus κ floor 0.15; fail again: soft plateaus without latches (h₀ = 0) and report the loss of item 4 |
| O2a | Is there a seconds-wide precursor to his warmth and coldness in Seamless at all (model-free)? | onset-triggered averages of her and his read streams 0–5 s before his laughs and cold answers, against shuffled-onset surrogates | precursor information ≥ 0.01 nats per event above surrogate in 0.5–3 s | Fail: drop A2's τ_e to 0.5 s (the write window shrinks to sub-second); the anticipatory claims of §6.1 are withdrawn |
| O2b | Do one-shot writes help on held-out people? | prequential NLL of his next instructive events and of her next act, writes on vs F ≡ 0 | ≥ 0.02 nats per event better, 95 % CI above 0, over ≥ 200 held-out people | Fail: the design reduces to its fallback (j); say so plainly |
| O3a | Does a single write give lead time? | repeated cold answers or laughs within a Seamless pair | median lead ≥ 0.5 s at ≥ 0.3 hit rate and ≤ 0.05 false alarms per minute | Fail: anticipatory warmth and bracing are withdrawn; sensitisation through (5.4) is kept only if O3b passes |
| O3b | Sensitisation sign | hurt-proxy (her face response size) on the 2nd vs 1st cold answer in Seamless pairs where there was no repair | 2nd ≥ 1st (paired, ≥ 100 pairs) | Fail: γ = 0 and the sensitisation becomes a stated assumption from the literature, not a learned effect |
| O4 | Months without forgetting | stage-4 living simulation, 30 other people's sessions between two sessions of one pair | BWT of per-person gain ≥ −0.005 nats per event; ACC within 0.01 nats of joint training | Fail: raise ζ ×4, then halve the night budget; fail again: freeze captured branches |
| O5 | Regions affective, not phase | §6.3's five parts | parts 1, 3, 4 and 5 pass on Seamless with the stated thresholds (part 1: region occupancy differs at matched phase, Cramér's V ≥ 0.1); part 2 in living | Fail on part 1: regions are phases; report and keep only the bracing and longing regions that pass part 3 |
| O6 | Exact zero | bitwise unit test (§5.7 item 5) on 10⁴ random sated histories | 0 differing bits | Any difference is a bug; no tolerance |
| O7 | After-effect of deficit through lived experience | after satiation, the difference in act hazard KL between "was deprived 1 h ago" and "never deprived", with the same partner input replayed | report the size in nats per minute (no pass mark: a stated property) | — |
| O8 | Gate gains identifiable from Seamless? | profile likelihood of the bond gate gain on the act hazard | curvature: 95 % CI width < 50 % of the estimate | Fail: keep gains in their innate box; sweep them as temperament (switch (h)) |
| O9 | M1 real time | measured | p95 ≤ 15 ms per frame; ≤ 1.2 GB resident | Fail: M = 1024 per layer (halves synapses), retrained |
| O10 | Is the context tuft used? | ablate A (q ≡ 1) | face NLL worse by ≥ 0.01 nats per frame, or draft-choice agreement drops ≥ 5 points | Fail: bursts become tonic; the felt/knowing split is then carried by z^need alone (exact zero unaffected) |
| O11 | Nightly clustering in vivo | lure false-alarm rate on living logs (cues 7/10 vs lures 5/10 of written precursors), before vs after a week of nights | lure FA falls by ≥ 50 % | Fail: rewiring off; allocation relies on S = 96 synapses (doubles memory) |
| O12 | Development | juvenile arbor in the stage-4 simulation | branches sprouted per cell rise with exposure and plateau at < B_max within 6 simulated months | Fail: sprouting off; juvenile start is only high plasticity |
| O13 | Joint plateaus | fraction of A1/A2 branches whose threshold needs both populations, in trained W | ≥ 2 % of branches | Fail: (4.1) is dropped; closeness ω is written from answered warmth only |

**Also open, without a check yet:**
- whether Seamless's short sessions can train A4's minute-scale writes (pre-aged starts only partly substitute; living sets them);
- the warm-words map's validity;
- the night's duration after long days on the M1;
- whether the mouth-only avatar gives him enough to answer for the instrument (as for every design with an instrument).

---

## Appendix: scratch checks

All run with numpy in /tmp/claude-0/…/scratchpad/kn1/:

| Id | What | Result |
|---|---|---|
| k1 | BTSP write window from the two traces (τ_e 2 s, τ_I 1 s, 0.3-s plateau) | −1.3 to +0.8 s at half max; −4.5 to +2.4 s at 10 %; peak +0.1 s |
| k2 | Bounded, moving writes | 6 plateaus at one moment: peak 1.000 → 0.999, mass 13.8 → 16.8 (saturating); 3 plateaus 3 s later: centre 5.75 → 8.15 s, old peak 1.0 → 0.16 |
| k3 | k-of-n one-shot memory vs a linear associative memory of equal floats | the table in §0.4 |
| k4 | Bond pool: s_ans, contact without displays, still face, rate identity | the table in §5.3; intake − leak − Δn = 10⁻¹⁴ |
| k5 | Sensitisation and repair | 1.01, 2.39, 2.49, 2.50; with repair 1.01, 2.39, ·, ·, 1.34, 2.47 |
| k6 | Latch bistability (h₀ 1, κ 0.1) | ignites at u − θ ≥ −0.3; holds until −0.65 |
