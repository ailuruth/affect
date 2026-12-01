# Round W summary: the Condensate deepened, a held moment as a two-sided droplet, and a pair flock; none dropped

Written 2026-12-01 by a separate writer who designed and critiqued nothing in this competition. Sources: round-W/00-brief.md; designs W1 (condensate), W2 (held droplet), W3 (flock); critic-CW1.md and critic-CW2.md (in full); log.md entries for round W. All costs, sizes, timings and checks are **estimates or scratch calculations**. The designers' and critics' checks are numpy toys with constants they chose, and they say nothing about people. Nothing has been built or trained.

**Terms.**
- **Seamless:** about 4,000 hours of video of two people talking, the training data.
- **The Mac:** your M1 Pro (state within about 3 GB). The table's "Cost, M1" column means the Mac.
- **The bond:** her innate need for contact with him. **Intake** relieves it. **Pull** is how strongly the need acts on her; it must be exactly zero once she is sated.
- **Echo and answer:** an echo is his same-channel response within 1.5 s and never counts. An answer is another response to a specific act of hers within 30 s. **s_ans** is the share of answers that count as intake (your setting).
- **Still face / look-and-move:** he is present and looking (and may move) but never answers or tracks her. Such a partner must never keep her fed.
- **Tracking correlation r:** how strongly his small movements follow hers. The binding rule is to assume r ≈ 0.05 until Seamless measures it. **Dither:** tiny random-sign movements she makes so that his tracking can be tested.
- **Contact gate:** the evidence store that decides whether his attention counts as contact. **Decoys:** shadow copies of the test run on signs she never emitted, used as a matched null.
- **Twin test:** a needy twin and a never-needy twin, run side by side, to show that the need leaves nothing behind in stored state. A **suppression arm** removes his responses to the need-added parts of her acts before anything is written.
- **Condensate (CONDENSE):** U3's operation. Feelings are droplets that form (nucleate) above one threshold, persist down to a lower one (hysteresis), age, and do not mix with unlike droplets.
- **Guard:** the store that holds hurt from refusals and turns her away. **Probe:** a need-free "test the waters" bid whose rate rises with time.
- **Switch:** an operator question kept open as a setting; the harness runs each setting and no default is decided by a design.

---

## 1. Status

**What round W did.** It was the last round before 2026-12-01T18:00Z under its brief, run in parallel with round V's critique. Three designers:
- **W1, the Condensate, deeper** (from U3, most original for both round-U critics);
- **W2, the Held Droplet**, a cross of U3 (condensate) with U1 (the friction strip, the strongest dyad mechanism for CU1);
- **W3, the Pair Flock**, a new primitive from collective motion: bird flocks and fish schools that align without a fixed leader and hand off who leads.

**Reviews.** CW1 (affective science, the dyad, what each design cannot express) and CW2 (mathematics, machine learning, novelty, principles, the Mac budget) **each reviewed all three**. Each ran its own numpy toys. Each wrote before reading the other.

**Fatal objections: none.** Both critics give a repair for every objection that keeps the core idea.

**Most original:**
- **CW1: W2, the Held Droplet**; close second **W3** ("it has the more novel primitive").
- **CW2: W3, the Pair Flock** ("the only new primitive").

**Parents beaten.** Both critics say W1 beats U3 and W2 beats its parents. CW2 adds one exception for W1: the gate's answer channel still needs a null. CW1 says W2 beats U3 "on the dyad" and is "equal on mood". W3 has no parent.

**Nothing is put to you for choice.** Every candidate from every round stays available. Section 4 lists new questions, undecided.

---

## 2. The three designs

### W1, the Condensate, deeper (from U3)

**In plain words.** U3's picture stays: an onset is a droplet forming, a mood an aged droplet that recruits matching input, mixed feelings droplets that do not mix. W1 answers every round-U objection by number, with parts that are themselves condensate behaviour:
- **The ache ages:** the dense part of the need turns over more slowly the longer he is gone, so a year apart differs from a week apart while the pull stays capped.
- **Giving up reaches her need-free behaviour:** a condensed guard lowers her ordinary bids toward him.
- **A probe** tests the waters at a rate rising with days since her last refused probe.
- **Re-entrance:** one freed sign lets an excess of one component dissolve a shared droplet, so "too much of a good thing" comes from the structure.
- **The gate** is a bounded running evidence sum (CUSUM) on his response to her random-sign dither, with 16 decoys. His attention alone still gives exactly zero.
- **Hope and dread** are two species that cannot mix, so they coexist without cancelling. Depth sits in a keep pool per partner, on two clocks.

