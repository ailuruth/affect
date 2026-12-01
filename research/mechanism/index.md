# Mechanism search: sources read

One line per note in notes/. Started 2026-11-29T16:43:54Z.

## Coupling a continuous state to a frozen, black-box LM (reading round 1, 2026-11-29)

- [An explanation of in-context learning as implicit Bayesian inference (Xie, Raghunathan, Liang & Ma 2021)](notes/xie-2021-icl-bayesian.md) — context shifts a posterior over latent concepts the model already has; evidence grows with the number and length of distinct examples; unseen concepts are out of reach.
- [Sequential Monte Carlo steering of LLMs using probabilistic programs (Lew et al. 2023)](notes/lew-2023-smc-steering.md) — with the model as its own proposal and an external weight, whole-block resampling over forked sessions needs no log-probabilities; infilling and token masking do not survive.
- [Probabilistic inference in language models via twisted SMC (Zhao et al. 2024)](notes/zhao-2024-twisted-smc.md) — the optimal prefix twist is the expected final score under the model's own continuations; a state-conditioned twist can be learned outside Claude; log Ẑ measures how hard the state pulled.
- [Many-shot in-context learning (Agarwal et al. 2024)](notes/agarwal-2024-many-shot-icl.md) — example selection is a strong, graded, non-monotone lever; the model's own filtered outputs work as examples (Reinforced ICL); 3 snippets is the weak few-shot end.
- [In-context learning creates task vectors (Hendel, Geva & Globerson 2023)](notes/hendel-2023-icl-task-vectors.md) — demonstrations compress into one middle-layer vector that acts like a task label; the retrieval channel's real capacity is the number of distinguishable clusters.
- [Mood-congruent memory revisited (Faul & LaBar 2023)](notes/faul-labar-2023-mood-congruent-memory.md) — state-keyed recall of one's own episodes is one real route from mood to thought; mood also changes processing style; healthy regulation retrieves incongruent episodes. (Bower 1981 unreachable; described via this review.)
- [Measuring and controlling instruction (in)stability in LM dialogs (Li et al. 2024)](notes/li-2024-instruction-drift.md) — partner turns dilute the initial conditioning; the model's own text holds it; partner style is taken on within 8 rounds.
- [Learning to break the loop: self-reinforcement of repetition (Xu et al. 2022)](notes/xu-2022-self-reinforcement-repetition.md) — each prior occurrence of a pattern in context raises its probability, most for already-favoured patterns, up to a ceiling.
- [When LLMs play the telephone game: cultural attractors (Perez et al. 2025)](notes/perez-2025-telephone-game-attractors.md) — an LLM fed its own outputs drifts to fixed points with position I/(1−s) and strength 1−s; open-ended, RLHF-shaped properties attract most.
- [The illusion of diminishing returns: self-conditioning (Sinha et al. 2025)](notes/sinha-2025-self-conditioning.md) — models continue tendencies in their own past outputs regardless of scale; thinking or removing the history breaks it.

