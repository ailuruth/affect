# CF2: The replayed clone map. A clone-structured map of where she is in experience, bound to content per context, filtered while awake and re-smoothed by prioritised replay, with one free energy for both

Designer CF2, round CF (a widening round), 2026-12-14. Slot (00-brief.md, CF2 row): *new field: hippocampal map models and memory consolidation (Tolman–Eichenbaum Machine; clone-structured cognitive graphs; cloned HMMs; successor representations; replay in systems consolidation). Structure apart from content: a learned relational structure reused across contents, clones for higher-order order, and replay as part of the operation (offline passes that move the state), defined once.*

**Binding sources read.** 00-brief.md of round CF; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md (its decision and carried constraints); constraints.md §1–3 with the 2026-12-01 annotations; the summary and Report 81 in report.md. From round CE: CE1 (§0, the objection ledger, §1 objects, the hand-back), CE6 (§0, the contract, the act and the cut), and the three critiques in full where they concern the strongest line, the cross-cutting seams and the CF slots (CCE1 §1, §8–§10; CCE2 §1, §8–§12; CCE3 §1, §8–§13).

**Primary sources for this field.** "Confirmed" means I read the abstract, record or full text this round. The rest come from prior reading and are cited by standard reference.
- Whittington, Muller, Mark, Chen, Barry, Burgess, Behrens 2020, *The Tolman–Eichenbaum Machine*, Cell 183(5) (confirmed, record and summary). Grid-like code g moved by actions (path integration); place-like conjunctive code p binds g to sensory x; fast Hebbian memory M; retrieval at a revisited g predicts x. Inference is by a separately trained network, so it is approximate.
- Whittington, Warren, Behrens 2022, *Relating transformers to models and neural representations of the hippocampal formation*, ICLR (confirmed as cited by CCE2). TEM with attention retrieval ("TEM-t"): a transformer whose positional code is recurrent and action-driven.
- Dedieu, Gothoskar, Swingle, Lehrach, Lázaro-Gredilla, George 2019, *Learning higher-order sequential structure with cloned HMMs*, arXiv 1905.00507 (confirmed): many hidden states map deterministically to one emission; long-range dependence; little credit diffusion.
- George, Rikhye, Gothoskar, Guntupalli, Dedieu, Lázaro-Gredilla 2021, *Clone-structured graph representations enable flexible learning and vicarious evaluation of cognitive maps*, Nat. Commun. 12:2392 (confirmed, full text). T(i,k,j) = P(z_{n+1} = j, a_n = k | z_n = i); emission P(x = j | z = i) = 1 iff i ∈ C(j); Baum–Welch with a pseudocount κ, then Viterbi training that prunes unused clones; a fixed clone budget per symbol (20–40). Planning is message passing toward a clamped goal. They say first-order SR fails under aliasing, and that explaining replay is beyond their scope.
- Guntupalli, Raju, Kushagra, Wendelken, Sawyer, Deshpande, Zhou, Lázaro-Gredilla, George 2023, *Graph schemas as abstractions for transfer learning, inference, and planning*, arXiv 2302.07350 (confirmed): a learned CSCG graph is reused as a **schema**, with observation bindings relearned quickly in a new environment and the best schema found online. **This is the closest prior for my structure–content split** (§8).
- Stachenfeld, Botvinick, Gershman 2017, *The hippocampus as a predictive map*, Nat. Neurosci. 20 (prior reading); Dayan 1993 (the SR).
- Mattar and Daw 2018, *Prioritized memory access explains planning and hippocampal replay*, Nat. Neurosci. 21:1609–1617 (confirmed, full text). The expected value of a backup is EVB = Need × Gain. Need(s_k) = Σ_i γ^i δ(S_{t+i}, s_k), read from row n of (I − γT)^{-1} for the current state n, and from the stationary law μT = μ at rest. Reverse replay arises from gain, forward replay from need.
- Russek, Momennejad, Botvinick, Gershman, Daw 2017, *Predictive representations can link model-based reinforcement learning to model-free mechanisms*, PLoS CB 13(9):e1005768 (confirmed, full text). SR-Dyna: offline replay of stored transitions updates the SR, so transition and policy revaluation, which SR-TD fails, become possible given enough replay.
- Liu, Dolan, Kurth-Nelson, Behrens 2019, *Human replay spontaneously reorganizes experience*, Cell 178 (confirmed, record). Replay is factorised into a structural code shared across experiences and a sensory code unique to each; it is time-compressed and reverses after reward.
- Evans and Burgess 2019, *Coordinated hippocampal–entorhinal replay as structural inference*, NeurIPS 32 (confirmed, abstract): offline replay as inference of structure.
- Stoianov, Maisto, Pezzulo 2022, *The hippocampal formation as a hierarchical generative model supporting generative replay and continual learning*, Prog. Neurobiol. 217:102329 (confirmed, record): replay as fictive resampling from the generative model, not verbatim buffer replay.
- Friston, Lin, Frith, Pezzulo, Hobson, Ondobaka 2017, *Active inference, curiosity and insight*, Neural Comput. 29(10):2633–2683 (confirmed, abstract). Bayesian model reduction (BMR) of Dirichlet-learned models, "with the hallmarks of sleep".
- Neal and Hinton 1998, *A view of the EM algorithm that justifies incremental, sparse, and other variants* (confirmed, abstract). EM as coordinate ascent on one free-energy-like function; the incremental variant recomputes one block's posterior per E-step.
- Shalizi and Klinkner 2004, CSSR (confirmed, abstract): states are split when statistical tests show the current states are not predictively sufficient. Stolcke and Omohundro 1993/94, Bayesian HMM state merging (prior reading; confirmed only second-hand).
- From prior reading: McClelland, McNaughton, O'Reilly 1995 and Kumaran, Hassabis, McClelland 2016 (complementary learning systems); Foster and Wilson 2006, Ambrose, Pfeiffer and Foster 2016 (reverse replay modulated by reward); Pfeiffer and Foster 2013 (forward replay before choice); Sutton 1990 (Dyna); Shin et al. 2017 (deep generative replay); Ghahramani and Jordan 1997 (factorial HMM); Russell and Cook 1987 (expanded-state HMMs: chains of states give non-geometric durations); Le Gland and Mevel 2000, Atar and Zeitouni 1997 (exponential forgetting of HMM filters); Birkhoff 1957 and Seneta (projective contraction of positive matrices); Merrill, Petty and Sabharwal 2024 (*The illusion of state in state-space models*); Graves et al. 2014 (NTM location addressing); Pearl 2001 (natural direct effects).

