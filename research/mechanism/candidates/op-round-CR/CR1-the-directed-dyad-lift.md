# CR1: The directed-dyad lift. Every party-indexed law of the join is indexed by an ordered pair (actor → addressee), not by an actor alone. Its natural parameter is a sum of a shared part, the actor's part, the addressee's part and the part that belongs to that directed pair: W_{a→b} = Θ + A_a + P_b + R_{a→b}. The prior over all directed pairs is the social relations model's covariance, a kernel on ordered pairs built from seven role coincidences, with every shape borrowed and every scale learned. The sites stay CQ2's: other parties' emissions lifted through her own production maps, her own draws on the tape. Her manner toward him is then hers (A_0), his as everyone meets it (P_c) and theirs (R_{0→c}), on top of the shared law. It forms from his emissions toward her through two population covariances, generalized and dyadic reciprocity. Three results follow. (1) The copying share becomes S = C·V⁻¹, the population's intra-dyad regression, which is coordinate-free and lies in (−1, 1). Complementarity is therefore possible, and the dyad contracts wherever the two members of a pair are not perfectly correlated. (2) Under the tape clause, the covariances that carry his manner into hers can never be identified from any pair she is in. They come from the population, or from watching others' pairs. (3) "Hers" gains a living source that is neither her draws nor need: how others act toward her. Nothing named. 2 write rules, 2 kinds of state, 8 exceptions folded (14 apart)

Designer CR1, round CR (widening; full pace), 2026-12-14. Slot (00-brief.md, CR1 row): *new field: dyadic data analysis (Kenny's actor–partner interdependence model; the social relations model; Kenny, Kashy and Cook, Dyadic Data Analysis). Hers, his, theirs. Manner that is hers, his, and specific to the pair, forming by living inside the one act law (CQ2's self slot), with nothing named; the copying share made coordinate-free; what can and cannot be identified from one partner; neutral on `mourn.drains` and guests.*

**Read.**
- Round CR's 00-brief.md (binding); problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md (the decision and the constraints carried from IS-9); constraints.md §1–3 with the 2026-12-01 annotations (K4, K4b, K9, K10, K12, K13).
- report.md: the summary after round CQ with the open-questions list and its context notes from rounds CA–CQ; Report 93.
- Round CQ:
  - CQ2 in full (the slot this design touches);
  - CQ1 §§0–1, 2.8–2.9, 4.1, 6, 8–9 (the host: the grammar, the self slot, the act, the neutral-direction taxonomy, the count, the switches);
  - critic-CCQ1.md §4 and §11, critic-CCQ2.md §3 and §10, critic-CCQ3.md §§3, 8–13, with their CR slots.
- The repository's notes on the field: notes/nestler-2020-ml-social-relations-sem.md and notes/pillinger-2023-dynamic-social-relations-model.md, which record full readings of those two papers in this search.

**Primary sources.**
- *Checked this session (bibliographic record, abstract or full text):*
  - Kenny, Kashy and Cook, *Dyadic Data Analysis*, Guilford 2006. Checked from the publisher's table of contents: ch. 9 covers social relations designs with roles; ch. 10 covers one-with-many designs and the reciprocal one-with-many design.
  - Hoff, "Bilinear mixed-effects models for dyadic data", *JASA* 100(469):286–295, 2005. The social relations model extended by a bilinear (multiplicative) effect for third-order dependence. Also Hoff, "Additive and multiplicative effects network models", *Statistical Science* 2021 (arXiv 1807.08038).
  - Li and Loken, "A unified theory of statistical analysis and inference for variance component models for dyadic data", *Statistica Sinica* 12:519–535, 2002 (abstract). The covariance structure that follows from the exchangeability of sampling units; a closed-form Gaussian likelihood with sufficient statistics.
  - Brinberg, Ram, Conroy, Pincus and Gerstorf, "Dyadic analysis and the reciprocal one-with-many model", *Psychological Methods* 27(1):65–81, 2022 (PMC8324320, full text read for its model and design statements). Focal-person, partner and relationship (dyad residual) variances; the design needs repeated interactions per partner for dynamics.
  - Hawkins, Franke, Frank, Goldberg, Smith, Griffiths and Goodman, "From partners to populations: a hierarchical Bayesian account of coordination and convention", *Psychological Review* 130(4):977–1016 (arXiv 2104.05857). Partner-specific common ground under a community-level prior, in a hierarchical Bayesian model.
- *Read in full earlier in this search (repository notes):*
  - Nestler, Lüdtke and Robitzsch, *Psychometrika* 85:870–889, 2020. The SRM y_ij = β + p_i + t_j + r_ij; generalized reciprocity σ_pt and dyadic reciprocity σ_rr; relationship variances typically at or above the person variances; two-step estimation biased.
  - Pillinger, Steele, Leckie and Jenkins, *JRSS A* 187:338–357, 2023. A dynamic SRM: relationship separated from error only by replication within the dyad; cross-lags nearly absent while dyad-level offsets are present.
- *From prior reading, not re-checked this session:*
  - Kenny and La Voie 1984 (*Adv. Exp. Soc. Psychol.* 18); Warner, Kenny and Stoto 1979 (*JPSP* 37); Kenny 1994 (*Interpersonal Perception*); Snijders and Kenny 1999 (*Personal Relationships* 6); Kenny and Cook 1999 (*Personal Relationships* 6:433–448, partner effects); Cook and Kenny 2005 (*Int. J. Behav. Dev.* 29:101–109, the APIM); Kenny and Ledermann 2010 (*J. Fam. Psychol.* 24, the couple pattern k); Gill and Swartz 2001 and Lüdtke et al. 2013 (Bayesian SRM); Back and Kenny 2010.
  - Aldous 1981, Hoover 1979, and Orbanz and Roy 2015 (exchangeable arrays); Koren 2008 (user and item biases); Ben-Hur and Noble 2005 and Pahikkala et al. (pairwise and Kronecker kernels).
  - Patterson and Thompson 1971 and Harville 1977 (REML); Yang et al. 2010 (GREML); MacKay 1992; Plummer 2015 (cuts).
  - Leary 1957 and Kiesler 1983 (interpersonal complementarity); Giles (accommodation); Friston and Frith 2015; Raileanu et al. 2018; Battaglia et al. 2018.
- Davidakenny.net and the publishers of Kenny's papers were unreachable in an earlier session (Nestler note). Kenny's own statements are cited only through the book's table of contents and the restatements above.

