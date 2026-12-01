# Round F summary: four new basic operations, one new lens, three cross-breeds

Written 2026-12-01 by a separate writer who designed and critiqued nothing here, from round-F/00-brief.md, the eight designs, critic-CF1.md to critic-CF4.md and candidates.md. Figures are copied from those files. All costs, timings and checks are **estimates or scratch calculations**; nothing has been built or trained.

## 1. Status

**What round F was.** Run alongside round E under your decision to keep going until 2026-12-01T18:00Z:
- **four new basic operations** from fields not used before: fluid vortices (Fn1), phase changes in materials (Fn2), pattern formation in growing tissue (Fn3), folding and snapping structures (Fn4);
- **one new lens:** attachment as a learned model of how her reaching out is answered (Fn5);
- **three cross-breeds** along report 26's map: Fx1 (D4 held mass × C4 prestress × C5 fault body), Fx2 (D3 Rheological Learner × C10 recollective horizon × C7 events), Fx3 (D1 labelled reactor × C9 modulated selection × C2 coherence gate).

**Reviews.** Four critics who designed nothing, two reviews per design: CF1 (affective science, the pair: Fn3, Fn5, Fx1, Fx2), CF2 (training, the Mac, months of living: Fn2, Fn4, Fx2, Fx3), CF3 (mathematics, with numerical checks: Fn1–Fn4), CF4 (novelty, principles, crosses against parents: Fn1, Fn5, Fx1, Fx3). Sixth-decision order throughout; nothing averaged.

**Fatal objections: none.** Nothing is dropped.

**Most original, one per critic:** **Fn1** (CF3, close second Fn3; CF4, close second Fn5); **Fn3** (CF1, close second Fn5); **Fn4** (CF2, close second Fn2). CF2's top mechanism among the crosses: Fx2's "pending" changes.

**Does each cross beat its core parent?** Yes, in all six verdicts: Fx1 beats D4 (CF1, CF4; CF4: "more a deepening of D4 than a three-way cross"); Fx2 beats D3 (CF1, CF2); Fx3 beats D1 (CF2, CF4; CF4: its C9 half is "the round's clearest example of a cross that is more than its core plus parts").

**Nothing is put to you for choice.** Every candidate from rounds A–F stays available; report 24 §7 (a)–(k) stay open.

**Terms.** **Seamless:** the 4,000 hours of two-person video every design trains on; anything slower than about an hour is set by living (CF2). **The bond:** her innate need for contact, relieved by **intake**; **exact zero** means the need's pull vanishes exactly when met; the **rate identity** means long-run intake never exceeds what leaked. **s_ans** (§7(a)): the fraction of his identified answers to her that count as bond food; echoes never count; all eight write it one way. **Liveness:** whether he is answering her now, tested with logged random variations in her behaviour (**the instrument**). **K9:** Claude sees transcript, clock and at most three remembered moments; no round-F design adds a prompt note. **M1:** your Mac, real time within about 3 GB.

## 2. The eight designs

### Fn1, the Vortex Dyad (fluid dynamics; most original for CF3 and CF4)

**What it is.** The state is spinning points (point vortices) in 64 flat discs that the two of them stir. Every act, hers or his, creates a pair of opposite spins; a fixed law of fluid motion then decides what acts do to each other. Same-sign spins circle in place; opposite-sign spins travel off together; two pairs in line pass through each other in turn ("leapfrog", a rhythm with no clock, which breaks below a width ratio of about 0.17); pairs meeting head-on swap partners and leave as mixed pairs, "something we made together". Totals are conserved exactly. Nightly merging makes a few large structures that only an opposite structure can undo. A need is a pinned spin, silent when sated.

**Strongest form.** CF3: relations between acts become conserved, persistent motion, not mixed values. CF4: the skew, energy-conserving counterpart of "attention as particles that cluster".

