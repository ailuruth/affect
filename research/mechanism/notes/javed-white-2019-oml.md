# Javed & White 2019: Meta-learning representations for continual learning (OML)

K. Javed, M. White. "Meta-Learning Representations for Continual Learning." *NeurIPS* 2019. arXiv 1905.12588v2 (30 Oct 2019). Code: github.com/khurramjaved96/mrcl.

**What I read (2026-11-29):** the arXiv v2 PDF via text extraction, in full: §§1–6, Tables 1–4, Algorithms 1–3 and Appendices A–C (relation to MAML, hyperparameters, representation figures, why an encoder rather than an initialisation). Curves through captions and text only.

## The exact object

- **Continual-learning prediction problem:** one stream of correlated (X_t, Y_t). The goal is low loss on the whole marginal after a *single pass* of online updates over a trajectory S_k of length k.
- **Model:** f_{W,θ}(X) = g_W(φ_θ(X)). φ_θ is a deep **representation learning network (RLN)**, meta-learned and then **frozen**. g_W is a **prediction learning network (PLN)**, learned online by plain SGD, one sample at a time.
- **OML meta-objective:** min_{W,θ} E_{T∼p(T)} E_{S∼p(S_k|T)} [ L_CLP( U(W, θ, S_k) ) ]. U is k sequential SGD steps on the PLN, one sample each. The loss is on the *whole* task distribution (a random batch, the "remember" set, plus the trajectory). Gradients go back through all k steps to θ and the PLN initialisation. For Omniglot the unroll is truncated to 5 steps at a time (Algorithm 3).
- **Inner loop:** online SGD on W only. **Outer loop:** θ and W₀. The rule is fixed (SGD); what is meta-learned is the *representation the rule acts on*.

## Key results (their numbers)

- **Incremental sine waves** (10 functions learned in sequence, 40 mini-batches of 8 each, 400 online steps): OML learns new functions "with a negligible increase in average MSE". Pre-training and a sparse-representation baseline (SR-NN) forget early functions.
- **Split-Omniglot, Table 2** (test accuracy; online learning on the representation):
  - one class per task, 50 tasks: Online 04.64 % (standard) → **64.72 %** (OML) vs 21.16 % (pre-training); EWC 05.08 → 64.44 %; MER 54.88 → 76.00 %; approximate IID 53.95 → 75.12 %;
  - five classes per task, 20 tasks: Online 01.40 → 55.32 % (pre-training 11.80 %).
  - On the OML representation, plain online SGD is competitive with rehearsal methods and outperforms all methods on other representations.
- **Emergent sparsity (Table 1):** OML 3.8 % instance sparsity with 0 % dead neurons; SR-NN (best) 15 % and 0.7 %; SR-NN (sparse) 4.9 % and 14 %; pre-training 38 % and 3 %. Sparsity was never asked for.
- An encoder is a better inductive bias than an initialisation (C.1, Fig. 9). Vanilla MAML with correlated trajectories "performed poorly for online learning".
- **Stated next step:** learn the representation online "by periodically optimiz[ing] the representation on a recent buffer of data", like a sleep phase. Also: meta-learn "a local learning rule … or an attention mechanism – by minimizing interference".

## What it offers here

- **What the affective state is.** Nothing directly. It contributes a precise view of what makes learning by living safe: a frozen, meta-learned representation on which fast learning is *sparse, so non-interfering*.
- **Emotion as structure in a self-modifying system.** Indirect. OML shows that an outer loop which directly penalises forgetting under online updates shapes the *substrate* so that each update touches few weights. If affect were to control learning, OML is the baseline it must beat: a fixed sparse code with no state-dependent control does most of the anti-forgetting work.
- **Learning by living from little data.** Relevant numbers: 15 training images per class, one pass, up to 200 classes. That is "few examples, sequential, no replay". It is supervised (labels on every example), which the project does not have.
- **Principle 6, L4, L12.** The inner signal is a supervised label. For the project the inner target has to be chosen: own body, drives, T events. The OML objective itself is not an approval route; it scores remembering and fast learning. The general point carries over: an outer loss on *not forgetting* is allowed and does not read his face.

## Limits

- Supervised, class-incremental benchmarks. The meta-training "remember set" is drawn from all meta-training classes, so the objective sees the future (ANML notes the same choice).
- No reinforcement learning, no non-stationary single stream, no unlabelled setting.
- Expensive unrolls; truncated in practice.

## Relation to repo notes

- **ewc-si-2017-weight-importance.md:** EWC and SI protect weights by importance. OML instead learns a representation in which updates rarely collide. Table 2 shows EWC on the OML representation going from 05.08 to 64.44 %.
- **mcclelland-1995-complementary-learning-systems.md:** the frozen RLN plays the slow neocortex, the PLN the fast learner. The suggested periodic re-optimisation on a buffer is CLS's offline consolidation.
- **beaulieu-2020-anml.md:** the direct successor, which adds a modulatory gate.

## Verdict

**Watch (baseline for forgetting).** Any affect-as-learning-control candidate must show what it adds over a meta-learned sparse substrate with fixed SGD. OML alone removes most catastrophic forgetting at this scale.
