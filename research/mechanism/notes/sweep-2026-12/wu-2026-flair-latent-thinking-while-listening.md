# Wu et al. 2026: "The Silent Thought: Modeling Internal Cognition in Full-Duplex Spoken Dialogue Models via Latent Reasoning" (FLAIR)
Citation: Donghang Wu, Tianyu Zhang, Yuxin Li, Hexin Liu, Chen Chen, Eng Siong Chng, Yoshua Bengio. "The Silent Thought: Modeling Internal Cognition in Full-Duplex Spoken Dialogue Models via Latent Reasoning." arXiv:2603.17837v5, 18 Mar 2026; accepted at ICML 2026. Link: https://arxiv.org/abs/2603.17837
Read: arXiv v5 HTML, §3 (full-duplex formulation, ELBO), §4 (method) in full, §5 training pipeline, §7 results and visualisation, App. D (implementation) and the start of App. E.
Topic: 5, generative models of dyadic face-to-face interaction

## Idea in plain words
A full-duplex model emits a token every frame, even while the user talks. Normally those listening-time outputs are filler silence tokens, so the model's own input stream carries nothing useful while it listens. FLAIR replaces those filler inputs with a **continuous latent "thought"**. While the user speaks, the model's next-token distribution at step $t-1$ is turned into a soft embedding (probability-weighted average of the vocabulary embeddings) and fed back as its own input at step $t$. The model thus keeps a recurrent stream of internal content while listening, at no extra latency. Because there are no labels for such thoughts, training uses a variational bound. A non-causal "global-aware expert" sees the whole dialogue, including the coming reply, and proposes the latent thoughts (a posterior). The causal model is trained to produce the same distributions using only the past (a prior). A small head decides at every frame whether the model is thinking (listening) or speaking.

## Core equations
Latent thought fed back during listening:
$$Z_{t-1}=\mathrm{Softmax}(y^{\text{txt}}_{t-1})\,E$$
$y^{\text{txt}}_{t-1}\in\mathbb R^{|V|}$: text logits at the previous step; $E\in\mathbb R^{|V|\times d}$: vocabulary embedding matrix.

Conditional ELBO:
$$\log P_\theta(Y^{\text{txt}}\mid X)\ \ge\ \mathbb E_{q_\phi(Z\mid X,Y^{\text{txt}})}\big[\log P_\theta(Y^{\text{txt}}\mid Z,X)\big]-\mathrm{KL}\big[q_\phi(Z\mid X,Y^{\text{txt}})\,\|\,P_\theta(Z\mid X)\big]$$
$X$: streaming speech-encoder embeddings (12.5 Hz); $Y^{\text{txt}}$: agent text stream; $Z$: latent thoughts.

Teacher-forced training with the expert's posterior:
$$h^{e}=Q_\phi(X+H^{\text{txt}}),\quad W^{e}_t=\mathrm{Softmax}(\mathrm{Linear}(h^{e}_t)),\quad Z_t=W^{e}_tE,\qquad H_{\text{in}}=X+(1-G)\odot Z+G\odot H^{\text{txt}}$$
$G_t=1$ inside the agent's turn (between `<BOS>` and `<EOS>`), 0 while listening; $H^{\text{txt}}$: text-token embeddings.

Losses:
$$\mathcal L_{\text{reco}}=-\sum_t G_t\log P_\theta(y^{\text{txt}}_t\mid X_{\le t},Z_{\le t},y^{\text{txt}}_{<t}),\qquad \mathcal L_{\text{regu}}=\sum_t(1-G_t)\,\mathrm{KL}\big(\mathrm{sg}[W^{e}_t]\,\|\,\mathrm{Softmax}(\hat y^{\text{txt}}_t)\big)$$
$$\mathcal L_{\text{elbo}}=\mathcal L_{\text{reco}}+\alpha\mathcal L_{\text{regu}}+\beta\mathcal L_{\text{time}}\qquad(\alpha=3,\ \beta=5)$$
$\mathcal L_{\text{time}}$: binary cross-entropy of an MLP head $\hat G_t$ predicting think vs speak; `<BOS>` and `<EOS>` reconstruction terms are up-weighted 20× and 10×.

Inference: if $\hat G_t=0$, feed $Z_t=\mathrm{Softmax}(\hat y_t)E$ back and send `<SIL>` to the speech decoder; if $\hat G_t=1$, emit and feed the argmax token.

## What it can do that earlier methods could not
- Moshi-style models waste the listening window on `<SIL>`/`<PAD>` tokens; "think-while-speaking" methods (STITCH) think only during their own turn; text latent-reasoning methods need post-hoc generation time. FLAIR reasons *while hearing*, causally and with no added latency.
- Same model with vs without latent thinking (Qwen2.5-7B backbone): Llama Questions 73.0→78.0, MMSU 50.2→56.2, OpenbookQA 72.9→74.2, SD-QA 54.4→56.2, AlpacaEval 3.80→3.85; TriviaQA *drops* 53.8→51.2. Turn-taking and barge-in metrics (Full-Duplex-Bench, CANDOR, an "impatient" interruption set) are unchanged.
- t-SNE: listening-time latents trace a path from the user's audio embeddings toward the reply's text embeddings.

## Compute at inference
- No extra forward passes: the latent replaces the filler token's embedding at the same 12.5 Hz step (one soft-embedding matmul $|V|\times d$ per frame). The expert $Q_\phi$ is discarded. Backbone Qwen2.5-7B + 600M streaming Parakeet encoder; trained on 64 A800s with 620k h of mostly synthetic speech. No test-time backprop.

## Relevance here
- **Rich internal state that evolves while listening:** this is a learned recurrent internal stream inside a duplex model, active exactly when the agent is silent. The posterior-from-the-future / prior-from-the-past training (non-causal teacher, causal student, KL on soft distributions) is a general recipe for giving a causal state process targets that only hindsight can provide. It suits learning from one recorded stream, where the whole episode is available offline afterwards.
- The soft-embedding feedback $Z=\mathrm{softmax}(y)E$ keeps the latent on the model's own input manifold. It is cheap and could carry an affective internal state in the same slot.
- Caveats: needs white-box fine-tuning of a 7B model; the gains are mostly on knowledge and reasoning QA, not on social behaviour; the thoughts are not interpretable or supervised to mean anything specific.
