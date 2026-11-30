# arXiv sweep 2025–2026: emergent affect, homeostatic/interoceptive agents, dyadic faces, partner models, coupling to frozen LLMs, self-other

Screening note, written 2026-11-30. It is a record of what was screened, not a reading. Every line below marked **[abs]** was judged on its title and arXiv abstract only, and **[title]** on its title only. Nothing marked [abs] or [title] is cited anywhere as having been read. **[read]** marks papers read in full, each with its own note in this folder. **[repo]** marks papers whose arXiv id already appears in a note elsewhere in research/ (a grep of research/ for the id). I did not re-read those; the existing note is named.

## Method
- **Source.** The arXiv API (export.arxiv.org/api/query), fields `abs:` with AND/OR. Most queries were filtered to `submittedDate:[202501010000 TO 202612312359]`, sorted by relevance, 40 results per query, with a 3.5-s pause between requests. Three further queries were sorted newest-first with no date filter (40 each), to catch October–November 2026 submissions.
- **Volume.** 128 relevance queries returned **548 unique records**, and the three newest-first queries about 120 more (partly overlapping). All titles were screened. About 180 abstracts were read, for anything not obviously off-topic. Nine papers were read in full.
- **Relevance.** Many abs-field queries matched on generic words such as "drive", "need" or "affect". Those off-topic hits (e.g. cardiovascular allostasis, OFDM receivers, tumour growth) are not listed.
- **Full-reading choices.** Papers were read in full that introduce a *mechanism* bearing on the project's open items (constraints.md §4) and are **not already noted in the repo**. Several of the most relevant 2025–2026 papers were already in research/ from earlier rounds: Yoshida & Man homeostatic coupling, Sanyal prosociality by coupling, Chen & Chen's embodied mortal agent, Anthropic's emotion concepts, Nomura social allostasis, Zhang co-constructed emotion, Grimbly interoceptive attention, Subaharan explicit state dynamics. The ones read here are the new ones.

## Read in full this round (notes in this folder)
- Chen et al. 2026, *EvolvingAvatar*, arXiv:2609.35616. Test-time-trained fast weights adapt a dyadic 3D head generator within each Seamless conversation; the inner loop is written by his face. → chen-2026-evolvingavatar-ttt-dyadic-head.md
- Tsubamoto & Horii 2026, parent–infant co-regulation by MHNG, arXiv:2605.07524. One agent tracks the other's body state top-down through its own action model before it has learned the cues. → tsubamoto-horii-2026-parent-infant-mhng-co-regulation.md
- Mon-Williams et al. 2025, *Partner modelling emerges in recurrent agents*, arXiv:2505.17323. Partner models emerge in a GRU only when the agent can influence the partner; "blind" agents manage it from their own outcomes alone. → mon-williams-2025-partner-modelling-emerges.md
- Chen et al. 2026, proprioceptive–visual self-other distinction, arXiv:2606.13222. Label-free contrastive MIL over "what co-varies with me now". → chen-2026-proprioceptive-visual-self-other.md
- Glover 2026, somatic-marker echo re-injection, arXiv:2605.08611. SAE emotion vectors re-injected on context match; a white-box model; the text label beats the echo. → glover-2026-somatic-marker-echo-reinjection.md
- Hilpert et al. 2026, Goal-Directed Theory of affect implementation, arXiv:2609.06654. Hand-specified affect = discrepancy + option value. → hilpert-2026-goal-directed-theory-affect.md
- Shah & Pashea 2026, partner-local affective precision, arXiv:2609.24876. Per-partner confidence from response surprisal sets the policy gain; a stale-confidence lag. → shah-pashea-2026-partner-local-affective-precision.md
- ThinkFlow 2026, arXiv:2609.17010. Latent per-user memory refined in life by predicting the user's next utterance given its own reply; white-box. → thinkflow-2026-latent-user-memory-next-utterance.md
- Zhang, Wang & Song 2026, *IFRGA*, arXiv:2609.34419. An LLM "inner thought flow" plus lexicon VAD as the listener's state for a facial-reaction DiT. → zhang-wang-song-2026-ifrga-intentional-facial-reaction-agent.md

## Screened and judged relevant enough to mention

