# Partner-specificity: what stage A part 1 changes (amendment to version 4.1, version 2, 2026-11-30)

Version 1 of this amendment was spot-checked independently: "ready after fixes". Version 2 applies all of them (§6). The spec itself moves to version 4.2, which corrects the head/gaze transform (§2a below). **This amendment is binding where it differs from the spec.**

## Why

The Mac's stage A, part 1 (results/partner-specificity-source.md, 10:22Z; outcome-blind counts only) shows that **the naturalistic partner graph is almost a set of separate pairs**. On the train side:
- 428 familiar and 91 stranger people have thinned units;
- of these, 60 and 22 have ≥ 2 partners;
- the per-stratum 2-cores are (6 people, 6 dyads) and (0, 0);
- there is no 3-core.

The test side is essentially empty.

Version 4.1's primary design, the SRM on the 2-core, separates the listener's own consistency from her consistency with *this* partner. That needs people who meet several partners. Naturalistic Seamless, after the person-disjoint split, has very few, so the sealed undecidable floor will very likely fire for the naturalistic SRM.

## 1. Counts still needed (outcome-blind; stage A part 2)

**Partner graphs:**
- The **2-core as version 4.1 defines it**: over the naturalistic graph, both strata together, keeping people with ≥ 2 naturalistic partners of either stratum. Part 1 counted per stratum.
- The **improvised partner graph**: people, dyads, units, people with ≥ 2 and ≥ 3 partners, and the 2-core and 3-core.
- **Connected components on train**, per stratum. These decide the bootstrap rule.
- People in both naturalistic and improvised sessions.

**Prompts.** The prompt is the `I<interaction>` part of each file id: `prompt_hash` in interactions.csv (research/seamless-interaction.md, "Session structure"). Count:
- recurrence within sessions;
- recurrence across sessions with different partners;
- the share of S pair-pairs with a different prompt.

**UB's real sample, per naturalistic stratum:**
- decile-matched, different-prompt S pair-pairs;
- listener-sessions with ≥ 2 such interactions;
- person-disjoint, same-stratum, different-session N pair-pairs, decile-matched and different-prompt;
- sessions as bootstrap clusters.

**The transform set:**
- units per listener-interaction before and after thinning;
- the share of listener-interactions with 1 unit;
- whether the AU frame transform runs on all units or on thinned ones. It runs on **all frames of the listener-interaction**: the transform is per frame, so thinning does not enter.

**Laughs:** the onsets of **either** person within ±2 s of the window. Part 1 counted the listener's only, and the required exclusion uses both.

**Latency, per stratum:**
- the censored share (no reply within 5 s);
- latency units per listener-session.

**Improvised:**
- sessions with an actor on one side or both, if identifiable;
- units and sessions per repeat pair, for SC's power.

**Left from the hand-off's §8 (A):**
- transcript bleed;
- yields by stratum;
- familiar partners per familiar person;
- the timing run of the estimators and one G2 replicate;
- the val units for the key projections.

## 2. A readout that needs no partner graph: the within-session upper bound UB

### 2a. A correction the spec needed first (now in version 4.2 §4)

The head and gaze summaries were rank-normal transformed per listener-interaction.
- With a median of 2 units per interaction, that forces each interaction's mean to 0. Every component constant across an interaction (dyad, actor, day) is erased for those 3 of the 6 groups.
- With 1 unit, the summary is a constant 0.
- So half the 6-group mean was structurally blind, which could have produced a false null.

**Version 4.2** ranks those summaries **per stratum** over all units. The AU groups are unaffected: their transform is per frame, followed by window minus baseline. G2u (below) also has a variant that plants **before** the transform, to check this end to end.

### 2b. Definition

For each naturalistic listener with thinned units in ≥ 2 interactions of the same session:
- **Pair-pair form:** UB = C_S − C_N.
  - **S:** same listener and same speaker; different interactions of the session; different prompt hash; same position decile.
  - **N:** a listener and a speaker who are both different people from the S pair's listener and speaker, and different from each other's partner in that session, which excludes the reciprocal pair. Same stratum, a different session, different prompt hashes, same position decile.
- **Binned statistics** are keyed by **prompt hash**, not by a "prompt status" (a property of a pair, not of a unit).
- **SRM form (the decider):** a model with one random dyad-session effect, plus dyad × interaction and residual, on the same units, per stratum. σ²_ds is UB's estimate.
- **Pair-pair (cross-check):** with version 4.1's disagreement rule.
- **Intervals:** both bootstraps (pigeonhole and session); a bound counts only if it holds under both.

**What it contains.** σ²_ds is Var of the sum of:
- actor, partner and dyad effects;
- listener-day and speaker-day effects;
- session instrument effects (tracker, light, alignment);
- the assortative actor–partner covariance;
- listener-specific position profiles;
- shared P0\* error.

