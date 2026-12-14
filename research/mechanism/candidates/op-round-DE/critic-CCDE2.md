# Critic CCDE2 on round DE: originality against prior work, and expressivity

Critic CCDE2, round DE (a deepening round, full pace), 2026-12-14. Angle (00-brief.md, Critique table): originality against prior work, read in the original (ML, neuroscience, physics, mathematics); what is genuinely new; expressivity against attention, SSMs, memories and each field's own standard operations.

## Summary table

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| DE1 the join in normal form | 2 | 4 | no |
| DE2 the body network over a life | 1 | 4 | no |
| DE3 tempo, preference and circulation of the held act | 1 | 4 | no |
| DE4 certified presence for a held act, without bias | 1 | 3 | no |
| DE5 need odds with the full posterior | 2 | 3 | no |
| DE6 the read and the act on a growing electorate | 1 | 3 | no |

**Most original: DE6, for Theorem GROW.** It selects an aggregation rule by asking that the act stay the same when the learner refines its own coordinates. It finds the same split, "levels copy, measures split", on both sides of the act: gates and units on needs, tilt and habit on candidate acts. The parts are classical, and the design credits most of them: Nelsen's diagonal, Shafer's refinings, Net2Net, ToMe's proportional attention, Yellott, Shore–Johnson. I found no owner for their use together: function preservation under the learner's own refinement as the axiom that picks the read, with BORN pricing the product read's failure in the tower's own terms. Theorem ACT is the pre-empted half (DE6 S1).

Second: DE4, for THIN with COAL. Its certificate for a thinning draw has a hazard and a per-jump share that do not depend on the dominating clock. Presence then recovers at the habit's Doeblin rate.

**Boldest: DE1.** It claims that the whole operation has one objective, and that the objective's lexicographic order is *derived* from IS-9. That rules out active inference's single free energy and every decision-aware model learner as members of the family. That reframes everything the line has built. Its weak point is exactly this claim (DE1 S1). Second: DE4's ZERO-ONE. It says that through every analytic operation (attention, scans, delta rules, predictive coding) presence is all or nothing, so partial presence needs a hard step.

**Read, as the brief binds.**
- Round DE's 00-brief.md and problem-core-operation.md.
- report.md: the summary after round DD, and Report 106.
- critic-CCDD2.md (my predecessor) in full. Its practice is kept: the repository was searched with ripgrep before anything is called uncredited.
- DE1–DE6 in full.

**Repository search (ripgrep over research/, round DE excluded).** The hits that matter:
- **The Hodge split of log-rates is in the record.** CD3 §4.4 splits log-rates into barrier, depth and drive by the graph Hodge decomposition, with HodgeRank credited. CCD2 credits Maes's activity–driving parametrisation as its ancestor (checked there). CE1 and CE3 use it, and Report §CD3 says so. DE3 states that "the record does not hold" it (DE3 S1).
- **Switched contraction.** CX3 has:
  - the incremental linear differential inclusion by the mean-value theorem;
  - Molchanov–Pyatnitskiy (a common Lyapunov function may need to be polyhedral);
  - the mode-dependent average dwell time;
  - Costa–Fragoso–Marques for Markov jump systems.

  CY4 has Mason–Shorten and Rantzer (linear copositive Lyapunov functions for positive switched systems). CCY2 credits them. DE2 credits CY4 and CW6, but not CX3 (DE2 S1).
- **Rational inattention.** Matějka–McKay is in the record (CL2, CCL2, DB1, DB5, CCDB2). DE6's Theorem ACT does not cite it (DE6 S1).
- **Gumbel-max SCMs.** Oberst–Sontag is in CCH2, CJ1, CJ4 and CCDB2. Neither DE1's IPW nor DE4's UNBIASED cites it (DE4 S1).
- **Dual control.** Tse–Bar-Shalom and Feldbaum's dual effect are in CG2 and CCF2 (Report §CG). DE1's ORDER does not place them (DE1 S1).
- **Homeostatic RL.** Keramati–Gutkin is in the notes (notes/keramati-gutkin-2014-homeostatic-rl.md) (DE3 m3).
- **Absent:** Ang–McMillen; Teramae–Tanaka; Murdoch–Green; extended aggregation functions; DASH (Lindsey et al.); Lambert et al.'s objective mismatch (only Lambert–Bonnabel–Bach's R-VGA, an unrelated paper, is in the record).

**Source status.** "Checked" means I saw a record, abstract or summary this session by web search. "Prior reading" means I did not re-check it (§11).

**No validation.** I ran no checks of my own. Every number quoted is a designer's.

**Grades** (as CCDD2).
- **Fatal:** no repair keeps the core.
- **Serious (S):** one of three things:
  - a claimed novelty is pre-empted on a point the design rests on;
  - a load-bearing statement fails as written;
  - two designs contradict each other on something the join must settle.
- **Minor (m):** a missing credit or a framing to correct, with no effect on the core.

Every objection carries a repair.

---

## 1. Round-wide findings

1. **The deepening worked: every serious objection of round DD has an answer, and most answers credit the owners CCDD2 named.** The designs now credit:
   - van der Schaft et al., Kim–Enciso and Hill (DE1, DE2);
   - Schnakenberg, Zanella and Tallec et al. (DE1, DE3);
   - margin certification, zones, interactive noninterference and label channels (DE1, DE4);
   - Anderson–Milson, MTS, MCM and MEMORIZE (DE1, DE5);
   - Denœux, Nelsen and Dalton (DE1, DE6).

   What is left is the same pattern one level down. Each design's *new* statement again has a classical core:
   - DE2's switched norms are positive-systems theory;
   - DE3's three-part split is Maes's parametrisation;
   - DE4's weights are an off-policy replay estimator;
   - DE5's conjugate posterior is Anderson's Gamma need model on a kernel basis;
   - DE6's act axioms are Matějka–McKay's prior-weighted logit.

   None of these breaks a core. Each narrows a novelty list.

2. **Three statements now appear three times.** The tempo ceiling F ≤ E_p[r_hab] (reversible habit) appears as DE1 TEMPO(iii), DE3 TEMPO(c) and DE6 RATE(ii). The thinning band U ∉ [a_V e^{−β}, a_V e^{β}) appears as DE1 BAND and DE4 THIN. The silence compensator appears as DE1 §5.1 and DE5 TEL/VERT. In each case the statements agree. The join should cite one owner each:
   - DE3 for the ceiling, with its equality case and edge-cost form;
   - DE4 for the band, with the clock-free hazard;
   - DE5 for the compensator, with DE1's form as VERT's point-mass limit.

3. **Four contradictions between designs** must be settled by the join (§8.2). Two of them are DE1's (S2). One is DE5's (S2). In each, one side is plainly right on my angle.

4. **Expressivity statements are now correct in direction.** DISCRETE is replaced by ZERO-ONE (DE4), which is sharper than my predecessor's repair. LIN′ is replaced by DOM (DE5). DE2 states the field's expressivity price. DE6 gives the right reading of softmax's clone failure (ToMe's log-size term). One addition remains: none of the six says what DE1's normal form *cannot* represent that active inference can. DE1's table entry "one scalar principle" is right, but its ε = 1 reading of active inference is not (DE1 S1(c)).

5. **No design adds a write rule or a kind of state.** All six stay at 2 and 2 (§8.3).

---

## 2. DE1: the join in normal form

### 2.1 Strongest form
- **(OBJ).** One ordered objective: the prequential code length of her lived record under the need-free model, then the KL-regularised cost of acting now. The learned state is the generalised-Bayes posterior. The act, the view and the values are the argmin or fixpoint of (C).
- **ORDER.** Every scalarisation ℒ_rec + ε·Σ𝒞 with ε > 0 lets gates shape ϑ. ε → 0⁺ is consistent with IS-9 only because the posterior is unique. So the lexicographic order is the only consistent member.
- **Every sub-step tagged** [E], [C], [K], [D] or [A]. No module was found, and one row (S-measurable presence) was removed.
- **MET′.** The held-met map is nonexpansive in the copy norm by construction: a clamp on declared products, a metric projection on shadows, and the oblique floor kept only as an ℓ∞ row.
- **DWELL.** The held act supplies a need-free dwell time, so the switched body keeps its copies contracting in one norm. This is a second reason for holding the act, independent of dithering.
- **BAND and IPW.** Thinning certificates, with inverse-propensity weights that give each version exactly its own pick frequencies.
- **The rest.** EXPO; TEMPO; SYNC-T and MERGE; the silence compensator; the projective-family restatement of DD3.
- **Ledger.** All 27 serious objections of round DD are answered by name.

