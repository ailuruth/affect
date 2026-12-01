# Screening, topic 6: interoception, homeostasis, allostasis, neuromodulation and active inference as trainable models

Written 2026-12-01 for sweep-2026-12. Marks: **[read]** = read (methods at least) and a note written in this folder; **[read, no note]** = read but not worth a note; **[abs]** = judged on the arXiv abstract only; **[repo: file]** = already noted in research/. Off-topic hits of the queries (clinical neuromodulation, EEG, DBS, cell biology, wearable-health products, IoT/UAV active inference applications) are not listed.

## Method
- arXiv API, `abs:` field queries, relevance-sorted with `submittedDate:[202501010000 TO 202612312359]`, 40 results each, 3.2 s pause; plus three newest-first queries (60 results each, no date filter) to catch Oct–Nov 2026. About 420 unique records; all titles screened, ~70 abstracts read, 20 papers opened in full text (arXiv HTML; PDF via pdftotext for 2608.11506 and the Masset Nature paper).
- WebSearch/WebFetch for the two 2025 Nature dopamine papers (not on arXiv).
- Already-noted papers in the topic were not redone: Keramati-Gutkin, Yoshida-Sprekeler-Gutkin HRRL, Yoshida-Man, Sanyal, Chen embodied mortal agent, Grimbly interoceptive attention, Nomura, Tschantz, Sennesh, Fountas, Millidge (2020, reward bases), Khan-Cañamero, Laurençon, Doya, Miconi (differentiable plasticity, backpropamine), Dulberg, Hafner APD, Pattisapu, Hesp, Smith-Parr-Friston (all [repo]).

## Queries run
Relevance-sorted, 2025–2026:
- `abs:"deep active inference"`
- `abs:"active inference" AND abs:"expected free energy" AND abs:amortized`
- `abs:"active inference" AND abs:"diffusion"`
- `abs:"active inference" AND abs:"world model" AND abs:scalable`
- `abs:"active inference" AND abs:"benchmark" AND abs:"deep"`
- `abs:"expected free energy" AND abs:"reinforcement learning" AND abs:"neural"`
- `abs:"active inference" AND abs:"robot" AND abs:"learned"`
- `abs:"active inference" AND abs:"homeostasis"`
- `abs:"active inference" AND abs:"interoception"`
- `abs:"active inference" AND abs:transformer`
- `abs:neuromodulation AND abs:"deep reinforcement learning"`
- `abs:neuromodulated AND abs:network AND abs:plasticity`
- `abs:"neuromodulation" AND abs:transformer`
- `abs:"neuromodulation-inspired"`
- `abs:dopamine AND abs:"distributional reinforcement learning"`
- `abs:"multi-timescale" AND abs:"reinforcement learning" AND abs:dopamine`
- `abs:serotonin AND abs:"reinforcement learning" AND abs:model`
- `abs:"learned neuromodulator" OR abs:"learned neuromodulation"`
- `abs:"homeostatic reinforcement learning"`
- `abs:"homeostatic" AND abs:"internal state" AND abs:"reinforcement learning"`
- `abs:"interoceptive" AND abs:robot`
- `abs:"battery" AND abs:"homeostatic" AND abs:robot`
- `abs:"allostatic" AND abs:"learning"`
- `abs:"allostasis" AND abs:"reinforcement learning"`
- `abs:"physiological" AND abs:"foundation model" AND abs:"wearable"`
- `abs:"multiple discount factors" OR abs:"multi-horizon" AND abs:"value" AND abs:"dopamine"`
- `abs:"time horizon" AND abs:distributional AND abs:reward AND abs:dopamine`
- `abs:"internal state" AND abs:"world model" AND abs:"body"`
- `abs:"embodied" AND abs:"homeostatic" AND abs:"world model"`
- `abs:"self-preservation" AND abs:"reinforcement learning" AND abs:agent`
- `abs:"energy" AND abs:"survival" AND abs:"reinforcement learning" AND abs:"internal"`
- `abs:"gain modulation" AND abs:"recurrent neural network" AND abs:learned`
- `abs:"hypernetwork" AND abs:"neuromodulation"`
- `abs:"three-factor" AND abs:"learning rule" AND abs:"meta-learning"`
- `abs:"motivation" AND abs:"internal state" AND abs:"recurrent" AND abs:"reinforcement learning"`
- `abs:"drive" AND abs:"homeostasis" AND abs:"deep"`
- `abs:"interoceptive" AND abs:"predictive"`
- `abs:"precision" AND abs:"active inference" AND abs:"learned" AND abs:"neural network"`
- `abs:"free energy" AND abs:"world model" AND abs:"policy" AND abs:"latent"`
- `abs:"expected free energy" AND abs:"latent"`
- `abs:"R-AIF" OR abs:"robust active inference"`
- `abs:"active inference" AND abs:"sparse reward" AND abs:pixels`
- `abs:"homeostatic" AND abs:"needs" AND abs:"agents" AND abs:"learning"`
- `abs:"internal needs" AND abs:agent`
- `abs:"multi-objective" AND abs:"homeostatic"`
- `abs:"neuromodulat" AND abs:"reinforcement learning" AND abs:agent`
- `abs:"dopamine" AND abs:"reinforcement learning" AND abs:"neural network" AND abs:"model"`
- `abs:"reward prediction error" AND abs:"distributional" AND abs:"neurons"`
- `abs:"discount" AND abs:"heterogeneous" AND abs:"dopamine"`
- `abs:"arousal" AND abs:"neural network" AND abs:"gain" AND abs:"learning"`
- `abs:"norepinephrine" OR abs:"noradrenaline" AND abs:"neural network" AND abs:"uncertainty"`
- `abs:"acetylcholine" AND abs:"uncertainty" AND abs:"learning rate" AND abs:"network"`
- `abs:"metaplasticity" AND abs:"continual"`
- `abs:"body" AND abs:"self-model" AND abs:"robot" AND abs:"energy"`
- `abs:"energy-aware" AND abs:"robot" AND abs:"reinforcement learning" AND abs:"battery"`
- `au:Arrabal AND abs:homeostatic`; `au:Pae AND abs:perspective`; `au:Grimbly`
- `abs:"homeostatic field" AND abs:"graph Laplacian"`; `abs:"Klein-Gordon" AND abs:governor`
- `abs:"interoceptive" AND abs:"world model"`
- `abs:"body budget" OR abs:"allostatic regulation" AND abs:"agent"`
- `abs:"needs" AND abs:"LLM" AND abs:"homeostatic" AND abs:"agent"`
- `abs:"neuromodulatory" AND abs:"reinforcement learning" AND abs:"meta"`
- `abs:"exploration" AND abs:"uncertainty" AND abs:"locus coeruleus" AND abs:model`

