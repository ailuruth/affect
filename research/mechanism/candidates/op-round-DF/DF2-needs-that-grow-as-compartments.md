# DF2: Needs that grow as compartments. A need block is a well-mixed compartment with a volume. Refining a need divides the compartment. Concentrations, rate constants and the gate copy; amounts, intake and the cost unit split. The children come apart only as far as a learned, need-free routing feeds them differently.

**The core, in one line.** DE6's rule, *levels copy, measures split*, is the old physics of a dividing compartment. Concentrations are intensive (levels). Amounts and zero-order inflows are extensive (measures). If the cost unit ω of DE6 is read as the compartment's volume, then one rule does four jobs:
- it is GROW's unit split;
- it makes the split body flow an exact embedding of the parent's flow;
- it leaves every rate constant, satiated set and certified rate unchanged;
- it makes the body-and-needs contraction condition invariant at the move.

Round DE left two templates for refining a need block:
- CCDE1's: c\*/2 and 2k₁, with amounts halved;
- CCDE3's: copy c\* and k₁, and split the reserve.

They are the same template written in two charts: amounts and concentrations. Read literally in one chart, the second fails (check D2).

**What else this design adds.**
- **Prop. ROUTE.** A routing of intake over children that is consistent under refinement must be measure × level. That is a mixture posterior, and the rational-inattention form a third time.
- **Prop. APART.** The children's gap is bounded by how differently her world feeds them.
- **Need-free refinement evidence:** split and merge of an intake-weighted mixture over need-free content features.
- **Need blocks in the joint contraction statement.**
  - Each block gets a matrix-measure certificate on a declared region. A chart result: the linear chart certifies deficit, a power chart certifies near rest, and no constant chart certifies refill.
  - JOIN is restated with matrix measures. Its Schur condition is invariant under the split, and after divergence it becomes an ω-weighted harmonic condition.
- **Θ derived from provenance.**
- **`ache.ages`'s place.** The reserve's weight ϑ_b in the gate is left as that switch's place. No theorem depends on it except HOLD′'s floor, which is given as a function of ϑ_b.

**Count:** 2 write rules, 2 kinds of state. Nothing is added to either.

Designer DF2, round DF (a deepening round; full pace), 2026-12-14. Slot (00-brief.md, DF2 row; deepens DE2 × DE6): *needs that grow in the body. Need-block templates instantiated when a need is refined: what the children copy and what they split (reserve, intake, unit). Intake routing over children learned need-free; refinement evidence need-free. Need blocks inside the joint contraction statement. The rate box derived from provenance. The reserve's weight in the gate written as `ache.ages`'s place, not decided.*

**Read (binding).**
- Round DF's 00-brief.md in full; problem-core-operation.md.
- report.md: the summary after round DE, and Report 107.
- DE2 and DE6 in full.
- The three round-DE critiques: CCDE1 §2, §6, §9; CCDE2 §3, §7; CCDE3 §3, §7, §8.

**Independence.** I opened no other round-DF design.

**Primary source checked this session** (web search; record and abstract only, nothing downloaded):
- Duso, L. and Zechner, C. (2020), *Stochastic reaction networks in dynamic compartment populations*, PNAS 117(37): 22674–22683 (arXiv 2002.00931). Reaction networks inside compartments that divide, merge, arrive and leave, with contents partitioned at division. It is the nearest prior operation to this design's grammar (§9).

Everything else is either prior reading, marked so in §13, or credited as the round-DE critics reported it.

**No validation.** No simulation, scripted partner, gate or benchmark was run. The equation checks D1–D8 are in /tmp/claude-0/df2/ (c2.py, c3.py, c3b.py; §12). They are vector-field evaluations at a point, matrix measures on grids of frozen Jacobians, eigenvalues of comparison matrices, and a boundary-flux identity. None of them models her, another party or a situation.

---

## 0. Every serious objection against DE2 and DE6, answered

| # | Objection | Answer | Where |
|---|---|---|---|
| **CCDE1 S1 (DE2)** | JOIN puts the body's log norm beside the need block's eigenvalue at rest. The block's Jacobian depends on state (∂ḃ/∂b = k₁(a − c\*) > 0 in transients) and has no uniform metric. So JOIN is a local statement presented as a lifelong one | **Accepted, and repaired with matrix measures on declared regions (Prop. BLOCK, JOIN′).** Each block gets a certificate −c_j = max over a region's frozen Jacobians of μ_P(J), in one constant norm for that region. The averaged incremental Jacobian lies in the convex hull of the frozen ones, so the vertex logic of DE2's SW-N applies. **A finding (D1):** CCDE1's proposed (a, ln b) chart *fails* in deficit (a < k₂/k₁, a frozen saddle). The linear chart certifies deficit (0.230 on the test block, equal to the slowest frozen rate). A power chart b^{1/2} certifies near rest (0.124). No constant chart certifies refill transients (a > c\*, small reserve). So the block's rate is a per-region certificate, with a chart-switch cost between regions and an *uncertified share* as the read. That share generalises DE2's loop band. JOIN′ then uses these matrix measures, and its Schur form is invariant under refinement (D4) | §5 |
| **CCDE2 S1 (DE2)** | SW-L and SW-N are positive-systems theory (Mason–Shorten, Rantzer: linear copositive Lyapunov functions), compartmental ℓ1 contraction (Jacquez–Simon; Coogan–Arcak; Como et al.) and the record's CX3 (incremental LDI; Molchanov–Pyatnitskiy) | **Adopted as written.** The credits are in §9. SW-N's 𝒦₁ is the cooperative (Metzler) case. DE2's novelty item 2 is narrowed to the typing: the norm is built from the graph and Θ because provenance makes copy and lived body different systems. This design adds one more typing in the same spirit: a need block's norm is per region and per chart, because no constant norm covers a need's whole cycle (§5.1). The count does not change | §5, §9 |
| **CCDE3 S1 (DE2)** | The rate box Θ is a declared table of 2\|ℛ\| numbers, and the certified rate and every copy's fidelity depend on it | **Repaired as asked, with one scalar fewer (Prop. BOX).** Θ = θ_decl + B_pop(ε) + B_liv(ε). B_pop is the offline population posterior's simultaneous credible box. B_liv is the credible box of the lived refinement's own prior, whose scale τ_liv the commit already uses to fit θ_liv. So the only new scalar is the coverage ε, a hyperparameter of learning. c(Θ(ε)) and the clipping share of θ_liv are reads. Need-block constants are θ_decl, so the need part of Θ is a point. Refinement leaves Θ unchanged, because children run the parent's concentration constants | §6 |
| **CCDE1 S1 (DE6)** | The growing electorate has no place in the body. Children "come apart" only if the network gains species, and (R) must hold for the body flow as well as for the read | **Repaired: the template is the compartment split (Prop. VOL).** Children are new disjoint blocks. Concentrations are copied, and amounts and zero-order inflows split by volume share. The parent's flow is the invariant diagonal of the children's flow, so (R) holds for the body flow exactly (D2: error 0). CCDE1's c\*/2, 2k₁ form is this split in amount units (D2: error 0) | §1–2 |
| **CCDE2 S1 (DE6)** | Theorem ACT is Matějka–McKay's prior-weighted logit, whose duplicate-option property is (A3) | **Credited, and used.** The same form appears a third time here: the intake routing over children is forced to be measure × level by the same splitting requirement (Prop. ROUTE). Matějka–McKay are credited for the form. Ortega–Braun are credited for the free-energy reading, and Gul–Natenzon–Pesendorfer and Echenique–Saito for the axiomatics. For the routing, the mixture-model posterior is credited (Bayes' rule with weights as a measure). "Levels copy, measures split" on acts is RI's duplicate result. What stays the line's is seeing one law at three places (needs, acts, intake), and the body reading of the measure as a volume | §3, §9 |
| **CCDE3 S1 (DE6)** | In the join nothing can make two children's deficits come apart, so growth is vacuous and the grammar merges them back | **Repaired: divergence is generated by a learned, need-free routing (§3), and is bounded by it (Prop. APART).** The children's concentration gap obeys the block's incremental dynamics driven by the routing difference \|r_c/ω_c − r_{c′}/ω_{c′}\|·ε_f. It is zero when her world feeds them alike, and grows exactly as far as it feeds them differently. The routing's evidence for a split is need-free (§4) | §3–4 |
| **Slot item: `ache.ages`** (CCDE3 m1 on DE2) | The gate reads the reserve, so urgency grows with the deficit's age. That is the switch's place, unmarked | **Written as the place, not decided (§7).** The gate reads ℓ = (1, ϑ_b). History reaches the gate by two channels: (i) through the regulated species, as the reserve's recycling flux drains (declared body physics, set by k₂, δ_a, k₁ and intake; D6); (ii) through ϑ_b. ϑ_b is a level (it copies at refinement) and the operator's. Every theorem here holds for every ϑ_b ∈ [0, 1]. HOLD′'s structural floor on b° is given as a function of ϑ_b (D5). DE2 had set ϑ_b = 1 implicitly; that is withdrawn to a symbol | §7 |

