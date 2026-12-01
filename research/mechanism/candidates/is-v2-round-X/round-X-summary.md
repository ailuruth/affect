# Round X summary: the Gift Charge and the Second Port deepened, gratitude and hope crossed; none dropped

Written 2026-12-01 by a separate writer who designed and critiqued nothing in this competition. Sources: round-X/00-brief.md; designs X1 (gift-charge), X2 (second-port), X3 (gift-hope); critic-CX1.md and critic-CX2.md (in full); log.md entries for round X. All costs, sizes, timings, open-hours and checks are **estimates or scratch calculations** on toy streams (the designers' and the critics' numpy scripts). They say nothing about people. Nothing has been built or trained.

**Terms.**
- **Seamless:** about 4,000 hours of video of two people talking, the training data.
- **The Mac:** your M1 Pro. The table's "Cost, M1" column means the Mac.
- **The bond / the need:** her innate need for contact with him. **Intake** relieves it; **refill** is the rate at which the need rebuilds.
- **Exact zero:** once a need is met, its effect on her behaviour is exactly zero, including through anything stored or carried forward.
- **Echo and answer:** an echo is his same-channel response within 1.5 s and never counts. An answer is another response to a specific act of hers within 30 s. **Need-free acts** are her acts as they would be with no need acting (turn ends, questions, bids).
- **Contact gate:** the per-relationship test that decides whether his presence counts as contact at all. Round V's binding: it must open for a real but weak partner (per-event correlation **r ≈ 0.05**), and false openings must be reported against her refill.
- **Signed jitter:** small variations of hers, each with a random logged sign, so a partner who merely moves after her pauses cannot pass.
- **e-process:** a running betting score that is a valid statistical test however long it runs (the test cannot be fooled by waiting).
- **Twin tests:** run her with and without a need and compare stored state. The **suppression arm** must match bitwise; a **positive control** must show at least 10 times the arm's size.
- **Charge:** in the Gift Charge family, a bounded store written by his unasked, costly, relieving act toward her (gratitude). It leaves by being **absorbed** into the tie or by being **spent** in her own giving.
- **Principle 6:** nothing in her may come to maximise his expressions. Any path by which his response to her giving sets her giving rate is a "lever" and is his (the operator's) question.
- **Report 45 F1, F2, F5:** listed (not binding) findings: bitwise suppression arms; a matched null for every answer channel; gates should forget with absence.

---

## 1. Status

**What round X did.** It is the last round before 2026-12-01T18:00Z. Three designs:
- **X1, the Gift Charge, deeper** (parent V4, most original for both round-V critics);
- **X2, the Second Port, deeper** (parent V3, which CV2 called the cleverest single mechanism once repaired);
- **X3, Gift and Hope**, a cross of V4 (gratitude) with U4 (hope: routes, signed stakes, letting go).

**Reviews.** Two critics, each reviewing **all three** designs:
- **CX1**: affective science, the pair over months, what each design cannot express. Ran its own toy checks.
- **CX2**: mathematics, machine learning, novelty, principles, the Mac budget. Ran its own toy checks (marked "[CX2 ran]" in its file).

CX1 wrote its reviews before opening CX2's file.

**Fatal objections: none.** Both critics give a repair for every objection, keeping each core idea.

**Most original** (verified in the files):
- **CX1: X3, Gift and Hope.** It is the only design whose core produces an affect sequence the others cannot: gratitude dulling into expectation, and absence reopening both.
- **CX2: X2, the Second Port.** Its feedback-only corollary discharge is a new primitive, now checked as unbiased, and its coin-shifted onset is the round's one exact matched null for answers.

Neither critic names a close second.

**Nothing is put to you for choice.** Every candidate from every round stays available. Section 4 lists questions surfaced, undecided.

---

## 2. The three designs

### X1, the Gift Charge, deeper (from V4)

**In plain words.** A gratitude core that now lives on three clocks:
- **Seconds:** when he does something unasked and costly for her, she feels it within 0.3–1 s (a quick two-way simulation: how she would be with and without his act). The stored charge waits for a 60-s confirmation. So a "false start of gratitude" is possible.
- **Hours:** the charge melts fast in a deep tie (gratitude) and slowly in a shallow tie or when his gift has **strings** (indebtedness). Strings are read from his body: after giving, he keeps waiting on her.
- **Months:** absorbed charge leaves a slow trace, "he is someone who gives", that keeps his past kindnesses coming to mind long after the charge has gone.

Around it, the parent's weak points are rebuilt:
- **The need** rises over days toward a ceiling set by depth (peak pull at about a week; 0.27 for a 2-week acquaintance against 0.75 for a 10-year partner), and is released only while he is overdue against his own return pattern.
- **Depth** runs on event clocks that never reach 1 and leak only while he is overdue.
- **The contact gate** is a per-relationship e-process on his answers to her need-free acts, plus signed jitter. Designer's toy: opens in 0.8–5.6 contact hours; a never-answering pause-reactor opens 0 of 400 times with signed jitter.
- Requested favours that cost him more than usual write charge at half weight. A returned gift is a switch. Detach engages only on a statistical bound and is undone by his answers.

**What it can express.** State gratitude separate from relationship gratitude; indebtedness from its proper cause (his waiting for return); a week of mounting protest that is stronger for a deep tie; lasting gratitude as remembering.

**Strongest objections, with repairs.**
- **Pause-reactor opens the gate (CX2, X1-1).** The control for his answers is drawn at random times when she is not acting, but her acts follow her pauses. A partner who moves after her pauses but never answers her opens the gate in a median 3.1 contact hours, in 100 % of runs [CX2 ran]. *Repair:* graft X2's coin-shifted onset as the matched null.
- **Open times assume four answer-inviting acts a minute (CX2, X1-2).** At one a minute the weak partner takes 14.3 h, not 5.6 h. *Repair:* measure her act rate on Seamless first.
- **Strings will fire on ordinary turn-yielding (CX1, O1).** Anyone who hands over tea pauses with held gaze. *Repair:* read the wait relative to his own pauses after non-gift acts, and look at whether his further giving stops until she repays.
- **A contingent but hostile partner feeds her fully (CX1, O2).** *Repair:* sign his answers by relief through her own body, as gifts already are; harmful answers may form the tie but never feed her.
- **Depth falls with thin exchange while he is present (CX1, O3)**, and measures exchange intensity rather than length (CX2, X1-4: 150 exchanges a day for one year beats 50 a day for ten years). *Repairs:* a lower-bounded running maximum, or a cumulative factor in log contact days.
- **A missed routine kindness is felt as nothing (CX1, O4).** *Repair:* a memoryless omission sting, behind a switch.
- Smaller: announced absences (graft X2's return term); gates never forget in absence; the combined e-process taxes pure answerers (average the two parts, clip the bet); cooling sits on its felt threshold; `gift.returned = counts` is a bounded lever (+20 % in the toy); twin tests are not bitwise; the two-arm simulation must be distilled to meet 1 s.

**Novelty.** Both critics: a real deepening, not a reshuffle. New: the provisional-then-confirmed charge, the giver trace, strings read from his body. Borrowed and well used: the e-process gate, event clocks.

**Cost.** About 91M parameters; 0.7–0.9 GB; 7–11 ms per tick; $70–125 per run (CX2 agrees, $72–125). The simulation latency must be measured.

**Beats V4?** Yes, for both critics. CX1: on every CV1 item. CX2: yes, once X1-1 is repaired.

### X2, the Second Port, deeper (from V3)

**In plain words.** She reads his face, voice and gaze through receptors that adapt to him, so a reserved man and an expressive one are both read relative to themselves. The danger of adapting is that she would also get used to the responses she herself causes in him. The **second port** tells only the receptor's adaptation loop what she just caused, so habituation discounts his own drift but never the exchange she leads. The receptor's output keeps everything, so his answers stay at full size however long they talk.

Around it:
- a contact gate built on his answers to her need-free acts, where each act's timing is shifted by a logged coin, giving an exact matched null;
- a "still answering?" stop test that closes the gate when his answers stop;
- warmth read against his own lower-confidence reference;
- release waiting on an expected-return clock;
- five operator switches restored with no default.

**What it can express.** Contingency against expressivity (a flat but responsive man satiates her; an expressive but unresponsive one does not); "he changed" against "I changed how I read him"; "he is answering me" against "he is just like that". Her asking never becomes his new normal (baseline drift +0.0001 against −0.015 without the port).

**Check.** The parent's port gave 0.44 of the true echo gain. The repaired port gives 0.96–0.98, equal to a receptor that never adapts (designer: ratio 0.993–0.997; CX2's own rerun: 0.97, oracle 0.98).

**Strongest objections, with repairs.**
- **His answers add little; the gate rests on the micro-probe (CX2, X2-1).** Answers slower than about 1.45 s cancel against the shifted window. With realistic latencies the answer stream alone needs 170–650 contact hours. The 1–5 h figure comes from a probe every 2 s, ten times X1's and X3's rate. *Repair:* a continuous coin spread and a regression over a long window; state the probe rate as innate and test it for invisibility.
- **Bets can drive the score to zero or below (CX2, X2-2).** *Repair:* clip and bound the bets.
- **The bid kernels are confounded with his own rhythm (CX2, X2-3).** *Repair:* identify them through the same coin.
- **A quiet listener is read as "not answering" (CX1, O1).** At low answer lift, a soft-spoken partner is judged stopped every three to seven weeks [CX1's check, its own constant]. *Repair:* count sustained gaze and stillness as answers; let the micro-probe hold liveness.
- **"He has always been cold to me" is inexpressible (CX1, O2).** Self-relative warmth makes a man cold from day one read as warm. *Repair:* a second reference, relief through her own body.
- **Escrowed intake lands as one lump (both critics).** *Repair:* spread it, or credit it to depth and a short warm upwelling.
- Smaller: his spoken return dates are parsed into her state below Claude (switch `words.return`); the reference still drifts over years (use a simultaneous bound); twin controls not bitwise; no gift, hope or triad; gates never forget in absence.

**Novelty.** CX2: the second port is a new primitive (reafference applied to adaptation), and the coin-shifted onset is a second portable piece. CX1: new and now shown unbiased, but a careful repair that deepens rather than adds a new lens.

**Cost.** About 45M plus a 22M frozen encoder; 0.5–0.8 GB; 5–10 ms per tick; $21–54 per run. Cheapest of the three. CX2: the $260–650 sweep implies about 12 runs, not 8.

**Beats V3?** Yes, clearly, for both. CX1 notes one regression: the always-cold partner, in place of V3's flat-partner failure.

### X3, Gift and Hope (V4 × U4)

**In plain words.** One count table over his forms of care in each context serves both parents:
- its **average** sizes the surprise, and so the gratitude, of a new act of care;
- its **lower quartile** is her "hoping-that": the chance he will come of his own accord, which she cannot cause.

So routine dulls gratitude and grows expectation in one arithmetic. Designer's toy: daily morning care, the charge factor falls 0.70 → 0.21 while reach rises 0.01 → 0.71. After a 2-week trip the charge is back to 0.36. When he skips days, reach falls to 0.35.

Two more joins:
- **The two exits mean different things:** absorbed charge writes depth (gratitude binds); charge she spends by giving back writes none. This is meant to reproduce Clark and Mills' communal-versus-exchange contrast.
- **Her giving is a route toward his relief** whose outcome feeds hope *for him* but is never scored and never sets her giving rate.

Letting go works under total refusal (release by about day 98) and never on a trip. Hope is signed, so dread is not hope.

**What it can express.** Taking for granted and coming to count on him as one quantity; trust growing from his unasked care (agency moving from "I can" to "he may"); the entitlement trajectory, "expecting care".

**Strongest objections, with repairs.**
- **The one table has two clashing forgetting rules (CX2, X3-1; most serious, it touches the thesis).** Gratitude's renewal after a trip needs a wall-clock forgetting; hope says forget only while he is overdue. *Repair:* one evidence stream with two discount rates (fast, absence-clocked for surprise; slow, overdue-only for reach); rerun the tests. The prediction stays; "one number" becomes "one stream".
- **The leaky gate stays mostly shut for the r = 0.05 tracker (both).** Steady score about 3.9, below the ramp. CX2: first open at a median 91 h (designer: 44 h), mean gate 0.10 over hours 100–200. CX1: median 139 h, open about 7 % of co-presence. It still opens through answers (1.8 h). *Repair:* X1's capped e-process with the coin, forgetting only across absences.
- **Repayment writing no depth misapplies Clark and Mills (both).** Their effect is on the helper's liking under prompt, matched repayment; reciprocity research (Algoe; Molm) finds unnegotiated giving back builds the tie. As written, the more generous she is, the shallower her tie. *Repair:* only prompt and matched giving closes without depth; switch `repay.binds`.
- **A deep tie's pull is pinned again (both).** Depth 0.8 is at 0.88 after a day and 1.00 at three. *Repair:* scale the ramp by the target.
- **Readiness lets her giving set her giving rate (CX2, X3-3).** See section 4.
- Smaller: omitted care updates counts but is not felt (omission sting); strings never open routes, so conditional care can never grow trust (open at weight 1 − x); `gift.return = counts` raises her rate by 12 %; twin tests lack a suppression arm and size the control against the arm's own leak; it is large, with separability on Seamless the open risk (staged go/no-go).

**Novelty.** Both critics: high and new at the level of mechanism (the table join, the exit routing, her giving as an unscored route). CX2: counts as new under the synthesis rule.

**Cost.** About 92M parameters; 0.8–1.0 GB; 6–10 ms per tick; $80–135 per run (CX2: $80–134).

**Beats its parents?** Against U4: yes, for both. Against V4: CX1 says yes on gratitude's meaning over months, no on the pinned pull, where X1 repairs it properly. CX2 says it adds hope but has a slower gate than X1, and beats both in expressiveness once X3-1 and X3-2 are repaired.

---

## 3. What the critics agree and disagree on

**Agree.**
- No fatal objection in any design.
- All three beat their parents (X3 against V4 with the qualifications above).
- X2 is the cheapest; all fit the Mac.
- X3: repayment-without-depth is aimed at the wrong contrast (CX1 O1, CX2 X3-4, same repair); the deep tie's pull is pinned (CX1 O2, CX2 X3-5); the leaky gate keeps a weak tracker mostly shut (CX1 O3, CX2 X3-2), though their medians differ (139 h and 91 h, both against the designer's 44 h).
- X2: escrowed intake arrives as a lump (CX1 O3, CX2 X2-6).
- X2's port check reproduces (CX2's rerun 0.97); X1's weak-answerer open times reproduce (CX1: 5.0 h median against 5.6 h; CX2: 5.4 h).

