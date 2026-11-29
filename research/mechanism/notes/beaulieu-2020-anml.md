# Beaulieu et al. 2020: Learning to continually learn (ANML: a meta-learned neuromodulatory network gates activations, and so plasticity)

S. Beaulieu, L. Frati, T. Miconi, J. Lehman, K. O. Stanley, J. Clune, N. Cheney. "Learning to Continually Learn." *ECAI* 2020. arXiv 2002.09571v2 (4 Mar 2020). Code: github.com/uvm-neurobotics-lab/ANML.

**What I read (2026-11-29):** the arXiv v2 PDF via text extraction: the main text in full (§§1–6, Algorithms 1–2, all figure captions). **Not read:** the supplementary figures S7–S9 that the text cites (multi-epoch results, fine-tuning more layers, per-class chance tests); only the numbers stated in the main text are used.

## The exact object

- **Two parallel networks.** A **prediction network (PLN)**: 3 conv layers with batchnorm, then a fully connected layer. A **neuromodulatory (NM) network** of the same shape, whose last layer has the size of the PLN's final latent. The NM output passes through a sigmoid, so it is in [0, 1] and can only *suppress*. It multiplies the PLN's latent element-wise before the PLN's last layer: **selective activation**. Because gradients through a suppressed unit are scaled down, this also gives **selective plasticity**.
- **The gate is a function of the current input** (the image), not of a task label and not of an internal affective state.
- **Inner loop (meta-train training):** 20 SGD steps on the PLN, for one Omniglot class (20 images). The NM weights do not change in the inner loop.
- **Outer loop:** the OML meta-loss (the 20 images just learned, plus a "remember set" of 64 instances from all meta-training classes), backpropagated through the 20 steps to the PLN initialisation **and** the NM weights. Adam; 20,000 outer iterations; the output weights for the coming class are re-initialised in each inner copy.
- **Meta-test:** NM frozen; only the PLN's final layer learns. 600 unseen classes, 15 images each, in sequence, one pass: **9,000 SGD updates**.

## Key results (their numbers)

- **Held-out test accuracy after 600 sequential classes:** ANML **63.8 %**; OML 18.2 %; OML with one-layer fine-tuning 44.2 %. ANML is better at every trajectory length (p ≤ 2.58 × 10⁻¹²). It is above chance on 99.3 % of classes.
- **Against i.i.d. oracles:** ANML-Oracle 71 %. **Relative drop from i.i.d. to sequential:** Scratch 99 %, Pretrain 99 %, OML 70.32 %, OML-OLFT 27.2 %, **ANML 10 %**. Sequential ANML beats the i.i.d. oracles of every other method. After 20 i.i.d. epochs: ANML 75.37 %, Scratch 61.8 %, Pretrain 48.66 %.
- **What the gate does:** before the gate, 52.77 % of latent units are active; after it, 5.9 % (OML's sparse code: 3.89 %). There are no dead units.
  - The NM output alone separates unseen classes: KNN accuracy 70.9 % against 24.3 % for a random network of the same shape.
  - The gate improves class separability of the PLN latent: KNN accuracy 81.1 % after gating against 57 % before.
- **The authors' central argument:** modulating *learning rates* is not enough, "because there can still be interference between the tasks during the forward pass". Modulating activations controls both the forward and the backward interference.
- Per-synapse gating was "competitive" but too large in parameters; indirect encoding (HyperNEAT) is suggested.

## What it offers here

- **What the affective state is.** ANML is the cleanest existing demonstration that a meta-learned modulatory signal should gate **which part of the network is active and learns**, not only how fast. Translated into "emotion as control of one's own learning", this is a specific claim: an affective state works like an ANML gate keyed on the agent's own state. It selects which sub-network is in use and therefore which weights are written. That is a mechanistic form of state-dependent (mood-congruent) memory: what is learned in one state is stored where another state does not overwrite it, and is retrieved by re-entering the state (faul-labar-2023-mood-congruent-memory.md).
- **Emotion as structure in a self-modifying system.** In ANML the gate pattern clusters by input type (KNN 70.9 %). If the gate were driven by the agent's own state, the *partition of the network into state-specific learners* would be structure that emerges from meta-learning, with no labels. Emotions would then be the clusters of gate patterns, each with its own plastic sub-network and its own learning history. ANML itself keys on the input, so this is an extrapolation, not a result.
- **Learning by living from little data.** 15 examples per class, one pass, 9,000 updates with 10 % forgetting relative to i.i.d. This is the longest anti-forgetting horizon in the sources read here, still far below months of living. It is supervised.
- **Principle 6, L4, L12.** Decisive point: **ANML's gate reads the current input**. In the project, if the gate's input includes his face, his face decides *which weights are written*. That is exactly what L4 forbids ("no write … weight may read his face"). A project version must key the gate only on the agent's own body and drive state and on T-typed events. Then two of ANML's properties become open questions: its class separability came *from the input*, and a gate on own state would have to find separability in a lower-information signal. The gate is suppress-only ([0, 1]), which suits the project's attenuate-only habit (the ledger's rule (L)).

## Limits

- One gated layer; Omniglot only; supervised labels at each step.
- The remember set samples from all meta-training classes, including ones not yet seen, as in OML.
- Supplementary results not read.

## Relation to repo notes

- **javed-white-2019-oml.md:** same protocol; ANML adds the gate, and the gate is what gives the jump from 18.2 % to 63.8 %.
- **marder-2012-neuromodulation-switches-circuits.md:** Marder's modulators choose which neurons belong to which circuit. ANML is a learned, differentiable version of that partition selection, with plasticity following the partition. This is the strongest link between the two literatures found in this round.
- **ewc-si-2017-weight-importance.md:** EWC's Atari agent (per-context gains and biases with an inferred context) is the hand-designed relative. ANML learns the context and the gating together.
- **faul-labar-2023-mood-congruent-memory.md:** mood-congruent encoding and retrieval is what a state-keyed ANML gate would produce.
- **miconi-2019-backpropamine.md:** backpropamine modulates the learning rate; ANML argues that this alone leaves forward interference. A design could do both.

## Verdict

**Adopt as the second closest prior work** (after Backpropamine): a meta-learned modulator that partitions a network into selectively active, selectively plastic parts. The direction's possible new element would be keying that gate on the agent's own (body and drive) state, not on the input. That makes the affective state the index of *where* learning goes, with his face excluded by typing. Whether a state-keyed gate keeps ANML's anti-forgetting is untested.
