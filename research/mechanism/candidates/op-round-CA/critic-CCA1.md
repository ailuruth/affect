# Critic CCA1 on round CA: CA1 (evidential re-entrant attention) and CA2 (mobility flow)

Critic CCA1, round CA, 2026-12-13. Bound by problem-core-operation.md (operator decision of 2026-12-13), 00-brief.md, brief.md (Goal, Long-term goal, Principles), problem-internal-state-v2.md, and constraints.md §1–3.

I judged each operation on depth, originality, internal consistency and hand-coding. Every objection carries a repair. Nothing was simulated. My only computations are five identity checks in /tmp/claude-0/cca1/checks.py (results quoted as C1–C5). I read the designers' checks (/tmp/claude-0/ca1/lim.py, /tmp/claude-0/ca2/check.py) and did not edit them.

---

## 1. Summary verdicts

| | CA1: ERA | CA2: mobility flow |
|---|---|---|
| Fatal | 0 | 0 |
| Serious | 3: (S1) action and the body term sit outside the operation (a Principle 10 seam); (S2) the learned function is shallow and its keys are tied, so "attention is a special case" holds only for tied query/key attention; (S3) slow retentions are hand-set constants that cannot be trained | 3: (S1) the generality claims (the lemma, S4 as a special case, attention) hold for the abstract form, not for the parameterisation actually written; (S2) memory has no evidence variable, so consolidation is left to a free MLP, re-opening can erase, and capacity is small; (S3) the mobility bounds (one frame to months) are hand-set constants that cannot be trained |
| Minor | 7 | 6 |
| Situation-naming hand-coding | none found | none found |
| Novelty | narrower than claimed. The core identity, joint-mixture completion and forgetting online EM all have direct precedents (§2.3). What is new is the persistent mixture used as a sequence layer whose only recurrence is its own read-outs, plus a "presenter algebra" with needs as deficit-scaled precision and the other read in her own coordinates | narrower than claimed. Content- and state-gated per-coordinate time scales are the LSTM/GRU/LEM/LTC gate, and the token energy is the Energy Transformer's (§3.3). What is new is gated *gradient* flow on a learned token energy, plus a skew circulation built from attention asymmetry |

**Picks.** Most original: **CA1**. Boldest: **CA2**.
**Can they be one?** Yes, in one direction. CA1's write is exactly a natural-gradient (Fisher-preconditioned) Euler step of CA2's dissipative flow, taken on CA2's own explaining energy, with the mobility *derived* as inverse accumulated evidence instead of learned (C5; §4). Neither design as written is a special case of the other. The join is the strongest line.

---

## 2. CA1: evidential re-entrant attention (ERA)

### 2.1 Strongest form

A memory of N joint (key, value) diagonal-Gaussian items, each carrying its own evidence counts. It accepts one input type, a partial observation (o, π, ω), and performs one step:
- score items by their tempered likelihood plus log mass;
- normalise the scores into a posterior;
- read every coordinate from the posterior (prediction, completion, inversion);
- write back by a conjugate, posterior-weighted, forgetting-weighted EM step.

Seen at its strongest, the five "presenters" are not five devices. They are what the Q/K/V projections are to attention: different masks of one input. Several things the brief asks for become one equation:
- reading the other through her own body: his face, placed in her own face coordinates, completes her body;
- need-conditioned selection (brief, "Expressive structure"): the set point is presented on the body block with precision proportional to the deficit;
- satiation: the zero of a precision.

Consolidation, dormancy without erasure and recruitment all follow from the count algebra. None of them is a rule. The only recurrence is the memory's own read-outs.

### 2.2 Equation audit

**Shapes and well-definedness (E1–E4): correct.**
- ℓ_j is a scalar per item. The tempering exponent π_c multiplies the whole per-coordinate log-likelihood, including ½ log λ, which is consistent with likelihood^π.
- g = ωrπ/(ν + ν_0), with ν already updated, lies in [0,1) whenever ν_0 > 0 (also for π > 1).
- The bounds S1–S3 hold.
- The read variance v̂ is the law-of-total-variance mixture variance. Correct.

**(a) Softmax attention: holds, but only for tied query/key attention.**
- The identity ℓ_j = βq·μ_j^𝒦 + const holds for unit key variance, equal masses and normalised vectors. I re-derived it, and lim.py checks it.
- But the keys the operation actually stores are produced by the sensed presenter as q_{t−1} = W c_{t−1}, and queries are W c_t. So the score is c_tᵀ WᵀW c_{t−1}: a **symmetric, positive-semidefinite bilinear form of rank ≤ d_k** (C2).
- Standard attention scores with W_Qᵀ W_K, which is arbitrary (indefinite and asymmetric).
- So ERA as composed contains tied-QK attention, not softmax attention in general. The one-tick lag breaks time symmetry but not the PSD constraint. → Serious S2.

