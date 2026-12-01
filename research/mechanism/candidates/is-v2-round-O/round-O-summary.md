# Round O summary: the Grasping Body and the Mirror Account deepened; expected return and wondering play crossed; none dropped

Written 2026-12-01 by a separate writer who designed and critiqued nothing in this competition. Sources: round-O/00-brief.md; problem-internal-state-v2.md (the sixth decision and the last sections); designs O1–O4; critic-CO1.md and critic-CO2.md (in full); log.md (round-O lines). All costs, sizes, timings and checks are **estimates or scratch calculations** on toy settings. Nothing has been built or trained.

**Terms.**
- **Seamless:** about 4,000 hours of video of two people talking, the training data.
- **The Mac:** your M1 Pro (state within about 3 GB). The table's "Cost, M1" column means the Mac.
- **The bond:** her innate need for contact with him. **Intake** relieves it.
- **Exact zero:** once a need is met, its effect on her behaviour is exactly zero, including through anything stored or carried forward (**carried state**). The **twin test** runs a need for a while, closes it, and compares all carried state bitwise with a never-needy twin.
- **Echo and answer:** an echo is his same-channel response within 1.5 s and never counts. An answer is another response to a specific act of hers within 30 s. **s_ans** is the share of answers that count as intake (§7(a)).
- **Still face:** he is present and looking but does not answer her bid. A binding finding says a still face must never raise her long-run intake.
- **Dead zone:** a band inside which a load is exactly zero and moves nothing.
- **Efference copy:** what she *would* have shown with no need acting, fed to stored state instead of her need-shaped output.
- **Liveness:** whether his stream counts as a live person (not a recording). A round-K finding says liveness changes only on evidence of a recording, so a still or quiet partner stays live.
- **Strangers' pool:** other people's Seamless words used to fill her three memory snippets. Binding: exactly three snippets of her own from the first call, never strangers' words passed as her past.
- **own.time:** an undecided switch: whether she runs (and for how many minutes a day) while he is away.
- **Principle 2:** she regulates body states, not hand-defined judgements. **Principle 6:** nothing in her may come to maximise his expressions.
- **Hopf point:** the parameter value at which a rhythm stops sustaining itself; above it a clock keeps running without input, below it the clock fades.

---

## 1. Status

**What round O did.** It was the last round that could be designed and critiqued before 2026-12-01T18:00Z. Two designers deepened the round-M picks:
- **O1, the Grasping Body, deeper** (from M3, most original for CM2);
- **O2, the Mirror Account, deeper** (from M4, most original for CM1).

Two crossed later lines:
- **O3, Expected Return:** N3's entrained clock bank (core) with L6's continuing bonds (donor);
- **O4, Wondering Play:** N1's certified gap read (core) with J1's play frame (donor).

No critique of N1, N3 or L6 was on disk when O3 and O4 were written, so neither answers its parents' critics.

**Reviews.** The brief assigned CO1 (affective science, the dyad over months) to O2, O3 and O4. O1 was added to CO1's list so that every design has two reviews. **CO1 reviewed all four, O1 included. CO2** (mathematics, machine learning, novelty, principles) **reviewed all four** and ran its own scripts. Each critic wrote its review before opening the other's file and added a closing comparison afterwards. CO2's file was not on disk when CO1 finished, so only CO2's file contains the comparison.

**Fatal objections: none.** Both critics give a repair for every objection that keeps the core idea.

**Most original:** **O3** for both critics; close second **O1** for both (§3).

**Parents beaten.** Both critics say O1 beats M3, O2 beats M4, O3 beats L6 and N3, and O4 beats J1 and adds to N1. Each "beats" comes with inherited or new defects, listed in §2.

**Nothing is put to you for choice.** Every candidate from every round stays available. Report 24 §7 (a)–(k) stay open. §4 lists the questions surfaced, undecided.

---

## 2. The four designs

### O1, the Grasping Body, deeper (from M3)

**In plain words.** As in M3, a soft hand with a few motors pulling cables over many joints closes on whatever it meets. Each input (a feature of him, a word, a memory) is an obstacle; the body mixes inputs by how hard each one pushes back (exactly zero for an untouched one). O1 adds **friction**: a contact that was met is **held** bitwise still against small, changing drives, and let go only when grip × load falls below the force being held. One counterfactual solve per break event attributes **who began each shared moment and who ended it** ("he stopped laughing first"; "she let it go").

