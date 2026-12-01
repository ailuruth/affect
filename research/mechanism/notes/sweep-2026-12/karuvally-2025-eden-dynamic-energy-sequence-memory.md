# Karuvally, Lertsaroj, Sejnowski & Siegelmann 2025: "Exponential Dynamic Energy Network for High Capacity Sequence Memory"
Citation: Arjun Karuvally, Pichsinee Lertsaroj, Terrence J. Sejnowski, Hava T. Siegelmann. "Exponential Dynamic Energy Network for High Capacity Sequence Memory" (EDEN). arXiv:2510.24965, Oct 2025 (NeurIPS-format paper). Link: https://arxiv.org/abs/2510.24965
Read: arXiv v1 HTML, §2.1–2.4 (model, energy dynamics, escape time, capacity), §3–4; appendix headings.
Topic: 7, physics operations (energy/Hopfield dynamics with timescale separation) turned into network layers

## Idea in plain words
A modern Hopfield network (softmax over stored patterns) settles into one memory and stays there. EDEN adds a slow population s that is just a low-pass filtered copy of the fast state, and connects it asymmetrically: the slow trace of memory μ−1 pushes the fast state toward memory μ. While s catches up, the current memory is stable; once s has absorbed it, the energy landscape tilts and the state jumps to the next memory. So a fixed energy function on the fast timescale plus a slowly moving term yields a controlled sequence of discrete states, with a closed-form dwell (escape) time and exponential capacity in the number of feature neurons.

## Core equations
$$ \mathcal{T}_f\frac{dv_i}{dt} = \sum_{\mu=1}^P \xi_i^{(\mu)}\,\frac{\exp(h_\mu)}{\sum_\nu \exp(h_\nu)} - v_i,\qquad h_\mu = \alpha_s\sum_i \xi_i^{(\mu)}v_i + \alpha_c\sum_i \xi_i^{(\mu-1)}s_i,\qquad \mathcal{T}_d\frac{ds_i}{dt} = v_i - s_i $$
- $v\in\mathbb{R}^N$ fast feature neurons; $h\in\mathbb{R}^P$ hidden (one per stored memory, instantaneous softmax); $s\in\mathbb{R}^N$ slow delay neurons; $\xi^{(\mu)}\in\{\pm1\}^N$ stored patterns arranged in a cycle $\mu-1\to\mu$; $\alpha_s$ self (stabilizing) strength, $\alpha_c$ cross (transition) strength; $\mathcal{T}_f\ll\mathcal{T}_d$ time constants.

Fast-timescale energy and its change:
$$ E(v) = \sum_i\frac{v_i^2}{2} - \frac{1}{\alpha_s}\log\sum_\mu\exp\Big(\alpha_s\sum_i\xi_i^{(\mu)}v_i + \alpha_c\sum_i\xi_i^{(\mu-1)}s_i\Big) $$
$$ \frac{dE}{dt} = -\mathcal{T}_f\sum_i\Big(\frac{dv_i}{dt}\Big)^2 - \frac{\alpha_c}{\alpha_s}\sum_{i,\mu}\mathrm{softmax}(h)_\mu\,\xi_i^{(\mu-1)}\frac{ds_i}{dt} $$
Average escape (dwell) time:
$$ \langle t_e\rangle = -\frac{\mathcal{T}_d}{\mathcal{T}_f}\ln\Big(1-\sqrt{\alpha_s/\alpha_c}\Big) $$
static memories (no transitions) when $\alpha_s/\alpha_c>1$, sequential transitions when $\alpha_s/\alpha_c<1$.

## What it can do that earlier methods could not
- Unifies static attractor memory and sequence generation in one energy framework with an analytic dwell time; earlier multi-timescale sequence Hopfield models (linear interactions, sign nonlinearity) have linear capacity O(N), EDEN reaches O(γ^N) with γ>2 at the phase boundary.
- The ratio α_s/α_c is a single knob between "stay in this state" and "move on", with a sharp phase transition; dwell time scales linearly with the slow time constant.
- Activity of the slow units resembles time/ramping cells reported in human episodic memory.

## Compute at inference
Per Euler step: O(NP) for overlaps and pattern readout (P stored states) plus O(N) for the slow trace. With a handful of internal "mood" or "episode" patterns (P ≤ 100, N ≤ 256) this is ~25k MACs per step. Recurrent, constant memory, no test-time backprop; the patterns are stored, not trained, in the paper.

## Relevance here
- Rich internal state with discrete, persistent episodes: a principled mechanism for mood/emotion episodes that hold for a controllable time and then hand over to a next state (e.g. distress → protest → recovery), with dwell time set analytically by T_d and α_s/α_c; modulating α_s/α_c by context (partner presence, soothing) changes how long a state lasts, a direct handle on emotional inertia.
- The asymmetric slow-trace term is a general recipe for adding "fatigue/adaptation that drives transitions" to any Hopfield-style state.
- Caveat: transitions follow a fixed stored cycle; branching sequences and learning the patterns online are not addressed; capacity results are for random ±1 patterns.