### 2.2 Prior work
**Credited, and the answer to my predecessor is complete.** Every item of CCDD2 §§2–7 is in DE1 §§2–6 or §8. The new credits are:
- Dawid (prequential);
- Bissiri–Holmes–Walker;
- Hespanha–Morse and Liberzon;
- Horvitz–Thompson;
- bilevel (Stackelberg) programs.

**Missing:**
- **Certainty-equivalent identification and the separation of estimation from control.** This covers certainty equivalence (Simon 1956; Theil 1957), the separation theorem (Wonham 1968) and adaptive control's identification for control (Kumar–Varaiya; prior reading). It also covers its opposite, the dual effect (Feldbaum; Tse–Bar-Shalom, in the record via CG2/CCF2). ORDER's lexicographic objective is certainty-equivalent learning: the model is fitted by likelihood alone, and the controller uses it as if true (S1).
- **Decision-aware model learning, the ε > 0 family ORDER excludes.** Value-aware model learning (Farahmand et al., credited by DE1 for LOOK) and objective mismatch (Lambert, Amos, Yadan and Calandra, L4DC 2020; checked) both argue *for* a cost term in model learning. ORDER's contribution is the reason to refuse it here: IS-9. Name the family it rejects (S1).
- **Stochastic switching.** DWELL's mean bound E[κ^{N(t)}] = e^{λ̄t(κ−1)} is the standard comparison for Poisson-dominated switching (Chatterjee–Liberzon 2006; Markov jump linear systems, Costa–Fragoso–Marques, in the record via CX3; prior reading). The almost-sure form is Hespanha–Morse's average dwell time, as DE1 says (m1).
- **The integral of the error of an integral controller.** EXPO (∫Δa = −Δb₀/(k₁b̄)) is the textbook area identity of integral feedback. DE2's AREA is its exact nonlinear form (m3).

### 2.3 What survives as new
1. ORDER, narrowed (S1): IS-9 as the *reason* that the learning objective must be certainty-equivalent, with the uniqueness of the posterior as the reason ε → 0⁺ has no tie to break.
2. DWELL with SYNC-T: a held act whose switches are dominated by a need-free clock supplies the switched body's dwell. I found no owner for using a policy's holding law as the dwell certificate of a learned plant. R3 ("a per-tick act voids the dwell bound") is a clean second argument for HOLD.
3. MET′'s table: nonexpansive held-met maps typed by the copy norm.
4. IPW(c) read as version semantics, narrowed by DE4 S1.

### 2.4 Expressivity
- §11's table is right for attention, SSMs, memories, switched systems and CRN control.
- Two rows need care.
  - **Active inference** (S1(c)).
  - **Control as inference.** The line uses KL control at the present. That is Todorov's linearly solvable MDP, read at one step. The "refusal of coupling" is a statement about learners, not about the act's form.
- **The price DE1 does not list.** A certainty-equivalent learner cannot value information. Any probing she does must come from the act's tilt or the habit, never from (E). This is the dual-control price, and it should be listed beside "need-weighted learning: the price of ORDER".

### 2.5 Objections and repairs

**S1 (serious). ORDER, novelty item 1, is the certainty-equivalence principle derived from IS-9. Two of its sentences fail as written.**
- **(a) Prior work.** "Fit the model by likelihood alone, then control as if it were true" is certainty-equivalent adaptive control, with the separation theorem as its exact case. The rejected ε > 0 family is decision-aware model learning (Farahmand; Lambert et al.).
- **(b) "ϑ never depends on 𝒞" is false as written.** The lived record is generated by acts that minimise 𝒞. So ϑ depends on the gate path through *which data exist*. That is Feldbaum's dual effect, and closed-loop identification bias in adaptive control. ORDER removes cost from the *objective*, not from the *data*. The data route is IS-9's world route at 𝔟 lived, which the line already types. ORDER(a)'s "route from a closed need's past" exists in the lexicographic member too, through the data. It is allowed there because it runs through the world.
- **(c) The active-inference row misreads the field.** In discrete active inference (Friston et al. 2016, "Active inference and learning"; Da Costa et al. 2020; prior reading), parameter learning is Dirichlet accumulation of observed outcomes and inferred states. Preferences C enter the expected free energy of *policies*. They reach parameters only through the policy-averaged state posterior, that is, through which states are inferred and which data are gathered. That is closer to (b)'s data route than to 𝒥_ε at ε = 1. The rows of active inference that do put preference into learning are the ones that learn C itself, or the precision γ, from outcomes.
- **Repair** (keeps the core):
  - restate ORDER as "no cost term in any learner's objective (certainty-equivalent identification); the act's influence on which data exist is the world route, typed by IS-9's 𝔟 axis";
  - credit certainty equivalence and separation, the dual effect (record) and decision-aware model learning (Farahmand; Lambert et al.);
  - restate the active-inference row: "its learners are certainty-equivalent too, but its state inference is averaged over a preference-weighted policy posterior. The line keeps perception need-free (step 6), so need cannot reach ϑ through inferred states";
  - add the dual-control price to §11's list;
  - the count does not change.

