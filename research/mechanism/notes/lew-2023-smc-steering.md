# Lew, Zhi-Xuan, Grand & Mansinghka 2023: sequential Monte Carlo steering of LLMs with probabilistic programs

Lew, A. K., Zhi-Xuan, T., Grand, G. & Mansinghka, V. K. "Sequential Monte Carlo Steering of Large Language Models using Probabilistic Programs." arXiv:2306.03081, v2 (26 Nov 2023). Workshop abstract. https://arxiv.org/abs/2306.03081

**What I read (2026-11-29):** the whole v2 PDF as extracted text (12 pages: §1–4, Algorithm 1, Figures 1–4 captions, references). It is a short workshop paper; there is no appendix and no quantitative benchmark table.

## The exact object

- **Feynman-Kac Transformer model** (§2.1): a tuple (s_0, {M_t}, {G_t}). s_0 is an initial string; M_t(s_t | s_{t−1}, f_θ) is a Markov kernel that extends the string using the Transformer f_θ; G_t(s_{t−1}, s_t, f_θ) ≥ 0 is a potential. The target is the reweighted path measure
  P_t(s_t) = E_M[ Π_{i≤t∧T} G_i(S_{i−1}, S_i) · 1[S_t = s_t] ] / E_M[ Π_{i≤t∧T} G_i ],  P = lim_t P_t.
- **Examples.**
  - Hard constraint: M_t = sample one token from the LM; G_t = 1_C(s_t) (prefix still satisfiable). Posterior = LM conditioned on S ∈ C_F. Equivalent model: M′_t = token masking, G′_t = Σ_w softmax(f_θ)_w 1_C(s_{t−1}w) (an importance weight that gives "hindsight" against greedy dead ends).
  - Infilling: M_t appends a geometric number of sampled tokens and the next fixed fragment; G_t scores the fragment's likelihood under the LM (needs next-token probabilities).
  - Prompt intersection: M_t samples from prompt x_0; G_t = Π_{i≥1} p(w | x_i, s_{t−1}). Posterior ∝ Π_i P_{(f_θ, x_i)}(S = s), a product of experts across prompts (needs probabilities under each prompt).
- **SMC steering (Algorithm 1):** N particles; each active particle is extended K times by M_t; weights w ← (N′/(KN)) · w · G_t; then a without-replacement down-sampling back to N (close to Fearnhead & Clifford 2003) keeps particles unique; returns weighted particles and an unbiased estimate Ẑ of Z = E_M[Π G_t]. A shared token trie caches logits and key/value vectors across particles.
- **Properties stated:** consistency as N grows; unbiased Ẑ; accuracy depends on the proposal, and "the proposal ... should be as close to the posterior as possible". E[log Ẑ] ≤ log Z (Jensen), and the gap upper-bounds the KL from the sampler to the posterior (Fig. 4 caption).

## Key results

- Qualitative only. "The Fed says" with no word over five letters: token masking produces "mortg", "infl", "meet" dead ends; SMC produces fluent compliant text. High-beam search returns "[The Fed says] no" (log p = −11.74 under LLaMA-7b): beam search optimizes and shows length bias, SMC samples.
- Prompt intersection of "My favorite writer is probably" and "My favorite physicist is probably": samples like "Richard Feynman.", "Ray Bradbury." Fig. 4: E[log Ẑ] rises with N (K = 3, 10 runs), and the locally optimal proposal (logits from both prompts) beats proposing from one prompt.
- The authors note that a stateless remote API makes token-level SMC "prohibitively" expensive (many calls with growing contexts).

## What survives under `claude -p` / Agent SDK (text in, text out, no log-probabilities)

The test is whether the weight G_t can be computed without the LM's probabilities.
1. **Survives: sample-from-the-model kernels with engine-computed potentials.** If M_t is "let Claude produce the next block" (sentence, clause or whole turn) and G_t is any function the engine computes on the text and its own state, the weight needs no log-probabilities: with proposal = the model itself, the model's density cancels. The hard-constraint model is exactly this, with an indicator potential. A continuous state s gives G_t^s(text) ≥ 0, e.g. exp(β(s) · h(s, block)).
2. **Survives: resampling whole partial continuations.** Cloning and culling particles is pure bookkeeping on strings. Under the SDK, a particle is a session or a forked session; cloning = `fork_session`; extending = one more call. With blocks = sentences, Algorithm 1's K-way expansion + without-replacement resampling runs on N·K calls per block.
3. **Survives: Ẑ as a measure of how far the state had to pull.** With proposal = model, Ẑ = Π_t mean(G_t) is computable from potentials alone; log Ẑ near 0 means the state's target was already likely under Claude, very negative means the state is fighting Claude. That is a text-free, per-turn "effort of steering" signal the engine can read back (a C7 reverse-channel quantity in llm-coupling-synthesis.md).
4. **Does not survive:** infilling and prompt intersection (G_t needs p(fragment | prefix) or p(token | other prompt)); token masking with importance correction (needs next-token probabilities); the twist-induced or locally optimal proposals; the KV-cache trie. Everything at token granularity is too expensive through a remote CLI anyway (authors' own remark).
5. **The seam problem remains.** Block-wise SMC needs Claude to continue a kept prefix as the same message. No assistant prefill is documented (claude-code-agent-sdk-controls.md); the prefix comes back as context text, so the kernel becomes "Claude reads its own partial reply and continues", which is a different M_t than the model's own continuation. At whole-turn granularity the seam disappears, because each turn is a natural block.

## What it offers for the emotion engine

- A principled generalization of "choose among drafts" from one step to many: the state is a sequence of potentials G_t^s over a dialogue or a multi-sentence reply, and SMC samples the path measure P^s ∝ p_Claude · Π_t G_t^s. With resampling at every block it can reach targets that single-shot best-of-N cannot reach at the same N (it prunes early and spends samples on promising prefixes).
- **Where it fits without breaking the "Claude sees no state" rule:** potentials are computed outside Claude, Claude only ever sees its own text; the admissibility criterion of llm-coupling-synthesis.md §2 (support of what Claude sees is state-independent) holds.
- **A new use: internal rehearsal.** Between user turns, the engine can run SMC over imagined continuations of the conversation in forked sessions (particles), weighted by its own predicted body consequences, and keep the surviving prefix as what it "has been thinking". Only the surviving text would enter a later context. This is my inference, not in the paper.

## What it cannot do

- No numbers on real tasks; consistency only as N → ∞.
- With proposal = model and no twists, SMC is only as good as the model's own spread: if Claude's drafts collapse, all weights are equal and the sampler returns Claude's mode (same failure as draft selection, llm-coupling-synthesis.md §3.2).
- Each resampling step multiplies calls; per-block KL to the base is still bounded by roughly log(K) per block (my reading by analogy with Beirami's best-of-N bound; the paper states no such bound).

## Relation to existing repo notes

- Extends beirami-2024-best-of-n-kl.md and nakano-2021-webgpt-best-of-n.md (single-step selection) to a sequential path measure; FUDGE (yang-klein-2021-fudge.md) is the token-level twist version, which is not available.
- Chunk selection C2 in llm-coupling-synthesis.md is this algorithm with argmax instead of resampling; Lew et al. argue sampling avoids the length bias and mode-seeking of argmax.
- See zhao-2024-twisted-smc.md for learned twists, the optimal-twist identity and the bidirectional bounds.

## Verdict

Adopt the sample-from-the-model, engine-potential, resample-whole-blocks form of SMC as the multi-step generalization of draft selection. It needs no log-probabilities. It does not change Claude's processing within a call; it changes which of Claude's paths survive.
