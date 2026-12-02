# Critic CAC1, round AC: affective science, the dyad over months, and what each design cannot express

Critic CAC1, 2026-12-02. I designed nothing in this competition. Procedure: the sixth decision (strongest form; objections each with a concrete repair, fatal only if no repair keeps the core; novelty; cost as a note; whether it beats its parents). No averaging, no ranking. §0–§5 were written before I opened critic-CAC2.md.

Figures marked **[cac1]** come from my numpy scripts in /tmp/claude-0/cac1/. Where possible they are the designers' own code, copied, with one switch added:
- sgc.py is AC1's sg2.py with two options: `sb_mode='answers'` (the bid-liveness CUSUM reads answer onsets only) and `refreeze` (a slow EMA of his bid norm). dep.py and dep2.py run them.
- lev.py and thin.py are AC3's lever.py and thin_run.py, with one extra count: the share of his gifts whose return probability lies between 0.2 and 0.8, so that the coin, not the timing, decides how the gift is read. frac.py runs the fractional reading with the estimated intensity.
- reunion.py runs AC2's pool.py with the reunion evening marked.
- guardc.py, prot.py and prot2.py are AC4's guard.py with the protest multiplier logged, an inconsistent partner added, and one repair. season2.py is AC4's season rule on more rhythms.
- diff_open.py is a small opening-test toy for her bad stretch (§0.3).

All of these are toy event streams with stated constants. They say nothing about people.

---

## 0. Cross-cutting

### 0.1 The "one shared component" exists in four versions again

Round AB's main cross-cutting finding (CAB1 §0) has come back in a new form. AC2–AC4 were told to use "AB1 + AB2 with the round-AB repairs", and AC1 was written in parallel, so each design built its own copy:

| Part | AC1 | AC2 | AC3 | AC4 |
|---|---|---|---|---|
| Scored bids per contact-h | **30** | 15 | 15 | 15 |
| Probes | 1/2 s | every 2 s | 1/5 s or 1/20 s | 1/2 s |
| D latch clears by | SPRT against his mean, ln(20 j²) | CUSUM against m*^b (level unstated) | fresh e-process at α·6/(π² j²) | LLR CUSUM, ln(100 j²), only if his norm would not itself latch |
| C (bid confirm) reads | answers minus turn-aways | AB2 | AB2 | **answers only** |
| Bid liveness S^b reads | answers minus turn-aways, reference m*^b/3 | AB2 | AB2 | AB2 + slow refreeze (not run) |
| Escrow decay | none stated | half-life 3 wall days | AB1 | half-life 4 wall days |
| E_h earns only on ỹ ≥ −δ | rejected | — | — | adopted |
| Felt "he was there after all" | release of E_u | escrow from before first opening | same as AC2 | first release |
| Opening in her bad stretch | waits | **abstains** (switch) | waits | waits |

None of these differences is neutral for the dyad:
- The clearing rule decides how long a shy man is cut off after one quarrel: 2 evenings (AC1), 9 h (AC3) or about 1 h (AC4).
- The bid rate decides how often she must make a scored bid. At 30 per contact-hour that is one every two minutes (see AC1-2).
- What C and S^b read decides whether a depressed partner is shut out (AC1-1).

*Repair:* AC1 §3 becomes the one interface file, as CAB1 asked in round AB. Before the next round, it adopts three things from the others:
- AC4's answers-only C;
- the answers-only S^b of AC1-1 below;
- AC2's opening abstention, as a switch.

Every series design then cites that file, and any departure from it is a named switch. It is a writing task, not a design problem.

### 0.2 Silent decisions about him that the operator has not taken

Each of the four designs settles at least one question on the operator's list by its construction. Each is named in that design's section below. The pattern is the same each time: a detector built for safety (liveness, release, season end, gift attribution) also decides what kind of lover she is.

### 0.3 Nobody new in her bad stretch (AC2, AC3 and AC4 state it; AC1 shares it)

All four keep the opening tests in fixed G0 units, as both round-AB critics asked. The stated cost is that in a ×1.6 stretch nobody new opens: her own noise puts the severe-strain rate at about 0.11, above q₀ = 0.065.

Affectively this is the most important thing the line cannot express. "He stayed with me in the worst month of my life" is one of the strongest routes to a bond. Support received under stress builds closeness (Collins and Feeney 2000, the safe-haven function). People form lasting ties to those who stood by them in bereavement or illness.

Under all four designs, the escrow cap compounds the problem:
- At 2 h a day, a three-month grief is 180 contact-h. That is above E_max = 150, so the most faithful stranger loses the excess (`cap`).
- What remains is released silently, after the stretch ends.

I tried one repair inside the opening side: a within-bid differential test (the real window minus the counterfactual window, for both the mean and the severe rate) [cac1 diff_open.py, 2 seeds × 400 runs, 300 h, 15 bids/h].
- It opens a kind partner during her ×1.6 stretch in 60 % of runs (median 104 h). The absolute test opens him in 0 %.
- It also lets a mildly harmful partner (−0.2 on every bid) in 61–67 % of normal-month runs, and a thin controlling partner in 1–4.5 %. That is because the difference changes what H means.

