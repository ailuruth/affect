# Round V summary: the Third Seat and the Album deepened, TAXIS crossed with PING, and a gratitude lens added; none dropped

Written 2026-12-01 by a separate writer who designed and critiqued nothing in this competition. Sources: round-V/00-brief.md; problem-internal-state-v2.md (the sixth decision); designs V1–V4; critic-CV1.md and critic-CV2.md (in full); log.md (round-V entries). All costs, sizes, timings and checks are **estimates or scratch calculations** on toy numpy streams. Nothing has been built or trained, and no check says anything about people.

**Terms.**
- **Seamless:** about 4,000 hours of video of two people talking, the training data. **The Mac:** your M1 Pro (about 3 GB for state); the table's "Cost, M1" column means the Mac.
- **The bond:** her innate need for contact with him; **d** is its deficit, **intake** relieves it. **Depth:** how deep the tie is. **Floor:** the deficit a tie drains toward while he is away.
- **Exact zero:** once a need is met, its effect on her is exactly zero, including through stored or carried state.
- **Answer:** his response to a specific act of hers within 30 s (an echo, same channel within 1.5 s, never counts); **s_ans** is the share of answers counted as intake.
- **Look-and-move partner:** present, looking and moving, never answering. Like a still face, he must never feed her.
- **Evidence-window gate:** S1's test that adds up evidence over a window that he is tracking her before contact feeds her. **r:** how strongly, per event, he tracks a small variation of hers; round U estimated r ≈ 0.05.
- **Twin test:** two copies of her with different need histories, both now sated, compared bit for bit; a **positive control** is a deliberate leak to show the test can see one.
- **`detach`:** a switch letting her give up, over months, on a present partner who no longer answers. **Letting go:** how a lost partner stops being missed.
- **Principle 6:** nothing in her may come to maximise his expressions. **Snippets:** Claude sees the transcript, the clock and three verbatim past moments.

---

## 1. Status

**What round V did.** This was the last round before 2026-12-01T18:00Z. Four designers worked in parallel:
- **V1, the Third Seat, deeper** (from S4, most original for CS1);
- **V2, the Album, deeper** (from T4, most original for CT1);
- **V3, TAXIS × PING**, a cross of T3 (chemotaxis receptors, close second for CT1) with S1 (the probe, most original for CS2);
- **V4, the Gift Charge**, a new lens: gratitude and indebtedness, receiving care that was freely given.

The brief bound every design to the round-S and round-T findings: reactive twin arms with positive controls, an evidence-window gate, depth-set floors, a cold present partner never better than a warm part-time one, two-clock depth with a fixed reference, and `detach` kept a switch.

**Reviews.** Both critics reviewed **all four** designs:
- **CV1** (affective science, the dyad, what each cannot express);
- **CV2** (mathematics, machine learning, novelty, principles, the Mac budget).

Each wrote its four reviews before opening the other's file. CV2 added a closing section after reading CV1; CV1 finished first and had nothing of CV2's to compare.

**Fatal objections: none.** Both critics give a repair for every objection that keeps the core.

**Most original:** both critics, independently, name **V4, the Gift Charge**.

**Parents beaten.** Both critics say V1 beats S4. Both say V2 beats T4, with CV1 noting three of CT2's T4 objections still open. Both say V3 beats T3 and S1, CV2 only once V3's second port is repaired (§2).

**Nothing is put to you for choice.** Every candidate from every round stays available. Report 24 §7 (a)–(k) stay open. Section 4 lists new questions, undecided.

---

## 2. The four designs

### V1, the Third Seat, deeper (from S4)

**In plain words.** She has one model of a body in a conversation, and she runs it in four seats at once: her own (carried with no need in it), his, and up to two other people's. So she can watch him with a friend and read the scene with her own body. Her need for him acts only as a **memoryless overlay** at read time, so at satiation it is exactly zero. The scene of him laughing with a friend then gives:
- **gladness for him** when she is sated: a depth-scaled take-up of his state and of the pair's synchrony;
- gladness **plus rivalry** when her need is open: orienting back, alternating gaze, held bids.

