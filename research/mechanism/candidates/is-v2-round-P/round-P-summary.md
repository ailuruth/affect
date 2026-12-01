# Round P summary: solitude and the entrained day deepened; an emitted probe and a trust lens added; none dropped

Written 2026-12-01 by a separate writer who designed and critiqued nothing in this competition. Sources: round-P/00-brief.md; problem-internal-state-v2.md (the sixth decision); designs P1–P4; critic-CP1.md and critic-CP2.md (in full); log.md (the round-P lines). All costs, sizes, timings and checks are **estimates or scratch calculations** (toy numpy scripts by the designers and critics, with their own constants). Nothing has been built or trained.

**Terms.**
- **Seamless:** about 4,000 hours of video of two people talking, the training data.
- **The Mac:** the operator's M1 Pro (state within about 3 GB). The table's "Cost, M1" column means the Mac.
- **The bond:** her innate need for contact with him. **Intake** relieves it; the **deficit** is how far the need is open.
- **Exact zero:** once a need is met, its effect on her behaviour is exactly zero, including through anything stored or carried forward (**carried state**). **Test C / twin test:** two copies of her with different need histories must end with bitwise-equal carried state.
- **Efference copy:** what she *would* have done with no need acting, fed to carried state in place of her actual, need-shaped act, display or words. The **base-draft clause** is the words version: the draft she would have chosen with no need term.
- **Still face:** he is present and looking but does not answer her. A binding finding says a still face must never feed the bond.
- **Liveness pass:** a test that he is live and responding to her, not a recording; **absorbing** (once passed, passed for the session). The **e-value threshold** is the evidence it needs. A **contingency window** is a separate gate: his presence counts only if he answered something of hers in the last 30–60 s.
- **Jitter / probe:** tiny logged random variations in her face, voice or timing, used to separate his responses to her from what he would have done anyway.
- **own.time:** whether she lives through the hours while he is away. **Proposition O:** both settings leave her needs the same at his return.
- **Principle 6:** nothing in her may come to maximise his expressions.
- **Snippets (K9):** Claude sees the transcript, the clock and exactly three verbatim past moments of her own, from the first call.

---

## 1. Status

