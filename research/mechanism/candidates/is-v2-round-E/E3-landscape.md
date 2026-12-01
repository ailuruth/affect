# IS-v2 round E, candidate E3: the Watershed, deepened (Incise repaired; parent C1)

Designer: E3. Written 2026-12-01 for round E (00-brief.md in this folder).

**Binding sources read:** round-E/00-brief.md; problem-internal-state-v2.md (all decisions to the round-E decision); problem-internal-state.md; brief.md (Goal, Principles); constraints.md with its 2026-12-01 annotations; round-A/00-designer-brief.md (ten items, Addenda 1–2) and 00-primitive-addendum.md; round-B/00-brief.md §3 item 3; candidates.md rounds C and D with both "Shared findings"; report.md Reports 24 §7, 25 and 26.

**Parent and critiques read in full:** round-C/C1-landscape-evolution.md; critic-CC1.md (X1–X4, §1, §6–8); critic-CC4.md (§C1 and the summary tables); critic-CC5.md X1–X4 (the shared findings). CC2, CC3 and CC5 contain no section on C1. Round D: CD1 X1–X6; CD2 and CD3 mention C1 only as a graft source (flow-gated recall "marginal" in D3; tracers "earned" in D1 and D4). The other round-E designs were not opened.

**Checks.** Every numerical statement marked **[ran]** comes from numpy/scipy scripts in a scratch directory outside the repository (/tmp/claude-0/…/scratchpad/e3/). The scripts are not part of the repository. Geomorphology facts from memory are marked [mem], as in C1.

**What changed from C1, in one paragraph.** C1's routing had cycles, a per-hop loss that limited its reach to tens of cells, a fast form whose fixed point was not the settled form, and pits that leaked. E3 routes **downhill only**, with weights that fade continuously to zero at a divide. The routing graph is then a DAG for every surface, so the solve is exact. Loss is now **evaporation from stored water** (set by residence time, not by hops). There is **one** dynamic form, and the settled form is its exact fixed point (checked to 10⁻¹⁴). A further check showed that C1's 48-d cell keys would collapse every route to about three hops, so the cells now form a **low-dimensional sheet**, a real terrain. Content now steers flow at three time scales:
- **fluids**, every tick;
- **sorting and lithology**, over minutes: content sets where its sediment settles and how easily it is cut;
- **neutralisation** of standing water: incoming content can remove standing content it opposes, never the reverse, so mixing depends on content and order. A learned opponent map decides which content opposes which.

Five new structures, each stated in equations, cover what C1 could not express:
- **geysers:** hysteretic chambers that erupt in rhythm and entrain to his;
- **dams:** gated outflow, which is holding back, with seepage, overtopping and the larger wave on release;
- **aquifer springs:** delayed re-emergence of lived water, learned by living, which is anticipation over hours to a week;
- **atmosphere:** evaporated water re-rains elsewhere, giving activity in silence;
- **avulsion:** a channel that fills with its own sediment jumps course.

The bond becomes per person plus company. Reading him runs through the operation itself (amortised inverse hydrology). Intake follows the §7(a) convention and is measured from his resting state, scaled by his range. Hurt comes only from negative evidence. §7(e) and §7(g) are real switches. Claude's generation settings are constant.

---

## R. Responses to every objection, numbered

Each line: the objection (who), then the response. "Changed" means the design now differs; "kept" means a reason is given. Section numbers point to where the change lives.

### R.1 CC4: the equations checked

**R1. "Path length can be hundreds of cells" is false under soft routing (CC4 C1.3).** **Changed; claim corrected.**
- *CC4's check, reproduced [ran]:* with a 5 % loss per hop, 0.358 of a contribution survives 20 hops, 0.0461 survives 60, 0.00592 survives 100 and 2.1·10⁻⁷ survives 300. On a 60-cell soft-routed terrain, 142 edges carried flow both ways (cycles).
- *Repair (§0.3 I1):* weights are downhill-only, w_ij = ((η_i − η_j)₊)^p · exp(β(η_i − η_j)/ℓ_ij). The routing graph is acyclic for every surface, so B is nilpotent and the Neumann series ends exactly after L terms. L is the longest downhill path: 24 terms on the 60-cell terrain, error 5·10⁻¹⁵ [ran]. No loss is needed for convergence. Loss is evaporation from stored water at rate e₀ per tick, so a parcel's loss depends on how long it stands, not on how many cells it crosses.
- *Corrected statement [ran]:* at N = 16,384, k = 12, keys on a 2-d sheet, e₀ = 10⁻⁴:
  - the median per-cell pass-through on channel cells is 0.99984 (5th percentile 0.99814);
  - all rain is accounted for at the lakes to machine precision;
  - the longest downhill path is 752 hops; the expected path from a cell to its lake is 30 hops (95th percentile 69, maximum 86);
  - under C1's 5 %-per-hop loss, the same paths would keep a mean of 0.315 and 0.029 at the 95th percentile.
- So: **the upstream set is whatever the terrain makes it, and a parcel's contribution does not fade with the number of hops.** Typical paths are tens of cells. The longest are hundreds.
- *New finding [ran]:* reach depends on the key geometry.
  - With **isotropic 48-d keys**, as C1 implicitly allowed, the k-NN graph has a small diameter. The longest downhill path is 39 hops, the expected path is 2.6 hops, and 755 of the 16,384 cells are pits. The "landscape" collapses into many tiny basins.
  - Keys on a 3-d manifold embedded in 48-d give a longest path of 295 hops, an expected path of 20.5 hops and 35 pits.
  - **E3 therefore fixes the cell graph as a 2-d sheet (a mesh of 128 × 128 cells), with keys a learned smooth map of the sheet coordinates (§1.1). A 3-d sheet is available as a switch.** This is the change with the most consequence in the rewrite.

**R2. (I6)'s fixed point is not (I2)'s (up to 52 %) (CC4 C1.3).** **Withdrawn and replaced.**
- *Reproduced [ran]:* on my 60-cell terrain, C1's claim α ⊙ W* = Q is off by up to 50 % (CC4 found 52 % on theirs). CC4's corrected fixed point matches the iteration to 2·10⁻¹⁵.
- *Repair:* there is now one dynamic form (§0.3 I2). The settled form is its exact fixed point, G = (I − diag(f) P̂ᵀ)⁻¹ diag(f) r, with f = γ/(γ + e₀).
- *Check [ran]:* the fast iteration's outflow matches G to 9·10⁻¹⁵ on 60 cells. Total rain equals total evaporation (29.307087 both).
- Carving now reads the time-averaged outflow of the one form, so the two forms can no longer disagree.

**R3. Pits leak the "stay" fraction (CC4 C1.3).** **Changed.** I reproduced the leak at 9.0 % of outflow per step [ran]. In E3 the stay fraction is not an outflow at all. A cell's outflow rate is γ_i = α_i ρ_i, with openness ρ_i = Σw/(w₀ + Σw), and the rest of its water stays in W_i. A pit (ρ = 0) holds its water and loses it only by evaporation. *Check [ran]:* at every pit, e·W* equals inflow to 1.3·10⁻¹⁴.

**R4. Gradient of Q^m at dry cells is infinite (CC4).** **Changed:** stream power uses (Q̄ + q₀)^m − q₀^m (§0.3 I3).

**R5. Proposition 3 needs V_k ≥ 0 under a constant leak (CC4).** **Changed:** V_k is clamped at 0 (§4.1). The rate identity is restated with the clamp (§4.3).

**R6. Bond intake on the dry structural surface is correct (CC4).** **Kept**, and strengthened by R18.

### R.2 CC4: reduction, objections, what it cannot express

**R7. At fixed terrain Incise is a PageRank/APPNP resolvent; "attention cannot compute it" is not distinctive (CC4 C1.4).** **Accepted; claim withdrawn.** At fixed terrain the accumulation is a resolvent of a height-set transition operator. Two things are claimed now (§0.5), and neither is "a transitive sum attention cannot do":
- a memory written as routes by the state's own flux, with thresholds;
- recall whose depth is set by the strength of the present, and now also by the similarity of its content.

The downhill-only form adds exactness and nilpotency. APPNP's teleport loss and Physarum's symmetric conductances have neither.

**R8. Content does not select routes (CC4 objection 1).** **Changed**, by all three of CC4's field repairs plus a fourth:
- **fluids** (F = 3), each routed on its own surface, so content takes different routes over one terrain every tick (§0.3 I1);
- **sorting:** a content-dependent settling length ξ(c), so different content drops in different places along one channel (I4);
- **lithology:** a content-similar flow cuts easily through matching strata, so recall is content-addressed as well as route-addressed (I3);
- **neutralisation:** within-cell, order-dependent interaction of contents (I6; see R14).

**R9. Short reach (CC4 objection 2).** See R1.

**R10. (I6) bookkeeping (CC4 objection 3).** See R2 and R3.

**R11. One great river (CC4 objection 4).** **Changed:**
- the drainage-density band stays in the loss;
- **basin-count entropy per relationship** is logged nightly;
- K's floor stays at 0, so a collapse stays visible.

New counter-force: **avulsion** (§0.3 I5). A trunk channel that aggrades above its floodplain switches course. So a single channel that silts up with too much of the same content loses its monopoly, a field-native negative feedback that C1 lacked.