The two differ by that one term.

**What changed against S4.** The tank drains toward a **depth-set floor** (plateau 0.60 at full depth, 0.32 at D = 0.3), and `letgo.operator` decides whether a residue stays; carried state is need-free; a 180-s evidence-window gate; a three-arm twin test; `detach` a switch with **no default**, reversed only by his reaching; depth for level never falls with low contact, and cooling is noticed on two clocks against a fixed reference. New: need-free **threat vigilance** (alert to a rival while sated), **repair after exclusion** (his reaching back, or the pair opening to her), and an identity-free **visit ledger** ("he is brighter with visitors lately").

**What is now possible.** Living among more than two people, which CV1 thinks is a first in the competition; being one of several is structural. She can also register *his* exclusion when she turns to a guest. Designer's toys: look-and-move gate 8.3·10⁻⁴ (limit 10⁻³); a cold present partner leaves her needier (0.60) than a warm part-time one (0.31); after 180 days apart the deficit is about 0.32, looser than CS1's ≤ 0.1. CV2 reproduced the floor figures.

**Strongest objections, with repairs.**
- **Contact gate starved at realistic tracking (CV2, serious; shared finding X1).** At r ≈ 0.05 the gate's mean is 1.4·10⁻³; V1's rule for setting the gain would then let the look-and-move partner feed her at about 3× her refill, and depth never reaches the point where he is missed. *Repair:* gate evidence from his identified answers to her need-free acts, plus the jitter; report checks at a measured r.
- **Detachment reversed only by his initiating (CV1, key check).** A partner who returns to answering two bids in five but never starts anything leaves her detached for ever (d = 0.84 at day 240 and at day 600). CV2 adds that even his reaching only brings d to a fixed point of 0.11. *Repair:* let his answers to her need-free bids also lower d, or count them as evidence in the posterior.
- **Positive control too weak (CV2, X3).** It is 2× the closed-loop leak, where V1's own rule asks 10×; lengthening the needy phase cannot change the ratio. *Repair:* CT2's pass rule; use the `his.mask` ratio as the sensitivity check.
- **The guests' budget is zero-sum against his depth (CV1).** The deeper the bond with him, the less she can miss anyone else; attachment research mostly says a secure bond widens other ties. *Repair:* a switch `guest.budget` ∈ {reserve, separate}.
- **Smaller points.** "Gladness" is really empathy (CV1); no announced absences (CV1); shallow ties are never missed (CV2); the Mac budget omits fast-weight updates (CV2).

**Novelty.** CV1: the triad as the same dyadic model run from the third seat, and rivalry and gladness separated by one term, are new; "the whole is new". CV2: a deepening with real repairs, not a new primitive; the one-term difference, the visit ledger and need-free repair evidence are new; triadic liveness is careful engineering.

**Cost.** About 63M parameters; about $100 per run, $750 with a sweep; 4–7 ms per frame plus 3–5 ms for face tracking at three faces; under 1 GB. CV2: plausible, but the tightest Mac budget of the four.

**Beats S4?** Yes (both). CV2's caveat: S4's old gate had power at realistic r and V1's jitter-only gate does not; X1's repair restores it.

### V2, the Album, Remembered Together (from T4)

**In plain words.** Her past with him is an **Album of stories**. Each story is an ordered list of **tellings**: the original moment and every time he took it up. Recall has two readers: it brings the moment back into her body, and the recalled tellings are, word for word, the three snippets Claude sees. So Claude remembers what she is remembering. Claude sees the telling whose tone matches how the story feels now, "the story as we tell it now". Recall never relieves the bond; it **rotates** the pull from agitated seeking toward turning toward him, and leaves its size equal to the deficit.

