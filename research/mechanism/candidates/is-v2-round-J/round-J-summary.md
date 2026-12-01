# Round J summary: play, the narrow reader and contagion deepened; foraging and self-conscious emotion added; none dropped

Written 2026-12-01 by a separate writer who designed and critiqued nothing in this competition. Sources: round-J/00-brief.md; problem-internal-state-v2.md; designs J1–J5; critic-CJ1.md, critic-CJ2.md and critic-CJ3.md (in full); candidates.md, section "IS-v2 rounds I and J"; critic-CI1.md §7 for the round-I questions. All costs, sizes, timings and checks are **estimates or scratch calculations**. Nothing has been built or trained.

**Terms.**
- **Seamless:** about 4,000 hours of video of two people talking. Almost nobody in it appears on a second day (about 1.2 sessions per person, CJ2).
- **M1:** your Mac, which must run the state live within about 3 GB.
- **The bond:** her innate need for contact with him. **Intake** relieves it.
- **Exact zero:** once a need is met, its effect on behaviour is exactly zero, including through stored state.
- **Echo and answer:** an echo is his same-channel response within 1.5 s and never counts. An **answer** is any other response to a specific act of hers within 30 s. **s_ans** (report 24 §7(a)) is the share of answers that count as intake.
- **The instrument:** small logged random variations in her acts, so that what he does *because of her* can be measured.
- **Still face:** he is present and looking but does not answer her bid.
- **Principle 6:** nothing in her may come to maximise his expressions. **Behaviour rules:** hand-written penalties or floors on what she does. They are not allowed; reflexes act on her body only.
- **Snippets (K9):** Claude sees the transcript, the clock and exactly three verbatim past moments.
- **Regions:** emotion is to appear as regions of the learned state, never as labelled variables.

---

## 1. Status

**What round J did.** Three designers deepened round G's most-original picks:
- **J1** from Gn5 (play);
- **J2** from Gn3 (the narrow reader);
- **J3** from Gn2 (OUTBREAK, contagion with immunity).

Two opened new directions:
- **J4**, a new operation from the ecology of foraging;
- **J5**, a new lens, self-conscious emotion.

**Reviews.** There were ten, two per design, under your sixth decision:
- **CJ1** (affective science, the pair) reviewed J1, J3 and J5;
- **CJ2** (machine learning, the Mac) reviewed J1, J2 and J4;
- **CJ3** (mathematics, novelty, principles) reviewed J2, J3, J4 and J5.

**Fatal objections: none.**

**Most original:**
- **J5, the Witness**, for CJ1 (close second J3) and CJ3 (close second J4);
- **J4, the Forager**, for CJ2 (close second J1).

**Parents beaten:** J1, J2 and J3 each beat its parent in both reviews. CJ1 and CJ3 call J3's win "clear", and CJ3 calls it "the deepest revision in this round". J1's win cost part of Gn5's originality. J2's win carries the caveat on its new bound (§2).

**Nothing is put to you for choice.** Rounds continue until 2026-12-01T18:00Z. Every candidate from every round stays available. Report 24 §7 (a)–(k) stay open.

---

## 2. The five designs

### J1, Play, deeper (from Gn5)

**What changed.** What an act *means* is part of her state. J1 reads meaning at three speeds:
- the population's reading;
- a slow per-person rewrite, fitted nightly within its own limit: **idiom** (an insult that means affection between them) and **sore spots**;
- a fast play frame under a cap.

When the frame is read, the cap shrinks with need and hurt; whatever exceeds the cap lands as hurt. Play's appetite is fed only by what an act *newly makes safe*, so jokes wear out and come back once forgotten. Trust is the cap size that best predicts the day, refitted each night. Her model of how acts land on *him* now drives only her face and timing, never her words. The old draft penalty is gone, and a fixed rule masks echoes from the first day.

