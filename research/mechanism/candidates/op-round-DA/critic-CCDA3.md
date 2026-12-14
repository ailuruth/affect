# Critic CCDA3 on round DA: the goal, the Principles, hand-coding, breadth, seams, and IS-9 per tick, per need and per path (DA1–DA6)

Critic CCDA3, round DA (a widening round; full pace), 2026-12-14. Angle (00-brief.md, Critique): hand-coding (anything that names a situation, behaviour, emotion category or mental-state category counts), breadth of what could emerge, fit to brief.md's Principles (emotion from a rich learned state, reading the other through her own body, learning by living, Claude's reinterpreting role), seams, and the IS-9 satiation constraint per tick, per need and per path. I was asked to look hardest at:
- DA1's keys on her actual body against DA6's keys on a label copy;
- DA3's "value exactly zero wherever a need is closed", and what giving up reserve value costs;
- DA4's need as present stakes, and its thresholds for items returning;
- DA5's reading of his face through her own muscle and voice controls, and whether need choosing where she looks stays outside what lasts;
- DA2's intermediate lives.

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| DA1 the keyed join on the lived body | 2 | 3 | no |
| DA2 every quantity carried in every admissible life | 2 | 3 | no |
| DA3 satiation is an absorbing boundary | 1 | 3 | no |
| DA4 the priced read | 1 | 3 | no |
| DA5 synthesis attention through her own generator | 1 | 3 | no |
| DA6 one keyed memory family, written and read in one life | 1 | 2 | no |

**Read.**
- Round DA's 00-brief.md (binding) and problem-core-operation.md.
- brief.md: Goal, Long-term goal (S4–S6), Principles 1–10, the expressive-structure paragraph.
- problem-internal-state-v2.md (the constraints carried from IS-9); constraints.md §§1–3 (K12, K13, K14).
- report.md: the summary after round CZ, Report 102, the open-questions list with the context notes beside it (IS-9's "world", `own.time`, K9/Q36, the prior pull, `mourn.drains`, ϑ_N, `attn.feeds`).
- Round CZ: critic-CCZ3.md (my predecessor: its IS-9 reading, objections and DA slots), with the CZ2 and CZ6 sections the DA slots touch.
- All six round-DA designs. DA3, DA4 and DA5 in full. DA1, DA2 and DA6 in full for their operations, ledgers, propositions, counts and switch tables; their clause tables, source lists and check tables were skimmed.

**No validation was run.** Four short equation checks (X1–X4, §10) are in /tmp/claude-0/ccda3/checks.py, with output in checks.out. Each evaluates a formula on fixed or random numbers. None models her, a partner or a scenario. No web search was run. Outside works are cited from the designs' own checked records or from prior reading.

**Reading of IS-9 used throughout** (kept from CCU3–CCZ3). The binding text says every effect of a need is exactly zero when that need's present deficit is zero. Operationally, per tick, per need and per path, the act at t depends on a past need only through:
- class-1 information (beliefs the act reads only through gated forecasts);
- consequences in the world;
- class-2 blocks whose estimand is defined, and whose sites are weighted, as in a never-needy life with the same world.

Prop. B's corner (present reads of an open need's deficit on her actual body) is recorded as admissible or not under the recorded reading of "world". This round names three axes of that reading:
- 𝔡: exposure;
- 𝔳: her voiced words in Claude's window;
- 𝔟: her own body's consequences of her own commands.

"Per path" is CY2's counterfactual sense: hold the world record and her tape fixed, and rewrite a need's whole past.

---

## 1. Summary

- **No design names a situation, a behaviour, an emotion category or a mental-state category.**
  - The nearest names are DA3's "risk attitude", DA6's "storage" and "retrieval strength", DA4's "consideration set" and DA5's "identity" and "pose". On reading, each is a functional of the operation's own quantities: the curvature of a learned value, realised information, the support of a mixture weight, and nuisance sources of a renderer.
  - DA3's TD residual δ_t is offered as a read, not a variable. It is the most natural valence readout the line has produced (Principle 2: "valence … read out of it, not set"), and DA3 keeps it out of the act and out of Claude's prompt. Nothing is hand-coded (§8.1).
- **The round's main finding from this angle: reading him through her own body now has a defined space and a typing (DA5).**
  - His face is explained as what *her* muscles would have to do, through *his* anatomy, under the room's light. His voice is explained as her voice program run on his controls.
  - The −log q correction makes the estimand independent of the proposal. So an amortised inverse, trained on anything, may propose but never decide what is believed.
  - Need may choose where hypotheses are sought (precision), never what they are worth (belief).
  - This is the first time Principle 3's "infers another's state by inverting its own generative mapping" and IS-9's "need may key or query, never weight" are one sentence in perception.
- **DA5 stops one layer short.** It inverts her body to his *commands*, not to his *state*. His dynamics over commands are a world block, so his state is not read through her own state-to-expression map (§6.2 S1). The repair keeps SA and uses her own need-free habit as the prior over his commands, evaluated at a latent placed in her own state space.
- **DA1 and DA6 are the two halves of one key form.** DA6's SPLIT writes her lived deficit on a label's coordinates as κ^{[R]} + Δ^{¬R}:
  - DA1's reference (lived key, lived query) is the sum;
  - DA6's reference (copy key, copy query) is the first term;
  - DA6's row (two columns) holds both.

  So the slot's choice is one record column and one query coordinate, set by the 𝔟 cell, not a fork in the design. DA1's serious seam is that it puts its reference at the permissive cell on all three axes at once (lived body, voiced words, exposure) while saying this "decides nothing". Its two headline repairs, keys on the lived body and Claude's lasting reach, hold per path only there (§2.2 S1).
