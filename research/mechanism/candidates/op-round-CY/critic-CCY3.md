# Critic CCY3 on round CY: the goal, the Principles, hand-coding, breadth, seams, and IS-9 per tick, per need and per path (CY1–CY6)

Critic CCY3, round CY (a deepening round; full pace), 2026-12-14. Angle (00-brief.md, Critique): hand-coding (anything that names a situation, behaviour, emotion category or mental-state category counts), breadth of what could emerge, fit to brief.md's Principles (emotion from a rich learned state, reading the other through her own body, learning by living, Claude's reinterpreting role), seams, and the IS-9 satiation constraint per tick, per need and per path. I was asked to look hardest at six places:
- CY1's and CY2's "need may present evidence but never weights it or decides what lasts", and what that costs in what she can learn;
- CY3's ledger, "flat while satiated and never read";
- CY4's need noninterference across commits;
- CY5's act, which reads only twin-copy latches;
- CY6's physics-only self features and per-sensor masks.

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| CY1 the join with need as a recorded response | 2 | 4 | no |
| CY2 the gate is a response keyed to its readers | 0 | 4 | no |
| CY3 one log-ratio, three ledgers | 1 | 2 | no |
| CY4 the lifted polytope and the switched label | 1 | 2 | no |
| CY5 first-passage arcs and their cold limit | 1 | 2 | no |
| CY6 one family of bounded-branch memories | 1 | 2 | no |

**Read.**
- Round CY's 00-brief.md (binding) and problem-core-operation.md.
- brief.md: Goal, Long-term goal (S4–S6), Principles 1–10.
- problem-internal-state-v2.md: the constraints carried from IS-9.
- constraints.md: K13 and the IS-9 rows.
- report.md: the summary after round CX, Report 100, the open-questions list with its context notes (IS-9's "world", `own.time`, K9/Q36, the prior pull, ϑ_N, `mourn.drains`).
- Round CX: critic-CCX3.md in full (my predecessor: its IS-9 reading, its serious objections and its CY slots). CX6's clause RT and count as cited by the six designs.
- All six round-CY designs in full.

**No validation was run.** Four short equation checks (Z1–Z4, §11) are in /tmp/claude-0/ccy3/checks.py, with output in checks.out. Each evaluates a formula on fixed or random numbers. None models her, a partner or a scenario. No web search was run; sources are the designs' own and prior reading.

**Reading of IS-9 used throughout** (CCU3 §0 to CCX3 §0, kept). The binding text says every effect of a need is exactly zero when that need's present deficit is zero. Its operational reading: per tick, per need and per path, the act at t depends on a past need only through three routes:
- class-1 information (beliefs the act reads only through gated forecasts);
- consequences in the world;
- class-2 blocks, whose estimand is defined, and whose sites are weighted, as in a never-needy life with the same world.

I use CY2's two senses of "per path": *record-relative* (the map from a block's record to its state reads no need) and *counterfactual* (holding the world record and her uniforms fixed, rewriting a need's whole past leaves the block unchanged). IS-9's third route needs the counterfactual sense.

---

## 1. Summary

**The round's main finding, from this angle.** Four designs (CY1, CY3, CY6, and CY5's age test) keep what lasts need-free by *excluding* gated sites from every block read at zero deficit. CY2 proves (Prop. DISSOLVE) that exclusion is one of two constants that do this: a site rule is counterfactually need-free outside a block's label iff it is constant in the need, and the constant may be 0 (exclude) or 1 (hold the gate open). Both are need-free per path, but 1 takes every site and 0 takes none of the gated ones. The line has used 0 since round CW. The price of 0 falls on learning by living:
- CY6 prices it at a 1/(1 − g) slowdown of every structural revision, where g is the gated share (C5);
- CY1 and CY3 leave a corner of blocks that never revise;
- CY1 also discards the fraction 1 − G of gated evidence from class-2 content, and that thinning is at the *actual* gate, so the content is not need-free in the counterfactual sense (Z1).

Holding the gate at 1 removes all three, needs no new rule, and makes the two moment sets of CY1 and CY6 one. It is the round's most consequential repair. It does not touch any operator switch.

| Design | Join count with it in place (§9) | Serious objection(s), one line each |
|---|---|---|
| **CY1** | 2 / 2; 8 folded, 14 apart (15–19 by other conventions) | **(S1)** (RESP) thins gated sites at the *actual* gate for class-2 readers with R(b) = ∅, so their read content is a function of past need intensity on the same world and uniforms (Z1: kept-record means 0.529 and 0.581 under two need histories). That is a fourth route, outside IS-9's three, which CY1 admits as "class 2 by sampling". **(S2)** Lasting structure is typed as a design estimand at the c = 0 constant. Gated evidence never recruits, retains or ages a branch, and an all-gated block read at zero deficit stiffens forever. This costs learning by living, and IS-9 does not require it (CY2's DISSOLVE) |
| **CY2** | 2 / 2; 8 / 14 (15–18) | none |
| **CY3** | 2 / 2; 8 / 14 (+1 if RT(f) apart) | **(S1)** RT(f) gives every block read at zero deficit only ungated sites: the c = 0 vertex. "Lessons learned under need k never teach a reader evaluated while k is closed" (its §10). Every regularity met through a gated site stays out of general knowledge, and all-gated blocks receive no content at all |
| **CY4** | 2 / 2; 8 / 14 (15 with the certificate apart) | **(S1)** Prop. NI certifies noninterference on the union of the graphs of every epoch, but the commit's *choice* of the next epoch is not a node. A commit priced on evidence that a need shaped decides which blocks, arcs and capacities exist, and the act reads that structure at satiation. IS-9 "across commits" therefore holds only for content, not for structure (Z3: the same data and uniforms give M = 2 under one need history and M = 1 under another) |
| **CY5** | 2 / 2; 8 / 14 (16 with every typing sentence apart) | **(S1)** The act's timing arguments are copy ♮'s frontier and survival bank only, so she can never anticipate a party's reply to what she *actually* emitted when it differs from her twin. That is most of the time when a need is strong (Z4: survival of the party's release over 2 s, 0.873 in copy ♮ against 0.181 on her actual places). The Long-term goal's two-way timing loses its most contingent part |
| **CY6** | 2 / 2; 8 / 14 | **(S1)** The selection tier is stepped on reader-typed sites only, the c = 0 vertex. Prop. PR names the price itself: structural revision 1/(1 − g) slower, at the scale where "much contact happens while a need is open". Recall weights v_k are booked in that information too, and the positivity corner stays |

