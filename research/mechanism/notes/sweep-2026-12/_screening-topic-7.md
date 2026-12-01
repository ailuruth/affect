# Screening, topic 7: differentiable operations from physics, mathematics, chemistry and biology turned into network layers (2025–2026)

Sweep: sweep-2026-12. Date: 2026-12-01. Source: arXiv API (abs:/ti: queries restricted to submittedDate 2025-01-01..2026-12-31, relevance sort unless noted), full texts via arxiv.org/html.
Skipped by brief (already in repo): Neural ODE/CDE/RDE, HNN, port-Hamiltonian NN, AKOrN, Noether nets, sheaf diffusion, signatures, slot attention, NCA, equilibrium propagation, Koopman, functional maps, flow matching, Clifford/EGNN, tropical geometry, LipSDP/sandwich, contracting RENs, rotating features, complex AE, liquid/CfC, Lenia. Repo already also has gu-2020-2021-hippo-s4.md, chang-2019-antisymmetricrnn.md, koutnik-2014-clockwork-rnn.md, revay-* (REN), martinelli-2023-noderen. None of the papers below was in the repo (checked by arXiv id and author grep).

## Queries run
1. abs:"oscillatory state space"
2. abs:LinOSS
3. abs:oscillator AND abs:"state space model"
4. abs:"harmonic oscillator" AND abs:"recurrent"
5. abs:Kuramoto AND abs:neurons
6. abs:"coupled oscillators" AND abs:"neural network" AND abs:sequence
7. abs:"oscillatory" AND abs:"recurrent neural network" AND abs:"long-range"
8. abs:"Hamiltonian" AND abs:"state space model"
9. abs:"symplectic" AND abs:"sequence model"
10. ti:"Kuramoto" AND (abs:attention OR abs:transformer OR abs:"neural network")
11. abs:"reaction-diffusion" AND abs:"neural network" AND abs:layer
12. abs:"chemical reaction network" AND abs:"neural"
13. abs:"mass-action" AND abs:"learning"
14. abs:"Lotka-Volterra" AND abs:"neural network" AND abs:"recurrent"
15. abs:"fractional" AND abs:"state space model"
16. abs:"fractional-order" AND abs:"recurrent" AND abs:memory
17. abs:"thermodynamic computing" OR abs:"thermodynamic neural network"
18. abs:"Langevin" AND abs:"recurrent" AND abs:layer AND abs:sequence
19. abs:HiPPO AND (abs:basis OR abs:projection) AND abs:memory
20. abs:"power-law" AND abs:"memory" AND abs:"recurrent" AND abs:"long-range"
21. abs:"multiple timescales" AND abs:"state space" AND abs:"neuron"
22. abs:"dendritic" AND abs:"neural network" AND (abs:layer OR abs:neuron model) AND abs:learning
23. abs:"spiking" AND abs:"state space" AND abs:"long sequence"
24. abs:"resonate-and-fire"
25. abs:"hyperbolic" AND abs:"recurrent" AND abs:"state space"
26. abs:"Lorentz" AND abs:"neural network" AND abs:"hyperbolic" AND abs:"layer"
27. abs:"persistent homology" AND abs:"differentiable" AND abs:layer
28. abs:"Sinkhorn" AND (abs:attention OR abs:layer) AND abs:"doubly stochastic"
29. abs:"gene regulatory network" AND abs:"recurrent neural network" AND abs:"differentiable" (0 hits) and abs:"gene regulatory" AND abs:"neural network" AND abs:"architecture"
30. abs:"muscle" AND abs:"differentiable" AND abs:"facial" (0 hits) and abs:"facial muscle" AND abs:"differentiable" (0 hits)
31. abs:"neuromodulation" AND abs:"dynamical system" AND abs:"neural network" AND abs:layer; abs:"neuromodulation" AND abs:"recurrent neural network" AND abs:"gain"
32. abs:"Hopf" AND abs:"oscillator" AND abs:"neural network" AND abs:"learn"; abs:"Stuart-Landau" AND abs:"neural"
33. abs:"oscillatory neurons" AND abs:"learning"
34. abs:"oscillatory" AND abs:"state-space" (sorted by submission date, newest first)
35. abs:"selective" AND abs:"oscillator" AND abs:"sequence"; abs:"energy-conserving" AND abs:"recurrent"; abs:"port-Hamiltonian" AND abs:"sequence"
36. abs:"traveling waves" AND abs:"recurrent neural network" AND abs:memory; abs:"wave equation" AND abs:"sequence model"; abs:"limit cycle" AND abs:"recurrent" AND abs:"state space model"
37. abs:"quantum-inspired" AND abs:"state space model"; abs:"Lindblad" AND abs:"neural network" AND abs:sequence
38. ti:"Kolmogorov-Arnold" AND abs:"recurrent"
39. abs:"Lie group" AND abs:"state space model"
40. abs:"persistent homology" AND abs:"layer" AND abs:"neural network"
41. abs:"tensor network" AND abs:"recurrent" AND abs:"sequence"
42. abs:"Boltzmann machine" AND abs:"continual"
43. abs:"neural field" AND abs:"Amari" AND abs:learning
44. abs:astrocyte AND abs:"memory" AND abs:"neural network"; abs:"short-term synaptic plasticity" AND abs:"sequence"; abs:"spike-frequency adaptation" AND abs:"state space"
45. abs:"Mobius" AND abs:"recurrent"; abs:"selective" AND abs:"second-order" AND abs:"state space model"

