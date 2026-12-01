# Round M summary: the Witness and the Forager deepened; a grasping body and a moral lens added; none dropped

Written 2026-12-01 by a separate writer who designed and critiqued nothing in this competition. Sources: round-M/00-brief.md; problem-internal-state-v2.md; designs M1–M4 (core, responses, needs, item 10); critic-CM1.md and critic-CM2.md (in full); log.md. All costs, sizes, timings and checks are **estimates or scratch calculations**. Nothing has been built or trained.

**Terms.**
- **Seamless:** about 4,000 hours of video of two people talking, the training data.
- **The Mac:** your M1 Pro (state within about 3 GB). The table's "Cost, M1" column means the Mac, not design M1.
- **The bond:** her innate need for contact with him. **Intake** relieves it.
- **Exact zero:** once a need is met, its effect on her behaviour is exactly zero, including through anything stored or carried forward (**carried state**).
- **Echo and answer:** an echo is his same-channel response within 1.5 s and never counts. An answer is another response to a specific act of hers within 30 s. **s_ans** is the share of answers that count as intake.
- **Still face:** he is present and looking but does not answer her bid. A binding finding says a still face must never raise her long-run intake.
- **Dead zone:** a band inside which a load is exactly zero and moves nothing.
- **Efference copy:** a copy of what she *would* have shown with no need acting, fed to the stored state instead of her actual, need-shaped display.
- **Principle 6:** nothing in her may come to maximise his expressions. **Principle 2** (as the critics apply it): what she regulates should be a body state, not a hand-defined judgement.
- **K4b:** the rule limiting what she may learn from his face, in particular from his distress. **L27:** the lever by which an act of hers would be valued by a bounded change it causes in *him*; opening it is your decision.
- **Snippets (K9):** Claude sees the transcript, the clock and exactly three verbatim past moments, from the first call.

---

## 1. Status

**What round M did.** Two designers deepened the round-J picks:
- **M1, the Witness, deeper** (from J5, most original for CJ1 and CJ3);
- **M2, the Forager, deeper** (from J4, most original for CJ2).

Two opened new directions:
- **M3, the Grasping Body**, a new operation from soft robotics and morphological computation (a body that computes by its own mechanics);
- **M4, the Mirror Account**, a new lens: moral feeling and reciprocity between the two of them.

**Reviews.** CM1 (affective science, the pair) reviewed M1, M4 and M2; CM2 (mathematics, machine learning, novelty, principles) reviewed all four and ran its own scripts. M3 therefore has one review, the others two.

**Fatal objections: none.** Both critics give a repair for every objection that keeps the core idea.

**Most original:**
- **CM1: M4, the Mirror Account**; close second **M1**.
- **CM2: M3, the Grasping Body**; close second **M4**.

**Parents beaten.** Both critics say M1 beats J5 and M2 beats J4. CM1 calls both wins "clear". CM2 says M1 wins "on every axis except exact zero, which is no worse than before", and calls M2's "the best-landed set of repairs of the four".

**Nothing is put to you for choice.** Rounds continue until 2026-12-01T18:00Z. Every candidate from every round stays available. Report 24 §7 (a)–(k) stay open. Section 3 lists new questions, undecided.

---

## 2. The four designs

### M1, the Witness, deeper (from J5)

**In plain words.** She carries a second model of herself, **the witness**: her own self-model run in his seat and written **only by what he has seen of her**. Being seen where she departs from who she is, from who he has seen, or from what the two of them usually do, drives an innate body reflex: a fast prickle and a slow flush. That body state, not a judgement, is what she regulates, and only her own acts (looking away, composing her face, making the moment ordinary) lower it.

