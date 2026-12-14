# CO5: The race on a two-party projection. The fast loop is one continuous-time occupancy chain over every party's emission channels, carried as index roots of the join's fast layer. Each tick projects it forward over lag, conditions it at the boundary on what happened, and lets her act only on her own transitions. Her transition rates are the habit's rates tilted by the exponentiated difference in cost-to-go, an h-transform restricted to the coordinates she controls. Each transition is launched against the projection at that channel's own body latency and drawn by thinning, with its uniforms on the tape. Turn onset, gap, overlap and its resolution, short responses inside the other's talk, and re-opening of what was just said are regions of one learned path law. None is named. At satiation her rates are exactly the habit's

Designer CO5, round CO (widening; full pace), 2026-12-14. Slot (00-brief.md, CO5 row): *new field: conversation analysis and turn-taking (Sacks, Schegloff and Jefferson 1974; Levinson and Torreira on timing; Stivers et al. 2009 on universal gaps; Schegloff on repair). The fast conversational loop. Turn onset, timing, overlap and repair as coordinates of the tick, learned, with nothing named; what the join's tick length and the dyad's loop imply for timing; how her face and voice act inside a turn.*

**Read.** Round CO's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md (the decisions and the carried IS-9 constraints); constraints.md §1–3 with the 2026-12-01 annotations; report.md (the summary, Report 90, the open-questions list); round CN: CN1 §§0–2, 6–10 (the host), CN5 §§0, 4, 7 (the dyad and the floor, the design my slot touches), CN2 §§0–2 (the call to Claude and its timing wire), CN4's header and act law; the slot tables of critic-CCN1.md §11, critic-CCN2.md §10 and critic-CCN3.md §§8, 14 (CCN3 proposed this slot: "nothing named (no turn rule); the loop gain at satiation (CN5's table); the count"), and CCN3 S1 on CN5 (the source clause for borrowed priors).

