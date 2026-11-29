# Miconi, Rawal, Clune & Stanley 2019: Backpropamine (a network-computed neuromodulator gates its own Hebbian plasticity; meta-learned by gradient)

T. Miconi, A. Rawal, J. Clune, K. O. Stanley. "Backpropamine: training self-modifying neural networks with differentiable neuromodulated plasticity." *ICLR* 2019. arXiv 2002.10585v1 (24 Feb 2020).

**What I read (2026-11-29):** the arXiv PDF via text extraction, in full: §§1–5 and Appendices A.1–A.5 (plastic LSTMs, language-model details, the large model, the neuromodulator dynamics, the fixed-cue control). Figures through captions and text only.

## The exact object

Base (from differentiable plasticity): x_j(t) = σ(Σ_i (w_ij + α_ij Hebb_ij(t)) x_i(t−1)), with Hebb clipped to [−1, 1] and reset to 0 at the start of every episode.

**Simple neuromodulation (Eq. 3):** the learning rate becomes a signal the network computes:

  Hebb_ij(t+1) = Clip( Hebb_ij(t) + M(t) x_i(t−1) x_j(t) ).

**Retroactive neuromodulation with eligibility traces (Eqs. 4–5):**

  Hebb_ij(t+1) = Clip( Hebb_ij(t) + M(t) E_ij(t) ),  E_ij(t+1) = (1 − η) E_ij(t) + η x_i(t−1) x_j(t).

Hebbian coincidences leave a decaying trace E, and only a later M(t) turns it into a weight change. M(t) can be negative.

- **What M(t) is.** "At present, it is simply a single scalar output of the network" (tanh), used directly in the RL tasks. In the language model it is passed through a meta-learned fan-out vector, one value per connection or per neuron. Its input is the hidden state, which receives everything the network receives.
- **Inner loop:** activity, E and Hebb change. M is computed by the network at each step.
- **Outer loop:** w, α, η, the weights computing M, and the fan-out vector, trained by gradient. In RL the outer loss is A2C on episode reward, and **the previous reward is an input to the network**, following Wang et al. 2016.

## Key results (their numbers)

- **Cue–reward association** (4 random 20-bit cues per episode, about 15 trials in 200 steps, reward ±1): both modulated variants learn the task; non-modulated plastic and non-plastic networks fail (10 runs, curves only). Control (A.5): with 4 *fixed* 4-bit cues, non-modulated plasticity also learns, more slowly. The authors conclude that modulation matters most when **arbitrary high-dimensional cues must be memorised together with their value**.
- **Maze:** modulated beats non-modulated plasticity (Wilcoxon p < 0.05 at marked points; 9 runs).
- **Penn Treebank test perplexity** (parameter counts matched, 16 runs, mean ± 95 % CI): LSTM 104.26 ± 0.22; plus plasticity 103.80 ± 0.25; plus simple modulation 102.65 ± 0.30; plus retroactive modulation 102.48 ± 0.28 (retroactive vs simple p = 0.066). Large model (5 runs, median): 62.48 → 61.44.
- **What M learns to do (A.4):** "rich, complex dynamics that vary greatly between runs". In one run M goes negative after positive reward and positive after negative reward; in another it does the opposite. A common pattern is a negative pulse right after reward is perceived. The signal's *meaning is not fixed by the design*; each trained network gives it its own.
- §5 lists as future work: several neuromodulators with their own inputs and outputs, and letting the system "determine its own arbitrary weight-modification scheme, which might make use of any signal it can compute (reward predictions, surprise, saliency, etc.)".

## What it offers here

- **What the affective state is.** This is the closest existing object to "emotion as the agent's control of its own learning". A few broadcast scalars M_k(t), computed by the network from its own state, set the sign and size of the network's own weight changes, via eligibility traces, and carry no assigned meaning. A.4's run-to-run sign differences are what "no labels, no named variables" would look like: what each modulator is depends only on what it does.
- **Emotion as structure in a self-modifying system.** In this reading the state has two parts. One is fast: activity and the eligibility traces (what is *eligible* to be learned). The other is slow: the plastic weights (what has been learned). M is the control between them. An "emotion" would be a region of (activity, M) space with a characteristic *effect on future learning*: which traces get consolidated, with what sign. The paper never analyses this structure; A.4 only plots M.
- **Learning by living from little data.** This is real but short: about 15 trials per lifetime, one-shot reward association with novel cues. Everything resets every episode. Nothing in the paper tests learning across many lifetimes, forgetting, or horizons beyond the meta-training episode.
- **Principle 6, L4, L12: the central problem.** In backpropamine the third factor is not typed: M is a learned function of a hidden state that receives every input, reward included. Put the partner's face, smiles or attention anywhere in the input, and the outer loop is free to route them into M, the credit signal. It will do so whenever that lowers the outer loss. The rule is not hand-coded to read his smile, but it can *learn* to, and nothing in the method prevents it. To respect Principle 6 and L4, M's inputs must be restricted *by construction*: an input mask on the modulator network, not a learned tendency to ignore. The allowed inputs would be the agent's own body and drive variables (only those not driven by his attention) and T-typed events. The outer loss must also contain no approval term. Even then, L11's closed loop remains: his face → the agent's display → his words (T) → M.

## Limits

- Tasks are toy RL and one language model; the perplexity gains are about 1.7 points (1.6 %).
- One scalar modulator per layer at most; the paper's authors themselves call for several.
- No forgetting, consolidation or multi-episode test. The trace resets every episode.
- Their A2C outer loop *is* reward maximisation, and reward is an inner-loop input. The project's outer loss would have to be something else (self-prediction, homeostasis).

## Relation to repo notes

- **foundations/sketches/critique-fast-weights.md:** that sketch's write gate λ_t = σ(wᵀ[‖ε‖, ‖Δb‖]) is a hand-chosen third factor, which the critique mapped to Titans' θ_t and neoHebbian three-factor rules. Backpropamine is the *learned* version of the same gate. The critique's verdict ("emotion = the write" is a readout) applies to any design that only names M "emotion".
- **sun-2024-test-time-training-layers.md:** TTT's η(x_t) is an input-dependent learning rate of the same kind. TTT picks the inner loss; backpropamine leaves the rule Hebbian and learns its gate.
- **marder-2012-neuromodulation-switches-circuits.md:** Marder's modulators reconfigure which circuit exists. Backpropamine's modulators only scale learning. Combining the two (modulators that set both the configuration and the plasticity) is not in either source.
- **candidates/sketch-neuromodulation.md:** there the modulators set time constants and gains (activity). Here they set learning. These are different slots for the same broadcast variables.
- **mechanism/notes/eldar-niv-2015-mood-instability-feedback.md:** a one-parameter human analogue, in which mood scales perceived reward and so the update.

## Verdict

**Adopt as the closest prior work** for the direction "emotion as control of one's own learning". It already has broadcast, network-computed, unnamed modulators that gate eligibility traces into weight changes, meta-learned by gradient. A candidate built on it must state a capability beyond this. Its open flank for this project is that the third factor is untyped and the outer loop is reward.
