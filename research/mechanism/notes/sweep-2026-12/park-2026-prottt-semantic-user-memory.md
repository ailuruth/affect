# Park, Bhang, Jeong & Jo 2026: "ProTTT: Learning to Learn Semantic User Memory with Test-Time Training"
Citation: Sejun Park, Hyoungjo Bhang, Hyein Jeong, Yohan Jo. "ProTTT: Learning to Learn Semantic User Memory with Test-Time Training." arXiv:2609.32564, submitted 2026-09-26. Link: https://arxiv.org/abs/2609.32564
Read: arXiv HTML: §3 (memory architecture, test-time construction, profile-supervised meta-learning, inference/incremental update; eqs. 1–5), §4.1–4.2 (setup, Table 1 with efficiency), the incremental-history/retention analysis (Fig. 4 text), App. A.2 hyperparameters (Table 4). Listed earlier in arxiv-sweep-2025-2026.md as [abs]; now read.
Topic: 2 — Fast weights and test-time training (learning while running)

## Idea in plain words
Each user gets a small parametric memory: low-rank adapters inserted between transformer layers, which add a learned signal to the residual stream. The memory is built by plain test-time training: start from a shared initial adapter and take one SGD step of next-token prediction on each 2K-token chunk of the user's history, in chronological order. New history updates the memory from where it stands, without reprocessing old data. On its own, this ("TTT naive") gives inconsistent gains, because next-token prediction does not force the adapter to hold *semantic* knowledge about the person. So the shared initialisation is meta-learned: after building a training user's memory by TTT, the model must generate that user's written profile from the memory alone, and the loss is back-propagated through all TTT steps into the initialisation. At deployment no profiles are needed, only the history.

## Core equations
Memory adapter between layers:
$$\tilde z_\ell=z_\ell+\alpha\,B_\ell A_\ell\,\mathrm{Norm}(z_\ell)$$
- $z_\ell\in\mathbb{R}^d$: hidden state after layer $\ell$; $A_\ell\in\mathbb{R}^{r\times d}$, $B_\ell\in\mathbb{R}^{d\times r}$: user-memory parameters (rank $r=18$); $\alpha$: read-out scale (1 in training, tunable at inference). All $\{A_\ell,B_\ell\}$ form the user memory $\phi_u$; the LLM (Qwen3-0.6B) stays frozen.

Test-time construction (chunk-wise, chronological):
$$\phi_u^{(0)}=\phi_s,\qquad \phi_u^{(k)}=\phi_u^{(k-1)}-\eta_{\mathrm{ttt}}\nabla\mathcal{L}_{\mathrm{NTP}}\big(C_{u,k};\phi_u^{(k-1)}\big)$$
- $C_{u,k}$: $k$-th 2048-token chunk of user $u$'s history; $\eta_{\mathrm{ttt}}=0.1$ (SGD, gradient clip 1.0); $\phi_s$: shared initialisation.

Profile-supervised meta-objective (backprop through the TTT trajectory):
$$\mathcal{L}^{(u)}_{\mathrm{meta}}=-\frac{1}{T_u}\sum_{t=1}^{T_u}\log p_{\theta,\phi_u}\big(y^{\mathrm{prof}}_{u,t}\mid x^{\mathrm{prof}}_u,y^{\mathrm{prof}}_{u,<t}\big),\qquad \phi_s\leftarrow\phi_s-\eta_{\mathrm{meta}}\nabla_{\phi_s}\mathcal{L}^{(u)}_{\mathrm{meta}}$$
- $x^{\mathrm{prof}}_u$: instruction to write the user profile; $y^{\mathrm{prof}}_u$: the gold textual profile ($T_u$ tokens).

Incremental update on new data: $\phi'_u=\phi_u-\eta_{\mathrm{ttt}}\nabla\mathcal{L}_{\mathrm{NTP}}(C_{u,i};\phi_u)$.

## What it can do that earlier methods could not
- Best on CMV persuasion AUC (0.624 vs full-history ICL 0.475, user-specific LoRA 0.524, P2P hypernetwork 0.570, δ-Mem 0.554, TTT naive 0.501). Best on LaMP-3 rating MAE (0.767 vs full history 0.892) and PersonaMem type 7, generalising user knowledge to new scenarios (0.298 vs 0.140 full history, 0.246 BM25).
- Cost per query on CMV: 748 prompt tokens and 26.2 ms (H200), against 18.9K tokens and 273.5 ms for full-history ICL. Building the memory takes 2.82 s per user.
- Retention: when seven later users' histories are added sequentially, the likelihood of the earliest profile degrades much less than with full-history ICL (qualitative, Fig. 4b).
- Shows that *what the initialisation is meta-trained to make extractable* decides whether TTT stores semantics. This is the same lesson as TTT-E2E but with a semantic target.

## Compute at inference
- Writing: one forward + backward through a 0.6B model per 2K-token chunk, updating only the rank-18 adapters (SGD, no optimiser state). Reading: adapter adds a rank-18 matmul per layer (26.2 ms per query).
- State: the adapter set (rank 18 × d × 2 per layer). Constant in history length.

## Relevance here
- Learning by living + one partner: the closest published template for "a per-person parametric memory, updated chunk by chunk from the lived stream, whose initialisation is meta-learned so that updates capture *who the person is*". For the project, profile supervision could be replaced by a self-supervised readout target: predict the partner's later reactions, or the agent's own summary written during sleep.
- Cheap enough for a Mac if the base model is small: SGD on a low-rank adapter of a 0.6B model per chunk of conversation.
- Caveat: text-only, offline histories (Reddit CMV, reviews, PersonaMem); no multimodal or real-time stream; retention shown only qualitatively over a few additions. Needs a corpus of users with gold profiles for meta-training.
