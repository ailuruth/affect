# Lin et al. 2025: "Continual Learning via Sparse Memory Finetuning"

Citation: Jessy Lin, Luke Zettlemoyer, Gargi Ghosh, Wen-Tau Yih, Aram Markosyan, Vincent-Pierre Berges, Barlas Oğuz. "Continual Learning via Sparse Memory Finetuning." arXiv:2510.15103, 16 Oct 2025. Link: https://arxiv.org/abs/2510.15103
Read: arXiv v1 HTML, §2–6 (related work, memory-layer background, method with TF-IDF slot ranking, fact-learning and document-QA streams, Pareto analysis). Follow-ups read as abstracts: Goyal et al. 2026 "Improving Sparse Memory Finetuning" (arXiv:2604.05248, KL-based slot selection, retrofit to Qwen-2.5-0.5B) and Gupta et al. 2026 (arXiv:2605.03229, re-implementation vs LoRA on MedMCQA).
Topic: 3 — Continual learning for one agent living with one person

## Idea in plain words
Forgetting happens because every update touches parameters that all knowledge shares. A "memory layer" replaces one transformer feed-forward block with a huge table of key–value slots (here 1 M slots); each token reads only the top-k = 32 slots per head whose keys best match its query. So each fact already lives in a tiny, input-specific subset of parameters. Sparse memory finetuning then updates only the slots that are used a lot by the new input but rarely by generic background data, ranked with TF-IDF (term frequency on this batch × inverse document frequency over 1,000 background pretraining batches). Everything else — the rest of the memory, all attention and FFN weights — stays frozen. The ranking is per batch and needs no task boundaries. New facts are learned as well as with full finetuning or LoRA, with far less damage to held-out abilities.

## Core equations
Memory-layer read (Berges et al. 2024 architecture, as given in §3):
$$\mathbb I=\mathrm{TopKIndices}(Kq(x),k),\quad s=\mathrm{softmax}(K_{\mathbb I}q(x)),\quad y=sV_{\mathbb I},\quad \text{out}=\big(y\odot\mathrm{silu}(x^\top W_1)\big)^\top W_2$$
- $K,V\in\mathbb R^{N\times d}$: trainable keys and values ($N$ = 1 M slots); $q(x)$: query projection of the layer input $x$; $k=32$ slots per head (4 heads); $W_1,W_2$: gating/projection matrices. Product keys make top-k search sublinear in $N$.

Slot ranking (TF-IDF, §4):
$$\mathrm{score}(i)=\frac{c(i)}{\sum_{j\in M}c(j)}\cdot\log\frac{|B|+1}{\sum_{b\in B}\mathbf 1_{c_b(i)>0}+1}$$
- $c(i)$: number of times slot $i$ is accessed on the current batch; $B$: set of background batches (1,000 DCLM batches, precomputed once and stored); $c_b(i)$: accesses of $i$ on background batch $b$; $M$: all slots.
- Update rule: gradient flows only into the values of the top-$t$ slots by score (t = 500 for single facts, 10,000 for document chunks); implemented by masking the gradient, forward pass unchanged. Optimiser: plain SGD (Adam's per-parameter state, momentum and weight decay interacted badly with sparsity).

## What it can do that earlier methods could not
- Learning a stream of 1,000 TriviaQA facts one at a time (each batch = paraphrases of one fact, 1.3B model): NaturalQuestions F1 drops by 89 % with full finetuning and 71 % with LoRA, but only 11 % with sparse memory finetuning, at the same level of new-fact acquisition (abstract numbers).
- Stream of 1,824 Wikipedia chunks (SimpleQA subset), one chunk per step: same target accuracy as the best full-finetuning/LoRA runs with much less held-out degradation.
- Pareto frontier (target TriviaQA vs held-out HellaSwag over sweeps of lr, rank, top-t): sparse memory finetuning dominates — "learning more while forgetting less". Naively finetuning the whole memory layer still forgets, so the selection rule is the key.
- Follow-ups replicate the effect on a retrofitted Qwen-2.5-0.5B on consumer hardware (forgetting probes within ~1 point of base vs clear drift for LoRA/full FT; 2605.03229 abstract).

## Compute at inference
- Forward: memory lookup with product keys, 32 values × 1,024 dims active per head per token (32,768 active parameters vs 50 M for the replaced FFN): cheaper than a dense FFN in FLOPs, but the table (1 M × 1,024) must sit in memory (~2 GB in bf16 for values alone — my arithmetic, not stated in the paper).
- Update: one backward pass into ≤ t slot values; background IDF table is static. No replay, no task labels. The update can run in a sleep/idle phase or per conversation chunk.

## Relevance here
- Learning by living, for the language/knowledge side: facts about this one person ("her sister is called…", "she hates mornings") can be written into a few memory slots from a single exposure without eroding general competence — the cleanest current answer to "personal agent memory in the weights".
- CLS reading: the frozen backbone is the slow cortex; the sparse slots are a fast, pattern-separated store indexed by content (a hippocampal-index analogue), and the TF-IDF rule is a novelty filter (write where this moment differs from the generic background).
- The same rule transfers to a non-language core: keep a large slot memory keyed by the partner/situation embedding and only update slots that are specific to the current situation.
- Caveat: the base model must be pretrained with memory layers (or retrofitted); the needed paraphrase/augmentation per fact (batch of N paraphrases) is an extra generation cost; evaluated on QA facts, not on behaviour or affect.
