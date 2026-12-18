# DT2: The unit-free ledger. One cube per source, one frame for every record, one rule for what a path holds

**What this design does.** It deepens DS2's vertex ledger beside the join, so that no ledger read depends on a unit the record does not carry, and no read mixes records kept in different coordinates. There are seven moves.

1. **A8, mark-splitting-proofness, is adopted. The presence cube becomes one cube per source.**
   - DS2's per-sample thinning made one ownership cell (O-deg) depend on how a source's record is cut into marks: 0.500 → 0.333 when each mark is split in two (CCDS1 K3, re-derived).
   - Every other cell reads only vertex records, and vertex records do not change when a mark is split into copies with the same content. So the per-sample interior served only the cell that A8 rules out.
   - Presence is therefore redefined as **the probability that a source's whole record is kept**. X(s) is the multilinear extension of the vertex game: one interior, the same one the rows already used.
   - **On this cube O-deg is O-eq** (Owen 1972; Sun and Sundararajan 2011), so **O-deg is withdrawn on the cube.** It keeps a stated unit only under the reference baselines, as Aumann–Shapley on input interpolation, where its unit is the affine structure of the typed sample space and A8 holds (§5).
   - The plug-in, Monte Carlo thinning and the crossing-rate rule leave the cube.
   - **Prop. UNIT-FREE:** every ledger read under B-absent is a fixed linear function of vertex records. So the ledger adds no unit of its own, and any unit dependence a read has is inherited from the lived law.
2. **One rule for what a path holds (HOLD).**
   - A path cell names which laws are re-run on the reduced record; everything else is held at its lived value.
   - **P-direct** re-runs the direct reads of the removed players' marks and each row-reachable statistic's own recursion. It holds the fast state, every parameter and every U4 refresh output, frames included.
   - **P-state** also re-runs the fast flow. **P-life** also re-runs the commit.
   - Under P-direct and P-state every vertex record is therefore in the lived frame by construction. This settles the disagreement CCDS1 found between DS2 §6.1 and §2.2.
3. **One frame (COORD).** Every stored statistic carries its frame (driver whitening, outcome whitening, span basis, version). Before any read combines records, each is mapped by a change of basis into the lived frame at the read's version. The map is the identity under P-direct and P-state, and a stated congruence under P-life, with a frame residual where spans differ.
   - **Prop. FRAME:** mixing records in any common frame and then recomputing derived quantities gives the same derived quantities, up to the orthogonal ambiguity of whitening. "Lived" is the frame of record because R4's recomputation runs there.
   - **HULL is stated per path.** The cone properties hold under every path; "possible record" holds exactly under P-life only.