**Primary sources.**
- *Read this session, in the original (full text or abstract and results as stated):*
  - Stivers, Enfield, Brown, Englert, Hayashi, Heinemann, Hoymann, Rossano, de Ruiter, Yoon and Levinson, "Universals and cultural variation in turn-taking in conversation", *PNAS* 106(26):10587–10592, 2009 (PMC2705608). Ten languages; response offsets with overall mode 0 ms, median +100 ms, mean +208 ms; language means from +7 ms (Japanese) to +469 ms (Danish); answers faster than non-answers, confirmations faster than disconfirmations, visible responses (mostly nods) faster than vocal-only ones (multivariate estimate −87 ms), responses faster when the questioner gazes at the recipient.
  - Levinson and Torreira, "Timing in turn-taking and its implications for processing models of language", *Frontiers in Psychology* 6:731, 2015 (PMC4464110). Modal floor-transfer offset near 200 ms (Heldner and Edlund's data), about 60 % gaps and 40 % overlaps there; in their Switchboard analysis, overlaps 30.1 % of transfers, modal overlap 96 ms, overlap under 5 % of the speech stream, median inter-pausal unit 1227 ms; production latencies of 600 ms for one word (Indefrey and Levelt 2004) to about 1500 ms for a sentence; gaps of 700 ms or more go with dispreferred responses (Kendrick and Torreira 2015); their sketch: comprehension passes the gist to production early, production formulates and buffers articulation, and release waits on a go-signal from turn-final cues, with about 200 ms of articulatory preparation.
  - Ekstedt and Skantze, "Voice Activity Projection: self-supervised learning of turn-taking events", Interspeech 2022 (arXiv 2205.09812), abstract and introduction: predicting both speakers' future voice activity as a self-supervised target; threshold-on-silence policies either interrupt or are sluggish.
  - Défossez et al., "Moshi: a speech-text foundation model for real-time dialogue", arXiv 2410.00037, 2024 (abstract and summary): two parallel audio streams, always listening and always generating (speech or silence), about 200 ms practical latency.
  - Dingemanse et al., "Universal principles in the repair of communication problems", *PLoS ONE* 10(9):e0136100, 2015 (abstract): other-initiated repair about once every 1.4 minutes across 12 languages; the most specific available initiator is preferred; repair sequences are short.
  - Nodelman, Shelton and Koller, "Continuous time Bayesian networks", UAI 2002 (abstract): each variable a finite-state continuous-time Markov process whose transition intensities are functions of its parents.
  - Bibliographic records only, this session: Schegloff, "Overlapping talk and the organization of turn-taking for conversation", *Language in Society* 29(1):1–63, 2000 (the overlap resolution device as an addition to the 1974 system); Wilson and Wilson, "An oscillator model of the timing of turn-taking", *Psychonomic Bulletin & Review* 12(6):957–968, 2005.
- *From prior reading, not re-checked this session:* Sacks, Schegloff and Jefferson, "A simplest systematics for the organization of turn-taking for conversation", *Language* 50(4):696–735, 1974; Schegloff, Jefferson and Sacks, "The preference for self-correction in the organization of repair in conversation", *Language* 53(2):361–382, 1977; Heldner and Edlund, "Pauses, gaps and overlaps in conversations", *J. Phonetics* 38:555–568, 2010; Ward and Tsukahara, *J. Pragmatics* 32, 2000 (prosodic cues for short listener responses); Gravano and Hirschberg, *Computer Speech & Language* 25, 2011 (turn-yielding cues); Skantze, "Turn-taking in conversational systems and human-robot interaction: a review", *Computer Speech & Language* 67, 2021; Ekstedt and Skantze 2020 (TurnGPT); Nguyen et al. 2023 (dGSLM, two-channel spoken dialogue modelling); Mei and Eisner 2017 (the neural Hawkes process); Todorov 2009 (linearly solvable MDPs, including continuous-time jump forms); Kappen 2005; Theodorou and Todorov 2012 (relative entropy and free energy dualities); Doob's h-transform; Neuts 1981 and Asmussen's *Applied Probability and Queues* (phase-type laws, dense in the laws on [0, ∞)); Lewis and Shedler 1979 (thinning); Friston and Frith 2015 ("A duet for one"; active inference, communication and turn-taking); Andersen, Borgan, Gill and Keiding 1993 (counting-process likelihoods).

**No validation was run.** No simulation of her, no scripted partner, no gate, no benchmark. Six equation checks (S1–S6, §12) are in /tmp/claude-0/co5/checks.py. Each evaluates a limit, a closed form or an identity on a four-state chain that is not a model of her or of anyone.

**Independence.** I read no other round-CO design.

---

## 0. The operation in one paragraph

Conversation analysis gives the fast loop four facts that any operation must meet. None of them is a rule to build in.
- Transitions are **projected, not detected**: people start about 200 ms after the other stops, while producing even one word takes about 600 ms.
- Allocation is **local**: at each moment, whoever starts first has started. No one schedules it.
- "One at a time" is a **statistical regularity** of coupled starts and stops, not a law. Overlap is common, mostly brief, and resolved beat by beat.
- **Timing carries meaning**: a long gap forecasts a different sequel than a short one.

My operation takes these as the shape of one object and adds no rule.

1. **The occupancy chain.** For every party p present (she is p = 0; each person copy c of the join is a party) and every emission channel k of the box (voice activity, prosody, face motor activity, head and gaze, the plant's own buffers), a finite latent chain z^{p,k} with learned states. Its transition rates depend on its parents' current states (other channels, other parties) and on the join's continuous fast state x. This is a continuous-time Bayesian network (Nodelman et al. 2002) laid **inside** the join's fast layer: the product of the chains is part of the configuration index J, and the join's IMM step over a tick h is its transition kernel exp(hQ). It is not a new kind of state.
2. **Predict over lag: the projection.** The tick already predicts one step. The projection Π_t(ℓ), ℓ ∈ (0, L], is the same predict step iterated over lag: the law of every party's occupancy up to t + ℓ, with her own future rates set to her current act law. It is a read.
3. **Condition at the boundary.** What happened in (t, t+h] conditions the chain exactly: a point-process log-likelihood site on the party's rate blocks (a log-score site, as on every categorical channel of the join).
4. **Act on her own transitions only: the restricted h-transform.** Her transitions (launches into a plant buffer, releases, stops, abandons) are the controllable coordinates 𝒞. Their rates are
   β_j(z) = α^hab_j(z, f_t)·exp(−[V_t(z^{+j}) − V_t(z)]),  j ∈ 𝒞,
   where V_t is the cost-to-go over the projection's horizon. V_t solves a backward equation in which **the other parties' transitions keep their world rates**. This is the join's Gibbs tilt of the habit, written on path measures and restricted to what she controls. A tilt of the full path measure would also tilt his rates, believing he will yield because she would like him to: the evidential act in path form, excluded (P2).
5. **Latency is body.** Each of her channels carries the plant's latency law as phase-type stages, learned from her own plant record. A launch enters stage 1 of channel k's pipeline, and content becomes releasable only on reaching the last stage. So each channel's decisions are made against the projection at that channel's own lag: the face at one frame, voice release at a few hundred ms, words through Claude at the Claude call's latency. The fast loop never waits. A channel whose content is not ready simply has a release rate of zero, and the others act.
6. **Draw by thinning, uniforms on the tape.** Within the tick, each of her flip times is drawn exactly in continuous time by thinning (Lewis–Shedler). Its uniforms are tape: never a target, always an instrument. So her timing carries its own instrument for what her timing does to him, with no floor on timing coordinates (CN5's restriction kept).

**The one-line form** (inside rule 1's tick; everything new is a read or a coordinate of an existing kind):

  Q_θ(z, x) = Σ_{(p,k)} Q^{p,k}_θ(z_{Pa(p,k)}, x)  (one coordinate changes at a time),
  Π_t(ℓ) = π_t · 𝒯exp(∫_0^ℓ Q_θ^{β_t}(s) ds),
  −∂_s V(z) = c_s(z) + Σ_{j∉𝒞} α_j(z)[V(z^{+j}) − V(z)] + Σ_{j∈𝒞} α^hab_j(z)[1 − e^{−(V(z^{+j}) − V(z))}],  V(·, t+H) = 0,
  β_j = α^hab_j·e^{−(V(z^{+j}) − V(z))} (j ∈ 𝒞),  flip times by thinning with uniforms U on the tape,
  c_s(z) = Σ_k γ_{t,k} q̂_k(z, s) + v_t(z, s),   (RACE)

with π_t the filtered law of the joint occupancy (her coordinates known, the others' inferred), Q^{β} the generator with her rates set to β, q̂_k the running forecast cost of body coordinate k read through the join's exactly weighted imagination (CN1 §2.7, CN4), γ_{t,k} the present gates (exactly zero on the set region), and v_t the curiosity cost of the load coordinate E.

**What enters the join.** No rule and no kind of state are added. There is one replacement inside the act: on occupancy coordinates, the join's one-step Q̂ (cost under habit continuation) becomes the cost-to-go V of the tilted process, which is the same Gibbs tilt computed to its fixed point over the horizon (P1). There is one fact for CN5's satiation table: a timing habit must read the projection of the other, so the fast loop is closed at satiation through the habit, and Cor. C1's premise fails on these coordinates (§4.3). **The count stays at 2 write rules and 2 kinds of state.** Exception A1 widens by three approximations (§7).

---

## 0.1 What the field gives, as constraints on the operation (not as parts)

| Finding (source) | What it forces on any operation | Where it lands here |
|---|---|---|
| Gaps are short (mode 0–200 ms), production is long (≥ 600 ms per word, about 1500 ms per sentence) (Stivers et al. 2009; Levinson and Torreira 2015, citing Indefrey and Levelt) | Release must be decided against a **forecast** of the other's transition, not on detecting it; preparation must start before the other's turn ends | the projection Π_t over lag; launches at the channel's latency (P4) |
| Plan early, buffer, release on a late cue (Levinson and Torreira's sketch, with about 200 ms of articulatory preparation) | A two-stage structure: a slow launch and a fast release | not built in: it is the optimal structure whenever the latency vector has one slow and one fast stage (P4(c)) |
| Locally managed, party-administered allocation; the first starter takes it (Sacks et al. 1974) | No scheduler, no global turn variable; each party's start is its own hazard, read against the others' | the race: independent controllable hazards against learned uncontrolled ones |
| One at a time is a strong tendency; overlap is about 30–40 % of transfers, mostly brief (Heldner and Edlund; Levinson and Torreira) | Mutual inhibition as **learned rate dependence**, not exclusion; overlap must be representable and resolvable | parents in the occupancy chain; joint states have finite, learned exit rates |
| Overlap resolved beat by beat (Schegloff 2000) | Exit rates from joint occupancy must depend on time spent there | phase-type stages on every chain (§2.1) |
| Answers faster than non-answers, confirmations faster than disconfirmations; long gaps forecast a dispreferred sequel (Stivers et al.; Kendrick and Torreira) | The **lag** at which a transition happens must be able to predict content: timing as evidence | the boundary site conditions the continuous fast state x through the chain's dependence on x; gap length enters every other law as a forward input |
| Visible responses are faster (Stivers et al., −87 ms) | Channels with shorter body latency should act earlier | per-channel latency stages; the face's latency is one frame (P4) |
| Cross-language means differ by up to about 250 ms either side (Stivers et al.) | Tempo is a learned, per-party parameter, not a constant | rate blocks per copy, pooled to the population prior |
| Other-initiated repair about every 1.4 minutes, short, most specific initiator preferred (Dingemanse et al. 2015); self-repair preferred (Schegloff, Jefferson and Sacks 1977) | Content near a transition must be able to re-address the immediately preceding content after a forecast failure | nothing built: emerges through the load coordinate and the window in Claude's context (§5, illustration) |
| Turns tied to cycles of readiness at the syllable rate (Wilson and Wilson 2005) | Rates may depend on a phase of the other's rhythm | a learned cyclic chain is a noisy oscillator; nothing named (§5) |

---

## 1. Objects

**From the join (CN1 host), taken as given.** The state X_t = (q_t, 𝒮_t). The fast conditional-Gaussian layer over configurations J with IMM mixing. Copies c with fast states m_c. The command u = (y, v, τ, s, k) (face, voice, timing, composition, draft). The act's Gibbs tilt of the habit with present gates γ_{t,k}. Imagination's exact weights. The floor ξ on face and voice. The tape. The handlers (living, replay, rollout, shadow). Rule 2's log-score bets on finite spaces.

**New coordinates of the tick (all of existing kinds).**

| Object | Shape | Kind | Written by |
|---|---|---|---|
| parties 𝒫_t | {0} ∪ {copies present} | read (presence is the box's availability mask) | — |
| emission channels 𝒦 | the box's channels: her y, v, words-in-flight, plant buffers; his face, head and gaze, prosody, voice energy, word times | box | — |
| z^{p,k} ∈ {1..n_{p,k}} | one finite chain per (p, k); states unnamed | **index root** of the fast layer (CN1 §1.3's roots ι) | rule 1 (filtering); n_{p,k} and parents by rule 2 |
| stages r_{p,k} | each chain's states expanded into phase-type stages | part of the same root | rule 2 (stage count) |
| her plant pipeline g^k ∈ {empty, stage 1..r^lat_k, ready} | per channel; the buffer is a plant fact (content held or not) | **index root** observed by her (her own plant) | rule 1 |
| rate blocks θ^{p,k} | log α^{p,k}_{i→i′}(z_{Pa}, x) = a_{ii′} + b_{ii′}ᵀφ(z_{Pa}) + w_{ii′}ᵀx (a GLM in the parents and the fast state), per copy θ_c = θ_self-pop + Δ_c | **blocks of q** (Gaussian posteriors) | rule 1 |
| her latency law per channel | phase-type (Erlang mixture) parameters fitted to her own plant's launch→ready intervals (Claude call, speech synthesis start, render) | block of q (plant block) | rule 1 |
| habit rates α^hab_j(z, f_t), j ∈ 𝒞 | same GLM form, features f_t including the projection read | habit block | rule 1 (record loss on her pre-tilt draws) |
| Π_t(ℓ), ℓ ∈ (0, L] | factorised marginals of each chain over a lag grid of step h | read | — |
| V_t(z, ℓ) | cost-to-go on her reachable configurations | read | — |
| U (thinning uniforms) | per controllable flip | tape (in the store's records) | rule 1 |

**Lag and horizon.** The lag grid has step h (the tick) up to L. L must cover the slowest channel's latency at a high quantile (the Claude call), so L ≈ 3–5 s. That is a structural choice argued in §4.1. The horizon of V is H = L.

**The words channel.** A Claude call is a launch on the words pipeline. Its content is CN2's composition s_t and the window W_t at the launch time. Its drafts become ready when the last stage is reached. Releasing a ready draft begins her speaking. CN2's "call-timing wire" is exactly the launch flip's time; §6.2 bounds it.

---

## 2. The operation

### 2.1 The occupancy chain inside the fast layer

The joint occupancy z = (z^{p,k}) evolves as a continuous-time Markov chain conditional on the fast state x and on the blocks θ. Its generator changes one coordinate at a time:

  Q_θ(z → z′ | x) = α^{p,k}_{z_{pk} → z′_{pk}}(z_{Pa(p,k)}, x)  if z and z′ differ only at (p, k);  0 otherwise.   (CTBN)

- **Parents.** Pa(p, k) ⊆ every other coordinate of every party. The parent graph starts from a sparse innate menu (each channel reads its own party's channels and the same channel of the other parties) and grows by rule 2's commits on the flip stream's log score.
- **The fast state as modulator.** x (the join's conditional-Gaussian layer, including his fast state m_c) enters every rate through w_{ii′}ᵀx. So everything the join already infers (his inferred causes, her body, the content of what was just said, as embedded by the frozen text encoder) can change when anyone starts or stops. The chain is Markov-modulated by a continuous state, and the continuous state's laws are in turn switched by z (the IMM structure). This two-way coupling is the join's own switching structure, read on the occupancy roots.
- **Durations.** Each state of a chain is a block of r stages traversed in sequence, with exits from any stage. Phase-type laws are dense in the laws on [0, ∞) (Asmussen). So any sojourn law (a gap's, an overlap's, a stretch of talk's) is representable as r grows, and exit rates can depend on time already spent (Schegloff's beat-by-beat resolution needs this). Rule 2 adds stages where the log score pays for them.
- **Her coordinates are observed by her.** Her own chains are her commands and plant states, known exactly. The other parties' chains are latent, emitted into his sensor features through the fast layer's emission laws (the same conditional-Gaussian sites as every channel), so the filtered law π_t is over his stages only.

*Why a factorised generator.* The joint space is ∏ n_{p,k}·r_{p,k}, exponential in the number of channels. The factorised generator keeps the parameter count linear in the parents. Changing one coordinate at a time is exact in continuous time: two independent clocks fire simultaneously with probability zero. Inference uses the factorised (mean-field or EP) approximation the join already books for its index roots (A1).

### 2.2 Predict over lag: the projection

  Π_t(ℓ) = π_t · 𝒯exp(∫_0^ℓ Q_θ^{β_t}(x̂_{t+s}) ds),  ℓ ∈ {h, 2h, …, L},   (PROJ)

with Q^{β_t} the generator in which her controllable rates are her current act rates (§2.4), and x̂_{t+s} the fast state's predictive mean (the join's predict step). Computed factorised, it is the forward Kolmogorov equation of each chain driven by the others' projected marginals: L/h steps per tick.

- **Shift.** Π_{t+h}(ℓ) and Π_t(ℓ + h) differ only by what was observed in (t, t+h]. So the projection is warm-started by a shift of the lag axis and corrected by the boundary update. This is the shift semigroup on the future. It costs one new lag at the far end per tick, plus the correction.
- **What the projection says.** For each party, channel and lag: the probability that each transition will have happened by then. Its hazard read, ĥ^{p,k}_t(ℓ) = −∂_ℓ log P(no change of z^{p,k} in (t, t+ℓ]), is the feature her habit reads (§2.4).
- **It includes herself.** Her own future rates enter the projection, so it is the joint forecast under her current act law. The act's V (below) uses the same forward–backward pair.

### 2.3 Condition at the boundary

Over (t, t+h], for each party's chain, the flips that happened and the time spent in each state give the counting-process log-likelihood (Andersen et al.):

  ℓ^{p,k}_t(θ) = Σ_{flips j in (t,t+h]} log α_j(z_{Pa}, x) − ∫_t^{t+h} Σ_{i′} α_{z_{pk}→i′}(z_{Pa}, x) ds.   (SITE)

- For **her own** chains this is exact (her flips are known).
- For **his**, the flips are latent. The site is the expected complete-data log-likelihood under the filtered stage posterior, an EP site of the kind the join's IMM conditioning already uses for index roots.
- The site enters rule 1's one generalised-Bayes step at the join's predictable weight m̂ for categorical channels. Rate blocks are Gaussian in (a, b, w), and the Gauss–Newton step on a Poisson-GLM site is the standard one.
- **Timing as evidence.** The same boundary update conditions x through the chain's dependence on x: a flip that came early or late, or did not come, moves the posterior over whatever x-directions its rate reads. This is how a long gap can become evidence about his inferred causes, if her data make it so. Nothing names "a long gap".

**Typing under the K4 readings (CN1's grammar).** His word times are T-typed and admissible as learning evidence under every reading. His voice energy, prosody, face, head and gaze are F-typed. Under the lax reading, his F-typed occupancy chains are learned on the living copy. Under readings (ii) and (iii), his F-typed chains' rate blocks are written on the shadow: the population prior's rates conditioned on his face as an input (K4b's population route), with only his word-time chain learned by living. In every reading his F-typed occupancy may be **conditioned on** as a parent of her habit (a forward input). Nothing his face writes is a learning target of her habit. The tape is never a target.

### 2.4 Act on her own transitions: the restricted h-transform

**The problem the act solves.** The join's act is a Gibbs tilt of the habit by need-gated forecast costs: q_a(u) ∝ π_hab(u | f_t)·e^{−Σγ Q̂_k(u)} (CN1 §2.6). On occupancy coordinates, u is not a vector but a **path** of her flips over the horizon. The Gibbs tilt of a path law is the minimiser of

  E_P[∫_t^{t+H} c_s(z_s) ds] + KL(P|_𝒞 ‖ P^hab|_𝒞),

over path laws P whose **uncontrolled transitions keep their world law**. KL acts only on the law of her own flips (the habit is a prior over her acts, not over him).

**Prop. 1 (the restricted h-transform).** For a jump process with controllable transitions 𝒞 at habit rates α^hab_j and uncontrolled transitions at world rates α_j, the minimiser has Markov rates

  β_j(z, s) = α^hab_j(z)·exp(−[V(z^{+j}, s) − V(z, s)]),  j ∈ 𝒞,

and leaves every j ∉ 𝒞 at α_j, where V solves

  −∂_s V(z) = c_s(z) + Σ_{j∉𝒞} α_j(z)ΔV_j + Σ_{j∈𝒞} α^hab_j(z)(1 − e^{−ΔV_j}),  ΔV_j := V(z^{+j}) − V(z),  V(·, t + H) = 0.   (HJB)

*Derivation.* The KL rate of a jump intensity β against α is β log(β/α) − β + α. The Bellman equation is −∂_sV = c + min_β Σ_{j∈𝒞}[β_j ΔV_j + β_j log(β_j/α^hab_j) − β_j + α^hab_j] + Σ_{j∉𝒞} α_jΔV_j. The minimiser is log(β_j/α^hab_j) = −ΔV_j. Substituting gives α^hab_j(1 − e^{−ΔV_j}) per controllable transition. ∎ *Check S2:* on a four-state chain (one controllable and one uncontrolled coordinate), integrating (HJB) agrees with brute-force soft value iteration at h = 10⁻³ to 3·10⁻⁴.

- **When everything is controllable**, φ = e^{−V} makes (HJB) linear (Todorov's linearly solvable case, Kappen's path integral): the Doob h-transform of the habit by φ. **With uncontrolled transitions it is not linear.** The uncontrolled part enters linearly in V and the controlled part in e^{−V}. So (HJB) is solved as a backward ODE over the lag grid: L/h steps on the factorised reachable configurations, warm-started by the shift (§2.2).
- **The cost.** c_s(z) = Σ_kγ_{t,k} q̂_k(z, s) + v_t(z, s). Here q̂_k is the join's forecast cost of body coordinate k under configuration z at lag s. It is read through imagination with exact weights, so need never biases the expectations inside it (CN4). v_t is curiosity's transported cost of the load coordinate. **No term names a configuration.** Joint occupancy costs something only if her learned laws forecast that it changes a body coordinate's future (for example, if her words spoken while he speaks are less often followed by his words conditioned on them, and an open need's forecast reads that).

**The draw.** In (t, t+h], each controllable flip j is drawn at rate β_j(z, s) by thinning. Draw a dominating Poisson clock at β̄ ≥ sup β_j; accept a candidate at s with probability β_j(z_s, s)/β̄, using uniform U. The uniforms are written to the tape. The flip time is exact in continuous time, so a voice onset can be scheduled at audio-sample precision although the tick is a video frame. The continuous coordinates (y, v) inside the configuration are drawn by the join's act as before, with the floor ξ on them.

### 2.5 Latency is body: launch, ready, release

Her channel k's pipeline g^k is a chain: empty → stage 1 → … → stage r_k → ready, with stage rates fitted to her own plant record (an Erlang mixture: mean d_k, spread d_k/√r_k per component; check S4). Her controllable transitions on channel k are:
- **launch** (empty → stage 1): begins preparation (a Claude call with the composition at this moment; a synthesis request; a motor program);
- **release** (ready and not emitting → emitting): available only from the ready state;
- **stop** (emitting → not emitting) and **abandon** (any stage or ready → empty).

Stage advances are **uncontrolled** (the plant's), so (HJB) treats them like his transitions: she cannot wish her pipeline faster.

**Prop. 2 (what latency forces; the structure Levinson and Torreira sketch, derived).** Let d^per be her perception latency for his transitions (sensor frame plus feature extraction, plus up to h of tick quantisation), d^rel_k her release latency on channel k, and d^lat_k her launch-to-ready latency.
- (a) **Reactive floor.** A release decided after his offset is perceived cannot begin before d^per + d^rel_k. If that exceeds the gap law her habit has learned, the habit's mass sits on releases launched before his offset is perceived: release becomes projective by necessity, not design.
- (b) **Launch must lead.** Ready content at his projected transition requires launch at least d^lat_k earlier. Under (HJB), a launch's ΔV includes the option value of having ready content when the projection says a transition is likely. That option value is positive only where the projected hazard at lag ≈ d^lat_k is not negligible. So launch timing is set by the projection at the slow channel's lag.
- (c) **Two stages emerge.** When d^lat_k ≫ d^rel_k (words: seconds against tens or hundreds of ms), the cost-to-go splits into a launch decided against a broad, long-lag projection and a release decided against the sharp, short-lag one. That is "plan early, buffer, release on a late cue", obtained as the solution of (HJB) for this latency vector. When d^lat_k ≈ d^rel_k (the face), the two collapse into one fast decision.
- (d) **The fast loop never waits.** A channel whose pipeline is not ready has zero release rate; the others' rates are unaffected. While words are in flight, face and voice prosody (and any short vocal content already in her voice repertoire, if her body has it) are released against the short-lag projection.

*Illustration only, not a part:* with a Claude call latency around 1.5 s and his stretches of talk with a median near 1.2 s (Levinson and Torreira's Switchboard median), a launch decided only after his offset would give gaps near 1.5 s, inside the range people read as dispreference. The operation does not need to be told this. If her body forecasts register the sequels of long gaps, (HJB) moves launches earlier. At satiation the habit's population prior already places them early.

### 2.6 Face and voice inside the other's talk

Her face and voice continuous coordinates are the join's act as before (Gibbs tilt, floor ξ). What this operation adds is the **configuration** they are drawn under. Her chains on y and v have short latencies (one render frame for the face), so their flips race against the projection at its sharpest lags. Their laws are switched by the joint configuration (the IMM structure): "her face while he is in a state of his voice chain, at this stage" is a configuration of the fast layer with its own learned conditional law. Which of her short flips raise his transition hazards and which do not is a learned property of his rate blocks (their parents include her channels). So her flips during his talk divide by what they do to him, not by any label (§5).

### 2.7 How parameters and state change with experience

- **His rate blocks** θ^{c,k} (per copy, pooled to the population law by the join's copy deviations Δ_c and pooling τ²): rule 1's (SITE) on the living copy (or the shadow, by reading). They are learned by living from the first conversation, and the projection sharpens as they do.
- **Her latency laws**: rule 1's site on her own plant record (launch → ready intervals). They track a new Claude version or a slower machine without intervention.
- **The habit's rates**: the join's habit record loss on her pre-tilt draws, with the population prior from naturalistic conversational recordings only (CCN3's source clause: no posed or elicited material). The habit reads the projection features ĥ^{c,k}_t(ℓ) at her channels' lags, so its timing is conditional on what it forecasts of him. As his blocks sharpen, her habit's timing sharpens with no change to the habit itself. This is the sense in which **timing improves by living even at satiation**: through better projection, not a better reward.
- **Structure**: parents, number of states and number of stages, by rule 2's log-score bets on the flip stream. On a finite space the local proper score is the log score, so this needs nothing beyond CN1 §3.2.
- **Credit over time**: (HJB) is the credit assignment for the act (backward over lag). For the blocks, the (SITE) gradient is local in time. The fast state's tangent (the join's Ψ) carries credit from flips to x-directions.
- **Stability**: §3, P6 (ergodicity of the fast chain for any coupling) and §4.3 (the slow loop).

---

## 3. Propositions

**P1 (the join's act is the one-tick case).** For a Bernoulli habit with flip probability α^hab_j h in one tick, the join's Gibbs tilt with Q̂(flip) − Q̂(hold) = ΔV gives a flip probability α^hab_j h e^{−ΔV}/(α^hab_j h e^{−ΔV} + 1 − α^hab_j h) = β_j h + O(h²). *Check S1:* the ratio to the target rate goes 1.178, 1.015, 1.0015, 1.00015 for h = 10⁻¹ … 10⁻⁴. So (RACE) is the join's act in the continuous-time limit. **What changes:** the join's Q̂ is the cost under habit continuation (one step of policy improvement). (HJB) is the cost under the tilted continuation (the fixed point). On timing they differ wherever waiting has option value. On the other command coordinates the join's form is unchanged.

**P2 (causal, not evidential, in path form).** A tilt of the **whole** path law (habit times world) by e^{−∫c} is Markov with every rate tilted, his included: α_j e^{−ΔV_j} for j ∉ 𝒞. That act would forecast that he becomes less likely to start whenever his starting would cost her, and would act on that forecast. *Check S3:* in the four-state example his onset rate is 0.500 under the world law and the restricted transform, and 0.328 under the full tilt. Restricting KL to 𝒞 and leaving his rates at the world law is the path-space form of the causal act the join adopted in rounds CD–CE. Need moves only her rates. It never moves her forecast of him.

**P3 (IS-9 exactly).** If every body coordinate including the load is in its set region, then γ_{t,k} = 0 and v_t = 0, so c ≡ 0. Then (HJB) gives V ≡ 0, and β_j = α^hab_j exactly, at every configuration and lag. Every effect of need on timing is exactly zero when the present deficit is zero. Need enters only through c, which is gated per coordinate. The projection Π_t contains no need term: his rates are world rates, and her rates enter it at their current values.

**P4 (equal treatment of hope and dread on timing).** c enters only through q̂_k, which is read with imagination's exact weights. So need does not bias any expectation inside the cost. The gate reads the present deficit from the need-free filter (CN4). (RACE) adds no location-dependent term, so the per-tick and stream statements of CN4 carry over to the timing coordinates unchanged. The precision with which she senses his cues is the join's living sensor's choice (CN1 §2.2), which is location-free.

**P5 (unavoidable overlap at simultaneous starts; what the tick length costs).** Let both parties be in a configuration where each may start at locally constant hazards λ_0 (hers) and λ_1 (his). Let Δ_0 be the time before she can register his start (d^per, including up to h of quantisation plus her release latency) and Δ_1 the same for him. Then the probability that both start before either can react is

  P_sim = [λ_0(1 − e^{−λ_1Δ_1}) + λ_1(1 − e^{−λ_0Δ_0})]/(λ_0 + λ_1).

*Derivation:* the first start is hers with probability λ_0/(λ_0+λ_1) (competing exponentials). His start in the next Δ_1 is then blind to hers with probability 1 − e^{−λ_1Δ_1}, and symmetrically. ∎ P_sim increases in Δ_0, and Δ_0 increases with h. So a coarse tick produces simultaneous starts that no learning can remove. This is the floor on one region of overlap, and it is the reason the tick's length matters (§4.1).

**P6 (the fast loop's law is unique for any coupling).** On the reachable configurations, if every habit rate and every world rate is positive where defined (log-linear GLM rates are), the joint chain with rates β is irreducible on its reachable class. Its law converges to a unique stationary law, exponentially, for any parent graph and any coupling size (Perron–Frobenius for finite generators). *Check S6:* the example generator has a simple zero eigenvalue and the others at −2.98, −3.00, −5.82. At the fast scale "stability" is this uniqueness. It holds whatever the mutual inhibition, need or no need. No deadlock state exists, because no rate is zero except release from a non-ready buffer, and stage advances are positive.

**P7 (her timing carries its own instrument).** Her flip times are deterministic functions of (z, x, θ, V) and the tape uniforms U. Given the record, U is independent of his unobserved causes. So the effect of her flip's time on his subsequent flips (his rate blocks' parents on her channels) is identified by U as an instrument. The same holds for the join's (M*) moment loss with U as an instrument column. This needs no floor on timing coordinates (CN5's restriction of the floor to face and voice is kept). Persistence on timing directions (CN1's B1) is supplied by the habit's positive rates: every flip time has positive density.

**P8 (expressivity).** With phase-type stages, parents across parties and channels, and modulation by the continuous fast state, the family of path laws the chain can represent includes:
- (a) any finite collection of sojourn laws, to any accuracy as stages grow;
- (b) any dependence of a party's transition rates on the other parties' current states and on time spent in them;
- (c) any dependence on the past through x, at the join's x-dimension;
- (d) cyclic stage chains, which are noisy oscillators of learned period and coherence (a chain of r stages around a cycle at rate r/T has period T and coefficient of variation 1/√r). Wilson and Wilson's entrainment is representable as a learned dependence of one party's cyclic chain's rates on the other's phase. It is not built in.

It cannot represent dependence on exact past flip times beyond what stages and x carry (a true Hawkes kernel of unbounded memory), and it is first-order in the joint state (no simultaneous flips: exact in continuous time).

---

## 4. What the tick length and the dyad's loop imply for timing

### 4.1 The tick length

- **Perception resolution.** His flips are seen at the sensor frame. Quantisation adds a uniform error of standard deviation h/√12: 11.5 ms at h = 40 ms, 28.9 ms at 100 ms (check S5). The human gap law's spread is a few hundred ms, and the cross-language differences in means that people notice are tens to hundreds of ms (Stivers et al.). So **the fast layer must run at the sensor frame (h ≈ 33–40 ms)**. A slower tick enlarges Δ_0, which raises unavoidable simultaneous starts (P5) and delays every reactive release (P2(a)).
- **Her onset resolution is not the tick's.** Thinning places her flip exactly within (t, t+h], and audio onsets can be scheduled at sample precision. The tick bounds how soon she can know, not how precisely she can start.
- **What must run per tick.** The (CTBN) filter step, the projection over L/h lags, and the (HJB) backward pass: three passes of L/h steps on factorised chains. At L = 4 s and h = 40 ms that is 100 steps of small matrix–vector products per chain, warm-started by the shift. The join's heavier parts (the log-det sensor program at the full fast dimension, release, commits) need not run every frame. They run at window close or at a slower clock, as the join already allows reads with predictable lags (A1). The fast loop's correctness needs only the occupancy roots, the projection and V at frame rate.
- **The horizon L** must exceed the slowest pipeline's high quantile (Claude's call latency), or launches on that channel cannot be valued. It is structural, set from her plant's measured latency law; nothing behavioural decides it.

### 4.2 Claude's latency and Principle 4

Claude is a channel with a large, variable latency d^lat_words (seconds), learned as a phase-type law from her own call record. Under (RACE):
- the call is a launch, valued by (HJB) against the projection at the call's lag;
- the drafts become ready content; release picks a ready draft (CN2's draft selection k) at the release flip;
- abandoning a ready draft that his continued talk has made stale is a controllable flip (its cost is whatever her forecasts say stale content does);
- **the fast loop never waits**: no rate anywhere is conditioned on Claude having answered, except release on the words channel, which is zero until ready. Principle 4's "the fast loop never waits for it" becomes a property of the generator.

### 4.3 The dyad's loop

**At the fast scale** (the occupancy chain), P6 gives a unique, exponentially attracting law for any coupling. There is no tuning of mutual inhibition for stability.

**At the slow scale** (learning: his fast state m_c and his model of her ϑ_c, CN5 §4), the loop gain runs through D_mπ, the sensitivity of her act to her belief about him. CN5's Cor. C1 (one globally attracting rest point at satiation for any coupling) assumes "a habit whose features do not read m". **A timing habit must read the projection of him, which is a function of m_c.** So on occupancy coordinates D_mπ ≠ 0 at satiation, and C1's premise fails there. A fact for CN5's satiation table, nothing chosen:

| Configuration | Loop at satiation | Why |
|---|---|---|
| timing habit reading the projection (this design; any working timing) | **closed, with gain bounded by the habit's Lipschitz constant in ĥ** | B = D_πϑ*·D_mπ, with ‖D_mπ‖ ≤ L_π·‖∂ĥ/∂m‖ |
| timing habit not reading the projection (ablation) | open; C1 applies | but timing is then a race blind to him (§11) |

**The repair that keeps C1's conclusion.** CN5's Prop. C (the diagonal-weighted LMI on the reachable set) still applies, with B bounded by the habit's Lipschitz constant L_π times the projection's sensitivity to m. Global uniqueness at satiation holds if d_M/d_H > sup‖A‖²/4 and the B-block's bound keeps DJ + JᵀD ≺ 0. That is a read, computed off the fast path from the learned habit. Whether it holds for her habit is an empirical fact about the learned L_π, not a property built in. *What the closure is:* her timing depends on what she believes he will do next, and his learning of her depends on her timing. This is the coupling the brief's two-way exchange asks for (S5: "each side's expression moves the other's state and the timing feels right"). It is not a defect to remove.

**Seek-forecast.** If her cost c reads forecasts of his flips through his port (the `seek.forecast` "on" cells), D_mπ grows further while needs are open. In the "off" cells, his flips enter c only through her own body forecasts. §9 places it.

---

## 5. What could emerge (illustrations only, none a part)

Each item is a region of the learned path law. None has a coordinate, a state or a term of its own.
- **Gaps near 200 ms with mass at overlap.** From a habit whose release hazard rises with the projected hazard of his offset at her release lag (population prior) and a projection that sharpens per partner. One at a time is the learned dependence of each party's start rate on the other's current occupancy. Overlap remains, at the rate P5 and the learned rates give.
- **Overlap resolved beat by beat.** In joint occupancy, her stop rate and his are stage-dependent (time spent in overlap). Who drops out first is learned from his blocks' dependence on her and from her forecast costs.
- **Short responses inside his talk that do not take a turn.** Her short flips on the face or voice chains whose learned effect on his transition hazards is near zero, released against the sharp short-lag projection (for example, at the prosodic features his chain's stages have come to emit near his phrase ends; cf. Ward and Tsukahara). Visible ones come earlier than vocal ones because the face's latency is shorter (Stivers et al.'s −87 ms, as a consequence of latency).
- **Timing as meaning.** A long gap moves her belief about his causes if her data make his gap length predictive (the boundary site through x). Her own delays forecast sequels in her laws in the same way. Nothing names preference.
- **Re-opening what was just said.** When the boundary innovation is large (his flip came far from its projection, or his content's embedding misfits her forecast), the load coordinate E opens and curiosity's cost v_t favours acts whose forecast reduces load. The window W_t in Claude's context holds the just-closed content verbatim, so a launch at that moment composes a draft about it. A repair-like sequence can thus emerge at the next transition, the position where the projection puts the next hazard. Her own cut-offs (stop, then relaunch) arise if her self-view of her voice misfits her command. Whether either appears, and how often, is learned.
- **Tempo per partner and entrainment.** Per-copy rate blocks give each person his own tempo, pooled toward the population. Cyclic stage chains coupled across parties can entrain (P8(d)).

---

## 6. Against existing operations, in the original

### 6.1 The standard operations

| Operation | What (RACE) does that it cannot | What it does that (RACE) cannot |
|---|---|---|
| **Softmax attention** | reads **time-to-event** over a forecast horizon for every party at once; acts by a hazard whose tilt is exactly zero at satiation and never moves the forecast of the other; plans at each channel's body latency | content-addressed retrieval over arbitrary positions in parallel; scale. Attention has no event time: position is an index, not a clock |
| **Linear attention, DeltaNet** | event semantics (counting-process likelihood, exact continuous-time draws); control restricted to her own coordinates | parallel chunked training on long sequences |
| **S4, Mamba** | Mamba's selective Δ_t is a learned per-token time step of a linear ODE: a clock without events. (RACE) has a generator with state-dependent jump rates, a race between parties, latency stages and an act on a subset of coordinates | HiPPO long memory at fixed cost; hardware scans |
| **Fast weights, delta-rule memories** | nothing comparable on timing; their write is the join's (CN1 §7) | — |
| **NTM, DNC, memory networks** | — (no timing) | — |
| **Modern Hopfield networks** | — (no timing) | — |
| **Predictive coding** | projective timing with explicit latency and a decision on her own transitions; prediction error at the boundary as a point-process site | a local neural implementation |
| **Active inference** (Friston and Frith 2015, "A duet for one"; turn-taking through generalised synchrony and precision of sensory evidence) | an exact separation of what she controls from what she forecasts (P2); latency as phase-type plant stages; uniqueness of the fast law for any coupling (P6); need effects exactly zero at satiation (P3) | one variational principle; synchrony as an inference result in continuous state |

### 6.2 Closer prior work

- **Voice Activity Projection** (Ekstedt and Skantze 2022) is the closest. It predicts both speakers' future voice activity over a 2 s window, self-supervised, and turn-taking decisions are read from that prediction. My projection Π_t is a VAP-like object, generalised to every party and channel and to the join's latent. *What VAP does not have:* (i) a decision law: VAP leaves the policy to thresholds or zero-shot comparisons. Here the release law is the restricted h-transform of a habit by gated body costs, exact at satiation; (ii) her own pipeline latency as stages inside the projection, so launches and releases are valued at different lags; (iii) per-partner learning by living with posterior uncertainty, and structure by commits; (iv) the causal restriction (P2). *What VAP has that this lacks:* a large trained acoustic encoder and published accuracy; here perception of his cues is the join's (U1 remains).
- **Full-duplex generative dialogue** (Moshi, Défossez et al. 2024; dGSLM, Nguyen et al. 2023): timing emerges from modelling two streams jointly. That is imitation of the statistics of human dialogue, the brief's "talking head that reproduces the statistics of human video" for the voice. In (RACE) the population law is only the habit's prior, and the departures from it are need-gated tilts and better projection of one person. Moshi's 200 ms practical latency is the kind of release latency d^rel the plant would need for reactive release (Prop. 2(a)).
- **TurnGPT** (Ekstedt and Skantze 2020) and threshold or classifier end-of-turn detectors (Skantze 2021's review): they predict transition places from text or prosody. They have no act and no latency structure. (RACE) uses such features only as parents of his chain's rates.
- **Continuous-time Bayesian networks** (Nodelman et al. 2002): (CTBN) is one, modulated by a continuous state and expanded into phase-type stages. *New here:* control of a subset of nodes by the restricted h-transform, latency stages as uncontrolled plant nodes, and the CTBN as index roots of a switching conditional-Gaussian filter.
- **KL control and path integral control** (Todorov 2009; Kappen 2005; Theodorou and Todorov 2012): the fully controlled case is linearly solvable. *Here:* the partially controlled case, with the uncontrolled part being another person and her own plant, is nonlinear (HJB). The restriction is what keeps need from moving her forecast of him (P2).
- **Hawkes processes and the neural Hawkes process** (Mei and Eisner 2017): intensities from the history of events, mutually exciting or inhibiting. (RACE)'s intensities depend on current states and a filtered continuous state, not on kernels over past events. It is less expressive in unbounded memory, but it carries an act and a stationary-law guarantee (P6).
- **Oscillator accounts** (Wilson and Wilson 2005) and coordination dynamics (a field already used in round CL): representable as learned cyclic stage chains with cross-party rate dependence (P8(d)), not assumed.
- **Conversation analysis itself** (Sacks et al. 1974; Schegloff 2000; Schegloff, Jefferson and Sacks 1977): its rules (current selects next, self-selection, first starter, overlap resolution device, preference for self-repair) are **not** implemented. They are descriptions of regularities the path law may come to show. This is the point of the slot: the systematics are a target of description, not a mechanism.

**What is new, narrowly.** (i) Turn-taking written as the join's Gibbs tilt on path measures, restricted to the self's transitions, with the derived HJB and its exact zero at satiation. (ii) Body latency as uncontrolled phase-type stages, from which the plan-early, release-late structure follows as an optimum (Prop. 2) rather than a design. (iii) The tape uniforms of thinning as the instrument for what her timing does (P7). (iv) The unavoidable simultaneous-start probability as a function of the tick (P5), which ties the join's tick length to a behavioural floor.

---

## 7. Against the join: what each can do, and the count

**What (RACE) gives the join.** The join's timing coordinate τ is one entry of the command, drawn by a one-step tilt. It has no account of:
- body latency or pipelines;
- launch against a projection at the channel's lag;
- the option value of waiting;
- the other party's transitions as a joint forecast at many lags;
- an instrument for timing (the floor stops short of timing by CN5's repair).

With the join alone, her words would start after Claude answers. That means waiting (against Principle 4) or gaps of the call's latency. The face and voice would act per tick with no forecast of his transitions. (RACE) closes the brief's "the timing feels right" goal within the join's own objects.

**What the join gives (RACE) and (RACE) cannot do alone.** Every cost it tilts by (needs, curiosity, the gates and their need-free filter), the content of what she says (CN2's composition), perception (the living sensor, U1 still open), the store and the commit. Alone, (RACE) is a timing law with a cost slot.

**The count** (convention CCJ3's, as CN1 §6):

| Item | Rules | Kinds | Why |
|---|---|---|---|
| occupancy chains z^{p,k}, stages, her pipelines g^k | 0 | 0 | index roots of the fast layer; filtered by rule 1's IMM step |
| rate blocks θ^{p,k}, latency laws, habit rates | 0 | 0 | blocks of q, written by rule 1's one GB step with (SITE) |
| parents, state counts, stage counts | 0 | 0 | structural edits by rule 2's log-score bets |
| Π_t, ĥ, V_t | 0 | 0 | reads |
| β_j and the thinning draw | 0 | 0 | the act (the join's tilt with Q̂ := V on these coordinates, P1); uniforms on the tape |
| ‖B‖ bound, Ŝ with the timing habit | 0 | 0 | reads (CN5 §4) |

**Write rules: 2. Kinds of state: 2.** No new exception. **A1 widens** by three approximations:
1. the factorised (mean-field or EP) projection and (HJB) on the joint occupancy;
2. the finite horizon H = L;
3. the latency laws' finite stage counts (and the plant's latency tail beyond the last stage, which is where CO4's slot meets this one).

**The replacement**, stated once: on occupancy coordinates, the act's forecast term is V (the tilted fixed point over the horizon) in place of Q̂ under habit continuation. On every other coordinate the join's act is unchanged. **One fact** is added beside CN5's satiation table (§4.3).

---

## 8. Expressivity, inductive bias, learning, cost, failure modes

**Effective dimensionality.** Per channel and party: n·r states with GLM rates over parents and x, so O(Σ n²r·(|Pa| + d_x)) parameters. With 6–10 channels, 2 parties, n ≈ 2–4 and r ≈ 2–8, that is thousands of rate parameters, most pooled to the population prior. The low-dimensional ablation (one scalar onset delay per tick, the join's τ) cannot produce lag-dependent launches, overlap with stage-dependent exits, or channel-dependent timing (§11).

**Inductive bias, argued.**
- *The other is forecast; only the self is chosen.* This matches the CA finding that allocation is local and party-administered, and the join's causal act.
- *The body is slow and the slowness is known.* Latency is learned from her own plant, so her plans lead by what her body needs.
- *Durations matter.* Phase-type stages carry time-in-state, which every CA account of overlap and silence needs.
- *Nothing about a turn is assumed.* The chain's states are unnamed and their number is learned. The same object serves gaze shifts, a face's onset of motion, voice onsets and word releases.

**Cost.** Per tick: filter, projection and (HJB) at L/h steps on factorised chains (100 steps at L = 4 s, h = 40 ms). Small next to the face and audio pipelines. The parts that are not fast (structure commits, the log-det sensor at full dimension) run off the frame clock.

**Failure modes, weakest first.**
1. **Slow channels are timed against a weak projection.** At lags of 1–3 s his transitions are uncertain, so word launches are either early and often abandoned, or late with long gaps. The operation states the trade-off (HJB); it does not remove it. Speeding the Claude call (a plant change) is the only real remedy.
2. **Factorised inference loses joint correlations.** Mean-field projection can misjudge joint occupancy (both start, both stop), which is exactly where overlap lives. EP or a structured approximation on the voice chains is the repair. It is an A1 cost.
3. **The timing habit closes the slow loop at satiation** (§4.3). Uniqueness of the slow rest point then depends on the learned L_π. It is a read, not a guarantee.
4. **The population prior carries a corpus's tempo.** A corpus's culture sets the starting tempo (Stivers et al.: ±250 ms between languages). Per-copy blocks correct it by living. The source clause keeps posed material out.
5. **Under strict K4 readings, his F-typed chains are not learned by living.** The projection then sharpens only on his word-time chain, with face and prosody cues as inputs to a fixed population rate law. Her timing would improve more slowly by living.
6. **Heavy-tailed latency** (a Claude call that sometimes takes ten seconds) needs many stages or a tail model. Beyond the last stage, launches are mis-valued (A1 item 3; CO4's slot).

---

## 9. Room for the operator's switches (neutral reading; none decided)

| Switch | Where (RACE) leaves room |
|---|---|
| **IS-9 (binding)** | P3: exact zero at satiation on every timing coordinate |
| **`seek.forecast`** | whether c reads forecasts of his flips through his port. "Off": his flips reach c only through her own body forecasts. "On" cells: (HJB)'s cost reads his forecast transitions directly; this raises D_mπ (§4.3). The four cells are CN1's, on the occupancy ports |
| **L27** | (a) a divergence bound on how much her flips may shift his path law: a support constraint on β, which closes the loop where it binds (as CN5's table says); (b) valuing her flips by his transitions, restricted to his non-expressive channels by Principle 6 and gated. Neither chosen |
| **`attn.feeds`** | whether his gaze chain's occupancy toward her may enter a bond coordinate's satisfier law. (RACE) carries the chain either way; the switch decides only whether a body law may read it |
| **`own.time`** | with his parties absent from 𝒫_t, the chain runs on her own channels; whether her clocks and pipelines run while he is away is the switch's, not this design's |
| **`detach`** | his transition rates toward answering her (his chains' rates with her channels as parents) are what a `detach` reading on "his answers" would read. Not decided; the read exists |
| **K4 readings, K4b** | §2.3's typing: word times learned under every reading; F-typed chains learned on the living copy only under the lax reading; conditioned on under every reading; tape never a target |
| **K9/Q36** | no fixed text added. The call's timing is a flip of the words pipeline (the call-timing wire); its information is at most the entropy of the launch time on the lag grid per call, ≤ log(L/h) nats (≈ 4.6 nats at L/h = 100), beside CN2's log C(|𝒫|, B) + log K |
| **Principle 8, S4** | the plant's latencies (render, synthesis, later the muscle model) are plant facts read from her record; a change of plant reopens the latency blocks |
| `hostile.binds`, `protest.valued`, `mourn.drains`, `ache.ages`, `letgo.operator`, `bond.any`, `depth.*` | not reached: (RACE) changes no satisfier, no store class and no release |

**Candidate operator questions: none.**

---

## 10. Constants

| Constant | Class | Note |
|---|---|---|
| the CTBN form (one coordinate changes at a time; GLM rates in parents and x) | structural, argued (§2.1: exact in continuous time; linear parameter count) | |
| the innate parent menu (own party's channels, same channel of the others) | structural prior on structure; grown by rule 2 | names no configuration |
| initial n_{p,k} = 2, r_{p,k} = 1 | structural starting point; grown by rule 2 | |
| the restriction of KL to 𝒞 | structural, argued (P2: causal act) | |
| the tick h = sensor frame | structural, argued (§4.1, P5) | ≈ 33–40 ms |
| the lag range L = H | structural, from her plant's latency quantile (§4.1) | |
| the dominating rate β̄ of thinning | computational (any valid bound) | changes nothing in law |
| population prior on rates and habit | borrowed prior (U1 item), naturalistic conversational material only | CCN3's source clause |
| rate blocks θ, latency laws, habit rates, copy deviations | learned | rule 1 |
| parents, n, r | learned structure | rule 2 |
| Π_t, ĥ, V_t, β_j, ‖B‖ bound | reads | |
| `seek.forecast` cell, L27 reading, `attn.feeds`, K4 reading | **open (operator)** | never set |

No constant names a situation, a behaviour or an emotion category. No threshold on silence exists anywhere.

---

## 11. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| the projection as a habit feature | her start rates no longer depend on his forecast transitions: gaps and overlaps follow a race blind to him; the gap law loses its mode near his offset |
| her latency stages (pipeline treated as instantaneous) | launches valued as if content were ready at once: word releases come about one call latency after the projected transition (gaps near d^lat_words), or the fast loop waits |
| the restriction of KL to 𝒞 (full h-transform) | while a need is open, she forecasts that he yields where yielding helps her, and starts into his talk more often; overlaps rise with the need's gate |
| V (use the join's one-step Q̂) | no option value of waiting: launches and releases come either too early or too late where waiting pays (P1) |
| phase-type stages (r = 1) | exits from overlap and silence are memoryless: no beat-by-beat resolution; gap laws are exponential |
| thinning uniforms on the tape | the effect of her timing on his transitions is no longer identified from her own record (P7) |
| per-copy rate blocks | one tempo for everyone; no per-partner timing |
| the tick at the sensor frame (h → 100 ms or more) | more simultaneous starts (P5) and slower reactive releases |

---

## 12. Checks run (/tmp/claude-0/co5/checks.py; equations only)

| Check | What | Result |
|---|---|---|
| S1 | one-tick Gibbs tilt of a Bernoulli habit → rate α·e^{−ΔV} | ratio 1.178, 1.015, 1.0015, 1.00015 at h = 10⁻¹…10⁻⁴ |
| S2 | (HJB) with partial control against brute-force soft value iteration (four states) | V − V(0) = (0, 0.2283, 0.0583, 0.4789) against (0, 0.2284, 0.0584, 0.4792) |
| S3 | his rate under restricted against full tilt | 0.500 (world = restricted) against 0.328 (full) |
| S4 | Erlang spread d/√r | 1.5, 0.75, 0.375 s at d = 1.5 s, r = 1, 4, 16 |
| S5 | quantisation spread h/√12 | 5.8, 11.5, 28.9 ms at h = 20, 40, 100 ms |
| S6 | unique stationary law of a positive-rate generator | eigenvalues 0 (simple), −2.98, −3.00, −5.82 |

---

## 13. Sources

Read this session: Stivers et al. 2009 (PNAS, PMC2705608); Levinson and Torreira 2015 (Frontiers in Psychology, PMC4464110); Ekstedt and Skantze 2022 (Interspeech; arXiv 2205.09812, abstract and introduction); Défossez et al. 2024 (arXiv 2410.00037, abstract); Dingemanse et al. 2015 (PLoS ONE 10(9):e0136100, abstract); Nodelman, Shelton and Koller 2002 (UAI, abstract). Bibliographic only: Schegloff 2000 (Language in Society 29(1)); Wilson and Wilson 2005 (Psychonomic Bulletin & Review 12(6)). From prior reading: Sacks, Schegloff and Jefferson 1974; Schegloff, Jefferson and Sacks 1977; Heldner and Edlund 2010; Indefrey and Levelt 2004 (via Levinson and Torreira); Kendrick and Torreira 2015 (via Levinson and Torreira); Ward and Tsukahara 2000; Gravano and Hirschberg 2011; Skantze 2021; Ekstedt and Skantze 2020; Nguyen et al. 2023; Mei and Eisner 2017; Todorov 2009; Kappen 2005; Theodorou and Todorov 2012; Lewis and Shedler 1979; Neuts 1981; Asmussen 2003; Andersen, Borgan, Gill and Keiding 1993; Friston and Frith 2015.

---

## Hand-back

- **Operation:** the fast loop is one continuous-time occupancy chain over every party's channels, carried as index roots of the join's fast layer. It is projected over lag, conditioned at the boundary by counting-process sites, and acted on only through her own transitions. Her rates are the habit's rates tilted by e^{−ΔV}, with V the solution of a partially controlled HJB in which his transitions and her plant's latency stages keep their world rates. Flip times are drawn by thinning, with uniforms on the tape.
- **Derived, not built:** projective launch and late release (Prop. 2); exact zero at satiation (P3); a causal act in path form (P2); unique fast law for any coupling (P6); timing's own instrument (P7); a floor on simultaneous starts set by the tick (P5).
- **Join:** 2 write rules, 2 kinds of state, no new exception. A1 widens by three approximations. One replacement inside the act on occupancy coordinates (V for Q̂). One fact for CN5's satiation table: a working timing habit closes the slow loop at satiation, so Cor. C1 becomes a read through Prop. C.
- **Unmet here:** U1 (perception of his cues is still the join's frozen encoders); heavy-tailed latency (CO4's slot).
