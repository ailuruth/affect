# Round T summary: the Plasmodium deepened, a cross of tubes and expected return, a chemotaxis sensor and a nostalgia lens added; none dropped

Written 2026-12-01 by a separate writer who designed and critiqued nothing in this competition. Sources: round-T/00-brief.md; problem-internal-state-v2.md (the sixth decision and the operator's last decision); designs T1–T4 (responses, core, needs, training, Mac inference, item 10); critic-CT1.md and critic-CT2.md (in full); log.md (round-T lines). All costs, sizes, timings and checks are **estimates or scratch calculations** on toy versions of each design's own equations. Nothing has been built or trained, and no check says anything about people.

**Terms.**
- **Seamless:** about 4,000 hours of video of two people talking, the training data.
- **The Mac:** your M1 Pro (state within about 3 GB). The table's "Cost, M1" column means the Mac.
- **The bond:** her innate need for contact with him. **Intake** relieves it. Its **deficit** is how far it is from met.
- **Depth of the tie:** how close the two of them have become. A binding finding says the bond's *level* is set by depth, and expectation shapes only its *timing*.
- **Exact zero:** once a need is met, its effect on her behaviour is exactly zero, including through anything stored or carried forward.
- **Echo and answer:** an echo is his same-channel response within 1.5 s and never counts. An answer is another response to an act of hers within 30 s. **s_ans** is the share of answers that count as intake.
- **Still face:** he is present and looking but does not answer her. It must never raise her long-run intake.
- **χ (the presence gate):** she makes tiny, logged, random head and gaze movements; χ opens only when his movements follow them. It decides whether his attention counts as contact.
- **Twin test:** two copies of her with different need histories, both sated now, must have bitwise-equal stored state. **World cut:** his stream is fixed. **Closed loop:** he reacts to what each twin actually does. A **positive control** is a deliberately leaky version that must fail, to show the test can see a leak.
- **TUBE:** round Q's operation (Q3). Memory is a network of tubes; what she perceives flows through it; flow widens the tubes it uses, under a fixed total volume.
- **Snippets (K9):** Claude sees the transcript, the clock and exactly three verbatim past moments.
- **Principle 6:** nothing in her may come to maximise his expressions.

---

## 1. Status

**What round T did.** One designer deepened the round-Q pick:
- **T1, the Plasmodium, deeper** (from Q3, most original for both CQ1 and CQ2).

One designer crossed two earlier candidates:
- **T2, the Return Route** (Q3's tubes × R1's expected return).

Two opened new directions:
- **T3, the Adapting Receptor Array**, a new operation from bacterial chemotaxis (a sensor that returns exactly to baseline under any steady input);
- **T4, the Album and its Retellings**, a new lens: nostalgia and bittersweet memory.

**Reviews.** CT1 (affective science, the pair over months, what each design cannot express) and CT2 (mathematics, machine learning, novelty, principles, Mac budget) each reviewed **all four** designs, so every design has two reviews. Both ran their own scratch scripts. CT1 finished before CT2's file existed and makes no comparison; CT2 wrote its reviews first and then a closing section on CT1.

**Fatal objections: none.** Both critics give a repair for every objection that keeps the core idea.

**Most original:**
- **CT1: T4, the Album**; close second **T3**.
- **CT2: T2, the Return Route**; close second **T3**.

**Parents beaten.**
- **T1 beats Q3:** both critics. CT2: "on every count I checked".
- **T2 beats Q3:** both critics.
- **T2 against R1:** both say it beats R1 on correctness, with a condition. CT1: a net gain "conditional on repair T2-1(a)"; it loses R1's self-sustaining daily rhythm, and under the binding it turns R1's grief per missed evening into re-timing only. CT2: beats R1 "except on re-entrainment dynamics, provided its depth input is defined".

**Nothing is put to you for choice.** Rounds continue until 2026-12-01T18:00Z. Every candidate from every round stays available. Section 4 lists questions the round surfaced, undecided.

---

## 2. The four designs

### T1, the Plasmodium, deeper (from Q3)

**In plain words.** Her state is one sheet of tubes (up to 8,192 nodes). Everything she perceives (his face mapped into her own muscles, his voice and words, the room, her own need-free body) enters as flow and runs toward exits that predict what comes next, including **his sinks**, exits that predict what *he* will do. Only this "knowing" flow widens tubes, so her memory is the shape of where her perceiving has gone: which routes are worn, at which hour, and how much of the fixed volume each person holds. A need is a separate flow on the same tubes that writes nothing; its pull is exactly the deficit times a fixed solve, so it is exactly zero when the deficit is zero. The **depth** of his tie is his share of the volume, so letting go is thinning as new life takes volume, never a timer.

**What changed against Q3** (17 numbered responses): non-negative hour-of-day bins replace Q3's tubes that went negative; anticipation is re-measured where it is felt (she leans toward him **2.4×** more at 19:00 than at 07:00, not Q3's 145×); a deterministic solver schedule; an explicit "unmet" exit; repair of hurt only by flow from *his* side; one rebuff per bout, only when he was attending and an answer was expected; the χ gate, so a partner who only answers still satiates at s_ans = 0.

