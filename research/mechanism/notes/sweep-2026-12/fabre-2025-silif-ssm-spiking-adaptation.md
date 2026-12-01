# Fabre et al. 2025: "SiLIF: Structured State Space Model Dynamics and Parametrization for Spiking Neural Networks"
Citation: Maxime Fabre, Lyubov Dudchenko, Younes Bouhadjar, Emre Neftci. "SiLIF: Structured State Space Model Dynamics and Parametrization for Spiking Neural Networks." arXiv:2506.06374 (v4), Jun 2025 (ICML-format). Code: github.com/Maxtimer97/SSM-inspired-LIF. Link: https://arxiv.org/abs/2506.06374
Read: arXiv v4 HTML, §3.2–3.5 (AdLIF as SSM, SiLIF and C-SiLIF algorithms, dynamics regimes), §4.2–4.4 (results, cost, ablation).
Topic: 7, operations from biology (spiking neurons with adaptation) turned into layers with SSM parameterization

## Idea in plain words
An adaptive leaky integrate-and-fire neuron has two state variables: a membrane potential u and an adaptation current w that builds up with activity and pulls u down (spike-frequency adaptation, i.e. habituation). Below threshold this is exactly a 2-state linear SSM; spikes add a reset and a jump in adaptation. SiLIF borrows the training tricks that made S4/LRU stable: learn continuous decay rates and a per-neuron time step in log space, so decays stay in (0,1) without clamping and gradients behave. C-SiLIF instead uses one complex state (a damped rotation, i.e. a resonate-and-fire neuron) with S4D-Lin initialization and a half-reset. Both set state-of-the-art accuracy among spiking neuron models on speech keyword benchmarks.

## Core equations
AdLIF / SiLIF update (discrete; Alg. 1):
$$ w_t = \beta w_{t-1} + a\,u_{t-1} + b\,s_{t-1},\qquad u_t = \alpha\,(u_{t-1}-s_{t-1}) + (1-\alpha)(I_t - w_t),\qquad s_t = \mathbb{1}[u_t\ge\theta] $$
$$ \alpha = \exp\!\big(-e^{\lambda^\alpha_{\log}}e^{\Delta t_{\log}}\big),\quad \beta=\exp\!\big(-e^{\lambda^\beta_{\log}}e^{\Delta t_{\log}}\big) $$
- $u$ membrane potential; $w$ adaptation current; $s$ binary spike; $I_t$ input current; $a$ subthreshold and $b$ spike-triggered adaptation (clamped to ranges); $\theta$ threshold; $\lambda^\alpha_{\log},\lambda^\beta_{\log},\Delta t_{\log}$ learned log-rates and log-timestep per neuron. (The paper's eq. 2 writes $w_{t-1}$ inside $u_t$; Alg. 1 updates $w$ first. Notation simplified.)
Subthreshold SSM form: $x_t=[u_t,w_t]^\top$, $\bar A=\begin{bmatrix}\alpha & \alpha-1\\ a & \beta\end{bmatrix}$, $\bar B=[1-\alpha,0]^\top$.

C-SiLIF (complex resonate-and-fire, Alg. 2):
$$ \alpha = \exp\!\big((-e^{\lambda^{re}_{\log}} + i\lambda^{im})e^{\Delta t_{\log}}\big),\qquad u_t = \alpha\,(u_{t-1} - 0.5\,s_{t-1}) + b\,I_t,\qquad s_t=\mathbb{1}[2\,\mathrm{Re}(u_t)\ge\theta] $$

## What it can do that earlier methods could not
- Stable gradient training of second-order adaptive and resonant spiking neurons at scale; earlier AdLIF/cAdLIF needed clamping and fixed Δt, earlier RF models were unstable.
- New SOTA among non-delay spiking models on SSC and GSC keyword spotting; with synaptic delays, best spiking result on GSC; per the abstract, the version with synaptic delays surpasses compared SSMs at about half the computational cost. Ablation on SHD (C-SiLIF): 95.6% full vs 90.2% without the SSM-style features; a single shared Δt drops to 89.3%.

## Compute at inference
Per neuron per step: a handful of multiply-adds and one comparison; synaptic operations only on spikes (sparse). 2-layer, 512-neuron networks in the paper. Recurrent, constant memory, no test-time backprop. On a CPU/GPU the dense equivalent costs about as much as a small diagonal SSM.

## Relevance here
- Rich internal state: the adaptation current w is a cheap, biologically grounded habituation variable: repeated identical stimuli (the same joke, the same face) evoke less response, recovering with time constant set by β. That is a needed affective primitive (sensory and hedonic adaptation) available as a trainable layer.
- Event-like output: spikes give discrete "affective events" (e.g. a startle, a laugh trigger) from continuous drive, with refractoriness from the reset.
- Caveat: tuned for audio classification; spikes need surrogate gradients for training; the benefit on a Mac is mainly the dynamics, not the energy savings.
