# CH6: The other's node with a split command. His kernels as one typed subgraph of her model, her command copied into two forward wires (hers, and the one his kernels read), three "off" estimands with their no-effect properties under her mixture beliefs, the node's edge identified from her own act's noise through the Markov exclusion, and the options for reading his words under K9/Q36 and each reading of K4

Designer CH6, round CH (deepening), 2026-12-14. Slot (00-brief.md, CH6 row): *the other's node and the "off" estimand. Three estimands for `seek.forecast`'s "off" form (marginal randomised interventional, given the situation, separable/edge), each with its no-effect property under her mixture beliefs (Miles 2203.00245; Stensrud et al. 2022), all left open; how his responses' effect on her body is identified when her act's noise cannot serve; the options for reading his words (frozen encoder trained without affect labels; fork of the approved call) with what each loses, under K9/Q36 and each reading of K4.*

**Binding sources read.** Round CH's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §1–3 (K4, K4b, K9, L25, L27); report.md (summary, open-questions list with the round-CE to CG notes on `seek.forecast`, K4 and K9/Q36, Report 83); CG6 in full; CG1 §1, §3.6–3.7, §4.3, §12; CG5 §1–§2, §4.6, §5–§6, §10; critic-CCG1.md (§3 Y1–Y5, §4, §8, §9, §10), critic-CCG2.md (§1, §2, §6, §7, §13), critic-CCG3.md (§1, §2, §6, §7, §8). Repository notes used: research/forssell-ljung-1999-closed-loop-identification.md; research/farquhar-2022-path-specific-objectives.md.

**Primary sources, read in the original this round.**
- **Miles, C. H.,** *On the causal interpretation of randomized interventional indirect effects*, arXiv 2203.00245 v4 (29 Sep 2023). Read: the HTML text through §6 (definitions of NDE^R, NIE^R, TE^R; Definitions 1–2, the sharp and sharper mediational nulls; Definition 5, the monotonicity criterion; Theorem 1 with its DAG; Theorem 2, the overlap condition; Theorems 3–5 and Corollaries 1–2, the no-mean-interaction conditions; §6, alternative readings). **Not read:** the supplement (the constructive counterexample in full, §S3.1–S3.2 on the separable-effects model), so I cite those sections only by what the main text says of them.
- **Stensrud, Young, Didelez, Robins and Hernán,** *Separable effects for causal inference in the presence of competing events*, JASA 117(537):175–183, 2022 (arXiv 1901.09472). Read: the abstract and record only (the decomposition of treatment into two components acting through distinct paths; no cross-world contrasts).
- **Stensrud, Hernán, Tchetgen Tchetgen, Robins, Didelez and Young,** *A generalized theory of separable effects in competing event settings*, Lifetime Data Analysis 27(4):588–631, 2021 (PMC8536652). Read: the generalized decomposition assumption (A ≡ A_Y ≡ A_D observed; separable assignment possible in a future four-arm trial G), the separable effects (their Eqs. 4–5), exchangeability, consistency, positivity, the dismissible component conditions (Eqs. 14–17; paraphrased, they are images in the PMC text), and full and partial isolation (Eqs. 6–7).
- *From prior reading or from the round-CF/CG critics, not re-checked by me:* VanderWeele, Vansteelandt and Robins, Epidemiology 25:300–306, 2014; Didelez, Dawid and Geneletti, UAI 2006; Robins and Richardson 2010 (*Alternative graphical causal models and the identification of direct effects*); Avin, Shpitser and Pearl, IJCAI 2005; VanderWeele and Tchetgen Tchetgen, JRSS-B 79, 2017 (randomised interventional analogues with time-varying exposures and mediators); Ortega et al., arXiv 2110.10819, 2021; Ljung, *System identification*, 2nd ed. 1999, ch. 13; Söderström and Stoica 1989; Ho and Kalman 1966; Stock and Watson, Economic Journal 128, 2018 (dynamic causal effects from external instruments); Plagborg-Møller and Wolf, Econometrica 89, 2021; Chiappa, AAAI 2019 (path-specific counterfactual fairness); Devaine, Hollard and Daunizeau 2014; Friston and Frith 2015; Albarracin et al. 2026 (record); Radford, Józefowicz and Sutskever 2017.

**No validation was run.** No simulation, scripted partner, gate or benchmark. Two equation checks in /tmp/claude-0/ch6/ (§15): closed-form Gaussian moments of the three estimands on three tiny mixtures, and exact population moments (discrete Lyapunov) and exact impulse responses of one small linear system.

**Independence.** I read no other round-CH design.

---

## 0. The operation in one paragraph

The operation is the joined host: CG1's two-input laws as the box B_θ in CG6's diagram D₂ (her; her read of him, M; her read of his read of her, N), CG5's tied section as its Gaussian layer. This design writes **one part of it exactly: the other.** His kernels (M's laws and rows, N's update, and the emission of his signals) form one **typed subgraph 𝔐** of her model. Every wire that enters 𝔐 from her side is listed. Among them, the only wires that carry **her command** are the forward ports of R1′: M's O port and N's input ℓ̃(u). This design **copies the command wire in two**: u^{◁her} feeds her own kernels and u^{◁him} feeds 𝔐. In her life the two copies are always equal; in her forecasts they may differ. His displayed signals r = (r^F, r^T) (face, voice and timing in her actuator lift; his words in a frozen encoder's lift) are the **node**: the one place where 𝔐 reaches her own kernels, with lived coefficients G = (G^F, G^T) from a zero-mean prior. On this one object the act's "off" form has **three candidate estimands**:
- 𝒥^m, the marginal randomised interventional analogue: r's path drawn whole from its habit law;
- 𝒥^c, the same given the situation: r drawn from its habit law within each component of her belief;
- 𝒥^s, the separable (edge) effect: u^{◁him} set to a habit draw, u^{◁her} = u, and the whole model run jointly in one world.

Their no-effect properties under her mixture beliefs are derived (Prop. S). Only 𝒥^s is equal to the total effect for every command whenever, in every situation her model holds possible, either her command does not move him or his signals do not move her. 𝒥^c needs the situation that decides to be fixed before her act. 𝒥^m needs neither heterogeneity nor that. None of the three is chosen. **The node's edge G** is identified in two ways (Prop. I):
- by back-door adjustment on her filtered state, as in CG6;
- by her own act's residual, through the **Markov exclusion**: her command reaches her next state only through her present state, her command and his signals. This is the joint input–output method of closed-loop identification, with her act's noise as the external reference. It works exactly where he reacts to her, which is exactly where 𝒥^s differs from the total effect.

Where both apply, their disagreement is a lived test of the back-door's assumption.

**The one-line form.** Her command is drawn from

  p*(u) ∝ π^{(ϑ)}_{hab}(u | Π_t)·exp(−𝒥^σ_t(u)),  σ ∈ {TE, m, c, s},
  𝒥^{s}_t(u) = E_{ũ ~ π_hab(·|Π_t)} E[ c(b) | do(u^{◁her} = u, u^{◁him} = ũ) ],   (S)

with the host's tick (predict, update, learn, act) unchanged, and with G's write split as in (I) below.

---

## 0.1 Objection ledger (every serious objection against the parents CG6, CG1, CG5; the minors that touch this slot)

### Against CG6

