# DB1: One lived record, read by its Lovász extension. The join is written once around two sentences. **What lasts is written from one life:** every learner takes the sites of the life she actually lived, at weight 1, and a memory a need opens files beside each site a key measured in that label's own life (the copy's innate cost, not a learned gate value), together with the gap between that key and her lived deficit. **Need reaches the present by one read:** every need-dependent quantity the act consumes is a set function S ↦ q(S) over which needs act, and the act reads its Lovász extension at the present gates, Λ_μ[q] = Σ_S (min_{k∈S} μ_k)·Δ_S q = ∫₀¹ q({k : μ_k ≥ u}) du. That one read already is DA3's min-gated value pieces, DA2's comonotone read, DA1's visibility at the minimum, DA4's stakes and label gates, and the join's labelled-memory gate; written once, it needs only the |O_t| + 1 sets on the chain of her sorted gates, it is a convex mixture of nested lives, and every dividend that holds a closed need gets weight exactly 0. The recorded reading of IS-9's "world" is never a fork: on each axis the cell is a predicate or a query coordinate on the one record (exposure: a presence predicate; voiced words: a presence predicate on Claude's window; her body: the gap column). Every stored quantity is per path in every cell; the only residue in any cell is the present gate read on her body at the strict body cell, which no operation removes. Perception is DA5's synthesis attention inside a Metropolis–Hastings kernel, exporting likelihoods, reading his state through her own need-free habit with his identity and a retargeting map as nuisance; DA4's priced read chooses the proposal mixture, so need buys where she looks and never what she believes. Need's worth is DA3's first-exit value with absorption at the present only, computed by dynamic programming on her own need-free model. Versions (DA2) are only covariates, views and checks: no version learns, and the act's beliefs are the actual life's. Claude's reinterpretation reaches lasting memory in every cell through per-version drafts drawn from the batch it already writes. 2 write rules, 2 kinds of state; 8 exceptions folded, 14 apart. Nothing is added.

Designer DB1, round DB (deepening; full pace), 2026-12-14. Slot (00-brief.md, DB1 row; deepens DA1 + DA2–DA6): *the join keyed on one life. DA6's split keys (a copy key with a copy query, plus a lived-gap column), holding IS-9 per path in every body cell. DA5 as the perceive step. DA3's need-worth at the present only. DA4's priced read. Claude's lasting reach in every cell of the "world" reading. Every contradiction among DA1–DA6 settled; the final count; nothing new added.*

**Read (binding).** Round DB's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles 1–10); problem-internal-state-v2.md (the IS-9 table); constraints.md §§1–3 with the 2026-12-01 annotations (K9, K13); report.md (the summary after round DA, Report 103, the open-questions list with its context notes, including the three axes 𝔡, 𝔳, 𝔟). Round DA: DA1 and DA6 in full; DA2 §§0–3, DA3 §§1–3, DA4 §§0–3, DA5 §§0–4 (the operations, objects and propositions; the rest skimmed); critic-CCDA1.md, critic-CCDA2.md and critic-CCDA3.md in full.

**Independence.** I read no other round-DB design.

**Sources.** Two web searches, records and abstracts only, nothing downloaded: Berman, Rannen Triki and Blaschko 2018 (the Lovász-Softmax loss, CVPR; checked) and Grabisch 1997 (k-order additive fuzzy measures, Fuzzy Sets and Systems 92: 167–189; checked by record: the Choquet integral in Möbius form is Σ_T m(T)·min_{j∈T} g_j). Everything else is from the round-DA critics' checked records or prior reading, marked in §12.

**No validation.** Seven short equation checks in /tmp/claude-0/db1/chk.py, output in chk.out (§11). Each evaluates a formula on random or fixed numbers. None models her, another party or a situation.

**Words.**
- *Per path:* hold the world record W and the tape U fixed, rewrite a need's whole past; the quantity is unchanged (CY2's sense).
- *Version S:* the value a quantity takes when only the needs in S ever tilted, on the shared world inputs and tape (DA2). [K] is the lived life, ∅ the need-free twin, R(b) a memory's own copy.
- *Cells.* The recorded reading of IS-9's "world" has three axes (Report 103): 𝔡 exposure (cells 0, strict); 𝔳 her voiced words in Claude's window (P, S); 𝔟 her own body's consequences of her commands (lived, present, strict). **This design names no reference cell.** Each axis enters as one predicate or one coordinate on the one record (§2.1), every proposition is stated per cell, and the build runs whichever cell the operator's reading names.

---

## 0. The operation

Her state is the join's X_t = (q_t, 𝒮_t): a point of the carried family 𝒬⁺ and the store. Two rules change it: the tick and the commit. What is new in this writing is only how the join's existing parts are seen to be two operations, one on each side of the state.

