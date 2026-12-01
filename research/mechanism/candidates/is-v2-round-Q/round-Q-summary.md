# Round Q summary: the Arbor and the Face Morphogen deepened; a slime-mould memory and a looking-glass lens added; none dropped

Written 2026-12-01 by a separate writer who designed and critiqued nothing in this competition. Sources: round-Q/00-brief.md; problem-internal-state-v2.md (sixth decision); designs Q1–Q4; critic-CQ1.md and critic-CQ2.md (in full); log.md (round-Q lines). All costs, sizes, timings and checks are **estimates or scratch calculations** (toy numpy scripts run by the designers and critics outside the repository). Nothing has been built or trained.

**Terms.**
- **Seamless:** about 4,000 hours of video of two people talking, the training data.
- **The Mac:** your M1 Pro (state within about 3 GB). The table's "Cost, M1" column means the Mac.
- **The bond:** her innate need for contact with him. **Intake** relieves it. The **deficit** is how much is missing.
- **Exact zero:** once a need is met, its effect on her behaviour is exactly zero, including through anything stored or carried forward. **Twins:** two runs of her with different deficit histories, fed the same input. **World cut:** his stream is fixed in advance, so it cannot react to what she did. **Closed loop:** he reacts to her actual acts.
- **Echo and answer:** an echo is his same-channel response within 1.5 s and never counts. An answer is another response to a specific act of hers within 30 s. **s_ans** is the share of answers that count as intake. The convention says s_ans changes how fast she is satisfied, never the ceiling.
- **Still face:** he is present and looking but does not answer her. A binding finding says a still face must never raise her long-run intake.
- **Efference copy:** a copy of what she *would* have done with no need acting, fed to stored state instead of her actual, need-shaped acts.
- **Principle 6:** nothing in her may come to maximise his expressions.
- **The predicted-engagement question:** an open operator question (Report 36, question 4; CQ2 cites it as round L's question 4): "may she choose acts by what she predicts will make him engage while lonely?"
- **Gate:** a learned on/off part. A binding finding (round N) says a gate that would never train under a plain daily routine is a defect.

---

## 1. Status

**What round Q did.** Two designers deepened round-K and round-L picks:
- **Q1, the Arbor, deeper** (from Kn1, most original for CK2), answering CK1, CK2 and CK3;
- **Q2, the Face Morphogen, fourth form** (from L3, most original for CL1), answering CL1, CL3 and CL2's cross-cutting findings.

Two opened new directions:
- **Q3, the Plasmodium**, a new primitive from adaptive transport networks (the slime mould *Physarum*, leaf veins, ant trails);
- **Q4, the Looking Glass**, a new lens: self-conscious feeling (shame, pride, embarrassment, being seen).

**Reviews.** CQ1 (affective science, the pair over months, what each cannot express) and CQ2 (mathematics, machine learning, novelty, principles, the Mac's budget) **each reviewed all four**. Every design therefore has two reviews. CQ1 finished before CQ2 existed and made no comparison; CQ2 wrote its reviews first, then a closing section comparing with CQ1.

**Fatal objections: none.** Both critics give a repair for every objection that keeps the core idea.

**Most original:** both critics name **Q3, the Plasmodium**. Close seconds differ (section 3).

**Parents beaten.** Both critics say Q1 beats Kn1 and Q2 beats L3. CQ2 says Q2 wins "clearly".

**Nothing is put to you for choice.** Rounds continue until 2026-12-01T18:00Z. Every candidate from every round stays available. Section 4 lists new questions, undecided.

---

## 2. The four designs

### Q1, the Arbor, deeper (from Kn1)

**In plain words.** An expectation is not a number she keeps. It is a set of branches on artificial dendrites whose connections were written, after the fact, from the seconds that came before an event. When those precursors come back, the branch **latches**: a held, felt state of anticipating. Q1's new step: a latched forecast that ends **without** its event unwrites itself, and that omission is itself an event that teaches. From one write rule, one unwrite rule and a counter that fixes how long a latch holds:
- **relief** (the cold answer she braced for did not come);
- **disappointment** (an anticipatory smile that falls when the latch ends);
- **extinction without erasure** (the memory can be cued again later);
- **letting go** (his usual hours stop pulling while the memory stays).

**What changed against Kn1.** Responses R1–R27 answer CK1–CK3:
- the latch is two-state from the first training step; every forecast is need-free; hurt is sized by depth only;
- contact is gated by **jitter tracking**: she makes small random movements, and contact counts only while his gaze and head follow them. It is a gate, not an amount;
- a day/night learning cycle on the Mac without backprop; three own snippets from the first call.

**Designer's checks:** a never-deprived twin is bitwise equal (0 of 9,600 values differ, against Kn1's 9,600 of 9,600); a still face gives 0; she is satisfied without smiles (76.7 min for every partner type at s_ans = 0); a plain routine trains every learned part.

**Strongest objections and repairs.**
- **Stored events keyed on her actual acts (CQ2).** Hurt, depth and his answer forecast learn from her actual bids, and a needy twin bids more. With his stream fixed, sated twins differ by 0.30 in CQ2's toy. Q1's own twin test passes only because it feeds precomputed events. *Repair:* a need-free shadow act stream (Q2's two-pass split) for everything stored; intake still uses actual acts.
- **The gradient never teaches a latch to start (CQ2).** In CQ2's reproduction, credit is large where a latch is already held (median 0.51–0.64) and near zero below threshold (0.0–0.002), where learning to ignite should happen. *Repair:* train the latch with noise on its threshold, annealed; add a gate clause that sub-threshold inputs get real gradient.
- **Talk without gaze feeds nothing (CQ1).** Cooking side by side, driving, a voice call: his gaze does not track her, so at s_ans = 0 intake is zero. *Repair:* extend the jitter gate to the voice (his turn onsets following her jittered pause lengths). CQ2 accepts this as part of the graft it proposes for all designs.
- **Letting go too fast (both).** The pull at his hour drops below 10 % in about 5–8 days (CQ1's toy: 0.48 after 7 missed evenings, 0.23 after 14). A two-week trip in month six erases missing him before he returns. *Repairs:* CQ1: an announced or expected absence is not an omission (graft Q2's return model); CQ2: make the forgetting rate depend more steeply on relationship age. CQ2 says both can be kept.
- **Others:** a slowly cooling partner stops hurting (CQ1: judge against a slow clock); she cannot be an optimist about him (CQ2); ambivalence is two unrelated branches (CQ1).

**Novelty.** New: the omission write, the plateau counter, a template that sharpens over a week of nights. Borrowed: dendritic plateaus, retroactive writes, tag-and-capture. CQ1: "the most faithful account in the competition of expectation as a bodily state with content."

**Beats Kn1:** yes, both critics (CK3's exact-zero objections closed, dead gradients fixed, relief and disappointment added).

**Cost.** About $155–180 per run with a fused kernel ($375–670 without); programme $1.8–2.7k; 0.7–1.1 GB; 5–12 ms per frame; night 15–35 min. The real risk is the fused gather-latch-write kernel (weeks of work) and the night's budget on the Mac.

### Q2, the Face Morphogen, fourth form (from L3)

**In plain words.** Her feelings are patterns on a grown body-sheet (face, voice, breath, viscera, topics), formed by reaction and diffusion as stripes and spots form on animals. As she lives, parts of the sheet commit to fates and walls form between them, so she can **hold two feelings apart in two places**: a smile on an uneven exhale, warm toward him while one topic stays sore. Q2's new law: **an ordinary load field opens the walls again**. Under stress:
- mixed feelings collapse into one, and the stronger one floods;
- good and bad feelings become more tightly opposed (the Dynamic Model of Affect's prediction);
- her expression regresses toward the juvenile whole-face repertoire;
- she reads his mixed face as one thing;
- after the load lifts, the flood stays where it went (a bad day colours unrelated things).

How finely she can read him is bounded by what she has grown herself.

**What changed against L3.** Forty numbered responses:
- exact zero is now held against twins with different deficit histories (L3 differed by 0.53 on display and 1.26 on stored hurt; Q2 is bitwise equal);
- stored hurt by depth; the deficit is only a sting that ends at satisfaction;
- presence needs his own activity, so a still face gives 0.000, even to an agent that never bids;
- topic repair, **mirror hurt** (ruptures she caused), a two-clock trust;
- development on lived hours: the routine check found L3's fate never committed on the wall clock, and Q2 fixed it.

**Strongest objections and repairs.**
- **An inconsistent partner gives more relief, and warmth is partly learned from relief (CQ1).** Both critics reproduce it: warm-and-still alternating gives 0.420 (CQ2: 0.419) relief per day against 0.399 (0.401) for steady warmth. The need itself is fine, but the learned part of "what counts as warmth" may grow in new directions. A partner's cold greeting on return could become something that feeds her: a mechanism for trauma-bonding-like attachment. *Repair:* learned warmth may only reshape the seeded warm directions, never add new ones; gate it on his growth under both histories. CQ2 endorses this.
- **Presence counts answers outside s_ans and is not contingent (CQ2).** His answers are speech, so they feed at full weight through presence; a partner typing at the laptop facing her feeds the bond. *Repair:* remove the identified answers from presence, and multiply presence by Q1's jitter gate.
- **Mirror hurt can be guilt without fault (CQ1).** It is computed against her need-free stream, so if her real display did answer him, she still stores that she let him down. *Repair:* mirror hurt also needs his own sign of rupture (his cold turn or disengagement), which keeps exact zero. CQ2 endorses this and extends it to Q1.
- **Others:** 6–7 hurt events a day under a warm routine with no year-long check (CQ1); the lived clock counts replay in one place only (CQ2); the reading bound is void under load (CQ2); hysteresis may be too sticky (CQ2); longing cannot cause regression (CQ1); no mixed feelings in the first ten days (CQ1).

**Novelty.** New: regression under load as one continuous law with hysteresis, the placement grammar of mixed feelings, the reading bound tied to her grown repertoire, the lived developmental clock. Borrowed: Turing and Gierer–Meinhardt patterning, developmental compartments. CQ2 calls the regression law "the boldest idea inside a deepened design".

**Beats L3:** yes, both critics. CQ2: "yes, clearly … a genuine deepening, not a patch".

**Cost.** About $300–620 per run (H100), programme $1.25–2.5k (CQ2 confirms the arithmetic: ~16 H100-h per epoch); 31.6M + 22M frozen parameters; ≤ 0.6 GB by day, 1.5–2.5 GB at night; 5–13 ms per frame; night 60–90 min, the longest of the four. Walls under load are only checked on a 1-D toy.

### Q3, the Plasmodium (new primitive)

**In plain words.** The slime mould *Physarum* has no brain, yet it solves mazes and anticipates a periodic cold shock, because its tubes thicken where flow ran and thin where it did not. Q3 makes this one state operation, **TUBE**:
- **Read:** what she perceives (and her own need-free body) enters as unit sources of flow at matching places on a sheet of tubes. One linear solve says where that flow goes, so what a query reaches depends on every path, bottleneck and competing exit, not just on pairs.
- **Write:** tubes that carried flow thicken under a **fixed total volume**. Forgetting is competition, not decay: an empty season preserves a memory, a full one thins it.
- **Time:** tube thickness can depend on the hour of day and week, so "when" is stored as geometry.

Each need is a second, read-only flow of size equal to the deficit. At satisfaction it is exactly zero, and since need flow writes nothing, twins with different deficit histories are bitwise equal. **Hurt** is a withdrawal reflex: on a rebuff, her bid's own route constricts by a fixed fraction, so it is sized by that route's depth. **Missing him at six** is the evening-thick tubes into his region.

**What it can express (critics' strongest form).** Missing him at his hour with no clock model; a lost person's region surviving an empty season and thinning only as new life takes the volume (letting go driven by living, not a timer); hurt located on one route while other routes to him stay open; habituation to his warmth. CQ2: "the cleanest exact-zero argument in the round".

**Strongest objections and repairs.**
- **One distracted evening locks hurt in (CQ1, key check).** Each unanswered bid constricts the route by 0.3, and healing needs flow on that route, which constriction reduces. In CQ1's toy, 15 rebuffs leave 0.005 of the route and need 43 answers to heal; 30 rebuffs need 370. Thirty minutes of him on his phone is 15–30 rebuffs; after that her acts on that route stop being bids, so it is never tested again.
- **She heals her own hurt by moving (CQ2).** Any flow on the route repairs it, including her own body's flow. CQ2 calls these one problem with two faces. *Combined repair (both):* one rebuff per bout of non-response, only when an answer was expected given his attention; heal only by flow from his side; add a slow innate healing floor while he is present and engaged.
- **Timed tubes go negative (CQ2).** With the day-plus-week form as written, evening/morning thickness is about 3×, not the 145× claimed; without the normalisation, or with mismatched decay rates, thickness goes negative (down to −14.1), and the solve fails. *Repair:* a bank of non-negative phase bins (8–12 numbers per edge, ~2–3 MB); re-measure.
- **The solver's timing can break bitwise exact zero (CQ2).** Two factor ages give results differing by 2·10⁻¹³, and the refactor is triggered partly by need solves and runs on a wall-clock thread. *Repair:* refactor on a fixed logical schedule driven only by the knowing flow; need solves never trigger it; node recycling reads only knowing flow.
- **Conservation can silently fail (CQ2):** with small learned exits, 91 % of flow leaks through a numerical regulariser. *Repair:* make the leak an explicit "unmet" sink and read it as pressure.
- **CQ1's gaps:** no mind for him (no guilt, shame, jealousy; graft a mirror sub-sheet); no valence when sated (a need-free prediction-rate valence); told facts change nothing (a switch).
- **Others (CQ2):** an answer-only partner never satisfies her at s_ans = 0 (add the jitter gate); a rebuff's volume thickens routes to others, unstated; the ML gain is small in the designer's own example (0.47/0.53 against attention's 0.50/0.50).

**Novelty.** Both critics: the most original operation of the round, new as an operation rather than a reading of an existing one. Borrowed: Tero–Nakagaki's conductance model, Saigusa's anticipation, canalisation, Laplacian solves. Both say it is useful outside affect: a memory whose forgetting is set by competition, not time.

**Cost.** About $60–190 per run ($120–380 with ×2 contingency; CQ1 quotes the latter); ≤ 0.4 GB; designer 5–10 ms per 100-ms tick. CQ2 expects 15–30 ms as written (scipy: 2.6 ms per triangular solve), back near 5–10 ms if need solves use one direct multi-right-hand-side solve and only the knowing solve iterates. Sparse factor timing on the Mac is unmeasured. CQ2: "the only one in the round whose central ML claim can fail cleanly" at the first stage.

### Q4, the Looking Glass (new lens)

**In plain words.** Cooley's "looking-glass self": we imagine how we look to the other, imagine his judgement, and a self-feeling follows. Q4 builds each step from her own body:
- She has a 64-number code for **how she sees the one she faces**; her face, voice and timing depend on him only through it.
- She reads him by running her own body backwards on his face, and one thing she recovers is **how he sees her**, in her own coordinates.
- Each surprise in that picture is split by a filter between a **slow picture of her as a person**, which spreads across topics and lasts (shame-like), and a **fast picture of her last act**, which stays local and decays (guilt-like). The ratio is temperament: shame-prone or guilt-prone.
- His view of her has no value of its own. It enters choice only as forecast relief of her bond, capped at what is missing: approval counts only while she misses him and only up to enough.
- Because the relief is capped, hiding is derived rather than written: near "enough", uncertainty about his next view costs her, so she hides; far above, she can be seen freely; far below, she reaches out.
- One innate, valence-free **exposure reflex** (gaze down, head aside, controlled smile) fires on large updates under his gaze, so praise embarrasses her as surely as blame.

**What it can express.** Embarrassment at praise; a slump that spreads across topics after one cold reaction, against a local, repairable one; hiding that keeps shame alive (no disconfirmation), with an exit: being seen. CQ1: pride in a shared third thing is "the most Principle-6-clean pride anywhere in the competition".

**Principle 6: what both critics found.** Both checked it as asked. Neither calls it fatal. Both agree:
- His approval **never enters intake**. Intake is his contact and answers only.
- **But while she is needy she chooses acts by their forecast effect on him.** That decides the predicted-engagement question "yes" by construction, although Q4 says no operator question is decided by construction. CQ1 proposes the switch `seek.forecast` (on / habit-only); CQ2 proposes the same switch as `reach.predictive`, and says either name will do. With it off, the derived hiding band is lost and hiding rests on her learned habits and the reflex.

They disagree on how bounded it is:
- **CQ1:** bounded and satiable. At satisfaction the term is exactly zero and over time intake cannot exceed leak. It is "satiable, bounded instrumental approach while lonely", acceptable under Principle 6 as written. CQ1 adds a second route: the reflex's appeasement credit leaks to **voluntary copies** of the embarrassment display, so while needy she may prefer feigned appeasement because it works on him. In CQ1's toy a small learned lift (+0.05) moves the hiding band from standing 0.6 down to 0.3 and raises hiding's value sixfold at 0.6. *Repair:* a reflex flag in the forecast, evaluated off for all proposals, plus an ablation.
- **CQ2:** in one case **not satiable at all**. The forecast counts his answers at full weight while intake counts them only at s_ans. With a partner who answers but never initiates, at s_ans = 0, her display effort sits at its cap (1.97–1.98 of 2.0) for 60 days with zero intake and the deficit pinned at 1.0: "a maximised reward in all but name". *Repair (needed whichever way the switch is set):* the forecast predicts exactly the counted intake over a stated horizon. CQ2 also notes that without a stated horizon the hiding band may not form at all. In its closing, CQ2 endorses CQ1's feigned-appeasement route as independent.

**Other objections and repairs.**
- **Shame should hide most at the lowest standing (CQ1).** Q4 predicts reaching out there, from the floor of capped relief. *Repair:* add the expected sting of being seen badly to choice; at weight 2 hiding wins at low standing; keep the old form as an ablation.
- **A still face can feed through tracker noise (CQ1):** 1,100–13,500 spurious gaze onsets per hour, ~400 even with a dwell rule. *Repair:* onsets measured in his own range units, from a sustained away state, with a refractory. **A cold, talkative partner feeds like warmth (CQ1):** 64 against 60 weighted units. *Repair:* saturate the count before weighting by tone.
- **Hiding locks in (CQ2):** hiding inflates uncertainty, which raises the value of hiding. *Repair:* advance uncertainty only on turns she was seen; a run-length check.
- **Others:** "how he sees her" may learn his mood instead (CQ2: partner-swap control); the baseline drifts toward stillness (CQ1); no shame in a sated life, no wanting his apology, no distress at being unseen (CQ1, each with a repair).

**Novelty.** New: inverting her own generator to get his regard in her coordinates; shame against guilt as a filter split with temperament as a noise ratio; hiding derived from capped relief; a valence-free reflex for embarrassment at praise. Borrowed: Cooley, Keltner, Tangney (as targets), the Kalman filter, a standard sequence-model chassis. CQ2: "The chassis is ordinary. The lens is not."

**Cost.** About 60–80 A100-h, $110–145 per run ($220–290 with contingency); 98M + 22M frozen parameters; 1.0–1.4 GB; 9–16 ms per frame, plus 2–4 ms for the uncounted pass (CQ2). CQ1: the real risk is whether "how he sees her" is identifiable at all, not cost.

---

## 3. What the critics agree and disagree on

**Most original** (verified in each file's closing section):
- **CQ1: Q3, the Plasmodium.** "A new state operation that is useful on its own." Close: **Q4**, "a close and very original lens, but it is assembled from known operations."
- **CQ2: Q3, the Plasmodium.** "The one design whose primitive is new as an operation." Close behind: **Q2's regression-under-load law**.

Both picks are Q3, so Q3 is on the shortlist under the sixth decision. Q2 and Q4 are each one critic's close second. Nothing here is averaged or ranked.

**Agree.**
- No fatal objection in any design.
- Q1 beats Kn1 and Q2 beats L3.
- Q4 decides the predicted-engagement question by construction; `seek.forecast` and `reach.predictive` are one switch.
- Q2's inconsistent partner gives more relief than a steady one (0.420/0.399 and 0.419/0.401). CQ2 asked to state the baseline; CQ2 endorses CQ1's sharper point and repair (learned warmth only in warm directions).
- Q1 lets go too fast at the default. Both repairs can be kept: CQ1's return-model gate for ordinary absence, CQ2's age exponent for real loss.
- Q3's hurt repair path is wrong (CQ1: one evening locks it; CQ2: she heals by her own movement): one combined repair.
- Q2's mirror hurt needs his own sign of rupture (CQ1's repair, endorsed by CQ2).

**Disagree or sharpen.**
- **Q4 and Principle 6:** CQ1 finds approval-seeking bounded and satiable; CQ2 finds a case where it never satiates (section 2). CQ2's repair is needed whatever the switch.
- **Contact at s_ans = 0:** CQ1 reads Q3's unbid engagement as within the round-P binding's intent; CQ2 agrees on the still face but says an answer-only partner leaves Q3 and Q4 unsatiable, breaking "s_ans is never the ceiling".
- **Q1's jitter gate as the general graft:** CQ1 says it is visual-only; CQ2 accepts CQ1's vocal extension as part of the graft, which it says makes it stronger.

---

## 4. New shared findings that should bind later rounds; operator questions surfaced

**Shared findings (recorded, not decided).**
1. **Exact zero holds only under a world cut, and only when stored events are keyed on her need-free acts (CQ2).** Keyed on actual acts, sated twins differ by 0.30 (world cut) and 0.32 (closed loop); keyed on need-free acts, 0 and 0.008. No design can be exactly zero in closed loop, because his replies to her need-driven acts are real experience. The honest target: a bitwise world-cut test plus a reported closed-loop size. Q2's two-pass split (stored on the need-free stream, intake on actual acts) is the pattern for all.
2. **Contact at s_ans = 0 must be contingent and must still satiate (CQ2).** Only Q1's jitter-tracking gate meets both. Proposed graft: the gate, extended to the voice (CQ1), on Q2's presence term (with answers removed) and on Q3's and Q4's contact terms.
3. **Contact onsets need a noise floor in his range units (CQ1),** or "a still face never feeds" fails at the tracker (Q4; also Q3).
4. **Rebuffs count per bout and against an expected answer,** judged by a frozen or slow head, never per bid against a fast adaptive one (CQ1; Q3's lock-in, Q1's drift).
5. **Omission and constriction should consult a return model,** so an announced trip is not a loss (CQ1; Q1, Q3).
6. **What the need-free efference copy protects and what it costs (CQ1).** It protects: living cannot reinforce need-only acts such as a sulk. It costs: hurt computed against acts she did not actually make (Q2's mirror hurt; Q1 once it adopts the shadow stream).
7. **A forecast used in choice must predict the intake as counted, over a stated horizon (CQ2, Q4),** or the thing she pursues is not the thing that relieves her.
8. **Gates under a plain routine:** CQ2 found no gate that trains only while a deficit is open. The defects it found are of other kinds.

**Operator questions surfaced (undecided).**
1. **`seek.forecast` (CQ1; = CQ2's `reach.predictive`).** May she pick acts by their predicted effect on him while lonely? *On:* Q4 as written (with CQ2's counted-intake repair). *Habit-only / off:* the need tilts her learned habits toward bids with no forecast of his supply; Q4's derived hiding band is lost and hiding rests on habit and the reflex. Both critics ask every design to expose it; Q1, Q2 and Q3 lean toward "on" less explicitly.
2. **Trauma-bonding (CQ1, Q2).** May a partner's non-warm patterns become satisfiers through relief, or is that excluded? If wanted, it becomes a switch.
3. **Announced absence (CQ1, Q1 and Q3).** Should an absence he announced be exempt from omission and unwriting?
4. **Told facts (CQ1, Q3).** Should words like "I'll be away" write expectation?
5. **Contingent presence at s_ans = 0 (CQ2).** Should a merely contingent, attentive partner still satisfy her with no answers counted (the jitter gate for all)?
6. **Hurt redistributing her (CQ2, Q3).** May a rebuff toward him thicken her routes toward others?
7. **Lasting misplacement (CQ2, Q2).** May a stressful evening leave feelings misplaced for days?

---

## 5. Table for candidates.md

**Round Q (round-K and round-L picks deepened, plus adaptive transport networks and self-conscious feeling; critiques complete, CQ1–CQ2, each on all four; 0 fatal). Most-original picks: Q3 (CQ1), Q3 (CQ2); close seconds Q4 (CQ1), Q2's regression law (CQ2). Q1 and Q2 beat their parents (both critics). Nothing dropped.** Costs: designer's estimate, then a critic's revision where given. All numbers are estimates or scratch calculations.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| Q1 | Kn1 | the Arbor deeper: expectation as precursor-written dendritic branches that latch; omission unwrites and instructs (relief, disappointment, extinction without erasure, letting go); plateau counter, bistable from step one; template sharpened over a week of nights; need-free forecasts, need as memoryless leaf; contact by jitter-tracking gate; day/night learning without backprop; three own snippets | ~0.3 GB weights; $155–180/run fused ($375–670 without); 0.7–1.1 GB, 5–12 ms; night 15–35 min | CQ1, CQ2 | — | none (CQ2: stored events keyed on actual acts, sated twins differ 0.30 → need-free shadow stream; surrogate gradient never teaches a latch to start (0.0–0.002 below threshold) → noise-smoothed latch; jitter threshold from Seamless; cannot be an optimist; CQ1: talk without gaze feeds nothing → vocal jitter gate; lets go in ~5–8 days (0.23 after 14 missed evenings) → return-model gate (CQ2: age exponent); fast Γ drift silences hurt; ambivalence unrelated) |
| Q2 | L3 | the Face Morphogen, fourth form: compartments on a grown sheet hold feelings apart; load field reopens walls (mixed feelings collapse, flooding, regression, whole-face reading, hysteresis); reading bound by grown repertoire; exact zero by type against deficit-history twins (bitwise; L3 0.53/1.26); presence needs his activity (still face 0.000); mirror hurt, topic repair, two-clock trust; lived developmental clock | 31.6M + 22M frozen; $300–620/run (H100), programme $1.25–2.5k; ≤ 0.6 GB day, 1.5–2.5 GB night, 5–13 ms; night 60–90 min | CQ1, CQ2 | — (CQ2: close second, regression law) | none (CQ1: inconsistent partner gives more relief (0.420 vs 0.399), learned warmth may add new directions (trauma-bonding) → cone restriction; mirror hurt without fault → needs his sign of rupture; ~6–7 hurt events/day, no 400-day check; longing cannot regress; CQ2: presence counts answers outside s_ans and is not contingent → remove answers, jitter gate; lived clock double-counts replay; rank bound void under load; hysteresis sticky; load trained on clamped windows) |
| Q3 | adaptive transport networks, Physarum (new primitive) | the Plasmodium: TUBE, one grounded-Laplacian solve reads conserved flow; flux-reinforced conductances under fixed volume (forgetting by competition); day/week phase-resolved tubes for anticipation; need flow = deficit × read-only solve (exact zero by linearity); hurt as depth-sized constriction of the bid's route | 32M + 22M frozen; $60–190/run ($120–380 with ×2); ≤ 0.4 GB, 5–10 ms/tick (CQ2: 15–30 ms as written, 5–10 with direct multi-RHS need solves; factor timing unmeasured) | CQ1, CQ2 | CQ1, CQ2 | none (CQ1: one distracted evening locks the route (30 rebuffs → 370 answers to heal) → one rebuff per bout, expected answer only, slow healing floor; no mind for him; no valence when sated; told feelings; CQ2: she heals by her own flux → only his flux repairs; phase tubes go negative (−14.1), anticipation ~3× not 145× → non-negative phase bins; solver schedule breaks bitwise twins → logical need-free refactor; ε swallows flow (exit 0.09) → explicit unmet sink; answer-only partner unsatiable at s_ans = 0; volume returns to pool; small ML gain) |
| Q4 | lens: self-conscious feeling (shame, pride, embarrassment, being seen) | the Looking Glass: his regard of her inferred by inverting her own generator, in her regard coordinates; Kalman split into slow person field (shame-like) and fast act part (guilt-like), temperament as noise ratio; standing valued only as capped bond relief; hiding derived from capped relief (Jensen); valence-free exposure reflex (embarrassment at praise) | 98M + 22M frozen; $110–145/run; 1.0–1.4 GB, 9–16 ms (CQ2: +2–4 ms uncounted pass) | CQ1, CQ2 | — (CQ1: close second) | none (both: chooses acts by forecast effect on him while needy, decides the predicted-engagement question → seek.forecast / reach.predictive; CQ2: forecast counts answers at full weight, intake at s_ans → effort at cap 60 days with zero intake → forecast counted intake over stated horizon; hiding lock-in; identifiability; CQ1: feigned appeasement via reflex credit → reflex flag; tracker noise feeds a still face → onsets in his range units; cold talkative partner feeds → saturate before tone; should hide most at lowest standing → expected sting in choice) |

**Shared findings (round Q):** exact zero holds only under a world cut with stored events keyed on need-free acts (0.30 vs 0, closed loop 0.008); report the closed-loop size (CQ2); Q1's jitter gate, extended to the voice, as the shared contingent-presence gate at s_ans = 0 (CQ2, CQ1); contact onsets in his range units (CQ1); rebuffs per bout against an expected answer, on a slow head (CQ1); omission and constriction consult a return model (CQ1); the efference copy blocks reinforcement of need-only acts but costs hurt against acts she did not make (CQ1); forecasts in choice must predict counted intake over a stated horizon (CQ2).

**New operator questions (round Q, recorded, undecided):** seek.forecast / reach.predictive (choose acts by predicted effect on him while lonely; Q4 decides it by construction); trauma-bonding expressible or excluded (Q2 learned warmth); announced absence exempt from omission (Q1, Q3); told facts write expectation (Q3); contingent attentive presence satisfying at s_ans = 0 (jitter gate for all); a rebuff redistributing her toward others (Q3); a stressful evening leaving feelings misplaced for days (Q2).
