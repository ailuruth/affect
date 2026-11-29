# Kirsch & Schmidhuber 2021: Meta learning backpropagation and improving it (VSML: every weight replaced by a tiny shared LSTM)

L. Kirsch, J. Schmidhuber. "Meta Learning Backpropagation And Improving It." *NeurIPS* 2021. arXiv 2012.14905v4 (13 Mar 2022). Code: louiskirsch.com/code/vsml.

**What I read (2026-11-29):** the arXiv v4 PDF via text extraction, in full: §§1–8, Appendix A (the equivalence derivation) and the experimental appendices (learning-algorithm cloning, meta-test curves, projection ablation, introspection, Omniglot, short-horizon bias, CNN variant, CIFAR-10, LSTM implementation, hyperparameters, meta-test algorithm, relations to other work). Bar-chart values in Figs. 7, 8, 13–15 did not survive extraction. The numbers below come from the text, or from the GPICL paper's Table 2, which re-reports VSML (kirsch-2022-gpicl.md).

## The exact object

- **Variable sharing.** Start from a Meta-RNN (an RNN that learns in its activations when its error is fed as input). Duplicate its state along two axes a, b, which play the role of a layer's inputs and outputs: s_ab ∈ ℝ^N, all sharing **one** set of parameters V_M. Connect the copies by messages (Eq. 4):

    s_abj ← σ( Σ_i s_abi W_ij + Σ_{a′,i} s_a′ai C_ij ).

  In the full version (Eq. 7) each sub-LSTM gets a forward message (the summed outputs of the layer below, i.e. activations) and a backward message (the error from above).
- **Three readings** of the same system: one RNN with a sparse, shared weight matrix (Eq. 5–6, Theorem 1); many RNNs passing messages; and an ordinary network whose every *weight* is the multi-dimensional state s_ab of a tiny LSTM. In the last reading, "weight" and "activation" are the same kind of thing.
- **Meta-variables vs learned variables.** V_M are the shared LSTM parameters: about 2,400. V_L are all the states: about 257,200. So |V_L| ≫ |V_M|, which the authors argue is what makes a learned learning algorithm general rather than task-specific. A plain Meta-RNN has |V_L| = O(N) and |V_M| = O(N²), and overfits.
- **Inner loop:** at each example, the input is fed forward as messages, the output error e = ∇_ŷ L is fed backward as messages, and the states update. No gradient is computed at meta-test time.
- **Outer loop:** V_M is trained to minimise the *sum* of online prediction losses over 500 examples starting from random states, which rewards learning early. The optimiser is ES (128 GPUs, population 1,024, σ = 0.05, Adam lr 0.025, 10k steps) or gradient descent.
- **Two uses:** (1) *cloning*: train V_M so the states implement y = tanh(x)w + b and the backprop update of w, b. (2) *Meta-learning from scratch*: no backprop prior.

## Key results (their numbers)

- **Cloned backprop, running purely forward:** 87 % (deep) and 90 % (shallow) test accuracy on MNIST; 76 % and 80 % on Fashion-MNIST, out of distribution. Regular SGD is still better; cloning errors accumulate in depth.
- **Meta-learned from scratch** (one layer, N = 16, 2 ticks per input): learns faster than online SGD and Adam over the first examples, and generalises from MNIST to Fashion-MNIST. A Meta-RNN of similar size "heavily overfits". Re-reported in GPICL Table 2, after 99 examples (meta-trained on augmented MNIST): MNIST 79.04 %, Fashion-MNIST 68.49 %, KMNIST 54.69 %, Random 100 %, CIFAR-10 24.09 %, SVHN 17.45 %; online SGD 70.31 / 50.78 / 37.89 / 100 / 14.84 / 10.16 %.
- **Invariance:** robust to unseen numbers of classes, unseen input sizes, shuffled inputs and random projections of the input. The authors read the random-projection result as having learned an algorithm, "beyond transferring learned representations".
- **How it learns (introspection, Fig. 9):** "almost all failed predictions are followed by the correct prediction with high certainty". It is **fast association**, qualitatively unlike SGD, which needs many steps.
- **Short-horizon bias (appendix, Fig. 19):** meta-trained over 500 examples, VSML is faster early but flattens out, and SGD overtakes it within 12,000 examples. The authors also note "premature convergence of the solution at meta test time".
- Cost is O(W N²) for W weights. Meta-optimisation has local minima; ES worked over longer horizons than backprop through the inner loop.

## What it offers here

- **What the affective state is.** VSML removes the distinction the direction relies on. If each "weight" is the state of a small shared recurrent unit, the plastic weights *are* a rich learned state, and the learning rule *is* the state's dynamics. "Emotion as structure in the state" and "emotion as control of learning" become the same claim. That is helpful conceptually. It is also a warning: "the state controls its own learning" is not a new mechanism class, because VSML (and any Meta-RNN) already does it, with no separate modulator.
- **Emotion as structure in a self-modifying system.** Each weight-unit's state s_ab ∈ ℝ^N has N − 1 dimensions beyond the scalar weight, and these carry learning progress, eligibility, confidence and the like, as V_M decides. A broadcast affective variable could be one extra message, the same for every sub-LSTM (a global third input next to the forward and backward messages). It would condition how every weight-unit updates. The paper has no such broadcast; its learning signal is the output error only.
- **Learning by living from little data.** Real, early: correct on the second presentation of a digit. It is limited by two things the project will hit:
  - the **short-horizon bias**: rules meta-trained on 500 steps stop improving beyond their horizon. Seamless conversations last minutes; living with one person lasts months;
  - generalisation needs a broad meta-training distribution and symmetries, given here by random projections and permutations.
- **Principle 6, L4, L12.** VSML's inner-loop signal is the **output error**, fed in as a message. In the project, the target whose error drives learning is the safety-critical choice. If the error is on predicting *his* face, the system learns to predict him, and if the output drives the agent's face it becomes a copy. If the error is on the agent's own body and drives and on T-typed events, the inner learner learns "what my body does next given what has happened", which is the TTT reading in sun-2024-test-time-training-layers.md. The permutation invariance VSML builds in is relevant: a learner invariant to permutations of its inputs cannot single out his smile channel *by identity*. It still learns from its statistics.

## Limits

- Small problems (MNIST-scale, one layer); final accuracy below batched SGD; short-horizon bias; premature convergence at meta-test.
- The supervised setting gives a clean error signal. The project has none, and RL is named as future work.
- Expensive (a sub-LSTM per weight).

## Relation to repo notes

- **irie-kirsch-2022-self-referential-weight-matrix.md:** the same group, the same thesis (self-modification without a fixed meta-level). That note's verdict was "recombination", because SRWM matches a memory RNN in function class. VSML says the same of itself: it is "a single Meta RNN with a sparse shared weight matrix" (interpretation A).
- **sun-2024-test-time-training-layers.md:** TTT fixes the rule as a gradient step and learns the views. VSML learns the rule entirely.
- **ewc-si-2017-weight-importance.md:** per-weight states could hold SI-style importance. VSML lets V_M decide what each weight remembers about its own history.
- **mcclelland-1995-complementary-learning-systems.md:** VSML's fast association plus a slower store is a CLS split that the paper does not have. The short-horizon bias is an argument for adding one.

## Verdict

**Watch (reframing, not a mechanism for affect).** It shows that a learned state can *be* the learner, generally. So "emotion as control of one's own learning" cannot claim novelty from the self-modification itself, only from *what controls it and what it is restricted to*. The short-horizon bias is a concrete risk for living with one person.