**(b) The KV-cache limit: correct.** Writing by position into fresh slots with gain 1 and no forgetting gives the cache.

**(c) Low-precision limit (gated linear attention): correct as an approximation, as stated.**
- I re-derived the first-order term: the −(κ/N)C decay comes from Σ_j a_j = 0.
- The (u − μ̄)(Σ_a q)ᵀ term drops a third-moment term (1/N)Σ_j μ_j^𝒱 (a_j·q) a_jᵀ. It vanishes only if value means and centred keys are uncorrelated at third order.
- lim.py writes only value means (keys held), with r equal to the prior. So the claim is checked for that regime only.
- Also, in ERA the gain κ is not constant: it is 1/(count), which saturates at about (1 − ρ) under forgetting. The "gated linear attention" reading therefore holds at steady-state counts.

**(d) Hopfield: correct in kind.** Iterating the prediction read through the context loop is a Hopfield-like map. It is not exactly Ramsauer's update, because the map from read-out to query passes through W and the context. "Hopfield-like" is the right word.

**(e) Online EM: correct.** With a constant key, ω = 1 and π = 1, it is online EM for a forgetting-weighted Gaussian mixture. It is Sato and Ishii's (2000) algorithm with a discount factor, and Neal and Hinton's (1998) incremental EM.

**"Exact weighted Welford": exact only at ρ = 1.**
- With ρ < 1 and ν_0 > 0, the data pseudo-counts decay but the prior pseudo-count ν_0 does not. The recursion is then *not* the exponentially weighted mean with a prior (C1: difference 0.013 on a random sequence; exact, 10⁻¹⁷, at ρ = 1).
- lim.py checks ρ = 1, ν_0 = 0 only.
- The recursion is still a valid convex filter, so S1–S2 stand. Minor m1.

**Re-entrant presenter semantics.**
- Sensed items store *transitions*: key q_{t−1} → content u_t.
- The re-entrant presenter writes [q_t ; ô^p_{t−1}], the *prediction of u_t keyed by the present context q_t*. That is a co-occurrence relation, not a transition.
- Items therefore hold two kinds of sample under one key semantics, and the prediction read at q_t is pulled toward the expectation of u_t (a lag bias).
- Keying it at q_{t−1} would make it information-free shrinkage toward the item's own mean. So the presenter's only new content *is* the key mismatch. Minor m2.
- The own-coordinate presenter has the same lag mismatch, more mildly: it uses the current key against items with lagged keys.

**Mass floor and N.**
- Every one of the N items decays to n_0. The total "new-cause" mass is therefore about N_free · n_0, so recruitment depends on N.
- The claim that N can be enlarged at live time "by adding broad items" changes the recruitment prior, and is not neutral.
- The CRP analogy (n_0 as concentration) is loose: a CRP gives a fixed mass α to one new cause. Minor m3.

**Outer objective: consistent.** J = −[L^s − L^𝒦] is the masked conditional NLL of the next content, computed before the write. Joint EM inside versus conditional loss outside is stated honestly.

**What is learned versus set:** see the table in §2.5. The inner rule has no free rate, which is a real strength.

### 2.3 Prior work and novelty

Closest prior work, with what each already has:
- **Movellan and Gabbur, Probabilistic Transformers (arXiv 2010.15583, 2020); Gabbur, Bilkhu and Movellan (NeurIPS 2021, arXiv 2106.15338).** Attention as inference in a Gaussian mixture, and EM-based *online adaptation of key and value parameters* from partial supervision (the abstract states "Expectation Maximization algorithms for online adaptation of key and value model parameters"; I read it for this round). The identity in §4a and the idea of an EM write to keys and values are both theirs. ERA's addition is persistence across days with forgetting-weighted counts, and use as a sequence model's state.
- **Ghahramani and Jordan, "Supervised learning from incomplete data via an EM approach" (NIPS 1994)** (from prior reading). A joint Gaussian mixture over inputs and outputs, regression by conditioning on *any* observed subset, missing data native. That is ERA's "prediction, completion and inversion as masks of one joint" in 1994 form.
- **Xu, Jordan and Hinton, "An alternative model for mixtures of experts" (NIPS 1994/5)** (from prior reading). Gating as the normalised Gaussian likelihood of the input under each expert, which is softmax over Gaussian keys.
- **Sato and Ishii, "On-line EM algorithm for the normalized Gaussian network" (Neural Computation 12(2), 2000)** (confirmed by search for this round). Online EM for exactly this joint gated mixture, with a *discount factor* for non-stationary data. ERA's E4 for the sensed presenter is this algorithm with diagonal covariances, constant-output experts and per-coordinate masks.
- **Gershman, Blei and Niv (2010); Gershman et al. (2017).** Latent-cause inference with a temporal prior: modification versus new cause. ERA cites this correctly.
- **Titans/TTT (2024), Mesa-layer (von Oswald et al. 2023).** Sequence layers whose state is an inner learner. The Mesa-layer's inner step is closed form too (optimal least squares).