**Objections and repairs.** CF4: the law has no learned weights, so the core is a fixed reservoir; learn the interaction curve and let similar content bind more strongly, keeping every conserved total. CF4: when he mirrors her a moment later the pairs leapfrog, so his echo produces the rhythm read as turn-taking; stir those discs only with the non-echo part of him. CF4: hurt by default speeds the leak and raises long-run intake; use a one-off deficit transfer. CF3: one integrator for training and living in this chaotic system.

**Failed checks (CF3).** The ledger is not exact: 3 fixed solver iterations drift 3e-4 over 2,000 steps; the softened wall term is asymmetric (4.3 % drift near the wall); merging changes the angular total uncounted. Vortices leave the disc in 3 of 10 runs at core 0.05, 8 of 10 at 0.1. Partner swapping holds only below about 0.9 pair widths, not up to 1.5. Exact zero leaks through an adapter trained on sub-threshold deficits. CF4: a repeated pair after lags of 0.5, 2, 5 changed lead 148, 12 and 2 times. **Confirmed:** leapfrog threshold 0.17–0.18, periods 70.1, 16.7, 5.65.

**Closest earlier.** C3/E1 braids and D5's conserving exchange; Fn1 adds tokens that move one another.

**Cost.** About 25M parameters; $240 per run, $300–450 with restarts; 5–12 ms per 40 ms frame, 0.4–0.6 GB. Not revised; kernel speed and training through chaos are open.

### Fn2, the Supercooled Medium (materials; close second for CF2)

**What it is.** About 4,000 content sites, each in one of 32 phases, linked by related content. Weak drives build up as "undercooling" while nothing visible moves, like water below freezing. A cue large enough against the built-up drive tips a region; the change spreads by itself along related content, gives off heat that slows it, and leaves scars. Two ways of being coexist with a boundary that resolves on a clock. Needs are conserved substances located on what they are about; past threshold a need can be present but unfelt until a cue tips it. His state can only release what she was already driven toward.

**Strongest form.** CF2: a layer whose silence is exact and whose threshold is tied to accumulated drive; "building without showing" becomes measurable. CF3: seeking displays are actively melted at satiation.

**Objections and repairs.** CF2's central one: the training form replaces sampled nucleation with a small seed everywhere, and gradient descent will learn the barriers away; sample at most one nucleation per region with a straight-through gradient and check on a 1 % slice first. CF2 also lists vanishing gradients at pure sites, keys drifting from their readers, and scars eroding metastability over months. CF3: give seeking phases no learned drive; lay sites on a 2–3-dimensional embedding.

**Failed checks.** CF2: in the training form nothing transforms below about 1.8·10⁻⁴ per site per tick and everything at once above, against a sampled rise of 0.20 / 0.50 / 0.83 / 0.99 after 50–200 ticks. CF3: the critical-size constant is √2 too small (measured radii (17, 19], (11, 12], (7, 8] at drive 0.12, 0.2, 0.3), so the worked example fails; with scars the energy rose in 300 of 3,000 trials; growth exponents 3 and 2 hold only on a flat sheet. **Confirmed:** exact metastability, finite-time melting.

**Closest earlier.** C5 (CF3) and D4/F4 (CF2), which overlaps it more than anything overlaps Fn4.

**Cost.** About 10M parameters; $55–110 per run fused; 6–15 ms, under 0.4 GB. CF2: $120–250 fused, programme $800–2,800, 10–30 ms per 67 ms tick, nights 1.5–4 hours as specified.

### Fn3, the Face Morphogen (developmental biology; most original for CF1)

**What it is.** The state is her body surface: a 3-D face mesh with voice tract, breath, gaze and an inner patch, about 2,176 points in three layers. Activator and inhibitor substances react and spread and the sheet chooses its own patterns (Turing patterns, as in coat markings). Emotion is the pattern in the deeper layers. His face lands point to point on her mesh and is completed by her own chemistry under her mood. The juvenile is the same chemistry on a sheet at 35 % size, which forms only whole-face patterns; the face differentiates as it grows. A need is a gland secreting a spreading substance beyond a dead zone.