4. **Randomness keyed by tick, law, purpose and index.** A counter-based generator (Salmon et al. 2011) makes every draw the same draw at every vertex, whatever was removed. So X(1_T) is well defined, and differences between vertices carry common random numbers.
5. **Every non-but-for cell is computed on the quotient** {𝒯, ¬𝒯}, per label under scope-by-label. Joint-label dividends are reported as interaction mass. A vertex holding only F's samples or no samples at all (stand-alone and empty) is needed only by O-rest and O-eq. Costs are stated per cell and per path (§9).
6. **Missingness:** the MNAR pattern-mixture offset is given its entry point and its sufficient statistics in the store, so every MNAR row is a store read. LIVE is restated with the MAR default named as the one place where the lived law must take an unidentifiable stance. The zero-evidence claim at a vertex is replaced by DT1's QUIET′ bound.
7. **Two facts found here and placed beside the switches (nothing chosen):**
   - **(a) With lane rates on every clock** (CCDS1's repair of DS2-S2), removing a source reaches content it never entered, through its clock. A3 (dummy) then holds for a lane only where the learned rate is zero.
   - **(b) A vertex record that removes a player puts that player's clock beyond G_det at once.** So every B-absent vertex record is indexed by the continuation row of each removed player's clock: `ache.ages` for an outside sector's players, `own.time` for hers, the joint clock for mixed lanes. `mourn.drains` and `ache.ages` therefore meet in the store, not only in the lived law.

**The `mourn.drains` table is re-issued with six coordinates, none chosen** (§11). O-deg moves under the reference baselines with its unit stated, and is withdrawn on the cube. The continuation index and the MNAR row sit beside the table.

**One page for round DU** states the joined operation's invariants and its open seams (§18).

**Count, with the DQ join and DT1's lived law inside it: 2 write rules, 2 kinds of state, 4 commit laws, 4 tick laws, 1 true-state compartment.** Nothing is named. No switch is decided.

Designer DT2, round DT (a deepening round under the daily pace), 2026-12-18. Slot (00-brief.md, DT2 row): *The ledger free of units and in one coordinate system. A mark-splitting axiom; the by-degree ownership cell given a stated unit or withdrawn. One rule for the direct path, every vertex record transported to lived coordinates before rows mix them; HULL stated per path; randomness keyed by tick and law. The remaining minors closed; the `mourn.drains` table re-issued, none chosen. A one-page statement of the joined operation's invariants and open seams, for the widening round DU. Final count.* The task adds: close every point of CCDS1's objections to DS2 (S1–S3, m1–m8), each repair stated.

**Read (binding).**
- Round DT's 00-brief.md and its Rules for a design.
- problem-core-operation.md (the operator direction of 2026-12-13).
- /home/user/affect/brief.md (Goal, Principles 1–10).
- report.md: the summary before Report 121, with the open-questions list, and Report 121.
- Round DS in full: 00-brief.md, DS1, DS2, critic-CCDS1.md.
- Round DQ at the places cited: DQ1's objects and count (§0, §18); DQ2 §0.3, §6.2 (HOR′) and §7.

**Independence.** I read no round-DT design. DT1 writes the lived law. I use its statistics only through five properties, R1–R5 (§7.4), that any version of the DT1 slot has. Where my reads depend on a choice DT1 makes (whether a block's mask outcome is born at its first arrival; whether stored pairs are carried in whitened or base frames), I say so and give the reading under each choice.

**Primary sources checked this session (web records and abstracts; nothing downloaded):**
- **Salmon, Moraes, Dror and Shaw,** *Parallel random numbers: as easy as 1, 2, 3*, SC'11 (2011), DOI 10.1145/2063384.2063405. Counter-based generators: each output is a keyed bijection of a counter, so any draw is addressable without consuming the stream before it (§3).
- **Sun and Sundararajan,** *Axiomatic attribution for multilinear functions*, arXiv 1102.0989 (2011). A unique path attribution method satisfying affine scale invariance and anonymity exists if and only if the characteristic function is multilinear, and it is the Aumann–Shapley–Shubik method (§4).
- **Billera and Heath,** *Allocation of shared costs: a set of axioms yielding a unique procedure*, Mathematics of Operations Research 7(1) (1982) 32–39. Aumann–Shapley pricing characterised on differentiable cost functions, scale invariance among its axioms (§5). I read the record and abstract only, so I cite the paper for the characterisation and the scale-invariance axiom, not for a count of axioms.

**Prior reading, not re-checked:**
- Owen (1972), multilinear extensions; Friedman (2004); Lundstrom, Huang and Razaviyayn (2022); Weber (1988); Derks, Haller and Peters (2000); Vasil'ev (1978); Kalai and Samet (1987); Friedman and Moulin (1999); Aumann and Shapley (1974); Mirman and Tauman (1982); Banzhaf; Wang and Jia (2023).
- Rubin (1976); Little (1992); Little and Rubin (2002); Molenberghs et al. (2008); Liang and Zeger (1986).
- Kulhavý and Kárný (1984); Griewank and Walther (2000); Koh and Liang (2017); Ilyas et al. (2022); Ghorbani and Zou (2019); Bourtoule et al. (2021).
- Glasserman and Yao (1992) on common random numbers.
- For the operations compared: Vaswani et al. (2017); Katharopoulos et al. (2020); Schlag, Irie and Schmidhuber (2021); Yang et al. (2024) on gated linear attention; Gu, Goel and Ré (2022); Gu and Dao (2023); Weston, Chopra and Bordes (2015); Graves et al. (2014); Ramsauer et al. (2021); Rao and Ballard (1999); Friston (2010).

**No validation.** I ran no simulation of her, no scripted party, gate or benchmark. Seven private algebra checks of identities are in /tmp/claude-0/DT2/ (c.py → c.out). They evaluate fixed polynomials, fixed small matrices and a fixed scalar function. They are not evidence and are cited only as arithmetic beside an identity (§20).

**Words.**
- Record 𝔛, marks, player p = (sector, role), vertex record Q^{(T)}, entry set E, lane Q_E, BAR, G_fit, G_det, HOR′, (CLOCK), and the rows M-keep ‖ M-residue ‖ M-drain are as in DS2.
- **A frame** is the coordinate system in which a stored statistic's numbers are written: driver whitening, outcome whitening, span basis and version (§6.2).
- **The lived frame at version v** is the frame in which the lived run holds its statistics at v.
- **A reduced record** is the record with some players' marks removed (B-absent), or with their marks interpolated toward a reference (the reference baselines).
- **𝒯** is the coalition a row acts on; ¬𝒯 is the rest.

---

## 0. The operation, defined once

**The host** is the DQ join with DT1's lived law inside it (Report 121's strongest line). It has two write rules, the tick (T1–T3 with (STEP)) and the commit (U1–U4); two kinds of state; and P, the bank, as the one true-state compartment. DT1 carries DS1's shrinkage 𝔖 with the rate cap, one jointly whitened outcome, the mask vector as one block, QUIET′ with the centred score, and entry lanes with rates on every clock and an ℓ_q hazard combination.

This design changes **one thing in the lived law** (how random draws are addressed, §3). It adds **one read**, the ledger, which is BAR in kind 2 and read by no law.

**Objects.**
- **Kind 1** is as in the join under DT1. Every stored statistic additionally carries its frame tag φ = (v, G_d, G_o, B). These are tags, not quantities: under P-direct and P-state they equal the lived tags.
- **Kind 2 (the store)** is as in DS2: per window, the start checkpoint, the evaluator snapshot, samples by player with their typed features, the observation indicators o, and the arrival tracker's predictive p. DS2's per-window seeds are replaced by one counter key (§3).
  - **Added as derived records (BAR):** for each row-reachable statistic Q and each vertex T that a kept cell needs, the vertex record Q^{(T)} under P-direct, folded off the tick and indexed by the continuation row of every player that T removes (§7.3); shadow checkpoints for P-state and P-life, made lazily; and, for the reference baselines, the per-window input-interpolation quadrature records where a kept graded cell needs them (§5).

**The forward map (rule 1, the tick).** T1–T3 and (STEP) as DT1 writes them, at full presence. No law in the tick reads presence, a vertex, a shadow, a frame tag other than its own, or the ledger. Every random draw is G(κ; tick, law, purpose, index) (§3).

**Learning (rule 2, the commit).** U1–U4 as DT1 writes them. The ledger fold is a read of the store, run in the commit or in idle time. It is not a law of her state.

**The ledger (a read of the store; BAR; never in the tick).**
- **Presence (PRES′).** For s ∈ [0,1]^𝒫,

  **X(s) := Σ_{T⊆𝒫} μ_s(T) X(1_T),  μ_s(T) := ∏_{p∈T} s_p ∏_{p∉T}(1 − s_p),**

  with X(1_T) the value the join's laws give on the record reduced to the players in T. Draws are keyed, held quantities are at lived values per the path cell (HOLD), and each removed player's clock is continued by its continuation row (§7.3).
- **Fold (tier 1).** P-direct vertex records, per window in window order, from the store.
- **Replay (tier 2).** P-state and P-life vertices, on demand, from the latest shadow checkpoint.
- **Reads, all after COORD:**
  - dividends d_Q(S) = Σ_{T⊆S}(−1)^{|S∖T|} τ_T Q^{(T)};
  - shares share_𝒯(Q) = Σ_{S∩𝒯≠∅} ω_S(𝒯) d_Q(S), on the quotient;
  - presence rows Q̂_κ = Σ_T μ_κ^C(T) τ_T Q^{(T)};
  - linear rows with a cone projection;
  - graded cells under the reference baselines only.

  Here τ_T is the change of basis from vertex T's frame to the lived frame at the read's version (§6.2). Derived quantities are then recomputed (R4), including the read's own whitening.

**Composition over time.** As in the join: score before fit; evaluator before the window; executed parameters before the step. The ledger composes exactly because each vertex record is the same law run on a reduced record with the same keyed draws (Prop. EXACT, §7.1). At M-keep every read is the lived Q^{(1)} = Q.

---

## 1. The repairs at a glance

| CCDS1 on DS2 | What was wrong | Repair here | § |
|---|---|---|---|
| **S1** O-deg depends on the mark cut | per-sample thinning gives 1/(n+1), which moves with frame rate (K3) | **A8 adopted.** Presence redefined per source (PRES′), so every B-absent read is vertex-linear and A8-proof (Prop. UNIT-FREE). O-deg on the cube is O-eq and is **withdrawn**. O-deg keeps a **stated unit** under the reference baselines (affine structure; Aumann–Shapley on input interpolation), where it is A8-proof | 2, 5 |
| **S2** lanes build in P-direct and the product clock | entry sets by direct read; additive hazards | DT1's slot (rates on every clock with a spike at zero; ℓ_q). Here: the ledger runs on those lanes. Two facts found: removal reaches content through clocks (A3 per lane is learned), and vertex records are indexed by continuation rows. The joint clock beside the switches re-issued as a family | 7.2, 7.3, 11 |
| **S3** vertex records in different frames; §6.1 against §2.2 | P-direct's refresh ambiguous; Σ μ_T Q^{(T)} adds matrices in different units | **HOLD:** one rule per path. **COORD:** each record mapped to the lived frame before any mix. **Prop. FRAME:** mixing is frame-free up to whitening's rotation. **HULL per path** | 6 |
| m1 A1 circular | it assumed O-F's leak | A1 restated; the host defect cited from DQ2's text | 10 |
| m2 FAMILY on exact X | the "piecewise C¹ with jumps" caveat belonged to the plug-in | under PRES′, X is a multilinear polynomial: FAMILY unconditional on the cube; the crossing-rate rule kept only on input paths | 4.2, 5 |
| m3 seeds ill-defined under thinning | stream desynchronisation | counter-keyed draws G(κ; tick, law, purpose, index) in the lived law and at every vertex | 3 |
| m4 A5 fails for O-eq under scope-by-label | Shapley not splitting-proof in the rest (K10) | **A5′:** every non-but-for cell on the quotient {𝒯, ¬𝒯}, per label; joint-label dividends reported as interaction mass | 4.3 |
| m5 Data Banzhaf misdescribed | it is a derivative of the multilinear extension | the difference of two product rows (κ_p = 1, 0; others ½) | 4.4 |
| m6 MAR with no MNAR entry | LIVE silently includes it | δ_{b′} entry point; its sufficient statistics stored; LIVE′ names the default | 8 |
| m7 graded-cell costs | Monte Carlo × K_AS × lifelong replays | no graded cells on the cube. Under the reference baselines: costs per path, with P-state and P-life graded cells by first-order plug-in and exact quadrature at sampled windows as the read | 9 |
| m8 out-of-date interface facts | ρ_b, admission as event, zero mask evidence, D-time | row-reachable list rewritten for DT1's statistics; soft admission re-evaluated at vertices; QUIET′ at vertices; D-time in lane form | 7.4, 8.4 |
| **Slot:** one page for DU | — | invariants and open seams | 18 |

---

## 2. Presence, defined once, per source (A8)

### 2.1 The axiom

**A8 (mark-splitting-proofness).** Let 𝔛′ be obtained from 𝔛 by replacing every mark of some player by k ≥ 1 marks with the same content within the same tick. If every vertex record is unchanged (X′(1_T) = X(1_T) for every T), then every share, every row and every ledger read is unchanged.

**Why it binds her.** Frame rate, analysis window length, and whether two features of one frame are one mark or two are choices of the sensors and of the typing, not of her life. A switch cell whose value moves with them would let a sensor setting decide part of what a switch reaches. That is the species of defect CCDK2 found for a tolerance hyperparameter.

**What A8 does not demand.** A8 conditions on the vertex records being unchanged. If the lived law itself counts copies (a count statistic doubles), the vertex records change, and A8 asks nothing of the ledger. Whether the lived law is split-invariant is a lived-law property: DT1's, and Principle 5's ablation test. The ledger's obligation is to add no unit of its own.

### 2.2 Why per-sample thinning fails A8, and what replaces it

DS2 kept each mark independently with probability s_p. On a joint component saturated by any one of n marks, the diagonal share is 1/(n + 1). Splitting each mark in two gives n → 2n with every vertex unchanged, and the share moves: 0.5 → 0.333, 0.333 → 0.2, 0.167 → 0.091, 0.048 → 0.024 for n = 1, 2, 5, 20 (check A). That is CCDS1 K3, re-derived.

**Which reads depend on the interior at all.**
- A vertex method (an ownership cell whose weights ω_S do not depend on the quantity: O-F, O-rest, O-eq, every random-order and every weighted value) reads X only at the vertices.
- A presence row reads vertex records.
- Only a graded method reads the interior: on DS2's cube, that is O-deg alone.

So the per-sample interior served exactly one cell, the one A8 rules out.

**PRES′ (presence, per source).** s_p is the probability that player p's whole record is kept, independently across players:

  **X(s) := E_{T~μ_s}[X(1_T)] = Σ_T μ_s(T) X(1_T).**

- **It is defined for every law.** Each vertex is a reduced record, and every law of the join is defined on records with gaps. DS2's law-by-law table (§2.2 there) gives what each law does at a vertex, and it carries over unchanged.
- **It is the rows' interior.** Rows already read "a random subset of sources was kept" (DS2 §7.1). So attribution and rows now live on one cube with one meaning.
- **It is exact on additive functionals.** For X additive over players, X(s) = X(0) + Σ_p s_p(X(1_p) − X(0)), the weighted functional. This is the same "weight in every empirical measure" property DS2 derived, now per source.
- **It is a polynomial.** X(s) is multilinear in s, the multilinear extension of the vertex game (Owen 1972). CCDS1 m2 is therefore closed in its strongest form: FAMILY holds on exact X with no smoothness caveat (§4.2).

**Prop. UNIT-FREE.** Under PRES′:
- **(i)** every ownership read and every presence row under B-absent is a fixed linear function of vertex records, with coefficients that depend only on (S, 𝒯, κ, the copula);
- **(ii)** it therefore satisfies A8, and A4 for every reparameterisation of a sample, because a vertex never looks inside a sample;
- **(iii)** its dependence on any unit (sampling rate, mark cut, feature scaling) is exactly that of the vertex records, which are runs of the lived law.

*Argument.* (i) holds by §4.2 below: on a multilinear X, every admissible method is a Harsanyi sharing system with fixed weights. (ii) and (iii) follow from (i).

**What is withdrawn with the per-sample interior:**
- DS2's plug-in (tempering and weighting as the row-1 approximation);
- Monte Carlo thinning means;
- the crossing-rate split on the cube;
- R-lin(O-deg) under B-absent.

Nothing in the lived law changes.

**What is lost, stated.** A read that gives less to a source whose effect is saturated by a small part of its record has no meaning without a unit that says what "a part of its record" is. The record has no such unit of its own. If the operator's wording of a switch needs that reading, the unit is part of the wording, and it is written beside `mourn.drains` as a fact (§11), not as a cell.

### 2.3 The cube's interior, read in words

At s, each source is either wholly kept or wholly removed, with probability s_p. A row at κ is a probability mixture of lives with whole sources removed. An attribution reads how the vertex game's dividends are shared.

---

## 3. Randomness keyed by tick, law, purpose and index

**The defect (CCDS1 m3).** With a sequential generator, a removed sample changes how many draws later laws consume. Every later draw then shifts, and X(𝔛_T) depends on generator plumbing, not on the record.

**The repair.** One counter-based generator G (Salmon et al. 2011), with one key κ per life fixed at birth and stored in kind 2. Every draw any law makes is

  **u = G(κ; t, ℓ, π, i),**

with t her tick index (or window index for commit laws), ℓ the law's identifier, π the purpose within the law, and i the index within that purpose (a particle index, a grid cell, a quadrature node).
- Removing a player removes marks, not ticks, so t is the same at every vertex.
- A law that draws a data-dependent number of variates draws indices 0, 1, 2, … within its own (t, ℓ, π). The first m draws are the same at every vertex, whatever m is there.

**What it gives.**
- **Well-definedness.** X(1_T) is a function of the reduced record, κ, the hyperparameters and the held quantities. This is what DS2's "same seeds" meant, now true.
- **Common random numbers at no cost.** Vertex differences, and so every dividend, cancel the shared draws' noise wherever the laws are monotone in them, as common random numbers do for simulated differences (Glasserman and Yao 1992). This is a property of the read's variance, not a claim about her.
- **Replay.** R2 (a window is reproduced exactly from its checkpoint) needs no stored seed stream, only κ.
- **The lived law.** Draws are addressed instead of streamed. Their joint law is unchanged, so no lived behaviour changes. The tick cost is one keyed bijection per draw (Philox-class generators are built for this).

**Constants.** The key κ is drawn once at birth (structural: one life, one key). G is a structural choice: any keyed bijection with BigCrush-class quality.

---

## 4. Axioms, FAMILY on the cube, the quotient, Banzhaf

### 4.1 The axioms (all structural)

| # | Axiom | Statement | Why it binds her |
|---|---|---|---|
| A1 | Completeness | Σ shares + X(0) = X(1) | a row acts on a part; the rest is the exact remainder |
| A2 | Additivity | shares of X₁ + X₂ add | lasting quantities are sums of lanes and increments |
| A3 | Dummy | X independent of s_p ⇒ share_p = 0 | a row never reaches what a player did not enter. **With lane rates on every clock, p is dummy for a lane only if p ∉ E and ρ_{E,p} = 0 (§7.2)** |
| A4 | Invariance | unchanged under any reparameterisation of p's samples (B-absent); under invertible affine ones (reference baselines) | her coordinates are relearned each version |
| **A5′** | **Splitting-proofness, both sides** | 𝒯's share is unchanged by any partition of ¬𝒯 or of 𝒯 into players, except the declared F-both sub-cell | how the world is cut into sectors and roles is a typing convenience |
| A6′ | Lived neutrality | no law reads a cell, a ledger read or a frame other than its own | the lived law must be the same under every placement |
| A6 | Storage neutrality | what the store keeps does not depend on any cell (it keeps every continuation index, §7.3) | every cell must be reportable side by side |
| A7 | Positivity | X non-decreasing on the cube ⇒ every share ≥ 0 | a row never takes more than a player added along any monotone route |
| **A8** | **Mark-splitting-proofness** | §2.1 | sensor rates and mark cuts are not her life |

### 4.2 Prop. FAMILY on the cube, unconditional (m2)

Under PRES′, X is multilinear: X(s) = Σ_S d_X(S) ∏_{p∈S} s_p.

- **(a)** A1–A3 with A7 leave the mixtures of monotone path methods (Friedman 2004, with the positivity that Lundstrom et al. 2022 show is needed). X is a polynomial, so no smoothness caveat applies.
- **(b)** On a multilinear X, every monotone path γ shares each dividend with fixed weights,

  **ω_S^p(γ) = ∫₀¹ ∏_{q∈S∖p} γ_q(t) dγ_p(t) ≥ 0,  Σ_{p∈S} ω_S^p = 1,**

  independent of X. So every admissible method on the cube is a Harsanyi sharing system (Vasil'ev), inside the selectope. The edge paths are the orders, so the random-order values are included.
- **(c)** Degree proportionality (DS2's N5) gives equal shares within each S, because every monomial has exponents in {0, 1}. **So O-deg = O-eq on the cube** (Owen's diagonal formula). With anonymity, the symmetric method is unique exactly because X is multilinear (Sun and Sundararajan 2011).
- **(d) Signed quantities:** X = (X + Kψ) − Kψ, with ψ = Σ_p s_p multilinear and K ≥ max_p |∂_pX|, as DS2 wrote. Unchanged.

**What this gives the ownership coordinate.** On the cube it holds exactly the vertex cells O-rest ‖ O-eq ‖ O-F (with the random-order and weighted values between them, which the record names no use for). O-deg is not a separate cell there.

### 4.3 A5′: every non-but-for cell on the quotient (m4)

**The defect.** Under scope-by-label, ¬𝒯 for one label contains the other labels' players. Shapley is not splitting-proof in the rest: the share of F in s_F s_{R1} s_{R2} is 1/3 against 1/2 on the quotient (CCDS1 K10, re-stated).

**The repair.** Every cell is computed on the two-player quotient game {𝒯, ¬𝒯}:
- O-F: X(1) − X(1 − 1_𝒯);
- O-rest: X(1_𝒯) − X(0);
- O-eq: the mean of the two.

Each needs only the vertices 1, 1 − 1_𝒯, 1_𝒯 and 0, all records, so A5′ holds on both sides.

- **The one declared exception** is the F-both sub-cell "two players (independent)". It reads the three-player game {F-d, F-c, ¬F} by choice of the record's wording, not by accident of typing.
- **Under scope-by-label** each label ℓ has its own quotient {F_ℓ, ¬F_ℓ}: 2L + 2 vertices for L labels, not 2^{L+1}.
- **The joint effects of several labels** are not shares of any label. They are reported as interaction mass, 𝕀 restricted to label coalitions, read from the stored label vertices or by replay.

### 4.4 Data Banzhaf (m5)

Banzhaf's value of p is the partial derivative of the multilinear extension at the centre: ∂_pX(½·1) = X(s)|_{s_p=1, others ½} − X(s)|_{s_p=0, others ½}. That is **the difference of two product-copula presence rows,** not the row at κ = ½ (check E: −0.85958 by both routes, against a row value of 0.26925). Wang and Jia's robustness argument (noise cancels in that difference) is the same reason §3 keys the draws.

---

## 5. The reference baselines: where graded cells live, with their unit stated

**The interpolation.** Under B-lived, B-innate and B-cond, a player's marks are moved toward a reference rather than removed: x_p(β) = r_p + β_p(x_p − r_p), with r_p the reference law's mean (or the conditional mean under B-cond), and the record otherwise intact. X^{ref}(β) is the join's laws on that record, with keyed draws and the held quantities of the path cell. This is DQ1's Rule FROM and DQ2's FROM-F, written once.

**Graded cells here, with their unit.**
- **O-deg := Aumann–Shapley along the diagonal β = t·1.** On input interpolation it is the cost-sharing price mechanism of Aumann and Shapley, characterised on differentiable functions by Billera and Heath (1982) and Mirman and Tauman (1982), with scale invariance among the axioms.
  - **Its unit is the affine structure of the typed sample space** (constraints.md's feature typing). An invertible affine reparameterisation of x_p commutes with interpolation toward r_p, so the share is unchanged (check G: 1.16225 in both coordinates).
  - Under a non-affine reparameterisation it is not. That is the stated price of having a unit at all.
- **A8 holds** whenever the lived law is split-invariant: copies of a mark are interpolated identically, so the record's content at every β is unchanged.
- **O-ser** (Friedman and Moulin's serial rule) needs a cardinal demand per player. Its unit is her lived whitened metric at the read's version, the only metric the record offers.
  - *Fact:* a read of a fixed past under O-ser moves as her floor changes later. This is a fact beside the cell, not a defect of the cell.
- **B-cond** is defined with O-F / R-pres only (A3 fails otherwise; Sundararajan and Najmi 2020), as before.
- **The crossing-rate split** survives here only, for hard events along β paths (births in U3). DT1's soft admission has no event, so admission needs no split.

**FAMILY under the reference baselines.** X^{ref}(β) is not multilinear in general. A1–A3 and A7 on its C¹-with-jumps class leave the mixtures of monotone path methods, as in DS2 §4.2(a). This is the one place the caveat remains, and it is now confined to input paths.

---

## 6. One rule for paths, one frame, HULL per path (S3)

### 6.1 HOLD: what each path re-runs and what it holds

**(HOLD)** A path cell names the laws re-run on the reduced record. Every other quantity is held at its lived value at that tick.

| Path | Re-run on the reduced record | Held at lived values |
|---|---|---|
| **P-direct** | (i) every tick read of a removed player's marks: the perceptual likelihood factors, the reading 𝓡_v, the admission weight a_t, (STEP) and (CLOCK); (ii) each row-reachable statistic's own recursion in U2 (its increments, its own data-dependent forgetting M^{(T)}, its counts, its lanes on the vertex's clocks) | the fast state; every parameter; **every U4 output** (frames S_b and Ω, Ω°; spans U_b and e_u; atlases; caches BF_u, π_u, q_u; allotments; horizons); hazards; the version |
| **P-state** | P-direct's, plus the fast flow T1–T3 (the shadow) | every parameter and every U4 output |
| **P-life** | everything: T1–T3 and U1–U4, births included | nothing but the record, κ and hyperparameters |

**The disagreement in DS2 is settled.** §6.1 there said P-direct holds state and parameters; §2.2 there recomputed refresh from vertex moments and re-proposed the floor deviation. Under HOLD:
- the floor tracker's statistics are row-reachable, so their recursion is re-run at a P-direct vertex, on the deviation re-evaluated without the removed driver marks;
- the floor **used as a frame** is a U4 output and is held.

So the vertex has a record of what its floor statistics would have accumulated, written in the lived frame. That record is reachable by rows (driver role), and no vertex re-whitens anything.

**Why this rule.** A path is a statement of how far a removal propagates. Re-running a frame while holding the state that frame normalises would propagate the removal into the units but not into the content. That is no reach of any path the record names.

### 6.2 COORD: every record in the lived frame before any mix

**Frames.** Every stored second-order statistic of DT1 is one of the following:
- a driver-side Gram matrix (masked pair Σ, mask-block Fisher moment, matrix count 𝒩, floor moment);
- a driver–outcome cross matrix (C);
- an information-form pair (score, Fisher) on slopes.

Its frame is φ = (v, G_d, G_o, B):
- G_d maps state-block base coordinates of version v to her floor-whitened coordinates (S^{−1/2});
- G_o maps outcome base coordinates to the jointly whitened outcome coordinates (Ω^{−1/2}, and Ω°^{−1/2} for the mask vector);
- B is the span basis (which directions exist; births).

A change of frame acts by **Σ ↦ AΣAᵀ, 𝒩 ↦ A𝒩Aᵀ, C ↦ A C Hᵀ**, and contragrediently on information forms, with A and H the driver and outcome changes of basis.

**(COORD)** Before a dividend, share, row or any read combines records, each vertex record is mapped by τ_T into the lived frame at the read's version:
- **P-direct and P-state:** τ_T = id. Frames are U4 outputs and are held (HOLD), so every vertex record is already in the lived frame. The lived law's own carry at refits (DS1 §5.3's congruence, REPROJ at declared upgrades) is applied to every vertex record exactly as to the lived one.
- **P-life:** A_T = S_lived^{−1/2} S^{(T)1/2}, and H_T = Ω_lived^{−1/2} Ω^{(T)1/2} on the outcome side. Where B^{(T)} ≠ B_lived (births differ):
  - lived directions absent at T get the prior record (zero increments);
  - directions born only at T have no lived coordinates. Their mass is the **frame residual**, reported as a read, never mixed.

**Prop. FRAME (mixing is frame-free).** Let records R_T be given in base coordinates. For any invertible common frame G_c, mix the transported records with weights μ_T, then whiten the mixture by the mixed floor statistic (R4). Every derived quantity of the join that is equivariant under orthogonal rotations is unchanged by the choice of G_c: eigenvalues of whitened Gram matrices, singular values of whitened cross matrices, and the generalised spectra that set Bayes factors and widths.

*Argument.* Mixing is linear, so Σ_T μ_T G_c R_T G_cᵀ = G_c(Σ_T μ_T R_T)G_cᵀ. Whitening by the mixed floor F̄ in frame G_c gives (G_cF̄G_cᵀ)^{−1/2}G_c = O·F̄^{−1/2} for an orthogonal O (polar decomposition). So the whitened quantities differ by O alone. *Check C:* three frames (identity, a random matrix, one vertex's own whitening) give identical whitened spectra (0.566812, 1.424756, 2.386345), identical cross singular values (1.078065, 0.251335), and identical generalised spectra (0, 0.087335, 0.618974).

**Why "lived" is the frame of record.** By FRAME, any common frame gives the same reads. The lived frame is chosen because:
- R4's recomputation of the read's own derived quantities (its own drained floor, its own whitening, its q_u and widths) is a run of the lived U4 refresh, which reads statistics in the lived frame;
- under P-direct and P-state, records are already there, so the lived frame costs nothing.

A row's read is then whitened by its own mixed floor statistics (under the driver role the floor is row-reachable), by one congruence, exactly as the lived law does at a refit.

### 6.3 A seam in the lived law found while writing COORD (for DT1 and the critic)

DS1's directional forgetting computes M = I − (1 − √a)Φ(Φ + Σ̄)⁺ with Σ̄ := 𝒩^{−1/2}Σ𝒩^{−1/2}.
- Under a change of frame A, Φ, Σ and 𝒩 transform by congruence, but 𝒩^{−1/2} does so only for orthogonal A.
- So M is equivariant (M ↦ AMA^{−1}) only under orthogonal changes of frame. *Check D:* the error is 1.8·10⁻¹⁵ under an orthogonal change and 0.64 under a general one.

**Consequence.** DS1 carries stored pairs by a general congruence at every refit (T_b = S_new^{−1/2}S_old^{1/2}). So a lived pair depends on the history of frames, not only on the record. LIVE still holds, since frames are functions of the record, but "the evidence of the same data" is not one object.

**Effect on the ledger: none.** COORD transports at read by a change of basis of the final record, so it is exact whatever the history.

**Repair, for DT1 (either one).**
- **(a)** Keep every evidence statistic in the version-fixed base frame, apply forgetting there, and whiten only at read (R4). The history dependence then vanishes, and the forgetting's frame becomes one stated structural choice.
- **(b)** Replace Σ̄ by a congruence-equivariant per-direction average, e.g. the scalar trace-normalised count per row, which is DR2's scalar count at its known price.

I adopt neither, because the lived law is DT1's slot. Both are written in §18 as an open seam.

### 6.4 HULL per path

| Path (loop) | Cone properties of rows (PSD, counts ≥ 0, simplex) | What a vertex record is | A presence row is a possible record? |
|---|---|---|---|
| P-direct | yes | the statistics her laws would accumulate from a partial input with her state, parameters and frames held: a **partial evaluation** | no. It is a mixture of partial evaluations, in one frame |
| P-state, open | yes | her tick laws on the reduced record with learning frozen at lived values, the world's other samples as recorded | a possible record of a **frozen-learning run on a recorded input** |
| P-state, closed | yes | as above, with the world's responses re-predicted by her own forward model | of a frozen-learning run on a model-completed input |
| P-life, open | yes | **her full laws on the reduced record** | **yes, exactly (HULL)**: a probability mixture of records her laws produce on records |
| P-life, closed | yes | her full laws on a record partly generated by her own model | yes, of model-completed records |

- **The cone properties hold under every path,** because each vertex record is in its cone and COORD's maps are congruences.
- **"A possible record of her life" in the strict sense holds under P-life only,** and there only up to the frame residual, which is reported.
- Under P-direct, the honest sentence is "a mixture of partial evaluations of her laws, all in her lived frame". That is what DQ2's FROM-F always was.

---

## 7. The ledger, exact, on DT1's lanes

### 7.1 Prop. EXACT (kept)

For every row-reachable Q, every vertex T and every path cell:
- **(i)** Q^{(1)} = Q;
- **(ii)** the dividends formed at read by Möbius inversion of τ_TQ^{(T)} are the dividends of the quantity;
- **(iii)** every presence row, ownership read and B-absent cell is a fixed linear function of the transported vertex records.

*Argument.* As DS2 §6.2, with two additions:
- keyed draws make each Q^{(T)} a function of the reduced record (§3);
- COORD makes the linear combination well defined (§6.2).

### 7.2 Lanes with rates on every clock: what removal reaches (S2's consequence for the ledger)

Under DT1, a lane E carries a rate ρ_{E,p} ≥ 0 on every player's clock, with a spike-at-zero prior. Its retention is

  **exp(−r^B n_W − ‖(ρ_{E,p} Δ_eff,p)_p‖_{q_E}),**

with q_E ∈ [1, ∞] learned: q = 1 is the product clock and q = ∞ the minimum. At a vertex without p, p's clock shows one gap from p's first possible sample.

**Fact (removal through the clock).** If ρ_{E,p} > 0 for a lane whose content never read p (p ∉ E), then at the vertex without p that content fades on p's clock. So p's but-for share in it is positive: it is a dividend of (the content, p's clock).
- **In words:** where her life taught her that some content keeps only while a source keeps arriving, removing the source removes that content too.
- **Ownership:** this dividend sits in 𝕀. R-pres and O-F count it as p's. O-rest gives it to the rest. O-eq halves it.
- **A3 per lane is learned.** p is dummy for lane E exactly when p ∉ E and the posterior on ρ_{E,p} sits on its spike at zero. So the reach of `mourn.drains` is partly a fit of her life, generically per lane. This is a fact beside the switch, not a choice.
- **Under DS2's entry lanes** (rates only for p ∈ E) the fact did not arise, which was the P-direct lean CCDS1 found. With CCDS1's repair it arises, and the ledger reports it.

*Illustration only, not a part:* content built while two streams were both active, which her life showed to stay predictive only while one of them kept arriving, gets a positive rate on that stream's clock. A removal row on that stream then reaches it. Nothing names either stream.

### 7.3 The continuation index: where `mourn.drains` meets `ache.ages` and `own.time` in the store

At a vertex that removes p, p's gap exceeds G_det,p from early in the record. Beyond G_det, a clock's continuation is the place of the switches: `ache.ages`'s rows (A-world ‖ A-meet ‖ A-cont) for an outside sector's players, `own.time`'s rows for her own, and the joint clock for lanes straddling a cut.

**Fact.** Every B-absent vertex record of a lane with ρ_{E,p} > 0 depends on the continuation row for p's clock.
- **Under A-meet,** p's absent clock never advances, so the content keeps.
- **Under A-world,** it fades at the long rate.
- **Under A-cont,** it fades at the fitted rate continued.

**Repair of what would otherwise break A6.** The store keeps each such vertex record **indexed by the continuation row** of each player the vertex removes:
- 3 rows for a vertex removing F's players;
- 3 × 3 for a vertex that also removes her own (the stand-alone 1_𝒯 and empty 0 vertices, needed only by O-rest and O-eq);
- the joint-clock family for mixed lanes.

Every cell is then reportable side by side whatever is later worded.

**Fact beside `mourn.drains` × `ache.ages`.** Under R-pres / O-F, only the vertex 1 − 1_𝒯 is needed, and it is indexed by `ache.ages`'s row alone. Under O-rest and O-eq the stand-alone and empty vertices are also needed. They carry `own.time`'s index too, because without her own samples her clocks are beyond G_det as well.

So the ownership cell decides whether `own.time` enters a `mourn.drains` read. This is a fact, not a choice.

### 7.4 What the ledger needs from DT1 (R1–R5), and the row-reachable list rewritten (m8)

- **R1, record-functional.** Every lasting statistic is a function of the record, κ, the hyperparameters and versions, through laws defined on any record.
- **R2, replayable.** A window is reproduced from its checkpoint, κ and its samples.
- **R3, cone-stored.** Gram, Fisher and count matrices are PSD; scalar counts are ≥ 0; weights are on simplices.
- **R4, derived recomputed.** Bayes factors, inclusion posteriors, q_u, widths, the depth form, exposure and every whitening are recomputed from read statistics, never mixed.
- **R5 (new), frame-tagged.** Every stored statistic declares its frame and its linear action under a change of frame (§6.2).

**Row-reachable list (DT1's statistics).**
- **Lanes:** every lane with an outside player in E **or with ρ_{E,p} > 0 for an outside p** (§7.2), in every clocked compartment.
- **The jointly whitened consequence evidence:** the stacked pair (Σ, C) or its information form, with matrix counts. F-c's part consists of the coordinates of F's outcomes inside the stacked outcome.
  - At a vertex without F-c, those coordinates are missing on every tick. DT1's law already handles missing outcome coordinates through the observed submatrix of Ω (pairwise-available moments), so the vertex is a run of the lived law, and Ω is held under P-direct and P-state.
  - The cross-covariance between F's outcomes and the rest's lives in Ω, a U4 output: refit only under P-life.
- **The mask vector block:** its score and Fisher with the centred ŝ, its working covariance Ω°, and the tracked arrival p per coordinate.
- **The floor:** the shape S̄_b, the level belief σ_b², R, and exposure E, under the driver role only (DS2's ρ_b is withdrawn, CCDS1 seam 1).
- **The selection model's sufficient statistics** (Schur partials' inputs; the hyper-g integrals are derived, R4).
- **Soft admission** (CCDS1 seam 2): a_t is re-evaluated at each P-direct vertex from the reduced tallies. No plug-in and no crossing split are needed, because a_t is continuous.
- **D-time** (CCDS1 seam 3), if that `ache.ages` sub-cell is read: the evidence compartment's world-clock leak is in lane form (a lane per entry set, on its players' clocks). A6′ is kept in that cell.
- **Never reached:** the body atlas, the need gates, W_mk.

---

## 8. Missingness: the MNAR entry point, LIVE restated, and the vertex without arrivals

### 8.1 The entry point (m6)

**MAR-ŝ** (DT1's statement, with the regressors DT1 fixes for CCDS1 DS1-m3): P(o_{t,b′} = 1 | ŝ_t, e_{t,b′}, h_t) = P(o_{t,b′} = 1 | ŝ_t, h_t), with h_t the summary of the past that DT1 adds to the regressors.

**The entry point.** A pattern-mixture offset δ_{b′} ∈ ℝ^{p_b′} states how unobserved outcomes would differ from what the observed regression predicts. It enters the stacked score as the unobserved outcomes' expected contribution:

  **C ← C + Σ_{t: o_{t,b′}=0} (ŝ_t − ŝ̄)·δ_{b′}ᵀ Ω^{−1}_{·,b′},**

and as nothing else. δ = 0 is MAR-ŝ.

**Its sufficient statistics are already in the store.** For any δ, the term needs only Σ_{t:o=0}(ŝ_t − ŝ̄) and the window count of non-arrivals per block, in the window's frame. These are kept per window, so **every MNAR row is a store read**, computable for any δ and any vertex, side by side (A6).

**LIVE′.** The lived run is a function of the record, the key κ, the hyperparameters, and **the MAR-ŝ default (δ = 0)**.
- This is the one place where the lived law must take a stance that her record cannot identify (Molenberghs et al. 2008): any law that pools outcomes must say what unobserved ones contribute.
- δ = 0 is the stance that needs no unidentifiable number. It is a lived default at the place of `detach` and `omission.stings`, written as such, not a finding and not a choice of those switches.
- Every other placement cell is a function of the store (A6′).

### 8.2 The vertex without a consequence player's arrivals (seam 4)

DS2 said a mask block whose outcome is constant 0 at the vertex has zero directional evidence "with the intercept". CCDS1 showed that this holds for a fitted intercept, not for a tracked arrival rate: the Fisher sum grows with the stretch.

Under DT1's centred score and QUIET′:
- at the vertex without F-c, F's mask coordinates are constant 0;
- the centred score is exactly zero;
- the Fisher increment is bounded by QUIET′: about H̄·T·tr Λ over a stretch of length T, saturating under directional forgetting.

So the vertex record carries QUIET′'s bounded drift toward "inconsequential", never past the ceiling. That is what her laws do on such a record, and the vertex reports it.

**Dependence on DT1, stated.** If DT1 creates a block's mask coordinates only at their first arrival (a U3 birth), then at this vertex they never exist and their evidence is exactly absent. If the coordinates are typed from the start, QUIET′'s bound applies. Either way the vertex is a run of the lived law. The two readings differ by at most QUIET′'s bound, written beside `detach` and `omission.stings` by DT1.

---

## 9. Off the live loop: tiers and cost per cell and path (m7)

### 9.1 Tiers

| Tier | When | What |
|---|---|---|
| 0: tick | live | T1–T3, (STEP), at full presence, with keyed draws. Nothing else |
| 1: fold | at the commit, or in idle or off-time, in window order, before eviction | P-direct vertex records for the vertices kept cells need, per continuation index |
| 2: replay | on demand, at read | P-state and P-life vertices; reference-baseline graded cells beyond first order; any other quotient |

### 9.2 Cost, per cell and path

Notation: V is the number of distinct vertices a cell set needs, c₁ the cost of one T1 evaluation, c₃ that of T1–T3, c_U that of one commit, K_AS the quadrature nodes, I the continuation index count, and h the ticks per window.

| Cell | Vertices needed | P-direct (tier 1, per tick folded) | P-state (tier 2, per read) | P-life (tier 2, per read) |
|---|---|---|---|---|
| R-pres / O-F, B-absent | 1, 1 − 1_𝒯 | 1 · c₁, ×I(`ache.ages`) | 1 shadow from the first removed mark, × I; lazily checkpointed, so one span of c₃ per read | as P-state plus c_U per window replayed |
| O-rest, O-eq, B-absent | + 1_𝒯, 0 | 3 · c₁, the last two × I(`ache.ages`) × I(`own.time`) | 3 shadows, same indexing | 3 life replays, same indexing |
| F-both, two players | all 8 of {F-d, F-c, ¬F} | 7 · c₁ (indexed) | 7 shadows | 7 life replays |
| scope-by-label, L labels | 2L + 2 | (2L + 1) · c₁ | 2L + 1 shadows | 2L + 1 life replays |
| any graded cell (O-deg, O-ser), reference baseline | K_AS interpolation nodes per player set | K_AS · c₁ per tick on the fold (exact for polynomial increments with Gauss–Legendre nodes, as DQ1) | **first-order plug-in** (the gradient at β = 1 along the shadow, one adjoint pass); exact K_AS-node shadows only at sampled windows, as the read | first-order plug-in; exact node replays at sampled windows as the read |
| B-cond (O-F only) | per-increment conditional means | 1 · c₁ per tick | as R-pres | as R-pres |

- **Consequence-role vertices** (removing F-c only) cost a re-weighting of the window's outcome coordinates and counts, not a T1 evaluation, as DS2 found.
- **No Monte Carlo thinning remains** on the cube (§2.2).
- **Storage.** Per row-reachable statistic: V vertex records × the continuation index × the path cells kept, plus the feature record for replay (Principle 7; tens of megabytes per lived hour, as DS2 estimated). Once the operator words the switch and its neighbours, the unneeded indices are not needed. That is a fact, not a proposal.
- **The eviction barrier** is kept as DS2 wrote it, plus one clause: a window leaves only after every continuation index of every kept vertex has folded it.

---

## 10. Arithmetic A1, restated (m1)

**A1, restated.** Take one joint increment 1.125 and one pure-rest increment 0.875, with retentions 0.5 on F's clock and 0.9 on the rest's.
- Dividend accumulators give 1.800, 1.575 and 1.350 at M-keep under ω = 0, ½ and 1 (check B).
- **They match the lived quantity only when each increment's leak equals the leak of the accumulator it is owned by.** With the joint increment on an entry lane that ages on both clocks (DS2's own law), the lived quantity is 1.125·0.5·0.9 + 0.875·0.9 = **1.294**, matching no ω (CCDS1 K7, re-derived).
- So A1 shows why dividend storage is inexact. It does not show which ω a lived law "has", and it is not cited for the host defect.

**The host defect stands on the text.** DQ2 §7 computes the F component "with 𝒯 the F-typed inputs within the placement coordinate in force", against ν_ref, and DQ2 §0.3 builds the depth form from the summed components. So the DQ join's lived widths inside the horizon depended on the role cell and, through ν_ref, on ϑ_N's row. CCDS1 confirmed this. A6′ with lanes repairs it.

**The ablation line**, restated: "dividend accumulators in place of vertex records: M-keep returns the lived quantity only when every increment leaks with its owner's accumulator".

---

## 11. The `mourn.drains` table, re-issued (none chosen; none called the reference)

**Domain.** The row-reachable list of §7.4, beyond G_det, on the slow spectrum, under HOR′ (rows may differ only where her record cannot detect the difference). Never a need, the body atlas, W_mk or a need gate. Rows act on transported statistics; derived quantities are recomputed (R4).

| # | Coordinate | Cells | Horizon-free sentence |
|---|---|---|---|
| 1 | **depth** | M-keep ‖ M-residue (atom + slab) ‖ M-drain | what she learned from the source, beyond what her life can test: stays ‖ partly stays ‖ fades |
| 2 | **role** | F-d ‖ F-c ‖ F-both; under F-both: one player (comonotone) ‖ two players (independent) | what the source moved in her ‖ what came back from it ‖ either, counted once ‖ counted per role |
| 3 | **row form / ownership** | under every baseline: R-pres ‖ R-lin(O-rest) ‖ R-lin(O-eq); **under reference baselines only, also:** R-lin(O-deg) [Aumann–Shapley on input interpolation; unit: the affine structure of the typed sample space] ‖ R-lin(O-ser) [unit: her lived whitened metric at the read's version] | what would not be there had the source been absent ‖ what it alone would have produced ‖ an equal part of what it produced with the rest ‖ (reference baselines) a part in proportion to its marginal contribution along the straight path to the reference ‖ whichever moved further, in her metric |
| 4 | **baseline** | B-absent ‖ B-lived ‖ B-innate ‖ B-cond (B-cond with R-pres only) | as if no sample of it ever arrived ‖ as if it had sat at its lived mean ‖ at the innate mean ‖ at its mean given the rest |
| 5 | **path** | P-direct ‖ P-state ‖ P-life; under the last two, loop open ‖ closed (HOLD, §6.1) | its direct entries only ‖ also through her state ‖ also through her learning; with the world held ‖ re-predicted by her own model |
| 6 | **scope** | scope-by-sector ‖ scope-by-label (each label on its own quotient; joint-label effects as interaction mass) | any outside source of that sector ‖ each enrolled one apart |

**Withdrawn from the table, with reasons:**
- **R-lin(O-deg) under B-absent.** On the per-source cube it is O-eq (§4.2). On the per-sample cube it moves with the mark cut and fails A8 (§2.2).
- **The per-sample interior, the plug-in, Monte Carlo thinning and the cube's crossing-rate split** (§2.2).

**Beside the table, not inside it (none chosen):**
- **Continuation index** (§7.3): each B-absent vertex record is read under the continuation row of each removed player's clock: `ache.ages` (A-world ‖ A-meet ‖ A-cont), `own.time` ((i) ‖ (ii) ‖ (iii)), and the joint clock.
- **Joint clock** (beside `own.time` × `ache.ages`): under DT1's ℓ_q lanes the lived law fits q_E per lane inside the horizon. Beyond G_det the cells are q continued as fitted ‖ q = 1 (product) ‖ q = ∞ (minimum). All three are members of the fitted family, so none breaks continuity of the form. Only the first continues the fitted value.
- **MAR-ŝ ‖ MNAR offset δ_{b′}** (beside `detach` and `omission.stings`; §8.1). Every δ row is a store read.

**Facts beside the table (none is a choice):**
- **Possible records.** Only R-pres keeps drained quantities possible records, and only under P-life in the strict sense (§6.4). Under P-direct and P-state, R-pres keeps the cone properties and the one-frame property. The R-lin forms need a cone projection on Gram matrices, counts and simplices; its read is the projected mass.
- **Where cells differ.** Given role, baseline and path, the ownership cells differ only by the interaction mass 𝕀. With lane rates on every clock, 𝕀 includes the content-by-clock dividends of §7.2.
- **Reach is partly learned.** A row on p reaches every lane with p ∈ E or ρ_{E,p} > 0. The second set is a fit of her life (§7.2).
- **`own.time` enters through ownership.** Under R-pres / O-F only `ache.ages`'s index enters a read. Under O-rest and O-eq `own.time`'s enters too (§7.3).
- **A unit for "how much of its record".** No unit-free reading exists under B-absent (§2.2). A wording that needs one supplies its unit.
- **B-cond** is defined only with R-pres / O-F.
- **At full drain under (R-pres, B-absent, P-life, open)** the read is the K4 vertex 1 − 1_𝒯, as before.
- **Floor statistics** are in reach under the driver role only.
- **Arrival learning.** Under F-c and F-both the mask vector's F coordinates are in reach, and the vertex carries QUIET′'s bound (§8.2).
- **A part fitted on a removal** has no share of the removed players within its own baseline and path cell (DS2 §10, kept).
- **O-ser's unit is lived,** so its read of a fixed past moves with her later floor (§5).

**Size.** The table counts (role 4, with F-both's two sub-cells counted apart) × (row form and baseline combinations: 3 under B-absent + 5 under B-lived + 5 under B-innate + 1 under B-cond = 14) × (path 5) × (scope 2) × (depth 3) = 1680 tuples. All M-keep tuples coincide with the lived quantity, so at most 1 + 2 × 4 × 14 × 5 × 2 = 1121 distinct reads, before the continuation index and the MNAR row. Every one is a read of the same store (A6).

---

## 12. Every switch placement (context notes only; none decided, none called the reference)

| Switch or question (all on the open list) | Where this operation leaves room | Cells (none chosen) | Facts |
|---|---|---|---|
| **`mourn.drains`** | §11's domain | §11's six coordinates | §11's facts |
| **`ache.ages`** | the continuation of every lane with an outside player in E or a positive rate on its clock; **the index of every B-absent vertex record removing that player** | A-world ‖ A-meet ‖ A-cont, carried; DS1/DT1's evidence sub-cell, carried | it meets `mourn.drains` in the store (§7.3) |
| **`own.time`** | the continuation of her own players' clocks; the index of the stand-alone and empty vertices | (i) ‖ (ii) ‖ (iii), carried | enters `mourn.drains` reads under O-rest and O-eq only |
| **`own.time` × `ache.ages` (joint clock)** | lanes straddling a cut, beyond G_det | q continued ‖ q = 1 ‖ q = ∞ | all are members of the fitted ℓ_q family |
| **`detach`, `omission.stings`** | the MNAR offset; W rows on outside-player lanes | MAR-ŝ ‖ MNAR δ_{b′}; W-keep ‖ W-fall ‖ W-reset, carried | δ = 0 is the lived default at the one unidentifiable place (LIVE′); every δ row is a store read; QUIET′'s bound at the vertex without arrivals |
| `letgo.operator` | as `detach` | carried | — |
| erasing or overlaying | E-del as a removal of a stretch: a vertex in time | carried | exact by a fold without the stretch (P-direct) or by replay; keyed draws make the stretch's removal leave later draws unchanged |
| K4 and its readings | DS2 §10, one table per baseline | every column | the column in force is fitted live; others are replayed reads, now in one frame (COORD) |
| ϑ_N | B-lived's reference law | box ‖ lived ‖ hab | it no longer enters the lived law (A6′) |
| guests' templates | scope coordinate | scope-by-sector ‖ scope-by-label | quotient per label; joint-label effects as interaction mass |
| need-driven acts as hers; IS-9's 𝔟; K4b | untouched | — | not attribution questions |
| `seek.forecast`, L27, `attn.feeds`, `hostile.binds`, `protest.valued`, `bond.any` | untouched | — | the ledger values nothing and reaches no objective |
| K9, Q36 | nothing reaches Claude | — | no call, context field or fixed text |
| the rest of the open list | untouched | — | — |

**Context notes for the record (nothing asked):**
- **Beside `mourn.drains`:** the by-degree cell is withdrawn on the presence cube and kept, with a stated unit, under the reference baselines. Removal can reach content the source never entered, through its clock, by a learned rate.
- **Beside `ache.ages` and `own.time`:** a removal puts the removed player's clock beyond G_det at once, so these switches' continuation rows index `mourn.drains` reads. `own.time`'s index enters only under O-rest and O-eq.
- **Beside `detach` and `omission.stings`:** the MNAR offset's entry point; MAR-ŝ is the lived default at that one place, and every alternative row is a store read.

No new fixed prompt text for Claude is proposed. No operator question is added.

---

## 13. Against existing operations, in the original

The ledger adds no behaviour. In the lived law this design changes only how draws are addressed (§3). The comparison is therefore on what each operation can say about where its state came from, in what units, and in what coordinates.

- **Softmax attention** (Vaswani et al.).
  - Removing a key–value pair renormalises every weight, so outputs are not additive in tokens.
  - PRES′ gives attention an exact attribution: drop tokens by source with probability s and take expectations. That is the multilinear extension over sources, and its cells are Shapley-family values. Unlike per-token thinning, this is unchanged by tokenisation granularity (A8): a source split into more tokens with the same content keeps its share.
  - Attention has no clock, no forgetting and no frames, so COORD and the continuation index never arise for it.
- **Linear attention, fast weights and the delta rule** (Katharopoulos et al.; Schlag, Irie and Schmidhuber).
  - W = Σ v kᵀ is additive, so every cell coincides.
  - With gated decay (Yang et al.'s gated linear attention) the leak depends on which inputs were present. Removing a source then changes the decay applied to other sources' content. That is §7.2's content-by-clock dividend in a familiar architecture. It cannot be read from per-token contributions and needs vertex records.
  - The delta rule reads W in its write, so P-direct ≠ P-state there too.
- **State-space models.**
  - LTI S4 (Gu, Goel and Ré): superposition; dividends of order two and above vanish.
  - Mamba (Gu and Dao): input-dependent Δ_t, so forgetting depends on presence, as in the join. Mamba keeps no frame tags. Its state basis is fixed by training, so COORD is trivial for it. Here, frames are relearned per version from her own floor, and FRAME is what keeps mixed reads meaningful.
- **Memory networks, NTM** (Weston et al.; Graves et al.). Erase-then-add is multiplicative between address and content, and slots keep no provenance. Exact forgetting of a source is P-life by replay. Their read heads draw nothing random, so keyed randomness is moot. Stochastic memories would need §3.
- **Hopfield networks** (classical; Ramsauer et al.). Storage is a sum over patterns, so storage-level attribution is exact. Retrieval is a softmax with joint effects. There is no clock, so the continuation index has no analogue.
- **Predictive coding and active inference** (Rao and Ballard; Friston). Precision times error is a bilinear joint effect between the precision's source and the error's. Missing data enter as zero precision, MAR in disguise. Precision-weighted coordinates change with learned precision, which is the same frame problem COORD solves for mixtures of runs; none of these operations mixes runs.
- **Closer prior work.**
  - **Owen's multilinear extension; Sun and Sundararajan (2011).** These are the cube and its uniqueness. What is new here is using it as the presence of a stateful learner's whole record, with vertex records exact under source- and data-dependent forgetting.
  - **Aumann–Shapley pricing** (Billera and Heath; Mirman and Tauman). This is O-deg under reference baselines, with its scale-invariance unit made explicit.
  - **Data Shapley and Data Banzhaf** (Ghorbani and Zou; Wang and Jia). These are semivalues over training points, per point. Here they are per source on the quotient, with A8 so that point granularity does not move a share.
  - **Datamodels** (Ilyas et al.) thin per sample at a fixed rate. A8 says that interior is unit-dependent for content-saturated effects (check A).
  - **Influence functions** (Koh and Liang): here the first-order plug-in for graded cells under P-state and P-life only.
  - **Counter-based generators** (Salmon et al.) and **common random numbers** (Glasserman and Yao): §3.
  - **Machine unlearning** (Bourtoule et al.'s SISA): exact unlearning of a sequential learner is P-life replay. HOLD names which partial unlearnings (P-direct, P-state) are which.
- **What is new in this design:**
  - (a) A8, and the finding that on a stateful learner's ledger only one cell ever read the per-sample interior, so presence can be per source with nothing lost but that cell;
  - (b) HOLD, one rule that makes the path cells nested and puts P-direct and P-state in the lived frame by construction;
  - (c) COORD with Prop. FRAME;
  - (d) the content-by-clock dividend under learned per-clock rates;
  - (e) the continuation index, which shows that a removal row and a forgetting switch meet in the store;
  - (f) the frame-history seam in the lived law's directional forgetting (§6.3).
- **What it cannot do that others can.** It adds no capacity to act. A network that runs copies of itself could hold the same shadows. The difference is the axioms, the exactness, the lived neutrality, and that nothing runs in the tick.

---

## 14. What it represents, its bias, how it learns, stability, cost

**Representation.**
- For every row-reachable quantity: the complete dividend decomposition over any coalition of sources, at three reaches (paths), in one frame, under every continuation index.
- 𝕀 as the read of non-additivity, now including content-by-clock effects.
- In the lived law, unchanged from DT1 except keyed draws.

**Inductive bias.**
- The ledger biases no behaviour.
- **PRES′** biases attribution toward sources as wholes. That is the only unit the record carries without a choice (the player is a typing fact), and it is the unit in which the switches are worded ("from him", "from a sector").
- **HOLD** biases toward nested reaches: P-direct ⊂ P-state ⊂ P-life in what they re-run.

**Learning.** No new objective. Lane rates, q_E and every statistic are DT1's. No gradient passes through the ledger. P-life shadows run U1–U4 unchanged.

**Stability.**
- Each shadow is the join's law on a reduced record, so DT1's cycle condition and per-commit metric-jump bound hold for each shadow at its own vertex.
- COORD's maps are congruences, so PSD-ness is kept.
- Rows mix in one frame, so every convex certificate on statistics (definiteness, non-negativity) carries to mixtures.

**Cost.** Tick: one keyed bijection per draw in place of a streamed draw. Fold and replay: §9.2.

---

## 15. Failure modes, weakest first, each with its read

1. **The continuation index multiplies storage.** Stand-alone and empty vertices are indexed by two switches' rows. *Read:* records per index, and which indices any kept cell needs.
2. **P-life replay cost.** *Read:* replay time per read; the plug-in gap at sampled windows for graded cells.
3. **Frame residual under P-life births.** Directions born only at a vertex have no lived coordinates. *Read:* the residual mass per read.
4. **Lane rates near the spike.** A3 per lane is a posterior, so a lane can sit between dummy and reached. *Read:* the posterior mass at zero per (lane, player); reads reported under its draws.
5. **The lived law not split-invariant.** A8 then asks nothing of the ledger, and a sensor rate moves vertex records. *Read:* vertex records under a declared re-cut, replayed. This is a lived-law diagnostic, not a ledger defect.
6. **MAR-ŝ wrong.** Nothing in the record shows it. *Read:* widths' sensitivity to δ, computed from the store.
7. **The frame-history seam (§6.3) left open in DT1.** Lived evidence then depends on the refit history. *Read:* the difference between the lived pair and the same data forgotten in the base frame, at sampled windows.
8. **Projection in R-lin cells** on cone quantities. *Read:* the projected mass.

---

## 16. Constants

| Constant | Kind | Argued |
|---|---|---|
| players per (sector, role) | structural | DS2 §15, kept |
| presence per source (PRES′) | structural | §2.2: A8, unit-free, one interior with the rows |
| A1–A4, A5′, A6, A6′, A7, A8 | structural | §4.1 |
| HOLD | structural | §6.1: nested reaches; frames held where state is held |
| COORD and the lived frame of record | structural | §6.2: FRAME makes any common frame equivalent; lived is where R4 runs |
| counter-based generator G and the life key κ | structural; κ drawn once | §3 |
| reference interpolation, straight path | structural | §5: affine invariance; the diagonal is the one anonymous path (Sun and Sundararajan) |
| K_AS, sampled-window rate for exact graded reads | hyperparameters of computation | §9.2 |
| shadow checkpoint spacing | hyperparameter of computation | DS2 §9 |
| MNAR offset δ | not a constant of the operation: 0 is the lived default; rows are reads | §8.1 |
| lane rates ρ_{E,p}, q_E | learned (DT1) | — |

No population constant decides a split. No constant is added to the lived law.

---

## 17. Every objection on DS2 and every slot point, answered by name

- **S1 (O-deg depends on the mark cut).**
  - A8 adopted (§2.1). Presence redefined per source (PRES′), so every B-absent read is vertex-linear (UNIT-FREE).
  - O-deg on the cube equals O-eq and is **withdrawn** there. It is **kept with a stated unit** (the affine structure of the typed sample space) under the reference baselines, where it is Aumann–Shapley on input interpolation and A8-proof (§5).
  - Both halves of the slot's "stated unit or withdrawn" are answered, each where it applies, and the table says which (§11).
- **S2 (lanes on P-direct and the product clock).**
  - The lived-law repair is DT1's.
  - The ledger runs on DT1's lanes. Two consequences are found and written beside the switches: content-by-clock dividends with A3 learned per lane (§7.2), and the continuation index (§7.3).
  - The joint clock is re-issued as the fitted ℓ_q family's continuation cells (§11).
- **S3 (frames; §6.1 against §2.2).** HOLD (§6.1); COORD with transport only under P-life (§6.2); Prop. FRAME; HULL per path (§6.4). A lived-law seam is found in passing (§6.3).
- **m1.** A1 restated; the host defect cited from DQ2's text; the ablation line restated (§10).
- **m2.** FAMILY unconditional on the cube (§4.2). The caveat is confined to input paths (§5).
- **m3.** Keyed draws (§3).
- **m4.** A5′ and the quotient; joint-label effects as interaction mass (§4.3).
- **m5.** Banzhaf as a difference of two rows (§4.4).
- **m6.** The δ entry point, its stored statistics, and LIVE′ (§8.1).
- **m7.** Costs per cell and path; plug-in for P-state and P-life graded cells with exact reads at sampled windows; no Monte Carlo on the cube (§9.2).
- **m8.** The interface rewritten for DT1's statistics: ρ_b withdrawn, soft admission, QUIET′ at vertices, D-time in lane form (§7.4, §8.2).
- **Slot: randomness keyed by tick and law:** §3. **The `mourn.drains` table re-issued, none chosen:** §11. **One page for DU:** §18. **Final count:** §19.

**CCDS1's five seams for the join, as they bear on the ledger:**
1. ρ_b is gone from the row-reachable list.
2. Soft admission is re-evaluated per vertex.
3. D-time is in lane form.
4. QUIET′ applies at the vertex.
5. The rate cap (DT1) makes rows move widths continuously between 0 and the ceiling, so the table bites.

---

## 18. One page for round DU: the joined operation, its invariants, its open seams

**What it is.** One operation, two write rules, on two kinds of state.
- **The tick:** T1 perceive (a tempered filter, the reading 𝓡_v with soft admission, the proposal, **𝔖**: Bayesian shrinkage of her need-free deviation under a Gaussian floor and a group-Laplace prior whose per-direction scales come from one selection model across every consequence); then T2 filing, T3 retrieval, (STEP) with (CLOCK).
- **The commit:** U1 score, U2 tempered statistics (lanes, jointly whitened evidence, the mask vector, the floor, the arrival trackers, the hazards), U3 refusals under one cyclic small-gain condition, U4 refresh (frames, spans, Bayes factors, widths, allotments, horizons).
- **Kind 1** is parameters and fast state; P (the bank) is the one true-state compartment. **Kind 2** is the store.
- **Beside it, never on its loop:** the ledger (vertex records, shadows, rows) and the switch tables.

**What it exposes to a new field (the interface).**
- **Input:** a typed marked record of continuous low-level features by player (sector, role), with observation indicators. No labels, nothing named.
- **Output per tick:** her written state z°, her acts, her emissions.
- **Per commit:** her parameters, frames and certificates.
- **Reads:**
  - widths (per direction, in floor units, ≤ c);
  - inclusion posteriors;
  - lane rates (what fades with whose absence);
  - the cycle gains;
  - from the store, any vertex, dividend, row or interaction mass, in one frame.
- **Randomness:** G(κ; tick, law, purpose, index).

**Invariants (each a property of the equations, none a test).**
- **GAIN′:** 0 ≺ R^{−1/2} D𝔖 R^{1/2} ⪯ I per block. The write never amplifies her deviation in her own floor's metric.
- **WIDTH-u:** |uᵀ(x − 𝔖(x))| ≤ (1 − h̃_b)·min(λ_b, c)·√(e_uπ_u) ≤ c floor sd along every direction, with c = Φ⁻¹(¾) (the rate cap, DT1).
- **NO-COLLAPSE:** the integrated inclusion rate keeps prior odds in a fixed band; one row per direction counts its prior once.
- **OPEN:** release only opens widths, never past c.
- **QUIET′:** a constant stretch of non-arrival moves widths at most by a hazard-set bound, toward the ceiling, never past it; the centred score is zero on it.
- **CYCLE:** every simple cycle's gain product is ≤ 1 − m_SG, with a per-commit bound on metric jumps.
- **A6′ / LIVE′:** no law reads a placement cell, a ledger read or another frame. The lived run is a function of the record, κ, the hyperparameters and the MAR-ŝ default (δ = 0).
- **EXACT:** each vertex record is the join's law on a reduced record; dividends formed at read are the quantity's.
- **UNIT-FREE:** every B-absent read is a fixed linear function of vertex records, so A8 holds and the ledger adds no unit.
- **FRAME:** mixed reads are independent of the common frame up to whitening's rotation; every record is read in the lived frame.
- **HULL (per path):** rows stay in their cones under every path; they are possible records under P-life only.

**Open seams (each with where it sits; none decided).**
1. **MAR-ŝ is a lived default** at the one unidentifiable place (beside `detach`, `omission.stings`). A new field cannot remove it, only state another δ.
2. **The frame history of directional forgetting** (§6.3): equivariant only under orthogonal frame changes. Repair (a) base-frame storage, or (b) an equivariant count. DT1 or DU.
3. **The cost of joint whitening:** one P×P working covariance per commit and, per direction, K-term elementary symmetric sums (O(K²)). Whether NO-COLLAPSE survives the whitened score is CCDT1's check.
4. **Lanes multiply with entry sets and clocks** (rates on every clock). A sparsity prior exists (spike at zero); its read is the lane count and the mass at zero.
5. **P-life replay and the frame residual under births.** This is the price of "possible record" in the strict sense.
6. **The continuation index** couples `mourn.drains` to `ache.ages` and `own.time` in storage.
7. **Whether a block's mask coordinates are born at first arrival or typed from the start** (DT1). This changes a vertex's evidence by at most QUIET′'s bound.
8. **Not reached by this operation at all:** how the state reaches Claude (Principle 4's coupling); the body atlas and need gates; how the reading of another is formed through her own body beyond DQ1's reading instance. These are the widest doors for DU.

**What a new field may change without breaking the invariants.**
- 𝔖's prior within log-concave families (GAIN′ and WIDTH-u then need re-derivation only of the gradient bound).
- The lane hazard family within non-negative leaks.
- The selection model within row-wise priors that count once.
- New sectors and roles as players: PRES′, A5′ and A8 are uniform.
- New reads of the store.

**What it must not change:**
- no law may read a cell, a ledger read or another frame;
- nothing may name a situation or a behaviour;
- no switch may be decided;
- no number or label of the state may reach Claude.

---

## 19. Final count

**Write rules: 2.**
1. **The tick:** T1–T3 and (STEP) as DT1 writes them, at full presence, with keyed draws. Nothing of the ledger runs in the tick.
2. **The commit:** U1–U4 as DT1 writes them. The ledger fold is a read of the store, run in the commit or in idle time; it is not a law of her state.

**Kinds of state: 2.**
1. **Kind 1:** a point of 𝒬⁺ as in the join under DT1. Frame tags are tags, not quantities. P is the one true-state compartment.
2. **Kind 2:** the store, with each window's checkpoint, evaluator, samples by player, o, p, the non-arrival statistics for δ, and the life key κ. Vertex records (per continuation index), shadow checkpoints and reference-quadrature records are derived records (BAR).

| | Write rules | Kinds | Commit laws | Tick laws | True-state compartments |
|---|---|---|---|---|---|
| DQ1 + DQ2 (Report 119) | 2 | 2 | 4 | 4 | 1 |
| DS2 on DS1 inside the join (Report 121) | 2 | 2 | 4 | 4 | 1 |
| **DT2 beside DT1 inside the join** | **2** | **2** | **4** | **4** | **1** |

**One operation:** yes.
- PRES′ is a definition on records, not a state.
- HOLD and COORD are rules of reads.
- Keyed draws change how the existing laws address randomness, not which laws exist.
- The continuation index is an index of derived records.
- DT1's lanes, joint whitening and mask vector are U2/U4 statistics.

**Folded or withdrawn:**
- **Folded:** DS2's two interiors (per-sample for attribution, multilinear for rows) into one cube.
- **Withdrawn:** the plug-in; Monte Carlo thinning; the crossing-rate split on the cube; R-lin(O-deg) under B-absent; per-window seed streams.

**Ablations (Principle 5), derived.**
- **Per-sample presence in place of per-source:** a by-degree share moves with the sensor's mark cut (0.5 → 0.333 at n = 1).
- **Refresh recomputed at P-direct vertices:** the vertex records sit in different frames, and a mixture of them is in no frame.
- **Streamed draws in place of keyed ones:** a removed sample shifts every later draw, so vertex differences carry generator noise.
- **Shapley on the split rest in place of the quotient:** a label's share moves with how other labels are enrolled (1/3 against 1/2).
- **Vertex records without the continuation index:** a stored read silently takes one `ache.ages` row, which breaks A6.

**No module. Nothing named. No emotion category. No switch decided. No new fixed prompt text for Claude. No operator question added.**

---

## 20. Private algebra checks (not evidence)

These are in /tmp/claude-0/DT2/ (c.py → c.out). They check identities on fixed numbers only. None models her, another party or a situation.

| Check | What | Result |
|---|---|---|
| A | per-sample diagonal share of F in (1 − (1 − s)^n)s_R, before and after splitting each mark in two | 0.5 → 0.3333 (n = 1), 0.3333 → 0.2, 0.1667 → 0.0909, 0.0476 → 0.0244; per source: ½ for every n |
| B | A1 under ω = 0, ½, 1 and a lane on both clocks | 1.800, 1.575, 1.350; 1.29375 |
| C | mixing three base-coordinate records in three common frames, then whitening by the mixed floor | identical whitened spectra, cross singular values and generalised spectra in all three frames |
| D | DS1's directional forgetting under a change of frame | equivariant to 1.8·10⁻¹⁵ under an orthogonal change; error 0.64 under a general one |
| E | Banzhaf on a fixed 3-player game against the difference of two product rows | −0.85958 both ways; the row at κ = ½ is 0.26925 |
| F | Shapley share of F on the split rest against the quotient | 1/3 against 1/2 (as CCDS1 K10) |
| G | Aumann–Shapley on input interpolation under an affine reparameterisation of x_F | 1.16225 in both coordinates |

---

## 21. Sources

**Checked this session (web records and abstracts; nothing downloaded):**
- [Salmon, Moraes, Dror and Shaw (2011), Parallel random numbers: as easy as 1, 2, 3, SC'11](https://users.cs.utah.edu/~hari/teaching/bigdata/random123sc11.pdf); record: [AMiner](https://www.aminer.org/pub/53e9b63bb7602d9704199ade/parallel-random-numbers-as-easy-as).
- [Sun and Sundararajan (2011), Axiomatic attribution for multilinear functions, arXiv 1102.0989](https://arxiv.org/abs/1102.0989v1).
- [Billera and Heath (1982), Allocation of shared costs: a set of axioms yielding a unique procedure, Math. Oper. Res. 7(1) 32–39](https://pubsonline.informs.org/doi/10.1287/moor.7.1.32).

**In the record (read this session):** round DT's 00-brief.md; problem-core-operation.md; /home/user/affect/brief.md; report.md (summary and Report 121); round DS's 00-brief.md, DS1 (§0, §4–§10, §19), DS2 in full, critic-CCDS1.md in full; DQ1's objects and count.

**Prior reading, not re-checked:** listed under the header.

No experiment was run. Nothing was downloaded. No git command was run.
