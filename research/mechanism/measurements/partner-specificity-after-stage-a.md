# Partner-specificity: what stage A part 1 changes (amendment to version 4.1, 2026-11-30)

The Mac's stage A, part 1 (results/partner-specificity-source.md, 10:22Z; outcome-blind counts only) shows that **the naturalistic partner graph is almost a set of separate pairs:**
- 428 familiar and 91 stranger train people with thinned units;
- 60 and 22 of them with ≥ 2 partners;
- per-stratum 2-cores of (6 people, 6 dyads) and (0, 0), and no 3-core at all;
- test essentially empty, as expected.

Version 4.1's primary design, the SRM on the 2-core, separates the listener's own consistency from her consistency with *this* partner. It needs people who meet several partners. Naturalistic Seamless, after the person-disjoint split, has very few. That design cannot decide anything in naturalistic pairs. Its sealed undecidable floor would fire. Before that is accepted, three things:

## 1. Counts still needed (outcome-blind; stage A part 2)

- **The 2-core as version 4.1 defines it:** over the naturalistic graph with both strata together, people keeping ≥ 2 naturalistic partners of either stratum. Part 1 counted per stratum, which was version 4's definition. With 36 people in both strata it may be larger than 6, though still small.
- **The improvised partner graph:** people, dyads, units, people with ≥ 2 and ≥ 3 partners, and the 2-core and 3-core. Actors meet many partners, so this is likely the only connected graph.
- **Prompt recurrence.** The prompt is the `I<interaction>` part of each file id: the prompt hash, `prompt_hash` in interactions.csv (research/seamless-interaction.md, "Session structure"). Count:
  - recurrence within sessions;
  - across sessions with different partners;
  - the share of S pair-pairs with a different prompt (expected ≈ 1).
- **The remaining stage-A items** of the hand-off: the timing run and the val units.

## 2. A readout that needs no graph: the within-session upper bound UB

**Definition.** For each naturalistic listener with thinned units in ≥ 2 interactions of a session:
- UB = C_S − C_N, by the binned pair-pair estimator;
- S and N are both different-prompt and matched on the same position decile, per stratum.

Its expectation is σ²_actor + σ²_partner + σ²_dyad + σ²_day, the listener's day state (plus the covariances that enter a same-listener, same-speaker pair). It is an **upper bound on σ²_dyad**: on partner specificity together with everything it is confounded with in one-partner data.

**Why it can decide something.** UB needs no partner graph, only ≥ 2 interactions of the same pair. The Mac counted 97.8 % matched-S yield, and 18,683 thinned naturalistic train units over about 320 dyads. A **null** on UB is therefore conclusive for partner specificity, at this grain, in naturalistic pairs:
- if her silent-listening response change is not even consistent across one session with one partner, it cannot be specific to that partner.

A **positive** UB says nothing about the partner. It could be her, him or her day.

**SRM form** (cross-check). One random dyad-session effect, plus dyad × interaction and residual, fitted on the same units. σ²_ds is UB's model-based estimate.

**For latency.** The per-listener rank transform of version 4.1 removes the whole dyad level when a listener has one partner. So the UB form of L uses a **per-stratum** rank transform instead: UB_L = C_S − C_N on per-stratum ranked signed gaps, censored at the top rank as before.

**Gate G2u.** Calibration exactly as G2a:
- planted into a parametric null with σ²_ds = 0, simulated on the real design;
- grid {0, 0.0025, 0.005, 0.01, 0.02};
- MDE80 written.

A UB null is reported only where MDE80 ≤ 0.005. Under WT it is labelled "null under WT".

**Sealed rows (added to spec §6, per naturalistic stratum):**

| Id | Readout | Pass | Null | Otherwise |
|---|---|---|---|---|
| **UB** | C_S − C_N, mean over the 6 groups | – (a positive is reported as "within-session consistency: listener, partner, dyad or day, not separable here") | upper bound < 0.005 where G2u's MDE80 ≤ 0.005: **no partner-specific silent-listening response change at this grain in naturalistic pairs**, and none of the confounded terms either | inconclusive |
| **UB_L** | the same on per-stratum ranked latencies | – (positive: "dyad-session timing consistency, not separable") | upper bound < 0.005, with G2u on latency | inconclusive |

**The cloud session's predicted values:**
- UB positive in both strata. The actor's own consistency and her day state are likely, and G1 is expected to pass.
- So the naturalistic face result is most likely "consistency exists, partner not separable".
- UB_L positive.

## 3. Where the partner question can still be decided

**Naturalistic SRM on the combined 2-core** (§1). Run as sealed if the count allows. Otherwise it is undecidable by the sealed floor, stated before any readout.

**Improvised actors.** Version 4.1 makes them a replication only, because their scenarios set a partner's attitude per interaction (critique 2, Finding 12). Their graph is likely the only connected one. So:
- **The improvised SRM is promoted to a decision for actors,** labelled **"actors in scenarios"**. Q1a, Q1b, Q3 and L are decided there, with all of version 4.1's gates.
- **SC** (77 repeat pairs on train so far) says how much of the improvised dyad variance persists across sessions. Scenario-driven attitudes would not persist across sessions with new scenarios.
- **The design consequence of any improvised pass** is capped. It says that partner-specific response is measurable in people who meet many partners under scripted attitudes. It does not say that naturalistic listeners form it.

**The honest summary for open problem 2.** In naturalistic Seamless after the split, a listener's specificity to *this* partner cannot be separated from her own consistency, his consistency and her day. The measurement can still:
- rule it out, if UB is null;
- measure it in actors.

The lab literature and living tests remain the route for naturalistic formation, as the spec's §7 already said for the stranger null.

## 4. What changes in the hand-off

| Item | Change |
|---|---|
| stage A | add §1's counts |
| seal (B) | add UB, UB_L and G2u (§2); the improvised promotion (§3) |
| gates (C) | add G2u |
| readouts (D) | UB and UB_L per naturalistic stratum; the improvised SRM as a decision for actors |
| unchanged | everything else in version 4.1, including the per-stratum undecidable floor for the naturalistic SRM |

This amendment goes to an independent spot-check before the Mac seals anything. Nothing is sealed before Q41 is answered in any case.