Newest-first (sortBy=submittedDate, 60 each):
- `abs:"active inference" AND (abs:deep OR abs:neural OR abs:"world model")`
- `(abs:homeostatic OR abs:homeostasis OR abs:allostatic OR abs:interoceptive) AND (abs:agent OR abs:"reinforcement learning")`
- `(abs:neuromodulation OR abs:neuromodulatory OR abs:neuromodulated) AND (abs:learning OR abs:network)`

Web: "Nature 2025 multi-timescale reinforcement learning dopamine Masset"; "multidimensional distributional map of future reward in dopamine neurons Sousa Paton".

## Candidates and verdicts

### The six named papers (go-deeper list)
- 2610.18617 Grimbly et al., *Two Routes to Interoceptive Prioritisation* **[read]** → grimbly-2026-two-routes-interoceptive-prioritisation.md. Precision vs preference dissociated by their effects on posterior entropy, headroom and learned body model; super-additive.
- 2605.16728 Pae, *Body-Grounded Perspective Formation and Conative Attunement* **[read]** → pae-2026-body-grounded-perspective-conation.md. g-induced metric over fused intero/extero state; action-conditioned body-tendency field; conative KL. Base architecture 2604.04637 [read, §3 only, folded into the note]; 2602.02902 [abs].
- 2608.22347 Arrabal-Campos et al., *Where Cognition Lives* **[read]** + companion 2608.24319 *Can a Dynamic Internal Field Govern a Transformer's Cognition?* [read §3, §7] → arrabal-campos-2026-where-cognition-lives-homeostatic-governor.md. Homeostatic field = modulating governor, not reasoner; value must be computed, not hoped to emerge.
- 2608.27072 Liu et al., *Emotional Preferences as Goal-Priority Regulation* **[read]** → liu-2026-emotional-preferences-goal-priority.md.
- 2511.02241 Hill, *SAPIN* **[read]** → hill-2025-sapin-structural-plasticity.md (weak; flagged as such).
- 2503.16085 Htet et al., *Allostatic Control of Persistent States in SNNs* **[read]** → htet-2025-allostatic-control-persistent-states-snn.md (hand-tuned SNN; one transferable operation).

