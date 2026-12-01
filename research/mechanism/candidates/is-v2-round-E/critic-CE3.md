# Critic CE3 (IS-v2 round E): E1, E3, E4, E5. Angle: the mathematics of the operations, numerical checks, novelty, principles

Critic CE3, written 2026-12-01. I designed nothing and critiqued nothing in this competition before this file.

**Read for this file:**
- round-E 00-brief.md and pre-s7-fixes.md; problem-internal-state-v2.md (all decisions, the sixth in particular, and the last two sections); brief.md Principles; constraints.md as annotated; round-A 00-critic-brief.md (REPLACEMENT PROCEDURE) and 00-primitive-addendum.md; candidates.md rounds C and D with their shared findings.
- E1, E3, E4 and E5 in full.
- The parents' critiques on each parent: critic-CC3.md and critic-CC4.md on C3; critic-CC4.md and critic-CC1.md on C1; critic-CD2.md and critic-CD3.md on D5; critic-CD1.md and critic-CD3.md on D2.
- The parents themselves only where a response pointed to them: C3, C1, D5 and D2.

**Procedure.** I follow the sixth decision for each design, in this order:
1. strongest form;
2. objections, each with at least one concrete repair, FATAL only if no repair keeps the core;
3. what it cannot express;
4. novelty;
5. cost, last, as a note.

Then: did each parent objection land, and does E beat its parent? Nothing is averaged or ranked by score.

**Marks.**
- **[ran]**: re-checked numerically by me in /tmp/claude-0/ce3/ (numpy 2.5.3, scipy 1.18.1; scripts e1.py, e1b.py, e1c.py, e3.py, e3g.py, e4.py, e4b.py, e4c.py, e5.py; nothing is in the repository).
- **[mem]**: cited from memory, not checked in an original this session.
- **[designer]**: the designer's own check, which I did not re-run.

---

## 0. Findings across the four designs

**X1. The three pre-§7 fixes are applied in all four, with one cross-design gap in fix 1.**