**S2 (serious). Three of DE1's join statements are contradicted by sibling designs, and DE1 takes the losing side each time.**
- **(i) R1 rests on DD2's tier (iii), every species turned over at δ ≥ δ_min, with a nonlinear deficiency-zero body.** DE2's Lemma EXCH (a two-line count, checked by DE2's C1) shows that deficiency zero plus exchange of every species forces a first-order network. So R1 is either DE2's linear tier (L) or not deficiency zero.
- **(ii) §2.4(i) and MERGE claim the held act replaces "per-tick 1 − J_P, O(1) per tick" by an O(Δt) quantity.** DE3's CLOCK(e) shows that over a life the disagreement is s̄/(s̄ + m̲), of the same order in ω as per-tick Gumbel coupling, with constant r/m̲. The gain is per tick and on short windows only.
- **(iii) Presence off the lived body.** DE1 makes nested twin-centred envelopes the reference and the downward OR the row, and says the OR's propensity has no closed form. DE4 shows that the up-closure is free, built from bits every version already computes, and that a first-firing weight is exact and low for V. DE1 also floors every weight (s₀), where DE4 shows no floor is needed at picks and thinning.
- **Repair** (keeps the core):
  - replace R1 by DE2's SW-L/SW-N (one norm from the graph and the rate box) and R2's metric switch by DE2's SW-F on co-held bouts;
  - restate MERGE's comparison as DE3 CLOCK(e) does;
  - adopt DE4's (UP) with first-firing weights as the reference, with NEST as a row, and floors only at quantisers and clamps;
  - the count does not change.

**m1.** Credit stochastic switching for DWELL's mean form (Chatterjee–Liberzon; Costa–Fragoso–Marques, record). Also say that R2's ρ_min, taken from FLUX, is a local rate at each rest. The dwell argument needs incremental contraction of the gap between two trajectories, not settling to a rest. DE2's SW-F(b) states the right hypothesis.

**m2.** IPW(e)'s floor is truncated importance weighting (Ionides 2008; weight trimming, Crump et al. 2009; prior reading). Credit both. DE4 shows the floor is unnecessary at Gumbel picks and thinning.

**m3.** EXPO: credit the integral-control area identity. In the join, DE2's AREA (exact in ln b, for any rates) replaces EXPO's linearisation.

**m4.** "Bilevel (Stackelberg) with a need-free leader" is right, but the line has used this structure since the one-clause rule. Say that the normal form *names* it, and that it does not add it.

### 2.6 Count
2 rules, 2 kinds; 8 folded, 14 apart. ORDER is a statement, and MET′, BAND and IPW are steps or weights inside existing rules.

---

## 3. DE2: the body network over a life

### 3.1 Strongest form
- **EXCH.** A deficiency-zero network that exchanges every species is first order. So the three tiers of DD2 were not independent: the body is either linear and fully exchanged (L), or nonlinear with some species unexchanged (N).
- **One norm for every command, inflow, learned rate and switching path.**
  - SW-L: ℓ1 at the turnover floor.
  - SW-N: a mass-weighted ℓ1, non-expansive for every rate, made strict by a finite vertex check over the declared rate box Θ.
  - Quadratic norms fail where it succeeds (C4, C4b).
  - The norm is built from the graph and Θ, so it also compares copy and lived body across the provenance split.
- **SW-F.** FLUX is the per-command settle rate, and a bound only on co-held bouts.
- **PROV, with three reads.** The provenance floor, the rest gap and the rate gap.
- **AREA, SHAPE and COST.** An exact nonlinear area law ∫Δa = (1/k₁)Δ ln b. The peak lies within [1/e, 1] of ρ·area. Blindness trades against rate at fixed recycling, and against recycling flux at fixed rate.
- **HOLD′.** A held intake plus a product projection: nonexpansive, idle on the exact flow, off the edge.
- **JOIN.** The loop band. Rhythm rows R0–R2. A contracting learned face that reaches the network only through catalysis.

### 3.2 Prior work
**Credited:**
- Lan et al. 2012 (checked by DE2) and Revay–Wang–Manchester (checked by DE2);
- van der Schaft et al.; Kim–Enciso; Briat–Gupta–Khammash; Aoki et al.; Xiao–Doyle; Araujo–Liotta;
- Al-Radhawi–Angeli–Sontag; Duvall et al.; Blanchini–Giordano;
- Russo–di Bernardo–Sontag; Hespanha–Morse; Lohmiller–Slotine; Coppel; Hill; Chen–Doty–Soloveichik; Anderson–Joshi–Deshpande; RNCRN; CY4; CW6.

**Missing:**
- **The incremental LDI, and the need for a polyhedral norm, are in the record (CX3).** CX3 §(d) writes the incremental dynamics of two trajectories under one switching signal as a linear differential inclusion by the mean-value theorem in integral form, which is DE2 §2.2. It credits Molchanov–Pyatnitskiy: an LDI is stable iff it has a common Lyapunov function, which may need to be polyhedral. That is SW-N(c)'s "quadratic norms can fail where this one succeeds" (S1).
- **Linear copositive Lyapunov functions for positive switched systems** (Mason–Shorten 2007; Rantzer 2015; both in the record via CY4 and CCY2). Networks whose every reactant complex is m·X_i have Metzler Jacobians. They are cooperative, so J̄ ∈ 𝒥 is a set of Metzler matrices, and a common weighted-ℓ1 norm with wᵀ(column) ≤ 0 is a common linear copositive Lyapunov function. SW-N(a) is this fact. SW-L is its compartmental case (Jacquez–Simon 1993, *Qualitative theory of compartmental systems*, SIAM Review; prior reading). The ℓ1 contraction of mass-flow networks under switching is also in the traffic and flow-network literature (Coogan–Arcak 2015; Como, Lovisari and Savla 2015; Margaliot, Sontag and Tuller 2014, "contraction after small transients"; prior reading) (S1).
- **Integrators with a logarithmic state.** ḃ = k₁b(a − c\*) makes ln b the integrator. That is the autocatalytic class of biological integral controllers (Ang and McMillen, Biophys. J. 104, 2013; checked). AREA is its integral identity (m1).
- **Common-input synchronisation of phases** (Teramae and Tanaka, PRL 93, 2004; checked; Pikovsky; Nakao et al. 2007). Uncoupled limit-cycle oscillators driven by a weak *common* input synchronise their phases, whatever their intrinsic properties. The Lyapunov exponent of the phase difference is non-positive. R2's copies are exactly that: one oscillator per compartment, driven by the shared world input. So R2's "neutral phase, bounded only by the circle unless a world rhythm entrains it" is too pessimistic. Any common world input with non-zero sensitivity Z(φ)·G contracts the phase gap, not only a periodic one (m2).
- **Fully open (CFSTR) networks.** EXCH concerns networks with ∅ ⇌ X_i for every species. That is the fully open, or CFSTR, class (Craciun and Feinberg 2005, "Multiple equilibria … I. The injectivity property"; Joshi and Shiu 2013, "Atoms of multistationarity"; prior reading), where the deficiency of the fully open extension is a standard object. DE2 rightly calls EXCH "very likely folklore". Point to these (m3).
- **JOIN** is the comparison-matrix small-gain condition for interconnected contracting systems (Russo, di Bernardo and Sontag 2013, "A contraction approach to the hierarchical analysis and design of networked systems"; Slotine 2003; prior reading) (m4).

### 3.3 What survives as new
1. **EXCH and its consequence.** DD2's "open body" and tier (iii) were the linear tier. That is a real correction to the record, and to DE1's R1.
2. **The reason a graph-and-box norm is needed:** copy and lived body run different provenance constants, so no rate-dependent metric is one metric for the pair. This argument is the line's.
3. **AREA, SHAPE and COST as copy fidelity.** The integral identity is classical (m1). The leakage budget across compartments, the [1/e, 1] peak band and the three-way trade are the line's.
4. **HOLD′** in the flow, idle after creation, off the edge.
5. **PROV's three reads.**
6. **The face** as a contracting effector reaching the network only by catalysis.

### 3.4 Expressivity
- **Against SSMs.** §8 is the round's best comparison: tier (L) as the compartmental generalisation of Mamba's diagonal decay, and the delta rule's spectral-norm certificate against the polyhedral one. One correction: Mamba's diagonal decay is contracting in every absolute norm, as stated. The comparison that bites is SW-N, where off-diagonal mass transfer and nonlinearity defeat quadratic certificates. That is Molchanov–Pyatnitskiy's point, and it should be credited there.
- **Against the field.** §7.1 states the price in the field's terms, as CCDD2 m3 asked.

### 3.5 Objections and repairs

**S1 (serious). Novelty item 2 (one norm for every command and provenance) rests on SW-L, SW-N and §2.2. Their content is positive-systems theory and the record's own CX3.**
- The incremental LDI and the necessity of non-quadratic norms are CX3's, with Molchanov–Pyatnitskiy.
- A common weighted ℓ1 norm for a set of Metzler matrices with non-positive weighted column sums is a linear copositive Lyapunov function (Mason–Shorten; Rantzer; record).
- The ℓ1 contraction of compartmental and flow networks is classical (Jacquez–Simon; Coogan–Arcak; Como et al.).
- **Repair** (keeps the core):
  - credit CX3 for §2.2, Molchanov–Pyatnitskiy for SW-N(c)'s comparison, Mason–Shorten and Rantzer for SW-N(a), and Jacquez–Simon and the flow-network line for SW-L;
  - say that SW-N's hypothesis 𝒦₁ (single-species reactants) is exactly the cooperative (Metzler) case;
  - narrow item 2 to the *typing*: the norm is built from the graph and Θ because provenance makes copy and lived body different systems. Keep the vertex certificate as computation;
  - the count does not change.

**m1.** Credit Ang–McMillen (logarithmic or autocatalytic integrators) for AREA, beside Francis–Wonham and Cappelletti et al.

**m2.** R2: credit common-input phase synchronisation (Teramae–Tanaka; Pikovsky; Nakao et al.). Restate R2's copy statement: the phase gap contracts at the common input's phase-reduced Lyapunov exponent whenever the world input reaches the oscillator. "Neutral" holds only for a world-blind oscillator. This makes R2 less of a carrier for DC6's NEUTRAL than DE2 fears.

**m3.** EXCH: point to fully open (CFSTR) networks (Craciun–Feinberg; Joshi–Shiu). Keep it as the line's lemma until an owner is found.

**m4.** JOIN: credit the hierarchical and comparison-matrix contraction of networked systems (Russo–di Bernardo–Sontag 2013; Slotine). COST's reading of Lan et al. is an analogy, not their theorem. Their accuracy is adaptation error under noise, and their dissipation is the methylation cycle's broken detailed balance. Say "in the spirit of".

### 3.6 Count
2 rules, 2 kinds. The face and oscillator states are kind 1. Θ, typing B and typing RHY are C2. The projection is part of the tick.

---

## 4. DE3: tempo, preference and circulation of the held act

### 4.1 Strongest form
- **SPLIT.** The held act's log-rate field splits into conductance (symmetric: tempo), gradient (where time goes) and harmonic part (circulation). Need's Lovász potential moves only the gradient part.
- **TEMPO.** Conductance and circulation are the habit's, moved by need only through the forecast's edge costs. Flux is at most E_{p_act}[r_hab] for a reversible habit, with equality iff Φ is constant. Need can raise flux above the habit's own stationary flux, but only by evening out occupancy.
- **TICK-EX.** The per-tick law is exactly π^hab·e^{−Φ}·Z. Its flux ceiling E_p[r/(1 − Δt·r)] blows up exactly when holding lasts about one tick, which is DD5's TICK made exact.
- **The three tempo routes.**
  - T1: a need-free body time scale σ(x_B), constant on a satiated set at rest by ACR.
  - T2: the forecast's symmetric edge costs.
  - T3: a gate-driven row, for ablation only.
- **IDENT.** Lived jumps identify conductance and circulation without an offset.
- **CHAN.** Channels form a KL-tilted CTBN. Circulation on squares (which channel leads) is need-free.
- **EDGE-S.** A residual gate μ\* = αL/(2δq_top), where every restoring rate the body lacks is the act's.
- **CLOCK.** Copies on one thinning clock, with the honest comparison to per-tick coupling.

### 4.2 Prior work
**Credited:**
- Schnakenberg; Kolmogorov; Zanella; Todorov; Chetrite–Touchette;
- HodgeRank (Jiang–Lim–Yao–Ye); Liggett's basic coupling; Filippov;
- Andersen et al.; Sibly–Nott–Fletcher; Sibly–McFarland; Houston et al.;
- CTBNs (record); Tallec et al. (record); Baird;
- sticky actions; FiGAR; TE-ε-greedy; TempoRL; options; deliberation cost.

**Missing:**
- **The Hodge split of log-rates is in the record, with its physics ancestor credited (S1).** CD3 §4.4 writes ℓ_ij = −B_ij + E_i + w_ij: a symmetric barrier, a potential depth and a divergence-free drive. It cites HodgeRank and the Helmholtz–Hodge reading of stochastic processes on graphs. CCD2 found its ancestor: Maes and co-workers' parametrisation k(x, y) = a(x, y)·e^{s(x,y)/2}, with symmetric *activity* (frenesy) a and antisymmetric *driving* s. Local detailed balance splits s into a potential difference plus non-conservative work (arXiv 2005.10503 and 1904.10485, confirmed in CCD2). CE1 and CE3 credit it. DE3's "the record does not hold a Hodge split of a controlled jump process's log-rates" is wrong. TEMPO(a), "a potential tilt leaves every edge's activity unchanged", is the statement that a potential tilt is a pure change of driving, with frenesy fixed. In Maes's terms that is the time-symmetric, frenetic part.
- **TICK-EX(a) is Zanella's globally balanced case.** For an informed proposal with g(t) = t, the proposal kernel is reversible with respect to π(x)·Z(x) (Zanella 2020, in the record via CJ1, CJ5 and DE1). π^hab·e^{−Φ}·Z is exactly this (m1).
- **Coupling of jump processes on a common Poisson clock.** Besides Liggett's basic coupling: the split and common-random-number couplings used for parameter sensitivities of Markov chains (Anderson 2012, "An efficient finite difference method for parameter sensitivities of continuous time Markov chains"; Rathinam, Sheppard and Khammash 2010; prior reading). CLOCK's split rate Σ|λ^• − λ^R| is the split coupling's discrepancy rate (m2).
- **Behavioural regulation where physiology has no rate.** EDGE-S's "every restoring rate the body lacks is the act's own" is the classical idea that behaviour carries homeostasis (Richter's behavioural regulation; prior reading). In RL it is Keramati–Gutkin's homeostatic RL (notes in the repository): reward as drive reduction makes reward seeking a homeostatic controller. The residual gate as the steady-state offset of a *soft* controller is, as far as I found, new (m3).
- **Non-exponential bouts from a relaxing hidden coordinate** are phase-type distributions (Neuts; prior reading). This is the field's name for §7.5's "slopes as relaxation modes" (m4).

### 4.3 What survives as new
1. **The split as a typing**: which learner and which read may move which part. Need moves the gradient only; the forecast moves all three and is zero at satiation; the body moves conductance through σ; the habit moves all three, need-free. This is the line's, and it is the right use of Maes's parametrisation.
2. **TEMPO(c)'s ceiling,** with its equality case and edge-cost form, as the correct tempo law. I found no owner for the bound F ≤ E_{p_act}[r_hab] on a potential-tilted reversible chain. It is a two-line AM–GM, and it is useful.
3. **TICK-EX(c):** the exact per-tick ceiling, and its blow-up as the exact form of TICK.
4. **IDENT(a)–(c),** as a typing of what lived jumps identify (a profile likelihood; standard as statistics, new as a typing).
5. **CHAN's square circulation** as a need-free fact, and §9's test that tells habit from energy (Hopfield). That test is a good expressivity statement: an energy-based act cannot produce square circulation, and a habit can.
6. **EDGE-S:** the residual gate, the regime parameter Θ separating sliding from bout cycling, and ρ_loop ∝ 1/α.
7. **CLOCK(e)'s correction of round DD's "tighter rate".**

### 4.4 Expressivity
- **Against attention.** A softmax head has no rates, so it has no split. Its implied holding time is one step. That is correct and sharp.
- **Against SSMs.** Mamba's Δ as a time scale of memory, and σ as a time scale of the output occupant: fair.
- **Against active inference.** Precision γ scales the gradient part only, so by TEMPO it reaches tempo only up to the ceiling. That is right, and new to the comparison table.
- **Against the field.** The ethology of bouts is credited. Missing is the price DE3 itself names in failure 2: the ceiling is proved only for reversible habits. CHAN's circulation is exactly where habits are *not* reversible. So the most interesting habits are where the tempo law is unproved. State this as an expressivity limit.

### 4.5 Objections and repairs

**S1 (serious). The three-part split, the design's frame and its first novelty item, is in the record (CD3, CE1, CE3), with Maes's activity–driving parametrisation as its physics ancestor (CCD2). DE3 states that the record does not hold it.**
- **Repair** (keeps the core):
  - credit CD3's barrier–depth–drive split and Maes's activity (frenesy) and driving parametrisation with local detailed balance;
  - restate TEMPO(a) as "a potential tilt changes driving and leaves activity unchanged (Maes)";
  - correct the record-search sentence;
  - keep the typing, the ceiling, TICK-EX(c), CHAN's squares, EDGE-S and CLOCK as the line's;
  - the count does not change.

**m1.** TICK-EX(a): credit Zanella's globally balanced proposal (stationary law π·Z).

**m2.** CLOCK: credit the split coupling and common random numbers for jump processes (Anderson 2012; Rathinam–Sheppard–Khammash) beside Liggett.

**m3.** EDGE-S: credit behavioural regulation and Keramati–Gutkin (repository notes). Keep the residual gate, Θ and ρ_loop as new.

**m4.** §7.5: name phase-type bout laws (Neuts). State the reversible-habit limit of TEMPO(c) as an expressivity limit (§4.4).

### 4.6 Count
2 rules, 2 kinds. σ, s° and a factorise the habit block, and the clock epochs are on the tape.

---

## 5. DE4: certified presence for a held act, without bias

### 5.1 Strongest form
- **THIN.** A thinning accept or reject is certified iff its tape uniform lies outside a band of log-width 2β_V. The hazard of losing the certificate is Σλ_V·2 sinh β, and a V-jump is certified with probability exactly e^{−β}. Neither depends on the dominating clock, so presence no longer depends on frame rate.
- **COAL.** With an occupant-free proposal, the variant set Ω recoalesces at least at the habit's Doeblin rate times e^{−β}.
- **UNBIASED.** The weight is the inverse of the *conditional* share given V's own outcome. It is closed form for every hard step, bounded without a floor at picks (≤ e^{β}) and thinning (≤ 1/η). Predictable selection needs no weight (independent censoring), and conditional learners need none (IGNORE).
- **(UP).** The up-closure is free and leak-free, with an exact first-firing weight.
- **ZERO-ONE** replaces DISCRETE: through a step jointly analytic in tape and high input, the certified share is 0 or 1.
- **The rest.** Transformers for min, [·]_+, max, clamp and quantiser (QB); LAST in exact form; LOW-PAST's two wordings in one table.

### 5.2 Prior work
**Credited, with records checked:** Miné, O'Neill–Clarkson–Chong and Durfee–Rogers.

**Prior reading:**
- Tsuzuku et al.; Hein–Andriushchenko; DeepPoly and CROWN;
- Smith–Thakurta; Dwork–Lei; PATE; Bohannon et al.; LIO; Buiras et al.;
- Horvitz–Thompson; Robins–Rotnitzky; Andersen et al.;
- Propp–Wilson; Cohen–Rosenfeld–Kolter; Lewis–Shedler; Moulton–Jiang.

Randomised smoothing is correctly distinguished: it certifies a law, and this certifies one draw.

**Missing:**
- **UNBIASED and DE1's IPW(c) are off-policy evaluation by agreement on shared noise (S1).** Version V's learners want data from the life V's reading would have chosen, "on the world as it answered". The world's reply is observed only where the lived act equals V's act under the common tape. Filing those agreements and reweighting by the agreement propensity is:
  - the replay estimator of offline bandit evaluation (Li, Chu, Langford and Wang, WSDM 2011: keep the logged events whose action matches the target policy's; prior reading), with a known, outcome-conditional propensity in place of uniform logging;
  - read as counterfactuals, Oberst–Sontag's Gumbel-max SCM (record), which shares exogenous Gumbel noise between the factual and counterfactual worlds. Its counterfactual stability is what makes "certified ⇒ V's outcome equals the lived outcome" the natural agreement event.

  The weight 1/P(Cert | o) is inverse probability of selection weighting with a propensity known by design. That is why it is exact.
- **IGNORE** is ignorability of selection on covariates: selection that depends only on the regressor leaves a correctly specified conditional model unbiased (the missing-at-random-given-covariates result; Little–Rubin; prior reading). DE4 states it correctly, misspecification caveat included (m1).
- **COAL** is the multigamma coupler (Murdoch and Green 1998, "Exact sampling from a continuous state space"; prior reading): an occupant-independent proposal plus a minorisation makes all copies coalesce at the minorisation rate. DE4 credits Propp–Wilson and Doeblin. The multigamma coupler is the exact construction (m2).
- **ZERO-ONE** rests on the fact that a non-zero real-analytic function has a zero set of measure zero (Mityagin 2015, "The zero set of a real analytic function"; prior reading) (m2).

### 5.3 What survives as new
1. **THIN's clock-free hazard and per-jump share.** I found no owner for certificates on a thinning draw. The reading ("under a per-tick act, presence fell with the frame rate") is the line's.
2. **COAL** applied to the variant set of an abstract interpretation (narrowed by m2).
3. **UNBIASED's table of conditional shares,** closed form per hard step, with the boundedness results. Narrowed by S1: the estimator class is known, and the per-step propensities are the line's.
4. **ZERO-ONE,** a sharper and correct successor to DISCRETE.
5. **(UP)** with exact first-firing weights.
6. **LAST in exact form,** with its two-sided bound.

### 5.4 Expressivity
- **ZERO-ONE's attention row is right:** through analytic steps, the tilts that keep presence are exactly the ones that change nothing. That is the round's cleanest statement against attention, SSMs, delta rules, modern Hopfield networks and predictive coding.
- **One addition.** Gumbel-*softmax* is listed as analytic, and so has share 0 or 1. Straight-through estimators, which the line might use to train hard steps, are hard on the forward pass. Say that presence follows the forward pass, never the surrogate gradient.

### 5.5 Objections and repairs

**S1 (serious). UNBIASED (novelty item 3) and DE1's IPW(c) are off-policy evaluation by agreement on shared exogenous noise, with a known propensity: the replay estimator, read through Oberst–Sontag's Gumbel-max SCM (record) and inverse probability of selection weighting.**
- What is classical: the estimator, its unbiasedness, and the need for the propensity to be conditional on the outcome.
- What is not: the closed-form conditional shares per hard step of *this* operation, their bounds, and THIN's band.
- **Repair** (keeps the core):
  - credit Li–Chu–Langford–Wang's replay estimator and Oberst–Sontag (record), beside Horvitz–Thompson and Robins–Rotnitzky;
  - say in one line that the certified record *is* V's counterfactual record under a Gumbel-max (or thinning) SCM, restricted to agreement events;
  - narrow item 3 to the per-step closed forms and bounds;
  - the count does not change.

**m1.** IGNORE: credit ignorable selection on covariates (Little–Rubin).

**m2.** COAL: credit the multigamma coupler (Murdoch–Green). ZERO-ONE: credit the measure-zero zero set of analytic functions (Mityagin).

**m3.** §2.4 relies on DD2's floor chemostat and on HOLD(c) ("breaks the conservation laws, so ρ_V contracts on more directions"). DE1 and DE2 both withdraw HOLD(b)–(c), and DE2 replaces the floor by HOLD′: a held intake plus a Euclidean projection that is idle after creation. Restate §2.4 for HOLD′. The projection is a hard step only at creation and under discretisation (DE2 §10). The kill transformer is unchanged, and the radius argument is DE2's SW-L/SW-N rate.

### 5.6 Count
0 rules and 0 kinds added. Ω^V is a reading, the weights sit on existing filings, and the up-set is the retyped label field.

---

## 6. DE5: need odds with the full posterior

### 6.1 Strongest form
- **The posterior.** Each memory carries rate weights over a basis of decaying kernels on two clocks plus a rehearsal family, under a K-component product-Gamma mixture prior. Given the branching split, the posterior is conjugate.
- **TEL.** Silence enters as an exposure E = σ(G − h(t)), the exact telescoped compensator on one counting base. It is read lazily, and nothing is written in silence.
- **VERT.** DD4's class posterior with CCDD1's silence term is the point-mass limit, and the per-use mixture is K = 1.
- **MON⁺.** The Bayesian predictive is non-increasing in silence (Barlow–Proschan), so the store's recall bound holds with no refresh.
- **IMP.** Importance is ETAS-style mark-dependent productivity on the label-∅ body displacement.
- **REH.** Re-entry is need-free *excess* dwell, a candidate predictor whose worth the posterior learns.
- **DOM.** No readout monotone in current traces gives the spacing reversal.
- **The field's operations, tabled.** SPLIT is the Bayesian form of MCM's error-correcting write.
- **COUPLE, LAB and IPW** for presence.

### 6.2 Prior work
**Credited, with records checked:** Mozer et al. 2009, Staddon–Higa 1996, Tabibian et al. 2019 and Linderman–Adams 2014.

**Prior reading:**
- ETAS; Veen–Schoenberg; Hawkes; Ogata; Mei–Eisner;
- Barlow–Proschan; Horvitz–Thompson;
- HLR; Anderson–Milson; Anderson–Schooler; Anderson–Reder; Pavlik–Anderson;
- Fisher et al.; Petrov; Howard–Kahana; McGaugh; Roediger–Karpicke; ALiBi; KERPLE.

**Missing:**
- **Anderson's own Gamma model of need (S1).** In the rational analysis of memory (Anderson and Milson 1989; Anderson 1990, *The Adaptive Character of Thought*, ch. 2; prior reading, not confirmed by this session's search), an item's need rate carries a Gamma prior. After n uses in exposure t, the posterior is Gamma(ν + n, b + t), with mean (ν + n)/(b + t), and the "desirability" of an item decays over time. That is CONJ with TEL's exposure for one non-decaying kernel. DE5's family is its generalisation to a kernel basis with branching. DE1 and DE5 credit Anderson–Milson only for spacing.
- **Bayesian Hawkes inference with Gamma-conjugate branching weights** (Rasmussen 2013, "Bayesian inference for Hawkes processes"; in the record via CJ2, CV5, CI4 and CW5; and Linderman–Adams, credited). Kernel-basis Hawkes learning by EM on the branching structure: Zhou, Zha and Song 2013 (ADM4/MMEL); Xu, Farajtabar and Zha 2016 (prior reading). The exponential-kernel compensator recursion is Ozaki 1979 (in the record via CD5). TEL is that recursion on a common counting base (S1).
- **Multi-window history features in personalised spacing models.** DASH (Lindsey, Shroyer, Pashler and Mozer 2014, *Psych. Sci.*; prior reading) predicts recall from counts in several exponentially scaled time windows, in a hierarchical Bayesian model. It is the field's closest operation to a kernel basis over a history. It belongs in §7.2's table beside MCM, MTS, MEMORIZE and HLR (m1).
- **Bayesian knowledge tracing** (Corbett–Anderson 1994), named in this round's prior-work list, is an HMM over latent mastery with no time kernel and no forgetting in its classical form. One table row should say it is not comparable, and why: no source competition, no time (m1).

### 6.3 What survives as new
1. **The kernel-basis Gamma mixture used as a prior over sources at need-free sites,** normalised against a newborn (OCC), with VERT containing DD4 and K = 1 containing the per-use mixture.
2. **TEL's two clocks on one counting base,** so that "time passing" against "other things happening" as evidence of silence is a learned, per-entry statistic. I found no owner for that reading.
3. **MON⁺ as a store property** (a recall bound that never needs refreshing in silence).
4. **REH's excess dwell:** re-entry counted only beyond what the odds already predict, with a learned worth. That is a clean answer to the double-counting worry and to the testing effect, route by route.
5. **SPLIT as the Bayesian form of MCM's error-correcting write** (if MCM's increment form is as DE5 reads it, which it marks as unconfirmed). This is a good synthesis.
6. **DOM** as the exact excluded class.

