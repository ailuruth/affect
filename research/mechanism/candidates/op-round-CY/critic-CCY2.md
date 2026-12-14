# Critic CCY2 on round CY: originality against prior work, and expressivity

Critic CCY2, round CY (a deepening round; full pace), 2026-12-14. Angle (00-brief.md, Critique table): originality against prior work, read in the original (ML, neuroscience, physics, mathematics); what is genuinely new; expressivity against attention, SSMs, memories and each field's own standard operations.

## Summary table

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| CY1 the join with need as a recorded response | 1 | 4 | no |
| CY2 the gate is a response keyed to its readers | 1 | 3 | no |
| CY3 one log-ratio, three ledgers | 2 | 3 | no |
| CY4 the lifted polytope and the switched label | 1 | 3 | no |
| CY5 first-passage arcs and their cold limit | 1 | 3 | no |
| CY6 one family of bounded-branch memories | 1 | 3 | no |

**Most original: CY5.** It is the one design this round that adds a forward capability that neither the join nor any standard operation has: a single normalised timing site with three node modes (noisy-MAX synchronisation, competing-risks first arrival, and restart), two-token tropical places, positive-support first-passage arcs that stay additive along pooled paths, and a large-deviation statement that the release law concentrates on the max-plus forward map. Its parts each have prior work (Díez's MAX-gate, CT-NOR, first-passage interval timing, Varadhan), but no source joins them, and none puts the result inside a filtering tick typed by readers. Second: CY3, for the mark carried as a log-ratio that shared Bayes leaves fixed, with a Brascamp–Lieb envelope.

**Boldest: CY2.** It reverses the reference the line has used since CW5: for every memory read at zero deficit, gates outside the readers' label are held at **one**, not zero. That one change deletes the second label, the typed resets, the need-free centre, the retired branch, the positivity corner and the two-tier split, and it claims every statistic per path, nonlinear ones included. Second: CY6, which keeps displaced memories dormant forever with no clock.

**Read, as the brief binds.**
- Round CY's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md (the constraints carried from IS-9); constraints.md §§1–3 with the 2026-12-01 annotations.
- report.md: the summary after round CX, Report 100, the CY plan.
- Round CX: CX6 §§0–0.1 (the host's tick and Clause RT); critic-CCX2.md (my predecessor) in full; the summaries and CY slot tables of critic-CCX1.md and critic-CCX3.md.
- CY1–CY6. CY1 §§0–2.8, 4–6 in full; CY2, CY3, CY4, CY5 and CY6 in full.

**The repository was searched before anything is called uncredited** (markdown under research/, round CY excluded from the "already in the record" test). Terms: CT-NOR, NetRate, Nodelman, continuous-time Bayesian network, occupancy, race, noisy-OR, Petri, inverse Gaussian, maximal coupling, Lewis–Shedler, Newton–Raftery, Chopin, Denning, flow-sensitive, sleeping or specialist experts, CN-DPM, latent cause, engram, Grabisch, Hoeffding.
- **In the record, and not credited by the design that needs it:**
  - CO5's race on occupancy chains, a continuous-time Bayesian network (Nodelman, Shelton and Koller) of every party's channels with competing transitions drawn by thinning, carried in the join since CP1 as index roots with (RACE) → CY5 (and CY1, which hosts both).
- **In the record and credited:** IS-v2 P4 and C9 (CY1, CY6); research/influence-bounds-synthesis.md (CY1, CY3); CQ1/CQ2's polytopic certificate (CY1, CY4); the decentralized label model and secure multi-execution (CY2).

**Source status.** "Checked" means I saw a record or an abstract this session by web search. "Prior reading" means I did not re-check it. See §10.

**Checks** (/tmp/claude-0/ccy2/check.py → check.out). Six identities on random or fixed numbers. None models her, a party or a situation.

| Id | What | Result |
|---|---|---|
| K1 | One shared uniform for Bern(0.37) and Bern(0) (CY1's and CY2's tape) | disagreement 0.3696 against TV 0.37: the shared uniform is the maximal coupling |
| K2 | Prior N(0, 1), 20 unit-noise data, g = 0.5: tempered posterior mean against thinned posterior means over 20 000 draws of U | tempered 0.4246; mean of thinned 0.4221; **sd of the thinned mean over U alone 0.18**, of the same order as the posterior sd. Thinning is the randomisation of tempering, and its noise is not small |
| K3 | Information a block with R(b) = ∅ receives at gated share h = ⅔, open gate 0.4 | exclusion (c = 0): 0.33; thinning at the actual gate: 0.60; CY2's c = 1: 1.00 |
| K4 | Laplace transforms of first-passage laws IG(a₁, ν)·IG(a₂, ν) against IG(a₁ + a₂, ν) | equal (symbolic): CY5's Prop. ADD is the classical convolution property |
| K5 | CY5's rise-start events on i.i.d. noise at a fast slope | rate 0.3337, as CY5 states (1/3) |
| K6 | A record under thinning at the actual gate, with need history changed, against c = 1 | differ under actual-gate thinning; identical under c = 1 (CY2's K6, reproduced) |

**Grades** (as CCX2). Fatal: no repair keeps the core. Serious (S): a claimed novelty is pre-empted on a point the design rests on, a load-bearing statement fails as written, or two designs contradict each other on something the join must settle. Minor (m): a missing credit or a framing to correct, with no effect on the core. Every objection carries a repair.

---

## 1. Round-wide findings

1. **No design adds a write rule or a kind of state.** All six stay at 2 and 2, with 8 exceptions folded and 14 apart (CY5 gives 16 by the every-sentence convention; CY3 +1 if RT(f) is counted apart; CY4 15 if the certificate's condition is apart). Two designs add forward expressivity: CY5 (non-monotone, proper, heavy-tailed timing) and CY6 (recall after displacement). CY2 removes structure. CY1, CY3 and CY4 add statements.

2. **The round's main seam: what a gated site does to a memory read at zero deficit.** Every design takes one of three positions, which are the three points of CY2's constant cube:
   - **c = 0, exclusion.** CY3's RT(f) (for read content), CY6's selection tier, CY1's design statistics, CY5's age on copy agreement. Per path, but with a positivity corner and an information price of 1/(1 − h) (K3; CY6's Prop. PR).
   - **Thinning at the actual gate.** CY1's (RESP) for class-2 readers and CY6's belief tier (by deferring to the host). Positive and efficient, but the record depends on need's history per path (K6). CY3 §5.4 says it outright: thinning "turns a hidden mark into a recorded one; it does not keep the mark from the act."
   - **c = 1, the gate held open.** CY2's RK. Per path (counterfactually, at cell 𝔡 = 0), with full information and no positivity corner.

   On IS-9 per path and on information, c = 1 dominates the other two (CY2's Prop. DISSOLVE is correct). The other designs' structures do not depend on their choice, so each can adopt it. What c = 1 gives up is real, and it is an expressivity loss stated in §3.5: need no longer selects what any shared memory learns.

3. **One quantity, again.** CY1's (LLR) ℓ^act, CY3's increment ι_t and CY2's row ω are one per-act log ratio. CCX2 found this last round, and CY1 and CY3 now carry it once.

4. **One certificate, found twice.** CY1's CERT^σ(a) is CY4's (C) level of Prop. S. CY1's NO-EDGE is CY4's Prop. NI at full satiation. CY2's finite response modes shrink CY4's vertex count for learners, because a thinned or c = 1 site enters a Jacobian at 0 or 1, never at μ.

5. **Pre-emptions from outside and inside the record**, each with the design that needs it:
   - CY1/CY2's thinning is Lewis–Shedler thinning and Poisson (Bernoulli) sampling designs. Its expectation is tempering, which is dropout's relation (Wager et al., credited by CY2) and the random-weight posterior of the weighted likelihood bootstrap (Newton and Raftery 1994). The shared uniform is the maximal coupling (K1).
   - CY2's c = 1 is secure multi-execution's default-value substitution (Devriese and Piessens 2010, checked; credited by CY2 but not named as the same construction).
   - CY4's switched taint chains are why flow-insensitive information-flow certification (Denning and Denning 1977, checked) is sound, and why flow-sensitive types must carry a variable's label across program points (Hunt and Sands 2006, checked).
   - CY5's OR node is a continuous-time noisy-OR (CT-NOR, Simma et al. 2008, checked) and a competing-risks diffusion network with parent attribution (NetRate, Gomez-Rodriguez, Balduzzi and Schölkopf 2011, checked). Its restart mode is a stochastic Petri net execution policy (Ajmone Marsan et al. 1989, checked). The join's own (RACE) on CO5's occupancy chains is the in-record precedent.
   - CY6's dormancy is Bjork and Bjork's storage strength against retrieval strength (prior reading), the silent engram (Ryan et al. 2015, checked), and expansion with retained experts in task-free continual learning (CN-DPM, Lee et al. 2020, checked).

---

## 2. CY1: the join with need as a recorded response

### 2.1 Strongest form
Round CX's parts on CX6's host, with one clause, RT′. A gate on a site read by a class-2 learner is a Bernoulli response drawn on a uniform the twin shares, so every class-2 posterior is a posterior of its kept record at weight 1. Design statistics are keyed to readers and typed missing where the readers' design charges nothing. Responses are causal per sample, and commits that change readers re-book or split. Evidence is unweighted, with (DES) a row exact before its clip. Multi-step targets bootstrap at the chain draw (Expected SARSA's device), so the last act-law weight leaves the reference. Memory is ℛ♯ with M branches, two moment sets and two abundances, recruitment on novelty, and one share law with Fixed-Share's floor and the survival law as corners. Timing is CX4's frontier with witness-jump events and a normalised max site, entered as step-9 features of copy ♮. The certificate is a per-mode LP over a polytope that includes the gate's derivative, with union-support typing and a reachability check (NO-EDGE). The ledger is four reads. All 34 serious CX objections are answered at 2/2, 8/14.

### 2.2 Prior work
- **Thinning by an exogenous uniform** (Lewis and Shedler 1979, credited by CY2; Poisson sampling in survey design, Hájek 1964, prior reading). Its expectation is the tempered site: the Rao–Blackwellisation over U. Random-weight posteriors are the weighted likelihood bootstrap (Newton and Raftery 1994, prior reading). Data tempering by adding observations against likelihood tempering is the SMC distinction of Chopin (2002, checked) and Neal.
- **The shared uniform for the twin** is the maximal coupling of Bern(g) and Bern(0): the two lives' responses differ with probability exactly TV = g (K1; Lindvall, prior reading). Not credited.
- **Chain-draw bootstrapping** (van Seijen et al.; tree backup): credited.
- **Per-mode common storage** (Rantzer; Mason and Shorten) and the gate-derivative polytope: credited. NO-EDGE is static information-flow certification (Denning and Denning 1977), not credited.

### 2.3 What survives as new
- Two moment sets and two abundances per branch, split by tier, inside one generalised-Bayes tick.
- The reconciliation of RT(b) and RT(e) by one typing sentence.
- The objection ledger itself: the most complete disposition of a round's objections in the line. Its composition is honestly labelled as composition (§5).

### 2.4 Expressivity
Against attention and SSMs, CY1's table is correct. Its one new expressive statement is that need selects what shared beliefs read while not selecting what lasts. That is exactly the point where it contradicts CY2 and CY3 (S1).

### 2.5 Objections and repairs
- **CY1-S1 (serious; contradiction with CY2 and CY3 on what the join must settle). Thinning at the actual gate leaves need's past in act-read content per path.**
  - *Problem.* For a block with R(b) = ∅, (RESP) admits gated sites at R_s = 1[U_s < G_s(μ_t)]. The record then depends on μ's history on a fixed path (K6; CY2's K6). CY1 types the result "class 2 by sampling", but that is a new class, not an IS-9 statement. The act at zero deficit reads beliefs whose content need's past selected. CY3 §5.4 names this as a recorded mark that still reaches the act. The design statistics at c = 0 meanwhile keep CY1's own residual: "content stiffens with no clock" (§2.3), which is the lock-in CY2 removes.
  - *Repair (keeps the core).* Take CY2's RK as the site map. For every class-2 block, gates outside R(b) are held at 1 and sites are taken at weight 1. Inside R(b), keep (RESP) as the response form (CY2's Prop. RESP is the same choice). The two moment sets then coincide for every block with no tainted site, so (FAM) keeps its other coordinates and loses its tier split there. The residual of §2.3 and the "class 2 by sampling" type both disappear. CY1's (RESP) survives exactly where IS-9 is silent.
- **CY1-m1. Credits for (RESP).** Lewis–Shedler thinning; Poisson sampling designs; the weighted likelihood bootstrap; the maximal coupling for the shared tape. *Repair:* also add the price as a read. K2 shows that the thinned posterior mean moves with U by about as much as the posterior's own spread, so "Beliefs lose nothing" holds for class 1 only.
- **CY1-m2. Two timing members in one join.** The join has carried CO5's occupancy chains and (RACE) since CP1. CY1 adds CX4's frontier and arcs without placing them against the race. *Repair:* see CY5-S1. The join should hold one timing family.
- **CY1-m3. NO-EDGE's form.** It is Denning and Denning's compile-time certification on the union graph. *Repair:* credit it, and state that CY4's Prop. NI is its general form (per need, with in-law edges and commit edges).
- **CY1-m4. Eviction erases.** CY1 states that erasure is "priced, not removed" and defers it to CY6. *Repair:* in the join, take CY6's casualty rule "dormant" (one coordinate of the same family). It needs no rule and no kind.

### 2.6 Count
2 write rules, 2 kinds of state, 8 folded, 14 apart. Agreed.

---

## 3. CY2: the gate is a response keyed to its readers

### 3.1 Strongest form
Each block takes site s with response r^b_s = 1[T(s) ⊆ R(b)]·1[U_s ≤ G_s(μ^{⟨R(b)⟩})], with μ^{⟨R⟩} holding every gate outside R at **one**, U_s regenerated from the site's identity, at weight 1, as its observed-data message. Outside the label, any per-path rule must be constant in the need (noninterference). Positivity requires a positive constant and efficiency picks 1, so the line's c = 0 references are the one constant that locks blocks in. Inside the label, IS-9 is silent, and the gate is a response for semantic reasons: a posterior of a record, one map Φ_b with no μ argument, finite modes for the certificate, and nested records across labels. Because a block has one record, every measurable functional of it is per path, including age with resets, mass, hazard labels and takeovers. The second label, typed resets, need-free centre and retired branch all go. Commits refit from the store with regenerated uniforms. Off-policy estimation is confined to rows.

### 3.2 Prior work
- **Noninterference** (Goguen and Meseguer 1982) and the **lattice model** (Denning 1976): credited. Prop. DISSOLVE(a) is the definition of noninterference applied to a site rule.
- **Secure multi-execution** (Devriese and Piessens 2010, checked): the low execution runs with high inputs replaced by **default values**. μ^{⟨R(b)⟩} is exactly that low execution, with default 1. CY2 credits the paper but does not say this is the same construction.
- **Taint tracking**, the decentralized label model's effective reader set, coeffects, counter-based random numbers (Salmon et al.), dropout's expectation (Wager et al.) and generalised Bayes (Bissiri et al.): credited.
- **Order-invariant replay** (Prop. LAZY) is deterministic replay over a time-stamped log. It is standard and needs no credit beyond saying so.

### 3.3 What survives as new
- The choice of default **1** for need gates, argued from positivity and Shimodaira efficiency, which reverses the line's c = 0 references. In SME the default is arbitrary. Here it is derived.
- The gate's exact zero as the label absorber at the read, which makes noninterference and IS-9 the same statement.
- One record per memory as the per-path object, replacing evidence/age splits that took three rounds to patch.
- Randomised flow decisions with a known law inside a label (a permitted flow that is still selective).

### 3.4 Expressivity
CY2 says it adds no representation of the world, and that is correct. It widens what each shared memory learns (every untainted datum, K3). It narrows something the brief names, which is the subject of S1.

### 3.5 Objections and repairs
- **CY2-S1 (serious; expressivity against the brief's need-conditioned selection). Under RK, need selects nothing that any shared memory learns, and need-conditioned perception would reintroduce lock-in through taint.**
  - *Problem.* The brief's expressive-structure clause asks that "what the agent needs and expects selects what it perceives, remembers and does", as motivational salience does. Under RK the "remembers" leg survives only in memories whose every reader carries that need. In neuroscience terms, motivated encoding (three-factor, neuromodulator-gated plasticity; Frémaux and Gerstner 2016, prior reading) is admitted only in need-labelled memories. The narrowing is forced by counterfactual per-path IS-9, and CY2 states it ("what CX6 or CX1 can do that CY2 cannot", 2). The design rests on a second fact it does not draw out. Prop. POS♭ ("no lock-in") holds because T_comp = ∅ "as the join stands": no percept is computed under a need. If the join adopts need-conditioned perception (the "perceives" leg), every such percept carries T_comp ∋ k. It is then typed missing for every label-∅ memory, and lock-in returns through taint (CY2's own failure mode 4, at scale).
  - *Repair (keeps the core).* Write need-conditioned perception as a **response over a need-free feature stream**: need selects which stored, need-free features are scored now, by thinning on the tape, and never transforms a datum. T_comp then stays ∅. Label-∅ memories take the same features at c = 1 from the store (Prop. LAZY), and need-labelled split memories (Prop. NEST) carry motivated encoding. State the lost capability plainly, as a row: need-weighted learning in a shared memory, which IS-9 per path excludes.
- **CY2-m1. Name SME's default-value execution.** Prop. DISSOLVE's "new" item 1 is SME's construction with a derived default. *Repair:* say so, and narrow the claim to the derivation of the default and the exact-zero absorber.
- **CY2-m2. "Per path" is per path given the exposure record.** Prop. ANY holds W fixed, and W includes the consequences of her need-tilted acts (cell 𝔡 = 0). *Repair:* title it "counterfactual per path at 𝔡 = 0", which CY2 does in §9 but not in the proposition.
- **CY2-m3. Misspecification grows with c = 1.** Gated exposure now enters shared memories at full weight, so a misspecified block's pseudo-true value moves with need-shaped design more than under exclusion (failure mode 1). *Repair:* the contrast read is there. Add CY3's ESS read ρ^{(0‖•)}(2) as its price, which is one normaliser.

### 3.6 Count
2/2, 8/14, with fields removed from 𝒬⁺. Agreed. It is the only design this round that makes the join smaller.

---

## 4. CY3: one log-ratio, three ledgers

### 4.1 Strongest form
One per-path object, the log-likelihood ratio of her life against the never-needy life on the same world, read three ways. Its **increment** is exactly zero at satiation, and its Möbius dividends over open-need sets vanish whenever any member is closed, so per-need Shapley shares are exact and zero for a closed need. Its **running sum** is exact per path. In law it is exact in KL, with L_T − Λ_T(1) a martingale, and Rényi bounds come by essential supremum, a virtual filter, or a time-uniform odometer. IS-9 asks of it only flatness on satiated stretches and that it is never read. Its **restriction to a carried copy** is the mark φ_b = log q•/q^∅. Shared Bayes leaves the mark fixed (a Hilbert-metric isometry), common kernels never raise its divergence, and a Brascamp–Lieb envelope bounds it per path. RT(f) keeps branch marks from act-read blocks. The own-voice bound is read as propose–test–release.

### 4.2 Prior work
- **The ledger:** research/influence-bounds-synthesis.md and design-cayley-ledger.r1 (credited, item by item); Feldman–Zrnic, Rogers et al., Whitehouse et al., Smith–Thakurta (credited, one checked).
- **Möbius dividends and Shapley shares** (Harsanyi 1963; Shapley 1953): credited. The interaction-index literature (Grabisch and Roubens 1999) and the Hoeffding/functional-ANOVA decomposition of a multilinear function (prior reading) are the same transform, and they are what makes "a joint monomial has no owner" a standard fact. Not credited.
- **The likelihood-ratio martingale:** L_T − Λ_T(1) is the Doob decomposition of the log-likelihood-ratio process, standard in sequential analysis (prior reading). It is stated, not claimed.
- **Bayes as a Hilbert-metric isometry of the log-ratio** (Atar and Zeitouni; Le Gland and Oudjane; Carli and Sepulchre): credited and checked.
- **Propose–test–release** (Dwork and Lei 2009): credited. Its relation to the envelope rule is S2.

### 4.3 What survives as new
- The mark as a log-ratio, with a per-path envelope that only gated writes raise and that falls as 1/λ_min of shared information. Its use for a tilt carried inside a filter is new as far as I can find.
- Dividends over need labels, booked once per joint monomial, as the per-need ledger.
- The clean separation of increment, ledger and mark, with what IS-9 asks of each. This is the clearest statement of IS-9's privacy form in the line.

### 4.4 Expressivity
A read that restricts nothing, except RT(f), which restricts what shared memories learn (S1).

### 4.5 Objections and repairs
- **CY3-S1 (serious; contradiction with CY2, and a dominated choice). RT(f) is the c = 0 vertex for read content.**
  - *Problem.* RT(f) gives a label-∅ block only ungated sites, for content as well as structure. That is CX5's exclusion, which CCX2 found contradicted the ignorable-evidence position (CX5-S3), now extended to beliefs. It costs the information of every gated site (K3: 0.33 against 1.00). It leaves the all-gated block with no content at all (§5.4's "cost"). CY2 shows that c = 1 achieves CY3's own goal, no type-(iii) mark in act-read blocks, per path, with none of that cost. A site taken at weight 1 whatever μ is carries no μ-dependence, so no mark can form.
  - *Repair (keeps the core).* Adopt CY2's RK for content and structure. Under it, φ_b ≡ 0 for every label-∅ block with untainted sites, and Prop. RM holds by Prop. ANY. The mark machinery (PM, BLE, MARK″) then applies to class-1 beliefs and to need-labelled blocks, which is where marks legitimately live. RT(f) becomes a row.
- **CY3-S2 (serious; a load-bearing claim of the slot fails as written). The envelope rule is not propose–test–release, and nothing is extended.**
  - *Problem.* In Dwork and Lei, the **test is itself differentially private**: a noisy distance to instability. That is what makes PTR's output, ⊥ included, a DP release over neighbouring datasets. CY3's test, "is 𝔡(y) inside 𝔈", is deterministic, and no neighbouring structure exists (CY3 adopts the Pufferfish reading). So no privacy guarantee follows from the name. The guarantee Prop. PTR states (at most ε_tol of y's content except with probability α_ε) is the conformal coverage inside 𝔈, plus occlusion outside it. That is CX6's envelope rule as it already stood. Its validity rests on the condition CCX1 found broken by need (leak ⫫ y | 𝔡(y); K11), so "validity is never declared" is not true either: inside 𝔈 it is the maximum of the conformal bound and a declared physical bound, which CY3 itself concedes in a paragraph. The slot asked for the bound to be extended rather than declared. What CY3 delivers is the honest statement that reach grows by living, which CX6 already had.
  - *Repair (keeps the core).* Retitle Prop. PTR as CX6's envelope with max(conformal, physical) inside 𝔈 and occlusion outside, with PTR credited as an analogy of form (propose, test, release or ⊥). If a divergence-type statement about her voice is wanted (K2), make the test private (a noisy calibrated-region margin) and state the δ. A real extension beyond the solo record needs a physical echo-path model whose out-of-family error is certified on hardware. That is a slot (§9), not a renaming.
- **CY3-m1. Credits.** The interaction index (Grabisch and Roubens); the Hoeffding/ANOVA decomposition; the Doob decomposition of the log-likelihood-ratio process.
- **CY3-m2. "The envelope never rises under shared evidence" holds between kernels only.** A forgetting injection broadens P^∅, which lowers λ_min(P^∅) and can raise the envelope while (PM(c)) the divergence does not rise. *Repair:* state the monotonicity on evidence steps, and give the envelope after a common kernel as recomputed (CY3 says this for (ΔP, Δu), not for λ_min).
- **CY3-m3. 2^{|O_t|} normalisers per draw.** This is fine for few open needs. *Repair:* for the per-need shares, the leave-one-out terms need only |O_t| + 1 normalisers. Report Shapley shares only where |O_t| is small, or use the multilinear extension's closed form for Gaussian tilts.

### 4.6 Count
2/2, 8/14 (+1 if RT(f) is apart). Agreed. Under RK, RT(f) is not needed.

---

## 5. CY4: the lifted polytope and the switched label

### 5.1 Strongest form
The join's tick is a switched system whose switching depends on its own state and whose typing switches at commits. Each gate enters as a polytope of (level, slope) tuples with the slope bounded by the level, so the closed-loop Jacobian, gate derivative included, lies in the hull of vertex products. The frozen polytope still gives the state bound, through the exact quasi-LPV identity. The verdict is per-mode storage (a common r, then a mode-dependent r_q on a structural automaton built from declared bounds) in a stated hierarchy down to the tropical lower bound. The union's support types held, fed and cyclic per region, with bounded handoff. Commits are hybrid jumps with a read factor. IS-9 is certified as noninterference on the labelled union graph across commits, as an equality per need and per path, and it catches the CQ1 timing breach that a per-tick check passed.

### 5.2 Prior work
- **LPV, TS, TP, parameter-dependent and poly-quadratic storages, path-complete JSR, positive switched systems, contraction, asynchronous switching, hybrid jumps:** all credited, several checked. The Koelewijn–Tóth credit for "LPV embedding gives stability at the origin only" is the right one.
- **The Jacobian-in-a-polytope step** is global linearization (Boyd, El Ghaoui, Feron and Balakrishnan 1994, §4.3; prior reading). A level-dependent slope bound on a saturating nonlinearity is a local or generalised sector condition (Tarbouriech, Garcia, Gomes da Silva and Queinnec 2011; Zames–Falb slope-restricted multipliers; prior reading). Not credited.
- **Prop. NI** is static information-flow certification. Denning and Denning (1977, checked) certify at compile time that no path in the flow graph runs from a high source to a low sink. That certification is flow-insensitive, which means a union over program points. Hunt and Sands (2006, checked) show that flow-sensitive types are sound only because a variable's label carries the join of every past flow into it. That is exactly the switched taint chain.

### 5.3 What survives as new
- The (level, slope) gate polytope whose slope is bounded by the level, which keeps the opening vertex at the satiated edge.
- Region-indexed typing of a learner network's unit rows, with bounded handoff.
- Edges labelled by the **present gate** as label absorbers (declassification exactly at μ = 0), and the in-law edge status. These have no counterpart in information-flow typing, where declassification is a policy, not an exact algebraic zero.
- Commit edges in the flow graph, so that IS-9 is checked across structural learning.

### 5.4 Expressivity
None added, and CY4 refuses a regime variable, correctly. The comparison with rSLDS and mixtures of experts is apt: those learn a switching map and certify nothing. Here switching is closed-loop and certified.

### 5.5 Objections and repairs
- **CY4-S1 (serious; a claimed novelty is pre-empted on the point Prop. NI rests on). Switched taint chains are the soundness condition of flow-insensitive certification.**
  - *Problem.* New item 3, "noninterference on the union of a switched system's labelled graphs, with switched taint chains as the dual of switched Jordan chains", is what Denning and Denning's certification does: one flow graph over all program points, so a flow written at one point and read at another is caught. A per-tick check is the unsound check that no one in that literature uses. The Jordan-chain analogy is apt and useful, but the check itself is textbook. A second consequence follows. The union graph of a dense generalised-Bayes join may connect nearly every need source to the act, and the check can fail falsely for every need (CY4 failure mode 3). Information-flow analysis refines the union by flow sensitivity, and so should CY4.
  - *Repair (keeps the core).* Credit Denning and Denning, flow-insensitive typing, and Hunt and Sands. Narrow the novelty to §5.3's last two items. Run Prop. NI flow-sensitively, on the product of the labelled graph with CY4's own structural automaton (time-respecting paths through reachable regions; temporal-graph reachability, Kempe, Kleinberg and Kumar 2002, prior reading). That keeps soundness and cuts the false failures that the bare union produces.
- **CY4-m1. Credits for Prop. L.** Global linearization (Boyd et al.); local and generalised sector conditions for saturations (Tarbouriech et al.); slope-restricted nonlinearities. The level-bounded slope is a property of this gate's formula, worth keeping, not a new kind of polytope.
- **CY4-m2. Vertex count.** 6^{|K_b|}·3^{|branches|} vertices per node group. Under CY2's RK, learners' site curvatures take values in {0, 1} and the gate's derivative leaves every learner's Jacobian (CY2 §5). *Repair:* say that, under RK, the lifted polytope is needed only at readers and the act, which shrinks the LPs.
- **CY4-m3. The structural automaton's regions use "a coarse reactivation summary".** That coarsening is a structural choice that decides how much the automaton tightens the verdict. *Repair:* list it in C2 with its argument (finest partition the declared Lipschitz bounds can separate), as CY4 does for the gate box.

### 5.6 Count
2/2, 8/14 (15 if the certificate's condition is apart). Agreed.

---

## 6. CY5: first-passage arcs and their cold limit

### 6.1 Strongest form
CX4's max-plus latches with a floor. Events are rise starts, so held, equal or falling inputs are silent and a step up after a hold fires again. Arcs carry two-token tropical places (first and last arrival), so arc evidence is capped per target firing. Holding times are inverse-Gaussian first passages: positive support, additive along pooled-drift paths, from near-deterministic to a t^{−3/2} tail, and log-concave in the exact site. Node laws form one normalised site: a leak plus a noisy-MAX (AND), competing risks (OR), and a restart mode with an exact likelihood that gives non-monotone timing. The cold limit is stated as three separate facts: the model is max-plus at every temperature; inference over roots dequantizes to a min-plus sum of rate functions; and the release law obeys an LDP whose zero is the max-plus forward map. The act reads copy ♮'s frontier and a survival bank at the slope grid's horizons, with no named timing functional. Periods and phases reach behaviour through cyclicity without being stated. A party's arc prior is her own habit run on the lift.

### 6.2 Prior work
- **Díez's MAX-gate, noisy-OR** (Pearl, Henrion): credited and checked. **First-passage interval timing** (Simen et al. 2011): checked and credited. **Timed event graphs, cyclicity, Karp, Maslov, Varadhan, Clark's moment matching, race logic, max-plus identification, SPN discovery:** credited.
- **Continuous-time noisy-OR over event streams** (CT-NOR, Simma, Goldszmidt et al., UAI 2008, checked): output events "caused" by a disjunction of input events, fitted by EM. **Competing-risks diffusion networks** (NetRate, Gomez-Rodriguez, Balduzzi and Schölkopf, ICML 2011, checked): each node's time is the first arrival over parents with per-edge transmission densities and survival terms, which is (MIN) with parent attribution. Neither is credited.
- **The restart mode** is the enabling-memory (resampling) execution policy of stochastic Petri nets (Ajmone Marsan, Balbo, Bobbio, Chiola, Conte and Cumani 1989, checked). The same paper's **age memory** (pre-emptive resume) is the other policy, and CY5 does not offer it.
- **IG additivity** (K4) is the classical convolution property (Schrödinger 1915; Tweedie 1957; prior reading).
- **In the record:** CO5's race on occupancy chains (a CTBN, Nodelman et al., credited by CO5), carried in the join since CP1 with (RACE) as the act on occupancy coordinates. Not cited by CY5.

### 6.3 What survives as new
- The AND node as a proper noisy-MAX on event times with a leak, token roots and capacity-one tropical places. CT-NOR and NetRate are OR-only and have no synchronisation.
- The three modes in one normalised, censored site, inside a generalised-Bayes tick with reader-typed age.
- The cold limit split into model, inference and release, with the LDP stated. This corrects CX4 and is a clean contribution.
- The survival bank of the twin copy as the only timing input to the act, so that rhythm and phase reach behaviour without a menu.

### 6.4 Expressivity
Real and stated: synchronisation (max), first arrival (min), withdrawal of a pending release (restart), heavy tails with additivity, and periods by cyclicity. Against Hawkes and neural point processes, the difference (waiting for the latest, idempotent places) is correct. Against S4 and Mamba, no exponential recurrence gives a period theory. Prop. TOP′ states its limit honestly: content beyond which node fired stays with the blocks.

### 6.5 Objections and repairs
- **CY5-S1 (serious; in-record pre-emption and a unity contradiction). The join already carries a continuous-time race, and CY5 adds a second timing member without placing it.**
  - *Problem.* Since CP1 the join's 𝒬⁺ has held every party's occupancy chains (CO5), with transitions as competing risks whose rates depend on parents, drawn by thinning, as (RACE). CY5's OR node is a competing-risks race over event arcs, and CY5's habit-on-the-lift prior (Prop. P3) reads "her habit's onset law", which in the join *is* (RACE) on her occupancy coordinates. Two continuous-time timing members then describe the same onsets: one Markov with phase-type stages, one semi-Markov with IG arcs. Nothing says which the act reads, or whether arc events are occupancy flips. Outside the record, CT-NOR and NetRate pre-empt the OR site and its parent attribution.
  - *Repair (keeps the core).* Write one timing family. Occupancy flips are CY5's events. CO5's CTBN intensities are the OR node's arcs in the Markov (phase-type) corner. IG arcs are its first-passage member (an Erlang or phase-type fit approximates IG, so the CTBN corner is a stated setting). AND and restart are added modes. Prop. P3's prior is then (RACE) on the lift. Credit CT-NOR and NetRate, and narrow §6.3 to the AND node, places, restart, the cold limit and the bank.
- **CY5-m1. Restart without resume.** The SPN literature has two memory policies. Restart (enabling memory) loses the elapsed passage. Age memory resumes it. A withdrawal that later resumes where it stopped cannot be represented by restart alone. *Repair:* add age memory as a node mode the commit may propose (its site is survival over the enabled intervals, then the final density). Credit Ajmone Marsan et al.
- **CY5-m2. Credits for the arc law.** The IG convolution property (Tweedie). *Repair:* cite it for Prop. ADD(a).
- **CY5-m3. Events on noisy channels.** K5 confirms the 1/3 rate at fast slopes. Every such event is a strict new value, but on a noisy channel most are noise records, and Prop. CAP bounds their harm only through the target's firing rate. *Repair:* the commit already prices fast slopes. Add the event rate ρ_n to the per-node reads beside the leak's share of explained events, so that a slope dominated by noise is visible before it is priced.

### 6.6 Count
2/2, 8/14 (16 by the every-sentence convention). Agreed. With S1's repair the count does not change, because CO5's chains are already index roots.

---

## 7. CY6: one family of bounded-branch memories

### 7.1 Strongest form
Each learned block holds a forward filter over a regime index, projected onto retained slots, one fresh candidate and a dormant set. A belief tier matures slot moments on all admitted evidence. A selection tier, a twin of each slot's moments stepped only on reader-typed sites, decides every structural event, so structure is need-free per path with no retired branch, dual label or reset table. A newborn lumps if it duplicates a slot, is dropped on reader-typed rejection, and is promoted only if it beats the best retained slot. At capacity the least-abundant slot goes dormant, never away. Dormant slots never age and are recalled by exact evidence through the birth kernel, at a barrier that grows with the log of the dormant set, not with time. The birth hazard (survival law) and the return floor (Fixed-Share in information time) are learned peers. Co-stimulation is typed per sensor and physical subspace, so his face while she speaks lasts. The self-index uses phase-sensitive features only, so a party following her display is never booked as her (C4). Eight coordinates place CW5, CX6's ℛ♯^R, CX5, Fixed-Share, MPP, Forget-me-not, run-length filters and IMM.

### 7.2 Prior work
- **Credited and correct:** P4 and C9 (the seed bank, with its clocks named as the difference), Fixed-Share, MPP, switching codes, Forget-me-not (checked), ART, latent-cause DP mixtures, run-length filters, IMM, Runnalls (checked), cure models, Ville, double-talk detection, Bayesian model reduction.
- **Not credited:**
  - **Storage strength against retrieval strength** (Bjork and Bjork's "new theory of disuse", 1992; prior reading): storage never decreases, and retrieval strength is lost by competition among items, not by time. CY6's "dormant slots never age; recall barrier grows with crowding" is this theory, made Bayesian.
  - **Silent engrams** (Ryan, Roy, Pignatelli, Arons and Tonegawa, Science 2015, checked; named "silent" by Roy et al. 2017): amnesia as retrieval failure, with the trace kept and reactivable. This is the neuroscience counterpart of dormancy.
  - **Task-free expansion with retained experts** (CN-DPM, Lee, Ha, Zhang and Kim, ICLR 2020, checked): a DP mixture of experts that expands on novelty and never deletes an expert. This is the closest ML counterpart to the promotion-plus-retention part.
  - **Specialist ("sleeping") experts** (Freund, Schapire, Singer and Warmuth, STOC 1997, checked): experts that abstain on some rounds while keeping their weights. This is the online-learning form of a slot that is kept but not competing.

### 7.3 What survives as new
- Structure decided on a provenance-typed twin of the moments, beliefs on all evidence.
- Recall through the birth kernel with an information-weighted prior over dormant slots, and no clock anywhere in dormancy.
- The floor and the survival hazard as learned peers on one information clock (Prop. T′).
- Physics-only tolerance, with the separation of physical echo from behavioural following shown on an equation check (C4). This is the cleanest answer the line has given to "his mimicry not taken for hers".

### 7.4 Expressivity
Real: M_b + 1 active alternatives, a library of matured ones, returns after displacement at a bounded barrier, and forgetting curves from exponential to power law with a plateau. Against modern Hopfield networks and attention: recall is attention over dormant keys whose weights are written back as priors, and the key set changes only by novelty. No standard memory has that.

### 7.5 Objections and repairs
- **CY6-S1 (serious; contradiction with CY2, and a dominated reference). The selection tier is the c = 0 vertex.**
  - *Problem.* The selection tier steps on sites with supp G_s ⊆ R(b) only. For a label-∅ block that means ungated sites only, so CY6 keeps the positivity corner (§3.7: "frozen structure, sharpening beliefs") and pays Prop. PR's 1/(1 − g) in speed of structural change, which CY6 itself calls "the main cost of the reference" at one person's scale. CY2 shows the same per-path guarantee at c = 1, with neither the corner nor the price (K3). The belief tier meanwhile defers to the host, so if the host thins at the actual gate (CY1), act-read beliefs carry need's past per path (CY1-S1).
  - *Repair (keeps the core).* Step the selection tier on every untainted site, with gates outside R(b) held at 1 (CY2's RK). For label-∅ blocks whose admitted sites are untainted, the two tiers then coincide and are stored once, which CY6's shapes table already allows. The tier split survives only where it is still needed: tainted sites, and need-labelled blocks under thinning. Dormancy, novelty, recall, the information clock and the self-index are untouched.
- **CY6-m1. Credits.** Bjork and Bjork; silent engrams; CN-DPM; specialist experts. The recall barrier log(1/(π·a·v̄_k)) is MPP's regret term for mixing over past posteriors; say so.
- **CY6-m2. Recall cost over months.** Recall evaluates |𝓓_b| log-evidences per reactivation, and Prop. P bounds |𝓓_b| by the number of novelties, which grows over a life. *Repair:* recall over the top-k dormant keys by a cheap first-stage score (the dormant set's own attention), with the remainder's mass booked in A1. It is a read-time cost, so no rule changes.
- **CY6-m3. v_k ∝ information explained while retained is rich-get-richer.** A slot that was dominant in a long early regime crowds recall of shorter later ones forever. *Repair:* nothing in the core changes. State the bias in §10 and give the commit a row with a flatter recall prior (v_k^γ with γ learned per pool, γ = 0 uniform), priced like any configuration.

### 7.6 Count
2/2, 8/14. Agreed: dormant slots are components of the existing index root.

---

## 8. How the designs join, and the count with each

### 8.1 Joins and special cases
- **CY1 is the host,** and it contains CY3's reads (its §2.7 is CY3's L-reads, with marks kept as (s, π) where CY3 uses the log-ratio), CY4's (C) level and NO-EDGE, CY5's typing and its predecessor's frontier, and CY6's family at casualty rule "delete".
- **CY6 ⊃ CY1's (FAM).** CY1's family is CY6 with "delete" for "dormant", a held or germline naive rule, and the floor per reactivation rather than per unit of information.
- **CY2 settles the seam among CY1, CY3 and CY6** (§1.2). Exclusion (CY3's RT(f), CY6's selection tier, CY1's design statistics, CY5's age on copy agreement) is the c = 0 vertex. CY1's class-2 thinning and CY6's belief tier are the actual gate. CY2 is c = 1. CY2's Prop. RESP is CY1's (RESP) restricted to the label, and Prop. NEST says records under more needs are sub-records of those under fewer.
- **CY3 and CY1 carry one log ratio** (ι_t = ℓ^act_t). CY3's PTR is CY1's, CY2's and CY6's max(conformal, physical) inside 𝔈 (CY3-S2).
- **CY4 ⊃ CY1's certificate:** NO-EDGE is Prop. NI at full satiation, and CERT^σ(a) is Prop. S's common-storage level. Under CY2, CY4's lifted vertices are needed only at readers and the act.
- **CY5 and CO5's race** are two members of one timing family (CY5-S1). CY5's (AGE) on copy agreement is RT(c) at c = 0. Under CY2, actual-copy tokens are exposure at cell 𝔡 = 0 and could book age at 1, which is the same seam in timing.
- **CY6's self-index and CY1's (SELF)** are the same physics-only regressor. CY6's C4 is the check CY1 lacks.

### 8.2 The count with each design in the join (CCJ3's convention)

| Design | Write rules | Kinds of state | Exceptions (folded / apart) | My reading |
|---|---|---|---|---|
| CY1 | 2 | 2 | 8 / 14 | agreed |
| CY2 | 2 | 2 | 8 / 14 | agreed; it removes fields (w^R, τ^R_∘, θ^ν, the retired branch) |
| CY3 | 2 | 2 | 8 / 14 (+1 if RT(f) is apart) | agreed; under RK, RT(f) is not needed |
| CY4 | 2 | 2 | 8 / 14 (15 if the certificate's condition is apart) | agreed; all reads |
| CY5 | 2 | 2 | 8 / 14 (16 by the every-sentence convention) | agreed; with CO5's race joined, still 2/2 |
| CY6 | 2 | 2 | 8 / 14 | agreed; dormant slots are components of existing index roots |

The join stays one operation with every design. None adds a rule or a kind.

---

## 9. Picks, strongest operations, slots for round CZ

**Most original: CY5** (§6.3). **Boldest: CY2** (§3). Seconds: CY3 for originality; CY6 for boldness.

**Strongest operations.**
- CY2's RK: one record per memory, gates outside its readers' label held at one, a response inside it. This is the reference the seam needs.
- CY6's family with dormancy and a provenance-typed structural tier, run under RK.
- CY5's normalised three-mode timing site with its cold limit, joined with the join's race.
- CY4's lifted polytope with per-mode storage, and noninterference on the labelled graph across commits.
- CY3's mark as a log-ratio with its envelope, for class-1 and need-labelled blocks.

**Proposed slots for round CZ (a deepening round; six).**

| Slot | Deepens | Content |
|---|---|---|
| **CZ1** | CY1 + CY2–CY6 (the join) | **The join written once with round CY's parts.** CY2's RK as the site map for every class-2 block (c = 1 outside the label, a response inside), so CY1's "class 2 by sampling" and CY6's tier split collapse where sites are untainted. CY6's family with dormancy as what lasts. CY5's timing joined with CO5's race as one family. CY4's certificate and NI. CY3's reads with RT(f) as a row. Every credit of this critique. The final count, apart and folded |
| **CZ2** | CY2 | **Need's selection where IS-9 allows it.** Need-conditioned perception as a response over a need-free feature stream (T_comp = ∅), so salience selects what is scored without tainting shared memories. Need-labelled memories grown by the commit along the label lattice (NEST). What the brief's "selects what it perceives, remembers and does" can and cannot express under RK, against three-factor plasticity and incentive learning, priced at K10's scale |
| **CZ3** | CY5 + CO5 | **One timing family.** CO5's occupancy race as the OR node's Markov (phase-type) corner, CY5's IG arcs, AND and restart as members, with an age-memory (resume) mode. Which one the act reads, and how occupancy flips are events. Token typing under RK (copy agreement against c = 1). Credits to CT-NOR, NetRate and SPN execution policies |
| **CZ4** | CY6 | **Dormancy as storage against retrieval strength.** CY6 under RK. Recall cost and crowding over months, with a top-k dormant read. The recall prior's rich-get-richer bias as a learned exponent. Relation to Bjork's theory, silent engrams, CN-DPM and specialist experts. When M_b > 1 and recall pay at one person's data scale |
| **CZ5** | CY4 | **Noninterference, flow-sensitive.** Prop. NI on the product of the labelled graph with the structural automaton, to cut false failures on a dense join. Commit edges and in-law edges. The vertex count when RK removes gate derivatives from learners. Credit to Denning and Denning and to flow-sensitive typing |
| **CZ6** | CY3 + the ladder | **What can extend the own-voice bound beyond her solo record.** A physical echo-path model with certified out-of-family error, or a private test if a divergence statement is wanted. CY3's marks restricted to class-1 and need-labelled blocks under RK. What the ledger then reports over a life |

If one slot must wait, CZ6 can fold into CZ1 as a row. CZ1 and CZ2 should not wait: the seam of §1.2 is settled only in the host, and CZ2 is where RK's one expressive loss is answered.

---

## 10. Sources

**Checked this session (record, abstract or summary, by web search):**
- Simma, A., Goldszmidt, M. et al. (2008). CT-NOR: representing and reasoning about events in continuous time. *UAI 2008*, 484–493 (arXiv 1206.3280).
- Gomez-Rodriguez, M., Balduzzi, D. and Schölkopf, B. (2011). Uncovering the temporal dynamics of diffusion networks. *ICML 2011* (arXiv 1105.0697).
- Devriese, D. and Piessens, F. (2010). Noninterference through secure multi-execution. *IEEE S&P*, 109–124 (default-value substitution confirmed through a later formalization of the scheme).
- Ajmone Marsan, M., Balbo, G., Bobbio, A., Chiola, G., Conte, G. and Cumani, A. (1989). The effect of execution policies on the semantics and analysis of stochastic Petri nets. *IEEE TSE* 15(7):832–846 (race policy; age memory, enabling memory, resampling).
- Lee, S., Ha, J., Zhang, D. and Kim, G. (2020). A neural Dirichlet process mixture model for task-free continual learning. *ICLR 2020* (arXiv 2001.00689).
- Freund, Y., Schapire, R. E., Singer, Y. and Warmuth, M. K. (1997). Using and combining predictors that specialize. *STOC*, 334–343.
- Ryan, T. J., Roy, D. S., Pignatelli, M., Arons, A. and Tonegawa, S. (2015). Engram cells retain memory under retrograde amnesia. *Science* 348(6238):1007–1013; Roy et al. (2017), *PNAS* ("silent engrams").
- Chopin, N. (2002). A sequential particle filter method for static models. *Biometrika* 89(3):539–552.
- Denning, D. E. and Denning, P. J. (1977). Certification of programs for secure information flow. *CACM* 20(7):504–513. Hunt, S. and Sands, D. (2006). On flow-sensitive security types. *POPL*, 79–90.

**Prior reading, not re-checked:**
- Lewis, P. A. W. and Shedler, G. S. (1979), thinning; Hájek (1964), Poisson sampling; Newton, M. A. and Raftery, A. E. (1994), the weighted likelihood bootstrap, *JRSS-B* 56; Lindvall (1992), *Lectures on the Coupling Method*; Wager, Wang and Liang (2013).
- Frémaux, N. and Gerstner, W. (2016), neuromodulated STDP and three-factor rules, *Front. Neural Circuits*.
- Grabisch, M. and Roubens, M. (1999), interaction indices; Hoeffding (1948), the ANOVA decomposition; Harsanyi (1963); Shapley (1953).
- Boyd, S., El Ghaoui, L., Feron, E. and Balakrishnan, V. (1994), *Linear Matrix Inequalities in System and Control Theory*, §4.3; Tarbouriech, S., Garcia, G., Gomes da Silva, J. M. and Queinnec, I. (2011), *Stability and Stabilization of Linear Systems with Saturating Actuators*; Zames and Falb (1968); Kempe, Kleinberg and Kumar (2002), temporal networks.
- Schrödinger (1915); Tweedie (1957), the inverse Gaussian; Nodelman, Shelton and Koller (2002).
- Bjork, R. A. and Bjork, E. L. (1992), a new theory of disuse; Bousquet and Warmuth (2002).
- Dwork, C. and Lei, J. (2009), propose–test–release (the private test).

**Repository:**
- round CY's 00-brief.md and CY1–CY6;
- critic-CCX2.md in full; the summaries and CY slot tables of critic-CCX1.md and critic-CCX3.md; CX6 §§0–0.1;
- report.md (summary, the CY plan, Report 100);
- op-round-CO/CO5 (the race) and op-round-CP/CP1 (its place in the join).

No dataset or code was downloaded. No experiment was run.
