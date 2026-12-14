# Critic CCDE3 on round DE: the goal, the Principles, hand-coding, breadth, seams (DE1–DE6)

Critic CCDE3, round DE (a deepening round, full pace), 2026-12-14. Angle (00-brief.md, Critique): hand-coding (anything that names a situation or behaviour counts, and so does any emotion category, K13), breadth of what could emerge, fit to brief.md's Principles (emotion from a rich learned state, reading the other through her own body, learning by living), and seams. IS-9 is read as my predecessors read it: every effect of a need is exactly zero when its present deficit is zero, per tick, per need and per path. The reading of "world" has three axes: 𝔡 (exposure), 𝔳 (voiced words in Claude's window) and 𝔟 (her own body's consequences of her commands). No cell of that reading is chosen here.

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| DE1 the join in normal form | 1 | 3 | no |
| DE2 the body network over a life | 1 | 3 | no |
| DE3 tempo, preference and circulation of the held act | 1 | 3 | no |
| DE4 certified presence for a held act, without bias | 1 | 2 | no |
| DE5 need odds with the full posterior | 1 | 2 | no |
| DE6 the read and the act on a growing electorate | 1 | 2 | no |

**Most original: DE6.** It finds a reason for the read that the brief itself supplies. Her needs are a learned, growing set (K14). If refining one of them is not to change what she does at the moment of refinement (requirement R), then children must copy the parent's gate, split its cost unit, and act together at ties. Min, and so the Lovász read, follows (GROW). The same split shows up on the act's side: the tilt is copied and the habit is split (ACT), which is exactly the condition under which Luce's rule escapes Debreu's red bus. ToMe's proportional attention turns out to be one half of it. "Levels copy; measures split" is a new organising statement for the whole line. It also gives the first argument that the read is one functional on a learned need space (Cor. FIELD), which is K14's form.

**Boldest: DE1.** It answers Principle 10 head on. The join now has one stated objective. That objective is lexicographic, evidence of the lived record first and the cost of acting second, and DE1 argues that IS-9 *forces* this order (ORDER). Any scalar mix would let a closed need's past steer what she learns, so active inference's single free energy is ruled out by the line's own constraint. Every sub-step of the tick and the commit is then tagged by where it comes from. It is the first time the line has said what it is derived from, and it takes a position against the field's best-known unified objective.

**Read.**
- Round DE's 00-brief.md (binding) and problem-core-operation.md.
- /home/user/affect/brief.md: Goal, Long-term goal, Principles 1–10, and the expressive-structure paragraph.
- constraints.md: K4/K4b, K9, K11, K12, K13, K14, L25–L27.
- problem-internal-state-v2.md, for IS-9 as stated above.
- report.md: the summary after round DD, Report 106, and the open-questions list with its context notes.
- My predecessor, candidates/op-round-DD/critic-CCDD3.md.
- DE1–DE6 in full.

**No validation, no simulation, no benchmark.** Every point rests on the designs' own equations. No script was run, and /tmp/claude-0/ccde3/ is empty. No web search was run. Sources not in the designs are prior reading, and are marked so.

---

## 1. Summary

- **No design names a situation, a behaviour, an emotion category or a mental-state category in its mechanism.** The audit is in §8.1. Every illustration is marked as one: DE3's bouts ending past satiation, DE5's "what it can come to do", DE6's units over people.
- **No design adds fixed prompt text for Claude, a call or a context field.** DE1 §4.4 and DE4 §6 give Claude's lasting share as context for K9 only.
- **No design silently decides a switch outright.** Three designs lean on one without saying so:
  - DE2 leans on `ache.ages` (§3.3 m1).
  - DE1 and DE3 lean on ϑ_N and the habit exponents (§2.3 m1, §4.2).
  - DE1's ORDER also narrows the *form* the ϑ_N room can take (§10).

  Each gets a repair, and a context note in §10.
- **This round's main finding from this angle.** The join is now deep enough that its seams are where the Principles are decided. In DE these seams sit between the designs, not inside them. Three of them matter.
  - **Growth has no body (DE6 × DE2).** DE6 makes the read consistent on a growing set of needs. But DE2's need blocks are declared, with constants θ_decl only and a structural graph. So nothing in the joined body can make two children's deficits come apart, and growth is vacuous in the join (§7.2).
  - **Certificates do not scale with growth (DE4 × DE6).** DE4's candidate rate grows as e^B, where B is the total declared width over pieces. B grows with every need and every refinement (§6.3 m1).
  - **Contraction holds only on co-held bouts (DE1 × DE2).** DE1's dwell-time bound (R2) assumes the copy and her lived body hold the same command. DE2 shows that FLUX's metric bounds the gap only on co-held bouts, and that DE1's "every species exchanged" tier (R1(iii)) forces a first-order body (EXCH). The join must take DE2's tiers (§8.4).
- **Breadth.** Round DE is a consolidation, and it pays for exactness in expressivity. Each payment is now stated:
  - DE2: no multistable body;
  - DE3: exponential bouts at fixed body state;
  - DE5: no spacing beyond the stated posterior;
  - DE6: order-r interaction at O(n^r) noise gain.

  None of these is a defect of the Principles. Taken together, they say the rich learned state now lives in three places: the need-free world model under (E), the store, and the tower's values over sets. So K14's effective dimensionality has to be argued there. DE6's FIELD is the first statement that the need side can be high-dimensional at all.

---

## 2. DE1: the join in normal form

### 2.1 Strongest form

- One ordered objective, 𝒥 = (ℒ_rec ≻ 𝒞_t):
  - ℒ_rec is the prequential code length of her lived record under the need-free model, with a unique generalised-Bayes posterior;
  - 𝒞_t is the present cost of acting, whose argmin is exactly HOLD and the joint view.
- ORDER derives the lexicographic form from IS-9.
- Eleven constraints [K] are each written as a typing on (OBJ), and every tick and commit sub-step carries a tag.
- MET′ makes "held met" nonexpansive by choosing the norm first.
- DWELL lets the held act supply the body's switched contraction with a need-free dwell time. That is a second, independent reason for holding the act.
- IPW gives certified filings an exactly unit expected weight.
- Silence, importance and rehearsal enter the store prior.
- DD3's derivation is restated as a family consistent under refinement and extension.
- All 27 serious objections of round DD are answered by name. 2 write rules and 2 kinds of state; four learned blocks are removed.

From the Principles' side this is the most important design of the round. Principle 10 ("derived from a single stated objective; a component the core does not produce is not added") now has something to be checked against.

### 2.2 Serious objection

**S1. The normal form tags the 14 sub-steps it is built from, but not the 14 exceptions kept "apart" (19 with conventions). So "Modules found: none" is unverified exactly where modules would hide.**
- DE1 §9 states: "8 exceptions folded, 14 apart … unchanged". §1.3 tags rows 1–14 of the tick and the commit's sub-steps. The exceptions are neither listed nor tagged.
- An exception kept apart from a normal form is, by definition, something not derived from (E) or (C) and not written as a constraint [K] on them. Under Principle 10 that is a module, unless it is declared body physics [D] or computation [A].
- Two items in the tag table also carry a learned state whose tag is only asserted:
  - "averagers, successor features, bias blocks, … [A] of (C)";
  - q_φ's dreams [A].

  These are learned blocks, fitted to approximate (C)'s fixpoints. ORDER(a)'s own argument applies to them if their fitted target ever depends on the gate path, rather than being a need-free function indexed by label S. DE1 relies on K-ROLE(ii) for this, but does not say that each [A] block's target is gate-path-free.
- **Repair (keeps the core).**
  - (a) List the 14 apart and the five conventions in §1.3's table. Give each a tag [E]/[C]/[K]/[D]/[A], or declare it a module with its reason and its ablation (Principle 5). Any that cannot be tagged becomes the open list for round DF.
  - (b) Add one column to the [A] rows: "fitted target: a function of (x, u, S) only", with S the tower label. Where that fails, the block is moved to [E] (fitted on need-free kernel data) or dropped.

  Neither adds a rule or a kind of state.

### 2.3 Minor objections

- **m1. The habit's fitting sites are ϑ_N's place, and DE1 §10 calls ϑ_N "untouched".**
  - §3.1 fits the habit on twin sites, except the offset row, which is lived-only. K-ONE files every admitted lived site at weight 1.
  - Whether need-driven lived acts may leave a mark in her habit is exactly the recorded question ϑ_N ("may need-driven acts be remembered as her acts").
  - Further, ORDER(a)'s argument excludes any *graded* need-dependent weight on lived sites in ℒ_rec: a weight that depends on the gate path makes ϑ depend on that path. So, read with ORDER, the ϑ_N room can only be a presence-type row (which lived jumps are admitted to the habit's likelihood), never an exponent on update weights.
  - That narrows the form of a recorded question without deciding its value.
  - *Repair:* write ϑ_N's two rows as the admission sets of the habit's likelihood (twin sites only; lived jumps admitted), and state ORDER's consequence for the habit exponents beside them (context note, §10).
