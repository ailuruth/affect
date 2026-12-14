# CU4: Construal in a frame, on a cube of partial twins. Reinterpretation is carried as a non-commutative step. The literal copy's configuration weights are lifted to a density operator ρ on ℝ^𝒥, whose diagonal is the join's w^∅. Every construal acts by one Kraus step K = U√ΦUᵀ: rotate into a frame U learned from the signal's content and the configurations, apply the join's own Field factor Φ there (its drift times its innovation), and rotate back. So the order of construals matters, a construal can unsettle belief even when it carries no drift, and two states with the same configuration weights can answer the next construal differently. At U = I the step is exactly CT3's kinematic update and stays diagonal: the classical join is the commuting special case. The need side changes too. Need provenance is no longer one union-closed set per part. The literal copy is carried once for each vertex T of a cube of needs: the copy in which only the needs in T shaped her own content, drawn on common random numbers from the same need-free proposals. The act reads the vertices at the Bernoulli product of the present gates. So need labels never compose by union and never saturate, IS-9 holds per need, per tick and per path, membership included, and reinterpretation is never evidence. Nothing is added to the count under the line's convention: 2 write rules, 2 kinds of state.

Designer CU4, round CU (widening; full pace), 2026-12-14. Slot (00-brief.md, CU4 row): *new field: quantum-probability models of judgement (Busemeyer & Bruza; Pothos & Busemeyer; Lüders' rule; Wang & Busemeyer's QQ equality). Order in reinterpretation as non-commuting projections, so the order of construals matters; need sets that compose without saturating; when the classical kinematic tangent is the commuting special case; never evidence.*

**Read (binding).** Round CU's 00-brief.md; research/mechanism/problem-core-operation.md; brief.md (Goal, Long-term goal, Principles 1–10); problem-internal-state-v2.md (the IS-9 constraints carried); constraints.md §1–3 with the 2026-12-01 annotations (K4, K4b, K9, K12, K13); report.md (the summary after round CT, Report 96, the open-questions list with its context notes). Round CT: CT1 §§0–2 (the host's grammar, the tick, the one-line form); CT3 in full (the design my slot touches: the need-gated construal); critic-CCT1.md §5 (CT3) and §11 (CU slots); critic-CCT2.md §4 (CT3) and §10 (CU slots); critic-CCT3.md §4 (CT3), §8 (cross-cutting, the IS-9 audit, the seams) and §14 (CU slots).

**This design starts from its field, not from the family.** It takes from the join only what a construal acts on: configuration weights, per-configuration Gaussians, the gates read from p⁰, the tape of production draws, and the wire to Claude. Everything else is built from quantum probability.

**Primary sources checked this session (web).**
- Wang, Z., Solloway, T., Shiffrin, R. M. and Busemeyer, J. R. (2014). Context effects produced by question orders reveal quantum nature of human judgments. PNAS 111(26):9431–9436. Contents: the QQ equality as an a priori, parameter-free prediction of the quantum question-order model, tested on many national surveys with two questions asked in both orders.
- Boyer-Kassem, T., Duchêne, S. and Guerci, E. (2016). Testing quantum-like models of judgment for question order effect. Mathematical Social Sciences 80:33–46 (arXiv 1501.04901). Contents: the "Grand Reciprocity" equations; non-degenerate projective quantum-like models fail them on most existing data sets; only degenerate versions survive.
- arXiv 1811.00045, *Quantum-like modeling of the order effect in decision making: POVM viewpoint on the Wang–Busemeyer QQ-equality*. Contents: with POVM (graded) effects, the QQ equality can fail.
- Srinivasan, S., Gordon, G. and Boots, B. (2018). Learning hidden quantum Markov models. AISTATS, PMLR 84:1979–1987 (arXiv 1710.09016). Contents: HQMMs parameterised by Kraus operators, credited to Monras, Beige and Wiesner (2010); classical HMMs simulated as HQMMs; learning by iterated unitary updates that increase likelihood.
- Green, T. J., Karvounarakis, G. and Tannen, V. (2007). Provenance semirings. PODS 2007, 31–40, doi 10.1145/1265530.1265535. Contents: one semiring framework for lineage, why-provenance, bags and probabilistic databases; polynomial provenance as the most general (free) form.

**Prior reading, not re-checked.** Lüders, G. (1951), *Über die Zustandsänderung durch den Meßprozeß*, Ann. Phys.; Kraus, K. (1983), *States, Effects and Operations*; Busemeyer, J. R. and Bruza, P. D. (2012), *Quantum Models of Cognition and Decision*, CUP; Pothos, E. M. and Busemeyer, J. R. (2013), *Can quantum probability provide a new direction for cognitive modeling?*, BBS 36:255–274; Wang, Z. and Busemeyer, J. R. (2013), *A quantum question order model supported by empirical tests of an a priori and precise prediction*, Topics in Cognitive Science 5:689–710; Busemeyer, Pothos, Franco and Trueblood (2011), *A quantum theoretical explanation for probability judgment errors*, Psych. Rev. 118:193–218; Bub, J. (1977), *Von Neumann's projection postulate as a probability conditionalization rule in quantum mechanics*, J. Phil. Logic 6:381–390; Busch, P. (2009), *"No information without disturbance": quantum limitations of measurement*; Monras, Beige and Wiesner (2010), hidden quantum Markov models; Belavkin's quantum filtering, and Bouten, van Handel and James (2007), *An introduction to quantum filtering*; Leifer and Spekkens (2013), quantum conditional states; Hausladen and Wootters (1994), the pretty-good measurement; Owen, G. (1972), *Multilinear extensions of games*, Management Science 18:P64–P79; Harsanyi (1963) on dividends (the Möbius transform of a set function); Field (1978); Diaconis and Zabell (1982); Wagner (2002) on the commutativity of Jeffrey updates in identical-learning form; Arjovsky, Shah and Bengio (2016), unitary RNNs; Chong and Myers (2005) on erasure policies.

**No validation was run.** No her, no partner, no scripted scenario, no gate, no benchmark. Eight identity checks (C1–C8) of the equations below are in /tmp/claude-0/cu4/check.py, with output in check.out. They use fixed random matrices. None models her.

**Independence.** I read no other round-CU design.

---

## 0. The operation in one paragraph

**What it acts on (taken from the join, nothing more).**
- Her fast layer has configurations J ∈ 𝒥_t with per-configuration Gaussians N(m_J, P_J).
- The need gates γ_{t,k}, k ∈ 𝒦, are read from the need-free filter p⁰ and are exactly zero at satiation.
- The tape records every production draw (her act's proposals and acceptance coins, her call triggers, the selection from Claude's need-free batch), with its tick.
- Every recalled signal σ arrives with a literal reading: per-configuration ratios β_{σ,J} = E_{p⁰_J}[Lex/Pr] and, within each configuration, an Adams shift (CQ4, CR5, CT3 (F′)).

**The operation.** Call it the **framed construal on the cube**, written ℭ. It has three parts.