- **A shared defect in DA1 and DA6:** their camera route inverts *her* face model on *his* image with no slot for his identity, and DA1 reads the amortised inverse directly as the percept. With him at rest, the read command is non-zero, with norm 2.67 against a true 0 (X3). DA5's identity nuisance s_b and its corrected read repair both.
- **DA3 is stricter than IS-9 inside the forecast.** It stops a need's value at the first closure inside a forecast ("absorbing"). IS-9 constrains only needs that are closed *now*.
  - So while a need is open she cannot prefer a satiation that lasts to one that is immediately lost. In X1 both acts score 1.0 under absorption, against 17.1 and 3.3 when absorption is applied at the present only.
  - Prop. GIVE then overstates what IS-9 costs. The true price is only the value of reserves read *while sated*, not the reopening terms read while the need is open.
  - The repair takes the alive set as A_0 ∩ O(x_s), not the cumulative intersection, and puts the exact zero in the act's gate (which already has it), not in the value's features.
- **DA2's intermediate lives.** The read version L_t = {k : μ_k ≥ U_t} is a life in which only some of the open needs ever tilted, on a body run with counterfactual acts against the actual world.
  - At partial gates she acts on beliefs from a self that no one lived. It is a hybrid, the same object CCZ1 objected to in CZ2's copies.
  - With one uniform drawn afresh each tick, the read life flips on half the ticks at μ = ½ (X2: 0.50 against 0.03 with a slowly varying uniform). The fast face loop then reads alternating lives at frame rate.
  - The repairs keep the trace:
    - a deterministic in-law read, Σ_S min_{k∈S} μ_k Δ_S q, which is the Choquet integral of the set function against the gates, for every reader that keeps no record;
    - a need-free uniform that varies slowly over time, for draws.
- **DA4's consideration thresholds are partly a sampler's.** The default is the NPMLE over M context draws. Its support is bounded by the number of distinct draws (Lindsay), and it moves when the draws are redrawn (X4). The repair: deterministic quadrature nodes for the need-free predictive, held across ticks, with their number tied to the capacity C.
- **Need choosing where she looks stays outside what lasts in DA4 and DA5**, except through her acts (exposure, 𝔡 = 0). One typing sentence is missing in DA5: the label-∅ read must use its own balance-heuristic denominator, without the tilted components (§6.3 m1).
- **Picks.**
  - Most original: **DA5** (synthesis attention: keys rendered by her own generator, with a correction term that makes amortisation and need-as-query admissible in perception).
  - Boldest: **DA3** (it brings a learned value, a state-dependent risk attitude, into a line that had kept value out, and recasts IS-9 as a boundary condition).
- **None fatal.** Every serious objection has a repair that keeps the design's core.

---

## 2. DA1: the keyed join on the lived body

### 2.1 Strongest form

DA1 writes the join once more around one sentence: need may key or query what lasts, never weight or filter it.
- Every memory takes every admissible site at weight 1.
- A labelled memory files, beside each site, the gate her actual body computed. That value is already a store column, so the key adds no storage.
- The read queries on the same body, so key and query never disagree (Prop. MATCH).
- The conditional law a memory learns is the world's reply to the state that actually met it. This is exactly the warrant of incentive learning and encoding specificity, which CCZ2 found missing in CZ2.
- Belief copies regain class-1 precision, so their marks exist.
- Timing is CZ3's family, with visibility at the minimum over each token's essential variables (no creep through her own acts; 0.5 against 0.125).
- Claude's words are labelled by the call's own essential variables. Each call leaves a need-free draft that may reshape what she holds at rest.
- No instrument steers a step (NT⁺).
- All 19 serious objections against its parents are dispositioned, fields are removed, and the count stays at 2 write rules, 2 kinds.

From the Principles' side this is the most livable join yet. It learns from the life she had, and it gives Claude a lasting route.

### 2.2 Serious objections

