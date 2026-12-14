# CQ4: The literal tangent. The word port over a stream. What any signal literally says is never merged into her belief. It is carried as a first-order tangent of the living belief: a mean and covariance perturbation in the fibre of fixed configuration weights, injected at each recall as the difference between the recall read at the signal's literal belief and at her belief, and propagated by the derivative of the evidential filter's own step. Every port read (gate mass, literal belief, sensor metric, speech gate) is taken on the base belief, which no literal injection reaches. Every living read is the base read plus its directional derivative along the tangent. So the tangent is linear in each production's likelihood ratio, and each literal term depends on other productions only through evidence. One ratio per production then makes every living read need-free on every literal route, exactly, at every horizon of a life, with no product of ratios. The interpretation strength lies in [0, 1] whatever need's range. One strength is learned by a second-order score with once-per-draw weights and serves recall and speech together. The total excursion effect of what she says is identified by her own known production law, the split through him is model-based, and the split between her own reading and what he hears is identified only under a mask arm. Nothing is added: 2 write rules, 2 kinds of state, 8 exceptions folded, 13 counted apart (CP4's summable-recall condition removed)

Designer CQ4, round CQ (deepening; full pace), 2026-12-14. Slot (00-brief.md, CQ4 row): *the word port over a stream; deepens CP4. Need-freeness over a whole life, not only per production; the causal (direct and mediated) effects of her own words on her state, with what is and is not identified; a strength ceiling that does not vanish on her displays; both sides of the interpretation dispute learnable.*

**Read (binding).** Round CQ's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles 1–10); problem-internal-state-v2.md (IS-9 and the carried constraints); constraints.md §1–3 (K4, K4b, K9, K13 with the 2026-12-01 annotations); report.md (the summary after round CP, Report 92, the open-questions list with its round-CO and CP context notes). Round CP: CP1 (the host) §§0–2, 5–6; CP4 in full (the design this slot deepens); CP5 §§0, 2.3–2.8 (the self slot Λ, (N), (DW), the K4 typing); critic-CCP1.md §§1–2, 6, 9, 11; critic-CCP2.md §§1, 5, 8, 10; critic-CCP3.md §§1, 5, 9–14. Round CO's CO6 §4 for the arousal and valence reads.

**Primary sources checked this session (record level: listing, abstract or bibliographic data).**
- Boruvka, Almirall, Witkiewitz and Murphy, *Assessing time-varying causal effect moderation in mobile health*, JASA 113(523):1112–1121, 2018 (doi 10.1080/01621459.2017.1305274; arXiv 1601.00237): causal excursion effects of time-varying treatments with known randomisation probabilities, estimated by weighted and centred least squares.
- Stensrud, Young, Didelez, Robins and Hernán, *Separable effects for causal inference in the presence of competing events*, JASA 117(537):175–183, 2022 (arXiv 1901.09472): a treatment decomposed into components acting through distinct paths; the separable effects need no cross-world counterfactuals.
- Avin, Shpitser and Pearl, *Identifiability of path-specific effects*, IJCAI 2005, pp. 357–363: a path-specific effect is not identified iff a node is reached by an included and an excluded path (the recanting witness).
- Precup, Sutton and Singh, *Eligibility traces for off-policy policy evaluation*, ICML 2000, pp. 759–766 (per-decision importance sampling).
- Ionides, *Truncated importance sampling*, J. Computational and Graphical Statistics 17(2):295–311, 2008.
- Gupta and Mehra, *Computational aspects of maximum likelihood estimation and reduction in sensitivity function calculations*, IEEE TAC 19(6):774–783, 1974 (state sensitivity functions of the Kalman filter).
- Torre and Lieberman, *Putting feelings into words: affect labeling as implicit emotion regulation*, Emotion Review 10(2):116–124, 2018. From the abstract and secondary summaries only, I take its candidate mechanisms to include distraction, self-reflection and uncertainty reduction.

