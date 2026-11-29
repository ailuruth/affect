# Rational Transductors (Mohri 2026, preprint)

Citation: M. Mohri. "Rational Transductors." arXiv:2602.07599v2 [cs.LG] (14 Oct 2026). Preprint; I found no peer-reviewed version.

What I read: the arXiv v2 PDF, text-extracted: abstract, §1 (introduction and related work), §2.3 (parameterisation of transition matrices, including the Cayley form, shared bases, parallel combination and the "Universal Transductor" mixture of orthogonal and stochastic heads), Theorem 10 with its proof and the following discussion (§4.3), §6.2 (Unified Scaled Cayley Parameterisation), §6.3 (near-identity initialisation), §7.1–7.2 (modulo counting and length generalisation). Not read: §2.1–2.2, 2.4–2.5 (except where quoted in the theorem), §3, §4.1–4.2, 4.4–4.5, §5 (learning theory: random rational features, optimisation, generalisation), §7.3–7.5, §8, appendices. The theorem statements of §4–5 were seen only as a list of titles.

## The object
- A Transformer with a "sidecar" stream: a weighted-finite-automaton recurrence h_t = M_{x_t} h_{t−1} (matrix-valued, input-dependent) whose states are injected into attention ("Deep Rational Injection"). Training by an associative scan, O(L + log T) parallel depth.
- **Transition families** (§2.3): diagonal-plus-low-rank M_σ = D_σ + U_σV_σᵀ; **orthogonal via Cayley**, A_σ = W_σ − W_σᵀ, M_σ = (I + A_σ)(I − A_σ)⁻¹ ∈ SO(d); shared basis M_σ = Σ_k a_{σ,k} B_k; direct sums of heads.
- **Universal Transductor**: parallel **orthogonal (Cayley) heads** ("counting/memory", groups) and **stochastic (column-stochastic) heads** ("switching/logic", resets), concatenated.
- **Scaled Cayley** (§6.2): M_t = g_t · (I + A_t)(I − A_t)⁻¹, g_t = 1 for conservation (counting), g_t = σ(θ_t) < 1 for fading memory. Remark: Cayley gives det +1 only (no reflections); the author reports that d ≥ 3 lets reflections be embedded as rotations in higher dimension.
- Near-identity initialisation (M_σ ≈ I): start as a near-perfect integrator and learn to forget.

## Theorem 10 (representational completeness via Krohn–Rhodes)
For any DFA there is a finite-depth, finite-width stacked Rational Transductor that exactly simulates it, realising the decomposition with **orthogonal heads for the simple groups** (permutation matrices), **stochastic heads for the reset components** (a constant map q ↦ a is the column-stochastic rank-one e_a 1ᵀ; the flip-flop monoid U₂ with d = 2), and **FFNs between layers for the cascade dependency functions**. The proof notes that holding the most recent reset symbol needs the recurrence: unique-hard / finite-precision softmax attention cannot attend to the rightmost occurrence (Jerad et al. 2025, cited). The author also notes a single stochastic head with d = |Q| simulates the DFA directly; the cascade form is of interest "for the division of labor it exhibits".

## Key results
- Modulo-5 counting, ≈ 25k parameters, trained at L = 50, tested to 500: a 2-layer Transformer with learned positions collapses to chance (20%) as length grows; a 2-layer transductor with one Cayley head (d = 8, g = 1, no positional encoding) is at 100% at all lengths (5 seeds, s.d. < 0.01%). Trained at 40, tested to 1000: the same pattern (§7.2).

## What it offers an event-driven affective state
- **The cleanest statement of the "two kinds of head" design**: groups as norm-preserving rotations, resets as stochastic (rank-collapsing) maps, cascaded by feed-forward glue. That is the Krohn–Rhodes split written as an architecture, and it maps onto the affect needs directly: stochastic heads for mood switches with hold (hysteresis), orthogonal heads for cycles (alternation, rhythm), the glue for "the meaning of an event depends on the mood".
- **The Cayley transform, used for the state.** The same transform the current core uses in its wrap here parameterises orthogonal transitions; the scaled version adds one scalar gain per event for decay. This shows what the core's Cayley machinery would and would not give if moved into the slow state: rotations and uniform decay, no resets and no reflections.

## What it cannot do
- Preprint, single author, experiments only on modular counting (and, per the table of contents, integer addition) at ≈ 25k parameters; the claims of algebraic "necessity" of the two head types go beyond the proof, which is an existence construction (and itself notes that one stochastic head suffices).
- A stochastic head is a probability-vector recurrence: a learned (soft) finite automaton; it needs its state dimension to cover the automaton's states.
- Nothing on continuous, noisy event streams or small data.

## Relation to repo notes and the current core
- **foundations/design-cayley-ledger.md.** The wrap (revisions 1–8) is y = 2K^{1/2}S(I+S)^{−1}K^{1/2}u, the Cayley image of a contraction S, used to place the fast fibre in a conic sector. Here (I + A)(I − A)⁻¹ maps skew A to SO(d). Same transform, two roles: a gain bound on an input–output operator versus a norm-preserving state transition. A conserving (g = 1) state component would never forget; under the ledger's rules any of his face that reached it would be a permanent cross-session route, so such a component could only take T inputs.
- **chang-2019-antisymmetricrnn.md.** Skew-symmetric generators again: Chang uses them inside tanh (continuous-time, imaginary spectrum); here the Cayley image of a per-event skew matrix gives an exact rotation per event.
- **siems-2025-deltaproduct.md, grazzi-2024-negative-eigenvalues-linear-rnn.md.** Same Krohn–Rhodes construction (permutations plus resets with gating); DeltaProduct reaches orthogonal matrices through Householder products (reflections included), Mohri through Cayley (rotations only).

## Verdict
Watch (preprint). Useful as the explicit "orthogonal heads for groups, stochastic heads for resets, FFN glue for the cascade" architecture and for the Cayley-for-state parameterisation; evidence is thin.