Several subtopic queries returned nothing relevant (facial-muscle layers, GRN layers, Lotka-Volterra layers, Lie-group SSMs, tensor-network RNNs, persistent-homology layers); those areas look quiet in 2025–2026 as layer operations.

## Candidates and verdicts

### Oscillator state-space models (the strongest line)
- [read] Rusch & Rus, *Oscillatory State-Space Models (LinOSS)*, 2410.03943 (ICLR 2025 oral). Root of the line, not in repo. → rusch-2025-linoss-oscillatory-state-space.md
- [read] Boyer, Rusch & Rus, *Learning to Dissipate Energy in Oscillatory SSMs (D-LinOSS)*, 2505.12171. Learnable damping, full unit-disk spectrum. → boyer-2025-d-linoss-learned-damping.md
- [read] Rahman, Hammouda & Maass, *CAMOS: Coupled Oscillatory SSM for Multimodal Clinical Time-Series*, 2609.39484. Availability-gated cross-modal springs, stability for all missingness patterns. → rahman-2026-camos-coupled-oscillatory-ssm.md
- [read] Pourcel & Ernoult, *Learning long range dependencies through time reversal symmetry breaking (RHEL, Hamiltonian SSMs)*, 2506.05259. → pourcel-2025-rhel-hamiltonian-echo-learning.md
- [abs] Huang et al., *Upper Approximation Bounds for Neural Oscillators*, 2512.01015. Theory only (approximation rates); no new operation.
- [title] Chandra & Kapoor, *Oscillatory SSMs as Inductive Biases for Physics-Informed Neural PDE Solvers*, 2606.02623. Application of LinOSS to PDEs.
- [title] Mallick & Choi, *An Oscillatory SSM for Vibration Diagnosis*, 2609.27411. Application.
- [abs] Shikder et al. (Muller lab), *An explicit operator explains end-to-end computation in modern sequence networks*, 2604.20595. Maps S4D onto an exactly solvable nonlinear oscillator ring network (inputs as traveling waves); analysis, not a new layer. Worth reading for interpretability of SSM states.
- [abs] Carvalho, Ulmann, Singer & Effenberger, *Analog-electronic implementation of a harmonic oscillator recurrent network (HORN)*, 2509.04064. Hardware port of HORN; the HORN root paper (Effenberger et al., PNAS 2025) is not in repo either; a candidate for a later note.
- [abs] Micheli, Gallicchio & Tomen, *Frequency-Selective Spiking Reservoirs with Resonant Neurons (HRF-Res)*, 2610.37906 (NeurIPS 2026). Fixed reservoir of harmonic resonate-and-fire neurons; band-selective; reservoir only.
- [title] Kim et al., *MMA: A Momentum Mamba Architecture*, 2511.21550. Second-order (momentum) Mamba for IMU; not read.
- [abs] Akasha 2 (Meziani), *Hamiltonian State Space Duality ...*, 2601.06212. Rejected: arXiv comment states "No supporting claims were validated in this automated agentic R&D research run."
- [title] *Hamiltonian Spectral-Temporal Dissipative Dynamics for Sequential Recommendation*, 2608.25755; *Energy-Mamba*, 2608.19813. Application-level; not read.

