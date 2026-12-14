# CN6: Composition compiled by replay. The read stays CM3's chain of content-addressed hops inside the one tick, with five changes. (1) Its learning statistics come from the exact scores of the kept beam plus one moment-conserving remainder, so "no movement without evidence" holds exactly at every beam size and for every way of choosing the beam. (2) The transfer form is only the beam's proposal, and a contour shift removes its exponential dependence on dimension. (3) The map between hops is restated as a map on conditional-Gaussian beliefs: linear in their lifted coordinates, a function of history, and universal in the present stalk only under rSLDS-type recurrence. (4) A hop's query can take two sources, the present and the last result, as a product of experts, which makes the gate a conjunction. (5) Replay, the tick on stored data, applies the read at every stored position in parallel and writes the composed kernel of a used relation word into the entry as a field of the type the store already holds (a successor kernel). Powers of two are compiled by squaring, so a k-fold composition costs at most ⌊log₂k⌋ + 2 live hops over consolidated content. No write rule and no kind of state is added.

Designer CN6, round CN (deepening; full pace), 2026-12-14. Slot (00-brief.md, CN6 row): *composition at scale. The read's learning statistics from exact scores (keeping "zero without evidence" at finite size); its universality restated for history-dependent configuration weights; composition beyond one recurrent reader (query accumulation, pointer doubling or parallel reads) at no new rule or kind of state; compared on paper with transformer composition.*

