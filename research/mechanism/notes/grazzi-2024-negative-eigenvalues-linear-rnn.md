# Unlocking state-tracking in linear RNNs through negative eigenvalues (Grazzi, Siems, Zela, Franke, Hutter & Pontil 2024)

Citation: R. Grazzi, J. Siems, A. Zela, J. K. H. Franke, F. Hutter, M. Pontil. "Unlocking State-Tracking in Linear RNNs Through Negative Eigenvalues." ICLR 2025. arXiv:2411.12537v5 (18 Mar 2025). Code: github.com/automl/unlocking_state_tracking.

What I read: the arXiv v5 PDF, text-extracted. In full: abstract, §1–6 (introduction, related work, background, theory, experiments, conclusion and limitations); Appendix C.4 (the Krohn–Rhodes statement used) and C.5 (proof of Theorem 4). Not read: Appendix A (notation, Table 1 details), B (proofs of Theorems 1–2), C.1–C.3 (rotation representations, proof of Prop. 1, proof of Theorem 3), D (two-layer reflections for mod m), E (experimental details, extra tables and figures). Sarrof et al. 2024, Peng et al. (RWKV-7) and Irie et al. 2021/2023 are cited here and not read by me.

## The object
- **Linear RNN layer** (eq. 1): H_i = A(x_i) H_{i−1} + B(x_i), ŷ_i = dec(H_i, x_i), H ∈ ℂ^{n×d}. Table 1: Mamba A = Diag(exp(−Δ_t ⊙ exp(w₁,ᵢ))); GLA A = Diag(α_t); DeltaNet A = I − β_t k_t k_tᵀ (generalised Householder, GH). All have eigenvalues in [0, 1].
- **One layer is an automaton** A_lin = (Σ, ℋ, H₀, δ_lin), δ_lin(H, w) = A(w)H + B(w); it **implements** an FSA A if there is a surjection g: ℋ → Q with δ(g(H), w) = g(A(w)H + B(w)) (an automaton homomorphism; Maler & Pnueli 1994 Def. 3, cited).
- **The proposal** (eq. 2): A⁻_diag(x) = Diag(2s(x) − 1), A⁻_GH(x) = I − 2φ(x)v(x)v(x)ᵀ: eigenvalues extended from [0,1] to [−1,1], norm still ≤ 1. For DeltaNet: multiply β by 2. With β = 2 the GH matrix is a reflection.
- **Householder products** (eq. 3): 𝓜ⁿ_k(Ω) = {C₁…C_k : C_i = I − β_i v_i v_iᵀ, 1 − β_i ∈ Ω, ‖v_i‖ = 1}.