**What is genuinely new (my reading):**
1. A forgetting-weighted joint mixture used as a **recurrent sequence layer whose only recurrence is its own read-outs**, trained by backpropagation through its conjugate writes. Sato–Ishii and Ghahramani–Jordan are function approximators, not sequence models. Gabbur adapts within one inference pass.
2. **Needs as a deficit-scaled precision on a presentation of the same retrieval.** Satiation is then an exact zero of the operation, and need-conditioned salience is an inference over memory, not a reward. Active inference puts preferences as priors over outcomes, but not as a deficit-scaled precision on content-addressed recall. I found no precedent.
3. **The other read in her own coordinates as a routing of the same partial observation.** This is Principle 3 made one presenter.
4. Dormancy without erasure as the count floor (small, but clean).

Overstated: claim (i) "one operation whose single input is a typed partial observation of a joint item" is Ghahramani–Jordan's except for the typing. Claim (ii), the conjugate forgetting-weighted posterior-weighted EM write, is Sato–Ishii's. ERA should say so. Minor m4 (a statement repair, not a design repair).

### 2.4 Breadth: what could emerge, and what it cannot represent

**What could emerge.** Anything a conditional mixture over raw typed content can express:
- multimodal expectations and ambivalence (H(r));
- overlay with possible return (renewal, spontaneous recovery);
- modification versus new memory;
- habituation and sensitisation through item variance;
- need-dependent salience that returns to neutral at satiation;
- per-person item separation from identity context;
- itinerant loops between items, a mood-like region.

These follow from the equations without being named. The structural ablations are well derived: N = 1 overwrites; low precision collapses to one linear map; key-only writing loses latent-cause separation.

**What it cannot represent, or represents badly:**
- **Factorial, compositional state.** A mixture represents a combination of independent factors (person × topic × bodily state × time of day) only by enumerating it as an item. The number of items needed is the product of the factor counts. Heads are parallel but combined only by concatenation in R_t, not as factors of one posterior. The brief's "structure over people, relationships, episodes, topics and time" is exactly factorial.
- **Smooth extrapolation and novel combinations.** Every read is a convex combination of stored means (S1). ERA cannot predict content outside the hull of what she has seen. The only nonlinearity is the posterior.
- **Depth.** The only learned map is W, which is linear from context to keys. Heads are not stacked. The outer model's whole learned function class is "linear keys + mixture".
- **Self-change in absence.** Between presentations only counts decay. With no input the context loop can iterate, but nothing in the state *moves* over days of absence except masses. Whether that is right is an operator matter (`own.time`); I note only that the operation leaves little room for it.
- **Intrinsic rhythm or phase.** Only through the loop at a fixed 10 Hz tick; there is no continuous-time dynamics.

### 2.5 Hand-coding table

No term, item, presenter, prior or loss names a situation or behaviour. The §11 illustrations are clearly marked. The remaining debts are structural choices and hand-set values.

| Item | Class as given | My reading | Repair |
|---|---|---|---|
| Five presenters in a fixed order (sensed, re-entrant, prediction, own-coordinate, preferred) | structural | A hand-written program of five calls. Argued by analogy to Q/K/V, which is fair for the read masks, but the order and the re-entrant one are choices | One presenter family P = (A z_t, Π(z_t), ω(z_t)) with the observation mask *learned* as a mixture over coordinate patterns of z_t. Keep innate only the two routings that carry meaning (Γ to her own body; b* on the body block). Argue writes-before-reads as causality |
| Re-entrant presenter, keyed q_t with content ô^p_{t−1} | structural | mixes transition and co-occurrence semantics (§2.2) | Drop it: re-entry already exists in the read → context → query loop. Or give it a learned key lag (a soft mixture over q_{t−k}) |
| Γ = identity, his F-blocks → her F-blocks | structural, argued (P3, K7) | justified | Keep. Add a learned residual on the value precision only (as CA2 does), so Γ still means "her own body" |
| Deficit-linear precision κ ⊙ \|b* − b\|, ω = 0 | structural, argued | well argued (exact zero at satiation; never writes wishes) | Keep the form. Let κ be learned by the same evidence objective during living (the body block is observed then), not by a downstream policy (S1) |
| One-tick key lag | structural | a hand-set horizon: items store only one-tick transitions | Learned multi-lag keys (keys from q_{t−k} for a few log-spaced k with learned weights), or a lag coordinate in the key |
| Six retention groups, log-spaced about 1 s to 30 days, slow ones never trained | structural | **a hand-set constant presented as structure** (S3) | Make retention per item a posterior: ρ_j = 1 − ĥ_j, where ĥ_j is the item's hazard inferred from its own surprise history (Bayesian forgetting with an estimated forgetting factor; volatility learning). Long time scales are then learned by living, inside the count algebra |
| N = 1024, H = 8, d_k = 48, 10 Hz | structural | capacity and cost; fine | none needed. Fix the n_0–N dependence (m3) |
| n_0, ν_0, s²_min | learned | fine; n_0 should scale as α/N_free | Parametrise n_0 = α/N_free with α learned |
| Frozen sentence encoder plus fixed 64-d projection; identity descriptors in context only | structural | fine | keep |
| Value block raw (not learned) | structural, argued (likelihood collapse) | argued well for the value block, but it forces depth out of the model (S2) | Keep the value block raw. Make the key map deep (any network of context), which carries no collapse risk because the outer loss is conditional |

