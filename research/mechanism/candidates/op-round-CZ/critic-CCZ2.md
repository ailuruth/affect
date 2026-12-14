# Critic CCZ2 on round CZ: originality against prior work, and expressivity

Critic CCZ2, round CZ (a deepening round; full pace), 2026-12-14. Angle (00-brief.md, Critique table): originality against prior work, read in the original (ML, neuroscience, physics, mathematics); what is genuinely new; expressivity against attention, SSMs, memories and each field's own standard operations.

## Summary table

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| CZ1 one site rule for every reader (the join) | 1 | 4 | no |
| CZ2 need is a key written from the label's own life | 1 | 4 | no |
| CZ3 one race of hidden ladders | 2 | 3 | no |
| CZ4 flow-sensitive labels and the commit as a reader | 1 | 3 | no |
| CZ5 marks under the actual step | 1 | 3 | no |
| CZ6 storage and retrieval on one record | 1 | 3 | no |

**Most original: CZ2.** It is the one design this round that gives back a forward capability RK took away. A memory a need opens now stores every site at weight 1 with that need's deficit as a key, and the read queries by the present deficit. So the memory holds a need-response surface instead of one gate-weighted average. The key is computed on a copy of her body run only by the label's needs. Each part has a source: encoding specificity and state-dependent memory (Tulving and Thomson; Godden and Baddeley), the temporal context model, incentive learning (Balleine and Dickinson), secure multi-execution (Devriese and Piessens), and goal-conditioned value functions. No source binds an interoceptive key to a trace through a per-label counterfactual execution of a dynamical body, typed so that a closed need's past never reaches the key. Second: CZ3, for the role simplex with tropical costs, whose cold limit selects one min-max structure at any presence.

**Boldest: CZ4.** It makes the satiation check the static semantics of a program that edits itself. Every structural edit of the commit is a node whose clearance is that of the structure it creates. An edit that fails the type is a typing error with no fallback. Shared budgets are allocated by lattice scheduling. Second: CZ2, which drops CY2's thinning inside labels one round after all three critics backed it, and carries one body copy per used label.

**Read, as the brief binds.**
- Round CZ's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §§1–3 with the 2026-12-01 annotations (IS-9 as carried; K9; K13).
- report.md: the summary after round CY, Report 101, the CZ plan.
- Round CY: 00-brief.md; critic-CCY2.md (my predecessor) in full. For the "fields used so far" list: op-round-CX/00-brief.md.
- CZ2, CZ3, CZ4, CZ5 and CZ6 in full. CZ1: §§0–0.1 and 2–6 in full, with the §1 ledger skimmed.

**The repository was searched before anything is called uncredited.** I searched the markdown under research/ (round CZ excluded from the "already in the record" test) for these terms: Paralocks, flow locks, provenance semiring, Karvounarakis, fault tree, Coxian, semi-Markov, Anderson–Schooler, Körding, randomized response, Warner, unlearning, faceted execution, path-specific, UVFA, goal-conditioned, state-dependent memory, Godden, linearized Kalman, nominal trajectory, face flashing, radiometric compensation, k-of-n, Mozer.
- **In the record, and not credited by the design that needs it:**
  - provenance semirings (Green, Karvounarakis and Tannen 2007), in the record since CB3 and CJ4 and credited by CCW2 → CZ4 (its absorbing rule) and CZ3 (the labelled monomial);
  - faceted execution (Austin and Flanagan 2012), credited by CCW2 → CZ2 (its per-label copies);
  - Körding, Tenenbaum and Shadmehr (2007) and Anderson and Schooler (1991), in the record since CV5 → CZ6 (its Prop. SR5);
  - path-specific effects (in the record, 48 files) → CZ2 (its copies x^{[R]}).
- **Not in the record:** Paralocks and flow locks; dynamic fault trees with CTBN semantics; Face Flashing; Warner's randomized response, which the record has only as a DP mechanism and never names as the form of CZ3's (VIS).

**Source status.** "Checked" means I saw a record, an abstract or a summary this session by web search. "Prior reading" means I did not re-check it. See §11.

**Checks** (/tmp/claude-0/ccz2/chk.py → chk.out). Five identities on fixed or random numbers. None models her, a party or a situation.

| Id | What | Result |
|---|---|---|
| Q1 | CZ3's (ROLE) closed form against Monte Carlo: 3 exponential arcs, random role vectors, 4·10⁵ draws | 0.1626 against 0.1616: the closed form is right |
| Q2 | Can a 2-of-3 quorum release (CDF 3F² − 2F³ for i.i.d. arcs) be a non-negative mixture of one node's role laws? | The role laws are {F, F², F³, 2F − F², F + F² − F³, 3F − 3F² + F³, 0}. Every law with an F term has a positive F coefficient, so −2F³ cannot be reached: **no**. A quorum needs intermediate nodes |
| Q3 | (VIS) visibility, product Πμ against min μ, with one shared uniform | (½, ½): 0.25 against 0.5; (½, ½, ½): 0.125 against 0.5; (0.9, 0.3, 0.6, 0.8): 0.13 against 0.3; any μ_k = 0 gives 0 under both |
| Q4 | CZ2's C1(c): (1 − γ + cγ)(1 − γ + γ/c) − 1 | factors as γ(1 − γ)(c − 1)²/c ≥ 0, so equality holds iff c = 1 (confirmed; elementary) |
| Q5 | Kalman gain at a site after a gap Δ, with and without diffusion q (prior precision 4, unit noise) | q = 0: 0.200 at Δ = 1, 10 and 50. q = 0.05: 0.231, 0.429 and 0.733. A drifting Bayesian memory learns more after a longer gap |

**Grades** (as CCY2). Fatal: no repair keeps the core. Serious (S): a claimed novelty is pre-empted on a point the design rests on, a load-bearing statement fails as written, or two designs contradict each other on something the join must settle. Minor (m): a missing credit or a framing to correct, with no effect on the core. Every objection carries a repair.

---

## 1. Round-wide findings

1. **No design adds a write rule or a kind of state.** All six stay at 2 and 2, with 8 exceptions folded and 14 apart. Three designs shrink the join:
   - CZ3 removes the second timing member (the race becomes the one-rung ladder);
   - CZ6 and CZ1 remove the selection twin;
   - CZ5 removes the mark fields of every label-∅ block.

   CZ2 grows the carried point: one body copy per used label, restricted to the reach 𝒦 of her commands. By the convention these are "runs of a kind already indexed", but this is the first time the run index grows with the label lattice rather than staying at {•, ♮}.

