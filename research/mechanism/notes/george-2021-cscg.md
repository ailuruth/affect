# Clone-structured cognitive graphs (George, Rikhye, Gothoskar, Guntupalli, Dedieu & Lázaro-Gredilla 2021)

Citation: D. George, R. V. Rikhye, N. Gothoskar, J. S. Guntupalli, A. Dedieu, M. Lázaro-Gredilla. "Clone-structured graph representations enable flexible learning and vicarious evaluation of cognitive maps." *Nature Communications* 12:2392, 2021. doi:10.1038/s41467-021-22559-5. PMC8062558.

What I read: the PMC full HTML text, in full: Abstract, Introduction, the model sections (dynamic Markov coding, cloned HMM, neural circuit, action-augmented CSCG, planning), all Results, Discussion, and Methods (EM equations, computational savings, smoothing, inference, every experiment's details, the online EM variant). Figure captions as text. Not read: the Supplementary Information (Supplementary Results on larger rooms, learning without actions, SR comparisons; Supplementary Methods for hierarchical planning).

## The mathematical object
A **cloned hidden Markov model with actions**.
- Observations x_n ∈ {1..E} (discrete symbols), actions a_n ∈ {1..N_a} (integers with unknown meaning, "reported by proprioception"), hidden states z_n ∈ {1..H}, H = M·E.
- **Clone structure**: each hidden state emits exactly one symbol, deterministically. The set C(j) of hidden states emitting j are the *clones* of j (M per symbol, allocated up front as a capacity bottleneck). So P(x_n = j | z_n = i) = 1 if i ∈ C(j), else 0, and
  P(x_1..x_N, a_1..a_{N-1}) = Σ_{z_1∈C(x_1)} … Σ_{z_N∈C(x_N)} P(z_1) Π_n P(z_{n+1}, a_n | z_n).
  The action is a function of the current state, and the next state of both; grouping a_n with z_{n+1} keeps the model a chain, so belief propagation is exact.
- **Learning**: Baum-Welch EM restricted to clone blocks T(i, k, j) = P(z_{n+1}, a_n = k | z_n) for z_n ∈ C(i), z_{n+1} ∈ C(j):
  E-step α(n+1)ᵀ = α(n)ᵀ T(x_n, a_n, x_{n+1}), β(n) = T(x_n, a_n, x_{n+1}) β(n+1); ξ_ikj(n) = α(n) ∘ T(i,a_n,j) ∘ β(n+1)ᵀ / (α(n)ᵀ T(i,a_n,j) β(n+1)).
  M-step T(i,k,j) = (κ + Σ_n ξ_ikj(n)) ⊘ Σ_k Σ_j (κ + Σ_n ξ_ikj(n)), with a pseudocount κ (a Laplace/Dirichlet prior; smoothing for small data). Optional Viterbi training afterwards prunes unused clones.
- Cost per EM step O(M²N) instead of O(H²N) for a dense HMM; alphabet size does not raise cost.
- **Online EM**: running counts A^(b) = λ A^(b-1) + (1 − λ) Σ_{n∈batch b} ξ(n), T^(b) = A^(b) row-normalised; λ sets the forgetting window.
- **Inference and planning** are the same belief propagation with different evidence clamped: localisation (forward messages), next-observation prediction, ancestral sampling (replay), and **planning as inference** (clamp current clone and goal, forward pass for reachability, backward pass for the action sequence). Community detection (InfoMap) on T gives a hierarchy for hierarchical planning.
- **Neural reading**: each clone a neuron (or small assembly), lateral connections = T, bottom-up input from the observation to all its clones; a clone fires as (weighted sum of lateral inputs) × (bottom-up input), the HMM forward message.

The object is a **latent graph whose nodes are context-specific copies of observations**. Splitting a symbol into clones is how an aliased observation acquires different meanings in different temporal contexts; merging is how different paths share a state.

## Key results
- 6×8 room, 48 locations, only 4 distinct symbols, 50,000-step random walk, 20 clones per symbol: learns the exact 2-D graph (Viterbi uses 48 states, the optimum). An empty room with distinct symbols only at walls is also learned at 6×8; it degrades gracefully at 9×11 (centre locations confused).
- Two overlapping 8×6 rooms (15 symbols each, a 3×3 shared corner and an identical decoy patch), 10,000 steps per room, trained jointly: stitched into one map, decoy correctly left separate; belief is split between overlap and decoy until the agent steps out.
- **Schema transfer**: transition matrix learned in room 1 (10,000 steps), fixed; emission matrix re-learned in an unseen room with the same layout from **20 action-observation pairs** along the periphery; the model then plans the shortest return path through unvisited locations and replans around a blocked path. With a transferred T, a new room is fully learned once every location has been visited at least once (Fig. 3e-g).
- Splitter cells in a figure-of-eight T-maze; route-specific chains (two routes sharing 7 aliased locations); lap cells and event-specific representations in the 4-lap task, robust to maze elongation.
- Remapping: five 5×5 rooms sharing all 25 symbols, walks switched without labels: room identity is inferred from context. Fully trained → global remapping; partly trained → partial remapping; added uncertainty/smoothing → rate remapping. Error correction at 20% symbol corruption: 50/55 (rooms) and 46/54 (mazes) corrupted symbols corrected, none broken.
- Hierarchy: community detection recovers rooms and hyper-rooms of a 16-room maze with 40 clones per symbol; hierarchical planning uses on average 25% fewer steps than flat planning (n = 10 mazes); surrogate communities ignoring room boundaries give 35% more steps.
- The authors' contrast with TEM: CSCG plans to arbitrary goals at test time, handles uncertainty natively, and has exact inference; TEM's inference is approximate. They suggest grid-like eigenvectors may be generic to any transition matrix and "might not have any behavioral relevance".

## What it offers the emotion engine
- **What the state is.** A belief over clones: a probability vector over context-specific latent states, each tied to one observed symbol. The state is a distribution on a learned graph, with exact filtering.
- **How emotion could form in it.** This is the closest formal object in this topic to constructed emotion. A single bodily observation (say, a quantised arousal-and-face pattern) gets several clones, one per temporal context that predicts a different future: the same feeling becomes different latent states depending on what led to it. Conversely, different observations that lead to the same future merge. An "emotion concept" would be a clone or a community of clones, and Claude could name communities. No labels are needed. The paper does none of this; the mapping is mine.
- **Reading the other through one's own body.** Not addressed. One could run the agent's own learned T on the partner's observed symbols to infer the partner's clone. Whether one's own transition graph fits another person's sequences is an empirical question.
- **Coupling to a frozen LM without text.** Planning as inference gives a selection mechanism: if candidate replies are treated as actions, the CSCG can predict which clone each would lead to and score Claude's drafts by where they take the dyad. The engine's omega pool already chooses among drafts; this would be a principled scorer that never states the state. The paper does not consider language.
- **Learning from little data.** The strongest numbers in this topic: 10,000 steps learn a room; with a transferred graph, 20 observations suffice to plan. If a step is one conversational event, 10,000 steps is many hours of conversation, but transfer from a learned schema needs far less. The pseudocount is an explicit small-data prior.

## What it cannot do
- Observations must be **discrete symbols**. A continuous face and voice stream needs a quantiser first, which is itself a categorisation (not a label, but a fixed codebook) and decides much of what the graph can learn.
- Clone capacity M per symbol is fixed up front; EM needs many restarts for hard mazes (1,000 random restarts for the 16-room maze).
- Actions must again be given as a separate discrete stream. Learning without actions works only partly (Supplementary, not read).
- No continuous dynamics, time constants or drives. Schema transfer assumes the new environment has the identical hidden layout.

## Relation to existing repo notes
- **whittington-2020-tem.md**: same problem, opposite choices. TEM factorises structure and content with a continuous g; CSCG ties content to latent nodes and learns structure as a sparse graph with exact inference.
- **mattar-daw-2018-prioritized-memory-access.md**: CSCG's replay-for-planning (ancestral sampling, message propagation) is a concrete generator for the backups that note prioritises; the authors mention Viterbi consolidation by replay.
- **barrett-constructed-emotion.md** and **adolphs-2017-emotion-states-concepts-experiences.md** (in the repo): clone splitting is a mechanism for "the same interoceptive state is a different emotion in a different context", stated in the model rather than in prose.
- **mcclelland-1995-complementary-learning-systems.md**: the online EM with forgetting λ is a single-store learner; CSCG's related work (not read) adds rapid memorisation with gradual generalisation by replay.

## Verdict
watch, high relevance for "emotion concepts as places". Clone splitting is a precise, label-free mechanism for context-dependent concepts, with exact inference and planning and the best small-data numbers in this topic. Its discrete-symbol and given-action assumptions are the obstacles.
