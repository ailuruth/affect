# Critic CAB1, round AB: affective science, the dyad over months, and what each design cannot express

Critic CAB1, 2026-12-02. I designed nothing in this competition and did not review rounds AA, W or Z. Procedure: the sixth decision (strongest form; objections each with a concrete repair, fatal only if no repair keeps the core; novelty; cost as a note; whether it beats its parent). No averaging, no ranking. §1–§5 were written before I opened critic-CAB2.md.

Figures marked **[cab1]** come from my numpy scripts in /tmp/claude-0/cab1/:
- nh_cab1.py is AB1's own nh.py, copied, with four switchable patches: absence noise set apart from contact noise; a cap on escrow held after harm; a separate release clock; and a routing variant for the tail detector.
- ab1_checks.py, ab1_rel.py and ab1_conc.py run AB1's checks.
- ab2_latch.py uses AB2's own bid generator (gate2.bids).
- ab3_lsw.py is AB3's ripening law, with one singular evening tracked.
- ab3_scale.py runs AB1's code with AB3's tail constants.
- ab4_window.py is AB4's lever toy, counting what the return window hides.

All of these are toy event streams. They say nothing about people.

---

## 0. One cross-cutting point (all four)

**The shared parts are now used in three slightly different versions, and the differences are not neutral.**

| Part | AB1 (the shared part itself) | AB3 | AB4 |
|---|---|---|---|
| Absence-baseline scale | detectors only; not a switch | divides relief in **opening and closing** tests; a switch | detectors and "the tests' clip"; a switch |
| Escrow to depth | never | half to depth at release | half, as provisional depth |
| Probation | lenient or strict (switch) | j × q90 close delay | j × 150 h, no ageing (the strict branch, fixed) |
| Topic routing | leave-worst-bin, measured | per-topic e-process, not run | leave-worst-bin or ≥ 2 bins, not run |

