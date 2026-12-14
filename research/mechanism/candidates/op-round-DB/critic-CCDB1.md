# Critic CCDB1, round DB: mathematics and internal consistency

Critic CCDB1, round DB (a deepening round; full pace), 2026-12-14. Angle (00-brief.md, Critique): mathematics and internal consistency, which covers shapes, well-definedness, claimed derivations and special cases re-derived, stability, and what is learned versus set. All six designs are reviewed.

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| DB1 one lived record, read by its Lovász extension | 2 | 5 | no |
| DB2 one life and its readings | 2 | 4 | no |
| DB3 the worth of an open need, solved on her own model | 1 | 4 | no |
| DB4 synthesis attention at frame rate, reading his state | 2 | 3 | no |
| DB5 one price for every present read | 1 | 4 | no |
| DB6 the keyed family over a life | 1 | 4 | no |

**Picks.**
- **Most original: DB2.** A version stops being a life and becomes a *reading* of the one life: the separable direct effect of deleting the write component of the needs outside S, with the act component (emission, plant, voice) held at its factual value. The construction is identified from the record by definition, and it yields three results the line did not have. Prop. FILL bounds the fill of nonlinear rows by the quantity's own static label. Prop. STATIC shows that presence decided by a need's own past leaks through absence. Prop. STRICT is a placement fact about the strict 𝔡 cell. STATIC alone settles a defect that rounds CZ–DA kept re-creating (§7).
- **Boldest: DB3.** It makes the act the top of a tower of KL controls over the lattice of open sets. Each level is a contraction whose default is the law of the levels below it, and whose price is α over the least-open member's gate. The act and the forecast become one law with no chasing (TOWER), and every piece is fitted on imagined sites in lives free of the needs outside its label. No earlier design derived the act's need term as the solution of a nested control problem.

**Read (binding).**
- Round DB's 00-brief.md; problem-core-operation.md.
- report.md: the summary after round DA and Report 103.
- My predecessor critic-CCDA1.md: summary table, objections and DB slots.
- All six designs DB1–DB6: DB1, DB3, DB4, DB5 and DB6 in full; DB2 in full except §15's prose. Where a claim rests on a designer's check, the check's output in /tmp/claude-0/db*/ was read.

**No validation was run.** Short equation checks are in /tmp/claude-0/ccdb1/:
- k2.py: DB5's K2 re-run at matched node counts;
- eq.py: DB4's EP site under a consumer prior that differs from SA's; DB2's open-read precision against encoding-time tempering; the gradient of DB1's Lovász read; DB6's Gumbel agreement on one pair against the (1 − TV)/(1 + TV) bound.

Each check evaluates a formula on fixed or random numbers. None models her, another party or a situation. No web search was run, and nothing was downloaded.

---

## 0. What the round settles, and what it newly breaks

**Settled.**
- **One present read.** The present read of need is the Lovász extension (equivalently, the Choquet integral in Möbius form) of a set function over which needs act, evaluated at the present gates. DB1 states this as (LOV), DB2 as (OPEN), DB3 as the gated Möbius sum in (ACT), and DB5 as the stakes U^R_μ. I re-derived the three forms (Möbius, chain, comonotone expectation), the exact zero on the face μ_j = 0, the convexity of the chain weights, and DB3's identity Σ_{L⊆S}G_LΔQ_L = G_SQ_S + Σ_{L⊊S}(G_L − G_S)ΔQ_L (§7).
- **The DA-round repairs hold where stated.** The copy key and query (DA6 ONE) are the reference wherever a design keys. DB5's support-admitting solver admits items. DB4's mixture tilt has an exact normaliser. DB3 has absorption at the present only. DB4 has an identity slot.

**Newly broken: presence decided at run time.** DB2's Prop. STATIC is correct (re-derived below). It applies to every per-tick agreement or essential-variable presence rule that types a stored datum:
- DB1's (PRES) at 𝔡 strict (DB1 S1);
- DB3's and DB5's strict-𝔡 agreement-window rows (minors);
- DB5's typing of recorded draws by the gates that entered (DB5 S1).

**A shared cost, made sharper.** DB6's Props REACH(b) and SYNC show the following:
- a copy's reach is in general the whole act-reachable body;
- a copy's draws may be coupled to the lived draws only without communication;
- continuous copies never re-merge with the lived body.

So every copy-keyed design (DB1, DB3, DB6) keys on a body that runs open-loop in the needs outside its label for the whole of her life. None states that this body stays bounded (DB6 S1). DB2's alternative is to delete the reached coordinates statically, and that deletes nearly every key at the strict 𝔟 cells (DB2 S2). The strict 𝔟 cell therefore has a price in every design. The line should state that price as a placement fact (§7).

---

## 1. DB1: one lived record, read by its Lovász extension

### 1.1 Strongest form
- **Write side.** Every learner takes the lived record at weight 1. A labelled memory files the copy key on the innate cost c_k, the gap Δ to the lived deficit, and a presence bit π. The κ-only fit is a sub-block of the joint statistics, so every cell of the "world" reading is a query on one record.
- **Read side.** Every need-dependent present input is one Lovász read Λ_μ[q], which needs only the |O_t| chain sets.
- **What it reconciles.** DA3's pieces, DA2's comonotone read, DA1's visibility, DA4's stakes and the labelled gate are all this one read.
- **The other parts placed.** SA runs inside an MH kernel. DA4's priced read chooses SA's proposal mixture. The worth of needs is planned by DP on the need-free kernel. Per-version drafts give Claude lasting reach.
- **Count.** 2/2; 8 folded, 14 apart; nothing added.

### 1.2 Re-derived
- **(LOV)(a), (b) and (c).** These hold.
  - Grabisch's Möbius form and the chain form agree. This needs the conventions min over ∅ = 1 and μ_(0) = 1, so the first chain term is (1 − μ_(1))q(∅).
  - U is uniform on (0, 1], so a need with μ_j = 0 never lies in L_U, and every dividend containing j gets weight exactly 0.
  - The chain weights are non-negative and sum to 1.
