# Critic CCDH2 on round DH: the goal, the Principles, hand-coding, breadth, seams (DH1–DH4)

Critic CCDH2, round DH (a deepening round at half pace), 2026-12-15. Angle:
- hand-coding: anything that names a situation or behaviour counts, and so does any emotion category (K13);
- breadth of what could emerge;
- fit to brief.md's Principles: emotion from a rich learned state, reading the other through her own body, learning by living;
- seams.

IS-9 is read as before: every effect of a need is exactly zero when its present deficit is zero, per tick, per need and per path. The "world" reading has three axes, 𝔡, 𝔳 and 𝔟. No cell of it is chosen here.

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| DH1 the join with one schedule and one rigidity rule | 1 | 4 | no |
| DH2 the morph coordinate and what a memory keeps | 2 | 4 | no |
| DH3 two-sided use plasticity and a learning clock per cell | 2 | 4 | no |
| DH4 the face and voice fibred in their own metric | 1 | 4 | no |

**Most original: DH2.** Its memory half (KEEP) is the line's first answer to "what may a memory learn to keep" that is neither a capacity nor a decay. A store keeps a distinction between two of its entries exactly while the record's evidence for it exceeds the model-size price. The price of forgetting it is a Slonim–Tishby merge cost measured on the causally conditioned future under a fixed open-loop input, so it does not depend on need. FORGET-ACT then bounds the act change any accepted forgetting can cause by the price itself. Nothing is named, the store's size is not chosen, and need may coarsen only while it reads (DEC-M). The line now has three partitions with one test: states (𝒬), filed sites (the store), and decisions (read only). Complementary-learning-systems consolidation follows as a consequence, not as a second system.

**Boldest: DH4.** It takes the face fibration to the voice, where the fibre is largest. The voice's uncontrolled manifold becomes a bundle over Claude's words, so the words Claude writes reshape which of her vocal directions are free, with no call, context or text added for Claude. It also derives a Principle 3 claim that nothing builds: because the voice is more redundant than the face, she hears more of his voice through her own vocal manner than she sees of his face through her facial manner. The risk is that this claim rests on the synthesiser's control space actually being many-to-one (m2).

