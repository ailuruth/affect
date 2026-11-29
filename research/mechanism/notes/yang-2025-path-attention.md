# PaTH attention: position encoding by accumulated Householder transformations (Yang, Shen, Wen, Tan, Mishra, Ren, Panda & Kim 2025)

Citation: S. Yang, Y. Shen, K. Wen, S. Tan, M. Mishra, L. Ren, R. Panda, Y. Kim. "PaTH Attention: Position Encoding via Accumulating Householder Transformations." NeurIPS 2025. arXiv:2505.16381v2 (3 Feb 2026). Kernel in flash-linear-attention (fla/ops/path_attn).

What I read: the arXiv v2 PDF, text-extracted (both plain and layout modes, to recover tables). In full: abstract, §1–5 (method, PaTH-FoX, the UT-transform algorithm and blockwise training, inference by in-place key updates, the synthetic tasks, language modelling, long-context benchmarks, RoPE→PaTH conversion), and related work up to the start of the references. Not read: the appendices (proof of Theorem 2.1, Theorem A.1 for flip-flop LM, training details, extra tables). Peng et al. (RWKV-7), FoX and Liu et al.'s flip-flop LM paper are cited and not read by me.

## The object
- **Multiplicative position encoding**: A_ij ∝ exp(k_jᵀ (Π_{s=j+1}^{i} H_s) q_i). RoPE is H_s = R, a fixed block-diagonal rotation (so the j→i transform depends only on i − j).
- **PaTH**: H_t = I − β_t w_t w_tᵀ, β_t = 2·sigmoid(uᵀx_t + b) ∈ (0, 2) (negative eigenvalues allowed, after Grazzi et al.), w_t from a low-rank projection, a short convolution and L2 normalisation. The transform between two positions is the **product of the data-dependent transitions along the path between them**.
- Link to linear RNNs: the RNN S_t = S_{t−1}H_t + v_t k_tᵀ unrolls to o_t = Σ_j v_j k_jᵀ(Π H_s) q_t; PaTH puts that bilinear form inside a softmax.
- **PaTH-FoX**: multiply by Π f_s (forget gates) outside the exponential.
- **Computation**: the UT transform, Π_{t=0}^{L−1} H_t = I − Wᵀ T⁻¹ W with T⁻¹ = (I + strictLower(DWWᵀ))⁻¹ D; interval products by masking the same factors; a FlashAttention-style blockwise algorithm with boundary-adjusted queries and keys. At inference, keys in the cache are updated in place by each new H_t, after which decoding is ordinary softmax attention.

## Theorems
- **Thm 2.1.** A one-layer PaTH transformer with two heads and log n precision solves an NC¹-complete problem under AC⁰ reductions (adapting Peng et al.'s Thm 2 for RWKV-7-type recurrences). So PaTH leaves TC⁰ (if TC⁰ ≠ NC¹), unlike RoPE transformers.
- Thm A.1 (appendix, not read): a 2-layer PaTH transformer solves flip-flop language modelling.

## Key results (numbers)
- **Flip-flop LM** (write/read/ignore a bit; 1 layer, 2 heads, 64-dim), error %: in distribution RoPE 6.9, SBA 9.6, FoX 8.3, PaTH 0; OOD sparse (98% ignore) RoPE 40.3, SBA 38.9, FoX 36.3, PaTH 0.0001; OOD dense (10% ignore) RoPE 0.01, others 0.
- **A₅ word problem**: PaTH reaches > 90% with fewer layers than RoPE, SBA and FoX (figure).
- **MQRAR-N-back** (2 layers, 256-dim, 32 pairs, length 768): PaTH tracks N < 4; SBA and FoX struggle.
- **760M models, 50B tokens Fineweb-Edu**: Wikitext ppl RoPE 19.01, FoX 18.33, PaTH 18.03, PaTH-FoX 17.35; average zero-shot 52.7, 53.1, 54.2, 54.2. Long context (RULER 4K/8K/16K): RoPE 35.7/1.3/0.0, FoX 41.6/29.5/4.9, PaTH 44.6/34.8/18.7, PaTH-FoX 42.3/34.0/22.6; PhoneBook 2K/4K/8K: PaTH-FoX 89.6/93.8/66.6 vs PaTH 55.2/20.8/0.0. PaTH alone extrapolates to ~32K, PaTH-FoX to 64K, RoPE fails beyond 4K. Converted SmolLM2-1.7B: GSM8K 20.1 vs RoPE 19.9, HumanEval 25.6 vs 23.1, MBPP+ 51.3 vs 47.1; conversion from an over-trained Qwen2.5-7B is mixed.
- Speed: modest slowdown versus RoPE attention, faster than FoX (H100, Triton).

## What it offers an event-driven affective state
- **"Relational position by path product" for retrieval.** Candidate 1 wanted to retrieve "what was there the last time we were at a place like this". PaTH is the non-abelian version of that keying: the similarity between now and a past moment j is read through the composite transformation of all events between j and now, so the same past content looks different depending on what happened since. That is order-sensitive, and it degrades gracefully to RoPE when transitions are input-independent.
- **Flip-flop at 0% error OOD** with one layer: hold-and-switch with distractors is exactly the hysteresis property (a mood set by a salient event, held through many neutral events, read later). RoPE-attention fails it out of distribution (36–40% error).
- **Cached-key update** as a memory mechanism: past entries are re-expressed in the current frame by each new event (keys are transformed in place), so a per-person episodic store could stay keyed in "the current relational frame" without re-encoding.

## What it cannot do
- It is attention with a positional transform, not a state: emotion would not be a point in a state space but a pattern of retrieval weights. As an "object" it is weaker for the brief (no compact internal state to carry the body's coupling).
- The theory is a single NC¹-hardness construction; no characterisation of which semigroups PaTH represents at which depth.
- All evidence is language and synthetic tokens; nothing on small data.
- For the repo's copy rules, path-transformed retrieval over the agent's own past displays would be a delayed-copy route (L2) unless restricted to partner-free content.

## Relation to repo notes and the current core
- **candidates/dyadic-map-memory.md and critique-dyadic-map-memory-novelty.md.** The novelty critique identified candidate 1's abelian g^s with data-dependent RoPE-Mixed / LieRE on a running sum (commuting rotations). PaTH is precisely the non-commuting generalisation of that family (product of data-dependent Householders instead of exp of a summed generator), with an efficient training algorithm, so any "free variant" of candidate 1 has PaTH (and TEM-t) as closest prior art.
- **whittington-2022-tem-transformer.md.** TEM-t is attention keyed by a path-integrated position; PaTH is attention keyed through a path-composed transformation; PaTH's transitions are learned per token and need no separate integrator.
- **gu-2020-2021-hippo-s4.md.** Contrast: S4/HiPPO memory is shift-invariant (fixed kernel); PaTH's j→i transform depends on the content between j and i.
- **foundations/design-cayley-ledger.md.** The current core retrieves ≤ 3 content-keyed snippets for Claude; path-keyed retrieval is a drop-in alternative for that retrieval only, and is the place where order dependence could enter without touching any gain (L3).

## Verdict
Watch. The attention-side counterpart of DeltaProduct: makes "where we are relative to then" a product of event operators, with strong flip-flop and long-context evidence. Useful for retrieval; not itself a state-space object for affect.