**Minor objections, answered.**

| Objection | Answer |
|---|---|
| CCDE1 m1 (DE2): K must be convex and forward invariant | The mass bound T_c ≤ max(T_c(0), ē_max,c/min(δ_a, δ_b)) gives a convex top. Each region R_m of §5 is a box, hence convex. Region exit is a read, never assumed away (§5.2) |
| CCDE1 m2 (DE2): COST is partly linearised; "fixed rate" should read "fixed turnover" | Accepted. Only AREA is called exact here (§2.3) |
| CCDE1 m3 (DE2): AREA is signed; projection jumps | AREA is stated between projection events, with ∫\|Δa\| ≤ 2δ_bβ/(ωs) on the underdamped branch, as CCDE1 gives (§2.3) |
| CCDE1 m4 (DE2): the projection's norm in unequal weights | Each child's block norm has equal (a, b) weights wherever COPY-NET's norm reaches need species. The family's norm is the volume-weighted sum of child norms (§5.3) |
| CCDE1 m5 (DE2): report c_𝒦 beside the floor | Done (§6) |
| CCDE2 m1–m4 (DE2) | Ang–McMillen (logarithmic integrators), Teramae–Tanaka (common-input phase), Craciun–Feinberg and Joshi–Shiu (fully open networks), and Russo–di Bernardo–Sontag 2013 (networked contraction) are credited (§9). COST is "in the spirit of" Lan et al. Rhythm rows are DF3's slot and the face is DF6's: untouched here |
| CCDE1 S1's side note (DE6): GROW (a)'s injectivity uses the hazard gate, not DD2's half-space gate | Not needed here. Gate copying holds by construction, since concentrations, ℓ, c\* and g are all copied (§2) |
| CCDE1 m4 (DE6): residual blocks after a unit change | No unit change happens after the move in the body (§2.4). New residual blocks start at DC3's CENTRE, as DE6 |
| CCDE3 m1 (DE6): refinement evidence must be need-free | §4: split and merge evidence reads only (E)'s content features and the need-free intake signal, never x, gates or deficits |
| CCDE3 m2 (DE6): a coordinate that never closes keeps its share unit | In the body this is not a defect. It is the family's measure, and it is conserved by design. DE6's UNIT restoration at closure is not act-neutral in the body: it changes a child's concentration intake, so it is withdrawn as a grammar move (§2.4). Whether a family's total weight may change is a place, not a grammar move (§11) |

---

## 1. The objects, and the one reading that joins DE2 and DE6

### 1.1 Objects (only what changes from DE2)