### Kuramoto / Stuart-Landau / phase-oscillator successors of AKOrN
- [read] Xiao et al., *Kuramoto Oscillatory Phase Encoding (KoPE)*, 2604.07904 (ICML 2026). → xiao-2026-kope-kuramoto-phase-encoding.md
- [read] Fanaskov & Oseledets, *Binding threshold units with artificial oscillatory neurons*, 2505.03648. Hopfield–Kuramoto energy. → fanaskov-2025-hopfield-kuramoto-memory.md
- [read] Zhang, Reynolds, Deidda & Tudisco, *Stuart-Landau Oscillatory GNN*, 2511.08094. → zhang-2025-stuart-landau-oscillatory-gnn.md
- [read, no note] Nunley, *Kuramoto Attention: Synchronizing Self-Attention on the Torus*, 2606.11585. Read §2–3: value update = Kuramoto coupling with attention as coupling graph (Lemma 2, coherence descent), signed per-coordinate gate allows desynchronization. Small LM gains at 5M params only, quadratic attention; noted here instead of a full note.
- [abs] Habibi et al., *Oscillatory Predictive Learning (AKOrN + X-PhiNet)*, 2609.08683. Adversarial robustness from AKOrN; application.
- [title] Muzellec, Alamia, Serre & VanRullen, *Complex-valued representations and Kuramoto synchronization*, 2502.21077; Alamia et al., *GASPnet*, 2507.16674. Kuramoto synchrony for object binding in vision; same family as KoPE, smaller scale.
- [title] Panigrahi & Patwal, *Neural network for the identical Kuramoto equation*, 2509.14384. Surrogate solver, not a layer.
- [abs] Lu et al., *Oscillatory Phase Coding Emerges in Adaptive RNNs for Flexible Working Memory*, 2611.06932. Neuroscience: adaptation + variable delay → phase coding (amplitude = item, phase = order) and an "adaptive time ring" circuit model. Relevant idea for sequence memory; not a layer paper.
- [abs] Hashemi, Valizadeh & Jirsa, *Clocks all the way down*, 2611.04181. Position paper arguing for endogenous rhythms (phase routing, cross-frequency multiplexing, delays). Background only.

### Fractional / power-law / polynomial memory operations
- [read] Kobyzev et al., *Fractional State Space Transition (Frac)*, 2609.36314 (NeurIPS 2026 oral). → kobyzev-2026-frac-fractional-ssm.md
- [read, folded into Frac note] Mlaiki, *VORT: Adaptive Power-Law Memory*, 2605.08966. Per-token learnable Grünwald–Letnikov order with sum-of-exponentials bank; synthetic experiments only.
- [abs] Li et al., *FRACTAL: SSM with Fractional Recurrent Architecture*, 2605.08833 (ICML 2026). Fractional measure for HiPPO-style projection initialization; LRA 87.11%. Initialization-level change; Frac is the stronger version of the idea.
- [abs] He, Kang, Li & Zha, *LongSpike: Fractional Order Spiking SSMs*, 2606.12895. Fractional SSM in spiking form.
- [read] Goffinet, Hanks & Carlson, *HiPPO Zoo*, 2602.21340 (ICML 2026). → goffinet-2026-hippo-zoo.md
- [abs] Mizuguchi & Kim, *SHiPPO: Recurrent Memory with Transported Polynomial Projections*, 2607.03055. HiPPO coefficients in a moving channel frame (Sylvester dynamics); evidence on synthetic memory diagnostics only. Possible later note.
- [title] *WaveSSM: Multiscale SSMs for non-stationary signal attention*, 2602.22266. Multiscale SSM; not read.
- [title] *Recurrent Memory for Online Interdomain Gaussian Processes*, 2502.08736. Surfaced by the HiPPO query; not read.

### Nonlinear but exactly scannable dynamics
- [read] Farsang, Hasani, Rus & Grosu, *Riccati State Space Models*, 2609.35441. → farsang-2026-riccati-ssm.md

### Energy / Hopfield / multi-timescale memory
- [read] Karuvally, Lertsaroj, Sejnowski & Siegelmann, *Exponential Dynamic Energy Network (EDEN)*, 2510.24965. → karuvally-2025-eden-dynamic-energy-sequence-memory.md
- [title] *Energy-Based Dynamical Models for Neurocomputation, Learning, and Optimization*, 2604.05042. Review.