**Binding sources read.**
- Round CN's 00-brief.md.
- problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles.
- report.md: the summary, Report 89 and the open-questions list.
- CM3 in full (the parent).
- CL1 §§2–3 (the read's objects, term, learning and V5).
- CM1 §§0–2 and 6 (the host's objects, rule 1 with the store's allocation, the count and the eight exceptions in four groups).
- CM2 §3.3 (the need proposal (Gγ), its exact weights (IS), the class rec-imag) and (W°).
- critic-CCM1.md §§2 and 5; critic-CCM2.md §§1, 4 and 8; critic-CCM3.md §§4, 8 and 9.

**Primary sources read this round, in the original.**
- **Sanford, Hsu and Telgarsky 2024b**, *Transformers, parallel computation, and logarithmic depth* (arXiv 2402.09268, HTML text).
  - Definition 4.1: find¹_X(i) is the largest j ≤ i with X_{j−1} = X_i; find^k = find¹ ∘ find^{k−1}; hop_k(X)_i = X_{find^k(i)}.
  - Theorem 4.2: a causally masked transformer computes hop_k with L = ⌊log₂k⌋ + 2 layers, embedding dimension O(1) and one head.
  - Appendix D.1 (the construction): the first two layers compute find¹ "using a similar approach to the induction heads construction of Bietti et al. (2023)" (layer 1 fetches each token's predecessor, layer 2 finds the latest position whose predecessor matches). Later layers "employ a doubling trick": after layer ℓ each position holds the pointer find^{2^{ℓ−2}}(i) and the token it points to, and a partial sum of k's binary digits with its pointer.
  - Corollary 5.2: a depth-L, width-m multi-layer RNN that outputs hop_k satisfies L ≥ k or m = Ω(N/k⁶).
- **Olsson et al. 2022**, *In-context learning and induction heads* (transformer-circuits.pub, text). The definition: "Prefix matching: The head attends back to previous tokens that were followed by the current and/or recent tokens" and "Copying: The head's output increases the logit corresponding to the attended-to token". The circuit pairs a "previous token head" in an earlier layer with the induction head. The paper also hypothesises "fuzzy" or "nearest neighbor" versions.
- **Linderman, Johnson, Miller, Adams, Blei and Paninski 2017**, *Bayesian learning and inference in recurrent switching linear dynamical systems* (AISTATS; arXiv 1610.08466, text).
  - In the classical SLDS, z_{t+1} given z_t is independent of the continuous state: "if a discrete switch should occur whenever the continuous state enters a particular region of state space, the SLDS will be unable to learn this dependence."
  - Eq. (4): z_{t+1} | z_t, x_t ∼ π_SB(ν_{t+1}), with ν_{t+1} = R_{z_t}x_t + r_{z_t}. Through the logistic stick-breaking link, "the latent space is iteratively partitioned with linear hyperplanes".
  - Special cases: shared, ν = Rx_t + r_{z_t}; recurrence-only, ν = Rx_t + r.
  - The recurrence "renders the recurrent SLDS non-conjugate". Inference uses Pólya-gamma augmentation with message passing.

**From prior reading, not re-checked this round:**
- Wyllie 1979 (pointer jumping; list ranking in O(log n) parallel steps);
- Dayan 1993 (the successor representation); Stachenfeld, Botvinick and Gershman 2017; Momennejad and Howard 2018 (multiscale successor representations);
- Laird, Rosenbloom and Newell 1986 (chunking); Sutton, Precup and Singh 1999 (options);
- Moore and Atkeson 1993 (prioritized sweeping); Mattar and Daw 2018 (prioritized replay);
- Louis 1982; Lange 1995; Deng, Kim, Chiu, Guo and Rush 2018 (latent alignment trained by marginal likelihood); Ackley, Hinton and Sejnowski 1985 (positive minus negative phase);
- Esscher 1932 and Daniels 1954 (exponential tilting; the saddle point);
- Breiman 1993 (hinging hyperplanes: continuous piecewise-affine maps are dense in the continuous functions on compacts); Sontag 1981;
- Sukhbaatar et al. 2015 (MemN2N, as CM3 quoted it); Dobrushin's contraction coefficient (classical).

**No validation was run.** Five equation checks are in /tmp/claude-0/cn6/checks.py, with output in checks.out (§11). I read no other round-CN design.

---

## 0. The operation in one paragraph

The host is CM1's join. Her state is X = (q, 𝒮). It has two write rules, the tick (predict, one generalised-Bayes condition, one moment-conserving projection that also allocates the store; replay is the tick on stored data) and the commit (hypothesis edits only). The read is CM3's.
- Hop j takes the belief the last hop returned and draws a configuration piece from that belief's marginal and a relation from ϖ_h(· | e).
- It gates the store with the relation's piecewise-affine image of the belief and returns the stored belief k_r positions after the chosen entry.
- Values add into the predict through Γ_{r,e}, and keys chain.
- The next observation scores the whole tuple in one Bayes step.

**What this design changes or adds.**

1. **(L★) Exact statistics, finite size.** Every read block's site is Fisher's identity computed on the kept beam *with exact Gaussian scores*, plus one moment-conserving remainder whose likelihood is the prior-weighted average. The site is exactly zero whenever the observation's law does not depend on the read, for every beam and for every rule that chose it (Prop. L★). Under weak evidence its error is exactly G_rem·Cov_{g|rem}(L/p, ∇log ĝ). The transfer form only proposes the beam.
2. **(T★) The tilted transfer form.** Shifting the frequency contour by iPv̂ (exponential tilting at the reference residual) makes the reference tuple's summand constant. The relative error of a tuple's likelihood ratio becomes (e^{Δ²} − 1)/N, with Δ the tuple's Mahalanobis distance from the reference, in place of an error that grows like e^{d_eff}/N. The chain recursion is unchanged.
3. **(P′) The map between hops, on beliefs.** On conditional-Gaussian (CG) beliefs the hop's mean map is linear in the lifted coordinates z_e = w_e·[1; m_e], so all of its nonlinearity is the filter's own lift of history. It is universal *in the present stalk* only where the index's transition block reads the stalk (Linderman et al.'s recurrence). Adding that recurrence is a commit on an existing block. The claim "the MLP analogue" is withdrawn in favour of "regime-gated affine maps (rSLDS-type), partition shared with the laws".
4. **(Q) Query accumulation as conjunction.** A hop's gate may take two sources, the present b⁰ and the last result b^{j−1}, as a product of Gaussian experts on the key. That is one fused Gaussian gate (still a conditional logit, concave in the stacked query maps), and it is an AND over the two matches. The present source's width starts at infinity (off) and closes only with evidence.
5. **(D) Compilation by replay.** Hops keyed by stored beliefs with no present source form a Markov kernel on the store that does not depend on the present. Replay computes that kernel at every stored position, the read applied in parallel over positions, and writes it as an entry field. A field is the composed endpoint law J_ω(· | ι) of a relation word ω. Its type is the successor kernel the store already holds for merged positions.
   - Powers are compiled by squaring (Chapman–Kolmogorov).
   - Credit through a compiled jump is Fisher's identity on its bridge, computed in replay.
   - Fields are store atoms: valued by CM1's V, released by rule 1's allocation, and refreshed by CM3's recall-ordered priority.
   - The live tick then reaches a k-fold composition over consolidated content in at most ⌊log₂k⌋ + 2 hops. That is Sanford et al.'s transformer depth, paid for once per store version rather than once per forward pass.

**The one-line form** (one head; everything not written is CM3's read inside CM1's tick):

  ι¹ ~ g(· | 𝒬¹),  ι^j ~ { g(· | 𝒬^j) for a live hop;  J_ω(· | ι^{j−1}) for a compiled hop },  𝒬^j ∝ ∏_{i∈𝒮_j} 𝒩(A^{(i)}_{r,e} m_i + δ^{(i)}_{r,e}, Σ^{(i)}_{r,e} + A^{(i)}R_iA^{(i)ᵀ}),  𝒮_j ⊆ {0, j−1}   (R★)

  J_{ω∘ω}(· | ι) = Σ_c J_ω(c | ι)·J_ω(· | c)  (written by rule 1 under the replay handler, top-m + moment-conserving remainder)   (D)

  s_ψ = Σ_{τ∈𝒦} (w^post(τ) − g(τ))∇_ψlog ĝ(τ) + (W^post_rem − G_rem)·E_{g|rem}[∇_ψlog ĝ]   (exact scores on the kept set 𝒦)   (L★)

**The count** (§8): **2 write rules, 2 kinds of state.** Named exceptions added: none. Three entries join CM1's group A1: the remainder's covariance defect, the truncation of compiled fields, and their staleness between refreshes. CM3's κ (need in imagination) is withdrawn for CM2's weighted proposal.

---

## 0.1 Objection ledger (every objection raised against CM3)

| Critic, item | Objection | Handling | Where |
|---|---|---|---|
| **CCM1 S1** | Prop. T's finite-N error is absolute while the estimated quantities shrink like ∏(1 + λ)^{−1/2}; feeding (L) from it loses the exact zero without evidence | **Repaired, as the critic proposed, and widened.** (L★) is written from exact beam scores plus a remainder; zero without evidence is exact for every beam and every selection rule (Prop. L★(a)–(b)); the error under weak evidence is an exact covariance (L★(c), check C1). The transfer form is the proposal only, and the N it needs is stated as a function of d_eff, untilted (e^{d_eff}) and tilted (e^{Δ²}, Prop. T★; check C2) | §2 |
| **CCM1 S2** | P1's universality treats e-weights as a function of the query mean; in the join they are history-dependent | **Repaired by the critic's option (a), made exact.** Prop. P′: the hop's mean map is linear in the lifted CG coordinates; it is a map on histories through the filter; universality in the present stalk holds only under rSLDS-type recurrence of the index's transition block (Linderman et al. eq. (4), read in the text), which is a regressor of an existing block priced by the commit. Option (b) (gate by the CG conditional at the query) is recorded and not taken | §3 |
| **CCM2 S1** | (L) is presented as new | **Credited:** Fisher's identity (Louis 1982; EM gradient, Lange 1995), latent alignment by marginal likelihood (Deng et al. 2018), Boltzmann's positive-minus-negative phase. What is claimed here is narrower: the finite-beam form (L★) whose zero is partition-invariant, and the bridge form for compiled hops (Prop. D(c)) | §2.4 |
| **CCM2 S2** | (P) is rSLDS-type; "the MLP analogue" over-claims | **Credited and narrowed:** Linderman et al. 2017 and Sontag 1981; the phrase is withdrawn | §3.3 |
| **CCM3 S1** (= CCM1 m1, CCM2 m4) | The placed need term γκ∇Q∇Qᵀ is location-dependent and unweighted, and κ is a need-written block an uncorrected valuation reads | **Withdrawn.** Need in imagination is CM2's (Gγ) with exact weights (IS) only, extended to the two-source queries and to compiled hops with the weights still exact (Prop. N) | §5 |
| CCM1 m2, CCM2 m3 | Merges of stored positions were called rule-2 merges | Rule 1's allocation (Lloyd steps, CM1 §2.4). Successor kernels and compiled fields of merged positions are mass-weighted mixtures; fields pointing to a released entry are redirected to its lump | §4.2 |
| CCM1 m3 | (Cap) assumes keys independent of the query | Stated for hop 1 and, for later hops, conditionally on the keying entry, with its own successors within offset K excluded from the wrong set; per level for compiled fields | §6 |
| CCM1 m4 | The uniform index bound ignores width damping | The bound covers the width range too; its constant gains a covering factor of the width family | §6 |
| CCM1 m5 | Prop. C(c) cites Minka's exactness for switching sites | Restated: for CG sites EP's fixed point is approximate and may depend on the schedule; that defect is in A1 | §6 |
| CCM2 m1 | (T) is classical | Kept as placement. The tilt (T★) is Esscher–Daniels tilting, also classical; its use here is a proposal | §2.3 |
| CCM2 m2 | (C) needs prioritized sweeping and Mattar–Daw | Credited. (C)'s priority now also schedules the refresh of compiled fields | §4.2 |
| CCM3 m1 | Erasure reaches recall, not relation statistics | Kept as a fact. It is widened here: compiled fields carry path provenance (§9) | §9 |
| CCM3 m2 | Nonlinearity only where regimes split (a breadth limit) | Kept as a breadth limit. With recurrence (P′(c)) a split comes with a hyperplane boundary in stalk space, which is what a bend in a relation needs, and the commit's evidence for a split includes the read's predictive | §3.3, §10 |

---

## 1. Objects (nothing new as state)

Everything is CM3's (§1), inside CM1's kinds. The items this design uses or adds:

| Item | What it is | Kind it lives in | Written by |
|---|---|---|---|
| Kept beam 𝒦_t and remainder | the projection's choice of exactly scored tuples, with one moment-matched lumped component | neither (inside rule 1's projection) | rule 1 |
| Query sources 𝒮_j ⊆ {0, j−1} with blocks A⁽⁰⁾_{r,e}, δ⁽⁰⁾_{r,e}, Σ⁽⁰⁾_{r,e} | the present's expert in hop j's gate | blocks of q (point of 𝒬⁺) | rule 1 (sites in A1) |
| Compiled field J_ω(· \| ι) | a sparse mixture over entries (top-m plus a moment-conserving lump), the endpoint law of word ω from entry ι | a field of a store entry, the same type as the successor kernel of a merged position (CM3 §1.2) | rule 1 under the replay handler |
| Word set Ω_h | which words have fields; ω is a finite string of relations (r₁, …, r_n), with powers written r^{2^l} | not stored separately: the set of fields present in 𝒮 | rule 1's allocation decides which survive |
| Recurrence regressor of the index transition | p(e_{t+1} \| e_t, x_t) = π_SB(R_{e_t}x_t + r_{e_t}) | a regressor of the existing index-transition block | its presence is a commit (an edit of what a block reads); its values are rule 1 |