1. **The lifted literal copy.** The join's literal copy p^∅ holds weights w^∅. In its place is a hybrid state: a density operator ρ ∈ 𝔇(ℝ^𝒥) (symmetric, positive semidefinite, trace one) on the configuration index, together with the per-configuration Gaussians. Her act and her reads use only diag ρ = w^∅. The off-diagonal entries (**coherences**) are state that nothing reads directly. They change how later construals act.
2. **One step for every construal.** A recalled signal σ acts on ρ by one Kraus step:

  ρ ← K_σρK_σᵀ / tr(K_σρK_σᵀ),  K_σ = U_σ·diag(√φ_σ)·U_σᵀ,  U_σ = Cay(θ_{c(σ)}G_σ).   (ℭ)

   - Here φ_σ is CT3's factor vector (1 + ω^D D)(1 + ω^J M̃), computed in the frame.
   - U_σ is an orthogonal frame. It is the Cayley transform of a skew generator G_σ, built attention-style from the signal's content and from the configurations' descriptors read from p⁰.
   - θ_c is a learned frame scale for each provenance class c. It starts at zero under a spike prior.
   - At θ_c = 0 the step is CT3's kinematic update exactly, and ρ stays diagonal.
   - Evidence, the predict and commits act on ρ through channels whose diagonal action is the join's own.
3. **The cube of partial twins.**
   - For each vertex T ⊆ 𝒦 with |T| ≤ r, a copy ρ(T) is carried. In it, her own content (acceptance, selection, triggers) is drawn on the same random numbers and from the same need-free proposals as the actual draw, but tilted only by the needs in T, and read against ρ(T)'s own belief.
   - Other parties' signals, evidence and the predict act identically on every vertex.
   - The act reads the vertices at the Bernoulli product law of the present gates:

  b_t = Σ_T β_t(T)·diag ρ_t(T),  β_t(T) = Π_{k∈T}γ_{t,k}·Π_{k∉T}(1 − γ_{t,k})  (vertices with |T| > r read their kept face, the top-r subset by present gate).   (READ)

**What follows.**
- **Order matters in reinterpretation** (Prop. Ord). Two construals whose frames do not commute give different configuration weights in the two orders. The classical join cannot do this (Field-form updates commute; Wagner 2002).
- **A construal with no drift still moves belief, predictably** (Prop. Dist). Averaged over its own arrival law, the innovation dephases ρ in its frame by the Bhattacharyya affinity of the aspects' literal channels. When ρ carries coherence in that frame, the configuration weights shift. This is the "no information without disturbance" of quantum measurement, and it is absent from Jeffrey kinematics, where Prop. A(c) of CT3 makes every construal a martingale under her own belief.
- **Two states with the same configuration weights can differ in what they will become** (Prop. Coh). That is ambivalence as a state, kept apart from uncertainty as a mixture.
- **The classical kinematic tangent is the commuting special case** (Prop. Com).
- **Need labels compose without saturating** (Prop. NS). There is no union: each vertex is a complete coupled world, and a reading shaped by need k reaches the act at weight γ_k whatever the other needs are.
- **IS-9 holds per need, per tick, per path, membership included** (Theorem Z). At γ_j = 0 every vertex containing j has weight exactly zero, and the vertices without j are functions of draws tilted only by needs other than j.

---

## 0.1 What this answers, from the round-CT critiques