### Chemistry and biology
- [read] Dack, Plesa & Ouldridge, *Recurrent neural chemical reaction networks with learned bifurcations*, 2602.02374. → dack-2026-rncrn-learned-bifurcations.md
- [abs] Jaffard & Sbalzarini, *Chemical Reaction Networks Learn Better than Spiking Neural Networks*, 2603.12060. Theory (regret bounds, VC dimension) for hidden-layer-free mass-action learners; cited in RNCRN note.
- [title] *Integral chemical reaction neural networks*, 2609.21715; *Kolmogorov-Arnold Chemical Reaction Neural Networks*, 2511.07686. Kinetics-discovery tools (learn rate laws), not layers for a state.
- [title] Badolle et al., *Interpretable neural approximation of stochastic reaction dynamics*, 2512.06294. Surrogate for stochastic CRNs.
- [abs] Li, Xu & Kane, *Neuro-Vesicles: Neuromodulation Should Be a Dynamical System*, 2512.06966. Conceptual framework (mobile vesicle population that docks and modulates; continuous relaxation = reaction–diffusion on a graph). No experiments; idea is close to the project's neuromodulator thinking. Not noted.
- [abs] Vidal-Saez & Garcia-Ojalvo, *Structural determinants of soft memory in recurrent biological networks*, 2502.13872. Gene-regulatory topology vs memory; analysis.
- [title] Glybovets & Medvid, *MorphoNAS*, 2507.13785. Morphogen-guided architecture growth; NAS, not a layer.
- [title] *Learnable Fractional Reaction-Diffusion Dynamics for Under-Display ToF Imaging*, 2511.01704; *From Diffusion to Reaction-Diffusion ... Hypergraph NNs*, 2607.15773. Reaction-diffusion as image/graph layers; not a temporal internal state.
- [title] *Spike-frequency and h-current adaptation are dynamically equivalent in a Wilson-Cowan field model*, 2510.08436. Neuroscience.
- [title] *Astrocyte Biocomputing* review, 2611.17532; *Neuromorphic circuits with spiking astrocytes*, 2502.20492. Hardware/review.

### Spiking, dendritic, resonate-and-fire
- [read] Fabre, Dudchenko, Bouhadjar & Neftci, *SiLIF*, 2506.06374. → fabre-2025-silif-ssm-spiking-adaptation.md
- [abs] Zhang et al., *Dendritic Resonate-and-Fire Neuron (D-RF)*, 2509.17186. Multi-branch RF, each dendrite a frequency band, adaptive threshold soma.
- [abs] Olin-Ammentorp, *Phase State Space Models*, 2608.07754. R&F as SSM with HD-computing view.
- [title] *Second-Order SpikingSSM for Wearables*, 2510.14386; *Scaling Up Resonate-and-Fire Networks*, 2504.00719; *Adaptive-Frequency R&F Neurons*, 2606.13516. Same family.
- [title] *Dendritic Neural Networks with Equilibrium Propagation*, 2605.08135; *Dendritic In-Context Learning in a Single-Layer SNN*, 2607.02283; *DendroNN*, 2603.09274. Not read.
- [title] *Spiking World Model with Multi-Compartment Neurons*, 2503.00713. Not read; possibly relevant to world models.

### Thermodynamic / stochastic computing
- [abs/title] Whitelam, *Training thermodynamic computers by gradient descent*, 2509.15324 (abstract read); titles only: *Generative thermodynamic computing*, 2506.15121; *Blueprint for equilibrium-based differentiable continuous-variable thermodynamic computing*, 2607.16183; *Scaling Up Thermodynamic AI Models*, 2607.00170. Langevin-noise-driven hardware; no benefit on a Mac; skipped.

### Geometry, transport, other maths
- [abs/title] van der Klis et al., *Fast and Geometrically Grounded Lorentz Neural Networks*, 2601.21529 (abstract read); titles only: *Intrinsic Lorentz Neural Network*, 2602.23981; *Klein Neural Networks++*, 2611.40824. Hyperbolic linear layers; static representation geometry, not dynamics.
- [abs] Li, Sha & Yang, *Birkhoff Geometry of Manifold-Constrained Hyper-Connections (mHC)*, 2610.06653. Sinkhorn-projected doubly stochastic residual mixing; shows the difference channel is a fading memory with horizon 1/(1−σ2) layers. Depth-wise, not a temporal state.
- [title] *ESPFormer*, 2502.07962; *ASAP doubly-stochastic attention*, 2605.12879; *Sinkhorn rank decay*, 2604.07925. Doubly stochastic attention variants (titles); not relevant to a small state.
- [title] Huang, Kurths & Tang, *Kolmogorov-Arnold Reservoir Computing*, 2606.19984; seqKAN 2502.14681; KAN-LSTM/GRU variants. KAN inside recurrences/reservoirs (titles only); no sign of a new temporal operation.
- [title] *HOLE: Homological Observation of Latent Embeddings*, 2512.07988. Persistent homology for interpretability, not a layer.
- [title] Casoni et al., *Generative System Dynamics in RNNs*, 2504.13951. Title only.
