# Critic CCZ3 on round CZ: the goal, the Principles, hand-coding, breadth, seams, and IS-9 per tick, per need and per path (CZ1–CZ6)

Critic CCZ3, round CZ (a deepening round; full pace), 2026-12-14. Angle (00-brief.md, Critique): hand-coding (anything that names a situation, behaviour, emotion category or mental-state category counts), breadth of what could emerge, fit to brief.md's Principles (emotion from a rich learned state, reading the other through her own body, learning by living, Claude's reinterpreting role), seams, and the IS-9 satiation constraint per tick, per need and per path. I was asked to look hardest at:
- CZ2's "need may be a key or a query, never a weight or a filter", and its present-read corner;
- CZ3's need-shaped token, visible to the act only while its need is open, and its learned arc roles (do they name anything?);
- CZ1's Claude reinterpretation typed by the wire's strict label;
- CZ6's light-transport span for self and other, and memory that never decays by time.

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| CZ1 one site rule for every reader | 3 | 4 | no |
| CZ2 need is a key written from the label's own life | 1 | 3 | no |
| CZ3 one race of hidden ladders | 1 | 3 | no |
| CZ4 flow-sensitive labels and the commit as a reader | 0 | 4 | no |
| CZ5 marks under the actual step | 1 | 2 | no |
| CZ6 storage and retrieval on one record | 1 | 2 | no |