**Hand-coding.** I found none in any mechanism. I searched all six designs for situation, behaviour, emotion and mental-state words: smile, laugh, warmth, trust, attach, comfort, protest, repair, leave, return, absence, grief, reward, danger, late, overdue, gone, withdraw, inhibit, turn, mimic, follow, hunger, affiliative, lonely. Every hit is one of these:
- a switch name (`protest.valued`, `mourn.drains`, `ache.ages`);
- a mathematical use: returns to a retained slot, "an absent party's pools" in a switch table, "absence of a union path", "withdrawal of a pending release";
- "repaired" for an objection;
- ordinary prose.

Three near cases are recorded, none as an objection:
- **CY1 §1.7.** "His smile while she speaks satisfies" sits in a disposition cell. It names a category of his expression as a satisfier. It is not in a part, but it should read "his observed signal on clear pixels", as CY6 §7 writes it.
- **CY5's restart mode** with "inhibiting antecedent". This is a generic non-monotone timing relation, not a situation, but it is one entry of a designer's menu of node modes (CY5 m1).
- **CY1's L_φ < ℓ_beh**, "the shortest behavioural latency". This defines a physical bound by reference to behaviour (CY1 m4).

---

## 2. CY1: the join with need as a recorded response

### 2.1 Strongest form

CY1 writes round CX's parts into the join once, under one sentence: *need may present evidence by a recorded response; it may not weight evidence, set what a learner counts as data, set the prior over change, or decide what lasts.*
- A gated site is drawn on the tape: R_s = 1[U_s < G_s(μ)]. Class-2 readers take it at weight 1, and class-1 beliefs keep the precision G_s(μ). One uniform serves both tiers (D2).
- Design statistics count only sites whose gate support lies inside the block's reader set R(b) (RT-c). Where no such site exists they are typed missing, never extrapolated. A commit that changes readers re-books or splits (RT-g).
- One memory family with two moment sets and two abundances per branch, novelty recruitment and one share law.
- Timing as copy-♮ features, a per-mode LP certificate with gate-derivative directions and a reachability statement (NO-EDGE), and the ledger as reads.

All 34 serious objections against CX1–CX6 are answered without a new rule, kind, call or text. The count holds at 2/2 and 8/14. This is the most complete host the line has had. Several repairs answer my predecessor exactly:
- causal per-sample access (CCX1 S1);
- per-sensor masks, so his face while she speaks writes lasting state (CCX3 S1 on CX5);
- physics-only self features (CCX3 S2);
- timing typed into features, so no read crosses Clause NT (CCX3 S1 on CX4).

### 2.2 Serious objections

**(S1) Thinning at the actual gate leaves a fourth route into blocks the act reads at zero deficit.** For a class-2 reader with R(b) = ∅ (every block the chain draw reads), (RESP) keeps a gated site iff U_s < G_s(μ_t), with μ_t the *actual* gate. Hold the world record and the uniforms fixed and change a need's past: the kept set changes, and so does the posterior. Z1: 20 gated sites, the same data, the same U:
- gate 0.8 keeps 17 sites (mean 0.529);
- gate 0.2 keeps 3 (mean 0.581).

CY1 sees this and admits it. RT-e redefines class 2 as "every site it takes is taken at weight 1 by a response whose law is her program", and Prop. G⁵ lists "by sampling in their read moments and read abundance" as a route. But a never-needy life has G_s(0) = 0 and takes none of these sites. So the sites are not weighted as in a never-needy life, and no world consequence is involved: the selection is internal. Under the three-route reading this is a breach per need and per path, not "sampling".
- CY2's check K6 is the same failure, named.
- CY4's Prop. NI (b) would mark these blocks per-path j-tainted, and its reader rule (j ∈ R(b)) fails for them.
- *Repair (keeps the core):* key the response to readers, as CY2's (RK) does. r^b_s = 1[U_s ≤ G_s(μ^{⟨R(b)⟩})], with every gate outside R(b) held at 1. For R(b) = ∅ that takes every stored gated site at weight 1, with no draw. Class-1 beliefs keep G_s(μ). Inside a label, (RESP) is unchanged.
- CY1's one sentence survives, sharpened: need may select evidence only for memories that it alone opens. The read moments then equal the design moments wherever R(b) = ∅, so the second moment set disappears there (§8.1).

**(S2) Lasting structure typed at the c = 0 constant costs learning by living, and IS-9 does not require it.** RT-c types age, injected mass, hazard data, lasting abundance, the retention label and the R-centre as design statistics, counted only on sites with supp G_s ⊆ R(b). For R(b) = ∅ these are the ungated sites alone. Three costs follow, all stated by CY1 itself:
- §2.3's residual: a block read at zero deficit whose sites are all gated gains content and never ages, so "its content stiffens without a jump". Only `own.time`'s Δ, prediction-only exposure or a commit split can revise it.
- (NOV) recruits on R-sites only, so a regularity met only through gated sites never becomes a branch. It is absorbed into the read moments of an existing branch whose identity was fixed on other evidence. That is the CY1 seam in §2.4 below.
- Failure mode 2: information discarded by thinning wherever gates are fractional most of the time. Deficits are exactly zero only at satiation, so the fraction is large.

The Principles ask for the opposite bias. Principle 6 says the satisfiers of every need "are learned from by living", and the Long-term goal asks that she acquire her emotions "by living with people". Most of one person's contact happens while some need is open (CY6's Prop. PR says the same). CY1's sentence "what lasts is shaped only by what she would have seen anyway" reads "anyway" as "through ungated sites". CY2's DISSOLVE shows that a second reading is just as need-free per path: through every stored site, with the gate held at 1.
- *Repair:* the same (RK). Design statistics take every untainted site at weight 1 outside the label. The corner of §2.3 then disappears: CY2's POS♭(b) gives the case "read at zero deficit, every site gated" a full record. With it go the "typed missing" cell, the stiffening failure mode and the discarded fraction.
- `own.time`'s place narrows to blocks whose *world* presents no site (§10).

