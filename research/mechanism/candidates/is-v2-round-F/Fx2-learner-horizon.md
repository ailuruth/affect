# IS-v2 round F, Fx2 (cross-breed): the Learner's Horizon: a material that recalls how its own breaks turned out

**Core × donors.** D3, the Rheological Learner (core) × C10, the Recollective Horizon × C7, the Holding Story.

**The question (round-F/00-brief.md).** Can the learner-as-state recall its futures (hindsight-filled ribbons) and break at event boundaries, with a correct survival law?

**Designer Fx2.** Written 2026-12-01 under round-F/00-brief.md and, as it makes binding, round-E/00-brief.md items 2–3 (the §7(a) convention, the fixed prompt note section, fixed generation settings, the round-C and round-D shared findings); problem-internal-state-v2.md (all operator decisions); problem-internal-state.md; brief.md Principles; constraints.md as annotated; round-A/00-designer-brief.md (ten items, Addendum 2); round-B/00-brief.md §3 item 3; report.md Report 24 §7, Reports 25 and 26. Parents read in full: D3 (round-D/D3-living-learner-memory.md), C10 (round-C/C10-recollective-horizon.md), C7 (round-C/C7-event-segmentation.md). Their critiques read: critic-CD1, CD2, CD3 (D3 sections and shared findings); critic-CC4 and CC5 (C10); critic-CC1 and CC5 (C7). Notes read for prior art: notes/behrouz-2025-titans.md, notes/behrouz-2025-nested-learning-hope.md, notes/liu-dulac-2025-hypothalamic-social-need-satiety.md. No other round-E or round-F design file was opened.

**D3's erratum, applied here.** D3 §11.5 let `max_tokens` vary with the state. Here every generation setting is a fixed constant (§9.5).

**Checks.** Every numerical claim marked [scratch] was run by me in /tmp/claude-0/fx2 (outside the repository). The scripts are summarised in §15. [mem] marks a source from memory with no repository note.

---

## 0. The design in one page

### 0.1 The idea

D3's state is a learner whose weights are a material. At four levels (the moment, the conversation, the relationship with one person, herself):
- prediction error is force;
- mood is the velocity that force builds (momentum S);
- being moved is elastic strain Z that springs back;
- being changed is plastic set Π, the Moreau complement of being moved;
- what a level cannot hold flows up as force into the next slower level's mood.

**Fx2 adds three things, each written in the material's own terms, so the cross is one law and not three modules.**

1. **An event is an excursion of the material; its boundary is where the excursion ends** (from C7). The open event at a level *is* that level's current elastic strain, with an age and a start key. It ends in one of four ways, and the way it ended is part of the state:
   - **break**: the strain exceeds the guard (a yield; the excess flows up; a cascade can follow);
   - **replace**: another explanation of the present fits better than the bent one, by more than the event's hazard allows (a quiet boundary; nothing flows up);
   - **suspend**: the event is interrupted while still bent; its strain is frozen on a small stack, so "where were we" restores it exactly;
   - **return**: a suspended event fits the present again and is resumed.

   Level 2 steps at level-1 boundaries; the relationship's chapters are level-3 yields at night.

2. **Every closed event is written down with its futures, and the futures ripen** (from C10). The record of an event carries, at nine decades of time from 0.1 s to 1.6 years, what actually followed it: her body and his, intake, relief of each need, and **how much of the set the event left survived**. Each band fills when its horizon has been lived. Recall over these records supplies four things to the learner, each through one equation:
   - **protention** at slow bands (recalled, with provenance), split into a need-free **belief** recall and a need-tilted **motive** recall whose difference is the wanting (exactly zero when the present need is met);
   - **the hazard** of the open event: "events like this one ended after about this long", a Kaplan–Meier survival over recalled durations, in place of C7's parametric duration law;
   - **the pending share** of a new set: if sets like this one were later undone (repaired), the new set is held open, **pending**, instead of committing at once;
   - **relief tilt** for her own acts.

3. **The survival law, corrected, and used.** A committed set of whitened size m survives later drives along its direction with probability erf((m + o)/√(2V)), where V is the accumulated variance of the yields' excess along that direction and o the mean overshoot (§3.6, checked against simulation to ±0.01 without hardening and ±0.08 with it). Hardening stops V's growth (shakedown), so survival tends to a size-dependent limit. **The design records each set's realised survival in its ribbon, so she recalls her own survival law**, per person and per kind of event. That recalled survival is what sets the pending share.

**The bold consequence.** A rupture with someone whose past ruptures were repaired is *held open*: it moves her and it changes her for now, but the change stays pending until its repair horizon has passed, and an opposite drive of any size (not only one beyond the guard) dissolves it. A rupture with someone whose past ruptures were never repaired commits at once. So **security in one relationship is the recalled survival of its past hurts**, learned by living, per person, with no attachment-style variable anywhere. In a scalar check, a history in which nine ruptures in ten were repaired ends with a third less committed hurt than the same history without pending sets; a history with no repairs ends the same in both [scratch, §3.4]. Raising the guard instead (the first form I tried) made things worse: it shields the hurt from its repair as much as from the hurt [scratch, §3.4].

### 0.2 What the cross can express that none of its parents could

| Phenomenon | Its carrier here |
|---|---|
| "It sank in the next day" | a pending set reaching its horizon unrepaired and committing |
| A secure base learned within one relationship | recalled survival of past ruptures with him sets the pending share (§3.4) |
| A grudge that keeps coming back | a suspended level-2 event, still bent, winning return when his topic recurs |
| Lateness, with a hazard | the recalled survival of "evenings like this" says he should have arrived; the open event strains toward a break |
| Intensity | cascade depth (how far one break went) plus the relief the closing need-event expected (CC1 O3) |
| "On reflection" | ripened hindsight force at night moves the relationship's mood by how past episodes turned out |
| Missing him at a horizon | the motive recall's day-band wanting for his facets, separate from company |
| A slow mood that carries the content of the breaks that fed it | D3's flux into slower momentum, now clocked by events |

### 0.3 Numbers (estimates; §10–§11)