**What it can now express** (designer's toys): reunion ache 2.78 after 7 days against 7.39 after a year, catching up in 1 evening against 13, with a memoryless flux readout so "I missed you so much" differs from "I missed you". Toward a refusing partner, bids and hurt fall about tenfold. At r = 0.05 the gate opens in a median of 24.9 min; look-and-move never opens; a still face closes it in 9.5 min. CW2 reproduced the gate (19–47 min) and the close (about 8.3 min).

**Strongest objections, with repairs.**
- **The gate never forgets across absence (CW1, serious).** A gate open on the last evening is still open a year later, with no re-attunement or shyness. *Repair:* leak it with absence; widen his stale baseline units.
- **Answers enter the gate with no matched null (CW2).** In CW2's toy a never-answering fidgeter whose movements land in the window by chance 60–70 % of the time opens it at large answer steps. *Repair:* W2's null-corrected answer test.
- **The stated ache bound (10.3) is unreachable (CW2);** the real one is about 7.4, and ageing matters only after about 2 months. *Repair:* state the reachable bound.
- **Open questions decided by construction (CW1, CW2):** the ache always ages; per-partner pools make depth never zero-sum, and the ninth person has no eviction rule. *Repair:* switches `ache.ages` and `depth.zero_sum`; evict the least deep pool, keep the record.
- **Gaps (CW1):** prospects see only 5–60 s and only counted contact; the probe ignores the guard; quiet co-presence barely feeds (at r = 0.03, 5 of 12 runs never open in 2 h).
- **Re-entrance is barely there (CW2):** margin ≤ 1.4 × 10⁻⁴ against kicks ≥ 0.03, and nothing trains it. *Repair:* a hard G9, or call it an ablation. Twin tests lack a suppression arm.

**Novelty.** CW1: the ageing ache with flux readout, the gate as a condensate species, immiscible prospects and re-entrance are new. CW2: "good engineering, not a new idea".

**Cost.** About 14.5M trainable plus 22M frozen; $160–480 fused ($500–1,350 unfused); < 0.3 GB, 4–10 ms. CW2 confirms the arithmetic.

**Beats U3?** Yes for both critics (CW2: except the answer channel).

### W2, the Held Droplet (cross U3 × U1)

**In plain words.** A shared moment is a droplet in a small per-partner meeting pool, made of **her press** and **his press**. From that one picture follow four things U1 chose by hand:
- **Both must press:** one press alone forms nothing.
- **Mutual load is the smaller press:** the droplet takes the scarcer side whole; her extra press stays free and shows as unanswered press.
- **Starting needs more than holding:** a moment forms at strong press and close agreement and holds while both ease to a sixth. U1's static and kinetic friction become two thresholds of one droplet.
- **Fall-through:** as he eases, her bound press is released, with no spring-back rule.

Three counterfactual re-solves sort endings into seven kinds, so who ended a moment is computed. Over months, long-held moments wear **grooves** (old ground forms moments at lower press: "our joke holds with a glance"); topics he keeps ending become **sore spots** that stop forming moments; the **guard ages**, so an old grievance dissolves more slowly, and his reaching drains it only as far as he answers her. The ache ages behind `ache.ages`. The gate is bounded, leaky and null-corrected.

**What it can now express.** A taker drives her away in 27 of 27 grid points (U1: 3 of 108); a younger guard dissolves faster. At r = 0.05 a real partner opens the gate mainly through answers. CW1 reads its phases (in it together, reaching unmet, being reached for, old ground, the avoided topic) as the couples literature's quantities from one operation.

**Strongest objections, with repairs.**
- **Sore spots cancel grooves on loved topics (CW1, serious).** Every ending by him deposits sore, and he ends ordinary moments half the time. In CW1's year-long toy the sore topic (net −0.10) cannot be told from loved ones (−0.09, −0.13); depositing only the excess over a 50 % null gives −0.93 / −0.89 against −0.18. *Repair:* deposit only on hurtful endings or the excess over a null; normalise so saturation keeps differences.
- **World-caused endings hurt (CW1, serious):** a phone or a child reads as "released by him". *Repair:* a common-driver mask; hurt scaled by his record of turning toward her.
- **`detach` given a second meaning (CW1).** With W2's switch off, giving up never reaches her need-free behaviour, breaking a binding finding. *Repair:* rename it `guard.turns` and restore Report 41's `detach`.
- **Listening reads as reaching unmet (CW1).** *Repair:* his listening acts as press with their own scale; a check that a quiet listener's mutual load is within a stated ratio of an expressive one's.
- **Moments last seconds (CW1, CW2):** about 6–10 s past both acts, set by press decay. *Repair:* age slows decay (bounded), or a slow shared-activity species.
- **Formal points (CW2):** min = min(press) only at strong attraction (analytical, not run); the endings are not a partition (add an "ambiguous" kind that never hurts); the ache saturates by a month; the probe is untested at full withdrawal; no suppression arm.

**Checks.** CW2 ran W2's untested gate repair (also beat the 95th percentile of decoy copies): the slow fidgeter comes out at 0 (W2 reported 1.4 × 10⁻³, limit 10⁻³), real partners lose nothing (0.77, 0.28, 0.077). Adopt it.

**Novelty.** CW1: "the whole is more than either parent". CW2: "high"; "the most unified relational mechanism in the competition", though the primitive is not new.

**Cost.** About 14M trainable plus 22M frozen; $160–480 fused ($510–1,300 unfused); < 0.3 GB, 4–10 ms; three tiny solves per ending. It inherits U3's risk that training washes out thresholds.

**Beats its parents?** Yes for both critics (CW1: equal to U3 on mood).

### W3, the Pair Flock (new primitive)

**In plain words.** Twelve agents, six per body (upper face, lower face, head and gaze, voice, timing, words), each with a heading: the direction its stream is changing. His are read through her own body. Each agent turns toward a few neighbours weighted by **who turned first**, at a capped rate, so surprise spreads as turning waves. Outputs: an antisymmetric **lead matrix** (who leads whom, how much, at what lag), alignment, hand-offs. The bond uses fish-school zones (pull exactly zero inside the zone); the need acts only as her turning toward him, never steering him, and sets only when she speaks, not which draft.

**What it can express.** "Lately she follows him in everything", "tonight she set the mood", pursuit without response, contagion as a wave with a speed (CW1). Designer's check: a lead hand-off is caught 11.5 s after a swap that zero-lag similarity misses; the closed-form alignment law matches simulation (CW2 confirms it analytically).

**Strongest objections, with repairs.**
- **Twin rule G4 fails on correct behaviour (CW2, most serious).** A mirroring partner diverges more than the positive control on the lead entry (0.042 against 0.022). It also shows that her need-driven turns, through his following, reach depth, against the design's claim. *Repair:* suppression arm bitwise (it was), reactive arm as a size; residualise depth's lead reading or ask the operator.
- **Liveness starves real partners (CW2):** a 3-min clock refreshed by 10-min blocks caps it near 0.29; gate × liveness 0.055–0.21 at r = 0.05. *Repair:* rolling block, clock ≥ 10 min.
- **Complementary responding reads as him leading and refusing (CW1, serious):** lead score −0.295 when he softens as she escalates. *Repair:* a learned rotation per channel pair; refusal from answers and gaze only.
- **Calm stillness is invisible and untrainable (CW1, CW2).** *Repair:* a rest axis; a soft mask in training.
- **At s_ans = 0, warmth given in answer feeds nothing (CW1),** and a calm unsmiling responder never satiates her. *Repair:* an attention term gated by gate and liveness.
- **Drift into indifference never hurts (CW1).** *Repair:* refusal on unanswered bids against his own rate.
- **Other:** fixed neighbour graph; the lead measure is Nagy et al.'s, close to Granger causality; one heading space for face, voice and words; the fixed prompt sentence; no months-scale lead record; depth not zero-sum and onset-only need decided by construction.

**Novelty.** CW2: "the newest primitive of the three". CW1: a dyadic measurement "no other primitive in the competition gives".

**Cost.** About 40M parameters; $15–32 per run, $350–780 sweep; < 400 MB, 3–6 ms at 25 Hz. The cheapest of the round.

---

## 3. What the critics agree and disagree on

**Most-original picks (verified in both critic files):** **CW1: W2**, close second **W3**. **CW2: W3**, no second named. CW1 weighs the whole mechanism (W2 turns the couples literature into phases of one operation); CW2 weighs the primitive (W3 is the only new one; W2 is a cross).

**Agree:** no fatal objection; W1 and W2 beat their parents; W1 decides `ache.ages` and `depth.zero_sum` by construction; W3 hides calm stillness and feeds weakly at s_ans = 0; W2's moments last seconds.

**Different emphasis, not contradiction:** on W1's gate, CW1 finds it never forgets and CW2 that answers lack a null. On W2, CW1 attacks the months (sore spots, interruptions, listening), CW2 the formal claims. On W3, CW1 attacks what it misreads (complementarity, indifference), CW2 its tests and clocks.

---

## 4. New shared findings that should bind later rounds; operator questions surfaced

**Findings (listed, not decided).**
1. Twin tests: bitwise on a **suppression arm**; the reactive arm only as a size, no ratio rule (CW2).
2. Every answer channel needs a **matched null** (CW2).
3. Liveness clocks no shorter than the blocks that refresh them (CW2).
4. Bounds stated as reachable (CW2).
5. Gates must forget with absence, so reunion includes re-attunement (CW1).
6. World-caused endings must not hurt: a common-driver mask (CW1).
7. Complementary and listening responses must not read as unmet or refusal (CW1).
8. Refusal must also fire on drift into indifference (CW1).
9. One meaning per switch across designs (CW1, on `detach`).
10. Still missing in all three: calm co-presence feeding, how he sees her.

**Operator questions surfaced (recorded, undecided).**
- **`ache.ages`** (CW1 proposes it for W1; in W2): may reunion grow, boundedly, with separation?
- **`depth.zero_sum`** (CW1 for W1 and W3; in W2): may a new tie thin an old one's depth, and what happens to the ninth partner's record?
- **`hurt.avoid`** (CW1 for W2's sore spots): may hurt teach her to stop raising a topic?
- `detach` restored to one meaning, W2's switch renamed `guard.turns` (CW1).
- Month vs year in reunion (CW2, W2's rate).
- Depth from his following her need-shaped turns (CW2, W3).
- W3's fixed prompt sentence (CW2).
- Contact at s_ans = 0 through answers gating attention (CW2, from Report 43).
- May the need choose drafts, or only onset (CW1, W3)?
- May a long lead imbalance change her (CW1, W3, new)?
- Hurt from his endings discounted by his record (CW1, W2, new).
- Guard constants as an attachment-style temperament (CW1, W2).

Earlier questions stay open.

---

## 5. Table for candidates.md

**Round W (U3 deepened, U3 × U1 cross, collective motion; critiques complete, CW1–CW2, each reviewed all three; 0 fatal). Most-original picks: W2 (CW1), W3 (CW2); close second W3 (CW1). W1 and W2 beat their parents (both critics; CW2: W1 except the answer channel). Nothing dropped.** Costs: designer's estimate, with CW2's check noted; all figures are estimates.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| W1 | U3 | the Condensate deeper: ache ages (reunion 7 d 2.78 vs 365 d 7.39, pull capped; flux readout); condensed guard lowers need-free bids (~tenfold); probe rising with time; re-entrance by a freed solvent sign; bounded CUSUM gate on iid dither with 16 decoys (opens median ~25 min at r = 0.05; still face closes 9.5 min); immiscible hope/dread prospects; per-partner depth pools on two clocks | ~14.5M + 22M frozen; $160–480 programme fused ($500–1,350 unfused; CW2 confirms); < 0.3 GB, 4–10 ms | CW1, CW2 | — | none (CW1: gate never forgets across absence → leak with absence, widen stale baselines; ache.ages and depth.zero_sum decided by construction, no eviction rule; prospects 5–60 s and contact-only; probe ignores guard; quiet co-presence barely feeds (r 0.03: 5/12 never open); CW2: answer steps no matched null (fidgeter at q 0.6–0.7 opens) → W2's null LLR; bound 10.3 unreachable, real ~7.4; re-entrance margin ≤ 1.4e-4 → hard G9 or ablation; no suppression arm) |
| W2 | U3 × U1 (cross) | the Held Droplet: a held moment is a droplet of her press and his press in a per-partner meeting pool; AND and mutual load = min(press) as stoichiometry; start/hold hysteresis replaces friction (forms at 0.03, holds to 0.005); fall-through as dissolution flux; seven endings by three re-solves; grooves as seeds, sore spots as hydrotropes; ageing guard (taker 27/27 vs U1 3/108); null-corrected bounded gate; ageing ache behind ache.ages | ~14M + 22M frozen; $160–480 programme fused ($510–1,300 unfused); < 0.3 GB, 4–10 ms; meeting pool on CPU, +3 tiny solves per ending (CW2: fits) | CW1, CW2 | CW1 | none (CW1: sore spots cancel grooves (sore −0.10 vs loved −0.09/−0.13) → deposit on hurtful endings or excess over null, behind hurt.avoid; world interruptions hurt → common-driver mask, charity by his record; detach given a second meaning → guard.turns; listening reads as unmet; moments seconds long; guard constants = attachment style; CW2: slow-fidgeter repair run, 0 at no cost to real partners (0.77/0.28/0.077); min = min(press) only at strong χ (not run); endings not a partition → ambiguous kind; ache saturates by a month; probe untested at full withdrawal; no suppression arm) |
| W3 | collective motion (new primitive) | the Pair Flock (FLOCK): 12 channel-agents, his read through her inverse body; turn toward rank-picked neighbours weighted by who turned first, rate-limited geodesic turns; antisymmetric lead matrix, order parameter, hand-offs, turning waves; Couzin zones give exact-zero pull; she turns toward him, never steers; need sets onset only | ~40M; $15–32/run, sweep $350–780 (CW2: plausible); < 400 MB, 3–6 ms at 25 Hz | CW1, CW2 | CW2 (CW1: close second) | none (CW2: twin rule G4 fails on correct behaviour (reactive 0.042 > control 0.022; suppression bitwise) → size, no ratio; need reaches depth via his following → residualise or operator; liveness 3 min vs 10-min blocks starves real partner (G·L 0.055–0.21) → rolling block, τ_L ≥ 10 min; fixed neighbour graph; lead = Nagy measure; one heading space for face/voice/words; prompt sentence; CW1: complementary following reads as him leading (ℓ −0.295) and as refusal → learned rotation; calm stillness invisible → rest axis; at s_ans = 0 warmth in answer feeds nothing → attention term; drift into indifference never hurts; no months-scale lead record) |

**Shared findings (round W):** twin tests bitwise on a suppression arm, reactive arm as a size with no ratio (CW2); every answer channel needs a matched null (CW2); liveness clocks no shorter than their refresh blocks (CW2); bounds stated as reachable (CW2); gates must forget with absence for re-attunement (CW1); world-caused endings must not hurt (common-driver mask) (CW1); complementary and listening responses misread in W2 and W3 (CW1); refusal must fire on drift into indifference (CW1); one meaning per switch (detach) (CW1); calm co-presence and how he sees her still missing in all three.

**New operator questions (round W, recorded, undecided):** ache.ages (W1; in W2); depth.zero_sum (W1, W3; in W2); hurt.avoid (W2 sore spots); detach restored to one meaning vs guard.turns; month vs year in reunion (W2's rate); depth from his following her need-shaped turns (W3); W3's fixed prompt sentence; contact at s_ans = 0 through answers gating attention; may the need choose drafts (W3); may a long lead imbalance change her (W3); hurt discounted by his record (W2); guard constants as attachment-style temperament (W2).
