# CH2: The run-information ledger. One certainty state for the line, counted as the information that the filter she actually runs carries about each law, credited and valued by one formula

Designer CH2, round CH (a deepening round), 2026-12-14. Slot (00-brief.md, CH2 row): *one certainty ledger. Stored missing information (CG3's Cert, Louis) on the laws; a prediction-error certificate; window-sum clipping; one formula for both what she is credited with believing and what curiosity values; proved never to exceed the observed information, including when the hidden state is poorly seen (CCG1's ×30 counterexample); memoized variational inference cited.*

**Binding sources read.** Round CH's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); the summary, Report 83 and the open-questions list in report.md; CG3, CG2 and CG1 in full where they concern certainty, information, the act's information terms, the habit and replay; critic-CCG1.md (§1, §2, §3 Y1–Y5, §4–§6, §10–§11), critic-CCG2.md (findings 1–2, §2–§4, §8–§12), critic-CCG3.md (§1–§4, §8, §11–§13); CCG1's checks in /tmp/claude-0/ccg1/ (read, not modified). problem-internal-state-v2.md and constraints.md §1–3 bind as the CG hosts carry them; this design adds nothing to what the operation reads or writes.

**No validation was run.** No simulation of her, no scripted partner, gate or benchmark. Five checks of single equations (K1–K5, §15) in /tmp/claude-0/ch2/. Three web lookups to confirm bibliographic records (§16).

**Independence.** I read no other round-CH design.

---

## 0. The operation in one paragraph