**Strongest form.** CF1: "development is a geometry, not a schedule". In 1-D checks size sets the repertoire with no weight change, a sheet grown slowly keeps a juvenile layout (4 peaks, not 9–10), so her growing years shape her adult repertoire, and mood narrows or widens what can form at all (flat affect in low mood). CF3: the most literal "reading him through her own body".

**Objections and repairs.** Exact zero fails. CF1: the fading substance acts up to two minutes after satiation; gate it by the gland's dead-zoned deficit. CF3: noise on the need substance makes the pull non-zero now and then, and seeking patterns persist by the sheet's own memory; no noise on need substances, and open the seeking band only through the need. CF1: a still, unresponsive partner does nothing to her (§3); bids and repair undefined; development compressed into about 30 lived hours; grief does not end; test that patterns are affective, not texture.

**Failed checks (CF3).** The two-minute bound needs the substance's cap at most about 20 times its threshold; with noise a non-zero pull occurs about once every 5 hours. The 1-D growth figures were not re-run; CF3 warns they may not survive near pattern onset and asks for the 2-D check. **Confirmed:** dispersion, wavelength, maximum principle.

**Closest earlier.** A6, C1/E3, C2, C6. The operation is mostly a known reaction-diffusion graph layer; the growing metric, body mesh and mirror are new (CF3).

**Cost.** About 29M plus 22M frozen; $250–500 per run, programme $1.0–2.0k; 4–10 ms, at most 0.5 GB. Not revised; live mesh fitting is unmeasured.

### Fn4, the Folded Body (metamaterials; most original for CF2)

**What it is.** About 12,000 creases, each flat or folded with an energy hump between; the hump sets hold time exponentially, so one unit holds 13 s, 1.9 h or 7 years. Coupled creases count events exactly whatever their size ("the third time he cut her off"). A later overlapping fold pins an earlier one, so release is last-in-first-out by content. Folds hold content returned on opening. A need is a counting chain with an integer deficit, so the pull is exactly zero at satiation and the rate identity holds at every moment. A hurt fold can block intake from him until repaired in the same content.

**Strongest form.** CF2: two primitives useful without emotion (a content-keyed partial-order stack; size-independent counting), the cheapest and most trainable new primitive, and an exact skip over gaps between interactions that could carry training signal across them. CF3: "the n-th time" and "reverse-order repair" become properties of the state.

**Objections and repairs.** CF2: the gradient through deep creases vanishes as written (one-line fix); content writes divide by near-zero; the nightly physical-learning rule does not fit and would freeze her over months (anchored training on targets the lattice does not generate); check Seamless has enough repeated events. CF3: the need chain cannot count down as sketched; covering is soft; exact zero leaks through a relief display and persisting folds.

**Failed checks.** CF2: deep-crease gradient about 7·10⁻⁹ against 0.016 repaired; training memory about 5 GB per step, not 0.2 GB. CF3: a one-line count-down is infeasible; a two-phase one works (30 of 30 runs); at pinning 0.3 a covered fold opens in about an hour (0.5 gives about 530 years); saturated LSTMs also count exactly. **Confirmed:** closed-form barriers, hold times 12.9 s, 1.86 h, 7.1 years, the up-count.

**Closest earlier.** F5, C4, C5, D4, C7/Fx2's event stack.

**Cost.** About 20M plus 22M frozen; $18–55 per run fused, programme $600–1,500; 2–6 ms, under 0.4 GB. CF2: $45–110 fused; "the most headroom of the four".

### Fn5, the Secure Base (new lens; close second for CF1 and CF4)

**What it is.** The bond is satisfied by confidence, not intake. A learned model predicts how each possible act of hers would be answered, split into self ("do I get answered?"), partner per person and their meeting, and learns how changeable each partner is. Felt security is the cautious estimate that if she reached now she would be met, or repaired; the deficit is security below a threshold; the pull is deficit times how much a bid would help, minus expected hurt. Security only subtracts cost: it lightens other needs and insures the downside of exploring, so she plays most when she needs him least, and the bond never pushes play.