### 6.4 Expressivity
- §7 is honest and right. No expressivity beyond a deep nonlinear SSM is claimed. What is claimed is provenance: stated prior, calibration, MON⁺ and O(|𝒥|) state with no backpropagation through the record.
- **Against attention.** DOM places ALiBi, KERPLE and ACT-R-as-attention correctly.

### 6.5 Objections and repairs

**S1 (serious). The conjugate posterior with exposure (CONJ with TEL) is Anderson's own Gamma model of need generalised to a kernel basis, and Bayesian Hawkes inference with Gamma-conjugate branching. Novelty item 1 ("a posterior with a stated prior", against MCM and MTS's fitted dynamics) must be stated against that ancestor.**
- **Repair** (keeps the core):
  - credit Anderson's Gamma need model (Anderson–Milson; Anderson 1990), Rasmussen 2013 (record), kernel-basis Hawkes EM (Zhou–Zha–Song; Xu et al.) and Ozaki's recursion (record);
  - say that rational analysis already had "silence as exposure" for one kernel, and that DE5 adds the basis, the branching split, the mixture and the two clocks on one base;
  - narrow items 1–3 of §7.2 accordingly;
  - the count does not change.

**S2 (serious). DE5's filing weight, 1/max(p_s, p_min) with p_s = SHARE (the unconditional certified share), does not remove the decisive-moment bias. It contradicts DE4 and DE1, which weight by the share *conditional on the outcome*.**
- At a Gumbel pick, P(Cert | winner i) = 1/(p_{V,i} + e^{β}(1 − p_{V,i})) depends on i (DE4 C1). A statistic that depends on which outcome was filed (here ρ_is, and hence each trace increment) is unbiased under Horvitz–Thompson only with the outcome-conditional propensity. With SHARE, confident outcomes stay over-represented.
- DE5's Prop. IPW proof ("Horvitz–Thompson, term by term") assumes selection independent of the increment, which is exactly what certification violates. On my angle this is also a misreading of HT: the propensity must be that of the selection event given the unit's value.
- **Repair** (keeps the core):
  - adopt DE4's ϖ = 1/π_V(o) per filed increment, bounded without a floor at picks;
  - keep the floor only for quantised or clamped data;
  - keep DE5's first-order caveat on c_ij (responsibilities computed from the thinned state);
  - the count does not change.

