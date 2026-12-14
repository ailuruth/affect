# CU1: Her body run on typed commands. One generator, her own body (the declared plant, the declared body with its learned blocks, and the transduction to her sensors), is run every tick on three kinds of command tape that share one tape of exogenous draws: the command she actually issued, the need-free first proposal her act already draws, and the command that her body would have needed to produce what another party displayed. The sensed stream is split before anything reads it, by a responsibility over these runs that is a softmax of their prediction errors, into her reafference and the exafference (other parties, the room). Each law then reads the run whose command it is accountable to. Her own law reads only the need-free run: its plant state, its body state where the reading puts the body on that side, and its percept. The actual run is read only when the act is accepted (feasibility, the flip domain, present cost) and by laws the world can correct. So the efference twin and the plant twin are one object, the outputs of the same generator, and the lift of others through her body is the same generator again. At zero deficit a past need reaches her act through her own physical state only as the present physical carry of the actual run. That carry is the declared plant's impulse response convolved with the command gap, and it enters no record of hers. The own-voice mask carried from IS-9 becomes a case of the split. Nothing named. It enters the join at 2 write rules and 2 kinds of state, and it replaces CT2's learned twin path, CT1's production map in the proposal and the separate echo mask

Designer CU1, round CU (widening; full pace), 2026-12-14. Slot (00-brief.md, CU1 row): *new field: sensorimotor reafference and speech self-monitoring (von Holst and Mittelstaedt; Wolpert, Ghahramani and Jordan's forward models; Houde and Nagarajan's state-feedback control of speech; Levelt's perceptual loop). Her body as world. A forward model of her own body as the twin through which no past need returns via her own physical state; what reafference cancellation and speech self-monitoring imply for the tick; the efference twin and the plant twin as one; nothing named.*

**What I read.**
- Round CU's 00-brief.md (binding) and problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles 1–10.
- problem-internal-state-v2.md, including the constraints carried from IS-9 (the pull exactly zero at satiation; the own-voice echo masked from intake; the presence gate).
- constraints.md §1–3 with the 2026-12-01 annotations (K4, K4b, K7, K9, K12, K13).
- report.md: the summary after round CT, Report 96 and the open-questions list with its context notes, including the recorded reading of IS-9's "world".
- Round CT:
  - CT1 §§0–1 and §6, skimmed as the host;
  - CT2 §§0–6 read closely, because this slot touches its twin;
  - all three critiques: their CT1, CT2, CT4 and CT6 sections on the plant door, CCT1 §§3–4 and the closing sentence of §9.3, CCT3 §8 (the IS-9 audit and the seams), CCT3 §10, and every CU slot proposed. CCT3's proposed slot "where she ends and the plant begins" is merged into this row.

**Primary sources.** Checked in this session by web search (bibliographic record and abstract):
- Houde and Nagarajan 2011;
- Wolpert, Doya and Kawato 2003;
- Niziolek, Nagarajan and Houde 2013;
- Lind, Hall, Breidegard, Balkenius and Johansson 2014;
- Pan, Zhu, Wang and Yang 2022 (Iso-Dream).

Every other work is cited from prior reading and marked so in §14.

**No validation was run.** I simulated no person, partner or scenario, and used no gate or benchmark. Three equation checks (S1–S3, §13) are in /tmp/claude-0/cu1/checks.py, with output in checks.out. Each one is a linear recursion or a matrix identity on fixed or random numbers. None models her.

**Independence.** I read no other round-CU design.

---

## What this design is, in eight statements

1. **The field's one idea, stated for her.** von Holst and Mittelstaedt's reafference principle splits what the senses receive into two parts: what one's own command caused (reafference) and what the world caused (exafference). An efference copy, run through a forward model, predicts the first part, and the comparator subtracts it. Her case has one feature no animal has: **her body is a declared program** (Principle 3's innate limits; S4's muscle model sits behind the same interface). So she can run the generator of her own body, not only a model of it, on any command, with the same exogenous draws. The counterfactual of her body is therefore computed, not estimated.
2. **One generator, three command tapes.** The same map 𝔊 (plant ∘ body ∘ transduction, read in her chart) is run on three tapes:
   - u^• is what she issued;
   - u^♮ is the need-free first proposal the act already draws, made feasible on the twin's own plant;
   - û_b is, for each other party b, the command that her body would have needed to produce what b displayed.

   The **actual run** is her body. The **twin run** is the body of a self that never let need move a command, living in the same world. The **lifted runs** are others read through her body (Principle 3). CT2's efference twin, the critics' plant twin and the join's lift through 𝔓_self become one object evaluated three times.
3. **Split before read.** Every sensed group is first explained by the runs that could have produced it, with a responsibility that is a softmax of their prediction errors (MOSAIC's responsibility signal; a Wiener split inside each configuration). The self-explained part is reafference. It goes to the sites that learn her body and nowhere else. The remainder is exafference, and it is the only sensed content that enters intake, the world letters and the other parties' laws as their emissions. IS-9's carried rule that her own voice's echo is masked from intake becomes a case of this split, not a separate clause.
4. **Accountability picks the run.** Following CT2's Clause ♮: a law that has a site on observations her act did not produce reads the actual run. Her own law, which has no such site, reads the twin run for every argument her own acts write: plant state, percept and occupancy, and body state where the recorded reading of "world" puts the body on that side. The act's proposal is a draw from her own law. So **the proposal reads the twin plant**, and the actual plant enters only when the proposal is accepted. That is CCT1's sentence, derived here from the routing rather than added.
5. **Need's physical image is physics, and it is bounded.** The gap δ_t = x^•_t − x^♮_t obeys the generator's variational equation driven by the command gap. For a linear plant it is exactly the plant's impulse response convolved with u^• − u^♮ (S1). At zero deficit it reaches her act only through feasibility at acceptance, for as long as the plant program's own memory lasts. It is written into no statistic her own law reads.
6. **The twin letter has the perceived letter's noise exactly.** On every channel whose transduction is declared, the twin percept reuses the tape's realised noise, so it *equals* the perceived letter once the gap has vanished. This settles CCT2-m1 and CT2's Prop. P♮(a) exactly on those channels. Only channels that pass through the room (learned transduction) need CT2's fresh draw.
7. **What speech self-monitoring adds to the tick.** Prediction comes before sensing: efference copies are issued as the act is emitted. The act reads the predicted present and never waits for delayed feedback (the Smith-predictor structure, and Houde and Nagarajan's state-feedback control). Levelt's inner loop is the evaluation of candidates on the actual run at acceptance. His outer loop is the reafference residual, which teaches the transduction and the chart. Neither loop writes need into anything of hers.
8. **Unity.** No new rule and no new kind. The twin run is a carried need-free statistic, the actual run is p⁰'s plant block and body block, and the lifted runs are the existing lift's latent states. The split is one more configuration index inside the existing perceive-and-condition step. The design replaces three parts of the join (CT2's learned ℛ_θ/𝔓̄_θ twin path on declared channels, CT1's production image π^{(1)} and its 𝔭 read in the proposal, and the separate echo mask) with one generator evaluated on typed tapes.

"Exact" below means exact for the operation as written, on every realised path, against its own denotation. It does not mean error against the world.

---

## 0. The operation in one paragraph

Her state stays the join's: X_t = (q_t, 𝒮_t), one point of 𝒬⁺ and the store, changed by the tick and the commit (CT1). This design writes one part of the tick, the part that touches her own body and the senses her acts reach, as one operation, the **typed-command generator 𝔈**:

  **predict:** x^c_{t+1} = F(x^c_t, u^c_t, e_t), ŷ^c_t = Y(x^c_t, e_t), for c ∈ {•, ♮} ∪ {b : b present}
  **split:** ρ_{g,t}(a) ∝ π_g(a | p⁰_t)·𝒩(o_{g,t}; μ_{g,a}, S_{g,a}),  o_{g,t} = Σ_j ζ^j_{g,t}   (parts by (AT))
  **route:** her own law ← (x^♮, ℓ^♮); accountable laws, intake and world letters ← (x^•, ζ^{¬self}); body sites ← ζ^{self} − M ŷ^•
  **act:** u^{(1)}_t ~ π_hab(· | φ^♮_t),  u^•_t = 𝔉_{x^•_t}(PT′(u^{(1)}_t; γ_t, Q[p^∅_t])),  u^♮_t = 𝔉_{x^♮_t}(u^{(1)}_t)   (𝔈)

Here:
- 𝔉_x is the plant program's own feasibility map at state x: its clip and its occupancy domain.
- e_t is the shared exogenous input: the tape's noise draws and the world inputs to her body.
- a ranges over the activity configurations of the sources on sensed group g.

Everything else in the join is unchanged.

---

## 1. Objects

### 1.1 The generator 𝔊 = (F, Y)
State x = (x_𝔓, x_𝔅) ∈ 𝒳_𝔓 × 𝒳_𝔅.

**Plant x_𝔓.** What her face and voice are physically doing: muscle or action-unit activations and their settling, the issued voice unit's progress and committed content, and the executed occupancy. Its transition F_𝔓 is **the plant program itself**: the clip Y, the declared noise stage Σ_𝔓 and, at S4, the muscle model. It is declared, not learned (C2; Principle 3's innate limits).

**Body x_𝔅.** Her innate body coordinates (CT1 §1.1: B, set regions S_k, costs c_k).

  F_𝔅(x_𝔅, u, w) = x_𝔅 + f_𝔅(x_𝔅) + K_θ(x_𝔅)·ψ(u) + I_θ(x_𝔅)·w,   (BODY)

- f_𝔅 is the declared leak and satiation physics;
- K_θ is the join's learned control-to-body block (T3 in CT2 §4);
- I_θ is the learned intake map from world input;
- w_t is the world input to her body, made only from exafference (§2.2).

**Readout Y.** Y_𝔓 maps the plant state into her chart g_φ, the same chart in which she reads every other party (Principle 3). Y adds the declared sensor noise drawn from the tape, η_t. On channels her sensors receive through the room (her voice at the microphone), a **learned transduction** ℋ_θ sits after Y_𝔓. That is the only learned part of the path from her command to her own percept.

**Lifted readout.** For another party b, the plant part alone, Y_𝔓 ∘ F_𝔓, is the generator through which his displays are read (the join's lift through 𝔓_self).

**Declared versus learned, per component.** The table is a C2 declaration of the box, not a parameter:

| Component | Status | Consequence for the twin |
|---|---|---|
| F_𝔓, clip, occupancy domain, Σ_𝔓 | declared program | twin exact; tape noise shared |
| Y_𝔓 into the chart on render-read channels | declared program ∘ learned chart g_φ (class 2) | twin exact given the chart |
| ℋ_θ (room path of her echo) | learned | twin letter takes a fresh draw (CT2's ε^♮) |
| f_𝔅 | declared | exact |
| K_θ, I_θ | learned blocks (class 2) | exact relative to blocks |

### 1.2 Command tapes
- **u^•_t**: the emitted command, the join's act after thinning (PT′) and after 𝔉 on the actual plant.
- **u^{(1)}_t**: the first proposal, drawn from π_hab on the act's own uniforms U_t, V_t. It is need-free per path (CT2 §1.1, coupling identity).
- **u^♮_t := 𝔉_{x^♮_t}(u^{(1)}_t)**: the proposal made feasible on the **twin's own** plant. A self that was never moved by need would never have been in a state in which its own proposal is infeasible for the actual plant's reasons.
- **û_{b,t}**: the lifted command of party b, given by the lift block's posterior over commands. It is obtained by inverting Y_𝔓 ∘ F_𝔓 on b's attributed part (analysis by synthesis; Principle 3's "inverting its own generative mapping"). At the reference it is the posterior mean. An amortised inverse is a row (§4).

### 1.3 Exogenous input e_t = (η_t, w_t)
- **η_t** is every tape draw that the declared components consume: the plant's noise stage, and sensor noise where it is declared and enters additively in the chart. It is shared by every run.
- **w_t** is the body's world input: intake features computed by I_θ's front end from the exafferent parts of other parties' displays and words (§2.2), plus time. It is shared by the actual and the twin run. That is "the world her needs made" (CT2, Prop. W): he responded to what she actually did, and the twin lives in that world.

### 1.4 The runs as state

| Run | Kind in the join | Conditions on her own sensors? | Read by |
|---|---|---|---|
| x^• (actual) | p⁰'s plant and body blocks. On declared components it is a Dirac point: she knows her simulated body exactly. On learned components it is a filter | yes, through the reafference residual only | acceptance (𝔉, flip domain); Q_k through p^∅; gates through p⁰'s body block; every accountable law as her emitted act |
| x^♮ (twin) | carried need-free statistic (CT1 item 9) | **never** | her own law's actor-own arguments |
| x^b (lifted, per present party) | the lift block's latent state | no (it conditions on b's attributed part) | b's letters in her chart; the mirror slot |

---

## 2. The forward map

### 2.1 Predict, with efference copies issued at emission
At the end of tick t−1, as the act is emitted, both commands are copied into the generator. These are the efference copies:

  x^•_t = F(x^•_{t−1}, u^•_{t−1}, e_{t−1}),  x^♮_t = F(x^♮_{t−1}, u^♮_{t−1}, e_{t−1}),  x^b_t = F_𝔓(x^b_{t−1}, û_{b,t−1}, η_{t−1}).   (PRED)

So at tick t the predicted present (ŷ^•_t, ŷ^♮_t, ŷ^b_t) exists **before any sensor is read**. Sensor latency d_g on group g is declared (C2). The act at t reads the predicted present and never the delayed sensed value. This is the Smith predictor's structure (Smith 1957), and it is how state-feedback control of speech acts without waiting for auditory feedback (Houde and Nagarajan 2011).

### 2.2 Split: reafference and exafference, by responsibility (the content-dependent step)
For each sensed group g, let J_g be the sources that can reach it: her actual run, each party b present on g, and a residual source ∅ (room, noise). Let a ∈ {0,1}^{J_g} be the activity configuration (who is emitting on g now). With linear mixing at the sensor:

  o_{g,t} = Σ_{j∈J_g} a_j M_{g,j} y_{j,t} + n_{g,t},  y_j ~ 𝒩(ŷ_j, Σ_j),  n ~ 𝒩(0, R_g),
  μ_{g,a} = Σ_j a_j M_{g,j} ŷ_j,  S_{g,a} = Σ_j a_j M_{g,j}Σ_j M_{g,j}ᵀ + R_g,
  ρ_{g,t}(a) = softmax_a[ log π_g(a | p⁰_t) − ½‖o_{g,t} − μ_{g,a}‖²_{S_{g,a}^{−1}} − ½ log det S_{g,a} ],
  ζ^j_{g,t} = Σ_a ρ_{g,t}(a)·a_j·( M_{g,j}ŷ_j + M_{g,j}Σ_jM_{g,j}ᵀ S_{g,a}^{−1}(o_{g,t} − μ_{g,a}) ),  ζ^∅ := o − Σ_{j≠∅}ζ^j.   (AT)

- **This is attention over generators.** The query is the sensed event. Each key is a run's prediction, made by running her body on a command. The score is the negative prediction error in the run's own metric, and the values are the runs' shares of the innovation. Inside each configuration the parts are the Wiener split, and they sum to the observation (S3).
- **The prior.** π_g(a | p⁰) reads the occupancy beliefs (who is speaking, who is in view) from p⁰, need-free.
- **Reafference** on g is ζ^{self}_g, the part explained by the actual run. Its residual r_{g,t} := ζ^{self}_g − M_{g,self}ŷ^•_t is the **reafference residual**. It is the outer loop's monitor signal.
- **Exafference** on g is ζ^{¬self}_g := o_g − ζ^{self}_g: the other parties' parts and the residual source's.

Where a group has only one possible source, (AT) reduces to the join's perceive. That covers the camera on him, which her own acts do not reach (his response to her is his emission, so it is exafference), and her render-read self-view.

**Routing of the parts (the operation's typing):**
- ζ^b (b's part) becomes **b's letter**. It goes to b's law, to the lifted run x^b, to the world garbling π^φ and to intake w_t.
- ζ^∅ goes to the world garbling as room evidence. No law takes it as anyone's emission.
- ζ^{self} goes only to the transduction site, the chart's site and, on learned components, the actual run's filter, all through r (§4). It is not intake, it is not a world letter, and it is never evidence on her person or need coordinates (producer typing, CT1 §1.2).

**The IS-9 echo mask as a case.** On the microphone group with sources {self, b, ∅}, intake reads ζ^b only. When the split is exact, the mask is exact. Where it is not, the residual of her own voice that is misattributed to b is the mask's existing error, now with a stated form: ‖ζ^b − y_b‖ is controlled by S_{g,a}'s conditioning and by ℋ_θ's error. It is booked in A1 (§8).

### 2.3 Route by accountability: what each law reads
Clause ♮ (CT2 §1.4) is kept as the grammar. The design adds to it the object each side reads.

- **(a) Accountable laws** (his law, the plant and transduction sites, the body's consequence blocks): her past acts enter as emitted, u^• and Y(x^•). Her display in his law is what she actually rendered.
- **(b) Her own law**, at every argument her own acts write, reads the twin run:
  - her letters as actor in the fading features at every rate: ℓ^♮;
  - her present level and baseline (BASE): from ℓ^♮;
  - her plant state, which was the 𝔭 column of the habit's features in CT1: x^♮_𝔓;
  - her body state in the habit's arguments: x^♮_𝔅 or x^•_𝔅, by the reading ω_𝔅 (§2.5);
  - the recall query of copies the act reads: on twin keys (CT2 §2.6).
- **(c) Never typed twin:** the gates γ_t (read from p⁰'s actual body; the present deficit is a present fact) and the present costs Q_k[p^∅_t] at acceptance.

**The twin letter:**

  ℓ^♮_t = Y_𝔓(x^♮_{𝔓,t}) + η^{sv}_t on render-read channels (the tape's realised sensor noise, shared with ℓ^•_t);
  ℓ^♮_t = ℋ_θ(Y_𝔓(x^♮_{𝔓,t})) + ε^♮_t, ε^♮ ~ 𝒩_sv fresh, on room-path channels;
  occupancy letters: u^♮'s executed flips in x^♮; word content: 0 (§2.6).   (TL)

### 2.4 The act: proposal from the twin, acceptance on the actual
  u^{(1)}_t = H(π_hab(· | φ^♮_t); U_t, V_t),  φ^♮_t built from (x^♮_t, ℓ^♮_{≤t}, others' parts ζ^b_{≤t}, p⁰'s need-free reads, 𝔷),
  ũ_t = PT′(u^{(1)}_t, γ_t, Q[p^∅_t]; U_t, N_t, T_t),  u^•_t = 𝔉_{x^•_t}(ũ_t),  u^♮_t = 𝔉_{x^♮_t}(u^{(1)}_t).   (ACT)

At γ_t ≡ 0, ũ_t = u^{(1)}_t (the coupling identity), so u^•_t = 𝔉_{x^•_t}(u^{(1)}_t). It differs from u^♮_t only when the two plants differ in feasibility. That happens only while x^• still carries a need-driven physical commitment, such as an utterance already committed to the voice or a flip whose occupancy domain differs.

**Levelt's inner loop is the acceptance step.** A candidate is evaluated before emission, on the actual run (feasibility, present cost through p^∅'s plant and body blocks). The candidate itself is proposed from the twin run. The field's distinction between monitoring a plan and monitoring its execution becomes the distinction between the two runs.

### 2.5 Her body as world: where the operation leaves room
The operation carries x^♮_𝔅 in every case, at the cost of one more body step per tick. Which body state her own law reads is one typing index, ω_𝔅 ∈ {•, ♮}:
- ω_𝔅 = • reads her body as world. A body consequence of a need-driven act (a cost paid, an intake earned) is a present fact of her body, and her habit may respond to it for as long as the body's own physics keeps it. That physics is the declared leak and satiation (f_𝔅) and the learned blocks K_θ, I_θ (class 2).
- ω_𝔅 = ♮ reads her body as world only through what the world did to it. Her habit sees the body of the never-moved self living with the same intake.

The gates and present costs read the actual body under both values (§2.3 (c)). Report 96 records the line's interim treatment: her body is read as world, and the plant as world only at present, through a twin. So the reference rows are ω_𝔓 = ♮ for the plant and ω_𝔅 = • for the body. **That is the line's recorded state, not a decision made here.** The operation computes both, and the body gap δ_𝔅 := x^•_𝔅 − x^♮_𝔅 is a read at either value: need's present image on her body, with no label (Principle 1).

### 2.6 Speech
- **Content.** Her emitted words are world letters: in his law, in Claude's composition and in the store. In her own law their content is 0 at the reference, as in CT2 §2.4. A twin draft exists only when the speech batch's draw set is empty (CT1's draw-set typing). The batch's context holds her actual past words, so the twin cannot borrow the actual draft.
- **What she hears of herself.** Her prosody is heard through the room path. Its reafference part teaches ℋ_θ and the voice's chart, and its exafference part is his overlapping voice or the room.
- **Where she differs from a human speaker.** Lind et al. (2014) found that human speakers often accept an exchanged word in their auditory feedback as their own: the outer loop helps specify what was said. For her, the emitted content is known exactly (the draft), so heard content disagrees with it only by the synthesiser's error. That error is a plant residual, never a revision of what she said. The finding is therefore a case the operation does not import, and it is stated as such.
- **What the efference copy predicts.** Niziolek, Nagarajan and Houde (2013) report that speaking-induced suppression does not track the natural trial-to-trial variation of productions: the prediction is closer to the target than to each production. In the operation the twin's percept plays the role of "the target as the habit intends it", and the gap is the deviation from it. The operation uses the gap only as a read (§5, P2). It does not correct toward the target, because need's push is meant to act while the need is open.

### 2.7 One tick, in order
1. ŷ^c from (PRED) for every run, before sensing.
2. Sense in event order. (AT) splits each mixed group, and the parts are routed (§2.2).
3. The join's belief steps read the routed streams: p, p⁰, p^∅, the sites at their class-monomial weights.
4. The features develop. Her own law's actor-own copies take ℓ^♮. Every other law takes the parts and her emitted letters.
5. (ACT): proposal from φ^♮, acceptance on x^•.
6. Emit. The efference copies u^•, u^♮ and û_b go into (PRED) for t+1.

---

## 3. Composition over time

**The gap equation.** With δ_t := x^•_t − x^♮_t and the shared e_t:

  δ_{t+1} = F(x^♮_t + δ_t, u^•_t, e_t) − F(x^♮_t, u^♮_t, e_t);
  linear plant (A, B):  δ_t = Σ_{k≥0} A^k B (u^•_{t−1−k} − u^♮_{t−1−k}).   (GAP)

So need's physical image is the plant's impulse response applied to the command gap, which is a property of the declared program. S1 checks the identity to 7·10⁻¹⁶. A clip makes F piecewise affine, so δ is bounded by the flow's Lipschitz constant times the same convolution, and it contracts at the program's settling rate.

**Across silence.** Both runs relax under F with null commands and shared e. So the gap relaxes at the plant's and body's own rates. Whether time runs during her absence is `own.time`'s place (§12).

**Replay.** Replay is the tick on stored data. Stored windows keep their actual-run percepts (world record) and the stored twin letters and keys (one extra field, as in CT2 §3). The runs are not re-simulated from stored commands: the twin is a function of the blocks at its time and is kept as recorded.

**The commit** changes blocks (K_θ, I_θ, ℋ_θ, g_φ, the split's priors). It touches no run's state.

---

## 4. Learning

Every learner sits on an existing kind of site. Her draws are regressors and instruments, never targets (the tape clause).

| | Site (target ← regressors) | Weight | Learns | Need |
|---|---|---|---|---|
| L1 | her own reafference part ζ^{self} ← Y_𝔓(x^•) (room path) | μ^ν·χ^{K4} | ℋ_θ: the room path of her own voice and its latency. This is the field's sensorimotor adaptation from a sensory prediction error (Shadmehr, Smith and Krakauer 2010), and an NLMS echo canceller in its simplest form | class 2: the design is her need-shaped commands, and the expected score is corrected in expectation |
| L2 | the chart g_φ on her render-read self-view and on others' displays | the join's chart site | the one chart for self and others | class 2 |
| L3 | x^•_𝔅's next value ← ψ(u^•), w | μ^ν·μ^ρ | K_θ, I_θ (CT2's T3) | class 2 |
| L4 | b's attributed part ζ^b ← Y_𝔓 ∘ F_𝔓 on û_b | the lift's site | **no inverse block at the reference.** û_b is the posterior of the lift. The plant program is declared, so what she learns about her body (L1, L2) is exactly what sharpens her reading of others: the field's claim that the controllers of one's own body are reused to read others (Wolpert, Doya and Kawato 2003), made structural. Row: an amortised inverse trained through the forward model with the percept as target (the distal teacher; Jordan and Rumelhart 1992), never with her draws as targets | none |
| L5 | the split's priors π_g(a \| p⁰) and source covariances Σ_j, R_g | the perceive site | who tends to be emitting when | none (reads p⁰) |

**K4.** The split's weights read predictions of his displays, and L1's weight χ^{K4} decides whether L1 adapts on ticks where his voice shares the microphone. Under readings of K4 that keep his voice out of any sample weight, L1 adapts only on ticks whose prior π_g gives no other source active on g. That is the classical freeze of an echo canceller during double-talk. Which reading applies is K4's, not this design's.

**What her own acts teach.** They teach her body (L1–L3), and through L4 how she reads others. Through accountable laws they teach his response to her, as in the join. They teach her own-continuation nothing: her own law has no site (CT2 §4).

**Credit over time.** No site's credit runs through the twin. The runs are carried forward, so no gradient is taken through them. L1's gradient is the one-step residual times the transduction's derivative (a delta rule). The latency inside ℋ_θ is learned on the same site, at the declared latency bracket.

**Stability.** The runs add no learner. The twin's own loop (ℓ^♮ → features → π_hab → u^{(1)} → x^♮ → ℓ^♮) is CT2's ρ♮ fast SCC, now with the program's true plant dynamics in the loop rather than a model's. The actual plant's loop (x^• → acceptance → u^• → x^•) is a fast physical loop with no record. The split adds no loop: it conditions once per tick.

---

## 5. Propositions

### P1 (world equivalence, with the body; IS-9 per path through her physical state)
Let 𝔚_t be the world record:
- the other parties' attributed parts ζ^b;
- the room parts ζ^∅;
- her actual commands as controls of accountable laws only;
- every tape draw (U, V, η, ε^♮);
- the store's world record.

Let Φ_t[𝔚_{≤t}, B_t] be the act law of a self whose own law reads the twin run, on the same record and blocks.

- **(a)** If γ_t ≡ 0, then u^•_t = 𝔉_{x^•_t}(u^{(1)}_t), where u^{(1)}_t is Φ_t's draw on the same uniforms. Once 𝔉_{x^•_t}(u^{(1)}_t) = u^♮_t, which holds once the actual plant's need-driven commitment has run out under the program, u^•_t = u^♮_t on every path.
- **(b)** For ω_𝔓 = ♮, every chain from a past gate to the act through her own physical state passes through 𝔉 at the present tick. Its size is bounded by (GAP) evaluated now. No such chain passes through any statistic her own law carries.
- **(c)** For ω_𝔅 = ♮, the same holds for her body: the habit reads x^♮_𝔅, which is a function of 𝔚 and the blocks. For ω_𝔅 = •, chains through her body pass through f_𝔅, K_θ and I_θ, which are her body's own accountable dynamics, and they persist exactly as long as the body physics keeps the gap.
- **(d)** (a)–(c) hold at every horizon, every fading rate and every value of ρ♮.

*Derivation.* By induction on t, as in CT2's Prop. W, with one change. The habit's plant argument is x^♮_t = F(x^♮_{t−1}, 𝔉_{x^♮_{t−1}}(u^{(1)}_{t−1}), e_{t−1}). This is a function of the previous twin state, the previous proposal and shared exogenous draws, so by hypothesis a function of 𝔚 and B. CT2's proposal read p⁰'s plant block, which is a function of u^•, and that was the door CCT1-S1 and CCT3-S1 found. Here no gate enters x^♮. At acceptance, x^• enters only through 𝔉 and through Q[p^∅] at the present tick; at γ ≡ 0 the Q terms vanish. ∎

S2 shows the door and its closure on CCT1's recursion. With the proposal reading the actual plant, the mark 1 800 ticks after satiation is nonzero (3·10⁻⁷ at λ = 0.01 and loop DC gain 0.99, in my parameters; CCT1's C1 found 0.16–1.9 in its own). With the proposal reading the twin plant it is exactly 0 in every cell.

### P2 (the efference gap is physics; the plant twin and the efference twin are one)
- **(a)** g_t := Y(x^•_t) − Y(x^♮_t) = Y_𝔓-image of (GAP). On a linear plant it is H Σ_k A^kB(u^• − u^♮)_{t−1−k} exactly (S1). At zero deficit it decays at the program's settling rate. It is never "identically zero after the plant's memory" unless the program has finite memory, which is CCT1-m1's correction to CT2's Prop. G, kept.
- **(b)** CT2's efference twin ℓ^♮ = ℛ_θ(s^♮) + ε^♮ is (TL) with the program F_𝔓 in place of the learned 𝔓̄_θ, and with shared noise in place of fresh noise on declared channels. CCT1's plant twin is x^♮_𝔓. CT1's π^{(1)} is (TL) with x^♮ replaced by a static production image. CT4's counterpart and CT6's self-shadow are (TL) with a static plant and an independent draw respectively. So **one object, the generator on u^♮, is all five**, at different restrictions.
- **(c)** The score of the gap, ∇log Λ(u^•) − ∇log Λ(u^♮), is the argument of ϑ_N's site. That is a placement fact (§12).

### P3 (noise-exact twin letters)
On render-read channels ℓ^♮_t − ℓ^•_t = Y_𝔓(x^♮_t) − Y_𝔓(x^•_t), exactly. The noise realisations cancel. So:
- whenever δ = 0, the twin letter **is** the perceived letter;
- Θ's actor-own slopes, which were fitted on perceived letters, meet a regressor with exactly the perceived law;
- CT2's P♮(a) and CCT2-m1 are settled exactly on those channels and remain on room-path channels only.

P♮(b), the population's need-persistence confound in Θ_own, is untouched. It is a property of population data, not of the twin (U1).

### P4 (separation: the residual carries no command except through model error, and the twin reads no residual)
On declared components the actual run is exact, so r on render-read channels is pure sensor noise, independent of every command. On room-path channels:

  r_t = [ℋ_true − ℋ_θ](Y_𝔓(x^•_t)) + noise.

Its dependence on her (need-tilted) commands is exactly ℋ_θ's model error. That is class 2, corrected in expectation by L1.

(TL) on room-path channels never reads r. So the twin is exact per path whatever ℋ_θ's error. The price is that the room-path twin letter matches the perceived letter only up to that error and a fresh noise draw (A1).

The alternative, injecting r into the twin as a Kalman correction, would make the twin track the real room. But it would carry model error × gap into her own law and let ρ♮ multiply it. It is the excluded row (S-inj, §11).

This is the classical separation fact: under an exact linear model, the estimation error and the innovations are independent of the control sequence (Anderson and Moore 1979). The operation uses it only where it is exact (declared components) and refuses it where it is not.

### P5 (what the split can represent; expressivity)
- **(a)** For a fixed configuration, (AT) is the minimum-mean-square-error source separation of a linear-Gaussian mixture. Over configurations, it is the exact posterior mixture. The parts sum to o (S3).
- **(b)** The keys are produced by running her body on commands. So a change of her command (actual against twin) changes her key and leaves the others' keys alone. Attribution is therefore counterfactual-aware: "what would be left of this sound had she not moved like that" is ζ^{¬self} recomputed with ŷ^♮ in the self key. That is a read, never an act argument at the reference.
- **(c)** A responsibility can be soft. Simultaneous laughter, overlapping speech and a smile met by a smile are each divided among sources by prediction error, not by a declared rule about which sensor belongs to whom. Illustration only, not a part: in overlapping laughter, intake counts the share explained by his run, whatever it resembles.
- **(d)** With J_g = {self} the operation is the join's perceive. With J_g = {self, b} and hard responsibilities it is an echo canceller with a double-talk detector. With the self key at ŷ^♮ it is CT2's twin read of the same sensors. Each is a special case.

### P6 (the lift is the same generator)
b's letters in her chart are Y_𝔓(x^b) with x^b driven by û_b, the posterior command of her own program. So every improvement of her chart and transduction that L1 and L2 make from her own reafference changes how she reads others, with no site on others for that purpose. What she learns by moving her own face is, structurally, what she reads others with. This is Principle 3, and the field's proposal (Wolpert, Doya and Kawato 2003; Pickering and Garrod 2013), with her own forward model reused rather than duplicated.

---

## 6. What reafference and self-monitoring imply for the tick (summary)

1. **Order.** Efference copies at emission; prediction of every run before sensing; the split before any belief step.
2. **Intake reads exafference only.** The own-voice mask is a case of this, and it now covers every sensed group on which her acts can land, with no list kept by hand.
3. **No waiting.** The act reads the predicted present. Delays are learned inside ℋ_θ within declared brackets, and late feedback corrects only through L1.
4. **Two loops.** The inner loop is acceptance on the actual run. The outer loop is the residual r, which teaches her body and never her own law.
5. **One chart.** Self and others are read in the same chart through the same plant program, so her reafference residuals calibrate her reading of others.
6. **Proposal and acceptance are typed.** The proposal comes from the twin run and acceptance happens on the actual run. That is the one sentence the critics asked the host to add (CCT1 §9.3), here derived from the routing.

---

## 7. Against existing operations

- **Softmax attention.** (AT) is a softmax over sources, with the query the sensed event and the scores negative Mahalanobis prediction errors. It differs in three ways:
  - attention's keys are linear projections of stored tokens, while (AT)'s keys are produced by running a dynamical generator on a command, so they can be re-keyed counterfactually (P5 b);
  - the values are innovation shares with an exact sum constraint, not convex mixtures of stored values;
  - the output is typed by source, and that type decides which law may read it.

  Attention has no notion of whose a token is, and no second copy of itself driven by a different input.
- **Linear attention, SSMs (S4, Mamba).** Each run is a state-space recurrence (linear where the program is). An SSM can represent the twin only if it is given u^♮ as an input. Mamba's selectivity gates the input by its content but cannot evaluate the same recurrence on two input tapes with shared noise and route the outputs to different consumers. The difference is the pair and the typing, not the recurrence.
- **Fast weights and delta-rule memories.** L1 is a delta rule (Widrow–Hoff/NLMS on the residual). What differs is which residual is admitted (reafference only) and that the twin never writes.
- **Memory networks, the NTM.** No addressable memory is added. The split's retrieval is over generators, not slots.
- **Hopfield networks.** One step of (AT) at equal covariances is one modern-Hopfield retrieval over the predicted patterns (Ramsauer et al. 2021, prior reading). Again the patterns are generated by commands, not stored.
- **Predictive coding and active inference.** Prediction errors drive updates there too, and sensory attenuation is modelled as reduced precision on self-generated input (Brown, Adams, Parees, Edwards and Friston 2013). The structural difference: in active inference, movement is produced by reflexes that fulfil proprioceptive predictions, and those predictions carry the agent's preferences as priors. The predicted reafference is therefore already need-laden, and a need-free counterpart needs a second generative model with flat preferences. Here the command and its need-free proposal are separate draws on one tape, so the twin is the same generator on the other draw, exact and cheap.
- **Closer prior work.**
  - *MOSAIC* (Wolpert and Kawato 1998; Haruno, Wolpert and Kawato 2001; prior reading): responsibility as a softmax of forward-model errors, used to select controllers. Here it splits a mixture by source, and the forward models are one generator on different command tapes.
  - *Smith predictor and internal model control* (Smith 1957; Garcia and Morari 1982): the actual run is IMC's model branch. The twin is IMC run on a counterfactual command, which IMC never does.
  - *Iso-Dream* (Pan et al. 2022) and *Denoised MDPs* (Wang et al. 2022, prior reading) split a learned world model into controllable and uncontrollable branches by inverse dynamics. That split is by **controllability**. Need's push and the habit's are both controllable, so they cannot separate them. This operation splits by **command source** on one generator.
  - *ICM* (Pathak et al. 2017, prior reading) keeps the features an inverse model can predict. That is a representation choice with no counterfactual.
  - *Twin networks and Gumbel-max counterfactuals* (Balke and Pearl 1994; Oberst and Sontag 2019; prior reading) need abduction of the noise. She holds her noise on the tape and her body is a program, so none is needed (CT2's Prop. PS, now extended through the plant).
  - *Acoustic echo cancellation with double-talk detection* (Hänsler and Schmidt 2004, prior reading) is (AT) on one group with hard responsibilities (P5 d).
  - *DIVA* (Guenther 2016, prior reading) and *state-feedback control* (Houde and Nagarajan 2011) supply the predict-then-correct order and the one-chart reading. Neither has a typed counterfactual copy.

**What is new, stated narrowly.**
1. One declared generator evaluated on typed command tapes with a shared exogenous tape, so that the efference twin, the plant twin and the lift are one object (P2 b, P6).
2. The split of the sensed stream by counterfactual-capable keys before any belief reads it, with the IS-9 mask as a case (§2.2, P5).
3. The rule that the twin reads no residual where the transduction is learned, which keeps the twin exact per path at the price of a fresh draw (P4).

---

## 8. What it can do that the join cannot, and the reverse; entering the join

**What it adds to the join (CT1 with CT2–CT6):**
- the plant door closed by derivation: the proposal reads x^♮;
- the body door made a typed row with the gap computed either way (§2.5);
- noise-exact twin letters on declared channels (P3);
- an exact counterfactual of her body without model error where the body is a program, where CT2's twin carried ℛ_θ's error as an A1 item;
- source attribution of mixed sensory events, with intake defined as exafference instead of a declared mask;
- the lift of others and the twin of herself on one generator, so learning her own body improves reading others (P6);
- delay compensation stated as part of the tick.

**What the join does that this operation cannot.** Everything else:
- beliefs about other parties' laws and the pair (CT4);
- literal routing and Claude's reinterpretation (CT3);
- manner learned through the mirror slot;
- the store and the commit;
- the certificate (CT5).

This operation is the self-and-senses part of the tick. Alone it is not an internal state that learns a life. It is how one enters the tick without letting her own physical state carry need.

**The count (CCJ3's convention).**
- **Write rules: 2.** The runs' steps and the split are inside the tick. The commit is unchanged.
- **Kinds of state: 2.**
  - x^♮ (plant and body) is a carried need-free statistic (CT1 item 9).
  - x^• is p⁰'s plant and body blocks.
  - x^b is the lift's latent state.
  - The activity configuration a is one more index root per mixed group in 𝒬⁺.
  - The stored twin letters and keys are fields of existing store entries.
- **Exceptions: 8 folded, 14 apart, unchanged.**
  - C2's "the plant's longest physical commitment" becomes "which components of 𝔊 are declared programs, and the declared latency brackets". It is the same clause and is now derivable: the carry is (GAP).
  - A1 gains the split's mixture-model error (the mask residual, §2.2) and the room-path twin's fresh draw.
  - A1 loses CT2's "ℛ's model error in the twin path" on declared channels.
- **Replaced:**
  - CT2's ℛ_θ/𝔓̄_θ twin, on declared components;
  - CT1's π^{(1)} production image and the 𝔭 column read by the proposal;
  - the echo mask as a separate rule;
  - the production map 𝔓_self as a block separate from the plant (it is Y_𝔓 ∘ F_𝔓).

**Unity:** it enters the join without a new rule or a new kind of state, and it replaces parts of it.

---

## 9. Constants

| Constant | Status | Argument |
|---|---|---|
| F_𝔓, clip, occupancy domain, Σ_𝔓 | structural (declared program) | her body is innate physics (Principle 3) and a program, which is what makes the twin exact |
| f_𝔅 (leak, satiation physics) | structural (declared) | the innate body (Principle 2) |
| which components are declared vs learned | structural (C2) | a fact of the box, not tunable |
| latency brackets d_g | structural (declared box timing) | sets which predicted present the act reads |
| ω_𝔓, ω_𝔅 | not this design's: the line's reading of "world" | the reference follows the record; nothing is chosen here |
| K_θ, I_θ, ℋ_θ, g_φ | learned parameters (L1–L3) | sites as in §4 |
| π_g(a \| p⁰), Σ_j, R_g | learned parameters (L5); Σ_j for the declared runs comes from the program's noise stage | who emits when, and how sharply each source predicts |
| source sets J_g | structural | which bodies can physically reach which sensor: a fact of the box (her voice reaches the microphone; nothing of hers reaches the camera on him) |
| linear mixing M_{g,j} at the sensor | structural, with a row | true for sound pressure at a microphone; feature-level groups use the join's chart instead. Row: mixing in a learned feature space, at A1 cost |
| ε^♮'s law 𝒩_sv | structural (declared sensor noise) | CT2's |
| fading rates, Θ, PT′'s constants | the join's | unchanged |

There is no hand-set table, and no constant names a situation.

---

## 10. Cost
Per tick:
- one extra plant-program step and one body step (the twin);
- one plant step per present party (the lift, already in the join);
- for the microphone group, a softmax over 2^{|J_g|} ≤ 8 configurations with |J_g| ≤ 3, at feature dimension d_g: O(8·d_g³) at most, and O(8·d_g) with the diagonal covariances that are the reference.

At S4 the muscle model runs twice. If that is too slow live, the twin's plant may run on the program's reduced linearisation, at the cost of an A1 item for the twin (the only place exactness would be traded). That row is shown, not taken.

Memory: one more plant and body state per tick, and one twin letter and key per stored window.

---

## 11. Failure modes, and rows not taken

1. **The physical carry can be long.** A long committed utterance carries a need's physical image for its length. This is real and bounded by the program, and it enters no record of hers (P1 b). The shorter the issued voice unit, the shorter the carry: a plant declaration.
2. **Body gaps can last.** Under ω_𝔅 = •, a slow body coordinate holds a need's consequences for its physical lifetime. That is the reading's content, not a leak.
3. **Split errors.** With poorly predicted sources (his voice in a new room), responsibilities blur and some of her voice counts as his intake. The mask residual is booked in A1. The split's prior from p⁰'s occupancy beliefs bounds it.
4. **The room-path twin drifts from the real room.** It is exact per path but uncorrected by the real room (P4). In a never-needy life its letter differs from the perceived letter by ℋ_θ's error and a noise draw.
5. **(S-inj), not taken:** inject r into the twin. It tracks the room, but it carries model error × gap into her own law at ρ♮'s persistence. This is the same defect class as CCT1-S1, so the row is excluded.
6. **Lift misattribution.** If her plant program cannot produce a display of b's (a range limit), û_b saturates and b's letter is clipped in her chart. Reading others through one's own body has this limit (Principle 3 accepts it).
7. **Coverage at reduced S4 fidelity** (§10).

---

## 12. Where the operation leaves room (neutral; nothing decided)

| Switch or reading | Where the operation leaves room |
|---|---|
| **IS-9's "world"** (a reading of a binding constraint) | the indices ω_𝔓 and ω_𝔅 of §2.5. Both runs are always computed, and the gates and present costs are actual under both. The reference rows reproduce Report 96's record (plant: world at present only, through the twin; body: world) |
| **ϑ_N** | the gap δ and its score (P2 c) are the natural argument of its site; at 0 nothing of the gap is written |
| **(a), whether warmth she provoked counts; `attn.feeds`** | the split attributes by body, not by cause: his emission is his part whatever caused it. A further split of his part into "what his law predicts from her actual act" and the rest (a social reafference) is computable on the same keys. Whether intake reads the whole or the rest is the switch's content |
| **`own.time`** | whether e_t (time and the body's leak) runs for the runs during her absence |
| **`mourn.drains`, `detach`, `letgo.operator`, `hostile.binds`, L27, `protest.valued`, `ache.ages`, `seek.forecast`** | untouched. The operation writes no belief about a party; it supplies b's attributed letters to the laws that hold those switches |
| **K4 readings** | χ^{K4} on L1 (adapting during double-talk) and whether π_g may read his occupancy for a sample weight (§4) |
| **K9 / Q36** | no text and no call are added |

---

## 13. Checks (/tmp/claude-0/cu1/checks.py → checks.out)

| | What | Result |
|---|---|---|
| S1 | a 2-state linear plant; the actual run on u^{(1)} + a 100-tick tilt and the twin on u^{(1)}, with shared sensor noise. Two things are checked: the gap against its convolution (GAP), and the twin letter o − (Hx^• − Hx^♮) against Hx^♮ + η | max error 6.7·10⁻¹⁶. The twin letter is identical (assert at 10⁻¹²). The gap is 1.5 at the tilt's end, 0.010 after 50 ticks and 8·10⁻¹² after 250: the plant's settling only |
| S2 | CCT1's C1 recursion: proposal θz + c·(plant read), with the plant read = actual plant or twin plant; mark 1 800 ticks after satiation | actual: nonzero in every cell (up to 3.5·10⁻⁷ at λ = 0.01 in these parameters); twin: exactly 0 in every cell |
| S3 | (AT)'s Wiener split on a 2-source, 2-dimensional mixture | the parts plus the noise share sum to the innovation exactly |

---

## 14. Sources

**Checked this session (record and abstract):**
- Houde, J. F. and Nagarajan, S. S. (2011). Speech production as state feedback control. *Frontiers in Human Neuroscience* 5:82. doi:10.3389/fnhum.2011.00082.
- Wolpert, D. M., Doya, K. and Kawato, M. (2003). A unifying computational framework for motor control and social interaction. *Phil. Trans. R. Soc. B* 358:593–602. doi:10.1098/rstb.2002.1238.
- Niziolek, C. A., Nagarajan, S. S. and Houde, J. F. (2013). What does motor efference copy represent? Evidence from speech production. *J. Neurosci.* 33(41). doi:10.1523/JNEUROSCI.2137-13.2013.
- Lind, A., Hall, L., Breidegard, B., Balkenius, C. and Johansson, P. (2014). Speakers' acceptance of real-time speech exchange indicates that we use auditory feedback to specify the meaning of what we say. *Psychological Science* 25(6):1198–1205. doi:10.1177/0956797614529797.
- Pan, M., Zhu, X., Wang, Y. and Yang, X. (2022). Iso-Dream: isolating and leveraging noncontrollable visual dynamics in world models. *NeurIPS*. arXiv:2205.13817.

**Prior reading (not re-checked):**
- von Holst, E. and Mittelstaedt, H. (1950). *Naturwissenschaften* 37:464–476.
- Sperry, R. W. (1950). *J. Comp. Physiol. Psychol.* 43:482–489.
- Wolpert, D. M., Ghahramani, Z. and Jordan, M. I. (1995). An internal model for sensorimotor integration. *Science* 269:1880–1882.
- Wolpert, D. M. and Kawato, M. (1998). *Neural Networks* 11:1317–1329.
- Haruno, M., Wolpert, D. M. and Kawato, M. (2001). MOSAIC model. *Neural Computation* 13:2201–2220.
- Jordan, M. I. and Rumelhart, D. E. (1992). Forward models: supervised learning with a distal teacher. *Cognitive Science* 16:307–354.
- Levelt, W. J. M. (1983). Monitoring and self-repair in speech. *Cognition* 14:41–104.
- Levelt, W. J. M. (1989). *Speaking*. MIT Press.
- Hartsuiker, R. J. and Kolk, H. H. J. (2001). *Cognitive Psychology* 42:113–157.
- Guenther, F. H. (2016). *Neural Control of Speech*. MIT Press.
- Pickering, M. J. and Garrod, S. (2013). *Behavioral and Brain Sciences* 36:329–347.
- Crapse, T. B. and Sommer, M. A. (2008). *Nat. Rev. Neurosci.* 9:587–600.
- Blakemore, S.-J., Wolpert, D. M. and Frith, C. D. (1998). *Nat. Neurosci.* 1:635–640.
- Brown, H., Adams, R. A., Parees, I., Edwards, M. and Friston, K. (2013). *Cognitive Processing* 14:411–427.
- Shadmehr, R., Smith, M. A. and Krakauer, J. W. (2010). *Annu. Rev. Neurosci.* 33:89–108.
- Smith, O. J. M. (1957). *Chem. Eng. Prog.* 53.
- Garcia, C. E. and Morari, M. (1982). *Ind. Eng. Chem. Process Des. Dev.* 21.
- Anderson, B. D. O. and Moore, J. B. (1979). *Optimal Filtering*. Prentice-Hall.
- Jacobs, R. A., Jordan, M. I., Nowlan, S. J. and Hinton, G. E. (1991). *Neural Computation* 3:79–87.
- Ramsauer, H. et al. (2021). Hopfield networks is all you need. *ICLR*.
- Wang, T. et al. (2022). Denoised MDPs. *ICML*.
- Pathak, D. et al. (2017). Curiosity-driven exploration by self-supervised prediction. *ICML*.
- Balke, A. and Pearl, J. (1994). *AAAI*.
- Oberst, M. and Sontag, D. (2019). *ICML*.
- Hänsler, E. and Schmidt, G. (2004). *Acoustic Echo and Noise Control*. Wiley.