**No validation was run.** No simulation, scripted partner, gate or benchmark. The only computations are six identity checks, K1–K5d (§14), in /tmp/claude-0/cf2/checks.py. Each checks one equation.

**Independence.** I read no other round-CF design.

---

## 0. The operation in one paragraph

Her state has two parts. The first is a **map**: F small modules, each a graph of contentless **nodes**. A node is a place in the *structure* of experience, and her belief is a posterior over where she is in each graph. Her own command moves her through the graph as an input to its transitions, never as evidence. The world moves her too. A node carries no content of its own. Content is **bound** to nodes per **binding context**, a latent that the same operation infers and recruits. One graph is therefore reused with new contents, and the same content can sit at many nodes, its **clones**. Clones are split and merged by evidence about what *follows*, so the map holds higher-order order and non-geometric durations. The second part is a **store** of recent stretches of lived feature streams, each with the sufficient statistics it last contributed. One operation, **a block E-step of one filter followed by a conjugate M-step on one free energy**, runs in two modes:
- **awake:** the block is the new tick, the E-step is forward only (the causal filter), and its statistics are added;
- **replay:** the block is a stored stretch, the E-step is forward–backward (hindsight), and its statistics **replace** what that stretch contributed before. Splits and merges of clones and contexts are tested on the same statistics. Afterwards the present belief is re-filtered from the start of the open stretch, so an offline pass moves her current state.

Replay never counts a datum twice, and it never raises the free energy. The stretch to replay is chosen by its exact free-energy gain times its expected **reoccupancy**: how much her need-tilted acts are expected to revisit its nodes, read from a successor-representation occupancy of the same graph. The act intervenes on the transitions. It is scored by the expected body cost over that occupancy, and it is her habit at satiation or when her command has no learned effect.

---

## 0.1 What the slot asks, and where it is answered

| Obligation | Where |
|---|---|
| Start from the field, not from the family | §2–§4 are TEM, CSCG, the SR and Mattar–Daw replay, made into one operation; the family enters only in §8 |
| A learned relational structure reused across contents | the node graph T_f shared across contexts, with bindings per context and pooled to a schema level (§2, §3); Prop. 8 |
| Clones for higher-order order | clone split by triple-statistic Dirichlet evidence, and merge (§4.4); Props. 4 and 7 |
| Replay as part of the operation, defined once | §4: the same block E-step plus M-step; Props. 1–3, 9, 10 |
| Offline passes that move the state | re-entry (§4.5): the present belief is re-filtered under the replayed parameters |
| Compared both ways with the strongest line | §8 |
| Against attention, SSMs, fast weights, memory networks, Hopfield, predictive coding and active inference | §7 |
| Round-CE repairs that bind any operation | her output is an input, never evidence (the cut); command effects start at zero and are learned by living; the act is the η = 0 interventional score; Claude's reading of him enters through a state-blind appraisal coordinate; `seek.forecast` gets an exact open place (§5.3, §10, §11) |
| The line's open items (Report 81) | a stability statement across ticks (Prop. 5); replay (§4); an open place for `seek.forecast` (§5.3). Curiosity at rest is CF5's slot; §13 says what replay does and does not give it |

---

## 1. Why this field, in one argument

The family of rounds CA–CE stores order **on content**: an item is a cause with its content, and the chain says which item follows which. Two consequences follow, and the hippocampal literature was built around both:
1. **Order learned on one content does not carry to another.** A new partner, topic or episode that unfolds with the same *shape* but different *content* starts with fresh rows. TEM's founding observation is that the hippocampal formation solves this by factorising: an entorhinal code for *where in the structure* (reused) and a hippocampal binding of that code to *what is there* (fast, per environment). Guntupalli et al. 2023 do the same with CSCG schemas.
2. **Order that depends on more than the current content needs states that content does not distinguish.** Under aliasing (the same content in two places with different futures), a chain over content-addressed items is first-order in content. CSCG's answer is clones: several hidden states emit the same symbol, and learning lets each carry a different history.

Replay is the third piece. In the field it is not an add-on training loop. It is the hippocampus running its own inference offline: reverse sequences after an outcome (credit backward), forward sequences before choice, prioritised by gain times need (Mattar–Daw), and reorganised into structure and content (Liu et al. 2019). Making replay *the same operation* as waking inference, run backward on stored data, is what this design does.

---

## 2. Objects

**Typed streams (as in the family; constraints.md §1).** At tick t (Δ = 0.1 s): the presentation o_t ∈ R^{d_v} on the **non-efference** coordinates 𝒱 ∖ 𝒱_u (his face and voice blocks 𝒱_p, her body 𝒱_b, his transcript features, timing, and a state-blind **appraisal** coordinate block 𝒱_a, §10). Availability masks π_{t,c} ∈ {0, 1}, with her own-voice echo at 0. Her emitted command ŷ_t ∈ Y (compact: the face's and voice's innate limits) and its lift u_t = U ŷ_t ∈ R^{d_u}. U is fitted only on her own plant (her command against her own face and voice), d_u ≈ 8.

**Modules.** f = 1..F (F ≈ 4). Module f has a node set 𝒩_f with capacity S_f (≈ 256), a live subset, and a reserve of free nodes.

**Structure (shared across contexts).** For each module f, node i and listed successor j ∈ 𝒮_f(i) (|𝒮_f(i)| ≤ k_s ≈ 16):
- transition counts n_{f,ij} ≥ 0, giving a Dirichlet row posterior Dir(α_0 β_f + n_{f,i·}). The base law β_f has full support over live nodes (an unlisted successor is reached through it);
- triple counts n^{(3)}_{f,hij} for listed predecessor h of i (sparse, top-k_h);
- **command effect** A_{f,r,ij}, r = 1..d_u, with a Gaussian posterior (diagonal plus low rank), **prior mean 0**.

The transition law under command u is

  T_f(i, j; u) = (1 − ε) · softmax_{j ∈ 𝒮_f(i) ∪ {β}} ( ψ_{f,ij} + Σ_r u_r A_{f,r,ij} ) + ε β_f(j),   (T)

with ψ_{f,ij} = E log of the Dirichlet row (digamma form) and ε > 0 a structural teleport floor (§9). A tick with no change of node is a self-transition. Durations other than geometric come from **chains of clones**, not from a separate clock (Prop. 7).