**The write side (what lasts): one record, keyed in the label's own life.**

  record: every site s of the lived life enters every learner b with T(s) ⊆ R(b) at weight 1 (c = 1);   (ONE)
  key: κ^b_s := ĉ_{R(b)}(x^{[R(b)]}_{t_s}),  ĉ_k := the innate cost c_k (≥ 0, = 0 exactly on the satiated set), on the label's copy;   (KEY^c)
  gap: Δ^b_s := ĉ_{R(b)}(x^•_{t_s}) − κ^b_s  (stored; fitted and queried only where the 𝔟 cell admits it);   (GAP)
  presence: π^b_s := 1[the act at version R(b) agreed with the act taken over the site's window]  (stored; read only at 𝔡 strict);   (PRES)
  statistics: each slot of b holds conjugate statistics of y on φ = [φ_z, φ_κ, Δ]; the κ-only fit is their sub-block;   (SUB)
  footprint and routing: slot i has a hurdle footprint over (P_b z, κ) (P_b a label-∅ projection); Δ never routes;   (FOOT)
  read: a reader ρ of b gives G_ρ·Σ_i r_i(P_b z_t, q_t)·ŷ_i(z_t, q_t [, Δ_t]),  q_t := ĉ_R(x^{[R]}_t);   (READ^c)

**The read side (what need does now): one present read.**

  Lovász read: Λ_μ[q] := Σ_{S⊆O_t} (min_{k∈S} μ_k)·Δ_S q = Σ_{i=0}^{m} (μ_(i) − μ_(i+1))·q(S_i) = E_U[q({k : μ_k ≥ U})],   (LOV)
     with μ_(1) ≥ … ≥ μ_(m) the open gates sorted, μ_(0) := 1, μ_(m+1) := 0, S_i the top-i needs, U uniform on (0, 1];
  gate: μ_k = 1 − exp(−c_k(x^•)·e^{v_k}), read on her actual body (Prop. B's corner);   (GATE)
  act: π_act(u) ∝ π_hab(u)·exp(−(1/α)·Λ_μ[S ↦ Q_S(x, u)]);   (ACT^Λ)
  perceive: SA inside an MH kernel; proposal mixture q̄ = Σ_c A_t(c)·q_c chosen by the priced read; likelihood exported;   (SA^MH)
  priced read: A^R_t(a | ω) ∝ D^R_t(a)·exp(Λ_μ[s(a, ω)]/λ),  D^R_t the need-free default on fixed nodes, one capacity C per tick.   (PR)

**What each part is in the join** (all existing; §§2.1–2.10 place them):
- (ONE), (KEY^c), (GAP), (SUB), (FOOT), (READ^c): DA6's keyed family with DA1's lived key as the gap row, CCDA1's key on the gate's argument, CCDA2's content-and-key routing.
- (PRES): DA2's presence by act agreement (CCDA2 S2), which is CZ3's agreement windows.
- (LOV): the identity CCDA1 found (§3.2 of its DA3 section) between DA3's min-gated sum and DA2's comonotone read, extended to every need-dependent present input.
- (ACT^Λ): DA3's act with absorption at the present only and Q_S computed on her need-free model (§2.6).
- (SA^MH): DA5 with CCDA1's, CCDA2's and CCDA3's repairs (§2.5).
- (PR): DA4 with the support-admitting solver and fixed nodes (§2.7).

**The one clause, restated.** *Need may be a key, a query or a present Lovász weight; it is never a weight on a site, a filter on a record, a learner's datum or a belief's estimand. Every learner learns from the one life she lived; versions are covariates, views and checks, never learners and never the act's beliefs.*

---

## 1. Objection ledger

The slot deepens DA1 and DA2–DA6, so every serious objection the three DA critics raised against any of the six is answered here: 27 in all.

### 1.1 Against DA1 (6)

| Critic, objection | Disposition | Where |
|---|---|---|
| **CCDA1 S1.** Per-token essential-variable labels make the act's view of her tokens, and wire admission to memories, depend on a closed need's history (vis.py: {twin: 1.0} against {f({k}): 0.6, twin: 0.4}) | **Repaired as CCDA1 gives it, and simplified.** A hidden token is shown with closed needs *zeroed*, never replaced by the twin's arrival: the act sees f(O_{t_τ} ∩ L), L ⊆ O_t. Under (LOV) no draw is needed for a record-free reader: the act's place features are Λ_μ of the token's version trace. Both of CCDA1's histories give the same view (check L4). Wire admission uses per-version drafts d^{(R)} (§2.8) | §2.4, §2.8 |
| **CCDA1 S2.** The lived key is per path only at 𝔟 = lived; a cell-free form exists | **Repaired by swapping, as asked, and by removing the reference altogether.** The copy key and copy query are the form that holds in every cell; the lived key is the gap column with the coefficients of κ and Δ tied (DA1) or free (DA6), fitted and queried only at 𝔟 = lived. The κ-only fit is a sub-block of the same statistics (check L5: difference 2·10⁻¹⁵), so no cell needs a second record | §2.1 |
| **CCDA1 S3.** Keys are gate values under a learned V_θ, so key and query drift apart; the key saturates | **Repaired.** Keys and queries are the innate cost c_k itself, which carries no learned scale; e^{v_k} lives only in the reader's gate. Check L7 shows the drift that is removed (one c maps to 0.632 or 0.808 as v moves). The atom at c = 0 is a hurdle footprint (§2.9) | §2.1 |
| **CCDA2 S1.** Independent per-token uniforms show a descendant without its ancestor (0.25 at μ = ½) | **Removed at the root.** Record-free readers take the Lovász read in law, which has no draw. Where one coherent draw is needed (a consumer that keeps a record), one need-free uniform U_t is shared by every datum at a tick and varies slowly (§2.4), so every token at a read is viewed in one nested life and no descendant is shown without its ancestor | §2.4 |
| **CCDA3 S1.** The reference sits at the permissive cell on all three axes while saying it "decides nothing" | **Repaired by having no reference cell.** Each axis is one predicate or coordinate on one record (table in §2.1); every proposition carries its cell; the three axes are one recorded reading with cells, not three references | §2.1, §4 |
| **CCDA3 S2.** No identity slot (2.67 against 0 at rest); the amortised inverse read uncorrected | **Repaired by DA5's generator** with his identity s_b, a retargeting map and an innate anatomy prior; dreams drawn over (u, s); O_cam and A_inv are a component of SA's proposal, never the read | §2.5 |

### 1.2 Against DA2 (6)

| Critic, objection | Disposition | Where |
|---|---|---|
| **CCDA1 S1.** Nonlinear rows fill all 2^K versions; DROP's losses fall on the versions read most | **Repaired by coarsening to the used lattice and by the chain.** Versions are carried only for used labels and only on the closed-loop reach (§2.3); an unallocated S reads the largest allocated version below it, q(S) := q(π(S)), so every value is some life's value. The act needs, per tick, only the |O_t| + 1 chain sets (check L6: 5 against 31 at |O| = 5) | §2.3, §2.2 |
| **CCDA1 S2.** The act reads a hybrid life as its belief | **Repaired by role.** The act's beliefs are the actual life's (class-1 copies, §2.7). Versions reach the act only as a memory's key-covariate life, a one-tick view of her own token, and the alive-set argument of a forecast made on actual belief, none of which is a belief about the world | §2.3 |
| **CCDA2 S1.** Faceted secure multi-execution, multiverse databases and what-if provenance pre-empt novelty 1 | **Credited and narrowed.** Schmitz et al. 2018 (FSME), Ngo et al. 2018, Marzoev et al. 2019, Deutch et al. 2013 (Caravan), Campbell, Arab and Glavic 2022, Harsanyi 1963, Fréchet–Hoeffding and Goodman's nested random sets. What the join keeps from DA2 is bookkeeping (§2.3), not a claim of novelty | §2.3, §6 |
| **CCDA2 S2.** Versions learn from replies to acts they never took | **Repaired more strongly than asked.** No version learns. Every learner takes the lived record; the exposure cell's strictness is the presence predicate (PRES), so at 𝔡 strict a label-R memory takes only replies to acts its own life would also have taken | §2.1, §2.3 |
| **CCDA3 S1.** At partial gates she acts on an intermediate life | **Repaired by CCDA3's own form, which is (LOV).** The Choquet/Lovász read leans on the lived set in proportion to how open its needs are, and in this join it is applied only to set functions computed on actual belief or to one-tick token views (§2.2) | §2.2 |
| **CCDA3 S2.** A fresh uniform per tick makes the read life flicker | **Removed.** Record-free readers have no draw; the one draw left uses a slowly varying need-free uniform (0.03 flips at ρ = 0.995, CCDA3 X2) | §2.4 |

### 1.3 Against DA3 (3)

| Critic, objection | Disposition | Where |
|---|---|---|
| **CCDA1 S1.** LAT's open-set taint filters sites by other needs' gates; per path only given the body path | **Removed with LAT.** The value pieces are computed by dynamic programming on her need-free model and cached as label-∅ blocks refitted at commits and in replay; there are no lived Bellman sites, so nothing is filtered (§2.6) | §2.6 |
| **CCDA2 S1.** Single-need pieces learn on 0.13 % of ticks | **Removed by the same move** (CCDA2's own repair): every piece is computed from the kernel, which learns from every tick | §2.6 |
| **CCDA3 S1.** Absorption inside the forecast is stricter than IS-9 (1.0 and 1.0 against 17.1 and 3.3) | **Repaired as CCDA3 gives it.** Alive sets A_s = A_0 ∩ O(x_s): needs closed now never count; needs open now count whenever they are open in the forecast. The exact zero sits in the Lovász weight (min μ at the present), not in the value's features. GIVE is restated: IS-9 costs only value read while sated | §2.6 |

### 1.4 Against DA4 (3)

| Critic, objection | Disposition | Where |
|---|---|---|
| **CCDA1 S1.** Warm-started Blahut–Arimoto never admits an item | **Repaired.** A vertex-direction step (Lindsay; Böhning) admits any item with KKT value e_a > 1 + ε_BA at mass ∝ e_a − 1, then BA; the zero threshold ε_D and the maximum-entropy tie-break are stated in A1 | §2.7 |
| **CCDA2 S1.** Rational inattention is already in rounds CL and CK | **Credited and narrowed.** CL2 (Matějka–McKay, Sims's water-filling, the habit as default), CK4, CCL2; Banerjee et al. 2004; Csiszár–Tusnády; Kiefer–Wolfowitz and Laird. What changes against CL2: the default is over items, recomputed per read and never carried; that buys PATH and NOLAST | §2.7, §6 |
| **CCDA3 S1.** Consideration sets move with Monte Carlo draws | **Repaired.** The context law is held on deterministic nodes (sigma points of the conditional-Gaussian predictive, or a quasi-Monte Carlo set keyed on need-free identities), held across ticks, with M ≥ e^C | §2.7 |

### 1.5 Against DA5 (5)

| Critic, objection | Disposition | Where |
|---|---|---|
| **CCDA1 S1.** The prior is counted twice; π_b learned on its own posteriors | **Repaired.** SA *is* the lift block's filtering step, so (OBS-L) does not condition again; other consumers receive likelihood messages (particles weighted by p(o \| 𝔊(h))/q̄(h), no π); π_b is learned by EM on smoothed sufficient statistics of the particle system | §2.5 |
| **CCDA1 S2.** The need tilt's normaliser is unknown, so belief moves with need | **Repaired by the join with DA4.** Need never reshapes a density; it reweights a finite mixture of components with known normalisers (the priced read's channel over components), so the balance heuristic is exact | §2.5, §2.7 |
| **CCDA2 S1.** 32 particles collapse to an effective 1.7 | **Repaired as CCDA2 gives it.** The correction sits in a Metropolis–Hastings acceptance ratio (DDMCMC), whose invariant law is the posterior with one chain; the likelihood is scored on a low-dimensional calibrated summary; linear nuisances are integrated out; ESS and acceptance are reads | §2.5 |
| **CCDA2 S2.** Muscle-space face reading is prior work; anatomy hides a model-class gap | **Credited and repaired.** Sifakis, Neverov and Fedkiw 2005; Bao et al. 2019; Goldman and Sripada 2005; Liberman and Mattingly 1985. s_b is split into his anatomy and an expression-independent retargeting map, so model-class misfit appears as a residual. SA is Goldman–Sripada's generate-and-test; the join's mirroring route is their reverse simulation | §2.5, §6 |
| **CCDA3 S1.** It reads his commands, not his state | **Repaired.** His source gains a latent z_b in her own state coordinates, and her own need-free habit is the prior over his commands, π_hab(û \| z_b) ⊗ his offset | §2.5 |

### 1.6 Against DA6 (4)

| Critic, objection | Disposition | Where |
|---|---|---|
| **CCDA1 S1.** COLLAPSE♯'s span is open-loop; the reach is the closed-loop invariant set | **Repaired.** 𝒦_{¬R} is the smallest coordinate set closed under the tick's generated dependence graph (body and act law) containing the outside tilts' entry points, computed by CZ4's PDG; |𝒦_{¬R}| is a read | §2.3 |
| **CCDA1 S2.** Gaussian footprints degenerate at the key's atom at 0 and drift with V_θ | **Repaired.** Keys on the innate cost; hurdle footprints: an atom at c = 0 with its own mass, times a log-normal on c > 0, with a floored spread | §2.9 |
| **CCDA2 S1.** The read routes slots by need alone | **Repaired.** Footprints are joint over (P_b z, κ); routing and the read use r_i ∝ n_i·H_i(P_b z_t, q_t); outshining follows when content footprints are sharper, and the balance is learned per pool | §2.9 |
| **CCDA3 S1.** No identity slot | As DA1 S2 | §2.5 |

### 1.7 Minor objections, with dispositions

| Source | Disposition |
|---|---|
| CCDA1 m1 (DA1): LK(c) needs y ⊥ j's history \| (z, κ) | Her emitted act's descriptors are part of z. At 𝔡 = 0 they are world once emitted; at 𝔡 strict, (PRES) makes them equal to the version-R act on every present site. Stated per cell |
| CCDA1 m2 (DA1): (INF) double-counts | DA6's DRIFT with Δ_b, the time since the block was last inflated |
| CCDA1 m3 (DA1): "evidence since birth" undefined after Join | DA6's two-part candidate (DROP♯) |
| CCDA1 m4, CCDA2 m3 (DA1); CCDA1 m4 (DA6); CCDA2 m2 (DA5): A_inv read uncorrected | A_inv is a proposal component (§2.5) |
| CCDA2 m1 (DA1): whose reading the cells are | The axes are the operator's recorded reading as Report 103 named them; nothing here is a reading |
| CCDA2 m2 (DA1): E(τ), d♮, D_r and pivotal labels are slices of DA2's trace | Stated: they are the support of the dividends of one token, call or draw (§2.3) |
| CCDA3 m1 (DA1), m3 (DA2): an unvoiced draft lasts untested | "Voiced" is the gap of the wire: whether d^{(R)} = d^{([K])} depends on needs outside R, so it is stored as a gap column and read only at 𝔳 = P with 𝔟 = lived (§2.8). It is a key, not a weight |
| CCDA3 m2 (DA1): 2^{\|O\|} evaluations per token | Reported per tick; computed on the compiled act law's support (DA2's support propagation, an upper bound exact for IS-9) |
| CCDA3 m3 (DA1), m2 (DA2); CCDA1 m3 (DA2): the count absorbs growth | Carried floats per block are stated beside the count (§5) |
| CCDA1 m1 (DA2): fresh U per tick | §2.4 |
| CCDA1 m2 (DA2): DROP leaves negative mixtures | Compaction is coarsening only; every version is a life's value (§2.3) |
| CCDA3 m1 (DA2): readers read different versions | Under (LOV) each reader reads the whole chain in law; with a draw, every reader at a tick shares U_t |
| CCDA2 m1–m3 (DA2) | Credited (§12) |
| CCDA1 m1 (DA3), CCDA3 m3 (DA3): anchored pieces read off their sample; the body corner | Gone with LAT: the pieces are computed for every alive set from the kernel at the present state, so nothing is extrapolated off a sample; deficit features use the κ column only |
| CCDA1 m2, CCDA3 m2 (DA3): one forecast, two policies | The rollout policy is the habit tilted by the Lovász read of the pieces at the forecast's own alive sets and gates (§2.6) |
| CCDA1 m3 (DA3): risk sign from the wall | Stated: a learned sign needs a state-dependent drift in the kernel; the read reports which cause it |
| CCDA1 m4 (DA3) | "To first order" |
| CCDA2 m1–m4 (DA3); CCDA3 m1 (DA3) | Credited: stochastic shortest path, Todorov's first-exit LMDP, Fleming–Soner, Stephens 1981, cut-HDMR, Q-decomposition; fragmentation gone (§2.6); anticipation stays through class-1 forecasts |
| CCDA1 m1 (DA4): M sets structure | Nodes deterministic, M ≥ e^C (§2.7) |
| CCDA1 m2 (DA4): g need-free but contexts follow her acts | g conditioned on her emitted act at 𝔡 = 0; at 𝔡 strict, on the version-∅ act where (PRES) holds |
| CCDA1 m3, CCDA3 m1 (DA4): class-1 against water-filling | Carried class-1 copies stay; the water-filled read sets their per-tick site precision (§2.7) |
| CCDA1 m4, CCDA2 m3 (DA4): pivotal labels | Reads only |
| CCDA2 m1, m2 (DA4); CCDA3 m2, m3 (DA4) | Default credited as an empirical-Bayes prior; no sustained attentional set is a capability given up; C is an innate constant, not the M1's; overt gaze is an act (it lasts only as exposure and in her timing records) |
| CCDA1 m1–m3 (DA5) | The marginal particle-filter density in q_prop stated (O(K·K_prop)); two normalisations (§2.5); resample, then move |
| CCDA3 m1–m3 (DA5) | The label-∅ read has its own proposal mixture (the need-free default); identity from per-person temporal medians or the innate prior only; her voice control set declared in C2, with what lies outside it stated |
| CCDA2 m1 (DA5) | Hybrid predictive coding credited; the correction term separates SA from it |
| CCDA1 m1 (DA6): "path-specific" misnames | Renamed: E[y \| z, κ^{[R]}] over the actual law of Δ and her acts; SPLIT(b) prices it |
| CCDA1 m2, m3 (DA6) | Reworded: a newborn is never pruned. Dilution is stated: the change is learned at the candidate's own Kalman gain (≥ √(q_θ/r) under drift) until a newer part outweighs it; a Join test on the two parts' Bayes factor at ε_N is a row |
| CCDA2 m1, m2 (DA6) | Credited: continuous–discrete Kalman prediction (Jazwinski 1970); Lu, Weiden and Yuille 2009; Lindley 1956, Itti–Baldi 2009 |
| CCDA3 m1, m2 (DA6) | The retrieval price L‖Δ‖ is the price of the strict body cell, not of keying; copies carried as DA2 versions (§2.3) |

---

## 2. The parts, placed

### 2.1 One record, keyed in the label's own life; the cell as a query

**Objects.** For a memory b with label R ≠ ∅, each taken site carries (z_s, y_s, κ_s, Δ_s, π_s): content (with her emitted act's descriptors), reply, the copy key on the innate cost, the gap, and presence. For R = ∅ only (z_s, y_s).

**Why the innate cost.** The gate μ_k = 1 − exp(−c_k e^{v_k}) has a learned scale and saturates at 1; c_k is innate (C2), zero exactly on the satiated set, and unsaturated. Keying on c_k makes key and query measure one quantity on one scale whatever v_k learns (CCDA1 S3). The gate stays the reader's multiplicative factor, where IS-9's exact zero lives.

**Prop. SPLIT^c (one record, three body cells).** Write c^•_R = κ + Δ on R's coordinates.
- **(a) Copy part, every cell.** κ and the copy query q_t are functions of (W, U) and of R's needs only, per path at 𝔡 = 0 (DA6 Prop. ONE), given the copy is carried on the closed-loop reach (§2.3). The κ-only slot fit is the sub-block of the joint conjugate statistics that omits Δ (check L5), so it is exactly the fit a record without Δ would give.
- **(b) Gap part, 𝔟 = lived only.** Fitting and querying Δ (tied coefficients: DA1's lived key; free: DA6's two-key row) reads the lived conditional exactly (DA6 C7). Δ carries outside needs' pasts through her body, so it is admissible only where her body's consequences of her commands count as world once filed.
- **(c) 𝔟 = present.** κ only; the gate read on her actual body at the present is admitted.
- **(d) 𝔟 = strict.** κ only; the present gate read is itself the one route listed (Prop. B's corner; CU6 B(c)), irreducible while costs regulate the body she has.
- **(e) Where the cells agree.** On the region where Δ ≡ 0 (outside the reach of other needs' tilts), all three cells give the same read, and incentive learning's and encoding specificity's warrant holds word for word (Dickinson–Balleine; Tulving–Thomson).
- **(f) Routing never reads Δ.** Footprints and responsibilities use (P_b z, κ) and the κ-only predictive evidence, so which slot a site credits is the same in every cell. Only the within-slot regression may read Δ. The price is slightly weaker routing at 𝔟 = lived, booked in A1.

**The record and the cells, one table.**

| Axis | What the record stores | How the cell reads it |
|---|---|---|
| 𝔡 exposure | every site, with presence π_s per used label | 0: ignore π (every site at weight 1); strict: a label-R memory reads sites with π_s = 1 (agreement windows) |
| 𝔳 voiced words | wire items with per-version drafts and the window's value-presence (§2.8) | P: a call's label is its own essential variables; S: presence of the window at the memory's version |
| 𝔟 her body | κ and Δ | lived: κ and Δ; present: κ; strict: κ, and the present gate read listed |

**Carried point and store.** The store keeps every column every cell needs (κ, Δ, π, drafts), and the carried point runs the cell the build names. Any other cell is a refit from the store at a commit. That is what "the cell is a query on one record" means operationally. No second record exists in any cell.

### 2.2 The Lovász read: need's one present form

**Prop. LOV.** For any set function q on the needs open at t with Möbius dividends Δ_S q:
- **(a) Three forms, one value.** Σ_S (min_{k∈S} μ_k) Δ_S q = Σ_{i=0}^{m} (μ_(i) − μ_(i+1)) q(S_i) = E_U[q(L_U)], L_U = {k : μ_k ≥ U}. The first is Grabisch's Möbius form of the Choquet integral; the second is the Lovász extension on the chain of sorted gates; the third is DA2's comonotone read (check L1: 2.8·10⁻¹⁵ between the first two; 0.004 to the third on a 1 000-point grid).
- **(b) IS-9 per tick and per need.** Every dividend whose set holds a closed need gets weight min = 0 exactly; rewriting all of them leaves the read unchanged (check L2: 0.0).
- **(c) A mixture, not a hybrid.** The chain weights are non-negative and sum to 1 (check L3). So Λ_μ[q] is a convex combination of the values of |O_t| + 1 nested sets. A survival, a distribution or a Gibbs energy so read is a survival, a distribution or an energy (the law of a randomly nested set). At μ = 1_O it is q(O).
- **(d) Cost.** Only q on the chain is needed at a tick: |O_t| forecasts per candidate act instead of 2^{|O_t|} − 1 pieces (check L6: 5 against 31; 8 against 255).
- **(e) Continuity.** Piecewise linear and 1-Lipschitz in each gate in the max norm per unit of the dividends' sizes, so CZ4's in-law stability arguments carry over with min in place of the product.
- **(f) Curvature.** If S ↦ q(S) is submodular, Λ_μ is convex in μ (Lovász 1983). For a forecast of cost, submodularity says relieving one need lowers the worth of relieving another (substitutes). So DA3's Prop. SEP has a precise image here: whether her need-cost is convex in her gates is whether her needs are learned to be substitutes.

**Every need-dependent present input of the join is a Lovász read** (no part is added; each was already one):

| Part | Set function q | Lovász read |
|---|---|---|
| the act's cost (DA3) | S ↦ Q_S(x, u), the forecast with alive set S on actual belief | (ACT^Λ); ROLL: if q is additive, Λ_μ = Σ_k μ_k Q_k, the join's tilt |
| a labelled memory's gate | q(S) = f_b·1[S ⊇ R] | min_{k∈R} μ_k · f_b = G_R·f_b |
| DA4's stakes and label gates | S ↦ s_0 + Σ_{k∈S} s_k, and the labelled monomials | (STK-0) and (STK-R) |
| her token views (DA1, CZ3) | S ↦ the place's survival with the token at f(O_{t_τ} ∩ S) | the act's place feature (§2.4) |
| Claude's labelled pieces on the act | S ↦ the piece's value with the call's needs restricted to S | the wire's pieces (§2.8) |

*Credit.* Choquet 1954; Lovász 1983; Grabisch 1997 (checked by record) and Murofushi–Sugeno 1989 for the Möbius form; Bach 2013 for the Lovász extension in learning; Berman et al. 2018 (checked) for its use as a differentiable layer; Fréchet–Hoeffding and Goodman for the comonotone reading. What this join adds is only the typing: the set function's variable is *which needs act*, the integrand is the present gate vector, and IS-9's exact zero is the extension's zero on a face.

### 2.3 Versions: covariates, views and checks; none learns

**What versions are for.** (i) The copy x^{[R]} gives a memory its key and query (§2.1). (ii) A one-tick version of her own token gives the act its view (§2.4). (iii) The alive-set argument of a forecast (§2.6) is a set of needs counted, on actual belief; it is not a life. (iv) Per-version drafts on the wire (§2.8). (v) The check: CZ4's taint is the Boolean abstraction of the dividends (DA2 ABS-INT), and marks are reads on virtual copies (DA1 NT⁺).

**Prop. NV (no version learns).** Every learner's record is the lived record, at weight 1, restricted only by structural labels and, at 𝔡 strict, by presence. Copies are runs of her declared body program on the shared world inputs; they fit nothing. So CCDA2 S2's fault ("a version learns from replies to acts it never took") has no object, and CCDA1 S2's ("the act reads a hybrid belief") has none either: the act's beliefs are the carried class-1 copies of the lived life (§2.7).

**Representation.** Versioned quantities are held by their dividends (DA2 TR) only where they exist: per used label for copies, per emitted token over its emission-time open set, per call over used labels. Compaction is coarsening, q(S) := q(π(S)) with π(S) the largest allocated version below S, which is version-causal and keeps every value some life's value (CCDA1 S1, m2). The copies are carried on 𝒦_{¬R}, the smallest coordinate set closed under the tick's generated dependence graph that contains the outside tilts' entry points (CCDA1 S1 on DA6); |𝒦_{¬R}| and the used lattice are reads.

### 2.4 Her own tokens

For each token τ she emits, the tick already evaluates f(S) for S ⊆ O_{t_τ} (to find its essential variables). Keep these as the token's version trace, a feature, never a site.

  place feature at t:  𝔓_t := Λ_{μ_t}[S ↦ 𝔓(arrivals with each token τ at f_τ(O_{t_τ} ∩ S))].   (VIS^Λ)

**Prop. VIS^Λ.**
- **(a) Per path in every cell.** If j is closed at t, every chain set excludes j, and f_τ(O_{t_τ} ∩ S) is the same in every history of j: a history where j was open at emission and one where it was closed give the same value (check L4). Class-1 inputs to f are admitted, as for the act itself.
- **(b) In law, the full token is shown with weight min_{k∈E(τ)} μ_k** (E the dividends' support), never below the product.
- **(c) One life at a read.** Every token at a read is evaluated at the same chain set, so a descendant is never shown without its ancestor (CCDA2 Q1 becomes 0), and there is no draw to flicker.
- **(d) The one draw.** A consumer that must take one coherent set (none in the reference; CZ3's per-path survival is kept as a row) takes L_{U_t} with U_t a need-free stationary process with uniform marginal (a Gaussian AR(1) copula on the tape; ρ_U a hyperparameter of computation in A1, any value of which keeps (a) and (b)).

What is lost is the same as DA1's: anticipating a reply to an act a now-closed need essentially shaped.

### 2.5 The perceive step: synthesis attention, repaired

**Sources and generator** (DA5 §1, with three changes).
- His source h_b = (z_b, û_b, s_b, T_b, θ_b). z_b is a latent in her own state coordinates (the lift's). Her need-free habit is the prior over his commands: π(û_b | z_b) = π_hab(û | z_b) ⊗ his offset block (CCDA3 S1). Her need-tilted act law never enters, so her present need is never a weight on what she believes about him.
- Geometry_b = T_b(m(û_b; s_her)) + residual: m is the declared muscle-to-geometry map, T_b an expression-independent per-person deformation transfer (Sumner–Popović) learned by living, s_b his anatomy and albedo (CCDA2 S2). Model-class misfit lands in the residual's heavy-tailed noise, reported, not in identity.
- Dreams for the proposal are drawn over (u, s, T) from the need-free habit and the innate anatomy prior (CCDA3 S2).

**The step.**

  proposal: q̄_t = Σ_c A_t(c)·q_c, components with known normalisers (q_prop, the sleep-trained q_φ's mixture components, O_cam ∘ A_inv as one of them);
  move: for each particle, an independence MH step from q̄_t targeting p(o | 𝔊(h))·π(h), acceptance min(1, [p(o|𝔊(h′))π(h′)q̄(h)]/[p(o|𝔊(h))π(h)q̄(h′)]); resample, then move;
  likelihood: on a declared low-dimensional summary of the frame (a frozen self-supervised patch map or landmarks) with a learned calibrated scale; linear nuisances (room, low-order light) integrated out;
  export: to every other consumer, likelihood messages w̃_i ∝ p(o | 𝔊(h_i))/q̄(h_i); SA itself is the lift block's filter, so nothing re-conditions on its posterior;
  learning: π_b, s_b, T_b by EM on smoothed sufficient statistics of the particle system; q_φ on dreams only (A2's second site).   (SA^MH)

**Two normalisations, two proposal mixtures.** The carried label-∅ particle set uses A^∅, the priced read at μ = 0 (the need-free default). The act's present pool uses A_t at the present gates. Both target the same posterior. Only the label-∅ set is carried (CCDA3 m1 on DA5).

**Prop. Q^MH.**
- (a) For any proposal mixture with the defensive component, the MH kernel leaves the posterior invariant on every chain; need changes mixing, never the target.
- (b) At μ_k = 0 the act's pool is drawn from A^∅'s mixture on the components that need k's stakes do not touch; nothing of k's past reaches the carried set or any block.
- (c) Finite-run error: the acceptance rate and ESS are reads; the need-dependent part of finite-run error is a present effect of an open need (admitted).

*Credit.* DDMCMC (Tu, Chen, Yuille and Zhu 2005); Yuille–Kersten 2006; Gilks–Berzuini 2001; Snyder et al. 2008; Veach–Guibas; Sifakis, Neverov and Fedkiw 2005; Bao et al. 2019; Goldman and Sripada 2005; Liberman and Mattingly 1985; Hinton et al. 1995; Yildirim et al. 2020.

### 2.6 Need's worth, at the present only, planned on her own model

**Forecast with alive sets at the present.**

  Q_S(x, u) = E^{π_gate}_{x,u}[ Σ_{s=0}^{H−1} ℓ_{S∩O(x_s)}(x_s) + V_{S∩O(x_H)}(x_H) ],   ℓ_A := Σ_{k∈A} μ_k,   S ⊆ O_t.   (Q^Λ)

- The kernel is the join's need-free consequence kernel (her body program's declared direct part plus the world-mediated blocks, learned on every lived tick, label ∅).
- The rollout policy π_gate is the habit tilted by Λ_{μ(x_s)}[V pieces over S ∩ O(x_s)]: the gated policy at the forecast's own alive sets (CCDA1 m2, CCDA3 m2 on DA3). Semantics: worth under the regulation of the needs open now, whenever they are open.
- **Cached values.** V_A for used alive sets are label-∅ blocks, refitted by fitted value iteration on dreamed rollouts from the kernel in replay and at commits (the LMDP linear solve at the KL corner). Their content is a functional of label-∅ blocks, so it is per path need-free at 𝔡 = 0, and at 𝔡 strict when the kernel is fitted on present sites (§2.1).
- **The exact zero** is the Lovász weight at the present gate (§2.2), not a feature of V. So she can prefer a satiation that lasts while a need is open (CCDA3 X1: 17.1 against 3.3), and a closed-now need has no term anywhere.

**Prop. Z^Λ.** (a) Per tick: at μ_j = 0 no chain set contains j, so j's cost, tilt and worth are absent. (b) Per need and per path, in every cell: Q_S reads actual belief (class 1), label-∅ kernel and value blocks, and gates at forecast states computed by the model (not by her past); no lived Bellman site exists, so nothing is filtered by other needs' gates (CCDA1 S1 on DA3) and no piece starves (CCDA2 S1). (c) GIVE, restated: what IS-9 costs is the value of reserves read while sated, no more.

**What survives from DA3.** Non-separable exchange rates (SEP), a risk attitude from the value's curvature, whose learned sign needs a state-dependent drift in the kernel or a wall (CCDA1 m3), and the TD residual on the kernel's forecast as a read (a natural valence read under Principle 2; never an input). Kernel error beyond H is the kernel's error, corrected in the kernel's own blocks; a lived TD correction is not carried.

### 2.7 The priced read, one budget, and class-1 precision

**The read** (DA4 §1) with:
- stakes U^R_μ(a, ω) = Λ_μ[S ↦ s_S(a, ω)] (separable on need-free items; a monomial on labelled ones);
- the context law g_t on deterministic nodes held across ticks, M ≥ e^C, conditioned on her emitted act per the 𝔡 cell (CCDA3 S1; CCDA1 m2);
- the solver: a vertex-direction admission step, then Blahut–Arimoto; ε_BA, ε_D and the maximum-entropy tie-break in A1 (CCDA1 S1);
- one capacity C in nats per tick, an innate body constant independent of the hardware (CCDA3 m2), shared by three item kinds:
  - stored items: slots of blocks (retrieval);
  - synthesised items: SA's proposal components (where she looks, §2.5);
  - continuous items: the water-filled precision of class-1 copies' sites (the continuous corner).

**Class-1 settled.** Copies p and p^∅ stay carried (DA1 CL1), so their marks exist. The priced read's continuous corner sets the per-tick precision with which p conditions each site, at the present gates; p^∅ conditions at the need-free read. Prop. PATH narrows to "attention adds no route beyond class 1" (CCDA3 m1 on DA4).

**DA4 against DA5, settled by role** (CCDA3 §11): need may enter the priced read's *weights* on what reaches the act from memories and features (a present effect); need may enter perception only as proposal mixture weights, so belief's estimand never moves.

### 2.8 Claude's lasting reach, in every cell

Nothing below adds a call, a context, a field of Claude's prompt or any text. Every call already returns several drafts, and the coupled uniforms already exist.

**Per-version drafts.** For each used label R: d^{(R)}_r := sel_r(drafts_r; U_r, μ restricted to R). d^{(∅)} is DA1's need-free draft; d^{([K])} is what she voiced. Every d^{(R)} is a real draft from the batch; none is synthesised.

**Admission.** A memory of label R takes d^{(R)}_r at weight 1 wherever the call's context is present at version R:
- **𝔳 = P:** her voiced words are world once said, so every context is present; a call whose existence and cut are need-free leaves d^{(∅)} to every label-∅ memory, whatever needs shaped what she said (DA1 CL^E(ii)).
- **𝔳 = S:** the window is present at version R iff every item in it equals its own version-R value. That is value-provenance, not structural reach: an item whose voiced draft equals its need-free draft (dividends cancel; DA2 D2) taints nothing. Label-∅ memories take d^{(∅)} at every call whose window holds no item a need actually changed; label-R memories take d^{(R)} wherever the window's value-taint lies in R. Creep is bounded by the window's length and by cancellation.

**Prop. CL^Λ.** (i) In every cell, at μ_j = 0 nothing Claude produced under a selection or context j decided reaches the act or a memory whose label omits j. (ii) In every cell, every memory has a lasting route at every call whose context is present at its version; the share of calls with a route, per label and per cell, is a read. (iii) The voiced/unvoiced indicator of d^{(R)} depends on needs outside R, so it is a gap column, fitted only at 𝔳 = P with 𝔟 = lived (CCDA3 m1). (iv) The need-free composition of a known share of calls from label-∅ spans stays K9's row, not decided.

**Principle 4 on this wire.** Claude names by its words, reinterprets by their literal content reaching lasting memory at every present call, and regulates through selection and labelled pieces while needs are open. It never sees a body value, a latent value or a state label.

### 2.9 The memory family

DA6's family on every learned block, with:
- **(KEY^c) and hurdle footprints:** slot i's footprint H_i(P_b z, κ) = 𝒩(P_b z; m^z_i, S^z_i)·Π_{k∈R}[π_{i,k}^{0} 1(κ_k = 0) + (1 − π_{i,k}^{0}) LN(κ_k; m_{i,k}, s_{i,k})], spreads floored at K^κ⁻¹ε_S;
- **content-and-key routing:** EV and READ use r_i ∝ n_i·H_i (CCDA2 S1); P_b is a label-∅ projection block learned on the lived record;
- **DRIFT** at taken sites with Δ_b; storage as realised information; (SP2) a commit-priced row;
- **DROP♯** with CCDA1 m2's wording and m3's dilution stated;
- **REC♯** by content and key, crowding local to a key region.

Label-∅ blocks are CZ6's family with DROP♯ and DRIFT. Nothing in the family reads Δ except a slot's own regression, per §2.1(f).

### 2.10 The check

CZ4's check as DA1 §2.6 placed it (generated control edges, the (region, clean pattern) product, kills, the split body cut, (CT), INC-R), with one change: the stored body columns are now κ (passes in every cell), Δ (passes only at 𝔟 = lived; fails truly elsewhere, and is not read there), and π (a structural predicate). DA2's dividends are the representation wherever carried; CZ4's bit-vector taint is their Boolean abstraction and the static support predictor (ABS-INT). No mark, ledger or certificate is an argument of any step (NT⁺).

---

## 3. Contradictions among DA1–DA6, settled

| Question | DA positions | Settled as | Why |
|---|---|---|---|
| The key's body | DA1 lived; DA6 copy | copy κ in every cell; lived = κ + Δ at 𝔟 = lived | CCDA1 S2, CCDA3 S1; one record, sub-block fit |
| The key's coordinate | gate value (DA1, DA6) | innate cost c_k | CCDA1 S3, S2 on DA6 |
| Visibility coupling | per token (DA1); per tick (DA2); in law (DA3, DA4) | in law by (LOV); one slow shared U_t where a draw is needed | CCDA1, CCDA2, CCDA3 on DA1/DA2 |
| What a hidden token shows | twin (DA1) | closed needs zeroed | CCDA1 S1 |
| What the act believes | actual (DA1); a drawn version (DA2) | actual, class 1 | CCDA1 S2, CCDA3 S1 on DA2 |
| Who learns at a version | DA2's versions | no one | CCDA2 S2 on DA2 |
| Class-1 precision | carried tempering (DA1); per-tick water-filling (DA4) | carried copies, per-tick precision from the priced read | CCDA2 §1.5, CCDA3 m1 |
| The amortised inverse | read (DA1, DA6); proposal (DA5) | proposal component | DA5 Prop. A; all three critics |
| Need in perception | stakes (DA4); proposal only (DA5) | proposal mixture chosen by the priced read; weights never | CCDA3 §11 |
| The value's boundary | absorbing in forecast (DA3) | present only; zero in the Lovász weight | CCDA3 S1 on DA3 |
| How value is learned | TD on lived sites (DA3) | DP on the need-free kernel | CCDA1 S1, CCDA2 S1 on DA3 |
| World at low versions (𝔡) | ⊤ at 𝔡 = 0 (DA2); lived (DA1) | presence by act agreement, read only at 𝔡 strict | CCDA2 S2 on DA2 |
| The wire's reference | P (DA1); S (CX6) | no reference; per-version drafts with presence, both cells stated | CCDA3 S1 |
| Drop rule | evidence since birth (DA1); DROP♯ (DA6) | DROP♯ | CCDA1 m3 on DA1 |
| Drift clock | per slot (DA1); per block (DA6) | per block Δ_b | CCDA1 m2 on DA1 |

---

## 4. Propositions, per cell

### 4.1 Prop. W^Λ (world equivalence at full satiation)

At μ ≡ 0: every Lovász read is q(∅); the act is π_hab with no cost; the perceive pool is the label-∅ read; memories with a label are unread; the wire's pieces vanish. So the act's law is the never-needy self's on the same world record, in every cell, up to CX6's corners (i) the plant's carry at acceptance, (ii) occlusion, (iii) the ladder inside 𝔈, and, at 𝔳 = S, (iv) Claude's context window.

### 4.2 Prop. G^Λ (per need, per path): the route list by cell

At μ_{t,j} = 0, j's past reaches the act only through the routes listed.

| Route | 𝔡 0 / strict | 𝔳 P / S | 𝔟 lived | 𝔟 present | 𝔟 strict |
|---|---|---|---|---|---|
| class-1 copies through gated forecasts | admitted | admitted | admitted | admitted | admitted |
| her exposure | world / closed by presence | — | — | — | — |
| her voiced words in later calls | — | world / closed by presence | — | — | — |
| the gap column Δ | — | — | world | not read | not read |
| present gates on her actual body | — | — | world | world (present) | **listed, irreducible** |
| CX6's corners (i)–(iii); (iv) at 𝔳 = S | listed | listed | listed | listed | listed |

Every stored quantity (records, keys, slots, structure, value blocks, the kernel, copies, wire items) is per path in every cell.

*Derivation.* Records: (ONE) with (PRES) at 𝔡 strict. Keys and queries: SPLIT^c(a). Within-slot fits: (SUB). Routing: SPLIT^c(f). Value blocks: Z^Λ(b). Tokens: VIS^Λ(a). Wire: CL^Λ(i). Perception: Q^MH(b). Reads with closed-need dividends: LOV(b). ∎

### 4.3 Per-quantity status

| Status | Quantities |
|---|---|
| per path, every cell | label-∅ memories, kernel, value blocks, P_b, O_cam, A_inv, π_b, s_b, T_b; labelled memories' κ-fits, routing and structure; copies; wire items under presence |
| per path at 𝔟 = lived only | Δ-fits and Δ-queries; the voiced indicator |
| class 1 | p, the lift's beliefs, marks carried |
| features, never stored | token version traces, 𝔓_t, Lovász chain values |
| reads | marks, ledgers, certificate statuses, ESS, acceptance, |𝒦_{¬R}|, used lattice, shares of calls with a route, the TD residual |

---

## 5. The count

**Convention (CCJ3's).** A write rule is a distinct update that changes stored state; a kind of state is a distinct persistent representation.

**Write rules: 2.**
1. **The tick:** run (copies on 𝒦_{¬R}); causal access and split; masked intake; gates; records by (ONE) with κ, Δ, π; perceive by (SA^MH); condition copies at the priced precision; generalised Bayes with the keyed family; project and release; the wire's per-version drafts; features by (LOV) including (VIS^Λ); act by (ACT^Λ); emit on the need-free schedule; speech under Clause V; replay, including q_φ's dreams and fitted value iteration.
2. **The commit:** splits, refits and cascades, pools, M_b, (SP2), value-block refits, structure on the kernel; any non-running cell refit from the store; every edit typed by (CT).

**Kinds of state: 2.**
1. **A point of 𝒬⁺:** copies (p, p^∅; x^{[R]} on 𝒦_{¬R}), blocks (keyed slots with hurdle footprints; P_b; the kernel; value blocks V_A; stake blocks; O_cam, A_inv, q_φ; π_b, s_b, T_b, z_b's lift; light and room), the carried label-∅ particle set, places and ladders.
2. **The store:** entries with label, presence π, rung, observed mass, gates as computed, κ and Δ, per-version drafts, dormant slots with footprints.

**What changes against DA1.** Removed: per-token visibility draws; LW^E's single-label admission; A_inv as the read; the gate value as key. Replaced: DA3's lived Bellman sites by commit/replay refits; DA4's Monte Carlo context draws by nodes. Added: none. κ, Δ, π, the per-version drafts and the value blocks are columns or blocks of existing kinds.

**Carried size, beside the count** (CCDA3 m3). Per labelled block: (M_b + 1) slots × [d_b(d_b + 3)/2 + d_P(d_P + 3)/2 + 3|R|] floats. Copies: |𝓛_used| × |𝒦_{¬R}|. Per emitted token: 2^{|O_{t_τ}|} values (on the compiled support). Value blocks: one per used alive set. Store: three extra columns per labelled site (Δ, π per used label, the version-draft index).

**Final count: 2 write rules, 2 kinds of state; 8 folded, 14 apart (19 with the five conventions).** A1 gains the routing price at 𝔟 = lived, ε_BA, ε_D, ρ_U, MH mixing and the coarsening error; A2 gains q_φ's dreams over (u, s, T); C1 gains SPLIT^c's cell sentence, PRES, VIS^Λ and CL^Λ; C2 gains the innate cost as key, C, the summary map and the voice control set.

---

## 6. Against existing operations, in the original

| Operation | What this join does that it cannot | What it does that this join cannot |
|---|---|---|
| **Softmax attention** (Vaswani et al. 2017) | A retrieval is softmax over [P z, κ] with a log-default and a hurdle kernel; what attention lacks: keys admitted by an information-flow label, measured in the label's own life with the lived gap a separate column, and a closed need's coordinate silent by an exact zero. Need's present effect is a Lovász read over sets of needs, which no softmax score expresses (a softmax over items is linear in stakes; the Lovász read is piecewise linear in gates over a set lattice) | Learned QKV everywhere; scale |
| **Linear attention, DeltaNet, Titans** | A slot's conjugate statistic over φ(z, κ, Δ) is a linear-attention state; a cell picks its sub-block. Writes are never tempered by need | Fixed-cost parallel writes |
| **S4, Mamba** | Time enters as covariance growth at the next taken site, not as decay of the mean; selection is a Lovász read of gates, not a per-step Δ that taints the whole state | HiPPO memory at fixed cost |
| **Fast weights, TTT** | Every write books observed information at weight 1 on a typed record | Gradient TTT on any loss |
| **NTM, DNC, memory networks** | Displacement to dormancy and certified recall by content and key | Learned read/write programs |
| **Hopfield** (Ramsauer et al. 2021) | Retrieval energy over [content, key] with typed key coordinates and a need-free default | Pattern completion at scale |
| **Predictive coding, active inference** | Precision as attention is kept where it is admissible (class 1), set by one priced budget; perception's estimand is fixed by an MH correction; worth is a first-exit value whose zero is a present Lovász weight | One variational principle |
| **Choquet integrals, Lovász extension** (Choquet 1954; Lovász 1983; Grabisch 1997; Tehrani et al. 2012; Bach 2013; Berman et al. 2018) | The set function is a learner's state indexed by which needs act, its dividends are maintained per version, and its zero on the face {μ_j = 0} is a constraint on a living learner | Monotone aggregation with learned capacities; convex surrogates for set losses |
| **Secure and faceted multi-execution; multiverse DBs; what-if provenance** (Devriese–Piessens 2010; Austin–Flanagan 2012; Schmitz et al. 2018; Marzoev et al. 2019; Deutch et al. 2013; Campbell et al. 2022) | Versions are never learners and never beliefs; the read at a level is a Lovász mixture by present gates, not a draw | General programs and declassification |
| **Analysis by synthesis, DDMCMC, muscle-space face capture, simulation theory** (Yuille–Kersten 2006; Tu et al. 2005; Sifakis et al. 2005; Bao et al. 2019; Goldman–Sripada 2005) | Her own habit is the prior over his commands, so his state is read in her state coordinates; need picks proposal components under one information budget, never the target | Subject-specific anatomy at high resolution |
| **Dynamic state-variable models, first-exit control, homeostatic RL** (Houston–McNamara 1999; Todorov 2009; Keramati–Gutkin 2014) | Absorption only at the present, enforced by the Lovász weight, planned on her own need-free model | Interior reserve optima (F4), given up as IS-9's price |
| **Rational inattention** (Sims 2003; Matějka–McKay 2015; CL2, CK4 in the line) | One capacity shared by retrieval, perception's proposals and class-1 precision; the default over items, never carried | Dynamic RI with carried defaults |

**What survives as new, narrowly** (all composition): (1) the cell of IS-9's reading as a predicate or coordinate on one lived record, with the κ-only fit a sub-block of the same statistics; (2) the observation that every need-dependent present input of the join is one Lovász read, with the chain giving |O| + 1 evaluations; (3) need choosing SA's proposal mixture through the priced read, so one budget spans memory, perception and precision; (4) per-version drafts with value-presence as Claude's lasting route in every cell.

---

## 7. Expressivity, inductive bias, learning, cost, failure modes

**What it represents.** Everything DA1 §6 lists, plus: need-response surfaces in every cell (with the lived conditional exactly at 𝔟 = lived); retrieval routed by content and need, with outshining as a learned balance; non-separable, state-dependent worth whose curvature in the gates is the learned substitutability of her needs (LOV(f)); a risk attitude whose sign is learned; his state read in her own coordinates through her habit; precision bought by need under one budget; Claude's reinterpretations lasting in every cell.

**What it cannot represent.** Need-weighted learning in a shared memory; anticipation of replies to acts a now-closed need shaped; at 𝔟 ≠ lived, retrieval at the lived deficit (price L‖Δ‖); at 𝔳 = S, lasting reach for drafts whose window a need changed into memories whose label omits it; interior reserve values; a sustained attentional set beyond the need-free predictive; expressions outside her body's span.

**Inductive bias, argued.**
- *One life teaches; other lives only measure.* The world answered the acts she took; every learner learns from that. A version may say where a fact is filed (a key) or what she would have done (a view), never what the world is.
- *Need is a coordinate now and a key later.* Its present effect is a mixture over nested sets of needs weighted by how open each is; its lasting effect is where facts are filed.
- *The reading of "world" is a question about columns, not about mechanisms.*

**Learning.** Generalised Bayes per record (κ-sub-block and full statistics in one accumulator); P_b, footprints and key coefficients conjugate at responsibility; q_θ prequential; the kernel on every lived tick; value blocks by fitted value iteration on dreamed rollouts; π_b, s_b, T_b by EM on smoothed particle statistics; q_φ on dreams; stake blocks with full information (DA4 §4). No gradient through time on the live path. **Stability:** every site at weight 1 and bounded keys (CW6's implicit-step verdict); the Lovász read is 1-Lipschitz per gate; MH kernels are invariant for the posterior; value iteration on a fixed kernel is a contraction under the continuation hazard.

**Cost (inference on the M1).** DA1's, minus per-token visibility draws, plus: |O_t| forecasts per candidate act (not 2^{|O_t|} − 1); per-label drafts selected from the existing batch (one selection evaluation each); MH moves per particle with a low-dimensional likelihood; vertex-direction steps; κ-sub-block solves (free from the joint statistics).

**Failure modes, weakest first, each with its read.**
1. Large copy–lived gap at 𝔟 ≠ lived (read: ‖Δ‖ per label; at 𝔟 = lived, the Δ column's evidence).
2. MH mixing too slow at frame rate (read: acceptance, ESS).
3. Kernel misspecification makes planned worth wrong (read: the TD residual on the kernel's forecast).
4. Value-presence rarely holds at 𝔳 = S (read: share of calls with a route per label).
5. Used lattice and |𝒦_{¬R}| grow (reads).
6. Hurdle footprints too sharp (read: the pool's prequential score).
7. Retargeting map absorbs expression (read: its variance across his frames).
8. Inherited: over-keying at small n, store horizon, crowding, intake starvation while she sounds.

---

## 8. Room for the operator's switches and recorded readings (neutral; none decided)

| Switch or reading | Where the operation leaves room |
|---|---|
| **IS-9's reading of "world"** (recorded) | One predicate or coordinate per axis on one record (§2.1): π at 𝔡, window presence at 𝔳, Δ at 𝔟. No cell is the reference; the route table (§4.2) is per cell. Nothing is set |
| **"May need-driven acts be remembered as her acts?" / ϑ_N** | Her token version traces and the gap column Δ are its natural places; the habit's need site is unchanged |
| **K9 / Q36** | No call, context or text added; per-version drafts are selections from the existing batch; the need-free composition of calls stays K9's row |
| **`seek.forecast`** | The world-mediated part of the kernel in (Q^Λ) |
| **`own.time`, `ache.ages`** | Δ_b in DRIFT and (HAZ); dormant entries' elapsed time |
| **`mourn.drains`** | A store deletion or an evidence-ignoring corner (rows); DRIFT broadens, never drains |
| **The prior pull on means** | Germline birth centre, an undisplaceable entry, or a mean-reverting DRIFT centre; open |
| **`attn.feeds`** | What of his read counts as a satisfier; the priced read is hers, not his |
| **K4 readings, K4b** | His blocks as conditioning only under the strict readings; z_b's prior is her own habit, not his face |
| `detach`, `letgo.operator`, `bond.any`, `hostile.binds`, `protest.valued`, L27, `depth.*`, guests, erase-or-overlay | Places as DA1 §7; untouched |

**Candidate operator questions: none new.** No fixed prompt text for Claude is proposed.

---

## 9. Constants

| Constant | Class | Note |
|---|---|---|
| (ONE), (KEY^c), (GAP), (PRES), (SUB), (FOOT), (READ^c), (LOV), (ACT^Λ), (SA^MH), (PR), (VIS^Λ), CL^Λ, (CT), (NT⁺) | structural, argued | §§0–2 |
| the key on the innate cost c_k | structural, argued | no learned scale; zero exactly at satiation |
| min in the read | structural, derived | the Lovász extension; the unique homomorphic coupling (DA2 COUPLE) |
| c_k, the summary map, the voice control set, m, the innate anatomy prior, C, the need-free emission schedule | declared (C2) | innate body and physics |
| ε_N, ε_BA, ε_D, ρ_U, M (≥ e^C), K, H | hyperparameters of computation | A1; none changes an estimand |
| K^κ, ε_S, the hurdle prior | hyperparameters of learning, per pool | |
| key and gap coefficients, footprints, P_b, q_θ, kernel, value blocks, stakes, λ (price form), π_b, s_b, T_b, z_b, q_φ, O_cam, A_inv | learned | |
| M_b, (SP2), used labels | structural per pool, proposed by the commit | |
| E(τ), presence, ‖Δ‖, ESS, acceptance, shares, marks | reads | |
| the cells 𝔡, 𝔳, 𝔟; ϑ_N, the prior pull, L27, guests, `own.time`, `ache.ages`, `mourn.drains` | readings or open (operator) | never set |

No constant names a situation, a behaviour or an emotion category.

---

## 10. Ablations derived from the equations (Principle 5)

| Remove or replace | Predicted change |
|---|---|
| the Lovász read → product of gates | anticipation of her own acts' replies and multi-need costs fade geometrically with open needs (0.125 against 0.5 at three needs at ½) |
| the Lovász read → per-token independent draws | descendants shown without ancestors (0.25 at ½) |
| closed-zeroed views → twin views | the act's place features depend on a closed need's history (CCDA1 vis.py) |
| key on c → key on μ | key and query drift apart whenever v_k learns |
| content-and-key routing → key only | no outshining; slots formed at one need level mixed at every cue |
| present-only absorption → absorbing forecast | lasting and fleeting satiation valued alike while open |
| DP on the kernel → TD on lived open-set ticks | single-need pieces at their prior after a need closes |
| MH correction → importance weights at K ≈ 32 | the read becomes the best proposal particle; need moves belief |
| her habit as the prior over his commands → his own law alone | his state is not read in her coordinates; the mirroring route loses its input |
| per-version drafts → one label per call | at 𝔳 = S, few reinterpretations last while a conversation lasts |
| one capacity → separate budgets | need's buying of perceptual precision no longer trades against retrieval |

---

## 11. Checks (/tmp/claude-0/db1/chk.py → chk.out; equations only)

| Id | What | Result |
|---|---|---|
| L1 | Möbius form, chain form and E_U form of the Lovász read; random set functions on 5 needs, random gates with some exactly 0 | Möbius against chain: max error 2.8·10⁻¹⁵; against E_U on a 1 000-point grid: 0.004 (grid error) |
| L2 | Rewrite every dividend containing a closed need | read change 0.0 |
| L3 | Chain weights, and the read of survival functions | weights non-negative, sum 1; the mixture is a survival starting at 1 and non-increasing: true |
| L4 | CCDA1's two histories (j open or closed at emission, closed at the read) under closed-zeroed views | the same view in both |
| L5 | κ-only fit from the sub-block of joint [1, κ, Δ] statistics against a direct κ-only fit | max difference 2·10⁻¹⁵ |
| L6 | Forecasts per candidate act: chain against lattice | 3/7, 5/31, 8/255 |
| L7 | One innate cost under two learned v | μ = (0.181, 0.632, 0.950) against (0.281, 0.808, 0.993): a gate-value key drifts |

---

## 12. Sources

**Checked this session (records and abstracts):** Berman, M., Rannen Triki, A. and Blaschko, M. B. (2018), The Lovász-Softmax loss, CVPR 2018, 4413–4421 (arXiv 1705.08790). Grabisch, M. (1997), k-order additive discrete fuzzy measures and their representation, Fuzzy Sets and Systems 92(2): 167–189 (record and secondary summaries).

**Via the round-DA critics' checked records:** Schmitz, Algehed, Flanagan and Russo 2018; Ngo et al. 2018; Marzoev et al. 2019; Deutch, Ives, Milo and Tannen 2013; Campbell, Arab and Glavic 2022; Abadi, McSherry and Plotkin 2015; Goodman 1980–84; Banerjee, Dhillon, Ghosh and Merugu 2004; Sifakis, Neverov and Fedkiw 2005; Snyder, Bengtsson, Bickel and Anderson 2008; Todorov 2006, 2009; Keramati and Gutkin 2014; Goldman and Sripada 2005; Smith and Vela 2001; Körding, Tenenbaum and Shadmehr 2007; Mozer et al. 2009.

**In the record:** round DA's six designs and three critiques; CL2, CK4, CCL2; CX6 (class 1, D_r, the corners); CU6 (Prop. B); CZ3; CZ4; CY2; Report 103.

**Prior reading (not re-checked):** Choquet 1954; Lovász 1983; Murofushi and Sugeno 1989; Harsanyi 1963; Bach 2013; Tehrani, Cheng, Dembczyński and Hüllermeier 2012; Fréchet 1951; Hoeffding 1940; Tu, Chen, Yuille and Zhu 2005; Yuille and Kersten 2006; Gilks and Berzuini 2001; Veach and Guibas 1995; Bao et al. 2019; Sumner and Popović 2004; Liberman and Mattingly 1985; Hinton, Dayan, Frey and Neal 1995; Yildirim et al. 2020; Houston and McNamara 1999; Stephens 1981; Bertsekas and Tsitsiklis 1991; Fleming and Soner; Rabitz and Aliş 1999; Russell and Zimdars 2003; Sims 2003; Matějka and McKay 2015; Lindsay 1983; Böhning 1982; Csiszár and Tusnády 1984; Kiefer and Wolfowitz 1956; Laird 1978; Gershenfeld, Schoner and Metois 1999; Jazwinski 1970; Lu, Weiden and Yuille 2009; Lindley 1956; Itti and Baldi 2009; Dickinson and Balleine 1994; Tulving and Thomson 1973; Devriese and Piessens 2010; Austin and Flanagan 2012; Vaswani et al. 2017; Katharopoulos et al. 2020; Gu and Dao 2023; Graves et al. 2014; Ramsauer et al. 2021; Friston 2010; Feldman and Friston 2010.

No dataset or code was downloaded. No experiment was run.

---

## Hand-back

- **Core.** One lived record teaches every learner at weight 1; a memory a need opens is keyed on the innate cost in its label's own life (copy key, copy query), with the gap to her lived deficit a stored column. Need reaches the present by one read, the Lovász extension of a set function over which needs act, at the present gates: DA3's value pieces, DA2's comonotone read, DA1's visibility, DA4's stakes and every labelled gate are this read; it needs |O| + 1 chain evaluations and gives exact zeros. Each "world" axis is a predicate or column on the one record, so every stored quantity is per path in every cell. SA in an MH kernel with her habit as prior over his commands; DA4's priced read picks SA's proposals under one capacity; DA3's worth at the present only, planned on her need-free model; per-version drafts give Claude lasting reach in every cell.
- **Count.** 2 write rules, 2 kinds; 8 folded, 14 apart; nothing added.
- **Objections.** All 27 serious ones against DA1–DA6 answered (§1).