### Deep active inference, 2025–2026
- 2611.36588 Nuijten & de Vries, *Planning with EFE in Learned World Models* **[read]** → nuijten-2026-efe-planning-learned-world-models.md. Bayesian last layer → closed-form information gain; gradient planning; beats PETS/MBPO/SAC on sparse control.
- 2510.23258 Yokozawa et al., *Deep AIF with Diffusion Policy and Multiple Timescale World Model* **[read]** → yokozawa-2025-daif-diffusion-policy-mtrssm.md.
- 2512.01924 Fujii & Murata, *Deep AIF with a Temporally Hierarchical World Model* **[read]** → fujii-2025-daif-abstract-actions-temporal-hierarchy.md. VQ abstract actions + jump model, 2.37 ms vs 71.8 ms.
- 2505.19867 Taheri Yeganeh et al., *Deep AIF Agents for Delayed and Long-Horizon Environments* **[read]** → taheriyeganeh-2025-daif-delayed-long-horizon.md.
- 2611.14955 Kwon et al., *The Posterior-Prior Epistemic Gap* [abs]. Single-seed RSSM+AIF in CARLA: an obstacle probe reads AUC 0.85 on posterior states but decays to 0.71 over 15 imagined steps; ensemble disagreement does not flag it (AUC 0.52). Useful caveat for any imagination-based EFE: the epistemic term does not see what the transition model forgets.
- 2610.05692 Li, Jafari, Matta, *Benchmarking Generative Trajectory Models for Active-Inference Control* [abs]. Diffusion vs AR transformer vs CVAE vs flow matching as the generative model of GenAIF; diffusion controls best, CVAE much faster at similar short-horizon prediction. Worth reading if a generative policy prior is adopted.
- 2610.28203 Kaul et al., *JAXbounce* [abs]. Continuous Pong-like benchmark for AIF (UKF state agent vs pixel encoder agent); a benchmark, not a mechanism.
- 2601.20985 Akgül et al., *Distributional Active Inference* [abs]. Embeds AIF into distributional RL without transition modelling; abstract too formal to judge the operation.
- 2607.20152 *Active Inference as a Convex MDP* [abs]. Theory: closed-loop EFE minimisation as convex MDP.
- 2604.15679 Rangarajan & Rao, *Hierarchical AIF using Successor Representations* [abs]. SR-based abstract states/actions for planning; gridworld scale.
- 2609.07508 Moreno-Bote, *Homeostasis Reformulated Through HMM Control* [abs]. Directly maximising probability of desired observations beats the variational (free-energy) bound; optimal homeostatic policy is deterministic. Theory, small models.
- 2505.24784 Heins et al., *AXIOM* [abs]. Expanding object-centric mixture models, Bayesian, games in minutes; not interoceptive.
- 2604.09673 *Active Inference with a Self-Prior in the Mirror-Mark Task* [abs]. Mirror-mark touching emerges from a learned self-prior; self-other topic rather than this one.
- 2601.18946 *Schema-based active inference* [abs]; 2606.22813 *AIF as test-time scaling law for physical AI* [abs, position]; 2508.05619 *The Missing Reward: AIF in the era of experience* [abs, position]; 2603.20927 *AIF for physical AI agents — engineering perspective* [title]; 2611.39746 *AICON tutorial* [title]; 2512.17735, 2608.06980, 2609.23013, 2609.17384, 2510.09574 [title/abs; application or theory, no trainable deep operation].
- 2607.13612 *SIGReg objective as variational free energy (JEPA)* [abs]; topic 4 territory.

### Homeostatic / allostatic agents
- 2608.11506 Hayes, *Predictive Allostatic Organization in Recurrent and Spiking Agents Under Partial Observability* [abs + PDF skim of §1 and §3 setup; no note]. Energy-constrained foraging; analysis of what recurrent/spiking PPO-style agents' states encode (energy decodable after removing energy features; early dynamics predict success AUC 0.80). Probing study, no new operation.
- 2611.01183 *Satisfied, Not Solving: wireheading of bounded homeostatic rewards* [repo: metoyer-2026-satisfied-not-solving.md].
- 2609.13771 *Homeostatic Continual Learning* [abs; also in arxiv-sweep-2025-2026.md]. Conceptual.
- 2512.22200 *EILS* [abs; in arxiv-sweep]. Hand-named emotion signals modulating the optimiser.
- 2609.20437 *Mathematical Model of Motivated Emotional Mind* [abs]. Hand-designed need thresholds.
- 2604.24527 *Interoceptive machine framework* [abs, review].
- 2606.05411 Mikeda & Goertzel, *A Motivational Architecture for Conversational AGI* [abs]. OpenPsi drives recast as dialogue needs (affiliation, competence…); architecture proposal, no training.
- 2609.03883 Grimbly et al., *Inferring Affective Consciousness in an Artificial Agent* [abs]. Hedonic place preference from felt uncertainty about needs; same AffectWorld line, philosophical framing.
- 2508.06323 *Emergence of AIF from a chemical oscillator* [abs]; 2512.19086, 2611.27847 [title; neural-tissue homeostasis models].
- 2506.12894, 2507.04998, 2604.10760, 2608.27843, 2608.04232, 2605.07761 [repo: yoshida-man-homeostatic-coupling.md, yoshida-sprekeler-gutkin-2025-hrrl.md, sanyal-2026-prosociality-by-coupling.md, chen-2026-embodied-mortal-agent.md, grimbly-2026-interoceptive-attention.md, nomura-2026-social-reality-of-emotion.md].

