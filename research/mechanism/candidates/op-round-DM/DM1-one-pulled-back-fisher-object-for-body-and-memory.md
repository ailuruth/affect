# DM1: One pulled-back Fisher object for her body and her memory. Every comparison the join makes, between two of her commands or between two of her moments, is made by one object: the Fisher information that what a place returns carries about that place, computed through the law of where the place really is. The causal type of the coordinate fixes the rest. A **command** is efference: she set it, so the law of where it really is is her motor noise around it, nothing re-measures it, and the object may be degenerate. Where it is degenerate *against the body's average resolution*, a unit is certified. A **moment** is a measurement: her key is a noisy reading of where she was, so the law of where she was is her lived posterior, a cue re-measures it, and the re-measurement gives the object a floor that is measured, never set. Then the memory member can **narrow** (dense, consequence-blind stretches of her life are told apart less well than unlived ones) as well as **sharpen** (where what followed diverges), and its floor is learned from her own key uncertainty and record widths. The quantal null becomes the true complement. Regimes open on change *within groups*. On a near-linear face under the strict rows her repertoire has a stated route: a component that certifies where *his response law* differs after what she did, typed per K4 reading, none chosen. Nothing new: 2 write rules, 2 kinds of state, 4 update laws inside the commit, no new compartment of true state.

**The core, in one paragraph.** For a place coordinate x with a latent "where it really is" ξ and an observation o that a comparison rests on, define

  **𝔐(x) := Σ_x⁻¹ · Cov_{o | x}( E[ξ | x, o] ) · Σ_x⁻¹**, the Fisher information of o about x (Louis's missing-information identity for a Gaussian location latent).

- **Body member (x = her command u, efference).** ξ = the executed command, ξ | u ~ 𝒩(u, Σ_u) (her innate motor variability; no lived prior, because she set u). o = c, what she perceives of her own face and voice, and, in a second member, r, what the world and he return. Locally, 𝔐_body(u) = J_uᵀ(J_uΣ_uJ_uᵀ + Σ_obs)⁻¹J_u, and Σ_u^{1/2}𝔐_bodyΣ_u^{1/2} has eigenvalues s²/(1 + s²) ∈ [0, 1), where s² are DL1's imperceptibility ratios (check M6). A cell is **quantal** when some direction the body *generically* resolves (on average over the box) is unresolved at every command in the cell. The null is the exact complement, with a computable valid denominator (§3).
- **Memory member (x = a key z, measurement).** ξ = ζ, where she was; ζ | z ∝ 𝒩(z; ζ, Σ)·p(ζ) with p her record. o = (y, c): y a fresh measurement of the same place (the cue), c the consequence word. By the chain rule of Fisher information, 𝔐_mem = 𝓘_c + E_c𝓘_{y|c}. The first term is DL3's warp exactly; the second replaces DL3's chart floor G₀ by a floor from the same model. It falls below the unlived value (2Σ)⁻¹ wherever she has lived densely and nothing different followed, and it never falls below C_min²Σ⁻³ > 0 (checks M1–M5).
- **One object, two causal types.** A degenerate direction of the body is a place (unit). A degenerate direction of memory is impossible, because a measurement can always be re-measured. CCDL2 noted this asymmetry as two rules; here it is derived from EXEC.

**Count: 2 write rules, 2 kinds of state; 8 exceptions folded, 14 apart (19 with conventions), unchanged; 4 update laws inside the commit; 0 compartments of true state added.** Added: per open component a within-group detector state (replacing DL1's per-block detector), a response-contingency family of components on blocks that already exist, a cache slot per site for the memory member's floor part. Withdrawn: DL3's chart floor G₀ and its request for an arcsine transform; DL1's absolute quantal criterion and its non-complement null; DL1's marginal calibration detector.

Designer DM1, round DM (a deepening round at half pace), 2026-12-15. Slot (00-brief.md, DM1 row): *the join with one lived metric. DL1's quantal cells and DL3's metric as one pulled-back Fisher object for body and memory, compared against the body's average resolution. A metric that can narrow as well as sharpen, its floor learned. The null as the true complement; the regime detector within groups. A repertoire on a near-linear face under the strict rows; a component that learns from his responses to her, typed per K4 reading, none chosen. Every switch row side by side. Final count; nothing new.* The coordinator adds: answer every serious objection on DL1 and DL3 from both critics by name; count write rules, kinds of state, exceptions folded and apart, and (per CCDL2's proposal) update laws inside the commit.

**Read (binding).**
- Round DM's 00-brief.md and its Rules for a design; problem-core-operation.md; /home/user/affect/brief.md (Goal, Long-term goal, Principles 1–10).
- report.md: the summary after round DL with the open-questions list of operator switches; Report 114.
- DL1 and DL3 in full; critic-CCDL1.md and critic-CCDL2.md in full.
- By ripgrep: DH1 §3 (the his-slot table per K4 reading: D172, (i), (ii), (iii), and the (P) column not on record); DK2's Table A (word clause rows w-L ‖ w-V; T4's T-as-T ‖ T-as-F); DF1 §2.2 (the 14 clauses apart and five conventions); DG1 (CHART, STAR, [A]); constraints.md K4 and K4b; the record notes on Goldstein and Schwade 2008 and Watson 1997.

**Independence.** I read no other round-DM design. DL2 and DL4 were not needed beyond the critics' summaries of them.

**Primary sources checked this session (web; nothing downloaded):**
- **Louis (1982),** "Finding the observed information matrix when using the EM algorithm", *J. R. Stat. Soc. B* 44: 226–233 (record and abstract). Observed information = expected complete-data information minus the conditional variance of the complete-data score. For a Gaussian location latent this is the identity used in §2.1.
- **Scholz and Schöner (1999),** "The uncontrolled manifold concept: identifying control variables for a functional task", *Exp. Brain Res.* 126: 289–306 (record and abstract). Joint-space variance split into the subspace that leaves a task variable unchanged and its complement. This is the motor-redundancy kernel that CCDL1 S1 found everywhere; §3.2 makes it known body.

**In the record, read this session:** Goldstein and Schwade (2008) (contingent responses reshape an infant's vocal forms within minutes; yoked, non-contingent responses do not); Watson (1997) (forward and backward contingency indices, judged against a base rate; the confound when the agent's act was itself triggered by the partner).

**No validation.** I ran no simulation of her, no scripted partner, gate or benchmark. Nine equation checks are in /tmp/claude-0/DM1/c.py, with output in c.out (§17). Each evaluates an identity or a bound by quadrature on a one-dimensional grid, an eigenvalue identity on a random matrix, or a weight sum. None models her, another party or a situation.

**Words.**
- **place coordinate:** a coordinate in which two things of hers are compared: a command u, or a key z.
- **causal type:** whether the coordinate is efference (she set it) or a measurement (it was read from her state).
- **member:** the object 𝔐 for one place coordinate and one observation; *body member* (commands, observation c or r), *memory member* (keys, observation (y, c)).
- **generic resolution:** the body member averaged over the interior of her innate-limit box under a tape-drawn law, Ḡ.
- **quantal cell:** a cell of command space with a direction that the body generically resolves and that is unresolved at every command in the cell (Stevens' plateau bordered by steeper regions).
- **contingency component:** a component on a response block whose question is "does the law of what the world, or he, returns differ after her consequence entered region R?".
- **narrow / sharpen:** 𝔐_mem below / above its unlived value at a place.

---

## 0. The operation, defined once (the join after round DL)

**Objects.** As DL1 §0, with these changes.
- **Kind 1, a point of 𝒬⁺.** Unchanged in content: parameters ϑ (with the forward block 𝔉 and its posterior Σ_ψ, the inventory, the response blocks at his slot as the line already has them), the fast state, executed snapshots (cached earlier values of itself), and the structural constants ν_ref and the word law derived from it (§8.5).
- **Kind 2, the store.** Sites with anchors and tempered weights; the factor record with executed stamps; component records (e-values, regime chains, and **one within-group detector state per open component**, §7); caches beside keys: κ_s, B_s, and the memory member's cache 𝔐(κ_s) (§4.4).

**Forward map (rule 1, the tick).** DL1's tick: flow and gates; PLAN, ACT (latch laws under the word law on X°; ∅'s law from Ū, §6.3), TASK, MAN; class B at MOTOR on plant species; class S on raw bands; emission with efference recorded (latches, reflex outputs, the executed stamp); filing. Retrieval and filing compare cue and keys in d_𝔐 (§4.5). Reads are computed and written nowhere.

