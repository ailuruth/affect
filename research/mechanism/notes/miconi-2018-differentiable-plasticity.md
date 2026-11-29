# Miconi, Clune & Stanley 2018: Differentiable plasticity (per-synapse Hebbian plasticity, meta-learned by backpropagation)

T. Miconi, J. Clune, K. O. Stanley. "Differentiable plasticity: training plastic neural networks with backpropagation." *ICML* 2018, PMLR 80. arXiv 1804.02464v3 (31 Jul 2018). Code: github.com/uber-common/differentiable-plasticity.

**What I read (2026-11-29):** the arXiv v3 PDF via text extraction, in full: §§1–5 and Supplementary S1–S3 (code listing, image-task details, the analysis of the learned plasticity matrix). Figures read through captions and text only. Table 1 values were recoverable; the maze curves have no numbers in the text.

## The exact object

Every connection has a fixed part and a plastic part (Eqs. 1–2):

  x_j(t) = σ( Σ_i [ w_ij + α_ij · Hebb_ij(t) ] x_i(t−1) )
  Hebb_ij(t+1) = η x_i(t−1) x_j(t) + (1 − η) Hebb_ij(t)

or the Oja variant (Eq. 3), which holds memories without decay: Hebb_ij(t+1) = Hebb_ij(t) + η x_j(t)(x_i(t−1) − x_j(t) Hebb_ij(t)).

- **Inner loop (a "lifetime" = an episode):** only Hebb changes, starting from zero, by the fixed rule above. No gradient, no error signal.
- **Outer loop (between lifetimes):** gradient descent (Adam) on w, α (one per connection) and a single shared η, to minimise the loss over an episode, backpropagated through the whole episode.
- α sets *how plastic* each connection is and with which sign; η sets how fast. With α = 0 a connection is fixed; with w = 0 it is purely plastic.

## Key results (their numbers)

- **1,000-bit pattern completion** (5 patterns, each shown 3 times; a half-erased pattern to complete): 1,001 neurons, 2,004,002 trained parameters; bit error < 1 % within about 200 episodes (10 seeds).
- **Against non-plastic recurrent nets** (shrunk to 50-bit patterns, 2 per episode): a non-plastic RNN flatlines; an LSTM with 2,050 neurons solves it imperfectly after about 500,000 episodes; the plastic net with **51 neurons** reaches error < 0.01 within 2,000 episodes, "250 times faster than the LSTM".
- **Natural images** (CIFAR-10 greyscale, 3 images shown 3 times, half-image erased): reconstructs unseen images. Independent α per connection beats one shared α (the shared case is close to Ba et al.'s fast weights), so the *structure* of plasticity is useful. S3: the learned α matrix contains negative-plasticity bands that the authors read as an active "forgetting" of residual activity.
- **Omniglot 5-way 1-shot:** plasticity only in the final layer (64 × 5 = 320 added parameters on 111,426): 98.3 % ± 0.80 (median 98.5 % over 10 runs), comparable to MAML (98.7 %) and Matching Networks (98.1 %), below SNAIL (99.07 %).
- **Maze RL** (A2C meta-training, reward fed as an input): full plasticity beats no plasticity and beats uniform plasticity, which plateaus (15 runs; curves only).
- §5 names neuromodulation as the next step: "making η or α depend in part on the activity of some neurons".

## What it offers here

- **What the affective state could be.** Nothing affective in the paper. What it shows is narrower: a learned *pattern of plasticity* (α, with signs) is a real, trainable object, separate from the weights, and it carries structure that the outer loop finds useful (S3's forgetting bands). It is the substrate on which a modulator could act.
- **Emotion as structure in a self-modifying system.** Only as a precondition. Here plasticity is passive: the same rule runs everywhere at all times. There is no state that controls learning; that is Backpropamine (miconi-2019-backpropamine.md).
- **Learning by living from little data.** This is the paper's main contribution: memorising a few high-dimensional items from 3 presentations, and one-shot class association, with tiny networks. The lifetime is short (tens to hundreds of steps), and the Hebbian trace starts at zero every episode, so nothing is carried across lifetimes.
- **Principle 6, L4, L12.** The inner-loop rule here reads no reward at all: it is local pre × post activity. That is compatible with Principle 6 in type. The danger is content, not signal: a Hebbian trace between his-face units (pre) and own-display units (post) is a mirror map built by co-activation (keysers-gazzola-2014-hebbian-predictive-mirror.md). Any design using this must keep his face out of the presynaptic side of plastic synapses that reach the agent's displays (L2, L3).

## Limits

- Lifetimes are single episodes, and traces reset to zero; no long-horizon or forgetting tests.
- The tasks are memorisation and association, where plastic networks are known to do well (Hopfield); the authors say so.
- The RL result gives no numbers in the text.

## Relation to repo notes

- **sun-2024-test-time-training-layers.md, irie-kirsch-2022-self-referential-weight-matrix.md:** the same family (state as fast weights). Here the rule is fixed Hebbian and only its per-synapse gain is learned. In TTT the rule is a gradient step on a learned self-supervised loss, and in SRWM the network writes its own updates.
- **foundations/sketches/critique-fast-weights.md:** that critique classed Ba et al.'s fast weights as prior work. This paper adds trained, per-synapse plasticity on top of them.
- **ewc-si-2017-weight-importance.md:** α is a *meta-learned* per-synapse plasticity; EWC's Fisher stiffness is a *derived* one. They are the two ends of "who sets how plastic a synapse is".

## Verdict

**Watch (substrate).** It is the base layer of the direction under test, and it says nothing about affect. Its use is the evidence that the pattern of plasticity can be meta-learned and carries structure.
