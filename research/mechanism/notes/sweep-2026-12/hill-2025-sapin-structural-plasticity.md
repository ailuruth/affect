# Hill 2025: "Structural Plasticity as Active Inference: A Biologically-Inspired Architecture for Homeostatic Control"
Citation: Brennen A. Hill. "Structural Plasticity as Active Inference: A Biologically-Inspired Architecture for Homeostatic Control (SAPIN)." arXiv:2511.02241v4 (v1 4 Nov 2025; v4 10 Feb 2026). Link: https://arxiv.org/abs/2511.02241
Read: arXiv v4 HTML, Model Architecture, Algorithms 1–3, Experimental Protocol, Results in full.
Topic: 6 — interoception, homeostasis, allostasis, neuromodulation, active inference

## Idea in plain words
SAPIN is a 9×9 grid of "cells": 4 fixed input cells, 2 fixed output cells and 30 processing cells that can move. Each step a wave of activation spreads from the inputs, each cell sending tanh(V) to neighbours within Manhattan distance 2, weighted by a learned 4-direction strength vector; the next cell to fire is the one with the largest |V|, and the action is whichever output cell ends higher. Each processing cell keeps an expectation E of its own activation (a homeostatic set-point). Learning is purely local: E and the directional strengths move toward reducing the error V − E. Every 4 episodes, cells whose long-run average error exceeds a threshold physically move one grid step — toward the direction of their largest input if under-activated, away from it if over-activated. On CartPole it finds balancing policies without reward (punishment had no effect), but keeps forgetting them; freezing all plasticity at the first 500-step success gives 82% success over 100 later episodes.

## Core equations
Propagation (Algorithm 1; notation simplified):
$$\Delta V_{r}\mathrel{+}=\tanh(V_s)\,D(d_{sr})\,W_{\mathrm{ang}}(s,r),\qquad D(0,1,2,\ge3)=(1,\,0.75,\,0.25,\,0),\qquad W_{\mathrm{ang}}=s_s\cdot\big[\max(0,-\sin\theta),\max(0,\cos\theta),\max(0,\sin\theta),\max(0,-\cos\theta)\big]$$
$V_s$ activation of sender $s$; $d_{sr}$ Manhattan distance; $s_s\in[-1,1]^4$ sender's learned up/right/down/left strengths; $\theta$ angle from sender to receiver. Next firing cell $=\arg\max_{j\,\text{unfired}}|V_j|$.

Local "synaptic" update (Algorithm 2, η = 0.02):
$$\mathrm{err}_i=V_i-E_i,\qquad E_i\leftarrow E_i+\tfrac{\eta}{2}\mathrm{err}_i,\qquad s_i\leftarrow\mathrm{clip}\Big(s_i+\tfrac{\eta}{2}\,\frac{v_i}{\sum_d|v_{i,d}|}\,\mathrm{err}_i,\,-1,1\Big)$$
$v_i$ per-direction input received this wave.

Structural update (Algorithm 3), every macro-episode of $N$ steps:
$$D_i=\big|\bar V_i-E_i\big|,\quad \bar V_i=\tfrac1N\textstyle\sum V_i;\qquad \text{if }D_i\ge0.1:\ \text{move one cell along a direction drawn}\propto|\bar v_i|,\ \text{away if }\bar V_i>E_i,\ \text{toward otherwise}$$
(5% random direction; collisions block the move).

## What it can do that earlier methods could not
- Combines a per-unit homeostatic set-point with structural relocation driven by chronic set-point error, i.e. the network's topology is itself a slow homeostatic variable. Reports CartPole success often within 10 episodes without reward; locked networks 82% success.
- No comparison with any baseline learner is reported, the learning rule has no convergence guarantee, and the stable result requires switching learning off.

## Compute at inference
O(P²) pairwise sends per wave for P = 36 cells (small). No backprop; recurrent only through the slow STM accumulators. Not trained by gradient descent.

## Relevance here
- Weak for this project. The one transferable idea is two-timescale homeostasis per unit: a fast set-point error drives weight change, a slow average of the same error drives a structural change (here relocation; in a deep net, it could drive reallocation of capacity or reinitialisation, cf. continual-backprop style resets).
- The CartPole "reward-free" success shows only that predictable input coincides with the balanced state in that task; it does not transfer to a social setting where predictability is not the goal (dark-room problem, [repo: friston-thornton-clark-2012-dark-room.md]).