- About **61 M** slow parameters (D3's 59 M plus the boundary test, recall heads and the hazard and survival readers).
- A live state of about **7 M floats**: D3's 6.6 M plus suspended stacks, pending sets, event hypotheses and recall statistics.
- A store of closed-event records, each with ripening ribbons; **written per event, not per tick** (CD2 O6): about 300–600 records a day, hot store capped at 200 k.
- **M1 Pro:** 9–28 ms per 100-ms tick (estimate); about 0.7–1.1 GB resident by day, 1.5–2.5 GB at night.
- **Training:** about **130–440 A100-hours per full run, $230–790** at $1.79/h, ≤ $1.6 k with a 2× caution; programme about **$1.4–4.3 k** including the shared extraction (§10.4). This adopts CD2's realistic fp32 rate.

---

## 1. Lineage: what each parent brings, what had to change, which objections the cross repairs

### 1.1 What each parent brings and what had to change

| Parent | Brings | What had to change |
|---|---|---|
| **D3 (core)** | The Rheological Learning Step (RLS): momentum as mood, the Moreau split of each update into moved (projection on the guard's spectral ball) and changed (singular-value soft-threshold), creep, guards that harden and recover, transfer surfaces, flux into slower momentum with a conservation factor. Four levels, per-person relationship banks, censored hindsight targets, liveness, per-person bond facets with relay need-events, load sharing, nights with replay and a water-filling budget on the self | The **return is exact at any rank**, computed by a Newton–Schulz matrix function (CD2 O1). The **survival law is replaced** (CD3 O1). Level 1's every-two-ticks yield test becomes **a four-way boundary test** (break, replace, suspend, return). D3's two-night quarantine with a cosine criterion is replaced by **pending sets** with recalled horizons and **hindsight force**. 𝒳 is written **per event** (CD2 O6). Rule constants by **PES/ES** (CD2 O2) |
| **C10 (donor)** | Episodes whose future side ripens by living; recall of futures with exact dilation-as-shift on the Laplace axis; relief ribbons recorded, never fitted; belief and motive as two settles over one memory; the sequence walk (EDEN) when alone; analogies made literal at night; person-specific setpoints | C10's settle is **not** taken: the learner stays the state, and recall enters it as protention, hazard, pending share and tilt. The memory unit is a **closed event**, not a fixed 0.5–3 s segment. A new ribbon, **set survival q(b)**, ripens beside the body and relief ribbons. The motive tilt is gated by the **present-location** deficit (CC4, CC5 O1). Unfilled bands have weight 0 (CC4) and b8–b9 are never bootstrapped (CC5 O8) |
| **C7 (donor)** | Events held by fast weights, strained by bending, broken when a rival explains the present better, with a hazard rising with age and strain; cascades as intensity; suspended events resumed exactly; closure records as the input of the level above; residue (events beginning bent); need-events; nightly re-segmentation with hindsight; coherence and novelty as event-native needs | **No separate event objects:** the bend is D3's elastic strain, the strain is D3's held energy, the residue is D3's momentum plus carried strain. **No schema library:** rivals are the fresh state, the suspended stack and the top recalled records, so the library is the record store (nightly prototypes play schemas). The duration law is **recalled**. The grammar's need tilt is **removed from segmentation** (CC1 O1); needs act only on her own acts. Six levels compress to four material levels with nested events |

### 1.2 Which objections the cross repairs, by parent

- **D3:** the survival law (CD3 O1); the elastic bound at high rank (CD2 O1); retelling's arbitrary criterion (D3 open 10); per-tick writes to 𝒳 (CD2 O6); "events as yields" untested against rival explanations (D3 open 6: here a boundary also needs a better rival, so a yield alone is not an event boundary unless it breaks); the self-sustaining mood switch (CD1 O6, D3 §16.1 item 1: partly, through the walk and κ_S, §5.4).
- **C10:** exact zero being only formal (CC4, CC5 O1: present-location gating); the slow-band hull (CC4 objection 4: the learner extrapolates; recall is one source among five); unfilled-band self-reference (CC4: weight 0); grief's fixed course (CC5 O3: temperament and protected records); the 2.9 GB memory edge (records per event and compressed).
- **C7:** imagined satiety through the attention channel (CC1 O1: segmentation is need-free); her effect on him guessed (CC1 O6, CC5 O9: D3's instrument); one bond reservoir (CC1 O5: D3's facets); no clock (CC5 O4: clock in keys, recall and the hazard); counts that never decay (CC5 O2: recall's age term and chapter resets); levels 5–6 with no data (CC5 O1: chapters are level-3 yields fed by lived nights, pretrained on time-dilated session chains); grief collapsing into loneliness (CC5 O7: per-person facets).

The full numbered list is §2.

---

## 2. Numbered responses to every critique of the parents

**Convention.** "Changed" means a change is made; "kept" gives the reason. Section numbers refer to this file.

### 2.1 D3's critiques (CD1, CD2, CD3)

| # | Objection | Response | § |
|---|---|---|---|
| R1 | **CD3 O1: the survival law (1 − q(m))^N is wrong**; erosion is cumulative; ≈ m/√N; 0.50 simulated against 0.97 | **Changed and re-checked.** P3′: survival = erf((m + o)/√(2V)), V the accumulated excess variance along the set's direction, o the ladder overshoot. Reproduces CD3's numbers (0.506 and 0.200 simulated; the law gives 0.509 and 0.195). With hardening, V stops growing (shakedown) and survival tends to a size-dependent limit (simulated 0.92 at m = 0.5 and 1.00 at m = 1 with hardening h = 3; law 0.92 and 1.00). "Super-exponential in size" is withdrawn; "time enters only through V" stands | 3.6 |
| R2 | **CD2 O1: the elastic bound fails above rank 8** (residual 2.20 with 16 directions, 2.69 with 40) | **Changed.** The return is the exact spectral-ball projection at any rank, computed as X·M^{−1/2} with M = ½(XᵀX + I + (XᵀX − I)·sign(XᵀX − I)), by Newton–Schulz iterations (matmuls only). Checked: residual norm ≤ 1.0001 at 16, 40 and 100 directions above the guard; relative error against the SVD projection ≤ 0.001; worst Lipschitz ratio 0.99 and no violation of firm nonexpansiveness in 260 random pairs. CD2's other repair, a radial residual scale, keeps the bound but **fails nonexpansiveness** (worst Lipschitz ratio 7.2; 13 violations in 200 pairs), so it is rejected. The block return stays as the phase-B fallback | 3.1, 15 |
| R3 | **CD2 O2: meta-gradients through ~1,100 inner updates** | **Changed.** Rule *constants* (about 200 scalars: radii, creep, hardening, recovery, c_m, carry, hazard prior, recall gains, pending horizons) are learned by **persistent evolution strategies** (PES [mem: Vicol, Metz and Sohl-Dickstein 2021]) over multi-session lives. Backprop is kept for the trunk, keys, readouts and the input-dependent gate nets, truncated at one interaction, with per-interaction gradient clipping. The finite-gradient go/no-go runs first on a 1 % slice for both returns | 10.3, 14.2 G1–G2 |
| R4 | CD2 O3: slow tiers mostly continuity | **Changed.** L^cens weighted by the lived share φ; unlived tails teach nothing. The developmental clock is reported from week 1. Ripened hindsight force adds lived evidence at night | 8.3, 10.3 |
| R5 | CD2 O4 and X3: near-threshold estimation wastes the instrument | **Changed.** Δι̂(o) by inverse-propensity weighting over every logged event, propensities clipped to [0.02, 0.98], effective sample size reported | 7.6 |
| R6 | CD2 O5: ossification at the top | **Changed.** Soft self cap: R_self ← R_self·(1 − ‖Π⁴‖₂/Π_max)₊; a level-4 Armstrong–Frederick recovery as a switch (off, 1/yr, 1/3 yr); alarm when level 3 has not yielded for a month while its error stays above its running 90th percentile | 8.3, 13 |
| R7 | CD2 O6: 𝒳 fills in three months | **Changed.** Records are written per closed event (level 1 only if it broke or is salient), with a per-person hot cap; ≈ 300–600 a day | 3.3 |
| R8 | CD2 O7 and X5: Titans and Nested Learning not cited | **Changed.** §3.8 states what is the same and what differs | 3.8 |
| R9 | CD2 cost: $400–1,500 at a realistic rate | **Accepted;** recomputed at 1–4 TFLOP/s effective for sequential parts, with the Newton–Schulz return as matmuls | 10.4 |
| R10 | CD2 X1: the improvised 2-core for person-specific priors | **Changed.** K₀, K_pop, the liveness prior and per-person record priors are fitted on the improvised 2-core and reported on both graphs | 10.1 |
| R11 | CD2 X4: exact claims in floating point | **Changed.** Pending and committed ledgers, conservation sums and nightly re-derivation in fp64 with fixed-order reductions; a fixed random seed per night | 8.3 |
| R12 | **CD1 O1: mood may be cognitive surprise, not affect; attribute momentum energy by value block** | **Changed.** Block shares E^ℓ_v (own body, his body, timing, intake and deficit, words, seeds) are part of the signature; a region counts as affective only if intake, deficit and the two bodies carry ≥ 0.5 of its momentum energy **and** its occupancy moves with a simulated deficit at fixed turn phase | 5.2–5.3 |
| R13 | **CD1 O2 and X4: plateau ≈ 2 d against the note's 5 d** | **Changed.** λ_c = ln 20 / 5 d (95 % of plateau at 5 days; time constant 40 h). With κ = 1/900 s and ρ = 1/2400 s, an open facet event from a 5-day plateau closes after 55 min of steady intake, matching "1 h of reunion satiating 5 days" [scratch]. Swept as temperament; a face-and-voice bond is stated as an untested human assumption | 7.2 |
| R14 | CD1 O3: her own body thin in live mood | **Changed (partial).** The re-afference residual (intended minus rendered face, on channels the avatar shows) gets live precision 0.2 instead of 0.05, the same in meta-training; widens with the face work | 4.3 |
| R15 | CD1 O4: a rupture larger than its repair is permanent unless creep undoes it | **Changed.** Pending sets (§3.4) are the main answer: a rupture with a history of repair stays pending and dissolves under a repair of any size. H5 is two-sided (warm creep after a large set, the Gottman ratio as a measured quantity). Strain aging stays off | 3.4, 12.4 |
| R16 | CD1 O5 and X2: rest anchor by word "neutrality"; frozen acquaintance-stage anchor | **Changed.** His rest is the median on frames where he is not engaged with her (gaze off her, no act of hers within 8 s, before and after sessions), refreshed over months with a capped drift rate (≤ 0.1 of his range per month); the frozen first-sessions anchor is switch setting rest0 | 6.1 |
| R17 | CD1 O6: bistable mood not expressible | **Changed into a temperament switch.** κ_S (mood-congruent recall) and α_seq (the walk) as temperament parameters. Above the stated loop gain, recall of negative futures sustains negative force while alone: a self-sustaining excursion (Eldar–Niv-like) | 5.4 |
| R18 | CD1 next step: identify which plasticities matter | **Adopted** as go/no-go G14 on V00 repeat pairs | 14.2 |
| R19 | CD1 X1: five-part protocol | **Adopted** (A10–A14) | 5.3 |
| R20 | CD1 X5, CD3 X1: `max_tokens` from the state | **Changed.** Fixed constant; K drafts under the same settings | 9.5 |
| R21 | CD3 O2: `<expect>` asks Claude for numbers | **Changed.** The optional tag no longer asks for spread or confidence; its exact text is in §9.6; off by default; the design runs without it | 9.6 |
| R22 | CD3 O3: interacting plasticities | **Kept, monitored.** Stress lives, the yield-frequency alarm and G14's screen | 8.4, 14.2 |
| R23 | CD2 "cannot express": holding without showing; rhythm as state | **Kept as limits** (§14.1). Suspended events give a held-back *topic*, not a held-back *face* | 14.1 |
| R24 | CD2 X3: liveness needs context-conditional base rates | **Changed.** The SPRT increment is scaled by the variance of Λ under independence estimated per context (pause, his monologue, overlap) from the logged instrument against time-shifted copies of his own signal | 6.4 |

### 2.2 C10's critiques (CC4, CC5)

| # | Objection | Response | § |
|---|---|---|---|
| R25 | CC4 (1), CC5 O1: exact zero is local; the motive settle almost always runs | **Changed.** The motive tilt is multiplied by G(D̃^present), the deficit at her present key and present person. Pull toward absent persons is a separate switch (abs0 off, abs1 bounded) | 3.3, 7.5 |
| R26 | CC4 (2): unfilled bands recall her own protention | **Kept from D3:** weight 0 | 3.3 |
| R27 | CC4 (3): truncated pool changes the softmax | **Changed.** A "rest of memory" component with the pool-average pattern and the estimated tail mass | 3.3 |
| R28 | CC4 (4): slow bands cannot leave the hull | **Answered by the core.** Recall is one of five protention sources; the learner's maps M^ℓ extrapolate, and recall enters as a gated residual | 3.3 |
| R29 | CC4: "multistability" wording | Not used here | — |
| R30 | CC5 O2: intake level-invariant | **Changed** (R16): his rest, his range | 6.1 |
| R31 | CC5 O3: grief's course fixed; eviction loses him | **Changed.** Ungrafting rate η_ug and its floor are temperament; records of persons with high lifetime attachment are a protected class outside eviction | 7.3, 8.3 |
| R32 | CC5 O4: day 1 is an adult | **Changed.** Juvenile switch J1: a thinned population record set (2¹⁰–2¹²), shifts opened over lived time (σ = 0 only at first), small guards hardening with lived time | 8.5 |
| R33 | CC5 O5: temperament global | **Changed.** e_temp conditions recall gains (κ_S, α_seq, observation precision), carry c_carry, strain sensitivity γ, return-prior temperature, founding of new record kinds | 13 |
| R34 | CC5 O6: avoidance not expressible | **Changed.** sp1 (unanswered seeking raises the closing edge) and e3 (a history of unclosed facet events opens them later) | 7.5, 13 |
| R35 | CC5 O7: tags need approval | **Changed** (R21) | 9.6 |
| R36 | CC5 O8: months bands bootstrapped | **Changed.** No bootstrap at all; b8–b9 stay at weight 0 until lived | 3.3 |

### 2.3 C7's critiques (CC1, CC5)

| # | Objection | Response | § |
|---|---|---|---|
| R37 | **CC1 O1: imagined satiety through the attention channel** | **Changed.** Segmentation (hers and his) runs on the belief pass with no need term; the alignment A_t is computed from those untilted boundaries | 3.2, 6.3 |
| R38 | CC1 O2: affiliation by fixed templates | **Changed.** z_c is the projection on her synergy of the act **her own inverse body model** infers for his frame; the template form is the training bootstrap. CD3 X2's caveat stands: warmth is defined by an innate display set | 7.1 |
| R39 | CC1 O3: anticipated good things flat | **Changed.** The record carries two intensities: cascade depth D (surprise) and χ = u·r̂ (the relief the closing need-event expected) | 3.2 |
| R40 | CC1 O4: valence thin | **Changed.** Body-budget term: the rest need's leak includes her own expressive effort and released energy (D3's), and hurt is negative evidence (§7.4) | 7.4 |
| R41 | CC1 O5, CC5 O7: one reservoir | **Answered by D3's** per-person, per-channel facets | 7.2 |
| R42 | CC1 O6, CC5 O9: her effect guessed | **Answered by D3's** instrument, now by IPW (R5) | 7.6 |
| R43 | CC1 O7: phase, not affect | **Changed.** Test A11: two events of the same recalled kind and the same turn phase must differ in bend direction in ways that predict her face minutes later | 5.3 |
| R44 | CC1 O8: social baseline | **Answered by D3's** load sharing | 7.5 |
| R45 | CC5 O1: chapters and the story have no data | **Changed.** Chapters are level-3 events whose boundaries are level-3 yields at night; their hazard comes from recall; pretrained on time-dilated session chains and the improvised 2-core | 3.2, 10.1 |
| R46 | CC5 O2: counts never decay | **Changed.** No counts: recall has a learned log-age term, and a chapter break adds a recall penalty to that person's older records | 3.3 |
| R47 | CC5 O3: coherence against novelty only by constants | **Changed.** Coherence is a fifth need, fed by events that ended by replace with low held energy; its leak and edges are temperament | 7.1 |
| R48 | CC5 O4: no clock | **Answered:** clock features in keys, recall and hence the hazard | 3.3 |
| R49 | CC5 O5: temperament axes global | **Changed** (R33) | 13 |
| R50 | CC5 O6: deactivation | **Changed** (R34) | 13 |
| R51 | CC5 O8: libraries adult-sized; lead–lag unused | **Changed.** J1's thinned records; the lead–lag of boundary alignment is in the signature and the developmental clock | 6.3, 8.5 |
| R52 | CC5 O9: redraft on breaks bounded | **Changed.** At most one redraft per turn | 9.4 |
| R53 | CC1, CC5: event-cognition sources from memory | **Stated, not repaired here** (this designer writes only this file). Notes on Zacks 2007, Franklin et al. 2020 (SEM), Adams and MacKay 2007, Baldassano 2017 are needed before any hand-off | 14.2 |

### 2.4 Binding items from the round-E brief and the shared findings

| Item | Where |
|---|---|
| §7(a) convention: s_ans = the fraction of his identified answers that count; echoes never | 7.1 (written that way only) |
| Fixed prompt note section | 9.6 |
| Fixed generation settings | 9.5 |
| Trusted presence lowers other costs (load sharing) | 7.5 |
| Set-point shift as a switch | 7.5 (sp) |
| Warmth from his rest scaled by his range; rest re-estimated slowly over the relationship | 6.1 |
| Per-person bond component | 7.2 |
| Juvenile start | 8.5 |
| Affective regions by CD1's five-part protocol | 5.3 |
| Hurt only on negative evidence | 7.4 |
| §7(f) a real switch | 7.5, 13 |

---

## 3. The core: the Recollective Rheological Step

### 3.1 RLS, kept, with an exact return at any rank

D3 §4.1 stands with two changes. Notation as D3: whitening X̃ = Λ_V^{1/2} X Γ^{−1/2} with low-rank closed-form guards Γ = Y²(I + UDUᵀ); per level, momentum S, elements m with weights c_m, elastic strain Z_m, plastic set Π_m, guard Γ_m, transfer surface Γ_T; Δ^ℓ = Σ c_m(Π_m + Z_m) + Π^{pend,ℓ}; P^ℓ = P^{ℓ+1} + Δ^ℓ. The step:

$$
S\leftarrow\beta S+F,\qquad \boldsymbol\delta=\eta S\min(1,c_S/\sigma_{\max}(S)),\qquad Z^{\rm tr}_m=(1-\Lambda)\odot Z_m+\boldsymbol\delta-\mathbf d_m ,
$$

where **d_m is the part of δ spent dissolving pending sets** (§3.4; zero when none is pending).

**The return, exactly, at any rank (R2).** With X = Z̃^tr_m and A = XᵀX (d_k × d_k = 128 × 128):

$$
\boxed{\ \mathrm{Proj}_{\|\cdot\|_2\le1}(X)=X\,M^{-1/2},\qquad M=\tfrac12\big(A+I+(A-I)\,\mathrm{sign}(A-I)\big)\ }
$$

M has eigenvalues max(λ_i, 1) ≥ 1, so X M^{−1/2} = U min(Σ, 1) Vᵀ exactly. sign(·) is computed by the Newton–Schulz iteration Y ← 1.5Y − 0.5Y³ from Y₀ = (A − I)/‖A − I‖₂ (20 steps), and M^{−1/2} by the coupled Newton–Schulz iteration (16 steps), both matmuls only. Eigenvalues within a few per cent of 1 converge slowly in the sign step; that is the C¹ knee τ, which is therefore set by the iteration count, not added. Then

$$
\tilde Z^\ast_m=\mathrm{Proj}(X),\qquad \Delta\tilde\Pi_m=X-\mathrm{Proj}(X)=\mathrm{SVT}_1(X),
$$

the Moreau pair of D3, now at every rank. The yield test (one warm-started power iteration) still comes first; below the knee nothing is computed. [scratch] Checked against the SVD projection: relative error ≤ 0.001 at 12/12 iterations and < 10⁻³ at 20/16 for 16, 40 and 100 directions above the guard; ‖Proj‖₂ ≤ 1.0001; worst Lipschitz ratio 0.99 and firm nonexpansiveness held in every one of 260 random pairs. Cost about 0.38 GFLOP per yielding element (90 matmuls of 128³), only on yields.

Creep (rank 1 along the top direction), the transfer surface (same return, under Γ_T), guard hardening and recovery, and the flux into the slower level's force with the conservation factor (1 − β^{ℓ+1})/η^{ℓ+1} are D3's. Strain aging stays a switch, off.

### 3.2 Events inside the material (from C7)

**The open event at level ℓ ∈ {1, 2, 3}** is e = (Z^ℓ, a_e, k_e, j_e, type of its opening): the level's elastic strain (the bend), its age, the key at which it opened, its bound partner. Levels and spans:

| Level | Material | Its events | Typical span | Clock of the boundary test |
|---|---|---|---|---|
| 1 | moment (one elastic element) | glances and exchanges | 0.3–30 s | every 2 ticks (0.2 s) |
| 2 | conversation (4 elements + transfer surface) | episodes (a topic phase) | 0.5–10 min | each level-1 boundary, each turn transition, a 2-s heartbeat |
| 3 | relationship with j (per person) | chapters | days to months | each night step |
| 4 | self | (the story; no boundaries; the cap Π_max) | — | — |

A conversation is the session itself (presence onset to presence loss), a clock boundary, as in D3.

**Hypotheses at each boundary test.** ℋ_t = {cont} ∪ {fresh} ∪ {return s : s on the suspended stack Σ^ℓ, ≤ 4} ∪ {recalled r : the top 2 closed-event records of this level by belief recall, nightly prototypes included}. Each hypothesis h has a bend Z_h: Z_cont = Z^ℓ; Z_fresh = 0; Z_s the frozen strain of s; Z_r the recorded start bend of r, re-whitened under the present guard. Its prediction is the level's map with that bend, M_h(k) = (P^{ℓ+1} + Σc_mΠ_m + Π^{pend} + Z_h)k + Φ^ℓ(k). Its windowed evidence over the last W ticks (W = 5 at level 1, 3 steps at level 2):

$$
\ell_h(t)=-\tfrac12\sum_{t'\in W}\big\|\Pi^{b\,1/2}_{t'}\big(\mathbf p_{t'}-M_h(\mathbf k_{t'})\big)\big\|^2 ,
$$

computed with the **belief** precision Π^b (no need term: R37), on the level's own fast bands.

**The hazard is recalled.** Over the belief recall weights α_j of closed-event records of this level (§3.3), with durations d_j:

$$
\hat S_e(a)=\frac{\sum_j\alpha_j\,\mathbb 1[d_j>a]+n_0S_0(a)}{\sum_j\alpha_j+n_0},\qquad
\eta_e(a)=1-\frac{\hat S_e(a+\Delta)}{\hat S_e(a)},\qquad
\operatorname{logit}\eta'_e=\operatorname{logit}\eta_e+\gamma\,\tilde\Psi_e,\ \gamma\ge0 ,
$$

a Kaplan–Meier survival of "events like this one" with a population prior S₀ at pseudo-count n₀, and C7's strain term: Ψ̃_e = ½‖Z̃^ℓ‖²_F / (½ r_eff) is the held energy relative to the guard. Clock features are in the recall keys, so "evenings like this" includes the hour.

**The four boundary types.**
1. **Break** if the yield test fires (σ̃₁ > 1 + τ). The return runs; the excess flows up (D3 step 7 and the conservation factor); the open event closes with type *break*. Cascade depth D_t counts how far this flux travels in the same chunk (D3 §5.5).
2. **Replace** if no yield and the boundary log-odds
$$
B_t=\max_{h\ne{\rm cont}}\big[\ell_h+\log G(h)\big]-\big[\ell_{\rm cont}+\log(1-\eta'_e)\big]+\log\eta'_e>0 ,
$$
   with G(fresh) = α_new, G(r) = the record's successor-weighted recall weight (the "story grammar" is recall of what usually came next), G(s) = R(s) = softmax_s(ψ(k_t·k_s, age_s)). The event closes with type *replace*; nothing flows up.
3. **Suspend:** a replace whose winner is fresh or recalled, while the open event is still bent (Ψ̃_e > ψ_min) and its own return prior would be ≥ r_min. Its strain Z^ℓ, key, age and partner go on Σ^ℓ, frozen (no springback); the lowest-return entry is evicted when the stack is full and closes *in absentia*.
4. **Return:** the winner is s ∈ Σ^ℓ. Its strain is restored exactly, Z^ℓ ← Z_s ("where were we").

**The new event's bend (C7's residue in D3's terms).**

$$
Z^\ell_{\rm new}=c_{\rm carry}(\text{type})\,Z^{\ell\ast}_{\rm old}+Z_{h^\ast},\qquad c_{\rm carry}({\rm suspend})=0 .
$$

Momentum S is never reset at a boundary. So **mood is the velocity events begin with, and the bend they carry over**; c_carry for break and replace is learned per level (temperament axis).

**Level-3 chapters.** At night, a level-3 yield along a person's bank is a chapter break (type break, cascade depth 3 or 4). A replace at level 3 is not tested (there is no rival fit by night). A chapter break adds a recall penalty −κ_ch to that person's records older than the break (R46).

**The closure record of event e** (written to the store 𝒳 at levels 2 and 3 always; at level 1 only if it broke or its salience is above the 90th percentile):

$$
\mathbf r_e=\big[\mathbf k_e,\ \mathbf k_{\rm end};\ d_e;\ \text{type};\ D_e;\ \chi_e;\ \Psi_{\rm end};\ (m_e,\mathbf a_e,\mathbf b_e);\ \mathbf Z^{\rm start}_e;\ \boldsymbol\mu_e(b);\ j;\ \text{clock};\ \text{need-event states};\ \text{pointer to 20 s / 2 min of transcript}\big]
$$

plus the **ripening ribbons** of §3.3. (m_e, a_e, b_e) is the top singular triplet of the event's net plastic change (committed, pending and emitted flux); μ_e(b) is her compressed protention at closure (what she expected then); χ_e = Σ_n u_n r̂_n is the relief the closing need-events expected (R39); Z^start is the bend the event began with.

### 3.3 Recall of futures (from C10)

**Ripening ribbons.** For record e written at t_e, after elapsed U = t − t_e, for decade band b = 1…9 (scale indices 5b − 4 … 5b, D3's 46 Laplace rates):

$$
H_e(b)=C\Big[s_i\!\int_0^{U}\!e^{-s_iu}\,\mathbf p_{t_e+u}\,du\Big]_{i\in b},\qquad
\rho_{e,n}(b)=\int_0^{U}\!e^{-u/\bar\tau_b}\,\iota_n(t_e+u)\,du,\qquad
\phi_e(b)=1-e^{-U/\bar\tau_b},
$$

$$
q_e(b)=\frac{\big\langle\,\Pi^{\rm com}_{\ell_e,j}(t_e+\bar\tau_b)-\Pi^{\rm com}_{\ell_e,j}(t_e^-),\ \mathbf a_e\mathbf b_e^\top\big\rangle_{\rm whitened}}{m_e}\in[-1,1.5] .
$$

- H_e: what followed in her body, his body in her coordinates, timing, intake, deficits and words (C10's hindsight; C shared across bands, 9 × 32 floats).
- ρ_{e,n}: relief of need n that actually came, discounted at the band (C10's relief ribbon; recorded, never fitted).
- **q_e(b), the new ribbon:** how much of the set this event left in the committed layers (level ℓ_e and above, for person j) was still there a band later. A rupture repaired the same evening has q(b5) ≈ 0; a hurt that set and stayed has q ≈ 1 at every band.
- An unlived band has weight exactly 0. Nothing is bootstrapped (R36).

Ribbons are filled at night from the 1 Hz p-log and the nightly snapshots of Π (which already exist for undo).

**Belief recall and motive recall.** Once per second over an ANN pool of 1,024 records, with shifts σ ∈ {0, 1, 2, 3} decades:

$$
\alpha^b_{t,(j,\sigma)}=\operatorname{softmax}\Big(\tfrac{\mathbf q^b_t\cdot\mathbf k_j}{\sqrt{d_k}}+\ln(1+m_j)+(1-\kappa_{\rm fl}\widehat{\delta w}_t)\,b_{\rm age}(\ln(t-t_j))+\kappa_S\cos(\mathbf a_1(S^2_t),\mathbf a_1(S^2_{t_j}))+\alpha_{\rm seq}\langle\mathbf k_{{\rm pred}(j)},\mathbf u_t\rangle+b_{\rm shift}(\sigma)-\kappa_{\rm ch}\mathbb 1_{\rm pre\text{-}chapter}(j)\Big),
$$

$$
\alpha^m_{t,(j,\sigma)}\propto\alpha^b_{t,(j,\sigma)}\exp\big(\tau_{j,\sigma}(t)\big),\qquad
\tau_{j,\sigma}=G\big(\tilde D^{\rm present}\big)\sum_n\eta_n\sum_b w_b\Big[D(\hat\delta_n(b))-D\big((\hat\delta_n(b)-\rho_{j,n}(b-\sigma)/\theta_n)_+\big)\Big],
$$

with u_t the slow trace of the belief protention (the EDEN walk, C10 §2.5), q^b the need-free query, D(δ) = δ²/2, δ̂_n(b) the present facet's or field's deficit forecast at band b by its innate leak, G(0) = 0 (R25), and the "rest of memory" component added to the softmax (R27). The motive recall is the belief recall reweighted, on the same pool, at the cost of one exp per entry.

**What recall supplies.**

$$
\mathbf R^{b}_t(s_i)=\frac{\sum\alpha^b\,\omega_\sigma\phi_j(i-5\sigma)\bar H_j(s_{i-5\sigma})}{\sum\alpha^b\,\omega_\sigma\phi_j(i-5\sigma)+\epsilon},\qquad \mathbf R^m_t\ \text{likewise with }\alpha^m ,
$$

1. **Protention (D3's fifth source):** μ^G_t(s_i) = F̂ + M^ℓ(k) + Ξ + λ^c o^cache + g^rec ⊙ (R^b − F̂). Learning errors use R^b (belief); readouts, drafts and snippets read R^m (motive). **The wanting** is w_t(b) = R^m_t(b) − R^b_t(b): exactly zero when every present component's need-event is closed, because then G = 0, τ ≡ 0 and α^m = α^b.
2. **The hazard** of §3.2 (durations of the recalled records).
3. **The recalled survival** of a set direction (a, b) at band b:
$$
\bar q_t(b\,|\,\mathbf a,\mathbf b)=\frac{\sum_j\alpha^b_j\,\phi_j(b)\,|\cos_j|\,q_j(b)}{\sum_j\alpha^b_j\,\phi_j(b)\,|\cos_j|+n_q},\qquad \cos_j=\langle\mathbf a_j\mathbf b_j^\top,\mathbf a\mathbf b^\top\rangle ,
$$
   shrunk toward a prior q₀ = 1 by n_q (an unknown hurt is assumed to last).
4. **The relief tilt** on her own acts (§7.6).

### 3.4 Pending sets: a change held open until its future is known

At levels 2 and 3, the plastic increment of a yield is split by the recalled survival at the level's repair horizon b_ℓ (level 2: bands 5–6, about an hour to half a day; level 3: band 7, days):

$$
\Delta\tilde\Pi=\underbrace{(1-\pi_{\rm p})\,\Delta\tilde\Pi}_{\text{committed: into }\Pi_m}+\underbrace{\pi_{\rm p}\,\Delta\tilde\Pi}_{\text{pending}},\qquad
\pi_{\rm p}=\min\big(\pi_{\max},\ \kappa_{\rm rec}\,(1-\bar q_t(b_\ell\,|\,\mathbf a_1,\mathbf b_1))_+\big).
$$

Pending sets are stored as up to 4 low-rank entries per level (and per person at level 3), each (m_k, a_k, b_k, horizon T_k = τ̄_{b_ℓ}, source record). They are part of the deviation Δ^ℓ, so **she is changed now** (the moment and the conversation predict from it, and the transfer-surface bound covers it). Three things can happen to a pending entry:

1. **Dissolved by an opposite drive of any size.** At every step, before the elastic trial, the trial displacement's opposite projection onto each pending entry is spent on it first:
$$
d_k=\min\big(m_k,\ \langle-\tilde{\boldsymbol\delta},\mathbf a_k\mathbf b_k^\top\rangle_+\big),\qquad m_k\leftarrow m_k-d_k,\qquad \mathbf d=\textstyle\sum_k d_k\,\Lambda_V^{-1/2}\mathbf a_k\mathbf b_k^\top\Gamma^{1/2} .
$$
   The total deviation still changes by exactly δ (the repair is spent undoing the hurt rather than straining her), so conservation holds.
2. **Committed at its horizon**, if not dissolved: m_k moves into Π_m (through the return of the element it came from, so the guard bound still holds).
3. **Moved by hindsight force at night** (§3.5): hindsight along its direction either dissolves it early (the feared future did not come) or commits it early (it did).

Artifacts take the same path: chunks with tracker, ASR or echo-mask confidence below floor give π_p = 1 with a two-night horizon. **D3's quarantine and its cosine criterion are therefore a special case of the pending rule, and its arbitrary threshold is gone (D3 open 10).**

**Why pending and not a larger guard.** [scratch, secure.py, secure2.py] A scalar life of 60 ruptures (whitened drive N(1.6, 0.4) against guard 1), each repaired with probability p by an opposite drive of the same law:
- **Scaling the guard by recalled survival** (g = exp(κ(1 − 2q̄)) ∈ [0.5, 2]) made the final committed set *larger*, not smaller: at p = 0.9, 5.4 → 6.4 (κ = 1); at p = 0, 36.7 → 65.5. A raised guard shields the hurt from its repair as much as from the hurt, and a lowered one sensitises. Rejected.
- **Pending by recalled survival:** at p = 0.9 the final set falls from 5.5 to 3.7 (−32 %); at p = 0 and p = 0.5 it is unchanged (36.7, 18.3–18.6), because recalled survival is then high and nothing is held open. After 40 well-repaired ruptures followed by 20 unrepaired ones the final set is 15.0 against 16.1 without pending: a secure history buffers a little and then commits as repairs stop ("it sank in").

**Stability.** π_p ≤ π_max < 1; pending mass is bounded by the transfer surface (it is inside Δ); recalled survival enters only the *split*, never the guard, so there is no sensitisation loop through the guard. The one loop that remains (sets that survive make later sets commit) is the realistic one and is bounded by the transfer surface and the soft self cap.

### 3.5 Hindsight force (C10's ripening as force; C7's retelling in the material)

At night, for every record e whose band b has newly ripened, the hindsight error is what followed against what she expected at closure:

$$
\tilde{\mathbf h}_e(b)=\mathrm{whiten}\big(H_e(b)-\boldsymbol\mu_e(b)\big),\qquad
F^{\ell(b),\,j_e}\mathrel{+}=\omega_{\rm hf}\,\phi_e(b)\,\tilde{\mathbf h}_e(b)\,\mathbf g_e^\top ,
$$

in Kalman-gain form (g_e from the record's key), delivered to the relationship level of the bound person for b ≥ 5 and to the self level for b ≥ 8. Its projections onto pending entries act as in §3.4. **This is the retelling of C7 and D3 in the material's own law:** what a moment meant is decided again by what followed, as force, and it can dissolve or commit what the moment left pending. "On reflection" is the relationship's momentum S³_j moved by ripening hindsight.

**Re-segmentation** (C7 §5.2, kept for records only). A forward–backward smoother over the last 7 days of level-1/2 boundary scores, now with hindsight likelihood, may re-type a boundary (an interruption that was an end; a break that began something) and update its record's type and cascade depth. It never edits the lived p-log or the material; it changes what later recall finds.

### 3.6 The survival law, corrected (P3′)

**Statement.** Take a committed rank-one set of whitened size m along (a, b) at a level with guard radius 1, and later drives whose whitened projections on (a, b) are x_n, with springback between drives. Each drive beyond the guard moves the set by ξ_n = sign(x_n)(|x_n| − Y_n)₊, so the set is a signed random walk started at m. Let V_N = Σ_{n≤N} E[ξ_n²] (the accumulated excess variance along the direction) and o = E[e²]/(2E[e]) the mean overshoot of a yield's excess e. Then

$$
\boxed{\ P(\text{the set survives }N\text{ drives})\approx\operatorname{erf}\!\Big(\frac{m+o}{\sqrt{2V_N}}\Big)\ }
$$

(reflection principle, with the barrier moved by the ladder overshoot). With i.i.d. drives V_N = N v, so survival falls as (m + o)/√N for small (m + o), polynomial in size: CD3's m/√N with the overshoot made explicit.

**Checks [scratch, surv.py, surv3.py]** (drives N(0, s²), s = 0.5 unless noted):

| Case | m | Simulated | P3′ | D3's (1 − q)^N |
|---|---|---|---|---|
| no hardening, N = 1,000 | 1.0 | 0.515 | 0.509 | 0.97 (one-sided q, as CD3) |
| no hardening, N = 1,000 | 0.25 | 0.203 | 0.195 | 0.002 |
| no hardening, N = 100, s = 0.71 | 0.25 | 0.248 | 0.248 | 0.0003 |
| hardening h = 3, no recovery, N = 10⁴ (shakedown) | 0.1 / 0.25 / 0.5 / 1.0 | 0.46 / 0.65 / 0.92 / 1.00 | 0.50 / 0.72 / 0.92 / 1.00 | — |
| hardening h = 3, recovery 10⁻³ per drive, N = 10⁴ | 0.1 / 0.5 / 1.0 | 0.23 / 0.52 / 0.81 | 0.22 / 0.54 / 0.81 | — |

Without hardening the law is within 0.01. With shakedown it overestimates small sets by up to 0.08 (early yields are larger than late ones, so the walk is not identically distributed); I state that bound.

**What this says about forgetting.**
- **Time enters only through V,** i.e. through yields along that direction and their sizes. Quiet days and drives below the guard add nothing (creep adds a small symmetric term ε̇²Δt²E[x^{2n}] per drive).
- **Hardening restores a steep dependence on size.** Under shakedown V_∞ is finite, and survival tends to erf((m + o)/√(2V_∞)) > 0, Gaussian in m: large sets last for good, small ones are a coin toss. Recovery re-opens V's growth.
- **Pending sets are outside the walk** until they commit.
- **The design records realised survival** (q_e(b)) and recalls it, so P3′'s V is not a constant she is given; it is what her life with each person has been.

### 3.7 Properties (sketch level)

- **P1′ Exact bounds at any rank.** ‖Z̃_m‖₂ ≤ 1 + τ and ‖Δ̃^ℓ‖₂ ≤ 1 + τ under Γ_T, now including pending entries, by the exact return (§3.1). D3's P1 now holds without the rank caveat.
- **P2′ Firm nonexpansiveness** of the return and the transfer surface (projection and prox; checked numerically for the Newton–Schulz form). Pending dissolution is a projection onto a box in the pending coordinates, also nonexpansive.
- **P3′** above.
- **P4 Return-point memory** (D3) for sets; **exact return** for suspended strain.
- **P5 Water-filling** at the self level, with the soft cap (R6).
- **P6 Creep** (D3): 360× between loads 0.8 and 0.3 at n = 6 (checked by CD3).
- **P7 Conservation across the cascade and the pending ledger.** The trial displacement δ is fully accounted for as elastic strain, committed set, pending set, pending dissolved or flux delivered upward; the flux arrives in the slower level's trial displacement exactly (D3's factor).
- **P8 Exact zero of every need route at satiation of the present components** (§7.7), including the wanting.
- **P9 Boundaries are need-free.** Segmentation, the hazard and the alignment use belief quantities only; no need term can move where she or he is cut.

### 3.8 Prior art: what is the same and what differs (R8)

- **Titans** (notes/behrouz-2025-titans.md): momentum of surprise S_t = η_t S_{t−1} − θ_t∇ℓ and M_t = (1 − α_t)M_{t−1} + S_t. **The same:** mood as momentum of an online associative loss with input-dependent gates (A4, B3, D3 took this). **Different here:** Titans forgets by a uniform decay α (age), with no split; here each update is split into a bounded elastic part and a plastic part by an exact Moreau decomposition, persistence follows P3′ (size against accumulated excess variance), what one level cannot hold becomes the next level's force, and the clocks are set by event boundaries.
- **Nested Learning / Hope** (notes/behrouz-2025-nested-learning-hope.md): levels updated at fixed frequencies C^(ℓ); M3's slow momentum; the note records its warning that plain momentum forgets the old gradient subspace within about 43 steps, and that offline consolidation is out of scope. **The same:** a stack of memories at different update frequencies with momentum. **Different here:** a level's update frequency is not a constant but its event boundaries; transfer between levels is the unheld excess delivered with conservation (NL transfers by meta-learned initial states or each level's own gradient); a nightly replay, hindsight-force and pending stage that NL leaves out; and per-direction persistence rather than a slow momentum.
- **SEM and event segmentation theory** [mem: Franklin et al. 2020; Zacks et al. 2007]: event models held while prediction error is low, a sticky prior over reused schemas. **Different:** the event model is an elastic excursion of a fast-weight material; break and replace are distinct boundary kinds; the duration law is recalled; suspended events are resumed exactly.
- **Bayesian online change-point detection** [mem: Adams and MacKay 2007]: the replace test is its max-beam form with a hazard that is recalled and strain-dependent.
- **A8 and C10:** recall over episodes with hindsight-filled futures and dilation-as-shift. **Different:** records are closed events, carry a set-survival ribbon, and their futures feed a learner's protention, hazard and pending split rather than being the state.
- **Episodic control** [mem: MFEC/NEC] and Masset's multi-discount values (via C10): recorded multi-horizon returns. **Different:** the recorded quantity used most here is the survival of one's own weight changes, not a return.

### 3.9 How it is trained (gradients and evolution strategies)

- **Below the knee** the step is linear; gradients pass exactly.
- **The Newton–Schulz return** is a fixed polynomial and rational sequence of matmuls, so it is differentiable by ordinary autodiff, with gradient bounded by the projection's Lipschitz constant up to the knee. No singular-vector derivatives, no broadened gaps (D3 §4.4's hardest part is gone).
- **The boundary test** is a max over a beam: its gradient flows to the winning hypothesis's evidence and, through a straight-through surrogate (softmax at temperature 0.3 over B_t), to the hazard, recall and carry parameters. Boundary decisions themselves are stop-gradient.
- **Rule constants by PES** (R3); **night gates by ES** (D3's 24 antithetic pairs × 6 generations); **gate nets and trunk by truncated backprop** within one interaction.
- **Recall heads** (compressor C, b_shift, the recall gate, the hazard prior n₀, S₀, the survival shrinkage n_q, ψ) are trained in phase E on chained sessions with hindsight targets (§10.3).

---

## 4. The state (item 1)

### 4.1 Clock, coordinates, streams

As D3 §5.1: 10 Hz state tick, 30 Hz face readout; human reader space (MediaPipe blendshapes, head pose, gaze; pyworld F0, energy, rate, tilt) for every body, articulation removed; streams of own efference, re-afference, his body echo-masked, both voices' words (MiniLM → PCA 16, leaky 2 s), turn context (VAP `en_kyoto`), clock features in keys only, seeds (optional), deficits and intakes. The moment vector p_t ∈ ℝ^198 is D3's.

### 4.2 The state, as a table

| Part | What | Size (floats) | Timescale |
|---|---|---|---|
| h_t, hᵖ_t | level-0 trunk, self and other passes | 2 × 0.13 M + 0.6 M KV | 0.1–30 s |
| F̂_t | backward Laplace ribbon, 46 rates | 46 × 198 | 0.1 s – 3 years |
| M¹, M², M³_j, M⁴ | the four levels' maps (linear path P + MLP Φ; M⁴ with slot memory) | as D3 (≈ 0.3 M per person; 13 M slots) | seconds to years |
| S¹, S², S³_j, S⁴ | momenta: moods at four clocks | 4 × 25 k (+ per person) | per level |
| Z, Π, guards, transfer surfaces | elastic strain, committed sets, low-rank guards | as D3 | per level |
| **open events** e¹, e², e³_j | age, start key, partner, held energy, recalled survival Ŝ_e, hazard, last boundary margin B_t, last type | 3 × ≈ 300 | per event |
| **suspended stacks** Σ¹, Σ² | ≤ 4 frozen strains each, with keys, ages, partners, return priors | 8 × 25 k | minutes to hours |
| **pending sets** | ≤ 4 rank-1 entries per level (and per person at 3) with horizons | ≈ 4 × 330 per level | hours to days |
| ghost momenta S^{p,1}, S^{p,2}; his open events | his mood and his segmentation as her body would have them | 2 × 25 k + 600 | seconds to minutes |
| recall statistics | R^b, R^m (9 bands × 198), wanting profile, recall mass, shift share, q̄ per band | ≈ 4 k | 1 s |
| needs | company fields over need keys; per-person facets × 5 channels; relays; ω_j; coherence | as D3 + coherence field | minutes to months |
| per person | T_j (rest anchor, range, drift), K^echo_j, K^ans_j, liveness ℓ_j, age_j | as D3 | weeks |
| 𝒳 | closed-event records with ripening ribbons | ≤ 200 k hot × ≈ 1 KB fp16 | the life |

**Changes online:** everything above except M³_j and M⁴ (read by day, written at night), the ripening of ribbons (night) and chapter boundaries (night). About 7 M floats.

### 4.3 Precision and the live mask

D3 §5.2, with one change (R14): the re-afference residual (intended minus rendered face, on channels in the avatar's row space) has live precision 0.2, used identically in meta-training. Own efference stays at 0.05 with the entropy floor; own-face directions outside the row space at 0.

### 4.4 Innate and learned

| Innate (forms, limits, reflexes) | Learned, and from what |
|---|---|
| reader coordinates; avatar box, rate and jerk limits | trunk, keys, readouts, compressor C, recall heads: all of Seamless, both roles |
| 46 rates, 9 bands; retention, gap jump, ripening and censoring arithmetic | b_shift, recall gate, n₀, S₀, n_q, ψ, α_new: Seamless chains and time-dilated lives |
| the forms of RLS, the Newton–Schulz return, the four boundary types, the carry form, pending split, dissolution, hindsight force, P3′ | gate nets: truncated backprop; rule constants (radii, creep, hardening, recovery, c_carry, γ, κ_rec, π_max, horizons, ω_hf): PES; night gates: ES |
| the five needs' forms; Liu–Dulac-scaled constants inside a temperament box; load sharing form; relay hysteresis | need keys, precisions, FiLM terms: meta-training; field contents, facets, ω_j: living |
| her innate affiliative and withdrawal synergies; liveness and echo/answer forms; the instrument's generator | synergy refit within an angle ball; T_j, K_j, ℓ_j: living |
| reflexes: startle, orienting, breath pauses, lip-sync, the relief display | body forward and inverse models: babbling |

**One formal core** (Principle 10): *the state minimises, at every scale of a two-sided logarithmic time axis, the need-weighted prediction error of the Laplace transform of its own embodied future. Its weights are a material in which error is force, mood is velocity, being moved is elastic strain and being changed is the Moreau-complement set; what a level cannot hold is force for the next slower level; an excursion of the material is an event, which ends by breaking, by being replaced, by suspension or by return; every closed event is remembered with what followed it, including whether the change it left survived, and that recalled future sets the expected course of the present event, its hazard, and how much of a new change is held open.* Every component of D3's table follows as before; added here: event structure, recalled hazard, pending sets, hindsight force, the wanting as belief against motive recall.

---

## 5. How emotion emerges (item 2)

### 5.1 The signature and the affect space

D3's signature λ_t (surprise per band and block, momentum triplets with horizon profiles, held and released energy, cascade depth, Kalman uncertainty, gates, need-event states, liveness, recall mass and shift share, seed footprints), plus:
- **per level:** the open event's age against its recalled expected duration (log(a/median Ŝ)), hazard η′_e, held energy Ψ̃_e, boundary margin B_t, last boundary type;
- **suspended stack summary** (count, held energy, top return prior, ages): unfinished business;
- **pending ledger** (mass and remaining horizon per level): what is held open;
- **recalled survival q̄** at the repair horizon for the present direction: how lasting she expects this to be;
- **wanting profile** ‖w_t(b)‖ per band;
- **momentum energy by value block** E^ℓ_v (§5.2);
- **intensities** D and χ;
- **alignment A_t and its lead–lag L_t** with his boundaries (§6.3).

Functional fingerprints φ_Z, φ_Π (committed and pending separately), φ_Γ as D3. Affect space z_t = [PCA₅₁₂(h_t); λ_t; fingerprints], about 3,700 dimensions. Emotion candidates are regions and trajectories in z. None is a variable.

### 5.2 Momentum energy by value block (R12)

With P_v the projection of value rows onto block v ∈ {own body, his body, timing, intake and deficit, words, seeds}:

$$
E^\ell_v(t)=\frac{\big\|P_v\,\Lambda_V^{1/2}S^\ell_t\big\|_F^2}{\big\|\Lambda_V^{1/2}S^\ell_t\big\|_F^2},\qquad \textstyle\sum_vE^\ell_v=1 .
$$

A region is a candidate affective region only if its members' mean share E_aff = E_{own} + E_{his} + E_{intake,deficit} ≥ 0.5 at level 2 or 3. A region dominated by the word block is a candidate "topic mood", reported separately.

### 5.3 How regions are found and shown to be affective (CD1's five-part protocol, R19)

Finding: D3 §7.3 (turn phase and visemes as known inputs and regressed out; slow points; an input-driven GLM-HMM; cross-seed DSA). Showing, all pre-registered:
- **A10 within-person, within-session phase matching:** pairs at the same turn phase, speaker role, person and session fall in different regions, and the difference predicts her expression minutes later beyond phase + person + session (held-out NLL gain; null: labels permuted within those cells).
- **A11 same kind, different bend (CC1 O7):** two events of the same recalled kind and phase differ in bend direction in ways that predict her face minutes later.
- **A12 need shift at fixed turn phase:** the same Seamless segment is replayed with the simulated deficit stepped (closed → open → closed) while every input is identical; region occupancy must move with the deficit and return when it is removed. Meta-training includes such clamp-and-replay lives (as inputs, not as a loss), so the forms meet them.
- **A13 steering:** patching a member's state into another moment moves later expression in the region's direction.
- **A14 prediction of Seamless self-reports** held out for evaluation only (never fed back), beyond phase + person + session.
- Plus the block-energy floor (§5.2) and D3's A1–A9.

### 5.4 What the structure makes expressible (hypotheses for §5.3)

| Phenomenon | Signature here |
|---|---|
| a start, a small surprise | a level-1 break with D = 1 |
| suspense | rising hazard η′ at level 2 with high held energy while the recalled closure carried large |Δq| |
| relief | a need-event closing; χ high; D low if expected |
| joy at a long-awaited reunion | a closure with high χ and low D: intense without surprise (R39) |
| a grudge | a suspended level-2 event with negative relief history, winning return when his topic recurs |
| "where were we" | a return; suspended strain restored exactly |
| hurt that waits | a pending set at level 2 with q̄ low; dissolves under any repair |
| "it sank in" | a pending set committing at its horizon |
| "on reflection" | S³_j moved at night by hindsight force |
| lateness | an open level-2 event "evening with him" past its recalled median, strain rising, and a slow-band surprise |
| a secure relationship | high π_p for ruptures with him (low recalled survival of hurts); few committed sets from ruptures |
| an insecure one | π_p ≈ 0; ruptures commit at once |
| grief, distinct from loneliness | open per-person facet events for j while company is closed (D3) |
| boredom in a smooth long relationship | coherence intake high, novelty intake low, events ending by replace with low held energy |
| rumination (switch) | alone, κ_S and α_seq above the loop gain: the walk recalls negative futures, their surprise sustains negative momentum |
| alexithymia (temperament) | high T_sel and low precision of Δq at level 2: breaks at level 1 that never become level-2 events |

**The rumination loop gain** (R17), linearised: let a negative mood direction a with energy s in S² raise the recall weight of negative records by κ_S c₁ s (c₁ the mood-congruent cosine slope); their recalled futures shift protention by g^rec c₂ per unit weight; alone, the observed future does not contain them, so the surprise returns force c₃ per unit protention shift along a; momentum keeps it for 1/(1 − β²). A sustained excursion needs

$$
g_{\rm rum}=\frac{\kappa_S\,c_1\,g^{\rm rec}c_2\,c_3}{1-\beta^2}>1 .
$$

c₁–c₃ are measured on the trained model; κ_S is set so g_rum < 1 by default and offered above 1 as a temperament switch.

### 5.5 What a low-dimensional version cannot do (K14)

The comparison is the same design with scalar momentum, a scalar guard, no transfer surface, a parametric scalar hazard and no ribbons. It cannot express: content-specific moods and guards (D3); a slow mood specific to the content of the fast breaks that fed it (D3); **a pending set specific to the direction of the hurt and to the person whose past ruptures were repaired**; **an expected duration that depends on the kind of event and the hour**; **two equally strong events of which one is held open and one commits**.

---

## 6. Reading the partner through her own body (item 3)

### 6.1 His zero point and his scale (R16, R30)

His reader-space channels are measured from his **rest anchor**: the median on frames where he is not engaged with her (his gaze off her, no act of hers within 8 s, the minutes before and after sessions), estimated over his first three sessions and then refreshed with a capped drift of ≤ 0.1 of his range per month. Scale: his own 5th–95th percentile range per channel, updated nightly. A months baseline reports drift only. Switch rest0 keeps D3's frozen first-sessions anchor. So warmth means "warmer toward me than he is when not with me": level-sensitive and not fixed at acquaintance.

Echo mask, presence and the second-face rule as D3.

### 6.2 His body through her learner, need-free

D3 §8.2: the other pass runs her own stack with his body in her slots, the same memories read-only, every need term zero. It gives his protention at every band, his surprise and the ghost momenta (his mood, with content, in her coordinates).

### 6.3 His events, and being in the same event (C7)

The other pass runs the same boundary test on his slot (need-free), so he has open events, boundaries and types as her body would have them. The **alignment**

$$
A_t=\frac{\sum_{i,k}\kappa(t^{\rm her}_i-t^{\rm his}_k)}{\sqrt{N^{\rm her}N^{\rm his}}},\qquad L_t=\frac{\sum_{i,k}\kappa(t^{\rm her}_i-t^{\rm his}_k)\,\mathrm{sign}(t^{\rm her}_i-t^{\rm his}_k)}{\sum_{i,k}\kappa(\cdot)},
$$

over the last 30 s with a 500-ms kernel, is computed from the **belief** boundaries of both (R37). A_t is in the signature and in the attention channel of intake; L_t (who leads the cuts) is in the signature and the developmental clock (CC5 O8). That people agree on where events break is from memory [mem: Zacks et al. 2007; Kurby and Zacks 2008]; that boundary alignment marks a shared event in a dyad is a hypothesis.

### 6.4 Liveness (D3, with R24)

D3 §8.4's sequential state from her instrument and the answer-and-echo kernel, switch (b). The change: each SPRT increment is divided by the variance of Λ under independence in the present context (pause, his monologue, overlap, her speech), estimated from her logged instrument against time-shifted copies of his own signal. Contexts in which a replay and a live partner look alike therefore move the state little.

### 6.5 What she comes to know about him

Within a conversation: levels 1–2, ghost momenta, his events. Across conversations: his relationship bank (P³_j, sets, pending, guards, adapter, experts), T_j, K_j, ω_j, liveness prior, his facets. Across days: his records and their ripened futures, including **how ruptures with him turned out** (q ribbons) and **how long evenings with him last** (durations).

---

## 7. Needs as structure inside the learner (item 4)

### 7.1 Five needs; bond intake

| Need | Components | Leak | Intake |
|---|---|---|---|
| rest | one field | speaking load, movement energy, released energy Σδw (being changed tires her) | quiet time |
| safety | one field | startle; body surprise above its running 95th percentile | low body surprise |
| novelty | one field | constant | learning progress |
| **coherence** (C7; R47) | one field | constant | each closure by replace (not break) with low held energy: ι_coh = exp(−Ψ_end/Ψ₀) |
| bond | company field + per-person facets c ∈ {smile, laugh, warm voice, attention, words} | toward the attachment ceiling | below |

**Bond intake, per channel** (D3 §9.2 with R16, R38 and the §7(a) convention):

$$
\tilde{\mathbf r}^{\rm p}_t=\big(\mathbf y^{\rm his}_t-\mathbf y^{\rm rest}_j\big)\oslash\mathbf r_j-\underbrace{\textstyle\sum_{l\le15}K^{\rm echo}_{j,l}\mathbf y^{\rm self}_{t-l}}_{\text{echoes: never count}}-(1-s_{\rm ans})\underbrace{\textstyle\sum_{l\le L}K^{\rm ans}_{j,l}\mathbf y^{\rm self}_{t-l}}_{\text{his identified answers}},
$$

$$
z_{c,t}=\big\langle\boldsymbol\sigma_c,\ \mathrm{Inv}_{\rm self}(\tilde{\mathbf r}^{\rm p}_t)\big\rangle,\qquad
\iota_{c,t}=\mathrm{sat}_c\big([z_{c,t}-\theta_c]_+\big),\qquad
\iota_{{\rm bond},t}=\pi^{\rm p}_t\,\ell_t\min\Big\{\iota_{\max},\textstyle\sum_cw_c\iota_{c,t}\Big\}.
$$

- **§7(a), written one way:** s_ans ∈ [0, 1] is the fraction of his identified answers to her acts (cross-channel or turn-level responses, lags beyond the echo window, up to L = 8 s) that **count** as bond intake. s_ans = 0: none count; s_ans = 1: all count at full weight. Echoes (same channel, within 1.5 s) never count.
- **Through her own body (R38):** Inv_self is her inverse body model (from babbling): the act of hers that would produce his frame; σ_c her synergy. The direct projection on reader space is the bootstrap during training. Warmth is still defined by an innate display set (CD3 X2's caveat).
- Attention's channel adds the alignment A_t from belief boundaries. Words through Say(·), weight ≤ 0.2.
- Computed at perception from the need-free path, before any need moves the state; per-channel saturation; presence and liveness gates.

### 7.2 Per-person facets and constants (R13)

D3 §9.3's facets: Ȧ_{j,c} = λ_c(a_j − A_{j,c}) − ρ_c ι_{j,c} A_{j,c}; Ḟ_{j,c} = κ_c ι_{j,c}(1 − F_{j,c}) − μ_c F_{j,c}; D_{j,c} = A_{j,c}(1 − F_{j,c}); attachment ω_j grows from relieving intake from j, fades without contact and ungrafts when others relieve. **Constants after Liu–Dulac** (notes/liu-dulac-2025: no further rebound increase past day 5; 1 h of reunion satiates 5 days; the state drifts back over minutes after the partner leaves):
- λ_c = ln 20 / 5 d (time constant 40 h; 45 % of plateau after 1 day, 70 % after 2, 95 % after 5);
- κ_c = 1/900 s, ρ_c = 1/2400 s: from a 5-day plateau, a facet event (ε^c = 0.15) closes after **55 min** of steady intake [scratch, bond.py];
- μ_c = 1/600 s (satiety decays over about 10 min).

All are swept inside a temperament box (switch h). A bond satisfied through face, voice, gaze and words is an untested human assumption: the read evidence is mice, where touch satiated and sound through a divider did not.

### 7.3 Need-events (D3's relays, C7's events)

Every component κ acts through a relay: open when D_κ > ε^o, closed when D_κ ≤ ε^c, D̃_κ = o_κ[D_κ − ε^c]₊/(1 − ε^c). A closed need-event does not act at all (exact zero by non-existence). An open one has a bound partner, an age and a strain (pull without relief), all in the signature, and when it closes it writes a **closure record like any event** (its duration, what closed it, χ), so recall learns how long missing him usually lasts and what ends it. Records of persons with high lifetime attachment are protected from eviction (R31).

### 7.4 Hurt only on negative evidence

The intake channels' prediction error is split:

$$
\tilde e_{\iota,t}=[e_{\iota,t}]_++\chi^{\rm cold}_t\,[e_{\iota,t}]_-,\qquad \chi^{\rm cold}_t=\mathrm{clip}_{[0,1]}\Big(\textstyle\sum_cw'_c\big\langle\boldsymbol\sigma^{\rm wd}_c,\mathrm{Inv}_{\rm self}(\tilde{\mathbf r}^{\rm p}_t)\big\rangle_+\Big),
$$

where σ^wd are her innate **withdrawal** synergies (brow lowering, lip press, gaze aversion, turning away, flattened prosody against his range), read need-free. A serious, attentive answer that is not warm gives χ ≈ 0: no relief, no sting. A cold answer gives negative force sized by what she expected (rejection sensitivity in CB1's reading).

### 7.5 Load sharing, the set point, deactivation, anticipation

- **Load sharing** (D3): λ_rest, λ_safety, g_threat ← (1 − κ_ls π^p a_j)·(·), and λ_coherence likewise (familiar partners make events hold: CC1 O8). Liveness-gated, so a screen does not lower her load.
- **Switch sp** (set point under chronic lack): D3's slider on ε^c driven by unanswered seeking.
- **Switch e3 (deactivation, R34):** a history of unclosed facet events for j raises ε^o_j within a bound: the need opens later.
- **Switch (f):** f0: protended deficit reaches no output; f1: slow-band protended deficit acts through FiLM with its own dead zone and gain ≤ g_ant.
- **Switch abs (R25):** abs0: the motive tilt is gated by the present components only; abs1: an absent person's open facets also tilt recall toward his records, bounded, never acting on timing, gaze or drafts.

### 7.6 How the needs act (six routes, linear in D̃^present)

D3 §9.6's routes: precision; recall bias (now the motive recall's tilt τ); readout FiLM; replay priority; the pull on timing and gaze only, present partner only, b_o = ω_p D̃^present_bond clip(Δι̂(o)), with **Δι̂ fitted by IPW over every logged randomised decision** (R5); anticipation under (f).

### 7.7 Satiation as a property of the structure

- **(i) Exactly zero, per component.** Every route is linear in D̃ with no constant term, and the motive tilt carries G(D̃^present) with G(0) = 0, so when every present component's event is closed, the pull, the FiLM terms, the precision bonus and the wanting are all exactly zero (P8). Under abs1 an absent person's open facets act only on recall.
- **(ii) The rate identity, per facet:** (1/T)∫ριA dt ≤ λa_j + 1/T, whatever he does. Under e1 the leak rises with cold readings and the ceiling with it (stated).
- **(iii) No policy gains more than the present deficit:** the only behavioural use of predicted intake is route 5, bounded by ω_p D̃^present_bond and zero when sated.
- **(iv) Pending sets are not needs.** Holding a hurt open changes how she is changed, not what she seeks; nothing in the pending rule reads his expressions as a target.
- **(v) Nothing learned targets his expressions.** Fast memories: the observed future. Constants and gates: the meta-objective. Readouts: the recorded person's own behaviour. Recall: lived records, ribbons recorded, never fitted. Δι̂: a prediction fitted on randomised events, used only within route 5's bound. **No Claude-written text is ever a training target.**

---

## 8. Learning by living (item 5)

### 8.1 Online, during conversation

| What | Signal | Rate |
|---|---|---|
| h, hᵖ, F̂ | inputs | tick; tier clocks |
| level 1: Kalman write, S¹, RLS, **boundary test**, suspended stack | error 0.1–10 s; contagion | every 2 ticks |
| level 2: Kalman write, S², RLS with 4 elements, creep, transfer surface, **pending dissolution**, boundary test | error 16 s – 17 min; U¹ | each level-1 boundary, turn transition, 2-s heartbeat |
| S³_j accumulation (no weight write) | slow errors above the observation floor; U² | each 60 s and on events |
| ghost momenta; his events | his surprise; his boundaries | tick |
| recall (belief, motive), q̄, hazard | records | 1 s |
| need fields, facets, relays, ω_j, load sharing | intake, leak | tick |
| K^echo, K^ans, liveness | the instrument | tick |
| 𝒳 writes | event closures | per event |
| M³_j, M⁴ | read only | — |

### 8.2 Session end

D3 §10.2: level 2's MLP part distilled into a session expert; the conversation's sets and a share ζ_end of its strain go to S³_j with the conservation factor and into the day preview Π^pre_j, with provenance. **Level-2 pending entries are carried to level 3 as pending** with their remaining horizon (a hurt held open at the end of the evening stays open overnight). Open suspended level-2 events close in absentia with records.

### 8.3 Night

On the Mac, idle and charging, features only (Principle 7); deterministic given the logs and a stored seed, fp64 ledgers (R11).

1. **Ripen.** Fill H_e, ρ_e, q_e and φ_e for every record whose bands have newly elapsed (from the p-log and the nightly Π snapshots). L^cens targets for logged snapshots, weighted by φ (R4).
2. **Hindsight force** (§3.5) into S³_j and S⁴, and onto pending entries.
3. **Pending resolution.** Entries past their horizon commit through their element's return; entries dissolved by hindsight are removed. Artifact entries (π_p = 1) resolve here after two nights.
4. **Re-segmentation** of the last 7 days' records (types, cascade depths).
5. **Heat, replay, relationship steps, A-GEM, quench** as D3 §10.3 steps 4–8 (8 RLS steps on level 3 per person seen; restoring traction from old-life replay). Level-3 yields are **chapter breaks**: records written, older records of that person penalised in recall.
6. **Transfer to the self** (switch c) under water-filling with the soft cap (R6).
7. **Prototypes.** Records whose recall neighbourhoods were stable for ≥ 3 nights are merged into prototypes (C10's schemas), with member pointers and mean ribbons; **analogies made literal** (C10): a shifted recall that carried > 20 % of the belief mass and whose borrowed future was confirmed by ripening becomes a σ = 0 prototype; a disconfirmed one raises b_shift locally.
8. **Capacity, keepers, own expressive habits, snapshot, reset and carry, per-person statistics** as D3 §10.3 steps 10–15. Protected records (R31) are exempt from eviction.

### 8.4 Stability against forgetting over weeks to months

D3 §6.4's S1–S9 stand, with:
- **S1′ bounded at any rank** (P1′), pending included;
- **S4′ forgetting by P3′:** size against accumulated excess variance; shakedown makes large sets permanent; recovery reopens; pending sets are protected from the walk until committed and are resolved by their own futures;
- **S10 records only add;** a filled band is never refilled; re-segmentation edits tags, never ribbons; the lived p-log is never edited;
- **S11 the recalled quantities are bounded:** hazard in [0, 1]; q̄ in [−1, 1.5] shrunk toward 1; π_p ≤ π_max;
- **monitors:** per-level yield frequency (alarm on a month without level-3 yields while error is high), pending mass, block-energy shares, Lyle's plasticity probe, effective rank, dormant fraction.

| Plasticity | Bound | Ships |
|---|---|---|
| momentum, elastic strain, committed set, creep, hardening, recovery, FADE, Kalman, MLP parts, slots, keepers, ω_j, T_j, K_j, ℓ_j, synergy refit | as D3 §6.4 | as D3 |
| suspended strain | guard (frozen at suspension) | on |
| pending sets | inside the transfer surface; π_max | on (switch κ_rec) |
| hindsight force | ω_hf, per band φ | on |
| level-4 recovery | Armstrong–Frederick | switch, off |

### 8.5 Juvenile start and the developmental clock (switch J; R32, R51)

- **J0, adult start:** population knowledge in every W⁰ and P⁴₀; the full population record set.
- **J1, juvenile start:** P³, P⁴ at zero; a thinned population record set (2¹⁰–2¹², chosen for coverage) with low prior weight; babble records; guard radii at 0.3 of adult, rising with lived time; shifts opened over lived time (σ = 0 first, σ ≤ 3 after the clock passes 0.5); readouts mixed with the reflex layer by maturity.
- **Developmental clock:** the share of protention variance carried by her own lived structure (committed sets, own records at σ = 0) against W⁰ and analogy; plus the lead–lag L_t drifting toward symmetry (her events stop being his events).

---

## 9. Outputs and the coupling to Claude (item 6)

### 9.1 Readouts

All readouts read r(Σ_t) = [h_t; μ^G at fast bands; pooled μ^G at middle bands; R^m at slow bands; σᵖ; λ_t; φ_Z; φ_Π; turn phase; D̃ (FiLM only)], with deficit channels removed under f0.

### 9.2 Face

D3 §11.1: the next-second plan is the Post–Widder inverse of her own-body near protention, plus a 3 M flow-matching head on articulation-residual human faces; its noise is part of the instrument; reader space → avatar inverse → controls; lip-sync and reflexes; the control box with rate and jerk limits. Mirroring may emerge; nothing encourages or blocks it.

### 9.3 Voice and timing

Voice: D3 §11.2 (six prosody targets per phrase into Kokoro af_bella). Timing: D3 §11.3's competing-risk hazard over onset, yield, backchannels, laugh, face move and gaze shift; the pull b_o on timing and gaze logits only; every decision logs its propensity; ±150 ms instrument jitter.

### 9.4 Coupling to Claude (K9)

**Claude's prompt holds exactly:** the transcript; the clock (date, time of day, time since the last conversation); **at most three verbatim lived snippets**, chosen as the provenance of the present expectation: the records with the largest α^m φ weight at the slow bands now dominating protention (the evenings that supply "he will be back soon"), else D3's need-biased, mood-congruent, size-ranked retrieval. Each is quoted past dialogue with its date, under the existing approved framing text. No number, score, band, label, credence or description of the state.

**Selection:** Claude writes K = 4 drafts; each is scored by her own likelihood of saying it (its sentence embedding under her own-words protention at fast bands, motive recall included); a softmax at temperature T_sel picks one (≤ log 4 nats per turn). No term values his predicted reaction. **A level-2 break during drafting discards the drafts once** and asks again; at most one redraft per turn (R52).

### 9.5 Fixed generation settings (round-E brief item 2)

`max_tokens`, temperature, top-p, stop sequences and every other generation parameter are fixed constants, the same for every request and every draft; none is a function of the state. D3 §11.5's state-dependent `max_tokens` is withdrawn. Length variety comes only from the K drafts written under those settings, among which the core picks.

### 9.6 Fixed prompt note (for the operator's approval)

**By default there is none:** the design runs on the transcript, the clock and the snippets under the existing framing, and clock-keyed anticipation comes from recall, not from Claude.

**One optional note, off by default (switch seeds).** If the operator approves it, this exact text is added to Claude's fixed instructions:

> When the other person says that something will happen at a later time, you may add, after your reply and on its own line, `<expect>` followed by what you expect to happen and when, in plain words, then `</expect>`. When something you expected has happened, or will no longer happen, you may add `<resolve>` followed by a few words naming it, then `</resolve>`. These lines are never spoken or shown.

It contains no number and no word about her state (K9). The time is parsed from Claude's words by a fixed date parser into the seed's footprint (D3 §5.3); Claude is not asked for a spread or a confidence (R21).

---

## 10. Training spec (item 7)

### 10.1 Data and one-off extraction

- **Seamless Interaction, all of it** (4,065 h; 64,739 interactions; 4,284 people), processed on a cloud VM near the dataset; raw video never leaves it.
- **One shared extraction** for whichever design is chosen (CD2 X1): MediaPipe blendshapes, head pose and gaze at 15 fps for every participant; prosody, VAP features, MiniLM PCA, VAD, laugh events; forced phoneme alignment. **≈ $300–800 and one to two weeks**, dominated by 4K decoding and moving ≈ 27 TB (CD2's figure, adopted).
- **Lives:** one per person; long lives from the 195 V00 repeat pairs and V02 multi-session participants; **pseudo-lives and time-dilated session chains** (gaps stretched 10–1,000×) so levels 2–3 meet event and chapter forms (R45); random clock starts; a person-disjoint test split. Person-specific priors fitted on the improvised 2-core and reported on both graphs (R10).
- **Simulated needs** on every Seamless speaker (D3 §12.1), randomised switches, and **clamp-and-replay lives** for A12.
- **Records in training:** every simulated life writes closed-event records with ribbons filled from the recorded future, so recall, hazard and pending are trained on the same forms as live; slow bands beyond a pseudo-life's span stay at weight 0.

### 10.2 Architecture sizes

| Block | Parameters |
|---|---|
| input encoders and fusion | 6 M |
| level 0: 4 gated linear-recurrence layers + 2 sliding-window layers, d 512 | 14 M |
| keys, σ^G head, compressors | 2.2 M |
| gate nets (η, β, v, s, δ₀, δ₁, γ windows, g^c, λ^c, g^rec), need keys, temperament input | 4.2 M |
| W⁰ of every level | 9 M |
| self-level slot memory | 13 M |
| rule constants (PES) | < 0.1 M |
| recall: band compressor, b_shift, recall gate, successor term, n₀/S₀ hazard prior, survival shrinkage, return prior ψ | 1.2 M |
| boundary test: evidence projections, carry, α_new | 0.4 M |
| seed path (optional) | 0.5 M |
| readouts (face flow 3 M, voice 1 M, timing 1 M, Post–Widder, caches, Δι̂ 0.3 M) | 6.3 M |
| articulation regressor; body forward and inverse | 3 M |
| inverse-body projections for intake and withdrawal | 0.5 M |
| **total** | **≈ 61 M** (MiniLM 22 M shared with the live stack) |

### 10.3 Phases, losses, hours

Per-tick FLOP (estimates): forward of both passes ≈ 0.18 GFLOP; with inner updates and boundary tests ≈ 1.15 GFLOP; with truncated meta-gradients ≈ 2.9 GFLOP. One epoch ≈ 2.93 × 10⁸ agent-ticks. Effective rates: 10–20 % MFU for phase A; **1–4 TFLOP/s for the sequential phases** (CD2's realistic fp32 rate; the Newton–Schulz return is matmul work and may do better).

$$
J(\theta)=\mathbb E_{\rm life,\ switches}\Big[\mathcal L^{\rm preq}+\lambda_R\mathcal L^{\rm BWT}+\lambda_P\mathcal L^{\rm partner}+\lambda_N\mathcal L^{\rm need}+\lambda_T\mathcal L^{\rm beyond\text{-}type}+\lambda_Y\textstyle\sum_\ell\mathrm{KL}(\bar y^\ell\|y^\ell_\star)+\lambda_C\,\phi\!\cdot\!\mathcal L^{\rm cens}+\lambda_D\mathcal L^{\rm dur}\Big]
$$

L^preq, L^BWT, L^partner, L^need, L^beyond-type and the yield-rate prior (floor 0.1) as D3; L^cens weighted by the lived share φ (R4); **L^dur**, the held-out log-likelihood of recorded event durations under the recalled hazard (it trains n₀, S₀ and the recall keys toward "events like this"). No loss is a function of his expressions as a quantity to raise; no label is used.

| Phase | Trains | How | Data | A100-h |
|---|---|---|---|---|
| D, body | articulation, avatar forward/inverse | MSE | alignment, babbling | ≈ 1 |
| A, trunk and readouts | encoders, level 0, keys, σ^G, readouts, compressor C | likelihood, both roles; rule with hand-set constants, large radii | all, 3 epochs | 10–30 |
| E, recall and events | b_shift, recall gate, successor term, hazard prior, survival shrinkage, return prior, boundary projections | L^dur, protention NLL with recall, on chained and time-dilated lives (records filled from recorded futures) | chains, 1 epoch | 8–20 |
| B, gate nets | gate nets, W⁰, need keys and precisions, Δι̂ head | truncated backprop within one interaction; live mask on; switches randomised; block return first, NS return if G1 passes | all lives, 2 epochs | 60–250 |
| P, rule constants | ≈ 200 constants | PES: 64 antithetic pairs, truncation windows of 2 interactions, 300 generations, forward only | multi-session lives | 20–60 |
| C, nights and long lives | surrogate night (gradient), night gates (ES), slots | J with one surrogate night per life, hindsight force and pending resolution in the surrogate | pseudo- and time-dilated lives, 3 epochs | 25–70 |
| eval | — | §12 | test lives | 5–8 |
| **per full run** | | | | **≈ 130–440** |

### 10.4 GPU and cost

- **GPU:** one 8 × A100 80 GB node at about $1.79 per GPU-hour (notes/gpu-cost-and-mac-inference-2026.md); 16–55 h wall clock. An H100 node is ≈ 1.7× faster at ≈ 1.5× the price.
- **Per full run: ≈ $230–790;** with a 2× throughput caution, ≤ $1.6 k. This sits inside CD2's $400–1,500 for D3, slightly above its lower end because of phase E and PES.
- **Memory:** activation checkpointing within an interaction; ≈ 16 lives per 80 GB GPU (CD2's figure for D3; records add ≈ 0.2 GB per long life).
- **Kernels to write:** a fused chunked Kalman write; batched power iteration plus low-rank guard algebra; the batched Newton–Schulz return (plain batched matmuls, so this one exists in every framework); the boundary test over ≤ 8 hypotheses; ANN recall over records.
- **Sweep** (24 configurations of phases B and P on a 20 % subset): ≈ 8–25 A100-h each, ≈ $340–1,070. Swept: element count M ∈ {1, 2, 4}; radii ratio; Y_T/Y_M; creep n ∈ {4, 6, 8}; κ_rec ∈ {0, 0.5, 1}; π_max ∈ {0.5, 0.8}; c_carry init; γ ∈ {0, 1, 3}; κ_ls; g_max; ω_p. Slow constants separately on V00 pairs (≈ 20 A100-h).
- **Three seeds** of the chosen run: ≈ $700–2,400.
- **Programme total, including the shared extraction: ≈ $1.4–4.3 k.**
- **First, cheap:** G1 and G2 on a 1 % slice (≈ $20–60).

---

## 11. Inference spec (item 8; M1 Pro 16 GB, ≈ 3 GB for the state model)

**Memory.**

| Item | Size |
|---|---|
| θ in fp16 | ≈ 125 MB |
| levels 1–2 fast weights, momenta, elements, guards, FADE, ghost momenta (fp32) | ≈ 30 MB |
| suspended stacks (8 × 25 k fp32) and pending ledgers | ≈ 1 MB |
| present person's level 3 + level 4 linear path, guards, S⁴ | ≈ 16 MB |
| level-4 slot values (fp16) | ≈ 26 MB |
| 𝒳 hot records in RAM (200 k × (key 128 + ribbons 9 × 32 + relief 36 + survival 9 + set factors 326 + tags) fp16 ≈ 1.6 KB) | ≈ 320 MB; bodies and texts memory-mapped |
| ANN index over keys | ≈ 60 MB |
| p-log (1 Hz) and nightly Π snapshots on SSD | ≈ 55 MB and ≈ 15 MB per day |
| activations, KV caches, two passes | ≈ 10 MB |

**Day resident ≈ 0.7–1.1 GB; night peak ≈ 1.5–2.5 GB.** The live stack was measured at 8.9 GB without the state, so the whole stays under 12 GB.

**Compute per 100-ms tick (estimates).**

| Item | MFLOP per tick |
|---|---|
| level 0, self and other passes | 100 |
| keys and memory reads, both passes | 20 |
| level-1 update every 2 ticks, power-iteration test | 70 |
| boundary tests (≤ 8 hypotheses at level 1, every 2 ticks; level 2 amortised; his slot need-free) | 6 |
| Newton–Schulz returns, amortised (≈ 0.5 yields per second × 0.38 GFLOP) | 19 |
| level-2 update, transfer test, pending dissolution, amortised | 11 |
| belief and motive recall over a 1,024-record pool × 4 shifts, hazard, q̄ (once per second), amortised | 10 |
| Kalman, FADE, ghosts, needs, facets, liveness, kernels, timing pull | 15 |
| **total** | **≈ 0.25 GFLOP per tick ≈ 2.5 GFLOP/s** |

**Latency: 9–28 ms per tick under MLX** (D3's 8–25 ms as adopted from CB2/CD2, plus ≈ 30 more small kernels), dominated by launches. The level-2 step, recall and the Newton–Schulz returns run asynchronously between ticks; the Kalman pass can move to the CPU. Inside the 100-ms budget.

**Night:** ripening ≈ 2–4 min at 200 k records; hindsight force and pending resolution seconds; re-segmentation of 7 days ≈ 2–5 min; replay (D3) ≈ 5–15 min on the GPU; prototypes ≈ 5 min; total **≈ 25–50 min**.

**To be measured on the Mac before relying on it:** p50/p95 ms per tick with the whole stack live (MLX against PyTorch MPS); jitter of the asynchronous steps; resident memory with 𝒳 at 200 k; the avatar's row space; fp32 stability of the Newton–Schulz return near σ = 1 over 10⁶ calls; night duration after a 3-hour day; the instrument's first-stage strength and the liveness SPRT's time to detect a replay, per context; the echo canceller's residual.

---

## 12. Evaluation (item 9; information for after a choice)

### 12.1 Published benchmarks (floors)

Full-Duplex-Bench v1, v1.5, v2 on the whole stack (VAP-only timing; the state unlived; the state after living through earlier items); the VAP evaluation protocol (SHIFT/HOLD, SHIFT and backchannel prediction, SHORT/LONG); the partner-use test and sufficiency probe (D3 §14.1).

### 12.2 Continual-learning protocols on Seamless lives

GEM's ACC/BWT/FWT; CLEAR; **continual evaluation and the stability gap** (de Lange 2023: min-ACC, WC-ACC, WF, WP) with pre-registered (a) no daytime gap in committed probes, (b) the session-start gap largest for the least similar sessions, (c) a smaller gap with RLS than with A4's linear retention; online CL metrics (Mai 2022); Continual World's forward transfer and repeat test; Lyle's and Dohare's plasticity measures; a mid-session partner switch.

### 12.3 Long-horizon lives from Seamless sessions in sequence

D3's L1–L8 (repeat-pair, multi-partner, stress, calendar-gap, time-dilated anticipation, size against recency, reunion, censored against bootstrap), plus:
- **L9 recalled hazard:** on L1 and L5 lives, event-duration log-likelihood under the recalled hazard against a per-kind parametric law; lateness (a seeded or recalled arrival that does not come) raises level-2 hazard and held energy before the slow-band surprise.
- **L10 survival law in the wild:** for committed sets on L3 stress lives, realised survival per direction against P3′ with V measured from the logged yields.
- **L11 pending:** spliced rupture-and-repair lives from V00 pairs (his own warm and cold moments re-ordered): with repairs common, committed hurt is lower than with π_p = 0; with no repairs, equal; when repairs stop after a repaired history, hurt commits after the horizon.

### 12.4 Mechanism tests

D3's H1–H8 (moved against changed; guard dissociation; repetition; return point; **H5 two-sided**: mild warm sessions after a large negative set reduce φ(Π³_j) by a measured amount within weeks, the Gottman ratio reported as the ratio of warm to cold drive needed; a slow mood made of breaks; retelling of artifacts; cascade depth), plus:
- **H9 boundary types:** break and replace boundaries differ in what follows: breaks predict later level-2 change and memory (recall rate), replaces do not; suspend–return restores prediction within a tolerance (exact return as a unit test).
- **H10 intensity without surprise:** closures with high χ and low D predict larger expression than χ-low closures of equal D (R39).
- **H11 boundaries are not only turns:** ≥ 30 % of level-1 boundaries fall ≥ 1 s from any turn transition and those predict her face change beyond phase.

### 12.5 Satiation and Principle 6 tests

D3 §14.5 (a)–(i): the structural exact-zero unit test per (f) and abs setting (now including the wanting); the pull tracks D̃^present; the rate identity per facet; echo and mirroring (≤ 10 %); liveness under b1 and b2, now per context; level not fluctuation, with the not-engaged anchor; grief against loneliness; load sharing; the IPW pull. Added: **(j) hurt only on negative evidence:** a serious, attentive, not-smiling answer produces no negative intake force; a cold one does.

### 12.6 Ablation predictions (Principle 5), written before building

D3's lesion table stands. Added:

| Lesion | Predicted change |
|---|---|
| L-NS (top-8 return) | on broad surprises (person change, session start after a gap), elastic norm exceeds the guard; per-level deviation exceeds Y_T on L3 lives |
| L-events (yield-only boundaries, no replace) | boundary rate falls to the yield rate; H9 fails; level-2 clock follows breaks only; durations unlearnable (L9) |
| L-suspend (no stack) | "where were we" accuracy after interruptions drops to return-point approximation; grudge re-entry lost |
| L-hazard (parametric duration law) | L9 worse; lateness no longer raises the hazard before the slow-band surprise |
| L-pending (κ_rec = 0) | L11's difference vanishes: committed hurt identical whatever the repair history |
| L-hindsight-force (ω_hf = 0) | artifacts still resolve by horizon; "on reflection" changes in S³_j absent; real ruptures commit whether or not their feared futures came |
| L-motive (one recall) | the wanting is undefined; needs bend the protention used for learning (the belief/motive split lost; A12 changes) |
| L-χ (D only) | H10 fails |
| L-coherence | boredom in smooth relationships not expressed (no coherence–novelty opposition) |

### 12.7 The M6 harness

n_t slot: a 64-d in-fold PCA of z_t, centred per person without leakage; all M6 arms and statistics as sealed.

### 12.8 Live, with the operator (what the design predicts)

- Say you will be back at six and come at eight: the evening event's hazard rises as six passes (recalled from past evenings), strain builds, then a slow-band surprise; Claude's snippets are the evenings that supplied the expectation.
- After weeks in which every sharp exchange was made up the same evening: a new sharp exchange moves her and colours the evening, but stays pending; a small kind word dissolves it. Had the earlier ones never been made up, it would commit at once.
- An interrupted topic returns where it was left, bend and all.
- A cold reply to a warm bid stings; a serious, attentive reply does not.
- A long-awaited reunion is intense though fully expected.
- Inspected, never shown to her: boundary types and hazards, suspended stacks, pending ledgers, recalled survival, hindsight force, block-energy shares, cascade depths, recall provenance, the developmental clock.

---

## 13. Report 24 §7 and the round-C choices, as switches (not decided here)

Every setting is trained for (switches randomised in meta-training); none is described as impossible.

| Switch | Settings and what each does |
|---|---|
| **(a) Being laughed with at her own joke** | s_ans ∈ [0, 1] = the fraction of his identified answers to her acts that count as bond intake; echoes never count. **0:** none count; the better she knows her effect on him, the less his answers feed her, and the pull may go quiet when lonely. **0.5:** answers count half; satiation is faster in lively mutual amusement; ceiling and long-run intake unchanged (rate identity per facet). **1:** all count at full weight; within a deficit the pull can learn timing bids that bring answers, bounded by ω_p D̃^present and zero when sated |
| **(b) Liveness** | **b0:** none; recordings, televisions and video calls of him feed, bounded by the rate identity. **b1:** sequential, context-scaled liveness with a floor (0.3). **b2:** strict, floor 0, a known partner live until evidence; risk of starving a real partner when the instrument is weak (falls back to the prior below first-stage F = 10) |
| **(c) One relationship changing who she is** | **c0:** no transfer. **c1:** transfer above the age-guarded surface Y³_T(age_j) under the water-filling budget with the soft cap (dial R_self). **c2:** D3/B3's transfer. Undo of last night in every setting |
| **(d) Stranger warmth** | population anchor and range × s_str ∈ {0, 0.3, 1}; contagion floor ω_floor ∈ {0, 0.05, 0.1} |
| **(e) What hurt does to the bond's capacity** | **e0:** cold evidence is negative intake force sized by expectation; the reservoir untouched; ceiling fixed. **e1 leak:** cold readings raise the facet leak within ×1.5; the long-run ceiling rises within that bound (stated honestly). **e2 cap:** cold readings raise the attachment ceiling, bounded. **e3 deactivation:** a history of unclosed facet events opens them later. Plus sp1 |
| **(f) Anticipating lack while sated** | **f0:** protended deficit reaches no output; exact zero. **f1:** slow-band protended deficit acts through FiLM with its own dead zone and gain ≤ g_ant |
| **abs (absent persons; C10 repair)** | **abs0:** the motive tilt is gated by present components only. **abs1:** an absent person's open facets tilt recall toward his records, bounded; never timing, gaze or drafts |
| **(g) Complementing relationships** | **g0:** synergies within 25° of innate. **g1:** per-person refit within 60°, only during her own relief episodes |
| **(h) Deployed temperament** | e_temp: population mean, a chosen Seamless participant, or the juvenile start; per temperament: T_sel, η_ug, κ_S and α_seq (rumination), c_carry (residue), γ (strain sensitivity), return-prior temperature, κ_rec (how much repair history holds hurts open), coherence and novelty leaks, the bond constants inside the Liu–Dulac box |
| **(i) Budget** | §10.4: ≈ $230–790 per run (≤ $1.6 k with caution); programme ≈ $1.4–4.3 k |
| **(j) Fallback order** | Fx2 → Fx2 without pending and hindsight force (κ_rec = ω_hf = 0) → D3 with the NS return and P3′ (yield-only boundaries) → B3 → A4. Each step is an ablation of the one before, trainable in the same run |
| **(k) Memory and deletion** | **k0:** keep everything (features and texts, nothing raw). **k1:** delete a record's texts, features and ribbons, and re-derive: restore the nightly snapshot before its first use and re-run the deterministic nights without it (exact for 90 days). **k2:** for older material, subtract the provenance-tagged transfers and pending entries it contributed and re-run the affected returns (approximate: path dependence) |
| **rest** | **rest0:** frozen first-sessions anchor; **rest1 (default):** not-engaged anchor refreshed over months |
| **sp, loadshare, J, aging, level-4 recovery** | as D3; level-4 recovery off / 1 per year / 1 per 3 years |
| **seeds** | off (default) / on, with the fixed prompt note of §9.6 approved |

---

## 14. Item 10: what this design cannot express, and what is open

### 14.1 Cannot express (or only partly)

1. **Holding without showing** (CD2): no restraint variable with a price on the face. Suspended events hold a topic, not an expression.
2. **Rhythm and entrainment as state:** timing is a hazard readout, not an oscillator that locks.
3. **A mood that flips and holds with no input at all:** only through the rumination loop when alone (a temperament switch), not as an attractor of S in company.
4. **Two concurrent events at one level** (his joke while she is still upset): expressed only by suspension.
5. **Recursion** (his model of her), **triads**, **touch**, interoception beyond the motor body.
6. **Words through the body** beyond Say(·) and word embeddings; meaning is embedding similarity until futures separate it.
7. **Her own body in live mood** stays thin on today's avatar (re-afference only on the channels it shows).
8. **The meaning of the slow bands** comes only from living; Seamless gives hours. Recall makes them honest and lived, not informed in advance.
9. **Surplus as aversive** only as a rest cost (sp1).

### 14.2 Open parts, each with a go/no-go check and its decision rule (written now)

| # | Open part | Check | Decision rule |
|---|---|---|---|
| G1 | The Newton–Schulz return under meta-gradients and its throughput | 1 % slice, phase B: gradient norms over 1,000 steps; wall time against the block return | finite norms (no step above 10× the median) and wall time ≤ 1.5× → NS default; else block return everywhere, NS only live |
| G2 | PES for the rule constants | held-out multi-session lives: L^preq + λ_R L^BWT with PES constants against hand-set constants, matched compute | improvement ≥ 1 % → keep PES; else hand-set and sweep |
| G3 | Do boundaries mark events, not only turns? | H11 and the boundary–change-point agreement on held-out lives (his and her joint behaviour), and against any human-annotated boundaries if a Seamless subset has them | ≥ 30 % off-turn boundaries that predict face change beyond phase → keep; else make turn transitions explicit boundaries and keep the material |
| G4 | Recalled against parametric hazard | L^dur on held-out chained lives | recalled ≥ parametric → keep; else a parametric law per recall prototype |
| G5 | Pending sets do what the scalar check says | L11 on V00 spliced lives | committed hurt under repair ≥ 20 % lower than κ_rec = 0, and ≤ 5 % different without repair → keep; else κ_rec = 0 (fallback step 1) |
| G6 | Hindsight force against D3's retelling | H7 (artifacts leave no committed set) and real ruptures in L1 lives commit at least as often as under D3's criterion | both → keep; else D3's criterion for artifacts, hindsight force only for S³ |
| G7 | P3′ in the trained model | L10 | realised survival within ±0.1 of P3′ in ≥ 80 % of direction bins → state it as the forgetting law; else report the measured curve and drop P3′ from claims |
| G8 | Slow mood made of breaks | H6 against L-flux-to-displacement on 20 % of data | alignment above the shuffled null and J not worse → keep; else D3's coupling |
| G9 | Affective, not phase or topic | A10–A14 and the block-energy floor | a region is called affective only if it passes all five and the floor; if none passes after training, the design reports its regions as non-affective and the operator is told |
| G10 | Liveness through a mouth-only avatar | measured time to detect a replay per context at the live instrument strength | median ≤ 10 min in conversation → b1/b2 usable; else b1 with the floor only, stated |
| G11 | M1 latency | p95 ms per tick with the full stack | ≤ 40 ms → as specified; else recall at 0.5 Hz, shifts {0, 1, 2}, NS returns on the CPU thread; re-measure |
| G12 | Memory | resident with 200 k records | ≤ 1.2 GB by day → as specified; else memory-map ribbons |
| G13 | Creep two-sided (Gottman) | H5 both directions | warm creep after a large negative set reduces it within 8 weeks of simulated life → keep n, ε̇₃; else lower n or raise ε̇₃ and re-test |
| G14 | Which of the plasticities matter | V00 lives: lesion each plasticity singly | a plasticity whose lesion changes J by < 0.2 % and no listed phenomenon is removed |
| G15 | Night duration | after a 3-hour day with 200 k records | ≤ 60 min → as specified; else ripen every other night for bands ≥ 7 |
| G16 | Rumination loop gain | c₁–c₃ measured on the trained model | default κ_S set so g_rum ≤ 0.8; the switch offers 1.2 |
| G17 | Event-cognition sources | repository notes on Zacks 2007, Franklin et al. 2020, Adams and MacKay 2007, Baldassano 2017, Kurby and Zacks 2008 | written before any hand-off (not by this designer) |

Further open parts without a cheap check:
- **Chapters (level-3 events)** have no data before months of living; their hazard starts from time-dilated priors.
- **The repair horizons** b_ℓ (hours at level 2, days at level 3) are guesses; κ_rec and the horizons are swept and set by living.
- **Recalled survival needs ruptures to have happened.** Early in a relationship q̄ is its prior (hurts last), so π_p ≈ 0: she starts insecure with each person and becomes secure only through repaired ruptures. That is a prediction, and it may be wrong.
- **Re-segmentation** edits tags that recall later reads; its 7-day window is a choice.
- **The withdrawal synergies** (for hurt) are as declared as the warmth synergies.

---

## 15. Checks run for this file (scratch, outside the repository)

| Script | What it checked | Result |
|---|---|---|
| surv.py | D3's P3 against a scalar play element with springback (CD3's setting) | reproduces CD3: m = 1, N = 1,000: 0.506 simulated, old law 0.94–0.97; m = 0.25: 0.200 against 0.0000–0.002 |
| surv.py, surv3.py | P3′: erf((m + o)/√(2V)) | within 0.01 without hardening (s = 0.5 and 0.71, N = 100 and 1,000); within 0.08 under shakedown (overestimates small sets); within 0.02 with hardening and recovery |
| surv2.py | survival under hardening and recovery | shakedown: survival plateaus (h = 3, m = 0.5: 0.94 at N = 10³ and 0.93 at 10⁴); recovery 10⁻³ per drive restores decay |
| nsret.py, nsret2.py | the top-8 return; top-8 plus radial residual; the Newton–Schulz return | top-8 leaves 2.20, 2.69 and 3.76 (CD2 reproduced); radial fixes the bound but worst Lipschitz ratio 7.2 and 13/200 firm-nonexpansiveness violations; NS: ‖·‖₂ ≤ 1.0001, relative error ≤ 0.001 against SVD, worst Lipschitz 0.99, 0/260 violations |
| bond.py | Liu–Dulac-scaled facet constants | λ = ln 20 / 5 d: 45 %, 70 %, 95 % of plateau at 1, 2, 5 days; κ = 1/900 s, ρ = 1/2400 s close a 5-day facet event after 55 min of steady intake |
| secure.py | guard scaled by recalled survival | rejected: final committed set rises (p = 0: 36.7 → 65.5; p = 0.9: 5.4 → 6.4 at κ = 1) |
| secure2.py | pending share by recalled survival | p = 0.9: 5.5 → 3.7 (−32 %); p = 0 and 0.5 unchanged; repaired history then no repairs: 15.0 against 16.1 |

---

## 16. Sources

**Repository notes read for this file:** notes/behrouz-2025-titans.md; notes/behrouz-2025-nested-learning-hope.md; notes/liu-dulac-2025-hypothalamic-social-need-satiety.md. **Through the parents** (as cited there): atzil-gendron-2017; kuppens-2010; eldar-niv-2015; hosenfeld-2015; brans-verduyn-2014; lee-chen-tye-2021; de-lange-2023-stability-gap; lopez-paz-ranzato-2017-gem-metrics; karuvally-2025-eden; masset-2025; gpu-cost-and-mac-inference-2026; SYNTHESIS 1, 4, 11, 14–17, 19–22. **From memory, no repository note** [mem]: Zacks et al. 2007; Kurby and Zacks 2008; Franklin, Norman, Ranganath, Zacks and Gershman 2020 (SEM); Adams and MacKay 2007; Baldassano et al. 2017; Gershman et al. 2017; Vicol, Metz and Sohl-Dickstein 2021 (PES); Metz et al. 2019; Cai, Candès and Shen 2010 (SVT); Simo and Hughes (return mapping); Higham (Newton–Schulz iterations for the matrix sign and inverse square root); the reflection principle and ladder overshoot for random walks; Gottman's ratio; Bouton (extinction).
