# Levine, van Dijk & Kay 2026: "AutoHebb: Self-Modifying Neural Networks that Zero-Shot Infer and Continually Learn"
Citation: Daniel Levine, David van Dijk, Kenneth Kay. "AutoHebb: Self-Modifying Neural Networks that Zero-Shot Infer and Continually Learn." arXiv:2610.40757v1 (29 Oct 2026). Link: https://arxiv.org/abs/2610.40757
Read: arXiv v1 HTML §2 (Eqs. 1–4, Algorithm 1), §3 (tasks), §4.2 (Table 2). §4.1 results and reverse-engineering appendix skimmed.
Topic: 6 — interoception, homeostasis, allostasis, neuromodulation, active inference (learned neuromodulator gating plasticity)

## Idea in plain words
A feedforward network has fixed weights W plus plastic weights P that start at zero each episode. After each trial the network outputs a choice, the environment says right or wrong, and a separate small **control network** reads the network's own last hidden layer together with that feedback and outputs one scalar "neuromodulator" m. m gates a three-factor Hebbian update of P (pre × post × m) with decay. All fixed weights — main network, plasticity coefficients A, control network, learning rate and decay — are meta-learned by backprop through whole episodes; at deployment only the Hebbian rule learns. Because m depends on internal activity and not only on reward, the network decides for itself when and how much to learn. On transitive-inference and transitive-equivalence tasks (rank or group items from adjacent pairs only) and on harder continual versions (link two learned lists from one new pair; add one new item to a group; learn TI then TE with no task cue), AutoHebb succeeds where MAML, Reptile, OML, MER, ANML, FLP, 2-factor Hebbian nets, EWC, SI, DER and A-GEM each fail at least one task. It extends backpropamine [repo: miconi-2019-backpropamine.md] by isolating the neuromodulator in its own subnetwork and restricting plasticity to specific feedforward layers, which makes the learned algorithm reverse-engineerable.

## Core equations
Main network, readout, neuromodulator, plasticity (Eqs. 1–4):
$$\mathbf h_i=g\big((\mathbf W_i+\mathbf A_i\odot\mathbf P_i(t))\mathbf h_{i-1}+\mathbf b_i\big),\qquad y=\sigma(\mathbf W_{\mathrm{out}}\mathbf h_L+b_{\mathrm{out}})$$
$$m=\mathcal C(\mathbf h_L,\boldsymbol\phi),\qquad \mathbf P_i(t+1)=\lambda\mathbf P_i(t)+\eta\,m\,\mathbf h_i\mathbf h_{i-1}^\top$$
$g=\tanh$; $\mathbf W_i,\mathbf b_i$ fixed (meta-learned) weights; $\mathbf A_i$ fixed per-synapse plasticity coefficients (sign and size of plastic change); $\mathbf P_i(t)$ plastic weights, reset to 0 per episode; $\mathcal C$ control network; $\boldsymbol\phi$ external feedback (1 correct, 0 wrong); $\eta$ learning rate, $\lambda\le1$ decay (both meta-learned). Outer loop: $\theta\leftarrow\theta-\frac{\alpha}{T}\sum_t\nabla_\theta\mathcal L(y_t,\hat y_t)$ over an episode of $T$ trials.

## What it can do that earlier methods could not
- Zero-shot inference of rank and of group membership from adjacent pairs, and continual linking from minimal new information, in one simple model; on TI-linking and TE-linking both AutoHebb variants outperform all listed meta-learning, Hebbian and continual-learning baselines (Table 2; e.g. MAML 0.62 and Reptile 0.73 on TI-L, ≈0.50 chance on TE-L for MAML/Reptile/MER).
- Without task cues it infers which task is active and retains the earlier one (TI-TE, TE-TI).
- Ablation by comparison: meta-learning, Hebbian plasticity and autonomous (internally generated) control of learning are each needed.

## Compute at inference
Per trial: one forward pass, one small control-net forward, one outer-product update per plastic layer, O(d_i d_{i−1}). No backprop at deployment. Plastic weights are the episode memory (size of the plastic layers); constant per step.

## Relevance here
- Learning by living: the clearest small template for "the agent's own state decides when to learn": m = C(internal activity, feedback). In our system C's input would include the affect state, so surprise, arousal or social need would gate how much a partner-specific fast-weight memory is written.
- Reading the partner: plastic weights reset per "episode" act as a fast partner-specific memory on top of slow meta-learned structure — the right shape for adapting to one person within a conversation while months-long learning stays in W.
- Caveats: binary-choice toy tasks with item vectors in {−1,+1}¹⁰⁰; feedback is explicit correctness; meta-training requires many simulated episodes of the task family.
