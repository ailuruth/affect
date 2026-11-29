# The illusion of state in state-space models (Merrill, Petty & Sabharwal 2024)

Citation: W. Merrill, J. Petty, A. Sabharwal. "The Illusion of State in State-Space Models." ICML 2024 (PMLR 235). arXiv:2404.08819v3 (5 Mar 2025). Code: jpetty.org/ssm-illusion.

What I read: the arXiv v3 PDF, text-extracted. In full: abstract, §1–7 (background, state tracking as word problems, the chess reduction, the TC⁰ theorems for non-gated and diagonal SSMs, the two extensions, experiments, conclusion). Appendix C (simultaneously diagonalizable SSMs, Theorem 4.6 and Lemma C.2) read in part; Appendix A (log-precision floats, iterated product and matrix powering in TC⁰), B (S6 parameterisation) and D (nonlinearities in TC⁰) read at heading/statement level only. Figure 3 read through its caption and the text (axes: sequence length 5–20, minimum layers 1–4); no per-point numbers are quoted.

## The object
- **Generalised linear SSM layer** (Def. 2.1): h_i = Ā_i h_{i−1} + B̄_i x_i, y_i = C_i h_i + D_i x_i, with Ā_i, B̄_i, C_i, D_i possibly functions of x_i. Convolutional form h_i = Σ_{j≤i} (Π_{k=j+1}^{i} Ā_k) B̄_j x_j (product unrolled greatest-to-least; order matters only through non-commuting Ā's).
- **State tracking = word problem** (Def. 3.1): for a finite monoid (M, ·), map m₀m₁…m_k to the product m₀·m₁·…·m_k. Parity is the word problem of Z₂ ("a world with a single light switch").
- **Complexity facts used**: Transformers are in L-uniform TC⁰ (Merrill & Sabharwal 2023, cited); simulating finite automata and the word problem of any non-solvable group (Barrington 1989, cited) are NC¹-complete; S₅ is canonical; the authors test A₅ (smallest non-solvable), against A₄ × Z₅ (non-abelian solvable) and Z₆₀ (abelian), all of order 60.

## Theorems
- **Lemma 4.1.** A log-precision generalised linear SSM is in L-uniform TC⁰ if (1) every interval product Π_{i=j}^{k} Ā_i is TC⁰-computable and (2) the per-step matrices are TC⁰-computable from x_i.
- **Thm 4.2 (non-gated).** Ā_i = Ā fixed ⇒ TC⁰ (matrix powering is in TC⁰). Corollary 4.3: S4.
- **Thm 4.4 (diagonal).** Ā_i = diag(ā_i) ⇒ TC⁰ (iterated products of diagonals reduce to iterated scalar products). Corollary 4.5: S6/Mamba (Ā_i = exp(δ_i A), A diagonal).
- **Thm 4.6 (simultaneously diagonalisable).** Ā_i = W diag(ā_i) W⁻¹ with W fixed ⇒ TC⁰.
- **Corollary 4.7.** Unless TC⁰ = NC¹, no log-precision S4 or S6 SSM of fixed depth solves the S₅ word problem or any NC¹-hard problem. Prop. 3.3 / Cor. 3.4: chess state tracking in (source, target) notation is NC¹-complete by an NC⁰ reduction from S₅; similar reductions are claimed for code evaluation and entity tracking (format-dependent).
- **Thm 5.1 (RNN-SSM).** h_i = sgn(Ā h_{i−1} + B̄ x_i): one layer recognises every regular language (standard automaton-in-RNN constructions); parallelising it is unclear.
- **Thm 5.2 (input-dependent S4, IDS4).** Ā_i = π_A(x_i), an affine map of the input interpreted as a d×d matrix: one layer recognises every regular language (with a start symbol), by setting Ā_σ to the Boolean transition matrix of the DFA's transition monoid element δ_σ, so that matrix products are monoid composition. Iterated products of general matrices are not known to be in TC⁰, and a log-depth scan still parallelises training. Cor. 5.3: such one-layer models express S₅ and are not in TC⁰.

## Key results
- Tagging task on A₅, A₄ × Z₅ and Z₆₀ (label at each step = running product). Single-layer RNN and IDS4 solve all three for every tested length; Transformer, S4 and Mamba need depth that grows with sequence length "for the non-commutative groups", including the solvable A₄ × Z₅ (which TC⁰ could express); S4 and Mamba need no more layers, and often fewer, than the Transformer.
- IDS4 initialised as α(x) ∼ I + N(0, σ²) so transitions start near identity.
- The authors: SSMs "can only solve simple state-tracking problems for which shallow shortcuts exist (Liu et al., 2023)"; the "state" in S4/Mamba is an illusion as far as expressivity goes.

## What it offers an event-driven affective state
- **The sharp line is commutativity of the transition matrices, not recurrence.** Diagonal (and simultaneously diagonalisable) transitions commute; then the event-to-state map is a sum of decayed input contributions, and the only order information is in the decay weights. That is the formal version of the dyadic-map-memory failure and also of the current core's traces: a gated diagonal model can tell "bad then good" from "good then bad" only through *which contribution has decayed more*, a recency contrast, not through a state-dependent transformation.
- **What a non-commuting per-event matrix buys, stated as an object.** Thm 5.2's construction is the whole idea in one line: assign each event e a matrix Ā(e), and the state after any sequence is Ā(e_t)…Ā(e₁)h₀. Learning the map e ↦ Ā(e) is learning a representation of the transformation monoid of events; any unseen sequence is evaluated by multiplication, which is exact compositional generalisation *if* the per-event matrices are right. Relief vs disappointment becomes the commutator Ā(good)Ā(bad) − Ā(bad)Ā(good) ≠ 0, which can be measured on the learned model.
- **Parallel training is kept.** Products of input-dependent matrices are associative, so a parallel scan applies; only the per-step cost rises (d³ for dense d×d).

## What it cannot do
- Worst-case expressivity only: says nothing about what is learnable from little data or about which structured matrix families are trainable at scale (the paper leaves "practically viable" open).
- No continuous-input semantics: the IDS4 construction uses Boolean matrices for a known DFA; nothing about learning a semigroup whose elements are noisy, continuous, or approximately idempotent (resets).
- Affective dynamics likely need resets and saturation more than permutation groups; S₅-hardness is the wrong benchmark for that need. The paper's diagnosis covers both, but its experiments test only groups.
- The paper does not address finite-precision limits of gated diagonal models (positive eigenvalues, parity); see grazzi-2024.

## Relation to repo notes and the current core
- **gu-2020-2021-hippo-s4.md.** S4 is exactly the non-gated case (Thm 4.2): its memory is a matrix power applied to inputs, i.e. a fixed convolution. The HiPPO "optimal polynomial projection" view is a weighted bag of the past.
- **chang-2019-antisymmetricrnn.md.** AntisymmetricRNN puts W − Wᵀ inside tanh with the input additive: a nonlinear RNN (Thm 5.1 class), so it can track state, but its transition is not input-dependent as a linear operator; it is not parallelisable by a scan.
- **sun-2024-test-time-training-layers.md, irie-kirsch-2022-self-referential-weight-matrix.md.** Fast-weight states are matrix-valued; whether they escape TC⁰ depends on whether the per-token update is a non-commuting, non-diagonal linear operator (see grazzi-2024 for TTT-Linear/DeltaNet's eigenvalue limit).
- **foundations/design-cayley-ledger.md.** The core's slow state is per-channel (diagonal across channels) with fixed or input-gated decays: inside Thm 4.2/4.4's class. The Cayley wrap is a static operator on the fast fibre, outside the state recurrence.

## Verdict
Essential negative result. It moves the question from "recurrent or not" to "do the per-event transition operators commute (are they simultaneously diagonalisable)?", and gives the minimal positive object: input-dependent, non-diagonal transition matrices composed by a scan.