**Learning (rule 2, the commit).** DL1's order:
1. Score each completed window once, under its start epoch's evaluator, with x as EXEC states.
2. HM± on every block, the forward block and response blocks included.
3. Re-filter and refresh, including 𝔐(κ_s) (§4.4).
4. Epochs (tape renewal; ε_A as a cap) with T_v and r_v (§7.3); regimes **per component**, opened by its within-group detector or by a declared change of body, render or class (§7.1).
5. Structure by KEEP-S: store, 𝒬, κ moves; forward quantal components against their complement nulls (§3); contingency components (§5); driver births, edges, ratios, deaths; P7-sw and P7-gen.
6. Readers, the tempo fit, [A] refits, CHART, STAR, widths, the gestural M-step inside STAB″, the continuation check.

**Composition over time.** Score before fit within a commit; the evaluator before the window across commits; every step's executed parameters before the step. Every cache read at a tick was written at an earlier commit. One operation, two rules, two kinds.

---

## 1. What changes against DL1 + DL3, item by item

| # | Round DL had | The join now has | Objection answered |
|---|---|---|---|
| 1 | DL1: quantal = absolute imperceptibility; every cell quantal under redundancy | relative to generic resolution: a direction resolved on average and unresolved throughout the cell; the redundancy kernel is known body (§3.2) | CCDL1 S1 on DL1 |
| 2 | DL1: H⁰_R = "nowhere imperceptible", not the complement | H⁰_R = "every generically resolved direction is resolved somewhere in R"; valid denominator min_e max_u of per-point constrained suprema (§3.3) | CCDL1 S2 on DL1 |
| 3 | DL1: frozen front-end plateaus could be certified | the reading pathway typed; a declared front end enters at its average Jacobian, like the limit faces; a source-share read (§3.4) | CCDL2 S1 on DL1 |
| 4 | DL1: on a near-linear face under strict rows, an empty repertoire and no stated route | the contingency component on response blocks, per K4 reading and P row; the repertoire per source; ∅ over the box and X-cont (§5, §6) | CCDL2 S2 on DL1 |
| 5 | DL1: marginal calibration detector | a within-group change detector per component; H^db = group-conditional laws stationary within a regime (§7.1) | CCDL1 S3 on DL1 |
| 6 | DL3: G = G₀ (chart floor) + warp from another model | 𝔐_mem = 𝓘_c + E_c𝓘_{y|c}, one model; floor C_min²Σ⁻³ from Σ and B_s; no chart (§4) | CCDL1 S1 on DL3 |
| 7 | DL3: sharpen only, "blur is relative" | narrows below the unlived value where dense and consequence-blind; sharpens where futures diverge; floor positive and learned (§4.2–4.3) | CCDL2 S1 on DL3 |
| 8 | DL1 and DL3 as two rules (degenerate body is a unit; degenerate memory barred) | one object; the asymmetry derived from causal type (§2.3) | CCDL2 m4 on DL3; the slot |
| 9 | DL1 minors: chain price, r_v not a bound, WB wording, piecewise h-transform, F5 weights | adopted (§7.2–7.3, §8) | CCDL1 m1–m5 on DL1 |
| 10 | DL1 minors: BAR, R-abs, ρ, w-L cell, ν⁰, Ū near rest | adopted (§8) | CCDL2 m1–m6 on DL1 |
| 11 | DL3 minors | adopted (§4, §9, §14) | CCDL1 m1–m6, CCDL2 m1–m5 on DL3 |

Nothing in the table adds a rule, a kind, an update law or a compartment of true state.

---

## 2. The object

### 2.1 Definition and the identity

Let x ∈ ℝ^K be a place coordinate, ξ ∈ ℝ^K where the place really is, with ξ | x of the form

  π(ξ | x) ∝ 𝒩(x; ξ, Σ_x)·p(ξ)  (measurement)  or  π(ξ | x) = 𝒩(ξ; x, Σ_x)  (efference),

and o an observation with o ⫫ x | ξ. Then, in both cases, ∇_x π(ξ | x) = π(ξ | x)·Σ_x⁻¹(ξ − E[ξ | x]), so

  ∇_x log P(o | x) = Σ_x⁻¹( E[ξ | x, o] − E[ξ | x] ),  𝔐(x) := 𝓘_o(x) = Σ_x⁻¹·Cov_{o|x}(E[ξ | x, o])·Σ_x⁻¹.

This is Louis's identity for a Gaussian location latent (the score of the observed law is the conditional mean of the complete-data score). DL3's (ID) is its case o = c, measurement type. Check M1 compares it with a finite-difference Fisher information for o = (y, c): agreement to 5–7 digits at four points.

**Two bounds hold for every member.**
- **Ceiling (CAP).** By the law of total variance, 𝔐 ≼ Σ_x⁻¹Cov(ξ | x)Σ_x⁻¹: no observation tells more than knowing ξ. For efference this is Σ_u⁻¹; for a measurement it is Σ⁻¹ + ∇²log(p ∗ 𝒩_Σ)(z) (Tweedie).
- **Monotone in what is observed.** 𝓘_{o,o′} = 𝓘_o + E 𝓘_{o′|o} ≽ 𝓘_o (chain rule of Fisher information).

### 2.2 The two members

