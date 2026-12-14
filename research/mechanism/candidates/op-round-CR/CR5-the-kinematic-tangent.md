# CR5: The kinematic tangent. Reinterpretation as probability kinematics carried as a derivative of belief. What a signal literally says acts on her through the full tangent of her belief, split once by the chain rule into a Jeffrey part (a shift of the weights on which configuration of the fast layer she is in, with every conditional held rigid) and an Adams part (a shift inside each configuration, with the weights held: CQ4's literal tangent). The Jeffrey part is injected in Bayes-factor form (Field; Wagner), so the same utterance carries the same factor whatever she believed before. It is carried in log-weight coordinates, where the base's Bayes step is an isometry and its predict a Birkhoff contraction, and it is read only by her living reads, never by a gate, site, port read, commit or p⁰. One ratio per production draw keeps need out of it per route over a life, as in CQ4. Superconditioning (Diaconis–Zabell; Huttegger) says exactly when such a shift is a garbling: always for one shift on configurations she already holds, for a stream of shifts only when their law is Bayes-plausible; the part that is not is the drift of interpretation, which no observation could have produced on average. A learned strength per producer and modality, scored by a betting site whose payoff is a martingale under her own evidential belief, decides between "reinterpretation moves the situation", "moves only within it", both and neither. Nothing is added: 2 write rules, 2 kinds of state

Designer CR5, round CR (widening; full pace), 2026-12-14. Slot (00-brief.md, CR5 row): *new field: probability kinematics and Jeffrey conditioning (Jeffrey 1965; Diaconis & Zabell 1982; Bradley on rigidity). Reinterpretation beyond first order: a reinterpretation that moves the weights on which situation she believes she is in, holding the conditionals rigid, without ever being evidence; when it equals a garbling and when it cannot; need kept out over a stream as in CQ4; both sides of the interpretation dispute learnable.*

**Read (binding).** Round CR's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles 1–10); problem-internal-state-v2.md (with the carried IS-9 constraints); constraints.md §1–3; report.md (the summary after round CQ, Report 93, the open-questions list with its context notes). Round CQ: CQ1 (the host) §§0–2 and 5–6 (objects, the tick, Theorem S′, Prop. P, the audit of the line); CQ4 in full (the design this slot touches); critic-CCQ1.md (§2 Z2, Z9; §6 on CQ4; §11 slots); critic-CCQ2.md (§5 on CQ4, §10 slots); critic-CCQ3.md (§5 on CQ4, the CR slot table).

