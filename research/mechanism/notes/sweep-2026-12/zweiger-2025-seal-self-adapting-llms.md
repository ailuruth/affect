# Zweiger, Pari et al. 2025: "Self-Adapting Language Models" (SEAL)
Citation: Adam Zweiger, Jyothish Pari, Han Guo, Ekin Akyürek, Yoon Kim, Pulkit Agrawal (MIT). "Self-Adapting Language Models." arXiv:2506.10943 (v2), submitted 2025-06-12. Link: https://arxiv.org/abs/2506.10943
Read: arXiv HTML v2: abstract, §3 (framework, Alg. 1, eqs. 1–4, both domain instantiations), §4 (results, Tables 1–2), §5 (limitations: forgetting, compute cost, context-dependent evaluation). Appendices not read.
Topic: 2 — Fast weights and test-time training (learning while running)

## Idea in plain words
The model writes its own training data. Given a new context (a passage, or a few examples of a puzzle), the LLM generates a "self-edit": restatements and implications of the passage, or (for ARC puzzles) a choice of data augmentations and fine-tuning hyperparameters. The self-edit is then used for a small supervised fine-tune (LoRA) of the same model, which makes the change persistent in the weights. An outer reinforcement-learning loop teaches the model to write self-edits that make the *updated* model perform better. That is, it learns how to turn experience into training material that sticks. The RL is "rejection sampling + SFT" (ReST-EM): keep only self-edits whose update improved downstream accuracy, and fine-tune the generator on them.

## Core equations
Inner update (persistent weight change from a self-generated edit):
$$\mathrm{SE}\sim \mathrm{LM}_\theta(\cdot\mid C),\qquad \theta'\leftarrow \mathrm{SFT}(\theta,\mathrm{SE})$$
- $C$: the new context (passage or few-shot demos); $\mathrm{SE}$: self-edit (generated text or tool/hyperparameter spec); SFT: a few LoRA (single passage) or full fine-tuning (continued pretraining) steps with the causal LM loss on SE.

Outer RL objective (the reward depends on the parameters at the time of acting):
$$\mathcal{L}_{\mathrm{RL}}(\theta_t)=-\mathbb{E}_{(C,\tau)\sim\mathcal{D}}\Big[\mathbb{E}_{\mathrm{SE}\sim\mathrm{LM}_{\theta_t}(\cdot\mid C)}\big[r(\mathrm{SE},\tau,\theta_t)\big]\Big]$$
$$r(\mathrm{SE},\tau,\theta_t)=\begin{cases}1&\text{if adapting with SE improves }\mathrm{LM}_{\theta_t}\text{ on }\tau\\0&\text{otherwise}\end{cases}$$
- $\tau$: downstream evaluation (questions about the passage asked *without* the passage; or the held-out ARC test input); $\mathcal{D}$: training set of (context, evaluation) pairs.

Gradient used (reward treated as a constant, so it reduces to SFT on successful self-edits):
$$\nabla_{\theta_t}\mathcal{L}_{\mathrm{RL}}\approx-\frac{1}{NM}\sum_{i=1}^{N}\sum_{j=1}^{M}r_{ij}\sum_{s}\nabla_{\theta_t}\log p_{\theta_t}\big(y^{(i,j)}_s\mid y^{(i,j)}_{<s},C_i\big)$$
- $N$ contexts, $M$ sampled self-edits each; $y_s$: tokens of the self-edit. GRPO and PPO were tried and found unstable.

## What it can do that earlier methods could not
- Learns *how to learn from* new data rather than learning the data. Earlier knowledge-injection work (deductive-closure training, synthetic continued pretraining) used fixed prompts or a stronger teacher. Earlier ARC TTT (Akyürek et al. 2024) used a hand-fixed augmentation recipe.
- Knowledge incorporation (Qwen2.5-7B, SQuAD without context, single passage, LoRA): base 32.7%, fine-tuning on the raw passage 33.5%, plus self-generated implications 39.7%, plus GPT-4.1 implications 46.3%, SEAL 47.0%. Continued pretraining on 200 passages: SEAL 58.2% (GPT-4.1 data 59.4%).
- Few-shot ARC subset (Llama-3.2-1B): ICL 0%, TTT with untrained self-edits 20%, SEAL 72.5%, oracle hand-tuned TTT 100%.
- Limits reported by the authors: under a stream of sequential self-edits, accuracy on earlier passages "gradually declines" (catastrophic forgetting, no retention mechanism). Each reward evaluation needs a full fine-tune plus evaluation (~30–45 s per self-edit). Training needs paired evaluation tasks τ for every context.

## Compute at inference
- Deployment cost per new context: one generation of the self-edit (hundreds of tokens) + a LoRA fine-tune of a 1–7B model for a few epochs on that text. Seconds to tens of seconds on a GPU, not per-step real time. Needs backprop at test time.
- No recurrent state: memory lives only in weights (LoRA or full). Size depends on adapter rank.
- Training cost dominated by the RL loop (each sampled self-edit requires its own fine-tune and evaluation).

## Relevance here
- Learning by living, slow loop: a template for *consolidation* rather than per-frame learning. During idle/"sleep" periods the agent could rewrite the day's interaction into training material for its own slow weights, and RL can learn what kind of rewrite helps later prediction of the partner.
- The reward could be self-supervised in the project's setting: improvement in predicting the partner's next face/voice/turn after the update. That removes the need for paired QA tasks.
- Caveat: forgetting grows with the number of sequential edits. Over months of daily edits this would need replay, a frozen safe copy, or regularisation (none in the paper).
- Caveat: heavy. Each edit is a fine-tune; it fits an overnight batch on a Mac, not the 10 Hz loop.