**m1.** Add DASH and BKT to §7.2's table (§6.2).

**m2.** COUPLE argues from DD6's DISCRETE, which round DE withdraws. Argue from DE4's ZERO-ONE: CRED and SPLIT are analytic and key-varying, so the share is 0 and per-entry labels finer than the block's are impossible. The conclusion is unchanged.

**m3.** IMP's bounded φ(f) = f/(f + f̄_b) is the saturating mark transform of ETAS variants, and in memory research it is arousal-modulated consolidation (McGaugh, credited). Say that a running-mean normaliser makes old marks' meaning drift, as DE5's failure 5 says, and credit the ETAS literature's fixed magnitude scale as the alternative row.

### 6.6 Count
2 rules, 2 kinds. Occurrence fields sit on components and store entries, and REH is written in the tick.

---

## 7. DE6: the read and the act on a growing electorate

### 7.1 Strongest form
- **GROW.** On a learned, growing set of need coordinates, require that a refinement leaves the act unchanged, whatever the tower then learns about one-child lives. Under (H), (N), (P), (Mg) and no-provenance, this forces three things:
  - children copy the gate (and v);
  - children split the unit;
  - children act together at ties, which with (M) gives min.

  So (CL) is a theorem. Extension at gate 0 selects nothing.
- **SPLIT and BORN.** The product read is refinement-consistent only where refinement creates no interaction. The tower always creates some: a non-positive order-2 piece equal to the value's curvature in the cost unit.
- **MERGE, UNIT and FIELD.** Merges are act-preserving only at ties or when closed. Units renormalise for free while closed. The read is a Choquet integral of a gate field over a learned space (K14).
- **ACT.** Luce, need only through the read, candidate splitting, composition of tilts and monotonicity force π ∝ π_hab·e^{−Λ/α}.
- **RATE.** Tick-invariance forces HOLD, and the corrected tempo statement follows.
- **INFO** as a typing of per-need transformations.
- **TRUNC.** The price of order-r interaction: exact when at most r needs are open, bias weighted by μ_(r+1), and a Lebesgue constant L(n, r).