| Symbol | Shape | Meaning | Class |
|---|---|---|---|
| f ∈ 𝔉 | finite set | declared need families (DE2's need blocks) | structural (C2; Principle 2) |
| 𝒫_f(t) | finite set of cells | the learner's current refinement of family f; DE6's O_t restricted to f | learned (commit grammar) |
| x_c = (a_c, b_c) | ℝ²_{>0} per cell, per compartment | **concentrations** in cell c | state (kind 1) |
| ω_c | ℝ_{>0} | cell c's volume, which is also DE6's cost unit; Σ_{c∈𝒫_f} ω_c = ω_f, with ω_f = 1 per declared family | structural; set only at grammar moves |
| n_c = ω_c x_c | ℝ²_{>0} | amounts (derived, not stored) | read |
| ψ(o) | ℝ^{d_ψ} | need-free content features of the world from (E)'s world model | the perceive step's |
| ε_f(o) | ℝ_{≥0} | intake signal at family f's port, from DE2's need-free intake map ε_φ (amount per unit time) | the perceive step's |
| (π_c, η_c) | measure; level | the routing mixture's weight and component parameter for cell c | learned need-free (§3) |
| ϑ_b | ℝ_{≥0} per family | the reserve's weight in the gate, ℓ = (1, ϑ_b) | **`ache.ages`'s place** (§7) |

DE2's θ = θ_decl + θ_pop + θ_liv, A, Θ, b°, the face, the oscillators and the body block are unchanged. Need constants (k₁, k₂, δ_a, δ_b, c\* = (k₂ + δ_b)/k₁) are θ_decl, **in concentration units**, one set per family.

### 1.2 The forward map on a cell

In concentration coordinates, cell c of family f, in compartment R:

  ȧ_c = r_c(o_t)·ε_f(o_t)/ω_c + β_{f}(x_B)/ω_f − δ_a a_c − k₁a_cb_c + k₂b_c,
  ḃ_c = k₁b_c(a_c − c\*).

Here:
- r_c(o) ∈ [0, 1], with Σ_{c∈𝒫_f} r_c = 1, is the learned routing of world intake (§3);
- β_f(x_B) ≥ 0 is the amount flux from the body into the family's regulated species (zero if the body feeds none), split over cells by volume, so it arrives in every cell at the same concentration rate;
- the gate is μ_c = g_f([c\* − a_c − ϑ_b b_c]_+), with g_f and its parameter v_f copied (DE6 GATE);
- the cost is ℓ_S = Σ_{c∈S} ω_c μ_c (DE6);
- the body reads the family through the **volume-weighted regulated level** ā_f := Σ_c (ω_c/ω_f) a_c (typing B′, §2.2).

In copies at R ∌ c, HOLD′ replaces r_cε_f/ω_c by the held concentration intake ē = δ_a c\* + δ_b b° (copied), and projects onto ∏𝒮_c (§7.3).

### 1.3 Why volume, argued

DE6 proved that a refinement must split the cost unit and copy the gate. DE2 typed every need constant as θ_decl, so that all compartments share satiated sets. The only way to split *something* while copying *every* rate constant and satiated set is a quantity that converts amounts into concentrations. In mass action that quantity is the volume. It is not one structural choice among many: it is the only extensive scalar a well-mixed mass-action block has. Taking DE6's unit to be that volume is the structural choice. It is argued three ways:
- **Parsimony:** one measure per cell instead of two (a unit and a volume) that the grammar would then have to keep in step.
- **Cost per unit of body:** a cell's weight in ℓ_S equals the amount of body it regulates.
- **FIELD:** DE6's Cor. FIELD needs one measure on the learned need space Z, and the family's volume is that measure.

---

## 2. The template: what children copy, what they split

### 2.1 Prop. VOL (division is an exact embedding)

**Statement.** Let a cell c with concentration x and volume ω be replaced by children c′, c″ with:
- x_{c′} = x_{c″} = x and ω_{c′} + ω_{c″} = ω;
- the same concentration constants;
- routing r_{c′} + r_{c″} = r_c, with r_{c′}/ω_{c′} = r_{c″}/ω_{c″} = r_c/ω (proportional routing).

Then:
- **(a)** the diagonal {x_{c′} = x_{c″}} is invariant, and on it each child follows the parent's concentration flow;
- **(b)** the amounts n_{c′} + n_{c″} follow the parent's amount flow exactly;
- **(c)** ā_f, the gates, ℓ_S and every injection into the body are unchanged at every time;
- **(d)** this holds for **any** mass-action block, any graph and any ϑ_b. It is the compartment-division identity for intensive mass action.

*Proof.* Mass action with concentration constants is homogeneous of degree 0 in volume. Only zero-order terms carry 1/ω, and those are matched by proportional routing and by the body flux's volume split. (a) and (b) follow. (c) follows because the gate is a function of x, and ω_{c′}μ + ω_{c″}μ = ωμ. ∎

*Check D2:* the amount-sum error is 0.0. CCDE1's amount-chart template (c\*/2, 2k₁, halved amounts and intake) reproduces the parent's amount flow with error 0.0.

**The naive reading fails (check D2).** Split *amounts* while keeping c\* and k₁ in the *same* units, which is CCDE3's template read literally in one chart. A parent at rest then has a child with ȧ = +0.227, ḃ = −0.227: the child leaves the parent's rest at the move, and (R) fails for the body. The two critics' templates are one template once the chart is fixed.

**This is the body form of GROW (DE6).**

| | level (copied) | measure (split) |
|---|---|---|
| need block | a, b; k₁, k₂, δ_a, δ_b, c\*; ℓ = (1, ϑ_b); g, v; HOLD′'s b° and ē (in concentration) | volume ω (= DE6's unit); amounts n; zero-order intake; body flux β |
| routing (§3) | component parameter η | mixture weight π |
| act (DE6 ACT) | tilt e^{−Λ/α} | habit π_hab |

### 2.2 Typing B′ (body ↔ family, refinement-consistent)

- A body reaction that reads a family's regulated species reads ā_f (volume-weighted), as reactant or catalyst. It removes amount from each cell in proportion to ω_c a_c.
- A body flux into the family is split by volume.
- **Why volume and not routing:** body-internal fluxes carry no world content, so a content-based routing has nothing to read. Volume is the only content-free split under which VOL holds.
- b_c appears in no reaction outside its cell (DE2 typing B, per cell).

So ι_a, DE2's injection from need blocks into the body, becomes ι_a = |ā_f^{[R]} − ā_f^•|. At the move it is unchanged. After the move it is the volume-weighted average of the children's gaps.

### 2.3 AREA per child

Each child has ḃ_c = k₁b_c(a_c − c\*) with the parent's k₁, so DE2's AREA holds per child, in concentration-time:

  ∫(a_c^{[R]} − a_c^{[R′]}) dt = (1/k₁)[ln(b_c^{[R]}/b_c^{[R′]})].

The family's leakage to the body is the volume average:

  ∫Δā_f dt = (1/k₁) Σ_c (ω_c/ω_f) [Δ ln b_c].

At the move this equals the parent's. In amount units each child's budget is (ω_c/ω_f) of the parent's, which is CCDE1's "the 1/k₁ budget halves per child". AREA is the one exact statement. It holds between projection events. On the underdamped branch, |·| is bounded by ∫|Δa| ≤ 2δ_bβ/(ωs) (CCDE1 m3), where ω is SHAPE's frequency, not a volume.

### 2.4 The grammar on cells (moves of the existing commit; no rule added)

