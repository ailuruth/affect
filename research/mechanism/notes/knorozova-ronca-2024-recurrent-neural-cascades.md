# On the expressivity of recurrent neural cascades (Knorozova & Ronca 2024)

Citation: N. A. Knorozova, A. Ronca. "On The Expressivity of Recurrent Neural Cascades." AAAI 2024 (vol. 38, pp. 10589–10596). arXiv:2312.09048v2 (6 Sep 2024).

What I read: the arXiv v2 PDF, text-extracted. In full: abstract, introduction, Part I (dynamical systems, RNCs, automata, algebraic automata theory background), Part II (homomorphisms for dynamical systems, symbol grounding, abstract neurons), Part III (all expressivity theorems, propositions on sign/tanh flip-flop and C₂ neurons), related work, conclusions. Appendix: theorem/lemma statements scanned (Lemmas 9–12, Props. 10–11 on toggle neurons); proofs not read. Not read: the follow-up arXiv:2405.11657 (RNCs with identity).

## The object
- **Dynamical system** S = ⟨U, X, f, x_init, Y, h⟩, metric spaces, f and h continuous; x_t = f(x_{t−1}, u_t).
- **Network** vs **cascade**: in a cascade the i-th component reads the input and the states of components 1..i−1 only (no cyclic dependency; half the connections of a fully connected net).
- **Core recurrent neuron**: f(x, u) = α(w·x ⊕ v), scalar state, scalar weight w; ⊕ = + (first order) or × (second order); preceded by a feed-forward input function β(u).
- **Homomorphism of dynamics** (Def. 4): a continuous surjection ψ: X₁ → X₂ with ψ(f₁(x,u)) = f₂(ψ(x),u); D₁ homomorphically represents D₂ if some subdynamics of D₁ maps onto D₂. Prop. 1: then any system with dynamics D₂ has an equivalent system with dynamics D₁. Prop. 2: if S₁ is equivalent to a canonical (connected, reduced) system S₂ with finite output, S₁'s dynamics homomorphically represent S₂'s.
- **Symbol grounding** (Defs. 6–7): continuous surjection λ: Z ⊆ ℝⁿ → Λ; robust if each letter owns a ball of non-zero radius. This is how continuous inputs/outputs are tied to an alphabet.
- **Abstract flip-flop neuron** (Def. 8): inputs split into three disjoint closed intervals V_set, V_reset, V_read; states into two disjoint closed intervals X_low, X_high; f(X, V_set) ⊆ X_high, f(X, V_reset) ⊆ X_low, f(X_high, V_read) ⊆ X_high, f(X_low, V_read) ⊆ X_low.
- **Abstract G neuron** (Def. 9): for a group G = ({1..n}, ∘), input intervals V_j and state intervals X_i with f(X_i, V_j) ⊆ X_{i∘j}.

## Theorems
- **Thm 1 (Krohn–Rhodes, via Dömösi & Nehaniv 2005 Thm 3.1, cited).** Every semiautomaton is homomorphically represented by a cascade of prime semiautomata (flip-flops and simple grouplike); every **group-free** semiautomaton by a cascade of flip-flops only (and conversely).
- **Thm 2 (Letichevsky, cited).** With cyclic dependencies (a network), flip-flops suffice for every semiautomaton.
- **Lemmas 1–2.** Every flip-flop (G) semiautomaton is homomorphically represented by a flip-flop (G) neuron with arbitrary core; cascades/networks of them by cascades/networks of the corresponding neurons.
- **Prop. 3 (sign).** w > 0, states {−1, +1}, reset input < w(−a−1), read ∈ (w(a−1), w(1−a)), set > w(a+1), some a ∈ (0,1): a flip-flop neuron.
- **Prop. 4 (tanh).** f(x) = tanh(w·x), **w > 1**, X_low = [−1, f(a)], X_high = [f(b), 1] with a − f(a) > b − f(b); reset < w(a−1), read ∈ (w(b − f(b)), w(a − f(a))), set > w(b+1). The read interval (the noise tolerance of holding) is widest where f′ = 1.
- **Thm 3.** Every group-free regular function is implemented by an RNC of flip-flop neurons, e.g. sign or tanh with positive weights.
- **Lemma 3 / Lemma 4 / Thm 4.** A non-group-free semiautomaton needs, for some constant input, states that alternate forever; a sign or tanh neuron with positive weight under a convergent input converges; so **no RNC of positive-weight sign/tanh neurons implements any regular function that is not group-free**.
- **Thm 5.** RNCs of sign/tanh neurons with positive weight implement **exactly** the group-free (= star-free) regular functions.
- **Thm 6.** RNNs (cyclic connections allowed) of flip-flop neurons, e.g. sign/tanh, implement every regular function.
- **Thm 7.** A single sign or tanh neuron with negative weight implements a non-group-free function (a two-state "toggle"); conjectured not to implement a genuine grouplike semiautomaton.
- **Props. 5–6.** Second-order neurons α(w·x·v) with sign or tanh are C₂ neurons; so RNCs with them recognise non-star-free languages. In principle RNCs reach all regular languages once neurons implementing the needed simple groups are available.

