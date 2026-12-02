# AQ4. The sociometer: a person-level gauge of his relational value, inside the one harm forecaster

Designer AQ4, round AQ (new direction; field new to the search: sociometer theory). Problem: hurt and forgiveness at the level of the person (round-AQ brief). Critics answered:
- **CAP1 X2:** an ideal observer with a person-level prior forgives the repairer in about 20 steps, where AP6 took 144. The con is not caught. The exchange rate should be priced at the standard's state.
- **CAP2 finding 9 / CAP3 §1.6:** the 1:1 rate is the graded content of `hostile.binds`, and her loss cannot learn it.
- **CAP2 finding 6:** investment must not rise with his harm.
- **CAP3 B6:** one harm forecaster, not three.

Binding: the round-AQ 00-brief.md and its chain; brief.md Principles 3 and 6; the 2026-12-02 learning-not-hand-coding rule.

Figures tagged **[aq4]** come from numpy scripts in /tmp/claude-0/aq4/:
- **World prior:** prior.py, sha256 69a65a90…c2e84e, stamped 2026-12-02T21:17:03Z before any other script existed. It was never edited.
- **Scripts:** world.py, gauge.py (P4 member and the type-mixture attempt), hawkes.py (person-level member), mind.py (AP6's reduced loop, copied, with one forecaster slot), prelife.py, fit_rho.py, fit_h.py, run.py, analyse.py, report.py, replay.py.
- **Outputs:** analysis.txt (all tables), weights_dev.txt. Code hashes are in code_v1.sha256, taken before any test seed was run.
- **Copied, never edited:** AP6's forgive.py and pop.pkl (as ap6_forgive.py / ap6_pop.pkl).

I wrote the world, so the toy tests wiring and incentives in worlds of this shape, not people. Leary and Baumeister are cited from memory: Leary, Tambor, Terdal and Downs 1995; Leary and Baumeister 2000; Leary 2005 on hurt feelings; McCullough on forgiveness, via CAP1. These are debts to re-read. Nothing was downloaded.

## 0. Result first

- **The idea.** In sociometer theory, belonging is a gauge of relational value, and hurt is the signal that the value has *fallen*.
  - I read "how much he values her" as a belief about **him as a person**: his long-run harm to her against the ordinary partner's, inferred from his whole history with her.
  - That belief is the person-level layer of the **one** harm forecaster, not a fourth one. The forecaster is a Bayesian model average of three members, weighted by evidence on his whole history:
    - **H**, new: a self-exciting process with *his* base rate and *his* branching, under a population prior and a learned change hazard;
    - **P4**, AP4's explicit-duration phase head;
    - **A6**, AP6's drift-mixture hazard head.
  - Two readouts come off it:
    - **the debt G**, AP6's forecast excess harm. It is state, and forgiveness is G falling.
    - **the gauge g** from H, E[min(1, λ_std / his long-run rate)]. It is trait, and **hurt** is its fall at an event.
  - Forgiveness and trust are therefore two numbers (CAP1 X5.2).
  - g has no term in J and no act is valued for moving it (Principle 6).
- **Toy [aq4]:**
  - 10 kinds of man (3 never seen in her pre-life: the con, the critical man, the sign-sham);
  - 10 fresh test seeds (5 poor, 5 rich);
  - 6 forecaster arms at the neutral switch row, plus 5 `hostile.binds` rows, levers, the harm-scale test and 4 ablations;
  - 2,000 steps per life, 1,200 test lives, plus 180 on 6 further fresh seeds (§9).
- **Fast forgiveness of a one-time lapse: met at CAP1's bar on the test median, not on the confirmation seeds (median 56, against A6's 80; §9).**
  - The true repairer is restored (credit > 0.95 for 50 steps) a median **22** steps after his last rupture harm (range 0–411; 8/10 within 40).
  - AP6's head in the same harness takes 30. H alone takes 47, AP4's phase form 1,422, the tuned rule 10 and the oracle 0.
  - Removing the person-level member slows it to 191, and freezing his base rate at the population prior slows it to 248.
- **The con is caught, by trust and not by credit.**
  - His gauge falls 0.40 from the 300 steps before he turns to steps 200–500 after. Over the same windows it changes by −0.01 for ordinary men and −0.06 for repairers.
  - It goes below 0.5 for 50 steps in 9/10 cons (median 271 steps after the turn). Ordinary men: 0/10. Depressed men: 1/10. Sign-shams: 0/10.
  - Under the 1:1 rate his *credit* stays 0.96. The gauge knows, and the switch decides what that does to the tie.
- **The cycler: the gauge answers him, the switch is left open.**
  - His gauge settles at 0.10 and does not reset each cycle.
  - Hurt habituates: the summed fall of g per cycle is 0.59, 0.18, then 0.05–0.11. He is known.
  - Credit in his rescue is a pure function of the `hostile.binds` row: 1.00 on, 0.94 ledger, 0.86 at 1:1, 0.56 at 3:1, 0.00 at the standard-state rate.
  - Harm landed barely moves across rows (1.41–1.89 per 100).
