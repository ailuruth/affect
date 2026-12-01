# Zhang, Reynolds, Deidda & Tudisco 2025: "Stuart-Landau Oscillatory Graph Neural Network"
Citation: Kaicheng Zhang, David N. Reynolds, Piero Deidda, Francesco Tudisco. "Stuart-Landau Oscillatory Graph Neural Network" (SLGNN). arXiv:2511.08094 (v2), Nov 2025. Link: https://arxiv.org/abs/2511.08094
Read: arXiv v2 HTML, §3 (Stuart-Landau, Kuramoto and harmonic oscillators, regimes, comparison), §4 (SLGNN and IMEX scheme, Algorithm 1), §6 (depth, robustness, criticality, cost).
Topic: 7, physics operations turned into layers (Hopf-normal-form oscillator units)

## Idea in plain words
A Stuart-Landau oscillator is the generic form of any system right at a Hopf bifurcation, the point where a resting state turns into a self-sustained rhythm. Its complex state has an amplitude and a phase: below the bifurcation (α<0) the amplitude dies out, above it (α>0) the amplitude settles to a fixed radius sqrt(α/β) and the unit keeps oscillating, and exactly at α=0 it relaxes only algebraically (slowly). Kuramoto units (AKOrN) keep only the phase and harmonic oscillators (LinOSS/GraphCON) have amplitude fixed by initial conditions; Stuart-Landau units self-regulate their amplitude. The paper uses them as node states of a graph neural ODE, with a stable implicit-explicit integrator that solves the stiff cubic amplitude term implicitly in one dimension.

## Core equations
Single unit:
$$ \dot z = \big(\alpha + i\omega - (\beta + i\gamma)|z|^2\big)z,\qquad z=re^{i\phi}:\quad \dot r = (\alpha-\beta r^2)r,\quad \dot\phi = \omega - \gamma r^2 $$
- $z\in\mathbb{C}$; $\alpha$ Hopf parameter (excitability), $\beta>0$ amplitude saturation, $\omega$ natural frequency, $\gamma$ amplitude-dependent frequency shift. Fixed points: $r_\infty=\sqrt{\alpha/\beta}$ if $\alpha>0$ (limit cycle), $r_\infty=0$ if $\alpha<0$ (amplitude death); at $\alpha=0$, $r(t)=(2\beta t+c)^{-1/2}$.

Coupled units:
$$ \dot z_j = \big(\alpha+i\omega-(\beta+i\gamma)|z_j|^2\big)z_j + \sum_l A_{lj}(z_l - z_j) $$
$$ \dot r_j = (\alpha-\beta r_j^2)r_j + \sum_l A_{lj}\big(\cos(\phi_l-\phi_j)r_l - r_j\big),\quad \dot\phi_j = \omega-\gamma r_j^2 + \sum_l A_{lj}\frac{r_l}{r_j}\sin(\phi_l-\phi_j) $$
SLGNN: $\dot z = (\alpha+i\omega-(\beta+i\gamma)|z|^2)z + F_\theta(z,t)$, with $F_\theta$ a learned graph coupling (GCN/GAT/transformer).
IMEX step (Algorithm 1): $\tilde Z = Z^{(l)} + dt\,F_\theta(Z^{(l)})$; polar split $\tilde R,\tilde\Phi$; solve the scalar cubic $R^{(l+1)}=\tilde R + dt(\alpha R^{(l+1)}-\beta (R^{(l+1)})^3)$ (as I read the intent; the pseudocode prints $dt(\alpha-\beta R^3)$) by 2–5 Newton steps or Cardano's formula; then $\Phi^{(l+1)}=\tilde\Phi + dt(\omega + \gamma (R^{(l+1)})^2)$ (sign as printed in Alg. 1; the ODE has $-\gamma r^2$); recombine.

## What it can do that earlier methods could not
- Amplitude and phase are both dynamic, and amplitude is self-stabilizing (robust to perturbations: a kicked unit returns to its limit cycle radius), unlike harmonic oscillators (amplitude set by initial data) and Kuramoto (no amplitude).
- One parameter α moves a unit between "quiet, decaying" and "self-sustained rhythm", with a critical slow regime at α≈0; the hyperparameter search repeatedly chose α≈0.04 (near-critical).
- Graph results: SL-GCN keeps accuracy on Cora up to 128 layers (peak at 32) while Kuramoto-GCN collapses to 29.98% at 128 layers; outperforms GraphCON and Kuramoto GNNs on most node/graph tasks reported.

## Compute at inference
Per unit per step: a few complex multiplies, a polar conversion, and a 1-D cubic solve (closed form or ≤5 Newton steps), i.e. tens of flops, plus the coupling $F_\theta$ (here a GNN; for a small fully connected bank O(N^2)). Recurrent/ODE form, constant memory, no test-time backprop. Explicit Euler is unstable for the cubic term; the IMEX trick is what makes it cheap.

## Relevance here
- Rich internal state: the Stuart-Landau unit is the minimal model of an internal rhythm that can be switched on and off by a single slow variable (α driven by arousal or a drive), with self-regulated amplitude. Examples: a "restlessness" or "play" rhythm that appears only when a drive crosses threshold; a breathing-like idle rhythm whose amplitude encodes arousal.
- Near-criticality (α≈0) gives slow algebraic relaxation, a cheap way to obtain long-lived transients after a perturbation.
- Reading the partner through its own body: coupled SL units entrain to partner-driven units (sync or amplitude death), giving both a phase-synchrony and an amplitude-matching readout.
- Caveat: shown on graph depth, not on time series; the paper's pseudocode has sign/term inconsistencies to check before implementing.