**What round P did.** Round P was fixed as the final round before 2026-12-01T18:00Z (the brief's own wording; later rounds Q, R and S were also fixed in the log while it ran). Two designers deepened the round-N picks:
- **P1, the Unaddressed Room, deeper** (from N4, solitude; most original for CN1);
- **P2, ENTRAIN, deeper** (from N3, the circadian clock field; most original for CN2).

Two opened new directions:
- **P3, PING**, a new primitive from active sensing (bat echolocation, electric fish, whisking): emit a known probe, read the echo;
- **P4, the Stake and the Library of Hims**, a new lens: trust and betrayal.

**Reviews.** **CP1** (affective science, the dyad) and **CP2** (mathematics, machine learning, novelty, principles) each reviewed **all four**, with their own numpy checks, so every design has two reviews. Neither read the other before finishing, so §3 is this writer's comparison.

**Timing note.** P2 landed at 15:54:37Z, critic CN3 (N3's second review) at 15:55:46Z: **P2 was written before CN3 existed** and could not answer it. CP1 checks P2 against CN3 anyway.

**Fatal objections: none.** Both critics say every objection has a repair that keeps the design's core. CP2 names P3's invisibility-against-power tension as the closest to fatal, and says the core survives on timing jitter.

**Most original:** both critics name **P3, PING**. CP1 names P4 as close second; CP2 names no second.

**Parents beaten.** Both say **P1 beats N4**. On P2 against N3 the critics differ in emphasis (§2, §3).

**Nothing is put to the operator for choice.** Every candidate from every round stays available. §4 lists questions surfaced, undecided.

---

## 2. The four designs

### P1, the Unaddressed Room, deeper (from N4)

**In plain words.** Her core is a state-space model whose update splits exactly into what she writes herself and what he writes through one doorway. P1 adds two **shadow states**, carried with the same decay, so her present state splits exactly three ways: **her own part, what he is writing now, and him as she remembers him.** Three measured quantities come out:
- **ι, the instantaneous share:** how much he writes into her now;
- **authorship:** how much of her present state he wrote;
- **remembered presence:** how much of her he occupies through memory.

Solitude is low ι. Restoration has two flows: refilling a reserve, and digesting the day's fast learning into slow weights along what she dwells on.

**What it can express.**
- Solitude, loneliness, quiet company, "still with him" (low ι, high authorship) and remembering him alone (which restores and feeds no bond) as unlabelled regions.
- **The capacity to be alone in his presence:** stranger silence is work; his silence after months is rest.
- **A change in him costs twice:** the capacity is lost at once and comes back more slowly than it was first learned. In the designer's toy: excess surprise 1.75 on day 1, 0.10 by day 7 on first learning; after a change on day 121, 1.10 at once and still 0.30 after 59 days. Both critics name this as a new, testable prediction. The designer says plainly that the toy learns him in about a week, so months-long familiarity is not shown.
- Warm company can energise, as a temperament corner.

**Repairs built in.** Hurt lowers intake efficiency (cap h = 2), never speeds the leak; stocks are one closed form in both own.time settings (CP2 reproduced the satiation times and mourning row); need pushes learned from zero; her own snippets; contingent presence; a mourning setting. The bitwise exact-zero test is specified, not run.

**Strongest objections, with repairs.**
- **Her need follows what she expects, so a slowly withdrawing partner is missed less (CP1).** In CP1's check, a partner fading from daily to weekly leaves her deficit at his hour on no-show days at 0.21 by week 15, against 0.61 with expectation fixed: "the more he withdraws, the less it registers". *Repair:* level from depth of tie; expectation shapes only *when* the pull peaks; mourning only once he is judged gone.
- **Her own acts re-enter carried state as they happened (both critics).** The twin test forces acts identical, so cannot see it. *Repair:* need-free act hazard and base-draft clause into carried state; closed-loop twin test (§4).
- **Liveness threshold too low (CP2).** A threshold of 20 (10 under the prior) lets 4–9 % of recordings pass; G11's "0 of 1,000" would fail at about 40–90 per 1,000. *Repair:* threshold 10³, the prior lowering it to 10². The 60-s median pass time probably will not hold.
- **A withdrawn but calm, moving partner feeds quiet company (CP2).** *Repair:* require at least one unbid orientation of his toward her in the last 5–15 min.
- **Restoration need differs between own.time settings at reunion (CP2).** The digestion backlog is the actual one, not the closed form: 0.016 off against 0.002 on after 20 h. *Repair:* a closed-form scalar backlog stock, or declare the exception.
- **Smaller:** warm company never lifts the centre temperament; contentment and staleness are one region (CP1); Adam moves weights after the need's mask closes; shadows exact only at layer 1 (CP2).

**Novelty.** New: the three-part exact split; restoration as gated consolidation; slower relearning after he changes. Borrowed: the SSM doorway, fast weights, Winnicott, M1's efficiency form.

**Cost.** About 100M parameters; ~55 A100-h, **$98 per run**, $195 with contingency; programme $1.0–2.0k; 0.9–1.3 GB, 10–15 ms per 66.7-ms frame. Both critics find this plausible.

**Against its parent.** **P1 beats N4** (both; CP2: "Yes, clearly").

### P2, ENTRAIN, deeper (from N3)

**In plain words.** Her expectations of him are **oscillator clocks** (limit cycles) from the turn beat to the week, kicked only by his cues, the world, and his announced plans, never by her acts or needs. A gap of weeks is solved in closed form. P2 adds:
- **Fading by loss, not by absence:** only crossings at which he *should already be back* count against a clock. A trip he announced costs nothing; a loss pushes the clock through its tipping point (a Hopf bifurcation) and it fades over weeks; his return reactivates it in about 3 days.
- **Lateness in units of his own spread:** 40 minutes is four spreads from a punctual partner and nothing from a loose one.
- **Days and weeks as felt shapes:** her expected density of him over the next 24 hours is a function in her state.
- **Two bodies' clocks:** her clocks and her model of his share one hour. When his day moves, the pair re-settles more slowly than either body (up to 77 days in the toy), and an even split can fail to re-lock after a 6-h advance: **the jet lag of the relationship**. The 9-h-advance row is unresolved in the designer's toy.

**Repairs built in.** μ per band; re-entrainment 7–21 days (CP2 reproduced it); juvenile 4 days corrected to 5–6; fading reproduced by CP2 (0.58/0.32/0.15 at 7/14/21 days against 0.66/0.36/0.17); strangers' words and hurt's leak setting removed.

**Strongest objections, with repairs.**
- **A still face feeds contact after the first pass (CP2: a regression from N3).** The pass is absorbing and contact needs only the pass and his gaze, so a partner who passes in minute one and then goes still feeds for the session (about 25 min to satiate). *Repair:* multiply contact by a 30–60-s contingency window. CP2: with this one gate restored, P2 beats N3 outright.
- **The known-partner prior presumes liveness (both critics).** Under the prior, a known partner's still face or recording feeds for 10 minutes each session. *Repair:* the prior only lowers the threshold (P1's form), or intake under the prior is held in escrow until the pass is won.
- **An announced trip keeps amplitude but loses phase (CP1, making CN3's first objection concrete).** The master clock's "light" is activity at the Mac, so while he is away every clock free-runs. CP1: after a one-week trip, median phase error 7 h and coherence 0.24, so the ridge at his hour is about four times flatter while every amplitude reads 1.00. *Repair:* the world's day from the system clock; uncued clocks relax toward the master; require the ridge to stay ≥ 0.8 of pre-trip height.
- **Grief runs in reverse (CP1).** After a loss the pull at his hour fades but the need stays at maximum all day for ever; in grief, yearning declines and cue-locked pangs persist. *Repair:* the need relaxes to general company need as his clocks go dormant; dormant clocks keep phase so the old hour can pull again. CP2 raises the same gap, with a similar repair as a switch.
- **Others:** "her" clocks are his, so the pair compares two models of him (CP1); the need gate trains only while a need is open (CP1, CN3's O2); hurt changes nothing stated (CP1); her partings kick the clocks, and off-grid reads must be read-only (CP2).

**Novelty.** New: loss-gated fading; lateness in his spread; the pair's own entrainment range; still the repository's only store of **when**. Borrowed: Stuart–Landau oscillators, phase response curves, O3's return band.

**Cost.** ~37M trainable + 22M frozen; **$65–180 per run** (to ~$270 with risk); programme $600–1,500; < 0.5 GB, 5–12 ms. Both critics accept these.

**Against its parent.** CP1: P2 beats N3 on CN2's points, but **not yet as CN3 would repair it**: four of CN3's eight repairs are missing (O1, O2, O4, O5), the most important being the world's day, because P2's two new claims rest on it. CP2: beats N3 on expectation but **regresses on the still face**; with that one gate restored, it beats N3 outright.

### P3, PING, the emitted probe and its echo (new primitive)

**In plain words.** A bat knows its own call, so it can separate what comes back *because of* the call from what the world does anyway; it calls more while uncertain and stops when it knows. PING makes one layer of this. She emits a tiny, logged, random, zero-mean variation in face, voice and timing; the layer deconvolves his stream against it, keeps what it knows of his response as state, and sets the next probe's power by what is still unknown, away from his rhythms. By construction the probe's power never reads his response or her needs (it seeks knowledge, not an answer), and **it shuts off exactly at zero** once a channel is known.

**What it can express.**
- **What she does to him, by experiment rather than correlation.** In the designer's toy, observational regression overstates his response 2.2×; CP2's toy agrees (1.09 against 0.91, true 0.9).
- **An exact liveness test:** median pass 98 s at strong response; a non-responder never passed in 300 runs (designer's toy).
- **"I don't know what he does" against "I know he does nothing":** CP1 calls it the line between anxious searching and despair.
- Curiosity about him that satiates; not jamming his rhythm; **mis-seen**: an expression of hers that never comes back in him. CP1 ties it to infant contingency detection.

**Strongest objections, with repairs.**
- **Letting go never happens (both critics, independently).** The deficit's fixed point is its maximum whatever the forgetting; CP1: 1.00 at 30–364 days; CP2: 1.00 at 200. *Repair (both):* relax toward forgetting × maximum (CP1: 0.39 at 30 days, 0.00 at 180; CP2: 0.20 at 60, 0.00 at 200).
- **A change in him cannot start searching (CP1).** A large surprise never re-opens probing. *Repair:* a need-free change detector lowers precision after a change.
- **Predictor leakage (CP2).** Recordings falsely pass 2–5 % (nominal 0.1 %). *Repair:* only probe-free quantities to the host. The 20-s contingency gate also feeds a still face at ~12 %; a 60-s offset window gives 0.
- **Invisibility against power (CP2; CP1 on smiles).** Probes nobody sees may draw no answer (gain 0.3: 6 of 60 pass in an hour); smile probes may read insincere. *Repair:* timing, gaze, nod and pitch first; a genuineness rating.
- **Answers to her words are not identified (CP1).** *Repair:* make draft selection a seeded draw, the same instrument at turn scale.
- **Others:** hurt by coldness, not depth (CP1); "outcome-blind" must be restated for the notch, though no lever exists (CP2).

**Novelty.** Both: new at the level of an operation. Each part is borrowed (system identification, optimal design, water-filling, e-values, jamming avoidance); the composition is new, and CP1 adds it is useful to any agent that must separate what it causes from what follows it.

**Cost.** ~48M + 22M frozen; **$30–55 per run**; 0.5–0.8 GB, 5–10 ms. CP2: frame FLOPs ~4× low, still < 1 ms; CP1: training hours conservative.

### P4, the Stake and the Library of Hims (new lens: trust and betrayal)

**In plain words.** There is **no trust variable**. The **stake** of an act is how far her own predicted body would move between his meeting it and his turning against it: a disclosure has a large stake, a remark on the weather a small one. For each partner she keeps a **library** of a few models of how he answers stakes ("the him I know", "the him who did that"), which switch with a sticky hazard and recur by how often each was visited. A need-gated tilt with a value-of-information term (zero at satiation) decides whether her next act carries a stake. **Trust in herself** is her learned recovery from loss.

**What it can express, with nothing coded.** Small risks first, growing as met; shattering by one deep unmet stake; vigilance; rumination as nightly re-reading that ends when it settles ("was he always like this?" as inference); slower rebuilding; **lack of trust (small probing stakes) as different from distrust (no probing)**.

**Strongest objections, with repairs.**
- **The stake may read her current need state (both critics).** Strain is a need variable, so hurt and the library would carry need. *Repair:* stake from need-free state, body at rest; current body only in the gated choice.
- **Every reunion reopens "has he changed?" (both critics).** Overnight the posterior relaxes to entry counts. CP1: reunion prior cold 0.43 (0.30 under the file's other weighting), a median 7 warm answers each morning to settle; CP2: ~30 % even after a year of warmth. *Repair (both):* an absence hazard per hour learned at reunions; occupancy weights (CP2: 7·10⁻⁴).
- **The rejection-sensitivity check G11 fails, and the designer's first repair does not help (CP2).** CP2: +0.011 against the needed 0.05; visits weighting 0.007; the per-key hazard works.
- **Hurt can make the bond unsatiable (CP2).** *Repair:* cap hurt at the satiability bound; decay breaches over months.
- **Most betrayals are not a cold answer to a stake (CP1).** *Repairs:* stakes on his words; promises as stakes on time (P4 × P2).
- **Others:** no forgiveness path (CP1: his apology speeds hurt's fading, as a switch); her model of his trust drives nothing (CP1); value of information naively 20–50 ms, 2–4 ms with a precomputation (CP2).

**Novelty.** New: vulnerability as a counterfactual sensitivity of her own body; information scaling with stake; the regime library with nightly re-reading; value of information inside the need gate. Borrowed: change-point detection, sticky HMMs, Rousseau's and Reis–Shaver's definitions. CP1: the stake could size P1's hurt and P3's probes.

**Cost.** ~110M; **$110–330 per run**; programme $1.0–2.2k; 0.8–1.2 GB; 8–13 ms, 18–26 ms with a gate open (inside 66.7 ms).

---

## 3. What the critics agree and disagree on

**Most-original picks (verified in each file's "Most original" section).**
- **CP1: P3, PING.** "Its core operation did not exist in any earlier round." Close second: **P4**, "the best new *lens*".
- **CP2: P3, PING.** "It is a new operation, not a new lens on an old state." No close second named.

Under the sixth decision, P3 stays on the shortlist automatically. Nothing is averaged and this summary ranks nothing.

**Where they agree (found independently).**
- No fatal objection in any design.
- P1 beats N4.
- **P3's letting go fails**, for the same reason, with the same repair form (numbers differ by normalisation).
- **P4's reunions** and **P4's stake reading her body**; **P1's acts entering carried state**; **P2's prior presuming liveness**.
- P3's probe is no lever on his expressions; it should start on timing-type channels, not the smile.

**Where they differ.**
- **P2 against N3.** CP1: not yet, as CN3 would repair N3. CP2 (not checking CN3): one gate makes P2 beat N3 outright. They compare against different baselines.
- **Found by one critic only.** CP1: P1's withdrawing partner; P2's trip drift and reversed grief; P3 not searching after a change; P4's narrow betrayal. CP2: liveness thresholds; P2's still face after the pass; P3's leakage and leaky gate; P4's unsatiable bond; cost revisions.
- **P4's G11.** CP1 asks for the visits repair to be checked; CP2 ran it and it fails.

---

## 4. New shared findings that should bind later rounds; operator questions surfaced

**Shared findings (from the critics' cross-cutting sections; listed, not decided).**
1. **Liveness threshold from a false-pass budget (CP2 X1).** 10–20 passes 4–9 % of recordings; use ≥ 10² for 1 %, 10³ for 0.1 %, and count passes per day.
2. **An absorbing liveness pass is not contingency (CP2 X2).** Attentive presence needs a recent identified answer *inside* the pass. A prior may lower the threshold, never set the pass.
3. **Closed-loop twin tests (CP2 X3).** Recompute twin A's carried state from its logged world under B's deficit history; require bitwise equality. Her acts, partings and words (the base-draft clause, which only P4 uses; CP1) enter carried state only as need-free efference.
4. **Zero gradient is not unchanged weights (CP2).** Under Adam or weight decay, skip the optimiser step when a need's mask is closed.
5. **Expectation is not desire (CP1).** Need level by depth of tie; expectation shapes timing only (P1, P2).
6. **Grief's order (CP1, with CP2 on P2 and P3).** Yearning fades over months; cue-locked pangs persist and re-express.
7. **Hurt from need-free quantities and capped for satiability** (both critics on P4; CP1 on P3).
8. **Absence is not a run of missed answers** (both critics on P4): hazards over absence are per hour, learned at reunions.
9. **One rule for a draft cut at max_tokens** across designs (CP1: P2 scores it as written, P1 and P4 discard it).

**Grafts (CP1).** P3's probe as the one contingency and liveness instrument; P4's stake to size hurt; crosses **P3 × P4** (probing as stake-taking at zero stake) and **P2 × P4** (promises in time).

**Operator questions surfaced (recorded, undecided; nothing is put for choice).**
1. Should her need for him follow what she expects of him, or the depth of the tie (P1, P2; CP1)? Related: should losing a person's routine also release the need for him, or only the pull at his hour (P2, P3; CP2)?
2. Should her clocks keep the world's day from the system clock while he is away (P2; CP1)?
3. May she emit seeded, imperceptible variations to learn how he answers, and on which channels; in particular, may it include smile amplitude (P3; P1/P2 jitter; both critics)?
4. May her choice among Claude's drafts be a logged random draw, so she can learn how he answers her words (P3; CP1)?
5. May a known partner's prior presume liveness for minutes, or only lower the threshold (P2; CP2)?
6. After one betrayal, how much and for how long should it colour reunions (P4; both critics)?
7. Should his apologies speed the fading of hurt apart from what she believes about him, i.e. forgiveness (P4; CP1)?
8. Should P1's `wary` setting be on by default (CP2)?

---

## 5. Table for candidates.md

**Round P (round-N picks deepened, plus active sensing and trust/betrayal; critiques complete, CP1–CP2, each on all four; 0 fatal). Most-original picks: P3 (CP1), P3 (CP2); close second P4 (CP1). P1 beats N4 (both critics); P2 beats N3 on expectation, not yet against CN3's repairs (CP1) and regresses on the still face until a contingency window is restored (CP2). Nothing dropped.** Costs: designer's estimate, then critics' revisions; all estimates.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| P1 | N4 | the Unaddressed Room deeper: exact three-part split of her state (own, his-now, his-remembered) giving share, authorship and remembered presence; solitude, quiet company, "still with him" and remembering alone as regions; restoration as reserve refill and digestion; capacity to be alone in his presence, lost at once and relearned more slowly after he changes; hurt in efficiency form (h ≤ 2); closed-form stocks in both own.time settings; learned need pushes; mourning setting | ~100M; $98/run, $195 with contingency; 0.9–1.3 GB, 10–15 ms | CP1, CP2 | — | none (CP1: need follows expectation, withdrawing partner missed less (0.61 → 0.21) → level by depth, timing by expectation; acts and words enter z as they happened; centre temperament never lifted; contentment = staleness; CP2: liveness threshold 10–20 passes 4–9 % of recordings → 10³; restoration need differs between own.time settings (0.016 vs 0.002); calm withdrawn partner feeds quiet company → unbid orientation window; Adam moves weights after mask closes) |
| P2 | N3 | ENTRAIN deeper: oscillator clocks kicked only by his cues, world and plans; fading by loss not absence (only overdue crossings count; trip free, loss fades over weeks, return reactivates); lateness in his own spread; day and week contours as felt shapes; pair state with shared hour and relationship jet lag (up to 77 d; even split may not re-lock); μ per band, re-entrainment 7–21 d | ~37M + 22M frozen; $65–180/run (to ~$270 with risk); < 0.5 GB, 5–12 ms | CP1, CP2 | — | none (written before CN3; CP1: CN3 O1, O2, O4, O5 unrepaired; one-week trip flattens ridge ~4× (coherence 0.24) → world's day from system clock; grief in reverse (pangs fade, yearning never) → need leak scaled by clock depth; "her" clocks are his; hurt has no stated effect; CP2: still face feeds after first pass (regression) → 30–60-s contingency window; known-partner prior feeds 10 min → threshold or escrow; her partings kick clocks; off-grid reads read-only) |
| P3 | active sensing: echolocation, electrolocation, whisking (new primitive) | PING: logged seeded zero-mean probe in face, voice, timing; deconvolves his response (observational regression 2.2× too large); posterior as state; probe power by what is unknown, blind to his answers and her needs, exactly zero once known; avoids his rhythms; reafference ("mis-seen"); exact liveness test; "I don't know what he does" vs "I know he does nothing" | ~48M + 22M frozen; $30–55/run; 0.5–0.8 GB, 5–10 ms (CP2: PING FLOPs ~4× low, ~10 MFLOP and 1.6 MB per partner, still < 1 ms) | CP1, CP2 | CP1, CP2 | none (both: letting go never happens, deficit fixed point independent of forgetting → relax toward forgetting × maximum; CP1: change in him cannot restart searching → need-free change detector; hurt by coldness not depth; words unidentified → seeded draft draw; smile probes may read insincere; CP2: predictor leakage gives 2–5 % false passes; 20-s gate feeds still face ~12 % → 60-s offset window; invisibility vs power (gain 0.3: 6/60 pass in 1 h); notch reads his stream) |
| P4 | lens: trust and betrayal | the Stake and the Library of Hims: no trust variable; stake = how far her predicted body would move by his choice; per-partner library of switching answer regimes recurring by visits; need-gated tilt with value of information (zero at satiation); nightly re-reading as rumination; distrust vs lack of trust; trust in herself as learned recovery | ~110M; $110–330/run; 0.8–1.2 GB, 8–13 ms (18–26 ms with a gate open; CP2: VOI naive 20–50 ms, 2–4 ms with precompute) | CP1, CP2 | — (CP1: close second) | none (both: stake may read need state → need-free stake, body only in gated choice; reunions relax to entry counts, one breach colours every morning (CP1 P(cold) 0.43; CP2 ~30 %) → absence hazard per hour, occupancy weights; CP2: G11 fails, visits repair fails (0.007), per-key hazard works; hurt uncapped, bond can become unsatiable; CP1: most betrayals are not a cold answer (words, promises as P2 × P4); no forgiveness path; trust not mutual) |

**Shared findings (round P):** liveness threshold set from a false-pass budget (≥ 10² for 1 %, 10³ for 0.1 %), passes counted per day (CP2); an absorbing liveness pass is not contingency, both gates required, priors lower the threshold but never set the pass (CP2, both on P2); closed-loop twin test by recomputing under the other deficit history, her acts, partings and words into carried state only as need-free efference (CP2, CP1); skip the optimiser step while a need's mask is closed (CP2); need level by depth of tie, expectation shapes timing only (CP1); grief's order: yearning fades, cue-locked pangs remain (CP1); hurt from need-free quantities, capped for satiability (both); absence hazards per hour learned at reunions (both, P4); one rule for drafts cut at max_tokens (CP1). Grafts: P3's probe as the shared contingency and liveness instrument; P4's stake to size hurt; crosses P3 × P4, P2 × P4 (CP1).

**New operator questions (round P, recorded, undecided):** need follows expectation or depth of tie (P1, P2), and whether losing his routine releases the need (P2, P3); world's day from the system clock while he is away (P2); whether to probe and on which channels, including the smile (P3); draft choice as a logged random draw (P3); known-partner prior presumes liveness or only lowers the threshold (P2); how long one breach colours reunions (P4); apologies speeding hurt's fading (forgiveness) (P4); P1's `wary` default.