**Read.**
- Round CZ's 00-brief.md (binding) and problem-core-operation.md.
- brief.md: Goal, Long-term goal (S4–S6), Principles 1–10.
- problem-internal-state-v2.md: the constraints carried from IS-9. constraints.md: K13 and the IS-9 rows.
- report.md: Reports 100 and 101 and the open-questions list with its context notes (IS-9's "world", `own.time`, K9/Q36, the prior pull, `mourn.drains`, ϑ_N).
- Round CY: critic-CCY3.md (my predecessor: its IS-9 reading, objections and CZ slots). Round CX's 00-brief.md for the "Fields used so far" list.
- All six round-CZ designs in full.

**No validation was run.** Four short equation checks (Z1–Z4, §11) are in /tmp/claude-0/ccz3/checks.py, with output in checks.out. Each evaluates a formula on fixed or random numbers. None models her, a partner or a scenario. No web search was run; sources are the designs' own and prior reading.

**Reading of IS-9 used throughout** (kept from CCU3–CCY3). The binding text: every effect of a need is exactly zero when that need's present deficit is zero. Operationally, per tick, per need and per path, the act at t depends on a past need only through:
- class-1 information (beliefs the act reads only through gated forecasts);
- consequences in the world;
- class-2 blocks whose estimand is defined, and whose sites are weighted, as in a never-needy life with the same world.

Prop. B's corner (present reads of an open need's deficit on her actual body, which a closed need's past acts may have moved) is recorded as admissible or not by the recorded reading of "world". "Per path" is CY2's counterfactual sense: hold the world record and her tape fixed, rewrite a need's whole past.

---

## 1. Summary

- **No design names a situation, a behaviour, an emotion category or a mental-state category.** The nearest names are CZ3's four arc roles (`req`, `suf`, `rst`, `ign`) and CZ6's "storage strength" and "retrieval strength". On reading, the roles are the connectives of a depth-2 min-max with reset and presence, i.e. operators on times, not kinds of situation. Bjork's two strengths are defined from the family's own quantities (accumulated information; log prior mass) and are not read as, or correlated with, any affect read. Nothing is hand-coded (§8.1).
- **The round's main finding from this angle: need now selects content in what lasts without breaking IS-9 (CZ2).** RK made every memory read at rest learn from everything she met, but inside a label it still thinned, so a need-opened memory learned least at mild need. CZ2's key (every site at weight 1, the label's deficit stored as a covariate) turns a labelled memory into a need-response surface. That is the first form in the line in which the brief's "what the agent needs and expects selects what it perceives, remembers and does" holds for remembering, with IS-9 per path.
- **CZ2's own serious seam.** Keys are read on a counterfactual copy of her body; queries on her actual body. These disagree exactly where the slot's problem lives (another need moved this need's deficit through her body). The query is not part of Prop. B's irreducible corner: it is a retrieval, not a cost that regulates the actual body. Reading the query on the same copy makes keys and queries agree and shrinks the corner (§3, Z4).
- **Label inflation is the round's shared seam.** Three places type a datum by the union of needs that reached it: Claude's wire (CZ1, LW^S, which also inherits every label in its context window), CZ1's timing pieces (LW^Φ) and CZ3's drawn places (VIS). A union label makes visibility a product of gates. With three open needs at μ = 0.5, a token labelled by all three is seen with probability 0.125 (Z1). A counterfactual per-token label is usually far smaller (Z2: mean size 0.22 against 4 under a toy tilt). So anticipation of what follows her own act (CZ3) and Claude's lasting reinterpretation (CZ1) are both starved more than IS-9 requires. Repair: minimal counterfactual labels per token and per span, drawn per token, not per place; a provenance-polynomial form is proposed as a DA slot (§10).
- **An instrument steering the state.** CZ5's (C-LIN), also adopted by CZ1 (PM♯(a)), conditions her acting belief at the need-free copy's centre so that an instrument (the mark) stays exact. On a modest non-linear site the acting belief's step error rises from 0.008 to 0.145 (Z3). Instruments should not shape the state they measure (Principle 5's spirit; Clause NT).
- **CZ1's audit still has a stored body route.** Labelled records are per path only given the realised μ_{R(b)} path. CZ1 files that route under "the body corner" beside Prop. B, while saying the audit has no fourth route. It is a stored, class-2 route, not a present read. CZ2's LIFE closes it.
- **CZ6 reads the other through her body without a shared observation space.** (OWN) inverts her forward map, which outputs features of her render, on camera images of another party. Where those meet is not stated, and "never regressed" also rules out amortized inversion trained on her own dreamed samples, which keeps the typing argument and is what real-time reading needs.
- **Picks.** Most original: **CZ6** (radiance innovations as the camera's carrier phase; self and other by light transport). Boldest: **CZ2** (it overturns last round's thinning inside labels and runs one counterfactual body per label).
- **None fatal.** Every serious objection has a repair that keeps the design's core.

---

## 2. CZ1: one site rule for every reader

### 2.1 Strongest form

CZ1 writes the join once with RK as the rule by which every carried quantity takes data, and it shrinks the state rather than growing it: one record per memory, one moment pair per slot, no typed-missing cell, no selection twin. The commit is typed as a reader (RT^K(h)). Timing is one counting-process family with the race as its exponential corner and presence surviving the cold limit. Claude's reinterpretation is typed by the strict label the wire already computes, so *whether a need changed the words*, not whether a need was open, decides what may last (Prop. CL(iii)). That last move is the strongest contribution to Principle 4 the line has made: a reinterpretation that would have been said anyway reshapes memory at rest, and one a need shaped regulates while that need is open and leaves nothing read once it closes. All 26 serious objections against its parents are dispositioned without a new rule or kind. Count: 2 write rules, 2 kinds, 8 folded, 14 apart.

### 2.2 Serious objections

**S1 (serious). A stored body route is filed as Prop. B's corner, while the audit claims no fourth route.** §1.1 (CCY3 S1) says the audit "has no fourth route". But Prop. ANY♯(c) and G⁶ list "the body corner … inside the responses of open labels": a {k}-labelled record whose sites were thinned at μ_k values that need j's past acts moved through her body. At μ_j = 0 with k open, the act reads that record. That record's sites are not weighted as in a never-needy life (IS-9's third route), and it is not a present read (Prop. B's corner). It is a stored class-2 route outside the three, of exactly the kind CCY3 S1 named on CY1.
- *Repair (keeps the core).* Write every response and every body-derived datum a labelled record stores from a copy of her body run only by the label's needs (CZ2's (RUN^𝓛)/(LIFE)), which collapses to the actual body wherever other needs' commands cannot reach the label's deficits (CZ2's COLLAPSE). Then ANY♯ holds without proviso, and the only body route left is the present read. If the cost is unwanted, the copy-♮ write is a row admissible under every cell. Either way, list the stored route separately from Prop. B until it is closed.

**S2 (serious). Label creep on the wire starves Claude's lasting reinterpretation.** L_s = ∪_{r∈𝒲(s)}(D_r ∪ L_r) joins the selection's own counterfactual set D_r with the labels L_r of every earlier word in the context window. Every voiced word she produced under an open need carries that need; Clause V puts the voiced record in every speech call's context. So after the first need-shaped utterance in a window, every later draft inherits that label whether or not the need changed its selection, and Prop. CL(ii) (need-free reinterpretations reshape lasting memory) applies to almost nothing while a conversation lasts. In information-flow terms this is label creep (Sabelfeld and Myers 2003). It is stricter than IS-9: IS-9 asks that the closed need have no effect, not that every datum downstream of anything it ever touched be quarantined. The cost falls on Principle 4's "reinterprets": the reappraisals most worth keeping are made in conversation, exactly where creep is total.
- *Repair (keeps the core and adds no text).*
  - (a) Report the creep as a read: the share of wire-produced sites with L_s ≠ ∅, and the share whose own D_r is empty.
  - (b) Within the template's existing span selection, compose a known, need-free share of calls (drawn on the tape) from spans whose labels are empty, together with his words, which are world. Drafts from those calls carry only their own D_r. Their selection probability is need-free, so they are ignorable for any block that takes them.
  - (c) Longer term: replace union labels by provenance polynomials over needs (DA2), so that the share of a draft owed to need j is removed by evaluating j's variable at zero instead of by quarantining the whole draft.
  - Whether (b) counts as a change to the approved template is K9's; see §9.

**S3 (serious). The shared linearisation centre degrades her acting belief to keep an instrument exact.** PM♯(a) linearises every site both copies take at the need-free copy's centre, and "the actual copy's error from using a centre not its own is booked in A1". The actual copy is what the act reads while any need is open, which is most of a waking contact; the mark is a read, "never read by any part". On a modest non-linear site (Z3) the acting belief's step error is 0.145 at the shared centre against 0.008 at its own. This is CZ5 S1 in the join (§6.2).
- *Repair.* Step each copy at its own centre. Compute the exact-isometry mark as a read on a shadow pair (or at commit from the store), and keep CZ5's DLIN bound, which shows a zero mark stays zero under own centres. IS-9 is untouched, because no zero rests on the mark (CZ5 §8).

### 2.3 Minor objections

- **m1. Multi-need tokens in LW^Φ are weighted by products.** A token labelled {j, k} enters only pieces whose label contains both, so its weight is μ_jμ_k (Z1: 0.25 at 0.5 each). With CZ3's VIS the same issue is serious (§4.2), because there the label is a place-level union. *Repair:* per-token counterfactual labels (Z2).
- **m2. Timing keeps a menu of three node modes** (AND, OR, restart), which CCY3 m1 flagged. *Repair:* CZ3's role simplex, of which (NODE) is the vertex case (§7).
- **m3. Inside labels RK still thins**, so need-opened memories learn least at mild need (CCY3 m1 on CY2, which CZ1 defers to CZ2). *Repair:* CZ2's key.
- **m4. Seam between the "world" cell and her own onsets.** §2.7 item 1 counts her emission's sensory return as world at 𝔡 = 0, while (LW^Φ) labels her emitted onsets for the act. Both can be consistent (an act is not exposure), but the text should say which object each cell governs. *Repair:* one sentence in C1; see §9.

### 2.4 Seams

- §2.3's self-index on RK takes every window at 𝔡 = 0, while CZ6's (OWN) adds forward-then-invert own models that CZ1 does not carry. The join should take CZ6's §3.8 whole.
- RK-carry keeps "attention as precision" in class-1 copies inside labels (power posterior at p). That is admissible and is the join's only tempered place; it is worth stating as the one place need weights evidence.

---

## 3. CZ2: need is a key and a query, never a weight or a filter

### 3.1 Strongest form

Outside a memory's label every site enters at 1 (c = 1, decided on three grounds, including a Rényi-2 misspecification price that is 0 only at c = 1 and infinite at c = 0). Inside the label every site also enters at 1, with the label's deficit stored beside it as a key; the memory learns a law conditional on the key, and a read queries it by her present deficit. Keys and every body-derived datum are computed on a copy x^{[R]} of her body run only by the label's needs, so every stored statistic is free of every outside need per path, without CCY1's proviso. A keyed record is Blackwell-sufficient for any need-conditioned percept inside its label, so no datum is ever formed by need and taint lock-in cannot return. From this angle it is the most important design of the round:
- **breadth:** a labelled memory becomes a need-response surface, learned at every deficit level; CY2's thinned memory was one G-weighted average. Retrieval differs in content, not only in size, across deficit levels: a behaviour a scalar-gated version cannot produce (its ablation, §7).
- **Principles:** "need-conditioned attention … what the agent needs and expects selects what it perceives, remembers and does" now holds for remembering (routing and retrieval), with IS-9 per path. Incentive learning and encoding specificity are the right theory basis (Principle 5).
- **hand-coding:** none. The key is an innate body variable's deficit, not a category.

### 3.2 Serious objection

**S1 (serious). Keys come from a counterfactual body and queries from the actual one, exactly where the slot's problem lives; and the query is not part of Prop. B's irreducible corner.**
- The copy and the actual body differ only on the reach 𝒦 of other needs' commands into R's deficits (COLLAPSE). That is precisely the case the slot asked about (another need moves this need's deficit through her body). There, a memory files each contact under a deficit she did not have, and reads it back at the deficit she has. Z4: a linear law in the actual deficit, keys shifted by δ = 0.3, gives a read 0.3 off at every query; querying on the copy is exact. The design's own strongest reason for keying, incentive learning (Balleine and Dickinson), is about the *actual* motivational state at contact.
- NOW(c) argues the query must read the actual body because the gate does ("retrieve for one need level and weigh by another"). But Prop. B(c)'s irreducibility is a statement about costs that regulate the body she has. A query regulates nothing; it chooses what is retrieved. So the query's content route is an *addition* to Prop. B's corner, not a part of it, and "no operation can remove it" overclaims.
- *Repair (keeps the core).* Two forms, either sufficient:
  - (a) **Matched copy query.** The read queries label R's memory by μ^{[R]}_t, the copy's present deficit, while the gate magnitude G_ρ stays on the actual body. Keys and queries then agree on every path, the query adds nothing to Prop. B's corner, and the corner is again only magnitudes and tilts. The price (retrieving for the copy's level) is exactly the COLLAPSE bound, reported per label.
  - (b) **Projected keys.** Key and query on the actual deficit projected off the reach of every other need's commands, Π_{𝒦^⊥_{¬R}}, plus the copy's value on 𝒦_{¬R}. This keeps the actual body wherever no other need can have moved it.
  - Either way, restate NOW as "present reads: tilts and gate magnitudes" and move the query to the per-path list.

### 3.3 Minor objections

- **m1. Sated keys are read only through smoothness.** A reader of a label-R memory is zero whenever any need in R is closed (KEY(d)), so the region κ ≈ 0 that incentive learning cites ("contact while sated teaches low value when sated") is never queried, only used to shape the surface near mild need. *Repair:* state the incentive-learning argument as "mild-need reads borrow strength from sated contacts", which is what KEY(b) and Z4-type checks support.
- **m2. Copies scale with used labels.** One body copy and one act-law evaluation (including the HJB where the act uses it) per used label and tick. COLLAPSE removes most, but the worst case is 2^K. *Repair:* carry copies only for labels in use by a memory with a reader, on 𝒦 only (as stated), and report |𝓛| as a cost read; a commit that would add a label is priced on that cost.
- **m3. The copy's life is not a life anyone could live.** The copy acts with outside needs at zero tilt but receives the world's replies to her *actual* acts. Its keys describe a body under acts the world never answered. At 𝔡 = 0 this is admissible per path; as a reading for incentive learning it is a further reason to prefer S1's repair (b) where 𝒦_{¬R} is small.

---

## 4. CZ3: one race of hidden ladders

### 4.1 Strongest form

Every timing law becomes one counting process: an arc is a hidden birth–death ladder armed by its antecedent's event; the race's one-rung chains, CO5's Erlang stages and CY5's inverse-Gaussian arcs are corners of one family; a node fires at a min-max of absorptions with per-cycle roles on a learned simplex; the intensity is the filtered hazard on the realised arrival path, so the site is normalised as parents arrive and absent arcs give evidence. Role costs make the zero-temperature limit one learned min-max function at any presence. Her own flips are CP1's h-transform of the same intensity, and a party's arcs start from hers on the lift (Principle 3, reading his timing through her own). The act reads a drawn place set, so she can time acts to what follows her actual emission while the shaping need is open, with exact zero per need at closure.

**Do the roles name anything?** No. `req` and `suf` are the max and the min of a depth-2 min-max; `rst` is the reset that makes the T = 0 face non-topical; `ign` is presence. These are connectives over times, like softmax's exp and sum, not situations: no role refers to what an event is, who emits it, or what it means. The commit chooses only which arcs exist; which role an arc plays is learned per cycle from its record. This answers CCY3 m1 on CY5.

### 4.2 Serious objection

**S1 (serious). Union labels make visibility a product of gates, so anticipation of what follows her own act fades with every extra open need, far beyond what IS-9 asks.** (VIS) shows an actual place iff U ≤ Π_{k∈L_{ji}}μ_k, where L_{ji} is the union of the labels of every actual token in the place this cycle, each label being "the needs whose tilt reached it through any wiring". In a rich state almost every tilt reaches almost every act through some wiring, so L grows to the set of open needs. Z1: at μ = 0.5 per need, visibility is 0.5, 0.25, 0.125, 0.0625 for one to four needs. A counterfactual label (needs whose removal, on the shared uniform, would have changed the token) is usually small: Z2 gives mean size 0.22 under a toy tilt with four needs, against 4 for structural reach. Two tokens with different single-need labels in one place force the product of both. The result: contingency on her own acts, which is how an infant-like learner comes to expect replies (learning by living) and what makes "the timing feel right" (Long-term goal), is nearly invisible whenever she is engaged on more than one need.
- *Repair (keeps the core).*
  - (a) Use the minimal counterfactual label per token: the set D of needs whose on/off would change the token on the coupled uniforms (CZ1's D_r, without the context union).
  - (b) Draw visibility per token, not per place: each actual token is shown iff its own uniform ≤ Π_{k∈D}μ_k; the place is assembled from shown actual tokens and the twin's otherwise. The forecast stays one proper place set (VIS(c)'s reason for drawing survives), and IS-9 per need holds as before, since a token with j ∈ D is hidden at μ_j = 0.
  - (c) Where a token's difference needs a joint set (no single need flips it), Möbius-split it: the joint set is its label, and only that set's product applies.

### 4.3 Minor objections

- **m1. The world cell is applied to records but not to features.** (RK-T) states both cells: in the world cell her emitted onsets enter arc records at weight 1. (VIS) hides the same onsets from the act at satiation in both cells. That is consistent (an emitted onset is an act, not exposure), but it is one more place where the recorded reading matters, and the design should state the world-cell row: VIS for her emitted onsets would be unnecessary if emitted onsets count as world once emitted. Neutral note in §9.
- **m2. Roles are drawn independently per arc.** "Both of these together or neither" needs an intermediate node added by the commit. That is argued (§13 of CZ3) but it means correlated structure costs a commit and K10-scale evidence. *Repair:* a row with a low-rank coupling of role draws within a node, priced by the commit.
- **m3. The memory policy ψ ∈ {resample, resume} remains a binary menu.** Stated by the design as CCY3 m1's residual. *Repair:* none needed now; a continuous age-memory parameter is exponential in events, so the binary is the honest form.

### 4.4 Seam

Her own nodes' arcs "are not fitted from her need-shaped timing; they are her habit's ladders", whose only site is the tilt (H) at ϑ_N. So whether her own timing laws learn from her life at all sits at ϑ_N (§9). Principle-wise ("acquires … her manner of speaking … by living") this is a large placement, and CZ3 states it plainly.

---

## 5. CZ4: flow-sensitive labels and the commit as a reader

### 5.1 Strongest form

The satiation check becomes the static semantics of the join's own program: a program dependence graph with control edges from every switching variable (fourteen listed, three removed by proved identities: RK outside the label, counter-keyed uniforms, LAZY), run on the time-respecting product with the structural automaton, with kills, forward taint and backward clearance. An exact algebraic zero at a closure that the body cut makes low gives a sound absorbing rule. Every structural edit is a node whose clearance is that of what it shapes, so need reaches structure exactly as far as it reaches content. Three covert channels a careless build would open (a sequential RNG, gate-reading eviction, compute overrun reaching the act's timing) are named with the condition that closes each. Its §8 is a useful lens: it shows where need-conditioned attention, Mamba's selective step, fast weights and precision weighting would each leak. 0 rules and 0 kinds added.

It adds no breadth to the forward map, by design, and it names nothing.

### 5.2 Serious objections

None.

### 5.3 Minor objections

- **m1. The body is one declared cut, so the check cannot separate the irreducible present-read corner from the reducible stored route.** "Per path given the body" covers both μ read now and responses or keys written from the actual body earlier (CZ1 S1). *Repair:* split the cut: the actual body read at t* is a cut; body-derived data written into carried state are ordinary nodes. Under CZ2's LIFE they then pass, and under CZ1 as written they fail truly.
- **m2. Row 12 (a μ-independent worst-case tick cost) pads the live loop.** Padding every tick to the cost of scoring every labelled block works against the real-time face and the fast loop (Principle 4: the fast loop never waits). *Repair:* quantise only the act's emission instants to a fixed schedule independent of compute (Agat's transformation applied to the output, not the tick), and let overruns spill into LAZY deferred steps, which are already schedule-free.
- **m3. The selector table is hand-maintained.** Soundness rests on the list being complete as the join grows. *Repair:* derive control edges mechanically from the tick's code (Ferrante, Ottenstein and Warren's construction), with the table as a cross-check, and fail the build on a selector absent from the table.
- **m4. "Flows only up the lattice" forbids derived concepts in need-opened memories from feeding memories read at rest.** Under RK the raw data are everywhere, so the loss is in derived structure only; the label-∅ sister refit from the store is the stated repair. *Repair:* report how often (CT) rejects such an arc and how often a sister is grown, as a read of what IS-9 costs at the level of structure.

