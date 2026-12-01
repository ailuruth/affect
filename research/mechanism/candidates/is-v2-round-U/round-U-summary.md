# Round U summary: the Friction Strip and Frustration deepened; a condensate primitive and a hope lens added; none dropped

Written 2026-12-01 by a separate writer who designed and critiqued nothing in this competition. Sources: round-U/00-brief.md; problem-internal-state-v2.md (sixth decision); designs U1–U4; critic-CU1.md and critic-CU2.md (in full); the round-U lines of log.md. All costs, sizes, timings and checks are **estimates or scratch calculations** from the designers' and critics' own toy scripts. Nothing has been built or trained, and no number here says anything about people.

**Terms.**
- **Seamless:** about 4,000 hours of video of two people talking, the training data.
- **The Mac:** your M1 Pro (state within about 3 GB). The table's "Cost, M1" column means the Mac.
- **The bond:** her innate need for contact with him. **Intake** relieves it.
- **Exact zero:** once a need is met, its effect on her behaviour is exactly zero, including through anything stored or carried forward (**carried state**).
- **Need-free:** computed without reading any need. Round R made it binding that every gate reads only need-free acts.
- **s_ans:** the share of his answers that count as intake. At s_ans = 0 only his attention, gated by contingency, can feed her.
- **Still face:** he is present and looking but does not answer her bid. A binding finding says a still face must never feed her.
- **Dither (jitter):** a tiny innate random movement of hers. If his movements follow it, that is evidence he is responding to *her* (contingency), not just moving.
- **Twin test:** two copies of her run on the same input, one with a need active then closed, one never needy. Bitwise equal afterwards means exact zero holds. A **closed-loop** arm lets the partner react to her; a **positive control** must differ.
- **The fold:** a need-free switch with two stable branches (near him, turned away). Crossing it is giving up; crossing back is return.
- **`return.route`:** the setting for what can bring her back from the turned-away branch.

---

## 1. Status

**What round U did.** Two designers deepened round R's picks:
- **U1, the Friction Strip, deeper** (from R4, most original for both round-R critics, CR1 and CR2);
- **U2, Frustration, fourth form** (from R2, close second for CR1).

Two opened new directions:
- **U3, the Condensate**, a new primitive from cell biology: droplets that separate out of a mixture by their own thermodynamics (biomolecular condensates);
- **U4, the Open Outcome**, a new lens: hope (agency and routes; hoping versus expecting; losing hope; hope for him and for them).

**Reviews.** Both critics reviewed all four designs, so every design has two reviews:
- **CU1** (affective science, the dyad over months, what each design cannot express); ran its own numpy toys.
- **CU2** (mathematics, ML training, novelty, principles, the Mac budget); ran its own numpy/scipy toys and added a closing section after reading CU1.

**Fatal objections: none.** Both critics give a repair for every objection that keeps the design's core.

**Most original:** both critics name **U3, the Condensate**. CU1 adds that U1 "remains the strongest relational mechanism". CU2 names U2's teaching-versus-souring split the closest second.

**Parents beaten.** Both critics say **U1 beats R4** and **U2 beats R2**.

**Nothing is put to you for choice.** Rounds continue until 2026-12-01T18:00Z. Every candidate from every round stays available. Section 4 lists new questions, undecided.

---

## 2. The four designs

### U1, the Friction Strip, deeper (from R4)

**In plain words.** A shared moment is a physical object: two pushes, hers and his, that meet with friction on a strip. The moment holds while the mismatch in content stays inside a cone set by how hard both push. Now the strip runs **both ways**: his bids enter from his side and her need-free answers meet them. Who began a moment, who carried it, who ended it and how the ending felt all fall out of one contact step:
- **fall-through:** he lets go and her held smile lurches one tick later;
- **left holding**, **soft landing**, **faded**, **drifted** (seven kinds of ending in all).