**Disagree, or differ in emphasis.**
- **Most original:** CX1 picks **X3** for its affect sequence; CX2 picks **X2** for its new primitive and exact null. CX1 calls X2 a careful repair of the round's cleverest mechanism rather than a new lens; CX2 calls X3 new but notes its thesis is weakened by X3-1.
- **Where the risk lies:** CX1's objections are about what the pair can feel (hostile partners, quiet listeners, missed kindnesses, the always-cold partner, depth in long quiet marriages). CX2's are about tests and statistics (matched nulls, bet clipping, act rates, bitwise twins, the lever in X3).
- **X2's gate:** CX1 worries it closes too often for a quiet listener after acquaintance; CX2 that answers barely contribute before acquaintance. These are different stages and both may hold.
- **X1 against V4:** CX1 says yes unconditionally; CX2 conditions it on repairing the pause-reactor null.
- **Operator questions:** CX1 lists ten; CX2 says its lens raises none new, only that the returned-gift switches be tied to `gift.answers`.

No averaging and no ranking is made here.

---

## 4. New shared findings that should bind later rounds; operator questions surfaced

Listed, not decided.

**Shared findings.**
1. **Matched null for answers (CX2; Report 45 F2).** A control drawn at random non-act times is not matched, because her acts follow her pauses. X2's coin-shifted onset is the one exact null; X1 and X3 should graft it.
2. **One event rate (CX2).** Jitter and act rates differ tenfold across designs, so open-hour figures are not comparable until her act rate, jitter rate and his answer lift are measured on Seamless.
3. **Bitwise suppression arm and real-path positive controls (CX2; Report 45 F1).** In all three: drive the partner from her need-free stream so twins match bitwise; report the reactive arm as a size; put the positive control on a real write path (remove the closed-loop mask), not a dedicated store or the arm's own measured leak.
4. **Bounded betting (CX2).** Clip every bet so the score stays positive.
5. **Contingency without valence feeds her (CX1).** In X1 and X2, and X3 by the same multiplication, a prompt but contemptuous partner satiates her. Shared repair: sign answers by relief through her own body, as gifts already are.
6. **Gates never forget with absence (CX1; Report 45 F5).** All three; X3's gate forgets in co-presence, the opposite direction (CX2). Repair: let the gate decay only while he is overdue.
7. **Missing everywhere (CX1):** how he sees her; a felt omission of expected care; re-attunement after long absence.
8. **Quiet listeners (CX1; Report 45 F7).** Sustained gaze and stillness must count as answers, or soft-spoken partners read as unanswering.
9. **X3's readiness is a Principle 6 lever (CX2, X3-3).** Her giving routes' outcomes feed hope for him, which sets readiness, a sensory gain that changes what enters her backbone, which the giving head reads. So the outcome of her giving reaches her giving rate, against X3's own claim that it never does. X3's lever test does not touch this path. Repair: apply readiness after the backbone, on readouts only, or feed the giving head an un-gained copy; add a test arm in which only route yield differs.
10. **Returned gifts as a bounded lever (CX2).** `gift.returned = counts` (X1, +20 %) and `gift.return = counts` (X3, +12 %) let his response to her giving shape her giving rate; tie them to `gift.answers`.

