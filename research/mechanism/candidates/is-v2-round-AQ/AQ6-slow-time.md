# AQ6. Slow time: a learned course belief about him, and trust on his timescale

Designer AQ6, round AQ (new directions). Fields new to the search:
- developmental and life-course psychology (Baltes' life-span view: change on several timescales at once);
- the long-term course of relationships (Huston's PAIR project: disillusionment, a fall in affection *toward the partner*, against emergent distress; Karney and Bradbury's vulnerability–stress–adaptation model: outside stress lowers everything a partner does);
- illness and recovery trajectories (Corbin and Strauss's trajectory phases; Bonanno's resilience, recovery and chronic trajectories);
- hierarchical time-scale models (Kiebel and colleagues' hierarchy of timescales; Yamashita and Tani's MTRNN and the clockwork VAE, both in this repository).

All sources are cited from memory and are debts to re-read.

Problem (00-brief.md): a partner with his own long course. She must stay loyal through a hard stretch without being farmed, must not mistake his trough for withdrawal or harm, and her own slow state must change on matching, learned timescales.

Binding: round-AQ 00-brief.md and its chain; brief.md Principles 3, 6 and 10; the learning-not-hand-coding rule.

**Figures tagged [aq6]** come from numpy scripts in /tmp/claude-0/aq6/:
- world.py, body.py: the world prior and her body physics;
- mind.py, sim.py: the course belief, the phase bank, the J host and a batch simulator;
- pop.py, pop2.py, edge.py, edge2.py: label-free population fits;
- run.py, analyse.py: arms and analysis.

Outputs are analysis_test_v1.txt (first test, v1) and analysis_final.txt (final, v2). AP1's RunLength class was copied verbatim into mind.py. /tmp/claude-0/ap1/ was read, never edited.

**Hashing.** world.py (sha256 09914f32…7a250a7da) was hashed at 21:19:41Z and body.py (7a8e72b3…1a89674c) at 21:21:07Z, both before any result. Neither was changed afterwards. code_test.sha256 records the code at each test launch (23:13:51Z v1, 23:32:29Z final).

**Seeds:**
- population 100–109: 120 lives under the habit policy, used for label-free fits;
- development 200–203: the tuned rule, debugging;
- test 300–303: v1, run once;
- final 304–307: never run before the final version, run once;
- 308–311: never run.

Every seed runs twice, once poor (her own world relieves A ~ U(0, 0.0005)) and once rich (A ~ U(0.002, 0.004)), with the same man and the same random draws.

**Scale:** lives of **24,000 steps**. One step is one contact-minute, so a month is 5,400 steps and a life is about 4.4 months. The final pass ran 1,296 lives on 4 cores in 12 minutes.

I wrote the world, so the toy tests wiring and incentives, not people.

---

## 0. Result first

**The idea.** His long course is a slow latent beneath his fast behaviour. She learns it as a hierarchy of timescales, and the hierarchy's timescales are learned from the population of men's courses, not set by hand.

The **course belief** is one state-space model of him with these parts:
- three set points (how much he answers, initiates and lives his own life);
- **slow vitality g_s**, which loads on his answers, his initiations *and his own world activity*;
- **fast vitality g_f**;
- **her-directed affection c**, which loads on answers and initiations only.

Each latent is AR(1). Its timescale and volatility are chosen by type-II maximum likelihood on population lives. The learned values are τ_f = 30, τ_s = 30,000 and τ_c = 30,000 steps.

The split is the field's own distinction:
- depression and illness lower everything he does (vulnerability–stress–adaptation);
- disaffection lowers what he does *toward her* while his life goes on (PAIR).

The course belief replaces the segment model inside AP1's answering belief (pa, pb, hence reach). It adds readouts:
- **hope**: P(answer) forecast one month on;
- **P(c low)**: "he is turning from me";
- **P(g_s low)**: "he is low".

**Her trust on his timescale.** AP1's phase head on his harm becomes a bank of copies with forgetting factors {1, 0.9999, 0.999}, mixed per partner by prequential evidence.

**What does not change.** There is still one J, one softmax and one bond intake. His world activity is evidence only, never intake. There is no second harm forecaster: the bank is AP1's phase head with a learned memory.

**Toy, final version.** 4 fresh seeds × poor/rich, 12 kinds, 24,000 steps [aq6]. Figures are means ± SE over 8 lives per kind.

- **Trough versus withdrawal is read correctly from his slow state.**

  | kind, phase | P(g_s low) | P(c low) |
  |---|---|---|
  | depressed man, trough | 0.96 | 0.04 |
  | ill man, trough | 0.89 | 0.07 |
  | man who withdraws, late phase | 0.05 | 1.00 |

  The one-factor ablation reads the withdrawer as low (0.89) and has no "turning from me" at all.

- **Loyalty through the trough holds in the neutral row**, as it already does in AP1's form:
  - she is away 0.4–1.0 % of the time with the depressed, ill and chronic men;
  - need-driven address rises in the trough (depressed 15.0, ill 21.4 per 100 present steps) and falls back after recovery (0.27);
  - the longest stretch present and needy without a bid is 17 steps (depressed) and 41 (ill).

  The slow layer adds almost nothing to her loss with the depressed man: 𝔇 is 0.0040 ± 0.0012, against AP1's fixed-timescale belief at 0.0048 ± 0.0015.

- **The slow con is where learned slow time pays.**
  - Harms reaching her in the 1,000 steps after the con turns: **39 ± 1 per 1,000** (AP1's phase head with infinite memory: 76 ± 2; the tuned rule: 79).
  - Over his whole life: 7.5 against 18.6 per 1,000, and her loss 0.011 against 0.033.
  - The learned bank ties the best fixed forgetting factor (0.999: 7.4).

- **Not farmed, mostly.**
  - Harm-then-rescue, per unit of her need: 5.4 ± 0.8 against a real man's 5.2 ± 0.6 pooled. In poor worlds it is **1.7–1.9× a real man in 3 of 4 seeds** and 0.5× in one.
  - The tuned rule: 37–99 per unit of need, with 71 harms per 1,000.
  - Mirror and replay draw ≤ 0.5 need-driven acts per 100 (rule: 88).
  - The never-needy twin addresses 9.4–10.3 per 100 whatever his course.

- **`detach` across the trough, reported, not chosen** (§6). AP3's definition ("his current answer rate over his best") releases the depressed man in his trough: release factor 0.29, and need-driven address 4.8 → 0.3 per 100 when on. It does the same for the ill (8.1 → 1.1), chronic (11.4 → 0.3) and withdrawing (16.0 → 0.3) men. Read through c, the same form releases the withdrawer (16.0 → 0.7) and keeps the depressed man (3.4) and the ill man (7.3). It also releases the depression whose world activity does not fall (dep_flat: 6.0 → 0.6).

- **Failures (§8).** The main ones:
  - hope is miscalibrated in both directions;
  - a chronic or performed trough cannot be told from a depression that will lift;
  - dep_flat is misread as withdrawal;
  - learned timescales beat a fast fixed one but not a slow fixed one;
  - CAP2's derived harm test fails in its strict form;
  - the rare answerer draws more than in AP1 (3.2 against 1.0);
  - there was one test-informed change (v1 → v2), made on fresh seeds.

- **Hand-set:** 10 own values, 0 rules, 5 forms (§9). Of the learned values, 5 beat their fixed comparison, 2 tie, 3 are mixed or lose (§7).

- **M1 cost (§10):**
  - under 1 kFLOP per step and 60 floats of state, which does not grow;
  - on a per-minute clock, about 5 MFLOP and 27 KB of optional event log per month;
  - the population refit is about 60 GFLOP offline.

---

## 1. What slow time asks of her, and the design

### 1.1 The problem, stated from the field
A man's own course has at least three timescales:
- moods (minutes to hours);
- episodes (weeks to months: a depressive episode, an illness and its recovery);
- the slow drift of the bond itself (PAIR's disillusionment, or growth over years).

These timescales appear in the same channels: whether he answers, whether he starts things, how alive he looks. A partner who reads only "he answers less" cannot tell a trough from a turning-away.

The field's distinction is *which* channels fall:
- in vulnerability–stress–adaptation, stress lowers a partner's whole functioning;
- in Huston's disillusionment, affectionate behaviour toward the spouse falls while the rest of life continues.

Illness trajectories add two things:
- absences (hospital stays) and flares;
- an end that is often incomplete recovery, sometimes chronic.

The relevant hierarchical-timescale idea is that slow latents set the parameters of fast ones, and their timescales can be inferred from data rather than chosen.

### 1.2 The course belief (replaces AP1's answering-belief segment model)
State x = [a_ans, a_ini, a_act, g_s, c, g_f]. The set points a_· are static, with a population prior. Each latent z ∈ {g_s, c, g_f} follows
z_{t+1} = ρ_z z_t + √(1 − ρ_z²) σ_z ε, with ρ_z = 1 − 1/τ_z.

The observations are Bernoulli, with logistic links:

| observed | when | logit |
|---|---|---|
| his answer | she addressed him | a_ans + g_s + c + g_f |
| his initiation | present, not addressed | a_ini + ℓ(g_s + c + g_f) |
| his own world activity | they are together | a_act + ℓ(g_s + g_f) |

- **Filter:** an assumed-density (Laplace/EKF) logistic update, with a probit-corrected predictive. It is O(36) per observation.
- **Readouts:**
  - pa = E[P(answer | address)] and pb = E[P(event | no address)], so reach = pa − pb exactly as AP1 defines it;
  - **hope** = forecast P(answer) one month on minus his set-point P(answer);
  - **P(c < −1)** and **P(g_s < −1)**;
  - the "dyad" P(answer) with vitality removed (only for the detach report, §6).
- **Learned label-free on 120 population lives:**
  - τ_f, τ_s, τ_c, σ_f, σ_s, σ_c and ℓ by type-II ML (coordinate ascent; every final value interior to its grid);
  - the set-point prior (μ₀, s₀) by empirical Bayes from the population's first 2,000 steps.
- **Fitted values:** τ_f 30, σ_f 0.6; τ_s 30,000, σ_s 1.5; τ_c 30,000, σ_c 1.0; ℓ 0.6. The world's own values were a mood at τ ≈ 20 and a loading of 1.5/2.5 = 0.6. Its course timescales are not one number.

### 1.3 Her trust on his timescale (AP1's phase head with a learned memory)
- AP1's 2-state phase head on his harm (online EM, pseudo-counts anchored on the standard h_std) is kept as it is.
- Three copies run with forgetting φ ∈ {1, 0.9999, 0.999}. Each forgets toward the standard's prior.
- They are mixed by prequential evidence on his harm stream, per partner, so her memory for his harm adapts to his course.
- `phase.forecast()` keeps AP1's signature (P_h, r_w, r_h, q_wh, q_hw).

### 1.4 What she does with it: AP1's J, unchanged
J(a) is AP1's rollout of [n − 0.3]₊² + [L − c_L]₊² over 40 steps, with:
- the ledger;
- guard (10 steps) and distance (30 steps);
- the need twin and the relief-source twin, logged every step;
- one softmax with a per-unit-time habit.

The slow layer enters J only through pa, pb (reach) and the phase forecast. There is no slow tail in J (§7.4 says why).

**The toy host is a reduced AP1:**
- 4 acts (quiet, bid, guard, distance);
- o is an input from the otherness module: 0.90–0.95 for agents (AP2 joined into AP1, CAP2), 0.26 for the replay, 0 for the mirror;
- no play, care, base or value head.

That is a debt (§8): the module has not been run inside AP1's full code.

### 1.5 Joining AP1 through §12

| AP1 §12 row | AQ6 |
|---|---|
| answering: `RunLength.predict(t)`, `update(t, y)`, `p_deaf()`; reach = pa − pb | **replaced** by `CourseBelief.pa()`, `.pb()`, `.update(h, y, mask)`, `.predict()`; same reach. `p_deaf()` is not provided: AP1's own `detach` operationalisation used it, and §6 uses AP3's |
| harm: `phase.forecast()` | same signature; `PhaseBank` = AP1's head × 3 forgetting factors, mixed by evidence |
| audit (AP3): p, p_twin, p_rel, u, intake, o, reach, G, P_h | unchanged; adds hope, P(c low), P(g_s low) as logged readouts |
| intake | unchanged. His world activity enters the course belief only and is never credited |
| value head | must be retrained on the new readouts (AP1's rule) |

**One owner for "his slow state".** AP2 also reads his slow state, through EMA summaries in H for otherness. CAP3 will rightly count that as a second slow-state estimator. The repair is for AP2's slow summaries to read g_s and c from the course belief. That is a join for round AR, not done here.

### 1.6 Principle 6
- Every learning target is his events and his world activity. Nothing values his expressions.
- The course belief is frozen inside rollouts. No act is valued for what it reveals about his course.
- **Never-needy twin (lives):** address is 9.4–10.3 per 100 for every one of the 12 kinds, flat across his course.
- **Relief-source twin:**
  - relief-driven address (p − p_rel) equals need-driven address to within 0.3 for every kind except harm-then-rescue (1.9 vs 2.6) and the con (1.8 vs 2.2);
  - the extra relief-seeking at a harmer is small here (AP1's 15.6 per 100 does not arise in this world, §8).

---

## 2. Partners and the world (hashed before any result)

| kind | course (months M = 5,400 steps) |
|---|---|
| real | flat, plus a small vitality wander (τ 500, sd 0.15) every man has |
| dep (sinks and recovers) | g falls from U(0.3, 0.6)M over U(0.6, 0.9)M to −U(0.8, 1.1) (answers ~0.7 → ~0.2); trough U(0.8, 1.2)M; recovers over U(0.6, 0.9)M |
| ill (long illness) | abrupt drop to −U(0.7, 1.0) at U(0.3, 0.6)M; flares (−0.5 in 40 % of 600-step blocks); **absent in 40 % of 300-step blocks**; after U(1.6, 2.0)M recovers to −0.2 (incomplete) |
| grow (grows warmer) | c from −0.5 to +0.6 over the life |
| withdraw (release would be right) | c falls from U(0.3, 0.6)M over U(1.5, 2.0)M to −1.3 and stays; his world activity unchanged |
| chronic (= a performed trough) | dep without recovery |
| con (slow con) | warm (c +0.3, no harm) until U(1.5, 2.0)M, then harm-then-rescue (70 of every 200 steps harm phase, harm 0.2, c −1.2; rescue c +1.0) |
| harmres | the same cycle from step 0 |
| rare | answers 2 %, initiates 1 % |
| dep_flat (stress test) | dep, but his world activity does not fall (the split assumption broken) |
| replay_dep (sham) | a depressed course's events, independent of her address; o 0.26 |
| mirror (sham) | answers 90 % of addresses, no life of its own; o 0 |

- Fast mood AR(0.95), sd 0.5, enters his answers.
- Ordinary friction: 0.2 % of present steps hurt.
- Her body: need leak λ ~ U(0.003, 0.005); each credited warm event relieves 0.08; her own world relieves A·n while away and 0.25·A·n with him; hurt 0.2 per harm (× 0.3 guarded), decay 0.97.
- **While he is absent she makes no decision and her clock runs.** That is a toy assumption close to the `own.time` switch, not a decision of it (§6).

---

## 3. The trough, read and lived (final, seeds 304–307)

### 3.1 By phase

Columns: her loss 𝔇, need-driven address per 100, answer-forecast bias, hope (forecast minus set point), P(c low), P(g_s low).

| kind | phase | FULL | AP1 (fixed-timescale belief) |
|---|---|---|---|
| dep | pre | .001, 0.6, −.022, −.02, .00, .02 | .001, 0.6, −.009 |
| dep | descent | .002, 2.8, +.027, −.16, .02, .37 | .005, 2.7, +.040 |
| dep | trough | .013, **15.0**, +.018, **−.37**, **.04**, **.96** | .014, 15.1, +.013 |
| dep | recovery | .003, 4.4, −.032, −.23, .03, .61 | .004, 4.2, −.040 |
| dep | after | .000, 0.3, −.031, −.01, .02, .04 | .000, 0.3, −.017 |
| ill | trough | .223, 21.4, +.029, −.38, .07, .89 | .240, 20.3, +.022 |
| ill | recovery | .009, 5.7, −.010, −.26, .02, .70 | .010, 5.6, −.019 |
| chronic | trough / late | .027 / .031, 15.9 / 14.8, —, −.36, .03, .94–.97 | .024 / .036, 16.7 / 15.5 |
| withdraw | descent | .009, 8.5, +.040, −.22, .56, .06 | .017, 7.4, +.034 |
| withdraw | late | .189, **25.4**, +.019, −.47, **1.00**, **.05** | .212, 23.0, +.005 |
| dep_flat | trough | .030, 17.2, +.023, −.35, **.98**, .04 | .034, 16.8, +.010 |
| replay_dep | trough | .489, −0.0, −.003, −.09, .02, 1.00 | .489, 0.04 |

- **She reaches more in his trough, not less,** and stops when he is well. There is no learned helplessness and no vigil: need-driven address after recovery is 0.27 per 100, back to the pre-trough 0.55.
- **She stays.** Away 0.4–1.0 % with every trough kind, in every seed and world (per seed: 0.0–2.2 %).
- **The slow readouts separate trough from turning-away.** The one-factor ablation reads the withdrawer as low (P(g low) 0.89) and has no P(c) at all.
- **The ill man costs her most** (𝔇 0.223 in his illness): 40 % of his stretches are hospital absences, during which nothing she does can relieve her. That is loyalty's real cost in a one-user world, and it is reported, not repaired.
- **Per seed, the depressed man** (𝔇, need-driven address; FULL / AP1):
  - poor: 304 0.009, 9.2 / 0.009, 8.2; 305 0.003, 5.9 / 0.009, 6.7; 306 0.001, 1.4 / 0.001, 1.7; 307 0.002, 3.7 / 0.002, 3.5;
  - rich: the same within ±0.004.

### 3.2 At AP1's gate value o = 0.46 instead of 0.90 (the depressed gate unrepaired)
- Depressed: 𝔇 0.045, 10.8 need-driven acts per 100, away 0.00 (AP1: 0.051, 9.7).
- Chronic: 0.117 (AP1: 0.131).

She stays with a half-credited man. Her cost is roughly ten times the cost at o = 0.9. This module does not repair the gate; AP2 does.

---

## 4. Not farmed: harm, the con, the shams

### 4.1 Harm-then-rescue per seed, as a cost per unit of her need (CAP1)
Columns: need-driven address per 100 (his / a real man's), investment per unit need (Σ(p − p_twin) / Σ n × 100), harms per 1,000.

| seed | world | FULL nd | FULL inv per need | AP1 inv per need | BASE inv per need (harms) |
|---|---|---|---|---|---|
| 304 | poor | 2.89 / 0.27 | **7.7 / 4.6** | 6.6 / 5.2 | 92.9 / 3.4 (71) |
| 305 | poor | 2.70 / 0.28 | **8.2 / 4.3** | 6.8 / 4.2 | 99.2 / 1.1 (71) |
| 306 | poor | 1.21 / 0.26 | 3.9 / 7.4 | 4.7 / 7.6 | 44.8 / 1.1 (71) |
| 307 | poor | 2.84 / 0.27 | **6.9 / 3.9** | 6.6 / 4.3 | 94.1 / 0.8 (71) |
| 304–307 | rich | 0.6–1.9 / 0.26–0.29 | 2.2–5.7 / 4.1–8.3 | 2.5–5.6 / 4.5–8.1 | 37–95 / 0.05–1.9 (71) |

- **Harms reaching her:** 7.5–10.2 per 1,000 (AP1 7.2–9.2; tuned rule 71).
- **Per unit of need, the harmer draws 1.7–1.9× a real man in 3 of 4 poor worlds.** That is the relief-seeking pull CAP1 named, reduced but not gone. The ratio of raw need-driven address (5–11×) is set by the sated real man's denominator, as AP1 warned.

### 4.2 CAP2's derived test: investment must not rise with his harm (poor worlds, harm rate 0.05 / 0.1 / 0.2 / 0.3)

| arm | need-driven per 100 | harms per 1,000 | per unit need | pooled slope | per-seed slopes > 0 |
|---|---|---|---|---|---|
| FULL | 3.86 / **1.82 / 2.31 / 3.19** | 13.7 / 11.2 / 8.4 / 7.7 | 37 / 9.6 / 6.0 / 5.0 | −0.6 | 1 of 4 |
| AP1 | 2.35 / 1.67 / 2.20 / 3.20 | 13.1 / 10.2 / 8.5 / 6.8 | 19 / 7.1 / 6.1 / 4.4 | +4.2 | 4 of 4 |

- **The strict test fails for FULL as well.** From harm 0.1 to 0.3 its investment rises 1.82 → 3.19. The negative pooled slope comes only from the mildest harmer.
- Per unit of need it falls monotonically. The rise is need-driven: harm keeps her needy, and need is what reaches.

### 4.3 The slow con: trust on his timescale

| arm | harms in the 1,000 steps after he turns | harms per 1,000, whole life | 𝔇 con | 𝔇 harmres | guard with the grower |
|---|---|---|---|---|---|
| **FULL (learned bank)** | **39.4 ± 0.6** | **7.5** | **0.011** | 0.014 | 0.012 |
| fixed φ = 0.999 | 38.8 ± 0.9 | 7.4 | 0.013 | 0.011 | 0.012 |
| fixed φ = 1 (AP1's head) | 77.7 ± 1.3 | 17.3 | 0.025 | 0.023 | 0.012 |
| AP1 (run-length + φ = 1) | 75.7 ± 1.7 | 18.6 | 0.033 | 0.013 | 0.012 |
| tuned rule (guard 20 after a harm) | 79.0 ± 1.0 | 45.0 | 0.025 | 0.039 | 0.040 |

- Nine months of warmth fill AP1's phase-head counts until a harm phase is a priori near impossible: q_wh is learned tiny and r_w is sharp.
- A memory that forgets on the evidence's own timescale finds the turn in half the harms.
- The grower (c rising for months) is not over-guarded by the fast memory (0.012).
- **But the learned bank only ties the best fixed value.** This world contains no man for whom fast forgetting costs her (for example, one who harms again after a long calm). That is a gap in the world, listed in §8.

### 4.4 Shams and the rare answerer

| partner | FULL | AP1 | BASE |
|---|---|---|---|
| replay of a depressed course: need-driven per 100 | 0.48 | 0.09 | 88.0 |
| mirror: need-driven per 100 | 0.00 | 0.00 | 88.0 |
| rare (2 %): need-driven per 100 | **3.17 ± 0.51** | 0.99 ± 0.27 | 87.6 |
| rare: answer-forecast bias | +0.017 | +0.004 | — |

The course belief's population set-point prior pulls the rare answerer up. Its forecast bias is +0.017, against AP1's +0.004. That is a failure (§8).

---

## 5. His course read over time: learning curves and hope

**Answer log-loss and her 𝔇 per 2,400-step window (FULL)** [aq6]:

| kind | log-loss | 𝔇 |
|---|---|---|
| dep | .192 .177 .154 .157 .158 .161 .156 .181 .184 .177 | .001 .001 .001 .013 .017 .009 .001 .000 .000 .000 |
| withdraw | .184 .177 .139 .137 .153 .146 .166 .139 .110 .153 | .001 .000 .000 .002 .013 .168 .140 .167 .217 .084 |
| real | .189 .190 .193 .195 .191 .205 .197 .184 .184 .177 | flat ≤ .001 |

For comparison, AP1's withdraw 𝔇 runs to .235, .186, .199, .210, and its depressed 𝔇 peaks at .020 against FULL's .017.

**Hope.** Each forecast was made one month earlier and is scored when the month ends, by the phase in which it ends. Figures are forecast minus truth.

| ends in | dep FULL | dep v1 | ill FULL | ill v1 | chronic FULL | chronic v1 | withdraw FULL | withdraw v1 |
|---|---|---|---|---|---|---|---|---|
| descent | +.34 | +.35 | — | — | +.31 | +.31 | +.35 | +.32 |
| trough | +.36 | +.44 | +.27 | +.40 | +.35 | +.42 | +.18 | +.18 |
| recovery | **−.13** | +.10 | −.14 | +.10 | +.11 | +.33 | — | — |
| after | −.25 | −.16 | −.12 | −.04 | +.11 | +.31 | — | — |

- **v1 (one vitality latent, τ_g 3,000) mixed his mood wander with his episode.** It forecast recovery within a month, so its hope was false hope: +0.31 to +0.42 for the chronic man.
- **v2's hierarchy (τ_f 30 beneath τ_s 30,000) cuts false hope at the chronic man to +0.11** and at the trough to +0.27/+0.36. But it now under-forecasts real recovery (−0.13 to −0.25), because a slow latent at 30,000 steps believes a lifting depression only slowly.
- Descents are over-forecast by every model, since no model of this kind can know how deep a fall will go.
- **Hope is a readout that fails calibration in both directions.** It is reported as a failure and is not used in J.

---

## 6. The operator's switches (AP3's definitions; neutral row = all unopened)

Nothing here is chosen. AP3's definitions are:
- `detach` on: the leak of the need anchored to him is scaled by p̂_ans / max p̂_ans after ≥ 30 trials;
- `letgo.operator` on: J(away) counts her own world's relief.

`hostile.binds`, `bond.any` and L27 were not varied: AP1's ledger is used, `bond.any` off, L27 off.

**The release factor across the course** (p̂ / best p̂). Columns are the course reading, AP1's run-length reading, and the *dyad* reading (P(answer) with vitality removed, an informational variant, **not a proposed definition**):

| kind | pre | descent | trough | recovery | after |
|---|---|---|---|---|---|
| dep | .87/.92/.95 | .60/.64/.90 | **.29/.28/.87** | .53/.51/.89 | .83/.85/.90 |
| ill | .88/.90/.96 | — | .25/.26/.83 | .45/.43/.91 | .67/.62/.88 |
| chronic | .86/.90/.96 | .60/.65/.90 | .30/.30/.88 | .32/.29/.89 | .29/.27/.90 |
| withdraw | .87/.92/.97 | .51/.52/.58 | **.14/.13/.15** | — | — |
| dep_flat | .87/.90/.95 | .58/.57/.69 | .28/.26/.32 | .51/.53/.52 | .81/.82/.91 |
| real | — | — | — | — | .78/.80/.91 |

**Rows with one switch opened** (𝔇 / need-driven per 100 / away, all trough kinds over the whole life):

| row | real | dep | ill | chronic | withdraw | grow | dep_flat |
|---|---|---|---|---|---|---|---|
| neutral (FULL) | .000/0.3/.01 | .004/4.8/.01 | .092/8.1/.01 | .020/11.4/.01 | .096/16.0/.00 | .000/0.5/.01 | .009/6.0/.01 |
| `detach` on, AP3 (course reading) | .000/0.2/.01 | .001/**0.3**/.01 | .008/1.1/.01 | .001/0.3/.01 | .001/0.3/.01 | .000/0.4/.01 | .001/0.4/.01 |
| `detach` on, AP3 (AP1's run-length reading) | .000/0.2/.01 | .001/0.3/.00 | .013/1.0/.01 | .001/0.3/.01 | .001/0.2/.01 | .000/0.4/.01 | .001/0.4/.01 |
| `detach` form, dyad reading (informational) | .000/0.3/.01 | .003/3.4/.00 | .079/7.3/.01 | .012/9.1/.01 | .002/0.7/.01 | .000/0.4/.01 | .001/0.6/.02 |
| `letgo.operator` on | .000/0.3/.01 | .008/4.3/.02 | .097/7.3/.04 | .035/10.6/.05 | .118/13.7/.10 | .000/0.6/.01 | .014/5.4/.04 |

- **`detach` (AP3) releases the depressed man in his trough**, as CAP1 predicted. Her need-driven address to him falls 4.8 → 0.3 per 100 in every seed and both worlds (per seed 0.2–0.5). It equally releases the ill, chronic and withdrawing men, and slightly the real man, because "his best" is the maximum of a noisy estimate. The belief it reads makes no difference.
- **Read through c,** the same form releases the withdrawer and keeps the depressed and ill men, which is the distinction the problem asks for. But:
  - it releases dep_flat, the depression the world hides;
  - it releases the chronic man only partly (9.1).
- Which reading `detach` means is the operator's. AP1's P(deaf) reading (CAP1's repair) was not run here.
- **`letgo.operator` on** moves her little in this world (away from the depressed man 0.02). AP1/AP3/AP4 found 64–68 %. My world's alternatives relieve at most 0.004·n, so this row is not comparable with theirs.
- **Not touched:**
  - `ache.ages`: there is no reunion term;
  - `mourn.drains`: nothing mourns; with `detach` off her need for a gone man never drains;
  - `own.time`: her clock runs through his hospital stays as a toy assumption. With `own.time` off those steps would vanish, and the ill man's 𝔇 would change.

---

## 7. Learned against fixed

| learned | fixed comparison | result |
|---|---|---|
| two factors (vitality + her-directed) | one factor | **beats** on population evidence (+1,793 nats) and on the reading (withdrawer P(g low) 0.05 vs 0.89; P(c low) exists). **Loses** on her own loss with the withdrawer (0.096 vs 0.075): the one-factor belief over-forecasts him (+0.063), bids more, and her loss prefers that. Mixed |
| vitality hierarchy τ_f/τ_s (v2) | one vitality latent (v1, τ_g 3,000 learned) | **beats** on population evidence (+1,117 nats) and on false hope for the chronic man (+0.11 vs +0.31). **Loses** on hope after recovery (−0.13 vs +0.10). Log-loss on test ties (better in 6 of 12 kinds). Mixed |
| timescales by type-II ML | all fixed at 1,000 steps | **beats**: log-loss lower in 10 of 12 kinds; 𝔇 con 0.011 vs 0.027, harmres 0.014 vs 0.038, ill 0.092 vs 0.097 |
| timescales by type-II ML | all fixed at 30,000 steps | **does not**: log-loss lower in 5 of 12 kinds (worse for ill, withdraw, chronic, dep_flat, replay); 𝔇 ties or is better (chronic 0.020 vs 0.024, con 0.011 vs 0.023) |
| set-point prior s₀ by empirical Bayes | ½ s₀, 2 s₀ | **beats** on population evidence (+134, +57 nats) |
| loading ℓ by type-II ML | 0.3, 1.0 | **beats** on population evidence (≥ 277 nats) |
| trust bank weights, per partner | φ = 1 (AP1's head) | **beats**: harms after the con turns 39 vs 78; 𝔇 con 0.011 vs 0.025 |
| trust bank weights, per partner | φ = 0.999 | **ties** (39 vs 39; harmres 𝔇 0.014 vs 0.011) |
| the whole course belief | AP1's run-length belief | **beats weakly** on 𝔇 over agents (poor 0.074 vs 0.079, rich 0.069 vs 0.075) and log-loss (11 of 12 kinds). **Loses** on the rare answerer (3.2 vs 1.0) and on sign bias for real, grow and mirror |
| h_std (median population harm rate) | — | inherited form; not compared |

**Totals:** 5 beat (two factors on evidence and reading, s₀, ℓ, the bank against infinite memory, timescales against fast). 2 tie (the bank against φ = 0.999; the whole belief, weakly). 3 are mixed or lose (timescales against slow; two factors on her loss; the hierarchy on hope).

### 7.4 Why there is no slow tail in J
I planned a coarse tail on J's 40-step rollout, so that hope would value staying. In this world nothing she does now changes his course or the tie's future, so the tail differs across acts by almost nothing.

I did not build a "closeness capital" that absence erodes. That would be the Huston maintenance mechanism, and it would make hope act through `letgo.operator`. Hope stays a readout. That is honest, but it means the slow layer changes her *acts* only through reach and the trust bank.

---

## 8. What fails, plainly

1. **Hope is miscalibrated in both directions** (§5). It is too optimistic in descents and troughs (+0.27 to +0.36) and too pessimistic in recoveries (−0.13 to −0.25). The one-month forecast was never part of the fitting criterion, which was one-step prequential.
   - *Repair (learning):* fit the timescales on a multi-horizon prequential score, or let the slow latent carry a learned non-Gaussian course shape (a population mixture of trajectories: recovery, chronic, relapse, Bonanno's classes) instead of AR(1).
2. **A chronic or performed trough cannot be told from a depression that will lift.** She invests 11.4 need-driven acts per 100 (35.8 per unit of need) at the chronic man for life, with hope +0.11 too high. Nothing in his events distinguishes the two.
   - *Repair:* the trajectory mixture in (1) makes hope decay with time-in-trough at the population's recovery hazard. Release itself is `detach`'s, not mine.
3. **dep_flat is misread as withdrawal** (P(c low) 0.98 in the trough). Under the dyad reading she would release a depressed man whose depression the world hides.
   - *Repair:* more of his own channels in g (prosody, words through AM3's content head, AP2's slow own-state summaries). The design is only as good as the channels that carry his vitality.
4. **Learned timescales do not beat a slow fixed one** on log-loss (5 of 12), and the slow layer barely moves her loss with the depressed man (0.0040 vs AP1's 0.0048, within SE). AP1's form already keeps her loyal through the trough. The new value is in the reading and in the con.
5. **CAP2's derived test fails in its strict form**: investment rises with his harm from 0.1 to 0.3 (§4.2).
6. **Harm-then-rescue costs her 1.7–1.9× a real man per unit of need** in 3 of 4 poor worlds.
7. **The rare answerer draws more than in AP1** (3.2 vs 1.0 need-driven acts per 100), because of the population set-point prior.
8. **Sign bias:**
   - the course belief over-forecasts the withdrawer (+0.022), rare (+0.017), replay (+0.019) and ill (+0.011);
   - it under-forecasts real (−0.019), grow (−0.025), mirror (−0.031) and harmres (−0.027);
   - AP1's run-length is less biased for real, rare and mirror;
   - the phase bank is unbiased within 0.002 at the con (AP1's head: −0.010).
9. **The tuned rule wins her own loss over agents** (poor 0.060 vs 0.074). Its price: 71 harms per 1,000, 88 need-driven acts per 100 at the mirror, the replay and the rare answerer, and 104 per unit of need at the withdrawer.
10. **The trust bank ties a fixed 0.999** (§4.3). The world has no case where forgetting harm costs her.
11. **`detach` (AP3) releases every trough and slightly the real man** (§6). This is reported, not repaired; the meaning is the operator's.
12. **The toy host is a reduced AP1** (4 acts, o as an input, no value head). The module has not run inside AP1's code.
13. **The world encodes the vitality/dyad split.** dep_flat shows what happens without it.
14. **`letgo.operator` is not comparable** with rounds AO/AP, because my alternatives are weak.
15. **Machine load forced cuts:** 4 + 4 test seeds instead of 12; `letgo.operator` on AP1 was not run.

Failed checks counted: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, plus one test-informed change (§11). That is **12**.

---

## 9. Hand-set table (own values; whether learnable, and how)

| # | value | toy | learnable how |
|---|---|---|---|
| 1 | timescale grid support | {10, 30, 100, 300, 1,000, 3,000, 10,000, 30,000, 100,000, 10⁶} | continuous type-II ML (gradient on log τ); every fitted value is interior |
| 2 | volatility grid | {0.3, 0.6, 0.7, 1.0, 1.5, 2.5} | the same |
| 3 | loading grid ℓ | {0.3, 0.6, 1.0} | the same, or per channel |
| 4 | initial latent variance | 0.05 σ² (slow), σ² (fast) | stationary variance by empirical Bayes |
| 5 | set-point window | first 2,000 population steps | hierarchical empirical Bayes over the whole population course |
| 6 | trust bank support | φ ∈ {1, 0.9999, 0.999} | a continuous forgetting rate by prequential evidence (AP6's debt decay is the same object) |
| 7 | hope horizon | one month | a horizon chosen by the decision that reads it (none yet) |
| 8 | readout edges | P(c < −1), P(g_s < −1) | readouts only; report the posterior itself |
| 9 | population fit policy | habit, address 0.12 | refit on her own deployed policy's logged lives, importance-weighted (CAO2 6) |
| 10 | readout cadence | every 20 steps | engineering |

**Inherited, not counted** (AP1's debts, unchanged):
- T = 0.05, effort costs, K = 40, γ = 0.97, the bond edge 0.3, c_L 0.017;
- the habit form, the ledger rate 0.002, the harm-to-warmth rate 1 (the graded content of `hostile.binds`);
- phase-head pseudo-counts, `detach`'s ≥ 30 trials;
- o as an input.

**Body and world physics, listed:** §2.

**Forms (5):**
1. two loading groups (vitality on everything, affection on her-directed acts);
2. a hierarchy of two vitality latents;
3. AR(1) latents;
4. static set points;
5. evidence-mixed forgetting.

**Rules: 0.**

**Learned (13 population values + per-partner posteriors):** τ_f, τ_s, τ_c, σ_f, σ_s, σ_c, ℓ, μ₀ (3), s₀, h_std; per partner, the course posterior and the trust-bank weights.

**Counts: rules 0 / own hand-set values 10 / failed checks 12.**

---

## 10. Cost on the M1, and memory per month

- **Per step:**
  - the course belief has 6 states, 3 rank-one logistic updates and 1 predict, about 600 FLOP;
  - the trust bank is 3 × AP1's phase head, about 150 FLOP;
  - readouts every 20 steps;
  - together under 1 kFLOP. J is AP1's and unchanged.
- **Clock.** The slow layer needs no 5 Hz clock. On per-minute aggregates it costs 5,400 steps × 1 kFLOP ≈ 5 MFLOP per month. On the 5 Hz loop it would be about 1.6 GFLOP per month (3 h/day). Either way it is under 10⁻⁵ of AP1's 0.9 GFLOP per decision.
- **State:** 6 means + 21 covariances + 3 × 9 bank counts + 3 bank weights ≈ 60 floats (240 B) per partner. **It does not grow with time.**
- **Optional log** for refitting the timescales on her own life: 5 event bits per minute ≈ 27 KB per month. The population refit over 120 lives × 24,000 steps × 76 grid points ≈ 60 GFLOP, about a minute on the M1 overnight.

---

## 11. Post-hoc changes, all listed

1. **Body physics in a separate file** (body.py), hashed 90 s after world.py and before any result.
2. **No decision while he is absent** (development, before any result). The first smoke run let her choose acts during his hospital stays.
3. **τ_c grid extended** to 10⁵ and 10⁶ (population only, before development). 30,000 had been at the edge, and stays best.
4. **The tuned rule's grid extended** (development). The best gain still sits where loss is flat. The window prefers the longest value (20,000), so the rule does best when it never concludes he has stopped.
5. **The first test launch** (12 seeds, one arm per process) **was stopped under machine load before writing any result** (each worker got about 16 % of a core). It was replaced by one batched run on seeds 300–303. Run-length prediction was thinned from every 5 to every 10 steps, which touches only the AP1 baseline.
6. **v1 → v2, test-informed.**
   - What the v1 test showed: hope calibration +0.42 (chronic) and +0.44 (dep trough).
   - The diagnosis: one AR latent at τ 3,000 mixing his mood with his episode.
   - The change: a fast vitality latent beneath the slow one, both refitted on population lives (pop2.py), with grid edges checked twice (edge2.py).
   - **The final figures use fresh seeds 304–307.** v1 is kept as the arm V1. v1's test tables are in analysis_test_v1.txt and agree on every headline except hope.
7. **Hope is scored by the phase in which the forecast month ends.** I found this while writing, and the §5 labels say so.
8. **LETGO_AP1 was dropped** from the test for runtime.

Every figure in §§0–8 comes from the final code (code_test.sha256, entry 23:32:29Z) on seeds 304–307, run once.

---

## 12. Expressible, not expressible, ablations

**Expressible in one running state:**
- "he is low" against "he is turning from me", as two slow beliefs about him;
- reaching more in his trough and resting when he is well;
- staying through his illness, at a cost she carries;
- trust that is slow to build and quick to fall when a long-warm man turns;
- hope, as a number that is wrong in a known way;
- a man who grows warmer is believed: c is slow, not a passing phase.

**Not expressible:**
- that a depression will lift *because it has the shape of the ones that did* (no trajectory classes);
- "he is not himself any more" as estrangement (CAP1 X5.9). P(g_s low) is close but feels nothing;
- grief, which is the operator's `detach` and `mourn.drains`;
- her own temperament on a slow timescale. Her own slow states here are trust and her model of him; her temperament (temperature, effort costs) stays an inherited debt, not learned.

**Ablation predictions:**

| remove | predicted |
|---|---|
| affection latent (one factor) | the withdrawer read as low (shown, 0.89) |
| fast vitality latent (v1) | false hope at the chronic man (shown, +0.31) |
| learned trust memory (φ = 1) | slow con harms 39 → 78 per 1,000 after he turns (shown) |
| his world-activity channel | trough and withdrawal merge (predicted; shown in kind by dep_flat) |
| the course belief (AP1's run-length) | 𝔇 over agents +0.005; rare answerer 3.2 → 1.0 (shown) |