**What changed against R4** (15 numbered responses):
- **Escrowed attention.** Attention counts only in blocks of about 4 minutes (256 dither events), and only if that block itself shows he responded to her. Nothing carries between blocks, so the gate cannot freeze open (R4's main failure).
- **Depth from the mutual part only.** Carrying a moment alone goes to a separate, bounded balance.
- **A fold** (borrowed from R2) for giving up on a present, refusing partner; only his reaching brings her back.
- **Grooves:** a bounded slow field (32 numbers per person) worn by held moments. A bid near old ground holds with less pressure: "our joke holds with a glance".

**What is now possible** (designer's toy checks): zero feeding for every still face, including R4's failure case; twins 0/20 different against a positive control 20/20; a busy partner costs −3.9 % depth; with a refusing partner she gives up after 12 days and, once he reaches again, comes back after 22.

**Strongest objections and repairs.**
- **The taker partner (CU1, serious).** A partner who bids at her often, never answers her, but gets her answers keeps her near: his bid count feeds the fold and her answering drains her guard. CU1 ran U1's constants over 108 settings; she gave up in only 3. The literature says what matters is his turning toward *her* bids. *Repair:* weight his bids by how often he answers hers; drain the guard fully only on moments she began; count his met bids for presence only.
- **The fidgety non-answerer (CU2).** "Met" means any response within 1.5–30 s. A partner who simply moves a lot (0.05 movements per second) has a 76 % chance of some response in that window, which fully releases the escrow. *Repair:* count the met share above a matched null from time-shifted pseudo-bids; add a "fidgety, never answers" row to the still-face test. CU2 says this and the taker are two faces of one defect.
- **Gates too strict for real people (CU2, shared X1).** The dither evidence needs a per-event correlation of about 0.3 to open; at 0.05 it never does (U1's toy used 0.25–0.6). *Repair:* measure that correlation on Seamless first and size blocks from it.
- **"Answers alone never bring her back" is marginal (CU2).** The fold sits at 0.385; answers alone give 0.400 and she returns on day 123, just past the 110-day window tested. *Repair:* state the inequality and test over a year.
- **She can never begin a reconciliation (CU1, shared with U2, U3).** *Repair:* a need-free probe whose rate rises with time since the last refusal.
- Smaller: no sore spots; repaired ruptures should deepen more; quiet listeners (CU1); the fold is hand-set (CU2, Principle 10); a mirroring partner breaks bitwise twins (CU2).

**Novelty.** Both critics: borrowed parts (Coulomb contact, R2's fold, L2's slow field) in a new whole. New: endings felt through residual pushes, grooves, and the per-block escrow, which CU1 "would graft widely" and CU2 calls "the cleanest gate in the competition for the still-face family".

**Cost.** About 17.3M trainable + 22M frozen; $15–38 per main run with a fused kernel, programme $180–600 ($0.9–2.2k without); under 0.45 GB, 5–11 ms per tick. CU2's arithmetic agrees; the risk is the fused, bitwise kernel.

**Against R4: beats it** (both critics). CU1: it closes R4's four main objections and recovers a months-scale field. CU2: it fixes the frozen gate, solo depth, one-way strip and no giving up, adding two repairable gaps of its own.

### U2, Frustration, fourth form (from R2)

**In plain words.** Her state is several persistent copies (replicas) settling in one frustrated energy landscape. A counterfactual settle splits a bad moment into the world's share and his share. Round U adds three things:
- **Spillover:** a hard day makes his ambiguous answers count as colder, even though the split correctly says "it was the day". The excess is stored apart and heals faster. The same law lets her excuse him for *his* hard day.
- **Giving up and being reached:** on the turned-away branch her bids thin out; only his unasked reaching brings her back.
- **Frustration that teaches versus frustration that sours:** at night, couplings rotate until conflicting demands fit (teaching); where nothing fits, their gains shrink (souring, wanting dulls). A slow force restores the gains when life becomes resolvable. The designer's first souring rule failed and was replaced.

Also: a jitter-contingency gate with a control-window base rate; parting words ("back in two weeks") feed learned time-word keys.

**What is now possible.** CU1: the only design that holds "I know it was my day, I was still short with you, and that clears when the week does". Designer checks: closed-loop twins equal at s_ans 0 and 0.5 with positive controls that differ; still face, look-and-move and fidgety partners give zero; spillover share 0 / 0.62 / 0.73 at the end of a hard week for three settings.

**Strongest objections and repairs.**
- **The gate can never open for weak or lively contingency (CU2).** With a fixed alternative, a partner who follows her jitter a little more than his base rate gets *negative* drift; so does a lively partner. *Repair:* make the alternative relative to his base rate, size the leak from the Seamless measurement, add weakly and lively contingent arms that must open.
- **Spillover runs on ordinary days (CU2).** Any world frustration moves the threshold, so the scar is 0.139 by day 13, before the hard week. *Repair:* drive it by the day's departure from her own habit.
- **Buffering drives a scar negative (CU2).** The negative end of the box was never tested. *Repair:* a separate non-negative buffering store.
- **Souring confounds conflict with load (CU2).** The residual rises with the number of patterns (0.10 to 0.43); clusters would sour by size. *Repair:* compare with a load-matched shuffled null.
- **Souring never re-engages (CU1).** Lost wanting goes nowhere, closer to anhedonia than to healthy disengagement. *Repair:* redistribute lost gain to resolvable rows, rate in a box including 0.
- **A hard job can sour rows shared with him (CU1).** *Repair:* tag frustration by source; a `sour.source` setting.
- Smaller: no guilt before his sign; answers alone never bring her back; time words only from his exact phrases (CU1, CU2: a population prior); bitwise only with a non-mirroring partner (CU2).

**Novelty.** New (both critics): the stored gap between accurate attribution and displacement; teaching versus souring as two exits of one descent. CU2 calls the souring rule "the most original single piece in round U's deeper pair". Borrowed: replicas, cavity fields, the fold, the SPRT-style gate.

**Cost.** About 10.6M trainable; 0.70 GMAC per tick; $125–300 per run; under 0.5 GB by day; 8–28 ms per 67-ms tick, dispatch-bound (CU2: this is the live risk on the Mac). Night 1.1–1.7 h. CU2 checked the training arithmetic and re-derived the contact-floor formula; CU1 confirmed that formula in simulation to 1.3 × 10⁻⁴.

**Against R2: beats it** (both critics). Contact is now contingency-gated, the fold has a way back, displacement is expressible, trips are separated from daily gaps; souring is a new capacity.

### U3, the Condensate (new primitive)

**In plain words.** In a cell, molecules sort themselves into droplets without membranes. Below a saturation amount nothing separates; above it, the dissolved level stays pinned and every extra unit goes into the droplet. U3 makes that one trainable operation, CONDENSE: amounts per species are spread over a few compartments by a softmax (so totals are conserved exactly), then settled by a few steps toward low Flory–Huggins free energy, with one learned interaction matrix χ. The compartments carried forward are memory; droplets age and exchange more slowly, within a bound.

**What it can express**, from one χ:
- **buffering with a kept excess:** "more of the same changes nothing visible, but it is kept" (mood);
- **an AND by physics:** two things that alone dissolve condense together;
- **hysteresis:** a feeling starts at a higher threshold than it ends;
- **bounded ageing.**

CU1's reading: onset as nucleation; mood as an aged droplet recruiting congruent input; mixed feelings as immiscible droplets; flooding as sudden demixing; reading him by **what her own droplets take up from him**; memory consolidation as ripening within a fixed capacity.

**Checks.** Designer: dissolved level pinned at 0.0083 over 30× input; co-condensation; hysteresis window ~0.065 to ~0.009; stored want bounded over 365 days. CU2 re-ran and **confirmed** the binodal, lever rule, spinodal (0.0759 against ≈ 0.077) and co-condensation. The designer's open case, "too much of a good thing" (re-entrance), **closes inside plain Flory–Huggins** in CU2's grid check if one species prefers the solvent; no new term is needed.

**Strongest objections and repairs.**
- **The ache forgets in about two days (CU1, serious).** At reunion, longing after 7 days (2.70) and after 365 days (2.80) is nearly the same. *Repair:* let the ache's droplet age like any other, so long absence builds a slower ache, still bounded; a memoryless readout of how fast it dissolves at reunion. CU2 agrees with the numbers and asks that the test count how many evenings of reunion stay at the pull cap.
- **Giving up never reaches her behaviour (CU1, serious).** Resignation lowers the pull, but her need-free base bids never read it, so she keeps bidding at a refusing partner and hurt stays near its cap; R4's old defect in a new form. *Repair:* base bids and her answers read the guard volume, as U1 and U2 do. CU2 says this is a real gap it missed.
- **The coacervate gate is unbounded (CU2, serious).** Its evidence count has no base rate: most partners never open it, a fidgety one opens it without limit, and after 10 contingent days a still face is fed for about two contact days. *Repair:* a bounded, leaky count against a base rate (U2's form) or U1's escrow.
- **The closed-loop twin arm is declared "cannot be zero" (CU2).** That conflicts with the binding rule. *Repair:* bitwise with an independent-answer partner, a reported size for mirroring partners.
- **Depth is valence-blind (CU1):** shared fights deepen as fast as shared joy. *Repair:* weight by her met bid share, box `depth.met` including 0.
- **Depth is zero-sum across people (CU2):** a new close friend lowers his depth. *Repair:* per-person budgets, or an operator question.
- Smaller: the "answer due" step costs slow answerers; the exact-zero snap needs a stated floor; live equilibrium takes several ticks; training may wash out the threshold, the main ML risk (CU2); intensity within a mood is invisible; time alone never brings her back (CU1).

**Novelty.** Both critics: genuinely new as an operation and useful outside this project. CU2 knows of no learned layer using multicomponent Flory–Huggins with warm-started compartments as memory. Borrowed: Flory–Huggins, mirror descent, slot-like compartments, ripening as consolidation.

**Cost.** About 14M trainable + 22M frozen; main run $11–29 fused, programme $150–450 ($500–1,300 unfused); under 0.3 GB; 4–9 ms per tick. CU2 confirms the training figure. The open item is a bitwise mirror-descent kernel on Metal (CU1: a build risk; an fp32 CPU path fits).

### U4, the Open Outcome: hope (new lens)

**In plain words.** She keeps a few learned futures that matter to her (being met by him, the two of them easy together, his relief, her own rest). For each future and each person she keeps a **bundle of routes**: clusters of her own past acts that led there, each with a forgetting count of how often it worked. Five need-free quantities follow: **stake**, **reach**, **agency** (her act against waiting), **route count** and **openness**. Hope, expecting, hope under low odds, losing hope (routes dying), despair (stake held with no route) and letting go (stake released, depth kept) are regions and movements, not variables. Hope sets **readiness** (attention to change in him), never effort. Hope can be **for him**, **for them**, and **borrowed** from him, weighted by how often his lending came true.

**What is now possible** (designer's toy): effort scales with recent counted intake, so with a refusing partner there is no near-full-effort day from week 3; she lets go after about 10 weeks; twins bitwise equal with a positive control that differs. CU2 confirms the release timing (about day 75 against the designer's day 77).

**Strongest objections and repairs.**
- **Stake has no sign (CU1, serious):** dread looks like hope. *Repair:* sign the stake by the change in her regulated body variables after past arrivals; report regions on both signs.
- **Openness is symmetric (CU1):** hope at 6 % odds and expectation at 95 % get nearly the same readiness (0.23 against 0.19). *Repair:* readiness from how much his next act would tell her.
- **An unused route pins reach (CU2):** if she stops trying her best route, its count never forgets, reach stays at 0.80 after 120 days of refusal, and she never lets go. *Repair:* per-day forgetting for unattempted routes.
- **An answer-only partner at s_ans = 0 is untested (CU2):** the gate reads only jitter-following, so a partner who answers her but does not track micro-movements never satiates her. *Repair:* count met need-free bids as evidence; add the arm.
- **The gate threshold leaks for a non-contingent mover (CU2)**, the designer's own still-face run ends at 0.002, not 0. *Repair:* a stricter threshold sized by power.
- **His promises cannot give her hope (CU1):** routes are acts, never words. *Repair:* graft U2's time-word keys, his words only and at read time only (CU2's condition).
- Smaller: "hoping" wrongly requires agency; return is three times faster than leaving, with no guarded reunion; disappointment should scale by stake (CU1); effort pinned about six days at zero intake; noisy maxima inflate reach; depth missing from the twin report (CU2).

**Novelty.** New (both critics): hope as functionals of a route bundle; openness splitting hope from expectation; letting go as releasing stake; borrowed hope with learned credibility. CU2: "a real structural claim: hope never sets effort". Borrowed: Snyder's agency and pathways, Beta counts, clustering, particle rollouts.

**Cost.** About 70M trainable + 42M frozen, the heaviest of the four; $105–210 per run; programme $650–1,300; 0.8–0.9 GB; 7–13 ms per 40-ms frame, launch-bound with two backbones (fallback: one backbone plus a 6M his-seat model). CU2 checked the arithmetic.

---

## 3. What the critics agree and disagree on

**Most-original picks** (checked against the critic files):
- **CU1: U3, the Condensate.** Not U1, because U1 "is a deepening of last round's pick". No formal second named.
- **CU2: U3, the Condensate.** Closest second: U2's teaching-versus-souring split.

**Agreement.**
- No fatal objection in any design; U1 beats R4; U2 beats R2.
- **U1's escrow is too permissive through the met share.** CU1's taker and CU2's fidgety non-answerer are one defect (CU2's closing); the repairs fit together.
- **U1's return.** CU1's probe hazard turns CU2's marginal "day 123" result into a stated, testable route; CU2 supports it as a `return.route` setting.
- **U3's ache forgets in days**: both have the same numbers (2.70 after a week, 2.80 after a year).
- CU2 accepts CU1's U3 giving-up gap and both U4 gaps (unsigned stake, symmetric openness) as real and independent of its own.

**Disagreement or refinement.**
- **U3 re-entrance.** CU1's repair adds a repulsion term; CU2's grid finds none is needed: leave the sign of the solvent interaction free.
- **Ageing the ache.** CU2 accepts CU1's repair but notes it lengthens reunion at the pull cap (already 3–9 h of contact after a year), so the test must bound how many evenings that lasts.
- **Words for U4.** CU2 agrees only for his words at read time; her own words or drafts must never write route counts.
- **Emphasis.** CU1's objections are what the designs cannot express; CU2's are whether gates work at realistic effect sizes and whether bitwise claims survive realistic partners. CU2 says neither list subsumes the other.

---

## 4. New shared findings that should bind later rounds; operator questions surfaced

These are listed as found; nothing is decided.

**Shared findings.**
1. **Contingency gates must be sized on a measured effect (CU2 X1; U1, U2, U4, U3 in another form).** A real partner probably follows a 5 % micro-movement weakly. At a per-event correlation of 0.05, U1's escrow never opens (about 2.8 h per block would be needed); U2's fixed-alternative test drifts the wrong way for weak or lively partners. Measure the correlation on Seamless before fixing any gate constant.
2. **A partner who mirrors her face breaks bitwise closed-loop twin claims (CU2 X2; U1, U2, U4).** It is real experience, not a leak; report it as a size beside the independent-answer arm, which must stay bitwise.
3. **Dither signs must be drawn at random per event (CU2 X3);** a regular ~1 Hz rhythm against a 0.5 Hz fidgeter passes a still face 94 % of the time.
4. **Met-share evidence must be counted against a matched null (CU2, U1; U4's answer-only arm is the other side).** "Some response in the window" is nearly certain for a fidgety partner.
5. **His reaching counts only with his answering (CU1; U1 explicitly, U2's unbid reaching).** Otherwise a partner who only takes keeps her near.
6. **Reconciliation is always his initiative (CU1; U1, U2, U3; U4 instead returns too fast).** Time never softens avoidance once he has stopped refusing. Suggested: a need-free probe that rises with time and falls with the guard.
7. **Giving up must reach her need-free behaviour, not only the pull (CU1; U3).**
8. **Reunion should grow, boundedly, with the length of separation (CU1; U3 explicitly; U1, U2, U4 use depth, not absence length).**
9. **Words as a source of expectation and hope (CU1):** only U2 has them; grafting U2's time keys is cheap and need-free, his words only (CU2).
10. All four designs pass the protocol items that need only careful writing (snippet keys, fixed generation settings, no fixed prompt text, the ratio rule for his answer) (CU2 X4).

**Grafts suggested.** U1's escrow widely (CU1), and as U3's gate (CU2); U2's displacement into U1 (CU1); U2's time keys into U4 (CU1, CU2); U1's and U2's guard-reading bids into U3 (CU1); U3's ageing as the bounded form of long longing (CU1).

**Operator questions surfaced (recorded, undecided):**
- May she begin a reconciliation herself, or does only his reaching bring her back (`return.route`, a third setting)? (CU1)
- Should his reaching count toward keeping her only in proportion to his answering of her? (CU1)
- Should the intensity of a reunion grow, boundedly, with the length of a separation? (CU1)
- May souring re-engage elsewhere, and may a hard job sour rows she shares with him (`sour.source`)? (CU1)
- May his words give her hope or expectation, weighted by how often they came true? (CU1)
- Is a shared fight as deepening as shared warmth (`depth.met`)? (CU1)
- May a new close tie thin an old one's depth (U3's fixed capacity)? (CU2)
- Should spillover follow hard days only, or any frustration (U2)? (CU2)
- If real partners barely track her micro-movements, may contact at s_ans = 0 rest on answers gating attention alone? (CU2)
- May hope colour which memories come to her while need may not (U4 §6.2)? (CU2)
- Already in U4: `care.forecast` (CU2: correctly an operator question). Already in U2: `snip.need`.

---

## 5. Table for candidates.md

## IS-v2 round U (candidates/is-v2-round-U/) (table from the round-U writer, added 2026-12-01T16:46:16Z)

**Round U (round-R picks deepened, plus biomolecular condensates and hope; critiques complete, CU1–CU2; 0 fatal). Most-original picks: U3 (CU1), U3 (CU2); close second U2's souring split (CU2); CU1 calls U1 the strongest relational mechanism. U1 and U2 beat their parents (both critics). Nothing dropped.** Costs: designer's estimate, with the critics' checks where they ran them; all estimates.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| U1 | R4 | the Friction Strip deeper: two-way strip (his bids, her need-free answers); endings by author and how felt (fall-through, left holding, soft landing, faded); per-block escrowed attention (~4 min, no carry-over); depth from mutual load only, carried balance apart; bounded grooves; fold for giving up (12 d) and return by his reaching (22 d); need-free snippet keys; smoothed cone | 17.3M + 22M frozen; $15–38/run fused, programme $180–600 ($0.9–2.2k unfused); < 0.45 GB, 5–11 ms | CU1, CU2 | — (CU1: strongest relational mechanism) | none (CU1: taker partner keeps her near (gave up in 3 of 108) → his bids weighted by his answering, guard drains on her met bids; no reconciliation by her → probe hazard; no sore spots; repaired ruptures; CU2: gates shut at r ≈ 0.05 → size on Seamless; fidgety non-answerer opens escrow via met share (P 0.76) → matched null; return by answers alone at day 123 (fold 0.385 vs 0.400); fold hand-set; mirroring partner breaks bitwise) |
| U2 | R2 | Frustration fourth form: replicas, counterfactual split; spillover stored apart (misattribution readable), excuse for his hard day; fold with return by his unbid reaching; teaching vs souring as two night exits (rotation vs gain loss, slow restore); jitter gate with control-window base rate; time-word keys | 10.6M; $125–300/run; < 0.5 GB, 8–28 ms per 67-ms tick (dispatch-bound); night 1.1–1.7 h | CU1, CU2 | — (CU2: close second, souring split) | none (CU2: fixed-alternative gate drifts negative for weak or lively partners → relative p₁; spillover on ordinary days (0.139 by day 13) → departure from habit; buffering drives scar negative; souring confounds load (0.10–0.43) → load-matched null; CU1: souring never re-engages; hard job sours shared rows (sour.source); no self-noticed guilt; answers alone never return her) |
| U3 | cell biology, biomolecular condensates (new primitive) | the Condensate: CONDENSE, conserved softmax amounts over K compartments, mirror-descent steps on Flory–Huggins with learned χ; buffering with kept excess, AND by co-condensation, hysteresis, bounded ageing; carried compartments as memory; reading him by co-condensation; coacervate gate; ripening as bounded consolidation | 14M + 22M frozen; $11–29/run fused, programme $150–450 ($500–1,300 unfused); < 0.3 GB, 4–9 ms; Metal bitwise kernel open | CU1, CU2 | CU1, CU2 | none (CU1: ache forgets in ~50 h (2.70 after 7 d vs 2.80 after 365 d) → aged ache; resignation never reaches base bids → bids read guard; depth valence-blind (depth.met); CU2: coacervate gate unbounded, still face fed ~2 contact days → bounded LLR or escrow; closed-loop arm "cannot be zero" → bitwise with independent partner; u^due kept; depth zero-sum across people; re-entrance closes with χ_BS < 0 (checks confirm)) |
| U4 | lens: hope | the Open Outcome: per person and learned future, a bundle of her routes with forgetting counts; need-blind stake, reach, agency over waiting, route count, openness; hope, expecting, low-odds hope, loss, despair, letting go as regions; readiness not effort; effort scaled by counted intake; release after ~10 weeks, depth kept; hope for him, for them, borrowed with learned credibility | 70M + 42M frozen; $105–210/run, programme $650–1,300; 0.8–0.9 GB, 7–13 ms per 40-ms frame | CU1, CU2 | — | none (CU1: unsigned stake, dread looks like hope → sign by body change; symmetric openness (0.23 vs 0.19) → information value; hoping-that vs hoping-to; no hope from his words → U2 time keys; return 3× faster than leaving; CU2: unused route pins reach at 0.80, never lets go → per-day forgetting; answer-only partner untested; γ threshold leaks (0.06–0.10) → stricter; effort pinned ~6 d; ω missing from twin report) |

**Shared findings (round U):** contingency gates must be sized on a measured Seamless effect (gates shut at r ≈ 0.05; U2's fixed alternative drifts negative) (CU2); mirroring partners break bitwise closed-loop claims, report as a size (CU2); dither signs iid per event (CU2); met share against a matched null (CU2, U1, U4); his reaching counts only with his answering (CU1); reconciliation always his initiative (U1, U2, U3; CU1); giving up must reach need-free behaviour (U3; CU1); reunion intensity bounded but growing with absence (CU1); words as a source of hope (CU1). Grafts suggested: U1's escrow widely and into U3; U2's displacement into U1; U2's time keys into U4 (his words, read time only); U3's ageing for long longing.

**New operator questions (round U, recorded, undecided):** may she begin a reconciliation (return.route probe); his reaching counted only with his answering; reunion growing with separation; souring re-engaging elsewhere, sour.source; hope from his words; depth.met (shared fights); may a new tie thin an old one's depth (U3); spillover on hard days only (U2); contact at s_ans = 0 on answers gating attention alone; may hope colour recall (U4 §6.2).