Synthesis of this group (reader's, kept for design): beyond draft choice and 3 content-keyed snippets, the state can act as a controller of the composition of Claude's context over time: (1) graded register selection by the number, length, order and mix of verbatim own episodes keyed on the full state, with incongruent retrieval needed for regulation; (2) a slow integrator, by which of Claude's own replies stay in the rebuilt transcript (self-conditioning carries it forward); (3) twisted SMC over forked sessions with a twist learned outside Claude, whose log Ẑ is a text-free read-back. Strongest objection: all of it is still "Claude reads text the state selected", which Hendel suggests reaches Claude as a low-dimensional task-vector label among Claude's stock registers; the label-equivalence test (llm-coupling-synthesis.md §4) decides. Nothing here was measured on Haiku.

## The body as a field (reading round 1, 2026-11-29)

- [Bodily maps of emotions (Nummenmaa, Glerean, Hari & Hietanen 2014)](notes/nummenmaa-2014-bodily-maps.md) — signed self-report body maps for 14 states; maps for others' faces match one's own (rs 0.71–0.82); fear at chance.
- [Maps of subjective feelings (Nummenmaa et al. 2018)](notes/nummenmaa-2018-maps-of-subjective-feelings.md) — 100 feelings in five clusters; nearly every feeling has a body map, "reasoning" included.
- [Amari lateral-inhibition neural field (via Cook et al. 2022; Kilpatrick & Ermentrout 2013)](notes/amari-neural-field-via-cook-2022-kilpatrick-ermentrout-2013.md) — bistable bumps, diffusive drift, exponential extinction times; uneven connectivity pins bumps to fixed sites. (Amari 1977 unreachable.)
- [Hallucinations, E(2) symmetry and input-driven neural fields (via Tamekue et al. 2022, 2024)](notes/tamekue-2022-2024-hallucinations-symmetry-neural-fields.md) — patterns at a critical gain; below threshold the response is unique and keeps the input's symmetry. (Ermentrout & Cowan, Bressloff unreachable.)
- [Visually-driven maps in area 3b (Kuehn et al. 2018)](notes/kuehn-2018-visually-driven-maps-area-3b.md) — seen touch draws an in-register map on the observer's own S1 at about a third of the gain, no muscle output. (Read via fetch summary.)
- [S1 during touch observation at 7 T (Kuehn et al. 2014)](notes/kuehn-2014-s1-touch-observation-7t.md) — sub-additive responses to neighbouring fingers, seen and felt. (Read via fetch summary.)
- [Hebbian learning and predictive mirror neurons (Keysers & Gazzola 2014)](notes/keysers-gazzola-2014-hebbian-predictive-mirror.md) — timing-dependent Hebbian pairing with a ~200 ms loop delay gives predictive mirror maps. (Read via fetch summary; 2009/2010 papers unreachable.)
- [A brain system for allostasis and interoception (Kleckner et al. 2017)](notes/kleckner-2017-allostasis-interoception-system.md) — a hub graph, not a sheet; 92 % of predicted connections observed. (Read via fetch summary.)
- [Topographic VAEs learn equivariant capsules (Keller & Welling 2021)](notes/keller-welling-2021-topographic-vae.md) — lattice prior plus time coherence gives exactly equivariant capsules and sequence completion.
- [Neural cellular automata can respond to signals (Stovold 2023)](notes/stovold-2023-nca-respond-to-signals.md) — a one-cell input switches the grown pattern reversibly; composition did not generalise.

Reader's verdict: a body field gives composition fixed by geometry, reading the other as pattern completion on one's own sheet, and one excitability dial between perceiving and contagion; but the body sheet lacks the symmetry that gives field theory its power, so what survives is a connectivity prior and I/O layout (somatotopic sheet, shared kernel, hub graph above), not a new core. Decisive tests: map overlap vs co-occurrence on the Nummenmaa data; field vs per-channel vector on held-out combinations.

## Correspondence between two bodies without paired data (reading round 1, 2026-11-29)

- [Deep Functional Maps (Litany et al. 2017)](notes/litany-2017-deep-functional-maps.md) — functional maps as a small matrix between intrinsic bases; supervised; restates Ovsjanikov 2012 (unreachable).
- [Unsupervised Deep Learning for Structured Shape Matching (Roufosse, Sharma & Ovsjanikov 2019)](notes/roufosse-2019-unsupervised-functional-maps.md) — commutativity, bijectivity, orthogonality, product preservation without ground truth; blind to left/right symmetry.
- [Deep learning for universal linear embeddings of nonlinear dynamics (Lusch, Kutz & Brunton 2018)](notes/lusch-2018-deep-koopman.md) — learned Koopman eigenfunction coordinates; fits the agent's own body from self-babbling; too data-hungry for a partner.
- [Modern Koopman Theory for Dynamical Systems (Brunton et al. 2022)](notes/brunton-2022-modern-koopman-theory.md) — conjugacy intertwines Koopman and transfer operators; symmetries commute with the operator; continuous spectrum limits spectral matching.
- [On Matching, and Even Rectifying, Dynamical Systems through Koopman Eigenfunctions (Bollt et al. 2018)](notes/bollt-2018-matching-dynamical-systems-koopman.md) — closest prior art: correspondence from unpaired data via P K1 = K2 P plus one matched point; repeated eigenvalues and per-mode scalars are the obstacles.
- [Dynamical Similarity Analysis (Ostrow et al. 2023)](notes/ostrow-2023-dynamical-similarity-analysis.md) — pairing-free "same dynamics, different geometry" distance; a "like me" diagnostic, not a correspondence.
- [Beyond DSA: Conjugacy-based Comparison (Godara, Tay & Mattar 2026, preprint)](notes/godara-2026-conjugacy-similarity-analysis.md) — orthogonal alignment neither necessary nor sufficient for conjugacy; a valid intertwiner must preserve products.
- [Deep Learning of Conjugate Mappings (Bramburger, Brunton & Kutz 2021)](notes/bramburger-2021-deep-conjugate-mappings.md) — learned conjugacy onto a simple dynamics; collapse and free rescalings shown explicitly.
- [Invertible Generalized Synchronization (Lu & Bassett 2020)](notes/lu-bassett-2020-invertible-generalized-synchronization.md) — driven state becomes an invertible function of the driver, but through the input's borrowed coordinates.
- [Cross-Domain Correspondence with Dynamics Cycle-Consistency (Zhang et al. 2021)](notes/zhang-2021-dynamics-cycle-consistency.md) — unpaired trajectories and a frozen own-dynamics model on a real robot (L1 0.025 vs CycleGAN 0.18).
- [Time-Contrastive Networks (Sermanet et al. 2018)](notes/sermanet-2018-time-contrastive-networks.md) — the cross-body data were humans imitating the robot: being imitated.
- [Temporal Cycle-Consistency Learning (Dwibedi et al. 2019)](notes/dwibedi-2019-temporal-cycle-consistency.md) — correspondence from shared event order; breaks on repetitive motion.
- [Gromov–Wasserstein Alignment of Word Embeddings (Alvarez-Melis & Jaakkola 2018)](notes/alvarez-melis-2018-gromov-wasserstein-alignment.md) — alignment from within-space structure only; fails on non-comparable structures.
- [XIRL (Zakka et al. 2021)](notes/zakka-2021-xirl.md) — cross-embodiment alignment through a shared observed world, not body correspondence.

Reader's verdict: "reading the other through one's own body" is exact as a (semi)conjugacy h with pullback C K_self = K_other C (transfer operators: C' P_other = P_self C'), C multiplicative; not new (Bollt 2018; Zhang 2021). Dynamics fix which mode goes with which, but leave a per-mode gain/sign/phase free (smile vs anti-smile undecidable), carry over the agent's own symmetries, and admit collapse; a few contingent pins (being imitated, shared situations, own actions as inputs) fix these. Strongest objection: human and agent faces are coupled, mixing, not conjugate; meaning sits in what dynamics leave free. Claim to test: "a few pins plus dynamics" instead of "one pairing per expression".

## Cognitive maps, structural generalisation, self and other on one map (reading round 1, 2026-11-29)

- [The Tolman-Eichenbaum Machine (Whittington et al. 2020)](notes/whittington-2020-tem.md) — path-integrated structure g bound to content by p = g⊗x in a Hebbian memory; a new environment is learned from visiting nodes, not edges; the shared structure costs ~200–300 environments.
- [Relating transformers to models of the hippocampal formation (Whittington, Warren & Behrens 2022)](notes/whittington-2022-tem-transformer.md) — TEM is attention keyed by a path-integrated position code; map-keyed retrieval of transcript snippets is its route to a frozen LM.
- [Clone-structured cognitive graphs (George et al. 2021)](notes/george-2021-cscg.md) — cloned action-HMM with exact EM and planning as inference; clones split one observation by context; a borrowed graph plus 20 observations suffices to plan.
- [Actionable neural representations (Dorrell et al. 2023)](notes/dorrell-2023-actionable-representations.md) — g(x+Δ) = T(Δ)g(x) with T a group representation gives grid modules; the other relative to self is T(x_self)⁻¹g(x_other).
- [Conceptual grid code (Constantinescu, O'Reilly & Behrens 2016)](notes/constantinescu-2016-conceptual-grid.md) — six-fold grid-like fMRI signal in a 2-D concept space; precedent, no mechanism.
- [Social hierarchy grid code (Park, Miller & Boorman 2021)](notes/park-2021-social-hierarchy-grid.md) — piecemeal rank comparisons rebuilt into a 2-D map of people with a grid-like code for inferred trajectories.
- [Collective behaviour in bats (Forli & Yartsev 2023)](notes/forli-yartsev-2023-bat-collective-hippocampus.md) — own place coded with which bat is there (41 % identity-modulated): the other as tagged content on one's own map.
- [Social-vector cells in mice (Zhang … Kropff & Miao 2024)](notes/zhang-kropff-2024-social-vector-cells.md) — the other is coded mostly relative to self and remaps across contexts; "not a mirror-like system"; strongest evidence against the strong hypothesis.
- [Emotion knowledge maps (Ma & Kragel 2026, Nat Commun)](notes/ma-kragel-2026-emotion-map-hippocampal-prefrontal.md) — TEM fitted to emotion data, but the map is built from rating labels and decoding is weak (r ≈ 0.04–0.10).
- [Emotion grid code in vmPFC (Ma & Kragel 2026, PLoS Biol)](notes/ma-kragel-2026-emotion-grid-vmpfc.md) — tiny six-fold valence-arousal effect (Δr ≈ 0.007, n = 18); read through a summarising fetch, numbers provisional.

Not read: Danjo 2018, Omer 2018 (paywalled; author hosts blocked), Behrens 2018 (cell.com blocked), Stachenfeld 2017 (bioRxiv 429).

Reader's verdict: the one capability is separating "where we are" from "what was there": person-specific content written once, keyed by a path-integrated relational position, recalled when the same position is reached by a different route; per-person learning scales with states visited, not transitions seen. Partner coded relative to self makes exact mirroring the zero vector. Objection: the generalisation needs an action alphabet that forms a group (loops return to start); affective dynamics decay and saturate, people are not structurally identical worlds, the human emotion-map evidence is label-built and tiny; mechanisms are recombinations (TEM-t, CSCG). Gate test on recorded dyads: do some dyadic events combine consistently enough that different routes to the "same place" predict his response?

## The algebra of event-driven state (reading round 2, 2026-11-29)

- [Transformers learn shortcuts to automata (Liu, Ash, Goel, Krishnamurthy & Zhang 2022)](notes/liu-2022-transformers-shortcuts-automata.md) — Krohn–Rhodes atoms (mod-n counters, flip-flops) glued by cascades; constant-depth shortcuts for solvable automata only; learned shortcuts fail out of distribution, recurrent solutions do not.
- [The illusion of state in state-space models (Merrill, Petty & Sabharwal 2024)](notes/merrill-2024-illusion-of-state-ssm.md) — S4 and Mamba (commuting transitions) are in TC⁰; input-dependent dense transitions do any regular language in one layer with a parallel scan.
- [Unlocking state-tracking in linear RNNs through negative eigenvalues (Grazzi et al. 2024)](notes/grazzi-2024-negative-eigenvalues-linear-rnn.md) — parity needs a negative eigenvalue, mod-3 a non-real one; Householder products with eigenvalues in [−1,1] plus resets give every regular language.
- [DeltaProduct (Siems et al. 2025)](notes/siems-2025-deltaproduct.md) — several Householder factors per token with a reset gate; S₅ in one layer; better length extrapolation.
- [PaTH attention (Yang et al. 2025)](notes/yang-2025-path-attention.md) — attention through products of data-dependent Householder transitions; flip-flop OOD error 0.0001 % vs 36–40 % for RoPE-like encodings; closest prior art to candidate 1's free variant.
- [Krohn–Rhodes and the holonomy decomposition (Egri-Nagy & Nehaniv 2015; Zimmermann 2020)](notes/egri-nagy-nehaniv-2015-holonomy-decomposition.md) — a semigroup divides a wreath product of permutation-reset components; group divisors invariant; PSPACE-hard to compute. (Maler 2010 unreachable.)
- [On the expressivity of recurrent neural cascades (Knorozova & Ronca 2024)](notes/knorozova-ronca-2024-recurrent-neural-cascades.md) — a tanh unit with w > 1 is a flip-flop; positive-weight cascades compute exactly the star-free (group-free) functions.
- [Automata cascades: expressivity and sample complexity (Ronca, Knorozova & De Giacomo 2023)](notes/ronca-2023-automata-cascades-sample-complexity.md) — sample complexity linear in the number of cascade components, against the number of states for flat automata.
- [Rational Transductors (Mohri 2026, preprint)](notes/mohri-2026-rational-transductors.md) — Cayley heads for groups, stochastic heads for resets; thin evidence.

Reader's synthesis: the right object is an input-driven semiautomaton — events act as norm-≤1 operators (gated Householder products), resets collapse rank and hold (hysteresis without a time constant), relief vs disappointment is cascade dependency (measurable as commutators); flip-flop cascades are admissible under T1, group (counting/cycle) components are not. Gains over a GRU are parallel training, inspectable operators and guaranteed structure, not expressivity. Objection: Krohn–Rhodes needs finite semigroups; on noisy ~4-min dyads with ~100 events a gated GRU or diagonal SSM stack already learns flip-flop cascades; no mechanism-level reason for a separation was found.

## Order effects, hysteresis and resets in human affect (reading round 2, 2026-11-29)

Unreachable and not cited for any result: Kahneman et al. 1993, Redelmeier & Kahneman 1996, Alaybek 2022, Mellers 1997, Aronson & Linder 1965, Kuppens & Verduyn 2017, DynAffect 2010. Read through the fetch tool's structured summaries of open full texts; each note says how much.

- [All's bad that ends bad: peak-end bias in anxiety (Müller et al. 2019)](notes/muller-2019-peak-end-anxiety.md) — 3 min of milder fear after the peak lowers remembered frightfulness by ~11/100 (η² .09).
- [Peak-end for complex experiences (Strijbosch et al. 2019)](notes/strijbosch-2019-peak-end-complex-experience.md) — for a 14-min mixed film the average beats peak and end.
- [Momentary vs end-of-day affect (Neubauer et al. 2019)](notes/neubauer-2019-retrospective-vs-momentary-daily-affect.md) — in daily life peak and last add < 3 % beyond the mean; mild recency.
- [Retrospective evaluation of sequential events (Lim et al. 2020)](notes/lim-2020-sequence-evaluation-averaging.md) — the plain average wins; mild recency weights.
- [Momentary subjective well-being (Rutledge, Skandali, Dayan & Dolan 2014)](notes/rutledge-2014-momentary-happiness-rpe.md) — happiness is an exponentially forgetting sum of expectations and prediction errors (γ 0.61, r² .47); relief and disappointment are expectation-then-outcome.
- [Dynamic changes in self-esteem (Will et al. 2017)](notes/will-2017-self-esteem-social-prediction-errors.md) — self-esteem follows social prediction errors against a slowly learned per-rater expectation (η 0.04, ~5–7 min).
- [Emotional inertia and maladjustment (Kuppens, Allen & Sheeber 2010)](notes/kuppens-2010-emotional-inertia.md) — carry-over .20–.33 at ~1.5 h; higher in depression.
- [Critical slowing down before depression (van de Leemput et al. 2014, with critique and reply)](notes/van-de-leemput-2014-critical-slowing-down-depression.md) — between-person early warnings; hysteresis not tested; months.
- [Depression as a nonlinear dynamic system (Hosenfeld et al. 2015)](notes/hosenfeld-2015-depression-bimodality.md) — two-state fits in clinical, retrospective data; hysteresis untested.
- [Stimulus-driven affective change (Vanhasbroeck et al. 2022)](notes/vanhasbroeck-2022-stimulus-driven-affect-models.md) — with known inputs, a multistable model beats a linear one for only about half of people.
- [Mood instability from mood–learning interaction (Eldar & Niv 2015)](notes/eldar-niv-2015-mood-instability-feedback.md) — mood scales the perceived value of later rewards in high-hypomanic-trait people; oscillation above loop gain ~1.2.
- [Positive emotions speed cardiovascular recovery (Fredrickson & Levenson 1998)](notes/fredrickson-levenson-1998-positive-emotion-speeds-recovery.md) — smiles speed recovery (36 s vs 56 s): faster decay, not a reset.
- [The undoing effect of positive emotions (Fredrickson et al. 2000)](notes/fredrickson-2000-undoing-effect.md) — replicated; positive films alone do nothing.
- [Time course of distraction and reappraisal (Schönfelder et al. 2013)](notes/schonfelder-2013-distraction-reappraisal-time-course.md) — distraction gates input from ~1 s, reappraisal from ~2 s; no reset.
- [Intensity and duration of negative emotions (Brans & Verduyn 2014)](notes/brans-verduyn-2014-emotion-duration.md) — episodes last ~30 min to ~18 h; rumination and importance lengthen them.

Reader's synthesis: order dependence in non-clinical humans is real but small and affine (decay plus expectation-dependent prediction errors; relief and disappointment as expectation-then-outcome); hysteresis and switch-and-hold are undemonstrated outside contested clinical data; no abrupt resets were found (positive input speeds decay; distraction gates input); time scales run from seconds to hours. A flip-flop semigroup would add capacity humans have not been shown to have, and where it matches data it matches pathology. What a faithful state must have: a fast felt term, a slower per-partner expectation, prediction-error updates with forgetting, context-dependent inertia, positive input that speeds decay, prolongation by re-entry, and many time scales.

## Relational state: emotions about the other as a bilinear or tensor object (reading round 2, 2026-11-29)

Not read (closed or blocked): the OCC book and its formalisations (Steunebrink 2012, Adam 2009), Smolensky 1990, Wang & Busemeyer 2013, Takahashi 2009, Jayakumar 2020. The OCC fortunes-of-others 2×2 is therefore not confirmed from an OCC-author source.

- [Psychological construction in the OCC model of emotion (Clore & Ortony 2013)](notes/clore-ortony-2013-occ-psychological-construction.md) — whose outcome is part of an emotion's identity; emotions as descriptions of situations; the fortunes-of-others product is not stated here.
- [The relationship between emotion models and AI (Bartneck, Lyons & Saerbeck 2008)](notes/bartneck-2008-occ-emotion-models-ai.md) — secondary: emotions about others need what the event means for him and a signed relation to him.
- [Context effects produced by question orders (Wang, Solloway, Shiffrin & Busemeyer 2014)](notes/wang-2014-quantum-question-order.md) — QQ equality holds in 70 surveys; it holds for any two projections; in V_self⊗V_other, events on one factor only always commute. (Read via paraphrase; PMC captcha.)
- [Basic reasoning with tensor product representations (Smolensky et al. 2016)](notes/smolensky-2016-basic-reasoning-tpr.md) — bind by outer product, unbind by contraction; a map from him to me is TPR unbinding; nothing stops the identity solution.
- [Learning to reason with third-order tensor products (Schlag & Schmidhuber 2018)](notes/schlag-schmidhuber-2018-third-order-tpr.md) — learned order-3 binding state; generalises to unseen name–task pairs; order effects from overwrite.
- [Empathic neural responses are modulated by perceived fairness (Singer et al. 2006)](notes/singer-2006-empathy-fairness.md) — relation learned through play × his pain: pain-matching for the fair player, reward response for the unfair one (in men); read through the observer's own pain regions.
- [The tracking of expertise (Boorman et al. 2013)](notes/boorman-2013-tracking-expertise.md) — another is judged by comparing his act with one's own prediction; separate self and other beliefs.
- [Tensor Fusion Network (Zadeh et al. 2017)](notes/zadeh-2017-tensor-fusion-network.md) — outer product beats concatenation + MLP on a small labelled set (42.0 vs 39.0); parameter-matched comparison unquantified.
- [Deep coordination graphs (Böhmer, Kurin & Whiteson 2020)](notes/boehmer-2020-deep-coordination-graphs.md) — separable values fail when value depends on the pair; a low-rank pairwise term learns quickly.

Reader's synthesis: multiplicative relation × his outcome is supported in theory and by one open study (Singer 2006), not shown as a bilinear object in the brain. Over [self, other] + MLP it adds no expressivity; it adds exact shared sign flips per relation, possible sample efficiency, inspectable rank and signs, and a falsifiable commutation rule (events on one factor commute). In the own-body version M = I is copying and the default learned map wherever data contain mimicry; copy is undefined only if the other factor is a different space (what the event means for him). Objection: a reparametrisation of Fehr–Schmidt social utility; advantages shown only on small or synthetic tasks.

## Learning that controls itself: meta-learned plasticity and affect as control of one's own learning (reading round 3, 2026-11-29)

Not read: Doya 2002 and Behrens 2007 (paywalled; open copies on blocked or unresolvable hosts). Eldar 2016 and Piray & Daw 2021 read through the fetch tool's summaries.

- [Differentiable plasticity (Miconi, Clune & Stanley 2018)](notes/miconi-2018-differentiable-plasticity.md) — per-connection Hebbian plasticity meta-learned by backprop; one-shot memorisation with few units; traces reset every episode.
- [Backpropamine (Miconi, Rawal, Clune & Stanley 2019)](notes/miconi-2019-backpropamine.md) — a network-computed modulator gates Hebbian eligibility traces into weight changes; its sign and meaning differ between runs; closest prior work for "emotion as control of one's own learning"; the modulator is untyped, so his face could route into credit.
- [Meta-learning through Hebbian plasticity in random networks (Najarro & Risi 2020)](notes/najarro-risi-2020-hebbian-random-networks.md) — only per-synapse rules inherited; adapts to an unseen damaged body in 30–80 steps; reward-free, but co-activation can build mirror maps.
- [Meta learning backpropagation and improving it (Kirsch & Schmidhuber 2021)](notes/kirsch-schmidhuber-2021-vsml.md) — every weight a tiny shared LSTM; fast association that generalises; short-horizon bias beyond the meta-training horizon.
- [General-purpose in-context learning by meta-learning transformers (Kirsch et al. 2022)](notes/kirsch-2022-gpicl.md) — memorisation, then task identification, then general learning (≥ 8,192 tasks); state size beats parameter count; a learner trained on strangers predicts "which kind of stranger", not "learning him".
- [Meta-learning representations for continual learning (Javed & White 2019)](notes/javed-white-2019-oml.md) — frozen meta-learned representation plus online SGD; a sparse code emerges unasked; the forgetting baseline.
- [Learning to continually learn (Beaulieu et al. 2020)](notes/beaulieu-2020-anml.md) — a meta-learned suppress-only gate gives selective plasticity (600 classes in sequence, 63.8 % vs 18.2 %); the gate must be keyed on the agent's own state here (L4).
- [Mood as representation of momentum (Eldar, Rutledge, Dolan & Niv 2016)](notes/eldar-2016-mood-momentum.md) — mood as a running average of prediction errors added to every update, so one surprise teaches many states; high gain oscillates.
- [Joint estimation of stochasticity and volatility (Piray & Daw 2021)](notes/piray-daw-2021-stochasticity-volatility.md) — learning rate rises with volatility and falls with noise; one "arousal raises plasticity" dial is the anxious failure mode.
- [Metalearning and neuromodulation (Doya 2002) — NOT READ](notes/doya-2002-metalearning-neuromodulation.md) — access failures recorded; second-hand mapping flagged as unverified.

Reader's synthesis: Backpropamine already is "unnamed broadcast modulators that decide which coincidences become weight changes", and ANML adds "where learning happens"; the one capability worth testing joins them with Eldar's momentum, with the gate keyed on the agent's own body and drives: what is learned in one state is not overwritten in another, and two states with the same output differ in weight change after the same probe. Principle 6 requires hard input masks on the modulator and gate, no plastic route from his face to displays, and a self-prediction plus not-forgetting meta-objective. Objection: 4-minute stranger conversations can only meta-train rules for minutes of adapting to a stranger (horizon gap; GPICL predicts task identification rather than learning him), and the population objective includes mimicry.

## Measured on the recorded conversations (from the Mac)

- [Measured facts about the recorded conversations (M3 work, D117–D129)](notes/mac-m3-measured-dyad-facts.md) — event rates (about 2.4 laughs and 2–3 strained moments per 4-min conversation), minute-scale face coupling between partners only in the smile group (6 pairs ≥ 0.2), the speaking face dominated by articulation; design implications.

## What emerges without labels in learning systems (reading round 3, 2026-11-29)

Several PMC texts were read through the fetch tool's structured summaries (PMC served a captcha for direct downloads); unreachable: Yoshida et al. 2024 bioRxiv preprint, Goh et al. 2021 (distill.pub).

- [A generic self-learning emotional framework for machines (Hernández-Marcos & Ros 2024)](notes/hernandez-marcos-ros-2024-self-learning-emotion-patterns.md) — eight label-free clusters of a PPO lander's reward and value windows, named afterwards from a hand-built appraisal table; never fed back.
- [Basic emotions and adaptation (Pacella et al. 2017)](notes/pacella-2017-evolved-fear-agents.md) — negative case: evolved "fear" built on designed inputs.
- [Co-constructed emotion via collective predictive coding (Zhang, Hoang, Taniguchi & Horii 2026)](notes/zhang-2026-co-constructed-emotion-cpc.md) — unsupervised categories from face, voice and a simulated body aligned between two agents by a naming game; the body is generated from labels.
- [Learning to generate reviews and discovering sentiment (Radford, Jozefowicz & Sutskever 2017)](notes/radford-2017-sentiment-neuron.md) — one causal, persistent sentiment unit from next-byte prediction on 38 billion bytes; it tracks the writer's valence.
- [Linear representations of sentiment in LLMs (Tigges et al. 2023)](notes/tigges-2023-linear-sentiment-direction.md) — one bipolar causal direction, stored on commas and names and re-read by attention, not carried as a state.
- [Unsupervised identification of internal states that shape natural behavior (Calhoun, Pillow & Murthy 2019)](notes/calhoun-2019-glm-hmm-internal-states.md) — 46 h of fly courtship yields 3 hidden states, each a different input-to-output mapping; the operational test of a state.
- [The emergence and influence of internal states (Flavell et al. 2022)](notes/flavell-2022-emergence-influence-internal-states.md) — review: five testable features (pleiotropy, persistence, scalability, generalisation, valence).
- [Mood as representation of momentum (Eldar et al. 2016), second reading](notes/eldar-2016-mood-as-momentum.md) — a normative reason for one global valenced variable when outcomes across sources are correlated (duplicate of eldar-2016-mood-momentum.md from the other reader; both kept).
- [Emotions as computations (Emanuel & Eldar 2023)](notes/emanuel-eldar-2023-emotions-as-computations.md) — emotions as three RL signals (value change, controllability-weighted advantage, prospect deviation); moods as their integrals.

Reader's synthesis: a valenced coordinate emerges when the training signal has one dominant persistent latent cause, and discovery from scratch took billions of bytes; one person's year is 3–5 orders of magnitude less. Nothing in ML shows a label-free state that is global and reorganises perception, memory and action. The only mechanism is Eldar's pooled prediction-error integrator, which is designed. Proposed route (the reader's inference, unsupported by any study): globality derived from the body (all domains pay out through the same few regulated variables, so outcomes correlate), integrals of the agent's own credit signals with learned timescales and broadcast gains, tested by Calhoun's criterion (does the state switch input-output mappings?) and Flavell's five features. Objection: trained to predict him, what emerges is his evaluative state (copy and approval route); trained on its own body, it is the homeostatic core read out.

## The Social Relations Model and partner-specific expressive behaviour (for measurement spec 2, 2026-11-29)

Not read (hosts outside the network or paywalled): Kenny 1994, Kenny & La Voie 1984, Back & Kenny 2010, Kenny, Kashy & Cook 2006, Kenny & Malloy 1988. The SRM is read in open restatements by estimator authors.

- [ML estimation of a social relations SEM (Nestler, Lüdtke & Robitzsch 2020)](notes/nestler-2020-ml-social-relations-sem.md) — SRM equations, round robin, ANOVA vs ML vs Bayes; few small groups estimate person effects poorly.
- [A dynamic SRM for clustered longitudinal dyadic data (Pillinger et al. 2023)](notes/pillinger-2023-dynamic-social-relations-model.md) — repeated measures separate relationship from error; relationship ≈7–24 % of a 20-s snapshot (reader's derivation); partner-driven cross-lags ≈0.
- [Tendency to laugh is a stable trait (Wood et al. 2022)](notes/wood-2022-laughter-round-robin.md) — laughter: actor 56 %, partner 4 %, relationship + error 39 %; dyadic reciprocity .38.
- [Children's emotion expression, an SRM approach (Hubbard et al. 2023)](notes/hubbard-2023-children-emotion-expression-srm.md) — "happy": actor 20–44 %, partner ≈0, relationship 38–62 % (dyad × occasion); reciprocity .66.
- [Question asking as a dyadic behavior (Kluger & Malloy 2019)](notes/kluger-malloy-2019-question-asking-srm.md) — a turn behaviour: actor ≈31–34 %, partner ≈13–18 %, relationship ≈29–39 %.
- [Affective presence in speed-dating (Berrios, Totterdell & Niven 2015)](notes/berrios-2015-affective-presence-speed-dating.md) — felt positive affect: actor 30 %, partner 15 %, relationship ≈5 % after 4 min.
- [Young children's emotional responses to new peers (Sosa-Hernandez et al. 2026)](notes/sosa-hernandez-2026-new-peer-affect-one-with-many.md) — one-with-many design; weak source.

Reader's synthesis: for expressive behaviour, actor variance is large, partner variance near zero for positive expressions, and the dyad-specific term is large but in every study is dyad × occasion; no study estimates a relationship component stable across occasions for nonverbal behaviour, at the grain of single windows, or its formation among strangers. ICC 0.005 is a reasonable minimal effect (extrapolated). The spec's S-group replication is stronger than common practice; its hand-built estimator should be backed by a cross-classified random-effects SRM; matching must be symmetric across groups; seal a minimum number of partners per person; add reciprocity readouts and a crossed bootstrap.

## arXiv sweep 2025–2026 (reading round 4, 2026-11-30)

About 650 records screened by title, about 180 abstracts, 9 papers read in full; relevant papers already in research/ were not re-read.

- [arXiv sweep 2025–2026 (screening note)](notes/arxiv-sweep-2025-2026.md) — every query used and about 140 relevant screened papers, each tagged read / repo / abstract / title.
- [EvolvingAvatar (Chen et al. 2026)](notes/chen-2026-evolvingavatar-ttt-dyadic-head.md) — test-time-trained fast weights adapt a dyadic head within each Seamless conversation; the inner loop is written by his face; resets between conversations.
- [Parent–infant homeostatic co-regulation via CPC (Tsubamoto & Horii 2026)](notes/tsubamoto-horii-2026-parent-infant-mhng-co-regulation.md) — the parent tracks the infant's body state through its own model of joint actions; alignment after ~20 iterations, long before cue learning (~500).
- [Partner modelling emerges in recurrent agents, but only when it matters (Mon-Williams et al. 2025)](notes/mon-williams-2025-partner-modelling-emerges.md) — partner representations emerge only when the agent can influence the partner; blind agents learn partners from their own outcomes.
- [Proprioceptive–visual correspondence for self-other distinction (Chen et al. 2026)](notes/chen-2026-proprioceptive-visual-self-other.md) — self found without labels as what co-varies with own proprioception; human motion retargeted by inverting the own body model.
- [Somatic marker analogues via emotion-vector re-injection (Glover 2026)](notes/glover-2026-somatic-marker-echo-reinjection.md) — white-box; re-injection shifts orientation but changes decisions only with a text label.
- [A computational goal-directed theory of affect (Hilpert et al. 2026)](notes/hilpert-2026-goal-directed-theory-affect.md) — hand-specified scalar affect; the architecture frontier is still hand-made.
- [Partner-specific affective precision in social active inference (Shah & Pashea 2026)](notes/shah-pashea-2026-partner-local-affective-precision.md) — per-partner confidence sets policy gain; its stale-confidence lag is the gain route K6 forbids.
- [ThinkFlow: self-evolving latent user memory (2026)](notes/thinkflow-2026-latent-user-memory-next-utterance.md) — a per-user latent learned in deployment by predicting the user's next utterance from the state and the agent's own last reply; the in-life phase adds little.
- [IFRGA: intentional facial reaction agent (Zhang, Wang & Song 2026)](notes/zhang-wang-song-2026-ifrga-intentional-facial-reaction-agent.md) — the 2026 state of the art for a listener face with internal state: an LLM's carried thoughts plus lexicon valence-arousal; the design the constraints exclude.

Reader's synthesis: no recent paper solves the core problem, but every part a candidate might claim now has a 2025–2026 precedent (in-life per-user state from words: ThinkFlow; within-conversation partner adaptation on Seamless: EvolvingAvatar; emergent partner models: Mon-Williams; tracking the other through one's own action model: Tsubamoto & Horii). Coupling to a black-box LLM remains composition or selection. Most promising direction: an own-act-conditioned, meta-learned fast-weight partner model as the learning sector B_T, inner loss = predict his next words and timing given the agent's own last act; strongest reason it may fail: his words may carry too little person-specific signal in a few hours (D134 R² 0.0017; ThinkFlow's in-life phase adds little).

## Reply timing and the partner (for M3's latency readout, 2026-11-30)

- [Dyadosyncrasy in turn-taking (Cavalcanti & Skantze 2025) and fast responses signal connection (Templeton et al. 2022)](notes/turn-timing-dyad-effects-2022-2025.md) — Fisher's pair-conversation term carries 0.415 of TFO variance, but one call per dyad confounds it with the telephone channel and within-call entrainment; Templeton's round-robin shows partner reply speed drives felt connection, with no SRM decomposition. M3's cross-interaction, directed readouts are not redundant; per-partner timing may be conditioned on, never optimised for connection.

## Reading round 5: full-duplex models and conditioning a frozen model from outside (for the MiniCPM-o coupling, 2026-11-30)

**The interaction layer and its peers**
- [MiniCPM-o 4.5 report](notes/minicpm-o-4-5-2026-report.md) and [its code and cards](notes/minicpm-o-4-5-code-and-cards.md). `is_listen` is the LM head's `<|listen|>`/`<|speak|>` choice at the last audio position of each 1-s unit (64 visual + 10 audio tokens).
  - Hooks: a per-layer residual vector (`llama_set_adapter_cvec`), soft tokens, logits, and the TTS input `emb_text + L2norm(projector_semantic(h))`.
  - The developers say M1/M2/M3 cannot run real-time duplex.
- [CosyVoice 2](notes/cosyvoice2-2024.md): style control by labels and text only; CAM++ speaker embedding is the only continuous vector.
- [Moshi](notes/defossez-2024-moshi.md): fully learned timing; temperature moves overlap and gaps; an unused per-step "sum" conditioning path; not on M1.
- [PersonaPlex](notes/personaplex-2026.md): a role and voice prompt forced once per session; data alone shifts its Full-Duplex-Bench timing.
- [BayLing-Duplex](notes/bayling-duplex-2026.md) and [DuplexOmni](notes/duplexomni-2026.md): timing from data and state tokens; no external modulation.
- [Full-duplex survey](notes/full-duplex-survey-2026.md): decision layers L0–L3. L3 (a shared latent decides) is empty. Emotion, face and personalisation are not on its open-problem list.
- [Thinking Machines' interaction models](notes/thinking-machines-interaction-models.md): **read in the original (2026-12-01).** 200-ms micro-turns, encoder-free, trained from scratch, an async background model sharing context; 276B MoE (12B active). Its "FD-bench" is Full-Duplex-Bench: v1 turn-taking latency 0.40 s (Gemini-minimal 0.57, GPT-realtime-2 minimal 1.18): published anchors for BC1. Nothing on internal state, affect or face.

**Benchmarks (protocols to run as published)**
- [Full-Duplex-Bench v1–v3](notes/full-duplex-bench.md): TOR, backchannel frequency and JSD, latency; v1.5 overlap handling. MiniCPM-o 4.5 on v1: pause TOR 0.27/0.46, backchannel JSD 0.90, smooth-turn latency 1.22 s, interruption latency 1.41 s.
- [FD-Bench (Peng et al. 2025)](notes/fd-bench.md): interruption success and delays; no MiniCPM-o numbers.
- [Duplex-MPE](notes/duplex-mpe.md): multi-party; MiniCPM-o best of eight; it still fails 722 of 1,661 answering windows.
- [MultiTalk](notes/multitalk.md): most likely 2609.36903 (content only; trained with emotion labels). MeiGen's "Let Them Talk" is offline speaker lip-sync.

**Conditioning a frozen model from outside**
- [Activation steering](notes/activation-steering-2023-2024.md) (ActAdd, CAA, RepE, CAST); [ReFT](notes/reft-2024.md); [prefix tuning and LLaMA-Adapter](notes/prefix-and-llama-adapter.md); [LoRA and hypernetwork LoRA](notes/lora-and-hyperlora.md); [gated cross-attention and ControlNet](notes/gated-cross-attention-and-controlnet.md); [FiLM](notes/film-2017.md).
- [Side and ladder tuning](notes/side-and-ladder-tuning.md); [SSM side networks](notes/ssm-side-networks.md): MoMa's multiplicative, identity-preserving write beats plain addition in a frozen ViT.
- [RMT and PPLM](notes/rmt-and-pplm.md); [VAP turn-taking](notes/vap-turn-taking.md): Prompt-Guided VAP; FiLM listener-style VAP fails to generalise to new listeners; backchannel rate varies twice as much across people as turn-onset rate.

**Reader's synthesis.**
- **No published system couples a time-varying learned state into a duplex model's timing or expression.**
- **Already taken** (a new mechanism must differ from all of these):
  - additive directions with any scalar;
  - subspace overwrite;
  - extra key/value memory;
  - gated cross-attention to outside tokens;
  - low-rank and hypernetwork weight deltas, including mixtures by the condition;
  - trainable copies with zero-init links;
  - feature-wise modulation (FiLM; MoMa's multiplicative SSM write);
  - zero-init gating as the safety device.
- **Open:**
  - a state with its own dynamics changing the **attention operator itself** (its geometry, kernel or temperature);
  - **structural guarantees** on sign, ceiling and attractors. Every existing gate is a learned constant or a hand-set dose;
  - a continuous state in `is_listen`.
- **Hard facts the design must meet:**
  - decisions come at a 1-s grain, so sub-second timing and the face come from the engine's 30-Hz loop;
  - adding tokens grows the KV cache, so writing into the residual or the attention is preferred;
  - per-frame generated adapters cannot be merged and add latency at batch size 1;
  - M1 real-time feasibility is in doubt.

**In-domain steering (read 2026-11-30, after coupling round 2's critique)**
- [SteerDuplex (2609.12623)](notes/steerduplex-2026.md): instruction-following steerability by full retraining (SFT + two RL stages), not activation steering. RL improves Full-Duplex-Bench timing but cuts off more. Speed and length are the hardest attributes (32 % all-pass).
- [Emotion steering in frozen Moshi (2610.08887), with Chang et al. 2026 (2606.11386)](notes/moshi-emotion-steering-2026.md):
  - **Moshi emotion steering.** Label-derived vectors at three layers work only for sad, which overshoots. High-arousal emotions share a 61–64 % component that cannot be projected away. Word error rises 8–47 points, while random vectors of the same norm cost nothing. Speech gets 17–81 % longer.
  - **Chang et al.** A label-free listen–speak difference vector, pulsed for 3 frames at an interruption, improves answer correctness (0.22 → 0.34). Sustained steering hurts.
  - **The prediction for M5:** sustained additive steering will cost content. Short event-timed pulses may be cheap.

**Fast–slow dialogue agents** (for frame F3, the Claude–layer division of labour; read 2026-11-30)
- [Fast–slow dialogue agents](notes/fast-slow-dialogue-agents.md):
  - **The six papers:** SALMONN-duo (a DELEGATE token trained from its own correctness, plus RL with a per-call cost), MoshiRAG, RelayS2S (a verifier that keeps the fast opening), Gander and Realtime-Venus (both on MiniCPM-o 4.5), and Jarvis (a routing-only LoRA gate trained by RL).
  - **The slow side always sees text only.**
  - **Delays** are hidden behind a lead from the fast model.
  - **Gander's cost:** the fine-tune dropped WorldSense from 55.7 to 49.6.
  - **Venus's front end** over-delegates.
  - **Reader's synthesis:** a learned, cost-penalised delegate token (SALMONN-duo's form) fits "learned, not rules" and the ~450 calls/day budget, but needs a fine-tune first (F9). Whether Claude is called is itself state-dependent, so it must be kept out of route H or counted in its bound.

## Reading round 6: the cascaded structure, turn-taking models and listener responses (for problem-cascaded-coupling.md, 2026-12-01)

- [VAP follow-ups and small turn models](notes/vap-followups-and-turn-models.md): the exact published VAP evaluation protocol (L_vap; zero-shot Shift/Hold, shift-prediction, backchannel-prediction, Short/Long; wF1 then balanced accuracy; drifting splits). Eleven ways an outside input conditions a turn model, **none a learned time-varying agent state**. Stronger models: DualTurn (0.5B), Endpoint Anticipation (25M + Mimi; cut Unmute's latency from 1.2 s to 0.69 s), Hierarchical EOT (1.1M). MaAI's VAP, backchannel and nod models on Mimi at 12.5 Hz, the same grid as Kyutai STT. LPS-TC: instruction text alone moves the turn delay from 1,520 to 490 ms and backchannels from 0 to 5.2/min.
- [Cascaded full-duplex systems](notes/cascaded-duplex-systems.md): seven decision families. Only streaming plug-in state predictors have end-to-end Full-Duplex-Bench scores (0.81–0.93, on GPUs). None runs on Apple hardware. No laughs. No coupling to a learned state; PersonaKit uses rule tables in the prompt. Voice-Light: a plain timing policy beat a learned end-of-turn model.
- [Backchannel and listener response](notes/backchannel-and-listener-response.md): timing F1 23–34 % across languages; 16 % of partner laughs answered. Form is learned label-free from context (Qian & Skantze, 72 % against humans' 47 %). GLARE is a listener-reaction protocol on Seamless (rule detector: evaluation only). Listener-state conditioning is static per person or label-based, and does not transfer to new people.

**Reader's synthesis.**
- **No published system lets a learned, time-varying internal state of the agent set** when it takes a turn, backchannels, laughs, interrupts or overlaps, or the form of these, or its listening face, or its tone. Every existing conditioning is:
  - an observed signal;
  - a per-person or per-segment code;
  - a label;
  - an instruction text.
- **What the evidence suggests:**
  - Timing is partly the listener's own choice: humans differ, and random timing still scores 3.8/5.
  - Text instructions alone can move a turn model's timing over the human range (LPS-TC). So a state *can* in principle steer it, but instructions are prompt text, which the operator forbids.
  - The natural entry point is the **uptake** of opportunities the partner's speech cues, and their **form**, read off a per-frame turn model.

## Reading round 7 (2026-12-01): for the internal-state redesign (problem-internal-state.md)

### State-space and attention-based sequence models (stability and online memory)
- [LRU](notes/orvieto-2023-lru.md): λ = exp(−exp(ν) + i·exp(θ)), so |λ| < 1 for every parameter; normaliser √(1−|λ|²); stable by construction.
- [Mamba](notes/gu-dao-2023-mamba.md): selective SSM; Thm 1, the N = 1 case is a gated convex combination (state stays in the hull of its inputs).
- [SSD / Mamba-2](notes/dao-gu-2024-ssd-mamba2.md): scalar-decay SSM = masked linear attention, y = (L ∘ CBᵀ)X.
- [Linear transformers as fast-weight programmers](notes/schlag-irie-schmidhuber-2021-linear-transformers-fwp.md): the delta rule overwrites selectively, leaving orthogonal keys intact; capacity ≤ d orthogonal keys.
- [DeltaNet, parallel](notes/yang-2024-deltanet-parallel.md): I − βkkᵀ has eigenvalues 1 and 1 − β‖k‖². Without decay there is no uniform norm bound.
- [Gated DeltaNet](notes/yang-kautz-hatamizadeh-2025-gated-deltanet.md): S_t = α_t S_{t−1}(I − β_t k_t k_tᵀ) + β_t v_t k_tᵀ = decay plus one SGD step on ½‖Sk − v‖². With unit keys and α ≤ α_max < 1 it is a Frobenius contraction, so ‖S‖ ≤ V/(1 − α_max) (reader's derivation). **The cleanest stability hook.**
- [TTT layers](notes/sun-2024-ttt-layers.md): the hidden state is a learner, updated by a gradient step on a self-supervised loss; linear TTT = linear attention, Nadaraya–Watson = softmax attention.
- [Titans](notes/behrouz-2025-titans.md): memory updated by surprise (momentum SGD) with a forgetting gate; no stability result.
- [Modern Hopfield](notes/ramsauer-2021-hopfield-is-all-you-need.md): energy E decreasing under the attention update (a CCCP step); contraction to a unique fixed point if β·m_max² < 1; exponential storage capacity. **A Lyapunov function to reuse.**
- [LTC](notes/hasani-2021-liquid-time-constant.md) and [CfC](notes/hasani-2022-closed-form-cfc.md): bounded time constants. The fused step is a convex combination, so any box containing its terms is invariant.
- [xLSTM](notes/beck-2024-xlstm.md) (qualitative), [RWKV-7](notes/peng-2025-rwkv7-goose.md) (a generalised delta rule; its eigenvalues lie in (−1, 1) under stated conditions), [S5](notes/smith-2023-s5.md) (exact ZOH with per-step Δ for irregular ticks).
- **Compute:** all of these are well under 1 M multiply-accumulates per tick per layer at 10 Hz on CPU.

### Continual learning, replay, and convergence of learning by living
- [Borkar, two-timescale stochastic approximation](notes/borkar-two-timescale-sa.md) (the 1997 paper itself is paywalled; read through Borkar's own 2024 restatement): fast a(n), slow b(n) = o(a), Robbins–Monro steps, bounded iterates, a unique stable λ(y) for the fast ODE and a unique globally stable y* for the slow one give (x, y) → (λ(y*), y*) almost surely. With state-dependent Markov noise (the agent's acts shape its data), the limit is only an internally chain-transitive set without unique equilibria. **The "what learning by living converges to" theorem.**
- [Deb and Bhatnagar 2025, N timescales](notes/deb-bhatnagar-2025-multi-timescale-sa.md): the same for N timescales, with checkable boundedness conditions; vanishing perturbations (a day batched into one nightly step) leave the limit unchanged.
- [Konda and Tsitsiklis 2004](notes/konda-tsitsiklis-2004-two-timescale-rate.md): linear case; with Polyak averaging, the slow iterate has the optimal covariance, independent of the fast step schedule (consolidation as averaging).
- **The common limit:** Robbins–Monro steps drive plasticity to 0, so none of these tracks a partner who changes.
- [Benna and Fusi 2016](notes/benna-fusi-2016-synaptic-consolidation.md): with constant plasticity, a chain of coupled variables gives memory decay ∝ t^(−1/2), optimal under its assumptions; lifetime about N / log N. A stationary-regime guarantee: neither forgets nor freezes.
- [Kaplanis 2018](notes/kaplanis-2018-complex-synapses-rl.md): Benna–Fusi chains on every parameter of an RL agent (1.5–2× compute), without task boundaries or a replay buffer. A template for the online + nightly split.
- [EWC](notes/kirkpatrick-2017-ewc.md): diagonal-Fisher Laplace penalty; its effective step falls like 1/t, so the accumulated Fisher needs decay.
- [Loss of plasticity (Dohare 2024)](notes/dohare-2024-loss-of-plasticity.md): continual backprop (reinitialising low-utility units) keeps plasticity; Adam and dropout hurt. [Lyle 2023](notes/lyle-2023-understanding-plasticity.md): a label-free plasticity measure; layer norm helps most.
- [Deep generative replay (Shin 2017)](notes/shin-2017-deep-generative-replay.md): with a mixing ratio r, nightly replay converges to a recency-weighted mixture of past days, and r_n = 1/n gives joint training on everything lived (reader's derivation). [Sleep-like replay (Tadros 2022)](notes/tadros-2022-sleep-replay-consolidation.md): summary-level reading only; no guarantee.
- **Already in research/ (read earlier, outside this folder):** [CLS 1995](../mcclelland-1995-complementary-learning-systems.md), [CLS updated 2016](../kumaran-2016-cls-updated.md), [brain-inspired replay 2020](../van-de-ven-2020-brain-inspired-replay.md), [EWC and SI](../ewc-si-2017-weight-importance.md).

### Allostasis, interoception, homeostatic RL
- [Keramati and Gutkin 2014](notes/keramati-gutkin-2014-homeostatic-rl.md): reward = drive reduction, r = D(H_t) − D(H_t + K_t). With γ < 1, the sum of discounted rewards = D_0 + (γ−1) · (sum of discounted drives), so maximising reward = staying near the setpoint (proof for trajectories ending at the setpoint). Reader's infinite-horizon form: SDR = D_0 − (1−γ)Σγ^{t−1}D_t ≤ D_0, i.e. **no policy earns more than the current drive.**
  - **Eq. 10, the failure condition:** reward computed from a sensory estimate K̂ is rational "only as long as K̂_t is an unbiased estimation of K_t". If the bond need's intake is read off partner expressions the agent can elicit, this is the saccharin failure. **The bond-satiation proof must constrain the estimator, not only the drive.**
  - **Drive shape:** a drive-independent bonus gives bounded overshoot only if the drive grows faster than linearly in the deviation (n > m). Eq. 8 has a sign misprint (reader's check; verify against the PDF before use).
- [Laurençon 2021, continuous-time homeostatic RL](notes/laurencon-2021-continuous-time-hrrl.md): Lemma 1, V^π = d(δ_t) + ln(γ)·J^π (J = discounted drive) for a body that drifts on its own. No endpoint assumption. The reader's corollary: value ≤ the current drive for every policy, with equality only by staying at the setpoint. The same holds for a coupled drive d_self + w·d_partner. **Usable directly for bond satiation.**
- [Sennesh et al. 2022](notes/sennesh-2022-interoception-modeling-allostasis-control.md): the allostatic objective log p(x_t; ρ_t) − log p(x_{t−1}; ρ_{t−1}) is drive reduction with drive = −log p. Its long-run average telescopes to 0, so discounting or a control cost must break the tie (reader's derivation).
- [Seth and Friston 2016](notes/seth-friston-2016-active-interoceptive-inference.md): affective content rests on interoceptive predictions. The infant learns the "(m)other" as one hidden cause of its own interoceptive changes.
- [Petzschner et al. 2021](notes/petzschner-2021-computational-models-interoception.md), [Tschantz et al. 2022](notes/tschantz-2022-interoceptive-control-active-inference.md) (valence = −dF/dt, the same signal as drive-reduction reward for a homeostatic agent).
- [Juechems and Summerfield 2019](notes/juechems-summerfield-2019-where-does-value-come-from.md): NOT READ (unreachable).
- **Already in research/ (read earlier):** Yoshida and Man 2024/2025, Yoshida–Sprekeler–Gutkin 2025, Smith–Parr–Friston 2019, Hesp et al. 2021, Stephan et al. 2016, Barrett 2017.

### Social bonding, social homeostasis, embodied simulation
- [Liu…Dulac 2025](notes/liu-dulac-2025-hypothalamic-social-need-satiety.md): separate hypothalamic need and satiety populations; satiety inhibits need. The need plateaus after about 5 days of isolation; 1 h of reunion satiates it. Satiety activation reduces seeking only in isolated animals; touch satiates, sound and smell do not. **The most direct biological model of a satiable bond need.**
- [Matthews and Tye 2019](notes/matthews-tye-2019-social-homeostasis.md), [Lee, Chen and Tye 2021](notes/lee-chen-tye-2021-social-homeostasis-acute-chronic.md) (utility = quantity × quality, with a preferred quantity and an aversive surplus), [Matthews 2016](notes/matthews-2016-drn-dopamine-loneliness.md) (a loneliness-like state, aversive and not rewarding; no effect when sated).
- [Coan and Sbarra 2015](notes/coan-sbarra-2015-social-baseline-theory.md) (support lowers perceived demand; threat to a familiar other is encoded like threat to the self), [IJzerman 2015](notes/ijzerman-2015-social-thermoregulation.md), [Atzil and Gendron 2017](notes/atzil-gendron-2017-synchrony-allostasis-emotion-concepts.md) (valence = deviation from or regaining of allostasis; arousal = its amplitude), [Atzil 2017](notes/atzil-2017-dopamine-medial-amygdala-bonding.md) and [Feldman 2020](notes/feldman-2020-affiliative-neuroscience-synchrony.md) (summary-level; healthy synchrony about 30 %, above 45 % harmful).
- [Khan and Cañamero 2022](notes/khan-canamero-2022-social-buffering-agents.md), [Khan 2025](notes/khan-2025-social-allostasis-animats.md): working equations for social drive and an allostatic setpoint in agents (hand-designed).
- [Kilner, Friston and Frith 2007](notes/kilner-friston-frith-2007-predictive-coding-mirror.md): the observer infers the other's state with its own forward model ("no separate inverse model"). [Rychlowska 2014](notes/rychlowska-2014-blocking-mimicry-smiles.md): blocking one's own mimicry erases the genuine-versus-false smile distinction. [Gallese 2014](notes/gallese-2014-bodily-selves-embodied-simulation.md) (summary-level): self and other are kept apart by a gain asymmetry in the shared mechanism.
- **NOT READ (paywalled or blocked; open papers by the same authors were read instead):** [Atzil 2018](notes/atzil-2018-growing-social-brain.md), [Feldman 2017](notes/feldman-2017-neurobiology-human-attachments.md), [Niedenthal 2010 SIMS](notes/niedenthal-2010-sims-simulation-of-smiles.md), [Wood 2016](notes/wood-2016-fashioning-the-face.md), [Beckes and Coan 2011](notes/beckes-coan-2011-social-baseline-theory.md).
- **Already in research/ (read earlier):** Hess and Fischer 2013, Cañamero attachment robotics, Yoshida and Man.

### Reading round 8 (2026-12-01): learning-theory citations for the internal state's value
- [Tsitsiklis and Van Roy (NIPS 1996 version; the TAC 1997 journal version NOT READ)](notes/tsitsiklis-van-roy-1997-td-function-approximation.md): linear on-policy TD(λ) converges w.p.1 under a unique positive invariant distribution, full-rank features and Robbins–Monro steps. ‖Φr* − J*‖_D ≤ (1 − λα)/(1 − α)·‖ΠJ* − J*‖_D, i.e. a factor of 61 at γ = 1 − 1/6000 and λ = 0.99. Off-policy sampling can diverge.
- [Perkins and Precup 2002](notes/perkins-precup-2002-convergent-api.md): approximate policy iteration converges to a unique policy if the improvement operator is ε-soft and Lipschitz with a small enough constant (c < 1/(‖Φ‖ c_w2)). Each evaluation is assumed to run to convergence.
- [Melo, Meyn and Ribeiro (corrected arXiv version)](notes/melo-meyn-ribeiro-2008-rl-function-approximation.md): online SARSA with linear function approximation converges if the policy is soft and C-Lipschitz with C < C₀ (finite states; the threshold scales with 1 − γ).
- [Gordon 2000](notes/gordon-2000-sarsa-converges-to-region.md): with the policy fixed within a trajectory, the weights converge to a bounded region, not a point; the policy can chatter.
- [Murray and Trevarthen 1985](notes/murray-trevarthen-1985-double-video.md), [Rochat, Neisser and Marian 1998](notes/rochat-neisser-marian-1998-interpersonal-contingency.md): NOT READ (no open copy reachable).
- **For IS-8:** none of these covers the exact scheme (a nightly freeze, TD(0.99), a continuous state, a value of V rather than Q). The honest claim is per-day convergence of evaluation (Tsitsiklis and Van Roy, modulo feature drift and finite days), and convergence across days to a region (Gordon), or to a point if the clipped softmax is soft and Lipschitz enough (Perkins and Precup; Melo et al.), with τ_V large. The infant-contingency citations stay unread until an open copy is found.

## Reading round 9 (2026-12-01): for the widened internal state (problem-internal-state-v2.md)

### Compute
- [GPU costs and Mac inference (fact sheet)](notes/gpu-cost-and-mac-inference-2026.md).
  - **Prices:** RunPod A100 80GB $1.79/h, H100 $2.89–3.99, L40S $1.09, 4090 $0.89 (price files refreshed November 2026).
  - **Seamless Interaction:** 4,065 h, 64,739 interactions, 4,284 participants, about 27 TB.
  - **A worked estimate:** a 50M model, 5 epochs at 30 Hz both sides, takes about 4–12 A100-hours, about $7–22 per run. Data movement, not compute, is the real cost.
  - **On the M1 Pro**, a 50M recurrent model at 10 Hz is about 1–2 ms per step by bandwidth estimate. To be measured.

### Energy landscapes, attractors and vector fields over learned latents
- [Manek and Kolter 2019, stable deep dynamics](notes/manek-kolter-2019-stable-deep-dynamics.md): f = f̂ − ∇V·ReLU(∇Vᵀf̂ + αV)/‖∇V‖², with V from an input-convex network. Stable by construction on a 320-d VAE latent. **Needs as Lyapunov-like structure; the correction vanishes as V → 0**, so satiation is structural. Limits: one equilibrium, no inputs, no moving setpoint.
- [Pang 2020, latent EBM prior](notes/pang-2020-latent-space-ebm-prior.md) and [Pang and Wu 2021, symbol–vector coupling](notes/pang-wu-2021-symbol-vector-coupling-ebm.md): an energy over a learned latent. With an information bottleneck, the discovered categories match emotion labels on Daily Dialog (homogeneity 0.56 against ≤ 0.16) **without using labels**. Emotion as regions, unsupervised.
- [Maheswaranathan 2019, line attractor](notes/maheswaranathan-2019-line-attractor-sentiment.md), [universality](notes/maheswaranathan-2019-universality-individuality.md), [JSLDS (Smith, Linderman, Sussillo 2021)](notes/smith-linderman-sussillo-2021-jslds.md): find fixed points by minimising q, linearise around them, read time constants. Sentiment-trained networks form a valence line attractor. **The toolkit for finding emotion regions in a trained state.** [Sussillo and Barak 2013](notes/sussillo-barak-2013-opening-the-black-box.md): NOT READ.
- [Fountas 2020](notes/fountas-2020-deep-active-inference-mc.md), [Millidge 2020](notes/millidge-2020-deep-active-inference-policy-gradients.md): deep active inference. Needs sit as preferences over observations, outside the latent; the epistemic term added little beyond max-entropy RL.
- [Flow matching (Lipman 2023)](notes/lipman-2023-flow-matching.md): a way to regress a field from trajectories. It is not a gradient field and does not fade at satiation.

### Large latent models of dyadic interaction, and latent world models
- [Seamless Interaction models (Meta 2025)](notes/meta-2025-seamless-interaction.md): a 137-d face code per frame (a 128-d unsupervised "Imitator" expression code plus head pose), 258-d SMPL-H body, speech tokens at 12.5 Hz. **No persistent state;** emotion only as a bucketed classifier value. The motion model is a 12-layer diffusion transformer (hidden 1024, about 150 M parameters by estimate; weights unreleased). The data: 4,065 h, 64,739 interactions, 4,284 people.
- [DIM, joint latent](notes/tran-2024-dim-joint-latent.md): the only joint latent of both people. Per-role masked code prediction, codebook 512 × 128, CANDOR 850 h.
- [ARIG](notes/guo-2025-arig.md): causal, 40 ms per frame; carries a 2-minute chunk memory and a state vector (trained against annotated turn-taking states). [INFP](notes/zhu-2024-infp.md): label-free motion latent with speaking and listening memory banks; its "style" vector is fixed per clip.
- [V-JEPA 2](notes/assran-2025-v-jepa-2.md) (1B encoder; planning 16 s per action on a 4090, not live), [TD-MPC2](notes/hansen-2024-td-mpc2.md) (a 512-d SimNorm latent trained by self-prediction, no decoder; 48M parameters cost 12 RTX-3090 GPU-days on 545M transitions), [SPR](notes/schwarzer-2021-spr.md) (self-prediction needs a cosine loss, a stop-gradient EMA target and multi-step prediction), [DreamerV3 sizes](notes/hafner-2023-dreamerv3-rssm-sizes.md) (8,192-unit block-GRU plus 32 × 64 categorical state at 200M).
- [MARLIN](notes/cai-2023-marlin.md), [discrete facial encoding](notes/tran-2025-discrete-facial-encoding.md): unsupervised face-video latents from which emotion is linearly recoverable (over about 1-s clips).
- **No paper shows affect as trajectories in a dyadic predictive latent:** a gap the design can aim at.

### Continual learning inside sequence models, and continual-learning evaluation protocols
- **Learning inside sequence models:**
  - [Atlas](notes/behrouz-2025-atlas.md): learns from a gated window of recent steps. A matrix memory holds only O(d_k) associations, so months of episodes cannot live in fast weights.
  - [Miras](notes/behrouz-2025-miras.md): W_t = argmin ℓ̃ + (1/η)D(W, W_{t−1}) + (1/α)G(W). Removing the retention term was the largest single loss in its ablation. Anchoring G to the nightly weights would make it EWC-like.
  - [Nested Learning / HOPE](notes/behrouz-2025-nested-learning-hope.md): its test-time memory does not persist, and replay is out of scope.
  - [Test-time regression](notes/wang-shi-fox-2025-test-time-regression.md): DeltaNet = LMS, stable for 0 < β‖k‖² < 2, forgetting horizon about 1/(1−γ).
  - [LaCT](notes/zhang-2025-lact-large-chunk-ttt.md): normalised chunk updates, bounded by construction. Suits per-turn or per-session learning.
- **Evaluation protocols:**
  - [GEM metrics](notes/lopez-paz-ranzato-2017-gem-metrics.md): ACC, BWT, FWT on the score matrix R_{i,j}.
  - [Stability gap (De Lange 2023)](notes/de-lange-2023-stability-gap.md): continual evaluation with min-ACC, WC-ACC, WF and WP. Coarse evaluation hides drops at each new task.
  - [Online CL survey (Mai 2022)](notes/mai-2022-online-continual-learning-survey.md), [CLEAR](notes/lin-2021-clear-benchmark.md) (next-period score), [Continual World](notes/wolczyk-2021-continual-world.md) (forward transfer and plasticity).
- **Long-horizon memory benchmarks:** [LoCoMo](notes/maharana-2024-locomo.md), [LongMemEval](notes/wu-2025-longmemeval.md) (knowledge-update and abstention probes).
- **The protocol for "Seamless sessions in sequence"** (reader's synthesis):
  - the GEM score matrix with the frozen Seamless-pretrained model as the FWT baseline;
  - CLEAR's next-session score as the headline "lived" number;
  - De Lange's continual evaluation;
  - several session orders;
  - planted change probes.
  - **The data constraint:** Seamless has no session dates. Each person has 1–7.5 h (median 56–90 min); pairs recur up to 12 sessions. So "weeks to months" is simulated with compressed time and consolidation nights, and the reports say so.

## Literature sweep 2026-12 (parallel session; eighth decision) (indexed 2026-12-01T08:48:53Z)

- **Where:** notes/sweep-2026-12/. It holds 99 notes, seven screening files (_screening-topic-1…7.md), a README and **SYNTHESIS.md**. They were written by a parallel session; this session only reads them.
- **SYNTHESIS.md** lists 25 operations as equations, each with what it does, its sources, its goal (S rich state, L learning by living, P reading him through its own body) and its inference cost:
  - **A. Fast-memory writes (1–5):**
    1. uncertainty-weighted Kalman delta write (Voltic), separating "he has changed" from "this frame is noisy";
    2. precision as a state with inertia;
    3. exact online ridge / RLS maps (MesaNet, World-T3);
    4. a surprise-ranked exact episodic cache (HOLA);
    5. a fixed slot table for discrete modes, which persist where stable linear recurrences provably forget.
  - **B. State dynamics (6–11):**
    6. damped oscillator banks (D-LinOSS, Mamba-3 rotations);
    7. availability-gated coupling between banks (CAMOS), stable whatever streams drop out;
    8. power-law forgetting from a log-spaced leaky bank;
    9. salience-warped HiPPO memory;
    10. a level-dependent, contracting Riccati unit ("hard to cheer up when low");
    11. metastable Hopfield sequences with a closed-form dwell time.
  - **C. Online learning from one stream (12–18):** Stream-X and intentional updates; per-weight learned memory length; a Kalman filter over the weights (HiLoFi); two-clock elastic consolidation and "sleep"; sparse slot writing (11 % vs 71 % forgetting); plasticity keepers; a meta-learned start for test-time learning.
  - **D. Latents without collapse (19–20):** SIGReg in temporally centred and local forms; a configuration/motion split; the RHG sufficiency probe.
  - **E. Reading him through its own body (21–23):** one generative prior for self and partner (DyaPlex, MAGNet) with a shuffled-partner test; own dynamics first, with the partner as a modulation (UniLS, Learn2Chat); listening-time latent prediction (FLAIR) and a synchrony probe.
  - **F. Body, need and modulation (24–25):** noradrenergic gain and gated Hebbian plasticity; a need-weighted multi-timescale value bank (Masset); two routes to interoception (Grimbly).
- **Negative results it records:**
  - a homeostatic field governor never beat a matched GRU (arrabal-campos-2026);
  - a persistence baseline is hard to beat;
  - duplex models collapse over long conversations unless the first cache entry is pinned.
- **Its caveat:** no paper runs on one person's live face-and-voice stream over months.
- **Used by:** round B (candidates/is-v2-round-B/00-brief.md §3).
