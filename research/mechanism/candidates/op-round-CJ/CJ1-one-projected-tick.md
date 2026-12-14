# CJ1: The one projected tick. Her state is one point of one carried family; one tick is one Bayes step of one semi-modular program over the joint of fast causes and learned parameters, followed by one moment-matching projection back onto that family. Belief, learning, the act, replay, the shadow, the other's read and the slow clocks are that tick under CI2's handlers, and CI2's laws hold for the tick as run

Designer CJ1, round CJ (deepening), 2026-12-14. Slot (00-brief.md, CJ1 row): *the one tick written whole. CI6's box run by CI1's step repaired (condition jointly on co-supported blocks, then project by moment matching; budgets in square-root KL or Fisher–Rao length; temperatures set from the previous window so credit equals value against the credit actually booked) as the single handler of CI2's program, with the ledger as a semi-modular term; CI2's handler laws kept; the final count of write rules and kinds of state, and every remaining exception named; the need-to-information exchange rate stated as a place, not chosen; what the operation computes, compared on paper with softmax and linear attention, test-time-regression layers (DeltaNet, MesaNet) and selective SSMs.*

**Binding sources read.** Round CJ's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); the summary, Report 85 and the open-questions list in report.md; constraints.md K4/K4b and the 2026-12-01 annotation; problem-internal-state-v2.md (constraints carried from IS-9). Parents in full: CI6-one-box-tick.md, CI1-dual-affine-step.md, CI2-handled-tick.md. All three critiques of round CI: critic-CCI1.md (§§1–4, 8–12 in full; §§5–7 skimmed), critic-CCI2.md (§§1–3, 7–11 in full), critic-CCI3.md (§§1–3, 7–14 in full).

**No validation was run.** No simulation of her, no scripted partner, no gate, no benchmark. Six equation checks (K1–K6, §15) are in /tmp/claude-0/cj1/checks.py.

**Independence.** I read no other round-CJ design.

**What "written whole" means here.** Nothing new is added to the box. The new content is the operation that runs it: one carried family 𝒬 (§1.2) chosen so that the parameter tangents are its own coordinates; one target per tick (a semi-modular program, §2.1) so that the ledger is part of the denotation rather than a cut; one projection (moment matching onto 𝒬) that produces Boyen–Koller, CH2's cross-block deflation, CH2's family projection, the guarded merge and the clock's moment matching as one map; predictable maps (§3.3), so that value equals expected booked credit; and a proof that this run respects the laws CI2's theorems use (§3.5).

---

## 0. The operation in one paragraph

Her state is X_t = (q_t, 𝒮_t): a point q_t of **one carried family** 𝒬 and a **store** 𝒮_t of sites and records. A point of 𝒬 is a product over learned blocks of exponential-family posteriors q_b(θ_b), times one conditional-Gaussian mixture q(F | θ) over the fast causes (CH3's joint beam over tuples of items of every head, copy and scale), whose component means are **affine in θ** with coefficients Ψ, times the act's tilt family. Ψ is the regression of the fast layer on the parameters, and it is exactly the tangent that the line carried as separate machinery (RTRL, CH2's run-filter tangent): here it is a coordinate of the state (Prop. J1). **One tick** is: run the program `tick` (CI2's term: sample, observe, cmd, query) one step under the living handler, which is Bayes's rule on the joint of (fast causes, parameters, act) given the new observation; then **m-project** (moment-match) the result back onto 𝒬. The program carries, beside the living copy that perceives, one learning copy per temperature class, in which the run likelihood with the fast layer integrated out is scored at that class's temperature η_b: **the ledger as a semi-modular term** (Carmona and Nicholls 2020), one denotation with Bayes at η = 1 and the cut at η → 0 (Prop. J2). Every approximation the line used is either this projection (whose one-tick error is the multi-information of the parameter posterior plus the pruned mass, in nats, measured under the exact belief: Prop. J7) or the Gauss–Newton linearisation of the collapsed run likelihood. Temperatures and the act's probing centre are set from what was known before the step (the previous window; the habit's mean), so value equals expected booked credit by the tower property (Prop. J3). Learned content is forgotten only along e-geodesics (precision discounted, means kept: Kulhavý–Zarrop exponential forgetting, West–Harrison discounting) at a rate that is itself a learned block above a stored floor (Prop. J4). The act is the same Bayes step on the act cluster, with the habit as prior and the gated need and the value of information as its pseudo-likelihood, taken **once** at a predictable centre (no fixed point). Living, forecasting, the act, every "off" form, the K4 shadow, replay, the other's read and the slow clocks are CI2's handlers (rename, fix, re-source) of the same term, and the run respects the substitution, discard and tail-resumption laws those handlers' theorems need, provided the projection is applied factorwise (Prop. J5).

**The one-line form.**

  X_{t+1} = (Π_m ∘ normalise ∘ ⟦tick_SMI⟧_{h})(X_t ; o_{t+1}),  h ∈ ⟨rename, fix, re-source⟩ applied to h_live,   (O)

with h_live the living handler (observe reads the sensor stream; cmd draws from the act cluster once and answers every wire; sample integrates the kernel), tick_SMI the semi-modular term of §2.1, normalise Bayes's rule, and Π_m the m-projection onto 𝒬 (applied to fast clusters every tick and to parameter blocks when read or at window close).