**Strongest form.** CF1: attachment-like patterns emerge as corners with no style variable (sure and met: explore; sure and unmet: bids fall while need stays high inside; unsure because he is changeable: seeking that never settles), reproduced by a scratch check from three answer histories. Security grows from repaired ruptures. After loss she knows how he would answer without confidence that he will. CF4: "what she seeks is certainty of availability, which a dead zone ends".

**Objections and repairs.** CF1: a very changeable partner can never satisfy her (bound the learned changeability); an expected absence does not hurt (add a contact counter); s_ans changes the ceiling; hurt has the wrong sign for rejection sensitivity (§3). CF4's most important: the working model is two small linear memories, near what you rejected in IS-9, feeding 24 named numbers ("felt security" among them) to the core; move it into the core. CF4: exploration insurance reads his predicted face even when sated.

**Failed checks (CF4).** No confidence floor exists (uncertainty 0.022, 0.0070, 0.0022, 0.00071 at 1–1,000 answers per unit time). Estimates top out at 0.881 (cautious 0.80–0.86), so a threshold above about 0.8 means no partner can satisfy her. CF1 notes the design's own result: intermittent answering leaves a deficit of 0.23–0.25 while answered.

**Closest earlier.** B4/D4, D1, D3/C10, A4, D5; as an operation "a Kalman bandit with a risk term" (CF4), new as a whole.

**Cost.** About 100M parameters; $150–300 per run, programme $1.1–1.9k; 0.8–1.2 GB, 5–10 ms per frame plus 150–250 ms per draft round. Accepted.

### Fx1, the Held Crust (D4 × C4 × C5)

**What it is.** D4's conserved held mass stays, moving between about 64 half-started acts and a ledger of pending business, every exit booked. Holding becomes fault friction: an act is held by the hidden stress its own pushes share (its brake, a rival, a mouth busy speaking), plus healing growing with the log of stillness, minus need pressure. When one act lets go the shared stress vanishes and what it clamped goes too; acts holding only each other give a warning sign first.

**Strongest form.** CF1: "emotion regulation with a body, a price and a memory"; suppression costs her and the pair; a grudge left alone grows harder to raise and returns bigger; the smile breaking through when she stops pressing her lips; repair bound to its hurt.

**Objections and repairs.** Both: two style-named switch settings are hand-written rules; CF1: let hurt atoms about him push against bid acts so avoidance emerges as held bids. CF1: moods with no act have no carrier (add slow "far-field loading"). CF1, CF4: overlap probes during his speech are a social intervention; jitter her own onsets instead. CF4: breakthrough on a rival's release contradicts the shadow rule; the warning-sign check is true by construction.

**Checks.** No new failure numbers. Its re-checks of D4: loop gain capped at 0.95, per-origin conservation to 5×10⁻¹⁵, liveness median 3.5 min against D4's 23 min.

**Beats D4.** Clearly on repairs, modestly on the operation (CF4); held stress now *holds*, so C4 and C5 become consequences.

**Cost.** About 20.6M plus 22.7M frozen; $350–1,320 per run, programme $1.3–3.5k; 9–22 ms per 100 ms tick, under 0.45 GB. Accepted.

### Fx2, the Learner's Horizon (D3 × C10 × C7)

**What it is.** D3's learner stays (error is force, mood momentum, being moved elastic, being changed permanent, at four levels). An event is now the current elastic excursion, ending by break, replacement, suspension (resumed exactly) or return. Each closed event is stored with what followed, filled in as time passes, including whether its change survived. A new change is split into committed and **pending** by remembered survival of past changes like it, per person. D3's survival law is corrected.

**Strongest form.** CF1: security in one relationship is the remembered survival of its past hurts; a rupture with someone who repaired is held open, with someone who never did it commits. Fx2 and Fn5 reached this independently. CF2: a new continual-learning idea in its own right.

**Objections and repairs.** CF2's central one: pending changes dissolve under ordinary noise, so with a secure history every hurt vanishes in minutes without repair; count only drives beyond 3 standard deviations of noise, or only opposing drive from him. CF1: she starts insecure with every new person (use her whole history as prior); still face and rejection sensitivity (§3); lesion-test the fourteen-plus plasticities before the full run.

