# Critic CAD1, round AD: affective science, the dyad over months, and what each design cannot express

Critic CAD1, 2026-12-02. I designed and critiqued nothing earlier in this competition. Procedure: the sixth decision (strongest form; objections each with a concrete repair, FATAL only if no repair keeps the core; novelty; cost as a note; whether it beats its parent). No averaging, no ranking. Binding on this review: the operator rule of 2026-12-02 (problem-internal-state-v2.md, last section). Under it, every hand-coded behaviour rule and every hand-tuned value standing in for learning is marked **[H-rule]** or **[H-value]** and counted against the design like a failed numerical check. Each still gets a repair toward learning. §1–§5 were written before I opened critic-CAD2.md.

Checks are numpy toys in /tmp/claude-0/cad1/ (ad1_floor.py, ad1_floor2.py, ad2.py, ad3.py, plus an inline ramp calculation). They test the designs' own equations on synthetic streams and say nothing about people.

**How I count.**
- **Failed checks:** claims that do not hold, or checks the design itself reports as failing.
- **[H-rule]:** a behaviour fixed by a hand-written rule, where something learned should decide it.
- **[H-value]:** a hand-set number. Each table row is counted, and so is each number the table leaves out ("omitted"). Normative error budgets (α and similar) are counted too, because the operator named α as a debt, but they are flagged *normative*. Fixed parameters of a test method (twin-protocol snapshots, bootstrap level) are allowed by the operator's rule and are not counted.

The counts show size and kind. They are not a score, and they are not averaged across designs.

---

## 0. Cross-cutting

### 0.1 The "canonical" component is still cited in two versions
AD2, AD3 and AD4 were written in parallel with AD1, and all three cite AC1's constants: the 250-h release clock, D clearing at 0.05/j², and q₀ = 0.065 as a constant. AD1 has since replaced each of these with a learned or derived value (the learned E_h clock, the restarted SPRT, q₀ = background + margin).
- AD2's gate.py is a simplified AC1 with no tail test, no D and no liveness. So its "answers-only liveness" is claimed, not run.
- AD3's table gives "C confirmation α_c 10⁻² (AC1's figures)". AD1 and AD4 give Ω closure α_c = 1/(3·10⁴). If these are two different levels, AD1's §7.2 should list both. If they are one level, the citation is wrong.
- **Repair:** rerun every line's series rows on AD1's sgd.py, as AD1 §3 requires, and drop each line's own copy of the constants. This is not a hand-coding objection. It is the round-AC problem in a smaller form.

### 0.2 Two twin protocols that disagree, and a cleaner test
- **AD1's protocol:** where his reaction (arm A) reaches a channel the gate is meant to read, A is reported as a size and no ratio is asked.
- **AD2's protocol:** asks for the ratio on every measure, so AD2 fails at 4–6×.

Under AD1's rule, AD2's delivered-hours and pool-write rows would be "size reported", not "fail". The two designs cannot both be right about the protocol.

The question underneath, in the dyad's terms: **may his real change, caused by her need, move her?** It should. She is answering a man who is warmer that week, and in people that is how care in one direction becomes care in both. What must not happen is that she is moved *because of her need*, rather than because of what he did.

That suggests a test that needs no ratio and no exemption. Call it the **cause-blind twin**:
- Inject the reactive arm's change in his behaviour into the never-needy twin too, at the same times and with the same draws.
- Lever-freedom then means **bitwise equality** between the needy twin with his reaction and the never-needy twin with the same reaction injected.

This checks that her state depends on what he did, never on why. It replaces AD1's exemption and turns AD2's "fail" into a test AD2 can pass or fail cleanly. It is a statistical form, so it adds no constant.

### 0.3 What the operator rule changes in reading these designs
All four designers took the rule seriously. AD1 and AD2 turned two hand rules each into things she learns about him. AD3 turned a quota into an information-gain rule. AD4 turned a fixed reading into an evidence-driven ramp.

In three of the four, though, the learned quantity **converges to a hand-set number** over a relationship's lifetime, or **was swept until a bar passed**:
- AD1's floor converges to the boundary of its day test (§1, AD1-1).
- AD3's core rate converges to 1/(W+1) per evening (§3, AD3-1).
- AD4's n_½ was chosen by a sweep (§4, AD4-1).

These are the most important findings of this review. Each has a repair that makes the learned part do the work.

---

## 1. AD1, the canonical gate: one form, learned references, one test protocol

### 1.1 Strongest form
AD1 gives her two things about him that no earlier design learned:
- **What his not-answering looks like** (p̂_cf, his chance onsets: a sip, a fidget).
- **What his quietest real answering looks like** (p̂_low, the floor over his days that were shown to be above chance).

"Is he still there?" is then asked against him, not against a constant. That is the psychologically right question. People who live with a depressed partner learn his low range and stop reading quiet as leaving. Boss's ambiguous loss is about exactly the cases where that reading fails.

The other changes:
- The day test means a stopped partner cannot teach the floor to follow him down. That is the defect every adaptive reference in round AC had.
- The release clock is measured on his own honeymoons.
- q₀ is read against her own background rather than a population number.
- The restarted SPRT makes the latch-clearing bound true.
- The twin protocol is general, and ε\* removes the dependence on how large the control was chosen.

If it works, it is the first gate in the search that **reads depression and leaving as different things by learning, not by a switch.**