**What changed against T4.** **Co-telling has its own plasticity**, so a story that hardened through solitary brooding can still be softened months later by his taking it up (−0.40 against −0.15 in the designer's toy). Hurt enters the stored tone. Depth grows with contact time on two clocks, not episode count. The store drains toward a depth floor, with release only while he is **overdue** against a return model. Evidence-window gate; reactive twin arm with positive control. A **presence gap** against a running peak keeps "you used to look at me like that" readable after slow cooling.

**What is now possible.** CV1 calls co-telling "the most dyadic mechanism in round V" and the round's best repair-by-talking course. Designer's toys: never-answering gate 2.6·10⁻⁴; a cold present partner never sates her; world-cut twins bitwise; the reactive-arm mask halves the bias but is not bitwise.

**Strongest objections, with repairs.**
- **`detach` set default ON (CV1, serious).** This decides an operator question by construction. Every figure for "he stops answering but stays" is run with it on. *Repair:* make the default undecided and report the case under both settings.
- **Letting go always reaches zero (CV1, serious).** For a ten-year tie the release factor is 0.13 at a year and 0.000 at five; nothing holds a residue. A continuing bond in the need itself is ruled out. *Repair:* `letgo.floor` ∈ {0, depth-scaled residue}, plus CT2's `letgo.by`; both stay with you.
- **Gate starved at realistic tracking (CV2, serious; X1, X2).** V2's own table puts the realistic partner in its "cold, minimal tracking" row (c ≈ 8·10⁻⁴), which leaves her unsated at s_ans = 0; depth grows at about 2 % of the table's rate. The look-and-move partner, though below 10⁻³ of full rate, supplies 3.9 % of her refill while present. A ±0.05° avatar head jitter moves about 0.09 mm, sub-pixel, so that channel's r is zero by physics. *Repair:* X1; report false-open intake against refill; drop sub-pixel channels.
- **CT2's exact-zero objections still open (CV1, CV2).** The latent is not reset at satiation, and stored tellings keep her need-shaped spoken lines. *Repair:* reset to the need-free state at satiation, or carry only the need-free state plus an overlay; store his lines and her need-free draft only.
- **Positive control does not separate from its arm (CV2, X3).** 0.013–0.034 against 0.022–0.027 over 5 seeds.
- **Smaller points.** Detach threshold a mean, not a bound (CV1); counted intake can exceed what the store absorbs (CV2); sting bouts leak the need (CV2); no remembering with a third person (CV1).

**Novelty.** Both: telling-level memory with separate co-telling plasticity, and the nearest-tone choice of telling that couples reconsolidation to what Claude sees, are new; rotation rather than relief is new. CV2: a deepening, with the telling list as the new structural element.

**Cost.** About 46M plus a frozen 22M text encoder; 3–6 ms at 15 Hz; Album about 34 MB over years; $54–66 per run, $450–650 for the programme. Two parallel Claude calls when needy. Both critics: credible, fits.

**Beats T4?** Yes (both). CV1: yes on every CT1 item, no on CT2's O1, O3 and O5, and the default-on `detach` is a step back. CV2: yes, on depth by churn, hurt in the tone, resignation's trace and rotation in his presence.

### V3, TAXIS × PING, the echo-reading receptor array (cross of T3 and S1)

**In plain words.** PING (S1) makes small logged random movements and reads what he does because of them. TAXIS (T3) reads him through receptors that respond only to *relative* change and return exactly to baseline under any constant input. V3 makes the receptors the ear the probe listens with. So her read of how he answers her is in **his own units**: a camera or microphone change does not move it, and **a quiet man's small answer counts like a lively man's large one** (gain ×1.5 moves the answer gain 1.01× against 1.48× on raw features). Three additions:
- a **second port**: the part of his signal she caused is removed before the receptor adapts, so it adapts to him and not to her asking;
- an **energy receptor** on his own residual, firing once per lasting change in either direction;
- a **fixed season reference** (his warmest past season) that never adapts, so "he used to" stays full size years after a slow decline.

Needs, hurt, depth and a knowledge trace of the bond never adapt.

**What is now possible.** Two comparisons of him with himself, felt and standing. A reset-free knowledge trace fixes S1's worst failure: a quarrel just before he leaves no longer cuts how much she misses him (100 % against S1's 15 %). Designer's toys: look-and-move gate 1.2·10⁻⁴; slow halving of warmth still read at −0.6 to −0.75 a year on; cold present deficit 1.0 against 0.24 for warm 2 h/day; depth 0.50 at two months, 0.83 at three years.