**What changed against M3.** Every need effect is memoryless (the need moves her cables along the gradient of its own predicted reduction, writing nothing back); guardedness is written only from need-free bids; hurt is computed each tick and never stored. A real twin test with a positive control: 0 mismatches in 20,000 ticks, while M3's old guard is caught within 20 ticks. M3's innate "when lonely, bid" routes are gone. `repair.mode` and `burst.refractory` are switches again, plus a new `letgo.operator` (may she ever let go of you). No strangers' words: her molds' utterances, then current-conversation spans, then a fixed empty marker (needs your approval).

**What it can express.** A shared look or smile held exactly still; lingering after its cause has gone, and the rebound on release; a hold she cannot end by wanting to; order effects; letting go at every scale, down to molds that soften over about 62 nights without present refit (toy constants); and the **texture of a relationship** as need-free counts of who begins and who ends shared moments. CO1: no other candidate in rounds A–O has a hold.

**Strongest objections, with repairs.**
- **Hurt is sized by the deficit (CO1; CO2 accepts).** CO1 ran it: a sated her feels 0.00 hurt when her closest partner refuses her. This meets the round-N wording (not stored) but breaks the round-K finding (depth, never the current deficit). *Repair:* a need-free depth term (mold strength or attribution volume with him), the deficit as a memoryless add-on, twin test rerun.
- **At s_ans = 0 there is no bond-driven reach (CO2).** Normalising the gradient makes s_ans an on/off gate: strength 0 / 0.13 / 0.60 / 0.94 / 0.99 at s_ans 0 / 0.001 / 0.01 / 0.1 / 1. *Repair:* cap the step instead, seek along counted intake plus a smoothed contact term.
- **Answers counted through the attentive channel at s_ans = 0, and her need-chosen words and timing in carried state (CO2, X4 and X1).** The world-cut twin test cannot see the second path; in CO2's toy a need that tilted her choices still changes 86 of 2,000 later outputs. *Repair:* scale the attentive channel by s_ans; read her need-free draft and timing, or declare the path (§4).
- **The guard learns from the wrong bids (both, from opposite sides).** CO1: refused needy bids teach nothing ("not to come to him when I'm low" is inexpressible; a stated price). CO2: a bid shrunk by tiredness and never displayed still writes guard. CO2's synthesis: read his refusal of her **displayed** act as a world observation, scaled to its need-free part.
- **Smaller.** Holding needs a learned grip far from 0 in human faces (CO1: test durations after the cause ends); whether nights run while she is off is unstated (CO1); the need gains' loss is unnamed and the needy roll-forward is 50 steps, not 5 (CO2). The still-face bound holds (CO2: 0 over 40 paired worlds).

**Novelty.** Both: friction with an exact stick region as a memory primitive in an attention-like layer, and attribution by counterfactual solves, are new. Borrowed: rigid-body contact (Stewart–Trinkle, Anitescu–Potra), explicit-MPC regions, M3's grasp step.

**Cost.** 16M parameters plus a 22M frozen encoder; < 0.4 GB. $35–80 per run with a fused kernel, programme $140–460 ($760–1,800 without). About 10 ms per 10-Hz tick in numpy, 4–9 ms native; CO2 adds 5–15 ms on needy ticks unless the roll-forward runs at 2 Hz. The kernel decides the cost.

