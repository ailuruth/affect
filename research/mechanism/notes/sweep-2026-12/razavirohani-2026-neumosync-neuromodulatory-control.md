# Razavi Rohani et al. 2026: "NeuMoSync: End-to-End Neuromodulatory Control for Plasticity and Adaptability in Continual Learning"
Citation: Seyed Roozbeh Razavi Rohani, Khashayar Khajavi, Wesley Chung, Mandana Samiei, Mo Chen. "NeuMoSync: End-to-End Neuromodulatory Control for Plasticity and Adaptability in Continual Learning." arXiv:2608.04358v1 (5 Aug 2026). Link: https://arxiv.org/abs/2608.04358
Read: arXiv v1 HTML §2 (method, Eqs. 1–3), §3.1–3.4 (setting I, ablations incl. Table 2), §3.7 (scaling), App. C.6 (runtime table). Other appendices not read.
Topic: 6 — interoception, homeostasis, allostasis, neuromodulation, active inference (learned neuromodulators gating plasticity and gain)

## Idea in plain words
Every neuron of an ordinary network gets a small descriptor: a learnable vector, its position (layer, index), and an exponential moving average of its recent activity. A single shared controller (a one-layer, two-head transformer that treats neurons as tokens, together with the current input) reads all descriptors and emits four numbers per neuron for this input: how much of the fast, freshly trained weights to use, how much of a slow EMA copy of those weights to use, the negative slope of the neuron's activation, and an additive offset. Everything — main network and controller — is trained by ordinary backprop on the task loss, with no task boundaries and no meta-learning loop. The controller learns to coordinate neurons globally; the ablations show that a per-neuron (non-shared) controller fails, and that the shared-parameter inductive bias (transformer or 1-D conv over neurons) is what matters.

## Core equations
Per neuron $i$ with input vector $z^i$ (Eqs. 1–3 and summary):
$$w^i=\alpha^i_{\mathrm{SM}}\,\theta^i+\alpha^i_{\mathrm{WC}}\,\phi^i,\qquad \phi\leftarrow\beta\phi+(1-\beta)\theta$$
$$\mathrm{output}^i=f_{\alpha^i_{\mathrm{AL}}}\!\big((w^i)^\top z^i\big)+\alpha^i_{\mathrm{ARM}},\qquad f_{\alpha}(x)=\begin{cases}x&x\ge0\\ \alpha x&x<0\end{cases}$$
$$(\alpha^i_{\mathrm{SM}},\alpha^i_{\mathrm{WC}},\alpha^i_{\mathrm{AL}},\alpha^i_{\mathrm{ARM}})_{i=1}^n=\mathrm{NeuroSync}\big(x,\{[\,e_i;\ \mathrm{pos}_i;\ \mathrm{EMA}(\mathrm{act}_i)\,]\}_{i=1}^n\big)$$
$\theta^i$ fast ("main network") weights of neuron $i$, trained by SGD/Adam; $\phi^i$ slow consolidated copy (EMA, $\beta=0.999$); $\alpha_{\mathrm{SM}}$ synaptic modulation, $\alpha_{\mathrm{WC}}$ weight-consolidation mix, $\alpha_{\mathrm{AL}}$ adaptive-linearity slope, $\alpha_{\mathrm{ARM}}$ additive offset; $e_i$ learnable neuron feature (dimension 4); $x$ current input. Gradients flow through the α's into the controller, so the controller also shapes how strongly each neuron's fast weights get updated (the gradient on $\theta^i$ is scaled by $\alpha^i_{\mathrm{SM}}$).

## What it can do that earlier methods could not
- Preserves and *raises* plasticity over long task sequences where reset- and regularisation-based fixes (Continual Backprop, ReDo, Hare & Tortoise, L2Init, LayerNorm, CReLU, per-neuron PReLU) only stop the decline: largest margins on random-label MNIST/CIFAR-10, i.e. it learns to memorise new associations faster over tasks ("learning to memorise" without a meta-objective).
- Ablation (Table 2, random-label CIFAR-10, accuracy averaged over the last 10% / all tasks): transformer controller 69.3 / 64.7, 1-D-conv controller 70.0 / 63.3, non-shared MLP controller 48.5 / 47.5, plain ViT classifier 47.2 / 60.4. Removing $\alpha_{\mathrm{SM}}$ hurts most; making the α's learnable but input-independent also hurts. Emergent behaviour: $|\alpha_{\mathrm{SM}}|$ drops at task switches as the loss spikes, and two neuron groups separate by their $\alpha_{\mathrm{WC}}$/$\alpha_{\mathrm{SM}}$ magnitudes (§3.5).
- Scales via a sparse controller that samples 1–10% of neurons per input and broadcasts by cross-attention (ResNet-18/50).

## Compute at inference
Forward pass 10.95 ms vs 5.00 ms for the bare 2×100 MLP and 16.14 vs 6.21 ms for the small CNN (batch 16, RTX 3080) — roughly 2–2.5× the forward cost of a small network, controller 5–8% of parameters. Controller attention is quadratic in the number of modulated neurons (sparse variant reduces this). Needs the fast and slow weight copies (2× weight memory). No test-time backprop is needed for inference; the method's point is continual training.

## Relevance here
- Learning by living: a concrete, end-to-end trainable "neuromodulatory system": a global controller reading every unit's activity history and setting per-unit gain/slope/offset and the fast-vs-consolidated weight mix. That is a direct candidate for keeping an online-learning partner model plastic over months without task boundaries.
- Rich internal state: the per-neuron EMA activity statistics are a homeostatic "interoception of the network itself"; an affect state could be one more input to the controller, so mood would modulate which neurons are plastic.
- Caveats: supervised image benchmarks; cost of modulating every neuron is significant for big models; the α's are input-dependent but not themselves recurrent, so the slow state lives only in the EMAs.
