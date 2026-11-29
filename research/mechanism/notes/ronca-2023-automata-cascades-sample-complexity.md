# Automata cascades: expressivity and sample complexity (Ronca, Knorozova & De Giacomo 2023)

Citation: A. Ronca, N. A. Knorozova, G. De Giacomo. "Automata Cascades: Expressivity and Sample Complexity." AAAI 2023 (37(8)). arXiv:2211.14028v3 (6 Mar 2023).

What I read: the arXiv v3 PDF, text-extracted: abstract, §1 (introduction and the running Minecraft-like example), the existing-results paragraph with Theorem 1 (Ishigami & Tani 1997), §7.1–7.3 (finite classes: Theorems 4–5, Corollary 1, Example 5; infinite classes: statements of Theorems 6–7 and Corollary 2), §8 related work. Skimmed: §2–6 (preliminaries; cascade, flip-flop and n-counter definitions; Theorems 2–3 on expressivity). Not read: proofs and appendices.

## The object
- **Automata cascade** A₁ ⋉ … ⋉ A_d: each component is an automaton with an **input function** (reading the external input and selected outputs of earlier components, via projection functions), a semiautomaton, and an output function. Components can be any automata; with **prime** components (flip-flops; n-counters for groups) Krohn–Rhodes gives expressivity guarantees.
- **Theorem 2.** Every automaton is captured by a simple cascade of prime automata; every group-free automaton by a simple cascade of flip-flops.
- **Classes** A(Φ, Δ, Θ; a, m): input functions Φ, semiautomata Δ, output functions Θ, arity a, dependency degree m.

## Theorems (sample complexity)
- **Thm 1 (Ishigami & Tani 1997, cited).** n-state acceptors over k letters: sample complexity Θ(k · n · log n). States are what costs data.
- **Thm 4.** |A| ≤ |π^a_m| · |Φ| · |Δ| · |Θ|; S(A) ∈ O(log|π^a_m| + log|Φ| + log|Δ| + log|Θ|).
- **Thm 5.** For a cascade of d components, S(C) ∈ O(d · (log|π^a_m| + log|Φ| + log|Δ| + log|Θ|)) (maxima over components). **Cor. 1**: with the per-component quantities fixed, S(C) ∈ O(d log d). The number and size of each component's states plays no role, only how many candidate semiautomata there are (|Δ|).
- **Thm 7 / Cor. 2 (infinite classes, e.g. neural input functions over ℝⁿ).** S(C) ∈ O(d · w · log(d · w · M · |Π| · |Γ|)), w the parameter count of a component's functions, M the maximum string length; again O(d log d) with the rest fixed.
- **Example 5.** d sub-tasks done in any order then a final one: a cascade of d flip-flops with monotone-DNF input functions has sample complexity O(d²), while the minimal automaton has Ω(2^d) states, so learning it as a flat automaton would need data exponential in d.

## What it offers an event-driven affective state
- **The sample-efficiency argument for a cascade of flip-flops, quantified.** If affect is a set of semi-independent switched components (has he disclosed something hard; has the agent answered it; did the last exchange end in warmth or in friction; …), the product state space is exponential, but a cascade learns with data linear in the number of components. This is the strongest available argument that structure buys data efficiency, which the brief's "learning from little data" needs.
- **Neural input functions are allowed** (Thm 7): the "which events set or reset this component" part can be a network over frozen event embeddings, while the hold-and-switch part stays a flip-flop.

## What it cannot do
- Bounds are for empirical-risk minimisation over the class; no algorithm is given for finding the minimiser (search over cascades is combinatorial).
- Assumes labelled outputs per sequence; for an affect state without labels the "output" would have to be a predictive target (the partner's next response, the agent's own body), which the theory does not address.
- Says nothing about continuous dynamics or gradient training.

## Relation to repo notes and the current core
- **george-2021-cscg.md.** CSCG learns one flat clone graph: states cost data (capacity M per symbol, many EM restarts). This paper says factored, cascaded state costs data per component instead.
- **whittington-2020-tem.md.** TEM's shared structure cost "~200–300 environments"; a cascade prior is a different way to share structure (by component type, not by map).
- **foundations/design-cayley-ledger.md.** The core's learned parts are per-channel and fitted per function (gate, g_o, L_d, q̂); none is a switched component. A cascade of T-driven flip-flops would be a new learned part whose data cost this paper bounds.

## Verdict
Supporting source. The only formal sample-complexity statement I found for Krohn–Rhodes-structured models: linear in the number of components, against exponential for flat automata.