| | E1 | E3 | E4 | E5 |
|---|---|---|---|---|
| §7(a) sentence verbatim | yes (§S.1; §10.2 paraphrases it with the same meaning) | yes (§4.4, §10.1) | yes (§7.5, §10) | yes (§8.2, §15) |
| Equation in count form | −η̂^echo − (1 − s_ans)η̂^ans | a − ê − (1 − s_ans)â | F̂ − (1 − s_ans)F̂^ans | (𝒦^echo + (1 − s_ans)𝒦^ans) * e^her |
| Identified answers cover | other channels at any lag, same channel 1.5–30 s | **1.5–30 s only** | **1.5–8 s only** | other groups at any lag, same group 1.5–8 s |
| Fixed prompt note | none; one snippet-framing line offered if the stack lacks one | none | aside instruction (off) + snippet wrapper | inner-line instruction (off) |
| Note free of numbers and state words | yes | n/a | yes (the wrapper's {date} is a calendar date, not state) | yes |
| Generation settings fixed | max_tokens 400, T 1.0, top_p 1.0, K 4 | one constant ("for example 200"), all fixed | 160, all fixed, K 4, fixed trim rule | 220, T 1.0, top_p 1.0, K 3, fixed trim rule |

pre-s7-fixes.md §1 counts a cross-channel response inside the echo window as an *answer*.
- E3 and E4 identify answers only beyond 1.5 s. A cross-channel response under 1.5 s (his laugh 0.8 s after her smile) is therefore unidentified, and it counts in full at every s_ans.
- The answer horizon also differs: 30 s in E1 and E3, 8 s in E4 and E5. A 10-s answer is "his own" (counted in full) in E4 and E5, but discounted at s_ans = 0 in E1 and E3.

So s_ans has one meaning, but it does not yet act on the same set across designs.

*Repair (all four):* one shared answer set, written once in pre-s7-fixes.md:
- answers = cross-channel responses at 0.2–30 s, plus same-channel responses at 1.5–30 s;
- beyond 30 s, unidentified, so his own.

E3 and E4 then add the short cross-channel bin to their kernels. E4 and E5 extend their kernels to 30 s, or state the 8-s horizon as part of the switch's meaning.

**X2. Call timing still depends on the state in E1, E4 and E5.** E1 and E5 discard drafts when he takes the floor. E4 calls Claude "when a bell rings strongly". pre-s7-fixes.md §3 puts call timing outside fix 3, and I agree. Each design should still count it in its influence bound, as E4 does ("four drafts or none": log(K + 1)).

**X3. Every design states warmth as an innate display set** (CD3 X2), and each says so in words. Accepted. Not repeated below.

---

## E1. The Braided Dyad, deeper (parent C3)

### E1.1 The operation, restated

Strands z ∈ ℂⁿ come from a channel-plane lift with a rest gap, in mirror pairs.

**Transport per step:**
- G_t = exp(−s_t L) · exp(Σ_{i<j} a_ij Ω_ij), where:
  - Ω_ij = (μ_j e_i − μ_i e_j)(e_i − e_j)ᵀ is the Gassner/Lauricella representation of the Drinfeld–Kohno algebra t_n;
  - a_ij = [log max(|w₁|, ε_r) − log max(|w₀|, ε_r)] + i·arg(w₁/w₀) is the hard increment at inference, with a floored modulus;
  - L = Σ Ω_ij = (Σμ)I − 1μᵀ is the central element;
  - s_t is an in-step kernel gated by presence and liveness.
- S_t = λ G_t S_{t−1} + (1 − λ) diag(g_t)V_t.

**On pole heads, twin fibres:**
- S⁰ is transported with the pole massless; S⁺ with the pole at mass μ̄ĉ.
- D = S⁺ − S⁰ is read with the exact gate c_m.

**Two abelian ledgers beside it:** a Lévy area per like-channel pair, and a together integral.

**The definition.** The signature of the log-relative-position path, taken modulo the infinitesimal pure-braid relations and represented on a fibre of values.

### E1.2 Strongest form

If it works, E1 is the only state in five rounds with all of the following:

- **Exact, tempo-free order memory.** Its relational memory is invariant, as an identity, to any re-timing or wobble that does not change who passed whom. "He led the laugh, then I led the gaze" is the same object at 3 s or 30 s, and only the opposite crossing undoes it.
- **Being in step, as an exact commuting channel.** "Being in step" now has an exact channel that **commutes with the order record**. Synchrony blends what the two hold without touching who led. C3 could not express that at all.
- **Needs as punctures.** A need is a puncture whose mass is its deficit. Twin transport makes the pull exactly zero at satiation, including content the pole moved while it was charged.
- **Bond amount and location.** The bond amount is conserved while its location (which channels carry it) is written by how the two were entwined. "What she misses is shaped by how they were together" is a coordinate, not a separate memory.

Gap I fill: the central channel makes "together without crossing" and "crossing without together" two separate, simultaneously writable coordinates. That gives the region analysis a 2-D relational plane (order × togetherness) that no other design has as exact structure.

### E1.3 Checks of the stated results

| Stated result | My check | Verdict |
|---|---|---|
| Kohno relations; ‖[Ω_ij, L]‖ ≤ 1.1·10⁻¹⁶; L = (Σμ)I − 1μᵀ | [ran] relations 2·10⁻¹⁸, disjoint 0; commutator 1.1·10⁻¹⁶; L identity 2·10⁻¹⁶ | **pass** |
| Central factorisation G = exp(−Σs L)·G_braid | follows from centrality (checked); [designer] 1.8·10⁻¹⁴ | **pass** |
| Floor bound (2ρ/ε_r)^{μ_i+μ_j} ≤ 6.7 "at worst" (P8, R-CC4.3) | [ran] two strands separating 0.001 → 2: **6.667**, exact. But with the rest gap, \|w\| ≤ 2ρ + 2δ, so the 2-strand bound is (2.2/0.3) = **7.33**. In ≥ 3-strand heads the bound is per *cluster*, with exponent the cluster's total mass. In group and whole-body heads all of her strands sit at the same point +δe^{iφ} at rest (u = 0 for every channel), which is a her–her collision the rest gap does not prevent. Spreading from rest: 6 + 6 strands at μ = 0.25 give a worst gain of **91** on content differences, 6 + 6 at μ = 0.5 give **9,500**, 12 + 12 at μ = 0.1 give **37** | **fails** for group and whole-body heads |
| Twin transport: at c_m = 0 the read equals the pole-free run, "bitwise" (Prop. E2, §9.6 unit test) | [ran] non-pole rows of S⁰ are independent of the pole's path (difference 0.0). But **S⁰'s pole row is not**: with μ_p = 0, Ω_ip still writes into row p (−μ_i e_p(e_i − e_p)ᵀ) and exp(−sL) blends it, so that row carries a pole-position-dependent mix of the others (difference 0.080 on a row of size 0.12). Prop. E2's "no row of S⁰ depends on the pole's position" is false for row p, and Q*S⁰ reads it unless masked. §9.6's unit test (perturb the pole position, expect bitwise equality) would fail | **fails as written; trivial repair** |
| Lévy ledger: "its sign is the leader's for any excursion"; "exactly the level-2 signature term the braid relations remove" | [ran] she-leads by 0.6 s gives +0.76. Adding a common-mode motion c(t) to both (relative path unchanged) gives **−0.12**: A(x₁ + c, x₂ + c) = A(x₁, x₂) + Lévy(c, x₂ − x₁). The ledger is not a function of the log-relative path at all, so it is not a term the quotient removed from that path's signature. It is information outside the transport | **partly fails** (sign claim and wording) |
| D recursion D_t = λG⁺D + λ(G⁺ − G⁰)S⁰ + (1 − λ)u c e_p | derived by hand from the two recursions | **pass** |
| Rate identity for F_x | follows from P4 (checked in round C by CC4) | **pass** |

### E1.4 Objections, each with a repair

**O1. The magnification bound is per pair, but the transport is per cluster.** (Above.)
- **Why it matters:** the group heads become the bond heads in the relationship band. Their conserved total F stays exact, but its *location* can swing by 10²–10⁴ in opposite-signed rows (CC4's original worry, now in the multi-strand form). The monitor (ratio > 10 → read the total) would trip often, and then the bond location, the design's best feature, is switched off.
- **Repair A (keeps everything):** a per-head mass budget Σ_k μ_k ≤ 1, for example μ = softmax(θ)·μ_head with μ_head ≤ 1. Then every cluster exponent is ≤ 1, and the worst gain is ≤ (2(ρ + δ)/ε_r) ≈ 7.3. [ran] At head mass 1.0: worst 4.3 for 6 + 6 and for 12 + 12.
- **Repair B:** a rest offset per channel (δ_k e^{iφ_k}, distinct and fixed), so no two of her strands share a rest point.
- Either way, restate P8 as (2(ρ + δ)/ε_r)^{max cluster mass}.

**O2. Prop. E2 needs the pole row masked.**
- *Repair:* the read Q*S⁰ excludes S⁰'s pole row, or that row is zeroed every step (it receives no write, so nothing is lost).
- With that, Prop. E2 is exact and the §9.6 unit test passes. One line of code. It matters because "any residual is a bug" is the design's own standard.

**O3. The Lévy ledger confounds lead with common-mode motion.**
- When both nod together on a slow beat while one lags on a fast one, the slow common motion can flip the sign.
- *Repair:* compute the area on band-passed channels per band (E1 already keeps it per band), **after subtracting the pair's μ-weighted mean**. The central term computes that mean anyway.
- Restate the claim as "the sign of the lead of the differential motion within a band", and drop "the level-2 term removed by the relations". It is a separate abelian statistic, which is fine.

**O4. The commuting central channel blends toward the μ-weighted mean of *all* strands in the head, not only the in-step pair.**
- s_t is summed over the head's channels and multiplies L = (Σμ)I − 1μᵀ. So her F3 being in step with his F3 also blends her F1 toward the head mean, the clock and the ghosts.
- That is the price of exact centrality: a pair-local in-step term Ω_kk′ would not commute.
- *Repair:* keep central blending in like-channel heads only, where the head's strands are that channel's (plus context). Then "in step on channel k blends channel k" is what is computed. In group heads, state it as "in step overall blends overall".
- The context strands (clock, ghosts, pole) are also pulled toward the mean. Give them mass 0 in the central term only by using a second central element for the her/his sub-algebra (Σ over her/his pairs). Note that this sub-sum is central only within t_{her∪his}, not in t_n with the context strands. So check numerically which of the two the design wants.

**O5. The non-abelian quotient may not pay on Seamless (C3's O4, still the main risk).**
- E1 answers it the right way: G0 needs no training, and G1 compares against the **abelian twin**, which is the exact comparator.
- I add one repair to G0's rule: run G0 also on the **improvised** 2-core, where actor and partner separate (K10). A winding excess found only in naturalistic sessions may be the listener's own style.

**O6. Group heads reintroduce CC4's "unlike-channel crossings".**
- Standardising both people to their own rest and range makes a crossing "his pitch is further above his rest than my cheek is above mine". That is interpretable, but it is a comparison across units the body never compares.
- *Repair:* none is needed beyond G1. The PARTIAL rung (non-abelian only in slow bands) and the like-channel-only fallback should be written as a G1 arm: like-channel + context heads only, against group heads. Then the data decide whether cross-channel order pays.

No objection is fatal: O1–O3 are bookkeeping repairs, and O5 is decided by a gate written now.

### E1.5 What E1 cannot express
- Content-addressed selection inside a fibre: routing is by topology only (kept as a limit, correctly).
- Words as relational structure.
- More than one partner at a time.
- Theory of mind beyond body comparison.
- Graded closeness without either crossing or the in-step kernel: two bodies near but not "in step" by K's widths write nothing.
- With O4 unrepaired, "in step on this channel only" in group heads.
- Anything about the pair that is not a 2-D level comparison of learned projections.

### E1.6 Novelty

**Closest earlier candidates:**
- **C3** (parent);
- **P1** (CovProp, curved transport on a graph);
- among sequence layers, linear neural CDEs / log-signature layers and PaTH-type multiplicative transports [mem].

**What E1 adds over C3:**
1. The precise reading "signature modulo the pure-braid relations". This makes *every representation of t_n* a legal head and gives the exact comparator (the abelianisation).
2. **The central element as a free commuting time channel.** It is exact, cheap (rank-one) and, as far as I know, unused anywhere as a sequence-layer device.
3. Twin transport, which makes satiation exact for moved content.
4. A bounded run-time form.

The operation remains what CC3 and CC4 judged it: a homotopy-invariant, non-abelian, value-carrying recurrence. **It is not an existing operation renamed.** Borrowed parts (signatures, Kohno, Gassner, the leak-and-write recurrence) are fine because the whole is new.

### E1.7 Principles
- K9 clean.
- Principle 6: F_m is trained through L_self only, and no term targets his expressions.
- Principle 10: E-SCH is one operation, but the 11M body core (a set transformer) does most of the 2-s work. The design is honest that content matching lives there.
- Principle 5: the ablation table is written before building.

### E1.8 Cost (note)
- ≈ 34M trainable parameters; $520–1,300 nominal, up to ≈ $2.2k with ×3 risk.
- M1: ≲ 0.6 GB, 5–12 ms. Repair A of O1 costs nothing.
- G0 is the cheapest decisive check in the round: CPU only, about $10–20.

### E1.9 Did the parent's objections land?

| Objection | Landed? |
|---|---|
| CC3 O1 (need content past satiation) | **yes**, by twin transport, after O2's one-line mask. E1 also correctly shows that CC3's single-slice split is not exact |
| CC3 O2 (synchrony topologically empty) | **yes**, exactly (central term) |
| CC3 O3 (F_m two ways) | yes |
| CC3 O4 (collapse) | yes (G0/G1 against the abelian twin; χ auxiliary loss) |
| CC3 O5 (changing masses) | yes |
| CC3 O6 (aliasing) | yes |
| CC3 O7 (laugh detector) | yes |
| CC3 §6 (g) | yes |
| CC3 (e) | yes |
| CC4 1 (flat at run time) | **yes** |
| CC4 2 (magnification) | **partly**: right for two strands, wrong for clusters (O1) |
| CC4 3 (unlike channels) | partly (O6) |
| CC4 4 (stillness) | yes |
| CC4 reduction ("an RNN cannot") | withdrawn, correctly |
| C3's own false claims (phase-plane lift drift; "the sign records who led") | **corrected** with new findings: every crossing turns one way under the phase-plane lift; mirror heads restore lead topologically |

**Does E1 beat C3? Yes, clearly.** Every objection is answered, two of C3's false claims are corrected with original findings, and the central channel is a real addition. The two new errors (O1, O2) are repairable in a line or a parameterisation.

---

## E3. The Watershed, deepened (parent C1)

### E3.1 The operation, restated

On a fixed 2-D sheet of N = 16,384 cells (learned keys φ_key(u)), each fluid f routes on its own surface η^f = h + s + ΣW − X + ψ^f.

**Routing:**
- weights w_ij = ((η_i − η_j)₊)^p·exp(β(η_i − η_j)/ℓ_ij), downhill only;
- openness ρ = Σw/(w₀ + Σw); outflow rate γ = αρ.

**The one dynamic form:**
- W ← W − γW + P̂ᵀ(γW) − e₀W + sources;
- content and tracers move the same way, without evaporation;
- exact fixed point G = (I − diag(f)P̂ᵀ)⁻¹ diag(f) r, with f = γ/(γ + e₀).

**On top:**
- carving by thresholded stream power;
- strata with content-specific entrainment thresholds (lithology) and settling lengths (sorting);
- one-way neutralisation of standing content by opposed incoming content through a learned Λ;
- hysteretic geysers, gated dams, aquifer springs with lag-bank LMS, a mass-conserving atmosphere, avulsion;
- needs as drowned valleys (exposure min(R, cD)).

### E3.2 Strongest form

If it works, E3 is a state whose long-term memory is **a set of routes written by the state's own traffic**. Recall is addressed three ways at once:
- **by place**: which channel the present runs through;
- **by content**: lithology, so a present cuts easily into layers laid by similar content;
- **by strength**: only a flood reaches old strata and bedrock.

Each place has a use-set memory length (knickpoints), and granularity grows with lived flow. E3 also has things no other design has as mechanism, all from one physical bookkeeping in which water is conserved:
- **holding with a release wave larger than its inflow** (dams);
- **being wet with him before he arrives**, and his expected water running with no live water on the evening he does not come (springs);
- **activity in silence** (the atmosphere);
- **an undoing effect that is content-specific and cannot be pre-empted** (one-way neutralisation).

Gap I fill: the per-fluid wettability ψ^f makes the terrain content-sensitive *per tick*, not only over minutes. With F = 3 that is coarse. The strongest form trains F = 6 on the bold sheet and reads the fluid shares as a coarse "what kind of feeling is running" coordinate.

### E3.3 Checks of the stated results

| Stated result | My check | Verdict |
|---|---|---|
| Downhill-only routing is a DAG; the Neumann series ends exactly | [ran] 40 × 40 sheet, smooth random terrain: longest downhill path 107; DAG by construction (strict height order) | **pass** |
| Fast form's fixed point = settled solve (Prop. 0) | [ran] max relative error **3·10⁻¹⁴** after convergence | **pass** |
| Σ rain = Σ evaporation; pits hold their water | [ran] 7.787867088414899 vs 7.787867088414217; pit balance 1.2·10⁻¹³ | **pass** |
| Geyser free period 7.7 s; phase-locking 0.95–1.10 T₀ (30 %), 0.90–1.20 T₀ (60 %) | [ran] τ_y and ε are **not stated** in the file. With ε = 0.02: τ_y = 0.02 gives 7.4 s, τ_y = 0.05 gives 13.7 s. The period is set mainly by the siphon kinetics from the y = 0.01 floor (time ≈ τ_y/0.01), not by the fill. At τ_y = 0.05, 1:1 locking at 0.95–1.075 T₀ (30 %) and 0.925–1.225 T₀ (60 %) | **pass in kind**; constants missing |
| Undoing check (98 / 98 / 47 ticks) | Not reproducible from the text. Pure outflow at 0.02/tick reaches 25 % in 69 ticks, so the episode's inflow profile must be part of the setup, and it is unstated. "No protection" (1.756 = 1.756) holds **by construction**: incoming content is never reduced | **qualitative pass**; numbers unverifiable |
| "The state stays bounded for any input sequence" (§1.4 Bounds) | [ran] Tracers move "as M, without deposition", and M does not evaporate. So in a pit or closed basin, tracer mass grows while water is held at inflow/e₀. After 60,000 ticks the pit with the most his-tracer holds **4.2× its water** in tracer mass, and it grows linearly. Evaporites cap M, not T | **fails** for T |
| "Tracers give how much of the water at a cell is his …" (§0.5 item 4) | Same cause: T is the provenance of the dissolved load, not of the water | **fails as worded** |
| Reach on a 2-D sheet vs isotropic 48-d keys (752 vs 39 hops) | [designer]; consistent with my 40 × 40 result. The finding that isotropic keys collapse the landscape is new and important | accepted |

### E3.4 Objections, each with a repair

**O1. Tracer bookkeeping is unbounded in closed basins and is not water provenance.** (Above.)
- *Repair:* let tracers evaporate with the water (T ← T − e₀ T at the same rate), so T/W is the exact share of the water. If content provenance is wanted, keep a second tracer set on M, subject to evaporite precipitation like M.
- Readouts should read shares (T/ΣT) or log masses.
- The "Bounds" argument then holds as stated.

**O2. Scope: eleven mechanisms around one operation.**
- I0–I10 are each physical, but geysers (bistable relaxation oscillators), dams (an MLP-gated outflow), springs (a lag bank with NLMS) and the atmosphere (a low-rank recirculation kernel) are standard dynamical gadgets, attached to the routing because hydrology has them.
- Principle 10 asks that components follow from one core. Here they follow from one *bookkeeping* (conserved water on one surface), which is weaker but not nothing.
- *Repair:* make the gates GN4–GN6 decisive *before* full training, not after:
  - the PLV pre-check (GN4) and the phrase-end smile pre-check (GN5) already need no training;
  - make the full run's default configuration "routing + carving + strata + lithology + neutralisation", and enter geysers, dams and springs only if their pre-checks pass.
- This keeps the core idea and removes the risk that the gadgets mask whether carving pays (GN1).

**O3. Neutralisation is a one-way annihilation along the standing content's own direction.**
- With o = ⟨ΛM^in, û⟩₊, Λ of rank 8 and ζ bounded, the learned Λ can only *remove*. It cannot rotate standing content toward the incoming.
- "Mixed states as opposed contents in one place" are therefore either annihilated or coexisting. There is no third outcome such as transformation (what was sadness becomes tenderness).
- *Repair (optional):* allow a bounded rotation term, M^st ← M^st − N_neut + ζ′ R(M^in, û)‖N_neut‖ with R a learned rank-8 map, so reaction products have content. Keep GN3's order-shuffled control.
- Also unspecified: how N_neut, computed on the all-fluid M^st, is split across fluids. State it (proportional to each fluid's projection on û).

**O4. Flats are steep (43 % discharge change at 10⁻³ height noise).**
- The designer states this as intended ("flats are where a small push changes where things go"). The problem is that it also makes training gradients through η noisy in young, uncarved terrain, which is exactly the juvenile setting.
- *Repair:* anneal e₀ (already planned), and add a small fixed uplift tilt per cell (a learned, frozen h₀ slope field), so the population relief has no exact flats. That is geomorphically standard (no landscape is flat at the cell scale).

**O5. Exact zero is instantaneous, not historical (as C3's O1 was).**
- Deposits laid by water that exposure pulled, and tracer-6 strata, stay in s after satiation and steer routing. R18 removes s^(6) from the intake surface, but the state surfaces η^f still contain them.
- Prop. 1 is correct as stated ("the landscape without that need" means *the current* landscape minus the exposure term). It should say that need-shaped deposits persist as history.
- *Repair:* none needed beyond the wording, unless the operator wants C3-style exactness. Then subtract s^(6) from η^f while D_k = 0 as well, which is cheap because strata carry tracer composition.

**O6. The intake bookkeeping contradicts itself in one sentence.**
- §4.1 says "surplus spills on as ordinary state water".
- §4.4 says the intake fluid "does not enter the state water".
- *Repair:* the spill is discarded from need-water and is *not* added to state water (his warmth is already in the state water as rain from ẑ_his). Delete the §4.1 phrase.

No objection is fatal.

### E3.5 What E3 cannot express
In addition to its own §10.2, which is honest:
- Content transformation by reaction (O3).
- Fine content routing per tick beyond F fluids.
- Any rhythm above ~2 Hz in the core.
- Expectation of events never lived.
- A joint pair object.
- Ownership beyond provenance.
- A "sudden I misread you" reversal outside steep basins and dam releases.
- Recall of a specific episode without its route being re-entered. Recall needs flow through the place where it was laid, so an episode laid in a basin the present never drains into is unreachable however similar its content. Lithology lowers thresholds; it does not move water there.

### E3.6 Novelty

**Closest earlier candidates:**
- **C1** (parent);
- **A2** (a trained, fixed energy landscape);
- **F5** (memory kept by size);
- outside the competition: APPNP / personalised PageRank at fixed terrain, and the Physarum solver's flux-reinforced conduits [mem].

**What E3 adds over C1:**
1. An exact DAG accumulation whose loss is residence time rather than hop count. This is a cleaner primitive than APPNP's teleport, with nilpotency and continuity at divides.
2. **Lithology-addressed strata:** a stack memory whose pop depth is set by the present's strength *and* its content similarity. As far as I know this has no counterpart in neural stacks or Hopfield-type memories [mem].
3. A non-symmetric content reaction (one-way neutralisation).
4. The finding that a low-dimensional sheet, not isotropic keys, is what makes a landscape.

The geysers, dams, springs and atmosphere are field-faithful but borrowed dynamics. **The memory operation (flux-written routes with content- and strength-addressed strata) is new**; the rest is a well-built assembly around it.

### E3.7 Principles
- K9 clean, and there is no prompt note at all.
- Principle 6 clean: drowned valleys are drive reduction by stored intake, which is bounded by the leak.
- Principle 10 is the weakest of the four (O2).
- Principle 5: the ablation table is complete.

### E3.8 Cost (note)
- ≈ 40M parameters; $480–1,040 per run with a fused sparse kernel, $1.5–5k without; programme $1.6–3.2k.
- M1: 0.25 GB, 6–12 ms.
- The nightly exact settled solve has depth L_max ≈ 752 on CPU: fine at night.
- GN1 ($90–180) should run first, as the designer says.

### E3.9 Did the parent's objections land?

| Objection | Landed? |
|---|---|
| CC4 C1.3 (soft routing has cycles; reach collapses; (I6) fixed point wrong; pits leak; gradient at dry cells; clamp) | **all yes**, each reproduced and replaced by a form that passes my check |
| CC4 C1.4 (reduction to APPNP) | accepted, claim withdrawn |
| CC4 C1.5 objection 1 (content does not select routes) | **yes**: fluids, sorting, lithology, neutralisation |
| CC4 objections 2–5 | yes (avulsion as a new counter-force; geysers, atmosphere, springs) |
| CC4 C1.7 (g) switch | yes |
| CC1 O1 (undoing valence-blind) | **yes**, with a learned Λ and the decision rule GN3 |
| CC1 O2 (reader not live) | yes |
| CC1 O3 (read through her landscape) | yes (inverse hydrology) |
| CC1 O4 (bond about a person) | yes |
| CC1 O5 (need moves the reader through sediment) | yes (intake fluid on η^in) |
| CC1 O6 (phase) | yes |
| CC1 O7 (social baseline) | yes |

**Does E3 beat C1? Yes, decisively on the mathematics.** C1's four bookkeeping errors are gone, replaced by a form that is exact where C1 was approximate. The new failure (tracers, O1) is a one-line fix. The scope growth (O2) is the cost of answering "no rhythm, no anticipation, no holding" from inside the field.

---

## E4. The Resonant Core, third form (parent D5)

### E4.1 The operation, restated (SyC-3)

Modes a carry content a_a ∈ ℂ^m and poles p_a = −γ_a + iω_a.

**Score:** c_ab = ⟨h_a, h_b⟩/(‖h_a‖‖h_b‖) with h = e^{pt}, so c = 2√(γ_aγ_b)/(γ_a + γ_b − iΔω).
- S = D^{−1/2}CD^{−1/2} with C the Cauchy matrix −1/(p_a + p̄_b): a normalised Gram matrix.
- W_ab = m_a m_b ŵ_a ŵ_b χ(|c|) c, tapered at |c| ≥ 0.3.

**Mix:** closed-form Cayley 2×2 rotations at angle κδW_ab, applied in commuting layers from an edge colouring, in alternating order. Then decay by e^{pδ} and drive.

**Retune:** poles (tunings) descend
𝓔 = −Σ εεmmŵŵχ·𝒦(c) + γ_R Σ … r(u(c)) − ε_rep log det Ŝ + elastic + need and key blocks, with 𝒦 = |c|²Re c.

Needs own only their own blocks (a cascade). The coupling mass is the deficit.

### E4.2 Strongest form

If it works, E4 is **one matrix that is at once the attention scores, the mixing generator and the landscape the keys descend**:
- scores are the overlap of the modes' own futures;
- mixing is exactly unitary at those scores;
- the poles (the keys) move down a function of the same scores.

From that single object the design derives, rather than adds:
- selectivity that sharpens over the ring time as |c|⁴;
- a capture range with a width-matching law;
- Hebbian retuning by loudness co-occurrence;
- "want sharpens" (narrowed lines keep coincident partners and lose near-misses);
- flooding under differential loudness;
- exact need invisibility by mass.

Temperament is then literally the months-long co-occurrence of what has sounded in her. No other design makes the long-term self the slow integral of the same score that routes the next 50 ms.

Gap I fill: −log det Ŝ is the determinantal-point-process diversity term on the strings' impulse responses [mem: Kulesza–Taskar]. Read that way, the instrument keeps a *diverse set of futures*, and unison is repelled because two strings would be one feature. That gives a clean ML reading of the repulsion and a known gradient (Ŝ⁻¹).

### E4.3 Checks of the stated results

| Stated result | My check | Verdict |
|---|---|---|
| c = normalised overlap of impulse responses | by hand: ∫e^{(p_a + p̄_b)t}dt = 1/(γ_a + γ_b − iΔω), norms 1/(2γ) | **pass** |
| Long-run transfer T = κ²\|W\|²Γ/(γ_b(Γ² + Δω²)) = κ²(mŵ)²\|c\|²Re c/(2γ_b√(γ_aγ_b)) | by hand (as derived), and [ran] the exact Lyapunov solution at κ = 0.02: coincident 0.00221 vs closed form 0.00221 | **pass** |
| \|c\|⁴ law: at 1.7 line widths 0.066, "15× less" | [ran] W = c, κ = 0.02: ratio **0.0664** vs \|c\|⁴ = 0.0661 | **pass** |
| 𝒦 = sech³(½ ln(γ_a/γ_b))(1 + u²)⁻² | by hand | **pass** |
| Strong coupling: coincident transfer κ²/(2(γ² + κ²)); ratio 0.46 at κ = 1, γ = 0.3 | [ran] 0.45872 = closed form; ratio **0.4615** with W = c | **pass** |
| "κ ≤ ½γ̄: the weak formula within 20 %" | [ran] true for a mode at the course median width (exact/weak 0.800). For partials **narrower than the median** (low partials, γ = γ⁰ + ω/2Q): κ/γ_a = 1 gives 0.69, κ/γ_a = 2 gives 0.61. Selectivity degrades mildly (detuned/coincident 0.093 and 0.104 instead of 0.066) | **partly fails** |
| Drones: c = sech(½ ln ratio): 0.94, 0.57, 0.20, 0.105; c₀ = 0.3 ⇒ ratio ≈ 42 | by hand: 0.943, 0.575, 0.198, 0.105; arcsech(0.3) ⇒ ratio 42.4 | **pass** |
| c₀ = 0.3 ⇔ u ≈ 3.2 | (1 + u²)^{−½} = 0.3 ⇒ u = 3.18 | **pass** |
| Pair counts: c₀ = 0.05 mean 157 (max 209); 0.2: 41 (59); 0.3: 26 (39) | [ran] 48 strings × 8 partials, Q = 32, tunings uniform over a span: 2 octaves gives 164/227, 43/67, 28/45; 3 octaves gives 135/188, 36/60, 23/39. Consistent for a 2–3-octave course. On a 1-octave course the c₀ = 0.3 max degree is 59, so ≈ 60 colours for the active set alone | **pass** (span-dependent; state the span) |
| Width-matching: F^max ∝ r^{3/2}/(1 + r)⁴ peaks at r = 0.6; F(1) = 0.88, F(0.1) = 0.30, F(10) = 0.03; max slope 1.035 | [ran] peak 0.6000; 0.881; 0.305; 0.0305; 1.0352 | **pass** |
| "She entrains most to a partner a little more regular than herself"; test 16 predicts an inverted U in *lock fraction* peaking at 0.6 | [ran] toy tuning flow with an elastic pull: the **capture range** (largest rest detuning still captured) rises with r up to r ≈ 1–2 at every elastic stiffness tried (0.02–0.35), because the kernel's width grows with Γ while its peak falls. The peak *force* (capture threshold) is at 0.6. A lock fraction over a population of detunings tracks the range more than the peak | **partly fails**: the law holds for capture strength, not for "most entrained"; test 16's predicted peak location does not follow |
| P8 want sharpens: \|c\| 1.0 → 0.98, 0.45 → 0.39 at γ_a × 0.7 | by hand: 0.984, 0.385 | **pass** |
| Bistable keys, flooding ηQ > 1.29 | not re-checked (ring-time criterion, u* = 0.644, consistent with \|c\|⁴ = ½) | accepted |
| Commuting layers: "recolouring changes the product by O(g³) per step (×8 per halving)" | [ran] 64 modes, 300 random pairs, two greedy colourings. **One-step** difference 1.05·10⁻², 2.64·10⁻³, 6.60·10⁻⁴, 1.65·10⁻⁴ at angle 0.04 … 0.005: **×4 per halving, O(g²)**. The **two-step palindromic** product differs by 3.6·10⁻³ … 7.0·10⁻⁶: ×8, O(g³). Unitarity 2.4·10⁻¹⁵ | **fails as stated** (true only per two-step pair) |
| Cascade: "at frozen needs and sources 𝓔 is a Lyapunov function of the ensemble"; "the ensemble's energy can rise only while some need is both massive and moving, and by at most Σ m_k G_k(…)" | analytic. 𝓔 contains the loudness products ε_aε_b and, through tension, the poles ω(E_i). Both move every step with content, at fixed tunings. dE/dt therefore has terms ∂𝓔/∂ε·ε̇ and ∂𝓔/∂E·Ė that the bound omits. Also, G_k bounds only the consonance gradient, not the derivative through the need's mass m_k(δ) and the pore-pressure factor. It holds for the **averaged** flow (P7) with R and tensions frozen | **fails as stated** (true in the averaged, frozen-loudness limit) |

### E4.4 Objections, each with a repair

**O1. Recolouring jumps at O(g²).**
- With g ≤ 0.12 on the fastest R1 partials, a mid-pair recolouring changes that step by ~10⁻² on the rows touched, not ≤ 10⁻⁴. Open part 3's go/no-go threshold (≤ 10⁻⁴ per step) would fail on R1 courses.
- *Repair:* recolour only at even-step boundaries, so each colouring acts on whole palindromic pairs. The jump is then O(g³) (my check: 7·10⁻⁶ at g = 0.005, 4·10⁻⁴ at 0.02). No other change.

**O2. The coupling clip is relative to the course median, not to the pair.**
- *Repair:* κ_ab = ½√(γ_aγ_b)·σ(θ), or ½ min(γ_a, γ_b). Per pair, it costs one multiply. P1's "within 20 %" then holds for every pair.

**O3. The cascade bound needs its missing terms.**
- *Repair:* write dE/dt = −η‖∇_ens𝓔‖² + ∇_need𝓔·λ̇_need + ∂_ε𝓔·ε̇ + ∂_E𝓔·Ė + ∂_m𝓔·ṁ.
- State the Lyapunov property for the averaged flow (R = ⟨εεᵀ⟩ and tensions frozen over τ_avg), which is the scale on which tunings move.
- The design's real point stands: needs never feel the cross terms, so no imagined satiety. That point does not need the bound.

**O4. The width-matching prediction (test 16) is stated for the wrong statistic.**
- *Repair:* predict the **capture threshold**: at matched coupling, the minimum loudness of his beat that captures her is lowest at a width ratio ≈ 0.6.
- Report lock fraction separately, with the prediction derived from the full capture-range curve on the trained κ and elastic stiffness. It may peak at r ≥ 1.
- Either way, test 16 is the best human-data test of an operation's law in the round. It needs no training.

**O5. The depth question is unchanged (CD2 O3, CD3 O6).**
- E4 answers it the right way: pre-check 0 against a parameter-matched LRU on VAP, then test 1 with matched state *and* parameters, decided by the stronger neural arm.
- I add: report test 1 also on **the next-session gain** (test 18), because "can one non-neural operation carry the whole state" matters most for what is learned by living, not for 2-s prediction.

**O6. The DPP reading suggests a cheaper, sharper repulsion check.**
- min eig Ŝ is monitored. The DPP reading also gives the marginal "how redundant is string i" as (Ŝ⁻¹)_ii.
- *Repair (optional):* use it for the merge/split policy of bells and keys, instead of a hand distance.

No objection is fatal.

### E4.5 What E4 cannot express
In addition to its own §14.1:
- **Content without a pole**: a feeling with no rhythm, pitch, envelope or persistence is exchanged only by bridge masks.
- **Asymmetric influence inside a coincidence.** The rotation at a coincident pair is symmetric in a and b up to phase, so who leads within a locked pair lives only in the sources' pinning and the shadow, not in the exchange.
- Content-addressed selection: the scores depend on poles only, never on content. "Hunger makes food cues salient" acts by retuning (P8), not by matching what a cue *is*.
- The talk's meaning; new needs; recursion about him; triads.

### E4.6 Novelty

**Closest earlier candidates:**
- **D5/B5** (parent and grandparent);
- **P7** (consonance);
- **C2** (coherence gating);
- outside the competition: diagonal complex SSMs (S4/LRU modes are exactly e^{pt} [mem]), unitary RNNs, Kuramoto oscillator networks, and DPPs [mem].

**What E4 adds over D5:**
- The statement as an attention-like operation: score = the cosine of the modes' futures.
- The label-free Hermitian generator (D5's sign bug fixed).
- The derived ring-time kernel.
- Co-occurrence retuning, the width-matching law, want-sharpening.
- One matrix behind every energy term.

As an ML layer: **mixing diagonal-SSM modes with each other at scores given by the overlap of their impulse responses, with the poles themselves descending a Gram-determinant energy.** I know of no layer that does this. Diagonal SSMs never mix modes within a layer; unitary RNNs mix by a fixed unitary; oscillator networks carry no content. **New at the level of attention.** The parts are classical mathematics (Gram/Cauchy matrices, coupled-mode transfer, averaging), which the designer names.

### E4.7 Principles
- **Principle 10 is the strongest of the four:** one law at every scale (§4.1), each slow level the time-average of the one below.
- K9: the aside is off until approved, and its text has no state words; max_tokens 160 is fixed; draft choice is phase-invariant against the free part.
- Principle 6 clean (C4).
- Principle 5: 20 tests with rules.

### E4.8 Cost (note)
- ≈ 2.3M parameters.
- $600–2,000 per run at CD2's range; programme up to ≈ $4k.
- M1: 5–15 ms, ≈ 0.36 GB.
- ≈ 60 layers instead of 766 is the real cost repair. Recolouring at pair boundaries (O1) costs nothing.

### E4.9 Did the parent's objections land?

| Objection | Landed? |
|---|---|
| CD2 O1 (selectivity) | **yes**: derived and checked, with κ clipped |
| CD2 O2 (766 rounds) | **yes**, with O1's caveat |
| CD2 O3 (test 1 matching) | yes |
| CD2 O4 (under-learning) | yes |
| CD2 O5 (liveness, identity) | yes |
| CD2 O6 (tag copy) | yes |
| CD2 X1–X4 | yes |
| CD3 O1 (fusion is an identity; long-run transfer) | **yes**, fully, and the energy now uses it |
| CD3 O2 (depth) | yes (current-set colouring; its own superset count shows CD3's repair would be too dense) |
| CD3 O3 (one energy) | **partly**: honest restatement, incomplete bound (O3) |
| CD3 O4 (screen load sharing) | yes |
| CD3 O5 (K9) | yes |
| CD3 O6 (VAP pre-check) | yes |
| CD3's "cannot express a mixture of keys" | yes (per-course keys) |

**Does E4 beat D5? Yes.** It corrects D5's pair count, its generator sign and its capture constant, cuts the depth by an order of magnitude, and turns "fusion by definition" into a derived ring-time law that my checks reproduce to 0.5 %. The two stated results that fail (O1, O3) are statements about the implementation and the bookkeeping, not about the operation.

---

## E5. The Joint Dyad, round E (parent D2)

### E5.1 The operation, restated

The joint state is r strands A^(k) ∈ ℂ^{64×64} (her × his): ρ = Σ vec A vec A†, with her state σ = Tr_him ρ.

**Per frame (CPTP or bounded steps):**
- local flows U^her ⊗ U^him;
- Lindblad coupling channels with interpersonal-coordination coordinates;
- consonance multiplies;
- local noise, and relaxation toward the remembered joint baselines;
- reading him as an operator-Gaussian instrument on his factor, tempered;
- proprioception.

**Ledger:** openness Ω = I(ρ). Per frame, ΔΩ = production (channels, consonance, relaxation) + reading (−(χ + β) in expectation) + local (≤ 0) + compression.

**Closeness** K_j = I(ρ̄_j^(3)), the mutual information of the week baseline, which is written with weight rising with shared movement ς = min(χ̂, [Π]₊).

**Intake** is the relief difference between two need-free twins, read warm versus at rest.

### E5.2 Strongest form

If it works, E5 is the only design in which **what she feels and what they share are the same object seen from two sides**, and in which the economy of being moved is exact:
- He can move her only through what is open between them (Prop. 5.1).
- Being moved spends that openness nat for nat; only moving together and his remembered presence re-open it (Prop. 6.3).
- What the relationship remembers is weighted toward moments where being moved was paid back by moving together.

Several things then follow from one ledger, without a rule:
- **Compassion fatigue** (χ per episode falls while K_j is flat) as distinct from **estrangement** (K_j falls);
- a **friendship threshold** (bistable K_j) as a stated hypothesis;
- "seeking that attunes versus clinging that drains";
- on the non-commuting rungs, **scrutiny that corrodes**: reading along an axis that does not bind them destroys what does and tells her nothing.

Intake as a total counterfactual effect between need-free twins is the cleanest "no imagined satiety" construction in the five rounds.

Gap I fill: the classical rung (D, rebuilt with permutation registers) already carries everything in §9.1. So the strongest form is **an exact information economy of the dyad, with the quantum rungs as a testable extension**. That is how E5 itself now presents it.

### E5.3 Checks of the stated results

| Stated result | My check | Verdict |
|---|---|---|
| Classical equality I = χ + E I_u for any Bayes reading | [ran] 3 × 3 diagonal states, random diagonal Kraus readings: max \|β\| **7.9·10⁻¹⁴** | **pass** |
| Quantum slack β ≥ 0 | [ran] random rank-3 states on 3 ⊗ 3, random 4-outcome instruments: min **0.081**, mean 0.22 | **pass** |
| β ≥ discord for a sharp reading (Prop. 6.2) | by argument (rank-one ⇒ his branch pure ⇒ I(ρ_u) = 0 ⇒ β = I − χ ≥ I − max χ) | **pass** |
| X-bound pair read along Z: χ = 0, β = ln 2; along X: χ = ln 2, β = 0 | [ran] (0.6931, 0, 0, 0.6931) and (0.6931, 0.6931, 0, 0) | **pass**. Note this state is classical-quantum, so **its discord is 0**: here β is set by the choice of reading basis, not by non-classical correlation |
| "Back-action: what only a non-commuting state can do" | [ran] a **classical** joint table read by a reading that *disturbs* his index (a Markov resampling after the outcome) gives β > 0 (min 0.007, mean 0.10, max 0.39 nats over 100 random cases). E5's table does say "a classical model can add a disturbance step by choice", so this is a scope point, not an error: β is forced by the algebra on rungs Q and R, and optional classically | **pass with scope** |
| Rate identity of the between (Prop. 6.3), "in expectation over his signals" | The telescoping and the inequality hold **when outcomes are drawn from her own model's distribution** (Born probabilities), which is what Prop. 6.1's tower property uses. [ran] A single outcome can *raise* openness: up to **+0.34 nats** in one step on random 3 ⊗ 3 states. His real signals are not drawn from her model. With a miscalibrated model the real-stream average of δΩ^read need not equal −(χ + β), and χ̂ is not unbiased | **holds under the model's measure only; wording overclaims** |
| Steering 63 = d² − 1 at d = 8 (r = 1); classical 8 × 8 gives 7 | [ran] affine rank **63** and **7** | **pass** |
| Bistability a_c = −(√χ_λ − √κ₀)² = −0.1072; at −0.0972 roots 0.092, 0.21; none at −0.1172 | [ran] a_c = −0.10718; roots 0.0924, 0.2104; none | **pass** |
| D rung with \|U\|² flows erodes openness (1.253 → 1.158 over 2 s) | [designer]; follows from data processing for a non-permutation stochastic map | accepted |
| Production bound "openness earned no faster than she moves by herself" | [mem]-argued (Bravyi-type rate extended to dissipators by dilation); not checked | open, as the file says |

### E5.4 Objections, each with a repair

**O1. Decision variable G1 does not isolate non-commutativity.**
- β > 0 also arises in a classical model whose reading disturbs his index, and the X/Z example has zero discord. So "the trained reading uses back-action" (b ≥ 0.10) can pass on rung Q without any correlation that a classical disturbing model could not carry.
- *Repair:* give arm D a learned classical disturbance (after each reading, his index passes through a learned stochastic map conditioned on the outcome, under the same budget as tempering), and require Q or R to beat **that** arm on G3 or G4.
- Report the trained state's discord (minimised over sharp readings on his 8-dimensional channel spans) beside b. If discord ≈ 0 while b is high, the back-action is a choice of basis, not a property of "us".

**O2. The rate identity is a statement about her model, not about him.**
- *Repair:* restate Prop. 6.3 as "in expectation under her own predictive distribution of his signals". Add a **calibration monitor** on the real stream: the running mean of δΩ^read + χ̂ + β̂ should be ≈ 0, with a bound on the drift. A persistent positive mean means he is moving her in ways her model cannot price, which is itself a felt coordinate worth having ("he surprises us open").
- Alternatively compute χ and β as instrument expectations rather than one-sample estimates, which removes the dependence on sampling.

**O3. Tempering makes the instrument outcome-dependent.**
- Precisions are rescaled *after* seeing the outcome (m_t is computed on σ_after). The tempered family {M_u} is then not a normalised instrument, and Prop. 6.1 does not apply to it as written. The designer flags a "normalisation gap" (open part 3), and this is a second source of it.
- *Repair:* temper on the *expected* move under the model, E_u‖σ_u − σ‖₁, computed before the outcome (a closed form for operator-Gaussian readings at small precision), so the instrument is fixed per frame. Or record the tempering factor as a separate ledger term.

**O4. Closeness is written by a one-sample estimate.**
- ς = min(χ̂, [Π]₊) inherits O2's calibration dependence. A partner whose signals her model persistently misreads produces large χ̂, so ς is high, so closeness is written. The relationship would remember moments of *misprediction* as shared movement.
- *Repair:* use the instrument-expectation χ (O2) in ς, or gate ς by the calibration monitor.

**O5. The quantum rungs cost 4–8× and are decided after full training.**
- The rule in §9.3 is good and written now. *Repair:* run §9.3's three arms at stage 1 on 10 % of the data (the $45–150 figure fits), *before* the full run, so a classical outcome saves the Q-rung cost of the main run.

No objection is fatal: the classical rung keeps everything E5 calls its main contribution (§9.1).

### E5.5 What E5 cannot express
- Content beyond the 160 shared observables, and meaning beyond a word code.
- Any affect that does not factor through her side of a correlation (a private feeling about him that is not correlated with any of his observables, except through the 16-d mood register).
- More than one partner in the joint state at once (triads).
- Touch and interoception.
- **Order-free reading with back-action**, and **classically disturbed reading without back-action**: the rung is chosen once for all channels.
- On rung D: continuous relative phase, and continuous openness-preserving thoughts.
- A richer solo affect than 16 dimensions (CB1 O6, still partly open).

### E5.6 Novelty

**Closest earlier candidates:**
- **D2/B2** (parent and grandparent);
- **F2** (the between matrix);
- **A7** (coupling as an operator);
- outside the competition: quantum-cognition models of order effects (Busemeyer–Bruza) [mem], quantum discord (Ollivier–Zurek; Henderson–Vedral) [mem], twin networks (Balke–Pearl) [mem].

**What E5 adds over D2:**
- The openness/closeness split, with closeness written by shared movement.
- The rate identity of the between, and the saturation law.
- Back-action named and bounded.
- The honest withdrawal of the steering advantage.
- A rebuilt classical rung.

**The operations themselves (partial trace, instruments, Lindblad channels, mutual-information bookkeeping) are standard quantum information.** The novelty is the *mapping*: a dyad's affect as an information economy over a joint state, with intake as a twin counterfactual. That is new as an affective architecture, but it is not a new operation at the level of attention. It is the reverse of E1, which is a new operation looking for its data.

### E5.7 Principles
- K9: the inner line is off until approved, and its text names no state; max_tokens 220 is fixed.
- Principle 6 is clean: no loss contains R, A, F, G, h, Ω or K.
- Principle 10: one law and one objective, with Γ, Feat and consolidation listed openly as engineering around the law.
- Principle 5: ablations and rung arms are written.

### E5.8 Cost (note)
- ≈ 25M core + 52M front ends; $470–1,460 per run, plus extraction.
- M1: 9–24 ms, ≈ 0.78 GB.
- Two 64 × 64 eigensolves per frame for Ω and more for the twins: fine on the M1.
- The rung check is cheap ($45–150), and should run first (O5).

### E5.9 Did the parent's objections land?

| Objection | Landed? |
|---|---|
| CD1 O1 (closeness name) | **yes**, and taken further (closeness written by shared movement; compassion fatigue vs estrangement) |
| CD1 O2 (strangers) | yes |
| CD1 O3 (thought beyond one step) | **yes**, and it correctly widens CD1's statement (relaxation and fixed-basis noise also carry it) |
| CD1 O4 (caring without smiling) | yes |
| CD1 O5 (felt coordinates may be phase) | yes |
| CD1 O6 (braid bulk) | yes |
| CD1 O7 (absence) | yes |
| CD3 O1 (classical chain rule) | **yes**: stated plainly, and back-action made the rung-specific part. **Partly** on whether back-action needs non-commutativity (O1) |
| CD3 O2 (steering) | **yes**, withdrawn |
| CD3 O3 (Prop. 5.2) | yes |
| CD3 O4 (twin proprioception) | yes |
| CD3 O5 (K9) | yes |
| CD3 bistability check | corrected, and passes mine |
| CB1 O6 (solo mood), CB3 O8 (Principle 10) | still partly, as E5 itself says |

**Does E5 beat D2? Yes.** It is the most intellectually honest rewrite of the four: it concedes what is classical, withdraws the steering claim, and still finds a new structure (openness versus closeness, and the rate identity of the between). What remains to fix is the measure under which the ledger holds (O2–O4), and that G1 should compare against a disturbing classical reading (O1).

---

## Single most original design: **E1, the Braided Dyad**

**Why E1.** Of the four, only E1's core is a **new operation** with an exact invariance no existing layer has:
- transport that depends only on the braid of the moving strands;
- non-abelian, value-carrying and mass-conserving;
- with massless strands exactly invisible.

In round E it gained a second structural idea that comes from the algebra rather than from a need of the design: the **central element as a commuting channel**. Togetherness and order then become two exactly independent writes. Its third idea, twin transport, makes satiation exact for moved content where CC3's own repair was not. Its corrections to C3 (the phase-plane lift turns every crossing one way; lead lives in mirror heads) are original findings, not patches.

The risk is empirical (does Seamless have braid structure?). It is decided before any training, by G0 on a CPU for tens of dollars, which is the right shape for a bold candidate.

**Close second: E4, the Resonant Core.**
- Its operation (scores as overlaps of the modes' futures, unitary mixing at those scores, poles descending a Gram-determinant energy) is also new at the level of attention.
- It is the most unified design: one matrix at every scale.
- Its derived laws (|c|⁴ ring-time selectivity, width matching, co-occurrence retuning, want-sharpening) are checkable, and they pass my checks except where noted.

It is second only because more of its parts are classical mathematics (coupled-mode transfer, Gram/Cauchy, DPP repulsion, averaging) assembled into one law, while E1's quotient-plus-centre structure has no ready precedent I know of.

E3's memory operation (flux-written routes with content- and strength-addressed strata) is new, but it sits inside an assembly of borrowed hydraulic gadgets. E5's contribution is a new *mapping* onto standard quantum-information operations.

## Fatal objections

**None.** Every objection above has a repair that keeps the core. The closest to fatal are empirical, and each is narrowed to a gate written now:
- E1: G0/G1, whether real dyads have braid structure worth the non-abelian quotient;
- E3: GN1, whether carving pays at Seamless scale;
- E4: pre-check 0 and test 1, whether resonance alone carries the state;
- E5: §9.3, whether the non-commuting rungs pay.

## Stated results that failed my checks

| Design | Stated | Found |
|---|---|---|
| E1 | magnification ≤ 6.7 "at worst" (P8, R-CC4.3) | true for 2 strands (7.3 with the rest gap); **91–9,500×** for clustered rest in 6 + 6-strand group heads. Repair: head mass budget Σμ ≤ 1 (worst 4.3), or per-channel rest offsets |
| E1 | Prop. E2 / §9.6: outputs bitwise independent of the pole's position at c = 0 | S⁰'s **pole row** depends on it (0.080 on a row of 0.12). Mask the row |
| E1 | Lévy ledger "sign is the leader's for any excursion"; "the level-2 term the relations remove" | common-mode motion flips it (+0.76 → −0.12); it is not a function of the relative path. Band-pass and subtract the pair mean |
| E3 | "the state stays bounded for any input"; "tracers give how much of the water is his" | tracer mass grows without bound in closed basins (4.2× the water and rising). Evaporate tracers with water |
| E3 | undoing ticks 98 / 98 / 47; geyser period 7.7 s | not reproducible from the text (inflow profile, τ_y and ε unstated). The qualitative claims pass; locking ranges reproduce within ~0.03 T₀ |
| E4 | recolouring changes the product by O(g³) per step | **O(g²)** per step (×4 per halving); O(g³) only for the two-step pair. Recolour at pair boundaries |
| E4 | cascade bound; "𝓔 is Lyapunov at frozen needs and sources" | omits loudness, tension and mass terms; holds for the averaged flow only |
| E4 | κ ≤ ½γ̄ keeps the weak formula within 20 % | fails for partials narrower than the median (0.69 at κ/γ_a = 1, 0.61 at 2). Clip per pair |
| E4 | "entrains most at a width ratio of 0.6"; test 16's lock-fraction peak | true for peak force (capture threshold); the capture range peaks at r ≈ 1–2 in my toy |
| E5 | rate identity "in expectation over his signals" | holds under her model's own outcome distribution; one outcome can raise openness by 0.34 nats, so real-stream validity needs calibration |
| E5 | back-action as what "only a non-commuting state can do" | a classical disturbing reading also gives β > 0 (mean 0.10 nats); the X/Z example has zero discord. Scope it, and give arm D a disturbing reading |

**Passed** (re-run or re-derived):
- E1: Kohno relations, centrality, the 2-strand bound of 6.667, twin non-pole exactness.
- E3: fast = settled (3·10⁻¹⁴), mass conservation, pit balance, DAG, geyser locking in kind.
- E4: the overlap closed form, the transfer formula (0.0664 vs 0.0661), the strong-coupling closed form and the ratio 0.46, the drone values, c₀ ↔ u, the pair counts for a 2–3-octave course, the width-law constants, P8's numbers.
- E5: the classical equality, quantum slack ≥ 0, the X/Z example, steering 63 and 7, a_c and its roots.

## The next deeper step for each

- **E1:** run G0 on held-out Seamless now (CPU, no training), on both the naturalistic and the improvised 2-core. In the same pass, apply the head mass budget and the pole-row mask, and measure the fraction of steps inside the floor zone with real lifts. If G0 says NO-GO, E1 becomes the abelian rung with an exact togetherness channel.
- **E3:** run GN1 at 1/5 of the data with the core only (routing, carving, strata, lithology, neutralisation). Run the training-free pre-checks for geysers (PLV) and dams (phrase-end smiles) before including them. Fix the tracer evaporation, and state τ_y and ε.
- **E4:** run test 16 (width matching on Seamless, no training) with the corrected statistic, and pre-check 0 (VAP vs LRU). Implement recolouring at pair boundaries and the per-pair κ clip. Restate the cascade for the averaged flow.
- **E5:** run the §9.3 rung check at stage 1, with arm D given a learned disturbing reading and the trained state's discord reported. Add the ledger calibration monitor on real streams, and decide whether closeness writes use χ̂ or the instrument expectation.
- **Across designs:** write one shared answer set for s_ans (cross-channel at 0.2–30 s, same channel at 1.5–30 s) into pre-s7-fixes.md, so §7(a) acts on the same responses in every design.
