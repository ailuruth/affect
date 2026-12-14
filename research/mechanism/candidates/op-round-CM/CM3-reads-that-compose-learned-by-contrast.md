# CM3: Reads that compose, learned by contrast. The read is CL1's chain of content-addressed hops inside the one tick. Three things are new. First, every block of the read learns only from the gap between what the observation says about the read and what the gate already expected: posterior minus prior responsibility. Second, hop credit is computed exactly along the chain by a forward–backward pass in Fourier coordinates. Third, the relations become piecewise affine on the join's own configuration index, which supplies the nonlinearity between hops. Recall feeds the laws' learning by deciding when a stored stretch is re-learned, never how much it counts. No write rule and no kind of state is added.

Designer CM3, round CM (deepening; full pace), 2026-12-14. Slot (00-brief.md, CM3 row): *reads that compose, deepened. CL1's query map learned from the normalised gate (no drift toward dense regions without evidence); its credit result for chained steps in transfer form; relations conditioned on the configuration index for nonlinearity between steps; recall that feeds learning without confirming itself; a capacity statement in high-probability form; compared on paper with multi-hop memory networks, induction heads and transformer composition.*

**Binding sources read.**
- Round CM's 00-brief.md.
- problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles.
- report.md: the summary, Report 88 and the open-questions list.
- CL1 in full.
- CK5 §§0–3 in full; §§4–14 by heading.
- CL6 §§0–2 and §§5.7, 6 (the host's objects, rule 1, recall separation, the count and its exceptions).
- critic-CCL1.md §§1–3 and 9–11; critic-CCL2.md §§1–2 and 8; critic-CCL3.md §§2, 8 and 9.

**Primary sources, read this round in the original (text, unless marked abstract):**
- Sukhbaatar, Szlam, Weston and Fergus 2015, *End-to-end memory networks* (arXiv 1503.08895), §2.2. Each hop computes u^{k+1} = u^k + o^k. Weights are tied either "adjacent" (A^{k+1} = C^k) or "layer-wise", in which case "we have found it useful to add a linear mapping H to the update of u between hops; that is, u^{k+1} = Hu^k + o^k". Temporal encoding is a learned per-slot vector added to each memory, m_i = Σ_jAx_{ij} + T_A(i). The model is trained end to end by gradient.
- Sanford, Hsu and Telgarsky 2024a, *One-layer transformers fail to solve the induction heads task* (arXiv 2408.14332). Theorem 1: a one-layer transformer with h heads, width m and p bits that solves the induction-heads task at length n has hmp = Ω(n). The proof reduces from one-way INDEX: Alice's half of each attention sum is a ratio of sums she can round and send. Two layers suffice with h, m = O(1) and p = O(log n).
- Sanford, Hsu and Telgarsky 2024b, *Transformers, parallel computation, and logarithmic depth* (arXiv 2402.09268).
  - Definition 4.1: find¹_X(i) is the largest j ≤ i with X_{j−1} = X_i; hop_k applies it k times and returns the token found.
  - Theorem 4.2: depth ⌊log₂k⌋ + 2 suffices, with one head and constant width.
  - Corollary 4.3: depth Ω(log k) is necessary, conditional on the one-versus-two-cycle conjecture.
  - **Corollary 5.2: a depth-L, width-m RNN that outputs hop_k needs L ≥ k or m = Ω(N/k⁶).** This holds unconditionally and covers Mamba.
- Olsson et al. 2022, *In-context learning and induction heads* (transformer-circuits.pub). An induction head is defined by "prefix matching" ("attends back to previous tokens that were followed by the current and/or recent tokens") and "copying". It is formed with a previous-token head in an earlier layer. The authors hypothesise "fuzzy" or "nearest neighbor" versions of the pattern, with A* ≈ A and B* ≈ B.
- Hersche, Zeqiri, Benini, Sebastian and Rahimi 2023, *A neuro-vector-symbolic architecture* (NVSA; arXiv 2203.04571 v2). Eq. (1): "Each PMF is represented through the weighted superposition with the values in the PMF used as weights", a = Σ_kp[k]b_k. Rule probabilities are similarities of bound PMF bundles, and speed comes from "search-in-superposition". **No exactness is claimed.** Similarity of different atoms is "approximately zero with a high probability".
- Frady, Kent, Olshausen and Sommer 2020, *Resonator networks, 1* (arXiv 2007.03748): abstract only this round. A recurrent network "that interleaves VSA multiplication operations and pattern completion". Its analysis is in the companion paper (Kent et al. 2020), whose text CL1 read and CCL2 checked: initialisation by the unweighted codebook superposition; sign or OLS cleanup; no convergence guarantee.
- Furlong and Eliasmith 2022, *Fractional binding in VSAs as quasi-probability statements* (CogSci), and 2023 (Cognitive Neurodynamics): abstracts and search excerpts only. Bundles of fractionally bound symbols are quasi-probability statements, and the dot product of fractionally bound codes is a kernel usable for density estimation.

**From prior reading, not re-checked:**
- Rahimi and Recht 2007 (random features; uniform Claim 1).
- Lange 1995 (the EM gradient algorithm).
- Minka 2000/2001 (ADF and EP; moment matching for Dirichlet).
- Böhning 1992 (bounded curvature for the softmax).
- Jacobs, Jordan, Nowlan and Hinton 1991; Jiang and Tanner 1999; Nguyen, Lloyd-Jones and McLachlan 2016 (mixtures of experts, and their universal approximation).
- Jebara, Kondor and Howard 2004 (probability product kernels); Girard et al. 2003 (Gaussian kernels on uncertain inputs).
- Schlag and Schmidhuber 2018 (TPR-RNN); Graves et al. 2016 (DNC).
- Laurent and Massart 2000.
- Hubbard–Stratonovich decoupling (classical).

**No validation was run.** Seven equation checks are in /tmp/claude-0/cm3/checks.py, with output in checks.out (§11). I read no other round-CM design.

---

## 0. The operation in one paragraph

The host is CL6's join: her state is X = (q, 𝒮), and she has two write rules, the tick and the priced commit.

**The read.** The read is CL1's composed read, a chain of up to H content-addressed hops inside one tick.
- Hop j takes the belief b^{j−1} that the last hop returned. For b⁰ that is her present belief; for later hops it is a stored smoothed belief, including that belief's marginal over the configuration index e.
- It draws a configuration piece e_j from that marginal, and a relation r_j from ϖ_h(· | e_j).
- It maps the belief by the piece's affine relation A_{r,e}b + δ_{r,e}, gates the store with the result, and returns the stored belief k_r positions after the chosen entry.
- Values add into the predict through Γ_{r,e}; keys chain.
- The next observation scores the whole tuple τ = (H, (e_j, r_j, ι^j)_j) in one Bayes step. Nothing in the operation is new against CL1 except what follows.

**What is new.**
1. **(L) No movement without evidence.** Every block of the read (query maps, metric, field rebinding, the Pólya weights over entries, the relation, depth and offset laws) is written by the exact score of the marginal likelihood of what follows. For a gate, that score is Σ_ι(w^post(ι) − g(ι))∇log ĝ(ι): posterior minus prior responsibility, times the feature. It is exactly zero when the observation does not discriminate among reads. Dirichlet blocks are moved by the join's own condition-then-moment-match, which leaves them unchanged under an uninformative observation. CL1's variational counts would sharpen them (check C2).
2. **(T) Credit along the chain.** The exact per-hop and pairwise posteriors are a forward–backward pass along the chain in Fourier coordinates, with transfer matrices M_j(φ)_{a′a} = T_j(a | a′)·c(𝒩(Γd_a, ΓD_aΓᵀ))(φ)*. The pairwise posteriors are what (L) needs.
3. **(P) Nonlinearity between hops.** Relations are piecewise affine on the join's existing configuration index. The map between hops is then a Gaussian-gated mixture of affine experts, the analogue of the MLP between attention layers. Its pieces are her world model's own regimes.
4. **(C) Recall feeds learning, counted once.** Recall's posterior sets the order in which stored stretches are re-learned (the projection's existing choice R5). EP replaces a window's site and never adds to it, so recall decides *when* the laws learn from a stretch, never *how much* it counts. The laws' predicted term still excludes recall (CK5 R5).
5. **(K) Capacity in high-probability form.** Per hop, log|ℰ| ≲ (d_eff/2)log(1 + s²) − ½‖e_r‖² − log(1/δ). Failure probabilities add over hops. The code index's certificate holds uniformly over every query a life makes.