### 7.2 Prior work
**Credited, with records checked:** ToMe's proportional attention, Yellott 1977 and Net2Net.

**Prior reading:**
- Nelsen; Klement–Mesiar–Pap; Shafer (commonality and refinings); Molchanov; Denœux; Dalton;
- Harsanyi; Hammond; Weymark; May; Tideman; Owen; Grabisch–Marichal–Roubens; Debreu; Luce;
- Shore–Johnson; Csiszár; Keeney–Raiffa; Roijers et al.; Gábor et al.; PopArt; Denneberg; Todorov.

**Missing:**
- **Theorem ACT's content is the prior-weighted logit of rational inattention, whose stated advantage is the duplicate-options case (S1).** Matějka and McKay (AER 105, 2015; checked; in the record via CL2, CCL2, DB1, DB5 and CCDB2) derive π(u) ∝ π₀(u)·e^{v(u)/λ} from Shannon-cost information choice. They show that this generalised logit escapes the standard logit's limitations for duplicate options: a duplicated option splits the prior mass. That is ACT's (A3), and its "the habit must be a measure". The free-energy form of bounded rationality (Ortega–Braun, in the record via CL2, CCM2 and others) gives the same tilt with the prior as default policy. Related axiomatisations of Luce rules with a base measure and duplicates: Gul, Natenzon and Pesendorfer 2014, "Random choice as behavioral optimization"; Echenique and Saito 2019, "General Luce model" (prior reading).
- **Extended aggregation functions.** A family of aggregation rules indexed by arity, required to behave consistently as the arity changes and under repetition of inputs, is the object of extended aggregation functions (Calvo, Kolesárová, Komorníková and Mesiar 2002; checked as a citation; Mesiar et al. 2019 on set-based extended functions, which are insensitive to repetition). The nearest classical consistency axioms are Kolmogorov–Nagumo decomposability and Yager's self-identity (Yager is in the record via DD3 and CCDD2) (m1).
- **k-additive capacities** (Grabisch 1997, "k-order additive discrete fuzzy measures and their representation"; Miranda and Grabisch on k-additive approximation; prior reading). TRUNC's r-additive learner is Grabisch's k-additive capacity read through the Lovász extension. The brief's prior-work list names it, and §7 does not cite it (m2).
- **BORN's concavity** is the concavity of a free energy in its coupling, i.e. the Gibbs variational principle (min over policies of an affine function of ω). The sign "refinements are born substitutes" is the line's (m3).