1. **Split** (DE6's refinement): VOL at the current state, with volume shares ω_{c′}/ω_c = π_{c′}/(π_{c′} + π_{c″}) taken from the accepted mixture split (§4). Why these shares: they give each child, in expectation over her world, the parent's concentration intake E[r_cε_f]/ω_c. So a refinement creates no chronic deficit by itself. With equal halves and unequal routing, one child would be underfed for good purely because of how the learner partitioned. That is granularity creating need, which GROW's spirit forbids.
2. **Merge** (DE6's inverse): the amount-conserving merge, which takes the volume-weighted average concentration. It is act-preserving exactly at a tie, and Lipschitz in the children's gap otherwise. *Which* cells merge is decided by need-free evidence (§4). *When* it executes is at a tie or with both cells closed (DE6 MERGE). The timing reads the state only to preserve the act. It never chooses the partition.
3. **Extension is a split.** Every family keeps one **residual cell**: the part of Z not yet resolved, which is the mixture's new-component mass. A new coordinate is born by splitting the residual cell. So DE6's extension move is VOL as well, and the family's measure is conserved by every move. New families are declared only (C2).
4. **No prune of an open cell, and no unit restoration.**
   - Deleting an open cell removes amount from her body. That is a change of her, not bookkeeping (DE6 §12).
   - DE6's UNIT (restoring a closed child's unit to 1) is not act-neutral in the body. It changes the child's concentration intake r_cε_f/ω_c, so it changes her future dynamics, even though the gate is 0 at the move. It would also let a family's total weight grow with the number of times it has been resolved.
   - Both are therefore outside the grammar. §11 says where they would sit.

### 2.5 The routing at the move

Proportional routing makes VOL exact. In practice the split is accepted because a *non-proportional* routing fits her world better (§4), so the children are born with the accepted routing:
- the state is continuous at the move (VOL), so the act is continuous at the move, which is (R);
- the flow changes, as it does at every commit of θ_liv.

DE6's (R) asks for exactly this: "once the children's deficits come apart … the act may change, continuously so."

---

## 3. Intake routing over children, learned need-free

### 3.1 Prop. ROUTE (the routing must be measure × level)

**Requirements.**
- (A1′) ratio form: r_c(o) = g_c(o)/Σ_{c′}g_{c′}(o), with g ≥ 0;
- (A2′) each cell's score depends on o only through ψ(o) and the cell's own parameters;
- (A3′) splitting a cell into two with identical content parameters, with its weight split, leaves every other cell's routing and the pair's total unchanged.

These force g_c(o) = π_c·h(ψ(o); η_c), with π a measure, split at refinement, and η a level, copied. The proof is DE6's ACT step 1 (a Cauchy equation in the weight).

Taking h as a likelihood gives the mixture posterior

  r_c(o) = π_c p(ψ(o) | η_c) / Σ_{c′} π_{c′} p(ψ(o) | η_{c′}).

*Check D7:* splitting one component with weights 0.4/0.6 leaves the other two routings unchanged, and the pair total is 0.5789 before and after.

**Credit.** This is Bayes' rule for a mixture, and the form is Matějka–McKay's prior-weighted logit with a likelihood in place of e^{v/λ} (CCDE2 S1). ToMe's log-size term is the same repair inside attention. A softmax over per-cell scores without π fails (A3′): a duplicated cell would double its intake.

**What the measure is.** π_c is fitted with intake-weighted EM: each tick's content ψ(o_t) is weighted by ε_f(o_t). So π_c = E[r_cε_f]/E[ε_f] is cell c's share of the family's intake. Every input is need-free: ψ and ε_f come from the perceive step, and nothing reads x, gates or deficits. The fit is an (E)-learner of the commit.

### 3.2 Prop. APART (how far children come apart)

Two children c, c′ of one family in one compartment see the same body flux (same concentration rate) and different world intake. Let the block contract at rate c_j in its region's norm (§5). Then

  ‖x_c(t) − x_{c′}(t)‖ ≤ e^{−c_j t}‖x_c(0) − x_{c′}(0)‖ + ∫₀ᵗ e^{−c_j(t−s)} |r_c/ω_c − r_{c′}/ω_{c′}|(o_s)·ε_f(o_s)·‖e_a‖ ds.

This holds while the pair's segment stays in the certified region.

- **At the move** the first term is 0.
- **The gap is generated only by her world feeding the cells differently** (per unit volume), and it forgets at the block's rate.
- **Children fed alike re-converge**, and the grammar may then merge them at a tie.

This is CCDE3's "deficits come apart exactly as far as her world feeds them differently", made a bound. It uses the region certificate of §5, so it inherits that section's limits: outside the certified region, APART holds only as AREA's budget.

### 3.3 The share drift (a read)

After the move, π_c drifts with her world while ω_c stays fixed. The read is

  s_c := (π_c/π_f) / (ω_c/ω_f).

- s_c > 1: the cell is fed more per unit volume than at its birth.
- s_c < 1: less.
- s_c → 0: her world has stopped feeding the cell. It then drains to its spent-reserve state (a → ε_basal/δ_a, b → 0) and stays open at weight ω_c.

What, if anything, should follow from s_c → 0 is not a grammar move (§2.4). It is listed in §11.

---

## 4. Refinement evidence, need-free

**The criterion.** The commit proposes a split of cell c, or a merge of two cells, of the routing mixture. It accepts the move by (E)'s penalised marginal-likelihood gain on the intake-weighted content record of the family:

  Δ𝓛 = log p(ψ-record | split mixture) − log p(ψ-record | current) − pen(Δdim),

with pen the commit's existing model-size price (DC3's grammar prices moves on residuals, and this is the same price on (E)'s side).

- **Credit.** Split-and-merge EM (Ueda, Nakano, Ghahramani and Hinton 2000); split-merge samplers for Dirichlet-process mixtures (Jain and Neal 2004); memoized online variational inference with birth and merge moves (Hughes and Sudderth 2013). All are prior reading.
- **Need-free.** The record is (ψ(o_t), ε_f(o_t)), both perceive-step outputs. No deficit, gate, reserve or tower value is read. So the partition records only what her world separates (CCDE3 m1).
- **What may still reach it.** Which o_t exist depends on what she did, and her acts depend on need. That is the line's shared filing question (CCDE2 on DE1; DF4's slot). The routing fit takes the line's conditional filing weight like every other (E)-learner. Nothing new is claimed here.
- **Act-neutral at the move,** by VOL and §2.5, whatever the evidence says. So the evidence cannot steer her act through the move itself, only through the continuous divergence that follows (APART).

**Illustration only, not a part.** If a family's intake-bearing content forms separable clusters in ψ, the learner may come to split the family along them, and cells may then open and close separately. Nothing in the operation says which clusters, or how many.

---

## 5. Need blocks inside the joint contraction statement

### 5.1 Prop. BLOCK (a need block's certificate is per region, and its chart matters)

The incremental Jacobian of a cell, averaged along the segment between two compartments, lies in the convex hull of frozen Jacobians over any convex region the segment stays in. μ_P is convex, so

  −c_m := max_{z∈R_m} μ_P(J(z))