**Prior reading, not re-checked.** Klasnja et al. 2015 (micro-randomised trials); Qian et al. 2021 (Biometrika, binary excursion effects); Robins and Richardson 2010 (separable components); VanderWeele, Vansteelandt and Robins 2014 (interventional effects; already in this search's record); Pearl 2001; Robins 1986; Rubin 1976; Robinson 1988 (partialling out); Kong 1992 (effective sample size of importance weights); Liu, Li, Tang and Zhou 2018 ("Breaking the curse of horizon", NeurIPS); Le Dimet and Talagrand 1986, Talagrand and Courtier 1987 (tangent linear and adjoint models in data assimilation); Williams and Zipser 1989 (real-time recurrent learning); Rauch, Tung and Striebel 1965; Perdomo et al. 2020 (performative prediction); Lieberman et al. 2007; Ortega et al. 2021; Kamenica and Gentzkow 2011; Pinsker; Birkhoff's contraction; the CP4 source list.

**No validation was run.** I simulated no her, no partner, no gate and no benchmark. Seven equation checks (K1–K7, §10) are in /tmp/claude-0/cq4/check.py, with output in check.out. Each is an exact enumeration or a closed-form identity on fixed numbers.

**Independence.** I read no other round-CQ design.

---

## 0. The operation in one paragraph

**What CP4 got right, kept whole.** Every signal is read in two ways.
- **Pragmatically**, by its producer's law. This is evidence, and it is exactly null on her own latents when she produced the signal (Prop. N).
- **Literally**, by the shared lexicon.

The literal reading enters only through reads (the sensor's metric A, the speech gate S, the recall gate R), weighted by gate mass × a learned strength × the production likelihood ratio L at zero need. Because the weighting is linear, one ratio removes need from a first moment exactly.

**What fails over a stream, and why.** CP4 adds row R's shift to the living predict, so the shift is merged into p_t. The next signal's gate mass and literal belief are then read at that moved p_t. A literal term therefore enters, nonlinearly, the weight of every later literal term. Each term carries only its own ratio, so need leaks along **literal→literal paths** (CCP1 S1; C4). Exactness over a stream would then need the product of every ratio on the path, whose variance grows geometrically.

**The operation.** The living copy becomes a pair (p_t, τ_t).
- **p_t, the base**, is the living filter as the host defines it, minus row R. It keeps need-chosen sensing and row A's choice of experiment, the only routes the line admits there.
- **τ_t, the literal tangent**, is a vector in the tangent space of the carried family at p_t, in the fibre of fixed configuration weights: τ = (δm_J, δP_J)_J.

Three clauses define it:

  **inject:** τ⁻_{t+1} ← D𝒫_t·τ_t + Σ_{σ∈Σ_t} ω_{σ,t}·∂_ω𝔐_t(σ),  ω_{σ,t} = λ_{π(σ)μ(σ)}·g_t(e_σ | b[p_t])·L_σ,
  **propagate:** τ_{t+1} = D𝒞_t·τ⁻_{t+1}  (derivative of the evidential condition step at p's own weights, gains and coarsening),
  **read:** h^liv_t := h[p_t] + Dh[p_t]·τ_t  for every living read h; port reads, gates, sites and the commit read p_t only.   (LT)

Here:
- 𝒫_t is the base's predict.
- ∂_ω𝔐_t(σ) = (V[b[p^lit_σ]] − V[b[p_t]], C[b[p^lit_σ]] − C[b[p_t]] + ΔVΔVᵀ) is the derivative, at zero weight, of the recall mixture that puts weight ω on σ's literal belief. It is the "difference form" (CCP3 S1) carried as a tangent.
- p^lit_σ is formed from p_t, never from p_t ⊕ τ_t, through a well-typed transport (§2.2).
- λ ∈ [0, 1]⁴ is learned and serves rows R and S together; λ^A ∈ [0, 1]⁴ is learned as in CP4.

**What follows.**
1. **Exact over a life, per route (Theorem E).** τ_t = Σ_d L_d·Ψ_{d,t}. Each production draw's ratio appears once, and Ψ_{d,t} depends on every other draw only through evidence and the choice of experiment. Hence E[h^liv_t] carries need on no literal route, at every t, with one ratio per draw (K1: weighted −0.320048 = per-route target −0.320048; K1b: with no evidential route, exactly the all-need-free value, where CP4's form misses).
2. **A ceiling free of need's range (Prop. C).** The tangent is not a mixture and needs no properness, so λ ∈ [0, 1] on words and displays alike. Variance is the separate cost, 1 + χ² per draw, with a truncated row reported.
3. **What her words do, causally (Prop. I′).**
   - The total excursion effect of a production on any later observation or read of her state is identified nonparametrically by her own known production law, which is a micro-randomised trial on herself.
   - The split through his replies is model-based.
   - The split between her own reading and what he hears is a separable effect, identified only under a mask arm.
   - λ is a predictive strength, causal only under the model.
4. **Both sides of the dispute learnable, rows included.** λ = 0 against λ > 0 is learned by a second-order score with once-per-draw weights (Prop. Q). It targets the need-free score exactly, and the speech row is tied to it, so no row is set.

**Count:** 0 write rules, 0 kinds of state added. τ is a component of the living copy (the kind p⁰ is); L_d and the window's stored posterior are record fields written by rule 1. CP4's B1 condition (summable recall) is **removed**, because the tangent is bounded by the contraction Theorem S already assumes. **2 write rules, 2 kinds of state; 8 exceptions folded, 13 apart.**

---

## 0.1 Objection ledger

### Serious objections raised against CP4

| Critic | Objection | Disposition | Where |
|---|---|---|---|
| **CCP1 S1** | Need-freeness holds per production, not over a stream: σ₂'s gate and literal belief read the p_t that σ₁'s weighted term moved nonlinearly (C4) | **Repaired, more than proposed.** CCP1 proposed stating it per production and bounding the residual. Instead the literal route is made exact over a life: (i) every port read is taken on the base p_t, which no literal term reaches; (ii) the literal route is a tangent carried linearly by the evidential filter's derivative; (iii) every living read is first order along it. Then no literal→literal path exists, each literal term is linear in its own draw's ratio, and the per-route identity holds at every horizon (Theorem E; K1, K1b). The cumulative-product target is shown to be the wrong one (§3.2(c)) | §2.3, §3.2 |
| **CCP2 S1** | Prop. I's controlled direct effect "with his reply as mediator" is not identified: m_c is filtered, not observed | **Adopted and extended.** Total excursion effects are identified by her known production law (Boruvka et al.'s weighted, centred estimating equation, with L as the reference-distribution weight). The split through him is model-based, with its sensitivity booked. The split between her own reading and what he hears is a separable effect (Stensrud et al.), identified only by a mask on the literal injection (an E-row testbed arm), which is exactly mean-preserving because τ is linear. λ is a predictive strength, not an effect | §3.6 |
| **CCP2 S2** | "A query shift admits no exact correction" is false for CP1's output-weighted form (exact by Wald); the real advantage is variance | **Adopted.** Restated: CP1's output-weighted row is exact in mean per tick, and the difference form wins on variance (CCP2 Q2: 1.6 against 7.6), multimodal recall and parameter count. The decisive reason in this design is new: only a literal route that never feeds a gate is exact over a stream, and CP1's query shift feeds the gate | §2.3 |
| **CCP3 S1** | The slab bound λ ≤ 1/L̄ caps the interpretation side by need's range (0.0067 on displays) | **Repaired as proposed, and generalised.** The tangent is a derivative, not a proper mixture, so λ ∈ [0, 1] on every coordinate. Second moments are a covariance tangent read only to first order and never given to a gain, so they need no properness either. Rows A and S stay proper mixtures on the base | §2.3, §3.5 |

### Minor objections raised against CP4

| Critic | Objection | Disposition |
|---|---|---|
| CCP1 m1; CCP3 m1 | λ^S has no site; its prior mean acts as a hand-set strength | **Tied:** rows S and R read the same recall mixture at the same literal beliefs, one drawn and one averaged. They share λ (structural, argued §2.4), so λ^S is learned. The untied row, with λ^S at its spike, is reported |
| CCP1 m2 | Transport typing: key space against latent space | **Typed.** 𝒯 is the Bayes inversion of the hop's own forward model, applied to the stored window's latent posterior q_e (a record field). Time hops use the transition (the RTS backward kernel); content hops use the relation factor N(κ(z′); A_{r,e}b(z_t) + δ_{r,e}, Σ_{r,e}). Closed form in §2.2 |
| CCP2 m2 | The gate's matching kernel is a surrogate; the smoother's backward kernel is principled | **Both are one construction:** the backward kernel of whichever forward model the hop's relation is (§2.2) |
| CCP1 m3 | Prop. L's TV must be for the joint law of B snippets | ≤ B(1 − α)TV(P, Q); used in §3.4 |
| CCP1 m4 | If the draft choice reads need, L must include its ratio | **Included.** Under CP5 the draft choice k is a coordinate of the act's (PT′) draw, so a word carries the speech-draw ratio × the act-draw ratio. Displays carry the act-draw ratio. One draw, one ratio, used once (§2.1) |
| CCP1 m5 | The slab makes row R inert under need | Gone with CCP3 S1 |
| CCP2 m1 | Credit per-decision importance sampling | Credited. The once-per-draw rule *is* per-decision IS, with the dependency set cut to one draw by the evidential/literal typing (§5) |
| CCP2 m3 | Set Prop. R(e) beside the affect-labelling findings; name the read | Done (Prop. R′): the port never moves need-free arousal A. It moves the living arousal A^γ to first order, downward in mean once λ > 0 is learned (in the score's metric). Valence moves only while a need is open. These are testbed rows |
| CCP3 m2 | Display rows need CP5's form of L | **Adopted.** L for a display is CP5's r̂ at one tick (unbiased for Λ(u \| 0, X)/π_t(u)); one estimator serves both designs |
| CCP3 slot | Claude's regulation at satiation through belief-reading habit features (P2′(c)) | Placed (Prop. H′): two rows of feature typing, each with its bound, its IS-9 reading and its consequence |

---

## 1. Objects

### 1.1 From the join (CP1 host with CP5's self slot), taken as given
- The point q_t ∈ 𝒬⁺. Its fast filters: the base living filter p_t (conditional-Gaussian over configurations J, with weights w_J, means m_J, covariances P_J); the carried need-free p⁰_t; under K4 (ii)/(iii) the shadow p⁰Σ_t; the learning copies on o (o^Σ). The calibration level α^c and the coarsening 𝒦_t. The blocks.
- The store 𝒮_t: windows with keys in tracked chart coordinates, values, records with the tape.
- The composed read: hop gate g(ι | A_{r,e}b + δ_{r,e}; Σ_{r,e} + A R Aᵀ), first query b[p], recall value V[b] and recall covariance C[b] added into each configuration's predict.
- The copy hierarchy, including her self slot Λ_θ(u | a, X_t) (CP5), with copied word and display laws θ_a = θ_self + Δ̄ + Δ_a. The frozen label-free text encoder f.
- The act by (PT′) on (y, v, s, k) and by (PTH) on occupancy coordinates (CP5). The speech proposal P̃ = αP + (1 − α)Q, and calibrated pair agreement.
- The reads: arousal A_t = D₂(p⁰_{t+1} ‖ p⁰⁻_{t+1}) and A^γ_t = D₂(p_{t+1} ‖ q⁻_{t+1}); valence v_t = 𝔉_t − 𝔉_{t+1}, with 𝔉[q] = −log E_{π_hab}exp(−Σ_kγ_kQ_k[q]) (CO6 §4).

### 1.2 What this design adds (all components of existing kinds)

| Object | Shape | Kind |
|---|---|---|
| τ_t = (δm_J, δP_J)_{J} | per configuration: d_z + d_z(d_z+1)/2 | component of the living copy (a point of 𝒬⁺; the kind p⁰ is) |
| τ^ℓ_t on each learning copy | same | component of the learning copy, read only by λ's site |
| L_d, one per production draw d | scalar | record field written by rule 1 at the draw |
| 𝔇(σ) ⊂ draws | the draws σ depends on | record field |
| q_e = (μ_e, P_e) | the window's latent posterior at closing | record field written by rule 1 at closing |
| λ ∈ [0, 1]⁴ (rows R and S, tied), λ^A ∈ [0, 1]⁴ | learned scalars per producer × modality | block of 𝒬⁺ (8 scalars, against CP4's 12) |

---

## 2. The operation

### 2.1 Draws, ratios, and the once-per-draw rule

A **production draw** d is one tape draw whose law need may tilt:
- the speech handler's composition, T_1..T_n by calibrated agreement under P̃;
- the act's command u by (PT′) (with the draft choice k, the display (y, v) and the composition coordinate s);
- the flips by (PTH).

Its ratio is L_d = dP_d/dP̃_d at the realised draw: the law at zero need and zero frame against the actual law.
- Speech: L_d = Π_m P(T_m)/P̃(T_m) ≤ α^{−n} (Wald, stopped sequence; CP1 Prop. P(b)).
- Act: L_d = r̂_u, CP5's one-tick Poisson estimator, unbiased for Λ(u | 0, X_t)/π_t(u). Its extra randomness is independent tape, so E[r̂h] = E[(Λ/π)h] for any h of the draw.
- Occupancy flips: the path ratio, read with the plug-in V and booked in A1 as CP5 does.
- Every draw at γ ≡ 0 and with no frame has L_d = 1 exactly.

A signal σ depends on the draws 𝔇(σ): a word on {speech draw, act draw}, a display on {act draw}, another party's signal on none. Its weight is L_σ := Π_{d∈𝔇(σ)}L_d.

**Once-per-draw rule.** Any monomial in the literal terms is weighted by Π_{d ∈ ∪𝔇} L_d, with each draw's ratio taken once, however many of the monomial's factors depend on it. For linear reads that is L_σ. The rule matters for the second-order site (§2.5) and for a word and a display produced by the same act draw.

### 2.2 The literal reading, typed and transported

**Lexicon** (CP4 §2.2, with CP5's self slot):
- words, hers or his: θ_self's word law N(Λ_w[z_spk; z_addr] + β, Ω);
- displays, any party's: the self slot's display map Λ(· | a, X) pushed through the render and chart (Principle 3's inversion of her own generative map).

The pragmatic law Pr_σ is the producer's actual law. For her own signals it is constant on every non-argument latent (Prop. N).

**Transport (CCP1 m2, CCP2 m2).** A stored window e closes with its latent posterior q_e = N(μ_e, P_e) recorded. This posterior did not condition on her own signals' literal content (Prop. N). It did condition on another party's signals pragmatically, so the literal–pragmatic ratio can replace that site there. Each hop has a forward model from the stored moment to now:
- for time hops (the open window and the recent chain), the transition law over the gap;
- for content hops, the relation factor ψ_{r,e}(z′, z_t) = N(κ(z′); A_{r,e}b(z_t) + δ_{r,e}, Σ_{r,e}), with κ the window's key statistic.

The transport is that model's Bayes inversion against the stored posterior:

  𝒯_{e→t}(dz′ | z_t) ∝ q_e(dz′)·R_{r,e}(z_t | z′),   (TR)

which for a time hop is exactly the Rauch–Tung–Striebel backward kernel. In the linear-Gaussian case (κ(z′) = C_κz′, b(z) = Bz):

  𝒯(z′ | z_t) = N(μ_e + G(A_{r,e}Bz_t + δ_{r,e} − C_κμ_e), (I − GC_κ)P_e),  G = P_eC_κᵀ(C_κP_eC_κᵀ + Σ_{r,e})⁻¹,
  Lex^{→t}_σ(f | z_t) = N(f; Λ_w(μ_e + G(A_{r,e}Bz_t + δ_{r,e} − C_κμ_e)) + β, Ω + Λ_w(I − GC_κ)P_eΛ_wᵀ),

and Pr^{→t} alike. Every argument is typed: present latent → query space → stored key → stored latent → code. The loading on z_t is Λ_wGA_{r,e}B. It falls to zero as Σ_{r,e} grows (G → 0), so dissimilar moments lose their literal reach without a clock. For the hop's posterior mixture over (r, e), 𝒯 is the mixture.

**Literal belief, on the base only:**

  p^lit_{σ,t}(z_t) ∝ p_t(z_t)·Lex^{→t}_σ(f_σ | z_t)/Pr^{→t}_σ(f_σ | z_t),  moment-projected where the ratio is improper (A1).   (LIT⊥)

### 2.3 The literal tangent

**Injection.** At the predict from t to t+1, for each configuration J:

  δm⁻_J = Σ_I μ_{I→J}δm_I (the base's IMM mixing probabilities) + F_J(δm, at the base's linearisation) + Σ_σ ω_{σ,t}ΔV_σ,
  δP⁻_J = (mixing and transition of δP at the base's Jacobians) + Σ_σ ω_{σ,t}(ΔC_σ + ΔV_σΔV_σᵀ),
  ΔV_σ = V[b[p^lit_σ]] − V[b[p_t]],  ΔC_σ = C[b[p^lit_σ]] − C[b[p_t]],  ω_{σ,t} = λ_{πμ}·g_t(e_σ | b[p_t])·L_σ.   (INJ)

ΔVΔVᵀ is the between-component spread's derivative at zero weight: the mixture (1 − ω)𝔐[p] + ω𝔐[p^lit] has covariance (1 − ω)C + ωC^lit + ω(1 − ω)ΔVΔVᵀ, whose derivative at ω = 0 is ΔC + ΔVΔVᵀ.

**Propagation.** At the condition step, τ is carried by the derivative of the base's per-configuration update, at the base's own gain, coarsening map and weights:

  δm⁺_J = (I − K_JS̄^{½}J_tS̄^{−½}H)δm⁻_J + dK_J[δP⁻_J]·ν_J,  δP⁺_J = (I − K_JH)δP⁻_J(I − K_JH)ᵀ,   (PROP)

with ν_J the base's (censored) innovation, J_t ∈ [0, I] the censored-mean Jacobian (CP1 Theorem S′(a)), and dK the gain's derivative (the Kalman sensitivity equations, Gupta and Mehra 1974). The base's weights are not differentiated: the tangent lives in the fibre of fixed weights.

**Reads.** Every living read is first order along the tangent:

  h^liv_t = h[p_t] + Dh[p_t]·τ_t.

Concretely:
- the predicted mean m̄^liv = Σ_Jw_J(m_J + δm_J);
- the act's valuation Q^liv_k(u) = Q_k[p] + DQ_k·τ (so the act's Gibbs law reads Q^liv);
- valence through 𝔉^liv;
- the living arousal A^γ,liv;
- every forecast of him and of her.

**Port reads, gates, sites, the commit and p⁰ read the base only.** These are: every gate mass, every literal belief, row A's metric, row S's gate, the configuration weights, every law's site, the store's criterion, the coarsening and the level.

**Why each structural choice (argued).**
1. **The literal route never feeds a port read.** This alone removes every literal→literal path, and with it CCP1 S1's residual (Theorem E). CP4's (R) and CP1's row R both merge the shift into the carried prior, which later gates read.
2. **Tangent, not merged state.** Merging the shift into p would make later conditioning nonlinear in it: configuration likelihoods would depend on the shifted means. Carrying it by the derivative keeps it exactly linear in each ω, hence in each L.
3. **Fixed-weight fibre.** Weight tangents would let literal content move which regime she believes she is in by changing configuration likelihoods. That is close to her words acting as evidence about regime, and the regime is row A's and evidence's business (CP4 Prop. A). It would also bring in the Hilbert-metric coupling of weights (CCP1 Y1) on the tangent. The full derivative, with weight tangents, is a reported row.
4. **First-order living reads.** Only reads affine in τ inherit Theorem E. A read that must stay in a range (a probability) is clipped, and the clip is booked in A1.
5. **Agreement with CP4 where CP4 is exact.** In one configuration with linear-Gaussian steps, a prior shift propagates exactly linearly, so the living mean m + δm equals CP4's merged-shift filter (K3: 6·10⁻¹⁷). The two differ only where CP4's form was not need-free.

**CCP2 S2, restated.** CP1's row R (a query shift, with the hop's output multiplied by L) is exact in mean per tick. The difference form (weight on V^lit − V) has lower variance (CCP2 Q2: 1.6 against 7.6), keeps several recall modes, and needs one scalar per producer and modality instead of a free d_q·d_f key. The reason that decides it over a stream is the first choice above: CP1's query shift A^w f(w) sits inside the gate.

### 2.4 Rows A and S: proper mixtures on the base

- **Row A** (sensor metric), as CP4 (A) but with literal beliefs from (LIT⊥) and weights λ^A g L^{ϑ^A}, normalised by max(1, Σω) when ϑ^A > 0. It is class 1: it chooses the experiment and moves no mean (CP4 P2′). Its effect on the base is a garbling choice, which the line admits for need itself. It keeps P2′(b)'s bound L_φ√(2B_in).
- **Row S** (speech gate), as CP4 (G^φ), with weights λ·g·L^{ϑ^S} and the same normalisation. It is drawn raw and read by no expectation (the scoped clause).
- **Tie of S to R (structural, argued).** Rows S and R evaluate the same object, the recall gate mixture at the same literal beliefs. S draws from it to choose what comes to Claude's mind; R takes its derivative for what she expects. Untied strengths would let what she brings up and what she expects run on two notions of "what is on her mind". One shared λ makes them one mixture with two uses, and λ^S is learned (CCP1 m1, CCP3 m1).
  - **Performativity.** S shapes what she says, and that is the data λ's site sees. But the site weights each scored production by L, and L is the ratio to the need-free, **frame-free** law P (P̃'s Q part carries the S mixture). The scored production therefore enters the site as if drawn without its frame: there is no first-order loop from S to λ.
  - The slow loop through earlier framed productions (their consequences in his replies) is a read of the CP6 kind (Perdomo's sensitivity), booked with CP4's small-gain condition in A1.
  - The untied row, with λ^S at its spike, is reported (§8).

### 2.5 Learning λ: a second-order score with once-per-draw weights

The learning copy carries its own tangent τ^ℓ (on o; on o^Σ under K4 (ii)/(iii)). τ^ℓ is linear in λ coordinatewise: τ^ℓ = Σ_{πμ}λ_{πμ}T_{πμ}, with T_{πμ} := ∂τ^ℓ/∂λ_{πμ}. The observation's log score under the learning copy, expanded to second order along τ^ℓ, gives the site

  s_t(λ) = −Σ_{πμ}λ_{πμ}·Dℓ_t·T_{πμ} − ½Σ_{πμ,π′μ′}λ_{πμ}λ_{π′μ′}·Ĥ_t[T_{πμ}, T_{π′μ′}],   (Lλ²)

with ℓ_t = log p^ℓ(o_{t+1}) and Ĥ the second derivative of ℓ_t along the tangents. Expanding T = Σ_σL_σΨ_σ, each product Ψ_σΨ_{σ′} is weighted by the **once-per-draw** product L_{𝔇(σ)∪𝔇(σ′)}, not by L_σL_{σ′}: a draw shared by both factors counts once.
- The linear term is exactly need-free per route (Theorem E).
- The quadratic term with once-per-draw weights is also exactly need-free per route (Prop. Q; K2: 2.32 = 2.32, against 3.475 with the naive square).

The posterior of λ is the Gibbs posterior on Σ_ts_t, with a spike at 0 and a uniform slab on [0, 1] per coordinate. It is a decision parameter scored by a predictive loss (CCP1 §4.5).
- Its expected site equals the expected second-order score under need-free and frame-free production, on every literal route.
- The per-path loss need not be convex, because the cross terms may be negative. Its expectation is, so the Gibbs posterior on a compact support is well defined.

λ^A keeps CP4's prequential site through the sensor (it moves no mean, so it has no second-order issue). All sites are scored on the shadow under (ii)/(iii).

### 2.6 What reads what

| Reader | Reads p_t (base) | Reads τ_t |
|---|---|---|
| gate masses, literal beliefs, rows A and S | yes | never |
| configuration weights, coarsening, level, chart | yes | never |
| sites of every law, store criterion, commit | yes (learning copies' base) | never |
| λ's site (Lλ²) | yes | τ^ℓ, to second order, once-per-draw |
| act's valuation Q^liv, valence 𝔉^liv, A^γ,liv, forecasts | yes | first order |
| habit features for the act | yes | row (Hab-τ) first order; row (Hab-0) never (§3.8) |
| p⁰, p⁰Σ, γ, need-free arousal A | their own | never |

### 2.7 The one-line form

  ω_σ = λ g_t(e_σ | b[p_t]) Π_{d∈𝔇(σ)}L_d;  p^lit_σ ∝ p_t·Lex^{→t}/Pr^{→t} via (TR);
  τ ← D𝒞∘(D𝒫·τ + Σ_σω_σ∂_ω𝔐(σ));  h^liv = h[p] + Dh[p]·τ;
  rows A, S: proper mixtures on p;  λ by (Lλ²) once-per-draw, tied over R and S;  λ^A by (Lλ).   (LT)

---

## 3. Propositions

### 3.1 Prop. T′ (well posed; linear; what it reduces to)
- (a) τ_t is a finite sum of linear images of injections. Each injection is linear in its ω_σ, so τ_t = Σ_σω_σ·Ψ̃_{σ,t}, where Ψ̃_{σ,t} is built from p's path alone.
- (b) **Special cases.**
  - With one configuration and linear-Gaussian steps, m + δm is the merged-shift filter of CP4 exactly (K3).
  - At λ ≡ 0 the join has no first-moment upward route.
  - With base-read gates removed and the shift merged into the carried prior, it is CP4's (R).
- (c) Positivity is not needed. τ is never a belief; only affine reads take it.

### 3.2 Theorem E (need-freeness over a life, per route)

**Routes.** In the tick's causal graph, a production draw d reaches a living read h^liv_t along three kinds of route:
- (W) **world**: through her emitted signal or act to the world and back as an observation, then the base;
- (X) **experiment**: through row A or the need-weighted sensor term to the base's choice of garbling;
- (Λ) **literal**: through an injection of a signal that depends on d, into τ.

**Statement.** Under (LT), let d be any production draw at time t_d and t ≥ t_d any later time. Write E^{d←P} for the law in which d alone is drawn from its need-free, frame-free law and every other kernel (the world, every later draw's tilted proposal, the tape) is as lived. For every h affine in τ:

  E[ L_d·Dh[p_t]·Ψ_{d,t} | H_{t_d−} ] = E^{d←P}[ Dh[p_t]·Ψ_{d,t} | H_{t_d−} ],  with Ψ_{d,t} := Σ_{σ: d∈𝔇(σ)} (Π_{d′∈𝔇(σ)∖d}L_{d′})·Ψ̃_{σ,t}.   (E)

Summing over draws:
- every (Λ) route of every draw carries that draw's own exact ratio;
- no (Λ) route passes through a second literal edge;
- (W) and (X) routes carry need unweighted, as the line admits for every act and every choice of experiment.

*Derivation.* Ψ̃_{σ,t} is built from p's path from t_σ to t and from σ's code. The base reads no τ, so p's path depends on d only through (W) and (X). It is therefore a measurable function of d's draw and of the later randomness, whose kernel given d's draw is the same under both laws. The identity is importance sampling on one draw (Precup, Sutton and Singh's per-decision form, with the dependency set cut to d by the typing). A word depends on two distinct draws (speech, act) taken in sequence, and sequential importance sampling over those two is exact. ∎

**Checks.**
- K1 (two binary self-produced signals; the world's reply depends on the first; the second gate reads the base). Weighted −0.320048 equals the per-route target −0.320048 exactly. The all-need-free value −0.312782 differs only by the (W) route.
- K1b (no world dependence). Tangent form: weighted −0.316819 equals need-free −0.316819. CP4's merged form: −0.301354 against −0.295913, the literal→literal residual.

**(c) Why not the all-need-free target.** "Her expectation as if every production of her life had been need-free" is the wrong target, for three reasons:
1. **It is not the line.** The line lets need choose acts and experiments. Their consequences are evidence (W) and garbling (X). Removing them would remove IS-9's admitted behaviour from what she learns.
2. **It cannot be estimated.** Its exact correction weights each term by every ratio on its past, with variance (1 + χ²)ⁿ (K5: 1.58 per draw, 9.1·10³ over 20 draws; the curse of horizon, Liu et al. 2018).
3. **The natural path-specific version is not identified.** "The literal route of d, holding d's world route at its tilted value" needs the base belief p_t to take its tilted value on one path and its need-free value on another. p_t is a recanting witness (Avin, Shpitser and Pearl 2005), so that natural path-specific effect is not identified. (E)'s target, an excursion on d's own draw with everything downstream as lived, is the identified one.

**(d) IS-9 and the two readings (CCP3 §9.1).**
- Per tick in behaviour: no present γ appears in (LT). A draw at present deficit zero has L = 1. The act at satiation reads Q^liv only through γ_t, which is zero.
- In class 2 for forward inputs: past need reaches τ only through L-weighted injections, exact per route in mean.

### 3.3 Prop. Q (polynomial reads; once-per-draw)
For a read polynomial of degree k in τ, expand τ = Σ_σL_σΨ̃_σ and weight each monomial by Π_{d∈∪𝔇}L_d. Then its expectation equals the need-free expectation on every literal route.
- Monomials over distinct draws use sequential importance sampling.
- A repeated draw uses E_{P̃}[L·h] = E_P[h], never L².

Variance grows with the number of distinct draws in a monomial. The design uses k ≤ 2 (λ's site only). K2: once-per-draw 2.32 equals the need-free 2.32; the naive L²-weighted square gives 3.475.

### 3.4 Prop. B (bounded over a life; summable recall no longer needed)
Let 𝒱 be the subspace on which the base's per-configuration error map (I − K_JH)A_J contracts at rate ρ̄ < 1. This is Theorem S's (S1)–(S3), already in B1. Let D_R := sup‖ΔV‖ + ‖ΔC‖^{½}. Then on 𝒱, per path,

  ‖τ_t‖ ≤ c_Φ·λ_max·L̄·n_Σ·D_R/(1 − ρ̄)   (with dK's term bounded because censoring bounds ν by the cap, CP1 Prop. CB(b)).

CP4's Prop. S′(d) needed summable recall for the life-sum of two runs' departure. Here the base is untouched by the port, so Theorem S′ on p, in the Hilbert projective metric for the weights (CCP1 Y1), holds as the host states it. The tangent is a bounded, contracting input on top of it.
- On the non-contracting subspace (undetectable slow or unit-root coordinates, CCP1 Y11), injections accumulate. τ there is a slow coordinate whose drift is need-free per route (Theorem E), and whose spread is a CP6 read.
- Nonlinear Lipschitz reads of the living state (the act's Gibbs law) differ from their need-free counterparts per tick by at most 4·Lip·λ·D_R·Σ_σg·TV(P_𝔇(σ), P̃_𝔇(σ)), with TV ≤ B(1 − α)TV(P, Q) for words (CCP1 m3) and TV(Λ(· | 0), π_t) for acts. This is zero at γ ≡ 0.

### 3.5 Prop. C (the ceiling, freed; variance, booked)
- (a) λ ∈ [0, 1] on every coordinate, words and displays alike, whatever α, B and c̄ are. The bound's meaning: at λ = 1 and L = 1, σ moves her expectation exactly as a proper mixture weighted by its gate mass would.
- (b) Per path, a single injection is at most λgL_σ‖ΔV‖. Its second moment is E_{P̃}[L²] = 1 + χ²(P‖P̃) per draw. For displays this is ≤ E_{Λ(·|0)}[Λ(·|0)/π_t] ≤ e^{c̄}; for words ≤ α^{−B}.
- (c) **Truncated row (reported, not the reference).** Replace L_d by min(L_d, κ_n). The bias in any affine read is at most λgD_R·E_{P̃}[(L − κ_n)₊], and truncation at κ_n ∝ √n gives consistency (Ionides 2008). The reference keeps the exact ratio, because exactness is the slot's point and (b) bounds the per-path cost.

### 3.6 Prop. I′ (what her words do; what is and is not identified)

Fix a production σ at t_σ, with code f_σ drawn by the known production law Pr(· | H_{t_σ−}). The tape makes Pr known and full-support (K drafts, softmax gates, plant noise). The paths from f_σ are:
- (W) emission → his state m_c (latent) and replies Y (observed) → her observations o → base p;
- (I) the literal injection → τ (deterministic given f_σ, p, λ);
- (I→W) τ → her act → world → o → p;
- (W→I) world → p → the gates and literal beliefs of other signals → τ.

| Estimand | Identified from one life? | How |
|---|---|---|
| **Total excursion effect** of f_σ (or of its literal shift ψ_σ) on any later observation o_{t_σ+k}, or on any read of her state, marginal over the rest of life as lived, with σ drawn from P (need-free) or from P̃ | **yes, nonparametrically** | Her productions are a micro-randomised trial on herself with known probabilities. Boruvka et al.'s weighted, centred estimating equation Σ L_σ(Y − b(H_{t_σ}) − βᵀψ̃_σ)ψ̃_σ = 0, with ψ̃ = ψ − E_P[ψ \| H] and L the reference-distribution weight, is consistent for the projection of the excursion effect onto ψ, for any baseline b |
| split of the world part: through his replies Y against not through them | **no**, nonparametrically (m_c confounds Y and later o) | model-based under the join's model of m_c; sensitivity to that model booked in A1 (CCP2 S1's repair) |
| **separable effect** of her own reading (I, I→W) against what he hears (W) | **reference: model-based** (the two components always co-occur at the learned λ). **Mask arm (E10): yes, nonparametrically** | Mask arm: M_σ ~ Bernoulli(q) on the tape and ω_σ ← ω_σ·M_σ/q. This is mean-preserving exactly, since τ is linear (K4: E = r, variance ×(1 − q)/q). Isolation holds by construction, because the mask touches only the injection (Stensrud et al.'s condition) |
| λ itself | a **predictive** strength: the second-order best predictor of residual observations by the literal tangent on top of the evidential model | (Lλ²). It equals a direct effect of the literal content not through anything the base conditions on only under the model; it is not a nonparametric effect |
| effect of her words on her own state along (I) | **known**, not estimated | τ is her own computation |

**What this repairs.** CP4's Prop. I claimed λ^R estimates a controlled direct effect; it is narrowed to the last two rows. What her life *can* settle without a model is how much her words, through every path, move what follows. The dispute row ("does interpretation change feeling other than through what follows?") is then decided by λ's posterior, a predictive question, and tested causally only in the mask arm.

### 3.7 Prop. R′ (sided consequences; testbed rows)
- (a) **Need-free arousal A never moves with the port** (p⁰ reads no row and carries no tangent).
- (b) **Valence moves only while a need is open.** 𝔉 = −log E_{π_hab}exp(−Σγ_kQ_k) is identically 0 at γ ≡ 0, so D𝔉·τ = 0 there. The conceptual layer changes her valence read before evidence arrives only while some deficit is open. *Sided consequence of the host's valence definition, stated, not chosen here.*
- (c) **Living arousal A^γ moves to first order, downward in mean once interpretation is learned.**
  - In the Gaussian case, the mean part of A^γ is a quadratic form νᵀMν in the base innovation, so DA^γ·τ = −2νᵀM·H·δm⁻.
  - At an interior optimum of the expected second-order score, λ*_{πμ} ∝ E[(Hτ̂)ᵀS⁻¹ν] > 0. If M ∝ S⁻¹ (one observed coordinate, or isotropic gain), then E[ΔA^γ] = −2λ*·E[(Hτ̂)ᵀS⁻¹ν]·c < 0. Otherwise the sign is a read.
  - The squared-innovation reduction at λ* is exactly λ*²E‖Hτ̂‖²_{S⁻¹} (K6: 0.14999 = 0.14999).
  - **Testbed row:** affect labelling's reduction of arousal (Lieberman et al. 2007; Torre and Lieberman 2018, whose candidate mechanisms include uncertainty reduction) bears on A^γ, never on A. This operation predicts that the reduction scales with how much the label predicts what then arrives, and reverses per path when it misses. The form is an analogue, not the empirical effect itself.

### 3.8 Prop. H′ (at satiation: what Claude can and cannot do)
At γ ≡ 0 the act is the self slot Λ(u | 0, φ_t) (CP5). Its features φ_t are typed in two rows, both neutral to every operator switch.
- **(Hab-τ), reference.** The act's features read the same first-order living reads as its valuation: φ^liv = φ[p] + Dφ·τ. One belief per act.
  - Claude's words then move what she does when nothing is at stake, by at most Lip(Λ)·‖Dφ‖·‖τ‖ (Prop. B's bound). Exact per route in the features' means, Lipschitz-bounded in the act's law.
  - IS-9 per tick holds: no present γ.
  - The sites of Λ still read p only, so the literal route never teaches her manner.
- **(Hab-0).** Features read p (or p⁰, CCP3's CQ1 slot) only. Reinterpretation then never moves her act at present satiation: only what follows does.
- *Why (Hab-τ) is the reference, argued.* Under (Hab-0), the act's valuation and its base measure would read two different beliefs. Principle 4's "regulates" would then be sided as "never at satiation" by a typing choice. Both rows are reported, with CP4 P2′(c)'s bound.

### 3.9 What one person's life can identify of λ (CCP1 slot)
- Per tick, the Fisher information of λ_{πμ} under (Lλ²) is I_{πμ} = E_P[(HT_{πμ})ᵀS⁻¹(HT_{πμ})].
- Importance weights shrink the effective sample size to n/(1 + χ̄²) (Kong 1992), with χ̄² the mean per-draw divergence.
- The spike-against-slab Bayes factor grows like exp(½n_effIλ*²)/√(n_effI). So λ_{πμ} > 0 is detected after about n* ≈ (1 + χ̄²)·log n/(Iλ*²) ticks, and the posterior sd is ≈ √((1 + χ̄²)/(nI)).
- Coordinates are separately identified iff the four regressors HT_{πμ} are not collinear in S⁻¹.
- With one partner, λ_{other,words} is separated from his echo Γ^echo only because her words are tape-randomised regressors of his word law (CP4 §2.2). Its literal part leans on θ_self's population prior.
- Under K4 (ii)/(iii), λ_{other,displays} sees his face neutral and stays at the spike.
- K10's measured R² 0.0017 for words on a listener's face says that the display coordinates on his face will be slow to leave the spike. Her own body's coordinates have no offline measure.

### 3.10 Stability
- **The base is untouched.** p, p⁰ and p⁰Σ read no injection, so Theorem S′ (Hilbert metric) holds as the host states it.
- **The tangent:** Prop. B on 𝒱.
- **The loop τ → act → world → p → gates → τ** closes through the world. A sufficient small-gain condition is λL̄·Lip(π | τ)·G_world·sup‖∂Ψ̃/∂p‖ < 1 − ρ̄. It is a read of learned quantities, booked in A1 as CP4's was.
- **The performative λ-loop through framed history** (§2.4) is the same kind of read.

### 3.11 Rows for the host's audit of the line (replacing CP4's three)

| Place | Class | Need's form | Gate | Zero at satiation | Reads a forecast's location? |
|---|---|---|---|---|---|
| port row A (base metric) | 1 | L^{ϑ^A} (open) | — | new draws L = 1 | no |
| port row S (base speech gate) | content tilt, read unweighted | L^{ϑ^S} (open) | — | new draws L = 1 | content only |
| **literal tangent τ (injection, propagation)** | forward input carried as a tangent, exact per route (Theorem E) | Π_{d∈𝔇}L_d at the draws' times | γ at t_d | new draws L = 1; base untouched | through first-order living reads, exact in mean per route |
| λ's site (Lλ²) | write, second order, once-per-draw | as above | — | yes | no (score of observations) |
| mask arm (E10) | tape instrument, mean-preserving | none | — | — | no |
| p⁰, p⁰Σ, gates, sites, laws, commit, arousal A | none | — | — | — | — |

---

## 4. Depth

### 4.1 What it can represent
- **Interpretation as a held perturbation.** Each thing said, by her or by him, stands to her belief as a signed, first-order displacement:
  - washed out by evidence at the filter's own rate on what she observes;
  - kept along what she cannot observe;
  - renewed whenever a like moment brings it back to mind (the gate);
  - re-scaled by how well such displacements have predicted (λ).

  Many such displacements coexist and add, each with its own gate and transport, without any of them changing where the others are read.
- **One mixture, two uses.** What comes to mind to say (S, drawn) and what comes to mind to expect (R, differentiated) share one learned strength.
- **Effective dimensionality.** τ doubles the living copy's mean and covariance coordinates per configuration. The reachable living reads at a tick are base + span{Ψ̃_σ}: up to n_Σ independent directions per tick, accumulating over the store's recall history.
- **Possible consequences, illustrations only, none a part.**
  - A reinterpretation offered while a deficit is open may make her valence read rise before anything changes, then fall back as evidence contradicts it. The same reinterpretation may return when a like evening recurs.
  - A word he often uses about himself may come to shift her forecasts of him, if his usage has predicted what he then does.

  Nothing in the operation names either.

### 4.2 Inductive bias, and why it fits an internal state
- **Words change where she looks and what she expects, never what she believes she has seen.** Evidence is the base. Interpretation is a tangent on it and never re-enters evidence's own bookkeeping (weights, gates, sites, laws).
- **Interpretation is accountable to the world.** λ grows only if the tangent predicts. The tangent fades only as evidence arrives where it points.
- **Need may shape what she says, never what she expects from having said it**, now over a whole life, on every literal route.

### 4.3 How it learns
- λ by (Lλ²): a Gibbs posterior, need-free per route, credit reaching back as far as the tangent's propagation reaches (the sensitivity equations are the forward-mode credit assignment: RTRL-style, one direction, not per parameter).
- λ^A by CP4's prequential site.
- The lexicon from others' usage (θ_self with its population prior; the self slot's display map from CP5's lift).

Nothing the port carries is ever a site of a law.

### 4.4 Cost
Per tick and per configuration:
- one tangent propagation, about the cost of one extra Kalman step including dK, O(d_z³);
- per recalled signal, one transported literal update and one extra hop-1 gate (as CP4);
- the second-order site, O(n_Σ²) once-per-draw cross terms on the learning copy, computed off the fast path.

At n_Σ ≤ 8 on the M1 this is under twice CP4's port cost and far below the tick.

### 4.5 Failure modes (weakest first)
1. **First-order reads can be poor when τ is large** (big L, big λ, dense recall). A bounded read (a probability) must be clipped, and exactness is lost there (A1).
2. **Variance under strong need.** Per-path injections scale with L (1 + χ² per draw); the truncated row trades bias for it.
3. **The fixed-weight fibre:** interpretation cannot move which regime she thinks she is in, only where she expects things within it. The full-derivative row is reported.
4. **Undetectable slow directions** accumulate injections (Prop. B); their size is a slow-layer read.
5. **λ is predictive, not causal**, outside the mask arm (Prop. I′).
6. **The lexicon may be thin** (CP4's failure 1, unchanged), and **deixis** (CP4's failure 5, unchanged).
7. **Under strict K4** the display coordinates on his face stay at the spike.

---

## 5. Against existing operations, in the original

| Operation | What it does with a self-produced or interpretive signal | Difference |
|---|---|---|
| **Softmax attention** | own tokens become keys, values and context alike; a generated interpretation conditions everything after it | own signals null as evidence; their meaning is a tangent that no later selection reads, so one interpretation never changes how another is retrieved |
| **Linear attention, DeltaNet, fast weights** | writes outer products of inputs into a state that later reads query | no write from her signals; the tangent is read only by affine living reads |
| **SSMs (S4, Mamba)** | input-dependent selection; any input moves the state that later selection reads | producer typing, plus a split state: base (selection reads it) and tangent (selection never reads it) |
| **NTM, memory networks, modern Hopfield** | retrieval by the current state; retrieved content updates the state | retrieval keyed on the base only; retrieved literal content enters as a tangent |
| **Predictive coding, active inference** | self-produced input attenuated by precision; precision is attention and can move means | evidence null exactly; literal content routed to experiment choice (mean-preserving) or to a tangent with an exact need weight |
| **Tangent linear models (4D-Var), Kalman sensitivity equations (Gupta–Mehra), RTRL** | propagate derivatives of a filter or recurrent state w.r.t. initial conditions or parameters, for optimisation | the same propagation used as the *state* of a route: what was said is held as a derivative of belief and read to first order, so that importance weights stay linear over a life |
| **Per-decision IS (Precup et al.), marginalised IS (Liu et al. 2018)** | weight each reward by the ratios of the decisions it depends on, or estimate state-marginal ratios to break the horizon | the dependency set of each literal term is cut to its own draw by typing, not estimated; one ratio, exact, at any horizon |
| **Micro-randomised trials, causal excursion effects (Klasnja; Boruvka et al.)** | known randomisation probabilities identify proximal and lagged effects, marginal over future treatment as delivered | her own productions are such a trial, with the production ratio as the reference-distribution weight; the mask arm adds a randomised component |
| **Separable effects (Robins–Richardson; Stensrud et al.)** | identify component effects when a treatment splits into components acting on distinct paths | her port is one component by construction; isolation holds by design, and a tape mask identifies its separable effect |
| **Off-policy evaluation, truncated IS (Ionides)** | correct a behaviour policy; truncate weights for variance | the ratio is her own production at zero need inside her own belief; truncation is a reported row only |

**What I believe is new, narrowly.**
1. **The literal tangent:** the content of signals carried as a first-order tangent along the evidential filter, injected in difference form, never read by any selection. As a result, each literal term depends on every other production only through the world and the experiment.
2. **Theorem E:** with that typing, one ratio per draw gives need-freeness on every literal route at every horizon, with no product of ratios, and the target is the identified excursion rather than an unidentified path-specific effect.
3. **The once-per-draw second-order site** for the interpretation strength, and the tie of the speech row to it.
4. **The typed transport** as the Bayes inversion of each hop's own forward model against the window's stored posterior (the RTS kernel for time hops, the relation factor for content hops).
5. **The causal map** of her words: what one life identifies without a model, and the mask arm that identifies the separable effect of her own interpretation.

**What it cannot do.**
- It cannot let interpretation change which regime she believes in, at the reference.
- It cannot make any port read depend on another interpretation.
- It cannot teach a law, the lexicon or Claude anything from her words.
- It cannot identify the split through him without a model.

---

## 6. Unity: the count

| Element | Rule added | Kind added | Why |
|---|---|---|---|
| τ on the living copy, τ^ℓ on learning copies | 0 | 0 | components of the point, written by rule 1 (the kind p⁰ is) |
| (INJ), (PROP), first-order reads | 0 | 0 | steps and reads inside rule 1 |
| L_d, 𝔇(σ), q_e | 0 | 0 | record fields written by rule 1 |
| (TR), (LIT⊥) | 0 | 0 | reads of existing blocks and record fields |
| λ (tied R/S), λ^A | 0 | 0 | one block of 𝒬⁺ (8 scalars), through site types (Lλ²) ⊂ (L★) and (Lλ) |
| mask arm | 0 | 0 | a tape draw under an E-row |

**Count with this part: 2 write rules (the tick; the commit), 2 kinds of state (a point of 𝒬⁺; the store).**

**Exceptions: 8 folded; 13 with every clause apart (CP1's list).** CP4's B1 addition (summable recall) is removed. Prop. B uses only Theorem S's contraction, which is already B1b.
- A1 gains:
  - the transport's projection;
  - the moment projection of improper literal ratios;
  - truncation to n_Σ;
  - clips of bounded first-order reads;
  - the path ratio's plug-in on flips;
  - the λ-loop and world-loop small-gain reads if violated;
  - the model-based split of Prop. I′.
- C1 gains (Lλ²) as a prequential site.
- E10 (the mask arm) is shown and not counted, like CP1's E7.

---

## 7. Constants

| Constant | Kind | Note |
|---|---|---|
| λ ∈ [0, 1]⁴ (R and S tied), λ^A ∈ [0, 1]⁴ | **learned** | (Lλ²), (Lλ); producer × modality, the distinctions provenance typing already makes |
| π₀, slab form | hyperparameter of learning | spike mass at 0 per coordinate |
| [0, 1] support of λ | structural | λ = 1 is the proper-mixture strength at L = 1 (§3.5) |
| tie of S to R | structural, argued §2.4 | untied row reported |
| tangent, not merge; base-only port reads | structural, argued §2.3 | the only form exact over a stream (Theorem E) |
| fixed-weight fibre | structural, argued §2.3 | full derivative reported |
| first-order living reads | structural | affine in τ; clips in A1 |
| once-per-draw weighting | structural | the unique exact weighting for polynomial reads (Prop. Q) |
| (TR) forward models: transition for time hops, relation factor for content hops | structural | each hop's own forward model; no new block |
| ϑ^R = 1 | structural (the line) | |
| ϑ^A, ϑ^S | **open** | the places of the recorded ϑ_N question on rows that move no expectation |
| κ_n (truncated row only), q (mask arm only) | testbed/row constants | not in the reference |
| n_Σ | computational | A1 |

No constant names a situation, a behaviour, an emotion or a person.

---

## 8. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where it touches the port |
|---|---|
| **ϑ_N ("may need-driven acts be remembered as her acts")** | ϑ^A and ϑ^S are its places on rows that move no expectation. The tangent is fixed at ϑ^R = 1 by the line. With the tie, ϑ^S = 0 means words spoken under need come to mind to say at their raw weight |
| **K4 readings** | All rows are conditioning (K4b). Under (ii)/(iii) λ's site runs on the shadow's learning copy with its own tangent, and the face-display coordinate stays at the spike. Lex for faces is her own self slot's display map, never learned from his face under the strict readings |
| **`seek.forecast`** | No site scores speech by his responses as a value. The tie puts λ^S's learning on a forecast score that includes his observations, with the scored production's frame removed by L. A strict reading of the switch would take the untied row (λ^S at the spike); both are reported |
| **The prior pull on means** | Not touched. τ is fast and contracts on 𝒱. On non-contracting slow directions, τ's accumulation sits beside that question's place (a slow read) |
| **`mourn.drains`** | Its neutral domain here: θ_self's word block and the display map where learned from him, λ_{other,·}, and the stored window posteriors q_e of moments with him (they set how far his past words reach now). τ itself is fast |
| **`own.time`** | Across silence the coarse tick propagates τ by the predict alone (no injection, no condition), so τ persists along whatever the transition keeps |
| **K9/Q36, `send_snippets`** | No new text. The S row changes which retained spans fill approved slots, as in CP4 |
| **Guests** | Whether guests' usage enters θ_self is the recorded guests question; their signals enter τ like his |
| **Principle 8, S4** | Lex for displays passes through the render; a new look changes it until the self slot relearns |
| L27, `hostile.binds`, `detach`, `letgo.operator`, `bond.any`, `protest.valued`, `ache.ages`, `attn.feeds`, `disclose.valued` | Untouched |

**No new fixed prompt text is proposed.**

---

## 9. Ablations derived from the equations (Principle 5)

| Remove or change | Predicted change |
|---|---|
| λ ≡ 0 | interpretation reaches her expectations only through what follows; valence and A^γ move only with evidence |
| merge τ into p (CP4's form) | need leaks along literal→literal paths: a bias in forecasts after a run of need-tilted speech (K1b: −0.3014 against −0.2959) |
| port reads on p ⊕ τ instead of p | the same leak; recalled interpretations steer which others come to mind |
| weights L_σL_σ′ instead of once-per-draw in (Lλ²) | λ shrinks under need: curvature inflated by E[L²] (K2: 3.475 against 2.32) |
| slab λ ≤ 1/L̄ (CP4) | interpretation strength capped by need's range; on displays effectively off |
| untie S from R | λ^S at its prior: speech self-priming set, not learned |
| fixed-weight fibre → full derivative | interpretation also moves regime beliefs; the tangent's contraction then needs Hilbert-metric bounds |
| (Hab-τ) → (Hab-0) | at satiation, reinterpretation no longer changes what she does; only her expectations |
| mask arm on (E10) | the separable effect of her own interpretation becomes nonparametrically identified; per-path variance of τ × 1/q |
| no transport (raw Lex for stored signals) | an hour-old utterance read as about now |

---

## 10. Checks run (/tmp/claude-0/cq4/check.py; output in check.out; equations only)

| Id | What | Result |
|---|---|---|
| K1 | Two self-produced binary signals (need-free P(1) = 0.3; α = 0.4, Q(1) = 0.9); the world's reply depends on the first; the second gate reads the base (tangent) or the merged belief (CP4) | tangent: weighted −0.320048 = per-route target −0.320048; all-need-free −0.312782 (difference = world route) |
| K1b | Same, with no world dependence | tangent: −0.316819 = −0.316819; CP4 merged form: −0.301354 against −0.295913 |
| K2 | Quadratic read of two independent weighted terms | need-free 2.32; once-per-draw 2.32; naive L² 3.47508 |
| K3 | 3-d linear-Gaussian filter, 20 steps with injections: merged shift against base + tangent | max difference 5.6·10⁻¹⁷ |
| K4 | Mask M ~ Bernoulli(q = 0.25), weight M/q | mean unchanged; variance factor 3 = (1 − q)/q |
| K5 | 1 + χ² per draw at K1's laws; product over 20 draws | 1.578; 9.1·10³ |
| K6 | Score reduction at the least-squares λ* against λ*²E D² | 0.14999 = 0.14999 |

---

## 11. Sources

**Checked this session (record level).**
- Boruvka et al. 2018, JASA 113(523):1112–1121 (arXiv 1601.00237; PMC6241330).
- Stensrud et al. 2022, JASA 117(537):175–183 (arXiv 1901.09472).
- Avin, Shpitser and Pearl 2005, IJCAI (ijcai.org/proceedings/2005/100).
- Precup, Sutton and Singh 2000, ICML, pp. 759–766.
- Ionides 2008, JCGS 17(2):295–311.
- Gupta and Mehra 1974, IEEE TAC 19(6):774–783.
- Torre and Lieberman 2018, Emotion Review 10(2):116–124 (doi 10.1177/1754073917742706; abstract and secondary summaries only).

**Prior reading, not re-checked.** As listed in the header.

**Repository.**
- Round CQ's 00-brief.md; problem-core-operation.md; brief.md; problem-internal-state-v2.md; constraints.md; report.md (summary, Report 92, open questions).
- op-round-CP: CP1, CP4, CP5, critic-CCP1, critic-CCP2, critic-CCP3.
- op-round-CO: CO6 §4.

---

## Hand-back

- **The operation in one sentence:** what any signal literally says is carried as a first-order tangent of her living belief. The tangent is injected in difference form at each recall, with weight gate mass × a learned strength in [0, 1] × the production ratio of each draw taken once. It is propagated by the derivative of the evidential filter, read to first order by every living read, and never read by any gate, port, site or law.
- **Main results:**
  - Theorem E: need-freeness on every literal route, exactly, at every horizon, with one ratio per draw.
  - Prop. Q: once-per-draw weights make polynomial reads exact.
  - Prop. B: bounded per path without summable recall.
  - Prop. C: the ceiling is freed from need's range.
  - Prop. I′: total excursion effects identified by her known production law; the split through him model-based; the separable effect of her own reading identified only in a mask arm; λ predictive.
  - Prop. R′: A never moves; valence moves only while a need is open; A^γ falls in mean once interpretation is learned (in the score's metric).
  - Prop. H′: two feature rows at satiation.
- **Unity:** 0 rules, 0 kinds; the join stays at 2 write rules, 2 kinds of state, 8 exceptions folded and 13 apart (CP4's summable-recall condition removed).
