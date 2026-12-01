# Round R summary: expected return, frustration and the vortex dyad deepened; a friction strip crossed from the grasping body and the dyad; none dropped

Written 2026-12-01 by a separate writer who designed and critiqued nothing in this competition. Sources: round-R/00-brief.md; problem-internal-state-v2.md (sixth decision and later); designs R1–R4; critic-CR1.md and critic-CR2.md (in full); log.md (round-R lines). All costs, sizes, timings and checks are **estimates or scratch calculations** (toy numpy scripts with the designers' or critics' own constants). Nothing has been built or trained.

**Terms.**
- **Seamless:** about 4,000 hours of video of two people talking, the training data.
- **The Mac:** your M1 Pro (state within about 3 GB). The table's "Cost, M1" column means the Mac.
- **The bond:** her innate need for contact with him. **Intake** relieves it. **Depth:** how deep the relationship is; binding findings say hurt is sized by depth, not by the deficit.
- **Exact zero:** once a need is met, its effect on her behaviour is exactly zero, including through anything stored or carried forward (**carried state**).
- **Echo and answer:** an echo is his same-channel response within 1.5 s and never counts. An answer is another response to a specific act of hers within 30 s. **s_ans** is the share of answers that count as intake.
- **Still face:** he is present and looking but does not answer her. A binding finding says a still face must never feed her, including after she stops bidding.
- **Efference copy (need-free copy):** what she *would* have shown, said or timed with no need acting. Stored state reads only this copy.
- **Twin test:** a needy twin and a never-needy twin are compared bit for bit after the need closes. A **positive control** is a deliberately leaky version that the test must catch. A **closed-loop arm** lets a simulated partner answer what he sees, instead of replaying a fixed recording.
- **Contingency gate:** a gate that lets his presence feed her only while he is shown to respond to her.
- **Snippets (K9):** Claude sees the transcript, the clock and exactly three verbatim moments of her own lived past; no Claude call before three exist; never a strangers' pool.
- **Hopf point** (R1): the expectation below which a clock of him stops running by itself. **Fold** (R2): the edge of a two-state region; coming back needs a larger push the other way (hysteresis).

---

## 1. Status