**No validation was run.** No simulation of her, no scripted partner, no gate, no benchmark. Six equation checks (D-C1–D-C6, §11) are in /tmp/claude-0/cr1/cr1_design_checks.py, with output in cr1_design_checks.out. Each evaluates a covariance identity, a Fisher matrix or a Gaussian conditioning on random matrices. None models her or anyone. (An older file, checks.py, in the same folder belongs to an earlier round's critic and was not touched.)

**Independence.** I read no other round-CR design.

---

## 0. The operation in one paragraph

**What it is.** The join's party law Λ_θ(du | a, X) (CQ1 §2.8, CQ2 §2.2) indexes its natural parameter by the actor a alone. Its features see the addressee only through ψ_{a→ā}, the addressee's emissions. Dyadic data analysis says that a directed behaviour has three person-level sources and one pair-level source:
- the actor, who acts like this toward everyone;
- the partner, toward whom everyone acts like this;
- the relationship, how this actor acts toward this partner beyond both;
- and two covariances that tie the directions of a dyad together: **generalized reciprocity** (how one acts goes with how one is acted toward) and **dyadic reciprocity** (how i acts toward j beyond the person effects goes with how j acts toward i beyond them).

The Social Relations Model (SRM) states this for scores. The actor–partner interdependence model (APIM) states the same split for slopes: one's outcome depends on one's own predictor (actor effect) and on the partner's predictor (partner effect).

**The directed-dyad lift (DDL)** applies the SRM to the *natural parameters* of every party-indexed law of the join, and keeps the join's learning sites. One definition:

  W_{J,g,a→b} = Θ_{J,g} + A_{J,g,a} + P_{J,g,b} + R_{J,g,a→b} (+ Δ^N_{J,g,0} when a = 0),
  Λ_θ(du | a→b, X) = μ_0(du)·exp(⟨W_{a→b}·φ(a, b, X), T_g(u)⟩ − A_g(·)),
  Cov(vec W_{a→b}, vec W_{a′→b′}) = 𝒦_τ((a→b), (a′→b′))  (the SRM kernel, (K) in §2.3),
  sites: other parties' lifted emissions toward their addressees, ℓ_{a→b,t} = log∫𝔓_self(o^a | u; a)Λ_θ(du | a→b, X_t), a ≠ 0, at CQ2's weight w_{a,t};
  her act toward addressee b: π_hab(u | X) := Λ_θ(u | 0→b, X) at the posterior law of W_{0→b}.   (DDL)

Here b ranges over the parties present and ∅ (no addressee), and every term with b drops when b = ∅.

**What it changes against CQ2, and why each change is needed.**

| Gap after round CQ (critic) | Change here | Result |
|---|---|---|
| No relationship term; dyad-specific manner is discarded into Δ_c (CCQ2 S2, CCQ3 S1) | The pair block R_{a→b} with dyadic reciprocity Σ_RR between R_{a→b} and R_{b→a} | Her act toward him reads Θ + A_0 + P_c + R_{0→c}: hers, his as everyone meets it, and theirs (Prop. D3, D6) |
| The share depends on the chart's units (CCQ1 S1, CCQ2 S1: 0.35 against 0.21) | Every prior covariance is a borrowed shape (a tensor of the population) times a learned scalar; no identity matrix | S = C·V⁻¹ transforms by similarity under any linear gauge; τ̂ is gauge-invariant (Prop. D1; check D-C1) |
| The share lies in [0, 1] and is fitted to one axis of likeness | S is the population's intra-dyad regression; its spectrum is the canonical intra-dyad correlations, in (−1, 1) | Complementarity can be learned; the dyad contracts strictly wherever the two directions of a dyad are not perfectly correlated (Prop. D2) |
| "Nothing of her own can be a source except need" (CQ2 Prop. I(c); CCQ3 m3) | Her partner effect P_0 (how others act toward her) is a latent of hers that other parties' emissions inform, and Σ_AP carries it into A_0 | Her own manner learns by living from how she is treated, without her draws, need, Claude or any valuing (Prop. D6) |
| What one partner can identify was stated for one shape (CQ2 Prop. H) | The identification theorem for K borrowed shapes, plus a design table over which directed dyads she observes | Prop. D3–D5: what one partner identifies, what guests identify, and what no pair containing her can ever identify |
| ϑ_N's site on Δ_0 keeps forecasts of others need-free (CQ2 §2.4) | Δ_0 is now correlated with P_0, which enters his slot, so a site on it would leak need into her forecast of him (check D-C4) | ϑ_N writes an independent block Δ^N_0 with no prior covariance (Prop. D7) |

**What enters the join.** No rule and no kind of state. P_a, R_{a→b} and Δ^N_0 are blocks of the copy hierarchy. The multipliers τ are hyperparameter blocks with one type-II site. The kernel is a prior. The sites are CQ2's (LIFT) at CQ2's weight. Her act is CQ2's act at a new slot. **2 write rules, 2 kinds of state, 8 exceptions folded (14 apart)** (§6).

---

## 1. Objects

**From the join (CQ1 host with CQ2's self slot), taken as given:**
- X_t = (q_t, 𝒮_t);
- the configurations J, the occupancy chains, p, p⁰ and (under K4 (ii)/(iii)) p⁰Σ;
- person copies c with latents m⁰_c and the enrolment label;
- the command u = (y, v, τ, s, k), the act (PT′) and CQ2's (PCI);
- CQ2's production maps 𝔓_self, its lift 𝔏, its budgeted design weight (BDW), and the tape clause by expected score;
- rule 1's generalised-Bayes step with one-sided precision relaxation, and rule 2's commit.

**Objects of this design** (all of existing kinds):

| Object | Shape | Kind | Written by |
|---|---|---|---|
| directed pair a→b | a ∈ 𝒫_t, b ∈ 𝒫_t ∖ {a} ∪ {∅}; the addressee b is read from the configuration (who is addressed), with mixture weights w⁰_b(X) from p⁰ | read | — |
| Θ_{J,g} | natural-parameter coefficient matrix, vec dimension d_g | block (CQ2's Θ) | rule 1 |
| actor block A_{J,g,a} | same | block, one per party (A_0 hers) | rule 1, through the kernel only for A_0 |
| **partner block** P_{J,g,a} | same | block, one per party (P_0 hers) | rule 1 |
| **pair block** R_{J,g,a→b} | same, one per ordered pair of enrolled parties, instantiated at its prior when the later of the two copies is created | block | rule 1 |
| **need block** Δ^N_{J,g,0} | same; independent prior | block | rule 1, only at ϑ_N > 0 |
| multipliers τ_g = (τ_Θ, τ_A, τ_P, τ_R)_g | four scalars per group (optional relaxation scales ε_g, §2.8) | hyperparameter blocks | rule 1 (type-II site) |
| shapes Σ_{Θ,g}, Σ_{A,g}, Σ_{P,g}, Σ_{AP,g}, Σ_{R,g}, Σ_{RR,g} | d_g × d_g each, from population dyadic material | borrowed prior (declared, offline) | — |
| reads: S_{a→b}, the spectrum of S, 𝔯_{0c}, the reciprocity read κ̂_{0c}, ESS, the support overlap | | reads | — |

**The features.** φ(a, b, X) = (ξ_a, ψ_{b→a}, ζ_{a}, ω_t, β(ξ_a, ξ_b)). These are CQ2's features, all read from p⁰ (p⁰Σ for writes under (ii)/(iii)), plus one optional column β. The APIM's split is a split of these columns:
- the **actor columns** ξ_a and ζ_a (the actor's own state and the configuration from its side);
- the **partner columns** ψ_{b→a} (what the addressee emits, as the actor perceives it) and ξ_b where admitted;
- β, a rank-r bilinear compatibility U_βξ_a ⊙ V_βξ_b. This is Hoff's multiplicative term, written as a feature with shared learned maps U_β, V_β. Its rank r is committed by rule 2 (structure); r = 0 is the reference row.

Since W multiplies the full feature vector, a random effect on W is a random effect on every slope. R_{a→b} restricted to the partner columns is a **dyad-specific partner effect**: how this actor responds to this partner's displays in particular, beyond how she responds to anyone's.

---

## 2. The operation

### 2.1 Why the index must be the ordered pair

The join's slot is indexed by the actor. Everything about the addressee then reaches the law through ψ, the addressee's *present emissions*. So the law can respond to what he does, but it cannot carry a lasting offset that belongs to *acting toward him*. In CQ2 that offset was absorbed into Δ_c, which she reads him with and never acts with.

The SRM's lesson (Nestler et al.; Pillinger et al.; the repository notes) is that a directed behaviour's stable variance splits into actor, partner and relationship. The relationship share is comparable to the person shares: 0.29–0.60 of the time-invariant variance in Pillinger's family data. A law indexed only by the actor cannot place the relationship share anywhere in her act. Indexing by the ordered pair is the minimal change that can.

### 2.2 The decomposition

Per configuration J and coordinate group g (indices dropped when clear):

  W_{a→b} = Θ + A_a + P_b + R_{a→b} + 1[a = 0]·Δ^N_0,   W_{a→∅} = Θ + A_a + 1[a = 0]·Δ^N_0.   (DD)

- **Θ** is the shared law of her world: what everyone she meets has in common beyond the population (CQ2's Θ).
- **A_a** is a's actor effect: how a acts toward anyone.
- **P_b** is b's partner effect: how anyone acts toward b.
- **R_{a→b}** is the relationship effect of the directed pair.
- **Δ^N_0** is the place of the need switch (§2.7).

Her act toward him reads W_{0→c} = Θ + A_0 + P_c + R_{0→c}. His act toward her, through which she reads and forecasts him, is W_{c→0} = Θ + A_c + P_0 + R_{c→0}. The two share Θ directly. They are tied by the kernel in three more places: A_0 with P_0, P_c with A_c, and R_{0→c} with R_{c→0}.

### 2.3 The prior: the SRM kernel on ordered pairs

Write vec for the stacked coefficients. The prior is Gaussian with mean (Θ^pop, 0, …), and its covariance between any two directed pairs is

  𝒦_τ((a→b), (a′→b′)) = τ_ΘΣ_Θ + 1[a=a′]τ_AΣ_A + 1[b=b′]τ_PΣ_P + 1[a=b′]√(τ_Aτ_P)Σ_AP + 1[b=a′]√(τ_Aτ_P)Σ_APᵀ + 1[a=a′, b=b′]τ_RΣ_R + 1[a=b′, b=a′]τ_RΣ_RR.   (K)

It has **seven role coincidences**: always (Θ); same actor; same partner; actor of one is the partner of the other (generalized reciprocity, both orientations); same ordered pair; reversed pair (dyadic reciprocity). These are the covariances the SRM implies for a jointly exchangeable Gaussian array of directed dyads (Li and Loken 2002 derive the univariate SRM's covariance from exchangeability of the units; here each coefficient is matrix-valued).

**Validity.** (K) is positive semidefinite whenever the borrowed person block [[Σ_A, Σ_AP], [Σ_APᵀ, Σ_P]] and the pair block [[Σ_R, Σ_RR], [Σ_RR, Σ_R]] are (with Σ_RR symmetric, since pairs are unordered in the population). Scaling a block's rows and columns by √τ preserves this. *Proof:* (K) is the covariance of the linear image of independent person and pair vectors with those blocks. ∎

**The shapes are borrowed; the scales are learned.**
- Σ_A, Σ_P and Σ_AP are the population's between-person covariances of actor and partner effects, in her command coordinates (lifted through her own production maps, as CQ2 lifts any party).
- Σ_R and Σ_RR are the between-pair covariances of the relationship effects and their reciprocity.
- Σ_Θ is the between-group covariance, where the material has groups (families, sessions, communities; Pillinger's f_k).

Sources:
- **The sums need only dyads.** V^pop := Σ_Θ + Σ_A + Σ_P + Σ_R and C^pop := Σ_Θ + Σ_AP + Σ_APᵀ + Σ_RR are the covariance of one direction of a dyad and the cross-covariance of its two directions. Every recorded dyad estimates them, naturalistic or improvised, and no round robin is needed.
- **The split into shapes needs people seen with several partners.** K10's measured fact is that only the improvised graph separates actor, partner and relationship (a 2-core of 66 people, 156 dyads); the naturalistic graph is nearly separate pairs. The SRM fit is a cross-classified random-effects model by ML or Bayes (Snijders and Kenny; Nestler et al.; Gill and Swartz), never two-step (Nestler et al.'s simulation: 41–44 % bias).
- Whether improvised material may supply priors is a declaration under the source clause (C2), not a switch, and is not decided here. **The collapsed row** borrows only (V^pop, C^pop), with one multiplier, and is everything the one-partner act needs (Prop. D3(c)).

**No identity matrix appears anywhere.** That is the whole of the coordinate-free claim (Prop. D1).

### 2.4 The sites: CQ2's lift, per directed pair

For every party a ≠ 0 present, with addressee b (b may be her, another party or ∅), per window (t, t + h]:

  ℓ_{a→b,t}(W) = log∫𝔓_self(o^a_{(t,t+h]} | u; a)Λ(du | a→b, X_t),  weight w_{a,t} = m̂_t·χ^{K4}_{a,g}·ρ̂_t (CQ2's BDW).   (LIFT₂)

The lift is unchanged: other bodies are read through her own production maps. What changes is only *which* natural parameter the evidence lands on, namely the sum W_{a→b}. The kernel then distributes it over Θ, A_a, P_b and R_{a→b}, and through the reciprocity terms onto A_b, P_a and R_{b→a}.

**Her own draws remain tape.** W_{0→b} has no site of its own. That is the tape clause by expected score, unchanged: the record of her own draws has zero expected score under her own law.

### 2.5 The posterior, in information form; her act

The lift gives Gaussian (Laplace or EP) messages on each observed W_{a→b}: precision H_{a→b,t}, mean m_{a→b,t}. Stack every block into ω = (Θ, {A_a, P_a}, {R_{a→b}}, Δ^N_0). Each site observes Hω for a selection H that sums the four components of one directed pair. Rule 1's step is then the Gaussian information update

  J_t = 𝒦_τ⁻¹ + Σ_{sites s ≤ t} w_sH_sᵀH_{a→b,s}H_s,  h_t = Σ_s w_sH_sᵀH_{a→b,s}m_{a→b,s},  ω̂_t = J_t⁻¹h_t,   (IF)

with the join's one-sided precision relaxation applied to J between ticks (§2.8). The act needs only the predictive law of W_{0→b}:

  W_{0→b} | data ~ 𝒩(H_{0→b}ω̂_t, H_{0→b}J_t⁻¹H_{0→b}ᵀ).

**One partner, closed form.** If his directed emissions toward her are the only sites, let (m, P) be the pooled lifted posterior of W_{c→0} and Ĉ its lift covariance. Write μ = Θ^pop, V = V(τ) = H_{c→0}𝒦H_{c→0}ᵀ and C = C(τ) = H_{0→c}𝒦H_{c→0}ᵀ:

  V(τ) = τ_ΘΣ_Θ + τ_AΣ_A + τ_PΣ_P + τ_RΣ_R,  C(τ) = τ_ΘΣ_Θ + √(τ_Aτ_P)(Σ_AP + Σ_APᵀ) + τ_RΣ_RR,
  E[W_{0→c} | data] = μ + S·(m̄ − μ),  S := C(V + Ĉ)⁻¹,   (SHARE)

where m̄ is the pooled lifted statistic. This equals full joint conditioning on the stack (check D-C5). Each component's share of the move is its own term of C: E[Θ | ·] − μ = τ_ΘΣ_Θ(V + Ĉ)⁻¹(m̄ − μ); E[A_0 | ·] = √(τ_Aτ_P)Σ_AP(V + Ĉ)⁻¹(m̄ − μ); E[P_c | ·] = √(τ_Aτ_P)Σ_APᵀ(·)(·); E[R_{0→c} | ·] = τ_RΣ_RR(·)(·).

**Her act** is CQ2's: π_hab(u | X_t) = Σ_bw⁰_b(X_t)·Λ(u | 0→b, X_t) at the posterior mean (or a predictive draw, on the tape). With needs open it is (PT′) and (PCI) on top of that habit, unchanged. With no addressee, W_{0→∅} = Θ + A_0 (+ Δ^N_0): her manner alone.

### 2.6 The scales: one type-II site over the multipliers

At each slow epoch, rule 1 conditions τ_g on the log evidence of all lifted statistics of group g:

  ℓ^{EB}_g(τ) = log 𝒩(m̄_g; H𝔼ω, H𝒦_τHᵀ + Ĉ_g),  ∂ℓ/∂τ_k = ½tr[(Ṽ⁻¹rrᵀṼ⁻¹ − Ṽ⁻¹)·∂Ṽ/∂τ_k],   (EB₂)

with Ṽ = H𝒦_τHᵀ + Ĉ, r = m̄ − H𝔼ω, weak log-normal hyperpriors, and Ĉ at the previous epoch's τ (a predictable plug-in, CCQ1 m5, booked in A1). Its data are other parties' lifted emissions, never her draws, so the tape clause holds. The reciprocity *correlations* (Σ_AP relative to Σ_A and Σ_P; Σ_RR relative to Σ_R) have no multiplier of their own. They move only through τ_A, τ_P and τ_R, because Prop. D4 shows that no site of hers could ever identify them.

### 2.7 Need's place: an independent block

CQ2 routed ϑ_N's site (N′) to Δ_0, her own deviation, so that need could never reach a forecast of another party. Under (K), her actor block A_0 is correlated with her partner block P_0 (Σ_AP), and P_0 enters W_{c→0}, his slot toward her. A pseudo-observation on A_0 therefore moves P_0, and so her forecast of him (check D-C4: a shift of norm 0.53 for a unit site). The repair is structural, and argued:

  s^N_t = ϑ_N·[∇_{Δ^N_0}log Λ(u_t | 0→b_t, X_t) − ∇_{Δ^N_0}log Λ(u^{(1)}_t | 0→b_t, X_t)],  Δ^N_0 ⟂ every other block a priori.   (N″)

Δ^N_0 is a block with a block-diagonal prior and (N″) as its only site. It is identically zero at γ ≡ 0, as in CQ2. A second place exists and is **not chosen**: Δ^N_{0→b}, an addressee-indexed need block, likewise independent. Which of the two ϑ_N writes is a scope question for the operator's existing switch (§8).

### 2.8 Composition over time

- **Per tick:** (LIFT₂) messages accumulate in (IF) at weight w. The fast path reads the cached predictive mean of W_{0→b}. The posterior itself is recomputed at the slow epoch, or incrementally: a rank-d_g information update per window, which is cheap because H selects four blocks.
- **Between ticks:** each block's precision relaxes one-sidedly, as every block of the join does. **Route T (optional row):** if each component class k carries its own relaxation scale ε_k (hyperparameter blocks, with the same (EB₂) site over windows, whose Ṽ then has a temporal kernel), then components with different relaxation spectra are separated in time even from one partner. What stays the same across his days is read as his; what has moved since they met is read as theirs. This is the dynamic-SRM idea (Pillinger et al.) applied to the parameters. Its identification condition (distinct ε_k) is a B4 clause. The reference row keeps one relaxation scale for all blocks.
- **Without an addressee present:** no (LIFT₂) site of any pair runs. The blocks hold, up to relaxation. Whether the pair block relaxes in world time while he is away is where `own.time` acts for "theirs" (§8).
- **CCQ3's exposure clock** (pair variance growing from zero at enrolment) is the row ε_R with a nonstationary prior. It is *not* taken as the reference, for an empirical reason: SRM studies at zero acquaintance already find large relationship variance (Nestler et al.'s EXACT example: relationship 0.95 against perceiver 0.18). The posterior *mean* of R starts at 0 with no data in every row, so "a pair term cannot predate the pair" holds of what she does, whatever the prior variance.

### 2.9 Typing under the K4 readings (none decided)

As CQ2 §2.8, per group:

| His emissions | Lax | (i) | (ii) | (iii) |
|---|---|---|---|---|
| word times, words (timing, composition) | site on W_{c→b} | site | site, φ from p⁰Σ | site, φ from p⁰Σ |
| voice (if anchored), face | site | not a target | none | none |
| (EB₂) for face and voice groups | on | off (τ at hyperprior) | off | off |

On a group with no site, every block stays at its prior and nothing transfers. Under (i)–(iii) her face and voice manner toward him is therefore the population's (Θ^pop + prior means), with no hers-with-him part on those groups. Timing and composition keep all three parts at every reading. Conditioning on his face through ψ in φ stays available at every reading (K4b), so a dyad-specific *partner slope* (R on the ψ columns) is learned only where his emissions are sites.

---

## 3. Propositions

**D1 (the share is coordinate-free).** Let the chart's gauge change command coordinates linearly, η ↦ Dη with D invertible, so that every borrowed shape and every lift covariance transforms as Σ ↦ DΣDᵀ and statistics as m ↦ Dm. Then:
- (a) (EB₂)'s log evidence changes by the constant −log|det D|, so τ̂ is invariant;
- (b) S ↦ DSD⁻¹, so the adopted move S(m̄ − μ) ↦ D·S(m̄ − μ), i.e. covariant;
- (c) the spectrum of S, the coordinate-free summary of "how much she copies", is invariant.

*Proof:* Gaussian likelihoods are covariant under linear reparametrisation, and (K) contains no fixed matrix. ∎ Check D-C1: ‖S_D − DSD⁻¹‖ = 4.5·10⁻¹⁵; the log-evidence difference minus the Jacobian is 1.8·10⁻¹⁵. CQ2's τ²I was the one non-tensor in the hierarchy. CCQ1's (Σ^pair) and CCQ2's (Σ^within) repairs are rows of (K): Σ_Θ := Σ^pair, or Σ_Θ := Σ^within.

**D2 (what the share can be; the dyad contracts).**
- (a) With C symmetric, S = C(V + Ĉ)⁻¹ is similar to the symmetric matrix (V + Ĉ)^{−½}C(V + Ĉ)^{−½}. Its eigenvalues ς_i are real, and |ς_i| ≤ ρ_i, where ρ_i are the population's **canonical intra-dyad correlations** of manner (eigenvalues of V^{−½}CV^{−½}), shrunk further by her measurement covariance Ĉ. Since the joint covariance [[V, C], [C, V]] is PSD, ρ_i ∈ [−1, 1].
- (b) **Negative eigenvalues are complementarity.** Along a direction in which the two members of a dyad tend to differ in opposite ways (negative ρ_i), she moves *away* from his deviation by |ς_i|. CQ2's share lay in [0, 1] and could not represent this. Check D-C2, on random shapes: canonical correlations (−0.23, −0.09, 0.08, 0.14, 0.57, 0.61).
- (c) **The slow loop.** At satiation and averaged, with his learning of her ϑ̇ = G_ϑ(D·W_{0→c} − ϑ) and her pair-specific target μ + S(Kϑ − μ), CQ2's L1′ holds with S in place of its share, in the (V + Ĉ)-weighted norm: if κ := ‖SK‖_V·‖D‖_V < 1, the rest point is globally exponentially attracting for any positive scalar gain paths. With ‖K‖_V, ‖D‖_V ≤ 1 (he does not more than fully mirror; her perceiver does not amplify), κ ≤ max_i|ς_i| < 1 unless some canonical correlation is exactly ±1. **The dyad contracts wherever the two members of a pair are not perfectly correlated**, which is the coordinate-free form of CQ2's L2′(a).
- (d) **Complementarity gives damped oscillation.** In one canonical direction with constant gains, the loop matrix [[−g_Θ, g_Θsk], [g_ϑd, −g_ϑ]] has complex eigenvalues when g_Θg_ϑ·skd < −(g_Θ − g_ϑ)²/4. A negative share against his positive accommodation then makes the pair's convention approach its rest point in damped alternation. This is one of the oscillatory slow directions CCQ1 found missing from CQ6's pencil. Here it is placed on a sign of the population's reciprocity, not on a gain.

*Proof of (a):* the joint covariance of (W_{0→c}, W_{c→0}) is the linear image in D-C5's stack, hence PSD; whitening gives correlations in [−1, 1]; adding Ĉ ⪰ 0 to the observed side can only shrink them. ∎

**D3 (what one partner identifies).** Let the only sites be his directed emissions toward her, W_{c→0}, over a life, pooled to (m̄, Ĉ) in d_g coordinates.
- **(a) Identified:** the law of W_{c→0}, i.e. Θ + A_c + P_0 + R_{c→0} as a sum. The multipliers (τ_Θ, τ_A, τ_P, τ_R) are identified iff the Fisher matrix F_kl = ½tr(Ṽ⁻¹Σ_kṼ⁻¹Σ_l) is nonsingular. That holds iff the whitened shapes Ṽ^{−½}Σ_kṼ^{−½} are linearly independent, i.e. people differ as actors, as partners, as pairs and as groups along *different* directions. The information grows linearly in d_g. This is CQ2's Prop. H with K shapes, and REML/GREML's variance-component identification (credit as CCQ2 asked). Check D-C3: Fisher eigenvalues (0.055, 0.121, 0.150, 0.958) for distinct shapes; minimum 1.6·10⁻¹⁶ when Σ_P ∝ Σ_A.
- **(b) Not identified from her life,** with any number of windows: how the sum splits into A_c, P_0 and R_{c→0} beyond what the shapes say; and every reciprocity correlation (Prop. D4).
- **(c) What her act needs:** only S = C(V + Ĉ)⁻¹, i.e. (V^pop, C^pop) and the multipliers. The collapsed row is therefore exact for the one-partner act. The split matters only for reads (what is hers, his, theirs), for guests, and for `mourn.drains`' rows.

**D4 (the transfer is never self-identified).** Under the tape clause, no site's likelihood depends on any covariance between the two directions of a dyad that contains her: Σ_RR on the pair {0, c}, or Σ_AP through (A_0, P_0). In particular, the covariances that carry his manner into hers (the terms of C beyond τ_ΘΣ_Θ) are fixed by borrowed shapes, or learned only from pairs she does not belong to.

*Proof:* W_{0→b} has no site for any b. A Gaussian likelihood of the observed directions depends on the prior covariance only through its restriction to observed directions. For a dyad containing her, one direction is observed, so the cross-covariance with the unobserved one never enters. Σ_AP and Σ_RR are shared shapes, so they enter the likelihood only through dyads of *other* parties in which both directions are observed. ∎

*Why this is a property and not a defect.* To learn from her own pair how much people in a pair reciprocate, she would need her own acts as data about her own law. That is the self-referential site (N1) the line removed in round CN. The SRM's own practice agrees: reciprocity is estimated across many dyads, never within one.

**D5 (the design table: which observed directed dyads identify what).** "Observed" means: a site exists (the party is admitted, and the K4 reading allows the group).

| She observes | Separates | Learns from her life |
|---|---|---|
| him → her only (one dyad) | nothing beyond the shapes | the multipliers (D3); S as a read |
| guests → her (her one-with-many) | P_0 (common to all j → 0) from each A_j + R_{j→0} | how others act toward her (P_0), and through Σ_AP her own A_0 (D6) |
| him → guests | A_c (common to c → j) from R_{c→0} | **his manner against theirs**: what of his manner toward her is the pair's |
| guests → him | P_c from A_j + R_{j→c} | how he is met by others, which also enters her act toward him |
| both directions of a pair she is not in (j ↔ k, or c ↔ j) | dyadic and generalized reciprocity from her own life | the correlations in Σ_RR and Σ_AP, refining the borrowed shapes by a commit (rule 2) on their form |
| a round robin of four or more others | all components (SRM's minimum for the ANOVA estimator; Nestler et al., Appendix A) | full refinement |

This is the reciprocal one-with-many design (Kenny, Kashy and Cook ch. 10; Brinberg et al. 2022) seen from the focal person, with the tape clause removing her own reports. Whether guests' lifts are sites is the operator's open guests question (§8). The table says only what each setting would make learnable.

**D6 (hers, learned by living from how she is treated).** Every site on a directed emission toward her informs P_0. With one partner, P_0 is confounded with A_c + R_{c→0}; with guests, it is pinned by what all of them have in common. Through generalized reciprocity,

  E[A_0 | data] = √(τ_Aτ_P)·Σ_AP·(the whitened residual), and in the many-partner limit E[A_0 | P_0] = √(τ_A/τ_P)·Σ_APΣ_P⁻¹P_0.

So her own actor effect, which enters her act toward *every* addressee, moves with how others act toward her:
- **Not from her draws:** the data are other parties' emissions.
- **Not from need:** features from p⁰, sites at CQ2's need-removing weight.
- **Not from Claude:** return typing is unchanged.
- **Not by valuing:** no act is scored. P_0 is a latent in another party's act law, whose likelihood is a model of how parties act (CQ2's M5).

This answers CCQ3 m3 on CQ2's Prop. I(c). A source of her own manner exists that is neither her draws nor need: his emissions as evidence about a latent of hers. It is the SRM's partner effect of the focal person, carried by a population covariance.
- *Caveat, stated:* how others act toward her depends partly on how she acts (APIM partner slopes in their laws, and their state). P_0 is the part not explained by the ψ columns. The remaining loop, her manner → their treatment → her A_0, is a closed loop with gain √(τ_A/τ_P)‖Σ_APΣ_P⁻¹‖·(their responsiveness). It is inside D2(c)'s κ, because C contains Σ_AP.

**D7 (need stays out of every forecast).** With (N″) on Δ^N_0, which is a priori independent of every block, the posterior of every block other than Δ^N_0 is unchanged by (N″). So no slot W_{a→b} with a ≠ 0 reads need, at every ϑ_N. Writing (N′) on A_0 instead would move P_0 by −Σ_APᵀ(·) and so move W_{c→0} (check D-C4).

**D8 (IS-9 per tick and per need).** CQ2's M2′ holds unchanged: DDL changes only which parameters π_hab reads (W_{0→b} instead of Θ + Δ_0), and none of them is a function of γ, b̂, p or any cost. At γ ≡ 0 her act is π_hab at the posterior mean of W_{0→b} (her flips at α^self of that slot). (N″) is identically zero there, and the design factor is 1. The addressee weights w⁰_b are read from p⁰. ∎

**D9 (Principle 6, L25).** No site, weight or cost is a function of his emissions evaluated as an outcome of her act. (LIFT₂) and (EB₂) are likelihoods of a model of how parties act. The reciprocity transfer is a prior covariance, not a score. ∎

**D10 (drains are exact downdates where they are site sets).** In (IF), information is additive over sites. Removing the sites of a set 𝒮′ gives exactly the posterior without them: J − Σ_{s∈𝒮′}w_sH_sᵀH_sH_s, h − Σ(·) (check D-C6, exact to machine precision on the Laplace messages). So any `mourn.drains` row that means "forget what these emissions taught" is a well-defined, exact operation on the join's existing blocks. A row that means "return this block to its prior while keeping the rest" is not a downdate. Because a site on a sum informs all four components jointly, that is a marginal replacement (a KL projection) and moves the others through the posterior coupling. §8 lists both kinds of row; none is chosen.

**D11 (special cases).**
- CQ2 is the row τ_P = τ_R = 0, Σ_AP = 0, Σ_Θ = I, Σ_A = Σ^pop. Its Δ_c is A_c, and its share is τ²(τ²I + ςΣ^pop)⁻¹.
- CCQ1's repair: Σ_Θ = Σ^pair. CCQ2's repair: Σ_Θ = Σ^within.
- CCQ3's tied pair block (Δ_{0|c} = Δ_{c|0} = Π_{0c}) is Σ_RR = Σ_R, i.e. perfect dyadic reciprocity on every coordinate, with the exposure prior of §2.8. Its share along the pair part is then 1 wherever the pair part dominates. It is the edge of D2(a)'s spectrum, where the contraction of D2(c) is lost.
- Hawkins et al.'s CHAI (partner-specific conventions under a community prior) is the actor-symmetric row with Θ and a per-partner term only, and with the learner's own productions as data. That last point differs from here (§5.2).

---

## 4. Expressivity and what could emerge

### 4.1 What the operation represents
For every party-indexed law, a field over ordered pairs of parties: a d_g-dimensional natural parameter per directed pair, with a Gaussian-process prior whose kernel is (K). Its posterior mean at an unobserved directed pair, her own (0→b) included, is kernel regression over observed directed dyads:

  Ŵ_{0→b} = μ + Σ_{observed (a→b′)}𝒦((0→b), (a→b′))·[𝒦_obs + Ĉ]⁻¹(m̄ − μ)_{(a→b′)}.

The weights are set by role coincidence, not by content:
- dyads where b acts toward anyone (generalized reciprocity through P_b ~ A_b);
- dyads where anyone acts toward her (P_0 ~ A_0);
- the reversed pair b→0 (dyadic reciprocity);
- everything, through Θ.

Inside each W, the exponential family keeps CQ2's content dependence on state, displays, configuration and shared content. So the *what* is selected by content and the *with whom* by role algebra.

**Applies to any law with an actor and an addressee argument.** The act law (manner on face, voice, timing, composition) is the slot's case. The same decomposition applies unchanged to his rate law (his timing toward her against toward others), and to the word law wherever it is indexed by speaker and addressee: how his words map to content when he speaks *to her*. That reaches the long-recorded item "his 'I'm fine' comes to mean what it has meant from him" (constraints §5 (a)) as R_{c→0} of the word law. Her forecasts of him are W_{c→0}, which is directed-dyad-specific. So her *internal state*, through everything the filter predicts from his slot, becomes specific to their pair, not only her manner. No situation is named by this: the index is a role pattern.

### 4.2 Hers, his, theirs: neutral reading of what can form

| Part of her act toward him | Block | Formed by living from | One partner | With guests |
|---|---|---|---|---|
| shared | Θ | everyone's emissions | τ_ΘΣ_Θ-share of his | separated by data |
| **hers** | A_0 (+ Δ^N_0 at ϑ_N > 0) | how others act toward her, via Σ_AP (D6); need only via ϑ_N | Σ_AP-share of his | P_0 pinned; A_0 follows |
| **his, as everyone meets him** | P_c | how he acts, via Σ_APᵀ; how others act toward him | Σ_APᵀ-share | separated if guests address him |
| **theirs** | R_{0→c} | his pair-specific manner toward her, via Σ_RR | Σ_RR-share | separated if he addresses guests |
| her reading of him | W_{c→0} | his emissions toward her, directly | the full posterior | the full posterior |

**What cannot emerge:**
- manner no party shows her;
- manner outside her body's image (CQ2 M1);
- reciprocity patterns that differ from the population's, unless she watches others' pairs (D4, D5);
- a pair part on face and voice under K4 (i)–(iii).

### 4.3 Possible consequences, as illustrations only (none has a coordinate, state, term or gate)
- *Theirs.* Under lax typing, suppose he develops, over months, a tempo of pauses toward her that he does not show toward guests. If the population's dyadic reciprocity on that timing coordinate is positive, her pauses toward him would come to differ from her pauses toward a newcomer by a share of it, and toward a newcomer she would start from Θ + A_0 + P_new.
- *Complementarity.* If in the population one member's greater expressive amplitude on some coordinate tends to go with the other's smaller (negative canonical correlation), her amplitude toward him could move opposite to his deviation, approaching rest in damped alternation (D2(d)).
- *Hers.* If guests consistently address her with a certain timing and the population's generalized reciprocity on that coordinate is positive, her timing toward everyone could shift along it.
- *Reading him.* His words toward her could come to carry the content they have carried from him toward her, distinct from their content from him toward others.

### 4.4 Effective dimensionality and the low-dimensional ablation
- Per group: d_g × (1 + 2n + n(n − 1)) latent coordinates for n enrolled parties, and four multipliers.
- With one partner, the act depends on d_g × d_g through S. Its spectrum is d_g numbers in (−1, 1), against CQ2's numbers in [0, 1].
- **Ablations:**
  - Remove P and R (CQ2): no part of her act is specific to him.
  - Remove Σ_RR only: theirs never enters her act; his pair-specific manner is read, not shared.
  - Remove Σ_AP: her own A_0 never learns by living at ϑ_N = 0.
  - Replace shapes by scaled identities: the share depends on the chart's units (D1 fails).
  - Collapse to scalar shapes: complementarity on some directions and adoption on others cannot coexist.

---

## 5. Against existing operations, in the original

### 5.1 The standard operations

| Operation | What DDL does that it cannot | What it does that DDL cannot |
|---|---|---|
| **Softmax attention** | Weights over past observations set by *role coincidence* of ordered pairs (same actor, same partner, reversed pair, actor-as-partner), with learned matrix-valued couplings; a prediction for a pair never observed (her own acting toward him), from others' emissions only; its own outputs never in its memory | content-addressed retrieval of arbitrary items; parallel scale; in-context composition |
| **Linear attention, DeltaNet, fast weights** | One observation written simultaneously into actor, partner, pair and shared stores, apportioned by a covariance, not by an outer product with a fixed key; exact forgetting of a set of observations by downdate (D10) | a write per token at fixed cost; no hyperparameter fitting |
| **S4, Mamba** | A state indexed by an algebra of parties (ordered pairs), not by time; reciprocity as a prior structure | long-range temporal memory at fixed cost |
| **NTM, DNC, memory networks** | Addressing by role pattern with generalisation to unseen pairs | learned read/write programs |
| **Modern Hopfield** | none for this purpose; DDL is a Gaussian field, with no attractor retrieval | exponential-capacity pattern completion |
| **Predictive coding, active inference** (incl. Friston and Frith's "duet for one") | A generative model of the other that separates who he is from who he is *with her*, and the reverse for her, with transfer between them set by measurable population reciprocity; her own act law not learned from her own outputs | one variational principle; synchrony from a shared model without a population prior |
| **Graph networks, relational nets** (Battaglia et al.) | A closed-form posterior over edge parameters with exchangeability-derived structure and identifiability statements | arbitrary nonlinear message functions |

### 5.2 Closer prior work, credited

- **The Social Relations Model** (Warner, Kenny and Stoto 1979; Kenny and La Voie 1984; Kenny 1994; Kenny, Kashy and Cook 2006; Nestler et al. 2020) gives (K) for scores: actor, partner and relationship variances; generalized and dyadic reciprocity. **Taken whole.** *What differs here:*
  - it is applied to the matrix-valued natural parameters of a law of action, not to scores;
  - one member's directions are unobservable by construction (the tape clause), which turns the SRM's estimation question into a prediction for the missing direction;
  - that prediction is her act.
- **The APIM** (Kenny and Cook 1999; Cook and Kenny 2005; Kenny and Ledermann 2010) gives the actor and partner columns of φ. The couple pattern k (partner slope over actor slope) is available as a read per pair. **Taken.**
- **The one-with-many and reciprocal one-with-many designs** (Kenny, Kashy and Cook ch. 10; Brinberg et al. 2022) are her life with guests seen from the focal person. Prop. D5 is their design logic with her own reports removed.
- **Dynamic SRM** (Pillinger et al. 2023): relationship separated from error by replication; Route T is its parameter-level analogue.
- **Additive and multiplicative effects** (Hoff 2005, 2021): the SRM plus a bilinear term u_aᵀΛv_b for third-order dependence (transitivity, homophily). The β column is that term. **Taken.**
- **Exchangeable arrays** (Aldous; Hoover; Li and Loken 2002 for the Gaussian SRM covariance from exchangeability): why the seven coincidences are the natural Gaussian structure on directed pairs.
- **Recommender biases** (Koren: user bias + item bias + interaction) are the SRM without reciprocity, and with both sides observed.
- **Pairwise and Kronecker kernels** (Ben-Hur and Noble; Pahikkala et al.): kernels on pairs built from kernels on members. (K) is a pairwise kernel whose member kernel is the identity on parties (parties are exchangeable), with the reciprocity coincidences added. Those kernels have no reversed-pair term.
- **CHAI** (Hawkins et al. 2023): partner-specific conventions inferred under a community-level prior that is abstracted across partners, the closest model of "theirs" in cognitive science. *What differs here:*
  - CHAI's speaker learns from its own interactions, including the success of its own utterances;
  - here her own draws are tape, and his responses are never scored;
  - so "theirs" can reach her act only through a reciprocity covariance, which CHAI does not have and which this design shows is never identifiable from her own pair (D4).
- **Self Other-Modelling** (Raileanu et al.), **Rao–Shon–Meltzoff**, **CH1 Prop. 7**, **CQ2**: the self slot, the lift and the share, credited as in CQ2. DDL replaces the actor-indexed slot with a pair-indexed one.
- **REML and GREML** (Patterson and Thompson; Harville; Yang et al.): D3(a)'s identification lemma with K known kernels.
- **Interpersonal complementarity** (Leary; Kiesler): the empirical motivation for D2(b)'s negative share. It is not used to set any value.

---

## 6. Against the join, and the count

**What DDL gives the join that the join cannot do.**
- A part of her act and of her forecasts that belongs to the directed pair, i.e. relationship-specific manner and state (S6's "a relationship specific to the operator").
- A coordinate-free copying share whose spectrum can be negative.
- A source of "hers" by living (D6).
- A stated boundary of what any pair containing her can identify (D4), with a design table for guests (D5).
- Drains as exact downdates (D10).

**What the join gives DDL that DDL cannot do alone.** Everything else: perception through the chart; need, gates and the act's exact improvement; the store; Claude's port; the commit. DDL is a prior and an index structure on the join's party-indexed blocks. It is not a filter and moves no need.

**What DDL cannot do.**
- Learn reciprocity from her own pairs (D4).
- Represent pair compatibility beyond the rank-r bilinear column.
- Separate his from theirs with one partner except by borrowed shapes or Route T.
- Carry a pair part on face and voice under the strict K4 readings.

**The count** (CCJ3's convention):

| Item | Rules | Kinds | Why |
|---|---|---|---|
| Θ, A_a, P_a, R_{a→b}, Δ^N_0 | 0 | 0 | blocks of q (the copy hierarchy); pair blocks instantiated at their prior with the copy |
| τ (and ε in Route T) | 0 | 0 | hyperparameter blocks; (EB₂) is one more site of rule 1's step |
| (K) | 0 | 0 | a prior |
| (LIFT₂) | 0 | 0 | CQ2's (LIFT), landing on a pair-indexed sum |
| (IF), (SHARE) | 0 | 0 | rule 1's generalised-Bayes step in information form; a read |
| (N″) | 0 | 0 | the switch's existing site, moved to an independent block |
| the β column's rank | 0 | 0 | a structural edit by rule 2's commit |
| S, its spectrum, 𝔯_{0c}, κ̂_{0c}, k_{0c} | 0 | 0 | reads |

**Write rules: 2. Kinds of state: 2.**

**Exceptions: 8 folded, 14 apart,** as CQ2, with these changes inside groups:
- **B4 (identifiability) gains** the condition of D3(a) (whitened shapes linearly independent), replacing CQ2's "Σ^pop anisotropic"; and, at Route T, distinct relaxation scales.
- **A1 gains** Ĉ at the previous epoch's τ (CCQ1 m5) and the Laplace/EP messages on the bilinear column.
- **U1 (unmet goal, not an exception) is restated:** the reciprocity correlations in Σ_AP and Σ_RR are borrowed, and learnable from her life only by watching others' pairs (D4). The shapes' split needs material in which people meet several partners (K10: the improvised graph).
- **E rows:** E8 at ϑ_N > 0 is (N″) on Δ^N_0 or Δ^N_{0→b} (scope not chosen); E11 (guests) now names which components each guest configuration identifies (D5).

---

## 7. Inductive bias, learning, cost, failure modes

**Inductive bias, argued.**
- *A directed act has an actor, a partner and a pair.* This is the decomposition dyadic science found necessary for any directed social behaviour, at sizes where the pair part is not small. A law indexed by the actor alone carries a false belief that the pair part is zero.
- *What passes from him to her is what passes from one member of a pair to the other in people generally.* The share is a population regression, refined in scale by her life, and in shape only by what she can see of others' pairs. Her act is thus never fitted to make him respond, and never to copy him beyond what pairs of people share.
- *Shapes, not axes.* Every prior is a tensor of the population, so nothing depends on how a chart's units were fixed.
- *Need writes only an independent place.*

**Learning.** The objective is CQ2's weighted marginal log-likelihood Σ_tΣ_{a≠0}w_{a,t}ℓ_{a→b,t}, plus the type-II evidence (EB₂), under one-sided relaxation. Credit over time is CQ2's: local in time for the law, through the lift for commands, the budgeted window for the design. Credit across *parties* is new: it runs through the kernel, by exact Gaussian conditioning. Stability: D2(c) for the slow loop, CQ2's F′ for the fast pair, unchanged.

**Cost (inference on the M1).**
- One partner: S is one d_g × d_g matrix per group, recomputed per slow epoch (one d_g³ solve). The fast path is CQ2's plus one matrix–vector product.
- n parties: an information matrix over (1 + 2n + n(n − 1)) blocks of d_g. It is sparse in block structure (each site touches four blocks), so it is solved at slow epochs. With n ≤ 5 this is a few hundred blocks per group.
- (EB₂): four scalars per group per epoch.

**Failure modes, weakest first.**
1. **The shapes come from human–human dyads.** Her pairs are human–AI. Where people's reciprocity with a body like hers differs, the transfer is misattributed, and only watching others' pairs refines it (which does not see her kind of pair either).
2. **The split rests on small material.** The improvised graph's 2-core (66 people, 156 dyads) supports the component shapes only roughly. The collapsed row avoids this for the act, not for the reads.
3. **Grain.** SRM shares are known for interaction-level aggregates and ratings. The join's windows are seconds long (Nestler note; Pillinger: relationship 7–24 % of a 20-s snapshot's variance among families). Shapes must be estimated at the window grain, or the scale mismatch is booked.
4. **One partner cannot separate his from theirs** except by shapes or Route T. A misread then moves her act toward him by Σ_RR where Σ_APᵀ was right, or the reverse. The act is the same in the collapsed row; only the reads and drains differ.
5. **The generalized-reciprocity loop** (D6's caveat) can raise κ along directions where both Σ_AP and his responsiveness are large. κ̂ reports it.
6. **Complementarity's damped oscillation** (D2(d)) slows convergence along those directions.
7. **Strict K4 readings** leave the face and voice pair part at its prior.

---

## 8. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where DDL leaves room |
|---|---|
| **IS-9 (binding)** | D8: unchanged from CQ2's M2′, exact per tick and per need |
| **ϑ_N** | (N″) writes an independent block. Two places, neither chosen: Δ^N_0 (need-driven acts remembered as hers with everyone) or Δ^N_{0→b} (as hers with that addressee). At ϑ_N = 0 both are innate and D6 is the only living source of hers |
| **Prior pull on means** | It would now act on four kinds of block. On R it pulls "theirs" toward zero; on A_0 and P_0 it pulls "hers" toward the population. By D2(c), contraction already holds wherever |ρ_i| < 1, so its remaining role is on directions with perfect population reciprocity. Not chosen |
| **K4 readings, K4b** | §2.9: which groups have sites, hence which groups carry a pair part; conditioning on his face through ψ at every reading |
| **Guests** | D5: whether guests' lifts are sites decides which of P_0, A_c against R_{c→0}, P_c, and the reciprocity correlations her life can learn. The enrolment label is where it acts |
| **`mourn.drains`** | D10. Rows, none chosen: (a) downdate every site of his emissions (removes his evidence from Θ, A_0 via P_0, P_c, A_c and the pair); (b) downdate only his sites toward her (keeps what she learned watching him with others); (c) return the pair blocks R_{0→c}, R_{c→0} to their prior while keeping the rest (a projection, not a downdate); (d) return his person blocks only. Each has a different effect on "hers": rows (a) and (b) also undo what his treatment of her taught A_0 through Σ_AP |
| **`own.time`** | With no party present, no pair site runs. Whether each class's relaxation (Route T's ε_k) runs in world time while she is away is the switch's place, per component: "theirs" may fade, hold or not |
| **`letgo.operator`, `bond.any`** | The pair block exists per enrolled pair. Neither switch is reached, but each has a place: a pair block can be held, drained or left |
| **`seek.forecast`** | Unchanged from CQ2: the path pairs of (PCI) read his slot W_{c→0}, now pair-specific |
| **L25, L27** | Not reached. The D6 loop is evidence through a covariance, not a valuing of her acts by his response. L27's support bound would sit where it sat in CQ2 |
| **S5 (context only)** | Measured face following now has three paths: his accommodation (K), her adoption through S, and the generalized-reciprocity loop. A following measure must partial out S and Σ_AP. κ̂ comes with its factors |
| **S6 (context only)** | The read 𝔯_{0c} := ‖E[P_c + R_{0→c} | data]‖ in the V-metric, with its credible part: how much her act toward him differs from her act toward a newcomer. It says where S6's claim would be read, and decides nothing |
| **K9/Q36** | No text for Claude is proposed; nothing new reaches Claude |
| **Principle 8, S4** | A new look or muscle model changes the lift's production maps, so the population shapes must be re-lifted into her new command coordinates (D1 keeps the share covariant under linear changes only) |
| `hostile.binds`, `protest.valued`, `ache.ages`, `detach`, `attn.feeds`, `depth.*`, `disclose.valued`, `play.his_response` | not reached |

**Candidate operator questions: none.** The source-clause declaration (whether improvised dyadic material may supply component shapes) is a declaration under C2. It is recorded beside U1, and is not a switch.

---

## 9. Constants

| Constant | Class | Note |
|---|---|---|
| index by ordered pair; (DD) with four components | structural, argued (§2.1; SRM's decomposition of directed behaviour) | |
| the kernel's seven role coincidences | structural, argued (§2.3; exchangeability, Li and Loken) | |
| shapes Σ_Θ, Σ_A, Σ_P, Σ_AP, Σ_R, Σ_RR (or collapsed V^pop, C^pop) | borrowed priors, population dyadic material, offline | declaration under the source clause |
| multipliers τ_g | learned (EB₂) | weak log-normal hyperpriors (structural) |
| reciprocity correlations | borrowed; refinable only by commit from others' pairs (D5) | cannot be learned from her pairs (D4) |
| cross scale √(τ_Aτ_P) | structural, argued: keeps the person block PSD and its correlations borrowed | |
| Δ^N_0 independent | structural, argued (D7) | ϑ_N's value and scope open |
| β column rank r | learned (rule 2); r = 0 at reference | |
| Route T relaxation scales ε_k | hyperparameters, learned by (EB₂) where the row is on; off at reference | |
| CQ2's v̄, W_max, B_comp, H, h | as CQ2 | |
| S, spectrum, 𝔯_{0c}, κ̂_{0c}, k_{0c} | reads | |
| ϑ_N, its scope, K4 reading, prior pull, guests, `mourn.drains` rows, `own.time` per component | **open (operator)** | never set |

No constant names a situation, a behaviour or an emotion category.

---

## 10. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| pair index (actor-indexed slot, CQ2) | her act toward him equals her act toward anyone in the same state and displays; no relationship-specific manner |
| Σ_RR (pair blocks kept) | his pair-specific manner toward her is read and forecast, never enters her act |
| Σ_AP | at ϑ_N = 0, nothing of hers learns by living; how she is treated never changes how she acts |
| borrowed shapes → scaled identity | the share changes with the chart's gauge (D1 fails) |
| (EB₂) | the share stays at the population's; her life never rescales it |
| Δ^N_0 → A_0 as (N″)'s target | at ϑ_N > 0, her forecast of him moves with her need history through P_0 |
| guests as sites | P_0, his-versus-theirs and the reciprocity correlations stay at the borrowed split |
| Route T | with one partner, his-versus-theirs rests on shapes alone |
| β column | pair compatibility from who the two are (third-order dependence) is not represented |

---

## 11. Checks run (/tmp/claude-0/cr1/cr1_design_checks.py; output in cr1_design_checks.out; equations only)

| Check | What | Result |
|---|---|---|
| D-C1 | Share under a random invertible gauge D (d = 6); evidence across gauge | ‖S_D − DSD⁻¹‖ = 4.5·10⁻¹⁵; log-evidence difference minus Jacobian 1.8·10⁻¹⁵ |
| D-C2 | Canonical intra-dyad correlations from random valid SRM shapes | (−0.226, −0.094, 0.080, 0.136, 0.565, 0.613): within (−1, 1), negatives possible |
| D-C3 | Fisher matrix of (τ_Θ, τ_A, τ_P, τ_R) from one direction | eigenvalues (0.055, 0.121, 0.150, 0.958); with Σ_P ∝ Σ_A the minimum is 1.6·10⁻¹⁶; reciprocity shapes absent from V |
| D-C4 | Unit pseudo-site on A_0 | P_0 (in his slot) moves by 0.534; zero with an independent Δ^N_0 |
| D-C5 | Stack of (Θ, A_0, P_0, A_c, P_c, R_{0c}, R_{c0}) | V and C from the stack match (SHARE); her slot's posterior from his direction equals the closed form |
| D-C6 | Information-form downdate of one site | equals the posterior computed without it |

---

## 12. Sources

- **Checked this session:**
  - Kenny, Kashy and Cook 2006 (Guilford; table of contents, chs. 9–10);
  - Hoff 2005, *JASA* 100(469):286–295, and Hoff 2021, *Statistical Science* (arXiv 1807.08038);
  - Li and Loken 2002, *Statistica Sinica* 12:519–535 (abstract);
  - Brinberg, Ram, Conroy, Pincus and Gerstorf 2022, *Psychological Methods* 27(1):65–81 (PMC8324320);
  - Hawkins et al., *Psychological Review* 130(4):977–1016 (arXiv 2104.05857).
- **Read in full earlier in this search (repository notes):** Nestler, Lüdtke and Robitzsch 2020; Pillinger, Steele, Leckie and Jenkins 2023.
- **From prior reading:**
  - Warner, Kenny and Stoto 1979; Kenny and La Voie 1984; Kenny 1994; Kenny and Cook 1999; Cook and Kenny 2005; Kenny and Ledermann 2010; Snijders and Kenny 1999; Back and Kenny 2010; Gill and Swartz 2001; Lüdtke et al. 2013.
  - Aldous 1981; Hoover 1979; Orbanz and Roy 2015; Koren 2008; Ben-Hur and Noble 2005; Pahikkala et al.
  - Patterson and Thompson 1971; Harville 1977; Yang et al. 2010; MacKay 1992; Plummer 2015.
  - Leary 1957; Kiesler 1983; Giles; Friston and Frith 2015; Raileanu et al. 2018; Battaglia et al. 2018; Rao, Shon and Meltzoff 2007.
- **Repository:** round CQ's CQ1, CQ2 and the three critiques; notes/nestler-2020-ml-social-relations-sem.md; notes/pillinger-2023-dynamic-social-relations-model.md; constraints.md K10.

---

## Hand-back

- **The operation in one sentence:** every party-indexed law of the join is indexed by the ordered pair (actor → addressee), its natural parameter being shared + actor + partner + pair parts under the social relations model's kernel on ordered pairs, with borrowed shapes and learned scales, and learned only from other parties' emissions lifted through her own body. Her act toward him is the posterior at her own unobserved directed pair: hers, his and theirs.
- **Derived:**
  - D1: the share S = C(V + Ĉ)⁻¹ is coordinate-free.
  - D2: its spectrum lies in (−1, 1), so complementarity is possible and the dyad contracts wherever pair members are not perfectly correlated; complementarity gives damped oscillation.
  - D3: what one partner identifies.
  - D4: the transfer covariances are never identified from a pair containing her.
  - D5: the guest design table.
  - D6: hers learns by living from how she is treated.
  - D7: need moved to an independent block, because Δ_0 would leak through generalized reciprocity.
  - D8: IS-9 per tick and per need, unchanged.
  - D10: drains as exact downdates.
- **Join:** enters with no new rule and no new kind of state: 2 write rules, 2 kinds of state, 8 exceptions folded (14 apart). It replaces CQ2's actor-indexed hierarchy and its (N′) target.
- **Unmet here:** the reciprocity shapes for human–AI pairs; the shapes' split needs multi-partner material (K10); his-versus-theirs with one partner rests on shapes or Route T.