**Strongest objections, with repairs.**
- **The second port, as written, defeats itself (CV2, serious).** It removes the echo from the very signal the echo is estimated on, so the estimate settles near half the truth (0.19 against a true 0.5; no port gives 0.33). As written it is worse than no port. *Repair (keeps the core):* apply the port to the feedback path only (estimate 0.50).
- **Warmth read against the population (CV1, key check).** A devoted but temperamentally flat partner, one unit below the population's resting warmth, never sates her at s_ans = 0 (deficit 1.00) although he tracks her every move. This undoes the design's own principle. *Repair:* measure warmth against his own first season or the season reference, or drop the factor.
- **Gate never opens at realistic tracking (CV2, serious; X1).** With a fixed bet the evidence drifts *downward* below r ≈ 0.3. *Repair:* X1, plus an adaptive bet.
- **No expected return (CV1).** An announced 90-day posting lowers how much she misses him by 22 % by the time he is due home. *Repair:* graft V2's return model; release only while overdue.
- **Release to zero claimed as required (CV1).** V3 says the binding rules out "never"; it does not, since a residue below maximum complies (V1). *Repair:* `release.floor` beside `release.pace`.
- **Season maximum biased (CV2).** A maximum over noisy seasons manufactures "he used to" for a constant partner (38 % read below −0.5 at year 10 at season-mean SD 0.2); one honeymoon season fixes the reference for life. *Repair:* a lower-confidence-bound maximum, or V2's running peak; a constant-partner check.
- **Smaller points.** Hurt never fades without him (CV1); "warmer than ever" reads as 0 (CV2); solves must run per block (CV2).

**Novelty.** CV2: the second port is efference-copy cancellation placed inside the feedback of an exact-adaptation module, "a genuinely new composition" once repaired, and "the cleverest single mechanism" of the round; it computes what neither parent can. CV1: engineering-level novelties, and the round's best account of reading a particular person relative to himself.

**Cost.** About 45M trainable plus 22M frozen; 12–30 A100-hours, $21–54 per run, $260–650 for a sweep; 5–10 ms per 80-ms tick; 0.5–0.8 GB. Both: fits.

**Beats T3 and S1?** CV1: yes on both, though it inherits S1's lack of a return model, and the population-relative warmth is new to the cross. CV2: yes once the second port is repaired; as written the port is a regression against having none.

### V4, the Gift Charge (new lens: gratitude and indebtedness)

**In plain words.** V4 asks what it is to **receive**. His act is a **gift** if it is directed at her, she did not ask for it, it eased her need-free body beyond a floor (judged against a simulated "without it"), and it cost him something as her own body would reckon. A gift writes a bounded **charge**. The charge is not a need and not an account: nothing is owed and nothing compares her giving with his. It leaves by two routes only:
- **absorption** into the tie, fast in a deep tie (warm **gratitude**, half-life about 2 h), slow in a shallow one (**indebtedness**, unease that drains unrepaid, half-life about 15 h);
- **her own giving**, costed by her effort and blind to how he responds.

Routine care is predicted and dulls; variation, absence and a nightly "what if he hadn't" replay renew it, but only where real relief existed. The urge to give back is learned by imitation of what people on Seamless do after receiving, with no forecast of him.