### 2.3 Minor objections

- **(m1) The commit's priced evidence is untyped.** M_b, the naive rule, carry or collapse, arcs, node types and slopes are "proposed by the commit by priced evidence" (§8). These are lasting structure, yet nothing says the price reads only R-typed sites. That is an exception to "need never decides what lasts" (Z3). *Repair:* the commit's score for a structural edit of b reads only evidence admissible to b's reader set, typed exactly as b's design statistics are (§8.2).
- **(m2) refl(y^•) names only mirror-like reflection paths of her render.** Her screen also lights the room and his face diffusely. The camera's low spatial frequencies then carry a render-locked luminance and chroma component that is not "his" signal, and the mask lets it into intake and lasting world state. *Repair:* declare the render's illumination subspace per frame (its global and low-frequency luminance and chroma, locked to her render's frame luminance) as part of refl(·). That is a projector per sensor, as on audio, and it goes into φ_phys for the self-index. The same holds for CY6 (m1).
- **(m3) (EV)'s witness jump misses a step up during a hold** (CY5's C5: one event for a hold followed by a step). An input that rises during a held level is new and is not heard. *Repair:* CY5's rise start, ε = β(t)(1 − β(t − 1)) with β = 1[v > H(t − 1)]. It is also max-plus and threshold-free.
- **(m4) L_φ is bounded by ℓ_beh, "the shortest behavioural latency"** (C2). This is a constant defined by behaviour, and a fast party could undercut it. *Repair:* define L_φ from the declared acoustic and optical path plus device latency only, as CY6 §3.6 does. The phase-sensitive regressors already separate following from echo (CY6's C4), so no behavioural bound is needed.

### 2.4 Seams

- **Two moment sets per branch diverge without bound.** A branch's identity (design moments, lasting abundance) and its content (read moments) can come to describe different regimes. The act then reads content attached to a slot whose lasting status was earned by other data. Under (RK) the two sets coincide on every R(b) = ∅ block. They remain distinct only inside labels, where nothing is read at the label's zero.
- **Eviction against dormancy.** CY1 evicts at capacity and keeps the sites in the store. CY6 keeps the slot dormant. CY1 names this as CY6's slot, so the join should take CY6's casualty rule.

---

## 3. CY2: the gate is a response keyed to its readers

### 3.1 Strongest form

One site map, (RK): site s enters block b iff its taint lies in b's label, T(s) ⊆ R(b), and U_s ≤ G_s(μ^{⟨R(b)⟩}) with every gate outside the label held at 1. A taken site enters at weight 1. Three propositions carry it:
- **Prop. DISSOLVE.** Outside a label, response, tempering and weighting all reduce to one constant. Positivity and efficiency set that constant to 1. CX1, CX5 and CX6 used 0, the one constant that charges nothing.
- **Prop. RESP.** Inside a label, thinning is the gate's per-path form: a Bayes posterior of the kept record, whose expectation is the tempered site (K1, K2).
- **Prop. ANY.** One record per block makes every functional need-free outside the label, per path in the counterfactual sense. That includes age with resets, takeovers and hazard labels.

Consequences:
- no positivity corner and no lock-in (POS♭);
- no second label, typed reset, need-free centre or retired branch;
- a finite set of response modes for the certificate;
- exact refits at commits from regenerated uniforms (COMMIT).

The count is 2/2 and 8/14, with fields removed. From this angle it is the strongest piece of the round. Of all the designs, it gives her the most to learn from by living, and it is the most exact about IS-9 per path. It also keeps need's motivated encoding exactly where IS-9 allows it: in memories that the need alone opens.

### 3.2 Serious objections

None. I looked hardest at four questions:
- whether holding gates at 1 lets need in through the datum (it does not: T_comp = ∅ in the join, and the taint rule types any future need-conditioned perception);
- through exposure (at 𝔡 = 0 exposure is world, which is the recorded reading and not CY2's choice; §10);
- through the read-time completion (it reads only the record and t);
- through LAZY's deferred steps (they are schedule-free by construction).

Each stays inside IS-9's three routes.

### 3.3 Minor objections

- **(m1) Thinning inside a label discards evidence where IS-9 is silent, and the discard is largest near satiation.** A memory read only under need k takes a k-gated site with probability G_s(μ_k). With the smooth gate, mild need means a small G. So a satisfier memory learns least exactly when the need is mild and the pull fades, which is when Principle 6's "learned from by living" has most of its contact. CY2 chose thinning for its posterior-of-record semantics, not for IS-9. *Repair:* make the response law inside a label h(G_s) with h(0) = 0, h monotone and learned per pool by prequential score. It is still a recorded response, Rubin's first tier still covers it, and at h = id it is CY2's. Tempering stays a row.
- **(m2) Taint starvation blocks concepts learned under need from need-free use.** A label-∅ consumer cannot take a datum computed from a label-{k} memory (failure mode 4), so a detector that a need-only memory matured never becomes a feature of general knowledge. *Repair:* by Prop. NEST the label-∅ record of the same site types is a superset, so the commit may give such a memory a label-∅ sister refitted from the store (COMMIT's exact refit) and route need-free consumers to the sister. That is a split the grammar already admits. Its frequency is a read.
- **(m3) COMMIT is exact only over the store's horizon, and label-∅ blocks owe a scoring pass over gated sites before each read.** Over months of living (S6) a store kept under Principle 7 will not hold every site, so shrinking labels will force splits, and LAZY's read-time completion needs every pending site scored before the read. *Repair:* keep per-label sufficient statistics (observed-data messages) beside the feature streams, so refits past the horizon stay exact for conjugate blocks. Report the pending-site backlog per read as a cost read.
- **(m4) The commit's price for edits other than splits is untyped** (§8.2). CY2 types splits by reader set. Arcs, capacities and slopes priced on evidence outside a block's record are not covered. *Repair:* the same sentence as CY1 m1.

---

## 4. CY3: one log-ratio, three ledgers

### 4.1 Strongest form

One per-path object, the log-likelihood ratio of her life against the never-needy life on the same world, read three ways:
- **The increment** ι_t. Its Möbius dividends λ_L vanish exactly whenever any need in L is closed, and its Shapley shares add up to it (C1). This is IS-9 per tick, per need and per label, with the labels of Claude's wire as the same lattice.
- **The record ledger** L_T. It is exact per path, exact in KL in law with a martingale gap, and bounded in Rényi by the essential supremum or a virtual filter that gates nothing. IS-9 asks only that it stay flat on satiated stretches and never be read, which answers my predecessor's S1 on CX2 exactly.
- **The mark** φ_b = log q^•_b − log q^∅_b. A shared Bayes step is an isometry of it (Hilbert's projective metric), a common kernel cannot raise its divergence, and a Brascamp–Lieb envelope that only gated writes can raise falls as 1/λ_min of shared information. This replaces CX2's false contraction (K3) with the true per-path statement.

Propose–test–release extends the own-voice bound to every voice she could make, with ⊥ read as occlusion. The credit to research/influence-bounds-synthesis.md is exact. Of the six designs, this one is the clearest about what IS-9 asks of each object.

### 4.2 Serious objection

**(S1) RT(f) keeps branch marks from the act by starving every block read at zero deficit of gated evidence.** "A block's read moments and branch label are its R-copy": for R(b) = ∅, ungated sites only. That is CY2's c = 0 vertex, now applied to content as well as structure. CY3's own §10 states the consequence: lessons learned under need k never teach a reader evaluated while k is closed. §5.4 adds that an all-gated block read at zero deficit "receives no content" and stays a prior. §5.4(d) argues that the exclusion costs variance, never bias, but the variance is unbounded: Z2 gives information fractions 0.67, 0.50, 0.33, 0.10 and 0 at gated shares ⅓, ½, ⅔, 0.9 and 1.

This is a breadth objection. Whatever she meets only through need-gated attention (what satisfies a need, how a party's signals vary when she seeks them) can shape only gated readers. It cannot become part of the learned latent state from which Principle 2 says emotion emerges at rest.
- *Repair:* replace RT(f)'s R-copy for R(b) = ∅ with CY2's (RK) record, with gates held at 1. Type-(iii) marks stay empty, because a site taken at a constant weight moves both copies identically, so PM(a)'s isometry applies. Content becomes the full stored record.
- The mark machinery is untouched. It then matters only for class-1 beliefs and for labelled memories, which is where CY3 says marks may live.

### 4.3 Minor objections

- **(m1) "Never read" is right for IS-9 at zero deficit, but stricter than IS-9 while needs are open, and it leaves the ledger outside Principle 5.** A field no reader evaluates has no ablation prediction about behaviour (CY3's §13 predicts only reads). A per-label dividend sum Λ^L read only through a piece multiplied by Π_{j∈L}μ_j is IS-9-admissible: it is exactly zero whenever any need in L is closed. That is a route by which a learned regulator could come to use "how much of what I do is need-shaped now", which is Principle 4's regulating role in function, without any number reaching Claude. *Repair:* either state the ledger as an instrument of the testbed, not a component, or admit Λ^L to the act or the wire only through labelled pieces, with the Möbius label it already carries. That is a row, not a default.
- **(m2) Propose–test–release routes every novel voice to ⊥.** While she uses a voice outside 𝔈, beliefs about a party's concurrent voice are occluded, so learning about others during her new expressions waits for her solo record to grow. That is the price of validity. *Repair:* apply ⊥ only to her image span on the shared audio sensor, at the rung the test selects (CY6's (CS)), not to the whole window. The camera is untouched in any case.

---

## 5. CY4: the lifted polytope and the switched label

### 5.1 Strongest form

The tick is a state-dependent switched system whose typing switches with regions and commits.
- Each need's gate enters as a polytope of (level, slope) tuples, so the gate's own derivative lies inside the hull (Y3: 0 of 300 outside the lifted hull, 190 of 300 outside the frozen one). Branch weights are lifted the same way.
- The verdict is a hierarchy of per-mode storages on a structural automaton built from declared bounds, never from her history.
- The union's support types drift (switched Jordan chains) and need's mark (switched taint chains, Y6). Commits are hybrid jumps with a jump factor.
- **Prop. NI** states IS-9 as noninterference on the labelled union graph across epochs: an equality per need and per path, with each block's status read mechanically (per path, in law, class 1). It would have caught CQ1's timing breach, which a per-tick check passed.

It separates what IS-9 constrains (values) from what incremental stability needs (slopes), and it never constrains learning. From this angle it is the round's best instrument for auditing every other design.

### 5.2 Serious objection

**(S1) Noninterference "across commits" covers content written by commits, not the structure commits choose.** 𝒢^∪ is the union of every epoch's graph with commit-mode edges from L-tainted store fields into refitted blocks (NI(d)). But *which* epoch follows is decided by the commit's score, which reads evidence. If that evidence carries need j (CY1's read moments, CY5's accountable likelihood, CY6's "priced evidence" for M_b), then the existence of an arc, a block split, a capacity or a slope set is a function of j's past. The act at μ_j = 0 then runs on a mode library that j chose.
- No path in any single epoch's graph shows this, because the dependence is in the choice between graphs. So the NI derivation's step "every time-ordered path projects onto a path in 𝒢^∪" does not cover it. Z3 shows the shape: the same data and uniforms give a BIC choice of M = 2 when the gated sites were kept and M = 1 when they were not.
- This is exactly the slot's "typing itself switches". The claim "IS-9 as an equality across commits" is stated without it.
- *Repair (keeps the core):* add a commit node per epoch boundary. Its in-edges are every quantity its score reads, with their labels, and its out-edges go to every coordinate whose existence, shape or initial value the commit sets. NI then checks it like any node.
- The typing sentence that makes it pass is the reader rule applied to the score: a structural edit of b is priced only on evidence admissible to R(b) (or to the new readers', for an edit that changes them). Under (RK) that is b's own record. The cost is one more node per commit and no rule.

### 5.3 Minor objections

- **(m1) A failed NI has no consequence.** CY4 rightly refuses to make the certificate a target. But NI(d) is a typing obligation (C1), and a commit that violates it leaves a live IS-9 breach that the read merely reports. *Repair:* treat an NI failure on a proposed commit as a typing error the commit's grammar rejects, as the store's schema rejects untyped sites (CX1's R-closed). It is a validity check on structure, never a score, so it biases nothing she learns among admissible structures.
- **(m2) Over a life of many commits, held directions are bounded only by Π_e η_e** (Prop. C(b)). For S6's months of living, with a commit cadence far shorter than a life, the product can grow even when every η_e is slightly above 1. A stable temperament needs it bounded. *Repair:* report Σ_e log η_e as a lifetime read beside κ. State the condition under which a refit from a bounded store is nonexpansive in W (a projection onto a closed convex set of posteriors at fixed data), so that η_e ≤ 1 on held directions by construction.

---

## 6. CY5: first-passage arcs and their cold limit

### 6.1 Strongest form

Timing keeps CX4's max-plus frontier and repairs every serious objection:
- events are rise starts, idempotent at the event level, with a step up after a hold heard again (C5′);
- each arc carries a two-token tropical place, so evidence is capped per target firing (Prop. CAP);
- holding times are inverse-Gaussian first passages: positive, log-concave, additive along pooled paths, heavy-tailed up to a learned cutoff, and the interval-timing law of Simen et al.;
- the node law is a normalised continuous-time noisy-MAX (AND), a competing-risks noisy-MIN (OR) or a restart, so non-monotone timing has an exact likelihood;
- the cold limit is named correctly: a min-plus sum of rate functions for inference, and a large-deviation principle whose zero is the max-plus map for the release.

The act reads only F^♮ and a survival bank Φ^♮ computed in copy ♮, so lateness, hazard, period and phase are never act arguments, yet rhythm can reach behaviour by cyclicity without being named (Prop. PER). A party's arcs start from her own habit's timing run on the lift (Principle 3). From this angle it is the round's widest gain in what could emerge: rhythm, phase, anticipation and withdrawal of a pending release, none named.

### 6.2 Serious objection

**(S1) She cannot anticipate replies to what she actually did.** Copy ♮'s places are filled by "her twin onsets and others' typed parts" (§5.1). When her actual emission differs from the twin's chain draw, which is when a need tilts her act most, the party's arcs from her actual onset hold no token in copy ♮. Φ^♮ then predicts the party's release from the leak alone. Z4 uses an arc with mean 2 s and a leak with mean 20 s, with her actual onset 0.5 s ago:
- copy ♮ gives survival 0.933, 0.873 and 0.766 over 1, 2 and 4 s;
- her actual places give 0.695, 0.181 and 0.004.

So her act at any deficit treats a reply that is almost certainly coming as unlikely, and reacts to it only after it arrives. The Long-term goal asks for two-way exchange "where the timing feels right", and the S5 claim is about contingent following. The most contingent part of timing, what follows from her own act, is the part the act cannot read. IS-9 does not require this while needs are open. At satiation it requires it only for the witness tail.
- *Repair (keeps the core):* compute a second survival bank Φ^• on her actual places. Let it enter the act only as labelled pieces: each place's token carries the strict label L_s of the needs whose tilt produced it (the store already holds L_s; CX6's LW^S). The piece is multiplied by Π_{j∈L_s}μ_j, and its untilted part is Φ^♮.
- This is exactly zero for need j whenever μ_j = 0. So it is IS-9 per need, including the CQ1 pattern of a token written under k and read under an open l: the piece carries k and is zero. After satiation only the witness tail is lost, and tokens with an empty label are copy ♮'s already. There is no new rule. It adds one feature row and one labelled piece per accountable node.

### 6.3 Minor objections

- **(m1) Node modes are a designer's menu.** AND, OR and restart are three function classes chosen in advance, and the commit picks among them. A release law outside min-max with restart is not reachable. *Repair:* one parametric node family containing the three as corners. A smooth max/min (a log-sum-exp aggregator whose learned signed temperature runs from max through min) with restart as a learned inhibitory weight per arc keeps the exact likelihood at the corners and lets the commit's evidence choose a point, not a menu item.
- **(m2) The commit's priced evidence for arcs, modes, slopes and pooling is untyped** (§8.2). The accountable likelihood includes sites whose antecedent tokens come from her need-shaped onsets. Selection on the antecedent makes this ignorable for the arc parameters (Prop. CI′), but not for the *existence* of an arc. *Repair:* price structural timing edits on token-agreeing sites, which (AGE) already computes, or under (RK)'s record once timing sites are typed by it.

---

## 7. CY6: one family of bounded-branch memories

### 7.1 Strongest form

What lasts in each block is a forward filter over a regime index, with a learned prior over change, projected onto a bounded set of slots, with an eight-coordinate family whose settings include CW5, CX6's ℛ♯^R, CX5, Fixed-Share, mixing past posteriors, the Forget-me-not process, run-length filters, IMM and ART.
- **Dormancy without a clock.** A displaced slot keeps both moment pairs and is recalled by exact evidence through the birth kernel, at a barrier that grows with crowding (log|𝓓|) and never with elapsed time (Props LT, RB, NC). Erasure by displacement is gone.
- **Novelty, not weakness.** A newborn must beat the best retained slot after failing to lump (C1).
- **Peers.** The floor and the survival hazard both run on the reader's information clock, both learned.
- **Per sensor and per physical subspace.** His concurrent face writes lasting state. The self-index uses only phase-sensitive fine structure and reflection-path pixels, so a party following her display is never booked as hers (C4: 0.001 against 0.80 on envelopes).
- The germline centre is identified as the prior pull's row (C6) and kept out of the reference.

From this angle it answers both of my predecessor's serious objections on CX5 in full, and its forgetting by interference, not time, is the right bias for a state that must persist across uneven contact (S6).

### 7.2 Serious objection

**(S1) The selection tier sits at the c = 0 vertex, and Prop. PR is the price.** Structure (abundances, births, promotions, dormancy, the hazard's labels and recall weights v_k) is decided on reader-typed sites only: for R(b) = ∅, ungated sites. CY6 prices this honestly:
- structural revision needs 1/(1 − g) as many reactivations (C5: 3× at g = ⅔);
- "where much contact happens while a need is open, this is the main cost of the reference";
- the positivity corner freezes structure while beliefs sharpen (failure mode 2);
- tier divergence makes the read drop hypotheses that need-sampled evidence supported (failure mode 5);
- regimes she lived mostly while needy get small recall weights, because v_k counts only reader-typed information.

Every one of these runs against learning by living, and none is required by IS-9 (CY2's DISSOLVE).
- *Repair:* step the selection tier on (RK)'s record, with gates outside R(b) held at 1. For every R(b) = ∅ block the selection moments then equal the belief moments, so the second moment pair is stored once (as CY6 already does "while no admitted site of b lies outside R"). PR's factor becomes 1, the corner and tier divergence vanish, and v_k counts all she lived.
- Prop. N is unchanged in form: structure is a function of a stream that is need-free per path. Inside labels the selection tier still thins, which keeps motivated encoding where CY6's slogan puts it.

### 7.3 Minor objections

- **(m1) The camera's co-stimulated subspace omits diffuse illumination from her render.** It is CY1 m2, and here it reaches the self-index too. A render-locked luminance component on his face is a physical return, sample-locked to her frames, but it is not in φ or in the masked pixels, so it is learned as world. *Repair:* add the render's illumination subspace per frame to the declared reflection set and to φ_phys (frame-locked global and low-frequency luminance and chroma). Prop. SI's argument then applies to it as to the room's acoustic return.
- **(m2) M_b and pool splits are "proposed by the commit by priced evidence"** outside Prop. N's list. *Repair:* the same sentence as CY1 m1 and CY4 S1. The commit prices structural edits of b on b's reader-typed (under the repair, (RK)) record only.

---

## 8. Cross-cutting findings

### 8.1 One constant per need outside the label: the round's main result for learning by living

CY2's DISSOLVE places five earlier positions on one cube: for every need outside a block's label, a constant c ∈ [0, 1] at which gated sites enter.

| Design | Constant outside the label, for content | For what lasts | Counterfactually need-free per path? | What she can learn at rest from need-presented evidence |
|---|---|---|---|---|
| CX6 (host before) | G_s(μ) (tempered) | 0 | no (content) | content only, in law |
| CY1 | actual G_s(μ), thinned | 0 | no for content (Z1); yes for lasting | content, by sampling; nothing lasting |
| CY3 | 0 | 0 | yes | nothing |
| CY6 | host's (belief tier) | 0 | as host; yes for structure | beliefs; structure at 1/(1 − g) speed |
| CY5 (arc age) | token agreement | agreement only | yes | arcs condition, but need-shaped tokens never age them |
| **CY2** | **1** | **1** | **yes** | **everything stored** |

The line's earlier reason for 0 was that a gated site "was shaped by need". In the join a gated site's *datum* is not shaped by need (T_comp = ∅). Only its *weight* was, and a constant weight carries nothing. So the line's sentence "need may present; neither selects" has two readings:
- under c = 0 she learns lasting structure from what she would have seen with every gate shut;
- under c = 1 she learns it from everything she saw.

Both are need-free per path. Only the second is learning by living in the Principles' sense. Adopting c = 1 removes, in one step:
- CY1's design moments and the discarded fraction;
- CY3's starved R-copies;
- CY6's Prop. PR factor and tier divergence;
- the positivity corner of CY1, CY3 and CY6.

What remains for need to do in learning is motivated encoding inside labels (CY2 m1), class-1 precision, and exposure through her acts, which is world at 𝔡 = 0 (§10).

### 8.2 The commit is a reader, and its price must be typed

Every design leaves structural edits (capacities, arcs, node modes, slopes, pool splits) to "priced evidence" (CY1 §8, CY5 §4.6, CY6 §6), and none types that evidence by readers. Structure is the most lasting thing she has. A need that tips which structure exists reaches her at satiation through every block that structure feeds, which is a route outside IS-9's three (Z3). One sentence repairs all four designs: *a structural edit of b is priced only on evidence admissible to R(b), or to the new readers' label for an edit that changes them.* CY4's NI then checks it with a commit node (CY4 S1). CY2's per-block records make the sentence cheap, because the admissible evidence is b's own record.

### 8.3 IS-9 per tick, per need and per path, audited across the round

| Place | CY1 | CY2 | CY3 | CY4 (check) | CY5 | CY6 |
|---|---|---|---|---|---|---|
| per tick (increment) | exact | exact | exact, with dividends per label | equality via NI | exact | exact |
| per need, another open | LW^S labels | labels via R(b) | Möbius labels | union labels, taint chains | Φ^♮ only (needs CY5 S1's labels if Φ^• is admitted) | R(b) |
| class-2 content at R(b) = ∅ | **sampled at actual G: fourth route (S1)** | need-free | need-free (starved) | reports status | arcs: selection on antecedent | host's typing |
| lasting structure | need-free (c = 0) | need-free (c = 1) | need-free (c = 0) | — | age on agreement | need-free (c = 0) |
| structure chosen at commits | **untyped (m1)** | splits typed; other edits untyped (m4) | — | **not a node (S1)** | **untyped (m2)** | **untyped (m2)** |
| ledger | reads | — | flat while satiated; never read | — | — | — |
| corners | W⁵'s four | CX6's four | W‴'s | cuts = reading | host's | host's; N(e) |

### 8.4 The Principles after this round

- **P1, P2 (no classifier; emotion from a rich learned state).** No design adds a label or a named variable. Under c = 0, P2's "rich learned state" is poorer exactly in the part a need ever attended to. Under c = 1 it is not.
- **P3 (the other through her own body).** This round advances it most:
  - CY5's and CY1's party arcs start from her own habit's timing run on the lift;
  - CY1's and CY6's physics-only self-index keeps a party's following of her display as his, so mirroring can emerge and be learned as world. The brief says it may.
  - The remaining gap is the camera's illumination path (CY1 m2, CY6 m1).
- **P4 (Claude reinterprets and regulates).** No design touches the wire: no call, context or fixed text is added. One seam opens under reader typing. A reinterpretation that reaches her memories as a site would carry the wire's labels as taint (CY2 §2.3). Under (RK) it could then reshape only memories that the needs open in its call also open. Under c = 0 it could reshape none read at rest. Whether and how Claude's words may reshape need-free structure is now a typing question the next round can settle (CZ4), without new prompt text.
- **P5 (ablation predictions).** Every design lists ablations derived from its equations. CY3's ledger and CY4's certificate predict only reads, which is correct for instruments (CY3 m1, CY4 m1).
- **P6 (satiable needs; satisfiers learned by living).** c = 0 slows exactly this learning (§8.1). Inside labels, CY2's thinning makes satisfier memories learn least under mild need (CY2 m1).
- **P10 (one core).** All six stay at 2 rules and 2 kinds. Under c = 1 the join loses fields (design moments, selection twins, typed-missing cells) rather than gaining them.

### 8.5 Breadth of what could emerge

New this round, none named:
- rhythm and phase in behaviour (CY5's PER);
- withdrawal of a pending release (restart);
- returns to displaced regimes at bounded evidence (CY6's RB);
- regime libraries that grow with novelty, not with life length (CY6's P);
- multistability through a gate loop, reported but not built (CY4 §8);
- per-label accounting of joint need effects (CY3).

Lost or limited:
- anticipation of replies to her own need-tilted acts (CY5 S1);
- lasting learning from need-presented evidence (§8.1);
- release laws outside the three node modes (CY5 m1).

---

## 9. Joins and special cases; unity count

**Relations.**
- **CY2's (RK) is the reference-design rule of the join.** CY1's (RESP) is (RK) without the reader key, CY3's RT(f) is (RK) at c = 0, and CY6's selection tier is (RK) at c = 0 on structure. Each becomes (RK) by one substitution.
- **CY1 §2.4 is CY6's family with casualty rule "delete (sites kept in the store)"** and a step-based floor in R-age. CY6's dormancy and information-clock floor supersede it.
- **CY1 §2.5 is CY5 with witness-jump events, truncated Gaussian holding times and a per-node release predictive.** CY5's rise starts, inverse-Gaussian arcs and survival bank supersede it, and CY5's normalised (MAX) is CY1's (SYNC¹) at ω ≡ 1.
- **CY1 §2.6 is CY4 with an additive derivative ball instead of the lifted (level, slope) polytope.** CY1's NO-EDGE is CY4's NI without labels, statuses, the union across epochs or commit edges.
- **CY1 §2.7 is CY3's record ledger without the dividends and the mark envelope.** CY3's PM replaces CY1's (MARK) pair (s_b, π_b) with the log-ratio.
- **CY4's NI is the check that decides between CY1 and CY2 by its own rule.** It marks CY1's R(b) = ∅ blocks per-path tainted and CY2's per-path free.

**Count with each design in the join** (CCJ3's convention: write rules, kinds of state; exceptions folded / apart).

| Design | Write rules | Kinds of state | Folded | Apart | Note |
|---|---|---|---|---|---|
| CY1 | 2 | 2 | 8 | 14 (15–19 by other conventions) | the host |
| CY2 | 2 | 2 | 8 | 14 (15–18) | removes w^R, τ^R_∘, θ^ν and the retired branch; with (RK) in CY1, design moments go too |
| CY3 | 2 | 2 | 8 | 14 (+1 if RT(f) apart) | reads only; under (RK), RT(f) folds into it |
| CY4 | 2 | 2 | 8 | 14 (15 with the certificate apart) | reads; S1's commit node is a read node, not a rule |
| CY5 | 2 | 2 | 8 | 14 (16 with every typing sentence apart) | S1's Φ^• is one feature row with labelled pieces, no rule |
| CY6 | 2 | 2 | 8 | 14 | under (RK) the selection twin is stored once on R(b) = ∅ blocks |

The join with all six in place, with (RK) and the typed commit price: **2 write rules, 2 kinds of state, 8 folded, 14 apart** (C1 gains one sentence, the commit-price typing, inside it).

---

## 10. Context notes beside the operator's switches and recorded readings (neutral; none decided; nothing new asked)

- **IS-9's reading of "world"** (a recorded reading, not a switch).
  - Two cells of this one reading are used in the same round. CY2 treats her need-shaped exposure as world at 𝔡 = 0, so its per-path claims hold there. CY5's (AGE) per token, CY1's arc ages by witness agreement and CY6's self-index fitted on agreement windows use the stricter cell, where need-shaped exposure books no age. Each design states its cell, and neither is set here.
  - CY5 S1's repair needs no reading: it uses labelled pieces. Under a reading that counts her own emitted onsets as world, copy ♮'s places could hold them directly. That is one more place where the same reading matters.
- **`own.time`.** Under (RK) the positivity corner, an all-gated block read at zero deficit, disappears (CY2 POS♭). `own.time`'s Δ is then the only reviser only of blocks whose *world* presents no site. Under CY1's, CY3's and CY6's c = 0 typing it is also the only reviser of every all-gated block read at rest. This is a placement fact; neither setting is preferred.
- **K9 / Q36.** No design adds a call, a context or fixed text. CY3's per-label dividends on the wire's selection are reads. A labelled read of Λ^L (CY3 m1) would add no text; whether the wire should carry such a piece is not decided.
- **The prior pull on means.**
  - CY6's C6 places a germline birth centre exactly at the pull's θ⁰ row. CX5 as written occupied that row.
  - With the survival law's s > 0, CY6's Prop. B′ bounds drift for life with the pull off.
  - CY1 keeps the pull as E10 at the family's jump centre.
  - Nothing is chosen.
- **`mourn.drains`.** CY6's reference has no drain without a novelty in that party's repertoire; a drain needs an evidence-ignoring corner. Under CY5's P3, draining a party's arcs would return them to her own habit's timing on the lift, not to zero. CY1 evicts to the store. These are three different meanings a drain could take; placement facts only.
- **ϑ_N.** CY1 places it at the body gaps on 𝒞 and 𝒩. No other design moves it, and (RK) leaves her own row's typing unchanged.
- **`ache.ages`, `attn.feeds`, `depth.zero_sum`.** As the designs state: q on an absent party's pools (CY6); the satisfier row reads his observed signal clear of her physical image, whatever caused it (CY1, CY2, CY6); pooling capacity across parties is the commit's choice (CY6). Nothing is decided.

---

## 11. Checks run (/tmp/claude-0/ccy3/checks.py; output in checks.out; equations only)

| Id | What | Result |
|---|---|---|
| Z1 | One R(b) = ∅ Gaussian block, 20 gated sites, the same data and tape uniforms, two need histories. CY1's (RESP) at the actual gate against CY2's (RK) | RESP: mean 0.529 on 17 sites (gate 0.8) and 0.581 on 3 sites (gate 0.2). RK: 0.350 on 20 sites under both |
| Z2 | Information fraction of a block's lasting fields at gated share g, c = 0 against c = 1 | c = 0: 0.67, 0.50, 0.33, 0.10, 0 at g = ⅓, ½, ⅔, 0.9, 1 (variance ×1.5, 2, 3, 10, ∞). c = 1: 1 throughout |
| Z3 | A capacity choice M ∈ {1, 2} by BIC on a record whose gated sites were thinned at two gate values; the same data and uniforms | gate 0.6 keeps 4 gated sites and picks M = 2; gate 0.02 keeps none and picks M = 1. RK (all kept) prefers M = 2 |
| Z4 | Inverse-Gaussian survival of a party's next release with an arc from her onset 0.5 s ago (mean 2 s) and a leak (mean 20 s): copy ♮ (no onset) against her actual places | 0.933 / 0.695 at 1 s; 0.873 / 0.181 at 2 s; 0.766 / 0.004 at 4 s |

---

## 12. Picks

- **Most original: CY5.** A continuous-time noisy-MAX/MIN with first-passage arcs, capacity-one tropical places, rise-start events and a restart mode, as one normalised site, with the cold limit stated as dequantised inference plus a large-deviation release. From this angle it widens most what could emerge without being named: rhythm, phase and the withdrawal of a pending release reach behaviour only through a generic survival bank.
- **Boldest: CY2.** It reverses a constant the line has used since round CW (exclusion of gated sites, c = 0), shows by a two-line argument that holding gates open is just as need-free per path and strictly more informative, and removes in one step the positivity corner, the dual labels, the typed resets, the need-free centre and the retired branch.

---

## 13. The strongest operation(s)

**CY1 as host, with CY2's (RK) as its reference-design rule.** CY1 is the only complete join. (RK) repairs both of its serious objections and makes its two moment sets one on every block read at rest. Into it:
- CY6's family for what lasts (dormancy, novelty against the best, information-clock peers), with its selection tier on (RK)'s record;
- CY5's timing, with labelled actual-place pieces (CY5 S1);
- CY4's Prop. NI with a commit node, as the IS-9 check;
- CY3's increment, record ledger and mark as reads.

The count stays 2/2 and 8/14.

---

## 14. Proposed slots for round CZ (a deepening round; six)

| Slot | Deepens | Task |
|---|---|---|
| **CZ1** | CY1 + CY2–CY6 | **The join written once with (RK).** Replace (RESP), RT-c, RT(f) and the selection twin by CY2's reader-keyed record. Place CY6's family, CY5's timing, CY4's NI and CY3's reads. Count fields removed as well as clauses. Answer every serious objection of CCY1–CCY3 |
| **CZ2** | CY4, CY2 | **The commit as a reader.** Type the commit's score by labels for every structural edit (capacities, arcs, node modes, slopes, splits). Add the commit node to NI. Make NI failures typing errors of the grammar, not scores. Keep refits exact beyond the store's horizon with per-label sufficient statistics. Bound Π_e η_e over a life (S6) |
| **CZ3** | CY5 | **Timing she can use for her own acts.** Admit a survival bank on her actual places through labelled pieces, IS-9 per need including tokens written under one need and read under another. Replace the three node modes by one parametric family with them as corners. Stay neutral on IS-9's "world" |
| **CZ4** | CY2, CY3 | **Claude's reinterpretation in the reader-typed join** (Principle 4). Say how words that reach her memories are labelled and tainted, what a reinterpretation produced under need may reshape at rest, and whether a labelled ledger read may serve regulation. Add no fixed text, call or context |
| **CZ5** | CY2, CY6 | **What need may still select under (RK).** Motivated encoding inside labels: a learned response law h(G) with h(0) = 0 against thinning and tempering; satisfier memories that learn under mild need (Principle 6); need-only memories grown and split by the commit; label-∅ sisters for concepts learned under need (CY2 m2) |
| **CZ6** | CY6, CY1 | **Self and other by physics, complete.** Every render-locked physical path into the camera (reflection and illumination) and the shared audio sensor as projectors per sensor. φ_phys and L_φ from declared physics only. The self-index on all windows under each cell of the recorded reading. How S4's own-face learning (her inverse model through her own render) uses the same typing |

---

## 15. Sources (designs' own citations and prior reading; nothing downloaded; no web search this session)

- In the record: round CY's 00-brief.md and CY1–CY6; round CX's critic-CCX3.md; report.md (summary after round CX, Report 100, the open list); brief.md; problem-core-operation.md; problem-internal-state-v2.md; constraints.md.
- Prior reading, as the designs cite them:
  - Rubin 1976, *Biometrika* 63;
  - Denning 1976, *CACM* 19; Goguen and Meseguer 1982; Myers and Liskov 1997;
  - Simen, Balci, deSouza, Cohen and Holmes 2011 (drift-diffusion interval timing); Díez 1993 (the MAX-gate);
  - Cohen, Dubois, Quadrat and Viot 1985; Baccelli, Cohen, Olsder and Quadrat 1992;
  - Herbster and Warmuth 1998; Bousquet and Warmuth 2002; Milan et al. 2016 (the Forget-me-not process);
  - Atar and Zeitouni 1997; Brascamp and Lieb 1976;
  - Dwork and Lei 2009 (propose–test–release);
  - Koelewijn and Tóth on LPV incremental stability, as CY4 cites;
  - Goebel, Sanfelice and Teel 2012;
  - Benesty, Morgan and Cho 2000 (double-talk detection).