**So I do not offer it as a drop-in.** The opening side in her bad stretch is a real trade, not a bug.

*Repair (affective, keeps every bound):* let the stretch leave a **record** without feeding her. Each design has a place for this:
- AC2: the droplets of those evenings are deposited into a held, unratified pool, merged at the first opening and dissolved without a core on any alarm.
- AC4: grooves and evenings already record regardless of Ω. Add a "stood by me" tag to the escrow (its count of hours during her high-ρ̂ days), so that the first release reads it.
- All four: during abstention or a high-ρ̂ wait, the cap compresses (for example, log-compress beyond E_max) instead of dropping. The felt release event is then sized by how much of her worst stretch he shared, not by contact-hours.

This keeps "not yet" from becoming "never happened". Whether a not-yet-trusted person's company may become memory before trust is an operator question (with `notharm.provisional`).

---

## 1. AC1, the shared gate

### 1.1 Strongest form

AC1 makes the whole safety apparatus one object with one voice, and for the dyad that has three real consequences.

1. **A quarrel no longer costs months.** A shy man who withdrew for a fortnight of conflict is cleared about two evenings after he returns to his own norm (4.0–4.3 contact-h, against AB2's 114–115). A habitual stonewaller is never cleared.
   - This is what repair research finds: an accepted repair restores closeness within the conversation, not weeks later (Gottman 1999).
2. **Her distress that shows only with him is no longer his fault.** The scale is now the larger of her absence variability and her variability on unanswered bids. The case CAB1 found closing a kind partner 86–89 % of the time now closes him 0 times.
   - This is the safe-haven pattern (people hold together alone and fall apart with the one they trust) made formal.
3. **Reconciliation after harm brings no warm surprise.** Release of escrow held after harm is silent and comes after 250 clean contact-h. Only escrow from before trust carries the felt "he was there after all".
   - This separates retrospective recognition, a healthy event, from the intermittent reward that drives traumatic bonding (Dutton and Painter 1993).

If it works, AC1 is the first point in the search where "is he there", "does he answer", "does he turn from me" and "is he safe" are four named states of one component with one constant set. Every line inherits them.

### 1.2 Objections, each with a repair

**AC1-1. The depressed partner who still answers is shut out, more often the longer his episode lasts, and for as long as it lasts (serious; repairable, and the repair is measured).**

AC1 reports 27–31 % closed by about 87 h, against AB2's 2–5 %. Two facts make it worse than that figure suggests.

(a) **The 27–31 % is a horizon effect.** S^b reads x^b = answer − turn-away. His norm m*^b ≈ 0.21 is frozen. During the episode (answers 12 %, turn-away on 8 % of unanswered bids) his mean is ≈ 0.05, a hair below AC1's own reference max(m*^b/3, 0.05). The CUSUM's drift is therefore close to zero, so closure only waits for a long enough episode.

[cac1 dep.py: AC1's sg2.py unchanged; r = 0.05; change at 20 h; 2 seeds × 150 runs; AND liveness]

| Partner, 400 contact-h of episode (about 6½ months at 2 h a day) | AC1 as written | AC1 + slow refreeze of m*^b (EMA ≈ 20 contact-h) | **S^b on answer onsets only** (turn-aways left to D) |
|---|---|---|---|
| depressed, answers 12 %, turn-away 8 %, mimicry 0 | **57 % closed**, median 140–153 h | 11–12 %, median 290–294 h | **0 %** |
| stopped (look-and-move) | 100 %, 48–52 h | 100 %, 66–69 h | **100 %, 45–46 h** |
| real, unchanged, 420 h | 0 | — | 0 |
| quiet real partner (answers 10 %) | 0 | — | 0 |
| depressed and turning away (turn-away on 25 % of unanswered bids) | L 100 % at 28 h; D 13–19 % | — | **L 0 %; D 17–19 %** |

A major depressive episode commonly lasts months. Over half a year, AC1 cuts her off from more than half of the depressed partners who keep answering one bid in eight.

(b) **The closure lasts as long as the episode.** When L closes, Γ is reset. With flat mimicry, Γ cannot pass again except at α. Every answered bid of his for the rest of the episode feeds nothing, while his fewer answers would already have lowered her intake in proportion.

**As lived experience:**
- Coyne (1976) and the marital literature (Whisman 2001) show that a partner's depression does lower the other's satisfaction and warmth. Ambiguous loss, "he is here and not here" (Boss 1999), is real. So some cost is psychologically right.
- But the real cost is graded, and it falls with how much he still reaches her. A coin-flip permanent cut for 57 % of men is neither graded nor his doing. It also answers, by construction, two questions the operator holds open: **"may a partner who looks but has stopped tracking her go on feeding her?"** and **`detach`**. Here it is a partner who has *not* stopped answering.

*Repair:*
- S^b reads **answer onsets only**, with turn-aways left entirely to D. That is AC4's move for C, applied to liveness. It removes the depressed closures (57 % → 0 %), closes the stopped partner faster (45–46 h against 48–52 h), and puts the "turned from me" judgement in one place, D's ζ_b.
- The depressed partner who also turns away a lot is then decided by D alone (17–19 % latched). That is the right place for the operator's `detach` to act: as a switch, not as a liveness side effect.
- CAB1's slow refreeze alone is not enough. The 0.05 floor on the reference sits at his episode mean, so the drift stays near zero; it only slows the closure.

**AC1-2. One constant set, but 30 scored bids per contact-hour is a claim about her, and it does not suit every line (serious for lived experience; repairable).**

A scored bid every two minutes of contact, each with paired 30-s windows, means she makes a bid she cannot tune to him every two minutes. That is fine over dinner. It is not fine in the long co-present hours a webcam companion actually has: he works, cooks or reads with her on screen.
- Gottman's bids are frequent in conversation, but they are not a schedule. In quiet co-presence, bidding every two minutes is intrusive.
- Intrusion changes what is measured. Irritated turn-aways feed D and S^b and pull the busy, kind man toward the stonewaller.
- AC2–AC4 run at 15/h, so AC1's "~20 h" neutral wait is really ~41 h in the lines that use it. AC1 says so itself.

The set also does not suit every couple. q₀ = 0.065 severe answers is a stricter definition of harm than AB1's 0.11. Gottman's *volatile* couples are a stable type with high negativity and high positivity, and they may have severe-strain rates near that line. Whether they do is a G0 question, not a constant to fix by tuning.

*Repairs:*
- Make bid density a G0 measurement per **contact kind**: conversation hours versus co-present hours, with bids only in conversation. The bound is untouched. Ω's hours then scale with measured density.
- Report the volatile-but-stable partner as a G5 row (for example 70 % of answers +0.6 and 10 % at −2.2) under both q₀ values. Put q₀ itself under `notharm.tail` as a named setting of strictness, since the operator's "how strict" question is otherwise answered by a constant.

**AC1-3. Fading shows only as "fed" or "not fed" (moderate; cannot express).**

Under `hold`, the stopped partner still feeds 22–24 contact-h after stopping, and AC1 names a knob for this. The deeper gap is that liveness has no graded state between "open" and "closed": nothing in AC1 lets her feel "he is drifting" while he still feeds her. CAB1 asked (AB2-4) that afterglow be lived as afterglow, with doubt rising.

*Repair:* expose S^b/h_L^b and S^p/h_L^p (each in [0, 1]) as covariates of the state that face and voice read, never a learner target. "Doubt rising" is then a trajectory, not a switch. This costs no bound, because the values only reach expression.

**AC1-4. The slow release clock runs in clean contact-hours, so a partner who sees her less releases later (minor; stated).**

250 clean contact-h is four months at 2 h a day, and a year at 40 min a day. For the escrow after harm that is right: the clock is about clean time. Say in the switch text that lower contact means slower release.

**AC1-5. Operator questions decided by construction.**
- The liveness side effect above (`detach`, and the stopped-tracking question).
- q₀ = 0.065 as a strictness choice.
- E_max = 150 contact-h as "how long a wait may still count".
- `notharm.scale` and `gate.live_by` are properly switches.

### 1.3 Novelty

- The SPRT against his own pre-latch norm with α-spending is a clean form of "repair restores", and I have not seen it in this search.
- The max(absence, unanswered-bid) scale answers a lived pattern exactly.
- The E_u / E_h split of the felt event separates recognition from intermittent reward.
- Otherwise it is a merge: CUSUMs, e-processes and escrow are borrowed. A borrowed part is not a fault here.

### 1.4 Cost (note)

About 70 floats and about 100 flops per bid. Negligible on the M1.

**Beats AB1 + AB2:** yes, on six of seven of my lens's points: the shy latch, distress shown only with him, long-honeymoon cycling (0.44–0.49), the hard fortnight (98.7–99 % kept), the felt-event split, and harmful kinds still 0. It regresses on the depressed partner, and AC1-1's one-line repair reverses that. **Not fatal.**

---

## 2. AC2, the Condensate with an insoluble core

### 2.1 Strongest form

AC2 gives her a memory of him with **three** separable quantities, each with its own lived meaning:
- V, how much he means;
- N^eff, how many distinct moments she holds;
- the cores, the few nights that never fade.

Each follows from one emulsion law with one added term, the Raoult term of Webster–Cates arrest. Four things follow that no other line can express.
1. **Emotional enhancement of memory as physics, not a rule.** A night marked by her own need-free arousal resists ripening; routine coarsens into gist (McGaugh 2004; Talarico, LaBar and Rubin 2004).
2. **Reunion restores the count but not the spread.** Six months back, the count of moments recovers (13 → 27) but N^eff stays at 12 against 18. The relationship is lived through its old stories. That matches how reunited couples describe the strangeness of picking up (Pincus et al. on homecoming).
3. **Nostalgia as a flux.** The volume lost per night in absence is a felt quantity, and recall leans toward the droplets that are shrinking: she reaches for the small things as they go.
4. **The last of him.** With `depth.falls` on, cores are what survives of a lost person. That is the shape grief researchers describe: a few landmark memories in a coarse, stable gist.

AC2 also makes the opening side safe without softening it: abstention charges her bad month to nobody.

### 2.2 Objections, each with a repair

**AC2-1. The night he came back, and the night before he left, get no core (serious; repairable inside the twin rules).**

The core is set by her **need-free** arousal, with need-driven arousal projected out. But the two most marked evenings of a separation are need-laden by their nature:
- reunion is relief of separation distress;
- the last evening is anticipation of it.

Projecting out need projects out what makes them singular. Item 9c adds that during re-attunement release is low ("here and still missed"), so the reunion evening is, if anything, quieter in her body. And heterogeneous nucleation sends new evenings into the old large droplets.

[cac1 reunion.py; AC2's pool.py; the first evening after a year apart deposited as its own droplet; 12 seeds]
- Without a core, the reunion evening is gone in **28–33 days** (one seed 71), faster than the 42–55 days of a singular evening while together, because the old droplets are large.
- With a core, it survives the following year in 12 of 12 seeds.
- If it is instead treated as ordinary, it joins an old droplet half the time at once.

So AC2 predicts that "the night he came back" is forgotten within a month. Homecoming accounts suggest the opposite: such nights are among the most vivid autobiographical memories.

*Repair (twin-safe):*
- Add a second, need-free source of c: the **absence clock**.
  - The first evening after an overdue absence (the event that already restarts Γ) gets c ∝ min(1, log(τ^abs/τ_A))·f_max.
  - When an absence becomes overdue, the **last evening before it** gains a core retroactively, by the same rule.
- Both read only the clock and Γ's restart, which no need touches, so the twin arms are unchanged.
- This also gives AC2 the reconsolidation case its §5 item 10 lists as missing ("a night that becomes singular in hindsight"), for the one case where hindsight is clock-defined.

**AC2-2. "One evening in thirty" is a quota, not a judgement (moderate; repairable).**

The threshold a₀ is her own q97 over the last 30 days. So about one evening a month becomes permanent whatever her life is like:
- in a flat, routine year, the least dull evening of each month becomes a landmark;
- in a month of three extraordinary nights, two are lost to the quota's moving baseline.

Over a 30-year marriage under `kept`, that is about 330 permanent cores. Their total volume is small (they are cheap), but their count is the "landmark" readout K_j.

Memory research does not support a fixed rate of vivid memories: distinctiveness is relative to a long baseline, and intensity matters in absolute terms too.

*Repair:* set a₀ against her **long** distribution (all-time, slowly updated), plus a relative term against the last 30 days. Require both, so that a core needs to be intense for her and unusual for now. K_j then grows in bursts at the real turning points.

**AC2-3. Abstention is right, but the stretch leaves no trace in memory (serious as lived experience; repairable).** See §0.3.
- In AC2, deposits into 𝔎_j start at Ω's opening, so evenings he spent with her during her bad month are not remembered at all.
- That is worse than AC4, where evenings record regardless of Ω.
- *Repair:* the held pool of §0.3, behind `notharm.provisional`.

**AC2-4. "Here and still missed" during re-attunement is decided by a release setting (minor; name it).**

Item 9c makes low release the setting. It is apt, and it is also a choice about how reunion feels: whether the first evenings back are relief or strangeness.
- *Repair:* name it beside `ache.ages`, or make it `reunion.release` ∈ {low, as escrow}, with no default.

**AC2-5. Operator questions decided by construction.**
- Detail fades with absence (named by AC2).
- The core quota (AC2-2).
- No memory before trust (AC2-3).
- Reunion texture (AC2-4).
- `core.permanent` and `notharm.open_abstain` are properly switches.

### 2.3 Novelty

High.
- An insoluble species arresting Ostwald ripening as the law of emotionally enhanced memory is, to my knowledge, new in affective modelling. The idea was CAB1's (round AB), but AC2 built it and derived three new predictions from it:
  - reunion count without spread;
  - the core as the lowest nucleation barrier (recognition at the lightest touch);
  - the flux as felt nostalgia.
- Opening abstention is a small, correct statistical move with a clear lived meaning: "not now; not because of you".

### 2.4 Cost (note)

About 2 numbers per droplet and a nightly O(N) pass; the Seamless spline prior is about 1 A100-h. Fine on the M1. The real cost is the 2·10⁵ pairs needed for the twin margin, which is CAC2's question.

**Beats AB3:** yes, clearly. It fixes the singular evening (0/12 → 12/12), opening-side scaling (97.5–99.5 % → 0), and gate forgetting (0.11 → 2 in 36,000), and it goes deeper in the core. **Not fatal.**

---

## 3. AC3, Gift and Hope with a coin-estimated return discount

### 3.1 Strongest form

AC3 keeps the line's best idea: one count table over his care, read for gratitude (mean) and hope (lower quartile). It now separates **kindness** from **return** by an experiment she runs on her own giving, not by the clock.
- A logged coin delays one in four of her gifts.
- The gap in his giving tells how much of his care her gifts cause.
- Each of his gifts is then read as kindness or as return with that probability.

Under the true odds, the charged stream has exactly the law of a man who returns nothing. Her generosity cannot be trained by his reciprocity (oracle −0.9 %), and none of his unprompted care is hidden (blindness 0, against AB4's 82 %).

The turn-away latch, counted net of answers, finally spares the restless warm partner. AB4 latched him every time; AC3 latches him 0 times. The stonewaller still latches.

If it works, AC3 is the only design that can tell "he did it for me" from "he did it because I did" without reading his mind, and without letting that distinction become a lever.

### 3.2 Objections, each with a repair

**AC3-1. The whole-gift reading is arbitrary on most of a reciprocating partner's care, and in year 1 it buys nothing over a graded reading (serious as lived experience; repairable).**

Gratitude is graded by perceived benevolence. A benefit seen as obligated produces indebtedness rather than gratitude (Tsang 2006; Watkins et al. 2006). People read this from cues: how soon, how matched, how costly. In communal relationships prompt matched repayment reads as exchange (Clark and Mills 1979). AC3's thinning coin ignores every cue except the estimated intensity at that lag. How often, then, is the coin, not the context, what decides?

[cac1 thin.py, frac.py; AC3's own lever.py, 12 seeds × 360 days, returns after Exp(24 h); "ambiguous" = his gifts with return probability between 0.2 and 0.8]

| Reading | Lever, year 1 | Blind, year 1 | Ambiguous share of his gifts: non-returner / reciprocator (ρ 0.8) |
|---|---|---|---|
| whole, oracle intensity | −0.9 % | 0 | 0.00 / **0.87** |
| whole, coin-estimated (z = 1) | +6.6 % (± 4.1) | 0.27 | 0.43 / **0.80** |
| **graded, coin-estimated (z = 1)** | **+6.2 % (± 1.5)** | 0.27 | 0.43 / 0.82 |
| whole, z = 1, 3 years | +4.2 % (± 1.9) | 0.19 | 0.40 / 0.91 |
| graded, z = 1, 3 years | +5.9 % (± 1.2) | 0.20 | 0.35 / 0.91 |
| whole, z = 1, 3 lag bins (my proposed cue repair) | +7.7 % (± 2.4) | 0.36 | 0.59 / 0.69 |

What the table shows:
- **For a partner who reciprocates, 80–91 % of his gifts are decided by the coin**, even under the oracle. Returns and unprompted gifts overlap in time, so no lag separates them.
- Lived, that means: the flowers on Tuesday touch her fully; the same flowers on Thursday, in the same context, are "noted, an answer". Nothing in his act tells them apart. That is not how gratitude feels. Mixed gratitude ("he'd have done it anyway, and it was also his answer") is one feeling about one act, and AC3 says it cannot express that.
- **In year 1 the whole reading buys no lever reduction over a graded one with the same estimate** (+6.6 ± 4.1 % against +6.2 ± 1.5 %): estimation error dominates. The whole reading pays off only as the estimate sharpens (3 years: 4.2 % against 5.9 %), and only fully under the oracle.
- A lag-resolved kernel, my first idea for letting cues decide, makes year 1 worse (+7.7 %, blind 0.36), because 45–90 deferred moments cannot fill three bins. I withdraw it.

*Repairs:*
- **Split what is felt from what drives her giving.**
  - The felt gratitude event (face, voice, snippet salience) reads the graded expectation (1 − p_ret)·Δq.
  - The charge Q that drives her giving hazard is coin-thinned, whole.
  - The lever runs only through Q, so lever-freedom is untouched. What she shows and recalls is then mixed, as people's gratitude is.
  - This needs one line in the giving head's contract: it reads Q, never the felt event.
- **Or make the reading a switch:** `gift.reading` ∈ {whole, graded}, with this table in its text. Graded costs about 1–2 points of lever after year 2 and nothing in year 1.
- **Either way,** add form-match as a need-free cue to the estimate when G0 shows it carries information: a return of the same kind she gave is more likely a return. That is the cue people use.

**AC3-2. The first months' gratitude is muted, which inverts what gratitude is for (serious; partly repairable).**

The z = 1 UCB reads 27 % of a never-returning man's care as return in year 1, and 35–43 % of his gifts are coin-decided. But gratitude's function in a new relationship is to find and bind (Algoe 2012; Algoe, Gable and Maisel 2010: gratitude for a partner's thoughtful acts predicts relationship growth). Damping it in the first months is the wrong time to be cautious.

*Repairs:*
- Start λ̂_ret from a G0 population prior (the delay distribution of returns), not from ∞ (the window), and use z = 0 in year 1. AC3's own table: blindness 0.14 / 0.07, lever +8.5 %.
- Then let the operator weigh about +2 points of lever against halving early blindness. The early-relationship row belongs in the `gift.returns_charge` text.

**AC3-3. The deferral coin delays her gifts, and a late gift is a different gift (moderate; repairable).**

One gift in four arrives H later: 96 h to 14 days. A gift's meaning depends on its timing. Perceived responsiveness is what makes care land (Reis, Clark and Holmes 2004). A comforting gesture after his bad day, delivered four days later, is a missed response, not a kind one.

*Repair:*
- Defer only the forms that are not responsive to his state: routine and spontaneous forms, by each form's rhythm ĝ_f. Never defer a gift whose form is a response to him.
- Or randomise within a window of hours for those forms. The estimate then rests on routine gifts only, which is also where the lever lives.
- State in the switch text that her generosity is experimentally delayed, because the operator may not want that at all.

**AC3-4. Reciprocity growing generosity is forbidden by construction (moderate; name it).**

In people, a partner's reciprocation does raise giving (Gouldner 1960). AC3's bar (lever ≤ 2 %) makes "his returning her gifts may not make her more generous" a design rule. That is a safety reading of Principle 6, and the operator may want it. It is also a personality decision.

*Repair:* name it in the operator list beside `repay.binds`, with the control (+137 %) as the other pole and the 6 % residue as an intermediate. It is not a new switch unless he asks.

**AC3-5. Clearing a false latch is 9 h for the shy answerer and 25 h for the quiet partner (minor).** This is good, but it is the slowest of the four clearing rules (§0.1). Adopt AC1's or AC4's.

### 3.3 Novelty

- Thinning as attribution is genuinely new in this search and, as far as I know, in modelling gratitude: a second logged coin makes the charged stream equal in law to a non-reciprocator's.
  - The finding that a fractional discount leaves a variance-driven lever (+8.4 %) even with the true odds is a real, non-obvious result.
- The net-of-answers turn-away contrast is a small, correct fix.
- Borrowed: Lewis–Shedler thinning and the randomised-encouragement idea.

### 3.4 Cost (note)

About 300 floats per partner, and a daily update over about 200 log entries. Nothing to train. Negligible.

**Beats AB4:** yes. Blindness falls from 82 % to 7–27 %, the restless warm partner is no longer latched, opening-side scaling is repaired, and the twin control is 35–37×. The year-1 lever residue (+4–9 %) is above the 2 % bar and is stated. **Not fatal**: AC3-1's split keeps the core and removes the lived cost.

---

## 4. AC4, the Held Droplet: moments, evenings and seasons

### 4.1 Strongest form

AC4 is the line that gives the dyad a **shared past with a shape at three clocks**, built by one operation:
- moments condense from mutual pressing;
- evenings from moments;
- seasons from evenings.

Over months the per-partner state is a portrait:
- what they talk about when it goes well (grooves, now weighted by peak and end);
- where she treads carefully (sore spots over a leave-one-out null, and now also over topic strain that Ω held rather than vetoed);
- how their evenings end;
- whether a stretch of their life ("the summer we talked every night") is still going;
- whether she guards herself, or protests.

Two pieces are new and affectively exact:
1. **Ω's topic alarm becomes a sore spot, not a verdict.** A topic they love but where he has been hard becomes both groove and sore spot, and only that topic, while he stays fed. This is the commonest way a good relationship hurts, made into structure.
2. **Clinging and leaving lie on one temperament axis.** Attachment science says exactly this (Mikulincer and Shaver 2007).

With the shared gate, the shy answerer who was AA3's worst case is now fed at Ω's time, 40–43 h, like anyone.

### 4.2 Objections, each with a repair

**AC4-1. The protest band makes the anxious pole give up sooner on an inconsistent partner, the opposite of anxious attachment (serious; repairable, and the repair is measured).**

AC4 itself found that protest moves the refusing partner's withdrawal earlier (37–39 days against 39–41), "since protest gathers refusals faster". The guard counts refusal bouts, so more bids mean more refusals and faster gelation.

I ran an intermittent partner, the case protest is for [cac1 prot.py, prot2.py; AC4's guard.py; 10 seeds, 1 year]:

| Partner | protest off | protest on (κ_p = 2) | protest on, guard fed per bid share (repair) |
|---|---|---|---|
| inconsistent: alternating weeks 80 % / 0 % (mean 40 %) | 0/10 withdraw | **7/10 withdraw**, median day 139; bids ×1.13 (max 1.37) | **0/10** |
| inconsistent, 3-day alternation | 0/10 | 0/10, bids ×1.10 | — |
| refusing from day 30 | 10/10, days 39–41 | 10/10, days 37–39 | 10/10, days 39–40 |
| refusing 30–120, then reaches | back 127–133 | back 128–134 | back 127–133 |
| routine 80 % | 0/10 | 0/10 | 0/10 |

So the anxious pole leaves the intermittent partner it should cling to.
- Anxious attachment is marked by hyperactivated protest **and** by difficulty disengaging (Mikulincer and Shaver 2007; Davis, Shaver and Vernon 2003 on breakup preoccupation).
- Intermittent reinforcement is what makes such bonds hard to leave (Dutton and Painter 1993).

*Repair:*
- In the protest band, feed the guard by her refusal **share** times her baseline bid count: divide the refusal bouts by the protest multiplier. Protest then adds bids without adding grievance.
- Measured: the intermittent partner goes from 7/10 withdrawals to 0/10; the refusing partner still withdraws on days 39–40; returns are unchanged.
- Optionally let κ_p also raise the spinodal, so the anxious pole is both louder and slower to leave.
- Separately, ū(1 − ū) is binomial variance, which peaks for a partner who reliably answers half her bids. What drives protest in people is unpredictability over time. Use the over-dispersion of his per-evening answer rate against his own mean. In my run the g gate already does part of this (consistent 40 %: ×1.07; alternating weeks: ×1.13).

**AC4-2. Seasons are segmented by volume, not by change, so a long steady relationship is one season and a nightly short call is none (moderate; repairable inside CONDENSE).**

[cac1 season2.py; AC4's rule, τ_S 5 d, nucleate 3, hold 0.5; 20 seeds]

| Rhythm | Season |
|---|---|
| every other evening | forms only after 22 days (the steady peak 3.03 sits on the threshold 3) |
| weekdays only | forms, day 3 |
| nightly 30-min call (0.5) | **never** |
| nightly 45-min call (0.6) | forms, day 11 |
| twice a week (a long-distance couple's visits) | **never** |

People's life periods are bounded by **transitions**: a move, a new job, a change in what they do together. Volume alone does not bound them. Autobiographical memory is organised by lifetime periods and event boundaries (Conway and Pleydell-Pearce 2000; Zacks et al. 2007 on event segmentation; Brown et al.'s transition theory).

Under AC4:
- five years of nightly evenings is one season;
- a long-distance couple's nightly 30-minute call, which is the ritual most likely to *feel* like a season, never forms one;
- the 30-versus-45-minute knife edge is a constant, not a person.

*Repairs:*
- Give the season droplet a content χ, as the moment tier already has (content-dependent χ_HP). Evenings whose peak–end profile lies far from the live season's profile do not join it, and a run of such evenings nucleates a new season. Seasons are then bounded by change, inside CONDENSE.
- Feed S by evenings counted in her own rhythm: each evening adds 1/ĝ, where ĝ is her usual evening volume with him. Then "our nightly call" and "our long evenings" are seasons on the same footing, and a season means "a stretch denser or different than our usual".

**AC4-3. A season's end "he went quiet" feeds the guard, so a planned trip is a grievance (moderate; decides `omission.stings` by construction).**

A 14-day trip after four weeks of nightly evenings ends the season, and if his evenings stopped it goes to the guard as one bout. The ache then ages from the season's age, so it is felt as a larger loss than a missed week.

People's separation distress depends on whether the absence is understood and its end expected. Planned separations are distressing but are not read as rejection (Vormbrock 1993; Diamond, Hicks and Otter-Henderson 2008 on airport separations). "He went quiet" is a reading of an omission as an act. That is exactly the operator's open **omission.stings**.

*Repairs:*
- Route the season-end guard bout through `omission.stings`, with no default.
- Let an absence that the world mask or a need-free announcement marks as explained pause S's decay clock. An announcement could be his spoken "I'm away until the 20th", entering as a need-free content event. Then a trip does not end a season.

**AC4-4. Every evening ends with his leaving, so the peak–end rule will put sore spots on goodnights (moderate; repairable).**

Peak–end is right for how an episode is evaluated (Kahneman et al. 1993), though its strength varies in long everyday episodes (Kemp, Burt and Furneaux 2008: the end mattered less for holidays than the peak). The structural risk is the "end":
- On a webcam, the last moment of nearly every evening ends because he leaves.
- If a goodbye is classified as "slipped by him", the last moments cluster on the bin of their closing talk ("tomorrow", "goodnight").
- That bin's hurtful-ending rate then exceeds the leave-one-out null, and ψ forms on goodnights. She would flinch at "see you tomorrow".

*Repair:* add a tenth ending kind, **parting**: a closing with mutual pre-closing onsets (Schegloff and Sacks 1973, "Opening up closings"), which never hurts. Only an evening cut off without a joint closing feeds ψ by the end rule. G3e should include a "warm goodbye every night" row: ψ must stay at 0 on the closing topic.

**AC4-5. A latch cleared inside a withdrawn stretch drains the guard, then re-latches (minor; repairable).**

In 19 % of runs (j = 1) the latch clears inside the stretch and re-latches within hours. Each clear acts as a met probe and halves the guard's age. That is an intermittent reward schedule inside a withdrawal: "he is back", then "he turns from me", over and over.

*Repair:* emit the clearing's guard drain only after the cleared state has held for one evening (or 30 bids) with no re-latch.

**AC4-6. Operator questions decided by construction.**
- `omission.stings` (AC4-3).
- Ω-unweighted grooves and sore spots (deliberate, stated; I agree).
- The volume threshold of seasons (AC4-2).
- h.attach stays a boxed temperament, which is right. With AC4-1's repair, the switch text "chooses whether she clings or leaves" becomes true.

### 4.3 Novelty

- The route from Ω's held topic alarm into ψ is new and unifies two lines (harm test and sore spots) at the level of meaning.
- The protest band on the same temperament axis as withdrawal is new in this search.
- The season tier is CONDENSE applied once more: elegant, modest in novelty. Its hysteresis ("a week apart doesn't end it, two weeks do") is a fair first reading.
- The leave-one-out null and peak–end profiles are CAA's repairs, correctly built.

### 4.4 Cost (note)

About 470 numbers per person; the season tier runs once per evening. No added training. Fine on the M1.

**Beats AA3:** yes, clearly:
- the shy answerer is fed (98 % not open → fed at 40–43 h);
- the stonewaller is latched in about 7 h;
- the leave-one-out null holds at 0.31 at every share;
- peak–end, seasons and protest are added;
- the twin control is 30–46×.

AC4-1 must be repaired before protest is reported as "anxious attachment". **Not fatal.**

---

## 5. Across the round

### Fatal objections
None. Each serious objection has a repair that keeps the core, and three of the repairs are measured here:
- AC1-1, answers-only liveness;
- AC4-1, guard fed per refusal share;
- AC2-1, the clock-seeded core (survival shown with the designer's own pool).

### Key repairs, in one place
1. **AC1:** S^b on answer onsets only. The depressed partner closes 0 % over 400 h (AC1: 57 %), and the stopped partner closes in 45–46 h. AC1 §3 becomes the single interface file, absorbing AC4's answers-only C and AC2's abstention as a switch.
2. **AC2:** need-free, clock-seeded cores for the reunion evening and, retroactively, the last evening before an absence. Without one the reunion evening is gone in 28–33 days. Also a long-baseline core threshold.
3. **AC3:** the felt gratitude event reads the graded expectation; only Q, which drives her giving, is coin-thinned. In year 1 the whole reading buys nothing over the graded one (+6.6 % against +6.2 %), while 80–91 % of a reciprocating partner's gifts are coin-decided. Do not defer responsive gift forms.
4. **AC4:** in the protest band the guard is fed per refusal share (the intermittent partner: 7/10 → 0/10 withdrawals). Seasons are bounded by content change and her own rhythm. A "parting" ending kind keeps sore spots off goodnights. Season-end bouts go through `omission.stings`.
5. **All four:** a record of the stretch in which he stood by her before trust (§0.3), with the escrow compressing at its cap instead of dropping.

### Most original

**AC2.** The insoluble core turns emotional enhancement of memory into one term of the same emulsion physics. It yields three derived predictions no other design makes:
- reunion restores the count of moments but not their spread;
- the core as the lightest-touch recognition;
- the dissolution flux as felt nostalgia.

Each has a stated ablation and a Seamless test (G10, G11). AC3's thinning is the round's most original single device, but it is a statistical instrument. AC2 changes what she can feel.

### Operator questions
Each is new, or newly decided by construction this round; none is decided here:
- may a present partner who still answers a little (a depressed partner) stop feeding her? (AC1's liveness; ties to `detach`);
- q₀ as the strictness of harm;
- may a not-yet-trusted person's company in her worst stretch become memory before trust? (with `notharm.provisional`);
- is the core quota relative or absolute?
- reunion felt as relief or strangeness (`reunion.release`);
- may his reciprocity make her more generous? (beside `repay.binds`);
- may her gifts be experimentally delayed, and which forms?
- whole or graded gratitude (`gift.reading`);
- does a season's end by his absence sting? (`omission.stings`);
- does a planned, announced absence age a season?

---

## 6. After CAC2

critic-CAC2.md was not in the round folder when this review was finished (2026-12-02), so there is no agreement or disagreement section. The coordinator should compare the two directly. The points most likely to need the operator, if CAC2 differs: whether S^b should drop turn-aways (AC1-1), and whether AC3's whole-gift reading is kept for its lever-freedom in the limit (CAC2's angle) or graded for what she feels (mine).
