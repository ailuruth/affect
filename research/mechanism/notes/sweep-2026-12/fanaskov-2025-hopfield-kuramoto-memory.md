# Fanaskov & Oseledets 2025: "Binding threshold units with artificial oscillatory neurons"
Citation: Vladimir Fanaskov, Ivan Oseledets. "Binding threshold units with artificial oscillatory neurons." arXiv:2505.03648, May 2025 (research note). Link: https://arxiv.org/abs/2505.03648
Read: arXiv v1 HTML, §2 (threshold vs oscillatory units), §3 (Hopfield and Kuramoto associative memories, Thms. 3.1–3.2, examples), §4 (Hopfield–Kuramoto model, Thm. 4.1), §5 headings; experiments skimmed.
Topic: 7, physics operations turned into layers (successor of AKOrN, artificial Kuramoto oscillatory neurons)

## Idea in plain words
AKOrN (Miyato et al. 2025, in repo) replaced threshold units by oscillators on a sphere but coupled them in an ad hoc way. This note asks how to put ordinary rate units (Hopfield-style, "how strongly a neuron fires") and oscillatory units ("when it fires relative to others") in one network so that the whole thing still has an energy (Lyapunov) function, i.e. is guaranteed to settle. The answer: oscillators may only enter through their pairwise dot products (phase agreement), and those dot products can multiply the Hopfield synaptic weights. Synchrony between two oscillators then acts as a fast, reversible gain on the weight between the corresponding rate units, which the authors read as a low-rank, Hebbian-like (LoRA-like) correction to the weight matrix.

## Core equations
Rate (threshold) units, dense Hopfield form:
$$ \dot{\mathbf x} = W\,\frac{\partial L(\mathbf x)}{\partial \mathbf x} - \mathbf x + \mathbf b,\qquad E_H = (\mathbf x-\mathbf b)^\top g(\mathbf x) - L(\mathbf x) - \tfrac12 g(\mathbf x)^\top W g(\mathbf x) $$
- $\mathbf x$ rate states; $L$ Lagrangian with $g=\partial L/\partial\mathbf x$ the activation; $W=W^\top$; $\dot E_H = -\dot{\mathbf x}^\top \nabla^2 L\,\dot{\mathbf x}\le 0$ when $\nabla^2L\succeq0$.

Oscillatory units on the sphere (generalized Kuramoto):
$$ \dot{\boldsymbol\mu}_i = \Omega_i\boldsymbol\mu_i - (I-\boldsymbol\mu_i\boldsymbol\mu_i^\top)\frac{\partial E_K}{\partial\boldsymbol\mu_i} $$
- $\boldsymbol\mu_i\in\mathbb{R}^{D+1}$, $\|\boldsymbol\mu_i\|=1$; $\Omega_i$ skew-symmetric (natural frequencies). If $E_K$ depends only on dot products $\boldsymbol\mu_i^\top\boldsymbol\mu_j$ and $\Omega_i=\Omega$ for all $i$, then $\dot E_K\le 0$ (Thm. 3.2). Example: $E_K=\sum_{i<j}\tfrac12 W_{ij}\,\mathrm{ReLU}(\boldsymbol\mu_i^\top\boldsymbol\mu_j)^2 + b_{ij}\boldsymbol\mu_i^\top\boldsymbol\mu_j$.

Joint Hopfield–Kuramoto energy (Thm. 4.1):
$$ E_{HK}(\mathbf x,\boldsymbol\mu) = \kappa_H E_H(\mathbf x) + \kappa_K E_K(\boldsymbol\mu) - \tfrac12\sum_{ij} G_{ij}\big(g(\mathbf x)_i g(\mathbf x)_j\big)\,\chi_{ij}\big(\boldsymbol\mu_i^\top\boldsymbol\mu_j\big) $$
with coupling terms added to the two flows
$$ \Delta x_i = \sum_j G'_{ij}(g_ig_j)\,\chi_{ij}(\boldsymbol\mu_i^\top\boldsymbol\mu_j)\,g_j,\qquad \delta\boldsymbol\mu_i=\sum_{j\ne i}G_{ij}(g_ig_j)\,\chi'_{ij}(\boldsymbol\mu_i^\top\boldsymbol\mu_j)\,\boldsymbol\mu_j $$
($\dot x_i$ gets $+\Delta x_i/\kappa_H$, $\dot{\boldsymbol\mu}_i$ gets $+(I-\boldsymbol\mu_i\boldsymbol\mu_i^\top)\delta\boldsymbol\mu_i/\kappa_K$). Simplest case: effective weight $W_{ij}(\boldsymbol\mu_i^\top\boldsymbol\mu_j)$.
- $G_{ij},\chi_{ij}$ symmetric smooth scalar functions; $\kappa_H,\kappa_K>0$ coupling constants.

## What it can do that earlier methods could not
- Gives AKOrN-style oscillators a principled coupling to ordinary rate units with a global Lyapunov function (AKOrN's mixed coupling has none), so convergence/settling is guaranteed for identical natural frequencies.
- Phase agreement becomes a multiplicative, fast-changing modulation of rate-unit weights: a binding signal ("these features belong together now") that changes effective connectivity without changing weights.
- Notes a useful escape route: different natural frequencies break the Lyapunov property and can drive the system out of attractors without reshaping the energy.
- Evidence is toy-scale (illustrative experiments with fine-tuning a Hopfield subnetwork); no benchmarks.

## Compute at inference
Dense model: O(N^2 D) per integration step for N units with D-dimensional oscillators (pairwise dot products), plus the Hopfield O(N^2). Settling needs several ODE steps per input. Small N (tens to hundreds) is cheap; no test-time backprop.

## Relevance here
- Rich internal state: a two-component state per affective unit, intensity (rate) and phase (timing), with an energy guarantee; synchrony among internal units can express which drives/appraisals are currently "bound" into one episode.
- Reading the partner through its own body: own-body oscillators and partner-driven oscillators whose phase agreement gates the weights between own and partner rate units, i.e. coupling switches on with interpersonal synchrony, a candidate mechanism for resonance/contagion that is provably convergent.
- Caveat: research note with toy experiments; symmetric weights and identical frequencies are required for the guarantee.