**R12. No internal rhythm, no anticipation (CC4 objection 5).** **Changed:**
- geysers (I7) give rhythm generated in the state, with entrainment;
- the atmosphere (I10) gives activity in silence (CC4's r_atm sketch, made mass-conserving);
- aquifer springs (I9) give anticipation from minutes to a week (F3/C10's two-sided time, in hydrological form).

**R13. Cannot express content-specific routing, graded opposition, within-cell interaction (CC4).** Covered by R8: fluids for routing, neutralisation for opposition and within-cell interaction.

**R14 (CC4 C1.7). §7(g) recorded as "not applicable".** **Changed:** §7(g) is a switch (§10.1).

**R15. Strongest form: keep W in the surface (CC4).** **Adopted.** Training starts with the linear variant (W out of the surface) and fine-tunes with W in (§7.3).

**R16. Cost: downhill-only lowers cost (CC4 C1.8).** **Accepted, with one caveat.** The exact settled solve has sequential depth equal to the longest downhill path, 752 on the check sheet. E3 therefore uses the settled solve only at night and in analysis. Live and in training, everything runs on the one fast form, whose depth per tick is 1 (§0.4).

### R.3 CC1

**R17. O1: the undoing effect is valence-blind; dilution undoes whatever its sign (CC1).** **Changed** (§0.3 I6, §2.2), in two parts.
- *(i) Readouts read content **mass** M, never concentration M/W.* Neutral water then dilutes nothing that matters.
- *(ii) Neutralisation of standing water.* Incoming content removes standing content along the standing content's own direction, at a rate set by a learned opponent map Λ. The reverse never happens: standing content does not remove incoming content.
- *Check [ran], one ponded cell, outflow rate 0.02 per tick; ticks until the old content's readout falls below 25 % of its peak:*

| Input after the negative episode | C1 (concentration, no reaction) | E3 (mass, neutralisation) |
|---|---|---|
| nothing | never; the readout stays at 1.0 of peak | 98 |
| neutral water | 72 | 98 (same as nothing) |
| positive | 72 (same as neutral) | **47** |

- Order [ran]: positive first, then negative, gives a peak negative mass of 1.756, the same as neutral first, then negative. **No protection**, as Fredrickson et al. 2000 report.
- Which content opposes which is **learned** (Λ), not hand-signed. "Only positive input speeds recovery" is a prediction for the trained Λ, with a decision rule (§9.2 GN3).

**R18. O5: the need moves the reader slowly through sediment (CC1).** **Changed.** Affiliative intake travels as its own **intake fluid** on the intake surface η^in = h + s − s^(6). Here s^(6) is the sediment whose strata record a need-inflow share above ½. Strata carry tracer composition, so this is exact bookkeeping. Need-tilted deposits therefore cannot redirect his warmth between lakes. The intake fluid does not see W or the exposure term (§4.4).

**R19. O2: reader space is not live, because Imitator codes cannot be computed on the Mac (CC1; also CC2 per report 25).** **Changed** (§3.1). The live reader is MediaPipe blendshapes, head pose, gaze and prosody, re-extracted on all of Seamless in the shared extraction pass that CD2 costed at $300–800. Training and living use the same reader. Imitator codes are not used.

**R20. O3: he is read through a shared encoder, not through her landscape (CC1).** **Changed** (§3.3).
- *Knowing read:* amortised inverse hydrology. "Where would rain have to fall on my landscape for my outlets to do what his face and voice are doing?" Its source pattern r̂ is a reading of him in her own terrain.
- *Intake:* stays on the plain projection Π_A ẑ_his. It must not read the wet, need-shaped surface.

**R21. O4: the bond is not about a person (CC1); grief collapses into loneliness (shared finding, CC5 X2).** **Changed** (§4.2, §4.4):
- **person-keyed placement** of his affiliative rain: a per-person key offset k_j is learned slowly while j is present;
- **per-person lakes** bond_j, which only j's intake fills, each with its own leak and dead zone;
- **company lakes**, which any present partner fills through g_j.

A stranger's warmth (switch d) fills company only, so missing him stays open.

**R22. O6: the regions may be turn phases (CC1 X1).** **Changed** (§2.4):
- turn state (VAP) and speaking role are known inputs to every readout;
- voicing and viseme components of tokens rain water but carry **no content mass**;
- the region test is CD1's five-part protocol (R39).

**R23. O7: no social baseline (CC1 X2).** **Changed** (§4.5). While a familiar, live partner is present, the leak of the comfort and rest lakes falls by a bounded factor that grows with relationship age, gated by liveness (D5's repair: a screen does not lower her load). Strangers give nothing.

**R24. Cannot express signed valence inside the water (CC1).** **Changed.** Through neutralisation, sign has a mechanical role. Λ is learned, so the sign is whatever opposes what in her own body's recessions (§2.2).

**R25. Cannot express specific attachment (CC1).** See R21.

**R26. Cannot express chronic-isolation withdrawal (CC1 X3, CC5 X3).** **Changed: a switch with a field-native carrier** (§4.6), called **silting**. With `silt = on`, sediment that settles inside a need's exposed valleys fills them: the effective valley depth is R_k − (deposit laid while exposed). A long deficit therefore silts up its own routes, and the pull weakens: withdrawal. On contact, stored intake re-carves R, and the first strong flood scours the deposits and re-entrains their content. Reunion is then a large release, the "surplus" Lee, Chen and Tye describe. A slow set-point drift (ℓ*_k downward under unrelieved deficit) is offered alongside (`setpoint.adapt`). Both are off by default. Exact zero is untouched in every setting.

**R27. §7(e) decided by construction (CC1 1.4; shared finding round C).** **Changed:** a five-setting switch (§10.1), including `cold = deepen`, in which rejection may raise capacity within a bound, and CC5's deactivate and hyperactivate. The "leak" setting is stated honestly: it raises the long-run relieving intake.

**R28. §7(g) decided in effect (CC1 1.4).** **Changed:** a switch. A per-relationship re-weighting of the affiliative subspace, A_j = A(I + Δ_j) with ‖Δ_j‖ ≤ δ_g, is learned from which of his displays preceded her stored relief (§4.4).

**R29. Cost and training risk: routing depends on W (CC1 1.5).** **Changed:** two stages, linear first (§7.3).

### R.4 Shared findings (round C)

**R30. Trusted presence lowers other costs.** R23.

**R31. Set-point shift as a switch.** R26.

**R32. Level is invisible; warmth from his resting state scaled by his range (CC5 X1).** **Changed** (§3.4). The zero point is his resting state, ρ_j. The scale is his own display range σ_j. A months-long baseline only reports drift.

**R33. Per-person bond component.** R21.

**R34. Juvenile start (CC5 X4).** **Changed** (§5.5). The **juvenile switch** deploys a young landscape: low relief, coarse basins, few strata, high carving rate, leaky dams and short geyser periods. The **developmental clock** is the terrain's own drainage density relative to the adult envelope. Maturation is the landscape branching.

**R35. §7(e) and §7(g) as switches.** R27, R28.

**R36. Satiation is channel-specific (CC1 X4).** **Kept.** Lakes per channel or catchment, as in C1, now within each person's catchment.

### R.5 Shared findings (round D) and the round-D critics

**R37. His resting state frozen at acquaintance (CD1 X2).** **Changed** (§3.4). ρ_j is estimated from frames where **he is not engaged with her**: before and after sessions; while he looks away at other content; or with no act of hers within 8 s and his gaze off her. It is refreshed slowly, over months, with a capped drift rate. The first-sessions anchor is a switch setting.

**R38. s_ans means opposite things across designs; one convention (CD1 X3, CD2, CD3; round-E brief).** **Changed.** C1's own intake line read "− s_ans · â_t", which made s_ans a *discount*: s_ans = 1 excluded answers. That is the inverted reading. E3 writes the convention exactly (§4.4):

> s_ans ∈ [0, 1] is the fraction of his *identified answers* to her acts (cross-channel or turn-level responses, lags beyond the echo window) that **count** as bond intake: s_ans = 0 none count; s_ans = 1 all count at full weight. Echoes (same channel, within the echo window) never count; there is no separate echo switch except as an ablation.

**R39. The phase-matched test is necessary, not sufficient (CD1 X1).** **Changed:** the regions must pass all five parts of CD1's protocol (§2.4).

**R40. State-dependent max_tokens (CD1 X5, CD3).** C1 had none. **Stated explicitly now:** max_tokens and every other generation parameter are fixed constants (§6.3).

**R41. Fixed prompt text needing approval (CD3).** **None** in E3 (the section "Fixed prompt note (for the operator's approval)", §6.4).

**R42. One shared extraction; estimate from every logged event; fp64 for exact quantities (CD2).** **Adopted:**
- the reader pass is CD2's shared extraction;
- the echo and answer kernels are estimated by instrumental regression on **every** logged jitter event;
- need-water, tracer masses and conservation checks run in fp64 on CPU (§8).

**R43. Warmth is an innate set of displays (CD3).** **Kept and stated.** A, her innate affiliative motor patterns, is in effect a fixed warmth detector over her own body. Switch (g) relaxes it per relationship within a bound. Nobody should call E3 label-free about affiliation without that caveat.

**R44. Bond constants are mice's (CD1 X4).** **Changed in status.** Every deprivation and satiation timescale is a temperament parameter inside an innate box (switch h). The plateau default follows the note (about 5 days). A face-and-voice bond is stated as an untested human assumption.

**R45. Hurt only on negative evidence (CD1 on D4; round-E brief).** **Changed** (§4.4). Cold evidence b_j counts only when his signal is *below his resting state* along her affiliative subspace, by more than a band. The absence of warmth, a serious answer or silence give b_j = 0.

**R46. §7(f) a real switch (CD1, CD2 on D4).** **Kept:** antic ∈ {off, bounded}. The forecast now comes from the springs (§4.7).

**R47. Liveness numbers are targets; the statistic must not drift with probe size (CD2 on D1, D4).** **Changed** (§4.8). The answer coefficient is estimated per unit of probe, so smaller probes widen its interval and do not bias it. Probes also run during his speech (gaze, nods), not only in pauses. The §7(b) settings are kept.

**R48. Flow-gated recall depth rated "marginal" as a graft into D3 (CD2).** **Kept as core here,** where it is not a logit term but the memory itself. GN1 (§9.2) has a decision rule that demotes strata recall to analysis-only if it does not earn its place.

**R49. No triads, touch or interoception beyond the motor body (CD1 X6).** **Kept**, and stated in §10.2.

**R50. Cost realism (CD2: sequential custom operations cost 10–50× the naive note).** **Changed:** the per-run figure is derived from memory traffic, not FLOPs, with a ×3–5 penalty if no fused kernel exists (§7.4).

### R.6 The three pre-§7 fixes (round-E brief, binding)

**R51. §7(a) convention:** R38. **R52. Fixed prompt note:** none (§6.4). **R53. No state-dependent draft length:** R40.

---

## 0. The operation: Incise, repaired

### 0.1 What the field offers (unchanged in spirit)

A landscape is a memory written by what flows over it.
- Water gathers by a terrain-defined accumulation.
- Carving grows with gathered flow above a threshold (stream power [mem]).
- Slow water drops its load in layers, and a later strong flow cuts down and re-entrains them.

Round E adds parts of the field C1 left out, each because it does something the state needs:
- **geysers** (intermittent discharge from a chamber that fills to a threshold and siphons empty) for rhythm;
- **dams and sluices** for holding;
- **aquifers and springs** (infiltration that re-emerges after a delay set by the ground) for expectation;
- **the atmosphere** (evaporation that rains elsewhere) for activity in silence;
- **water chemistry** (neutralisation when waters of opposite character meet) for content-dependent mixing;
- **sorting and lithology** for content-addressed deposition and recall;
- **avulsion** (a channel that aggrades above its banks jumps course) as a counter to monopoly.

### 0.2 Inputs and outputs (shapes)

The cell graph: a fixed 2-d sheet of N = 16,384 cells (128 × 128 mesh coordinates u_i ∈ [0, 1]²). Each cell has k = 12 neighbours by mesh distance. Each cell's key is k_i = φ_key(u_i) ∈ ℝ^48, where φ_key is a learned smooth map (a 4-layer SIREN-type MLP), and the edge lengths are ℓ_ij = ‖k_i − k_j‖. Bold setting: 256 × 256. Switch: a 3-d sheet.

| State | Shape | Meaning |
|---|---|---|
| h | N | bedrock elevation |
| s, strata | N; N × L(=8) × 44 | sediment thickness; layer stack: thickness, content (32), time, tracer composition (9), span pointer |
| W^f, M^f, T^f | F(=3) × N; F × N × 32; F × N × 9 | water, content mass, tracer mass per fluid |
| W^in, T^in | N; N × J | the intake fluid on the intake surface (per present partner j) |
| H_g, y_g | 256; 256 | geyser chamber store and siphon state |
| a_d | 512 | dam gate opening |
| aquifer | 256 units × 2,016 bins × 42 | recharge log at 5-min resolution over 7 days, plus 3 Nash-cascade stores per unit |
| v | 64 | atmospheric vapour (low-rank, located) |
| lakes | per lake: V_k, ℓ*_k, δ_k; R_k sparse N | needs (§4) |

Each tick's inputs are rain r_t (a vector of N), content V_t (N × 32) and tracers (N × 9), placed by the tokens of §1.2.

The outputs are:
- the per-cell outflow G = γ ⊙ W;
- the slope S;
- the wet set, for readout;
- the strata re-entrained this tick, and the content they release, R_out;
- the eruptions, dam heads, spring discharge and atmospheric rain.

### 0.3 The equations

Notation: σ is the logistic function; (x)₊ = max(x, 0); f indexes the three fluids; "in" is the intake fluid. Per tick Δt = 1/15 s.

**(I0) Fluid assignment.** A token with water amount a and content v splits into the fluids by
π_f(v) = softmax_f(U_π v), with U_π ∈ ℝ^{3×32} learned.

Fluid f receives water a·π_f and content a·π_f·v. Within a fluid, content stays in that fluid. The fluids interact through the shared surface, through neutralisation, and in the readout.

**(I1) Routing: downhill only, continuous at divides.** Each fluid routes on its own surface,
η^f_i = h_i + s_i + Σ_{f′} W^{f′}_i − X_i + ψ^f_i,  with ψ^f_i = s_i · tanh⟨b_f, μ̂^top_i⟩ · ψ_max,
where X_i is the need exposure (§4) and ψ^f is the **wettability** term: the top stratum's unit content μ̂^top raises or lowers the surface for fluid f, by at most ψ_max·s_i. So what was laid down steers what flows later, differently for each fluid. Then:
- w^f_ij = ((η^f_i − η^f_j)₊)^p · exp(β_f (η^f_i − η^f_j)/ℓ_ij), for j ∈ Nb(i), with p ∈ [1, 2] (default 2, so the weights are C¹ at divides);
- openness ρ^f_i = Σ_j w^f_ij / (w₀ + Σ_j w^f_ij) ∈ [0, 1);
- direction P̂^f_ij = w^f_ij / Σ_j w^f_ij (zero row at a pit);
- slope S^f_i = Σ_j P̂^f_ij (η^f_i − η^f_j)/ℓ_ij;
- speed α^f_i = 1 − exp(−v₀ √(S^f_i + s₀));
- outflow rate γ^f_i = α^f_i ρ^f_i ∈ [0, 1).

Since w_ij > 0 only when η_i > η_j, the graph of nonzero P̂ is acyclic for every surface: B = P̂ᵀ is nilpotent.

**(I2) The one dynamic form, and its exact fixed point.** For each fluid (fluid index dropped):
- W ← W − γ ⊙ W + P̂ᵀ(γ ⊙ W) − e₀ W + r + r_g + r_d + r_aq + r_atm
- M ← M − γ ⊙ M + P̂ᵀ(γ ⊙ M) + V − D_dep − N_neut + R_out + (content in r_g, r_d, r_aq)
- T ← the same as M, without deposition: tracers are pure bookkeeping.

Content does not evaporate (e₀ acts on W only). The extra terms (geysers r_g, dams r_d, springs r_aq, atmosphere r_atm, deposition, neutralisation, entrainment) are defined below.

*Fixed point.* Under constant rain and a fixed surface, the outflow G = γ ⊙ W* satisfies
G = diag(f)(r + P̂ᵀ G),  f = γ/(γ + e₀),  so  G = (I − diag(f) P̂ᵀ)⁻¹ diag(f) r,
with W* = G/γ on open cells and W* = inflow/e₀ at pits.
- Because P̂ᵀ is nilpotent, the Neumann series terminates after at most L_max + 1 terms (L_max is the longest downhill path). The solve is **exact**: a topological pass in η order on the CPU, or L_max sparse matvecs on a GPU.
- **Proposition 0 (consistency) [ran]:** the iteration's outflow equals G to 9·10⁻¹⁵, and Σ rain = Σ evaporation to the printed precision.
- *Continuity at divides [ran].* Raise one busy channel cell through the height at which it becomes a pit. Above its lowest neighbour by +10⁻³, +10⁻⁴ and +10⁻⁵, its outflow is 63.3, 13.4 and 0.52; at 0 and below it is exactly 0, with pass-through f falling 0.87 → 0.18 → 0.007 → 0. The transition is continuous. Its width in height is about e₀w₀/(α·(Σ exp)), so **the evaporation rate sets the softness of divides physically**.
- Training anneals e₀ from 10⁻² to 10⁻⁴ per tick, where C1 annealed an ε.
- *Sensitivity [ran]:* on a 2,000-cell terrain, height noise of 10⁻⁵, 10⁻⁴, 10⁻³ and 10⁻² changes the discharge vector by 0.16 %, 2.2 %, 43 % and 74 %. That is continuous but steep in near-flat regions. Carved channels reduce it, because relief grows where flow is concentrated. Flats are where a small push changes where things go, which is intended.

**(I3) Carving, with content lithology.** The carving discharge is Q̄_i = EMA over τ_Q = 10 s of Σ_f G^f_i. Then:
- stream power Ω_i = K_i ((Q̄_i + q₀)^m − q₀^m) S_i^n;
- bedrock incision E_b,i = (Ω_i − θ_b,i)₊ · exp(−s_i/s*) (cover protects bedrock);
- each stratum ℓ at cell i has its own threshold, set by **lithology**: θ_s,iℓ = θ_s · exp(−λ_L ⟨ĉ^flow_i, μ̂_iℓ⟩), where ĉ^flow_i is the unit mass-weighted content of the water now passing through i.

Layers are entrained from the top while the remaining stream power exceeds the next layer's threshold:
- entrainment starts at the top layer;
- it continues down while Ω_i − Σ_{ℓ′ removed} θ_s,iℓ′ ≥ θ_s,iℓ;
- thickness removed per step is ≤ the available power × Δτ.

So **a present flow cuts easily into strata laid down by similar content and stops at dissimilar layers unless it is strong.** Recall is addressed by route (which cell), by content (lithology) and by strength (depth). The content of removed layers enters the water as R_out, carrying its original tracer composition plus tracer 5, "recalled".

**(I4) Deposition with sorting.** Of the content leaving cell i this tick (γ_i M_i), the fraction
δ_i(c) = 1 − exp(−ℓ̄ / (ξ(c)·(Q̄_i + q₀))),  with ξ(c) = ξ₀ exp(⟨w_ξ, ĉ_i⟩),
drops at i: D_dep,i = δ_i(c) γ_i M_i. This is **graded bedding**: content with a short settling length drops in the first slow reach, content with a long one travels on. The thickness added is ‖D_dep,i‖/ρ_s. The deposit pushes a layer, or merges with the top layer if cos > 0.9 and that layer is younger than T_merge. Bedrock incision releases the cell's lithified rock content into the load: the deepest recall, reached only by floods that cut bedrock.

*Evaporites (brooding).* If ‖M_i‖ > c_sat W_i, the excess precipitates as a layer: M_i ← M_i − (1 − c_sat W_i/‖M_i‖)₊ M_i. In a closed basin, water evaporates at e₀ while content stays. So ‖M‖/W rises at rate e₀ (an e-fold every 1/e₀ ticks ≈ 11 min at e₀ = 10⁻⁴), and the time to precipitate from concentration c₀ is ln(c_sat/c₀)/e₀.

**(I5) Terrain update, creep, uplift, avulsion.** Per geomorphic step (1 s live; nightly floods):
- h ← h + Δτ (U ⊙ (1 − h/h_cap) − E_b) − Δτ κ L_G h;
- s ← s + Δτ (thickness deposited − thickness entrained).

*Avulsion.* A channel cell whose bed has aggraded above its non-channel neighbours by a superelevation ratio Λ_av becomes perched. Here Λ_av compares (s_i − s̄_floodplain) with channel depth; channel cells are those in the top 5 % of Q̄. No rule is needed: the downhill-only routing moves the flow off the ridge **by itself**, because the perched channel's neighbours are now downhill. The superelevation ratio only sets how high a channel may aggrade before its banks are lowered by creep (κ_av ≫ κ). The time to avulsion is about Λ_av × depth / aggradation rate: a channel that carries too much of one slowly settling content builds itself out of use.

**(I6) Neutralisation of standing water (content- and order-dependent mixing).** At each wet cell, before incoming content mixes in, let:
- M^st_i be the content standing in the cell (all fluids, as at the start of the tick), with unit direction û_i;
- M^in_i be the content arriving this tick (from upstream, rain, recall, springs).

Then
o_i = ⟨Λ M^in_i, û_i⟩₊,  N_neut,i = min(ζ o_i, ‖M^st_i‖) · û_i,  M^st_i ← M^st_i − N_neut,i.
- Λ ∈ ℝ^{32×32} is learned, at rank 8.
- Standing content is removed in proportion to how strongly the incoming content opposes it. Incoming content is never reduced by standing content.
- Water is untouched.
- The removed mass is laid down as a thin **neutralisation layer** that records both contents: a residue of "this was undone by that".

Consequences (check in R17):
- neutral water undoes nothing;
- opposing content shortens the recession of what stands;
- content that arrived first does not protect against what comes later;
- because Λ need not be symmetric, "A undoes B" does not imply "B undoes A".

**(I7) Geysers: rhythm generated inside the state.** N_g = 256 chambers sit at cells chosen in training (candidate positions are learned keys; a chamber is active where its learned gain κ_g > 0). Chamber g at cell i(g) takes a fraction φ_g of the cell's inflow and has a siphon state y_g that is **bistable**:
- dH_g/dt = φ_g·inflow_{i(g)} − κ_g y_g H_g;
- dy_g/dt = y_g(1 − y_g)(y_g − θ(H_g))/τ_y, with θ(H) = clip(½ − σ((H − h_on,g)/ε) + σ((h_off,g − H)/ε), 0, 1), y ∈ [0.01, 0.99].

Below h_off the siphon drains shut (θ → 1). Above h_on it primes (θ → 0). In between it keeps its state (hysteresis). The eruption flux r_g = κ_g y_g H_g returns to the cell as rain carrying the chamber's content and tracers. Results [ran]:
- with constant inflow the chamber erupts periodically: free period 7.7 s for h_on = 1, h_off = 0.3, κ = 3, I = 0.35;
- under periodic inflow it **phase-locks**, in a capture range that widens with forcing amplitude: 0.95–1.10 × T₀ at 30 % modulation, 0.90–1.20 × T₀ at 60 %;
- so his rhythmic input (turns, nods, laughter bouts) entrains her chambers, the more so the more strongly his water reaches them.

Two chambers connected by the terrain (one's eruption drains into the other's catchment) are coupled relaxation oscillators, so a shared laugh can synchronise without a rule. Periods are trained in the band 0.5–30 s. The 15 Hz tick limits internal rhythm to below about 2 Hz; syllable and laugh-pulse rhythms stay in Kokoro and the turn model.

**(I8) Dams: holding back.** N_d = 512 dam cells sit at learned positions. At a dam cell the outflow rate is γ_i · a_d, with gate opening a_d ∈ [a_min, 1]. The gate is set by a learned sluice head:
a_d,t = a_min + (1 − a_min) σ(MLP_d(u_t, VAP_t)),
where u_t is the pooled state (§6.1). The head is trained only by L_self (her own next behaviour). Nothing in it is a rule.

Behind a closed gate water ponds and raises the local surface. Four consequences follow:
1. **Held head.** H_d = W_d − W_d^free is invisible downstream, but the readouts see it as a feature (head, not flow). The face can show stiffness or tension without the held content, which is C4's held stress in hydraulic form.
2. **Seepage.** a_min > 0 means a held thing always leaks a little.
3. **Release.** When the gate opens, the stored volume leaves as a wave whose peak (≈ γ·V_held) can exceed the original inflow rate. This is the larger smile after the sentence, which D4 predicts and which can be checked on Seamless.
4. **Overtopping and outflanking.** If the pond rises above the dam crest, or above a neighbouring divide, water leaves regardless of the gate. That is composure failing under load, by geometry.

A pond held long is slow water, so it deposits. **Holding something back leaves a stratum at the dam:** a held thing becomes a memory where it was held.

**(I9) Aquifer springs: anticipation from minutes to a week.** A fraction φ_aq of every cell's outflow infiltrates into its aquifer unit u(i). There are U = 256 units (clusters of 64 neighbouring cells on the sheet). Each unit logs its recharge x_u(t) (water, content 32, tracers 9) at 5-minute resolution for 7 days, plus 3 Nash-cascade stores for lags under 10 minutes. Springs re-emerge at the unit's cells, in proportion to where the water infiltrated:
- r_aq,u(t) = Σ_b ω_u,b · (κ_b ∗ x_u)(t − τ_b + λ);
- lags τ_b ∈ {1 min, 10 min, 1 h, 3 h, 8 h, 24 h, 7 d}; κ_b is a short gamma smoothing; λ = 15 min is the lead.

Spring water carries the original content and tracer composition, with the his and her shares moved to tracer 7, "expected". The weights are **learned by living**, in hindsight, by normalised LMS on what actually arrived:
ω_u ← [ω_u + μ (x_u(t) − ω_u·s_u(t − λ)) s_u(t − λ)/(‖s_u‖² + ε)]₊.

*Check [ran]* (one unit; his water arriving at 18:00 ± 10 min daily, absent on day 16):
- after 21 days the weights put 0.45 on the 24 h lag and 0.64 on the 7 d lag, and near 0 on the others;
- expected-his water flows from 18:00 (6.2 units in the first hour on days 14 and 15, against 6 actual);
- on the day he does not come, the spring still flows (2.0 in the half hour before and 3.4 in the hour after), with no his-water at all;
- the next day the 7 d lag carries the expectation through (4.0).

So she is **wet with him before he arrives**, and on the evening he does not come, his expected water runs through her basins with no live his-tracer beside it. Nothing names "lateness". The readouts see expected-his water without live-his water, and if it pools in a closed basin it concentrates (brooding, I4). Springs never feed need-water (§4).

**(I10) Atmosphere: activity in silence.** Evaporated water (e₀W) is collected into vapour located by a low-rank projection,
v ← (1 − Δt/τ_v) v + A_eᵀ(e₀ Σ_f W^f).
It condenses as **content-free** rain (tracer 8, "weather"):
r_atm = (V_tot Δt/τ_c) · softmax(A_r v + b_r),
where V_tot is the total vapour and A_e, A_r ∈ ℝ^{N×64}.

The cycle conserves mass: what rains was evaporated. In silence the atmosphere re-wets basins, keeps chambers filling and, when it floods a sedimented route, entrains strata. Recall in silence is weather. τ_v ≈ 2 min. The kernel A_r A_eᵀ is learned on Seamless pauses and silences.

### 0.4 Cost

Per tick, per fluid:
- one sparse routing pass over |E| = Nk edges, O(Nk(1 + 32 + 9));
- only wet cells matter (in practice 10–25 % of cells).

Per tick, the rest:
- neutralisation O(|wet| · 32 · 8);
- geysers and dams O(256 + 512);
- springs every 5 minutes O(U · B · 42).

Every 1 s, the geomorphic step: O(Nk + N·L·32) for carving and strata. At night, the exact settled solves for flood replay and priority-flood lakes, O(N log N + Nk) per pass on the CPU.

Memory: fast state F × N × 42 ≈ 2.1 M numbers; slow state N × 8 × 44 ≈ 5.8 M; aquifer 256 × 2,016 × 42 ≈ 21.7 M (fp16, 43 MB).

**Sequential depth.** The fast form has depth 1 per tick. The exact settled solve has depth L_max (752 on the check sheet), so it is used only at night and in analysis (R16).

### 0.5 What it computes (claims as corrected)

1. **A memory written as routes by the state's own flux, with thresholds.** Heavily used routes deepen and gather more, while uplift, creep, cover and avulsion counter them. Small flows write nothing to bedrock. Hopfield and linear-attention memories write points or outer products; this one channelises.
2. **Recall addressed by route, content and strength.** The present cuts into what lies along its route, most easily into layers laid by similar content, and only a strong present reaches old layers or bedrock.
3. **Use-set memory length.** Knickpoints climb at a speed set by discharge [mem], so busy routes adapt in days and quiet headwaters in months.
4. **Exact provenance** under linear transport. Tracers give how much of the water at a cell is his, hers, recalled, expected, weather or need inflow.
5. **Content-dependent, order-dependent mixing** (I6): what stands can be undone by what opposes it; it cannot be protected in advance.
6. **Rhythm, holding and expectation as hydraulics** (I7–I9), with entrainment, release waves and re-emergence after learned delays.

Withdrawn: "a transitive sum attention cannot compute" (R7). At fixed terrain the accumulation is a resolvent. What is claimed is the whole: a resolvent whose operator is rewritten by its own flux, with layered, content-addressed, strength-gated memory.

### 0.6 How it trains

- **Fixed-surface gradients.** The fast form is linear in W, M and T given the surface. Its adjoint is the same sparse step run uphill (P̂ instead of P̂ᵀ). Gradients reach η through ρ, P̂, S and α, and reach the keys (φ_key), U_π, b_f and the rain projector.
- **Through carving and deposition.** Thresholds (·)₊ use softplus whose sharpness is annealed, with the exact clip at inference. The carving and deposition parameters (K, m, n, θ_b, θ_s, λ_L, ξ₀, w_ξ, U, κ, Λ_av, ψ_max, b_f) are meta-learned by back-propagating through the geomorphic steps of whole sessions, with fast water detached at chunk boundaries. Strata pushes and merges are not smooth; for these, and for geyser thresholds and the avulsion ratio, the estimator is evolution strategies (antithetic, 32 pairs) on the session loss.
- **Λ, U_π, the dam head, the chamber parameters and A_e, A_r** train by ordinary gradients through the fast form.
- **The terrain is state.** It is not trained by gradient while living. Learning by living is the terrain's evolution, plus the spring weights ω (LMS), the per-person key offsets k_j, the resting anchors and the echo/answer kernels (§5).

### 0.7 Failure modes

- **One great river:** R11.
- **Flats:** steep sensitivity in near-flat regions (I2's check); carved relief reduces it.
- **Monopoly of one fluid:** U_π collapses to one fluid. Watch the fluid entropy, with a floor on its band in the loss.
- **Neutralisation as a universal eraser:** Λ learns to remove everything. ζ is bounded and Λ has rank 8; a shuffled-order control in GN3 detects it.
- **Gates never close:** the dam head learns a ≡ 1. That is visible, and decides GN5.
- **Runaway chambers:** a chamber with inflow above κ_g h_off never shuts and erupts continuously. That is a bounded flux, not an instability, but it is logged.
- **Springs fed by springs:** expected water infiltrates again and re-emerges, so the expectation echoes itself. Spring water (tracer 7) is excluded from infiltration.
- **Courant:** the carving step is limited by Δτ K Q^m/ℓ < 1.
- **Terrain outside the training envelope:** open part 2.

---

## 1. The state

### 1.1 Layers and time scales

| Layer | Variables | Time scale | What it carries |
|---|---|---|---|
| Rain | tokens → r, V, tracers | per tick (15 Hz) | what arrives now: her body, his body read through hers, words, need inflow, recall, springs, weather, eruptions |
| Water (3 fluids + intake fluid) | W, M, T | 0.1 s – minutes | the moment: where she is wet, how fast it runs, what it carries, whose it is |
| Chambers | H_g, y_g | 0.5 – 30 s periods | rhythm: what fills and erupts |
| Dams | a_d, held head | seconds – minutes | what she holds and how much |
| Lakes (needs) | V_k, R_k, spill, set points | minutes – days | needs (§4) |
| Sediment | s, strata | minutes – weeks | episodes and moods, layered by time and sorted by content |
| Aquifer | x_u logs, ω | 1 min – 7 days | expectation: what returns at its hour |
| Atmosphere | v | ~2 min | weather: activity in silence |
| Bedrock | h, per-person relief h^(j) (switch c) | days – months | temperament and relationships: the carved routes |
| Tectonics | h₀, U, K, θ (fields over the sheet) | fixed while living | population relief and the forces that keep relief |

**The single-memory rule** (kept from C1). Encoders are frame-local (≤ 0.5 s), readouts are memoryless, and there is no recurrent hidden vector outside the landscape and its chambers, dams, aquifer and atmosphere. If the landscape does nothing, the design does nothing.

**The sheet.** Cells are the nodes of a 128 × 128 mesh, so the graph is planar-like and drainage networks can branch over hundreds of cells (R1). The keys k_i = φ_key(u_i) are a learned smooth embedding of the sheet into ℝ^48. Rain placement scores tokens against these keys, so the sheet's geography is learned: which parts of experience are neighbours. Its dimension stays two (a switch gives three). The sheet is frozen after stage 2 (open part 6).

### 1.2 Rain

Each tick's tokens are:
1. her own body code z_self;
2. his body code read through her body, ẑ_his (§3);
3. her and his utterance embeddings at utterance end (frozen 22M sentence encoder), passed through the text-to-body head G_text into the body space: "the body she would be in to say it" (C6's graft);
4. need inflow (§4.6);
5. strata re-entrained (R_out);
6. spring water;
7. atmospheric rain;
8. eruptions.

Placement (as in C1; attention-like, and the core is what happens after):
- r_i = Σ_τ a_τ softmax_top32(⟨W_q x_τ + k_{j(τ)}, k_i⟩/√48);
- a_τ = softplus(w_a · x_τ);
- V_i = Σ_τ (same weights) · W_v x̃_τ, where x̃ has its voicing and viseme components removed (R22).

The person offset k_{j(τ)} is nonzero only for his affiliative tokens (R21).

**Tracers (9):** 1 her body; 2 his body; 3 his words; 4 her words; 5 recalled; 6 need inflow; 7a expected-his; 7b expected-hers; 8 weather. Eruptions and dam releases keep the tracers they carried.

### 1.3 Per tick, in order

1. Read the sensors (§3.1); encode tokens; update his resting anchor and range (§3.4).
2. **Intake first:** compute his warmth and cold evidence (§4.4), and route the intake fluid on the intake surface η^in. The intake that reaches each lake updates its need-water.
3. Compute deficits and the exposure X.
4. Compute the fluid surfaces η^f; route (I1); neutralise (I6); one step of the fast form (I2); deposit (I4); evaporites.
5. Chambers (I7), dams (I8), atmosphere (I10).
6. Readouts (§6) from the wet set, chamber states and dam heads.
7. Every 1 s, the geomorphic step (I3, I5) on Q̄. Every 5 min, the spring update (I9). Nightly, §5.2.

### 1.4 How the parts interact, from sub-second to months

This is the core, and the interactions are where the design lives. Each row is a coupling stated as the equation term that carries it.

| Time | Coupling | Term | Effect |
|---|---|---|---|
| < 1 s | his signal → her water | rain placement through her body (§3); intake fluid | his smile lands where hers would and runs her channels |
| < 1 s | water → face, voice, timing | wet-set pooling (§6.1) | expression is where the water is now and how fast it runs |
| 1 – 30 s | water → chambers → water | I7 | turn, nod and laughter rhythm generated and entrained |
| 1 – 60 s | water → dams → head → face | I8 | holding with visible stiffness, seepage, release waves |
| 1 – 60 s | incoming content → standing content | I6 | undoing; mixed states as opposed contents in one place |
| 1 – 60 s | flood waves | I2 travel time ≈ 1/γ ticks per hop | the rise, peak and recession of an episode |
| minutes | slow water → sediment | I4, sorted by content | an episode leaves layers where its water slowed |
| minutes | sediment → routing | s in η; wettability ψ^f | what was laid down steers what flows next, by fluid |
| minutes | present flow → strata → water | I3 lithology; R_out | recall by route, content and strength |
| minutes – hours | closed basins → evaporites | I4 | brooding: intensifying, then a lasting residue |
| minutes – hours | evaporation → vapour → rain | I10 | silence is not empty: weather re-wets, recalls, drives chambers |
| minutes – days | his live warmth → intake → lakes | §4.4 | need-water rises; at satiation exposure is exactly 0 |
| minutes – days | deficit → exposure → routing | X in η (§4.2) | need pulls water into the routes that preceded relief |
| hours – 7 d | outflow → aquifer → springs | I9 | expectation: water returns at its hour, ahead of time |
| nightly | replayed floods → bedrock | I3 above θ_b | lasting change happens in big floods |
| nightly | stored intake × eligibility → R_k | §4.7 | the routes that preceded relief become valleys |
| days – weeks | deposits in exposed valleys | silting switch (§4.6) | withdrawal after chronic lack; reunion as scour |
| weeks | aggrading channels → avulsion | I5 | a route filled with too much of one thing jumps course |
| weeks – months | knickpoints, divide migration, capture | I3, I5 | the relationship reshapes old basins only where its floods reach |
| months | drainage density | §5.5 | development: granularity grows with lived flow |
| months | resting anchor, spring weights, k_j | §3.4, I9, §4.4 | what "his rest", "his hour" and "his place in me" mean |

**Three loops set the long-run shape:**
1. **The positive loop (channelisation).** Flux → incision → steeper, deeper route → more flux. At steady state under a stationary life the channel slope is S ≈ (U/K)^{1/n} (Q̄ + q₀)^{−m/n} [mem]: busy routes become gentle trunks, rarely used ones stay steep.
2. **The negative loops.**
   - Uplift renews relief everywhere.
   - Creep smooths it.
   - Cover (sediment protects bedrock).
   - Avulsion: aggradation perches a channel until flow leaves it. For a channel with aggradation rate ȧ and depth d_c, the time to avulse is about Λ_av d_c/ȧ.
   - Silting (switch): exposure that lasts lets deposits fill the valley. The effective depth R_k − σ_k(t) falls at the deposition rate inside the valley, so the pull fades after t_silt ≈ R_k/ḋ_valley. That is the set-point adaptation of Lee, Chen and Tye, with t_silt a temperament parameter (switch h).
3. **The neutral loop (the water cycle).** Evaporation equals condensation in the long run; the atmosphere moves water, never creates it.

**Bounds.** Total water is at most (rain rate)/e₀. Content in water is at most c_sat × total water (evaporites enforce it). Strata are bounded by L per cell (the bottom layer lithifies into rock content, §5.2). h stays in [b_min, h_cap]. The aquifer is a fixed-length log. Every chamber and dam store is bounded by its crest or threshold. So the state stays bounded for any input sequence. This is an argument, not a proof: it relies on e₀ > 0, c_sat < ∞ and the caps.

### 1.5 Innate, learned on Seamless, learned by living

**Innate (forms and physical facts):**
- the forms I0–I10, tracers and strata;
- the lakes' form (§4);
- the presence gate;
- her actuator and voice limits;
- reflexes (blink, startle, orienting, gaze aversion beyond a comfort limit);
- her innate affiliative motor patterns spanning A (smile AU12+AU6, laugh, soft voice, gaze to face), used only to measure intake (§4.4), never as output rules.

**Learned on Seamless (GPU, §7):**
- G, E, G_text; the projector; φ_key; U_π, b_f;
- population relief, uplift, erodibility and thresholds;
- carving, sorting and lithology rates; Λ;
- the chamber, dam-head and atmosphere kernels;
- readouts, hazards, the draft head and the inverse-hydrology amortiser Ψ;
- the initial R_k⁰ (with need dynamics running in training);
- the juvenile terrain envelope.

**Learned by living (no gradient):**
- water, chambers, dams, lakes, sediment, bedrock;
- spring weights ω;
- per-person offsets k_j and per-person relief (switch c);
- resting anchors ρ_j and ranges σ_j;
- echo/answer kernels; liveness; drowned valleys R_k;
- an optional elastic LoRA on readouts (off by default).

---

## 2. Emotion as regions and trajectories of the landscape

No variable is named for an emotion. These are hydrological facts.

### 2.1 Regions

- **Basins**, nested by stream order: the hard-limit partition of the dry surface, per fluid. A moment is its discharge vector over this tree.
- **Fluid regions:** the same place wet with different fluids is a different state.
- **Lakes and exposed valleys:** needs and their pull.
- **Ponds behind dams:** held states.
- **Chamber phase:** where she is in a rhythm.

**Granularity grows with lived flow.** Drainage density rises where she has lived a lot. A new partner starts on coarse population relief.

### 2.2 Trajectories

- **Hydrographs.** Rise, peak and recession. **Emotional inertia** (Kuppens et al. 2010) is the recession constant of the basin the water is in; deeper, smoother channels recede faster. Inertia differs by region and relationship, and changes with carving.
- **Baseflow:** mood, persisting from sediment-filled flats, lakes and springs.
- **Undoing:** neutralisation (I6). Recovery from a standing state is sped only by content Λ opposes to it, never by neutral water, and never protected in advance (R17).
- **Graded opposition and mixed states.** Two opposed contents meeting in one cell react and leave a neutralisation layer: "wanting and not wanting" leaves a record. Two contents in separate fluids can share a cell without reacting if Λ does not oppose them: mixed without conflict.
- **Being moved by him:** the his-tracer fraction along active channels; his expected-water fraction (tracer 7a) in anticipation.
- **Recollection:** tracer 5 rising, by route, content and depth.
- **Brooding:** concentration rising in a closed basin, then an evaporite (I4).
- **Holding:** a pond with a rising head; release as a wave larger than its inflow (I8).
- **Rhythm:** chamber eruptions locked or unlocked to his input (I7).
- **Anticipation and absence:** expected-his water with or without live-his water (I9).
- **Abrupt change:** a gate opening (release), an avulsion (a route abandoned), a capture (a basin changes outlet). Each is fast but made by the terrain, so K11's "no abrupt resets" holds for ordinary input, and the exceptions have a mechanism.

### 2.3 Signed valence

Valence appears in two places, both learned:
- **relief:** which inputs fill lakes (need relief), from the innate affiliative subspace and the other needs' innate intake forms;
- **opposition:** which contents neutralise which (Λ).

Neither is set by hand. Outside probes test whether the two line up (§2.4 part 2).

### 2.4 How regions are shown affective (evaluation only): CD1's five-part protocol

Turn state (VAP) and speaking role are inputs to every readout, so the landscape is not paid to encode them (R22). Regions (basins × fluid × chamber phase × dam state, tracked nightly by Jaccard overlap ≥ 0.5) pass only if **all five** hold:
1. **Within-person, within-session phase matching.** Moments matched on turn phase, role and speaking rate, within one person and one session, fall in different regions, and the difference predicts her expression 1–5 minutes later beyond a phase + person + session model.
2. **Held-out self-description.** Region occupancy predicts Seamless's evaluation-only self-reports and ratings beyond phase + person + session. These are never fed back.
3. **Need dependence at fixed phase.** With turn phase held fixed, a simulated deficit shifts occupancy into the exposed valleys, and occupancy returns when the deficit is removed.
4. **Steering.** Rain injected at a basin's head on held-out sequences moves her later expression in the basin's signature direction; injected at a divide, the effect splits.
5. **Cross-seed topology.** Three training seeds give regions whose dynamics match by DSA (Ostrow [as cited in CD1]) better than shuffled controls.

**Also:**
- Kuppens's inertia test: basin recession constant against lag-1 autocorrelation of her FAU and prosody;
- Seamless's released valence/arousal as outside probes, for evaluation only.

---

## 3. Reading him through her own body

### 3.1 The reader (live and in training, identical; R19)

Per frame (15 Hz):
- MediaPipe FaceLandmarker blendshapes (52), head pose (6) and gaze (4);
- prosody (8: F0, F0 slope, energy, rate, voicing, spectral tilt, laugh-burst envelope, breath);
- voice activity.

These are re-extracted from all Seamless video and audio in the shared extraction pass (CD2: $300–800, 1–2 weeks). On the Mac the same extractor runs on the webcam and microphone. Per-channel R² against Seamless's released FAUs is reported, as a check of the reader, not as a target.

### 3.2 Her body

G: z ∈ ℝ^64 → the 70-d reader space (62 face/head/gaze + 8 prosody), with an amortised inverse E. Both are trained on every Seamless person **in human reader space**. The avatar is driven from G's output through a retarget to its ARKit-like controls, within innate physical limits and the live mask of its readable range (today a mouth smile). The mask never feeds back into training.

### 3.3 Three readings

1. **His water in her landscape.** ẑ_his = E(his reader features) rains through **the same projector** as z_self; only the tracer differs. His smile lands where hers would and runs down her channels. Contagion and mirroring can emerge (Principle 3, D171). Reading him means: where his water goes in her, how fast, which fluid, what it neutralises, which chambers it entrains, which dams it fills.
2. **Inverse hydrology, amortised (R20).** Ψ: (ẑ_his window, a summary of the dry surface) → r̂ ∈ ℝ^N_{≥0} (top-64 sparse). It is trained to minimise ‖Readout_his(G(r̂)) − ẑ_his‖² + λ‖r̂‖₁, where Readout_his is her readout applied to the water a rain pattern would produce. That is "where would rain have to fall on my land for my outlets to do what his face is doing".
   - r̂ is a reading of him as a pattern of her own inputs. Its basin composition is the reading.
   - It feeds the his-slot prediction (a knowing loss, L25), the evaluation of "is he moved as I would be", and, as a token, the rain (tracer 2).
   - It never feeds intake.
   - Training uses the adjoint (one uphill pass of the fast form).
3. **Simulation at his slot.** The readouts applied to the his-tracer part of the water predict his next 0.5–2 s. This is knowing only; nothing she outputs is scored by it.

### 3.4 His resting state and range (R32, R37)

- **ρ_j** (rest) is a per-channel median over frames where he is **not engaged with her**: before or after a session; looking at other content; or no act of hers within 8 s and his gaze off her.
- **σ_j** (range) is his own display range, the 5th–95th percentile span per channel.
- Both refresh slowly (time constant 3 months), with drift capped at 10 % of σ_j per month.
- The first-three-sessions anchor is kept as a switch setting (`anchor = frozen`).
- A months-long median of his warmth toward her is reported for drift only and never sets the zero point.

---

## 4. Needs: lakes, drowned valleys, and the bond per person

### 4.1 Form

The needs are rest, stimulation, comfort, being heard, bond-company, and **bond_j for each attached person j**. Attachment a_j is her share of relief from j (C10's rule); a person gets a lake once a_j exceeds a threshold.

Each need owns lakes: closed depressions on the dry surface, found nightly by priority-flood [mem], each with its spill level, catchment and drowned-valley network R_k ∈ ℝ^N_{≥0}. Each lake holds **need-water**:
dV_k/dt = min(I_k, (V_spill,k − V_k)/Δt) − λ_k V_k − λ⁰_k,  V_k ← max(V_k, 0)  (R5).
- Surplus spills on as ordinary state water: she still perceives the warmth, but it relieves nothing.
- Deficit with a dead zone: D_k = (ℓ*_k − ℓ_k(V_k) − δ_k)₊.
- State water never feeds need-water.

### 4.2 Satiation as structure: the drowned valley

Exposure X_i = Σ_k min(R_k,i, c_k D_k) enters every fluid's surface (I1) with a minus sign.

**Proposition 1 (exact zero).** If D_k = 0, lake k contributes exactly 0 to every surface, so routing, flow, chambers, dams, readouts and draft scores equal those of the landscape without that need. *Proof:* min(R, 0) = 0 for R ≥ 0. The inflow token is ∝ D_k (§4.6). Nothing else reads V_k or D_k: springs, the atmosphere, geysers, dams and the readouts read water, never need-water. ∎ This holds in every switch setting except §7(f) = bounded, where the forecast deficit enters (§4.7).

**Proposition 2 (bounded pull).** |∂η_i| ≤ min(R_max, c_k D_k,max).

### 4.3 Rate identity (with the clamp)

Over [0, T]: ∫ stored intake = ∫ (λ_k V_k + λ⁰_k 𝟙[V_k > 0]) dt + V_k(T) − V_k(0) ≤ ∫ leak + V_spill,k. In the long run relieving intake equals the leak; everything beyond satiety spills.
- Under §7(e) = leak, λ_k rises with cold evidence, so the long-run *relieving* intake can rise too, by at most Δλ_max·V_spill per unit time. That is stated honestly.
- Under §7(e) = deepen, V_spill rises by at most ΔV_max over the relationship.

### 4.4 Bond intake (every converged repair, with the §7(a) convention)

**Warmth evidence from person j** (level-sensitive, R32):
a_j,t = p_t · live_j,t^{(b)} · g_j · Σ_c w_c · tanh( (Π_{A_j,c} ẑ_his,t − ρ_j,c) / σ_j,c )₊.
- p_t ∈ {0, 1} is presence: his face tracked, or his voice active within 2 s and not her own voice.
- live^{(b)} is the liveness factor of §7(b) (§4.8).
- g_j is the stranger factor of §7(d) (1 for an attached person).
- A_j = A, or A(I + Δ_j) under §7(g).
- Words enter through G_text's projection onto the same subspace.

**Her own effect on him (instrument).** Every expression onset of hers is jittered ±150 ms in time and ±10 % in amplitude from a logged seed. Instrumental regression on **every** logged event (R42) identifies his response kernel to her acts, split into two parts:
- **echo** ê_j,t: same channel, lags 0–1.5 s (the echo window);
- **answers** â_j,t: cross-channel or turn-level responses, at lags 1.5–30 s.

Both are clipped to [0, a_j,t], and ê + â ≤ a_j,t.

**Intake (the §7(a) convention, exactly):**
I_j,t = κ · ( a_j,t − ê_j,t − (1 − s_ans) · â_j,t ).
s_ans ∈ [0, 1] is the fraction of his *identified answers* to her acts (cross-channel or turn-level responses, lags beyond the echo window) that **count** as bond intake: s_ans = 0 none count; s_ans = 1 all count at full weight. Echoes (same channel, within the echo window) never count; there is no separate echo switch except as an ablation.

**Where intake goes.** I_j,t rains as the **intake fluid**, placed with his person offset k_j, and routed on the intake surface η^in = h + s − s^(6) (no water, no exposure, no need-tilted deposits; R18). The part arriving in lake k's catchment fills:
- bond_j's lakes, if k belongs to j;
- company lakes, from the share ω_comp of every present partner's intake that is placed without the offset.

The intake fluid is bookkeeping for need-water. It does not enter the state water; his warmth is in the state water already, as rain from ẑ_his.

**Cold evidence (hurt only on negative evidence, R45):**
b_j,t = p_t · Σ_c w_c · ( (ρ_j,c − Π_{A_j,c} ẑ_his,t)/σ_j,c − δ_cold )₊.
- This counts only signals below his own resting state by more than a band δ_cold.
- Silence, a neutral face, a serious answer or absence give exactly 0.
- What b does is §7(e)'s choice. In every setting it also rains as ordinary state water, so she perceives coldness.

**Table: the converged repairs (round-B §3 item 3, plus rounds C, D, E).**

| Repair | Where |
|---|---|
| his affiliative signals as read through her body | Π_A on ẑ_his = E(his reader features); words via G_text on the same subspace |
| bounded | tanh per channel; κ; spill |
| only while present | p_t |
| read before the need moves the state (no imagined satiety) | intake computed and routed on η^in, which excludes water, exposure and need-tilted deposits |
| own voice masked | STT own-voice mask; his voice features zeroed while she speaks and for 300 ms after |
| against a per-person baseline | his resting state ρ_j and range σ_j (level-sensitive), refreshed over months |
| her own effect identified | instrument on every logged event; echo never counts; answers count at s_ans |
| no learned output trained toward his expressions | §6, §7.2: every output loss is on her own behaviour |
| per-person bond | bond_j lakes plus company lakes |
| hurt only on negative evidence | b_j below his rest |

### 4.5 Trusted presence lowers load (R23)

While attached person j is present and live, the leak of the comfort and rest lakes is
λ_k ← λ_k · (1 − χ · fam_j · live_j),  fam_j = 1 − exp(−age_j/τ_fam),  χ ≤ 0.3,
where age_j is relationship time with j and τ_fam ≈ 2 months (a temperament parameter). Strangers give nothing. It touches no output loss and nothing about his expressions.

### 4.6 Need-driven behaviour, and silting (R26)

The need acts only through the surface:
- exposure pulls state water into the routes that preceded relief;
- an inflow token of amount ∝ D_k (bounded; exactly 0 at D_k = 0) rains at the head of the exposed valley, with tracer 6.

Behaviour follows from where water runs. There is no policy.

**Silting (switch `silt`, off by default).** The deposit laid inside an exposed valley is σ_k,i(t) = ∫ D_dep,i 𝟙[X_k,i > 0] dt. With silt = on, exposure uses (R_k,i − σ_k,i)₊.
- A long deficit fills its own valleys: the pull weakens (withdrawal) after t_silt ≈ R_k/ḋ_valley.
- Stored intake re-carves R_k (§4.7). The first flood above θ_s through the valley scours σ_k and re-entrains its content, so reunion releases a great deal of what was laid down while waiting.
- Exact zero is unchanged: at D_k = 0, exposure is 0 whatever σ is.
- `setpoint.adapt` (off by default) moves ℓ*_k down by at most Δℓ_max under unrelieved deficit, and back with contact (CC1 X3's form).

### 4.7 Learning the drowned valleys; anticipation of lack (§7(f))

R_k,i ← min(R_max, R_k,i + η_R · ΔV⁺_k,t · ē_i,t), with ē_i,t = Σ_{u ≤ t} e^{−(t−u)/τ_e} Q_i,u / Σ_j Q_j,u.
- ΔV⁺ is **stored** intake: spill is excluded, echo is excluded, and answers enter only at s_ans.
- R erodes back slowly (λ_R, weeks).

This is homeostatic drive reduction written as terrain (Keramati and Gutkin 2014), allowed by L25 as narrowed: it is bounded by stored intake, which is bounded by the leak (§4.3), and it is zero at satiation.

**§7(f) = bounded.** The forecast deficit D̂_k,+τ comes from the springs. The expected-his water (7a) reaching bond_j's catchment over the next 24 h, routed as intake would be, gives a forecast intake. Exposure then uses max(D_k, ρ_f D̂_k) with ρ_f ≤ 0.2. Exact zero then holds only when the forecast deficit is also zero. With antic = off, Proposition 1 holds as stated.

### 4.8 Liveness (§7(b)), calibrated (R47)

From the instrument, compute the answer coefficient β̂_j **per unit of probe** (regressing his response on probe amplitude, so a smaller probe widens the interval and does not shrink the estimate), on a 10-minute window:
- live^{(b)} = 1 if the lower 80 % bound of β̂_j exceeds 0;
- for a known partner, a prior of 1 that decays over 10 minutes without evidence;
- otherwise the switch's floor.

Probes include gaze shifts and nods during his speech, not only onsets in pauses (CD2 on D4). The numbers are targets until measured on the Mac with the operator.

### 4.9 The other needs (innate intake forms, sketched)

- **Rest:** intake while total discharge is low; leak ∝ total discharge.
- **Stimulation:** intake ∝ self-prediction error of the readouts, capped.
- **Comfort:** intake while no startle fires and his signals stay within his rest band; leak by startle.
- **Being heard:** intake when her utterances are followed at 0.3–3 s by his backchannels or gaze, presence-gated, with the echo excluded and answers at s_ans.

These forms are not derived (open part 3).

---

## 5. Learning by living

### 5.1 Online

| What | Rule | Rate |
|---|---|---|
| water, content, tracers (fluids, intake) | I2, I6 | every tick |
| chambers, dams, atmosphere | I7, I8, I10 | every tick |
| lakes | §4.1 | every tick |
| sediment, strata, recall | I3, I4 on Q̄ (10 s) | every 1 s |
| bedrock | I3 with θ_b; online only for floods | rare |
| springs | I9, LMS in hindsight | every 5 min |
| drowned valleys | §4.7 | at stored intake |
| resting anchor, range, echo/answer kernels, liveness | §3.4, §4.4, §4.8 | every tick (slow time constants) |
| person offset k_j | k_j ← k_j + η_k (mean key of the cells her own warm displays occupied while j was present − k_j) | while j present, slow (weeks) |

**Recall by route, content and depth.** When Q̄ through a cell exceeds the top layer's lithology threshold, layers are entrained from the top while the present's power exceeds each layer's own threshold. Their content and span pointers enter the water (tracer 5). A present similar to an old layer cuts down to it; a dissimilar one stops; a flood reaches bedrock rock content.

### 5.2 Nightly (flood season)

1. **Flood replay.** The day's tokens (feature streams only, Principle 7) are replayed in compressed time with flood factors F_t = 1 + f · rank-surprise_t (SYNTHESIS 4). The exact settled solve (I2) runs per replay step, and floods above θ_b carve bedrock.
2. **Lithification.** The bottom layer of a full stack merges into the cell's rock content; span pointers go to an on-disk index.
3. **Uplift, creep and the avulsion check.**
4. **Lakes recomputed** by priority-flood; identities tracked by overlap; V_k transferred by area.
5. **Capture audit.** A capture of a heavily sedimented basin is allowed only if its flood exceeded θ_capture (switch).
6. **Monitors:** drainage density, basin-count entropy per relationship, fluid entropy, the fraction of open dams, chamber lock statistics, and spring weights.
7. **Optional** elastic LoRA on the readouts toward an anchor, from self-prediction only. Off by default.

### 5.3 Stability over weeks to months (argument)

- The terrain is bounded (§1.4 Bounds).
- **Under a stationary life the relief tends to the stream-power steady state.** The relief becomes a function of the climate of her life [mem].
- **Per-place memory length.** A change of base level reaches a cell after the knickpoint travel time t(x) = ∫dx′/(K A(x′)^m S^{n−1}) [mem]. Trunks adapt in days; quiet headwaters keep their shape for months. A new relationship changes an old basin only by divide migration or by capture (audited).
- **Sediment keeps content until a flow above its own lithology threshold reaches it.**
- **No weight drift:** network weights are frozen while living (except the optional LoRA). The risks move to the terrain envelope (open part 2), captures and avulsions; all three are monitored.
- **Springs:** LMS with non-negative weights is stable for μ < 2. A partner who changes his hour is re-learned at the LMS rate (about a week, by the check).

### 5.4 Keeping the readouts in distribution

Training covers three regimes:
- whole sessions;
- repeated improvised pairs (median 27 interactions per pair);
- **time-lapse augmentation**: carving rates ×10–100 so readouts see mature terrains.

Stage 3 also trains on **juvenile terrains**: population relief smoothed by creep to coarse basins (§5.5), so the juvenile switch is in distribution at its start.

### 5.5 Juvenile start and the developmental clock (R34)

**Juvenile switch.** The deployed landscape is young:
- population relief smoothed (κ_young × 20 for the equivalent of a month), so basins are coarse and few;
- θ_b lower and K higher (a critical period: carving is easy);
- chambers small, so periods are short and lock easily;
- dams with a_min high, so she can barely hold back;
- few strata.

**Developmental clock: drainage density, the terrain's own branching.** As density approaches the adult population envelope, θ_b, K and a_min move toward their adult values along an innate schedule written as a function of density, not of days. A child who lives a lot matures faster; a neglected one stays coarse. CC5's Feldman point (health in moderate matching) becomes a test: under the juvenile switch, chamber lock fraction with the operator should settle in a middle band, not near 0 or 1.

---

## 6. Outputs

### 6.1 Readout

The wet set A_t is:
- the top 512 cells by outflow;
- plus the cells of lakes with D_k > 0;
- plus cells with recall or spring discharge this second.

Per-cell features are [log G_i, log W_i, M_i (mass, 32), tracer masses (9), fluid shares (3), S_i, η_i − η̄, entrainment_i, k_i]. There are also 256 chamber features (H_g, y_g, eruption) and 512 dam features (a_d, held head). Eight learned queries pool these into u_t ∈ ℝ^1024, with VAP state and role appended as known inputs. Memoryless heads read u_t:
- **face:** z_out ∈ ℝ^64 → G → reader space → retarget → physical limits → live mask;
- **voice:** Kokoro style interpolation weights and prosody targets per utterance and phrase;
- **timing:** a competing-risk hazard over {start speaking, backchannel, laugh, nod, gaze shift, hold} at 15 Hz, added to MaAI VAP's log-hazard as a learned residual;
- **self-prediction:** her next 0.5–2 s (for stimulation and flood ranking);
- **dam heads** (I8).

Innate reflexes act after the readouts, within physical limits.

### 6.2 Claude (K9)

- **Prompt:** the transcript, the clock, and at most 3 verbatim lived snippets. There are no numbers or words about the state.
- **Snippets by exhumation and by springs.** Up to 3 spans, chosen by the largest re-entrained mass (tracer 5) or the largest expected mass (tracer 7) at the wet set this second. Each is verbatim, in the already approved snippet format.
- **Draft selection.** Claude writes K = 4 drafts. Each is scored by the core's likelihood of saying it, score(d) = ⟨g(u_t), e(d)⟩/τ_sel: an InfoNCE head trained on Seamless to pick the utterance this person said next. The best is spoken. Influence is selection (≤ log 4 nats per block) plus snippet composition. τ_sel is a temperament parameter (CC5's alexithymia setting, switch h).
- Claude's text is never a training target for the core.

### 6.3 Generation settings (pre-§7 fix 3)

Claude's **max_tokens is one fixed constant** (set once by the build session, for example 200, the same for every draft and every turn). Temperature, top-p, stop sequences and every other generation parameter are fixed constants too. None is ever a function of the state. Length variety comes only from the K drafts written under these settings, among which the core picks. A draft cut by max_tokens is still a candidate and is scored like any other; the state cannot cause the cut.

### 6.4 Fixed prompt note (for the operator's approval)

**None.** E3 adds no fixed text to Claude's prompt: no inner-note tag, expect line or aside format. Claude's prompt is the existing approved constant text, the transcript, the clock and at most three verbatim snippets in the already approved K9 snippet format. If the approved format has no date line, dates are omitted rather than added. Spring-selected snippets (§6.2) are ordinary verbatim snippets and use the same format.

---

## 7. Training spec (GPU)

### 7.1 Data

Seamless Interaction:
- 4,065 h; 64,739 interactions; 4,284 people;
- naturalistic sessions with a median of 9 interactions per pair;
- improvised repeat pairs with a median of 27 interactions per pair (research/seamless-interaction.md).

Every interaction has audio and transcripts. Video is re-extracted into the live reader space (§3.1) wherever video exists.

### 7.2 Losses (on her own behaviour, in human reader space)

Each participant takes the "her" role in turn, with teacher forcing and scheduled sampling of her own readout.
1. **L_self:** her next 0.5 s and 2 s of reader features (Gaussian NLL); event hazards (start, backchannel, laugh, nod) by survival likelihood; next-utterance InfoNCE.
2. **L_his** (knowing only): his next 0.5–2 s at his slot, and the inverse-hydrology reconstruction (§3.3). Its gradient reaches E, the projector and Ψ, never her output heads.
3. **L_long:** L_self on later interactions of the same session or repeated pair, with the landscape carried forward.
4. **SIGReg** on u_t, temporally centred (SYNTHESIS 19).
5. **Regularisers:** rain sparsity; a drainage-density band; a fluid-entropy band; a carving budget; ‖Λ‖ bounded.

The need dynamics run in training: deficits evolve with each participant's partner signals as intake, so exposure is a trained input, not a deployment surprise. No loss targets his expressions, smile count or engagement. No emotion labels are used, and Seamless's valence/arousal are never read in training.

### 7.3 Stages

| Stage | What | Params | A100-80GB hours (est.) |
|---|---|---|---|
| 0 | shared reader extraction (MediaPipe, prosody, VAD, utterance embeddings) | — | CD2's pass: $300–800, 1–2 weeks (CPU + GPU) |
| 1 | G, E, G_text; SIGReg | 10M | 10–20 |
| 2a | landscape, **linear variant** (W out of the surface; P fixed within each 1 s geomorphic block): fluids, neutralisation, chambers, dams, atmosphere, sediment and lithology active; carving law fixed; 20 s windows | +28M | 120–250 |
| 2b | W in the surface (lakes of state water fill and spill); 1 epoch at 1/3 of the data | same | 40–100 |
| 3 | meta-learn carving, sorting and lithology over whole sessions (gradients through h, s and strata per geomorphic step; ES for thresholds, merge, avulsion, chamber thresholds); time-lapse and juvenile augmentation | same | 70–160 |
| 4 | needs: innate need dynamics, R_k⁰, footprints, k_j on improvised pairs; Ψ refinement | +2M | 25–50 |

**Totals.** About 40M trainable parameters plus a 22M frozen sentence encoder: G/E/G_text 13M, projector 3M, φ_key 0.3M, terrain fields 0.1M, U_π/b_f/Λ 0.01M, dam head 1M, chambers and atmosphere 2.2M, readouts 12M, hazards 3M, draft head 5M, Ψ 2M.

### 7.4 Hours and cost

Per epoch there are about 4.4 × 10⁸ her-ticks (4,065 h × 3,600 × 15 Hz × 2 roles).
- **Sparse part.** The sparse step touches about 8 MB of fast state per sequence per tick (3 fluids × 16,384 × 42 × 4 B). Forward and backward with 4 passes is about 32 MB per tick. Wet-set sparsity (about 20 %) brings that to about 7 MB, and 4.4 × 10⁸ × 7 MB ≈ 3 × 10¹⁸ B. At 2 TB/s effective that is about 0.4 h per epoch if perfectly bandwidth-bound. With the overhead of small kernels and CUDA graphs (×5–15), it is about 2–6 h per epoch.
- **Dense part.** About 0.1 GFLOP per tick × 3 is about 1.3 × 10¹⁷ FLOP per epoch, about 0.3–0.6 h at realistic bf16 throughput.
- **Stage 2a** over 4–6 epochs plus the rest gives the table's figures. CD2's warning applies: sequential custom operations run at 10–50× naive estimates, so the table is wide on purpose.

**Per full run ≈ 270–580 A100-h ≈ $480–1,040** at $1.79/h (notes/gpu-cost-and-mac-inference-2026.md), assuming a fused sparse routing kernel (Triton). **Without one, × 3–5: $1.5–5k.** Add extraction ($300–800, shared with any design). Further costs:
- **GN1, the carving go/no-go** (§9.2): stage 2a at 1/5 of the data plus improvised pairs, 50–100 A100-h ≈ **$90–180**; run first.
- **A sweep** of 4 variants at 1/3 of the data: about $600–1,200.
- **Programme** (fused kernel): about **$1.6–3.2k**.

**Memory.** The fast state is 8 MB per sequence. A 300-step window with checkpointing every 10 steps is about 240 MB per sequence; batch 32 is about 7.7 GB, plus slow state (24 MB) and aquifer (43 MB fp16, only in stage 4's long chains) per sequence. That fits one 80 GB card at batch 32–64.

---

## 8. Inference on the M1 Pro

| Part | Memory | Per tick (15 Hz), estimate |
|---|---|---|
| encoders (E, projector, G_text) 16M, fp16 | 32 MB | 1–2 ms (MPS) |
| sentence encoder 22M (per utterance) | 44 MB | 5 ms per utterance |
| MediaPipe reader (already in the stack's face path) | — | as measured in the stack |
| fast state (3 fluids + intake), fp32 | 9 MB | — |
| slow state: h, s, strata; per-person layers 1–2 MB each | 24 MB + | — |
| aquifer log, fp16 | 43 MB | 5-min update < 5 ms |
| fast step on the wet set (CPU NEON or Metal) | — | 0.5–2 ms |
| neutralisation, chambers, dams, atmosphere | < 1 MB | < 0.5 ms |
| geomorphic step every 1 s (carving, strata) | < 10 MB | 3–8 ms once per second |
| readouts, hazards, dam head 16M | 32 MB | 2–3 ms |
| Ψ (2M) | 4 MB | < 1 ms |
| draft scoring (K = 4) | — | < 2 ms per draft set |
| need-water, tracers, conservation in fp64 (CPU) | < 2 MB | < 0.1 ms |
| nightly: flood replay with exact solves, priority-flood, lithification | disk | minutes; must finish in < 1 h for an 8-h day |

**Total ≈ 0.25 GB resident** (bold setting, 256 × 256 with F = 6: about 0.8 GB). **About 6–12 ms per tick**, well inside the ~3 GB budget and real time.

**Must be measured:**
- the latency of the fast step on Metal against a CPU kernel (launch overhead dominates at this size);
- the nightly exact solve at the bold size;
- MediaPipe's live R² against Seamless's FAUs (§3.1).

---

## 9. Evaluation (information for after a choice; not selection)

### 9.1 Published, used as published

- **Full-Duplex-Bench v1/v1.5:** pause handling, backchannel frequency and JSD, smooth-turn latency, interruption, overlap.
- **The VAP protocol** (shift/hold, shift prediction, backchannel prediction) as a floor against MaAI alone.
- **GEM's ACC/BWT/FWT** on a score matrix whose tasks are successive sessions of the same person or repeated pair.
- **Continual evaluation** (min-ACC, WC-ACC, WF¹⁰ at ρ_eval = every interaction; the stability gap).

### 9.2 Go/no-go checks, each with its decision rule written now

**GN1. Does carving help prediction at Seamless scale?** (C1's open part 1; run first, $90–180.)
- *Data:* person-disjoint held-out sets. The naturalistic set uses interactions 4–9 of each session; the improvised set uses interactions 10–27 of each repeated pair. The landscape is carried from interaction 1 to n − 1.
- *Arms:*
  - (A) full: carving + sediment;
  - (B) bedrock frozen at population relief, sediment active;
  - (C) bedrock and sediment frozen (a routing memory with water, chambers, dams and springs only);
  - (D) a fresh landscape every interaction;
  - (E) a **matched GRU-carry baseline**: the same encoders and readouts, and a 1,024-d recurrent state carried across interactions, with the parameter count matched.
- *Metrics:*
  - m1 relative NLL of her 2 s reader features;
  - m2 event-hazard log-likelihood (backchannel, laugh, start);
  - m3 next-utterance InfoNCE accuracy.
- *Statistics:* person-clustered bootstrap, 2,000 resamples, 95 % CI.
- *Decision rule:*
  - **Bedrock carving, GO** if A beats B by ≥ 1.0 % relative on m1 **and** the CI excludes 0 on ≥ 2 of the 3 metrics in the improvised set. **NO-GO** if A − B < 0.3 % on m1, or the CI includes 0 on all three: deploy with live bedrock carving behind switch `carve.live = off` (sediment and nightly floods only), and state that bedrock carving by living is untested. In between: keep it on, flagged, and re-test after 4 weeks of living by GEM BWT/FWT.
  - **Sediment and strata recall** earn their place if B beats C by ≥ 1.0 % on m1 with the CI excluding 0. If not, strata recall becomes analysis-only (CD2's "marginal" verdict confirmed) and snippets come from springs and the transcript recency.
  - **The core as a whole:** if E beats A by > 2 % on m1 with the CI excluding 0, the landscape carries state worse than a GRU. **Stop** and report that E3's core fails at Seamless scale (fourth decision: fall back to the next candidate).
  - **The carving law:** if the meta-learned K goes to 0 in stage 3 (median K < 1 % of its initialisation), carving is unused whatever GN1's arms show; report it, with no floor.

**GN2. Is the transitive sum used?**
- *Test:* replace the fast form's routing by one-hop smoothing at equal parameters.
- *Decision:* if one-hop matches the full model within 0.3 % on m1 and m2, the long routes carry nothing at Seamless scale. Keep the downhill-only form only if the long-horizon test (§9.3) separates them; otherwise say so.

**GN3. Is undoing positive-specific, and order-dependent, in the learned Λ?**
- *Test on held-out Seamless:*
  - Take episodes where the outside valence probe (evaluation only) is low.
  - Measure the recession time of their content mass when followed by high-probe content against neutral content, and the same in reverse order.
  - Control: Λ retrained on order-shuffled pairs.
- *Decision:* if ‖Λ‖ is not above the shuffled control (the 95 % CI overlaps), neutralisation is **dropped** (transport only) and E3 declares the undoing effect **not expressed**. If Λ is non-trivial but symmetric (A undoes B as much as B undoes A, within the CI), the order asymmetry is kept (it is structural), and positive-specificity is reported as **not found**.

**GN4. Do geysers carry rhythm?**
- *Pre-check without training:* phase-locking value (PLV) between listeners' nods and backchannels and the speaker's phrase rhythm in Seamless.
- *After training:* the ablation with chambers removed.
- *Decision:* if chambers improve m2 by < 0.5 % and the PLV of her predicted events to his rhythm does not rise (CI overlapping), the chambers are **dropped**, and rhythm again comes only from inputs and the turn model.

**GN5. Do dams carry holding?**
- *Pre-check without training (D4's):* smile onsets cluster at phrase ends beyond chance in Seamless.
- *After training:* gates-forced-open ablation.
- *Decision:* if the pre-check is null, dams start with a_min = 1 (off) and the switch is offered, not trained. If the pre-check holds but the ablation costs < 1 % of smile-onset log-likelihood at phrase ends, dams are **dropped**.

**GN6. Do springs anticipate?**
- *Seamless:* lags of minutes only, within sessions.
- *Living (pre-registered):* after 3 weeks of daily sessions, spring discharge of expected-his water in the 30 minutes before his usual hour is > 3× the same window on days he does not usually come.
- *Decision:* if not, springs are switched off and §7(f) uses the lake level only.

**GN7. Do the regions pass CD1's five parts (§2.4)?**
- *Decision:* if any part fails, the regions are **not claimed affective**. The design is then reported as a landscape whose regions are phase, person or topic.

### 9.3 Long-horizon tests from Seamless in sequence

- **Carried against reset**, against a person-shuffled landscape, and against the same person with session order shuffled (order sensitivity: captures and avulsions make order matter).
- **On the improvised graph** (the only part that separates actor, partner and relationship, K10): a landscape carved with partner A, tested with A and with B.
- **Per-person lakes:** with the per-person lakes in place, intake from B never fills A's lakes (by construction). The test is whether her predicted behaviour toward A after B's warmth differs from after no one's.

### 9.4 Ablations, with predictions written now

| Ablation | Predicted change |
|---|---|
| soft routing with cycles (C1's original) | reach collapses to tens of cells; fast and settled forms disagree; lakes leak; L_long gain shrinks |
| isotropic 48-d keys instead of the sheet | basins of about 3 hops; carving writes nothing that persists across topics; L_long gain → 0 |
| no fluids (F = 1) | content-specific responses at one place merge; a tracer-shuffled control loses less |
| no lithology | recall no longer content-addressed: later re-entry of a topic needs a big flood rather than a similar present |
| no neutralisation | recovery after opposing content no faster than after neutral (GN3) |
| concentration readout (C1) | neutral input speeds "recovery" like positive input (R17 check) |
| no chambers | her backchannels and nods stop entraining to his rhythm; activity in silence falls |
| gates open | no smile release at phrase ends; no stiffness without display |
| no springs | no anticipatory change before his usual hour |
| no atmosphere | silence is empty: no recall without input |
| no need term | deprived and sated runs identical (by construction) |
| company lakes only | a stranger's warmth ends "missing him" |
| no instrument | his mirroring of her (rapport) counts as warmth from him |
| frozen acquaintance anchor | his growing ease reads as permanent warmth |

### 9.5 Landscape-specific measurements

- drainage density and basin count by relationship age;
- recession constant per basin against Kuppens's inertia;
- capture and avulsion events per month;
- chamber lock fraction with the operator;
- fraction of time dams are closed while she speaks;
- spring weights by lag;
- terrain-envelope coverage (open part 2).

M6's harness can host u_t in its n_t slot if the build session wants it.

---

## 10. Switches, what it cannot express, and the open parts

### 10.1 Report 24 §7 (a)–(k) as switches, each with its honest effect

| §7 | Switch | Settings and their effects |
|---|---|---|
| (a) laughed with at her own joke | **s_ans ∈ [0, 1]**: the fraction of his *identified answers* to her acts (cross-channel or turn-level responses, lags beyond the echo window) that **count** as bond intake: s_ans = 0 none count; s_ans = 1 all count at full weight. Echoes (same channel, within the echo window) never count; there is no separate echo switch except as an ablation. | 0: only his own, unprovoked warmth feeds. 1: identified answers feed fully, so within a deficit she can learn routes that tend to precede his answers (bounded by the leak; §4.3). In every setting the spill caps intake: s_ans changes the rate of filling, not the ceiling. |
| (b) liveness | live ∈ {off, floor, strict} | off: presence only (a TV of him feeds). floor: intake × 0.3 without contingent evidence in 10 min (default). strict: zero without it. The statistic is per unit of probe (§4.8). |
| (c) one relationship changing her with everyone | ω ∈ [0, 1]; per-person plate | Carving caused by water with tracer his_j is split: ω goes into shared bedrock h, 1 − ω into a per-person relief h^(j), expressed only while j is present. Optional hardening: ω falls with relationship age. An "undo last night" control restores the previous night's h, s, strata, springs and R_k. |
| (d) a stranger's warmth | g_j for unfamiliar j ∈ [0, 1] | 0: strangers feed nothing. Small floor: they feed company lakes only. 1: same as a known partner, but still company lakes only until a_j grants a person lake. |
| (e) hurt | **cold ∈ {none, leak, deepen, deactivate, hyperactivate}** | none (default): b_j only rains as state water. leak: λ of bond_j rises by ≤ Δλ_max for minutes, **which raises long-run relieving intake** (§4.3). deepen: V_spill of bond_j rises by ≤ ΔV_max over the relationship, so **rejection may raise capacity**. deactivate (avoidant-like): b_j widens bond_j's dead zone by ≤ Δδ. hyperactivate (anxious-like): b_j raises c_k, the exposure gain, by ≤ Δc. All except none and leak are off by default. |
| (f) anticipating lack while sated | antic ∈ {off, bounded} | off: exact zero holds. bounded: exposure uses max(D, ρ_f D̂) from the springs (§4.7), with ρ_f ≤ 0.2; exact zero then needs the forecast deficit to be zero too. |
| (g) complementing relationships | **comp ∈ {off, on}** | off: A_j = A (warmth is her innate affiliative displays). on: A_j = A(I + Δ_j), with ‖Δ_j‖ ≤ δ_g, learned slowly from which of his displays preceded her stored relief, capped at a share of intake. A pair who answer smiles with non-smiles can then feed the bond. |
| (h) deployed temperament | plate ∈ {population, participant p}; temperament box | h₀, U, K from the population or one participant's tectonic adapter. Also: deprivation and satiation timescales, t_silt, τ_fam, τ_sel (alexithymia), chamber period band. |
| (i) budget | — | $480–1,040 per run fused (× 3–5 without a kernel); extraction $300–800; GN1 $90–180; programme $1.6–3.2k. |
| (j) fallback | — | Own fallbacks in order: (1) `carve.live = off` (a sediment-and-routing landscape); (2) arm C of GN1 (a routing memory with chambers, dams and springs); then the next candidate. |
| (k) deletion | del ∈ {strata-only, rederive} | strata-only: remove every stratum, rock-index entry and aquifer bin whose span pointer or tracer comes from the deleted material. rederive: also restore h, R_k and k_j from the last weekly snapshot before it, and replay the remaining days' floods. Learned network weights are unaffected in both, since they are frozen while living (CD1's D4 point, stated). |

**Other switches:** silt, setpoint.adapt, anchor ∈ {refreshed, frozen}, carve.live, juvenile, sheet dimension ∈ {2, 3}, capture policy, F (fluids) ∈ {1, 3, 6}.

### 10.2 What it cannot express (as designed)

- **An explicit joint pair object.** The pair is his water in her landscape (B2/D2's strength). Two-person rhythm is coupling through her chambers, not a shared variable.
- **Triads, touch, interoception beyond the motor body.** A third person is a third tracer and offset, but nothing models the relation between the other two.
- **Rhythms faster than about 2 Hz inside the core** (the 15 Hz tick). Syllable and laugh-pulse rhythm stay outside.
- **Fine content routing per tick.** Per tick, content chooses among F fluids only. Fine (32-d) content steering acts through sediment, over minutes.
- **Expectation beyond 7 days or for events never lived.** Springs re-emit what flowed; they do not imagine. "He might call tomorrow, though he never has" has no carrier. Monthly and seasonal rhythms have no aquifer lag.
- **Counterfactual planning.** She does not route hypothetical rain to choose an act. The drafts are chosen by likelihood, not by simulated futures; this is deliberate (Principle 6).
- **Ownership beyond provenance.** Tracers say whose water it is, but no part of the dynamics treats "mine" and "his" differently, except the intake fluid and the per-person offset. D1's chiral sites have no counterpart.
- **Warmth beyond her innate displays,** unless switch (g) is on (R43).
- **A sudden "I misread you" relief** is fast only if the new water lands in a steep basin, or if a dam releases. There is no general reversal.

### 10.3 Open parts

1. **GN1:** whether carving helps at Seamless scale. Bedrock may be learned from little; sediment probably carries the session-scale load. The decision rule is written (§9.2).
2. **The terrain envelope:** whether months of real carving stay inside what time-lapse and juvenile augmentation showed the readouts.
3. **The other needs' intake forms** (§4.9) are sketched, not derived.
4. **Ψ (inverse hydrology):** how well a 2M amortiser inverts the fast form; non-uniqueness of r̂ is resolved only by the L1 prior.
5. **Atmosphere, evaporite and chamber constants** (τ_v, c_sat, h_on/h_off bands) are trained, but their identifiability from Seamless silences is unknown.
6. **The sheet:** whether a 2-d sheet of 16k cells has room for a life (bold 65k; 3-d switch); whether φ_key can be re-fitted after months without moving every route (it cannot, as designed).
7. **Capture and avulsion policy:** audited by default. Whether avulsion should also be audited is open.
8. **G_text:** how much of "warm words" survives projection onto a body subspace.
9. **The fused kernel** does not exist; the cost depends on it.
10. **W in the surface:** the stage 2b fine-tune may destabilise what stage 2a learned. If so, deploy the linear variant and lose state-water lakes (brooding then needs need-free closed basins of the dry surface only).
11. **Λ's learning signal:** whether order-dependent opposition is identifiable from Seamless's short sessions (GN3 decides).
12. **The dam head** may learn to keep gates open (GN5 decides).
13. **The spring lead λ** is fixed (15 min). Learning it per unit (by LMS on several leads) is untried.
14. **Human bond timescales** are swept as temperament. The face-and-voice bond is an untested human assumption.
15. **Silting rates** (t_silt) have no human calibration. The switch is off by default for that reason.
16. **Per-person offsets k_j** with one partner change nothing. Their value needs two attached people.

### 10.4 Numerical checks run for this file (scratch, not committed)

The routing checks used p = 1. Continuity at divides holds for any p > 0; the default p = 2 also makes the weights C¹.

| Check | Result |
|---|---|
| CC4's attenuation | 0.358 / 0.0461 / 0.00592 / 2.1·10⁻⁷ at 20 / 60 / 100 / 300 hops (5 % per hop) |
| C1's (I6) claim on a 60-cell soft-routed terrain | 142 two-way edges (cycles); α⊙W* vs Q off by up to 50 % (CC4: 52 % on theirs); CC4's corrected formula matches to 2·10⁻¹⁵; stay fraction deleted: 9.0 % of outflow |
| E3 routing, 60 cells | nilpotent: exact after 24 terms (error 5·10⁻¹⁵); fast vs settled outflow 9·10⁻¹⁵; rain = evaporation; pit balance 1.3·10⁻¹⁴ |
| continuity through pit creation | outflow 63.3 → 13.4 → 0.52 → 0 at +10⁻³, +10⁻⁴, +10⁻⁵, 0 |
| sensitivity, 2,000 cells | 0.16 %, 2.2 %, 43 %, 74 % at height noise 10⁻⁵ to 10⁻² |
| reach, N = 16,384, 2-d sheet | longest downhill path 752; expected hops 30 (95th pct 69); median channel pass-through 0.99984; all rain accounted |
| reach, isotropic 48-d keys | longest path 39; expected hops 2.6; 755 pits |
| reach, 48-d keys on a 3-d manifold | longest path 295; expected hops 20.5; 35 pits |
| undoing (one cell) | E3: nothing 98, neutral 98, positive 47 ticks; C1: neutral = positive (72); no protection by prior positive (1.756 vs 1.756) |
| geyser | free period 7.7 s; phase-locks for forcing periods of 0.95–1.10 × T₀ at 30 % modulation and 0.90–1.20 × T₀ at 60 % |
| springs (21 days, one unit) | weights 0.45 (24 h), 0.64 (7 d); expected-his water at his hour ≈ actual; flows on the absent day with no live his-water |
