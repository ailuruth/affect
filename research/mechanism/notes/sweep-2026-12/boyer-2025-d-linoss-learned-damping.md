# Boyer, Rusch & Rus 2025: "Learning to Dissipate Energy in Oscillatory State-Space Models"
Citation: Jared Boyer, T. Konstantin Rusch, Daniela Rus. "Learning to Dissipate Energy in Oscillatory State-Space Models" (D-LinOSS). arXiv:2505.12171, May 2025 (v2). Link: https://arxiv.org/abs/2505.12171
Read: arXiv v2 HTML, §2 (model, IMEX discretization), §3 (Props. 3.1–3.4, parameterization, initialization), §4.2 table, App. A headings.
Topic: 7, differentiable operations from physics turned into layers (oscillatory SSM successor)

## Idea in plain words
LinOSS (rusch-2025-linoss-oscillatory-state-space.md) uses undamped harmonic oscillators, so how fast a unit forgets is fixed by its frequency and by which discretization you pick. D-LinOSS adds a learnable friction term G per oscillator. Now every unit has two independent knobs, frequency and damping, plus a learnable step size. The authors prove that this reaches every stable eigenvalue in the unit disk (LinOSS reaches only a curve of measure zero), and give a closed-form map from any desired eigenvalue to (A, G), which they use for initialization.

## Core equations
$$ x''(t) = -A\,x(t) - G\,x'(t) + B\,u(t), \qquad y(t) = C\,x(t) + D\,u(t) $$
- $x\in\mathbb{R}^m$ oscillator positions, $u$ input, $y$ output; $A,G$ diagonal non-negative (stiffness, damping); $B,C,D$ projections.

IMEX step ($z = x'$):
$$ z_{k+1} = z_k + \Delta t\,(-A x_k - G z_{k+1} + B u_{k+1}),\qquad x_{k+1} = x_k + \Delta t\, z_{k+1} $$
$$ M = \begin{bmatrix} S^{-1} & -\Delta t S^{-1}A\\ \Delta t S^{-1} & I-\Delta t^2 S^{-1}A\end{bmatrix},\quad F=\begin{bmatrix}\Delta t S^{-1}B\\ \Delta t^2 S^{-1}B\end{bmatrix},\quad S = I+\Delta t\, G $$
- $\Delta t\in(0,1]^m$ learnable per-unit step; $S$ diagonal Schur complement.

Eigenvalues (Prop. 3.1) and stability (Prop. 3.2): with $A_i,G_i\ge 0$ and $(G_i - \Delta t_i A_i)^2 \le 4A_i$,
$$ |\lambda_i| = \frac{1}{\sqrt{1+\Delta t_i G_i}} \le 1 $$
so the decay per step is set by damping alone, the rotation angle by $A$. The map $(A_i,G_i)\mapsto(\lambda_i,\lambda_i^*)$ is a bijection onto the closed unit disk (Prop. 3.3).
Parameterization: $\Delta t=\sigma(\bar{\Delta t})$, $G=\mathrm{ReLU}(\bar G)$, $A=\mathrm{Clamp}(\bar A, L(G,\Delta t), U(G,\Delta t))$ with bounds from the stability inequality.

## What it can do that earlier methods could not
- Decouples forgetting time from oscillation period: a unit can ring at 1 Hz and keep that ringing for minutes, or decay in one step without oscillating. LinOSS-IM/IMEX cannot (eigenvalues confined to one curve each).
- Synthetic test of learning a single decaying mode (eigenvalue 0.8): RMSE 0.8e-3 vs 8.0e-3 (LinOSS-IM) and 24.5e-3 (LinOSS-IMEX).
- PPG-DaLiA (50k-step physiological signals) MSE 6.16e-2 vs 6.4e-2 LinOSS-IM, 10.65e-2 Mamba; one discretization replaces the IM/IMEX hyperparameter choice (search space halved).

## Compute at inference
Same as LinOSS: O(m) per step for the 2m-dim state (diagonal blocks) plus O(mp + qm) projections; the m extra damping parameters cost nothing at run time. Recurrent, constant memory, no test-time backprop. Parallel scan for training.

## Relevance here
- Rich internal state: the cleanest available primitive for a multi-timescale affective oscillator bank where each unit's half-life and rhythm are separately readable and settable (half-life in steps = ln 2 / (0.5 ln(1+ΔtG))). Mood-like slow units and fast "arousal ringing" units can share one layer.
- Interpretability: an eigenvalue can be pinned by hand through the inverse map (e.g. reserve units with 30 s and 5 min half-lives at 10 Hz) and left frozen while other units train.
- Reading the partner through its own body: driven damped oscillators are resonance detectors; a bank tuned to partner rhythms (speech syllable rate, head-nod frequency) gives an entrainment state.
- Caveat: still uncoupled and linear; cross-unit interaction only via the projections and the nonlinearity between layers.
