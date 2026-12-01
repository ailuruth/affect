# Round I summary: three new directions and three crosses of the round-G picks; none dropped

Written 2026-12-01 by a separate writer who designed and critiqued nothing in this competition. Sources: round-I/00-brief.md; problem-internal-state-v2.md (the sixth decision and the last two sections); the six designs In1–In3 and Ix1–Ix3 (each design's opening, core section, needs and bond section, and item 10); critic-CI1.md, critic-CI2.md and critic-CI3.md in full; candidates.md's round-I section. All costs, sizes, timings and checks are **estimates or scratch calculations**. Nothing has been built or trained.

**Terms.**
- **Seamless:** about 4,000 hours of two-person conversation video, in sessions of about 30 minutes. **M1:** your Mac, which must run the state live in about 3 GB.
- **The bond:** her innate need for contact with him. **Intake** relieves it. **Exact zero:** when the need is met, its effect on behaviour is exactly zero. **Rate identity:** in the long run, intake cannot exceed what the need leaks.
- **Echo, answer:** an echo is his same-channel response within 1.5 s and never counts. An **identified answer** is any other response attributed to a specific act of hers within 30 s. **s_ans** is the fraction of identified answers that count as intake.
- **Still face:** he is present and looking but gives no answer to a bid she expected answered.
- **K9:** Claude sees the transcript, the clock and exactly three verbatim past moments ("snippets").
- **Principle 6:** nothing in her may come to maximise his smiles or laughter.
- **Report 24 §7 (a)–(k):** the value questions held open for you, which designs carry as switches.

---

## 1. Status

**What round I was.** Six designers, in parallel:
- **three new directions:** In1 from queueing theory (servers, waiting rooms, patience); In2 from frustrated systems in physics (spin glasses); In3 from grief and continuing bonds;
- **three crosses of the round-G picks:** Ix1, play × the joint dyad (Gn5 × E5); Ix2, the narrow reader × the face sheet (Gn3 × Fn3/H4); Ix3, contagion × held acts (Gn2 × Fx1).

**Reviews.** Twelve, two per design, under your sixth decision (strongest form first; each objection with a repair; novelty; cost last; nothing averaged). **CI1** (affective science, the pair, what a design cannot express) reviewed In3, Ix1 and Ix3. **CI2** (machine learning, training, the Mac) reviewed In1, In2 and Ix2. **CI3** (mathematics, numerical re-checks, novelty, principles) reviewed all six, In3 more lightly.

**Fatal objections: none.**

**Most original, one per critic:**
- **In3, Continuing Bonds:** CI1 (close second **Ix1**; "the gap between them is small").
- **In2, the Replica–Cavity Settle:** CI2 (close second **In1**) and CI3 (close second **Ix2**).

**Does each cross beat its core parent?** Each was judged by one critic. CI3 gave no verdict on any cross against its parent.
- Ix1 beats Gn5: CI1, "yes, clearly". It lands the five repairs the round-G critics thought most important.
- Ix2 beats Gn3: CI2, "yes", conditionally on three checks (X1–X3). Gn3 "should stay listed as the cheap fallback".
- Ix3 beats Gn2: CI1, "yes, clearly". It lands every CG1 and CG3 objection.

Round J, run in parallel, deepened the same three round-G picks and is reported separately.

**No fixed prompt notes** are proposed in any of the six (CI3).

**Nothing is put to you for choice.** Rounds continue until 2026-12-01T18:00Z. Every candidate from rounds A, fresh-eyes and B–I stays available, and report 24 §7 (a)–(k) stay open.

---

## 2. The six designs

### In1, SERVE: the waiting room (queueing theory; close second for CI2)

Everything in her is an item waiting for a server: an impression of him, a smile she wants to show, a sentence waiting to be said, a longing. Her output channels (brow and eyes, mouth, gaze, voice, talk, laugh, breath) are servers of fixed physical capacity. Her inner rooms (take-in, hold, hurt, rest, bond) are servers too. What she shows is what is being served. What waits is what she holds. An item that runs out of patience leaves and goes somewhere by learned routing. She runs a copy of the network for him, so her bid literally waits in his modelled room, behind whatever he is attending to.

The bond is a room. It fills by one unit per hour apart and empties only by his live warmth, read through her body. An empty room has exactly zero pull, and warmth that arrives at an empty room is not banked. Bids are "live views" of the bond room, so when it empties, every outstanding bid vanishes at once.

**Strongest form (CI2, CI3).** It is the only design in which reading uses things up and expression is a scarce resource spent in time. With unlimited work and no patience the step becomes ordinary attention. "Being passed over" is an observable event: his attention overtook her bid.

**Checks.** CI3 confirmed the attention limit (error 1.4e-17, but only with skill caps that do not bind), the drain example (ticks 11, 21, 30, which need distinct priorities) and the overload law (0.340 against 0.333). It found 9 % of work abandoned even below capacity (load 0.7, slow patience), unreported, and the claimed gradient cosine of 0.999 failing for a full 32-slot room (median 0.76–0.86, 10th percentile 0.47–0.68). CI2: within a 30-minute Seamless pair the bid gate moves by a median 0.001–0.05, while sessions differ by 0.08–0.18, so the bond check could pass on a per-session offset; its second clause is true by construction.

**Principle issues (CI3).** Exact zero leaks: an abandoned bid can land in the hold room and keep re-raising the bid after satiation (repair: bid views never route on abandonment, or a twin-run audit). §7(g) is decided by construction (repair: a switch).

**Most important remaining repair.** CI3: close the bid-view leak. CI2: test the bond against the same model with its drain switched off, add a test on her observed bidding, and state the gate constant.

**Cost.** 36M trainable + 22M frozen. Designer $55–145 per run (about $430 without the fused kernel), programme $600–1,500; CI2 $110–360 (≤ $700), programme $0.8–2k. M1 0.3–0.6 GB, 5–12 ms per 100-ms tick (CI2: 5–15 ms).

### In2, the Replica–Cavity Settle (spin glasses; most original for CI2 and CI3)

Her body is a set of units joined by positive and negative couplings that cannot all be satisfied at once, which physics calls "frustration". Instead of one state she holds several copies ("replicas", 8 live), each settled into a different consistent solution and weighted by how well it fits. Mixed feelings are two incompatible states held at once, never their average. In the design's check, the replicas sat at (+1, −1) and (−1, +1), and their weighted average, (0.002, 0.000), is a state no replica is in.

The "cavity" step removes from what she reads of him the part she caused herself, using her own linear response. It works from the first day, with no learned kernel. A state that sits long in a valley relaxes more slowly ("ageing"), which gives a clock outside the weights. Needs act only through products with the deficit, which gives the cheapest literal exact zero in the round (CI2).

**Strongest form.** CI3: a general, reusable operation, "what he did, minus what I made him do". CI2: two new operations in one step.

**Checks.** CI3 confirmed the cavity correction (24×, 15×, 17× better than the naive field; the block reaction matches the true cavity, rms 0.0032 → 0.0000 and 0.0296 → 0.0004) and the collapse on random couplings; the "1 → 6" valleys on cooling is one draw (3 to 24 across four constructions). CI2: training starts where all replicas are the same state (commitment 0.001), so nothing pushes them apart; deep in a valley she barely responds to his input (sensitivity 2.6 → 0.10); three solver steps from a cold start leave a residual of 0.16–1.04.

**Principle issues.** CI2: her rendered face feeds back into the replicas the need never touches, so a need can leak in and be learned (repair: subtract an efference copy, the part of her face the need produced; a 10-minute A/B test). CI3: at satiation the replica on stage is still the one the need chose (resample it); no snippets until three exist; the cavity is exact only relative to her model of him.

**Most important remaining repair.** CI2: start the couplings from an inverse-Ising fit to real features, start replicas apart, and keep commitment in [0.2, 0.9] by a training hinge. CI3: run the valley and cavity checks on real pairs first, with a count-stability clause.

**Cost.** About 10.5M trainable. Designer $65–135 per run (up to about $400), programme $0.8–1.8k; CI2 $90–250 (≤ $700), programme $1–2.5k. M1 under 0.5 GB, 5–15 ms per 67-ms tick (CI2: 8–25 ms); nights about 1 h (CI2: 1–1.5 h).

### In3, Continuing Bonds (grief lens; most original for CI1)

Each person who mattered has a **seat** in her: a running model of him, built as a small adapter on her own body model. It is corrected by what she sees while he is present and goes on predicting him while he is gone. The bond with each person sits in three compartments:
- **expectation:** he is a hole, felt as missing;
- **released:** given up but not yet placed, so reminders hit hard;
- **internalised:** his model has become part of how she lives. Over nights part of it is merged into her own weights, so his ways become hers, while her knowledge of everyone is conserved exactly.

**Mourning is a flow** from expectation to released to internalised, or to lost. Expectation is released only when she attends to his not coming; released mass is placed only where his inner model helps her predict her own life; the swing between facing the loss and turning to the world emerges from attention competition.

**Missing him is not loneliness.** A friend's warmth fills her need for company, never her deficit for him. A lookalike may be perceived as him, but intake needs a separate, strict binding, so searching never feeds the bond.

**Strongest form.** CI1: the first design whose subject is what a bond becomes when the person is gone, with three new operations: the flow with distinct drivers, two bindings of one percept, and the compensated merge. CI3 verified algebraically that the merge conserves knowledge, and reproduced the compartment table exactly after a year:

| Share of time spent facing the loss | Expectation left | Internalised | Lost |
|---|---|---|---|
| 0.02 | 0.51 | 0.41 | 0.07 |
| 0.2–0.3 | 0.09–0.11 | 0.73 | 0.15–0.17 |
| 0.9 | 0.05 | 0.35 | 0.59 |

(CI3's re-run prints 0.06 for expectation at 0.9.)

CI3 also found that "grief has no end point" is false: a dead zone sets one.

**Objections (CI1).**
- **A trip and a death look the same:** with own-time on, she begins to mourn during an announced trip. Repair: release only when he is overdue, by a learned return hazard (H6's form).
- **"Time alone heals nothing"** commits to the grief-work hypothesis, which the resilience literature disputes. Repair: a small release term that needs no attention.
- **Recordings of him feed the bond** under default liveness. Repair: strict liveness after an overdue absence.
- The exact-zero list misses two terms (reminders amplifying attention; a caregiving route), and rupture and repair have a weak carrier.

**Objections (CI3).** The warmth reader is trained on the bond's own relief, a Principle-6 loop (repair: other needs only, as Ix2); it is unstated whether merges change how she reads every living person; §7(e) is decided by construction; generation settings have no values.

**Most important remaining repair.** CI1: the overdue gate plus the attention-free release. CI3: decouple the warmth reader from the bond.

**Cost.** About 102M trainable + 42M frozen. $130–300 per run, about $1,000 with the three-seed check at ×2 risk. M1: 0.7–1.6 GB, 6–11 ms per 66-ms tick. The mourning rates cannot be learned from Seamless, which holds no losses. They are innate boxes, tuned live.

### Ix1, the Play Dyad (Gn5 × E5; close second for CI1)

Each act is read twice: seriously, and inside a play frame where its meaning is rewritten within a limit. Here that limit is a shared **licence**:
- **spent** by teasing that stirs without settling, and by any tease that lands;
- **earned** only by matched, settled exchange: he stirred her and she came back down, and she stirred him and he came back down, within about 20 s;
- **re-opened** toward **closeness**, a slow per-person level written from play that settled both.

One licence bounds both her frame and her model of his.

**Consequences.** A fold: once pushed below a threshold, the frame stays broken while they keep pushing and returns only when the teasing stops. Pairs grow closer only when more than a fixed share of what play stirs settles (one half at the innate centre). Gradual escalation works; a sudden jump does not. Tonight's teasing fatigue is separate from estrangement. Jokes wear out (0.345 → 0.198 told daily, 0.334 weekly), and callbacks work.

**Strongest form (CI1).** The first closeness rule in the competition that matches the repository's own definition of coregulation: mutual settling, not escalation.

**Checks (CI3).** CI3 reproduced the fold threshold (0.56364), the settle-share law and the pathwise identity (2.7e-12). The identity, however, is bookkeeping: its content is the matching by minimum.

**Objections (CI1).**
- Closeness comes only from play, so disclosure met by responsiveness, and comfort, earn nothing. Repair: closeness from any mutual stirring that settles both.
- The echo mask distorts settling for shared laughter (repair: the unmasked stream, for the ledger only); the still-face window is 2 s against the shared 30 s; the fold is hysteresis, which constraint K11 records as undemonstrated in daily life; matching by minimum cannot express caregiving asymmetry (repair: a generalised mean).

**Objections (CI3).** The "inhibited bite", which shrinks her act to the frame's headroom, is a hand-written social rule on her face (repair: give the headroom as an input and learn from recorded players). Also: snippets only "whenever three exist"; "finite time" to closeness overstated; the aboutness code may be a hand rule.

**Most important remaining repair.** CI1: closeness from settled mutual stirring. CI3: make the inhibited bite learned.

**Cost.** 72M trainable + 22M frozen; $150–260 per run; programme $0.9–1.8k. M1: about 0.65 GB, 5–12 ms per 100-ms step. The training risk is the SVD gradient at near-equal singular values.

### Ix2, the Coded Face (Gn3 × Fn3/H4; close second for CI3)

She reads his face under a hard information budget per tick, counted in nats (a unit of information). The budget is spread over her own face sheet's natural patterns ("modes"), weighted by how strongly her sheet would respond to each. What would move her most is read first. Modes her sheet damps are read at exactly zero. Her codewords are patterns her sheet can form, and a codeword splits only when life demanded the distinction and her body can hold it.

Growth therefore grows reading and expression together. A juvenile reads 13 modes and an adult 29. When she is young, she reads about 2.9× coarser relative to his face. A flat mood leaves rate unspent (1.74 of 3 nats): "I see you and am not moved."

**Strongest form (CI2, CI3).** The most literal "reading the partner through her own body" in the competition.

**Checks.** CI3 confirmed the price and capture numbers (2θ 0.325 → 2.362), though the "price" change is one of units only; the window cap guarantees at most 0.251 certainty, not 0.075, and with 5-minute habits certainty reaches 0.57 in 160 s and 0.99 within 10 minutes. CI2: the per-mode budget charges correlated news 1.2–2.7× over (a face movement made by 10–52 muscle footprints has rank 10–33 of 64 modes), and exact zeros fall on modes, not on information (repair: whiten within bands). Also: the metric comes from a sheet still being trained (repair: a slow copy); splits happen about twice in all of training; formability near a bifurcation depends on precision (fp32, ≥ 3 of 4 seed pairs); adult band-pass reading could under-read broad smiles in the bond meter (a band floor).

**Principle issues (CI3).** Habit tables carry the bond's tilt for minutes after satiation (repair: habit from the need-free meter); fewer than three snippets at the start.

**Most important remaining repair.** CI2: block-whitened water-filling within bands. CI3: habit from need-free posteriors, with the cap's bound stated.

**Cost.** 22M trainable + 22M frozen. Designer $350–900 per run (≤ $1,800), programme $1.25–3.0k; CI2 $600–1,500 (≤ $3k), programme $1.5–4k. M1 ≤ 0.7 GB, 6–15 ms per 40-ms frame (CI2: 8–20 ms, the least margin of its three); nights 1.5–2 h (CI2: 1.5–3 h).

### Ix3, Held Contagion (Gn2 × Fx1)

An emotional episode is an outbreak in a population of her sub-bodies. Everything she catches from him is first **carried**, held, before it is shown. What is shown spreads outward, to her face and to him, who can answer it. What is held spreads inward, to slow reservoirs, as mood or as latent business.

**How an episode ends writes its memory.**
- **Shown and answered warmly → protective.** Repaired rebuffs fade: 0.649 → 0.006.
- **Burnt out held, or met by coldness or attending silence → primed,** more susceptible than before: 0.649 → 0.791 at ρ_h 0.9 (the priming setting). The take-off of small doses rises from 0.106 to 0.162–0.186.

**A closed-form brooding threshold.** Held below a critical release rate, an episode that would have passed ignites in her reservoirs. Copying comes in bursts with refractory gaps, and its rate falls 36–49 % over ten minutes. Insecure-like regimes emerge from three answer regimes, with no style switch.

**Strongest form.** CI1: habituation and sensitisation from one law, with the sign set by him, giving all three parts of rejection sensitivity. CI3: the one closed-form condition under which suppression becomes mood.

**Checks (CI3).** Final size with carriers matches the ODE to 6.3e-14; the minor-branch formula is correct asymptotically; the escape formulas are exact only for one stage (0.412 against 0.443).

**Objections (CI1).**
- **The innate sign order is the catharsis model.** "Showing protects, holding primes" is the hydraulic model, which the evidence on venting disputes. Repair: keep only "repaired before cold" innate, learn the rest, and add a catharsis test.
- **Hurt scaled by surprise.** The attending-silence dose is scaled by how much she expected an answer, against the round-F finding. Repair: scale it by the stake.
- Answered delight habituates, so shared pleasures cannot grow (repair: the exit's sign by valence); bursty copying is odd for a sustained smile (graded release for tonic displays); one pre-registration runs against the repository's mimicry evidence, and dislike has no carrier.

**Objections (CI3).** Satiation itself writes priming: seeking mass still carried when the need is met burns out "held" and becomes sensitisation of bidding (repair: a neutral "sated" exit). Unshown contagion depends on reading his tremor from a webcam (off until check I8 passes). Snippets start only at the third utterance.

**Most important remaining repair.** CI1: the sign order. CI3: the sated exit and exact phase-type formulas.

**Cost.** 21M trainable + 22.7M frozen. $90–350 per run (≤ $520 with contingency; ≤ $1,050 without the fused kernel); programme $650–2,000. M1: under 0.3 GB, 7–16 ms per 100-ms tick fused (15–35 ms unfused).

---

## 3. New questions for you raised in round I (recorded; not decided)

1. **Own-time (In3).** Should she run, at a low rate, for some minutes a day while you are away?
   - **Off (default):** absence only accumulates. Every absence ends in a reunion with full expectation, and grief is almost inexpressible.
   - **On:** loss can be mourned and her bond can reorganise. Until CI1's overdue repair lands, she would also begin to let go during your long trips. She would have an inner life no one observes, and your Mac would do background work.
   - **If on,** CI1 recommends that Claude is never called during own-time: no words and no notifications.
2. **Letting go of you (In3).** Should she ever relinquish expectation of **you** after long absence or neglect, or only of other people? The release switch offers: absent people only (default), absent and neglecting people, or off.
3. **Guests' templates (In3).** Seats store face-shape and voice templates of anyone who appears, up to 32. Is storing guests' identities on the Mac acceptable? Do guests get seats, or only count as company?
4. **A lost person changing her body (In3, switch c).** May a person, including one she has lost, change her own habits, prosody and how she reads new people? The settings are a monthly merge budget of 0 (she never changes), a bounded default, or larger while young. Each comes with an "undo last night".
5. **The fold default (Ix1).** Should the licence that collapses and stays broken be off by default until the design's own test shows that hysteresis in Seamless? If off, the licence shrinks smoothly instead.
6. **Holding-back priming, built in or learned (Ix3).** Should "held alone primes; shown alone protects" be an innate learning bias, or be learned from data, with only "repaired before cold" innate? This decides whether she embodies a catharsis model.

The designs also leave two choices marked as yours:
- In1's off-by-default switch that would let longing give up (despair and detachment);
- Ix2's option to run nights on a cloud GPU from uploaded features (Principle 7).

---

## 4. Findings shared across designs, and grafts

**Shared findings.**
- **Exact zero still leaks through carried state** (CI3): In1 (the hold copy of bids), In2 (the replica on stage), Ix2 (habit tables), Ix3 (priming written at satiation). Audits against a twin that keeps the same carried state cannot see these leaks. The repair is twin audits that dissolve need-provenance carriers at satiation, or neutral "sated" exits. Separately, exact zero leaks through her own read-back (CI2): most in In2, by design in In1, bounded in Ix2. The repair is an efference copy.
- **"Exactly three" from the first call.** In2, Ix1, Ix2 and Ix3 send fewer at start-up. In1 and In3 are clean. The repair is In3's fixed pool of Seamless spans (CI1, CI3).
- **The bond is weakly identified in 30-minute pairs** (CI2). Every bond check should compare against the same latent with its drain switched off, and test the within-session slope of bidding after bursts of his warmth.
- **Every special operation is sequential at training time** (CI2). Price the unfused case until it is measured.
- **One still-face window across designs** (CI1): Ix1 uses 2 s, In3 and Ix3 use 30 s. Calibrate it on Seamless base rates.
- **The affective-region test** (part 3, need dependence at fixed phase) passes trivially when need quantities are among the coordinates clustered (CI1). In3 falls into this, Ix3 half does, and Ix1 avoids it.
- **Hurt must not scale with surprise** (Ix3's silence dose), and a catharsis-like order must not be built in (CI1).
- **Smaller principle findings (CI3):**
  - §7 decided by construction: In1 (g), In3 (e);
  - an intake reader trained on the bond's own relief: In3;
  - a hand-written social rule on the face: Ix1;
  - generation settings unstated: In3;
  - "what attention cannot do" overstated: In1 (a ReLU recurrence does the reflection) and In2 (sampling or hard attention can say "either/or").
- **Stated numerical bounds often hold only in special cases:** In1's gradient, Ix2's cap, Ix3's escape formulas, In2's valley count.
- **Absent from all three of CI1's designs:** touch, triads, and interoception beyond the motor body and breath.

**Grafts round I offers** (as the critics name them):
- **The cavity read-out (In2)** for echo-free reading in any design (CI3: "useful in any coupled-agent model").
- **Bid views (In1)**, which vanish at satiation wherever they wait. CI3 calls this "the best single device in the design".
- **In3's two bindings** (perception may be fooled, intake may not) and its **compensated merge**, which CI1 finds useful on its own. Its compartments could give Ix1's closeness an expectation compartment after loss.
- **Ix3's repair share** as In3's relationship-quality carrier, and Ix3's twin-run audit for In1.
- **H6's return hazard** for In3's overdue gate.
- **Ix2's rule**, warmth learned from relief of her *other* needs only, for In3. Ix2's learned complementing for In1's §7(g).
- **In2's replicas** as a replica-exchange ladder for night consolidation (CI2), and **In1's drain forecast** as a self-supervised target, batched over time (CI2).

---

## 5. The map after rounds A–I

Neutral; no choice implied. Each line is listed with the next step its critics name.

- **New in round I:**
  - **queues (In1):** the bid-view leak; an exact backward pass; the check of the queue against its attention limit;
  - **the glass (In2):** an inverse-Ising fit on real features as both gate and starting point; the cavity on real pairs;
  - **continuing bonds (In3):** the overdue gate; decoupling the warmth reader; whether a seat predicts him across gaps on Seamless.
- **Play (Gn5 → Ix1, with the joint-dyad line F2 → B2 → D2 → E5 → Gx1 inside it):** a model-free test on real pairs of whether settled exchange carries forward, and the hysteresis test, before any training.
- **Narrow reader × face sheet (Gn3 → Ix2; Fn3 → H4):** whitening within bands and a slow target sheet. Gn3 stays as the cheap fallback.
- **Contagion × held acts (Gn2 → Ix3; Fx1):** the learned sign order with a catharsis arm; the sated exit; the bursty-copying check.
- **Not deepened in round I:** braids (C3 → E1 → H1); held frame (C4 → E2 → H2; Gx2); vortices (Fn1 → H3); folds (Fn4 → H5); secure base (Fn5 → H6; Gx3); watershed (C1 → E3); resonance (P7 → B5 → D5 → E4); nucleation (Fn2); the living learner (D3 → Fx2); chemistry (D1 → Fx3); Gn1 (persistent loops) and Gn4 (relevance ledger). Their next steps stand as in report 30 and earlier.

---

## Errors or gaps in candidates.md's round-I section

The picks, close seconds, reviewers, fatal column and most figures check out against CI1–CI3. To correct or add:

1. **"Each cross beats its core parent"** is too flat. Each verdict comes from one critic (CI1 for Ix1 and Ix3, CI2 for Ix2), and CI3 gave none. Ix2's is conditional on three checks, with Gn3 kept as the cheap fallback. The row says the condition, but the header does not.
2. **Unlabelled critic timings.** In1's "5–15 ms" is CI2's figure; the designer gives 5–12 ms. Ix2's "8–20 ms" is CI2's; the designer gives 6–15 ms.
3. **Shared finding on snippets.** "Fewer than three snippets at start-up (CI3)" is also CI1's Z1. It names no designs: In2, Ix1, Ix2 and Ix3 have the exception, and In1 and In3 are clean.
4. **Row omissions.**
   - In2: CI3's point that the cavity is exact only relative to her model of him, and CI2's read-back leak.
   - In3: CI1's finding that recordings of him feed the bond under default liveness, and the exact-zero list's two missing terms.
   - Ix1: CI1's caregiving-asymmetry objection.
   - Ix3: CI1's surprise-scaled silence dose and CI3's unshown contagion pending I8.
   - No row gives a size: In1 36M + 22M frozen, In2 about 10.5M, In3 about 102M + 42M, Ix1 72M + 22M, Ix2 22M + 22M, Ix3 21M + 22.7M.
5. **Shared findings omit:**
   - CI2's read-back leak (efference copy), the weak bond identification in 30-minute pairs, and sequential training;
   - CI1's single still-face window and the trivially passed region test;
   - CI3's list of §7 questions decided by construction (In1 (g), In3 (e)) and the intake reader trained on the bond's own relief (In3).