### 2.6 Objections and repairs

**S1 (serious): action and the body term sit outside the operation.**
- Principle 10 asks that homeostasis, mimicry and regulation follow from the core's equations. ERA builds and reads state. Choosing face, voice and timing is a downstream read-out, and κ is adapted "through whatever downstream policy reads k̂^b and ô^b".
- **Repair (keeps the core):** make action a completion. Her own outputs y, a at t+1 are value coordinates of every item, because items store context → u_{t+1}, which includes her own acts.
  - Define her act as the read of her own F-blocks under one joint presentation: the key q_t, plus the set point on the body block with deficit-scaled precision. That is the preferred presenter's ô^b, restricted to her own F-blocks.
  - This is control as inference (Attias 2003; Toussaint; Levine 2018) inside ERA's single operation. At satiation it reduces to the prediction read, so her act is then her own habitual completion, which is imitation of the population prior.
  - Multi-step consequences come from iterating the loop without sensed input (imagined rollouts through the same read).
  - κ is then learned during living by the same log-evidence objective, because the body block is observed while living. No separate policy objective is needed.
  - Principle 6 is preserved: nothing scores his face.

**S2 (serious): shallow, tied learned map, and an attention claim limited to tied QK.**
- **Repair:**
  1. Write keys with their own map, k_t = W_K c_{t−1}, and query with W_Q c_t. The likelihood −½‖W_Q c − μ^𝒦‖² over keys written by W_K then gives the general (indefinite, asymmetric) bilinear score, so softmax attention becomes a true special case.
  2. Let W_K and W_Q be deep networks of the context, or stack ERA layers so that one layer's read-outs are the next layer's context. Depth is then composition of the one operation.
  3. For factorial structure, combine heads as a product of experts: the joint posterior over (item of head 1, …, item of head H) factorises, and completion multiplies their predictive densities. This represents combinations without enumerating them.

**S3 (serious): slow retentions are hand-set.** Repair: as in the table, an inferred per-item hazard. This also answers the "no gradient beyond one minute" weakness at the level of the inner rule, because forgetting rates are then *estimated by living*, as means and variances are.

**Minor objections:**
- **m1. "Exact" Welford holds only at ρ = 1 (C1).** Repair: decay ν_0 with ρ toward a floor (a prior that is itself forgotten), which makes the recursion exactly exponentially weighted, or restate the property as a convex filter.
- **m2. Re-entrant semantics.** Repair: as in the table.
- **m3. Mass floor scales with N.** Repair: n_0 = α/N_free.
- **m4. Novelty statement overstated.** Repair: cite Ghahramani–Jordan 1994, Xu–Jordan–Hinton, Sato–Ishii 2000 and Gabbur et al. 2021, and restate the novelty as §2.3 1–4.
- **m5. Posterior saturation (D ≈ 330).** The designer's repair (per-block normalisation of the likelihood, learned π) is adequate. Add per-head channel subsets as learned value masks.
- **m6. Joint versus conditional mismatch.** Keep joint EM. The key block's density is cheap to model with a learned π_𝒦, and the closed form is worth more.
- **m7. The mirror write (ω_mir > 0) writes his face as her own face content.** That pollutes her own-face statistics. Repair: when ω_mir > 0, write only the *completed* (unobserved) blocks, never the routed ones.

---

## 3. CA2: mobility flow

### 3.1 Strongest form

One law:
dZ/dt = (J − R)∇_Z E, dy/dt = −Γ∇_y E + noise.
- The state is a set of n tokens. E is one learned energy:
  - attention-energy interaction among tokens;
  - a token-mixture likelihood of each present typed input and of her own output;
  - a body tilt linear in deviation;
  - a coercive term.
- R is a diagonal mobility computed from content. J is a skew circulation built from attention asymmetries.