## Theorems
- **Thm 1 (parity).** A finite-precision LRNN with finitely many layers recognises (11)* for all lengths only if some layer has some A(x) with an eigenvalue λ ∉ [0, ∞) (negative, or non-real). Idea: with eigenvalues ≥ 0, k ↦ H_k is eventually constant in finite precision on input 1^k, while parity alternates.
- **Thm 2 (modular counting).** Counting mod m (m not a power of 2) needs, in some layer i, a product A(x₁)…A(x_{2^{i−1}}) with a non-real eigenvalue. Hence diagonal or triangular real matrices cannot count mod 3, even with negative eigenvalues.
- **Prop. 1.** (1) every N ∈ 𝓜ⁿ_k([−1,1]) has ‖N‖ ≤ 1; (2) every M with ‖M‖ ≤ 1 is in 𝓜ⁿ_{3n}([−1,1]); orthogonal M is in 𝓜ⁿ_n({−1,1}) (Cartan–Dieudonné), permutations in 𝓜ⁿ_{n−1}({−1,1}); (3) eigenvalues of N ∈ 𝓜ⁿ_k((−1,1]) are 1 or |λ| < 1, and for k ≤ 2 with Ω = [0,1] they are real in [0,1] — so DeltaNet-type products with positive β can never be reflections or rotations.
- **Thm 3.** Every FSA whose transition monoid is a group is implemented by one LRNN layer with A: Σ → 𝓜ⁿ_{k−1}({−1,1}), n = least degree of a faithful permutation representation, k = the maximum number of states moved by one input symbol. Cyclic Z_m: A: Σ → 𝓜²₂([−1,1]) (2-D rotations); parity: A ∈ {−1, 1}.
- **Thm 4.** LRNNs with transitions that are products of GH matrices with eigenvalues in [−1,1] recognise every regular language: every FSA is implemented by s ≤ 2^{|Q|} layers, n ≤ |Q|, A: ℝ^l → 𝓜ⁿ_n([−1,1]). Proof (C.5): Krohn–Rhodes cascade of permutation-reset automata (Thm 5 = Maler & Pnueli Thm 4); each layer implements one component: permutation inputs → permutation matrices with B = 0; **reset inputs → A = 0 and B = e_{q(w)}**; the layer output passes its state to the next layer (the cascade's dependency). The zero matrix costs n GH factors; the authors note a diagonal gate gives it in one, pointing to GH-plus-diagonal mixtures (Gated DeltaNet, RWKV-7).

## Key results (numbers)
- Chomsky-hierarchy tasks, train lengths 3–40, test 40–256, best of 3, scaled accuracy (Table 3). Parity: Transformer 0.022, mLSTM 0.087, sLSTM 1.000, Mamba[0,1] 0.000 → Mamba[−1,1] 1.000, DeltaNet[0,1] 0.017 → DeltaNet[−1,1] 1.000. Mod arithmetic without brackets: 0.031, 0.040, 0.787, 0.095 → 0.241, 0.314 → 0.971. With brackets (context-free, outside the theory): 0.067, 0.114, 0.178, 0.123 → 0.116, 0.194 → 0.260.
- S₅ word problem (train length 32): with only swaps (and identity) as inputs, one-layer DeltaNet[−1,1] learns the task and extrapolates; DeltaNet[0,1] with 5 layers barely beyond training length. Adding 3-cycles drops all models; 5-layer DeltaNet[−1,1] still best. Four tokens per permutation lets 5-layer DeltaNet[−1,1] extrapolate to ~length 200 (~50 permutations). Mamba poor in all setups.
- Language modelling (FineWeb 100B): DeltaNet 340M/1.3B and Mamba 370M with [−1,1] train stably at unchanged learning rate; validation perplexity comparable or slightly worse; DeltaNet[−1,1] lower perplexity on code and math; Mamba[−1,1] worse there.
- Limitation stated: [−1,1] is incompatible with log-space cumulative products used by Mamba2/GLA/mLSTM; hypothesised trade-off between state tracking and associative recall.

## What it offers an event-driven affective state
- **Reset and permutation are both available inside one stable linear family.** Thm 4's proof is a recipe: an event that switches mood is A(e) = 0, B(e) = target (a reset to a learned state); an event that reversibly re-arranges sub-states is a permutation/reflection; neutral ticks are A = I, B = 0 (hold). With a scalar gate g ∈ [0,1] in front (Gated DeltaNet style), a soft reset is A = g·(…), which is exactly hysteresis with an event-controlled release: the held value persists under g = 1 and is replaced only when an event drives g → 0.
- **What negative eigenvalues mean for affect.** A −1 eigenvalue is an alternation: the same event, repeated, flips a sub-state back and forth (whose turn it is; an "again?" that reverses the previous reading). Complex eigenvalues are cycles of length > 2. These are the only ways a linear recurrence can represent periodic structure in finite precision (Thms 1–2). Whether affect needs them is an empirical question; turn alternation is the obvious candidate.
- **Order dependence beyond recency in one layer.** With non-diagonal A(e), the same event rotates the current content into a direction that depends on that content (relief = A(good)·[distress state]), not only rescales it. A diagonal model needs a nonlinear decoder or more layers to express the same interaction.
- **Stability guaranteed by construction** (‖A‖ ≤ 1): no explosion over arbitrarily long event histories, which matters at 2 Hz over multi-hour sessions.

## What it cannot do
- The positive results are representability; learning group structure from data is hard even on synthetic tasks (3-cycles in S₅ defeat all tested models).
- Only discrete inputs, supervised state. No account of learning which events are resets from unlabeled, continuous event embeddings.
- Thm 4 needs up to 2^{|Q|} layers and width |Q|; the decomposition is not learned, it is proved to exist.
- **Repo-rule conflict.** A cyclic component driven by T events is a counter mod m. The core's type rule T1 and lesson L6 ("an integrator of T values is itself a count") forbid counts in T fields. Resets and flip-flops (holding the content of the last salient event) do not count; group components do. So within the repository's own rules the admissible part of this algebra is the aperiodic (reset) part, unless the operator relaxes T1 for cyclic components.

## Relation to repo notes and the current core
- **sun-2024-test-time-training-layers.md.** TTT-Linear's transition is GH with eigenvalues in [0,1] (listed here with DeltaNet): it cannot do parity in finite precision (Thm 1). Extending its step size range to [0,2] is the same fix.
- **irie-kirsch-2022-self-referential-weight-matrix.md.** Grazzi et al. cite Irie et al. as getting state tracking by making DeltaNet's recurrence nonlinear (self-referential), at the cost of parallelism; the negative-eigenvalue route keeps linearity.
- **chang-2019-antisymmetricrnn.md.** Antisymmetric W gives purely imaginary eigenvalues of the Jacobian (rotation generators); here rotations come from products of two reflections, input-dependent and outside any nonlinearity.
- **foundations/design-cayley-ledger.md.** The Cayley transform maps skew-symmetric matrices to SO(n) (det +1) and contractions to a conic sector (the wrap). Neither gives a reflection (det −1) or a reset (rank drop); for state tracking those are exactly the missing pieces. Using the wrap's Cayley machinery for a state recurrence would give a pure group (no forgetting), which for the ledger would be a conserved route: anything his face wrote would never decay.

## Verdict
Core source. The precise statement of what eigenvalue range and matrix structure are needed for alternation (parity), cycles (mod m) and arbitrary regular state (Krohn–Rhodes via GH products with resets), with evidence that the change is free at LM scale.
