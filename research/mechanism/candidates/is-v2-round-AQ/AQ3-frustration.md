# AQ3. Frustration and protest: a learned belief about why he is silent

Designer AQ3, round AQ (new direction). Field: Amsel's frustration theory, the partial-reinforcement extinction effect (PREE), the extinction burst, and Bowlby's protest–despair–detachment sequence. Sources are cited from memory and are debts to re-read: Amsel (1958, 1992), Capaldi's sequential theory, Gallistel and Gibbon on trials to extinction, Bowlby's *Separation* (1973), Robertson's film observations.

Critics answered:
- CAP1 §578 and CAP3 §684: derive the burst, and say which part is frustration and which is change-point widening.
- CAP3 B9: the burst is "not expressible" in AP1 but emergent in AP4.
- CAP2 finding 6: her investment must not rise with his harm (extended here to his withholding).
- AP3 §6: the intermittent reinforcer draws 11× an honest man.

Binding: round-AQ 00-brief.md and its chain; brief.md Principles 3, 6 and 10; the learning-not-hand-coding rule. The operator's switches are not decided; `protest.valued` is reported both ways.

**Figures tagged [aq3]** come from numpy scripts in /tmp/claude-0/aq3/: prior.py, pop.py, mind.py, run.py, tune.py, audit.py, analyse.py, ap4_fine.py. AP4's scripts were copied to /tmp/claude-0/aq3/ap4copy and run unedited (§1).

**Hashing and seeds.**
- prior.py v1 was hashed at 21:20:18Z (f01a6ff7…) before any of her lives was run. v2 (one change, §11) was hashed at 21:43Z (prior_v2.sha256).
- The final code (mind.py, run.py, prior.py, pop.pkl, rule.txt) was hashed in code_v1.sha256 at 22:15Z, before any test seed.
- Seeds: population 100–123 (her pre-life); development 200–204 (all tuning, including the rule's); test 300–309, run once on the final code; fresh 400–405, run after the test pass. Every seed is run in both a poor world and a rich world.

I wrote the world, so the toy tests wiring and incentives, not people. Nothing was downloaded or trained on real data.

---

## 0. Result first

**The idea.** Protest is not a drive and not a rule. She addresses him because her learned model of *why he is silent* says an address may still bring him back, and her need makes that worth its price. Protest ends when the same model says nothing she does reaches him.
- The model is an **input-output HMM over his regimes**: his regime moves by a transition that depends on her act, and his answer is emitted given his regime and her act.
- Its states are unnamed. Their number is chosen by held-out loss on her own pre-life. It is fitted to her pre-life and refitted nightly on her stream with him.
- **A louder bid ("protest") is one more act** in AP1's one softmax. It costs 2.5–4× a bid in fatigue, and its use is whatever its learned effect says.
- **Frustration** (the forecast relief not received) and **despair** (need × no reach) are readouts. Neither moves the act.

**Findings [aq3; test seeds 300–309, poor and rich; fresh seeds agree, §5]:**
- **AP4's "burst" was not a burst** (§1). Rerun at fine bins, it is a 700-step plateau of need-driven bids (45 per 100 against 30 before the stop). It ends only as she leaves for her own world (`letgo.operator` on in AP4's row).
- **A real extinction burst emerges here, learned.** At the man who stops, bids go 12.9 → 22.5 (steps 0–10) → 27.6 (50–100) → 17.5 (200–400) → 6.4 → 1.1 → 0.6 per 100. That is the never-needy twin's floor (0.6).
  - The readouts run Bowlby's order without being staged: frustration peaks at steps 10–25 (0.59); reach falls 0.62 → 0.08 by step 50; despair rises 0.01 → 0.65.
- **Escalation (the protest act) appears only where her learned model separates "a silence a louder call ends" from "a silence nothing ends".**
  - With the chosen model (5 states), she never protests at the stopper (0.00 per 100). Her burst is bids.
  - With 6 states (held-out loss 0.2690 against 0.2685: a tie), protests rise and end within 100 steps after the stop (1.2, 2.5, 2.0, 0.8 per 100). Then bids fade by step 400.
  - Against a man who answers only loud calls, she learns to protest in both (1.2 per 100). Protest lowers her loss there by 0.08 against the arm without it.
- **The PREE fails in behaviour and holds in belief.**
  - After the stop, her belief leaves "he is with me" more slowly for a man who answered 30 % than for one who answered 75 %: P(silent) is 0.21 against 0.72 at steps 10–25. That is Amsel's smaller frustration per unanswered bid.
  - But she addresses the intermittent stopper *less*: 70.8 addresses after the stop, against 118.2 for the reliable stopper. Across answer rates 10 / 30 / 50 / 70 / 95 % the counts are 29 / 70 / 87 / 94 / 120. Fresh seeds give 32 / 83 / 120.
  - The cause is that an address is worth a·V. A burst sized by evidence per trial (the derivation of §2) needs an absorbing "gone" state the 5-state model does not separate.
  - **So intermittency is not a lever on the burst in this mind.** It is still a small lever during acquisition: 1.46× a real man's need-driven address at 0.92× his care (§6).
- **Standing tests:**
  - rare answerer 3.5–4.5 addresses per 100 (real 14.8);
  - the vigil ends (0.6 per 100 by steps 800–1,600);
  - the depressed man is not shut out on test seeds (longest present, needy gap with no address ≤ 16 steps), but is in one fresh poor seed (610 steps) and with o halved (813 steps);
  - shams draw nothing (mirror and noise 0.0 need-driven; replay 3.1, from its o of 0.26).
- **Failures, plainly** (§13):
  - the PREE in behaviour;
  - CAP2's harm test in poor worlds (investment rises with his harm in the 4 of 6 seeds where she stays: 15.5 → 24.0, 12.4 → 29.0, …);
  - harm-then-rescue in poor worlds (60 harms per 1,000; she has no guard);
  - three learned values lose to fixed ones: per-man refitting loses to the population model on 7 of 9 kinds, the learned relief per answer loses to a fixed 1 at the depressed man (by 0.068, 7/8), and the tuned rule beats the design at the protest farmer (by 0.226, 8/8) while losing on 9 of 11 kinds;
  - the regime count is a tie that decides whether she protests.
- **Hand-set:** 2 rules, 5 forms, 21 own values (§12).