certifies a uniform rate c_m on region R_m, for one constant norm ‖·‖_P. This is DE2's SW-N(c) logic, with Molchanov–Pyatnitskiy's caveat (CX3) that the best norm need not be quadratic.

The chart matters. In the power chart y = b^{1−s}/(1−s) (s = 0 linear, s = 1 logarithmic), the Jacobian of the cell is

  J_s = [[−δ_a − k₁b, (k₂ − k₁a)b^s], [k₁b^{1−s}, (1−s)k₁(a − c\*)]],

and a constant norm in chart s is a state-dependent norm in (a, b).

**Equation check D1** (test block k₁ = 1, k₂ = 0.5, δ_a = 0.2, δ_b = 0.3, c\* = 0.8; b ∈ [0.2, 2]; best quadratic norm over a grid; "frozen" is the worst frozen Re λ):

| Region | s = 0 (linear) | s = ½ | s = 1 (log; CCDE1's proposal) |
|---|---|---|---|
| deficit, a ∈ [0.1, 0.45] | **+0.230** (frozen −0.230: tight) | −0.012 | −0.318 (frozen +0.318: a saddle) |
| near rest, a ∈ [0.6, 1.0] | +0.001 | **+0.124** (frozen −0.150) | +0.006 |
| refill, a ∈ [0.9, 2.0] | −0.983 (frozen +0.983) | −0.157 | −0.208 (frozen −0.200) |
| the whole range, a ∈ [0.1, 2.0] | −0.983 | −0.157 | −0.328 |

Positive is a certified rate; negative means no certificate.

**What it says.**
1. **The log chart fails in deficit for a structural reason.** At a < k₂/k₁, det J₁ = −k₁(k₂ − k₁a)e^{ln b} < 0, a frozen saddle, so no constant norm in that chart can certify (D1: det −0.2). The linear chart certifies the same region, and tightly. So "write need blocks in (a, ln b)" is right for AREA, which is linear there, and wrong for contraction in deficit. **The budget's chart and the certificate's chart differ.**
2. **Refill transients are not certified in any constant chart tried.** In the linear chart, a > c\* with a small reserve is frozen-unstable: b grows as e^{k₁(a−c\*)t}, so two copies with different small reserves move apart in absolute terms. In the log chart the frozen Jacobians are Hurwitz, but no common quadratic norm was found. Whether a polyhedral or state-dependent metric certifies refill is left open. It is honestly a failure mode, and a read (§8).
3. **The edge** (b → 0 near a = c\*) has rate → 0 in every chart. That is DE2's EDGE, unchanged.

**The certificate for a block, as used.** Declare a small cover of regions {R_m} with charts and norms P_m. Each region is a box in (a, b), hence convex, cut by the mass bound T ≤ T_max (CCDE1 m1). Compute c_m once per family per commit. Children share the family's constants and the region cover is in concentrations, so **refinement never changes c_m**. One certificate serves all of a family's cells.

Between regions, the norm-switch cost is σ_{mm′} = √λ_max(M_{m′}, M_m) on the overlap, where M_m is P_m pulled back to (a, b). The Hespanha–Morse average-dwell bound (DE2 SW-F(d)) then gives a rate over stretches in certified regions. The read is the **uncertified share** u_c: the fraction of time either compartment's cell lies outside ∪R_m, which covers refill and edge. On that share only AREA's budget holds. This replaces and generalises DE2's loop band (CCDE1's repair, made concrete).

**Copies are mostly certified.** A held cell (c ∉ R) sits at (c\*, b°), inside the near-rest region whenever b° lies in its box. HOLD′'s floor (§7.3) and the region cover are chosen together. So uncertified time arises only in cells open in both compartments, which are driven by the same lived intake. Their gap is injected only through the body (ι_u, ι_θ via ā_f).

### 5.2 The forward-invariant top

On a cell, d(a + b)/dt = (concentration intake) − δ_a a − δ_b b. So T_c ≤ max(T_c(0), ē_max,c/min(δ_a, δ_b)) is invariant, with ē_max,c = sup_o r_c(o)ε_f(o)/ω_c + sup β_f/ω_f.

**The one thing refinement can worsen.** ē_max,c grows as ω_c shrinks while r_c can still reach 1: a small cell can be flooded by the whole family's intake burst. So finer cells may need a taller top box, and refill excursions grow. The read is the routing's concentration ratio max_o r_c(o)ω_f/ω_c. No cap is hand-set.

### 5.3 Prop. JOIN′ (body and cells, with matrix measures)

Norms:
- the body block in DE2's ‖·‖_𝒦 (tier L or N), with rate c_B;
- each cell c in its region norm, with rate c_c (the c_m of its current region);
- the family norm, the volume-weighted sum Σ_c (ω_c/ω_f)‖·‖_{P,c}, with equal (a, b) weights wherever COPY-NET's norm reaches need species (CCDE1 m4).

Couplings, as induced-norm suprema over the regions:
- **L_{Bc}** (cell → body), through ā_f: L_{Bc} = (ω_c/ω_f)L_{Bf}, a measure;
- **L_{cB}** (body → cell), through the volume-split body flux: L_{cB} = L_{fB}, a level.

Cells are disjoint (typing B′), so the comparison matrix is a star:

  M = [[−c_B, (L_{Bc})_c], [(L_{cB})_c, −diag(c_c)]].

It is Hurwitz iff (Schur complement; Metzler)

  c_B > Σ_f L_{Bf}L_{fB} · Σ_{c∈𝒫_f} (ω_c/ω_f)/c_c.