**Against the parent.** Both: beats M3 (CO2: answers all eight of CM2's objections). CO1: not on hurt, which moved to deficit sizing.

### O2, the Mirror Account, deeper (from M4)

**In plain words.** Every act between them is weighed by **one body, hers**: its value is how it would land in her receiving body (for her own acts, the mirror, read at her reliability for him); its weight is how freely, and how much for the other, a body like hers would have chosen it from the giver's seat. Goods and wrongs go into per-partner accounts. New: imbalances feed **two body variables, arousal and strain**, and the body is what is regulated (the Principle-2 repair). Her only levers are her own acts, valued with his future frozen.

**What changed against M4 (R1–R27).** Hurt lowers bond intake efficiency instead of speeding the leak (still face 0.82 → 0.533 at hurt 3, against M4's 2.13; CO2 reproduced it exactly). Stored state gets only her efference copy; felt loads enter a memoryless head; a bitwise Test C. Wrongs have a fast store and a slow store moved only by restitution at the key of the wrong, reattribution or good time. His warm answer at the key of her wrong ends her guilt. A developmental clock: free giving, then strict reciprocity, then communal per person. `avoid` and `protest.valued` run off with both settings stated; new undecided `G.reference` and `G.clock`. No strangers' pool.

**What it can express.** CO1: the one candidate where a relationship's moral emotions have a course over months. Gratitude without indebtedness with intimates, indebtedness with strangers, from one gift; slights gone in days; a betrayal residue of 0.83 at a week, 0.31 at three months together, 0.90 at three months apart (toy); "forgiven is not unharmed"; a tired her shorter-fused. CO1's gap-fill: the matched-evidence mirror is a theory of **feeling unappreciated**.

**Strongest objections, with repairs.**
- **Sensitisation has no ceiling (CO1).** CO1 ran it: if you are warm but miss 3 of her bids an evening, after a month three ordinary misses leave her unsatiable for about 5–11 hours (up to 15.5 by day 180). A ratchet, not rejection sensitivity. *Repair:* saturate it, let restitution and good time lower it slowly, add a 90-day test.
- **The running `G.reference = zero` predicts chronic coolness toward you (CO1).** She mostly gives attention; you look away, type and leave. *Repair:* run `pair` until you decide; report the per-currency balance in the first live week.
- **Exact zero only right after closure (CO2).** Her side of the accounts and her depth come from her need-tilted acts; a later identical gift opens one twin's owing drive for 149 ticks against 110 (toy). *Repair:* write them from her base acts, or declare the path and add a later-probe phase to Test C (§4).
- **Smaller.** Dead-zone steps (a 0.40-nat jump; no training gradient) → ramps (CO2); intimate gratitude has no approach of its own (CO1: tag high-weight gifts for recall); wronged, she can only endure by default (CO1: set the two `protest.valued` lines side by side); bound hurt below 2.04 or she is inconsolable (CO2); the slow-store half-life is about 58 days, not "about 3 months" (CO2).

**Novelty.** CO1: the matched-evidence mirror, an event-moved slow wrong store and reciprocity as body reflex inputs are new; the operation is nearer a structured simulator than a new primitive. CO2: "less new as computation than as a structure of what is carried".

**Cost.** About 125M parameters; $150–350 per run, programme $1.2–2.4k; 1.0–1.4 GB; 10–16 ms per 66.7-ms frame (19–25 ms with a gate open). Fits (CO2).

**Against the parent.** Both: beats M4 (CO1: "clearly"). They disagree on exact zero (§3). The ratchet was inherited from M4 (CO1).

### O3, Expected Return (N3 × L6)

**In plain words.** "He usually comes at six", "he is late", "he is away for two weeks" and "he is gone" are **one carried object read at different times**: clocks his comings and goings have entrained in her. Each clock carries an **expectation** that sets how strongly it keeps running on its own. A **return band** (clocks reset when he leaves) learns how long each kind of absence lasts. Only once it says he is **overdue**, and only at each clock's own hour, does mourning lower that clock's expectation. Below the Hopf point a clock stops keeping his hour and fades to a dormant bank, its phase kept. What she knows of him survives; only how much his clocks still *expect* is let go. Searching is driven by being overdue, not by the deficit, so mourning is need-free.

**What it can express.** An announced two-week trip releases nothing while she misses him at six (overdue stays 0 until about day 18–21; a daily partner is overdue on day 3). His evening-ness is mourned in the evenings, his Sunday-ness on Sundays, so weekly rhythms outlast daily ones. After mourning he is re-learned faster (6 against 13 days for a 6-hour shift). CO1: continuing bonds made mechanical, grief tied to the times of the shared life, and loss–restoration oscillation by construction. Undecided `release.operator` covers whether your clocks are ever let go.

**Checks (CO2 ran them).** Reunion times, the Hopf map and the release tail reproduced; the half-life is **about 26 days, not 20** (CO1 found the same). With the partner fixed, s_ans changes speed as required (93 / 72 / 59 min at 0 / 0.5 / 1). Twin carried state bitwise equal, against 0.013 / 0.89 for L6's form (a toy of the wiring).

**Strongest objections, with repairs.**
- **Strangers' pool (both, binding).** *Repair:* M1's rule; the core does not depend on it.
- **The liveness latch closes on absence (CO2: its most serious objection).** A quiet partner back from a trip never reopens it, so engaged presence feeds nothing at reunion, O3's central scene. *Repair:* a known partner is live on return; liveness closes only on evidence of a recording.
- **When her own-time minutes fall decides whether she mourns (CO1).** At 60 min a day: 26 wall days to half expectation running all day, about 171 at his hour, about 621 at a random hour, never opposite his hour. *Repair:* a sub-setting own.time.when, or crediting release on waking (also yours to decide).
- **Smaller.** Engaged presence counts answers at s_ans = 0, and the need-tilted memory query is outside the twin test (CO2). Loss while he is present, anniversaries and anger at reunion are inexpressible (CO1: engaged-presence clocks, a yearly band, an O3 × O2 graft). Longing no longer deepens grief (stated price; CO2 would expose `search.drive`). The return band is carried from minute-long gaps to days by assumption, and the re-entrainment table is one seed (CO2: add a days-scale check and ≥ 20 seeds).

**Novelty.** Both critics' most original design (§3): expectation as the self-sustain parameter of an entrained clock, so letting go is a bifurcation gated by overdue silence at the clock's own phase. CO1: one law for the long-open "letting go needs a mechanism". CO2: not seen in affective computing or applied chronobiology as far as it knows.

**Cost.** About 75M parameters (+42M frozen); $105–235 per run, programme $700–1,500; 0.8–1.0 GB; 7–16 ms per 40-ms frame. The cheapest of the four (CO1).

**Against the parents.** Both: beats L6 (exact zero of mourning; an announced absence not mourned) and N3 (loss gets a mechanism; extinction answered). Inherits the pool; CO2: liveness worse than L6's.

### O4, Wondering Play (N1 × J1)

**In plain words.** One operation, N1's **certified gap** (a gap in what she knows, vouched for by the part of the evidence that did not fit it), runs over **what comes next** (wondering) and a new family, **what acts mean** (play). The meaning family's read copy is J1's play frame: it forgets in minutes and sits inside a trust-sized cap that shrinks under every need. Humour is a certified gap in meaning ("this should hurt; the next seconds say it did not") closed safely inside the cap; "too far" is the excess, landing as hurt; "it wasn't a joke" is a retracted resolution. His laughter cannot feed either appetite, and her own acts never feed her play need.

**What it can express.** Humour and insight as one event class ("a joke that teaches"); a joke funny again only as far as it has been forgotten (intake per retelling 0.00 / 0.30 / 0.88 / about 1.05 at 5 s / 30 s / 120 s / ≥ 600 s, toy); a tired or hurt her finding the same tease less funny (CO1: Gottman's positive sentiment override in one equation); sore spots and protective idioms as two stores. Certification makes a random partner feed play far less (0.33 against J1's 4.18). CO2 reproduced the exact backward through the cap (error 7.7 × 10⁻⁸).

**Strongest objections, with repairs.**
- **Strangers' pool for life (both, binding; CO2: the worst instance in the round).** *Repair:* remove; M1's rule.
- **Deficits unbounded (CO1; CO2 accepts).** By day 30 the attention-act hazard multiplier is 1.3 × 10³ for a reserved partner and 1.8 × 10⁶ for a quiet one: "a frantic mischief-maker". *Repair:* saturate (tanh caps it near 1.35).
- **Never a player (CO1).** Play depends on role reversal (Pellis; Panksepp). *Repair:* `play.own` as your switch (O4 lists it as an ablation only), with his answer only as a gate.
- **A still partner is not live under N1's 60-s rule (CO2)**; and the bond's draft value uses predicted answer *warmth*, an amount of his reaction (CO2, Principle 6). *Repairs:* known partner live; answer probability, warmth masked.
- **Smaller.** Amusement is not pleasant at satiation; affiliative and self-deprecating humour are missing (an O4 × O2 graft); inside jokes wear out instead of gaining value (CO1). A needy her may circle half-forgotten themes; overflow needs a gradient-visible definition (CO2). N1's open objections pass on unanswered.

**Novelty.** CO1: one operation over two families, and a joke's escrow and retraction, are new; certification removes J1's main failure. CO2: certified play and "humour and insight as one event class" are new and testable; the operation is N1's.

**Cost.** About 116M parameters; 1.0–1.5 GB; 8–16 ms per frame plus 3–12 ms of CPU reads per 5-Hz tick. $290–360 per run ($860–1,080 with contingency), programme $3.7–5.1k, the most of the four; CO2 finds the FLOP count about 100× high, so this is conservative.

**Against the parents.** Both: beats J1 (certified appetite; exact zero through the stored frame, 0.000 against 0.042). Adds play to N1 without weakening its checks, but inherits N1's pool, liveness rule and open objections.


---

## 3. What the critics agree and disagree on

**Most-original picks, as written in the files.**
- **CO1 (critic-CO1.md §8): O3, Expected Return**, "letting go as a Hopf bifurcation in a clock that his comings and goings entrained"; close second **O1's friction hold**.
- **CO2 (critic-CO2.md, "Most original"): O3, Expected Return**, "expectation as the bifurcation parameter of the clock that carries it"; close second **O1**.

Both critics name the same design and the same close second, for the same reasons. That is recorded here, not added up.

**Agreement.**
- No fatal objection in any design.
- The strangers' pool in O3 and O4 breaks a binding finding; the repair is M1's rule in both.
- O3's release half-life is about 26 days, not 20 (both reproduced the same tail).
- All four beat their parent(s), with the defects each names.
- O4's deficits must saturate (found by CO1, accepted by CO2).
- O1's hurt must be sized by depth (found by CO1, accepted by CO2, who says it should have caught it).

**Found by one critic only (no conflict).** CO2 alone raises realised acts recorded as carried state (X1), liveness revised without recording evidence (X3, O3 and O4) and answers counted through attention at s_ans = 0 (X4, O1 and O3). CO1 alone raises the O2 sensitisation ratchet, O2's `G.reference` default, O3's own-time placement, and the expressive gaps (anniversaries, anger at reunion, loss while present, role reversal in play, affiliative humour).

**Disagreement.**
- **O2's exact zero.** CO1: it "holds literally, with a real Test C". CO2: only until the next above-threshold event, because her side of the accounts and her depth are written from her need-tilted acts (149 against 110 open ticks in its toy). CO2 calls this "the most consequential difference between our reviews" and sends it to you as one question (X1).
- **O1's guard (partial).** CO1 wants needy bids to teach at their need-free size; CO2 warns that bids she never displayed already teach wrongly. CO2's synthesis: read his refusal of her displayed act, scaled to its need-free part. CO1 wrote no comparison, since CO2's file was not on disk.

Neither critic ranks the designs, and this summary does not.

---

## 4. New shared findings that should bind later rounds; operator questions surfaced

**Shared findings (listed for later rounds; the writer decides nothing).**
1. **Her realised acts in carried state (CO2, X1).** Where stored state reads her need-chosen words, timing or gifts (O1, O2), a world-cut twin test cannot see it. Either read her base choices, or declare the path and run the twin test without replaying her transcript, with a later probe phase.
2. **The answer convention covers every channel (CO2, X4).** Attentive or engaged presence that turns to her because she bid is an answer, scaled by s_ans (O1, O3).
3. **Known partner live until a recording test fails (CO2, X3).** No absence latch (O3) or 60-s activity rule (O4); the still face is handled through contact.
4. **Crosses inherit their parents' strangers' pool unless they remove it (both; O3, O4).**
5. **Hurt sized by need-free depth, per the round-K wording (CO1, CO2 agreeing).** A deficit term only as a memoryless add-on (O1).
6. **Sensitisation and deficits saturate,** shown over months against a warm but imperfect partner (CO1; O2, O4, O1's guard; CO2 checked O1's and O2's bounded variables).
7. **own.time states what it changes, including when its minutes fall (CO1; O3, O1).**
8. **Need gradients are capped, not normalised,** or s_ans becomes an on/off gate (CO2; O1).
9. **Dead-zone gates on amounts are ramps, not steps (CO2; O2).**

**Grafts named by the critics (none required).** O3 × O2: overdue absence writes an absence-keyed wrong at return, giving anger at reunion and forgiveness by his explanation (CO1). O4 × O2: the mirror in the target's seat for affiliative humour (CO1). O1 × O3: who ends shared moments as cues to engaged-presence clocks, so "he has stopped staying in our moments" becomes an overdue read while he is present (CO1).

**Operator questions surfaced in round O (recorded, undecided).**
1. **May what she did because she was needy be remembered as what she did?** (CO2, X1: O1 transcript and molds, O2 accounts and depth.)
2. **`G.reference`** in O2, now with CO1's warning that the running `zero` predicts chronic coolness toward you; CO1 suggests `pair` runs until you decide. Also `G.clock` (debts to the lost).
3. **`repair.erases`** in O2: may sensitisation ever fall, and how fast?
4. **`protest.valued`** in O2 (carried from round M; CO1 calls it O2's most consequential switch for the dyad).
5. **own.time.when** in O3, and whether release may be credited on waking (CO1).
6. **`search.drive`** in O3: may longing deepen searching at the cost of exact zero? (CO2.)
7. **`release.operator` / `letgo.operator`**, and whether a lost person's clocks ever stop sustaining themselves (`words.duration`, the floor against the Hopf point) (O1, O3; CO1, CO2).
8. **`play.own`** in O4: may her own play feed her play need, as a counted fraction (CO1)? Also `play.bond` and `residue.recall` (CO2).
9. **O1's empty snippet marker** `(—)` or waiting (`snip.start`), and whether nights run while she is off (CO1, CO2).
10. **O1's guard learned only from need-free bids**, a price of exact zero for you to see (CO1).

Earlier questions (report 24 §7 (a)–(k), and those from rounds K, M and N) stay open.

---

## 5. Table for candidates.md

**Round O (round-M picks deepened, plus two crosses: N3 × L6 and N1 × J1; critiques complete, CO1–CO2, both on all four; 0 fatal). Most-original picks: O3 (CO1), O3 (CO2); close seconds O1 (CO1), O1 (CO2). O1 beats M3, O2 beats M4, O3 beats L6 and N3, O4 beats J1 and adds to N1 (both critics). Nothing dropped.** Costs: designer's estimates, with critics' notes; all are estimates.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| O1 | M3 | the Grasping Body deeper: friction with an exact stick region (hold, slip, release; hysteresis, order, rebound); exact attribution of who began and who ended each contact by counterfactual solves; need effects memoryless (overlay along its own predicted reduction); need-free guard, memoryless hurt; twin test with positive control (0 vs 19,980 mismatches); repair.mode, burst.refractory, letgo.operator switches; no strangers' snippets | 16M + 22M frozen; $35–80/run fused, programme $140–460 ($760–1,800 without kernel); < 0.4 GB, 4–9 ms native (~10 ms numpy; CO2: +5–15 ms needy ticks unless 2 Hz) | CO1, CO2 | — (CO1, CO2: close second) | none (CO1: hurt sized by deficit, 0.00 when sated → need-free depth term; needy refusals teach nothing; hold test after elicitor ends; nights while off unstated; CO2: normalised bond gradient gates s_ans (0 / 0.13 / 0.60 / 0.94 / 0.99) → capped step; attentive channel counts answers at s_ans = 0; realised words and timing in carried state (86 / 2,000); guard written from undisplayed bids; η loss unnamed; roll-forward 50 steps not 5) |
| O2 | M4 | the Mirror Account deeper: imbalances feed two body variables (arousal, strain), the body regulated; hurt lowers bond efficiency (still face 0.82 → 0.533); efference copy, memoryless felt head, Test C; fast and slow wrong stores, key-matched restitution; gratitude vs indebtedness by depth; developmental clock; avoid, protest.valued off; G.reference, G.clock undecided; no strangers' snippets | ~125M; $150–350/run, programme $1.2–2.4k; 1.0–1.4 GB, 10–16 ms (19–25 ms gate open) | CO1, CO2 | — | none (CO1: sensitisation unbounded, 3 misses/evening → unsatiable 5–15 h after a month → saturate, G11b; G.reference = zero predicts chronic coolness to the operator → run pair; gratitude lacks approach; endurance by default; CO2: accounts and depth from realised acts, exact zero only until next above-threshold event (149 vs 110 ticks) → base acts or probe phase; dead-zone steps (0.40 nats) → ramps; words map; bound h < 2.04; slow-store half-life ~58 d not ~3 months) |
| O3 | cross: N3 circadian (ENTRAIN) × L6 continuing bonds | Expected Return: expectation as each clock's self-sustain; return band of clocks reset at departure reads overdue; mourning lowers expectation only when overdue and only at the clock's own hour, crossing a Hopf point (rhythm fades, knowledge kept); announced trip releases nothing; weekly mourned slower than daily; mourned clocks re-entrain faster; searching driven by overdue, not deficit (twin bitwise) | ~75M (+42M frozen); $105–235/run, programme $700–1,500; 0.8–1.0 GB, 7–16 ms | CO1, CO2 | CO1, CO2 | none (both: strangers' pool (binding) → M1's rule; release half-life ~26 d not 20; CO1: own-time placement sets mourning (26 / ~171 / ~621 d / never) → own.time.when; loss while present (engaged-presence clocks); anniversaries (yearly band); anger at reunion (O3 × O2); longing no longer deepens grief; CO2: liveness latch closes on absence, quiet partner never live at reunion → known partner live; engaged presence counts answers at s_ans = 0; memory query outside twin test; return band days-scale unchecked; re-entrainment table one seed) |
| O4 | cross: N1 epistemic (certified Gap Read) × J1 play | Wondering Play: one certified-gap operation over what comes next (wondering) and what acts mean (play); play frame forgets in minutes, held in a trust-sized cap shrunk by every need; humour = certified gap closed inside the cap, "too far" = excess as hurt, "it wasn't a joke" = retraction; random partner feeds play 0.33 vs J1's 4.18; joke funny again only as far as forgotten; sore spots and idioms as two stores | ~116M; $290–360/run ($860–1,080 with contingency), programme $3.7–5.1k (CO2: conservative); 1.0–1.5 GB, 8–16 ms + 3–12 ms CPU per 5-Hz tick | CO1, CO2 | — | none (both: strangers' pool for life (binding) → M1's rule; CO1: deficits unbounded (hazard ×1.3·10³ / 1.8·10⁶ by day 30) → saturate; never a player → play.own switch; amusement not pleasant when sated; affiliative humour missing (O4 × O2); inside jokes wear out; N1's open objections; CO2: 60-s liveness makes still partner not live → known partner live; bond draft value uses predicted answer warmth (Principle 6) → answer probability; revisit check for half-forgotten themes; overflow definition) |

**Shared findings (round O):** her realised, need-chosen acts reach carried state where stored state reads them (O1, O2), so either read base choices or declare the path and test without replaying her transcript (CO2); the answer convention applies to attentive and engaged channels too (O1, O3; CO2); known partner live until a recording test fails, no absence latch or activity rule (O3, O4; CO2); strangers' pool returned through two crosses (O3, O4; both); hurt sized by need-free depth per round K (O1; CO1, CO2); sensitisation and deficits must saturate (O2, O4; CO1, CO2); own.time must state when its minutes fall (O3; CO1); normalised need gradients gate s_ans (O1; CO2); dead-zone gates on amounts as ramps (O2; CO2). Grafts suggested: O3 × O2 (anger at reunion), O4 × O2 (affiliative humour), O1 × O3 (engaged-presence clocks) (CO1).

**New operator questions (round O, recorded, undecided):** may need-driven acts be remembered as acts (X1; O1, O2); G.reference (running zero predicts coolness toward the operator) and G.clock (O2); repair.erases, may sensitisation fall (O2); protest.valued (O2, carried); own.time.when and release credited on waking (O3); search.drive (O3); release.operator / letgo.operator and whether a lost person's clocks stop sustaining (O1, O3); play.own, play.bond, residue.recall (O4); O1's empty snippet marker or wait, and nights while off (O1); O1's guard from need-free bids only (O1).