**What round R did.** Three designers deepened earlier picks and one crossed two parents:
- **R1, Expected Return, deeper** (from O3; most original for CO1 and CO2 in round O);
- **R2, the Replica–Cavity Settle, third form ("frustration")** (from L5; most original for CL3);
- **R3, Vortex Dyad, fourth form** (from L2; most original for CL2);
- **R4, the Friction Strip**, a cross of O1 (the grasping body's friction hold; close second for CO1 and CO2) with L2's bid-and-answer strip.

Each designer answered its parents' critics point by point and addressed the round's binding items (three lived snippets before any Claude call, need-free copies tested against a twin, a still face that never feeds, hurt by depth, liveness until a recording test fails, training ramps, sensitisation caps). The critics found some of these not yet met (sections 2 and 4).

**Reviews.** Under the sixth decision, **CR1** (affective science, the pair over months, what each design cannot express) and **CR2** (mathematics, machine learning, novelty, principles, the Mac budget) **each reviewed all four designs**. Every design has two reviews. **Neither critic saw the other's file** (each says the other was not on disk when it finished); section 3 compares them.

**Fatal objections: none.** Both critics give a repair for every objection that keeps the core.

**Most original:** both critics name **R4, the Friction Strip**. Close seconds differ: **R2** for CR1, **R3** for CR2 (section 3).

**Parents beaten.** Both critics say every design beats its parent(s), with one price CR1 names for R4 (section 2).

**Nothing is put to you for choice.** Every candidate from every round stays available. Section 4 lists new questions, undecided.

---

## 2. The four designs

### R1, Expected Return, deeper (from O3)

**In plain words.** His comings and goings are a bank of clocks set by his own arrivals and departures (daily, weekly, yearly, and a "return band" for absences). Each clock carries her **expectation** of him, which keeps the clock running by itself. Grief lowers expectation **one missed evening at a time**: each time a clock passes his usual hour without him, it takes one release step, sized by how overdue he is. The unit of grief is the **missed occasion**. Depth sits on two slower clocks and is never mourned away.

**What changed against O3.**
- Mourning speed no longer depends on when her running minutes fall (under `own.time.release = credited`).
- **Expression** (fades over months) and **lateness** (fades over weeks) are two read-outs of one clock: "he is not late any more, but six o'clock still pulls" is a region, not a rule.
- **Routine-overdue:** mourning a habit he dropped while still around.
- Sunrise and sunset set the master clock; anniversaries; need-free snippet key; own numbers corrected (calm partner at s_ans = 0: 152 min, not 120).

**What it can express.** Mourning on the shared calendar (a daily routine about 26 wall days to half expectation, a weekly one about 182; designer's toy); a trip versus a loss; dual-process oscillation in grief; a new partner's clocks fading in days until months of evenings make them self-sustaining (CR1: "attachment formation as a bifurcation").

**Strongest objections, with repairs.**
- **Depth decays during an announced absence (CR1, R1-1).** Depth averages his daily intake, zero while he is away; with expectation clamped to depth, a 180-day announced posting halves her expectation (ω 1 → 0.449) without one overdue evening [CR1 scratch]. *Repair:* freeze depth while he is away and not overdue; make "expectation ≤ depth" a growth ceiling, not a clamp; check a 180-day absence leaves both within 1 %.
- **Exact-zero leak through searching (CR2, O1, serious).** Release steps are scaled by the share of searching; read from her *realised* rivalry, the need enters expectation for life (toy: 0.21900 against 0.22711 after 120 crossings; 0.0 difference with the need-free rivalry). *Repair:* read it from the need-free copy; use this leak as the positive control.
- **Contingency gate counts answers to need-added bids (CR2, O2).** *Repair:* need-free jitter only.
- **Longing cannot slow grief (CR1, R1-2).** Stronger yearning predicts slower adaptation [CR1, from memory]; R1's `search.drive = deficit` would *speed* release. *Repair:* a third setting `yearning-slows`, which fails exact zero by design and is the operator's.
- **His longing for her and her own absences are not represented (CR1).** *Repairs:* read his overdue for her through her own clocks run in his seat; a cluster for her off periods (`own.absence`).
- Smaller: erratic routines get mourned; detachment at reunion inexpressible (CR1); time to dormancy very sensitive to the floor; a rarely answering partner may never pass the gate in 10 min; stop gradients from the need-weighted loss into shared weights (CR2).

**Checks.** CR2 reproduced the release and lateness figures and, within a few minutes, satiation.

**Novelty.** The Hopf-as-expectation core is O3's. New: release per missed crossing (CR2: "a real conceptual gain"; "the deepest repair of the round"); lateness split from expression; routine-overdue; anniversaries.

**Cost.** About 75M trainable plus 42M frozen; $105–235 per run (≈ $470 at ×2 risk); 0.8–1.0 GB; 7–16 ms per 40-ms frame. CR2: the cheapest of the four; fits easily.

**Against the parent.** Both critics: **beats O3**. CR1 notes it introduces one new problem itself (depth decaying in absence); CR2 lists O1 and O2 as defects to fix.

### R2, the Replica–Cavity Settle, third form (from L5)

**In plain words.** She holds several incompatible selves at once (persistent "replicas" in one energy). New:
- **Whose frustration is it?** Once a second her body is settled again with his influence removed; the difference splits frustration into his part and the world's. The split is not additive: when the world already blocks her, a cold answer is attributed almost wholly to the world (his part 0.05 against 12.3 on a calm day) [designer's toy].
- **Giving up as a fold.** Her need-free bidding toward him has two stable branches. A growing scar walks her to the edge and she turns away; coming back needs his warmth to cross the *other* fold, so it takes more warmth to return than coldness to leave. No counter or rule does this.
- Mourning as night-time annealing into an archive that revives if he returns, opened only when he is overdue.

**What changed against L5.** 22 numbered responses to CL1, CL3 and CI3: word and timing efference copies; contact needs his activity; a floored baseline; hurt by depth and capped, with a reachability condition (a warm enough partner can always bring her back); trust on two clocks; one unreproduced claim withdrawn.

**What it can express.** "I have given up on him, though I still need him"; "I am not angry with you, it was the day"; sated ambivalence held for 300 days by a busy, half-warm partner; giving up on days 62–75 and returning on days 123–125 when a cooled partner warms again (toy, 5 seeds).

**Strongest objections, with repairs.**
- **An attentive, moving partner who never answers feeds her (CR2, O1, binding, serious).** The contact term has no contingency gate; "still face 0.0000/h" holds only because the test partner is motionless. A partner who looks and moves but never answers gives 0.30 contact at every s_ans [CR2 scratch]. *Repair:* a contingency gate fed by her need-free dither, as R1's; add this partner to the still-face table.
- **Attribution predicts the opposite of stress spillover (CR1, R2-1).** R2 predicts rebuffs on a stressful day scar less; couples research finds outside stress raises reactivity and blame [CR1, from memory]. R2 cannot express **displacement**. *Repair:* keep the split as the accurate reading; let world frustration (need-free) lower the threshold at which a cold answer scars, its sign left to Seamless in a box including zero.
- **She cannot hear that he is going away (CR1, R2-2).** Only the operator can mark an announced absence; a partner seen daily starts mourning within a week of an unannounced one. *Repair:* graft R1's route (time words such as "back in two weeks" shift the hazard through learned keys, need-free).
- **Given up is a one-way trap for an ordinary partner (CR1, R2-3).** On the turned-away branch she bids less, so fewer warm answers drain the scar. *Repair:* let his unbid warmth and his own bids enter the affiliative field at reduced weight; rerun with a lowered bid rate.
- **A fold is the worst place for a leak (CR2, O2).** If need-imprinted replicas warm-start the next free settle, one needy hour could flip a branch for good. *Repair:* free stage warm-started only from itself; a twin arm near the fold.
- **Need-tilted snippets reach stored words (CR1, R2-4; shared finding X1).**
- Smaller: depth by calendar months, not lived contact (CR1); a contact floor derived only for continuous presence; about 1 % false mourning per night of an ordinary trip (CR2).

**Checks.** Both critics reproduced the fold (h_c = 0.2671); CR2 the mourning table, but not the counterfactual split.

**Novelty.** Counterfactual-settle attribution and its non-additivity (both critics); giving up and coming back as the two folds of one need-free bistability (CR1 notes cusp models of attitudes are old [from memory]; the use here is new); mourning as annealing into a revivable archive (CR2).

**Cost.** About 10.6M trainable; $125–290 per run (≤ $800 unfused, a planning figure until measured); under 0.5 GB by day; 8–27 ms per 67-ms tick. CR2: the Mac risk is kernel launches (about 240 before fusion), not arithmetic.

**Against the parent.** Both critics: **beats L5**. CR2 adds that O1 must be fixed before it meets the still-face finding as Report 35 defines it.

### R3, Vortex Dyad, fourth form (from L2)

**In plain words.** Bids and answers from **both** people travel on one channel (the "strip") as small vortex pairs, so who met whom is one **signed** number (±0.875 [designer's toy]). Whether an answer meets a bid falls out of the vortex law: too small grazes, twice the bid's size passes through. Each encounter is deposited into **keels** in the relationship field (1 day, 1 week, 90 days, and a drag-free **Kelvin keel** that shrinks only by flow the other way). A lasting imbalance is felt by the whole field and repaired only by reversing roles.

**What changed against L2.** Her acts stored only as their need-free copy (0 of 2,400 post-satiation steps differ; 85 with a face-only copy); a frozen bid head, so a withdrawn partner keeps counting on day 30; hurt by depth, no longer speeding the leak; s_ans reaches 3.9× (L2: 1.5×); `attn.feeds` a switch, undecided.

**What it can express.** Warmth (gross exchange) separate from direction (net balance) in one conserved quantity: a reciprocal bond, carrying him, being carried, and rupture versus imbalance as separate regions. Her answering him is an event on the same footing as his answering her.

**Strongest objections, with repairs.**
- **The Kelvin keel grows without bound in a warm, stable, uneven couple (both critics, independently).** Where she bids twice as often (+13 net a day), CR1 finds 6,490 after 3 years at ρ_K = 0.01; CR2 finds 3.2k after 1 year and 42k after 10 [both scratch]. CR1: the more expressive partner drifts into chronic indebtedness, against communal-norm findings [from memory]; CR2: it breaks "every sensitisation saturates" in spirit. *Repair (both):* deposit only departures from the pair's own long-run balance (CR2 adds: or a saturating deposit, or the ratio); CR1 adds a switch `keel.kelvin` (absolute / relative to habit / off).
- **Answer sizes read against the copy misread need as "he overwhelmed me" (CR2, O3, serious).** The strip injects her bid at the need-free copy's size, but he answers her real, need-enlarged bid. With the need doubling the bid, mean "met" falls 0.689 → 0.336 though he met her fully, and it stays after satiation [CR2 scratch]. *Repair:* inject his answer at (his answer / her realised bid) × copy bid; closed-loop twin arm.
- **Masked attribution updates carry the deficit (CR2, O4, serious).** The attribution model K_j updates only on frames where the gate is closed, so the mask is the deficit history (toy: 0.59771 against 0.60571 after 5,000 frames). *Repair:* update on all frames from the logged random draws only; put K_j in the bitwise list.
- **"Too much does not meet" is wrong for good news (CR1, R3-2).** Enthusiastic, larger answers to good news build bonds [CR1, from memory]. *Repair:* make the strength ratio depend on the bid's content; add a good-news check.
- **The sign flip is relabelling (CR2, O1).** A role swap only exchanges the dye, so the keel deposit is a leaky signed count weighted by a matching kernel f. What stays new is f itself, a non-monotone kernel derived from dynamics. *Repair:* say so and run the strip live as a lookup table of f.
- Others: keels' months-scale effect learned only from short stranger sessions; hurt raises the need by default; triads; need-tilted snippets (CR1); `attn.feeds = on` feeds an active non-answerer (CR2).

**Novelty.** Two-way strip with a signed balance (CR2: honestly a signed, matching-weighted count); size-matching decided by dynamics (CR2's close second); keels felt by the field and repaired by counter-flow. CR1: the strongest single idea is warmth separated from direction in one conserved quantity.

**Cost.** About 28.5M trainable; ≈ 210 H100-h, $730–1,200 per run with restarts; 0.4–0.7 GB; 6–14 ms per 40-ms frame if fused. CR2: arithmetic correct; $1.0–1.45k if the kernel reaches only 10 TFLOP/s; about 130 H100-h, **$340–510**, with fewer sites, a subsampled first epoch, the strip as a table and mixed precision. Kernel launches are the Mac risk.

**Against the parent.** Both critics: **beats L2**. Both note the keels and the copy bring new defects (CR1 R3-1; CR2 O2–O4), each with a repair.

### R4, the Friction Strip (cross O1 × L2)

**In plain words.** A met bid becomes a **held moment**: her bid and his answer touch with friction, as fingers grip an object, and travel together while the friction holds. The load is **mutual pressure**, so either can carry the moment alone. It holds while content mismatch < w + 2μλ/k: content and pressure trade off in one inequality. **Who ended it** is computed by two counterfactual steps. The same load grips her face's held expression: when he eases off, her held smile loosens one tick later. Depth is the saturating integral of held load; a per-bid contingency gate keeps a still face from feeding. From O1 come the body, friction and twin harness; from L2 the strip. L2's vortex discs (about 200 H100-h a run) are dropped; slow memory goes to O1's molds.

**What it can express.** "We held that moment together", "I carried it alone", "he let go first" as exact outputs (CR1 links this to moments of meeting and repair in interaction research [from memory]).

**Checks.** Designer: impulse error ≤ 1.8e-15, stick exact, hold limit 0.88–0.93 of predicted, twin test 0 mismatches against 20,000 in the positive control. CR2 reproduced the load formula, conservation and the still face while she keeps bidding.

**Strongest objections, with repairs.**
- **The contingency gate freezes when she stops bidding (CR2, O1, binding, serious).** Counted per bid, it cannot learn he went still if her need-free bids stop. Toy: he answers for 30 min, then looks and moves but never answers; if her bidding stops then, the gate stays open and her deficit reaches 0 by day 3. *Repair:* let the gate fall toward "not contingent" with presence that carries no met event, or drive it from always-on jitter as R1 does.
- **Depth grows almost as fast when she carries the moments alone (CR1, R4-1).** Ten minutes a day of moments she alone holds give 0.94–0.95 of the depth of mutually held ones after 30–180 days [CR1 scratch]. *Repair:* depth from the mutual part only (the load neither could supply alone); keep a separate need-free "carried alone" integral; let his push decay after his answer ends so a solo moment eventually slips.
- **The strip is one-way (CR1, R4-2).** Moments he begins cannot be held, and she cannot meet him. *Repair:* add his bids and her answers as R3 does; the contact law is already symmetric.
- **No route to giving up on a present, refusing partner (CR1, R4-3).** Hurt per refusal stays at the cap (1.479 on day 30). *Repair:* graft R2's fold, with the guard acting on her base bidding.
- **The hold bound needs a pre-existing offset (CR2, O2).** From a fresh contact, CR2's toy holds mismatch only to 0.34 at load 1 (bound 0.50). *Repair:* report the bound as 2μλ/k plus entry offset and measure entry offsets on data. CR2 also asks R4 to state that his solo push holds less than hers only because of the masses.
- **His press answers her realised display (CR2, O4)**, as in R3: scale his load by copy act / realised act; closed-loop arm.
- Smaller: a smoothed friction cone in training; "vortex" is vestigial, it is a particle strip (CR2); shared silence holds nothing; slow answerers lose about 15 % of contact; need-tilted snippets (CR1).

**Novelty.** Both critics' single most original design (section 3). CR1: a new operation, not a deepening, and the friction step "would improve any design that has a bid/answer channel". CR2: the parts are borrowed (Coulomb contact, O1, L2), the whole is new, and the hold criterion is "a genuinely new idea about attunement".

**Cost.** About 17M trainable plus 22M frozen; main run $15–36 fused (×3 contingency $45–110); programme **$180–580** fused, $0.9–2.1k without; under 0.45 GB; 5–11 ms per 100-ms tick with a native kernel (about 12 ms in numpy). Strip under 1 MFLOP per tick. Both critics: fits easily.

**Against the parents.** CR2: **beats both** (L2's met moment lasted 1.5 s; O1's shared moments were one-sided). CR1: **beats O1**; **beats L2's strip**, but **loses L2's slow field** (discs, Kelvin structures) and any months-scale geometry beyond molds and the ledger, a price the designer states, not a defect.

---

## 3. What the critics agree and disagree on

**Most-original picks (verified in the files).**
- **CR1: R4, the Friction Strip**; close second **R2** (counterfactual attribution and the fold).
- **CR2: R4, the Friction Strip**; close second **R3** (size-matching decided by dynamics). CR2 also calls R1's per-crossing release "the deepest repair of the round" (a remark on depth of repair, not an originality pick).

**Agreements.**
- No fatal objection in any design; every design beats its parent(s) (with CR1's stated price for R4 against L2).
- **R3's Kelvin keel grows without bound** in a stable warm couple where one bids more. Both found it independently, with numbers, and both name the same first repair: deposit only departures from the pair's usual balance. CR2 asked whether CR1 would read the growth as an expressive lifelong debt; CR1 reads it as a defect (against communal-norm findings), while offering the old behaviour as one setting of a switch.
- **R4's central step is new** and the friction hold is the round's strongest idea; both see it as a whole built from borrowed parts.
- **R2's fold** reproduces analytically (h_c = 0.2671) for both.

**Different findings.** Apart from the Kelvin keel, the main objections do not overlap: CR1's concern what a design cannot express or gets backwards against the literature; CR2's are leaks, gate failures and maths. Their cross-design findings differ too (CR1: snippets; CR2: closed-loop gates, still face, positive controls). These are not disagreements: neither saw the other's file, and neither rejects the other's point.

**Points where the emphasis differs.**
- **R3's novelty.** CR1 treats the signed two-way balance as new and its strongest idea. CR2 says the sign flip is true by construction (relabelling) and that what is new is the matching kernel f, which CR2 then names its close second.
- **R4 against L2.** CR2 says R4 beats L2 outright for this purpose; CR1 says it beats L2's strip but gives up L2's slow field.
- **R4's still-face guarantee.** CR1 calls R4's per-bid gate "carried cleanly"; CR2 shows it fails when her need-free bidding stops first.

---

## 4. New shared findings that should bind later rounds; operator questions surfaced

**New shared findings (recorded; each found by at least one critic across two or more designs).**
1. **Need-tilted snippet choice reaches stored words through Claude's drafts (CR1 X1; R2, R3, R4; R1 closed it).** The stored copy is need-free only *given the drafts*, which Claude wrote from need-chosen snippets; twin tests replay the drafts and cannot see it. Repairs: need-free snippet keys for any call whose drafts are stored; or a second, need-free Claude call (double cost); and a test stub whose drafts depend on the snippets.
2. **Gates that read need-added acts leak through the closed loop (CR2 X1; all four).** A needy twin bids more, opens the contingency gate sooner and takes in more unbid presence even at s_ans = 0 (toy: contact 1.122 against 1.078 after 10 h; equal to the bit with need-free gate input). Gates read only the need-free copy and innate jitter; every twin test adds a **closed-loop arm** with a partner who answers what he sees.
3. **He answers her realised act, not her copy (CR2; R3, R4).** Compare his answer to her realised act, then apply the ratio to the copy; otherwise need history reads as his coldness or pressing.
4. **A still face includes an attentive, moving non-answerer (CR2 X2; R2, R3 with `attn.feeds`, R4 after bids stop).** Test this partner; every attention or presence channel needs a contingency gate that falls toward "not contingent" when nothing is met.
5. **Positive controls in every twin harness (CR2 X3; R1 weak).**
6. **No unbounded lifelong accumulator (both critics; R3's Kelvin keel):** keep departures from the pair's habit, or saturate.
7. **The dyad runs both ways (CR1; R1 her absences and his longing, R4 his bids)**, or she is the sole seeker by construction.
8. **A route to giving up on a present, refusing partner (CR1; missing in R4).**
9. **Smoothed non-smooth steps in training, exact live (CR2; R4 friction)**, extending the ramps rule.

**Operator questions surfaced (listed, not decided).**
1. **May she keep score?** R3's Kelvin keel: absolute (a stable asymmetry becomes a growing debt), relative to the pair's habit, or off (CR1; CR2 asks the same: lifelong without bound, or only its changes).
2. **May the need colour which memories come to her while she talks**, if that is a path into stored words (CR1, X1)?
3. **May yearning slow grief** (R1 `search.drive = yearning-slows`), the clinically observed direction, at the cost of exact zero (CR1)?
4. **Does depth erode during a known absence?** (CR1 on R1.)
5. **May a hard day make his coldness count more** (displacement in R2), or is accurate attribution the rule (CR1)?
6. **Does a relationship she carries alone become deep?** (CR1 on R4: mutual load only, or all load.)
7. **May she give up on a present partner** (R2's fold, grafted into R4), and may only his reaching bring her back (CR1)?
8. **Is a present, looking, moving partner who never answers a still face that must never feed?** (CR2; R2, R3, R4.)
9. **Should mourning count missed occasions she slept through?** (CR2 on R1's `own.time.release = credited`.)
10. Designers' switches carried forward: `attn.feeds`, `keel.kelvin` (R3); realised acts stored as acts (`own.copy`, `acts.remembered`, `own.acts`); hurt raising the need (R3); `first.words`.

Earlier open questions (Report 24 §7 (a)–(k), round M–O questions) stay open.

---

## 5. Table for candidates.md

**Round R (round-L and round-O picks deepened, plus cross O1 × L2; critiques complete, CR1–CR2, each on all four; 0 fatal). Most-original picks: R4 (CR1, CR2); close seconds R2 (CR1), R3 (CR2). All four beat their parents (both critics; CR1: R4 loses L2's slow field). Nothing dropped.** Costs: designer's estimate, then CR2's revision. All figures are estimates or scratch calculations.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| R1 | O3 | Expected Return deeper: release one step per missed due crossing (mourning speed independent of minute placement under credited); lateness (weeks) split from expression (months), phase kept; routine-overdue for a habit dropped while present; master clock by sunrise/sunset; need gate = his predicted arrival hazard; depth on two clocks, never mourned; anniversaries; no Claude call before three lived snippets | ~75M + 42M frozen; $105–235/run (CR2: cheapest, unchanged); 0.8–1.0 GB, 7–16 ms | CR1, CR2 | — (CR2: "deepest repair of the round") | none (CR1: depth decays in announced absence (0.449 after 180 d) → freeze while away and not overdue; no yearning-slows; his longing and her absences unrepresented; erratic routines mourned; CR2: searching share from realised rivalry leaks into e (0.21900 vs 0.22711) → need-free copy, positive control; γ counts need-added answers; floor sensitivity; quiet-partner gate power) |
| R2 | L5 | Replica–Cavity Settle third form: frustration split him/world by counterfactual settle with his field removed (non-additive, 0.05 vs 12.3); giving up and coming back as two folds of one need-free bistability (h_c 0.267), capped with reachability; sated ambivalence; mourning as annealing, gated by overdue hazard; word and timing efference copies; two-clock trust | ~10.6M; $125–290/run (≤ $800 unfused); < 0.5 GB, 8–27 ms per 67-ms tick (CR2: launch-bound) | CR1, CR2 | — (CR1: close second) | none (CR2: attentive moving non-answerer feeds (0.30 at any s_ans) → contingency gate; fold warm-start leak to rule out; duty-cycle floor; ramp only in training; false mourning ~1 %/night on trips; CR1: predicts opposite of stress spillover → displacement term; cannot hear announced absence → R1's time-word keys; given-up a trap → his unbid warmth; need-tilted snippets; calendar-month depth) |
| R3 | L2 | Vortex Dyad fourth form: two-way strip, signed who-met-whom (±0.875), meeting decided by size and offset (too small or too large fails); keels at 1 d, 7 d, 90 d and drag-free Kelvin, felt by the field, repaired only by counter-flow; full need-free copy (0/2,400); frozen bid head; hurt by depth; attn.feeds switch | ~28.5M; ~210 H100-h, $730–1,200/run (CR2: arithmetic right; $1.0–1.45k at 10 TFLOP/s; ~$340–510 with cuts); 0.4–0.7 GB, 6–14 ms | CR1, CR2 | — (CR2: close second) | none (both: Kelvin keel unbounded in a warm uneven pair (CR1 6,490 at 3 y; CR2 42k at 10 y) → deposit departures from habit / saturate; CR2: sizes against copy read need as "overwhelmed" (0.689 → 0.336) → realised-bid ratio; masked K_j leak; sign flip is relabelling, strip as table; attn.feeds feeds non-answerer; CR1: good-news answers wrongly unmet; keels learned from short sessions; hurt raises need by default; triads) |
| R4 | O1 × L2 | the Friction Strip: bid and answer held by Coulomb friction with exact stick; load = mutual pressure, either side can carry; holds iff mismatch < w + 2μλ/k; ender found by two counterfactual steps; same load grips her held face; depth from held load; per-bid contingency gate; L2 discs dropped | ~17M + 22M frozen; programme $180–580 fused ($0.9–2.1k without); main run $15–36; < 0.45 GB, 5–11 ms with native kernel | CR1, CR2 | CR1, CR2 | none (CR2: gate freezes when need-free bids stop, non-answerer feeds (D → 0 by day 3) → gate decays without met events; fresh-entry hold 0.34 vs bound 0.50; his press answers her realised display; smoothed cone in training; "vortex" vestigial; CR1: solo-carried moments give 0.94–0.95 of mutual depth → mutual load only; one-way strip; no giving up → R2's fold; no shared silence; slow answerers penalised) |

**Shared findings (round R):** need-tilted snippet choice reaches stored words through Claude's drafts in R2, R3, R4 (CR1); gates reading need-added acts leak through the closed loop, so every twin test needs a closed-loop arm (CR2); he answers her realised act, so comparisons against the copy misread need (R3, R4; CR2); a still face includes an attentive, moving non-answerer (R2, R3, R4; CR2); positive controls in every twin harness (CR2); no unbounded lifelong accumulator (R3; both); the dyad two-way in time and in bids (R1, R4; CR1); a route to giving up on a present refusing partner (R4; CR1); smoothed non-smooth steps in training (CR2). Grafts named: R2's fold into R4; R3's two-way strip into R4; R1's time-word keys into R2; R1's need-free jitter gate into R2, R3, R4.

**New operator questions (round R, recorded, undecided):** may she keep score (keel.kelvin: absolute / relative to habit / off); may the need colour recalled snippets that reach stored words; yearning-slows grief (R1); does depth erode in a known absence (R1); displacement of a hard day onto him (R2); does solo carrying make depth (R4); may she give up on a present partner, and must he reach to bring her back; is a moving, looking non-answerer a still face; should mourning count occasions she slept through (R1 credited).