**Primary sources checked this session.**
- Diaconis and Zabell, *Updating subjective probability*, JASA 77(380):822–830, 1982 (bibliographic record and abstract; the theorem statements below are as restated and proved in Huttegger 2024).
- Huttegger, *Superconditioning*, 2024 (penultimate version, author's page; read in full §§1–4). Theorem 1 (Diaconis–Zabell 1982, Th. 2.1): P′ comes from P by conditioning in some larger space iff P′ ≤ B·P for some B ≥ 1. Theorem 2: a shift from P to a set of posteriors P_1…P_n embeds in one conditioning model iff P = Σ_iB_iP_i for some weights B_i (the generalised reflection principle), with Q(E_i) = B_i. Theorem 3: two sets of shifts from the same prior embed together iff each averages back to the prior.
- Wagner, *Probability kinematics and commutativity*, Philosophy of Science 69(2):266–278, 2002 (abstract): non-commutativity of Jeffrey updating comes from representing identical learning by identical posterior probabilities; represented by identical Bayes factors, sequential revisions commute. Built on Field, *A note on Jeffrey conditionalization*, Philosophy of Science 45(3):361–367, 1978.
- Bradley, *Radical probabilism and Bayesian conditioning*, Philosophy of Science 72(2):342–364, 2005 (abstract): the rigidity condition; Jeffrey conditioning as the update when rigidity holds; changes in conditional belief as basic, with a kinematical model for one kind of them; rigidity fails when a change of belief gives inferential grounds for a change in conditional belief. (That the paper names the conditional-belief update "Adams conditioning" is from prior reading.)
- Jacobs, *The mathematics of changing one's mind, via Jeffrey's or via Pearl's update rule*, JAIR 65:783–806, 2019 (abstract): Jeffrey's rule state-based (correction, decreases divergence), Pearl's virtual evidence evidence-based (improvement, increases validity).

**Prior reading, not re-checked.** Jeffrey, *The Logic of Decision*, 1965, ch. 11; Jeffrey 1988 (*Conditioning, kinematics and exchangeability*); Pearl 1988 (virtual evidence); Chan and Darwiche 2005 (AIJ 163, Jeffrey's rule against virtual evidence); Williams 1980 (BJPS; Jeffrey's rule as minimum relative information); Skyrms 1987 (dynamic coherence and probability kinematics); van Fraassen 1984, 1995 (reflection); Kamenica and Gentzkow 2011 (Bayes plausibility); Blackwell 1953; Birkhoff 1957, Bushell 1973, Atar and Zeitouni 1997 (Hilbert's metric for filters; in the record); Dobrushin 1956; Gross 1998, Ochsner and Gross 2005, Uusberg et al. 2019 (reappraisal as change of construal; in the record through CCQ2); Shafer and Vovk, Waudby-Smith and Ramdas (betting scores; in the record through the commit); the CQ4 source list.

**No validation was run.** No her, no partner, no gate, no benchmark. Ten equation checks (J1–J10, §10) in /tmp/claude-0/cr5/check.py and check2.py, output in check.out; each is a finite difference against a closed form, an exact enumeration, or a random search of an inequality on fixed numbers.

**Independence.** I read no other round-CR design.

---

## 0. The operation in one paragraph

**Where the join stands.** Her belief on the fast layer is a conditional-Gaussian mixture: configuration weights w_J and, per configuration, a conditional N(m_J, P_J). Evidence moves both. CQ4 made what is literally said act on her without being evidence, by carrying it as a tangent τ = (δm_J, δP_J) of the living belief that no selection reads. Its tangent lives *in the fibre of fixed weights*: interpretation may move what she expects inside a configuration, never which configuration she believes she is in. In probability kinematics that is exactly **Adams conditioning** (conditionals move, the partition's weights are held). The dual, **Jeffrey conditioning** (the partition's weights move, every conditional held rigid), is the part the join lacks, and it is the part reappraisal research says matters most (a change of construal of which situation one is in).

**The operation.** The living copy carries one kinematic tangent

  κ_t = (δℓ_t ; τ_t),  δℓ_t ∈ ℝ^𝒥 with E_{w_t}δℓ_t = 0 (the Jeffrey part, in log-weight coordinates),  τ_t = (δm_J, δP_J)_J (the Adams part, CQ4's),

and the operation is three clauses, one for each of inject, propagate, read:

  **inject (Field form):** δℓ⁻ ← 𝔐_t·δℓ + Σ_σ ω^J_σ·Δℓ_σ,  Δℓ_{σ,J} = (β_{σ,J} − E_{w}β_σ)/E_{w⁰}β_σ,  β_{σ,J} = E_{p⁰_J}[Lex^{→t}_σ(f_σ | z)/Pr^{→t}_σ(f_σ | z)],
     τ⁻ ← D𝒫·τ + (mixing coupling from δℓ) + Σ_σ ω^A_σ·∂_ω𝔐(σ)  (CQ4's (INJ));
  **propagate:** κ_{t+1} = D𝒞_t·κ⁻ (the derivative of the base's own condition step at its own gains, likelihoods and coarsening; δℓ⁺ = δℓ⁻ + δλ − E_{w⁺}(δℓ⁻ + δλ));
  **read:** h^liv_t = h[p_t] + Dh[p_t]·κ_t for every living read h; every gate, port read, site, law, commit and p⁰ reads the base only.   (KT)

with ω^ρ_σ = λ^ρ_{π(σ)μ(σ)}·g(e_σ | b[p⁰_t])·L_σ for ρ ∈ {J, A}, L_σ the production ratio of each draw taken once (CQ4), and 𝔐_t the base's backward mixing matrix.

**What follows.**
1. **Reinterpretation reaches the situation.** Living configuration weights w^liv = w∘(1 + δℓ) move with what is said, every conditional held rigid by the Jeffrey part, so every read that weighs configurations (forecasts of him and of her, the act's valuation while a need is open, valence, living arousal) moves. Within-configuration displacement stays CQ4's.
2. **Never evidence, by bookkeeping, not by form.** On configurations she already holds, every such shift *is* formally a conditioning on some virtual event (Diaconis–Zabell; Prop. G(a)), so its form cannot be what separates it from evidence. What separates it is typing: no gate, site, law, commit or p⁰ ever reads δℓ, so it never compounds through selection, never teaches, and never opens or closes a configuration.
3. **When it equals a garbling, and when it cannot (Prop. G).** A single shift always does. A stream of shifts embeds in one conditioning model iff its injected shifts average to zero under the law with which the signals arrive (Huttegger's Theorem 2: the generalised reflection principle). The nonzero average is the **drift of interpretation**, a reinterpretation that no observation, however garbled, could produce on average. A shift onto a configuration at zero weight, or one whose factor depends on within-configuration content, is never a Jeffrey shift at all.
4. **Need out over a stream (Theorem E′).** δℓ is linear in each injection weight and the base never reads it, so one ratio per draw makes every affine living read need-free on every literal route at every horizon, as an excursion per draw (CQ4's Theorem E with CCQ1's correction: the route literal → act → world → later gate is carried unweighted and bounded).
5. **Both sides learnable (Prop. Λ).** λ^J and λ^A ∈ [0, 1]⁴ each with a spike at 0. λ^J's site is a betting score log(1 + λ^J X_t), X_t = E_{w⁺_t}[δℓ] the posterior mean of the tangent given what then arrived, which is a martingale difference under her own evidential belief: the reinterpretation earns strength only by predicting what evidence then says better than evidence did.

**Count:** 0 write rules, 0 kinds of state added. δℓ is a component of the living copy (of the kind p⁰ is), typed with τ as one linearised copy p^κ = p ⊕ κ (CCQ3 m1's accounting); λ^J is one block of 4 scalars. **2 write rules, 2 kinds of state.**

---

## 1. The field, and the one idea taken from it

Probability kinematics (Jeffrey 1965, ch. 11) answers a question the join has met in another form: how should a belief change when an experience moves the probabilities of a partition {E_i} but no proposition is learned? Jeffrey's rule

  P′(A) = Σ_iP′(E_i)·P(A | E_i)   (rigidity: P′(A | E_i) = P(A | E_i))

is the update that moves the partition's weights and holds every conditional. Four results of the field are used.

| Result | Statement | Use here |
|---|---|---|
| **Minimum information** (Williams 1980; Diaconis–Zabell 1982) | among all P′ with the prescribed P′(E_i), Jeffrey's rule minimises KL(P′‖P) (and several other distances) | the chain rule KL(P′‖P) = KL(w′‖w) + Σ_Jw′_JKL(P′_J‖P_J) splits any change into its Jeffrey and Adams parts, orthogonally (Prop. K) |
| **Rigidity and sufficiency** (Diaconis–Zabell; Bradley 2005) | Jeffrey's rule is right iff the partition is sufficient for the experience; when rigidity fails, conditional belief changes too (Bradley's kinematics of conditionals, the Adams dual) | the Jeffrey part is the configuration-level summary of a literal factor; whatever depends on within-configuration content is the Adams part, CQ4's τ |
| **Field's form; commutativity** (Field 1978; Wagner 2002) | specify the input as Bayes factors on the partition, not as target posteriors; then successive revisions commute, and identical learning is identical factors | the literal reading of a signal *is* a factor (a likelihood ratio Lex/Pr), so the injection is in Field form; the same utterance carries the same factor whatever she believed (J9: posterior-form order gap 0.034, factor-form 0) |
| **Superconditioning** (Diaconis–Zabell Th. 2.1; Huttegger 2024 Th. 2–3) | P′ comes from P by conditioning in a larger space iff P′ ≤ BP; a set of shifts embeds in one conditioning model iff the prior is their weighted average | the exact line between a reinterpretation that is a garbling and one that is not (Prop. G) |

**The one idea taken.** CQ4's tangent is an Adams tangent. The full first-order change of a mixture belief is an Adams tangent *plus* a Jeffrey tangent, and the Jeffrey tangent, written in log-weight coordinates, is acted on by the base's own steps in the two ways the host already proves stable: Bayes is an isometry of Hilbert's projective metric and the predict is a Birkhoff contraction. The tangent of Hilbert's metric at w is the oscillation seminorm osc(δℓ) = max_Jδℓ_J − min_Jδℓ_J. So the host's Theorem S′ is, read infinitesimally, already the stability theorem of the Jeffrey tangent (Prop. S).

---

## 2. Objects

### 2.1 From the join (CQ1 host, CQ4's tangent, CCQ1's settlements), taken as given
- Her state X_t = (q_t, 𝒮_t): one point of the carried family 𝒬⁺ and the store. Two write rules, the tick and the commit.
- The fast filters: the living base p_t (the living filter without any port row), the need-free p⁰_t, under K4 (ii)/(iii) the shadow p⁰Σ_t, the learning copies. Each a conditional-Gaussian mixture over configurations J ∈ 𝒥_t with weights w_J, means m_J, covariances P_J, predict by IMM mixing with transition Π_t, condition by (CC) on a point or a censored cell with configuration likelihoods ℓ_J (C⊤).
- The store with windows, keys, stored latent posteriors q_e, records (the tape, the production ratios L_d).
- The port (CQ4, with CCQ1 Z9): every gate mass and literal belief read at p⁰; rows A and S proper mixtures; the literal reading p^{lit,0}_σ ∝ p⁰·Lex^{→t}_σ/Pr^{→t}_σ with the transport (TR) of CQ4 §2.2; the Adams tangent τ with strength λ^A (CQ4's λ, tied over rows R and S).
- The production ratio of each draw, estimated with the bounded thinning estimator (CCQ1 Z2), so L_d ≤ e^{c̄} on acts and displays and ≤ α^{−B} on words.
- The reads: living arousal A^γ = D₂(p_{t+1}‖q⁻_{t+1}), need-free arousal A on p⁰, valence v = 𝔉_t − 𝔉_{t+1}.

### 2.2 What this design adds (all components of existing kinds)

| Object | Shape | Kind |
|---|---|---|
| δℓ_t on the living copy | ℝ^{|𝒥_t|}, gauge E_{w_t}δℓ = 0 | component of the living copy (one linearised copy p^κ with τ) |
| δℓ^ℓ_t on each learning copy | same | component of the learning copy, read only by the strengths' site |
| β_σ ∈ ℝ^{|𝒥|}_{>0} | per recalled signal per tick | a read (computed from the literal reading at p⁰; not stored) |
| λ^J ∈ [0, 1]⁴ | producer × modality | block of 𝒬⁺ (4 scalars) |

Nothing else. In particular no configuration, partition or prior is introduced: the partition that Jeffrey's rule acts on is whatever configuration set 𝒥_t the commit has built from evidence.

---

## 3. The operation

### 3.1 The literal factor on configurations (Field form)

For a signal σ recalled at tick t with gate mass g(e_σ | b[p⁰_t]), its literal reading at p⁰ is p^{lit,0}_σ ∝ p⁰·Lex^{→t}_σ/Pr^{→t}_σ (CQ4 (LIT⊥) at p⁰). Its configuration marginal is a Bayes-factor update of w⁰:

  w^{lit}_{σ,J} = w⁰_Jβ_{σ,J}/E_{w⁰}β_σ,  β_{σ,J} := E_{p⁰_J}[ Lex^{→t}_σ(f_σ | z)/Pr^{→t}_σ(f_σ | z) ],   (F)

the ratio of the literal to the pragmatic likelihood, averaged over each configuration's own conditional. β_σ is a function of the signal, the lexicon, the transport and the conditionals only; the weights enter only through normalisation. That is Field's form: **identical literal content means identical factors**, whatever she believed before (Wagner 2002). Its increment in log-weight coordinates, centred on the carrying base w, is

  Δℓ_{σ,J} = (β_{σ,J} − E_wβ_σ)/E_{w⁰}β_σ.   (ΔF)

*Why this injection and not another (structural, argued).*
- **Difference form, not log-factor form.** Δℓ is the derivative at zero weight of the mixture (1 − ω)w⁰ + ωw^{lit}, divided by w⁰ (where w = w⁰ the two centrings coincide). So at λ^J = g = L = 1 the living weights equal w^{lit} exactly: λ^J ∈ [0, 1] keeps CQ4's meaning ("as a proper mixture would"), and the living weights stay in the simplex while Σ_σω^J_σ ≤ 1. Field's log-factor form, Δℓ = log β − E_wlog β, is the derivative of the tempered path w∘β^ω; the two agree to first order in log β and differ only by how they weigh large factors. The log form is reported as a row. Both are linear in ω, so the choice does not touch Theorem E′.
- **Factor form, not posterior form.** Jeffrey's own specification ("set the weights to w*") depends on the current weights and does not commute (J9: 0.034); a factor does (J9: 0). In this design order-freeness also follows from the typing (every literal reading is formed at p⁰, never at the shifted belief), so the factor form's work is the other half of Wagner's point: the same thing said in two different states of belief is the same learning.
- **Averaged over the conditional, not read at the mean.** β_J integrates the literal ratio over p⁰_J. The part of the literal ratio that varies within a configuration is, by the chain rule, the Adams part (§3.4).

### 3.2 Inject, propagate, read

**Predict t → t+1.** The base mixes by μ_{I→J} = w_IΠ_{IJ}/w⁻_J. Its derivative in log-weight coordinates is the backward mixing matrix 𝔐_t = (μ_{I→J}) (row-stochastic in J; J2: error 4·10⁻⁸). The mixed means and covariances depend on the weights, so the Jeffrey part flows into the Adams part through the base's own mixing:

  δℓ⁻_J = Σ_Iμ_{I→J}δℓ_I + Σ_σω^J_σΔℓ_{σ,J}  (recentred on w⁻),
  δm⁰_J ← Σ_Iμ_{I→J}(δℓ_I − δℓ̄_J)(m_I − m⁰_J),  δP⁰_J ← Σ_Iμ_{I→J}(δℓ_I − δℓ̄_J)[P_I + (m_I − m⁰_J)(m_I − m⁰_J)ᵀ],  δℓ̄_J := Σ_Iμ_{I→J}δℓ_I,   (KP)

then CQ4's transition and injection of τ at the mixed values (J8: error 9·10⁻⁸). In words: believing more that she *was* in configuration I changes what she carries into each configuration J as its starting mean.

**Condition at t+1.** The base updates w⁺_J ∝ w⁻_Jℓ_J (point or censored cell, (CC)). Its derivative:

  δℓ⁺_J = δℓ⁻_J + δλ_J − E_{w⁺}[δℓ⁻ + δλ],  δλ_J := ∂_{m_J}log ℓ_J·δm⁻_J + ⟨∂_{P_J}log ℓ_J, δP⁻_J⟩,   (KC)

with τ⁺ by CQ4's (PROP). The δℓ⁻ term is moved by recentring only (J1: error 3·10⁻⁷): **Bayes does not erase a Jeffrey shift, it reweighs which part of it is still informative.** The δλ term is the Adams → Jeffrey coupling: a displacement of where she expects things inside configuration J changes how well J explains what then arrives. Both couplings are the derivative of the base's step at the base's own quantities; nothing is chosen.

**Censored ticks, commit births and removals.** On a censored tick ℓ_J is the cell likelihood L_J(û, ⊤) of (C⊤); (KC) applies unchanged. When rule 2 splits a configuration J into children, each child inherits δℓ_J (the derivative of the split's weights at fixed split ratios); a configuration born without a parent starts at δℓ = 0; a removed configuration's entry is dropped and δℓ recentred. Neither is a choice: each is what the derivative of the base's new weights is, given that the commit reads the base only.

**Read.** Every living read is first order along the whole kinematic tangent:

  w^liv_J = w_J(1 + δℓ_J),  m̄^liv = Σ_Jw_J[(1 + δℓ_J)m_J + δm_J],  h^liv = h[p] + Σ_J(∂h/∂w_J)w_Jδℓ_J + Dh·τ.   (KR)

Concretely: forecasts of him and of her (each a configuration mixture of the party law's slots); the act's valuation Q^liv_k while a cost is open; valence through 𝔉^liv; living arousal A^γ,liv. A read that must stay a probability (w^liv itself, when it is handed on as weights) is clipped to the simplex; the clip is booked in A1.

**What never reads κ.** Every gate mass, every literal belief and factor β (formed at p⁰), rows A and S, the configuration weights and gains the base uses, the coarsening and levels, every site of every law, the commit's bets and proposals' tests, the store's criterion, p⁰, p⁰Σ, need-free arousal A.

### 3.3 One line

  β_σ = E_{p⁰_J}[Lex^{→t}_σ/Pr^{→t}_σ];  Δℓ_σ = (β_σ − E_wβ_σ)/E_{w⁰}β_σ;  ω^ρ_σ = λ^ρ g(e_σ | b[p⁰]) Π_{d∈𝔇(σ)}L_d;
  κ ← D𝒞∘( D𝒫·κ + Σ_σ(ω^J_σΔℓ_σ ; ω^A_σ∂_ω𝔐(σ)) );  h^liv = h[p] + Dh[p]·κ;  (λ^J, λ^A) by (Lκ²), once per draw.   (KT)

### 3.4 Why Jeffrey ⊕ Adams is the whole tangent (Prop. K)

Treat the base as a law on (J, z). Its tangent space at p is the direct sum of the weights' tangent (δℓ with E_wδℓ = 0) and one conditional tangent per configuration. The chain rule of relative entropy,

  KL(q‖p) = KL(q_𝒥‖w) + Σ_Jq_J·KL(q_J‖p_J),

gives, to second order, a Fisher metric that is block diagonal:

  G(κ, κ′) = Σ_Jw_Jδℓ_Jδℓ′_J + Σ_Jw_J⟨τ_J, τ′_J⟩_{F_J}   (J5: 1.0880 against 1.0876 at ε = 10⁻³).

- **(a) Completeness.** Every first-order change of the carried mixture is uniquely a Jeffrey part plus an Adams part. CQ4's literal route spanned the Adams block only; (KT) spans the whole tangent space of the carried family at p.
- **(b) Orthogonality.** The two parts are orthogonal in the belief's own metric. So "how much reinterpretation moves the situation" and "how much it moves expectations inside it" are two coordinates of one object, not two mechanisms.
- **(c) Rigidity is exact for the Jeffrey part.** δℓ moves no conditional at the injection; every later change of a conditional caused by δℓ runs through the base's own mixing (KP), i.e. through what she believes about how configurations follow one another.

---

## 4. Propositions

### 4.1 Prop. G (when a reinterpretation is a garbling, and when it cannot be)

Let w be the base weights at a tick and w′ = w∘(1 + δℓ) a living weight vector produced by the injections (inside the simplex).

**(a) One shift on configurations she holds is always formally a conditioning.** By Diaconis–Zabell's Theorem 2.1, w′ comes from w by conditioning on some event E in a larger space iff w′ ≤ Bw for some B ≥ 1. On a finite configuration set with every w_J > 0 this always holds, with the smallest B = max_J(1 + δℓ_J). The construction: a virtual channel J → E with P(E | J) = w′_J/(Bw_J), and P(E) = 1/B (J6: exact). So **no single first-order reinterpretation can be told from evidence by its effect on one belief at one time.** Its "virtual evidence" has surprisal log B = log max_J(1 + δℓ_J): the improbability of the observation that would have had to arrive to warrant it. This is a read (the interpretive surprisal ι_t), never stored.

**(b) A shift onto a configuration at zero weight never is.** If w_J = 0 < w′_J, no B exists. The kinematic tangent cannot do this: (ΔF) is supported on 𝒥_t, and δℓ multiplies w. **Reinterpretation can move weight among the situations she already holds; it can never introduce one.** Only rule 2, on evidence, creates a configuration (a reported row, §7, lets literal content *propose* a split that only evidence can commit).

**(c) A stream of shifts is a garbling only if it is Bayes-plausible.** Let the signals that inject arrive by a law 𝔓 (for her own productions, her need-free production law P after the ratio; for another party's, the base's predictive of his signal). The family of living weights {w′(f)} embeds in *one* conditioning model with prior w iff w = E_{f∼𝔓}[w′(f)] (Huttegger's Theorem 2, the generalised reflection principle, with B_f the law of f). For the literal factor (F) of a self-produced signal (Pr free of her latents, Prop. N), w^{lit}(f) is exactly the Bayes posterior of J under the **literal channel** J → f with kernel Lex_J, so the family averages back to w under the literal predictive Σ_Jw_JLex_J (J4: 6·10⁻¹⁷) and generally **not** under how she actually speaks (J4: drift (−0.018, −0.003, 0.031, −0.010)). Define the **drift of interpretation**

  d_t := E_{f∼𝔓}[Σ_σω^J_σ(w^{lit}_σ(f) − w)],

a vector with zero sum. Then:
- d_t = 0: the reinterpretations are, on average, a garbling: they spread her belief about which situation holds without moving its mean, as an experiment would (Blackwell). They are information-shaped though not information.
- d_t ≠ 0: no conditioning model with prior w produces them, however fine-grained (Huttegger Th. 2). This part is **reinterpretation proper**: what she is told shifts the situation in a direction no observation could shift it on average.

**(d) A shift whose factor varies inside a configuration is not a Jeffrey shift.** Rigidity holds iff the literal ratio is constant on each configuration's support (the partition is sufficient for the reading; Diaconis–Zabell). Otherwise the reading also changes conditional belief (Bradley's failure of rigidity), and that part is the Adams tangent. (ΔF) takes only the configuration-level average; the remainder goes to τ by construction.

**(e) Why typing, not form, is what makes it "never evidence".** (a) shows form cannot. In the join a quantity is evidence when it is conditioned into the base (and so read by gates, sites and the commit) through a site of a law. δℓ is neither: its virtual channel is never a site, nothing learns its kernel, and the base never conditions on it. The interpretive surprisal ι_t and the drift d_t are the two reads that say how far a reinterpretation stands from what evidence could have done: (a) for one shift, (c) for a stream.

### 4.2 Theorem E′ (need out of the kinematic tangent, per route, over a life)

**Routes.** A production draw d reaches a living read along (W) her emission → world → base; (X) need-chosen sensing → the base's choice of garbling; (Λ) an injection of a signal that depends on d, into κ; **(ΛW)** an injection into κ → her act while a cost is open → the world → the base → a later gate or literal factor (CCQ1 S1 on CQ4).

**Statement.** Under (KT), with port reads at p⁰, κ_t = Σ_σ(Π_{d∈𝔇(σ)}L_d)·Ψ̃_{σ,t}, each Ψ̃_{σ,t} built from p's path and σ's code. For any read h affine in κ, any draw d at t_d and any t ≥ t_d:

  E[L_d·Dh[p_t]·Ψ_{d,t} | H_{t_d−}] = E^{d←P}[Dh[p_t]·Ψ_{d,t} | H_{t_d−}],

an excursion on d's own draw with everything after it as lived. The (Λ) route of every draw carries its own exact ratio once; (W), (X) and (ΛW) carry need unweighted, as every act does under the line.

*Derivation.* Both components of κ are linear in each ω^ρ_σ: δℓ because (ΔF) is linear in ω and (KP), (KC) are linear maps of κ at the base's quantities; τ as in CQ4. Because gates and factors read p⁰, a later term depends on d only through (W), (X) and (ΛW). The identity is importance sampling on one draw (per-decision, Precup, Sutton and Singh), with sequential IS over a word's two draws (J7: 0.0168281 = 0.0168281 with a world route present). ∎

**The (ΛW) residual (CCQ1 S1's repair, adopted).** It runs only while a cost is open (the act reads κ only through Q^liv, gated). Per tick, its effect on any Lipschitz read of a later term is at most 4·Lip(π | κ)·(λ^J‖Δℓ‖_∞ + λ^A D_R)·Σ_σg·TV(P_{𝔇(σ)}, P̃_{𝔇(σ)}), zero at γ ≡ 0. With the bounded estimator every term is bounded in realisation.

**IS-9.** Per tick in behaviour: no present γ appears in (KT), a draw at present deficit zero has L = 1, and the act at satiation reads κ through γ_t only, which is zero (but see Prop. H for the habit's mixture weights). As a forward input: past need reaches κ only through ratio-weighted injections, exact per route in mean.

### 4.3 Prop. S (stability: the host's theorem, read infinitesimally)

- **(a) Bayes is an isometry of the Jeffrey tangent.** osc(δℓ⁺) = osc(δℓ⁻) when δλ = 0 (recentring moves no difference δℓ_J − δℓ_I). This is the tangent form of CQ1 Theorem S′(a).
- **(b) The predict contracts it.** osc(𝔐δℓ) ≤ tanh(Δ̄/4)·osc(δℓ), Δ̄ the projective diameter of the positive transition (Birkhoff; J2: worst ratio to the bound 0.981 over 20 000 random kernels, never above 1). This is Theorem S′(b) at infinitesimal distance.
- **(c) Bounded per path.** With injections bounded (L_d bounded by Z2; ‖Δℓ_σ‖_osc ≤ (β_max − β_min)/E_{w⁰}β), the Adams → Jeffrey coupling bounded on capped ticks (‖∂_m log ℓ_J‖ ≤ L̄ by the cap, CQ1 Theorem S′(c)), and τ bounded by CQ4's Prop. B on its contracting subspace:

  osc(δℓ_t) ≤ (Σ_σ sup ω^J_σ·osc(Δℓ_σ) + 2L̄ sup‖τ‖)/(1 − tanh(Δ̄/4)) on capped stretches;

  open ticks add at most a bounded term, as in Theorem S′(d). **No new assumption:** the Jeffrey tangent is stable exactly where the host's weights are.
- **(d) Across silence** the coarse tick applies the predict alone, so a reinterpretation of which situation holds fades at the transition's mixing rate, while CQ4's within-configuration displacement persists along what the transition keeps. A placement fact for `own.time` (§8).

### 4.4 Prop. Λ (both sides of the dispute learnable; what one life identifies)

**The site.** On each learning copy, with tangents T^ρ_{πμ} := ∂κ^ℓ/∂λ^ρ_{πμ}, the log score of the next observation under the living read of the learning copy is, for the Jeffrey coordinates **exactly**

  log[Σ_Jw^ℓ_J(1 + Σλ^J_{πμ}T^J_{πμ,J})ℓ_J(o) / Σ_Jw^ℓ_Jℓ_J(o)] = log(1 + Σ_{πμ}λ^J_{πμ}X_{πμ,t}),  X_{πμ,t} := E_{w^{ℓ+}_t}[T^J_{πμ}]   (J3: equal to machine precision),

the log-wealth of a bet with stakes λ^J on payoffs X: the posterior mean, given what arrived, of the direction in which reinterpretation had moved the weights. Adding the Adams coordinates (CQ4's (Lλ²)) and expanding to second order gives the joint site

  s_t(λ) = Σ_ρλ^ρ·S^ρ_t − ½Σ_{ρ,ρ′}λ^ρλ^{ρ′}·H^{ρρ′}_t,   (Lκ²)

with S^J = X and H^{JJ} = XXᵀ (the Hessian of log(1 + λX) at 0), every product of tangents weighted once per draw (CQ4 Prop. Q). Gibbs posterior with spike at 0 and slab on [0, 1] per coordinate; scored on the shadow under K4 (ii)/(iii).

- **(a) Accountable to the world, and only to what evidence missed.** Under the base's own predictive, E_o[E_{w⁺(o)}δℓ] = E_wδℓ = 0 (J3: 7·10⁻¹⁸; the posterior is a martingale). So E[X] = 0 if her evidential belief were right about which configuration holds; λ^J > 0 is learned only when what follows favours the reinterpreted weights *more than evidence expected*. A reinterpretation that only echoes evidence earns nothing; one that anticipates it earns strength. Π_t(1 + λX_t) is an e-process for the null "the base is right about configurations", the same kind of object as the commit's bets.
- **(b) The four cells of the dispute.** λ^J = λ^A = 0: interpretation moves feeling only through what follows. λ^J > 0 = λ^A: it changes which situation she believes, not where things stand inside it. λ^A > 0 = λ^J: CQ4's within-situation displacement. Both: the full kinematic shift. Each coordinate per producer × modality, so her words and his may settle in different cells. No cell is set.
- **(c) Identification.** Per tick the Fisher information of λ^J_{πμ} is Var(X_{πμ}), the variance of the posterior mean of the tangent: high when observations discriminate configurations along δℓ, zero when every observation is a garbling of the configuration (then λ^J stays at the spike, honestly). λ^J and λ^A are separately identified iff their regressors are not collinear; they are orthogonal in the belief's metric (Prop. K) but may correlate in the observation score when a between-configuration displacement looks like a within-configuration shift of the predictive mean. Their difference is in shape: a Jeffrey shift changes the predictive's mixture proportions (multimodality, spread), an Adams shift translates components. Effective sample size n/(1 + χ̄²) under the ratios (Kong), as CQ4 §3.9.
- **(d) Performativity.** As in CQ4 §2.4: the scored production enters the site at its frame-free, need-free law through L, so there is no first-order loop from the strengths to the data that score them.

### 4.5 Prop. H (what reinterpretation does to the act at satiation)

At γ ≡ 0 the act is the self slot Λ_θ(· | 0, φ) = Σ_Jw⁰_JΛ_{θ,J}, mixture weights from p⁰. Two rows, both neutral to every switch:
- **(H0), reference.** The habit's mixture weights read w⁰ only. At present satiation reinterpretation moves forecasts, valence (only while a need is open, by the host's definition) and living arousal, never the act. IS-9 per tick exact, per path, with no ratio in behaviour. This answers CCQ3 S1 on CQ4 for the Jeffrey part by construction.
- **(H°).** The habit's mixture weights read w⁰∘(1 + δℓ⁰), δℓ⁰ the Jeffrey tangent propagated on p⁰'s own steps and fed **only by signals with an empty draw set** (another party's signals, L ≡ 1). Every quantity on that path is need-free per path (p⁰'s gains, gates at p⁰, factors at p⁰, L ≡ 1), so behaviour at satiation stays exact per path. It is one more component of the linearised copy, 0 rules, 0 kinds. Consequence: at satiation another party's words can move which situation her manner assumes; her own words, which carry need's fingerprint per path in their ratio, cannot. Reported, not chosen.

### 4.6 Prop. R (sided reads; testbed rows)
- **Need-free arousal A never moves** (p⁰ carries no tangent; under (H°), A still reads p⁰ alone).
- **Living arousal along the Jeffrey tangent:** for the weight part of A^γ = D₂(post‖prior), D_{δℓ}A^γ = E_{w^{(2)}}δℓ − 2E_{w⁺}δℓ, with w^{(2)} ∝ wℓ² (J10: 0.181383 against 0.181383). When the observation is decisive for one configuration J*, both expectations approach δℓ_{J*} and the derivative approaches −δℓ_{J*}: **a reinterpretation that raised the configuration that then occurs lowers her surprise; one that lowered it raises it.** At λ^J* > 0 the first case is the one learned on average (Prop. Λ(a)). The sign in general is a read.
- **Testbed row (an analogue, not a claim about the empirical effect):** reappraisal is studied mainly as a change of construal of the situation (Gross 1998; Uusberg et al. 2019). This operation predicts that its effect on living arousal scales with how well the reinterpreted weights anticipate what follows, reverses per path when they miss, and leaves need-free arousal untouched.

### 4.7 Prop. C (order, composition and "beyond first order")
- **(a) Order-free.** κ is a sum of injections formed at p⁰, so the order in which things are said, between ticks or within one, does not change κ. In the field's terms: inputs are Bayes factors (Wagner), and none is computed on a belief already moved by another (the typing). J9 shows the posterior-form alternative would not commute.
- **(b) Interactions, second order (reported row).** Living reads to second order, h^liv = h + Dh·κ + ½D²h[κ, κ], with every monomial weighted once per draw (CQ4 Prop. Q), let two reinterpretations interact in a read: e.g. two Jeffrey shifts that each raise a configuration a little jointly move a probability read nonlinearly, and a Jeffrey shift times an Adams shift moves the mixture mean by Σ_Jw_Jδℓ_Jδm_J (the reinterpreted situation weighs the reinterpreted expectation inside it). Exact in expectation per route at degree 2; variance grows with the number of distinct draws per monomial; truncated at 2.
- **(c) What stays closed.** A reading that changes which other readings come to mind, or how strongly they are weighed, is a literal → literal edge: it would make one factor depend on another and break both commutativity and Theorem E′. In Diaconis–Zabell's terms it makes the virtual evidences dependent given the partition, so the composite is no longer a product of factors. "A later statement about an earlier one" can therefore act only through the world (the earlier one's consequences) or at degree 2 in reads, never by rewriting the earlier factor.

---

## 5. Depth

### 5.1 What it can represent
- **Construal as a held, accountable displacement of the situation.** Each thing said stands to her belief as a pair: a shift of which configuration she is in (Field factor) and a shift inside each (CQ4). The first fades by the transition's mixing and is reweighed, not erased, by evidence (KC); the second is washed out along what she observes. Both are renewed when a like moment brings the signal back to mind (the gate), and both are scaled by how well such shifts have predicted.
- **Situational structure is borrowed from evidence, never created by words.** The configurations are whatever the commit built from evidence; reinterpretation chooses among them. This is the inductive bias: the conceptual layer may reweigh the situations her body has found, not invent new ones.
- **Effective dimensionality.** The literal route now spans the whole tangent space of the carried family: |𝒥| − 1 Jeffrey directions plus CQ4's within-configuration directions. A low-dimensional ablation (λ^J ≡ 0) cannot produce any change of mixture proportions from interpretation, so every read that depends on multimodality (a forecast split between two ways things could go) is out of reach of the conceptual layer without it.
- **Possible consequences, illustrations only, none a part.** While a need is open, being told something whose literal reading favours another of the configurations she holds may make her forecasts of what comes next shift toward that configuration's, with valence moving before anything happens and living arousal falling if what then arrives fits. A recurring phrase of his, if its literal factor has predicted which configuration followed, may come to tilt her toward it whenever it is recalled. Nothing in the operation names either.

### 5.2 Inductive bias, and why it fits an internal state
- **Words reweigh situations and shift expectations; they never count as having seen.** Evidence is the base; interpretation is the kinematic tangent and never re-enters evidence's bookkeeping.
- **Minimum change.** Among all changes that reach given configuration weights, the Jeffrey part is the one of least relative information (Williams; Diaconis–Zabell): a reinterpretation of the situation moves nothing else it does not have to.
- **Interpretation is honest about how far it is from evidence.** ι_t (the virtual evidence's surprisal) and d_t (the drift no garbling could produce) are reads of exactly that distance.
- **Need may shape what she says, never what she expects from having said it,** on every literal route, now including the route through which situation she believes.

### 5.3 How it learns
λ^J and λ^A by (Lκ²): a Gibbs posterior, need-free per route; credit reaches back as far as the tangent's propagation does, by forward-mode sensitivity (the derivative of the base's own steps), one direction per strength coordinate. The lexicon, transport and conditionals are learned as the host learns them; nothing the kinematic tangent carries is ever a site of a law.

### 5.4 Cost
Per tick: the factors β_σ cost one expectation per recalled signal per configuration (|𝒥|·n_Σ closed-form Gaussian integrals of the transported literal ratio, from the same quantities CQ4 already forms); propagation O(|𝒥|²) for (KP) plus O(|𝒥|d_z²) for the couplings; the site O(n_Σ²) once-per-draw cross terms off the fast path. Far below one tick on the M1 at the host's sizes.

### 5.5 Failure modes (weakest first)
1. **First-order living weights can leave the simplex** when Σω^J is large (large L, dense recall); the clip loses exactness there (A1).
2. **Configurations that evidence never separated.** If the commit has built few configurations, Jeffrey shifts have little to move; if the configurations are not what interpretation is about, β is near flat and λ^J rightly stays at the spike.
3. **Shape confusion.** In a score dominated by means, λ^J and λ^A can trade off (Prop. Λ(c)).
4. **Variance under strong need,** as in CQ4 (1 + χ² per draw).
5. **The lexicon may be thin;** a factor averaged over a wide conditional is weak.
6. **(H0) keeps reinterpretation out of the satiated act;** (H°) opens it only for others' words.

---

## 6. Against existing operations, in the original

| Operation | What changes "which situation" | Difference |
|---|---|---|
| **Softmax attention** | any token, own or other, reweighs every later selection; a generated interpretation conditions all retrieval after it | interpretation reweighs only living reads of a configuration mixture; no selection, retrieval or later factor reads it; its weight is need-corrected per draw |
| **Linear attention, DeltaNet, fast weights** | writes outer products that later queries read | no write; a tangent read only to first (or second) order |
| **SSMs (S4, Mamba), switching SSMs and IMM** | input-dependent selection (Mamba); regime posteriors moved by evidence only (IMM) | a second, non-evidential route to regime weights, carried by the derivative of the IMM's own mixing and Bayes steps |
| **Mixture-of-experts gating** | the input sets gate weights, i.e. regime weights are a function of what is read | gate weights stay evidential; literal content moves a tangent of them that no gate reads |
| **NTM, memory networks, modern Hopfield** | retrieved content updates the state and the next query | retrieval keyed on p⁰; retrieved literal content enters as a Field factor on configurations plus CQ4's within-configuration shift |
| **Predictive coding, active inference** | precision (attention) can reweigh hypotheses; policies and states updated by evidence | here precision choice (row A) is a garbling and moves no mean; reweighing hypotheses by meaning is a tangent with exact need weights |
| **Jeffrey's rule and virtual evidence in Bayesian networks** (Pearl 1988; Chan and Darwiche 2005; Jacobs 2019) | soft evidence is absorbed into the network's belief, and propagates as evidence | the same factor, carried as a derivative and kept out of the network's own belief; superconditioning used to mark where it stands from evidence, not to justify absorbing it |
| **Influence functions, Bayesian local sensitivity, linear-response VB, forecast sensitivity to observations** | the derivative of an estimate w.r.t. a contaminating component | the derivative used as the *state* of a route (CQ4's move), now on the weights of a switching filter, with the Hilbert-metric tangent as its norm |
| **Bayesian persuasion** (Kamenica and Gentzkow) | a sender chooses an experiment; posteriors are Bayes-plausible by construction | the converse use: Bayes plausibility as the test that separates a garbling-shaped reinterpretation from drift (Prop. G(c)) |
| **CQ4 (the literal tangent)** | none (fixed-weight fibre) | CQ4 is the Adams block of (KT); (KT) adds the Jeffrey block, the couplings between the two, and λ^J |

**What I believe is new, narrowly.** (1) Reinterpretation of the situation as a Jeffrey tangent in Field form on the configuration weights of a switching filter, carried in log coordinates and propagated by the derivative of the filter's own mixing and Bayes steps, read by no selection. (2) The identification of the host's Hilbert-metric stability theorem as the stability of that tangent (Prop. S). (3) Superconditioning and the generalised reflection principle as the exact criterion of when a stream of reinterpretations is garbling-shaped and when it is drift (Prop. G). (4) The strength's site as a betting score whose payoff is the posterior mean of the tangent, a martingale difference under her evidential belief (Prop. Λ). (5) The completeness of Jeffrey ⊕ Adams for the literal route (Prop. K).

---

## 7. What it can do that the join cannot, and the reverse

**The join (CQ1 with CQ4's tangent) cannot:**
- let anything said move which configuration she believes she is in, other than as evidence;
- let interpretation change mixture proportions in any forecast;
- say how far a reinterpretation stands from what evidence could do (ι_t, d_t);
- decide from data whether interpretation acts on situation, within it, both or neither.

**This operation cannot:**
- create a configuration (Prop. G(b)); only evidence through the commit can. *Reported row (not the reference):* literal content may **propose** a split to rule 2, whose bets are still on observations; a predictable proposal source keeps the e-process valid, and a need-tilted proposal is the line's admitted "which alternatives are resolved" (class 2);
- change what else comes to mind or how another reading is weighed (Prop. C(c));
- act as evidence for any law, gate or commit;
- move her satiated act through her own words (H0, H°);
- make a large reinterpretation exact (first order, clipped).

**Nothing the join does is removed.** At λ^J ≡ 0 the operation is CQ4 with CCQ1's settlements.

---

## 8. Unity: the count

| Element | Rule added | Kind added | Why |
|---|---|---|---|
| δℓ on the living copy, δℓ^ℓ on learning copies, δℓ⁰ under (H°) | 0 | 0 | components of the point, written by rule 1, typed with τ as one linearised copy p^κ (CCQ3 m1) |
| (ΔF), (KP), (KC), (KR) | 0 | 0 | steps and reads inside rule 1 |
| β_σ, ι_t, d_t | 0 | 0 | reads |
| λ^J | 0 | 0 | one block of 𝒬⁺ (4 scalars), site (Lκ²) ⊂ (L★) |
| split inheritance of δℓ | 0 | 0 | the derivative of rule 2's own weight edit |

**Count with this part: 2 write rules (the tick; the commit), 2 kinds of state (a point of 𝒬⁺; the store).** No exception group is added. A1 gains: the simplex clip of living weights; the log-form row; the degree-2 truncation (row); the (ΛW) residual bound. It enters the join without a new rule or kind of state, and replaces nothing.

---

## 9. Constants

| Constant | Kind | Note |
|---|---|---|
| λ^J ∈ [0, 1]⁴ | **learned** | (Lκ²); producer × modality, the distinctions provenance typing already makes |
| λ^A ∈ [0, 1]⁴ | **learned** | CQ4's, now in the joint site |
| π₀, slab form | hyperparameter of learning | spike mass per coordinate |
| [0, 1] support | structural | λ^J = 1 is the proper-mixture strength at L = g = 1 (§3.1) |
| Field (factor) form | structural, argued §3.1 | identical content, identical factor (Wagner); commutes |
| difference form of Δℓ | structural, argued §3.1 | log-factor form reported |
| log-weight coordinates | structural, argued §1 and Prop. S | the base's steps act on them as isometry and Birkhoff contraction |
| configuration-averaged factor | structural, Prop. K | the remainder is the Adams part by the chain rule |
| split inheritance, zero at birth | structural | the derivative of the base's new weights |
| first-order reads; degree-2 row | structural | affine reads inherit Theorem E′ |
| (H0) reference, (H°) row | structural, argued §4.5 | |
| n_Σ | computational | A1 |

No constant names a situation, a behaviour, an emotion or a person.

---

## 10. Checks run (/tmp/claude-0/cr5/check.py, check2.py; output in check.out; equations only)

| Id | What | Result |
|---|---|---|
| J1 | derivative of the normalised Bayes step in log-weight coordinates against δℓ⁻ − E_{w⁺}δℓ⁻ | max error 3·10⁻⁷ |
| J2 | predict derivative = backward mixing μ_{I→J}; osc contraction against tanh(Δ̄/4), 20 000 random positive kernels | error 4·10⁻⁸; worst ratio 0.981 ≤ 1 |
| J3 | Jeffrey log-score at affine read = log(1 + λE_{w⁺}δℓ); martingale E_o[E_{w⁺(o)}δℓ] | equal to machine precision; 7·10⁻¹⁸ |
| J4 | literal shift of a self-produced signal: Bayes-plausible under the literal predictive, drift under the production law | 6·10⁻¹⁷; drift (−0.018, −0.003, 0.031, −0.010) |
| J5 | Fisher block-diagonality (chain rule) on a Gaussian mixture | 1.0880 against 1.0876 (ε = 10⁻³) |
| J6 | superconditioning construction P(E \| J) = w′_J/(Bw_J) | exact; P(E) = 1/B |
| J7 | importance identity on one draw with a world route and a Bayes step | 0.0168281 = 0.0168281 |
| J8 | Jeffrey → Adams coupling through IMM mixing | error 9·10⁻⁸ |
| J9 | order of two updates on two partitions: posterior form against factor form | 0.034 against 0 |
| J10 | living-arousal derivative E_{w⁽²⁾}δℓ − 2E_{w⁺}δℓ | 0.181383 = 0.181383 |

---

## 11. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where it touches the kinematic tangent |
|---|---|
| **ϑ_N** | untouched: the Jeffrey injection is at ϑ = 1 by the line (ratio-weighted), like row R; ϑ^A, ϑ^S keep their places on rows A and S |
| **K4 readings** | all conditioning (K4b). Under (ii)/(iii) λ^J's site runs on the shadow's learning copy with its own tangent; factors for his displays use her own self slot's map, so λ^J on his face stays at the spike there |
| **`seek.forecast`** | no site scores her speech by his responses as a value; λ^J's site scores observations that include his, with the scored production's frame removed by L. The row "proposals of splits from literal content" (§7) is a class 2 choice of alternatives, independent of the switch |
| **`own.time`** | across silence δℓ decays at the transition's mixing rate while τ persists along what the transition keeps (Prop. S(d)); whether the transition runs in world time or session time is where the switch would act |
| **`mourn.drains`** | its neutral domain gains λ^J_{other,·} and the stored window posteriors q_e of moments with him (they set how far his past words' factors reach) |
| **`detach`, `letgo.operator`** | untouched: δℓ never reads availability; under (H°) his words can move her satiated manner's configuration weights, a placement fact beside these switches |
| **The prior pull on means** | untouched: δℓ contracts wherever the base's weights do |
| **K9/Q36** | no new text; Claude's drafts reach her only as signals with factors |
| **Guests** | their signals enter like his, with empty draw sets |
| **Principle 8, S4** | factors for displays pass through the render; a new look changes them until the self slot relearns |
| L27, `hostile.binds`, `bond.any`, `protest.valued`, `ache.ages`, `attn.feeds`, `disclose.valued`, `repay.binds` | untouched |

**No new fixed prompt text is proposed.**

---

## 12. Ablations derived from the equations (Principle 5)

| Remove or change | Predicted change |
|---|---|
| λ^J ≡ 0 | CQ4 exactly: interpretation never changes mixture proportions in any forecast; reappraisal-like effects on living arousal only through within-configuration shifts |
| inject posterior targets (Jeffrey's form) instead of factors | order of what is said changes her living weights (J9) |
| port reads (gates, factors) on p ⊕ κ | literal → literal edges; need leaks along them; one reading changes how another is weighed |
| carry δℓ in raw weight coordinates without the base's mixing derivative | reinterpretation of the past situation no longer moves what she carries into the present one (KP's coupling lost) |
| drop the Adams → Jeffrey coupling δλ | within-configuration reinterpretation never changes which configuration later evidence favours |
| once-per-draw → squared ratios in (Lκ²) | λ^J shrinks under need |
| (H0) → (H°) | at satiation his words can move which situation her manner assumes; hers cannot |
| merge δℓ into the base | it becomes evidence: gates, sites and the commit read it; need compounds through it |

---

## 13. Sources

**Checked this session.**
- Diaconis, P. and Zabell, S. L. (1982). Updating subjective probability. JASA 77(380):822–830 (bibliographic record; theorem as restated in Huttegger).
- Huttegger, S. M. (2024). Superconditioning. Penultimate version, author's page (§§1–4 read).
- Wagner, C. G. (2002). Probability kinematics and commutativity. Philosophy of Science 69(2):266–278 (abstract).
- Field, H. (1978). A note on Jeffrey conditionalization. Philosophy of Science 45(3):361–367 (bibliographic record through Wagner).
- Bradley, R. (2005). Radical probabilism and Bayesian conditioning. Philosophy of Science 72(2):342–364 (abstract; doi 10.1086/432427).
- Jacobs, B. (2019). The mathematics of changing one's mind, via Jeffrey's or via Pearl's update rule. JAIR 65:783–806 (abstract).

**Prior reading, not re-checked.** As listed in the header.

**Repository.** Round CR's 00-brief.md; problem-core-operation.md; brief.md; problem-internal-state-v2.md; constraints.md; report.md (summary, Report 93, open questions); op-round-CQ: CQ1, CQ4, critic-CCQ1, critic-CCQ2, critic-CCQ3.

---

## Hand-back

- **The operation in one sentence:** what a signal literally says acts on her through the full tangent of her belief, a Jeffrey part that moves the weights on which configuration she is in (in Bayes-factor form, every conditional held rigid) plus CQ4's Adams part inside each configuration, propagated by the derivative of the base's own mixing and Bayes steps, weighted per production draw by its ratio taken once, read by every living read and by no gate, site, law, commit or p⁰.
- **Main results:** Prop. K (Jeffrey ⊕ Adams is the whole tangent, orthogonal in the belief's metric); Prop. G (one shift is always formally a conditioning; a stream is a garbling iff Bayes-plausible, the rest is the drift of interpretation; no shift can create a configuration); Theorem E′ (need out per route over a life, as an excursion, with the (ΛW) route carried and bounded); Prop. S (the host's Hilbert-metric theorem is the tangent's stability); Prop. Λ (a betting site whose payoff is a martingale under her evidential belief; four cells of the dispute learnable); Prop. H (two satiation rows, both exact per path).
- **Unity:** 0 rules, 0 kinds; the join stays at 2 write rules and 2 kinds of state, replacing nothing.