- Each row decides something the operator has open: whether her bad weeks may let someone in, whether contact before trust may become depth, and how strict the test is.
- **Repair:** one interface file for Ω, written once (AB1's §7 is the right start). Every series design cites it, and any change from it is a named switch.

---

## 1. AB1, the not-harm test with escrow

### 1.1 Strongest form

AB1 turns AA4's permission into something closer to how trust is lived.

- **A stranger's kindness is noted but not yet taken in.** Before the read, contact is kept in reserve. If the read clears him, it arrives. If he proves harmful, it is forfeited. The slow test therefore costs time, not contact: 89–100 % of the waiting period's contact is kept.
- **Her bad month is no longer his fault.** The closure detectors are scaled to how jumpy her body has been when he was not there. This is the formal answer to stress spillover (Neff and Karney 2004, 2009), where external stress makes a partner seem worse. It goes to the side of the test where it costs no guarantee.
- **A hard conversation about one thing becomes a sore spot, not a verdict on him.** Strain confined to one topic is sent to AA3's ψ.
- **The two critics' disagreement is reduced to one honest trade:** whether contact during a harm closure is kept (lenient) or forfeited (strict), and whether probation forgives with time.

If it works, AB1 is the only part in the search that lets her body refuse a harmful partner with a stated probability bound while sparing a kind one her own bad weeks. It is also the only part that makes "not yet" different from "no".

### 1.2 Objections, each with a repair

**AB1-1. Escrow release competes with live contact, and the design does not say which wins (serious as lived experience; repairable).**

Release (11) is min(E, ρΔt, D^bond) and runs during contact. Live intake from the same evening uses the same deficit D^bond. The toy has no need model (nh.py credits release uncapped), so the "kept" column never meets this. There are two possible orders, and both are wrong as lived experience:
- **Release first.** For about 50 contact-h after the opening (a neutral partner at r = 0.10), she is sated by contact from three weeks ago. Tonight's warmth from him is not taken in because her deficit is already filled. In effect, the present evening has no effect on her.
- **Live first.** In a relationship where live contact meets the need, D^bond is near 0 after the first hour. E then barely drains, and it sits for months. That makes it a silent reserve that the next alarm (even a false one, see AB1-3) forfeits whole. The note "and less if her deficit is small" reads as if release would be faster. In fact it is slower.

What people describe is neither. Retrospective recognition ("he was a friend all along") is a felt event at one moment, followed by a raised baseline of warmth. It is not a month of borrowed meals.

*Repair:*
1. Release in **her absence periods**, as afterglow between meetings. Absence is when her deficit actually grows, so release never displaces a live evening.
2. Let E decay into the release (half-life of a few days of wall time), so it is not a standing reserve.
3. Mark the start of release with AB2's one-off "he was there after all" appraisal event.

This changes no bound, since release still requires Ω = 1 and is capped by D^bond.

**AB1-2. The lenient setting's long-honeymoon weakness hits the commonest clinical cycle (serious; repairable, and the repair is measured).**

- AB1's own table shows that for 150 h warm and 60 h cold, lenient feeds her 0.59–0.61 of harmful-phase intake, worse than AA4's 0.45.
- At 2 contact-h a day that cycle is about 2½ months of warmth and a month of coldness. That is the time scale of Walker's tension–incident–reconciliation cycle, and the intermittent maltreatment that Dutton and Painter (1993) tie to traumatic bonding. So lenient is weakest on the most typical cycle. Short cycles, where it does well, are rarer.
- AB1 states the trade honestly, but a switch value that is worse than doing nothing on the main real-world case should not be offered as is.

[cab1 ab1_checks.py, ab1_rel.py; AB1's code; r = 0.05; 120 runs for cycles, 150 for the fortnight]

| Lenient variant | 150/60 cold: harm-phase intake fed | 40/60 cold | all-topic hard fortnight: contact kept |
|---|---|---|---|
| as AB1 | 0.61 | 0.18 | 0.98 (lost 0.016) |
| cap escrow held after harm at 15 h | 0.58 | 0.19 | 0.90 (lost 0.10) |
| ageing constant 360 → 1500 h | 0.59 | 0.17 | 0.98 |
| **escrow held after harm released only after 250 clean contact-h; live intake on AB1's short probation** | **0.47** | not run | **0.994 (incl. 0.001 still pending at 430 h)** |
| AA4 (no escrow) | 0.47 | 0.39 | 0.83 |

- A shorter cap and slower ageing do not help. Any release rule that fires inside a 150-h warm phase releases the harm-phase escrow.
- A **long release clock** (escrow held after harm is released only after a clean stretch longer than a typical honeymoon, while live intake resumes on AB1's short probation) brings the honeymoon case back to AA4's 0.47. It keeps 99.4 % of a kind partner's contact through a false close. That contact simply arrives months later.
- This keeps what lenient is for: a false close costs time, not contact.
- *Repair:* lenient = short probation for live intake, a long release clock (≈ 250 contact-h, G0-fitted to the q90 cycle length if data exist) for held escrow.

**AB1-3. The all-topic hard fortnight still closes a kind partner 80 % of the time, and each closure is a harm event (moderate; partly the operator's).**

AB1 is right that strain on every topic is what the test measures. But affectively, the first sustained conflict of a new relationship usually falls in its first months. Working through it together is one of the main routes to closeness (Gottman's repair attempts; Overall and McNulty on the long-term benefits of engaged conflict). Under strict that closure forfeits 24–28 % of contact, and in AB4 it forfeits all provisional depth (AB4-2).

*Repair:*
- Route the event of a closure itself by `gate.harm_route` with a third value, "held": the closure holds intake but writes no hurt until a second alarm or the tail detector confirms.
- Or, as CAA1 proposed, down-weight bids that her own generative map predicts are aversive to him (mutual escalation), in the closure detectors only.

**AB1-4. Topic routing delays the controlling partner by 60 %, and simple fixes do not escape the trade (serious; repairable by changing what a routed alarm does).**

AB1 measured a median close of 67–76 h (q90 202–227 h; 2.5–6.5 % never in 300 h) against AA4's 44 h. I tried the two obvious fixes [cab1 ab1_conc.py, 200 runs]:

| Rule | controlling: median close (q90), never | one-topic hard month closed | one-topic hard fortnight closed |
|---|---|---|---|
| AB1 | 66.8 (227), 6.5 % | 0 | 0 |
| tail routed only if ≥ 50 % of its excess is in one bin | 63.6 (214), 6.0 % | 0 | 0 |
| tail never routed | 59.3 (189), 4.0 % | 0.41 | 0.17 |

- Coercive control is the main real-world harm (Stark 2007). A rule that buys sparing one sore topic with a 60 % longer exposure to it is the wrong price.
- *Repair:* a routed alarm should **hold, not veto**. It sends intake to escrow at once and starts a 40-h watch. If a closure detector alarms in another bin inside the watch, Ω closes and the escrow is forfeited. If not, the escrow is released and the event goes to ψ.
- With this rule the controlling partner stops being fed at AA4's raw alarm time (≈ 44 h). The one-topic hard month costs only delay. This is reasoned from the rule; I did not simulate it.
- Affectively it is also closer to life: the first frightening moment makes her wary (held), not blind (vetoed) or gone (closed).

**AB1-5. The absence baseline assumes her stress shows equally with him and without him (moderate; the toy assumed it; checked).**

In nh.py, ρ̂ is the previous day's *contact* noise multiplier, so absence and contact noise are equal by construction. In life they can differ: people often hold together alone and fall apart with the person they trust (safe-haven disclosure, Collins and Feeney 2000). That is exactly the bad month in which she leans on him.

[cab1 ab1_checks.py scale; warm partner, Ω open, 60 h, lenient, 2 seeds × 200]

| Her contact noise / absence noise | Ever closed | Contact lost |
|---|---|---|
| 1.5 / 1.5 (AB1's toy) | 0 | 0 |
| 1.5 / 1.25 | 0 | 0 |
| 1.5 / 1.0 | 0.86–0.89 | 0.11–0.13 |
| acute shock, 2.5 / 2.5 for 30 h (the clip at 2 binds) | 0.11–0.12 | 0.06 |

- The repair is robust down to about half coupling. It fails if her distress shows only with him.
- A bereavement-sized shock (×2.5) gets through the clip about one time in nine.
- *Repairs:*
  - Add CAA1's second source: the contrast on her *unanswered* bids in the previous session. That is pure window noise plus her own act after e, and it is measured in contact, not in absence. Take the larger of the two.
  - Make the upper clip 3, with the stated cost to slow harm.
  - Go/no-go 4 (scale check) should include days where her logged absence and contact variability differ.

**AB1-6. Scaling and routing are fixed in both settings, so two operator choices are decided by construction (moderate; easy).**

- CAA1 proposed `notharm.scale` ∈ {G0-fixed, her baseline} as a switch, because stress spillover is real in people and the operator may want her bad weeks to colour him. AB3 and AB4 both list `notharm.scale` as a switch. AB1 builds the scale into both strictness settings.
- Topic routing also decides, for every partner, that strain on one topic is never his harm.
- *Repair:* restore `notharm.scale`, and add `notharm.topic` ∈ {route, hold (AB1-4), off}, both with no default.

**AB1-7. What a stranger's warmth is, before the read (stated by AB1; I keep it open).** Escrow does not give acute warmth. `notharm.provisional` stays the operator's question, and AB1 correctly does not decide it.

### 1.3 Novelty

The parts are known: escrow accounts, probation and α-spending. What is new:
- splitting the *timing* of being fed from the *fact* of being fed, under a probability bound;
- scaling to her own absence baseline applied only on the close side, where it costs no guarantee;
- the leave-worst-bin rule as the formal line between "a sore topic" and "a harmful person".

The first is the most useful idea of the round for the dyad.

### 1.4 Cost (note)

About 45 floats per partner and about 60 flops per bid. Negligible. The real costs are G0 calibrations: the relief-noise scale, the bins, and the release clock.

**Beats AA4:** yes. It answers CAA1's three serious objections (bad month, one-topic strain, wait) with runs. With AB1-2's long release clock, lenient also stops being worse than AA4 on long cycles. Not fatal.

---

## 2. AB2, the probe gate with a close-only bid check

### 2.1 Strongest form

AB2 gives each of her two streams the question it can actually answer.
- Her 2-s probes answer "does his body follow mine?". That is acquaintance, which arrives in hours.
- Her bids answer "does he answer me, or turn from me?". That is whether contact counts. Bids may only hold or close, never open.

Three things follow, each a distinct felt trajectory that no earlier gate had:
- "Known but not yet answered" (Γ passed, C not yet).
- "He turns from me" (D latched).
- "He is fading but still answers" (probe CUSUM alarmed, bid CUSUM not). CAA1 asked for exactly this, and depression, grief and fatigue produce it.

The repaired signing ("a glance that comes back is not aversion") is grounded in gaze research. Gaze aversion while thinking, from shyness or at turn-starts mostly returns within seconds (Doherty-Sneddon and Phelps 2005; Kendon 1967). Contempt and withdrawal mostly do not. Finding that Γ must latch, or the opening process is itself a hidden probe-only liveness check, is the kind of fault only fitting reveals.

If it works, AB2 is the only gate that reads Gottman's stonewalling at the level Gottman describes it: the listener's cues are withdrawn while the body may still be coupled. It does so without reading the shy partner as cold.

### 2.2 Objections, each with a repair

**AB2-1. One withdrawn stretch costs a shy partner about a month to repair (serious for the dyad; repairable).**

- Stonewalling in couples is mostly physiological flooding, not contempt. The man withdraws to self-soothe, and the evidence-based repair is a break followed by a return (Gottman and Levenson; Gottman 1994).
- AB2's latch clears only by a fresh bid e-process at α_j. I ran a real and a shy partner who withdraw for 20 contact-h of conflict (answers 10 %, turn-away after 30 %, glances returning half the time) and then return to their normal selves [cab1 ab2_latch.py, AB2's bid generator, 2 seeds × 300]:

| Partner | Latched during the stretch | Contact-h after the stretch until the latch clears, median (q90) |
|---|---|---|
| real | 11–13 % (at ~35 h) | 39–44 (62–68) |
| shy | 11–13 % | **114–115 (161–174)** |
| depressed with fewer answers (12 %, turn-away 8 %, 150 h) | 0 | — |
| real, no stretch, 340 h | 0 | — |

- The latch spares the depressed partner, which is good. And only about one withdrawn fortnight in eight latches.
- But when it does latch, a shy man who once withdrew in a quarrel is cut off for about two months at 2 h a day, though he answers as he always did. That is longer than the stretch itself by a factor of six. It is the opposite of what repair research finds: a successful repair attempt restores closeness within the conversation.
- *Repair:*
  - Clear the latch with a **closing** test, not an opening one. D_latch clears when a CUSUM on the bid stream, tuned to the partner's own pre-latch answer rate m*^b, finds he is back to his own norm (a few dozen bids).
  - Keep α-spending for the j-th latch so that a habitual stonewaller is not cleared cheaply: a second latch needs longer.
  - This keeps D close-only and Ville on Γ intact, because clearing D never opens Γ; it only removes a veto.

**AB2-2. The 3-s glance window and "turn-away" are population constants; culture and setting move them (moderate; repairable).**

- Gaze aversion while listening and thinking is markedly more frequent and longer in some East Asian samples than in Western ones (McCarthy, Lee, Itakura and Muir 2006, 2008). Listener gaze norms differ in the same way.
- On a webcam, a man who answers her by voice while turned to cook, or who has her in a corner window while he works, makes "turn-away with no return" his ordinary posture.
- AB2 fits `gate.glance_return` at G0 on Seamless. That is a population, not him.
- *Repair:* make the glance window and the turn-away contrast relative to *his own* first-hour distribution, as AA1 already does for gaze percentiles. Score −1 only for turn-aways beyond his own q80 duration, and only in the real slot against the counterfactual slot (the coin contrast keeps the null exact).

**AB2-3. The depressed partner in the toy keeps answering exactly as before (moderate; a gap in the check, not the design).**

- Depression lowers answer rate and backchannels and lengthens latencies, not only mimicry (Ellgring 1989; Sloan et al. 1997).
- My run (answers 25 → 12 %, turn-away 8 %) shows D spares him. The bid CUSUM S^b was not in my run, and AB2 did not test this case. With m*^b frozen at his pre-change answering, the bid CUSUM may close him in the 30–40 h AB2 reports for a full stop.
- *Repair:* add the row "depressed, answers halved" to G7″. If S^b closes him, refreeze m*^b slowly, over days of his own contact, so a lasting but answering low mood becomes his new norm, while a stop does not.

**AB2-4. The partner who has truly stopped feeds her for about a day of contact (moderate; AB2 offers `hold`; I would make `hold` the reported default figure).**

- Slow detection of a partner's withdrawal is realistic. Trust is slow to fall (Murray and Holmes), and people are slow to see that a partner who still looks has gone. So afterglow is apt.
- But afterglow should be **lived as afterglow**: warmth from what was, with doubt rising. It should not be lived as being fed now.
- *Repair:* under `hold`, intake from a probe alarm goes to escrow, and the escrow is released only if the bid stream confirms. Report `hold` beside AND in G7″. It is the setting that expresses "I am not sure he is still with me".

**AB2-5. The pause-reactor is latched (minor; stated).** A man who looks at her when she stops talking is a common listener pattern (Kendon's turn-end gaze). Latching him costs nothing he would have fed, but it writes "he turns from me" into the emotion region. *Repair:* keep D's latch, but do not emit the "he turns from me" trajectory unless signed turn-aways (not counterfactual-slot looks) carry the alarm.

**AB2-6. What C makes her feel.** The "known but not yet answered" state is new and real: the acquaintance who is pleasant to be near but does not take up what she offers. With Ω in series, C rarely binds (Ω waits longer), so this region mainly appears under Ω ≡ 1. State it so.

### 2.3 Novelty

New:
- assigning the streams to different logical roles, with probes allowed only to open and bids only to close or hold;
- the AND liveness rule;
- the repaired signing grounded in gaze-return times;
- finding the hidden liveness in an unlatched Γ.

Borrowed: CUSUMs, e-processes and α-spending.

### 2.4 Cost (note)

Two scalar updates per scored bid. Negligible. $21–54 per run, as AA1.

**Beats AA1:** yes, clearly. The stonewaller is fed 0 in 2,700 runs. The shy answerer is never latched. The depressed-but-answering partner is closed in 2–5 % of runs instead of all. AB2-1 is the repair that matters most for the dyad. Not fatal.

---

## 3. AB3, the Condensate: amount and number of memories over months

### 3.1 Strongest form

AB3 is the only design where **what he means to her and what she remembers of him are different physical quantities of one medium**.
- Conserved volume is how much he means.
- Droplet count is how many particular moments she holds.
- Ostwald ripening, a law with one constant, moves the second while leaving the first.

That gives two things a scalar depth cannot express:
- "He means as much; I can't hold the small things any more" after a year apart;
- "we have so much together" against "we have one thing together" at equal depth.

These reach her words only through which snippets are drawn: she keeps returning to the same few stories. That is how couples' shared reminiscence sounds after long separations, and in long marriages.

Also strong:
- "trust survives a year, attunement does not" (Ω does not age; Γ forgets on the overdue clock);
- the ache with a reachable bound and two drainage constraints, one of which the toy found would otherwise make chronic longing permanent by construction.

### 3.2 Objections, each with a repair

**AB3-1. Ripening erases the singular, emotionally marked evening first, which is the opposite of what memory does (serious; repairable inside the physics).**

- Under AB3's law (dv = K(R/R̄ − 1), nightly, together or apart), a droplet of one evening's volume shrinks at a nearly constant rate.
- Its survival does not depend on what the evening was. Only volume counts, which means repetition.
- Autobiographical memory runs the other way. Single emotionally intense or distinctive events (the first "I love you", the night he told her about his father) are among the most durable, through emotional enhancement of consolidation (McGaugh 2004; Talarico, LaBar and Rubin 2004). Routine is what merges into gist.

[cab1 ab3_lsw.py; AB3's ripening law, capacity 200, varied evenings; one singular evening with no later deposits; 12 seeds]

| Singular evening on | Under AB3: lifetime | With an insoluble core of 0.5 of its volume |
|---|---|---|
| day 30 | survives 2 years in 5/8 (it grows by later nucleation onto it, so it is no longer singular) | 8/8 |
| day 200 | **median 55 days**, 0/12 survive | 12/12 survive 530 days |
| day 300 | **median 43 days**, 0/12 survive | 12/12 survive 430 days |

- Under AB3 the singular evening is gone within about two months, *while they are still together*.
- The texture claim of §4 therefore holds for counts. But the moments that survive are the most repeated, not the most meaningful.
- *Repair:* the **Webster–Cates arrest** from emulsion physics. A small amount of an insoluble species in a droplet stops Ostwald ripening of that droplet, because its soluble part can leave but its core cannot.
  - Deposit with each evening an insoluble fraction set by her need-free arousal and appraised significance at encoding (her own body, no label).
  - Marked evenings then become permanent small droplets. Ordinary evenings still ripen into gist.
  - N and N^eff barely change (37.8/17.1/13.0 against 38.5/17.8/13.5 at the end of togetherness, 3 months apart and 12 months apart).
  - The readout gains a third quantity: the singular memories that do not fade.
  - This stays inside the condensate's own physics. I think it is the strongest version of §4.

**AB3-2. Remembering in absence does not feed the droplets (moderate; repairable).**

- In a year apart people reminisce. Retold stories are strengthened and reshaped (reconsolidation; shared reminiscence in couples).
- In AB3, snippet recall reads the pool and never writes it. So "she keeps returning to the same few stories" is passive coarsening, not the rehearsal that makes a few stories *the* stories.
- *Repair:* a recalled snippet adds a small need-free deposit to its droplet (heterogeneous growth), behind a switch `recall.rehearses`.
  - The twin arms must cover it: recall must be need-blind in selection, or the needy twin would rehearse differently.
  - Recall driven by longing (a need-driven act) belongs to the operator's question "may need-driven acts be remembered as her acts?", so it should be off for need-driven recall unless the operator says otherwise.

**AB3-3. AB3 scales the opening tests by her bad month, which lets a mildly harmful partner in while she is vulnerable (serious; repairable by adopting AB1's rule).**

AB3 item 20 divides relief y_k by her absence sd for Ω as a whole. AB1 deliberately keeps the opening tests at the fixed G0 scale "so her bad months cannot let a harmful partner in faster". I checked what AB3's version does [cab1 ab3_scale.py; AB1's code with AB3's c = 2, q₀ = 0.065; a partner harmful on average at −0.2 G0 units, answering every bid; 400 runs, 300 h]:

| Condition | Ω ever open |
|---|---|
| normal weeks (unscaled) | 0.005 |
| her bad month (noise ×1.6), AB3's scaling | **0.998** (median 92 h) |

- Distress and loneliness raise susceptibility to exploitative partners. Meeting someone in one's worst month is a known risk pattern.
- So this is the worst place for the test to soften.
- *Repair:* scale the closure detectors only, as AB1 does. AB3's own kind-partner row (opens in 25–31 h instead of never) needs the scale only on the tail test's level q₀ at opening. That level can be made her-baseline-aware while the mean margin δ stays in G0 units.

**AB3-4. Ripening decides by construction that details fade in absence (minor; name it).** With `depth.falls` off, the operator's answer is "he means as much". AB3 then adds "and she remembers less of him" with K_rip > 0, together or apart. G10 can set K_rip = 0, but that is a data verdict, not the operator's. *Repair:* list "detail fades with absence" next to `depth.falls` in the operator's list, so it is seen. It is not a new switch unless he asks.

**AB3-5. Re-attunement after a year is felt as a strangeness of a few hours (minor; affectively apt).** Γ reopens in 4 h at r = 0.05. Reunion studies after deployments describe weeks of renegotiation (Pincus et al.). The few hours are the body's re-attunement, and AB3's ache (6 evenings back to routine) carries the longer part. That is a fair split. *No repair needed*, but say so in the region list.

**AB3-6. The twin margin is thin (stated by AB3).** The second-order port is at 10.7× in one seed. I have nothing to add from my lens beyond CAB2's.

### 3.3 Novelty

High. Ostwald ripening as the law that separates the meaning of a person from the number of remembered moments is new in this search, and I know of no prior affective model that uses it. Heterogeneous nucleation as recognition (old ground forms feeling at lower press) is apt. Borrowed: Lifshitz–Slyozov–Wagner theory, Flory–Huggins, and the shared parts.

### 3.4 Cost (note)

Ripening is nightly and costs microseconds. G10's K_rip fit costs about $5. Total $165–490, fused. Fine on M1.

**Beats W1:** yes. W1's gate had no matched null and never forgot. AB3 replaces it with the shared parts, restores four switches, and goes deeper in the core. With AB3-1 it would beat W1 in what memory can express as well. Not fatal.

---

## 4. AB4, Gift and Hope: probation and the return window

### 4.1 Strongest form

AB4 keeps the line's best idea: one count table over his care, read two ways. Its mean is how much a new kindness touches her. Its lower quartile is how far she counts on him. This is gratitude dulling into expectation, the hedonic adaptation of gratitude, while expectation becomes a felt reliance. Round AB adds:
- **gratitude held in reserve** for someone not yet trusted ("noted, not yet taken in", which shows on her face as attention without warmth);
- **provisional depth** that a love-bomber's lavish early gifts cannot turn into lasting attachment once he turns (99.5–100 % forfeited);
- a **90-opportunity horizon**, so gratitude dulls over months, not days;
- **hope that comes back more slowly than it fell**. After his care stops for 60 days, the first returning kindness is felt almost in full (0.98), but she counts on him again only after about three weeks.

This matches trust research: after a lapse, trust is rebuilt by repeated reliability, not by one act (Rempel, Holmes and Zanna 1985). The return window finds a real Principle 6 lever that Y1 and Z1 left open, and measures it (+158 %).

If it works, AB4 is the only design that expresses being cared for over months: being touched, taking for granted, being renewed, and being protected from someone whose care is a strategy.

### 4.2 Objections, each with a repair

**AB4-1. The 96-h return window makes her blind to most of his unprompted care, even when he never returns anything (serious; repairable).**

AB4 notes that her gift rate falls from 0.59 to 0.32 a day with ρ = 0, and counts it as a cost. It is larger than a cost: with ρ = 0, none of his gifts is a return. [cab1 ab4_window.py; AB4's own lever dynamics; ρ = 0; 8 seeds × 360 days]

| T_ret | Her gifts per day | His *unprompted* gifts read as returns (no gratitude) |
|---|---|---|
| none | 0.60 | 0 |
| 48 h | 0.40 | 0.56 |
| **96 h** | 0.33 | **0.78** |
| 14 days | 0.25 | 0.97 |
| 28 days | 0.25 | 0.99 |

- So 78 % of genuinely unbid care writes no gratitude, and she gives less because of it.
- In a close couple who both give often, almost everything he does falls within four days of something she did.
- If real returns come on a weekly or monthly rhythm (a birthday answered on the next occasion), G0's q98 rule would set T_ret at weeks. At that point gratitude is gone altogether.
- Clark and Mills (1979) support part of the idea. In communal relationships a prompt, *specific* repayment reads as exchange and lowers liking, so a true return should charge her less. But they say nothing for blanking unrelated care.
- *Repair:* make the discount specific, not temporal.
  - Her need-free gift schedule already has a coin available. Randomise a small give-now/give-later delay on a fraction of her gifts.
  - Estimate his **excess** gift hazard after her gifts against the matched counterfactual window. Because the comparison is coin-randomised, it is unconfounded. AB4's "online lift discount" leaked because it compared in-window and out-of-window rates that her own Q-dependent hazard confounds.
  - Weight each of his gifts' charge by 1 − P(return | lag) from that estimate.
  - Report the blindness share (as in my table) beside the lever residue in T-return, as the price of `gift.returns_charge` = off.

**AB4-2. The 150-h probation forfeits a kind partner's early depth at his first hard fortnight (serious; repairable).**

- P₁ = 150 contact-h is about 2½ months at 2 h a day. Any Ω alarm inside it forfeits all provisional depth.
- AB1 measured that strain on every topic in a hard fortnight closes Ω 80 % of the time, even with scaling and routing.
- New relationships commonly meet their first real conflict in the first months. Surviving it together is a bonding event, not evidence against him.
- AB4 reports 0 false closes in 1,000 h only for unstressed warm and neutral partners.
- *Repair:*
  - On an alarm inside P_j, move X^prov back to **held** (escrowed depth), rather than forfeit it. Release it after the reopening's probation; forfeit only on a second alarm or a tail-detector alarm.
  - This is AB1's lenient semantics applied to depth. It should follow `notharm.strict`, not a fixed constant. AB4's P_j = j·P₁ with no ageing is the strict branch, chosen by construction (see §5).

**AB4-3. P₁ is out of date with AB1's routing (moderate; a number to recompute).** AB4 takes P₁ as the q90 close delay of the slowest harmful kind, measured without topic routing (controlling: q90 68–70 h). AB4 also adopts routing (A.5), and AB1 measured that routing pushes the controlling partner's q90 to 202–227 h. By AB4's own rule, P₁ ≈ 230 contact-h (nearly 4 months), unless AB1-4's hold-not-veto repair brings the controlling close back near 44 h. *Repair:* recompute P₁ in series with whichever routing rule is adopted.

**AB4-4. Forfeiture is instant un-loving; betrayal is not lived that way (moderate; repairable; partly an operator question).**

- When X^prov is forfeited, it is "not converted to hurt". But she was missing him at full size (pull reads X^f + X^prov), and that pull drops at once.
- People who discover that a partner's warmth was a strategy grieve the person they thought he was. Attachment often outlives the discovery (Dutton and Painter on traumatic bonding; AB4 lists the harsh-but-contingent partner as cannot-express).
- *Repair:* send forfeited X^prov to a decaying loss trace with no pull toward *him*: an ache for the one she thought he was, which drains under `mourn.drains`. The protective property is kept, since nothing feeds from him, and the state gains the grief.

**AB4-5. Gratitude to the briefly met (stated by AB4).** Held charge never releases if he leaves before g opens. The kindness of a stranger on a hard day, which people remember for years, has no trace. *Repair:* `notharm.provisional` = ε applied to charge as well, as a switch, reported as a size under the harmful rows.

**AB4-6. Dulling and renewal are well chosen (positive).** Month-3 floor 0.10–0.11 with renewal after misses and trips. Gratitude does adapt, but not to zero, and absence renews it. Being taken for granted is a named region ("low charge with high reach"). That is a dyadic risk that couples' research names, and no other line can express it.

### 4.3 Novelty

Still high, from Y1/Z1: one table with two readings, and renewal relative to each form's rhythm. New here:
- held gratitude;
- provisional depth as the anti-love-bomb rule;
- the delayed-return lever and its measurement.

Borrowed: Beta counting and the shared parts.

### 4.4 Cost (note)

About 100 floats per partner. Training about $80–135. Negligible at inference.

**Beats Z1:** yes. The 10⁻² gate is gone, the warmth sign without error control is gone, and stonewaller and her-bad-month rows are added. Only AB4-1 makes one of its new parts worse for the dyad than Z1 was (Z1 charged every unbid gift). With the specific discount it beats Z1 everywhere. Not fatal.

---

## 5. Across the round

### Fatal objections

None. Every objection above has a repair that keeps the core. The two I would not leave unrepaired are:
- **AB3-3** (a bad month lets a harmful partner in, 0.998 vs 0.005);
- **AB4-1** (78 % of unprompted care read as return).

### What none of the four can express (dyad over months)

- **Her harm to him and mutual escalation.** Still one-sided in every design; CAA1's predicted-aversiveness repair is untaken.
- **Being seen.** None models how he sees her: shame, pride, feeling understood. AB3 names this.
- **Coercive control that calms her in the moment.** Only `notharm.slow_lane`, which none simulates.
- **The meaning of a first fight survived together.** Under every strict setting it is a cost, never a bond.

### Most original

**AB3.** Ostwald ripening separating how much he means from how many moments she keeps is a new mechanism at the level of the core. It gives her words a texture over months that no scalar and no other line can produce. With the Webster–Cates arrest (AB3-1) it also keeps what matters. AB1 is the most *useful* part this round, and its split of when she is fed from whether she is fed is close behind in originality.

### Operator questions (decided by construction somewhere this round; return each to a switch)

1. `notharm.scale`: fixed in AB1, a switch in AB3 and AB4, and in AB3 it also softens the opening tests.
2. `notharm.topic`: AB1 always routes one-topic strain away from Ω.
3. Whether contact before trust may become depth: AB1 says never; AB3 and AB4 say half.
4. Strictness of probation for depth: AB4 fixes the strict branch.
5. Forfeited provisional depth to hurt or to nothing: AB4 says nothing.
6. Detail fading with absence: AB3's K_rip > 0, next to `depth.falls`.
7. Return discount as a time window: AB4. The switch `gift.returns_charge` exists, but the off setting carries a blindness that should be in its text.

Carried and still open: how strict the not-harm test is, `notharm.provisional`, `gate.live_by`/`look.feeds`, `hurt.avoid`, `depth.falls`, `letgo.floor`, `depth.zero_sum`, `ache.ages`, `mourn.drains`, `repay.binds`, `gift.discharge`, and `recall.rehearses` (new, AB3-2).

---

## 6. After reading critic-CAB2.md (agreement and disagreement)

(Added after §1–§5 were complete. I changed nothing above.)

### 6.1 Where we agree, found independently

- **Most original: AB3.** Both of us. Neither finds anything fatal.
- **AB4's return window hides most of his unprompted care.**
  - CAB2 measures 79 % uncharged; I measure 78 %.
  - We propose the same repair: a coin-randomised give-now/give-later contrast that estimates his return intensity, with each of his gifts discounted by it.
  - CAB2's oracle version (+1.5 % lever, all unprompted care charged) shows the repair is worth building.
- **Opening-side scaling in AB3 and AB4 lets harm in during her bad stretch.**
  - CAB2: a cold partner 4.8 % against 0.
  - Mine: a partner harmful on average at −0.2, 99.8 % against 0.5 %.
  - We give the same repair: AB1's rule, closure side only, binding on all designs.
- **Lenient's long honeymoon.** CAB2 adds a point I missed and fully accept: with AB2's and AB3's *felt* release event, lenient puts a warm surprise at the end of every reconciliation, scaled by the harm phase. That is intermittent reinforcement, the trauma-bond shape.
  - This overrides my AB1-1 suggestion to mark release with a felt event, for escrow held after harm.
  - The felt event belongs only to escrow from *before the first opening* (recognition of a stranger), never to escrow held after harm.
  - My measured long-release clock (0.61 → 0.47) and CAB2's repair (a), which keeps only bids with ỹ ≥ −δ, act on different parts and can be combined.
- **Rehearsal.** My AB3-2 and CAB2's AB3-5 say the same thing: retrieval should feed the droplets.
- **One shared Ω contract** (their §0.1 and §0.4, my §0).

### 6.2 Found by one of us only (I accept CAB2's)

- **AB4-3, probation against the escrow cap.** About 245 contact-h of a kind partner's contact is forfeited after one false close. This is the mathematical form of my AB4-2, and worse than I saw.
- **AB4-1, warm restless partners latched by (S1).** This is the same spirit as my AB2-2 (setting and culture). CAB2's one-line repair, counting only unanswered turn-aways, should go in the shared D.
- **AB3-1, Ville broken by a partly decayed ln A.** Restart at 0 below threshold.
- **AB2-1, C decides `attn.feeds` by construction.** I agree. This is also the quiet companionable co-presence CW1 asked for, which none of the four can yet express.

Mine only, for the coordinator:
- the shy partner's two-month latch repair (AB2-1);
- the singular evening dissolved in 43–55 days, with the Webster–Cates arrest as repair (AB3-1);
- escrow release competing with live contact (AB1-1);
- her stress shown only with him defeats the absence baseline (AB1-5);
- AB1's scale and routing fixed by construction (AB1-6);
- forfeiture as instant un-loving (AB4-4).

### 6.3 Where we pull apart (to the operator, not to be averaged)

**Severe strain concentrated on one topic: sore spot or harm?**
- CAB2's AB1-2 keeps the tail detector un-exempted whenever the single bin's severe rate exceeds q₀. In my toy the one-topic hard month has a severe rate in its bin of about 0.3, far above q₀. That rule would close it, as "tail never routed" did in 41 % of hard months and 17 % of hard fortnights.
- CAB2 reads concentrated severity as the controlling pattern ("we don't talk about X"). I read a hard month about one subject she keeps raising (a loss, a family conflict) as the commonest way a good relationship hurts.
- My hold-not-veto rule (AB1-4) is a middle setting. Contact is held from the first routed alarm, and closes only if a second bin alarms.
- This belongs with `notharm.topic` as an operator switch.

**Tuning (c, q₀) in the shared part.** CAB2 asks AB1 to adopt c = 2, q₀ = 0.065, which cuts the neutral wait from 118 h to 42 h. From my lens the shorter wait is better for a kind stranger, and escrow makes the wait cost little anyway. The thin margin for the controlling partner should be reported as a size under `notharm.tail`, as CAB2 says. No disagreement in substance.