---

## 6. CZ5: marks under the actual step

### 6.1 Strongest form

With RK, a memory read at zero deficit carries no mark at all: one record in both lives, so φ_b ≡ 0 by identity rather than by starving (M0). Marks live only where IS-9 is silent (class-1 beliefs and labelled memories), each labelled memory carrying two signed, exact site-sum marks against the never-needy life and the gates-at-1 sister (SAND). The tilt identity carries the mark's gradient from the need-free mean to every point of the tilt curve, giving a closed-form envelope for either sign; the collapse is a zero-in, zero-out bound; responses are shown not to be ledger draws, and the subsampling reading is shown infinite. The one-sentence placement is right: the per-tick zero is IS-9; the flat ledger is its consequence; the mark is where IS-9 is silent. All instruments, nothing named.

### 6.2 Serious objection

**S1 (serious). (C-LIN) makes the acting belief less accurate so that an instrument stays exact.** Under (C-LIN) the actual belief q• takes each shared non-linear site as a factor built at p^∅'s centre. q• is what the act reads whenever any need is open. Z3 (one Gauss–Newton site y = θ² + e, prior means 1.2 and 0.7, variances 0.05): exact posterior mean 1.249; own centre 1.257 (error 0.008); shared need-free centre 1.394 (error 0.145). ISO-L(c) bounds the error by the mark, but the mark is not small exactly when needs have mattered. The benefit is an exact isometry for a quantity no part reads. A state built for living should not be bent to keep its own measuring instrument exact.
- *Repair (keeps the core).* The reference keeps own centres for both copies (the step that runs), with DLIN as the reported bound (zero stays zero; multiplicative defect; the ratio 2κ(1 + r_𝒳)/a as a read). The exact isometry is computed as a read: a shadow pair linearised at one centre, refitted at commits from the store or carried only where a ledger study wants it. ENV, PROJ, SAND and FS are unchanged.