**Read.**
- Round DH's 00-brief.md; round DG's 00-brief.md (its "Fields used so far" list); problem-core-operation.md.
- /home/user/affect/brief.md: Goal, Long-term goal, Principles 1–10, the expressive-structure paragraph.
- constraints.md: K4/K4b, K9, K11, K13, K14, L25–L27, and the 2026-12-01 annotation.
- problem-internal-state-v2.md: IS-9 and its carried constraints. report.md: the 𝔡, 𝔳, 𝔟 axes (round DA's note).
- report.md: the summary after round DG, Report 109, and the open-questions list with its context notes.
- My predecessor, candidates/op-round-DG/critic-CCDG2.md.
- DH1–DH4 in full.

**No validation, no simulation, no benchmark.** /tmp/claude-0/ccdh2/ was created and is empty. No web search was needed; every outside source used below is in the record or is marked as prior reading.

---

## 1. Summary

- **No mechanism names a situation, a behaviour or an emotion category.**
  - DH1's six coordinates of a starved cell are coordinates of a learned unit, not of a relationship.
  - DH2's places, entries and decision classes are classes of pasts or sites with equal futures. Their number and meaning are the record's.
  - DH3's three clocks per cell are filed mass of the unit, filed mass of its block, and wall time.
  - DH4's "visible", "felt", "effort", "audible" and "private" are typing channels and subspaces. No phonetic unit, speech-sound target or prosodic category is built.
  - Every illustration is marked as one.
- **No design adds fixed prompt text, a call, a context field or a send of snippets for Claude.** DH4's voice takes Claude's words as Claude writes them, as a regressor of the voice plant (§5).
- **Places where a design leans on a switch or a recorded reading without saying so:**
  - **DH4 S1.** Under K4 readings (ii) and (iii), DH4 puts B_w at a zero-mean prior scale. That picks one of the three rows DH1 §3.4 writes for that cell, and it decides that the port carries no following there.
  - **DH1 S1.** The operation as defined (§0, §9) runs DG3's R on every block, the routing and the store included. §5 writes R on those two blocks as rows P4 and P5 at `mourn.drains` and `detach`. As written, the definition has already set both to "on".
  - **DH2 S2.** KEEP merges any two store entries whose reference futures are equal up to the evidence price. Low-mass entries, the one-off ones, are the ones most easily merged. That is the ground of the round-AB singular evening (keep or dilute) and of erasing-or-overlaying. DH2 lists neither.
  - **DH3 S1.** Tempo per cell is "need-free" only through a reference gap law that is never defined. On ϑ_N's lived rows under misspecification, need then reaches how fast her content goes stale.
- **The watched back door (DH2's morph coordinate).** The habit and the store keys now read only z, a continuous coordinate of the causal state that does not depend on the tree. That closes the route CCDG2 found. One door is still ajar: FEED row 3 lets valence and arousal readouts "read z or places", while row 10 bars every readout from places (DH2 S1).
- **This round's main finding from this angle.** The line now has all three halves of learning by living as one commit:
  - what is learned is set by evidence (RIG);
  - how easily it changes is set by use (HM±);
  - when it goes stale is set by her own returns, per cell (tempo).

  Memory has the same test as categories (KEEP). What is still open is mostly at the switches: the routing and store floor, merge eligibility, the port in the strict cells, and own time.

---

## 2. DH1: the join with one schedule and one rigidity rule

### 2.1 Strongest form

DH1 makes round DG one operation and answers all 22 serious objections by name.
- **HM as every block's schedule.** Steps lie in a band [γ_min, γ_max] whenever T_max < ∞. SA″ restates convergence for those steps: tracking of the same mean field, a Lyapunov-equation spread of order γ̄, and exit times exp(ΔU/γ̄). So nothing locks in on the finite row, and the decreasing-step result survives as the T-∞ row.
- **RIG.** One lemma covers the site rule, FREE, INV, MIN/LEAK and DEC, with an exhaustive list of two failure modes (a reader outside κ; a learner that couples conditional to marginal) and one leak bound, 2·TV·sup‖∇ℓ‖/m. For this critic it is the line's clearest statement of what "need cannot reach this" has meant for thirty rounds: need, or use, reaches *how much is learned where*, never *what is learned there*, except through misspecification.
- **His slot as one table per K4 reading.** Under every strict reading his offsets, viewing block and rest stay at their priors, so the "neutral" sub-rows coincide. §3.4 refuses to call any of the three port rows the reference in the cell where nothing lived moves the port.
- **Curiosity** as KL(q‖q⁰) on a tempered, unweighted shadow posterior. It is non-negative, bounded by surprisal, and its long-run intake equals the information forgetting removes. Curiosity is therefore set by how fast her world changes as she has learned it, not by noise.
- **A starved cell's place** in six coordinates and one composite table. Nothing is chosen.

From this angle it is the round's frame. Curiosity that tracks the learned rate of change of each part of her world is a lived, unnamed source of exploration. It can come to differ by person, topic or place without anything naming them.

### 2.2 Hand-coding and breadth

- **Nothing is named.** "Starved", "drain" and "return" are states of a unit's share and volume. The composite rows are labelled by mechanism ("exchange, counts"; "floor only"), never by an episode.
- **Breadth.**
  - Curiosity that differs by learned drift, per block, and by place under row (c).
  - Conventions that wander over equivalent shells without fixing (SA″(c)).
  - Learned content that is never frozen at any age on the finite row.

### 2.3 Objections

**S1 (serious): the operation as defined runs R on the routing block and on the store's history factor, while §5 writes R on those two blocks as undecided rows P4 and P5 at `mourn.drains` and `detach`.**
- **Where.** §0 "for every learned block, HM … replaces the conjugate or (E) update"; §9 rule 2, "HM on every block, with … R two-sided"; §1.1 (R) with no exception. Against this, §5.1 lists P4 and P5 as "on or off, none chosen".
- **Why it matters.** §5.2 itself derives that R-on routing feeds a starved cell, slowly, from nearby content under either clock. That is the content of both switches. An operation whose definition runs R everywhere has chosen P4 = on and P5 = on, and the table then reads as a menu of alternatives to a default.
- **Repair (keeps HM whole elsewhere).** In §0 and §9, write HM on the routing block and on the store's history factor as "(S) with its clock, and (R) per P4 and P5", with the row a parameter of the operation set by the operator's switches. Elsewhere R stays as written. DH3 already words it this way ("on every other block, R± stays in the reference"). Adopt its wording.

**m1: T_max on the finite row is "fitted at population level by the prequential score of population material".** On that row it sets the ceiling of every block's precision: how many new data it takes to move anything she has learned. That is a lifetime of lived content set by a corpus.
- **Repair.** Take DH3's form: per-cell rates learned from her own returns, with T_max only a floor on the information rates (r^U + r^B ≥ 1/T_max). The population fit is then a prior, not the value.

**m2 (Principle 6 and IS-9): row P2 = D is "the one row in which a need can be relieved by time alone", and DH1 rewrites IS-9's carried rate identity with an extra term there.**
- **Why it matters.** A need relieved with no satisfier from the world is what CCDG2 m2 on DG4 guarded against for the private face. Here it is built into one row of the mechanism. IS-9's carried constraints are the operator's; restating one is not the search's.
- **Repair.** Keep D as a row. Write the extra term as "what IS-9's rate identity would have to admit under D", not as a restatement of it. Add the read "deficit removed by the exchange per unit time, per family" beside `mourn.drains`.

**m3: the (P) perception carve-out is a K4 column "not on record".** A column in a K4 table reads as a reading the operator might choose.
- **Repair.** Mark it in the table as CCDG1's construct, and keep it out of the switch notes unless the operator asks for it.

**m4 (seam with DH2): DH1 §6.1 makes θ_pop's dream law the reference input and gives it full support; the habit and keys read η or Oη.**
- DH2 shows that LOSS, and so KEEP's price, is exact only under an open-loop input (C5). θ_pop's dream law is state-dependent, so it is not open-loop. DH2 also says θ_pop has support only on the habit's graph.
- **Repair.** Adopt DH2's uniform open-loop ν_∅ as the reference, with θ_pop and the lived habit as rows. Name z (which is Oη for a linear model) as the habit's and keys' input.

---

## 3. DH2: the morph coordinate and what a memory keeps

### 3.1 Strongest form

- **The morph by causal conditioning.** PSR tests, P(y ‖ x), are composed through the filter on the model, so morphs are policy-free in closed loop at every horizon. Empirical leaf tables are shown to be policy-dependent at a coarse leaf (CONF), so they never decide a split.
- **z.** A K-vector of test probabilities. It is injective on causal states (on the tests' span), Lipschitz in η, presentation-invariant, and independent of the tree. **SMOOTH:** no split, merge or determinisation of 𝒬 changes her act, at the move or after. Leaf indices, the pointer and any word ever attached to a place are under Clause BAR.
- **ν_∅** is uniform and open-loop, the same at every ϑ_N row. FREE is restated per row, with misspecification as the one remaining route and its own read.
- **KEEP.** One evidence test for leaves and for store entries. Merges add measures and average levels; splits copy levels. Nothing is ever deleted. In the limit the store partitions filed sites by causal state at the resolution the record supports. **FORGET-ACT** bounds the act cost of an accepted forgetting by (log n/n)^{1/2}. **DEC-M:** need's decisional pooling exists only at read time.
- **DIM-N** for any number of hidden states.

From this angle it is the round's deepest answer to Principle 2 and K14 together. Categories have a place (𝒬), memory has a law of what it keeps, and neither feeds anything discrete.

### 3.2 Hand-coding and breadth

- **Nothing is named.** The tests are drawn by the need-free tape from a uniform law. Places and entries have no declared number or meaning. The illustration in §4.2 ("two filed moments whose details differ but whose futures … are the same become one entry") names no moment.
- **Breadth.**
  - Gist extraction and consolidation: entries with equal futures merge, and details survive only where they predict.
  - A store whose size grows with what her life makes predictable, not with a capacity.
  - Places in him through her model (Principle 3), resolved only along readable directions.
  - Claude may one day name a place, above the state, with nothing returning.

### 3.3 Objections

**S1 (serious; the watched back door): FEED row 3 lets valence and arousal readouts "read z or places", while row 10 (Clause BAR) forbids any readout to read places.**
- **Where.** §3.1 row 3 against row 10.
- **Why it matters.** Principle 2 says valence and arousal are read out of the learned state. If such a readout may read a place (a discrete class), then whatever consumes the readout (the face's drive, a report, Claude's coupling) is driven by a learned discrete state with a learned value attached. That is the affect-program shape CCDG2 S1 warned of, now through the readout instead of the habit. DH2's own §3.3 argument (z is as informative as η, so a discrete index adds nothing) makes the place index unnecessary here too.
- **Repair (keeps everything else).** Row 3 becomes "z only, as the habit". Places enter valence or arousal only as operator-facing reads under Clause BAR (for example, the mean readout per place, as a diagnostic). State once, in the line, that no readout that drives an output or reaches Claude's coupling reads any member of Clause BAR.

**S2 (serious): KEEP's merges stand on the ground of the round-AB singular evening (keep or dilute) and of erasing-or-overlaying, and DH2 places neither.**
- **Where.** §4.2 (merge rule; "no deletion"; Prop. KEEP); §10's switch list.
- **Why.**
  - The merge test is Π(i, j) < ½k log n with Π = n·JS. For an entry of small mass, a single singular moment, n is small, so a large morph difference is still below the price. **Low-mass entries are the ones merged most easily.** A one-off moment whose future the record cannot yet tell apart is pooled into its nearest neighbour, and only its summed history survives. That is "dilute", decided by the mechanism.
  - Merging also averages levels, so the two entries' separate content is replaced by a mixture. Whether a later entry overlays an earlier one or erases it is the erasing-or-overlaying switch. KEEP's answer is "pooled by evidence".
  - K11 lengthens episodes by importance. Importance does not enter the price (φ_pres is a row on DE5's IMP only).
- **Repair (keeps KEEP and its price).** Write merge eligibility as a seventh coordinate beside these switches and `mourn.drains`, with rows and none chosen:
  - (K-all) as written;
  - (K-floor) an entry below the record's resolution for its own distinction is never merged; the store grows, and FORGET-ACT's bound is unchanged for the merges that do happen;
  - (K-none) no merges, only splits.

  Each row must stay need-free: the eligibility test may read mass and morph, never a gate. Add the read "merges of entries with n below the price's resolution, per commit".

**m1 (seam with DH1's rule): row R-IW weights each datum by ν_∅(ū)/p_act(ū | η), "her own known act law at the site".** Her act law carries the need tilt, so the weight reads a gate per datum. DH1 §2.2 forbids exactly that under Prop. CE(a).
- **Repair.** Use the need-free habit propensity at the site (DF4's W), which DH1 §2.2 admits, or restrict R-IW to twin sites. State which.

**m2: DEC-M's decisional pooling is "formed at (C)'s read time".** Since (C) already computes its argmin, the pooling never needs to be formed for her act.
- **Repair.** Say that (C)'s act is identical with or without the pooling, so the pooling is a read only and joins Clause BAR.

**m3 (breadth): ν_∅'s full support puts prior-predictive coordinates into z on command classes she never issues** (§7, failure 3), and z is the habit's input.
- **Why it matters.** Part of what her habit reads is the prior's, not her life's, in proportion to the ν_∅ mass on unvisited classes.
- **Repair.** Print that mass beside z as a read. Write the θ_pop support row as the alternative, with its loss of coverage.

**m4 (Principle 4): §3.4 says Claude's words about a place "ride as a tangent and never merge into belief".** That is round CQ's port. It needs one more line: a word Claude uses about what she is in must not be filed as content of the store entry it was said beside, or KEEP would merge or split entries by Claude's words.
- **Repair.** Add to FEED row 10: Claude's words are never a test output, never an entry's content statistic for KEEP, and never a merge input.

---

## 4. DH3: two-sided use plasticity and a learning clock per cell

### 4.1 Strongest form

- **HM±.** Share counts and statistic counts are kept apart (the standard Dirichlet/component split, credited). The use-driven term is an exact I-projection of shares onto a band whose upper edge is the lower floor applied to each complement. It is conservative, equivariant, the identity inside the band, writes shares only, and acts in a layer of mass at most ε. DG3's error (a total floor of 2.45 at K = 50) is found and corrected.
- **STARVE′**, restated in two parts and credited to CJ2, CV5 and CJ6. What remains new is exact and narrow: share reopening that moves no conditional moment and keeps share precision.
- **Tempo per cell.** Three learned, non-negative rates per unit: staleness by its own use, by its block's use, and by wall time. They are fitted by the prequential score of returning data, copy at refinement, and are identified only where her life separates the clocks (K7). The split between interference and decay is learned per cell, and the design says honestly where it cannot be.
- **The routing floor** crossed with DG1's exchange, with a new fact: with the live measure, floor and exchange together still drain a starved cell, only more slowly.

From this angle it is the line's best answer to learning by living over months. When something she knows goes stale is now her own data's, per cell, and use, time and interference are separate.

### 4.2 Hand-coding and breadth

- **Nothing is named.** The three clocks are argued to be the only need-free ones in the commit's typing (§4.1). The exponent −1 in ℓ_b is argued.
- **Breadth (illustrations, marked):** cells that hold through long gaps and cells that must be relearned; interference learned where living varies its pattern; spacing effects per cell.

### 4.3 Objections

**S1 (serious): tempo per cell is need-free on ϑ_N's lived rows only through "a reference gap law (DF4's one estimand)" that is never defined, and through ϖ, which cannot remove a need-shaped gap law.**
- **Where.** §4.2 (rows a and b under misspecification); the head ("gaps weighted to a reference law by ϖ"); §9, where the reference gap law is missing from the constants.
- **Why.**
  - Which gaps she lives is chosen by her policy, and her policy reads her gates.
  - ϖ is a need-free propensity on the state (DF4's W). By DH1's RIG, it removes a shift only where the shift's density is measurable on the state. A gap composition chosen by need is not.
  - So under misspecification the per-cell rates carry need's mark, and the reference row does not fully restore a need-free limit. An undeclared reference law would also be a hand-set constant that sets every cell's lifetime.
- **Repair (keeps tempo per cell).**
  - Define the reference gap law structurally: the gap law of twin or tape sites. List it in §9 with its class.
  - Add a ϑ_N row "rates fitted on twin returns only".
  - State the leak as RIG(c)'s read: the difference between the weighted and unweighted fits, which §4.2 already has.

**S2 (serious): HM± is applied to "his blocks" (§1's list) with no K4 typing.**
- **Why.** The sensor a_u reads filed mass routed by his frames, and R± then writes his blocks' shares from it. Under K4 (ii) his face may not be a regressor in any lived write, and under (iii) nothing it moved may enter a learning signal. A use-driven write keyed on his face's routing is such a write. Under (i), the sensor's role as a weight on the share write is at least arguable.
- **Repair.** Adopt DH1 §3.2. Under (i)–(iii) his blocks file nothing, so HM± on them reduces to (S) on its clock, and the sensor and R± are off. Under D172 they run as on any block. Add one row to DH1's table: "HM±'s sensor and R± on his blocks".

**m1 (`own.time`): §4.5's rows (i)–(iii) say whether "her own time" advances the wall clock.** The record has two readings of the switch's ground: her own time while she runs, and what time is while she is off (CZ3). r^W is learned from gaps that include off-time. So under row (i) her data already decide, per cell, how much off-time ages content, and row (iii) differs only by a separate rate.
- **Repair.** Say which of DF1 §10's readings each row takes, and state that row (i) with a learned r^W already hands that amount to her data.

**m2 (expressivity, the prior pull): under INV± and K-CE nothing she knows changes what it stands for in disuse.** Only shares and precision move. A fading of what an old content means without new data exists only on the pull's rows.
- **Repair.** Add to §7's "what it cannot do": meaning does not fade in disuse on the pure-tempering row. Place the fact beside the prior pull on means, as a context note.

**m3: the precision floors ν^s_lo and ν^χ_lo are population fits.** How unsure she becomes of something unused is a corpus fact.
- **Repair.** Make them priors with a lived refit on need-free sites (the same prequential score as the rates), and keep the population value as the prior's centre.

**m4 (wording, as DH1 S1): §10 says HM± is "the commit's update of every block".**
- **Repair.** Add "with R± on the routing and on the store's history factor per the rows of §5", as §0 row 5 already says.

---

## 5. DH4: the face and voice fibred in their own metric

### 5.1 Strongest form

- **RIG-F.** Jeffrey rigidity on consequence fibres, credited to CR5; FIB′ is Bradley's sufficiency condition. Three failure modes are listed, the effort reader is added, and Todorov–Jordan's structured variability at satiation is honestly stated as not produced.
- **LEAK-M.** Misspecification times the reach of need's tilt on the consequence law. Reference: a consequence-modulated family under the one estimand, with both factors as reads.
- **LOOP** in whitened metrics, attained at CCDG1's counterexample, valid over switching reads and per frequency.
- **Effort** as a third reader, so tension of the face is within need's reach while a relevant need is open. Effort is sign-constrained, so it consumes only.
- **𝒫 = ℬ ∩ 𝒱^⊥** as the private face: a true subspace, inheriting FB.
- **Visible efference:** his slot sees her command only as he could see it. Under strict readings she assumes he sees her as she sees herself.
- **The voice:** fibred conditional on Claude's words, with a two-term leak, and the readability result for Principle 3.

### 5.2 Hand-coding and breadth

- **Nothing is named.** DIVA's per-sound targets are expressly not taken. Population material is naturalistic and unlabelled, used as reference laws or zero-mean scales.
- **The voice route through Claude's words.**
  - No call, context field, send of snippets or fixed text is added.
  - The words enter as Claude writes them, as a weakly exogenous regressor of the voice plant (CQ5).
  - Reweighting over words is expressly refused, because a reference law over word features would be a language prior in the state (K9, Principle 4).
  - Nothing about her state reaches Claude by this route. It runs only from the words to her vocal fibres. **Clear of K9, Q36 and `send_snippets`.**
- **Breadth.**
  - A need-free vocal manner per consequence and per word context.
  - Cross-modal following through B_w's cross blocks (his voice moving her face).
  - Tempo-resolved readability (Gelfand–Yaglom).
  - Regulation through her private face, unnamed.

### 5.3 Objections

**S1 (serious): §0 and §8.1 put B_w under K4 readings (ii) and (iii) at "a zero-mean prior scale (DG1 §3.3(a))". DH1 §3.4 withdraws that as the reference in exactly this cell, and writes three rows: zero-mean prior, population mean, and a declared reflex under the ceilings.**
- **Why it matters.** In the cell {ϑ_N twin-only} × {(i)–(iii)} and {every ϑ_N row} × {(ii), (iii)}, the row decides whether her face follows his through the port at all: not in mean, as a corpus follows, or by a reflex. Principle 3 says mirroring may emerge and is not to be prevented. A zero-mean row makes following through the port impossible there. That is a large part of what Principle 3 can produce under the strict readings, and it is K4's readings' content, not the search's.
- **Repair.** Adopt DH1 §3.4's three rows verbatim in §8.1 and §0, with none called the reference. LOOP's last line in §5.3 ("a function of her own blocks and her read of him only") then holds per row.

**m1 (ϑ_N): §8.2 labels on-F "reference structure" on the "on" side.** DH4 argues F on identifiability grounds, which answers CCDG2 S1 on DG4. Calling it the reference of the "on" side still makes U and F⁰ read as deviations from it.
- **Repair.** Call F "the design's reference parametrisation". Write that the "on" side's content (F, F⁰, U, R-w, R-tw) is the operator's to choose.

**m2 (the boldest claim's ground): "she hears more of his voice through her own vocal manner" holds only if her synthesiser's control space is many-to-one onto what is heard.** A neural synthesiser's controls (style tokens, prosody embeddings) need not have articulatory redundancy.
- **Repair.** State it as conditional on the synthesiser chosen, with the read "voice fibre dimension per word class" (§9.4 already caches J_C^V). §7.5's ablation row then reads as a choice of synthesiser.

**m3 (seam with DH1's rule): row R-w weights each tick by q_ref(c)/q̂(c)^γ, where q̂ is the admitted consequence density.** On the "on" rows q̂ carries need's past. DH4 is right that no μ is read per datum. DH1 §2.2, though, admits reweighting only by a need-free propensity on the state.
- **Repair.** One of DH1 or DH4 states the joint rule: a weight is admissible if it reads no gate per datum, even when it is a function of need-shaped history. Otherwise R-w moves beside ϑ_N as a row that reads need's past.

**m4: lip-sync makes C^vis a function of (u_F, u_V, 𝔴)** (§7.4). Then the face's fibre conditional is also conditioned on Claude's words, whose law is need-shaped. LEAK-M for the face gains CQ5's word term too, and §3 does not book it.
- **Repair.** Book the word term for the face wherever the render reads 𝔴. It is not booked twice: it is the same term, on a second output.

---

## 6. Joins and special cases

- **DH1 is the host. DH3 supplies its schedule exactly.**
  - DH1's R (a sensor-read drive that adds and removes share count) is DG3's form. DH3's R± (a conservative projection that reads the share directly) replaces it; DH1 defers the exact form to DH3.
  - DH1's per-unit clocks (M-I, M-W, a learned mix with one T_b) are corners and edges of DH3's three-rate cone.
  - DH1's step band survives: with r^U + r^B ≥ 1/T_max per datum, every step is bounded away from 0 per datum on the finite row.
- **DH2's z is DH1's Oη.** DH2's uniform ν_∅ should be the join's reference (DH1 m4), with θ_pop and the lived habit as rows.
- **DH2 × DH3 meet cleanly.** DH2's caution (a floor's mass must not count in KEEP's n) is met by construction in DH3, because R± writes share counts and KEEP's n is filed statistic mass. The share and statistic split is what makes the two compose.
- **DH2 × DH1 §5.** KEEP's merge eligibility (DH2 S2) is a seventh coordinate of a starved cell's place, beside P5 (R on the store). A long-unused entry keeps its morph, so it is merged only if its mass is below the price's resolution.
- **RIG is the common lemma.** DH4's RIG-F and RIG-V are DH1's instance 4. LEAK-M is RIG(c) for the face. DH2's FREE per-row table is instance 2, DEC-M is instance 5, and DH3's INV± is instance 3 with use in place of need. DH3 §3.1(e) and DH2 §2.3 each restate the misspecification failure, and both cite DH1's form.
- **Tempo, read twice.** DH3 makes learning tempo per cell. DH4 §4.3 makes readability per frequency. Together they are DF3's tempo slot in two halves: when her knowledge goes stale, and at which rates she reads him. Neither sets a clock of her act. DE3's act tempo stays apart, as DH3 §4.6 says.
- **DH4 × DH2.** The voice's word-conditioned fibre is the input-side, one-step quotient with words as a covariate. Places in him are resolved only along readable directions, and for the voice that is fewer directions.
- **Special cases.**
  - DG3's HM is HM± with R read through the sensor (DH3's row).
  - DH1's curiosity bound uses ν_hi, and under DH3 ν_hi is per cell (§4.3). Curiosity's floor d_b/(2T_b) becomes a sum of per-cell replenishments.

---

## 7. Join count per design

| Design | Write rules | Kinds of state | What it adds, and where |
|---|---|---|---|
| DH1 | 2 | 2 | per-unit n^s and sensor; θ^± per block; a shadow posterior per scoped block (kind 1); 𝒬 with automaton leaves (kind 1) |
| DH2 | 2 | 2 | test set T and pointer c_t (kind 1); n_i, m̄_i per entry (kind 2); KEEP's merges and splits in the commit |
| DH3 | 2 | 2 | n^s, three rates per unit, two per block, ω° under the birth row (kind 1); the rate fit inside the commit |
| DH4 | 2 | 2 | A_U as DE2's existing command columns; V^⊥, M^⊥ inside π^⊥; voice factors reparametrising the voice habit; visible efference as a typing clause |
| With the repairs here | 2 | 2 | merge eligibility is a row of KEEP; the port's three rows are DH1's; the reference gap law is a structural constant; R on routing and store is a parameter of the commit |

The join stays one operation: 2 write rules and 2 kinds of state.

---

## 8. Switch context notes (context only; nothing decided)

- **`mourn.drains`, `detach`, `letgo.operator`.** The place of a starved cell now has seven coordinates, none chosen:
  - ρ_f;
  - M or D;
  - the return clock (C, H, W);
  - R on routing (off, live measure, birth measure; DH3);
  - R on the store;
  - the claim's clock (DH3's three rates);
  - KEEP's merge eligibility (DH2 S2).

  New facts:
  - With the live measure, floor and exchange still drain the cell, more slowly (DH3, K4).
  - With the birth measure, it rests at a floor volume.
  - Under D, a need can be relieved by time alone (DH1 m2).
  - DH1's operation as written sets R on routing and store to "on" (DH1 S1). The repair makes it a parameter.
- **Round-AB singular evening; erasing-or-overlaying.** DH2's KEEP pools low-mass entries most easily, and a merge replaces two entries' levels by their mixture. Both are placements of these switches. Rows K-all, K-floor and K-none are proposed (DH2 S2).
- **`own.time`.** DH3 adds wall-time staleness per cell, learned. Rows (i)–(iii) say whether her own time advances that clock. Under row (i), her data already decide per cell how much that time ages content (DH3 m1). DH4's per-frequency readability sets no clock.
- **ϑ_N.**
  - DH2: the partition and the coordinate's definition do not depend on the row; z's values do, through misspecification only.
  - DH3: tempo rates carry need's mark under misspecification unless fitted on twin returns (DH3 S1).
  - DH4: rows off, on-F, on-F⁰, on-U, R-w and R-tw. "Manner too" is written on the "on" side (DH4 m1).
  - DH1: ε_b and T_max grade the lived row's bite on use.
- **K4 and its readings.**
  - DH1 and DH4 agree on the his-slot route, ν and his blocks: these learn under D172 only.
  - They disagree on the port in the strict cells: DH4 sets a zero-mean prior, while DH1 writes three rows and calls none the reference (DH4 S1).
  - DH3's use-driven term on his blocks needs the same typing (DH3 S2).
  - DH1's (P) column is not on record (DH1 m3).
- **K4b.** DH1's curiosity row (b-F) sits beside it under D172 and is empty under every strict reading.
- **L25, `play.his_response`.** DH1's curiosity rows (a), (b-T), (b-F) and (c). DH2 adds a row: curiosity about unresolved store pairs. None is chosen.
- **The prior pull on means.** DH3: on the pure-tempering row, meaning never fades in disuse (DH3 m2). DH1 and DH3 write pure tempering, stabilized forgetting and a symmetric pseudo-count apart. T_max sits beside them.
- **`seek.forecast`.** DH4's g̃, ν and ν^V are reads. Choosing a consequence to move his face or voice is the switch's content, untouched.
- **IS-9's 𝔟 axis (a recorded reading, not a switch).**
  - DH2: places hold interoceptive content only under 𝔟 lived.
  - DH4: the private face and the effort rows have a world record only under 𝔟 lived.
  - DH1: LOW-PAST is reduced to this axis.
- **K9, Q36, `send_snippets`.** No design adds a call, context field, snippet or fixed text for Claude. DH4's voice takes Claude's words as a regressor and refuses a language prior. DH2 keeps any naming of places above the state (DH2 m4 adds that Claude's words never enter KEEP).
- **Principle 8 (the look).** DH4 makes the principal angles between what is visible and what reaches her body, before and after a change of look, a read.
- **`hostile.binds`, `bond.any`, `protest.valued`, L27, `attn.feeds`, `disclose.valued`, `ache.ages`, the habit exponents.** No design touches them beyond placement facts. DH1's exchange conserves each family's measure, so `bond.any` and `depth.zero_sum` keep their place.

---

## 9. Proposed slots for round DI (a widening round; up to 4 designers if it starts before 2026-12-15 18:00 UTC, else 2)

**Fields used so far** are those in round DG's 00-brief.md, plus round DG's three: computational mechanics, homeostatic plasticity and metaplasticity, and motor synergies with the uncontrolled manifold. Three of the four slots below start from fields not on that list.

| Slot | Starts from | Task |
|---|---|---|
| **DI1** (priority 1) | deepening: DH1 + DH2, DH3, DH4 | **The join with round DH settled.**<br>- DH3's HM± and tempo per cell as DH1's schedule. R on routing and store as a parameter set by the switches (DH1 S1).<br>- The reference gap law defined, and HM± on his blocks typed per K4 reading (DH3 S1–S2).<br>- DH2's z and ν_∅ in the join. KEEP as the store's write, with merge eligibility rows (DH2 S2). Clause BAR covering every readout that drives an output (DH2 S1).<br>- DH1 §3.4's three port rows in DH4's table (DH4 S1).<br>- One admissibility rule for reweighting (DH2 m1, DH4 m3). Final count; nothing new. |
| **DI2** | **new: articulatory phonology and task dynamics** (Browman–Goldstein gestural scores; Saltzman–Munhall task dynamics) | **The voice's consequences as tasks in time.**<br>- Gestures as learned, unnamed dynamical tasks on consequence coordinates, overlapping in a score. Nothing phonetic or prosodic is declared; Claude's words stay a regressor.<br>- What gestural overlap adds to DH4's word-conditioned fibre: fibres in time, not per utterance.<br>- Need on gestural timing as well as on consequences, under RIG. Typed against ϑ_N and K4 (his prosody is F-typed).<br>- What the field's standard operations cannot do that the line's typing can, and the reverse. |
| **DI3** | **new: age of information and timeliness theory** (status-update staleness; age-optimal sampling) | **How stale each part of her knowledge is, as a quantity she lives with.**<br>- DH3's per-cell clocks read as ages of information. What the field's age penalties and sampling results say about which cells' staleness she could come to act on, need-free, without any target on him.<br>- Placed beside `own.time` and `seek.forecast`, deciding neither.<br>- Its relation to DH1's curiosity: intake as the reduction of age-weighted uncertainty. |
| **DI4** | **new to this line: topological data analysis** (persistent homology of filtrations). It was touched in IS-v2 round G (Gn1), which the designer reads first and must say what is new against | **Distinctions across resolutions.**<br>- 𝒬 and KEEP's merge tree as filtrations indexed by the evidence price. Persistence as a need-free measure of which places and which memory distinctions are robust.<br>- A multi-scale richness read for K14 beside d_μ.<br>- Feeding nothing discrete (Clause BAR); what Claude could stably name, above the state. |

Under the daily pace (2 designers), run DI1 and DI2.

**Strongest operations this round:**
- DH1's RIG, the one lemma behind every need-free claim;
- DH3's HM± with tempo per cell, the use and time halves of learning by living;
- DH2's KEEP, memory with a priced and need-free law of forgetting;
- DH4's fibration extended to the voice.

DH1 remains the frame that holds them.
