# Relating transformers to models and neural representations of the hippocampal formation (Whittington, Warren & Behrens 2022)

Citation: J. C. R. Whittington, J. Warren, T. E. J. Behrens. "Relating transformers to models and neural representations of the hippocampal formation." *ICLR* 2022. arXiv:2112.04035v2 (15 Mar 2022).

What I read: the arXiv v2 PDF, text-extracted, in full: §1-8 and Appendix A.1-A.6 (element-wise derivations, implementation details, task details, TEM details, related work, further cell figures' captions). The text of the Figure 5 caption and the §6 paragraphs after it came out partly garbled in extraction but were readable. Figures not seen; Figure 4 (the performance comparison) has no numbers in the text.

## The mathematical object
**TEM-t**, a causal transformer with three changes:
1. **Recurrent, action-driven position encodings**: e_{t+1} = σ(e_t W_a), W_a a learned matrix per action. The position code is path-integrated, so the same place reached by different paths should give the same e.
2. **Keys and queries from position only, values from content only**: Q = K = Ẽ = E W_e; V = X̃ = X W_x. The output y_t = softmax(ẽ_t Ẽ_{<t}ᵀ / √d) X̃_{<t}, causally masked (only past position-content pairs are in memory). In words: "what did I see the last time I was at a position like this one?"
3. Training losses as TEM: one-step sensory cross-entropy using the path-integrated g^PI, the same using the landmark-corrected g, squared error between g and g^PI, L2 on weights and on g.

**The derivation (TEM ≈ transformer).** With p_τ = flatten(x̃_τᵀ g̃_τ), M_t = Σ_τ p_τᵀ p_τ and a query q_t = flatten(1ᵀ g̃_t), one linear attractor step gives x̃^retrieved_t = Σ_τ x̃_τ ḡ_τ x̄_τ [g̃_t · g̃_τ] = g̃_t G̃ᵀ Λ_g Λ_x X̃, where ḡ_τ, x̄_τ are element sums. If the Λ's are constant (they should be, or some memories would be favoured), TEM retrieval is α g̃_t G̃ᵀ X̃: attention without the softmax. TEM's Hebbian memory is a linear-kernel Hopfield net; TEM-t uses the softmax kernel (Ramsauer et al. 2020). The appendix derives the other queries: by sensory input alone (x̃_t X̃ᵀ Λ_g Λ_x G̃, "where was I when I saw this"), and by both (an elementwise product of the two similarity terms inside the softmax, not a sum).

Implementation details that matter for a builder:
- Adaptive inverse temperature β = log(n_memories), so attention does not dilute as memories accumulate.
- LayerNorm (fixed, a z-score) on g before attention, so no memory is up-weighted.
- **Write only novel conjunctions**: a memory is added only if no stored (g, x) pair is already similar (dot product), otherwise frequently visited places dominate attention. (TEM's (p − p̂) Hebbian rule does the same softly.)
- **Drift correction by landmarks**: g_t = g^PI_t + f_θ(g^ret, g^PI)(g^ret − g^PI), with g^ret = attention keyed by x̃ over stored G. Learned path integrators drift; this is the fix.
- Multi-region conjunctions: c̃_t ← softmax((g̃_t G̃ᵀ) ⊙ (x̃_t X̃ᵀ)) C̃ (or with +). A memory neuron can bind any number of cortical populations at the cost of one more feature population, not a multiplicative blow-up.

**Biological reading (Krotov & Hopfield 2020).** Attention splits into feature neurons (the query) and memory neurons (computing the softmax), with K and V as weights between them. Memory neurons are sparsely active and look like place cells that remap randomly; feature neurons g̃ = g W_g inside hippocampus would keep their relation to grid cells. The authors call this an instantiation of hippocampal indexing theory (Teyler & Rudy 2007).

## Key results
- TEM-t learns grid-like and band-like position encodings (linear or ReLU activation) on 4- and 6-connected worlds; memory neurons look like place cells by a connected-component place metric.
- TEM-t is more sample-efficient and faster per gradient step than TEM (Fig. 4; TEM-t stopped at 20,000 updates vs TEM's reported up to 50,000). The authors say the comparison is not fair (TEM code not optimised) but "the difference is stark". No accuracy numbers are given in the text.
- Conceptual result: path-integrated position encodings are "location in a learned structure inferred on the fly"; the authors suggest the analogue for language is grammar.

## What it offers the emotion engine
- **What the state is.** The cleanest buildable form of the cognitive-map idea: a recurrent code e (or g) updated only by events, used as the key and query of an attention memory whose values are contents. It separates "where we are" from "what was there", and it is ordinary attention, so it runs in PyTorch with no bespoke attractor.
- **How emotion could form in it.** Memory neurons (softmax units over stored conjunctions) are sparse "places". If the keys are a structural affect code and the values bodily and perceptual content, a place is "this content at this position", and its retrieval is need-free content-addressed recall keyed by position. Emotion as a place would be a cluster of such memories; the paper does not show anything of this kind.
- **Reading the other through one's own body.** The multi-query structure allows retrieval keyed by the partner's position code computed with the agent's own W_a: what the agent stored at that position becomes its reading of the partner. The paper does not test it.
- **Coupling to a frozen LM without text.** This is where the paper is most useful, though only by analogy. In TEM-t the map is the transformer's position encoding. Claude cannot take an injected position encoding, so the map cannot be coupled the way the paper does it. What remains is the same attention outside Claude: a g-keyed attention over stored past utterances and events picks which stored transcript snippets enter Claude's context. The state then changes what Claude processes without being stated. The engine's omega layer already has a Snippet object made only from stored transcript text; a g-keyed retrieval would be a principled selector for it.
- **Learning from little data.** Within an environment, one write per novel conjunction. Structure learning still needs many environments.

## What it cannot do
- Same preconditions as TEM: a separate action stream with consistent composition, shared structure across environments, noise-free one-hot worlds. Drift correction needs landmarks, i.e. recurring sensory content at the same place.
- It is a recombination: a transformer with RNN position encodings (Wang et al. 2019; Liu et al. 2020 are cited for this). Its contribution is the reading, not a new operator.
- A softmax memory needs one memory neuron per stored memory (capacity linear in neurons), as the authors note.

## Relation to existing repo notes
- **teyler-rudy-2007-hippocampal-indexing.md**: that note proposes "store keys and content separately" for the engine's replay buffer. TEM-t is exactly that, with the key a path-integrated structural code. It answers the note's open question of what the key should be.
- **sun-2024-test-time-training-layers.md**, **irie-kirsch-2022-self-referential-weight-matrix.md**: same fast-weight / linear-attention family; the difference again is the key.
- **bahdanau-2014-attention.md** (in the repo index): content attention; TEM-t replaces content keys by structural keys.

## Verdict
adopt as the reference implementation of a cognitive-map memory (if any map design is pursued): keys and queries from a path-integrated code, values from content, softmax with β = log n, write only novel conjunctions, landmark correction of drift. It is not a new core; it is the right retrieval mechanism for one.