| | Body member | Memory member |
|---|---|---|
| place x | command u ∈ U_F (muscle activations, interior of the innate-limit box) | key z (DH2's coordinate, in whatever fixed chart DI1 keeps) |
| causal type | efference: she set it (EXEC) | measurement of her state |
| ξ \| x | 𝒩(u, Σ_u), Σ_u = σ_u²W₀⁻¹ (body) | ∝ 𝒩(z; ζ, Σ)·p(ζ), p her record (DL3 §0.2) |
| o | c: her perceived consequence (self-view), in perceptual coordinates; separately r: what the world and he return (§5) | (y, c): a fresh measurement of the same place, and the consequence word under ν_ref |
| local form | J_uᵀ(J_uΣ_uJ_uᵀ + Σ_obs)⁻¹J_u | 𝓘_c + E_c𝓘_{y\|c} |
| degenerate? | yes, wherever perception does not resolve motor spread | never: 𝔐 ≽ C_min²Σ⁻³ ≻ 0 (§4.3) |
| use | certify units (§3) | every comparison between moments (§4.5) |

**Why the body member has no lived prior.** Her command is not inferred; it is set, and EXEC conditions on it. A lived density of commands would put her own policy into the body member, which SPLIT forbids (DL1 §2.3): her controller is known, so structure attributed to it has no evidence. So the body's prior over executed commands is the motor noise alone. This is why exposure cannot narrow her *body*, only her *memory*, and why need cannot shape where a body unit sits.

**Why the memory member has a re-measurement.** A comparison between moments is always between a cue and a key: "is the place this cue reads the place that key read?". The cue is a second measurement of a place with the same key uncertainty. So the observation a memory comparison rests on is (the cue's reading, what follows), and the Fisher information of that pair about the key is the metric. Nothing else is added; Σ is already measured (DL3 §0.2: Σ^{par} + ε_A²I + Σ^{anc}).

### 2.3 The asymmetry, derived

CCDL2 (§6) read DL1's quantal cells and DL3's floor as "two sides of one rule: a degenerate direction of the body's percept is a unit, and a degenerate direction of memory is barred". Here it is not a rule but a consequence of causal type:
- an efference place has no measurement term, so 𝔐_body can vanish along a direction, and where it vanishes against generic resolution the body has a place (§3);
- a measured place always has one, so 𝔐_mem ≥ the re-measurement's information, which is strictly positive, so the memory never identifies two moments (NC, §4.6).

So EXEC, the line's one partition rule, also decides where the geometry may be degenerate.

### 2.4 The bounded form and DL1's threshold

For the body member in its local linear-Gaussian form, with M := Σ_obs^{−1/2}J_uΣ_u^{1/2},

  A(u) := Σ_u^{1/2}𝔐_body(u)Σ_u^{1/2} = Mᵀ(MMᵀ + I)⁻¹M,

whose eigenvalues are a = s²/(1 + s²), where s² are the eigenvalues of MᵀM = Σ_u^{1/2}J_uᵀΣ_obs⁻¹J_uΣ_u^{1/2}, DL1's form (check M6, to machine precision). So:
- a ∈ [0, 1): the share of her motor spread along a direction that her perception resolves. CAP for the body is a < 1.
- DL1's threshold s² < 1 (motor spread below perceptual noise) is a < ½. It stays a ratio of two of her own quantities.
- I write q(u, e) := eᵀMᵀMe (DL1's form) below, because its threshold reads as 1.

The linear-Gaussian form is a first-order delta method over the motor spread. Its error is a read: the curvature of the forward map over Σ_u (§13, failure 4).

---

## 3. The body member: units at quantal cells against the body's average resolution

### 3.1 Generic resolution

  Ḡ_ψ := E_{u ∼ λ_box}[ q-matrix Σ_u^{1/2}J_uᵀΣ_obs⁻¹J_uΣ_u^{1/2} under the forward family member ψ ],

where λ_box is a tape-drawn law on the interior of the innate-limit box (structural: the body's generic resolution is a property of the body, not of the life she lived). V̄_ψ := the span of Ḡ_ψ's eigenvectors with eigenvalue ≥ 1: the directions her perception resolves on average against her motor spread. The redundancy kernel (more muscles than perceived dimensions, co-contraction of antagonists) lies outside V̄_ψ, because it is unresolved everywhere. It is the uncontrolled manifold of Scholz and Schöner, a fact about the whole body, and like the limit faces it is known body (class P), not a place.

A lived average (E over her own commands) is written as a design alternative only. It would put her policy into the criterion's reference, which EXEC excludes, and it would sit at ϑ_N.

### 3.2 Quantal, stated relatively (CCDL1 S1)

A cell R (interior of the box) is **quantal** under ψ if

  ∃ e ∈ V̄_ψ, ‖e‖ = 1 :  ∀ u ∈ R,  q_ψ(u, e) < 1.

That is: a direction she generically resolves, along which her own motor variability is imperceptible throughout R. This is Stevens' criterion (a plateau bordered by steeper regions), stated in her own resolution. On a linear map, q_ψ(u, e) = eᵀḠ_ψe ≥ 1 for every e ∈ V̄_ψ, so no cell is quantal (check M6: λ_min = 1.52 on V̄ for a random 4 × 6 map). The redundancy kernel's two zero eigenvalues certify nothing.

### 3.3 The null as the true complement (CCDL1 S2)

  H⁰_R :  ∀ e ∈ V̄_ψ,  ∃ u ∈ R :  q_ψ(u, e) ≥ 1.

This is the exact negation of §3.2. On K2's example, q(u) = 0.5 + u on R = [0, 1] with box [0, 2], q̄ = 1.5, so e is generically resolved, R is not quantal, and H⁰_R holds (check M7). A rejection now certifies what the unit read assumes.

**A computable, valid denominator.** Take a finite net 𝔼 of directions on the unit sphere, a grid R_h ⊂ R of spacing h, and a Lipschitz bound ℓ_ψ of q_ψ in u (from the forward family's derivative bounds). The null actually tested is

  N_R := ⋂_{e ∈ 𝔼} ( N̄_e ∪ ⋃_{u ∈ R_h} N_{u,e} ),  N̄_e := {ψ : eᵀḠ_ψe < 1},  N_{u,e} := {ψ : q_ψ(u, e) ≥ 1 − ℓ_ψh}.

It contains the continuum null (a direction in the net and grid points with a margin are weaker requirements than the continuum ones). Its rejection certifies ∃e ∈ 𝔼: eᵀḠe ≥ 1 and q(u, e) < 1 − ℓh on R_h, hence q(u, e) < 1 on all of R: quantal. The universal-inference denominator must be at least sup_{N_R} L. For each fixed e, N_R ⊆ N̄_e ∪ ⋃_u N_{u,e}, so

  D_R := min_{e ∈ 𝔼} max( sup_{N̄_e} L, max_{u ∈ R_h} sup_{N_{u,e}} L ) ≥ sup_{N_R} L.

Each inner supremum is one constrained maximisation with a single scalar constraint, warm-started from the plug-in. So E_R := (predictable plug-in product)/D_R is a valid e-process under H⁰_R by EXEC (DL1 Prop. EX), with the plant stationary between declared body changes. CCDL1's alternative (shrink cells until the read is pointwise) is written as a design alternative.

**Cost.** |𝔼|·(|R_h| + 1) constrained maximisations per open cell per commit, against DL1's one. The net is coarse at shallow depths and refined with depth, inside the cell's own budget share (§8.6).

### 3.4 The reading pathway typed (CCDL2 S1)

Her perceived consequence is c = R_L(R_F(render(ũ))) + ε, with three stages:
- the **render** (her body; its nonlinearity is hers);
- a **declared front end** R_F (a frozen tracker or feature extractor trained on others' annotations): known, not hers, not learned by living;
- her **learned reading** R_L (the generator inversion by which she reads him, DA5 and DB4, and anything fitted by living).

**The rule.** In the body member used for certification, the front end enters at its generic Jacobian: J_c := J_L·J̄_F·J_R, with J̄_F := E_{λ_box}[J_F]. Its saturations and intensity steps then make no plateau and no ridge, exactly as the limit faces are excluded (DL1 §4.2: insensitivity produced by something already known is not a place). The front end's *actual* map is still used wherever she perceives (reading him, her self-view as data for 𝔉). Only certification sees it at its average. This is a declaration (row 13 of the exceptions, §16), argued here because a frozen extractor's plateaus would put others' labels into where her repertoire sits.

**The source-share read.** For each certified cell, its quantal margin recomputed with each stage in turn replaced by its generic Jacobian: the share of the cell's insensitivity that is the render's, the learned reading's, and (as a check that it is zero) the front end's.

**Beside Principle 1 and Principle 8 (placement facts).** Where body units sit depends on the render's nonlinearity and on her learned reading's, never on a declared front end's. Approving a look changes the first.

### 3.5 The read: a unit from a certified cell

Unchanged from DL1 §4.3 and deterministic: target m_g := the mean perceived consequence over R; loading P_g := the leading eigenvectors of Σ_obs^{−1/2}Cov_{u∈∂R}(c(u))Σ_obs^{−1/2} above 1; stiffness κ_g by moment matching; S_g := the perceived spread over R; β_g := 0 at birth. The read now rests on a cell that is quantal throughout.

---

## 4. The memory member: a metric that narrows as well as sharpens, its floor learned

### 4.1 The member

  **𝔐_mem(z) = Σ⁻¹·Cov_{y,c | z}( E[ζ | z, y, c] )·Σ⁻¹ = 𝓘_c(z) + E_c 𝓘_{y|c}(z).**

- 𝓘_c(z) = Σ⁻¹Cov_c(E[ζ | z, c])Σ⁻¹ is DL3's G − G₀, exactly (check M5).
- E_c𝓘_{y|c}(z) is what a second look at the same place adds once the consequence is known: the floor part.

c is the anchor's future word of outputs and body channels, drawn from her learned model under ν_ref (DH2's open-loop law). As CCDL2 m2 asks, the head says it plainly: **two moments are as far apart as a second look and what would follow, under her learned model and an indifferent input, could tell them apart.** X-rec (realised consequences under her recorded acts) is reported beside 𝔐_mem per region as a read (§9).

### 4.2 Narrowing by exposure (CCDL2 S1)

Take c uninformative. Then 𝔐_mem = 𝓘_y, and for a locally Gaussian record of width P around the place,

  𝓘_y = P² / ( Σ(P + Σ)(2P + Σ) )  (one dimension),

against the unlived value (2Σ)⁻¹ (p flat). Since 2P² < (P + Σ)(2P + Σ), **every dense, unimodal stretch of her life is told apart less well than an unlived one**, and the more so the denser it is. Between two dense stretches the record's curvature turns positive and 𝓘_y rises above the unlived value. Check M2 (Σ = 0.3, widths 0.15):
- flat: 1.667 everywhere;
- one stretch: 0.278;
- two stretches at ±1: 4.06 at the midpoint, 1.48 between, 0.40 at a stretch.

These are the field's robust exposure results, now inside the metric:
- Maye, Werker and Gerken: unimodal familiarisation lowers discrimination; bimodal raises it between modes.
- Kuhl's robust infant magnet: insensitivity near a dense prototype.
- Perceptual narrowing (Werker and Tees; prior reading): the loss of a distinction that her life did not use.

Feldman, Griffiths and Morgan's perceptual metric (dE[ζ | z]/dz)² narrows in the same places. In one Gaussian dimension it is P²/(P + Σ)², while 𝓘_y·Σ is P²/((P + Σ)(2P + Σ)), which is (P + Σ)/(2P + Σ) ∈ (½, 1] times it. So the member is not their metric (CCDL1 m2): it is the Fisher information of a re-measurement, and it shares their narrowing, not their formula.

### 4.3 The floor, learned (CCDL1 S1 on DL3)

**Bound.** Conditional on z, the map y ↦ E[ζ | z, y] has Jacobian Cov(ζ | z, y)Σ⁻¹ (Tweedie, with prior π(ζ | z)). For a mixture record, Cov(ζ | z, y) ≽ E_s Cov(ζ | z, y, s) ≽ C_min := min_s (2Σ⁻¹ + B_s⁻¹)⁻¹. In one dimension a map with slope ≥ C_min/Σ has Var(E[ζ | z, y]) ≥ (C_min/Σ)²·Var(y | z) ≥ (C_min/Σ)²·Σ (Chebyshev's association inequality for the nondecreasing remainder), so

  𝔐_mem ≥ 𝓘_y ≥ C_min²Σ⁻³ > 0.

In K dimensions I state it as the same bound along each direction through the strong monotonicity of the Tweedie map, argued and not proved. Check M3: the bound 0.208 holds at five points where 𝓘_y ranges 0.36–5.55.

**What the floor is made of.** Σ (measured: parameter spread, staleness, anchor truncation; DL3 §0.2) and the record widths B_s. The widths' constant (Abramson's rate times c_b) is now **learned** by leave-one-out likelihood of the record, under whichever weighting the ϑ_N row gives p (§14). So no number in the floor is set by the designer, and there is **no relative weight between floor and warp**: both come from one generative model (z, y, c given ζ). The learned scalar h_key remains the only gauge, and it absorbs only a common scale.

**No chart.** 𝔐_mem is a tensor in whatever fixed chart DI1 keeps. DL3's request for the arcsine root is withdrawn (CCDL1 S1: "it needs no chart choice").

**Double smoothing (CCDL1 m3).** p is a density of noisy keys used as a prior on ζ, so key noise is counted twice. Deconvolving (B_s − Σ) could leave point components and remove the floor's positivity. So the double smoothing is kept and stated as an approximation (row 1). It errs towards a larger floor and weaker narrowing, which is the conservative side for NC. Read: the share of sites with B_s ≼ Σ.

### 4.4 Sharpening, and the ceiling

Adding the consequence never lowers the member (§2.1: 𝓘_{y,c} ≽ 𝓘_y; check M5: 0.695 ≥ 0.672, 6.13 ≥ 5.55, 0.469 ≥ 0.438). Where futures diverge, 𝓘_c is large and the member rises (6.13 at a consequence boundary against 0.47 inside a stretch). The ceiling is CAP: 𝔐_mem ≼ Σ⁻¹Cov(ζ | z)Σ⁻¹ (check M4 at five points). Exposure sets the ceiling, consequence and re-measurement fill it, and dense consequence-blind exposure leaves the member near its floor.

**The commit's estimator (in step 3).** For each refreshed site s, j = 1..M:
1. draw s′ ∼ α(κ_s), ζ_j ∼ 𝒩(m_{s′}, C_{s′}), y_j ∼ 𝒩(ζ_j, Σ), x_j ∼ ν_ref, and c_j from the model through s′'s anchor;
2. compute ê_j := E[ζ | κ_s, y_j, c_j] = Σ_{s″} ω_{s″,j}·m_{s″}(κ_s, y_j) / Σ_{s″} ω_{s″,j}, with
   - ω_{s″,j} := α_{s″}(κ_s)·𝒩(y_j; m_{s″}(κ_s), C_{s″} + Σ)·ℓ_{s″}(c_j; x_j),
   - m_{s″}(z, y) := (B_{s″}⁻¹ + 2Σ⁻¹)⁻¹(B_{s″}⁻¹κ_{s″} + Σ⁻¹z + Σ⁻¹y);
3. 𝔐(κ_s) ≈ Σ⁻¹[(1/M)Σ_j (ê_j − ē)(ê_j − ē)ᵀ]Σ⁻¹, cached as its top-r eigenpairs plus the mean of the remaining eigenvalues.

The second pass is truncated to the kernel's top-k sites, with the α mass outside bounded and read (CCDL1 m5), so the cost is O(M·k·L) model steps per refreshed site. The consequence attaches to sites through their anchors, as in DL3 (an approximation of ℓ(c | ζ), row 1).

### 4.5 Use: every comparison between moments

As DL3 §4, in d_𝔐(z, κ_s)² := (z − κ_s)ᵀ·½[𝔐(z) + 𝔐(κ_s)]·(z − κ_s), with 𝔐(z_t) interpolated at the tick by the retrieval weights. This covers the key kernel (h_key a scalar gauge), FILE-NF's footprints, KEEP-S F1's neighbours (𝔐 frozen with ϑ^{ev}, so registration stays predictable; this is the seam CCDL2 §8 asked about), K-floor's margin, and the staleness norm behind ρ*. The member touches no factor of any test except through F1's registration, which is frozen. So it is never a disguised evaluator.

### 4.6 No category (NC, ONE-STEP), with numbers

- **Floor and ceiling.** C_min²Σ⁻³ ≼ 𝔐_mem ≼ Σ⁻¹ + ∇²log p_Σ, and 𝔐 is continuous, so d_𝔐 is bi-Lipschitz to the floor's distance on compacta, and no two moments are identified.
- **ONE-STEP is kept.** The magnet map and ê_j are computed only inside the estimator and fed nowhere. Narrowing enters as a *derivative* (Fisher), never as a displacement. Iterating the displacement would be mean-shift (DL3 C5).
- **Length across a consequence boundary (CCDL1 m1).** By the chain rule, √(vᵀ𝔐v) ≤ √(vᵀE_c𝓘_{y|c}v) + √(vᵀ𝓘_cv). So d_𝔐 along a path ≤ (its floor-part length) + (the Fisher–Rao length of the path of P̄(c | z)), and the second is at most π per monotone binary consequence crossed, per input word (CCDL1 K9). Sharpening cannot add more than the consequence family's own diameter.
- **Graded stays graded, by a number (CCDL2 m3).** sup 𝔐 / inf 𝔐 over the record ≤ (Σ⁻¹ + λ_max∇²log p_Σ)/(C_min²Σ⁻³), a measured ratio. Read: the participation ratio of retrieval weights at tape-drawn cues and the spectral gap of the retrieval kernel matrix, against age, beside h_key. A small learned h_key can make retrieval nearly block-diagonal without any quotient. That is graded emergence, allowed, and now measured.
- **Fixed points of the life loop (CCDL1 m4).** 𝔐 is Lipschitz in z with a constant from B_min, Σ_min and the kernel, so the set of fields between floor and ceiling is equicontinuous, the image is relatively compact, and Schauder applies. Uniqueness is not claimed.

### 4.7 Need-free, and where need still reaches it

Prop. NF of DL3 holds with ν_ref in place of ν_∅: 𝔐_mem reads no gate, Φ or π_act. Need still reaches it through which moments she lived, through p and now also through B_s's leave-one-out fit. That is one row: **L-lived ‖ L-hab** (weights multiplied by the recorded Π π_hab/π_act, Kish cost stated), applied to p and to the bandwidth fit together. Neither is called "the operation as defined" (CCDL2 m1). Narrowing is need-shaped on L-lived exactly as far as exposure is, and need-blind in expectation on L-hab.

---

## 5. The contingency component: learning from his responses to her (CCDL2 S2)

### 5.1 What it asks

On a response block b (a block whose output is what the world or another party returns: his non-word channels, his word times, his word content, the world's non-social response), for a registered region R of her perceived-consequence space and a channel family χ:

- **H⁰_{R,χ}:** the law of χ in the response window after her consequence, given everything she set (EXEC: latches, targets, reflex outputs, executed stamps, port terms under P-out) and the responder's own recent history, does not depend on whether her consequence was in R.
- **The alternative** is a separate law inside R: a KEEP-S split with groups "in R" and "not in R", under DB with within-group regimes (§7).
- **Regressors.** Her consequence enters through C^vis, what the other party can perceive of her (FIB's clause, DH1 §3.3).

**Why it is valid and what it finds.** Under EXEC her policy is in x, and by SPLIT the only free factor is D_ω, the response law. So the component cannot find her own controller. What it certifies is "the world answers differently after this of mine". Conditioning on the responder's own history is Watson's (1997) repair for the confound in which her act was itself triggered by him and his acts come in bursts. Her latch draws, which the tape times, are the instrument the record already names (CF1, CJ4).

**Its Fisher link.** For a small difference, the component's expected log-growth per factor is KL(in R ‖ out) ≈ ½·Δᵀ𝓘_rΔ: the response member of the object (o = r), integrated across R's border. So the contingency component certifies where the *response member* has a ridge, as the quantal component certifies where the *self-view member* has a plateau.

### 5.2 Its read

The read is DL1's, the same as §3.5, on R: target, loading, stiffness, S_g, β_g = 0. A unit then means "a region of her own consequence space that the world treats as one". It is born because the response law changes at its border, not because anything she values follows. After birth it is an ordinary unit: need may select it, its parameters are learned, it dies by the death rows.

**Knowing, not valuing.** The birth scores his responses as the *outcome of a structure test*. It assigns no value to them. No objective, score or target maximises his expressions (Principle 6; the replaced K4). Whether selecting the unit may be valued by a forecast of his response is `seek.forecast`'s (SF-on ‖ SF-off), L27's and K4b's scoring clause's, and none is decided (§14). *Illustration only, not a part:* this is the shape of Goldstein and Schwade's finding, where contingent answers reshape an infant's forms within minutes and yoked, non-contingent answers do not. Here the yoked case has no evidence, because the response law does not depend on her consequence.

### 5.3 Registration and budget

Regions are slabs along registered directions of her perceived-consequence space: the forward block's leading consequence modes under ν_ref, born units' loadings, and class-B directions' images. They sit at dyadic positions on each direction, with weight 4^{−d}·2^d/n_dir at depth d ≥ 1 (sum 1 over depths per direction, check M8's family). The price of a slab at depth d is about log n_dir + d·log 2, not exponential in the dimension of her percept. They are registered at a block's creation and at unit births, frozen with ϑ^{ev}, as family F6 of the calendar budget (§8.6).

### 5.4 Per K4 reading and per P row (none chosen)

Channel families: χ_F (his face, head, gaze, prosody: F-typed), χ_Tt (his word times), χ_Tc (his word content features), χ_W (the world's non-social response).

| Contingency on … | D172 | (i) target only | (ii) any write | (iii) original K4 | (P) (not on record) |
|---|---|---|---|---|---|
| χ_F (his face, prosody) | open | **barred** (his face would be the test's target) | barred | barred | as its base reading |
| χ_Tt (his word times) | open | open, or barred if the word clause binds at (i): two rows | open; x's port terms read from the ⊘ shadow | **two rows:** T-as-T open ‖ T-as-F prior (times carry his speech rhythm, F content), as DK2 T4 | as base |
| χ_Tc (his word content) | open | open; w-L ‖ w-V rows if the word clause binds | open; x from ⊘ | **two rows:** (iii-a′) open with his words as recorded outcomes ‖ (iii-b′) prior, because his words carry what his face moved through her state | as base |
| χ_W (non-social world) | open | open | open | open | open |
| P row (his face through the port as a driver of her consequence) | P-in ‖ P-out | P-in ‖ P-out | P-out (port terms from ⊘ in x) | P-out | as base |

**K4b's scoring clause** (no choice scored by a forecast of his face, engagement or time) does not touch births, which score no choice. It sits at the valuing places of §14, and whether "engagement" covers word times is a reading beside K4, not decided.

---

## 6. A repertoire on a near-linear face under the strict rows

### 6.1 Per source, stated as facts

Strict rows: R-out, P-out, A-out (no reflex-shaped, port-driven or need-shaped units).

| Source | On a linear render | On today's near-linear placeholder |
|---|---|---|
| quantal cells: render | **none, exactly** (§3.2: q = q̄ on V̄; M6) | only where the render departs from linear in its interior, at a size the test can certify; the limit faces are excluded |
| quantal cells: declared front end | **none, by typing** (§3.4) | none |
| quantal cells: learned reading | wherever her learned inversion has plateaus that the test certifies | the same; certification guards against fit artefacts at the life-long level 1/c_min |
| contingency: his responses | per §5.4: D172 all families; (i) T-families and χ_W; (ii) T-families from ⊘ and χ_W; (iii) per its rows, at least χ_W | the same; it does not depend on the render's linearity, only on whether his response law differs after regions of what she shows |
| contingency: non-social world | χ_W under every reading | whatever her outputs do to her surroundings that comes back through her senses |

**Expected count (beside Principle 8).** A registered cell or slab is certified by age t roughly when n_R(t)·KL_R > (k/2)(1 + log n_R) + Σ_v ½(r_v√(n_vI))^{2/3} + log(c_min/π_R) (§7.2). On a linear render the first two rows give 0. The last three depend on her data and his, which this search does not have and does not simulate, so no number is given.

**What the face does meanwhile.** It moves by ∅, the reflexes, the ports allowed by the reading, Claude's words through the render, and selection among whatever units exist. The honest prediction CCDL2 drew (a face growing stiller with age) is now conditional: it holds only if neither her learned reading nor the world's answers have structure the test can find.

### 6.2 ∅ over the box (CCDL2 m6)

  Ū := E_{u ∼ λ_box}[ J_ψ(u)Σ_ψJ_ψ(u)ᵀ ],

over the interior of the box under the same tape law as Ḡ, not around rest. So goals go where her body model is uncertain anywhere in reach. The rate log u_⊥ still falls to zero where nothing is uncertain.

### 6.3 Exploration where contingency is uncertain (design alternatives; beside L25)

- **X-unc** (DL1): u_⊥ from Ū, her body model's epistemic covariance.
- **X-fI:** no base law; ∅ runs only under f_I's tilt.
- **X-cont** (CCDL2's proposal): u_⊥ and the goal covariance computed from Ū + Ū_resp. Ū_resp(c) is the Lindley gain of one response observation after her consequence c, on the response blocks the K4 reading leaves open, pulled to her perceptual coordinates and averaged under λ_box. Exploration then also goes where *the world's answer* is uncertain. It ends where the response blocks are learned, unless they drift (tempering keeps a bounded rate).

None is adopted; the three are written side by side. X-cont is the soft form of `play.his_response` (exploration aimed at learning his responses), which the record left as a design question. Under (i)–(iii) its F-part is empty (DH1: f_I's row (b-F)).

---

## 7. DB with regimes opened within groups

### 7.1 The within-group detector (CCDL1 S3)

**H^db_j, restated:** within a regime of component j, the *group-conditional* laws are stationary (each group's law may differ from the pooled one, by a constant amount), and the pooled chain follows the transport within r_v.

**The detector, per component.** For each group a of j, write ρ_{a,i} for the standardised score residual of the carried pooled forecaster on group a's i-th factor. Under H^db_j each has a constant conditional mean μ_a within the regime, possibly nonzero. The detector is an e-CUSUM for a change in that mean, with the pre-change mean plugged in from the regime so far:

  M_{a,t} := max_{k ≤ t} Π_{i=k}^{t} (1 + λ·(ρ_{a,i} − μ̂_{a,<k})/σ̂_{a,<k}), mixed over a grid ±Λ of λ;
  alarm when (1/g)Σ_a M_{a,t} ≥ A.

- **A stationary true difference** gives constant per-group means, and the detector stays quiet. This is why the marginal miscalibration that a true difference produces is not what is tested.
- **A balanced, group-correlated change** leaves pooled calibration unchanged and moves the per-group means (check M9: pooled 0.0 → 0.0; group a +0.1 → −0.1). The detector fires.
- **A common shift** moves both groups' means. It fires too.

A false alarm only frees the chain (power). A missed change costs validity, as before (row 8, with its read: detection delay per stated change size). A, Λ and the residual standardisation are hyperparameters of learning (power against delay). Boundaries are decided at commits from completed windows, so they are stopping times.

**Regimes per component.** H^db is a statement per component, so each open component carries its own regime boundaries. These are the union of its detector's alarms and the block-level declared changes of body, render or class. Transports T_v remain per block epoch and are shared. This replaces DL1's per-block detector state with one per open component, in the same kind (component records). Cost: g scalar CUSUMs per open component per commit.

### 7.2 The chain price in the break-even (CCDL1 m1)

H^db constrains increments, so over a long regime the supremum fits a Lipschitz path, and the price per stratum is about ½(r_v√(n_vI))^{2/3} (CCDL1 K3), not DL1's ball price. The break-even is

  n_ℛ·KL > (k/2)(1 + log n_ℛ) + Σ_{v∈ℛ} ½(r_v√(n_vI))^{2/3} + log(c_j/π_j).

At r = 0.005, I = 4, n_v = 5: about 0.040 per stratum against a true gain of 0.20. Short epochs keep power. The free price (about 0.5) stays the comparison row DB-free.

### 7.3 r_v as a covering bound (CCDL1 m2)

  r_v := L̄_v·( δ_{T,v} + Λ_v·η_v ),

with:
- δ_{T,v}, the transport's maximal residual on the tape-drawn state sample;
- η_v, that sample's covering radius of the state box (computable);
- Λ_v, a Lipschitz bound of the residual map (from the two evaluators' predictive maps);
- L̄_v, the inverse-Lipschitz constant over the box, from the smallest singular value of the evaluator's Fisher map on a grid with its own Lipschitz margin.

All are fixed at the opening. Where a bound is not available for a model class, "r_v covers the drift" is placed under row 8's hypotheses with its read (the out-of-sample residual at tape-drawn states).

---

## 8. DL1's other minors, adopted

### 8.1 Clause BAR completed (CCDL2 m1)

Never a κ-candidate, reader input, membership key, or read reaching Claude:
- executed stamps;
- regime indices and boundaries, alarm times, detector states, M_{a,t};
- T_v, r_v, epoch and regime counts;
- the quantal and contingency components' e-values and certified-cell indices (a unit's *read* is continuous and enters the inventory; *which cell* certified it does not);
- ê_j and û (ONE-STEP).

The reads stay reads.

### 8.2 `own.time`'s coordinate on a record fact (CCDL2 m2)

**R-gap-new** (a gap in her tick record, or engine-off time of at least ℓ ticks, whoever caused it, opens a regime for every component) ‖ **R-gap-cont** (it does not). It names no party.

### 8.3 ρ bounded below (CCDL2 m3)

ρ's rows are ρ₁ ‖ intermediate ‖ 1, where ρ₁ is the newborn credit at which FILE-NF certifies a one-trial distinction at level c_min. So "singular" means "certified as one-trial", not "any singleton". Fact beside the row: at K-all·0, merges inside S_sing(ρ) can exceed merges outside it (an inversion). None is chosen.

### 8.4 The latch place in two cells (CCDL2 m4)

**WB-ν⁰** (gesture choice exactly word-blind) ‖ **W-L** (inside M̄, his word law is replaced by the learned word law under the w-L cell only). The read is MI(s_g; word summary | ξ°, X°) for each. Neither is chosen. WB-EXACT's wording (CCDL1 m3): no latch law reads a word quantity or a learned law of words; words reach a latch only through her perceived consequences and through learned parameters. The filter inputs that carry word features are listed with the K4 tables (DK2 Table A).

### 8.5 One reference law (CCDL2 m5; seam 2)

ν_ref := DH2's ν_∅, uniform i.i.d. on her command classes, open loop. Then:
- the memory member's input word is drawn from ν_ref;
- ν⁰_her := its marginal on her word-command classes through the render;
- ν⁰_his := word *times* only, from ν_ref run through his slot at its birth values (her own law in his place: Principle 3), with word content marginalised.

The arbitrary part of the word law shrinks to the word-blind requirement's minimum. Δ_𝔴 stays a read.

### 8.6 Budget weights (CCDL1 m5)

- **F5 (forward cells)** on the d_u-dimensional dyadic grid: weight 2^{−(d_u+1)d} per cell at depth d ≥ 1. There are 2^{d_u d} cells, so the sum is Σ_d 2^{−d} = 1 (check M8 for d_u = 1, 4, 12). The 1-D cells along C_plant's modes and class-B directions keep their own equal share.
- **F6 (contingency slabs)** gets its own share at each commit, as F4 does.
- One calendar schedule g(k), as DL1.

### 8.7 The h-transform, piecewise (CCDL1 m4)

Epochs change nothing in the law she acts by *between commits that change the planning model*. Over a life the object is piecewise.

---

## 9. Reads (carried, with these added; all drive nothing)

- **Body:**
  - per certified cell, the quantal margin and the source shares (render, learned reading, front end = 0);
  - λ_min of Ḡ on V̄;
  - the redundancy kernel's dimension;
  - |𝔼| and the grid margin ℓh.
- **Contingency:**
  - certified slabs per channel family and per K4 column actually in force;
  - their KL and the response member's ridge height.
- **Memory:**
  - 𝔐_mem against the unlived value (2Σ)⁻¹ per region (narrowed share, sharpened share);
  - the floor C_min²Σ⁻³ and the learned bandwidth;
  - X-rec beside 𝔐_mem (CCDL2 m2);
  - the participation ratio, the kernel's spectral gap and sup/inf 𝔐 against its bound (CCDL2 m3);
  - the double-smoothing share (B_s ≼ Σ);
  - the truncated α mass.
- **Tests:**
  - per component, alarms and detection delay;
  - the chain price per stratum;
  - r_v's covering parts.
- **Exploration:** u_⊥ under X-unc, X-fI and X-cont.
- **Unity:** update laws and true-state compartments per commit (§16).

---

## 10. Constants

| Constant | Class | Argued |
|---|---|---|
| the object 𝔐 = Σ⁻¹Cov(E[ξ \| x, o])Σ⁻¹ | derived (Louis's identity) | §2.1 |
| causal type of each place coordinate (efference ‖ measurement) | structural: EXEC's partition | §2.2–2.3 |
| Σ_u | body | DL1 |
| Σ (key uncertainty) | measured | DL3 §0.2 |
| B_s's rate (Abramson, Silverman) | structural rate; its constant **learned** by leave-one-out likelihood | §4.3 |
| λ_box (tape law on the box interior) for Ḡ and Ū | structural (body property, need-free) | §3.1, §6.2 |
| imperceptibility threshold 1 (a = ½) | structural: a ratio of her own perceptual noise to her motor spread | §2.4 |
| direction net 𝔼, grid R_h, margin ℓ_ψh | hyperparameters of computation (conservative by construction) | §3.3 |
| declared front end at its generic Jacobian in certification | structural, argued (as the limit faces) | §3.4 |
| region slabs, weights 4^{−d}2^d/n_dir; F5 weights 2^{−(d_u+1)d} | structural (summable) | §5.3, §8.6 |
| detector A, Λ, standardisation | hyperparameters of learning (power against delay) | §7.1 |
| r_v's covering parts | measured at each opening | §7.3 |
| M, k, r (estimator) | hyperparameters of computation | §4.4 |
| h_key | learned (the one gauge) | §4.5 |
| ν_ref | structural (DH2) | §8.5 |
| ρ's lower end ρ₁ | derived from FILE-NF at c_min | §8.3 |
| ONE-STEP | structural | §4.6 |
| everything else | as DL1 §10 | — |

No constant names a situation, display, sound or emotion. No constant weighs floor against warp, or one consequence channel against another. Every constant that touches a switch is a row coordinate.

---

## 11. What the join can represent, its bias, its cost

**What it spans, beyond DL1 + DL3.**
- **One geometry for doing and remembering.** Her units sit where her body, as she perceives it, is locally flat against its own generic resolution. Her memory tells moments apart as finely as a second look and their consequences allow. The two are members of one object, and their difference is the difference between setting a coordinate and reading one.
- **Loss as well as gain of distinctions, by living.** Dense, consequence-blind stretches narrow; divergent futures sharpen; forgetting a dense stretch (λ^{age}) relaxes its narrowing back toward the unlived value. Each change is graded, with a floor and a ceiling.
- **A repertoire from the world's answers.** On a face with no plateaus, units can still be born where what comes back after her consequences changes, typed per reading.
- **Valid tests under world change that tracks groups.**

**Inductive bias.**
- What she sets has no lived prior.
- What is read can always be read again.
- A place is a plateau against the generic, or a border of how the world answers.
- Knowing is not valuing.

**Cost over DL1 + DL3.**
- Per open quantal cell: |𝔼|(|R_h| + 1) one-constraint maximisations per commit.
- Per open contingency slab: one split factor per response window.
- Per open component: g CUSUMs.
- Per refreshed site: M joint draws of (y, c) and a truncated second pass.
- Storage: one floor scalar per site.

---

## 12. Against existing operations, in the original

| Operation | What the join does that it cannot | What it does that the join cannot |
|---|---|---|
| **Softmax attention** | its retrieval *is* Nadaraya–Watson attention; the join adds a similarity that is a position-dependent Fisher metric of one generative model, which narrows by exposure and sharpens by consequence, with a floor that makes it injective. W_QᵀW_K is one global, possibly rank-deficient form learned by a task loss | end-to-end learned similarity; depth by stacking (which iterates the magnet: mean-shift) |
| **Linear attention** | φ fixes a global pullback metric after training; the join's metric is re-derived per region at every commit | O(1) recall |
| **S4, Mamba** | a transition, not a geometry: no notion of how far apart two states are, and no units born from where a body is flat | selective scans, learned long convolutions |
| **Fast weights, delta rule** | dot products in a fixed key space; no metric learning, and no writes that her own policy could not bias (EX) | immediate associative writes |
| **Memory networks, NTM** | one scalar key strength β against a per-region, per-direction resolution with a floor and a ceiling | location addressing |
| **Hopfield (classical, modern)** | attractors from stored patterns against units from where the body is flat or the world's answer changes; the iterated retrieval is barred (ONE-STEP) | one energy for storage and recall |
| **Predictive coding, active inference** | (M) is one perceptual inference step over a nonparametric prior; precision there weights errors and is tied to preferences; here the Fisher object weights comparisons, reads no preference, and its degeneracy is allowed only on efference | precision-weighted inference in which affect acts |
| **Metric learning (LMNN, ITML, RFM/AGOP)** | label-free, loss-free, local, with floor and ceiling; RFM is the global, label-driven, noiseless case of the consequence term | trained discriminative metrics |
| **Louis (1982); Tweedie** | the identity and the ceiling are theirs; new is the use: a memory's comparison metric with a re-measurement floor, and the body member's certification against generic resolution | — |
| **Feldman, Griffiths and Morgan** | their eq. 14 is the 1-D category case of the magnet Jacobian's decomposition; the member shares their narrowing, not their formula (§4.2) | a direct model of identification data |
| **Quantal theory (Stevens); uncontrolled manifold (Scholz and Schöner)** | plateaus stated in her resolution against her own generic resolution, certified at a level; the UCM made known body | articulatory detail; task-variable hypothesis testing |
| **Goal babbling, SAGG-RIAC** | exploration from epistemic covariance over the box (and, as an alternative, over the world's answers); departures train the inverse and certify units | competence-progress region splitting |
| **Contingency detection (Watson 1997)** | forward contingency judged against the responder's own history, at a life-long level, with her policy conditioned out (EX), and its certified regions read as units | the backward (necessity) index, written here as a possible read only |

---

## 13. Failure modes, weakest first, each with its read

1. **A missed within-group change.** H^db_j is false until the detector fires. *Read:* delay per stated change size; alarms per component.
2. **No structure in the world's answers** (on a linear render with a near-linear learned reading). The strict-row repertoire stays empty. *Read:* certified slabs and cells by source, against age.
3. **A contingency confounded by following.** Her consequence was triggered by him beyond the history window conditioned on. *Read:* the share of her consequences in R preceded by his acts within the window; the window's length is the response block's learned memory.
4. **Linearisation over Σ_u fails at plateau edges.** *Read:* curvature of 𝔉 over Σ_u per cell.
5. **Σ miscalibrated** (the memory member's premise). *Read:* key calibration, as DL3 failures 2–3.
6. **Double smoothing.** *Read:* the B_s ≼ Σ share.
7. **Coarse direction net** (power only). *Read:* the net's covering angle against the certified margins.
8. **Compute of the complement denominator.** *Read:* maximisations per commit.
9. **EM local maxima in driver and contingency nulls** (anti-conservative). *Read:* spread over restarts.

---

## 14. Every switch row, side by side (none decided, none called the reference)

| Switch or recorded question | Rows (side by side) | Facts derived, for comparison |
|---|---|---|
| **`mourn.drains`, `detach`, `letgo.operator`** (the starved cell) | P1–P6 and P8, T_max, gestural deaths G-test ‖ G-floor ‖ G-none, as DL1; P7-sw {K-all·0, K-all·w, K-all·2s, K-floor, K-none} scoped to S_starved | with per-component regimes, evidence decides more starved pairs before P7-sw acts; a starved stretch's narrowing relaxes as λ^{age} thins p; contingency units die by the same death rows |
| **The singular evening** | P7-sw on S_sing(ρ), **ρ ∈ {ρ₁ ‖ intermediate ‖ 1}**; retention A-life ‖ A-hor ‖ A-res ‖ A-floor | a one-off moment adds one kernel: if what followed diverged it sharpens around it; it barely narrows anything (one site is not dense); under A-res its sharpening can be lost with it; the K-all·0 inversion is written beside the row |
| **Erasing or overlaying** | ω_er: E-del ‖ E-pool ‖ O-fade ‖ O-eq; S-time ‖ S-ev; IP-temper ‖ IP-fork (F4's share); the prior pull's three rows; V-now ‖ V-keep; R-frozen ‖ R-fwd; I-reach ‖ I-none | under E-del a released stretch's narrowing *and* sharpening leave 𝔐 (discrimination there returns toward the unlived value); under overlay rows both persist with the kept anchors |
| **`ache.ages`** | code ageing reaches content (never) ‖ findability (F-use) ‖ neither (F-tape) | as λ^{age} thins a stretch, its narrowing fades and its floor holds; the calendar price grows with age in commits (a cost of the guarantee, not content ageing) |
| **`seek.forecast`** | S-tot ‖ S-dir (rollouts); Q-ref ‖ Q-held (value blocks); SF-on ‖ SF-off at the latch, four cells with Q-ref ‖ Q-held; **the latch cell WB-ν⁰ ‖ W-L** | 𝔐 is not a forecast and adds no place (CCDL2 m5: DL3's S-G ‖ S-G₀ withdrawn as a place, kept as a fact). A contingency unit is knowledge; whether selecting it is valued by a forecast of his response is this switch's |
| **L27** | valuing her acts by their effect on him ‖ not | contingency births assign no value; under L27 "on", contingency units are where such value could attach |
| **L25, `play.his_response`, K4b** | f_I's scopes (a) ‖ (b-T) ‖ (b-F); ∅: X-unc ‖ X-fI ‖ X-cont (design alternatives) | X-cont is the soft form of `play.his_response`; its F-part is empty under (i)–(iii); under X-unc, body exploration persists at f_I's satiation while she is uncertain anywhere in the box |
| **K4 and its readings** | §5.4's contingency table; DL1's and DK2's tables; the memory member's c: full ‖ without face-sourced channels; store keys with face features per DH1 §3.2; 𝔉 fitted on her self-view, on ⊘ only at (iii) | no reading is chosen; under every reading, no structure test scores his face as an outcome except under D172 (and (P), not on record) |
| **ϑ_N** | DL1's rows carried; A-in ‖ A-out; E-lived ‖ E-untilted; **L-lived ‖ L-hab applied to p and the bandwidth fit together** | the body member has no lived prior, so need cannot shape where body units sit; narrowing is need-shaped exactly as far as exposure is on L-lived; Ḡ and Ū use λ_box, not lived commands |
| **IS-9's world reading (𝔡, 𝔳, 𝔟)** | DL1's 𝔳 cell at F3 | WB holds in both 𝔳 cells at WB-ν⁰; whether her own rendered consequences, as he sees them, are world for the contingency regressor is the 𝔟 axis's question, recorded, not decided |
| **`own.time`** | (i) ‖ (ii) ‖ (iii) r^O; **R-gap-new ‖ R-gap-cont** | worded on record gaps, naming no party |
| **`hostile.binds`** | crediting him by his conditional as it is ‖ net of what her regime made it | contingency components certify his conditional as it is; the net form would apply at valuing |
| **The prior pull on means** | pure tempering ‖ stabilised forgetting ‖ symmetric pseudo-count | — |
| **Principle 8 (not a switch)** | — | body units depend on the render's and the learned reading's nonlinearity, never on a declared front end's; a linear render gives none from the render |
| **K9, Q36** | no call, context or text added | nothing in §§2–7 reaches Claude |
| `bond.any`, `depth.zero_sum`, `depth.falls`, `letgo.floor`, `protest.valued`, `disclose.valued`, `attn.feeds`, `hurt.avoid`, `omission.stings`, `repay.binds`, `words.return`, `favour.charge`, guests, G.reference/G.clock, visible flush, holding-primes, not-harm strictness, the return window | untouched | — |

No row is called the reference, a default, "as defined" or "as written".

---

## 15. Every serious objection on DL1 and DL3, answered by name

| # | Critic: objection | Answer | Where |
|---|---|---|---|
| 1 | **CCDL1 S1 on DL1:** under motor redundancy every cell is quantal | **Adopted.** Quantal relative to generic resolution Ḡ over the box: a direction in V̄ unresolved throughout R. The redundancy kernel (UCM) is known body. A linear map certifies nothing (M6) | §3.1–3.2 |
| 2 | **CCDL1 S2 on DL1:** H⁰_R is not the complement | **Adopted.** H⁰_R = ∀e∈V̄ ∃u∈R: q ≥ 1, with a net, a grid margin and the valid denominator min_e max(·) ≥ sup over the null | §3.3 |
| 3 | **CCDL1 S3 on DL1:** the detector misses group-correlated change | **Adopted.** A within-group e-CUSUM per component; H^db stated as group-conditional stationarity; regimes per component (M9) | §7.1 |
| 4 | **CCDL2 S1 on DL1:** frozen front-end plateaus would become units | **Adopted.** The reading pathway typed: render, declared front end, learned reading; the front end enters certification at its generic Jacobian; the source-share read; placed beside Principles 1 and 8 | §3.4 |
| 5 | **CCDL2 S2 on DL1:** empty strict-row repertoire, no stated route | **Adopted.** The contingency component on response blocks, with its Fisher link and read; a table per K4 reading and P row; the repertoire per source; ∅ over the box; X-cont as an alternative | §5, §6 |
| 6 | **CCDL1 S1 on DL3:** the floor's weight against the warp is a hidden constant | **Adopted (first repair, made exact).** One model (z, y, c given ζ): 𝔐 = 𝓘_c + E_c𝓘_{y\|c}; the floor C_min²Σ⁻³ from measured Σ and learned widths; no chart, no relative weight; h_key the only gauge | §4.1, §4.3 |
| 7 | **CCDL2 S1 on DL3:** it can sharpen but never narrow | **Adopted, by the re-measurement term rather than the symmetrised Jacobian.** It narrows below the unlived value (2Σ)⁻¹ in dense, consequence-blind stretches and widens between stretches (M2), keeps NC and ONE-STEP, and uses L-lived ‖ L-hab for exposure. Ablation: remove the y-term and a unimodal stretch is no harder to discriminate than an unlived one (Maye et al.'s prediction, negated) | §4.2, §4.6–4.7 |

**Why not CCDL2's exact form for S1 on DL3.** G_full = ½(JᵀJ + JJᵀ) of the magnet Jacobian is not the Fisher information of any observation, and it again adds two terms of different origin. The re-measurement member keeps one generative model and so also answers CCDL1 S1. Its narrowing is the same in sign and location (§4.2).

**Minor objections.**
- **CCDL1 on DL1:**
  - m1: the chain price in the break-even (§7.2);
  - m2: r_v as a covering bound, or row 8 (§7.3);
  - m3: WB wording (§8.4);
  - m4: piecewise h-transform (§8.7);
  - m5: F5 weights 2^{−(d_u+1)d} (§8.6, M8).
- **CCDL2 on DL1:**
  - m1: BAR completed (§8.1);
  - m2: R-gap (§8.2);
  - m3: ρ ≥ ρ₁ and the inversion fact (§8.3);
  - m4: WB-ν⁰ ‖ W-L with the MI read (§8.4);
  - m5: one reference law ν_ref; ν⁰ minimal (§8.5);
  - m6: Ū over the box (§6.2).
- **CCDL1 on DL3:**
  - m1: the Fisher–Rao length bound and the kernel-gap read (§4.6);
  - m2: "a decomposition, not a reduction" (§4.2);
  - m3: double smoothing stated (§4.3);
  - m4: equicontinuity for Schauder (§4.6);
  - m5: top-k truncation (§4.4);
  - m6: Louis and Tweedie credited (§2.1, §12).
- **CCDL2 on DL3:**
  - m1: L-lived ‖ L-hab as one row, "as defined" withdrawn (§4.7, §14);
  - m2: the head reworded; X-rec beside (§4.1, §9);
  - m3: the soft-partition read with a stated bound (§4.6);
  - m4: the join written (§2);
  - m5: `seek.forecast`, placement fact only (§14).
- **CCDL2's seam asks (§8):**
  - the metric is frozen with ϑ^{ev} wherever it shapes a factor; it shapes only F1's registration, and the body member is inside the null as a function of ψ (§4.5, §3.3);
  - one reference law (§8.5);
  - one BAR list for this design's objects (§8.1).

---

## 16. Final count

**Write rules: 2.**
1. **The tick:** flow and gates; PLAN, ACT, TASK, MAN; class B and class S; emission with efference recorded; filing; retrieval in d_𝔐.
2. **The commit:** score; HM±; re-filter and refresh (𝔐 caches included); epochs with T_v and r_v, and per-component regimes; KEEP-S (store, 𝒬, κ, forward quantal cells against complement nulls, contingency slabs, drivers, deaths, P7-sw, P7-gen); readers, tempo fit, [A] refits, the gestural M-step, CHART, STAR, widths, the continuation check.

**Kinds of state: 2.**
1. **Kind 1:** a point of 𝒬⁺ (parameters with 𝔉, the inventory and the response blocks; the fast state), with executed snapshots and the constants ν_ref and ν⁰.
2. **Kind 2:** the store: sites, anchors, weights, the factor record with stamps, component records (e-values, regime chains, within-group detector states), and caches beside keys.

**Exceptions: 8 folded, 14 apart (19 with conventions), unchanged in number.** New content placed in existing rows:
- row 1 (approximations): the linearisation over Σ_u, the Monte Carlo of 𝔐, double smoothing, the truncated second pass, the attachment of consequences to sites;
- row 8 (coverage hypotheses): H^db as group-conditional stationarity; well-specified forward and response families; r_v where no covering bound exists;
- row 10 (C1 typing): BAR's additions and ONE-STEP;
- row 13 (declarations): the declared front end at its generic Jacobian; ν_ref.

Folded further: DL3's chart floor G₀ and DL1's absolute quantal criterion become the two members of one object, separated by causal type.

**Update laws inside the commit (CCDL2 §6's measure): 4.**

| Law | What it does | Commit sub-steps it covers |
|---|---|---|
| U1 score (record write) | writes the causally conditioned likelihood factor of each completed window, under its start evaluator, with stamps | step 1 |
| U2 tempered posterior step | moves a block's parameters by its tempered likelihood (exact, or an [A] approximation, or its M-step) | HM±; readers; tempo fit; [A] refits; widths; gestural M-step |
| U3 betting step with a threshold action | multiplies an e-process by its factor; acts when π·E ≥ c (birth, merge, split, death) or when a detector crosses A (open a regime) | KEEP-S over every family (forward quantal, contingency, drivers, store, 𝒬, κ); the within-group detectors |
| U4 refresh | recomputes a memoised function of (ϑ, store, tape, retained snapshots) when the tape fires or staleness exceeds its cap | keys κ_s; 𝔐 caches; B_s; T_v and r_v at openings; Ū; M̄ and Ψ; CHART, STAR and the continuation check (certificates); epoch openings |

U1 is the evaluation that U2 and U3 both consume. Read loosely it is not a separate law, and the count would be 3. I report 4. **This design adds no law.** Ḡ_ψ and the complement denominator are computed inside U3's null. The detectors are U3. 𝔐 is U4.

**Compartments of true state** (not recoverable from the current (ϑ, store, tape)):
- kind 1: the 𝒬⁺ point;
- kind 2: sites with anchors and weights, the factor record, component records.

Everything else is a cache under U4. **This design adds none.** Per-component detector states replace DL1's per-block ones, inside component records.

**No module. Nothing named. No switch decided. No new fixed prompt text for Claude. No operator question added.** Two coordinates are reworded, not added (ρ's lower end; R-gap in place of R-abs).

---

## 17. Checks (/tmp/claude-0/DM1/c.py → c.out; equations only)

| Id | What | Result |
|---|---|---|
| M1 | Fisher of P(y, c \| z) by finite difference against Σ⁻¹Cov(E[ζ \| z, y, c])Σ⁻¹; six-site record, logistic consequence, Σ = 0.3 | 0.694573 / 0.694573; 5.507434 / 5.507447; 6.129749 / 6.129770; 0.469444 / 0.469444 |
| M2 | narrowing (c uninformative): 𝓘_y against the unlived (2Σ)⁻¹ = 1.667 | flat 1.667; one stretch 0.278 (= P²/(Σ(P+Σ)(2P+Σ))); two stretches 4.06 / 1.48 / 0.40 at z = 0, 0.5, 1 |
| M3 | floor 𝓘_y ≥ C_min²Σ⁻³ = 0.208 | holds at five points (0.36–5.55) |
| M4 | ceiling 𝓘_{y,c} ≤ Cov(ζ \| z)/Σ² | holds at five points |
| M5 | chain rule 𝓘_{y,c} = 𝓘_c + E𝓘_{y\|c}; 𝓘_c is DL3's warp; 𝓘_{y,c} ≥ 𝓘_y | e.g. z = 0: 6.130 = 4.380 + 1.750 ≥ 5.555 |
| M6 | body member eigenvalues = s²/(1 + s²); redundancy kernel; relative criterion on a linear map | equal to machine precision; 2 zero eigenvalues (4 × 6); λ_min on V̄ = 1.52 ≥ 1: no cell |
| M7 | K2's example under the complement | q̄ = 1.5; not quantal; complement holds |
| M8 | F5 weights 2^{−(d_u+1)d} | sum 1 for d_u = 1, 4, 12 |
| M9 | a balanced group-correlated shift | pooled residual 0.0 → 0.0; group residual +0.1 → −0.1 |

Numbers are illustrative inputs to identities. None describes her.

---

## 18. Sources

**Checked this session (web; record or abstract; nothing downloaded):**
- [Louis (1982), J. R. Stat. Soc. B 44: 226–233](https://scilit.com/publications/3e54959d9b850832cef09bea89cbcebc); the identity as described in [arXiv 2401.00945](https://arxiv.org/pdf/2401.00945).
- [Scholz and Schöner (1999), Exp. Brain Res. 126: 289–306](https://doi.org/10.1007/s002210050738).

**In the record, read this session:**
- DL1, DL3, critic-CCDL1, critic-CCDL2; round DM's 00-brief.md; report.md (summary, open questions, Report 114); problem-core-operation.md; brief.md.
- DH1 §3; DK2 Table A; DF1 §2.2; DG1; constraints.md K4, K4b.
- The research notes on Goldstein and Schwade (2008) and Watson (1997).

**Via the record, credited as it credits them:** Feldman, Griffiths and Morgan 2009; Maye, Werker and Gerken 2002; Kuhl 1991; Goldstone 1994; Bonnasse-Gahot and Nadal; Efron 2011 (Tweedie); Stevens 1989; Rolf, Steil and Gienger 2010; Baranes and Oudeyer 2013; Turner and Grünwald 2023; Shin, Ramdas and Rinaldo (e-detectors); Kramer 1998; Radhakrishnan et al. 2024; Ferns, Panangaden and Precup 2004.

**Prior reading, not re-checked:** Werker and Tees 1984 (perceptual narrowing); Page 1954 (CUSUM); Abramson 1982 and Silverman 1986 (adaptive bandwidths and their leave-one-out fit); Chebyshev's association inequality.

No dataset or code was downloaded. No experiment was run.