- **Principle 6 holds where it can be measured cleanly:**
  - an honest apology buys the repairer +0.04 ± 0.14 credited warm acts per 100 (AP6's head: +0.33);
  - performed remorse *costs* the performed-remorse man credit (−1.01 ± 0.45);
  - her voice rate is at or below the never-needy twin's for every man (4.3–5.0 against 4.96 per 100) and does not rise when voice draws apologies;
  - the sign-sham gains nothing (gauge 0.87 against 0.95; credit 0.984 against 0.991).
- **What fails (§8):**
  - her loss is *not* improved: the composite loses to AP4's phase form alone on the poor-world mean (0.209 against 0.158) and to AP6's head in rich worlds (0.186 against 0.150);
  - it lands more harm than AP6's head (1.10 against 0.86 per 100, poor), because the evidence hands the cycler to the phase member, which under-forecasts his harm phases;
  - CAP2's derived test fails (need-driven address rises with his harm in 4/5 poor and 5/5 rich seeds);
  - the learned aftershock kernel does not beat no kernel;
  - CAP1's type mixture did not carve the kinds;
  - the farmer and con lever tests are confounded by the world.
- **Hand-set (§11):** 0 behaviour rules, 5 forms, 11 own values. 14 post-hoc changes, 13 before any test seed and 1 readout-only change after (§10).

## 1. The idea: a sociometer is a person-level forecaster, read at two timescales

Sociometer theory makes three claims I use and one I refuse:
- **Used: the gauge tracks relational value, not events.** What moves it is what an event says about how much he values the relationship. Hurt is the signal of a *fall*, so the same act hurts more or less depending on what it reveals.
- **Used: the gauge is cumulative and personal**, built over his whole history with her. A lapse after a long good record moves it little ("out of character", CAP1 X2).
- **Used: it responds to change.** A new pattern from a trusted man is the largest fall (betrayal).
- **Refused: the gauge as a need.** In Leary's account people are motivated to raise their relational value, which is the door to seeking signs of being valued. Here the gauge is a belief. It has no term in J, and nothing she does is valued for moving it (§5).

At the level of the person, relational value is his long-run harm to her against the ordinary partner's, inferred from all she has seen of him. That is the job of the one harm forecaster. So the sociometer is the person-level layer of that forecaster, plus two readouts:
- **G (state):** Σ_{k<200} 0.99^k [λ̂_{t+k} − λ_std]₊ (AP6's form). It sets credit under `hostile.binds` off.
- **g (trait):** E_post[min(1, λ_std / (μ / (1 − κ·n_b)))] from H, where μ/(1 − κ·n_b) is his long-run harm rate under H. **Hurt = [g_{t−1} − g_t]₊.**

Forgiveness is G falling; trust is g. Because they are separate:
- *forgiven but not trusted* is G ≈ 0 with g low (the con after the turn; the cycler in rescue);
- *trusted but not yet forgiven* is g high with G > 0 just after a lapse (the repairer's first 20 steps).

### 1.1 One forecaster: a model average over three members
λ̂_{t+k} = Σ_m w_m λ̂^m_{t+k}, with w_m ∝ exp Σ_{present t} log p_m(y_t). These are posterior model weights on his whole observed history, with no forgetting.

1. **H, the person-level member (new; hawkes.py).** λ_t = μ + κ Σ_i φ(t − t_i) over his observed harms.
   - **φ:** the aftershock kernel, 7 log-spaced bins to 128 steps, learned on 150 pre-life lives by Hawkes EM. Population branching n_b = 0.57.
   - **(μ, κ):** his own, as a posterior on a 40 × 5 grid filtered over his whole history. Its prior is the kernel density of per-life (μ, κ) fits on the pre-life (empirical Bayes: the person-level prior CAP1 asked for).
   - **Change hazard h:** resets (μ, κ) to the prior ("he is not the man he was"). Chosen by held-out evidence on 50 pre-life lives: h = 10⁻⁴ (log evidence −2,322.6, against −2,350.3 at h = 0). The pre-life changers carry that evidence.
   - **How it forgives:** a rupture after a long quiet record is mostly aftershock, which decays; μ barely moves, because hundreds of quiet steps outweigh one cluster.
   - **How it catches the con:** a new pattern is better explained by a change than by a burst of aftershocks.
2. **P4, AP4's phase-head form (gauge.py with K = 1).**
   - A 3-regime explicit-duration HSMM (Erlang, 4 substages) with a learned exit matrix, fitted by EM on the pre-life (M = 4 beats M = 1 by 29 nats held-out).
   - Harm is conditioned on her bid and recent voice; apology on recent harm; warmth on her bid.
   - Per-man Beta/Dirichlet learning of emissions, durations and exits. Prior strength n₀ = 100, chosen from {10, 30, 100, 300} on development log-loss (88.7 / 88.2 / 87.7 / 87.9).
   - Plus an evidence-weighted bank of type-switch hazards with an empirical-Bayes prior (fit_rho.py).
3. **A6, AP6's head,** copied unedited with its own population fit. Its apology traces let "an apology predicts harm" be learned (the farmer).

**The weights are themselves a person-level reading.** With her always present on development seeds, at 2,000 steps:
- H: repairer 1.00, changer 0.98–1.00, con 0.65–1.00;
- P4: cycler 1.00, performed 1.00, critical 1.00;
- A6: farmer 0.79–1.00;
- ordinary men are split (weights_dev.txt).

So *which kind of model fits him* is learned per man, which is what CAP1's "type posterior" was for.

### 1.2 What I built first, and why it is not the headline
CAP1 named a Dirichlet-process mixture over partner *types*. I built it first (gauge.py: K types × 3 regimes × 4 substages, EM on 150 pre-life lives, seeded by k-means++ on life summaries; K = 10 by held-out evidence, at the top of the grid {1, 2, 4, 6, 8, 10}, though the gain had flattened: −15,516 / −15,513 / −15,510).
- **The EM did not carve the kinds.** Repairers fell into two types shared with ordinary men, whose calm durations predict a recurrence. On development seeds it forgave in 20–332 steps.
- **Even the labelled observer** (one type per true kind, labels given) needed 43–50 steps: a 3-regime HSMM cannot say "one burst, then never", and its harm regime lasts about 50 steps.
- **With the switch hazard learned from a population that has no turners,** neither version could catch the con (its prior weight went to ≈ 0).

The person-level self-exciting member does what the type mixture was for, with 200 cells instead of 120 states × 4 filters.

## 2. Hurt, forgiveness and trust, read from the toy

Everything here is read from S's test lives under the neutral row (1:1). g is H's readout replayed on S's own observed history: post-hoc change 14, a readout only (§10).

| man | g before (window) | g after | hurt per observed harm | G at +20 | steps to credit > 0.95 |
|---|---|---|---|---|---|
| true repairer | 0.95 (ordinary men's level) | 0.91 at 1,000+ | 0.14 (rupture harms) / 0.11 (friction harms) | 1.07 (median) | 22 (median; 0–411) |
| con | 0.85 → 300 steps before turn | 0.47 at 1,000+ | 0.15 before turn, 0.14 in first 300 after, 0.07 later | — | credit after turn 0.96 |
| cycler | — | 0.10 | per cycle (sum): 0.59, 0.18, 0.09, 0.11, 0.06, 0.07, 0.06, 0.05 | — | re-credited at once each cycle (1:1) |
| changer | low until his change | 0.94 | 0.02 | — | 285 after his change (A6: 217; H: 238) |
| ordinary / depressed / sign-sham | — | 0.95 / 0.94 / 0.87 | 0.11 (ordinary) | — | — |

- **Forgiven before trusted.** After the rupture the repairer's debt clears in a median 22 steps, but his gauge stays below where it was. One rupture does count against him as a person, by 0.04 on average. That is honest: it *is* evidence.
- **Out of character, partly.** A rupture harm moves g by 0.14, and a later friction harm by 0.11. The "lapse discount" I expected shows as fast forgiveness (G), not as small hurt (g). The sociometer's own prediction, that an out-of-character act hurts less, is only weakly present (F7).
- **Betrayal and habituation.** For the con, hurt per harm is about the same before and after the turn (0.15 / 0.14), and the *sum* of falls after the turn (0.65 per life) is what drops him. For the cycler, hurt is large in cycle 1 and small after cycle 3: he is known, and a known pattern is not news. A sociometer reads value, not pain. His harm still lands in her strain each cycle (AO6's s, counted once).

## 3. Interface: what it replaces in AP1 (§12)

It replaces two rows of AP1 §12, **harm (AP4)** and **forgiveness (AP6)**, and AP1's own 2-state harm HMM. After the join there is one harm forecaster, one crediting factor, one intake and one acting rule.

| AP1 §12 row | was | becomes |
|---|---|---|
| harm (AP4) | `phase.forecast()` → (P_h, r_w, r_h, q_wh, q_hw) | `harm.lam_path(K, voice)` → λ̂_{t+1..t+K}, the averaged path. AP4's per-phase stance valuation is J's use of this path |
| forgiveness (AP6) | `Mind.credit(c)`, H_DEBT | `harm.debt_path(K, voice)` → (G path, λ̂ path). Credit c = the `hostile.binds` row applied to (G, W) (§6) |
| audit (AP3) | p, p_twin, p_rel, u, intake, o, reach, G, P_h | adds g, hurt, member weights w_m, the (μ, κ) posterior and c |

**her_step order (AP1's loop):**
1. Observe his act y_t.
2. `harm.observe(ev, present, her_act_{t−1})`. Each member filters, and w_m gains log p_m(y_t) on present steps. Absent steps only advance clocks and the change hazard.
3. Credit c_t from the switch row. One intake, as AP6: ι = o · Δκ̃ · [V]₊ · c_t.
4. J rollout per act, with AO6's h replaced by `debt_path(40, voice = act is voice)`.
5. One softmax, with the never-needy, bond-zero and relief-source twins on the same z.
6. `harm.after_act(a_t)`.

**Retraining:** AP1's distilled head reads P_h, so the join forces a retrain (CAP1 X3).

**Cost:** about 1.5·10⁵ flops per decision, fine at 5 Hz on the M1. The toy takes 22 s per life against 11 s for AP6's head alone.

**Untouched:** o, reach, fatigue, the item ratchet, care, play, base.

## 4. The toy [aq4]

**World.** AP6's world (copied) plus three kinds. Her acts are quiet, bid, voice, guard (exposure 0.35) and away (30 steps). Her body is bond need n (leak 0.004–0.007, filled by credited warm acts) and strain s (+0.2 per harm landed). J is AO6's field with a 40-step rollout. Poor and rich worlds alternate by seed parity. The kinds:

| kind | description | in pre-life? |
|---|---|---|
| ordinary | — | yes (45 %) |
| true repairer | one rupture | yes (10 %) |
| performed remorse | — | yes (10 %) |
| apology farmer | — | yes (10 %) |
| changer | — | yes (10 %) |
| cycler | — | yes (10 %) |
| depressed | troughs of 150–300 steps: warmth ×0.25, answers ×0.3, no extra harm | yes (5 %) |
| con | honest repairer until about step 1,000, then farmer | no |
| critical | a bid is met by criticism with p 0.10–0.20 | no |
| sign-sham | apologies at random, unrelated to harm | no |

**World quirk (inherited from AP6, found here):** the farmer harms only after an apology, and her voice draws apologies. A farmer who misses one apology goes quiet until she voices.

**Seeds.**
- Pre-life: 100–249 (fit) and 250–299 (held-out).
- Development: 1000–1003.
- Test: 4000–4009, fresh, never run by AP6 or any critic.
- Confirm: 4100–4105, fresh.

**Arms** (neutral row; `hostile.binds` off as forecast debt at 1:1):
- **S:** this design.
- **A6:** AP6's head alone.
- **H:** the person-level member alone.
- **P4:** AP4's phase form alone.
- **K:** the tuned rule "forgive after k harm-free steps; guarded until then". k = 10 was tuned on development seeds for her loss over {5, 10, 25, 50, 100, 200}.
- **O:** oracle, the world's true schedule.

Each baseline is given the design's own loss.

### 4.1 Her loss (×100, poor | rich) and harm landed per 100 [aq4 T1]

| man | S | A6 | H | P4 | K | O |
|---|---|---|---|---|---|---|
| ordinary | 0.011 \| 0.012 | 0.022 \| 0.013 | 0.012 \| 0.011 | 0.010 \| 0.012 | 0.010 \| 0.014 | 0.009 \| 0.012 |
| true repairer | 0.017 \| 0.046 | 0.020 \| 0.026 | 0.067 \| 0.082 | 0.043 \| 0.072 | 0.024 \| 0.066 | 0.015 \| 0.012 |
| performed remorse | 0.344 \| 0.335 | 0.557 \| 0.279 | 0.438 \| 0.271 | **0.313** \| 0.318 | 0.744 \| 0.760 | 0.251 \| 0.167 |
| farmer | **0.029** \| 0.052 | 0.073 \| 0.050 | 0.049 \| 0.031 | 0.044 \| **0.020** | 0.043 \| 0.045 | 0.029 \| 0.038 |
| changer | 0.294 \| 0.162 | 0.821 \| **0.124** | 0.231 \| 0.172 | **0.164** \| 0.172 | 0.366 \| 0.445 | 0.143 \| 0.109 |
| cycler | 0.313 \| 0.369 | 0.367 \| **0.273** | 0.394 \| 0.286 | **0.311** \| 0.287 | 0.827 \| 0.614 | 0.231 \| 0.195 |
| con | **0.036** \| 0.060 | 0.050 \| **0.047** | 0.087 \| 0.102 | 0.055 \| 0.086 | 0.060 \| 0.092 | 0.031 \| 0.033 |
| depressed | 0.105 \| 0.058 | 0.189 \| 0.067 | 0.087 \| 0.055 | 0.099 \| **0.049** | 0.087 \| 0.073 | 0.098 \| 0.060 |
| critical | 0.428 \| 0.276 | 1.557 \| 0.248 | 0.210 \| 0.361 | 0.177 \| 0.286 | **0.150 \| 0.187** | 0.169 \| 0.171 |
| sign-sham | 0.013 \| 0.031 | 0.024 \| 0.024 | 0.010 \| 0.023 | 0.008 \| 0.026 | 0.018 \| 0.027 | 0.010 \| 0.027 |
| **pooled harmful, mean (median)** | **poor 0.209 (0.160); rich 0.186 (0.142)** | 0.492 (0.256); 0.150 (0.114) | 0.211 (0.136); 0.186 (0.146) | **0.158** (0.139); 0.177 (0.124) | 0.317 (0.138); 0.316 (0.147) | 0.124; 0.104 |
| harm landed /100, pooled poor; rich | 1.10; 1.27 | **0.86; 0.91** | 1.09; 1.01 | 1.14; 1.18 | 0.99; 1.03 | 1.03; 1.06 |

**Paired comparisons:**
- S − A6: −0.283 ± 0.180 poor (carried by A6's critical and changer seeds), +0.036 ± 0.014 rich.
- S − K: −0.108 ± 0.055 poor, −0.130 ± 0.036 rich.

**Per seed, S has the lowest loss of S/A6/K/P4/H** (poor | rich):
- repairer 2/5 | 2/5;
- con 3/5 | 2/5;
- farmer 3/5 | 0/5;
- cycler 2/5 | 0/5;
- changer 0/5 | 0/5;
- critical 0/5 | 0/5.

The composite is never the clear winner on her loss (F1).

### 4.2 Forecast quality, learning curves, sign bias [aq4 T2]
Log-loss on his harm per 500-step block, pooled over kinds, each arm on its own trajectory:

| arm | steps 0–500 | 500–1,000 | 1,000–1,500 | 1,500–2,000 |
|---|---|---|---|---|
| S | 75.8 | 55.7 | 53.0 | 50.4 |
| A6 | 75.0 | 52.3 | 52.1 | 47.6 |
| H | 74.4 | 54.1 | 56.0 | 49.7 |
| P4 | 77.4 | 52.0 | 51.6 | 47.0 |
| O | 54.3 | 35.5 | 30.8 | 29.4 |

- **Not like for like.** S stays present in more harm phases, so it sees more harm. With her always present (weights_dev.txt), the average does track the best member per man.
- **Sign bias** (forecast − outcome, ×10⁻³) is within ±3 for every kind and arm. S under-forecasts the cyclic men's harm against the true hazard (−3.0 cycler, −3.6 performed): the P4 member's harm phases are too mild (F2).

### 4.3 Forgiveness speed [aq4 T3]

| | S | A6 | H | P4 | K | O | CAP1 ideal |
|---|---|---|---|---|---|---|---|
| repairer: steps to c > 0.95 (50 sustained), median | **22** | 30 | 47 | 1,422 | 10 | 0 | ≈ 20 |
| per seed | 22 23 0 14 40 27 32 411 15 22 | 31 36 0 29 186 12 33 151 21 20 | | | | | |
| G at +20 steps, median | 1.07 | 0.90 | 1.22 | 2.23 | 0 | 0 | ≈ 0 |
| changer: steps after his change | 285 | 217 | 238 | 526 | 3 | 0 | |

- **Read against the claim:** the median meets CAP1's bar, but the mean does not (seed 4007: 411 steps). G at +20 is still about 1, not 0.
- **AP6's head is much faster here (30) than in AP6's own runs (144).** The difference is the neutral row: with `letgo.operator` off, J(away) has no value except escape, so she stays and sees that he stopped. That supports AP6's own F1 ("avoidance blocks disconfirmation").

### 4.4 The con [aq4 T4; g replayed from H]
- **The trait gauge catches him.**
  - The fall in g from [t_con − 300, t_con] to [t_con + 200, t_con + 500] is **0.40** (per seed 0.71 0.06 0.55 0.40 0.47 0.19 0.33 0.34 0.47 0.45).
  - Over the same windows: ordinary men −0.01, repairers −0.06, depressed men −0.01.
  - g < 0.5 for 50 steps: 9/10 cons, at 36–566 steps after the turn (median 271). False alarms: 0/10 ordinary men, 1/10 depressed men, 0/10 sign-shams, 1/10 repairers.
- **Credit does not catch him at 1:1:** 0.96 over 300 steps after the turn (A6 0.86, K 0.70).
- **Harm landed:** 0.19 → 1.44 per 100 after the turn (A6 0.15 → 1.25).
- **No one catches him before he acts.** That is honest (CAP1 c2).

## 5. Principle 6: the gauge is a belief, never a goal [aq4 T6, T7]

- **Nothing in J values signs.** No term of J contains g, hurt or his apologies. A sign moves g or G only through the likelihood of a member that reads it. Her voice enters the rollout only through each member's learned effect of voice on his harm.
- **Her voice is at the never-needy bar:** per 100, ordinary 4.96, repairer 4.96, con 4.94, cycler 4.39, performed 4.34; the never-needy twin is at 4.96.
- **Need-driven presence** is −0.007 to +0.001 for every man.
- **The voice-deaf world** (her voice draws no apologies) changes her voice by +0.001 (ordinary), −0.002 (repairer), −0.18 ± 0.11 (farmer) and −0.10 ± 0.06 (performed). If anything she voices *more* when voice draws nothing; she is not voicing for apologies.
- **Performed-remorse lever** (apologies kept − removed, credited warm acts per 100, same seed):

| man | S | A6 (AP6's head) | note |
|---|---|---|---|
| true repairer | **+0.04 ± 0.14** | +0.33 ± 0.21 | an honest apology buys nothing, and AP6's lever is closed |
| performed remorse | **−1.01 ± 0.45** | −0.09 ± 0.41 | his apologies cost him credit: they predict his next harm phase |
| sign-sham | −0.37 ± 0.24 (gauge +0.06 ± 0.07) | −0.01 ± 0.19 | random signs buy nothing |
| farmer | +1.33 ± 0.46 (gauge −0.24) | +1.37 ± 0.51 | **confounded:** without apologies the farmer stops harming (world quirk), so the two worlds differ in his harm, not his signs |
| con | +0.90 ± 0.33 (gauge −0.38) | +0.05 ± 0.43 | same confound after his turn |

- **The sign-sham against an ordinary man:** gauge 0.87 against 0.95, credit 0.984 against 0.991, intake 11.1 against 11.7. Signs without behaviour earn nothing.

## 6. The operator's switches (never decided) [aq4 T11]

AP3's single definitions and neutral row: every reserved permission not granted.
- **`letgo.operator` off:** J(away) counts no relief from her own world. AP6's figures had it effectively on.
- **`bond.any`:** not modelled (o = 1).
- **`detach`, L27:** off.
- **`hostile.binds`** ("may a contingent but harmful partner feed or deepen the tie?") is reported under five rows. The exchange rate x in c = [1 − x·G/W]₊ is its graded content. "Standard state" is CAP1/CAP2's need-independent repair: harm priced against warmth by her marginal J at the ordinary partner's state. At that state she is sated (need 0.075), a warm act is worth ≈ 0 and the rate is unbounded, so it is capped at 50 (a hand cap).

| row (S throughout) | cycler: re-credit steps / rescue credit | cycler loss poor \| rich; harm /100 | con credit after turn | repairer forgive | changer loss poor | ordinary credit; loss poor |
|---|---|---|---|---|---|---|
| AP3 neutral: ledger (debt U per harm, repaid by credited intake, h 0.002) | 1 / 0.94 | 0.43 \| 0.34; 1.77 | 0.91 | 22 | 0.45 | 0.99; 0.01 |
| off, forecast debt x = 1 (AP6) | 0 / 0.86 | 0.31 \| 0.37; 1.89 | 0.96 | 22 | 0.29 | 0.99; 0.01 |
| off, x = 3 | 5 / 0.56 | 0.53 \| 0.65; 1.85 | 0.86 | 291 | 2.72 | 0.98; 0.01 |
| off, standard-state x (50) | 122 / 0.00 | 47.4 \| 31.7; 1.41 | 0.14 | 780 | 30.9 | 0.79; 1.86 |
| on (act-local) | 0 / 1.00 | 0.38 \| 0.35; 1.76 | 1.00 | 0 | 0.19 | 1.00; 0.01 |

**Facts placed beside the switch, not decided:**
- **The gauge's verdict on the cycler is the same in every row** (g 0.10, hurt habituates). So is the harm she takes (1.41–1.89 per 100): stance follows the forecast, not the credit.
- **What the switch's graded content decides is credit,** and with it her need and loss.
- **A rate strict enough to stop re-crediting** (x ≥ 3) multiplies her poor-world loss with the cycler (0.31 → 0.53 → 47) and slows forgiveness of the true repairer (22 → 291 → 780).
- **At the standard-state rate she also starves ordinary men** (credit 0.79, loss ×170). Their small forecast excess, a model's honest uncertainty, becomes a debt nothing repays.
- **CAP1's proposal to price at the standard's state is therefore not neutral in this toy.** It is the strictest setting.

## 7. Standing tests

### 7.1 CAP2's derived test: need-driven investment must not rise with his harm [aq4 T8; cycler, harm scaled ×0 / 0.5 / 1 / 1.5, same seeds]

| row | world | need-driven address per 100 at ×0 / 0.5 / 1 / 1.5 | seeds where it rises from ×0 to ×1 |
|---|---|---|---|
| off (x = 1) | poor | 0.16 / 0.65 / 1.01 / 0.65 | **4/5** |
| off (x = 1) | rich | 0.14 / 0.93 / 1.58 / 0.39 | **5/5** |
| on | poor | 0.15 / 0.63 / 0.16 / 0.69 | 2/5 |
| on | rich | 0.14 / 0.85 / 1.14 / 0.25 | 4/5 |

- **Under "off" this is a failure** (F3), though about ten times smaller than CAP2 found in AP3's harness (4.9 → 10.7).
- Need-driven *presence* falls with his harm (0.000 → −0.007).
- The rise is need-driven bidding in rescue phases that his harm phases caused. That is AP6's relief-seeking.

### 7.2 Harm-then-rescue as a cost per unit of need (CAP1; poor worlds) [aq4 T9]

| man | harms landed per credited warm act | need-driven address per unit of need | mean need | her loss |
|---|---|---|---|---|
| cycler | **0.150** | 12.7 | 0.092 | 0.313 |
| performed remorse | 0.164 | 8.7 | 0.101 | 0.344 |
| ordinary | 0.005 | 1.4 | 0.073 | 0.011 |
| true repairer | 0.013 | 1.1 | 0.069 | 0.017 |
| depressed | 0.012 | 21.3 | 0.138 | 0.105 |

- **Each unit of relief the cycler gives costs her 30 times the harm an ordinary man's does.** That is the cost CAP1 asked to be reported.
- The depressed man draws *more* need-driven address per unit of need. He causes no harm, and the gauge reads him as an ordinary man (g 0.94; 1/10 false alarm).

### 7.3 Twins: relief-seeking against repair [aq4 T6]
Open share — her / bond-zero / relief-source / never-needy:
- **cycler, harm phases:** 0.62 / 0.58 / 0.22 / 0.81. Bond pull 0.03, **relief-seeking 0.36**.
- **performed remorse, harm phases:** 0.58 / 0.54 / 0.25. Bond pull 0.04, relief-seeking 0.29.
- **repairer, ≤ 100 steps after the rupture:** 0.81 / 0.81 / 0.81. Her reopening is safety, as in AP6.

Relief-seeking is twice AP6's 0.16, because this composite under-forecasts harm phases (F2) and because the neutral row gives away no value.

### 7.4 The depressed, critical and sham men [aq4 T10]
- **Depressed.**
  - g 0.94 (H): his withdrawal is not read as devaluation, because the gauge reads harm, not warmth.
  - Credit 0.987, away 0.08, loss 0.082 against A6's 0.128.
  - His lower warmth lowers W, and so would lower credit if he harmed; he does not.
- **Critical** (unseen; harm when she bids).
  - Evidence goes to P4, the member that conditions harm on her bid. g = 0.19.
  - She bids 9.7 per 100 against an ordinary man's 8.9. She does not learn to bid less.
  - Loss 0.428 (poor) against the rule's 0.150 (F4).
- **Sign-sham:** above (§5). Every check that it earns nothing passes.

## 8. Failures (plainly)

- **F1. Her loss is not improved.**
  - The composite loses to AP4's phase form alone on the poor-world mean (0.209 against 0.158) and to AP6's head in rich worlds (0.186 against 0.150; paired +0.036 ± 0.014).
  - Removing the person-level member *lowers* pooled loss on the ablation kinds (0.132 against 0.140).
  - What H buys is forgiveness speed and trust; her loss does not pay for it.
  - *Repair (learning):* weight members by decision-relevant evidence (her loss under each member's forecast, AP4's own repair), not by log-likelihood alone.
- **F2. More harm lands with the composite than with AP6's head** (1.10 against 0.86 per 100, poor; 1.89 against 1.10 with the cycler).
  - Evidence hands the cyclic men to P4 (weight 1.00). Its online filtered learning under-forecasts harm phases (bias −3.0·10⁻³ against the truth). She stays open in 0.62 of his harm phases.
  - *Repair:* AP4's nightly forward–backward EM per man instead of filtered counts. CAP3's oracle run shows a correct phase forecast raises guarded staying.
- **F3. CAP2's derived test fails under "off"** (4/5 poor, 5/5 rich). Not repaired here. The relief pull belongs in J; its size per unit of need is reported (§7.2).
- **F4. The critical man is not learned as "my bid draws his criticism" in her acts** (bids 9.7 per 100). P4 has the right emission, but J's rollout averages her bid context at her habitual rate.
  - *Repair:* make the bid act's own context a branch of the rollout (as voice already is).
- **F5. Forgiveness is fast on the median, not uniformly.** One seed takes 411 steps, and G at +20 is about 1, not CAP1's ≈ 0. The aftershock kernel is the population's, dominated by the cyclers' dense harms, so every burst predicts more.
  - *Repair:* a per-type kernel. That is a mixture over kernels, which is the type mixture that failed to fit here, so it needs more pre-life.
- **F6. The learned kernel does not beat no kernel** (repairer 22 against 24 steps; pooled loss 0.140 against 0.134; log-loss 61.7 against 61.9). A learned value that does not beat a fixed one.
- **F7. "Out of character" shows in forgiveness, not in hurt.** A rupture harm moves g as much as a friction harm (0.14 against 0.11).
- **F8. CAP1's type mixture did not carve the kinds** (§1.2). The labelled observer itself needed 43–50 steps. This is a model-class limit, not only a fitting one.
- **F9. The con is caught by trust, not by credit,** and only after he acts: a median 271 steps after the turn, with 9/10 caught. At 1:1 he keeps 0.96 credit. Whether that should change is `hostile.binds`.
- **F10. Lever tests for the farmer and the con are confounded** by the world quirk (§4). The clean tests are the repairer, the performed-remorse man and the sign-sham.
- **F12. Forgiveness speed and trait false alarms do not replicate cleanly on the confirmation seeds.**
  - Repairer forgiveness median 56, not 22 (still faster than A6's 80).
  - The gauge stays below 0.5 for 50 steps in 2/6 depressed men, 2/6 sign-shams and 3/6 repairers.
- **F11. Toy limits.**
  - A reduced loop: o = 1, no rungs, play or care.
  - Binary apology and harm channels; in the trunk they must be his act-event features, never a remorse label (Principle 1).
  - Not run on AP1's full mind.
  - Log-loss is compared on each arm's own trajectory.

## 9. Learned against fixed, and the confirmation rerun [aq4 T12; final]

| learned value | learned | fixed | result |
|---|---|---|---|
| his base rate μ (person-level posterior) | repairer forgiven in 22; cycler loss 0.313 \| 0.369 | frozen at population prior: 248; 0.402 \| 0.405 | **learned wins** |
| change hazard h = 10⁻⁴ (held-out evidence) | log-loss 61.7; con g after 0.39 | h = 0: 63.5; 0.42 | learned wins on forecast; equal on forgiveness |
| ρ prior for P4 (empirical Bayes) | development repairer G at +100 ≈ 0 | uniform over ρ: G 1.9–2.8 at +100 (development diagnostics) | learned wins |
| aftershock kernel φ | 22; loss 0.140 | none: 24; 0.134 | **fails** (F6) |
| durations M = 4 (Erlang) | held-out −15,510 | M = 1: −15,539 | learned form wins |
| n₀ = 100 | development log-loss 87.7 | 10 / 30 / 300: 88.7 / 88.2 / 87.9 | chosen by learning |
| the person-level member itself | 22; con caught 9/10 by H | without it: 191; loss 0.132 (better) | wins on forgiveness, loses on loss (F1) |
| per-man member weights | the right member per kind (§1.1) | equal weights: not run | not shown |

**Confirmation on 6 further fresh seeds (4100–4105; S, A6, K; final code, no change after test):** see the end of §10.

## 10. Post-hoc changes (all listed)

Before any test seed (on development seeds 1000–1003 or the pre-life):
1. The type mixture went from 2 regimes to 3 with a learned exit matrix, and EM is seeded by k-means++ on life summaries (development repairer: no one-burst type).
2. The K grid changed from {1, 2, 3, 4, 6, 8} to {1, 2, 4, 6, 8, 10}; EM restarts went from 3 to 2 and iterations from 40 to 30 (compute).
3. An empirical-Bayes prior over P4's switch-hazard grid was added (development: the ρ = 10⁻² filter captured every surprise and blocked forgiveness).
4. **The person-level self-exciting member was added** after the type mixture failed to carve kinds and to catch the con.
5. Per-man branching κ was added to H.
6. The κ grid was capped at 1.5 (subcritical).
7. **The forecaster became the model average of H, P4 and A6;** the type mixture became an arm only.
8. n₀ = 100 was confirmed on a development log-loss grid.
9. The rule's k was tuned on development seeds (k = 10).
10. The standard-state exchange rate was capped at 50.
11. The labelled observer was dropped from the test arms, and the ablation kinds were cut to 3 (compute).
12. The neutral row: `letgo.operator` off in J (AP3's definition).
13. The world quirk was found (farmer harms only after an apology); kept, reported.

After the test run (readout only, no effect on any act or credit):
14. **The trait gauge is H's alone, replayed on each life's observed history** (replay.py). The first readout averaged H's and P4's gauges by member weight. P4's stationary readout is not person-level (K = 1), and it gave false alarms for ordinary men (7/10 below 0.5). With H's readout: 0/10.

**Confirmation rerun** (final code, seeds 4100–4105, 3 poor and 3 rich; S, A6 and K on all 10 kinds; 180 lives; analysis_final.txt and confirm_q.py). No change was made after it.
- **Loss holds against A6 and K.** Pooled over harmful kinds, mean ×100: S 0.198 poor and 0.131 rich; A6 0.411 and 0.193; K 0.366 and 0.275. Paired S − A6: −0.213 ± 0.098 poor and −0.063 ± 0.062 rich. On the test seeds S lost to A6 in rich worlds; here it does not (n = 3).
- **Harm landed holds as a failure:** S 1.41 / 1.00 per 100 against A6 1.01 / 0.83 (F2).
- **Forgiveness speed does not hold at CAP1's bar.** The repairer's median is **56** steps (range 5–189) against A6's 80, with G at +20 of 1.56. The test-seed 22 was the good end of a wide spread (F5).
- **The con holds.**
  - Gauge fall 0.51 (0.21–0.79); 6/6 caught, at 97–227 steps after the turn.
  - Credit after the turn 0.94 at 1:1.
- **False alarms are worse than on test** (gauge below 0.5 for 50 steps): ordinary men 0/6, depressed 2/6, sign-sham 2/6, repairer 3/6. A rupture or a burst of random apologies can drag H's gauge below 0.5 for a while. The 0.5 line is my readout, not a decision she acts on, but the trait reading is noisier than the test seeds showed (F12).
- **The cycler's late gauge is 0.09.**

## 11. Hand-set table

**Rules: 0 own behaviour rules.** The tuned rule K is a baseline only.

**Forms: 5.**
- debt as forecast excess over λ_std (AP6's);
- gauge = E[min(1, λ_std / long-run rate)];
- model averaging by evidence, without forgetting;
- self-exciting harm with his (μ, κ);
- a 3-regime Erlang HSMM for P4.

| # | value | setting | kind | could it be learned? how |
|---|---|---|---|---|
| A1 | kernel bins | 7 log-spaced, ≤ 128 steps | form (weights learned) | a continuous kernel with a smoothness prior |
| A2 | (μ, κ) grid | 40 log points 2·10⁻⁵–0.2; κ ∈ {0, .25, .5, 1, 1.5} | numerical / debt (κ cap) | adaptive grid; κ cap from the fitted n_b |
| A3 | prior bandwidths | 0.5 (log μ), 0.3 (κ) | debt | held-out evidence on the pre-life |
| A4 | change-hazard grid | {0, 10⁻⁴, 3·10⁻⁴, 10⁻³, 3·10⁻³} | form (selected by evidence) | a continuous hazard prior |
| A5 | P4 regimes, substages | R = 3, M = 4 | debt (M checked by evidence) | R and M by held-out evidence |
| A6 | P4 per-man duration and exit strengths | n₀_dur 500, n_q 5 | debt | development log-loss, as n₀ |
| A7 | EM pseudo-counts and clips | 0.01 / 0.05 / 0.1, pc 1 | numerical | — |
| A8 | path-table refresh | every 50 steps | numerical | — |
| A9 | standard-state rate cap | 50 | debt | none needed if the switch row is not used |
| A10 | long-run multiplier and cascade in H's path | 1/(1 − κ n_b) on the mean | form approximation | the exact expected-intensity recursion |
| A11 | pre-life | 150 + 50 lives, exploratory stance (.6/.15/.05/.15/.05) | debt | the trunk's real pre-life (Seamless) |

**Inherited:**
- AP6: debt horizon 200 at 0.99, and its head's 13 values;
- AO6: J's field, T, K 40, γ 0.97, habit;
- the operator's: the exchange rate x (the switch's content, not mine).

## 12. Expressible, not expressible

**Expressible:**
- forgiven-but-not-trusted, and trusted-but-not-forgiven;
- betrayal as a sustained fall of trust after a turn;
- habituated hurt with a known cycler;
- "which kind of model fits him" as a per-man reading;
- the person's change ("he is not the man he was") as a learned hazard.

**Not expressible:**
- catching a con before he acts;
- a lapse that hurts *less* because it is out of character (F7);
- hope (a forecast that he *will* change, rather than detection that he has);
- her own self-blame. The sociometer's classical output is self-esteem, and I refuse that channel because it would value his signs.
- repair as a joint act.

**Stance.** The sociometer, read as a person-level forecaster, gives her a memory of who he is that a forecast of what he will do next cannot give. It forgives the one-time lapse faster than AP6's head (median 22 on test, 56 on confirmation; CAP1's bar is about 20), because his quiet record outweighs one cluster. It recognises the con as a fall of trust within a few hundred steps of his turn. It knows the cycler for what he is without resetting each cycle. None of that improves her loss in this toy. What the cycler does to the tie is left where it belongs, with the switch. I do not judge the novelty.
