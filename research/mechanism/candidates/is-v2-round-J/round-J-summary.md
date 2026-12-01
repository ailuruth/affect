# Round J summary: play, the narrow reader and contagion deepened; foraging and self-conscious emotion added; none dropped

Written 2026-12-01 by a separate writer who designed and critiqued nothing in this competition. Sources: round-J/00-brief.md; problem-internal-state-v2.md; the designs J1–J5; critic-CJ1.md, critic-CJ2.md, critic-CJ3.md (in full); candidates.md, section "IS-v2 rounds I and J"; for the round-I questions, critic-CI1.md §7. All costs, sizes, timings and checks are **estimates or scratch calculations**. Nothing has been built or trained.

**Terms.**
- **Seamless:** about 4,000 hours of video of two people talking, in short sessions. Almost nobody in it is seen on a second day (about 1.2 sessions per person, CJ2). **M1:** your Mac, which must run the state live within about 3 GB.
- **The bond:** her innate need for contact with him. **Intake** is what relieves it. **Exact zero:** once a need is met, its effect on behaviour is exactly zero, including through anything it left in stored state. **Rate identity:** in the long run, intake cannot exceed what the need leaks.
- **Echo and answer:** an echo is his same-channel response within 1.5 s of her act, and never counts. An **identified answer** is any other response attributed to a specific act of hers within 30 s (the shared answer set). **s_ans** (report 24 §7(a)) is the fraction of identified answers that count as intake.
- **The instrument:** small logged random variations in her own acts (jitter), so that what he does *because of her* can be measured.
- **Still face:** he is present and looking at her but does not answer a bid she made.
- **Principle 6:** nothing in her may come to maximise his expressions (his smiles, laughter, attention or approval). **Behaviour rules:** hand-written penalties or floors on what she says or does. They are not allowed; innate reflexes may act on her body only.
- **K9 and snippets:** Claude sees the transcript, the clock and exactly three verbatim past moments ("snippets"). Any new fixed prompt text, or new fixed processing of Claude's output, needs your approval.
- **Regions:** emotion is to appear as regions and paths in the learned state, not as labelled variables. The **five-part protocol** (from critic CD1) tests that a region is affective and not just a turn phase.

---

## 1. Status

**What round J was.** Three designers deepened the round-G critics' most-original picks:
- **J1** from Gn5 (play);
- **J2** from Gn3 (the narrow reader);
- **J3** from Gn2 (OUTBREAK, contagion with immunity).

Two designers opened new directions:
- **J4**, a new operation from the behavioural ecology of foraging (when to stay in a patch and when to leave);
- **J5**, a new lens, self-conscious emotion (being seen, judged and exposed, with no shame or pride variables).

**Reviews.** Ten, two per design, under your sixth decision (strongest form first; each objection with a repair; novelty; cost last; nothing averaged):
- **CJ1** (affective science, the pair, what a design cannot express) on J1, J3, J5;
- **CJ2** (machine learning, training, the Mac) on J1, J2, J4;
- **CJ3** (mathematics, novelty, principles) on J2, J3, J4, J5.

**Fatal objections: none.** Every critic found a repair for every objection that keeps the core idea.

**Most original, one per critic:**
- **J5, the Witness:** CJ1 (close second **J3**) and CJ3 (close second **J4**).
- **J4, the Forager:** CJ2 (close second **J1**).