### Homeostatic, interoceptive and allostatic agents
- *Homeostatic Coupling for Prosocial Behavior* (2506.12894) [repo: yoshida-man-homeostatic-coupling.md]. Prosociality only when the partner's drive enters one's own; the partner's display is decoded by inverting one's own emotion-generation function.
- *Prosociality by Coupling, Not Mere Observation* (2604.10760) [repo: sanyal-2026-prosociality-by-coupling.md]. Partner-state access is inert unless routed into self-regulation; lesion controls.
- *Linking Homeostasis to Reinforcement Learning (HRRL perspective)* (2507.04998) [repo: yoshida-sprekeler-gutkin-2025-hrrl.md].
- *Synthetic Linguistic Agency: an Embodied Mortal Agent* (2608.27843) [repo: chen-2026-embodied-mortal-agent.md]. HRRL agent learns which speech acts make a partner protect it, adapting to particular partners.
- *Interoceptive Attention as Dynamic Homeostatic Prioritization* (2608.04232) [repo: grimbly-2026-interoceptive-attention.md].
- *Two Routes to Interoceptive Prioritisation* (2610.18617) [abs]. Same AffectWorld line: likelihood-precision vs preference reweighting change what body model is learned.
- *The Conditions of Physical Embodiment Enable Generalization and Care* (2510.07117) [abs]. Position paper: being-towards-death plus empowerment of others as a path to care; no experiments in the abstract.
- *Emotion-Inspired Learning Signals (EILS)* (2512.22200) [abs]. Named curiosity/stress/confidence signals modulating the optimiser; label-named, hand-designed.
- *Homeostatic Continual Learning* (2609.13771) [abs]. Intent-outcome outliers drive feature learning; conceptual.
- *Body-Grounded Perspective Formation and Conative Attunement* (2605.16728) [abs]. Interoceptive viability signal, Fisher metric over fused states, gridworld.
- *Interoceptive machine framework* (2604.24527) [abs]. Review: homeostatic, allostatic and enactive principles.
- *A Mathematical Model of Motivated Emotional Mind* (2609.20437) [abs]. Formal cognitive architecture with need thresholds and "semblions"; hand-designed.
- *Where Cognition Lives* (2608.22347) [abs]. Minimal architecture with a homeostatic control field; audits which functions emerge and which must be computed; has a frozen-LLM actuator section.
- *Structural Plasticity as Active Inference (SAPIN)* (2511.02241) [abs].
- *Allostatic Control of Persistent States in SNNs* (2503.16085) [abs].
- *Semantic Lenia: homeostatic solitons in LLM semantic space* (2608.11657) [abs]. Closed-loop LLM inference with homeostatic feedback; ALife framing.
- *Emotions as intrinsic colored noise in biological systems* (2609.25970) [title].
- *Sense-Making phase transition framework for Affect* (2610.18115) [abs]. Affect as minima of a sense-making potential (position = valence, depth = arousal); theory.

### Social allostasis, co-regulation, constructed emotion (CPC / active inference)
- *Emergence of Social Reality of Emotion through a Social Allostasis Model* (2605.07761) [repo: nomura-2026-social-reality-of-emotion.md].
- *Emergent Communication for Co-constructed Emotion (CPC)* (2605.09522) [repo: notes/zhang-2026-co-constructed-emotion-cpc.md].
- *Dynamic Representational Synchrony through CPC: Parent–Infant Co-Regulation* (2605.07524) **[read]**.
- *Geometric Hyperscanning of Affect under Active Inference* (2506.08599) [abs]. Valence from self-model prediction error weighted by self-relevance; Forman-Ricci curvature of inter-brain networks as a proxy; theory.
- *[Social] Allostasis: Or, How I Learned To Stop Worrying and Love The Noise* (2508.12791) [title].
- *Attachment: a predictive coding approach* (2505.05476) [abs]. Conceptual (DMM + EPIC).
- *Partner-Specific Affective Precision in Social Active Inference* (2609.24876) **[read]**.
- *Emotion in an active inference model of human driving* (2608.07480) [title].
- *Theory of Mind Using Active Inference for Multi-Agent Cooperation* (2508.00401) [abs].