| Critic, objection | Answer here | Where |
|---|---|---|
| **CCG2 S2 / CCG2 finding 1:** Prop. N2(b), "exactly the node's paths are removed", fails the sharp null (Miles); the edge cut was set aside | Withdrawn as stated. Three estimands written on one node, each with its no-effect property. The edge cut is made well defined by splitting her command at R1′'s forward wires, which turns it into Stensrud et al.'s separable effect. 𝒥^s satisfies the sharp null; 𝒥^m and 𝒥^c are shown to fail it, with a ranking reversal (C-2) | §2, Prop. S, §15 |
| **CCG1 S1:** T3's gain matrix leaves out level 2's update; its diagonal is the vacuous joint factor | Row 2 rewritten with the update, in one metric (N's Kalman norm), with a fixed-gain correction per epoch. The level-0 diagonal is not claimed; only boundedness and the per-head statements CH3 restates are claimed | §7.1 |
| **CCG2 S1:** R1′ is Ortega et al. 2021 | Cited, along with efference copy. What is claimed here is narrower: R1′ makes the two command copies **dismissible components** by typing, so the separable effect needs no decomposition assumption about the world | §1.3, §9 |
| **CCG3 S1:** the reading fork is label-free only because no label is asked for; its approval is the operator's | Restated. The fork's drafts carry Claude's unrequested appraisal, which enters M as evidence. The three options for reading his words are tabled side by side under K9/Q36 and each K4 reading, and none is decided. The fork is also kept off the node: Claude's reading is evidence on M only, so no "off" estimand depends on the interface chosen | §6 |
| **CCG3 S2:** one gate γ_M writes the whole shared θ; presented as a new place "beside K4" | Split by block: γ^{hab} (S-port maps) and γ^{law} (laws and rows), with Δ_M absorbing his deviation. Under lax K4 each is a **learned** hierarchical shrinkage strength, so there is no operator place; under strict K4 both are 0 by K4. "Beside K4" is removed | §7.2 |
| CCG1 m1 (T1(b) "creates no precision") | Restated: forward ports never sharpen **parameter** posteriors. A known command may sharpen a predicted state (bilinear laws), and that is causal prediction | §7.1 |
| CCG1 m2, m3 (c_H loose; EKF ISS) | c_H replaced by 2tanh(d_H/4) ≤ d_H/2. η's ISS stated with the bounded softmax Jacobian and the inflation | §7.1 |
| CCG1 m4 (identify G by the lag structure) | Made exact. Partialling the direct lags "with ε's own coefficients" does not identify G, because the lag-2 total is the sum of two unknown terms. What does identify it is the Markov exclusion with a finite-order realization of 𝔐 (Prop. I), checked in C-4 | §4 |
| CCG1 m5 (fork coupling at rest) | Required: the fork runs with every state-dependent processing modulation at its rest value | §6 |
| CCG3 m1 (carry G's width into the act) | G's posterior is split into an instrumented part and a back-door part. The back-door part's variance is inflated by a learned factor fitted to the two routes' disagreement (§4.4). The act takes G's posterior | §4.4 |
| CCG3 m2 (the co-effect reading degenerates) | Kept beside the switch as a **graded scope clause**, stated with what its grade is. It is not built | §3.3 |
| CCG3 m3 (E_A warm-up) | Stated in the interface table | §6 |
| CCG2 m1–m3 (encoder caveat; Albarracin; HGF/k-ToM form of (L2)) | Cited and stated | §6, §9 |

### Against CG1

| Critic, objection | Answer here | Where |
|---|---|---|
| **CCG3 S1:** the node exists only under one reading of K4, unsaid | The node is split by channel type (r^F, r^T). A table under readings (i), (ii) and (iii) says which coefficients live, which estimands can differ from TE, and what original K4's clause "his words enter credit only as recorded disturbances" already fixes | §5 |
| **CCG2 S2:** Prop. J(e) fails the sharp null | As CG6 S2 | Prop. S |
| **CCG1 S1:** (CW) over-certifies laws when the latent is poorly seen | The node's coefficients are written under the round's one ledger (CG3's stored missing information; CH2's slot), never under (CW). The instrumented part uses the instrument's own information, which is exact because the residual is independent of the history (CG4's one-step IOR) | §4.4 |
| **CCG1 S2 / CCG2 S1:** Theorem R's forgetting is vacuous for the run; its template is Boyen–Koller plus network contraction | Not used here. Nothing in this design rests on forgetting rates. Boundedness, which holds, is all that Prop. S and Prop. I need | §7.1 |
| CCG1 m4 (which rows take the habit draw) | Every estimand feeds its reference to **every consumer** of the node or of u^{◁him} | §2 |
| CCG2 m2 / CCG3 m2 (encoder is label-free only in form) | Structural requirement: the text encoder is trained self-supervised, with no affect, sentiment or inference labels. Its affect directions are perception, as prosody is | §6 |

### Against CG5

| Critic, objection | Answer here | Where |
|---|---|---|
| **CCG2 S3:** Prop. 6's "removes exactly those paths" fails across engagement tuples | The three estimands in CG5's linear layer, in closed form. 𝒥^s there is TE with the cross-drive B^× and η^× fed the habit draw | §2.4 |
| **CCG3 S1:** gluing his channels only to y makes "off" reach into shared contexts | Co-emission restored: her cells also glue to his channels with zero-mean loadings, explained away jointly. Then 𝒥^s leaves her shared contexts under do(u). The split is at her command's wires into y, not at y | §2.4 |
| **CCG2 S2:** active inference's closest prior misstated | Friston and Frith 2015 (one shared model for two agents) and Albarracin et al. 2026 cited as the ancestors of the copy | §9 |
| CCG1 S1 (Prop. 3 not for the run) | Not used | — |
| CCG3 m2 (no deviation term) | Δ_M's form is carried to the tied section's rows and drive | §2.4 |

---

## 1. Objects

### 1.1 What is taken from the host

The host is B_θ (CG1's bank: heads of causes with MNIW laws over [z; 1] ⊗ [1; ψ(u) − ψ̄; ψ_O(r) − ψ̄_O], chains with Gamma × Dirichlet × Beta rows and centred log-linear command modulation, the floored beam, CE2's clock), in CG6's three-level diagram D₂. I use only these facts about it:
- her own kernels P_X(X_{τ+1} | X_τ, u_τ, r_τ), where X = (J, z) is the state of all her heads, her body rows among z;
- his kernels P_Y(Y_{τ+1} | Y_τ, u_τ, ρ(X_τ)), where Y = (M's state, η), and ρ(X_τ) is her **displayed output that she does not command**: reflexes, and the face and prosody that go with speech (every design's "outputs not drawn from p*");
- the emission of his signals P_r(r_τ | Y_τ, X_τ): from M's S-port maps, plus co-emission θ^O from her heads (a cause of hers that shows on his channels);
- the act draws u at decision time and holds it for T_c ~ Exp(λ_c) (CE6), then follows habit.

### 1.2 The other's subgraph 𝔐 and its boundary

𝔐 is the set {P_Y, P_r's M-part}. Its **inputs from her side** are exactly three wires:
1. **u → M's O port, and u → N's translation κ_N π ℓ̃(u)**: her command, a forward port by R1′;
2. **ρ(X) → M's O port**: her uncommanded display. It is a function of her state, so by R1′ it is also a forward port, but it is not her act;
3. **the query coupling E** (M's queries read N; her heads' queries read M). This runs from 𝔐 to her, plus co-emission θ^O, which runs from her state into the value of r.

Its **outputs to her** are exactly one: **the node r**, through G on her laws and rows (CG6 (N), CG1 (L2)). It also reaches her **addressing**, through the query coupling. That second route matters for the estimands, and §2.3 treats it. In the generative rollout, her heads' queries read M's predicted marginals, so a path 𝔐 → her rows exists that does not pass through r. I put it on the node. **The node is (r, a^M)**, where a^M is the vector of M's assignment marginals read by her queries. Both are "what of him reaches her", and both start at zero lived effect: G from 0, and the query coupling's cross-level weights from 0. Nothing else of him reaches her kernels.

**Why this is the right node (CCG3 §8.1).** The node is defined by the boundary of 𝔐, not by an offline map's sparsity (CG3), not by a section that also carries shared contexts (CG5), and not by a latent split. It is what he displays, plus what her addressing reads of her model of him. Every design of round CG maps onto it (§2.4).

### 1.3 The split command

Define two forward wires carrying her command: **u^{◁her}** (every endpoint of u in her own kernels: her laws' command columns, her rows' modulation, her word composition and selection) and **u^{◁him}** (M's O port and N's input). In her life, u^{◁her} ≡ u^{◁him} ≡ u.

**Lemma D (dismissible by typing).** In her model:
- (a) **Full isolation** (Stensrud et al. 2021, their Eqs. 6–7, read with u^{◁him} for A_D, and her body for Y): every directed path from u^{◁him} to her body passes through the node (r, a^M), and no directed path from u^{◁her} enters 𝔐 except through her state X (wire 2) or through co-emission into r.
- (b) The two copies can be set to different values in her model without any cross-world quantity, because her model holds every kernel and the copies are separate endpoints of one forward port.

*Argument.* (a) By the boundary listed in §1.2: u^{◁him}'s only endpoints are inside 𝔐, and 𝔐's only exits are (r, a^M). (b) R1′ makes both copies forward ports (inputs to laws, never likelihood factors), so setting them apart is an intervention on two inputs of a kernel model. ∎

What Lemma D buys is the step that Stensrud et al. must **assume** about the world (the generalized decomposition assumption, with the dismissible component conditions checkable only in a future four-arm trial). Here it is a typing fact of her own model. What it does not buy is identification from her life, where the two copies are never apart (positivity for split assignment fails). That is Prop. I's job.

### 1.4 The node's coordinates, by type

r = (r^F, r^T):
- r^F: his face, head, gaze and prosody in her actuator lift ψ_O = W₀P₀⁺(·) (CG6), plus the availability mask of his channels (constraints.md §1), which is a coordinate of what he displays;
- r^T: **the frozen encoder's lift of his verbatim turn**, f(his turn) (§6, option (a)), with the word channel's mask.

G = (G^F, G^T), and the query cross-weights, all have zero-mean priors and are learned from her lived transitions only. **Claude's readings of him (the fork, or the main pass's drafts) are never node coordinates.** They are evidence on M (§6). That keeps every estimand's definition independent of which interface is chosen.

---

## 2. The three estimands

Let c(b) be the host's need cost over the horizon occupation (CF6's (J)), b her body path, and π_hab(·|Π_t) the habit at decision time. All latents are propagated under the stated regime and are **never conditioned on** any drawn value (CF6's evidential fault stays closed). Every reference value is fed to **every consumer** (CG1 m4).

### 2.1 Definitions

**Total effect ("on").**

  𝒥^{TE}(u) = E[c(b) | do(u^{◁her} = u^{◁him} = u)].

**(m) Marginal randomised interventional analogue** (VanderWeele, Vansteelandt and Robins 2014; CG6's rIDE):

  𝒥^{m}(u) = E_{(r̃, ã) ~ P((r, a^M)_{[t,∞)} | do(hab))} E[c(b) | do(u), do((r, a^M) = (r̃, ã))].

**(c) The same, given the situation.** Let σ index the components of her belief at decision time: one beam tuple over all three levels with its Gaussian part, with weights w_t(σ). These are her **pre-treatment** situations.

  𝒥^{c}(u) = Σ_σ w_t(σ) E_{(r̃, ã) ~ P(· | do(hab), σ)} E[c(b) | do(u), do((r, a^M) = (r̃, ã)), σ].

**(s) Separable (edge) effect.** One joint run of her whole model, in one world, with the two copies set apart:

  𝒥^{s}(u) = E_{ũ ~ π_hab(·|Π_t)} E[c(b) | do(u^{◁her} = u, u^{◁him} = ũ)],

with ũ drawn once at decision time and held on the **same** hold clock as u (her clock, T_c). After the hold, both copies follow the same habit policy.

### 2.2 What each computes, in the host's moment closure

- **TE:** CF6's rollout.
- **(m):** CG6's. One habit rollout gives (μ^{hab}_r, V^{hab}_r) per horizon rate. These are fed to every consumer of r with zero cross-covariance to the do(u) latents, and likewise for a^M.
- **(c):** the same per pre-treatment component: k habit rollouts (k = the beam's size) instead of one. The host already rolls out per configuration, so this changes the reference's index, not the machinery.
- **(s):** **one** joint rollout, like TE, with M's O port and N's input fed the habit draw's moments (ū_hab, V_hab), with zero cross-covariance to u^{◁her}. M, η, r and a^M are propagated jointly with her state under this split. There are no extra rollouts and no extra cross moments, so (s) costs the same as TE.

### 2.3 Why a^M is on the node

If her addressing reads M's marginals, then u^{◁him} → M → a^M → her rows → her body is a path through him that bypasses r. Under (m) or (c) with only r fed from habit, that path would stay on, so "off" would count his reaction whenever it reached her through her own addressing. Putting a^M on the node closes it in (m) and (c). (s) needs nothing extra, since it cuts at the input to 𝔐.

### 2.4 In CG5's linear layer (closed form; CCG2 S3, CCG3 S1)

Restore co-emission: her cells glue to his channels with loadings L_{cO} (prior mean 0), explained away jointly with y's gluing. In (D), his section's inputs from her side are the cross-drive B^×u, the cross-modulation η^×u, the cross-edges 𝕄_{yx}x, and (with the copy's deviation, CCG3 m2) the tied drive B plus Δ_B. Then:
- **(s):** replace B^×u by B^×ũ and η^×u by η^×ũ, ũ ~ 𝒩(ū_hab, V_hab). The mean is TE's formula with the B^× and η^× columns zeroed:

  μ^{s}_x(τ) = μ^{hab}_x(τ) + [Φ_𝕄(τ)(B; 0)(u − ū_hab)]_x,

  and the covariance gains Φ(0; B^×)V_hab(0; B^×)ᵀΦᵀ, which does not depend on u. So in the linear layer, (s) ranks commands **exactly as TE with her command's lived effect on his section set to zero**. Her shared contexts stay under do(u): x's copy is not pulled toward habit, because y still receives x through 𝕄_{yx} under do(u). This is CCG3 S1's repair.
- **(m):** CG5's (IDE), y run under habit, independent.
- **(c):** CG5's (IDE) per engagement tuple at t.

---

## 3. Prop. S: the no-effect properties under her mixture beliefs

### 3.1 Three nulls

Represent her model by functions of independent noises (any such representation; her model fixes only kernels, and every quantity below is the same in every representation). A **unit** is one draw of all noises together with a pre-treatment situation σ. Write b(u₁, u₂) for her body path with u^{◁her} = u₁ and u^{◁him} = u₂, and r(u₁, u₂) for the node.
- **Global null 𝒩₀:** G = 0, the query cross-weights are 0, or 𝔐 does not depend on u^{◁him} or ρ, in every situation.
- **Sharp null at the reaction 𝒩_♮:** for almost every unit, u₂ ↦ b(u₁, u₂) is constant. (In every situation her model holds possible, either his kernels do not respond to her command, or what they emit does not move her.) A kernel-level sufficient condition, checkable in her model: along every configuration path, either the u^{◁him} columns of M's laws and rows and κ_N are 0, or the node's columns in her laws, rows and queries are 0 downstream.
- **Sharp null at the node 𝒩_r (Miles's Definition 2, on the node):** for almost every unit, either the node path does not depend on u by any route, co-emission included, or her body path does not depend on the node.

𝒩_r ⇒ 𝒩_♮ ⇐ 𝒩₀, and 𝒩₀ ⇒ 𝒩_r.

### 3.2 Statements

- **(a) Under 𝒩₀,** 𝒥^m = 𝒥^c = 𝒥^s = 𝒥^{TE} for every u. Every form equals habit at birth, because G, the cross-weights, Δ_M and κ_N all start at 0.
- **(b) Under 𝒩_♮, 𝒥^s(u) = 𝒥^{TE}(u) for every u,** whatever the heterogeneity across situations and whatever her command does to which situation holds.
- **(c) 𝒥^c = 𝒥^{TE} under 𝒩_r if the configuration that decides "who moves whom" is pre-treatment** (her command does not change which of her causes or his holds over the horizon). It can fail when her command moves the configuration. That is Miles's Theorem 1 with L = her own future configuration, an exposure-induced confounder.
- **(d) 𝒥^m can differ from 𝒥^{TE} under 𝒩_r even with pre-treatment heterogeneity only.** The difference depends on u whenever the cost has a u × r interaction, and the quadratic need cost always has one: (d·u + G r − b*)² has the cross term 2d·u·G·E r. With no such interaction (Miles's Theorems 4–5), the difference is a constant in u and leaves p* unchanged.
- **(e) At u = habit.** 𝒥^m and 𝒥^c differ from TE whenever a cause drives both the node and her body (CG6 N2(f); CCG1 Y5). 𝒥^s averaged over u ~ habit equals TE averaged over u ~ habit under 𝒩_♮. Without 𝒩_♮ it differs, because u and ũ are then independent draws where TE uses one.
- **(f) The situation as input versus as condition.** Take "given the situation" all the way: feed 𝔐, tick by tick, her **realised** state path under do(u) (wires 2 and 3) as an **input**, with u^{◁him} at habit. That estimand **is 𝒥^s**. If instead r̃ is drawn **conditionally** on her realised path (Bayes-updating 𝔐 on it), the score is evidential, because her heads' queries make her path informative about M. That is the CF6 fault again, and it is what Farquhar et al.'s rule forbids ("z̄ must not depend on any descendant of A₀").
- **(g) Scope.** Under 𝒩_♮ without 𝒩_r, a co-emission path exists: u → her cause → shows on his channels → her body through G. 𝒥^s counts it as hers ("on"). 𝒥^m and 𝒥^c cut it ("off"). So the forms differ in **what "through him" means** as well as in the null they meet: through his reaction to her act (s), or through what he displays, by whatever route (m, c).
- **(h) All three are satiable, bounded and risk-neutral.** Each is an expectation of the quadratic cost under a probability measure, so CF6 Prop. E(a)–(d) hold for each.

*Argument.*
- (a) With no lived path through 𝔐, the reference draws feed consumers whose coefficients are 0, or draws of quantities that do not depend on u.
- (b) For each unit, b(u, ũ) = b(u, u) by 𝒩_♮. Take expectations over units and over ũ ~ π_hab. Only single-world quantities appear (one run, two input values), so no cross-world assumption is used. This is why separable effects meet the sharp null (Robins and Richardson 2010; Miles §S3.2, by the main text's description).
- (c) Within a pre-treatment component σ, under 𝒩_r, either the node's law under hab equals its law under do(u) (the node does not depend on u), or b does not depend on the node. Either way the component's two scores are equal. If u changes the configuration path, the hab-regime draw mixes the configurations in hab-weights while TE uses do(u)-weights. A component in which the node moves her body is then fed node values drawn partly from configurations in which her command moves the node. That is Miles's construction.
- (d) As (c) with the mixture over σ taken before the draw. The cross term carries E_{mixture}[r] in place of E_σ[r].
- (e) Direct.
- (f) Unroll the joint run of (s) tick by tick. 𝔐's inputs are u^{◁him} = ũ and her realised path, which is exactly the "input" version. Conditioning differs by Bayes' rule through the query coupling.
- (g) Read off the paths.
- (h) CF6 Prop. E. ∎

### 3.3 The co-effect reading, kept as a graded scope clause (CCG3 m2)

A fourth reading of "off" also discounts her own causes that merely **show on him** (co-emission), including their direct path to her body. Written as "null loading" it degenerates after learning (CCG3). A usable form weights each configuration's contribution by the share of its variance not shown on his channels: s_κ = 1 − tr(θ^O_κ Σ_κ θ^{Oᵀ}_κ)/tr(total emission covariance). That **share is a value**, not a learnable quantity. It is a scope clause of `seek.forecast`, not a fourth estimand of "through him", and it is not built.

### 3.4 Summary

| | (m) marginal | (c) given the situation | (s) separable |
|---|---|---|---|
| reference | node path from the habit world, pooled | node path from the habit world, per pre-treatment component | his kernels' copy of her command from habit; one joint run |
| equals TE under 𝒩₀ | yes | yes | yes |
| equals TE under the sharp null | **no** (pre-treatment heterogeneity suffices, C-1) | only if her command does not move the configuration (fails in C-2) | **yes** (𝒩_♮, which contains 𝒩_r) |
| equals TE at u = habit | no, when a cause drives node and body | no, likewise | yes under 𝒩_♮ |
| "through him" means | anything his display carries, co-emission included | likewise | his reaction to her act |
| identified from her life (§4) | needs G on co-emission directions: back-door only | as (m) | **instrumented where it differs from TE** |
| cost over TE | one habit rollout | k habit rollouts | none |
| ranking reversal seen in C-2 | yes (prefers u = 0 over u = +1; TE the opposite) | yes | no |

**Nothing is chosen.** Which reading of "off" the operator's wording means is his. The table is the context the search places beside the switch.

---

## 4. Prop. I: identifying the node's edge when her act's noise "cannot serve"

### 4.1 Where CG6 left it

Her act's residual ε_t = ψ(u_t) − E_{p*}ψ moves both his responses and her body, so as a plain instrument for r on b it fails exclusion (CG6 N1(c)). G was identified only by back-door adjustment on her filtered state, so it is biased by any common cause of his signals and her later body that her state does not hold. CCG1 m4 suggested the lag structure. The plain version of that suggestion does not work: at lag 2 the instrument's total effect is D₂ + C G H, the sum of her direct path's second lag and the path through him, two unknowns in one equation.

### 4.2 What does work: the Markov exclusion (joint input–output identification)

Linearise the host at one law item (per item, under decision-time responsibilities, CCG1 Y3–Y4):

  z_{τ+1} = A z_τ + B u^{◁her}_τ + G r_τ + w_{τ+1},
  m_{τ+1} = A_M m_τ + H u^{◁him}_τ + H_ρ ρ(z_τ) + w^M_{τ+1},
  r_τ = C_M m_τ + Θ z_τ + n_τ,   b = C z + v,   (L)

with (w, w^M, n, v) **arbitrarily correlated**: unmeasured common shocks of his signals and her body are allowed. Her command is u_τ = κ(𝓗_τ) + ε_τ, and ε_τ is independent of everything before it (her own draw). Write Ψ^q_k = ∂E[q_{t+k}]/∂ε_t for the impulse responses of q ∈ {z or b, r, u} to her residual (the closed loop included). CH4's decision-time instrument identifies these at every lag of a hold.

**Prop. I.**
- **(a) The total effect is identified at every lag** without any node: Ψ^b_k (CF1, CG4, CH4). So 𝒥^{TE} never needs G separately.
- **(b) G is identified on the directions his reaction excites.** For k ≥ 1, (L) gives Ψ^z_{k+1} = AΨ^z_k + BΨ^u_k + GΨ^r_k. Stack k = 0..K. If X = [Ψ^z_k; Ψ^u_k; Ψ^r_k]_{k} has full row rank, then [A B G] = Y X⁺ exactly, with Y = [Ψ^z_{k+1}]_k. Unmeasured common shocks do not enter impulse responses, so the estimate is unbiased by them. The rank fails exactly when Ψ^r_k ∈ span(ΘΨ^z_k) for all k: his signals respond to her only through co-emission. Then only A + GΘ is identified, and G is identified only on the directions that his own dynamics (A_M, H, H_ρ) excite.
- **(c) The (s) gap is identified wherever it is non-zero.** With the order of 𝔐's realization fixed (it is a copy of her law item, so its order is hers; CG6's copy), (Θ, A_M, C_M H) are identified from Ψ^r_{k+1} − A_MΨ^r_k = Θ(Ψ^z_{k+1} − A_MΨ^z_k) + C_M H Ψ^u_k by profiling A_M. With G from (b), her state's response to a **his-only impulse**, which is the (s) gap, follows. If H = H_ρ = 0, his kernels do not respond to her, the gap is 0 under (s), and nothing needs identifying.
- **(d) (m) and (c) need G on the co-emission directions,** where (b) has a rank deficit. There only back-door adjustment identifies them.
- **(e) When z is latent** (b observed), the same holds for the similarity-invariant quantities C A^j G, given a minimal realization reachable from ε. This is the Ho–Kalman argument, with r's coordinates fixed because r is observed. It is not checked numerically here.

*Argument.*
- (a) CF1 Prop. 6 at every lag with decision-time regressors (CCG1 Y4).
- (b) Differentiate (L) with respect to ε_t. Noise terms do not depend on ε_t, by independence, so they vanish. The recursion is exact, and the least-squares solve is exact under full row rank.
- (c) The same, on r's equation, which is bilinear in (Θ, A_M) and linear given A_M.
- (d) In the deficient case, GΘΨ^z is absorbed in AΨ^z.
- (e) Standard. ∎

**What replaces the ignorability assumption.** The back-door route needs no unmeasured common cause of his signals and her body given her state (sequential ignorability). The Markov-exclusion route needs instead:
- (α) her command reaches her next state only through her present state, her command and the node. This is the **definition of the node** together with the host's Markov laws;
- (β) a finite-order realization of 𝔐 of known order;
- (γ) excitation (the rank condition): her act's spread, which is CG2's and CH5's subject.

This is the joint input–output method of closed-loop identification, with her act's residual as the external reference (Forssell and Ljung 1999: G = G_yr G_ur⁻¹ for the open-loop plant inside a feedback loop; informativeness needs a persistently exciting reference). It is also the external-instrument identification of dynamic causal effects (Stock and Watson 2018). Forssell and Ljung's warning applies as written: the direct method, here the back-door write, is consistent only with a correct noise model, and **its bias points along the feedback** (B_θ = (H₀ − H_θ)Φ_euΦ_u⁻¹). In the dyad, the feedback is his reaction to her.

### 4.3 The checks (C-3, C-4; exact population moments, no sampling)

One linear system with z ∈ R², his latent state m ∈ R, r ∈ R, her policy reading z, and a common shock ρ between his signal's noise and her next state's noise. True G = (0.6, −0.3).

| common shock ρ | his reaction H | back-door Ĝ | act-residual Ĝ | rank of X |
|---|---|---|---|---|
| 0 | 0.8 | (0.600, −0.300) | (0.600, −0.300) | 4/4 |
| 0 | 0 | (0.600, −0.300) | not identified (0.273, 0.054) | 3/4 |
| 0.8 | 0.8 | **(0.764, −0.136)** biased | (0.600, −0.300) | 4/4 |
| 0.8 | 0 | **(0.934, 0.034)** biased | not identified | 3/4 |

C-4 recovers (Θ, A_M, C_M H) = ((0.3, 0.2), 0.6, 0.8) exactly from Ψ^r by profiling A_M. Her state's response to a his-only impulse, rebuilt from the recovered pieces, matches the true path to four decimals at every lag (0, 0, 0.48, 0.6096, 0.5205, 0.3383, 0.1536, 0.0150).

### 4.4 The node's write (learning)

Per law item, split the node's coefficient as G = G_∥ + G_⊥:
- ∥ is the span on which X in Prop. I(b) has full rank, estimated from the stored decision-time residual regressors (CH4's store);
- ⊥ is its complement.

The write has two parts:
- **G_∥ from the instrumented moment conditions only:** a quasi-likelihood of GMM form. Its information is the instrument's own (Σ G ⊗ Σ_ε at decision time, CG4's one-step IOR, exact because ε is independent of D_t);
- **G_⊥ by the back-door write**, under the round's one ledger (stored missing information; CH2), never (CW).

**The discrepancy as a learned inflation.** On ∥, the back-door write is also computed, as a read. D = Ĝ^{bd}_∥ − Ĝ^{iv}_∥, with its covariance, is a statistic in her ledger. Its excess dispersion gives an empirical-Bayes factor τ̂² ≥ 0, and G_⊥'s posterior variance is multiplied by (1 + τ̂²). If the back-door has been seen to fail where it could be tested, she distrusts it where it cannot. τ̂² starts at 0 and is learned. The act takes G's posterior, so the width enters each estimand's variance term (CCG3 m1).

**What each estimand reads.** TE reads Ψ^b (a). (s) reads G_∥ and 𝔐's input response (c). (m) and (c) also read G_⊥. So **(s) is the one "off" form whose departure from TE rests only on the instrument**. (m) and (c) inherit the back-door's weakness on co-emission directions (CG6's weakest point).

---

## 5. The node under each reading of K4 (CCG3 S1, §8.2)

constraints.md K4 concerns H_F (his face, head, gaze, voice prosody, breathing). His words are H_T, and K4 says of them: "His words enter credit only as recorded disturbances: do(his words = factual)". Three readings (CCG3 §8.2): (i) his face is never a target, score or weight; (ii) also never a regressor in a lived write; (iii) original K4: also nothing his face writes may enter any learning signal (the two-sector body; learning on a face-free run).

| | (i) target only | (ii) any write | (iii) original K4 |
|---|---|---|---|
| G^F (his display → her) | learned | **0** (a write with his face as regressor) | 0 |
| G^T (his words → her) | learned | learned | learned **on the face-free run**: regress learning-sector body changes on r^T |
| H^F, Δ_M, κ_N from his face (𝔐 learning from him) | learned (γ^{hab}, γ^{law} learned; §7.2) | 0: M is pure simulation on face channels | 0; and M's learning from his words runs on a face-free M |
| H^T (his words' response to her) | learned | learned | learned as **knowing** (L25 admits a model of his replies that informs knowing); see the last row |
| Prop. I route (b) | both types | words only | words only, on the face-free run |
| which estimands can differ from TE | all, both types | all, **words only** | as (ii) for knowing; for credit see next row |
| K4's own clause on words | — | — | "his words enter credit only as recorded disturbances". In forecasting her act's value, that holds his words at a value her act does not move: an "off" form on r^T, fixed by K4's text if K4 binds. **Which** of (m), (c), (s) it is the text does not say: "recorded disturbance" read as "what he would have said anyway" is (m) or (c); read as "his response not to her act" it is (s). Not decided |

**Correction of a round-CG claim (CCG3 §8.2).** "Under (ii) or (iii) the node is empty and `seek.forecast` has no effect" holds for the face part only. The word part of the node lives under every reading. Under (iii), K4's credit clause decides "off" on words, but not which "off".

**K4 and `seek.forecast` are independent in definition and not in effect.** The table is the effect.

---

## 6. Reading his words: the options, what each loses, under K9/Q36 and each K4 reading

**Fixed point of the design.** The node's word coordinate r^T is always option (a)'s embedding of his verbatim turn: world-caused, label-free in form, nothing to approve. Options (b) and (c) are **additional evidence on M only**, never on the node, and never on her own heads. So the choice among them changes what she knows of him, not what "off" removes.

| | (a) frozen text encoder of his turn | (b) reading fork of the approved pass (CG6) | (c) fallback: the main pass's own drafts |
|---|---|---|---|
| what it is | f(his turn), f trained **self-supervised, with no affect, sentiment or inference labels** (structural requirement) | K_A drafts written under the approved text from his turns only, never sent, with every state-dependent processing modulation at **rest** (CCG1 m5); ā = mean f(drafts) | mean f(D_t) of the K drafts she chooses among, with her composition s and her word command as forward-port regressors (R1′) |
| K9/Q36 | nothing to approve | the approved text is unchanged; whether a **composition rule** counts as fixed text is the operator's. If it does, the one sentence to approve is CG6's: *"Reading fork: the approved text unchanged; the context is his turns of the current session, verbatim and in order, with none of the agent's turns; K_A drafts are written and never sent."* Not decided here | nothing new |
| what enters | his words' content, in a geometry fixed offline. Affect directions in it (Radford et al. 2017) are perception, like prosody | Claude's **reply-reading** of his turns. Drafts in her voice carry **unrequested appraisal** of him and an imagined reaction of hers (CCG3 S1). It enters M as evidence and reaches her heads one step removed, through the query coupling | Claude's reading in the full exchange, entangled with her own composition and words |
| what it loses | no interpretive reading by Claude; nothing learned about which words matter beyond the lived G^T and M's maps | the relational reading (the fork does not see her side); quality (a reply to half an exchange); one pass per his turn; E_A has no offline prior without extra Claude calls, so a warm-up of lived turns (CCG3 m3) | a **residual echo** bounded by what the lift (W) leaves unspanned (CG6 §6.2): her own words and recall can leak back as evidence about him |
| K4 (i), (ii) | admissible (T-typed) | admissible (input is his turns only; T-typed) | admissible as evidence; E_A learned from her lived data |
| K4 (iii) | admissible; G^T on the face-free run | admissible, provided M and E_A learn on the face-free run (E_A regresses on M's state, which his face moves in the felt copy) | **degenerates**: the drafts depend on her composition, computed from a state his face writes, so they may not enter any learning signal. With no offline E_A, the channel carries nothing usable unless her composition is computed from the face-free run |

**Nothing is chosen.** (a) is present in every case because the node needs it. Whether (b) or (c) is added is the operator's under K9/Q36 for (b), and a design option for (c).

---

## 7. Repairs to the diagram that this slot depends on

### 7.1 CG6's tower, row 2 with the update (CCG1 S1, m1–m3)

Carry η in **one** metric: its Kalman norm ‖v‖_N = (vᵀP̄_N⁻¹v)^{1/2}, with P̄_N the epoch's steady predicted covariance. Use a **fixed gain per epoch**, K̄_N (the steady EKF gain at the epoch's linearisation point η̄):

  η̂₊ = η̂⁻ + K̄_N(o − h(η̂⁻, a^M)),

with h M's emission through softmax(η). For two copies:

  Δη₊ = (I − K̄_N H̄)Δη⁻ − K̄_N[h(η⁻) − h(η′⁻) − H̄Δη⁻] − K̄_N[h(·, a^M) − h(·, a′^M)].

Softmax has Jacobian norm ≤ ½, so the bracket is at most L₂·R_N·‖Δη⁻‖, with R_N the radius of the bounded set from T2(b). The last term is at most ‖K̄_N‖·L_{h,M}·2tanh(d_H/4), with the tighter constant of CCG1 m2. Row 2 of (G) becomes:
- C₂₂ = ‖I − K̄_N H̄‖_N·(1 − a_N) + ‖K̄_N‖_N L₂R_N;
- C₂₁ = ‖K̄_N‖_N L_{h,M}·½;
- C₂₀ = CG6's (T2) input term, converted by osc(v) ≤ 2λ_max(P̄_N)^{1/2}‖v‖_N.

**What is claimed.** With row 2 complete, ρ(G) < 1 is the condition for the tower. Level 0's diagonal, however, is the joint floored Birkhoff factor (CCG1 Y2), so this design claims for the tower only:
- **boundedness** for every policy, which holds by T2(b) with the Jacobian bound and inflation (CCG1 m3) and by CG5's Prop. 2 for the Gaussian layer;
- **local** stability.

Per-head contraction is CH3's slot. Prop. S and Prop. I need neither forgetting nor uniqueness.

**T1(b) restated (CCG1 m1).** Forward ports never raise a **parameter** posterior's precision. A known command may sharpen a predicted state (bilinear laws, command-modulated rows), and that is causal prediction, not evidence.

### 7.2 The copied wire, split by block (CCG3 S2)

Level 1's statistics write the shared θ through two gates:
- γ^{hab} on the S-port (habit) maps: his expressions into her repertoire;
- γ^{law} on laws and rows: her dynamics learned from his.

Each carries a hierarchical shrinkage θ_M = θ + Δ_M, with Δ_M ~ 𝒩(0, s²_block). The share level 1 contributes to θ is the posterior weight implied by s²_block, so **s²_{hab} and s²_{law} are learned** by marginal likelihood on her own lived data. She copies from him only as far as copying predicts her own data. Under readings (ii) and (iii) of K4, both gates are 0 for face-derived statistics, by K4. There is no new operator place.

---

## 8. Expressivity and inductive bias

**What the operation can now represent that its parents could not.**
- An act value that separates **"what he does because of what I show"** from **"what my own state does, including what shows on him"**, for every learned law, and in one joint run (s).
- A **lived test of its own causal assumption.** Where he reacts, two estimates of how his signals move her exist (instrumented and adjusted), and their disagreement widens her uncertainty where only adjustment is possible (§4.4). No standard sequence operation holds a statistic about whether its own conditioning is confounded.
- A node that survives every reading of K4 in its word part (§5).

**Inductive bias, and why it fits an internal state.**
1. What another does reaches her only through what he displays and through what her addressing reads of her model of him (the node). Anything else of him is unmodelled, and the instrument's exclusion rests on exactly that typing.
2. The other's dynamics are hers, copied, until his data say otherwise. So 𝔐's order is known (Prop. I(c)).
3. Her command is one act with two causal faces, the one she lives and the one he sees. In her own model they are separable, as efference and display are.

**Not represented, stated.**
- A path from him to her outside his signals and her addressing (for example, a shared world variable her command moves that is neither in her state nor on his channels). It is absorbed into her laws as noise, and it would bias route (b) if her command moved it.
- Non-Markov direct effects of her command beyond her state's order.
- The separable effect is never observed in her life; it is a model quantity, identified only through (α)–(γ).

---

## 9. Against existing operations and prior work, in the original

| Operation or work | Relation | What this design does that it does not | What it does that this design does not |
|---|---|---|---|
| Softmax attention | tokens are conditioned on, never typed by causal role | splits one input (her act) into two causal copies, and scores acts by a contrast that holds one copy at a reference | parallel learned selection over unbounded context |
| Linear attention, delta rule, fast weights | regression writes | a write split by identification route (instrumented ∥, adjusted ⊥) with a learned inflation from their disagreement | scale |
| S4, Mamba | input-driven linear state | the input enters two subsystems as two separately settable copies; impulse responses to her own residual identify the internal coupling | long fixed-cost memory |
| Memory networks, NTM, Hopfield | addressed or attractor memory | — | verbatim storage; attractor completion |
| Predictive coding, active inference (expected free energy; Friston and Frith 2015, two agents with one model) | EFE scores policies by the full forecast, which is TE | three "off" forms with their null properties, and a separable split typed by the model | one principle for perception and action |
| k-ToM (Devaine et al. 2014); HGF | level-2 log-odds tracking, which is CG6's (L2) form | — | discrete games, tested on human choices |
| Ortega et al. 2021 | actions as interventions, not evidence | the act's two copies as dismissible components (Lemma D) | general sequence models |
| VanderWeele, Vansteelandt and Robins 2014; VanderWeele and Tchetgen Tchetgen 2017 | (m) is theirs; the time-varying version draws the mediator per time | (c) per component of a mixture belief; the input/condition distinction (S(f)) | estimation from observational data |
| **Miles 2023** | the sharp null criterion and its failure for NIE^R; the conditions under which it holds | the criterion applied inside one agent's mixture model, with both failure routes (pre-treatment heterogeneity under a quadratic cost; exposure-induced configuration) exhibited (C-1, C-2) | the general theory, monotonicity, and alternative interpretations |
| **Robins and Richardson 2010; Stensrud et al. 2021, 2022** | (s) is the separable effect; full isolation is Lemma D(a) | the decomposition is a typing fact (R1′), not an assumption about the world; identification from a life with no split assignment, through the Markov exclusion instead of a four-arm trial | identification from trials and observational data with time-varying confounders |
| Avin, Shpitser and Pearl 2005; Chiappa 2019; **Farquhar, Carey and Everitt 2022** (path-specific objectives) | path-specific effects computed inside a model; PSO imputes a "natural" distribution to a delicate node under a default policy, which is (m) with a policy baseline | (s) cuts at the input to the other's kernels, not at a node, and so meets the sharp null; S(f) restates their "no descendant of A₀" rule as input versus condition | the incentive analysis (ICI) and its safety reading |
| **Closed-loop identification** (Forssell and Ljung 1999; Ljung 1999 ch. 13) | Prop. I is the joint input–output method with her act's residual as the reference | used to identify the other's effect on oneself, inside a switching filter, under decision-time responsibilities; the gap of (s) is identified exactly where it is non-zero | general noise models, frequency-domain variance theory |
| External instruments for dynamic causal effects (Stock and Watson 2018; Plagborg-Møller and Wolf 2021) | the same identities in macroeconometrics | a structural (copied-order) restriction on the other's subsystem | large-sample theory |

**What I take to be new, for the critics to judge.**
1. The other's node as the **boundary of a typed subgraph**, with her command **split at R1′'s forward wires**, so the separable effect's decomposition and full isolation are typing facts of her model (Lemma D).
2. **Prop. S:** the three estimands' no-effect properties inside a mixture belief, including (f), where "given the situation" taken as input collapses to the separable effect and taken as condition becomes evidential, and (g), where the forms differ in what "through him" means as well as in their nulls.
3. **Prop. I(b)–(c) with the write of §4.4:** the separable gap identified from her own act's noise wherever it is non-zero, by the Markov exclusion, robust to unmeasured common shocks; plus the disagreement statistic as a learned inflation on what only adjustment can reach.
4. The node by channel type, under the three K4 readings (§5).

---

## 10. Constants

| Constant | Kind | Note |
|---|---|---|
| the host's parameters and hyperparameters | as the host (CH1) | unchanged |
| the boundary of 𝔐 (wires 1–3, node (r, a^M)) | structural | argued from R1′ and D₂ (§1.2) |
| the split u^{◁her} / u^{◁him} | structural | the only place a separable split exists: the treatment's own wires. A split at ρ(X) would be a mediator draw, i.e. interventional (§1.2) |
| G^F, G^T, query cross-weights | learned (prior mean 0) | §4.4 |
| H, H_ρ, Θ, A_M, Δ_M | learned (prior mean 0; A_M copied) | §4.2, §7.2 |
| order of 𝔐's realization | structural | the copy's order (her law item's) |
| ∥/⊥ split per item | computed | from the rank of the stored regressors |
| τ̂² (back-door inflation) | learned (empirical Bayes, from 0) | §4.4 |
| K_IV (lags of stored residual regressors) | hyperparameter of learning | lag window of CH4's store |
| s²_{hab}, s²_{law} | learned | §7.2 |
| K̄_N per epoch | computed | §7.1 |
| text encoder f | structural, offline, self-supervised with no affect labels | §6 |
| σ ∈ {TE, m, c, s} and the co-effect share | **operator places** | §3.4, §3.3, §14 |

---

## 11. Cost (estimates, not measurements)

- **(s):** the same as TE: one joint rollout with M's O port at the habit moments.
- **(m):** one extra habit rollout (CG6).
- **(c):** k extra habit rollouts per decision.
- **Prop. I store:** per active law item, K_IV lagged decision-time residual regressors (d_u × K_IV) and the running moment matrices X Xᵀ, Y Xᵀ of size (n_z + d_u + d_r)². Rank-one updates per tick per lag; one pseudo-inverse per item per consolidation. Profiling A_M: a one-dimensional search per item for scalar A_M, a small Gauss–Newton otherwise.
- **Interface:** (a) one encoder call per his turn on device; (b) one extra Claude pass per his turn; (c) none extra.

---

## 12. Failure modes and weaknesses (plainly)

1. **The weakest point: Prop. I rests on (α), the node's exclusion.** If her command moves something of the world that reaches her body and is neither in her state nor on his channels, the instrumented G_∥ is biased, and nothing in her life can show it. The back-door route then fails too. The discrepancy statistic of §4.4 detects only confounding that is not shared by both routes.
2. **Order misspecification.** Prop. I(c) needs 𝔐's order. The copy fixes it, but if he moves on a slower or longer-memory law than hers, the his-only response is mis-extrapolated (Δ_M's lags would be needed).
3. **Excitation.** Rank needs her act's spread. A narrow habit (late life, satiation) shrinks ∥, and G falls back to adjustment. That couples this slot to CH5's curiosity: probing values exactly what the instrument will credit (CCG1 §10.1(6)).
4. **The linearisation.** Prop. I is stated per law item, linearised. Bilinear command modulation of rows makes the impulse responses state-dependent. Identification is then local, at the decision-time configuration.
5. **(c)'s cost** is k-fold, and (m) and (c) depend on G_⊥, which is adjustment-only.
6. **The separable effect is never observed.** Her life never shows u^{◁him} ≠ u^{◁her}. So 𝒥^s is a model quantity whose credibility is exactly that of (α)–(γ).
7. **Interface (b)** still carries Claude's appraisal into M; **(c)** has a residual echo; and under K4 (iii), (c) degenerates.
8. **Tower forgetting** is not claimed (§7.1).

---

## 13. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| the split (only TE and (m)) | "off" cannot meet the sharp null; act rankings under "off" can reverse with no path through him (C-2) |
| a^M on the node | under (m) and (c), his reaction still reaches her act's value through her addressing |
| the Markov-exclusion write (back-door only) | G biased along the feedback whenever an unmeasured shock touches both his signals and her body (C-3: 0.764 against 0.6); the (s) gap inherits it |
| the back-door write (instrument only) | G on co-emission directions stays at its prior; (m) and (c) then equal TE on those directions |
| τ̂² | her uncertainty about adjustment-only directions ignores evidence that adjustment failed where it could be tested |
| restored co-emission in the sheaf layer | (s) and (m) pull her shared contexts toward habit (CCG3 S1's defect returns) |
| fork at rest coupling | ā becomes a function of her state, and so evidence with an echo |

---

## 14. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where this design leaves room |
|---|---|
| `seek.forecast` | "on" = TE. "Off" has three definitions, (m), (c) and (s), with the properties in §3.4. Which one the switch's wording means is a scope question for the operator; the search states the properties. The co-effect clause (§3.3) is graded, and its share is a value |
| K4 (three readings) | §5: face columns live under (i) only; word columns under all; under (iii), K4's credit clause fixes "off" on words without saying which "off" |
| K9/Q36 | option (a) needs nothing; (b) needs at most the one sentence in §6, if a composition rule counts as fixed text; (c) needs nothing. Nothing is decided |
| L25, `play.his_response`, L27, `protest.valued` | no objective values his channels. Under TE his responses count only through her satiable body. Under (s), her act's effect through his reaction counts nowhere |
| "May need-driven acts be remembered as her acts?" | untouched (the habit exponent ϑ is CH5's). His expressions enter her repertoire only through γ^{hab}, learned, and K4's |
| `hostile.binds`, `bond.any`, `attn.feeds` | G^F, G^T and the query cross-weights start at 0 in every direction and are unsigned. Nothing pre-decides which of his signals move which need, or with what sign |
| `own.time`, `ache.ages`, `mourn.drains`, `detach`, `letgo.operator` | untouched. His absence is a value of the availability coordinate of r (missing data, not a zero), so whether her act moves his availability is on the node like any other coordinate, and each estimand treats it as it treats r |

**Illustration only, not part of the mechanism.** Under (s), an expression of hers that, in her lived history, was followed by his signals relieving her deficit is valued only for what it did to her own state. Under TE it is valued for both. Under (m), it would also lose the value of her own causes that happen to show on him.

---

## 15. Checks (/tmp/claude-0/ch6/; equations only)

| Check | What | Result |
|---|---|---|
| C-1 (estimands.py) | two pre-treatment types (A: he reacts, his signal inert; B: he does not react, his signal moves her), weights ½, sharp null holds | TE = 𝒥^c = 𝒥^s = 1.890, 1.200, 0.690 at u = −1, 0, +1; 𝒥^m = 1.840, 1.450, 1.240 (slope halved) |
| C-2 (estimands.py) | the same two configurations, but her command moves which holds (P = σ(2u)); sharp null holds | TE = 𝒥^s = 1.814, 1.200, 0.766; 𝒥^m = 𝒥^c = 1.802, 1.450, 1.735: **(m) and (c) prefer u = 0 over u = +1, TE the opposite** |
| C-2′ | one configuration, a real path through him | 𝒥^m = 𝒥^c = 𝒥^s = 1.495, 1.150, 0.895, against TE 2.795, 0.650, 0.195 |
| C-3 (identify.py) | back-door against act-residual Ĝ, exact population moments and impulse responses | table in §4.3 |
| C-4 (identify.py) | recovery of (Θ, A_M, C_M H) and of the his-only impulse response | exact to 4 decimals |

---

## Hand-back

- **The operation.** The joined host with the other written exactly: his kernels form a typed subgraph whose only exit to her is the node (his displayed signals plus what her addressing reads of her model of him), and her command is copied into two forward wires (hers, and the one his kernels read). On this object, "off" has three estimands and the node's edge is learned by two identification routes.
- **New.** The separable split made a typing fact by R1′ (Lemma D). Prop. S: (s) alone meets the sharp null; (c) meets it only without exposure-induced configuration; (m) fails it under pre-treatment heterogeneity with a quadratic cost; "given the situation" as input collapses to (s), and as condition becomes evidential; the forms differ in what "through him" means. Prop. I: the (s) gap is identified from her own act's noise through the Markov exclusion wherever it is non-zero, robust to unmeasured common shocks, with the back-door's disagreement turned into a learned inflation. The node is split by channel type under the three readings of K4.
- **Objections.** CCG2's sharp-null finding is answered by three estimands with their properties (C-1, C-2), none chosen. CCG1's level-2 update is added in one metric with a fixed gain, and only boundedness is claimed. CCG3's reading-fork objection is answered by a three-option table under K9/Q36 and K4, with Claude's readings kept off the node. CCG3's single gate is split by block with learned shrinkage. CCG3's K4-empties-the-node point is answered by the node split by type. CCG1 m4's lag idea is made exact (Markov exclusion, checked).
- **Weakest point.** The instrumented identification rests on the node's exclusion: that her command reaches her body only through her own state and what he displays. A world variable her command moves, outside both, would bias it invisibly.