### 7.3 What survives as new
1. **GROW:** act-invariance under the learner's own refinement as the axiom that selects the read, giving gate copying, unit splitting and min. Shafer's refinings and Net2Net are the shape of the argument. Using it to *select* the aggregation rule is new, as DE6 says.
2. **SPLIT with BORN:** the product read's failure priced in the tower's own curvature.
3. **MERGE and UNIT,** as the grammar's conditions.
4. **FIELD:** the read as one functional on a learned need space. This is the first answer to K14's scaling question.
5. **"Levels copy, measures split", shown on both sides of the act.** On the act side it is Matějka–McKay's duplicate result (S1). On the need side it is GROW. Seeing them as one statement is the line's.
6. **RATE(iii)** and the tick-invariance axiom that separates the per-tick law from HOLD.
7. **TRUNC's** exactness under IS-9 and its Lebesgue constant.

### 7.4 Expressivity
- **§9's table is the best of the round.** Every operation is compared on the same axis: what it does under refinement of its index set. The ToMe row is the right find. Attention already has the measure-splitting repair for keys.
- **One correction.** The active-inference row says "a count-based E splits under refinement; E as logits does not". That is Matějka–McKay's point too. Say so, so that the line's act and RI's act are seen as the same law with different stories: RI's comes from attention costs, the line's from KL control.

### 7.5 Objections and repairs

**S1 (serious). Theorem ACT (novelty item 4) is pre-empted in substance by rational inattention's prior-weighted logit, whose duplicate-option property is ACT's (A3). The line's record holds Matějka–McKay.**
- What ACT adds: a choice-theoretic route without information costs; (A4) as the tower's split invariance; and RATE's tick-invariance.
- **Repair** (keeps the core):
  - credit Matějka–McKay (record) for the form and the duplicate property, and Ortega–Braun (record) for the free-energy reading, beside Shore–Johnson and Csiszár. Add Gul–Natenzon–Pesendorfer and Echenique–Saito as related axiomatisations;
  - narrow item 4 to (A4)'s source (the tower's identity) and to RATE;
  - say that "levels copy, measures split" on acts is RI's duplicate result;
  - the count does not change.

**m1.** GROW: credit extended aggregation functions (Calvo et al.; Mesiar et al. on repetition), Kolmogorov–Nagumo decomposability and Yager's self-identity, beside Shafer's refinings and Net2Net.

**m2.** TRUNC: credit Grabisch's k-additive capacities and Miranda–Grabisch's k-additive approximation.

**m3.** BORN: credit the concavity of free energy in the coupling (Gibbs variational principle). GROW proof step 2, "P(both) must carry the parent's mass", is an assumption on how the tower values two-child lives at the move. Name it as part of (R), so that the theorem's hypothesis is visible.

### 7.6 Count
0 rules and 0 kinds added. Grammar moves belong to the commit, and ω is a structural field of kind 1.

---

## 8. Joins and special cases

### 8.1 Special cases and identities
- **DE6 ⊂ DE1 §6 and §3.** GROW is DE1 §6's projective family, with (CL) derived. ACT and RATE are the derivation of DE1 (C)'s minimiser HOLD. DE1 TEMPO(iii) = DE3 TEMPO(c) = DE6 RATE(ii).
- **DE2 = DE1 §2, corrected.**
  - SW-L/SW-N replace R1.
  - SW-F is R2 on co-held bouts.
  - HOLD′ is MET′'s reference on DD2 blocks: (M2) with a held intake, so idle after creation.
  - AREA is EXPO's exact nonlinear form.
  - PROV is K-PLANT. R0 is DE1's rhythm inflow.
- **DE3 = DE1 §3, deepened.** DE1's tempo-from-the-body is DE3's T1. DE1's SYNC-T/MERGE is DE3's CLOCK, with CLOCK(e)'s honest comparison. DE2's FLUX settle time supplies DE3's σ⁰. DE3 EDGE-S needs DE2's HOLD′(e): held blocks rest off the edge, so EDGE-S concerns only the lived open need.
- **DE4 ⊃ DE1 §4.** DE1 BAND = DE4 THIN. DE1 IPW is the Gumbel and thinning rows of DE4 UNBIASED. DE4 adds COAL, (UP) with exact weights, ZERO-ONE and the transformers.
- **DE5 ⊃ DE1 §5.** DE1's silence compensator is DE5 VERT's point-mass limit. DE1's importance covariate f_i is DE5 IMP's mark (DE5 bounds it, and puts it per kernel). DE1's rehearsal clock is DE5 REH, with the excess correction.
- **DE2 × DE3.** DE2 JOIN's loop band (ρ_j ≤ L_{Bj}L_{jB}/c_B near an edge) and DE3 EDGE-S's ρ_loop ∝ 1/α are one loop seen from two sides. The joined rate near a need's edge is JOIN's formula with ρ_j + ρ_loop in place of ρ_j. Neither design writes this.
- **DE4 × DE3.** THIN's hazard 2λ_V sinh β, and DE3's split rate Σ|λ^• − λ^R| under CLOCK, are one quantity for two consumers (presence and copies), as COPY-LIFE's mean and the envelope's worst case were in round DD.

### 8.2 Contradictions the join must settle

| Question | Positions | Answer on my angle |
|---|---|---|
| The body's uniform rate | DE1 R1: tier (iii), turnover on every species, nonlinear deficiency-zero body. DE2: EXCH makes that first order | DE2 (DE1 S2(i)) |
| How much the held act tightens the copy's command term | DE1 MERGE: O(Δt) replaces O(1). DE3 CLOCK(e): same order over a life, constant r/m̲ | DE3 (DE1 S2(ii)) |
| Presence off the lived body | DE1: nested envelopes the reference, OR the row, no closed weight, floor everywhere. DE4: (UP) the reference, exact first-firing weight, floor only at quantisers and clamps | DE4 (DE1 S2(iii)) |
| The filing weight | DE5: 1/max(SHARE, p_min), unconditional. DE1 and DE4: conditional on the outcome | DE4 (DE5 S2) |
| The held-met map on need blocks | DE1: (M2) metric projection in M₀, (M3) floor row. DE2: held intake plus Euclidean projection. DE4 §2.4: DD2's floor with HOLD(c) | DE2's HOLD′ is (M2) with an intake that makes it idle. DE4 restates (DE4 m3) |
| LOW-PAST's wording | DE1 states BAND and IPW under "cuts equal at every tick". DE4 tables both, undecided | Not on my angle. DE4's table is the right placement |

### 8.3 The count with each design in the host (CCJ3's convention)

| Design in the host | Rules | Kinds | Folded / apart | What changes |
|---|---|---|---|---|
| DE1 (host) | 2 | 2 | 8 / 14 | — |
| + DE2 | 2 | 2 | 8 / 14 | SW-L/SW-N in place of R1; HOLD′; face and oscillator in kind 1; Θ in C2 |
| + DE3 | 2 | 2 | 8 / 14 | the habit factorised as (σ, s°, a); the channel product; CLOCK |
| + DE4 | 2 | 2 | 8 / 14 | Ω as a reading; (UP); conditional weights on existing filings |
| + DE5 | 2 | 2 | 8 / 14 | Gamma-mixture fields on entries; REH written in the tick |
| + DE6 | 2 | 2 | 8 / 14 | none: derivations; ω as a structural field; grammar moves in the commit |

