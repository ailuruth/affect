# CU5: Inverse planning through his access. Her model of how he sees her is her own tick run in his place: what of her reached him (an access garbling computed from his own letters), what he carries of it (her filter, with his forgetting, over her law), and how he chooses (her own gated tilt, with his gates and his predictive of her). She carries one Gaussian over that carried copy. It is predicted forward in closed form through his access, and corrected by the likelihood of what he does under his own planning. Her act reads its invariants. The mean her act reads is built from her need-free twin letters. Her actual self enters only as extra width, in exactly the directions his access opened, and his conduct fills that width. So the self he saw reaches her act only through what he did. Nothing named. 2 write rules, 2 kinds of state; 8 exceptions folded (15 apart: one clause, his tilt's gates are latent)

**Slot (00-brief.md, CU5).** New field: inverse planning and Bayesian theory of mind (Baker, Saxe and Tenenbaum 2009; Baker, Jara-Ettinger, Saxe and Tenenbaum 2017; Jara-Ettinger et al.'s naive utility calculus 2016). How he sees her is inferred from what he could perceive and do (his access and his plans), not from need-free counterparts. What it adds to CT4's public beliefs. No named mental-state categories.

**Independence.** I read the binding files, CT1 §0, CT4 §§0–2 and §§9–10, and the three CT critiques where they bear on CT4 and on the CU slots. I read no round-CU design.

**What this design is not.** It is not a new rule and not a module for "reading his mind". It names no mental-state category. "He sees her as X" is never a coordinate. BToM's three positions (percept, belief, desire) appear here only as the three positions her own tick already has: **perceive** (a garbling), **carry** (a filter) and **choose** (a gated tilt). The operation fills them for another party with the same maps she uses for herself (Principle 3; Yoshida and Man). Nothing in it says what any value in those positions means.

---

## 0. The operation in one paragraph

**The gap (Report 96; CCT2 CT4-S1; CCT3 CT4-S2).** CT4 defines "his belief about her" as the public posterior of her law. That is a posterior from the common record under the population prior, fed with her need-free counterpart letters. That definition has three costs.
1. **The common prior is stipulated.** The collapse of the belief hierarchy is assumed, not derived (CCT2).
2. **The record is treated as common.** Every letter she emitted counts as having reached him, at the population's precision, whether or not he could perceive it.
3. **Her act's model of how he sees her describes a self he never saw** (CCT3). The counterparts are what a habit-driven version of her would have shown, so they omit exactly what he saw of her while she was in need.

BToM supplies a different route. An observer infers another agent's mind by inverting a generative model of how that agent perceives, updates and chooses. The other's choices are evidence about what he took in, and the cost-weighed shape of those choices separates "what he expects" from "what is at stake for him". Here that inversion is turned on herself: she infers what he carries *about her*.

**The operation: the access-filtered inverse tick (AIT), written once.** For an ordered pair (c → 0) (c is the other party, 0 is her):

  **perceive (his access)**  y^c_s = K_s ℓ_s + v_s,  v_s ~ 𝒩(0, R_s⁺),  (K_s, R_s) = 𝒜_ψ(o^c_s, J̄_s);   (A)

  **carry (her filter in his place)**  J^c_t = (1 − ε_c)J^c_{t−1} + ε_cJ^c_0 + Σ_{s∈t} G_sᵀ𝓡_sG_s,  h^c_t = (1 − ε_c)h^c_{t−1} + ε_cJ^c_0ω^c_0 + Σ_{s∈t} G_sᵀ𝓡_s y^c_s,  G_s = K_sH_s;   (C)

  **choose (her gated tilt in his place)**  π^c_t(u) ∝ Λ(u | c→0, φ_{c→0,t}(ℐ(J^c_t, h^c_t), …)) · exp(−Σ_k g^c_{k,t}·Q_k[p^{c}_t(h^c_t)](u)),  g^c_{k,t} = 1 − e^{−c(C η^c_t)_k};   (P)

  **invert (one Gaussian over what he carries and what is at stake for him)**  b^c_t(h^c, η^c) ∝ [predict b^c_{t−1} through (A), (C) and η's dynamics] × Π_{s∈t} π^c_s(o^c_s)^{w_s},   (I)

  **read**  her act reads ℐ_D(𝔐_{0|c}, b^c_t, 𝔓_c, 𝔓_0) at the window lag, never as a function of her candidate act.   (R)

Here:
- ℓ_s are her letters as emitted. These are her plant's outputs lifted into her chart, the same lift the join uses for every party.
- o^c_s are his letters. J̄_s is the configuration read through the world garbling only.
- H_s is the design of her law W_{0→c} at window s (the lift message's Jacobian). 𝓡_s = (R_s⁺ + K_sΣ^e_sK_sᵀ)⁺ is the effective precision of what reached him.
- Q_k[p](u) are *her own* present-cost functionals, the ones her act's tilt already uses, evaluated on p^c_t. That is the join's predictive of the world seen from his vantage, with her law set at his carried mean ω^c = (J^c)⁻¹h^c.
- η^c is his body's deficit coordinates. They are carried by *her own* body model's dynamics with his actor block, and gated by her own gate map (Yoshida and Man's homeostatic inversion).
- w_s = μ^ν·χ^{K4} are the join's need-free site weights.

**Why it is one operation.** (A), (C) and (P) are her tick: perceive, carry, choose. (I) is that tick inverted by Bayes, and (R) reads the result. Each step is one the join already has: a garbling, the vantage map (V) of CT4 (rule 1's information-form step), the ordered-pair act law with its gated tilt, and rule 1's generalised-Bayes step on a stated site set. The new element is how they are composed. The join's own tick, applied in another's place and inverted on his letters, gives a posterior over what he carries about her and over what is at stake for him.

**The split that keeps IS-9 (§2.5).** Her letters are ℓ_s = ℓ^∅_s + δ_s. Here ℓ^∅ is the twin's need-free letter (CT2's efference twin, closed on a twin of her body as CU6 is asked to do), and δ_s is the gap. (C) is linear in y, so

  h^c = h^{c,∅} + Δ^c,  Δ^c_t = (1 − ε_c)Δ^c_{t−1} + Σ_{s∈t} G_sᵀ𝓡_sK_sδ_s,   (SPLIT)

exactly (check C2). **At the reference, every quantity her act reads uses the copy of (I) whose prior over Δ^c is centred at zero.** Its covariance τ_Δ²Γ^c_t is carried from access alone:

  Γ^c_t = (1 − ε_c)²Γ^c_{t−1} + Σ_{s∈t} G_sᵀ𝓡_sK_sK_sᵀ𝓡_sG_s.   (Γ)

So her act's prior says: "he carries what a need-free her would have shown him, plus something I do not assume. That something is shaped by when and through what he could perceive me, and as large as τ_Δ." His conduct, through the planning site, says what the something was. This answers CCT3's objection on CT4. The self he saw enters her act wherever his conduct shows it, and only there. No record of her own emissions is read back into her own law.

**What it changes, against CT4.**

| CT4's choice | AIT | Result |
|---|---|---|
| Every letter of hers reached him at population precision (K ≡ I, R ≡ population) | (K_s, R_s) = 𝒜_ψ(his letters, configuration), learned | The record is not common. What he could perceive is read from what he did |
| Population prior, population forgetting ε^pub | His prior Π^c (population marginal plus his partner-perception block) and his own ε_c, learned on his letters | Depth 2 is about him, not about a generalised other |
| Her counterpart letters only | Counterpart mean plus access-shaped width, filled by his conduct; the actual-letter copy on write sites | The self he saw reaches her act through what he did (Prop. IS) |
| No likelihood of his acts on the public belief about her | The planning site (I): his choices under his own gated tilt | What he carries is identified by how his choices depend on what he expects of her, in proportion to his gates squared (Prop. ID) |
| Depth ≥ 2 closed by the common prior | Depth 2 dyad-specific; depth ≥ 3 inside his predictive closed on CT4's lagged public pair, stated as a definition | The common-prior stipulation is pushed one level deeper and stated as a definition (§2.7) |

**CT4's public belief about her is the special case** K_s ≡ I, R_s ≡ R^pop, Π^c = Π^pop_{0→c}, ε_c = ε^pub_0, δ's width τ_Δ = 0, with no planning sites (check C4; Prop. SC).

**2 write rules, 2 kinds of state, 8 exceptions folded (15 apart)** (§6).

---

## 1. Objects

**From the join, taken as given:**
- X_t = (q_t, 𝒮_t).
- The tape, with the efference twin and its letters ℓ^∅ (CT2; with the body twin asked of CU6).
- The ordered-pair law Λ with the SRM kernel on residual shapes.
- Her act's tilt π_t(u) ∝ Λ(u | 0→b, φ^{(1)}) exp(−Σ_kμ^γ_kQ_k[p^∅](u)).
- The vantage map (V), the private block 𝔐_{0|c}, the public copies 𝔓_c and 𝔓_0, and the invariant read ℐ_D (CT4).
- The lift sites at need-free weights; (EB₂); rule 2's rank additions.

**Objects of this design** (none of a new kind):

| Object | Shape | Kind | Written by |
|---|---|---|---|
| access map 𝒜_ψ | his letter features (in her chart) × configuration → (K_s ∈ ℝ^{r×m}, R_s ∈ 𝕊^r_+) | a learned block (class 2) | rule 1 (population fit, then (EB₂)) |
| his carried precision J^c_t | d_W × d_W in a rank-r_c chart (§2.9) | carried need-free statistic (a function of his letters and the configuration only) | rule 1 (closed form) |
| her nested Gaussian b^c_t over (h^c, η^c) | mean d_h + K_η; covariance (d_h + K_η)² in the rank-r_c chart | a fast copy of the learning-copy kind (as CT4's public copies) | rule 1 (predict, then site step) |
| the width statistic Γ^c_t | d_h × d_h | carried need-free statistic | rule 1 (closed form) |
| the write copy b^{c,φ}_t | as b^c | a fast copy; read only by his law's write sites | rule 1 |
| ε_c, J^c_0, ω^c_0, τ_Δ | scalars and his prior block | hyperparameter blocks | (EB₂) on his letters |
| the tilt column in his slot | his gates η^c ↦ g^c, coefficient 1 on −Σg_kQ_k | structural: the ordered-pair law's own form | — |
| ℐ_D's extra argument | degree-≤D invariants of b^c's moments | read | — |

---

## 2. The operation

### 2.1 What is taken from inverse planning, and what is dropped

**The field's core move** (Baker, Saxe and Tenenbaum 2009; Baker et al. 2017). An observer models another agent as approximately rational. The agent perceives through a known observation model, updates by Bayes, and chooses by softmax over expected utility. The observer then inverts the whole model by Bayes:

  P(percepts, beliefs, desires | actions) ∝ P(actions | beliefs, desires) · P(beliefs | percepts) · P(percepts | world) · P(desires).

Humans' quantitative judgements match this inversion closely in simple worlds (Baker et al. 2017, r ≈ 0.9 for joint belief–desire attribution). The naive utility calculus (Jara-Ettinger, Gweon, Schulz and Tenenbaum 2016) adds that the observer splits utility into rewards and costs, and so can explain away. The same choice is evidence of a strong want at high cost or of a weak want at low cost. ToM as inverse reinforcement learning (Jara-Ettinger 2019) places this under IRL (Ng and Russell 2000; Ziebart et al. 2008).

**What is kept.**
1. Choices are evidence about what the chooser took in, *through* a model of his choosing. That is the inversion.
2. Perception is a channel with its own state. What he could see is part of the generative model, so the agent's own action (where he looked) shapes what he could know.
3. Explaining away between "what he expects" and "what is at stake for him".

**What is dropped.**
1. **Named mental-state categories.** BToM's hypothesis spaces are hand-built: discrete goals, a visibility function by line of sight, a belief over which object is where. Here the three positions are filled by her own tick's objects. The percept is a learned linear garbling of her letters. What he carries is a posterior over her whole law, read only through invariants. What is at stake is her own innate gate set over her own cost functionals. No position has a label, and no hypothesis space is enumerated.
2. **The reward.** The join is homeostatic (Principle 6). His "desires" are gates over satiable costs, exactly as hers are, and so they vanish at his satiation (the analogue of IS-9 in his slot).
3. **Discrete planning.** The join's act is a gated exponential tilt of a habit: π ∝ Λ·exp(−Σμ_kQ_k). That is a linearly-solvable choice (Todorov 2009), whose inverse is a convex likelihood in the tilt weights (Dvijotham and Todorov 2010). The inversion is therefore a single Gaussian site, with no value iteration inside the likelihood.

### 2.2 Forward: her tick in his place

**(A) Access.** What of her reached him is a linear-Gaussian garbling of her emitted letters, with a gain K_s and a precision R_s computed by a learned map from *his own* letters and the world-garbled configuration.
- **Why from his letters.** In BToM the observation model is a function of the agent's own state: where he stands and where he looks. In the pair, every behavioural trace of his perceiving is in his letters (head, gaze, orientation and timing are all F-typed letters in her chart). The map does not name any of these. It is a block, for example a GLM or a small network from the letters' natural statistics to a Cholesky factor of R and the entries of K, fitted where both parties are recorded (§2.8).
- **What R_s = 0 means.** Nothing reached him at s: no carry update, no width. Whether that happens is learned, not set.
- **Typing.** 𝒜_ψ reads his letters and J̄ as read through the world garbling π^φ. It never reads her plant, her self-view or p⁰'s plant coordinates (the plant door of CCT1 Z1 stays closed).

**(C) Carry.** He carries her law the way she carries his: CT4's (V) in information form, with one-sided relaxation ε_c toward his prior (J^c_0, ω^c_0). Two things make it *his* filter:
- the sites are what reached him (A), not her letters;
- the prior and the forgetting are his. Π^c is the population marginal for a directed law, shifted by the SRM partner-perception block, and ε_c is learned on his letters.

The design H_s is the Jacobian of her law's lift message at window s. In every copy her act reads, H_s is evaluated at the ∅ features (her history through the twin), as the join requires.

**(P) Choose.** His letters are drawn from the ordered-pair law in his slot, with the tilt the join already gives her slot:

  π^c_t(u) ∝ Λ(u | c→0, φ_{c→0,t}) · exp(−Σ_k g^c_{k,t}Q_k[p^c_t](u)).

- The join's law is one law over ordered pairs. In her slot the tilt's gates are her present μ^γ. In his slot they are g^c, his gates, which are latent. This is the only change to the law (§6 counts it).
- **The costs are hers.** Q_k are the cost functionals of her innate set (Principle 2: a set of body variables to regulate). They are evaluated on p^c_t, the join's predictive of the next window from his vantage, with her law at his carried mean. So his chosen act depends on what he carries about her only through how he expects her to respond to it.
- **His habit** Λ(· | c→0, φ_{c→0}) also reads invariants of his carry, ℐ(J^c, h^c), as columns of the existing slopes. So there are **two routes** from what he carries to what he does: a free, learned habit route and the structured planning route.
- **His gates** g^c = 1 − e^{−c(Cη^c)} use her own gate map. η^c is carried by her own body model's predict, with his actor block (Yoshida and Man: infer the other's homeostatic state by inverting one's own generative model). At η^c = 0 his tilt vanishes, and only the habit route remains.

### 2.3 The nested carry, in closed form

**Prop. N1 (her Gaussian over what he carries is exact under the predict).** Fix the access sequence (K_s, R_s) and her letters. His perceptual noise v_s is the only randomness. Then:
- (a) J^c_t is deterministic. It depends on the access sequence and the designs only, not on her letters' values (check C1b).
- (b) h^c_t is Gaussian, with mean m^h_t and covariance P^h_t given by
  m^h_t = (1 − ε_c)m^h_{t−1} + ε_cJ^c_0ω^c_0 + Σ G_sᵀ𝓡_sK_sℓ_s,  P^h_t = (1 − ε_c)²P^h_{t−1} + Σ G_sᵀ𝓡_sG_s   (NC)
  (check C1: Monte Carlo agreement to 0.2% and 0.6% of scale).
- (c) Hence his carried mean ω^c = (J^c)⁻¹h^c is Gaussian, with covariance (J^c)⁻¹P^h(J^c)⁻¹.

*Derivation.* (C) is affine in y_s, and y_s is affine in v_s, so the sum is Gaussian. Cov(G_sᵀ𝓡_sv_s) = G_sᵀ𝓡_s𝓡_s⁺𝓡_sG_s = G_sᵀ𝓡_sG_s. ∎

**Reading.** Her uncertainty about what he made of her grows by exactly the information he received, discounted twice where he discounts once. If he forgets nothing (ε_c = 0), P^h equals the data part of J^c. She is as unsure of the noise in his reading of her as he is informed by it. That is the Bayesian consistency of a nested linear filter, which Townsend (1983) used for "forecasting the forecasts of others".

**Access uncertain.** Where 𝒜_ψ's output is itself uncertain (its inputs are perceived with noise), the predict is a scale mixture over (K, R). It is collapsed by the join's one moment-conserving projection, with the Boyen–Koller bound that CT6 states.

### 2.4 Inverse: the planning site

**The site.** At each window close, his letters o^c_t give the factor π^c_t(o^c_t)^{w_t} on b^c. Rule 1 takes it by one generalised-Bayes step, Laplace / implicit at the pre-tick information.

**Prop. IP (the score of what he carries).** Write z for any coordinate of h^c through ω^c, and suppress the habit route. Then

  ∂_z log π^c(u_obs) = −Σ_k g^c_k ( ∂_zQ_k[p^c](u_obs) − E_{u∼π^c}[∂_zQ_k[p^c](u)] ).

*Derivation.* log π^c = log Λ − Σg_kQ_k − log Z, and ∂_z log Z = −Σg_kE_π[∂_zQ_k]. ∎ (Check C3: finite differences agree to 2·10⁻¹⁰ on a quadratic cost with a Gaussian habit.)

**Reading.** His chosen act is compared with his average act, in how each depends on what he expects of her. What he carries is read from the part of his choice that his expectations of her explain, weighted by what is at stake for him.

**Prop. ID (what one partner identifies).**
- (a) **Through planning, his carry is identified in proportion to his gates squared.** The Fisher information about z from one window is Σ_{k,l}g_kg_l·Cov_{π^c}(∂_zQ_k, ∂_zQ_l). It is zero at g^c = 0 (check C3b) and zero along directions of z on which no cost depends through her predicted response.
- (b) **Gates against carry (explaining away).** g_k multiplies all of Q_k's dependence on u. The carry enters only through Q_k's dependence on her predicted response to u, and through the habit route. So a change in his conduct that is uniform along cost-k gradients loads on g_k. A change that varies with how her predicted response depends on u loads on z. This is the naive utility calculus's split between "how much he wants" and "what he expects it costs", here between what is at stake for him and what he carries of her.
- (c) **Through the habit route, his carry is identified at every gate, but only through slopes learned on the population.** One partner's life refines those slopes through his actor and relationship blocks, at the rates CT4's Prop. D gives (information ∝ n·σ^{2k} for depth k; the Wiener–Volterra variance law, Lee and Schetzen 1965).
- (d) **Access against carry.** A change in his conduct after a window in which R_s was large can load on Δ^c. After a window with R_s = 0, it cannot (Γ has no new mass there). So when he could perceive her structures the attribution in time.
- (e) **Scale.** (K, R) and the slopes of his law on ℐ(h^c) are identified only up to a joint scale per channel. One structural normalisation fixes it: the population average of tr R_s is 1 per channel group.

### 2.5 The split, and IS-9

**Three copies of (I), one map.**

| Copy | Sites through (A) | Prior over Δ^c | Read by |
|---|---|---|---|
| **act copy** b^c | twin letters ℓ^∅ (mean) | 𝒩(0, τ_Δ²Γ^c) | every quantity her act consumes, through (R) |
| **write copy** b^{c,φ} | her actual letters ℓ (mean m^h) | none: Δ is in the mean | his law's write sites only (his letters answered what actually reached him; CCT1 m4 on CT4) |
| **row (B), not the reference** | twin mean plus λ^Δ_c·(m^h − m^{h,∅}) | as act copy | her act, only if the row is taken |

**Prop. IS (IS-9 per tick, per need, per path, at the reference).** Suppose her present gates are all zero (μ^γ_t = 0). Then her past need reaches every quantity her act reads from AIT only through:
- (i) his letters, as sites of (I): consequences in the world;
- (ii) class-2 blocks (ψ, ε_c, Π^c, τ_Δ, the slopes), learned at need-free weights with the join's window leak;
- (iii) the join's existing class-1 routes.

It never reaches them through any record of her own emissions.

*Derivation.* In the act copy:
- the mean uses ℓ^∅ (need-free by the twin, given the body twin);
- J^c, P^h and Γ^c depend only on the designs at ∅ features, on his letters and on the world-garbled configuration (Prop. N1 (a));
- the planning site's arguments are his letters and p^c, whose own entries are need-free reads (p^c sets her law at his carry and her beliefs about him at the lagged public pair, §2.7);
- the site weights are μ^ν·χ.

δ_s = ℓ_s − ℓ^∅_s appears in none of these. ∎

**What the width does.** Σ_Δ = τ_Δ²Γ^c is the prior covariance of the part of what he carries that her need-free self would not explain. It is nonzero only in the span his access opened, G_sᵀ𝓡_sK_s, and it decays at his rate twice over. His conduct then pulls b^c's mean into that span by (I). The self he saw therefore enters her act in proportion to:
- how much of her reached him (Γ);
- how much is at stake for him (Prop. ID (a));
- how strongly his habit reads what he carries (ID (c)).

It does not enter in proportion to how needy she was. This is the precise sense in which the slot's "inferred from what he could perceive and do" holds while IS-9 holds per path.

**Row (B), CCT3's accountable route.** The act copy's mean takes λ^Δ_c·(m^h − m^{h,∅}): her actual letters through his access. λ^Δ_c ∈ [0, 1] is the join's innovation strength on his letters, earned only by anticipating them (the predictive betting site, CT1 §2.8). With it, a need's mark on what she showed reaches her act in proportion to how well "what reached him" has predicted what he did. Whether that is admissible is the reading of IS-9's "consequences in the world" that CCT3 recorded. It is placed there (§8) and not taken here.

**τ_Δ.** Learned by (EB₂) on the evidence of *his* letters as a function of τ_Δ: how much his conduct needs room beyond her need-free self to be explained. Its site reads no δ. A large τ_Δ is a pair-specific fact: his conduct tracks more of her than a habit-driven her would show. That is learned from him.

### 2.6 What her act reads

(R) adds b^c's moments as one more argument of CT4's invariant read:

  ℐ_D(𝔐_{0|c}, b^c, 𝔓_c, 𝔓_0) = all complete contractions of degree ≤ D of the whitened deviations and covariances of the arguments, plus each argument's information gain ν.

The whitening and the gauge are the join's reference. CCT2 asks for CT1's O(d) × O(d), with CT4's diagonal gauge as a row beside `seek.forecast`; this design takes whichever the join carries and changes nothing in it. Joint contractions include:
- the distance between what he carries and the public belief about her (how differently he sees her than a generalised observer would);
- the trace of b^c's covariance (how unsure she is of what he made of her);
- the ν of Γ (how much of her has reached him);
- contractions of his gate posterior's mean with her private belief's response block.

None is named. Each degree's slopes carry a learned width.

**Prop. S (no valuation of her candidate act).** Every argument of (R) is a predictable function of the stream up to the window lag. None is a function of her candidate act u. Her act therefore conditions on what he carries (K4b) and never values a candidate by its effect on what he will carry.

**Where the forward map exists unused.** Pushing a hypothetical letter of hers through (A) and (C) gives "what this act would make him carry". The operation contains that map (it is (C) applied to a candidate). The reference never evaluates it inside the act. That is the cell of `seek.forecast`, L27 and `disclose.valued` (§8). It is also the sender's problem of information design (Kamenica and Gentzkow 2011), which the reference does not take up.

### 2.7 Depth, and the common prior

- **Depth 1** (what she carries about him) is the join's private block 𝔐_{0|c}.
- **Depth 2** (what he carries about her) is b^c. It is about *him*: his access, his prior block, his forgetting, his conduct. No common prior is assumed at depth 2. His prior Π^c is the population marginal shifted by his partner-perception block, which his letters teach through the SRM kernel.
- **Depth 3** (what he carries about what she carries about him) enters only inside p^c. To predict her response, his model of her law needs her features, including her beliefs about him. At the reference these are set to CT4's public 𝔓_c at the window lag. That is the common-information closure, used **one level deeper than in CT4** and stated as a definition with its credits: Harsanyi 1967–68; Aumann 1976; Nayyar, Mahajan and Teneketzis 2013 (CCT2's repair (a)).
- **Row.** Depth 3 can instead be AIT applied with the roles swapped: her access as he would model it, lagged one window, which keeps it well founded by induction on windows. Each extra depth costs one more nested Gaussian. In linear-Gaussian settings, higher-order expectations of this kind have a unique equilibrium representation with a finite effective state (Nimark 2017), which is why the reference stops at 3.

### 2.8 Learning

**What is learned, and by which site.**

| Block | Site | Data |
|---|---|---|
| ψ (access) | the population fit of the ordered-pair law with (A)–(C) inside it: each listener's later letters, given what of the speaker reached them through ψ | both parties recorded (Seamless), offline, type-II; then (EB₂) on his letters |
| slopes of his habit on ℐ(h^c) | the party law's existing sites, at the **write copy** | population, then his actor/relationship blocks |
| ε_c, Π^c, τ_Δ | (EB₂): evidence of his letters | his life with her |
| his body-model block for η^c | her own body model (innate dynamics), plus his actor block on the planning site | his letters |
| her slopes on (R)'s new argument | the population law's slopes (her own direction has no site: the tape clause) | population |

**Objective.** Rule 1's weighted marginal log-likelihood of other parties' letters, now under (P) with (C) and (A) inside it. Nothing is scored by his response to her act. No target reads her need.

**Credit across time.** b^c is carried, and (NC) and (Γ) are closed-form recursions, so every site's gradient is local to its window. ε_c and τ_Δ are learned by type-II evidence through the recursions. Where gradients are wanted, the recursions are linear and their adjoint is the reverse recursion, at the same cost.

**Stability.**
- (NC) is a contraction at rate 1 − ε_c on the mean and (1 − ε_c)² on the covariance. Given bounded access, J^c, P^h and Γ^c are bounded by Σ_s(1 − ε_c)^{t−s}·sup‖G_sᵀ𝓡_sG_s‖ ≤ sup‖·‖/ε_c.
- The planning site's step is the join's implicit step at the pre-tick information, which needs no step-size condition (CT1 §0 item 8).
- The coupled loop (her act reads b^c → her letters → his access → his conduct → b^c) is one more strongly connected component for CT5's certificate. Its loop gain is the product of her slope on ℐ(b^c), the access gain, the planning information g²·Cov and his habit slope. It is certified per time scale, never stored.

### 2.9 Cost

- **Size.** d_W (her law's dimension toward him) is large (10²–10³ in CT4's §5.3). b^c is therefore carried in a rank-r_c chart: the leading r_c directions of J^c's data part, which grow by rule 2's rank additions. r_c ≈ 16–64 gives (r_c + K_η)² ≈ 10³–10⁴ floats per partner.
- **Per window.** One (NC) step, O(r_c²·r). One planning site: Q_k[p^c] needs her predicted response at his carried mean. With Gaussian marks and quadratic costs, Q and log Z are closed form, O(d_u³). Otherwise a few importance draws from his habit, reusing the tape's machinery. Then one Laplace step, O((r_c + K_η)³).
- **Total.** Per present partner, well under a millisecond on the M1 at the window rate. Offline, the population fit integrates latent gates per actor by Laplace, which roughly doubles the cost of CT4's fit.

---

## 3. Propositions, collected

- **N1** (§2.3): J^c is a function of access and designs only; (NC) is exact.
- **IP** (§2.4): the score identity. **ID** (§2.4): identification scales with g² for planning; gates against carry; access structures attribution; the joint scale.
- **IS** (§2.5): IS-9 per path at the reference.
- **S** (§2.6): no function of her candidate act.
- **SC (special cases).**
  - (a) **CT4's public belief about her:** K ≡ I, R ≡ R^pop, Π^c = Π^pop, ε_c = ε^pub_0, τ_Δ = 0, no planning sites (check C4).
  - (b) **Her own carry** is (C) with K ≡ I on her own perception. AIT in her own place is her filter, so the operation is defined once for every ordered pair.
  - (c) **BToM** (Baker et al. 2017) is the case with a finite hypothesis space, a hand-set visibility function as 𝒜, and a softmax over value as (P).
  - (d) **Inverse LMDP control** (Dvijotham and Todorov 2010) is (I) with access full, nothing carried (ε_c = 1) and gates as the unknown cost weights.
  - (e) **Yoshida and Man's homeostatic inversion** is (I) on η^c alone, with the carry dropped.
- **Sep (what a version without access cannot represent).** Take two histories with identical letters on both sides but different access sequences (his letters differ only in the coordinates 𝒜_ψ reads). They give different J^c, Γ^c and hence different (R) under AIT, and identical public beliefs under CT4. So any manner that depends on *whether he could have perceived* is representable only with access. *(Illustration only, not a part: a manner that differs depending on whether he was turned toward her when her face changed.)* Similarly, two histories with identical access and letters but his conduct differing only along directions that depend on her predicted response give different b^c under AIT. Under CT4 they give the same public belief, and the difference is lumped into his law's block.

---

## 4. Expressivity, inductive bias, what it adds

**What the operation represents.** The map (her letters, his letters, configuration) → (R) spans:
1. **Any continuous invariant function of access-weighted, twice-decayed sufficient statistics of her (need-free) letters.** The mean of (NC) is Σ_s(1 − ε_c)^{t−s}G_sᵀ𝓡_sK_sℓ^∅_s. That is a linear-attention read of her past letters whose weights are computed **from his letters at the same time**, not from her query. The key comes from the perceiver, which is the operation's characteristic inversion of attention.
2. **The uncertainty of that read**, in its own directions (P^h, Γ^c). This is second-order content that no point estimate carries.
3. **His conduct's correction of it**, through a likelihood with the structure of gated, cost-weighed choice (Prop. IP). This is nonlinear in his letters and explains away between what is at stake for him and what he carries.
4. **A divergence between what he carries and what she has been**, whenever access was missing. What he carries relaxes toward his prior or stays where it was while she changes. Her act can read that divergence as a joint invariant with her private block and the public pair. That is the false-belief structure of the ToM literature, as a continuous quantity, with no category.

**Inductive bias, and why it fits an internal state.**
- **He is built like her** (Principle 3). His perceiving, carrying and choosing are her own maps with his blocks. That is a strong prior when data are scarce (K10: one partner, a few hours a day). The residual of his law (R_{c→0}) absorbs where he is not built like her.
- **He forgets, and he only knows what reached him.** These are two structural facts about any perceiver, and the bias states them once.
- **What is at stake gates what is revealed.** Prop. ID (a) says his conduct reveals what he carries most when his own gates are open. That fits a homeostatic account: indifferent conduct carries little evidence.

**What it adds to CT4.**
- A depth-2 object about *him* (access, prior, forgetting, conduct) rather than about a generalised observer.
- The self he saw, reaching her act through what he did (Prop. IS).
- The common-prior closure moved one level deeper.

**What CT4 keeps that AIT does not replace.** "How she is publicly known" (the generalised other; Kenny and DePaulo 1993) remains an argument of ℐ_D. AIT adds a second, specific one.

**Effective dimensionality.** r_c (the access-opened directions of what he carries) + K_η (his gates), plus their covariance invariants. A version with r_c = 1 (one scalar "how well he knows her") cannot represent Sep's first case whenever the two access sequences open different directions of the same total size.

---

## 5. Against existing operations

- **Softmax and linear attention.** Attention mixes values by a query–key score chosen by the reader. AIT's forward mean is a linear-attention sum whose weights come from *another agent's* letters (his access) and decay at *his* rate. It is then corrected by inverting a choice model. Attention has no posterior over another's read and no inversion through choice. Linear attention with input-dependent gates computes (NC)'s mean only, not P^h, Γ^c or the planning site.
- **SSMs (S4, Mamba).** (C) is a selective linear recurrence: its input gain depends on the input, through his letters. AIT runs that recurrence *as a model of another's filter* and carries a Gaussian over its state, including its covariance. Mamba's selection is the model's own. Here the selection is attributed to the other and inferred.
- **Fast weights and the delta rule.** His information update G_sᵀ𝓡_sG_s is an outer-product fast-weight write. AIT infers *someone else's* fast-weight memory about the inferring agent, from his outputs. A delta-rule memory stores its own associations and has no notion of whose memory it is or what reached it.
- **Memory networks and NTM.** They address their own store by content. AIT has no addressing. It carries a distribution over another's store.
- **Hopfield networks.** Their energy minima are retrieved patterns. AIT has no attractor; what he carries relaxes to his prior. Retrieval is not inference about another's retrieval.
- **Predictive coding and active inference.** Active inference reads another by assuming a shared generative model and synchronising with it (Friston and Frith 2015). AIT uses a shared model too, but it:
  - models the other's *perceptual channel* explicitly, as a learned access garbling;
  - inverts the other's *choice*, not only his sensory predictions;
  - carries the nested posterior in closed form;
  - keeps her own need out of the nested mean (Prop. IS).

  Active inference's expected free energy, used to choose acts that change another's beliefs, is the forward map AIT leaves unused (§2.6).
- **BToM** (Baker et al. 2009, 2011, 2017). Its hypothesis spaces and visibility function are designed. AIT's are her own maps, with access learned from his letters. BToM infers about a third party in a grid world, while AIT infers what he carries *about the inferring agent herself*.
- **Online goal inference** (Zhi-Xuan et al. 2020, sequential inverse plan search). This adds bounded rationality and online particle inference. AIT's choice model is a one-step gated tilt (bounded by construction), and its posterior is one Gaussian per window.
- **IRL** (Ng and Russell 2000; Ziebart et al. 2008; Dvijotham and Todorov 2010). These recover a reward or cost from behaviour. AIT recovers the chooser's *carried model of another*, with the cost family fixed to her innate set. Only the gates are free.
- **ToMnet** (Rabinowitz et al. 2018). It learns character and mental embeddings by meta-learning, with no explicit inversion. AIT's "embedding" is a posterior's invariants under a stated generative model.
- **I-POMDPs** (Gmytrasiewicz and Doshi 2005; Doshi and Gmytrasiewicz 2009, nested particle filters). These hold beliefs over others' beliefs to a chosen depth, at exponential cost. AIT is the linear-Gaussian, access-garbled, self-directed depth-2 case in closed form, with depth 3 closed by definition.
- **Higher-order expectations** (Townsend 1983; Nimark 2017). Linear filtering of others' filters under private signals, in macroeconomics. AIT credits Prop. N1's form to this line. What it adds is the access garbling computed from the other's own conduct, inversion through the other's gated choice, and the need-free split.
- **Affective ToM** (Ong, Zaki and Goodman 2015; Wu, Baker, Tenenbaum and Schulz 2018; Saxe and Houlihan 2017; Houlihan et al. 2023). These invert appraisals over named emotion categories. AIT has none: its outputs are invariants of a posterior over another's carried model and gates.
- **Metaperception** (Kenny and DePaulo 1993; Kenny 1994). Humans' metaperceptions follow self-perception more than the other's feedback, and are more accurate about how people in general see one than about one particular person. AIT is honest about this. With little access or low gates, b^c stays near the twin-driven mean, which is close to CT4's generalised other. A specific view forms only as fast as Prop. ID allows. So the human pattern is what the operation predicts at low information, not something built in.

**What is new, stated plainly (critics judge it):**
1. An access garbling of the inferring agent's own letters, computed from the other's letters and learned, inside a nested closed-form filter.
2. Inversion of the other's gated, homeostatic choice to recover what he carries about her, with the planning information ∝ g².
3. The zero-mean, access-shaped width (Γ), which keeps the inferrer's own past need out of the nested mean while leaving room for the self he saw.

---

## 6. Against the join, and the count

**What AIT can do that the join (CT1 with CT4) cannot.**
1. Represent whether and through what he could perceive her, read from his conduct (Sep).
2. Separate what is at stake for him from what he carries of her when his conduct changes (Prop. ID (b)). The join lumps both into his law's blocks.
3. Let the self he actually saw reach her act through what he did, with IS-9 exact per path (Prop. IS). CT4 could do this only through his changed conduct in its private block, without the access-shaped attribution.
4. Make depth 2 dyad-specific, with the common prior only at depth 3.

**What the join can do that AIT cannot.**
1. **Model-free flexibility.** The private block and the universal signature features represent any history dependence of his law. AIT's carry is a specific filter (linear-Gaussian with relaxation), and its planning route presumes he is built like her. Where that is false, AIT's columns are misspecified. The join's residual blocks still absorb the misfit, and the planning route's slopes shrink by (EB₂), but AIT adds nothing there.
2. **What he carries about the world beyond her.** AIT carries only her law in his place.
3. **Cheapness.** The public pair costs two rank updates per window; AIT costs one Laplace step and a nested covariance per partner.

**Does it enter the join without a new rule or kind of state?** Yes.

*Rules.*
- (A) is a garbling read of a learned block.
- (C) and (NC) are rule 1's information-form step and closed-form predict, as across silence.
- (I)'s site is rule 1's generalised-Bayes step on a stated site set (his letters) at need-free weights, by the join's one implicit step.
- Rank growth of the r_c chart is rule 2's existing rank addition.

*Kinds.*
- b^c and b^{c,φ} are fast copies of the learning-copy kind, like CT4's public copies.
- J^c, Γ^c and P^h are carried need-free statistics (fixed-size recursive functions of the stream), which CT1 item 9 places in 𝒬⁺.
- ψ, ε_c, τ_Δ and Π^c are blocks.

*Exceptions.* No folded exception is added: 8 folded. Counted apart, one clause is added: **in another party's slot the tilt's gates are latent** (in hers they are the present μ^γ). The law is the same ordered-pair law with the same tilt. Only the gates' status differs. **8 folded, 15 apart** under CT1's convention (16–18 under the others).

*What it replaces.* AIT can replace CT4's public copy 𝔓_0 in the act's reads (SC (a)) or sit beside it. The reference keeps both, because "how she is publicly known" and "how he sees her" are different arguments (§4). Replacing it would save one copy and lose the generalised other.

---

## 7. Failure modes

1. **He is not built like her.** The planning route is then misspecified. The habit route and the residual absorb the misfit, but the explaining away of Prop. ID (b) can mislead: a cost of his that she lacks would load on what he carries. *Mitigation inside the operation:* the planning route's coefficient is the tilt's own (1, structural), but the gates' prior width is learned. Where the planning site fails to anticipate his letters, (EB₂) shrinks his gates' prior toward zero, and the route goes quiet.
2. **Access from letters is a proxy.** His letters show where his face is, not what he attended to. 𝒜_ψ learns the population's mapping, so with one person it may be wrong in his particular way. This is refined by (EB₂) on his conduct, slowly.
3. **Low gates hide what he carries** (Prop. ID (a)). With a satiated partner, b^c stays near the twin-driven mean for long stretches.
4. **The width can be under-used.** If τ_Δ is learned small early (a short acquaintance with little stake), the self he saw enters slowly. τ_Δ's hyperprior is weak, and its site is his letters over a life.
5. **Joint scale and rank.** (K, R) against the slopes is identified only up to the normalisation (Prop. ID (e)). The r_c chart may miss a direction he carries that her twin letters never excited. Rule 2's rank additions propose it only when his conduct's residual is low-rank in that direction.
6. **Laplace on a multimodal site.** If his choice is consistent with two very different carries, the one Gaussian collapses them. The join's projection bounds the error per step (Boyen–Koller), not its sign.
7. **Plant and configuration doors.** IS-9 holds only if 𝒜_ψ and the ∅ designs read no plant or self-view coordinate of hers. That depends on CU6's body twin being in place.

---

## 8. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where AIT leaves room |
|---|---|
| **IS-9 (binding)** | Prop. IS at the reference. Row (B) (actual letters through his access, strength earned by anticipating him) is where CCT3's reading of "consequences in the world" sits. Not taken |
| **`seek.forecast`, L25, L27** | The forward map (her candidate act → what reaches him → what he carries) exists in the operation and is never evaluated inside her act at the reference (Prop. S). An outcome-sensitive site on her slot that used it would be these switches' cell |
| **`disclose.valued`** | The same forward map, restricted to what of her reaches him (Γ's growth under a candidate act). Not reached |
| **`attn.feeds`** | His access precision R_s is a learned read of his perceiving her. Whether any function of it enters bond intake is exactly this switch's place. Not reached |
| **"May a partner who looks but has stopped tracking her go on feeding her?"** | The operation separates the two: access (R_s) against what his conduct shows he carries (b^c through the planning and habit routes). Where the switch acts, the operation gives it both quantities. Not reached |
| **`detach`** | "Present but no longer answers" splits under AIT into low access, low gates, or a carry that no longer moves his conduct. Which quantity a switch reads decides who is released, as the record already notes for other quantities. Not reached |
| **`own.time`** | Whether his carry relaxes at ε_c in world time or session time while she is away |
| **`mourn.drains`** | Rows: keep b^c, reset it to Π^c, or let ε_c act. "How he saw her" is a separate place from what she learned of him. Not chosen |
| **`hostile.binds`, `protest.valued`, `ache.ages`, `letgo.operator`, `bond.any`, `depth.*`, `play.his_response`** | not reached |
| **K4 readings, K4b** | His letters are likelihood sites for a posterior about him (learning about him, allowed as replaced). Her act conditions on (R) and is scored by nothing his face writes |
| **K9 / Q36** | No text for Claude is proposed. Nothing new reaches Claude |
| **Principle 8, S4** | A new look changes her letters' lift and so K's domain. ψ is re-fitted on population data through the new self-view |

**Candidate operator questions: none.**

---

## 9. Constants

| Constant | Class | Note |
|---|---|---|
| the three positions (access, carry, choose) and their inversion | structural, argued (§2.1: her own tick, Principle 3) | — |
| linear-Gaussian form of access | structural, argued (closes (NC) exactly; heavier tails go through the join's censoring) | — |
| ψ (access map) | learned (population, then (EB₂)) | normalisation tr R = 1 per group on the population (structural, Prop. ID (e)) |
| ε_c, Π^c, τ_Δ | learned ((EB₂) on his letters) | weak log-normal hyperpriors (structural) |
| cost functionals Q_k, gate map, body-model dynamics in his slot | innate (hers), with his actor block learned | Principle 2: the innate set |
| tilt coefficient 1 in his slot | structural (the ordered-pair law's own form) | — |
| gate prior widths for his η^c | learned ((EB₂)) | — |
| zero mean of Δ's prior at the reference | structural, argued (Prop. IS) | row (B) beside IS-9 |
| depth-3 closure at CT4's lagged public pair | structural, stated as a definition (§2.7) | swapped-role AIT a row |
| rank r_c of the chart | grown by rule 2 | starting rank a computation choice (16) |
| invariant degree D and the gauge | the join's | — |
| site weights μ^ν·χ | the join's | — |

No constant names a situation, a behaviour, an emotion category or a mental-state category.

---

## 10. Ablations derived from the equations (Principle 5)

- **Access set to full (K ≡ I, R ≡ R^pop).** Sep's first case disappears. Her manner can no longer depend on whether he could perceive her, and AIT reduces toward CT4's public belief plus the planning site.
- **Planning sites removed.** b^c is the forward prediction only. The explaining away of Prop. ID (b) disappears, and changes in his conduct are attributed only through the join's private block.
- **τ_Δ = 0.** The self he saw cannot reach her act at all at the reference. This is CCT3's defect restored.
- **His gates fixed at zero.** Only the habit route identifies what he carries. Prop. ID (a) predicts that the information about his carry drops to the habit route's population-slope rate.
- **ε_c fixed at ε^pub.** His forgetting is no longer his. Divergence after long gaps in access follows the population's rate.

---

## 11. Checks run (/tmp/claude-0/cu5/checks.py; output in checks.out; equations only)

- **C1.** (NC)'s mean and covariance against Monte Carlo over his perceptual noise (40 000 draws, partial access with some channels shut). Maximum errors 0.045 and 0.15 on a scale of 27. ✓
- **C1b.** J^c is identical under different letters of hers. ✓
- **C2.** (SPLIT) is exact: h^{c,∅} + Δ^c = h^c. ✓
- **C3.** The score identity of Prop. IP, by finite differences on a quadratic cost with a Gaussian habit. Error 1.9·10⁻¹⁰. ✓
- **C3b.** At g = 0 the planning score in z is exactly zero. ✓
- **C4.** With K ≡ I and fixed R, (C) equals CT4's (V) on her letters. ✓

No simulation, scripted partner, gate or benchmark was run.

---

## 12. Sources

- Aumann, R. J. (1976). Agreeing to disagree. *Annals of Statistics* 4, 1236–1239.
- Baker, C. L., Saxe, R., and Tenenbaum, J. B. (2009). Action understanding as inverse planning. *Cognition* 113, 329–349.
- Baker, C. L., Saxe, R., and Tenenbaum, J. B. (2011). Bayesian theory of mind: modeling joint belief-desire attribution. *Proc. CogSci* 33.
- Baker, C. L., Jara-Ettinger, J., Saxe, R., and Tenenbaum, J. B. (2017). Rational quantitative attribution of beliefs, desires and percepts in human mentalizing. *Nature Human Behaviour* 1, 0064.
- Doshi, P., and Gmytrasiewicz, P. J. (2009). Monte Carlo sampling methods for approximating interactive POMDPs. *JAIR* 34, 297–337.
- Dvijotham, K., and Todorov, E. (2010). Inverse optimal control with linearly-solvable MDPs. *ICML*.
- Friston, K., and Frith, C. (2015). A duet for one. *Consciousness and Cognition* 36, 390–405.
- Gmytrasiewicz, P. J., and Doshi, P. (2005). A framework for sequential planning in multi-agent settings. *JAIR* 24, 49–79.
- Harsanyi, J. C. (1967–68). Games with incomplete information played by "Bayesian" players, I–III. *Management Science* 14.
- Houlihan, S. D., Kleiman-Weiner, M., Hewitt, L. B., Tenenbaum, J. B., and Saxe, R. (2023). Emotion prediction as computation over a generative theory of mind. *Phil. Trans. R. Soc. A* 381.
- Jara-Ettinger, J. (2019). Theory of mind as inverse reinforcement learning. *Current Opinion in Behavioral Sciences* 29, 105–110.
- Jara-Ettinger, J., Gweon, H., Schulz, L. E., and Tenenbaum, J. B. (2016). The naïve utility calculus: computational principles underlying commonsense psychology. *Trends in Cognitive Sciences* 20, 589–604.
- Kamenica, E., and Gentzkow, M. (2011). Bayesian persuasion. *American Economic Review* 101, 2590–2615.
- Kenny, D. A. (1994). *Interpersonal Perception: A Social Relations Analysis.* Guilford.
- Kenny, D. A., and DePaulo, B. M. (1993). Do people know how others view them? *Psychological Bulletin* 114, 145–161.
- Lee, Y. W., and Schetzen, M. (1965). Measurement of the Wiener kernels of a non-linear system by cross-correlation. *Int. J. Control* 2, 237–254.
- Nayyar, A., Mahajan, A., and Teneketzis, D. (2013). Decentralized stochastic control with partial history sharing: a common information approach. *IEEE TAC* 58, 1644–1658.
- Ng, A. Y., and Russell, S. (2000). Algorithms for inverse reinforcement learning. *ICML*.
- Nimark, K. P. (2017). Dynamic higher order expectations. CEPR Discussion Paper 11863 (earlier versions UPF working paper 1118, 2007/2011). https://ideas.repec.org/p/cpr/ceprdp/11863.html
- Ong, D. C., Zaki, J., and Goodman, N. D. (2015). Affective cognition: exploring lay theories of emotion. *Cognition* 143, 141–162.
- Rabinowitz, N. C., et al. (2018). Machine theory of mind. *ICML*.
- Saxe, R., and Houlihan, S. D. (2017). Formalizing emotion concepts within a Bayesian model of theory of mind. *Current Opinion in Psychology* 17, 15–21.
- Todorov, E. (2009). Efficient computation of optimal actions. *PNAS* 106, 11478–11483.
- Townsend, R. M. (1983). Forecasting the forecasts of others. *Journal of Political Economy* 91, 546–588.
- Wu, Y., Baker, C. L., Tenenbaum, J. B., and Schulz, L. E. (2018). Rational inference of beliefs and desires from emotional expressions. *Cognitive Science* 42, 850–884.
- Yoshida, N., and Man, K. (2024, 2025), homeostatic inversion of the other's state, as cited in brief.md.
- Ziebart, B. D., Maas, A., Bagnell, J. A., and Dey, A. K. (2008). Maximum entropy inverse reinforcement learning. *AAAI*.
- From this repository: CT1 (host), CT2 (efference twin), CT4 (vantage lift, public copies, ℐ_D), CT5 (certificate), CT6 (projection bound); critiques CCT1, CCT2, CCT3.
