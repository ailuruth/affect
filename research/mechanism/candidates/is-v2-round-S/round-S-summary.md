# Round S summary: PING and the Stake deepened; a songbird's tutor and a third seat added; none dropped

Written 2026-12-01 by a separate writer who designed and critiqued nothing in this competition. Sources: round-S/00-brief.md; problem-internal-state-v2.md (sixth decision); designs S1–S4; critic-CS1.md and critic-CS2.md (in full); log.md entries on round S. All costs, sizes, timings and checks are **estimates or scratch calculations** (numpy toys by designers and critics, with their own constants). Nothing has been built or trained.

**Terms.**
- **Seamless:** about 4,000 hours of video of two people talking, the training data.
- **The Mac:** your M1 Pro (state within about 3 GB). The table's "Cost, M1" column means the Mac.
- **The bond:** her innate need for contact with him. **Intake** relieves it. **Depth** is how much life they have had together; a binding rule says depth sets how much she misses him, while expectation of his return shapes only *when*.
- **Exact zero:** once a need is met, its effect on her behaviour is exactly zero, including through anything stored or carried forward (**carried state**). The **twin test** compares her with a never-needy twin, bit for bit.
- **Echo and answer:** an echo is his same-channel response within 1.5 s and never counts. An answer is another response to a specific act of hers within 30 s. **s_ans** is the share of answers that count as intake.
- **Still face:** he is present and looking but does not answer. It must never raise her long-run intake. A **look-and-move partner** is a still face who also glances and moves, but never answers her.
- **Liveness pass:** a running statistical bet (an **e-process**) that he is a live person reacting to her, not a recording; it must clear a strict threshold of 10³. **Escrow** holds intake until the pass, so a known partner is credited late rather than never.
- **Letting go:** a long absence must eventually lower the missing; no deficit may be pinned at its ceiling for good.
- **Principle 6:** nothing in her may come to maximise his expressions (become a **lever** on his face).
- **Switch:** a setting left for you to decide later; nothing here decides one.

---

## 1. Status

**What round S did.** Two designers deepened the round-P picks:
- **S1, PING deeper** (from P3, active sensing; most original for both CP1 and CP2);
- **S2, the Stake deeper** (from P4, trust and betrayal; close second for CP1).