- **Well-definedness and continuity of the read.**
  - The read is well defined for any finite set function on 2^{O_t}.
  - It is continuous in μ, including across a need opening: as μ_j → 0⁺, every chain weight on a set containing j goes to 0.
  - It is linear in q for fixed μ, and piecewise linear in μ with breaks only where two gates tie.
  - The gate is μ_k = 1 − exp(−c_k e^{v_k}), which is 0 iff c_k = 0. So the read is exactly zero at zero deficit (IS-9 satiation), per tick.
- **(LOV)(d).** At the present tick the act needs q only on the m chain sets, with q(∅) = 0, so 3/7, 5/31 and 8/255 are right. See m5 for what this does not cover.
- **(LOV)(f).** Lovász 1983 holds with q(∅) ≠ 0: the extension is q(∅) plus the extension of q − q(∅).
- **SPLIT^c(a) and the sub-block fit.** Both hold. L5's 2·10⁻¹⁵ is the identity that a least-squares fit on a subset of regressors equals the fit from the corresponding sub-block of the normal equations.
- **Weight-1, lived-only learning.** (ONE) holds as written: c = 1 at every admitted site, and Prop. NV holds (copies fit nothing). Admission is still by taint, and at 𝔡 strict it is also by (PRES); S1 is about the latter.

### 1.3 Objections

**S1 (serious). (PRES) at 𝔡 strict leaks a closed need's past through absence. So "every stored quantity is per path in every cell" (§4.2–4.3) is false at 𝔡 strict.**
- (PRES) admits a site to a label-R memory iff the version-R act agreed with the act taken. Whether they agreed at a past tick s depends on whether outside need j's tilt changed the act at s, which is a function of j's past.
- Rewrite j's past so that j is closed at s instead of open:
  - in one history the site is present;
  - in the other it is absent;
  - its value is j-free in both.
- The label-R memory differs between the two histories, and it is read whenever R is open. That is DB2's Prop. STATIC exactly, and the same instance appears in DB2's C3 (prior against 1.0).
- The same holds for the label-∅ kernel. At 𝔡 strict it is "fitted on present sites" (§2.6), so DP values inherit the leak, and Prop. Z^Λ(b)'s "every cell" fails at 𝔡 strict.

*Repair* (keeps one record and the cell as a predicate):
- Replace (PRES) by DB2's static presence. A world datum after an act enters versions ⊇ R^{stat}(act), the act law's static tilt support. This is exact per path and lossy.
- Book the withheld mass as a read.
- Add a row to G^Λ's table stating DB2's Prop. STRICT: at 𝔡 strict, per path, no operation without never-lived replies can let the act read world data that follow a closed need's possible tilt.
- No rule or kind is added: π_s becomes a static column.

**S2 (serious). Two present inputs read her lived state at 𝔟 strict, and the route table lists only the present gate. VIS^Λ(a) and Z^Λ(b) are claimed "in every cell" but hold only at 𝔟 ∈ {lived} and 𝔟 ∈ {lived, present} respectively.**
- **(a) Token views.** VIS^Λ uses f_τ(O_{t_τ} ∩ S). By §2.3(ii) this is a *one-tick* version of the token: the act law at emission time, with gates outside S zeroed, evaluated on her state at t_τ.
  - That state includes her lived body at t_τ, which carries j's earlier tilts through her body. At t > t_τ that is a stored, past body value, not a present read.
  - L4 compares only histories that differ in j's openness *at emission*, not before it. So L4 does not test this.
- **(b) The forecast's start.** (Q^Λ) starts the forecast at x, which is her actual body and belief. Reading the present body is admitted at 𝔟 = present. At 𝔟 strict, CU6's Prop. B corner, as the line states it (DA6, DB3 §4), covers tilts and gate magnitudes only, not a forecast from the whole lived body state.