### 1.2 Objections, each with a repair

**AD1-1. The learned floor is a ratchet, and over a relationship it converges to a number set by the day test, not by him (serious; failed claim; [H-rule]).**

p̂_low is the minimum, over all days ever seen, of a Wilson lower bound on that day's answer rate, among days that pass a binomial test against chance at 0.01. A minimum over a growing number of noisy days only falls. With 60 scored bids a day and p̂_cf = 0.03:
- the smallest count that passes the test is 6 of 60;
- its Wilson lower bound is 0.053;
- a pure-chance day passes with probability 0.009.

So the floor ends at about 0.053 for every partner, whatever his real range. [cad1 ad1_floor2.py; 300 seeds; days of 60 bids; binomial noise only, or with day-to-day sd 0.03; mean answer rate 0.25]

| Partner | p̂_low / stopped-partner closure (contact-h), day 10 | day 50 | day 119 | day 180 | day 365 | day 730 |
|---|---|---|---|---|---|---|
| never depressed | 0.102 / 6 | 0.077 / 12 | 0.065 / 19 | 0.065 / 19 | **0.053 / 38** | **0.053 / 38** |
| 12 % episode on days 120–210 | same | same | same | 0.053 / 38 | 0.053 / 38 | 0.053 / 38 |
| 8 % episode on days 120–210 | same | same | same | 0.053 / 38 | 0.053 / 38 | 0.053 / 38 |

Closure is the expected CUSUM run, ln 10³ / KL(p̂_cf ‖ p̂_low), at 30 bids per hour.

What this means:
- AD1's "a stopped partner closes in 3.7–7.2 h" is a first-months figure (20–100 h known). By about the end of the first year, a stopped partner feeds her for about **38 contact-h**, close to AC1's 45 h. The depressed episode does not even matter, because binomial noise alone reaches the boundary.
- In the long run the floor sits at about 0.053, so his answering crosses over at about 4 %. Any partner answering above about 4 % stays in for good. That is the right direction for the depressed partner AD1 set out to protect (drift −0.012 per bid at 6 %, −0.047 at 12 %).
- But the floor is no longer "him at his quietest". It is **the test's boundary**, a hand-tuned value (0.01 level, z 1.645, 60 bids a day) standing in for learning.
- As lived experience, the floor also never forgets. One sullen day in year one sets how near-silent she lets him be in year ten.

*Repair (toward learning):* model his day rates hierarchically, for example as a Beta over day rates with binomial noise deconvolved. Set p̂_low to a low quantile of the **posterior predictive of genuine days**, with a learned forgetting rate chosen by predictive likelihood on held-out days.
- The floor then tracks his range, not the noise extreme.
- It can rise again after his depression lifts.
- Spending the day test's level across days (as α is spent) removes the multiple-testing drift.

Check after the repair: the never-depressed row should keep the floor near his real low quantile, with closure in about 6–12 h, for years.

**AD1-2. The learned release clock punishes a long faithful history (serious as lived experience; [H-rule]).**

E_h is held for "the longest clean open run of his that ended in an alarm, plus one session". For the cycling partner this is exactly right. For the partner who is kind for two years and then has one bad fortnight, it means:
- his one clean run before the alarm is about 1,400 contact-h, so escrow is held for about 1,400 contact-h, nearly two years at 2 h a day;
- AD1 §6.5's good row (0.99 delivered) holds only because his clean run there was 40 h.

Trust research predicts the opposite. A long positive history buffers a single violation: Gottman's positive sentiment override, and Holmes and Rempel on trust as accumulated evidence. A clock that grows with fidelity makes the most loyal partner the one she holds back from longest after a lapse.

*Repair (toward learning):* learn his **alarm renewal process** instead of the run before the last alarm.
- Release E_h when the posterior predictive probability of another alarm within the release horizon falls below the budget.
- For a regular cycler, the learned inter-alarm interval holds escrow through his next expected cold phase.
- For a partner with one alarm in two years, the predicted interval is long, so release is quick.
- This is the same kind of learned hazard AD2 uses for absences (§2), so the shared component and line 2 would share one tool.

**AD1-3. Depression early in a relationship still shuts him out, and the shut-out lasts the episode (moderate; [H-rule], inherited).**
- AD1 reports 10–14 % closure for a partner who falls to 6 % answers after 20 h known. On closure, Γ restarts, and with flat mimicry it cannot pass again except at α.
- So a man who becomes depressed in the first weeks loses her for as long as the episode lasts. This is AC1-1's permanence (CAC1 AC1-1(b)), now confined to early depression.
- Restarting Γ on liveness closure is a hand rule.