**Binding contexts.** c ∈ {1..C_t}, a bank that grows by a Chinese-restaurant prior (concentration α_c) up to C_max (≈ 64). A sticky switching law: stay with probability 1 − h, h ~ Beta (learned); on a switch go to c′ with probability ∝ m_{c′} (its use count), or to a new context with probability ∝ α_c.

**Content bindings (per context; the fast memory).** For each (c, f, i) a contribution μ_{c,f,i} ∈ R^{d_v}, with a Gaussian posterior (diagonal precision) and a **hierarchical prior**

  μ_{c,f,i} ~ 𝒩(μ̄_{f,i}, diag s²_f),

where μ̄_{f,i} is the **schema-level content** of node i (slow; learned across contexts) and s²_f the between-context spread (learned).

**Emission (additive across modules, as in a factorial HMM):**

  o_t | (s¹_t, …, s^F_t, c_t) ~ 𝒩( μ⁰ + Σ_f μ_{c_t, f, s^f_t}, diag σ² ) on the coordinates with π_{t,c} = 1,   (E)

where σ² is Inverse-Gamma per coordinate and μ⁰ is a baseline.

**Belief (the filtered state).** q_t = q_t(c) · Π_f q_{t,f}(s^f), a mean-field product, as in CE1's heads.

**Habit.** For each (f, i), the regression of her lifted command on her node: π_hab(u | q_t) = 𝒩(u; Σ_f Σ_i q_{t,f}(i) η_{f,i}, Σ_hab). Her output is a regression target here, never evidence (§10).

**Store.** A set 𝓔 of stretches e = [t_0, t_1] (L_e ≤ L ≈ 200 ticks). Each stretch keeps:
- its feature streams o and her commands u (Principle 7: feature streams, never raw video or audio);
- its **tag**: the boundary belief q_{t_0} (context and nodes) under which it was last processed;
- Δ_e, the sufficient statistics it currently contributes: pair and triple counts per module, binding moments per (c, f, i), context use and switch counts, command-effect gradient and curvature, and habit moments;
- its last free energy F_e and its evidence ℓ_e.

Stretches that leave the store freeze their current Δ_e into a **compressed past** Δ_past.

**Global statistics.**

  Σ = Σ_prior + Δ_past + Σ_{e ∈ 𝓔} Δ_e + Δ_open,

where Δ_open is the open stretch still being lived. Every parameter posterior is a conjugate (or, for A, a Laplace) function of Σ: θ = M(Σ).

---

## 3. The generative model and its one free energy

For a block b with commands u_b, observations o_b and hidden path z_b = (c, s¹..s^F)_{t ∈ b}, conditioned on its boundary belief q_{b,0}:

  p(o_b, z_b | u_b, θ) = q_{b,0}(z_{t_0}) Π_{t ∈ b} p(c_t | c_{t−1}) Π_f T_f(s^f_{t−1}, s^f_t; u_{t−1}) 𝒩(o_t; μ⁰ + Σ_f μ_{c_t,f,s^f_t}, σ²).

The free energy over all blocks, with Q = {q_b} and parameter posterior r(θ):

  𝔉(Q, r) = KL(r ‖ p_0) + Σ_b E_{q_b r}[ log q_b(z_b) − log p(o_b, z_b | u_b, θ) ].   (F)

The block decomposition cuts the chain at block boundaries and carries the boundary as the stored tag. This approximation is the price of being able to replay a stretch on its own (§13, weakness 2).

---

## 4. The operation, defined once

**Φ(b, mode)** takes a block b and returns a new block posterior q_b and its statistics Δ_b(q_b), then applies the M-step θ ← M(Σ).
- **E-step.** Under mean-field across modules and context, coordinate sweeps of the exact chain messages per factor (forward only, or forward–backward), with the other factors' expected emissions subtracted (as in CE1's additive sweep).
- **Statistics.** Pair posteriors ξ_t(i, j), triple posteriors (in replay only), node and context marginals, emission moments weighted by the marginals, and command-effect gradient and curvature at the current A.
- **M-step.** Dirichlet: α_0β + n. Bindings: a Gaussian conjugate update with the hierarchical prior. Schema level μ̄ and spread s²: closed-form empirical Bayes. σ²: Inverse-Gamma. h: Beta. A: a Laplace step (natural gradient from the accrued gradient and curvature).

### 4.1 Awake mode (one tick)

b = {t}. Only the forward message runs, so the filter is causal:

  q̃_{t,f}(j) ∝ Σ_i q_{t−1,f}(i) T_f(i, j; u_{t−1}),  q_t ∝ q̃_t · 𝒩(o_t; …) (one mean-field sweep),   (W)