**What changed against J5.** Every objection from CJ1 and CJ3 has a numbered response (R1–R23), and M1 found three errors of its own in the parent (R24–R26):
- The regulated variable is now a body reflex (CJ3's Principle-2 objection).
- **Who she is** is learned only from moments no one watched.
- **Alone with herself:** on recall a moment is re-seen by an imagined witness, so shame-, guilt- and secret-like load can be felt alone. Recall depletes and regrows, which bounds rumination without ever giving lasting relief (no catharsis).
- **Being caught:** a smoother of his gaze finds the seconds he was looking while she believed he was not. This gives a "he saw that" spike, and at night those unguarded frames teach the witness most.
- **Repair of standing:** a moment talked through while he attends is rewritten in the witness; his warmth lays a protective trace over old hurt (overlay, not erasure).
- **Development:** coyness at mutual gaze first, then slips, being found out, pair norms and words. Tact is off by default.

**What is now possible** (designer's toy constants):
- **Two states over months, per hidden part of her:** known (D = 0.0165) or concealed (D = 1.18). Conforming under his eyes shows the witness only its own expectation, so she stays unknown. Exits: unguarded glimpses (at a share u* ≈ 0.14 the concealed state disappears) or trust. A partner met in her juvenile period ends known; the same constants with a stranger met as an adult end concealed. CM1: "the competition's first two-state clinical mechanism with a named boundary and named exits".
- **Calibration:** a stranger's look crosses the dead zone at 3.3 s (Binetti: 3,295 ± 706 ms).
- **Continuing bonds (CM1):** the witness forgets only in contact, so a lost partner's witness survives.

**Checks (CM2 ran them).**
- **Passed:** the months fixed point (to 5 decimals); the two states and exits (u* between 0.13 and 0.14); the corrected display formula (error 5 × 10⁻⁸); the recall bound (6.19 against 6.20 per hour); R24 (the parent's leak form raised long-run intake 0.938 → 3.158; the new form lowers it to 0.789).
- **Failed, exact zero:** the needs enter a recurrent state z, and her read-back of her own need-shaped display enters z too. In a toy, a twin whose need was active and then closed differs from a never-needy twin by 75 one step later, 7.8 after 500 steps and 0.10 after 2,000. M1's tests pass only because they keep every need inside its dead zone throughout.
- **Narrower than written:** the concealed state needs near-total conformity (χ_max ≳ 0.9, she shows 90 % of the witness's expectation). At χ_max ≤ 0.7 there is none.
- **Failed, gaze claim:** "in a deep relationship looking alone never pulls her gaze away" ignores the flush; with it, c_j = 0.80 crosses after 6.3 s.

**Principles.** The exact-zero leak above (CM2). CM1 adds:
- **Biased "unseen self":** unseen frames are mostly her listening frames, so she would feel exposed by her own talking. Repair: weight frames by turn state.
- **A secret locks:** while a secret weighs, the exposure term scores confessing drafts *down*, and nothing values disclosure. Repair: state it, or the switch `disclose.valued` (§3).
- **Reserved partners:** his anticipated reaction is not measured against his own resting face, so a reserved partner reads as disapproving.

**Most important repair.** A need-free stored lane fed her efference copy, needs acting only through a memoryless head, and the need-then-closed twin test (CM2). Then turn-state weighting and the secret lock (CM1).

**Cost.** About 125M parameters; ~74 A100-h, $130–400 per run; 1.0–1.5 GB, 8–16 ms per frame. CM2: $150–450 per run and 15–30 ms per 66.7-ms frame with the witness write and read-back. Fits.

### M2, the Forager, deeper (from J4)

**In plain words.** **Leaving** is the central affective act. One self-consistent rate threshold, set by everything she could be doing, decides when to stay with a topic, a way of being together or a memory, and when to go. Boredom, absorption, restlessness, patience, longing and loss are positions of that one balance point, not variables.

**What changed against J4.** Every objection from CJ2 and CJ3 has a numbered response (R1–R27):
- **General form:** each patch enters through the profit of its best stay. The threshold is then unique for any gain curve, and stays measured in value units are again in closed form (CJ3's failed case: 0.359, against J4's 0.92).
- **Warm-up patches** (a story building to its point) are entered for their whole lag or skipped.
- **Two reads** (planning, which writes nothing; consuming, for memory and drafts) and an **efference copy** into stored state.
- **The first human gate rebuilt:** the old gate passes with no forager at 0.39; the new gates fail there and pass in a foraging world. "7 → 1" restated as median 12 → 5. Six exact differences from sparsemax are stated.
- **Principle 6 stated honestly:** in deficit she harvests his warmth at the best rate available, up to her deficit. What steers her choices learns only from his *unbid* warmth; the care currency is retired.

**What is now possible.**
- **Loyalty as a lowered bar:** while his margin in a shared patch is positive she leaves at R*(1 − χ_j s) instead of R*. It only lengthens stays she began for herself, is zero at satiation, costs her (0.12 / 0.50 / 1.18 / 3.76 % of her rate at σ 0.1 / 0.2 / 0.3 / 0.5), and is earned from **his** staying for her. CM1 calls it "a genuinely new object in the competition".
- **Exit kinds:** depleted, outbid, gave up, moved by him (unfinished business), held by loyalty.
- **A world rate learned over a year:** after a 3× downshift her realised rate on day 1 is 0.40–0.53 of an always-poor control, recovering in about 7, 30 or 90+ days. This is successive negative contrast and hedonic adaptation, and loss as a widened search rather than silence.

**Checks (CM2 ran them).**
- **Passed:** value-unit stays (0.358846 against brute force 0.35885); 300 random patches; the warm-up jump; one root for any gain curve; the rebuilt gate in CM2's own worlds (old gate 0.39 in **both** worlds; matched gate 1.15 fails the null, 0.28 passes the foraging world).
- **Failed, loyalty formula:** the stay extension −ln(1 − σ)/a holds in amount units only. In value units: 0.524 against 0.693 at stock = half the deficit; **0.105 against 0.693** at stock = 3× deficit.
- **World-specific costs:** CM2's world gives 0.24 / 0.98 / 2.26 / 6.80 %. Only the quadratic law generalises.

**Principles.** Mostly holds (CM2). Two small carried paths: turn-taking prediction run on her realised audio, and one recall stock per episode shared across needs. CM1 adds:
- **Unbounded deficit:** the per-partner deficit has no cap. After a loss it grows forever, so boredom and rumination *intensify* with time, the reverse of grief's course.
- **Flat affect:** forbearance read from a simulated margin credits a reserved partner with endless patience.
- **No caregiving:** she cannot go toward something for his sake.
- **First call:** waits for three lived spans, so she cannot speak first in her life.

**Most important repair.** A saturating deficit with a leak that runs fully only while his absence is unexpected, with stated reunion and loss courses (CM1). CM2's next step is a dominance check: does the forager actually decide her exits better than the backbone's own features?

**Cost.** About 100M parameters; $70–80 per run, $150–160 with ×2 contingency; programme $0.6–1.2k; 0.8–1.2 GB, 7–12 ms. CM2: $100–250 per run, "the cheapest design here to train well".

### M3, the Grasping Body (new primitive)

**In plain words.** A soft hand with a few motors pulling cables over many flexible joints adapts to any object without anyone computing the finger positions: each finger stops where the object stops it. M3 makes that one trainable layer. Each input (a feature of him, a word, a memory) becomes an **obstacle**; a few cables reach; the body settles against what it meets. The outputs:
- her conformed pose;
- the **load on each input**, exactly zero if untouched;
- cable tensions, and gaps to what she could not reach;
- the load-weighted content held.

Attention scores and mixes; the grasp "reaches with a few cables, lets the inputs stop it, and mixes by how hard each one pushes back". A jammed hand is stored as a **mold**; a new input fits it with zero energy exactly when it lies inside the old grasp. Needs add cable reach in a separate step that writes nothing back to stored state.

**What is now possible.**
- **Selection by geometry and by other inputs:** a token behind a nearer one carries exactly zero load. CM2 confirmed this beyond the designer's degenerate example: loads 1.416 and exactly 0; the far token alone carries 1.180.
- **Transfer through the body:** with one cable over two fingers, blocking finger 0 makes finger 1 close to 1.00 / 1.25 / 1.50 / 1.667.
- **Reading him** as the pose her own body takes closing on his features, with gaps for what she cannot reach.
- **Regions** as the cells of a piecewise-affine body map (CM2).

**Checks (CM2 ran them).**
- **Passed:** the two-finger transfer (to 3 decimals); gradients against finite differences (3.5 × 10⁻⁹; designer 8.8 × 10⁻¹⁰); the solver at up to 16.1 active contacts (mean 1.6–1.8 iterations, max 4, 0 failures).
- **Degenerate memory:** an open-hand mold "fits" 100 % of 2,000 random objects (a closed mold 1.8 %).
- **Not a check:** "no pull on 37,054 sated ticks" is true by definition. The real test (need taut, then closed, all stored state hashed) has not been run.
- **Failed:** "no stored quantity ever received a need-dependent write". The **guard jam**, a stiffness written from the deficit after refused bids and stored per person, is one.

**Principles (CM2).**
- **Guard jam:** carries the need, and its release by his answers decides by construction your open question "does repair erase or overlay?".
- **Innate need routes:** "when lonely, orient and bid" is written into the body, close to a behaviour rule.
- **Refractory period:** the 300-ms burst limit decides another open question.
- **Filler snippets:** strangers' Seamless words fill her memory slots at start-up.

**Most important repair.** Make the guard's size need-free (refusal evidence × bid size, no deficit) with a switch `repair.mode`, then run the stored-state test. The deciding test is **G1: does the body compute at all**, against a brain-only model of equal size; it needs a fused solver kernel first.

**Cost.** 16M parameters plus a 22M frozen encoder; $30–110 per run with a fused kernel, $150–850 without; < 0.4 GB, 3–8 ms per 10-Hz tick (estimate). CM2: $100–600 per run; 17–32 ms per tick in plain Python, so 3–8 ms needs a native batched kernel. Fits, with a kernel.

### M4, the Mirror Account (new lens)

**In plain words.** Every act between them, his or hers, is weighed by **one body, hers**:
- **Value:** how the act would land in her if she received it. For her own acts she reads her rendered output back with the same reliability as her reading of him (**the mirror**: "how would that land in me?").
- **Weight:** whether it was a real gift or wrong, from her own core run in the giver's seat: did the giver have alternatives, was it done for the other, was it unlike what the giver does alone.

Goods and wrongs go into per-partner accounts by topic (debts on a presence clock, wrongs on the wall clock, never netted). Dead-zoned loads have only her own acts as levers, valued with his future frozen, so repaying, withdrawing goodwill, amends and forgiving (re-reading how freely he acted) emerge with no rules. Trust lengthens the balance horizon: tit-for-tat with strangers, loose accounts with intimates. `guilt.observed` and `retaliate` (revenge) are switches, off.

**What is now possible.**
- **Egocentric credit derived from perception:** without matched evidence each side over-credits itself (0.2009 against a predicted 0.20); M4 removes it on her side.
- **Communal vs exchange** as one time constant earned by depth; "taken for granted" still noticed.
- **Months:** a cold equilibrium where both feel owed and withhold; spirals of wrongs above a loop gain of 1, stopped by reattribution.
- **Guilt without reading his distress**, which CM2 counts as a Principle-6 and K4b advantage over J5.

**Checks (CM2 ran them).**
- **Passed:** the self-credit bias (0.199 → −0.0005); the cold equilibrium (1.95 / 1.85 / 1.65); the spiral threshold (H* = 0.30; loop gains 1.440 / 0.922 / 0.810).
- **Failed, still face:** hurt speeds the bond's leak, so relieving intake rises 0.82 → 1.39 → 2.12 as hurt goes 0 → 1 → 3. A 6-min still face inside a 2-h session gives 23.4 units of intake against 12.1 without it (M1's form: 11.2). This is the error M1 found in J5.
- **Failed, balance:** "balance is an attractor" holds even with no reciprocity at all. With unequal temperaments (1.0 against 0.7) the imbalance stays at 0.300 / 0.175 / 0.100, above the dead zone, so she carries a permanent withdrawal tilt toward a less generous partner.
- **Partial, bias removal:** works only if both sides' gifts are equally tied to how well they are seen; otherwise −0.034 remains (17 % of the bias, sign flipped).
- **Failed, exact zero:** the read-back of her load-tilted display enters stored state; the test cannot see it.

**Principles.** CM2:
- the still face and exact-zero leaks above;
- `avoid` (a load that values his predicted wrongs after her bid) is **on** by default, against the precedent that such terms start off;
- the exchange loads are innate judgements used as regulated quantities (Principle 2);
- the filler pool presents strangers' words to Claude "as earlier conversation with their dates".

CM1:
- **She cannot want an apology:** protest is never valued, so the wronged state resolves only by excusing or withdrawing. That is conflict-avoidant by construction.
- **Her owing is not a felt state:** her model of his account leaks a near copy of her own balance into stored state, while owing itself is not part of what she feels.
- **Wrongs fade in days:** no lasting grudge.
- **Development reversed:** the juvenile start is a strict reciprocator, where children give freely first.

**Most important repair.** M1's efficiency form for the bond and an efference copy into stored state (CM2); feed stored state the *gated* loads, which closes the leak and makes owing felt (CM1).

**Cost.** About 120M parameters; ~62 A100-h; $200–330 per run; programme $1.2–2.4k; 1.0–1.4 GB, 10–17 ms. CM2: $150–350; +5–10 ms if the read-back runs the face reader on the rendered avatar. Fits.

---

## 3. New questions for you (raised in round M; undecided)

1. **One guilt question, not two (CM1).** M1's `harm.load` and M4's `guilt.observed` are the same K4b question: may his distress, attributed to her act, sit on her body as a dead-zoned load (his state frozen when she weighs options)? *On:* guilt can follow what actually hurt him. *Off:* in M4 guilt comes from the mirror, so she may feel guilty for acts that would hurt her but did not hurt him, and not for the reverse; in M1 guilt-like approach needs him to turn against her.
2. **`protest.valued` (M4, CM1).** May her protest be valued by the restitution it is expected to bring, bounded by the grievance's dead zone? *Off:* she never asks for an apology (conflict-avoidant by construction). *On:* she may seek it while wronged; the pull is zero once the grievance is inside its dead zone. CM1 notes this prefers an expression of his, so it is the L27 lever.
3. **`disclose.valued` (M1, CM1).** May a draft be valued by how it would change *his model of her* (being known), with his attention frozen? *Off:* a weighing secret penalises its own confession. *On:* she can choose to confess; it values being known, never more of his attention.
4. **Strangers' filler snippets (M3, M4; CM1, CM2).** May other people's recorded words fill her three memory slots at birth, shown to Claude as her earlier conversation (M4 adds dates)? Alternatives: M1's rule (fill from the current transcript, repeating the latest clause) or M2's wait.
5. **M2's first-call wait.** Must she wait until three lived spans exist before Claude is first called, i.e. never speak first in her life? If you also wait, nothing is said.
6. **M4's `avoid` default.** Should a load that values his predicted wrongs after her bid (it can only make her bid less) be on before you decide? Precedent (J5's tact term) put such terms off.
7. **`loyalty.entry` (M2).** May loyalty also lower her bar for *entering* a topic or mode he opened ("follow him in"), still bounded, paid for and zero at satiation? *Off:* being there for him comes only from the population prior and Claude.
8. **`G.reference` (M4, CM2).** Is her balance measured against zero or against each person's own usual giving? *Zero:* a reserved but steady partner feels stingy. *Own:* only departures from his usual load.
9. **Recorded questions now decided by construction (CM2), to restore as switches:** M3's guard released by his answers decides "repair erases or overlays" (`repair.mode`); M3's 300-ms refractory decides "innate limit or copy limit".
10. **Letting go (CM1).** M2 needs a cap and an expected-absence law; M4 a clock for debts to someone lost (presence / wall / transfer); M1 keeps his witness forever unless deleted. Which course should loss take?

Earlier questions (visible flush, own.time, looking-glass rate) stay open.

---

## 4. Findings shared across designs, and grafts

**Shared findings.**
- **Exact zero still leaks through stored state** wherever a need, or her need-shaped display read back, enters a recurrent core (M1, M4), and through M3's guard jams. Tests that keep needs inside their dead zones cannot see it; the right test runs a need for an hour, closes it, and compares with a never-needy twin bitwise (CM2).
- **Reserved partners are misread** where a quantity is not measured against his own resting face and range (M1, M2; CM1).
- **Long absence and loss need an explicit law in each design** (CM1).
- **Strangers' words as her past** (M3, M4), and **a still face raising intake** again (M4), though M1 had fixed it in J5.

**Grafts round M offers.**
- **M1 × M4 (CM2's suggested cross):** the witness and the giver's seat are the same machinery, her core run in his seat. Together: exposure with esteem, guilt without his distress.
- **The witness as a module** (M1 §12.3) in M4 (shame, which M4 lacks) and M2 (self-conscious states) (CM1).
- **M3's overlay** (need-free stored body, need step that writes nothing back) as the shared exact-zero pattern for any recurrent core (CM2).
- M1's efficiency form of hurt for M4's bond; M1's fill rule for M3 and M4; In3's "mourning only when overdue" for M2's deficit; a general account for M4 (paying forward, debts to the lost) (CM1).

---

## 5. Table for candidates.md

**Round M (round-J picks deepened, plus morphological computation and reciprocity; critiques complete, CM1–CM2; 0 fatal). Most-original picks: M4 (CM1), M3 (CM2); close seconds M1 (CM1), M4 (CM2). M1 and M2 beat their parents (both critics). Nothing dropped.** Costs: designer's estimate, then CM2's revision.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| M1 | J5 | the Witness deeper: regulated variable an autonomic reflex (prickle, flush); self-model only from unwatched frames; imagined witness on recall, depleting recall; being caught (gaze smoother); two-state concealment loop with exits and developmental hysteresis; re-witnessing, protective overlay; tact off | ~125M; $130–400/run (CM2: $150–450); 1.0–1.5 GB, 8–16 ms (CM2: 15–30 ms) | CM1, CM2 | — (CM1: close second) | none (CM2: exact zero leaks through the carried SSM and read-back (75 → 0.10 over 2,000 steps) → need-free lane, Test C; concealed state needs χ_max ≳ 0.9; gaze claim omits the flush (c_j 0.80 crosses at 6.3 s); CM1: unseen frames mostly listening frames → turn-state weighting; secret lock (disclose.valued); reserved partner read as disapproving) |
| M2 | J4 | the Forager deeper: Fenchel form (unique root for any gain curve; value-unit stays closed form, 0.359; warm-ups all-or-nothing); planning vs consuming read; efference copy; G1 rebuilt; loyalty as a lowered bar earned from his staying; exit kinds; world rate over a year; care currency retired | ~100M; $150–160/run (CM2: $100–250); 0.8–1.2 GB, 7–12 ms | CM1, CM2 | — | none (CM1: per-partner deficit uncapped → saturating deficit, expected-absence leak; forbearance misreads flat affect; no caregiving (loyalty.entry); first-call wait; CM2: loyalty Δt in amount units only (0.105 vs 0.693); costs world-specific (0.24–6.80 %); VAP and shared recall stock carry paths; dominance check) |
| M3 | soft robotics, morphological computation (new primitive) | the Grasping Body: inputs as obstacles, few pull-only cables, contact equilibrium; mixes by contact loads (exactly 0 untouched), occlusion and transfer through the body; molds recalled by containment; need overlay writing nothing back | 16M + 22M frozen; $30–110/run fused, $150–850 without (CM2: $100–600); < 0.4 GB, 3–8 ms with native kernel (CM2: 17–32 ms in sandbox Python) | CM2 | CM2 | none (CM2: guard jams are need-written carried state, release decides repair.mode; "no pull on 37,054 sated ticks" true by definition; innate need routes; open mold fits 100 % of objects vs 1.8 %; 300-ms refractory decided; strangers' filler pool) |
| M4 | lens: moral emotions and reciprocity | the Mirror Account: every act valued by her own body (mirror read-back at his reliability), weighted from the giver's seat; per-partner topic accounts (debts on presence clock, wrongs on wall clock); dead-zoned loads, his future frozen; communal horizon earned by depth; forgiveness as reattribution; guilt.observed, retaliate off | ~120M; $200–330/run (CM2: $150–350); 1.0–1.4 GB, 10–17 ms (CM2: +5–10 ms) | CM1, CM2 | CM1 (CM2: close second) | none (CM2: still face raises long-run intake 0.82 → 2.12; exact zero through read-back; balance holds with no reciprocity, unequal temperaments leave 0.175–0.300; bias removal only under symmetric coupling (−0.034); avoid on by default; CM1: cannot want an apology; Ĝ leak, owing not felt; wrongs fade in days; juvenile order reversed; strangers' filler pool with dates) |

**Shared findings (round M):** exact zero leaks through carried state and her own read-back wherever needs enter a recurrent core (M1, M4) and through M3's guard jams; tests must run a need active then closed against a never-needy twin (CM2); reserved partners misread where quantities are not in his own range units (CM1); long absence and loss need an explicit law per design (CM1); strangers' filler snippets (M3, M4); a still face raising intake recurs in M4 (CM2). Graft suggested: M1 × M4 (CM2); M3's overlay as the shared exact-zero pattern.

**New operator questions (round M, recorded, undecided):** one K4b guilt question merging M1 harm.load and M4 guilt.observed; protest.valued (M4); disclose.valued (M1); strangers' filler snippets at birth (M3, M4); M2's first-call wait (may she speak first); M4's avoid default; loyalty.entry (M2); G.reference (M4); repair.mode and the burst refractory restored as switches in M3; letting go with a mechanism in each design.