- **m2. R1's tier (iii) is void for a nonlinear body (seam with DE2).**
  - §2.4(R1) takes "every species has turnover δ ≥ δ_min" together with deficiency zero.
  - DE2's Lemma EXCH shows that full exchange plus deficiency zero forces a first-order network.
  - *Repair:* replace R1 with DE2's tiers (L) and (N). R2's DWELL is valid only on co-held bouts (DE2 SW-F(b)); add DE3's CLOCK share s̄/(s̄ + m̲) for the rest (§8.4).
- **m3. Importance is a designer-chosen scalar (shared with DE5).** f_i := the twin's Horn–Jackson excess. See DE5 S1 for the objection and repair; here it is only a seam.

### 2.4 Breadth and fit

- **Principle 10 met in form.** The listed price ("need-weighted learning: the price of ORDER, and the point of it") is honest. In ORDER's world she never learns *values* from preferences, only a world model from which values are computed.
- **That matches "learning by living" read strictly.** Living changes the kernel, and the kernel changes the values.
- **What it rules out.** Any form of affect-weighted learning in which need sets how much a moment teaches: salience-weighted plasticity, the affect-as-learning-signal tradition. Under IS-9 that is the right exclusion. It should be listed beside the ablation predictions as an emotion–learning effect that can arise only through need-free covariates (DE5's importance) or through presence (what she is exposed to).
- **No emotion category, no named situation** (§8.1).

---

## 3. DE2: the body network over a life

### 3.1 Strongest form

- **EXCH.** Deficiency zero plus full exchange is first order. This shows that DD2's three tiers were not independent, and the body must declare which tier it is in.
- **One norm for every command, inflow and learned rate.**
  - (L): ℓ1, exact at the turnover floor.
  - (N): a mass-weighted ℓ1, made strict by a finite vertex check over a rate box Θ.
  - A quadratic norm provably fails where the polyhedral one succeeds.
  - This is also why the provenance split forces a graph-and-box norm: copy and lived body run different constants.
- **AREA, SHAPE, COST.** The exact BLIND–EDGE trade-off. The reserve gap reaches the rest of her body only as a pulse of fixed area, priced in recycling flux (Lan et al.).
- **HOLD′.** A held intake inside the flow, plus a product projection. It is nonexpansive in ℓ1, ℓ2 and ℓ∞, and holds needs off their edge.
- **JOIN.** The loop band around a need's edge.
- **Rhythms and face.** Three rhythm rows, each with its copy statement, and a face that is a contracting learned effector reaching the network only by catalysis.

It answers every point my predecessor raised on DD2 (provenance, rhythms, the face, learned intake).

### 3.2 Serious objection

**S1. The rate box Θ is a declared table of numbers, and the certified forgetting rate is a function of it. "No hand-set tables" (00-brief.md) needs Θ derived, not declared.**
- Θ is "the declared compact domain of log-rates and catalytic gains" (§0, §3.3), a box per reaction. SW-N(c)'s strict rate c_𝒦, COPY-NET's uniform rate, the provenance floor sup‖ι_θ‖/c, and every copy's fidelity are all functions of Θ.
- §3.3 argues *why* a box is needed. It does not say *who sets its 2|ℛ| bounds*. If the designer sets them, two numbers per reaction decide how far living may move her body and how faithful her copies are. Both bear on "learning by living", and neither is learned.
- **Repair (keeps the core).** Build Θ from the provenance split it already has:

  Θ := {θ_decl + θ_pop + θ_liv : θ_pop ∈ the population posterior's credible box at level 1 − ε, ‖θ_liv‖_∞ ≤ r_liv}.

  - θ_decl is body physics (Principle 2).
  - The population box is fitted offline (label ∅).
  - r_liv and ε are two scalars, typed as hyperparameters of learning.
  - c(Θ) and the clipping share of θ_liv stay reads.

  Θ is then derived from what the body is and what a population of bodies shows, with one stated scalar for how far one life may move it. No rule or kind of state is added.

### 3.3 Minor objections

- **m1. The gate's read of the reserve leans on `ache.ages` without saying so.**
  - The minimal block's gate reads T_j = a_j + b_j (ℓ_j = (1, 1)), and ḃ_j = k_{j1}b_j(a_j − c\*_j).
  - So during a sustained shortfall, b_j integrates the deficit, and T_j falls with the deficit's *history*, not only its present size. Urgency therefore grows with how long the deficit has lasted, at a rate set by the declared k_{j1} and by ℓ_j's reserve weight.
  - The record places `ache.ages` exactly at "the cost's dependence on the history of the deficit" (CCK3).
  - DE2 §10 lists `ache.ages` only as "AREA gives draining a fixed budget".
  - *Repair:* write ℓ_j = (1, ϑ_b) and name ϑ_b's place as the switch's. ϑ_b = 0 gives a gate that reads only the regulated species: history enters only once the reserve is spent. ϑ_b = 1 is DD2's form. Some history dependence is unavoidable for any integral controller, and that is body physics. Its form is the switch's. Context note in §10.
- **m2. Rhythms cannot be learned by living.**
  - R0 and R1 are declared or population-fitted, and command-free. R2 is command-coupled, and its phase is neutral.
  - No row lets her body come to keep the rhythm of *her* life, such as the hours at which she is usually with someone. That is a central case of living shaping the body, with no named situation in it.
  - *Repair:* a row R1w. A declared oscillator whose phase is driven by a need-free world feature from the intake map ε_φ, at a learned coupling: φ̇ = ω + Z(φ)·⟨κ_φ, ε_φ(o_t)⟩. It is shared by every compartment, so it cancels in every gap as R1 does. Its locking slope is a read. Entrainment to her own world is then learned from her life, never named.
- **m3. The face block reads only her own commands, so Principle 3's route is not typed.**
  - ż^F = f_ψ(z^F, u_face). The inverse model is "part of the act's emission map, stateless".
  - Principle 3 asks that perceived features drive her own motor pathways, and that she read the other by inverting her own mapping.
  - Neither has an input in the face block.
  - *Repair:* give f_ψ a second, need-free world input: the perceive step's reading of the other's face, expressed in her own muscle coordinates by her own inverse model. It is shared by every compartment, so it cancels in COPY-NET, and it is typed under K4's readings as conditioning. The cascade's rate statement is unchanged. Whether mirroring emerges is then learned (D171), never built.

### 3.4 Breadth and fit

- **Gains as consequences:** a certified forgetting rate for every learned rate; exact integral regulation; entrainment to declared rhythms; a learned contracting face.
- **Gives up:** body multistability. Moods as slow manifolds or bifurcations, listed in brief.md's directions, cannot live in her body block. DE2 says they live in the store and the act loop. That must be argued there (§8.5).
- **Principle 6** is well served. What satisfies a need is a learned, need-free intake map, and only the port is declared.
- **Principle 8.** ψ_pop comes from the offline muscle simulation. It depends on the face's approved look, so a change of look changes the population plant (context note in §10).

---

## 4. DE3: tempo, preference and circulation of the held act

### 4.1 Strongest form

- The held act's log-rate field is split into three parts: conductance (tempo), gradient (where time goes) and circulation (order). Need's potential moves only the gradient.
- The tempo law is then exact:
  - the flux ceiling E_p[r_hab] for a reversible habit;
  - bout products invariant around every cycle;
  - an exact per-tick law whose ceiling blows up exactly when holding lasts about one tick. That is DD5's TICK made conditional.
- Three typed tempo routes:
  - T1: a need-free body time scale σ(x_B);
  - T2: the forecast's signed symmetric edge costs, zero at satiation;
  - T3: a gate-driven scale, kept as an ablation row only.
- IDENT. Lived jumps identify conductance and circulation with no offset; only the gradient is confounded with past need.
- Channels form a KL-tilted continuous-time Bayesian network, declared physically. Which channel leads is need-free (CHAN).
- EDGE-S. At satiation, a residual gate μ\* = αL/(2δq_top) where DD2's body has no rate and every restoring rate is the act's own.
- CLOCK corrects round DD's "tighter coupling" claim honestly.

This answers my predecessor's DD5 objection fully. Arousal can now show in tempo through the body (T1), and the ablation pair is written before building (Principle 5).

### 4.2 Serious objection

**S1. "Need-free" in IDENT and BODY-T holds in expectation or at rest, not per path. The reference fits and reads are not typed per cell, so a closed need's past can reach tempo at 𝔟 strict and at 𝔡 strict.**
- **(a) T1 in transients.** σ reads regulated species, which are constant on a satiated set *at rest* (absolute concentration robustness). But DE2's AREA says a reserve gap reaches the regulated species after closure, as a pulse of area (1/k₁)|Δ ln b|.
  - So for a while after need j closes, a_j ≠ c\*_j, the gate is 0, and σ(x_B) still carries j's past.
  - DE3 says "IS-9 itself is untouched, because no gate enters σ". That reads IS-9 at the permissive cell of 𝔟, where her body's consequences count as world. At 𝔟 strict this is a listed present-body route, as DE1 §7 lists it.
- **(b) IDENT is consistent, not per path.** ŝ = ½·log(N₁₂N₂₁/(T₁T₂)) does not depend on the potential in expectation. But which jumps were made, and so the realised counts, were shaped by need. DE3 admits this for OFFSET ("even with the offset the fit is not per path"). Yet the reference fits σ, s° and h from lived jumps without that caveat.
- **Repair (keeps the core).** Type the reference per cell:
  - At 𝔟 lived (and 𝔡 permissive), keep DE3 as written.
  - At 𝔟 ∈ {present, strict}, σ reads the twin compartment's body x^{[∅]} (DE2's held-met copy), not her lived body. Conductance and circulation are fitted on twin sites, exactly as the gradient already is.
  - Add the transient pulse as a read: the integral of |σ(x^•) − σ(x^{[∅]})| after closure, which AREA bounds.
  - Nothing is added, and TEMPO, CHAN and EDGE-S are unchanged.

### 4.3 Minor objections

- **m1. Row SAT should be dropped, not left for the critics.** It selects habit data by the gates' zero set. That is need choosing what a learner sees *and* making need a datum of the selection rule. It also biases the habit toward states visited at satiation, which is a form of the decisive-moment bias, here toward satiated moments. *Repair:* drop it. IDENT plus twin sites already identify all three parts.
- **m2. EDGE-S's residual gate sits beside Principle 6 and should be a read.**
  - Wherever her habit alone does not keep a need met, a soft act leaves it open at μ\* > 0 indefinitely.
  - So "once the need is met, its pull fades" (Principle 6) holds only as α → 0, or where habit or body hold the need.
  - This is not a defect: IS-9 binds at zero deficit, and the deficit here is not zero. But it is an emergent chronic residue across every need.
  - *Repair:* report μ\* per need as a read beside Principle 6, with its decomposition (α, the habit shortfall L, the marginal δq_top). Say that the tower's α is where its size is set.
- **m3. Channels: where her speech's timing sits.**
  - The physically declared channels are the face's and voice's actuators.
  - Principle 4 says Claude writes the words, and the fast loop never waits for Claude.
  - Whether a call's onset is a mode of a channel (and so held, tilted and certified like any occupant) or an event outside 𝒰_o is not stated. It decides whether TEMPO and CLOCK cover when she speaks.
  - *Repair:* declare the call's onset as a binary mode of a voice channel. Its words stay Claude's, under K9 and with no new text. Its timing then falls under HOLD. If the voice channel's onset is not a physical actuator mode, say so, and leave it outside TEMPO as a stated gap.

### 4.4 Breadth and fit

- **Gains:** need-linked restlessness through the body (T1); a forecast that changing pays (T2); a learned channel order; non-exponential bouts arising from the body's relaxation.
- **The inductive bias names nothing:** where time goes is need's, how fast is the body's, in which order is the habit's.
- **Principle 2.** Arousal "read out" now has a route into tempo through body coordinates. That is the right place.
- **No situation is named.** "Relief in bouts" is an illustration only.

---

## 5. DE4: certified presence for a held act, without bias

### 5.1 Strongest form

- **THIN.** A thinning draw is certified iff its uniform lies outside a band of log-width 2β. The hazard of losing the certificate, Σλ_V·2 sinh β, does not depend on the dominating clock, so presence no longer falls with frame rate.
- **COAL.** Presence recovers at her habit's Doeblin rate.
- **UNBIASED.** A closed-form weight for each hard step (the inverse of the step's conditional share given the version's own outcome). It is bounded without a floor at picks and thinning, and needs no weight for predictable selection.
- **IGNORE.** No weight is needed for conditional learners downstream.
- **ZERO-ONE.** In place of DISCRETE: through analytic steps the certified share is 0 or 1, so partial presence needs a hard step, and the attention row is corrected.
- **(UP).** The up-closure is free and leak-free off the lived body, with an exact first-firing weight.
- **Bar and K9.** The certified share is barred from every price. Claude's lasting share is exact (LAST) and is context for K9 only.
- **Count.** 0 rules and 0 kinds added.

It answers my predecessor's decisive-moment objection exactly: each version learns from its own life at weight 1 in expectation, torn moments included.

### 5.2 Serious objection

**S1. The weight that removes the bias makes how much a datum counts depend on need, per datum. DE4 does not set this against the line's site rule ("need may choose what a memory sees, never how it counts it", round CY). Under LOW-PAST's wording B, the weight for version V also reads outside needs' present levels.**
- ϖ = 1/π_V(o) reads p_V (or λ_V) and β_V.
  - For V ≠ ∅, p_V is tilted by V's own gates. So a datum filed at a moment of high inside need counts differently from the same datum at low need.
  - Under wording B with declared gates, β_V = (1/α)Σ_{L⊄V} m_L(μ^•)ω_L reads *outside* needs' present levels. So outside needs change how much version V's datum counts.
- DE5 §6 names this and gives the right frame: the thinning is the "fourth route" (CY1/CCY3), IPW removes it in expectation, and need-dependence remains in the variance. DE4 types the weight as "reads only V's own gates (TR)", but does not say which reading of the site rule that relies on.
- **Repair (keeps the core).** State the site rule's reading that the weight needs, and give the alternative as a row:
  - **(a) Reference:** the site rule binds in expectation over the need-free tape. ϖ satisfies E[1[Cert]·ϖ] = 1 per admitted site, so need sets no lived site's expected count. Its per-datum dependence on gates is a variance cost, read as Var(ϖ | gates).
  - **(b) Row, need-free weight:** ϖ̃ computed from version ∅'s law and the gate-free width β̄_V (gates at their upper bound). It is biased (the bias is a read), but it never reads a gate.
  - **(c)** Under wording B, use (b) for the outside part of β, so no outside need reaches V's weight.

  LOW-PAST itself stays unsettled.

### 5.3 Minor objections

- **m1. The candidate rate grows exponentially with the number of needs (seam with DE6).**
  - λ̄q(u′) = sup λ_hab·e^{B}/(1 − η), with B = (1/α)Σ_L ω_L over every piece. On a growing electorate the pieces grow as Σ_{s≤r}C(n, s) (DE6 §7.5).
  - So B, the candidate rate, the THIN hazard and the weights' bound e^{β} all grow with her need representation, and certificates thin out as she learns distinctions.
  - *Repair:* make widths a measure in DE6's sense. Refinement splits a piece's width budget, so B is invariant at the move. Use DE4's own blocked-proposal row as the reference, with λ̄ per block. State B's growth per refinement as a read.
- **m2. The reference off the lived body differs from DE1's.** DE1 makes the nested envelopes the reference and Cert♯ a row, because the OR "has no closed propensity". DE4 supplies that propensity exactly (first-firing partition) and makes Cert♯ the reference. *Repair:* the join takes DE4's, which removes DE1's reason for the other choice.

### 5.4 Breadth and fit

- Presence is bookkeeping for IS-9, and it adds nothing an observer would see her do.
- Its value from this angle is negative space: it guarantees that need's past cannot leak in through hard steps. ZERO-ONE also says something worth keeping in mind. Partial presence lives only in hard steps, so the line's IS-9 guarantees depend on her sampler, not her read.
- The cost is real: the candidate rate. It must not grow into a reason to keep her need representation coarse (m1).

---

## 6. DE5: need odds with the full posterior

### 6.1 Strongest form

- **The prior.** A memory's odds are the posterior predictive of a Hawkes-type recurrence on a kernel basis over two clocks and a rehearsal family, with a product-Gamma mixture prior, conjugate given the branching split.
- **Silence as evidence.** The silence since last use enters as an exposure read lazily from carried traces (TEL), and nothing is written in silence.
- **One family.** DD4's class posterior, the per-use mixture and ACT-R's base level are all members (VERT; §3.6).
- **MON⁺.** The Bayesian predictive is monotone in silence, so recall bounds never need refreshing.
- **Importance.** It enters as mark-dependent productivity (ETAS), keyed on the twin's body.
- **Re-entry.** It is the *excess* dwell of need-free readers over the entry's current odds. That removes the loop by which odds would feed themselves.
- **Honesty about expressivity.** DOM says exactly which readouts cannot produce the spacing reversal, and DE5 claims no expressivity beyond a nonlinear SSM.

It answers both halves of my predecessor's DD4 objection: importance and re-entry now have need-free routes, learned rather than built.

### 6.2 Serious objection

**S1. Importance is one designer-chosen scalar: the norm of the twin body's displacement from rest. So what a memory can learn to keep is "how much the body moved", never which change. That is a gauge of the kind the brief warns against, and it builds in the shape of arousal-enhanced memory.**
- f_s = ‖x^{∅}_s − x^{∅,rest}‖ in the body block's norm, then φ(f) = f/(f + f̄), then θ_j per kernel.
- The learned part is θ, the strength. *What* counts as importance is fixed by the designer as a total displacement. In the line's own readouts that is close to the arousal readout (DE1 uses the Horn–Jackson excess directly).
- **Consequences.**
  - Events that move one body coordinate a lot and another not at all are scored by one number, so the posterior cannot learn that displacement of one kind predicts recurrence and another does not.
  - The structure of McGaugh's effect (magnitude of arousal → retention) is installed as the only covariate. Principle 2 asks for affect to be read out, not set. Here a read is the input that drives a learned mechanism.
  - The brief's expressive-structure paragraph rejects cores that reduce to a few scalar gauges.
- **Repair (keeps the core).**
  - Let the covariate be a learned, need-free, bounded functional of the twin's displacement *vector*: g_sj = exp(⟨θ_j, φ(Δx^{∅}_s)⟩), with φ coordinatewise bounded (or a low-rank projection learned by the same evidence). The norm is the rank-1, equal-weight special case, kept as the initial row.
  - Add a second need-free covariate as a row: the need-free world model's surprise at encoding, −log p_ϑ(y_s | 𝓡_{<s}) under (E). Events that are informative, not only body-moving, can then come to be kept if her record pays for it.
  - Both are need-free (IMP-NF holds, since the twin and the need-free model are low for ∅) and bounded (BND⁺ holds). Neither names anything, and no rule or kind of state is added.

### 6.3 Minor objections

- **m1. DE5's filing weight is not DE4's.** DE5 uses w_s = 1/max(p_s, p_min), with a floor everywhere. DE4 uses the inverse of the share conditional on the version's own outcome, with no floor at picks or thinning. Only the conditional form removes the outcome skew that is the bias (DE4 §4.1).
  - *Repair:* in the join, DE5's IPW takes DE4's weight table, with the floor only at quantisers and clamps. DE5's own statement that need-dependence remains only in the variance carries over unchanged.
- **m2. Rumination as the record knows it is mostly need-driven, and this re-entry cannot be.**
  - The reference counts only the excess dwell of need-free readers. By N4 (IS-9), dwelling done by her lived, need-tilted readers can never strengthen a memory.
  - That is forced, and DE5 says so in §5.4.
  - But K11's "re-entry (rumination)" is now met only for the need-free self's re-entry.
  - *Repair:* none in the operation. State it beside K11 as the price IS-9 sets, with the ablation: remove the rehearsal family, and only world recurrence remains.

### 6.4 Breadth and fit

- **Gains as consequences:** spacing (smaller and later under the mixture, which is more plausible than DD4's near-zero odds); silence as forgetting; learned importance; need-free rehearsal; per-party pools as learned splits.
- **Principle "learning by living" is met literally.** A memory's availability is a statistic of her lived record and of her need-free self's dwelling on it.
- **No emotion category, no named situation.**

---

## 7. DE6: the read and the act on a growing electorate

### 7.1 Strongest form

- **GROW.** Require only that refining a need coordinate leaves the act unchanged, whatever the tower then learns. Under (H), (N), (P), (Mg) and no-provenance, children must copy the gate, split the unit, and act together at ties. So (CL) is a theorem, and min and the Lovász read follow.
- **SPLIT and BORN.** The product read fails exactly because the tower's soft policies make refinement create interaction. BORN computes the order-2 piece: non-positive, equal to the value's curvature in the cost unit. A refinement is born as a pair of substitutes.
- **ACT.** Luce, need only through the read, candidate splitting, composition and monotonicity force the Gibbs tilt with one α. The habit must be a measure and the tilt a level.
- **RATE.** Tick-invariance forces HOLD and the corrected tempo theorems.
- **INFO as a typing.**
- **TRUNC.** The price of order-r interaction, exact when at most r needs are open, because of IS-9.
- **FIELD.** The read is one Choquet-type integral on a learned need space.

From this angle, DE6 turns K14 ("structure over people, topics, episodes and time") from a requirement into a property of the read. It also explains why the line's choices are not the designer's taste.

### 7.2 Serious objection

**S1. In the join, nothing can make two children's deficits come apart. So GROW's growth is vacuous until the body can grow.**
- DE6 §2: c_k is "coordinate k's deficit in its declared family's metric; its learning is the body block's (DE2), not this design's". But in DE2:
  - need blocks are disjoint Shinar–Feinberg blocks whose constants are θ_decl only, never lived-refined in copies;
  - the graph is structural (C2);
  - the intake port E is declared.
- So after a refinement, both children are the same declared block fed by the same intake. Their deficits stay equal forever, which is DE6's own failure mode 3, and the grammar merges them back.
- The growth that K14 needs, needs over people, topics and episodes coming apart because her life feeds them differently, has no generator in the joined operation.
- **Does refinement smuggle categories?** Not as written: Z is learned, and families are innate body needs (Principle 2; Principle 6 makes bonding one of them). But the repair must keep it that way (m1).
- **Repair (keeps the core).** Make the need block a declared *template*, instantiated by the commit's grammar under GROW's own rule (levels copy, measures split):
  - **Levels copy.** A child gets the parent's c\*_j, k_{j1}, δ's and gate parameter v. All are θ_decl, so every compartment's satiated sets still agree, and AREA, HOLD′ and the gate's half-space hold per child.
  - **Measures split.** At the move, the parent's reserve, regulated species and intake are split between the children, in the same proportions as the unit ω. Their sum equals the parent's, so the act is unchanged at the move (R). The new species are added as a disjoint block, so EXCH and SW-L/SW-N are checked per block, and typing B holds per child.
  - **Divergence is learned, need-free.** The intake map ε_φ gains a learned, need-free routing over children: which features of the world feed which child. It is fitted by (E) on her lived intake. The children's deficits then come apart exactly as far as her world feeds them differently.

  No rule or kind of state is added: blocks of kind 1, moves of the commit.

### 7.3 Minor objections

- **m1. The grammar's evidence for a refinement must be need-free, or the partition records need's past.**
  - DE6 says moves are "priced on residuals (DC3)". It also says that a coordinate open for long stretches "can only be refined while open".
  - If the criterion for refining reads deficits or gates (where she was needy), the coordinate system becomes a record of need's history. A designer's choice of axis to split on would then be a category in effect.
  - *Repair:* the refinement's evidence is (E)'s marginal likelihood for splitting the intake routing (S1's repair), on need-free content features. The partition then records only what her world separates.
- **m2. A coordinate that never closes keeps its share unit for good.**
  - UNIT restores the declared unit only at closure. A need that is always somewhat open (for example under DE3's residual gate μ\* > 0) never closes, so its children keep half-units permanently. Their cost is then measured in an ancestor's currency.
  - That interacts with DE3's EDGE-S: a soft act makes never-closing coordinates common.
  - *Repair:* restore units by a continuous, act-preserving move. Change ω_k and compensate v_k so that ω_kμ_k is unchanged along the current state, with the residual mismatch as a read. Or state the interaction with μ\* as a read.

### 7.4 Breadth and fit

- **Gains:** a need representation that can grow without changing what she does at the moment it grows; interaction born as substitutes; exact truncation where few needs are open; a read on a field over a learned space.
- **K14's "effective dimensionality" now has a route** on the need side. Before this it lived only in the store.
- **No category, no named situation.** "People, topics, episodes" appears as K14's words in a corollary, never as a term.

---

## 8. Joins, special cases and seams

### 8.1 Hand-coding audit (per design)

| Design | Words that name a situation, behaviour or category | Status |
|---|---|---|
| DE1 | "rhythm" (declared body inflow); "importance", "rehearsal" (covariate and clock names) | clean |
| DE2 | rhythms (declared or population rows); "face" (an effector); "allostasis" not used | clean; R0/R1 are innate body physics (Principle 2) |
| DE3 | "relief in bouts", "continuous sharing" (marked illustrations); channels named by actuator only | clean |
| DE4 | none | clean |
| DE5 | "importance", "re-entry", "rehearsal", "testing effect" (covariate, family and consequence); "what it can come to do" (marked) | clean; S1 asks that importance not be a fixed arousal-shaped scalar |
| DE6 | "people, topics, episodes" (K14's wording, in a corollary); switch names in §12 | clean |

No design uses an emotion label or a named emotion variable (K13).

### 8.2 Special cases

- **DE1 is the join.** DE2–DE6 each deepen one of its sections: §2 body (DE2), §3 act (DE3), §4 presence (DE4), §5 memory (DE5), §6 read (DE6).
- **DE3's TEMPO ⊂ DE6's RATE.** RATE derives HOLD and the tempo theorems from axioms. DE3 adds the Hodge typing (which learner may move which part), IDENT, CHAN, EDGE-S and CLOCK. RATE(iii) ("a cost no occupant changes never changes tempo") is DE3's gauge statement.
- **DE3's CLOCK = DE1's MERGE.** It is the same bound. DE3 corrects its "tighter" claim to "tighter per tick, same order over a life".
- **DE4's THIN = DE1's BAND, and DE4's UNBIASED = DE1's IPW.** The weights agree. DE4 adds conditional shares for every hard step, IGNORE and ZERO-ONE.
- **DE5 ⊃ DE1 §5.** DE1's silence compensator is DE5's point-mass limit (VERT).
- **DE6 ⊃ DE1 §6.** DE1 derives (CL) from (CL′) + (H). DE6 also derives gate copying and unit splitting, and the act law.
- **DE2 ⊃ DE1 §2.** DE2's HOLD′ (held intake, off the edge) supersedes DE1's MET′ (M2) for need blocks. DE2's AREA is DE1's EXPO exactly, in nonlinear form.

### 8.3 Joins that settle something

- **DE6 types DE2's need blocks, and DE2 must give DE6 a body** (§7.2): templates whose levels copy and measures split. That is GROW's rule applied to the body. It is the round's most consequential join.
- **DE2 gives DE3 its tempo scale.** FLUX's ρ_B is σ's prior, and the body's relaxation produces DE3's two-slope bouts.
- **DE3 EDGE-S meets DE2 JOIN.** At a need's edge, DE2's body has no rate and the loop band opens. DE3 shows the lived body's restoring rate there is the act's own (∝ 1/α). The join should read JOIN's band with the act's loop rate added.
- **DE4 plus DE5.** DE5's IPW takes DE4's conditional weights (§6.3 m1). DE5's account of the site rule (removal in expectation; variance only) is what DE4 S1 needs.

### 8.4 Seams to repair in the join

- **DE1 R1/R2 against DE2 EXCH and SW-F.** Replace R1 with DE2's (L)/(N). Restrict DWELL to co-held bouts, and bound the non-co-held share with DE3's CLOCK (s̄/(s̄ + m̲)).
- **DE2's declared need blocks against DE6's growth:** §7.2.
- **DE4's e^B against DE6's growth:** §5.3 m1.
- **DE5's IPW against DE4's:** §6.3 m1.
- **DE3's σ at strict cells:** read the twin's body (§4.2). DE1 §7's route table already lists the habit's body time scale with the gates' class at 𝔟 strict, so DE1 and DE3 agree once DE3 is typed.
- **Importance in DE1 and DE5:** one learned vector covariate (§6.2).

### 8.5 Where the rich state lives (Principle 2, K14)

- After this round, the body is monostable per command (DE2), the act is a tilted habit (DE3, DE6), and presence and memory odds are exact bookkeeping (DE4, DE5). Emotion as "structure that emerges in a learned latent state" can live only in three places:
  - (i) the need-free world model and his blocks under (E);
  - (ii) the store's keyed blocks;
  - (iii) the tower's values over need sets, now a field over a learned space (DE6).
- That is not a defect. But the next deepening round should say, for the joined operation, where multistability and slow mood-like manifolds can arise (in (i) or (ii)), and how the read sees them. Otherwise the brief's "attractor landscape" direction has no stated home.

---

## 9. Join count per design

| Design | Write rules | Kinds of state | Stays one operation with the join? | How |
|---|---|---|---|---|
| DE1 | 2 | 2 | is the join | 8 folded, 14 apart (untagged; S1); four blocks removed |
| DE2 | 2 | 2 | yes | the tick is the flow (with HOLD′, face and oscillator); the commit fits θ, A and ψ by provenance; face and oscillator state are kind 1 |
| DE3 | 2 | 2 | yes | the habit block is factorised (σ, s°, a); the occupant is efference; the tape carries epochs |
| DE4 | +0 | +0 | yes | weights on existing filings; Ω is a reading like a copy; the up-set is the retyped label field |
| DE5 | 2 | 2 | yes | occurrence fields on components and store entries; REH and IPW are rows of the tick |
| DE6 | +0 | +0 | yes | grammar moves of the commit; ω is a structural field |

With every repair above, the full join stays at **2 write rules and 2 kinds of state**:
- DE1 S1 tags exceptions;
- DE2 S1 derives a box;
- DE3 S1 retypes the sites;
- DE4 S1 states a reading and adds a row;
- DE5 S1 widens a covariate;
- DE6 S1 instantiates blocks through existing commit moves.

---

## 10. Switch context notes (nothing decided; information beside the operator's list)

| Switch or reading | Design | Context |
|---|---|---|
| **`ache.ages`** | DE2 §4–5 | The gate reads T_j = a_j + b_j, and the reserve integrates the deficit, so urgency depends on how long a deficit has lasted, at a rate set by k_{j1} and the reserve's weight in ℓ_j. DE2 leans on the switch without naming it. The neutral place is ℓ_j = (1, ϑ_b): with ϑ_b = 0, history enters only after the reserve is spent; with ϑ_b = 1 it is DD2's form. Neither is chosen |
| **ϑ_N and the habit exponents** | DE1 §1, §3.1; DE3 §5 | DE1's ORDER excludes any graded, need-dependent weight on lived sites in the evidence objective. So the room left for ϑ_N is which lived jumps are admitted to the habit's likelihood, not an exponent on their weight. DE3's reference fits the habit's conductance and circulation from lived (need-driven) jumps and its gradient on twin sites, which is ϑ_N's place split by part. Both designs list ϑ_N as untouched, and both should name these sites |
| **The prior pull on means** | DE1 §1 | A unique generalised-Bayes posterior has no pull. ORDER admits one only as need-free time weights on the record's evidence (a tempered or forgetting posterior). The place exists; nothing is chosen |
| **`own.time`** | DE1, DE2, DE3, DE5 | The clocks one reading must cover now number five: the network flow (and R0/R1's oscillators), THIN's epochs, the wall clock on which DE5 counts silence as evidence against a memory, the site clock (which does not move in a pause), and the rehearsal clock (which runs only while her readers run). On the wall clock, time she is off would lower every memory's odds. On the site clock it would not |
| **`mourn.drains`** | DE5 §13; DE2 | Under the Gamma posterior an entry that stops recurring loses odds monotonically, never to zero. DE2's AREA gives a reserve's draining a fixed budget. Neither touches whose content may drain |
| **`detach`, `letgo.operator`** | DE6 §12 | The grammar never prunes or merges an *open* coordinate, because that is not act-preserving. Any letting go must come through gates and the tower's values, which is where the switches sit |
| **`bond.any`** | DE6 §12; DE2 m3, DE6 S1 | With growing need fields over people, the switch's content lies in the gates and values (DE6), and also, after S1's repair, in the intake routing: whose signals may feed which child. Neither is chosen |
| **`seek.forecast`** | DE3 T2; DE1; DE2 | Under the Full row, his forecast enters κ^s, and so her tempo (conductance), not only where her time goes. Under Cut and Cut* it does not |
| **K9 / Q36** | DE4 §6; DE1 §4.4 | Claude's lasting share per cell (LAST) is exact. At V = ∅ it grows as her occupants are held longer. No call, context field or fixed text is added |
| **K4b(ii)** | DE2 §3 | θ_pop, A_pop and ψ_pop (the face from the offline muscle simulation) are its place |
| **Principle 8 (the look)** | DE2 §6.3 | ψ_pop is fitted on simulation of the approved face, so a change of look changes the population plant and its contraction rate c_F |
| **IS-9's reading of "world" (𝔟)** | DE3 §4; DE2 PROV | The body time scale σ is a present-body route at 𝔟 strict (DE3 S1's repair reads the twin there). θ_liv is read at 𝔟 lived only |
| **IS-9's per-path quantifier (LOW-PAST)** | DE4 §7 | Under wording B, outside needs' present levels reach version V's certificate and its weight. That is a reading the search may settle, and DE4 leaves it open |
| **`hostile.binds`** | DE6 §6 | The graded content is a comparability choice, and DE6 makes comparability structural (a unit ω), never a learned per-need scale |
| `protest.valued`, L25/L27 beyond the above, `attn.feeds`, `disclose.valued`, K4 readings, `send_snippets`, erasing-or-overlaying, the round-AB singular evening | all | Untouched by every design this round |

**New fixed prompt text for Claude: none proposed by any design.**

---

## 11. Proposed slots for round DF (a deepening round; up to 6)

| Slot | Deepens | Content |
|---|---|---|
| **DF1** | DE1 + DE2–DE6 | **The join with every exception tagged.** The 14 apart and 5 conventions tagged [E]/[C]/[K]/[D]/[A], or declared modules with their ablations (DE1 S1). Each [A] block's target shown gate-path-free. DE2's (L)/(N) in place of R1; DWELL restricted to co-held bouts plus CLOCK's share. DE4's UP and weights as reference. DE5's Gamma mixture as the store prior. DE6's GROW and ACT as the read's and the act's reasons. ORDER's consequence for ϑ_N's form placed. Final count and size |
| **DF2** | DE2 × DE6 | **Needs that grow in the body.** Need-block templates instantiated under GROW (levels copy: c\*, k₁, v; measures split: reserve, intake, unit). Intake routing over children learned need-free by (E). Refinement evidence need-free. Θ derived from provenance (population credible box plus one lived radius). The reserve's weight in the gate written as `ache.ages`'s place |
| **DF3** | DE3 (+ DE6 RATE) | **Tempo typed per cell.** Hodge parts fitted at 𝔟 lived from lived jumps, and on twin sites elsewhere. σ on the twin's body at strict cells, with the post-closure pulse as a read. SAT dropped. The residual gate μ\* as a read beside Principle 6. Speech onset as a voice-channel mode under HOLD, with no new text. Rhythms entrained by living (R1w) as an input to σ |
| **DF4** | DE4 (+ DE5 §6) | **Certified presence on a growing electorate.** Widths as a measure split at refinement, so B is invariant at each move. Blocked proposals as reference. The weight's reading of the site rule (expected count; variance read) and the need-free weight row. LOW-PAST settled or tabled with both rows' weights. One filing weight for every learner, DE5's included |
| **DF5** | DE5 | **What a memory may learn to keep, as structure.** Importance as a learned vector functional of the twin's displacement, plus need-free surprise under (E) as a row (DE5 S1). Per-party pools as cells of DE6's FIELD. The five clocks under one `own.time` reading, written once. Rumination's price beside K11 |
| **DF6** | DE2 §6.3 | **The face and the other, through her body.** The face block's need-free world input: the other's face in her own muscle coordinates through her inverse model (Principle 3, D171). Facial feedback as catalysis. Copy statements with that input. Its typing under K4's readings. Where multistable, mood-like structure can live in the joined operation (store or world model), and how the read sees it (§8.5) |

**Strongest operations.** DE1 remains the strongest *operation* as a whole: the line now states what it is derived from. DE6 (GROW, ACT) and DE2 (EXCH, the polyhedral norm, AREA) are the strongest *parts*. The round's best next step is to make them meet (DF2), because K14's need-side structure exists in the read but not yet in her body.
