# Jiang, Chebotar et al. 2026: "RoboTTT: Context Scaling for Robot Policies"
Citation: Yunfan Jiang, Yevgen Chebotar, Ruijie Zheng, Fengyuan Hu, Yunhao Ge, Jimmy Wu, Tianyuan Dai, Scott Reed, Li Fei-Fei, Yuke Zhu, Linxi "Jim" Fan (NVIDIA; Stanford; UT Austin). "RoboTTT: Context Scaling for Robot Policies." arXiv:2607.15275, submitted 2026-07-16. Project: research.nvidia.com/labs/gear/robottt. Link: https://arxiv.org/abs/2607.15275
Read: arXiv HTML: abstract, §1, §2 (TTT mechanism, robot sequence models), §3.1–3.4 (architecture, tanh gating, sequence training eq. 4, one-shot imitation, DAgger Distillation, implementation), first part of §4 (main results), §6 limitations opening, App. A.3 (deployment). Remaining ablations not read.
Topic: 2 — Fast weights and test-time training (learning while running)

## Idea in plain words
A pretrained vision-language-action robot policy (GR00T N1.7) normally sees only the current step. RoboTTT adds a TTT layer after the attention layers in each of the 16 layers of its diffusion action head. Attention looks within one timestep; the TTT layers carry information across timesteps by gradient-updating a small two-layer MLP per layer at every step. The episode history (up to 8K timesteps, about 5 minutes at 30 Hz) thus lives in fast weights, and latency does not grow. Training runs the inner updates over whole trajectories and meta-learns the initial fast weights and projections. The most interesting training trick is "DAgger Distillation". In rollouts where a human intervened to correct the robot, *all* executed actions (the robot's mistakes and the human's corrections) are written into the fast weights, but the training loss is applied only to the human corrections. The fast-weight dynamics thereby learn the mapping "after this kind of failure, do this correction", and at deployment the robot corrects itself in-context, with its own corrections entering memory in turn.

## Core equations
Fast-weight update and apply at each timestep:
$$W_t\leftarrow W_{t-1}-\eta\,\nabla_W\mathcal{L}_{\mathrm{FW}}\big(f_{W_{t-1}}(K_t),V_t\big),\qquad \mathcal{L}_{\mathrm{FW}}(\hat v,v)=\|\hat v-v\|^2,\qquad O_t=f_{W_t}(Q_t)$$
- $f_W$: two-layer MLP with fast weights $W$; $Q_t,K_t,V_t$: projections ($\theta_Q,\theta_K,\theta_V$) of the timestep-$t$ tokens (16 register tokens, proprioception token, noised action tokens; vision-language tokens are not passed through TTT, for cost); $\eta$: learnable rate.

Gated insertion into the pretrained policy:
$$O=\tanh(\alpha)\odot O_{\mathrm{TTT}}+O_{\mathrm{attn}},\qquad \alpha\in\mathbb{R}^d,\ \alpha_0=0.001$$

Sequence (meta-)training loss over a trajectory:
$$\mathcal{L}_{\mathrm{fm}}(\xi;W_0)=\frac{1}{T}\sum_{t=1}^{T}\ell_t\big((l,o_t,q_t,A_t);W_{t-1}\big)$$
- $\xi$: trajectory of language $l$, images $o_t$, proprioception $q_t$, action chunks $A_t$; $\ell_t$: per-step flow-matching loss; gradients of gradients flow into $W_0$ and the projections. Trained with truncated BPTT and per-chunk independent noise levels ("sequence action forcing").

DAgger Distillation (as described; my notation): fast weights are updated on every executed chunk $A_t\in\{A^{\mathrm R}_t,A^{\mathrm H}_t\}$, while the loss is masked, $\frac{1}{|\mathcal{H}|}\sum_{t\in\mathcal{H}}\ell_t$, with $\mathcal{H}$ = timesteps with human corrections $A^{\mathrm H}_t$.

## What it can do that earlier methods could not
- Context of 8K timesteps (≈5 min at 30 Hz), three orders of magnitude beyond current robot foundation models, at constant inference cost.
- Assembly tasks: mean task completion 79% vs 42% (single-step GR00T N1.7) and 56% for the same model with Gated DeltaNet layers instead of TTT. On a 5-minute, 10-stage task, 2/10 full successes where no baseline ever completes. It tracks task stage where visually similar stages confuse baselines.
- One-shot imitation from a single in-context human video: 6/10 successes, while baselines fail entirely. Under perturbations: 83% vs 53% for the best short-context baseline. DAgger Distillation: 36% better than the same model not trained for in-context improvement. Pretraining at 8K context gives 63% higher completion than 1K pretraining (context length as a scaling axis).
- Runs at 30 Hz control on one RTX 5090.

## Compute at inference
- Per timestep: forward + analytic gradient step of a two-layer MLP per TTT layer (16 layers), over ~16+ tokens. Constant memory and latency in history length. State = the fast MLP weights of 16 layers.
- Training is expensive (30K steps on 16 GB200 for 8K-context pretraining; the authors list growing training cost with context as a limitation).

## Relevance here
- Learning by living: DAgger Distillation is a directly transferable recipe for *learning from the partner's corrections in-context*. Write everything that happened (own attempts and the partner's reactions) into fast weights, but train the outer loop to predict only the "good" responses (e.g. moments the partner signalled repair or approval). The fast weights then learn a failure→repair mapping that keeps working after deployment without labels.
- Rich internal state over minutes at 30 Hz with constant cost on a single consumer GPU: a feasibility data point for a 10 Hz affective state with a fast-weight memory of the whole conversation.
- Within-episode only (fast weights start from $W_0$ each episode). Cross-episode persistence is not addressed; combine with a slow learner (see the sft-JEPA note).