Each term is a variance or enters as one, so σ²_ds ≥ σ²_dyad in expectation. Terms missing from this list only make UB more conservative.

**What a null means, and how likely it is.**
- A UB null means *none* of these exceeds the bound. That includes the listener's own consistency, σ²_actor.
- G1's prior is that σ²_actor > 0, so a UB null is **unlikely**.
- The expected naturalistic result is therefore "within-session consistency exists; partner not separable".
- UB is kept because it is the only naturalistic readout that can rule partner specificity out at all. If it is null, it does so conclusively at this grain.

**Reachability** (estimates scaled from the spec's §5 table; to be replaced by part 2's counts):

| Stratum | SRM form | Pair-pair |
|---|---|---|
| familiar (~260 dyads, ~520 directed listener-sessions) | SE ≈ 0.0013, MDE80 ≈ 0.004: reachable | MDE80 ≈ 0.007: not reachable |
| stranger (60 dyads, 3,361 units) | MDE80 ≈ 0.008: inconclusive by design | MDE80 ≈ 0.017 |

The **undecidable floor** applies to UB as to Q1a: MDE80 > 0.01 means undecidable, declared at stage C.

### 2c. Gates for UB

**G2u**, as G2a:
- planted into a parametric null with σ²_ds = 0, simulated on the real design;
- grid {0, 0.0025, 0.005, 0.01, 0.02};
- MDE80 written;
- **plus one variant planted at the signal level, before the transform**, to check the transform does not erase it.

**G1u**, the instrument check for UB. The spec's G1 runs on a 2-core of about 6 people, so it cannot guard UB. Instead, the 2-core-free actor check: C_{same listener, different session} − C_N on the 36 people with both strata and the multi-partner people (part 2 counts them).
- If too few for an interval, UB has no instrument gate. That is stated, and **a UB null is then reported only together with G2u's signal-level plant recovering at 0.01**.

**G3u**, a placebo: S with the speaker relabelled to another same-stratum speaker in another session. This is C_{S\*} − C_N with S\* a same-listener pair from *different* sessions of *different* pairs, which exists only for multi-partner listeners. If too few, G3u is not run, and that is stated.

### 2d. UB_L (latency)

The per-listener rank transform removes the whole dyad level when a listener has one partner. UB_L therefore uses this order:
- rank-normal per stratum;
- residualise on P0\*'s inputs, without his concurrent face;
- standardise.

**Split into two sealed parts,** because the censored top-rank mass is likely large and would make the latency readout mostly a reply-*rate* readout:
- **UB_L,reply:** the reply indicator (a reply within 5 s or not);
- **UB_L,time:** the ranked signed gap among replies only.

**Positive reading:** "dyad-session timing consistency: listener, partner, pair, day, or **instrument**". Per-session WT alignment error (about 10 % of interactions are affected, per the dataset README) is a session artifact.

**G2u** is run on each part.

### 2e. Sealed rows (added to spec §6, per naturalistic stratum)