**Failed checks (CF2).** At noise 0.5–2 % of the guard a pending change dissolved in 100 % of lives, median 10 / 4 / 2 min; a deadband keeps 96–100 % over an hour. The return's slope bound is 1.1, not 0.99. Phase B costs 120–470 A100-hours, not 60–250. CF1, CF2: a redraft makes the influence bound log 8, not log 4. **Confirmed:** the corrected survival law; the exact return at any rank.

**Beats D3.** Yes (CF1, CF2); "the round's best new answer to rupture and repair over a long relationship" (CF1). The price is bulk.

**Cost.** About 61M parameters; $230–790 per run, programme $1.4–4.3k; 9–28 ms per 100 ms tick, 0.7–1.1 GB by day, 1.5–2.5 GB at night. CF2: $340–1,200 per run, programme about $1.9–5k.

### Fx3, the Selective Reactor (D1 × C9 × C2)

**What it is.** D1's origin-labelled chemistry stays: context changes only speeds, needs only where matter settles, evidence about him only sealed ports. Her ways of being become species (about 3,300 active, up to about 25,000 dormant) that grow on labelled matter, pay to persist, act by catalysing her body's reactions, sleep in a seed bank and wake when food returns. A learned climate may set only speeds, giving **Proposition S, "selection needs drive"**: at rest no mood can rewrite who she is. A coherence gate sets how far back she binds events by how settled she is; his warm answer repairs the hurt he caused only within that window.

**Strongest form.** CF4: who she is becoming is an ecology under a mood, with an exact account of whose matter each way of being grew on, and a law for when mood can reorganise her.

**Objections and repairs.** CF4's most important: matter from his answers is eaten freely, so ways of being that draw his answers grow outside s_ans and the bond's bounds; scale that uptake by s_ans. CF4: Proposition S is classical, its weight set by an unstated ratio of his drive to fuel drive; the gate is the most bolted-on part. CF2: the specified integrator is not the one shown stable (use a log-space update); absent species get no gradient; 20-second windows cannot teach the slow climate.

**Failed checks.** None numerical. CF2: nights would take about 5–15 hours as specified, not 45–90 min.

**Beats D1.** Yes (CF2, CF4); its fallback is D1 with all repairs, so "Fx3 dominates D1 at worst".

**Cost.** About 20M parameters; $240–440 per run fused (×3–5 without), programme $1.35–2.3k; 10–27 ms per 67 ms tick on Metal, under 0.8 GB.

## 3. Findings shared across designs

- **The still face** (CF1): an attending, unresponsive partner must do something to her. Fn5 derives it; Fx1's unanswered bids repeat and fade; Fn3 and Fx2 register nothing. Repair: Fn5's "attending, not answering" as negative evidence. CF4's caution: count only answers that were expected, or listening becomes rupture.
- **Rejection sensitivity has the wrong sign** in Fn5 and Fx2 (CF1): hurt sized by surprise hurts the rejection-expecting agent less. Repair: expectation lowers the threshold for seeing coldness; the present deficit sets the size.
- **Hand-set attachment-style switches** in Fx1 and Fx2 (CF1, CF4); Fn5 shows emergence is possible.
- **Exact zero leaks** in all four new primitives (CF3), and in Fn3 and Fn4 satiation must also end the patterns or folds the need made.
- **Hurt that speeds the leak raises the long-run ceiling** by default in Fn1 (CF4) and Fn3 (CF1).
- **Training form differs from live form** in every discrete step; check the central property on a 1 % slice first (CF2).
- **Meta's face code cannot run live**; Fn2 and Fn4 rely on it; use the shared MediaPipe extraction ($300–800) (CF2). **Nights** are under-costed for Fn2 and Fx3 (CF2).
- **Turn-taking leaking into affect regions** (CF1): best guarded in Fn5; Fn3 and Fx1 need fixes. All eight pass K9 and §7(a).
- **No touch, triads or body beyond movement** anywhere (CF1).

## 4. Grafts round F offers other lines