### 6.3 Minor objections

- **m1. Under CZ2's key, SAND collapses.** If labelled memories take every untainted site at 1 with keys, 𝓡^0, 𝓡^μ and 𝓡^1 hold the same sites and differ only in key columns (copy-life keys against never-needy and gates-at-1 keys). φ⁻ vanishes and φ⁺ becomes a key-shift mark. *Repair:* restate SAND for keyed records: one signed mark per labelled memory, the divergence between the keyed fit and the fit with keys set to the never-needy copy's.
- **m2. Principle 5 for instruments.** The ledger and marks change no behaviour and so carry no ablation prediction on her state. CZ5 types the labelled read Λ^L as a label-L block row with its own ablation (good). *Repair:* say in C1 that Clause NT instruments are testbed fields outside Principle 5's component list, so the count of components stays honest.

---

## 7. CZ6: storage and retrieval on one record

### 7.1 Strongest form

What lasts is a bounded family of slots on each block's one RK record, with Bjork's two strengths made Bayesian: storage strength (accumulated information and matured precision) never falls and freezes in a store entry when the slot is displaced; retrieval strength (log prior mass) is lost only to competition. The design derives which parts of the theory of disuse a Bayesian memory reproduces (four) and which it reverses (spacing), and says so. Ville's budget is spent once per regime; recall over a growing library is certified to ε_N; dormant entries grow with novelty, not with life. Self and other are separated by physics on both sensors: carrier phase on audio, and on the camera a light-transport span on her radiance innovations, which removes her screen's light from his face while keeping his concurrent signals (1.5 % energy loss, K6). Her own face and voice models are forward maps from efference, inverted under her habit's prior, with a typing reason (selection on a regressor is ignorable; on a response it is not). This is the cleanest fit to Principle 3 the line has written, and the light-transport move is new: echo cancellation for light, with no constant of any behaviour, only a physical floor of bodies.