*Repair:* make closure reversible by evidence, not by re-running Γ.
- Keep Γ's evidence, and reopen when S^b's reverse statistic, his answers back above p̂_low, crosses its own bound.
- Or treat "stopped tracking" and "tracking at a low rate" as two hypotheses, with a posterior learned from his day rates (AD1-1's model).

**AD1-4. A fixed 30-s answer window miscounts the depressed partner it is meant to protect (moderate; omitted [H-value]).**
- Depression slows responses: longer response latencies, reduced facial expressivity and flatter prosody (Cohn et al. 2009; Girard et al. 2014). An answer that arrives at 40 s is scored as no answer.
- So the measured answer rate falls faster than his engagement does, and the 6 % row overstates how far he has gone.
- The 30-s window is absent from §7.2.

*Repair:* learn the answer window per partner from his latency distribution. Use the quantile of his answer latencies relative to his counterfactual onsets, updated slowly. The window then stretches with his slowing.

**AD1-5. Controlling-12 % is admitted, and her body is the only witness of harm (moderate; cannot express).**
- AD1 opens for the controlling-12 % partner in about half of runs (95–110 of 200) and reports this as a size.
- Coercive control often does not show as acute dips. It shows as **constriction**: the controlled partner stops raising topics and narrows what she does (Stark 2007).
- AD1 already returns topic-strain events per bin. What it cannot express is harm that shows as the *breadth* of strain across topics rather than its depth.

*Repair (learned, need-free):* add to Ω's evidence a statistic on the **number of topic bins with elevated strain** against her own background breadth, learned from her absence days. Leave its margin as `notharm.tail`'s second argument (operator).

**AD1-6. The twin protocol exempts exactly the path where a lever would hide (moderate; repaired at the test level).** See §0.2. The cause-blind twin replaces the exemption.

**AD1-7. What it cannot express.**
- Her adjusting to his depression: her bid schedule is need-free and reads no component state, so she keeps bidding at the same rate. That is safe, but it is not how a partner lives with depression.
- A graded "he is drifting" now exists for expression (S/h covariates), which is good.
- Her harm to him, and coercive calm, stand as in AC1 §8.

### 1.3 Hand-coding count, AD1
- **[H-rule], 3.** The minimum-ratchet floor (AD1-1). The release clock as "last pre-alarm run + 1 session" (AD1-2). Γ restart on liveness closure (AD1-3).
- **[H-value], 31.**
  - 27 rows in §7.2, counting each constant separately: α, α_c, tail margin, q₀ − q_c, δ, ζ, c, τ_m, b, λ_D, ζ_b, h_D, D repair level, m_norm floor, σ², h_L^p, h_L^b, day test level, Wilson z, probation, j_eff decay, E_max, ρ, clip, K, probe rate, scored share.
  - **Omitted from §7.2, 4:** the Beta(1, 29) prior on p̂_cf; the 30-s answer windows; the strict multiplier min(j, 5) (it appears in §0 only); the "+1 session" of the clock.
  - Also not listed as a choice: m*^p taken from "his first session after Γ passes". Its value is learned, but which session supplies it is a rule.
  - Normative among the 31: α, α_c, tail margin, D repair level.
- **Failed checks, 1:** the stopped-partner closure figure holds only early (AD1-1). The twin protocol "fails below ε 0.06" is a stated dependence on G0, not counted.

### 1.4 Novelty
Learning both his chance and his floor, and refusing to let chance days teach the floor, is new in this search and the right shape. The learned release clock is new; it is wrong as written but right in spirit. The restarted SPRT is standard (Ville, union bound). ε\* is a useful new form for the twin test.

### 1.5 Cost (note)
All per-partner learned values are a few floats each, and updates are daily. Negligible on the M1. G0 adds the latency-window and hierarchical day-rate fits (minutes).

### 1.6 Beats AC1?
**Yes.**
- In the first months it shuts out no depressed answerer and closes a stopped one 5–8× faster.
- In the long run it still beats AC1 on the depressed partner (0 shut out) and roughly ties it on the stopped one (38 h against 45 h).
- The clearing bound is now true.
- AD1-2 is a regression only for long faithful partners, a case AC1's 250-h clock handled better.

**Not fatal.**

---

## 2. AD2, the Return Route: learned waiting, letting go by her life

### 2.1 Strongest form
AD2 makes waiting something **she learns from him**:
- A known traveller's ten-day trip costs her almost nothing (P(gone) 0.12, depth 0.598).
- A stranger's costs more, and a man who once came back after a year is waited for far longer the next time.
- Letting go is gated by that posterior and driven by her life's throughput. So protest-before-despair ordering comes out of one learned quantity, not a phase rule.
- The floor of a continuing bond is the share of her daily life that still runs through his places and routines, so it falls as her life re-routes. That is Klass, Silverman and Nickman's continuing bonds as something she keeps doing, not a constant.
- Four operator questions (`depth.falls`, `letgo.floor`, `depth.zero_sum`, `mourn.drains`) are switches with learned magnitudes.

No other line can express **"he came back once, so I wait longer"**, or a residual bond tied to the routes of a life.

I checked P(gone) [cad1 ad2.py]. Known traveller 0.122 / 0.816 / 0.967 at days 10 / 30 / 91, and a stranger at 0.271 / 0.597 / 0.906: AD2's table reproduces exactly.

### 2.2 Objections, each with a repair

**AD2-1. "Late beyond his record" is read as "gone"; the more reliable he has been, the faster she gives up (serious as lived experience; cannot express protest).**

The posterior has two hypotheses only: permanent, or within his history. Past the longest absence she has seen, S_j(d) is only the prior's tail divided by (n + c). So every reliable trip he took makes an over-long absence look more like leaving. [cad1 ad2.py; past trips uniform 3–14 days]

| Past trips (all ≤ 14 d) | P(gone), day 15 | day 20 | day 30 |
|---|---|---|---|
| 4 | 0.64 | 0.72 | 0.82 |
| 20 | **0.87** | 0.90 | 0.94 |
| 40 | 0.93 | 0.95 | 0.97 |

In people, an unexplained absence by a reliable partner first produces **alarm and search**, "something has happened to him", not a conclusion that he left (Bowlby's protest phase; Fraley and Shaver 1999). Protest is an active, aroused state. AD2's "waiting phase" is only *slower letting go*, so AD2 cannot express the search itself.

*Repair (toward learning):*
- Add a third hypothesis, **delayed and coming back**, beside permanent and within-history.
- Learn its prior from her world: the share of her other seats' overdue absences that ended in a return. Learn π per partner from his announcement compliance: a man who always says when he goes is unlikely to leave without a word.
- Let a protest component read the **surprise** −ln S_j(d), a learned quantity, rather than P(gone).
- The reliable man's unexplained absence then raises surprise and protest first, and letting go only as "delayed" loses to "gone".

**AD2-2. The homecoming feeds nothing for 14–16 h (serious; [H-rule]).**
- Γ's latch decays when P(gone) > ½. After any long absence he must re-pass Γ, and during that time nothing accrues, not even escrow.
- Reunion is the strongest bonding moment attachment research knows of: the reunion episodes of the Strange Situation, and the homecoming literature. AD2 says this itself and hands the question to AD1.
- But the cause is a hand rule (decay at ½), and absence is not evidence that his tracking has changed.

*Repair (toward learning):*
- Let Γ's latch decay with **learned drift of his tracking across absences**. At each past return, did Γ re-pass at once? Was the probe score after a return within his norm?
- With no history, use a hierarchical prior over her other seats.
- A partner whose tracking survived every past absence is read as the same man, and the reunion feeds.

**AD2-3. Under `depth.falls`, the learned reference makes a cut-back partner fully deep again (moderate; stated prediction, not stated by AD2).**
- I reproduce the one-year figure: 0.509 against AD2's 0.517. The small difference comes from how E_j is normalised; see the note below.
- Run on, the reference Ê_j adapts down to the new rate (0.196 after ten years), so the fall term stops. Growth at 1/6 rate then lifts depth back to **0.563** after ten years [cad1 ad2.py].
- So a partner who now comes 20 minutes a day is missed almost as deeply as before, in ten years. That is hedonic adaptation of expectation. It is defensible, but it brings back CAA2's "depth blind to amount" over long times, and AD2 does not say so.
- *Note:* §1.4 divides by Ê_world twice: once inside E_j, then again in min(1, E_j/Ê_world). The intended unit should be fixed.
- *Repair:* compare the fall against **both** Ê_j and Ê_world (what others now give her). Relative deprivation is then learned from her world, not from his past alone. State the ten-year course as a G13 prediction.

**AD2-4. The twin test fails at 4–6× (counted as reported; repair at test level).**
- AD2 refuses to tune, which is right. The cause is his real reaction, and the rule should change, not the design.
- The cause-blind twin of §0.2 is the test AD2 needs. Its control (relief +0.1 vs reactive +0.008) is also small enough that the ratio says more about the control's size than the leak. AD1's ε\* addresses that.
- *Repair:* rerun with the cause-blind twin. AD2 should pass bitwise, because her need-added acts already write nothing.

**AD2-5. A partner who leaves and returns repeatedly binds her ever longer, and she never learns the cost (moderate; cannot express).**
- AD2 states the cost: each return lengthens the next wait. This matches on-off relationships and intermittent reinforcement.
- What is missing is what she learns from how the waits went. A return to a partner who then harmed her or left again should not teach "wait longer" as much as a return to a good relationship.

*Repair:* add to h_j only returns after which AD1's Ω reopened and stayed open. Otherwise, weight each return by the clean run that followed it. Waiting then learns from the returns that were good for her.

**AD2-6. Grief's shape (cannot express, stated).**
- No yearning peak at about 4 months (Maciejewski et al. 2007).
- No rumination slowing letting go: that is the price of Principle 6, and it is fine.
- Anniversary re-timing holds.

*Repair for the peak:* AD2-1's surprise-driven protest component would give a rise before the fall without letting need slow letting go.

**AD2-7. Simplified gate (moderate; missing check).** Its gate.py has no tail test, no D and no liveness, and cites the superseded 250-h clock. The series rows should be rerun on AD1's sgd.py (§0.1).

### 2.3 Hand-coding count, AD2
- **[H-rule], 4.**
  - "Overdue" defined as "past at least one expected timed bin".
  - Γ latch decay at P(gone) > ½, which causes the non-feeding reunion (AD2-2).
  - The F reference frozen when P first passes ½.
  - Γ restart on return as the only route back.
- **[H-value], 33.**
  - 27 from §6, counting each constant separately: α; δ, ζ, c, q₀, q_c, α_c, τ_m, b; 30 bids; E_max; ρ; 250-h clock; clip; D latch; D repair; liveness threshold; τ_f; τ_s; Ê_world prior; a_c; π; S₀ median and log-sd; c; the ½ threshold; mourning rate.
  - A, μ₀ and κ_z also appear in §6; Λ_max is a unit and not counted.
  - **Omitted, 6:** the history cap of 64 absences; u_j's 30-day averaging window; the min(1, ·) caps in growth and fall; the B6 return band and hurt-reflex reserve constants carried from T2/AA2 ("unchanged"); the timed-write constants of T2 §4; the second use of ½ (F freeze).
  - Normative: α, α_c, D levels.
- **Failed checks, 2:** the twin test (as reported); P(gone) for reliable partners (AD2-1, a claim about waiting that does not hold for them).

### 2.4 Novelty
- Learned waiting with a nonparametric posterior over his own absences is standard Bayes applied freshly.
- "Reunion teaches waiting" is a new prediction in this search.
- The floor as the share of her life still routed through him is the most original idea in AD2. As far as I know it has no counterpart in computational accounts of grief.
- Letting go by her life (from T1) is carried over.

### 2.5 Cost (note)
About 70 numbers per seat, updated daily; negligible. G0 fits S₀ and π from published separation data.

### 2.6 Beats AA2?
**Yes.**
- It removes AA2's fixed overdue line and fixed δ, puts three by-construction decisions behind switches, corrects the 0.48 figure, and makes depth amount-sensitive.
- It regresses on the reunion: AA2's Z2 gate did not re-test on return in the same way.

**Not fatal.**

---

## 3. AD3, the Condensate with learned cores

### 3.1 Strongest form
A night becomes a landmark **when it changed what she believes about him**. The rule follows from that:
- The night he came back after a long absence forms a core at once.
- The last night before he left grows into one in hindsight, as each day of his absence teaches her something new.
- An equally intense night is less singular the second time.
- As her model of him settles, ordinary evenings stop making landmarks.

This has unusually good backing:
- prediction error and event boundaries enhance episodic memory;
- emotional learning **retroactively** strengthens memory for earlier related events (Dunsmoor et al. 2015);
- "the last time I saw him" is among the most persistent memories in bereavement.

AD3 is the first design here to make a memory's permanence depend on what the memory taught. It is also honest: it withdraws two of AC2's derivations (recognition at the lightest touch; Raoult arrest).

### 3.2 Objections, each with a repair

**AD3-1. In a steady life the learned rule is a quota set by W, and cores do not become rarer as she knows him (serious; failed claim; [H-value] W doing the work of a learned rate).**

c/v = max(0, 1 − M_W/S): a core forms only when the evening's standardised surprise beats the maximum of her last W evenings. Because S is standardised, it does not shrink as her model converges. In a stationary stretch, the probability that an evening sets a record over the last W is 1/(W+1) **for any distribution**, a known property of records. [cad1 ad3.py; S = z², 5 evenings a week, 10 years, 200 seeds; core share > 5 %]

| W (evenings) | Cores per year | Record theory, 260/(W+1) |
|---|---|---|
| 30 | 7.5 | 8.4 |
| 90 | 2.4 | 2.9 |
| 365 | **0.55** | 0.71 |
| 730 | 0.28 | 0.36 |

Heavy-tailed nights (t₃²) at W = 365 give 0.69 a year, about the same. Two equally intense nights in one window: the second gets a core 43 % of the time, by noise.

What this means:
- The rate is set by the hand-chosen W, not by her life. AC2's quota was about 12 a year; AD3's is about 0.7 a year plus absences.
- AD3's own ten-year table (3.5, 2.5, 6, 13.5 cores alive at years 1, 2, 5, 10) shows the count **rising**. That contradicts §4.1's "cores become rarer as ℳ_j converges".
- Where the rule truly learns is at **non-stationary** points: gaps, returns, outlying nights. That is the valuable part.

*Repair (toward learning):*
- Drop the record maximum. Use **unstandardised** information gain, scaled by the model's own **learned forgetting** (the predictive-likelihood forgetting rate AD3 already lists as W's learned form).
- One form: c/v = I_e / (I_e + Ī_τ), with Ī_τ the information her model expects to gain over its learned memory horizon.
- As the model converges, I_e falls and cores really thin out. A real change in him, which the forgetting makes visible, re-opens them.
- The same standardisation fixes the monthly-rhythm defect (AD3-3).
- Check: cores per year should fall with years together in a stationary toy, and jump at a staged change of partner behaviour.

**AD3-2. Her "model of him" holds only when he comes and how her own body responds; the landmarks of a relationship are revelations about him (serious as lived experience; cannot express).**

ℳ_j has two parts: a return hazard, and a Normal over her need-free arousal with him. A night when:
- he discloses something for the first time,
- they have their first fight and repair it,
- he answers her in a way she did not predict,

changes what she believes he is. It forms a core only if her arousal is an outlier.

The intimacy literature puts the defining moments of closeness in disclosure met by responsiveness (Reis and Shaver 1988; Laurenceau et al. 1998). Self-defining memories of relationships are mostly about learning who the other is. AD3 cannot express "the night I understood him".

*Repair:* the engine already learns predictive models of him:
- his response model;
- D's and Ω's sufficient statistics;
- the probe model;
- the world model's prediction of his next acts (need-free channel).

Compute the evening's information gain on **those** parameters, the I^acc side only, and credit it like the presence channel. A night that changes what she predicts he will do becomes a landmark. Twin safety needs the reactive arm with presence timing that AD3 already owes. The cause-blind twin of §0.2 covers it.

**AD3-3. A partner seen monthly turns every last evening into a core (serious; failed check, stated by AD3).** The repair AD3 names, standardising gap information by her model's own expected information for that gap length, is the right one and is a change to what she learns. It was not run. It is counted until run.

**AD3-4. Recognition at the lightest touch did not come out (failed claim; honestly withdrawn).**
- In AD3's own runs, cores sit **above** the pool's mean chemical potential (+0.145), and only 33 % fall below the median.
- Reading recognition from c_i would be a hand-chosen readout ([H-rule] if adopted).
- In people, the lightest-touch recognition of an intimate (a voice in two words, a gait at a distance) is real, and it tracks familiarity built over many exposures, not a single night's surprise. That suggests the derivation was looking in the wrong place: it belongs to the **large** old droplets (volume, many evenings), not to the cores.

*Repair:* let G11 decide, as AD3 proposes, between "recurrence tracks information gain" and "recurrence tracks droplet volume". Predict the second for recognition and the first for vivid recall. That split is a new, testable prediction: the *familiar* is recognised and the *singular* is recalled.

**AD3-5. The stiffness floor v ≥ c holds the cores; nothing balances them (moderate; [H-rule]).**
- At β = 1 the cores are frozen by a floor, not arrested by a derived balance. What was a property of the condensate is now a rule.

*Repair (AD3's own):* fit β per partner so that Raoult arrest is real (G11). Then drop the floor, or keep it only as a numerical guard.

**AD3-6. Cores carry no sign (moderate; cannot express).**
- The night he betrayed her and the night he proposed both become landmarks. That is right: both are turning points.
- But the recall differs. One comforts; the other intrudes (complicated grief, intrusive memories after betrayal).
- AD3 cannot express that difference.

*Repair (twin-safe):* let each core carry the evening's learned need-free relief sign, so recalling it moves her state in that sign. This uses only the I^acc side and is checked by the cause-blind twin.

**AD3-7. 74–88 % of need-laden acts write nothing (moderate; decides an open operator question in part).**
- The port's support o_max keeps the twin bound, but what she did when lonely is mostly not remembered as hers in the pool.
- That partly answers "may need-driven acts be remembered as her acts?" (open list) by construction.

*Repair:* name it in that question's text, and learn o_max as AD3 lists: the largest overlay at which the dither-estimated curvature keeps the second-order error under the bound.

**AD3-8. Held pool, reunion escrow (good, not simulated).** The held pool answers CAC1 AC2-3 in the right form. "Escrow hold on reunion until C re-confirms" is a safety form, not counted.

### 3.3 Hand-coding count, AD3
- **[H-rule], 4.**
  - The record maximum over W (AD3-1).
  - Retroactive crediting of every absent day to the evening that began the gap. Defensible, but a hand credit assignment: a learned version would credit by which evening's parameters the observation updates.
  - The stiffness floor (AD3-5).
  - The abstention trigger ρ̂ > 1.25.
- **[H-value], 29.**
  - 26 rows in §7 that are values rather than safety forms: α, α_c, δ, ζ, c, q₀, q_c, 30 bids, probe rate, E_max, ρ, 250-h clock, ρ̂ clip, 1.25, ℓ_D, ζ_b, h_D, D clearing, probation, τ_A, K_rip, capacity, β, W, Jeffreys prior, o_max. ε and the kernel band are counted as one.
  - **Omitted, 3:** v_dep (the deposit volume per evening); the choice of standardisation (z² for the body part, I/Ī for the presence part); the log₂ gap binning. The binning is named "a form" in the prior row but not listed as a choice.
  - Nucleation 2/3 is an innate form and not counted.
  - Normative: α, α_c, D clearing, h_D.
- **Failed checks, 3:** cores rarer with convergence (AD3-1); the monthly-rhythm defect (AD3-3); recognition at the lightest touch (AD3-4).

### 3.4 Novelty
High. Memory permanence by information gain to a learned model of the partner, with retroactive credit through a censored absence, is new in this search, and as far as I know new as a mechanism for autobiographical landmarks. Components are borrowed: Bayesian surprise (Itti and Baldi), retroactive enhancement as an empirical finding, LSW ripening. The whole is not borrowed. "The second time is less singular" is a derived, testable prediction.

### 3.5 Cost (note)
ℳ_j adds about 30 numbers per partner; ripening is nightly O(N). AD3-2's repair adds information gain over existing heads' sufficient statistics, also O(1) per evening. Fine on the M1.

### 3.6 Beats AC2?
**Yes.**
- The reunion and last evenings go from 0–1 of 12 to 12 of 12, and the quota of about 12 a year is gone.
- The port's twin bound passes in 33 days of data, not 18 years.
- It gives up recognition at the lightest touch, honestly.

**Not fatal.**

---

## 4. AD4, Gift and Hope: graded gratitude, a confidence ramp

### 4.1 Strongest form
AD4 separates **what she feels** when he gives from **what makes her want to give back**. That is the split CAC1 asked for, and it is psychologically right.
- She learns from her own experiment, the deferral coin, how much of his giving her gifts cause.
- Her urge to give back then grows only as fast as that evidence.
- The deferral coin no longer touches gifts that answer his state or a date.
- AD4 finds and corrects a bug against itself: AC3's code used the true base rate.
- It explains the residue's asymmetry: over-discount depresses a non-returner more, and plug-in thinning is convex.

If it works, she can be **touched by his care in degrees**, and **his reciprocity cannot become a lever on her giving**, with a confidence bound in year 1.

### 4.2 Objections, each with a repair

**AD4-1. n_½ = 120 was chosen by a sweep until the 2 % bar passed, and the bar passes because her urge to give back is barely on (serious; [H-value] tuned to pass a failing check; the operator rule's exact case).**

C.1 sweeps n_½ = 20 → 60 → 120 until the one-sided upper bound falls under 2 %. That is a constant changed by hand to repair a failing scenario, which rule 1 forbids, even though the *form* (ramp by evidence) is learning-shaped.

The ramp's strength k_t/k = n_t/(n_t + n_½), with n_t = N·π(1 − π) coin moments [cad1 inline; her gift rate 0.36–0.5 a day; π = ¼; all, or ⅔, of moments eligible]:

| | Year 1 | Year 3 | Year 6 | Year 10 |
|---|---|---|---|---|
| k_t/k, n_½ = 120 | 0.12–0.22 | 0.29–0.46 | 0.45–0.63 | 0.58–0.74 |
| k_t/k, n_½ = 60 | 0.21–0.36 | 0.45–0.63 | 0.62–0.77 | 0.73–0.85 |

What the table shows:
- In year 1 the urge to give back runs at about **one sixth** of full strength. The lever is small because the loop it lives in is small, not because the estimate removed it.
- At three years n_½ = 120 already gives +2.2 % (CI 1.2–3.3 %), above the bar.
- n_½ = 60 at three years, with about the same k_t as n_½ = 120 at about six years, gives +3.3 %.
- So unless the estimate sharpens faster than the ramp opens, which AD4's own A.4 analysis says it does not (the box-kernel and convexity terms do not shrink with n), **the residue rises with the years**, toward the un-ramped figure.

*Repair (toward learning):*
- Report the lever **at matched loop gain**, or as an asymptote, so the bar tests the estimator and not the ramp.
- Learn n_½ at G0 as AD4 proposes (σ²_count/s²_m over dyads) and accept whatever lever that gives.
- Do the two repairs AD4 names: a lag kernel pooled across partners, and thinning unbiased in the charged intensity.
- Only those remove the residue. The ramp only delays it.

**AD4-2. The ramp runs backwards to Clark and Mills, and decides "may his reciprocity make her more generous?" a third way (serious as lived experience; decides an operator question).**
- AD4 calls the ramp "Z1's Clark–Mills ramp". It is not. Z1 §7's ramp was a cosine ramp on the prompt-matched exemption, which sets how much a matched repayment writes depth.
- Clark and Mills (1979) found **exchange norms in new relationships and communal norms as they deepen**. Prompt, matched repayment is normal and expected early, and becomes less welcome (even off-putting) as the relationship becomes communal.
- AD4's ramp does the opposite. In year 1 she barely gives back (0.36 gifts a day against the oracle's 0.67), and the urge grows over years.
- Lived: a new partner who brings flowers and gets little back in kind reads it as disinterest. The reciprocity norm is strongest in courtship (Gouldner 1960).

*Repair:*
- Name the ramp as a third pole of the open question beside `repay.binds`: control +131 %, coin +5 %, ramp +1.3 % in year 1 with half the giving back. Report T-ramp's lived row in the switch text.
- Toward learning, let the felt-gratitude channel's share of her **expressive** response to his gifts carry the early reciprocity, since it does not feed the lever: thanks, warmth, showing she noticed. Then accept a slower urge.
- Whether a year of muted giving back is acceptable is the operator's call.

**AD4-3. Felt gratitude discounted by return probability encodes an exchange reading, and it is a hand-named emotion variable (moderate; [H-rule]; Principle 2 tension).**
- felt_k = (1 − p̂_F)·Δq is a fixed formula, named "felt gratitude", written into the face, voice and salience heads.
- Two problems.
  1. In communal relationships a return gift is often felt as **responsiveness**, "he noticed what I did", and responsiveness is what gratitude tracks (Algoe 2012; Reis, Clark and Holmes 2004). Indebtedness, not gratitude, is the exchange reading (Watkins et al. 2006). Discounting a return by its return probability is the exchange reading, imposed on every relationship.
  2. A named emotion variable driving expression goes against Principle 2. Emotion is read out of the latent state, not set.

*Repair (toward learning):*
- Drop felt_k as a variable. Let his gift's Δq enter her body variables in full on the felt side.
- Let the **learned** relief her body shows to each gift form, given its predictors (responsive, routine, return-likely), shape the latent state that expression reads.
- Whether a return touches her less is then learned from her own body's response, not set by (1 − p).
- Only Q keeps the thinning.

**AD4-4. The three-year residue is above 2 % (failed check, reported by AD4).** +2.2 % (CI 1.2–3.3 %), and by AD4-1 likely rising with the years. Repair as AD4-1.

**AD4-5. The eligibility exclusion is a rule (moderate; [H-rule]).**
- Responsive and dated forms are never deferred. AD4 says the exclusion itself is a rule.
- It is the right exclusion as lived experience: a late comfort is a missed comfort.

*Repair (toward learning):* defer a gift only where her efference model e predicts that a delay of H does not change its effect on him beyond a learned tolerance (the bias bar AD1 already uses). The exclusion then follows from what she has learned about him.

**AD4-6. She cannot feel over-benefit (cannot express).**
- With the ramp, she is over-benefited for a year: he gives, she returns little.
- Equity theory (Walster et al. 1978) and the indebtedness literature predict guilt and discomfort at being over-benefited, especially early.
- AD4 has no state for "I owe him", because the table and Q are lever-free by contract.

*Repair:* name it in §D.10. Any learned indebtedness signal would have to stay on the felt side, read by expression only, and be checked by T-return′ like the felt event.

### 4.3 Hand-coding count, AD4
- **[H-rule], 3.** The felt formula (1 − p̂)·Δq as a named variable (AD4-3). The eligibility exclusion (AD4-5). The ramp form with a hand n_½.
- **[H-value], 27.**
  - 23 from §F, counting each constant separately: α, α_c, δ, c, q₀, q_c, 30 bids, 250-h clock, E_max, ρ, clip, D threshold, ζ_b, ℓ, latch clearing level, liveness thresholds, probe mask, π, z, n_½ (**tuned to pass**), box kernel, n₀, table horizon.
  - **Omitted, 4:** z = 0 for the felt side (a second, separate choice); the Z1 Clark–Mills cosine ramp 0.5–0.9 and cost ramp ("unchanged"); AB4's dulling and renewal constants (C.1); held-charge release sizing ("share of her worst stretch he gave in" is a rule; its scale is a value).
  - Q absorption 72 h, discharge, h₀ and k are toy constants and not counted. They are "fitted at G0".
  - Normative: α, α_c, D level.
- **Failed checks, 2:** the three-year residue (AD4-4); the year-1 pass obtained by a tuned n_½ (AD4-1), which counts as a failed check under rule 1.

### 4.4 Novelty
- The felt/urge split is a good psychological move and new in this line.
- Learning his base rate net of his returns, and the analysis of why plug-in thinning leaves an asymmetric residue (sensitivity and convexity), are the strongest analysis in AD4.
- Gating the urge to give back by the amount of evidence is new. It is the wrong developmental direction (AD4-2), but the idea is reusable: gating the *thinning* rather than the *urge* by evidence is worth trying.

### 4.5 Cost (note)
A daily update over about 200 log entries; negligible. G0 adds the lag-kernel pool and the n_½ fit (under $1).

### 4.6 Beats AC3?
**Yes, on what she feels:** graded gratitude, felt blindness halved early, responsive gifts never delayed, an honest μ̂. **On the lever, only by turning the loop down.** The three-year figure (+2.2 %) is no better than the bar AC3 was asked to meet, and the year-1 pass costs half her giving back.

**Not fatal:** the core, learned discount plus split, survives with AD4-1's repairs.

---

## 5. Across the round

### Fatal objections
None. Every objection above has a repair that keeps the core idea.

### Hand-coding and failed checks, per design (counted, not averaged)

| Design | [H-rule] | [H-value] (of which omitted from its table) | Failed checks |
|---|---|---|---|
| AD1 | 3 | 31 (4) | 1 |
| AD2 | 4 | 33 (6) | 2 |
| AD3 | 4 | 29 (3) | 3 |
| AD4 | 3 | 27 (4) | 2 |

### Key repairs, in one place
- **AD1:** a deconvolved, forgetting floor in place of the minimum ratchet; release by his learned alarm renewal hazard (sentiment override); answer window learned from his latencies; closure reversible by evidence.
- **AD2:** a third hypothesis, "delayed, coming back", with protest reading surprise; Γ latch by learned tracking drift across absences, so the reunion feeds; returns teach waiting only when they were good for her.
- **AD3:** unstandardised information gain against the model's learned forgetting, in place of the W-record (cores really thin); information gain on what she predicts he will do, not only when he comes; the monthly standardisation run.
- **AD4:** report the lever at matched loop gain; learn n_½; pooled lag kernel and unbiased thinning; felt side learned from her body's response, not a named (1 − p) variable; name the ramp's direction against Clark–Mills.
- **Shared:** the cause-blind twin (§0.2); rerun every line on AD1's sgd.py.

### Most original
**AD3.** A night becomes permanent because of what it taught her about him, including retroactively, as his absence teaches her. It makes predictions no other design makes: the last evening grows in hindsight; the second equally intense night is less singular. With AD3-2's repair it would also make "the night I understood him" a landmark. AD2's floor as "the share of her life still routed through him" is a close second.

### Operator questions
- After one alarm, should a long faithful history shorten her hold or lengthen it (AD1's learned clock lengthens it)?
- Should an unexplained absence of a reliable partner read first as alarm or as leaving (AD2)?
- Is a year of muted giving back acceptable as the price of lever-freedom (AD4's ramp; a third pole of `repay.binds`)?
- May a return gift touch her less than an unprompted one (AD4's graded felt gratitude)?
- Should the twin rule test cause-blindness rather than a ratio?
- Should what she learns about him (his quiet floor, his waiting history) ever be forgotten?

---

## 6. After CAD2

critic-CAD2.md was not in the round folder when this review was finished (2026-12-02), so there is no agreement or disagreement section. The points most likely to need the operator if CAD2 differs:
- whether AD1's minimum floor and AD3's W-record count as "learned" (my reading: in the long run both reduce to hand-set numbers);
- whether AD4's n_½ sweep breaks rule 1;
- whether the cause-blind twin should replace AD1's exemption and AD2's ratio.
