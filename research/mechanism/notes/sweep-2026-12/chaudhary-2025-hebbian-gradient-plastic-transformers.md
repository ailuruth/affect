# Chaudhary 2025: "Enabling Robust In-Context Memory and Rapid Task Adaptation in Transformers with Hebbian and Gradient-Based Plasticity"
Citation: Siddharth Chaudhary. "Enabling Robust In-Context Memory and Rapid Task Adaptation in Transformers with Hebbian and Gradient-Based Plasticity." arXiv:2510.21908 (v2), submitted 2025-10-24. Link: https://arxiv.org/abs/2510.21908
Read: arXiv HTML v2: §2 (related work incl. relation to TTT), §3 (framework, Alg. 1, Hebbian and gradient rules, eqs. 1–7, overhead), §4.1–4.8 (protocol, all task tables, ablations, taxonomy). The rules are taken from Duan et al. 2023 (plastic RNNs, ICLR 2023), which I did not read; it is not in the repo.
Topic: 2 — Fast weights and test-time training (learning while running)

## Idea in plain words
A small decoder-only transformer gets fast weights added to its feed-forward layers. They start at zero for each sequence and change at every step by one of two local rules, both gated by a learned scalar "neuromodulation" signal that the network computes itself. The Hebbian rule adds the outer product of the layer's input and output activity. The gradient rule takes a step on an internal loss built from the network's own outputs and an auxiliary output head. Slow weights, per-connection learning rates and the modulation head are meta-trained across sequences, so the network learns *when* and *where* to be plastic. The study is small (synthetic tasks plus 5-way 1-shot classification, three seeds each) but gives a clear qualitative finding about gating.

## Core equations
Effective weights (slow + fast):
$$W_l(t)=\tilde W_l+w_l(t),\qquad w_l(0)=0\ \text{at the start of each sequence}$$
- $\tilde W_l$: meta-trained static weights of plastic FFN layer $l$; $w_l(t)$: fast weights.

Neuromodulated Hebbian rule (with built-in decay):
$$w_l(t+1)=\big(1-\eta(t)\big)w_l(t)+\eta(t)\,\alpha_l\circ\big(p_l(t)\,q_l(t)^\top\big)$$
- $p_l,q_l$: pre- and post-synaptic activity (layer input and output); $\alpha_l$: learned per-connection plasticity rates; $\circ$: elementwise product.

Global modulation signal (computed by the network, norm-clipped):
$$\eta(t)=\eta_0\,\sigma(\tilde\eta_t)\cdot\min\!\Big(1,\frac{\text{max\_norm}}{\|\delta_t\|_2}\Big),\qquad \delta_t=\mathrm{Concat}\big(\mathrm{Vec}(p_lq_l^\top)\,\big|\,l\in S\big)$$
- $\tilde\eta_t$: modulation logit emitted by the model at step $t$; $\eta_0$: scale hyperparameter; $S$: set of plastic layers.

Gradient-based plasticity on a self-generated loss:
$$L(t)=\frac{1}{d_o}\big\|W_{\mathrm{out}}^\top\,\mathrm{Concat}(y_t,\bar y_t,\tilde\eta_t)\big\|_2^2,\qquad w_l(t+1)=(1-\eta(t))w_l(t)+\eta(t)\,\alpha_l\circ\frac{\partial L(t)}{\partial w_l(t)}$$
- $y_t$: task output; $\bar y_t$: auxiliary output vector; $W_{\mathrm{out}}$: learned square projection. The sign/meaning of the internal "loss" is learned via the outer loop.

## What it can do that earlier methods could not
- Puts Miconi-style differentiable plasticity / backpropamine (already in the repo) inside transformer FFNs and compares the Hebbian and gradient rules head-to-head on the same tasks.
- Finding on gating: the learned Hebbian modulation is sparse and event-locked (mean $\eta\sim10^{-4}$, bursts around labelled support examples). The gradient rule keeps $\eta$ high ($\sim0.1$) all the time. Freezing Hebbian modulation ($\eta_0=0$) drops CIFAR-FS 1-shot accuracy from 0.319 to 0.296, the non-plastic level (0.289).
- Results (mean ± sd over 3 seeds): copying recall gradient 0.745, Hebbian 0.727, none 0.721. Few-shot regression query MSE 1.589 / 1.546 / 1.997. 5-way 1-shot CIFAR-FS 0.274 / 0.319 / 0.289; Omniglot 0.201 / 0.237 / 0.192. On the cue–reward task the non-plastic model was best (low-entropy episodes fit in static weights).
- Honest limit: the plastic *RNNs* of Duan et al. 2023 do much better on the same tasks (CIFAR-FS Hebbian 55.5% vs 31.9% here). The transformer results are weak in absolute terms.

## Compute at inference
- Recurrent, constant memory: fast-weight state equal in size to the plastic FFN matrices, $O(d_{\mathrm{ff}}d_{\mathrm{model}})$ per matrix. Hebbian update: one outer product + elementwise ops per step, no backprop. Gradient rule: a local gradient of a small internal loss with respect to the plastic layer, per step.
- The $(1-\eta)$ factor makes the fast weights decay at the same moments they learn: a built-in forgetting tied to modulation.

## Relevance here
- Rich internal state: a concrete case where a *self-generated, sparse modulation signal* decides when to write. That is close to an affect-like "salience" variable gating plasticity. The model learned to switch learning on only at informative events.
- Learning by living: Hebbian + learned gating was more robust under sparse supervision than dense gradient updates, consistent with not updating on every frame of a 10 Hz stream.
- Caveat: tiny scale, three seeds, many differences within one standard deviation. Treat it as a mechanism sketch, not evidence of performance. Fast weights reset per sequence (no long-term learning tested).