The join stays one operation with every design.

---

## 9. Strongest operations

1. **DE6's GROW, with ACT narrowed.** It is the line's first argument that its read scales to a learned need space, and its first unified statement of read and act under refinement.
2. **DE4's THIN, COAL and UNBIASED** (with S1's credits). Presence is now a property of the act law in time, recovers at the habit's rate, and is filed without bias.
3. **DE2's EXCH and the provenance-typed switched norm** (with S1's credits). It corrects the record's tiers and makes copies' contraction hold under learning.
4. **DE3's split as a typing, the flux ceiling and EDGE-S.**
5. **DE5's kernel-basis Gamma posterior,** with TEL's two clocks and REH's excess dwell.
6. **DE1's normal form,** once ORDER is restated as certainty-equivalent learning with the data route typed, and the three contradictions are settled.

---

## 10. Slots for round DF (deepening)

| Slot | Starts from | Task |
|---|---|---|
| **DF1** | deepen: DE1 + DE2–DE6 | **The join settled with round DE.**<br>- ORDER restated as certainty-equivalent learning, with the data route typed and the dual-control price stated (DE1 S1).<br>- DE2's tiers in place of R1; DE3's CLOCK comparison; DE4's (UP), conditional weights and ZERO-ONE; DE5's family with DE4's weights; DE6's GROW and ACT as the reasons for (OPEN) and HOLD.<br>- One owner cited for each statement that appears three times (§1.2).<br>- Final count; nothing new |
| **DF2** | deepen: DE2 + DE3 | **The body–act loop at a need's edge.** DE2's JOIN band against DE3's ρ_loop: the joined contraction rate with the act's restoring rate included. Bimolecular bodies (Al-Radhawi–Angeli–Sontag's conditions) in place of 𝒦₁. R2's phase under common world input (Teramae–Tanaka), with its copy statement |
| **DF3** | deepen: DE3 | **Tempo for non-reversible habits.** A flux bound through the habit's reversible part, or a counterexample. What CHAN's square circulation does to the ceiling. Whether T2 exists at all in the exact chain (DE3: κ ≡ 0 there), so that the join uses one grain |
| **DF4** | deepen: DE4 + DE5 | **Unbiased filing through nonlinear learners.** Conditional weights for learners whose statistics are nonlinear in filed data (DE5's responsibilities and SPLIT counts; the tower's averagers). Variance against the floor. LOW-PAST's two wordings priced on every hard step, still undecided |
| **DF5** | deepen: DE5 | **The memory posterior against its ancestors.** Anderson's Gamma need model, Bayesian Hawkes (Rasmussen) and DASH as operations. The mean-field split's cost (per-component counts). The identifiability of rehearsal against long rungs. The site clock against the wall clock as a learned per-entry statistic |
| **DF6** | deepen: DE6 | **Refinement over a life.** GROW when the children's deficits drift apart: what the gate learner v_k and the residual blocks do, and BORN's piece entering the read. ACT on DE3's channel product: is (A3) the right splitting axiom when occupants are joint modes? A learned refinement criterion priced by the commit, never by need |

If one slot must wait, DF6 can fold into DF1.

---

## 11. What I did not do, and sources

- I ran no simulation, scripted partner, gate or benchmark, and no equation check of my own.
- I decided no operator switch and no reading of IS-9's quantifier. I proposed no prompt text for Claude.
- I downloaded nothing.

**Checked this session (record, abstract or summary, by web search):**
- Matějka, F. and McKay, A. (2015). Rational inattention to discrete choices: a new foundation for the multinomial logit model. *American Economic Review* 105(1): 272–298. The duplicate-options case generalises the logit. [AER via archive](https://webarchiv.lib.cas.cz:443/wayback/20240201205640/http://dx.doi.org/10.1257/aer.20130047); [RePEc](https://econpapers.repec.org/RePEc:aea:aecrev:v:105:y:2015:i:1:p:272-98); [CERGE-EI WP](https://cerge-ei.cz/pdf/wp/Wp442.pdf).
- Ang, J. and McMillen, D. R. (2013). Physical constraints on biological integral control design for homeostasis and sensory adaptation. *Biophys. J.* 104(2): 505–515. [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3552268). The logarithmic or autocatalytic integrator class is from prior reading; the abstract does not state it.
- Teramae, J. and Tanaka, D. (2004). Robustness of the noise-induced phase synchronization in a general class of limit cycle oscillators. *PRL* 93: 204103. [arXiv](https://arxiv.org/pdf/nlin/0406064).
- Lambert, N., Amos, B., Yadan, O. and Calandra, R. (2020). Objective mismatch in model-based reinforcement learning. *L4DC*, PMLR 120: 761–770. [PMLR](https://proceedings.mlr.press/v120/lambert20a.html).
- Calvo, T., Kolesárová, A., Komorníková, M. and Mesiar, R. (2002). Aggregation operators: properties, classes and construction methods. In *Aggregation Operators*, Physica-Verlag, 3–107 (citation only); Mesiar et al. (2019), set-based extended aggregation functions. [UCM record](https://docta.ucm.es/entities/publication/d3612cbd-9fe3-4e8d-abe9-a15338626cc2/full).
- Anderson, J. R. and Milson, R. (1989). *Psych. Rev.* 96(4): 703–719 (citation and need-probability idea only; the Gamma form was **not** confirmed by the search). [Chater–Oaksford review](https://pages.ucsd.edu/~mckenzie/Chater&Oaksford1999TiCS.pdf).

**Prior reading (not re-checked):**
- *Control and learning:* Simon 1956; Theil 1957; Wonham 1968; Kumar and Varaiya; Feldbaum; Farahmand et al.; Friston et al. 2016 (active inference and learning); Da Costa et al. 2020; Chatterjee and Liberzon 2006; Ionides 2008; Crump et al. 2009.
- *Positive and contracting systems:* Jacquez and Simon 1993; Coogan and Arcak 2015; Como, Lovisari and Savla 2015; Margaliot, Sontag and Tuller 2014; Russo, di Bernardo and Sontag 2013; Slotine 2003; Craciun and Feinberg 2005; Joshi and Shiu 2013; Pikovsky; Nakao, Arai and Kawamura 2007.
- *Jump processes:* Maes et al. (via CCD2, confirmed there); Anderson 2012; Rathinam, Sheppard and Khammash 2010; Neuts (phase-type); Richter (behavioural regulation).
- *Certification and causal inference:* Li, Chu, Langford and Wang 2011; Little and Rubin; Murdoch and Green 1998; Mityagin 2015.
- *Memory:* Anderson 1990; Rasmussen 2013; Zhou, Zha and Song 2013; Xu, Farajtabar and Zha 2016; Ozaki 1979; Lindsey, Shroyer, Pashler and Mozer 2014; Corbett and Anderson 1994.
- *Aggregation and choice:* Gul, Natenzon and Pesendorfer 2014; Echenique and Saito 2019; Grabisch 1997; Miranda and Grabisch; Kolmogorov–Nagumo.

**Repository:**
- Round DE's 00-brief.md and DE1–DE6; critic-CCDD2.md in full; report.md (the summary after round DD, Report 106).
- The ripgrep hits named in the header: CD3, CCD1, CCD2, CE1 and CE3 for Hodge and Maes; CX3, CY4 and CCY2 for switched norms; CL2, CCL2, DB1, DB5 and CCDB2 for Matějka–McKay; CCH2, CJ1, CJ4 and CCDB2 for Oberst–Sontag; CG2 and CCF2 for dual control; CJ2, CV5, CI4 and CW5 for Rasmussen; CD5 for Ozaki; the keramati-gutkin-2014 note.

No dataset or code was downloaded. No experiment was run.