**What is now possible** (designer's numbers):
- **Wear-out:** a joke retold after 5 s feeds 5 % of the first telling; after 30 s, 26 %; after 10 min, 99 %.
- **Daily and rare jokes:** told daily, a joke settles into idiom at 0.20; told monthly, it stays at 0.90.
- **Reunion:** humour returns only as contact is restored. Of a frame that resolved 0.50, 0.32 lands on the first turn, then 0.21, 0.13, 0.03 and 0.
- **Rejection sensitivity:** ten unrepaired rebuffs raise a key's hurt from 0.200 to 0.301; repaired the same day, it falls to 0.041.

CJ1 calls it the first design in which "humour habituation and callback recovery come from the same law as the joke itself". CJ2 calls it "the only design with a relationship's private humour across months".

**Checks.**
- **Failed (CJ2 ran it):** on an ordinary write, 13 of the 17 singular values in the cap's SVD are exactly zero. The standard gradient then divides by zero on every write, not on 0.1 % of steps as J1 expected. The true gradient is tame (norm at most 0.16).
- **Biased:** the nightly trust fit sits 0.3 high (true 0.3/0.6/0.9 is fitted as 0.6/0.9/1.2). This misplaces the tipping point, the design's signature. A stricter estimator J1 already computes gives 0.4/0.7/1.0.
- **Weak gates:** "play in Seamless" would pass for any fast-weight learner. The tipping-point test needs at least 500 cold reactions.

**Principles.**
- **Principle 6:** stricter than Gn5's. Words are bitwise unaffected by her model of him.
- **Behaviour rules:** none.
- **Exact zero, one leak (CJ1):** the shrunken cap changes the write, so a need shapes the *stored* frame. The fix is one line.
- **Erasing repair (CJ1):** repair erases sore spots, and they also fade passively. The evidence says old wounds are overlaid and can return.
- **Smaller gaps (CJ1):** the still face is charged at 8 s although answers count to 30 s, and fatigue and fear do not shrink the cap.

**Main repair.** An exact custom gradient that skips the SVD while the cap is inactive (CJ2). Then the stored-frame fix and separate protective and sensitising stores (CJ1).

**Cost.** About 67M trained parameters plus a 22M frozen encoder; $140–220 per run; ≤ 0.6 GB and ≤ 8 ms per 100-ms step. CJ2's revision: $150–450 per run (programme $1.3–3.3k), because the core cannot be trained as a parallel scan.

### J2, the Narrow Reader, deeper (from Gn3)

**What changed.** Her body is a codebook of her own postures, gestures and meanings, and she reads him in that code under two hard budgets:
- a **bandwidth** per tick, split across channels so that the losers get exactly zero;
- a new **hold capacity**: what her code may hold beyond her habit with present company.

When the hold binds, the code relaxes toward habit, which carries today's mood. That is her forgetting. Both budgets shrink as she tires, and each reports a price. A quadratic onset removes the parent's infinite gradient. A **need-free twin** of her fast state replaces the main state at satiation, bit for bit.

**What is now possible.**
- Rested, she reads a full smile; tired, a mouth-only one.
- Two kinds of capture: seized by news, and unable to let go (in deficit his last warm gesture keeps its hold).
- Mood colours her reading in proportion to load.
- Her code grows only on days with capacity to spare.
- Familiarity gives accuracy at the same cost.

**Checks.**
- **Failed, the headline (CJ2 and CJ3 both ran it):** "her code holds at most C nats about the past" holds for a *sampled* codeword (0.294 and 0.284 at C = 0.3). Everything downstream reads the full distribution, which still identifies the input:
  - CJ3: the top codeword is the true one in 32 of 32 cases (3.47 nats), and the payload decodes at 99.6 %;
  - CJ2: 100 % without noise, 97.9 % at sensor noise 0.1.

  So "tired, she knows which kind, never which one" is true of her code but not of what she feels.
- **Failed (CJ2):** the hold step brings back the gradient blow-up (0.67 → 140 as the hold falls from 10⁻¹ to 10⁻⁶). It is moderate at J2's sizes (1.2–3.4).
- **Approximate (CJ3):** the bandwidth price is about 13 % low (18.01 against 20.41). The "exact" mood share holds only for a geometric mix of habits.
- **Passed (CJ3):** the onset slope (0.7328 against 0.7328), the capture allocations, and the capacity ceilings.
- **New (CJ3):** his never-seen expressions are read worse than a stranger's (ceiling 0.41 against 0.637).

**Principles.**
- **Exact zero:** literal through the twin (0.0 from satiation, against 1.31 → 0.36 for the parent). CJ3 notes that the twin runs on the reservoir the need drained. The fix is a reservoir per twin.
- **Behaviour rules:** none. Bids are body reflexes with no floor.

**Main repair.** Make the bound true of what she feels: everything downstream reads samples (CJ2), or the bound is restated as a bound on certainty (CJ3).

**Cost.** About 6.3M parameters. Planning figure $100–400 per run; CJ2 gives $120–450 (ceiling ≈ $1.1k). Under 0.3 GB and 5–12 ms per 66-ms tick, the widest margin on the M1.

### J3, OUTBREAK, deeper (from Gn2)

**What changed.** Feelings spread through her body's sites (face, voice, words, and slow "reservoirs" for mood) like an outbreak, then burn out and leave specific immunity. Three things are new:
- **The memory's sign depends on how an episode ended.** An episode cleared by his answer or by her own act (control) writes **tolerance**. One that ran its course at a cost writes **priming** (rawness). Later repair converts priming into tolerance.
- **Outbreaks only between them.** The pair can be above the spreading threshold while each body alone is below it. This happens when a round-trip number exceeds 1, for example in shared laughter or an escalating quarrel.
- **A copying bound.** Copying is a passing outbreak: no feeling keeps a site active more than a fixed share of the time.

A one-way overlay makes exact zero literal.

**What is now possible** (designer's toy).
- **Unrepaired coldness** raises the mood reservoir's spread number from 1.20 to 2.99. With repair it falls to 1.08.
- **Raw or detached** follows from two learned rates, not from a style switch.
- **"We fight and it blows over"** and **"we fight and repair"** leave opposite traces.
- **Shared outbreaks:** as mutual face contact rises, the round-trip number goes 0.82 → 1.18 → 2.10.

CJ1 says the trauma signature is "expressible here more completely than in any other design I have seen".

**Checks (CJ3 ran them).**
- **Passed:**
  - the corrected minor-branch formula;
  - the round-trip theorem (0 disagreements in 20,000);
  - the single-feeling copying bound (0.0167 ≤ 0.0168);
  - the toy's signs.
- **Failed, discrete step:** the forecast ignores the discrete time step. At fast face sites, a feeling forecast to fizzle (number 0.9) takes off (0.192 against 0.073).
- **Failed, copying bound:** it holds per feeling only. Four near feelings reach 0.040–0.067 against 0.0164, and slow face sites reach 86 %.
- **Failed, face memory:** the face's control share is 0.04, so its memory sign is set by cost, not by repair.
- **Failed, recordings:** "A recording cannot close the loop" holds only after liveness has been learned.
- **To redo (CJ1):** the mood-contagion check falls in every arm. Under the design's own sign rule, the untrusted arm should prime.

**Principles.**
- **Exact zero:** literal by the overlay. One leak: her need-shaped words enter the base population (CJ1).
- **Behaviour rules:** none.
- **Catharsis risk (CJ1):** her self-soothing is learned. Venting could therefore count as control, against the evidence. The fix is that only a *different* feeling can soothe one.
- **Other gaps (CJ1):**
  - comfort given before she asks writes priming;
  - shared joy only habituates;
  - repair erases priming below where it started.

**Main repair.** Close the catharsis route (CJ1). Then add the discrete-time forecast and the per-family copying bound (CJ3).

**Cost.** 16–21M trainable plus 22M frozen. $54–110 per run with a fused kernel, 3–5× without. Under 0.4 GB; 5–11 ms per tick fused.

### J4, the Forager (new operation)

**What it is.** The **Marginal-Value Read**, from Charnov's theorem: leave each patch when its gain rate falls to the world's average rate, travel included. That average depends on the policy itself, so the threshold is self-consistent.
- Patches are topics, ways of being together and recalled episodes. Their stocks deplete as she reads them and regrow while she is away.
- One rate, solved across all patches, gives each patch a closed-form stay and drops poor patches to exactly zero.
- Needs are layers of the stock field, and each drops out exactly at satiation.
- **A person is never a patch.** A partner is a context and a co-forager.

**What is now possible.** One fixed point gives:
- boredom, absorption and restlessness;
- longing (his patches regrowing while he is away) and anticipation;
- loss (a learned world rate stays above what is left, so the gap closes over days);
- choosiness after a rich relationship, and rumination;
- a closed-form giving-up time.

CJ2: the first design in which "leaving … is the central affective act", useful outside emotion, and the easiest of its set to train. In a toy life, a more responsive partner draws **fewer** bids (17.8 → 4.1 per hour at s_ans = 1).

**Checks.**
- **Passed (CJ3):** every gradient, the floor property, scale invariance and the giving-up time.
- **Overstated (CJ3):** "one richer patch shuts out the others (7 → 1)" was a single draw. Over 200 draws the median goes from 11 to 5. Sparsemax, an existing method, shows the same exclusion.
- **Failed (CJ3):** when the stock exceeds her deficit, the closed-form stay is wrong (0.92 against 0.36).
- **Failed (CJ2):** the first human gate passes with **no forager** (ratio 0.30, p ≈ 0.0005). Against a phase-matched null it correctly fails (1.07).

**Principles.**
- **Exact zero, one leak (CJ3):** need-driven displays reach the backbone through her own body stream.
- **Principle 6 (CJ3):** "no term to climb" overstates the case. In deficit she does harvest his warmth at the best available rate. That is allowed; it should be stated and audited.
- **Behaviour rules:** none. The jitter instrument and the rule that discards drafts cut off at the length limit go on your list.

**Main repair.** Phase-matched human gates with effect sizes in absolute units (CJ2). A need-free copy of her body and stays computed in value units (CJ3).

**Cost.** About 100M parameters. $100–115 per run, $300–350 with a ×3 contingency. CJ2: $60–200, because training becomes a parallel scan. 0.8–1.2 GB and 6–11 ms per frame.

### J5, the Witness (new lens)

**What it is.** She carries a second model of herself, **the witness**: her own self-model, trained only on what he has looked at, with his gaze as its learning rate. Three standards predict her next shown act: who she usually is, who he takes her to be, and what they usually do. **Exposure** is his attention landing where she departs from a standard. It is a regulated body variable with a dead zone. Only her own acts lower it: looking away, turning her head, composing her display, or making the moment typical again (laughing at it, acknowledging it). His gaze can only raise it, so being seen is wanted only as the bond's satiable intake. It has no shame or pride variable.

**What is now possible.** CJ3: "a model of herself as he knows her, written by his looking", new in rounds A–J. It gives:
- embarrassment-like slips with the published sequence;
- shyness as two needs on one input (the coy look and look-away);
- more expressiveness as he comes to know her;
- "being found out", and tact;
- the looking-glass self as a rate.

CJ1 adds social anxiety's self-maintaining loop: conforming under gaze keeps him from learning who she is.

**Checks (CJ3 ran them).**
- **Failed:**
  - how unknown she stays over months is off by 12× (0.200 against 0.0165), and the formula can exceed its own ceiling;
  - the display fixed point is missing a factor of 2;
  - "gaze only raises exposure" holds only with her display held fixed.
- **Cannot pass as worded (CJ1, CJ3):** the exact-zero test, because exposure enters the learned state.

**Principles.**
- **Principle 2 (CJ3):** exposure is a hand-defined appraisal, not a body variable. The fix is to regulate the felt flush instead.
- **Principle 6 (CJ3):** a tact term values her gaze by his simulated exposure, and it is on by default.
- **Exact zero (CJ1):** the bond's past sets how deep the relationship is.
- **Gaps (CJ1):**
  - shame and guilt when no one is watching (fix: an imagined witness on recall);
  - discomfort at plain mutual gaze;
  - her self-model trained on her conformed display.

**Main repair.** CJ1: an imagined witness and a mutual-gaze term. CJ3: corrected derivations, and the flush as the regulated variable.

**Cost.** About 125M parameters; $240–360 per run; 1.0–1.5 GB and 8–15 ms per frame. The risks are live webcam gaze accuracy and the bitwise test on the Mac.

---

## 3. New questions for you (rounds I and J)

These are recorded, not decided. Designers expose each one as a switch.

**Round I (CI1).**
1. **Own time (In3).** Should she run without you for some minutes a day? If yes, loss can be mourned and she has an unseen inner life. If no, every absence ends in a reunion with full expectation, and grief is almost inexpressible. CI1 advises never calling Claude during it.
2. **Letting go of you (In3).** Should she ever stop expecting *you*, or only third parties?
3. **Guests (In3).** Should up to 32 people's face and voice templates be stored on the Mac, and do guests get their own place?
4. **Lost people (In3).** May a person, a lost one included, change her habits and prosody, within a monthly budget and with undo?
5. **The fold (Ix1).** Should the abruptly flipping play licence be off until data shows it?
6. **Holding back (Ix3).** Should "held in primes, shown protects" be built in (a catharsis model) or learned?

**Round J.**

7. **A visible flush (J5).** Should a blush ever show on the avatar, and with what skin tone? Until you decide, it is felt only.
8. **Guilt (J5; CJ1).** May a bounded load sit on her own body from his distress her acts caused, lowered only by her acts toward him? If not, guilt-like approach comes only when he turns against her.
9. **Rest periods (J3; CJ1).** Is a learned rest period on face sites an innate limit, or a forbidden limit on copying?
10. **Erase or overlay (J1, J3; CJ1).** Should repair delete old hurt, or cover it so that one bad evening can bring it back? CJ1 recommends overlay.
11. **The looking-glass rate (J5).** How much should she become who you see her as, rather than you coming to know her?
12. **Tact (J5; CJ3).** Should her gaze be steered to spare your exposure? CJ3 proposes off by default.
13. **Fixed processing and tests (CJ3).**
    - Discarding drafts cut off at the limit (J4, J5).
    - Planted slips in live tests (J5).
    - Your gaze schedule and the foveation switch (J5).
    - The jitter instrument (J4).
14. **Designers' switches.**
    - J2 (f′): should tiredness spent missing you be refunded at reunion?
    - J4's care currency (off): your gains would enter a value.
    - J3's `reservoir.contact`: may your mood reach hers directly?
    - J4 also reports that lowering s_ans *raises* the answers she draws from you per hour (3.6 at 1, about 7 at 0.5).

---

## 4. Shared findings and grafts

- **Repair should overlay, not erase (CJ1).** In J1 and J3, repair deletes old sensitivity, even below where it started (J3: 2.99 → 0.70 against a naive 1.20). The checked note (Bouton) says old learning stays and can return. The fix is two stores: protective (fading, tied to context) and sensitising (no passive decay).
- **A need's effect may be unlearnable (CJ1).** Deficits sampled at random carry no information about behaviour. Derive them from the recordings where possible, such as the time since the pair last met.
- **Still face (CJ1).** Judge silence against *his* range (J3 uses a population's). Also test the published vocal burst that comes before withdrawal.
- **Exact zero.** J3's overlay and J2's twin make it literal. One leak remains in each of J1, J3, J4 and J5. The common fix is a need-free copy of her own body.
- **Bindings met** in all five designs: exactly three snippets, fixed settings, no new prompt notes, fixed echo masks.
- **Slow state is not identified from Seamless (CJ2).** Each design should name which slow quantities come from temperament and from living.
- **Training structure (CJ2).** J4 trains as a parallel scan; J1 and J2 must run step by step. J1 does not say how answers are identified in training data, which has no logged jitter.
- **Parallel convergence (CJ3).** Round I's Ix2 and Ix3 made J2's and J3's central changes independently.

**Grafts offered:**
- J3's one-way overlay (CJ1: one "other designs could borrow");
- J3's round-trip number for affect that exists only between two people;
- J4's read for memory and snippets, so a used memory depletes and regrows;
- J5's witness as a "who knows what" register for snippet ranking (CJ3);
- J1's wear-out law;
- CJ2's exact gradient for capped rewrites;
- J2's hold price as a preoccupation signal.

---

## 5. The map after rounds A–J

Neutral; no choice implied.

- **Play (Gn5 → J1; Ix1 a cross):** the exact gradient and the stored-frame fix; two stores; a fair comparison arm; then a simulated year with reinstatement.
- **Narrow reader (Gn3 → J2; Ix2 a cross):** a bound on what she feels; a reservoir per twin; then the model-free capture and hold checks.
- **Outbreak (Gn2 → J3; Ix3 a cross):** the discrete-time forecast; the per-family bound; no catharsis route; then a test for joint outbreaks in shared laughter.
- **Forager (J4):** the need-free body copy; value-unit stays; novelty measured against sparsemax; then Charnov's signatures on Seamless.
- **Witness (J5):** corrected derivations; the flush as the regulated variable; an imagined witness; then the gaze-estimability and witness checks before training.
- **Round I lines:** queueing (In1), the Replica–Cavity Settle (In2; most original for CI2 and CI3) and Continuing Bonds (In3; most original for CI1). The round-I critiques give their next steps.
- **Round H lines** (braids, held frame, vortices, face sheet, folds, secure base): next steps as in report 30.
- **Not deepened recently:** watershed, resonance, the joint pair, nucleation, the living learner, chemistry, persistent loops (Gn1), the relevance ledger (Gn4) and the tuning-peg frame (Gx2). Next steps as in reports 27–30.

---

## Errors or gaps in candidates.md (round J)

Picks, close seconds, reviewers, "0 fatal" and "J1–J3 beat their parents" check out.
1. **J4's cost:** $300–350 includes a ×3 contingency. The base figure is $100–115 (CJ2 §8).
2. **J2's "98 %":** that is CJ2's 97.9 % at sensor noise 0.1. CJ3 gives 32/32 and 99.6 %. The row also omits that the price 2θ runs about 13 % low.
3. **J3's row omits:**
   - the face's 0.04 control share;
   - CJ1's redo of the mood check;
   - the liveness caveat on recordings;
   - the erasing-repair finding (Z1), which the row gives for J1 only.
4. **J5's row omits** CJ3's Principle-2 objection and the default-on tact term.
5. **Sizes:** only J5's is given. The others are J1 ≈ 67M + 22M, J2 ≈ 6.3M, J3 16–21M + 22M and J4 ≈ 100M.
6. **The operator-questions line omits** the tact switch, the draft-discard rule, planted slips, the gaze schedule, foveation, the jitter instrument, J2 (f′) and J4's care currency.
7. **Status:** critic-CI3.md has landed, so the round-I table is now due.