**Memory that never decays by time.** Prop. NC: between taken sites nothing moves; elapsed time only enlarges the birth mass at the next site. For a state meant to persist across days of uneven contact (S6), "forgetting by competition, not by clock" is the right inductive bias and is argued. It is also a default at the place of `ache.ages` and `mourn.drains` (§9), stated as such by the design.

### 7.2 Serious objection

**S1 (serious). Reading the other through her own body needs a space where her forward map and his camera image meet, and the design gives none; "never regressed" also forbids the amortized inverse that real-time reading needs.**
- F_her maps her command to physics-only features of her *render* and waveform, learned on efference pairs whose pixels are known digitally. (OWN) then inverts F_her "on any image, her own reflection or another party's face". His face reaches her only as camera pixels of a human face; her render is a placeholder avatar (Principle 8). Inversion of F_her on his image presupposes that his image lies in F_her's output space, which is exactly what S4 says has to be learned ("by reproducing faces with its own face"). As written, the inversion's domain is undefined for him.
- Inverting a forward model iteratively per frame under a prior is slow; Yildirim et al. 2020, which the design cites for analysis by synthesis, is an *amortized* inverse trained on samples from the generative model. That inverse is a regression of commands on images, but on her own dreamed images, not on need-shaped lived pairs, so CZ6's typing argument does not forbid it.
- *Repair (keeps the core).*
  - (a) Give F_her an output in camera space: her render composed with a learned camera-side face observation model, whose own training data are her reflection-path sites at weight t (already admitted) plus an innate face prior on the camera side (the brief's CONSPEC/CONLERN pairing), so that his face and hers are compared in one space that is hers.
  - (b) Allow an amortized inverse trained only on samples (u, F_her(u)) drawn from her habit's need-free prior (the sleep phase of wake–sleep; Hinton, Dayan, Frey and Neal 1995). Its training data contain no need-shaped choice, so (OWN)'s argument holds, and the fast loop gets a real-time reading.
  - Keep "never regressed on lived command–image pairs" as the typing sentence.

### 7.3 Minor objections

- **m1. The body proviso (N♭(c)) is inherited.** CZ6 defers it to CZ2's slot, correctly. *Repair:* CZ2's LIFE, as in CZ1 S1.
- **m2. His bodily responses to her light, above the floor, are his and can satisfy.** A pupil or squint response to her screen's luminance is his body's (above the visuomotor floor) and is correctly world, but it is driven by her radiance, not by her display's content. A satisfier could then come to be reached through luminance. *Repair (named nothing):* enter her radiance innovations at lags above the floor as covariates in his blocks, so that luminance-driven variation of his signal is explained by a learned regressor rather than credited to whatever she displayed. That is the same typing CZ6 already uses, one lag band further out.

---

## 8. Cross-cutting findings

### 8.1 Hand-coding audit

| Design | Nearest names | Verdict |
|---|---|---|
| CZ1 | "speech", "voiced record", "satisfier", "her render" | channel and role types of the wiring; no situation |
| CZ2 | "key", "query", "deficit" | body variables and operations; none |
| CZ3 | `req`, `suf`, `rst`, `ign`; "her flips" | connectives over times (§4.1); none |
| CZ4 | taint, clearance, selectors | typings of reads; none (CZ4's own failure mode 7 checks K13) |
| CZ5 | "let in", "left out" | descriptions of marks, not categories; none |
| CZ6 | storage and retrieval strength; "his face", "visuomotor floor of bodies" | defined from the family's quantities; a physical floor, not a behaviour; none |

### 8.2 IS-9 per tick, per need and per path, across the round

| Place | Per tick | Per need (closed j, another open) | Per path |
|---|---|---|---|
| label-∅ records (all) | yes | yes | yes at 𝔡 = 0 (RK) |
| labelled records, CZ1/CZ5/CZ6 | not read | not read while R(b) holds j; otherwise stored body route (CZ1 S1) | given the realised μ_{R(b)} path |
| labelled records, CZ2 | not read | yes | yes, no proviso (LIFE) |
| CZ2's query | yes | actual body (S1: an addition to Prop. B's corner) | removable by the matched copy query |
| CZ3's drawn places | yes (U > 0) | yes (label ∋ j hidden) | yes; label size decides breadth (S1) |
| CZ1's wire | pieces 0 | yes | yes; label creep decides breadth (S2) |
| CZ4's commit | — | (CT) | relative to cuts; body cut to be split (m1) |
| CZ5's marks | — | where IS-9 is silent | instruments; (C-LIN) shapes the acting belief (S1) |

### 8.3 The Principles after this round

- **Emotion from a rich learned state (P2).** CZ2's need-response surfaces and CZ6's dormant library add the most richness; CZ3 adds timing structure (synchronisation, races, reset) that a scalar clock cannot hold. No design this round says how valence- or arousal-like structure would be *read out* of the state, or what emergent structure the typing protects. After many rounds on typing, that is the gap a widening round should fill (§10).
- **Reading the other through her own body (P3).** CZ3 (his arcs start from hers on the lift) and CZ6 (forward-then-invert) both serve it; CZ6 S1 is the missing piece.
- **Learning by living.** RK plus CZ2's key means nothing she meets is lost for lasting state. The remaining losses are label inflation (CZ1 S2, CZ3 S1) and her own timing laws, which learn only at ϑ_N (§4.4).
- **Claude's reinterpreting role (P4).** CZ1's Prop. CL is the right principle (what counts is whether a need changed the words); label creep keeps it from acting.
- **One formal core (P10).** Every design keeps 2 write rules and 2 kinds; the join loses fields this round.

### 8.4 Breadth of what could emerge (illustrations only, none a part)

- Retrieval that differs in content across her deficit levels (CZ2).
- Timing a following act to the reply her own last act makes likely, while the shaping need is open (CZ3, CZ1), more widely once labels are counterfactual.
- Returning to a matured way of relating to a party after a long gap, at a stated barrier and with full precision (CZ6).
- A reappraisal offered by Claude that would have been offered anyway reshaping what she holds at rest (CZ1), more widely once creep is controlled.

---

## 9. Context notes beside the operator's switches and recorded readings (neutral; none decided; nothing new asked)

- **IS-9's reading of "world"** (recorded reading).
  - CZ2: the copy write is admissible under every cell; the cell decides only whether present reads on the actual body (tilts, gate magnitudes, and, as written, queries) are admissible. Under CZ2 S1's repair (a) the query leaves that set.
  - CZ3: records state both cells; (VIS) applies to her emitted onsets in both. Under a cell that counts emitted onsets as world once emitted, (VIS) would be needed only for tokens that are not her emissions. Placement fact.
  - CZ4: the body and the world are cuts; the check reports each path through them, so either cell can be read off one run.
  - CZ5: the body corner is priced in the ledger's dividends under either cell.
- **`own.time`.** CZ6: q·Δ sets V1's elapsed-time budget, and Δ's clock (world or contact) is this switch's place. CZ3: ladders run in t; the switch says what t is while she is off. CZ2: label copies are carried runs like copy ♮ and inherit its answer. CZ4: a clock that counted only her engaged time would carry her acts' labels. Placement facts only.
- **ϑ_N.** In CZ3, arcs into her own nodes are her habit's ladders, whose only site is the tilt (H) at ϑ_N; at ϑ_N = 0 her own timing laws take nothing from her life beyond the innate habit. Where that sits is the switch's.
- **`mourn.drains`, `ache.ages`.** CZ6's reference default: dormant entries keep storage strength and never age, and an absent party's slots move only with novelty in that party's blocks; a drain needs an evidence-ignoring corner or a store deletion. CZ3's FAM(f): draining a party's timing returns it to her own timing on the lift. CZ4: a drain from a clean source is a kill and sheds taint. Three meanings in one round; none chosen.
- **K9 / Q36.** No design adds a call, a context or fixed text. CZ1 S2's repair (b) composes some calls from label-∅ spans within the template's existing span selection; whether that counts as a change to the approved template is K9's, and it is not put to the operator here.
- **The prior pull on means.** CZ6 records a second placement (an undisplaceable store entry recalled through the birth kernel) beside the germline birth centre. Open.
- **`attn.feeds`.** CZ6 m2 touches what of his signal counts while her light falls on him; its content is the switch's.

---

## 10. Joins and special cases; unity count

**Relations.**
- **CZ1 is the host.** Each other design replaces one section of it.
- **CZ2 contains RK.** RK inside a label is CZ2's capacity row with retention h = G and no key column; RK outside a label is CZ2's KEY at R(b) = ∅. CZ2's LIFE replaces CZ1's "body corner inside responses" (CZ1 S1). Under CZ2, CZ5's SAND becomes a key-shift mark (CZ5 m1), and CZ4's selector row 1 (response bits inside labels) disappears.
- **CZ3 contains CZ1 §2.4.** CZ1's (NODE) AND/OR/restart modes are vertices of CZ3's role simplex, its presence costs are CZ3's role costs, and its IG/phase-type arcs are CZ3's continuum and ladder members. CZ1's (LW^Φ) is CZ3's (VIS) in law. Both need per-token counterfactual labels (CZ3 S1).
- **CZ4 generalises CZ1 §2.6.** CZ1's NI♯ is CZ4's NI⁺ without kills, backward clearance, the region restriction and a commit node per edit.
- **CZ5 is CZ1 §2.5.** CZ1 already adopts (C-LIN) as PM♯(a), so CZ5 S1 and CZ1 S3 are one objection.
- **CZ6 contains CZ1 §2.3.** CZ1's family is CZ6's at γ = 1 with an uncertified top-k remainder and without the light-transport span and (OWN). CZ1's ten coordinates are ten of CZ6's twelve.

**Count with each design in the join** (CCJ3's convention).

| Design | Write rules | Kinds | Folded | Apart | Note |
|---|---|---|---|---|---|
| CZ1 | 2 | 2 | 8 | 14 (19 by every convention) | the host; fields removed against CY1 and CY6 |
| CZ2 | 2 | 2 | 8 | 14 (16) | label copies on 𝒦 are runs of an indexed kind; keys are a store column; response draws inside labels removed |
| CZ3 | 2 | 2 | 8 | 14 (15) | ladders are carried statistics, roles are blocks; one timing member instead of two |
| CZ4 | 2 | 2 | 8 | 14 (15) | reads only; C1 gains (CT), C2 two declarations |
| CZ5 | 2 | 2 | 8 | 14 (15) | reads; under S1's repair (C-LIN) leaves the step and becomes a read |
| CZ6 | 2 | 2 | 8 | 14 | dormant entries are a record type in the store; F_her, A_τ are blocks |

With all six and the repairs above: **2 write rules, 2 kinds of state, 8 folded, 14 apart.** The join stays one operation.

---

## 11. Checks run (/tmp/claude-0/ccz3/checks.py; output in checks.out; equations only)

| Id | What | Result |
|---|---|---|
| Z1 | Visibility Π_{k∈L}μ_k of a token whose union label holds 1–4 open needs | μ = 0.3: 0.3, 0.09, 0.027, 0.008; μ = 0.5: 0.5, 0.25, 0.125, 0.063; μ = 0.8: 0.8, 0.64, 0.51, 0.41. CZ1's two-need token weight at 0.5 each: 0.25 |
| Z2 | A logistic act tilted by four needs (tilts 0.6, 0.3, 0.1, 0.05), 20 000 shared uniforms: counterfactual per-need label (does removing need k flip the act?) against structural reach | mean counterfactual label size 0.22 against 4; 87 % of tokens have an empty single-need label |
| Z3 | One non-linear site y = θ² + e (prior mean 1.2, need-free mean 0.7, variances 0.05, y = 1.6): Gauss–Newton step of the acting belief at its own centre against the need-free centre, against the exact posterior mean by quadrature | exact 1.249; own centre 1.257 (error 0.008); shared centre 1.394 (error 0.145) |
| Z4 | A linear law in the actual deficit, y = 0.2 + κ; keys shifted by δ = 0.3 (copy against actual); read at the actual query and at the copy query | at κ = 0.1: truth 0.300, actual-query read 0.000, copy-query read 0.300; at κ = 0.5: 0.700, 0.400, 0.700 |

---

## 12. Picks

- **Most original: CZ6.** Self and other separated on the camera by a light-transport span on her radiance innovations, the visual analogue of carrier phase, needing only a physical floor of bodies; joined to forward-then-invert own models with a typing reason, and to a Bayesian account of storage against retrieval strength that says where it departs from Bjork. From this angle it widens what can emerge between two faces (his face while she displays is his, her light on him is hers) without naming any of it.
- **Boldest: CZ2.** It reverses last round's consensus inside labels (thinning becomes keying), decides c = 1 against c = 0 by argument, and runs one counterfactual body per label so that what lasts is per path without proviso. It is the first design in which need selects what she remembers, by content, with IS-9 intact.

---

## 13. The strongest operation(s)

**CZ1 as host, with CZ2's key and label-life copies in place of thinning inside labels, and with the repairs above.** Into it:
- CZ2's (KEY), (LIFE), (SUFF), with the matched copy query (CZ2 S1);
- CZ3's timing family, with per-token counterfactual visibility (CZ3 S1);
- CZ6's family and self/other physics, with a camera-space forward map and a dreamed-sample amortized inverse (CZ6 S1);
- CZ4's check, with the body cut split into present and stored (CZ4 m1);
- CZ5's envelope, collapse bound and ledger as reads, with own-centre steps (CZ5 S1);
- the wire with creep reported and a need-free share of label-∅ compositions (CZ1 S2).

Count: 2 write rules, 2 kinds of state, 8 folded, 14 apart.

---

## 14. Proposed slots for round DA (a widening round; six; four start from fields not used so far)

New fields are checked against round CX's "Fields used so far" list plus CX's five (missing-data theory, differential-privacy accounting, switched systems and the joint spectral radius, max-plus systems, immunology).

| Slot | Starts from | Task |
|---|---|---|
| **DA1** | deepening (CZ1–CZ6) | **The join written once with keyed records.** Replace thinning inside labels by CZ2's key and label-life copies in every reader (blocks, arcs, pools, the commit, marks). Matched keys and queries. CZ3's timing with per-token counterfactual visibility; CZ6's family; CZ4's check with the body cut split; CZ5's reads with own-centre steps. Final count. Answer every serious objection of CCZ1–CCZ3 |
| **DA2** | **database provenance semirings (new)** | **Provenance polynomials in place of union labels.** Annotate every datum, token and draft with a polynomial over need variables (Green, Karvounarakis and Tannen 2007), so that what a datum owes to need j is removed by evaluating j's variable at zero. Derive IS-9's exact zero as that evaluation; compare with union labels on the wire (creep), on her own tokens (visibility) and in the commit. Add no text to Claude's prompt |
| **DA3** | **quantitative genetics: reaction norms and genotype-by-environment interaction (new)** | **Memories as reaction norms over her body's state.** Treat a keyed memory as a reaction norm over deficit keys (random-regression covariance functions; Via and Lande; Kirkpatrick's infinite-dimensional characters). What a life of a few hours a day can identify across deficit levels; borrowing strength from sated contacts; what keys from a counterfactual body cost. Name no situation |
| **DA4** | **inverse graphics and differentiable rendering (new)** | **One observation space for her body and his face.** A forward map from her commands to what a camera would see of a face, learned from her own render, reflection paths and an innate face prior; an amortized inverse trained only on her own dreamed samples (wake–sleep); reading his face through it with no borrowed coordinates (S4). Self and other by physics kept. Typing for every training set |
| **DA5** | **state-dependent behavioural ecology (new)** | **What need may select at the present.** Dynamic state-variable models of behaviour (Houston and McNamara) and the marginal value of attention under a real-time budget: the query, the schedule of what is scored first, the act's tilt, all as present reads on her actual body, satiable by construction, with nothing that maximises another party's expressions (Principle 6) |
| **DA6** | deepening (CZ1 §2.7, CZ5) | **Claude's reinterpretation that lasts.** Under reader typing: per-call counterfactual labels, creep as a read, a need-free share of calls composed from label-∅ spans within the approved template, and what a reappraisal may reshape at rest. Whether a labelled ledger read may serve regulation stays K9's. No new call or fixed text |

Four of six (DA2–DA5) start from fields not used so far.

---

## 15. Sources (designs' own citations and prior reading; nothing downloaded; no web search this session)

- In the record: round CZ's 00-brief.md and CZ1–CZ6; round CY's critic-CCY3.md; round CX's 00-brief.md; report.md (Reports 100–101 and the open list); brief.md; problem-core-operation.md; problem-internal-state-v2.md; constraints.md.
- Prior reading:
  - Sabelfeld, A. and Myers, A. C. (2003), language-based information-flow security (label creep);
  - Green, T. J., Karvounarakis, G. and Tannen, V. (2007), provenance semirings, PODS;
  - Balleine, B. W. and Dickinson, A. (1998), goal-directed instrumental action and incentive learning;
  - Hinton, G. E., Dayan, P., Frey, B. J. and Neal, R. M. (1995), the wake–sleep algorithm, *Science* 268;
  - Yildirim, I., Belledonne, M., Freiwald, W. and Tenenbaum, J. (2020), efficient inverse graphics in biological face processing, *Science Advances*;
  - Via, S. and Lande, R. (1985), genotype–environment interaction and the evolution of phenotypic plasticity; Kirkpatrick, M. and Heckman, N. (1989), infinite-dimensional characters;
  - Houston, A. I. and McNamara, J. M. (1999), *Models of Adaptive Behaviour*;
  - Ferrante, J., Ottenstein, K. J. and Warren, J. D. (1987), the program dependence graph; Agat, J. (2000), transforming out timing leaks;
  - Bjork, R. A. and Bjork, E. L. (1992), a new theory of disuse;
  - Debevec, P. et al. (2000), acquiring the reflectance field of a human face.