The joined rate is M's stability margin, in the weighted max-norm that M's Perron vector gives (credit: Russo–di Bernardo–Sontag 2013; Slotine 2003; the record's CW6). This answers CCDE1 S1: every diagonal entry is now a matrix measure in one norm, uniform over a declared region.

**Corollary (JOIN-GROW).**
- **(a) At the move,** c_c = c_f for both children, and the condition and the joined rate are unchanged. *Check D4:* −0.06949 before and after; the Schur value is −0.2 both ways.
- **(b) After divergence,** the family's term is the volume-weighted **harmonic** mean of its cells' rates. A small, slow cell (one near its edge, or uncertified) costs the joint certificate only in proportion to its volume. *Check D4:* children at rates (0.4, 0.1) with shares (0.6, 0.4) give Schur −0.425, so the join is not Hurwitz there. The failure is attributed by volume.
- **(c) The loop band of DE2** becomes the set of states where some cell's c_c ≤ L_{Bf}L_{fB}(ω_c/ω_f)/(c_B − rest). Its occupancy is the read.
- **(d) The act's loop** (DE3 EDGE-S's restoring rate near the edge, CCDE2's DE2 × DE3 seam) would add to c_c in the lived compartment only. It is offered to DF3 and not used here.

### 5.4 COPY-NET with cells

DE2's COPY-NET holds with c = M's margin in the joined norm, while every cell's pair segment lies in its certified region. Outside, the cell's contribution to the gap is bounded by AREA's budget, and the uncertified share u_c is reported beside the provenance floor and c_𝒦.

---

## 6. The rate box derived from provenance (Prop. BOX)

  Θ(ε) := θ_decl + B_pop(ε) + B_liv(ε), where
- **B_pop(ε)** is the smallest axis-aligned box containing the offline population posterior's simultaneous 1 − ε/2 credible region (per coordinate: marginal quantiles at a Bonferroni level, or a Laplace ellipsoid's bounding box);
- **B_liv(ε)** = {‖θ_liv‖_∞ ≤ z_{1−ε/(4|ℛ|)}·τ_liv}, where τ_liv is the scale of the prior the commit already places on θ_liv to fit it (its regulariser). τ_liv is a hyperparameter of learning that the line already has.

What follows:
- **One new scalar,** ε, a hyperparameter of learning. CCDE3 proposed two (r_liv, ε). Here r_liv is derived from τ_liv.
- **Reads:** c_𝒦(Θ(ε)) is monotone in ε. The clipping share of θ_liv's fit against B_liv is a read, as is the population box's width. c_𝒦 is reported beside the provenance floor sup‖ι_θ‖/c_𝒦 (CCDE1 m5).
- **Need blocks:** their constants are θ_decl, so their part of Θ is a point, and BLOCK's certificate is over states only.
- **Refinement:** children run the parent's concentration constants, so Θ and c_𝒦 are unchanged by growth.
- **Nothing in Θ is a designer's number per reaction any more.** What remains declared is body physics (θ_decl, Principle 2).

---

## 7. The reserve's weight in the gate: `ache.ages`'s place (nothing decided)

### 7.1 Two channels by which a deficit's age reaches the gate

The gate is μ_c = g([c\* − a_c − ϑ_b b_c]_+). During a sustained shortfall, b_c = b_c(0)·exp(−k₁∫(c\* − a_c)), so the reserve integrates the deficit. Age reaches the gate by two channels:

1. **Through the regulated species (declared body physics).** At quasi-steady a, a_qss(b) = (ε + k₂b)/(δ_a + k₁b). As the reserve drains, a moves from near k₂/k₁ toward ε/δ_a. *Check D6:* at ε = 0.05 the present deficit grows with age (a_qss: 0.477 → 0.250). At ε = 0.12 it shrinks (0.509 → 0.600). The sign is that of k₂/k₁ − ε/δ_a. So some dependence on history is unavoidable for any integral controller (CCDE3 m1), and its sign and size are set by declared rates and present intake, not by any switch.
2. **Through the gate's reserve weight ϑ_b.** It adds ϑ_b·b_c(0)(1 − e^{−k₁∫(c\*−a)}), which grows with the integrated deficit and saturates when the reserve is spent. ϑ_b = 0 removes this channel. DD2's ℓ = (1, 1) had ϑ_b = 1 without saying so.

### 7.2 Neutral statement

- ϑ_b is a **level**: it copies at refinement (GROW), so every cell of a family shares it.
- Every result in this design holds for every ϑ_b ∈ [0, 1]: VOL, ROUTE, APART, BLOCK (the gate is not in the flow), JOIN′, BOX, AREA, and GROW's half-space gate. The one exception is HOLD′'s floor (§7.3).
- So the operation leaves ϑ_b, and only ϑ_b, as the place where a deficit's age may add urgency beyond what her body's own chemistry already gives. **Its value is `ache.ages`'s, and the operator's.** The design carries it as a symbol.

### 7.3 HOLD′'s floor as a function of ϑ_b

On the boundary a + ϑ_b b = c\*, with held intake ē = δ_a c\* + δ_b b°,

  d(a + ϑ_b b)/dt = δ_b(b° − b) + δ_a ϑ_b b + k₁ϑ_b(1 − ϑ_b) b².

*Check D5:* the identity holds to 6·10⁻¹⁶. The minimum over the boundary is −0.600 at ϑ_b = 0, +0.260 at ϑ_b = ½, and +0.220 at ϑ_b = 1, all with b° = 1.

So the held set 𝒮_c is forward invariant iff b° ≥ max_{b on the boundary} [b − (δ_aϑ_b b + k₁ϑ_b(1 − ϑ_b)b²)/δ_b].
- At ϑ_b = 1 this is DE2's floor.
- At ϑ_b = 0 it is b° ≥ the largest reserve on the boundary, so the held reserve must sit at the top of the region.

Any ϑ_b keeps HOLD′ (with the projection binding more often below the floor). The switch moves a structural floor and never the existence of the hold. b°'s region and the near-rest certificate region (§5.1) are chosen together.

---

## 8. What it represents, bias, learning, cost, failure modes

**Expressivity.** On top of DE2, the body now holds a **variable number of need cells per family**, each an exact integral controller sharing the family's constants. Their partition is learned from need-free content and their occupancy is driven by a learned routing. The joined body can therefore:
- regulate finer and finer distinctions of what satisfies a declared need, with each distinction's deficit opening and closing on its own;
- represent within-family substitution at the body level. Cells compete for nothing, but their weights are shares of one family measure, so DE6's BORN substitute piece has a body counterpart: a resolved family weighs what the unresolved one did.

It still cannot hold body multistability or rhythm (DE2 §7.1). Within a family, the multiplicity of states lives in the number of cells and their separate open or closed status, which is new.

**Inductive bias.**
- Resolving a need never changes her at the moment of resolution (VOL).
- Distinctions in her needs become real in her body only as far as her world feeds them differently (APART).
- A family's total weight is invariant to how finely it is resolved (measure conservation).
- None of these is a behaviour.

**Learning.**
- The routing (π, η) is fitted by intake-weighted EM or variational Bayes in (E), with the line's filing weight.
- Grammar moves are accepted on Δ𝓛 (§4).
- θ_liv, A_liv and ψ_liv are fitted as in DE2, projected on Θ(ε).
- The adjoint through a cell contracts at c_c inside certified regions (dual norm) and is unbounded only on the uncertified share, which is visible.

**Cost.**
- Per cell: 2 species and one routing component.
- Per family: one region certificate per commit, independent of the number of cells.
- JOIN′'s Schur sum: O(number of cells).
- Split and merge proposals: one EM refit per proposal, on (E)'s side.
- DE6's residual blocks grow as Σ_{s≤r}C(n, s − 1) per refinement (DE6 §7.5), unchanged.

