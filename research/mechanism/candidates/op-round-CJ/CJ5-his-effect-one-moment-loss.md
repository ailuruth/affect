# CJ5: His effect with her state hidden, as one moment loss of the one step. The direct and through-him parts of her command's effect, written jointly by one stacked moment loss (her own draw as instrument; her model's own score as a second group whose bias has a learned variance), with an exact count of what one draw can identify, the reason CI6's example has a condition number of about 150, what improves it, and what nothing she does can improve

Designer CJ5, round CJ (deepening), 2026-12-14. Slot (00-brief.md, CJ5 row): *the joint solve for her command's effect and his responses' effect on her body; its conditioning (CCI1's condition number of about 150) and how to improve it; the map from held acts to impulse responses; against dynamic-network identifiability (Van den Hof et al. 2013; Hendrickx, Gevers and Bazanella 2019); entered as one moment loss of the one step.*

**Binding sources read.** Round CJ's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); the summary, Report 85 and the open-questions list of report.md (the round-CE to CI notes on `seek.forecast` and K4); CI6 in full (§0–§16, Prop. U5 and its check /tmp/claude-0/ci6/g_latent.py); CH6 §0–§5 (the node, the split command, Prop. I); CH4 §4 (Lemma D, Theorem I′, the per-hold information); CI1 §0–§2 and its F2; critic-CCI1.md §8–§11 (CI6 S1, S2, m1–m6, the slot proposal for CJ5), critic-CCI2.md §7, §9–§11, critic-CCI3.md §7–§8.

**Primary sources of the field, read in the original this round.**
- **Bazanella, Gevers and Hendrickx,** *Network identification with partial excitation and measurement*, IEEE CDC 2019 (author PDF, full text): the network model w = Gw + Br + v₁, y = Cw + v₂, M = CTB with T = (I − G)⁻¹ (their (1)–(4)); Definition 1 (generic identifiability from excited set ℬ and measured set 𝒞); Theorem III.1 (sources excited, sinks measured); **Theorem III.2** (a node neither excited nor measured: none of its in- or out-edges identifiable, by the scalar freedom Q in their (8)); Corollary III.1 (ℬ ∪ 𝒞 = all nodes); Theorems IV.1–IV.2 and Corollaries IV.1–IV.2 (out-edges); **Theorem IV.3** and Corollary IV.3 (in-edges: b_{ℬ→N⁻_i} = |N⁻_i| vertex-disjoint paths from excited nodes to the in-neighbours, plus knowledge of T_{N⁻,ℬ}); Theorems V.1–V.3 (trees; an isolated loop is identifiable if one node is both excited and measured).
- **Hendrickx, Gevers and Bazanella,** *Identifiability of dynamical networks with partial node measurements*, IEEE TAC 64(6):2240–2253, 2019 (arXiv 1803.05885, HTML text): the all-excited, partially-measured setting (K⁰ = I), generic identifiability (Definition 1), Proposition 5.1 (generic rank of T_{𝒞,A} = b_{A→𝒞}), Theorems 5.1, 5.2, 6.3 (vertex-disjoint path conditions), Theorems 4.3–4.4 (trees, loops). I read its statements; I did not re-derive its proofs.
- **Van den Hof, Dankers, Heuberger and Bombois,** *Identification of dynamic models in complex networks with prediction error methods: basic methods for consistent module estimates*, Automatica 49(10):2994–3006, 2013. **Read in the form reprinted as chapter 4 of Dankers, *System identification in dynamic networks*, PhD thesis, TU Delft 2014** (the thesis states that the chapter is based on this paper): Algorithm 4.9 and Proposition 4.10 (two-stage, SISO predictor; condition (d): every unknown in-neighbour of w_j uncorrelated with the external signals used); **Algorithm 4.13 and Proposition 4.14** (two-stage, MISO predictor; condition (c): the spectral density of the projected inputs positive definite on [−π, π]); the remark after Proposition 4.10 that an IV method with r_m as instrument gives the same consistency result (Gilson and Van den Hof 2005). I did not read the journal article itself; where I cite "Van den Hof et al. 2013, Prop. 4.14" I mean the thesis's numbering of that material.
- *From prior reading, not re-checked:* Forssell and Ljung 1999; Söderström and Stoica 1989 (IV methods); Hansen 1982 (GMM, the over-identification statistic); Andrews 1999 (moment selection); Conley, Hansen and Rossi 2012 (*Plausibly exogenous*, a prior on an exclusion violation); DiTraglia 2016 (focused moment selection with possibly invalid moments); Murphy and Topel 1985 (two-step variance correction); Robins and Greenland 1992; Imai, Keele and Yamamoto 2010 (mediation needs the mediator's ignorability); Ho and Kalman 1966; Kailath 1980 (polynomial matrix descriptions, minimal indices); Markovsky 2008 (structured low-rank approximation); Chernozhukov and Hong 2003; Bissiri, Holmes and Walker 2016; Stensrud et al. 2022; Miles 2023; Gevers and Ljung 1986; Bombois et al. 2006.

**No validation was run.** No simulation of behaviour, no scripted partner, gate or benchmark. Short checks of equations on exact impulse responses (population algebra, no sampled data) are in /tmp/claude-0/cj5/ (§14). Nothing was downloaded beyond reading the three papers' texts; the two PDFs were read from /tmp/claude-0/cj5/dl*/ and are not in the repository.

**Independence.** I read no other round-CJ design.

---

## 0. The operation in one paragraph

The operation is the joined host of Report 85: CI6's box, run by one step (CI1's natural-gradient step, which on Gaussian blocks is CI6's (W)), defined by CI2's program. This design writes **one block family of it exactly: the two coefficients through which her command reaches her own state**, B (directly) and G (through his displayed signals r, the node of CH6). They are written by the one step under **one loss**: a stacked generalised-method-of-moments criterion with two groups. **Group 1** is her own draw as instrument: for every hold, every lag and every evidence coordinate the engaged items emit, the residual of her own linearised law, multiplied by the draw and any decision-time feature. It is valid in the world's measure, whatever confounds his signals and her body. **Group 2** is the run filter's score for the same blocks: valid only in her model's measure, so it carries a bias with a **learned variance** τ², and its information is capped at about 1/τ² units of data whatever the length of her life. The loss is quadratic in (B, G) given her own (A, C), so one step at unit rate is exact. Its sufficient statistics are window sums of **instrumented responses** (her draw times later commands, his signals and her evidence), which are basis-free, so the site is re-derived in whatever basis her laws have at the next refresh. Nothing in it needs impulse responses: a held act enters through the command path it actually produced. Three results make the conditioning question exact. (J1) One excitation point (her command) gives, for each engaged item, an **unidentified subspace of dimension max(0, n·d_r − d_o·ν)** (exact for scalar command and his-signal coordinates; a count elsewhere), where n is the item's state dimension, d_o the number of evidence coordinates used, and ν the McMillan degree of his observed response to her command. (J2) That subspace is **exactly the split** between direct and through-him effect: along it the total effect does not move. (J3) CI6's example has n = 2, d_o = 1, ν = 1 without co-emission, so it is structurally unidentified; its condition number of about 150 is its distance from that kernel, lifted only by the small co-emission term. Using every evidence coordinate the engaged items emit (cond 2.2 in the same system), learned reaction latency, pooling across items whose his-responses differ, and the capped second group improve it. Nothing she does by acting can remove the kernel, because it is a property of his response, not of her input; so curiosity's value is exactly zero there.

**The one-line form** (per engaged item set ℐ at decision c; per lag k = 1..K; Z_c = ε_c ⊗ f(D_{t_c})):

  ℓ(B, G) = ½ S(B, G)ᵀ (Ω̂ + n₂² τ² 𝒟)⁻¹ S(B, G),  S = [ Σ_c Z_c ⊗ e_{c,k}(B, G) ]_{k} ⊕ [ Σ_t s_t(B, G) ],   (M)

  e_{c,k}(B, G) = y_{t_c+k} − ŷ⁰_k(D_{t_c}) − Σ_{i<k} C A^{k−1−i} (B ũ_{t_c+i} + G r̃_{t_c+i}),

with y every evidence coordinate the engaged items emit outside the node, ŷ⁰ a frozen baseline, ũ and r̃ the observed command and his-signal paths centred at decision time, (A, C) her laws and emission at their current posterior means (width propagated into Ω̂), s_t the run filter's score for (B, G), Ω̂ the plug-in joint covariance of the two groups, 𝒟 = blockdiag(0, Ω̄₂) the per-unit covariance of group 2 placed on its bias, n₂ its count. The write is the one step on (M), in information form: Λ_{BG} ← Λ⁰_{BG} + JᵀWJ, h_{BG} ← Λ⁰_{BG}m⁰_{BG} − JᵀW S(0), with J = ∂S/∂(B, G) and W = (Ω̂ + n₂²τ²𝒟)⁻¹ (§5.2).

---

## 0.1 Objection ledger

### The serious objections against the parents (CI6, and CH6 through CI6)

| Objection | Answer or repair | Where |
|---|---|---|
| **CCI1 CI6-S2:** U5 takes B "from the instrument", but the instrument returns the total response; B and G come from the same draw; the joint condition binds (condition number ≈ 150 and 50; with B from the total response Ĝ = (0.23, −0.50)) | **Repaired as CCI1 proposed, and deepened.** B and G are written jointly by one loss (M), never one from the other. The joint condition is stated exactly (Prop. J1: the kernel dimension), the weak direction is identified (Prop. J2: it is the split, along which the total effect does not move), and the 150 is explained (Prop. J3: CI6's example is structurally unidentified without co-emission; 150 measures the co-emission term's lift, cond ∝ 1/scale of Θ: 961, 344, 135 at 0.1, 0.3, 1×). Remedies with numbers in §4 | §3, §4, §5 |
| **CCI1 CI6-S1:** U3's cross-head stability covers product and triangular cases that the one additive emission excludes | Not this slot's object (CJ6's). **Adopted by reference:** CCI1's repair (i), the Dobrushin interaction from emission gains as a per-tick read. One consequence is used here: the moment (M) is written **jointly over all engaged items**, because under the additive emission every engaged item responds to her draw, so a per-item moment would be invalid (§5.1) | §5.1 |
| **CCI2 CI6-S1:** U5 is local module identification in dynamic networks with known neighbouring modules | **Cited, checked against the conditions, and narrowed** (§2). Read in the original: the setting falls outside both papers' sufficient conditions (Theorem IV.3's path count 1 < 2; Proposition 4.14(c)'s spectral rank d_u < d_u + d_r), and inside Theorem III.2's obstruction for her hidden node (her basis). What identifies (B, G) here is a parametric restriction the network literature does not use (shared poles from her own lived laws), and Prop. J1 counts exactly what it buys | §2, §3 |
| **CCI2 CI6-S2:** the handlings are effect handlers without their laws | Adopted from the join: CI2's Theorems 1, 3, 4 as the laws of the handlings. Used here once: the "off" form (s) is a cmd-fix on u^{◁him} (CI2 Thm 1), and its departure from the total effect reads exactly the kernel of J2 | §7 |
| **CCI3 CI6-S1:** `mourn.drains` placed only on 𝔐, where "on" cannot reach yearning | **Adopted CCI3's repair:** the switch's domain is every item and coefficient specific to him at every level, which includes G (his-to-her) and its sites. Here: what a drain of G would do to (M)'s sites is stated (§7), the switch is not decided | §7 |
| **CCI3 CI6-m1:** the U5 solve is a write rule not counted | **Removed:** there is no separate solve. (B, G) are one block of the one step under the loss (M). Also removed: the stored ∥/⊥ span, the separate G_⊥ back-door write, and CH6's τ̂² estimator as a separate rule (it becomes τ², a block written by the same step, §5.4) | §6 |
| **CCH1 CH6-S1** (half repaired per CCI1 §8.4) | Now repaired: the latent case is the joint loss (M); identification is the rank of one map (J1), checked per item as a read | §3, §5 |

### The minors that touch this slot

| Minor | Answer | Where |
|---|---|---|
| **CCI1 CI6-m6:** U5 uses impulse responses; the instrument identifies held-step responses under random hold durations; state the map and its variance | The loss needs no map: the moment is in the observed command path, whatever its shape. The map is given as a read: with hold survival ρ = e^{−λ_c h} and no in-hold feedback, I_i = R_i − ρR_{i−1}, variance (1 + ρ² − 2ρc_i)σ²_{R} (check N4) | Prop. J4 |
| **CCI1 CI6-m4:** (W) undefined when T_b is rank-deficient | The site is in information form (Λ, h); no inverse of the moment Jacobian is taken; kernel directions are carried by prior and capped group 2 | §5.2 |
| **CCI1 slot asks:** minimal K; the similarity freedom of her latent basis; A's posterior; what of G_⊥ remains | Minimal lags = the equation count (2n for a scalar outcome; check: 4, 6, 8 at n = 2, 3, 4); cond falls with K beyond it (7.1·10³ at the minimum, 150 at 11 lags, CI6's system). Basis: Prop. J5. A's posterior: Murphy–Topel inflation of Ω̂. G_⊥ is replaced by the exact kernel of J1, which no draw of hers can reach | §3–§5 |
| **CCI2 CI6-m1–m3** (citations) | Not this slot's; left to CJ1 | — |
| **CCI3 CI6-m2–m4** | Not this slot's. One use: the clock type per coordinate group bears on which ticks a hold's lags are counted in; (M) is written on the fine clock only (§4.3) | §4.3 |

---

## 1. Objects

### 1.1 What is taken from the host

Every item j of the box carries a law z′ = K_jx + a_j + ε with two ports (CI6 (L)); linearised at the decision-time posterior means and responsibilities, the engaged items give one linear system

  z_{τ+1} = A z_τ + B u_τ + G r_τ + w_{τ+1},  y_τ = C z_τ + v_τ,   (L)

with z = (z_j)_{j∈ℐ} stacked (dimension n = Σ_j n_j), A, B, G, C block-structured by item, u her command (d_u), r his displayed signals in her lifts (d_r: the node of CH6, without its a^M part), y every coordinate of the one emission (E) that is evidence under R1′ and is not one of r's own coordinates (her body groups, context; dimension d_o). His side, in her model and in the world alike, is any causal finite-order system m_{τ+1} = A_M m + H u + H_ρ ρ(z) + w^M, r = C_M m + Θz + n. **All noises (w, v, w^M, n) may be correlated with each other and with anything not hers.** Her command is u_τ = κ(𝓗_τ) + ε_τ at a decision, then held for a duration T_c ~ Exp(λ_c), then her habit; ε_c is her own draw, independent of everything before it and of every world shock.

### 1.2 The dyad as a dynamic network

| Network node (BGH 2019's w) | Here | Excited? | Measured? |
|---|---|---|---|
| u | her command | **yes** (ε, her draw) | yes (she knows it) |
| z | her items' stalks | no | no |
| y | her evidence coordinates | no | yes |
| m | his state (in the world) | no | no |
| r | his displayed signals | no | yes |

Edges: u → z (B), r → z (G), z → y (C), z → z (A), u → m (H), z → m (H_ρ via ρ), m → r (C_M), z → r (Θ), z → u (κ, her policy, after the hold). Two loops share the nodes u and z: u → z → u (B, κ), and u → m → r → z → u (H, C_M, G, κ). The object of the slot is the **pair of in-edges of z from u and from r**.

---

## 2. What dynamic-network identifiability says about this, read in the original

**(a) Her hidden node fixes only her basis (BGH 2019, Theorem III.2).** z is neither excited nor measured. Their proof shows that for such a node every in- and out-edge can be rescaled by any transfer function Q (G₁₂ ↦ G₁₂Q, G₂₁ ↦ Q⁻¹G₂₁) without changing M = CTB. In state-space form Q is a similarity S of z: (A, B, G, C) ↦ (SAS⁻¹, SB, SG, CS⁻¹). So **G is not identifiable as a matrix by any experiment**, only in a basis. What every experiment can identify are the Markov parameters CA^jB and CA^jG. In the host the basis is not free: it is the one her own laws are written in (§5.5).

**(b) One excitation cannot separate two in-edges nonparametrically (BGH 2019, Theorem IV.3; Van den Hof et al. 2013, Prop. 4.14).** Theorem IV.3 identifies the in-edges of node i from excited set ℬ when there are b_{ℬ→N⁻_i} = |N⁻_i| vertex-disjoint paths from ℬ to the in-neighbours; it is shown necessary (in HGB 2019's all-excited case) and remains necessary. Here N⁻_z ⊇ {u, r}, ℬ = {u}: b ≤ |ℬ| = 1 < 2. In Van den Hof et al.'s MISO two-stage method (Prop. 4.14), with inputs u and r projected on the external signal ε, condition (c) asks the spectral density of the projected inputs [u^{(ε)}; r^{(ε)}] to be positive definite at every frequency. It is Φ(ω) = [I; H̃(ω)]Φ_ε[I; H̃(ω)]*, of rank d_u < d_u + d_r at every ω, where H̃ = Ψ^r(Ψ^u)⁻¹ is his observed response per unit of her command. Their SISO variant (Prop. 4.10) fails condition (d): the other in-neighbour u is perfectly correlated with ε. **So the network literature's sufficient conditions all fail here**, as the remark after Prop. 4.14 anticipates ("adding a second excitation variable could be helpful"). She has no second excitation: every draw she owns enters at u. That is a fact about agency, not a design choice: what she can randomise is her own command.

**(c) What restores identification.** Both papers work with **generic** rational transfer functions on a known graph. The host knows more: the two in-edges of z feed the **same** state, so their transfer functions to y share the poles of A and differ only by static gains: P_u(q) = C(qI − A)⁻¹B, P_r(q) = C(qI − A)⁻¹G. With A and C known from her lived laws, the unknowns are finitely many numbers, and identifiability becomes a rank question for one linear map, answered exactly in §3. This is the step from the network literature's topological conditions to a parametric one, and it is where the dyad differs from their setting.

**(d) The isolated-loop result does not apply (BGH 2019, Theorem V.2).** A loop is identifiable from one node both excited and measured; u is such a node. But Theorem V.2 needs the loop to be isolated, and the direct edge B makes u → z part of two loops. The direct edge is exactly what makes the split hard.

**What survives, against the network literature:** the counting law of J1 for a parametrically restricted in-edge pair with a single excitation; its identification of the unidentified subspace with the mediation split (J2); and the use of a learning agent's own lived laws as the "known modules" that Van den Hof et al.'s step 4 subtracts.

---

## 3. Identification with one excitation: the exact count

Write the instrumented responses Ψ^q_k = Σ_ε⁻¹Cov(q_{t_c+k}, ε_c) for q ∈ {u, r, y} (identified at every lag by Lemma D, with any frozen baseline). Differentiating (L) in ε_c and iterating from Ψ^z_0 = 0 (CI6 U5, re-derived by CCI1):

  Ψ^y_k = Σ_{i<k} C A^{k−1−i} (B Ψ^u_i + G Ψ^r_i),  k = 1..K.   (U5)

The map 𝓛_K: (B, G) ↦ [right side]_k is linear. **In z-transforms**, with H̃(z) = Ψ^r(z)Ψ^u(z)⁻¹ (Ψ^u_0 = I, so Ψ^u(z) is invertible):

  Ψ^y(z) = C(zI − A)⁻¹ [B + G H̃(z)] Ψ^u(z) z^{−1}.   (Z)

So the data determine the function B + GH̃(z) only through C(zI − A)⁻¹. Write H̃ = P Q⁻¹ right coprime with McMillan degree ν = deg det Q.

**Prop. J1 (the unidentified subspace).** Let (C, A) be observable.
- **(a) Scalar command and his-signal coordinates (d_u = d_r = 1).** The kernel of 𝓛_∞ has dimension exactly max(0, n − d_o·ν) for generic (A, C, P, Q).
- **(b) In general,** dim ker 𝓛_∞ ≥ max(0, n·d_r − d_o·ν), with equality in 12 of 13 random configurations checked (one had one extra dependency); the exact value is the rank deficiency of 𝓛_K, which the write computes anyway (§5.3).
- **(c) Static or one-tick responses** (ν = 1 per channel, e.g. r_τ = Hu_{τ−1}) leave n·d_r − d_o directions unidentified: with a single evidence coordinate, all of G but one direction.
- **(d) Minimal lags.** 𝓛_K reaches full rank at K equal to the equation count (2n for a scalar outcome); beyond it the conditioning improves.

*Argument for (a).* A kernel element (δB, δG) makes V(z) := δB·Q(z) + δG·P(z), a vector polynomial of degree ≤ ν, satisfy C(zI − A)⁻¹V(z) ≡ 0. Expand z^i(zI − A)⁻¹ = Σ_{j<i} z^{i−1−j}A^j + A^i(zI − A)⁻¹. The strictly proper part vanishes iff C A^k(Σ_i A^i v_i) = 0 for all k, i.e. Σ_i A^iv_i = 0 by observability: n equations. The polynomial part vanishes iff Σ_{i>m} C A^{i−1−m}v_i = 0 for m = 0..ν−1: d_o·ν equations. The map (δB, δG) ↦ V is injective when P and Q are coprime (δB·Q = −δG·P forces Q | δG, a constant, so δG = 0 unless ν = 0). Unknowns 2n, equations n + d_oν, generically independent: dim ker = max(0, n − d_oν). ∎ For (b), the same count with column degrees of Q gives n(d_u + d_r) unknowns against n·d_u + d_o·ν equations; dependencies among the polynomial-part equations can occur when one column's degree is large, hence "≥". *Checks (N1):* all 27 scalar configurations (n = 2, 3, 4; d_o = 1, 2; ν = 1..4) match max(0, n − d_oν) exactly; 12 of 13 vector configurations match (b)'s count.

**Prop. J2 (the kernel is the split).** Along any kernel direction the total effect Ψ^y is unchanged by construction, while the direct part (the response of y with his path cut, C A^{k−1}δB·Ψ^u) and the through-him part change by equal and opposite amounts. So **what one draw cannot identify is exactly how her command's effect divides between the direct path and the path through him**, at the dimension J1 counts. *Check (N2, CI6's system without co-emission):* the kernel vector leaves the total response unchanged to 4·10⁻¹⁷ while the direct part changes by (0, 0.084, 0.125, 0.140, 0.137, …) at lags 1–5.

This is the dynamic form of the mediation result (Robins and Greenland 1992; Imai, Keele and Yamamoto 2010): randomising the treatment identifies its total effect; the split needs either a randomised mediator or an untestable ignorability. J1 says how much of the split the dynamics alone recover: everything once d_o·ν ≥ n·d_r, nothing beyond the count otherwise.

**Prop. J3 (why CI6's example is ill-conditioned).** CI6's system has n = 2, d_o = 1 (one body coordinate), and his response is first order with one tick of delay (ν = 1) when co-emission is removed (Θ = 0). By J1 it is **structurally unidentified** (kernel dimension 1; rank 3 of 4, confirmed). With Θ ≠ 0 his observed response contains her own modes (r = C_Mm + Θz, and z responds to ε), so his observed response gains her own modes, ν rises above n, and the kernel closes, but only by the margin Θ provides. *Check (N3):* cond = 961, 344, 135, 108 at Θ scaled by 0.1, 0.3, 1, 3; ∞ at 0. CCI1's 150 is this. The weak right singular vector is (−0.37, 0.92, −0.06, −0.06) in (B₁, B₂, G₁, G₂): the poorly observed direction of B, coupled to G, i.e. the direction where C cannot see what B does except through what G does.

**Prop. J4 (held acts; no impulse responses needed).** (M)'s moment is written in the observed command path ũ (whatever its shape: held for T_c, then habit and her later draws), so it needs no map from held steps to impulses. Validity: e_{c,k}(B, G) at the true values is C A^k(z_{t_c} − ẑ) + Σ C A^{k−1−i}w + v, independent of ε_c (pre-decision state and world shocks), so E[Z_c e_{c,k}] = 0 for any decision-time feature in Z_c. Its population form is (U5). *As a read only* (for comparison with CH4's held-step responses R_i = Σ_ε⁻¹Cov(q_{t_c+i}, ε_c) when there is no feedback within the hold): the command path's mean is ε_c·ρ^i with ρ = P(T_c > one tick) = e^{−λ_ch}, so R = I ∗ ρ^{(·)} and **I_i = R_i − ρR_{i−1}** exactly (check N4: error 1.2·10⁻¹⁶), with variance σ²_{R,i} + ρ²σ²_{R,i−1} − 2ρ·Cov(R_i, R_{i−1}), which is below σ²_{R,i} exactly when Cov(R_i, R_{i−1}) > ρσ²_{R,i−1}/2, i.e. when the lags of one hold are strongly correlated (CH4 (c1)). After the hold, her policy's feedback makes the impulse map model-dependent; (M) does not need it.

**Prop. J5 (her basis).** A similarity S of z maps (A, B, G, C) to (SAS⁻¹, SB, SG, CS⁻¹) and leaves (U5) and (M) unchanged. (M)'s sufficient statistics (§5.3) are products of ε with observed paths, so they are basis-free; the regressors C A^{k−1−i} are evaluated at her current means. When her laws' means move (a slow drift of basis inside the posterior, or a replay recompute), the site is re-derived from the stored statistics at the new means, so (B, G) always live in the basis her laws live in. What she acts on (rollouts of her own laws) uses only basis-invariant products, so the act is unaffected by the gauge.

---

## 4. Conditioning, and what improves it

All numbers from exact responses in CI6's system (n = 2, A, B, G, C as CI6), H = 0.8, unless stated (checks N2, N3, N5).

| Lever | Mechanism (J1's count n·d_r ≤ d_o·ν) | Effect | In the operation |
|---|---|---|---|
| **1. Every evidence coordinate the engaged items emit** as outcome rows, not only the body | raises d_o | Θ = 0: cond ∞ → **2.2** with one more emitted coordinate; minimal lags 4 → 2 | y in (M) is the whole evidence part of (E) outside the node; required anyway because under one additive emission all engaged items respond to ε (§5.1) |
| **2. His reaction latency, learned** | each extra tick of latency raises ν by 1 | Θ = 0: cond ∞, 19.9, 15.0, 13.6 at 0, 1, 2, 3 extra ticks | the lags at which Ψ^r is still zero are read from the instrumented responses; nothing is set |
| **3. Pooling across items whose responses from him differ** | kernels of items with tied (B, G) intersect | Θ = 0, two items each unidentified: pooled cond 42.9 (his memory 0.6 vs 0.3), 20.2 (0.6 vs −0.3); identical responses: still ∞ | the box's copy-tie θ_j = θ̄ + Δ_j makes (M) for tied blocks one loss across items; a consequence of the box's pooling, not a new part |
| **4. More lags** | more equations of the same rank | CI6's system: cond 7.1·10³ at the minimal 4 lags, 150 at 11 | K is the hold's lag window plus post-hold lags; set by cost (§10) |
| **5. Bayes in information form** | prior and capped group 2 fill the kernel | precision along the kernel bounded by prior + (group-2 information)/τ² (Prop. J6) | (M) itself |
| 6. Co-emission | raises ν through her own modes | lifts the kernel by a margin ∝ Θ (cond 961 → 108) | present when it is; never relied on |
| 7. Finer clock | raises ν in ticks | **does not improve conditioning in time units**: continuous-time system with latency L, sampled at h = 1, 0.5, 0.25, 0.125: cond 23, 34, 45, 54 (L = 1); 41, 97, 120, 190 (L = 0.25) | (M) is written on the fine clock (b = 1) only; see §4.3 |
| 8. Her own input design (curiosity) | changes the weights over frequencies | improves conditioning of identified directions; **cannot touch the kernel**, which is a property of H̃, not of her input | the act's value of information is zero on the kernel (§7) |

### 4.1 Why the honest object is the posterior, not the condition number

A condition number is a property of a solve. The one step never solves (M): it adds JᵀWJ to the prior precision. Ill-conditioning then shows up as **posterior anisotropy**: the weak directions keep the width that the prior and group 2 give them, and the act reads that width (caution, value of information). So "improving the conditioning" means two different things, and the design keeps them apart: levers 1–4 add real information on directions that one draw can reach; lever 5 decides **how wide** the unreachable directions stay, and it decides it from her own record of how wrong her model's score has been where it could be checked.

### 4.2 What no draw of hers can reach

By J1–J2, in an item with d_o·ν < n·d_r the split along the kernel is not identified by any amount of her acting, at any input spectrum. Only three things inform it: the prior, group 2 (her model's score, valid only if her model holds every common cause), and pooling with items where it is identified. This replaces CI6's G_⊥ ("the directions where his signals respond to her only through co-emission") by an exact object: the kernel of 𝓛 per engaged item set.

### 4.3 Clocks

The count is in ticks of the clock on which (L) is written. On a subordinated clock (CI6 §3.2) a reaction that took several fine ticks happens inside one event, ν drops, and the kernel reappears. And at coarse resolution the tick order itself (r_τ enters z_{τ+1}, Ψ^r_0 = 0) becomes an assumption doing identifying work (check N5, h = 1: a one-tick delay imposed by sampling, not measured). So (M) is written on fine heads only, and the slow heads' (B, G) are reached through the scale law's tie (CI6 (L-scale), amplitude departures), never identified on their own clock. Finer than the fine clock buys nothing (lever 7): the information about the split is a continuous-time quantity set by his real latency against her own time constants.

---

## 5. The one moment loss

### 5.1 Instruments, outcomes, regressors

- **Instrument:** Z_c = ε_c ⊗ f(D_{t_c}), f any decision-time feature vector (1, the engaged items' responsibilities, her decision-time needs). By Lemma D (CH4), every such Z_c is valid.
- **Outcomes:** y = every coordinate of the one emission (E) that is evidence (R1′) and outside the node, at lags k = 1..K after t_c, minus a frozen baseline ŷ⁰_k(D_{t_c}) (a control variate; it changes variance, never validity).
- **Regressors:** the observed command path ũ_{t_c+i} and his-signal path r̃_{t_c+i}, i < k, through C A^{k−1−i} of **all engaged items jointly** (block-diagonal A, stacked C). Joint because under the one additive emission every engaged item's state responds to ε_c; a per-item moment would leave the others' responses in the error, correlated with Z_c.
- **Per-item responsibilities** at decision time weight each item's block; the linearisation is the host's decision-time one (CCG1 Y3–Y4).

### 5.2 The two groups, and the loss

- **Group 1 (world measure):** S₁(B, G) = Σ_c Z_c ⊗ e_{c,k}(B, G), stacked over k. Unbiased under any confounding of his signals and her evidence by causes she does not represent.
- **Group 2 (her model's measure):** S₂(B, G) = Σ_t Ψ̄_tᵀ S̄_t⁻¹(o_t − ŷ̄_t), the run filter's score for (B, G) over the window (CI6's world-type estimating function). Unbiased only if her model holds every common cause of his signals and her later state. So E[S₂] = n₂δ, with **δ ~ 𝒩(0, τ² Ω̄₂)**, Ω̄₂ the per-unit covariance of group 2 and τ² ≥ 0 learned (§5.4).
- **The loss** is the Gaussian quasi-likelihood of the stacked sum with δ integrated out, (M) above: ℓ = ½ Sᵀ(Ω̂ + n₂²τ²𝒟)⁻¹S, with Ω̂ the plug-in joint covariance of (S₁, S₂) (cross-lag within a hold, CH4 (c1); the cross-covariance between groups included, so data used by both are not counted twice), and the **Murphy–Topel term** J_AΣ_AJ_Aᵀ + J_CΣ_CJ_Cᵀ added to Ω̂ for the width of her laws and emission (A and C enter as conditioning, §6).
- **The step.** S is affine in (B, G) given (A, C), so ℓ is quadratic and one natural-gradient step at unit rate from the prior is exact (CI1's BLR on a quadratic loss; CI6's (W) with one estimating function): with J = ∂S/∂(B, G) and W = (Ω̂ + n₂²τ²𝒟)⁻¹,

  Λ_{BG} = Λ⁰_{BG} + JᵀWJ,  h_{BG} = Λ⁰_{BG}m⁰_{BG} − JᵀW S(0),   (W-M)

in information form (no inverse of J; CCI1 m4). The certification map of CI6 reduces here to its family projection: W is already the sandwich-robust weight, and across holds the scores are a martingale difference sequence (CH4 (c2)).

**Prop. J6 (the cap).** Along any direction v in the kernel of group 1, the posterior precision converges, as the window grows, to vᵀΛ⁰v + vᵀJ̄₂ᵀΩ̄₂⁻¹J̄₂v/τ² (J̄₂ the per-unit Jacobian of group 2): **her model's own score is worth at most 1/τ² units of data there, however long she lives**, while identified directions gain precision linearly. *Argument:* the bias covariance of S₂ grows as n₂² and its noise as n₂, so W's group-2 block tends to (n₂²τ²Ω̄₂)⁻¹. ∎ *Check (N6):* 21.5, 53.7, 63.1, 64.2 at n = 10, 10², 10³, 10⁴ against the cap 64.3 (+0.1 prior), while the largest eigenvalue grows 78 → 17288.

At τ² = 0, (M) is efficient GMM with both groups (CH6's back-door at full weight); as τ² → ∞ it is the instrument alone, and kernel directions keep the prior. The ∥/⊥ split of CH6 and CI6 is no longer stored: it is the eigenstructure of Λ_{BG}.

### 5.3 Sufficient statistics (what the store holds)

Per engaged item set and lag window, the **instrumented responses** R^q_i = Σ_c Z_c ⊗ q̃_{t_c+i} for q ∈ {u, r, y}, i ≤ K, their cross-lag second moments for Ω̂, and group 2's window sums (already CI6's sites). (U5)'s population form is (M) written in these: S₁ = [R^y_k − Σ_{i<k}CA^{k−1−i}(BR^u_i + GR^r_i)]_k. They are products of her draw with observed paths: basis-free (J5), recomputable in replay at the current means (site replacement, CI6 §2.2), and never recomputed from later information at decision time (Z_c is frozen; CH5 Prop. R).

### 5.4 τ², learned by the same step

τ² is a world-type block (log τ² with an innate hyperprior). Its loss is the marginal likelihood of the over-identifying residual: on the subspace where group 1 alone determines (B, G), the projected group-2 residual q = Ω̄₂^{−1/2}S₂(B̂₁, Ĝ₁) has E‖q‖² = n₂·df + n₂²τ²·df (df its dimension). One Gauss–Newton step in log τ² on −log 𝒩(q; 0, n₂(1 + n₂τ²)I_df) is the same step on another block; its fixed point is the positive-part moment estimator τ̂² = max(0, (‖q‖² − n₂df)/(n₂²df)), the Sargan–Hansen excess per unit.

**The one structural assumption, argued.** The bias δ is exchangeable across directions in group 2's own metric (isotropic in Ω̄₂). Without some exchangeability, nothing learned where her model can be checked bears on where it cannot, and the kernel would keep its prior forever (τ² = ∞ there). With it, "her model's score has been wrong by this much where it could be checked" sets how much it counts where it cannot. This is CH6's sentence ("if the back-door has been seen to fail where it could be tested, she distrusts it where it cannot") made into one prior with a stated metric. It names no situation: it is a statement about her model's own misspecification.

### 5.5 What enters as conditioning

(A, C) are not written by (M): their posteriors come from their own world-type sites, and their width enters (M) only through the Murphy–Topel term. This is a **cut** in Plummer's sense (A's posterior does not see the moments), stated as such. Writing A jointly would let the instrument moments inform A too, but then A's main data source (group 2 for A) would also need a bias nuisance, which would cap A's certainty at 1/τ²: a worse trade. The cut is therefore argued, named once, and of the semi-modular kind CJ1 is asked to write as one term.

---

## 6. Unity: what this part adds to the count

- **Write rules added: 0.** (B, G) of every law item are one block written by the one step under one loss (M). τ² is a block written by the same step under its marginal-likelihood loss.
- **Write rules removed from CI6:** the U5 least-squares solve (CCI3 m1's unnamed rule); the separate command-type estimating function for B and world-type function for G_⊥ (one stacked loss); the stored ∥/⊥ span; CH6's τ̂² as a separate empirical-Bayes estimator.
- **Kinds of state added: 0.** The instrumented responses are window sums of the store's existing kind (sites); τ² is a parameter block.
- **Named exceptions this part keeps:** the cut on (A, C) (§5.5), and the plug-in Ω̂ (a read, of the certification map's kind). The typing sentence of CI6 becomes, for this block, a property of one loss: which moments carry a bias nuisance (those valid only in her model's measure). If CJ1 adopts that reading for every block, CI6's three estimating-function types are one loss with bias nuisances, and the typing sentence is the prior on δ.

---

## 7. Room for the operator's switches (neutral reading; none decided)

| Switch | Where this part leaves room |
|---|---|
| `seek.forecast` | Under "on" (total effect), her act needs only Ψ^y, which is always identified: the kernel is irrelevant. Under the separable "off" form (s) (a cmd-fix on u^{◁him}, CI2 Thm 1), the departure from the total effect is C(zI − A)⁻¹G·H̃·(u − ũ), and by J2 it is **unidentified exactly on the kernel**: there it rests on the prior and the capped group 2. Under cH the same holds through G. What "off" costs in certainty is thereby stated per item; which form, if any, is not decided |
| K4 readings | Masks on (M)'s columns: under (i) his face is never an outcome row (it is not one here anyway: r is regressor only); under (ii) his face columns of r̃ are dropped and G^F is held at its prior, so **B then absorbs the through-face path** (her command's effect via his face is booked as direct): a consequence to record, not a repair; under (iii) Z_c and the baseline come from the shadow, which keeps (M) valid (Lemma D) at an efficiency cost. J1's count changes with d_r under each reading. The word route (G^T) is written under every reading |
| `mourn.drains` | In the domain CCI3 gives it (every item and coefficient specific to him, at every level), G and (M)'s sites for G are inside; a drain at the switch's rate, off-time, would move G toward its prior anchor, and the kernel directions (prior-held anyway) would move least. Not decided |
| L25, noted `play.his_response` | The act's value of information about G is zero on the kernel (§4.2), so curiosity about the split saturates by construction on unreachable directions; on reachable ones it behaves as the host's curiosity unit (open, CJ3's slot) |
| L27, `hostile.binds`, `attn.feeds` | G and B start at zero mean on every direction; nothing signed; (M) values nothing of his |
| `own.time` | Not touched: (M) counts lags on the fine clock while she is present; across gaps no hold is open |
| `detach` | A his-signal channel typed missing (CI6 §1.4) contributes no regressor column; typed observed (including an observed null) it does. Unchanged from CI6 |

---

## 8. Against existing operations and prior work, in the original

- **Softmax and linear attention.** Attention's value read is a correlational weighting; it has no notion of which inputs her own randomisation reaches. (M) is a write whose loss separates what her draw identifies from what only her model says, with a cap on the latter. Attention can represent the total effect as a learned association; it cannot represent "this split is unidentified at dimension n·d_r − d_oν".
- **Test-time regression layers (DeltaNet, MesaNet; Wang, Shi and Fox 2025).** These are online least squares on (key, value) pairs: the direct method, consistent only with a correct noise model, biased along the feedback (Forssell and Ljung). (M) is online two-stage least squares / GMM with a second, bias-carrying group: the instrumented member of that family.
- **S4, Mamba, LRU.** They learn A, B, C end to end by gradient on a likelihood; with a feedback loop through another agent their B is the direct-method estimate. J1 applies to them too: with one excitation point their "B" and the through-other path are not separable beyond the count.
- **Delta-rule fast weights, memory networks, NTM, Hopfield.** No instrument, no notion of an excitation point; writes are associative.
- **Predictive coding and active inference.** Learning is gradient descent on prediction error under her model, which is group 2 alone (τ² = 0 forever): consistent only if her model is right about common causes. Active inference's epistemic value would be spent on the kernel directions that J1 shows no act can reach, unless the generative model encodes the dyad's identifiability; (M) makes that value zero there by construction.
- **Closed-loop identification and dynamic networks (Forssell and Ljung 1999; Van den Hof et al. 2013; Hendrickx, Gevers and Bazanella 2019; Bazanella, Gevers and Hendrickx 2019).** The setting and the methods (two-stage/IV with an external reference; path conditions) are theirs. What is not in what I read: a single excitation point with two in-edges into a hidden node that share poles known from another source; the exact kernel count J1; the identification of that kernel with the mediation split; the hidden node's basis fixed by an agent's own lived laws.
- **GMM with possibly invalid moments (Andrews 1999; Conley, Hansen and Rossi 2012; DiTraglia 2016).** A prior on an exclusion violation (Conley et al.) and moment selection are theirs. What is used differently: the possibly invalid moments are her model's own likelihood score, their bias variance is learned from the over-identification where both groups identify, and the result is a stated cap on certainty in the directions only her model speaks to.
- **Mediation (Robins and Greenland 1992; Imai, Keele and Yamamoto 2010; Stensrud et al. 2022).** That the split needs more than a randomised treatment is theirs. J1 counts how much of it dynamics recover.
- **Structured low-rank approximation (Markovsky 2008), minimal indices (Kailath 1980).** J1's argument is a Bezout/Sylvester-type rank count; conditioning near the kernel is a distance to a lower-degree response, of the approximate-common-factor kind.

**What is genuinely new here** (to the extent of my reading): the count J1 with its proof for the scalar case; J2's identification of the kernel with the split; J3's explanation of CCI1's 150; the stacked loss with a learned bias variance as the one write of (B, G), with the cap J6; the clock consequence (identify on the fine clock, tie the slow scales).

---

## 9. Expressivity and inductive bias

- **What it represents.** For every engaged item set: the direct effect of her command on her state, his signals' effect on her state, and, separately, how certain each split direction is and why (instrument, model score, or prior). A posterior with exact zero-information directions is something a point estimate or a single-likelihood posterior cannot represent: they report the prior-dominated split with the confidence of the model score.
- **Inductive bias.** Agency as the only clean source of causal knowledge about one's own effects; another agent's effect learned only as far as one's own randomness reaches it; model-only certainty spent at a learned exchange rate. This fits an internal state that must not mistake "what tends to follow my acts" for "what my acts do through him" (the brief's reading of the other through her own body, P3, with the body's limits on what can be known).
- **Illustration only, not a part:** in an item where his replies are quick and memoryless relative to her own dynamics and she senses few coordinates, she would come to know well what her command does in total, and stay uncertain how much of it runs through him; where he reacts with delay or with memory, the split becomes learnable.

---

## 10. Constants

| Constant | Class | Note |
|---|---|---|
| decision-time features f in Z_c | structural | any σ(D_{t_c})-measurable; responsibilities and needs by default |
| lag window K | hyperparameter of computation | ≥ the equation count (J1(d)); hold length plus a post-hold tail |
| outcome set y | structural, argued | every evidence coordinate of (E) outside the node (§5.1) |
| linearisation at decision-time means | structural | the host's (CCG1 Y3–Y4) |
| exchangeability metric of δ (Ω̄₂) | structural, argued | §5.4 |
| hyperprior on log τ² | innate (hyperprior) | its mean sets the newborn's trust in her model's score along the kernel; argued as a margin, listed for the operator to see |
| priors Λ⁰_{BG} | innate | zero mean on every direction |
| fine clock for (M) | structural | §4.3 |
| cut on (A, C) | structural, argued | §5.5 |
| B, G, τ², and every Δ_j tying items | learned | (W-M) |
| Ω̂, Murphy–Topel term, kernel rank | reads | computed |

---

## 11. Cost (estimates, not measurements)

Per hold: the products ε_c ⊗ q̃ for K lags: O(K·d_Z(d_u + d_r + d_o)). Per refresh per engaged item set: the regressors C A^{k−1−i} for i < k ≤ K (O(K²n²d_o), shared with CH4's rollouts), the normal equations JᵀWJ of size n(d_u + d_r), and a rank read of 𝓛_K. Group 2's sums are CI6's existing sites. The Murphy–Topel term needs J_A and Σ_A (a few posterior draws of A, as CI6 U5(c)). Below the act's cost.

---

## 12. Failure modes and weaknesses (plainly)

1. **The kernel is real.** Where d_o·ν < n·d_r, the split is set by prior and capped model score however long she lives. This is not a defect of (M) but it bounds what any write can learn from her own draws.
2. **Exchangeability of the bias** (§5.4) is an assumption; if her model's errors concentrate exactly on the unreachable directions, τ² learned elsewhere understates them.
3. **Linearisation.** (M) is exact for the linearised engaged item set. Under switching and nonlinearity the estimand is a projection (as CH4 Theorem I′(b)); responsibilities at decision time limit, but do not remove, cross-item leakage.
4. **The cut on (A, C).** Errors in A propagate into (B, G) at first order; the Murphy–Topel term widens, it does not correct. Where A is itself confounded, only τ² (through group 2's disagreement) warns.
5. **Joint over engaged items.** With many items engaged, n grows and the count n·d_r ≤ d_o·ν gets harder; the write is then mostly prior-held on more directions.
6. **The a^M part of CH6's node** (his assignment marginals read by her queries) is a function of her own state, not data; its coefficient is written by group 2 only.
7. **J1(b) is a count, not a theorem,** for vector command and his-signal coordinates (one configuration in 13 had an extra dependency). The write never relies on it: it reads the rank.
8. **The hyperprior on τ²** decides the newborn's split on unreachable directions.

---

## 13. Ablations derived from the equations (Principle 5)

| Remove | Prediction |
|---|---|
| group 1 (instrument) | B, G from her model's score only: biased along the feedback whenever an unread cause moves both his signals and her body (CH6's check: (0.764, −0.136) vs (0.6, −0.3)) |
| group 2 | kernel directions held at the prior forever; identified directions unchanged |
| the bias variance (τ² ≡ 0) | certainty on kernel directions grows without bound from her model's score alone |
| joint over engaged items (per-item moments) | invalid moments; other items' responses to her draw attributed to this item |
| evidence coordinates beyond the body | CI6's example becomes structurally unidentified (cond ∞ vs 2.2) |
| the later-command term in e (impulse-only regressors) | CI6 U5(b)'s bias (factor 2–8) |
| writing (M) on slow clocks | kernel reappears at slow scales; the split there is a sampling artefact |

---

## 14. Checks run (/tmp/claude-0/cj5/; exact responses, population algebra only)

| Id | File | What | Result |
|---|---|---|---|
| N0 | joint.py | CCI1's joint (B, G) solve on CI6's system | singular values (1.87, 1.38, 0.24, 0.012), cond 150 (H = 0.8); 50 (H = 0); weak vector (−0.37, 0.92, −0.06, −0.06) |
| N1 | kernel.py, k4.py | J1: kernel dimension, scalar (27 configs) and vector (13 configs, 5 seeds each) | scalar: all match max(0, n − d_oν); vector: 12/13 match max(0, n·d_r − d_oν), one has +1 |
| N2 | remedies.py (c) | J2: kernel leaves total response fixed, moves the split | total change 4·10⁻¹⁷; direct part (0, 0.084, 0.125, 0.140, 0.137, 0.124, 0.107) |
| N3 | fine.py (i), (ii) | J3: cond vs co-emission scale; vs his latency at Θ = 0 | ∞, 961, 344, 135, 108 at scale 0, 0.1, 0.3, 1, 3; ∞, 19.9, 15.0, 13.6 at 0–3 extra ticks |
| N5 | fine.py (iii), remedies.py (a), (b); minK.py | levers 1, 3, 4, 7 | one more emitted coordinate: cond 2.2; pooling: 42.9, 20.2; minimal lags 4 (cond 7.1·10³) vs 11 (150); continuous-time latency L at finer h: cond rises (23 → 54 at L = 1; 41 → 190 at L = 0.25) |
| N4 | cap.py | J4: held map | max error 1.2·10⁻¹⁶ |
| N6 | cap.py | J6: cap on kernel precision | 21.5, 53.7, 63.1, 64.2 → cap 64.3 (+0.1); largest eigenvalue 78 → 17288 |

---

## 15. Sources

Read in the original this round: Bazanella, Gevers and Hendrickx, IEEE CDC 2019 (full text); Hendrickx, Gevers and Bazanella, IEEE TAC 64(6), 2019 (arXiv 1803.05885, statements); Van den Hof, Dankers, Heuberger and Bombois, Automatica 49(10), 2013, as reprinted in Dankers, PhD thesis, TU Delft 2014, ch. 4 (Algorithms 4.9, 4.13; Propositions 4.10, 4.14).

From the line's designs and critiques, as cited there: CH4 (Lemma D, Theorem I′); CH6 (Prop. I); CI6 (U5); CCI1 (ci6_u5joint.py); CI1 (F2); CI2 (Thm 1); Forssell and Ljung 1999; Stock and Watson 2018; Gilson and Van den Hof 2005; Plummer 2015; Carmona and Nicholls 2020.

From prior reading, not re-checked: Hansen 1982; Andrews 1999; Conley, Hansen and Rossi 2012; DiTraglia 2016; Murphy and Topel 1985; Robins and Greenland 1992; Imai, Keele and Yamamoto 2010; Stensrud et al. 2022; Miles 2023; Ho and Kalman 1966; Kailath 1980; Markovsky 2008; Söderström and Stoica 1989; Chernozhukov and Hong 2003; Bissiri, Holmes and Walker 2016; Wang, Shi and Fox 2025 (arXiv 2501.12352); Gevers and Ljung 1986; Bombois et al. 2006.

---

## Hand-back

- **The operation in one sentence:** her command's direct effect B and his signals' effect G on her hidden state are one block of the one step, written by one stacked moment loss in which her own draw instruments every lag of every evidence coordinate the engaged items emit, and her model's own score enters as a second group whose bias has a learned variance, so its certainty is capped.
- **What is new:** an exact count of what one excitation point identifies (kernel dimension max(0, n·d_r − d_o·ν), exact in the scalar case); that kernel is precisely the direct/through-him split; CCI1's 150 explained (CI6's example is structurally unidentified without co-emission); the remedies quantified (more evidence coordinates: cond 2.2; latency; pooling; not a finer clock; not her own input design); the cap J6.
- **Objections:** CCI1 S2 repaired (joint loss, exact condition); CCI2 S1 cited and checked in the original (outside both papers' conditions, inside Theorem III.2's basis obstruction); CCI3 m1 removed (no separate solve); m6 answered (no map needed; I_i = R_i − ρR_{i−1} as a read); CCI1 S1, CCI2 S2, CCI3 S1 adopted from the named repairs.
- **Unity:** 0 write rules and 0 kinds of state added; the U5 solve, the ∥/⊥ span, the separate G_⊥ write and τ̂²'s estimator removed; one named cut on (A, C).
- **Weakest point:** where his response has less memory than her item (d_o·ν < n·d_r), the split stays at the prior and the capped model score forever, and how much the score counts there rests on one exchangeability assumption about where her model is wrong.