At its strongest this abolishes the write rule. "Learning by living" is the state's own motion: memory is low mobility, recall is responsibility, re-opening is content-raised mobility, and action is descent of the same E with respect to her outputs.
- The state never pauses: across a gap of days it keeps moving under the same law.
- The Lyapunov property holds for every θ. No trained parameter can make it run away under held input.
- It is the only design of the two in which perception, memory, action and idle self-change are literally one equation.

### 3.2 Equation audit

**E terms and their bounds (§2.5): correct.**
- ν bounds q·k ≤ d, so E_int ≥ −n(d + log(n−1)/β).
- e ≥ −(1/β) log n − b_max.
- The tilt is bounded for bounded δ. E is coercive through λ/2‖z‖².

**Closed-form gradient (§2.6): correct.** I re-derived both attention terms (what l attends to; who attends to l) and the responsibility × error term. check.py confirms the mixture term (6.5·10⁻¹⁰).

**J skew: correct.** J_ji^T = (a_ji − a_ij)C = −J_ij for C symmetric, and J_ii is a sum of skew bases. P1, dE/dt = −∇EᵀR∇E − Γ‖∇_yE‖² ≤ 0, holds for any state-dependent skew J. P2–P4 follow.
- The noise on y adds the Itô term T_yΓ tr∇²_yE, so E can rise by noise, as stated.
- Clipping to the box is a projection, which preserves descent for the deterministic part.

**"Mixture likelihood" is exact only if Σ_i e^{b(z_i)} is constant.** b is unnormalised and depends on Z, so e = −log p(u | Z) + log Σ_i e^{b_i}. The flow can lower e by raising every b, which is bounded but not a likelihood gain. Minor m1.

**The lemma (§3.3) is true but does not apply to the parameterisation.**
- The construction is right (and known: generalized Hamiltonian realization, Wang, Li and Cheng 2003; port-Hamiltonian representations of dissipative systems, van der Schaft; from prior reading). But it uses a rank-one, dense R = −(f·g)/‖g‖⁴ ggᵀ and a J that depends on f.
- Those J and R are not smooth at equilibria. They depend on the direction of approach (C4: for f = Ax near 0, R changes from [0.19, 0.28; 0.28, 0.43] to [0.004, 0.016; 0.016, 0.057] with direction).
- CA2's own family has R diagonal, J restricted to intra-token skew bases plus (a_ij − a_ji)C with one symmetric C, and E = λ/2‖Z‖² plus bounded terms.
- So "the form costs no generality" is true of the form and false of the design. Every inductive bias sits in the parameterisation, as the designer says, but the expressivity claim in §10.1 ("any field with E as a Lyapunov function, given enough capacity") does not follow from it. → Serious S1.