### Neuromodulated networks and dopamine-like signals
- 2608.04358 Razavi Rohani et al., *NeuMoSync* **[read]** → razavirohani-2026-neumosync-neuromodulatory-control.md.
- 2507.14056 Rodriguez-Garcia et al., *Dynamic gain neuromodulation attenuates stability gaps* **[read]** → rodriguezgarcia-2025-noradrenergic-gain-modulated-sgd.md.
- 2610.40757 Levine, van Dijk, Kay, *AutoHebb* **[read]** → levine-2026-autohebb-autonomous-hebbian.md.
- Masset et al. 2025 Nature, *Multi-timescale RL in the brain* **[read]** (+ Sousa et al. 2025 Nature, time-magnitude RL, read in words only) → masset-2025-multi-timescale-rl-dopamine.md.
- 2501.06762 Mei et al., *Lessons from multi-neuromodulatory dynamics* [abs, review]. Same group as 2507.14056.
- 2510.21908 Chaudhary, *Hebbian and gradient-based plasticity in transformers* [abs]. Neuromodulated Hebbian fast weights in a decoder-only transformer; learned modulation is "sharply gated around salient events". Small tasks; closest to backpropamine-in-transformer.
- 2512.09366 Maoutsa, *Meta-learning three-factor plasticity rules* [abs]. Tangent-propagation through learning to discover local rules for delayed reward.
- 2603.08949 *Diffusion of Neuromodulators for Temporal Credit Assignment* [abs]. Error signal diffuses spatially (volume transmission) in sparse spiking RNNs; e-prop baseline.
- 2512.06966 *Neuro-Vesicles* [abs]. Mobile discrete "vesicles" that dock and modulate; framework paper, results unclear from abstract.
- 2512.13859 *Neuromodulation-inspired gated associative memory* [abs]. Activity-dependent gates push Hopfield retrieval far past capacity; theory/simulation.
- 2505.22994 Benjamin et al. (Zador lab), *Walking the Weight Manifold* [abs]. Weights as a smooth function of context variables on a learned manifold of chosen topology; neuromodulation as conditioning. Potentially relevant to mood-conditioned weights; not read.
- 2603.12378 *NeuroLoRA* [abs]; 2602.11726 *Dopamine: Brain Modes, Not Brains* [abs] (per-neuron learned thresholds and gains as PEFT, MNIST proof of concept).
- 2604.01576 Manir & Oates, *Care-Conditioned Neuromodulation for supportive dialogue agents* [abs]. A learned scalar from user state conditions generation and reranking against dependency/coercion; relevant to the companion's ethics but "neuromodulation" is a conditioning label.
- 2610.41265 *Input-dependent neuromodulation on mixed-signal neuromorphic hardware* [abs]. Off-chip modulator sets population gains within trial.
- 2608.14634 *Metaplasticity as adaptive gradient preconditioning* [abs]; 2601.21367 *Hebbian learning with global direction* [abs]; 2510.22178 *Dopamine-driven synaptic credit assignment* [abs]; 2609.20083 *Neurotransmitters as a missing dimension* [abs, position]; 2604.08312, 2605.14388 [title; CPG/rhythm RNNs].
- 2604.13517 *Representation over Routing: Diagnosing Temporal Routing Pathologies in Multi-Timescale PPO* [title]. Title suggests that routing between discount heads is the weak point of multi-γ agents; worth reading before building a multi-γ value bank.

### Physiological-signal foundation models (as interoceptive encoders)
- 2609.16804 SOTER (generative wearable physiology FM), 2603.16878 EDA foundation model, 2606.07365 PPG FM, 2511.01747 AnyPPG, 2609.06849 SleepFM-2, 2605.09173 WavesFM, 2510.25785 HiMAE [abs/title]. None provides an operation usable for the agent's own internal state, and the project has no wearable channel on the partner (camera + mic only). Skipped. (Camera-based rPPG of the partner would be the only route; not in scope here.)

## What I did not find
- No 2025–2026 paper trains a deep world model whose latent includes a *learned* interoceptive body (battery, temperature) and plans allostatically end-to-end on a real robot; the robot deep-AIF papers use goal images as preferences, and the homeostatic agents remain tabular or gridworld PPO.
- No "R-AIF" 2025–2026 follow-up surfaced in the queries (the original R-AIF is 2024 and outside the date window).
