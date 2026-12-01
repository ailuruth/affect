# Shenfeld, Damani, Hübotter, Agrawal 2026: "Self-Distillation Enables Continual Learning"

Citation: Idan Shenfeld, Mehul Damani, Jonas Hübotter, Pulkit Agrawal. "Self-Distillation Enables Continual Learning." arXiv:2601.19897 (v2), 27 Jan 2026. Link: https://arxiv.org/abs/2601.19897
Read: arXiv v2 HTML, §3 (method, inverse-RL derivation, validation of the in-context assumption), §4.2–4.4 (generalisation, forgetting, scale), §5 (limitations, cost), App. Table 5. Companion paper read as abstract: Shenfeld, Pari, Agrawal 2025 "RL's Razor: Why Online Reinforcement Learning Forgets Less" (arXiv:2509.04259).
Topic: 3 — Continual learning for one agent living with one person

## Idea in plain words
Supervised finetuning (SFT) on demonstrations forgets a lot; on-policy RL forgets much less, because — as the companion "RL's Razor" paper shows — among all solutions to a new task it drifts least (in KL) from the old model, and forgetting tracks that KL. But RL needs a reward. SDFT gets on-policy learning from demonstrations alone: the same model, shown the demonstration in its context, acts as the teacher; the model without the demonstration is the student. The student samples its own answers, and is trained to match the teacher's token probabilities on those answers. In-context learning already knows how to use the demonstration with a small, model-consistent change of behaviour, and distillation moves that change into the weights. It can be read as RL with an implicit reward: how much more likely the demonstration-aware model finds the student's answer.

## Core equations
Objective (Eq. 1):
$$\mathcal L(\theta)=D_{KL}\big(\pi_\theta(\cdot|x)\,\|\,\pi(\cdot|x,c)\big)=\mathbb E_{y\sim\pi_\theta(\cdot|x)}\Big[\log\frac{\pi_\theta(y|x)}{\pi(y|x,c)}\Big]$$
- $x$: prompt; $c$: demonstration (or source text); $\pi_\theta(\cdot|x)$: student (the model, no demonstration); $\pi(\cdot|x,c)$: teacher (the same model conditioned on $c$, parameters = EMA of the student, treated as fixed); expectation over the student's own samples (on-policy). Implemented token-wise; the paper found forward KL at the logit level worked best in practice.

Inverse-RL reading (Eqs. 3–6):
$$\pi^*_{k+1}(y|x)\propto\pi_k(y|x)\exp\!\big(r(y,x)/\beta\big),\qquad \pi^*_{k+1}(y|x)\approx\pi(y|x,c)\ \Rightarrow\ r(y,x,c)=\log\pi(y|x,c)-\log\pi_k(y|x)$$
- $\pi_k$: current policy; $\beta$: trust-region strength; the "in-context assumption" says the demonstration-conditioned model approximates the KL-regularised optimal next policy. The policy gradient with this reward equals, in expectation, the gradient of the reverse KL in Eq. 1.

## What it can do that earlier methods could not
- Learns new skills with almost no loss of prior abilities (Qwen2.5-7B, Table 5; prior-ability average over HellaSwag, HumanEval, IFEval, MMLU, TruthfulQA, Winogrande; base = 65.5):
  - Science Q&A: SFT 66.2 new / 53.4 prior; SDFT 70.2 / 64.5.
  - Tool use: SFT 63.2 / 56.0; SDFT 70.6 / 65.4.
  - Medical: SFT 35.5 / 60.2; SDFT 40.2 / 65.4.
  Also beats SFT + "re-invoke" repair and DFT.
- Sequential training on three skills: SDFT accumulates them without regression; SFT oscillates (each new skill erases the previous one) (Fig. 3).
- Knowledge acquisition from new documents: strict accuracy 89 vs SFT 80, OOD 98 vs 80 (oracle RAG 91 / 100 / 100) (Table 1).
- Depends on in-context ability: at 3B it is worse than SFT; the gap over SFT grows to +4 (7B) and +7 (14B) points on Science Q&A.

## Compute at inference
- No inference cost: the deployed model is unchanged in architecture. Training cost ≈ 2.5× SFT FLOPs and ≈ 4× wall-clock (one on-policy generation per prompt plus a teacher forward pass with the demonstration in context). No replay buffer of old data.

## Relevance here
- Learning by living for the language/behaviour side: an episode with the partner (what she said, what worked) can serve as the "demonstration" in context; during idle time the agent self-distils that in-context adaptation into weights. This is a concrete CLS-like consolidation step: context = fast episodic memory, weights = slow store, distillation = consolidation.
- Its forgetting guarantee is a KL-proximity principle (RL's Razor): prefer the update that changes the model's behaviour least. That principle is transferable to non-LLM parts (e.g. any self-model update can be distilled on-policy with a KL anchor).
- Contested (abstracts only, Nov/Oct 2026): Joshi, Srebro, Malach (arXiv:2611.34579) report that vanilla SFT with lower learning rate and batch size, tuned jointly for gain and retention, forgets little and can be competitive with SDFT; Wu, Zhang, Raghunathan (arXiv:2610.05872) report that on-policy self-distillation can cause reasoning collapse and that off-policy "merging/grafting" of SFT updates beats it. Treat "on-policy is necessary" as unsettled; the KL-proximity principle survives either way.
- Caveats: needs a model whose in-context learning is good (≥7B here) — heavy for an on-device Mac loop, so it belongs in an offline "sleep" phase; students can copy teacher artefacts ("Based on the text…"), handled by masking first tokens; some forgetting remains.