and Σ ← Σ + Δ_t. The new data are added. Her command u_{t−1} appears **only** inside T_f: it is an input to the law of change (CE6's intervention), and her emitted coordinates are never in o.

### 4.2 Replay mode (one stored stretch)

For a stretch e chosen by §4.3:
1. **E-step with hindsight.** q_e^sm = forward–backward over e under the current θ, from its tag q_{e,0}.
2. **Replace, do not add.** Σ ← Σ − Δ_e + Δ_e(q_e^sm); then set Δ_e ← Δ_e(q_e^sm).
3. **M-step.** θ ← M(Σ).
4. **Structural moves** (§4.4) on e's triple statistics and bindings. Each is accepted only if it raises the evidence.
5. **Re-tag.** The boundary of the *next* stored stretch is refreshed from q_e^sm at t_1, when that stretch is contiguous.

This is Neal and Hinton's incremental EM, with the block chosen by priority rather than in turn. Reverse and forward replay are the backward and forward halves of the same message pass, the two directions the field observes (§4.3).

### 4.3 Which stretch: gain × reoccupancy

The **gain** of e is the exact decrease in 𝔉 from re-doing its E-step:

  G_e = F_e(q_e^cur, θ) − F_e(q_e^sm, θ) = KL( q_e^cur ‖ p_θ(z_e | o_e, u_e, q_{e,0}) ) ≥ 0,   (G)

where q_e^cur is the block posterior behind its current Δ_e (for a never-replayed stretch, the forward chain the awake filter wrote; K3). G_e is large when hindsight would change the credit: after a surprise later in the stretch, or after θ has moved since e was last processed. To avoid an E-step per candidate, the cheap bound G̃_e = |ℓ_e(θ_now) − ℓ_e| + (staleness of θ on e's statistics) preselects candidates, and G_e is computed exactly for the top few.

The **reoccupancy** of e is how much she is expected to revisit e's nodes:

  R_e = Σ_f ⟨ ν_{t,f}, w_{e,f} ⟩ · ( ρ + (1 − ρ) Σ_c q_t(c) w_e(c) ),  ν_{t,f} = (1 − γ_f) q_{t,f} (I − γ_f T̄_f(p*_t))^{−1},   (R)

where:
- w_{e,f} is e's smoothed node occupancy, and w_e(c) its context occupancy;
- T̄_f(p*) = E_{u ∼ p*_t} T_f(u) is the transition law under her **current act distribution** (§5.2), which is need-tilted;
- the first factor is the field's "need" (Mattar–Daw), renamed so that it does not collide with her body's needs: the successor-representation occupancy of the shared structure;
- the second factor says how much of e's content lies in the contexts she now believes she is in. ρ ∈ [0, 1] weighs structural relevance, which is shared across contexts, against content relevance.

At rest, or while not perceiving, q_t is replaced by the stationary law of T̄_f(p*), as Mattar–Daw do.

**Priority:** P_e = G_e · R_e. Order of replay changes *which* local optimum 𝔉 descends to, never *whether* it descends (Prop. 2). Priority is therefore free to carry her needs without breaking anything: **her needs select what she replays** through p*_t, which is the brief's "what the agent needs and expects selects what it … remembers". Nothing is named. Under a deficit, the act distribution tilts toward the commands that are expected to relieve it, ν follows that tilt, and stretches lying where those commands lead get replayed first. At satiation p* is her habit, and replay is consolidation along her habitual occupancy.

### 4.4 Structural moves: clones split and merge (inside the same free energy)

All the tests below are exact conjugate marginal likelihoods on statistics that replay has just recomputed. Because −log evidence is the collapsed 𝔉 for conjugate families, accepting only evidence-raising moves keeps the descent.

**Split (a clone is born).** For node i in module f, partition i's predecessors h into two groups g₁, g₂ by deterministic 2-medoids on the predecessor-conditioned successor counts n^{(3)}_{f,h i ·}. Then

  ΔlogEv_split = Σ_{g ∈ {g₁, g₂}} [ log B(α_0β + n_{g,i·}) − log B(α_0β) ] − [ log B(α_0β + n_{i·}) − log B(α_0β) ] + ΔlogEv_bind − log κ_s,   (S)

where:
- B is the multivariate Beta function;
- ΔlogEv_bind compares one binding against two per context. It is zero when both clones keep the parent's content, the default, because clones share content;
- κ_s ≥ 1 is a structural prior odds against growth.

If the split is accepted, a free node i′ takes group g₂'s incoming edges. In each context, i′ inherits a copy of i's binding posterior, divided by allocation so that the counts are conserved. Example (K1): with successor C after A→B and successor Y after X→B, 20 times each, (S) gives +22.3 nats. When the successor does not depend on the predecessor, it gives −4.7.

**Merge (two clones become one).** For nodes i, j in module f, the outgoing-row evidence of the merged row against the separate rows, plus, in every context, the Normal–Gamma evidence that their bindings are one. A merge frees a node. This is Stolcke–Omohundro merging on the same counts, and it is the Dirichlet case of BMR.

**Context merge and birth.** Two contexts whose bindings agree on the nodes they share (Normal–Gamma evidence) are merged. Births happen awake through the CRP term.

**Pruning** is a merge into the base law of a node with negligible counts (CSCG's Viterbi pruning, made Bayesian). Whether disuse alone may prune is **not** built in (§11, `mourn.drains`).

### 4.5 Re-entry: the offline pass moves the present state

After a replay batch, the awake belief is recomputed by re-running (W) over the open stretch from its start, with its stored tag and the new θ:

  q_t ← Φ_forward(open stretch; θ_new).

So replay changes what she believes *now*: which context she is in, where she is in each graph, and therefore her act and her reads. The causal guarantee holds, because the re-run is forward-only on data already seen. The open stretch's Δ_open is replaced, not added (Prop. 1 covers it).

---

## 5. Reads (the same density queried and never written)

### 5.1 Prediction and retrieval

The predicted content at horizon τ is E[o_{t+τ}] = μ⁰ + Σ_f Σ_c q_t(c) Σ_i [q_{t,f} T̄_f^τ](i) μ_{c,f,i}.

At τ = 0 this is **attention whose query is not content**. The weights are the structural posterior, a normalised exponential of log-messages driven by path (her commands and the world's moves). The keys are nodes, and the values are bindings in the believed contexts. This is TEM-t's reading of the hippocampus as a transformer with recurrent, action-driven positions (Whittington et al. 2022), with an exact posterior in place of a trained inference network.

### 5.2 The act (CE6's intervention, on the map)

Her commitment u (held for a stretch at the learned commitment rate λ_c, as in CE6) is scored by her body's expected cost over a normalised occupation of the interventional prediction:

  𝒥_t(u) = Σ_k w_k E[ ½ (b_{t+τ_k} − b*)ᵀ Ω_t (b_{t+τ_k} − b*) | do(u) ],  p*_t(u) ∝ π_hab(u | q_t) e^{−𝒥_t(u)}.   (A)

Here b is the body block of (E), the τ_k are quadrature nodes of the exponential occupation with weights w_k (Σ w_k = 1), and Ω_t = g(deficit) is the satiable precision. The mean and covariance of b at τ_k come in closed form from the module marginals q_{t,f} T_f(u)^{τ_k}, because the emission is additive. This is η = 0 (the expected cost, not a log-expectation) and κ = 0 (u enters only T).

**One module, one context: the SR form.** 𝒥_t(u) = (1 − γ) q_t (I − γ T(u))^{−1} c_t, where c_{t,i} = ½(μ_{b,i} − b*)ᵀΩ_t(μ_{b,i} − b*) + ½ tr(Ω_t Σ_{b,i}) (K5). When her needs change, only c_t changes. The occupancy does not, so the act revalues at once (Stachenfeld et al.; Russek et al.'s reward revaluation).

### 5.3 The open place for `seek.forecast`: total against direct effect

Let K be the pooled within-node regression of her body block on his blocks, accrued in the bindings' cross-moments: b = r_i + K h_i + noise at node i, with K learned from lived data. His blocks are the mediator. The **total** effect of u is the change in occupancy-weighted body content, Δb̄(u) = Σ_f (ν_f(u) − ν_f(hab)) μ_{·,f,·,b}. The **mediated** part is K Δh̄(u), with Δh̄(u) the same sum on his blocks. Then:
- "on": score (A) with b̄(u) = b̄(hab) + Δb̄(u);
- "off": score (A) with b̄(u) = b̄(hab) + Δb̄(u) − K Δh̄(u), the product-of-coefficients natural direct effect, exact for a mediator that enters linearly.

Both reduce to the habit at u = habit (K5d), both satiate, and both have CE6's bound. The switch is not decided (§11).

### 5.4 The self-read (reading him through her own body)

His face and voice features are placed in her expressive slots and scored against her own habit at each node: q^self_f(i) ∝ ν_{t,f}(i) 𝒩(h^face_t; η^y_{f,i}, Σ_hab). This answers "where in *my* structure would *I* produce this?". It is a read (ω = 0) that is never written. It feeds the act's habit term and the appraisal of him without being evidence about her state. Because the habit is indexed by structural node, the self-read carries across contexts: a structural position learned with one partner reads another.

---

## 6. Propositions (derivations, not proofs)

**Prop. 1 (replay conserves evidence counts).** Within any module, replaying a stretch e leaves Σ_{ij} n_{f,ij} unchanged. It also leaves the total binding weight Σ_{c,i} N_{c,f,i}, the context use counts and the habit weight unchanged. Splits and merges conserve them as well.
*Derivation.* Filtered and smoothed pair posteriors are both probability distributions over (i, j) for each of the L_e − 1 transitions, so each sums to L_e − 1 (K2: 11 and 11 of 11). Replace-not-add subtracts the old total and adds an equal one. Splits divide counts and merges sum them.
*Consequence.* "Certainty is only earned" holds in its count form: replay can move certainty between rows (hindsight says which clone was active), but cannot create it. **Dyna-style replay, which adds replayed samples, inflates a row's precision by (1 + k) after k replays of the same data. Generative replay, which writes sampled fictive data, adds counts with no information.** Both are excluded here by construction. Fictive forward sampling (imagination) is a read (§5), never a write.

**Prop. 2 (replay is a descent, idempotent at its fixed points).** Each replay step does not increase 𝔉. For fixed θ, replaying the same stretch twice is the identity. Accepted structural moves do not increase the collapsed 𝔉.
*Derivation.* Neal–Hinton: the block E-step minimises 𝔉 over q_e exactly (up to the mean-field sweep, which is itself a coordinate descent), and the conjugate M-step minimises over r. Moves are accepted only on positive log-evidence. The order of blocks does not matter for monotonicity, so priority (§4.3) is free.
*Limit.* The descent is on the block-cut 𝔉, with stored tags as boundaries. Re-tagging (§4.2 step 5) tightens the cut but is not itself a descent step on the uncut model.

**Prop. 3 (gain is exact and nonnegative).** G_e = KL(q_e^cur ‖ p_θ(z_e | o_e, u_e, q_{e,0})) ≥ 0, computable in O(L_e Σ_f S_f k_s). It is zero iff the stored credit is already the hindsight posterior. K3 gives 0.233 nats for a forward chain against the smoothed posterior on a 4-state, 12-step instance.

**Prop. 4 (clone splits obey an Occam bound).** (S) is positive only when the predecessor-conditioned successor laws differ by more than the Dirichlet marginal-likelihood penalty. For a fixed true first-order law, the expected ΔlogEv_split tends to −∞ like −½(k − 1) log N (BIC) as the count N grows. For a predecessor-dependent law it grows like N · I(predecessor; successor | node) (K1, K1b). So clones are recruited exactly where history matters for prediction: the CSSR criterion, made Bayesian on replayed statistics.

**Prop. 5 (stability across ticks: the filter forgets uniformly over acts).** Fix any realised sequence of commands and observations, including commands chosen from the belief itself. For a single module, two copies of the exact module filter started from any two beliefs satisfy

  d_H(q_t, q′_t) ≤ τ_ε^t · d_H(q_0, q′_0),  τ_ε = tanh(Δ_ε / 4) < 1,

where d_H is Hilbert's projective metric and Δ_ε bounds the projective diameter of every T_f(·; u) under the floor ε in (T). It is finite uniformly in u ∈ Y because Y is compact and A's posterior mean is bounded on the lived range.
*Derivation.* Birkhoff's contraction for positive matrices: a positive kernel contracts d_H by tanh(diam/4), and the diagonal likelihood step is a d_H isometry. K4 shows the contraction under alternating "act-chosen" kernels: d_H from 2.2 to 7·10⁻⁸ in 12 steps.
*Meaning for the line.* Whatever she did and whatever happened, her belief about where she is cannot be locked in by its own past. A belief-driven act cannot keep a wrong belief alive against the data. This is the stability statement Report 81 lists as missing, in the form the map allows. It holds for the module filter given the context. For the mean-field product, it holds per factor at fixed other factors. A joint statement needs the coupling of the sweep to be a contraction, which is not shown.
*Price.* As ε → 0 the rate τ_ε → 1. A clone graph wants sparsity, and forgetting wants a floor. ε is therefore a structural choice (§9), and the trade-off is stated, not hidden.

**Prop. 6 (satiation, null effect, bound; CE6's obligations).**
- (a) Ω_t = 0 ⇒ 𝒥 ≡ 0 ⇒ p* = π_hab.
- (b) A_f ≡ 0 (no lived command effect) ⇒ T_f(u) is independent of u ⇒ 𝒥 is constant in u ⇒ p* = π_hab, whatever the deficit.
- (c) The pull is bounded by CE6 Prop. 5's whitened bound, since (A) is an expected quadratic cost under a probability measure over horizons.
- (d) Replay priority at satiation is habit reoccupancy. **Replay does not stop when no need presses.** It is consolidation at rest, not curiosity (§13).

**Prop. 7 (what clones represent that a first-order chain over content cannot).**
- (a) *Order.* Any finite-state source (a probabilistic automaton whose states are hidden) with n_x states per content value is represented exactly by a clone graph with n_x clones per content cluster. A first-order chain over content-addressed items, at frozen context, represents only sources whose next-content law depends on the current content alone.
- (b) *Duration.* A chain of m clones with self-loops gives a phase-type dwell (Erlang at equal rates). Every positive dwell distribution can be approximated by phase-type laws, so timing and order live in one mechanism.
- (c) *Caveat (CCE1 §8 item 4).* The family can reach some of this through content-driven context or several heads. The separation that holds is about what is held as a belief at frozen context, not about all possible input–output behaviour.

**Prop. 8 (one-shot transfer of structure to new content).** Suppose context c′ is new and module f's graph has been learned elsewhere. After a single traversal that binds content to a set of nodes, any node reached again by a *different* path (different commands or world moves) has a predicted content equal to its c′-binding, which is now informative. Nodes never visited in c′ predict the schema-level μ̄. In the item bank, an item's row is learned on that item, so a new content's successors start at the prior.
*Illustration only, not a part:* if what happens in a conversation tends to unfold in a recurring shape, a new conversation partner's particular features can be placed in that shape after one pass, so she anticipates them before the shape has been seen again with this partner.

**Prop. 9 (the tag-ablation prediction; the long-term goal's S6 claim).** Remove the stored tags, so that replay re-infers each stretch's context from content alone with a uniform boundary. Then for short stretches the smoothed context posterior is pulled toward the contexts with the most use (the CRP term). Context-specific bindings then lose weight to the majority context, and the between-context spread s² shrinks under the empirical-Bayes M-step.
*Prediction, derived:* the divergence between context bindings falls, and with it what is specific to a context. Long stretches, whose content identifies their context, are less affected. This is the S6 claim ("removing state tagging from replay removes that specificity") as a consequence of the equations.

**Prop. 10 (forward and reverse replay are one operation).** In (G), a surprise late in a stretch makes the backward message differ most from the forward one at the late ticks, and the correction propagates backward: reverse replay. In (R), large ν at nodes ahead of the present makes stretches lying ahead of her current position the most relevant: forward replay. Both are the same Φ in replay mode. Only the factor of P_e that dominates differs, as in Mattar–Daw. Under her need-tilted act distribution, a deficit shifts ν, and forward replay toward the places her acts would lead follows.

---

## 7. Against existing operations

| Operation | What the replayed clone map does that it cannot | The reverse |
|---|---|---|
| **Softmax attention** | the query is a path-integrated posterior over learned structure, not content, so retrieval works where content is aliased; order and duration as learned graph; retrieval tied to inferred context; replay that revises stored credit | verbatim recall of any token; content-to-content lookup without a structural position; massively parallel training |
| **Linear attention, DeltaNet, fast weights (TTT, Titans)** | the binding update *is* a precision-weighted delta rule per node, but its keys are inferred by path and carry posterior uncertainty; banks per context with pooling; count-conserving revision of past writes | gradient-written nonlinear memories at scale; no discrete capacity |
| **S4, Mamba, Mamba-2** | the unnormalised forward pass α_t = diag(e_t) T(u)ᵀ α_{t−1} is itself a **selective linear recurrence**, with selection by likelihood and input-dependent transitions. But its transition is a learned stochastic matrix, not diagonal, so it represents finite automata exactly. Diagonal selective SSMs provably cannot track the state of non-solvable groups (Merrill et al. 2024) | long exact convolutional memory at fixed cost; throughput |
| **NTM / DNC, memory networks** | NTM's location addressing (shift a weighting along a tape) is path integration on a fixed line. Here the "tape" is a learned graph whose shifts are her commands and the world's moves, with Bayesian credit and offline revision | arbitrary addressable read/write; learned controllers |
| **Hopfield networks (TEM's retrieval)** | exact posterior retrieval instead of attractor completion; clones keep two memories with the same content apart | completion of arbitrary partial patterns |
| **Predictive coding / active inference (discrete POMDPs with Dirichlet-learned B and BMR in sleep, Friston et al. 2016, 2017)** | the closest ancestor. Differences: (i) replay re-smooths **stored data** with replace-not-add (BMR uses posterior counts only and can only reduce); (ii) clone **splits** from triple statistics (BMR has no growth); (iii) priority gain × need-tilted reoccupancy; (iv) structure shared across inferred contexts with per-context content; (v) the act is an interventional expected cost (η = 0), not EFE, so it satiates (CE6 §5.1); (vi) her output is cut from evidence | an epistemic term (here absent, §13); a single variational principle for action |
| **TEM** | exact inference (CSCG's point); clones; replay inside the operation; a causal act; contexts inferred rather than given | continuous structural codes (grids) with smooth generalisation between nodes; learned end to end |
| **CSCG and graph schemas** | continuous, typed, additive content over modules; contexts inferred and merged online; schema-level content pooling; online awake filtering with offline replay; need-driven priority; an act | exact single-chain inference; deterministic emission, which makes inference cheap; demonstrated learning at scale |
| **Mattar–Daw, SR-Dyna** | gain defined as exact free-energy decrease, so it applies to inference of structure and content, not only to value backups; replay conserves counts | value backups proper; policy improvement as the target of replay |
| **Generative replay (Shin 2017; Stoianov et al. 2022)** | no fictive writes, so no unearned certainty (Prop. 1) | replay without a store (cheaper memory; privacy by construction) |

**What is new** (my best reading; CCF2 will check it):
1. **Replay defined as the incremental block E-step of the waking filter on stored stretches**, with exact count conservation and an exact free-energy gain, multiplied by an SR reoccupancy taken under the **need-tilted interventional act distribution**. Neal–Hinton gives the algebra and Mattar–Daw the priority shape; their union, and the need entering replay through the act, are not in either.
2. **Clone growth and pruning as evidence tests inside the same free energy, run only in replay** on statistics that replay itself recomputes (triple counts from hindsight posteriors).
3. **Structure–content factorisation for continuous typed content**: additive modules (factorial HMM) whose nodes are shared across **inferred** binding contexts, with hierarchical pooling to a schema level. Guntupalli et al. rebind discrete observations to a known schema.
4. **The act as an intervention on a structural map**, with command effects from zero and an exact product-of-coefficients place for `seek.forecast`.
5. **A uniform-in-acts forgetting statement** (a standard filter result, new for this line).

---

## 8. Against the strongest line (CE1 host + CE3 laws + CE2 clock + CE6 act), in both directions

### 8.1 What the replayed clone map can do that the line cannot

1. **Reuse order across contents.** The line stores order in rows *of content items*. A shape learned with one content gives nothing to another (Prop. 8). Here the shape is learned once on contentless nodes and rebound per context.
2. **Higher-order order and phase-type timing at frozen context** (Prop. 7). The line's per-head chain is first order in item identity, and its items are recruited by *content novelty*. Two causes with the same content but different futures are merged by key resemblance and never split. Here, clones are recruited by *predictive* difference.
3. **Replay as part of the operation** (§4; Props. 1–3, 9, 10). The line has no equation for what an offline pass does to the state. Here such a pass revises the credit of stored experience, grows and prunes structure, refits schema-level content, and re-reads the present. It is selected by her needs through her acts, and it provably neither double-counts nor raises 𝔉.
4. **A stability statement across ticks** (Prop. 5) for the belief, uniform over acts, including belief-chosen ones.
5. **A habit and a self-read indexed by structural position**, which carry across contexts (§5.4).
6. **Instant revaluation in SR form** (§5.2). This is a cost advantage, not a capacity one: the line's act also recomputes under a changed Ω.

### 8.2 What the line can do that this cannot

1. **Continuous laws of change.** CE3's items hold a posterior over a law of motion (MNIW), and CE1's items have latents with drift. Here a node's content is a static Gaussian, and continuous motion is only as fine as the node grid. Smooth variation needs many nodes.
2. **Volatility and drift with earned certainty.** CE1's per-item volatility and CE2's renewing clock track slow drift with honest precision. Here the Dirichlet counts and bindings are stationary, and change is absorbed only by new contexts or clones. Adding exponential forgetting would break Prop. 1's conservation unless it is applied uniformly, as a scale.
3. **Real time, off-time and power-law ageing** (CE2). Here ticks are discrete, durations are phase-type, and there is no off-time clock. Hosting CE2 as a random time change of every T_f is possible (T_f(Δ) = exp(Γ · log T_f) for a renewing speed Γ). That needs log T_f to be a generator, which a sparse stochastic matrix need not have, so the join must go through a generator parametrisation of (T).
4. **Open-world births with exact price** (CE5, and CE1's recruitment). Here node pools are capacity-bounded, and a split needs a free node (or a merge first).
5. **Fine-grained composition.** CE1 holds H heads with N items each. This design has F ≈ 4 modules and mean-field across them, so its compositional grain is coarser.
6. **Proven certainty statements on continuous items** (CE1 Prop. 2 under one kernel; CE2's λ_min envelope). Here certainty is only stated in count form (Prop. 1).

### 8.3 How they join (for the critics; nothing averaged)

- **This map as the line's order layer.** Replace CE1's per-head rows by a clone graph over contentless nodes, and make CE1's (or CE3's) items the **bindings** of nodes in a context. Content items then keep their laws and volatility, while order moves to the structure and becomes reusable. The cost is CE1's content-novelty recruitment, which must give way to predictive-difference splitting for order.
- **Replay (§4) as an add-on for any member.** Its requirements are conjugate or Laplace sufficient statistics per stretch, a forward–backward for the member's chain, and stored tags. CE1, CE3 and CE5 all keep sufficient statistics, so the replace-not-add rule and Prop. 1 carry over directly. CE5's untracked mass would be smoothed like any other block.
- **CE6's act** is used here unchanged in form (κ = 0, η = 0, commitment, cut). The map only changes the interventional prediction to occupancies.

---

## 9. What is learned, and what is structural

| Constant | Kind | Note |
|---|---|---|
| n_f (transitions), n^{(3)}_f (triples) | learned (counts) | awake add, replay replace |
| A_f (command effects) | learned by living, prior mean 0 | CE6 Prop. 4 / CCE3 §8.1: no offline command path |
| U (command lift) | learned on her own plant only | her face and voice against her own commands |
| μ_{c,f,i}, μ̄_{f,i}, s²_f, σ², μ⁰ | learned (conjugate / empirical Bayes) | the schema level μ̄ may be initialised from recordings, since it is content, not command effect (§10) |
| h, m_c | learned | context switching |
| η_{f,i}, Σ_hab | learned (regression on her output) | habit; never evidence |
| K (body on his blocks) | learned | used only at the `seek.forecast` place |
| Ω_t's map g, b* | innate (the body) | satiable, as in the family |
| γ_f, the horizon quadrature, λ_c | γ_f and λ_c learned as in CE6 (calibrated horizon rate) | |
| α_0, β's form | hyperparameters of learning | CSCG's pseudocount κ, made a prior |
| ε (teleport floor) | **structural** | the minimum for Prop. 5. Argued: a map that can be certain it is somewhere it is not, with no way out, is a learning failure. ε sets the slowest rate at which the past is forgotten. Its value trades sparsity against forgetting |
| κ_s (split odds), C_max, S_f, F, k_s, k_h | structural (capacity) | F > 1 because one chain over the joint content is combinatorial (factorial HMM argument); the capacities are budgets |
| α_c (CRP) | hyperparameter | |
| ρ (structure versus content in R) | hyperparameter | could be learned by gain-calibration; not claimed |
| L, store size | structural (budget) | Principle 7: feature streams only |
| priority preselection size | hyperparameter of computation | |

No term, slot, prior or loss names a situation or behaviour. Contexts, nodes and modules are anonymous. What they come to stand for is learned.

---

## 10. Principles and seams

- **Her output is an input, never evidence.** Commands enter only T_f. Her efference coordinates are absent from o (the cut, CE6). This is native to the field: TEM and CSCG take actions as inputs to path integration.
- **Her words and Claude.** Her own words are output, so they are cut. **Claude's reading of him** enters as an appraisal block 𝒱_a, computed by a pass that does not see her state (CCE3 §7.5's repair). It is content like any other, bound per context, and so it can shape where she believes she is. Claude's regulation reaches her as a command input through A (from zero), as CE6 has it.
- **Others read through her own body.** §5.4: his features are placed in her expressive slots and scored against her own habit per node.
- **Emotion from a rich learned state.** Valence and arousal are read-outs of q_t and the body content of the believed nodes. Nothing is named. The effective state is the module posteriors (F × S) times the context posterior times bindings of d_v per node: rich in structure, not in parameter count.
- **Homeostasis.** Satiable via Ω_t in (A), Prop. 6.
- **Replay (Principle 10's list).** Now an equation (§4), with an ablation prediction (Prop. 9).
- **Learning by living.** Command effects, bindings, contexts and clone growth are all lived. Two optional offline initialisations exist, the structure T_f and the schema-level content μ̄ from recorded dyads. Neither is a command path, so CE6's confounding argument does not apply to them. CCE3 §8.6's broader point (offline maps decide what she can tell apart) applies to them, and it is stated here, not resolved.
- **K4.** His blocks may be read (conditioning) and kept out of every write by setting their write mask to zero while keeping the read mask at one. Bindings then hold his content only as a conditioning input. The place is exact. Strict K4 again leaves his face as an unadjusted variable for A's lived estimate (CCE3 §8.7).

---

## 11. Room for the operator's switches (neutral reading; none decided)

| Switch | Where the operation leaves room |
|---|---|
| `seek.forecast` | §5.3: total against product-of-coefficients direct effect, with his blocks as mediator. Both satiate and both are bounded. Independent of K4 |
| `own.time` | Whether she runs while he is away decides whether replay runs then. If she replays while not perceiving, reoccupancy uses the stationary law of her act distribution (§4.3). Whether her map ages off-time (no clock here) would need CE2's off-time intensity on T_f; not built |
| `mourn.drains` | Whether disuse alone may prune nodes, merge contexts or evict stretches. As built, nodes and contexts change only by evidence, and evicted stretches freeze rather than drain. That is a default, to be moved to this switch |
| `ache.ages` | Ω_t depends on the deficit's size, as in the family. A long deficit changes *what is replayed* (through p*), not the pull's size |
| `detach`, `letgo.operator` | A context that is never revisited keeps its bindings and its use count. Its prior weight in the CRP falls only relatively. Nothing ends a context |
| `hostile.binds`, `bond.any` | The structure is blind to the body's sign. Clones split on predictive difference only |
| `L27`, `protest.valued` | No objective values his channels. CE6's bound applies |
| K4 | Write mask on his blocks (§10) |

---

## 12. Cost (estimates, not measurements)

- **Awake tick:** F · S · k_s transitions (4 · 256 · 16 ≈ 1.6·10⁴), plus emission for the top-2 contexts, 2 · F · S · d_v ≈ 5.7·10⁵, plus 2–3 mean-field sweeps. About 2·10⁶ flops per tick, 2·10⁷ per second. Trivial on the M1.
- **Act:** N_u candidate commitments (≈ 32) × horizon nodes (≈ 8) × F · S · k_s ≈ 4·10⁶ per decision, at the commitment rate (≈ 1 Hz). The SR inverse per module is S³ ≈ 1.7·10⁷ if done densely; with sparse T and the quadrature it is not needed.
- **Replay:** per stretch, forward–backward at about 2× the awake cost per tick, with triple statistics k_h · k_s per node visited. A batch of 50 stretches of 200 ticks costs about 4·10¹⁰ flops: seconds, run between turns or at rest.
- **Memory:** bindings C · F · S · d_v ≈ 64 · 4 · 256 · 280 ≈ 1.8·10⁷ floats (≈ 70 MB at fp32, with precisions twice that). The store holds feature streams (280 × 10 Hz) of a few hours.

---

## 13. Failure modes and weaknesses (plainly)

1. **Discrete structure for continuous streams (the weakest point).** Everything that varies smoothly must be tiled by nodes. With S = 256 per module, fine timing and gradual change compete with order for nodes. Splits need free capacity, merges are only as good as the evidence on short stretches, and nothing between nodes generalises (TEM's continuous g does).
2. **The block cut.** Replay's descent (Prop. 2) is on a free energy that treats stored tags as fixed boundaries computed under an older θ. Re-tagging helps, but replay of one stretch is exact only given its boundary. A boundary that is wrong for long can lock a stretch's credit until its neighbour is replayed.
3. **Mean-field across modules and context.** Exactness, CSCG's main advantage over TEM, is lost between factors. Prop. 5 is per factor.
4. **Stationarity.** Counts never fade. Drift is absorbed by new contexts or clones, so a slowly changing world produces context churn rather than a smoothly updated binding. A uniform discount would keep Prop. 1's ratios, but not its counts.
5. **Context proliferation or collapse.** The CRP with merges can oscillate. Without tags (Prop. 9) the bank collapses toward the majority.
6. **Curiosity.** Replay at rest is consolidation, not exploration. Gain could include an epistemic term, but I did not derive one. A free-energy-decrease priority that runs on *imagined* (forward-sampled) blocks would be curiosity in imagination. It would write nothing, so it could not violate Prop. 1, but it is not defined here (CF5's slot).
7. **The SR occupancy under p*.** T̄(p*) averages kernels over the act distribution. When p* is multimodal, the averaged occupancy can lie between real modes, which is misleading only for priority, not for the act.
8. **Privacy and storage.** The store keeps feature streams for hours. Principle 7 allows it, and eviction frees it into frozen statistics.

---

## 14. Checks (/tmp/claude-0/cf2/checks.py; identities only)

| Check | What | Result |
|---|---|---|
| K1 | (S) on A→B→C / X→B→Y, 20 each, α₀ = 0.5 | +22.34 nats (split) |
| K1b | (S) when the successor does not depend on the predecessor | −4.70 (no split) |
| K2 | filtered and smoothed pair-count totals on a 12-step stretch | 11.0, 11.0 (= 11 transitions) |
| K3 | (G) for the forward chain against the smoothed posterior | 0.233 ≥ 0 |
| K4 | Hilbert distance of two filters under alternating positive kernels | 2.21 → 0.068 → 2.4·10⁻⁵ → 6.6·10⁻⁸ |
| K5 | normalised SR occupancy sums to 1 | 1.000 |
| K5b | direct = total when the mediator does not enter | true |
| K5c | a direct effect formed by drawing his blocks from their habit marginal is **wrong**: it differs from the total at u = habit (0.53) | rejected; replaced by K5d |
| K5d | product-of-coefficients direct effect equals habit at u = habit, and equals total when K = 0 | true, true |

K5c is recorded because it caught a mistake in my first form of §5.3.

---

## 15. Hand-back

- **Operation:** one block E-step and conjugate M-step on one free energy, run on the new tick (forward only, added) while awake, and on prioritised stored stretches (forward–backward, replacing their old statistics, with clone and context split and merge by evidence) in replay. The state is a clone-structured map of contentless nodes moved by her commands and the world, bound to content per inferred context. Replay ends by re-filtering the present.
- **What is new:** replay as the waking filter's incremental E-step with exact count conservation and an exact free-energy gain, times an SR reoccupancy under her need-tilted act distribution; clone growth inside the same free energy; structure shared across inferred contexts for continuous typed content; a uniform-in-acts forgetting statement.
- **What it can do that the line cannot:** reuse order across contents; hold higher-order order and phase-type timing at frozen context; replay as part of the operation; stability across ticks for the belief.
- **What the line can do that it cannot:** continuous laws, drift with earned certainty, real-time clocks and off-time, open-world births, finer composition.
- **Weakest point:** discrete structure tiling continuous streams; replay's exactness only given each stretch's stored boundary.