### Artificial emotion architectures and theories
- *A Computational Implementation of a Goal-Directed Theory of Affect* (2609.06654) **[read]**.
- *Emotional Preferences as Goal-Priority Regulation* (2608.27072) [abs]. An outer RL preference generator over an inner MORL controller; "emotional preference" as learned state-dependent goal weights. Closest abstract to emergent function, but the weights are on named objectives.
- *Artificial Emotion: A Survey of Theories and Debates* (2508.10286) [title].
- *EmoACT: embedding emotions via Affect Control Theory* (2504.12125) [title].
- *Synthetic emotions and consciousness: architectural boundaries* (2505.01462) [title].
- *Self-Emergence Agent Architecture: Behavior-Inertia HMM, Reflexive Metacognition, Social-Contrastive Self-Modeling* (2609.17331) [abs]. HMM inertia updated by reflection; an LM-free prototype shows symmetry breaking into stable personalities.
- *Marti-5: a model of "self in the world"* (2512.10985) [abs].
- *Caring Without Feeling: Affective Dynamics as the Control Layer* (2606.18259) [abs]. Review: affect as a coordination layer in human–agent collaboration.

### Affect inside LLMs (representations; mostly white-box)
- *Emotion Concepts and their Function in a Large Language Model* (Claude Sonnet 4.5) (2604.07729) [repo: anthropic-emotion-concepts.md].
- *Do Large Language Models Have Emotions?* (2606.14742) [repo: goldenberg-gross-llm-emotions.md]; *Do bots feel bad?* (2610.36962) [repo: williams-functional-valence.md].
- *Functional Emotions or Situational Contexts?* (2604.13466) [title].
- Replications and extensions of emotion geometry: *Replicating the Geometry…* (2609.22208) [abs]; *…Across Scale, Depth, and Instruction Tuning* (2610.35411) [abs]; *Where Do Models Find Happiness?* (2606.26987) [abs]; *Valence-Arousal Subspace in LLMs* (2604.03147) [abs]; *Shared Emotion Geometry Across Small LMs* (2604.11050) [title]; *Do Language Models Feel the Sentiment?* (2611.13744) [abs]. All white-box and label-seeded.
- *Somatic Marker Analogues via Emotion Vector Re-Injection* (2605.08611) **[read]**.
- *Emotion Circuits Discovery and Control* (2510.11328) [abs]; *Decoding Emotion in the Deep* (2510.04064) [abs]; *Emergence of Hierarchical Emotion Organization in LLMs* (2507.10599) [abs]; *Why Are Some Emotions Harder for LLMs? (SAE)* (2604.25866) [abs].
- *The Assistant Axis* (2601.10387) [abs]. The leading component of persona space is an "Assistant" direction; stabilising it limits drift (white-box).
- *Can Activation Steering Substitute for Prompt-Based Affective Priming in LLM Digital Twins?* (2611.22738) [abs]. Directly compares the text route with the activation route for inducing affect.
- *Under Pressure: Emotional Framing Induces Behavioral Shifts and Internal Geometry* (2605.20202) [abs]; *On Emotion-Sensitive Decision Making of SLM Agents* (2604.06562) [abs]; *Emotion2Skill* (2608.09248) [abs]; *Empathy Is Steerable but Multi-Axial* (2609.15654) [abs]; *Steering Follows Geometry, Not Labels: Emotion Directions in a Full-Duplex Speech Model* (2610.08887) [abs].

