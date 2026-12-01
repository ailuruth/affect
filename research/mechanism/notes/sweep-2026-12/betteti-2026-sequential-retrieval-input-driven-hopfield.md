# Betteti, Baggio & Zampieri 2026: "A Dynamical Theory of Sequential Retrieval in Input-Driven Hopfield Networks"
Citation: Simone Betteti, Giacomo Baggio, Sandro Zampieri. "A Dynamical Theory of Sequential Retrieval in Input-Driven Hopfield Networks." arXiv:2603.03201v2 (3 Mar 2026, rev. 5 Mar 2026). Link: https://arxiv.org/abs/2603.03201. Root model: Betteti et al., "Input-Driven Dynamics for Robust Memory Retrieval in Hopfield Networks", arXiv:2411.05849 (2024; Science Advances 2025) — not read, only as summarised here.
Read: arXiv v2 HTML: full main text (§1–4, Eqs. 1–15); appendix §5 skimmed.
Topic: 1 — new sequence and memory primitives (modern Hopfield / energy-based dynamics)

## Idea in plain words
In the input-driven plasticity (IDP) Hopfield model, the input does not set the initial state; it continuously reweights the synapses, i.e. it reshapes the energy landscape so that a memory exists and is stable only while its input-controlled weight α is above a threshold. This paper adds a slow "reasoning/saliency" variable z that sets those weights (α = z ⊙ z) and is itself driven by the currently retrieved memory through a transition matrix A over memory indices. The result: the fast network sits in one memory; the slow variable slowly drains that memory's weight and builds up the next one's; at a computable escape time the current well vanishes and the next appears, so the network jumps cleanly to the next memory. They derive exactly when such self-sustained sequences exist (gain κ ≥ 4), their period, and when activity collapses. Compared with classical one-timescale sequence Hopfield networks (Kleinfeld 1986), transitions are clean (no mixed states) and escape times uniform.

## Core equations
IDP Hopfield (Eq. 1) and its energy for diagonal activations (Eqs. 2–3):
$$\dot x=-x+W(\alpha)\Psi(x),\qquad E(x,\alpha)=-\tfrac12\Psi(x)^\top W(\alpha)\Psi(x)+x^\top\Psi(x)-\sum_i\int_0^{x_i}\psi(s)ds$$
$x\in\mathbb{R}^N$ neural state; $\Psi$ elementwise saturating activation; $W(\alpha)$ synaptic matrix built from stored memories $\xi^1..\xi^P$ with input-dependent weights $\alpha\in\mathbb{R}^P$. Memory $\nu$ exists as an equilibrium iff $\alpha_\nu>1$ and is stable above a threshold set by the largest entry of α.

Two-timescale "reasoning" model (Eq. 7):
$$\tau_x\dot x=-x+M\,\mathrm{diag}(\alpha)\,M^\top\Psi(x),\qquad \tau_z\dot z=-z+\tfrac{\kappa}{\sqrt N}AM^\top\Psi(x),\qquad \alpha=z\odot z$$
$M=N^{-1/2}[\xi^1,\dots,\xi^P]$; $z\in\mathbb{R}^P$ slow saliency/reasoning variable ($\tau_z\gg\tau_x$); $A\in\mathbb{R}^{P\times P}$ "reasoning matrix" of allowed transitions between memory indices (circulant in the paper); $\kappa>0$ gain; $\Psi$ = HardTanh.

Slow reduction while sitting in memory ν (Eqs. 12–14): $\dot z_{\nu+1}=-z_{\nu+1}+\kappa$, $\dot z_\mu=-z_\mu$ otherwise; escape time $T=\log Z_0$; peak map
$$Z_{t+1}=\kappa\,(1-1/Z_t),\qquad Z_\pm=\tfrac{\kappa\pm\sqrt{\kappa^2-4\kappa}}{2}$$
Self-sustained periodic transitions iff $\kappa\ge4$ and $Z_0>Z_-$; period $\log Z_+$. Below κ=4, transitions weaken and activity collapses to 0.

## What it can do that earlier methods could not
- Analytically controlled sequential retrieval in an energy-based memory: clean jumps between stored patterns with predictable dwell times, versus mixed states and κ-sensitive, irregular escapes in the classical one-timescale (Kleinfeld) model (Fig. 2).
- Inputs gate which memories exist (landscape reshaping), not just where the state starts — so the same network can be steered by external drive or run autonomously.
- Explicit bifurcation conditions (gain threshold, collapse regime) instead of numerical evidence only.

## Compute at inference
Small ODE system: per Euler step $O(NP)$ for $M^\top\Psi(x)$ and $M(\alpha\odot\cdot)$, plus $O(P^2)$ for $A$ (sparse/circulant: $O(P)$). With N in the hundreds and P in the tens, far below 1 ms per step. Recurrent, constant memory; no learning at test time in this paper (memories and A are given).

## Relevance here
- Rich internal state: a direct template for affective episodes as a sequence of attractor states (e.g. calm → tension → release) with dwell times set by a slow variable; the partner's input can modulate α to hold, skip or reverse an episode. Mood ≈ slow z; emotion ≈ which fast attractor is occupied.
- The gain threshold κ=4 gives a crisp mechanism for "stuck" versus "flowing" regimes (below threshold the sequence dies out; one could tie κ to arousal).
- Reading the partner: a second copy driven by the partner's signals could replay their likely next state in the agent's own attractor repertoire.
- Caveats: theory with hand-set memories and circulant transitions; no learning rule for A or the memories here; HardTanh-specific threshold.