**The one-line form** (one head; everything not written is CL6's tick):

  e_j ~ w_{b^{j−1}},  r_j ~ ϖ_h(· | e_j),  ι^j ~ T_j(· | ι^j_{t−1}, b^{j−1}, e_j, r_j),  b^j = β(ι^j ⊕ k_{r_j}),  H ~ λ_h,  b⁰ = q_t   (R′)

  T_j = ρ_j𝟙[succ] + (1 − ρ_j𝟙_succ)·g(ι | A_{r,e}b + δ_{r,e}; Σ_{r,e}, P_r),  x_{t+1} = f_θ(x_t, u_t, ·) + Σ_jΓ_{r_j,e_j}d_{ι^j} + w.   (V′)

  Every read block ψ: site score s_ψ = E_{p(τ|o)}∇_ψ log p(τ) − E_{p(τ)}∇_ψ log p(τ) = ∇_ψ log p(o | ψ).   (L)

**The count** (§8): **2 write rules** (the tick; the priced commit) and **2 kinds of state** (a point of 𝒬⁺; the store).
- **Named exceptions added: none.** The read's non-conjugate sites join the existing exception 2 (Gauss–Newton for non-conjugate blocks), as CCL1 asked.
- **Repaired, not listed before:** a variational sharpening of the read's Dirichlet blocks without evidence.

---

## 0.1 Objection ledger (every objection raised against CL1, and the one carried from CK5)

| Critic, item | Objection | Handling | Where |
|---|---|---|---|
| CCL1 S1 | (A_r, δ_r) regressed on chosen keys drops the gate's normaliser, so the query map drifts toward dense key regions without evidence | **Repaired and generalised.** Every read block is written by the score of the marginal likelihood (L). For the query map this is the conditional-logit score C⁻¹(E_post[k] − E_g[k]), exactly zero when posterior = gate. The same defect existed in Σ_r, P_r and π (all inside the normaliser) and in the Dirichlet counts (variational sharpening); all are repaired | §2, Props. L1–L3; checks C1, C2, C4 |
| CCL1 S2 | V4 needs independent priors, while hops form a chain (0.009 against 0.15) | **Repaired.** Prop. T, the transfer form, exact in the code limit, with per-entry widths entering as amplitude damping. It also yields the pairwise posteriors that (L) needs | §3; check C3 |
| CCL1 m1 | Key codes depend on learned per-relation metrics | One fixed index metric Σ₀ with a determinant-ratio certificate; exact scoring under learned Σ_{r,e} on the kept set | §3.3; check C6 |
| CCL1 m2 | The union bound fails for adaptive queries | Uniform random-feature bound (Rahimi–Recht) over the query set: adaptivity is irrelevant | §5 |
| CCL1 m3 | The pruning threshold is off by one | Prune at ŝ < t; the unscored mass is certified ≤ 2t·Σπ / Ẑ | §3.3 |
| CCL1 m4 | "Unlived combinations" overstated | **Narrowed:** the chain reaches tuples of lived entries never lived together. Content is transformed only by the piecewise-affine value map (P), and that map is learned from lived sequels | §4.3 |
| CCL1 m5 | Hop slots when H changes | All H_max slots are carried; dormant slots follow stickiness only | §1.2 |
| CCL1 m6 | "First sweep" wording | V4 restated as the linear, prior-weighted score at the prior bundle; a resonator's first step only for the first factor or under synchronous updates | §3.2 |
| CCL2 S1 | V1 is largely Furlong–Eliasmith and Frady et al.'s VFA | **Narrowed and credited.** Kept as new only: Gaussian *beliefs* coded by characteristic functions, with the uncertainty blur, so that a CG filter's carried point is a bundle and a mixture gate over beliefs is cleanup | §1.1 |
| CCL2 S2 | V4 holds for a named variant only; Hersche et al. 2023 is the closest precedent; the BP / mean-field remark is unproved | Variant named. Hersche's Eq. (1) quoted: PMF-weighted bundles, with no exactness claimed. The BP / mean-field claim is **withdrawn**. Prop. T replaces V4 for chains | §3.2 |
| CCL2 S3 | The attention gap is closed only in the memory-network sense: no nonlinearity, no key map, recall does not feed learning; cite Olsson et al. and Sanford et al. | **(P)** piecewise-affine relations on the configuration index; a key-side map through the same pieces; **(C)** recall feeds learning, counted once; a full paper comparison against induction heads, hop_k and MemN2N (§6), including a correction of CL1's own claim (V5 is not the induction separation) | §§4, 6, 7 |
| CCL2 m1–m3 | Credit "keys chain, values add"; cite Jebara and Girard; merges destroy offsets | Credited. Merged positions carry a **successor kernel** (the mixture of the merged positions' successors), so β(ι ⊕ k) is a k-step pushforward and stays a belief | §1.2 |
| CCL3 S1 | Need never selects what comes to mind | **Placed, not built here** (CM2 owns it): a sign-blind, need-gated sharpening of a relation's metric along ∇Q_k, in the rollout handler only, learned by (L) against the realised sequel, exactly zero at zero deficit | §9 |
| CCL3 m1 | Overlay reaches farther | Stated beside κ_er: chains reach an overlaid stretch from unlike cues, and relation statistics outlive an erasure | §9 |
| CCL3 m2 | Relation blocks under strict K4 | Written from shadow (face-masked) keys and residuals under readings (ii) and (iii); none chosen | §9 |
| CCL3 m3 | Keys are borrowed perception | Exception 7, the host's; not changed here | §8 |

---

## 1. Objects (nothing new as state)

### 1.1 The code, narrowed to what is new

The definitions are CL1's and are used only as coordinates:
- c_Φ(p)_n = E_pe^{iφ_nᵀx}, with c(𝒩(m, R))_n = exp(iφ_nᵀm − ½φ_nᵀRφ_n).
- Mixture is bundling, an independent sum is binding, and the independent joint is binding over separate frequency blocks.
- The expected kernel is the probability product kernel (Jebara, Kondor and Howard 2004; Girard et al. 2003 for uncertain inputs).

**Credit, corrected (CCL2 S1).** Reading bundles as distributions and FPE similarity as a density kernel is Furlong and Eliasmith (2022, 2023) together with Frady et al.'s VFA. The new part is narrow: a **Gaussian belief** has the code above, so uncertain binding blurs every entry by |c(r)_n| < 1. Then a conditional-Gaussian filter's carried point *is* a bundle of bound codes, and a mixture gate over beliefs *is* cleanup.

The denotation never depends on N.

### 1.2 Store entries, with two clarifications

**Entries and the configuration marginal.** An entry ι = (e, s) of head h stores its smoothed belief. Two clarifications are adopted:
- **The configuration marginal is part of the key.** The stored smoothed belief is conditional-Gaussian over (configuration, stalks). The entry keeps its marginal w_ι(e) over the join's one-slice configuration index and the collapsed Gaussian 𝒩(k_ι, R̄_ι). Replay computes both, because smoothing computes the CG belief anyway. In code terms, e is one more categorical field of the entry (CL1 §2.1's fields: copy, structural cell, head), bound by V1(c).
- **Merged positions carry a successor kernel (CCL2 m3).** A rule-2 merge of stored positions (CL6 §3.3) produces one position whose successor is the mass-weighted mixture of the merged positions' successors. The stored stretches thereby become a graph whose nodes have successor distributions. β(ι ⊕ k) is the k-step pushforward of the entry's belief along this kernel: a mixture of stored beliefs, so still a belief (V1(a)), and composition stays closed. An unmerged position has a point-mass successor, so this is CL1's β unchanged.

**Hop slots (CCL1 m5).** Every head carries H_max hop slots. A slot with j > H_t is dormant: it follows its stretch forward by stickiness only and contributes nothing to the predict. So T_j(· | ι^j_{t−1}, ·) is always defined.

### 1.3 Relations, now piecewise

A relation r ∈ ℛ_h is a set of blocks indexed by the configuration value e ∈ E of the belief that keys the hop:

| Block | Family (prior) | Role | Conditioned on |
|---|---|---|---|
| A_{r,e}, δ_{r,e} | Gaussian site on vec[A δ] (prior matrix-normal centred at [I 0]) | query map | e |
| Σ_{r,e} | inverse-Wishart prior, Gauss–Newton site in log-Cholesky coordinates | key tolerance | e |
| Γ_{r,e} | matrix-normal, centred at 0 | value map | e |
| k_r | Dirichlet over {0..K} | offset | — |
| P_r | logistic-normal rows (prior at identity) | field rebinding | — |
| ϖ_h(· \| e) | Dirichlet per e | which relation follows this content | e |
| λ_h | Dirichlet over {1..H_max} | depth law | — |
| ρ_j | Beta | stickiness of slot j | — |
| π (per entry) | logistic-normal surrogate on log π, Pólya prior | entry weights | — |

**What "conditioned on e" uses.** It uses only the index the join already has (CL6 §1.2: blocks "conditioned on the part of ι its regressors read"; projection choice R4). For hop 1, the keying belief is the live one, with its live e-marginal. For later hops it is the stored one, with its stored marginal. No index and no store field is added.

**Default menus.** With |E| = 1, or with every piece tied to one value (the prior's tie, released only when the commit's structural edit splits a cell), this is CL1's affine relation. Piece-specific blocks start tied to the relation's pooled block by a learned tie width (the copy tie's device, CL6 §1.4). A new configuration cell therefore inherits the pooled relation and specialises only as evidence comes.

---

## 2. Learning without self-confirmation: (L)

### 2.1 The identity

Let τ be the read's latent tuple and ψ any block of the read. The prior over τ is p_ψ(τ) (gates, laws over relations and depth, stickiness), and the observation's likelihood given τ is L(τ). Then, by Fisher's identity,

  ∇_ψ log p_ψ(o) = ∇_ψ log Σ_τ p_ψ(τ)L(τ) = E_{p(τ|o)}[∇_ψ log p_ψ(τ)].   (1)

For a gate g_ψ(ι) = ĝ_ψ(ι)/Z_ψ, where ĝ is the unnormalised kernel:

  E_{p(ι|o)}∇log g_ψ(ι) = Σ_ι (w^post(ι) − g_ψ(ι)) ∇_ψ log ĝ_ψ(ι),   (2)

because ∇log Z = E_g∇log ĝ. **CL1's regression took E_post∇log ĝ and dropped the second term.** CCL1 S1 is exactly that missing −E_g∇log ĝ.

**Prop. L1 (no movement without evidence).** Under (1)–(2):
- (a) If L(τ) does not depend on the part of τ a block reads (a navigation hop with Γ ≈ 0 and no downstream hop, or an observation equally explained by every read), then w^post = g and the site's score is **exactly zero**.
- (b) If the realised entry is drawn from the gate itself, E_{ι~g}[∇log g(ι)] = 0, so the expected update is zero. No block of the read moves toward where the gate already points.
- (c) For a chain, the score of hop j's gate is the HMM transition score,

  s_j = Σ_{a′,a} [ w^post_{j−1,j}(a′, a) − w^post_{j−1}(a′)·g_j(a | a′) ] ∇log ĝ_j(a | a′),   (3)

  which needs the **pairwise** posteriors of consecutive hops. Prop. T supplies them.

*Derivation.* (a) If L is constant in ι, then w^post ∝ gL ∝ g. (b) Σ_ι g∇log g = ∇Σg = 0. (c) Apply (1) to the chain prior ∏_jg_j(ι^j | ι^{j−1}) and group terms by consecutive pairs. ∎ Check C1: with w^post = g, CL1's regression gives a drift on δ of (−0.183, 0.388), equal to C⁻¹(E_g[k] − μ); the contrastive score gives (0, 0). Check C1b: E_g[∇log g] = 10⁻¹⁶.

### 2.2 The query map is a conditional logit, so its site is log-concave

For one hop with a Gaussian query of mean m and an entry metric C (common across entries, as when R̄ is pooled), write μ = A m̃ with m̃ = [m; 1] and A = [A δ]. Then

  log g(ι | μ) = k_ιᵀC⁻¹μ − ½k_ιᵀC⁻¹k_ι + log π_ι − log Z(μ).

This is a **conditional logit** (a softmax regression) whose logits are linear in vec A. So:

**Prop. L2.**
- (a) ∇_μ log g(ι) = C⁻¹(k_ι − E_g[k]).
- (b) ∇²_μ log g(ι) = −C⁻¹Cov_g(k)C⁻¹ for every ι.
- (c) The complete-data log-likelihood is concave in vec A, with Fisher information (m̃m̃ᵀ) ⊗ C⁻¹Cov_g(k)C⁻¹.
- (d) The site written by the tick is one EM-gradient step (Lange 1995): a Gaussian site with this curvature and with the score (2) summed over the hop's posterior. It increases the marginal likelihood for steps inside the curvature bound, and it is zero without evidence by L1.

*Derivation.* In the logit form the term −½μᵀC⁻¹μ of the Gaussian cancels between numerator and normaliser, so log Z(μ) = log Σ_ιπ_ιexp(k_ιᵀC⁻¹μ − ½k_ιᵀC⁻¹k_ι). (a) ∇log Z = C⁻¹E_g[k]. (b) ∇²log Z = C⁻¹Cov_g(k)C⁻¹, and the rest of log g is linear in μ. Check C4 confirms (b) by finite differences ((−1.6276, 0.0079; 0.0079, −0.2989) on both sides). (c) A linear map of a concave function is concave. (d) Lange's EM gradient step for a concave complete-data likelihood. ∎

**What this means, plainly.**
- The query map moves the query toward the keys the observation preferred *over and above* those the gate already preferred: C⁻¹(E_post[k] − E_g[k]).
- It learns in proportion to the gate's spread Cov_g(k). A sharp gate is a confident read and has little to learn locally; a broad one has much.
- Where entry metrics differ (R̄_ι varies), log ĝ gains ι-dependent log-determinant and quadratic terms. Concavity in A is then not guaranteed, and the site is Gauss–Newton at the current point, inside CL6's exception 2 and Theorem R′'s curvature assumption (exception 13). The query covariance A R_b Aᵀ is held at the current A for the step (one more Gauss–Newton linearisation, also booked there).

### 2.3 Every other read block, by the same identity

| Block | In the normaliser? | Site |
|---|---|---|
| A, δ (per r, e) | yes | conditional logit, L2 |
| Σ_{r,e} | yes | score (2) in log-Cholesky coordinates; Gauss–Newton |
| P_r rows | yes (field term) | score (2) on logistic-normal rows; Gauss–Newton |
| π (entry weights) | yes (g = π_ικ_ι / Σπκ) | score (2) on log π: Σ_t(w^post_t(ι) − g_t(ι)). A Pólya weight grows only when recall of that entry *predicted better than the gate expected* |
| ϖ(· \| e), λ, k_r, ρ_j | no (query-independent categorical laws) | the join's condition then moment-matching projection (ADF), below |
| Γ_{r,e} | no (it sits in the likelihood) | conjugate regression of the residual on the d-column, weighted by hop posteriors (CL1 §2.6, unchanged). Moving with evidence is correct here: Γ *is* the evidence path |

**Prop. L3 (Dirichlet blocks are unchanged by an uninformative tick).** Let α be a Dirichlet over a categorical latent r, and let the tick's likelihood over r be L_r.
- The exact posterior is Σ_rw_rDir(α + e_r) with w_r ∝ α_rL_r.
- If L is constant, this mixture equals Dir(α) exactly. Its moment-matched projection (the join's projection) is therefore Dir(α).
- Variational counts (CL1's "expected counts with Minka's E[log π]") add Σ_rw_r = 1 pseudo-count per tick even then. They sharpen the law without evidence.

*Check C2:* with α = (2, 1, 0.5) and uniform L, ADF returns (2, 1, 0.5) and variational counts return (2.57, 1.29, 0.64). With L = (3, 1, 1), ADF returns (2.35, 0.95, 0.48). ∎

**Why this is the brief's "without self-confirmation" in its first sense.** A read that is never discriminated by what follows leaves every block of the read where it was. Frequency of recall alone teaches nothing; only predictive advantage over the gate's own expectation does. The rich-get-richer of CL1 §2.6(ii) is now bounded at its source: π moves by w^post − g, and its expectation under an uninformative world is zero.

**One cost.** The read's blocks are no longer conjugate (A, Σ, P, π). Each becomes one Gauss–Newton site of the one generalised-Bayes step, within CL6's exception 2, as CCL1 §3.4 foresaw.

---

## 3. Credit along the chain: (T)

### 3.1 The transfer form

Within one tick, (V′) makes the observation's innovation, given a tuple, Gaussian with mean H Σ_jΓ_jd_{ι^j} and covariance S + Σ_jHΓ_jD_{ι^j}Γ_jᵀHᵀ (written H_o for the observation map, to avoid a clash with depth H). The prior over the chain is p(ι^1)∏_{j≥2}T_j(ι^j | ι^{j−1}). Here (e_j, r_j) are folded into the state of slot j, so a slot's state is (e, r, ι), and T_j is the mixture over (e, r) of the gates.

**Prop. T.** Let φ ~ 𝒩(0, S⁻¹) and v = o − ŷ (the innovation before recall). Define

  u_a(φ) = exp(−iφᵀH_oΓd_a − ½φᵀH_oΓD_aΓᵀH_oᵀφ) = c(𝒩(H_oΓd_a, H_oΓD_aΓᵀH_oᵀ))(φ)*,

  M_j(φ)_{a′a} = T_j(a | a′)·u^{(j)}_a(φ),  α_1(φ) = p(ι^1)⊙u^{(1)}(φ),  β_H(φ) = 𝟏.

Then, with α_j = M_jᵀα_{j−1} and β_{j−1} = M_jβ_j:

  p(ι^j = a | o) ∝ lim_{N→∞} Re (1/N)Σ_n e^{iφ_nᵀv}·α_j(φ_n)_a·β_j(φ_n)_a,

that is, E_φ[e^{iφᵀv}α_j(φ)_aβ_j(φ)_a], where α_j already contains hop j's own factor u^{(j)}_a. The pairwise posterior is

  p(ι^{j−1} = a′, ι^j = a | o) ∝ E_φ[e^{iφᵀv}α_{j−1}(φ)_{a′}M_j(φ)_{a′a}β_j(φ)_a].

*Derivation.*
- For any symmetric B ⪰ 0, E_φe^{iφᵀv − ½φᵀBφ} = |S|^{1/2}|S + B|^{−1/2}exp(−½vᵀ(S + B)⁻¹v) ∝ 𝒩(v; 0, S + B), with the constant (2π)^{d/2}|S|^{1/2} common to every tuple (CL1 V1(d)).
- So the likelihood of a tuple, 𝒩(v; H_oΣΓd, S + ΣH_oΓDΓᵀH_oᵀ), is E_φ of a product over hops of e^{iφᵀv}u^{(j)}_{ι^j}(φ). Here the per-entry widths enter as **amplitude damping**, exactly.
- For each fixed φ the sum over tuples of prior × ∏_ju is a chain sum: forward–backward with complex weights. Interchanging the finite sum and the expectation gives the result. ∎

- *Independent priors are the special case* where every row of T_j is the same; that recovers CL1's V4.
- *Check C3* (two hops, 3 × 4 entries, random sticky transition, per-entry widths, N = 2·10⁶): brute force (0.1682, 0.2869, 0.5448); transfer form (0.1682, 0.2870, 0.5448).
- *Error at finite N.* Each M_j is row-substochastic times unit-or-smaller moduli, so |α_j(φ)_a| ≤ p(ι^1 = ·) mass and every summand has modulus ≤ 1. Hoeffding applies per scored quantity, and §5 makes it uniform.

**What it is, plainly.** It is the Hubbard–Stratonovich (characteristic-function) decoupling of an additive Gaussian coupling, applied to a chain, so that forward–backward runs once per frequency. The device is classical. Its use here gives exact pairwise hop posteriors in the code limit for a read whose hops are coupled twice, by the chain prior and by the additive likelihood, at O(N·Σ_jk_{j−1}k_j). Enumeration costs O(∏_jk_j·d²).
- With H_max ≤ 3 and small beams, enumeration is cheaper and exact.
- The transfer form pays when ∏k_j ≫ N·Σk_{j−1}k_j.
- In every case it is the beam's **proposal and the source of the pairwise statistics for (L)**. Kept tuples are scored exactly in Gaussian form, so the denotation is untouched.

**The prior pass.** (L) needs both the posterior pairwise marginals and the prior ones, w^post_{j−1}(a′)g_j(a | a′). The prior ones come from the same recursion with u ≡ 1 and no e^{iφᵀv} factor: an ordinary forward pass of the chain prior. So the contrastive site is **(forward–backward with the observation) minus (forward without it)**.

### 3.2 V4, restated (CCL1 m6, CCL2 S2)

V4 is the special case above. It is the linear, prior-weighted unbind-and-score pass at the prior bundles, for phasor codes with phases drawn from the noise kernel's spectral law and an additive composite.
- It is a resonator's first step only for the first factor, or under synchronous updates, and only before the resonator's sign or OLS nonlinearity.
- Published resonators initialise with the *unweighted* codebook superposition. The closest stated precedent is Hersche et al.'s Eq. (1): PMF-weighted bundles a = Σ_kp[k]b_k, with similarities of bound bundles as rule probabilities and no exactness claimed.
- **Withdrawn:** CL1's remark that the resonator's iteration lies "between belief propagation and mean-field" (no derivation was given).

### 3.3 The index: one metric, a corrected certificate

**One fixed index metric (CCL1 m1).** The index codes every key once under a fixed reference tolerance Σ₀, a structural constant of the index chosen ⪰ every learned Σ_{r,e} in the Loewner order.
- **Certificate.** For B ⪰ 0,

  𝒩(v; 0, Σ_{r,e} + B) ≤ (|Σ₀ + B| / |Σ_{r,e} + B|)^{1/2}·𝒩(v; 0, Σ₀ + B),

  because (Σ_{r,e} + B)⁻¹ ⪰ (Σ₀ + B)⁻¹. *Check C6:* holds in 1000 random draws.
- So pruning by Σ₀-scores is certified for every relation, at the determinant ratio.
- Storage is O(N|ℰ|) codes, not O(|ℛ||E|N|ℰ|).
- If a learned Σ_{r,e} ever leaves the order, it is a replay-time recomputation of Σ₀, an event of the index and not of the denotation.

**Threshold (CCL1 m3).** Prune when the code score ŝ < t, where t is §5's uniform error. A pruned entry's true score is then < 2t, and the unscored mass is ≤ 2t·(the determinant ratio)·Σ_{pruned}π / Ẑ, booked as the lumped remainder's moment-conserving entry (CL6 §2.3: no renormalised pruning). Lumping conserves the remainder's first key moment, so E_g[k] in (2) is exact even with pruning.

---

## 4. Nonlinearity between hops: (P)

### 4.1 The map between hops

With relations conditioned on e, the map from a keying belief b = (w_b(e), 𝒩(m, R)) to the query is

  b ↦ Σ_e w_b(e)·𝒩(A_{r,e}m + δ_{r,e}, A_{r,e}RA_{r,e}ᵀ),

a bundle of affine images (V1(a)). The gate becomes Σ_ew_b(e)g_e(ι), a mixture of normalised gates, so it remains a proper conditional. e_j is part of the tuple and gets its posterior from the same Bayes step. The value enters as Γ_{r,e}d.

**Prop. P1 (what the map can represent).** Suppose the configuration posterior is the CG filter's own: w(e | x) ∝ ω_e𝒩(x; μ_e, Ψ_e), a quadratic-softmax gate in the content. Then the mean of the map between hops is

  m ↦ Σ_e w(e | m)(A_{r,e}m + δ_{r,e}),

a Gaussian-gated mixture of affine experts (Jacobs et al. 1991). As |E| grows, such maps are dense in the continuous maps on compacts (Jiang and Tanner 1999; Nguyen, Lloyd-Jones and McLachlan 2016, prior reading). So the read's relations span nonlinear maps, in the limit of many configuration cells.

**What it adds in a chain.** A composition of H such maps, each followed by cleanup onto a stored belief. Because ϖ_h(r | e) is conditioned too, the *choice* of relation depends on what the last hop found. The chain is then a stochastic finite-state controller whose states are (e, r) and whose tape is the store: read, classify by regime, pick the next relation, read again.

### 4.2 Why the pieces are the regimes, and what that bias costs

**The bias.** The pieces of every relation are the cells of her world model's configuration index: the same partition under which her laws switch. A relation can bend only where her dynamics already bend.
- That fits an internal state. How one moment leads to another should change where the regime changes, and the commit already prices regime splits in nats against everything they predict, the read included (class rec's evidence is part of the predictive the commit tests).
- So nonlinearity is earned by prediction and costed once.

**The cost.** A nonlinearity that no regime boundary carries needs a new cell. The commit creates one only if it helps the whole model's predictive, not the read's alone.
- A ReLU MLP of width W places up to O(W^d) regions freely.
- Here the regions are |E| learned Gaussian cells, shared with the laws.
- Per parameter this is less expressive than an MLP and far more data-efficient, which is the trade the brief asks for under scarce data. It is the weakest point of (P) (§10).

### 4.3 What cleanup means for expressivity (CCL1 m4, narrowed)

Every hop ends in cleanup onto stored beliefs. So the chain is a stochastic map from her present belief to tuples of store entries, plus a sum of transformed lived innovations.
- The relations do not enlarge the set of reachable *states*. Any kernel on a finite store is reachable by a rich enough table.
- They make the kernel **a function of content rather than a table**. A relation learned on some entries applies at once to entries it never traversed: generalisation, not capacity.
- Content is transformed only by Γ_{r,e}, piecewise linearly, and Γ is learned from lived sequels.
- So the claim is narrowed: **the chain reaches combinations of lived entries never lived together and maps their innovations piecewise-linearly. It does not produce content outside the span of lived innovations.**

### 4.4 A key-side map, at no cost

CCL2 noted there is no key map acting on content. The pieces give one: matching A_{r,e}m + δ_{r,e} against k_ι under Σ_{r,e} is the same as matching m against the transformed key A_{r,e}⁻¹(k_ι − δ_{r,e}) where A is invertible. Only the bilinear form is identified, as with W_QᵀW_K. The design keeps the query-side parameterisation and says that the key-side freedom is absorbed.

---

## 5. Capacity in high-probability form: (K)

**Prop. K (one hop).** Fix a hop with keying belief b and relation piece (r, e). Whiten by the hop's metric C = Σ_{r,e} + R̄ + A R_b Aᵀ, taken common across entries for the statement. Let:
- the right entry a* satisfy ‖C^{−1/2}(A m + δ − k_{a*})‖ = ‖e_r‖, the relation's residual;
- every other key, whitened, be drawn independently of the query from 𝒩(c_a, s²I) for any centres c_a, in the d_eff directions the metric resolves.

Then with probability ≥ 1 − δ over the store,

  (1 − g(a*)) / g(a*) ≤ (|ℰ|·π_max / (π_{a*}·δ))·(1 + s²)^{−d_eff/2}·e^{½‖e_r‖²}.   (Cap)

So the hop is reliable (wrong mass ≤ ε) once

  log|ℰ| ≤ (d_eff/2)·log(1 + s²) − ½‖e_r‖² − log(π_max/π_{a*}) − log(1/(εδ)).

*Derivation.* E exp(−½‖k − μ‖²) for k ~ 𝒩(c, s²I) equals (1 + s²)^{−d/2}exp(−½‖μ − c‖²/(1 + s²)) ≤ (1 + s²)^{−d/2}. Summing over wrong entries and applying Markov's inequality gives (Cap). The right entry's unnormalised weight is π_{a*}e^{−½‖e_r‖²}. ∎ *Check C7* (200 stores each):

| d_eff, \|ℰ\|, s² | Median wrong/right | Bound at δ = 0.05 | Violations |
|---|---|---|---|
| 8, 10³, 1 | 65 | 1308 | 0 |
| 32, 10⁵, 0.5 | 159 | 3185 | 0 |
| 64, 2·10⁴, 1 | ≈ 0 | 10⁻⁴ | 0 |

The bound is valid, loose by a factor of about 20 (Markov), and informative in the last regime.

**The chain.**
- A union over hops gives: with probability ≥ 1 − Σ_jδ_j, the right tuple keeps prior mass ≥ ∏_j(1 + ρ_j)⁻¹, where ρ_j is (Cap)'s ratio.
- Hops after the first are keyed by stored beliefs, which carry no present noise. Their errors are wrong choices, not accumulated noise, so the chain pays in **key separation per hop** (log-additive), not in variance.
- The first hop also enjoys CL6's (Sep*): a sticky slot followed forward accumulates separation over the cue's length L. A sticky later slot does too, because slots are carried between ticks.

**Reading (Cap).**
- The per-hop rate is (d_eff/2)log(1 + s²): the Gaussian random-coding form with s² the key spread over the metric. Capacity is exponential in the dimension the metric resolves, as for modern Hopfield memories (Ramsauer et al.).
- It falls with the relation's residual ‖e_r‖², so imprecise relations cost capacity exactly in nats.
- It falls with depth only through the union: depth H needs each hop at ε/H.

**The code index, uniformly over a life (CCL1 m2).** Every score the index computes is a random-feature estimate of a shift-invariant kernel at arguments in a compact set 𝒱 (whitened differences of present beliefs, observations and stored keys over her bounded ranges). By Rahimi and Recht's Claim 1,

  P( sup_{v∈𝒱} |ŝ(v) − k(v)| ≥ t ) ≤ 2⁸(σ_φ·diam 𝒱 / t)²·exp(−Nt²/(4(d + 2))),

with σ_φ² = E‖φ‖². The bound is uniform over 𝒱, so queries chosen adaptively from earlier pruning, or a life of unboundedly many ticks, need no union over time. The stored entries form a finite set, so a union over |ℰ| at most adds log|ℰ|. The field's limit is unchanged: the error is absolute, so the index helps only where the true kernel exceeds about t. That is crosstalk, as CL1 said.

---

## 6. Recall that feeds learning, counted once: (C)

**What stays cut.** CK5's R5 (Rc may appear in a learning copy's evaluation point, never in its predicted term) stays. Its reason, mutual explanation starving the laws, is unchanged by composition; composition makes it worse, since more hops can explain the same residual.

**What is added, using a choice the join already has.** The projection's choice R5 (CL6 §2.3: "the order and number of EP refinements of stored stretches") gets its belief part from the read: a stored window's refinement priority is the posterior recall mass its positions received since its last refinement, Σ_tΣ_jw^post_{t,j}(ι ∈ e).

**Prop. C (counted once).**
- (a) In EP, refining window e *replaces* its site s_e by a new site computed under current laws. It never adds a second one.
- (b) So however often recall selects e, e's evidence enters the laws' posterior once.
- (c) For linear-Gaussian blocks, EP's fixed point is the exact posterior and is independent of the schedule (Minka 2001). For Gauss–Newton blocks it is the schedule-independent fixed point where one exists, with the defect booked in exception 2.
- (d) Recall therefore changes **when** a stretch's evidence is brought up to date under her current laws, and **never how much** that evidence counts.

*Derivation.* (a)–(b) from the definition of the EP site update (cavity, project, divide). (c) is Minka's result for Gaussian EP, where the moments are exact. (d) follows. ∎

**Why it does not confirm itself.**
- Refinement teaches the laws what the recalled stretch held. By R4 (consolidation), its innovation d_ι shrinks under the refined laws, so the recalled component predicts what ∅ predicts.
- Its posterior advantage over the gate goes to zero, and by L1 the read's blocks stop moving toward it.
- The loop *recall → refinement → laws learn → recall fades* is **self-extinguishing**: a negative feedback, not a positive one.
- The only positive path in the old read (π growing with raw recall frequency) is closed by L3 and (2).

**What it buys.** At any finite time, with a finite replay budget per tick, the laws are as current as the last refinement. Recall-ordered refinement makes them most current on whatever composed chains have recently found predictive. This is complementary-learning-systems consolidation, scheduled by prediction rather than by a clock, with no new rule. It is not in-context learning in the transformer sense, where recalled content enters all later computation as data. Here recalled content enters later *ticks* only through stickiness and through the updated laws.

**IS-9.** The priority is a belief part (the read's posterior), and the live read is need-free. So need does not reach it. CL6's open exponent ϑ_R on the act and level parts is unchanged; the eviction order R6 is untouched.

---

## 7. Against existing operations, in the original

### 7.1 Induction heads and the depth of composition (correcting CL1)

**CK5's single hop is already an induction head.**
- In Olsson et al.'s terms, prefix matching is the gate (attend to stored positions whose state matches the present), and copying is the offset k = 1 (return what followed).
- A transformer needs two layers because a token's key holds only its own content. A previous-token head must first write the predecessor into the residual stream.
- Sanford et al. (2024a) show why one layer cannot do this: Alice's half of each softmax sum can be rounded and sent, giving hmp = Ω(n).
- In the store, adjacency is **structural**: each entry carries its successor (now a successor kernel, §1.2). So find¹ costs one hop.
- **The one-layer separation therefore does not transfer.** CL1's V5 is a different separation, and CL1's sentence ("the minimum ingredient of induction-like retrieval") should be read as a claim about chains, not about induction.

**Chains are hop_k, at depth k.**
- A depth-H chain with offset relations computes Sanford et al.'s hop_H (find applied H times) in one tick, at H hops of O(|ℰ|) each.
- This is the branch "L ≥ k" of their Corollary 5.2, which says a recurrent reader needs depth k or width Ω(N/k⁶). The read sits there honestly: a recurrent reader with unbounded access to an itemised store.
- Transformers reach depth ⌊log₂k⌋ + 2 (Theorem 4.2) by **pointer doubling**: every position computes its own hop in parallel and writes it back, so the next layer can jump twice as far. The store is passive between replays and nothing writes composed hops back into it within a tick, so **the read cannot double pointers**.
- A learned offset k_r > 1 is a temporal shortcut, not a content-chain shortcut. Replay could write composed relations as new entries, but that would be a store of derived pointers, which I do not add.
- What the read has that hop_k transformers lack:
  - the match is fuzzy in Olsson et al.'s sense by construction (A* ≈ A under a learned metric, with her present uncertainty in the score);
  - the chain is a posterior scored by what follows;
  - its slots carry across ticks, so a chain can lengthen over time without depth.

### 7.2 Multi-hop memory networks

**MemN2N** (Sukhbaatar et al. 2015) adds the read to the query, u^{k+1} = Hu^k + o^k under layer-wise tying. Its temporal encoding T_A(i) is a learned per-slot vector, and it is trained by gradient.

| | MemN2N | This read |
|---|---|---|
| Next query | the sum of the old query and the read value | the *returned stored belief*, mapped by a piecewise-affine relation |
| Order | a learned additive per-slot offset | structural successors with learned lags k_r |
| What crosses hops | point vectors | beliefs with widths |
| Credit | backpropagation through softmaxes | the exact pairwise posterior (Prop. T) |
| Learning of the read | gradient, which moves embeddings even where the loss is flat in the attention distribution | contrastive score (L), which does not |

**MemN2N can do what this read cannot:**
- accumulate a query over hops (u^{k+1} keeps u^k), which makes conjunctions of hop results possible;
- learn embeddings from large data.

**The accumulation can be had in family,** by letting the query be affine in the stacked beliefs [b^{j−1}; b⁰]: the returned belief together with the present, under V1(c)'s independent joint. I record this as an option. It adds blocks and no state, and I do not take it: it doubles the relation's dimension with no evidence that one person's data supports it.

**TPR-RNN** (Schlag and Schmidhuber 2018) chains n ⊗ r → e unbindings over a third-order superposed memory. It holds nested roles; this read does not (CL1 §3). **DNC's** temporal links are this read's k = ±1, here learned per relation and conditioned on regime.

### 7.3 Transformer composition (the full gap, stated)

| Transformer layer | This hop |
|---|---|
| attention | the gate, with uncertain queries, a learned metric, and a posterior over which entry |
| MLP | the piecewise-affine relation on regime cells (P1: universal as \|E\| grows; regions shared with the laws) |
| residual stream | values add into the predict (Σ_jΓd); keys are replaced, not accumulated (§7.2's option would accumulate them) |
| parallel over positions | **absent**: one query per head per tick |
| in-context learning | **partial**: recall changes this tick and later ticks through stickiness, and the laws through (C), counted once |
| gradient through all layers | one Bayes step on the tuple, with exact pairwise credit (T) and contrastive sites (L) |

**Closed against attention, now:** learned query and value maps; a key map in bilinear form; nonlinearity between hops; induction (one hop) and hop_k (k hops); recall feeding the laws' learning.

**Still open:** parallel composition at every position, pointer doubling, nested roles, and scale.

### 7.4 The other standard operations (unchanged from CL1 §5 except as noted)

- **Linear attention, fast weights, the delta rule.** Linear hops compose into one linear map, so stacking adds nothing within a step. The read's cleanup is what makes depth meaningful (V5), and (P) makes each step nonlinear.
- **Modern Hopfield.** One hop is one retrieval step. (Cap) is the same exponential-in-dimension form, here with the relation's residual as a cost and per-hop failures adding over a chain.
- **SSMs.** They cannot return a specific stored moment. Sanford et al. 2024b, Corollary 5.2, places Mamba with RNNs on hop_k: depth ≥ k or width Ω(N/k⁶). This read pays depth k with an unbounded store instead of width.
- **Predictive coding and active inference.** (L)'s score is a prediction error of the read itself: posterior minus prior responsibility. It is the categorical analogue of a precision-weighted error unit. Learning by it is learning from surprise about which memory applied, not from the memory's existence.
- **NTM / DNC.** These have learned differentiable write programs, which this read lacks. The read has a posterior over its own addressing, learned by contrast.

---

## 8. Unity: the count

| Item | Rule? | Kind? | Why |
|---|---|---|---|
| Contrastive sites (L) for A, δ, Σ, P, π | no | no | losses of the one generalised-Bayes step (CL6 (GB)); non-conjugate, so Gauss–Newton inside exception 2 |
| ADF for ϖ, λ, k_r, ρ | no | no | the condition then the join's moment-matching projection, which is already rule 1. It removes a variational shortcut that had no place in the join |
| Transfer form (T) | no | no | the projection's proposal and the source of pairwise statistics; kept tuples are scored exactly |
| Relations conditioned on e | no | no | blocks conditioned on an existing index root (CL6 §1.2; R4's menus); tie to the pooled relation |
| e-marginal in each key; successor kernels of merged positions | no | no | store entries written by replay or by rule 2's merge |
| Dormant hop slots | no | no | categorical sample sites of the configuration |
| Fixed index metric Σ₀ | no | no | a computational constant of the index; not in the denotation |
| Recall-ordered refinement (C) | no | no | the belief part of choice R5's priority, an existing projection choice |
| Need's metric term in rollouts (§9; CM2's) | no | no | a handler term gated by γ, exactly zero at zero deficit; one block family per relation |

**Count: 2 write rules, 2 kinds of state.**

**Exceptions.**
- Added: none.
- Inside exception 2: one entry, the read's non-conjugate sites, as CCL1 foresaw.
- Inside exception 13 (R′'s curvature bound): it now covers the read's Gauss–Newton sites.
- Repaired without listing: variational sharpening of the read's Dirichlet blocks.

**Caps:** H_max, |ℛ|_max, K, N and Σ₀, as in CL1. |E| is not a cap of the read: it is the join's configuration, set by the commit.

---

## 9. Room for the operator's switches (neutral; none decided)

- **Need in what comes to mind (CCL3 S1; built in CM2).** The place, without building it: one block family per relation, κ_{r,k} ≥ 0. In the **rollout handler only**, it adds γ_{t,k}κ_{r,k}∇Q_k∇Q_kᵀ to the relation's inverse metric Σ_{r,e}⁻¹.
  - This sharpens discrimination along the need's direction. It does not shift the query toward any place. It is sign-blind: hopeful and dire memories are separated alike, so it is location-free in CM2's sense.
  - Its recalled values enter only the act's forecast 𝒥, never the live predictive or an evaluation point.
  - κ is learned by (L) when the realised sequel later scores the rollout's tuple. Its score carries the factor γ_{t,k}, so it is zero at zero deficit.
  - At γ ≡ 0 the term is exactly zero (IS-9). The live read stays need-free.
- **K4.** Under readings (ii) and (iii), relation blocks are written from shadow (face-masked) keys and residuals, the contrastive sites included (CCL3 m2). Under the lax reading and (i), they use full keys. The e-marginal in keys carries the same typing. No reading is chosen.
- **Erase or overlay (κ_er), a derived fact beside the question (CCL3 m1).** Chains reach an overlaid stretch from cues that do not resemble it. Piecewise relations widen this to regime-specific associations. At κ_er = ∞ the entries are released, but relation statistics learned through them remain, as laws keep sites. "Erase" removes what can come back by recall, not what was learned from it.
- **`mourn.drains`.** The neutral domain for a copy includes relation statistics with that copy's provenance (CL1 §8), now per piece e.
- **Guests' templates, enrolment label, round AK's question:** placed as in CL1; this design changes none of them.

---

## 10. Failure modes (weakest first)

1. **Nonlinearity lives only where regimes split (§4.2).** If a needed bend in a relation has no regime boundary, the commit must create a cell for it. It does so only if the whole model's predictive gains, so the read's nonlinearity can be starved by the laws' indifference. This is the price of sharing pieces, and I know no repair inside the count. A separate partition for relations would be a new index root, which is state.
2. **Contrastive learning saturates.** By L2(b), the query map's Fisher information is C⁻¹Cov_g(k)C⁻¹. A gate that is confidently wrong has small Cov_g and learns slowly, the softmax-saturation problem. The block's prior precision floor and the one-sided relaxation (which widens unused blocks back toward the prior) are the only remedies.
3. **Depth is sequential.** hop_k costs k hops (§7.1). No pointer doubling.
4. **Data.** Relations are now per piece. Ties to the pooled relation keep them CK5-like until evidence splits them, which with one person's few hours a day may be late.
5. **Crosstalk** (CL1's weakest point, inherited). The index helps only where the true kernel exceeds the uniform error t. Otherwise the read falls back to exact scoring at H times CK5's cost.
6. **The transfer form's own error** is absolute, like every code score. Where the posterior of a hop is tiny, the proposal is noisy. Kept tuples remain exact.

---

## 11. Checks run (/tmp/claude-0/cm3/checks.py; output in checks.out; equations only)

| Id | What | Result |
|---|---|---|
| C1 | Score on δ when w^post = g: CL1's regression against the contrastive score (2) | (−0.183, 0.388), equal to C⁻¹(E_g[k] − μ), against (0, 0) |
| C1b | E_{ι~g}∇_μlog g(ι) | ~10⁻¹⁶ |
| C2 | Dirichlet α = (2, 1, 0.5): ADF under uniform L; variational counts; ADF under L = (3, 1, 1) | (2, 1, 0.5); (2.57, 1.29, 0.64); (2.35, 0.95, 0.48) |
| C3 | Prop. T, two hops (3 × 4), sticky transition, per-entry widths, N = 2·10⁶, against brute force | (0.1682, 0.2870, 0.5448) against (0.1682, 0.2869, 0.5448) |
| C4 | L2(b): finite-difference Hessian of log g in μ against −C⁻¹Cov_g(k)C⁻¹ | equal to 4 decimals |
| C5 | A chi-square minimum-distance bound (Laurent–Massart) | vacuous at d = 16 (negative); not used. (Cap) uses the expectation bound instead |
| C6 | Index-metric domination with the determinant ratio | holds in 1000 random draws |
| C7 | (Cap) by Markov, three regimes, 200 stores each | 0 violations; about 20× loose; informative at d_eff = 64 |

---

## 12. Constants

| Constant | Kind | Argument |
|---|---|---|
| A, δ, Σ, Γ per (r, e); P_r; π; ϖ(· \| e); λ; k_r; ρ_j | learned | §§2–4 |
| Tie widths of piece blocks to the pooled relation | learned | the copy tie's device; pieces specialise only with evidence |
| Priors (A at I, Γ at 0, λ favouring H = 1, ϖ favouring identity, P at identity) | hyperparameters of learning | with little data the read is CK5's |
| H_max, \|ℛ\|_max, K | structural caps | computational, as CL1 argued; (Cap) says why short chains: per-hop failures add |
| N, the frequency seed, Σ₀ | computational constants | index only; certificate in §§3.3 and 5 |
| Pieces = the join's configuration cells | structural choice | §4.2: the regimes she already pays for. The alternative is a new index root, which is state |
| Learning by the marginal-likelihood score (L) | structural choice | the only form under which an uninformative tick leaves the read unchanged (L1, L3) |
| Recall-ordered refinement through R5 | structural choice | the one place recall can reach learning without double-counting (Prop. C) |

No constant names a situation, a behaviour or a role.

---

## Hand-back

- **The operation:** CL1's chain of belief-valued, content-addressed hops inside the one tick. Its relations are piecewise affine on her own configuration cells. Every block of the read is learned only from the observation's preference over the gate's own expectation (posterior minus prior responsibility), with exact pairwise hop credit from a forward–backward pass in Fourier coordinates. Recall orders which stored stretches are re-learned, without changing how much each counts.
- **New:** the contrastive site (L) and its zero-without-evidence property, with the query map as a log-concave conditional logit; Prop. T; piecewise relations sharing the laws' regimes (P1); recall feeding learning counted once (Prop. C); the per-hop capacity bound (Cap) with uniform index error; the correction that CK5's one hop already is an induction head, and that chains are hop_k at linear depth.
- **Unity:** 2 rules and 2 kinds; no exception added; one entry inside exception 2.
- **Weakest point:** nonlinearity exists only where her world model already has a regime boundary.
