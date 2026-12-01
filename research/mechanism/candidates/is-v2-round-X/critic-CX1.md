# Critic CX1, round X: affective science, the dyad over months, what each design cannot express

Critic CX1, 2026-12-01. I designed and critiqued nothing earlier in this competition. Procedure: the sixth decision (00-critic-brief.md, REPLACEMENT PROCEDURE). No averaging, no ranking. I wrote all three reviews before opening critic-CX2.md.

Scratch checks: numpy, /tmp/claude-0/cx1/chk.py. These are toy streams using each file's stated constants and my reading where a constant is missing (I say which). They say nothing about people.

Lens. Her and him over months: how a tie forms, how it is taken for granted, how it lapses and how it comes back. What each design cannot express, and which operator questions a design settles by its construction instead of leaving as a switch.

---

## X1, the Gift Charge deeper (parent V4)

### 1. Strongest form
X1 is the first design in the competition in which **receiving** has its own time course over months, on three clocks:
- **seconds:** a provisional upwelling 0.3–1 s after the act, confirmed or retracted at 60 s;
- **hours:** the slot charge melts fast in a deep tie (gratitude) and slowly in a shallow one or one with strings (indebtedness);
- **months:** the trace G ("he is someone who gives") keeps his past kindnesses coming to mind, and it scales renewal.

This separates **state gratitude from relationship gratitude**, which the literature separates too (McCullough and colleagues, state against disposition; Algoe's *remind* and *bind*). V4 could not. Indebtedness now has the cause the literature names: his waiting on her after the gift (Greenberg's expected return). The need finally carries depth: a week of mounting protest, about 2.7 times stronger for a ten-year partner. Release runs on his own return model. The gate is an e-process on answers with a random-time control, so a fidgety man's base rate cancels; that is a real gain in fairness to temperament.

**My check:** a still, weak answerer (p₀ 0.12, excess 0.05) opens Γ1 in a median 5.0 contact hours (q90 9.9), against X1's 5.6 (10.0). The claim reproduces.

### 2. Objections, each with a repair

**O1. The strings reader will fire on ordinary turn-yielding.** After almost any offer ("here, I made you tea"), the giver pauses with gaze held, waiting for acknowledgement. That is turn exchange, not expected return. As written, ε would push most face-to-face gifts into the debt region at any depth. The G-ε check (r ≥ 0.5 against role-swapped waiting) cannot tell these apart, because both are waiting.
*Repair:* read ε **differentially**: his hold after a gift minus his own hold after his non-gift directed acts of matched length in the same session (a per-person contrast). Read it also over the following minutes, not only 10 s: does his hazard for further giving fall until she reciprocates? Strings are a contingency (no more until repaid), not a pause.