The operation is the joined host of round CG (CG1's bank of causes with laws, CG6's diagram, CG3's places, store and replay, CG2's act), with **one** certainty state. Every belief the host holds about a slow quantity (a law, a row's rates, a loading, a command modulation, a content, a key) has two parts: a **mean**, which is the free energy's, and a **certified information**, which is the ledger's. The ledger is not a correction applied to the free energy's over-certain precision. It is a separate quantity, defined as the information about that block that the data carry **under the predictive model she actually runs** (the filter with its beam, floor, joint sweep and residual), cut at the stored stretch boundaries, discounted by the host's own forgetting, and marginalised over the other blocks she is also unsure of. It is built from three computations, each with a stated inequality:
- **awake, per tick, the prediction-error certificate**: the information of the best linear estimating function in her own prediction errors, 𝕀_t = Ψ̄_t S̄_t⁻¹ Ψ̄_tᵀ, where Ψ̄_t is the exact derivative of her predictive mean with respect to the block (a tangent of the filter run, restarted at every stored tag) and S̄_t her predictive covariance. By one Cauchy–Schwarz step it never exceeds the conditional Fisher information of the tick, for any predictive law, Gaussian or mixture (Prop. 1);
- **at a stretch's close and in replay, the stored observed information** I_e = −∇² log p̂(stretch | tag): computed by Louis's identity (complete minus missing) where the stretch's latent posterior is exact given the configuration path, and otherwise by Hessian–vector products of the run filter's own likelihood. Stored per stretch as the **missing information** M_e = C_e − I_e beside the complete-data statistics C_e the free energy uses, and replaced, never added, when the stretch is replayed (memoized; Hughes and Sudderth 2013);
- **one projection of the window sum**: the stored per-stretch informations are summed (with the host's discounts) before anything is clipped, and the sum is projected once onto each block's family, from below, and deflated by the cross-block coupling of its connected component.

Everything that uses certainty reads the ledger: the filter's predictive widths, the act's caution, the act's probing, the reads, the gates. **Curiosity values exactly what the awake ledger will credit**: a held command's preposterior information is the expectation, under that command, of the same per-tick certificate 𝕀 (Prop. 7). So she never values information she will not be credited with, and never is credited with information she could not have valued.

**The one-line form.**

  S_{t+1} = Φ_awake(S_t, o_{t+1}; u_t),  ℒ_{t+1} = ℒ_t ⊕ 𝕀_{t+1}(S_t, o_{t+1}),  u_t ~ p*(u | m_t, ℒ_t),   (O)
  at a tag or in replay of stretch e:  ℒ ← Π( ℒ_0 + Σ_{e′} 𝒟_{e′} I_{e′} ⊕ 𝕀_open ),

where m_t are the free energy's means, ℒ_t the ledger, ⊕ the addition of information in each block's own coordinates, Π the projection of §2.4, and p* the act of §5 reading the ledger's covariances. The theorem (Prop. 6): in every block, at every time, the certified information is at most the marginal information that the run model's block-cut, discounted likelihood carries about that block, pathwise on closed stretches and in conditional expectation on the open one; and in expectation it is at most the Fisher information.

---

## 0.1 Objection ledger

Every serious objection raised in round CG against my three parents is listed, with its answer. Objections that belong to another CH slot are still answered here, by adopting the critics' repair or by narrowing the claim, and the slot that develops it is named.

### Against CG1 (run-stable law bank)

| Critic and objection | Answer | Where |
|---|---|---|
| **CCG1 S1:** (CW) exceeds the Fisher information where the latent is poorly seen and weakly persistent (×30 at r = 100, ×290 at r = 1000, k = 0.5); Prop. I(b)'s Godambe step uses −m mᵀ as the sensitivity and ignores ∂m/∂K | **(CW) is retired.** Its regressor (the filtered mean at a scalar weight) is replaced by the full filter tangent Ψ̄ = ∂ŷ/∂K, which carries the ∂m/∂K term CG1 dropped. The certificate Ψ̄S̄⁻¹Ψ̄ᵀ is below the conditional Fisher information by Cauchy–Schwarz (Prop. 1), with no assumption on persistence or noise. K1 on CCG1's grid: ratio to Fisher 0.87–0.98, never above, including (0.5, 100) and (0.5, 1000). (CW)'s scatter (full residual moment) is kept for the noise scale Ψ | §2.1, Prop. 1, §6, K1 |
| **CCG1 S2 (and CCG2 S1):** Theorem R's forgetting parts are vacuous for the filter run (joint Birkhoff factor ≈ 1 − 10⁻⁴⁵); the template is Boyen–Koller plus network contraction | **Withdrawn for this host as claims; only R1 (boundedness by cascade) is kept,** with Boyen and Koller 1998/1999 and Russo, di Bernardo and Sontag 2013 cited as the template. The forgetting statements are CH3's slot (per-head metric, per-head floors, discarded mass). **The ledger needs no forgetting result:** its bound (Prop. 6) holds pathwise for whatever filter is run, because it is a statement about that filter's own likelihood, and tangents restart at every tag, so no tangent has to decay | §2.1, Prop. 6, §10 |
| **CCG2 S2 (also CG2 via m4):** rIDE fails the sharp null under her mixture beliefs (Miles 2203.00245) | Not decided here; CH6 owns the estimand. Both neutral repairs are recorded beside the switch: the node drawn from its habit law **given the configuration path**, or the **separable (edge) effect** (Stensrud et al. 2022). The ledger is estimand-agnostic: under whichever "off" form the operator means, the valued information Φ(u) is computed in that same rollout (§5.3) | §5.3, §14 |
| **CCG3 S1:** under strict K4 the node v is empty and "off" = "on", unsaid | Said, per reading, and in ledger terms: the three readings of strict K4 become three choices of which prediction-error coordinates and which tangent directions may earn credit (§5.4). Under readings (ii) and (iii) the v-columns earn no credit and stay at their zero-mean prior, the node is empty, and σ has no effect. Under (i) the node is lived. Decided under none | §5.4, §14 |

### Against CG2 (need-metric dual act)

| Critic and objection | Answer | Where |
|---|---|---|
| **CCG1 S1:** under the line's own forgetting, curiosity is never spent; the habit's spread ratchets toward the box | **Adopted CCG1's and CCG3's repair:** the habit write carries two open exponents, ϑ_N on the need-and-caution tilt and ϑ_V on the probing tilt. **Added from the ledger (information beside ϑ_V):** under a stationary forgetting factor γ_b and a Gaussian habit, the ledger gives curiosity's stationary floor in closed form, and the ratchet's speed: the habit variance grows by β_h(1 − ϑ_V)·c𝔊 n_c (1 − γ_b)²/κ′ per write, a constant, so at ϑ_V < 1 the spread grows linearly in variance until Y truncates it, at a rate set by the square of the forgetting rate. At ϑ_V = 1 there is no ratchet. Curiosity is spent down to that floor, not to zero (Prop. 9). CH5 develops the act | Prop. 9, §5.2 |
| **CCG1 S2:** the newborn result (null directional pull) needs Y symmetric about rest | Adopted CCG1's repair: Prop. 6(a) of CG2 is stated for ψ(Y) symmetric about ψ̄; otherwise the inward pull E_{p*}ψ − E_πψ = O(𝒱̄₀) is a **derived result**, with 𝒱̄₀ = ½Σ_b c_b tr(𝔊_bΣ⁰_b) read off the ledger at birth (prior only). CH5 derives it on her real range | §5.2 |
| **CCG2 S1:** probing and the dual split are older decision theory | Cited: Raiffa and Schlaifer 1961 (preposterior analysis), Chaloner and Verdinelli 1995 (linear-loss design), Frazier, Powell and Dayanik 2008 (knowledge gradient), Klenske and Hennig 2016 (dual control in approximate Bayesian RL), Tse and Bar-Shalom. Claimed here only: the **consistency of credit and value** as one formula with a proof (Prop. 7), which CCG2 found no prior statement of | §5.2, §8 |
| **CCG3 S1:** keeping the probing tilt in the habit write decides "yes" on part of the open question | Two open exponents (ϑ_N, ϑ_V), neither set. Prop. G′'s argument (curiosity writes self-limit; need writes do not) is kept as information, now with Prop. 9's correction that under forgetting it self-limits only to a floor | §5.2, §14 |

### Against CG3 (replayed clone law bank)

| Critic and objection | Answer | Where |
|---|---|---|
| **CCG1 S1:** replay re-credits the habit to hindsight features, attenuating its state-dependence and letting consequences shape it | **Adopted the repair:** each draw is stored with its **decision-time** features; the habit's regression statistics are excluded from replacement; replay may move a draw's place only through decision-time responsibilities recomputed under new parameters (still causal). Ledger reason: decision-time features are observed (D_t-measurable), so the habit block has no missing information; hindsight features would make its regressor latent | §5.1 |
| **CCG1 S2:** the 3.6 h is the per-head rate, not the joint message's | Restated: 3.6 h bounds only product-form differences per head; the joint rate is below 10⁻⁴⁰ per tick at the stated sizes. ε_min is not surfaced as "the message's longest memory". CH3's slot. The ledger does not use it | §10 |
| **CCG2 S1:** replace-not-add replay with structural moves scored by the global bound is memoized VB with birth and merge (Hughes and Sudderth 2013; Hughes, Stephenson and Sudderth 2015) | Cited. **The ledger is itself memoized:** per-stretch information summaries are cached and replaced on revisit, exactly as Hughes and Sudderth cache per-batch sufficient statistics. Claimed only what they do not have: stored observed (not complete) information per batch, the run-model reference, the window-sum projection and the consistency with the act | §2.3, §8 |
| **CCG3 S1:** the `seek.forecast` node is a split of a latent coordinate by an offline map C, undefined where C mixes | **Adopted the observed node** (CG1's v): his displayed output on her actuator coordinates, a lagged regressor of her laws and rows, defined whatever C is. For the ledger it is also the clean case: v is observed, so its columns carry no missing information from v itself; only the latent part of the regressor does | §5.3 |

### A new finding against CG3's (Cert), which CCG1 had passed

CG3's (Cert) clips **per stretch**: α_e = clip_{[0,1]} λ_min(C_e^{−1/2}(C_e − M_e)C_e^{−1/2}). Where a stretch's observed information is negative in some direction, α_e = 0 writes zero there, which is **more** than C_e − M_e. This is CCG1's per-tick finding one level up. K2 on the scalar law: 200-tick stretches have negative observed information in 27 %, 44 % and 36 % of stretches at (k, r) = (0.5, 10), (0.5, 100), (0.7, 100); per-stretch clipping over-credits by ×1.38, ×6.1 and ×2.5 against the summed observed information. **Repair (adopted here, §2.4): clip only the window sum.** (Cert) is correct whenever every stretch's C_e − M_e is positive semidefinite, which is why CCG1's checks passed; it is not correct in the poorly seen regime the slot names.

### Minors, answered in place
- **CCG1 m2 on CG3** (missing information needs the smoother's cross-tick covariances; banded truncation safe only if it over-states M): no truncation. M_e is computed exactly (Louis with full cross-covariances, or Hessian–vector products of the run likelihood, §2.3) and stored low-rank **plus a bound on the remainder**, which over-states M (Prop. 4(c)).
- **CCG1 m1 on CG2** ((FI)'s Loewner proof ignores ∂x̂/∂K): (FI) is retired; Prop. 1 is the proof CCG1 asked for (against the prediction-error increment), and it is less conservative than (FI) by ×1–×100 (K1 against CCG1's Q2 table).
- **CCG1 m5 on CG2** (ϱ by running ratio can exceed the per-tick value early): the running ratio is dropped. Latent indicators are credited by the same tangent certificate, per tick; CG2's ϱ is recovered as the exact Fisher value of an isolated event, used only at closure.
- **CCG1 m4 on CG2** (the budget ignores growth of 𝔊): stated; Prop. 9 bounds with sup 𝔊 (CG2 Prop. 4(c)), and "nothing else can renew it" is dropped.
- **CCG1 m2 on CG1** (Godambe and Fisher are expected informations): Prop. 6 states each bound in its measure: pathwise against observed information on closed stretches, in conditional expectation on the open one, in expectation against Fisher.
- **CG1 §3.3's allocation caveat** (a single item's share can exceed its own observed information under assignment uncertainty): repaired by the cross-block deflation (§2.5), which marginalises each item over its co-supported neighbours.
- **CCG2 m1 on CG1** ((CW) is a tempered posterior): cited (Grünwald 2012; Grünwald and van Ommen 2017; Bissiri, Holmes and Walker 2016). The ledger's discounts are tempering too (§2.6).
- **CCG3 §8.2** (three readings of strict K4): §5.4.

---

## 1. Objects

### 1.1 Blocks

The host's slow quantities are grouped into **ledger blocks** b, each a conjugate (or Gaussian-approximated) family with natural coordinates and an information map in those coordinates:

| Block | Coordinates | Family information |
|---|---|---|
| law of item ι (MNIW): K_ι with her command columns, his-node (v) columns, drift | vec K | E ⊗ Σ⁻¹ |
| law noise Σ_ι | log-det / IW scale | IW shape ν |
| content θ̄_ι, offsets δ_{c,ι} | θ | precision matrix |
| row rates λ_{ss′} | log λ | Gamma shape a |
| loadings φ_{ss′} | logit φ | Beta counts (via trigamma sum) |
| command modulation η_{ss′} (and his-node modulation) | η | precision matrix |
| keys, context stickiness and counts, appraisal regression R_A | as in the host | their families |

The habit is **not** a ledger block: it is a regression of her own draws on decision-time features, which are observed, so its complete-data information is its observed information (§5.1).

### 1.2 The run predictive

At tick t, the filter actually run (CG1's floored beam over joint tuples with the residual atom, CG3's contexts, the per-item Kalman parts with expected assignment weights, IMM mixing with CG5's guard) outputs a predictive law for the next world-caused observation:

  p̂_θ(o_t | D_{t−1}, u_{t−1}) = Σ_{κ ∈ B_t ∪ {ρ}} w_κ(θ) 𝒩(ŷ_κ(θ), S_κ(θ)),   (P)

with first two moments ŷ̄_t(θ) and S̄_t(θ) (the mixture's mean and total covariance, between-configuration spread included). Here θ collects every block. A product of causal conditionals is a joint density, so **the filter she runs is itself a statistical model of her data**, p̂_θ(o_{t₀:t₁} | tag) = Π_t p̂_θ(o_t | D_{t−1}). This is the model whose information the ledger counts. It equals the ideal generative model's predictive where the filter is exact (one item, assignment certain, linear-Gaussian law: CCG1's counterexample case), and is otherwise the model she can actually use.

Only world-caused coordinates 𝒱 ∖ 𝒱_u enter o (CF6's cut; her commands and words are inputs, never evidence).

### 1.3 Tangents

For a block b in the support of the open stretch, the filter's state carries its exact forward-mode derivative ∂(filter state)/∂θ_b: per beam configuration, ∂m_κ/∂θ_b, ∂P_κ/∂θ_b and ∂log w_κ/∂θ_b. From them,

  Ψ̄_{b,t} = ∂ŷ̄_t/∂θ_b (a p_b × d_o matrix),  ∂S̄_t/∂θ_b.

**Tangents restart at zero at every stored tag.** That is exact for the block-cut likelihood (the tag is conditioned on, as in CG3's (F)), and it is what keeps the tangent's support and memory bounded: only blocks touched within the open stretch carry tangents. Beam selection is piecewise constant in θ; derivatives are taken at fixed selection (almost-everywhere derivatives of the likelihood actually run).

**Why the full tangent and nothing less.** In the scalar law ŷ_{t+1} = k·m_t, the tangent is m_t + k·∂m_t/∂k. CG1's (CW) and CCF1's E[x]E[x]ᵀ used the first term only and over-credited by ×30; the second term is what makes the estimating function's sensitivity right (CCG1 Y1). Any truncation of the tangent voids Prop. 1 (§11 item 2).

### 1.4 The store and the ledger state

The store is CG3's: stretches e = [t₀, t₁] of ≤ L ticks, never spanning off-time, each with its tag. Each stretch additionally keeps, per block b it touched:
- C_{e,b}: the complete-data information the free energy's conjugate update added (already implicit in CG3's statistics Δ_e);
- M_{e,b} = C_{e,b} − I_{e,b}: the **missing information**, stored as top-k eigenpairs plus an upper bound μ_{e,b} on the remaining eigenvalues (§2.3);
- the cross-block entries I_{e,bb′} for co-supported pairs, in the same low-rank form.

The ledger state ℒ holds, per block, the discounted window sum T_b = ℐ_{0,b} + Σ_{e ∈ store} 𝒟_e(I_{e,b}) + 𝒟(I_past,b) + Σ_{τ ∈ open} 𝕀_{b,τ}, the cross terms for the co-support graph, and the certified information ℐ^cert_b = Π_b(T) (§2.4–2.5). A stretch leaving the store folds its I_e into I_past, as CG3 folds Δ_e into Δ_past.

---

## 2. The ledger

### 2.1 The awake certificate (prediction-error, first order)

At each tick, for each block in the open stretch's support,

  𝕀_{b,t} = Ψ̄_{b,t} S̄_t⁻¹ Ψ̄_{b,t}ᵀ,   𝕀_{bb′,t} = Ψ̄_{b,t} S̄_t⁻¹ Ψ̄_{b′,t}ᵀ.   (PE)

This is the information of the optimal linear martingale estimating function in her prediction errors e_t = o_t − ŷ̄_t (Godambe 1985; Heyde 1997; in the identification literature the recursive prediction-error increment, Ljung and Söderström 1983). It is computed per tick from quantities the filter and its tangent already hold. It is credited to the open stretch.

**Second order, where cheap.** On low-dimensional channels the moment vector can include the centred squares, h_t = (e_t, vech(e_te_tᵀ − S̄_t)):

  𝕀^{(2)}_{b,t} = Γ_{b,t} Var(h_t)⁻¹ Γ_{b,t}ᵀ,  Γ_{b,t} = [Ψ̄_{b,t}, ∂vech S̄_t/∂θ_b],   (PE2)

with Var(h_t) from the mixture's third and fourth moments (closed form for a Gaussian mixture). For a Gaussian predictive this is exactly the conditional Fisher information Ψ̄S⁻¹Ψ̄ᵀ + ½[tr(S⁻¹∂_iS S⁻¹∂_jS)] (K3); for a mixture it is below it (Prop. 1). (PE2) is used where d_o(d_o + 1)/2 is small (per-head emission coordinates of low dimension); (PE) everywhere.

### 2.2 Why the certificate needs nothing about the latent posterior

(PE) does not use the free energy's posterior over latents at all, so it cannot inherit the structured mean field's under-dispersion, the beam's truncation or the residual's ad hoc emission as over-certainty: all of them are inside p̂, and p̂'s own S̄ carries every source of spread the filter knows of (within-configuration covariance, between-configuration spread of means, the residual atom). Where configurations are ambiguous, S̄ includes their spread and Ψ̄ averages their sensitivities, so ambiguity deflates credit automatically; CG2's ϱ is not needed as a separate rule.

### 2.3 The stored observed information (closure and replay)

When stretch e closes, and whenever replay revisits it, its observed information under the run model at the current means θ̄ is computed:

  I_e(θ̄) = −∇²_θ log p̂_θ(o_e | tag_e) |_{θ̄}.   (OI)

Two routes, the same quantity:
- **Louis's route (laws, contents, where the latent posterior is exact given the configuration path).** I_e = C_e − M_e with M_e = Var[Σ_{t∈e} s_t | o_e], s_t the complete-data score (for a law: Σ⁻¹(z′_t − Kx_t)x_tᵀ, weighted), under the exact Kalman smoother with its full cross-tick covariances, by Isserlis' fourth moments (Louis 1982; Orchard and Woodbury 1972; for linear dynamic systems, Segal and Weinstein 1989). K5 checks that on one stretch this equals the forward predictive's −∂² (27.09 against 27.15, Monte-Carlo error), against a complete-data 174.8.
- **The general route.** Hessian–vector products of log p̂ over the stretch by forward-over-reverse differentiation; the reverse pass is the run filter's own smoother. Lanczos on C_e^{−1/2}(·)C_e^{−1/2} gives the top-k eigenpairs of M_e = C_e − I_e and a bound on the rest (≈ 20–30 products per block).

Stored: M_{e,b} as U Λ Uᵀ + μ_{e,b}(I − UUᵀ) in the C_e-whitened coordinates, with μ_{e,b} ≥ the (k+1)-th eigenvalue (from Lanczos' interlacing bound). This **over-states** M, so it under-states I (Prop. 4(c)).

**In replay** (CG3's Φ_replay): the stretch's statistics Δ_e and its C_e are replaced by hindsight statistics, as in CG3; I_e is recomputed at the new means and replaces the old one. This is memoized bookkeeping (Hughes and Sudderth 2013, 2015) applied to information as well as to sufficient statistics: cached per-batch summaries, subtracted and re-added on each visit, never accumulated twice.

**Hindsight earns no certainty.** I_e is a property of the cut likelihood at θ̄. It does not depend on which posterior over latents the replay sweep reaches. So replay raises certified information only by (i) moving θ̄ to where the likelihood is more curved, (ii) structural moves that change the model, and (iii) replacing the open stretch's (PE) credit by its (OI) at close, which is larger in expectation by the variance term (Prop. 3). This corrects CG3 Prop. 4(b) ("hindsight sharpens q_e, lowers M_e, so certified may rise"): that rise was a property of measuring M under an approximate posterior, not of the data.

### 2.4 The window-sum projection

Per block, form the discounted sum T_b of §1.4 **before any clipping**. Then

  ℐ^cert_b = Π_b(T_b) := the member of b's family with the largest log-determinant among those whose information is ⪯ T_b and ⪯ ℐ_{0,b} + Σ𝒟C (the free energy's own).   (Π)

Closed forms:
- **scalar families** (Gamma shape, IW shape, a Beta's count total): the largest shape whose information is ≤ the scalar T_b;
- **Kronecker families** (a law's E ⊗ Σ⁻¹): the fallback E^cert = E₀ + α_b E_data with α_b = min(1, λ_min((E_data ⊗ Σ⁻¹)^{−1/2}(T_b − ℐ₀)(E_data ⊗ Σ⁻¹)^{−1/2})); when α_b < 0 is required, the log-det-maximal E^cert ≻ 0 with E^cert ⊗ Σ⁻¹ ⪯ T_b, a small semidefinite program in d_in × d_in, run in replay only;
- **Gaussian blocks** (contents, η): Π is the identity (any positive definite precision is in the family).

**Why the sum.** Observed information per tick, and per stretch, is often indefinite in a poorly seen regime (K2: 27–44 % of 200-tick stretches). Their sum over the record is positive at the posterior mode (second-order condition of the mode of the cut, tempered posterior, Prop. 4(a)). Clipping each window first adds information wherever a window was negative; clipping the sum adds none (Prop. 4(b)).

**Early life.** If T_b is not positive definite (the means are not yet at a mode), the ledger keeps its previous ℐ^cert_b and does not certify new information in that block until it is; this is the one place a hold is used.

### 2.5 The cross-block deflation

Mean-field posteriors are over-certain across blocks as well as across latents: the information about b with the other blocks unknown is the Schur complement of the joint information, not its diagonal block (K4: in random instances the diagonal block over-states the Schur complement by a median factor of 2, worst case 1/0.0008). The ledger therefore keeps the cross terms I_{e,bb′} for **co-supported** blocks (two items that were both in the beam's configurations at the same ticks; an item and the row that leads to its place; a law and the content of the same item) and, per connected component 𝒞 of that co-support graph, computes

  δ_𝒞 = 1 − λ_min(D_𝒞^{−1/2} T_𝒞 D_𝒞^{−1/2}),  D_𝒞 = blockdiag(T_bb)_{b∈𝒞},   ℐ^cert_b = Π_b((1 − δ_𝒞) T_bb).   (D)

Then (1 − δ_𝒞)T_bb ⪯ Schur_b(T_𝒞) (Prop. 5). Blocks in different components have zero cross information by construction (they never shared a tick), so the component is closed and the bound is exact for it. δ_𝒞 is one Lanczos run on a sparse matrix per component, in replay.

### 2.6 Forgetting and tempering

The host forgets: law and row statistics are discounted toward thinned targets, gates refresh. 𝒟_e applies the **same** discount to I_e that the free energy applies to C_e. A discounted sum Σ_e γ_e I_e is the observed information of the tempered likelihood Π_e p̂(o_e | tag_e)^{γ_e} (Grünwald's SafeBayes; Bissiri, Holmes and Walker 2016), which is the reference once she has chosen to forget. Forgetting therefore never raises the ledger above its reference; it lowers the reference.

### 2.7 The world check

Props. 1–6 hold **in her model's measure**. If her run predictive is over-confident about the world (a narrow beam, an S̄ too small), the certificate over-credits relative to the world, since Ψ̄S̄⁻¹Ψ̄ᵀ grows as S̄ shrinks. The ledger guards this with the one-sided Godambe sandwich (Huber 1967; White 1982; Godambe 1960): per block, the realised outer product of the per-tick quasi-scores V̂_b = Σ_t Ψ̄_{b,t}S̄_t⁻¹e_te_tᵀS̄_t⁻¹Ψ̄_{b,t}ᵀ (discounted like T_b, shrunk toward the credited Ĥ_b = Σ𝕀_b by a conjugate prior) gives

  ρ_b = min(1, 1/λ_max(Ĥ_b^{−1/2}V̂_bĤ_b^{−1/2})),  ℐ^cert_b ← ρ_b·ℐ^cert_b.   (W)

Under a correct predictive E[V̂] = E[Ĥ] and ρ → 1; under an over-confident one, ρ < 1 deflates. ρ is only ever a deflation, so noise in V̂ biases toward less certainty, which is the stated direction. This replaces CG2's calibration slope c_k for the ledger's purpose; CG2's slope stays as a multiplier on value (§5.2).

---

## 3. The operation, tick by tick

**Awake tick (t − 1 → t).** The host's predict, select on the beam using **certified** widths (the matrix-t predictive of each law at ℐ^cert), update on world-caused coordinates, test. Then:
1. propagate the tangents of every block in the open stretch's support through the same predict–update;
2. form ŷ̄_t, S̄_t, Ψ̄_{b,t} (and ∂S̄_t where (PE2) is used) and add 𝕀_{b,t}, 𝕀_{bb′,t} to the open stretch;
3. ℐ^cert for blocks touched this tick ← Π_b(T_b with the open credit), with the component's last δ_𝒞 and ρ_b (refreshed at close).

**Close (a tag).** Compute (OI) for the stretch at the current means, store M_e and the cross terms, remove the open stretch's (PE) credit and add (OI) in its place, recompute δ_𝒞 for touched components, refresh ρ_b, restart tangents at zero.

**Replay (CG3's Φ_replay(e)).** Re-smooth, replace Δ_e (statistics) and C_e, step parameters (CG3 Props. 2–3), then recompute I_e at the new means and replace it, re-project. Structural moves (split, merge) carry I_e with their statistics: a split divides a place's information by the same relabelling map (a deterministic map of paths, so the cut likelihood's Hessian transforms exactly); a merge sums. Re-entry (the open stretch replayed last) recomputes only the open stretch's (PE) credit from the replayed forward pass.

**Every consumer reads ℒ.** The select step's predictive widths, the act's caution V^par and probing ΔΣ (§5.2), the reads (CG3 Prop. 8's "how sure of how much" is tr(Ω Cov^cert)), the gate thresholds, and the habit's self-read where it uses law uncertainty. The free energy's internal precision is used only inside its own E-step, as in CG3.

---

## 4. Derivations

### Prop. 1 (the certificate never exceeds the conditional information, for any predictive law)

Let p_θ(y) be any density with finite second moments, score g = ∇_θ log p_θ(y), and let h(y, θ) be any vector of functions with E_θ[h] = 0 for all θ in a neighbourhood. Then
- Cov(g, h) = −E[∇_θ h] (differentiate E_θ[h] = 0 under the integral);
- for h = e = y − ŷ̄(θ): Cov(g, e) = Ψ̄ := ∇_θŷ̄; for h = vech(eeᵀ − S̄): Cov(g, h) = ∇_θ vech S̄ (the cross term vanishes because E[e] = 0);
- the joint covariance of (g, h) is positive semidefinite, so Var(g) ⪰ Cov(g, h)Var(h)⁻¹Cov(h, g).

With p_θ the run predictive (P) at tick t given D_{t−1}, Var(g) is the conditional Fisher information J_t of the tick. Hence **Ψ̄S̄⁻¹Ψ̄ᵀ ⪯ 𝕀^{(2)} ⪯ J_t**, for a Gaussian, a Gaussian mixture, or the residual-augmented beam predictive alike. For a Gaussian predictive 𝕀^{(2)} = J_t. ∎

K3: over 300 random two-component mixtures with θ in the weight, the means and one variance, max 𝕀/J = 0.9997 and max 𝕀^{(2)}/J = 0.9999; for a Gaussian with θ-dependent variance 𝕀 = 0.411, 𝕀^{(2)} = J = 0.591.

*Where CG1's argument went wrong, in this language:* CG1 used h = (m′ − Km)mᵀ with sensitivity −m mᵀ. The true sensitivity is −m ψᵀ with ψ the full tangent (CCG1 Y1). Prop. 1 uses the true sensitivity by construction, because Ψ̄ is the derivative of the predictive mean the filter actually emits.

### Prop. 2 (pathwise against the conditional information; in expectation against Fisher)

Summing Prop. 1 over the open stretch, Σ_τ 𝕀_τ ⪯ Σ_τ J_τ =: 𝒥_open, the predictable compensator of the observed information (Hall and Heyde 1980; Barndorff-Nielsen and Sørensen 1994). Pathwise, every realisation. The observed information I_open = Σ_τ(−∇²ℓ_τ) differs from 𝒥_open by a martingale N with E[N_τ | D_{τ−1}] = 0, and I/𝒥 → 1 almost surely under the usual regularity. In expectation, E[Σ𝕀] ⪯ E[I_open] = the Fisher information of the stretch.

K1 (CCG1's grid, exact tangents, 4·10⁵ ticks):

| (k, q, r) | Fisher (Whittle) | complete | CG1 (CW) | CG2 (FI) | **(PE)** | **(PE2) = J** |
|---|---|---|---|---|---|---|
| 0.5, 0.5, 1 | 0.4019 | 1.33 | 0.496 | 0.185 | **0.3690** | 0.4026 |
| 0.5, 0.5, 10 | 0.02176 | 1.33 | 0.082 | 0.0050 | **0.01900** | 0.02173 |
| 0.5, 0.5, 100 | 0.000292 | 1.33 | 0.0088 | 0.00006 | **0.000253** | 0.000291 |
| 0.5, 0.5, 1000 | 3.0·10⁻⁶ | 1.33 | ×290 | — | **0.87 × F** | 1.00 × F |
| 0.7, 1, 100 | 0.01179 | 1.96 | 0.037 | 0.0007 | **0.01068** | 0.01189 |
| 0.9, 1, 100 | 0.9312 | 5.26 | 0.224 | 0.0096 | **0.8887** | 0.9293 |

(CW), (FI) and complete columns are CCG1's (Q2, Y1). (PE)/Fisher lies in 0.87–0.98 over all twelve settings; (PE2)/Fisher in 0.995–1.009, i.e. equal within Monte-Carlo error, as Prop. 1 predicts for a Gaussian predictive. **The ×30 and ×290 cells are below Fisher by 13 %.** (FI), which was conservative, under-credited the same cells by ×5–×100; (PE) loses at most 13 %.

### Prop. 3 (closure is exact, and the upgrade is unbiased)

- (a) Under the block-cut likelihood at θ̄, (OI) is the stretch's observed information. Where the stretch's latent posterior is exact given its configuration path (a single law item with known assignment, or a Gaussian-sum smoother without merging), Louis's identity gives (OI) = C_e − M_e with M_e the smoother's score covariance (Louis 1982); K5 checks the identity on one stretch.
- (b) Replacing the open (PE) credit by (OI) at close changes the ledger by I_e − Σ_{τ∈e}𝕀_τ, whose conditional expectation at the stretch's start is Σ E[J_τ − 𝕀_τ] ⪰ 0: the variance part of the information (½tr(S⁻¹∂S S⁻¹∂S) for a Gaussian predictive, 2–13 % in K1) plus the between-configuration part (PE) gave up. So the closure upgrade is non-negative in expectation, and never above the stretch's observed information pathwise.

### Prop. 4 (window-sum projection: necessary and sufficient)

- (a) At a local mode θ̂ of the tempered, cut posterior, ℐ₀ + Σ_e𝒟_e I_e(θ̂) ⪰ 0 (second-order necessary condition). So T_b is positive semidefinite at the mode, and Π_b(T_b) ⪯ T_b is attainable in each family (for Kronecker families with α < 0 by the SDP).
- (b) Π applied to a sum is below the sum. Clipping each window first, Σ_e max(I_e, 0), is ⪰ Σ_e I_e with strict excess in every direction where some window was negative. K2: the excess is ×1.38, ×6.1 and ×2.5 at (0.5, 10), (0.5, 100), (0.7, 100). That applies to CG5's per-tick clip (CCG1) and to CG3's per-stretch α_e (this design's finding).
- (c) Low-rank storage. If M̃_e = UΛUᵀ + μ(I − UUᵀ) with μ ≥ λ_{k+1}(M_e), then M̃_e ⪰ M_e, so C_e − M̃_e ⪯ I_e: storage error only lowers the ledger.

### Prop. 5 (the cross-block deflation is a valid marginalisation)

If T ⪰ (1 − δ)D with D block-diagonal and positive definite, then T⁻¹ ⪯ D⁻¹/(1 − δ), so the marginal covariance (T⁻¹)_bb ⪯ T_bb⁻¹/(1 − δ), so the marginal information Schur_b(T) = ((T⁻¹)_bb)⁻¹ ⪰ (1 − δ)T_bb. With δ = 1 − λ_min(D^{−1/2}TD^{−1/2}) the premise holds by definition. And Schur_b ⪯ T_bb always. ∎ K4: no violation in 2000 random instances.

### Prop. 6 (the ledger theorem)

For every block b and every time t, with θ̄_t the means and 𝒞 ∋ b its co-support component,

  ℐ^cert_{b,t} ⪯ Schur_b( ℐ₀ + Σ_{closed e} 𝒟_e I_e(θ̄_t) + Σ_{τ∈open} 𝒥_τ ),

where the closed-stretch part is pathwise observed information of the run model's cut, tempered likelihood, and the open part is its conditional information (Prop. 2). In expectation the right side is the Fisher information of that likelihood. With (W), the same holds with ℐ^cert further multiplied by ρ_b ≤ 1, which bounds it, in the world's measure, by the Godambe information of her quasi-score to the extent V̂ estimates its variability.

*Proof.* Props. 1–2 bound the open part; Prop. 3(a) makes the closed part exact; Prop. 4(c) makes storage conservative; Prop. 4(b) makes the projection conservative; Prop. 5 makes the deflation a valid marginalisation; §2.6 makes the discount a change of reference, not an addition. Each step is ⪯. ∎

**What is claimed, exactly.** Never more certain about a block than the data carry about it under the model she runs, marginalised over what else she does not know, after her own forgetting. **What is not claimed:** that the means are unbiased (structured mean field and the beam can bias them; the ledger certifies spread, not location); and that the run model carries as much information as the ideal model would (a cruder filter carries less, and she is then, correctly, less sure).

### Prop. 7 (one formula: curiosity values exactly what the awake ledger credits)

Let a command u be held for T_c ~ Exp(λ_c) from decision time t_c. CG2's probing term values the preposterior reduction of each block's covariance, ΔΣ_b(u) = Σ_b − (Σ_b⁻¹ + Φ_b(u))⁻¹ with Σ_b = (ℐ^cert_b)⁻¹. Define

  Φ_b(u) = E_{do(u)} [ Σ_{τ=t_c+1}^{t_c+T_c} 𝕀_{b,τ} | D_{t_c} ],   (V-PE)

the expected (PE) certificate over the hold, under her own predictive with u held, with tangents and predictive moments propagated by the same filter in the act's moment closure. Then:
- **(a) credited = valued, in expectation.** For every u, the expected ledger increment over the hold, given D_{t_c} and do(u), equals Φ_b(u). This is an identity, since the awake ledger adds exactly 𝕀_{b,τ} at each τ.
- **(b) valued ⪯ eventually credited.** After close the credit becomes (OI), whose expectation is ⪰ the (PE) credit (Prop. 3(b)). So curiosity never values information that will not be credited.
- **(c) valued ⪯ Fisher.** By Prop. 2.
- **(d) the same certified Σ_b** enters caution (V^par from ℐ^cert), probing, and the select step's widths. So one ledger is both what she believes and what her curiosity weighs.

*Computing (V-PE).* Under do(u), the pair (filtered state, tangent) evolves by a linear recursion driven by innovations with covariance S̄. Its second moments over the hold follow a Lyapunov recursion of the augmented system, so E[Ψ̄S̄⁻¹Ψ̄ᵀ] is exact under the act's moment closure. A cheap form holds the tangent's second moment at its running value; that is an approximation, and (a) is then approximate (§11 item 6).

*What (V-PE) does that CG2's Φ did:* E[x̂x̂ᵀ] in CG2 is the first term of the tangent; (V-PE) has both terms. It keeps CG2's three properties (unseen spread earns nothing, because S̄ rises with it; ambiguity she would create earns less, because S̄ includes the between-configuration spread and Ψ̄ averages; seen excitation is credited) and adds the one CG2 lacked: it is the information that will be credited, not a lower bound of unknown slack (×0.01 at (0.9, 100) for (FI) against 0.95 here).

### Prop. 8 (hindsight earns no certainty; replay still can)

Under replay of stretch e at fixed θ̄ and fixed structure, I_e is unchanged, whatever posterior over latents the sweep reaches (Prop. 3(a): it is a property of the likelihood). The certified information therefore changes in replay only through θ̄, structure, and the close upgrade. Corollary: a stretch replayed k times contributes its information once (memoized), and Dyna-style re-adding would multiply it by (1 + k), as CG3 Prop. 4(c) said; and generative replay of fictive data adds nothing because fictive data are not in any stretch's likelihood.

### Prop. 9 (curiosity under forgetting: the floor and the ratchet, as information beside ϑ_V)

Take one command column with ledger information ℐ_b, a stationary discount γ_b toward the prior, and a habit with centred command x ~ 𝒩(0, s²). The ledger credits a stationary ī_b = κ′s² per tick (κ′ the per-unit-command certificate). Then:
- **(a) the floor.** ℐ*_b = ℐ_{0,b} + κ′s²/(1 − γ_b), Σ*_b = 1/ℐ*_b ≈ (1 − γ_b)/(κ′s²) for large s. Curiosity at stationarity is 𝒱*(x) ≈ ½c𝔊Σ*²n_cκ′x² > 0: spent down to a floor set by the forgetting rate, never to zero while γ_b < 1 (CCG1's S1, now quantified).
- **(b) the ratchet.** A habit written at the curiosity-tilted draw with exponent ϑ_V moves its variance toward s²/(1 − 2as²) with a = ½c𝔊n_c(1 − γ_b)²/(κ′s⁴). For 2as² ≪ 1 the increment is 2as⁴ = c𝔊n_c(1 − γ_b)²/κ′, independent of s. So with habit learning rate β_h, the variance grows by β_h(1 − ϑ_V)c𝔊n_c(1 − γ_b)²/κ′ per write: linearly, until Y truncates it. At ϑ_V = 1 it does not grow. The speed is the square of the forgetting rate, so it is slow wherever forgetting is slow, and never zero.
- **(c)** With CG2 Prop. 4(c) (𝔊 saturates in leverage), the lifetime budget is bounded by sup𝔊 times initial ignorance, births and forgetting regrowth; CCG1 m4's "growth of 𝔊" is inside sup𝔊.

This is a scalar, Gaussian, small-step derivation, stated as such. It is information beside the open exponent, not a choice of it.

---

## 5. On the joined host: habit, act, node, K4

### 5.1 The habit (CG3 S1 repaired)

Each draw u_t is stored with its decision-time features f_t^{dec} (computed from D_t). The habit's regression statistics are written once, awake, at weight

  w_t = (Z_N e^{(𝒥+𝒞)(u_t)})^{ϑ_N} · (Z_𝒱 e^{−𝒱(u_t)})^{ϑ_V},  ϑ_N, ϑ_V ∈ [0, 1] both open,   (W2)

and are **excluded from replay's replacement**. Replay may move the credit of a draw between places only through the decision-time place posterior p(place_t | D_t) recomputed under new parameters, which is still causal (CCG1 Y3). The habit's regressors are observed, so its block has no missing information and needs no ledger correction; it is the one learned quantity whose complete-data and observed information coincide by construction.

### 5.2 The act

CG2's act on the host, with every uncertainty read from the ledger:

  p*_t(u) ∝ π^{(ϑ_N, ϑ_V)}_{hab}(u | f_t^{dec}) · exp(−𝒥^σ_t(u) − 𝒞^σ_t(u) + 𝒱^σ_t(u)),

with 𝒞 from the certified law covariances, 𝒱 = ½Σ_b c_b tr(𝔊_bΔΣ_b(u)) with Φ_b(u) from (V-PE), and c_b CG2's realised-progress calibration (a multiplier of value only). Cited (CCG2 S1): Raiffa and Schlaifer 1961; Chaloner and Verdinelli 1995; Frazier, Powell and Dayanik 2008; Klenske and Hennig 2016; Tse and Bar-Shalom 1973; Bar-Shalom and Tse 1976; Åström and Helmersson 1986 for the cautious turn-off. The newborn (CCG1 S2 on CG2): CG2 Prop. 6(a) holds for ψ(Y) symmetric about ψ̄; on her real range (activations bounded below at rest) the even tilt e^{𝒱−𝒞} shifts the mean inward by O(𝒱̄₀), 𝒱̄₀ = ½Σ_b c_b tr(𝔊_bΣ⁰_b), a derived result. CH5 owns its full derivation on her real command range.

### 5.3 His node and `seek.forecast`

The node is CG1's observed v: his displayed output on her actuator coordinates, a lagged regressor of laws and rows from a zero-mean prior (CCG3 S1 on CG3 repaired). v is observed, so the v-columns' certificate has missing information only from the latent part of the regressor ([z; 1] ⊗ [1; ψ(u) − ψ̄; ψ(v) − ψ̄^v]).

Under σ = "on", (V-PE) is computed in the do(u) rollout. Under σ = "off", in the rollout of whichever "off" estimand the operator means; the critics have recorded three (marginal randomised interventional; given the configuration path; separable/edge, which passes the sharp null), and CH6 develops them. The ledger does not choose: valued information is the expected credit **in the world the act imagines**. Under "off", a command earns no value for what his response to it would teach her, because in that rollout his node does not depend on her command.

### 5.4 The three readings of strict K4, in ledger terms

Prop. 1 holds for **any** subvector of h and any subset of tangent directions, because dropping moments or directions can only lower Cov(g, h)Var(h)⁻¹Cov(h, g). So each reading of strict K4 is a choice of what may earn credit, and every choice stays conservative:

| Reading (CCG3 §8.2) | What may earn credit | Consequence |
|---|---|---|
| (i) target only | prediction errors on her own coordinates only (his-face coordinates removed from e); his face may sit in regressors (v-columns earn credit from errors on her body) | the node is lived; σ matters |
| (ii) any write | as (i), and v-columns earn no credit (their tangent directions are dropped); they stay at the zero-mean prior | the node is empty; σ has no effect (IDE = TE) |
| (iii) original K4 | as (ii), and tangents must be computed in a learning-sector filter that does not read his face (CB's two-sector note) | as (ii), and certainty about her own laws loses whatever his face resolved about her latent state |

None is decided. The ledger makes each reading's cost visible as a number: the information lost in each block.

---

## 6. What the ledger replaces

| Rule (round CG) | Status here | Why |
|---|---|---|
| CG1 (CW), scalar ω on filtered-mean regressor | retired | above Fisher by ×30–×290 (CCG1 Q2); wrong sensitivity |
| CG2 (FI), Kronecker κ on x̂ | retired | conservative by ×2–×100, so probing undervalued; proof incomplete (CCG1 m1) |
| CG2 ϱ running ratio | retired | plug-in bias (CCG1 m5); subsumed by (PE) |
| CG3 (Cert), per-stretch α | **kept in structure** (stored missing information, replaced in replay); clipping moved to the window sum | anti-conservative per stretch (K2) |
| CG5 per-tick Louis, clipped | retired | anti-conservative per tick (CCG1 Q4) |
| CG4 IOR on command routes | **admitted** as a second certificate for command columns | exact Godambe information with an observed instrument; per block the ledger takes the larger-log-det of the two valid lower bounds (never their sum: same data) |

---

## 7. Constants by class

| Constant | Class | Note |
|---|---|---|
| the means θ̄ | learned (the free energy's) | not the ledger's |
| ℐ^cert, T, M_e, I_e, δ_𝒞, tangents | computed | no parameters |
| ρ_b (world check) | estimated (conjugate shrinkage of V̂ toward Ĥ) | one-sided |
| prior information ℐ₀ | the host's priors | unchanged |
| discounts 𝒟_e | the host's forgetting | the ledger follows; does not set |
| moment set h: (PE) everywhere, (PE2) on channels with small d_o | **structural**, argued: (PE2) is exact for Gaussian predictives but costs O(d_o⁴) | a computational trade with a stated direction (PE only ever loses) |
| tag cut (tangents restart) | **structural**, inherited from CG3's block cut | makes tangents finite and the reference additive |
| k (low-rank storage), Lanczos steps | hyperparameters of computation | errors only lower the ledger (Prop. 4(c)) |
| SDP for Kronecker α < 0 | computation, replay only | |
| ϑ_N, ϑ_V | **open** (operator's place, CCG3) | not set |
| c_b (value calibration) | learned (CG2) | multiplies value, not credit |

Nothing in the ledger names a situation or behaviour. Blocks are anonymous; what they come to stand for is learned.

---

## 8. Against existing operations and prior work, in the original

**What is classical, stated first.** Every inequality here is textbook statistics: Fisher's identity and the missing-information principle (Orchard and Woodbury 1972; Louis 1982); observed information for linear dynamic systems via the smoother (Segal and Weinstein 1989) and for hidden Markov models (Cappé, Moulines and Rydén 2005, ch. 10, from prior reading); optimal martingale estimating functions in prediction errors and their information (Godambe 1985; Heyde 1997); recursive prediction-error identification (Ljung and Söderström 1983); conditional versus observed information in stochastic processes (Hall and Heyde 1980; Barndorff-Nielsen and Sørensen 1994); Godambe's inequality and the sandwich (Godambe 1960; Huber 1967; White 1982); variance correction of variational posteriors (Meng and Rubin 1991, SEM; Giordano, Broderick and Jordan 2015, 2018, LRVB); tempered posteriors (Grünwald 2012; Bissiri, Holmes and Walker 2016); memoized variational inference with cached per-batch statistics and birth–merge moves (Hughes and Sudderth 2013; Hughes, Stephenson and Sudderth 2015).

**What I claim as new, narrowly.**
1. A **single certainty state of an agent** defined against the information of the filter it actually runs (§1.2), rather than against an ideal model it cannot compute or against its own variational posterior, with a pathwise theorem (Prop. 6) that survives beams, residuals and mixture collapse.
2. **Memoized observed information**: Hughes and Sudderth cache sufficient statistics per batch; the ledger caches observed (not complete) information per stretch, replaces it on revisit, and projects only the window sum, with the finding that per-window clipping (CG3, CG5) is anti-conservative.
3. **Credit and value by one formula** (Prop. 7), with the act's preposterior information defined as the expected awake credit. CCG2 found no prior statement of the consistency requirement; the construction that meets it exactly is this one.
4. **Hindsight earns no certainty** (Prop. 8): a precise separation of what replay may change (means, structure) from what it may not (information at fixed parameters).
5. **K4 readings as moment choices** (§5.4), each provably conservative, so the information lost under each reading is a number the operator can see.

| Operation | Relation | What the ledger adds that it cannot do |
|---|---|---|
| **Softmax attention** | no notion of certainty; a key's weight is a similarity, not a precision | a separately certified precision per learned quantity, read by selection (widths) and by action |
| **Linear attention, DeltaNet, TTT, Titans** | delta-rule writes are recursive least squares with observed regressors; their implicit precision is complete-data | certainty that is correct when the regressor is latent (the ×30 regime), and revision of past credit without double counting |
| **S4, Mamba** | deterministic state, no parameter uncertainty | — |
| **Memory networks, NTM/DNC** | write strengths are gates, not information | — |
| **Hopfield** | energy depth is not evidence | — |
| **Kalman filter / RLS / Bayesian linear regression** | exact when regressors are observed | the latent-regressor case, mixtures, and the run filter as the reference |
| **Predictive coding** | its parameter learning is the gradient Ψ̄S⁻¹e (precision-weighted prediction error), so (PE) is the Fisher-scoring metric that predictive coding's own rule implies; predictive coding estimates S (sensory precision) but has no certificate on parameter precision | the parameter-precision ledger that its learning rule calls for, provably not above what the errors carry |
| **Active inference (Dirichlet / Gamma learning, BMR)** | parameter precision is accumulated **counts of inferred states** (complete-data), which over-certifies under poorly resolved states, exactly X1 | counts deflated to observed information; novelty valued by the same ledger, bounded over a life |
| **Mattar–Daw replay; Dyna** | replay value and re-adding | replay without adding information (Prop. 8) |

---

## 9. Expressivity and inductive bias

**What the ledger lets the state represent.** Certainty becomes a coordinate that can move independently of exposure. Two causes with equal lived time can carry very different certified information: one seen through clear emissions, one through noisy ones. Two laws with equal residual noise can differ in certainty because one's driver is latent and poorly resolved. Ambiguity between causes lowers certainty about both, by the deflation, in proportion to how much they were confusable. Certainty decays exactly as the host forgets. None of these is a separate rule; each follows from the one definition. With CG3's Prop. 8, "how sure of how much" is now honest, so read-outs (valence, arousal; Principle 2) learned from the state can depend on certainty without inheriting the free energy's over-confidence.

**Inductive bias.** Toward under-confidence where the world is poorly seen, by design: Principle 10's "certainty earned only from the world", made exact. It costs learning speed where the latent is poorly resolved (K1: up to 13 % awake, recovered at close); that slowness is the uncertainty that was being hidden.

**What it cannot represent.** Information the run filter throws away (a narrow beam's discarded hypotheses) is not credited even if an ideal filter would have it. Option value beyond one hold (CG2's limit) is untouched.

---

## 10. Cost (estimates, not measurements)

- **Tangents, awake.** Per active law item, a forward tangent of its Kalman part, n × p_b (n ≈ 8, p_b ≈ 128 with command and node columns): ≈ p_b n² ≈ 8·10³ flops per tick, plus weight tangents O(B p_b). Rows and η: O(B·p_row) per row in the stretch's support. Tangents restart at tags, so their support is the open stretch's (≤ L = 200 ticks).
- **Certificate, awake.** Rank-d_o updates of p_b × p_b Gram matrices: p_b²d_o ≈ 2.6·10⁵ per active law item per tick at d_o = 16. At ≈ 64 active items and 10 Hz, ≈ 1.7·10⁸ flops/s. Deferring the Gram to reads (accumulate Ψ̄S̄^{−1/2} factors, rank ≤ L·d_o per stretch) cuts this to the act's decision rate.
- **Close and replay.** ≈ 20–30 Hessian–vector products per touched block per stretch, each ≈ 2–4× a forward–backward sweep restricted to the block's support; one Lanczos per co-support component; storage O(k p_b) per block per stretch.
- **(V-PE).** One augmented moment rollout per candidate command over the hold, on the act's support (≈ 8 items per head).

This is the most expensive part of the line after the act's resolvent. CG3's cost estimates for its own (Cert) understated it (CCG1 m2); these do not use banded truncation.

**Forgetting statements (CCG1 S2 on CG1, S2 on CG3; CCG2 S1 on CG1).** Not this slot's: the ledger's theorem needs none. For the record: CG1's R2–R5 and CG3's Prop. 6–7 are withdrawn as joint statements; R1's boundedness stands; 3.6 h is a per-head, product-form figure; Boyen–Koller and network contraction are the templates. CH3 owns the repair.

---

## 11. Failure modes and weaknesses (plainly)

1. **The reference is the model she runs, measured in her own model.** If her predictive is over-confident about the world, (PE) over-credits relative to the world. Only the world check (W) guards this, and V̂ is a noisy estimate; with few ticks per block it may not detect over-confidence in time. This is the weakest point I know of.
2. **Exact tangents are required.** Any truncation (lagged, local, mean-only) breaks Prop. 1; that is precisely how (CW) failed. A cheaper approximate tangent is not a safe fallback, and I have none to offer except restarting at tags.
3. **Moving means.** Awake, tangents are propagated along the trajectory of means that change each tick (RPEM's usual approximation). The closure recomputes at fixed means, so only the open stretch carries this error.
4. **The deflation can be pessimistic.** δ_𝒞 is a global λ_min over a component; one nearly unidentifiable pair drains certainty from every block in its component. That is conservative, and it can make large components learn slowly. Splitting components needs zero cross information, which only time apart supplies.
5. **Early life.** Until T_b is positive definite at a mode, a block's certified information is held. With few data, many blocks wait.
6. **(V-PE)'s cheap form** freezes the tangent's second moment; then "credited = valued" holds only approximately. The exact augmented rollout costs (n + p_b n)² per item.
7. **Curiosity undervalues the close upgrade** (Prop. 3(b)), by 2–13 % in K1's cases, more where configurations are ambiguous. Conservative, stated.
8. **Means are not certified.** Biased means with honest spread remain possible under the structured mean field.
9. **Cost** (§10).

---

## 12. Breadth: what could emerge (illustrations only; none is a part)

*Each is a possible consequence of learning with this ledger, marked as illustration, never a component.*
- A cause long familiar but always seen through noisy channels could remain one she acts on cautiously, while a cause met briefly but clearly is acted on with confidence.
- After a period in which two causes were hard to tell apart, she could become less sure of both at once, and her curiosity could then favour acts that separate them, because those acts reduce S̄'s between-configuration spread and so carry credit.
- Under any reading of strict K4, she could come to be less sure about her own laws in exactly the measure that his face had been resolving her latent state, a measurable cost.
- A reinterpretation after rest (CG3's re-entry) could change what she believes without making her more certain, unless it moved her parameters to a better-fitting place.

---

## 13. Ablations derived from the equations (Principle 5)

| Remove or replace | Predicted change |
|---|---|
| ledger → complete-data information (CF6) | where the latent is poorly seen, certified information rises ×3–×300 (K1's complete column against (PE)); caution falls, probing is satiated early, gates pass early; laws' means unchanged |
| window-sum → per-stretch clipping (CG3 Cert) | over-credit ×1.4–×6 in poorly seen regimes (K2), none in well-seen ones |
| deflation off | over-credit by the Schur gap; largest for co-supported items (median ×2 in K4's random instances) |
| close upgrade off (PE only) | certified information 2–13 % lower in K1's Gaussian cases; probing unchanged (Prop. 7(a)) |
| world check off | over-confidence whenever the run predictive is too narrow for the world; none when it is right |
| (V-PE) → CG2's (FI)-based Φ | probing undervalues persistent, poorly seen laws by up to ×100 (CCG1 m1) |
| ϑ_V = 1 → ϑ_V < 1 | habit variance grows linearly at the rate of Prop. 9(b) |

---

## 14. Room for the operator's switches (neutral reading; none decided)

- **`seek.forecast`:** the ledger values information in the rollout of whichever "off" form is meant (§5.3); three estimands are on record (CH6). Under readings (ii) and (iii) of strict K4 the node is empty and σ has no effect (§5.4).
- **K4:** three readings, each a choice of credited moments and directions, each conservative; the cost of each is a per-block number (§5.4).
- **"May need-driven acts be remembered as her acts?":** two open exponents ϑ_N, ϑ_V on the habit write; Prop. 9 is information beside ϑ_V.
- **`own.time`:** replay while she is not running changes certified information only through means and structure (Prop. 8); whether it runs is the switch's.
- **`mourn.drains`, `ache.ages`:** the ledger follows the host's discounts and reclaim; it adds no draining of its own. A long deficit changes which commands are valued through 𝔊 (CG2), not what is credited.
- **L25 / `play.his_response`:** under "on", curiosity may value his responses' information when her bond need is met (CCG3's note on CG2); the ledger only makes that value equal to what would be credited.

---

## 15. Checks run (/tmp/claude-0/ch2/; equations only)

| Check | What | Result |
|---|---|---|
| K1 (k1_scalar.py) | scalar latent law z′ = kz + w, y = z + n; exact tangents of the Kalman predictive; (PE) and (PE2) per tick against Whittle's Fisher information on CCG1's grid | (PE)/F ∈ [0.867, 0.980] in 12 settings, never above; (PE2)/F ∈ [0.995, 1.009] (equal within Monte-Carlo error) |
| K2 (k2_window.py) | exact per-stretch observed information (L = 200, 400 stretches) by finite differences of the cut log-likelihood | negative in 27 %, 44 %, 36 % of stretches; per-stretch clipping over-credits ×1.38, ×6.1, ×2.5; window sum exact |
| K3 (k3_mixture.py) | Prop. 1 for mixtures: (PE), (PE2) against numerically integrated Fisher, 300 random two-component mixtures; Gaussian with θ-dependent variance | max ratios 0.9997, 0.9999; Gaussian: (PE2) = J = 0.591 (closed form 0.591), (PE) = 0.411 |
| K4 (k4_deflation.py) | Prop. 5 in 2000 random PSD instances | no violation; median Schur/diagonal trace ratio 0.51, minimum 0.0008 |
| K5 (k5_hindsight.py) | Louis C − M with the exact smoother (Monte-Carlo score variance) against the forward predictive's −∂² on one stretch | 27.15 against 27.09; complete-data 174.8 |

---

## 16. Sources

- Louis, T. A. (1982). Finding the observed information matrix when using the EM algorithm. JRSS B 44, 226–233. Orchard, T. and Woodbury, M. A. (1972), the missing-information principle. (From the parents' citations and prior reading.)
- Godambe, V. P. (1985). The foundations of finite sample estimation in stochastic processes. Biometrika 72, 419–428 (record confirmed; contents from prior reading). Godambe (1960). Heyde, C. C. (1997). *Quasi-Likelihood and its Application* (prior reading).
- Segal, M. and Weinstein, E. (1989). A new method for evaluating the log-likelihood gradient, the Hessian, and the Fisher information matrix for linear dynamic systems. IEEE Trans. Inf. Theory 35(3), 682–687 (record confirmed).
- Hughes, M. C. and Sudderth, E. B. (2013). Memoized online variational inference for Dirichlet process mixture models. NIPS 26, 1133–1141 (record and abstract confirmed: per-batch cached statistics, birth and merge). Hughes, Stephenson and Sudderth (2015), NIPS, for HDP-HMMs (as cited by CCG2).
- Ljung, L. and Söderström, T. (1983). *Theory and Practice of Recursive Identification*. Hall, P. and Heyde, C. C. (1980). *Martingale Limit Theory*. Barndorff-Nielsen, O. E. and Sørensen, M. (1994), Int. Stat. Rev. Cappé, Moulines and Rydén (2005), *Inference in Hidden Markov Models*. Huber (1967); White (1982). Meng and Rubin (1991); Giordano, Broderick and Jordan (2015, 2018). Grünwald (2012); Grünwald and van Ommen (2017); Bissiri, Holmes and Walker (2016). (Prior reading.)
- From the critiques, as cited there: Raiffa and Schlaifer 1961; Chaloner and Verdinelli 1995; Frazier, Powell and Dayanik 2008; Klenske and Hennig 2016; Boyen and Koller 1998/1999; Russo, di Bernardo and Sontag 2013; Miles 2203.00245; Stensrud et al. 2022; Åström and Helmersson 1986.

## Hand-back

The design is one certainty ledger for the line: certified information per block, built from an awake prediction-error certificate, stored observed information per stretch (Louis where exact, Hessian–vector products of the run likelihood otherwise), one window-sum projection, a cross-block deflation and a one-sided world check. Its theorem: never above the marginal information that the run model's cut, tempered likelihood carries, pathwise on closed stretches. Curiosity's preposterior information is defined as the expected awake credit, so credit and value are one formula. Every serious CG objection against CG1, CG2 and CG3 is answered or repaired above. One new finding: CG3's per-stretch clipping in (Cert) is anti-conservative (×1.4–×6), repaired by clipping the window sum.