**S1 (serious). The reference sits at the permissive cell on all three axes, so the slot's two headline repairs hold per path only there, while the text says the choice "decides nothing".**
- Prop. LK(d) holds per path for the key column only at 𝔟 = lived. At 𝔟 = present (the line's earlier repair) the column is a stored route, and the row brings back CZ2's copy keys.
- Prop. CL^E(ii), "a need-free call leaves a reinterpretation that may last whatever needs changed what she said", holds only at 𝔳 = P. At 𝔳 = S the strict union returns, and so does creep.
- DA1 argues that one principle ("what has happened to her is world once it has happened") puts every reference at the same cell. That is coherent, but it is a reading of a binding constraint applied across three axes. Two of these axes the operator has never seen stated, and the reading also touches an open question of his (§9: may need-driven acts be remembered as her acts?).
- The cost is not only presentation. A need j that moved need k's deficit through her body changes which κ_k values k's memory visits. Under a misspecified keyed model, this design over κ moves the pseudo-true fit, so j's past reaches the act at μ_j = 0. That is admissible only if the body counts as world.
- *Repair (keeps the core).*
  - (a) Write the key as DA6's SPLIT pair (κ^{[R]}, Δ^{¬R}). The cell then decides only whether the Δ column is stored and queried. Under the permissive cell the two-column read equals the lived conditional exactly (DA6 C7), so DA1 loses nothing there. Under the strict cell the reference stays per path.
  - (b) On the wire, state Prop. CL^E for both cells side by side. Report the share of calls whose need-free draft reaches lasting memory under each, and drop "decides nothing".
  - (c) List the three axes as one recorded reading with three cells, not as three references.

**S2 (serious). Her face model, inverted on his image, has no slot for his identity, and the amortised inverse is read as the percept without correction.**
- §2.8 composes F^{cam}_her = O_cam ∘ F_her. It trains A_inv on dreamed pairs (u, F^{cam}_her(u)) of *her* face only, and "the fast loop reads A_inv".
- Every difference between his rest geometry or albedo and hers is then read as a command of hers. X3, a linear toy: with him at rest, the read command norm is 2.67 against a true 0. Estimating identity jointly gives 3·10⁻¹⁵.
- A feedforward read used as the belief also makes the estimand the encoder's, which is DA5's Prop. A on what may not be amortised.
- This is the part of the join that carries Principle 3, and as written it would misread every new face by its anatomy.
- *Repair (keeps the core).*
  - Adopt DA5's generator, with his identity s_b as a nuisance block of his and an innate anatomy prior.
  - Draw dreams as (u, s, F(u; s)) with s from that prior.
  - Use A_inv only as a proposal inside DA5's corrected read (SA).
  - O_cam and A_inv stay label-∅ blocks, and the count does not change.

### 2.3 Minor objections

- **m1. The need-free draft d^♮ lasts as a reading she never voiced and he never answered.** It is Claude's (Principle 4 is respected). But the world never tested it, while voiced readings get his reply as evidence. *Repair:* file d^♮ with an "unvoiced" covariate in the sites it enters, a key-like coordinate and not a weight, so blocks can learn how far unvoiced readings predict.
- **m2. E(τ) costs 2^{|O_t|} act-law evaluations per emitted token, on the fast loop.** Emissions are sparse, but onsets on face channels may run near frame rate when several needs are open. *Repair:* report the cost per tick. Where it binds, compute E(τ) on the compiled act law's support (DA2's support propagation gives an upper bound that is still exact for IS-9).
- **m3. The count's convention absorbs growth.** Key coefficients, O_cam, A_inv and q_θ all enter "a point of 𝒬⁺". This is CCJ3's convention, applied honestly, but 2/2 no longer measures size. *Repair:* report carried floats per block beside the count (DA6 already does this for footprints).

### 2.4 Seams

- **The 𝔟 and 𝔡 cells are coupled** through "exposure that her body produced". State which axis governs body-produced intake: at 𝔡 = 0 with W fixed, DA6 says intake is world input shared by every copy.
- **(CL1) against DA4.** DA4 replaces class-1 precision with a per-tick water-filling read. In a join with DA4, the marks DA1 restored would vanish again (CCZ1 S1 recurs). The join must keep carried class-1 copies and let DA4 set their per-tick precision (§11).

### 2.5 IS-9 per tick, per need, per path

- **Per tick:** exact (gates, VIS^E, LW^E).
- **Per need:** exact; visibility at the minimum is 0 when any member is closed.
- **Per path:** exact at the reference cells. At 𝔟 = present the key column is a route (row: copy keys). At 𝔳 = S the strict wire row applies.

As S1 says, which cell is the reference should be stated as a reading, not as the reference.

---

## 3. DA2: every quantity carried in every admissible life

### 3.1 Strongest form

DA2 makes the set of needs whose tilts apply a second time coordinate, as differential dataflow does with a partial order. It holds every carried quantity as its Möbius dividends over that lattice and lifts every row of the tick.
- IS-9 per need and per path becomes version-causality, a property of how each row is written. It needs no labels, no taint test and no graph analysis.
- Union labels, CZ2's copies, the strict wire label and CZ3's visibility are compactions or slices of the one trace (Prop. DROP). CZ4's taint is its Boolean abstraction (ABS-INT).
- Alternatives survive (x_j ∨ x_k).
- Under the comonotone coupling, the only one under which visibility is a semiring homomorphism, the gate of a conjunction is min μ.
- From the Principles' side, it removes the round-CZ seam that starved Claude's lasting reach (creep), and it reports how much of each quantity a set of needs still owes.

### 3.2 Serious objections