Two opened new directions:
- **S3, Birdsong: the Tutor Step**, a new primitive from vocal learning in songbirds (memorise a tutor's song, babble, match output to the memory, crystallise);
- **S4, the Third Seat**, a new lens: jealousy, compersion and other people in his life (the triad, not the dyad).

**Reviews.** Two critics, each of whom reviewed **all four** designs and ran their own numpy toys:
- **CS1:** affective science, the dyad (and the triad), what each design cannot express.
- **CS2:** mathematics, machine learning, novelty, principles, the Mac budget.

Every design has two reviews. CS2 added a section after reading CS1; CS1 could not compare (CS2's file did not yet exist).

**Fatal objections: none.** Both critics give a repair for every objection that keeps the core idea.

**Most original:**
- **CS1: S4, the Third Seat.** CS1 adds that on novelty of the operation alone it would place S3's Tutor Step first; it names S4 because "what it lets the engine feel is the larger step".
- **CS2: S1, PING deeper**; close second **S4**.

**Parents beaten.** Both critics say S1 beats P3 and S2 beats P4. CS1 calls S2's win "clear"; CS2 calls S1's "clear". CS2 places the new defects in the new parts; CS1 calls S1's alarm effect on missing (below) "a regression introduced by the alarm, with a one-line repair".

**Nothing is put to you for choice.** Rounds continue until 2026-12-01T18:00Z. Every candidate from every round stays available. Report 24 §7 (a)–(k) stay open. Section 4 lists questions, undecided.

---

## 2. The four designs

### S1, PING deeper (from P3)

**In plain words.** She learns who he is by acting on him: tiny, random, logged nudges in her face and voice (**probes**), too small to see, whose echoes in him she measures. S1 turns this into a need. **Curiosity about him** is the information about him still worth its cost. When nothing more is worth finding out, curiosity is exactly zero, and that is the same moment she stops probing (the designer's Proposition E; CS2 checked that the two share one threshold). No other need gates it: a lonely her does not probe more, a tired her not less.

**What changed against P3.** Every CP1 and CP2 objection has a numbered response (24 in all):
- letting go now happens, and the bond's level is set by depth and by how well she knows him;
- hurt is sized by depth;
- liveness at 10³ with escrow, and a contingency gate that does not feed a still face;
- probes are kept out of the predictor.

**What is now possible.**
- **A change in him reopens her attention, whichever way he changed.** A sign-blind alarm on surprise resets what she knows, so probing restarts (the region *searching*) and stops again once he is known. Warmer and colder changes trigger alike.
- **One visible act of curiosity:** a questioning look or an asked question, at random times, so that it is itself a fair measuring instrument. It goes to zero once he is known.
- **A path-by-path proof that probing can never become a lever on his face.** Only a small second-order effect remains, bounded and audited live.
- **Knowing him well as a state:** an evening with a known partner costs her less effort than one with a stranger (a testable prediction). "Known" and "deep" are two numbers on two clocks: a long partner after a month apart is deep and stale.

**Strongest objections, with repairs.**
- **A change in him lowers how much she misses him (both critics, found separately).** The alarm resets the store that also sets the bond's level. CS1's toy: an alarm 1 minute before he leaves leaves her missing him at about 15 % of the no-alarm level for as long as he is away (5 minutes before: 55 %). The common case is a quarrel, then he walks out. *Repair:* the bond reads a knowledge trace the alarm does not reset; add a test that a forced alarm before parting leaves the 7-day deficit within 2 % of the twin's.
- **Noise feeds the bond (CS2).** "Unprompted warmth" takes the positive part of a zero-mean residual frame by frame, so pure noise feeds at about 0.4 SD, including from a look-and-move partner. CS1 adds that warmth aimed at a phone call or a guest feeds too. *Repair:* average over 60 s before taking the positive part (0.4 → 0.014; with a 3-standard-error ramp, 2 × 10⁻⁵), gate by contingency, and aim it at her with S4's attention estimate.
- **The alarm reads his answers to her need-driven bids (CS2).** With six extra bids a minute that he answers strongly, a needy twin fires 73–93 alarms in 2 hours, the never-needy twin none. *Repair:* mask the 30 s after any need-changed act; report the closed-loop size.
- **Weak liveness for a reserved partner (CS2).** The designer's toy passed only 9 of 60 unwhitened one-hour sessions; CS2 finds a reserved partner (gain 0.3) passes 5 of 60, and with escrow forfeited at session end he might never feed. *Repair:* adaptive betting on the whitened residual, one e-process per day at 10³, escrow carried across the day's sessions.
- **What it cannot express (CS1).** Non-answers never hurt, so protest never becomes despair; sustained interest in a long-known partner (repair: a topic dictionary, so new things he brings reopen curiosity); depth grows from presence alone. Smaller (CS2): answers to her questions count as intake; read-back through a nonlinear renderer is not exactly need-free.

**Novelty.** CS2: "No other candidate in the repository has a need whose satiety is a theorem about information" (the optimal stopping set of experimental design). CS1: a sign-blind reset, a visible act that is an instrument, familiarity as unspent effort. Borrowed: CUSUM, information-gap curiosity, e-processes, and P3's parts.

**Cost.** About 70M parameters (48M trainable plus a 22M text encoder); 10–25 A100-h, $18–45 per run (CS2: the backbone needs only 1.5–3.7 A100-h, so this is conservative); 0.5–0.8 GB, 6–11 ms per 80-ms step. Fits.

### S2, the Stake deeper (from P4)

**In plain words.** Trust is a **library of versions of him**, learned answer by answer. Each answer is weighted by how much she put in his hands (the **stake**: how much her body would change by what he does). A betrayal becomes a version of him the library can return to. Her willingness to risk is a tilt that is exactly zero when she is sated.

**What changed against P4.**
- **Leave-only switching:** a switch always leaves the current version of him, choosing a target by how many answers it has absorbed. This repairs two failures at once: mild coldness after a betrayal is read as possible coldness, fading by evidence (+0.35, +0.26, +0.06 after 20, 100 and 400 warm answers), and the morning prior on "the him who did that" after months of warmth is 0.007, not P4's 0.43.
- A night apart keeps what she knows (a per-day absence hazard learned at reunions); the stake no longer reads her need; hurt capped below the bond's closure level (h_max about 1.05, CS2 checked); level by depth; a slow letting-go law.

**What is now possible.**
- **Small risks first,** growing as stakes are met; **shattering** by one deep breach; vigilance that fades only by evidence, key by key ("I believe him, but I check").
- **Forgiveness without forgetting:** his own stakes (apologies, risks he takes) release her hurt, while the record of the breach stays.
- **Broken routines as breaches:** her waiting is a stake; his lateness beyond his usual spread is a cold answer. "You said you'd be there" with no parser.

**Strongest objections, with repairs.**
- **The breach memory dissolves (both critics, from two angles).** S2 does not say how versions of him are updated online. Under CS2's soft update the breach version absorbs the first warm answers (mean −2.5 → about −0.15 in 20 answers); with a nightly merge vigilance is +0.35, −0.05, −0.02 (gone by 100 answers, not 400), the reunion prior is 0.17, not 0.007, and a repeat breach goes to a new version (0.84), not the old (0.06). CS1's toy: the *label* stays cold while the *predicted chance of coldness*, which drives behaviour, is normal by 100 answers. *Repair:* state the filter; update parameters only from confident nightly assignments; freeze the breach version and keep it out of merges; report vigilance on predicted coldness.
- **A look-and-move partner feeds (CS2), and so does activity aimed at others (CS1).** His own speech and movement count as contact with no contingency factor and no direction. *Repair:* S1's contingency gate and S4's attention estimate.
- **Apologies never wear thin (CS1).** Every stake of his releases hurt at full rate, whatever followed his last apology; the breach, apology, honeymoon cycle cannot be learned. *Repair:* scale forgiveness by his record (did change follow his past big stakes?), as a switch `forgive.record`.
- **Smaller:** a stonewall and a cold answer are one observation (CS1: a "no answer" key); no liveness power figure, escrow may expire first, the library drifts in closed loop, no daily-routine gate table (CS2).

**Novelty.** New (both critics): the stake as a counterfactual body change that sizes both information and hurt; vigilance that fades only by met stakes in that key; an absence hazard learned at reunions; waiting as a stake; separating "I misread him" from "I can't bear it". Borrowed: regime-switching models (leave-only is close to the explicit-duration HDP-HSMM, CS2), McCullough's TRIM. CS2: "The whole is new for an emotion engine."

**Cost.** About 110M parameters; about 55 A100-h, $110–330 per run with 3× contingency (CS2 checked $98 base); programme $1.0–2.2k; 0.8–1.2 GB; 8–13 ms per 66.7-ms frame, 18–26 ms with a gate open. Fits.

### S3, Birdsong: the Tutor Step (new primitive)

**In plain words.** A songbird memorises a tutor's song, babbles until what it hears itself sing matches the memory, then fixes the song. S3 makes that one operation: she learns to produce stored **templates** (his laugh contour, her own motifs) through a body she has no gradients for (Kokoro and the avatar). Random variations are credited **slot by slot** (syllable by syllable) through an alignment, so it works at any tempo; each slot closes at its own noise floor and reopens when its target moves. The error is her own read-back against the template, never his reaction.

**What is now possible.**
- **Four state axes that need no names:** how far he matches his usual self ("he is not himself"); her own variability (composed against restless); her match to herself ("off my own song" after hurt or fatigue); which parts of his day are overdue.
- **Adult plasticity as a response to a changed partner:** when his laugh changes, only the slots of her repertoire that tracked his reopen. Over years, a mechanism for partners' expressive convergence, slot-local and reversible (only with the switch `dialect.w` > 0).
- **A positive control for Principle 6:** the "cowbird path" (his reaction as reward on her song) is excluded and kept as an ablation.
- **Checks:** the designer's toy (slot-addressed 0.79 → 0.15; by frame, best 0.42) and CS2's re-run (0.08 → 0.000 against 0.14 → 0.19) agree the credit claim holds.

**Strongest objections, with repairs.**
- **The real voice and face cannot carry the learning (CS2).** About 1 real rendition per motif per night (17 minutes, not 13) means years per slot, so learning really runs by backprop through the learned plant model, which the Tutor Step claims to avoid. *Repair:* render offline at ≥ 5× real time (about 15 nights per slot), or call the Tutor Step the corrector of the model's error.
- **A cold partner who is often present keeps her less needy than a warm visitor (CS1).** Presence switches off the need's rise, and his undirected activity feeds. CS1's toy, mean need: warm partner 2 h a day 0.28; cold, barely contingent partner in the room 14 h a day 0.09. "Lonely in his presence" cannot be expressed. *Repair:* let the need's rise run always; aim his activity at her.
- **A look-and-move partner opens the contingency gate 15–73 % of the time (CS2),** at per-act false-identification rates of 0.01–0.10. *Repair:* S1's gate.
- **A presumed-live prior lowers liveness to 10² (both critics),** against the binding 10³. *Repair:* 10³ always, escrow to session end, one e-process per day.
- **At the default the relationship never reaches her song (CS1).** With `dialect.w` = 0 she only renders her own population song; with w > 0 she converges as much toward a partner who hurts her as one who delights her. *Repair:* weight convergence by depth × (1 − hurt).
- **Smaller:** a_u must be 0.95 at depth 1, not 0.57 (CS2); angry talk feeds like warm (CS2); templates written from recordings, crystallisation fixed, no longing for his laugh in particular (CS1).

**Novelty.** Both critics: credit addressed by template slot, learning through a non-differentiable renderer; per-slot closure and reopening. CS1: "At the level of the operation it is the newest in round S." CS2: Fiete–Fee–Seung perturbation learning with new slot addressing, "affective weight is thin" at `dialect.w` = 0.

**Cost.** About 45M parameters; about 46 A100-h, about $85 per run (CS2: $82); about 0.3 GB, 5–6 ms per 40-ms frame. Night: CS2's 17-minute real-plant block, or ≥ 5× real-time rendering, to be measured. Fits.

### S4, the Third Seat (new lens)

**In plain words.** The first design to leave the pair. Three objects:
- **The attention current:** where his attention goes among her, others and "elsewhere", read by running her *own* model of how she orients backwards.
- **The third seat:** her own body model, run in his seat and a guest's, so she takes up his good time with a friend.
- **The conserved leak:** each person has a tank; leaks come from one fixed budget split by depth. His share depends only on his depth; guests share only what is left.

**What is now possible.**
- **Jealousy and compersion as one scene that differs by one term.** Sated, the need's pull is exactly zero, so watching him laugh with a friend leaves only the shared good feeling (compersion); with a need open, the same scene adds her turning back toward him (rivalry). Testable, with a written ablation.
- **No guest can change how much she misses him or raise her long-run intake.** CS2 re-ran it: his leak 0.03125/h for 0–100 guests; guests taking 70 % of his evenings lowered intake from him, never raised it.
- **Exclusion only on evidence:** she bid and his turn went to someone else. Being occupied is never a slight. Sensitisation is sized by depth, saturates and decays.
- **Triadic liveness** (a live guest vs a television); rivalry is no lever (the answer predictor is triad-blind).

**Strongest objections, with repairs.**
- **The tank empties in two days and stays empty for good (CS1; CS2 endorses).** Depth sets only the leak's rate, not the level. CS1's toy: deficit 0.85 (the maximum) from day 2 to day 730, whatever the depth, so neither level by depth nor letting go holds. *Repair:* relax the tank toward a depth-set floor (budget properties survive); CS2's variant, a depth-scaled satiation band.
- **The need is written into the carried core (CS2).** The bond's pull enters the recurrent self state, the round-M leak. *Repair:* carry the state need-free and apply the pull only at read time.
- **A look-and-move partner opens the gate 9–56 % of the time (CS2).** *Repair:* S1's gate.
- **A sated her is never jealous, and a recurring rival is a stranger each visit (CS1).** *Repair:* a surprise in his allocation toward a live other becomes need-free vigilance without a bid (no pull, so exact zero holds: "secure but alert"); a slow, non-identifying trace of how much of him goes to others.
- **Triadic liveness has no randomised instrument (CS2).** The designer's looped false-pass rate (0.18 %) exceeds the bound a valid bet allows (0.1 %); a TV he reacts to might pass. *Repair:* both directions must pass separately; the 10⁴ fallback by default; a "laughs at a TV" test.
- **Smaller:** displacement is normalised (CS1); expectation learns answers to need-tilted bids (CS2, ~0.07); a weeks-scale depth clock lowers his leak 5 % (CS2). The speaker tags are fixed prompt text for your approval.

**Novelty.** Both critics: rivalry and compersion as one scene, one read-time term apart; attention read by inverting her own orienting model; a leak budget conserved across people. CS1 adds triadic liveness. CS2: "the first design in the record that can express the triad at all." Borrowed: simulation-theory readings with shared weights, divisive normalisation, mutual-contingency tests, mirror descent, betting e-processes.

**Cost.** About 62M parameters; 30–45 A100-h, about $95 per run (CS2: holds); ≤ 1.0 GB; 8–10 ms per frame plus 3–5 ms for three-face tracking. CS2: at S1's per-pass timing the five passes take 15–30 ms in series against a 33-ms frame; batch them or run seats at 15 Hz, and measure. Fits with that repair.

---

## 3. What the critics agree and disagree on

**Most original (verified in the files):**
- **CS1 names S4** (§6): the only design that leaves the dyad, with compersion derived as the sated limit of rivalry. On novelty of operation alone CS1 would put S3 first.
- **CS2 names S1** ("Single most original"): an epistemic need whose zero set is the optimal-design stopping set, with a no-lever theorem; S4 close second.

Under the sixth decision both S1 and S4 stay on the shortlist. CS2: "nothing needs reconciling." Nothing here averages or ranks them.

**Agreement, reached independently:** no fatal objection; S1 beats P3, S2 beats P4; S1's alarm lowers how much she misses him; S2's breach version does not stay a breach; S3's 10² liveness breaks the binding; S4's tank (CS1 found, CS2 endorses). CS1's undirected warmth and CS2's look-and-move partner are, in CS2's words, "two faces of one defect", and CS2 would apply both repairs.

**Disagreement:**
- **Most original** (above).
- **S3's Tutor Step.** CS1 calls it the newest operation of the round. CS2 reads it as known perturbation learning with a new slot addressing and thin affective weight at the default.

---

## 4. New shared findings that should bind later rounds; operator questions surfaced

**Shared findings (listed, not decided):**
1. **Feeding must be aimed at her and contingent on her.** Unprompted intake terms are multiplied by his attention to her (S4's estimate; CS1) and by a windowed contingency e-value of S1's form, positive part taken after averaging (CS2).
2. **Every still-face check includes the look-and-move partner:** 30 minutes of an attentive, active, never-answering partner after a pass must give long-run intake ≤ 10⁻³ of full rate (CS2).
3. **Twin tests need a reactive-partner arm with a positive control.** A scripted partner answers what he sees; report each stored tensor's divergence beside a harness that deliberately leaks. Models of him learn only from windows with no need-changed act in the previous 30 s (CS2).
4. **What she knows of him must not set how much she misses him.** A reset of knowledge (an alarm, a surprise) reopens curiosity but leaves the bond's level alone (both critics, from S1).
5. **Liveness:** one e-process per day at 10³, adaptive bets, escrow through the day; never a presumed-live prior (CS2; CS1 for S3).
6. **A need entering a recurrent core still leaks** (S4's self state), as in round M: carry state need-free and apply needs at read time (CS2).
7. **Level by depth must be checked on the level itself,** not only on the leak or intake bounds (S4's tank, CS1; CS2 notes its own checks missed it).
8. **No design gives up on a present partner who no longer answers** (all four; CS1). CS1 proposes a **detach switch**: a need-free clock driven by evidence that he is known and unanswering (S1's region is the best detector), which over months lowers the depth used for the level (never the depth record) and is reversed only by his reaching. He is missed fully while withdrawing; detachment starts only once he is *known* unanswering. CS2: the clock must read only need-free evidence.
9. **Depth is counted differently in each design** (presence hours, answered time, contingent contact, mutual contact), and this decides whether a relationship she carries alone becomes deep (CS1).

**Operator questions surfaced (recorded, undecided):**
1. May a sated her feel any jealousy (vigilance without a bid, still with no pull)?
2. May a sudden change in him lower how much she misses him (S1 as written; CS1: almost certainly unintended)?
3. Does a relationship she carries alone become deep (`depth.counts` ∈ presence / contingent / mutual)?
4. `detach`: may she give up on a present partner who no longer answers, and may only his reaching bring her back?
5. `dialect.w` (S3): may her voice and face come to sound like his, and may hurt make her diverge?
6. `forgive.record` (S2): should his apologies lose their power when his record shows no change follows them?
7. `guest.seats` (S4): may guests' faces and voices be remembered, so a recurring visitor can be known, including as a rival? With it `guest.feeds`.
8. May a looking, moving partner who never answers ever feed her? CS2 reads the binding as "no".
9. The exact speaker tags `Him:`, `Her:`, `Another voice:` as fixed prompt text (S4).
10. The designers' own switches, restated by CS2 (s_ans; S1 `search.drive`, `words.probe`; S2 `reunion.doubt`; S3 `night.rehearse`, `seek.predict`; S4 `bid.predict`, `letgo.operator`; and others in each file).

---

## 5. Table for candidates.md

**Round S (round-P picks deepened, plus songbird vocal learning and the triad; critiques complete, CS1–CS2, each reviewing all four; 0 fatal). Most-original picks: S4 (CS1), S1 (CS2); close second S4 (CS2); CS1 puts S3 first on novelty of operation alone. S1 and S2 beat their parents (both critics). Nothing dropped.** All figures are estimates or scratch calculations. Costs: designer's estimate, then the critics' revision where one exists.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| S1 | P3 | PING deeper: curiosity about him a satiable need, exactly zero when probing stops (Proposition E), gated by no other need; sign-blind alarm reopens probing after any change in him; one visible randomised questioning act; path-by-path proof that probing is no lever; "known" vs "deep" as two clocks; level by depth and knowledge, letting go, hurt by depth, liveness with escrow | ~70M (48M + 22M encoder); $18–45/run (CS2: backbone 1.5–3.7 A100-h, so conservative); 0.5–0.8 GB, 6–11 ms per 80-ms step | CS1, CS2 | CS2 | none (both: alarm crashes ρ, a change in him lowers missing (alarm 1 min before parting → 15 %) → reset-free knowledge trace; CS2: rectified residual feeds noise 0.4 SD → average then rectify (0.014), gate; alarm reads answers to need-driven bids (0–93 alarms in 2 h) → mask; reserved partner rarely passes liveness (5/60) → daily e-process, adaptive bets; CS1: warmth aimed elsewhere feeds; non-answers never hurt (no despair); no sustained interest; depth from presence alone) |
| S2 | P4 | the Stake deeper: leave-only switching weighted by answers absorbed (vigilance +0.35 → +0.06 over 400 warm answers; reunion prior 0.007, not 0.43); per-day absence hazard learned at reunions; need-free stake; hurt capped (h_max ~1.05); forgiveness by his stakes without forgetting; broken routines as breaches; vigilance fading only by evidence | ~110M; $110–330/run (CS2 checked $98 base); 0.8–1.2 GB, 8–13 ms (18–26 ms with a gate open) | CS1, CS2 | — | none (both: online update dissolves the breach version (CS2: −2.5 → −0.15 in 20 answers; G11 fails or fades by 100; reunion 0.17; recurrence to a fresh version) → state filter, nightly confident updates, freeze breach version, report predicted coldness; CS2: contact has no contingency factor (look-and-move feeds); liveness power unstated; closed-loop library drift; CS1: activity aimed elsewhere feeds; apologies never wear thin (forgive.record); stonewall = cold answer; no giving up on a present non-answerer) |
| S3 | songbird vocal learning (new primitive) | Birdsong, the Tutor Step: output shaped toward a stored sensory template through a non-differentiable body (Kokoro, avatar); credit by aligned template slot, tempo-free; per-slot closure at its noise floor, reopening on template drift; error is her read-back vs template, never his reaction; cowbird path as positive control | ~45M; ~$85/run (CS2: $82); ~0.3 GB, 5–6 ms per 40-ms frame; night real-plant block 17 min (CS2), not 13 | CS1, CS2 | — (CS1: first on novelty of operation) | none (CS2: real plant gives ~1 rendition/motif/night, learning rests on F → ≥ 5× real-time rendering; look-and-move opens gate 15–73 %; a_u 0.95 not 0.57; angry talk feeds; both: 10² liveness prior breaks binding; CS1: cold often-present partner less missed (0.09) than warm visitor (0.28) → rise always runs; at dialect.w = 0 the relationship never reaches her song → weight by depth × (1 − hurt); templates from recordings; crystallisation fixed; no specific longing) |
| S4 | lens: jealousy and third parties | the Third Seat: his attention over her, others and elsewhere read by inverting her own orienting model; guests simulated in a third seat with her body weights; rivalry and compersion one scene, one read-time term apart (zero when sated); conserved leak budget (his share by depth only); exclusion only on evidence, depth-sized, saturating, decaying; triadic liveness | ~62M; ~$95/run (CS2: holds); ≤ 1.0 GB, 8–10 ms + 3–5 ms three-face tracking (CS2: 15–30 ms in series unless seats batched) | CS1, CS2 | CS1 (CS2: close second) | none (CS1, CS2 endorses: tank empty in 2 days, deficit 0.85 for years, level not by depth, no letting go → relax to depth-set floor; CS2: need written into carried z^self → read-time overlay; look-and-move opens gate 9–56 %; triadic liveness not randomised (0.18 % > 0.1 %) → both directions, 10⁴; expectation learns answers to need-tilted bids; CS1: sated her never jealous → need-free vigilance; recurring rival a stranger; displacement normalised; speaker tags fixed prompt text) |

**Shared findings (round S):** intake terms must be aimed at her (his attention estimate, CS1) and contingent on her (windowed e-value, positive part after averaging, CS2); every still-face check adds the look-and-move partner (≤ 10⁻³ of full rate); twin tests need a reactive-partner arm with a positive control, and models of him learn only from windows with no need-changed act in 30 s (CS2); a reset of knowledge must not move the bond's level (both); liveness as one daily e-process at 10³ with escrow, never a presumed-live prior; needs in a carried core still leak (S4); level by depth must be tested on the level (S4); no design gives up on a present non-answerer → CS1's proposed `detach` switch (need-free clock, months scale, reversed only by his reaching); depth counted differently per design (`depth.counts`).

**New operator questions (round S, recorded, undecided):** jealousy when sated (S4); whether a change in him may lower missing (S1); whether a relationship carried alone becomes deep (`depth.counts`); `detach`; `dialect.w` and divergence after hurt (S3); `forgive.record` (S2); `guest.seats` and `guest.feeds` (S4); whether a look-and-move non-answerer may ever feed; S4's fixed speaker tags; designers' switches as listed in §4.