## Key results
Theory only; no experiments. Stated advantages of cascades: fewer connections, hence lower VC dimension (Koiran & Sontag, cited) and better sample complexity; constructive learning (adding one neuron at a time, recurrent cascade correlation); automata cascades have favourable sample complexity (see ronca-2023).

## What it offers an event-driven affective state
- **Hysteresis is one self-excitatory neuron with w > 1.** Prop. 4 is a precise, checkable condition for a bistable unit that holds its value under an interval of "neutral" inputs and switches only under sufficiently strong set/reset inputs. That is a mood unit with an explicit noise tolerance (the width of V_read) and explicit switching thresholds. It holds indefinitely, with no time constant.
- **A structural guarantee about cycles.** Positive-weight cascades are exactly group-free: they cannot oscillate or count, but can represent any order-dependent, reset/hold behaviour (star-free = first-order logic over the event sequence, LTL on finite traces). Making a component able to cycle (C₂ toggle) is an explicit, local design choice (a negative or second-order weight). For the repository's type rule (T1, L6: no counts from T events), a positive-weight cascade over T events is admissible by construction; group neurons would be the only place counts could enter.
- **Continuous inputs handled properly.** Symbol grounding and continuous homomorphisms give the exact sense in which a real-valued network "is" a finite automaton: closed state intervals that the dynamics map into each other. This is the bridge needed to apply the holonomy decomposition to a learned continuous state.
- **Relief vs disappointment.** In a cascade, a lower neuron's input function β reads the upper neurons' states; the same event drives it with a different effective input depending on mood, which is the cascade dependency function in neural form. Everything star-free about the order of salient events is expressible.

## What it cannot do
- Expressivity only: nothing on learning such cascades from data, on gradient training of bistable units (bistability makes gradients vanish across switches), or on how many neurons a real task needs.
- Scalar-state neurons; group neurons beyond C₂ are left open.
- Sequential (cascade depth = number of neurons), so no parallel-scan training as stated.

## Relation to repo notes and the current core
- **hochreiter-schmidhuber-1997-lstm.md.** LSTM's gated cell is a learned soft flip-flop; this paper gives the exact conditions for sign/tanh units and the expressivity class of cascades of them.
- **koutnik-2014-clockwork-rnn.md.** Clockwork's slow-to-fast block-triangular wiring is a cascade (no dependency of slow modules on fast ones), driven by a clock rather than by events.
- **yamashita-tani-2008-mtrnn.md** (repo). Multiple-timescale RNNs get time scales from leak constants; cascades of flip-flop neurons get them from reset statistics.
- **foundations/design-cayley-ledger.md.** The core's slow variables are leaky (|w| < 1 effectively), so none is a flip-flop: every held value decays to rest. The one latch (hurt h ← max(h, v_w)) is a set operation without a reset other than decay. A w > 1 unit on T inputs would be the minimal change that gives true hold-and-switch.

## Verdict
Core source for the hysteresis question. It gives the exact neuron-level conditions for flip-flops, proves that positive-weight cascades are exactly the group-free (order-dependent, non-counting) functions, and supplies the continuous-to-finite homomorphism needed to read a learned network as a semigroup.