### Affective-state persistence in LLM agents (text or explicit state)
- *Controlling Long-Horizon Behavior in LM Agents with Explicit State Dynamics* (2601.16087) [repo: subaharan-explicit-state-dynamics.md]. External VAD with first- and second-order dynamics injected into prompts.
- *Toward Natural and Companionable Virtual Agents via Cross-Temporal Emotional Modeling (CTEM, Auri)* (2605.15812) [abs]. Closed loop of behaviour history → emotional state → behaviour; 21-day in-the-wild study; prompted.
- *Emotion-Attended Stateful Memory (EASM)* (2605.14833) [abs].
- *ThinkFlow* (2609.17010) **[read]**.
- *LLM-as-RNN* (2601.13352) [abs]. A frozen LLM made recurrent by a natural-language state rewritten each step from feedback: the text-state baseline.
- *Trained Persistent Memory for Frozen Encoder–Decoder LLMs* (2603.16413) [abs]. Continuous latent memory with small adapters on frozen Flan-T5; pilot.
- *Learning Evolving Latent Strategies for Multi-Agent Language Systems without Fine-Tuning* (2512.20629) [abs].
- *Selective, Risk-Controlled Emotion Forecasting in Conversation: a Persistence Barrier* (2611.05896) [abs]. On dyadic VAD trajectories, repeating one's own previous state is a baseline no frozen-encoder correction beats. Relevant to K11 inertia.
- *Self-Emergence Agent Architecture* (2609.17331) [abs] (above). *SPASM* (2604.09212) [title]; *Persona drift CORE* (2609.12373) [abs]; *Heterogeneous Temporal Memory Governance* (2605.14802) [title]; *Nautilus Compass: black-box persona drift detection* (2605.09863) [title].
- Simulation papers with prompted emotions: *Sentipolis* (2601.18027) [title]; *How Affect Propagates among LLM Agents* (2607.25140) [abs]; *Event-Conditioned Emotional Expression in LLM Agents* (2611.31851) [abs]; *Emergent Relational Order in LLM Agent Societies* (2606.23764) [abs].

### Dyadic and interactive face / listener models
- *EvolvingAvatar* (2609.35616) **[read]**.
- *IFRGA, Intentional Facial Reaction Generation Agent* (2609.34419) **[read]**.
- *Listen Before You Speak: ReACT-TTS* (2609.21683) [repo: critique-face-led-speech-novelty.md]. A 1-s pre-response listener face plans the next utterance's prosody.
- *REACT 2025 / REACT 2026 challenges* (2505.17223, 2606.07935) [repo: song-2025…, song-2026…]; *DiffListener* (2502.06822) [repo: jung-2025-difflistener.md]; *VividListener* (2504.21718) [repo].
- *Learn2Chat: dyadic motion as interaction modulation over monologic priors* (2607.10313) [abs]. Factorises own speech-driven motion from partner-induced modulation; relevant to K1's Δy = y − y^Σ.
- *ECHO: deterministic articulation + stochastic reaction* (2609.05506) [abs]; *STEER: steerable dyadic head avatars* (2607.23840) [abs]; *GDPO-Listener* (2603.25020) [abs]; *OmniResponse* (2505.21724) [abs]; *GLARE* (2609.40317) [abs]; *ResDiffFRG* (2609.33749) [abs]; *Facial expression generation aligned with human preference* (2603.07093) [abs]; *MindFlow* (2606.27779) [abs]; *ReactDiff* (2505.14151) [title]; *Latent Behavior Diffusion for Sequential Reaction Generation* (2505.07901) [title]; *Efficient Listener* (2504.20685) [title]; *DiTaiListener* (2504.04010) [title]; *Sparse facial motion structure for listening* (2504.05748) [title]; *TAVID* (2512.20296) [title]; *Learning personalised human internal cognition from expressive behaviours* (2508.00205) [abs].
- Dyadic body and full-duplex: *DyaDiT* (2602.23165) [title]; *Diffusion Forcing for Multi-Agent Interaction* (2512.17900) [abs]; *Embodied Interaction Policy (full-duplex HRI)* (2611.27327) [abs]; *AVTR-1* (2609.22913) [repo: avtr-1.md]; *PolySLGen* (2604.08125) [title]; *Conversation Is a Two-Body Problem* (2610.08125) [title]; *Body and face motion survey* (2512.09005) [repo].

### Partner modelling and theory of mind from few interactions
- *Partner Modelling Emerges in Recurrent Agents* (2505.17323) **[read]**.
- *Dreaming Of Others: latent teammate modelling in Dreamer-style world models* (2605.31361) [abs]. A factorised RSSM with teammate latents; proposal with benchmarks outlined.
- *ToM2Vec: continuous ToM tokens* (2610.29934) [abs]. Latent ToM tokens supervised by the partner's actual thoughts; text reasoning does worse than latent reasoning.
- *Theory of Mind Guided Strategy Adaptation for Zero-Shot Coordination* (2602.12458) [abs]; *Adaptive ToM for LLM Multi-Agent Coordination* (2603.16264) [abs]; *DPMT* (2507.14088) [abs]; *MetaMind* (2603.00808) [abs]; *Mental-Models for Multi-Agent Systems* (2610.12453) [abs]; *Observe, Share, or Predict?* (2610.16895) [abs]; *Hypothesis-driven ToM (thought-tracing, SMC-inspired)* (2502.11881) [abs]; *One Model, Two Minds* (2509.08705) [abs]; *Mind2Dialogue: simulated user mental states as privileged supervision* (2609.15972) [abs]; *Mind Modeling for personalization* (2605.10306) [abs]; *UserHarness* (2605.27721) [abs].
- Personalisation from little data: *ProTTT: test-time training of semantic user memory* (2609.32564) [abs]; *TTT for personalized reward modeling* (2609.35109) [abs]; *Latent inter-user difference modeling* (2507.20849) [abs]; *MoF: black-box LLM personalization* (2610.08330) [abs].