**Failure modes.**
1. **Refill is uncertified** in every constant chart tried (D1). Read: u_c. A state-dependent (control-contraction) metric is the repair to try (Manchester–Slotine, prior reading).
2. **Flooding small cells** (§5.2). Read: the routing's concentration ratio.
3. **Share drift** s_c → 0. A cell whose world stopped feeding it drains and stays open at its share. Read: s_c. Its consequence is a place (§11).
4. **Filing.** Routing evidence sees only what her acts led to. This is the line's shared defect, typed and not solved here.
5. **Merge timing.** Merges wait for a tie or closure. Children whose rests differ (s_c ≠ s_{c′}) rarely tie. They stay split and cost blocks but not act. Read: pending merges.
6. **Discretisation.** As DE2: VOL needs a positivity-preserving scheme. AREA holds between projections.

---

## 9. Against existing operations, in the original

| Operation | What it does when its index set is refined | What this design does that it cannot | What it does that this does not |
|---|---|---|---|
| **Softmax attention**; memory networks / NTM | a duplicated key or slot doubles its mass (red bus); no physical state behind a key | children that copy every level and split every measure, so the state and the act are unchanged at the move, and a contracting state behind each index | learned scores over many items, content addressing |
| **ToMe's proportional attention** (Bolya et al. 2023) | adds log s to the logits of a merged token | the same measure term derived for routing (ROUTE), with its physical reading as volume, inside a dynamical body | cheap merging inside a trained network |
| **Linear attention, S4, Mamba** | fixed state width; no division of a state coordinate | a state that grows by exact embedding (VOL), with a certified rate that growth does not degrade (BLOCK, JOIN-GROW) | long memory at fixed cost |
| **Delta rule, fast weights** | outer-product slots, no index-set consistency | exact integral regulation per cell, with AREA per cell | online associative storage |
| **Hopfield networks** | duplicating a pattern raises its log-sum-exp weight by log 2 | one rest per command per cell, partition-invariant weights | multistable recall |
| **Predictive coding, active inference** | preferences over outcomes on a fixed outcome space; hierarchical models can add states (structure learning), but nothing ties the act to be unchanged at the move | act-invariance at the move, need-free evidence for new structure, set points held by integral control rather than inferred | one variational objective |
| **Mixture models with split and merge** (Ueda et al. 2000; Jain–Neal 2004; Hughes–Sudderth 2013) | split and merge moves scored by likelihood; weights split, parameters copied and perturbed | the mixture drives a body: its posterior is the intake routing, and its weights set the volumes of controllers | richer partitions (nonparametric priors) |
| **Net2Net** (Chen, Goodfellow and Shlens 2016) | function-preserving widening | function preservation in continuous time for a nonlinear dynamical body (VOL), not only at one input | general architecture growth |
| **Compartment populations** (Duso and Zechner 2020; checked) | reaction networks in compartments that divide and merge, with contents partitioned at division; stochastic moment equations | division used as the refinement of a *need*, with the act-invariance it implies, need-free routing between daughters, and deterministic contraction certificates across the population | stochastic partitioning noise, compartment birth and death statistics |
| **Exact lumping** (Wei and Kuo 1969; Li and Rabitz 1989; prior reading) | conditions for a reduced linear map of a nonlinear system to be closed | the special, always-available lumping: the diagonal of a divided compartment, exact for any mass-action graph | general lumping |
| **Positive switched systems** (Mason–Shorten 2007; Rantzer 2015; Jacquez–Simon 1993; Coogan–Arcak 2015; Como, Lovisari and Savla 2015; Molchanov–Pyatnitskiy; the record's CX3) | common copositive (weighted ℓ1) Lyapunov functions; incremental LDIs; polyhedral norms where quadratic ones fail | credited as the content of DE2's SW-L and SW-N (CCDE2 S1). Added here: per-region need certificates and the chart finding of D1 | full generality |
| **Integral controllers** (Francis–Wonham; Ang–McMillen 2013, logarithmic integrators; Kim–Enciso; Briat–Gupta–Khammash) | the area identity of integral action | AREA per cell and its volume average across a refined family | antithetic and stochastic results |
| **Rational inattention** (Matějka–McKay 2015; Ortega–Braun; Gul–Natenzon–Pesendorfer 2014; Echenique–Saito 2019) | prior-weighted logit; duplicates split prior mass | the same form shown at a third place, the intake routing | information-cost derivation |

**New, as narrowly as I can state it:**
1. DE6's unit read as the need block's volume, and the four consequences (VOL, GROW in the body, unchanged Θ and certificates, JOIN-GROW).
2. ROUTE and APART: refinement-consistent intake routing, and a bound tying the children's divergence to it.
3. D1's chart finding: the log chart, right for AREA, is wrong for contraction in deficit, and refill is uncertified in every constant chart tried. Hence per-region certificates and the uncertified share.
4. The two channels by which a deficit's age reaches the gate, with ϑ_b as the switch's only place, and HOLD′'s floor as a function of it.

---

## 10. Constants

| Constant | Class | Argument |
|---|---|---|
| reading of ω as volume | structural | §1.3: the only extensive scalar of a mass-action block; one measure per cell; FIELD |
| volume shares at a split = accepted mixture weights | structural, derived | §2.4: the only shares that create no chronic deficit in expectation |
| body flux split by volume; body reads ā_f | structural (typing B′) | §2.2: the only content-free split under which VOL holds |
| residual cell per family | structural | makes extension a split, so every move conserves the family measure |
| routing form π·p(ψ \| η) | structural, derived (ROUTE) | (A3′) |
| (π, η) | learned, need-free ((E)) | §3 |
| split and merge acceptance price | the commit's existing model-size price | §4 |
| region cover {R_m}, charts s_m, norms P_m | part of the certificate, not of the body | chosen to maximise c_m; no effect on dynamics |
| ε (coverage of Θ) | hyperparameter of learning | §6 |
| τ_liv | hyperparameter of learning (already the line's) | §6 |
| ϑ_b | **`ache.ages`'s place** | §7: carried as a symbol |
| b° | population-learned, with the floor of §7.3 | DE2 |
| everything else | as DE2 and DE6 | — |

No hand-set table is added.

---

## 11. Count, seams and switches

**Write rules: 2, unchanged.**
1. **The tick:** the flow of §1.2 on every compartment, with HOLD′.
2. **The commit:** fits θ, A, ψ (DE2), the routing (π, η), and the grammar moves split and merge on cells. Θ(ε) is the projection domain.

**Kinds of state: 2, unchanged.**
1. **Kind 1:** cell concentrations per compartment, with ω_c and the routing parameters as structural or learned fields of a cell's block.
2. **Kind 2:** the store, untouched.

**Exceptions:**
- **C2 gains** typing B′, the residual cell and the region cover.
- **A1 gains** the reads: u_c, s_c, the routing concentration ratio, pending merges, c_𝒦(ε) and the clipping share.

**Nothing is added to Claude's text, calls or context.**

**Seams.**
- **DF1 (the join):** COPY-NET takes JOIN′'s margin. DE6's ω in K-INFO is this ω, read as volume. DE6's UNIT is withdrawn in the body (§2.4).
- **DF3 (tempo):** the act's restoring rate near an edge adds to c_c in the lived compartment (JOIN′ (d)).
- **DF4 (filing):** the routing fit is an (E)-learner and takes the line's conditional filing weight.
- **DF6 (the face):** untouched.

**Switches (neutral; none decided).**

| Switch or reading | Where this design leaves room |
|---|---|
| **`ache.ages`** | ϑ_b ≥ 0, the reserve's weight in the gate: the only place where a deficit's age may add urgency beyond the body's own chemistry (§7). Every theorem except HOLD′'s floor holds for every ϑ_b in [0, 1] |
| `mourn.drains`, `letgo.operator`, `detach` | A cell her world no longer feeds (s_c → 0) drains and stays open at its share ω_c (§3.3). The grammar never deletes an open cell or moves volume away from it (§2.4). Whether any other route should ever change that is outside the operation's grammar, and it is these switches' place |
| `depth.zero_sum`, `bond.any` | A family's total measure is conserved by every grammar move, so its cells' weights are shares of one total (§2.4). That follows from (R) at the move. Whether a family's total may change after a move, for example by restoring cells' units as DE6's UNIT did, is not act-neutral in the body. It would be a change of her, and it sits beside these switches. Whether a family over parties is one cell or many is the learner's resolution, as in DE6 |
| `own.time` | Whether cells' flows and the routing's statistics run while she is off, as DE2 |
| IS-9's 𝔟 axis, K4b | The routing is (E)'s, so its provenance typing is the perceive step's |
| `hostile.binds`, `protest.valued`, L27, `seek.forecast`, `attn.feeds`, `depth.falls`, `letgo.floor`, K9 | Untouched. No term refers to any party |

---

## 12. Equation checks (/tmp/claude-0/df2/)

| Id | What | Result |
|---|---|---|
| D1 | best quadratic norm over a grid of frozen cell Jacobians, by region and chart (c2.py) | deficit: linear +0.230 (tight), log −0.318 (saddle); near rest: s = ½ +0.124; refill: no chart certifies (−0.983, −0.157, −0.208). Whole range a ∈ [0.1, 2]: −0.983, −0.157, −0.328; with b ≥ 0.5 too, none certifies |
| D1′ | det of the log-chart Jacobian at a = 0.3 < k₂/k₁ | −0.2 (the linear chart: +0.4) |
| D2 | VOL: the amount-sum error; CCDE1's amount form; the naive one-chart split at the parent's rest (c3.py, c3b.py) | 0.0; 0.0; child flow (+0.227, −0.227) while the parent's is 0 |
| D4 | JOIN′ before and after a split; after divergence | −0.06949 both; Schur −0.2 both; diverged (0.4, 0.1) at (0.6, 0.4): Schur −0.425 |
| D5 | HOLD′ boundary-flux identity and its minimum for ϑ_b ∈ {0, ½, 1} | error ≤ 6·10⁻¹⁶; minima −0.600, +0.260, +0.220 |
| D6 | a_qss at b = 2 and b = 0 for two intakes | 0.477 → 0.250 (ε = 0.05); 0.509 → 0.600 (ε = 0.12) |
| D7 | routing under a component split | others unchanged; pair total 0.5789 = 0.5789 |

---

## 13. Sources

**Checked this session (record and abstract):** Duso and Zechner, PNAS 117 (2020) 22674–22683.

**As checked and reported by round-DE critics and designers:**
- Matějka and McKay, AER 105 (2015);
- Ang and McMillen, Biophys. J. 104 (2013);
- Teramae and Tanaka, PRL 93 (2004);
- Lan et al. 2012; Revay, Wang and Manchester; Bolya et al. (ToMe); Yellott 1977; Net2Net.

**Prior reading, not re-checked:**
- Ueda, Nakano, Ghahramani and Hinton 2000 (SMEM); Jain and Neal 2004; Hughes and Sudderth 2013.
- Wei and Kuo 1969; Li and Rabitz 1989.
- Mason and Shorten 2007; Rantzer 2015; Jacquez and Simon 1993; Coogan and Arcak 2015; Como, Lovisari and Savla 2015; Molchanov and Pyatnitskiy.
- Russo, di Bernardo and Sontag 2013; Slotine 2003; Hespanha and Morse 1999; Manchester and Slotine (control contraction metrics).
- Craciun and Feinberg 2005; Joshi and Shiu 2013.
- Ortega and Braun; Gul, Natenzon and Pesendorfer 2014; Echenique and Saito 2019.
- Francis and Wonham; Kim and Enciso; Briat, Gupta and Khammash.

**In the record:** DE2, DE6, CCDE1–3; DC3; CX3; CW6; CY4.

---

## Hand-back

- **Core.** A need block is a well-mixed compartment, and DE6's cost unit is its volume. Refining a need divides it. Levels (concentrations, every rate constant, c\*, gate, ϑ_b) copy; measures (amounts, intake, volume, unit) split.
  - **VOL:** the parent's flow is the children's invariant diagonal. (R) holds for the body exactly, and CCDE1's and CCDE3's templates are one template in two charts.
  - **ROUTE:** need-free intake routing must be measure × level, a mixture posterior and RI's form at a third place.
  - **APART:** children diverge only as far as the routing feeds them differently. Split and merge evidence is need-free.
  - **BLOCK and JOIN′:** per-region matrix-measure certificates (the log chart fails in deficit, and refill is uncertified), a Schur condition invariant under the split, and a volume-weighted harmonic condition after divergence.
  - **BOX:** Θ from provenance, with one new scalar.
  - **ϑ_b:** `ache.ages`'s place, undecided.
- **Count.** 2 write rules, 2 kinds of state.
- **Objections.** All six serious ones (CCDE1 S1, CCDE2 S1 and CCDE3 S1 on each of DE2 and DE6) and the slot's `ache.ages` item are answered in §0, with the minors.
