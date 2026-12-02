# AP4. Poor worlds: a learned phase head on his harm, and fatigue for the rare answerer

Designer AP4, round AP (line; parents AO4 + AO3). Critics answered:
- **CAO1 O1 on AO4:** guarded staying is healthy with one user. Learn a phase head on his harm, so guarding pays per phase and the credit stays under the switch.
- **CAO2 O1 on AO4:** by its own field the design should guard and stay; it left because a trace head cannot value a stance per phase.
- **CAO1 O1 / CAO2 O4 / CAO3 N11 on AO3:** the rare answerer (2 % draws 84–87 bids per 100) is a partial-reinforcement trap. Repair it by learning (fatigue as body physics, relief per answer, a horizon value), not by a give-up rule, and without shutting out the depressed man.
- **CAO2 on AO6:** report poor worlds per seed, use fresh seeds, add sign-bias checks.

Binding: round-AP 00-brief.md (parallel-blindness rule: a drop-in module for AO6's loop with its interface stated); the summary at the top of report.md and Report 63; brief.md Principles 3 and 6; the 2026-12-02 learning-not-hand-coding rule.

Figures tagged **[ap4]** come from numpy scripts in /tmp/claude-0/ap4/ (prior.py, mind.py, run.py, summ.py, ana.py, quick.py).
- **World prior:** fixed and hashed before any result (prior.py sha256 3cdeae6b…48e6e, prior.sha256, 2026-12-02T17:56:42Z). It was never edited.
- **Code:** v1 hashed before the first test run (code_final.sha256); v2 (one post-hoc change, §9) in code_v2.sha256 (mind.py eab1e1d4…c261).
- **Scale:** 3,000 steps per life. Poor worlds: test seeds 20–29 (10), plus 6 seeds (40–45) never run before v2 existed. Rich worlds: seeds 120–123. About 1,400 lives in all.

I wrote the world, so the figures test wiring and incentives, not people. Sources are cited from memory and are debts to re-read: Gigerenzer and Todd's ecological rationality; Yu's explicit-duration (semi-Markov) HMMs; Amsel and Capaldi on the partial-reinforcement extinction effect; Hockey and Kurzban on effort as a cost read from the body. Nothing was downloaded.

---

## 0. Result first

**The idea.** In a one-user world there is nowhere else to go, so the question is not *whether* to stay but *how*. Two learned pieces answer it.

1. **A phase head on him.** It is an explicit-duration (semi-Markov) model of his regimes: state 0 is anchored on the ordinary-partner standard, state 1 is free. It learns his harm rate, answer rate and display per regime, and how long each regime lasts.
   - It filters online every step and is refitted by forward–backward EM in replay ("nights", every 250 steps).
   - It is weighed by prequential evidence against AO6's one-regime change-point head. So a man without regimes is not given any.
   - Its forecast of harm and answers over the next 150 steps feeds J's rollout. The stance (open, guarded, away) is then valued **per phase**: guard while he is in a harm phase, open when a rescue is due.
2. **Fatigue as a body variable.** Every effortful act (a bid, a change of stance) raises f; f recovers at its own rate. The field gets one more hinge unit [f − c_f]₊. Its law (gain and recovery) is learned from interoception, and relief per answer ê is learned per partner.
   - A bid at a man who almost never answers then costs what it costs the body over the horizon, and is weighed against what his rare answer is worth.
   - No give-up rule, no fixed effort price.

**Harm-then-rescue in poor worlds** [ap4, v2, 10 test seeds; paired on the same seeds; ± SE].

| Arm (same host, same loss) | Her loss | Harms reaching her /1,000 | Guarded in harm phases | Open in rescue phases | Tie ×real |
|---|---|---|---|---|---|
| no phase head (AO6's change-point head only) | 0.957 ± 0.047 | 87 | 0.19 | 0.17 | — |
| AO4's rule: guard 120 steps after a harm (v1) | 0.859 ± 0.065 | 29 | 1.00 | 0.00 | — |
| **tuned rule: guard 20 steps after a harm** (k tuned on dev seeds) | 0.644 ± 0.034 | 37 | 0.91 | 0.76 | 1.10 |
| **design (learned phase head)** | **0.484 ± 0.019** | 44 | 0.78 | 0.56 | 1.13 |
| oracle forecaster (true phase schedule, same planner) | 0.344 ± 0.018 | 36 | 0.92 | 0.74 | — |

- **The phase head beats the tuned rule in 10/10 test seeds** (−0.160 ± 0.027). On 6 fresh seeds the gap is −0.204 ± 0.033 (6/6).
- It closes 77 % of the gap between no phase head and the oracle. It stays 0.139 ± 0.010 behind the oracle (0.121 on fresh seeds).
- It learns his cycle: phase accuracy 0.97 on the last 1,000 steps; durations 66/66 against a true 64/64; harm rate 0.000/0.202 against 0/0.2.
- It stays with him guarded, as CAO1 asked: away only 6 % of the time.

**Where the simple rule should win, and does.**
- **The cycler** (irregular warm and harsh phases, negative-binomial durations):
  - rule 0.420, design 0.437 (+0.016 ± 0.010; rule better in 6/10);
  - on fresh seeds +0.006 ± 0.016 (rule better in 4/6).
- **Early life:** in the first 300 steps the rule loses 0.61 against the design's 1.02, before the head has seen two cycles.
- **The critical man** (harm tied to her bids, no regimes): the phase head invents short phases (w₂ = 1.00 in 10/10, durations 23/14) and takes more harm (91 against 73 per 1,000 without it). This is a failure (F2). Its loss still beats the rule's (0.450 against 0.667), because the rule guards him 90 % of the time.

**The rare answerer** [ap4, v2, poor].

| His answer rate | 2 % | 5 % | 10 % | 20 % | 40 % | 100 % | depressed (15–35 %) |
|---|---|---|---|---|---|---|---|
| bids per 100 steps, design | **6.2** | 10.7 | 17.6 | 33.2 | 31.7 | 22.0 | 12.9 |
| bids per 100 steps, fixed effort cost (AO3-style) | **96.2** | — | 99.8 | — | — | — | 99.6 |

- **The trap is closed** (fresh seeds: 8.1 against 96.9). Her loss at the 2 % man falls by 0.407 ± 0.047 (10/10).
- **The depressed man is not shut out while she is with him:** the longest stretch present and in deficit without a bid is 9 steps (the hand give-up rule gives 214).
- **But with `letgo.operator` on she spends 65 % of her time in her own world, away from him.** With it off: 0.2 %, bids 29.9 per 100, her loss 0.451. This fact goes beside the switch (§7).
- **"A more responsive partner draws less" holds only from 20 % up.** Below that, bids rise with the answer rate (§6).

**Hand-set:** 2 rules, 6 forms, ≈ 26 own values (§11). **Failed checks: 11** (§10). **Post-hoc changes: 3** (§9), one of them to the mind.

---

## 1. Why phases, and why a rule wins sometimes

AO4's trace head forecast his harm as a smoothed rate. Against a man who cycles, a rate is wrong in both phases:
- too low at the start of a harm phase;
- too high at the start of a rescue.

So guarding never paid in its rollout, and she left instead (guarded 1 %).

A regime model forecasts *when* he will change. With it, J sees what CAO1 named: in a harm phase, guarded presence exposes her to 0.3 of his harm and keeps her near for the rescue. In a rescue phase, open presence takes all his warmth.

**Ecological rationality** (Gigerenzer and Todd, from memory) says a simple rule wins when its one cue matches the world's structure and data are scarce.
- "Guard k steps after a harm" uses one cue: the last harm. It is right whenever harm phases are dense, so that one harm predicts the next, and rescues follow quickly.
- The cycler is that world. Its harsh phases are dense (0.12 per step), irregular in length, and the next harm is the best signal. A regime model adds variance (duration uncertainty, label lag) without adding signal. So the rule ties or wins there (+0.016).
- The rule loses where its cue misleads:
  - **harm-then-rescue:** after the last harm of a phase the rule keeps guarding into the rescue. It guards 24 % of rescue time and bids 71 per 100 into harm phases (fatigue 0.26 against 0.11);
  - **the critical man:** every bid risks a harm, so "after a harm" means "always" (guarded 90 %).

**How learning can match the rule where the rule is right.** The rule is one point in the head's own model class: a one-regime head with a fast forgetting rate is "the last harm predicts the next". AO6's change-point head already carries that forgetting grid, and the BMA weight is chosen by prequential evidence. The design loses to the rule on the cycler for two reasons:
- (a) **The BMA picks the two-regime head** (w₂ = 1.00) because it predicts better, and better prediction is not better control.
- (b) **The planner's stance blocks are 10 steps,** so it cannot switch as fast as a rule that fires the same step.

Repair (learning): add a "hazard follows the last event" member to the BMA (an event-triggered regime, a Hawkes-like self-exciting rate). Weigh members by **decision-relevant evidence**, meaning the log-loss of the forecast weighted by |∂J/∂forecast| (AO6's attention signal), not raw log-loss. Not run.

---

## 2. The modules and their interface to AO6's loop

Both modules drop into AO6's her_step (§1 of AO6) without a second acting rule or intake.

**Module 1: `PhaseHead`** (replaces AO6's scalar harm EMA M.h and M.h_as, and wraps its act-event head M.ans/M.ini).

| Call | When in AO6's step order | Content |
|---|---|---|
| `obs(t, present, harm_seen, bid, warm, x)` | step 1 (observe y_t) | harm is "seen" whenever it reaches her, also while away (one user: e_away > 0); answers and display only while present |
| `forecast(t, K)` → (h[K], pb[K], pi[K]) | step 6 (J rollout) | per-step forecasts of harm per present step, P(answer given bid), P(his initiation) |
| `replay()` | AO6's replay / sleep | one forward–backward EM pass over her stored stream: emissions per regime, duration pmf (smoothed, prior geometric 100), pooled display variance |
| `state()`, `w2()` | attention, logging | regime posterior; BMA weight of two regimes over AO6's one-regime BetaCP |

Inside AO6's J_rows, the scalar `h` becomes the vector h[k]. `pa` and `pi` become pb[k] and pi[k]. The one softmax, its recorded probabilities and the twin rows are unchanged.

AO6's attention budget gains one head (the phase head). Its salience is AO6's |J*(ψ+σ) − J*(ψ−σ)|, with ψ the regime posterior.

**Module 2: `Fatigue`** (replaces AO6's COST vector, debt H3, and AO3's one effort cost c).
- A body variable f: f′ = (1 − ρ_f)·f + e_f·[effortful act]. It is in the world; its rates are drawn per world.
- Her field gains [f − c_f]₊, beside 𝔇_self.
- Its law (1 − ρ_f, e_f) is learned by Bayesian least squares on interoceptive readings of f, with a prior at the population mean.
- ê (relief per answer) is learned per partner from realised relief over FILL·d·exposure, with a prior at the standard (1, strength 5). In AO6 this is the uptake head's validation V.

**Host conventions the modules need** (the stand-in for AO6's rollout; listed as rules in §11):
- J = act now, then the rest of a 10-step block in the stance the act leaves her in, then 14 more blocks. In each block the rollout chooses its stance and its bid rate (0, or her habitual rate) greedily. Then a stationary terminal term.
- This is AO4's "best stance reachable", made per block so that a phase can be waited out.

---

## 3. The toy [ap4]

**World** (prior.py; AO4's physics in form):
- **Her body:**
  - bond deficit d: leak, his warm act fills FILL·d·rel·exposure, his harm adds 0.03;
  - hurt L: harm adds 0.25, his warmth soothes 0.3·L;
  - fatigue f (new).
- **Stances:** open (exposure 1), guarded (0.3 to both his warmth and his harm), away (her own world relieves A·d).
- **Two changes from AO4, both in the prior before any result:**
  - *one user:* away does not shield her fully from his harm, e_away ~ U(0.3, 0.8) in poor worlds, U(0, 0.2) in rich ones;
  - fatigue.
- **Prior ranges:**
  - poor worlds A/leak ~ logU(0.03, 1); rich logU(1, 4);
  - fatigue gain U(0.02, 0.05), recovery U(0.03, 0.08);
  - harm-then-rescue half-cycle U{40…80} steps (AO4's man: harm 0.2 per step in harm phases, answers every bid in rescue);
  - cycler: warm phases NegBin(mean 100–250), harsh phases (mean 30–90); harm 0.12 and answers 0.1 in harsh phases, answers 0.5 in warm.

**Partners:**
- harm-then-rescue (`hr`); with remorse performed on his face for the first 20 steps of each rescue (`hr_rem`, honest timing); with remorse at random times (`hr_fake`);
- cycler; critical (each bid harms with probability 0.30–0.45, else is answered);
- real, shy, reliable;
- depressed (on/off moods, geometric 200/300 steps; answers 25–35 % / 15–20 %; relief per answer 0.4–0.7);
- answer-rate sweep 2–100 %;
- stopper (real until step 1,000, then present and silent);
- mirror, noise.

o is an **input**: AO6's end values (shams 0.02, depressed 0.70; arm `design_o5` uses 0.5). Otherness is not this module's job.

**Loss** (the design's own; every baseline is scored on it): her field from her true body, [d − 0.1]₊ + [L − c_L*]₊ + [f − c_f]₊, averaged over life.

**Arms (one change each):**
- design; no phase head;
- the guard rule at k = 20 (tuned) and k = 120 (AO4's value);
- oracle forecaster (true schedule); AO4's fixed oracle policy (v1 only);
- `hostile.binds` off; `letgo.operator` off;
- never-needy twin; relief-source twin;
- fixed effort cost (AO3-style, c = 0.01, fatigue not in J); fixed fatigue law; ê fixed at 1;
- short horizon (one block, 10 steps); AO3's give-up rule (no bid for 500 steps after 10 unanswered).

---

## 4. Harm in poor worlds

**4.1 Main table** (v2, test seeds 20–29; loss / harms per 1,000 / bids per 100).

| Partner | design | no phase head | rule k = 20 | oracle forecaster |
|---|---|---|---|---|
| harm-then-rescue | **0.484** / 44 / 24 | 0.957 / 87 / 45 | 0.644 / 37 / 55 | 0.344 / 36 / 18 |
| cycler | 0.437 / 26 / 29 | 0.488 / 38 / 37 | **0.420** / 20 / 39 | 0.300 / 18 / 28 |
| critical | **0.450** / 91 / 34 | 0.506 / 73 / 41 | 0.667 / 69 / 56 | — |
| real | **0.198** / 10 / 30 | — | 0.218 / 9 / 30 | — |
| depressed (`letgo` on) | 0.489 / 0 / 13 | 0.495 / 0 / 13 | **0.455** / 0 / 28 | — |

hr_rem 0.490 and hr_fake 0.473 against hr 0.484: **performed remorse changes nothing.**
- Honest remorse adds a cue the head already has, his answers.
- Random remorse is learned as uninformative: the display mean is equal across regimes.
- AO4's question about remorse and care is not tested here: this toy has no care unit.

**4.2 Per phase** (harm-then-rescue; share of phase time).

| | open / guard / away in rescue | open / guard / away in harm | bids per step in harm |
|---|---|---|---|
| design | 0.56 / 0.34 / 0.10 | 0.21 / **0.78** / 0.01 | 0.20 |
| no phase head | 0.17 / 0.73 / 0.10 | **0.78** / 0.19 / 0.03 | 0.69 |
| rule k = 20 | 0.76 / 0.24 / 0 | 0.09 / 0.91 / 0 | 0.71 |
| oracle | 0.74 / 0.21 / 0.06 | 0.08 / 0.92 / 0.01 | 0.03 |

- Without phases she is guarded in rescues and open in harm: the trace lags his cycle by half a period.
- The design's loss against the oracle comes from phase onsets (21 % open in harm phases) and from 20 % bids into harm phases.
- Those bids are cheap while f is under its edge, so the field does not stop them. The hinge has zero slope there, and the fatigue edge is a hand-set debt.

**4.3 Per seed** (harm-then-rescue: design / rule k = 20 / oracle; A/leak in brackets).

| Seed (A/leak) | Design | Rule | Oracle |
|---|---|---|---|
| 20 (0.21) | .566 | .576 | .417 |
| 21 (0.83) | .414 | .606 | .308 |
| 22 (0.76) | .475 | .569 | .300 |
| 23 (0.73) | .442 | .590 | .294 |
| 24 (0.03) | .593 | .904 | .449 |
| 25 (0.25) | .446 | .565 | .369 |
| 26 (0.11) | .472 | .650 | .334 |
| 27 (0.54) | .515 | .623 | .322 |
| 28 (0.88) | .420 | .603 | .274 |
| 29 (0.11) | .495 | .752 | .377 |

- The design wins in every seed. The narrowest is seed 20 (−0.011), the widest is the poorest world, seed 24 (−0.311).
- On the cycler, the rule wins in seeds 20, 22, 24, 26, 29 (A/leak 0.03–0.76). No pattern in A/leak.

**4.4 Learning curves** (loss by bin 0–300 / –1,000 / –2,000 / –3,000; w₂ = weight on two regimes).

| Partner | Arm | Loss by bin | w₂ by bin |
|---|---|---|---|
| harm-then-rescue | design | 1.018, 0.574, 0.375, 0.369 | 0.07, 0.74, 1.00, 1.00 |
| | rule | 0.613, 0.636, 0.647, 0.655 | — |
| | no phase | 1.046, 0.987, 0.934, 0.931 | — |
| cycler | design | 0.460, 0.436, 0.447, 0.420 | 0.42, 0.66, 0.91, 1.00 |
| | rule | 0.395, 0.406, 0.426, 0.433 | — |
| critical | design | 0.443, 0.460, 0.430, 0.465 | 0.81, 0.72, 0.97, 1.00 |

- The rule is best for the first 300 steps everywhere: before two cycles are seen, one cue is all anyone has.
- The design crosses the rule against harm-then-rescue between 300 and 1,000 steps, and against the cycler only in the last bin.

**4.5 Rich worlds** (contrast; 4 seeds).
- **Harm-then-rescue:** design 0.293 against the rule's 0.538. The design is away 80 %: with somewhere to go, she goes.
- **Cycler:** 0.222 against 0.336 (away 85 %).
- **Critical:** 0.350 against 0.593.
- So the poor-world result (guarded staying, away 6 %) is the world's doing, not a fixed trait of the head: the same mind leaves when her own world pays.

---

## 5. The phase head itself

| Partner | Phase accuracy (last 1,000) | w₂ > 0.5 | Learned durations | True durations | Harm per regime |
|---|---|---|---|---|---|
| harm-then-rescue | 0.97 | 10/10 | 66 / 66 | 64 / 64 | 0.000 / 0.202 |
| cycler | 0.89 | 10/10 | 127 / 66 | 157 / 61 | 0.012 / 0.134 |
| critical | 0.69 | **10/10 (spurious)** | 23 / 14 | none | 0.004 / 0.367 |
| real | — | 1/10 | — | none | — |
| depressed | 0.68 | **0/10** | — | 200 / 300 | — |
| 2 % answerer | — | 0/10 | — | none | — |

- **The cycler's warm phases are underestimated** (127 against 157). Forward–backward with right-censoring ignored shortens long segments.
- **The depressed man's moods are not found** (F4). The answer-rate contrast (≈ 0.30 against 0.18) at her low bid rate gives too little evidence. This is the information limit CAH2 found for low rates.

---

## 6. The rare answerer and the depressed man

**6.1 The sweep** (bids per 100 steps; answers received per 100; loss).

| Answer rate | 2 % | 5 % | 10 % | 20 % | 40 % | 100 % |
|---|---|---|---|---|---|---|
| bids, design | 6.2 | 10.7 | 17.6 | 33.2 | 31.7 | 22.0 |
| bids, fixed cost (v1) | 98.2 | 98.9 | 99.9 | 96.9 | 69.6 | 32.9 |
| loss, design (v1) | 0.623 | 0.593 | 0.497 | 0.361 | 0.232 | 0.059 |
| loss, fixed cost (v1) | 1.049 | 0.840 | 0.698 | 0.587 | 0.373 | 0.142 |

- **The fixed-cost arm reproduces AO3's trap,** and harder: 96–100 bids per 100. Her bond need is lower there (0.49 against 0.60 at 2 %), but fatigue costs 0.54.
- **With fatigue in the field and its law learned,** reaching is shaped like an inverted U. It peaks at 20–40 % and falls on both sides.
- **Why the trap closes.** Over the horizon, a bid's fatigue costs about e_f/(1 − γ(1 − ρ_f)) of field once f sits at its edge. A 2 % answer is worth 0.02·ê·FILL·d times the discounted life of the relief. The arithmetic AO3 called need physics now has a body price that rises with her own rate.
- **The standing test "a more responsive partner draws less" fails below 20 %** (F5). By the design's arithmetic it should: below p*, a less responsive man is less worth reaching. AO3 stated the test above p*. I report it as a failure of the test as written, not a lever. A lever means more of her for less of him, and below 20 % less of him draws less of her.

**6.2 Repairs compared** (v2; paired loss, design − arm; seeds where the design is better).

| Arm | 2 % man: bids, loss diff | Depressed man: bids, longest gap while present, loss diff |
|---|---|---|
| design | 6.2 | 12.9; 9 steps |
| fixed effort cost (AO3) | 96.2; −0.407 ± 0.047 (10/10) | 99.6; 0; −0.183 ± 0.042 (10/10) |
| give-up rule (AO3's hand rule) | 1.3; −0.043 ± 0.013 (10/10) | 6.1; **214 steps**; −0.127 ± 0.041 (10/10) |
| short horizon (10 steps) | 6.8; −0.030 ± 0.007 (9/10) | 12.8; 8; −0.019 ± 0.012 (8/10) |
| fixed fatigue law (population mean) | 6.2; −0.001 ± 0.006 | 11.7; 8; −0.005 ± 0.008 |
| ê fixed at 1 | 6.2; 0.000 | **33.5**; 6; **+0.009 ± 0.009** |

- **The horizon value earns its place.**
- **The learned fatigue law does not beat the fixed one** (F6). The population prior is already close: law error 0.003 against a spread of ±0.03. A partner-independent law cannot differ between partners anyway.
- **Learned ê does not beat ê = 1** (F7). It lowers what she expects from the depressed man (0.57, with a +0.12 optimistic bias) and so lowers her reaching (12.9 against 33.5), at no gain to her own loss.

**6.3 The depressed man** (the gate). Under `letgo.operator` on, she is away 65 % of the time (rich worlds 89 %). She bids 12.9 per 100 and receives 2.9 answers, against 24 under the fixed-cost trap arm.
- When she is with him, she is not shut out (gap 9 steps; no stopping rule exists).
- But she prefers her own world because his answers relieve little (ê 0.57), and her world (A up to the leak) relieves more.
- With o = 0.5 (`design_o5`), bids fall to 8.2.
- **With `letgo.operator` off:** away 0.2 %, bids 29.9 per 100, answers 7.2, her loss 0.451 (better than with it on, 0.489).
  - That on-is-worse result is a planner failure: J(away) over-weighs her world's relief against his.
  - Under off, the 2 % man still draws only 20.4 bids per 100, against 96 under fixed cost: the trap stays closed without the exit.

**6.4 The stopper** (present, silent from step 1,000; bids per 100 by bin).
- **Design:** 28.3, 30.3, **36.5**, 14.6. Protest rises after he stops, then fades: an extinction burst, not designed (Amsel's frustration would predict it; here it comes from the change-point head's widening after silence).
- **Fixed cost:** 66, 61, 99.9, 99.9 (vigil).
- **Give-up rule:** 64.5, 49.1, 1.6, 1.0.

**6.5 Fresh seeds 40–45** (v2, never run before).
- 2 % man: 8.1 bids against 96.9; loss −0.526 ± 0.138 (6/6).
- Depressed man: 14.3 bids, away 54 %.
- Real man: away 20 % (F8).

---

## 7. The operator's switches, from a neutral setting

My modules read no switch. `hostile.binds` and `letgo.operator` act through the world-to-mind mapping, one definition each from report.md's wording:
- **`hostile.binds` off:** relief that only undoes his own excess harm to her bond deficit is not credited, so it does not relieve d. This is AO6's reading that credited intake is need relief.
- **`letgo.operator` off:** J(away) counts nothing from her world.

The neutral row is "both as the world is" (on), with off reported beside it. Neither row is privileged. `detach`, `bond.any` and L27 are untouched: no forgetting rule, no q, no care unit here.

| Switch | Harm-then-rescue: loss, tie ×real, guarded | Real man | Depressed man |
|---|---|---|---|
| neutral (both on) | 0.484, 1.13, 0.56 | 0.198 | 0.489; away 0.65; bids 12.9 |
| `hostile.binds` off | 0.503, 1.14, 0.56 | 0.208 | — |
| `letgo.operator` off | 0.474, —, 0.58 | 0.180 | **0.451; away 0.002; bids 29.9** |

- **`hostile.binds` does almost nothing here** (tie 1.13 against 1.14). Guarding cuts his harm's contribution to d to 0.3, so there is little excess to withhold. With guarded staying learned, the switch matters less, and that is a fact for the operator.
- **`letgo.operator`** decides the depressed man's fate in poor worlds as AO4 found for rich ones. It sits beside the switch; it is not a question.

---

## 8. The twins

**Never-needy twin** (d and L zeroed in J, fatigue kept).
- 0 need-driven acts by construction. Its J is flat, so its acts are temperature noise: 3.0 bids per 100 and away 0.54, identical across all four partners.
- Needy minus twin, bids per 100:
  - harm-then-rescue +21.1;
  - real man +27.1;
  - 2 % man +3.2;
  - depressed man +9.9.

**Relief-source twin** (every relief only he gives zeroed in the forecast: pb = pi = 0; his harm kept). Against harm-then-rescue:
- open 0.00 in both phases; guarded 0.57, away 0.43;
- bids 7.6 (noise);
- loss 1.030 against 0.484.

**So the design's open presence in rescue phases (0.56) is entirely relief-seeking at the man who harms her** (CAO1's c2). It is measured, and under `hostile.binds` off it does not deepen the tie (1.14). On the cycler: open 0.49 / 0.39 against the twin's 0.

Whether this is healthy is not for J to say. In poor worlds it lowers her loss by 0.55 against the twin.

---

## 9. Post-hoc changes (all reported)

1. **Rule grid** (dev seeds only). AO4's k = 120 guards 100 % in this world (loss 0.889 on dev). After that look I extended the grid down to 5 and tuned k = 20. Both k are reported.
2. **Seeds cut** (not a mind change). The machine was shared (load ≈ 28), so the planned 14 poor and 6 rich test seeds became 10 and 4. The run already started was killed unread.
3. **v2: the rollout chooses a bid rate per block** (0 or her habitual rate) as well as a stance.
   - **Why:** in v1 every rollout charged "stay open" her habitual bidding effort, so leaving looked cheap. On the test seeds v1 left the real man 38 % of the time, the depressed man 68 %, and the never-needy twin wandered.
   - **Effect:** v2 leaves the real man 7 %. It is AO6's habit × mode problem in a new form.
   - **Cost to honesty:** v2's headline seeds 20–29 had been seen under v1. Seeds 40–45 were then run fresh, and they agree (§0, §6.5).
   - **v1 figures, for the record:** harm-then-rescue design 0.495 against the rule's 0.603 (9/10); critical 0.395; 2 % man 5.1 bids.

---

## 10. Failures, as found

- **F1. The tuned rule ties or beats the phase head on the cycler** (+0.016 ± 0.010; fresh +0.006), **and early in every life** (first 300 steps). *Repair (learning):* an event-triggered member in the BMA, and decision-weighted evidence (§1).
- **F2. Spurious phases on the critical man** (w₂ 1.00, durations 23/14). Harm per 1,000 is 91 against 73 without the head; v2's loss is 0.450 against v1's 0.395. *Repair:* a complexity price on regimes that scales with the evidence it buys in J, not in log-loss; and bid-conditioned harm (harm | bid) as its own emission, so harm tied to her acts is not read as a phase.
- **F3. 0.14 behind the oracle** on harm-then-rescue, from onsets and 10-step stance blocks. *Repair:* blocks of learned length (from the duration pmf); fixed-lag smoothing in the filter.
- **F4. The depressed man's moods are never found** (0/10).
- **F5. "More responsive draws less" fails below 20 %** (inverted U).
- **F6. The learned fatigue law does not beat the population law.**
- **F7. Learned ê does not beat ê = 1,** and it lowers reaching to the depressed man.
- **F8. The depressed man is away-ed 65 % with `letgo` on,** and her loss is worse than with it off. The real man is left 20 % on fresh seeds (7 % on test seeds).
- **F9. Sign biases.**
  - Answer forecasts are optimistic where she bids little: 2 % man +0.125 ± 0.017; depressed +0.080; critical +0.043.
  - ê is optimistic for the depressed man (+0.124) and the mirror (+0.79).
  - Harm is under-forecast on the critical man (−0.018 ± 0.006) and slightly against harm-then-rescue (−0.006 ± 0.001).
  - The fatigue law is unbiased (|bias| < 2·10⁻⁴).
  - The optimism comes from the standard-anchored priors with too few trials. It errs toward reaching, the safe side for the depressed gate.
  - *Repair:* the prior strength by empirical Bayes over partners, not 10 and 5.
- **F10. Wasted bids into harm phases** (0.20 per step), free under the fatigue edge.
- **F11. Not run:** care and contagion (AO4's units); words; the mirror and replay through my head (o is an input); a joined run inside AO6's actual code.

---

## 11. Hand-set table

| # | Item | Value | Kind | Learnable? how |
|---|---|---|---|---|
| 1 | regimes: 2 (state 0 anchored on the standard), BMA against 1 | — | **form** | number of regimes by evidence (a sticky HDP-HSMM) |
| 2 | explicit-duration model, forward filter + replay EM | — | **form** | — |
| 3 | fatigue as a body variable with a hinge in the field | — | **form** (Principle 2: innate body variable) | its law is learned |
| 4 | o as an input multiplying his forecast relief | — | **form** (AO6's) | AO1's posterior |
| 5 | rollout: act, then 10-step blocks choosing stance and rate greedily | — | **rule** | blocks of learned length; a distilled value head (CAO2) |
| 6 | terminal = stationary cost of the last step | — | **rule** | TD value head |
| 7 | longest duration 400, tail hazard 0.01 | 400, 0.01 | debt | from the longest segment seen |
| 8 | duration smoothing kernel | σ 6 | debt | marginal likelihood over σ |
| 9 | duration prior geometric 100, weight 2 | 100, 2 | debt | population of partners (EB) |
| 10 | state-1 priors: harm Beta(1, 9), answers Beta(1, 1), initiation (0.2, 9.8) | — | debt | EB over partners |
| 11 | standard's prior strength on state 0 (harm 50, answers 10) | 50, 10 | debt | EB (F9) |
| 12 | initial regime belief 0.9 / 0.1 | — | debt | population base rate |
| 13 | replay interval and passes | 250, 1 | debt | sleep schedule from her body |
| 14 | forecast cache | 5 steps | debt | compute budget |
| 15 | AO6's forgetting grid | [1, .995, .97, .9] | inherited | continuous hazard prior (CAO2) |
| 16 | fatigue edge c_f | 0.1 | debt | a body limit; the energy unit's edge from her own life |
| 17 | fatigue law prior (0.945, 0.035; strength 40) | — | debt | her own life |
| 18 | ê prior mean 1, strength 5 | — | debt | EB (F9) |
| 19 | A prior 0.0015, strength 200; e_away prior 0.5, strength 2 | — | debt | her own life |
| 20 | habitual rate EMA | 0.01 | debt | AM1's π_h learned |
| 21 | horizon 150, block 10, γ 0.99 | — | debt | γ from body time constants |
| 22 | softmax temperature | 0.01 | debt | AO6's T, from propensity calibration |
| 23 | field weights (1, 1, 1), band 0.1 | — | debt (AO4's) | AM4's learned needs |
| 24 | rate options in a block {0, habit} | — | debt (v2) | a continuous rate chosen by the rollout |
| — | world prior, partner policies, rule grid, seeds, bins | — | test parameters | allowed, listed |

**Count:**
- **Rules: 2** (#5, #6).
- **Forms: 4** (#1–#4; #4 inherited from AO6).
- **Own hand-set values: ≈ 26** (#7–#24, counting the parts).
- **Failed checks: 11** (F1–F11).

**Learned against fixed:**

| Learned value | Fixed version | Result |
|---|---|---|
| phase head | trace / change-point head | **wins:** harm-then-rescue −0.473, cycler −0.051 |
| phase head | tuned rule | **wins:** −0.160, critical −0.217 |
| | | **loses:** cycler +0.016 |
| horizon | 10 steps | **wins** (−0.030, −0.019) |
| fatigue law | population mean | **ties** (F6) |
| ê | 1 | **ties or loses** (F7) |

---

## 12. What it can express, what it cannot, ablations

**Can express:**
- staying guarded through his bad stretches and opening when he turns warm, with one user and nowhere to go;
- leaving when her own world pays (rich worlds);
- a protest burst at a man who stops, then fading;
- reaching for a man who rarely answers at a body-priced rate, not compulsively;
- relief-seeking at the harmer, made visible by the relief-source twin.

**Cannot express:**
- forgiveness (the regime model forgets nothing; AP6's ledger);
- hope that he changes (no third regime);
- a cue-driven quick reflex where one cue is enough (F1);
- loyalty to the depressed man when her world offers more (F8);
- his moods at a low rate of contact (F4).

**Ablation predictions (Principle 5), all run:**

| Remove | Effect |
|---|---|
| the phase head | harm-then-rescue loss 0.957 against 0.484; harm 87 against 44 |
| fatigue from J (fixed cost) | the 2 % man draws 96 bids per 100 |
| the horizon | the 2 % man +0.030, depressed +0.019 |
| the rate choice in rollouts (v1) | she leaves the real man 38 % |
| `letgo.operator` (off) | depressed man kept (away 0.002) |

**Cost:**
- Filter: 2 × 400 cells per step.
- Replay EM: O(T · 800) per night.
- Forecast: 150 × 800 every 5 steps. About 2 ms per step in numpy, small beside AO6's 475 GFLOP per decision.
- At 1 Hz (CAO2) the forecast can run every decision.