### Coupling a continuous state to a frozen or black-box LLM (beyond prompting and reranking)
- *Logits are All We Need to Adapt Closed Models* (2502.06806) [abs]. Argues for token reweighting if logits were exposed; Claude gives none (K9).
- *Latent Recurrent Thoughts with frozen LLMs* (2609.01117) [abs] (white-box).
- *Listening to the Echo: RAPO, user-reaction-aware policy optimisation* (2603.15434) [abs]. Simulated user reactions as dense verbal and scalar feedback; fine-tunes the policy.
- Nothing found that couples a continuous state to a **black-box, logit-free** LLM by a mechanism other than context composition or draft selection. The MHNG acceptance rule (2605.07524) is the only new framing; it is an independence-sampler form of selection.

### Self-other distinction and "own body" perception
- *Proprioceptive–visual correspondence enables self-other distinction in humanoid robots* (2606.13222) **[read]**.
- *Mirror, Mirror on the Wall: Can VLM Agents Tell Who They Are?* (2605.08816) [abs]; *Embodied AI Fails the Mirror Test* (2611.33010) [abs]. VLM agents and robot policies fail mirror-style self-recognition.
- *Embodied Representation Alignment with Mirror Neurons* (2509.21136) [abs]. Aligns representations of observed and executed actions.
- *Body schema learning*: PIMBS (2506.20343) [title]; diffusion body schema (2608.01029) [title]; Body Schema Policy (2611.22713) [title].
- *Infant simulator with an embodied caregiver (MIMo)* (2610.05997) [abs]. Origin-aware touch logging separates self-, caregiver- and environment-caused contact.