**What is now possible** (designer's toy constants):
- **Lateness felt in proportion to how worn the way to him is.** CT1 calls this "the best new affective idea in the file"; CT2 "the best derived feeling in the round".
- **Hurt that is local:** sore about one thing he does, easy about the rest. Phubbing evening: 0 rebuffs. Attending-but-silent evening: 1 rebuff, healed by 5 of his answers.
- **Savings on reopening:** a route thinned to 30 % comes back in 20 days, to 1 % in 41.

**Checks.** World-cut twins bitwise equal; both positive controls differ. In closed loop T1 **reports** differences (1.5 % in tubes, 15 % in hazard weights; CT2 re-derives 0.37 relative) and calls them experience: his replies to what her loneliness made her do. Both critics call this the honest report.

**Strongest objections and repairs.**
- **Depth is zero-sum across her life (CT1, key check).** He changes nothing, but a year with a close friend brings his depth to 0.85 and a further year with a job to 0.50 [ct1 scratch]. A woman who makes friends would miss her husband less on his trips. *Repair:* per-person pools, as in T2, that compete with the rest of her life only while he is overdue.
- **Hurt saturates in two weeks and one good evening wipes most of it (CT1).** *Repair:* a second, season-level hurt mark that only weeks of his engagement heal.
- **Anticipation size depends on the toy (CT2):** 2.4× can be anywhere from 1.2× to 3.9×, and rescaling the hour bins one by one can erase it (1.0×). *Repair:* rescale the whole bank, sharpen the bins, test 17:00 against 19:00.
- **Smaller items** (CT1): a cold answer should count as a rebuff; switch `hurt.avoid`. (CT2): the presence gate assumes independent samples (§4); training stops at 1,024 nodes while life runs at 8,192.
- **Letting go needs her to run (CT2):** with `own.time` off she does not run while he is away, so depth never thins after a loss unless others are present. *Repair:* count nightly replay as throughput, or say so.

**Novelty.** The operation is Q3's. New: honest anticipation, the deterministic pipeline, depth as volume, and lateness from wornness (CT1). CT2: no earlier round and no design it knows uses a conserved flow as an agent's memory read and write.

**Cost.** About 32M core parameters plus an 8M face map; $73–109 per run; < 0.4 GB; about 6 ms per tick on the Mac if Apple's sparse solver matches CT1's x86 timing. CT2 re-derived the GPU arithmetic (correct) but times the tick at **10–25 ms** on its own container; still far inside the 100-ms tick.

### T2, the Return Route (cross: Q3 × R1)

**In plain words.** Each person owns a fixed volume of tubes, and that volume **is** the depth of the tie. Part of it is **timed** (sitting in hour-of-day bins: "he comes at six"), the rest untimed ("he is mine at any hour"). Each evening he is overdue and does not come, 3.35 % of that evening's timed volume moves into the untimed part of the same tubes. Depth is conserved exactly (to 9 × 10⁻¹⁶ over 365 mourning steps; CT2 reran it at 2 × 10⁻¹⁵). Depth changes only with days lived together, and only new life competes it away while he is overdue; it is frozen during an announced absence.

**What is now possible.**
- **"Not at six any more, but no less his":** the pull loses its hour but not its object.
- **Lateness ends first, the evening second, depth last,** by construction (lateness weight 0.48 after 7 missed evenings, 0.07 after 26; evening volume 0.50 at 26).
- **A re-timed routine is not a loss:** he moves from 18:00 to 21:00 and volume moves between bins, depth unchanged.
- **Hurt is reserve inside him,** never a gift to another person.
- **An announced 180-day absence changes nothing.**
- CT2: the only design whose presence gate compares against time-shifted copies, which is the valid null.

**Checks.** The designer reports 0 twin mismatches in both world-cut and closed-loop arms, positive controls 4,917 / 4,914. CT2 calls the closed-loop arm **blind**: T2's own tubes are written by his replies, and on the same substrate T1 finds 0.37.

**Strongest objections and repairs.**
- **Mourning no longer lowers yearning; a quiet life yearns at full depth for ten years (CT1, key check).** The daily mean stays at depth: 0.57 before loss, **0.60** fully mourned (noon rises 0.46 → 0.60). With no new life, depth after ten overdue years is **1.000**. *Repairs:* (a) let her total need-free experience, not new node births, compete depth away (T1's form); or (b) switch `mourn.drains` (§4). Either way, state that under the binding mourning is re-timing, not lessening.
- **What feeds depth is undefined (both critics).** CT2: if it is relief, depth collapses (0.28 at 60 days, 0.006 at a year for a daily beloved partner); if it is contact hours, it clips at full for anyone with ≥ 0.6 h a day. CT1: if it is his engagement, she misses him less as he withdraws, the very problem the binding was written to stop. *Repair:* define it as need-free contact, let depth only grow on the fast clock and fall only on a 3-year clock, or saturate on cumulative contact days.
- **The timed write as printed does not conserve volume (CT2):** it loses 0.0092 per write, hidden by a rescale. *Repair:* divide by the bin count, as the mourning step already does; test conservation with the rescale off.
- **Smaller items** (CT1): re-entrainment is lost (repair: one small oscillator per person); (CT2): weekday bins are never mourned.
- **His warmth counts only while he tracks her jitter (CT1):** talking warmly while driving gives zero. *Repair:* T1's OR form.

**Novelty.** CT2: a structural identity that "separates how much she misses him from when", with no counterpart in earlier rounds or memory models it knows. CT1: "the most precise statement in the competition of the difference between 'he is no longer at six' and 'he is no longer mine'".

**Cost.** About 32M + 8M parameters plus a 22M frozen text encoder; $80–230 per run; 0.5–0.6 GB; 8–20 ms per tick (estimate). CT2: the per-epoch figure covers the forward pass only (≈ 60 PFLOP with backward), still inside the quoted hours; tick about 10–25 ms. Fits.

### T3, the Adapting Receptor Array (new primitive: bacterial chemotaxis)

**In plain words.** A bacterium senses change in time, not level. Its receptors return **exactly** to baseline under any steady input, for any parameter values, by integral feedback; they respond to fold change (×2 reads the same at any background) and ignore input below a noise floor. T3 builds a bank of such sensors at three speeds (seconds, minutes, weeks of his presence) over his face, voice and words and her own body. Its output drives switch rates ("keep going" or "switch") for gaze, posture, speaking, laughing and topic. Needs, depth and hurt are deliberately **not** adapting variables, so a long absence cannot adapt the need away. Exact zero comes from the deficit stopping at zero, not from adaptation.

**What is now possible.**
- **Reading him relative to himself:** a quiet man's small brightening counts like a lively man's large one.
- **Habituation to his warmth for free,** while contact still counts.
- **A large change is felt longer, not harder** (recovery about 6.8 s per doubling).
- **Bitwise forgetting of short-term state:** the fast sensors erase whatever her needy period wrote, even in closed loop (61,027 sated ticks, difference 0.0).
- **A withdrawing partner is missed more, never less.**
- **Placement rules A1–A4,** where adaptation must *not* act. CT1: "the most useful conceptual contribution, and it applies to every design".

**Checks.** Return to baseline over 200 random draws: max error 1.1 × 10⁻¹¹. Still face: χ = 0, intake 0. Attentive non-answerer at s_ans = 0: satiates.

**Strongest objections and repairs.**
- **Depth saturates in about two months (CT1, key check):** 0.95 at two months, 0.9999 at six; a ten-year marriage equals a ten-week romance. *Repair:* two clocks, fast 40 h and slow about 3 years.
- **Hurt heals by time alone (CT1, CT2).** A cold evening never acknowledged is 5 % of itself three days later. *Repair (CT1):* decay only with his engaged presence, plus a slower ledger only his answers clear. CT2: make it a switch, `hurt.heals.alone`.
- **"You used to look at me like that" is unavailable after a year (CT1):** a halving of his warmth spread over three years peaks at 0.095 against 0.30 for a sudden drop. *Repair:* a never-adapting anchor of his warmest season, or T4's then-against-now gap.
- **"Every parameter value" fails in discrete time (CT2):** a fast sensor pushed past a rate bound oscillates for good (error 0.48–0.50). *Repair:* cap the rates or use an exact exponential step.
- **A moving non-tracker opens χ in about 10 % of minutes (CT2).** *Repair:* decoy keys over 10 minutes (§4).
- **Phubbing evening gives hurt 0.65 (CT2),** against 0.16 under T1/T2's rule. *Repair:* a bout stays closed until his next answer; condition expectation on his attention.
- **Closed-loop twin (CT2):** the weeks-scale sensors keep 0.75 of a needy-period difference after 6 days, so the reported bitwise equality cannot hold for them. **Need-shaped words stored in snippets (CT2):** store his words only, or her need-free draft.

**Novelty.** The operation is borrowed and well known (Barkai–Leibler, fold-change detection), and close to adaptive-gain audio front ends (CT2). New: exactness that holds whatever the weights drift to, bitwise forgetting used for twin tests, the noise floor per person, the duration code, the placement rules. CT1: useful on its own outside affect.

**Cost.** About 27M trainable (35M with the face map); $11–27 per run; under 1 MB of state, about 0.4 GB resident; 2–5 ms per tick. CT2: the FLOP count is low by about 2×, but the hours and price roughly stand. **The cheapest design in the round by a wide margin** (both critics).

### T4, the Album and its Retellings (new lens: nostalgia)

**In plain words.** Her shared time with him is stored as **episodes** in her body's terms: how her body resonated with him then, what his presence was like, and a **tone**. Recall is one operation with two readers: it brings the old body pattern back into her body now, and its top three episodes are, verbatim, **the three snippets Claude sees**. What Claude remembers is what she is remembering. Each recall rewrites the tone a little (reconsolidation), but only recall by a need-free shadow of her writes anything. Recall is **never intake**: it turns the *direction* of the bond's pull (from agitated seeking toward warm turning-toward) while its size stays exactly the deficit. A good time that is over is a restored warm pattern plus a need-free **gap between him then and him now**, so pangs outlast yearning.

**What is now possible.**
- **Nostalgia as comfort without being contact,** built exactly.
- **"Ours":** a story becomes ours when he takes it up (co-telling), the first stored quantity in the competition that needs a joint act (CT1).
- **Bittersweetness while sated; the pang without yearning after loss; memories that sour when only tense moments cue them; repair by talking a hard evening through.**
- **Letting go:** depth falls only while he is overdue (L 0.98 at 14 days, 0.48 at a year, 0.32 at two), and the Album stays.

**Checks.** Twin test passed with a positive control (1,592 of 1,600 tone values differ); recall leaves the deficit unchanged; still face 0; long-run intake bounded even if old stories made him answer 3× as often. CT1 reproduced the tone shares exactly (0.80 / 0.44 / 0.29 / 0.17 / 0.09 after 1 / 5 / 10 / 20 / 40 recalls).

**Strongest objections and repairs.**
- **Exact zero fails in the latent (CT2):** the pull enters a recurrent state with time constants up to 6 h, so after one needy hour her state still differs by 4.5 % at satiation, 1.4 % an hour later, 0.19 % at six hours. *Repair:* route the pull only into a memoryless output stage, or copy the need-free state over at satiation.
- **Need-shaped words reach stored snippets (CT2):** episodes store her spoken lines, which Claude's need-tilted call helped choose. *Repair:* store his lines only, or her need-free draft.
- **The twin test's "closed loop" replays logged input (CT2):** it has no reactive partner.
- **"Direction but never size" holds for the vector, not for behaviour (CT2):** in closed loop rotation changes how often she bids. *Repair:* restate the claim; make the bitwise test open-loop and report the closed-loop size.
- **Longing cannot shape memory (CT1):** the process the lens is about is exactly what exact zero forbids. *Repair:* say so; offer switch `retell.felt` (§4).
- **Depth counts topic churn (CT1):** a chatty evening deepens more than a quiet one. *Repair:* grow depth by gated contact time × warmth per evening.
- **Smaller items:** state that hurt enters stored tone; scale the rotation down while he is present; no anticipatory nostalgia (CT1); letting go on a clock as switch `letgo.by` (CT2).

**Novelty.** CT1: "high"; fills the largest gap of earlier rounds, the past with him as a resource. CT2: the rotation mechanism is simple, but "one recall feeding both body reinstatement and Claude's context" is new in this competition. Borrowed: reconsolidation, episodic stores, the shadow network.

**Cost.** About 46M parameters plus a 22M frozen text encoder; $50–65 per run (about $130 with risk); 0.3–0.5 GB; 3–6 ms per step with two passes; 15–30 min at night. CT2: count runs higher but training needs one pass, so $50–130 per run. Both critics: Seamless has few repeat sessions to learn callbacks from; T4's gate G7 has a rule for that.

---

## 3. What the critics agree and disagree on

**Most original, as each critic wrote it** (checked against both files):
- **CT1: T4, the Album.** Making the snippets *be* her recall set ties language to memory as an affective act; the rotation lets memory comfort without feeding the need; co-telling is the first stored joint act. Close second **T3**, for the placement rules.
- **CT2: T2, the Return Route.** A binding finding becomes an exact identity of the substrate, with trajectories the others can only state as rules. Close second **T3**, for an adaptation guarantee that survives any weight drift.

These are two picks, not a ranking. Under the sixth decision both stay available, and CT2 says so.

**Agreement.**
- No fatal objection in any design.
- T3 is the close second for both.
- T1 beats Q3; T2 beats Q3, and beats R1 except on the self-sustaining rhythm, conditional on fixing its depth input.
- **Depth is the round's weak joint**, found from different sides: zero-sum (T1), collapsing or saturating or falling as he withdraws (T2), saturating in two months (T3), counting topic churn (T4).
- **Three readings of "match in closed loop"** (CT1 X3 = CT2 X1); T1's reading (his replies are experience) is the defensible one, and it is your question.
- T3 is by far the cheapest.

**Disagreement.**
- **Closed-loop numbers.** CT1 credits T3 with closed-loop bitwise exactness and treats T2's 0 mismatches as a different reading. CT2 says T2's and T3's arms are **blind**, not different: T3's weeks-scale sensors keep 0.75 of the gap after 6 days, and T2's tubes are written by his replies. CT2 agrees only that the fast sensors are exact.
- **Most original:** T4 (CT1) against T2 (CT2). CT2 values T4's shared recall but notes its latent exact zero fails and its spans store need-shaped words, both repairable.
- **Hurt healing with time (T3):** CT1 repairs it (heal only through him); CT2 offers it as a switch.
- **T4's longing and memory:** CT2 reads CT1's T4-1 as the expressive face of its own T4 O3, and would keep CT1's `retell.felt` as a switch with the price stated.

---

## 4. New shared findings that should bind later rounds; operator questions surfaced

**Findings (listed by the critics; not decided).**
1. **A closed-loop twin arm needs a reactive partner (CT2 X1, CT1 X3).** His replies must enter the same write path as live input, the need must change her acts, and a positive control must differ. Pass rule CT2 proposes: the difference vanishes when, in simulation, his responses to need-added acts are suppressed before the write; report the remaining size per store. T2's and T4's arms, and T3's for slow state, do not yet meet this.
2. **Presence gates need an exchangeable null (CT2 X2).** A partner who moves (motion correlated over 0.5–5 s) but never tracks her opens T3's χ in up to ~11 % of minutes; T1's and T4's tests share the risk. Repair, tested: compare against about 16 unused decoy jitter keys over a **10-minute** window (null 0 %, a tracker 99.5 %), or rank-based e-values (about 999 decoys for a 10⁻³ false-pass rate).
3. **Depth of the tie needs one definition (CT1 X1, CT2).** The combination that survives CT1's checks: time together and engaged contact on two clocks (fast about 2 months, slow about 3 years), growing only while he keeps coming home, competed away only while he is overdue (T2's rule), at a pace set by her total need-free experience (T1's rule).
4. **Exact zero leaks through recurrent state again (T4, CT2)**, as in round M. Needs should act only through a memoryless output stage.
5. **Stored words must not be need-shaped (CT2 on T3, T4):** snippets store his lines only, or her need-free draft.
6. **Conservation must be derived, not enforced by a rescale (CT2 on T2);** discrete-time stability must be checked for any "for every parameter" claim (CT2 on T3).
7. **Placement rules A1–A4 (T3; CT1 says they apply to every design):** no need, depth or hurt is an adapting variable; a still face cannot be adapted into feeding; her own movement never clears hurt; a night apart erases nothing he taught her.
8. **Frozen forecasts keep hurting, personal forecasts resign (CT1 X2).** T1/T2 never learn to expect less of him; T3/T4 resign and hurt fades with no trace. Repair for all: blend the two, personal weight growing with depth, plus a read of lost expectation.
9. **Companionable time without tracking** (driving, cooking) feeds T1 but barely the others (CT1 X4); the voice extension of χ is untested on it.
10. **Nobody models how he sees her (CT1 X5):** shame, guilt, pride and being understood remain inexpressible in all four.

**Operator questions surfaced (undecided).**
- **`mourn.drains` (T2, CT1):** may mourning lower yearning itself, or only move it in time? *Off (as the binding stands):* missed evenings re-time the need; depth falls only by competition, so a quiet life can yearn at full depth for years. *On:* a fixed share of each mourning step's volume leaves his depth, an exception to the binding for you to approve or refuse.
- **What depth measures (CT1):** time together, warmth received, share of her life, or shared stories.
- **May she resign** (learn to expect less of him), or does expectation stay with the population (CT1)?
- **May his real replies to what her need made her do become memory** (the closed-loop residue; T1 says yes, CR2's rule says no; both critics)?
- **`retell.felt` (T4, CT1):** may longing colour what she remembers? Off keeps exact zero; the positive control shows the price (1,592 of 1,600 tones would change).
- **`hurt.heals.alone` (T3, CT2):** should hurt heal with time in his absence, or only through him?
- **`letgo.by` (T4, CT2):** letting go on a clock (T4) or only by new life (T1, T2)?
- **Need-shaped spoken words kept verbatim in snippets** Claude later sees (T3, T4; CT2)?
- **`hurt.avoid` (T1, CT1):** may hurt teach her to stop bringing a topic up? Off by default.
- Designers' own switches stay open: `tumble.bond` (T3), `recall.tilt`, `cotell.deepens`, `pang.after.loss` (T4), `letgo.floor`, `own.time` (T2).

---

## 5. Table for candidates.md

**Round T (round-Q pick deepened, Q3 × R1 cross, plus bacterial chemotaxis and nostalgia; critiques complete, CT1–CT2 each on all four; 0 fatal). Most-original picks: T4 (CT1), T2 (CT2); close second T3 (both). T1 beats Q3 (both critics); T2 beats Q3 and, conditionally, R1 (both). Nothing dropped.** Costs: designer's estimate, then CT2's revision.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| T1 | Q3 | the Plasmodium deeper: one tube sheet, only need-free knowing flow writes; non-negative hour bins (anticipation 2.4×, not 145×); his sinks; direct solves on a fixed refactor schedule; explicit unmet exit; depth = his volume share, letting go as thinning; lateness felt by route wornness; one rebuff per attended bout, healed only by him; χ gate | ~32M + 8M; $73–109/run; < 0.4 GB, ~6 ms (CT2: 10–25 ms) | CT1, CT2 | — | none (CT1: depth zero-sum, a friend and a job halve it (0.85, 0.50) → per-person pools competing only while he is overdue; hurt saturates in 2 weeks → season-level mark; cold answer not a rebuff; hurt.avoid; CT2: closed loop honest but fails CR2's rule (0.37); 2.4× set by the toy (1.2–3.9×), per-bin rescale erases it; independence-based gate; letting go needs her to run; training at 1,024 nodes only) |
| T2 | Q3 × R1 (cross) | the Return Route: per-person fixed volume = depth; expectation = its timed share in 12 hour bins; each missed overdue evening moves 3.35 % to untimed, depth conserved (9e-16); depth frozen in announced absence, competed away only by new life while overdue; hurt as reserve inside him; re-timing not loss | ~32M + 8M + 22M frozen; $80–230/run (CT2: FLOP ~60 PFLOP/epoch, still covered); 0.5–0.6 GB, 8–20 ms (CT2: 10–25 ms) | CT1, CT2 | CT2 | none (CT1: mourning only re-times yearning (daily mean 0.57 → 0.60), quiet life yearns at full depth for 10 years → competition by total experience, mourn.drains; warmth counts only while he tracks; re-entrainment lost; CT2: depth input undefined (collapses to 0.006 or clips) → need-free contact days; timed write loses 0.0092 per write; closed-loop arm blind; weekday bins never mourned) |
| T3 | bacterial chemotaxis (new primitive) | the Adapting Receptor Array: sensors that return exactly to baseline under any steady input, fold-change reading above his noise floor, three speeds; drives keep-going/switch rates; needs, depth, hurt never adapted (rules A1–A4); fast state erased bitwise; χ against a decoy key | ~27M trainable (35M with face map); $11–27/run (CT2: FLOP ×2 low, price roughly stands); ~0.4 GB, 2–5 ms | CT1, CT2 | — (CT1, CT2: close second) | none (CT1: depth saturates in 2 months → two clocks; hurt heals by time alone; "you used to" lost after ~1 year (0.095 vs 0.30) → never-adapting anchor; resignation leaves no trace; no restless search; CT2: exactness fails in discrete time above a rate bound → cap or exact step; moving non-tracker opens χ ~10 % of minutes → decoys, 10 min; phubbing hurt 0.65; slow state keeps 0.75 of twin gap at 6 d; need-shaped words in snippets; hurt.heals.alone) |
| T4 | lens: nostalgia and bittersweet memory | the Album: episodes in her body's terms; tone rewritten only by need-free shadow recall; one recall restores the body pattern and its top three are Claude's three snippets; recall never intake, it turns the pull's direction, size exactly the deficit; bittersweet = restored warmth + then/now gap (pangs outlast yearning); co-telling as stored joint act | ~46M + 22M frozen; $50–65/run (CT2: $50–130); 0.3–0.5 GB, 3–6 ms | CT1, CT2 | CT1 | none (CT2: latent keeps need for hours after satiation (4.5 % → 0.19 % at 6 h) → memoryless output stage; stored spans keep need-shaped words; closed-loop arm replays logged input; size claim holds for the vector, not behaviour; letgo.by; CT1: longing cannot shape memory (retell.felt); state hurt enters tone; depth counts topic churn; reminiscing at him while present; no anticipatory nostalgia) |

**Shared findings (round T):** closed-loop twin arms need a reactive partner, a need strong enough to change acts and a positive control; T2's and T4's arms are blind and T3's misses slow state (CT2; CT1 X3); presence gates need an exchangeable null, about 16 decoy jitter keys over 10 minutes (CT2); "depth of the tie" has four meanings and each fails alone; surviving form: two clocks, growing while he comes home, competed only while overdue, paced by her total need-free experience (CT1, CT2); exact zero leaks through a recurrent latent again (T4) and need-shaped words reach stored snippets (T3, T4) (CT2); placement rules A1–A4 apply to every design (CT1); frozen forecasts keep hurting, personal ones resign without trace (CT1); nobody models how he sees her (CT1).

**New operator questions (round T, recorded, undecided):** mourn.drains (T2: may mourning lower yearning, not only re-time it); what depth measures; may she resign; may his replies to her need-shaped acts become memory; retell.felt (T4); hurt.heals.alone (T3); letgo.by, clock or new life (T4); need-shaped words in stored snippets (T3, T4); hurt.avoid (T1).