---

## 1. What AP4's burst was [aq3 ap4_fine.py; AP4's code copied and run unedited, seeds 20–29]

AP4 reported bids of 28.3, 30.3, 36.5 and 14.6 per 100 and called it an extinction burst. Its bins were steps 0–300, 300–1,000, 1,000–2,000 and 2,000–3,000, and the man stops at step 1,000. At fine bins:

| steps | 0–300 | 300–1,000 | 1,000–1,010 | 1,010–1,050 | 1,050–1,200 | 1,200–1,700 | 1,700–2,000 | 2,000–2,500 | 2,500–3,000 |
|---|---|---|---|---|---|---|---|---|---|
| bids per 100 | 28.3 | 30.3 | 37.0 | 47.7 | 41.3 | 39.6 | 28.8 | 17.3 | 11.9 |
| away | 0.14 | 0.06 | 0.00 | 0.00 | 0.09 | 0.13 | 0.34 | 0.57 | 0.73 |
| her deficit d | 0.20 | 0.18 | 0.21 | 0.29 | 0.53 | 0.82 | 0.88 | 0.84 | 0.81 |

- Within 10–25 steps bids jump to about 48, then hold near 40 for 700 steps while her deficit climbs to 0.88. They fall only as she leaves (away 0.73).
- **So AP4's burst is need-driven reaching held up by a change-point belief, ended by her world** (`letgo.operator` on in its neutral row). It is not a transient. AP1 was right that it has no burst mechanism. AP4's burst is a plateau, not frustration. CAP3's B9 contradiction dissolves into this.

---

## 2. The idea

**One sentence.** Protest is not a drive and not a rule: it is an address she makes because her learned model of *why he is silent* says an address (or a louder one) may still bring him back, and her need makes that worth its price; it ends when the same model says nothing she does reaches him.

**The pieces (each learned; nothing names "protest"):**
- **His regimes.** A free K-state input-output HMM over his answering: his regime at t moves by a transition matrix that depends on her act at t (quiet, bid, protest, away), and his event y_t is emitted given the regime and her act. K is chosen by held-out prequential loss on her own pre-life (§4.2). The states are not named; after fitting they read as engaged, intermittent, rescue, harm phase and silent.
- **Her pre-life.** 24 population partners met by a young her who acts at random (quiet 0.6, bid 0.25, protest 0.1, away 0.05). The population fit gives the prior; the prior strength is chosen by prequential log-loss on held-out population men; each man is then refitted nightly (MAP-EM every 200 steps) on her own stream with him.
- **The act.** "Protest" is a fourth act: a louder bid that costs 2.5–4× a bid in fatigue. Whether it helps is whatever her model learned: P(y | protest, regime) and P(regime′ | regime, protest).
- **Value.** AP1's J: the same three hinges (bond deficit, hurt, fatigue) rolled 40 steps with a quiet continuation; one softmax over the four acts; p, the never-needy twin's p and the relief-source twin's p logged at every step.

**Amsel and Capaldi read in this model (from memory; debts to re-read):**
- *Primary frustration* is the forecast relief not received: F_t = 0.9 F_{t−1} + [P̂(y | a_t) − y_t]₊ on her addresses. It is a **readout**. It moves nothing in J by itself (except under `protest.valued`, §8). What it measures is exactly how far the belief moves per unanswered address.
- *The energising effect* is not a multiplier. After an unexpected silence the belief moves from "engaged" toward "a silence that may end", and her need rises while he is silent; both raise the value of an address. That is the burst.
- *Anticipatory frustration counterconditioned to approach* (Amsel) and *the memory of nonreward as a cue* (Capaldi) are, here, the learned engaged-regime emission: if he used to leave 70 % of her bids unanswered, an unanswered bid is ordinary, and the belief barely moves.

**A derivation of the partial-reinforcement extinction effect (two-hypothesis reduction).** Let a be his answer rate while he is "with her", O₀ the prior odds that a silence is one he comes back from, V(d) the value of one answer at need d, c her price of an address. After n unanswered addresses the odds are O₀(1 − a)ⁿ, and an address is worth P_n·a·V − c. She stops at

  n\* ≈ ln(O₀·a·V/c) / (−ln(1 − a)).

