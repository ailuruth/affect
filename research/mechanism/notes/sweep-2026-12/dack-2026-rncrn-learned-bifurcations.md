# Dack, Plesa & Ouldridge 2026: "Recurrent neural chemical reaction networks trained to switch dynamical behaviours through learned bifurcations"
Citation: Alexander Dack, Tomislav Plesa, Thomas E. Ouldridge. "Recurrent neural chemical reaction networks trained to switch dynamical behaviours through learned bifurcations." arXiv:2602.02374, Feb 2026. Link: https://arxiv.org/abs/2602.02374
Read: arXiv v1 HTML, §2 (CRNs, RNCRN, reduced model), §3 (parametrized RNCRN, Hopf and homoclinic examples), §4.2 and §5 (classification-controlled RNCRN, data-defined limit cycles) partially; appendix headings.
Topic: 7, operations from chemistry (mass-action kinetics) turned into network layers

## Idea in plain words
A chemical reaction network under mass-action kinetics is a set of non-negative concentrations whose rates are products of concentrations (polynomial ODEs). The authors' recurrent neural CRN (RNCRN) splits species into slow "executive" species x (the state you care about) and fast "perceptron" species y that act like hidden neurons; when the perceptrons are fast, they compute a smooth ReLU of the executive concentrations and feed back into x's growth/decay. This paper adds static "parameter species" λ (set by initial concentration, i.e. an external context) that enter the perceptrons. Training over a range of λ makes the network change qualitative behaviour across λ: a steady state below a threshold and a limit cycle above it (Hopf), one vs two stable states, or designer oscillations (heart-shaped cycle, two coexisting cycles) specified by data rather than by target ODEs.

## Core equations
RNCRN reaction-rate equations (mass-action):
$$ \frac{dx_i}{dt} = \beta_i + x_i\sum_{j=1}^M \alpha_{ij}\,y_j,\qquad \frac{dy_j}{dt} = \frac{\gamma}{\mu} + y_j\Big(\sum_{i}\frac{\omega_{ji}}{\mu}x_i + \frac{\theta_j}{\mu}\Big) - \frac{1}{\mu}y_j^2 $$
- $x_i\ge0$ executive concentrations; $y_j\ge0$ chemical perceptrons; $\beta_i,\gamma>0$ production rates; $\alpha_{ij},\omega_{ji},\theta_j\in\mathbb{R}$ (signs realized by catalytic production vs degradation reactions); $\mu>0$ timescale separation (perceptrons fast as $\mu\to0$).

Fast-perceptron limit ($\mu\to0$):
$$ \frac{d\tilde x_i}{dt} = \beta_i + \tilde x_i\sum_j \alpha_{ij}\,\sigma_\gamma\Big(\sum_k \omega_{jk}\tilde x_k + \theta_j\Big),\qquad \sigma_\gamma(s)=\frac{s+\sqrt{s^2+4\gamma}}{2} $$
- $\sigma_\gamma$ is a smooth, strictly positive ReLU ("chemical activation"). Positivity of $x$ is automatic: the $x_i$ equation is $\beta_i>0$ plus a term proportional to $x_i$.

Parametrized RNCRN (bifurcation control):
$$ \frac{d\lambda_l}{dt}=0,\qquad \frac{dy_j}{dt} = \frac{\gamma_j}{\mu} + \Big(\sum_i\frac{\omega_{ji}}{\mu}x_i + \sum_l\frac{\psi_{jl}}{\mu}\lambda_l + \frac{\theta_j}{\mu}\Big)y_j - \frac{1}{\mu}y_j^2 $$
- $\lambda_l\ge0$ parameter species (context), $\psi_{jl}$ their weights into the perceptrons. Training: fit the reduced vector field to target behaviours over a grid of $\lambda$ (supervised on vector fields, or ODE-free on desired features such as a limit-cycle shape), then raise $\mu$ from 0 until the full system still matches.

## What it can do that earlier methods could not
- A trainable dynamical layer whose state is guaranteed non-negative and whose dynamics are literally realizable as chemistry (DNA strand displacement etc.), unlike Neural ODEs.
- Trained to switch regime across a context parameter: inherits Hopf and homoclinic bifurcations from target ODEs, learns a discontinuous unistable/bistable switch (including XOR of two parameters via a "classification-controlled" RNCRN), and produces data-defined limit cycles (circle, heart shape, two coexisting cycles, a toroidal cycle in 3-D).
- Companion paper Jaffard & Sbalzarini 2026 (arXiv:2603.12060, abstract only) proves a hidden-layer-free mass-action CRN can learn a task for which spiking networks need hidden layers, with regret bounds.

## Compute at inference
Executive N and perceptrons M: per Euler step O(NM) multiply-adds (like a one-hidden-layer MLP); in the reduced model the perceptrons are algebraic (no extra state). Systems in the paper are tiny (N = 2–3, M of order tens). Stiffness grows as μ→0 for the full model, so use the reduced form in software. No test-time backprop.

## Relevance here
- Rich internal state with guarantees: hormone/neuromodulator-like variables that are non-negative by construction (concentrations), with production/degradation semantics, a natural substrate for interoceptive "chemistry" (e.g. a cortisol-like and an oxytocin-like species).
- Context-switched qualitative behaviour: a slow context variable (time awake, relationship state, partner presence) can be trained to flip the internal dynamics from a quiet fixed point into a sustained rhythm or into bistability, exactly the kind of regime change (calm vs agitated cycling) a mood system needs, and the bifurcation point is explicit and testable.
- Caveat: low-dimensional demonstrations only; training is two-stage (reduced, then full) and offline.
