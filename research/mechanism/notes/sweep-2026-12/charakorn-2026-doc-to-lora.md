# Charakorn, Cetin, Uesaka & Lange 2026: "Doc-to-LoRA: Learning to Instantly Internalize Contexts"
Citation: Rujikorn Charakorn, Edoardo Cetin, Shinnosuke Uesaka, Robert T. Lange (Sakana AI; Minerva University). "Doc-to-LoRA: Learning to Instantly Internalize Contexts." arXiv:2602.15902, submitted 2026-02-13 (ICML-format preprint). Code: github.com/SakanaAI/doc-to-lora. Link: https://arxiv.org/abs/2602.15902
Read: arXiv HTML: abstract, §1, §2 (context distillation, definition of internalization), §3 (meta-learning objective, Perceiver hypernetwork, chunking), §4 (needle-in-a-haystack), §5.1 (QA, Table 1 latency/memory), App. G (limitations). §5.2 (VLM→LLM transfer) and §6 ablations only skimmed.
Topic: 2 — Fast weights and test-time training (learning while running)

## Idea in plain words
"Context distillation" writes a document into a model's weights by training a copy without the document to imitate the model's answers *with* the document in its prompt. It works but needs generated questions and many gradient steps per document (40–465 s here). Doc-to-LoRA instead trains, once and offline, a hypernetwork that looks at the frozen LLM's activations on a document and directly outputs the LoRA weight change that distillation would have produced. After that, internalising any new document is one forward pass (<1 s), and the document can be dropped from the context. Long inputs are cut into chunks; each chunk yields a rank-8 adapter, and the adapters are stacked along the rank dimension, so memory grows by rank, not by KV-cache. It is the successor of Text-to-LoRA (task description → adapter, already noted in the repo) but maps arbitrary *content* to weights.

## Core equations
Context distillation (the process being amortised):
$$\min_{\theta_c}\ \mathbb{E}_{(x,y)\sim\mathcal{D}_c}\Big[\mathrm{KL}\big(p_\theta(y\mid x,c)\,\|\,p_{\theta_c}(y\mid x)\big)\Big]$$
- $c$: context/document; $x$: a query about it; $y$: the teacher's response sampled with $c$ in context; $\mathcal{D}_c$: generated queries and responses for $c$; $\theta$: frozen base weights; $\theta_c$: internalised weights.

Meta-learned hypernetwork objective:
$$\min_\phi\ \mathbb{E}_{(c,\mathcal{D}_c)\sim\mathcal{D}}\,\mathbb{E}_{(x,y)\sim\mathcal{D}_c}\ \mathrm{KL}\big(p_\theta(y\mid x,c)\,\|\,p_{\theta+H_\phi(c)}(y\mid x)\big)$$
- $H_\phi$: hypernetwork mapping a document to LoRA deltas for all layers; $\phi$: its parameters (309M).

Per-layer generation (Perceiver cross-attention over the frozen LLM's own activations):
$$U_l=\mathrm{XAttn}\big(Q_m,\,K(Z_{l-1}),\,V(Z_{l-1})\big)\in\mathbb{R}^{r\times d_u},\qquad \Delta W_l=B_lA_l=h_\phi(Z_{l-1}),\qquad W'_l=W_l+\alpha_l B_lA_l$$
- $Z_{l-1}\in\mathbb{R}^{N\times D}$: activations of the $N$ context tokens at depth $l-1$; $Q_m$: $r$ learned latent queries (one per rank); output heads map each latent to a row of $A_l$ and a column of $B_l$; $\alpha_l$: learned per-layer scale; the adapter targets the MLP down-projection.

Chunk composition (long documents):
$$A_l=\begin{bmatrix}A_l^{(1)}\\ \vdots\\ A_l^{(K)}\end{bmatrix},\qquad B_l=\big[B_l^{(1)}\ \cdots\ B_l^{(K)}\big]\ \Rightarrow\ \text{rank } rK$$

## What it can do that earlier methods could not
- Sub-second internalisation: on 2WikiMultihopQA, D2L reaches 0.857 normalised performance with 0.21 s update latency (batched) versus context distillation with oracle queries at 0.901 and 40 s, or CD with 25 generated queries at 0.745 and 465 s, 60 GB.
- SQuAD: 82.5% of the in-context upper bound with the document *removed* from context. Text-to-LoRA (trained on task descriptions) could not internalise facts.
- Needle-in-a-haystack (gemma-2-2b, 8K native window; trained only on contexts ≤256 tokens): near-perfect retrieval up to ~40K tokens (40 chunks), i.e. >4× the base window. The adapted model needs <50 MB extra memory where in-context reading of 128K tokens needs >12 GB.
- Reported in §5.2 (skimmed): visual information from a VLM's context encoder can be internalised into a text-only LLM.
- Limits: meta-training takes ~5 days on 8 H200; the hypernetwork is tied to one target LLM; there is still a gap to in-context reading. Forgetting and interference among many stacked adapters are not studied; a later analysis paper (2611.30825, abstract only) examines query conditioning, wrong facts and distractor interference.

## Compute at inference
- One forward pass of the frozen LLM over the chunk (to get $Z$) + one pass of a 309M Perceiver: ~0.2–0.55 s per document on a GPU, 3.8–11.5 GB extra peak memory during the update (iterative vs batched mode).
- No backprop at test time. The result is an ordinary LoRA (rank 8 per chunk) that can be merged; the state grows by rank 8 per chunk, so the memory is linear in the number of chunks, not constant.

## Relevance here
- Learning by living without backprop: a learned "write" operation from experience to weights. One could amortise consolidation of each conversation (transcript + affect trace) into an adapter in under a second, instead of nightly fine-tuning.
- Rank-concatenation is an explicit, inspectable episodic-to-weights store. Each chunk/day adds a block, and blocks can be dropped or down-weighted (forgetting by deletion), but unbounded growth needs merging.
- The hypernetwork reads the frozen model's *own* activations. Analogue here: generate state-dynamics adapters from the agent's own internal trajectory.
- Caveat: it only imitates what in-context reading would give. It does not learn new skills beyond what the base model can do with the context in view, and its training needs a huge corpus of documents and generated queries.