**Why a compiled field is not a new kind.** The store already holds, per entry: a key belief, a value, a configuration marginal and a successor law. The successor law is a point mass for unmerged positions and a mixture over entries for merged ones (CM3 §1.2). A compiled field is a successor law for a relation word instead of for the time step. It is the same mathematical type, a probability vector over entries with a lump. It is written by the same rule (the tick under the replay handler, which already writes keys and values) and released by the same allocation at the same price. What the convention counts as a kind is "a distinct representation that persists across ticks". A store entry with one more field of an existing type is not one, in the same sense in which CM3's e-marginal and successor kernel were not.

---

## 2. Learning statistics from exact scores: (L★)

### 2.1 The site

Let 𝒯 be the tuple space of one head's read at this tick, g(τ) its normalised prior (gates, depth and relation laws, stickiness), and L(τ) = 𝒩(v; μ_τ, S + B_τ) the observation's likelihood under τ, where v is the innovation before recall. CM3's (L) is Fisher's identity, s_ψ = Σ_τ(w^post(τ) − g(τ))∇_ψlog ĝ(τ), and needs w^post over all of 𝒯.

The projection keeps a set 𝒦 ⊂ 𝒯 scored exactly and lumps the rest into one remainder ℛ = 𝒯 ∖ 𝒦, with prior mass G_rem = Σ_{τ∈ℛ}g(τ) and feature mean f̄_rem = E_{g|ℛ}[∇log ĝ] (CM3 §3.3 already conserves the remainder's first key moment, so f̄_rem is exact for every block whose ∇log ĝ is affine in the key). Define

  L̄_rem = E_{g|ℛ}[L(τ)],  p̂ = Σ_{τ∈𝒦}g(τ)L(τ) + G_rem·L̄_rem,  w^post(τ) = g(τ)L(τ)/p̂ (τ ∈ 𝒦),  W^post_rem = G_rem L̄_rem/p̂,

and write the site (L★) of §0.

**How L̄_rem is computed.** The remainder is lumped by moment matching into one Gaussian component with mean μ̄ and covariance B̄ + Cov_{g|ℛ}(μ). The lumped likelihood 𝒩(v; μ̄, S + B̄ + Cov(μ)) is the one the tick already computes for the remainder. It equals L̄_rem exactly when every τ ∈ ℛ induces the same observation law, and otherwise differs by the lumping remainder that CM1's A1 already books. So no new computation is needed, and the identity below holds with the lumped likelihood in place of L̄_rem whenever the lumped tuples are observationally identical.

### 2.2 Prop. L★

**(a) Zero without evidence, at every size.** If the observation's law does not depend on τ (every tuple induces the same 𝒩(μ, S + B) in observed directions), the site (L★) is exactly zero, for every kept set 𝒦, including one chosen by looking at o.

**(b) The site is the exact Fisher score of a coarsened model:** the model in which the remainder's tuples share one likelihood, their prior-weighted average. So (L★) is a gradient of a marginal likelihood, not a heuristic. It inherits L2's concavity in vec A at frozen metric, because the coarsening does not touch the gate's logits.

**(c) The error is an exact covariance.** For any 𝒦,

  s_ψ(full) − s_ψ(L★) = G_rem·Cov_{g|ℛ}( L(τ)/p, ∇_ψlog ĝ(τ) ) + O(|p̂ − p|/p),

where p is the full marginal likelihood. The defect is the covariance, inside the remainder, between how well a tuple explains o and how its feature points. It vanishes when the remainder is small in prior mass, or uniform in likelihood, or uniform in feature.

*Derivation.* (a) If L ≡ c on 𝒯, then L̄_rem = c and p̂ = c, so w^post = g on 𝒦 and W^post_rem = G_rem. Every term vanishes. Nothing in this used how 𝒦 was chosen. (b) Replace L on ℛ by L̄_rem. The marginal likelihood is p̂, and Fisher's identity applied to it, grouping ℛ's terms, gives (L★): the posterior within ℛ is then proportional to the prior, so ℛ's contribution is (W^post_rem − G_rem)f̄_rem. (c) The full site's ℛ part minus (L★)'s ℛ part is Σ_{ℛ}g(L/p)(f − f̄_rem), which is G_rem·Cov_{g|ℛ}(L/p, f) at p̂ = p. ∎

*Check C1:* with flat L, three different kept sets (3, 2 and 10 of 12 entries) give a site of (0, 0) to machine precision. With weak evidence (log L ~ 𝒩(0, 0.3²)), the exact-minus-beam difference (0.0364, 0.0028) equals the predicted covariance term (0.0364, 0.0028).

**Why this repairs CCM1 S1 fully.** CCM1's point was that CM3 fed (L) with statistics whose error was absolute while their scale was exponentially small. Under (L★), every number that enters the site is an exact Gaussian likelihood of a kept tuple or of the remainder's lump. The transfer form chooses 𝒦 and does nothing else, and (a) says that any choice keeps the exact zero. What a bad proposal costs is (c): a larger remainder covariance, booked in A1 as part of the lumping remainder, never a drift without evidence.

**Dirichlet blocks.** These are ϖ, λ, k_r and ρ_j. CM3's L3 (ADF leaves a Dirichlet unchanged under a flat likelihood) is computed from the same w^post, and the remainder enters it as one component with mass W^post_rem whose count vector is the prior-weighted mean of its tuples' counts. Under a flat likelihood its posterior mass equals its prior mass, so L3's conclusion carries over at every beam size.

### 2.3 The proposal, and the N it needs: Prop. T★

CM3's Prop. T draws φ ~ 𝒩(0, S⁻¹) and estimates every tuple's likelihood up to the common factor |S|^{1/2}. For the right tuple, the estimated quantity is about exp(−½wᵀ(S + B)⁻¹w), with w the residual noise. Its exponent is ≈ d_eff/2, while each summand has modulus ≤ 1.

**Untilted N.** The relative standard error of a tuple's likelihood is ≈ √((e^{wᵀPw} − 1)/N), with wᵀPw ≈ d_eff for the true tuple. So **N ≳ e^{d_eff}/ε²** for relative accuracy ε. This is CCM1's point, made quantitative.

**The tilt.** Fix a reference tuple τ₀: the previous tick's sticky slots, or the prior's top tuple. Let μ₀ and B₀ be its observation mean and width contribution, with B₀ ⪯ B_τ on the scored set, and let P = (S + B₀)⁻¹ and v̂ = v − μ₀. Draw ψ ~ 𝒩(0, P) and use the complex frequency φ = ψ + iPv̂. Completing the square,

  𝒩(φ; 0, P)·e^{iφᵀv̂} = 𝒩(ψ; 0, P)·e^{−½v̂ᵀPv̂}·(phase and width terms that vanish at τ₀),

so for tuple τ, with μ′ = μ_τ − μ₀ and B′ = B_τ − B₀ ⪰ 0, the summand is

  X_τ(ψ) = e^{−½v̂ᵀPv̂}·e^{v̂ᵀPμ′}·e^{−iψᵀμ′}·e^{−½(ψ + iPv̂)ᵀB′(ψ + iPv̂)}.   (T★)

**Prop. T★.**
- (a) E_ψ X_τ = |S + B₀|^{1/2}|S + B_τ|^{−1/2}·𝒩-kernel of v under τ, the same quantity as Prop. T (the contour shift does not change a Gaussian integral).
- (b) At τ₀, X_{τ₀} is constant in ψ: zero variance.
- (c) With B′ = 0, the relative variance of X_τ is exactly e^{μ′ᵀPμ′} − 1. So N ≳ e^{Δ²}/ε² with Δ² = μ′ᵀPμ′, the tuple's Mahalanobis distance from the reference. The dimension enters only through Δ.
- (d) With B′ ≠ 0, the modulus of a summand is at most e^{−½v̂ᵀPv̂ + v̂ᵀPμ′ + ½v̂ᵀPB′Pv̂}. Width mismatch adds a factor e^{v̂ᵀPB′Pv̂} to the relative variance.
- (e) The per-hop factorisation holds for complex φ, so the forward–backward recursion of Prop. T runs unchanged, with complex transfer matrices.

*Derivation.* (a) Cauchy's theorem: the Gaussian integrand is entire, and the shifted contour integral equals the real one. (b)–(c) Substitute φ = ψ + iPv̂ in e^{iφᵀ(v̂ − μ′) − ½φᵀB′φ}𝒩(φ; 0, P) and collect terms. For B′ = 0, |X|² is constant and |EX|² = e^{−μ′ᵀPμ′}·|X|². (d) |e^{−½(ψ+ia)ᵀB′(ψ+ia)}| = e^{−½ψᵀB′ψ + ½aᵀB′a}. (e) The likelihood's per-hop factors are exponentials of linear and quadratic forms in φ, so they multiply for complex φ too. ∎

*Check C2* (one hop's ratio L(τ₁)/L(τ₀), μ′ of norm 0.5, N = 2000 draws, 20 repetitions): the untilted relative standard deviation is 0.11, 0.27 and 0.47 at d = 2, 8 and 32, with visible bias at d = 32 (0.97 against a true 0.79). The tilted one is 0.011, 0.013 and 0.058. The residual growth at d = 32 is (d)'s width-mismatch factor (B₀ = 0 in the check).

**What it is, plainly.** It is exponential tilting (Esscher; Daniels's saddle point) of the characteristic-function decoupling, centred on a guess of the answer. It turns the proposal from "estimate everything to absolute error" into "estimate each tuple relative to a good one". Several modes are served by one tilted pass per kept mode. It is classical as a device. Its use here is to make the beam's proposal workable at the dimensions the read lives in, and nothing in the denotation depends on it.

### 2.4 What is new in (L★) and what is not (CCM2 S1)

- **Not new:** Fisher's identity (Louis 1982), the EM gradient (Lange 1995), latent attention trained by marginal likelihood (Deng et al. 2018), positive-minus-negative phase (Ackley, Hinton and Sejnowski 1985), the conditional-logit form, and ADF for Dirichlets (Minka).
- **Claimed here:** the finite-beam statement L★(a), whose zero does not depend on how the beam was chosen, with its defect as an exact covariance (c); and the bridge form for compiled hops (§4.2).

Together these make "the read does not move without evidence" a property of the computation the join actually runs, not of an idealisation.

---

## 3. The map between hops, on beliefs: Prop. P′ (CCM1 S2, CCM2 S2)

### 3.1 The statement

A keying belief is conditional-Gaussian, b = {(w_e, m_e, R_e)}_{e∈E}. For the live hop it is her filtered belief. For a stored hop it is the smoothed belief stored in the key, with its own per-configuration means: CM3 kept a collapsed mean, and I keep the per-e means the smoother already computes. Relation r maps it to the query mixture Σ_e w_e 𝒩(A_{r,e}m_e + δ_{r,e}, A_{r,e}R_eA_{r,e}ᵀ + Σ_{r,e}), and the mean of that mixture is

  F_r(b) = Σ_e w_e(A_{r,e}m_e + δ_{r,e}).

**Prop. P′.**
- **(a) Linear in the lift.** With z_e(b) = w_e·[1; m_e] ∈ ℝ^{1+d}, F_r(b) = Σ_e[δ_{r,e}  A_{r,e}]z_e(b): a linear map of the lifted belief z(b) ∈ ℝ^{|E|(1+d)}. All of the hop's nonlinearity is in the lift, and the lift is computed by the filter (live) or the smoother (stored), not by the read.
- **(b) A map on histories.** For the live hop, w_e = p(e_t | o_{1:t}) and m_e = E[x_t | e_t, o_{1:t}], so F_r is a function of her history, not of x_t. No universality in the present stalk is claimed or needed, and the read can respond to how she came to be where she is (CCM1's "at least as expressive").
- **(c) Universal in the stalk under recurrence.** Suppose the index's transition block reads the stalk, p(e_{t+1} | e_t, x_t) = π_SB(R_{e_t}x_t + r_{e_t}) (Linderman et al., eq. (4)). In its recurrence-only case (ν = Rx_t + r) with the stalk concentrated, w_e at the next tick tends to π_SB(Rx + r)_e. That is a soft partition of stalk space by hyperplanes, and F_r becomes a soft piecewise-affine map on that partition. As |E| grows, and as the stick-breaking gains grow, these maps approximate any continuous map on a compact set (continuous piecewise-affine maps on hyperplane arrangements are dense: Breiman's hinging hyperplanes, prior reading).
- **(d) Stored hops are present-free.** For hop j ≥ 2 (with no present source, §4.1), the keying belief is a stored entry's, so the hop's kernel over entries, T_r(ι′ | ι), is a fixed function of the store and the blocks. §4.2 is built on this.

*Derivation.* (a) Expand F_r. (b) is the definition of the filter's CG belief. (c) In the rSLDS(ro) case the transition does not depend on e_t, so the one-step-ahead configuration posterior given a concentrated x is the stick-breaking probability vector. Density follows from the hinging-hyperplane result applied to the limit of hard gates, together with the uniform convergence of soft to hard gates off a neighbourhood of the hyperplanes of vanishing measure. (d) The stored key, its configuration marginal and its successor are store entries, and the gate depends only on them and the blocks. ∎

### 3.2 Where the recurrence comes from, at no new state

Whether the index's transition block reads the stalk is a question of *which regressors an existing block reads*. CM1 §1.1 conditions blocks on "the index parts their regressors read", and CL6's structural edits include adding a regressor. So the recurrence is a **commit**: a structural edit priced in nats by rule 2 against everything it predicts, the read's own predictive included.
- Its values (R_e, r_e) are written by rule 1. The site is non-conjugate (Linderman et al. needed Pólya-gamma augmentation), so it is a Gauss–Newton site in A1. Pólya-gamma augmentation is the exact conditionally conjugate alternative, also inside rule 1.
- No index root, no partition and no kind of state is added. The partition is still the laws' own.
- CCM1's option (b), gating the pieces by the CG conditional p(e | x) at the query, would make P1 hold as first stated, at the cost of discarding history in the gate. It is recorded and not taken. (a)'s lift already contains it as the case where the history is uninformative about e beyond x.

### 3.3 The narrowed claim

- **Withdrawn:** "(P) is the analogue of the MLP between attention layers."
- **Stated instead:** the map between hops is a *regime-gated affine map of rSLDS type* (Linderman et al. 2017; Sontag 1981's piecewise-affine hybrids), linear in the lifted CG belief, whose partition is shared with her laws.
  - Its capacity is |E|, set by commits for the whole model, not by a width chosen for the read.
  - Per parameter it is far below an MLP, and far more economical with data.
  - Under recurrence, the partition's boundaries are hyperplanes in stalk space, learned where the whole model's predictive pays for them.
- **The breadth limit (CCM3 m2) stands:** a bend that no regime boundary carries needs a commit for the whole model. The commit's evidence includes the read's predictive (class rec), so the limit is a statement about data, not a defect of structure.

---

## 4. Composition beyond one recurrent reader

CM3's chain is a recurrent reader: one query per head per tick, keys replaced at every hop, and depth equal to the number of compositions. The transformer's composition rests on three things the chain lacks:
- queries that accumulate over layers (the residual stream);
- every position computing in parallel and writing its result for the next layer, which is what makes pointer doubling possible;
- several heads per layer.

The join already has the third (heads). This section gives it the first two at no new rule or kind, and states exactly where the second stops.

### 4.1 Query accumulation as conjunction: Prop. Q

Let hop j's gate read a source set 𝒮_j ⊆ {0, j−1}: the present belief b⁰ and the last result b^{j−1}. Each source i has its own piece-conditioned expert (A⁽ⁱ⁾_{r,e}, δ⁽ⁱ⁾_{r,e}, Σ⁽ⁱ⁾_{r,e}) with query mean μ_i and query covariance C_i = Σ⁽ⁱ⁾ + A⁽ⁱ⁾R_iA⁽ⁱ⁾ᵀ + R̄. The gate is the product of experts on the key:

  g_j(ι) ∝ π_ι·∏_{i∈𝒮_j}𝒩(k_ι; μ_i, C_i) ∝ π_ι·𝒩(k_ι; μ_f, C_f),  C_f⁻¹ = Σ_iC_i⁻¹,  μ_f = C_fΣ_iC_i⁻¹μ_i.   (Q)

**Prop. Q.**
- **(a) Closed.** (Q) is a Gaussian-kernel gate with the fused query (μ_f, C_f). The factor 𝒩(μ₀; μ_{j−1}, C₀ + C_{j−1}) does not depend on ι and cancels in the normaliser. Every result of CM3 and of §2 applies with the fused query. *Check C3:* the product gate equals the fused gate to 10⁻¹⁶.
- **(b) Concave learning.** At frozen widths, log ĝ_j(ι) = k_ιᵀ(Σ_iC_i⁻¹μ_i) − ½k_ιᵀC_f⁻¹k_ι + log π_ι is linear in the stacked query means. So L2 holds for the stacked maps vec[A⁽⁰⁾ A⁽ʲ⁻¹⁾]: a conditional logit, concave, with Fisher information (stacked m̃ outer product) ⊗ C⁻¹Cov_g(k)C⁻¹ per source. Its site is (L★).
- **(c) Conjunction.** An entry whose key matches one source and not the other is suppressed by the other's kernel. So the gate computes an AND of two content matches, with tolerances learned per source. A single-source chain's hop j is conditionally independent of b⁰ given ι^{j−1}. Under (Q) it is not, so hop j's law can be any non-separable function of (b⁰, ι^{j−1}) that a product of two Gaussian kernels over the store can express.
- **(d) Off by default.** The prior on Σ⁽⁰⁾_{r,e} is inverse-Wishart with scale far above the key spread, so C₀⁻¹ ≈ 0 and (Q) is CM3's hop. The present's expert closes only when (L★) finds that the observation prefers conjoined reads, so the accumulation is learned, not set.
- **(e) Against MemN2N.** MemN2N's u^{k+1} = Hu^k + o^k accumulates by addition. Under (Q) the fused mean is a precision-weighted sum of the two sources' images, so additive accumulation is the special case of equal, fixed widths. (Q) adds learned per-source widths and keeps beliefs as queries.

**Why two sources and not all of them (structural choice, argued).** The present reaches every hop through source 0, and each earlier result reaches the next hop through the chain. Admitting every b^i, i < j, would multiply blocks by H_max and add no reach that the chain plus the present lacks. With one person's data the extra blocks would stay at their prior. A later design that finds evidence for more sources adds blocks, not state.

**What (Q) costs composition.** A hop with a present source depends on the present, so it cannot be compiled (§4.2). The trade is explicit: conjunction with the present is live, and long present-free segments are compiled.

### 4.2 Parallel over positions: compilation by replay, and pointer doubling (Prop. D)

**The observation that makes it possible.** By P′(d), a hop with source set {j−1} keyed by a stored belief has a kernel T_r(ι′ | ι) over entries that does not depend on the present. A word ω = (r₁, …, r_n) of such hops therefore has a fixed endpoint law

  J_ω(· | ι) = (T_{r_n} ∘ ⋯ ∘ T_{r₁})(· | ι),

a function of the store and the blocks only. This is the position-wise computation a transformer layer performs at every token. Here the "positions" are the stored entries, and the computation is the read applied with each stored entry's own belief as the query.

**Who computes it.** Replay is rule 1 under the replay handler: the tick on stored data, which already re-smooths windows and writes keys and values (CM1 §6). Applied with a stored entry's belief as b⁰ and present-free hops, the same tick computes T_r(· | ι) for every ι: the read in parallel over positions. Its output for a word is written into entry ι as the field J_ω(· | ι), as the top-m entries with a moment-conserving lump for the rest. This is the convention CM3 §3.3 uses for every pruned mass, so the field's first key moment is exact.

**Doubling.** By Chapman–Kolmogorov, J_{ω∘ω}(· | ι) = Σ_c J_ω(c | ι)J_ω(· | c). So J for r^{2^l} is computed from J for r^{2^{l−1}} by one sparse product per entry, O(m²) per entry and level. *Check C4:* T⁴ by squaring equals sequential T⁴ to machine precision.

**Prop. D.**
- **(a) Live depth.** If the store holds fields for r^{2^l}, l ≤ L, and the first hop is live (keyed by b⁰), then a k-fold composition of r, for k ≤ 2^{L+1}, is reached in at most 1 + popcount(k − 1) ≤ ⌊log₂k⌋ + 2 live hops: one live hop for find¹ and one compiled hop per binary digit of k − 1. This matches Sanford et al.'s ⌊log₂k⌋ + 2 layers. The count of 2 there (a previous-token layer and an induction layer) is 1 here, because adjacency is structural (CM3 §7.1), and the doubling layers are the binary digits.
- **(b) Error.** Let τ_l be the mass truncated into the lump at level l, measured in total variation (TV) against the exact kernel. Stochastic kernels are TV contractions, so the level-l error satisfies ε_l ≤ 2ε_{l−1} + τ_l, hence ε_L ≤ Σ_l2^{L−l}τ_l. A k-fold composition built from digits has error at most the sum of its digits' errors. That is of the same order, k·τ, as k sequential truncated hops: **doubling buys depth, not accuracy.**
- **(c) Credit through a compiled hop.** The site of a relation block ψ through a compiled hop from ι to endpoint b is Fisher's identity on the path:

  ∇_ψlog J_ω(b | ι) = E_{bridge(ι→b)}[Σ_{edges}∇_ψlog T(ι^{i−1} → ι^i)].

  So (L★) for a compiled hop is Σ_b(w^post(b) − J_ω(b | ι))·E_{bridge}[Σ∇log T], over the kept endpoints and the lump. It is zero without evidence exactly as in L★(a). The bridge's expected edge counts come from forward–backward along the word, or equivalently by bisection at midpoints, w(c | ι, b) ∝ J_{ω}(c | ι)J_{ω}(b | c). *Check C4:* the two agree to 10⁻¹⁶ on a 4-step bridge, and the counts sum to 4. This runs in replay, where depth costs no latency.
- **(d) Staleness.** A field is computed at the blocks' values at its last refresh. If the per-hop kernel has moved by at most η in TV since then, the field's error is at most n·η for a word of length n (TV contraction). The live tick scores tuples that use a field with that field's stored law. The difference from the fresh law is booked in A1, beside EP replay's "means held", which is the same kind of defect for keys and values.
- **(e) Mixing bounds useful depth.** TV between rows of T^k is at most δ(T)^k, with δ Dobrushin's coefficient. A composition longer than about log(1/ε)/log(1/δ(T)) carries no information about where it started. Sharp relations (small Σ_r, small residual ‖e_r‖, which (Cap) already prices in nats) keep δ near 1 on the subgraph they use. *Check C5:* for a random soft kernel, the maximum TV between rows falls 0.91, 0.45, 0.058, 0.0013 at k = 1, 2, 4, 8.

*Derivation.* (a) Write k − 1 in binary, then one live hop and one compiled hop per set bit. Relations compose associatively, and stickiness acts on the compiled slot like any slot (it follows the endpoint's successor). (b) ‖PQ − P̂Q̂‖_TV ≤ ‖P − P̂‖ + ‖Q − Q̂‖ for stochastic kernels, plus the truncation at the product. (c) Fisher's identity for the latent path given its endpoints; the bisection identity is the Markov property at the midpoint. (d) Telescoping with TV contraction. (e) Dobrushin. ∎

**Which words are compiled, and their price.** A field is a store atom.
- Its value is CM1's V(x): the recall-predictive KL of the store with and without it. That KL is positive exactly when the live read uses the field to reach compositions it could not reach within H_max otherwise.
- It is kept iff V(x) > μ_𝒮·r(x), with r(x) its code length (m entries plus the lump). No new price, no new lever.
- **Which words are offered for compilation** is CM3 (C)'s priority, the posterior recall mass a stretch received, now read per word: the words whose chains carried posterior mass since the last refresh are compiled or refreshed first. Squaring is offered for a word whose field is held. This is prioritized sweeping (Moore and Atkeson 1993) and prioritized replay (Mattar and Daw 2018), applied to compositions. It is chunking in the sense of Laird, Rosenbloom and Newell (1986) and of options (Sutton, Precup and Singh 1999), but with no reward and no subgoal: a word is compiled only because its composition predicted.
- **Merges and releases** (CCM1 m2, X4). When rule 1's allocation merges stored positions (a Lloyd step), their fields merge as mass-weighted mixtures, as their successor kernels do. When an entry is released, every field's mass on it moves to the entry's lump or merge target. Moment conservation holds throughout. No rule 2 is involved.

**Relation to the successor representation.** A discounted sum of compiled powers, Σ_kγ^kT_r^k, is the successor representation of T_r (Dayan 1993), and fields at powers 2^l are a multiscale successor representation (Momennejad and Howard 2018), here over stored moments rather than states, per learned relation, and per word. The design does not store the sum, because the depth law λ already weights depths. It notes that the read's compiled fields are the object that literature proposes for the hippocampus's predictive map (Stachenfeld et al. 2017), and that here they are written by replay and released by the store's one allocation.

### 4.3 Parallel reads

- **Heads.** Several heads read in the same tick, and their values add in the predict. CM3's Prop. T (and T★) handles them as extra factors of the additive likelihood: independent priors across heads, a chain within a head. So one tilted pass gives every head's hop posteriors jointly, and (L★) applies per head with the joint w^post. Heads are the existing per-head blocks; nothing is added.
- **Hypotheses.** The beam carries several tuples in parallel, which is the projection's existing choice.
- **What stays one per tick:** one *live* query chain per head. Parallelism over positions happens in replay (§4.2), not in the live tick.

### 4.4 What stays sequential (the honest limit)

A transformer doubles pointers *within the forward pass*, over whatever sequence is in context. Here doubling is **consolidated, not in context**: a field exists only for stored content that replay has processed since it was written, and only for words recall has used.
- Over content written since its last replay, composition is sequential: CM3's chain, one hop per composition, up to H_max per tick, with slots that carry across ticks so that a chain can lengthen over time.
- Over consolidated content, a k-fold composition costs at most ⌊log₂k⌋ + 2 live hops.

**A derived property, not a part (illustration only).** If the operation runs as written, long compositions should be fast over well-replayed stretches and slow over recent ones, and the difference should vanish after replay. That is a prediction of the equations, of the complementary-learning-systems kind. It names no situation.

---

## 5. Need in imagination: CM2's proposal, extended (CCM3 S1, CCM1 m1, CCM2 m4)

**Withdrawn:** CM3 §9's κ term (γκ∇Q∇Qᵀ in a relation's inverse metric, unweighted).

**Adopted:** CM2's (Gγ) with exact weights (IS) as the only form of need in what comes to mind. Its block D_{r,k} is now conditioned on the piece e (D_{r,e,k}), of class rec-imag, learned by CM2's (LD) under the rollout handler.

**Prop. N (the weights stay exact under this design's composition).**
- (a) Under (Q), the shift Σ_kγ_{t,k}D_{r,e,k} is added to the fused query mean μ_f. The proposal gate g̃_j is normalised exactly by the same index, so the per-hop ratio g_j/g̃_j is exact.
- (b) A compiled hop is drawn from its stored need-free field J_ω in both the proposal and the target, so its ratio is 1. Need tilts only live hops.
- (c) Hence L(T) = ∏_{live hops}g_j/g̃_j is exact, E_{P̃}[L·f] = E_P[f] for every valuation f, and every valuation is need-neutral in expectation (CM2 P5).
- (d) At γ ≡ 0 the proposal is the target and L ≡ 1 (IS-9).
- (e) The proposal reads CM2's location-free (W°) wherever it sharpens rather than shifts. If a later design wants a sharpening parametrisation, it is γκW^k added to the fused precision, used only as a proposal under these weights: one family of motivational salience, as CCM3 §8.2 asks.

*Derivation.* (a)–(b) Both laws are normalised, and the compiled hop's law is identical under P and P̃. (c) Importance sampling with an exact ratio. (d) γ is a factor of every need term. ∎

Compiled fields are written by replay under the need-free gate, so need never enters a field. The live read, (L★), (Q) and (D) are need-free.

---

## 6. Minor repairs

- **(Cap), conditional (CCM1 m3).** For hop 1, CM3's statement stands. For hop j ≥ 2, condition on the keying entry ι^{j−1}, and remove from the wrong set its own successors within offset K, whose keys are not independent of its belief. The independence premise is then over the rest, and the bound holds conditionally with |ℰ| replaced by |ℰ| − K − 1. For a compiled field, (Cap) applies per level to the sparse product's top-m choice, with the truncated mass τ_l of Prop. D(b) as the failure budget.
- **The uniform index bound, with widths (CCM1 m4).** The code of a belief is c(𝒩(m, R))_n = e^{iφ_nᵀm − ½φ_nᵀRφ_n}. Its kernel is shift-invariant in m and Lipschitz in R, with constant at most ½(E‖φ‖⁴)^{1/2} on 0 ⪯ R ⪯ R_max. Rahimi–Recht's covering argument then runs over 𝒱 × ℛ. The prefactor 2⁸(σ_φdiam𝒱/t)² gains a factor (c·σ_φ²‖R_max‖/t)^{d_R}, with d_R the dimension of the width family (low rank plus diagonal). The exponent is unchanged, so N grows only logarithmically in the width range.
- **Prop. C(c) (CCM1 m5).** For conditional-Gaussian sites, EP's fixed point is approximate and may depend on the refinement schedule. That defect is in A1. C(a)–(b) (each stretch counted once) are unaffected, because EP replaces sites whatever the sites are.
- **Names (CCM1 X8).** Exception numbers follow CM1's groups (A1, A2, B1–B3, C1–C2, D1). CM3's "exception 2" is A1, and its "exception 13" is B1.

---

## 7. Against existing operations, in the original

### 7.1 Transformer composition (Sanford, Hsu and Telgarsky 2024b; Olsson et al. 2022)

| | Transformer (Thm 4.2, App. D.1) | CM3's chain | This design |
|---|---|---|---|
| find¹ (induction) | 2 layers: previous-token head, then the induction head (after Bietti et al.) | 1 hop (structural adjacency) | 1 hop |
| hop_k depth | ⌊log₂k⌋ + 2 | k | ≤ ⌊log₂k⌋ + 2 live hops over consolidated content; k over fresh content |
| How depth log k is reached | each position holds find^{2^{ℓ−2}}(i) and looks up its target's pointer: doubling in the forward pass | absent | replay writes J_{r^{2^l}} at every stored entry by squaring: doubling consolidated, once per store version |
| Work | O(n²) per layer per forward pass | O(k·\|ℰ\|) per tick | O(\|ℰ\|m²L) per relation in replay, amortised; O(log k·m) live |
| Accumulated query | residual stream | none | two sources (present, last result) as a product of experts: conjunction (Q) |
| Nonlinearity between steps | MLP of free width | regime-gated affine | regime-gated affine on the lifted CG belief; universal in the stalk under rSLDS recurrence (P′) |
| Matching | exact or "fuzzy" (Olsson's hypothesis) | fuzzy by construction, beliefs with widths | same |
| Credit | backpropagation | exact pairwise posteriors | exact beam scores (L★); bridges for compiled hops (D(c)) |
| Learns without evidence? | yes (gradients move embeddings where the loss is flat in attention) | no in the code limit | **no, at every beam size** (L★(a)) |
| In-context doubling | yes | no | **no**: fresh content composes sequentially (§4.4) |

**The RNN bound.** Corollary 5.2 says a depth-L, width-m multi-layer RNN computing hop_k needs L ≥ k or m = Ω(N/k⁶). The live reader with its itemised store is not a bounded-width RNN: its "width" is the store, O(N) entries. CM3 placed the chain on the L ≥ k branch, which remains its regime over fresh content. Over consolidated content, compiled fields are exactly the Ω(N)-sized precomputation that lets a reader of small live depth compute hop_k. The bound is respected, not evaded: the width is paid in the store, and the store is priced by μ_𝒮.

**Pointer jumping.** Doubling is Wyllie's (1979) pointer jumping. On soft kernels it is the squaring of a stochastic matrix. What the design adds is where it runs (the store's replay, the same rule as the tick), what decides which pointers exist (predictive value at the store's one price), and how its credit returns to the relation blocks (bridges, with zero without evidence).

### 7.2 Recurrent switching linear dynamical systems (Linderman et al. 2017)

- rSLDS makes z_{t+1} depend on x_t through ν = R_{z_t}x_t + r_{z_t} under a stick-breaking link, so the latent space "is iteratively partitioned with linear hyperplanes". Inference is by Pólya-gamma augmentation.
- **Here, that recurrence is the condition under which P′(c)'s universality holds.** It is entered as a regressor of the existing index-transition block, priced by the commit.
- What differs:
  - the partition is shared between the laws and the read's relations (rSLDS has one set of dynamics; here the same cells also gate a content-addressed read of a store);
  - the hop is linear in the lifted CG belief, so a hop can respond to the history-carried configuration posterior and not only to x;
  - learning is by (L★) rather than by Gibbs.
- **What rSLDS has that this read lacks:** a full posterior over the partition's parameters by sampling. Here they are point-plus-curvature sites (A1).

### 7.3 Memory networks, successor representations, SSMs, Hopfield, NTM/DNC, predictive coding

- **MemN2N** (Sukhbaatar et al. 2015): additive query accumulation is (Q)'s equal-width case. MemN2N has no compiled multi-hop pointers, and its per-slot temporal vectors are learned offsets where this read has structural successors with learned lags.
- **TPR-RNN, nested roles:** still absent. A compiled field is a pointer law, not a role binding.
- **Successor representation:** fields at powers 2^l form a multiscale SR (§4.2), per relation word, over stored moments. They are written by replay at a price, not learned by temporal-difference updates.
- **SSMs (S4, Mamba):** Corollary 5.2 places them with RNNs, so they need depth k or large width for hop_k, and they return no stored moment. This read returns stored beliefs and pays width in a priced store.
- **Linear attention, fast weights, delta rule:** linear hops compose to one linear map, so depth adds nothing. Here the cleanup at each hop, and the lift (P′(a)), make composition non-trivial, and compiled fields are compositions of *cleaned-up* kernels.
- **Modern Hopfield:** one hop is one retrieval. (Cap) has the same exponential-in-dimension form. Compiled fields are multi-step retrievals stored as fixed points of nothing: they are pointer laws.
- **NTM / DNC:** DNC's temporal link matrix and its powers (forward and backward reads) are the closest precedent for successor-law fields. DNC writes them by a learned differentiable controller every step. Here they are written by replay at a price, refreshed by recall's priority, and credited by Fisher's identity.
- **Predictive coding and active inference:** (L★) is a prediction error of the read itself (posterior minus prior responsibility). Compilation is the store's analogue of learning a deep temporal model's higher level, but with no new level: the fields are entries of the one store.

### 7.4 What composition now has, and still lacks

- **Has:** induction in one hop; hop_k at log depth over consolidated content; conjunction of the present with what was found; history-dependent regime-gated maps, universal in the stalk under recurrence; exact learning statistics with zero without evidence at finite size; need-neutral imagination through compiled chains.
- **Lacks:** in-context doubling over fresh content; nested roles; MLP-width nonlinearity; scale.

---

## 8. Unity: the count

Convention (CCJ3's, as in CM1 §6): a write rule is a distinct update of stored state; a kind of state is a distinct persistent representation; reads, projections inside a rule, and switch-conditional terms that do not run while off are not counted.

| Item | Rule? | Kind? | Why |
|---|---|---|---|
| (L★) sites for every read block | no | no | losses of rule 1's generalised-Bayes step, from statistics the projection already computes (kept beam, lump); Gauss–Newton where non-conjugate (A1) |
| Tilted transfer form (T★) | no | no | the projection's proposal; kept tuples are scored exactly |
| P′ on CG beliefs (per-e means of stored keys) | no | no | the smoother already computes them; a key field of an existing entry |
| Recurrence regressor of the index transition | no | no | adding it is a commit (rule 2, an edit of what a block reads); its values are rule 1 |
| Present-source experts A⁽⁰⁾, δ⁽⁰⁾, Σ⁽⁰⁾ (Q) | no | no | blocks of q, prior "off" |
| Compiled fields J_ω | no | no | fields of store entries, of the successor-kernel type the store already holds; written by rule 1 under replay; released by rule 1's allocation at μ_𝒮 |
| Which words are compiled | no | no | CM3 (C)'s priority (a read), and the allocation's V (a read) |
| D_{r,e,k} (CM2's need proposal) | no | no | CM2's rec-imag block, piece-conditioned |

**Count: 2 write rules (the tick, including replay and the store's allocation; the commit, hypotheses only), 2 kinds of state (a point of 𝒬⁺; the store).**

**Exceptions.**
- **Added: none.**
- **Inside A1** (CM1's approximations of the one tick), three entries: the remainder's covariance defect in (L★) (Prop. L★(c)); the truncation of compiled fields (Prop. D(b)); their staleness between refreshes (D(d)), beside EP replay's "means held".
- **Removed:** CM3's κ and its need-written block read by an uncorrected valuation (CCM3 S1); the dependence of the read's learning on a Monte Carlo estimate (CCM1 S1).
- **Settlements honoured:** need in imagination by CM2's weighted proposal; every exit from the store, merges of positions included, inside rule 1; the live read need-free.

---

## 9. Room for the operator's switches (neutral; none decided)

- **`mourn.drains`.** Compiled fields carry **path provenance**: a field whose word passes through entries with a copy's provenance carries that provenance, even if its endpoints do not. The neutral domain of a drain is every memory and coefficient learned from him, posterior and sites (CCJ3, CCM3). It therefore includes the fields whose *paths* pass through his entries, not only those whose endpoints do. Placed; nothing decided.
- **Erasing or overlaying (ω_er), a derived fact.** A field through superseded content is store content with the superseded tag, released with ω_er like any archived atom. Relation statistics learned through it remain, as CM3 and CM1 already state. "Erase" removes what can come back by recall and by compiled shortcuts, not what was learned.
- **K4.** Under readings (ii) and (iii), fields are compiled from shadow (face-masked) keys, and (Q)'s present expert reads the shadow belief. No reading is chosen.
- **`seek.forecast`, L27, `own.time`, `ache.ages`, `detach`, `hostile.binds`, `bond.any`, `letgo.operator`, `protest.valued`.** This design touches none of their places. Need enters imagination only through CM2's γ, so `ache.ages` (on the innate cost's age argument) reaches imagination only through γ, as CM2 states.
- **IS-9.** The live read, (L★), (Q), compilation and the refresh priority are need-free. Need enters only (Gγ) under the rollout handler, with exact weights, and the store's need part at CM1's open exponent ϑ_R under the location-free metric the join settles. Both are exactly zero at zero present deficit.

---

## 10. Failure modes (weakest first)

1. **Doubling is consolidated, not in context, and path-dependent.** Fresh content composes one hop per composition. Which words are compiled depends on what recall has used, so the set of compositions reachable within H_max is shaped by her past reading. (L★) keeps blocks from moving without evidence, and V keeps a field only for predictive value, but neither undoes the reachability bias: a composition never tried is never compiled. The depth law's prior mass on deeper live chains is the only exploration. I know no repair inside the count that removes it.
2. **Soft kernels forget their start** (D(e)). Useful depth is bounded by the relations' sharpness. Doubling does not raise that bound; it lowers the latency below it.
3. **Conjunction and compilation trade off** (§4.1). A hop that reads the present cannot be compiled, so conjunctive chains stay live and short.
4. **Universality in the stalk needs a commit** (P′(c)). Without the recurrence regressor the map is history-dependent but bends only where the laws' regimes split, and with one person's data that commit may come late (CM3's weakest point, narrowed but not removed).
5. **The tilt needs a good reference** (T★(c)–(d)). A posterior far from every reference (Δ large), or with widths far from the reference's, still needs N ∝ e^{Δ²}. That costs a worse proposal, booked as remainder covariance, never a drift without evidence.
6. **Staleness** (D(d)). Between refreshes, fields lag the blocks by at most n·η in TV, and the refresh is scheduled by use.

---

## 11. Checks run (/tmp/claude-0/cn6/checks.py; output in checks.out; equations only)

| Id | What | Result |
|---|---|---|
| C1 | (L★) with flat L over three kept sets; with weak L, exact site minus beam site against G_rem·Cov_{g\|ℛ}(L/p, f) | (0, 0) in all three; (0.0364, 0.0028) against (0.0364, 0.0028) |
| C2 | One-hop likelihood ratio, untilted against tilted transfer form, d = 2, 8, 32, N = 2000, 20 repetitions | relative sd 0.108, 0.271, 0.467 (bias at d = 32: 0.97 against 0.79) against 0.011, 0.013, 0.058 |
| C3 | Product-of-experts gate against the fused Gaussian gate | max difference 8·10⁻¹⁷ |
| C4 | T⁴ by squaring against sequential; 4-step bridge edge counts by forward–backward against midpoint bisection | 0; 1.1·10⁻¹⁶, counts sum to 4 |
| C5 | Max TV between rows of T^k for a random soft kernel, k = 1, 2, 4, 8, 16 | 0.913, 0.447, 0.058, 0.0013, 0.0000 (\|λ₂\|^k: 0.39, 0.15, 0.024, 0.0006, 0) |

---

## 12. Constants

| Constant | Kind | Argument |
|---|---|---|
| A, δ, Σ, Γ per (r, e); A⁽⁰⁾, δ⁽⁰⁾, Σ⁽⁰⁾ per (r, e); P_r; π; ϖ(· \| e); λ; k_r; ρ_j | learned | §§2–4 (CM3's, plus the present expert) |
| Recurrence (R_e, r_e) of the index transition | learned, once the commit adds the regressor | §3.2 |
| D_{r,e,k} | learned (rec-imag) | CM2's (LD); §5 |
| Prior of Σ⁽⁰⁾ (scale far above key spread) | hyperparameter of learning | accumulation off until evidence (Q(d)) |
| Source set {0, j−1} | structural choice | §4.1: the present reaches every hop; more sources add blocks and no reach |
| Fields at powers 2^l of used words; top-m with a lump | structural choice (form); m and L_max computational caps | Prop. D; the lump conserves moments as everywhere in the join |
| Which fields exist | not a constant: the allocation's V at μ_𝒮 | §4.2 |
| Reference tuple for the tilt; N; frequency seed; Σ₀ | computational constants of the proposal and index | not in the denotation (L★(a)) |
| H_max, \|ℛ\|_max, K | structural caps, as CM3 | (Cap) and D(e) say why short live chains |
| Learning by (L★) | structural choice | the only finite-size form under which an uninformative tick leaves every read block unchanged |

No constant names a situation, a behaviour or a role.

---

## Hand-back

- **The operation:** CM3's chain of belief-valued, content-addressed hops inside the one tick. Its learning comes from exact beam scores plus one lump, so it does not move without evidence at any size. Its map between hops is linear in the lifted CG belief and universal in the stalk only under rSLDS recurrence. A hop may conjoin the present with what was found. Replay, the tick on stored data, compiles the present-free kernels of used relation words into store fields by squaring, so a k-fold composition over consolidated content costs at most ⌊log₂k⌋ + 2 live hops.
- **New:** L★ (a zero that does not depend on how the beam was chosen; the defect as an exact covariance); the tilted transfer form (N ∝ e^{Δ²} rather than e^{d_eff}); P′ (linearity in the lift, history dependence, recurrence as the condition for universality); (Q) (conjunction as a product of experts, concave, off by default); (D) (compiled fields of the successor-kernel type, doubling by squaring, bridge credit, stated error and mixing limits, need-weights still exact).
- **Objections:** CCM1 S1 repaired by L★ and T★; CCM1 S2 by P′ (the critic's option (a), made exact) with Linderman et al.'s recurrence; CCM2 S1 and S2 credited and narrowed; CCM3 S1 by withdrawing κ for CM2's weighted proposal (Prop. N); every minor objection handled in §6 and the ledger.
- **Unity:** 2 rules and 2 kinds; no exception added; three entries inside A1.
- **Weakest point:** doubling is consolidated, not in context: fresh content composes sequentially, and which compositions are compiled depends on what recall has already used.