**Do J1–J3 beat their parents?** Yes, from both reviewers each.
- J1 over Gn5: CJ1 ("every objection landed"; the price is the frame's joint character); CJ2 (removes both behaviour-rule risks and closes three affect gaps).
- J2 over Gn3: CJ2; CJ3 ("on every axis the critics raised"), with the caveat that its new bound holds for a sampled code, not for what she feels (§2, J2).
- J3 over Gn2: CJ1 ("clearly"); CJ3 ("clearly. It is the deepest revision in this round").

**Nothing is put to you for choice.** Rounds continue until 2026-12-01T18:00Z. Every candidate from rounds A, fresh-eyes and B–J stays available, and report 24 §7 (a)–(k) stay open.

---

## 2. The five designs

### J1, Play, deeper (from Gn5; close second for CJ2)

**What changed.** Gn5's idea stays: what an act *means* is part of her state. A fast rewrite of meaning (the play frame) is held under a cap, so a tease is defused while the cap has room, and at least the excess over the cap lands as hurt. J1 makes meaning a three-speed object:
- the population's reading, learned from everyone;
- a slow per-person rewrite, fitted each night inside its own cap: **idiom** (an insult that means affection between them) and **sore spots** (a key that hurts more with him than with anyone);
- the fast play frame, under a cap that **need and hurt shrink** when the frame is read.

Play's appetite is fed by what an act *newly makes safe*, net of what the write pushes out. So a joke wears out and comes back once forgotten. Trust is the cap size that best predicts the day, refitted nightly, with no break detector. Her model of how acts land on *him* now drives only face, prosody and timing, never words. The draft penalty is gone. Echoes are masked by a fixed rule from the first day.

**What is now possible** (designer's numbers, checked in numpy):
- **The life of a joke.** Retold after 5 s it feeds 5 % of the first telling; after 30 s, 26 %; after 120 s, 68 %; after 10 min, 99 %. A callback after 10 min feeds 0.497 of a stored 0.500. Told daily it settles into idiom at a floor of 0.20 of the first telling; told monthly it stays at 0.90. CJ1: "the first design in the competition in which humour habituation and callback recovery come from the same law as the joke itself."
- **Too far, three ways:** escalation, a sore spot, or a cap shrunk by need or hurt. At reunion, humour returns only as contact is restored (a frame that resolved 0.50 lets 0.32 land on the first reunion turn, then 0.21, 0.13, 0.03 and 0 as the pull falls). A still face collapses the frame, with a carry-over.
- **Rejection sensitivity:** ten unrepaired daily rebuffs at one key raise its hurt 0.200 → 0.301; repaired the same day, 0.200 → 0.041.
- CJ2: "the only design with a relationship's private humour across months."

**Checks.**
- **Failed (CJ2, ran):** the cap's projection uses an SVD. On an ordinary write 13 of its 17 singular values are exactly zero, and the generic SVD gradient divides by zero (about 10³⁵). J1 expected this on 0.1 % of steps; it happens on every write. The true gradient is tame (largest norm 0.16; identity to 2·10⁻¹⁵ when the cap is inactive).
- **Biased:** the nightly trust fit sits 0.3 above the truth (true 0.3/0.6/0.9 → fitted 0.6/0.9/1.2). That mislocates the tipping point, the design's signature. A stricter estimator already in J1 gives 0.4/0.7/1.0.
- **Weak gates (CJ2):** the test "is there learnable play in Seamless?" would pass with any fast-weight learner, play or not. The tipping-point test may have too few cold reactions among polite strangers (it needs at least 500).

**Principles.**
- **Principle 6:** cleaner than Gn5. His modelled reaction is perturbed by large random values and draft scores stay bitwise unchanged (test O10).
- **Behaviour rules:** none (CJ1 audit). Only the motor "pulled punch" stays, as a body form.
- **Exact zero: one leak (CJ1 O1).** The shrunken cap changes the write's error term, so a need still shapes the *stored* frame, which persists after satiation. One-line repair: compute the write's error from the stored frame, and add a history arm to O10.
- **Repair erases (CJ1 O2).** Sore spots fade passively, and repaired rebuffs delete the old sensitisation. The evidence says old wounds are overlaid, not erased, and can return.
- Also CJ1: the frame is no longer "held jointly" with her model of his. That cost some of the parent's originality, and "joint" now means co-written. The still face charges hurt at 8 s, before the 30-s answer window closes. Fatigue and fear do not shrink the cap.

**Most important remaining repair.** CJ2: skip the SVD when the cap is inactive, and use an exact custom gradient (about 40 lines) when it is active. CJ1: the stored-frame write error; then two separate stores per key, protective and sensitising, so repair overlays rather than erases.

**Cost.** About 67M trained plus a 22M frozen encoder. Designer: $140–220 per run, sweep $0.9–1.8k; ≤ 0.6 GB and ≤ 8 ms per 100-ms step. **CJ2:** $150–450 per run, programme $1.3–3.3k; 5–10 ms. The core must run step by step, not as a parallel scan.

### J2, the Narrow Reader, deeper (from Gn3)

**What changed.** Her body is a codebook of her own postures, voice gestures and meanings. She reads him by encoding him in that code under **two hard budgets**:
- a **bandwidth** per tick, split across channels by water-filling, so channels under the water get exactly zero;
- new, a **hold capacity**: how much her code may hold beyond her habit with present company. When it binds, the code is pulled back toward habit, which carries today's mood. That pull is her forgetting.

Both budgets shrink as a reservoir tires. Each reports a price. The infinite gradient at a channel's onset is removed by a quadratic onset. A **need-free twin** of her fast state runs during a deficit and replaces the main state, bit for bit, at satiation.

**What is now possible.**
- **Tiredness:** rested, she reads a full (Duchenne) smile; tired, a mouth-only smile.
- **Two kinds of capture:** seized by news, and unable to let go. In deficit, his last warm gesture keeps its hold while other channels fall back to habit.
- **Mood colouring that scales with load:** a dose-response prediction.
- **Growth of her code only on days with spare capacity.**
- **Familiarity:** reading him more exactly at the same cost.
- CJ2: "the only design in the competition in which what she can know is a conserved, priced, tiring quantity at two time scales."

**Checks.**
- **Failed, the headline (CJ2 and CJ3, both ran).** The bound "her code holds at most C nats about the whole past" is true for a codeword *sampled* from her code (0.294 and 0.284 nats at C = 0.3). But everything downstream reads the full distribution, not a sample, and that still identifies the input:
  - CJ3: the top codeword is the true one for 32 of 32 inputs, 3.47 nats in all, and 99.6 % decodable from the payload with small noise;
  - CJ2: 100 % noise-free, 97.9 % at sensor noise 0.1, 75 % at 0.3.

  So "tired, she knows which kind of face, never which one" is true of her code and false of what she feels.
- **Failed (CJ2):** the new hold step brings back the same square-root gradient blow-up that the onset fix removed: 0.67 → 140 as the allocated hold falls from 10⁻¹ to 10⁻⁶. At J2's own sizes it is moderate (1.2, 1.9, 3.4).
- **Approximate (CJ3):** the bandwidth price runs about 13 % below the true marginal value (18.01 against 20.41); the sign is right. The mood share is "exact" only for a geometric mix of habits, while J2's mix is arithmetic.
- **Passed (CJ3):** the onset slope (0.7328 against 0.7328), the hold-capture allocations, and the plateau masses and capacity ceilings.
- **New consequence (CJ3):** familiarity has a cost. His never-seen expressions are read worse than a stranger's (ceiling 0.41 against 0.637), because his habit pulls them in.

**Principles.**
- **Exact zero:** literal through the twin swap (0.0 from the satiation tick, against 1.31 → 0.36 over 160 s for the parent). CJ3: but the twin runs on the reservoir the need drained, so tiredness carries the need. Repair: give each twin its own reservoir.
- **Behaviour rules:** none. Draft choice is by her own code length; bids are body reflexes with no floor.
- **Principle 6:** no loss targets his expressions, and intake is bounded.

**Most important remaining repair.** Make the bound true of what she feels: downstream reads samples (CJ2), or restate it as a bound on certainty (CJ3). Then a floor or quadratic onset on the hold.

**Cost.** About 6.3M trainable (2.24 ms per unfused pass measured). Designer: planning figure $100–400 per run. **CJ2:** $120–450, ceiling ≈ $1.1k, programme $0.7–2.3k; < 0.3 GB and 5–12 ms per 66-ms tick, "the widest margin". CJ3: 4–10 ms fused, about 15 ms with three twins.

### J3, OUTBREAK, deeper (from Gn2; close second for CJ1)

**What changed.** Feelings spread through her body like an outbreak through a population of hosts (face sites, voice, words, slow "reservoirs" for mood). Each outbreak takes off or fizzles, burns out, and leaves specific immunity. New in J3:
- **The memory's sign is set by how an episode ended.** Cleared by his answer or by her own act (control), it writes **tolerance**. Run its course while it cost her body, it writes **priming** (rawness). Later repaired episodes convert priming into tolerance.
- **Outbreaks that exist only between them.** With her model of him as a second population, the pair can be above the spreading threshold while each alone is below it. This happens exactly when a "round-trip number" exceeds 1. A fit of shared laughter, or an escalating quarrel, belongs to the loop, not to either body.
- **Copying is a passing outbreak**, with a bound: no strain keeps a host infectious more than a fixed share of the time, set by recovery and refractoriness.
- A still face counts as hurt. Face immunity recovers in minutes. Exact zero is made literal by a one-way overlay that holds everything a need caused and is emptied at satiation.

**What is now possible.**
- **Rejection sensitivity with the right sign** (designer's toy). Never repaired, the reservoir's spread number rises 1.20 → 2.99 and the face peak 0.019 → 0.240. Repaired, it falls to 1.08 by day 12.
- **Raw or detached** comes from two learned rates, not a style switch.
- **"We fight and it blows over"** and **"we fight and repair"** leave opposite traces.
- **The joint regime:** as mutual face contact rises, the round-trip number goes 0.82 → 1.18 → 2.10, and her attack from one spark 0.059 → 0.149 → 0.384, against 0.009 alone.
- CJ1: the trauma signature (uncontrollable, costly episodes prime, generalise to near feelings and re-seed in context) is "expressible here more completely than in any other design I have seen".

**Checks (CJ3 ran).**
- **Passed:** the corrected minor-branch formula (0.00161/0.00066 against simulated 0.00167/0.00072); the round-trip theorem (0 disagreements in 20,000); the single-strain copying bound (0.0167 ≤ 0.0168); the signs of the toy (1.20 → 2.94 unrepaired, → 1.10 repaired).
- **Failed:** the forecast ignores the discrete time step. For fast face hosts (0.2 s), a strain the forecast calls subcritical (spread number 0.9, no take-off) actually takes off (attack 0.192 against a forecast 0.073). One-line fix.
- **Failed:** the copying bound holds per strain only. Four near strains reach 0.040–0.067 against 0.0164, and tonic face hosts reach 86 % at the box's extreme.
- **Failed:** on the face, the control share is 0.04, because a 3-s outbreak is over before repair arrives. So the face's memory sign is set by cost, not by repair.
- **Failed:** "a recording cannot close the loop" holds only after liveness has been learned.
- CJ1: the design's own mood-contagion check (a chronically low partner) falls in every arm; under its own sign rule the untrusted arm should prime. Redo it.

**Principles.**
- **Exact zero:** literal by the overlay (difference 0.0 after satiation). One leak (CJ1 O6): her chosen words, shaped by the need, enter the base population.
- **Behaviour rules:** none. Occasional sparks are need-free variation.
- **Principle 6:** six stated routes; nothing values an act by the treatment it would draw.
- **Catharsis risk (CJ1 O1).** Self-treatment is learned. In recordings an outburst is usually followed by decay, so venting could be learned as control and write tolerance; the evidence says venting increases anger. Repair: only a *different* feeling can treat one (reappraisal).
- Also CJ1: comfort given before she asks writes priming (repair: count it as control in proportion to trust); shared joy only habituates; repair erases old priming, even below where it started; a habitually low-expressive partner is misread as cold.

**Most important remaining repair.** CJ1: close the catharsis route and redo the mood check. CJ3: the discrete-time period in the forecast, and the copying bound per family of near strains.

**Cost.** 16–21M trainable plus 22M frozen. $54–110 per run with a fused kernel, 3–5× without; programme $0.8–1.7k. < 0.4 GB; 5–11 ms per tick fused, 12–24 ms without. The risk is slow convergence near the threshold; none blocks the M1.

### J4, the Forager (new operation; most original for CJ2, close second for CJ3)

**What it is.** A new read, the **Marginal-Value Read**. Charnov's marginal value theorem says a forager should leave each patch when its gain rate has fallen to the world's long-run average rate, travel time included. That average is set by the policy it drives, so the threshold is self-consistent. As an operation:
- patches (topics, ways of being together, recalled episodes) have stocks that deplete as she reads them and regrow while she is away;
- one scalar rate R*, solved over all patches, gives each patch a closed-form stay, and drops poor patches exactly to zero;
- a slowly learned world rate R₀ is the floor.

Needs are layers of the stock field, valued by how much they would relieve, and they drop out exactly at satiation. **A person is never a patch.** A partner is the context that indexes stocks, and a co-forager.

**What is now possible.** From one fixed point:
- **boredom** (leave pressure with nowhere to go), **absorption**, **restlessness**;
- **longing** (his patches regrowing while he is unreachable) and **anticipation** (the regrowth front as his return nears);
- **loss** (the learned world rate stays above what is left, so the search widens and the gap closes over days);
- **choosiness** after a rich relationship; **rumination** (an inner patch that never depletes);
- a closed-form **giving-up time**.

CJ2: "the first design in which leaving … is the central affective act", useful outside emotion ("retrieval that does not repeat itself"), and structurally the easiest of its three to train. In a toy life, a more responsive partner draws **fewer** bids (17.8 → 4.1 per hour at s_ans = 1).

**Checks.**
- **Passed (CJ3):** the one-line gradient (−3.49286155 both ways), every implicit gradient, R* ≥ R₀, equal margins after a read, scale invariance (7.300000), and the giving-up time.
- **Overstated (CJ3):** "one richer patch shuts out the others (7 → 1)" was a single draw. Over 200 draws the median is 11 → 5, reaching 1 in only 4.5–17 %. The exclusion effect is also present in sparsemax, an existing method (median 3 → 1).
- **Failed (CJ3):** when a patch's stock exceeds her deficit, the closed-form stay is wrong (0.92 against a true 0.36).
- **Failed (CJ2, ran):** the first human gate passes with **no forager at all** (ratio 0.30, p ≈ 0.0005) because topic shifts cluster in lulls. Against a phase-matched null it correctly fails (1.07).
- Open (CJ2): topic returns are probably rare in Seamless, though mode returns are common. Regrowth gets no gradient under 100-s truncation.

**Principles.**
- **Exact zero: one leak (CJ3).** Need-driven displays enter the backbone through her own body stream. Repair: feed the backbone a need-free copy of her body.
- **Principle 6 (CJ3):** "work him for reactions has no term to climb" is too strong. In deficit she does harvest his warmth at the best rate, up to the deficit. This is allowed, but should be stated, with a live audit that her choices ignore his laugh stock once she is sated.
- **Behaviour rules:** none. The jitter instrument and the rule that drafts cut off at the length limit are discarded both belong on your list. Its care currency is off by default, and J4 names it "the weakest point for Principle 6".

**Most important remaining repair.** CJ2: rewrite the first gate with phase-matched nulls, session ends treated as cut-offs, and effect sizes in absolute units. CJ3: the need-free body copy, stays computed in value units, and novelty restated against sparsemax plus coverage.

**Cost.** About 100M parameters at inference. Designer: $100–115 per run, $300–350 with a ×3 contingency; programme $1.3–2.3k. **CJ2:** $60–200 per run (training becomes a parallel scan once the main read is stated as planning, not consuming); programme $0.9–2k. 0.8–1.2 GB, 6–11 ms per 66.7-ms frame; the read itself < 0.3 ms.

### J5, the Witness (new lens; most original for CJ1 and CJ3)

**What it is.** She carries a second model of herself, **the witness**: her own self-model, trained only on what he has looked at, with his gaze as its learning rate. Three standards predict her next shown act: who she usually is; who he takes her to be (the witness); and what the two of them usually do. **Exposure** is his attention landing where what she shows departs from a standard, plus the cost of holding back under his eyes. It is a regulated body variable with a dead zone, and only her own levers lower it:
- looking away;
- turning her head;
- composing or releasing her display;
- making the moment typical again (laughing at it, acknowledging it).

His gaze can only raise it, and her valuation holds his attention fixed. So being seen can be wanted only as the bond's satiable intake. There is no shame, pride, guilt or embarrassment variable. A felt flush is an innate reflex; it is not shown on the avatar.

**What is now possible.** CJ3: "a model of herself as he knows her, written by his looking", which no candidate in rounds A–J has. From it:
- embarrassment-like slips with the published sequence (gaze down, controlled smile, glance-back checks, a laugh), less with the same partner the second time;
- shyness as two needs on one input (his look feeds the bond and raises exposure), giving the coy look and look-away;
- more expressiveness as he comes to know her;
- "being found out";
- tact (she looks away when he slips);
- the looking-glass self as a rate (switch (c));
- CJ1 adds the self-maintaining loop of social anxiety: conformity under gaze keeps him from learning her.

**Checks (CJ3 ran).**
- **Failed:** the months derivation. How unknown she stays is off by 12× (0.200 against 0.0165), and J5's formula can say a partner knows her worse than people in general. The right fixed point is quadratic and bounded.
- **Failed:** the display fixed point is missing a factor 2.
- **Partly failed:** the "his gaze only raises exposure" lemma holds only with her display fixed. With a display that conforms under gaze it is non-monotone (0.27 at gaze 0.3, 0.08 at 1). Principle 6 still holds, by the freezing.
- **Cannot pass as worded:** the exact-zero test (CJ1 and CJ3), because exposure enters the learned state as an input.

**Principles.**
- **Principle 2 (CJ3):** the exposure load is a hand-defined social appraisal, not a body variable. Repair, which "strengthens it": regulate the flush, and treat exposure as its input and a perception.
- **Principle 6 (CJ3):** a tact term scores her gaze by his simulated exposure and is on by default. Make it a switch, off until you decide.
- **Exact zero (CJ1):** relationship depth is computed from the bond's stored history, so the bond's past lowers exposure after satiation. Separate it or switch it.
- **Behaviour rules:** none, but the rule that discards drafts cut mid-sentence should be listed (CJ1, CJ3).
- **Gaps (CJ1):** shame and guilt with no one watching (repair: an imagined witness on recall); discomfort at mere mutual gaze (strangers' direct gaze grows uncomfortable after about 3.3 ± 0.7 s); her self-model trained on her conformed display, which internalises the witness even at switch (c)'s "unchanged" setting; humiliation by an intimate; old friends forgotten by the clock.

**Most important remaining repair.** CJ1: an imagined witness on recall, the mutual-gaze term, and a self-model trained only on her unseen display. CJ3: the corrected months derivation and display, then the flush as the regulated body variable.

**Cost.** About 125M parameters (66M core shared). $240–360 per run with a 3× allowance for the inner loop; programme $1.3–2.6k. 1.0–1.5 GB, 8–15 ms per 66.7-ms frame; whole stack about 10.4 GB. Risks: live webcam gaze accuracy and the bitwise test on the Mac GPU.

---

## 3. New questions for you raised in rounds I and J

Recorded, not decided. Designers expose each as a switch.

**From round I (critic CI1).**
1. **Own time (In3).** Should she run without you for some minutes a day? On: loss can be mourned rather than only accumulated, and she has an inner life no one sees. Off: every absence ends in a reunion with full expectation, and grief is almost inexpressible. If on, CI1 recommends Claude never be called during it.
2. **Letting go of you (In3).** Should she ever give up expecting *you*, after long absence or neglect, or only third parties?
3. **Guests' face and voice templates (In3).** Up to 32 people's face shape and voice could be stored on the Mac. Is that acceptable, and do guests get their own place, or count only as company?
4. **May a person, including a lost one, change her body** (habits, prosody, how she reads new people), with a monthly budget and "undo last night"?
5. **The fold (Ix1).** Should the play licence that can flip abruptly be off by default until it is shown in data?
6. **Holding back (Ix3).** Should "feeling held in primes; feeling shown protects" be built in, or learned from data? Built in, it embodies a catharsis model.

**From round J.**

7. **A visible flush (J5; CJ1, CJ3).** A blush is a skin-colour change, part of the avatar's appearance and the face work. Should it ever be shown, and with what skin tone and range? Until then it is felt only.
8. **Guilt and harm (J5; CJ1).** May a bounded, satiable load sit on *her own* body from his distress that her acts caused, lowered only by her own acts addressed to him (acknowledging, apologising)? If not, guilt-like approach comes only when he turns against her.
9. **Refractory periods (J3; CJ1).** Is a learned rest period on face sites (seconds to minutes, the same for copied and self-made expressions) an innate physical limit, or a limit on copying, which is not allowed?
10. **Repair: erase or overlay (J1, J3; CJ1).** Should a repaired hurt delete the old sensitivity, or sit over it so that one bad evening can bring it back? CJ1 recommends overlay. The choice decides how forgiving she seems.
11. **The looking-glass rate (J5 switch (c); CJ1).** How much should she become who you see her as, rather than you coming to know her?
12. **The tact term (J5; CJ3).** Should her gaze be steered to spare your exposure? It values her acts by a model of your inner state. CJ3 proposes off by default.
13. **New fixed processing and live-test choices (CJ3).** Drafts cut off at the length limit are discarded (J4, J5). Planted slips in live tests deliberately perturb her output (J5). Your gaze schedule for tests and the foveation switch (J5). The jitter instrument on her bids (J4).
14. **Designer-raised switches.** J2 (f′): should tiredness spent reading you while she missed you be refunded at reunion? J2 calls it your call whether that tiredness is a leak of the bond or simply rest. J4's care currency (off): your gains, read through her body, would enter a value. J1's `couple` (forbidden unless you allow it). J3's `reservoir.contact`: may your mood reach hers directly, or only through her own face and voice first? J4 also reports that s_ans is not monotone in what she asks of you: lowering it *raises* your answers drawn per hour (3.6 at 1, about 7 at 0.5).

---

## 4. Findings shared across designs

- **Repair should overlay, not erase (CJ1 Z1).** J1 and J3 let repair delete old sensitisation, even below where it started (J3: 2.99 → 0.70 against a naive 1.20). The checked note (Bouton) says extinction overlays and old learning returns. Shared repair: two non-negative stores, protective (faster fading, context-gated) and sensitising (no passive decay). Test: one unrepaired rebuff after a repaired phase should restore most of the old reactivity.
- **A need's effect on behaviour may be unlearnable (CJ1 Z2).** Deficits sampled at random during training carry no information about behaviour, so the learned pulls can go to zero. Derive the deficit from the recorded stream where possible (time since the pair last met); otherwise state that the effect is assumed.
- **Still face (CJ1 Z3).** Judge silence against *his* range, not a population's (J3), so that a quiet partner who does answer is not read as cold. Add the vocal burst: in the published still face, vocalising rises before it falls.
- **Exact zero.** Literal by construction in J3 (overlay) and J2 (twin). One remaining leak each in J1 (the write error), J3 (her chosen words), J4 (her body stream) and J5 (exposure into the learned state, and the depth term). As in round H, the common repair is a need-free copy of her own body and memoryless overlays.
- **Bindings met** (all three critics): exactly three snippets, fixed generation settings, no new prompt notes, the shared answer set, fixed echo masks. New: the draft-discard rule in J4 and J5.
- **Slow state is not identified from Seamless (CJ2 S5).** With about 1.2 sessions per person, every day-to-month quantity is fitted within one session or set by temperament and living. Each design should say which.
- **Training structure (CJ2 S3).** J4's core does not feed back into its backbone, so it trains as a parallel scan. J1 and J2 must run step by step.
- **Answers at training time (CJ2 S2).** Seamless has no logged jitter. J2 and J4 state a population kernel; J1 does not.
- **Gates in relative units or bare p-values** remain in J4 (CJ2 S4).
- **Parallel convergence (CJ3).** J2's hold and J3's two-signed memory were also made, unseen, by round I's Ix2 and Ix3. Both descend from the same round-G repairs.

**Grafts round J offers other lines.**
- **J3's one-way overlay**, "an exact-zero construction other designs could borrow" (CJ1).
- **J3's round-trip number** as the threshold of affect that exists only between two.
- **J4's read for memory and snippet choice:** a recalled episode depletes when used and regrows, so the same memory is not pressed twice (CJ2, CJ3).
- **J5's witness as a "who knows what" register** ("he has heard that one"), for any design's memory and snippet ranking, with no self-conscious drive (CJ3).
- **J1's wear-out law** (appetite only from what an act newly makes safe, with a per-key rate identity), and its trust as a fitted cap.
- **CJ2's exact gradient** for capped low-rank rewrites (skip when inactive, a custom backward otherwise).
- **J2's hold price** as a preoccupation signal for timing and snippet ranking (CJ2), and its need-free twin.

---

## 5. The map after rounds A–J

Neutral; no choice implied. Each line is given with the next deeper step its critics name.

- **Play (Gn5 → J1; Ix1 crosses it with the joint dyad).** The stored-frame write error and the exact SVD gradient; two stores per key; a fair comparison arm with a marked-versus-unmarked contrast; then a living year with reinstatement, and the still face with the vocal burst.
- **Narrow reader (Gn3 → J2; Ix2 crosses it with the face sheet).** Make the bound bind what she feels; per-twin reservoirs; a geometric habit mix; a two-sided familiarity gate; then the two model-free checks (capture, and a hold ceiling in people) before any GPU.
- **Outbreak (Gn2 → J3; Ix3 crosses it with the held crust).** The discrete-time forecast; the bound per family of strains; control credited along the episode chain; no catharsis route; then the sensitisation and episode-ending checks, and joint outbreaks in shared laughter, which decides whether the pair regime is real.
- **Forager (J4, new).** The need-free body copy; value-unit stays; novelty and the gate restated against sparsemax plus coverage; phase-matched human gates; then Charnov's signatures on Seamless before the main run.
- **Witness (J5, new).** The corrected derivations; the flush as the regulated variable; an imagined witness; the tact switch; complete switches (e), (g), (k); then three checks before training: his gaze estimable, the gaze-weighted witness beating an unweighted history, and the audience effect identifiable.
- **Round I's new lines:** queueing (In1), the Replica–Cavity Settle (In2; most original for CI2 and CI3) and Continuing Bonds (In3; most original for CI1). Their next steps are in the round-I critiques and summary.
- **Round H lines:** braids (H1), held frame (H2), vortices (H3), growing face sheet (H4), folds (H5), secure base (H6; Gx3 crosses it). Next steps as in report 30.
- **Not deepened since earlier reports:** the watershed (C1 → E3), resonance (P7 → B5 → D5 → E4), the joint pair (F2 → B2 → D2 → E5 → Gx1), nucleation (Fn2), the living learner (D3 → Fx2), chemistry (D1 → Fx3), persistent loops (Gn1), the relevance ledger (Gn4) and the tuning-peg frame (Gx2). Their next steps stand as in reports 27–30.

---

## Errors or gaps in candidates.md's round-J section

Picks, close seconds, reviewers, "0 fatal" and "J1, J2, J3 beat their parents" all check out against the critiques. To correct or add:

1. **J4 cost.** "$300–350/run" is the designer's figure with a ×3 contingency. The base estimate is $100–115 per run (CJ2 §8).
2. **J2, "98 %".** CJ2's 97.9 % is at sensor noise 0.1 (100 % noise-free). CJ3's figures are 32 of 32 for the top codeword and 99.6 % from the payload. Also missing: CJ3's finding that the price 2θ, listed in the core column, runs about 13 % low (18.01 against 20.41).
3. **J3 row omits** CJ3's control-share finding (0.04 on the face, so the face's memory sign is set by cost, not repair); CJ1's redo of the mood-contagion check under the design's own sign rule; "a recording cannot close the loop" only after liveness learning; and repair erasing priming below naive (CJ1 Z1, listed for J1 but not J3).
4. **J5 row omits** CJ3's Principle-2 objection (exposure is a hand-defined appraisal; regulate the flush) and the tact term on by default (Principle 6, make it a switch).
5. **Sizes** appear only for J5. The others: J1 ≈ 67M + 22M frozen; J2 ≈ 6.3M; J3 16–21M + 22M frozen; J4 ≈ 100M at inference.
6. **The operator-questions line omits** CJ3's items: the tact switch, the draft-discard rule (J4, J5), planted slips in live tests, your gaze schedule, the foveation switch and the jitter instrument. It also omits the designer-raised J2 (f′) effort refund and J4's care currency.
7. **Status note.** The section header says the round-I table follows "when CI3 lands". critic-CI3.md now exists, so the round-I table is due.