## Search queries used
Each was combined with `AND submittedDate:[202501010000 TO 202612312359]`, sortBy=relevance, max_results=40:
- `abs:emotion AND abs:emergent AND abs:agent`
- `abs:emotion AND abs:emerge AND abs:"reinforcement learning"`
- `abs:homeostatic AND abs:"reinforcement learning"`
- `abs:homeostasis AND abs:agent AND abs:learning`
- `abs:interoceptive AND abs:agent`
- `abs:interoception AND abs:"world model"`
- `abs:homeostatic AND abs:"world model"`
- `abs:"artificial emotion"`
- `abs:"emotion model" AND abs:appraisal AND abs:agent`
- `abs:"computational model" AND abs:emotion AND abs:"active inference"`
- `abs:"affective state" AND abs:"LLM agent"`
- `abs:emotional AND abs:persistent AND abs:"language model" AND abs:state`
- `abs:mood AND abs:"language model" AND abs:dynamics`
- `abs:"listening head"`
- `abs:listener AND abs:facial AND abs:dyadic`
- `abs:dyadic AND abs:"motion generation"`
- `abs:"theory of mind" AND abs:"few interactions"`
- `abs:"partner modeling" OR abs:"partner modelling"`
- `abs:"frozen" AND abs:"black-box" AND abs:LLM AND abs:steering`
- `abs:"self-other" AND abs:agent`
- `abs:"self-other distinction"`
- `abs:"body schema" AND abs:robot AND abs:learning`
- `abs:"functional emotions" OR abs:"emotion circuits" AND abs:LLM`
- `abs:"emotion" AND abs:"sparse autoencoder"`
- `abs:allostasis AND abs:agent`
- `abs:allostatic AND abs:model`
- `abs:"drive reduction" OR abs:"homeostatic reinforcement"`
- `abs:"internal state" AND abs:"language model" AND abs:recurrent AND abs:frozen`
- `abs:"continuous latent" AND abs:"frozen LLM"`
- `abs:"frozen language model" AND abs:"state" AND abs:"memory" AND abs:controller`
- `abs:"black-box" AND abs:"language model" AND abs:"personalization" AND abs:steering`
- `abs:"black-box LLM" AND abs:adapter`
- `abs:"activation steering" AND abs:emotion`
- `abs:"emotion vector" OR abs:"emotion vectors"`
- `abs:"user modeling" AND abs:"few-shot" AND abs:LLM AND abs:personalization`
- `abs:"theory of mind" AND abs:"meta-learning"`
- `abs:"theory of mind" AND abs:"inverse planning" AND abs:2025`
- `abs:"theory of mind" AND abs:simulation AND abs:"own"`
- `abs:"self-model" AND abs:"other" AND abs:agent AND abs:predictive`
- `abs:"mirror" AND abs:"self-recognition" AND abs:robot`
- `abs:empathy AND abs:"reinforcement learning" AND abs:"self-other"`
- `abs:empathy AND abs:homeostasis`
- `abs:"facial reaction generation"`
- `abs:"interactive avatar" AND abs:"internal state"`
- `abs:"embodied conversational agent" AND abs:emotion AND abs:LLM`
- `abs:"talking head" AND abs:emotion AND abs:LLM AND abs:dialogue`
- `abs:"emotional dynamics" AND abs:"agent" AND abs:"memory"`
- `abs:"appraisal" AND abs:"large language model" AND abs:agent`
- `abs:"core affect" AND abs:model`
- `abs:valence AND abs:emerge AND abs:"world model"`
- `abs:"intrinsic motivation" AND abs:affect`
- `abs:"active inference" AND abs:emotion`
- `abs:"free energy" AND abs:affect AND abs:agent`
- `abs:"predictive processing" AND abs:emotion AND abs:robot`
- `abs:"emotional memory" AND abs:"LLM"`
- `abs:"companion" AND abs:"long-term" AND abs:"emotional" AND abs:memory`
- `abs:"persona drift" OR abs:"personality drift"`
- `abs:"emotional inertia" OR abs:"affective inertia"`
- `abs:"neuromodulation" AND abs:agent AND abs:emotion`
- `abs:"synthetic emotion" OR abs:"machine emotion"`
- `abs:"co-regulation" AND abs:model AND abs:agent`
- `abs:"social homeostasis" OR abs:"social allostasis"`
- `abs:"interpersonal synchrony" AND abs:model AND abs:agent`
- `abs:"personalized" AND abs:"facial reaction"`
- `abs:"user embedding" AND abs:"LLM" AND abs:"soft prompt" AND abs:personalization`
- `abs:"test-time training" AND abs:personalization AND abs:user`
- `abs:"zero-shot coordination" AND abs:human AND abs:"few"`
- `abs:"ad hoc teamwork" AND abs:"theory of mind"`
- `abs:"theory of mind" AND abs:"latent" AND abs:"few-shot"`
- `abs:"Bayesian theory of mind" AND abs:LLM`
- `abs:"world model" AND abs:emotion AND abs:agent`
- `abs:"reward prediction error" AND abs:emotion AND abs:agent`
- `abs:valence AND abs:"reinforcement learning" AND abs:agent AND abs:emotion`
- `abs:"embodied" AND abs:"emotion" AND abs:"robot" AND abs:"learning" AND abs:"internal"`
- `abs:"affective" AND abs:"robot" AND abs:"homeostatic"`
- `abs:"artificial life" AND abs:emotion`
- `abs:"motivational" AND abs:"drives" AND abs:agent AND abs:LLM`
- `abs:"needs" AND abs:"LLM agent" AND abs:homeostatic`
- `abs:"hidden state" AND abs:"emotion" AND abs:"dialogue" AND abs:"recurrent"`
- `abs:"emotion" AND abs:"latent state" AND abs:"dialogue agent"`
- `abs:"proprioceptive" AND abs:"self" AND abs:"other" AND abs:robot`
- `abs:"sense of agency" AND abs:robot`
- `abs:"mirror neuron" AND abs:model`
- `abs:"simulation theory" AND abs:empathy`
- `abs:"empathy" AND abs:"own body" OR abs:"self-model" AND abs:empathy`
- `abs:"affective" AND abs:"embodied" AND abs:"LLM" AND abs:"body"`
- `abs:"backchannel" AND abs:"prediction" AND abs:"face"`
- `abs:"interactive" AND abs:"listener" AND abs:"personalized" AND abs:"few-shot"`
- `abs:"LLM" AND abs:"steering" AND abs:"without access" AND abs:weights`
- `abs:"plug-and-play" AND abs:"black-box" AND abs:"LLM" AND abs:control`
- `abs:"emotion" AND abs:"emergent" AND abs:"representation" AND abs:"self-supervised"`
- `abs:"constructed emotion" OR abs:"theory of constructed emotion"`
- `abs:"emotion" AND abs:"predictive coding" AND abs:"model"`
- `abs:"interoceptive inference"`
- `abs:"feelings" AND abs:"agent" AND abs:"homeostasis" AND abs:"artificial"`
- `abs:empathy AND abs:emerge AND abs:"reinforcement learning"`
- `abs:prosocial AND abs:homeostatic`
- `abs:"self-other overlap"`
- `abs:"homeostatic" AND abs:"LLM"`
- `abs:"homeostasis" AND abs:"language model"`
- `abs:"internal drives" AND abs:"language model"`
- `abs:"stateful" AND abs:"emotion" AND abs:"agent" AND abs:"dynamics"`
- `abs:"emotional state" AND abs:"dynamical system" AND abs:LLM`
- `abs:"emotion" AND abs:"best-of-n" OR abs:"rejection sampling" AND abs:persona`
- `abs:"memory" AND abs:"frozen LLM" AND abs:"recurrent"`
- `abs:"user simulator" AND abs:emotion AND abs:"internal state"`
- `abs:"relationship" AND abs:"long-term" AND abs:"agent" AND abs:"one user"`
- `abs:"emergent" AND abs:"affect" AND abs:"neural network"`
- `abs:"artificial agents" AND abs:"feel" AND abs:"body"`
- `abs:"needs-based" OR abs:"need-based" AND abs:agent AND abs:LLM`
- `abs:"conversational" AND abs:"facial" AND abs:"agent" AND abs:"real-time" AND abs:"emotion" AND abs:"LLM"`
- `abs:"face" AND abs:"voice" AND abs:"embodied agent" AND abs:"emotion" AND abs:"internal"`
- `abs:"fast weights" AND abs:conversation`
- `abs:"test-time training" AND abs:dyadic`
- `abs:"test-time training" AND abs:avatar`
- `abs:"few-shot" AND abs:"human partner" AND abs:adaptation`
- `abs:"rapid adaptation" AND abs:"novel partners"`
- `abs:"theory of mind" AND abs:"emerges" AND abs:"reinforcement learning"`
- `abs:"black-box" AND abs:"LLM" AND abs:"value model" AND abs:"guided decoding"`
- `abs:"weak-to-strong" AND abs:"black-box" AND abs:steering`
- `abs:"proxy-tuning" OR abs:"proxy tuning"`
- `abs:"emotion" AND abs:"latent" AND abs:"self-supervised" AND abs:"dyadic"`
- `abs:"reaction" AND abs:"listener" AND abs:"latent state" AND abs:"memory"`
- `abs:"intrinsic" AND abs:"social" AND abs:"homeostatic" AND abs:"agent"`
- `abs:"attachment" AND abs:"computational model" AND abs:agent`
- `abs:"caregiver" AND abs:"infant" AND abs:"model" AND abs:"interoceptive"`
- `abs:"contingency" AND abs:"self" AND abs:"other" AND abs:"infant" AND abs:model`
- `abs:"privileged information" AND abs:"partner"`

Newest-first queries (sortBy=submittedDate, descending, no date filter, max_results=40):
- `abs:emotion AND (abs:agent OR abs:robot OR abs:avatar) AND (abs:internal OR abs:homeostatic OR abs:interoceptive OR abs:body)`
- `abs:dyadic AND (abs:face OR abs:facial OR abs:listener)`
- `(abs:"theory of mind" OR abs:"partner model") AND (abs:adaptation OR abs:few)`

Abstracts for one-line judgements were fetched by `id_list`. Full texts were read from arxiv.org/html/<id>.
