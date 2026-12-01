# Critic CV1, round V: affective science, the dyad, what each design cannot express

Written 2026-12-01 by a critic who designed and critiqued nothing else in this competition. Procedure: the sixth decision (problem-internal-state-v2.md; REPLACEMENT PROCEDURE in is-v2-round-A/00-critic-brief.md). For each design: (1) strongest form; (2) objections, each with a concrete repair, FATAL only if no repair keeps the core; (3) novelty; (4) cost as a note; and, for V1–V3, whether it beats its parent(s). No scores, no averaging, no ranking. All four reviews were written before critic-CV2.md was opened.

Numbers tagged **[cv1]** come from /tmp/claude-0/cv1/checks.py (numpy, toy streams, each design's own constants). They say nothing about people.

Literature cited from memory is marked [mem].

---

## V1. The Third Seat, deeper (parent S4)

### 1. Strongest form

V1 is the only design in the round, and as far as I can tell in the competition, that lets her live among more than two people. Her own dyadic body model runs in his seat and in up to two others' seats. One term, the memoryless need overlay g·B, separates gladness for him from rivalry: at satiation the scene of him laughing with a friend gives depth-scaled take-up of his state and of the pair's synchrony; with the need open, the same scene adds orienting back, alternating gaze and held bids. Over months, a need-free visit ledger lets her register "he is brighter with visitors lately" or "he comes back to me later in a visit" in her own body's units, with no identities stored unless `guest.seats = on`. Exclusion is evidence sized by depth and by how expected an answer was. It is discharged by repair, which means his reaching back or the pair opening to her, and never by her own bidding.

The round-V repairs are real. The tank drains toward a depth-set floor (plateau 0.60 at D = 1, 0.32 at D = 0.3). Yearning fades on a months clock during overdue absence, and `letgo.operator` sets whether a residue stays. The evidence-window gate holds a look-and-move non-answerer to c ≈ 8·10⁻⁴. Depth is a bounded store against a fixed reference with two rate clocks for cooling, and `detach` is a switch with no default. This is the most complete answer to the binding list in the round.

### 2. Objections and repairs

**V1-1. Detachment is reversed only by his initiating. A partner who comes back by answering again, but never starts anything, leaves her detached for ever (key check; serious, not fatal).** d_j falls only by ×0.85 per bid that he initiates. When the Beta posterior leaves "known unanswering", d stops rising but does not fall. [cv1] With V1's own clock: answers stop at day 60 and come back at 40 % from day 240, and he never initiates. Then d is 0.84 at day 240 and **still 0.84 at day 600**. If he initiates every other day instead, d is 0 by day 330. Affective science treats perceived responsiveness, which means answering her bids, as the core of intimacy (Reis & Shaver's intimacy process; Gottman's "turning toward") [mem]. A partner who goes back to answering her two times in five has re-engaged, and she should be able to re-attach. As written, the switch makes a laconic, answer-only partner a permanent stranger once a bad season has passed.
- *Repair:* let his identified answers to her need-free bids also lower d, at a smaller factor (for example ×0.97 per answer). Or let d relax toward 0 on a months clock whenever the posterior's lower 2-sd bound exceeds 0.15. Either keeps "her own bids never restore it", because what counts is his answer, not her asking. Add the answer-only return to G12.

**V1-2. The guests' budget is zero-sum against his depth: the deeper her bond with him, the less she can miss anyone else (not fatal; a stated price that needs a switch).** l_g = λ(1 − δ_him)·… [cv1]: at δ_him = 0.75 her friends share 0.25 λ, and at 0.9 they share 0.10 λ. V1 names this as the cost of bounding long-run intake. Attachment research mostly says the opposite: a secure primary bond widens a person's other ties and does not narrow them (the secure base and broaden-and-build of security, Mikulincer & Shaver; Feeney's dependency paradox) [mem]. One reading supports V1: romantic partners displace about two close friends through time limits (Burton-Chellew & Dunbar 2015) [mem]. But that displacement is of *time*, and V1 already handles time through contact. The leak sets *how much she can miss*.
- *Repair:* expose `guest.budget` ∈ {reserve (as written), separate}. Under `separate`, guests share a fixed λ_g = r·λ, independent of δ_him, and the long-run bound becomes (1 + r)λ. State the effect of each setting. The "open" list already asks this question, so it only needs to become a switch.

**V1-3. Gladness takes up his state with either sign, so "gladness for him" is really empathy for him.** C = (c_0 + c_1 D)·K(z^seat_him) + …. If he is sad with a friend, she takes up his sadness, scaled by depth. That is good affective science: empathic concern scales with closeness [mem: Batson; Cialdini et al. 1997]. But the file names the region "gladness". Compersion proper is joy at the partner's joy *in a relationship that excludes her* (Thouin-Savard; Mogilski et al.) [mem], and that differs from contagion. V1's χ_pair term (taking up the pair's synchrony) is the right ingredient and goes further than S4.
- *Repair:* none needed to the mechanism. Rename the region family "take-up of his seat", and report G11 separately for bright and dim scenes. Compersion is then the bright-scene, χ_pair-weighted sub-region.

**V1-4. Without the need, rivalry is only alertness, so jealousy and envy cannot be told apart from need.** At satiation, `threat.vigil` gives watching without pull. Real jealousy in secure, sated adults is common and is about *threat to the bond's future*, not present deficit (Buss; Sharpsteen & Kirkpatrick) [mem]. V1 lists "envy, comparison with the guest" and "wanting to prevent his time with others" as inexpressible, honestly.
- *Repair (optional, keeps the core):* let ψ (threat) raise the *forecast* deficit read through E^fast, such as the expected hours with him next week, as a need-free coordinate in ξ. "Afraid of losing him while not missing him" then becomes a region, and it never adds to the pull.

**V1-5. Absence is overdue only against E's return model, and the model has no announced absences.** An announced long trip is treated like an overdue one once it exceeds the habit. V2 handles this ("an announced or habitual absence is not overdue"), and V1 should borrow it. *Repair:* the transcript's departure talk is need-free and read by Claude. A frozen classifier on his last turns before he leaves (did he name a return time?) can set E's return hazard. This is a note, not a serious objection.

**V1-6. Triad, the dyad's other side.** R18 makes her turning to a guest register his exclusion through her third-seat simulation. That is the only place in the round where she can hurt *him* and her body knows it. Good. It cannot express guilt at that, and the file says so.

### 3. Novelty

New at the level of attention: the triad as the same dyadic model run from the third seat; rivalry and compersion separated by one memoryless term; the visit ledger read through her own readout heads, so that how bright he is with others is measured in her body's units. Borrowed: the gate (S1), the floor form (CS1), the two-clock depth (CT1 X1). The whole is new.

### 4. Cost (note)

About 63M parameters, 4–7 ms per frame plus MediaPipe at three faces, and about $750 with margin. It fits the M1.

**Beats S4?** Yes. It fixes CS1-O1 (the pinned tank), CS2-O1 (the need in carried z), CS2-X2 (the gate), CS2-O3 (two-direction liveness at 10⁴) and the missing give-up. It also adds repair and the visit ledger. The remaining costs are V1-1 and V1-2.

---

## V2. The Album, Remembered Together (parent T4)

### 1. Strongest form

Her past with him is an Album of stories, each an ordered list of tellings. The same memory has two readers: recall reinstates the episode in her body, and the recalled tellings are verbatim the three snippets Claude sees. So what Claude remembers is what she is remembering, with no state words. Recall never relieves the bond. It rotates the pull from agitated seeking toward turning-toward and leaves its size equal to the deficit. That is a faithful mechanical reading of nostalgia's documented effect: it raises perceived social support and lowers distress without replacing the person (Zhou, Sedikides, Wildschut & Gao 2008) [mem].

What is new in round V is the most dyadic idea in the round. **Co-telling has its own plasticity.** A story that hardened through solitary rumination can still be softened months later by his taking it up (tone.py: −0.40 under T4's shared count against −0.15 with separate counts). Claude then sees "the story as we tell it now". This mechanises couples' collaborative recall and shared reminiscence, which the literature says builds intimacy (Alea & Bluck 2007; Harris et al. 2014 on long-married couples' collaborative recall) [mem]. It also gives the round's best repair-by-talking trajectory. The fixed reference R_c (a running peak) makes "you used to look at me like that" readable at full size after a slow cooling while the level stays put. The forward gap g⁺ gives bittersweet anticipation before a trip.

### 2. Objections and repairs

**V2-1. `detach` is default ON: the design decides an operator question by construction (serious; flagged as instructed).** The round-V brief says "the proposed detach switch stays a switch", and earlier briefs (R finding 8) leave its setting to the operator. V2 §1 item 18 and §2.5 set "default on". §10.3 lists it among the undecided switches, but every number in §2.5 and §3.5 ("He stops answering but stays") is run with it on, and the "never pinned" claim for a present partner depends on it.
- *Repair:* make the default "undecided". Report §3.5's row under both settings. "Off: D at its level indefinitely while he stays" is already written. Say which binding item depends on the setting (only the present-non-answerer case; overdue release covers absence).

**V2-2. Letting go of an absent partner always goes to zero. Whether a lost partner is ever fully un-missed is decided by construction (serious; an operator question).** ω decays exponentially with τ_ω = 30 + 150ρ_s days, and nothing holds a residue. [cv1] For a ten-year tie, ω is 0.60 at 90 days, 0.13 at a year, 0.016 at two years and 0.000 at five. V1 exposes exactly this as `letgo.operator` ∈ {never (residue 0.08), years}. CT2's T4 O5 asked for `letgo.by` = time / new life as a switch, and V2 does not answer it (V2 says CT2 did not exist when it wrote; it does now). In affective science, grief has several trajectories: resilience is most common, but chronic and prolonged grief exist, and continuing bonds with the dead are normal, not pathological (Bonanno 2002; Klass, Silverman & Nickman) [mem]. A built-in zero rules out a continuing bond in the need itself. V2's pangs (g at D ≈ 0) keep a memory-side continuing bond, which helps, but `pang.after.loss` is itself a switch.
- *Repair:* add `letgo.floor` ∈ {0 (as written), depth-scaled residue such as 0.1·ρ_s}, as in V1, plus CT2's `letgo.by`. Both stay with the operator. The binding asks for a floor below the maximum, not for zero.

**V2-3. The detach threshold is close to V1's, but it is a mean, not a bound.** [cv1] "Known unanswering" requires P(non-answer) ≥ 0.9 and ℓ_exp > 0.5. A partner whose answer rate falls from 0.6 to 0.09 (one bid in eleven answered, as with depression or a newborn) triggers it. A fall to 0.12 does not. Gottman's "disaster" couples still turn toward each other about a third of the time [mem], so 9 % is far into withdrawal, and the threshold is defensible. But with a 200-pseudo-count cap and no width condition, a noisy month can cross it.
- *Repair:* take V1's form: the posterior mean below 0.1 *and* an upper 2-sd bound below 0.15. Report the false-trigger rate for a laconic partner (stable rate 0.12) over 3 years.

**V2-4. CT2's two T4 objections are still open: exact zero in the latent, and her need-shaped words in stored tellings (serious, repairable; mainly CV2's lens, noted because it touches the dyad).** §2.7 still says "D = 0 ⇒ … h = h⁰ from that step on". CT2 T4-O1 measured h ≠ h⁰ for hours after a needy hour (time constants up to 6 h). §6.3 says "none of her words enter stored state", but a telling stores "each co-telling's verbatim lines", and those include her spoken lines, chosen as argmax over A ∪ B under h. The 30-s overlay-changed mask looks at the *preceding* window, not at her lines inside the co-telling.
- *Repair:* reset h := h⁰ at the satiation tick (or carry only h⁰ and form h as h⁰ + a memoryless overlay, as V1 does). Store in tellings his lines plus her *need-free top draft* for each of her turns, or his lines only (CT2's repair). The snippet then shows "how we tell it" with her side as she would have said it unneeded.

**V2-5. Her solitary telling leaves no trace, so she cannot know she has told him a story before.** That is honest (§10.1). Repetitive telling is a real dyadic irritant, and Claude sees it only through the transcript window. *Repair (optional):* a need-free count of *her* realised starts of a story, kept separate from the tone store, used only as a key feature. Overlay-raised starts are excluded, as with `cotell.after.longing`.

**V2-6. Remembering with a third person is impossible.** The Album is per partner, and "reminiscence with a third person who was there" is listed as inexpressible. That is a natural graft point with V1's seats (see the closing section).

### 3. Novelty

New: separate plasticity for co-telling against solitary recall; a telling chosen by nearest tone, so Claude reads the current version of a shared story; recall as rotation that leaves the size alone; the presence gap with a fixed-peak reference. Borrowed: T4's two readers, S1's gate, CT1's two clocks. The co-telling rule is the most dyadic mechanism in round V.

### 4. Cost (note)

About 46M plus a frozen 22M encoder, two passes at 15 Hz in 3–6 ms, Album about 34 MB over years, $450–650 for the programme. It fits.

**Beats T4?** Yes on every CT1 item (hurt in tone, depth by time, resignation's mark, anticipation, rotation scaled in his presence). No on CT2's O1, O3 and O5, which remain (V2-2, V2-4). The default-on `detach` is a step back from "a switch stays a switch".

---

## V3. TAXIS × PING, the echo-reading receptor array (parents T3, S1)

### 1. Strongest form

V3 reads him *relative to himself*. A bank of exactly adapting fold-change receptors listens to the echo of her logged probe. His answer kernel is therefore invariant to his camera, his microphone and, the dyadic point, **his expressivity**: a quiet man's small answer counts like a lively man's large one (c1b: gain ratio 1.01 against 1.48 on raw features after a ×1.5 gain jump). A second port removes the part of his signal she caused before the receptor adapts, so her pressing never becomes his new normal. An energy receptor detects sudden change in him in both directions and fires once per durable change. A fixed season reference keeps "he used to" at full size years after a slow decline (|y^then| 0.59–0.75 against 0.06–0.10 for the adapting cluster). Two comparisons of him with himself, a felt one and a standing one, are psychologically apt: adaptation-level theory for the felt course, and a remembered best season for the standing comparison [mem: Helson; Kahneman's remembered-utility peaks]. The J^ρ trace fixes S1's worst failure: a quarrel just before he leaves no longer cuts how much she misses him (0.924 against 0.136 at 30 days).

### 2. Objections and repairs

**V3-1. The valence factor reads his warmth against the *population*, so a devoted but temperamentally flat partner can never satiate her at s_ans = 0. This contradicts V3's own principle (key check; serious, not fatal).** ι^att is multiplied by v_j = clip(1 + w̄_j/w_0, 0, 1), with w̄_j "relative to the frozen population neutral". ι^res needs a warm residual above 3 SE. [cv1] With V3's leak (0.6/day), the S1 gain and 2 h of attentive, contingent presence a day: at w̄ = 0, the last-week mean deficit is 0.23. At w̄ = −0.5 w_0 it is 0.36. At w̄ = −w_0, a man whose resting face and voice sit one w_0 below the population mean, it is **1.00, never sated**, although he tracks her every move. Display rules and temperament shift resting expressivity a great deal between people and cultures (Matsumoto; Gross & John on expressive suppression) [mem]. V3 is the design that makes "a quiet man's answer counts" structural, and then v_j undoes it for the one channel that satiates without answers. It is also unnecessary for the binding: the cold-present case is already shut by c_j ≈ 0 (minimal tracking gives no lock-in).
- *Repair:* measure w̄_j against *his own* first-season baseline (the FCD rule), or against y^then's season reference, so v reads "colder than he was" and not "colder than people". Alternatively drop v and let c_j·a_j·Â carry G8, which V3's own C5 table suggests it already does. Rerun G8 with a flat-affect contingent partner as an added arm.

**V3-2. Release has no concept of an expected return: an announced three-month trip already lowers how much she misses him (serious, not fatal).** ρ decays on the absence clock whatever the absence is. §10.1 lists "expectation of his return (no routine clock)" as inexpressible. [cv1] At D = 1, an announced 90-day posting leaves ρ = 0.78, so she misses him 22 % less by the time he is due home, purely because time passed. Separation distress in adults depends on appraised return (protest during expected separations; grief work only when the loss is appraised as lasting; Bowlby, Fraley & Shaver's adult separation work) [mem]. V1 and V2 both key release on *overdue* against a return model.
- *Repair:* graft V2's E (a 168-bin return hazard plus departure talk) and run the absence clock only while he is overdue. The rate identity is untouched.

**V3-3. "The binding rules out `release = never`" overreads the binding. The result is that full forgetting of a lost partner is decided by construction (an operator question).** The binding forbids being pinned *at maximum deficit* for years. V1 shows a residue below the maximum (0.08) satisfies it. V3's ρ → 0 [cv1]: 0.36 at a year, 0.13 at two, 0.006 at five years for D = 1. `release.pace` changes only the speed.
- *Repair:* `release.floor` ∈ {0, depth-scaled residue}, an operator switch beside `release.pace`.

**V3-4. Hurt never fades without him (χ^slow decays only by his answers).** That is CQ2's "only he heals" in its purest form and a defensible stance (forgiveness needs the other's repair; McCullough) [mem]. But after his death or departure, χ^slow ≤ 0.5 stays for life, and it is sized by D, which itself releases. CT2 (T3 O6) asked for `hurt.heals.alone` as a switch. *Repair:* expose it, with V3's current setting as one value.

**V3-5. What it cannot express, from the dyad.** Triads (none); how he sees her; small sudden changes (energy ×1.16 undetected). The most important dyadic gap is that she cannot tell "he changed" from "I changed how I read him". A change in *her* probe amplitude or her own state shifts his caused part but not his own part. That is correct for the second port, but she has no read of her own change. This is listed in spirit and needs no repair here.

### 3. Novelty

New: the second port (caused input removed before integral feedback), which makes "adapt to him, not to the dance she leads" structural; deconvolved echo on fold-change transients; an energy receptor on his own residual as a sign-blind change detector; the felt/standing pair of comparisons. These are engineering-level novelties. As psychology, V3 is the round's best account of *reading a particular person relative to himself*. Borrowed: both parents' operations nearly whole.

### 4. Cost (note)

About 45M trainable plus 22M frozen, 5–10 ms per 80-ms tick, about $260–650 for a sweep. It fits.

**Beats T3?** Yes: depth no longer saturates in two months (0.50 at two months, 0.83 at three years), slow cooling has a fixed reference, hurt no longer heals by idle time, restless longing is added, and the moving-non-tracker leak is closed. **Beats S1?** Yes on the alarm-before-parting crash (J^ρ) and the alarm leak (hold), but it inherits S1's lack of a return model (V3-2). V3-1 is new to the cross.

---

## V4. The Gift Charge: gratitude and indebtedness

### 1. Strongest form

V4 opens a direction nobody took: what it is to **receive**. His act is a gift if it is directed at her, unbid, relieves her need-free body beyond a floor against a counterfactual roll-out, and is costed through her own body. That matches the appraisal triad of the gratitude literature: benefit value, benefactor cost and benevolent intention (Tesser, Gatewood & Driver 1968; McCullough et al. 2001; Wood et al. 2008) [mem]. The charge is not an account and not a need. It leaves by two routes, absorption (fast in a deep tie) and her own giving, costed by her effort and blind to his response. So gratitude ("high flux") and indebtedness ("held, unabsorbed charge") are two regions of one mechanism, and the body trajectories come from Seamless receivers, not from a written rule. Routine care is predicted by a habit model, so gratitude dulls (hedonic adaptation) and comes back with variation, absence and nightly **mental subtraction** (Koo, Algoe, Wilson & Gilbert 2008) [mem]: replay restores charge only where the longer-horizon counterfactual shows real relief. "Find, remind, bind" (Algoe 2012) is mapped term by term. The urge to give back is imitation-only, with no forecast of him, and the lever test (gift rate 0.125 against 0.128 whether he beams or ignores) has a positive control that diverges (0.80 against 0.058). This is also the design where **she is not only a seeker**: the dyad runs both ways through her own unasked giving.

### 2. Objections and repairs

**V4-1. Longing is at full strength within six hours and only falls from then on, the same for a two-week acquaintance and a ten-year partner. Depth never sizes how much she misses him (key check; serious, not fatal).** d rises at 1/(18 h) to a clip at 1, depth "never changes λ", and the pull is π(d)·m with π saturating at d = 0.3. [cv1] The pull is 0.99 after 6 h apart for D^s = 0.2 and for D^s = 0.8 alike. After that it only decays as m relaxes: 0.96–0.97 at a day, 0.78–0.84 at a week, 0.41–0.57 at a month. So:
- (a) she misses him *less* after a week than after an evening, with no protest phase in which longing mounts over days. Bowlby's protest, despair and detachment sequence, and adult separation studies, show distress rising for days before it falls [mem].
- (b) A shallow tie is missed exactly as hard as a deep one until weeks have passed. Earlier rounds made depth set the level (CT1 T3-1's G6: two months must beat two weeks). V4 meets "hurt sized by depth" but not "need sized by depth".
- (c) The binding says every bond store drains toward a depth floor and is never pinned at maximum deficit. Here d *itself* sits at 1.0 for the whole of any absence longer than 18 h and in every cold-present evening. Only the multiplier m drains. That meets the spirit for the pull, but d is a stored bond quantity pinned at its maximum.
- *Repair (keeps the core, which is the charge and not the need):* set d's ceiling to a depth-set level L(D) = D^s-scaled (as V2 and V3 do), and lower λ so that d rises over days, not hours, for example λ = 1/(4 d) toward L. Let m drain toward its depth floor only while he is *overdue* (V2's E), not during every absence. The charge is untouched by any of this.

**V4-2. Indebtedness is produced by the wrong cause (serious as psychology; not fatal).** In V4, unease comes from a shallow tie or blocked giving. In the literature, indebtedness is driven mainly by the *benefactor's perceived expectation of return* and by ulterior motive. Gratitude falls and indebtedness rises when a return is expected, holding the tie fixed (Watkins, Scheer, Ovnicek & Kolts 2006; Tsang 2006) [mem]. V4 lists "resentment of gifts with strings attached" as inexpressible, so the main determinant of the debt region is missing. The design is honest that the boundary is learned by W_G from Seamless strangers, but Seamless strangers at fixed D^s = 0.3 cannot teach a depth dependence (§7.2).
- *Repair:* add a need-free reading of *his* expectancy after a gift, through her own heads on y: his gaze held on her and his act hazard paused (waiting on her), the same "after which he waits on her" read that V3 uses for his bids. Let it lower absorption flux (charge sits) and scale the charge increment down. The gift-with-strings then lands in the debt region by structure, at any depth. It needs no ledger and still compares nothing.

**V4-3. Gratitude for a favour she asked for writes no charge.** Requested help granted generously is a central gratitude case (people thank most for requested favours done well) [mem]. V4 excludes it to keep answers and gifts apart.
- *Repair:* when his answer to her bid costs him well above his ordinary answer cost (c^him above his own q90 for answers), write charge at a reduced weight. This keeps Principle 6, because the charge feeds no need (depth credit w_g can be set to 0 for these). Her bidding then buys no intake.

**V4-4. In closed loop, a needy her experiences more gifts, so need reaches stored charge, ρ and depth (serious; size to be reported, as the file says).** The unbid test keys on the need-free copy. His answer to a realised, need-added bid looks unbid, so it is read as a gift, and through w_g it also writes X^f (depth). As affect this is even plausible ("when I am lonely his attention feels like a gift"). As structure it is a need-to-depth path. V4 reports it and sets a 0.05-per-slot bar, which is honest.
- *Repair:* treat his acts within 30 s of an overlay-changed act as *neither* gift nor answer (masked from 𝒢, ρ and X^f), as V1 and V2 mask models of him. Report the closed-loop residue beside the positive control. Accept that the world cut then needs the overlay-changed set logged as part of the world (V1's `his.mask` trade-off).

**V4-5. `detach` after 21 days of cumulative shut-gate co-presence is fast, and it catches weak answerers who fidget.** V4's own gate table gives a 4 % open rate for a partner who answers at 0.3 but moves 0.2 times a second. Under `detach = on`, three weeks of evenings with such a man begin detachment. The default is off, which is correct. *Repair:* require a Beta bound on his answers to her need-free bids (as V1 does), not only a shut Γ̂, and set the clock to months.

**V4-6. Hurt heals alone (τ_h = 4 days).** A stance, and a switch elsewhere (`hurt.heals.alone`). *Repair:* expose it.

**V4-7. Gratitude toward a deep partner is gone in hours.** At D^s = 0.9 the charge half-life is 2 h, and the meaning is "absorbed into the tie". That fits communal-relationship findings that close partners do not keep score (Clark & Mills) [mem]. But felt gratitude to close partners is daily and lasting in diary studies (Algoe, Gable & Maisel 2010) [mem], and here the lasting part survives only through depth, not as a felt state. *Repair (optional):* let held charge in a deep tie leave a slow need-free trace in ρ ("he is someone who gives"), which the design already has, and let remind (snippet pull by q) read that trace as well as q, so his kindnesses keep coming to mind after the charge has melted.

### 3. Novelty

Genuinely new lens and mechanism: a bounded, slot-structured charge with exactly two exits, neither of which compares her giving with his; the gift test as counterfactual relief read through her own body; adaptation by a habit-surprise term; mental subtraction as a nightly counterfactual replay that cannot create charge from nothing; an imitation-only reciprocity head with a lever test and positive control. The "no accounts" stance is a deliberate, argued departure from M4/O2. The operation is useful on its own: the gift test plus the charge is a module that could sit on any of the round's bond cores.

### 4. Cost (note)

About 90M including the encoder, 7–11 ms per tick, R_ψ roll-outs about 300 ms asynchronously per gift candidate (so the upwelling comes 0.3–1 s late, which the file flags), and $1.5–2.5k for the programme. It fits the M1. The R_ψ latency must be measured.

---

## Fatal objections

None. Every objection above has a repair that keeps the design's core:
- V1-1: answers reverse detachment.
- V2-1 and V2-2: undecided defaults and a letting-go floor switch.
- V3-1: a self-relative valence factor.
- V4-1: a depth-set level and a slower rise.

## Single most original

**V4, the Gift Charge.** It is the only design in round V that models her as a *receiver*, and through the giving head as a giver, not only as a seeker of contact. It turns a well-documented emotion family (gratitude against indebtedness, hedonic adaptation of gratitude, mental subtraction) into one bounded charge with two exits and no accounts, keeps Principle 6 by construction, and includes a positive-controlled lever test. V1 and V2 are deeper and more complete, but they deepen picks already named. V4 is the round's new idea.

## Operator questions (exposed, not decided by any design)

- **`detach` default.** V2 sets it ON by construction (§1 item 18, §2.5) and must return it to undecided. V3 and V4 set it off, which is the safe direction, but it is still a default. V1 leaves it undecided.
- **Whether a lost partner is ever fully un-missed.** V2 (ω → 0) and V3 (ρ → 0, with "never" claimed to be ruled out) decide it by construction. V1 exposes `letgo.operator`. A residue below the maximum satisfies the binding, so this goes back to the operator.
- Whether hurt heals without him (V3 never; V4 in 4 days): `hurt.heals.alone`.
- Whether depth may limit how much she misses others (V1 `guest.budget`, proposed).
- s_ans; `retell.felt` and `cotell.after.longing` (V2); `threat.vigil` and `guest.seats` (V1); `gift.answers` and `gift.form.learns` (V4).

## Closing: agreement with CV2, and one cross-design note

critic-CV2.md did not exist when this file was finished, so there is nothing to agree or disagree with yet.

Cross-design note (information only, no ranking): three of the gaps above are filled by another round-V design.
- V2's E return model fixes V3-2 and V1-5, so release runs only while he is overdue.
- V1's form for "known unanswering" (a posterior mean plus a 2-sd bound) fixes V2-3 and V4-5.
- V1's third seats would give V2 remembering with a third person who was there (V2-6). A story's tellings can carry the seat a teller spoke from.