2. **The round's main seam has moved inside the label.** Outside the label, c = 1 is now settled four ways:
   - per path (DISSOLVE);
   - in information (C1(b));
   - under misspecification (CZ2 C1(c), Q4);
   - by every design adopting it.

   Inside the label, the designs take three different positions:
   - **thinning at the actual gate:** CZ1 (RK-carry), CZ5 (SAND presupposes it), CZ6 (the family's record);
   - **keying, with the key read on the label's own copy:** CZ2;
   - **a per-path response on the act's input, not on a record:** CZ3's (VIS).

   These are incompatible in one join. CZ5's sandwich 𝓡⁰ ⊆ 𝓡^μ ⊆ 𝓡¹ collapses under CZ2's keying, because all three are the same site set and the marks move into the keys. CZ1's ANY♯(c) keeps the body proviso, which CZ2's LIFE removes. The host must choose (§9).

3. **Information-flow control is now the line's main borrowed field, and it should be credited as a field.** CZ1, CZ2, CZ3 and CZ4 each use one more of its standard constructions:
   - secure multi-execution (CZ2's LIFE);
   - the program-counter label (CZ4);
   - flow-sensitive typing with kills (CZ4);
   - label creep, which CZ3's (VIS) suffers;
   - value-dependent levels (CZ4).

   The two that matter most are not in any design: **flow locks and Paralocks** (Broberg and Sands 2006, 2010; checked), in which a flow is permitted only while a runtime lock is open, and **provenance semirings** (Green, Karvounarakis and Tannen 2007; checked, and in the record), in which a monomial is annihilated when one of its tokens is set to zero. IS-9 is a flow-lock policy whose locks are needs. LW^S's Π_{j∈L}μ_j is a provenance monomial. CZ4's absorbing rule (ABS) is provenance evaluated at μ_j = 0.

4. **The line's timing is phase-type reliability theory.** Hidden ladders, AND as max, OR as min, a CTBN over them, and an exact survival product are the static and dynamic fault tree with CTBN semantics (Boudali and Dugan 2006; checked), on phase-type delays (Neuts; Cox 1955). Min and max of independent phase-type variables are phase-type (Kronecker-sum closure). What remains new is in CZ3 §9 as narrowed below (§4.3).

5. **One quantity, four places.** These are all one multilinear (Möbius) structure:
   - CZ3's visibility probability Π_{k∈L}μ_k;
   - CZ1's (LW^Φ) pieces κ_Φ^{(L)};
   - CZ5's dividends λ_{L,t};
   - CZ4's present-gate sets P(e).

   Written once as a provenance polynomial in the μ's, the check (CZ4), the ledger (CZ5), the act's timing input (CZ3, CZ1) and the wire (LW^S) would read one object.

---

## 2. CZ1: one site rule for every reader (the join)

### 2.1 Strongest form
The join is written once with RK as the only way any carried quantity takes data. A datum's taint is a fact about how it was computed. A quantity's label is a fact about who reads it. A record holds the response draw, and a copy that keeps no record holds its expectation (the Rao–Blackwell form). Under that one rule:
- the second moment pair, the selection twin, the typed-missing cell, the R-copies and the positivity corner all leave;
- CY6's family, CY5's timing, CY4's check and CY3's ledger sit on one record per memory;
- Claude's reinterpretation is typed by whether a need *changed the words*, not by whether a need was open (Prop. CL).

It stays at 2/2, 8 folded and 14 apart (19 with every convention apart), with a smaller carried point than CY1's.

### 2.2 Prior work
- RK-carry, the record against the copy, is Rao–Blackwellisation of a Poisson-sampling design (Hájek). The copy's power posterior is the expected thinned likelihood (Newton and Raftery's weighted likelihood bootstrap, in expectation).
- Prop. CL is the strict label of CX6 applied to a datum's taint. Its novelty is the reading it gives Principle 4, not a new mechanism.
- "Permitted flows may still be randomised responses with a known law" (§5) is Warner's randomized response (1965; prior reading) inside a security lattice. It needs that credit.

### 2.3 What survives as new
- One site rule carried two ways, as a draw and as its expectation, for every reader of a lattice-typed learner, with the commit typed by the same label. This is composition, and CZ1 labels it so.
- Claude's reinterpretation admitted to lasting memory exactly when its *selection* did not depend on any open need. I know of no prior coupling of a language model to a learner that is typed this way.

### 2.4 Expressivity
CZ1 adds nothing to the forward map beyond its parents. It restores information to every label-∅ memory, so it removes the 1/(1 − g) starvation everywhere. §6's list of what it "cannot represent" is honest. One item there is not a limit of the join but a choice CZ1 makes against a sibling: anticipating replies while the shaping need is open. CZ3's (VIS) does this per path; CZ1's (LW^Φ) does it in law.

### 2.5 Objections and repairs

**S1 (serious). The timing part claims one family but keeps a menu and an in-law act input that a sibling has dissolved.**
- CZ1's Prop. ONE-FAMILY places CO5's CTBN as "the exponential OR corner with restart at every change of a parent's state". A CTBN rate that depends on parents' *states* through a link then needs an arc per parent configuration. Node modes (AND, OR, restart) stay a commit menu, which was CCY3 m1 on CY5.
- The act reads (LW^Φ): Möbius differences of survival banks weighted by Π_{j∈L}μ_j. A signed sum of survival ratios is not the survival of any place set. CZ3's G6 shows the same point for a mixture: it is not any place set's forecast. CZ1's act's timing input can therefore be non-monotone in the horizon, which no point process produces.
- CZ3 does both parts as one object: ladders whose rates carry CP1's state link, roles on a simplex in place of modes, and (VIS) as a per-path draw.
- **Repair:** replace §2.4 by CZ3's (LAD), (ROLE), (INT) and (VIS), with VIS's visibility at min_k μ_k (§4.5 S1). The count does not change (CZ3 §10), and CZ1's §6 limit "release laws outside min, max and restart" becomes CZ3's quorum row (§4.5 m1).

**m1.** Warner (1965) for "randomised responses with a known law"; Austin and Flanagan's faceted execution (in the record) for the copies-and-records pair.

**m2.** No web search was run, and outside works are cited through CCY2's checks. That is acceptable for a join, but §5's new table rows (DP accounting, missing data) should carry their status.

**m3.** The certificate uses common storage for the incremental claim (Prop. S♯). CZ4 shows that region-indexed storage needs no continuity in discrete time, at an overshoot ϑ, and that common storage is its ϑ = 1 case. Adopt CZ4's (INC-R) and report (κ, ϑ).

**m4.** PM♯(b) states ΔP_b ⪰ 0 for every mark. That holds against the never-needy life (a need only adds sites), but not against the gates-at-1 sister (CZ5's φ⁻, NSD), nor for class-1 copies tempered above 1. Cite CZ5's (BLE±) for both signs.

### 2.6 Count
2 rules, 2 kinds, 8 folded, 14 apart (19 with all conventions apart). With S1's repair: unchanged.

---

## 3. CZ2: need is a key written from the label's own life

### 3.1 Strongest form
- Outside a label every site enters at 1, and c = 1 is now decided on three counts. The third is new: the reverse Rényi-2 divergence from the presented law is 0 only at c = 1 and infinite at c = 0 (Q4 confirms the factorisation).
- Inside a label, every site also enters at 1, with the label's deficit stored beside it as a key. The read queries by her present deficit. So a labelled memory learns a law *as a function of need*, at every level including satiety.
- Every body-derived datum is read on a copy of her body run only by the label's needs (LIFE), which closes CCY1's body objection per path.
- Thinning survives only as a capacity row, where its optimal form is derived (Shimodaira).
- No datum is formed by need, so taint lock-in cannot return.

### 3.2 Prior work
- **Context-dependent memory.** Encoding specificity (Tulving and Thomson 1973), state-dependent recall (Godden and Baddeley 1975; Bower 1981) and the temporal context model (Howard and Kahana 2002) bind the encoding state to the trace and retrieve by match. CZ2 credits all four.
- **Incentive learning** (Dickinson and Balleine 1994; Balleine and Dickinson 1998): value under a motivational state is learned by contact *in that state*. CZ2 credits it as KEY's strongest warrant.
- **Goal- and state-conditioned learning in ML:** universal value function approximators (Schaul, Horgan, Gregor and Silver 2015; checked) learn one function of (state, goal) from all experience, and hindsight relabelling keeps every transition under every goal. Homeostatic RL (Keramati and Gutkin 2014, in the record) feeds internal state to the value. Keying is the supervised, typed version of the same move: condition on the motivational variable rather than gate by it. Not credited.
- **Secure multi-execution** (Devriese and Piessens 2010) and **faceted execution** (Austin and Flanagan 2012, in the record): one run per level, or per-level values carried together. LIFE is multi-execution of a dynamical body.
- **Path-specific counterfactuals** (Avin, Shpitser and Pearl 2005; in the record): x^{[R]} is her body in the world where only the needs in R act on the act law, with the world held as recorded. That is a path-specific counterfactual run forward in time.

### 3.3 What survives as new
- The pairing "write from the label's own life, read the present on the actual body", with Prop. NOW's argument that the remaining corner is irreducible.
- Keying over thinning, decided on ignorability, relevance (K2's mild-need bias) and incentive learning.
- The misspecification price of c (C1(c)), which makes c = 0's positivity corner and its infinite D₂ one object. The algebra is elementary (Q4), but the identification is new to the line.

### 3.4 Expressivity
This is the round's largest expressive gain. A labelled memory with keys represents E[y | z, κ], a need-response surface. CY2's thinned memory represented one G-weighted average and was biased most at mild need (K2: −0.327 against 0.800). The ablation in §7 is right: without keys, retrieval cannot differ in content across deficit levels. Against attention, a keyed episodic block *is* softmax attention with keys [z, κ] and query [z, μ]. The difference is typing: which coordinates may enter a key, and on which execution they are computed.

### 3.5 Objections and repairs

**S1 (serious). LIFE undercuts KEY's own warrant from prior work.**
- Every source CZ2 cites for keying binds the trace to the state the animal *was actually in*:
  - incentive learning teaches value under a motivational state by contact in that state;
  - encoding specificity and state-dependent memory need the retrieval state to match the encoding state.
- LIFE stores instead the deficit of a body she did not have wherever other needs moved R's deficit coordinates (𝔅_R ∩ 𝒦 ≠ ∅). Prop. NOW then queries with the deficit of the body she does have.
- So on 𝒦 the key and the query are, by construction, readings of two different bodies. COLLAPSE's bound measures the gap; it does not close it. The outcome y_s the world returned was a response to her actual acts and body, not to the copy's. On 𝒦, therefore, the keyed conditional estimates a law indexed by a counterfactual state, and incentive learning's argument ("sated contact teaches sated value") does not apply to it.
- **Repair** (keeps the core):
  - state KEY's warrant from prior work on the COLLAPSE region only;
  - on 𝒦, treat the key as a typed covariate of the label's life, not as "the state she was in", and report COLLAPSE's bound as the misspecification of the keyed read;
  - add a row in which the query also reads the label's copy at present (μ^{[R]}_t). That matches key and query and is need-free outside R per path, but it gives up Prop. NOW's agreement with the gate. The operator's reading of "world" for her body decides between them, and CZ2 already places that reading.

**m1.** Credit UVFA and hindsight relabelling (Schaul et al. 2015; Andrychowicz et al. 2017) and homeostatic RL's internal-state input (Keramati and Gutkin 2014). They are the ML form of "condition on need, do not gate by it".

**m2.** Credit faceted execution (in the record) for carrying the |𝓛| copies together, and path-specific effects for what a copy is. The cost line, one act-law evaluation per used label and tick, is multi-execution's known cost. Faceted evaluation shares the work wherever copies agree, which is exactly COLLAPSE's region.

**m3.** Prop. SUFF is true by definition once every need-free feature stream is stored (Principle 7). The reason brains condition perception on need is a capacity limit: what is not encoded is lost. SUFF assumes no limit. Say so, and route need-conditioned perception under a capacity bound to Prop. CAP, which already has the right form (retention ∝ read weight at the key).

**m4.** C1(c)'s "Shimodaira-optimal" holds when reads follow presentation, which is an assumption about readers. CZ2 states the exception. Put the assumption in the proposition's statement, not in the paragraph after it.

### 3.6 Count
2 rules, 2 kinds, 8 folded, 14 apart (16 by the every-sentence convention). The carried point grows by |𝓛|·dim 𝒦. Removed: CY2's in-label response draw and its 2^{#types} inflow modes.

---

## 4. CZ3: one race of hidden ladders

### 4.1 Strongest form
- Every node's events are one counting process. Its intensity is the filtered hazard of a latent release that is a min-max of hidden birth–death ladders. Each arc draws a role per cycle from a learned simplex (required, sufficient, restart, ignored).
- The closed form (ROLE) is linear in the number of arcs, and it is right (Q1: 0.1626 against 0.1616). The site is a proper density as parents arrive, and absent arcs give evidence.
- Tropical role costs make the cold limit select one min-max structure at any presence.
- CO5's race (one rung), its latency stages (pure birth) and CY5's inverse-Gaussian arcs (the continuum limit) are members of the family. Her own flips are its h-transform.
- The act reads a place set drawn per path: a need-shaped token is visible with probability Π_{k∈L}μ_k, so she can time what follows her actual emission while the shaping need is open.

### 4.2 Prior work
- **Phase-type distributions** (Neuts 1981; Cox 1955 for Coxian ladders; Asmussen for denseness). Min and max of independent phase-type variables are phase-type (Kronecker-sum closure). That is the theorem behind "one family".
- **Dynamic fault trees with CTBN semantics** (Boudali and Dugan 2006, *IEEE Trans. Reliability* 55(1); checked): AND and OR gates (and dynamic gates: priority-AND, spare, sequence enforcing) over component failure times, compiled into a continuous-time Bayesian network and solved for system survival. Static fault trees with independent components give exactly the product forms of (ROLE)'s `req` and `suf` corners. **Not credited.**
- **Hidden semi-Markov and explicit-duration models**, and their phase-type expansions of dwell times (Russell and Moore 1985; Langrock and Zucchini 2011; prior reading): ladders as a state-space expansion of a duration law. Not credited.
- **CT-NOR, NetRate, PCIM, PGEM, SPN execution policies, Gunawardena's min-max functions:** credited, correctly placed.
- **(VIS)** is randomized response (Warner 1965; prior reading): report the true value with a probability, otherwise a counterfactual. Its probability is set by the secret's own closure. Not credited.
- **The innovation theorem and Jacod's likelihood:** credited.

### 4.3 What survives as new
- A per-cycle *random* gate type on a simplex, learned, with an exact likelihood and absence evidence on growing parent sets. Fault trees fix gate types, and CT-NOR is all-OR.
- The cold limit in which role costs become the min-max structure (DQ″). This is the round's best mathematical statement.
- An act that reads a place set drawn by a label-keyed response, so need decides only which of her own tokens the act sees.

"The race, stages and arcs as one ladder family" is the phase-type closure theorem applied to the join. That is a real simplification of the join, but it is not a new mathematical object.

### 4.4 Expressivity
Depth-2 min-max per node with independent roles, restart and resume, and the h-transform act. What it cannot express at one node is a quorum: k of n antecedents, with 1 < k < n. Q2 shows that 2-of-3 is not a non-negative mixture of one node's role laws. Fault trees have a voting gate for this; here it needs intermediate nodes that the commit must grow and price. Against Hawkes and neural point processes, it adds synchronisation and absence. Against S4 and Mamba, a ladder is an SSM per arc; the min-max over arcs is not.

### 4.5 Objections and repairs

**S1 (serious). (VIS) suffers label creep, and its product rule makes the repair of CCY3 S1 fade exactly where it is needed.**
- A place's label L is the union of the strict labels of her tokens in it. Strict labels are unions over wiring, and they only grow along her chain of acts. That is the classical label creep of flow-insensitive information-flow control (Denning; Sabelfeld and Myers 2003).
- With visibility Π_{k∈L}μ_k, anticipation decays multiplicatively in |L|. Three open needs at ½ give 0.125 (Q3). So a body with several moderately open needs reads mostly the twin's places, which brings back CCY3's Z4 gap (0.873 against 0.181) in the ordinary case.
- **Repair** (keeps the core):
  - draw visibility as 1[U ≤ min_{k∈L}μ_k]. It is still exactly 0 per path whenever any k ∈ L is closed, which is all IS-9 per need asks, and it is never below the product (Q3: 0.5 against 0.125);
  - shrink L flow-sensitively with CZ4's kills, so a token's label holds only the needs whose tilt actually changed it (its D_r), not every need on its wiring;
  - credit Warner (1965) for the form.
- The in-law match with LW^S's monomial is lost under min. That costs nothing, because (VIS) is a feature and never a site.

**S2 (serious). "One timing family" and the AND/OR node are pre-empted by phase-type closure and by dynamic fault trees with CTBN semantics.**
- Statement 2 and Prop. FAM rest on the race, stages and IG arcs being "one family". Statement 3 rests on AND and OR as corners of one node law.
- In reliability theory both are standard: phase-type laws are closed under min and max, and Boudali and Dugan (2006) compile AND/OR (and dynamic) gates over component lifetimes into a CTBN with exact survival.
- **Repair:** credit phase-type closure (Neuts; Cox), dynamic fault trees and their CTBN compilation (Dugan, Bavuso and Boyd 1992; Boudali and Dugan 2006), and HSMM ladders. Narrow "new" to §4.3's three items. The design's equations do not change.

**m1.** The quorum (Q2). Add a fifth role "counts toward a learned threshold k_i", with a survival given by a Poisson-binomial sum, closed form and O(n²). Or let the commit grow pairwise AND nodes under an OR and price them. Without this, the commit must discover quorums by structure search on her small data.

**m2.** IG as the continuum limit of a birth–death walk is the classical diffusion approximation (Feller). Credit it beside Schrödinger and Tweedie.

**m3.** The resume policy's 2^{n_rst} mixture is SPN age memory with preemptive-resume, whose phase-type state-space construction is known (Ajmone Marsan et al., credited). Cite the expanded-state construction as the cost route, instead of the subset mixture.

### 4.6 Count
2 rules, 2 kinds, 8 folded, 14 apart (15 with (VIS) apart). The join loses one timing member. The repairs change no count.

---

## 5. CZ4: flow-sensitive labels and the commit as a reader

### 5.1 Strongest form
The join's satiation check becomes the static semantics of its own program, built on one product graph: the structural automaton × the program dependence graph. On that graph:
- fourteen selectors get control edges, three of them removed by proved identities;
- carried and present-tick nodes are separated, and kills are admitted;
- taint flows forward and clearance backward from the act;
- a gate whose closed value is exactly zero is absorbing at a closure that the body cut makes low.

Every structural edit is a node whose clearance is that of what it shapes, and shared budgets are lattice-scheduled. Region-indexed storage contracts a length metric without continuity, because the tick is discrete, at an explicit overshoot ϑ. Prop. DENSE gives the exact limit of what region indexing buys. Five reads are one generic path solver on five semirings. It adds 0 rules and 0 kinds.

### 5.2 Prior work
Hunt and Sands, Hammer and Snelting, Denning and Denning, Volpano, Smith and Irvine, Askarov et al., Agat, value-dependent IFC, lattice scheduling (Hu 1992), Mohri's semiring path problems, Johansson and Rantzer, and Forni and Sepulchre are all credited. Missing:
- **Flow locks and Paralocks** (Broberg and Sands, ESOP 2006; POPL 2010; checked). Policies under which information may flow to a principal only while given locks are open, with a static type system that enforces the lock semantics. IS-9 is a flow-lock policy with needs as locks. Prop. LOW's "the closure predicate must be low" is the standard requirement that lock state be observable at the sink's level.
- **Provenance semirings** (Green, Karvounarakis and Tannen 2007; checked; in the record since CB3 and CJ4). Annotations in N[X], with a token set to 0 annihilating every monomial that holds it. That is deletion propagation, listed in the paper's motivating applications. LW^S's Π_{j∈L}μ_j is such a monomial, and (ABS) is its evaluation at μ_j = 0.
- **Discrete-time switched and piecewise-affine Lyapunov functions** (Daafouz, Riedinger and Iung 2002, credited via CY4; Ferrari-Trecate, Cuzzola, Mignone and Morari 2002, prior reading). Region-indexed storages with conditions on (region, successor) pairs and no continuity, because the map is discrete. The *incremental* (length-metric) version is CZ4's.
- **Exact unlearning** (Cao and Yang 2015; Bourtoule et al. 2021; Ginart et al. 2019; prior reading). A kill by refit from a store without the tainted data is exact unlearning. Ginart et al. note that model-selection choices must also be redone, which is CZ4's commit-as-reader in that field. **Private selection** (Liu and Talwar 2019; Papernot and Steinke 2022; prior reading) makes the same point for structure chosen on private data in DP.

### 5.3 What survives as new
- The commit typed as a reader of a self-editing learner's program, with typed generators, triggers, order and no-fallback rejection. Its parts exist in unlearning and private selection, but not as a static type over structural edits.
- Region-indexed storage for *incremental* contraction of a discrete switched map, with ϑ and Prop. DENSE.
- Prop. INC-RK: under RK the gate's slope leaves learners per path and returns in law through the maximal coupling.
- The table of what the same typing flags in each standard operation (§8). This is a genuinely useful expressivity read: a shared softmax normaliser is a selector, linear attention has no kill, Mamba's Δ taints the whole state, precision-as-attention is a control edge into every belief.

### 5.4 Expressivity
None is added to the forward map, by design. The typing restricts which structures can be learned: "flows only go up the lattice". Kills widen what can be read at rest again after a typed refit, which the union check could not do.

### 5.5 Objections and repairs

**S1 (serious). Novelty 1 ("declassification by an exact zero at a low-determined closure") and novelty 5 (the semiring reads) are pre-empted, by flow locks outside the record and by provenance semirings inside it.**
- The absorbing rule is a flow-lock check (lock j closed ⇒ flows that need j are void) evaluated on provenance monomials (μ_j = 0 annihilates every monomial with j).
- §8's claim, "value-dependent IFC … does not have a multiplicative gate whose closed value is exactly zero by its formula", is true of the IFC papers CZ4 cites. It is not true of provenance semirings, which the record already uses for this join's literal route (CV1, CCU2, CCW2).
- **Repair** (keeps the core, and strengthens it):
  - credit Paralocks and provenance semirings;
  - replace the bit-vector taint Γ by N[X] provenance (or its multilinear quotient), so each node carries the polynomial in μ by which need reaches it. Then (ABS) is evaluation, the check stays a path problem in one more semiring, and the same object gives CZ5's Möbius dividends, CZ3's visibility labels and CZ1's (LW^Φ) pieces (§1.5);
  - narrow "new" to §5.3.

**m1.** Credit discrete-time switched/PWA Lyapunov storages (Daafouz et al. 2002; Ferrari-Trecate et al. 2002) for "no continuity in discrete time", and claim only the incremental length-metric version.

**m2.** Credit exact unlearning and private selection for kills-by-refit and for structure as a reader.

**m3.** The fourteen selectors are enumerated by hand. Soundness (Prop. PC) needs the PDG to be *complete*, and a missed selector is exactly how a covert channel arises (rows 3, 11 and 12 show three). **Repair:** state that the PDG is built mechanically from the tick's code by a standard dependence analysis (Ferrante, Ottenstein and Warren; Hammer and Snelting's tooling), and keep the table as its expected output rather than its definition.

### 5.6 Count
0 rules and 0 kinds added: 2/2, 8 folded, 14 apart (15 with the certificate's condition apart). C1 gains (CT). The S1 repair changes the semiring of one read, not the count.

---

## 6. CZ5: marks under the actual step

### 6.1 Strongest form
- Under RK, a label-∅ block has one record in her life and in the never-needy life, so its mark is identically zero, not merely bounded (M0).
- Marks live only where IS-9 is silent: class-1 copies and labelled blocks. A labelled block carries two signed marks, what need let in and what it left out (SAND), with a finiteness condition in the share thinned out.
- A shared linearisation centre makes the log-ratio exactly invariant on the actual non-conjugate step (ISO-L). With own centres, the defect is multiplicative, so a zero mark stays zero (DLIN).
- (TID) carries the gradient from the need-free mean along the whole tilt curve, which gives a closed envelope for either sign.
- Moment-matched collapse gets a zero-in, zero-out bound (PROJ).
- Booking responses as draws is shown to be infinite, so amplification by subsampling does not apply (FS(c)).

### 6.2 Prior work
- Posterior linearisation (García-Fernández et al. 2015) and Leamer's matrix-weighted averages: credited.
- **The linearised (nominal-trajectory) Kalman filter** (Jazwinski 1970; Maybeck 1979; prior reading): a filter linearised about a reference trajectory computed elsewhere rather than about its own estimate. (C-LIN) runs the gated copy as a linearised Kalman filter whose nominal trajectory is the need-free copy. Not credited.
- **Posterior-ratio invariance under a shared likelihood** is Bayes' theorem. The mark is a prior-sensitivity object in the robust-Bayes sense (Berger 1984; Gustafson 1996; prior reading). Leamer is credited for its geometry.
- **Closed-form Rényi divergence between Gaussians** (e.g. Pardo 2006; prior reading).
- **FS(c)**'s point, that amplification needs a sampling law independent of the secret, is the standing hypothesis of Balle, Barthe and Gaboardi (2018). CZ5 credits them.

### 6.3 What survives as new
M0 (marks vanish identically under RK on act-read memories), SAND's two signed marks with a finiteness condition, (TID) as an identity for the envelope, PROJ's zero-in, zero-out collapse bound, and FS(c). Each is small. Together they make the ledger exact under the step that runs.

### 6.4 Expressivity
None is added. The design says so: every object is a read or a Clause NT field. That is acceptable for the slot, but it means CZ5 should change nothing in the forward step, and (C-LIN) does (S1).

### 6.5 Objections and repairs

**S1 (serious). (C-LIN) degrades the belief she acts on, in order to make an instrument exact that IS-9 never rests on.**
- Under (C-LIN), the gated copy q• is conditioned at the need-free copy's centre: a linearised Kalman filter about a foreign nominal trajectory.
- Its extra error per site is κ_s‖m• − m^∅‖ (ISO-L(c)). That gap is largest exactly when a need is strong, which is when q• drives the act through gated forecasts.
- CZ5 §§4.3 and 8 state that "IS-9's zeros never rest on" the mark, and that the mark is an instrument, never read. The linearised-KF literature records the cost of linearising about a reference that the estimate has left: divergence of the filter when deviations are large. That is why the EKF re-linearises about its own estimate.
- **Repair** (keeps the core):
  - keep own centres in the step; DLIN(b) already guarantees that no defect creates a mark;
  - obtain the exact mark as a read, on a virtual third copy (q• re-conditioned at the shared centre), refitted from the store when a mark is wanted, like SAND's virtual copies;
  - the class-1 IS-9 argument is unchanged, (C-LIN) leaves C1, and the count returns to 14 apart under every convention.

**m1.** Credit the linearised Kalman filter, and prior sensitivity in robust Bayes, for the object the mark is.

**m2.** In the Gaussian case D_α(q•‖q^∅) has a closed form at the same cost as (BLE±): one generalised eigendecomposition, and check E3 compares against it. State the envelope's real use: a bound uniform over the box, monotone on evidence steps without knowing m•. Report the exact value wherever both copies are carried.

**m3.** Under CZ2's keying, SAND's three records are one site set, and the marks move into the keys (§1.2). If the join adopts CZ2, SAND must be restated as the mark between keyed fits at the copy's key and at the never-needy copy's key. The finiteness condition then concerns the key's leverage, not a thinned share.

### 6.6 Count
2/2, 8 folded, 14 apart (15 with (C-LIN) apart; 14 under every convention after S1's repair).

---

## 7. CZ6: storage and retrieval on one record

### 7.1 Strongest form
- Each block's memory is a bounded family on its one RK record. Each slot has two strengths:
  - storage strength, the information it matured, which never falls and is frozen in dormancy;
  - retrieval strength, its log prior mass, lost only to competition.
- A displaced slot becomes a store entry and returns through the birth kernel, at a barrier stated exactly and found by a certified top-k evidence search.
- The age resets only at promotion, so Ville's budget is spent once per regime (K3: 1.83 kept against 3 502 with resets at drops). The floor conserves mass toward a learned share target. The commit prices structure on the record.
- Self and other are separated by physics on both sensors: carrier phase on audio; on the camera, a light-transport span fitted on her radiance innovations at lags within one frame. Her own models are learned forward from efference and inverted, never regressed. Prop. OWN gives the selection-on-regressor reason.
- Twelve coordinates place CX5, CY1's FAM, CY6, ℛ♯ and seven classical filters as settings of one family.

### 7.2 Prior work
- Bjork and Bjork (1992), Raaijmakers and Shiffrin, retrieval-induced forgetting, silent engrams, latent causes, CN-DPM, specialist experts, mixing past posteriors, Forget-me-not, Debevec et al. and echo cancellation: credited.
- **Bayesian memories with drift produce spacing.** Körding, Tenenbaum and Shadmehr (2007; checked; in the record since CV5): a Bayesian learner whose uncertainty grows during a gap responds more to errors after it and learns faster. Mozer, Pashler et al. (2009, the multiscale context model; checked) and Lu, Weiden and Yuille (2009; checked) give Bayesian or Kalman-style accounts of spacing. Anderson and Schooler (1991; in the record) make the rational-analysis case that retrieval odds should track the environment's need statistics, which fall with time. **Not credited where SR5 needs them.**
- **Need odds as retrieval strength** (Anderson and Milson 1989; prior reading): retrieval as the log odds that a trace is needed. ϱ_k is that, computed by Bayes.
- **Screen-light reflection read by regression for timing** (Face Flashing, Tang, Zhou, Zhang and Zhang, NDSS 2018; checked): random screen colours as a challenge, with the face's reflected light verified by linear regression on timing and by shape. **Projector–camera radiometric compensation** (Nayar et al. 2003; prior reading) models and cancels a display's light on a scene. Both are close to (PHYS)'s camera path. Not credited.
- **Bound-based pruned search** (branch-and-bound and cover-tree k-NN; prior reading) for Prop. TK's stopping rule.

### 7.3 What survives as new
- The two strengths as fields of one Bayesian family, with a store-backed dormant library and an exact recall barrier.
- The one-reset rule that keeps Ville's budget per regime, with the elapsed-time term priced.
- The certified recall bound from per-entry constants.
- Physics-only self/other on the camera by radiance *innovations* (her efference predicts her own frames) inside a frame's exposure window, joined to the audio carrier rule, with the forward-then-invert typing argument. Face Flashing uses reflection for liveness, not to keep another party's concurrent signal while booking her own return.

### 7.4 Expressivity
- Forgetting curves from exponential to power law with a plateau.
- Savings graded by storage strength (K7: recall pays on wide, matured blocks and is neutral on narrow ones).
- A dormant library outside the carried point, bounded by novelty (Prop. P).

Against DNC, freed content is gone there and dormant here. Against SSMs, nothing decays in silence. What it cannot express is a spacing benefit (SR5), and that is a choice, not a property of Bayesian memory (S1).

### 7.5 Objections and repairs

**S1 (serious). SR5's "a Bayesian memory with exact responsibilities has the opposite sign" is contradicted by prior Bayesian memory models. The reversal comes from the design's own Prop. NC.**
- In a Bayesian memory whose content may drift, uncertainty grows over a gap, so a site after a long gap moves the trace more and adds more information. Q5: gain 0.200 at every gap without diffusion; 0.231, 0.429 and 0.733 at Δ = 1, 10 and 50 with q = 0.05. That is Körding et al.'s faster learning after a gap, the Kalman reading of spacing.
- CZ6 excludes it only because Prop. NC forbids slot moments to move with elapsed time. Its claimed novelty 1, "which parts of the theory of disuse a Bayesian memory reproduces and which it reverses", therefore rests on a statement that holds only for its own no-drift member.
- **Repair** (keeps the core and NC's letter):
  - let elapsed time Δ inflate a slot's covariance *only at its next taken site*, P_k⁻¹ ← P_k⁻¹ + q_θΔ·I, with q_θ learned per pool. This acts nowhere in silence, exactly as (HAZ)'s qΔ already does;
  - SR5 then follows at a learned strength: a slot retrieved after a long gap gains more storage, as Bjork's account says;
  - whether Δ is world time or contact time is `own.time`'s place, unchanged;
  - otherwise restate SR5 as "reversed under NC", and credit Körding et al. (2007), Mozer et al. (2009), Lu et al. (2009) and Anderson and Schooler (1991).

**m1.** Credit Face Flashing (Tang et al. 2018) and projector–camera compensation (Nayar et al. 2003) for (PHYS)'s camera path, and narrow §9.2's novelty 4 as in §7.3.

**m2.** Credit Anderson and Milson's need odds for retrieval strength. Note that SR3 ("never lost to time") is an inductive bias against rational analysis, whose environmental statistics decay with time. The (HAZ) qΔ term is where the family meets it halfway.

**m3.** Credit bound-based pruned search for Prop. TK. The bound (UB) is new in its constants but standard in form.

### 7.6 Count
2/2, 8 folded, 14 apart. The S1 repair adds one learned per-pool scalar (q_θ), a block of an existing kind.

---

## 8. How the designs join, and the count with each

### 8.1 Joins and special cases
- **CZ1 is the host.** Its §2.4 is a special case of CZ3: its node modes are the vertices of CZ3's role simplex, and its IG and phase-type arcs are the ladder's continuum limit and its finite member. Its (LW^Φ) is CZ3's (VIS) taken in law. Take CZ3's.
- **CZ1's §2.6 is a sketch of CZ4.** Its NI♯ has CZ4's pc edges, commit node and product, without kills, region restriction, (CT) or LS. CZ1's common storage is CZ4's ϑ = 1 case. Take CZ4's.
- **CZ1's §2.5 and CZ5 are the same object.** PM♯(a) is (C-LIN), and PM♯(b) is (BLE±) restricted to ΔP ⪰ 0. Take CZ5, with S1's repair: (C-LIN) becomes a read.
- **CZ1's §2.3 is CZ6** with a ten-coordinate table, against CZ6's twelve. Take CZ6, with SR5's repair.
- **CZ2 replaces RK-carry inside labels** in CZ1, CZ5 and CZ6. With keying, CZ6's family routes by (z, κ) (CZ2 §4.3), and its thinned record becomes the full keyed record. CZ5's SAND must be restated over keys (§6.5 m3). CZ1's ANY♯(c) proviso and CZ4's "per path given the body" status disappear wherever LIFE's copies run.
- **CZ3's (VIS) and CZ4 help each other.** CZ4's flow-sensitive kills shrink the labels whose creep defeats (VIS) (§4.5 S1).
- **One multilinear object** serves CZ3's visibility, CZ1's pieces, CZ5's dividends and CZ4's present-gate sets. Write it once as a provenance polynomial (§5.5 S1).

**Contradictions the host must settle:**
1. Thinning (CZ1, CZ5, CZ6) against keying (CZ2) inside labels.
2. In-law pieces (CZ1) against per-path draws (CZ3) for the act's timing.
3. Common (CZ1) against region-indexed (CZ4) incremental storage.
4. ΔP ⪰ 0 (CZ1) against signed marks (CZ5).

On my angle the answers are: keying, draws (at min μ), region-indexed, and signed.

### 8.2 The count with each design in the join (CCJ3's convention)

| Design in the host | Rules | Kinds | Folded / apart | What changes |
|---|---|---|---|---|
| CZ1 (host) | 2 | 2 | 8 / 14 (19 all conventions) | — |
| + CZ2 | 2 | 2 | 8 / 14 (16 every sentence) | copies x^{[R]} on 𝒦 as runs; key columns in the store; minus in-label response modes |
| + CZ3 | 2 | 2 | 8 / 14 (15) | one timing member instead of two; node modes become role blocks |
| + CZ4 | 2 | 2 | 8 / 14 (15) | (CT) in C1; two C2 declarations; nothing stored |
| + CZ5 | 2 | 2 | 8 / 14 (15; 14 after S1) | mark fields leave label-∅ blocks |
| + CZ6 | 2 | 2 | 8 / 14 | selection twin gone; dormant entries in the store; + q_θ after S1 |

The join stays one operation with every design.

---

## 9. Picks, strongest operations, slots for round DA

**Most original: CZ2. Boldest: CZ4** (reasons at the top).

**Strongest operations.**
1. **The host CZ1, with CZ2's KEY and LIFE inside labels and CZ3's timing in place of §2.4.** It is the only configuration in which every memory read at rest learns from everything she lived, every memory a need opens learns how the world depends on that need, and the act can time what follows her actual emission, all per path.
2. **CZ4's check carried on a provenance semiring:** one object for IS-9, the ledger's dividends and the act's labelled inputs.

**Fields used before DA, in addition to CX's list:** missing-data theory, differential privacy, switched systems/JSR, max-plus systems, immunology. The proposals below marked **new** start from a field not in that list.

| Slot | Starts from | What it does |
|---|---|---|
| **DA1** | deepening: CZ1 + CZ2–CZ6 | **The join written once with keys.** Thinning inside labels replaced by CZ2's keys, read on the label's copy, with KEY's warrant restricted to COLLAPSE's region and the copy-query row. CZ3's ladders, roles and (VIS) at min μ with flow-sensitive labels. CZ4's check on a provenance semiring. CZ5's marks restated over keys, with (C-LIN) as a read. CZ6's family routing by key, with covariance inflation at taken sites. Settle §8.1's four contradictions. Nothing new added |
| **DA2** | **new: data provenance and incremental view maintenance** (provenance semirings, deletion propagation, differential dataflow and DBSP-style incremental computation) | **The store and its refits as maintained views.** Every carried quantity as a view over the store, with need labels as provenance polynomials. Commits, kills and refits as incremental maintenance with exact deletion. The cost of a reader change as a view-update bound. Credit Paralocks for the lock reading of IS-9 |
| **DA3** | **new: reliability theory and coherent structure functions** (Barlow–Proschan; k-of-n and dynamic gates; Birnbaum and other importance measures; phase-type closure) | **Timing beyond depth-2 min-max.** Every monotone structure function over antecedents as a learnable node law, with quorums, priority-AND and spares as corners of one family. Importance measures as credit reads for which antecedent released a node. What one person's data can identify |
| **DA4** | **new: state-dependent behavioural ecology** (dynamic state-variable models, Houston and McNamara; Mangel and Clark; the marginal value of sampling under an energy state) | **What need may select, from the theory of optimal state-dependent sampling.** When conditioning sampling and retention on an internal deficit is optimal, and what that optimum must give up when every effect of a need must be exactly zero at zero deficit. Compare with CZ2's keys and capacity row. Name no situation |
| **DA5** | **new: chemical reaction network theory** (mass-action kinetics, deficiency-zero and complex-balanced networks, Feinberg; Horn–Jackson free energy) | **Needs and gates as a reaction network.** Satiable body variables and their gates as species and reactions, with complex balance giving a Lyapunov function and exact zero fluxes at satiation by structure. What the network's deficiency says about which gate loops can be multistable. Compare with the certificate |
| **DA6** | deepening: CZ6 + CZ2 | **The keyed memory family over a life.** Slots routed by (content, key). Storage and retrieval strengths with diffusion at taken sites, so that SR5 holds at a learned strength. Recall searched by key as well as content. The cost of copies x^{[R]} when the reach of her commands is large. Whether keyed slots split by key region pay at K10's scale |

Four of six slots (DA2–DA5) start from new fields. If one slot must wait, DA6 can fold into DA1 as rows. DA1 should not wait: §8.1's contradictions are settled only in the host.

---

## 10. What I did not do
- I ran no simulation, partner, gate or benchmark. The checks in /tmp/claude-0/ccz2/ evaluate formulas on fixed or random numbers.
- I decided no operator switch, and no reading of IS-9's "world".
- I downloaded no dataset or code.

---

## 11. Sources

**Checked this session (record, abstract or summary, by web search):**
- Broberg, N. and Sands, D. (2010). Paralocks: role-based information flow control and beyond. *POPL 2010*, 431–444; extending Flow Locks (ESOP 2006).
- Boudali, H. and Dugan, J. B. (2006). A continuous-time Bayesian network reliability modeling and analysis framework. *IEEE Trans. Reliability* 55(1), 86–97.
- Green, T. J., Karvounarakis, G. and Tannen, V. (2007). Provenance semirings. *PODS 2007*, 31–40 (deletion propagation listed among its motivating applications).
- Körding, K. P., Tenenbaum, J. B. and Shadmehr, R. (2007). The dynamics of memory as a consequence of optimal adaptation to a changing body. *Nat. Neurosci.* 10, 779–786 (faster learning after a gap).
- Mozer, M. C., Pashler, H., Cepeda, N., Lindsey, R. and Vul, E. (2009). Predicting the optimal spacing of study: a multiscale context model of memory. *NIPS 2009*. Lu, H., Weiden, M. and Yuille, A. (2009), a Kalman-style account of spacing, *NIPS 2009*.
- Tang, D., Zhou, Z., Zhang, Y. and Zhang, K. (2018). Face Flashing: a secure liveness detection protocol based on light reflections. *NDSS 2018*.
- Schaul, T., Horgan, D., Gregor, K. and Silver, D. (2015). Universal value function approximators. *ICML*, PMLR 37, 1312–1320.

**Prior reading (not re-checked):**
- Warner, S. L. (1965). Randomized response. *JASA* 60.
- Neuts (1981); Cox, D. R. (1955), Coxian phases; Asmussen (2003); Feller, diffusion approximation; Russell and Moore (1985); Langrock and Zucchini (2011); Dugan, Bavuso and Boyd (1992), dynamic fault trees.
- Austin, T. H. and Flanagan, C. (2012), faceted execution (in the record via CCW2); Avin, Shpitser and Pearl (2005), path-specific effects.
- Sabelfeld and Myers (2003), label creep; Denning (1976).
- Daafouz, Riedinger and Iung (2002); Ferrari-Trecate, Cuzzola, Mignone and Morari (2002).
- Cao and Yang (2015); Bourtoule et al. (2021); Ginart, Guan, Valiant and Zou (2019); Liu and Talwar (2019); Papernot and Steinke (2022).
- Jazwinski (1970); Maybeck (1979); Berger (1984); Gustafson (1996); Pardo (2006).
- Anderson, J. R. and Milson, R. (1989); Anderson, J. R. and Schooler, L. J. (1991) (in the record via CV5).
- Nayar, S. K. et al. (2003), projector–camera radiometric compensation.
- Andrychowicz et al. (2017), hindsight experience replay; Keramati and Gutkin (2014) (in the record).
- Ferrante, Ottenstein and Warren (1987).
- Balleine and Dickinson (1998); Tulving and Thomson (1973); Godden and Baddeley (1975); Howard and Kahana (2002); Devriese and Piessens (2010); Bjork and Bjork (1992), as checked by the designers.

**Repository:** round CZ's 00-brief.md and CZ1–CZ6; critic-CCY2.md; op-round-CX/00-brief.md (fields used so far); report.md (summary, Report 101, the CZ plan); the record's hits for provenance semirings (CB3, CJ4, CV1, CCU2, CCW2), faceted execution (CCW2), and Körding and Anderson–Schooler (CV5, CCV2).

No dataset or code was downloaded. No experiment was run.