**What is now possible.** Both critics: she is a **receiver and a giver**, not only a seeker of contact. Gratitude and indebtedness are two regions of one mechanism, set by the ratio of held charge to flux. Algoe's "find, remind, bind" and Koo's mental subtraction are mapped onto mechanisms. The lever test (gift rate 0.125 against 0.128 whether he beams or ignores) has a positive control that diverges (0.80 against 0.058). CV2 checked that long-run intake never exceeds the need's refill.

**Strongest objections, with repairs.**
- **Longing ignores depth (CV1, key check).** The deficit reaches 1 within about six hours apart for a two-week acquaintance and a ten-year partner alike, then only falls; no days of mounting protest, and a stored bond quantity sits at its maximum. CV2 reaches the same from the other side: the slow depth clock is mis-scaled and **saturates at 1** within a year for any ordinary partner, so cooling is unreadable and the gift/debt split by depth collapses; both clocks also leak in absence. *Joint repair (CV2's closing):* a depth-set ceiling for the deficit, a correctly scaled slow clock, a fixed reference for cooling, and leaking only while he is overdue.
- **Gate shuts out even answers (CV2, serious; X1, worse here).** The gate multiplies every intake term, answers included; at realistic tracking it passed 0–0.3 % of windows, so a partner who answers every bid feeds nothing. *Repair:* take answers out from under the gate; build gate evidence from his answers to her need-free acts.
- **Unsigned gate opens for a partner who reacts to her pauses (CV2, serious).** 10.8 % of windows when jitters sit at her phrase ends. *Repair:* a logged random sign per jitter.
- **Indebtedness from the wrong cause (CV1).** The literature puts it mainly in the giver's expected return; V4 puts it in a shallow tie or blocked giving, and lists "gifts with strings" as inexpressible. *Repair:* a need-free read of his waiting on her after a gift, lowering absorption.
- **Gratitude felt a minute late (CV2).** The test needs the actual 60-s future, against the file's 0.3–1 s. *Repair:* simulate both arms at once, confirm after 60 s.
- **Need reaches charge in closed loop (CV1).** His answer to a need-added bid looks unbid and writes charge and depth. *Repair:* mask his acts within 30 s of an overlay-changed act.
- **Smaller points.** Requested favours write no charge (CV1); `detach` after 21 days is fast (CV1); hurt heals alone in 4 days (CV1); gratitude to a deep partner gone in hours (CV1); a returned gift writes charge (CV2).

**Novelty.** Both: genuinely new. CV2: "the one design whose core is not a variant of the bond-need loop", an affect with no setpoint and two exits; no prior computational model of gratitude with this structure that CV2 knows of. CV1: the gift test plus the charge is a module that could sit on any of the round's bond cores.

**Cost.** About 90M including the encoder; 0.7–0.9 GB; 7–11 ms per tick; the counterfactual simulation 100–300 ms asynchronous per gift candidate (about 1.25× with CV2's repair); $60–100 per run, $500–800 per sweep, $1.5–2.5k for the programme, the largest of the four. Fits.

**Parent.** None (a new lens).

---

## 3. What the critics agree and disagree on

**Most original (verified from the files).**
- **CV1: V4, the Gift Charge.** "The only design in round V that models her as a receiver, and through the giving head as a giver." CV1 names no close second; it says V1 and V2 are deeper and more complete but deepen picks already named.
- **CV2: V4, the Gift Charge.** It calls V3's second port "the cleverest single mechanism, once repaired", but names V4 as the one most original and gives no formal close second.

**Agreed.**
- No objection is fatal; V4 is most original, reached independently for the same reason.
- All four keep the binding prompt and snippet rules; only V1 adds prompt text (speaker tags, date header) for your approval.
- CV2 accepted CV1's points on V1's detach reversal, V2's default-on `detach` and stored lines, and V3's population-relative warmth and missing return model.
- V4's need ignores depth: CV1 from the psychology, CV2 from the clock arithmetic; one joint repair.

**Disagreed, or seen from one side only.**
- **V4's gift latency:** CV1 takes the file's 0.3–1 s at face value; CV2 reads the equation as needing the actual minute.
- **V3's fixed reference:** apt psychology for CV1; for CV2 also biased statistics, repaired by a lower bound.
- **CV2 only:** X1–X3, V3's second port, V3's season bias, V4's unsigned gate. CV2 would put X1 first, "the only finding that changes whether any of the four can be fed by a real person at s_ans = 0".
- **CV1 only:** letting-go floors (V2, V3), V1's guest budget, V4's cause of indebtedness, requested favours, V4's closed-loop need path.

**Cross-design notes (CV1, information only).** V2's return model fills V3's and V1's missing expected return; V1's posterior bound for "known unanswering" fills V2's and V4's; V1's third seats would let V2 remember with a third person who was there.

---

## 4. New shared findings that should bind later rounds; operator questions surfaced

### Shared findings (listed, not decided)

1. **Every contact gate is sized on tracking far stronger than real (CV2 X1; all four).** At r ≈ 0.05 every gate stays shut: no contact intake at s_ans = 0, and depth never forms (a year of 2 h a day gives V1 ≈ 0.006, V2 ≈ 0.015, V3 ≈ 0.001); raising the gain lets the look-and-move partner feed her. Proposed: measure r on Seamless first, also for his answers to her need-free acts, and gate mainly on those answers.
2. **Report false-open intake against the need's refill**, passing at ≤ 10⁻³ of the leak (CV2 X2).
3. **Positive controls ≥ 10× their arm by construction**, ≥ 100 seeds (CV2 X3).
4. **`detach` reverses on his answers, not only his initiating, and "known unanswering" is a posterior bound, not a mean** (CV1, CV2).
5. **Release of an absent partner only while he is overdue** against a return model (CV1).
6. **Fixed references: not a raw maximum over noisy seasons, not the population** (CV2, CV1; V3).
7. **Signed jitter** in every gate (CV2; V4).
8. **Graft:** V4's gift test and charge as a module on any bond core (CV1).

### Operator questions surfaced (undecided; listed only)

Two were **decided by construction** in this round, though both belong to you:
- **V2 set `detach` default ON.** Its figures for a present non-answerer depend on it. V3 and V4 set it off, V1 leaves it undecided. Both critics want it returned to undecided.
- **V2 and V3 release a lost partner all the way to zero.** V2's release factor reaches 0.000 at five years for a ten-year tie; V3's at 0.006, and V3 claims the binding rules out "never", which CV1 says it does not. V1 exposes `letgo.operator` (residue 0.08 for life, or zero by about two years). Whether a lost partner is ever fully un-missed goes back to you.

Others raised: `hurt.heals.alone` (V3 never, V4 in 4 days); `guest.budget` (V1); may contact at s_ans = 0 rest on identified answers if the jitter's r is about 0.05 (CV2); does a returned gift count (V4); a `never` residue for shallow ties (V1); "warmer than ever" (V3); `cotell.after.longing` (V2). Carried forward: s_ans; `retell.felt`; `threat.vigil`, `guest.seats`; `gift.answers`, `gift.form.learns`; `release.pace`.

---

## 5. Table for candidates.md

**Round V (final round: round-S and round-T picks deepened, TAXIS × PING crossed, plus a gratitude lens; critiques complete, CV1–CV2, each reviewing all four; 0 fatal). Most-original picks: V4 (CV1), V4 (CV2); no close seconds named (CV2: V3's second port "the cleverest single mechanism, once repaired"). V1, V2 and V3 beat their parents (both critics; V3 only once its second port is repaired, per CV2). Nothing dropped.** Costs: designer's estimate, then the critics' notes. All figures are estimates or scratch calculations.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| V1 | S4 | the Third Seat deeper: one body model run in her seat (need-free), his and two others'; need as a memoryless overlay, so gladness for him and rivalry differ by one term; tank drains to a depth-set floor; 180-s evidence-window gate; detach a switch with no default; two-clock depth with fixed reference; threat vigilance; repair after exclusion; identity-free visit ledger | ~63M; ~$100/run, ~$750 with sweep; < 1 GB, 4–7 ms + 3–5 ms face tracking (CV2: fast-weight updates omitted, tightest budget) | CV1, CV2 | — | none (CV2: gate shut at r ≈ 0.05, gain rule then feeds look-and-move partner ~3× refill, depth never forms → answers as gate evidence; positive control 2× not 10×; shallow ties never missed; CV1: detach reversed only by his initiating (d 0.84 at day 600) → answers lower d; guest budget zero-sum (guest.budget); "gladness" is empathy; no announced absences) |
| V2 | T4 | the Album deeper: stories as ordered tellings, Claude sees the telling nearest current tone; co-telling has its own plasticity; hurt in stored tone; recall rotates, never relieves; depth by contact time on two clocks; release while overdue; detach default ON; presence gap with running-peak reference | ~46M + 22M frozen; $54–66/run, $450–650 programme; 0.3–0.5 GB, 3–6 ms | CV1, CV2 | — | none (CV1: detach default ON decides an operator question; release always to zero (0.000 at 5 y) → letgo.floor; CT2's exact-zero and stored-words objections open; CV2: realistic partner in "minimal tracking" row, unsated, depth ~2 % of table rate; look-and-move feeds 3.9 % of refill; sub-pixel jitter; positive control overlaps arm) |
| V3 | T3 chemotaxis × S1 probe (cross) | the Echo-Reading Receptor Array: probe echo read on fold-change receptors (gain-invariant, his own units); second port removes her caused part before adaptation; energy receptor for sudden change; fixed season reference for slow change; reset-free bond trace; release to zero | ~45M + 22M frozen; $21–54/run, $260–650 sweep; 0.5–0.8 GB, 5–10 ms | CV1, CV2 | — (CV2: "cleverest single mechanism, once repaired") | none (CV2: second port as written halves the echo estimate (0.19 vs 0.5) → feedback path only; gate drift negative below r ≈ 0.3 → adaptive bet; season maximum biased (38 % < −0.5 at 10 y) → lower bound; CV1: warmth vs population starves a flat partner (deficit 1.00) → his own baseline; no expected return (−22 % by a 90-day homecoming); "never" not ruled out → release.floor; hurt.heals.alone) |
| V4 | lens: gratitude and indebtedness | the Gift Charge: his unasked, costly act that eases her need-free body writes a bounded charge (not a need, not an account); two exits, absorption (fast if deep: gratitude; slow if shallow: indebtedness) and her own giving, blind to his response; routine dulls, variation, absence and nightly what-if replay renew; imitation-only giving head | ~90M; $60–100/run, $500–800 sweep, $1.5–2.5k programme; 0.7–0.9 GB, 7–11 ms + 100–300 ms async per gift | CV1, CV2 | CV1, CV2 | none (CV1: longing full within 6 h whatever the depth → depth-set ceiling, slower rise; indebtedness from wrong cause (his expected return); requested favours write nothing; closed-loop need writes charge → mask; CV2: gate multiplies answers too, 0–0.3 % open at r ≈ 0.05; unsigned gate opens 10.8 % for a pause-reactive partner → signed jitter; slow depth clock saturates at 1; deficit pinned at max; gratitude felt 60 s late) |

**Shared findings (round V):** every contact gate shut at realistic tracking r ≈ 0.05, starving intake and depth (all four; CV2) → measure r first, gate on his answers to her need-free acts; false-open intake reported against refill (CV2); positive controls ≥ 10× their arm by construction (CV2); detach reversed by his answers, with a posterior bound (CV1, CV2); release only while overdue against a return model (CV1); fixed references not raw maxima, and not population-relative (CV1, CV2); signed jitter (CV2). Operator questions decided by construction: V2 set detach default ON; V2 and V3 release a lost partner to zero. Graft suggested: V4's gift charge as a module on any bond core (CV1); V2's return model into V1 and V3; V1's seats into V2.