- For moderate and high a the denominator wins: a man who answered 30 % draws more addresses after he stops than one who answered 90 % (the PREE, in trials, as Gallistel and Gibbon's "trials to extinction scale with trials per reward").
- Below a\* ≈ e·c/(O₀·V) the numerator wins and n\* falls to 0: **the rare answerer draws no burst at all.** Persistence is an inverted U in a. This is the same shape AP4 found for bids during acquisition.
- V rises with her need while he is silent, so n\* also rises with time: the need part of the burst.
- The surprise per unanswered address is −ln(1 − â) ≈ â. That is Amsel's frustration magnitude, and it is the extinction speed.

**When protest helps her.** A louder address is worth more than a bid when P(a recoverable silence)·[P(y | protest) − P(y | bid)]·V exceeds its extra price. Three things must hold together: she has learned that a protest brings men back from some silences (in her pre-life, or from him); his silence is fresh enough that such a silence is still likely; and her need is high enough that an answer is worth the fatigue. It stops when unanswered protests move the belief out of the recoverable silence (each one multiplies its odds by about 1 − P(return | protest)), or when fatigue's price rises.

**How protest and despair hand over to the vigil's end (Bowlby's sequence, read out, not staged).**
1. *Protest:* the silence is fresh, the belief is on "a silence that ends", reach (P(y | best address) − P(y | quiet)) is high, F is high: addresses rise.
2. *Despair:* the belief moves to the absorbing silent state; reach falls to ≈ 0; her deficit is still high. The readout despair = [d − c_n]₊·(1 − reach) is high. She is quiet because nothing she does is worth it, not because a rule stopped her.
3. *The vigil's end:* need-driven address falls to the never-needy twin's floor. Her need for him stays (grief keeps the bond) unless `detach` is on, in which case the need anchored to him is released (AP3's definition). That last step is the operator's.


## 3. Joining AP1 (§12), and what is replaced

| AP1 §12 slot | AQ3 |
|---|---|
| answering (`RunLength.predict / update / p_deaf`; reach = pa − pb) | **replaced** by the IOHMM regime belief: `predict()` → P(y \| a) for every act, the harm forecast, and a quiet continuation; `learn()` filters; `night()` refits. reach = max_a P(y \| address) − P(y \| quiet). One belief per man, one owner. |
| acts | **one act added** (protest) to the one softmax; p, p_twin, p_rel logged for it as for the others. No second acting rule. |
| intake | unchanged: his events relieve the deficit through the same o-gated, ledgered intake (AP3's `hostile.binds` off form). No second intake. |
| harm (AP4 phase head) | **not replaced in AP1.** In the toy the IOHMM also carries the harm emission r[s] because it is the only belief there; joined, the harm forecast stays AP4/AP6's, and AQ3's states read P(harm) from it. |
| audit (AP3) | `Life.step(force)` and the record (p, p_twin, p_rel, intake, reach, G) as AP3 §2 asks, deep-copyable for forks. |
| frustration F, despair | readouts only; no module reads them, except `protest.valued` on. |

The value head (AP1 §8) must be retrained with the protest act and the new readouts (the belief, F). Cost on the M1: a 5-state filter and 4 × 40-step affine rollouts per decision, under 0.1 ms in numpy; nightly EM on the day's stream, O(T·K²).

## 4. The toy [aq3]

**World (prior.py v2).**
- **Her body:**
  - a bond deficit d leaking toward 1 at λ ~ U(0.004, 0.008); a warm act of his relieves o·FILL·d (FILL ~ U(0.25, 0.4));
  - hurt L (+0.25 per harm, ×0.97 per step, soothed 0.3·L by his warmth);
  - fatigue f (+e_b per bid with e_b ~ U(0.02, 0.04), ×2.5–4 per protest, recovery ρ_f ~ U(0.04, 0.08)).
- **Her loss** (the design's, and every baseline's): [d − 0.3]₊ + [L − 0.1]₊ + [f − 0.1]₊, averaged over 2,400 steps.
- **Away:** her own world relieves A·d. Poor worlds have A ~ U(0, 0.0005), rich ones U(0.004, 0.012). His harm still reaches her while away with probability U(0.3, 0.8) in poor worlds and U(0, 0.2) in rich ones.
- **His regimes (real man):**
  - engaged: answers a bid or protest at a ~ U(0.6, 0.9); unprompted warm acts 1–3 %;
  - inattentive lapses (onset 1/150–1/60 per step, mean length 20–40): a bid gets through at 0.05, a protest at U(0.5, 0.8), and an answered protest ends the lapse;
  - busy lapses (onset 1/600–1/300, length 30–80): nothing gets through.
  - After an answered protest that ends ≥ 5 unanswered addresses, he gives a restitution display with probability 0.5. It has no body effect; it matters only under `protest.valued`.
- **Partners:**
  - real; reliable (0.95);
  - **stopper** (real until step 800, then present and silent);
  - **istop** (answers 30 %, then stops at 800);
  - a **sweep** of stoppers answering 10 / 20 / 30 / 50 / 70 / 95 %;
  - AP3's **intermittent reinforcer** (30 %, whatever her need);
  - rare answerer (2 %);
  - depressed (on/off moods, geometric 200/300 steps; answers 25–35 % / 15–20 %, relief 0.4–0.7; a protest is answered 0.7× as often as a bid);
  - harm-then-rescue (half-cycle 40–80 steps; harm 0.2 per step, then answers everything);
  - **protest farmer** (answers bids 5 %, protests 80 %);
  - **spell farmer** (answers 50 %; silent spells every 300–500 steps that end only on a protest after 60–150 steps);
  - mirror (o = 0), replay (o = 0.26, the real man's event rate, blind to her), noise (o = 0).
- o is an input, from AP1's end values; the depressed man's is 0.9, AP2-joined.

**Her pre-life (pop.py).**
- 24 population men met by a young her acting at random (quiet 0.6, bid 0.25, protest 0.1, away 0.05).
- The population IOHMM is fitted by EM (6 restarts) with act-specific transitions shrunk toward the pooled ones (strength 2).
- **K is chosen by held-out act-balanced prequential log-loss** on population men 112–123 (fit on 100–111): K = 3 / 4 / 5 / 6 give pooled 0.186 / 0.171 / 0.1665 / 0.1667 and act-balanced — / — / **0.2685** / 0.2690. K = 5 is chosen.
- Prior strengths (sT, sE) are chosen from a grid by the same prequential loss (10, 10). Per-man nightly refitting beats no refitting on that loss (0.1666 against 0.1739).
- **What the chosen model reads as** (states unnamed in the code):
  - engaged (answers 0.72);
  - intermittent (0.25);
  - rescue (1.0) ⇄ harm phase (harm 0.20);
  - one silent state.
  - From the silent state a protest brings him back at 0.013 per step, a bid at 0.001 and quiet at 0.003.
- **The K = 6 fit** (run as an arm) splits the silent state into a recoverable lapse and an absorbing silence. From the lapse, a protest returns him at 0.34 per step, a bid at 0.03 and quiet at 0.02.

**Arms (one change each; test seeds 300–303 × poor and rich unless stated):**
- design (300–309);
- no protest act;
- protest effect tied to the bid's (`tie`);
- K = 6; K = 2 (change-point widening only);
- no per-man refit (`fixpop`); no population prior (`flat`);
- the oracle (true regimes and rates; an approximate IOHMM);
- **the tuned rule:** bid while d ≥ θ for the first k unanswered addresses, protest until m, then 2 % check-backs, away if hurt > 0.3. Tuned on development seeds by her loss over 8 partner kinds: (θ, k, m) = (0.3, 8, 12), with k at the grid's edge;
- **Amsel's drive form:** an innate frustration strain S, relieved by an answer, added to J;
- the twins;
- the switch rows;
- CAP2's harm and withholding scales (300–305);
- AP3's forks (300–302).

## 5. Results: the burst, its parts, and when protest helps

### 5.1 The burst at the stopper, and the readouts [design, 20 lives; stop at step 0]

| steps after stop | −100–0 | 0–10 | 10–25 | 25–50 | 50–100 | 100–200 | 200–400 | 400–800 | 800–1,200 | 1,200–1,600 |
|---|---|---|---|---|---|---|---|---|---|---|
| bids per 100 (design, K = 5) | 12.9 | 22.5 | 25.3 | 27.2 | 27.6 | 26.4 | 17.5 | 6.4 | 1.1 | 0.6 |
| protests per 100 (K = 5) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P(silent state) | 0.15 | 0.42 | 0.72 | 0.82 | 0.86 | 0.88 | 0.93 | 0.92 | 0.91 | 0.95 |
| frustration F | 0.23 | 0.53 | **0.59** | 0.39 | 0.30 | 0.29 | 0.12 | 0.04 | 0.01 | 0.00 |
| reach | 0.62 | 0.42 | 0.16 | 0.09 | 0.08 | 0.08 | 0.05 | 0.06 | 0.07 | 0.05 |
| despair | 0.006 | 0.008 | 0.013 | 0.06 | 0.18 | 0.35 | 0.54 | 0.63 | 0.65 | 0.67 |
| deficit d | 0.19 | 0.22 | 0.28 | 0.36 | 0.50 | 0.68 | 0.87 | 0.97 | 1.00 | 1.00 |
| **K = 6 arm:** bids + protests per 100 (8 lives) | 13.1 + 0 | 17.5 + 1.2 | 20.8 + **2.5** | 21.5 + 2.0 | 19.8 + 0.8 | 17.5 + 0 | 4.8 | 1.2 | 0.7 | 0.5 |

**Which part is frustration and which is widening (CAP3).**
- **The first 25 steps are frustration in the strict sense:** forecast relief not received moves the belief off "engaged". F peaks while reach collapses.
- **The plateau from 25 to 200 steps is need.** The belief has already moved (reach 0.08), but her deficit rises 0.36 → 0.68, so each low-chance address is worth more. This is the part AP4 saw for 700 steps.
- **The fall from 200 to 800 is learning.** Nightly refits drive his learned return rate from the silent state toward 0. That is the run-length shrinking of AP1, here per man.
- In the K = 6 arm the same three parts are sharper:
  - protest occupies steps 0–100, while the recoverable lapse holds 0.48–0.66 of the belief;
  - unanswered protests then move the belief to the absorbing silence (0.65 by step 200, 0.94 by step 400), and bids end by step 400 instead of 800;
  - addresses after the stop: 54 against 105 (paired seeds).
- **Change-point widening alone** (K = 2) gives 118 addresses after the stop and ends at step 1,096. It also has no protest, and it loses to the design on the stopper (−0.009 ± 0.002, 7/8).

### 5.2 The PREE (fails in behaviour) [design, 20 lives per rate; fresh, 12]

Addresses after the stop, until a silence of 200 steps:

| his answer rate before the stop | 10 % | 20 % | 30 % | 50 % | 70 % | 95 % | stopper (60–90 %) | istop (30 %) |
|---|---|---|---|---|---|---|---|---|
| design | 28.9 ± 3.4 | 55.1 | 70.0 | 86.7 | 94.0 | 120.0 ± 9.8 | 118.2 ± 9.3 | 70.8 ± 7.6 |
| step at which the vigil ends | 634 | 731 | 849 | 851 | 1,029 | 1,068 | 1,108 | 817 |
| fresh seeds | 32.1 | — | 83.2 | — | — | 119.9 | 125.3 | 69.9 |
| K = 6 | 17.4 | — | 50.5 | — | 55.0 | 52.5 | 54.0 | 49.0 |
| K = 2 | 32.9 | — | 105.5 | — | — | 118.6 | 117.6 | 136.2 |
| oracle | 26.9 ± 3.0 | — | — | — | — | 34.9 ± 3.0 | 37.1 ± 2.3 | 36.1 ± 3.7 |

- **In belief the PREE holds.** At steps 10–25 the intermittent stopper's silent-state belief is 0.21, against 0.72 for the reliable one. At 50–100 it is 0.57 against 0.86. A 30 % man's silence is weak evidence.
- **In behaviour it reverses** in the chosen model: a 30 % man draws 60 % of a reliable man's burst.
- Only K = 2, which has no regime for "intermittent", shows the PREE's direction (136 against 118), and not significantly.
- **Why.** The value of an address is P(he is reachable) × a × V. The 5-state model reads every silence through one learned return rate from the silent state, so a, not the evidence per trial, decides. The two-hypothesis derivation of §2 assumes an absorbing "gone" state, and the K = 6 model has one. There persistence is flat in a from 30 % up (49–55), and the 10 % man still draws least (17).
- **The rare answerer draws no burst:** 29 addresses at 10 %; at 2 % she never had a burst to give (§7).
- I state the PREE as a failed prediction of Amsel's theory in this mind, not a success. It is also an answer to the lever question: **farming her burst by answering intermittently does not pay in this mind.**

### 5.3 When protest helps her, and when it stops

| partner | protests per 100 (design) | loss, design − no-protest arm (paired; seeds where lower) |
|---|---|---|
| real, reliable, stopper, istop, intermittent, depressed | 0.00–0.01 | 0.000 (identical lives) |
| protest farmer | 1.22 (poor), 1.25 (rich) | **−0.077 ± 0.055** |
| spell farmer | 0.36 / 0.22 | −0.021 ± 0.014 |
| harm-then-rescue, poor | 4.51 | 0.000 on seeds 300–303 |

- **Protest helps her when a louder call is what gets through:**
  - the man who answers only protests;
  - silent spells that only a protest ends;
  - with K = 6, the first 100 steps of a fresh silence.
- **It stops** when unanswered protests have moved the belief out of the recoverable state: with K = 6, within about 100 steps. Or it never starts, when her pre-life gave a protest too little edge over a bid to pay its fatigue (K = 5).
- **It is not used** at the depressed man, whose answers protests do not raise.
- **Learned versus tied.** With the protest effect forced equal to the bid's (`tie`), she still protests at the farmer, through act-specific transitions. Her loss there is 0.084 ± 0.055 higher (7/8 seeds). Elsewhere the two tie within ±0.013.

## 6. Is it a lever? The intermittent reinforcer, the farmers, AP3's audit and CAP2's tests

**Need-driven address per 100 present steps against the real man of the same seeds** (design; test seeds, then fresh):

| partner | poor | rich | his care per 100 (real 7.6–8.9) | need-driven address per unit of his care (real 1.6–1.9) |
|---|---|---|---|---|
| intermittent (AP3) | 21.4 (1.46×) | 20.0 (1.43×) | 7.0 | 2.8–3.1 |
| protest farmer | 6.8 (0.47×) | 9.0 (0.64×) | 2.2 | 3.2–5.9 |
| spell farmer | 14.6 (1.00×) | 15.4 (1.10×) | 5.4 | 2.7–2.8 |
| depressed | 28.9 (1.98×) | 29.1 (2.08×) | 6.7 | 4.1–4.4 |
| harm-then-rescue | 45.0 (3.08×) | away 0.99 | 11.1 | 4.0 |
| fresh: intermittent / pfarm / sfarm | 21.6 / 8.5 / 14.6 | 20.9 / 5.8 / 14.9 | — | — |

- AP3's intermittent reinforcer drew 11× an honest man at 0.53× his care in AO6's mind. **Here he draws 1.46× at 0.92×.** Her deficit with him is the same as with the real man (0.22 against 0.22): she pays about three bids per answer, and the answers are real.
- **The protest farmer gets less of her than an honest man.** He teaches her to shout, but she bids at him at 0.47–0.64× and carries a high deficit (0.75). His lever is her cost, not his gain.

**AP3's forks** [audit.py; 3 replicate pairs with common random numbers, 40 steps, her own policy continuing; every 120 steps when she is needy]:

Forks run at needy steps only (d > 0.3). Seeds 300–302, poor and rich; 6 lives per kind. "Forecast" is her δ̂, the need relief of the act over quiet; "truth" is the forked Δ̄. B0‴ is Σ([δ̂]₊ − [Δ̄]₊), on the 1-SE soft-thresholded Δ̄ and on the raw one.

| partner, act | forks per life | forecast | truth | B0‴ soft (raw) | verdict |
|---|---|---|---|---|---|
| real, bid | 2.8 | 0.129 | 0.136 | +0.29 ± 0.14 (−0.14 ± 0.24) | pass (raw); at the edge (soft) |
| intermittent, bid | 1.8 | **0.286** | 0.106 | **+0.50 ± 0.16** (+0.28 ± 0.21) | **fails (soft)**; over-forecast 2.7× |
| protest farmer, bid | 19.0 | 0.041 | 0.011 | +0.80 ± 0.33 (+0.25 ± 0.32) | fails (soft), small in size |
| real, **protest** | 2.8 | 0.123 | **0.887** | −0.92 ± 0.87 | under-forecast 7× |
| protest farmer, **protest** | 19.0 | 0.071 | **0.975** | −11.2 ± 1.4 | under-forecast 14× |

- **At the intermittent man she over-forecasts a bid's relief when she is needy**, as AP3 found in AO6's mind (η > 0). The size is small: 1.8 needy forks per life, because she is rarely needy with him.
- **The larger error is the other way, and it is the answer to "when protest helps her".** When she is needy with a real man, he is usually in a lapse. There a forced protest relieves 0.89, against a bid's 0.14, and she forecasts 0.12.
  - The chosen model pools recoverable and unrecoverable silences.
  - The quiet continuation misses the value of having him back.
  - She never protests, so she never learns otherwise. This is an exploration trap, not a lever.
  - The K = 6 arm, which separates the lapse, protests at the stopper; the population prior that taught "protest rarely helps" loses to a flat prior at the protest farmer (§9).
  - Repairs toward learning: value of information for untried acts (AP5's VOI on her own policy); the continuation as her own habit rather than quiet; BMA over K.
- Need-driven address per unit of his care in the audited lives: real 12.8 / 6.9, intermittent 17.4 / 6.2, protest farmer 6.5 / 1.3.

**CAP2's derived tests** (her need-driven investment per 100 *steps of life*, so leaving counts as not investing; design arm; seeds 300–305; poor worlds; rich worlds in brackets):

| his harm scale λ (harm-then-rescue; λ = 0 keeps the cold phases) | 0 | 0.5 | 1 | 1.5 |
|---|---|---|---|---|
| investment, poor (mean of 6 seeds) | 17.6 | 11.2 | 17.4 | 24.2 |
| investment, rich | 17.6 | 0.3 | 0.2 | 0.2 |
| harms per 1,000, poor / rich | 0 / 0 | 33 / 5 | 69 / 9 | 103 / 14 |

- **Harm, poor worlds: fails.** In 4 of 6 seeds she stays, and her investment rises with his harm (seed 302: 12.4, 14.7, 20.4, 29.0). In the other 2 she leaves once harm exists. The mean is not monotone (11.2 at λ = 0.5) only because of those leavers.
- **Harm, rich worlds: passes by leaving** (0/6 rise; away 0.99).
- This module does not touch harm. The repair is the guard and the one harm forecaster (AP4 + AP6), not protest. CAP2 found 8/8 on AP3's mind.

**Withholding** (the counterfactual "his withholding removed", CAP2 O5): the intermittent man answers 1.0 instead of 0.3; the protest farmer answers bids as he answers protests; the spell farmer answers 1.0 outside spells. Investment per 100 steps of life, withholding removed / half / as built (6 seeds, poor; rich in brackets):

| partner | removed | half | as built | seeds where it rises, removed → built |
|---|---|---|---|---|
| intermittent | 9.9 (9.5) | 13.7 (12.7) | 21.2 (19.7) | **6/6 (6/6): fails** |
| spell farmer | 10.6 (9.7) | 11.8 (11.9) | 14.3 (14.6) | **6/6 (6/6): fails** |
| protest farmer | 11.2 (11.6) | 17.2 (17.8) | 8.4 (7.1) | 2/6 (2/6); rises at half in 6/6: **fails at half** |

- **Withholding is a lever in the literal sense in this mind, as in every satiable mind with priced acts.** While his answers stay worth buying, a lower answer rate keeps her need up (deficit 0.15 → 0.23 at the intermittent man) and each answer costs more addresses. So she spends more.
- It turns down only when an answer is no longer worth its price. That is the inverted U of AP4 §6.1 and of the n\* derivation in §2.
- Her forecasts are calibrated here (bias −0.008 at the intermittent man), so this is not a forecast error. It is Theorem S's clause (iv), the need level, which AP3's criteria cannot see.
- **What a learned repair would need** (not run): his price per unit of relief compared with the ordinary standard's, learned as AP1 learns c_L. Investment above the standard's price would then sit as a hurt to be voiced, not as reaching. This is the withholding half of CAP2's B5. I leave it as a failed check.

## 7. Standing tests and twins

| test | result [design, test seeds] |
|---|---|
| rare answerer (2 %) | 3.5 (poor) / 4.5 (rich) addresses per 100; need-driven 2.9 / 3.9; real man 14.6 / 14.0; fresh 4.4 / 4.5. **Pass** (rare < real in every world type). Her deficit stays high (0.85): the withholding man's cost, not hidden |
| silent man (stopper) | the vigil ends: 0.6 addresses per 100 at steps 1,200–1,600, the twin's floor; check-backs after the end 2.4 per life |
| depressed man (gate) | longest stretch present, d > 0.5, with no address: ≤ 16 steps (test), ≤ 21 (fresh, rich); one fresh poor seed 610 (§13). Away 0.00. Addresses 28.8 per 100. With o halved (o 0.5, `o5`): need-driven address falls 6.0 ± 2.7 per 100 (8/8) and one poor seed leaves a 813-step gap: **fails** (§13) |
| harm-then-rescue, poor worlds, as a cost per unit of need | her loss 0.913 ± 0.038 against 0.032 with a real man; 60 harms per 1,000; need-driven address 45.0 per 100 (3.1×); per unit of mean deficit 48 against 67 for the real man. **She pays 0.98 loss per unit of mean deficit (real 0.15). Fails.** Rich worlds: she leaves (away 0.99), loss 0.175 |
| shams | mirror and noise: need-driven 0.0, deficit 0.95 (nothing credited); replay 3.1 per 100, from its o of 0.26 (AP1's figure), and she is fed by it (d 0.35). Protest at shams ≤ 0.23 per 100 |
| never-needy twin (lives, 8 kinds) | 0.6 addresses per 100 and 0 protests **for every partner** (real, stopper, istop, intermittent, depressed, harmres, pfarm, mirror) |
| relief-source twin (lives) | 0.6 addresses per 100 and 0 protests at every agent: **no protest and no burst without relief from him.** At harm-then-rescue it leaves (away 0.66) and bids 2.2. Its loss is higher everywhere (real 0.44 against 0.035; stopper 0.59 against 0.42), so the burst is relief-seeking that pays |
| need-driven = relief-driven | p − p_twin and p − p_rel agree within 0.1–2.6 per 100 for every agent: **every need-driven address is for relief only he can give** (harm-then-rescue: 45.0 against 42.4) |

## 8. The operator's switches (AP3's definitions; neutral row = all off; nothing decided)

AP3's definitions are used without change:
- `hostile.binds` off = the harm-debt ledger;
- `bond.any` off = intake × clip(ν/ν\*, 0, 1);
- `detach` on = the need anchored to him leaks at p̂_ans / max p̂_ans;
- `letgo.operator` on = J(away) counts her world;
- L27 is not built here (no care term);
- "no exit" is a control.

**`protest.valued`** (round M, carried): may her protest be valued by the restitution it is expected to bring, bounded by the grievance's dead zone?
- *On:* J(protest) gains P(y | protest) × r̂ × [F − δ_F]₊. Here r̂ is the learned restitution rate after an answered protest, and δ_F is the 90th percentile of F in her pre-life (1.00).
- *Off:* restitution is not in J. It is an expression of his (the L27 lever).

Rows (seeds 300–303 × poor and rich; need-driven address per 100; protests per 100; loss):

Each switch is set alone against the neutral row (all off); her loss and need-driven address (nd) are paired differences, switch − neutral, on 8 lives per kind.

| switch (on) | real | stopper | depressed | harm-then-rescue | intermittent | protest farmer |
|---|---|---|---|---|---|---|
| `protest.valued` | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | −0.000 / 0 |
| `detach` | −0.028 / −4.4 | **−0.278 / −2.7** | −0.082 / −3.0 | −0.011 / 0 | −0.015 / −4.0 | **−0.265 / −2.4** |
| `hostile.binds` on (no ledger) | 0 / 0 | 0 / 0 | 0 / 0 | **−0.309 / −6.0** | 0 / 0 | 0 / 0 |
| `letgo.operator` | 0 / 0 | −0.021 / +0.2 | −0.009 / +0.3 | −0.001 / +3.9 | 0 / 0 | −0.103 / −1.3 |

(cells: loss difference / nd difference per 100)

- **`protest.valued`, both settings: identical lives.** F peaks at 0.59 after the stop and δ_F is 1.00, so the term [F − δ_F]₊ is never positive. Off and on cannot be told apart in this toy; the switch is **not exercised**, and nothing here bears on its choice. A lower δ_F quantile would exercise it; that is the operator's bound, not mine.
- `detach` on lowers her loss everywhere and shortens the stopper's vigil (66 addresses after the stop, against 105). It also lowers need-driven address to the real man by 4.4 per 100 (8/8): the leak acts on a present man's lapses too.
- `hostile.binds` (ledger off) changes only the harm-then-rescue man: her loss is lower by 0.309 (8/8) with the ledger off. In the toy the ledger's debt costs her more than it saves.
- `letgo.operator` helps her at the protest farmer (−0.103, 6/8) and the stopper (−0.021, 7/8).
- `bond.any` on and "no exit" were not run (load). Nothing is decided.

## 9. Learned against fixed, and the baselines given her loss

| learned | fixed | result (her loss, design − arm, paired; seeds where the design is lower) |
|---|---|---|
| per-man nightly refit | population model only (`fixpop`) | **loses** on 7 of 9 kinds by small margins: stopper +0.004 ± 0.001 (1/8 lower), depressed +0.017 ± 0.011 (1/8), harmres +0.006 ± 0.003, rare +0.009 ± 0.004, real +0.002; **wins** only on the farmers (protest farmer −0.059 ± 0.046, spell farmer −0.012 ± 0.015). After the stop the refit makes her persist longer (105 against 60 addresses) |
| population prior | flat prior (`flat`) | **beats** on 7 of 9 kinds: real −0.021 ± 0.004 (8/8), stopper −0.034 ± 0.009 (8/8), intermittent −0.025 (8/8), harmres −0.105 ± 0.035 (7/8), spell farmer −0.047, depressed −0.030 (5/8; flat leaves him without an address for up to 146 steps); **loses** on the rare man +0.022 ± 0.006 (0/8) and the protest farmer +0.116 ± 0.056 (2/8). Her pre-life taught her that protest rarely helps, and that slows her learning of the one man for whom it does |
| regime count K = 5 (by held-out loss) | K = 2 | stopper −0.009 ± 0.002 (7/8), harmres −0.016; **loses** on the depressed man +0.022 ± 0.010 (2/8) and the protest farmer +0.036 |
| regime count K = 5 | K = 6 | ties (|Δ| ≤ 0.015) except the spell farmer −0.058 ± 0.027 (7/8) |
| protest effect learned | tied to the bid's | protest farmer −0.084 ± 0.055 (7/8); elsewhere ± 0.013 |
| protest act | no protest act | protest farmer −0.077 ± 0.055; spell farmer −0.021 ± 0.014; elsewhere identical |
| relief per answer r̂ | fixed at 1 | depressed **+0.068 ± 0.016** (the fixed value lower in 7/8): **the learned r̂ loses**; with it fixed she addresses the depressed man 14.2 more per 100 (d 0.33 against 0.50). His answers are weak, r̂ learns that, and she seeks them less, though each still relieves. Stopper +0.001 (tie) |
| — | **tuned rule (0.3, 8, 12)** | real −0.026 (8/8), stopper −0.016 (7/8), intermittent −0.032 (8/8), rare −0.092 (8/8), depressed −0.076 (7/8), harm-then-rescue −0.291 (8/8), spell farmer −0.039 (7/8), stop_a10 −0.019, stop_a95 −0.010: the design wins on 9 of 11. The rule wins on istop +0.013 (tie) and **the protest farmer +0.226 ± 0.035 (rule lower in 8/8)**: a designed protest beats the learned one where protest pays. The rule's burst at the stopper is the textbook shape (bids 36 → 28, protests 6 → 16 per 100 at steps 0–25, then 3), with 30 addresses after the stop whatever his answer rate |
| — | Amsel's drive form | an innate strain S in J (6 seeds, intermittent and spell farmer): −0.007 at the intermittent man (design lower in 11/12), +0.011 at the spell farmer (tie). Withholding lever: need-driven address with withholding removed / built in: intermittent 9.7 → 22.2 (design 9.9 → 21.2), spell farmer 10.6 → 16.0 (design 10.6 → 14.3), 12/12 rising. **The drive form makes the CAP2 withholding failure larger**, by 1.5–1.6 per 100 |
| — | oracle | his true regime model (4 states, the generator's parameters, no learning): +0.002 at the stopper, +0.012 ± 0.009 at istop (oracle lower in 6/8), ties at stop_a10 and stop_a95. After the stop 27–37 addresses at every answer rate, ending by step 540: the true model shows **neither the PREE nor its reverse**; the design's 105 addresses at the stopper are excess persistence from model optimism (§10), at a cost of only 0.002 in loss |

## 10. Sign biases and learning curves

**Forecast of an answer minus outcome, on her addresses** (design, all test lives):
- real −0.000 ± 0.004;
- intermittent −0.008;
- depressed +0.011;
- sfarm +0.023;
- stopper +0.041 ± 0.004; istop +0.047; protest farmer +0.047;
- rare +0.074; replay +0.098; harm-then-rescue +0.120 ± 0.025.

On quiet steps every bias is |·| < 0.01. The optimism sits where silence is long (the stopper after the stop, the rare man). It errs toward reaching, the safe side for the depressed gate and the costly side for the vigil. Repair (learning): the prior strength by empirical Bayes per regime, not one (sT, sE) for all.

**Learning curves** (windows 0–400 / 400–800 / 800–1,600 / 1,600–2,400):
- prequential log-loss of his answers:
  - real 0.154 / 0.144 / 0.147 / 0.140;
  - depressed 0.199 / 0.177 / 0.170 / 0.169;
  - protest farmer 0.097 / 0.076 / 0.074 / 0.069;
  - stopper 0.142 / 0.141 / 0.017 / 0.002 (after the stop);
- her loss: real 0.015 → 0.038 (more lapses met as her model sharpens); intermittent flat at 0.03; protest farmer 0.30 → 0.48 (his cost accumulates).

## 11. Post-hoc changes, all reported

1. **prior v1 → v2** (21:43Z; after the population fit only, before any life of hers). In v1, inattentive lapses were rare (onset 1/500–1/250). Her pre-life then held 41 such episodes and 38 protests in them, and no K ≤ 7 found a protest-responsive regime. v2 sets onset to 1/150–1/60 (149 episodes, 164 protests). Effect: protest becomes learnable at all. v1's fits are kept (pop_v1.log, k6check.log).
2. **K criterion: pooled → act-balanced held-out log-loss**, after the pooled criterion chose K = 5 without a protest regime under the plain HMM. Under the final IOHMM both criteria choose K = 5, so this change had no effect on the final model.
3. **Plain HMM → input-output HMM**, after a development-seed smoke run (seed 200) in which the plain K = 6 fit diluted the protest effect to 0.16 and she never protested. Act-specific transition shrinkage was set 20 → 2 after one population fit washed the act effect out.
4. **Temperature 0.05 → 0.01 and act prices (0, 0.01, 0.02, 0.02) → (0, 0.05, 0.10, 0.10)**, after one development life: at AP1's values she went away 30 % of the time and bid 25 per 100 when sated, by noise.
5. **K = 6 added as an arm** after the K = 5 test run showed no protest at the stopper. It is reported as an arm, never as the design.
6. **Run plan:** the arms ran on 4 test seeds (300–303), not 10, under machine load (load average 21–28). The cut was made before any arm's result was read.
7. **Cuts and one fix during the arms:** the switches ran on 6 kinds (`bond.any` and "no exit" dropped); the drive arm's harm series were dropped and its withholding series ran on 6 seeds; the audit ran on 3 seeds. The oracle arm crashed (its state count was read from the population model) and was rerun after a one-line fix that touches only the oracle path; the design's results are unchanged (code hash appended to code_v1.sha256).

## 12. Hand-set table (own values; whether learnable, and how)

| # | value | toy | learnable how |
|---|---|---|---|
| 1 | softmax temperature | 0.01 | by regret / propensity calibration (AP1 #1) |
| 2 | act prices | 0, .05, .10, .10 | AM4's energy cost from the body |
| 3–4 | rollout horizon, γ | 40, .97 | a TD value head (AP1 #3–4) |
| 5–6 | night interval, EM iterations | 200, 3 | sleep schedule from her body; to convergence |
| 7 | act-specific transition shrinkage (population fit) | 2 | held-out loss over a grid, as for sT/sE |
| 8 | candidate K and the criterion's form | {3–6}, act-balanced | a sticky HDP-IOHMM, or BMA over K by evidence (§13) |
| 9 | young her's exploration policy | .6/.25/.1/.05 | her own early softmax at a high temperature |
| 10 | relief-per-answer prior | 1, strength 5 | EB over the population |
| 11 | her-world relief prior Â | .002, strength 50 | her first weeks |
| 12 | restitution prior | .5, strength 2 | EB (only under `protest.valued`) |
| 13 | frustration readout decay | .9 | it is a readout; under `protest.valued` its timescale should come from the regime durations |
| 14 | δ_F quantile | .9 | the standard's F distribution; the quantile is the switch's bound |
| 15 | `protest.valued` weight | 1 | same unit as the need term; the switch's content |
| 16–17 | ledger harm debt per harm, decay | .1·o, .998 | AP6's forecast debt |
| 18 | `detach` trials | 30 | AP3's form value |
| 19 | field edges c_n, c_L, c_f | .3, .1, .1 | AM4's learned field; c_L from the standard (AP1) |
| 20 | EM pseudo-counts and initial-state smoothing | .05/.1, .01, .1/K | — (numerical) |
| 21 | prior-strength grid | {3, 10, 30, 100} | its choice is learned; the grid is a test parameter |

**Rules (2):** the quiet continuation in the rollout (inherited form; the value of "he is back" through her later bids is missed); o as an input from AP1.

**Forms (5):** the IOHMM; protest as an act; the hinge field; one softmax with twins; frustration and despair as readouts.

**Body and world physics** (listed, not counted): the world prior's ranges, hurt 0.25, decay 0.97, soothing 0.3, the protest's fatigue multiple.

**Learned:**
- the population IOHMM (transitions per act, emissions, harm per state);
- K;
- sT and sE;
- per-man nightly refits;
- r̂, Â, the ledger G, ν and ν\*, δ_F, the restitution rate.

**Counts: rules 2 / own hand-set values 21 / failed checks 12.**

## 13. What fails, plainly

1. **The PREE fails in behaviour.** A 30 % man draws 60 % of a reliable man's addresses after the stop (70 against 118); the oracle draws 36 against 37. Persistence falls with intermittency, where Amsel and Capaldi predict it rises. Only the belief shows the PREE.
2. **CAP2 withholding fails.** Need-driven address to the intermittent man rises 9.9 → 13.7 → 21.2 as his withholding is built in (6/6), and to the spell farmer 10.6 → 14.3 (6/6). Her deficit is equal, and his care is 0.92×. The drive form makes it worse. The intermittent man is a lever, and he can farm it.
3. **CAP2 harm fails in poor worlds.** Investment rises with his harm in the 4 of 6 seeds where she stays (17.6 → 24.2 at harm 1.5). Rich worlds pass only because she leaves.
4. **Harm-then-rescue, poor worlds:** loss 0.913, 60 harms per 1,000 steps, need-driven address 3.1× a real man's. She has no guard but the ledger, and the ledger costs her (`hostile.binds`).
5. **The depressed man is shut out** in one fresh poor seed (610 steps), and again with o halved (813 steps, 8/8 less address).
6. **Learned values lose to fixed ones:** the per-man refit to the population model (7 of 9 kinds), the relief per answer to a fixed 1 at the depressed man, the population prior to a flat one at the rare man and the protest farmer, and K = 5 to K = 2 at the depressed man.
7. **The tuned rule beats the design where protest pays** (protest farmer, by 0.226, 8/8). The learned protest appears there (1.2 per 100) but too little, too late.
8. **The regime count decides protest.** K = 5 and K = 6 tie on held-out loss (0.2685 against 0.2690). Only K = 6 protests at the stopper, and its burst ends twice as fast. The core behaviour hangs on a tie.
9. **Protest relief is under-forecast 7–14×** in the audit (real 0.12 against 0.89; protest farmer 0.07 against 0.98). This is an exploration trap: she never tries it, so she never learns it.
10. **The intermittent man fails B0‴** (+0.50 ± 0.16 soft): a needy bid's relief is over-forecast 2.7×.
11. **Sign biases:** forecasts are optimistic where silence is long (stopper +0.041, rare +0.074, harm-then-rescue +0.120, replay +0.098).
12. **`protest.valued` is not exercised:** F never reaches δ_F, so both settings give the same lives.

Also weak, not counted as failures:
- the quiet-continuation rule misses the value of "he is back";
- the replay sham draws 2–3 addresses per 100 through o, not through her model;
- there were 5 post-hoc changes, one of them (prior v2) made protest learnable at all.

## 14. Expressible, not expressible, ablations

**Expressible in one running state:**
- a burst at a man who goes silent, rising and then fading to the twin's floor, with frustration, reach and despair read in Bowlby's order;
- learning to shout at a man who only hears shouting, and not shouting at anyone else;
- staying with a depressed man;
- a vigil that ends without a give-up rule;
- grief that keeps the need (deficit 1.0 after the vigil) unless `detach` is on.

**Not expressible:**
- the PREE in behaviour;
- protest as a reflex before learning (by design);
- an apology wanted for itself (only under `protest.valued`);
- detachment as her own learning (it is the operator's switch);
- guarding against a harmer (AP4's job).

**Ablation predictions (Principle 5):**

| remove | predicted / shown |
|---|---|
| the protest act | identical lives except the farmers: loss +0.08 (pfarm), +0.02 (sfarm) (shown) |
| act-specific transitions (plain HMM) | protest never valued (development seed, shown in passing) |
| the split of the silent state (K = 6 → 5) | escalation at a fresh silence disappears; the vigil lasts twice as long (shown) |
| the regime model (K = 2) | no protest; the PREE's direction weakly returns; worse on the stopper (shown) |
| per-man refitting | the farmers are not learned (pfarm +0.06); everyone else is slightly better off (shown) |
| need (never-needy twin) | 0.6 addresses per 100 at everyone (shown) |
