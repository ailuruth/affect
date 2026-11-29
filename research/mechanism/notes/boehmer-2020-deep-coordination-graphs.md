# Deep coordination graphs (Böhmer, Kurin & Whiteson 2020)

Citation: W. Böhmer, V. Kurin, S. Whiteson. "Deep coordination graphs." *ICML* 2020 (PMLR 119). arXiv:1910.00091 (v4).

What I read: the arXiv PDF: abstract, introduction, §2.2 (coordination graphs, eq. 2), §3 Method (design principles, the low-rank payoff, permutation invariance) and §5.1 relative overgeneralization with Figures 2-3, read closely; the StarCraft II results and appendices skimmed. Chosen for item 5 as the multi-agent RL work in which a pairwise relational object (a payoff matrix per pair of agents) is factored by rank and the effect of rank is measured.

## The object
- Joint value of n agents as a coordination graph: Q(a) = (1/|V|) Σ_i f^i(a_i | h^i) + (1/|E|) Σ_{(i,j)∈E} f^{ij}(a_i, a_j | h^i, h^j). Utilities f^i per agent, payoffs f^{ij} per pair, maximised by message passing.
- All utilities and payoffs share one recurrent network h^i_t; payoffs condition only on the two agents' histories.
- **Low-rank payoff:** f^{ij}(a_i, a_j) := Σ_{k=1..K} f̂_k(a_i | h^i, h^j) · f̄_k(a_j | h^i, h^j). Rank K = min(|A_i|, |A_j|) is unrestricted; lower ranks share parameters and updates ("similar to how singular values and vectors represent matrices").
- Permutation invariance by averaging f^{ij} with (f^{ji})ᵀ, which "retains the ability to learn asymmetric payoff matrices".

## Results
- Predator-prey, 8 agents, 8 prey, 10 × 10 grid; a capture needs two adjacent agents; a lone attempt costs p. With p = 0, DCG equals VDN (purely additive utilities). As punishment grows, VDN becomes unreliable and fails completely for p ≤ −1.5 (relative overgeneralization: during exploration the other agent acts randomly, so the additive value cannot represent that coordinated action is good).
- At p = −2: QMIX, IQL and VDN return 0; CG, QTRAN and a low-rank joint-value baseline can represent the value but learn slowly; DCG without parameter sharing fails like CG. Fully connected DCG solves the task on all seeds.
- Rank 1 to 4 payoffs "dramatically" improve sample efficiency "without any significant impact on performance" (Figure 3c; 8 seeds per condition; numbers only in the figure).

## What it offers for a relational affective state
- **What the state is.** The nearest RL precedent for "the dyadic state is a relational object, not two vectors": a matrix per pair over the two agents' options, built from both agents' histories, with a separable part (utilities) and a pairwise part (payoffs).
- **What the pairwise term buys over separable terms, measured.** An additive (concatenation-like, separable) value fails outright when the value of one agent's act depends on the other's (p ≤ −1.5); a full joint function can represent it but is sample-inefficient; a low-rank pairwise term gets both. For the engine, the analogue is: if the agent's felt response to his state depends on the relation, a separable [self, other] read-out cannot represent it at all if linear, and a full joint MLP needs much data; a low-rank relational map is the middle path, and its rank is a learnable, inspectable quantity.
- **Rank as a dial, honestly.** Low rank here is a capacity-for-sample-efficiency trade, and rank 1 already sufficed. A rank-1 relational map is "one direction of him drives one direction of me, with one sign". Higher rank is what would distinguish, say, glad-for (his good outcome → my pleasure) from resentment-free admiration (his good outcome → my approach) within one relation.
- **Emotion about him, order effects, reading through one's own body.** Not addressed.

## Limits
- Cooperative, discrete actions, shared reward; the "relation" is joint-action value, not affect or attitude, and is not signed by liking.
- Rank effects shown only in figures, on one grid-world task family.

## Relation to existing repo notes
- **altafini-2013-signed-consensus.md**: Altafini gives each edge a scalar sign; DCG gives each edge a learned low-rank matrix. A relational affective state would be DCG's per-pair matrix with Altafini's sign carried by its singular directions.
- **social-appraisal-synthesis.md**: relative overgeneralization is the RL version of "a single gain cannot represent a sign that depends on the other": when what is good for me depends on what he does, separable terms fail.

## Verdict
watch (structural precedent). It shows, with measured failure of the separable model, that a pairwise low-rank term is needed when values depend on the pair, and that low rank is enough and faster; it is not about affect.