| Id | Readout | Pass | Null | Otherwise |
|---|---|---|---|---|
| **UB** | SRM σ²_ds, mean over the 6 groups (with 4.2's transform) | – (a positive is reported as "within-session consistency; partner not separable") | upper bound < 0.005, where G2u's MDE80 ≤ 0.005, under both bootstraps, gated by G1u or by the signal-level plant: **no partner-specific silent-listening response change at this grain in naturalistic pairs**. Labelled "null under WT" under WT | inconclusive; undecidable by the floor; "estimators disagree" |
| **UB_L,reply / UB_L,time** | the same on the two latency parts | – (positive: as §2d) | as UB | as UB |

**The cloud session's predicted values:**
- UB positive in both strata;
- UB_L,reply positive;
- UB_L,time positive.

## 3. Where the partner question can still be decided: improvised, scripted scenarios

Improvised sessions have at least one professional actor, so a listener may be a lay person. The label is therefore **"improvised, scripted scenarios"**, not "actors". Their graph is likely the only connected one.

**The improvised SRM is promoted from replication to a decision for that population.** Q1a, Q1b, Q3 and L are decided there with all of version 4.1's gates (G1, G2a, G2b, G2L) and **G3, extended to the improvised stratum** (partner labels permuted among improvised speakers across sessions).

**Capped in both directions:**
- **A pass** says partner-specific response is measurable in people meeting many partners under scripted attitudes. It does not say naturalistic listeners form it.
- **A null** may be scenario-driven. Per-interaction attitudes shift variance into dyad × interaction, which biases Rel_S toward 0 (critique 2, Finding 12).

**SC**, the cross-session share, uses the 77 repeat pairs on train so far. Attitudes set by scenario would not persist across sessions with new scenarios, so a high SC argues against the scenario reading.

**Test:** 2 repeat pairs; near empty, stated.

**Spec §7's "improvised contradicts naturalistic" row is replaced by:**

| Outcome | Meaning | Design consequence |
|---|---|---|
| Improvised Q1a passes, SC lower bound ≥ 0.5 | Partner-specific response persists across sessions in scripted improvisation | Partner specificity is a measurable human phenomenon where partners vary; per-partner offsets are a defensible design target, with the naturalistic gap stated |
| Improvised Q1a passes, SC low or undefined | Possibly scenario-set attitudes | No design claim |
| Improvised Q1a null (MDE80 ≤ 0.005) | No partner-specific response even with many partners; possibly scenario-masked | Weak evidence against per-partner face response; not conclusive |
| Improvised L passes | Partner-specific reply timing where partners vary | Per-partner timing in B_T has a human basis (scripted caveat) |
| Improvised Q1b passes, Q3 decided | Source of contingency, in scripted improvisation | As spec §7's Q3 rows, with the label |

**Budget.** G2u and a full improvised decision stratum are added to G2's compute. They fall within the spec's sealed shrink order, applied in the same order.

**Runner.** Its refusals cover UB, UB_L and the improvised rows: no readout before its gates are written.

## 4. The honest summary for open problem 2

In naturalistic Seamless after the split, a listener's specificity to *this* partner cannot be separated from her own consistency, his consistency, her day and the session's instrument. The measurement can rule it out only if even her own consistency is absent, which is unlikely. It can measure it in improvised, scripted sessions, capped as above. For naturalistic formation, the lab literature and living tests remain the route, as spec §7 already says.

## 5. What changes in the hand-off

| Stage | Change |
|---|---|
| A | add §1's counts |
| B (seal) | add UB, UB_L (two parts), G1u, G2u (with the signal-level variant), G3u, the improvised decision rows, G3 extended, and the budget |
| C (gates) | add G1u, G2u and G3u; G3 on improvised |
| D (readouts) | UB and UB_L per naturalistic stratum; the improvised SRM as a decision for "improvised, scripted scenarios" |
| Throughout | the head/gaze transform per stratum (spec 4.2) |

Nothing is sealed before Q41 is answered.

## 6. Spot-check map (version 1 → 2)

| Fix | Where |
|---|---|
| Head/gaze transform erased dyad levels (also in the spec): ranked per stratum; signal-level plant | §2a; spec 4.2 §4; §2c |
| SRM σ²_ds decides UB; pair-pair cross-check with the disagreement rule; both bootstraps | §2b |
| N person-disjoint (no reciprocal pair), same stratum, different session; bins keyed by prompt hash | §2b |
| UB gating (G1u, G3u, or the signal-level plant) and the undecidable floor | §2b, §2c |
| Honest reachability: a UB null needs σ²_actor < 0.005 too; counts per stratum | §2b |
| UB_L order, and the reply/time split for censoring; instrument in the positive reading | §2d |
| Improvised: label, null cap, §7 rows, G3 extended, test row, budget, runner | §3 |
| Missing counts | §1 |

## 7. After stage A, part 2 (written after reading results/partner-specificity-source.md, 10:56Z; counts only)

**What the counts settle in advance.** These follow from the sealed rules; no outcome is involved.

| Readout | Sample | Expected status |
|---|---|---|
| Naturalistic SRM (Q1a, Q1b, Q3, L) | 2-core of 15 people and 16 dyads (9 familiar, 0 stranger) | **undecidable.** Its MDE80 will exceed the floor, and stage C will declare it so. Nothing is lost, because the amendment no longer relies on it |
| UB, familiar | 22,360 S pair-pairs, 554 listener-sessions, 277 sessions | decidable by the SRM form if G2u's MDE80 ≤ 0.005, as estimated |
| UB, stranger | 4,654 S pair-pairs, 124 listener-sessions, 62 sessions | likely inconclusive by design (estimate 0.008) |
| UB_L | about 310–350 latency units per listener-session; censored share about 1 % | the reply/time split stays, but the reply part will carry little. UB_L,time is the informative one |
| Improvised SRM (Q1a, Q1b, Q3, L, SC) | 2-core of 66 people and 156 dyads; 3-core of 51 and 136; one giant component (187); 96 repeat pairs with a median of 4 sessions | **the partner question's decision**, labelled "improvised, scripted scenarios" |
| Laugh-excluded condition (WT) | removes about 9.2 % of windows | affordable |
| Test | near empty for every graph readout | replication rows stay as stated |

**Bootstrap rule.** Naturalistic has 167 components, so component resampling is allowed there, as ≥ 30 exist. It is not used for UB: sessions are the clusters, and the pigeonhole scheme is the co-primary. Improvised has 14 components, below 30, so the pigeonhole and session schemes only.

**Actors cannot be identified.** The label "improvised, scripted scenarios" stays. No actor-versus-lay analysis is possible from the metadata read.

**Still left in stage A:** the timing run (estimators and one G2 replicate, at the real size) and the val units for the key projections. Then the seal waits only on Q41.