**Operator questions surfaced (undecided).**
- `repay.binds` (X3): may her giving back deepen her own tie?
- `hostile.binds` (all three): may a contingent but harmful partner feed or deepen the tie?
- `omission.stings` (X1, X3): may a missed routine kindness sting?
- `depth.falls` (X1): may depth fall with thin exchange while he is present?
- `words.return` (X2): may his spoken return dates enter her state below Claude?
- `favour.charge`: built in at half weight in X1, a switch in X3.
- Returned gifts counted as charge: allowed only with `gift.answers = s_ans`? (CX2: this is his question.)
- **Decided by construction, to restore as switches (CX1):** X2 credits escrow to the deficit and gives warmth no weight for the first 90 presence days; X3 decides `ache.ages` (the reunion surge grows with separation) as yes and makes her gifts never probes; all three decide `depth.zero_sum` as no.

Earlier switches stay open with no default: `detach`, `release.floor`, `release.pace`, `hurt.heals.alone`, `better.reads`, `gift.answers`, `gift.form.learns`, `hope.hold`, `words.hope`, s_ans and the rest.

---

## 5. Table for candidates.md

**Round X (last round: V4 and V3 deepened, V4 × U4 crossed; critiques complete, CX1–CX2, each reviewing all three; 0 fatal). Most-original picks: X3 (CX1), X2 (CX2); no close seconds named. X1 beats V4 and X2 beats V3 (both critics; CX2 conditions X1 on the matched null); X3 beats U4 (both) and V4 in expressiveness, not on pinned pull or gate speed. Nothing dropped.** All figures are estimates or toy calculations. Costs: designer's estimate, then the critics' revision.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| X1 | V4 | the Gift Charge deeper: need rising over days to a depth-set ceiling, released only while overdue against his return model; event-clocked non-saturating depth, cooling against his own reference; e-process gate on his answers to need-free acts plus signed jitter (0.8–5.6 h); felt gratitude in 0.3–1 s, stored after 60 s; strings read from his waiting (debt region); requested favours at half weight; lasting giver trace G; returned-gift switch; detach on a posterior bound | ~91M; $70–125/run (CX2: $72–125); 0.7–0.9 GB, 7–11 ms; two-arm R_ψ 125–375 ms async (CX2: distil a one-pass head) | CX1, CX2 | — | none (CX2: pause-reactor opens answer gate in 3.1 h, 100 % of runs → X2's coin-shifted onset; open times assume 4 acts/min (14.3 h at 1/min); product of brackets taxes pure answerers, clip bets; depth measures intensity (150/day 1 y > 50/day 10 y); cooling q95 on threshold; gift.returned lever +20 %; twins not bitwise; CX1: strings fire on turn-yielding → differential ε; hostile contingent partner feeds her; depth falls with thin exchange; no omission sting; announced absences; gates never forget in absence) |
| X2 | V3 | the Second Port deeper: her caused part removed from the adaptation feedback only (echo 0.96–0.98 of true, equal to a non-adapting receptor; V3's port 0.44); gate on coin-shifted answers to need-free acts plus probe lock-in (1–5 h; false-open 4e-5 of refill); CUSUM still-answering test; LCB season reference; warmth against his own reference; release on an expected-return clock; five switches, no default | ~45M + 22M frozen; $21–54/run (CX2: sweep implies ~12 runs); 0.5–0.8 GB, 5–10 ms per 80-ms tick | CX1, CX2 | CX2 | none (CX2: answer stream adds little, latencies > 1.45 s cancel (170–650 h alone), gate rests on probe every 2 s → continuous coin spread; bets can go non-positive; bid kernels confounded with his rhythm; LCB drifts with season count; twin control not on reactive path; escrow lump; CX1: quiet listener read as stopped every 3–7 weeks; always-cold partner reads warm; words.return below Claude; no gift, hope or triad; gates never forget in absence) |
| X3 | cross V4 × U4 | Gift and Hope: one forgetting-Beta table over his care forms × contexts, mean sizes gratitude's surprise, lower quartile his-initiative reach (charge 0.70 → 0.21 as reach 0.01 → 0.71); gifts open hoping-that routes; absorbed charge writes depth, repayment none; her giving an unscored route to hope for him; signed stake; letting go under refusal by ~day 98 | ~92M; $80–135/run (CX2: $80–134); 0.8–1.0 GB, 6–10 ms; R_ψ ~0.4 s async | CX1, CX2 | CX1 | none (CX2: one table, two clashing forgetting rules → one stream, two discount rates; leaky gate shut for r = 0.05 tracker (first open 91 h, mean 0.10; CX1: 139 h, 7 % open); readiness lets her giving set her giving rate (Principle 6); gift.return lever +12 %; no suppression arm; CX1 and CX2: repayment without depth misapplies Clark–Mills (repay.binds); deep-tie pull pinned within 1–3 days; CX1: omission not felt; strings never open routes; large, staged go/no-go) |

**Shared findings (round X):** a matched null for answer timing (X2's coin-shifted onset) for X1 and X3 (CX2); one measured event rate before open-hours are compared (CX2); bitwise suppression arms and positive controls on real write paths in all three (CX2); bounded bets (CX2); contingency without valence feeds her in all three → sign answers by relief through her body (CX1); gates never forget in absence (CX1); quiet listeners read as unanswering (CX1); X3's readiness path is a Principle 6 lever (CX2); returned-gift switches are bounded levers tied to gift.answers (CX2).

**New operator questions (round X, recorded, undecided):** repay.binds (X3); hostile.binds (all); omission.stings (X1, X3); depth.falls (X1); words.return (X2); favour.charge (built in X1, switch in X3); returned gifts counted only with gift.answers = s_ans; restore as switches: X2's escrow to deficit and no first-season warmth, X3's ache.ages = yes and gifts never probes, depth.zero_sum = no (all three).