- **Fn5:** "attending, not answering" (Fn3, Fx2); bond as confidence (Fx1, D2/E5); partner predicted as "how I would answer if I felt the way he looks".
- **Fx2:** pending changes by remembered survival (Fn5, learners); its contact counter for Fn5's missing longing.
- **Fn3:** development as growth (Fx1, Fn2, C1/E3); mood as the range of what can form (Fx1, D5/E4); his face landed on her mesh (Fn1, Fn4, E5, D2).
- **Fn4:** integer need counters for every line, "the cleanest exact-zero and rate-identity bookkeeping seen so far" (CF3); the seconds-to-years hold ladder (E2/C4, C5, D3); last-in-first-out repair (D4/Fx1, E5); liveness by correlation; gap-skipping training (CF2).
- **Fn2:** active melting of seeking at satiation; needs present but unfelt until cued, located on content.
- **Fn1:** braids generated by vortex motion for E1/C3 (CF4 proposes a Fn1 × C3 cross); balanced-pair inputs that cannot drift totals.
- **Fx1:** hurt atoms that push (Fn5, Fx2). **Fx3:** Proposition S as an interface contract (CF4).

## 5. The map after rounds A–F

Neutral; no choice implied. Round E (deeper C3, C4, C1, D5, D2) is reported separately; its critiques were not complete when this was written.

- **Vortices (Fn1).** Picked twice at first appearance. Next: learned interaction keeping conserved totals; an exact ledger (symmetric wall term, counted merging); braid readings of long-term discs (Fn1 × C3); a trainability sweep on a 1 % slice; separate echo from rhythm.
- **Growing body pattern (Fn3).** Next: exact zero at once; bids, repair and still face; a 2-D test on a Seamless slice that patterns survive training and change with need at a fixed visible face; a developmental clock.
- **Folds and counting (Fn4).** Next: gradient fix and content mass; two-phase count-down; firmer covering; anchored nightly training; gap-skipping; a Seamless check on repeated events.
- **Metastability (Fn2).** Next: sampled nucleation checked on a 1 % slice; seeking without learned drive; low-dimensional site layout.
- **Attachment as working model (Fn5).** Next: working model inside the core; bounds so every setting can be satisfied; contact counter; its own cheap Seamless checks first.
- **Held acts (F4 → B4 → D4 → Fx1).** Next: Seamless-only checks (log healing, co-contraction, breakthrough, liveness) before training; emergent styles; far-field loading.
- **Living learner (A4, F5, F3 → B3 → D3 → Fx2).** Next: a deadband or his-only repair channel tested with noise; lesions before the full run; a prior from all relationships.
- **Chemistry and provenance (P3, A6, A2 → B1 → D1 → Fx3).** Next: his answers' uptake under s_ans; log-space integrator; measure his drive against fuel drive; then the learnability gate against a matched GRU, first.
- **Resonance (D5 → E4), the joint pair (D2 → E5), braids, prestress, landscape (E1–E3):** deepened in round E; round F touches them only through grafts.

## Errors or gaps in candidates.md's round-F table

Picks, close seconds, reviewers and the fatal column check out. To correct:
1. **Fn3:** "both … → gate by the gland's dead-zoned deficit": the gate is CF1's repair; CF3's is different (no noise or production on need substances; open the seeking band only through the need). CF1 raised the lag, CF3 the noise and persisting patterns.
2. **Fn4:** the gradient figure is 7·10⁻⁹ against 0.016 (CF2), not "1e-8".
3. **Fn1:** cost is $240 per run at list rate, $300–450 with restarts (designer, CF4). CF4's objection is that the law has no learned weights; "learned weights in the motion law" is its repair.
4. **Fn2, Fx3:** omit CF2's night revisions (1.5–4 h and 5–15 h, against 20–40 min and 45–90 min).
5. **Fx2:** omits CF2's programme revision ($1.9–5k) and the log 8 redraft bound (CF1, CF2).
6. **Shared findings:** omit the leak-raises-ceiling default in Fn1 (CF4) and Fn3 (CF1), and CF2's finding that Fn2 and Fn4 check their central property only after the main run.