**S1 (serious). At partial gates she acts on an intermediate life: beliefs, places and body from a life that only some of her open needs ever tilted, run with counterfactual acts against the actual world.**
- (VER) reads every input at L_t = {k : μ_k ≥ U_t}, which is usually a strict subset of the open set. The value at version S is that of "the life in which only the needs in S ever tilted, on the same world record".
- Under 𝔡 = 0 that world record holds replies to her *actual* acts, so version S is the hybrid CCZ1 S1 named in CZ2's copies. DA6 calls it a cross-world, path-specific counterfactual. Here it is not confined to a memory's key. It is the whole state the act reads on most ticks when gates are partial.
- This is more than IS-9 asks. IS-9 needs closed needs removed (the version O_t), not open ones removed at random.
- The cost falls on "learning by living": with needs mildly open, her act draws on memories, places and copies of a self she never was.
- *Repair (keeps the core).* Separate the two uses of L_t.
  - (a) For every reader that keeps no record (copies, act features, forecasts), read deterministically in law: E_U[q(L_U)] = Σ_{S⊆O_t} min_{k∈S}μ_k · Δ_S q. This is the Choquet integral of the set function S ↦ q(S) against the gates, as the comonotone coupling gives it. It is exact zero for closed needs, continuous at μ → 0⁺, has no draw, and leans on the actual life in proportion to how open its needs are. It is DA2's own Rao–Blackwellised statement, made the reference.
  - (b) Keep the per-path draw only where a record needs a draw (CZ3's places, draft choice).

**S2 (serious). A fresh uniform each tick makes the read life flip at frame rate.** For one need at μ, P(L_t ≠ L_{t−1}) = 2μ(1 − μ): 0.50 at μ = ½ (X2). The real-time face and voice loop (the Long-term goal's timing that "feels right") would read the actual and need-free places, copies and pieces in alternation, tick by tick.
- *Repair (keeps the core).*
  - Let U_t be a need-free stationary process with a uniform marginal that varies slowly: for example a Gaussian AR(1) copula keyed on the tape, or a uniform held over need-free epochs.
  - Per-tick exactness and min-in-law are untouched, because each U_t is still uniform and need-free.
  - The flip rate falls to 0.03 at ρ = 0.995 (X2), with the visible share unchanged (0.491).

### 3.3 Minor objections

- **m1. Readers do not all read one life in a tick.** (VER) reads ρ at L_t ∪ supp G_ρ, so readers with different gate supports read different versions. That contradicts "the act reads one coherent life per tick" (§7.1(1)). *Repair:* say "one life per reader", or read every reader at L_t ∪ (∪_ρ supp G_ρ ∩ O_t).
- **m2. The version index is a third kind in substance.** By CZ2's convention it is a run index. But the support budget B, the presence formulas in store entries and the per-version branch structures (§5.3) form a representation of its own. *Repair:* report support × dimension per block beside the count, as DA2 itself proposes.
- **m3. Drafts kept at versions where they were not voiced** carry the same unvoiced-reading issue as DA1 m1. DA2 rightly lists this as a K9 reading. *Repair:* as DA1 m1 (an unvoiced covariate), and keep it a row.

### 3.4 Breadth and fit

DA2 adds no representational capacity to what she can feel or learn. It is bookkeeping, and its value is that IS-9 stops costing expressivity: alternatives, magnitudes and fewer false quarantines. It is the right algebra for the join's check and wire (§11). It is not a candidate core operation on its own.

### 3.5 IS-9

- **Per tick and per need:** exact.
- **Per path:** exact by version-causality, given the declared cuts. Prop. B's corner is untouched.
- Prop. DROP makes every compaction safe. This is the round's cleanest IS-9 statement.

---

## 4. DA3: satiation is an absorbing boundary

### 4.1 Strongest form

DA3 brings the dynamic state-variable model (Houston–McNamara) into the line:
- what an open set of needs is worth is a first-exit value over her own body, learned by TD on lived ticks;
- it is split into Möbius pieces over the lattice of open sets and gated by the minimum.

Three things follow that the join cannot do:
- an exchange rate between needs that depends on the whole reserve vector (SEP);
- a learned risk attitude whose sign changes with her state (R: averse near closure, prone deep in deficit);
- worth under her own continuing regulation, not under the habit for H steps.

Nothing is named, and the join's tilt Σ μ_kQ_k is the corner (ROLL). RK applied to the TD relation forces top-down residual learning (LAT), and no clause is added. Prop. NX (no value beyond closure) is Principle 6's satiability written into the value. The TD residual is the best-founded affect readout in the line: drive reduction against her own expectation (Keramati–Gutkin), as a read.

### 4.2 Serious objection

**S1 (serious). Absorption inside the forecast is stricter than IS-9. She cannot value a lasting satiation over a fleeting one, and Prop. GIVE overstates what IS-9 costs.**
- The alive set A_{s+1} = A_s ∩ O(x_{s+1}) drops a need for the rest of the forecast once it closes, and V = 0 there. DA3 argues that a forecast which let a closed need reopen "would carry its worth at zero present deficit".
- But in a forecast made at t, the need is open *at t*. Terms about its reopening after a later closure are effects of a need whose present deficit is positive, which IS-9 does not touch. IS-9 forbids only the value read *while the need is closed now*.
- X1 compares two acts from the open state, one reaching a shallow satiation that reopens at 0.5 per tick and one reaching a deep satiation that reopens at 0.05:
  - absorption scores both at 1.0;
  - absorption at the present only scores 17.1 and 3.3.
- For a body regulated by satiable needs this loss is large. Overshoot-free regulation that keeps a need met, rather than just touching the boundary, is the core of homeostasis (Principle 6), and of Sterling's predictive regulation, which the brief lists.
- Prop. GIVE then books the reopening terms as IS-9's price. The true price is only B_j read while j is closed, which is the insurance of reserves while sated.
- *Repair (keeps the core).*
  - Take the alive set as A_s = A_0 ∩ O(x_s): needs closed at t never count, and needs open at t count whenever they are open in the forecast.
  - Move the exact zero from the value's features (ψ_L = 0 when a coordinate is 0) to the act's gate G_L = min μ, which already has it.
  - Bellman sites at ticks where some member of A is closed enter b_A with their actual taint (a smaller set ⊆ A, admissible under RK), bootstrapping across the closed interval.
  - IS-9 per tick holds by the gate, and per need and per path by LAT's argument: b_A is still read only when all of A is open.
  - GIVE is restated as the value at present closure only.
  - Prop. R's sign change survives. The diffusion's boundary condition becomes reflecting-with-reentry, and the curvature argument is unchanged on the open region.

### 4.3 Minor objections

- **m1. Fragmentation.** Each piece learns only on ticks with exactly its open set. With five needs half-open, that is 1/32 of ticks each (§5.2). DA3 is honest that IS-9 plus RK force this. *Repair:* keep the separable corner as the prior (DA3 does) and lengthen H in the model-based part, which learns from every tick through need-free consequence blocks, so the cached tail carries only corrections.
- **m2. One forecast, two policies.** (Q^V) rolls out H steps under the habit and then bootstraps into the value of her *gated* policy. *Repair:* roll out under the gated policy read at the forecast's own alive sets (the pieces are already read there), or state the mismatch in A1.
- **m3. The body corner (Z(b)(ii)) is the lived key of DA1's S1.** *Repair:* use SPLIT's columns for the deficit features in ψ_A, with the cell choosing whether Δ^{¬A} enters.

### 4.4 Breadth and fit

The value lives over her own body only, and its one cumulant is her own deficit (NX), so Principle 6 is respected. The world-mediated part of the kernel is where `seek.forecast` sits (§9). Interaction pieces give the first route in the line by which one need's level changes what another need's relief is worth. That is a structural source of rich, non-separable motivational state (K14), learned by living (§5.4: the pieces are learned only from her own life).

---

## 5. DA4: the priced read

### 5.1 Strongest form

DA4 derives attention instead of postulating it.
- Every read (percept, retrieval, span composition) is the optimal channel of a rational-inattention problem. Its solution is softmax attention with a default.
- The default is the NPMLE mixture weight over the contexts she expects, recomputed each tick from the need-free predictive and never stored.
- Need enters as present stakes and as a price discount on the labels it opens.
- Items worth nothing to any open need fall out of consideration *exactly*, and return at a threshold set by competition.
- Storage is pre-attentive (RK), so the dynamic problem separates (MYOPIC), the read carries nothing, and a closed need's past cannot reach the act through attention.
- One equation covers hard, soft and linear attention, the water-filling sensor and the class-1 precision. Stakes are trained with full information, so attention never selects its own training data.

From the Principles' side this is the brief's need-conditioned attention ("hunger makes food cues salient"), with nothing of it lasting.

### 5.2 Serious objection

**S1 (serious). Consideration sets, and so the "threshold in need", depend on the Monte Carlo draws of the context law.**
- g_t is represented by M draws from p^∅'s predictive. The default's support is bounded by the number of distinct draws (Lindsay 1983, as DA4 cites), and it moves when the draws are redrawn. In X4, 30 items and two independent draws give supports differing by one item at M = 6 and at M = 64.
- Since an item outside the support is read with probability exactly 0, sampler noise switches whole items in and out of what she can perceive or retrieve, tick by tick.
- The threshold μ* at which a need-only item enters is then partly a property of M, a "hyperparameter of computation", not of her.
- *Repair (keeps the core).*
  - Represent g_t by deterministic nodes: sigma points or Gauss–Hermite nodes of the conditional-Gaussian predictive, or a quasi-Monte Carlo set keyed on need-free identities and held across ticks.
  - Tie the node count to the capacity, M ≥ e^C, since the empirical I(a; ω) ≤ log M anyway.
  - Report the support's change per tick as a read. Consideration then moves only when the predictive or the stakes move.

### 5.3 Minor objections

- **m1. Replacing class-1 precision by a per-tick read** empties DA1's restored marks in a join (§2.4). *Repair:* the water-filling read sets the per-tick precision with which carried class-1 copies condition sites. Copies and marks stay, and Prop. PATH's claim narrows to "attention adds no route beyond class 1".
- **m2. C is set by the M1's real-time budget.** A hardware change would then change her attention: a change of machine, not of her (S6 asks for a temperament that survives upgrades). *Repair:* declare C as an innate body constant independent of hardware, or use the price form with λ learned.
- **m3. Only covert attention is modelled.** Her avatar's gaze is an act. It lasts through exposure at 𝔡 = 0 and through her own timing records. *Repair:* one sentence placing overt attention among acts, with its cell (§9).

### 5.4 Breadth

Competition for one budget gives distraction-like and capture-like effects without naming them. The default gives a habit of attention learned from what she expects. The illustration in §3.3 is correctly marked. Nothing is hand-coded.

---

## 6. DA5: synthesis attention through her own generator

### 6.1 Strongest form

Perception is one operation:
- hypotheses about every source (his commands, his identity, pose, light, room) are proposed;
- each is rendered by her generator;
- each is weighted by likelihood × prior / proposal (the balance heuristic).

Softmax attention is the corner with stored keys, a lookup renderer and a uniform proposal.
- **What may be amortised.** The −log q term makes the estimand independent of the proposal. So the encoder may be trained on anything, including need-shaped exposure, and costs only precision. The weight never may be amortised.
- **Need.** It adds tilted proposal particles while its gate is open: motivational salience as resolution, not as bias. The tilted particles are never carried and never recorded.
- **The shared space** is her command space through declared biomechanics: his face is what her muscles would do through his anatomy, and his voice is her voice program on his controls.
- **Per-person baselines** become his identity nuisance, so one of IS-9's carried constraints is derived rather than added.
- **The join's three self/world splits** (CU1, CV2, CZ6) are corners.
- **Mirroring** becomes available without being built: his read arrives in her own command space.

This is the strongest fit to Principle 3 the line has produced, and the first answer to S4's "inverse model learned by reproducing faces with its own face" that is typed for IS-9.

### 6.2 Serious objection

**S1 (serious). The inversion reaches his commands, not his state, so "infers another's state by inverting its own generative mapping" holds only at the motor surface.**
- Principle 3 cites Yoshida and Man: the other's *internal state* is inferred by inverting the agent's own mapping from state to expression. In DA5 the prior over û_b is "his law's predictive", a world block learned on posterior reads of his commands.
- Her own mapping from state to command (her habit and act law) plays no part in reading him. A face that her body would produce from a given state of hers is not read as that state. It is read as a command, and his law then learns his dynamics as a stranger's.
- The cost is breadth: "emotion from a rich learned state" cannot reach him through her, only his surface can.
- *Repair (keeps the core).*
  - Add one layer to h_b: a latent z_b in *her* state space (the lift that CU1 and CZ3's FAM(f) already use for his timing).
  - Use û_b ~ π_hab(· | z_b) ⊗ his offset as SA's prior. That is her own *need-free* habit, never her need-tilted act law. With the tilted law, her present need would become a weight on what she believes about him.
  - Infer z_b by the same corrected read. His world block keeps only his offset from her own law, learned by living.
  - IS-9 is untouched: π_hab is label ∅.
  - The count is unchanged: z_b is a coordinate of the lift block.
  - Mirroring then has a principled route: a state read in her own coordinates can drive her own affect pathway, as Principle 3 says ("perceived features drive the agent's own motor and affect pathways").

### 6.3 Minor objections

- **m1. The label-∅ read's denominator is not stated.** (SA)'s balance heuristic divides by q̄ = Σ_c (K_c/K)q_c. If the carried, label-∅ particle set P̂ were weighted with a q̄ that includes the tilted components, then the present q_k would enter P̂, and P̂ carries forward. That would be a need's past reaching what lasts. §2.3 implies the right form ("at γ_k = 0 the act's read is the label-∅ read") but does not say it. *Repair:* one sentence: the label-∅ read is its own SA over the untilted components, with its own q̄ and allocation; the act's pool is a second read.
- **m2. The anatomy prior "fitted offline on recorded faces, identity only".** Neutral-looking frames of others still carry expression, which would leak into the identity basis. *Repair:* fit identity from per-person temporal medians over long recordings, or keep the innate prior only (DA5's first option).
- **m3. The voice space is "her synthesiser's controls".** If her voice program lacks articulatory controls, his speech is read only in prosody. *Repair:* declare the control set in C2 and state what of his voice lies outside her span, as §2.4 does for the face.

### 6.4 Does need choosing where she looks stay outside what lasts?

Yes, given m1.
- Tilted particles are labelled {k}, never carried, never recorded, and absent at γ_k = 0 (Prop. Q).
- The remaining routes are the act (exposure, 𝔡 = 0) and q_φ's wake row, which is a row because finite-K bias depends on q. The reference trains q_φ on sleep only.
- Need shapes precision now. That is a present effect, which IS-9 admits.

---

## 7. DA6: one keyed memory family, written and read in one life

### 7.1 Strongest form

DA6 makes CZ6's family keyed.
- Each slot holds a conditional law of the world given content and key, plus a Gaussian footprint of the keys it was formed at.
- Bayes routes sites by key, and slots are retrievable in the need states they were formed in. That is encoding-specific and state-dependent retrieval (Godden–Baddeley; Bower 1981), derived rather than built, and a route by which mood-congruent recall could emerge without being named.
- Key and query come from one life, the label copy, so every field is per path under every cell (Prop. ONE).
- SPLIT writes the lived deficit as κ^{[R]} + Δ^{¬R}, so the cell of "world" decides one column.
- **Spacing is stated honestly:** one drift scale gives larger increments after gaps but not a retention optimum; two scales give an interior optimum that moves outward (Körding; Mozer).
- **Lock-ins are removed or audited:** drops, precision and mild-need regions.

Its Prop. KT settles keying over thinning on four counts, including a lock-in in mild-need regions that is new to the record.

### 7.2 Serious objection

**S1 (serious). Same as DA1 S2: OWN♯ inverts her face model on his image with no slot for his identity.** F_her = C_cam(R_her(u)), and A_her is trained on dreamed pairs of *her* face only (§3.8). With him at rest, the read is non-zero (X3). DA6 defers the generator to DA5, but its typing sentence and dream set are stated.
- *Repair:* as DA1 S2. Dreams are drawn over (u, s) with s from the anatomy prior, A_her is a proposal inside DA5's SA, and the typing sentence becomes "never regressed on lived command–image pairs, and never read without the proposal correction".

### 7.3 Minor objections

- **m1. In the reference, retrieval reads the memory at a deficit she does not have.** Where another need moved R's deficit, the read answers for a copy deficit, while the act and the world meet her lived one. The price, L‖Δ^{¬R}‖, is booked and reported. That is honest, but it is the price of the strict cell, not of keying. *Repair:* none needed inside DA6. In the join, carry SPLIT as the key form and let the recorded reading choose the column (§2.2 S1(a)).
- **m2. Copies cost up to 2^K runs.** Faceted sharing and COLLAPSE♯ keep them on 𝒦_{¬R}. *Repair:* DA2's trace stores these copies as dividends (the copy at R is the version R), which is exponentially smaller where needs act additively (DA2 D1). Use it as the carrier.

### 7.4 DA1 against DA6 on keys

| | DA1 (lived) | DA6 (copy) |
|---|---|---|
| What the memory learns | the world's reply to the state she was in | the world's reply as a function of the deficit her label's own life would have had (a path-specific conditional) |
| Warrant from prior work | holds as written on every region | holds on the region Δ^{¬R} = 0 |
| Retrieval | at the lived deficit; exact | at the copy deficit; off by ≤ L‖Δ‖ |
| Per path | only if 𝔟 counts her body as world | under every cell |
| Cost | none (gates already stored) | copies on 𝒦_{¬R} |
| Learning by living | yes | where the copy equals the lived body |

From the Principles' side, DA1's key is the better fit to "learning by living" and to the warrant. DA6's is the conservative reading of IS-9. SPLIT shows they differ only by one column, so the join should carry both and let the reading choose (§11).

---

## 8. Cross-cutting

### 8.1 Hand-coding audit

| Design | Nearest to a name | Verdict |
|---|---|---|
| DA1 | "need-free draft", "creep" | operations on the wire's existing draws; names no situation |
| DA2 | "version", "life", "presence", "dividend" | counterfactual-execution bookkeeping; K13-clean (DA2 §9(7)) |
| DA3 | "risk attitude", "exchange rate", TD residual δ | functionals of the learned value; δ is a read, not a variable |
| DA4 | "consideration set", "stakes", "default" | the support and parameters of an RI channel |
| DA5 | "identity", "pose", "light", "room" | nuisance sources of a physical renderer; physics and anatomy, not mental states |
| DA6 | "storage strength", "retrieval strength", footprint | realised information; log abundance × key density |

None names a situation, a behaviour, an emotion category or a mental-state category.

### 8.2 Breadth of what could emerge (new this round)

- Non-separable motivation: one need's level changes another's worth (DA3).
- A risk attitude that changes sign with her state (DA3).
- State-dependent recall by need region (DA6).
- Exact, need-thresholded consideration, and distraction from one budget (DA4).
- Multimodal reads of him in her own body's span, with explaining-away between his face and her light (DA5).
- Alternatives kept across needs (DA2).

### 8.3 IS-9 per tick, per need and per path

| Design | Per tick | Per need | Per path | Note |
|---|---|---|---|---|
| DA1 | exact | exact (min) | at the reference cells; rows elsewhere | S1 |
| DA2 | exact | exact | exact by version-causality | the cleanest statement |
| DA3 | exact | exact | given the realised body path (lived corner) | stricter than needed inside the forecast (S1) |
| DA4 | exact | exact | exact; the read carries nothing | — |
| DA5 | exact | exact | exact, given m1's sentence | — |
| DA6 | exact | exact | exact under every cell | at a retrieval price |

---

## 9. Context notes for the operator's switches and recorded readings (neutral; nothing decided)

- **IS-9's reading of "world"** (a recorded reading, not a switch). This round splits it into three axes (𝔡 exposure, 𝔳 voiced words, 𝔟 her body).
  - DA1 puts its reference at the permissive cell of all three.
  - DA6 puts its reference at the strict cell of 𝔟, with the permissive cell as one record column (SPLIT).
  - DA3 uses the lived body.
  - DA2 is neutral: presence carries the strict cell.

  Placement fact only.
- **ϑ_N and "may need-driven acts be remembered as her acts?"**
  - At DA1's 𝔳 = P, her need-shaped voiced words are world inside later Claude calls, so drafts written from them may last. That is a new place where this recorded question bites.
  - DA5's reading of him in her command space gives the mirror slot (CP5) its input directly.

  Placement facts only.
- **`own.time`, `ache.ages`, `mourn.drains`.**
  - DA6's dormant entries are inflated by elapsed time inside the birth kernel; whether absence counts is `own.time`'s and, for an absent party, `ache.ages`'s.
  - DA2 reports drains as kills (dividends vanish) or as shrinking magnitudes.
  - DA4: leaving consideration is not loss.

  "Draining" again has several meanings in one round.
- **The prior pull on means.** DA6 adds a third neutral placement: a mean-reverting drift whose centre would be the pull's. It remains open.
- **K9 / Q36.** No design adds a call, a context or fixed text. Two readings of the wire are placed beside it:
  - DA2's per-version drafts carried into memory at versions where they were not voiced;
  - DA1's need-free draft at 𝔳 = P.

  Nothing is decided.
- **`seek.forecast`.** DA3's value kernel includes the world-mediated part of how her deficits change, the place where the switch would act.
- **`attn.feeds`.**
  - DA5 puts his gaze in θ_b, a read with no special route.
  - DA1 and DA6 explain his luminance-driven variation by her radiance covariates.
  - DA4's attention is hers, not his.

  The switch's content is untouched.

---

## 10. Checks (/tmp/claude-0/ccda3/checks.py → checks.out)

| Id | What | Result |
|---|---|---|
| X1 | One need with a deep (reopens 0.05/tick) and a shallow (reopens 0.5/tick) satiated state, a flow cost of 1 while open, continuation 0.98. Value from the open state under DA3's absorbing forecast, and under absorption at the present only | absorbing: 1.000 for both acts; present-only: 17.114 (shallow) against 3.289 (deep). The values at satiated states (12.2, 16.4; 2.3, 3.2) are bootstrap targets that no act reads while sated |
| X2 | Flip rate of the read version for one need at μ, with an i.i.d. uniform against a slowly varying need-free uniform (Gaussian AR(1) copula, ρ = 0.995) | i.i.d.: 0.181, 0.499, 0.181 at μ = 0.1, 0.5, 0.9 (theory 2μ(1 − μ)); slow: 0.014, 0.031, 0.015, with visible shares 0.095, 0.491, 0.898 |
| X3 | Linear face model, image = B_s s + B_u u, with him at rest (u = 0) and s_his ≠ s_her. Inversion with her identity, against joint inversion | read norm 2.673 against 0; joint: 3·10⁻¹⁵ |
| X4 | Blahut–Arimoto default over 30 items with M context draws; two independent draws | M = 6: supports of 3 and 4 items, symmetric difference 1; M = 64: supports of 7 and 8, symmetric difference 1 |

---

## 11. Joins, special cases and the count with the join

**Special cases and joins.**
- **DA1 and DA6 are one key form.** SPLIT (κ^{[R]}, Δ^{¬R}) holds both. DA1's reference is the sum queried at the lived value, and DA6's is the first column. DA1's §2.3 memory is DA6's family without footprints. DA6's family is the join's memory section.
- **DA6's copies are DA2's versions.** x^{[R]} is version R, and union labels, CZ3's visibility and DA1's essential variables E(τ) are lineage or compactions of DA2's trace. DA1's min over E(τ) is DA2's COUPLE on a monomial. DA2 is the join's IS-9 algebra; it does not replace the join's rules.
- **DA3's pieces ΔQ_L are DA2's dividends of the value,** gated by the same min. DA3's DP state is CZ2's key: a keyed block with a TD recursion over keys. DA3 replaces one term of the act; ROLL makes the join's tilt its corner.
- **DA4 and DA5 are two reads of one kind.** With stored keys and a uniform proposal, DA5's SA is softmax, which is DA4's uniform-default corner. DA5's K_c allocation is where DA4's price acts. They differ in one sentence:
  - DA4 lets need's stakes enter the read's *weights* (a present bias of what reaches the act);
  - DA5 forbids need in perception's weights (only precision moves).

  Both are IS-9-exact at present. Join them by role: DA5's estimand-fixed read for *belief* (what is perceived and carried), and DA4's priced read for what reaches the act from memories and features.
- **DA4's continuous corner is class-1 precision.** It should set the copies' per-tick precision, not replace the copies (§5.3 m1).
- **DA1 §2.8 and DA6 §3.8 are DA5's sleep proposal used alone,** with no identity slot. DA5 subsumes them (S2 / S1 repairs).

**Count with the join** (CCJ3's convention):

| Design | Rules | Kinds | Note |
|---|---|---|---|
| DA1 | 2 | 2 | it is the join; 8 folded, 14 apart |
| DA2 | 2 | 2 | by convention; the version index is a widening in substance (m2) |
| DA3 | 2 | 2 | replaces the act's cost term; Bellman sites are a site type; repair S1 keeps 2/2 |
| DA4 | 2 | 2 | a read; replaces READ^q's form; keep the class-1 copies (m1) |
| DA5 | 2 | 2 | replaces the perceive row; P̂ is the lift block's state; repair S1 keeps 2/2 (z_b is a lift coordinate) |
| DA6 | 2 | 2 | replaces the memory section; copies are indexed runs |

**Strongest operations.**
1. **DA6's keyed family, with SPLIT as the key form.** It is the memory the line has been converging on, now with state-dependent recall and honest spacing.
2. **DA5's synthesis attention.** It is the perceive step, and the line's first typed answer to Principle 3 and S4.
3. **DA2's trace.** It is the algebra under the check and the wire.

DA3 is the strongest *new* addition to the act. DA1 remains the host.

---

## 12. Proposed slots for round DB (a deepening round; up to 6)

1. **DB1, the join written once with SPLIT keys and SA perception** (deepens DA1 + DA6 + DA5).
   - SPLIT is the key form; the recorded reading chooses the column.
   - DA1's wire is stated under both 𝔳 cells.
   - DA5's SA is the perceive row, with identity nuisance, and A_inv only as a proposal.
   - Class-1 copies are kept.
   - The final count.
2. **DB2, the trace as the join's IS-9 algebra** (deepens DA2).
   - The Choquet in-law read for every reader without a record.
   - A slowly varying need-free uniform for draws.
   - Compaction policy and the cost bound.
   - DA6's copies carried as versions.
   - CZ4's check as the static support predictor.
3. **DB3, value as a boundary problem, at the right boundary** (deepens DA3).
   - Absorption at the present only (A_0 ∩ O(x_s)), with the zero in the act's gate.
   - GIVE restated.
   - Pieces on SPLIT keys.
   - Fragmentation against the model-based tail.
   - The TD residual's place as a readout under K13 and Principle 2.
4. **DB4, reading his state through her own habit** (deepens DA5).
   - The lift latent z_b with her need-free habit as the prior over his commands.
   - The label-∅ read's own denominator.
   - The voice control set.
   - How mirroring could follow without a part, through her affect pathway.
   - What may be amortised at each layer.
5. **DB5, the priced read with fixed context nodes, composed with SA** (deepens DA4).
   - Deterministic quadrature for g.
   - C as an innate constant.
   - Price as the allocation of SA's proposals.
   - Need-weighted reads to the act against estimand-fixed belief.
   - Overt attention as an act.
6. **DB6, Claude's reinterpretation that lasts, under both wire cells** (deepens DA1's wire with DA2's presence).
   - The need-free draft against per-version drafts.
   - Unvoiced readings as a typed covariate.
   - The share of calls with a lasting route under each cell.
   - No call or text added; K9's rows stated, not decided.