*Repair* (keeps LOV and present-only absorption):
- For (a): evaluate f_τ(A) on class-1 belief and on the copy x^{[A]} on its reach. Where the copy is not carried, take DB2's re-selection: the candidates the emission tick scored, re-selected at the A-tilt, which needs no body re-run. Otherwise list the token view as a 𝔟-strict route.
- For (b): start at the present lived body at 𝔟 ∈ {lived, present}, where it is a present read, and at the copy x^{[O_t]} at 𝔟 strict (DB3's reference), or list the start beside Prop. B.
- Then add both rows to G^Λ. No rule or kind is added.

**m1. "The kernel is learned on every lived tick, label ∅" (§2.6) conflicts with (ONE)'s taint admission.**
- At 𝔟 ∈ {present, strict}, sites whose content holds lived body coordinates downstream of tilted commands are tainted, so a label-∅ block cannot take them.
- *Repair:* the kernel's world-mediated block takes need-free covariates (the copy x^{[∅]} or class-1 inputs) at those cells. Otherwise say "every untainted tick".

**m2. (LOV)(e)'s "1-Lipschitz in each gate per unit of the dividends' sizes" is not the constant.**
- ∂Λ/∂μ_(i) = q(S_i) − q(S_{i−1}), the marginal of the i-th need along the chain.
- eq.py: the gradient is (−0.66, 2.47, −1.60, −3.87) on a random q.
- *Repair:* state the Lipschitz constant as max over the chain of |q(S ∪ k) − q(S)|, which is bounded by the sum of |Δ_T q| over T ∋ k. The stability argument then carries over unchanged.

**m3. ROLL's corner claim ("if q is additive, Λ_μ = Σ_kμ_kQ_k, the join's tilt") needs ℓ = c_k.**
- (Q^Λ) uses ℓ_A = Σ_{k∈A}μ_k, so the additive read is Σ_kμ_k·E[Σ_sμ_k(x_s)], a gate forecast weighted by the present gate.
- *Repair:* state ℓ = c_k as the row that recovers the join's tilt, as DB3 does.

**m4. The hurdle footprint's log-normal part has density → 0 as c → 0⁺, for every slot.**
- Near the copy's satiation, routing compares vanishing densities by their tails, and it jumps between the atom at 0 and 0⁺.
- *Repair:* use DB6's Tobit row (latent Gaussian, atom mass tied to the continuous part), or key on DB6's signed margin.

**m5. The |O_t| + 1 saving holds for the present read only.**
- The rollout policy π_gate inside (Q^Λ) reads the Lovász read of V pieces at each forecast state. Its chain changes with the gate order along the forecast, so the cache needs V_A for every subset that can appear on some chain, in general all of 2^{O_t}.
- *Repair:* say so, and cost the cache as DB3 does (at most 255 blocks at n_K ≤ 8).

**m6. The copies' draws are unspecified.**
- DB6's SYNC shows that a copy's discrete draws may read only the tape and the copy's own law. A maximal coupling to the lived law breaks per path.
- *Repair:* adopt (SYNC) for x^{[R]} on 𝒦_{¬R}.

**Join count.** 2/2; 8 folded and 14 apart.
- S1's repair makes π a static column.
- S2's repair adds two rows to the route table.
- κ, Δ, π, drafts and value blocks stay columns and blocks.

---

## 2. DB2: one life and its readings

### 2.1 Strongest form
- **Versions.** Version S is her actual record with the *direct* arithmetic of the needs outside S deleted. Mediators (emission, plant, voice) are never re-run. They enter every version as ⊤ in a permissive cell, and on the up-set above their static label in a strict cell. So versions have no acts (MED♭), and none learns from a reply to an act it did not take (NO-ORPHAN).
- **The read.** (OPEN) is the reader-relative Lovász extension at the point (1 on R(ρ), μ elsewhere). It is deterministic, exact zero at a closed need, and continuous at 0⁺.
- **Results.** ACTUAL: world blocks have no dividend above ∅ in the permissive cells. FILL: the fill of a quantity is bounded by 2^{|R̄(q)|}. STATIC: presence decided by a need's own past leaks through absence. STRICT: the placement fact at the strict 𝔡 cell.
- **Counterfactual lives** are instruments at commits only.

### 2.2 Re-derived
- **(OPEN)'s chain form.** With coordinates on R(ρ) set to 1, the chain starts at R(ρ). So q̃ = (1 − μ_(1))q(R(ρ)) + Σ_i(μ_(i) − μ_(i+1))q(R(ρ) ∪ {(1), …, (i)}). C1 and C6 match.
- **Prop. ACTUAL.** Holds in the permissive cells. A block with no direct use has inputs that are all ⊤, so its dividends above ∅ are zero by Möbius inversion.
- **Prop. FILL.** Holds as stated. The union-closure of a family inside 2^{R̄} stays inside it, and cutting the mediators is what keeps the singletons of other needs out of R̄. C4 (4 of 64 against 64 of 64) is the right contrast.
- **Prop. STATIC.** Holds. The proof needs only that the datum's value is j-free and that its presence varies with j's past. The no-sensitive-upgrade analogy (Austin–Flanagan 2009) is apt. This is the most consequential result of the round for the line's typing (§0).
- **Prop. IS9♭.** Holds by induction, given that every presence predicate is static and that re-selection reads the actual candidate set with j's tilt at 0.

### 2.3 Objections

**S1 (serious). Prop. CL1♭ ("class-1 tempering *is* the open read on summation-form blocks") holds only when the gates at a site's time equal the gates at the read. In general the open read conditions every past site at the *present* minimum gate. That is a different object from the join's class-1 copy, which conditions each site at the gate in force when it was observed.**
- In the proof, Δ_{M_s}b holds s's whole information, weighted at the read by min_{k∈M_s}μ^•_{t,k}, which is the present gate. Nothing in the trace keeps μ(t_s).
- C2 uses one constant gate, so it cannot tell the two apart.
- eq.py: two unit-information sites observed at gates 0.9 and 0.9, read at μ = 0.5. The encoding-time precision is 2.8; the open read gives 2.0.
- So the open read removes class 1's carried route, because it holds no past gate. That removal is IS-9-stronger than the join. But it is not the join's class 1:
  - it re-weights her whole past by today's need;
  - it has no "precision at encoding";
  - CZ5's ± marks, which compare tempered and untempered belief at the sites, have no object.
- §4.2's settlement of DA1 against DA4 ("the tempering is the read's weight") therefore rests on the false identity.

*Repair* (keeps the open read):
- Restate CL1♭ as a **replacement**, with what each side loses, as DB5 §4 does for its own choice:
  - the open read: no carried need-shaped precision, and marks only as reads at present gates;
  - carried copies: the class-1 route.
- If encoding-time precision is wanted, file the gate value μ_k(t_s) as the site's tempering coefficient inside the dividend Δ_{M_s}. That is a direct use, so it is the class-1 route made explicit, and the choice is a row of the join.

**S2 (serious). At 𝔟 ∈ {present, strict}, static key presence on reached coordinates deletes almost every key. And DB2's exclusion of DA6's copy key contradicts its own re-selection principle.**
- **The deletions.**
  - Under DB6's REACH(b), the closed-loop reach of an outside need's tilt is in general the whole act-reachable body. So κ_k carries a static presence ⊇ {k} ∪ (all needs whose tilts reach k's coordinates). In a coupled body that is nearly every need.
  - A label-{k} memory is then read with its key only when every reaching need is open too. Otherwise the open read falls to the sub-block without κ_k.
  - At the strict 𝔟 cells, keyed retrieval effectively vanishes, not merely "while the reaching need is closed".
- **The contradiction.** DB2 calls the copy x^{[R]} "a lifted plant, which no life lived". But the copy's direct body path is 𝔊, her declared body program (CV2; DB3 §4 uses it as "known exactly"). Its commands are the act law's scored candidates re-selected at the R-tilt on the coupled uniforms, which is (RSEL). So on the direct path the copy is:
  - a computation of her own code on the actual record;
  - identified;
  - never sent anywhere.
  
  By §1.2's own criterion that is a reading. Only the world-mediated part of her body's response would need a never-lived reply.

*Repair* (keeps "re-select, never re-live"):
- Classify the plant's direct path as a direct row and its world-mediated path as a mediator.
- Admit the direct-path copy key as a reading, at every 𝔟 cell, with static presence only on coordinates reached through world-mediated paths.
- DA6's ONE then becomes a slice of DB2, and keyed retrieval survives at strict 𝔟 wherever the body is code.
- Report the share of key coordinates withheld per label as a read.

**m1. Keys at 𝔟 = lived are the gate value μ^•_R (§2.5).**
- CCDA1 S3 (the key and the query drift with learned v_k, and the key saturates) carries over.
- *Repair:* DB6's signed margin, or DB1's innate cost.

**m2. FILL's cost table ("|R̄| ≤ 2, at most four times the labelled blocks") omits filtered class-1 blocks.**
- Their tempering monomials come from every need, so R̄ = K. The Kalman prediction step is nonlinear in information form, so it fills the union-closure.
- *Repair:* state those blocks' support as 2^{|O|} in the worst case, or confine CL1♭ to summation-form blocks and keep DA1's carried copies on the filtered ones, as §4.2 half-says.

**m3. The chain form reads q(R(ρ)) even when R(ρ) ⊄ O_t.**
- This includes dividends of a closed need inside R(ρ). It is harmless only because G_ρ = 0 then.
- *Repair:* write q(R(ρ) ∩ O_t), or say that the gate makes it moot.

**m4. ACTUAL is stated for the permissive cells. At the strict 𝔡 cell, world blocks carry presence dividends, so the open read of a world block is a mixture of readings with data withheld.**
- The acting belief about the world is then *not* the actual one. That is STRICT's content, but §0's headline does not say it.
- *Repair:* qualify ACTUAL's headline by the cell.

**Join count.** 2/2. The run index is the allocated lattice, and the store is the join's.
- S1's repair is a row of the class-1 choice.
- S2's repair re-types one row class.

---

## 3. DB3: the worth of an open need, solved on her own model

### 3.1 Strongest form
- **Values.** The values over open sets are a tower of KL controls. V_S is the soft-min of Q_S at temperature α/G_S under a default w_S built from lower pieces. Each level is a contraction with factor 1 − h_min, solved bottom-up.
- **The act.** The act is the top of the tower at the present.
- **Absorption.** Only at the present: S = O_t is fixed for the forecast, and reopening counts.
- **Learning.** Every piece is fitted by fitted value iteration on imagined sites, drawn from the need-free kernel, from twin and x^{[S]} starts, on a schedule fixed by the lattice.
- **Corners and results.** ROLL is the corner. LAST gives 17.1 against 3.3. R′ states the cause of the risk sign: the influence hazard h and drift that weakens deep in deficit.

### 3.2 Re-derived
- **The identity behind (POL) = (ACT).** Σ_{L⊆S}G_LΔQ_L = G_SQ_S + Σ_{L⊊S}(G_L − G_S)ΔQ_L holds because Σ_{L⊆S}ΔQ_L = Q_S with Q_∅ = 0. Every weight G_L − G_S is ≥ 0, since L ⊆ S implies min over L ≥ min over S.
- **TOWER(b) and (c).** For τ = α/G_S > 0, min_π{E_π Q + τKL(π‖w)} = −τ log E_w e^{−Q/τ}. Both that soft-min and E_w Q are monotone and non-expansive in the sup norm. So the map is a contraction with factor sup(1 − h) = 1 − h_min, given h ≥ h_min > 0. (TOW) is continuous as G_S → 0.
- **Forecast at a partly closed state.** At such a state, G_L = 0 for every L containing a closed member. So w_S is π_{S∩O(x)}: the forecast policy is exactly the future act law of the members still open. SUB holds. "The forecast and the act are one law" is right *at a common state*.
- **Present-only absorption.** Holds: needs outside S enter no ℓ_S, w_S or π_S. LAST reproduces CCDA3's X1.
- **R′.** V″ = (2/σ²)(hV − βV′ − ℓ) is right. The attribution of the deep concavity to h (vanishing as h → 0, which is DA3's R3) and to weakening drift is consistent with C4 and C5.
- **The lived TD correction row.** It is correctly typed as a row. Its sites are selected by which needs were open (CCDA1 S1 on DA3), so it is per path only at 𝔟 = lived given the body path. Kernel error otherwise goes uncorrected in the reference (STAB′(c)).

### 3.3 Objections

**S1 (serious). The reference start state x^{[O_t]} is not carried for most open sets. The fallback, the twin, is a body that never regulated any need. And mixing copy-state pieces with lived gates breaks TOWER(d)'s "(ACT) equals π_{O_t}(·|x_t)".**
- O_t changes with every opening and closing, while copies are carried only for used labels (§6.3: "the twin otherwise").
- A copy for an arbitrary O_t would have to run from birth with exactly O_t's tilts. That is DA2's full lattice of body runs, which DB3's cost section does not count.
- Under the fallback, Q_S(x^♮, u) prices how her acts relieve the deficits of a body unregulated in every coordinate. That body may sit deep in deficits she does not have, or be sated where she is not.
- (ACT) weights pieces read at x^{[O_t]} by gates read on x^•_t. So it equals π_{O_t}(·|x) at no single state x, and the "act is the top of the tower" claim holds only when the copy is her body.
- The start measure ν_S (twin states, and x^{[S]} for used S) also fits each piece where the twin goes, not where it is read. So Z′(c)'s extrapolation term is not small by construction.

*Repair* (keeps the tower, present-only absorption and imagined sites):
- Read the forecast at the present lived body at 𝔟 ∈ {lived, present}. There it is a present read, admitted (DB1's table), and the act becomes exactly π_{O_t}(·|x^•_t).
- At 𝔟 strict, either carry the copy lattice on DB6's closed-loop reach for the sets that occur (cost stated as a read), or list the forecast's start beside Prop. B's corner as a present body read.
- Keep ν_S per path (twin and copies). The projection error at the read point stays an A1 read, now measured at the point actually read.

**m1. The contraction needs h ≥ h_min > 0 everywhere, but h is "the join's" and learned.**
- *Repair:* state h_min as a structural floor (C2) or a learned quantity bounded below by a declared constant.

**m2. SEP(b) shows that min gates make order-2 pieces non-zero even on a factorised kernel (0.007 in C6). The separable prior (mean 0 on pieces of order ≥ 2) therefore shrinks a piece whose structural value is not 0.**
- *Repair:* centre the prior on the gate-induced piece. It is computable from the singletons alone by solving the pair's tower on the factorised product of their kernels.

**m3. Z′(b) inherits the kernel's per-path status, and §4 places the strict-𝔡 kernel on the join's agreement-window row.**
- By DB2's STATIC, that row leaks through absence.
- *Repair:* the static-presence row (DB1 S1's repair).

**m4. "Prop. TOWER(d): (ACT) equals π_{O_t}" and REVAL's "within H model steps revaluation is immediate" sit beside the claim that the act reads no Monte Carlo draw.**
- The one-step expectation in (Q) is taken "by the kernel's moments in 𝒬⁺ or fixed quadrature nodes". That is exact only for a kernel whose moments close under V_S, and V_S is nonlinear.
- *Repair:* state the quadrature (fixed nodes held across ticks, as DB5's NODES) and book its error in A1.

**Join count.** 2/2. Pieces are blocks, imagined sites are A2 sites in the replay row, and the act's cost term is replaced.

---

## 4. DB4: synthesis attention at frame rate, reading his state

### 4.1 Strongest form
- **The read.** SA runs as a tempered SMC step inside the tick. Rungs are chosen on the need-free population's ESS, each rung ends in resample-move under an MH kernel, and a power-posterior fallback at β_T < 1 keeps belief the generator's.
- **The prior once.** SA is the lift's filter, other consumers receive EP sites, and his blocks learn by online VBEM.
- **Need.** It reweights the components of a mixture proposal, so the normaliser is exact. Tilted particles join only the act's pool, on the need-free ladder.
- **His state.** z_b is read in her chart, with her need-free habit as the prior over his commands.
- **Identity.** Rest geometry, albedo, retargeting map and voice block form a slow slot. A fast residual carries what her body cannot make. At rest he reads 0.

### 4.2 Re-derived
- **E2.** Exact component normalisers give one estimand for every allocation; the differences are finite-K bias.
- **E3's rung rule.** For lognormal log-weights, β = √(log(K/n*)/s²) keeps the mean ESS near n*.
- **E4's null space.** A free rest geometry against per-frame commands has a null space of dimension dim U, pinned by the zero-mean prior on Δ^u.
- **VBEM.** It counts the likelihood once and the prior zero times as data.
- **Q′(c).** At γ_k = 0, K_k = 0 surely.
- **The fixed-lag smoother and EM.** Both are standard (Olsson et al. 2008; Cappé–Moulines 2009).

### 4.3 Objections

**S1 (serious). (SITE) divides SA's posterior by the *consumer's own* predictive. That removes the right prior only when the consumer's predictive marginal on η_j equals the prior SA used, which is the lift's propagated predictive. Otherwise the site is the likelihood times a ratio of two priors, and the prior is again miscounted.**
- E1 assumes "a consumer with the same prior".
- eq.py, with lift prior 𝒩(0, 1) and likelihood information (1, 1):
  - a consumer whose predictive is 𝒩(0.5, 0.5) receives the site (0, 0), so the frame's evidence is lost;
  - a consumer whose predictive is 𝒩(0, 4) receives (1.75, 1.0), so the prior is double-counted in precision.
- Consumers such as the timing arcs read on z_b, or the identity block, hold their own beliefs about η_j. So the two predictives differ in general.

*Repair* (keeps SA as the lift's filter and the (OBS-L) format):
- Form the site as Λ_j[P̂_t] − Λ_j[P̂_t^{pred}], where P̂^{pred} is the propagated β₀ population SA actually used as prior. Then the consumer multiplies the site into its own predictive.
- DB1's export (particles weighted by p(o | 𝔊(h))/q̄(h), with no π) is the particle form of the same message and can be used as is.
- Alternatively, give η_j to exactly one block (the lift), so that no second prior over it exists.

**S2 (serious). The rung rule's guarantees are weaker than stated. "β_T is a function of the need-free population only" holds only if the act pool does not draw on the frame budget B. And an ESS floor on weights does not detect the loss of particle diversity, which makes the exported sites overconfident.**
- **The budget.** §3.2 step 5 stops "when the frame's budget B (renders) is spent". The act pool's tilted particles are moved "by the same kernels" at every rung, so they spend renders too.
  - If they spend from B, β_T falls with K_k, and so with present need.
  - P̂ and every site are then formed at a need-set temperature, and they are carried.
  - DB5's shared price, which buys K_k from one capacity, makes this the default unless it is excluded.
- **The diversity.** With K₀ ≤ 48 particles in d ≈ dim 𝒵 + dim U (tens to hundreds), resampling followed by one MH move can leave many particles as copies of a few ancestors while the weight-ESS stays ≥ n*.
  - A collapsed population under-states posterior spread. The EP site Λ_j[P̂] − Λ_j^{pred} is then too precise, and the "counted once" guarantee fails in precision.
  - The same genealogical degeneracy biases the fixed-lag smoother behind (VBEM) when L exceeds the coalescence time.

*Repair* (keeps the tempered sampler and the fallback):
- Reserve a need-free budget B_∅ (a hyperparameter of computation) for the need-free ladder, run that ladder to completion first, and charge the act pool to a separate budget, which is DB5's to price.
- Choose each rung on ESS *and* on a move diagnostic (acceptance or expected squared jump distance, with as many MH moves as are needed to reach a floor). Trigger the fallback on either.
- Inflate site covariances by a particle variance estimator (for example Lee–Whiteley's), and cap L by the estimated coalescence time.
- None of this adds a rule or a kind.

**m1. (NORM-∅) and (NORM-act) are written as single-step importance weights with denominators q̄. After the first resample-move the weights are incremental tempered ratios p^{β_{j+1}−β_j}, and q̄ no longer appears.**
- Prop. Q′(a)'s balance-heuristic argument covers the β₀ augmentation only. Correctness after that comes from MH invariance.
- *Repair:* write the weights as Del Moral, Doucet and Jasra (2006) do, with q̄ entering only at β₀ and in the independence-MH acceptance.

**m2. "At rest he reads 0" holds once ι_b has converged, and it then means "his long-run mean expression is rest". That follows from the zero-mean Δ^u prior (E4).**
- A stranger at the innate prior reads part of his resting face as commands until g^rest is learned.
- *Repair:* state both, and report the posterior mass on rest as a read.

**m3. If MC noise makes a site indefinite, clipping its eigenvalues at 0 discards information in a direction that depends on the particles drawn.**
- The act pool's draws are need-dependent, but sites come from P̂, so this is need-free. That holds only if the clipping is applied to P̂'s sites alone.
- *Repair:* say so in C1.

**Join count.** 2/2. The tempered SA is the perceive row of rule 1, VBEM is the generalised-Bayes step, and q_φ's sleep update is an A2 site.

---

## 5. DB5: one price for every present read

### 5.1 Strongest form
- **One problem.** Every present read is one Matějka–McKay problem at one shared price λ_t: memory slots, present sites, SA's proposal components and timing arcs.
- **Solved twice per tick.** The twin problem (μ ≡ 0) alone may feed anything carried or stored. The present problem feeds only the act.
- **Nodes.** The context law sits on fixed scrambled-Sobol nodes plus one present node, so consideration moves only at KKT crossings.
- **The solver** admits items by vertex-direction steps, certifies the support by KKT, and breaks ties by maximum entropy.
- **Stakes** are expected log-score gains, so they are blind to valence (VB).
- **PRICE-TYPE.** A price shared across needs may set nothing that lasts. This is the theorem that forces the double solve.

### 5.2 Re-derived
- **MONO.** V(λ) is a maximum of functions affine in λ, so it is convex, and I*(λ) is non-increasing. λ_t, defined as a minimum, is well defined.
- **ADMIT(a), (c).** A vertex-direction step increases the concave objective whenever max e > 1. At μ ≡ 0 the present problem is the twin's identically.
- **EV.** KKT gives E_ĝ r_a ≤ 1, and Markov's inequality then bounds false admissions by η.
- **PRICE-TYPE.** The existence argument is right, and K4 is an honest instance (13.07 against 6.95).
- **VB.** Mutual information is invariant under bijections of y. K5 matches.
- **The 54 → 7 claim.** It confounds the node count (i.i.d. at M = 64 against fixed nodes at M = 256), so I re-ran it at matched M (k2.py). Over 59 steps the support changes 51 times (i.i.d., M = 64) and 52 times (i.i.d., M = 256), against 5 (fixed, M = 64) and 7 (fixed, M = 256). **The claim holds:** the reduction is due to fixed nodes, not to the larger M.
- **ZERO and PATH.** Per tick, at μ_j = 0, j's labels have G = 0, its perception component does not exist, and λ_t depends on μ_{−j} only.

### 5.3 Objections

**S1 (serious). The draw carrier contradicts PRICE-TYPE. Consumers "that keep a record" read the *present* solution through a Gumbel draw (§2.1, §2.5's timing arcs). That record is stored, and it was set by the shared λ_t. NOLAST(b) types such outputs by "the gates that entered". Under one shared price, every open need entered, so a record is typed by the open set at its tick.**
- Two failures follow.
  - **(i)** If the record is read by a memory whose label omits an outside need that was open, PRICE-TYPE's own argument applies, and IS-9 per path fails.
  - **(ii)** If instead typing by the open set excludes it from such memories, then admission depends on which needs were open. That is the CCDA1 shared fault, and by DB2's STATIC it leaks through absence.
- K4 is exactly case (i) for a carried precision. Recorded timing emissions are the same thing in a store.

*Repair* (keeps one price and the double solve):
- Let a recorded consumer record only the **emitted** act. That is world at 𝔡 = 0, and at 𝔡 strict it carries the act law's *static* label (DB2's MED), which is history-free.
- Any other recorded draw uses the twin solution, or a price λ_R typed by its own label (§4 Row 2).
- State this in (TYPE): "stored" includes records, and the only stored output of the present solution is the emission under the cell's typing.

**m1. "Zeros outside S are exact" describes an ε-certified point.**
- An item with e_a ∈ (1, 1 + ε_KKT] is excluded although the optimum gives it mass.
- *Repair:* call the support ε-certified, and book ε_KKT's effect on consideration in A1, beside the node gap.

**m2. "One capacity C" is solved per problem, but both problems run every tick.**
- The twin's carried particles (K₀) and the present problem's tilted particles are charged to different solutions. So realised processing per tick is up to 2C, and the present problem never sees the twin's spend.
- This matters for the join with DB4 (DB4 S2).
- *Repair:* state what C caps. The natural reading: the twin's solution is reserved, and the present problem prices only the increment over it.

**m3. K_k = ⌊K₀α_t(k)/Σα_t(c)⌋ is a step function of μ.**
- The act's pool jumps at thresholds that are not KKT crossings.
- *Repair:* randomised rounding on the tape, keyed by need-free identity, or continuous weights on a fixed tilted set.

**m4. The strict-𝔡 row conditions ĝ on the twin's act "except in agreement windows". That is a run-time presence decision and leaks by STATIC.**
- *Repair:* the static-presence row.

**Join count.** 2/2. The read replaces READ^q's form, the class-1 copies stay as in DA1 (DB5 §4's reference), and nothing priced is carried.

---

## 6. DB6: the keyed family over a life

### 6.1 Strongest form
- **The key** is the signed margin to the satiated set on the label's copy. It has no atom, no ceiling and no learned scale.
- **Footprints** are joint over (P_b z, ζ) and floored by the cue's own uncertainty. They route both write and read. Outshining and Eich's cue-dependence follow from r(1 − r).
- **REACH.** The copy's reach is closed-loop, which withdraws COLLAPSE♯.
- **SYNC.** Per path forces a coupling without communication.
- **The rest.** EST names the estimand. SPLIT carries both columns. A ladder of drift scales is priced by the commit (LAD). JOIN_BF prevents both pruning and dilution. Recall is crowded only within its region.

### 6.2 Re-derived
- **MARGIN(a), (b) and (f).** sd_k is 1-Lipschitz and continuous across ∂𝒮_k, it holds no learned quantity, and affine rescalings of d_k are absorbed by Gaussian footprints. The "no atom at 0" holds wherever 𝒮_k has interior and the copy's margin has a continuous law, which is the generic case. C4: 0 against 0.226.
- **OUT(a).** σ(x)(1 − σ(x)) = e^{−|x|}/(1 + e^{−|x|})² ≤ e^{−|x|}. C2 matches.
- **SYNC(a).** Holds: a maximal coupling needs π^•, which carries j.
- **SYNC(b).** The quantity is the optimal *worst-case* guarantee. Gumbel-max attains Σ_i 1/Σ_j max(p_j/p_i, q_j/q_i) ≥ (1 − TV)/(1 + TV), and C1 matches.
- **LAD(a).** With q_ℓτ_ℓ ∝ τ_ℓ^{1−β}, the sum over saturated rungs (τ < Δ) gives Δ^{1−β}, and the linear rungs (τ > Δ) give Δ·Δ^{−β}. So the exponent is 1 − β. C3b is consistent.
- **DIL(b).** The Gaussian Bayes factor with known noise is right, and the crossing at n_new ≈ log(n_old)/δ² is right.

### 6.3 Objections

**S1 (serious). SYNC, REACH(b) and SYNC(d) together say this: a label-R copy is her whole act-reachable body, run with the needs outside R never regulating, coupled to her draws only without communication, and never re-merging when commands are continuous. Nothing bounds that body over a life. So the copy gap ‖Δ^{¬R}‖ has no stated bound, EST's gap bound L·E‖Δ^{¬R}‖ can be vacuous, and keys may be margins measured in a body region she never visits.**
- In the copy, needs outside R are moved only by the habit and the world. Where the habit does not regulate them, their deficits drift to the body's physical range.
- If the body couples them to R's coordinates (shared resources, saturations), R's margin in the copy is then read in a regime that the lived body, which is regulated, never enters.
- No re-merge can fix this per path. Re-merging into the lived body imports j's past, and that is SYNC(a)'s own argument.
- The same applies to DB1's κ, to DB3's x^{[S]} starts and to DB5's copy queries. DB6 is where it is now forced into view.

*Repair* (keeps the copy key):
- Declare in C2 that the body program under habit-only regulation has a compact invariant range (physical saturation), so that every copy is bounded.
- Report the stationary copy gap per label as a read, beside |↓𝓛_used|.
- Offer two rows. At 𝔟 = lived, SPLIT's lived column already reads the lived conditional. At the strict cells, offer DB2's static deletion of reached coordinates as the alternative to the copy (DB2 S2's repair narrows that deletion to world-mediated reach).
- Say in §3.4 that EST's bound is informative only where the copy gap is small.

**m1. The header ("its agreement with her lived draws is at most (1 − TV)/(1 + TV), a tight bound") and SYNC(c) ("cannot be made to stay closer than (1 + TV)/(1 − TV)-fold disagreement allows") read as a per-pair cap.**
- It is the optimal worst-case *guarantee*. For a given pair, Gumbel agreement exceeds it: C1's own example gives 0.631 against 0.539, and eq.py gives 0.5 against 0.333 at p = (½, ½), q ≈ (1, 0).
- *Repair:* "at worst" in both places.

**m2. The floor Σ_cue vanishes in the key block when the copy's body is known exactly.**
- That is the case on the direct path, since the copy is a run of her own program, so Σ_ζ = 0.
- Footprint sharpness in ζ then rests on the conjugate Normal–inverse-Wishart prior alone.
- *Repair:* say so, and keep the per-pool prior scale (learned by empirical Bayes) as the floor in the key block.

**m3. REACH(d) puts a label-indexed class-1 belief copy p^{[R]} into every copy of the down-closure.**
- That is a belief block per used label, not only a body run, and §3.3's size paragraph counts only body steps and act-law evaluations.
- *Repair:* add the belief copies to the size statement beside the count.

**m4. The Tobit row is invoked for 𝒮_k with empty interior. A need sated on a lower-dimensional set (a set point) is common for two-sided regulated variables.**
- *Repair:* state which innate needs are one-sided (margin) and which are two-sided (Tobit, or the body-coordinate row). The answer is a C2 fact about her body.

**Join count.** 2/2; 8 folded and 14 apart.
- Copies are indexed runs.
- Footprints, rungs and P_b are fields and blocks.
- The size statement grows by the belief copies (m3).

---

## 7. Joins and special cases

**One present read.**
- DB1's Λ_μ is DB2's (OPEN) with R(ρ) = ∅.
- DB2's reader-relative form is the general one: the Lovász extension at (1_{R(ρ)}, μ).
- DB3's gated Möbius sum Σ_{L⊆O_t}G_LΔQ_L is (LOV) on S ↦ Q_S.
- DB5's stakes are (LOV) on the additive set function s_0 + Σ_{k∈S}s_k, and on the monomial G_R s_R.
- So "one read" is a theorem across four designs. The join should write it once, in DB2's reader-relative form.

**Chain against tower.**
- DB1's |O| chain forecasts and DB3's 2^{|O|} value reads are not in conflict. The act's present read needs only the chain. DB3's nested defaults need every lower set at every forecast state.
- Settled: the chain for the act, the full lattice up to order r for the cached values (DB1 m5).

**The forecast's start.**
- DB1 forecasts from actual belief and her lived body; DB3 from the copy x^{[O_t]}.
- Settled by cell: the lived present read at 𝔟 ∈ {lived, present}, the copy or a listed route at 𝔟 strict (DB1 S2, DB3 S1).

**Presence at the strict cells.**
- DB2's STATIC refutes DB1's (PRES), DB3's and DB5's strict-𝔡 agreement-window rows, and DB5's open-set typing of recorded draws.
- DB2's static presence is the one per-path-exact form, and STRICT states its price.
- This is the round's main settlement on this angle.

**Keys.**
- The candidates: the gate value (DB2), the innate cost with a hurdle (DB1), and the signed margin with a Tobit row (DB6).
- DB6's margin removes all three of CCDA1's faults.
- DB1's hurdle on c is the untied corner of DB6's Tobit row.
- DB2's gate key is the drifting one.
- Settled: the margin, with the Tobit row for needs sated on a set without interior.

**Copies.**
- DB1, DB3, DB5 and DB6 read copies; DB2 excludes them.
- By DB2 S2's repair, the direct-path copy *is* a DB2 reading (re-selected commands run through her own program). So DB6's ONE becomes a slice of DB2's lattice, and DB2's deletion applies only to world-mediated reach.
- DB6's SYNC binds every copy, including DB1's and DB3's.
- The boundedness of copies (DB6 S1) is shared by all four copy readers.

**Class 1.**
- DB1 and DB5 keep DA1's carried copies, tempered at encoding.
- DB2's open read is read-time tempering (DB2 S1).
- These are two different operators, so the join must choose, as a row with each side's loss. DB5 §4's table is the template.

**Perception.**
- DB1's (SA^MH) is DB4's tempered sampler with one rung.
- DB4 is the general form.
- DB5's priced allocation replaces DB4's Binomial K_k, provided that the need-free ladder's budget is reserved (DB4 S2, DB5 m2).
- DB1's likelihood-message export is the correct divisor for DB4's sites (DB4 S1).

**Twin carries, present acts.** One principle now appears in four places:
- DB5's double solve;
- DB4's two normalisations with a need-free ladder;
- DB2's version ∅ beside the open read;
- DB3's imagined sites in lives free of outside needs.

The join should state it once as the clause it already is in RT^κ: *every carried or stored quantity is computed at μ ≡ 0 or at its own label's needs. The present gates touch only the act's read.*

**Join count per design.**

| With | Rules | Kinds | Folded / apart | What changes in size |
|---|---|---|---|---|
| DB1 | 2 | 2 | 8 / 14 | π becomes static; two route rows |
| DB2 | 2 | 2 | 8 / 14 | run index = allocated lattice; the plant's direct path is re-typed as a direct row |
| DB3 | 2 | 2 | 8 / 14 | up to 255 value blocks; copies only where carried |
| DB4 | 2 | 2 | 8 / 14 | the particle set with z_b; a fixed-lag window per party |
| DB5 | 2 | 2 | 8 / 14 | none carried; a cache of the twin's solution |
| DB6 | 2 | 2 | 8 / 14 | belief copies per used label; rungs per slot |

Every design stays one operation in the join: 2 write rules, 2 kinds of state.

---

## 8. Strongest operations
- **DB2's readings with the open read,** once S1 (class 1 stated as a choice) and S2 (direct-path copies admitted as readings) are applied. It is the general frame that contains DB1's record-and-cell construction, DB6's copy key and the line's typing, and its STATIC result is the round's sharpest mathematical fact.
- **DB3's tower,** with the start state set by cell. It is the strongest *new operation* on the act side: a nested KL control whose temperature carries IS-9.
- **DB6's keyed family,** with the margin key, joint footprints and SYNC. It is the strongest on the memory side, and its REACH and SYNC are the honest statements of what copies cost.

---

## 9. Proposed slots for round DC (a deepening round; six)

| Slot | Deepens | Slot |
|---|---|---|
| **DC1** | DB1 + DB2 + DB6 | **The join written once, on readings of one life.** DB2's reader-relative open read as the one present read. DB6's margin key with the Tobit row. Direct-path copies as readings, with SYNC coupling and world-mediated reach deleted statically. Static presence at every strict cell, with withheld mass as a read. The forecast's start by cell. The class-1 choice stated with each side's loss. The route table per cell with every present body read listed. The final count |
| **DC2** | DB2 | **Readings, with her body as code.** The plant split into a direct row and a mediator. FILL with filtered blocks and their real support. CL1♭ as a stated replacement, or encoding-time gates filed as dividend coefficients. STRICT's withheld mass and the separable-versus-total gap as reads, at K10's scale |
| **DC3** | DB3 | **The tower read where she is.** Start states by cell, with the act exactly the tower's top at a common state. The value cache against the chain read. A prior centred on gate-induced interaction. Quadrature on fixed nodes. A floor on h. Model exploitation under the kernel's posterior. What the lived correction row may and may not add per path |
| **DC4** | DB4 | **Synthesis attention whose exports are counted once in every consumer.** Sites divided by SA's own prior, or particle likelihood messages. A need-free reserved budget. Rungs chosen on ESS and on mixing. Site variance inflation and a coalescence-bounded smoother lag. SMC-sampler weights written correctly. Identification for a stranger against an acquaintance |
| **DC5** | DB5 | **One price, with nothing priced in the store.** Recorded consumers only through the emission under the cell's typing. What C caps across the twin and present problems, with the twin reserved. Continuous allocation of tilted particles. ε-certified support. Joined with DC4's ladder so that the price never sets β_T |
| **DC6** | DB6 | **Copies over a life.** A compact body range as a C2 condition, and the stationary copy gap per label. SYNC as the join's one coupling. Belief copies in the size statement. One-sided against two-sided needs (margin or Tobit). The NIW floor in the key block. The ladder's identified span against `own.time`'s place |

---

## 10. Sources

**In the record** (checked by the designers or by earlier critics, as each design marks):
- the Lovász extension and the Choquet integral: Choquet 1954; Lovász 1983; Grabisch 1997; Chateauneuf–Jaffray 1989;
- information flow: Austin–Flanagan 2009 and 2012; Rafnsson–Sabelfeld 2013;
- separable effects: Robins–Richardson 2010; Stensrud et al. 2022;
- Matějka–McKay 2015; Lindsay 1983; Wang 2007; Chatterjee–Diaconis 2018;
- SMC and EM: Del Moral, Doucet and Jasra 2006; Beskos, Crisan and Jasra 2014; Olsson et al. 2008; Cappé–Moulines 2009; Minka 2001;
- coupling without communication: Bavarian et al. 2020; Daliri, Musco and Suresh;
- KL control and kernels: Todorov 2009; Tsitsiklis–Van Roy 1997; Jazwinski 1970.

**Prior reading** (not re-checked this session): Lee and Whiteley's variance estimator for SMC (2018); Gilks–Berzuini 2001.

No dataset or code was downloaded. No experiment was run.
