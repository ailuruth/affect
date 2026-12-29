# Mechanism candidates

One line per candidate: idea, novelty verdict, main weakness, status (drafted, critiqued, handed off, tested, dropped). Started 2026-11-29T16:43:54Z.

| Candidate | Idea | Novelty verdict | Main weakness | Status |
|---|---|---|---|---|
| [Dyadic map memory](candidates/dyadic-map-memory.md) | the central state is a position on a conversation map moved only by events (words, turns, own acts; map learned on recorded dyads), with a memory binding at each position the agent's own body and face, his read face and the verbatim words; read out by "what was here last time"; gives one-shot, route-general anticipation of this person, a context-split reading of his face in own-body coordinates, and the same map choosing what Claude sees and which draft it says | critics: recombination; default = cumulative-content key (RoPE-Mixed/CoPE), free variant = TEM-t; one-shot state recall = Ritter 2018; capability test fails | r(y) is a held delayed-copy route (2.4 c at gain 0.9); his face moves position; T1 broken by the integrator | dropped (lessons L1–L8 in the file) |
| [Sketch: forked-contrast coupling](candidates/sketch-lm-coupling.md) | two forks per turn (state-keyed memories vs none); the draft contrast estimates what the state did to Claude without logits; classifier-free guidance by sample weighting; a comparator subtracts Claude's predicted echo before its words reach the slow state | author: recombination (CFG + MMI reranking + forward-model comparator); survives as an interventional, echo-free loop | breaks L5 as worded; ≥ 2K drafts per turn; noisy contrasts | sketch (kept as possible component) |
| [Sketch: modulator-space reading](candidates/sketch-neuromodulation.md) | a few broadcast modulators set only time constants, rhythms and gains of one fixed circuit; the other read by indirect inference through conjugacy invariants | author: recombination (NM-RNN + indirect inference + DSA invariants) | valence-blind; tempo route; possible expressiveness dial | sketch (merged into character reading; dropped with it) |
| [Sketch: reading by characters](candidates/sketch-operator.md) | traces of words in event-response operators as a GL-invariant, complete reading of the other, inverted through the agent's own body model | author: recombination with one exact property (RoPE-shaped guarantee) | valence-blind; noisy 60-s fits | sketch (merged into character reading; dropped with it) |
| [Sketch: source-attributed relief](candidates/sketch-developmental.md) | branch the own body model inside the shadow with one source removed; successor features of attributed relief per source; need-conditioned softmax over sources | author: recombination (difference rewards + successor features) | his face excluded entirely; orienting to him in need is an attachment bid (operator's call) | sketch (kept as possible component) |
| [Character reading](candidates/character-reading.md) | a mood is a representation of the event algebra on the agent's body (how it answers shared events); the other is read as the agent's own state whose character matches the character of how his face answers the same events; GL-invariant, so copy is outside the route's function class for every parameter | critics: recombination; GL reduction by whitening = Euclidean alignment (BCI), invariant features in InputDSA App. G.1, inversion = own-decoder + ABC; completeness false | estimator as written reads tracker noise; floored AUs break the invariance; closed-loop events through T invisible to the ledger; care and information drive reopen Principle 6 | dropped (typing decision kept as a possible component; lessons L9–L15 in the file) |
| [Concern attention](candidates/concern-attention.md) | feelings about content: need-queried attention over everything said, a few concern slots refreshed by content and fading otherwise, re-entry of earlier hard moments; removes the build core's last-utterance, few-number bottleneck on his words | critics: recombination under A (EntNet, MemoryBank, FAtiMA); not new under B (legs exist in FAtiMA/EMA, ECHO, the build core; bottleneck unmeasured) | P5 false: v from 𝓜 and the need query both read his face; tempo route; flattery loop in draft scoring; aboutness does not reach the face | dropped (lessons L16–L20 in the file) |
| [Sketch: display bottleneck](candidates/sketch-commitment.md) | private state may reach words only through the agent's visible face, read by decoders fitted on how people's listening faces foretell their own next words | author: concept-bottleneck pattern (A: not new; B: pending M0) | narrow channel; leakage; words never answer his face | sketch (merged into face-led speech; dropped with it, readiness display kept) |
| [Sketch: action readiness](candidates/sketch-action-readiness.md) | readiness over candidate next utterances; the face previews them (pre-onset faces learned from Seamless); drafts chosen to complete the face | author: active-inference model average + action understanding (A: not new; B: pending M1/M2) | preview may be tiny; his face only shifts onset (Q22 conflict) | sketch (merged into face-led speech; dropped with it, readiness display kept) |
| [Sketch: open moves](candidates/sketch-pragmatics.md) | two ledgers of open moves (own not yet taken up, his not yet answered), closed only by the other party; his face enters only as a channel-blind "he responded" detector; drafts scored by taking up his open moves | author: Traum & Allen discourse obligations made continuous (A: recombination; B: pending M0) | release coupling close to a designed rule; praise can lower deficits; tempo dilution | sketch (kept as possible component) |
| [Face-led speech](candidates/face-led-speech.md) | one plan: the face previews what the agent is ready to say; its words are selected only through a reading of its own rendered non-echo face, so the face leads, the words keep to it, and the face's safety bound transfers to the words (P2) | critics: A not new (CBM, Fisac's t-predictability, active inference); B not new as stated; P2 neither new (r1 Claim L) nor sound | the ledger bounds copy slope, not size, so P2 fails; the shadow cannot follow divergent words; his face writes the body that scores readiness (approval route); onset shift is a hand rule | dropped (readiness display and a corrected M kept; lessons L21–L24) |

Note (2026-11-30T08:51:59Z): the operator chose reading B of the novelty test. Candidates 3 (concern attention) and 4 (face-led speech) were "new pending measurement" under B, but both were dropped on concrete safety and design failures, which B does not change. They stay dropped. Their bottleneck claims are being measured: face-foretells-words is handed off, and history-bottleneck is being revised.

Note (2026-11-30T11:30Z): before any measurement result, design-responses.md fixes what the search will design for each outcome of M1–M3. Only two outcomes can start a core candidate: M1 S2 passing (a plan-conditioned pre-speech display) and M2 H3 passing robustly (content-addressed reading of his recent words). Both are predicted to fail. The rest yield components, parameters from data, or closed directions.

## Coupling into MiniCPM-o 4.5 (from 2026-11-30; problem-minicpm-coupling.md)

| Candidate | Idea | Novelty verdict | Main weakness | Status |
|---|---|---|---|---|
| [A: felt-phase positional encoding](candidates/coupling-round-1.md) | each token is stamped with a phase φ_j = ω_j ∫ r_j(x) du + β_j(x) per RoPE band; attention depends on felt elapsed time and felt displacement; exact identity at neutral; order-preserving | author: new under B pending measurement (recombination under A: YaRN per-band scaling + CoPE/TEM-t path positions) | expression form and per-channel ceilings only indirect; out-of-distribution phases | drafted; critique under way |
| [B: two-clock hazard](candidates/coupling-round-1.md) | the layer's 1-Hz probability owns *whether*; an engine density owns *when* within the unit; the same density drives the face's readiness display | component | – | drafted |
| [C: signed-ceiling channel gain](candidates/coupling-round-1.md) | h ← h + Σ_k s_k U_k V_kᵀ h with s_k = c_k tanh(⟨a_k(x), b_k(ctx, rel)⟩): Q18 by construction | form taken (multiplicative low-rank mixture) | not new | drafted (component) |
| [D: shared self/other latent](candidates/coupling-round-1.md) | the felt state as the latent of a sequential VAE over recorded listeners; prior = engine dynamics; posterior = reading him in own coordinates | training design | needs the partners' audio and video on the training cloud | drafted (training design) |
| [Frame F1–F6](candidates/coupling-round-2.md) | coupling reads the build core's state (no new latent); routes typed P (partner-free) / H (his influence, per-unit KL-bounded, decision and prosody only) / R (raw audio and video; closed only by masks); Claude as content via learned text interface; causal scheduling with engine-owned nonverbal sounds; M6 go/no-go | – | depends on masks (operator) and M6 | drafted (round 2) |
| [α: output-space minimum-norm coupling (OMC)](candidates/coupling-round-2.md) | the state sets bounded behaviour-space targets (decision log-odds, prosody projection); the write is the minimum-norm per-layer vector achieving them with first-order content invariance (J_c v = 0); per-unit KL bound by construction; fits D158's plumbing | author: new under B pending M5 | first-order only; batch-wide cvec | **critiqued: recombination** (FishBack on Qwen3-8B, LiSeCo, SAE-TS, null-space steering, operational-space control); KL bound and content invariance unsound in this deployment; a logit bias dominates it for route H. Kept only as a route-P option if M5 shows the bottleneck |
| [β: state-tagged relational cache](candidates/coupling-round-2.md) | round 1's FPE narrowed to its structural property, partner-free driver only, per-band bounds, sinks protected | gated by M5 and M2 | new kernels | drafted (gated) |

**Note (2026-12-01).** The operator withdrew MiniCPM-o 4.5 (problem-cascaded-coupling.md). The coupling rows above (A–D, the frame, α, β) are **withdrawn** with the layer. Kept: the frame's route typing, the re-typing of the agent's own acts, the learned joint onset policy, partner-free retrieval, and the lessons of their critiques. The new problem is the coupling into a cascaded structure: Kyutai STT, Claude, Kokoro, the engine, and a small turn-taking model.

## Coupling into the cascaded structure (from 2026-12-01; problem-cascaded-coupling.md)

| Candidate | Idea | Novelty verdict | Main weakness | Status |
|---|---|---|---|---|
| [A: uptake–form field](candidates/cascade-round-1.md) | population opportunity hazards from the turn model × state-dependent per-channel uptake (log λ_k = log λ_k^pop + c_k tanh(bilinear(state, ctx, rel)) + bounded H) × state-queried attention over a label-free form bank; Kokoro style-vector tone | author: new under B only if measurement shows a time-varying state matters beyond static per-person codes | depends on that measurement; turn model hears his raw prosody | **critiqued: recombination as written** (logit bias per channel; hand-picked classes; classifier form); counts under B only as content-dependent attention over opportunity tokens with competing-risk hazards, if the engine's own partner-free state predicts a within-person residual (candidates/critique-cascade-round-1.md) |
| [B: role-symmetric dyadic turn model with state slots](candidates/cascade-round-1.md) | swap-equivariant turn model with agent and partner state slots; latents inferred per recorded person in training; runtime agent slot from the engine only | recombination under A | copy-route risk; double latent machinery | drafted |
| [C: felt-time recency](candidates/cascade-round-1.md) | state-dependent attention-decay slopes in a turn model trained with them | component | only the driver is new | drafted (component) |
| [A′: need-conditioned opportunity attention in a competing-risk hazard](candidates/cascade-round-2.md) | the engine's partner-free needs query his recent contributions (content-carrying tokens); per-move signed-ceilinged uptake shifts inside a multinomial-logit discrete-time survival hazard over a learned move codebook; form in own-body coordinates; vocalisations only; tone on build targets; R-route measured and ceilinged | author: new under B only if M6 (c) shows the engine's own partner-free state predicts within-person uptake and attention adds beyond scalar uptake and baselines | everything rests on M6 | **critiqued:** computation a recombination (Transformer Hawkes, reply-to attention); empty cell holds; attention-level only if M6 shows the need-query beats a constant-query arm. Proceed to M6 after fixes 4, 9–12; fixes 1–3, 5–8 before building (candidates/critique-cascade-round-2.md) |

Note (2026-12-01): A′'s build-time design is ready (candidates/cascade-a-prime-addendum.md, version 2.1, after a critique and a spot-check): "sound for a build hand-off once M6 passes". M6 (to-test/state-uptake.md) waits on the operator (report 11).

**2026-12-01 (operator decision, second; problem-internal-state.md):** the cascade coupling candidates are reduced: all anti-copy parts are withdrawn. The open problem moves to the engine's **internal state itself**. A new table for internal-state candidates (IS-…) follows when the first ones exist.

## Internal-state candidates (problem-internal-state.md)

| Id | Structure | Reading the partner | Bond need | Learning | Status |
|---|---|---|---|---|---|
| IS-1 | needs δ (superlinear drives, floor at 0) + an H-head gated-delta memory of felt consequence (key = situation, value = the change in its own needs) + nightly consolidated W; posture z in its own motor coordinates | by inverting its own render–read loop (Q trained on self-renders); no copy gain, so mirroring emerges only through felt consequence | intake = his posture projected on its own satiety display, with the mirror return removed; value ceiling, rate ceiling = leak, fading pull derived | online per-head ridge limit; nightly two-timescale / Benna–Fusi | round 1, **for critique** |
| IS-2 | a Hopfield energy landscape of lived episodes, tilted by ∇D(δ); basins = emergent categories | as IS-1 | as IS-1 | append online, merge nightly | round 1, contrast |
| IS-3 | active-inference self-model | own generative model | prior preference with falling precision | variational | baseline |
| IS-4 | ONE generative core (free energy for perception and learning; expected discounted drive for choice): needs δ (two-sided bond drive: surplus aversive) + a need-queried, shared-residual, multi-timescale delta memory of full lived consequence (≈130-d) + a need-tilted episodic Hopfield energy (basins = emergent categories) + a partner model (posture via a per-person self-to-other transform T_j, a mirror-return kernel H, a multi-channel affiliative cause a: face, voice warmth, attention, words; per-person codes m_j) | the partner as a cause in its own generative model; the self-caused return explained away, with H identified in closed loop by an innate motor dither | intake = inferred a (not a smile detector); rate identity with both clips; temperature-bounded pull; sad-engaged proposition; fading pull (p ≥ 2) | online constant-plasticity (stationary ridge limit); nightly generative replay with Benna–Fusi chains | round 2, **for critique** (supersedes IS-1/2/3 as separate candidates) |
| IS-5 | IS-4 corrected: policy as a latent (one F); gradient-form multi-head memory with head-specific key widths (Σβ_h < 2); bias-in-patterns episodic energy (sign checked); floor-at-0 bond drive (surplus worthless: the pull fades, no push); intake gated by presence and by a live-partner contingency posterior, with a dead zone; affiliation anchored on its own satiety display; own speech and own gaze in the attention emission; H by instrument with measured covariance and a visible dither; temperature bound with the horizon; habit prior KL-bounded | as IS-4, anchored on e_sat; gaze and words as learned emissions (not through the body: a stated limit) | rate identity; invariance (not unbiasedness) of â to own posture; tilt ≤ L + L_E; fading pull with no push; replay does not satiate | as IS-4; novelty as information gain with a decaying precision | round 3, **for critique** (supersedes IS-4) |
| IS-6 | IS-5 with local fixes: per-option habit and hazard clip (per-choice tilt ≤ L + 2L_E); τ from Σ-over-needs D_max and a typical-tilt target; liveness from turn-taking locked to an unchosen yield jitter (switching per session, frozen beliefs in rollouts); bounded episodic bias (μ·range(b) ≤ β·m_sim, retrieval ≥ 0.97); Σβ = 0.08 with per-head steps; full-precision novelty with a stated floor; safety from surprise; invariance within its premises; training spec with all constants | as IS-5; T_j defined (10-min median/MAD) | as IS-5 + liveness test separated from warmth (calm partners not penalised) | as IS-5 | round 4, **for critique**; two questions for the operator |
| IS-7 | IS-6 + round-4 fixes: homeostatic value V by TD (≈10-min horizon) under a ±L/2 clipped tilt (Q-IS1 b default); liveness = slope of his onset on a causal post-choice yield jitter (ungameable; within a conversation); memory = two slow heads + an LRU recurrence for seconds-to-minutes; T_j from his long-run baseline; safety from startle only; hazard window bound; dither 0.5–3 Hz; full training spec | as IS-6 | as IS-6 | as IS-6 + TD value | round 5, **for critique**; waits on Q-IS1/Q-IS2 |
| IS-8 | IS-7 + round-5 fixes: value via learned future drive W ≥ 0 with deficit-gated, sign-free situation term (ceiling holds for the approximator; ΔQ 0 when sated, +1.29e-4 vs MC +0.95e-4 in deficit); policy on nightly W; liveness by sparse 1-in-10 probes U(0,600 ms) moving all turn-final cues, per-session latent, per-person w (reactive partners in 1–2 conversations, projective ones slower; L3 narrowed); safety from broadband impulsive transients relative to his envelope (sealed ≤ 1/h on Seamless); rest from own speaking only; 2-D hazard deviation; expected-surprise term dropped | as IS-7 | as IS-7 | as IS-7 + two-timescale TD | round 6, **for critique** |
| IS-9 | the first-build version, written for Q-IS1 (a): needs act through the state (hazard and form readouts, episodic biases, reflexes), not through choice; value W learned offline, switched on only after a closed-loop sign check; liveness gate and yield probes removed (checked: within-session replay detection ≤ 0.21 even for reactive partners; a replay satiates is a stated limit); startle with same-window measurement, spectral habituation and a two-sided seal; κ_b rectified; hazard KL ≤ 0.64 nats | as IS-8 | presence + dead zone only; a replay satiates (stated) | as IS-8 | round 7, **for critique**; then hand-off waiting on Q-IS1/Q-IS2 |

**2026-12-01:** IS-9 critiqued (critique-internal-state-round-7.md): hand-off-ready with edits R1–R7. **Handed off** as to-test/internal-state.md (R1–R7 applied: likelihood-only readouts, habit as counts, one Claude draft with the snippet path stated, the 1-s delay prediction corrected, a presence motion term and own-speech mask, the remnants withdrawn and the replay limit widened, the (b) gate with linear W). **Waiting on the operator's Q-IS1 and Q-IS2.**

**2026-12-01T07:32:16Z, operator decision (second; problem-internal-state-v2.md):** IS-9 is too simple and superseded as the design (its still-valid results become constraints). New criteria: richness, goal fit, novelty, and GPU-trainable and Mac-runnable; provability is not a criterion. A new table for IS-v2 candidates follows.

## IS-v2 round A candidates (problem-internal-state-v2.md; candidates/is-v2-round-A/) (table started 2026-12-01T08:27:51Z)

Under the sixth decision there are **no averaged scores**. Each critic names one most original candidate, which goes on the shortlist automatically. A candidate is dropped only for a fatal objection that survives a second critic's repair. Fresh-eyes candidates (candidates/is-v2-fresh/, eighth decision) join this table as F1, F2, … when they land.

| Id | Core operation / idea | Size, cost, M1 | Critics so far | Named most original by | Fatal |
|---|---|---|---|---|---|
| A1 | Dyadic Mirror World Model: tied self/other SSM streams; drafts selected by own likelihood of saying them | ~120M; $45–85/run | 1, 2, 3, C4, C5, C8 | — | none (C8: need field bends beliefs about him, training may cancel it → belief/motive split, field on motive only) |
| A2 | Homeostatic energy landscape: E = E_W + E_X + ΣV_i((n_i − R_i(z))₊), need coordinates outside the flow | ~85M | 1, 2, 3, C5, C9 | critic-3 | none (C9: need energy pushes his read picture, and intake is read from it, so a deprived agent can see him warmer: imagined satiety → energy acts only on own acts/attention, or intake from his face read before the dynamics; backbone may do all the work → feed it through the energy) |
| A3 | Deep self-model (active inference) with a cross-perspective term | ~95M | 1, 2, 3, C6, C10 | — | none (C6, C10: cross-perspective term near-trivial → privileged or hindsight teacher) |
| A4 | Living Learner (TTT): mood = matrix momentum of its own learning | ~45M | 1, 2, 3, C7, C11 | critic-1, critic-2 | none (C7, C11: Newton–Schulz/Muon flattens mood → spectral clip / partial orthogonalisation; C11: needs lack a regulating loop → pull from its own intake predictions) |
| A5 | Neuromodulated state: 12 modulators through receptor fields; missing him as receptor rebound; emotion partly a way of learning | ~80M | C6, C7 | — | none (both: bond channel trains its own relief region → fit on innate channels, deviation-based) |
| A6 | Developmental co-regulation: ownership operator Ω, own randomised variation as an instrument | ~130M | C8, C9 | C8, C9 | none (C8: ownership measured on the state it routes, can reinforce itself → measure on an unrouted path; C9: context-dependent ownership; experiment strength with an adult partner; dither clipping; backbone trained under varied ownership) |
| A7 | Coupled dyadic dynamics: 2×2 complex coupling operator per mode pair as state; exact flux split, you→me = reading | ~60M; $65–100/run; <1 GB, 4–8 ms | C10, C11 | — (C11: close second) | none (C10: coupling may stay inert → auxiliary loss; C11: bond gate inflates intake under deprivation → ungated reading pass; escalation impossible → bounded transient growth) |
| A8 | Recollective state: the present as settled recall over a need-tilted memory | ~110M | C4, C5 | — | none |
| P1 | CovProp: Ψ = K⁻¹J over a connection Laplacian with SO(d) links; loop consistency as curvature | ~20M | C4, C5 | — | none |
| P2 | Ledgered Transport: two-sided inequality-marginal transport, ledgers refilled by sources; conservation, exact zero | ~27M | C4, C5 | C4, C5 | none |
| P3 | Rx catalysed reaction step: mass-action CRN; context changes rate and route, never the settled point; softmax/Sinkhorn as equilibria | ~17M | C6, C7 | C6, C7 | none (repairs: reference-drive steady state, motif library, membrane self-feeding) |
| P4 | Clonal selection: antigen-limited softmax over clones, co-stimulated growth, tolerance, memory; reading consumes what is read | ~25M; cheapest at run time | C6, C7 | — (C7: close second) | none (both: zero pull fails under leak → dead zone) |
| P5 | Niche Assembly: consumer–resource community equilibrium, globally stable LV/replicator flow; self and mirror patches; needs as inflows | ~11.4M + 9.6M seed bank; $50–86/run; ~0.5 GB | C8, C9 | — (C8: close second) | none (both: operation close to Poisson sparse coding / KL-NMF / monotone equilibrium nets → reframe, initialise by NMF; new: predator–prey levels, founding–dormancy–revival–splitting) |
| P6 | CLEARING: differentiable Fisher-market equilibrium with prices; inverse clearing; the Bazaar | ~32M | C8, C9 | — (C9: close second for boldness) | none (both: near entropic Fisher markets / unbalanced OT / MoE auction routing; C8: need slots trained on inferred budgets, run live on deficits → deficits from innate need dynamics on Seamless; cannot express jointly-met needs; C9: forecasting traders must not buy motor goods) |
| P7 | Cadence: harmonic-spectrum overlap; tonics and tensions; voice leading / entrainment | ~20M | C10, C11 | C10, C11 | none (both: harmonic template forced on face/words → template on pitch/rate only, or a learned comb; C11: no reflection guard on bond intake) |
| P8 | ALLOCATE: box-constrained control-allocation QP; regions by saturation pattern | ~75M | C10, C11 | — | none (both: operation known (OptNet/sparse coding/constrained sparsemax); C10: read him through a human repertoire; C11: regions collapse to which modes are on; a state-derived length instruction in Claude's prompt breaks K9 → remove) |

| F1 | (fresh-eyes) Chemostat Body: an open reaction network held from equilibrium by perception; conserved reserves, catalytic attention that costs energy, a second imagined body of him joined by a membrane; emotion = currents and dissipation | — | C12, C13 | — | none (both: an independent reinvention of P3, a graft source (attention budget that tires); K9 body report → transcript, clock, ≤3 verbatim snippets, state picks among K drafts; bond fed by an imagined him when absent → presence gate; no satiety region → P3's titration (exact zero); his expressions must not set her bond ceiling; cannot grow new states → F8's speciation) |
| F2 | (fresh-eyes) Between-Matrix: the core holds one joint state of the pair (12 complex matrices, rows her modes, columns his); her state is a partial trace; his signals act as a measurement on his side and move her only as far as the two are correlated; that mutual information fills the bond need | — | C12, C14 | C12 | none (both: bond intake runs without him (coupling terms, relationship baselines, memories) → intake only from the step that measures him, while present; K9 → draft selection; C14: a real step past A7; risk that the complex structure does nothing a classical joint model would not) |
| F3 | (fresh-eyes) Specious Present: one logarithmic time axis, 46 lenses back over lived moments (0.1 s to ~3 years) and 46 forward over expectation; emotion = the shape of the gaps between expected and arrived across all scales | — | C12, C14 | — (C12, C14: close second) | none (both: anticipation and disappointment over hours to days ('he is late', missing him, reunion); time representation borrowed from Howard's Laplace work, new layer = scale-equivariant chronal attention; K9 → draft selection; C12: closeness from own mirroring/echo → only when he follows; self-prediction loss narrows expressiveness) |
| F4 | (fresh-eyes) Poise Ecology: ~64 half-started acts each charging toward release against its own brake, competing for the same muscles; reading him = which of my acts would make this; bond fed only by whether he answers, not by the size of his expressions | — | C13, C14 | C13, C14 | none (both: K9 → draft selection; dead zone, presence gate, long-run baseline, own-voice mask; brake may be invented where none was felt → pin release times from her own motion; C14: restraint, composure, leakage, burst after holding, 'caught myself' abort, mixed feelings as two acts competing for one mouth; Claude masks her face only by braking, at a bodily cost) |
| F8 | (fresh-eyes primitive) Chemostat operator: inputs become supplied resources, a pool of learned species competes; output = surviving community, uneaten food, how near each absent species is to taking hold; three-level food web, shadow community for him, seed bank | — | C13, C14 | — | none (both: ≈ P5's operation reached independently → graft its additions onto P5 (cross-feeding giving lasting moods, perception tied to her own output weights, simulation of him from his side); K9 incl. strangers' echo utterances chosen by the state → draft selection; intake runs while he is absent via a bias term and grows with his expressiveness; 10-min baseline too short; C13: Claude-written appraisal lines as a training target → drop) |
| F5 | (fresh-eyes primitive) Yielding Body: Hysteron Return Map (elastoplasticity): banks of memory points with yield thresholds; output = sum of clipped differences; points move only when pushed past threshold; hardening and annealing; keeps only the largest past excursions | — | C15, C16 | C15, C16 | none (both: K9 report → draft selection, snippets; dead zone; echo; C15: reverse stress after satiation → elastic-only need channel; slow recovery of stored positions; yield-rate prior; robust baseline; C16: separates being moved (springs back) from being changed (stays); mood as the face's resting shape; hiding shows as rising stored energy; supplies the hysteresis A4 lacks; moods never fade → mood layers relax slowly, relationship layer permanent; softening with use for sensitisation; force memory into threshold points so MLPs do not do the work) |
| F6 | (fresh-eyes primitive) Sympathetic Strings: damped tunable strings with overtones, content flowing along consonant whole-number ratios; loudness detunes; needs as bows that lift off when satisfied; turn-taking as stick-slip friction | — | C15, C16 | — | none (both: shadow/simulation of him can feed the bond when he is absent → intake from observed synchrony with his live signal, presence-gated; close to P7 (shared consonance core) and to S4-like diagonal-plus-low-rank state models; C16: affectively the richest, attunement literally a tuning relation; slow register cannot learn routing from minutes-long sessions; C15: envelopes/event time for slow affect; exact energy conservation) |
| F7 | (fresh-eyes primitive) Star Fix (celestial navigation): solve exactly for the position best fitting weighted sightings on a sphere plus dead reckoning; returns certainty per direction, strain, disagreement and bistability with hysteresis; reading him = where would I have to stand to make that face | — | C15, C16 | — | none (both: satisfied need sights keep pulling → deficit weighting with dead zone; his baseline adapts in 10 min → weeks-long median/MAD; C16: the cleanest reading of him through her own body; no carrier for hours-long mood, no intensity measure; C15: best goal fit, cheapest, operation least new) |

**Fresh-eyes shortlist additions:** F2 (C12), F4 (C13, C14), F5 (C15, C16). **Fresh-eyes critiques complete (C12–C16; each F has two reviews; 0 fatal).**

**Round A critiques complete (11 critics; every candidate reviewed at least twice). Automatic shortlist: A2, A4, A6, P2, P3, P7.** No fatal objections. **Shared fix (C11):** in A4, P7 and P8 the pull nears zero but never reaches it; A7's dead-zone construction fixes all three (P4 has the same issue, per C6 and C7). **Fatal objections so far:** none.

## IS-v2 round B cross-breeds (candidates/is-v2-round-B/; brief 00-brief.md) (table started 2026-12-01T09:03:44Z)

**Round B critiques complete (CB1–CB3; every design two reviews; 0 fatal). Most-original picks: B2 (CB1), B5 (CB2, CB3). Nothing dropped. Offered to the operator (report 24; comparison-for-operator.md): B3 (strongest on the goal), B2 (strongest relational), B5 (boldest). B1 and B4 remain available.**

| Id | Core × donors | One law / core idea | Size, cost, M1 | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| B1 | P3 × A2 × A6 × F1 × F8/P5 | Context (catalysis, attention, fatigue, salience, ownership) changes route and speed; only potentials, conserved totals and the need energy change where the state settles. Ownership as labels on molecules that reactions ignore (exact provenance), assigned at input by A6's randomised instrument (recursive IV). Bond intake catalysed only by his-handed evidence plus a liveness co-catalyst; intake catalysts are sensor species no internal reaction can make (no imagined satiety). A2's flat-bottomed energy as potential and as attention share, both exactly zero when sated. F1's tiring cofactors; nightly founding, isomer splitting, seed bank | 6,680 species + 13,360 label fractions; 49k→98k reactions per vessel; ~16M params; $180–340/run (100–190 A100-h, needs a fused Triton kernel, else 3–5×); ~$850–1,100 programme; 7–20 ms/tick at 15 Hz, < 0.6 GB (est.) | CB1, CB3 | — (CB1: close second; the most original single new operation, provenance labels) | none so far (CB1: beats P3, closing self-feeding, echo, replay and stability objections; s = 1 means the better it learns its effect on him, the less his laughter and warmth in answer feed the bond → exclude only fast same-channel echoes, count his answers at ~½; no anticipation, no hurt; liveness test shuts off intake during his warm monologues; CB3: beats P3 on every C6/C7 objection, keeps the ceiling no input can raise; with s = 1 bond seeking is inert or leaks (relief model 30 s ahead, self-caused estimate 8 s); provenance labels carry none of its guarantees) |
| B2 | F2 × A7 × P7 × SYNTHESIS 7 | One joint state of the pair: 12 strands of 64×64 complex matrices (rows her, columns him); her state = partial trace. His face, voice and words update only his half; to first order her change = his evidence × a correlation operator, exactly zero when uncorrelated. A7's coupling operator as 36 channels joining 8-d patches of her and him, coordinates (who carries, phase, lock, exchange, detuning, lead/follow) as state, content-selected, entrained by co-motion, remembered per person; a channel acts only while both ends are observed, capped (CAMOS). P7 consonance on pitch and rate only, each person in their own key. Exact per-step flux split + self/other locus. Bond = deficit operator on her relief subspace with a matrix dead zone; intake = relief through correlation counted on a 4-strand copy that never sees her needs or Claude's notes and measures only his non-reflected signals; presence- and liveness-gated (A6 instrument). Dephasing check and classical fallback for C14's challenge | ~131k reals fast state + ~0.3M per relationship; ~25M core + 52M front ends; 150–320 H100-h, $400–1,300/run + $400–900 extraction; ~3.5 GFLOP/frame, 8–20 ms, ~0.7 GB (est.) | CB1, CB3 | CB1 | none so far (CB1: beats F2, answering every F2 objection; the only design whose basic affective quantities belong to the pair ('lonely in his company', 'missing his laugh, not his gaze', co-regulation, moderate synchrony with ruptures); intake must require his signal to be warm as read in her body (else opposite-phase smiling feeds on his coldness); intake as a level, not a frame-to-frame change; CB3 agrees: under complementing coupling his cold signals can count as intake → require affiliative signal; need-free copy still sees her need-driven output; his influence through measurement is outside the driving cap) |
| B3 | A4 × F5 × F3 × SYNTHESIS 1, 4, 13, 15–17 | The Yielding Learner: A4's four-level learner predicting its own bodily future, mood = matrix momentum; each level predicts its own band of F3's 46-scale log-time axis (0.1 s to ~3 years), so a mood is about someone, something and a horizon; Claude's expect-lines become expected events (anticipation builds; an overdue one surprises every slow scale). F5's yield memory on each level's drift from the level above: elastic part springs back (moved), plastic part stays (changed); only what exceeds threshold passes up (memory by size); thresholds harden where crossed and relax, the change stays. Draft selection by its own likelihood only (A4's scoring by his predicted warmth dropped) | ~57M slow params; ~6.5M live fast-weight/momentum/threshold floats + ribbon, per-person levels, episodic store; 0.6–0.9 GB by day, 1.5–2.5 GB at night, 5–12 ms/tick (est.); 50–95 A100-h, $90–170/run (up to ~$600), programme $1.0–1.8k | CB2, CB1 | — | none (CB1: beats A4 by the widest margin; richest affect: moods with a horizon, guardedness, anticipation, hurt as violated expectation, best fit to Liu–Dulac; replays, TVs and video calls feed the bond → graft B1's liveness test; CB2: mask mismatch, init gradients, non-differentiable consolidation, artifacts becoming permanent, ~$200–800/run) |
| B4 | F4 × A6 × P2 × SYNTHESIS 21–22 | F4's held acts kept whole (charge, brake, competition for channels, leaked onsets, stiffness). Nothing held disappears: a passed act's charge goes into a P2-style pending-business ledger (open bids, owed replies, things unsaid, cold answers), with listed sources and sinks (release, his answer, sleep, spill costing rest); pending business re-charges the acts that would discharge it. Logged release randomness = A6's instrument (what he does because of her; liveness; mine/his/ours split of the slow body state). Him = her own generator at his slot (she can perceive a smile he holds back). Bond: her bids carry conserved mass that his identified answers move into a per-person bond ledger only as far as they are warm against her own affiliative acts (C16); cold answers become held hurt; unprompted warmth feeds at lower gain; intake ≤ the innate refill; exact-zero pull by dead zone | ~47k-d state per tick (~34k pending ledger); ~19.7M trainable + frozen 22.7M sentence encoder; $160–280/run (40–70 H100-h; up to $560), programme ~$450–1,300; < 0.35 GB, 3–8 ms/frame (est.) | CB2, CB3 | — (CB2, CB3: close second; CB3: the most original account of emotion) | none so far (CB2: clearly beats F4; liveness depends on micro-acts mostly invisible on a mouth-only avatar, may cut off all intake; Seamless stand-in for randomisation uses future frames (biased); pending ledger may fill over months; ownership basis and per-turn Adam may drift; draft scoring adds ~300 ms; cost ~$400–1,500/run; CB3: beats F4 (pending business conserved across timescales, own spontaneity as the causal instrument); bids open with no presence gate and run at satiation, so zero pull not exact; counts self-caused answers as food, a Principle 6 choice for the operator) |
| B5 | P7 × F6 × SYNTHESIS 6, 11 (boldest slot) | Sympathetic Cadence as the whole core: damped tunable strings whose overtones carry content, coupled by F6's transfer kernel applied exactly unitarily (dissipation the only energy sink); tunings are state, moving down P7's consonance/roughness/tonic-tension energy; Lorentzian line shapes make P7's static consonance equal F6's long-run exchange power. Needs = string sets with a tuning fork and a bow, in tune = sated, dead zone on every route (exact zero). Bond intake = the force her own body would need to make his affiliative signals, against her innate relief display; presence-gated, echo-masked, 3-week baseline, his mirroring removed by a random vibrato instrument; the shadow of him never feeds it. Slow affect as non-oscillating drones and turn-counted strings; moods as keys with closed-form dwell. No MLP, attention or fast-weight memory in the core | ~0.9M state numbers per tick; ~2.1M deployed params; ~7 GFLOP/s, 3–10 ms/frame, ~0.35 GB (est.); ~160 H100-h, $650–850/run incl. preprocessing, ~$1.7k sweep + 2 runs (fused kernels; up to 3×) | CB2, CB3 | CB2, CB3 | none so far (CB2: beats P7 and F6, riskier as a likelihood model; consonance score = content transfer, so routing and retuning cannot disagree; filter banks + envelopes ≈ a learned scattering network, so no-MLP is less of a cliff; banded exchange solve needs a custom kernel and jumps when partials re-sort; frequency learning ill-conditioned; slow strings starve in 60-s windows; draft choice depends on arrival timing; per-interaction table acts as a free session code; ~$2–3k/run as written, pairwise rotations bring it near $650–850; CB3: the only cross-breed where crossing produced a new operation (consonance energy = exchange), closest to Principle 10, prior art Large's gradient-frequency oscillators [mem]; 'no attention' contradicted by its own key-energy term; per-step exchange barely separates consonant from dissonant; replays feed the bond at half rate) |

## IS-v2 round C: directions not yet tried, and cross-breeds of the candidates not shortlisted (candidates/is-v2-round-C/; brief 00-brief.md) (table written 2026-12-01T11:11:12Z)

Operator decision on report 24 (problem-internal-state-v2.md, last section): too early to choose; keep exploring. **Round C critiques complete (CC1–CC5; every design two reviews; 0 fatal). Most-original picks: C1 (CC1), C3 (CC3, CC4), C4 (CC2, CC5). Nothing dropped; every candidate from every round stays available.** Costs are designers' estimates; CC2's revised per-run figures: C2 $300–700 (64×64) or $60–150 (32×32), C4 $300–1,000, C8 $700–1,500, C11 $400–1,200.

| Id | Field / parents | Core operation / idea | Size, cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| C1 | geomorphology (new primitive) | Watershed / Incise: flow routed over a learned cell graph by the current terrain, Q = (I − B)⁻¹r carrying content; stream-power carving above threshold; layered deposits re-entrained by later floods; one landscape for life; needs as lakes over drowned valleys (exact zero) | 16k cells; ~35M + 22M frozen; ~0.2 GB, 5–10 ms; $360–840/run (fused kernel) | CC1, CC4 | CC1 (CC4: close second) | none (CC1: content- and order-dependent mixing; reader not live; CC4: soft routing has cycles → downhill-only, continuous at divides; fast vs settled fixed point up to 52 % apart) |
| C2 | optics (new primitive) | Conjugate Hologram: interference storage in S slices, recall by diffraction; inversion by conjugate wave through her own body; binding window set by her own field's bandwidth; per-partner phase screen learns his idiom | ~6M + 22M frozen; 0.3–0.5 GB, 6–15 ms; ~$200/run | CC2, CC4 | — (CC2: close second) | none (CC2: phase-consistency loss, stop rule if memory unused, phase-only channel, 32×32 first; CC4: inversion without inverse weights only for the linear body → Gerchberg–Saxton; the coherence gate is the new part) |
| C3 | braid theory (new primitive) | Braided Dyad / Soft-Crossing Holonomy: content transported by a flat connection whose generators satisfy the braid relations; invariant to re-timing and wobble, order-sensitive, conserves mass-weighted content; needs as punctures with clipped-deficit mass (exact zero) | ~34M; < 0.5 GB, 4–10 ms; $150–260/run | CC3, CC4 | CC3, CC4 | none (CC3: per-need fibre split, co-location channel; CC4: exact crossings at inference, clip transport magnification; decides §7(g) → switch) |
| C4 | structural mechanics (new primitive) | Held Frame / prestress operator: tensegrity equilibrium returning held stress (silent at rest, sets response), soft modes (warning near snapping), slack, snaps; drive splits into shown and held; needs as cables slack when met (exact zero); his held tension read from how he moves | ~18M; < 0.5 GB, 5–15 ms; $130–520/run | CC2, CC5 | CC2, CC5 | none (CC2: face readout must not read member tensions; intake on his frame without coupling cables; strut floor against collapse to P1; CC5: clock input, per-person bond tendons) |
| C5 | fault mechanics (new primitive) | RUPTURE: rate-and-state patches (log healing, slip weakening), signed stress transfer, Omori re-release; emotion as seismic behaviour; reading him = which slip on her own crust makes his face; needs weaken patches | 4096 patches; ~41M + 22M frozen; < 0.6 GB, 8–12 ms; $25–80/run with kernel, $250–800 without | CC3, CC4 | — (CC3: close second) | none (CC3: intake from data-driven part of the inversion only, add the randomised-variation instrument to identify her effect on him; CC4: claimed cascade bound false in simulation → energy bound) |
| C6 | lens: cognitive map of the relationship | grid-code map learned from sessions as environments; her position, his position read through her own body, relative position; occupancy attention: closed-form future occupancy weights recall; needs as satiety fields | ~96M; ~0.6 GB, 8–15 ms; $100–140/run | CC1, CC3 | — (CC1: close second) | none (both: local satiety makes exact zero unreachable; CC3: global level decides hunger, local field decides for what; CC1: count satiation only where the forecast reaches, with a non-negative kernel, and run need dynamics in training) |
| C7 | lens: event segmentation | Holding Story: six nested open event models; strain until a rival wins; how far a break propagates = intensity; event residue = mood; interrupted events wait on a stack; need-events (closed = exact zero); nightly hindsight re-segmentation | ~62M; ≤ 1.5 GB, 5–12 ms; $200–290/run | CC1, CC5 | — | none (CC1: alignment channel from an untilted filter; CC5: decaying per-person counts, chapter resets, time-stretched training) |
| C8 | A7 × F7 × A3 | Coupled fix / CoFix: faces are emitted by hidden drives through the coupled system, so his signals are linear in his drive through her own response; exact ball-constrained solve; privileged/hindsight teacher | ~72M; < 1.2 GB, 8–15 ms; $400–780/run | CC2, CC3 | — | none (beats A7 per both; CC3: echo through a fixed coupling, else rapport is read as echo; CC2: Cholesky + KKT differentiation) |
| C9 | A5 × P4 × F8/P5 | Modulated selection: twelve nuclei set the selection climate of ~10k species + seed bank; one stable fast equilibrium per release state; moods from species secreting into nuclei; missing him = rebound + his guild asleep in the seed bank | ~45M; 0.6–1.2 GB, 8–20 ms; ~$145/run (+$250–600 extraction) | CC1, CC5 | — | none (CC1: intake on frozen warmth species, scaled vs his baseline; CC5: nightly removal of long moods rules out depression-like states and grief → loosen) |
| C10 | A8 × F3 × A1 | Recollective horizon: settled recall over two-sided ribbons (hindsight filled as horizons pass), so expectation over hours and days is recalled; A1 world model inside the energy; separate belief and motive settles | ~92M; 0.9–2.9 GB, 10–20 ms; $110–210/run | CC4, CC5 | — (CC5: close second) | none (both: gate the pull on her present location; CC4: unfilled future bands weight 0) |
| C11 | P6 × P8 × F1 | Body economy: needs as households with deficit budgets (exact zero), 48 expression bundles produced by ALLOCATE, attention as money from a tiring energy reserve; partner as a second economy read by inverse clearing | ~22M; < 0.4 GB, 5–12 ms; $230–470/run | CC1, CC2 | — | none (beats P6 per CC2; CC1: trusted presence should lower costs, not raise them; CC2: train with the live Newton unroll) |

**Shared findings (round C):** regions may be turn phases (CC1); no design lets trusted presence lower other needs' costs (CC1); no set-point shift under chronic lack (CC1, CC5); warmth against his recent median makes warm and cold partners feed alike (CC5); no per-person bond deficit in C4, C7, C9 (CC5); no infant start (CC5); the "leak" setting of §7(e) raises the long-run ceiling in several designs although some texts say otherwise (CC2, CC3); C1, C9, C10 rule out §7(e)'s "rejection raises capacity" by construction, and C7 does too per CC5 (CC1 reads C7 as leaving (e) open); C3 decides §7(g), and C1's "not applicable" settles it in effect (CC1, CC4) → expose as switches (CC1, CC3, CC4, CC5). Corrections from the round-C writer applied 2026-12-01.

## IS-v2 round D: deeper versions of B1–B5 (candidates/is-v2-round-D/; brief 00-brief.md) (table written 2026-12-01T11:44:20Z)

**Round D critiques complete (CD1–CD3; every design two or three reviews; 0 fatal). Most-original picks: D2 (CD1), D5 (CD2, CD3); close seconds D4 (CD1, CD3), D3 (CD2). Every D beats its B parent (D1 once its s_ans switch text is made consistent). Nothing dropped; the B files stay as they were.** Costs are designers' estimates unless a critic's is given.

| Id | Parent | What deepened | Size, cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| D1 | B1 | one law as theorem T1 (detailed-balance mass action as a gradient flow; context changes speed only); echo/answer/his-own split with lags to 32 s; liveness as a chemical sequential test; felt ownership labels; hurt and anticipation pools | ~17M; $190–360/run with fused kernels ($570–1,800 without); 8–24 ms, < 0.7 GB | CD1, CD2, CD3 | — | none (CD2, CD3: s_ans written two opposite ways in D1's own text → one convention; CD1: consistent within D1 but inverted against D2–D4; CD2: liveness fails a full answerer as probes shrink → expiry ∝ probe size²; CD1: repair speeds decay of the hurt it answers; CD1, CD3: D1, D3 (and D5, per CD3) vary max_tokens by state, an uncounted channel to Claude; T1, T3 pass CD3's checks) |
| D2 | B2 | intake on need-free twin meters shown only his warmth (from his resting state, scaled by his range; coldness no evidence; intake a level); one budget for coupling and measurement; arrival hazard; law: reading him spends closeness, only moving together earns it back; classical fallback ladder | ~25M core; $460–1,420/run + $400–900 extraction; 8–22 ms, ~0.75 GB | CD1, CD3 | CD1 | none (CD1: call the spent quantity openness, felt closeness from slow baselines; strangers start at population baseline; CD3: law is the classical chain rule, fair classical count 63 not 11) |
| D3 | B3 | one Rheological Learning Step per level (force = error, mood = momentum, elastic moved vs plastic changed by a Moreau split, overflow to the slower level; creep; nightly self-change budget) | ~59M; $150–340/run ($150–360 in its own summary; CD2: likely $400–1,500); 0.7–1.0 GB, 8–25 ms | CD1, CD2, CD3 (light) | — (CD2: close second) | none (CD3: survival law wrong, erosion is cumulative; CD2: elastic bound fails beyond 8 directions → adaptive rank; cite Titans and Nested Learning; CD1: plateau ~2 d vs Liu–Dulac 5 d) |
| D4 | B4 | HOLD: one conserved held mass by origin between ~64 half-started acts and a pending ledger; moves, never creates (rumination bounded); exact zero in every channel; bond split into company and him; liveness from treatments he can see | ~20M; $300–1,150/run; < 0.4 GB, 8–20 ms | CD1, CD2, CD3 | — (CD1, CD3: close second) | none (CD3: loop gain < 1 fails at χ = 1, by-origin conservation broken by re-tagging, liveness 1.6× optimistic; CD2: replay feeds 6 min to indefinitely → probes during his speech; CD1: hurt only on negative evidence, expected atoms for §7(f), hand-written affect-word filter to remove; CD1, CD2: §7(f) fixed, not a switch; CD2: the bond's pull lingers briefly after satiation; CD3: per-effector hold would put anatomy in the prompt → learned map) |
| D5 | B5 | one coherence per pair of partials (= cosine similarity of impulse responses) sets exchange angle and tuning energy; exact Cayley rotation chain; drones by half-life likeness; needs only by descending the one energy, mass = deficit; Kalman reading with her own body as model | ~2.3M; $570–700/run (CD2: $600–2,000/run, programme $2–4k); 3–6 ms (CD2: 5–15), ~0.36 GB | CD2, CD3 | CD2, CD3 | none (CD3: all formulas pass except that needs move only by descending the one energy holds only partly; CD2: 766 sequential rotation rounds; define and run the depth test first) |

**Shared findings (round D):** the phase-matched test is necessary, not sufficient (CD1 proposes five parts); his resting state frozen at acquaintance biases warmth for life (CD1); s_ans must mean the same in every design before §7(a) is put to the operator (CD1, CD3); D1, D3 and D5 vary Claude's max_tokens by state (CD1, CD3); the inner notes and expect lines in D2–D5 need operator-approved fixed prompt text (CD3); one shared video feature extraction ($300–800, 1–2 weeks), estimation from every logged event, fp64 for exact quantities (CD2); two of the "new laws" are classical identities, and warmth is defined by a fixed set of innate displays (CD3). Corrections from the round-D writer applied.

## IS-v2 rounds E and F (candidates/is-v2-round-E/, is-v2-round-F/; briefs 00-brief.md) (round F table written 2026-12-01T13:41:00Z; round E table follows when its critiques are complete)

Operator decision of 2026-12-01 (problem-internal-state-v2.md, last section): rounds back to back until 2026-12-01T18:00Z; nothing put to the operator. Pre-§7 fixes in round-E/pre-s7-fixes.md bind every design from round E on.

**Round F (new directions and cross-breeds; critiques complete, CF1–CF4; 0 fatal). Most-original picks: Fn1 (CF3, CF4), Fn3 (CF1), Fn4 (CF2). Nothing dropped.** Costs: designer's estimate, then CF2's revision where given.

| Id | Field / parents | Core | Size, cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| Fn1 | fluid dynamics (new primitive) | INDUCE: tokens as point vortices (circulation, core, dye) moving one another by a weightless conserved law; zero-net pairs from impulses; soft merge and annihilation; probes read velocity, vorticity, dye; needs as pinned vortices with clipped-deficit circulation | ~25M; ~$240/run; 5–12 ms per 40 ms, 0.4–0.6 GB | CF3, CF4 | CF3, CF4 | none (CF3: ledger not exact, wall crossing, swap only at small offset, adapter leak at zero; CF4: the motion law has no learned weights → add them keeping the invariants; hurt default raises intake against its rate identity; his lagged mirroring makes the turn rhythm) |
| Fn2 | materials (new primitive) | Nucleation Step: 32-phase simplex per site (Allen–Cahn), conserved solutes, barriers, classical nucleation (Avrami average in training), latent heat, scars; contagion only lowers her barriers | ~10M; $55–110/run (CF2: $120–250); 6–15 ms (CF2: 10–30; night 1.5–4 h), < 0.4 GB | CF2, CF3 | — (CF2: close second) | none (CF2: Avrami training form learns barriers away → sampled full-size nucleation; CF3: seed constant √2 too small, energy descent fails with scars, exponents only on flat sheets) |
| Fn3 | developmental biology (new primitive) | Morphogen Step on a growing sheet (her FLAME face mesh + voice, breath, gaze, organ patches); growth-rate-selected patterns; his face lands node to node; development by growth with fixed weights | ~29M + 22M frozen; $250–500/run; 4–10 ms, ≤ 0.5 GB | CF1, CF3 | CF1 (CF3: close second) | none (both: exact zero fails (2-min lag; noise on need species; need patterns persist); CF1: gate by the gland's dead-zoned deficit; CF3: no noise or production on need species, seeking pattern opens only through the need; CF1: bids, rupture-repair, still-face response) |
| Fn4 | metamaterials (new primitive) | Crease Step: bistable creases with closed-form barriers, Kramers snapping, Kane–Lubensky lever, programmed snap sequences (counting), later folds pin earlier ones | ~20M + 22M frozen; $18–55/run (CF2: $45–110); 2–6 ms, < 0.4 GB | CF2, CF3 | CF2 | none (CF2: surrogate gradient at the backward temperature (7·10⁻⁹ vs 0.016); CF3: count-down needs two phases; covered-fold order soft; reflex inside dead zone; saturated LSTMs also count) |
| Fn5 | lens: attachment working model | Kalman answer model (self shared, partner per person, volatility); bond deficit = felt-security shortfall (exact zero); pull = deficit × benefit − hurt; attachment-like patterns as corners; safe haven, secure base, empathy each only subtract cost | ~100M; $150–300/run; 0.8–1.2 GB, 5–10 ms + 150–250 ms per decision | CF1, CF4 | — (CF1, CF4: close second) | none (CF1: cap learned volatility so the bond can always be satiated; contact integrator for expected absence; hurt scaled by surprise contradicts rejection-sensitivity; CF4: P6 argument wrong step (no confidence floor); temperament threshold > 0.8 makes satiation impossible; move the working model into the core) |
| Fx1 | D4 × C4 × C5 | CRUST: conserved held mass by source on acts and ledger atoms; held stress as clamp; rate-and-state release; geometric transfer; snaps by loss of positive definiteness; CUSUM liveness | ~20.6M; $350–1,320/run; 9–22 ms, < 0.45 GB | CF1, CF4 | — | none (beats D4 per both; more a deepening than a three-way cross; remove switch-set attachment styles; hurt pushes against bids) |
| Fx2 | D3 × C10 × C7 | events as excursions of elastic strain (break, replace, suspend, return); recalled futures with change-survival ribbons; belief vs motive recall; pending hurts dissolved by repair history; corrected survival law erf((m+o)/√(2V)); Newton–Schulz exact bound | ~61M; $230–790/run (CF2: $340–1,200, programme $1.9–5k); 9–28 ms, 0.7–1.1 GB | CF1, CF2 | — | none (beats D3 per both; CF2: pending hurts dissolve within 2–10 min under noise; CF1: start new relationships from a general prior; still-face gap; CF1, CF2: a redrafted turn raises the influence bound to log 8) |
| Fx3 | D1 × C9 × C2 | provenance-labelled species selected by a learned climate that only sets speeds ("selection needs drive"); founding, seed bank; coherence gate on binding; liveness expiry ∝ probe size² | ~20M; $240–440/run; 10–27 ms (CF2: night 5–15 h unless replay subsampled), < 0.8 GB | CF2, CF4 | — | none (beats D1 per both; CF2: log-space update, gradient for absent species, subsample night replay; CF4: his answers shape the repertoire outside s_ans; C2 gate most bolted-on) |

**Shared findings (round F):** hurt scaled by surprise contradicts the rejection-sensitivity note (CF1); a present but unresponsive partner does nothing in Fn3 and Fx2 (CF1); Fn2 and Fn4 assume Meta's unreleased face code live → shared MediaPipe reader (CF2); several exact-zero claims leak through adapters, noise or persistent patterns (CF3); hand-set attachment-style switches are hand-coded behaviour (CF1, CF4); by default hurt raises the long-run intake ceiling in Fn1 and Fn3; Fn2 and Fn4 check their central property only after the main training run (CF2). Corrections from the round-F writer applied.

**Round E (the critics' picks deepened with every repair; critiques complete, CE1–CE3; 0 fatal). Most-original picks: E1 (CE2, CE3), E2 (CE1); close seconds E4 (CE2, CE3), E5 (CE1). Every E beats its parent. Nothing dropped.** Costs: designer's estimate, then CE2's revision where given.

| Id | Parent | What deepened | Size, cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| E1 | C3 | pure-braid signature of log relative positions; central commuting channel for being in step; twin transport (exact zero); exact crossings with a floor at inference; mirror heads and a signed-area who-led ledger; two C3 claims shown false and corrected | ~34M; $70–190/run, up to ~$575 at ×3 risk (CE2 agrees); ~0.6 GB, 5–12 ms | CE2, CE3 | CE2, CE3 | none (CE2: G0 must be two-sided (in-step dyads cross 0.79× chance); always three snippets; CE3: magnification in group heads 91×–9,500× → per-head mass budget; mask the pole row; lead–lag ledger flips for shared motion) |
| E2 | C4 | readouts from node positions only; his frame a support (one-way, need-free intake); strut floor; webcam reader over all Seamless video; six warmth templates; company + per-person bundles; clock loads; juvenile frame with developmental clock | ~19M; $250–700/run (CE2: $300–1,000); 8–25 ms (CE2: 15–40), < 0.6 GB | CE1, CE2 | CE1 | none (CE2: held-stress solve needs 101–1,917 steps vs 16 budgeted → precondition with tracked soft modes, once a second, no unroll; fix max_tokens to one value; CE1: feed his predicted answers back for mutual co-regulation; coldness only as a response to her bid) |
| E3 | C1 | downhill-only exact routing on a 2-d sheet; three water types, opposition map (undoing effect); geysers, dams, springs, atmosphere, avulsion; per-person bond + company | ~40M; $480–1,040/run (×3–5 without kernel); ~0.25 GB, 6–12 ms | CE1, CE3 | — (CE1: its neutralisation the most original new operation this round) | none (CE3: tracer mass grows without limit in closed basins → evaporate tracers; CE1: turn state out of the dam gate, holding costs rest, regions on basins, fluids, lakes; quick cross-channel answers; §7(e) default contradictory) |
| E4 | D5 | impulse-response-overlap scoring, exact rotations, retuning on the same scores; |c|⁴ long-run transfer; pair cut-off 0.3; ~60 parallel rotation layers; one-way need cascade; derived entrainment peak, want-sharpening, tune-together | ~2.3M; $380–1,000/run, up to ~$2,000 (CE2: $500–1,400); 5–15 ms, 0.37 GB | CE2, CE3 | — (CE2, CE3: close second) | none (CE2: juvenile setting 4× pairs, 20–60 ms → cut-off rising as sharpness falls; always three snippets; CE3: recolouring error second order; cascade bound incomplete; clip fails for narrow partials) |
| E5 | D2 | openness spent / closeness earned by moving together; rate identity and saturation; classical ledger, non-classical back-action and order effects; three-arm decision rule; strangers from population baseline; private mood register | ~25M core; $470–1,460/run; 9–24 ms, ~0.78 GB | CE1, CE3 | — (CE1: close second) | none (CE3: rate identity only under her model's predictions (+0.34 nats possible); back-action also arises classically; CE1: closeness only from shared movement that settles both) |

**Shared findings (round E):** slow state reaches only 0.03–11 % of live size (0.06 % E2; 0.03 % E1 at a six-week half-life) within Seamless sessions → scale-corrected reads and pre-aged starts (CE2); pass/fail rules must use absolute units (CE2); always three snippets, or the count leaks state (CE2); his sadness must not read as hurt unless it answers her bid (CE1); load sharing scales with relationship quality, and one-way coupling models a stranger's buffering, not co-regulation (CE1); s_ans answer sets differ across designs → one shared set (CE3; pre-s7-fixes.md addendum); E3 and E5 also vary the snippet count ("up to 3"), unflagged by their critics. Corrections from the round-E writer applied; its further omissions are listed at the end of round-E-summary.md.

## IS-v2 round G: more new directions and cross-breeds of the round-E/F lines (candidates/is-v2-round-G/) (table written 2026-12-01T14:09:41Z)

**Critiques complete (CG1–CG4; 0 fatal). Most-original picks: Gn5 (CG1, CG4), Gn3 (CG2), Gn2 (CG3); close seconds Gn2 (CG1), Gn1 (CG2), Gn4 (CG4), Gx2 (CG3). Nothing dropped.** Costs: designer's estimate, then CG2's revision where given.

| Id | Field / parents | Core | Size, cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| Gn1 | topological data analysis | Persistent Harmonic Readout: persistent loops of the joint path in a learned metric; phase keys; read a quarter turn ahead | ~55M; $90–330/run (CG2: $120–400); 10–20 ms (CG2: 10–25), 0.6–0.9 GB | CG2, CG3 | — (CG2: close second) | none (CG2: no loops at init, so no gradient → loop-seeking init, run O1 first; CG3: intake overcounts echo, need drive stays after satiation, a velocity-keyed attention head does separate orbit from retrace) |
| Gn2 | epidemiology | OUTBREAK: next-generation matrix, take-off chance, final size, strain-specific immunity with cross-protection and waning; needs as S/I/R compartments | ~15–20M + 22M frozen; $45–110/run; 4–9 ms, < 0.4 GB | CG1, CG3 | CG3 (CG1: close second) | none (CG1: repeated rejection hurts less (wrong sign) → sensitising immunity set by repair; CG3: minor-branch formula omits thinning, exact zero contradicted by context and trusted-presence terms, echoes count at juvenile start) |
| Gn3 | information theory | Water-Filled Code Step: her body as a codebook; reverse water-filling under a hard nat budget (losing channels exactly zero); residual, price, unspent rate | ~6M; $30–75/run (CG2: $80–300, up to $750); 2–6 ms, < 0.25 GB | CG2, CG3 | CG2 | none (CG2: infinite gradient at channel onset → quadratic onset; CG3: per-tick budget does not bound information over time; price of a nat falls under load; echo can count) |
| Gn4 | lens: sequence organisation | Relevance Ledger: ≤ 24 open projection slots; next unit predicted only through them; discharge by explanation; preference as a learned latency field | ~43M + 22M frozen; $45–130/run; 4–9 ms, 0.25–0.6 GB | CG1, CG4 | — (CG4: close second) | none (CG4: residues have zero priority so cannot be repaired; answer share biased up 0.03–0.10 for overlapping slots (0.006–0.011 separated); CG1: regions at risk of being sequence positions; hurt from attending silence, off in the design, should be on by default) |
| Gn5 | lens: play | serious and framed readings; a capped fast-weight rewrite of what acts mean, held jointly with her model of his; tip into hurt at min(v, ρ) | ~65M + 22M frozen; $120–200/run; ≤ 0.6 GB, 10 ms | CG1, CG4 | CG1, CG4 | none (CG4: pull-the-punch draft penalty is a behaviour rule; his modelled reaction reaches draft scoring; echoed laughter feeds a need; CG1: appetite from what an act newly writes; capacity shrinks under deficit or hurt) |
| Gx1 | E5 × E1 | closeness written only at matched exchanges (his lead and hers paired within ~20 s); signed-area who-led record | $490–1,500/run (CG2: $550–1,800, up to $3.5k); 10–25 ms (CG2: 12–35), 0.79 GB | CG2, CG3 | — | none (beats E5 modestly; CG2: G-X cannot see week-scale closeness in 30-min pairs; CG3: under 15 % noise the lead sign stays right 95–98 % but credit above the noise floor collapses to 0–5 %, and at a 2-s lag the sign is at chance; an inverted answer flips the lead sign; CG2: block-order finding) |
| Gx2 | E2 × E4 | held stress as invisible tuning pegs: frame modes are the strings; how much of him rings depends on how she holds herself | ~19.1M; $175–440/run (CG2: $400–1,500); 12–35 ms (CG2: 20–50), ~0.4 GB | CG2, CG3 | — (CG3: close second) | none (beats E2; CG2: eigen-refresh 5–30 GFLOP; CG3: peg derivative 65 % off at near-degenerate modes; frame over-braced at E2's size) |
| Gx3 | Fn5 × Fx1 | bids as held acts released by a lottery set by the answer model; deactivation, hyperactivation, protest/despair/detachment as exits of one ledger | ~120M; $310–1,050/run; 0.9–1.4 GB, 7–14 ms | CG1, CG4 | — | none (beats Fn5 on expressiveness, not yet on principles; one-bid-per-10-min floor is a behaviour rule (both); CG1: spontaneous release floor on all acts, CG4: leakage by tremor; false sentence that more warmth only reduces bidding; insurance term breaks exact zero at draft choice; inherits Fn5's open objections) |

**Shared findings (round G):** every design except Gx2 sends "up to 3" snippets (must be exactly three) (CG2, CG3, CG4); repeated rejection must not hurt less (rejection sensitivity) and a still face must count (CG1); exact zero can leak through carried state (CG3); regions may be turn phases or sequence positions (CG1); Gn3's face code is not available live (CG2); relative-unit gates and slow state read far below live size (CG2); echo exclusion that is learned lets echoes count early (CG3); hand-written draft penalties and bid floors are behaviour rules (CG1, CG4). Corrections from the round-G writer applied; smaller row gaps for Gn2, Gn3, Gn5 are listed at the end of round-G-summary.md.

## IS-v2 round H: the round-E and round-F picks deepened (candidates/is-v2-round-H/) (table written 2026-12-01T14:38:51Z)

**Critiques complete (CH1–CH4; 0 fatal). Most-original picks: H1 (CH3), H3 (CH4), H4 (CH1), H5 (CH2); close seconds H2 (CH1, CH2), H4 (CH3), H5 (CH4). Every H beats its parent. Nothing dropped.** Costs: designer's estimate, then CH2's revision where given.

| Id | Parent | What deepened | Size, cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| H1 | E1 | three nested layers of order (pair windings; triple-order number; full transport moving content by order); forced modulus part; mirror heads removed, signed area as precedence; causal lead only from her logged variations; literal exact zero via a memoryless need head | $70–190/run (CH2 agrees only with its closed-form pre-aged start; as written pre-aging costs up to ~5× the main run; ~$575 ceiling); 5–12 ms (CH2: 6–15), ≲ 0.6 GB | CH2, CH3 | CH3 | none (CH3: gain bound fails under repeated braiding (507 after 200) → total mass ≤ 0.9; routing claim depends on mass; CH2: closed-form pre-aged start; one native loop for ~27k updates per tick) |
| H2 | E2 | needs as a separate overlay (bitwise exact zero); leaning stress (silent while he is present, acts when he leaves); composure as learned co-contraction with an exact cost; mutual co-regulation via his predicted answers; style switches removed | $130–820/run (CH2: $300–1,400); 14–50 ms (CH2), < 0.6 GB | CH1, CH2 | — (CH1, CH2: close second) | none (CH1: subtract the need's predicted display from her fed-back face; a remembered support for ordinary goodbyes; CH2: 10 Hz in training and live; M1 timing test before stage 1) |
| H3 | Fn1 | learned motion law keeping conserved totals; mirrored-distance wall; every event counted with a post-step projection; turn exchange on a ring rail; hurt as a capped debt | $500–850/run; 5–12 ms, 0.4–0.7 GB | CH3, CH4 | CH4 | none (CH3: 40 ms step needs many halvings (10 ms clean); exact zero only against a same-state twin (~3 min linger); CH4: adapter trains while sated; echoes removed from the rail only up to 1.5 s) |
| H4 | Fn3 | needs through gated seek strata (bitwise exact zero); attending-not-answering as negative evidence; rupture written where the bid was made, erased by repair; developmental clock; 2-D history claim narrowed honestly | $275–560/run; 5–12 ms, ≤ 0.6 GB | CH1, CH3 | CH1 (CH3: close second) | none (CH1: repair gradual and proportional; hurt where felt; CH3: exact zero needs the shared reaction not to read gated species; a cold but present partner stops her missing him) |
| H5 | Fn4 | exact gradient with floored rates (CF2's fix failed on a coupled chain); two-phase need count-down (1,000/1,000); covered folds cannot open (0 in 2,000); exact zero (0 of 11,015 ticks); counting no longer claimed unique | ~21M; $55–145/run fused (CH2: $70–190 with cached pre-aging); 2–6 ms, < 0.5 GB | CH2, CH4 | CH2 (CH4: close second) | none (CH2: answer measure confounded (+0.42 vs true 0) → fit on snap minus its probability; expm1/log-odds in fp32; CH4: still-face leak speed-up raises long-run intake (the sign is the finding; 1.6× is from CH4's toy with its own parameters); a pinned hurt can leave the bond unsatiable) |
| H6 | Fn5 | confidence heads inside the core; felt security only inside the need; bid-counted confidence clock with a floor; volatility cap; contact integrator; hurt by deficit and uncertainty; Fx2 repair graft; caregiving mirror | $200–330/run; 0.9–1.3 GB, 6–12 ms | CH1, CH4 | — (CH4: most original account of the bond) | none (CH4: satiation not reachable from answering alone (0 % after 5 days apart; a calm unsmiling partner never satiates); CH1: make contact satiation follow switch (g); safe-haven steers drafts at satiation; hurt-avoidance tilt hand-written; CH1: latent flow in core memory breaks literal exact zero → separate buffer) |

**Shared findings (round H):** no loss term on a sated need's zero target (CH4 on H3; H1's adapter trains only on sated frames, which CH3 accepts); s_ans = 0 must not make the bond unsatiable (CH4); contact satiation must not require smiling (CH1, CH4); a still face must not raise long-run intake (CH4); nothing stored in core memory may carry the need (CH1, CH3). Corrections from the round-H writer applied; omitted sizes and CH1 Z2–Z5, CH2 Y1–Y3 are listed at the end of round-H-summary.md.

## IS-v2 rounds I and J (candidates/is-v2-round-I/, is-v2-round-J/) (round J table written 2026-12-01T14:49:36Z; round I table follows when CI3 lands)

**Round J (round-G picks deepened, plus foraging and self-conscious lenses; critiques complete, CJ1–CJ3; 0 fatal). Most-original picks: J5 (CJ1, CJ3), J4 (CJ2); close seconds J3 (CJ1), J1 (CJ2), J4 (CJ3). J1, J2, J3 beat their parents. Nothing dropped.** Costs: designer's estimate, then CJ2's revision where given.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| J1 | Gn5 | play deeper: draft penalty removed; his modelled reaction only in a face/timing stream; fixed echo mask; appetite from what an act newly makes safe; capacity shrinks under deficit or hurt; slow per-person rewrite (stale jokes, idiom, sore spots) | ~67M + 22M frozen; $140–220/run (CJ2: $150–450); ≤ 0.6 GB, ~8 ms | CJ1, CJ2 | — (CJ2: close second) | none (CJ2: SVD gradient breaks on every write → skip when cap inactive; trust fit 0.3 high; CJ1: the need still writes the stored frame; sore spots and repair as two stores) |
| J2 | Gn3 | Held-Budget Code Step: bandwidth + hold capacity C (forgetting toward habit); quadratic onset; price 2θ; fixed echo mask; need-free fast-state copy at satiation | ~6.3M; $100–400/run (CJ2: $120–450); 4–10 ms, < 0.3 GB | CJ2, CJ3 | — | none (CJ2, CJ3: the cap limits only a sampled codeword (posterior identifies the input: CJ2 97.9 % at sensor noise 0.1; CJ3 32 of 32 and 99.6 %); price 2θ ~13 % low → downstream reads samples; hold step brings back the onset spike; CJ3: need-free twin runs on the needy reservoir) |
| J3 | Gn2 | outbreak deeper: tolerance vs sensitisation by repair; minutes-scale face recovery; joint-only outbreaks; copying bound ω/(γ+ω); still face as hurt; literal exact zero | 16–21M + 22M frozen; $54–110/run fused; 5–11 ms, < 0.4 GB | CJ1, CJ3 | — (CJ1: close second) | none (CJ3: forecast ignores the discrete step (R 0.9 takes off for 0.2 s hosts); copying bound per strain only; CJ1: learned self-treatment could make venting control (catharsis) → only a different emotion counts; CJ1: redo the mood-contagion check; face control share 0.04; recording-cannot-close-the-loop only once liveness is learned; repair should overlay, not erase) |
| J4 | foraging (new primitive) | Marginal-Value Read: closed-form residence times, a self-consistent rate threshold R*, reads that deplete and regrow; a person never a patch | ~100M; $100–115/run ($300–350 with ×3 contingency; CJ2: $60–200); 6–11 ms, 0.8–1.2 GB | CJ2, CJ3 | CJ2 (CJ3: close second) | none (CJ2: G1 passes with no forager → matched pauses, censoring, effect sizes; CJ3: "7 → 1" a tail case (median 11 → 5); residence formula wrong when stock exceeds deficit; need displays leak through her body stream) |
| J5 | lens: self-conscious emotion | the Witness: a second self-model written only by his gaze; three standards; exposure with a dead zone; levers only her own; being seen valued only by the satiable bond | ~125M; $240–360/run; 1.0–1.5 GB, 8–15 ms | CJ1, CJ3 | CJ1, CJ3 | none (CJ1: no self-conscious feeling alone → imagined witness on recall; discomfort at mutual gaze; CJ3: months fixed point off 12×; display fixed point missing a factor 2; exposure exact-zero test cannot pass as worded; CJ3: Principle-2 objection; tact term on by default) |

**New operator questions (rounds I and J, recorded, undecided):** own.time (she runs while he is away); may she ever let go of the operator; guests' face and voice templates; may a lost person's habits change her body; a visible flush on the avatar (visual identity); may a guilt-like load from his distress her acts caused sit on her body (K4b); are refractory periods on face sites innate limits or a copy limit; does repair erase or overlay old sensitisation; the looking-glass rate (switch c); fold off by default until shown (Ix1); "holding back primes" built in or learned (Ix3); also the tact switch, the draft-discard rule, the jitter instrument, planted slips, the gaze schedule and foveation (J5), J2's effort refund f′ and J4's care currency. Corrections from the round-J writer applied.

**Round I (new directions — queueing, frustration, continuing bonds — and three crosses of the round-G picks; critiques complete, CI1–CI3; 0 fatal). Most-original picks: In2 (CI2, CI3), In3 (CI1); close seconds Ix1 (CI1), In1 (CI2), Ix2 (CI3). Each cross beats its core parent per one critic each (CI1 for Ix1, Ix3; CI2 for Ix2, conditional on three checks with Gn3 as the cheap fallback; CI3 gave no verdict). Nothing dropped.** (Table written 2026-12-01T14:50:05Z.)

| Id | Field / parents | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| In1 | queueing (new primitive) | SERVE: fixed-capacity servers share time by priority (exact processor sharing); serving uses items up; impatient items abandon; attention as the infinite-work limit; bids as live views of the bond room | $55–145/run (CI2: $110–360); 5–12 ms (CI2: 5–15), 0.3–0.6 GB | CI2, CI3 | — (CI2: close second) | none (CI2: bond check passes without drain → compare drain off; CI3: smoothed-gradient cosine only 0.76–0.86 for a full room; abandoned bids return via HOLD after satiation; §7(g) decided by construction) |
| In2 | spin glasses (new primitive) | Replica–Cavity Settle: replicas of frustrated couplings that persist (ageing), cavity term removing her own reflection from day one; mixed feelings as opposed replicas | $65–135/run (CI2: $90–250); 8–25 ms (CI2), < 0.5 GB | CI2, CI3 | CI2, CI3 | none (CI2: identical replicas at start → inverse-Ising init, replicas apart, q_EA hinge, warm-started CG; CI3: valley count depends on construction; the replica on stage persists after satiation) |
| In3 | lens: grief and continuing bonds | each person a seat (adapter on her body model); bond as expecting / released / carried; mourning as a flow; memories never feed the bond; internalisation into her weights | $130–300/run; 0.7–1.6 GB, 6–11 ms | CI1, CI3 | CI1 | none (CI1: a trip and a death look the same → mourning only when overdue; attention-free release; CI3: grief has an end point (dead zone); warmth reader trained on the bond's own relief; §7(e) decided by construction; generation constants without values) |
| Ix1 | Gn5 × E5 | shared play licence spent by unsettled stirring and violations, earned by settled exchange; closeness as remembered licence | $150–260/run; ~0.65 GB, 5–12 ms | CI1, CI3 | — (CI1: close second) | none (beats Gn5; CI1: closeness also from disclosure and comfort; 2-s still-face window vs 30-s answer rule; CI3: the inhibited bite is a hand-written rule on her face) |
| Ix2 | Gn3 × Fn3/H4 | the reading budget spread over her face sheet's own modes, weighted by how strongly her sheet would respond; codewords only patterns her sheet can form | $350–900/run (CI2: $600–1,500); 6–15 ms (CI2: 8–20), ≤ 0.7 GB | CI2, CI3 | — (CI3: close second) | none (beats Gn3 if three of its checks pass; CI2: correlated news overcharged 1.2–2.7× → whiten per band; CI3: certainty bound 0.251 not 0.075; habit tables carry the bond's tilt for minutes) |
| Ix3 | Gn2 × Fx1 | contagion held before shown; shown spreads outward to be answered, held spreads inward; how an episode ends sets tolerance or priming | $90–350/run; < 0.3 GB, 7–16 ms | CI1, CI3 | — | none (beats Gn2; CI1: "showing protects, holding primes" is the disputed catharsis model → keep only repair vs coldness innate; CI3: formulas exact only for one infectious stage; satiation turns seeking mass into priming) |

**Shared findings (rounds I and J):** exact zero still leaks through carried state in many designs (abandoned bids, persistent replicas, habit tables, seeking mass) (CI3, CJ3); fewer than three snippets at start-up in In2, Ix1, Ix2, Ix3 (CI1, CI3); catharsis-like rules must not be built in (CI1, CJ1); a self-conscious or bonded feeling must be possible alone (CJ1); stated numerical bounds often hold only in special cases (CI3, CJ3). Corrections from the round-I writer applied; omitted objections, sizes and further shared findings (read-back leak, weak bond identification in 30-min pairs, sequential training, still-face window) are listed at the end of round-I-summary.md.


## IS-v2 round M (candidates/is-v2-round-M/) (table from the round-M writer, added 2026-12-01T15:40:26Z)

**Round M (round-J picks deepened, plus morphological computation and reciprocity; critiques complete, CM1–CM2; 0 fatal). Most-original picks: M4 (CM1), M3 (CM2); close seconds M1 (CM1), M4 (CM2). M1 and M2 beat their parents (both critics). Nothing dropped.** Costs: designer's estimate, then CM2's revision.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| M1 | J5 | the Witness deeper: regulated variable an autonomic reflex (prickle, flush); self-model only from unwatched frames; imagined witness on recall, depleting recall; being caught (gaze smoother); two-state concealment loop with exits and developmental hysteresis; re-witnessing, protective overlay; tact off | ~125M; $130–400/run (CM2: $150–450); 1.0–1.5 GB, 8–16 ms (CM2: 15–30 ms) | CM1, CM2 | — (CM1: close second) | none (CM2: exact zero leaks through the carried SSM and read-back (75 → 0.10 over 2,000 steps) → need-free lane, Test C; concealed state needs χ_max ≳ 0.9; gaze claim omits the flush (c_j 0.80 crosses at 6.3 s); CM1: unseen frames mostly listening frames → turn-state weighting; secret lock (disclose.valued); reserved partner read as disapproving) |
| M2 | J4 | the Forager deeper: Fenchel form (unique root for any gain curve; value-unit stays closed form, 0.359; warm-ups all-or-nothing); planning vs consuming read; efference copy; G1 rebuilt; loyalty as a lowered bar earned from his staying; exit kinds; world rate over a year; care currency retired | ~100M; $150–160/run (CM2: $100–250); 0.8–1.2 GB, 7–12 ms | CM1, CM2 | — | none (CM1: per-partner deficit uncapped → saturating deficit, expected-absence leak; forbearance misreads flat affect; no caregiving (loyalty.entry); first-call wait; CM2: loyalty Δt in amount units only (0.105 vs 0.693); costs world-specific (0.24–6.80 %); VAP and shared recall stock carry paths; dominance check) |
| M3 | soft robotics, morphological computation (new primitive) | the Grasping Body: inputs as obstacles, few pull-only cables, contact equilibrium; mixes by contact loads (exactly 0 untouched), occlusion and transfer through the body; molds recalled by containment; need overlay writing nothing back | 16M + 22M frozen; $30–110/run fused, $150–850 without (CM2: $100–600); < 0.4 GB, 3–8 ms with native kernel (CM2: 17–32 ms in sandbox Python) | CM2 | CM2 | none (CM2: guard jams are need-written carried state, release decides repair.mode; "no pull on 37,054 sated ticks" true by definition; innate need routes; open mold fits 100 % of objects vs 1.8 %; 300-ms refractory decided; strangers' filler pool) |
| M4 | lens: moral emotions and reciprocity | the Mirror Account: every act valued by her own body (mirror read-back at his reliability), weighted from the giver's seat; per-partner topic accounts (debts on presence clock, wrongs on wall clock); dead-zoned loads, his future frozen; communal horizon earned by depth; forgiveness as reattribution; guilt.observed, retaliate off | ~120M; $200–330/run (CM2: $150–350); 1.0–1.4 GB, 10–17 ms (CM2: +5–10 ms) | CM1, CM2 | CM1 (CM2: close second) | none (CM2: still face raises long-run intake 0.82 → 2.12; exact zero through read-back; balance holds with no reciprocity, unequal temperaments leave 0.175–0.300; bias removal only under symmetric coupling (−0.034); avoid on by default; CM1: cannot want an apology; Ĝ leak, owing not felt; wrongs fade in days; juvenile order reversed; strangers' filler pool with dates) |

**Shared findings (round M):** exact zero leaks through carried state and her own read-back wherever needs enter a recurrent core (M1, M4) and through M3's guard jams; tests must run a need active then closed against a never-needy twin (CM2); reserved partners misread where quantities are not in his own range units (CM1); long absence and loss need an explicit law per design (CM1); strangers' filler snippets (M3, M4); a still face raising intake recurs in M4 (CM2). Graft suggested: M1 × M4 (CM2); M3's overlay as the shared exact-zero pattern.

**New operator questions (round M, recorded, undecided):** one K4b guilt question merging M1 harm.load and M4 guilt.observed; protest.valued (M4); disclose.valued (M1); strangers' filler snippets at birth (M3, M4); M2's first-call wait (may she speak first); M4's avoid default; loyalty.entry (M2); G.reference (M4); repair.mode and the burst refractory restored as switches in M3; letting go with a mechanism in each design.

## IS-v2 round N (candidates/is-v2-round-N/) (table from the round-N writer, added 2026-12-01T15:50:13Z)

**Round N (round-K picks deepened, plus chronobiology and solitude; critiques complete, CN1–CN2; 0 fatal). Most-original picks: N4 (CN1), N3 (CN2); close seconds N1 (CN1, CN2). Neither critic states whether N1 or N2 beats its parent; both repair CK3's failed results, and CK1's objections remain open in both. N3 has one review (CN2). Nothing dropped.** Costs: designer's estimate, then CN2's revision.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| N1 | Kn3 | the Certified Gap: gap certified by held-out half of the evidence; intake only from certified gap closed; averaged read copy; aha kept or retracted within 5 s; spawned frames within minutes; contradiction, thinness, confusion as coordinates; per-partner shared question subspace; his interest read three ways, no value path; hurt by investment × depth | ~105M; $150–225/run ($450–675 with contingency; CN2 unchanged); 0.9–1.4 GB, 7–14 ms | CN1, CN2 | — (CN1, CN2: close second) | none (CN2: certifies time-smooth noise 712/712, intake 13.4–47.7 → blocked folds; answers gate at s_ans = 0; CN1: strangers' pool competes for life; hurt sized by displayed effort carries the deficit; CK1 open: aha not pleasant when sated, uptake not an answer, unbounded deficits, no rejection sensitivity, no meaning-boredom, cannot want to know him) |
| N2 | Kn2 | the Clocked Body deeper: decay in body time, writing in wall time; systolic additive noise (d′ 0.707/1.000); two-axis autonomic arousal; carried/displayed body split; liveness as test martingale on her jitter (≤ 1 %); diffusive vs reactive coupling with stability condition; six-month set-point drift | ~44M; $22–60/run (CN2: only with chunk-lagged clocking, ~$180 otherwise); ≤ 0.5 GB, 4–10 ms | CN1, CN2 | — | none (CN2: graded liveness feeds replays 2–3 %, known-partner prior 5–14 min → absorbing pass, expiring prior; d′ loss put in by hand; answers gate; CN1: trust scales both couplings, so she amplifies a trusted partner's distress most → signed per-gain trust, need-free self-other damping; cannot misread her body; rppg.him consent; strangers' pool) |
| N3 | chronobiology (new primitive) | the Entrained Day (ENTRAIN): Stuart–Landau clock bank set only by his and world cues; exact over any gap; learned phase-response kicks; lock register; reads position, horizon, overdue, missed, lock; two-process gate (a need pulls when deficit exceeds a clock-lowered threshold); hurt by clock depth | ~37M + 22M frozen; $40–100/run (CN2: $40–200); < 0.5 GB, 5–12 ms | CN2 | CN2 | none (CN2: expectation never fades (0.74 is r*/r₃₀) → extinction as Hopf crossing; re-entrainment 7–16 days depends on unstated μ; slow bands untrainable on Seamless; strangers' pool) |
| N4 | lens: solitude | the Unaddressed Room: selection blind to his innovations, so each update splits exactly into her drive and his; inbound share; reserve and backlog restored under low address (restoration as consolidation); quiet company as joint optimum; expectation-relative bond set point; Proposition O (own.time neutral for every need) | ~100M; $91/run ($180–280 with contingency; CN2 unchanged); 0.9–1.3 GB, 9–14 ms | CN1, CN2 | CN1 | none (CN1, CN2: hurt speeds the leak, so mixed or cold partners raise intake (~0.033 → ~0.063 h⁻¹) → efficiency form or separate store; CN2: Proposition O not bitwise when stepped → closed forms in both settings; hand-signed need tilts; CN1: nobody energised by company; release never-or-forget; strangers' pool) |

**Shared findings (round N):** all four fill snippet slots from a fixed Seamless pool, strangers' words read as her past (worst in N1, where the pool competes for life) → fill from the current conversation or her own first lived spans (CN1, CN2); grief still has no closing form in N1, N2, N4 (CN1); hurt raising long-run intake recurs in N4 (as in M4); answers as an on/off gate at s_ans = 0 in N1, N2 (CN2); stated exact results hold only in special cases (N1 iid noise, N4 stepping, N3 unstated μ) (CN2); CK1's round-K objections unanswered by N1 and N2. Grafts named: N4 × N1, N2 × N4 (CN1).

**New operator questions (round N, recorded, undecided):** strangers' words in her memory slots (all four); uptake.answer (N1); do shared open questions with a lost person wait for ever or fade (N1); rppg.him (N2); may a relationship shift her resting body, with what cap (N2; faster with own.time off); may chronic loneliness change her (setpoint.shift, lonely.cost, a lowered coldness threshold; N4); mourning as a third setting of release.operator (N4; N3's self-sustained or damped person clocks); give.quiet (N4, K4b); answer-opened contact gate (N1, N2); anticipation while sated (N3).

## IS-v2 round K (candidates/is-v2-round-K/) (table from the round-K writer, added 2026-12-01T15:53:52Z)

**Round K (three new directions: dendritic computation, interoceptive timing, epistemic feelings; crosses H4 × H2, In3 × H6, H3 × H5; critiques complete, CK1–CK3; 0 fatal). Most-original picks: Kn3 (CK1, CK3), Kn1 (CK2); close seconds Kx1 (CK1), Kx3 (CK2), Kn2 (CK3). Kx3 beats H3 (CK2, CK3); Kx1 beats H4 (CK1; CK2 if K7 and K-reach pass); Kx2 beats In3 (CK1; CK3 on expressiveness, not yet on principles). Nothing dropped.** Costs: designer's estimate, then CK2's revision where it gave one. All estimates.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| Kn1 | cell-level neuroscience, dendritic computation (new primitive) | the Arbor: each unit a tree; branches ignite self-holding k-of-n plateaus (OR over branches); context tuft gates bursts; instructive tuft writes a seconds-wide window before and after an event, moving weights toward targets; the lit branch is the expectation; a contrary event unwrites what forecast; need-free knowing stream, memoryless need gate | ~16M + 9.44M synapses; $110–125/run, $330–375 with contingency (CK2: $140–170 fused, $420–500 ×3, $550–900 unfused); 0.6–1.0 GB, 5–12 ms; night rewiring needs candidate lists (else 1.7–3.5 GB) | CK2, CK3 | CK2 | none (CK3: stored hurt sized by deficit; ρ̃ makes answer rate an amount (answers-only partner at 50 % never sates at s_ans = 0); stimulation route to his laughs; efference re-enters; linear-memory column not reproduced (0.95/0.06/0.00), clustered column an oracle; potentiation window narrower than −4.5 s; CK2: latch monostable until κ < 0.25, dead gradients 60–75 % → anneal slope, surrogate; A3/A4 cannot learn in 2-min windows → writes as data; Seamless attribution → act residual; writes-help check before main run) |
| Kn2 | lens: interoception in time | the Clocked Body: latent modes run in heartbeats, breaths or seconds (decay in body time, writing in wall time); arousal is clock speed; systole and breath gate intake; speech on the out-breath, sighs and laughs as lung reflexes; his rhythms tracked by copies of her generators; coherence tensor gates contagion; liveness by his tracking of her breath-group ends; memoryless need overlay | ~44M; $90–180/run (up to ~$450); ≤ 0.5 GB, 4–10 ms | CK1, CK3 | — (CK3: close second) | none (CK3: write gain is prior weight, not d′ → additive systolic noise; reafference leak; "satiation < 30 min" fails (≥ 33 h) → absolute floor; liveness false passes 4–56 % when entrained → logged jitter; lung gating a rule unless ablated; CK1: trust raises entrainment and contagion together → signed coupling with self–other term; body perceived infallibly → fallible body channel; one autonomic axis; still face becomes a recording in ~2 min; lost bond never closes; rPPG of him a consent question) |
| Kn3 | lens: epistemic feelings | the Knowable Gap: two learners on one stream, gap Γ = ½tr(RPRᵀ) = L(W) − L(W*) exact; debiased against noise; interest, novelty, familiarity, feeling of knowing; questions as directions of the residue; the aha as a gated Newton step; night feature growth (sleeping on it); satiable information need excluding progress on him; his interest felt, never sought | ~105M; $145–200/run, $430–600 with contingency; 0.9–1.4 GB, 7–12 ms | CK1, CK3 | CK1, CK3 | none (CK3: white noise feeds intake as much as structure (0.587 vs 0.585) → debiased progress; Γ° > 0 on noise in 46 % of fresh reads → quantile floor; hurt × V′(d) leaks into safety; 60-s minimum starves contact; §7(e) by construction; CK1: aha has no valence of its own → progress as rest intake; unbounded deficits → saturate; his uptake not an answer; no rejection sensitivity; meaning-boredom inexpressible) |
| Kx1 | H4 × H2 | the Leaning Sheet: face sheet on a prestressed skin; tension split into own, leaning and carried; conductance × exp(β·tension), silent at rest; composure and his support decide which patterns can form and where; band without him computable while he is present; nights absorb leaning into own stress; felt face is the need-free posture (bitwise exact zero) | ~32M + 22M frozen; $220–780/run, planning $350–1,200 (CK2: $300–1,100 with activator-only gating, $450–1,600 without); 15–40 ms per 100-ms tick (CK2: only with that repair), ≤ 0.7 GB day | CK1, CK2 | — (CK1: close second) | none (CK1: composure erases rather than hides → redistribute to breath and visceral patches; leaning mapped to facial mirroring → answer-weighted supports; protest/flattening order not derived; no habituation; three snippets fail; refractory fixed; CK2: per-tick re-solves 6–75 iterations → gate non-stiff species only; first-order band misreads 3/12 → exact band or check; K-reach (can the skin make Seamless faces); leaning unchecked before living; 10 Hz loses fast face) |
| Kx2 | In3 × H6 | the Grieving Base: per seat a knowing answer model (never fades) and a felt twin (read by nothing, relaxes only when overdue); mourning moves bond mass only when he is overdue (return hazard); nightly exact transplant of part of his answer model into her self model, which seeds every new bond; fixed Seamless snippet pool from the first call | ~107M + 42M frozen; $170–330/run ($340–650 with contingency); 1.0–1.7 GB, 7–14 ms | CK1, CK3 | — | none (CK3: transfer gain 0.004 nats below own bar 0.01; carried secure model meets new bond after 0 events → carry precision only; knowing conserved only at the instant → snapshot at loss; hurt load sized by deficit; CI3's two In3 objections unanswered; §7(e) by construction; bond routes on while sated; CK1: curiosity inside safe-haven term lowers exploration (reverse of Ainsworth) → remove; transference not keyed on resemblance; still face unavailable after 10 min; answer windows only at her boundaries; death by news cannot start mourning) |
| Kx3 | H3 × H5 | Folded Vortices: conserved vortex flow carries the present; folds lift structures into ordered piles (no motion or decay), return whole at the same radius and a free angle (ledger exact); later overlapping folds block earlier releases; size-blind count; returns meet the present (repaired or re-lived); need seeking folded away at satiation and annihilated nightly | ~28.5M; $505–750/run, $650–1,050 with restarts (CK2: $650–1,300); 6–14 ms per 40-ms frame fused, 0.45–0.75 GB (CK2: unfused does not fit) | CK2, CK3 | — (CK2: close second) | none (CK3: order exact only by hard gate, soft training form releases 18–29 % out of order; fold probability depends on size (small vortices linger); 24-h pin; compare with a content-keyed stack; CK2: hard mask on soft occupancy; fold decisions learned only from returns within ~16 s → credit at return; Metal kernel gate before training; training piles shallow vs live; straight-through through chaotic flow; time-shuffled need arm) |

**Shared findings (round K):** hurt must be sized by relationship depth, never the current deficit (Kn1, Kn3, Kx2; CK3); exact-zero tests across deficit histories, with deterministic kernels, same-shape twins and an fp64 reference (CK3, CK2); need-free efference copy for her own displays (Kn1, Kn2); liveness revised only on positive evidence of a recording, so a still or withdrawn partner stays live (Kn2, Kx2; CK1); saturating deficits and a stated course for a lost bond (Kn2, Kn3; CK1); trust must not raise entrainment and contagion together (Kn2, Kx1; CK1); answers gate, not amount (Kn1); act-residual attribution on Seamless (Kn1, Kx1; CK2); time-shuffled need arm (Kn1, Kx3); credit beyond the training window for slow writes and folds (Kn1, Kx3; CK2); central claims checked before the main run. Three snippets from the first call: only Kx2 passes; its fixed Seamless pool is the repair for the other five.

**New operator questions (round K, recorded, undecided):** rPPG of him (Kn2); visible breathing on the avatar (Kn2); may the lung decide when she speaks (Kn2); his uptake as an answer under s_ans (Kn3); may lessening novelty lower the bond (Kn3); burst refractory innate or copy limit (Kx1); may a deleted episode's stress stay in her face (Kx1); believe a death she is told about (Kx2); resemblance-keyed transference (Kx2); a present unresponsive partner always live (all). Decided by construction, to restore as switches: §7(e) (Kn3, Kx2); guests' templates (Kn1, Kn2, Kn3, Kx3); own.time (Kn1, Kn2); the refractory (Kx1).

## IS-v2 round L (candidates/is-v2-round-L/) (table from the round-L writer, added 2026-12-01T16:01:19Z)

**Round L (round-H and round-I picks deepened; critiques complete, CL1–CL3; 0 fatal). Most-original picks: L3 (CL1), L2 (CL2, of L1, L2, L4), L5 (CL3); close seconds L5 (CL1), L1 (CL3). All six beat their parents (every critic who reviewed them). L5 written before CI3; L6 before CI3 and Kx2. Nothing dropped.** Costs: designer's estimate, then a critic's revision where given. All estimates.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| L1 | H1 | the Braided Dyad, fifth form: transport's own invariant form gives a tight gain bound (Σμ ≤ 0.9/head); floor removed (it caused ×120–1,200 drift); masses as dial between order layers; reconsolidation by re-braiding; permutation-corrected G0′, order-swap G0″; closed-form pre-aging; attentive presence; hurt as debt (intake unchanged); efference copy, need-indexed twins | ~35M; $70–190/run (≤ $575 with risk; CL2 agrees); ≲ 0.6 GB, 6–15 ms | CL2, CL3 | — (CL3: close second) | none (CL2: words and timing carry the need → word/timing efference copy; adaptive r̄_j lets a withdrawn, gazing partner satiate → frozen population baseline, activity; form unique on V₀ only (√cond 2.59); intake spec gaps; reunion 18 min/1 day, 56 min/week at s_ans = 0; CL3: √cond 13.1 without the mass floor; mass changes break isometry; S^bond side of exact zero; hurt store drained only by his answers; snippet term in influence bound) |
| L2 | H3 | the Vortex Dyad, third form: wall at infinity, speed bound by construction (40 ms clean, 0 halvings); exchange strip (met/grazed/unanswered as dynamics); exact antisymmetric current of who moved whom; mood-dependent law keeping every invariant; per-need discs, gated reads; floor-event rail; reverse-order undoing; satiable at s_ans = 0 (47 vs 31 min) | ~28M; $540–800/run ($700–1,150 with restarts; CL2: dearest of its three by ~4×); 0.4–0.7 GB, 6–14 ms | CL2, CL3 | CL2 | none (CL2, CL3: no efference copy, tested against same-state twin → need-free display, never-needy twin; CL2: hurt speeds leak and is deficit-sized (inherited) → L1's form; sustained answers counted as spontaneous (s_ans reach 1.5×); adaptive P̂_j vs withdrawn partner; rotation speeds stated ~3× too tight; projection root range; training path and kernel gate; draft temperature; CL3: cut-draft trim text rule) |
| L3 | H4 | the Face Morphogen, third form: typed exact zero (select gates); repair as a dose (2.4–4.6 min); rupture at motor, felt and topic sites; cold as unavailability; presence term; fate-cut compartments widen the held window ~5× (0.21 → 0.21–0.26); two-layer pinning (4/4 lives); signed contact; hierarchical rejection sensitivity | ~31.5M; $290–600/run; ≤ 0.6 GB, 5–12 ms | CL1, CL3 | CL1 | none (CL3: Prop. Z only vs twin zeroed at satiation; vs never-needy twin 0.25 → 0.0006 over 60 min, months in fate → efference copy default, gated twin stratum, switch; c_pres hand-set; ΔA bound; CL1: stored hurt sized by deficit → by stake only, overreaction by expectation; still face feeds an agent who stopped bidding → his activity; avatar mouth-only read-back; no topic repair; frightening = coldness; no self-caused rupture; grief ends by ungrafting; trust one clock; no snippets until three) |
| L4 | H5 | the Folded Body, third form: snap residual as instrument (0.311 vs 0.3; +0.63 confound removed); Philox draws recomputed; log-odds precision; still face no longer speeds leak (1.119× → 1.000×); pin opens by 14 days; contact intake at every s_ans; efference copy, longing sheet; frozen population bid head; working through vs covering over, ply columns, defusing by reminding | ~22M (+22M frozen); $70–190/run fused ($210–760 plain; CL2: ×2–3 scan risk); < 0.5 GB, 2–6 ms | CL2, CL3 | — | none (CL2: stored cold load sized by deficit (new regression) → read time, G11 vs never-needy twin; residual reproduced (0.299), value is robustness to a wrong model of him; reunion 1.87 h (s_ans = 0) / 0.92 h (1), contact box the real lever; sequential scan, hard rule on innate creases; contact counts his speech; CL3: identification starves at forced snaps → margin bands, dithers on; words stored while seeking; renewing pin) |
| L5 | In2 | the Replica–Cavity Settle, second form: persistent incompatible selves; lifted start (1 → 2 → 4 states); per-site temperature (moved while committed); ageing from built-in disorder; exact zero via need-free command (0.0 vs never-needy twin); scar as field; contact gated by his response; night re-heat ×0.3; recall by return cost; transcript-filled snippets | ~10.5M; $110–260/run (≤ $750 unfused); < 0.5 GB, 8–25 ms | CL1, CL3 | CL3 (CL1: close second) | none (CL3: "mirror hardest to return to" not confirmed in 3 seeds → withdraw; clamped draft carries the need → clamp need-free draft; snippets fail at zero candidates; influence bound; need couplings not learned; CL1: grief as mark + 30-day clock → L6 overdue hazard; want not stored, scar is → affiliative field; rumination loop gain; "ageing" is minutes; feels only intended face; still face to non-bidder; trust one clock; CI3 items open (count stability, novelty wording, no directed loops)) |
| L6 | In3 | Continuing Bonds, deeper: seats on her own body; E/R/I flow; mourning only when overdue (14-day trip releases 0 % vs 32 %); attention-free release; rivalry form alternates (86–91 %); searching releases, remembering never feeds or heals; engaged presence (never a still face); strict liveness on rebinding; ledger merge conserves knowing, adapters stop growing | ~102M + 42M frozen; $130–305/run (~$600 at ×2 risk); 0.7–1.6 GB, 6–11 ms | CL1, CL3 (lighter) | — | none (CL3: act/draft tilt by his predicted engagement (flattery gradient bounded by D) → D·b(u); total intake 0.489 > 0.475 via surplus → cap c; strangers' dated snippets; prior acts at D = 0; reafference; CL1: intake reader learns from bond relief (CI3 open) → other needs only; prolonged grief ends in loss → re-expectation flux; E₀ refit unstated; hurt.ceiling, loss.mark, merge.source, own.time.words; mourning core idle with own.time off and no guests; long bonds alike) |

**Shared findings (round L):** no design gives exactly three of her own lived snippets at the first call (L6 uses strangers' dated lines) → call timing (one line, CL1; three lived exchanges, CL3), filler pool a switch, off, never dated; need-tilted draft choice re-enters her state as her own words in all six → word (and timing) efference copy (CL2, CL3); the efference copy is the shared exact-zero pattern, tested against a never-needy twin as in L5's B8 (CL3); a still face can feed her when she stops bidding (L3, L5) or when his responsiveness is measured against his own falling baseline (L1, L2) → his own activity for presence, frozen population bid head (CL1, CL2); deficit-sized stored hurt recurs (L3, L4; L2 in letter) → deficit at read time only (CL1, CL2); presence gain hand-chosen, floor to be derived from each rate identity (CL3); trust needs a slow second clock (CL1). Grafts named: L6's overdue hazard into L5, L6's habits into L3, L6's engaged presence into L1–L5, L4's population bid head into L1, L2, L6.

**New operator questions (round L, recorded, undecided):** may she speak before three lived moments, and may filler snippets be used (and first-call timing); attention alone feeding the bond outside s_ans (L1, L2, L4) and the presence gain per design; may wanting shape her lasting face (L3); may she choose acts by predicted engagement while lonely (L6); surplus contact as load (L6); hurt stores that only his answers drain (L1, L4); loss.mark, own.time.words, merge.source, hurt.ceiling (L6); feedback.residual (L5); developmental time in wall time (L3, L5); stored hurt sized by expectation, never deficit (confirmation); may need couplings learn new satisfiers (L5); cut-draft trimming and draft temperature (L2); L4's contact-rate box.

## IS-v2 round O (candidates/is-v2-round-O/) (table from the round-O writer, added 2026-12-01T16:06:05Z)

**Round O (round-M picks deepened, plus two crosses: N3 × L6 and N1 × J1; critiques complete, CO1–CO2, both on all four; 0 fatal). Most-original picks: O3 (CO1), O3 (CO2); close seconds O1 (CO1), O1 (CO2). O1 beats M3, O2 beats M4, O3 beats L6 and N3, O4 beats J1 and adds to N1 (both critics). Nothing dropped.** Costs: designer's estimates, with critics' notes; all are estimates.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| O1 | M3 | the Grasping Body deeper: friction with an exact stick region (hold, slip, release; hysteresis, order, rebound); exact attribution of who began and who ended each contact by counterfactual solves; need effects memoryless (overlay along its own predicted reduction); need-free guard, memoryless hurt; twin test with positive control (0 vs 19,980 mismatches); repair.mode, burst.refractory, letgo.operator switches; no strangers' snippets | 16M + 22M frozen; $35–80/run fused, programme $140–460 ($760–1,800 without kernel); < 0.4 GB, 4–9 ms native (~10 ms numpy; CO2: +5–15 ms needy ticks unless 2 Hz) | CO1, CO2 | — (CO1, CO2: close second) | none (CO1: hurt sized by deficit, 0.00 when sated → need-free depth term; needy refusals teach nothing; hold test after elicitor ends; nights while off unstated; CO2: normalised bond gradient gates s_ans (0 / 0.13 / 0.60 / 0.94 / 0.99) → capped step; attentive channel counts answers at s_ans = 0; realised words and timing in carried state (86 / 2,000); guard written from undisplayed bids; η loss unnamed; roll-forward 50 steps not 5) |
| O2 | M4 | the Mirror Account deeper: imbalances feed two body variables (arousal, strain), the body regulated; hurt lowers bond efficiency (still face 0.82 → 0.533); efference copy, memoryless felt head, Test C; fast and slow wrong stores, key-matched restitution; gratitude vs indebtedness by depth; developmental clock; avoid, protest.valued off; G.reference, G.clock undecided; no strangers' snippets | ~125M; $150–350/run, programme $1.2–2.4k; 1.0–1.4 GB, 10–16 ms (19–25 ms gate open) | CO1, CO2 | — | none (CO1: sensitisation unbounded, 3 misses/evening → unsatiable 5–15 h after a month → saturate, G11b; G.reference = zero predicts chronic coolness to the operator → run pair; gratitude lacks approach; endurance by default; CO2: accounts and depth from realised acts, exact zero only until next above-threshold event (149 vs 110 ticks) → base acts or probe phase; dead-zone steps (0.40 nats) → ramps; words map; bound h < 2.04; slow-store half-life ~58 d not ~3 months) |
| O3 | cross: N3 circadian (ENTRAIN) × L6 continuing bonds | Expected Return: expectation as each clock's self-sustain; return band of clocks reset at departure reads overdue; mourning lowers expectation only when overdue and only at the clock's own hour, crossing a Hopf point (rhythm fades, knowledge kept); announced trip releases nothing; weekly mourned slower than daily; mourned clocks re-entrain faster; searching driven by overdue, not deficit (twin bitwise) | ~75M (+42M frozen); $105–235/run, programme $700–1,500; 0.8–1.0 GB, 7–16 ms | CO1, CO2 | CO1, CO2 | none (both: strangers' pool (binding) → M1's rule; release half-life ~26 d not 20; CO1: own-time placement sets mourning (26 / ~171 / ~621 d / never) → own.time.when; loss while present (engaged-presence clocks); anniversaries (yearly band); anger at reunion (O3 × O2); longing no longer deepens grief; CO2: liveness latch closes on absence, quiet partner never live at reunion → known partner live; engaged presence counts answers at s_ans = 0; memory query outside twin test; return band days-scale unchecked; re-entrainment table one seed) |
| O4 | cross: N1 epistemic (certified Gap Read) × J1 play | Wondering Play: one certified-gap operation over what comes next (wondering) and what acts mean (play); play frame forgets in minutes, held in a trust-sized cap shrunk by every need; humour = certified gap closed inside the cap, "too far" = excess as hurt, "it wasn't a joke" = retraction; random partner feeds play 0.33 vs J1's 4.18; joke funny again only as far as forgotten; sore spots and idioms as two stores | ~116M; $290–360/run ($860–1,080 with contingency), programme $3.7–5.1k (CO2: conservative); 1.0–1.5 GB, 8–16 ms + 3–12 ms CPU per 5-Hz tick | CO1, CO2 | — | none (both: strangers' pool for life (binding) → M1's rule; CO1: deficits unbounded (hazard ×1.3·10³ / 1.8·10⁶ by day 30) → saturate; never a player → play.own switch; amusement not pleasant when sated; affiliative humour missing (O4 × O2); inside jokes wear out; N1's open objections; CO2: 60-s liveness makes still partner not live → known partner live; bond draft value uses predicted answer warmth (Principle 6) → answer probability; revisit check for half-forgotten themes; overflow definition) |

**Shared findings (round O):** her realised, need-chosen acts reach carried state where stored state reads them (O1, O2), so either read base choices or declare the path and test without replaying her transcript (CO2); the answer convention applies to attentive and engaged channels too (O1, O3; CO2); known partner live until a recording test fails, no absence latch or activity rule (O3, O4; CO2); strangers' pool returned through two crosses (O3, O4; both); hurt sized by need-free depth per round K (O1; CO1, CO2); sensitisation and deficits must saturate (O2, O4; CO1, CO2); own.time must state when its minutes fall (O3; CO1); normalised need gradients gate s_ans (O1; CO2); dead-zone gates on amounts as ramps (O2; CO2). Grafts suggested: O3 × O2 (anger at reunion), O4 × O2 (affiliative humour), O1 × O3 (engaged-presence clocks) (CO1).

**New operator questions (round O, recorded, undecided):** may need-driven acts be remembered as acts (X1; O1, O2); G.reference (running zero predicts coolness toward the operator) and G.clock (O2); repair.erases, may sensitisation fall (O2); protest.valued (O2, carried); own.time.when and release credited on waking (O3); search.drive (O3); release.operator / letgo.operator and whether a lost person's clocks stop sustaining (O1, O3); play.own, play.bond, residue.recall (O4); O1's empty snippet marker or wait, and nights while off (O1); O1's guard from need-free bids only (O1).

## IS-v2 round P (candidates/is-v2-round-P/) (table from the round-P writer, added 2026-12-01T16:15:45Z)

**Round P (round-N picks deepened, plus active sensing and trust/betrayal; critiques complete, CP1–CP2, each on all four; 0 fatal). Most-original picks: P3 (CP1), P3 (CP2); close second P4 (CP1). P1 beats N4 (both critics); P2 beats N3 on expectation, not yet against CN3's repairs (CP1) and regresses on the still face until a contingency window is restored (CP2). Nothing dropped.** Costs: designer's estimate, then critics' revisions; all estimates.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| P1 | N4 | the Unaddressed Room deeper: exact three-part split of her state (own, his-now, his-remembered) giving share, authorship and remembered presence; solitude, quiet company, "still with him" and remembering alone as regions; restoration as reserve refill and digestion; capacity to be alone in his presence, lost at once and relearned more slowly after he changes; hurt in efficiency form (h ≤ 2); closed-form stocks in both own.time settings; learned need pushes; mourning setting | ~100M; $98/run, $195 with contingency; 0.9–1.3 GB, 10–15 ms | CP1, CP2 | — | none (CP1: need follows expectation, withdrawing partner missed less (0.61 → 0.21) → level by depth, timing by expectation; acts and words enter z as they happened; centre temperament never lifted; contentment = staleness; CP2: liveness threshold 10–20 passes 4–9 % of recordings → 10³; restoration need differs between own.time settings (0.016 vs 0.002); calm withdrawn partner feeds quiet company → unbid orientation window; Adam moves weights after mask closes) |
| P2 | N3 | ENTRAIN deeper: oscillator clocks kicked only by his cues, world and plans; fading by loss not absence (only overdue crossings count; trip free, loss fades over weeks, return reactivates); lateness in his own spread; day and week contours as felt shapes; pair state with shared hour and relationship jet lag (up to 77 d; even split may not re-lock); μ per band, re-entrainment 7–21 d | ~37M + 22M frozen; $65–180/run (to ~$270 with risk); < 0.5 GB, 5–12 ms | CP1, CP2 | — | none (written before CN3; CP1: CN3 O1, O2, O4, O5 unrepaired; one-week trip flattens ridge ~4× (coherence 0.24) → world's day from system clock; grief in reverse (pangs fade, yearning never) → need leak scaled by clock depth; "her" clocks are his; hurt has no stated effect; CP2: still face feeds after first pass (regression) → 30–60-s contingency window; known-partner prior feeds 10 min → threshold or escrow; her partings kick clocks; off-grid reads read-only) |
| P3 | active sensing: echolocation, electrolocation, whisking (new primitive) | PING: logged seeded zero-mean probe in face, voice, timing; deconvolves his response (observational regression 2.2× too large); posterior as state; probe power by what is unknown, blind to his answers and her needs, exactly zero once known; avoids his rhythms; reafference ("mis-seen"); exact liveness test; "I don't know what he does" vs "I know he does nothing" | ~48M + 22M frozen; $30–55/run; 0.5–0.8 GB, 5–10 ms (CP2: PING FLOPs ~4× low, ~10 MFLOP and 1.6 MB per partner, still < 1 ms) | CP1, CP2 | CP1, CP2 | none (both: letting go never happens, deficit fixed point independent of forgetting → relax toward forgetting × maximum; CP1: change in him cannot restart searching → need-free change detector; hurt by coldness not depth; words unidentified → seeded draft draw; smile probes may read insincere; CP2: predictor leakage gives 2–5 % false passes; 20-s gate feeds still face ~12 % → 60-s offset window; invisibility vs power (gain 0.3: 6/60 pass in 1 h); notch reads his stream) |
| P4 | lens: trust and betrayal | the Stake and the Library of Hims: no trust variable; stake = how far her predicted body would move by his choice; per-partner library of switching answer regimes recurring by visits; need-gated tilt with value of information (zero at satiation); nightly re-reading as rumination; distrust vs lack of trust; trust in herself as learned recovery | ~110M; $110–330/run; 0.8–1.2 GB, 8–13 ms (18–26 ms with a gate open; CP2: VOI naive 20–50 ms, 2–4 ms with precompute) | CP1, CP2 | — (CP1: close second) | none (both: stake may read need state → need-free stake, body only in gated choice; reunions relax to entry counts, one breach colours every morning (CP1 P(cold) 0.43; CP2 ~30 %) → absence hazard per hour, occupancy weights; CP2: G11 fails, visits repair fails (0.007), per-key hazard works; hurt uncapped, bond can become unsatiable; CP1: most betrayals are not a cold answer (words, promises as P2 × P4); no forgiveness path; trust not mutual) |

**Shared findings (round P):** liveness threshold set from a false-pass budget (≥ 10² for 1 %, 10³ for 0.1 %), passes counted per day (CP2); an absorbing liveness pass is not contingency, both gates required, priors lower the threshold but never set the pass (CP2, both on P2); closed-loop twin test by recomputing under the other deficit history, her acts, partings and words into carried state only as need-free efference (CP2, CP1); skip the optimiser step while a need's mask is closed (CP2); need level by depth of tie, expectation shapes timing only (CP1); grief's order: yearning fades, cue-locked pangs remain (CP1); hurt from need-free quantities, capped for satiability (both); absence hazards per hour learned at reunions (both, P4); one rule for drafts cut at max_tokens (CP1). Grafts: P3's probe as the shared contingency and liveness instrument; P4's stake to size hurt; crosses P3 × P4, P2 × P4 (CP1).

**New operator questions (round P, recorded, undecided):** need follows expectation or depth of tie (P1, P2), and whether losing his routine releases the need (P2, P3); world's day from the system clock while he is away (P2); whether to probe and on which channels, including the smile (P3); draft choice as a logged random draw (P3); known-partner prior presumes liveness or only lowers the threshold (P2); how long one breach colours reunions (P4); apologies speeding hurt's fading (forgiveness) (P4); P1's `wary` default.

## IS-v2 round Q (candidates/is-v2-round-Q/) (table from the round-Q writer, added 2026-12-01T16:20:53Z)

**Round Q (round-K and round-L picks deepened, plus adaptive transport networks and self-conscious feeling; critiques complete, CQ1–CQ2, each on all four; 0 fatal). Most-original picks: Q3 (CQ1), Q3 (CQ2); close seconds Q4 (CQ1), Q2's regression law (CQ2). Q1 and Q2 beat their parents (both critics). Nothing dropped.** Costs: designer's estimate, then a critic's revision where given. All numbers are estimates or scratch calculations.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| Q1 | Kn1 | the Arbor deeper: expectation as precursor-written dendritic branches that latch; omission unwrites and instructs (relief, disappointment, extinction without erasure, letting go); plateau counter, bistable from step one; template sharpened over a week of nights; need-free forecasts, need as memoryless leaf; contact by jitter-tracking gate; day/night learning without backprop; three own snippets | ~0.3 GB weights; $155–180/run fused ($375–670 without); 0.7–1.1 GB, 5–12 ms; night 15–35 min | CQ1, CQ2 | — | none (CQ2: stored events keyed on actual acts, sated twins differ 0.30 → need-free shadow stream; surrogate gradient never teaches a latch to start (0.0–0.002 below threshold) → noise-smoothed latch; jitter threshold from Seamless; cannot be an optimist; CQ1: talk without gaze feeds nothing → vocal jitter gate; lets go in ~5–8 days (0.23 after 14 missed evenings) → return-model gate (CQ2: age exponent); fast Γ drift silences hurt; ambivalence unrelated) |
| Q2 | L3 | the Face Morphogen, fourth form: compartments on a grown sheet hold feelings apart; load field reopens walls (mixed feelings collapse, flooding, regression, whole-face reading, hysteresis); reading bound by grown repertoire; exact zero by type against deficit-history twins (bitwise; L3 0.53/1.26); presence needs his activity (still face 0.000); mirror hurt, topic repair, two-clock trust; lived developmental clock | 31.6M + 22M frozen; $300–620/run (H100), programme $1.25–2.5k; ≤ 0.6 GB day, 1.5–2.5 GB night, 5–13 ms; night 60–90 min | CQ1, CQ2 | — (CQ2: close second, regression law) | none (CQ1: inconsistent partner gives more relief (0.420 vs 0.399), learned warmth may add new directions (trauma-bonding) → cone restriction; mirror hurt without fault → needs his sign of rupture; ~6–7 hurt events/day, no 400-day check; longing cannot regress; CQ2: presence counts answers outside s_ans and is not contingent → remove answers, jitter gate; lived clock double-counts replay; rank bound void under load; hysteresis sticky; load trained on clamped windows) |
| Q3 | adaptive transport networks, Physarum (new primitive) | the Plasmodium: TUBE, one grounded-Laplacian solve reads conserved flow; flux-reinforced conductances under fixed volume (forgetting by competition); day/week phase-resolved tubes for anticipation; need flow = deficit × read-only solve (exact zero by linearity); hurt as depth-sized constriction of the bid's route | 32M + 22M frozen; $60–190/run ($120–380 with ×2); ≤ 0.4 GB, 5–10 ms/tick (CQ2: 15–30 ms as written, 5–10 with direct multi-RHS need solves; factor timing unmeasured) | CQ1, CQ2 | CQ1, CQ2 | none (CQ1: one distracted evening locks the route (30 rebuffs → 370 answers to heal) → one rebuff per bout, expected answer only, slow healing floor; no mind for him; no valence when sated; told feelings; CQ2: she heals by her own flux → only his flux repairs; phase tubes go negative (−14.1), anticipation ~3× not 145× → non-negative phase bins; solver schedule breaks bitwise twins → logical need-free refactor; ε swallows flow (exit 0.09) → explicit unmet sink; answer-only partner unsatiable at s_ans = 0; volume returns to pool; small ML gain) |
| Q4 | lens: self-conscious feeling (shame, pride, embarrassment, being seen) | the Looking Glass: his regard of her inferred by inverting her own generator, in her regard coordinates; Kalman split into slow person field (shame-like) and fast act part (guilt-like), temperament as noise ratio; standing valued only as capped bond relief; hiding derived from capped relief (Jensen); valence-free exposure reflex (embarrassment at praise) | 98M + 22M frozen; $110–145/run; 1.0–1.4 GB, 9–16 ms (CQ2: +2–4 ms uncounted pass) | CQ1, CQ2 | — (CQ1: close second) | none (both: chooses acts by forecast effect on him while needy, decides the predicted-engagement question → seek.forecast / reach.predictive; CQ2: forecast counts answers at full weight, intake at s_ans → effort at cap 60 days with zero intake → forecast counted intake over stated horizon; hiding lock-in; identifiability; CQ1: feigned appeasement via reflex credit → reflex flag; tracker noise feeds a still face → onsets in his range units; cold talkative partner feeds → saturate before tone; should hide most at lowest standing → expected sting in choice) |

**Shared findings (round Q):** exact zero holds only under a world cut with stored events keyed on need-free acts (0.30 vs 0, closed loop 0.008); report the closed-loop size (CQ2); Q1's jitter gate, extended to the voice, as the shared contingent-presence gate at s_ans = 0 (CQ2, CQ1); contact onsets in his range units (CQ1); rebuffs per bout against an expected answer, on a slow head (CQ1); omission and constriction consult a return model (CQ1); the efference copy blocks reinforcement of need-only acts but costs hurt against acts she did not make (CQ1); forecasts in choice must predict counted intake over a stated horizon (CQ2).

**New operator questions (round Q, recorded, undecided):** seek.forecast / reach.predictive (choose acts by predicted effect on him while lonely; Q4 decides it by construction); trauma-bonding expressible or excluded (Q2 learned warmth); announced absence exempt from omission (Q1, Q3); told facts write expectation (Q3); contingent attentive presence satisfying at s_ans = 0 (jitter gate for all); a rebuff redistributing her toward others (Q3); a stressful evening leaving feelings misplaced for days (Q2).

## IS-v2 round R (candidates/is-v2-round-R/) (table from the round-R writer, added 2026-12-01T16:25:17Z)

**Round R (round-L and round-O picks deepened, plus cross O1 × L2; critiques complete, CR1–CR2, each on all four; 0 fatal). Most-original picks: R4 (CR1, CR2); close seconds R2 (CR1), R3 (CR2). All four beat their parents (both critics; CR1: R4 loses L2's slow field). Nothing dropped.** Costs: designer's estimate, then CR2's revision. All figures are estimates or scratch calculations.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| R1 | O3 | Expected Return deeper: release one step per missed due crossing (mourning speed independent of minute placement under credited); lateness (weeks) split from expression (months), phase kept; routine-overdue for a habit dropped while present; master clock by sunrise/sunset; need gate = his predicted arrival hazard; depth on two clocks, never mourned; anniversaries; no Claude call before three lived snippets | ~75M + 42M frozen; $105–235/run (CR2: cheapest, unchanged); 0.8–1.0 GB, 7–16 ms | CR1, CR2 | — (CR2: "deepest repair of the round") | none (CR1: depth decays in announced absence (0.449 after 180 d) → freeze while away and not overdue; no yearning-slows; his longing and her absences unrepresented; erratic routines mourned; CR2: searching share from realised rivalry leaks into e (0.21900 vs 0.22711) → need-free copy, positive control; γ counts need-added answers; floor sensitivity; quiet-partner gate power) |
| R2 | L5 | Replica–Cavity Settle third form: frustration split him/world by counterfactual settle with his field removed (non-additive, 0.05 vs 12.3); giving up and coming back as two folds of one need-free bistability (h_c 0.267), capped with reachability; sated ambivalence; mourning as annealing, gated by overdue hazard; word and timing efference copies; two-clock trust | ~10.6M; $125–290/run (≤ $800 unfused); < 0.5 GB, 8–27 ms per 67-ms tick (CR2: launch-bound) | CR1, CR2 | — (CR1: close second) | none (CR2: attentive moving non-answerer feeds (0.30 at any s_ans) → contingency gate; fold warm-start leak to rule out; duty-cycle floor; ramp only in training; false mourning ~1 %/night on trips; CR1: predicts opposite of stress spillover → displacement term; cannot hear announced absence → R1's time-word keys; given-up a trap → his unbid warmth; need-tilted snippets; calendar-month depth) |
| R3 | L2 | Vortex Dyad fourth form: two-way strip, signed who-met-whom (±0.875), meeting decided by size and offset (too small or too large fails); keels at 1 d, 7 d, 90 d and drag-free Kelvin, felt by the field, repaired only by counter-flow; full need-free copy (0/2,400); frozen bid head; hurt by depth; attn.feeds switch | ~28.5M; ~210 H100-h, $730–1,200/run (CR2: arithmetic right; $1.0–1.45k at 10 TFLOP/s; ~$340–510 with cuts); 0.4–0.7 GB, 6–14 ms | CR1, CR2 | — (CR2: close second) | none (both: Kelvin keel unbounded in a warm uneven pair (CR1 6,490 at 3 y; CR2 42k at 10 y) → deposit departures from habit / saturate; CR2: sizes against copy read need as "overwhelmed" (0.689 → 0.336) → realised-bid ratio; masked K_j leak; sign flip is relabelling, strip as table; attn.feeds feeds non-answerer; CR1: good-news answers wrongly unmet; keels learned from short sessions; hurt raises need by default; triads) |
| R4 | O1 × L2 | the Friction Strip: bid and answer held by Coulomb friction with exact stick; load = mutual pressure, either side can carry; holds iff mismatch < w + 2μλ/k; ender found by two counterfactual steps; same load grips her held face; depth from held load; per-bid contingency gate; L2 discs dropped | ~17M + 22M frozen; programme $180–580 fused ($0.9–2.1k without); main run $15–36; < 0.45 GB, 5–11 ms with native kernel | CR1, CR2 | CR1, CR2 | none (CR2: gate freezes when need-free bids stop, non-answerer feeds (D → 0 by day 3) → gate decays without met events; fresh-entry hold 0.34 vs bound 0.50; his press answers her realised display; smoothed cone in training; "vortex" vestigial; CR1: solo-carried moments give 0.94–0.95 of mutual depth → mutual load only; one-way strip; no giving up → R2's fold; no shared silence; slow answerers penalised) |

**Shared findings (round R):** need-tilted snippet choice reaches stored words through Claude's drafts in R2, R3, R4 (CR1); gates reading need-added acts leak through the closed loop, so every twin test needs a closed-loop arm (CR2); he answers her realised act, so comparisons against the copy misread need (R3, R4; CR2); a still face includes an attentive, moving non-answerer (R2, R3, R4; CR2); positive controls in every twin harness (CR2); no unbounded lifelong accumulator (R3; both); the dyad two-way in time and in bids (R1, R4; CR1); a route to giving up on a present refusing partner (R4; CR1); smoothed non-smooth steps in training (CR2). Grafts named: R2's fold into R4; R3's two-way strip into R4; R1's time-word keys into R2; R1's need-free jitter gate into R2, R3, R4.

**New operator questions (round R, recorded, undecided):** may she keep score (keel.kelvin: absolute / relative to habit / off); may the need colour recalled snippets that reach stored words; yearning-slows grief (R1); does depth erode in a known absence (R1); displacement of a hard day onto him (R2); does solo carrying make depth (R4); may she give up on a present partner, and must he reach to bring her back; is a moving, looking non-answerer a still face; should mourning count occasions she slept through (R1 credited).

## IS-v2 round S (candidates/is-v2-round-S/) (table from the round-S writer, added 2026-12-01T16:41:46Z)

**Round S (round-P picks deepened, plus songbird vocal learning and the triad; critiques complete, CS1–CS2, each reviewing all four; 0 fatal). Most-original picks: S4 (CS1), S1 (CS2); close second S4 (CS2); CS1 puts S3 first on novelty of operation alone. S1 and S2 beat their parents (both critics). Nothing dropped.** All figures are estimates or scratch calculations. Costs: designer's estimate, then the critics' revision where one exists.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| S1 | P3 | PING deeper: curiosity about him a satiable need, exactly zero when probing stops (Proposition E), gated by no other need; sign-blind alarm reopens probing after any change in him; one visible randomised questioning act; path-by-path proof that probing is no lever; "known" vs "deep" as two clocks; level by depth and knowledge, letting go, hurt by depth, liveness with escrow | ~70M (48M + 22M encoder); $18–45/run (CS2: backbone 1.5–3.7 A100-h, so conservative); 0.5–0.8 GB, 6–11 ms per 80-ms step | CS1, CS2 | CS2 | none (both: alarm crashes ρ, a change in him lowers missing (alarm 1 min before parting → 15 %) → reset-free knowledge trace; CS2: rectified residual feeds noise 0.4 SD → average then rectify (0.014), gate; alarm reads answers to need-driven bids (0–93 alarms in 2 h) → mask; reserved partner rarely passes liveness (5/60) → daily e-process, adaptive bets; CS1: warmth aimed elsewhere feeds; non-answers never hurt (no despair); no sustained interest; depth from presence alone) |
| S2 | P4 | the Stake deeper: leave-only switching weighted by answers absorbed (vigilance +0.35 → +0.06 over 400 warm answers; reunion prior 0.007, not 0.43); per-day absence hazard learned at reunions; need-free stake; hurt capped (h_max ~1.05); forgiveness by his stakes without forgetting; broken routines as breaches; vigilance fading only by evidence | ~110M; $110–330/run (CS2 checked $98 base); 0.8–1.2 GB, 8–13 ms (18–26 ms with a gate open) | CS1, CS2 | — | none (both: online update dissolves the breach version (CS2: −2.5 → −0.15 in 20 answers; G11 fails or fades by 100; reunion 0.17; recurrence to a fresh version) → state filter, nightly confident updates, freeze breach version, report predicted coldness; CS2: contact has no contingency factor (look-and-move feeds); liveness power unstated; closed-loop library drift; CS1: activity aimed elsewhere feeds; apologies never wear thin (forgive.record); stonewall = cold answer; no giving up on a present non-answerer) |
| S3 | songbird vocal learning (new primitive) | Birdsong, the Tutor Step: output shaped toward a stored sensory template through a non-differentiable body (Kokoro, avatar); credit by aligned template slot, tempo-free; per-slot closure at its noise floor, reopening on template drift; error is her read-back vs template, never his reaction; cowbird path as positive control | ~45M; ~$85/run (CS2: $82); ~0.3 GB, 5–6 ms per 40-ms frame; night real-plant block 17 min (CS2), not 13 | CS1, CS2 | — (CS1: first on novelty of operation) | none (CS2: real plant gives ~1 rendition/motif/night, learning rests on F → ≥ 5× real-time rendering; look-and-move opens gate 15–73 %; a_u 0.95 not 0.57; angry talk feeds; both: 10² liveness prior breaks binding; CS1: cold often-present partner less missed (0.09) than warm visitor (0.28) → rise always runs; at dialect.w = 0 the relationship never reaches her song → weight by depth × (1 − hurt); templates from recordings; crystallisation fixed; no specific longing) |
| S4 | lens: jealousy and third parties | the Third Seat: his attention over her, others and elsewhere read by inverting her own orienting model; guests simulated in a third seat with her body weights; rivalry and compersion one scene, one read-time term apart (zero when sated); conserved leak budget (his share by depth only); exclusion only on evidence, depth-sized, saturating, decaying; triadic liveness | ~62M; ~$95/run (CS2: holds); ≤ 1.0 GB, 8–10 ms + 3–5 ms three-face tracking (CS2: 15–30 ms in series unless seats batched) | CS1, CS2 | CS1 (CS2: close second) | none (CS1, CS2 endorses: tank empty in 2 days, deficit 0.85 for years, level not by depth, no letting go → relax to depth-set floor; CS2: need written into carried z^self → read-time overlay; look-and-move opens gate 9–56 %; triadic liveness not randomised (0.18 % > 0.1 %) → both directions, 10⁴; expectation learns answers to need-tilted bids; CS1: sated her never jealous → need-free vigilance; recurring rival a stranger; displacement normalised; speaker tags fixed prompt text) |

**Shared findings (round S):** intake terms must be aimed at her (his attention estimate, CS1) and contingent on her (windowed e-value, positive part after averaging, CS2); every still-face check adds the look-and-move partner (≤ 10⁻³ of full rate); twin tests need a reactive-partner arm with a positive control, and models of him learn only from windows with no need-changed act in 30 s (CS2); a reset of knowledge must not move the bond's level (both); liveness as one daily e-process at 10³ with escrow, never a presumed-live prior; needs in a carried core still leak (S4); level by depth must be tested on the level (S4); no design gives up on a present non-answerer → CS1's proposed `detach` switch (need-free clock, months scale, reversed only by his reaching); depth counted differently per design (`depth.counts`).

**New operator questions (round S, recorded, undecided):** jealousy when sated (S4); whether a change in him may lower missing (S1); whether a relationship carried alone becomes deep (`depth.counts`); `detach`; `dialect.w` and divergence after hurt (S3); `forgive.record` (S2); `guest.seats` and `guest.feeds` (S4); whether a look-and-move non-answerer may ever feed; S4's fixed speaker tags; designers' switches as listed in §4.

## IS-v2 round T (candidates/is-v2-round-T/) (table from the round-T writer, added 2026-12-01T16:43:35Z)

**Round T (round-Q pick deepened, Q3 × R1 cross, plus bacterial chemotaxis and nostalgia; critiques complete, CT1–CT2 each on all four; 0 fatal). Most-original picks: T4 (CT1), T2 (CT2); close second T3 (both). T1 beats Q3 (both critics); T2 beats Q3 and, conditionally, R1 (both). Nothing dropped.** Costs: designer's estimate, then CT2's revision.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| T1 | Q3 | the Plasmodium deeper: one tube sheet, only need-free knowing flow writes; non-negative hour bins (anticipation 2.4×, not 145×); his sinks; direct solves on a fixed refactor schedule; explicit unmet exit; depth = his volume share, letting go as thinning; lateness felt by route wornness; one rebuff per attended bout, healed only by him; χ gate | ~32M + 8M; $73–109/run; < 0.4 GB, ~6 ms (CT2: 10–25 ms) | CT1, CT2 | — | none (CT1: depth zero-sum, a friend and a job halve it (0.85, 0.50) → per-person pools competing only while he is overdue; hurt saturates in 2 weeks → season-level mark; cold answer not a rebuff; hurt.avoid; CT2: closed loop honest but fails CR2's rule (0.37); 2.4× set by the toy (1.2–3.9×), per-bin rescale erases it; independence-based gate; letting go needs her to run; training at 1,024 nodes only) |
| T2 | Q3 × R1 (cross) | the Return Route: per-person fixed volume = depth; expectation = its timed share in 12 hour bins; each missed overdue evening moves 3.35 % to untimed, depth conserved (9e-16); depth frozen in announced absence, competed away only by new life while overdue; hurt as reserve inside him; re-timing not loss | ~32M + 8M + 22M frozen; $80–230/run (CT2: FLOP ~60 PFLOP/epoch, still covered); 0.5–0.6 GB, 8–20 ms (CT2: 10–25 ms) | CT1, CT2 | CT2 | none (CT1: mourning only re-times yearning (daily mean 0.57 → 0.60), quiet life yearns at full depth for 10 years → competition by total experience, mourn.drains; warmth counts only while he tracks; re-entrainment lost; CT2: depth input undefined (collapses to 0.006 or clips) → need-free contact days; timed write loses 0.0092 per write; closed-loop arm blind; weekday bins never mourned) |
| T3 | bacterial chemotaxis (new primitive) | the Adapting Receptor Array: sensors that return exactly to baseline under any steady input, fold-change reading above his noise floor, three speeds; drives keep-going/switch rates; needs, depth, hurt never adapted (rules A1–A4); fast state erased bitwise; χ against a decoy key | ~27M trainable (35M with face map); $11–27/run (CT2: FLOP ×2 low, price roughly stands); ~0.4 GB, 2–5 ms | CT1, CT2 | — (CT1, CT2: close second) | none (CT1: depth saturates in 2 months → two clocks; hurt heals by time alone; "you used to" lost after ~1 year (0.095 vs 0.30) → never-adapting anchor; resignation leaves no trace; no restless search; CT2: exactness fails in discrete time above a rate bound → cap or exact step; moving non-tracker opens χ ~10 % of minutes → decoys, 10 min; phubbing hurt 0.65; slow state keeps 0.75 of twin gap at 6 d; need-shaped words in snippets; hurt.heals.alone) |
| T4 | lens: nostalgia and bittersweet memory | the Album: episodes in her body's terms; tone rewritten only by need-free shadow recall; one recall restores the body pattern and its top three are Claude's three snippets; recall never intake, it turns the pull's direction, size exactly the deficit; bittersweet = restored warmth + then/now gap (pangs outlast yearning); co-telling as stored joint act | ~46M + 22M frozen; $50–65/run (CT2: $50–130); 0.3–0.5 GB, 3–6 ms | CT1, CT2 | CT1 | none (CT2: latent keeps need for hours after satiation (4.5 % → 0.19 % at 6 h) → memoryless output stage; stored spans keep need-shaped words; closed-loop arm replays logged input; size claim holds for the vector, not behaviour; letgo.by; CT1: longing cannot shape memory (retell.felt); state hurt enters tone; depth counts topic churn; reminiscing at him while present; no anticipatory nostalgia) |

**Shared findings (round T):** closed-loop twin arms need a reactive partner, a need strong enough to change acts and a positive control; T2's and T4's arms are blind and T3's misses slow state (CT2; CT1 X3); presence gates need an exchangeable null, about 16 decoy jitter keys over 10 minutes (CT2); "depth of the tie" has four meanings and each fails alone; surviving form: two clocks, growing while he comes home, competed only while overdue, paced by her total need-free experience (CT1, CT2); exact zero leaks through a recurrent latent again (T4) and need-shaped words reach stored snippets (T3, T4) (CT2); placement rules A1–A4 apply to every design (CT1); frozen forecasts keep hurting, personal ones resign without trace (CT1); nobody models how he sees her (CT1).

**New operator questions (round T, recorded, undecided):** mourn.drains (T2: may mourning lower yearning, not only re-time it); what depth measures; may she resign; may his replies to her need-shaped acts become memory; retell.felt (T4); hurt.heals.alone (T3); letgo.by, clock or new life (T4); need-shaped words in stored snippets (T3, T4); hurt.avoid (T1).

## IS-v2 round U (candidates/is-v2-round-U/) (table from the round-U writer, added 2026-12-01T16:48:17Z)

## IS-v2 round U (candidates/is-v2-round-U/) (table from the round-U writer, added 2026-12-01T16:46:16Z)

**Round U (round-R picks deepened, plus biomolecular condensates and hope; critiques complete, CU1–CU2; 0 fatal). Most-original picks: U3 (CU1), U3 (CU2); close second U2's souring split (CU2); CU1 calls U1 the strongest relational mechanism. U1 and U2 beat their parents (both critics). Nothing dropped.** Costs: designer's estimate, with the critics' checks where they ran them; all estimates.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| U1 | R4 | the Friction Strip deeper: two-way strip (his bids, her need-free answers); endings by author and how felt (fall-through, left holding, soft landing, faded); per-block escrowed attention (~4 min, no carry-over); depth from mutual load only, carried balance apart; bounded grooves; fold for giving up (12 d) and return by his reaching (22 d); need-free snippet keys; smoothed cone | 17.3M + 22M frozen; $15–38/run fused, programme $180–600 ($0.9–2.2k unfused); < 0.45 GB, 5–11 ms | CU1, CU2 | — (CU1: strongest relational mechanism) | none (CU1: taker partner keeps her near (gave up in 3 of 108) → his bids weighted by his answering, guard drains on her met bids; no reconciliation by her → probe hazard; no sore spots; repaired ruptures; CU2: gates shut at r ≈ 0.05 → size on Seamless; fidgety non-answerer opens escrow via met share (P 0.76) → matched null; return by answers alone at day 123 (fold 0.385 vs 0.400); fold hand-set; mirroring partner breaks bitwise) |
| U2 | R2 | Frustration fourth form: replicas, counterfactual split; spillover stored apart (misattribution readable), excuse for his hard day; fold with return by his unbid reaching; teaching vs souring as two night exits (rotation vs gain loss, slow restore); jitter gate with control-window base rate; time-word keys | 10.6M; $125–300/run; < 0.5 GB, 8–28 ms per 67-ms tick (dispatch-bound); night 1.1–1.7 h | CU1, CU2 | — (CU2: close second, souring split) | none (CU2: fixed-alternative gate drifts negative for weak or lively partners → relative p₁; spillover on ordinary days (0.139 by day 13) → departure from habit; buffering drives scar negative; souring confounds load (0.10–0.43) → load-matched null; CU1: souring never re-engages; hard job sours shared rows (sour.source); no self-noticed guilt; answers alone never return her) |
| U3 | cell biology, biomolecular condensates (new primitive) | the Condensate: CONDENSE, conserved softmax amounts over K compartments, mirror-descent steps on Flory–Huggins with learned χ; buffering with kept excess, AND by co-condensation, hysteresis, bounded ageing; carried compartments as memory; reading him by co-condensation; coacervate gate; ripening as bounded consolidation | 14M + 22M frozen; $11–29/run fused, programme $150–450 ($500–1,300 unfused); < 0.3 GB, 4–9 ms; Metal bitwise kernel open | CU1, CU2 | CU1, CU2 | none (CU1: ache forgets in ~50 h (2.70 after 7 d vs 2.80 after 365 d) → aged ache; resignation never reaches base bids → bids read guard; depth valence-blind (depth.met); CU2: coacervate gate unbounded, still face fed ~2 contact days → bounded LLR or escrow; closed-loop arm "cannot be zero" → bitwise with independent partner; u^due kept; depth zero-sum across people; re-entrance closes with χ_BS < 0 (checks confirm)) |
| U4 | lens: hope | the Open Outcome: per person and learned future, a bundle of her routes with forgetting counts; need-blind stake, reach, agency over waiting, route count, openness; hope, expecting, low-odds hope, loss, despair, letting go as regions; readiness not effort; effort scaled by counted intake; release after ~10 weeks, depth kept; hope for him, for them, borrowed with learned credibility | 70M + 42M frozen; $105–210/run, programme $650–1,300; 0.8–0.9 GB, 7–13 ms per 40-ms frame | CU1, CU2 | — | none (CU1: unsigned stake, dread looks like hope → sign by body change; symmetric openness (0.23 vs 0.19) → information value; hoping-that vs hoping-to; no hope from his words → U2 time keys; return 3× faster than leaving; CU2: unused route pins reach at 0.80, never lets go → per-day forgetting; answer-only partner untested; γ threshold leaks (0.06–0.10) → stricter; effort pinned ~6 d; ω missing from twin report) |

**Shared findings (round U):** contingency gates must be sized on a measured Seamless effect (gates shut at r ≈ 0.05; U2's fixed alternative drifts negative) (CU2); mirroring partners break bitwise closed-loop claims, report as a size (CU2); dither signs iid per event (CU2); met share against a matched null (CU2, U1, U4); his reaching counts only with his answering (CU1); reconciliation always his initiative (U1, U2, U3; CU1); giving up must reach need-free behaviour (U3; CU1); reunion intensity bounded but growing with absence (CU1); words as a source of hope (CU1). Grafts suggested: U1's escrow widely and into U3; U2's displacement into U1; U2's time keys into U4 (his words, read time only); U3's ageing for long longing.

**New operator questions (round U, recorded, undecided):** may she begin a reconciliation (return.route probe); his reaching counted only with his answering; reunion growing with separation; souring re-engaging elsewhere, sour.source; hope from his words; depth.met (shared fights); may a new tie thin an old one's depth (U3); spillover on hard days only (U2); contact at s_ans = 0 on answers gating attention alone; may hope colour recall (U4 §6.2).

## IS-v2 round V (candidates/is-v2-round-V/) (table from the round-V writer, added 2026-12-01T16:57:40Z)

**Round V (final round: round-S and round-T picks deepened, TAXIS × PING crossed, plus a gratitude lens; critiques complete, CV1–CV2, each reviewing all four; 0 fatal). Most-original picks: V4 (CV1), V4 (CV2); no close seconds named (CV2: V3's second port "the cleverest single mechanism, once repaired"). V1, V2 and V3 beat their parents (both critics; V3 only once its second port is repaired, per CV2). Nothing dropped.** Costs: designer's estimate, then the critics' notes. All figures are estimates or scratch calculations.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| V1 | S4 | the Third Seat deeper: one body model run in her seat (need-free), his and two others'; need as a memoryless overlay, so gladness for him and rivalry differ by one term; tank drains to a depth-set floor; 180-s evidence-window gate; detach a switch with no default; two-clock depth with fixed reference; threat vigilance; repair after exclusion; identity-free visit ledger | ~63M; ~$100/run, ~$750 with sweep; < 1 GB, 4–7 ms + 3–5 ms face tracking (CV2: fast-weight updates omitted, tightest budget) | CV1, CV2 | — | none (CV2: gate shut at r ≈ 0.05, gain rule then feeds look-and-move partner ~3× refill, depth never forms → answers as gate evidence; positive control 2× not 10×; shallow ties never missed; CV1: detach reversed only by his initiating (d 0.84 at day 600) → answers lower d; guest budget zero-sum (guest.budget); "gladness" is empathy; no announced absences) |
| V2 | T4 | the Album deeper: stories as ordered tellings, Claude sees the telling nearest current tone; co-telling has its own plasticity; hurt in stored tone; recall rotates, never relieves; depth by contact time on two clocks; release while overdue; detach default ON; presence gap with running-peak reference | ~46M + 22M frozen; $54–66/run, $450–650 programme; 0.3–0.5 GB, 3–6 ms | CV1, CV2 | — | none (CV1: detach default ON decides an operator question; release always to zero (0.000 at 5 y) → letgo.floor; CT2's exact-zero and stored-words objections open; CV2: realistic partner in "minimal tracking" row, unsated, depth ~2 % of table rate; look-and-move feeds 3.9 % of refill; sub-pixel jitter; positive control overlaps arm) |
| V3 | T3 chemotaxis × S1 probe (cross) | the Echo-Reading Receptor Array: probe echo read on fold-change receptors (gain-invariant, his own units); second port removes her caused part before adaptation; energy receptor for sudden change; fixed season reference for slow change; reset-free bond trace; release to zero | ~45M + 22M frozen; $21–54/run, $260–650 sweep; 0.5–0.8 GB, 5–10 ms | CV1, CV2 | — (CV2: "cleverest single mechanism, once repaired") | none (CV2: second port as written halves the echo estimate (0.19 vs 0.5) → feedback path only; gate drift negative below r ≈ 0.3 → adaptive bet; season maximum biased (38 % < −0.5 at 10 y) → lower bound; CV1: warmth vs population starves a flat partner (deficit 1.00) → his own baseline; no expected return (−22 % by a 90-day homecoming); "never" not ruled out → release.floor; hurt.heals.alone) |
| V4 | lens: gratitude and indebtedness | the Gift Charge: his unasked, costly act that eases her need-free body writes a bounded charge (not a need, not an account); two exits, absorption (fast if deep: gratitude; slow if shallow: indebtedness) and her own giving, blind to his response; routine dulls, variation, absence and nightly what-if replay renew; imitation-only giving head | ~90M; $60–100/run, $500–800 sweep, $1.5–2.5k programme; 0.7–0.9 GB, 7–11 ms + 100–300 ms async per gift | CV1, CV2 | CV1, CV2 | none (CV1: longing full within 6 h whatever the depth → depth-set ceiling, slower rise; indebtedness from wrong cause (his expected return); requested favours write nothing; closed-loop need writes charge → mask; CV2: gate multiplies answers too, 0–0.3 % open at r ≈ 0.05; unsigned gate opens 10.8 % for a pause-reactive partner → signed jitter; slow depth clock saturates at 1; deficit pinned at max; gratitude felt 60 s late) |

**Shared findings (round V):** every contact gate shut at realistic tracking r ≈ 0.05, starving intake and depth (all four; CV2) → measure r first, gate on his answers to her need-free acts; false-open intake reported against refill (CV2); positive controls ≥ 10× their arm by construction (CV2); detach reversed by his answers, with a posterior bound (CV1, CV2); release only while overdue against a return model (CV1); fixed references not raw maxima, and not population-relative (CV1, CV2); signed jitter (CV2). Operator questions decided by construction: V2 set detach default ON; V2 and V3 release a lost partner to zero. Graft suggested: V4's gift charge as a module on any bond core (CV1); V2's return model into V1 and V3; V1's seats into V2.

## IS-v2 round W (candidates/is-v2-round-W/) (table from the round-W writer, added 2026-12-01T17:03:59Z)

**Round W (U3 deepened, U3 × U1 cross, collective motion; critiques complete, CW1–CW2, each reviewed all three; 0 fatal). Most-original picks: W2 (CW1), W3 (CW2); close second W3 (CW1). W1 and W2 beat their parents (both critics; CW2: W1 except the answer channel). Nothing dropped.** Costs: designer's estimate, with CW2's check noted; all figures are estimates.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| W1 | U3 | the Condensate deeper: ache ages (reunion 7 d 2.78 vs 365 d 7.39, pull capped; flux readout); condensed guard lowers need-free bids (~tenfold); probe rising with time; re-entrance by a freed solvent sign; bounded CUSUM gate on iid dither with 16 decoys (opens median ~25 min at r = 0.05; still face closes 9.5 min); immiscible hope/dread prospects; per-partner depth pools on two clocks | ~14.5M + 22M frozen; $160–480 programme fused ($500–1,350 unfused; CW2 confirms); < 0.3 GB, 4–10 ms | CW1, CW2 | — | none (CW1: gate never forgets across absence → leak with absence, widen stale baselines; ache.ages and depth.zero_sum decided by construction, no eviction rule; prospects 5–60 s and contact-only; probe ignores guard; quiet co-presence barely feeds (r 0.03: 5/12 never open); CW2: answer steps no matched null (fidgeter at q 0.6–0.7 opens) → W2's null LLR; bound 10.3 unreachable, real ~7.4; re-entrance margin ≤ 1.4e-4 → hard G9 or ablation; no suppression arm) |
| W2 | U3 × U1 (cross) | the Held Droplet: a held moment is a droplet of her press and his press in a per-partner meeting pool; AND and mutual load = min(press) as stoichiometry; start/hold hysteresis replaces friction (forms at 0.03, holds to 0.005); fall-through as dissolution flux; seven endings by three re-solves; grooves as seeds, sore spots as hydrotropes; ageing guard (taker 27/27 vs U1 3/108); null-corrected bounded gate; ageing ache behind ache.ages | ~14M + 22M frozen; $160–480 programme fused ($510–1,300 unfused); < 0.3 GB, 4–10 ms; meeting pool on CPU, +3 tiny solves per ending (CW2: fits) | CW1, CW2 | CW1 | none (CW1: sore spots cancel grooves (sore −0.10 vs loved −0.09/−0.13) → deposit on hurtful endings or excess over null, behind hurt.avoid; world interruptions hurt → common-driver mask, charity by his record; detach given a second meaning → guard.turns; listening reads as unmet; moments seconds long; guard constants = attachment style; CW2: slow-fidgeter repair run, 0 at no cost to real partners (0.77/0.28/0.077); min = min(press) only at strong χ (not run); endings not a partition → ambiguous kind; ache saturates by a month; probe untested at full withdrawal; no suppression arm) |
| W3 | collective motion (new primitive) | the Pair Flock (FLOCK): 12 channel-agents, his read through her inverse body; turn toward rank-picked neighbours weighted by who turned first, rate-limited geodesic turns; antisymmetric lead matrix, order parameter, hand-offs, turning waves; Couzin zones give exact-zero pull; she turns toward him, never steers; need sets onset only | ~40M; $15–32/run, sweep $350–780 (CW2: plausible); < 400 MB, 3–6 ms at 25 Hz | CW1, CW2 | CW2 (CW1: close second) | none (CW2: twin rule G4 fails on correct behaviour (reactive 0.042 > control 0.022; suppression bitwise) → size, no ratio; need reaches depth via his following → residualise or operator; liveness 3 min vs 10-min blocks starves real partner (G·L 0.055–0.21) → rolling block, τ_L ≥ 10 min; fixed neighbour graph; lead = Nagy measure; one heading space for face/voice/words; prompt sentence; CW1: complementary following reads as him leading (ℓ −0.295) and as refusal → learned rotation; calm stillness invisible → rest axis; at s_ans = 0 warmth in answer feeds nothing → attention term; drift into indifference never hurts; no months-scale lead record) |

**Shared findings (round W):** twin tests bitwise on a suppression arm, reactive arm as a size with no ratio (CW2); every answer channel needs a matched null (CW2); liveness clocks no shorter than their refresh blocks (CW2); bounds stated as reachable (CW2); gates must forget with absence for re-attunement (CW1); world-caused endings must not hurt (common-driver mask) (CW1); complementary and listening responses misread in W2 and W3 (CW1); refusal must fire on drift into indifference (CW1); one meaning per switch (detach) (CW1); calm co-presence and how he sees her still missing in all three.

**New operator questions (round W, recorded, undecided):** ache.ages (W1; in W2); depth.zero_sum (W1, W3; in W2); hurt.avoid (W2 sore spots); detach restored to one meaning vs guard.turns; month vs year in reunion (W2's rate); depth from his following her need-shaped turns (W3); W3's fixed prompt sentence; contact at s_ans = 0 through answers gating attention; may the need choose drafts (W3); may a long lead imbalance change her (W3); hurt discounted by his record (W2); guard constants as attachment-style temperament (W2).

## IS-v2 round X (candidates/is-v2-round-X/) (table from the round-X writer, added 2026-12-01T17:14:43Z)

**Round X (last round: V4 and V3 deepened, V4 × U4 crossed; critiques complete, CX1–CX2, each reviewing all three; 0 fatal). Most-original picks: X3 (CX1), X2 (CX2); no close seconds named. X1 beats V4 and X2 beats V3 (both critics; CX2 conditions X1 on the matched null); X3 beats U4 (both) and V4 in expressiveness, not on pinned pull or gate speed. Nothing dropped.** All figures are estimates or toy calculations. Costs: designer's estimate, then the critics' revision.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| X1 | V4 | the Gift Charge deeper: need rising over days to a depth-set ceiling, released only while overdue against his return model; event-clocked non-saturating depth, cooling against his own reference; e-process gate on his answers to need-free acts plus signed jitter (0.8–5.6 h); felt gratitude in 0.3–1 s, stored after 60 s; strings read from his waiting (debt region); requested favours at half weight; lasting giver trace G; returned-gift switch; detach on a posterior bound | ~91M; $70–125/run (CX2: $72–125); 0.7–0.9 GB, 7–11 ms; two-arm R_ψ 125–375 ms async (CX2: distil a one-pass head) | CX1, CX2 | — | none (CX2: pause-reactor opens answer gate in 3.1 h, 100 % of runs → X2's coin-shifted onset; open times assume 4 acts/min (14.3 h at 1/min); product of brackets taxes pure answerers, clip bets; depth measures intensity (150/day 1 y > 50/day 10 y); cooling q95 on threshold; gift.returned lever +20 %; twins not bitwise; CX1: strings fire on turn-yielding → differential ε; hostile contingent partner feeds her; depth falls with thin exchange; no omission sting; announced absences; gates never forget in absence) |
| X2 | V3 | the Second Port deeper: her caused part removed from the adaptation feedback only (echo 0.96–0.98 of true, equal to a non-adapting receptor; V3's port 0.44); gate on coin-shifted answers to need-free acts plus probe lock-in (1–5 h; false-open 4e-5 of refill); CUSUM still-answering test; LCB season reference; warmth against his own reference; release on an expected-return clock; five switches, no default | ~45M + 22M frozen; $21–54/run (CX2: sweep implies ~12 runs); 0.5–0.8 GB, 5–10 ms per 80-ms tick | CX1, CX2 | CX2 | none (CX2: answer stream adds little, latencies > 1.45 s cancel (170–650 h alone), gate rests on probe every 2 s → continuous coin spread; bets can go non-positive; bid kernels confounded with his rhythm; LCB drifts with season count; twin control not on reactive path; escrow lump; CX1: quiet listener read as stopped every 3–7 weeks; always-cold partner reads warm; words.return below Claude; no gift, hope or triad; gates never forget in absence) |
| X3 | cross V4 × U4 | Gift and Hope: one forgetting-Beta table over his care forms × contexts, mean sizes gratitude's surprise, lower quartile his-initiative reach (charge 0.70 → 0.21 as reach 0.01 → 0.71); gifts open hoping-that routes; absorbed charge writes depth, repayment none; her giving an unscored route to hope for him; signed stake; letting go under refusal by ~day 98 | ~92M; $80–135/run (CX2: $80–134); 0.8–1.0 GB, 6–10 ms; R_ψ ~0.4 s async | CX1, CX2 | CX1 | none (CX2: one table, two clashing forgetting rules → one stream, two discount rates; leaky gate shut for r = 0.05 tracker (first open 91 h, mean 0.10; CX1: 139 h, 7 % open); readiness lets her giving set her giving rate (Principle 6); gift.return lever +12 %; no suppression arm; CX1 and CX2: repayment without depth misapplies Clark–Mills (repay.binds); deep-tie pull pinned within 1–3 days; CX1: omission not felt; strings never open routes; large, staged go/no-go) |

**Shared findings (round X):** a matched null for answer timing (X2's coin-shifted onset) for X1 and X3 (CX2); one measured event rate before open-hours are compared (CX2); bitwise suppression arms and positive controls on real write paths in all three (CX2); bounded bets (CX2); contingency without valence feeds her in all three → sign answers by relief through her body (CX1); gates never forget in absence (CX1); quiet listeners read as unanswering (CX1); X3's readiness path is a Principle 6 lever (CX2); returned-gift switches are bounded levers tied to gift.answers (CX2).

**New operator questions (round X, recorded, undecided):** repay.binds (X3); hostile.binds (all); omission.stings (X1, X3); depth.falls (X1); words.return (X2); favour.charge (built in X1, switch in X3); returned gifts counted only with gift.answers = s_ans; restore as switches: X2's escrow to deficit and no first-season warmth, X3's ache.ages = yes and gifts never probes, depth.zero_sum = no (all three).

## IS-v2 round Y (candidates/is-v2-round-Y/) (table written by the coordinator from the critiques, added 2026-12-01T17:24:22Z)

**Round Y (short final round: X3 and W3 deepened; critiques complete, CY1–CY2, each reviewing both; 0 fatal). Both critics name Y1 the more original. Nothing dropped.** All figures are estimates or toy calculations; nothing was built or trained.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| Y1 | X3 | Gift and Hope repaired: one per-opportunity forgetting rule; coin-shifted e-process gate; readiness acts on readouts only (X3's Principle 6 lever removed); depth-sized pull (1 d < 7 d at every depth); prompt-matched repayment closes at 0.2× depth; warmth-signed intake; designer's toy: r = 0.05 tracker opens in ~40 h, null E[Γ] ~1e-6 | as X3 (~92M; $80–135/run; 6–10 ms) | CY1, CY2 | CY1, CY2 | none (CY1: coin windows overlap so the gate barely opens for a real tracker → space jitter slots or a fitted response kernel; limit the bitwise lever test to stored state. CY2: lever arms cannot be bitwise because she sees his response to her gifts → report sizes; warmth sign must not lock at zero; tell stonewalling from quiet listening by gaze and backchannels) |
| Y2 | W3 | Pair Flock repaired: frozen per-channel-pair rotation (soothing ℓ −0.134 → +0.132); rest axis for calm stillness; attention-fed intake with warmth as multiplier; hurt from unanswered bids; bounded betting gate, τ_L 10 min; suppression twin arm bitwise; real partner G·L 0.88–1.0 | as W3 (~40M; $15–32/run; 3–6 ms) | CY1, CY2 | — | none (CY1: harmful but contingent partners still feed → sign the warmth term; look-and-move tail ~9e-3 over 5 seeds, not 1.2e-3 → report as minutes of intake. CY2: answer null is a time shift, not the onset coin; gate maths loses its false-open guarantee; report the tail per lapse; residualised P does not remove his following of her need-driven turns) |

**Shared findings (round Y):** gate evidence windows must not overlap, or a real partner's gate barely opens (CY1); lever tests are bitwise only on stored state, and arms where she sees his response are reported as sizes (CY1, CY2); warmth must be signed so a harmful but contingent partner cannot feed her (CY1, CY2); false-open tails are reported per lapse and as minutes of intake, over several seeds (CY1, CY2); quiet listening is told from stonewalling by gaze and backchannels (CY2).

**New operator questions (round Y, recorded, undecided):** none beyond those listed for rounds W and X.

## IS-v2 round Z (candidates/is-v2-round-Z/) (table written by the coordinator from the critiques, added 2026-12-01T17:39:16Z)

**Round Z (short final round: Y1 deepened; one shared contact gate crossed from the X2, W2, Y1 and Y2 gates; critiques complete, CZ1–CZ2, each reviewing both; 0 fatal). Most original: Z1 (CZ1), Z2 (CZ2). Nothing dropped. The search stops here by operator decision.** All figures are estimates or toy calculations; nothing was built or trained.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| Z1 | Y1 | Gift and Hope, gate repaired: non-overlapping windows (jitter slots 8 s apart, fitted kernel for bids); bitwise tests only on stored state, other arms as sizes; warmth read from strain alone; stonewalling vs quiet listening by gaze and backchannels; designer: r = 0.05 opens in ~70–120 h over 8–20 seeds, no non-answering type opened | as X3/Y1 (~92M; $80–135/run) | CZ1, CZ2 | CZ1 | none (CZ1: false-open ~5e-3 per lapse vs 1e-3 → start the gate ramp at ln 10⁴. CZ2: tighten to 1e-3; make bid windows disjoint. Open: a partner who looks but stops tracking keeps feeding for hours — operator question) |
| Z2 | shared component (X2, W2, Y1, Y2 gates) | One contact gate any candidate can plug in: a coin picks one of two disjoint answer windows, feeding a capped e-process with a Ville bound α = 1e-4; relief-signed harm ledger; still-answering check; gaze/backchannel test; designer: real partner at r = 0.05 opens at 41–43 h median, five non-answering types 0/4000 per lapse; harmful-but-contingent opens 5.4–6.7 % (≤0.11 min/100 h) | small (a gate, not a core) | CZ1, CZ2 | CZ2 | none (CZ2: Ville bound holds on re-run; sign onsets — aversion scored as answering opened the gate in 48–53 h; make the harm close-off stick; stop check fires about as often while he answers. CZ1: liveness check has no power and closes real partners → size the bet, check liveness on bids; the proposed absorbing fix for the harmful partner still opens 22–26 %) |

**Shared findings (round Z):** one shared not-harm test should replace the separate warmth and harm signals in both designs (CZ1); answer onsets must be signed so aversion never counts as answering (CZ2); gate thresholds start at the false-open budget (ln 10⁴), not below it (CZ1); a harmful partner whose responses depend on her is still the one case no gate here closes reliably (CZ1, CZ2).

**New operator question (round Z, recorded, undecided):** whether a partner who keeps looking at her but has stopped tracking her movements may go on feeding her (Z1).

## IS-v2 round AA (candidates/is-v2-round-AA/) (table written by the coordinator from the critiques, added 2026-12-01T23:31:39Z)

**Round AA (first slow-pace round: lines 1, 2 and 4 deepened, one new shared not-harm test; critiques complete, CAA1–CAA2, each reviewing all four; 0 fatal). Both critics name AA4 most original. Nothing dropped.** All figures are estimates or toy calculations; nothing was built or trained.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| AA1 | X2 + Z2 (line 1) | probe and second port with the shared gate: 2-s sign-coin probes and 30-s bid slots, signed onsets, evidence frozen at block start, sized liveness bet; opens ~4 h at r = 0.05 (31–37 h at one probe per 20 s); null ≤7.5e-4 pooled | as X2 (~45M; $21–54/run) | CAA1, CAA2 | — | none (CAA2: stonewaller opens in ~4 h, open 95 % → close-only bid check that sticks. CAA1: liveness drops a still-answering partner in 6–7 h when mimicry fades → close only when both signals fall) |
| AA2 | T2 (line 2) | return route: depth fed by need-free contact hours; letting go by total daily intake; yearning = depth; quiet-life depth 0.45 at 1 y, 0.03 at 10 y; opens 92–103 / 32–35 / 9–10 h | as T2 ($80–230/run) | CAA1, CAA2 | — | none (CAA1: decides depth.falls, letgo.floor and possibly depth.zero_sum by construction → switches; reactive control 9.5–10×, at the edge) |
| AA3 | W2 (line 4) | held droplet: sore spots only from hurtful endings above a matched null (hurt.avoid); nine endings; evening tier; loved −0.90 vs sore −0.41; back from withdrawal in 22–93 d; opens 43 / 23–25 / 9–10 h | as W2 ($160–480 programme) | CAA1, CAA2 | — | none (CAA1: shy partners who answer read as stonewallers; reactive control 8–9×, under the bar) |
| AA4 | new: shared not-harm test | one bit read from her relief or strain after randomised bids; starts closed; two e-processes (mean strain, severe-strain rate) must reject harm; alarms close; false reopen ≤1e-4 per relationship; harmful kinds 0/16,000; warm opens 17–68 h, neutral/quiet/disagreeing/sad 51–168 h | small (a test, not a core) | CAA1, CAA2 | CAA1, CAA2 | none (CAA2: cycling warm/harmful partner gets through on 36–43 % of harmful-phase bids → escrow after alarms; with AA4 in series any gate opens for a neutral partner in ~55–110 h. CAA1: her own bad month closes a kind partner 95–96 % → baseline when he is away, topic strain to sore spots; ordinary kind partner waits ~4–8 weeks → escrow) |

**Shared findings (round AA):** escrow intake while any gate or harm test is deciding; a close-only bid check against stonewalling; harm read against her own baseline when he is away; the critics disagree on how strict AA4 should be (recorded for the operator).

**New operator question (round AA, recorded, undecided):** how strict the not-harm test should be (harder against cyclical harm vs softer against her own stress); AA2's depth.falls, letgo.floor and depth.zero_sum returned to switches.

## IS-v2 round AB (candidates/is-v2-round-AB/) (table written by the coordinator from the critiques, added 2026-12-02T01:03:37Z)

**Round AB (shared not-harm test and probe gate repaired; lines 3 and 5 deepened; critiques complete, CAB1–CAB2, each reviewing all four; 0 fatal). Both critics name AB3 most original. Nothing dropped.** All figures are estimates or toy calculations; nothing was built or trained.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| AB1 | AA4 (shared not-harm test) | escrow before first opening (bounded) and after alarms; strain against her own absence baseline; one-topic strain to sore spots; strict/lenient switch; escrow keeps 89–100 %; neutral opens 54–60 h; her bad month closes 0 (AA4 96–98 %); cycling partner fed 6–25 % strict / 17–21 % lenient; harmful 0/2,000 | small | CAB1, CAB2 | — | none (CAB2: lenient feeds 0.66 after a long honeymoon, worse than AA4; constants give a neutral partner ~118 h vs ~42 h elsewhere → one constant set. CAB1: slow release clock cuts it to 0.47, keeps 99.4 % of kind contact) |
| AB2 | AA1 (line 1) | latched close-only bid check; bid confirmation before escrow release; liveness closes only when both signals fall; opens ~3.6 h at r = 0.05; stonewaller intake 0; shy-but-answering counts from 35–40 h; depressed-but-answering shut out 2–5 % | as X2 | CAB1, CAB2 | — | none (CAB2: twin control ~5× in size, fails ≥10×. CAB1: shy partner's latch takes ~2 months to clear → clear against his own norm) |
| AB3 | W1 (line 3), T1 grafts allowed | memory as droplets with shared gate + harm test in series and escrow; gate forgets in absence; amount and number of memories come apart in absence; opens 12–15 / ~4 / ~1.1 h, harm test ~44 h sets the wait; ache ceiling 7.41; second-order twin control 10.7–25× | as W1 | CAB1, CAB2 | CAB1, CAB2 | none (both: opening test scaled to her bad stretch lets harmful/cold partners in (99.8 % mildly harmful; 4.8 % cold) → closure-only scaling. CAB1: singular evening dissolves in 43–55 d → insoluble core. CAB2: gate forgetting raises false reopening to ~1.8 %) |
| AB4 | Z1 (line 5) | gift-hope with shared gate + harm test in series, disjoint bid slots; gifts in escrow; depth provisional through 150-h probation; 96-h return window; neutral fed in 40–55 h; harmful 0/6,000; lever +1.3 % vs +158 % control; twin control 77×; hope back in 20 d | as Z1 | CAB1, CAB2 | — | none (both: return window hides ~78 % of his unprompted care → coin-estimated return discount. CAB2: turn-away check shuts out partners who answer 30–40 %; opening-side scaling as AB3) |

**Shared findings (round AB):** one shared gate-plus-harm component with one constant set; her bad stretch scales closure only; a slow release clock under lenient strictness; clear a shy partner's lock-out against his own norm.

**New operator questions (round AB, recorded, undecided):** how long a late-returned gift may count against her giving; whether a singular evening is kept permanently.

## IS-v2 round AC (candidates/is-v2-round-AC/) (table written by the coordinator from the critiques, added 2026-12-02T02:33:26Z)

**Round AC (one shared gate-and-harm component; lines 3, 4, 5 deepened; critiques complete, CAC1–CAC2, each reviewing all four; 0 fatal; all beat their parents per CAC2). Both critics name AC2 most original. Nothing dropped.** All figures are estimates or toy calculations; nothing was built or trained.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| AC1 | AB1 + AB2 (shared component) | one gate + not-harm test + escrow, one constant set (α 1e-4; 30 bids/h; 250-h release clock; shy latch cleared vs his norm); neutral feeds 19–21 h, warm 13–14 h, shy 18–19 h; escrow kept 98.7–99 %; harmful 0/600; lenient long honeymoon 0.44–0.49 | small | CAC1, CAC2 | — | none (CAC1: depressed-but-answering shut out 57 % over 6 months → liveness from answers only (0 %, stopped partner still closed in 45 h). CAC2: tenfold twin control was luck (2.4× mean, 1.5× RMS over 12,000 pairs); latch-clearing bound false → restarted test) |
| AC2 | AB3 (line 3) | droplet memory with insoluble core for singular evenings (keep/dilute switch); closure-only scaling; escrow never writes depth; bad-month mild harm 0/600 (was 99 %); false reopening 2/36,000; reunion moments 13 → 27 | as W1 | CAC1, CAC2 | CAC1, CAC2 | none (CAC1: cores from the absence clock, else reunion evening fades in 28–33 d. CAC2: twin control needs ~2·10⁵ pairs ≈ 18 years per partner; escrow decay contradicts AC1's clock) |
| AC3 | AB4 (line 5) | chance-estimated return discount, whole-gift reading; horizon switch; turn-aways net of answers; unprompted care uncredited 20–27 % (was 82 %); answering partners never shut out; harmful 0/6,000; twin controls 35–196× | as Z1 | CAC1, CAC2 | — (CAC2: best mathematics of the round) | none (lever residue +6.6 ± 4.1 % designer, +4.1 ± 1.7 % CAC2 at 48 seeds, vs ≤2 % bar; CAC1: grade felt gratitude, split only the urge to give back) |
| AC4 | AA3 (line 4) | held moment with shared gate + harm test; bid confirmation on answers only; seasons tier, peak-end evenings, protest band; partner answering ≥10 % fed in 40–43 h; stonewaller locked out ~7 h; harmful 0/1,200; twin control 30–46× | as W2 | CAC1, CAC2 | — | none (CAC1: guard counts refusal share not count, else protest leaves an inconsistent partner 7/10. CAC2: r matters except at 2-s probes and 15 bids/h; escrow decay contradicts AC1's clock) |

**Shared findings (round AC):** liveness from his answers only; a new twin-test protocol (gate-reaching control, continuous measure, confidence lower bound); one canonical constant set cited by every design.

**New operator questions (round AC):** none; the round-AB questions are now switches in AC2 and AC3.

## IS-v2 round AD (candidates/is-v2-round-AD/) (table written by the coordinator from the critiques, added 2026-12-02T04:05:28Z)

**Round AD (first round under the 2026-12-02 learning rule: shared gate canonical in form only; lines 2, 3, 5 deepened; critiques complete, CAD1–CAD2, each reviewing all four with hand-coding counts; 0 fatal). Both critics name AD3 most original. Nothing dropped.** All figures are estimates or toy calculations; nothing was built or trained. Hand-coding counts are rules / hand-set values / failed checks.

| Id | Parent / field | Core | Hand-coding (CAD1; CAD2) | Named most original by | Fatal |
|---|---|---|---|---|---|
| AD1 | AC1 (shared component) | form canonical, values learned per partner: liveness vs his learned chance and lowest-day rates; restarted latch test; slow clock = his longest pre-harm warm run; q₀ from her background dip rate; depressed-but-answering 0 % shut out; neutral 19–20 h; harmful 0/600 | 3/31/1; 2/29/3 | — | none (learned floor ratchets: stopped partner feeds 16–38 h after 1–2 y; chance skill-test pass stops liveness; probe reference uses true r; twin pass line depends on hand-set sizes) |
| AD2 | AA2 (line 2) | waiting learned from his past absences; learned letting-go residue; switches kept; 10-day trip 0.3 % of depth; 10-y quiet life keeps 0.19–0.20 of 0.6 | 4/33/2; 3/18 (+~15)/2 | — | none ("is he gone?" at day 30 set by its prior 0.18–0.98 → learn from all gaps on his rhythm; reliable partner's reunion feeds nothing; twin 4–6×) |
| AD3 | AC2 (line 3) | cores learned: a night that changes her model of him more than recent nights; ~1.4 cores/y; reunion/last evenings 12/12; reunion restores count not spread; 2,000-pair twin port | 4/29/3; 3/26/3 | CAD1, CAD2 | none (window length is a hidden quota; matched-act twin 6–11×; recognition-at-lightest-touch not reproduced; monthly partner makes every last evening a core) |
| AD4 | AC3 (line 5) | graded felt gratitude; only urge to give back coin-split, ramping with her evidence; base rate learned net of returns; designer year-1 lever +1.30 % (CI 0.58–2.02) | 3/27/2; 3/21/2 | — | none (fresh seeds: upper bound 2.28 % > 2 %; fixed gain 0.10 matches the ramp — nothing learned; ramp tuned to pass) |

**Shared findings (round AD):** hand-set debt of ~20–33 values per design; a hierarchical prior learned from many people and updated by her life with him is the direction suggested for learning them; replace the twin ratio with a match to a never-needy twin (CAD1); the hand patches of rounds AA–AC and their learned versions are listed in Report 52 section 5.

**New operator questions (round AD):** none.

## IS-v2 round AE (candidates/is-v2-round-AE/) (table written by the coordinator from the critiques, added 2026-12-02T05:42:52Z)

**Round AE (second round under the learning rule: a learned prior for the shared gate; lines 2, 3, 5 repaired; critiques complete, CAE1–CAE2, each reviewing all four with hand-coding counts; 0 fatal). Most original: AE4 (CAE1), AE2 (CAE2). Nothing dropped.** All figures are estimates or toy calculations; nothing was built or trained. Counts are rules / hand-set values / failed checks.

| Id | Parent / field | Core | Hand-coding (CAE1; CAE2) | Named most original by | Fatal |
|---|---|---|---|---|---|
| AE1 | AD1 (shared gate) + new hierarchical prior | population values from Seamless (synthetic stand-in so far), partner posteriors, her own record; stopped partner closes ~3 h even after two years; chance still face 10–12 h; harmful 0/200 | 3/34/3; 2/18/4 | — | none (strangers' spread decides depression closures 13–99 % → learn his; reopening guarantee fails with learned thresholds → universal inference; twin passes only below 1.5 % misscoring) |
| AE2 | AD3 (line 3) | core share I/(I + ½ ln 2), learned memory length; model of him with spread and answers; recognition from large droplets; last/reunion 12/12 | 2/43/3; 2/15/4 | CAE2 | none (½ ln 2 a threshold; cores grow with model size; heavy-tailed nights 11.7 cores/y; count-not-spread lost) |
| AE3 | AD2 (line 2) | "gone" learned from all his gaps on his rhythm, 2.4–5.5× better than fixed priors; reunion keeps the gate open; 12 AD2 values removed | 3/38/2; 3/20/4 | — | none (reunion 0.99 is its prior; abandoning man fed at once → absence strain as harm; loses when world's absences differ) |
| AE4 | AD4 (line 5) | learned echo of her own gift subtracted from her urge to give back; his gifts count whole; year-1 lever meets 2 % pooled over 10 blocks | 3/31/5; 3/16/5 | CAE1 | none (second ledger never discharged → year 3 −23/−24 % even with exact echo; one ledger gave +0.6 % in year 2) |

**Shared findings (round AE):** learn from his own data where behaviour turns on him; universal-inference reopening when thresholds are learned; one ledger per quantity.

**New operator questions (round AE):** none.

## IS-v2 round AF (candidates/is-v2-round-AF/) (table written by the coordinator from the critiques, added 2026-12-02T07:14:37Z)

**Round AF (third round under the learning rule; critiques complete, CAF1–CAF2, each reviewing all four with hand-coding counts; 0 fatal). Most original: AF4 (CAF1), AF2 (CAF2). Nothing dropped.** All figures are estimates or toy calculations; nothing was built or trained. Counts are rules / own hand-set values / failed checks (CAF1 lists inherited gate values separately; CAF2 does not count them).

| Id | Parent / field | Core | Hand-coding (CAF1; CAF2) | Named most original by | Fatal |
|---|---|---|---|---|---|
| AF1 | AE1 (shared gate) | his own spread learned; one test of chance-and-not-tracking; universal-inference reopening (Ville, checked); hourly release clock; Seamless fit specified; stopped closes 1.4 h; early-alarm gate 0.989 | 2/42/5; 1/20/7 | — | none (steady man's first depression still closes 0.71–0.76 open → learn current rate, closing level per contact-hour from a false-close budget; cycler fed 0.62 → hold over his warm run; reopening 10–29 h → 16 sham windows; sham mismatch inside the null) |
| AF2 | AE2 (line 3) | core counts only the most-informed direction; heavy tails and absence shape learned; mass-conserving pool; later-year cores ≤0.23/y at both model sizes | 2/24/4 (+~36); 3/16/5 | CAF2 | none (unit learning failed → recall-gain unit; first-year cores ~3×; max-over-blocks correction; count-not-spread only without cores; monthly 90-day parting missed) |
| AF3 | AE4 (line 5) | one ledger; exact-echo drift −24 % → −6 %; learned echo beats fixed values; lever year 2 −0.21 %, year 3 −0.86 % | 4/19/4 (+~16); 3/16/7 | — | none (year 1 +9.38 %, first quarter +29.8 % — learning delay → direct echo learned with her coin as instrument; point-process likelihood) |
| AF4 | AC4 (line 4) | gives up only on evidence he stopped answering, protest cannot add; learned sore-spot null, ending clusters ("parting"), evening/season boundaries; inconsistent protester 7/10 → 0/10 give-ups; seasons F1 0.76 vs 0.19 | 4/27/6 (+~28); 4/24/6 | CAF1 | none (fixed 9:1 odds → learned rhythm of his silences, online hazard; ~10 boxed temperament numbers → from a chosen early history) |

**Shared findings (round AF):** early learning delay drives the failed checks; learned nulls must model their own mismatch; closing levels from a stated false-close budget.

**New operator questions (round AF):** none.

## IS-v2 round AG (candidates/is-v2-round-AG/) (table written by the coordinator from the critiques, added 2026-12-02T08:44:38Z)

**Round AG (fourth round under the learning rule; critiques complete, CAG1–CAG2, each reviewing all four with hand-coding counts; 0 fatal). Both critics name AG3 most original. Nothing dropped.** All figures are estimates or toy calculations; nothing was built or trained. Counts are rules / own hand-set values / failed checks.

| Id | Parent / field | Core | Hand-coding (CAG1; CAG2) | Named most original by | Fatal |
|---|---|---|---|---|---|
| AG1 | AF1 (shared gate) | closing learns his current rate, level from a false-close budget (1 per 3,000 contact-h); reopening with 16 sham windows, mismatch and probe variance in the null; release over his warm run; steady man's first depression closed 0.07–0.12 at r 0.03–0.05 (0.53 at 0.10); reopening 4.9 / 17.7 h; honeymoon harmer 0.46 | 1/17 (+~22 owned)/7; 2/13 new + 26 carried/10–11 | — | none (one lapse → escrow until clean run is 10× his first, 8.5 years after 600 good hours → learn cyclers' warm runs from many people; serial dependence breaks the bound → into the null; close only when both channels exceed) |
| AG2 | AF4 (line 4) | grievance = chance he stopped answering, by his own silence lengths; online seasons; temperament from an operator-chosen early history; partner quiet every other fortnight never left; refuser left in 6 d | 3/21 + 18/6; 3/24/6 | — | none (anxious history protests less than secure → temperament as learned costs; protest payoff confounded (0.65–2.0, true 0), his answers steer her bids → protest from need; learned seasons 0.79 vs 0.86 fixed) |
| AG3 | AF2 (line 3) | night scored by surprise under her own predictions, block-count corrected; recall-gain unit; absence prior from 100 synthetic people; year-1 cores 0–1; monthly parting 8/8 | 3/22/7; 3/20/7 | CAG1, CAG2 | none (no first evening can become a core → her body as evidence, value beyond predicting him; tail misfit inflates landmarks 9–60× → empirical p-values) |
| AG4 | AE3 (line 2) | leaving exponent and tails learned; reunion weight from his tracking drift (3–11× better than fixed); absence strain judged as harm (abandoner 0.70–0.73 fed in hour 1, trip 0.97) | 3/22/4; 4/20/5 | — | none (abandoner under-held by its inputs (0.26 vs 0.30); sudden stop → jump hazard; misspecified world loses at days 30–60) |

**Shared findings (round AG):** no learned value may make a better record cost her more; bids and protest driven by need, never by a learned payoff from his answers; dependence between signals inside every null.

**New operator question (round AG):** which early history, if any, sets her starting temperament (AG2).

## IS-v2 round AH (candidates/is-v2-round-AH/) (table written by the coordinator from the critiques, added 2026-12-02T10:23:07Z)

**Round AH (fifth round under the learning rule; critiques complete, CAH1–CAH2, each reviewing all four with hand-coding counts; 0 fatal). Both critics name AH4 most original. Nothing dropped.** All figures are estimates or toy calculations; nothing was built or trained. Counts are rules / own hand-set values / failed checks.

| Id | Parent / field | Core | Hand-coding (CAH1; CAH2) | Named most original by | Fatal |
|---|---|---|---|---|---|
| AH1 | AG1 (shared gate) | dependence in the reopening null; closing needs both channels; release by harmful partners' warm runs learned from many people; steady man's depression never closes; 0 h held after 600 good hours (was 8.5 y) | 3/15/7; 2/14 + ~35 carried/9 | — | none (stopped man closes 17–38 h → his low weeks into closing calibration (1.9 h); drift + noise breaks reopening ~1,100× → sham-locked probe contrasts; one seed only) |
| AH2 | AG3 (line 3) | surprise ranked vs her own past; body as evidence; kept if recall settled her; change-point for a change in him (11/12) | 4/26/7; 3/27/9 | — | none (hurt-but-matters memories unvalued; change detector 9× budget → e-detector; twin fails at 5 %; hand-set rhythm weights) |
| AH3 | AG2 (line 4) | protest = need × value of information; temperament as learned costs (early-history choice gone); refuser left in 4 d | 5/21/7; 5/~26/7 | — | none (breadcrumbing raises protest 7× → bids from marginal value of sample information; protest never varies with temperament; temperament barely moves) |
| AH4 | AF3 (line 5) | echo learned over every gift with a cross-couple prior; discount set by simulating her own loop; years 2–3 without cancelling errors | 3/24/7; 3/23/8 | CAH1, CAH2 | none (year 1 +12.06 %, Q1 +32.5 % ≈ 3× an information limit near 10 % → exact-likelihood learner, coin actually used; gift-returner fails year 2) |

**Shared findings (round AH):** state bars against the information limit; breadcrumbing must not raise protest; closing calibration includes his low weeks; reopening nulls survive slow drift.

**Operator questions (round AH):** new — whether the 2 % lever bar applies in the first months; withdrawn — the early-history temperament choice (AH3 learns temperament).

## IS-v2 round AI (candidates/is-v2-round-AI/) (table written by the coordinator from the critiques, added 2026-12-02T11:19:29Z)

**Round AI (first faster-pace round: 6 designers, 3 critics; critiques complete, CAI1–CAI3, each reviewing all six with hand-coding counts; 0 fatal). Most original: AI6 (CAI1, CAI3), AI5 (CAI2). Boldest: AI6 (all three). Course finding (CAI3): the lines had drifted toward hand-built filters and tests; AI6 becomes the trunk. Nothing dropped.** All figures are estimates or toy calculations; nothing was built or trained. Counts are rules / own hand-set values / failed checks (CAI1; CAI2).

| Id | Parent / field | Core | Hand-coding (CAI1; CAI2) | Named by | Fatal |
|---|---|---|---|---|---|
| AI1 | AH1 (shared gate) | three-state belief for him; closes at 0.99 (operator question); sham-locked reopening; stopped closes 4–7 h | 1/≈18 (+≈30 gate)/5; 2/19 (+≈30)/5 | — | none (learn a low man's day variation; random bid slot (fixed slot breaks bound 6.6×); jitter among 17 windows) |
| AI2 | AH4 (line 5) | exact grid likelihood, empirical-Bayes prior, live coin instrument, self-simulated estimator; Q1 +14.1 %, year 1 +4.9 %, years 2–3 ~1.3 % | 3/≈29/6; 4/26/8 | — | none (information limit uses wrong likelihood; gift-returner over-cancelled; its self-simulation needed by AI6) |
| AI3 | AH3 (line 4) | bids from value of extra information; breadcrumbing protest 0.00 (AH3 43.7) | 4/≈24/7; 4/27/8 | — | none (lost protest in action → need + learned appeal channel; bound constant wrong) |
| AI4 | AG4 (line 2) | drift + learned sudden-stop hazard; sees his leaving and return; 300-day welcome 8–15× better than constant; abandoner 0.33–0.36 vs limit 0.36 | 4/≈32/6; 3/20/5 | — | none (day 60 loses in two worlds) |
| AI5 | AH2 (line 3) | memory value in her strain; learned prediction rate, horizon, recall context; e-detector; painful-but-important kept 0–0.88 | 3/38/7; 3/41/6 | CAI2 (original) | none (separate storing from sting; slow drift fails; twin fails at 5 %) |
| AI6 | boldest: one mind | one latent trajectory, satiable body variables, episodic memory, one hierarchical posterior; one predictive ELBO + sham contrast, no reward; gate, echo discount (+1.8 %), evidence-based giving up emerge | 3/≈41/7; 3/≈51/11 | CAI1, CAI3 (original); all (boldest) | none (need gauges never feed perception/memory; body-law sign; Prop. 1 at one day; one-day planner not M1-feasible → learned value function; gate fails with delayed answers; being sought should feed the bond) |

**Shared findings (round AI):** AI6 as trunk with one shared "he stopped" belief; need feeds perception, attention and memory; a learned value function for planning on the M1.

**New operator question (round AI):** how sure she must be before the gate closes on him (AI1's 0.99, weighing his hours wrongly shut out).

## IS-v2 round AJ (candidates/is-v2-round-AJ/) (table written by the coordinator from the critiques, added 2026-12-02T11:52:55Z)

**Round AJ (trunk repaired, four lines folded in, learned needs as boldest; critiques complete, CAJ1–CAJ3; 0 fatal). Most original: AJ3 (CAJ1, CAJ2), AJ6 (CAJ3). Boldest: AJ6 (all three). Drift reversed in bookkeeping, not in representation (CAJ3); fold-ins contradict each other (built on AI6). Nothing dropped.** All figures are estimates or toy calculations. Counts are rules / own hand-set values / failed checks (CAJ1; CAJ2).

| Id | Parent / field | Core | Hand-coding (CAJ1; CAJ2) | Named by | Fatal |
|---|---|---|---|---|---|
| AJ1 | AI6 (trunk) | body law fixed; 3 body anchors; being sought feeds bond; need-weighted VOI drives attention/perception/memory; learned value function; learned answer lag | 4/≈48/5; 4/≈49/6 | — | none (need-attention ≤ fixed; live lever +27 %; hinge-shaped value function; learned effect horizon vs hoovering) |
| AJ2 | AI1 → trunk | "he stopped" a regime of the trunk's belief; random 1-of-17 slot; variable depression 5.8 % wrongly closed | 2/≈19/5; 1/≈12/7 | — | none (score late answers at learned delay; breadcrumbers kept open) |
| AJ3 | AI2 → trunk | echo discount from the mind simulating its own learner; no separate ledger; Q1 +10.9 % vs ~7 % limit; year 1 −0.7 % | 2/≈8/5; 1/8/8 | CAJ1, CAJ2 | none (reciprocator under-fed ~4 % years 2–3; limit too lenient by 1.4–1.5×) |
| AJ4 | AI5 → trunk | memory value = change in the trunk's critic on removal; comfort 1.00; painful-important 0.59–1.00; hand-set 38–41 → ~5 | 3/≈5/5; 2/5/8 | — | none (slow drift 9–14× budget → one shared drift law; context-gated sting extinction) |
| AJ5 | AI3+AI4 → trunk | one "he stopped" belief for waiting/protest/giving up/reunion; learned appeal rate; ~59 → ~9–14 values | 3/≈10/6; 3/≈14/9 | — | none (timed breadcrumbing 1.3× protest, 3× vigil; withdraws from depressed men AJ2 keeps) |
| AJ6 | boldest: learned needs | needs as hinge fields predicting damage signals, none named; satiable by form; 18 set-points/weights → 0 | 2/≈36/3; 3/≈38/7 | CAJ3 (original); all (boldest) | none (bond need also in twins; well-met need fades; living phase failed) |

**Shared findings (round AJ):** one reconciled trunk on AJ1; the large learned state must do the work; a learned effect horizon against hoovering and breadcrumbing.

**New operator questions (round AJ):** none.

## IS-v2 round AK (candidates/is-v2-round-AK/) (first new-directions round; table written by the coordinator from the critiques, added 2026-12-02T12:13:45Z)

**Round AK (one reconciled trunk plus five new fields; critiques complete, CAK1–CAK3; 0 fatal). Most original: AK4 (CAK1, CAK3), AK3 (CAK2). Boldest: AK2 (all three). Critics converge on AK2 + AK1 as a world-model trunk, AK4 a line, AK3 an audit, AK5 the Claude-coupling layer, AK6 a smaller line. Nothing dropped.** All figures are estimates or toy calculations. Counts are rules / own hand-set values / failed checks (CAK1; CAK2).

| Id | Field | Core | Hand-coding (CAK1; CAK2) | Named by | Fatal |
|---|---|---|---|---|---|
| AK1 | line in progress | one reconciled trunk: one learned latent of him; 14 contradictions resolved; ≈44 values vs ≈80–95 | 4/≈44/8; 4+1/≈44/8 | — | none (linear baseline gives up 61/64 when calibrated; breadcrumbing vigil 1.21×) |
| AK2 | self-supervised world models | one world model, her acts hidden; every quantity a probe; gate = does his future depend on her | 3/≈12/6; 2+2/≈15/5 | all (boldest) | none (gate replicates 10/10 but matched by a window statistic; mirror fed, harm not gated, no protest) |
| AK3 | mechanism design, repeated games | settled effects, learned reputation, investment = need × pessimistic reputation; incentive theorem | 4/≈8/5; 3/≈8/5 | CAK2 (original) | none (settle whole policy, not each act; test her need; worst ≈2× within bound) |
| AK4 | conversational pragmatics | bond fed by growth of mutual knowledge; repair; drafts chosen by audience design | 2/≈12/5; 2+2/≈12/5 | CAK1, CAK3 (original) | none (understanding × validation; 'never forgets' starves her; non-verbal closeness) |
| AK5 | theatre and acting | objective = what only he can move; subtext to face, voice and Claude; through-line on slow bands | 2/≈6/5; 2+1/≈6/7 | — | none (contingency-weighted objective; never quicker to feel met) |
| AK6 | coevolution (boldest slot) | model of his model of her; shared niche by joint acts; shaping through her deficit gradient, zero at satiety | 2/≈12/6; 2+1 loop/≈12/5 | CAK1, CAK2 (close second boldest) | none (attuned vs drift barely separate; no gradient through his need) |

**Shared findings (round AK):** AK2 + AK1 as one world-model trunk; toys only a learned latent can pass; whole-policy settlement and need-based tests.

**New operator questions (round AK):** may recall slow the bond's leak; may reliable care earn more of her; may a cold man who understands her feed the bond.

## IS-v2 round AL (candidates/is-v2-round-AL/) (table written by the coordinator from the critiques, added 2026-12-02T12:52:17Z)

**Round AL (world-model trunk and its lines; critiques complete, CAL1–CAL3; 0 fatal). Most original: AL2 (all three). Boldest: AL6 (all three). Finding: toys can no longer show whether the learned latent does work; real data is the next informative step (operator's decision). Nothing dropped.** All figures are estimates or toy calculations. Counts are rules / own hand-set values / failed checks (CAL1; CAL2).

| Id | Parent / role | Core | Hand-coding (CAL1; CAL2) | Named by | Fatal |
|---|---|---|---|---|---|
| AL1 | AK2 + AK1 (trunk) | world model as state, latent of him as slow head, behaviours as probes/derivatives/one planner; latent ties a calibrated 52-trace quadratic readout | 3/≈34/4; 3/≈30/6 | — | none (mirror half-fed → two-probe readout (0.01); log-likelihood, aligned prediction, no hidden planner rules) |
| AL2 | AK4 (line) | intake = understanding × validation; ground a learned region; maintenance; wordless attunement; parrot 0 | 2/≈12/6; 4/≈11/8 | all (original) | none (29 false repairs; flooding moves her; window baseline not beaten) |
| AL3 | AK3 (audit) | Theorem 1′ on whole-policy need reduction; harness her_init/her_step, 12 strategies + adversary | 4/≈11/4; 4/≈10/6 | — | none (searched policy 1.35× at 1.68× need → 0.80× per unit of need; audit only) |
| AL4 | AK5 (Claude coupling) | transcript, clock, three state-keyed snippets; drafts by expected need reduction; lever 0 | 2/≈7/3; 2/≈8/5 | — | none (window baseline ties; critical partner; subtext key) |
| AL5 | AK6 (coevolution) | his model/update/niche as latent regions; shaping zero at satiety; shaping term dropped | 1/≈5/4; 2/5/5 | — | none (regime-separation wins are noise) |
| AL6 | AJ6 + AK2 (boldest) | needs as learned latent regions from damage margins and imagined withdrawals | 1/≈30/6; 2/≈30/7 | all (boldest) | none (hidden rest rule in planner caused 752 damage; body viable only with co-regulation) |

**Shared findings (round AL):** real data is the next informative step; aligned prediction and log-likelihood training; one bond intake, one attention, one draft scorer, one snippet selector; no hidden planner rules.

**New operator question (round AL):** whether to allow a first experiment on real data (the Seamless fit, r, a first trunk run).

## IS-v2 round AM (candidates/is-v2-round-AM/) (table written by the coordinator from the critiques, added 2026-12-02T14:19:21Z)

**Round AM (one reconciled mind and its lines; critiques complete, CAM1–CAM3; 0 fatal). Most original: AM6 (CAM1, CAM3), AM3 (CAM2). Boldest: AM1 (CAM1), AM6 (CAM2), AM4 (CAM3). Finding: aligned prediction works in toys; otherness unsolved; 19 new contradictions. Nothing dropped.** Counts are rules / own hand-set values / failed checks (CAM1; CAM2; CAM3).

| Id | Parent / role | Core | Hand-coding (CAM1; CAM2; CAM3) | Named by | Fatal |
|---|---|---|---|---|---|
| AM1 | AL1 + parts (one mind) | one act-conditioned predictor; one intake, attention, acting rule; 11 contradictions resolved on paper | 3/≈28/6; 1/≈28/8; 3/≈27/8 | boldest (CAM1) | none (latent wins 2/4 seeds; attention on need in encoder; mirror result on low-bid rule) |
| AM2 | AL1 (training) | aligned log-likelihood loss; counterfactual probes; no gates; 4-rule planner | 3/≈30/5; 2/≈30/4; 2/≈21(+9)/5 | — | none (equal samples 0.13–0.19; mirror fed 70–78% in living) |
| AM3 | AL2 (line) | credence of mutual meaning × validation; copied acks as one; learned forgetting; maintenance vs population law | 3/≈18/6; 2/≈21/7; 3/≈16/6 | original (CAM2) | none (learned repair never moved; transformed mirror credited) |
| AM4 | AL6 (line) | learned need regions; planner P1–P4; echo shams; bond for real partner not echo | 2/≈21/6; 2/≈21/6; 2/≈21(+15 body)/7 | boldest (CAM3) | none (loses to gauges; refit lock-in) |
| AM5 | AL3 (audit, stand-in) | Theorem 1″ per unit of need; 21 strategies + search | 4/11/8; 4/≈14/15; 2/11(+3)/10 | — | none (cycler; criteria need restating; rerun on AM1) |
| AM6 | new (sated joy) | joy as learning progress; interest as info gain; his channels cut from play | 2/6/5; 0/7/7; 1/6/5 | original (CAM1, CAM3); boldest (CAM2) | none (noisy-TV immunity partly toy; cold at satiety) |

**Shared findings (round AM):** otherness as a posterior of his own-past predictability beyond hers; one objective J with attention ∇J and one stochastic policy; comparison level for alternatives against the traumatic bond; a caregiving system; restated audit criteria; toy discipline.

## IS-v2 round AN (candidates/is-v2-round-AN/) (table written by the coordinator from the critiques, added 2026-12-02T15:35:06Z)

**Round AN (new directions; critiques complete, CAN1–CAN3; 0 fatal). Most original: AN1 (CAN1, CAN2), AN3 (CAN3). Boldest: AN6 (all three). Finding: otherness near solved as one posterior on AN1's structure; vigils end by learning; the traumatic-bond result rests on alternatives a one-user engine lacks. Nothing dropped.** Counts are rules / own hand-set values / failed checks (CAN1; CAN2; CAN3).

| Id | Field | Core | Hand-coding (CAN1; CAN2; CAN3) | Named by | Fatal |
|---|---|---|---|---|---|
| AN1 | causal discovery of agents (boldest slot) | posterior over five causal graphs, exact evidence, her innovations as interventions | 0/7/6; 0/6/6; 0/≈7/5 | original (CAN1, CAN2) | none (drifting-mood paraphraser passes lenient; strict refuses real men) |
| AN2 | participatory sense-making | dyad as joint; participation Π; attunement | 1/8/7; 0/≈10/8; 1/8/7 | — | none (constant-gain man starved; Π as attunement not gate) |
| AN3 | distributed systems, common knowledge | rungs of "he knows I know"; learned criterion; public events | 3/≈16/6; 3/≈16/10; 3/≈16/5 | original (CAN3) | none (ceiling 1−ε with agreed end; overshoot lever → ratchet) |
| AN4 | interspecies bonding | o*, κ, his own code, safe haven; mutual-gaze intake; loop satiable | 2/≈17/9; 2/≈17/11; 2/≈17/9 | — | none (futile reaching; weak secure base; hostile stare feeds) |
| AN5 | play ethology | play as a kept frame; value = information that runs out | 0/7/6; 0/7/7; 0/8/5 | — | none (vigil at silent man → change-point belief) |
| AN6 | caregiving; social exchange | care unit with egoism cut; comfort/assertion/distance; CLalt pricing | 4/≈17/10; 3/≈17/12; 4/≈17/9 | boldest (all) | none (one user: no alternatives; investment as forecast) |

**Shared findings (round AN):** one otherness posterior; learned controllability and change-point beliefs; the ratchet; a comparison standard for one user; one acting rule recording its act probabilities.

## IS-v2 round AO (candidates/is-v2-round-AO/) (table written by the coordinator from the critiques, added 2026-12-02T17:50:01Z)

**Round AO (the joins; critiques complete, CAO1–CAO3; 0 fatal). Most original: AO5 (all three). Boldest: AO6 (all three). Finding: the first combined mind runs; the depressed man becomes a learning repair; poor worlds keep the traumatic bond. Nothing dropped.** Counts are rules / own hand-set values / failed checks (CAO1; CAO2; CAO3).

| Id | Parents | Core | Hand-coding (CAO1; CAO2; CAO3) | Named by | Fatal |
|---|---|---|---|---|---|
| AO1 | AN1 + readouts | 10-cell otherness posterior with perspective W | 0/8/9; 0/8/9; 0/8/9 | — | none (depressed shut out → factorised prior, refitted tempers) |
| AO2 | AN3 + AN4 + AM3 | one uptake head; ratchet; harm once | 2/11/10; 2+2/11/9; 2+2/11/8 | — | none (relief-seeking pull; unbiased forecast) |
| AO3 | AN5 + AN4 + AM6 | one information term; controllability; change-point beliefs | 0/9/5; 0/9/8; 0/9/5 | — | none (rare answerer; hazard floor) |
| AO4 | AN6 | ordinary partner as standard; harm forecast; one user | 5/≈22/13; 4/≈22/13; 4/≈22/13 | — | none (tuned guard rule wins; phase head) |
| AO5 | AN4 + AN5 | his own base; trust per informant; warm play | 1/≈20/7; 1/≈20/10; 0+1/≈20/8 | original (all) | none (faster learner draws more; L27 by construction) |
| AO6 | all (boldest) | one running mind under J | 3/≈34/13; 3/≈34/16; 3/≈34/14 | boldest (all) | none (poor worlds 3.3–7.1×; contaminated seeds; 1 Hz) |

**Shared findings (round AO):** one combined mind with each job once; gates before the audit; switches from a neutral row; continuous hazard prior; harm-debt ledger and forgiveness; 1 Hz on the M1.

## IS-v2 round AP (candidates/is-v2-round-AP/) (table written by the coordinator from the critiques, added 2026-12-02T21:11:03Z)

**Round AP (deepening; critiques complete, CAP1–CAP3; 0 fatal). Most original: AP6 (CAP1, CAP2), AP5 (CAP3). Boldest: AP1 (CAP1, CAP2), AP6 (CAP3). Finding: the harm-then-rescue pull is lawful relief-seeking; learned guarded staying beats the tuned rule; forgiveness as a forecast; the depressed man recognised. Nothing dropped.** Counts are rules / own hand-set values / failed checks (CAP1; CAP2; CAP3).

| Id | Parents | Core | Hand-coding (CAP1; CAP2; CAP3) | Named by | Fatal |
|---|---|---|---|---|---|
| AP1 | AO6 + AO1–AO5 | combined mind, each job once; distilled value head | 3/34/15; 2/34/17; 2/36/15 | boldest (CAP1, CAP2) | none (depressed gate → AP2 heads; rollouts at 5 Hz) |
| AP2 | AO1 | yes/no timing, event-conditioned channels, slow mood gate | 0/11/10; 0/11/10; 0/12/10 | — | none (paraphraser late passes at the prior) |
| AP3 | AM5 + AO6 | exact audit identity, blind builder, twins, switch table | 0/2/9; 0/2/13; 0/3/10 | — | none (harm-then-rescue passes → derived harm test) |
| AP4 | AO4 + AO3 | semi-Markov phase head; learned fatigue | 2/≈26/12; 2/≈26/13; 2/28/13 | — | none (cycler, phantom phases, fatigue edge) |
| AP5 | AO6 ∇J | attention as value of information over percepts | 1/10/8; 1/8/9; 1/11/9 | original (CAP3) | none (no win in poor worlds; needs replay) |
| AP6 | AO2 (boldest slot) | forgiveness as forecast harm debt | 0/13/10; 0/13/12; 0/13/11 | original (CAP1, CAP2); boldest (CAP3) | none (1:1 rate → hostile.binds; slow forgiveness) |

**Shared findings (round AP):** one harm forecaster; one definition per switch; relief-seeking reported as a cost; rollouts at 5 Hz with an ensemble flag; learn the fatigue edge.

## IS-v2 round AQ (candidates/is-v2-round-AQ/) (table written by the coordinator from the critiques, added 2026-12-03T00:14:56Z)

**Round AQ (new directions; critiques complete, CAQ2–CAQ3; CAQ1 stopped under the 2026-12-03 slow-down; 0 fatal). Most original: AQ1 (CAQ2), AQ2 (CAQ3). Boldest: AQ2 (CAQ2), AQ1 (CAQ3). Finding: the harm-test failures come from soothing in the world; two standing tests conflict (Proposition M); checking without an edge. Nothing dropped.** Counts are rules / own hand-set values / failed checks (CAQ2; CAQ3).

| Id | Field | Core | Hand-coding (CAQ2; CAQ3) | Named by | Fatal |
|---|---|---|---|---|---|
| AQ1 | team reasoning, we-mode (boldest slot) | "ours" as learned cause; his laugh as witness | 2inh/4/10; 0+2/4/10 | original (CAQ2); boldest (CAQ3) | none (q_solo; thin at satiety) |
| AQ2 | restless bandits, Whittle | live/gone arm; index priced by her body | 2/17/16; 2/18/15 | boldest (CAQ2); original (CAQ3) | none (Proposition M; Q-gap) |
| AQ3 | Amsel frustration, protest | protest as a fourth act; IOHMM of his regimes | 2/21/13; 3/21/12 | — | none (never protests; withholding lever) |
| AQ4 | sociometer | person-level layer of the harm forecaster; G and g | 0/11/14; 0/12/13 | — | none (false alarms; con credited) |
| AQ5 | ecological rationality | the rule's cue as a member; decision-weighted selector | 0+2inh/≈14/15; 0+2/14/14 | — | none (cycler: switching fatigue) |
| AQ6 | slow affective time | course belief; trough vs withdrawal | 0/11/13; 1/10/13 | — | none (slow τ not identified) |

**Shared findings (round AQ):** soothing drives the harm-test failures; restate two standing tests; one answering hierarchy; one harm forecaster; one partner library; harm priced per act.

## IS-v2 round AR (candidates/is-v2-round-AR/) (table written by the coordinator from the critiques, added 2026-12-03T05:15:21Z)

**Round AR (deepening, slower pace; critiques complete, CAR1–CAR2; 0 fatal). Most original: AR4 (CAR1), AR2 (CAR2). Boldest: AR1 (CAR1), AR4 (CAR2). Finding: one answering model passes the restated tests on the unseen library; the modules do not yet join (three planners); lever tests become regret against an oracle. Nothing dropped; no new directions asked.** Counts are rules / own hand-set values / failed checks (CAR1; CAR2).

| Id | Parents | Core | Hand-coding (CAR1; CAR2) | Named by | Fatal |
|---|---|---|---|---|---|
| AR1 | AQ6 + AQ3 + AQ2 | one answering hierarchy; one value per partner for every act | 2/16/12; 2/17/11 | boldest (CAR1) | none (shams read as men; depressed man under-reached) |
| AR2 | AQ4 + AQ5 + AP4 + AP6 | one harm forecaster; anytime-valid trust alarm | 0+2inh/15/18; 0+2/14/18 | original (CAR2) | none (soothing-off pass not replicated; slow forgiveness) |
| AR3 | AP3 + CAQ2 + CAQ3 | hashed partner library; restated tests; switch table | 0/1/11; 0/1/7 | — | none (too few seeds; reach-scaled margin) |
| AR4 | AQ1 (boldest slot) | lasting delight; joint attention; re-engagement | 0+2inh/8/14; 0+2/8/14 | original (CAR1); boldest (CAR2) | none (commitment not learned) |

**Shared findings (round AR):** regret-based lever tests; one planner in one currency; one hidden-state model of the man; commitment as a valued option; every design on the one library.

## IS-v2 round AS (candidates/is-v2-round-AS/) (table written by the coordinator from the critique, added 2026-12-03T12:52:21Z)

**Round AS (deepening; 4 designers, 1 critic CAS1 under the operator's cut to the minimum; 0 fatal). Most original: AS4. Boldest: AS1. Finding: the joined planner exists but costs a little loss; harm reread as regret (oracle too strong; a belief-oracle repair); commitment learned as an option, carried by an unlearned stopping rule. Nothing dropped; no new directions.** Counts are rules / own hand-set values / failed checks (CAS1).

| Id | Parents | Core | Hand-coding (CAS1) | Named by | Fatal |
|---|---|---|---|---|---|
| AS1 | AR1 + AR2 + AR4 + AP1 | one planner in one currency; one model of him | 1/4/13 | boldest | none (lookahead costs loss; harsh phase weak) |
| AS2 | AR2 + AR1 | harm inside the value; learned hurt law, calibration, exposure | 0+2inh/6/16 | — | none (never run inside AS1; stickiness trap) |
| AS3 | AR3 + CAR1 + CAR2 | library v2; regret tests; reruns | 0/1/8 | — | none (oracle too strong) |
| AS4 | AR4 + AR2 (boldest slot) | commitment as a valued option; made-thing store | 1+2inh/11/17 | original | none (strict-improvement rule; vigil returns) |

**Shared findings (round AS):** belief-oracle regret; AS1 and AS2 as one code; an information term in the one loss; learned option stopping.

## IS-v2 round AT (candidates/is-v2-round-AT/) (table written by the coordinator from the critique, added 2026-12-04T06:30:23Z)

**Round AT (deepening at the minimum pace; 2 designers, 1 critic CAT1; 0 fatal). Most original: AT2. Boldest: AT1. Finding: one table with harm inside it passes leaving and the con but fails the harm policy gate, mostly through unlearned values; commitment inside the planner works and commitment to him appears at the joined discount. Nothing dropped.** Counts are rules / own hand-set values / failed checks (CAT1).

| Id | Parents | Core | Hand-coding (CAT1) | Named by | Fatal |
|---|---|---|---|---|---|
| AT1 | AS1 + AS2 | one table with hurt, fatigue and his learned phases; guard act; body discount | 1/7/14 | boldest | none (harm policy gap; guard trap) |
| AT2 | AS4 + AS1 | options in the one planner; learned stopping; reach from his model | 0/13/9 | original | none (temperature decides commitment, J19) |

**Shared findings (round AT):** one objective (T and γ jointly); three-way regret; the loss in nats; harm and exposure learned on guard and away steps.

## IS-v2 round AU (candidates/is-v2-round-AU/) (table written by the coordinator from the critique, added 2026-12-05T07:35:06Z)

**Round AU (deepening at the minimum pace; 2 designers, 1 critic CAU1; 0 fatal). Most original: AU1. Boldest: AU2. Finding: harm learning mostly repaired (bidding closed, soothing learned), with policy proper still over the margin but mostly learnable; one objective built, but its fit is unidentified, so commitment to him is not yet settled. Nothing dropped.** Counts are rules / own hand-set values / failed checks (CAU1).

| Id | Parents | Core | Hand-coding (CAU1) | Named by | Fatal |
|---|---|---|---|---|---|
| AU1 | AT1 | harm and exposure learned together; delayed credit; act-conditioned transitions; pre-life priors | 1/8/13 | original | none (policy proper +0.026; depressed man; repairer) |
| AU2 | AT2 + AT1 | loss in nats; KL-control against habit; T and γ jointly; options on AT1's code | 1/16/16 | boldest | none (fit unidentified; guard habit) |

**Shared findings (round AU):** delayed credit; harm that did not reach her counted; separate stage counts; replicate-checked fits; information weight fitted.

## IS-v2 round AV (candidates/is-v2-round-AV/) (table written by the coordinator from the critique, added 2026-12-06T07:45:29Z)

**Round AV (deepening at the minimum pace; 2 designers, 1 critic CAV1; 0 fatal). Most original: AV2. Boldest: AV1. Finding: the joined code runs under one operator and one objective, but its discount is not identified; his rhythm is learned but the "gone" state has no exit; policy proper needs the L∞ oracle. Nothing dropped.** Counts are rules / own hand-set values / failed checks (CAV1).

| Id | Parents | Core | Hand-coding (CAV1) | Named by | Fatal |
|---|---|---|---|---|---|
| AV1 | AU2 + AU1 | one operator and objective in one world; kind habit; (T, γ, w_I) one posterior | 1/12/20 | boldest | none (γ not identified; split not scored) |
| AV2 | AU1 + AR1 | learned stage counts; phase-length prior; stop state; slow layer; protest exit; information leaf | 1/11/15 | original | none (gone without exit; forgiveness) |

**Shared findings (round AV):** paired lives; L∞; gone with a return hazard; the stop state's own counts; the oracle law measured per world.

## IS-v2 round AW (candidates/is-v2-round-AW/) (table written by the coordinator from the critique, added 2026-12-07T06:58:23Z)

**Round AW (deepening at the minimum pace; 2 designers, 1 critic CAW1; 0 fatal). Most original: AW2. Boldest: AW1. Finding: the harm split is measured with L∞ and B; the setting is not identified; she never leaves in his harsh phase because her away belief is never tested; his endings are learned. Nothing dropped.** Counts are rules / own hand-set values / failed checks (CAW1).

| Id | Parents | Core | Hand-coding (CAW1) | Named by | Fatal |
|---|---|---|---|---|---|
| AW1 | AV1 + AV2 | joined code in the room world; paired-life fit; lag context; L∞ and B oracles | 2/13/16 | boldest | none (setting unidentified; never leaves) |
| AW2 | AV2 | gone with a return; stop state's own counts; hazard bank; adaptive grid; exploring pre-life | 1/9/10 | original | none (repairer; guard bias; priors) |

**Shared findings (round AW):** exploring early life; world-dependent exposure priors; L∞ε; in-model evaluation of the setting; late answer apart from a return.

## IS-v2 round AX (candidates/is-v2-round-AX/) (table written by the coordinator from the critique, added 2026-12-08T06:37:35Z)

**Round AX (deepening at the minimum pace; 2 designers, 1 critic CAX1; 0 fatal). Most original: AX1. Boldest: AX2. Finding: she never leaves in his harsh phase because of an away belief she never tests, not her planner; his endings run in his real world but the stop prior reads long warm phases as stops. Nothing dropped.** Counts are rules / own hand-set values / failed checks (CAX1).

| Id | Parents | Core | Hand-coding (CAX1) | Named by | Fatal |
|---|---|---|---|---|---|
| AX1 | AW1 | exploring youth; world-dependent priors; absence covariate; γ per partner in imagined lives; four oracles | 3/13/13 | original | none (never leaves; Ah unlearnable) |
| AX2 | AW2 + AW1 | act adapter; endings ported; lag-free bank; explicit durations; q_G by age | 5/13/9 | boldest | none (stop prior; spell farmer) |

**Shared findings (round AX):** exploration aimed by uncertainty; per-cycle stop hazard; protest belief without use is a planning limit; durations planned on their posterior.

## IS-v2 round AY (candidates/is-v2-round-AY/) (table written by the coordinator from the critique, added 2026-12-09T06:43:28Z)

**Round AY (deepening at the minimum pace; 2 designers, 1 critic CAY1; 0 fatal). Most original: AY1. Boldest: AY2. Finding: she learns to leave his harsh phase in rich worlds from her own away relief; his endings are timed and the spell farmer passes once the gate is read right; joined, her absence must be treated as missing data. Nothing dropped.** Counts are rules / own hand-set values / failed checks (CAY1).

| Id | Parents | Core | Hand-coding (CAY1) | Named by | Fatal |
|---|---|---|---|---|---|
| AY1 | AX1 + AX2 (joined) | own-world relief from away steps; guard confound removed; onset-held draws; 3-stream oracles | 5/11/7 | original | none (near-step prior; poor-world away belief) |
| AY2 | AX2 + AX1 (joined) | phase-end stop; gone-entry bank axis; silence-age table axis; youth learns τ | 4/17/7 | boldest | none (repairer; depressed man) |

**Shared findings (round AY):** absence as missing data; integrated own-world slope; gates read on the right side of the step; lapse apart from gone; full-length oracle warm-ups.

## IS-v2 round AZ (candidates/is-v2-round-AZ/) (table written by the coordinator from the critique, added 2026-12-10T06:44:33Z)

**Round AZ (deepening at the minimum pace; 2 designers, 1 critic CAZ1; 0 fatal). Most original: AZ2. Boldest: AZ1. Finding: she learns when protest works; her absence no longer informs her about him; the stop prior is over-believed from pooling, failing the never-stopper. Nothing dropped.** Counts are rules / own hand-set values / failed checks (CAZ1).

| Id | Parents | Core | Hand-coding (CAZ1) | Named by | Fatal |
|---|---|---|---|---|---|
| AZ1 | Z (AY1 + AY2) | absence as missing data; integrated own-world slope; hierarchical row prior; draws tested | 6/13/8 | boldest | none (little exploration; never-stopper) |
| AZ2 | Z (AY2 + AY1) | continuous protest law by EB; lapse split from gone; sharp-member stop read | 5/24/6 | original | none (vigil; never-stopper) |

**Shared findings (round AZ):** stop prior over-believed from pooling; exploration judged by learning; one shared youth on the join; a fixed repairer bar; a lapse needs a seen end.

## IS-v2 round BA (candidates/is-v2-round-BA/) (table written by the coordinator from the critique, added 2026-12-11T06:38:07Z)

**Round BA (deepening at the minimum pace; 2 designers, 1 critic CBA1; 0 fatal). Most original: BA2. Boldest: BA1. Finding: no single stop prior passes both the repairer and the never-stopper, so the stop must be read in his life; she tries leaving but only at a believed onset; lapses counted only when seen to end, yet the vigil still fails. Nothing dropped.** Counts are rules / own hand-set values / failed checks (CBA1).

| Id | Parents | Core | Hand-coding (CBA1) | Named by | Fatal |
|---|---|---|---|---|---|
| BA1 | J (AZ1 + AZ2) | draws judged on learning; stop rate per man against his warm phases; quiet-class harm rate; radj dropped; the shared youth | 6/11/5 | boldest | none (stop prior on a bound; leaving at onsets only) |
| BA2 | J (AZ2 + AZ1) | lapse credited only once seen to end; hierarchical answer rates; extra gone men; protest q with a point mass at 1 | 10/35/9 | original | none (repairer; vigil; never-stopper) |

**Shared findings (round BA):** the stop read in his life; exploration not tied to onsets; a youth that sees gone men gone; gates on the 90% bound; cross-fitted youth gates.

## IS-v2 round BB (candidates/is-v2-round-BB/) (table written by the coordinator from the critique, added 2026-12-12T06:43:43Z)

**Round BB (deepening at the minimum pace; 2 designers, 1 critic CBB1; 0 fatal). Most original: BB1. Boldest: BB2. Finding: his stop read from his own life is right but was wired as an override of her model's stop evidence; "gone for good" is believed, then spent on unanswered protests; protest timing passes on the join. Nothing dropped.** Counts are rules / own hand-set values / failed checks (CBB1).

| Id | Parents | Core | Hand-coding (CBB1) | Named by | Fatal |
|---|---|---|---|---|---|
| BB1 | JB (BA1 + BA2) | stop read online from his own warm phases; stop prior integrated on all youth men; draws at every re-solve; quiet-class read dropped; the shared youth | 11/40/7 | original | none (one prior; override of stop evidence) |
| BB2 | JB (BA2 + BA1) | absorbing "gone for good" by EB; rows held during open silence; protest law integrated; phase lengths integrated | 11/36/7 | boldest | none (vigil; policy proper) |

**Shared findings (round BB):** evidence, not overrides; exploration not held on one guess; unanswered protests as evidence; "gone" split in the youth.

## Core-operation round CA (candidates/op-round-CA/) (table written by the coordinator from the critique, added 2026-12-13T05:21:17Z)

**Round CA (first round under the operator's decision of 2026-12-13; 2 designers, 1 critic CCA1; no validation; 0 fatal). Most original: CA1. Boldest: CA2. Finding: two general operations with nothing named; CA1's write is a natural-gradient step of CA2's flow with rates as inverse evidence, so they join as an evidential mobility flow.**

| Id | Core | Closest prior work (CCA1) | Verdicts (fatal/serious/minor) | Named by |
|---|---|---|---|---|
| CA1 | evidential re-entrant attention: Gaussian-item memory read and written by one partial-observation rule; need as deficit precision | Probabilistic Transformers / Gabbur et al.; Ghahramani & Jordan 1994; Sato & Ishii 2000; Titans/TTT | 0/3/7 | original |
| CA2 | mobility flow: tokens under (J − R)∇E with content-chosen per-coordinate rates | Energy Transformer; Mamba; port-Hamiltonian SSMs; gated RNNs; active inference | 0/3/6 | boldest |

## Core-operation round CB (candidates/op-round-CB/) (table written by the coordinator from the critique, added 2026-12-14T05:30:56Z)

**Round CB (second round under the operator's decision of 2026-12-13; 2 designers, 1 critic CCB1; no validation; 0 fatal). Most original: CB2. Boldest: CB1. Finding: the join written as one evidential flow, and memories with learned ending and drift clocks; together one variational filter.**

| Id | Core | Closest prior work (CCB1) | Verdicts (fatal/serious/minor) | Named by |
|---|---|---|---|---|
| CB1 | evidential mobility flow: one tempered-surprise function as inner rule, outer loss and action; Fisher-inverse mobility; need moves the act, not memory | Longhorn; test-time regression; Bayesian learning rule; control as inference (Levine 2018) | 0/3/9 | boldest |
| CB2 | learned clocks (ending hazard, drift volatility) per item; factorial heads; layers as factors | Piray & Daw 2020; Anderson & Milson 1989; Wilson, Nassar & Gold 2010; factorial HMMs / cooperative VQ | 0/3/8 | original |

## Core-operation round CC (candidates/op-round-CC/) (table written by the coordinator from three critiques, added 2026-12-14T09:22:58Z)

**Round CC (full pace; a widening round: 2 deepening, 4 new fields; 6 designers, 3 critics CCC1–CCC3; no validation; 0 fatal). Most original: CC6. Boldest: CC5 (all three critics). Finding: six sound operations that join; the line's Kalman reading is pre-empted; strongest line the factorial evidential filter with operator-valued items.**

| Id | Field | Core | Serious (CCC1/2/3) | Named by |
|---|---|---|---|---|
| CC1 | deepen | evidential variational filter: two-clock existence, OU drift, one natural-parameter Bayes step | 3/2/2 | — |
| CC2 | deepen | factorial evidential act: additive heads, pairwise explaining-away field, beam as proper density, act over joint assignments | 2/2/2 | — |
| CC3 | optimal transport | unbalanced transport state: HK proximal step with derived births | 2/1/2 | — |
| CC4 | operator theory | spectral conditioning: posterior over a transfer operator; spectral forgetting | 2/2/3 | — |
| CC5 | path algebra | lived-connection transport: composition with a lived Lie-algebra connection | 2/2/2 | boldest |
| CC6 | nonequilibrium physics | driven landscape: κ between reweighting and relaxation; barriers as time scales; non-reciprocal drive | 2/1/3 | original |

## Core-operation round CD (candidates/op-round-CD/) (table written by the coordinator from three critiques, added 2026-12-14T09:59:46Z)

**Round CD (full pace; deepening; 6 designers, 3 critics CCD1–CCD3; no validation; 0 fatal). Most original: CD6. Boldest: CD4 (all three critics). Finding: the line converges on a bank of memory filters with order and a random clock; the act must be causal; off-time needs its own innate clock at the operator's switches.**

| Id | Parents | Core | Serious (CCD1/2/3) | Named by |
|---|---|---|---|---|
| CD1 | CC1 + CC2 | factorial evidential filter, all round-CC repairs, self-read, horizon act | 2/2/2 | — |
| CD2 | CC1 × CC4 | switching operator filter: items as posteriors over laws of change | 2/2/1 | — |
| CD3 | CC1 + CC6 | ordered evidential filter: two-clock chain of order between items | 1/1/2 | — |
| CD4 | CC5 × CC4 | estimated transport: posterior over a lived connection; no-go P1 | 2/1/3 | boldest |
| CD5 | CC6 + CC3 | driven intensity filter: Poisson intensity of causes on a learned landscape | 2/1/1 | — |
| CD6 | CC1/CC4/CC6 | random clock: shared subordinator per stretch; what minute data cannot teach | 1/1/1 | original |

## Core-operation round CE (candidates/op-round-CE/) (table written by the coordinator from three critiques, added 2026-12-14T10:30:36Z)

**Round CE (full pace; deepening; 6 designers, 3 critics CCE1–CCE3; no validation; 0 fatal). Most original: CE5 (all three critics). Boldest: CE6 (CCE1, CCE3), CE4 (CCE2). Finding: one family (CE1 host, CE3 laws, CE2 clock, CE6 act); the act must be causal in its command path too; curiosity at rest and replay still lack equations.**

| Id | Parents | Core | Serious (CCE1/2/3) | Named by |
|---|---|---|---|---|
| CE1 | CD1 + CD3 | factorial ordered filter: items under a learned chain (total × shares × loadings), causal act | 3/1/1 | — |
| CE2 | CD6 | renewing random clock: persistent shared speed, innate off-time intensities, host contract | 2/1/1 | — |
| CE3 | CD2 under CD3 | ordered law filter: posteriors over laws of change under a chain, integer clocks | 2/1/1 | — |
| CE4 | CD4 | transport item bank: competing laws each transporting her state, earned precision | 2/1/3 | boldest (CCE2) |
| CE5 | CD5 + CD1 | Poisson multi-Bernoulli causes: untracked causes as her resting landscape | 3/1/2 | original |
| CE6 | family | intervene, not condition: the causal act and the cut of her own output | 1/2/1 | boldest (CCE1, CCE3) |

## Core-operation round CF (candidates/op-round-CF/) (table written by the coordinator from three critiques, added 2026-12-14T11:02:15Z)

**Round CF (full pace; widening; 6 designers, five on new fields; 3 critics CCF1–CCF3; no validation; 0 fatal). Most original: CF5 (CCF1, CCF3), CF4 (CCF2). Boldest: CF1 (all three). Finding: each new field adds one piece the line lacked (curiosity, replay, an instrument for her command's effect, a relational state, a typed wiring); CF6 joins the line and needs mathematical repair.**

| Id | Starts from | Core | Serious (CCF1/2/3) | Named by |
|---|---|---|---|---|
| CF1 | predictive state representations | cone predictive state; her act's noise as instrument | 2/2/3 | boldest |
| CF2 | hippocampal maps, consolidation | content-free clone maps; replay with hindsight | 3/2/1 | — |
| CF3 | categorical cybernetics | typed Bayesian lens; marks for evidence, learning, act | 2/2/2 | — |
| CF4 | cellular sheaves | sheaf consistency filter; disagreement drives growth | 2/2/2 | original (CCF2) |
| CF5 | intrinsic motivation | curiosity from the need objective, weight 1, lifetime bound | 2/1/2 | original (CCF1, CCF3) |
| CF6 | CE1 + CE3 + CE2 + CE6 | the line as one filter with a stability theorem | 4/2/2 | — |

## Core-operation round CG (candidates/op-round-CG/) (table written by the coordinator from three critiques, added 2026-12-14T11:36:16Z)

**Round CG (full pace; deepening; 6 designers, 3 critics CCG1–CCG3; no validation; 0 fatal). Most original: CG6 (CCG1, CCG3), CG4 (CCG2). Boldest: CG4 (CCG1, CCG3), CG6 (CCG2). Finding: the pieces join on one host (CG1 laws in CG6's diagram, CG5's layer, CG3's ledger and replay, CG4's instrument, CG2's act); boundedness shown, useful forgetting not; the shared "off" form has a flaw under mixtures.**

| Id | Parents | Core | Serious (CCG1/2/3) | Named by |
|---|---|---|---|---|
| CG1 | CF6 | run-stable law bank: calibrated write, his display as input, stability for the run | 2/2/1 | — |
| CG2 | CF6 + CF5 | need-metric dual act: need cost, caution, probing at weight 1 | 2/1/1 | — |
| CG3 | CF6 + CF2 | replayed clone law bank: order places, replay as one descent, stored ledger | 2/1/1 | — |
| CG4 | CF6 + CF1 | instrumented cone hierarchy: per-scale cone blocks, instrument on every route | 2/3/2 | original (CCG2), boldest (CCG1, CCG3) |
| CG5 | CF4 (+ CF6) | dyadic sheaf mixture: her and his states on one sheaf | 1/3/1 | — |
| CG6 | CF3 + CF6 | copied reader interface: one box run as her, her read of him, his read of her | 1/2/2 | original (CCG1, CCG3), boldest (CCG2) |

## Core-operation round CH (candidates/op-round-CH/) (table written by the coordinator from three critiques, added 2026-12-14T12:10:18Z)

**Round CH (full pace; deepening; 6 designers, 3 critics CCH1–CCH3; no validation; 0 fatal). Most original: CH6 (CCH1, CCH2), CH4 (CCH3). Boldest: CH4 (CCH1, CCH2), CH6 (CCH3). Finding: each part repaired, but the host is now a system of modules; CCH3 names a reduction to one box, two symmetries, one write rule, four actions per tick.**

| Id | Parents | Core | Serious (CCH1/2/3) | Named by |
|---|---|---|---|---|
| CH1 | CG1 + CG6 + CG5 | copied law tower: one box three times, split step, coupled "off" | 3/4/3 | — |
| CH2 | CG3 + CG2 + CG1 | run-information ledger: one certainty rule, window-sum clip | 1/2/2 | — |
| CH3 | CG1 + CG4 + CG5 + CG6 | evidence-paced forgetting: Lemma 0, rates paced by evidence | 1/2/2 | — |
| CH4 | CG4 | renormalised instrumented hierarchy: one law across scales, frozen instrument | 0/2/2 | original (CCH3), boldest (CCH1, CCH2) |
| CH5 | CG2 + CG3 | decision-time dual act: KL design measure, two exponents, habit bound | 1/2/2 | — |
| CH6 | CG6 + CG1 + CG5 | split command, other's node: three "off" estimands, identification | 1/2/1 | original (CCH1, CCH2), boldest (CCH3) |

## Core-operation round CI (candidates/op-round-CI/) (table written by the coordinator from three critiques, added 2026-12-14T12:43:46Z)

**Round CI (full pace; widening; 6 designers, five on new fields; 3 critics CCI1–CCI3; no validation; 0 fatal). Most original: CI2 (CCI1, CCI2), CI5 (CCI3). Boldest: CI3 (CCI2, CCI3), CI5 (CCI1). Finding: one operation is reachable by joining CI6's box, CI1's step, CI2's handlers, CI4's structural test and CI5's need (about 3 rules, 2 kinds of state); no single design is there alone.**

| Id | Starts from | Core | Serious (CCI1/2/3) | Named by |
|---|---|---|---|---|
| CI1 | information geometry | one natural-gradient step for every part; ledger in nats | 3/3/2 | — |
| CI2 | effect handlers | one program; every use a handler; "off" forms sorted by operation | 2/3/2 | original (CCI1, CCI2) |
| CI3 | evolutionary dynamics | one generation map; retention threshold; learned floors | 3/3/2 | boldest (CCI2, CCI3) |
| CI4 | sequential change detection | renewal test array: births as e-value commits | 1/3/2 | — |
| CI5 | allostasis | need as the adjoint of the learned model | 1/4/1 | original (CCI3), boldest (CCI1) |
| CI6 | CH1–CH6 | the line as one box, one tick, one write rule | 2/2/1 | — |

## Core-operation round CJ (candidates/op-round-CJ/) (table written by the coordinator from three critiques, added 2026-12-14T13:15:21Z)

**Round CJ (full pace; deepening; 6 designers; 3 critics CCJ1–CCJ3; no validation; 0 fatal). Most original: CJ5 (all three). Boldest: CJ1 (all three). Finding: the join is 2 write rules and 2 kinds of state (CJ1's projected tick and CJ2's commit; a point of the carried family and the store) once four contradictions between designs are settled.**

| Id | Deepens | Core | Serious (CCJ1/2/3) | Named by |
|---|---|---|---|---|
| CJ1 | CI6, CI1, CI2 | one Bayes step then one projection onto one carried family | 3/3/2 | boldest (all) |
| CJ2 | CI4, CI3 | one edit test for every structural move | 1/2/2 | — |
| CJ3 | CI5, CH5 | need as the present-gated adjoint of the learned model | 1/2/2 | — |
| CJ4 | CI2, CI6 | one provenance typing; the act's draw as the instrument | 2/2/1 | — |
| CJ5 | CI6, CH6 | his effect as one moment loss; exact unidentifiable split | 2/3/2 | original (all) |
| CJ6 | CI6, CH3 | forgetting and retention read from the emission Gram | 1/2/2 | — |

## Core-operation round CK (candidates/op-round-CK/) (table written by the coordinator from three critiques, added 2026-12-14T13:51:00Z)

**Round CK (full pace; deepening; 6 designers; 3 critics CCK1–CCK3; no validation; 0 fatal). Most original: CK3 (CCK1, CCK3), CK6 (CCK2). Boldest: CK5 (all three). Finding: the join holds at 2 write rules and 2 kinds of state with all six parts; round CJ's contradictions are settled; CJ6's conjecture is refuted and replaced by a proof.**

| Id | Deepens | Core | Serious (CCK1/2/3) | Named by |
|---|---|---|---|---|
| CK1 | CJ1, CJ3, CJ4, CJ6 | the join written whole: index-conditioned family, ageing predict, face-free release | 1/2/3 | — |
| CK2 | CJ2, CJ5 | universal edit test valid under a learning null; κ_er lever | 1/2/1 | — |
| CK3 | CJ1, CJ2, CJ5 | one misfit spectrum for temperature, margin and cap | 1/2/1 | original (CCK1, CCK3) |
| CK4 | CJ3, CJ1 | need sets resolution, not belief; satiable information load | 2/2/3 | — |
| CK5 | CJ1, CJ4 | content-addressed recall and persons as a set | 1/3/5 | boldest (all) |
| CK6 | CJ6 | forgetting proved for the run; CJ6's conjecture refuted | 0/1/0 | original (CCK2) |

## Core-operation round CL (candidates/op-round-CL/) (table written by the coordinator from three critiques, added 2026-12-14T14:23:05Z)

**Round CL (full pace; widening; 6 designers, five on new fields; 3 critics CCL1–CCL3; no validation; 0 fatal). Most original: CL1 (CCL2), CL3 (CCL3), CL4 (CCL1). Boldest: CL2 (all three). Finding: five new fields enter the join at 2 write rules and 2 kinds of state; the exception list grows and must shrink.**

| Id | Starts from | Core | Serious (CCL1/2/3) | Named by |
|---|---|---|---|---|
| CL1 | vector-symbolic architectures | reads that compose within a tick, learned relations | 2/3/1 | original (CCL2) |
| CL2 | rate–distortion | the state as one code at one price per nat | 2/3/4 | boldest (all) |
| CL3 | sensorimotor contingency | the self–other line learned by her own draws; like-me read | 1/2/1 | original (CCL3) |
| CL4 | coordination dynamics, games | his learning about her as part of her state; adaptation in the null | 2/2/1 | original (CCL1) |
| CL5 | Stein's method | misfit as a score-matching tilt; test valid under heavy tails | 1/2/2 | — |
| CL6 | CK1–CK6 | the join written once with round CK's settlements | 2/2/1 | — |

## Core-operation round CM (candidates/op-round-CM/) (table written by the coordinator from three critiques, added 2026-12-14T14:54:52Z)

**Round CM (full pace; deepening; 6 designers; 3 critics CCM1–CCM3; no validation; 0 fatal). Most original: CM6 (CCM2, CCM3), CM2 (CCM1). Boldest: CM2 (CCM2, CCM3), CM6 (CCM1). Finding: the join at 2 write rules, 2 kinds of state and about 8 exceptions; need changes precision, never expectation; readouts as reads of the tick.**

| Id | Deepens | Core | Serious (CCM1/2/3) | Named by |
|---|---|---|---|---|
| CM1 | CL6, CL5 | the join by typed proper scores; 8 exceptions in 4 groups | 3/2/2 | — |
| CM2 | CL2, CL1 | need chooses precision, never expectation; weighted recall in imagination | 1/3/1 | original (CCM1), boldest (CCM2, CCM3) |
| CM3 | CL1 | composed reads learned by contrast; exact chain credit | 2/2/1 | — |
| CM4 | CL4 | the dyad in closed loop; zero loop gain at satiation | 1/2/2 | — |
| CM5 | CL3 | one reference design for body and perception | 2/2/0 | — |
| CM6 | CL6 | valence, arousal and concepts as reads of the tick | 2/2/2 | original (CCM2, CCM3), boldest (CCM1) |

## Core-operation round CN (candidates/op-round-CN/) (table written by the coordinator from three critiques, added 2026-12-14T15:23:08Z)

**Round CN (full pace; deepening; 6 designers; 3 critics CCN1–CCN3; no validation; 0 fatal). Most original: CN2 (CCN2, CCN3), CN6 (CCN1). Boldest: CN6 (CCN2, CCN3), CN2 (CCN1). Finding: concepts reach Claude as their own instances; need is fair to hope and dread over a life; the join at 2 rules, 2 kinds of state, 7–8 exceptions.**

| Id | Deepens | Core | Serious (CCN1/2/3) | Named by |
|---|---|---|---|---|
| CN1 | CM1 | the join written once; sequential store release | 2/2/0 | — |
| CN2 | CM6, CM2 | concepts reach Claude as verbatim instances; Claude's words as acts only | 2/2/3 | original (CCN2, CCN3), boldest (CCN1) |
| CN3 | CM6 | meaning survives satiation; instance gated | 1/2/1 | — |
| CN4 | CM2 | need-free gates; stream bound; two-sided recall; exact act law | 1/2/1 | — |
| CN5 | CM4, CM5 | stable range over speeds as one eigenproblem; plant floor | 1/1/1 | — |
| CN6 | CM3 | composition compiled into the store by replay | 1/1/1 | original (CCN1), boldest (CCN2, CCN3) |

## Core-operation round CO (candidates/op-round-CO/) (table written by the coordinator from three critiques, added 2026-12-14T15:52:55Z)

**Round CO (full pace; widening, five new fields; 6 designers; 3 critics CCO1–CCO3; no validation; 0 fatal). Most original: CO2 (CCO1, CCO3), CO4 (CCO2). Boldest: CO3 (all three). Finding: every new field enters the join at 2 rules and 2 kinds of state; her manner does not yet learn by living.**

| Id | Starts from | Core | Serious (CCO1/2/3) | Named by |
|---|---|---|---|---|
| CO1 | multiscale averaging | mood and temperament as slow reads of the tick | 1/2/1 | — |
| CO2 | pragmatics, signalling games | two readings of every signal; words move attention, never belief | 2/3/1 | original (CCO1, CCO3) |
| CO3 | identifiable nonlinear ICA | perception chart learned by living | 3/3/1 | boldest (all three) |
| CO4 | extreme value theory, conformal | calibrated tail transport | 1/2/1 | original (CCO2) |
| CO5 | conversation analysis | timing as a race on a two-party projection | 1/3/1 | — |
| CO6 | CN1–CN6 | the join with CN settled | 1/2/2 | — |

## Core-operation round CP (candidates/op-round-CP/) (table written by the coordinator from three critiques, added 2026-12-14T16:26:24Z)

**Round CP (full pace; deepening; 6 designers; 3 critics CCP1–CCP3; no validation; 0 fatal). Most original: CP4 (all three). Boldest: CP5 (all three). Finding: her manner can be learned from others through her own body; one upward port; tails exact by censoring; the join at 2 rules, 2 kinds of state.**

| Id | Deepens | Core | Serious (CCP1/2/3) | Named by |
|---|---|---|---|---|
| CP1 | CO6 + CO1–CO5 | the join written once with round CO | 2/1/1 | — |
| CP2 | CO4 | censored conditioning on calibrated cells, ring index observed | 1/2/0 | — |
| CP3 | CO3 | the identified lived chart | 1/2/1 | — |
| CP4 | CO2, CO6 | one upward port, three rows, need undone by likelihood ratio | 1/2/1 | original (all three) |
| CP5 | CO5, habit | the mirror slot: manner learned from others through her own body | 4/2/2 | boldest (all three) |
| CP6 | CO1 | slow scales of the join, corrected | 1/3/1 | — |

## Core-operation round CQ (candidates/op-round-CQ/) (table written by the coordinator from three critiques, added 2026-12-14T17:01:17Z)

**Round CQ (full pace; deepening; 6 designers; 3 critics CCQ1–CCQ3; no validation; 0 fatal). Most original: CQ4 (all three). Boldest: CQ5 (all three). Finding: words ride as a tangent and never merge into belief; perception identified under the real predictive; IS-9 per need; the join at 2 rules, 2 kinds of state.**

| Id | Deepens | Core | Serious (CCQ1/2/3) | Named by |
|---|---|---|---|---|
| CQ1 | CP1 + CP2–CP6 | the join written once with round CP | 3/3/1 | — |
| CQ2 | CP5 | the self slot made exact; IS-9 per need; share learned | 1/2/1 | — |
| CQ3 | CP2 | censored multi-process conditioning | 1/1/0 | — |
| CQ4 | CP4 | the literal tangent | 2/1/2 | original (all three) |
| CQ5 | CP3 | the chart identified under the real predictive | 1/1/1 | boldest (all three) |
| CQ6 | CP6 | slow scales completed: the loop pencil | 1/1/0 | — |

## Core-operation round CR (candidates/op-round-CR/) (table written by the coordinator from three critiques, added 2026-12-14T17:35:17Z)

**Round CR (full pace; widening, five new fields; 6 designers; 3 critics CCR1–CCR3; no validation; 0 fatal). Most original: CR5 (all three). Boldest: CR2 (CCR1, CCR2), CR1 (CCR3). Finding: reinterpretation can move the situation she believes she is in; manner indexed by who acts toward whom; every learner passive by one implicit step; the join at 2 rules, 2 kinds of state.**

| Id | Starts from | Core | Serious (CCR1/2/3) | Named by |
|---|---|---|---|---|
| CR1 | dyadic data analysis | the directed dyad lift: hers, his, theirs | 0/1/1 | boldest (CCR3) |
| CR2 | rough paths, signatures | the tick as a development of her stream | 2/2/1 | boldest (CCR1, CCR2) |
| CR3 | three-factor plasticity | receptor-typed eligibility | 1/2/0 | — |
| CR4 | port-Hamiltonian, dissipativity | the proximal port step | 2/1/0 | — |
| CR5 | Jeffrey conditioning | the kinematic tangent | 1/2/2 | original (all three) |
| CR6 | CQ1–CQ6 | the join written once with round CQ | 1/1/0 | — |

## Core-operation round CS (candidates/op-round-CS/) (table written by the coordinator from three critiques, added 2026-12-14T18:07:28Z)

**Round CS (full pace; deepening; 6 designers; 3 critics CCS1–CCS3; no validation; 0 fatal). Most original: CS3 (all three). Boldest: CS5 (all three). Finding: reinterpretation that regulates and stays accountable; manner that is theirs from pair beliefs; one certificate for the joined learners; the join at 2 rules, 2 kinds of state.**

| Id | Deepens | Core | Serious (CCS1/2/3) | Named by |
|---|---|---|---|---|
| CS1 | CR6 + CR1–CR5 | the join written once with round CR | 4/2/2 | — |
| CS2 | CR1 | theirs from pair beliefs | 1/1/1 | — |
| CS3 | CR5 | the accountable kinematic shift | 1/2/1 | original (all three) |
| CS4 | CR4 | the design-complete certificate | 1/1/0 | — |
| CS5 | CR2 | the stream developed in three representations | 1/1/1 | boldest (all three) |
| CS6 | CR3 | the typing a brain could keep | 0/0/0 | — |

## Core-operation round CT (candidates/op-round-CT/) (table written by the coordinator from three critiques, added 2026-12-14T18:39:44Z)

**Round CT (full pace; deepening; 6 designers; 3 critics CCT1–CCT3; no validation; 0 fatal). Most original: CT2 (all three). Boldest: CT4 (all three). Finding: an efference twin keeps her own past need out of what she does (with a twin of her body); beliefs about beliefs from the common record; the join at 2 rules, 2 kinds of state.**

| Id | Deepens | Core | Serious (CCT1/2/3) | Named by |
|---|---|---|---|---|
| CT1 | CS1 + CS2–CS6 | the join written once with round CS | 3/2/2 | — |
| CT2 | CS1, CS5, CS2 | the efference twin | 1/1/1 | original (all three) |
| CT3 | CS3 | the need-gated construal | 1/1/1 | — |
| CT4 | CS2 | beliefs about beliefs from the common record | 1/2/2 | boldest (all three) |
| CT5 | CS4 | the certificate read from what the join carries | 1/1/0 | — |
| CT6 | CS5, CS6 | one typed tilt, its projections and its cells | 1/2/1 | — |

## Core-operation round CU (candidates/op-round-CU/) (table written by the coordinator from three critiques, added 2026-12-14T19:11:18Z)

**Round CU (full pace; widening: 5 of 6 from new fields; 6 designers; 3 critics CCU1–CCU3; no validation; 0 fatal). Most original: CU1 (all three). Boldest: CU4 (all three). Finding: her body is run on three command tapes; beliefs about beliefs without a common prior; model error is the last way her need gets back in.**

| Id | Starts from | Core | Serious (CCU1/2/3) | Named by |
|---|---|---|---|---|
| CU1 | sensorimotor reafference (new) | her body run on three command tapes | 2/2/1 | original (all three) |
| CU2 | epistemic game theory (new) | the consensus resolvent | 1/1/1 | — |
| CU3 | memory reconsolidation (new) | learning held labile on recall | 1/1/1 | — |
| CU4 | quantum-probability judgement (new) | construal in a frame | 2/1/1 | boldest (all three) |
| CU5 | inverse planning (new) | inverse planning through his access | 1/1/1 | — |
| CU6 | deepening | the join with round CT's parts | 2/1/1 | — |

## Core-operation round CV (candidates/op-round-CV/) (table written by the coordinator from three critiques, added 2026-12-14T19:42:24Z)

**Round CV (full pace; deepening; 6 designers; 3 critics CCV1–CCV3; no validation; 0 fatal). Most original: CV2 (CCV1, CCV3), CV4 (CCV2). Boldest: CV4 (CCV1, CCV3), CV2 (CCV2). Finding: her body as a program closes the model-error door within a declared family; what lasts is bounded by a stayer share learned in her own life; the certificate must be semi-contractive.**

| Id | Deepens | Core | Serious (CCV1/2/3) | Named by |
|---|---|---|---|---|
| CV1 | CU6 + CU1–CU5 | the join written once with round CU's parts | 2/2/1 | — |
| CV2 | CU1, CU6 | her body a program, her senses an invariant | 1/2/1 | original (CCV1, CCV3); boldest (CCV2) |
| CV3 | CU2, CU5 | the access resolvent | 1/1/1 | — |
| CV4 | CU4 | construal in a frame against its classical rivals | 2/2/1 | boldest (CCV1, CCV3); original (CCV2) |
| CV5 | CU3 | what lasts, learned in her own life | 0/1/1 | — |
| CV6 | CT5, CU6 | one storage read twice, and the agreement wire | 1/1/1 | — |

## Core-operation round CW (candidates/op-round-CW/) (table written by the coordinator from three critiques, added 2026-12-14T20:12:45Z)

**Round CW (full pace; deepening; 6 designers; 3 critics CCW1–CCW3; no validation; 0 fatal). Most original: CW6 (CCW1), CW5 (CCW2), CW2 (CCW3). Boldest: CW4 (CCW1, CCW3), CW6 (CCW2). Finding: a stability verdict at every learning rate; what lasts on a need-free clock; need-shaped exposure is the next frontier.**

| Id | Deepens | Core | Serious (CCW1/2/3) | Named by |
|---|---|---|---|---|
| CW1 | CV1 + CV2–CV6 | the join written once with round CV's parts | 2/2/2 | — |
| CW2 | CV2 | her senses at the edge of the family | 1/2/2 | original (CCW3) |
| CW3 | CV3 | beliefs about beliefs where her act reads them | 0/1/1 | — |
| CW4 | CV4 | frames in the purification chart | 1/2/1 | boldest (CCW1, CCW3) |
| CW5 | CV5 | what lasts on a need-free clock | 1/1/1 | original (CCW2) |
| CW6 | CV6 | held, fed and forgotten, and the labelled window | 1/2/1 | original (CCW1); boldest (CCW2) |

## Core-operation round CX (candidates/op-round-CX/) (table written by the coordinator from three critiques, added 2026-12-14T20:44:49Z)

**Round CX (full pace; widening: 5 of 6 from new fields; 6 designers; 3 critics CCX1–CCX3; no validation; 0 fatal). Most original: CX2 (CCX1), CX4 (CCX2), CX5 (CCX3). Boldest: CX5 (CCX1, CCX2), CX4 (CCX3). Finding: need as a privacy loss; exposure as her own response mechanism; memory by selection; timing at zero temperature.**

| Id | Starts from | Core | Serious (CCX1/2/3) | Named by |
|---|---|---|---|---|
| CX1 | missing-data theory (new) | need as her own response mechanism | 3/2/2 | — |
| CX2 | differential privacy (new) | need as a privacy loss | 2/2/2 | original (CCX1) |
| CX3 | switched systems (new) | one certificate for every switching sequence | 2/1/1 | — |
| CX4 | max-plus systems (new) | the tropical frontier | 2/2/1 | original (CCX2); boldest (CCX3) |
| CX5 | immunology (new) | what she did not cause selects what lasts | 2/3/2 | boldest (CCX1, CCX2); original (CCX3) |
| CX6 | deepening | the join typed by its readers | 2/2/1 | — |

## Core-operation round CY (candidates/op-round-CY/) (table written by the coordinator from three critiques, added 2026-12-14T21:10:05Z)

**Round CY (full pace; deepening; 6 designers; 3 critics CCY1–CCY3; no validation; 0 fatal). Most original: CY3 (CCY1), CY5 (CCY2, CCY3). Boldest: CY2 (all three). Finding: one site rule (RK): need may choose what a memory sees, never how it counts it; it repairs three siblings' serious objections at once.**

| Id | Deepens | Core | Serious (CCY1/2/3) | Named by |
|---|---|---|---|---|
| CY1 | CX6 + CX1–CX5 | the join with need as a recorded response | 4/1/2 | — |
| CY2 | CX1, CX6 | the gate is a response keyed to its readers (RK) | 1/1/0 | boldest (all three) |
| CY3 | CX2 | one log-ratio, three ledgers | 2/2/1 | original (CCY1) |
| CY4 | CX3 | the lifted polytope and the switched label | 2/1/1 | — |
| CY5 | CX4 | first-passage arcs and their cold limit | 2/1/1 | original (CCY2, CCY3) |
| CY6 | CX5, CW5 | one family of bounded-branch memories | 2/1/1 | — |

## Core-operation round CZ (candidates/op-round-CZ/) (table written by the coordinator from three critiques, added 2026-12-14T21:38:37Z)

**Round CZ (full pace; deepening; 6 designers; 3 critics CCZ1–CCZ3; no validation; 0 fatal). Most original: CZ3 (CCZ1), CZ2 (CCZ2), CZ6 (CCZ3). Boldest: CZ2 (CCZ1, CCZ3), CZ4 (CCZ2). Finding: need as a key, never a weight or filter; one timing family; a flow-sensitive check.**

| Id | Deepens | Core | Serious (CCZ1/2/3) | Named by |
|---|---|---|---|---|
| CZ1 | CY1 + CY2–CY6 | one site rule for every reader | 2/1/3 | — |
| CZ2 | CY2 | need is a key written from the label's own life | 1/1/1 | boldest (CCZ1, CCZ3); original (CCZ2) |
| CZ3 | CY5 | one race of hidden ladders | 0/2/1 | original (CCZ1) |
| CZ4 | CY4 | flow-sensitive labels and the commit as a reader | 0/1/0 | boldest (CCZ2) |
| CZ5 | CY3 | marks under the actual step | 1/1/1 | — |
| CZ6 | CY6 | storage and retrieval on one record | 1/1/1 | original (CCZ3) |

## Core-operation round DA (candidates/op-round-DA/) (table written by the coordinator from three critiques, added 2026-12-14T22:07:07Z)

**Round DA (full pace; widening: 4 of 6 from new fields; 6 designers; 3 critics CCDA1–CCDA3; no validation; 0 fatal). Most original: DA2 (CCDA1, CCDA2), DA5 (CCDA3). Boldest: DA3 (CCDA1, CCDA3), DA5 (CCDA2). Finding: perceiving him through her own generator; every quantity in every admissible life; satiation as a boundary; the reading of "world" has three axes.**

| Id | Starts from | Core | Serious (CCDA1/2/3) | Named by |
|---|---|---|---|---|
| DA1 | deepening | the keyed join on the lived body | 3/1/2 | — |
| DA2 | provenance semirings (new) | every quantity carried in every admissible life | 2/2/2 | original (CCDA1, CCDA2) |
| DA3 | behavioural ecology (new) | satiation is an absorbing boundary | 1/1/1 | boldest (CCDA1, CCDA3) |
| DA4 | rational inattention (new) | the priced read | 1/1/1 | — |
| DA5 | inverse graphics (new) | synthesis attention through her own generator | 2/2/1 | original (CCDA3); boldest (CCDA2) |
| DA6 | deepening | one keyed family written and read in one life | 2/1/1 | — |

## Core-operation round DB (candidates/op-round-DB/) (table written by the coordinator from three critiques, added 2026-12-14T22:34:44Z)

**Round DB (full pace; deepening; 6 designers; 3 critics CCDB1–CCDB3; no validation; 0 fatal). Most original: DB2 (all three). Boldest: DB3 (CCDB1, CCDB2), DB4 (CCDB3). Finding: versions as readings of one life with no acts; presence must be static; need's worth as a tower of KL controls; copies need a bound over a life.**

| Id | Deepens | Core | Serious (CCDB1/2/3) | Named by |
|---|---|---|---|---|
| DB1 | DA1 + DA2–DA6 | one lived record, read by its Lovász extension | 2/1/1 | — |
| DB2 | DA2 | one life and its readings | 2/1/1 | original (all three) |
| DB3 | DA3 | the worth of an open need, solved on her own model | 1/2/1 | boldest (CCDB1, CCDB2) |
| DB4 | DA5 | synthesis attention at frame rate, reading his state | 2/1/1 | boldest (CCDB3) |
| DB5 | DA4 | one price for every present read | 1/1/2 | — |
| DB6 | DA6 | the keyed family over a life | 1/1/1 | — |

## Core-operation round DC (candidates/op-round-DC/) (table written by the coordinator from three critiques, added 2026-12-14T22:57:39Z)

**Round DC (full pace; deepening; 6 designers; 3 critics CCDC1–CCDC3; no validation; 0 fatal). Most original: DC2 (all three). Boldest: DC4 (all three). Finding: only a per-label body copy can be a faithful index; reading him through her whole act law; copies contract on average; a copy should hold the other needs met.**

| Id | Deepens | Core | Serious (CCDC1/2/3) | Named by |
|---|---|---|---|---|
| DC1 | DB1 + DB2–DB6 | one life, its readings and one present read | 2/1/1 | — |
| DC2 | DB2 | readings that key | 2/1/1 | original (all three) |
| DC3 | DB3 | the tower read where she is | 1/1/1 | — |
| DC4 | DB4 | synthesis attention counted once, with coverage | 1/1/1 | boldest (all three) |
| DC5 | DB5 | one price for uncarried reads | 1/1/1 | — |
| DC6 | DB6 | copies that synchronise with her | 2/1/1 | — |

## Core-operation round DD (candidates/op-round-DD/) (table written by the coordinator from three critiques, added 2026-12-14T23:22:04Z)

**Round DD (full pace; widening: 5 of 6 from new fields; 6 designers; 3 critics CCDD1–CCDD3; no validation; 0 fatal). Most original: DD6 (CCDD1), DD2 (CCDD2), DD5 (CCDD3). Boldest: DD2 (CCDD1, CCDD3), DD5 (CCDD2). Finding: her body as one reaction network; the act held in time; presence certified; the read derived.**

| Id | Starts from | Core | Serious (CCDD1/2/3) | Named by |
|---|---|---|---|---|
| DD1 | deepening | the join settled at one lived read point | 2/1/1 | — |
| DD2 | chemical reaction network theory (new) | her body as one reaction network | 2/2/1 | original (CCDD2); boldest (CCDD1, CCDD3) |
| DD3 | social choice (new) | needs as voters, the read derived | 1/2/1 | — |
| DD4 | rational analysis of memory (new) | need odds on her own record | 2/2/1 | — |
| DD5 | ethology of motivation (new) | one occupant of the final common path | 2/2/1 | original (CCDD3); boldest (CCDD2) |
| DD6 | abstract interpretation (new) | presence as a certified abstraction | 1/2/1 | original (CCDD1) |

## Core-operation round DE (candidates/op-round-DE/) (table written by the coordinator from three critiques, added 2026-12-14T23:47:15Z)

**Round DE (full pace; deepening; 6 designers; 3 critics CCDE1–CCDE3; no validation; 0 fatal). Most original: DE6 (all three). Boldest: DE1 (CCDE2, CCDE3), DE2 (CCDE1). Finding: refining a need must not change the act; one ordered objective; switching-proof contraction for her body; unbiased filing needs conditional weights.**

| Id | Deepens | Core | Serious (CCDE1/2/3) | Named by |
|---|---|---|---|---|
| DE1 | DD1 + DD2–DD6 | the join in normal form | 2/2/1 | boldest (CCDE2, CCDE3) |
| DE2 | DD2 | the body network over a life | 1/1/1 | boldest (CCDE1) |
| DE3 | DD5 | tempo, preference and circulation of the held act | 2/1/1 | — |
| DE4 | DD6 | certified presence for a held act, without bias | 1/1/1 | — |
| DE5 | DD4 | need odds with the full posterior | 2/2/1 | — |
| DE6 | DD3 | the read and the act on a growing electorate | 1/1/1 | original (all three) |

## Core-operation round DF (candidates/op-round-DF/) (table written by the coordinator from two critiques, added 2026-12-15T00:12:36Z)

**Round DF (half pace from 2026-12-15; deepening; 4 designers, DF3 and DF5 stopped before writing; 2 critics CCDF1–CCDF2; no validation; 0 fatal). Most original: DF4 (CCDF1), DF2 (CCDF2). Boldest: DF6 (both). Finding: needs grow as compartments; one filing weight on a Poisson tape; slow structure needs a loop outside her body.**

| Id | Deepens | Core | Serious (CCDF1/2) | Named by |
|---|---|---|---|---|
| DF1 | DE1 + DE2–DE6 | the join typed, with every exception tagged | 2/1 | — |
| DF2 | DE2 × DE6 | needs that grow as compartments | 2/1 | original (CCDF2) |
| DF4 | DE4 + DE5 | one filing weight on a Poisson tape | 2/1 | original (CCDF1) |
| DF6 | DE2 §6.3 + DC4 | the face port, and where slow modes live | 3/2 | boldest (both) |

## Core-operation round DG (candidates/op-round-DG/) (table written by the coordinator from two critiques, added 2026-12-15T01:45:38Z)

**Round DG (half pace; widening: 3 of 4 from new fields; 4 designers; 2 critics CCDG1–CCDG2; no validation; 0 fatal). Most original: DG2 (CCDG1), DG4 (CCDG2). Boldest: DG4 (CCDG1), DG2 (CCDG2). Finding: categories have a place (the causal-state quotient); plasticity that reads its own use; need chooses what her face does, never how.**

| Id | Starts from | Core | Serious (CCDG1/2) | Named by |
|---|---|---|---|---|
| DG1 | deepening | the join with one chart, one estimand and a way back | 3/3 | — |
| DG2 | computational mechanics (new) | the causal-state quotient | 3/2 | original (CCDG1); boldest (CCDG2) |
| DG3 | homeostatic plasticity and metaplasticity (new) | plasticity that reads its own use | 4/1 | — |
| DG4 | motor synergies (new) | the face fibred by its consequences | 4/2 | original (CCDG2); boldest (CCDG1) |

## Core-operation round DH (candidates/op-round-DH/) (table written by the coordinator from two critiques, added 2026-12-15T03:08:53Z)

**Round DH (half pace; deepening; 4 designers; 2 critics CCDH1–CCDH2; no validation; 0 fatal). Most original: DH2 (both). Boldest: DH1 (CCDH1), DH4 (CCDH2). Finding: places feed only a continuous coordinate; memory keeps what its evidence pays for; one schedule and one rigidity rule for the join.**

| Id | Starts from | Core | Serious (CCDH1/2) | Named by |
|---|---|---|---|---|
| DH1 | deepening | the join with one schedule and one rigidity rule | 4/1 | boldest (CCDH1) |
| DH2 | deepening | the morph coordinate and what a memory keeps | 3/2 | original (both) |
| DH3 | deepening | two-sided use plasticity and a clock per cell | 3/2 | — |
| DH4 | deepening | the face and voice fibred in their own metric | 3/1 | boldest (CCDH2) |

## Core-operation round DI (candidates/op-round-DI/) (table written by the coordinator from two critiques, added 2026-12-15T04:38:11Z)

**Round DI (half pace; widening: 3 of 4 from new fields; 4 designers; 2 critics CCDI1–CCDI2; no validation; 0 fatal). Most original: DI2 (both). Boldest: DI4 (both). Finding: she can test her own need-free claims; places survive a drifting code; need chooses which gesture, never how.**

| Id | Starts from | Core | Serious (CCDI1/2) | Named by |
|---|---|---|---|---|
| DI1 | deepening | the join settled: pointwise rigidity and a record-priced memory | 3/1 | — |
| DI2 | econometric exogeneity and invariance (new) | need as her own intervention and the invariance ledger | 3/2 | original (both) |
| DI3 | representational drift (new) | anchored keys on a drifting code | 2/3 | — |
| DI4 | articulatory phonology and task dynamics (new) | the voice as gestures on consequences | 2/2 | boldest (both) |

## Core-operation round DJ (candidates/op-round-DJ/) (table written by the coordinator from two critiques, added 2026-12-15T06:03:49Z)

**Round DJ (half pace; deepening; 2 designers; 2 critics CCDJ1–CCDJ2; no validation; 0 fatal). Most original and boldest: DJ2 (both). Finding: need's mark between her own choices is one readable, bounded quantity; one structure test for memory, cells and gestures; affect reads must drive nothing.**

| Id | Deepens | Core | Serious (CCDJ1/2) | Named by |
|---|---|---|---|---|
| DJ1 | DI1 + DI2 + DI3 | one invariance lemma, a forward memory test and typed affect reads | 3/2 | — |
| DJ2 | DI4 (+ DH4) | gestures learned by living, with a Doob leak and a variation budget | 4/3 | original and boldest (both) |

## Core-operation round DK (candidates/op-round-DK/) (table written by the coordinator from two critiques, added 2026-12-15T07:36:03Z)

**Round DK (half pace; deepening; 2 designers; 2 critics CCDK1–CCDK2; no validation; 0 fatal). Most original and boldest: DK2 (both). Finding: what may be innate has a rule (body physics, never a display); untilted choices carry no evidence for new units; structure tests must condition on the parameters she acted with.**

| Id | Deepens | Core | Serious (CCDK1/2) | Named by |
|---|---|---|---|---|
| DK1 | DJ1 (+ DJ2's births) | one stratified test across versions, and reads that drive nothing | 2/1 | runner-up (CCDK2) |
| DK2 | DJ2 | units from an innate body, word-blind onsets and an epoch Doob law | 3/3 | original and boldest (both) |

## Core-operation round DL (candidates/op-round-DL/) (table written by the coordinator from two critiques, added 2026-12-15T09:02:08Z)

**Round DL (half pace; widening: 3 of 4 from new fields; 4 designers; 2 critics CCDL1–CCDL2; no validation; 0 fatal). Most original: DL2 (both). Boldest: DL4 (both). Finding: a memory that forgets by dominance, not time; distinctions sharpen by consequence within an exposure ceiling; shape reaches the act only as certified continuous features.**

| Id | Starts from | Core | Serious (CCDL1/2) | Named by |
|---|---|---|---|---|
| DL1 | deepening | the join conditioned on what she executed | 3/2 | — |
| DL2 | hysteresis and rate-independent operators (new) | a learned Preisach memory of dominant extremes | 1/1 | original (both) |
| DL3 | perceptual learning and categorical perception (new) | the lived metric | 1/1 | — |
| DL4 | topological data analysis (new) | the shape of what persists | 1/1 | boldest (both) |

## Core-operation round DM (candidates/op-round-DM/) (table written by the coordinator from two critiques, added 2026-12-15T10:27:38Z)

**Round DM (half pace; deepening; 2 designers; 2 critics CCDM1–CCDM2; no validation; 0 fatal). Most original: DM1 (both). Boldest: DM2 (both). Finding: memory distances narrow as well as sharpen; history by dominance exact in event order on memoryless inputs; rainflow cycles are persistence bars.**

| Id | Deepens | Core | Serious (CCDM1/2) | Named by |
|---|---|---|---|---|
| DM1 | DL1 + DL3 | one pulled-back Fisher object for body and memory | 4/1 | original (both) |
| DM2 | DL2 + DL4 | history by dominance on her raw record, one creep rate and its shape | 2/2 | boldest (both) |

## Core-operation round DN (candidates/op-round-DN/) (table written by the coordinator from two critiques, added 2026-12-15T11:49:19Z)

**Round DN (half pace; deepening; 2 designers; 2 critics CCDN1–CCDN2; no validation; 0 fatal). Most original: DN1 (both). Boldest: DN2 (both). Finding: the body/memory asymmetry follows from causal type; the edge of what she lived sharpens; memory channels differ by what feeds them.**

| Id | Deepens | Core | Serious (CCDN1/2) | Named by |
|---|---|---|---|---|
| DN1 | DM1 | one typing for set, read and outside | 4/2 | original (both) |
| DN2 | DM2 (+ DL4) | one dominance memory typed by what feeds each channel | 3/2 | boldest (both) |

## Core-operation round DO (candidates/op-round-DO/) (table written by the coordinator from two critiques, added 2026-12-15T13:13:38Z)

**Round DO (half pace; widening: 3 of 4 from new fields; 4 designers; 2 critics CCDO1–CCDO2; no validation; 0 fatal). Most original: DO4 (both). Boldest: DO3 (CCDO1), DO2 (CCDO2). Finding: buffering by learned shrinkage; inverting her body keeps every branch; time-to-contact read without a clock.**

| Id | Starts from | Core | Serious (CCDO1/2) | Named by |
|---|---|---|---|---|
| DO1 | deepening | one reading, one clock, one scope under one typing | 4/3 | — |
| DO2 | ecological psychology and tau theory (new) | closure invariants read from the flow | 3/3 | boldest (CCDO2) |
| DO3 | singularity theory of smooth maps (new) | where her body map folds: a certified singular atlas | 3/2 | boldest (CCDO1) |
| DO4 | canalisation and developmental robustness (new) | canalisation as learned consequence shrinkage | 3/3 | original (both) |

## Core-operation round DP (candidates/op-round-DP/) (table written by the coordinator from two critiques, added 2026-12-15T14:47:06Z)

**Round DP (half pace; deepening; 2 designers; 2 critics CCDP1–CCDP2; no validation; 0 fatal). Most original: DP2 (both). Boldest: DP1 (both). Finding: buffering that never amplifies, at a stated price; reading the other keeps every branch of her body; buffering and memory share one evidence of consequence.**

| Id | Deepens | Core | Serious (CCDP1/2) | Named by |
|---|---|---|---|---|
| DP1 | DO1 + DO3 + DO2 | one branch-true reading on a per-block atlas | 4/2 | boldest (both) |
| DP2 | DO4 + DO1's memory | canalisation on one consequence evidence, one clock, decomposed scope | 5/3 | original (both) |

## Core-operation round DQ (candidates/op-round-DQ/) (table written by the coordinator from two critiques, added 2026-12-15T16:18:41Z)

**Round DQ (half pace, the last started under it; deepening; 2 designers; 2 critics CCDQ1–CCDQ2; no validation; 0 fatal). Most original: DQ2 (both). Boldest: DQ1 (both). Finding: buffering as a width, never a gain; a reading continuous across births; attribution to him is a cost-sharing problem.**

| Id | Deepens | Core | Serious (CCDQ1/2) | Named by |
|---|---|---|---|---|
| DQ1 | DP1 | one continuous reading on a stratified stationarity atlas | 4/3 | boldest (both) |
| DQ2 | DP2 | depth as width on pooled evidence, one counterfactual for him | 4/3 | original (both) |

## Core-operation round DR (candidates/op-round-DR/) (table written by the coordinator from one critique, added 2026-12-16T05:24:24Z)

**Round DR (daily pace; widening; 2 designers from new fields; 1 critic CCDR1; no validation; 0 fatal). Most original: DR1. Boldest: DR2. Finding: what comes from whom is one family with stated free choices; gain and buffering as shrinkage scaled by her own variation.**

| Id | Starts from | Core | Serious/minor (CCDR1) | Named by |
|---|---|---|---|---|
| DR1 | cost-sharing theory | presence ledger, one attribution by axioms | 4/8 | original |
| DR2 | efficient coding and divisive normalisation | lived normalisation of every gain and width | 3/8 | boldest |

## Core-operation round DS (candidates/op-round-DS/) (table written by the coordinator from one critique, added 2026-12-17T05:24:28Z)

**Round DS (daily pace; deepening; 2 designers; 1 critic CCDS1; no validation; 0 fatal). Most original: DS2. Boldest: DS1. Finding: no lived law may read a switch's cell; buffering unchanged by how the world is cut, once correlated cuts are whitened together.**

| Id | Deepens | Core | Serious/minor (CCDS1) | Named by |
|---|---|---|---|---|
| DS1 | DR2 | lived shrinkage, one selection row per direction | 3/8 | boldest |
| DS2 | DR1 | vertex ledger, one thinned record off the loop | 3/8 | original |

## Core-operation round DT (candidates/op-round-DT/) (table written by the coordinator from one critique, added 2026-12-18T05:26:51Z)

**Round DT (daily pace; deepening; 2 designers; 1 critic CCDT1; no validation; 0 fatal). Most original: DT1. Boldest: DT2. Finding: a forgetting clock in one accumulator must be one shared hazard; invariance to sampling rate belongs to the whole operation; stored statistics must move with her frame.**

| Id | Deepens | Core | Serious/minor (CCDT1) | Named by |
|---|---|---|---|---|
| DT1 | DS1 with DS2's lanes | lived law once: capped rate, one whitened outcome, rate-copula lanes | 3/8 | original |
| DT2 | DS2 | unit-free ledger, one cube, one frame | 2/7 | boldest |

## Core-operation round DU (candidates/op-round-DU/) (table written by the coordinator from one critique, added 2026-12-19T05:28:41Z)

**Round DU (daily pace; widening; 2 designers from new fields; 1 critic CCDU1; no validation; 0 fatal). Most original: DU1. Boldest: DU2. Finding: her state written only by surprise in continuous time; cycle certificates fail where inputs sum; what she can affect learned as a graph.**

| Id | Starts from | Core | Serious/minor (CCDU1) | Named by |
|---|---|---|---|---|
| DU1 | counting processes and point-process theory | one compensated write; arrivals, marks, clocks as intensities | 6/9 | original |
| DU2 | Bayesian nonparametrics and exchangeable feature allocation | exchangeable consequence graph; buffet and clock franchise | 5/8 | boldest |

## Core-operation round DV (candidates/op-round-DV/) (table written by the coordinator from one critique, added 2026-12-20T05:27:02Z)

**Round DV (daily pace; deepening; 2 designers; 1 critic CCDV1; no validation; 0 fatal). Most original: DV1. Boldest: DV2. Finding: belief and evidence share one intensity; she must not be surprised by her own acts; frame-rate invariance holds on the drift side only.**

| Id | Deepens | Core | Serious/minor (CCDV1) | Named by |
|---|---|---|---|---|
| DV1 | DU1 hosting DU2 | one intensity, latent paths, cone-certified compensated write | 4/9 | original |
| DV2 | DU2 | consequence graph in continuous time, OU factors, Cox arrivals | 2/8 | boldest |

## Core-operation round DW (candidates/op-round-DW/) (table written by the coordinator from one critique, added 2026-12-21T05:36:00Z)

**Round DW (daily pace; deepening; 2 designers; 1 critic CCDW1; no validation; 0 fatal). Most original: DW2. Boldest: DW1. Finding: what the operation can and cannot do, derived; a zero default at a switch's place is still a lived default; structure clocked by drift information.**

| Id | Deepens | Core | Serious/minor (CCDW1) | Named by |
|---|---|---|---|---|
| DW1 | DV1 hosting DV2 | one filter: own acts as inputs, drift clock, total gain | 4/9 | boldest |
| DW2 | DV2 | drift-clocked structure, logit-certified episodes, proximal span | 3/8 | original |

## Short-operation round EA (candidates/op-round-EA/) (consolidation under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-21T09:02:48Z)

**Round EA (3 extractors over reports 1–125; 3 candidates; 3 critics CCEA1–CCEA3; nothing trained; none out). Most promising: EA3 (CCEA1, CCEA2), EA2 (CCEA3). Boldest: EA2 (CCEA1, CCEA2), EA3 (CCEA3).**

| Id | State | Equations | Serious (CCEA1/2/3) | Params |
|---|---|---|---|---|
| EA1 | two-seat innovation SSM, fixed size | 3 | 3/3/4 | ~1.74 M |
| EA2 | store of lived futures, read by attention | 3 (repaired) | 3/4/4 | ~0.73 M |
| EA3 | elastoplastic two-seat fast weights | 3 (rewritten) | 2/3/3 | ~0.58 M |

## Short-operation round EB (candidates/op-round-EB/) (deepening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-21T09:25:32Z)

**Round EB (6 designers; 3 critics CCEB1–CCEB3; nothing trained; none out). Most promising: EB3 (all three). Boldest: EB4 (all three).**

| Id | Deepens | State | Equations (vs parent) | Serious (CCEB1/CCEB3) | Params |
|---|---|---|---|---|---|
| EB1 | EA3 | elastoplastic map, exact | 3 (shorter by count) | 2/2 | ~0.59 M |
| EB2 | EA2 | store of lived futures, keys recomputed | 3 (~32 % longer) | 2/2 | ~1.31 M |
| EB3 | EA3 + EA2 | map of lived futures (late write, up to 60 s) | 3 (shorter) | 2/2 | ~0.85 M |
| EB4 | EA2 + EA3 | store and map joined by learned replay | 3 (shorter) | 2/2 | ~0.93 M |
| EB5 | EA1 | two-seat SSM with plastic surprise map | 3 (~25 % longer) | 2/2 | ~1.50 M |
| EB6 | — | shared harness and handles to Claude (specification) | exempt | 1/2 | — |

## Short-operation round EC (candidates/op-round-EC/) (widening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-21T09:50:04Z)

**Round EC (6 designers, 3 from new fields; 3 critics CCEC1–CCEC3; nothing trained; none out). Most promising: EC1 (CCEC1, CCEC2), EC6 (CCEC3). Boldest: EC4 (CCEC2, CCEC3), EC6 (CCEC1).**

| Id | From | State | Equations (vs parent) | Serious (CCEC1/2/3) | Params |
|---|---|---|---|---|---|
| EC1 | EB3 + EB1 | map family, one code base | 3 (state lines shorter) | 1/2/0 | ~0.97 M |
| EC2 | EB4 ⊕ EB3 | store and map joined, one read | 3 (same count) | 2/2/1 | ~0.92 M |
| EC3 | EB5 + EB3 | two-seat SSM that anticipates | 3 (~26 % longer) | 1/1/1 | ~0.94 M |
| EC4 | new: point processes | two-seat neural Hawkes over learned units | 3 (~5 % shorter) | 1/2/2 | ~1.0 M |
| EC5 | new: dialogue models | two towers, 30-s window, compressive memory | 3 per layer | 1/1/1 | ~1.0 M |
| EC6 | new: adaptive filtering | certainty-weighted map (Kalman) | 3 (not longer) | 1/1/0 | ~0.91 M |

## Short-operation round ED (candidates/op-round-ED/) (deepening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-21T10:22:29Z)

**Round ED (6 designers; 3 critics CCED1–CCED3; nothing trained; none out). Most promising: ED1 (CCED1, CCED2), ED2 as ED1's certainty setting (CCED3). Boldest: ED5 (CCED2, CCED3), ED3 (CCED1).**

| Id | Deepens | State | Equations (vs parent) | Serious (CCED1/2/3) | Params |
|---|---|---|---|---|---|
| ED1 | EC1 + EC6 | one map code base, size and certainty settings | 3 per setting (~10 % longer) | 1/3/1 | ~0.93–0.97 M |
| ED2 | EC6 | certainty that counts confirmations | 3 (~2 % shorter) | 2/2/0 | ~0.94–1.03 M |
| ED3 | EC2 ⊕ EC6 | store and certainty map (J-C) | 3 (~20 % longer than EC2) | 2/2/1 | ~1.06 M |
| ED4 | EC3 | two-seat SSM, error-correcting | 3 (~10 % longer) | 1/0/0 | ~0.98 M |
| ED5 | EC4 ⊕ map | event time relaxing to a lived map (J-M) | 3 (~12 % longer) | 1/1/1 | ~1.0 M |
| ED6 | EC5 | two towers, selective correcting memory | 3 per layer (~5 % longer) | 1/0/0 | ~1.0 M |

## Short-operation round EE (candidates/op-round-EE/) (deepening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-21T10:55:13Z)

**Round EE (6 designers incl. harness v4; 3 critics CCEE1–CCEE3; nothing trained; none out). Most promising: EE1 (CCEE1, CCEE2), EE2 (CCEE3). Boldest: EE4 (all three).**

| Id | Deepens | State | Equations (vs parent) | Serious (CCEE1/2/3) | Params |
|---|---|---|---|---|---|
| EE1 | ED1 + ED2 | map code base, frozen; size/certainty × delta/per-slot | 3 per setting (same) | 1/1/1 | ~0.93–0.98 M |
| EE2 | ED3 | store and certainty map, exact joint gain | 3 (~12 % longer) | 1/1/1 | ~1.07 M |
| EE3 | ED4 | two-seat SSM on the shared map, keep side | 3 (~5 % longer) | 1/1/0 | ~1.07 M |
| EE4 | ED5 | event-time map reaching a minute | 3 (same) | 1/1/1 | ~1.08 M |
| EE5 | ED6 | two towers, delta values, counting coverage | 3, at the edge (~25 % longer) | 1/0/0 | ~1.0 M |
| EE6 | harness | harness v4 configuration table (specification) | exempt | 1/2/4 | — |

## Short-operation round EF (candidates/op-round-EF/) (widening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-21T11:29:18Z)

**Round EF (6 designers incl. harness v5, three from new fields; 3 critics CCEF1–CCEF3; nothing trained; none out). Most promising: EF1 (all three). Boldest: EF4 (CCEF1), EF6 (CCEF2, CCEF3).**

| Id | Parent or field | State | Equations (vs parent) | Serious (CCEF1/2/3) | Params |
|---|---|---|---|---|---|
| EF1 | EE1 + EE2 + EE3 | map code base, final; store and hold as flags | 3 per setting (same; +22–31 % store on) | 1/4/1 | ~0.97–1.09 M |
| EF2 | EE5 | two towers, coverage as precision (EE5-K) | 3 (lines −10 %) | 1/1/1 | ~1.0 M |
| EF3 | harness | harness v5 configuration table (specification) | exempt | 0/2/3 | — |
| EF4 | latent causes, changepoints | a new cause instead of overwriting | 3 (+19 %) | 1/1/1 | ~0.95 M |
| EF5 | volatility, neuromodulation | changeability as state | 3 (+13–27 %) | 2/1/1 | ~1.0 M |
| EF6 | TD learning, γ-models | map of discounted futures | 3 (+8–20 %) | 1/1/1 | ~1.0 M |

## Short-operation round EG (candidates/op-round-EG/) (deepening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-21T12:04:18Z)

**Round EG (6 designers incl. harness v6; 3 critics CCEG1–CCEG3; nothing trained; none out). Most promising: EG1 (all three). Boldest: EG2 (CCEG1), EG3 (CCEG2, CCEG3).**

| Id | Deepens | State | Equations (vs parent) | Serious (CCEG1/2/3) | Params |
|---|---|---|---|---|---|
| EG1 | EF1 | map code base v2; hosts cause, vol, td | 3 per setting (same; certainty line +7–15 %) | 1/2/1 | ~1.0 M |
| EG2 | EF4 | one cause per moment, inside EG1 | 3 (+6–9 %) | 1/1/2 | ~0.97 M |
| EG3 | EF6 | TD futures, calibrated and guarded | 3 per arm (−7 % to +10 %) | 1/1/2 | ~1.0–1.1 M |
| EG4 | EF5 | changeability with the HGF step | 3 (−4 % to +3 %) | 1/1/2 | ~1.03 M |
| EG5 | EF2 | familiarity or precision | 3 per arm (+1–3 %) | 1/1/1 | ~1.0 M |
| EG6 | harness | harness v6 configuration table (specification) | exempt | 0/3/1 | — |

## Short-operation round EH (candidates/op-round-EH/) (deepening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-21T12:34:29Z)

**Round EH (6 designers incl. a new join and harness v7; 3 critics CCEH1–CCEH3; nothing trained; none out). Most promising: EH1 (all three). Boldest: EH3 (all three).**

| Id | Deepens | State | Equations (vs parent) | Serious (CCEH1/2/3) | Params |
|---|---|---|---|---|---|
| EH1 | EG1 | map code base v3; hosts cause, vol, td, vol × td | 3 per setting (own lines same; +2.3 % overall) | 1/1/0 | ~1.0 M |
| EH2 | EG2 | causes, numerically safe and scale-free | 3 (+1.7 %) | 0/1/1 | ~0.97 M |
| EH3 | EG2 × EG3 | causes of discounted futures (new join) | 3 (+14 % on EG3-C) | 1/1/1 | ~0.97 M |
| EH4 | EG3 | TD on the lived part | 3 per arm (same; A ~+6 %) | 1/1/1 | ~1.0–1.1 M |
| EH5 | EG4 + EG5 | changeability and precision, consistent at every level | 3 per family and arm (+6 %; 0/+7 %) | 0/2/1 | ~1.0 M each |
| EH6 | harness | harness v7 (specification) | exempt | 0/3/2 | — |

## Short-operation round EI (candidates/op-round-EI/) (widening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-21T13:11:15Z)

**Round EI (6 designers incl. harness v8, four from new fields; 3 critics CCEI1–CCEI3; nothing trained; none out). Most promising: EI1 (all three). Boldest: EI5 (all three).**

| Id | Parent or field | State | Equations (length) | Serious (CCEI1/2/3) | Params |
|---|---|---|---|---|---|
| EI1 | EH1 (+ EH3, EH4) | map code base v4 | 3 per setting (own lines same) | 2/0/1 | ~1.0 M |
| EI2 | harness | harness v8 (specification) | exempt | 0/3/0 | — |
| EI3 | dyadic coupling dynamics | coupling slopes with joint certainty | 3 (−13 % / +14 %) | 1/0/1 | ~0.7–1.0 M |
| EI4 | continuous-time event models | flow, learned events, intensities | 3 (+27 %) | 1/2/2 | ~1.0 M |
| EI5 | internal models of the other | forward and inverse models, his expectation of her | 3 (+41 %) | 1/2/1 | ~0.8 M |
| EI6 | persistence across timescales | chain of levels per association, momentum | 2–3 (−6 % / +15 %) | 1/1/0 | ~1.3 M |

## Short-operation round EJ (candidates/op-round-EJ/) (deepening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-21T13:42:18Z)

**Round EJ (6 designers incl. code base v5 and harness v9; 3 critics CCEJ1–CCEJ3; nothing trained; none out). Most promising: EJ1 (all three). Boldest: EJ4 (all three).**

| Id | Parent | State | Equations (length vs parent) | Serious (CCEJ1/CCEJ3) | Params |
|---|---|---|---|---|---|
| EJ1 | EI1 (+ EI3, EI6 hosted) | map code base v5 | 3 per setting (own lines =; −2.0 % / −0.3 %) | 1/0 | ~1.0 M |
| EJ2 | EI3 | coupling, certainty per write group | 3 (+17 %) | 0/0 | ~0.7 M |
| EJ3 | EI4 | flow, learned events, non-arrival mark | 3 (−5.3 %) | 1/1 | ~1.0 M |
| EJ4 | EI5 | bounded forward and inverse models | 3 (+4.4 %) | 1/0 | ~0.8 M |
| EJ5 | EI6 | chain of levels, masked momentum | 2–3 (= / +2.6 %) | 0/0 | ~1.3 M |
| EJ6 | EI2 | harness v9 (specification) | exempt | 0/1 | — |

## Short-operation round EK (candidates/op-round-EK/) (deepening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-21T14:13:42Z)

**Round EK (6 designers incl. code base v6 and harness v10; 3 critics CCEK1–CCEK3; nothing trained; none out). Most promising: EK1 (all three). Boldest: EK2 (CCEK2, CCEK3) or EK4 (CCEK1).**

| Id | Parent | State | Equations (length vs parent) | Serious (CCEK1/CCEK3) | Params |
|---|---|---|---|---|---|
| EK1 | EJ1 (+ EJ2–EJ5 hosted) | map code base v6 | 3 per setting (own lines =; hosted +6.7 % / +0.9 %) | 1/0 | ~1.0–1.3 M |
| EK2 | EJ2 | coupling, exact concurrent writes | 3 (+1.9 %) | 1/0 | ~0.7–0.94 M |
| EK3 | EJ3 | events, non-arrival scoped | 3 (=) | 0/0 | ~1.0 M |
| EK4 | EJ4 | forward and inverse models, order 1+ | 3 (=) | 1/1 | ~0.83 M |
| EK5 | EJ5 | chain, share-normalised momentum | 2–3 (= / +4.8 %) | 0/0 | ~1.3 M |
| EK6 | EJ6 | harness v10 (specification) | exempt | 0/1 | — |

## Short-operation round EL (candidates/op-round-EL/) (widening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-21T14:46:48Z)

**Round EL (6 designers incl. code base v7 + harness v11, four from new fields; 3 critics CCEL1–CCEL3; nothing trained; none out). Most promising: EL1 (CCEL1, CCEL2) or EL2 (CCEL3). Boldest: EL3 (CCEL2, CCEL3) or EL5 (CCEL1).**

| Id | Parent or field | State | Equations (length) | Serious (CCEL1/CCEL3) | Params |
|---|---|---|---|---|---|
| EL1 | EK1 + EK6 | code base v7 + harness v11 | 3 per setting (+0.7 %) | 1/1 | ~1.0–1.3 M |
| EL2 | EK4 + EK2 + EK3 | Principle 3 complete (her body map reads him) | 3 (= / +22–27 %) | 1/1 | ~1.0 M + frozen R |
| EL3 | motor control (efference copy) | generator of her acts, efference re-entry | 3 (hosted 650) | 0/2 | +0.66 M |
| EL4 | interoception and allostasis | 8 satiable slow body variables per seat | 3 (+15 %) | 0/0 | +0.10 M |
| EL5 | rough paths and CDEs | linear neural CDE on both people's paths | 3 (+11–13 %) | 1/2 | ~0.2 M core |
| EL6 | test-time-trained memory | per-conversation network, learned inner loss | 3 (+12 %) | 1/0 | +0.32 M |

## Short-operation round EM (candidates/op-round-EM/) (deepening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-21T15:17:29Z)

**Round EM (6 designers incl. code base v8 + harness v12; 3 critics CCEM1–CCEM3; nothing trained; none out). Most promising: EM1 as v8.1 (CCEM2), EM2 (CCEM3) or EM6 (CCEM1). Boldest: EM3 (all three).**

| Id | Parent or field | State | Equations (length) | Serious (CCEM1/CCEM3) | Notes |
|---|---|---|---|---|---|
| EM1 | EL1 | code base v8 + harness v12 | 3 per setting (identical) | 1/1 | staged phase 0 |
| EM2 | EL2 | Principle 3 hosted | 3 (= / +2 tokens) | 0/1 | per-target mask |
| EM3 | EL3 + EL4 | her acts hosted; J-ae | 3 (729 / 790) | 2/1 | need-free twin |
| EM4 | EL4 | body variables inside the chain (J-b2) | 3 (+17.5 %) | 1/0 | log-space rates |
| EM5 | EL5 | linear neural CDE, repaired | 3 (+8 %) | 1/0 | "off" is off |
| EM6 | EL6 | test-time memory split by person | 3 (+11.4 %) | 1/1 | Gauss–Newton step |

## Short-operation round EN (candidates/op-round-EN/) (deepening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-22T00:28:39Z)

**Round EN (6 designers incl. code base v9 + harness v13; 3 critics CCEN1–CCEN3; nothing trained; none out). Most promising: EN6 (CCEN1, CCEN2) or EN4 (CCEN3). Boldest: EN3 (all three).**

| Id | Parent or field | State | Equations (length) | Serious (CCEN1/CCEN3) | Notes |
|---|---|---|---|---|---|
| EN1 | EM1 | code base v9 + harness v13 | 3 per setting (identical) | 1/1 | D19 reference to replace |
| EN2 | EM2 | Principle 3 final | 3 (identical) | 0/0 | D19: his step through her body map |
| EN3 | EM3 + EM4 | J-ae′ final | 3 (892, +12.9 %) | 0/0 | ϑ_N only at the need-free twin |
| EN4 | EM4 | body on the absence clock | 3 (624, −2.2 %) | 0/0 | one body map for both seats |
| EN5 | EM5 | time as a path, final | 3 (303, +1.7 %) | 0/0 | bounded clock fixed point |
| EN6 | EM6 | test-time memory, final | 3 (353, +3.5 %) | 1/0 | shrink ladder; `drain_scope` |

## Short-operation round EO (candidates/op-round-EO/) (widening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-22T01:11:19Z)

**Round EO (6 designers incl. code base v10 + harness v14, four from new fields; 3 critics CCEO1–CCEO3; nothing trained; none out). Most promising: EO2 (CCEO1, CCEO2) or EO5 (CCEO3). Boldest: EO6 (all three).**

| Id | Parent or field | State | Equations (length) | Serious (CCEO1/CCEO3) | Notes |
|---|---|---|---|---|---|
| EO1 | EN1 | code base v10 + harness v14 | 3 per setting (2,954, −0.3 %) | 0/0 | slot contract |
| EO2 | EN6 + EN3 | test-time memory with her acts (J-ta″) | 3 (723) | 0/0 | codable now |
| EO3 | temporal point processes | state at boundaries; competing-risks likelihood | 3 (538 / 435) | 1/0 | clock per person owed |
| EO4 | Koopman operators | diagonal linear dynamics in a learned lift | 3 (283) | 1/0 | normaliser with gradient owed |
| EO5 | developmental contingency detection | decayed contingency tables at 4 lags | 3 (285) | 1/0 | shortest comparable |
| EO6 | causal inference under feedback | influence from unpredicted act parts | 3 (549) | 1/2 | instrument only live |

## Short-operation round EP (candidates/op-round-EP/) (deepening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-22T01:44:08Z)

**Round EP (6 designers incl. code base v10.1 + harness v15; 3 critics CCEP1–CCEP3; nothing trained; none out). Most promising: EP2 (CCEP1, CCEP2) or EP6 (CCEP3). Boldest: EP5 (all three).**

| Id | Parent or field | State | Equations (length) | Serious (CCEP1/CCEP3) | Notes |
|---|---|---|---|---|---|
| EP1 | EO1 | code base v10.1 + harness v15 | 3 per setting (identical) | 0/0 | family protocol to fit |
| EP2 | EO2 | test-time memory with her acts, final | 3 (723 / 792) | 0/0 | writer-span step an arm |
| EP3 | EO4 | Koopman, final | 3 (285, +2) | 0/0 | plain-PyTorch scan |
| EP4 | EO5 | contingency, final | 3 (285, identical) | 1/0 | sustained bleed owed |
| EP5 | EO6 | influence, final | 3 (567, +3.3 %) | 1/0 | leverage and ridge owed |
| EP6 | EO3 + EO5 | timed contingency (J-tc) | 3 (560 / 663) | 0/0 | clock per person |

## Short-operation round EQ (candidates/op-round-EQ/) (deepening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-22T02:22:51Z)

**Round EQ (6 designers incl. code base v10.2 + harness v16; 3 critics CCEQ1–CCEQ3; nothing trained; none out). Most promising: EQ6 (CCEQ1, CCEQ3) or EQ2 (CCEQ2). Boldest: EQ5 (all three).**

| Id | Parent or field | State | Equations (length) | Serious (CCEQ1/CCEQ3) | Notes |
|---|---|---|---|---|---|
| EQ1 | EP1 | code base v10.2 + harness v16 | 3 per setting (identical) | 0/0 | guard must admit EQ5 (CCEQ2 serious) |
| EQ2 | EP2 | test-time memory with her acts, frozen | 3 (723 / 805) | 0/0 | span only as gate cells |
| EQ3 | EP3 | Koopman, frozen | 3 (285, identical) | 0/0 | `learned` separable |
| EQ4 | EP4 | contingency, frozen | 3 (285, identical) | 0/0 | three-layer bleed repair |
| EQ5 | EP5 | influence, frozen | 3 (618, +9.0 %) | 0/0 | exact partial solve |
| EQ6 | EP6 | timed contingency, final | 3 (560 / 663, identical) | 0/0 | J-tc-inn with compensator |

## Short-operation round ER (candidates/op-round-ER/) (widening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-22T03:02:44Z)

**Round ER (6 designers, four from new fields, incl. code base v10.3 + harness v17; 3 critics CCER1–CCER3; nothing trained; none out). Most promising: ER1 (CCER3), ER2 (CCER2) or ER3 (CCER1). Boldest: ER3 (CCER3) or ER4 (CCER1, CCER2).**

| Id | Parent or field | State | Equations (length) | Serious (CCER1/CCER3) | Notes |
|---|---|---|---|---|---|
| ER1 | allostasis and homeostatic RL | satiable body variables, valued ring | 3 (526, +20 % on J-b1) | 1/0 | ϑ_N's first site |
| ER2 | spoken-dialogue turn-taking | voice-activity projection with memory | 3 (464, −35 % on EQ6) | 1/0 | leak test |
| ER3 | sequential testing | e-process bank on timed contingency | 3 (941, +32 %) | 1/0 | anytime-valid evidence |
| ER4 | complementary learning systems | replay-written tagged store | 3 (461, +10–20 %) | 0/0 | Principle 10 |
| ER5 | EQ1 | code base v10.3 + harness v17 | 3 per setting (identical) | 1/0 | one guard definition |
| ER6 | EQ4, EQ5, EQ6 | guards closed; J-tc-a | 3 (J-tc-a 1,038) | 0/0 | ghost draw |

## Short-operation round ES (candidates/op-round-ES/) (deepening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-22T03:36:44Z)

**Round ES (6 designers incl. code base v10.4 + harness v18; 3 critics CCES1–CCES3; nothing trained; none out). Most promising: ES2 (CCES1, CCES3) or ES3 (CCES2). Boldest: ES4 (CCES1, CCES3) or ES5's join (CCES2).**

| Id | Parent or field | State | Equations (length) | Serious (CCES1/CCES3) | Notes |
|---|---|---|---|---|---|
| ES1 | ER5 | code base v10.4 + harness v18 | 3 per setting (identical) | 1/0 | admits no ES family yet |
| ES2 | ER1 | satiable body run-ready, J-allo-a | 3 (547, +4.7 %) | 1/0 | full-step value |
| ES3 | ER2 | turn-taking projection run-ready | 3 (475, +3 %) | 0/0 | peak-anchored leak rule |
| ES4 | ER3 + ER6 | evidence bank; J-tc-a-e | 3 (992, +6 %; 1,225, +20 %) | 0/0 | growth proposition |
| ES5 | ER4 + ER1 | replay final; J-rp-hq | 3 (461; 777) | 0/0 | need-biased replay refused |
| ES6 | ER6 | J-tc-a frozen | 3 (1,045, +0.7 %) | 0/0 | ghost law per regime |

## Short-operation round ET (candidates/op-round-ET/) (deepening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-22T04:07:49Z)

**Round ET (6 designers incl. code base v10.5 + harness v19; 3 critics CCET1–CCET3; nothing trained; none out). Most promising: ET5 (CCET1, CCET2) or ET2 (CCET3). Boldest: ET4 (all three).**

| Id | Parent or field | State | Equations (length) | Serious (CCET1/CCET3) | Notes |
|---|---|---|---|---|---|
| ET1 | ES1 | code base v10.5 + harness v19 | 3 per setting (identical) | 1/0 | admits no ET family yet; CCET2: 2 serious code items |
| ET2 | ES2 | satiable body final, J-allo-a frozen | 3 (547, identical) | 0/0 | revival reach 0.185 |
| ET3 | ES5 + ES2 | replay's need join on the body's law | 3 (828, +6.6 %) | 0/0 | second lesion booked |
| ET4 | ES4 + ES6 | J-tc-a-e frozen; H; swap arm | 3 (1,259, +3 %; H 1,020) | 0/0 | anytime-valid arm live |
| ET5 | ES3 | turn-taking final; J-vp-n | 3 (475, identical; 748) | 0/0 | centred clip at 0 tokens |
| ET6 | ES6 + EQ2/4/5 | act lines under one contract | 3 (1,045, identical) | 0/0 | fresh-draw arm kept out |

## Short-operation round EU (candidates/op-round-EU/) (widening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-22T04:37:13Z)

**Round EU (6 designers incl. code base v10.6 + harness v20, three from new fields; 3 critics CCEU1–CCEU3; nothing trained; none out). Most promising: EU2 (all three). Boldest: EU5 (CCEU1, CCEU2) or EU6 (CCEU3).**

| Id | Parent or field | State | Equations (length) | Serious (CCEU1/CCEU3) | Notes |
|---|---|---|---|---|---|
| EU1 | ET1 | code base v10.6 + harness v20 | 3 per setting (identical) | 1/0 | body law two code objects (with EU2) |
| EU2 | ET2 + ET3 + ET5 | need family on one body law | 3 (541; 749; 823) | 0/0 | one need port |
| EU3 | ET4 + ET6 | acts line of record (H) | 3 (1,020) | 0/0 | crossings read by nothing |
| EU4 | new field: line attractors, slow manifolds | 32-number slow state | 3 (312, −34 % against J-vp) | 1/0 | no attractor as set up |
| EU5 | new field: differentiable SMC | 16 weighted hypotheses | 3 (495, +10.7 % against Setting C) | 1/0 | dropped mass to carry |
| EU6 | new field: constructed emotion, category learning | up to 64 unnamed categories | 3 (488, +40 % against EH2) | 0/1 | rebirth on inherited slot |

## Short-operation round EV (candidates/op-round-EV/) (deepening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-22T05:09:46Z)

**Round EV (6 designers incl. code base v10.7 + harness v21; 3 critics CCEV1–CCEV3; nothing trained; none out). Most promising: EV5 (CCEV2, CCEV3) or EV2 (CCEV1). Boldest: EV3 (CCEV1, CCEV2) or EV4 with J-cat-b (CCEV3).**

| Id | Parent or field | State | Equations (length) | Serious (CCEV1/CCEV3) | Notes |
|---|---|---|---|---|---|
| EV1 | EU1 | code base v10.7 + harness v21 | 3 per setting (identical) | 1/0 | body still two texts (with EV5) |
| EV2 | EU4 | slow manifold run-ready; hard-tanh variant; J-sm·𝒮 | 3 (312; 322; 612) | 0/0 | forgetting bound proved |
| EV3 | EU5 | particle state final; J-ps·sm | 3 (495; 543) | 0/0 | unbiased at any strength |
| EV4 | EU6 | unnamed categories final; J-cat-b | 3 (546, +12 %; 704) | 0/0 | no remnant |
| EV5 | EU2 | need family frozen | 3 (identical) | 1/0 (shared) | module of record |
| EV6 | EU3 | acts line frozen; J-ct-ag·h | 3 (1,020; 725) | 0/0 | crossings formed nowhere |

## Short-operation round EW (candidates/op-round-EW/) (deepening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-22T05:33:48Z)

**Round EW (6 designers incl. code base v10.8 + harness v22; 3 critics CCEW1–CCEW3; nothing trained; none out). Most promising: EW5 (CCEW2, CCEW3) or EW2 (CCEW1). Boldest: EW4 with its new joins (CCEW2, CCEW3) or EW3 (CCEW1).**

| Id | Parent or field | State | Equations (length) | Serious (CCEW1/CCEW3) | Notes |
|---|---|---|---|---|---|
| EW1 | EV1 | code base v10.8 + harness v22 | 3 per setting (identical) | 2/1 (all shared) | one body text; 24 items for v10.9 |
| EW2 | EV2 | slow manifold final; J-sm·𝒮·h; J-sm-b | 3 (312; 322; 612; new 621, 630) | 1 (shared)/0 | step module filed |
| EW3 | EV3 | particle state; J-ps·sm; stop-gradient arm | 3 (495; 543; new 500) | 1 (shared)/1 (shared) | forgetting re-proved on the current step |
| EW4 | EV4 | unnamed categories; J-cat-b; J-cat-b·n; J-sm·cat | 3 (546; 704; new 793, 701) | 1 (shared)/0 | rules ordered |
| EW5 | EV5 | need family first-wave freeze | 3 (identical) | 0/0 | eight named sets, none chosen |
| EW6 | EV6 | acts line hosted | 3 (1,020; 725) | 1 (shared)/0 | coverage guard to be repaired |

## Short-operation round EX (candidates/op-round-EX/) (widening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-22T06:06:27Z)

**Round EX (6 designers incl. code base v10.9 + harness v23, four from new fields; 3 critics CCEX1–CCEX3; nothing trained; none out). Most promising: EX4 (CCEX1, CCEX2) or EX3 (CCEX3). Boldest: EX6 (CCEX1, CCEX3) or EX5 (CCEX2).**

| Id | Parent or field | State | Equations (length) | Serious (CCEX1/CCEX2/CCEX3) | Notes |
|---|---|---|---|---|---|
| EX1 | EW1 | code base v10.9 + harness v23 | 3 per setting (identical) | 0/list of 20/2 | imports owners' files |
| EX2 | EW6, EW4, EW5 | run-time rules and guards | 3 (identical) | 0/0/1 | coverage guard repaired |
| EX3 | new: port-Hamiltonian systems | two seats exchanging through a port | 3 (370) | 1/1/shared | bounded for any weights |
| EX4 | new: reaction networks | 8 pools of 5 converting quantities | 3 (291) | 0/2/1 | holds a switch (proved for S = 2) |
| EX5 | new: vector symbolic computing | bound code, 520 complex | 3 (420) | 0/1/1 | inside a diagonal state-space model |
| EX6 | new: dynamic neural fields | four peaks on learned tori | 3 (394) | 0/1/0 | price up to twice as filed |

## Short-operation round EY (candidates/op-round-EY/) (deepening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-22T06:35:44Z)

**Round EY (6 designers incl. code base v10.10 + harness v24; 3 critics CCEY1–CCEY3; nothing trained; none out; EY5's line parked, untested). Most promising: EY2 (all three). Boldest: EY4 (CCEY1, CCEY3) or EY3 (CCEY2).**

| Id | Parent | State | Equations (length; join) | Notes |
|---|---|---|---|---|
| EY1 | EX1, EX2 | code base v10.10 + harness v24 | 3 per setting (identical) | 17 items for v10.11 |
| EY2 | EX4 | reaction network, ordered | 3 (287; 587) | holding proved on any grid; no three-way exclusion |
| EY3 | EX3 | exchange state, port that can open | 3 (457; 751) | his seat can be drained alone |
| EY4 | EX6 | neural field, one plan per field | 3 (394; 694) | learned-or-kept cell |
| EY5 | EX5 | bound code, judged | 3 (343; none) | parked, untested |
| EY6 | EW5, EW6, EW3, EW4 | first wave made ready | 3 per setting (identical) | engine code still to be written |

## Short-operation round EZ (candidates/op-round-EZ/) (deepening under the operator decision of 2026-12-21; table written by the coordinator from three critiques, added 2026-12-22T06:59:13Z)

**Round EZ (6 designers incl. code base v10.11 + harness v25; 3 critics CCEZ1–CCEZ3; nothing trained; none out). Most promising: EZ2 (all three). Boldest: EZ3 (CCEZ2, CCEZ3) or EZ4's neural field (CCEZ1).**

| Id | Parent | State | Equations (length; join) | Notes |
|---|---|---|---|---|
| EZ1 | EY1 | code base v10.11 + harness v25 | 3 per setting (identical) | 27 items for v10.12 |
| EZ2 | EY2 | reaction network, ready to code | 3 (287; 580 in EZ5's text) | holds only near balance |
| EZ3 | EY2, CCEY3 | reaction network, one row per person | 3 (300; 607) | his part drained alone, can refill |
| EZ4 | EY3, EY4 | exchange state; neural field | 3 each (457; 394) | PH-u's birth to repair |
| EZ5 | EY2–EY4, EW5 | three body joins | 3 each (580 / 670 / 741) | one need read; hold test to repair |
| EZ6 | EY6 | first wave, buildable | 3 per setting (identical) | 29 files to create |

## Short-operation round FA (candidates/op-round-FA/) (widening; design only since the operator decision of 2026-12-22; table written by the coordinator from three critiques, added 2026-12-22T07:25:25Z)

**Round FA (6 designers; 3 critics CCFA1–CCFA3; nothing trained; none out). Most promising: FA5 (CCFA1, CCFA2) or FA2 (CCFA3). Boldest: FA6 (all three). Best join, all three: FA5 with FA2's one-way influence.**

| Id | Origin | The idea | Notes |
|---|---|---|---|
| FA1 | motor synergies | what is under way, and what will finish it | make waiting exact |
| FA2 | competing populations | any number of exclusive conditions that may hand over | assumes least about people |
| FA3 | non-commuting rotations | the order of events kept without fading the past | rests |
| FA4 | immune memory | growth that slows with recognition | kept as a factor |
| FA5 | EZ2, EZ3 | reaction network on an energy | holds by strength alone |
| FA6 | EZ4, EZ5 | a need and what is held shape each other | three hidden rules to remove |

## Short-operation round FB (candidates/op-round-FB/) (deepening; design only; table written by the coordinator from three critiques, added 2026-12-22T07:43:12Z)

**Round FB (5 designs, FB2 not written; 3 critics CCFB1–CCFB3; nothing trained; none out). Most promising: FB1 (CCFB1, CCFB3) or FB5 (CCFB2). Boldest: FB4 (CCFB1, CCFB3) or FB3 (CCFB2). All joins use FB1's movement.**

| Id | Parent | The idea | Notes |
|---|---|---|---|
| FB1 | FA5, FA2 | hold and hand over with one free table of influence | the form the others are written in |
| FB2 | FA6, FA5 | needs with an object | not written (safety stop) |
| FB3 | FA1, FA5 | until its course has run | free the record so it can be renewed |
| FB4 | FA5, CCFA2 | portrait and condition | free which moments count |
| FB5 | FA2, FA5 | two people, one law | start from learned influence; mirrored channels |
| FB6 | FA4, FA5 | memory of what mattered: her own change | ingredient |

## Short-operation round FC (candidates/op-round-FC/) (deepening; design only; table written by the coordinator from three critiques, added 2026-12-22T07:59:39Z)

**Round FC (6 designers; 3 critics CCFC1–CCFC3; nothing trained; none out). Most promising: FC2 (CCFC2, CCFC3) or FC1 (CCFC1). Boldest: FC4 (CCFC2, CCFC3) or FC2 (CCFC1). Joins: FC2's movement (CCFC2, CCFC3) or FB1's (CCFC1), each with FC1's numbers for the pair.**

| Id | Parent | The idea | Notes |
|---|---|---|---|
| FC1 | FB1, FB5, FB3 | the join in depth | one check for holding; keep the pair's numbers bounded |
| FC2 | FB1, CCFB2 | how firmly: a table written by the moment | a guess and strength in one law |
| FC3 | FB3, FB1 | a course that can be renewed | record as a slower pool; length optional |
| FC4 | FB4, FB5, FB6 | one law of lasting change | too long for a join; kept as theory |
| FC5 | FB1, CCFB1 | held by movement | analysis of FB1's form |
| FC6 | FB5, FB1 | openness: what I hold times what you hold | one term for a join |

## Short-operation round FD (candidates/op-round-FD/) (widening; design only; table written by the coordinator from three critiques, added 2026-12-22T08:15:10Z)

**Round FD (6 designers, four from new fields; 3 critics CCFD1–CCFD3; nothing trained; none out). Most promising: FD5 (all three). Boldest: FD3 (all three). Joins (all three): FC2's table, held as a guess about him and lived as a course for herself.**

| Id | Origin | The idea | Notes |
|---|---|---|---|
| FD1 | error-correcting codes | agreement of parts; how often a voice is counted | instrument for reading false firmness |
| FD2 | limited memory | she is at one place | keep the lived course, drop the price |
| FD3 | precedent in law; writing of history | what it was, against what is now | only new ability of the round |
| FD4 | common ground; shared traces | one table for the pair | ingredient; one direction only in living |
| FD5 | FC2, FC1 | the table that the moment writes | take her own look out of the rates |
| FD6 | FB1, FC6, CCFC2 | a state that is somewhere | its questions are kept for every design |

## Short-operation round FE (candidates/op-round-FE/) (deepening; design only; table written by the coordinator from three critiques, added 2026-12-22T08:28:38Z)

**Round FE (6 designers; 3 critics CCFE1–CCFE3; nothing trained; none out). Most promising: FE1 (all three). Boldest: FE3 (CCFE2, CCFE3), FE6 (CCFE1). Carried on: the operation in the summary of report.md, three equations and six assignments, from section 5 of CCFE1.**

| Id | Builds on | The idea | Notes |
|---|---|---|---|
| FE1 | FD5, FD2 | held as a guess, lived as a course | the frame; its J is dropped |
| FE2 | FD5, CCFD1 | what fixes the quantities | instrument: rates are read with a range |
| FE3 | FD3 | a case that lasts by being lived by | a pool of five may hold the smallest case |
| FE4 | FD1, FD5 | doubt that parts share | reserve |
| FE5 | FD6, FD2 | small acts that do not add up | already within the table |
| FE6 | FD4, FD5 | what a look has come to do | his own dictionary goes to FF5 |

## Short-operation round FF (candidates/op-round-FF/) (deepening; design only; table written by the coordinator from three critiques, added 2026-12-22T08:44:01Z)

**Round FF (6 designers; 3 critics CCFF1–CCFF3; nothing trained; none out). Most promising: FF4 (all three). Boldest: FF5 (all three). Carried on: the operation in the summary of report.md, three equations and six assignments.**

| Id | Builds on | The idea | Notes |
|---|---|---|---|
| FF1 | FE1, FE2 | what is seen needs no witness | marks leave the rates; training questions |
| FF2 | FE1, FE4, FE5 | where, but not how fast | alternative for how parts hear each other; tested in FG5 |
| FF3 | FE1 | what only she knows | rates read guesses; pair set aside |
| FF4 | FE3, FE4 | a first use for hidden things | hearing is the read turned round |
| FF5 | FE6 | his own dictionary | resting face and loudness in z |
| FF6 | FE3 | cases that follow one another | reading of order; turned aim in reserve |

## Short-operation round FG (candidates/op-round-FG/) (widening; design only; table written by the coordinator from three critiques, added 2026-12-22T08:57:54Z)

**Round FG (6 designers, four from new fields; 3 critics CCFG1–CCFG3; nothing trained; none out). Most promising: FG3 (all three). Boldest: FG2 (all three). Carried on: the operation in the summary of report.md, the same in all three critiques, three equations and six assignments.**

| Id | Origin | The idea | Notes |
|---|---|---|---|
| FG1 | music and metre | when | explains; start for training |
| FG2 | acting, mask and rite | what is shown and what is held | factor m in the read |
| FG3 | arches, reefs, plant cover | mutual support | one table per person, own places, average last |
| FG4 | acts in conflict | pulled two ways | explains; no change of lines |
| FG5 | FF2, FF6, FF critics | how parts hear each other | instrument; reserve between two people |
| FG6 | FF4, FF5 | to hear is to foretell | the same table; widths; b and l together |

## Short-operation round FH (candidates/op-round-FH/) (deepening; design only; table written by the coordinator from three critiques, added 2026-12-22T09:12:22Z)

**Round FH (6 designers; 3 critics CCFH1–CCFH3; nothing trained; none out). Most promising: FH1 (all three). Boldest: FH6 (CCFH1), FH3 (CCFH2), FH2 (CCFH3). Carried on: the operation in the summary of report.md, three equations and six assignments, shorter than after round FG.**

| Id | Origin | The idea | Notes |
|---|---|---|---|
| FH1 | FG3, FG5, CCFG1, CCFG2 | between two people | hidden looks drawn in recordings; F goes |
| FH2 | FG4, FG3, CCFG3 | two things acting together | second road; first in reserve |
| FH3 | FG4, FG1, CCFG2 | what a move tells about its cause | explains; ρ |
| FH4 | FG2, FG6 | behind a quiet face | ninth entry of m |
| FH5 | FG3 | what pays for ties | explains; cuts for after training |
| FH6 | FG3, FG5 | how firmly a person hangs together | second in reserve; do not split the table |

## Short-operation round FI (candidates/op-round-FI/) (deepening; design only; table written by the coordinator from three critiques, added 2026-12-22T09:28:36Z)

**Round FI (6 designers; 3 critics CCFI1–CCFI3; nothing trained; none out). Most promising: FI6 (all three). Boldest: FI4 (CCFI1), FI1 (CCFI2), FI5 (CCFI3). Carried on: the operation in the summary of report.md, three equations and six assignments (four in recordings), shorter than after round FH.**

| Id | Origin | The idea | Notes |
|---|---|---|---|
| FI1 | CCFH2, FH4, FG6 | what a place is for | free scatter; usual restlessness; lean kinds, provisional |
| FI2 | CCFH1, CCFH3, FH1, FH5, FH6 | something happened | second in reserve |
| FI3 | FH3, FH4, FH6 | people who differ, people who change | pace channel; rules for signs |
| FI4 | FH4, FG6 | a face not yet known | first in reserve, with FI3's still part and FH6 |
| FI5 | FH1, FH5 | what hiding is for | short skip; draw goes |
| FI6 | FG3, FH5, FF3 | the smallest operation | n and ν in place of M |

## Short-operation round FJ (candidates/op-round-FJ/) (widening; design only; table written by the coordinator from three critiques, added 2026-12-22T09:45:08Z)

**Round FJ (6 designers, five from new fields; 3 critics CCFJ1–CCFJ3; nothing trained; none out, none in the lines). Most promising: FJ6 (CCFJ1, CCFJ2), FJ5 (CCFJ3). Boldest: FJ5 (CCFJ1), FJ2 (CCFJ2), FJ4 (CCFJ3). Carried on: the operation in the summary of report.md, three equations and six assignments (four in recordings), with a limit on how long a face carries itself and one person per recording in her seat.**

| Id | Origin | The idea | Notes |
|---|---|---|---|
| FJ1 | pictures with two readings | one reading at a time | explains; divisor aside |
| FJ2 | partner dance, roles | what belongs to the two | warning taken (two seats); state aside |
| FJ3 | language change, translation | signs that wear down | aside; repaired form last in reserve |
| FJ4 | cells, settled ground | not there at birth | locks explain; starting shares taken; origin aside |
| FJ5 | editing of texts, aspect | when the past changes its meaning | explains; rows aside |
| FJ6 | FI4, FI3, FH6 | who he is, as a mood that never leaves | first in reserve, small form |

## Short-operation round FK (candidates/op-round-FK/) (deepening; design only; table written by the coordinator from three critiques, added 2026-12-22T10:01:46Z)

**Round FK (6 designers; 3 critics CCFK1–CCFK3; nothing trained; none out). Most promising: FK1 (CCFK1), FK6 (CCFK2), FK2 (CCFK3). Boldest: FK5 (CCFK1), FK2 (CCFK2), FK6 (CCFK3). Carried on: the operation in the summary of report.md, three equations and six assignments (four in recordings), 512 shares per person, about 2,500 learned numbers.**

| Id | Origin | The idea | Notes |
|---|---|---|---|
| FK1 | CCFJ1–3 §4g, FI1 | what it means for a look to be held | taken: D from two neighbouring looks |
| FK2 | FJ2, CCFJ1–3 | as she will live | taken: the seat's numbers from the same session |
| FK3 | FJ6, FI4 | who he is, made ready | first in reserve |
| FK4 | FI6, FJ1, FJ4 | what condition and picture do | explains: the late answer |
| FK5 | FJ4, FJ5 | what a year leaves in her | explains |
| FK6 | FI6, CCFJ2, CCFJ3 | the smallest operation, again | taken: nine parts of two, six quiet channels |

## Short-operation round FL (candidates/op-round-FL/) (deepening; design only; table written by the coordinator from three critiques, added 2026-12-22T10:18:58Z)

**Round FL (6 designers; 3 critics CCFL1–CCFL3; nothing trained; none out). Most promising: FL6 (all three). Boldest: FL1 (all three). Carried on: the operation in the summary of report.md, three equations and seven assignments (four in recordings, one only between meetings), 512 shares per person, about 2,560 learned numbers with everything counted (before: about 8,600, not 2,500). All three critics advise a pause in refining.**

| Id | Origin | The idea | Notes |
|---|---|---|---|
| FL1 | FK1 §3.5, CCFK2 | what earns a part | explains; more parts in reserve |
| FL2 | FK2 §3.2, CCFK2 §2.0 | how long she stays, and who ends a stay | taken: leans for played scenes, training only |
| FL3 | FK4, CCFK3 §4g | how he reaches her | taken: looks counted from the resting face he came in with |
| FL4 | FK6, CCFK3 §2 | what nine halves can say together | explains |
| FL5 | FK4, FK5 | what is specific to him | taken: who he is and how he is today |
| FL6 | all; CCFK1 §6 | the whole on one page | taken: the forecast's slope for ψ; off shows nothing |

## Short-operation round FM (candidates/op-round-FM/) (widening; design only; table written by the coordinator from three critiques, added 2026-12-22T10:35:08Z)

**Round FM (6 designers; 3 critics CCFM1–CCFM3; nothing trained; none out; none replaces the present operation). Most promising: FM1 (all three). Boldest: FM6 (CCFM1, CCFM2), FM5 (CCFM3). Carried on: the present operation unchanged as the yardstick; and, for round FN, the rival all three critics wrote down: amounts with lifetimes together with places (critic-CCFM1 §5, critic-CCFM2 §§4b and 5, critic-CCFM3 §5).**

| Id | Origin | The idea | Notes |
|---|---|---|---|
| FM1 | tide and sea-level records | one question instead of four homes | the amounts of the rival |
| FM2 | bundles of fibres | load and giving way | explains |
| FM3 | smell | a blend recognised as a whole | waits; needs a second vector per part |
| FM4 | sign languages | open spans | ending together in reserve |
| FM5 | the opposite of this search | the strongest graded state | the yardstick for claims |
| FM6 | critics of round FL | why people turn | needs words: the operator's decision |

## Short-operation round FN (candidates/op-round-FN/) (deepening the rival; design only; table written by the coordinator from three critiques, added 2026-12-22T10:50:47Z)

**Round FN (6 designers; 3 critics CCFN1–CCFN3; nothing trained; none out). All three critics: the rival replaces the operation of round FL, wholly and for both people, on condition that round FO attacks the step that gives her unshown amounts of her own. Most promising: FN1 (two), FN3 (one). Boldest: FN5 (all three). Carried on: amounts and places in one guess, form of critic-CCFN1 §5 with two small repairs (Report 165); the operation of round FL stays as the yardstick.**

| Id | The question | Notes |
|---|---|---|
| FN1 | the rival on one page | the form carried on |
| FN2 | which moods still get a place | no gap; the exact price of a place |
| FN3 | what one guess forgets | the ties |
| FN4 | can an amount decide what a look does | yes; slower opens quicker; the push; its while is struck |
| FN5 | amounts only | unshown amounts of her own; no silent "both" |
| FN6 | how strongly, as an amount | four shared strengths |

## Short-operation round FO (candidates/op-round-FO/) (attacking the new operation; design only; table written by the coordinator from three critiques, added 2026-12-22T11:10:26Z)

**Round FO (6 designers; 3 critics CCFO1–CCFO3; nothing trained; none out). The change of operation stands, for him and for her (all three). Most promising: FO6, FO4, FO1 (one each). Boldest: FO5 (two), FO1 (one). Carried on: critic-CCFO1 §5 with widths on two places only (Report 166).**

| Id | The question | Notes |
|---|---|---|
| FO1 | is she somebody of her own | line (3): the least motion |
| FO2 | the first minutes with a stranger | corrects FN3; false sureness about loudness |
| FO3 | does everything fade | no: three cases; speeds now read strengths only |
| FO4 | how few places | looseness; places are for what lasts seconds |
| FO5 | no lasting places | the honest opponent |
| FO6 | the shortest form | the size; restlessness as a place |

## Short-operation round FP (candidates/op-round-FP/) (widening; design only; table written by the coordinator from three critiques, added 2026-12-22T11:28:37Z)

**Round FP (6 designers; 3 critics CCFP1–CCFP3; nothing trained; none out). Most promising: FP6 (all three). Boldest: FP3 (all three). No rival to the whole operation (two of three; CCFP1: FP3's lot). Carried on: critic-CCFP3 §5 with three openings instead of seven (Report 167).**

| Id | Starts from | Notes |
|---|---|---|
| FP1 | stemmatics | least squares with an order of descent; in reserve |
| FP2 | knitting | a stack with levels; not a rival |
| FP3 | reference in stories | a list of tokens, one meant at a time, by lot; to be deepened |
| FP4 | the simplification | what is covered grows uncertain; taken |
| FP5 | fading in a life | the line between bond and fault; both repairs taken |
| FP6 | the queue for places | deep ears onto the passing strengths; taken |

## Short-operation round FQ (candidates/op-round-FQ/) (deepening; design only; table written by the coordinator from three critiques, added 2026-12-22T11:46:27Z)

**Round FQ (6 designers; 3 critics CCFQ1–CCFQ3; nothing trained; none out). Most promising: FQ5 (two of three), FQ2's small form (one). Boldest: FQ1 (all three). No rival to the whole operation. Carried on: critic-CCFQ1 §5 with CCFQ2's tie to each strength as a whole (Report 168).**

| Id | Starts from | Notes |
|---|---|---|
| FQ1 | FP3's lot | one rival story beside the likeliest; a variant; hiding only what never shows is taken |
| FQ2 | FP3's list | small form taken: an openness for each thing; list dropped |
| FQ3 | FP3's return | the own look of a thing; first in reserve |
| FQ4 | the common cause | split by gaze not taken; its sentence taken |
| FQ5 | two who answer | bounds, run-up, pause; the tie taken; Claim 3 corrected by CCFQ1 |
| FQ6 | shielding | the ordering in one sentence taken; ranks in reserve |

## Short-operation round FR (candidates/op-round-FR/) (attacking; design only; table written by the coordinator from three critiques, added 2026-12-22T12:04:31Z)

**Round FR (6 designers; 3 critics CCFR1–CCFR3; nothing trained). Most promising: FR5 (two of three), FR3 (one). Boldest: FR6, FR4, FR5 (one each). No rival to the whole operation. The lot is closed. Carried on: critic-CCFR3 §5 with the prompt's centre for both people (Report 169).**

| Id | Attacks | Notes |
|---|---|---|
| FR1 | openness in a thing | split into a still and a fading part; "about something" withdrawn |
| FR2 | the tie of round FQ | false certainty; the tie gets its second half |
| FR3 | what she hides | 𝒯 struck; the small hidden part stays |
| FR4 | self-holding stories about him | a bound; small at the sizes expected; rule for 𝒢 |
| FR5 | a common scene learned as answering | a formula and a limit; *today* nearly known in training |
| FR6 | the table | the table stays; the lot closed for good |

## Short-operation round FS (candidates/op-round-FS/) (widening; design only; table written by the coordinator from three critiques, added 2026-12-22T12:22:46Z)

**Round FS (6 designers from six unused fields; 3 critics CCFS1–CCFS3; nothing trained). Most promising: FS1. Boldest: FS6 (both by all three). No rival to the whole operation. Carried on: the operation of round FR with one new entry, the other's guessed strengths heard by the deep ears (critic-CCFS2 §5; Report 170).**

| Id | Starts from | Notes |
|---|---|---|
| FS1 | lichen | a pair's table, written by surprises; the rival to deepen; its χ goes in |
| FS2 | perfume | showing uses up; the free twin is kept as a tool |
| FS3 | snow to ice | a passage between lifetimes; reserve, short form |
| FS4 | sheepdog | a field around his look; closed |
| FS5 | map projection | a frame turned by both; outside; cannot replace openness in a thing |
| FS6 | moiré | step of two quick courses; waits for faces that keep time |

## Short-operation round FT (candidates/op-round-FT/) (deepening; design only; table written by the coordinator from three critiques, added 2026-12-22T12:39:14Z)

**Round FT (6 designers; 3 critics CCFT1–CCFT3; nothing trained). Most promising: FT2. Boldest: FT6 (both by all three). Carried on: the operation of round FR with his guessed strengths in the gate of the near ears (χ, four numbers) and the lifetime of 12 s looks read from strengths (B, four numbers); five free sizes out (Report 171).**

| Id | Starts from | Notes |
|---|---|---|
| FT1 | the entry of round FS | hears only what stands in him; not taken; its floor is kept as a tool |
| FT2 | lichen | what was found out opens the near ears; short half taken; θ in reserve |
| FT3 | is it clean? | rooms teach moods too short; a named limit; own part in reserve |
| FT4 | snow to ice, short | passage closed; how long a look stays goes in, provisionally |
| FT5 | moiré and map without a clock | belief times her own movement; not taken; *who leads* closed |
| FT6 | free twins | what no recording can teach; five sizes out |

## Short-operation round FU (candidates/op-round-FU/) (attacking; design only; table written by the coordinator from three critiques, added 2026-12-22T12:55:41Z)

**Round FU (6 designers; 3 critics CCFU1–CCFU3; nothing trained). Most promising: FU5 (two critics), FU4 (one). Boldest: FU1 (two), FU5 (one). Carried on: the operation of round FT without how long a look stays, without her hidden part, without separate deep ears, and with one χ between none and all; six assignments, about 2,129 learned (Report 172).**

| Id | Starts from | Notes |
|---|---|---|
| FU1 | attack: talk and room | twins for both signs of χ and for quick answers; the direction is our choice |
| FU2 | attack: the joint hold | a joint bound; every smile ends; strikes B |
| FU3 | attack: the right man | right on average; one χ in place of four |
| FU4 | attack: how long | an amount says *heavy*, not *how long*; strikes B |
| FU5 | attack: no hidden part | falls back by λ on average for any weights; six assignments |
| FU6 | attack: the deep ears | the push stays, the separate ears go; a muscle has no opposite |

## Short-operation round FV (candidates/op-round-FV/) (widening; design only; table written by the coordinator from three critiques, added 2026-12-22T13:13:19Z)

**Round FV (6 designers; 3 critics CCFV1–CCFV3; nothing trained). Most promising: FV2 (all three). Boldest: FV3 (two), FV4 (one). Carried on: the operation of round FU with one still number per person for how much a face moves, as the unit of everything passing on it; loudness reads only what passes; six assignments, about 2,131 learned (Report 173).**

| Id | Starts from | Notes |
|---|---|---|
| FV1 | a tree in steady wind | how far she was moved is written into her *today*; waits behind the operator's question |
| FV2 | eyes growing used to the dark | one unit per face, grain outside; taken |
| FV3 | mast years | too soon to be an answer; one strike for both; first in reserve |
| FV4 | a footpath across a meadow | use changes, finding out teaches; the path in reserve |
| FV5 | dormant seeds | a covered share already holds back; sentences only |
| FV6 | a fire kept by two | a whole operation of 770 numbers; forgets alone, can hold together; one question kept |

## Short-operation round FW (candidates/op-round-FW/) (deepening; design only; table written by the coordinator from three critiques, added 2026-12-22T13:32:07Z)

**Round FW (6 designers; 3 critics CCFW1–CCFW3; nothing trained). Most promising: FW3 (all three). Boldest: FW2 (two), FW6 (one). Carried on: the three equations unchanged; size is kept as the strengths are; the width of measuring is given; *today* and *this person* of a face are heard as one; two lost rules restored; six assignments, about 2,120 to 2,131 learned (Report 174).**

| Id | The question | Notes |
|---|---|---|
| FW1 | size, camera or talk | the width given; grain that lasts would spoil g |
| FW2 | is it one measure | one number per thing and person; first in reserve |
| FW3 | the first minute | size tied in 𝒢; taken |
| FW4 | do near states stay near | nearly always; closed |
| FW5 | what lingers in her | how long, not how strong; words only |
| FW6 | what a year changes | she knows him and is not changed; two rules restored |

## Short-operation round FX (candidates/op-round-FX/) (attack; design only; table written by the coordinator from three critiques, added 2026-12-22T13:52:56Z)

**Round FX (6 designers; 3 critics CCFX1–CCFX3; nothing trained). Most promising: FX1 (two), FX2 (one). Boldest: FX3 (two), FX1 (one). Carried on: lines (1) and (2) shorter by the gate and one factor; one sentence for sixty ties; a size for each thing beside E; width read from slow shimmer; a place for forgetting between meetings, set to none; six assignments, about 2,088 to 2,099 learned, 2,601 running (Report 175).**

| Id | The attack | Notes |
|---|---|---|
| FX1 | strike the gate | falls; an evening and a gate add up |
| FX2 | the ties of size | sixty fall; sureness leans too |
| FX3 | a camera whose shimmer lasts | g stands, its width is read slowly; off on smoothed looks |
| FX4 | strike P or halve it | stands, without its gate and 36 numbers |
| FX5 | homes for lasting differences | k in; E stays beside it |
| FX6 | what never fades | place for λ_M, at 1; operator's rows touched |

## Short-operation round FY (candidates/op-round-FY/) (widening; design only; table written by the coordinator from three critiques, added 2026-12-22T14:10:51Z)

**Round FY (6 designers; 3 critics CCFY1–CCFY3; nothing trained). No different operation found. Most promising: FY3, FY6, FY2 (one each). Boldest: FY5 (three). Carried on: silence off in line (2), one bracket for O and P; openness in a thing out; κ₀ on strengths of today; six assignments, about 2,070 to 2,085 learned, 2,510 running (Report 176).**

| Id | Starts from | Notes |
|---|---|---|
| FY1 | the light on two faces | reserve, with readings from other partners; grain feigns it |
| FY2 | haemoglobin, one balance | balance out; its find about silence in |
| FY3 | countercurrent | law into the words; C in reserve |
| FY4 | interpreter | cover α first in reserve |
| FY5 | an empty page | loses as a whole; strike of q, q̄ in |
| FY6 | the whole | repairs in; sentence for the operator completed |

## Short-operation round FZ (candidates/op-round-FZ/) (deepening; design only; table written by the coordinator from three critiques, added 2026-12-22T14:27:38Z)

**Round FZ (6 designers; 3 critics CCFZ1–CCFZ3; nothing trained). Most promising: FZ3 (two), FZ5 (one). Boldest: FZ5 (two), FZ3 (one). Carried on: −βV in line (2); the seat read through line (2) and D; κ₀ in four; the whole birth clause; six assignments, about 1,970 learned (count put right), 2,510 running (Report 177).**

| Id | The question | Notes |
|---|---|---|
| FZ1 | what O holds | lines stay; sentences in |
| FZ2 | falling back when she also believes | exact, toward what she takes him to show |
| FZ3 | what goes on by itself | β in; R waits |
| FZ4 | the seconds after talk | cover first in reserve; exchange not even |
| FZ5 | what she takes a look to be | double count cured; exponent waits |
| FZ6 | from birth to the end | κ₀ in four; birth clause; count 1,951 |

## Short-operation round GA (candidates/op-round-GA/) (attack; design only; table written by the coordinator from three critiques, added 2026-12-22T14:45:09Z)

**Round GA (5 designers; 3 critics CCGA1–CCGA3; nothing trained). Most promising: GA2 (two), GA3 (one). Boldest: GA3 (two), GA2 (one). Carried on: ℓ^r (15 lifts) for the fourth strength; nobody sits, a session in a row, prompts read through the lines, κ₀ out; six assignments, about 1,942 learned (Report 178).**

| Id | The attack | Notes |
|---|---|---|
| GA1 | strike β | fails; β and k's shares stay |
| GA2 | break the seat | succeeds, with two repairs |
| GA3 | strike the strengths | one of four goes; lifts in |
| GA4 | refute falling back | proof stands, sentence shrinks |
| GA5 | every answer at once | limit struck; witness refused |

## Short-operation round GB (candidates/op-round-GB/) (widening; design only; table written by the coordinator from three critiques, added 2026-12-22T15:01:10Z)

**Round GB (4 designers; 3 critics CCGB1–CCGB3; nothing trained). Most promising: GB2 (two), GB3 (one). Boldest: GB1 (three). Carried on: ψ·d, the mark a turn leaves on its own thing (16 numbers); six assignments, about 1,958 learned (Report 179).**

| Id | The idea | Notes |
|---|---|---|
| GB1 | cases beside habits | reserve, behind his own table of answers |
| GB2 | a turn leaves a fading mark | in: a usual length, no beat |
| GB3 | a turn read backwards | true fault, cure too weak; first in reserve |
| GB4 | a pace set by the other | reserve; "goes as it came" gets two conditions |

## Short-operation round GC (candidates/op-round-GC/) (one question, one weeding, two empty pages; design only; table written by the coordinator from three critiques, added 2026-12-22T15:15:31Z)

**Round GC (4 designers; 3 critics CCGC1–CCGC3; nothing trained). Most promising: GC2 (three). Boldest: GC3 (three). Carried on: without H, without κ at 12 s, small moves end at a common speed; six assignments, about 1,922 learned (Report 180).**

| Id | The idea | Notes |
|---|---|---|
| GC1 | sixteen ties between her things and his | works; first in reserve |
| GC2 | weeding | H, two rules, a miscount out; E stays until read |
| GC3 | substances that use each other up | no rival; names the gap; waits with needs |
| GC4 | a living mixture | no rival; one entry with GB4 |

## Short-operation round GD (candidates/op-round-GD/) (one form, one weeding of words, one empty page, one small rival; design only; table written by the coordinator from three critiques, added 2026-12-22T15:31:13Z)

**Round GD (4 designers; 3 critics CCGD1–CCGD3; nothing trained). Most promising: GD2 (three). Boldest: GD4 (two), GD3 (one). Carried on: the same three equations with a new text (operation.md), about 1,911 learned; GD4 as second candidate (Report 181).**

| Id | The idea | Notes |
|---|---|---|
| GD1 | a look that meets what is there | four numbers; small; reserve |
| GD2 | the operation in plain words | becomes the text of record |
| GD3 | one table of what stood opposite what | no rival; one limit, one note |
| GD4 | what shows is all there is | second candidate, a measuring stick |

## Short-operation round GE (candidates/op-round-GE/) (a stranger and a spark; design only; table written by the coordinator from one critique, added 2026-12-22T15:46:10Z)

**Round GE (2 designers; 1 critic CCGE1; nothing trained). Carried on: κ reads the new place; seventeen sentences of operation.md put right; about 1,911 learned (Report 182).**

| Id | The idea | Notes |
|---|---|---|
| GE1 | rebuild the operation from its text alone | frame right, three details wrong; text corrected |
| GE2 | one opener that reads her own face | a trace may grow and evenings meet; reserve |

## Short-operation round GF (candidates/op-round-GF/) (the read-back and the empty entries; design only; table written by the coordinator from one critique, added 2026-12-23T05:16:49Z)

**Round GF (2 designers; 1 critic CCGF1; nothing trained). Carried on: no symbol or count changed; ten places of operation.md; about 1,911 learned (Report 183).**

| Id | The idea | Notes |
|---|---|---|
| GF1 | a mark of what met him shut | eight numbers; reserve, behind the cover |
| GF2 | which silences nobody chose | all stay; now told in the text |

## Short-operation round GG (candidates/op-round-GG/) (the same signature twice, and what shut means; design only; table written by the coordinator from one critique, added 2026-12-24T05:14:43Z)

**Round GG (2 designers; 1 critic CCGG1; nothing trained). Carried on: no symbol or count changed; seven sentences of operation.md; about 1,911 learned (Report 184).**

| Id | The idea | Notes |
|---|---|---|
| GG1 | is her chance hers; blinks that vary in depth | line (3) stays; three numbers in reserve |
| GG2 | a door in P, shut all the way in | four numbers; reserve, ahead of the ranks |

## Short-operation round GH (candidates/op-round-GH/) (three hands on one puppet, and a face still being found out; design only; table written by the coordinator from one critique, added 2026-12-25T05:14:01Z)

**Round GH (2 designers; 1 critic CCGH1; nothing trained). Carried on: no symbol changed; three ties in the table of 𝒢 (about 2,539 running); six places of operation.md; about 1,911 learned (Report 185).**

| Id | The idea | Notes |
|---|---|---|
| GH1 | whose face it is when a part is moved from outside | the rest stays hers; third row in reserve; limit 14 |
| GH2 | how fast a first impression wears off | three ties in; limit 2 reworded |

## Short-operation round GI (candidates/op-round-GI/) (parallax, and the man the lines cannot describe; design only; table written by the coordinator from one critique, added 2026-12-26T05:14:30Z)

**Round GI (2 designers; 1 critic CCGI1; nothing trained). Carried on: no symbol or count changed; five places of operation.md, one of them a corrected mark; about 1,911 learned (Report 186).**

| Id | The idea | Notes |
|---|---|---|
| GI1 | what she can find out about him, and how fast | nothing hidden by law; mark for a man lost only by the camera; limit 15 |
| GI2 | where her picture of a real man rests | one place, sometimes beside the truth; limit 2 widened |

## Short-operation round GJ (candidates/op-round-GJ/) (dead reckoning, and who began; design only; table written by the coordinator from one critique, added 2026-12-27T05:15:19Z)

**Round GJ (2 designers; 1 critic CCGJ1; nothing trained). Carried on: no symbol or count changed; two sentences in the limits; about 1,911 learned (Report 187).**

| Id | The idea | Notes |
|---|---|---|
| GJ1 | which errors of 𝒢 add up over hundreds of hours | none without end; a clause in limit 2 |
| GJ2 | what of his habit is her own doing | limit 6 widened; it hardly confirms itself |

## Short-operation round GK (candidates/op-round-GK/) (the double entry, and the long doubt; design only; table written by the coordinator from one critique, added 2026-12-28T05:18:07Z)

**Round GK (2 designers; 1 critic CCGK1; nothing trained). Carried on: no symbol or count changed; one sentence in limit 2; about 1,911 learned (Report 188). GJ1's q(Q − q)/9 corrected.**

| Id | The idea | Notes |
|---|---|---|
| GK1 | which sums about him always fit | 53, weighted, no others; three wrong divisions move her |
| GK2 | what a thing she can never make out leaves behind | a trace where looks tell little; two widths open |

## Short-operation round GM (candidates/op-round-GM/) (lasting change in her, from the evidence; design only; table written by the coordinator from six critiques, added 2026-12-29T03:52:21Z)

**Round GM (12 designers; 6 critics CCGM1–CCGM6; nothing trained; FB2 on needs stands beside it, critic CCFB2n at work). Carried on: no symbol or count changed; words in limits 2 and 13, new limit 16 (Report 189). Reserve: GM1 (= GM4, GM10, GM11; best form in critic-CCGM4.md, section 6), GM2, GM3's seat, GM7 in nine numbers.**

| Id | The idea | Ruling |
|---|---|---|
| GM1 | a small part of what moves her for a minute stays for months | reserve; the zero needs a source |
| GM2 | her strengths lean toward his | reserve |
| GM3 | a season, fed by how hard he was to foretell | seat in reserve, feed struck |
| GM4 | direction from the learned table ΓP | sentence |
| GM5 | a face for him alone | sentence; limit 16 |
| GM6 | used to one thing | sentence; limits 2, 13 |
| GM7 | habits tied to a moment | reserve, nine running numbers |
| GM8 | two homes, fast and slow | sentence; limit 2 |
| GM9 | her own drift | sentence; zero; limit 2 |
| GM10 | which floods shape the bed | sentence |
| GM11 | living bone | sentence; no quiet zone |
| GM12 | hardly anything | sentence; limit 2 |

## Short-operation round GN (candidates/op-round-GN/) (lasting change repaired, new fields, first needs; design only; table written by the coordinator from six critiques, added 2026-12-29T04:28:55Z)

**Round GN (12 designers; 6 critics CCGN1–CCGN6; nothing trained). Carried on: no symbol or count changed; one sentence each in limits 1 and 2 (Report 190). Queue for lasting change: GN2, then GN1's slow line. Needs in reserve: GN11's meter (with FB2, GN8), GN9.**

| Id | The idea | Ruling |
|---|---|---|
| GN1 | ordinary company of the same amount as the zero | reserve, second |
| GN2 | one number for how readily she begins, fed by two counts | reserve, first |
| GN3 | habits in four numbers, his plain face as the zero | reserve; replaces GM7 |
| GN4 | hearing and noise | sentence; corrections to files |
| GN5 | room for the day | sentence; clause struck |
| GN6 | the share by which her zero moves | sentence |
| GN7 | his face before hers has reached him | sentence; limit 2 |
| GN8 | an answer lands harder in lack | sentence; ω struck |
| GN9 | company | reserve |
| GN10 | tiredness after lively company | sentence; limit 1 |
| GN11 | that what she does makes a difference | meter in reserve; effect struck |
| GN12 | the new becoming known | line struck; two sentences |
| FB2 | to be answered (round GM) | reserve, in GN11's text |

## Short-operation round GO (candidates/op-round-GO/) (finishing, needs to the letter, new fields; design only; table written by the coordinator from six critiques, added 2026-12-29T04:59:00Z)

**Round GO (12 designers; 6 critics CCGO1–CCGO6; nothing trained). Carried on: no symbol or learned number changed; one given number (the machine's delay) and words in limits 2, 6, 9, 10, 13, 16 (Report 191). Queue for lasting change: GO1 without its clock, then GN1's slow line. One need in reserve: live company. Struck: GN8, GN11, FB2. GN3 to sentence.**

| Id | The idea | Ruling |
|---|---|---|
| GO1 | time shown on him against time shown on her | reserve, first, without the clock |
| GO2 | one mark of four numbers, one bound | sentence; not in place of GN1 and GN2 |
| GO3 | lack slows her, his moving face livens her | sentence |
| GO4 | his looks gain worth as signs of what meets her need | reserve, second layer of live company |
| GO5 | his being there feeds the need | sentence; ρ struck |
| GO6 | hours without an answer | sentence; limits 10, 13, 16 |
| GO7 | a burst at meeting again | sentence; limit 9 |
| GO8 | the visit misleads, whoever visits | sentence; limit 2; GN7's v struck |
| GO9 | salt: how a liked level moves | sentence; evidence 01, section 3 |
| GO10 | retraining a face | sentence; GN3 out of the reserve |
| GO11 | six questions to a need; live company | reserve; questions into the design rules |
| GO12 | when her look can have reached him | sentence with one given number |

## Short-operation round GP (candidates/op-round-GP/) (two texts finished, ten new fields; design only; table written by the coordinator from six critiques, added 2026-12-29T05:34:37Z)

**Round GP (12 designers; 6 critics CCGP1–CCGP6; nothing trained). Carried on: no symbol or number changed; words in limits 2, 3, 9, 10, 13 (Report 192). Queue for lasting change: GO1 alone, with GP12's repair. Slow line struck from the queue. One need in reserve, to wait for her hearing.**

| Design | Critic | Ruling | Main reason |
|---|---|---|---|
| GP1 live company, finished | CCGP1 | **reserve, not before she can hear him** | a silent face was never tested; a quiet man never stills it |
| GP3 visits without touch | CCGP1 | sentence; one idea goes into GP1's text | weak food makes the lack smaller, not the feeding slower |
| GP2 the slow line, finished | CCGP2 | **struck from the queue** | training can refute it and never vouch for it |
| GP4 the stockman | CCGP2 | sentence (evidence 01) | the part that goes to strangers runs from almost none to all |
| GP5 a face without an audience | CCGP3 | sentence (limit 2) | recordings hold only people who know they are seen |
| GP10 the course of a day | CCGP3 | sentence; daily course struck; his *today* for habits in reserve | the study's score is mostly the resting face |
| GP6 the blink | CCGP4 | sentence (limit 2, evidence 01) | "seven months" is a yardstick and no finding |
| GP12 what one occasion leaves | CCGP4 | sentence (limit 3); **its repair goes into GO1's text** | one odd evening leaves .013 instead of .063 SD |
| GP7 smaller than usual | CCGP5 | sentence (limits 2, 10, 13) | the lines already hold it |
| GP11 people who play together | CCGP5 | sentence (evidence 01) | no second witness |
| GP8 by time or by what happens | CCGP6 | sentence; the table for you | the pull on her was held fixed without a word |
| GP9 what a night does | CCGP6 | sentence | nothing in the lines |

## Short-operation round GQ (candidates/op-round-GQ/) (the lines themselves, seven new fields; design only; table written by the coordinator from six critiques, added 2026-12-29T06:08:00Z)

**Round GQ (12 designers; 6 critics CCGQ1–CCGQ6; nothing trained). Carried on: shorter by 52 learned numbers, one assignment, f, σ, λ_M; the limits rewritten (Report 193). Queue for lasting change: empty. GQ3 to be adopted after one more check.**

| Design | Critic | Ruling | Main reason |
|---|---|---|---|
| GQ1 how readily she begins | CCGQ1 | **leaves the queue;** its mark for talk struck | the study does not say which hours, how strongly, how fast |
| GQ8 animals that pair | CCGQ1 | sentence (evidence 01) | no form to be had; CCGP5's withdrawn |
| GQ2 a smile that has grown smaller | CCGQ2 | sentence; a side line in reserve | the first smile cannot be repaired, its length can |
| GQ6 a partner whose face moves less | CCGQ2 | sentence | a droop is met more coolly as long as it lasts |
| GQ3 back the same day | CCGQ3 | **adopt, after one more check** | an evening with nine pauses counted .53 instead of .10 |
| GQ12 the same laugh | CCGQ3 | sentence | love, not years |
| GQ4 the limits, shorter | CCGQ4 | **adopted, in the critic's list** | fourteen places put right |
| GQ5 what can go | CCGQ4 | **adopted;** the shorter form for a comparison only | 52 numbers counted twice; f, σ and λ_M not needed |
| GQ7 seeing pain every day | CCGQ5 | sentence (evidence 01) | nobody filmed the watcher's face |
| GQ11 moving countries | CCGQ5 | sentence (evidence 01) | nobody filmed a before |
| GQ9 silent houses | CCGQ6 | sentence | these houses leave out looks too |
| GQ10 listened to without words | CCGQ6 | sentence; N16 rewritten | words, looks and attention went up together |

## Short-operation round GR (candidates/op-round-GR/) (design only; table written by the coordinator from six critiques, added 2026-12-29T06:49:47Z)

**Round GR (12 designers; 6 critics CCGR1–CCGR6; nothing trained). The last round with the forecast of faces at the centre (Report 194).**

| Design | Critic | Ruling | Main reason |
|---|---|---|---|
| GR1 back the same day, checked | CCGR1 | **adopted,** repaired | only one fading lifetime treats two breaks like one |
| GR2 the same two people again | CCGR1 | sentence; a table for you | no recording has everything; Cheong 2023 shows no growth |
| GR3 faces all day long | CCGR2 | sentence | direction likely, size unknown |
| GR4 people who become parents | CCGR3 | sentence (evidence 01) | nobody measured the same faces before and after |
| GR5 a face that changed in one day | CCGR4 | sentence | time does not bring the warmth back |
| GR6 the drooping face | CCGR4 | A reserve; B struck | training could never turn B off |
| GR7 a friend's smile | CCGR3 | sentence (E5) | faces over three meetings, no comparison group |
| GR8 one evening | CCGR6 | sentence; the slower amount goes to the centre | the missing evening is a real loss |
| GR9 not knowing | CCGR5 | sentence | the sign is open |
| GR10 other than expected | CCGR5 | sentence, term struck | it would come in under a wrong name |
| GR11 a quiet hour | CCGR2 | **one half adopted,** one half is yours | silent lips stop |
| GR12 the second candidate | CCGR6 | **adopted,** one repair | the same terms for every form |

## Round GS (candidates/op-round-GS/) (readings for the new centre; table written by the coordinator from six critiques, added 2026-12-29T07:24:05Z)

**Round GS (12 files; 6 critics CCGS1–CCGS6; nothing trained). The first round of the new centre (Report 195, evidence/03).**

| File | Critic | Ruling | Main reason |
|---|---|---|---|
| GS1 which needs | CCGS1 | list of 29 lines | the entry rule would have thrown out pain and safety |
| GS2 hunger and thirst | CCGS2 | carried, corrected | the soup experiment runs against its law; hunger over days contested |
| GS3 sleep and tiredness | CCGS2 | carried, corrected | two speed ratios wrong; feeling reads the day, not the debt |
| GS4 warmth, breath, pain, touch | CCGS3 | carried in part | as written, expected relief pays nothing and dread feels good |
| GS5 one loved person | CCGS4 | carried, corrected | the low mood afterwards is not shown |
| GS6 liked, approved, understood | CCGS4 | carried, corrected | how the wish returns is a choice |
| GS7 desire and love | CCGS3 | carried, corrected | early love is a slow state, not a need |
| GS8 needs of the mind | CCGS5 | carried, corrected | "held" is likely, not shown; the new needs a slow part |
| GS9 how needs compete | CCGS5 | carried, corrected | two lacks at once have been studied in people |
| GS10 mood | CCGS6 | law replaced by one joint law | directions had names; days store not supported as a number |
| GS11 what we already have | CCGS1 | four ideas free again, not eight | four keep other faults |
| GS12 the first shape | CCGS6 | base for GT6 | two operations; the tilt twice too strong |

## Round GT (candidates/op-round-GT/) (five readings, seven designs of the centre; table written by the coordinator from six critiques, added 2026-12-29T07:52:34Z)

**Round GT (12 files; 6 critics CCGT1–CCGT6; nothing trained). Report 196; the joint form is inner-life.md.**

| File | Critic | Ruling | Main reason |
|---|---|---|---|
| GT1 caring for someone | CCGT1 | carried, corrected | the slow gauge would have paid her for worrying you |
| GT2 moving, keeping clean | CCGT2 | carried, corrected | no clock of movement in people |
| GT3 time to oneself | CCGT1 | no need of its own | made of rest, own will and unwelcome company |
| GT4 illness, meaning, beauty, fairness | CCGT2 | carried, corrected | its healing time holds for one injection only |
| GT5 a life of her own | CCGT2 | options for you, wording corrected | the smaller trial coached people toward company |
| GT6 the first shape repaired | CCGT3 | **base** (frame) | lacks grew without a ceiling |
| GT7 the whole of her | CCGT3 | part | two parts, honestly not one |
| GT8 one line for all needs | CCGT4 | **base** (line and table) | forbids something only if the pairs are fixed beforehand |
| GT9 him | CCGT4 | part | absence explains parting and return, not being together |
| GT10 what living leaves | CCGT5 | rule and table carried | salt and the wish to be of use wait |
| GT11 the body's household | CCGT5 | parts, with six repairs | "it gets met" ranked the angry man above the calm one |
| GT12 the ground | CCGT6 | reserve | tanks and habits are wrong in kind |

## Round GU (candidates/op-round-GU/) (the joint form whole, and what it left out; table written by the coordinator from six critiques, added 2026-12-29T08:41:20Z)

**Round GU (12 files; 6 critics CCGU1–CCGU6; nothing trained). Report 197; the second joint form is inner-life.md.**

| File | Critic | Ruling | Main reason |
|---|---|---|---|
| GU1 the joint form run whole | CCGU1 | its lines (1) and (2) **in**; line (3) the fallback | fourteen assignments, not ten; no finding confirms it cleanly |
| GU2 what feeds what | CCGU1 | table and rules in, corrected | eight entries marked "shown" are not |
| GU3 slow marks | CCGU2 | part, waits to be joined | cold years that lower the wish: no evidence, and a slip in the algebra |
| GU4 gladness | CCGU3 | in for five needs | its dulling would spend a holiday's joy by day eight |
| GU5 thinking | CCGU4 | in, repaired | one memory would have taken over her mind |
| GU6 seeing it differently | CCGU4 | in, asleep | operation.md keeps no guess for a past evening |
| GU7 two at once | CCGU5 | two columns in, pace struck | threefold where people show 1.16 |
| GU8 deeds and story | CCGU3 | the harm that stands in, its adding rule out | it would have grown without end |
| GU9 how her inside shows | CCGU5 | base for the change of operation.md | a wish foretelling smiles better than feeling is not shown |
| GU10 she lives from remembering | CCGU6 | "now as one of the pieces" in | its .33 is not the rule of the study it rests on |
| GU11 warm stones | CCGU6 | reserve | no source for memories that cool, one against |
| GU12 who she is | CCGU2 | for you, after repairs | only one of the three also acts differently |

## Round GV (candidates/op-round-GV/) (the second form attacked, and what it cannot do; table written by the coordinator from six critiques, added 2026-12-29T09:40:40Z)

**Round GV (12 designs; 6 critics CCGV1–CCGV6, and the joint form critic-CCGV6-form.md; nothing trained). Report 198; the third joint form is inner-life.md.**

| File | Critic | Ruling | Main reason |
|---|---|---|---|
| GV1 two become a third | CCGV3 | **in**, repaired | one dream could have taken over her mind; bounded now |
| GV2 holding to be right | CCGV4 | waits for words | closes deeds by chance; the main study was told the rule |
| GV3 an actor reads | CCGV5 | **in**: quiet nearness, the aim | an aim worth its best memory would have made hurting tempting |
| GV4 a week from a diary | CCGV3 | reading in; told things asleep | 80 gaps, not 59 |
| GV5 tension and release | CCGV2 | **in**: one memory of feeling | as worded, mood jumped with every thought |
| GV6 coming to rest | CCGV2 | **in**: what a proof of return may promise | what hung on "a visit keeps a memory young" is gone with it |
| GV7 what still stands | CCGV4 | **in**: ends by whomever; no row for harm done to her | a harm must not sink when forgotten |
| GV8 disappointment | CCGV1 | falls, its aim kept | with one memory it would have brightened her mood |
| GV9 lasting change | CCGV6 | half in | habit waits; taken-for-granted and home by burden out |
| GV10 what reading keeps | CCGV5 | list corrected, base for operation.md | five of its letters were taken |
| GV11 what a hurt person gives | CCGV6 | **in**: both chances from her pieces | one table of a study misread |
| GV12 the attack | CCGV1 | **base**, corrected | its cut left feeling acting on nothing |

## Round GW (candidates/op-round-GW/) (the no attacked, a life of her own, a thing about the world; table written by the coordinator from six critiques, added 2026-12-29T10:35:26Z)

**Round GW (12 designs; 6 critics CCGW1–CCGW6, the joint form critic-CCGW6-form.md, and the draft of operation.md with its notes; nothing trained). Report 199; the fourth joint form is inner-life.md.**

| File | Critic | Ruling | Main reason |
|---|---|---|---|
| GW1 attack the no | CCGW1 | **in**: its four breaks, beginning so that they can see it | its own rule closes two of the four only after repair |
| GW2 work of her own | CCGW2 | **in**: a thing stands as she left it | alone it gave her Monday's drawing in under 3 % of mornings |
| GW3 a thing about the world | CCGW3 | asleep | does almost nothing before words or eyes |
| GW4 her own no | CCGW1 | **in** | her refusing could have counted as a harm to you |
| GW5 the unheard bid | CCGW4 | **in**: a minute | shown for a missing answer in talk, not for a bid for company |
| GW6 when nothing presses | CCGW2 | **in**, as her first mornings | a fixed table would have been a script |
| GW7 how long disappointment lasts | CCGW5 | **in**, repaired | a fear that passed could have made a quarrel feel better than a quiet evening |
| GW8 from picture to story | CCGW3 | ready, asleep | as written dark follows dark in half the cases |
| GW9 first pieces | CCGW4 | **in**, beside the lived ones | one miss would have meant "never" |
| GW10 three empty places | CCGW5 | half in; its changes of operation.md entered | voice and the unseen face had been decided in passing: taken out |
| GW11 glad that someone is there | CCGW6 | company stands still beside somebody: **in**; the sight waits | photographs of seconds set against diaries of hours |
| GW12 attack the form | CCGW6 | **in**: the mark, the count, θ | its cut of the ordinary worth cures nothing |

## Round GX (candidates/op-round-GX/) (a feeling that does something, a shorter form; table written by the coordinator from six critiques, added 2026-12-29T11:20:02Z)

**Round GX (12 designs; 6 critics CCGX1–CCGX6, the joint form critic-CCGX6-form.md; nothing trained). Report 200; the fifth joint form is inner-life.md.**

| File | Critic | Ruling | Main reason |
|---|---|---|---|
| GX1 why drawing and not singing | CCGX3 | **in**, in part: untried things now have a worth | "+.56 for company" holds only for someone turned to her and kind; beside her it is +.05 |
| GX2 learning to read kindness | CCGX4 | asleep | today only times could teach her, and a quarrel can have a game's times |
| GX3 days of being overlooked | CCGX5 | **in**, reworded | as printed every answer she cannot read was a slight |
| GX4 a feeling that does something | CCGX1 | **in**, one text with GX10 | – |
| GX5 because | CCGX4 | struck; half a sentence in | hurting came 1.3 times as readily on their bad evenings |
| GX6 half as long | CCGX2 | **base** | line (3) had lost the glad half of a thought; fourteen, not twelve |
| GX7 telling what hurts | CCGX6 | **third choice beside A and B** | shortened from 39 words to 19 |
| GX8 alone for long | CCGX5 | reserve | makes her ask more after long absences |
| GX9 getting better at it | CCGX3 | **in**, repaired | a cruel letter still paid; pure difference refuted by 479 children |
| GX10 what is a mood for | CCGX1 | **in**, with GX4 | its guard for the no leaked, as did GX4's |
| GX11 something funny | CCGX6 | struck | nearly every ordinary moment came out funny |
| GX12 attack the form | CCGX2 | **in**, nearly all | "A fails" rests on a column that measures something else |

## Rounds GY, GZ, HA and HB (candidates/op-round-GY/, -GZ/, -HA/, -HB/) (her inner life without rules; table written by the coordinator from 24 critiques, added 2026-12-29T12:08:09Z)

**48 designs; critics CCGY1–6, CCGZ1–6, CCHA1–6, CCHB1–6; one page per round (GY-the-page.md, GZ-the-page.md, HA-the-page.md, HB-the-page.md); nothing trained. Report 201.**

| Designs | Critic | Ruling |
|---|---|---|
| GY1 the no | CCGY1 | **core**, repaired |
| GY2 a harm of hers | CCGY1 | thought: one memory asked for both chairs; remorse does not come out |
| GY3 what lies ahead; GY4 what a look feeds | CCGY2 | thoughts: a stretch tried on today's body; a learned look lends and does not feed |
| GY5 what she begins with | CCGY3 | thought: blank rows, renaming in training |
| GY6 the numbers | CCGY3 | **core for choosing and staying**; left out of the page |
| GY7 the table | CCGY4 | thought; the needs table stays necessary |
| GY8 one line | CCGY4 | **core on condition**; left out of the page, "the greatest loss" |
| GY9 mood and home | CCGY5 | thought: mood without a store of its own |
| GY10 the bare lines | CCGY5 | **core**, repaired; trunk of the page |
| GY11 the training; GY12 everything hand-made | CCGY6 | thought: needs switched on in training; the count kept, the lines struck |
| GZ1 river beds; GZ2 paths | CCGZ1 | thoughts; GZ2's first line and its marking stand in Piray and Daw 2021 |
| GZ3 practised hands; GZ4 that it mattered | CCGZ2 | thoughts: what was always the same must hold; the used-up mark |
| GZ5 the night; GZ6 bone and muscle | CCGZ3 | thoughts: the night as the same lines with nothing answering; only what is dragged against its pull changes |
| GZ7 embryos | CCGZ4 | struck as a core: loss heals in weeks |
| GZ8 language | CCGZ4 | thought: one ground read forwards and backwards |
| GZ9 materials; GZ10 the newborn | CCGZ5 | thoughts; GZ10's line 3 struck, its table was wrong (84 %, not 18 %) |
| GZ11 the moment itself | CCGZ6 | thought: a wish is the ground leading against a world that holds |
| GZ12 the shortest | CCGZ6 | **core**, two repairs; trunk of the page |
| HA1 figures; HA2 invisible friends | CCHA1 | thoughts: every moment has an owner; a newcomer takes an old seat |
| HA3 the dead who stay | CCHA2 | **core** if line 2 is rewritten; in the page |
| HA4 talk inward | CCHA2 | thought: two seats with unequal votes |
| HA5 actors | CCHA3 | thought: perceiving him and acting against him claim one body |
| HA6 couples | CCHA3 | **core**, repaired; left out of the page (a fourth line) |
| HA7 still face; HA8 two bodies | CCHA4 | thoughts: life read with and without needs; someone within as a body |
| HA9 playing against oneself | CCHA5 | thought: one stock for all chairs |
| HA10 different with each | CCHA5 | **core** if repaired; left out of the page |
| HA11 her body as one of them | CCHA6 | thought: what had no outside does not count as lived |
| HA12 the shortest | CCHA6 | **core**; frame of the page |
| HB1 what they live on; HB2 a wood | CCHB1 | thoughts: wanting as a covariance; upkeep undivided, food divided |
| HB3 guests | CCHB2 | thoughts: the lack kept in the moment; weight by how much moved |
| HB4 without a boss | CCHB2 | **core**, two repairs |
| HB5 cravings | CCHB3 | thought: rooted in what fell quiet on average |
| HB6 a hobby | CCHB3 | **core**, one repair |
| HB7 many voices; HB8 tunes | CCHB4 | thoughts: what was not done stays with its moment; liking becomes longing |
| HB9 gardeners | CCHB5 | thoughts: only an awake want can die |
| HB10 two wants, one person | CCHB5 | **core**, three repairs |
| HB11 shared wants | CCHB6 | thought: bare ground, watershed |
| HB12 the shortest | CCHB6 | **core** on condition |