**S4 as a special case: holds only for diagonal SSMs.**
- The identity A = KQ with sym(K) = −½Q⁻² is correct; I re-derived it. But within CA2, Q ≈ λI (ψ is bounded), so R = −sym(A)/λ must be **diagonal**.
- So the included linear class is A = λ(J − diag μ): diagonal-plus-rotation SSMs (S4D-type, Mamba's real diagonal A, with rotation blocks from J_ii).
- S4 proper (the DPLR HiPPO matrices) is not included. HiPPO-LegS has a dense negative-definite symmetric part (C3: eigenvalues of sym(A) in [−32.5, −0.5]), so it needs a non-diagonal R.
- A non-normal stable A such as [[−1, 3], [0, −1]] has an indefinite symmetric part and needs Q ≠ λI.
- check.py tests the abstract identity with a dense K, not CA2's parameterisation.

**Attention as a special case: holds only for tied values.**
- One Euler step on E_int gives an update whose "values" are J_qᵀ k_j, the transposes of the query and key maps.
- Attention with an arbitrary W_V is not a gradient field (it is non-conservative). Hoover et al. (2023) note the same tying.
- J could restore non-conservative routing, but with one symmetric C shared by all pairs it is too narrow to do so.

**Prediction versus perception.**
- Under input, fast tokens equilibrate to explain the *present* items (full equilibrating step when μh ≫ 1/L̂). The state is mostly a posterior about now.
- Expectation of the next input comes only from slow tokens and J. In training it comes from rollouts with exteroceptive input withheld, while in living the flow always has input. That is a train/live mismatch, like closed-loop versus teacher-forced training. Minor m2.

**Action.** ∇_yE contains no body term (the tilt does not depend on y). The body moves action only through tokens that the tilt moves and that then predict y. That is active inference's "action fulfils predictions", and it is consistent. Noted, not an objection.

**Discretisation: honestly described.** Explicit Euler circulation raises E by O(h²), circulation is truncated over long gaps, and a discrete-gradient integrator (Itoh–Abe) is named. Minor m3.

**Learned versus set:** five free MLPs (ψ, b, ρ, ω, χ) plus the projections. The mobility network ω carries the whole memory policy with no structure (S2).

### 3.3 Prior work and novelty

Closest prior work:
- **Content- and state-gated per-coordinate time scales.**
  - LSTM forget gate f_t = σ(W x_t + U h_{t−1}) (Gers et al. 2000) and GRU update gate (Cho et al. 2014): per-coordinate retention from input *and state*.
  - GRU-ODE (De Brouwer et al. 2019): the continuous-time version.
  - LTC/CfC (Hasani et al. 2021, 2022): time constants from state and input.
  - **LEM (Rusch, Mishra, Erichson and Mahoney, ICLR 2022, arXiv 2110.04744)**, read for this round: Δt_n = Δt·σ̂(W₁y_{n−1} + V₁u_n + b₁) per coordinate, an explicitly *multiscale* ODE whose time steps depend on state and input, with fast and slow states.

  CA2's claim (1), "dissipation computed from content match … so that time scale is selected by content", is in substance this gate. CA2's ū_i and z̄_i are attention-pooled rather than linear, which is a refinement, not a new mechanism.
- **Energy Transformer (Hoover et al., NeurIPS 2023, arXiv 2302.07253).** Tokens descend an engineered energy whose attention term has dynamic keys and queries. CA2's E_int is essentially ET's energy attention. ET has one time constant, no input stream over time and no skew part, as the designer says.
- **Active inference.** Action as descent of the same free energy, perception as descent: claim (2), one energy as Lyapunov function, likelihood and action potential, is active inference's free energy (Friston et al. 2010), made learned.
- **Port-Hamiltonian, GENERIC and dissipative networks; coupled-oscillator RNNs** (Rusch and Mishra's coRNN, 2021). (J − R)∇H with learned parts, and conservative-plus-dissipative recurrences for long memory.
- **Mamba.** The designer's comparison is right that Δ there depends on the input only.

**What is genuinely new (my reading):**
1. **A gated *gradient* flow.** The content-dependent gate multiplies the gradient of a learned energy, so any gate keeps the Lyapunov property. Gated RNNs have no energy, and energy models have no content gate.
2. **A skew circulation built from the state's own attention asymmetry**, J_ij = (a_ij − a_ji)C. I know of no precedent. It lets tension route along who-attends-to-whom without being spent.
3. Making memory, recall, re-opening and action positions of one flow, with **no write rule**. That is a framing more than a mechanism, but a bold and coherent one.

Claim (1), as worded, is overstated against LSTM/GRU/LEM/LTC. The designer compares to LTC but misses the gated-RNN line and LEM. Minor m4 (statement repair).

### 3.4 Breadth

**What could emerge:**
- fixed points, limit cycles and conservative rhythms (moods that hold, rhythms that persist, phase and timing expectations from J_ii rotations);
- mood-congruent perception through slow tokens deepening wells;
- re-entry without input;
- per-person baselines in tokens bound to identity;
- mirroring through the shared face head;
- holding on versus letting go as mobility, neither built in;
- idle self-change across gaps.

CA2 has *continuous time and autonomous dynamics*, which ERA lacks.

**What it cannot represent, or represents badly:**
- **Uncertainty as state.** Tokens hold points. There is no per-token confidence or evidence count, so "how sure she is" is only implicit in responsibilities. A token cannot tell a well-confirmed expectation from a fresh one, and that is exactly what consolidation needs.
- **One-shot durable storage at a known strength.** Storing requires ω to raise a token's mobility at the event and lower it afterwards. Nothing in the form says when.
- **Capacity.** n·d = 32,768 numbers (128 KB) for months of temperament and relationship is small next to ERA's roughly 8·10⁶. The brief's richness test is met in form (tokens, attention) but thinly in size. n can grow (cost is n²d).
- **Arbitrary value routing** (§3.2): the conservative part is too narrow to restore it.
- **Exact long-gap circulation**: truncated by S_max·h_max.

### 3.5 Hand-coding table

No term names a situation or behaviour, and the §10.3 illustrations are marked.

| Item | Class as given | My reading | Repair |
|---|---|---|---|
| μ_max = frame rate | structural | argued (sensor rate) | keep |
| μ_min ≈ several months | structural | **a hand-set constant presented as structure**; untrainable (S3) | Let the gate saturate toward 0 (no floor), and set slow mobilities by an inferred per-token volatility during living (the hazard repair in §2.5). Alternatively keep a floor but state it as an innate debt with its ablation prediction |
| λ > 0 (self curvature) | structural | sets the metric Q = λI, which restricts the linear class (S1) | A learned PD metric ½zᵀQ_θz in E_self |
| R diagonal | structural (implicit) | restricts the class (S1) | R = diag(μ) + LLᵀ with a content-computed low-rank L. This is S4's own DPLR form, and it brings S4 in |
| J_ij = (a_ij − a_ji)C with one symmetric C | structural | too narrow to give non-conservative routing | J_ij = a_ij M − a_ji Mᵀ with M learned and arbitrary. This is still skew (J_jiᵀ = a_ji Mᵀ − a_ij M = −J_ij) and gives attention-like routing with an arbitrary value map in the lossless part |
| Linear entry of δ | structural, argued | well argued (exact satiation) | keep |
| Shared face head plus residual | structural, argued (P3) | justified | keep |
| J_Zy = 0; noise only on y | structural | reasonable; alternatives named | keep, with an ablation prediction for T_Z > 0 |
| n = 256, d = 128 | structural | small for months (§3.4) | argue n from capacity, or let n grow by a learned recruitment (as ERA's free items) |
| λ_h, γ_d, homeostatic weights W | learning hyperparameters | λ_h weights two objectives against each other by hand (m5) | see m5 |
| Mobility net ω (free MLP) | learned | it carries the whole memory policy with no structure (S2) | see S2 |

### 3.6 Objections and repairs

**S1 (serious): generality claims exceed the parameterisation.** The lemma, S4 and attention are special cases of the abstract form only (§3.2, C3, C4). Repair:
- a learned metric in E_self;
- R = diag(μ) + LLᵀ (DPLR);
- J_ij = a_ij M − a_ji Mᵀ.

With these, S4 (DPLR) and attention with an arbitrary value map (in the conservative part) become actual special cases. Restate §10.1 as an expressivity claim about this family, not about the lemma.

**S2 (serious): memory without evidence.**
- Consolidation, protection from erasure, and when a token becomes slow are all left to the free mobility MLP ω. The designer's own failure modes 1 (collapse) and 2 (re-opening erases) follow directly.
- **Repair (from CA1, keeping the core):** give every token per-coordinate evidence coordinates ν_i (and optionally precisions), moved by the same flow. Make the base mobility the inverse Fisher information of the token's explaining term, μ_i = 1/(Λ(ν_i + ν_0)), with ω only *modulating* it.
- Then:
  - consolidation (used tokens harden), dormancy (decaying evidence re-opens mobility) and one-shot storage (a fresh token takes a full step) follow from the count algebra;
  - re-opening by match becomes a learned departure from the Bayes-optimal baseline, not the whole policy;
  - the descent step becomes a natural-gradient flow, which is still Lyapunov because R stays PSD.
- This is the join in §4.

**S3 (serious): μ_min is hand-set and untrainable.** Repair: in the table.

**Minor objections:**
- **m1. Unnormalised mixture weights.** Repair: b_i → log softmax_i b(z_i).
- **m2. Train/live mismatch of the predictive rollout.** Repair: train with input present on random subsets of the horizon (mixed teacher forcing), or add an explicit lag argument to g(z, τ, Δ), so tokens predict u_{t+Δ} directly.
- **m3. The integrator.** Use the discrete-gradient integrator as the default for J, because P1 is a headline property.
- **m4. Novelty statement against gated RNNs and LEM.** Repair: cite LSTM/GRU/GRU-ODE/LEM/LTC and restate the novelty as §3.3 1–3.
- **m5. Two objectives (E inside, L = L_pred + λ_hL_homeo outside) with a hand weight.** Principle 10 asks for one stated objective. Repair: score the body inside the same likelihood. δ is an observed item in living, so its tilt log-likelihood is part of L_pred, and the satiable "cost" becomes the tilt's own prior over δ (an innate base measure centred on the satiated set). λ_h then disappears.
- **m6. Token clustering.** The designer's monitor is fine. Add the explaining term's competition as an argued counter, or an orthogonality-favouring self term in ψ.

---

## 4. Can they be one?

**Yes, in one direction, and the join is better than either.**

**CA1's write is a step of CA2's law.**
- Take CA2's explaining energy for one presentation: e = −log Σ_j n_j N(o; μ_j, diag s_j²)^π, which is ERA's ℓ.
- Its gradient with respect to μ_jc is −r_j π_c λ_jc(o_c − μ_jc).
- The Fisher information of item j's accumulated, tempered evidence is (ν_jc + ν_0)λ_jc.
- A natural-gradient Euler step with step size ω, that is a dissipative step with R_jc = ω/((ν_jc + ν_0)λ_jc), gives ωr_jπ_c(o_c − μ_jc)/(ν_jc + ν_0). That is exactly ERA's E4 mean update (C5; it is also Sato's result that online EM is a natural-gradient method).
- So **ERA's write is a mobility-flow step with J = 0 and E_int = 0, at h = 1 per tick, with the mobility derived as inverse accumulated evidence instead of learned**, plus the count state (n, ν) as extra coordinates.

**Neither design, as written, is a special case of the other:**
- CA2 has token interaction (E_int), circulation (J), continuous time and action as descent, which ERA lacks.
- ERA has per-coordinate variances and counts, partial-observation presenters (including deficit-scaled precision and own-coordinate routing) and read-out-only recurrence, which CA2 lacks.

**One real design difference the join must settle** (a design question, not the operator's):
- In ERA a need *never writes* (ω = 0 on the preferred presenter). It only selects.
- In CA2 the tilt *moves* tokens: the body changes state.
- A joined operation could keep both. The tilt acts in the energy, but with zero mobility on value coordinates (selection without writing), or with learned mobility. The choice has to be argued.

---

## 5. Picks

**Most original: CA1.** Its core identity, joint-mixture completion and forgetting online EM each have direct precedents. But three of its pieces have none I could find, and each is something the brief asks for and no prior operation states as one input:
- needs as a deficit-scaled precision on content-addressed recall, which is exactly need-conditioned attention, with satiation as an exact zero;
- the other read in her own coordinates as a routing of the same observation;
- a persistent mixture whose own read-outs are the sequence model's only recurrence.

CA2's main novelty claim, content-selected time scales, falls largely to gated RNNs and LEM. Its genuinely new piece, attention-asymmetry circulation, is one term.

**Boldest: CA2.** It stakes everything (perception, memory, recall, re-opening, action and idle self-change across days) on a single continuous law with no write rule, no layers and no store. It accepts the costs: double backprop, no parallel scan, fixed capacity, and memory left entirely to a dissipation field.

---

## 6. Strongest line and slots for round CB

**Strongest operation:** the join. CA1's evidential items are the content, and CA2's (J − R)∇E is the law, with R derived from evidence and modulated by content. Taken alone, CA1 is the stronger: it is more internally consistent, has fewer free networks and a rate-free inner rule, and its special cases come closer to holding as stated. CA2 contributes what CA1 lacks: continuous time, autonomous dynamics, action inside the law, and a Lyapunov guarantee.

**Slot CB1: evidential mobility flow (the join, written as one operation).**
- **State:** a set of items/tokens carrying (mean, per-coordinate precision, evidence counts).
- **Energy:** the tempered negative log-evidence of all current partial presentations (ERA's ℓ), plus a token interaction, plus the body tilt.
- **Mobility:** R = inverse Fisher information (from counts) × a learned content modulation, plus a low-rank term.
- **Circulation:** J_ij = a_ij M − a_ji Mᵀ.
- **Action:** descent on her own output coordinates, shown to equal completion of those coordinates under the deficit-precision presentation.
- **Must derive:** ERA's write as the natural-gradient step (§4); softmax attention with untied keys, DPLR S4, gated linear attention and online EM as actual special cases of the written parameterisation (not of an abstract form); P1 under held input with the count dynamics included; one stated objective (log-evidence) serving as inner rule, outer loss and action potential, with no hand weight between prediction and homeostasis.
- **Must settle** whether a need moves state or only selects (§4), and argue it.
- No simulations.

**Slot CB2: time scales, consolidation and composition inside the join.** Deepen the two unsolved problems both designs share.
1. **Slow time scales learned by living.** Make retention/mobility a per-item posterior: an inferred hazard or volatility from the item's own surprise history (Bayesian forgetting with an estimated forgetting factor). Months-long time constants are then estimated by living, not set as μ_min or the retention groups. Say what the state does across gaps of hours to days, from the equations.
2. **Composition.** Factorial structure over people, topics, bodily state and time as a product of mixtures (heads as factors of one posterior), and depth as stacked applications of the one operation with deep untied key maps. Derive what a low-dimensional or non-factorial ablation cannot do.

Also how the outer maps acquire bodily structure when offline data has no body channel.

---

## 7. Candidate questions for the operator

**None new.** Context notes beside existing switches only (none decided):

| Switch | Where each operation leaves room for it |
|---|---|
| `own.time` | CA2's state moves during gaps under the same law. In CA1 only counts decay in absence, unless the context loop is iterated. The joined design (CB1) will have to state which, and that choice touches this switch |
| `ache.ages`, `mourn.drains` | CA1: slow retentions and the floor n_0, which become inferred hazards under the CB2 repair. CA2: the J/R split and the mobility floor |
| `detach`, `letgo.operator` | the mobility or retention allowed for tokens bound to one person, in both |
| `hostile.binds`, `bond.any` | CA1: the κ weights across body coordinates. CA2: the innate deviation map δ |
| `L27`, `protest.valued` | neither operation has any term that values her outputs by their effect on him. Both would need an objective change to touch these |