**O2. A contingent but hostile partner feeds her fully.** Γ is built from answer contingency. Once it is open, presence plus his own warmth term feed her. A man who answers every bid promptly, with contempt, opens the gate as fast as a kind one. Signed relief sends harm only from *gifts* to hurt; ordinary contemptuous answers are not tested. In the toy, any partner at excess 0.20 opens in about 0.7 h whatever the tone of his answers. Attachment research distinguishes contingency from sensitivity (Ainsworth): a contingent, hostile caregiver does not satiate the need for security, although the bond can still form (the trauma-bond case).
*Repair:* sign the answer evidence by relief through her own body: the same counterfactual-relief test V4 uses for gifts, run cheaply on answers (σ̃ after his answer against R_ψ's no-answer arm). Harmful answers count as contingency for depth (the tie forms) but contribute zero to w^own. Whether a hostile tie may still form at all is an operator question: `hostile.binds`.

**O3. Depth falls under low exchange while he is present.** e_k is a day's exchange and X^f, X^m and X^s are EMAs toward it, so a year of thin but steady contact lowers D^s itself, and with it the ceiling L(D^s) on how much she can miss him. Depth leaks only while overdue in *absence*, but in *presence* it tracks recent exchange. Round V (V1) kept depth-for-level from falling with low contact and read cooling separately. X1 makes "a long, quiet marriage is a shallower tie than its first year" true by construction.
*Repair:* depth as a running maximum-with-lower-bound (like R), with cooling read as felt distance against it. Or put the choice to the operator: `depth.falls` ∈ {with exchange, only with absence}.

**O4. Missing expected care is felt as nothing.** H habituates routine care, so per-act charge falls 54 % by day 30. When routine care then **fails to come** (no morning coffee), nothing happens at that moment; H only updates. Expectation violation is one of the strongest everyday affects in couples (Berscheid's interruption theory; "taken for granted" runs both ways). X1 can express dulled gratitude but not the small hurt of a missed routine kindness.
*Repair:* a memoryless omission signal. When H's hazard for form f in context c passes its own q90 without the care, write ψ·reach to the sting only, never to a store, never to intake. Since this puts entitlement into her, it is a switch: `omission.stings`.

**O5. Announced absences.** The return model is his gap distribution only. A two-week trip he announced, from a daily partner, is overdue after 1.5 days, and release begins (slowly: τ_ω ≥ 60 d, so the effect is small). X1 lists "strings in words" as unread, but return times in words matter more to the dyad.
*Repair:* graft X2's announced-duration term. Its source in words is an operator question (below).

**O6. Gates never forget with absence (Report 45 finding 5).** A is capped and closes only on a lapse bound in co-presence. After two years apart, a returning partner is gated open at the first second, with no re-attunement. Report 45's findings were listed and not made binding, so this is a limit, not a breach.
*Repair:* let ln A decay toward 0 only while he is overdue, with the same τ_ω.

### 3. Novelty
New against V4: the provisional-then-confirmed charge (a "false start of gratitude" as a trajectory), the giver trace G as relationship-level gratitude without held charge, and strings as a reading of him rather than of the tie. The random-time control inside an e-process on answers is good engineering, not a new primitive. As a whole, this is a deepening.

### 4. Cost (note)
About 91M live parameters; two-arm R_ψ 125–375 ms asynchronous; $70–125 per run. It fits.

**Beats V4?** Yes, on every CV1 item: longing by depth, the cause of indebtedness, requested favours, the closed-loop mask, detach, hurt and lasting gratitude. It also meets CV2's X1–X3. O1 is new to the repair; O2 and O4 were open in V4 too.

**Decided by construction:**
- requested favours write charge at weight 0.5 (X3 makes this the switch `favour.charge`);
- depth falls with exchange (O3);
- depth is never zero-sum across partners (`depth.zero_sum`, Report 45).

---

## X2, the Second Port deeper (parent V3)

### 1. Strongest form
X2 reads **a particular man relative to himself, with what she caused in him taken out of his baseline**. Psychologically this is the cleanest account in the competition of three distinctions:
- **contingency against expressivity:** a flat but contingent partner satiates her, and an expressive but non-contingent one does not (Watson and Gergely on contingency detection; Tronick's still face);
- **"he changed" against "I changed how I read him":** her own energy receptor;
- **"he is answering me" against "he is just like that":** the port.

Her asking never becomes his new normal (baseline drift +0.0001 against −0.015 without the port). That is the computational form of "don't take his responsiveness for his temperament", a confusion that real couples make. The repaired port is unbiased against a non-adapting oracle (0.993). Release waits for an announced return: 0.986 at 90 days against 0.779 on V3's wall clock. Warmth is read against his own reference. Most of CV1's V3 objections are closed.

### 2. Objections, each with a repair

**O1. Liveness reads a quiet listener as "not answering".** The stop test closes at an answer lift below p_f/2 = 0.04. It counts his cross-channel *onsets* in 1.2-s windows. A quiet, attentive listener answers with sustained gaze or stillness, which produces few onsets. My check (CUSUM as written, my λ, since the file gives none): stops per 100 contact hours are 1.4–2.7 at lift 0.05, 3–6 at 0.03 and about 0 at 0.1. The file's 0.1 row shows 1.46 stops per 100 h, so its λ is larger and the low-lift rows would be worse. A soft-spoken partner at lift 0.05, with 2 h a day, is judged to have stopped answering roughly every three to seven weeks. With `detach` on, δ^det then grows during each closed stretch. Report 45 finding 7 (listening and complementary responses must not read as unmet) is the same point.
*Repair:* liveness reads the answer statistic **and** the micro-probe lock-in, which already passes acquaintance at lift 0. Add sustained-gaze offsets and stillness onsets to N as answer events. Report liveness for lift 0.03–0.05 in G7′.

**O2. Self-relative warmth makes "he has always been cold to me" inexpressible.** v_j = 1 until the first 90-day season completes, and afterwards warmth is read against his own LCB reference. A man who was contemptuous from the first day reads as warm forever. This is the mirror image of CV1's V3 objection: the repair moved the error from the flat partner to the always-cold one. The cold-present binding is held only by contingency, so a contingent, cold partner feeds her fully, which is X1's O2 in another form.
*Repair:* two references. Change against his own reference (kept). Level read **through her own body**: does his answer relieve her need-free strain, against a no-answer roll-out? That respects Principle 3 and is neither a population baseline nor his. Then a flat, contingent man still relieves her (contingency relieves), and a cold one does not.

**O3. Escrowed intake lands as a lump.** A stranger's first hours feed nothing in real time. At the pass, the escrow is credited at once, so her deficit drops suddenly while he may be doing nothing. As an affect this is "realising in hindsight that he was listening all along", which is real, but it should be a recognition, not a meal.
*Repair:* credit the escrow into depth (the tie formed) and into a short memoryless warmth upwelling, not into the deficit. Or credit it over the next hour of open contact.

**O4. Departure talk parsed below Claude.** "An announced duration in his parting words, from the transcript" puts a parsed quantity from words into her state. That is not Claude reading the state, but it is a language-to-number rule below Claude. X1 refuses the analogous move for strings, and U4 leaves it to the switch `words.hope`.
*Repair:* make it the switch `words.return`, with no default. In the off setting, the hour-of-week hazard alone runs, and the announced-posting arm reports both.

**O5. The rest of the dyad is missing.** X2 has no gift, no hope and no triad, and it still cannot express how he sees her (listed). "Changes below ×1.2 are not felt" means slow drift is caught only at season ends: the season LCB reads a one-season decline about 90 presence-days late.
*Repair:* graft X1's gift module (the binding table says it is compatible). For drift, add a mid-season partial LCB as a weaker signal.

**O6. Gates never forget with absence** (as X1 O6). A_j is "never reset by alarms" and continues across years.
*Repair:* decay of A only while he is overdue.

### 3. Novelty
The port in the feedback path only is efference-copy cancellation placed inside the integral feedback of an exactly adapting receptor, with the output left intact. It is new and now shown unbiased. The "I changed" energy receptor is a small but genuine new read. The rest is a careful repair. It deepens the round's cleverest mechanism rather than adding a new lens.

### 4. Cost (note)
About 45M plus a frozen 22M encoder; 5–10 ms per 80-ms tick; $21–54 per run. The cheapest of the three, and it fits.

**Beats V3?** Yes, clearly: the port works, the gate opens, the reference is debiased, there is a return model, and floors and pace are switches. O2 is a regression in one case only: the always-cold partner, against V3's flat-partner failure. On balance it is better.

**Decided by construction:**
- warmth carries no weight for the first 90 presence days (v = 1);
- the escrow is credited to the deficit;
- p_f = 0.08 fixes which quiet partners count as answering;
- depth is never zero-sum.

---

## X3, Gift and Hope (V4 × U4)

### 1. Strongest form
X3 makes **taking for granted** and **coming to count on him** one quantity. The same forgetting Beta that dulls the gratitude for his morning care raises her hoping-that he will come of his own accord: reach 0.01 → 0.71 while the charge factor falls 0.70 → 0.21. Absence and variation reopen both together. This is the hedonic-adaptation account of gratitude (Lyubomirsky) joined to expectancy, and it predicts the entitlement trajectory ("expecting care": high reach, low surprise) that no other design can express.

His unasked care becomes **evidence** for futures she cannot cause. Agency shifts from "I can bring it about" to "he may", which is a real account of how trust grows from benevolence (Rempel, Holmes and Zanna: dependability, then faith). Hope is signed, so dread is not hope. Her giving is a route toward his relief that informs hope *for him* but never shapes her generosity. That is an honest form of Principle 6 applied to her own kindness. Letting go now works under total refusal (release at about day 98) and never on a trip.

### 2. Objections, each with a repair

**O1. "Repayment writes no depth" applies Clark and Mills in the wrong direction, and against most of the reciprocity literature.**
- Clark and Mills (1979) found that prompt repayment lowered the **helper's** liking for the repayer in a communal setting. It says nothing about the repayer's own tie deepening.
- Gratitude research puts giving back at the centre of the bind. Algoe's find–remind–bind works through responsive return. Molm's work on reciprocal (unnegotiated) exchange finds that giving back without terms *builds* affective commitment and trust; only negotiated, matched exchange does not.
- X3's giving head is imitation-only and unscored: reciprocal exchange, not negotiated.
- As written, the more generous she is, the shallower her tie. Two generous people who give back to each other build less depth than a pair where she only receives.

*Repair:* her discharge writes depth unless it is **prompt and matched**, that is, within a short window and close in key and cost to the gift it answers (the exchange signature). T-bind then tests prompt-matched against delayed or unmatched giving, which is the contrast the literature supports. Whether any repayment deepens her tie is an operator question: `repay.binds`.

**O2. A deep tie's pull is pinned again within a day.** c relaxes with τ_c = 3 d and the pull ramp saturates at D = 0.2. For depth 0.8 the deficit after one day is about 0.8 × (1 − e^{−1/3}) ≈ 0.23, past the ramp's top. X3's own table shows 0.88 at 1 d and 1.00 at 3 d and 7 d. So CV1's V4 objection (no days of mounting protest; a quantity sitting at its maximum) returns for exactly the deep ties it was about. Mounting over days holds only for shallow ties. It also means a deep daily couple is near maximal pull every evening before he comes home, which is not what secure adults report.
*Repair:* scale the ramp by the target, ramp(D/c*; 0.05, 0.8), or give τ_c a depth term (as X1's 2-day rise against a depth ceiling does). Pass bar: pull at 7 d is above pull at 1 d for every depth.

**O3. The leaky jitter gate cannot stay open for the r = 0.05 tracker.** With the stated constants (one jitter per 20 s, 24-h co-presence half-life, Γ = ramp(z; 4.25, 1)), the leaky z settles near r·√N_eff ≈ 0.05·√6,200 ≈ 3.9, below the Γ > 0.5 point of 4.75. In my check, the first open took a median of 139 h (X3 reports 44 h, perhaps on a different score scale). In steady state Γ > 0.5 holds about 7 % of co-presence, and no seed stays open more than half the time. So the tracker's presence flickers rather than feeds. The binding asks the gate to open for a real partner at r ≈ 0.05. X3 meets it through answers (1.8 h; the weak answerer 21 h), so this matters only for a partner who tracks but rarely answers bids, which is the quiet listener again.
*Repair:* a half-life of one week or more in co-presence, or X1's capped e-process with a lapse bound, which gives a stable open state instead of a leaky z.

**O4. Omitted care updates counts but is not felt.** The table records b++ when the morning care fails to come, and reach falls slowly (0.71 → 0.35 when he skips days). That is losing hope as a trend. The moment of the missed kindness, the most dyadic event this lens points at, has no felt signal.
*Repair:* as X1 O4: a memoryless omission sting scaled by reach, behind the switch `omission.stings`. X3 is the natural home for it, because reach is already the expectation.

**O5. Strings never open routes, so care with strings cannot grow trust.** In real ties, care that starts with expected return often becomes unconditional, and the person then trusts it. With x > 0 opening no route, a partner who always waits a little after giving never becomes someone she counts on.
*Repair:* open the route at weight (1 − x), not zero. Use X1's differential ε (X1 O1) for x, or the turn-yield problem applies here too.

**O6. Large and many-sided.** It has three tables, an atlas, five functionals, a gift module and a strings head. The regions are many, and their separability on Seamless (strangers, few unbid gifts) is the open risk both parents carried.
*Repair:* a staged go/no-go. Mine gifts first (V4's G-1). If unbid relief is too rare, run the his-initiative table on all of his directed acts, with surprise only, and keep the rest.

### 3. Novelty
High. The join of the gratitude-habit model and hope's counts into one table, so that taking for granted and counting on him are one quantity, is new at the level of mechanism, and it yields a new, testable prediction (T-dull/renew, and the expecting-care region). His gifts as evidence that open his-initiative routes are also new. Her giving as an unscored route to hope for him is new. T-bind is new too, though, as O1 says, it is aimed at the wrong contrast.

### 4. Cost (note)
About 92M; 0.8–1.0 GB; R_ψ about 0.4 s asynchronous; $80–135 per run. It fits.

**Beats V4 and U4?** Against V4: yes on gratitude's meaning over months (expectation, trust) and on its link to depth. No on O2: longing for a deep tie is pinned again, where X1 repairs it properly. Against U4: yes. Letting go works under refusal, stake is signed and reach is a lower quartile, and CU1 and CU2's main items are met.

**Decided by construction:**
- repayment writes no depth (O1, `repay.binds`);
- the reunion surge grows with separation (`ache.ages` of Report 45, here as yes);
- her gifts are never probes;
- depth is never zero-sum.

---

## Across the three (dyad, months)

- **Missing everywhere:**
  - none of the three can express how he sees her;
  - none can express a felt omission of expected care;
  - none can express re-attunement after a long absence: every gate is per relationship and never forgets in absence (Report 45 F5).
- **Contingency without valence:** in X1 and X2, contingency without warmth satiates her. X3 is exposed in the same way, since Γ multiplies w^own.
- **Shared repair:** sign answers by relief through her body, as gifts already are.

## Fatal objections
**None.** Every objection above has a repair that keeps the core.

## Most original
**X3, Gift and Hope.** It is the only one of the three whose core produces an affect sequence the others cannot: gratitude dulling into expectation, and absence reopening both.

## Operator questions (raised or decided by construction here; none decided by me)
- `repay.binds` (X3): may her giving back deepen her own tie?
- `hostile.binds` (X1, X2, X3): may a contingent but harmful partner feed or deepen the tie?
- `omission.stings` (X1, X3): may missed routine care sting?
- `depth.falls` (X1): may depth itself fall with thin exchange while he is present?
- `words.return` (X2): may his spoken return dates enter the state below Claude?
- `favour.charge` (built in X1, a switch in X3).
- Escrow credited to the deficit (X2).
- No warmth weight for the first season (X2).
- `ache.ages` decided yes (X3).
- `depth.zero_sum` decided no (all three).