**The count** (§5): **two write rules** (the tick (O); the structural commit, CJ2's test) and **two kinds of state** (a point of 𝒬; the store 𝒮). Against CI6's 6–8 rules and 3 kinds (CCI3), CI1's 4 and 3, and the join's expected 3 and 2 (Report 85): the act's fixed point and the certification map's three parts no longer count as rules. Exceptions are named in §5.2.

---

## 0.1 Objection ledger: every serious objection the three critics raised against CI1, CI2 and CI6

### Against CI1

| Critic, objection | Answer or repair here | Where |
|---|---|---|
| **CCI1 CI1-S1:** the step over a product family is mean field (e-projection); cluster precisions are diagonal blocks, not Schur complements | Repaired as CCI1 proposed: condition on the **joint** of every block a tick touches (and the fast layer), then m-project. The carried family is a DAG family (product over blocks, fast layer regressed on all blocks), whose m-projection keeps the exact conditional of the fast layer and replaces the parameter joint by its block marginals, i.e. the Schur complements (check K1: exact) | §1.2, Prop. J1 |
| **CCI1 CI1-S2:** the "inflow over floor" capacity is false; KL is not additive along paths | Withdrawn. Capacity is restated in **Fisher information** (which is additive: Λ* = I/(1 − e^{−hq}), exact, K6) and **lengths** in Hellinger/Fisher–Rao (H ≤ √(KL/2), a metric, so per-tick errors add by the triangle inequality, K3). Under e-geodesic forgetting the mean is not drained at all, so there is no "content capacity" to state; there is a certainty capacity | Prop. J4, J7 |
| **CCI1 CI1-S3:** (BK′) gives no rate; its projection term is not I_t | (BK′) dropped. The one-tick projection term is now an exact identity measured under the exact belief: KL(p ‖ Π_m p) = I_p(θ₁; …; θ_B) + KL of the fast layer's merge + (−log kept beam mass) (K1). The rate across heads is stated only as a computed read with a checkable condition (CI6-S1 repair below); the joint bound is CJ6's slot | Prop. J7, §3.7 |
| **CCI2 CI1-S1:** one KL currency for estimation, forgetting and act is Kulhavý (1990, 1996) and Kárný's fully probabilistic design (1996; Kárný–Guy 2006) | Cited. Narrowed: what survives is the DAG family with tangents as coordinates, the semi-modular ledger, predictable maps, and the act whose KL is to the **habit** with a **satiable, gated** need, not to an ideal closed-loop law | §8.1 |
| **CCI2 CI1-S2:** filtering and learning as one natural-gradient step is published beyond BONG/Ollivier (CVI; Lin–Khan–Schmidt; Campbell et al. 2021; Da Costa et al. 2021) | Cited; the step is a recovery, not a novelty. What the line gains is the typed loss per block and the carried family, not the step | §8.1 |
| **CCI2 CI1-S3:** value = expected credit is Bayesian design with the posterior actually used; Gibbs optimal design for tempered posteriors | Cited (Lindley 1956; Raiffa–Schlaifer 1961; Chaloner–Verdinelli 1995; Overstall et al.). Narrowed to "through the agent's own semi-modular, windowed, projected step, with every map predictable" | Prop. J3, §8.1 |
| **CCI3 CI1-S1:** linear forgetting drains lived content toward the innate reference | Repaired as CCI3 proposed: forgetting is the **e-geodesic toward the flat base** (λ_b ← e^{−hq_b}λ_b): precision falls, means stay (K4). The m-geodesic (linear mixing toward an anchor) appears only at the operator's `mourn.drains` place, off-time, on him-specific blocks, undecided | Prop. J4, §12 |
| **CCI3 CI1-S2:** the exchange rate between need and information is not 1 and not unchosen; its control was put at ϑ_V | Stated as a place. Information is valued by one map in two units: in **need units** through the decision metric 𝔊 (weight 1 by preposterior analysis, so it satiates with need under the present gate) and in **nats** at weight κ_I, which is **the** need-to-information exchange rate; κ_I is left open beside L25/`play.his_response` and CJ3's unit. Its behaviour at satiation is written for both κ_I = 0 and κ_I > 0. ϑ_V is not the control | Prop. J8, §12 |

### Against CI2

| Critic, objection | Answer or repair here | Where |
|---|---|---|
| **CCI1 CI2-S1:** tempering one block is a cut, outside the one denotation | Repaired as CCI1 proposed: the tick's term is a **semi-modular program** with a living copy (untempered) and learning copies (collapsed run likelihood scored at η_b). It has one normalised denotation; `scale` on a collapsed observe is a sound handler (it scales the whole site for every latent of that copy). Prop. J7's error budget is measured against it | Prop. J2 |
| **CCI1 CI2-S2:** Thm 3 (K4 noninterference) false in closed loop | Repaired: the emitted command u_t and its fresh draw ε_t are **declassified at cmd** (K4b lets the act read everything); under reading (iii) record features are computed on the shadow; noninterference is restated for two streams that differ only on H channels **and carry the same command sequence**. In closed loop H information reaches writes through her acts and the world; that is K4b's content, said | Prop. J6 |
| **CCI2 CI2-S1:** Thm 2 is cross-world non-identifiability (causal hierarchy; Oberst–Sontag) | Cited (Bareinboim et al. 2022; Pearl 2009 ch. 7; Oberst–Sontag 2019). Kept only as the formulation: a handler unsound for the distribution theory is not a function of the program's meaning; so cH needs a noise-explicit second term (CCI1 CI2-m4) | §2.4, §5.2 |
| **CCI2 CI2-S2:** the act as a nested query with an exponentiated expected utility over a prior is the standard probabilistic-programming agent; nested reading of minds has memo | Cited (Evans et al. agentmodels 2017; Stuhlmüller–Goodman 2014; Chandra et al. 2025). Narrowed: the inner program is her own term under a port swap, and the act is **one** Bayes step on the act cluster at a predictable centre, inside the same projection | §2.3, §8.1 |
| **CCI2 CI2-S3:** unity of specification only; fix one numerical living handler and prove it respects the laws | Done: the tick (O) is the one living handler; Prop. J5 proves that the run (projection, windows, tempering, linearisation) respects substitution (Thm 1(N1)), discard (Thm 1(N2)), argument-level noninterference (Thm 3 as repaired) and tail-resumption with record-only credit (Thm 4), and names the one condition: the projection must be **factorwise** on independent subterms; joint-weight beam pruning would break (Disc) | Prop. J5 |
| **CCI3 CI2-S1:** run-level labels merge K4 readings (ii) and (iii) | Labels are on the **arguments** of each estimating function (regressor Z, target y, evaluation point, temperature), CI6 §6's table restated as typing; (ii) and (iii) stay distinct (under (ii) the evaluation point is the live run; under (iii) the shadow) | Prop. J6 |
| **CCI3 CI2-S2:** observe ↦ do on his words over all write runs removes knowing him and splits the fold | The do is placed only on the **act-credit route** (command-type estimating functions: command columns, G_∥, habit, the joint (B, G) solve), where his words are recorded disturbances; world-model writes keep observe on his words. The two recorded readings are two placements of this narrower handler. Under reading (iii) only, the parameter writes read a shadow fast copy: same rule, same kind of state, ×2 fast cost, said | Prop. J6, §5 |

### Against CI6

| Critic, objection | Answer or repair here | Where |
|---|---|---|
| **CCI1 CI6-S1:** U3's cross-head statements cover the product and triangular cases, which the one additive emission excludes | Repair (i) taken: the Dobrushin interaction coefficients are **computed from the emission gains** each tick, c_{hh′,t} = ‖S_t^{−1/2}H_hP_hH_{h′}ᵀS_t^{−1/2}‖₂, and the comparison condition is a per-tick read. Repair (ii) (Haar-band emission, triangular by construction) is named as the structural alternative with its cost (a scale explains only its band); not taken, because it removes the one emission's ability to let a slow cause explain fine coordinates. The joint bound is CJ6's slot | §3.7 |
| **CCI1 CI6-S2:** U5 takes B "from the instrument", but the instrument returns the total response; B and G must be solved jointly | Repaired: U5 is now a **command-type estimating function of the one tick** with regressor columns [𝓛^u_K, 𝓛^r_K] for (B, G) jointly given A and C, so the joint posterior's small singular values set G's width (condition ≈ 150 in CCI1's check). Conditioning and the held-step map are CJ5's slot | §3.6 |
| **CCI2 CI6-S1:** U5 is local module identification in dynamic networks | Cited (Van den Hof et al. 2013; Dankers et al. 2016; Hendrickx, Gevers and Bazanella 2019). Narrowed to the in-agent use with A and C from her lived posteriors, A's width propagated | §3.6, §8.1 |
| **CCI2 CI6-S2:** handlings are effect handlers without laws | CI2's laws adopted and proved for the run (Prop. J5); CI6's handling w = (σ, b, χ, ι, s) is CI2's (rename, rename, re-source, fix, re-source) | §2.4, Prop. J5 |
| **CCI3 CI6-S1:** `mourn.drains` placed on 𝔐 only, where it cannot reach yearning | The neutral place is every block specific to him **at every level**: level-0 items with O-port or his-channel content, the his-to-her coefficients (G for his channels, the face and word lifts into her laws), and 𝔐; her body laws, habit and temperament excluded. In this design "on" would be the m-geodesic (linear) forgetting toward those blocks' anchors, off-time, at the switch's rate. Nothing decided | §12 |

### Cross-cutting findings of round CI taken

- **CCI1 Y2 (predictable maps):** every temperature, world check and centre that credit or value passes through is set from information available before the step (Prop. J3).
- **CCI1 Y3 (KL not additive):** budgets in Fisher information (additive) and Hellinger/Fisher–Rao length (a metric) (Props. J4, J7).
- **CCI1 Y4 (joint forgetting bound missing):** not claimed here; §3.7 gives the computed read; CJ6 owns it.
- **CCI3 §9.2 (four beliefs about forgetting):** one, e-geodesic with a learned rate above a stored floor (Prop. J4).
- **CCI3 §9.5 (K4 typing):** CI6's (Z, y) table is the one definition, with CI2's noninterference restated over it (Prop. J6).

### Minors taken (one line each)

- CCI1 CI1: m1 predictable η (J3); m2 tangents and buffers are now coordinates of 𝒬 and sites of 𝒮 (J1, §1.3); m3 the need's innate precision is named as an exchange rate (J8); m4 Ollivier 2019's condition not needed (conjugate Bayes suffices, J1); m5 tensorisation not used; m6 which update is run is stated per family (§2.2). CCI2 CI1: m1 Holmes–Walker 2017 and Lyddon–Holmes–Walker 2019 beside η; m2 identities called elementary; m3 Minka 2005 beside the m/e contrast. CCI3 CI1: m1 `own.time` per coordinate group (§12); m2 η, tangents and store counted (§5); m3 ablations (§11); m4 structural moves as CJ2's commit (§5).
- CCI1 CI2: m1 Thm 1(c) restated (fix of ω^{◁him} sites only, by values independent of the rest given the record); m2 Thm 4 as the conjunction (tail-resumption **and** record-only credit); m3 clock law exact only with sufficient compositional summaries (§2.4); m4 cH needs a second, noise-explicit term (§5.2); m5 the act now has no g-term because it has no fixed point (J8); m6 shadow costs ×2 on rollouts under (iii) (§9). CCI2 CI2: m1 Bottou et al. 2013 and "adaptedness" beside Thm 4; m2 delayed sampling and Atkinson et al. 2022 beside learning-as-observe; m3 RxInfer; m4 births are CJ2's commit, not DPmem sampling. CCI3 CI2: m1 the act's score built from the term's own quantities (caution is the parameter-variance part of the expected need, J8); m2 echo mask as typing (§2.4); m3 the run is one kind (J1).
- CCI1 CI6: m1 predictable ρ_b, δ (J3; δ is now a Schur complement, a fixed map); m2 the Cov_N term is in the clock's moment matching (§2.2); m3 a **stored** floor q⁰_b gives exponential forgetting of the start without draining means (J4); m4 sites in information form, pseudo-inverse on range (§1.3); m5 one condition formula now (J1); m6 the held-step map to impulses is CJ5's, entered as a command-type function (§3.6). CCI2 CI6: m1 Bochner subordination and NegBin semi-Markov durations (Johnson–Willsky 2013) cited; m2 Harvey's trigonometric seasonals cited; m3 design citations (J3). CCI3 CI6: m1 U5 and level 2 written as instances (§4); m2 clocks per coordinate group (§2.4); m3 the **week** phase dropped, day phase only (§1.4); m4 kinds of state counted (two, §5).

---

## 1. Objects

### 1.1 Channels, ports and the box (CI6 §1, unchanged except as stated)

Her body B (satiable, set points b*); context C; her command u = (y, v, τ, s, k) (face, voice, timing, context composition, draft selection); his signals r = (r^F, r^T) through her actuator lift ψ_O and a frozen text encoder. The box B_θ: heads h of items j with contents on port blocks (S, O, Bd, C), stalks z_{hj} with two-port laws (L), the contraction set (M), relations (𝕃, Γ), floored rows per head, habit map, clock index b_h with NegBin subordination, levels σ ∈ {0, 1, 2} tied by port swap with deviations Δ_b, scale copies tied by the law (L-scale). R1′: a wire computed from her state is a forward port, never evidence. Availability typing: a live sensor's value is observed (possibly an observed null); an off sensor is missing.

### 1.2 The carried family 𝒬 (new: the one structural choice of this design)

Let ℬ be the learned blocks (laws, relations, contents, rows, habit, command columns, node G, copy deviations and pooling, clock and scale-law parameters, learned drift rates, level-2 constants), F the fast layer (configurations J of the joint beam and the stalks x of every copy and scale), and a the act. A point of 𝒬 is

  q(θ, F, u) = ∏_{b∈ℬ} q_b(θ_b) · Σ_{J∈beam} w_J 𝒩(x ; m_J + Σ_{b∈pa(J)} Ψ_{J,b}(θ_b − m_b), R_J) · q_a(u),   (𝒬)

with q_b in the block's exponential family (Gaussian, MNIW on (M), Gamma, Dirichlet, Beta: CH1's), w_J the beam weights, Ψ_{J,b} the regression of the component's stalks on block b, R_J the residual covariance given θ, and pa(J) the blocks a component's stalks may depend on (an item's own law and content blocks, the relations touching it, and the clock and emission blocks of its head). q_a is the act's tilt family {π_hab(u | f) e^{s(u)}}.

**Why this family** (argued structural choice).
- It is the smallest family in which the joint condition CCI1 asked for can be carried without a second machinery. A fast stalk's dependence on the parameters that drove it is the information learning needs (credit over time). In CI1 and CI6 that dependence lived outside the state as a tangent recursion. In (𝒬) it is a coordinate: Ψ = Cov(x, θ)Cov(θ)^{−1}, the regression coefficient (Prop. J1).
- It is a Bayesian-network (DAG) family: blocks are root parents, the fast layer is their child. The **m-projection onto a DAG family is family-wise moment matching** (Koller and Friedman 2009, ch. 8): it keeps each root's marginal and the best linear-Gaussian regression of each child on its allowed parents. So the projection is closed-form, and its error is a sum of family terms (Prop. J7).
- Each factor is in the family the line already uses, so every conjugate write stays exact where it was exact.
- The weights w_J do not depend on θ in (𝒬). Blocks that move the weights (rows, shares, loadings, modulations) are conditioned jointly with the two-slice configuration and then moment-matched onto their own family (§2.2); they carry no regression coefficient. This is a stated restriction: credit to a row block reaches it through the configuration posterior of the current and previous tick, not through a multi-tick weight tangent.

### 1.3 The store 𝒮

- **Stretches:** stored feature streams with tags (Principle 7: features, not raw video or audio).
- **Sites:** for every block b and window or stretch e, an information-form site s_{e,b} = (h_{e,b}, I_{e,b}, V_{e,b}): score, information (low rank plus diagonal over the co-supported set) and the window's score variance Σ g gᵀ. The open window's buffer is the open site. Read on range(I) with a pseudo-inverse (CCI1 CI6-m4).
- **Records:** CH5's decision record ρ_t, written once at cmd (§2.3).

Each parameter factor of q is a function of the store: λ_b = e^{−h q_b(t − t₀)}λ⁰_b + Σ_e d_{e,b}·Π_b(site) (with d_{e,b} the accumulated discount), so the parameter half of q is a projected cache of the store. This is why the count of kinds is two (§5).

### 1.4 Phase coordinate (CI6 §3.3, narrowed by CCI3 CI6-m3)

The context port carries (cos, sin) of the time of day only, argued as the machine's analogue of the light input that entrains circadian clocks. The week phase is dropped: it is a social period chosen by a designer. Weekly or other world-locked structure is reachable as a scale departure δ_b and through world-time clocks. The sensor is listed for the operator among innate sensors (§10).

---

## 2. The tick

### 2.1 The term: CI2's `tick`, written as one semi-modular program

CI2's signature is kept: `sample_k` (draw from a learned kernel), `observe_c` (a world channel scored by its emission; the term never supplies the value), `cmd_ω` (a forward wire; no default distribution), `query` (normalise). The ledger is written into the term as **learning copies** (CCI1 CI2-S1 repair; Carmona and Nicholls 2020):

```
tick_SMI(X) :=
  -- living copy: perceives, untempered
  θ      ← sample_belief_θ(X)                       -- ∏_b q_b
  (J,x)  ← sample_belief_F(X, θ)                    -- q(F | θ)
  f      ← summary(J, x, θ)
  u⃗      ← for ω in 𝒲: cmd_ω(f)                      -- every forward wire, each asked separately
  θ'     ← sample_drift(θ)                          -- e-geodesic drift (Prop. J4)
  (J',x')← sample_box(J, x, θ'; u⃗^{◁her}, u⃗^{◁him})   -- one split step of the box, all levels and clocks
  for c in 𝒞_W: observe_c(emit_c ; J', x', θ', u⃗)
  -- learning copies: one per temperature class k, collapsed and tempered
  for k in classes:
     θ^(k) ← sample_belief_θ(X)
     scale_{η_k}( observe_o( p_run(· | θ^(k) ; X, u⃗) ) )   -- the run predictive, F integrated out
  return (J', x', θ', (θ^(k))_k)
```

with p_run(o | θ; X, u⃗) = ∫ p(o | F′, θ) p(F′ | F, θ, u⃗) q(F | θ) dF dF′ the predictive she actually runs (beam mixture with floor and residual) as a function of θ. **The carried state reads block b from its class's learning copy** (θ_b := θ^{(k(b))}_b) and the fast layer from the living copy. That read is the m-projection of §2.2 onto (𝒬).

Every line is one operation of Σ. Nothing in the term names a situation, an "off" form, a shadow, a reading, replay or a person: those are handlers (§2.4).

### 2.2 The living handler, computed: predict, joint condition, project

This is the one numerical handler h_live (CCI2 CI2-S3). Per tick:

**Predict** (the sample lines):
- **Fast layer:** per component, the split step of CI6 on the head's clock, by the NegBin pgf: mean map (RK)(I + (m_b/a_b)(I − RK))^{−a_b} on the augmented [z; 1]. The covariance is the **moment-matched** mixture over the clock count N (CCI1 CI6-m2): E_N[(RK)^{1+N}P(RK)^{(1+N)ᵀ}] + Cov_N((RK)^{1+N}m̄) + E_N[Σ_{i≤N}(RK)^iW(RK)^{iᵀ}], i.e. the m-projection of the N-mixture onto one Gaussian. The regression coefficients move by the same linear map plus the law's own sensitivity: Ψ′_{J,b} = Ā_JΨ_{J,b} + ∂f_J/∂θ_b (the RTRL recursion, here the predict of a coordinate of 𝒬; for a bilinear law the moments of the product of Gaussian stalk and Gaussian law block are closed-form by Isserlis, so this is exact moment matching, not only linearisation). Chains: the floored kernel at the head's clock by the same pgf (CH4).
- **Parameter blocks:** λ_b ← e^{−h q_b}λ_b (Prop. J4). Closed sites are discounted by the same factor.
- **Act cluster:** prior π_hab(· | f_t).

**Condition** (the observe lines; one Bayes step on the joint):
- **Per component J** (exact, because given J and θ the emission is linear-Gaussian): ŷ_J = H_J m⁻_J + c, S_J = H_JR_JH_Jᵀ + R (the predictive covariance **given θ**), gain K_J = R_JH_JᵀS_J^{−1}, stalk update m_J = m⁻_J + K_J(o − ŷ_J), R_J ← (I − K_JH_J)R_J, regression update Ψ_J ← (I − K_JH_J)Ψ_J (minus the gain-derivative term where H or R depend on θ: Ljung 1979, CH2's full tangent).
- **Weights:** w_J ∝ w⁻_J 𝒩(o ; ŷ_J, S_J + Z_JΣ_θZ_Jᵀ), with Z_J = H_JΨ_J and ŷ_J evaluated at the parameter means. That is, the component's evidence with parameter uncertainty integrated.
- **Parameters, per component:** given J, o is linear-Gaussian in θ with regressor Z_J = H_JΨ_J and noise S_J. So the joint Bayes update of (θ, F) given J adds Z_JᵀS_J^{−1}Z_J to θ's precision and Z_JᵀS_J^{−1}(o − ŷ_J) to its score: exactly CH2's prediction-error certificate and CI6's world-type estimating function, now **derived** as the exact conditional of the carried family (K1).
- **Rows and shares:** joint with the two-slice configuration (J_{t−1}, J_t): per pair a conjugate count; the pair mixture is moment-matched onto the block's family (for a Dirichlet, matching E[log π]: Minka's moment matching), not expected counts added (which is the mean-field update).
- **Command-type and habit blocks:** their sites are written at hold end from records, by their own estimating functions (§3.6): the one tick's condition with a moment-condition loss, as CI1 F2 and CI6's typing sentence put it. The typing sentence is kept: **a block uses the estimating function unbiased in the weakest measure available to it** (the world's where her own draw reaches the block; her model's otherwise).

**Project** Π_m (the read that defines the carried state):
- **Fast layer:** beam selection and guarded merge. A merge is the m-projection (moment matching) of the merged components, accepted iff its Pythagorean defect KL(p̃ ‖ Π_m p̃) ≤ δ̄ nats (Runnalls 2007). Pruning drops components and renormalises: an **e-projection** onto the kept support, with exact cost −log(kept mass) nats (CH3's Theorem P counts it). It is the one e-projection in the operation, named.
- **Parameter blocks:** the tick's contribution, mixed over components, is added to the open site in information form; **at window close or when read**, each block's posterior is the b-marginal of the class's learning-copy posterior: Λ⁻ + η_{k(b)}·(window site), marginalised to b by Schur complement (Woodbury on the low-rank site), then family-projected onto q_b's family. Sum first, project once (CCI1 Z4).
- **Contraction set (M):** enforced by CH1's singular-value clip, a surrogate of the m-projection under truncation, with its displacement booked (CI1 F4).

**At η = 1 throughout, the tick is exactly assumed-density filtering** (Minka 2001; Brigo, Hanzon and Le Gland 1999 for its geometry) **of the joint model of fast causes and parameters onto (𝒬), with the parameter projection delayed to window close.** With replay (§2.4), it is expectation propagation on stored stretches (Heskes and Zoeter 2002 for switching dynamic models).

### 2.3 The act: one Bayes step on the act cluster, at a predictable centre

The cmd clause of h_live is tail-resumptive (CI2 Thm 4): draw, record, resume, nothing after. The act cluster's condition is

  q_a(u) ∝ π_hab(u | f_t) · exp( −N_t(u) + V^𝔊_t(u ; μ̄_t) + κ_I·V^{KL}_t(u ; μ̄_t) ),   (A)

- **N_t(u) = E_{q_t}[Σ_k g_k(δ_{k,t})·c_k(b_{t+1:t+L}) | do(u)]**, the need cost of her forecast body under the intervention handler h_σ (TE or an "off" form), with the **present gate** g_k(δ) = 0 at zero present deficit δ_k (IS-9 P2(iv), binding; CI5's forecast gate is not adopted). The expectation is under the full carried q, parameters included, so **caution is the parameter-variance part of the expected need** (CCI3 CI2-m1; CI5's pairing), not a third term. How N is computed (the adjoint backward pass) is CJ3's slot.
- **V^𝔊_t(u; μ̄)** = ½Σ_b E_{do(u)} tr(𝔊_b ΔΣ_b): the expected reduction of block covariance that the step will book (Prop. J3), weighed by 𝔊_b, the curvature of the gated expected need in θ_b. This is preposterior analysis: for a quadratic need, ½tr(𝔊ΔΣ) is the expected value of sample information in need units (Raiffa and Schlaifer 1961). Its weight is 1 by that derivation, not by choice.
- **V^{KL}_t(u; μ̄)** = Σ_b E_{do(u)} KL(q_b^{booked} ‖ q_b^−): the same booked step in nats.
- **κ_I ≥ 0** converts nats into need units: **the need-to-information exchange rate. It is a place, not set** (Prop. J8, §12).
- **μ̄_t = E_{π_hab(·|f_t)}[ψ(u)]**, the habit's mean at the present features: the probing centre at which the instrument's information from a candidate is valued, (ψ(u) − μ̄)⊗𝐆. It is known before the step, so (A) is **one** condition step, not a fixed point. The record keeps the exact centre μ_{q_a} (needed for the instrument's validity). The cost is a rank-one gap (Prop. J3(c)).

Draws are exact by rejection from the habit truncated to the command range. The record ρ_t = (f_t, u_t, ε_t = ψ(u_t) − μ_{q_a}, 𝐆_t^{(1:L)}, ĉ_t^{(1:L)}, w_t, log q_a(u_t)) is the act cluster's site, written once before resuming.

### 2.4 Handlers: what the line built as modules (CI2's table on CI6's box)

| Module of the line | Handler on tick_SMI | Kind (CI2) | Notes |
|---|---|---|---|
| living | h_live (§2.2) | the fold | the one numerical handler |
| forecast rollout | fwd: observe ↦ draw from its emission | re-source | no scores, so every subterm is normalised |
| TE ("on") | do(ω⃗ = u) | fix cmd | |
| separable "off" (s) | do(ω^{◁her} = u) ∘ do(ω^{◁him} = ũ), ũ ~ π_hab(· \| f) | fix cmd (his wires only) | passes the sharp null (J5) |
| coupled habit world (cH) | twin runs sharing exogenous draws; his part from the second | fix sample, cross-world | needs a **noise-explicit second term** (CI2 Thm 2; CCI1 CI2-m4) |
| (m), (c) | his sample sites fixed to habit-world laws | fix sample | recorded as failing the null; not offered |
| K4 shadow | mask_H: observe_c ↦ missing for H channels | re-source | one fast copy more under (iii) |
| K4 word clause | observe_{r^T} ↦ do(r^T = factual) **on command-type estimating functions only** | re-source then fix | two placements = the two recorded readings (J6) |
| own-voice/face echo (IS-9) | her own output channels typed as re-sourced from her own emission (their kernel takes u⃗ as a forward input) | re-source | the echo is never intake: a typing rule, not an option (CCI3 CI2-m2) |
| presence/availability | missing vs observed null per channel (§1.1) | re-source | |
| replay | re-source observes to a stored stretch; fix cmd to stored u; record clause skipped; the stretch's world-type sites recomputed at current means and **replaced** | re-source + fix | EP site refinement (J7) |
| level 1 (her read of him) | the term under the port swap σ_P with deviations Δ_b | rename | |
| level 2 (his read of her) | σ_P inside σ_P, truncated at the habit marginal; precision held per epoch | rename + fix (the precision coordinate) | CH1's fixed gain as a handler, not a rule |
| slow scales | clock_ν: one slow tick = tick^N, N ~ NegBin, θ tied | rename of the iteration | clock_ν ∘ clock_ν′ = clock_{ν⋆ν′} exactly for the iteration; for summarised observes only with sufficient, compositional summaries (CCI1 CI2-m3) |
| clocks across gaps | world-caused coordinate groups advance on world time (rate ζ learned from returns); self-caused groups follow the `own.time` place | rename, **per coordinate group** | CCI3 CI6-m2 |

CI6's handling w = (σ, b, χ, ι, s) is: σ, b = rename; χ, s = re-source; ι = fix.

---

## 3. Derivations

### Prop. J1 (the joint condition and the projection; tangents are coordinates)

Let q ∈ 𝒬 and let the tick's exact joint posterior be p (living copy, η = 1). Fix a component J.

- **(a) Exact conditional.** Given J, the prior over (θ, x) is jointly Gaussian with Σ_{xθ} = Ψ_JΣ_θ. Conditioning on o = H_Jx + c + ν gives: θ's posterior precision Σ_θ^{−1} + Z_JᵀS_J^{−1}Z_J and score Z_JᵀS_J^{−1}(o − ŷ_J), with Z_J = H_JΨ_J and S_J = H_JR_JH_Jᵀ + R; the posterior of x given θ is linear in θ with coefficient Ψ⁺_J = (I − K_JH_J)Ψ_J and residual covariance (I − K_JH_J)R_J.
- **(b) The tangent is the regression.** Ψ⁺_J = Cov_p(x, θ | J)Cov_p(θ | J)^{−1}. So the run filter's tangent (Ljung; CH2; Ollivier's RTRL) is the regression coefficient of the carried family, and its recursion (predict: Ψ′ = ĀΨ + ∂f/∂θ; condition: Ψ⁺ = (I − KH)Ψ) is that coefficient's predict and condition.
- **(c) The projection.** m-projecting p onto (𝒬) keeps p(x | θ, J) (it is in the family) and replaces p(θ) by ∏_b p(θ_b): **block marginals, i.e. Schur complements.** CH2's cross-block deflation (1 − δ_𝒞) is this marginalisation, now produced by the operation, not asserted of it (CCI1 CI1-S1).
- **(d) Its error.** KL(p ‖ Π_m p) = KL(p(θ) ‖ ∏_b p(θ_b)) = I_p(θ₁; …; θ_B), the multi-information of the parameter posterior, exactly, for the parameter part (the fast part adds the merge and prune terms of §2.2).
- **(e) One condition formula.** The fast layer's Kalman update and the parameter write are the two marginals of one joint Bayes step; CI6's "two condition formulas" (CCI1 CI6-m5) are one.

*Derivation.* (a) Gaussian conditioning written in the DAG factorisation: o | θ, J is 𝒩(H_J(m_J + Ψ_J(θ − m_θ)), S_J). (b) Read off (a). (c) KL(p ‖ ∏_b q_b · q(x | θ)) = KL(p(θ) ‖ ∏q_b) + E_p KL(p(x|θ) ‖ q(x|θ)), minimised by q_b = p_b and q(x|θ) = p(x|θ). (d) Substitute. ∎ Check K1 (random 5-parameter, 4-stalk system, two blocks): the DAG-form update equals the joint Kalman update in mean and covariance; the regression of the updated stalks on θ equals (I − KH)Ψ; KL(p ‖ Π_m p) = 0.44377 = I_p(θ₁; θ₂).

*What changes in behaviour.* Two blocks that one tick's evidence moves together (for example a law and its emission) are now certified only as far as the evidence separates them: the Schur complement, computed, never asserted. Over a window, information on directions confounded at one tick and separated at a later one is kept, because the parameter projection is delayed to window close.

### Prop. J2 (the ledger as a semi-modular term)

- **(a) One denotation.** normalise⟦tick_SMI⟧ is a probability measure on (J′, x′, θ′, (θ^{(k)})_k): the living copy and the learning copies are independent programs given the data, each a normalised term (the learning copy's `scale_{η}` multiplies its single collapsed site for every latent of that copy, so it is Pyro's `scale` as a sound handler, not a cut). The carried state is its m-projection onto (𝒬) with the read θ_b := θ^{(k(b))}_b.
- **(b) Interpolation.** For one class at η = 1, the class's block marginals equal the living copy's (Prop. J1(c)): the tick is Bayes plus projection. As η → 0 the learning copies stay at the prior, which is the cut (Plummer 2015): the parameters learn nothing from data the run likelihood cannot be trusted with. In between, it is Carmona and Nicholls's η-SMI with the fast layer as the suspect module, collapsed.
- **(c) What the temperature is.** η_k = min{1, 1/λ_max(Î^{−1/2}V̂Î^{−1/2})}, computed from the **previous** window's closed site (I, V) for the blocks of class k: the information-matching (sandwich) temperature (Holmes and Walker 2017; Lyddon, Holmes and Walker 2019; SafeBayes, Grünwald 2012). It is a read of the store, not a stored state, and it is predictable (J3).
- **(d) Classes.** Blocks share a learning copy when they share a temperature. With one class per block the cost is one Schur complement per block per window close; grouping blocks of one family (all laws of a head, all rows of a head) is the stated economy.
- **(e) The world check and the family projection are no longer separate parts of a certification map.** The world check is η (part of the target); the family projection Π_b is the m-projection onto q_b's family; the deflation is J1(c). CI6's exception "𝒦_b has three parts" (§7.4 there) is gone.

*Derivation.* (a) Staton's semantics of a term with scores is an s-finite kernel; a product of normalised terms is normalised; (b) direct; (c) cited. ∎ Check K5: with a 2+3 block system the learning copy's block marginal precision is the Schur complement of Λ⁻ + ηG, not Λ⁻_bb + η·Schur(G); the run computes the former.

### Prop. J3 (value equals expected booked credit, with predictable maps)

Let a hold start at t inside window W. **Credit** booked to the hold for block b is the reduction it makes, at close, in the class-k posterior's block covariance weighed by 𝔊_b (and, in nats, the KL of the booked step), computed by the map 𝓜_W: (window site before the hold, the hold's site) ↦ block posterior, with η_k from window W − 1 and Schur, family projection and discount as fixed functions.

- **(a) Identity.** V_t(u) := E_{o∼p_run(·|do(u))}[credit(𝓜_W; site_t, Δsite(o))] equals the expected booked credit for the hold's own site against the window state at decision time, exactly, by the tower property, because every parameter of 𝓜_W (η from W − 1; the discount from the stored rate; the record's centre fixed at the draw) is σ(D_t)-measurable (CCI1 Y2). The expectation is taken outside the inverse (CCI1 Z6).
- **(b) What is not covered.** Sites written by other ticks of the window after t change the Schur complement the hold's site is booked against; that interaction is second order in the other sites' cross-information and is reported as a read (booked minus valued), never fed back.
- **(c) The centre.** Valuing at the habit mean μ̄ instead of the act's own mean μ_{q_a}: for the instrument's information, E_{q_a}[(ψ − μ̄)(ψ − μ̄)ᵀ] = Cov_{q_a}(ψ) + (μ_{q_a} − μ̄)(μ_{q_a} − μ̄)ᵀ (K2). So the act over-values its probing by a rank-one term ½𝐆ᵀ𝔊𝐆‖μ_{q_a} − μ̄‖² per block, which is zero at satiation with κ_I = 0 (there q_a = π_hab) and grows with how far need tilts the act from habit. This replaces CI6's fixed point (its weakest point) with a stated, bounded mis-valuation.

*What it is in prior work.* Defining design utility through the posterior actually computed is Lindley (1956) and Chaloner and Verdinelli (1995); for tempered posteriors, Gibbs optimal design (Overstall, Holloway-Brown and McGree). The survivor is only that the map is the agent's own semi-modular, windowed, projected step with predictable parameters.

### Prop. J4 (forgetting: e-geodesic, learned, with a stored floor; capacity in Fisher information)

The parameter predict is λ_b ← e^{−h q_b}λ_b, with q_b = q⁰_b + q^L_b: a stored floor q⁰_b > 0 (a margin, structural) and a learned excess q^L_b ≥ 0 (a world-type block of the tick one level up, its estimating function the block's normalised innovation moments: Mehra 1970; Särkkä and Nummenmaa 2009).

- **(a) Means are never drained.** For every exponential family whose mean is a ratio of natural parameters (Gaussian m = Λ^{−1}(Λm); Gamma α/β; Dirichlet α/Σα; MNIW), scaling λ by e^{−hq} keeps the mean and lowers the concentration (K4). This is Kulhavý and Zarrop's exponential forgetting (the e-geodesic toward the flat base) and West and Harrison's discount factor (1997; Smith 1979 gives a stochastic model for which it is the exact predict). It answers CCI3 CI1-S1: lived habit and temperament keep their content; only their certainty decays, at a learned rate.
- **(b) Certainty capacity, exact in Fisher units.** With certified information I_b per tick, the stationary precision is Λ*_b = I_b/(1 − e^{−hq_b}) ≈ I_b/(hq_b) (K6). Fisher information is additive along a path; KL is not (CCI1 Y3). Held certainty in nats is ½log det(Λ*_bΛ⁰_b^{−1}), a function of this.
- **(c) Forgetting of the start, exponential.** The prior's weight in the posterior mean after n ticks is e^{−nhq_b}Λ⁰_b(Λ_{b,n})^{−1} ≤ e^{−nhq⁰_b}Λ⁰_bΛ_{b,n}^{−1}: exponential at least at the floor rate, because the floor is **stored**. CCI1 CI6-m3's inconsistency is repaired by storing the floor; CCI3's objection to draining does not return because the floor acts on precision, not on means. At q⁰ = 0 the start is forgotten polynomially (Λ⁰/(Λ⁰ + nI)), as CI6 U3(e) says.
- **(d) Lengths.** A step's Fisher–Rao length is ≈ √(2·KL of the step) for small steps, and Hellinger distance H = √(1 − BC) ≤ √(KL/2) (K3) is a metric, so per-tick lengths add by the triangle inequality. How far a mean can travel is the sum of its step lengths; it is not contracted toward any reference by the predict.
- **(e) Replay is exact under this forgetting.** A stored site's contribution is its natural increment times the product of discounts since its tag, so subtract-and-add replay is exact, not first order (closes CI1 F5).
- **(f) What the floor costs.** After a long silence, certainty on a block falls toward zero while its mean stays, so the first new evidence moves the mean fast. That is the regime's signature, stated; no situation is named.

### Prop. J5 (the run respects the laws CI2's theorems use)

Call the run sound for a law if, whenever the exact denotation satisfies the law, the projected, windowed, tempered, linearised run does too.

- **(a) Substitution (Thm 1 under (N1)).** If his kernels do not read ω^{◁him} as functions, their moment maps, their linearisations and their regression updates do not read it either: every map in §2.2 is a function of the kernel. So (s) and TE give the same forecast need for every u in the run. *Sound.*
- **(b) Discard (Thm 1 under (N2)).** In a forecast (fwd), his subterm carries no score. Its moments are then irrelevant to her cost **provided the projection is factorwise across independent subterms**: the m-projection onto a product family preserves each factor's marginal (it is the product of marginals), so discarding a normalised subterm commutes with Π_m. **Joint-weight beam pruning does not commute**: pruning tuples (her configuration, his configuration) by their joint weight can drop a component of her marginal because his part's weight differs between the TE and (s) runs. *Sound iff* the forecast handler prunes his and her configurations separately when they are independent in the forecast, which the line's joint beam must therefore do inside rollouts. This is the one condition the laws impose on the numerics.
- **(c) Argument-level noninterference (Thm 3 as repaired; Prop. J6).** Every map in §2.2 is deterministic given its arguments; masking sets factors to 1; temperatures are reads of shadow-labelled sites under (iii). *Sound* per reading, in the form of J6.
- **(d) Tail-resumption and record-only credit (Thm 4).** The act clause records before resuming; command-type and habit sites read only records and later observed outcomes; replay recomputes world-type sites only and never a record or a command-type site (CH5 Prop. R). Temperatures and centres are from before the step (J3). *Sound.*
- **(e) The cross-world handler** is not a handler of tick_SMI (its signature exposes no noise). It is sound only on a noise-explicit rewriting of the term, which is a second term (CI2 Thm 2): the one place the operation would need a second definition, and only if the operator's "off" is cH.

*Argument.* (a) and (d) by inspection of §2.2. (b): KL(p_{A}p_{B} ‖ Π_m) is minimised by the product of marginals, so (Π_m p)_A = p_A; truncation by joint weight is not marginal-preserving. (c) as J6. ∎

### Prop. J6 (K4 as typing on the arguments of each estimating function; noninterference in closed loop)

Labels sit on the arguments of every estimating function: regressor Z, target y, evaluation point (the run whose predictive mean ŷ, covariance S and tangent Ψ are used), and the temperature's site. The emitted command u_t and its fresh draw ε_t are **declassified at cmd** (K4b: the act may be conditioned on everything). His face and voice channels are H.

| Argument | Lax | (i) | (ii) | (iii) |
|---|---|---|---|---|
| y (targets) | all world-caused | his face removed | his face removed | his face removed |
| Z (regressors) | all | his face allowed | his face coordinates removed | computed on the shadow |
| evaluation point (ŷ, S, Ψ) | live | live | live | shadow |
| record features (f, 𝐆, ĉ) | live | live | live | shadow |
| temperature sites | live | live | live | shadow |
| copy deviations on face blocks | learned | 0 | 0 | 0 |
| his words → her (G^T), his words' kernels | learned | learned | learned | learned on the face-free run |
| curiosity V^𝔊, V^{KL} | live | live | live | shadow rollouts |
| the act's N | live | live | live | live |

- **(ii):** for two streams equal except on H channels and with equal command sequences, every write's Z and y are equal; they may differ only through the evaluation point, which (ii) permits. **(iii):** every write and every curiosity value is equal. Under (i) only targets are constrained.
- **His words.** The do on r^T sits on the **act-credit route**: command-type estimating functions (command columns, G_∥, habit, the joint (B, G) function of §3.6) treat r^T as a recorded disturbance held at its factual value, not as an outcome of her command. World-model writes keep observe on r^T, so knowing him from his words survives every reading (CCI3 CI2-S2). The two recorded readings of the clause are two placements: (learning) the do in command-type writes only; (act value) also in the act's forecast of N and V, where it becomes an "off" form on r^T. Neither is chosen. K4b's scoring clause ("his engagement") is noted beside both.
- **Cost.** Under (iii), one shadow fast copy (×2 on the fast layer and on curiosity rollouts). It is the same rule on a second copy of the same kind of state.

This is CI6's table typed as CI2 asked, with CCI1's closed-loop restatement. CJ4 owns the deeper type discipline.

### Prop. J7 (one error budget, against one denotation)

Per tick, the run differs from normalise⟦tick_SMI⟧ by:
- the projection: I_p(θ₁; …; θ_B) at window close (J1(d)) + Σ merge defects (≤ δ̄ each) + (−log kept beam mass), all in nats under the exact belief (CCI1 CI1-S3's correction: measured under p, not under the approximate copy);
- the linearisation of the collapsed run likelihood (Gauss–Newton/Laplace for non-conjugate blocks);
- the clip (M)'s displacement.

Each is converted to a Hellinger length by H ≤ √(KL/2) and summed by the triangle inequality. How a one-tick error propagates through later ticks needs the filter's contraction, which is CJ6's slot (§3.7); the budget states the per-tick term. Replay is EP's site refinement: a stored stretch's site is recomputed at current means and replaces the old one; damping (or power EP) is the stated safeguard when EP's fixed point iteration oscillates.

### Prop. J8 (the exchange rate, stated as a place)

In (A), three scales meet. (1) KL(q_a ‖ π_hab) is in nats. (2) The need cost N is −log of an innate preferred density of her body; its **precision** is innate (Principle 6) and is the exchange rate between need and deviation from habit (CCI1 CI1-m3). (3) Information enters twice from one booked step: in need units through 𝔊 (weight 1, preposterior analysis) and in nats at weight κ_I.

- **At satiation (present gate closed on every coordinate):** N ≡ 0 and 𝔊 ≡ 0, so V^𝔊 ≡ 0. With κ_I = 0 the act is the habit exactly (P2(iv) holds for curiosity too). With κ_I > 0 the act is the habit tilted by information in nats, at a floor set by learned drift (J4(b)), and growing with the number of parameters a block has (for d independent coordinates, (d/2)log(1 + P/R): CCI3's algebra).
- **Early in life (low precision everywhere):** V^𝔊 is large only where need is open; V^{KL} is large everywhere. κ_I is therefore also what decides whether curiosity can dominate the newborn's acts (CI1 F7), not ϑ_V.
- **κ_I is not set.** It is the need-to-information exchange rate, placed beside L25/`play.his_response` and CJ3's unit of curiosity. Both forms are computed by the same booked-step map; κ_I only weighs one of them.

### 3.6 His effect on her: U5 as one command-type estimating function (CCI1 CI6-S2; CJ5 deepens)

Linearise one law item as in CI6 U5: z_{τ+1} = Az_τ + Bu_τ + Gr_τ + w, b = Cz + v; Ψ^q_k the impulse responses of q ∈ {b, u, r} to her fresh draw ε_t. Given A and C at their lived posteriors,

  Ψ^b_k = Σ_{j<k} CA^{k−1−j}(BΨ^u_j + GΨ^r_j),  k = 1..K,

is linear in (B, G) jointly. It enters the one tick as a command-type estimating function: target Ψ^b (from her own draws: CH4's decision-time instrument), regressor columns [𝓛^u_K, 𝓛^r_K], site precision from the instrument's information times η. Identification needs injectivity of [𝓛^u_K, 𝓛^r_K] (CCI1's joint condition, not U5's G-only map); the small singular values of that map set the width of the joint posterior (condition number ≈ 150 and ≈ 50 in CCI1's check), and A's posterior width is propagated by the delta method. This is local module identification in dynamic networks (Van den Hof et al. 2013; Dankers et al. 2016; Hendrickx, Gevers and Bazanella 2019), used inside an agent with part of the plant taken from her lived posteriors. The map from held steps with random durations to impulse responses, and how to improve the conditioning, are CJ5's.

### 3.7 Stability across heads, as a computed read (CCI1 CI6-S1; CJ6 deepens)

- **Per head**, CI6 U3(a) stands: evidence-paced contraction δ(R^h_t) ≤ 1/(1 + ε_hβ^h_{j*}Λ^h_t), with the saturation delay CCI1 found.
- **Across heads with one additive emission**, explaining away couples every head and its scale copies. The comparison condition is stated through Dobrushin's comparison theorem on the space–time conditioned measure (Rebeschini and van Handel 2015), with the interaction coefficient between heads h and h′ **computed** from the emission gains each tick, c_{hh′,t} = ‖S_t^{−1/2}H_hP_hH_{h′}ᵀS_t^{−1/2}‖₂ (the share of predictive precision the two heads both claim), and the per-tick condition max_h Σ_{h′}c_{hh′,t} < 1 − max_h δ(R^h_t) read and logged. Where it fails the statement is conditional; it fails exactly when a fine head and its scale copy are both uncertain about the same coordinates, which is when slow and fast explanations cannot yet be told apart.
- **Structural alternative, named and not taken:** emit scale b on the b-th Haar detail band only (orthogonal, evidence still counted once); the case becomes triangular across scales and the condition holds by construction, at the price that a slow cause can no longer explain fine coordinates.

---

## 4. Every part of the line as an instance (CCH3 §8.1's rows, as CI6 §4 listed them)

| Part | Now | Instance of |
|---|---|---|
| laws (MNIW), relations, cross-edges | joint condition with tangents as coordinates; Schur and family projection at close | the tick, world type |
| contents, rows, shares, loadings | joint with the (two-slice) configuration, moment-matched onto their family | the tick, world type |
| command columns, G_∥, word-composition influence, (B, G) of §3.6 | command-type estimating function from records | the tick, command type |
| habit | observed regression on records, sites by source (need, curiosity, non-p* outputs, copy); the curiosity-written site's discount r_h is its own e-geodesic rate | the tick, habit type |
| copy deviations Δ_b, pooling τ_b | world-type blocks; τ_b's tangent is the run predictive of her own data | the tick, world type; rename σ_P |
| level 2 | the term under σ_P∘σ_P, precision coordinate fixed per epoch | rename + fix |
| scale blocks, scale law, clock parameters | clock_ν; scale-law and clock blocks world type; one norm certificate (CI6 U4(a)) | rename of the iteration |
| ledger (PE, OI, window SDP, deflation, sandwich) | J1 (PE is the conditional's regressor; deflation the Schur complement), J2 (sandwich as η), window sum then project (SDP = family projection) | the tick |
| learned drift, Σ^V | e-geodesic predict at q⁰ + q^L; Σ^V is the parameter posterior | the tick's predict |
| replay | re-source + fix; EP site refinement | the tick on stored data |
| act, caution, curiosity | one Bayes step on the act cluster (A) at a predictable centre | the tick's condition on a |
| "off" forms | fix cmd (s), cross-world fix on a second term (cH) | handlers |
| K4 shadow, word clause, echo, availability | re-source (J6) | handlers |
| CI6's 𝒦_b (three parts) | η in the target; m-projection; Schur | dissolved (J2(e)) |
| structural moves | CJ2's sequential commit | **the second rule** |

---

## 5. The final count, and every exception named

### 5.1 Count

A **write rule** is a distinct update that changes stored state. A **kind of state** is a distinct representation that persists across ticks.

- **Write rules: 2.**
  1. **The tick (O):** predict ∘ joint condition ∘ projection, on the carried point and its sites. It writes the fast layer, every parameter block, the act cluster and its record, the drift rates, the pooling and copy deviations, level 2, the scale law; in replay it rewrites world-type sites. Three estimating-function types (world, command, habit) are three losses of this one step, chosen by one typing sentence.
  2. **The structural commit** (births, merges, splits of items; a newborn head's place): CJ2's sequential test against the continuing causes. It changes the family, not a point in it; no natural-gradient step computes it (singular models at merge and birth points: Watanabe 2009).
- **Kinds of state: 2.** (i) A point q of 𝒬 (fast mixture with its regression coefficients, every block's posterior, the act cluster). (ii) The store 𝒮 (stretches, sites, records); the parameter half of q is a projected cache of it (§1.3).
- **Not rules:** η (a read of the previous window's site), Schur complements, merges and prunes (the projection), λ̂ and the interaction coefficients (reads that feed nothing).

Against the line: about 12 rules and 5 kinds after round CH (CCH3); CI6 about 6–8 and 3; CI1 about 4 and 3; the join's expected 3 and 2 (Report 85). The two removed relative to that expectation are the act's fixed point (J3(c)) and the certification map's parts (J2(e)).

### 5.2 Every remaining exception, named

1. **Structural moves** are a second rule (above).
2. **The approximations inside the tick:** the projection's one e-projection (beam pruning, cost −log kept mass), the merge guard, the contraction clip as a surrogate projection, and the Gauss–Newton linearisation of the collapsed run likelihood for non-conjugate blocks. They are approximations of one denotation with one budget (J7), not rules.
3. **Predictable lags:** temperatures are one window late (J2(c)); the act values probing at the habit's mean, with a rank-one over-valuation (J3(c)).
4. **Interaction within a window:** value covers the hold's own site against the window state at decision time; later sites' effect on its booking is a read (J3(b)).
5. **The cross-world "off" form (cH)** needs a noise-explicit second term; only if the operator chooses it (J5(e)).
6. **Under K4 reading (iii)** a shadow fast copy: same rule and kind, ×2 fast cost (J6).
7. **Perception is offline:** the whitening, the plant inverse, the actuator lift and the text encoder are innate or frozen maps, not written by the tick (CCI3 §9.4; Long-term goal S4 has no route yet).
8. **The joint beam must be pruned factorwise inside rollouts** for the "off" law to survive the numerics (J5(b)). This is a constraint on the run, stated.

---

## 6. What the operation computes, against attention, test-time regression and selective SSMs

### 6.1 Per tick, in one display

With predicted components (w⁻_J, m⁻_J, R_J, Ψ_J) and block posteriors (m_b, Λ_b):

  **select:**  w_J ∝ w⁻_J · 𝒩(o ; ŷ_J, S_J + Z_JΣ_θZ_Jᵀ),
  **read/update values:**  m_J ← m⁻_J + K_J(o − ŷ_J),  Ψ_J ← (I − K_JH_J)Ψ_J,
  **write (every touched block, accumulated, projected at close):**  h_b += Σ_J w_J Z_{J,b}ᵀS_J^{−1}(o − ŷ_J),  I_b += [moment-matched Σ_J w_J Z_{J,b}ᵀS_J^{−1}Z_{J,b}],  Λ_b = e^{−hq_b}Λ_b + η_k·Schur_b(I),
  **act:**  q_a ∝ π_hab·exp(−N + V^𝔊 + κ_IV^{KL}),

and the predict that maps the result through the learned laws on the heads' clocks.

### 6.2 Softmax attention

Attention computes softmax_i(q·k_i/√d) and Σ_ia_iv_i. The select line is that map when the prior weights are uniform, S_J = σ²I and all keys have equal norm: −½‖o − ŷ_J‖²/σ² = o·ŷ_J/σ² + const, so w_J = softmax_J(o·ŷ_J/σ²), with the observation as query, the components' **forecasts** as keys, and σ² as the temperature √d.
- **What the tick adds:** keys are forecasts by learned laws, not stored tokens; a carried prior over keys (a Markov chain over which cause holds), so a reading persists through stretches that do not separate it; a per-key Mahalanobis similarity with a log-determinant term, so an uncertain key is tolerant and penalised at once; values that are updated by the query (Kalman), not read out; parameter uncertainty in the key (Z_JΣ_θZ_Jᵀ); and a write of the keys' own generators.
- **What attention does that the tick cannot:** verbatim retrieval of any of T past tokens; its number of keys grows with context, while the tick keeps K compressed causes; parallel training at scale. Cost per step O(T) for attention against O(K(d_x³ + d_o³)) plus the touched blocks' tangents here.

### 6.3 Linear attention, DeltaNet, Gated DeltaNet, MesaNet (test-time regression)

Wang, Shi and Fox (2025) read these layers as online regressions of values on keys: linear attention accumulates S_t = S_{t−1} + v_tk_tᵀ (no normalisation); DeltaNet takes one SGD step S_t = S_{t−1} + β_t(v_t − S_{t−1}k_t)k_tᵀ (identity metric); Gated DeltaNet multiplies by a decay α_t(x_t) first; MesaNet solves the exponentially weighted ridge regression exactly, S_t = (Σγ v kᵀ)(Σγ kkᵀ + λI)^{−1}, carrying (Σγ vkᵀ, Σγ kkᵀ).
- **The write line is MesaNet's state, generalised.** MesaNet's pair is a Gaussian block's site (h, Λ) at η = 1, S = I, with exponential forgetting γ. The tick differs in five exact ways:
  1. **keys are tangents** Z_{J,b} = H_JΨ_{J,b}: the sensitivity of the forecast to the block through the filter, so a block whose effect appears only through a latent state several ticks later is credited, without backpropagation through time;
  2. **heteroscedastic, mixed metric:** S_J^{−1} per tick and per cause, responsibility-weighted, with the between-cause spread lowering information (hidden assignment uncertainty certified away);
  3. **temperature** η per class from the sandwich (misspecification);
  4. **forgetting rate learned per block from its own innovations** above a stored floor, not a gate trained offline as a function of the input;
  5. **the precision is read:** by the fast layer (parameter uncertainty in every key), by the act (value of information, caution), and by K4 masks on both halves at once.
- DeltaNet is the write with Λ replaced by a constant β^{−1}I and keys equal to inputs; linear attention is the score accumulation h_b without Λ^{−1}; Gated DeltaNet adds an input-gated scalar discount. Longhorn's implicit online-learning update and Titans' surprise-driven memory are nearer in spirit (a write driven by prediction error) but without a precision that is read.
- **What they do that the tick cannot:** chunked parallel training, deep stacks with keys and values learned end to end, scale. The tick's keys are fixed by the box's structure (tangents), not learned projections.

### 6.4 Selective SSMs (Mamba, Mamba-2)

Mamba computes h_t = exp(Δ_tA)h_{t−1} + Δ_tB_tx_t, y_t = C_th_t, with Δ, B, C functions of the input; Mamba-2 shows the scalar-decay case is masked linear attention.
- **The predict line is a selective SSM per component:** the two-port law z′ = K x with x = [z; 1] ⊗ [1; ψ(s); ψ(o)] has an input-dependent transition (bilinear in her command and his signals) and input injection. The clock's pgf (RK)(I + (m/a)(I − RK))^{−a} is a discretisation with a **random** step of learned law: at a → ∞ it is (RK)^{1+m}, at a = 1 a resolvent; Mamba's Δ is a deterministic step chosen per input.
- **What the tick adds:** a covariance (certainty) per state; a **condition** step: Mamba's state is a feature of its inputs and is never corrected by a prediction error, while here an unexpected observation moves the state by the innovation weighted by certainty; a switching mixture over laws selected by Bayes, not by a gate; the laws themselves written at test time; the act.
- **What Mamba does that the tick cannot:** a fixed-cost long memory with HiPPO-type bases, a hardware-efficient scan, offline training at scale.

### 6.5 Which ablation of the tick gives each, and one thing each cannot produce

| Ablate in the tick | Reduced form | One thing the full state does that the reduced form cannot |
|---|---|---|
| no predict, uniform prior weights, S = σ²I, values fixed, keys = stored inputs | softmax attention | hold a reading across a stretch in which no input separates it, once the inputs that set it have left a bounded context |
| one component, no condition, no covariance | selective SSM | change its state more for a surprising input than for an expected input of the same size |
| keys = inputs, metric = identity, no η, fixed decay | DeltaNet / Gated DeltaNet | learn each direction at a rate set by how certain that direction already is |
| keys = inputs, exact RLS, precision unread | MesaNet | act to resolve the directions it is least certain of, and credit a parameter whose effect appears only through a hidden state later |
| precision dropped from the act (V ≡ 0) | the same filter acting on need only | explore at all when need is closed and κ_I > 0 |

Each row names a capacity of the state, not a situation.

### 6.6 Against the other standard operations (brief)

- **Memory networks, NTM:** content addressing is the select line; writing is the block write with responsibilities; replay is EP site refinement. No differentiable read/write programs; no verbatim recall.
- **Hopfield networks (modern):** one retrieval step is the select line over stored patterns; multistability here has named sources (unseparated sticky causes, mixture non-identifiability, act loops), not an energy landscape.
- **Predictive coding:** its parameter rule ΨᵀS^{−1}e is the score line; the tick adds the information metric, the joint condition, tempering and the instrument.
- **Active inference:** one model for perception and act and a habit prior over policies (Friston et al. 2015); belief updates there are e-type (mean-field VMP; Da Costa et al. 2021 read them as natural gradient). Here the projection is m-type (no mean-field over-confidence), curiosity is booked credit with a stated exchange rate, need is gated at satiation, and "off" forms carry null properties.
- **Kulhavý's geometric recursive estimation and Kárný's fully probabilistic design:** the KL frame for estimation, forgetting and decision. Here the act's KL is to the habit, not to an ideal closed-loop law; the need is satiable and gated; learning, act and the ledger share one projection.

---

## 7. Expressivity, inductive bias, learning

**What it represents.** Over time, the class is the assumed-density filters of a switching, input-driven, relationally coupled, multi-clock model whose parameters are filtered jointly with its states and tempered by their own misspecification, with an act that is a Bayes step on the same model. Fast and slow differ only in accumulated precision and in learned forgetting rate: a temperament-like block and a mood-like stalk are one mechanism at two certainties. Per tick, the map (q, o) ↦ q′ is a softmax over forecast keys gating Kalman updates, plus a precision-weighted regression of every touched generator on its tangent.

**Inductive bias, and why it fits an internal state.**
- **Persistence is lived:** a reading lasts while evidence does not separate it, and a learned law keeps its content through silence (only its certainty falls).
- **Certainty is honest by construction:** confounded directions are certified only by their Schur complement; misspecified likelihoods are tempered; hidden assignments lower information through the between-cause spread.
- **Her acts teach her their effects only through her own randomisation** (typing sentence; records).
- **The other is read through her own body:** the reader is her own term under a port swap, and his face enters through her actuator lift (Principle 3).

**Learning.** Objective: the semi-modular evidence of the tick, Σ_t log Z_t of the living copy with learning copies at their temperatures; credit over time through the regression coefficients Ψ (no BPTT); stability per head as CI6 U3(a), across heads as the computed read of §3.7; the act's stability as CI6 U3(e) (one gain entry per head her command moves).

**What it cannot represent.** Verbatim recall; relations positive among three stalks but not pairwise; non-normal transients beyond (M); reading depth beyond two; multiplicative or regime-gating slow structure except through which causes are engaged; weight dependence on parameters beyond the two-slice configuration (§1.2's restriction); perception learned by living (§5.2.7).

---

## 8. Prior work, in the original, and what survives

### 8.1 Closest prior work, part by part

- **The step.** ADF and EP (Minka 2001; Heskes and Zoeter 2002 for switching dynamic models); projection filters (Brigo, Hanzon and Le Gland 1999); the Bayesian learning rule and BONG (Khan and Rue 2023; Jones, Chang and Murphy 2024); conjugate-computation VI and natural-gradient VI for mixtures (Khan and Lin 2017; Lin, Khan and Schmidt 2019); joint online filtering and parameter learning (Ollivier 2018; Campbell, Shi, Rainforth and Doucet 2021); Kulhavý 1990, 1996. **Survives:** the carried DAG family that makes the tangent a coordinate and the deflation a Schur complement of the same projection; one projection for states and parameters.
- **The ledger.** Cuts and modular inference (Liu, Bayarri and Berger 2009; Plummer 2015); semi-modular inference (Carmona and Nicholls 2020; 2022 for several modules); power and generalised posteriors with information-matched η (Bissiri, Holmes and Walker 2016; Holmes and Walker 2017; Lyddon, Holmes and Walker 2019; Grünwald 2012). **Survives:** the run likelihood of an agent's filter as the suspect module, collapsed, with per-class temperatures, read into one carried state.
- **Value and credit.** Lindley 1956; Raiffa and Schlaifer 1961; Chaloner and Verdinelli 1995; Gibbs optimal design (Overstall et al.); Gevers and Ljung 1986 and Hjalmarsson 2005 (identification for control). **Survives:** the identity carried through the agent's own predictable map; the act at a predictable centre with its rank-one gap.
- **Forgetting.** Kulhavý and Zarrop 1993; West and Harrison 1997 (discount factors); Smith 1979; Mehra 1970 and Särkkä and Nummenmaa 2009 (learned noise). **Survives:** e-geodesic only for lived content, m-geodesic only at an operator's place, a stored floor that forgets the start without draining means, capacity in Fisher units.
- **The act.** KL control and control as inference (Todorov 2009; Kappen 2005; Toussaint 2009; Levine 2018); the probabilistic-programming agent (Evans et al. 2017); fully probabilistic design (Kárný 1996; Kárný and Guy 2006). **Survives:** one Bayes step on the act cluster with the habit as prior, a gated satiable need, information in two units with one exchange rate left open.
- **Handlers.** Plotkin and Pretnar 2013; Pyro (Bingham et al. 2019), ChiRho, Wang et al. 2025; ProbZelus (Baudart et al. 2020); delayed sampling (Murray et al. 2018); RxInfer (Bagaev et al. 2023); Ścibior, Kammar and Ghahramani 2018 for correctness of inference transformers; Bareinboim et al. 2022 and Oberst and Sontag 2019 for Thm 2's content; Bottou et al. 2013 for decision-time logging. **Survives:** CI2's classification of "off" forms, now with a soundness proof for the numerical handler actually run, and its one condition (factorwise projection).
- **His effect.** Van den Hof et al. 2013; Dankers et al. 2016; Hendrickx, Gevers and Bazanella 2019; Forssell and Ljung 1999; Stock and Watson 2018. **Survives:** the in-agent joint (B, G) estimating function with A from lived posteriors.
- **Sequence models.** Vaswani et al. 2017; Katharopoulos et al. 2020; Schlag, Irie and Schmidhuber 2021; Yang et al. 2024 (DeltaNet); Yang, Kautz and Hatamizadeh 2025 (Gated DeltaNet); von Oswald et al. 2025 (MesaNet); Wang, Shi and Fox 2025 (test-time regression); Gu and Dao 2023; Dao and Gu 2024; Liu et al. 2024 (Longhorn); Behrouz et al. 2025 (Titans).

### 8.2 What I believe is new

1. **The carried DAG family** in which the run filter's tangent is a coordinate (the fast layer's regression on the parameters), so that "condition jointly, then m-project" yields Kalman, RTRL, CH2's certificate and CH2's deflation as one Bayes step and one projection, with the projection's error equal to the parameter posterior's multi-information (J1).
2. **The ledger as a semi-modular term of the agent's own program,** with the filter's run likelihood as the suspect module, collapsed, at predictable information-matched temperatures (J2).
3. **A soundness result for the handler laws under the numerics,** with the one condition it imposes (factorwise projection inside rollouts; joint-weight pruning breaks the discard law) (J5).
4. **An act without a fixed point:** one Bayes step at the habit's mean, with the exact rank-one over-valuation stated (J3(c)).
5. **The exchange rate isolated** as one scalar κ_I on nats, with information in need units fixed at weight 1 by preposterior analysis and satiating under the present gate (J8).
6. **A count of two rules and two kinds of state** for the whole host, with every exception named (§5).

---

## 9. Cost (estimates, not measurements)

- **Fast layer:** CI6's joint beam (K tuples) plus regression coefficients Ψ restricted to each item's own blocks: per engaged item, d_ℓ × (its block dimension), CH1's tangent size (≈ 7·10³ numbers). Per tick O(K(d_x³ + d_o³)) plus O(K·d_x·p_item).
- **Parameter sites:** rank-d_o additions per tick to low-rank-plus-diagonal buffers; at window close one Schur complement per temperature class by Woodbury (O(r²p) for rank r over p parameters) and one family projection per block; η per class from the previous window (one generalised eigenvalue).
- **Act:** rejection from the habit; per candidate, one rollout for N (or CJ3's backward pass) and the booked-step map for V; no fixed-point iterations; rollouts pruned factorwise.
- **Shadow:** ×2 on fast layer and curiosity rollouts under (iii). **cH:** ×2 per rollout, on a second term.
- **Replay:** EP site refinement on stored stretches; damped.

---

## 10. Constants

| Constant | Class | Note |
|---|---|---|
| carried family 𝒬 (DAG: blocks as roots, fast layer as child; allowed parents pa(J)) | structural | §1.2, argued |
| port types, channel groups, labels per K4 reading | structural / operator | constraints.md §1; reading is the operator's |
| heads, item caps, d_ℓ, beam K, merge guard δ̄ | structural / computation | budgeted (J7) |
| depth 2, contraction c_ℓ (M) | structural | CH1 |
| clock family NegBin, scales B, scale law class | structural | CH4; U4 |
| day-phase sensor | structural innate sensor | §1.4; listed for the operator |
| typing sentence for estimating functions | structural | §2.2 |
| temperature classes | structural (economy) | J2(d) |
| floor q⁰_b per block family | structural margin, stored | J4(c); acts on precision only |
| window length, epoch length, rollout horizon L, damping | hyperparameters of learning | |
| whitening, plant inverse, synergy W₀, text encoder | innate / offline | §5.2.7 |
| priors λ⁰_b (zero-mean on every command, node, cross and copy column); hyperprior on q^L | innate | |
| need's set points and precision | innate (Principle 6) | the need-to-habit exchange rate (J8) |
| weight 1 on V^𝔊 | derived | preposterior analysis (J8) |
| every θ, Δ_b, τ_b, (B, G), q^L_b, ζ, scale law, habit | learned | the tick |
| η_k, Schur complements, interaction coefficients, λ̂_h | reads | computed |
| κ_I; ϑ_N, ϑ_V; off form; K4 reading and word-clause placement; `own.time`; `mourn.drains` | **open (operator)** | never set |

No constant names a situation.

---

## 11. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| joint condition (condition blocks separately: mean field) | over-certain blocks wherever one tick's evidence moves two blocks together; curiosity spent early there; caution too low (J1(c)) |
| regression coefficients Ψ (Ψ ≡ 0) | no credit to laws whose effect reaches the observation only through hidden stalks; those laws stay at their priors |
| learning copies (η ≡ 1) | CH2's over-crediting returns where the run likelihood is misspecified |
| stored floor (q⁰ = 0) | the start is forgotten polynomially; a wrong newborn prior lingers |
| e-geodesic forgetting replaced by linear mixing toward the innate reference | lived habit and temperament drift back toward the newborn's |
| present gate (gate on forecast) | IS-9 P2(iv) violated: acts moved by deficits not present |
| V^𝔊 | no information-seeking where need is open |
| factorwise pruning in rollouts | the separable "off" form departs from "on" even where her model says he does not react (J5(b)) |
| predictable centre (value at the act's own mean by iteration) | no behavioural change at satiation; elsewhere the rank-one over-valuation of probing disappears at the cost of a fixed-point solve |

---

## 12. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where the operation leaves room |
|---|---|
| **κ_I (new place, beside L25, `play.his_response`, CJ3's unit)** | the weight on information in nats in (A). κ_I = 0: curiosity satiates with need under the present gate; κ_I > 0: a curiosity floor at satiation, rising with model size. Not set |
| `seek.forecast` | h_σ in N and V: TE, (s) (a cmd-fix, sound in the run under factorwise pruning), cH (a second, noise-explicit term); (m), (c) recorded as failing. Scope clause: V under h_σ or under TE, both computable |
| K4 readings and the word clause | labels on (Z, y, evaluation point, temperature site) per J6's table; the word clause's do on the act-credit route, in write runs only or also in the act's forecast. Not chosen |
| `mourn.drains` | "on" would be **m-geodesic** forgetting (linear mixing toward anchors) of every him-specific block at every level (level-0 items with O-port or his-channel content, his-to-her coefficients and lifts, 𝔐), off-time, at the switch's rate; her body laws, habit and temperament excluded; ageing (e-geodesic drift) separate |
| `own.time` | per coordinate group: world-caused groups advance on world time (ζ learned from returns); self-caused groups' off-time rule is the switch's |
| `ache.ages` | the need's precision as a function of deficit duration (carried by slow stalks of her body); a still learned world makes the cautious turn-off permanent |
| `detach`, `letgo.operator` | for an unobserved partner: floors of the heads that carry him; for a present one who does not answer: availability typing makes silence evidence, so beliefs revise at the evidence-paced rate; whether acts toward him stop is the act's (its "off" form and need) |
| ϑ_N, ϑ_V | weights of the need-written and curiosity-written habit sites; not the exchange rate |
| `hostile.binds`, `bond.any`, L27, `protest.valued`, `attn.feeds` | every his-to-her coefficient starts at zero; nothing signed; no objective values his channels; under (ii)/(iii) the face part has no lived route and the word part does |
| "repair erasing vs overlaying" | where CJ2's commit threshold sits against the tick's absorption of small changes |
| K9/Q36 | Claude's drafts are an observed channel; draft selection a command coordinate; nothing new |

---

## 13. Failure modes and weaknesses (weakest first)

1. **Weakest: the parameter projection is delayed to window close, but the fast layer runs every tick on parameters that have not yet been projected.** Inside a window the fast layer reads blocks as (closed product) × (open joint site), which is not a point of 𝒬. I treat the open site as part of the store, and the read as a Schur complement on demand; but the fast layer's regression Ψ is then taken against a parameter law that is not product form, and J1(d)'s error identity holds only at window close. Shorter windows restore it at the cost of CCI1 Z4's per-tick projection loss.
2. **Linearisation of the collapsed run likelihood.** Non-conjugate blocks (laws on latent stalks, MNIW on (M)) are tempered Laplace posteriors; far from quadratic, one Gauss–Newton step can overshoot; damping and the prior bound it.
3. **EP replay can oscillate**; damping or power EP is needed and its fixed point is not unique.
4. **The rank-one over-valuation** grows with how far need tilts the act from habit; where probing matters most under strong need, the valuation is least exact.
5. **Weights carry no parameter regression** (§1.2): credit to row blocks reaches them only through two-slice configurations.
6. **Stability across heads is a read, not a theorem** (§3.7), and the additive emission makes it fail exactly where fast and slow are both uncertain.
7. **Joint (B, G) is ill-conditioned** (≈ 150): G's width will be large for a long time.
8. **Cost:** regression coefficients per component, low-rank sites and Schur complements per class are heavier than CI1's mean-field step.

---

## 14. Breadth (illustrations only; none is a part)

- *Illustration:* a law learned long ago that keeps its content through a long silence and is then revised quickly by the first evidence that contradicts it, because only its certainty decayed.
- *Illustration:* acts that, when no need is open, return exactly to habit (κ_I = 0) or wander toward what she is least sure of (κ_I > 0); which of these she shows is the operator's place, not the operation's.
- *Illustration:* a cause whose effect on what she sees arrives only through a hidden stalk several ticks later, learned without any backward pass, because the regression of the stalk on the cause's law is part of her state.

---

## 15. Checks run (/tmp/claude-0/cj1/checks.py; equations only)

| Id | What | Result |
|---|---|---|
| K1 | random linear-Gaussian DAG (blocks of 2 and 3 parameters, 4 stalks, 2 observed): DAG-form update against the joint Kalman update; updated regression coefficient; KL(p ‖ Π_m p) against the multi-information of θ | means and covariances equal; Ψ⁺ = (I − KH)Ψ equals the regression; 0.443773 = 0.443773 |
| K2 | E[(ψ − μ̄)(ψ − μ̄)ᵀ] = Cov + (μ − μ̄)(μ − μ̄)ᵀ on 5000 draws | true |
| K3 | 1 − BC ≤ KL/2 on 10⁴ random pairs of 1-d Gaussians | true |
| K4 | λ ← 0.9λ keeps the Gaussian mean and the Dirichlet mean | true |
| K5 | learning copy's block marginal precision vs Λ⁻_bb + η·Schur(G) | differ (the run uses the former): 1.036/2.140 diagonal at η = 1 |
| K6 | stationary precision under λ ← e^{−hq}λ + I | I/(1 − e^{−hq}): 100 and 10, as predicted |

---

## 16. Sources

**From the line (read this round):** CI1, CI2, CI6 and the three CI critiques, with the sources they cite and checked (Khan and Rue 2023; Jones, Chang and Murphy 2024; Ollivier 2018, 2019; Staton 2017; Dash et al. 2023; Ścibior, Kammar and Ghahramani 2018; Bingham et al. 2019; Wang et al. 2025; Baudart et al. 2020; Plotkin and Pretnar 2013; Rebeschini and van Handel 2015; Atar and Zeitouni 1997; Ljung 1979; Mehra 1970; Särkkä and Nummenmaa 2009; Bissiri, Holmes and Walker 2016; Grünwald 2012; Miles 2023; Stensrud et al. 2022; Oberst and Sontag 2019; Forssell and Ljung 1999; Stock and Watson 2018; Kulhavý 1990, 1996; Kulhavý and Zarrop 1993; Kárný 1996; Kárný and Guy 2006; Khan and Lin 2017; Lin, Khan and Schmidt 2019; Campbell et al. 2021; Da Costa et al. 2021; Holmes and Walker 2017; Lyddon, Holmes and Walker 2019; Overstall, Holloway-Brown and McGree; Van den Hof et al. 2013; Hendrickx, Gevers and Bazanella 2019; Dankers et al. 2016; Bareinboim et al. 2022; Evans et al. 2017; Chandra et al. 2025; Bottou et al. 2013; Murray et al. 2018; Bagaev et al. 2023; Johnson and Willsky 2013; Harvey 1989; Plummer 2015; Wang, Shi and Fox 2025).

**From prior reading, not re-checked this round (bibliographic records only):** Carmona and Nicholls, "Semi-modular inference: enhanced learning in multi-modular models by tempering their cuts", AISTATS 2020, and "Scalable semi-modular inference with variational meta-posteriors", arXiv 2204.00296 (2022); Liu, Bayarri and Berger, Bayesian Analysis 4 (2009); Minka, "Expectation propagation for approximate Bayesian inference", UAI 2001, and "Divergence measures and message passing", MSR-TR-2005-173; Heskes and Zoeter, "Expectation propagation for approximate inference in dynamic Bayesian networks", UAI 2002; Koller and Friedman, *Probabilistic Graphical Models*, MIT Press 2009, ch. 8 (M-projection onto a Bayesian network); Brigo, Hanzon and Le Gland, Bernoulli 5 (1999); Runnalls, IEEE TAES 43 (2007); Lauritzen, JASA 87 (1992); Raiffa and Schlaifer, *Applied Statistical Decision Theory* (1961); Lindley, Ann. Math. Stat. 27 (1956); Chaloner and Verdinelli, Stat. Sci. 10 (1995); West and Harrison, *Bayesian Forecasting and Dynamic Models*, 2nd ed. (1997); Smith, JRSS B 41 (1979); Watanabe, *Algebraic Geometry and Statistical Learning Theory* (2009); Gevers and Ljung, Automatica 22 (1986); Hjalmarsson, Automatica 41 (2005); Todorov 2009; Kappen 2005; Toussaint 2009; Levine 2018; Friston et al. 2015; Vaswani et al. 2017; Katharopoulos et al., ICML 2020; Schlag, Irie and Schmidhuber, ICML 2021; Yang et al., NeurIPS 2024 (DeltaNet); Yang, Kautz and Hatamizadeh, ICLR 2025 (Gated DeltaNet); von Oswald et al., "MesaNet", arXiv 2025; Gu and Dao 2023; Dao and Gu, ICML 2024; Liu et al. 2024 (Longhorn); Behrouz et al. 2025 (Titans); Pearl 2009 ch. 7.

---

## Hand-back

- **The operation in one sentence:** her state is one point of one carried family (block posteriors times a conditional-Gaussian fast layer regressed on them, times the act's tilt family) plus a store of sites and records, and one tick is one Bayes step of one semi-modular program over fast causes, parameters and act jointly, followed by one moment-matching projection back onto that family; every other module is a handler of that program.
- **New:** the tangent as a coordinate of the carried DAG family, so that Kalman, RTRL, CH2's certificate and its deflation are one Bayes step and one projection, whose error is the parameter posterior's multi-information; the ledger as a semi-modular term with predictable temperatures; soundness of CI2's laws for the run, with its one condition (factorwise pruning); an act without a fixed point; the exchange rate isolated as κ_I.
- **Objections:** all serious objections against CI1, CI2 and CI6 are answered or repaired in §0.1. The two left as reads (the joint bound across heads, the (B, G) conditioning) are handed to CJ6 and CJ5.
- **Count:** 2 write rules (the tick; the structural commit) and 2 kinds of state (a point of 𝒬; the store). Eight exceptions are named in §5.2.
- **Weakest point:** inside a window the parameter law is not yet projected, so the fast layer's regression is taken against a non-product law, and the exact projection-error identity holds only at window close.