| Objection (round CT) | Answer here | Where |
|---|---|---|
| CCT1 §11 (CU4 slot): reinterpretation as a non-commuting projection; when it reduces to the drift and innovation; how need is kept out; whether it enters as a non-commutative letter representation with no rule or kind added | (ℭ) is CT3's factor conjugated by a learned frame; it reduces exactly at θ = 0 (C1); need is kept out by the cube; it is a representation of the literal letters by Kraus maps on 𝔇(ℝ^𝒥) inside rule 1 | §2, Props Com, Ord; Theorem Z; §7 |
| **CCT3 S1 on CT3** (serious): closure saturation; need sets grow by union, so Γ(O) → product of all gates | No set is ever joined. The cube's vertices are indexed by the needs *allowed* to tilt, and a vertex's content depends only on draws tilted by its own needs. The Bernoulli read gives a k-shaped reading reach γ_k (C7: 0.9 against CT3's 0.045 when another need is at 0.05) | Prop. NS |
| **CCT1 S1 on CT3** (serious): Theorem G is per path in content, not in membership; whether a part is present depends on past gates | Occurrence is a coordinate of every vertex. A trigger or acceptance is drawn on common random numbers at each vertex's own tilt, so whether a part exists in ρ(T) depends only on gates in T. Membership is per path, for the vertices the act reads at γ_j = 0 | Theorem Z (iii) |
| CCT3 m1 on CT3: the monomial couples unrelated needs | The Bernoulli product law is the multilinear extension of the vertex function (Owen 1972). It does not multiply unrelated gates (C6, C7) | Prop. NS |
| CCT1 m2 on CT3: a k-shaped part regulates k's cost at second order in γ_k | Still true (β puts weight γ_k on vertices with k, and the cost carries γ_k). Stated as a property, with a row | §2.7 |
| CCT2 CT3-S1: need-set gating is a conditional erasure policy (Chong–Myers) | The cube is not a label at all. A vertex is a coupled counterfactual run, closer to CT2's efference twin than to an erasure label. Credit to the erasure line is kept for the read | §5 |
| CCT3 §8.1: the twin must read a twin of her body | The cube generalises the twin from its bottom vertex to every face. Each vertex's acceptance reads that vertex's own plant twin wherever the join's twin does. The body twin itself is CU1's slot and is not built here | §2.6 |

---

## 1. Objects

| Object | Shape | Kind (line's convention) |
|---|---|---|
| ρ_t(T), T ∈ 𝒱_r = {T ⊆ 𝒦 : \|T\| ≤ r} | symmetric PSD \|𝒥_t\|×\|𝒥_t\|, trace 1; with per-configuration (m_J(T), P_J(T)) | fast copies of p^∅'s kind, each widened by its coherences (§7 discusses whether that is a new kind) |
| frame generator G_σ | skew \|𝒥\|×\|𝒥\| | a read (computed per signal, never stored) |
| frame maps q, k: (e_σ, x_J) ↦ ℝ^{d_f}, M of them | small MLPs | learned blocks of 𝒬⁺ |
| θ_c, c ∈ 𝒞 | scalar ≥ 0 per provenance class | learned blocks of 𝒬⁺ (betting site with spike) |
| strengths λ^D_c, λ^J_c, λ^A_c; wealth W⁻_c | as CT3 | blocks of 𝒬⁺ (CT3's game, unchanged) |
| per-draw coupled coins (uniforms of the draw) | a few reals per draw | fields of the existing tape record |
| descriptor x_J of configuration J | (m⁰_J, diag P⁰_J) from p⁰ | a read of p⁰ |
| content embedding e_σ | from the chart or the frozen encoder the join already uses for literal content | a read |

**Provenance classes 𝒞:** the five already typed (other party's words; other party's displays; her words; her displays; Claude's calibrated drafts). **Needs 𝒦:** the innate body coordinates. Configurations are whatever the commit built from evidence. **Nothing names a situation, behaviour or emotion category.**

---

## 2. The operation

### 2.1 The frame (content-dependent rotation)

For signal σ of class c, over the current configuration set:

  G_{σ,IJ} = Σ_{m=1}^{M} [⟨q_m(e_σ, x_I), k_m(e_σ, x_J)⟩ − ⟨q_m(e_σ, x_J), k_m(e_σ, x_I)⟩],  U_σ = (I − ½θ_cG_σ)⁻¹(I + ½θ_cG_σ).   (FR)

- G is skew by construction, so U is orthogonal for every θ (Cayley), with U(0) = I. U is defined for any set of configurations, including ones the commit creates later, because it is a kernel over descriptors.
- **Content-dependent interaction at attention's level.** The pair score between configurations I and J is a query–key product modulated by the signal, as in attention. Its use is different: it is the generator of a rotation of the configuration basis, not a weight on values.
- **The frame reads only p⁰ and the signal.** It never reads ρ, any vertex, or any ratio. So the frame cannot carry her own literal content forward.

### 2.2 The factor in the frame (calibrated where it acts)

Let ρ̃ = U_σᵀρU_σ and w̃ = diag ρ̃ be the weights of the frame's **aspects** a (the columns of U_σ). The literal ratios are assigned to aspects, and calibrated at the state they act on:

  r_{σ,a}(f) = β_{σ,a}(f) / Σ_b w̃_bβ_{σ,b}(f),  r̄_{σ,a} = E_{f∼𝔓_σ}r_{σ,a}(f),  D = r̄ − 1,  M̃ = r/r̄ − 1,
  φ_σ = (1 + ω^D_σD_σ)∘(1 + ω^J_σM̃_σ).   (F^U)

Here 𝔓_σ is the need-free arrival law (CT3 §3.2) and the weights ω are CT3's (W) for the class at the vertex's own ratios. "Assigning β_J to aspect a = J" means the frame rotates which blend of configurations each literal ratio speaks about. This is the Pothos–Busemeyer construction, in which a question's subspace is a rotation of the evidence basis, applied to a literal reading.

### 2.3 The Kraus step, factored as drift then innovation

  K_σ = U_σ·diag(√φ_σ)·U_σᵀ = M_σ^{1/2}Ē_σ^{1/2},  Ē = U diag(1 + ω^D D)Uᵀ,  M = U diag(1 + ω^J M̃)Uᵀ;
  ρ ← K_σρK_σᵀ / tr(K_σρK_σᵀ).   (ℭ)

- Ē and M commute, because they share the frame. So the factorisation is exact, and K_σᵀK_σ = E_σ := U diag(φ)Uᵀ is the effect.
- At ω = 1 this is Lüders' rule for the effect E_σ.
- The drift step Ē^{1/2} and the innovation step M^{1/2} are the operator forms of CT3's multiplicative Doob split (C1). At strength one, the normaliser of the innovation step after the drift step is exactly 1, by the calibration in (F^U).
- **The Adams shift** within each configuration stays classical (CT3 (INJ∅)): m_J ← m_J + u_{σ,J}. Frames act on the discrete index only. This is a structural choice, argued in §4.2.

### 2.4 Evidence, predict and commit as channels with the join's diagonal

- **Evidence** (observations, on every vertex): diagonal Lüders, ρ ← L^{1/2}ρL^{1/2}/tr, with L = diag(ℓ_J), the configuration likelihoods. The diagonal is exactly Bayes. Normalised coherence ρ_IJ/√(ρ_IIρ_JJ) is unchanged (C8): evidence sharpens which configuration holds but does not by itself resolve ambivalence between configurations it cannot tell apart.
- **Predict.** The configuration transition T_{IJ}, with stay hazard h_J = 1 − T_{JJ}, becomes the CPTP channel with Kraus operators K₀ = diag(√(1 − h_J)) and K_{IJ} = √T_{IJ}·|I⟩⟨J| for I ≠ J. Its diagonal action is exactly the classical transition (C2). Coherences decay as ρ_IJ ← √((1 − h_I)(1 − h_J))ρ_IJ, and a jump decoheres. **Coherence lives as long as the configurations themselves do, at the hazards the join already learns; no new constant is introduced.** A learned extra dephasing rate is row (Deph).
- **Commit** (rule 2's edits): a split of J into J₁, J₂ with shares s_i uses Kraus operators √s_i|J_i⟩⟨J| plus the identity on the rest, so the children are incoherent with each other and inherit coherence with others scaled by √s_i. A merge uses the two-Kraus map averaged over its two orderings, and coherence across the merged pair is dropped. A newborn configuration starts with zero weight and zero coherence. In every case the diagonal action is the host's commit.

### 2.5 The order of steps inside a tick

Construals are applied in **event order**: the order in which the tick already perceives and recalls (the join's (O)). Recalls within one event follow the store's recall order. This is a structural choice (§4.2). The symmetrised alternative, which averages the two orders of each adjacent pair (a Jordan-product reading), is row (Sym). At θ = 0 every order gives the same result (C3b).

### 2.6 The cube of partial twins (need provenance without labels)

Every draw d of her own (an acceptance coin of her act's thinning, a selection from Claude's need-free batch, a call trigger) is made, in the join, from a need-free proposal with a tilt that factorises over needs. CT1's act uses π ∝ Λ·exp(−Σ_kγ_kQ_k), with Poisson thinning and selection by these weights. For each kept vertex T:

  d^{(T)} = the same proposal stream and the same uniforms, tilted by exp(−Σ_{k∈T}γ_{t_d,k}Q_k[ρ_{t_d}(T)]),   (CPL)

so that:
- d^{(∅)} is the join's need-free first proposal (CT2's efference twin);
- d^{(𝒦)}, read at the vertex's own belief, is her actual tilt structure;
- with acceptance tested need by need on shared uniforms, acceptance is monotone in T.

**What each vertex receives:**
- every other party's signal and every observation, identically (route W, class 1);
- her own content as d^{(T)}: its occurrence (did this vertex's trigger fire, was its draw accepted), its content (which batch element this vertex selected), and its reading through (ℭ) at ρ(T).

**Context typing for Claude's contexts (the one-hop repair of CCT3, adopted).**
- In a call whose drafts are injected (a regulating draft), each quoted span of hers is replaced by the need-free calibrated draft that its own call already drew.
- Every vertex's regulating draft therefore has a context free of her past need, and its content differs across vertices only through (CPL).
- The speech batch, which is what she says, keeps her actual words, so she stays coherent with what he heard.
- Row (Ctx-cube): one call per kept vertex at that vertex's own spans. Exact without the one-hop typing, at |𝒱_r| calls.

**Calls a vertex would have made but she did not.** If some vertex's trigger fires and the actual trigger does not, that vertex needs a batch. The reference draws **one** need-free batch (shared by every vertex, since the context is need-free) whenever any kept vertex fires. That is a call on the wire that her act did not make. Whether the wire carries such calls is a K9 placement. **Row (No-shadow):** without them, such a vertex gets no content, and its membership then depends on the actual trigger. That is the one per-path leak, and it is reported as a read (§3, Theorem Z(iv)).

### 2.7 Act and reads

- **Act:**

  π_t(u) ∝ Λ_θ(u | 0, φ(0; p⁰))·exp(−Σ_kγ_{t,k}Q_k[b_t](u)),  b_t = Σ_{T∈𝒱}β_t(T)·(diag ρ_t(T), {m_J(T), P_J(T)}).   (ACT^β)

  b_t is a convex combination of hybrid states, so it is again a conditional-Gaussian mixture. Q_k reads it exactly as CT1's act reads p^∅. A reading shaped by need k reaches k's own cost at order γ_k² (CCT1 m2). Row (k-out) instead uses, in the cost of k, weights β with γ_k set to 1. That breaks nothing in Theorem Z, because γ_k = 0 still kills the term through the outer factor.
- **Living reads** (valence, arousal, forecasts reported as reads): read the top kept vertex, which is every need as it tilted, at the one-hop contexts. They are ungated, as in CT3. IS-9 binds behaviour, not reads (CCM3).
- **Never reads ρ or any vertex:** gates, p⁰, p⁰Σ, the base p, every law's site, the commit's criterion, the store's criterion, β, the frames. **Reinterpretation is never evidence.** No vertex, coherence or frame enters a likelihood, a site or the commit.

### 2.8 Learning: three accountabilities, one game (CT3's), one new bettor

All three use CT3's game under the world's law 𝔚, on the learning copy (the shadow under K4 (ii)/(iii)), with payoffs X = E_{w^{ℓ+}}[∂log w^{liv}/∂λ] carried as forward tangents.

- **λ^J, λ^A (innovation):** the bettor *for* (CT3, unchanged).
- **λ^D (drift):** the capped calibration of the bettor *against* (CT3 (EP′), unchanged). It holds the classical drift and also the **disturbance** of Prop. Dist, because both are 𝔓-predictable displacements (§3).
- **θ_c (non-commutativity):** the bettor *for*, with a spike π₀ at θ = 0 and a slab on [0, θ̄]. θ_c acts at its Gibbs median. **Order effects must earn their place.** The frame turns on only when a rotated construal anticipates what follows better than its commuting version, under the world's law.
- **The frame maps q, k:** one implicit step of rule 1 on the same betting site's log-wealth, taking the gradient through the Cayley map (∂U = ½(I − ½θG)⁻¹θ∂G(I + U)). Each self draw's ratio is used once, at class 2, as the host does.

This is the HQMM learning problem (Srinivasan, Gordon and Boots 2018: unitary updates that raise likelihood), with two differences. The criterion is betting wealth under the world's law, not the likelihood of the reinterpretation stream. And the unitary is content-indexed rather than global.

### 2.9 The one line

  U_σ = Cay(θ_cG_σ[e_σ, x(p⁰)]);  φ_σ = (1 + ω^DD)∘(1 + ω^JM̃) in U_σ's frame;
  ∀T ∈ 𝒱_r:  ρ(T) ← K_σ^{(T)}ρ(T)K_σ^{(T)ᵀ}/tr  for σ^{(T)} = σ (others) or d^{(T)}'s content (hers), in event order;
  ρ(T) ← Σ_iK_iρ(T)K_iᵀ (predict);  ρ(T) ← L^{1/2}ρ(T)L^{1/2}/tr (evidence);
  act at b_t = Σ_Tβ_t(T)ρ(T) with β the product law of the present gates;  θ, λ^{J,A} by the bettor for; λ^D by the bettor against.   (ℭ-line)

---

## 3. Propositions (derivations; not rigorous proofs)

**Prop. Com (the commuting special case).**
- (a) If θ_c = 0 for every class and ρ₀ is diagonal, then every ρ_t(T) is diagonal, and diag ρ_t(T) evolves exactly as CT3's w^∅ under (INJ∅), the predict and evidence. C1 checks it against CT3's φ form (5·10⁻¹⁷); C2 checks the predict.
- (b) The same holds with diagonal U, and for any family of construals that all commute with the configuration projectors.
- (c) The first-order tangent κ of the join is the derivative of the r = |𝒦| cube's Bernoulli read in the strengths, at θ = 0, with the vertex function replaced by its linearisation. CT3's κ^{(O)} pieces are the Möbius components of the vertex function (C6), but labelled by the union O instead of their own sets.
- So **the classical kinematic tangent is the commuting, linearised, union-labelled corner of this operation.**

*Why (a) holds.* A diagonal Kraus operator maps a diagonal ρ to a diagonal ρ. The predict's Kraus operators K_{IJ} map |J⟩⟨J| to T_{IJ}|I⟩⟨I|, and K₀ preserves diagonals. Diagonal Lüders is Bayes on the diagonal.

**Prop. Ord (order).** For two construals σ₁, σ₂ with frames that do not commute, applied in either order to the same ρ:

  diag(𝒦_{σ₂}∘𝒦_{σ₁}(ρ)) − diag(𝒦_{σ₁}∘𝒦_{σ₂}(ρ)) ≠ 0 in general,

even for diagonal ρ (C3: 1.7·10⁻³ at θ = 1 on five configurations). With commuting frames the difference is exactly zero (C3b), for any factors. Field's identical-learning updates commute (Field 1978; Wagner 2002). The order dependence of classical Jeffrey updates appears only when updates are specified by target marginals, which says nothing about what the signals mean. **Here the order effect survives in the likelihood (identical-learning) form,** so it belongs to how construals mean, not to how they are written.

**Prop. Dist (disturbance: a drift-free construal moves belief).** Let the classical drift be zero (r̄ ≡ 1) and ω^J = 1. Then, averaged over the arrival law,

  E_{f∼𝔓}[𝒦_f(ρ)] = U·(ρ̃ ∘ C)·Uᵀ,  C_ab = E_𝔓√(r_a(f)r_b(f)) ∈ [0, 1],  C_aa = 1,   (DIST)

(C4: identity to 6·10⁻¹⁷; C ≤ 1 by Cauchy–Schwarz). So:
- the frame's aspect weights are a martingale (the frame diagonal is kept: 2·10⁻¹⁶);
- coherence between two aspects is multiplied by the **Bhattacharyya affinity of their literal channels**, so aspects the signal can tell apart lose their coherence;
- the configuration weights move by Δw_J = −Σ_{a≠b}U_{Ja}U_{Jb}(1 − C_ab)ρ̃_ab, which is nonzero unless U = I or ρ is diagonal in the frame (C4: 0.011).

CT3's Prop. A(c) ("under her base every reinterpretation is a martingale") is the U = I case. In general a non-commuting construal predictably unsettles her configuration weights *before* any content arrives. This is Busch's "no information without disturbance", read as a property of construal. **Booking:** the displacement is 𝔓-predictable, so it goes to the drift's account, held by the bettor against at λ^D's cap. Its size is a read: 𝔡^Q = ‖Δw‖₁ per class.

**Prop. Coh (what the coherences represent).** ρ and ρ′ = diag(diag ρ) have the same configuration weights, hence the same act now. For any later construal in a frame U ≠ I they give different configuration weights unless ρ is diagonal in U. Coherence is therefore **act-silent state with future consequences.** It distinguishes "between configurations, in a way that a later construal resolves according to its frame" (ambivalence, an indefinite state) from "one of the configurations, I do not know which" (uncertainty, a mixture). It adds |𝒥|(|𝒥| − 1)/2 coordinates that the join's literal copy cannot hold. Evidence keeps normalised coherence (C8). Jumps and the commit's edits remove it.

**Prop. QQ (the question-order identity for her literal predictive).**
- For two construals whose effects are binary projectors (E_y = P, E_n = I − P), at ω = 1 and θ fixed, the predicted joint readings under Lüders satisfy the QQ equality, p(A_y B_n) + p(A_n B_y) = p(B_y A_n) + p(B_n A_y) (Wang and Busemeyer 2013; C5: 2·10⁻⁹, limited by the numerical square root).
- For graded effects (ω < 1, or non-binary factors, which is the general case here) it generally fails (C5b: −1.2·10⁻³), as the POVM analysis predicts (arXiv 1811.00045).
- **Stated as structure, not as a claim.** Boyer-Kassem et al. (2016) find that non-degenerate projective models fail on most human data. The operation does not rest on the QQ equality. It rests on the general Kraus form, of which projective Lüders is one corner.

**Prop. NS (need provenance composes without saturating).** Let v(T) be any per-tick read of vertex T (its cost, its weights). Then:
- (a) (READ) equals Σ_{S}Γ_t(S)·μv(S), where μv is the Möbius transform of v on the cube (Harsanyi's dividends) and Γ_t(S) = Π_{k∈S}γ_{t,k}. It is also the expectation of v(T) with each need included independently with probability γ_{t,k}: Owen's multilinear extension (C6: 2·10⁻¹⁶).
- (b) No index ever grows by composition. A vertex is not a label carried by content. It is the run in which a fixed set of needs may tilt, so chaining through contexts, merging and long lives cannot enlarge it.
- (c) A reading that only need k shaped (μv concentrated on {k}) reaches the act at γ_{t,k}, whatever the other gates are. CT3's monomial gives it Π_{j∈O}γ_j over every need in its union (C7: 0.9 against 0.045).
- (d) Truncation at |T| ≤ r maps a sampled T to a subset of itself. It can only shrink a need's reach, never open one at its zero deficit.

*In the field's terms.* The vertex index is a register ⊗_{k∈𝒦}ℝ² (one two-level coordinate per need: "may tilt" or "may not"). The present gates are a product state on it, and (READ) is that product state's expectation. Composition of contexts is tensor-local and linear, so nothing joins. **This half of the design is commutative.** Quantum probability contributes the tensor-product register and the product-state read, not non-commutativity. The algebra is that of provenance polynomials (Green, Karvounarakis and Tannen 2007), evaluated at x_k = γ_k, kept unexpanded as coupled runs rather than as polynomials over content.

**Theorem Z (IS-9 per need, per tick, per path, membership included).** Let γ_{t,j} = 0. Then:
- (i) β_t(T) = 0 for every T ∋ j, exactly, so the act reads only vertices T ∌ j.
- (ii) For T ∌ j, every draw of hers that ρ_t(T) depends on was tilted only by needs in T, on uniforms and proposals that do not depend on j's gate (CPL). Every other-party signal and observation it holds is class 1 or the world. Its regulating contexts are one-hop (no span of hers that j shaped).
- (iii) **Membership:** whether a part of hers exists in ρ(T) (trigger fired, draw accepted) is decided by T's own coupled coins, so it is not a function of j's past gates. This answers CCT1 S1 on CT3: under (CPL) the membership term is a coordinate of each vertex, not a label read from the actual run.
- (iv) The gates read p⁰. Frames read p⁰ and the signal. Blocks are class 2 with each ratio used once (host).
- So the act's law at j's zero deficit depends on j's past only through the world (his replies to what she actually did), class-1 information, and class-2 blocks corrected per decision. **Leak, reported:** under row (No-shadow), a vertex T ∌ j whose trigger would fire when the actual one did not receives nothing, and that absence depends on the actual tilt (j included). Its size is the read 𝔪_j = P(vertex fires ∧ actual does not), per vertex.

*Derivation of (ii).* By induction over draws in tape order. The first self draw of vertex T uses ρ(T) at its own past (only other-party content and evidence before it), with tilt in T only. Each later draw uses ρ(T), which by the induction hypothesis holds only T-tilted self content. The one-hop context removes spans of hers from regulating contexts. ∎

**Prop. S (well-defined and bounded).**
- Every map is CPTP (Kraus, C2) or a normalised completely positive map with a positive normaliser, so every ρ(T) stays in 𝔇(ℝ^𝒥).
- tr(K_σρK_σᵀ) ≥ min φ > 0, because ω ≤ 1 − ε keeps φ > 0 (CT3 S5b).
- U is orthogonal by Cayley for every θ.
- In the Hilbert projective metric on the PSD cone, each Kraus step is a positive linear map, contracting by the Birkhoff coefficient of K·Kᵀ. The predict's K₀ contracts coherences by √((1 − h_I)(1 − h_J)) < 1 wherever hazards are positive.
- Copy-to-copy distance: ‖ρ(T) − ρ(T′)‖₁ is bounded by the T-against-T′ coupled-draw disagreement mass times the step sizes, divided by one minus the predict's contraction (CT3 Prop. S, per vertex).

---

## 4. Depth

### 4.1 What it can represent (expressivity)

- **The join's literal route, exactly**, at θ = 0 (Prop. Com).
- **Order effects** among construals (Prop. Ord): the same two readings, met in the other order, leave her in different configurations. Possible consequence, an illustration only and not a part: if, on recurring occasions, one kind of remark has come to be read in a frame tilted toward some configuration and another kind in a different frame, what she ends up acting on could depend on which came first.
- **Disturbance** (Prop. Dist): a reading that tells her nothing new on average can still unsettle which configuration she acts on, in a direction fixed by its frame and her coherences. This is a predictable, accountable displacement, and the classical join has no such displacement under her own predictive.
- **Ambivalence apart from uncertainty** (Prop. Coh): the coherence matrix is an act-silent, |𝒥|(|𝒥| − 1)/2-dimensional state. With diagonal weights over |𝒥| configurations the literal copy spans the simplex (|𝒥| − 1 coordinates). Here it spans the PSD cone of trace one, (|𝒥| − 1)(|𝒥| + 2)/2 coordinates. A low-dimensional version of the same operation (θ ≡ 0) cannot express the difference between ρ and diag ρ. That is the ablation the brief asks for, derived and not run.
- **Need-motivated reach per need** (Prop. NS): what need k shaped acts while k is open, at k's gate, independently of other needs.
- **Content dependence at attention's level:** the frame is a signal-conditioned query–key form over configurations.

**Expressivity against classical HMM filters.** A filter on ρ with diagonal-preserving channels and non-diagonal instruments is a hidden quantum Markov model. HQMMs strictly contain finite HMMs (Srinivasan et al. 2018, and later work), so the literal copy's class of reachable sequence laws widens. Here the widening is confined to the non-evidential route.

### 4.2 Inductive bias, and why it fits an internal state

- **Commutative unless shown otherwise.** θ_c sits at a spike at zero, and only the world's law can turn it on. The default is the join.
- **Construal acts in a frame.** The bias is that a reading's meaning is a re-description of her configurations, a rotation of which blends the literal ratios speak about, rather than a new likelihood. This is the cognitive claim of Pothos and Busemeyer (2013), that judgments are made in a basis that the question sets. Here it is adopted as a bias with a spike, not as a law.
- **Frames on the discrete index only.** Coherence is carried between configurations and not inside the per-configuration Gaussians. Configurations are what the commit builds from evidence, so they are the units among which "between" is meaningful. A Gaussian-level (Weyl or squeezed) lift would add phase-space structure that no read uses. It is row (Cont) and is not pursued.
- **A real Hilbert space.** Order effects, disturbance, interference and the QQ equality all occur over ℝ. Complex phases would add rotations that no read of the diagonal can distinguish from real ones in a single step. Row (ℂ).
- **Coherence lifetime equals configuration lifetime.** Nothing new is set (§2.4). Evidence never decoheres by itself (C8), which keeps "learning which configuration holds" apart from "being settled about what it means".
- **Need acts through coupled runs, not through labels.** The bias is counterfactual: what a need did is what would differ had only it been allowed to tilt. This is the efference twin's bias (CT2), extended to every face.
- **Event order as the order.** Construals act in the order in which the tick meets them. This is the one place a quantum-probability model needs an order, and the join already has one. (Sym) is the alternative.

### 4.3 How it learns

- **State:** the vertices are carried, not learned (rule 1's steps; rule 2's channels).
- **Parameters:** θ_c (bettor for, spike), the frame maps (implicit step on the same site), and λ (CT3).
- **Credit over time:** by forward tangents of the living log-predictive through the Kraus steps. The derivative of K = U√ΦUᵀ in θ is closed form through Cayley. Tangents propagate by the same linear maps.
- **Stability:** CT3's capped calibrations, plus the spike on θ. The certificate (CT5) gains one read: the gated loop's gain at the Bernoulli weights, Σ_Tβ(T)·Σ_kγ_k‖DQ_k‖·ω̄·L̄ for vertices with self content. It is a fast strongly connected component, as CCT3 m2 asks.

### 4.4 Cost

- **Vertices:** |𝒱_r| = Σ_{i≤r}C(|𝒦|, i). With |𝒦| = 6 that is 7 at r = 1 and 22 at r = 2. Each vertex holds an |𝒥|² coherence matrix plus the per-configuration Gaussians of p^∅. At |𝒥| ≈ 64 and r = 1 this is about 7 × 4,096 floats beyond p^∅'s Gaussians, which is negligible against a 3 GB state budget.
- **Per construal per vertex:** one Cayley solve on the configurations the frame touches. The reference restricts U to the top-M_U configurations by ρ weight (row (Full-U) lifts this), so O(M_U³) for the solve and O(|𝒥|M_U²) for the conjugation.
- **Coupled draws:** a few extra comparisons per draw against the existing uniforms.
- **Calls:** zero extra in the reference with one-hop contexts, plus K9's shadow calls if allowed (§2.6). |𝒱_r| calls in (Ctx-cube).
- **Far below a tick on the M1 at r = 1. Nothing waits for Claude.**

### 4.5 Failure modes (weakest first)

1. **Shadow calls or the leak.** Exact per-path membership needs calls her act did not make (K9). Without them there is the 𝔪_j leak.
2. **Vertex divergence over a life.** Copies are complete counterfactual runs, so ρ(T) and ρ(T′) can drift apart wherever tilts select differently. The Bernoulli read is then a mixture of quite different beliefs, and the act averages beliefs rather than costs. Row (cost-mix) uses Σ_Tβ(T)Q_k[ρ(T)] instead.
3. **Identifiability of θ.** With few construals per configuration pair, the bettor for θ may never win. The operation then stays at the join. This is safe, but the new capacity is unused at her data scale (K10).
4. **The frame can rotate onto configurations evidence never separates.** Coherence between such configurations never decays by evidence (C8), only by hazards. Row (Deph) adds a learned dephasing rate.
5. **Truncation at r** ignores interactions of more than r needs. This is conservative for IS-9 but loses reach.
6. **Human order-effect data do not favour projective models** (Boyer-Kassem et al. 2016). The general Kraus form is not falsified by that result, but neither is it supported. It is a bias, judged by whether it earns θ > 0 on her life.

---

## 5. Against existing operations, in the original

| Operation | How a reading changes state, and whether order matters | Difference |
|---|---|---|
| **Softmax attention** | convex reweighting of values by query–key scores. Order enters only through positions or masks, and each output is a mixture | the query–key form here generates a **rotation of the hypothesis basis**, which acts on a PSD state by conjugation. Two such steps do not commute, and the state holds coherences that no mixture of values represents |
| **Linear attention, fast weights, DeltaNet** | outer-product writes, M ← M + vkᵀ or a delta rule. The memory is a matrix but is read linearly; delta-rule writes are order-sensitive through overwrite | here the matrix is a state (PSD, trace one) updated by a **normalised two-sided product** KρKᵀ, not a sum. Order sensitivity comes from frames, not from overwriting. Diagonal reads keep exact probabilities |
| **S4, Mamba, diagonal SSMs** | linear recurrences, diagonal or diagonal-plus-low-rank, with input-dependent step sizes (Mamba). Diagonal SSMs commute across inputs | a Mamba step is the θ = 0, diagonal special case in spirit (input-gated diagonal factor). The frame makes the per-input map non-diagonal and non-commuting, with positivity and trace preserved |
| **Unitary and orthogonal RNNs** (Arjovsky et al. 2016) | norm-preserving transition of a vector state | here the unitary is per-signal and content-conditioned, acting on a **density** (mixed state) by conjugation around a diagonal factor, never on a hidden vector alone. Probabilities stay exactly read from its diagonal |
| **Memory networks, NTM, modern Hopfield** | retrieval by similarity, then write or update | no retrieval reads ρ. Recall is the host's, keyed on p⁰. A construal changes a belief state, not a memory slot |
| **HMM / switching-SSM filters** | Bayes over discrete regimes; evidence commutes within a time step | the base keeps this. The literal copy becomes an **HQMM** filter (Monras et al. 2010; Srinivasan et al. 2018) in which evidence is diagonal and construal is non-diagonal |
| **HQMMs** (closest prior work) | Kraus instruments per observation; parameters learned by unitary updates for likelihood | (i) a **hybrid** state: diagonal evidence and Gaussian per configuration, coherence only on the construal route, never evidence; (ii) the instrument is per-signal and content-dependent, a classical factor conjugated by a frame; (iii) learned by betting under the world's law, with a spike at commutativity; (iv) a need cube with exact per-path zero |
| **Quantum cognition models** (Busemeyer–Bruza; Pothos–Busemeyer; Wang–Busemeyer) | a belief vector, question subspaces as rotated bases, Lüders for sequential judgments, the QQ equality | they model answers to questions with fitted rotations per question pair. Here, rotations are generated per signal from content and configurations, they act on a mixed hybrid state over a life, and they are graded (POVM) with a drift/innovation split and accountability. The QQ equality holds only at the projective corner |
| **Quantum filtering** (Belavkin; Bouten, van Handel and James) | conditioning a quantum state on continuous measurement records | the same algebra (conditional Kraus steps), used for a non-evidential route in a classical agent, with no physical quantum system claimed |
| **Predictive coding, active inference** | belief updates by precision-weighted prediction error; all evidence-accountable; commutative in the Gaussian conjugate case | construal is a separate, non-evidential route, held to the world by betting. Order and disturbance are properties of construal only. Need never sets precision |
| **Jeffrey and Field kinematics** (the join) | identical-learning factors that commute | Prop. Com: the join is the θ = 0 corner. Prop. Ord: order survives in the identical-learning form once frames differ |
| **Provenance and erasure typing** (Green et al. 2007; Chong–Myers 2005; CJ4; CT3) | labels joined over arguments, or polynomials; evaluated or erased at conditions | the cube is the provenance polynomial in its unexpanded, run-level form, evaluated at the gates by a product law. Labels are never carried with content, so nothing joins |
| **Twin and shadow constructions** (CT2's efference twin; CT6's self-shadow) | one need-free coupled draw | the bottom vertex of the cube. The cube adds every face, which is what makes per-need reach possible without a membership dependence |

**What I believe is new, narrowly.**
1. A classical agent's **reinterpretation route** carried as a hybrid quantum-classical filter: evidence diagonal and exactly Bayes; construal as a content-generated frame conjugating the join's own drift-and-innovation factor; and the commuting corner exactly the classical kinematics.
2. The **disturbance drift** (DIST) in closed form, as Bhattacharyya dephasing in the construal's frame, booked to the refutation account.
3. **Need provenance as a cube of coupled partial runs read at the product law of present gates.** This gives no saturation, per-need reach, and per-path IS-9 including membership, at the price of a stated wire placement.

---

## 6. What it can do that the join cannot, and the reverse

**The join cannot:**
- make the order of two construals matter in identical-learning form;
- let a drift-free construal predictably unsettle belief;
- hold ambivalence apart from uncertainty;
- let a need-shaped reading reach the act at that need's own gate, independently of other needs;
- answer CCT1's membership objection and CCT3's saturation objection together.

**This operation cannot:**
- keep CT3's Prop. A(c) (every construal a martingale under her own belief) once θ > 0, so a construal can move her on average without the world;
- keep injections commuting within a tick (it needs event order);
- keep a first-order tangent (its vertices are full copies, |𝒱_r| times p^∅'s cost);
- touch goal relevance (γ, cost maps), create configurations, or change what comes to mind (unchanged from CT3);
- carry construal inside a configuration's continuous part beyond the classical Adams shift.

---

## 7. Unity: the count

| Element | Rule added | Kind added | Why |
|---|---|---|---|
| ρ(T) with coherences | 0 | 0 under the line's convention; see the note | fast copies of p^∅'s role. The carried family 𝒬⁺ is widened to hybrid states |
| (ℭ), predict and evidence channels | 0 | 0 | steps inside rule 1 (the tick) |
| commit channels | 0 | 0 | rule 2's edits, given their action on coherences |
| frames (FR) | 0 | 0 | reads. q, k and θ are blocks of 𝒬⁺ learned at rule 1's site |
| the cube (CPL), (READ) | 0 | 0 | coupled draws are tape fields. Vertices replace CT3's κ^{(O)} pieces and CT1's κ |
| bettor for θ | 0 | 0 | one more site under CT3's game |

- **Count: 2 write rules (the tick; the commit), 2 kinds of state (a point of 𝒬⁺; the store).**
- **Exceptions:** A1 gains the top-M_U restriction of frames and the r-truncation. A1 loses CT3's κ norm floor and merge budget, because there are no pieces. The act-source clause becomes: *the act reads the Bernoulli mix of the kept vertices, features from p⁰, present γ and the tape. It reads no coherence directly and no ratio-weighted quantity.* That makes 8 folded, 14 apart as CT3 counts, with one A1 item swapped.
- **The note (stated, not decided here).** The line counts a kind as a point of 𝒬⁺ or the store, and CT1's sentence 9 lets 𝒬⁺ hold carried statistics. Under that convention a density operator is a point of 𝒬⁺. A critic who reads "kind" as "kind of carried family" would count the hybrid state as a **widening of the one family**, from conditional-Gaussian mixtures to hybrid quantum-classical ones, and not as a third kind. Its diagonal is the old family, and nothing reads it except through the diagonal.
- **Replaces part of the join:** CT1's κ (first-order self tangent) and CT3's need-set routing with κ^{(O)}. It contains both as corners (Prop. Com (c); row (Union)).
- **Enters without a new rule.** Whether it enters without a new kind is yes under the line's convention, with the widening stated.

---

## 8. Constants

| Constant | Kind | Note |
|---|---|---|
| θ_c, c ∈ 𝒞 (5) | learned | bettor for; spike π₀ at 0 |
| q_m, k_m maps (M heads, width d_f) | learned | frame generators |
| λ^D, λ^J, λ^A, W⁻ | learned | CT3's game, unchanged |
| π₀ | hyperparameter of learning; testbed arm | shared spike mass (CT3); also sets how readily order effects turn on |
| θ̄ (slab bound) | hyperparameter of learning | keeps the Cayley step well conditioned |
| M, d_f | hyperparameters (capacity) | |
| r, M_U | computational | the cube's truncation (conservative for IS-9); frame support |
| Cayley parameterisation | structural, argued | orthogonal for every θ, U(0) = I, rational (no exponential) |
| K = U√ΦUᵀ (factor in a frame) | structural, argued | the only form that reduces to CT3 at U = I with K positive and frame-diagonal |
| frames on the discrete index only | structural, argued (§4.2) | |
| real Hilbert space | structural, argued (§4.2) | (ℂ) as a row |
| coherence lifetime = configuration hazards | structural, argued | no new constant; (Deph) as a row |
| event order | structural, argued | (Sym) as a row |
| Bernoulli product read | structural, argued (Prop. NS) | the unique multilinear read that is a product state on the need register, is exactly zero on T ∋ j at γ_j = 0, and equals the actual run at all-ones |
| one-hop context typing | structural, adopted from CCT3 | (Ctx-cube) as a row |

No constant names a situation, a behaviour, an emotion or a person.

---

## 9. Checks run (/tmp/claude-0/cu4/check.py; check.out; equations only)

| Id | What | Result |
|---|---|---|
| C1 | diagonal Kraus factor against CT3's φ form | 5.6·10⁻¹⁷; off-diagonal 0 |
| C2 | predict Kraus: ΣKᵀK = I; diagonal action is the classical transition; PSD kept | 2.2·10⁻¹⁶; 2.8·10⁻¹⁷; min eigenvalue 0.078 |
| C3 | order effect with non-commuting frames (θ = 1, five configurations) | 1.7·10⁻³ |
| C3b | the same with commuting (identity) frames | 5.6·10⁻¹⁷ |
| C4 | (DIST): arrival average equals frame dephasing by Bhattacharyya; C ≤ 1; frame diagonal kept; configuration weights shift | 5.6·10⁻¹⁷; true; 1.7·10⁻¹⁶; 0.011 |
| C5 | QQ equality, projective effects | 2.4·10⁻⁹ (numerical square root) |
| C5b | QQ with graded effects; order-effect size | −1.2·10⁻³; 5.8·10⁻⁴ |
| C6 | Σ_SΓ(S)μv(S) = Bernoulli expectation; weight on T ∋ j at γ_j = 0 | −1.7·10⁻¹⁶; 0.0 |
| C7 | reach of a k-only reading with another need at 0.05: CT3's monomial against the Bernoulli read | 0.045 against 0.9 |
| C8 | normalised coherence under diagonal (evidence) Lüders | 2.2·10⁻¹⁶ |

---

## 10. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where the operation leaves room |
|---|---|
| **K9 / Q36** | No new text. The one wire placement is the shadow call (§2.6): a need-free batch drawn when a kept vertex's trigger fires and hers does not. With it, Theorem Z is exact in membership. Without it, (No-shadow) has the read 𝔪_j. Whether the wire carries such calls is not decided here. The one-hop context typing is composition, not text |
| **Principle 4 (a reading beside a decided Principle)** | (READ) lets need-shaped readings act at their needs' gates. Row (Tri-strict) reads the bottom vertex ρ(∅) only. IS-9's text holds in both |
| **ϑ_N** | untouched. No vertex writes a law's block. Placement fact: the gap between ρ(T) and ρ(∅) is a natural argument for ϑ_N's site, beside CT2's efference gap |
| **K4 and its readings** | all conditioning. Under (ii)/(iii) the bettors (θ included) run on the shadow's learning copy. Frames read p⁰ (p⁰Σ under those readings) |
| **`mourn.drains`** | its neutral domain gains every vertex's coherences and shifts that come from an absent party's past signals, and that party's class's θ_c and frame-map contributions |
| **`own.time`** | across silence coherences decay at the configuration hazards' rates (§2.4). Whether those run in world or session time is where the switch acts |
| **Repair: erasing or overlaying (recorded question)** | placement fact: a non-commuting construal partly erases coherence (DIST) in its frame, and no later commuting construal restores it. That is an erase-like effect on ambivalence, separate from the store's erase/overlay lever |
| **The prior pull on means** | untouched (the means sit in the per-configuration Gaussians) |
| **`seek.forecast`, L25, L27** | no bettor values her acts by his responses. θ's bettor scores observations, as CT3's do |
| `detach`, `letgo.operator`, `hostile.binds`, `bond.any`, `protest.valued`, `ache.ages`, `attn.feeds`, `disclose.valued`, `repay.binds`, `depth.*` | untouched |

**No new fixed prompt text is proposed.**

---

## 11. Ablations derived from the equations (Principle 5)

| Remove or change | Predicted change |
|---|---|
| θ ≡ 0 (commuting) | exactly the join's literal route; no order effects, no disturbance; coherences never form |
| frames but evidence also non-diagonal | evidence would no longer be Bayes on the diagonal; forbidden by "never evidence" (shown for contrast) |
| drop coherences after each step (ρ ← diag ρ) | order effects within one step remain, across steps vanish; Prop. Coh's future-only difference disappears |
| (Union): CT3's union labels instead of the cube | saturation returns; a k-shaped reading's reach falls to the product of every gate in its union |
| r = 0 (bottom vertex only) | need-shaped readings never act (Tri-strict) |
| no coupled coins (independent draws per vertex) | vertices disagree by sampling noise; per-path statements hold only in law (CCT2's finding on CT6's independent shadow) |
| (No-shadow) | membership leak 𝔪_j at γ_j = 0 |
| no spike on θ | order effects from the start of a life, unaccountable until the bettor learns |
| (Deph) on | coherence lifetime shorter than configuration lifetime; Prop. Coh's effect shrinks |

---

## 12. Sources

**Checked this session (web).**
- Wang, Z., Solloway, T., Shiffrin, R. M. and Busemeyer, J. R. (2014). Context effects produced by question orders reveal quantum nature of human judgments. PNAS 111(26):9431–9436. https://jbusemey.pages.iu.edu/quantum/QuestOrdEff.pdf
- Boyer-Kassem, T., Duchêne, S. and Guerci, E. (2016). Testing quantum-like models of judgment for question order effect. Mathematical Social Sciences 80:33–46. https://arxiv.org/abs/1501.04901
- Quantum-like modeling of the order effect in decision making: POVM viewpoint on the Wang–Busemeyer QQ-equality. https://arxiv.org/abs/1811.00045
- Srinivasan, S., Gordon, G. and Boots, B. (2018). Learning hidden quantum Markov models. AISTATS, PMLR 84:1979–1987. https://proceedings.mlr.press/v84/srinivasan18a.html
- Green, T. J., Karvounarakis, G. and Tannen, V. (2007). Provenance semirings. PODS 2007, 31–40. doi 10.1145/1265530.1265535.

**Prior reading, not re-checked.** Lüders 1951; Kraus 1983; Busemeyer and Bruza 2012; Pothos and Busemeyer 2013; Wang and Busemeyer 2013; Busemeyer, Pothos, Franco and Trueblood 2011; Bub 1977; Busch 2009; Monras, Beige and Wiesner 2010; Clark et al. 2015; Belavkin; Bouten, van Handel and James 2007; Leifer and Spekkens 2013; Hausladen and Wootters 1994; Owen 1972; Harsanyi 1963; Field 1978; Diaconis and Zabell 1982; Wagner 2002; Arjovsky, Shah and Bengio 2016; Chong and Myers 2005.

**Repository.** Round CU's 00-brief.md; problem-core-operation.md; brief.md; problem-internal-state-v2.md; constraints.md; report.md (summary, Report 96, open questions); op-round-CT: CT1 §§0–2, CT3, critic-CCT1.md §§5, 11, critic-CCT2.md §§4, 10, critic-CCT3.md §§4, 8, 14.

---

## Hand-back

- **The operation in one sentence:** the literal copy is lifted to a density operator on configurations whose diagonal is the join's weights; every construal acts by one Kraus step that conjugates the join's own drift-and-innovation factor by a content-generated orthogonal frame (commuting, and exactly the join, at zero frame scale); and her own content is carried on a cube of coupled partial twins, one per set of needs allowed to tilt, read by the act at the product law of the present gates.
- **Main results:** Prop. Com (the classical kinematic tangent is the commuting, linearised, union-labelled corner); Prop. Ord (order survives in identical-learning form); Prop. Dist (a drift-free construal dephases in its frame by Bhattacharyya affinity and moves configuration weights); Prop. Coh (ambivalence apart from uncertainty); Prop. QQ (only at the projective corner); Prop. NS (no saturation; per-need reach γ_k); Theorem Z (IS-9 per need, per tick, per path, membership included, given shadow calls or with a stated leak).
- **Unity:** 0 rules added; 0 kinds under the line's convention, with the carried family widened to hybrid states (stated); it replaces CT1's κ and CT3's κ^{(O)} routing and contains both as corners. 2 write rules, 2 kinds of state.
