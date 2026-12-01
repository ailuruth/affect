# Pourcel & Ernoult 2025: "Learning long range dependencies through time reversal symmetry breaking"
Citation: Guillaume Pourcel, Maxence Ernoult. "Learning long range dependencies through time reversal symmetry breaking." arXiv:2506.05259, Jun 2025. Link: https://arxiv.org/abs/2506.05259
Read: arXiv v1 HTML, §2 (Hamiltonian model, problem), §3.1–3.3 (RHEL continuous and discrete, HRUs, HSSMs, Thms. 3.1–3.3 informal), §4 (linear and nonlinear HRU blocks, gradient checks).
Topic: 7, physics operations turned into layers (Hamiltonian recurrent units + a physical learning rule)

## Idea in plain words
The recurrent layer is a conservative Hamiltonian system (positions and momenta, integrated with the reversible leapfrog scheme), called a Hamiltonian Recurrent Unit (HRU); stacks are Hamiltonian SSMs. Because such a system is time-reversible, you can recover the past by flipping the momenta and running forward again. Recurrent Hamiltonian Echo Learning (RHEL) uses this: after the normal forward pass, flip momenta, replay the inputs backwards while nudging the state slightly toward lower loss (twice, with +ε and −ε), and read gradients as finite differences between the two "echo" trajectories. No backward graph, no stored activations, no Jacobians; in the limit ε→0 RHEL equals backpropagation through time exactly.

## Core equations
Hamiltonian dynamics of neurons $\Phi=(\phi,\pi)$ (position, momentum):
$$ \partial_t\Phi = J\,\nabla_\Phi H[\Phi,\theta,u(t)],\qquad J=\begin{bmatrix}0&I\\-I&0\end{bmatrix} $$
- $H$ Hamiltonian (energy), $\theta$ parameters, $u$ input.

Echo pass (continuous time), started from the momentum-flipped final state $\Phi^\star(0)=\Sigma_z\Phi(0)$:
$$ \partial_t\Phi^e(t,\epsilon) = J\nabla_\Phi H[\Phi^e,\theta,u(-t)] - \epsilon J\nabla_\Phi \ell[\Phi^e,-t] $$
Gradient estimators:
$$ \Delta_\theta(t,\epsilon) = -\frac{1}{2\epsilon}\big(\nabla_\theta H[\Phi^e(t,\epsilon)] - \nabla_\theta H[\Phi^e(t,-\epsilon)]\big),\qquad \Delta_\Phi(t,\epsilon)=\frac{1}{2\epsilon}\Sigma_x\big(\Phi^e(t,\epsilon)-\Phi^e(t,-\epsilon)\big) $$
- $\ell$ per-step loss; $\Sigma_z$ flips momentum sign; $\Sigma_x$ swaps position/momentum. Thm. 3.1/3.2: $\lim_{\epsilon\to0}$ equals the adjoint (continuous) or BPTT (discrete) sensitivities at every time.

Linear HRU block (used in experiments; notation simplified):
$$ H = \tfrac12\|\pi\|^2 + \tfrac12\phi^\top A\phi - \phi^\top B u,\qquad u = F[\phi^{(\ell-1)},W] $$
with $A$ diagonal positive (this is LinOSS-IMEX dynamics). Nonlinear HRU: $H=\tfrac12\|\pi\|^2+\tfrac{\alpha}{2}\|\phi\|^2 + A^{-\top}\log\cosh(A\phi+Bu+b)$, $A$ diagonal.
Discrete step: leapfrog = three explicit half/full updates (position, momentum, position), exactly reversible.

## What it can do that earlier methods could not
- Equilibrium propagation and Hamiltonian echo backprop (both already known; EP is in repo) handle static inputs or final-time losses; RHEL handles time-varying inputs, losses along the whole trajectory, and parameters shared over time, i.e. proper sequence learning.
- Three forward-style passes regardless of model size, gradient estimates with no variance (unlike forward-gradient or perturbation methods), O(1) activation memory thanks to reversibility.
- Matches BPTT accuracy across UEA classification and PPG regression with sequence lengths up to ~50k on 6-block linear and nonlinear HSSMs (layerwise gradient cosine similarity near 1).

## Compute at inference
Inference is just the HRU forward pass: per step O(m) for a diagonal HRU plus projections; recurrent, constant memory. Learning costs about 3 forward passes over the window (one free, two nudged echoes) and no stored activations; it requires replaying the inputs in reverse over that window, so it is a windowed (not fully online) rule.

## Relevance here
- Learning by living: a memory-cheap, hardware-friendly way to train a conservative oscillator state on short replayed windows (e.g. the last 30 s held in a buffer, replayed during idle/"sleep") without building a backward graph.
- Rich internal state: the HRU gives a conserved-energy internal state; conservation is an exact, checkable invariant (the echo must return to the start when ε=0, a free self-test of numerical health).
- Caveat: requires strict time-reversibility, so no dissipation in the trained units (pure forgetting must come from elsewhere); the input buffer must be replayed backwards; results are parity with BPTT, not improvements.
