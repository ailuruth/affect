# AQ5. Ecological rationality: a learned toolbox inside the one harm forecaster

Designer AQ5, round AQ (new direction). The field is new to the search:
- ecological rationality and the adaptive toolbox (Gigerenzer, Todd);
- Brighton's bias–variance account of heuristics;
- learned strategy selection (Rieskamp and Otto's SSL; Lieder and Griffiths' rational metareasoning).

**Problem.** A tuned one-cue rule beats the learned mind in some places:
- "guard k steps after a harm" on the irregular cycler and in the first 300 steps of a life (AP4 F1);
- a tuned baseline wins her own need with real men (AP1 §4.4).

The job is to explain when and why, and to build how she learns which strategy to use. That has to be learned selection, not a hand-coded switch between hand-coded rules.

**Binding:** round-AQ 00-brief.md and its chain; AP1 §12 (interface); AP4; CAP1–3; brief.md Principles 3 and 6; the learning-not-hand-coding rule.

**Figures tagged [aq5]** come from numpy scripts in /tmp/claude-0/aq5/ and /tmp/claude-0/aq5/v2/ (prior.py, mind_base.py, mind.py, run.py, fit_eb.py, ana.py, kstar2.py). AP4's code was copied there; /tmp/claude-0/ap4 was only read.

**Hashing:**
- **World prior** (prior.py sha256 94eef378…cbf29) was hashed at 21:16:26Z, before any AQ5 run. It was never edited.
- **Final code and the population fit** (mind.py 61c73c19…, mind_base.py db6f1af7…, run.py f11db14d…, eb_prior.json d6798b99…) were hashed at 22:43:18Z, before the first test life. They are listed in code_final.sha256.

**Seeds:**
- development: poor 0–5, rich 100–101;
- population (label-free fits): poor 90–97, rich 190–193;
- test: poor 70–79, rich 170–173;
- fresh: poor 80–85, rich 180–181, run last.

1,256 lives of 3,000 steps were run: 496 development, 96 population, 544 test, 120 fresh. I wrote the world, so the figures test wiring and incentives, not people. Sources are cited from memory and are debts to re-read. Nothing was downloaded.

---

## 0. Result first

**The idea.** A one-cue rule is not a rival to the learned mind. It is a member the mind lacked.
- The one forecaster of his harm becomes a small **toolbox** of four learned members:
  - CP, his recent rate (AO6);
  - PH, where he is in his cycle (AP4's phase head);
  - **EV**, how long since his last harm: one cue predicting both his next harm and his warmth (the rule's cue, learned);
  - **BC**, whether her own bid brings the harm (CAP2's repair for the critical man).
- She learns which member to trust from two things:
  - **evidence weighted by how much it moved her decisions** (AP4's proposal, run here);
  - a **prior by experience** fitted on a population of lives: which member predicts best after 300, 1,000 and 3,000 steps with a man.
- The weights change the forecast J reads, never the act. So there is still one acting rule (J into the one softmax) and one harm forecaster.

**Headline, poor worlds, test seeds 70–79** [aq5; paired; ± SE; "a/b" = design better in a of b seeds].

| Partner | design | tuned rule (k = 20) | AP4's head alone | per-life oracle selector | oracle forecaster |
|---|---|---|---|---|---|
| harm-then-rescue | **0.385 ± 0.018** | 0.547 (−0.162, 10/10) | 0.420 (−0.035, 9/10) | 0.374 (+0.005, 3/8) | 0.284 |
| cycler | 0.348 ± 0.033 | **0.321** (+0.028, **0/10**) | 0.356 (−0.007, 7/10) | 0.317 (+0.029, 0/8) | 0.239 |
| critical man | **0.408 ± 0.022** | 0.690 (−0.282, 10/10) | 0.487 (−0.080, 9/10) | — | — |
| real man | **0.158 ± 0.019** | 0.184 (−0.026, 10/10) | — | — | — |

**Fresh seeds 80–85** (poor, never run before; the hashed mind):

| Partner | design | rule | AP4's head | PH alone |
|---|---|---|---|---|
| harm-then-rescue | 0.403 | 0.564 (−0.161, 6/6) | 0.435 (−0.032, 5/6) | **0.381** (+0.022, 1/6) |
| cycler | 0.412 | **0.380** (+0.032, 1/6) | **0.380** (+0.032, 0/6) | 0.403 |
| critical | 0.552 (harms 24 /1,000) | 0.798 (−0.246, 6/6) | 0.551 (+0.001, 3/6; harms 116) | — |

On fresh seeds:
- the toolbox still beats the rule on harm-then-rescue and the critical man;
- it loses to the rule on the cycler;
- it **also loses to AP4's head on the cycler, and to PH alone on harm-then-rescue**;
- on the critical man it only ties AP4 in loss, while cutting his harm by 5×.

**Where the rule wins, and why (§1, §4):**
- **Early life (harm-then-rescue).** The rule leads in the first 300 steps (+0.080 ± 0.025; rule better in 8/10) and in the first 100 steps (0.65 against 0.91). The toolbox closes 79 % of AP4's early deficit (AP4 0.937 → 0.630; rule 0.550).
  - The cause is **ecological, not only statistical.** Her population prior says one harm is usually ordinary friction (EV's fitted prior: a small, fast-fading bump). The rule's k was tuned on men who mostly harm.
  - From step 100 the design is level with the rule; from step 300 it is ahead in 8/10 seeds, and by the last bin in 10/10.
- **The cycler.** The rule wins at every age past 1,000 steps (+0.041, 0/10 in 1,000–2,000). No member alone beats it. The per-life oracle selector only ties it: 0.317 against 0.318 on the same 8 seeds (−0.001 ± 0.009, 4/8).
  - So on the cycler the fault is the members, not the selection: none forecasts his harsh onsets. The oracle forecaster shows what is lost (0.239).
  - The rule's other advantage is a sticky stance: it guards 82 % of harsh phases against the design's 31 %, and pays less fatigue (0.115 against 0.140).
- **Her need with real men (AP1).** I reproduce AP1's mechanism with a mis-anchored answering prior: a tuned fixed-bid baseline then wins her need by 0.016 (7/10).
  - The toolbox removes the forecast bias (−0.104 → −0.002) and halves the need gap (+0.008).
  - The baseline wins need by buying it with fatigue: loss 0.219 against 0.158.

**Where the toolbox wins:**
- **the critical man:** BC's weight is 0.92 over the first 300 steps and 1.00 after; harms 34 against AP4's 120 per 1,000, so AP4's F2 is repaired in harm. The loss gain holds on the test seeds, not on the fresh ones;
- harm-then-rescue after the first 100 steps;
- the real man;
- rich worlds, where it leaves.

**Hand-set:** 0 own rules (AP4's 2 host rules inherited), 3 own forms, 14 own values (§10). **Failed checks: 14** (§9, F1–F14).

---

## 1. Why a tuned one-cue rule sometimes wins (stated before the test pass)

**Brighton's bias–variance account** (Gigerenzer and Brighton 2009; Brighton and Gigerenzer 2015, from memory). A forecaster's expected error is bias² + variance + noise.
- "Guard k steps after a harm" is a one-cue model: high bias (it ignores his cycle) and almost no variance (one number, k, tuned across many lives).
- The phase head is low bias and high variance: three emissions per regime, plus two 400-bin duration pmfs, all fitted on one man.
- So the rule wins where the head's variance exceeds the rule's bias. Four predictions follow.

| # | Where | Why the rule wins | Prediction | Found |
|---|---|---|---|---|
| R1 | the first weeks | small n: PH's durations are unidentified before two cycles | the rule leads early; a low-variance member closes most of it | **yes:** rule leads 0–300; EV closes 79 % of AP4's early gap |
| R2 | the irregular cycler | negative-binomial durations, so "where in his cycle" carries little and "time since his last harm" carries most | a time-since-harm member ties the rule | **no:** EV alone 0.343 against the rule's 0.318 on the same 8 seeds. The rule's edge is partly its sticky stance (§4.3) |
| R3 | a learned mind with a mis-set prior | a hand-set prior strength biases the forecast (AP1's reach −0.076; AP4's answers +0.125); a rule tuned on the outcome carries no such bias (Brighton's "bias bias") | a tuned baseline wins need; a prior-free member halves the gap | **partly:** bias removed, half the need gap closed (§6) |
| R4 | selection by predictive evidence | the BMA picks the better predictor, not the better controller (CAP2 O3) | decision-weighted evidence beats plain log-loss | **yes on 2 of 3:** harm-then-rescue −0.007 (7/8), critical −0.074 (7/8), cycler tie |

**A fifth cause, found in the test pass: the ecology of the prior (R5).**
- A heuristic is rational only relative to an environment (Todd and Gigerenzer).
- The rule's k = 20 was tuned on development men who mostly harm.
- Her population prior was fitted over eight kinds of men, five of whom harm rarely. There, one harm predicts little: EV's prior puts 0.55 on a bump of η 0.05 decaying with τ 5.
- So in the first 100 steps she reads his first harms as friction (trace in §4.2). The rule does not.
- Neither is wrong. They are adapted to different populations. For a one-user engine, that population is developmental data, not his life (§9, F2).

**How learning replaces the switch** (Rieskamp and Otto's SSL; Lieder and Griffiths, from memory). Keep a toolbox, give each strategy an expectancy, and choose by what each has earned in this ecology and context.
- Here the strategies are members of the one forecaster, so choosing changes the forecast and never the act.
- The expectancies live on two time scales:
  - the population's (prior by experience);
  - his (decision-weighted evidence in this life).
- The rule is not coded. Its cue is a learned member, EV, with its hazard and its answer table over that cue.

## 2. The design: an adaptive toolbox inside the one harm forecaster

### 2.1 Members
Each member forecasts, for each step k of the horizon:
- hb[k], harm if she bids;
- hn[k], harm if she does not;
- pb[k], P(answer | bid);
- pi[k], P(initiation).

| Member | Cue | Learned | Origin |
|---|---|---|---|
| CP | his recent rate | Beta heads over AO6's forgetting grid, anchored on the ordinary-partner standard | AO6 / AP4 (copied) |
| PH | phase of his cycle | AP4's two-regime explicit-duration head: filter, nightly EM over emissions and durations | AP4 (copied) |
| **EV** | steps since his last harm (age) | λ(age) = μ + (η − μ)·e^{−(age−1)/τ}, a posterior over a 60-cell (μ, η, τ) grid; answers and initiations as Beta counts over 7 age bins; forecasts by propagating the age distribution (a renewal recursion, so self-excitation is kept) | new: AP4's event-triggered member, plus "the same cue predicts his warmth" |
| **BC** | her own bid | P(harm \| bid) and P(harm \| no bid), each over the forgetting grid | new: AP4 F2 / CAP2 O2 |

### 2.2 Selection (the design's arm, `dec`)
- **Weights:** w_m(t) ∝ π_m(t)·exp(S_m(t)).
- **Evidence:** S_m(t) = Σ_s ω_s·log p_m(y_s), where:
  - y_s is all she saw at s: his harm when it reached her, his answer or initiation while present, his display;
  - p_m is member m's one-step predictive.
- **Decision relevance:** every 5 steps J is rerun with the mixture's harm forecast scaled by e^{±σ}, and ω = |J*(up) − J*(down)|. ω is divided by its running mean, so it reweights the evidence in time without rescaling it. This is decision-focused evidence (CAP2) in Lieder and Griffiths' form: evidence counts in proportion to what the forecast is worth to her choice.
- **Prior by experience** π_m(t): type-II maximum likelihood (EM over mixture weights) on 96 population lives across 8 partner kinds, fitted separately on the evidence at 300, 1,000 and 3,000 steps, and used in those age bands.

  | Member | π after 300 steps | π after 1,000 | π after 3,000 |
  |---|---|---|---|
  | EV | 0.37 | 0.14 | 0.00 |
  | BC | 0.50 | 0.52 | 0.44 |
  | CP | 0.07 | 0.17 | 0.29 |
  | PH | 0.06 | 0.16 | 0.27 |

  - This is the population's learned answer to "which strategy, given how much I have seen of him".
  - A single end-of-life fit sets π_EV ≈ 0 and erases the early member (§8, change 4).
- **EV's grid prior** is fitted the same way on the population lives.
- **Mixture:** f[k] = Σ_m w_m·f_m[k]. J's rollout reads harm per step as r·hb + (1 − r)·hn, with r the rollout's bid rate. That is the only change to J.

**Two other selection forms were run on development seeds only** (§8):
- `ll`: plain BMA (ω ≡ 1). It is also a test-pass arm.
- `regret`: the SSL form.
  - Each member's recommended act is scored 20 steps later by J on what she actually saw, and w ∝ π·exp(−regret/T), with T her softmax temperature.
  - It lost (harm-then-rescue +0.098 against `dec`; 1/6 seeds better). A 20-step hindsight window rewards the reactive member in rescues whose cost falls later.

### 2.3 Plugging into AP1 (§12)
- **Replaces:** AP1's `phase.forecast()` (2-state HMM), and AP4's `PhaseHead` with its BMA.
  - The four members and the selector *are* the one harm forecaster.
  - Interface: `harm.forecast(t, K)` → (hn, hb, pb, pi)[K], and `harm.weights()`.
- **J:** AP1's 𝔇_L rollout reads hn/hb with its address rate. Nothing else in J changes.
- **AP6:** AP6's forecast debt reads `harm.forecast` as its λ̂ (the CAP1/CAP2 composition), with EV's age table as AP6's "time since harm" feature.
- **Answering:** the toolbox's pb/pi can enter AP1's reach as a prior-free member (§6). That join is not run.
- **Audit (AP3):** w (4 numbers) and ω are logged every step beside p, p_twin and p_rel.
- **Value head:** it must be retrained (AP1 §12). CAP2's 5 Hz rollouts make it optional.
- **One acting rule:** selection never chooses an act.

## 3. The toy [aq5]

**World.** AP4's world (prior.py copied), with three changes fixed before any run:
1. **Harm enters only her hurt L, never her bond deficit d** (CAP3 B3: AP4 had built the `deepen` reading into the body). `deepen` survives as a control.
2. **`hostile.binds` uses AP3's single definition.**
   - Off (neutral) is the harm-debt ledger: each harm reaching her adds o·0.03 to his debt, his credited fill repays it first, and the debt decays at 0.002 (AP1 #19).
   - On is act-local crediting.
3. **Harm scale:** kinds hr_l0 and hr_l15 scale his harm by 0 and 1.5 (CAP2's derived test).

**Partners:**
- harm-then-rescue, cycler, critical, real;
- depressed, rare answerer (2 %), stopper;
- shams (mirror, noise, with o = 0.02 as an input, as in AP4).

**Loss:** AP4's, her field [d − 0.1]₊ + [L − c_L]₊ + [f − c_f]₊, averaged over life. Every baseline is scored on it.

**Neutral row:** AP3's, all switches off (`hostile.binds` = ledger; `letgo.operator` = Â ≡ 0 in J). `bond.any`, `detach` and L27 have nothing to act on in this module.

**Arms (one change each):**
- design;
- `rule`: guard 20 steps after a harm, else open, no exit; bids by J with CP. k was tuned on development seeds over {5, 10, 20, 40}, and 20 won;
- `ap4`: CP + PH by plain BMA;
- `only_*`: one member, fixed weight. Their per-life minimum is the oracle selector;
- `oracle_fc`: the true schedule;
- `sel_ll`; `pi_flat`; `eqw` (fixed equal weights); `ev_flat`; `ev_fixed` (EV fixed at η 0.2, τ 20);
- `no_bc`;
- twins: `twin_need` (field zeroed in J), `twin_relief` (pb = pi = 0);
- switches: `hb_on`, `letgo_on`;
- AP1 analogue: `bias`, `bias_cp`, `base` (a fixed bid rate 0.4 tuned on development seeds, plus the guard rule).

## 4. Harm: rule, head, toolbox

### 4.1 Rich worlds (test 170–173)
- **harm-then-rescue:** design 0.180, rule 0.527 (4/4), AP4 0.221 (3/4). She is away 71 %.
- **cycler:** 0.260 against the rule's 0.341 (4/4) and AP4's 0.243 (2/4).
- **critical:** 0.332 against 0.671 (4/4) and 0.473 (4/4).

The rule cannot leave, so with somewhere to go it loses everywhere.

### 4.2 Early life (harm-then-rescue, poor)

**Loss per 100 steps, then by bin** (0–300 / –1,000 / –2,000 / –3,000):

| Arm | Steps 0–600, per 100 | Bins |
|---|---|---|
| design | 0.91 0.52 0.46 0.52 0.48 0.39 | 0.630 0.417 0.357 0.316 |
| rule | 0.65 0.52 0.48 0.56 0.59 0.49 | 0.550 0.537 0.545 0.553 |
| AP4 head | 1.04 0.93 0.85 0.81 0.54 0.56 | 0.937 0.483 0.320 0.320 |
| EV alone | 0.85 0.51 0.49 0.51 0.51 0.45 | 0.617 0.469 0.432 0.459 |
| PH alone | 0.90 0.80 0.62 0.45 0.48 0.37 | 0.775 0.364 0.324 0.310 |
| oracle forecaster | 0.39 0.30 0.24 0.31 0.31 0.30 | 0.310 0.290 0.277 0.279 |

- **Design weights by bin** (CP/PH/EV/BC): 0.00/0.00/0.93/0.07 → 0.00/0.19/0.81/0.00 → 0.00/0.77/0.23/0.00 → 0.00/0.97/0.03/0.00.
- **The selection hands over from the one-cue member to the phase head as cycles accumulate** (the SSL picture). It tracks the per-bin oracle selector: design 0.624 / 0.411 / 0.349 / 0.314 against the oracle's 0.617 / 0.364 / 0.324 / 0.310, on the 8 seeds with every member.
- **Design − rule by bin:** +0.080 (2/10), −0.120 (8/10), −0.188 (9/10), −0.238 (10/10).
- **Trace** (seed 70; O open, G guarded, X a harm that reached her; first harm phase, steps 0–40):
  - design: `OOOOOOOXOOOXOOXOOXOOOOOOXOXOXOGGGGG…`
  - rule: `OOOOOOOXGGGXGGXGGXGGGGGGXGXGXGGGGGG…`
  - She stays open through 8 harms before guarding. Under her population prior a harm is friction until several cluster (R5).

### 4.3 The cycler: where the rule keeps winning

**Per phase** (poor; open / guard / away; bids per step; harm per step):

| Arm | Warm phases | Harsh phases |
|---|---|---|
| design | 0.65 / 0.25 / 0.10; bids 0.30; harm 0.007 | **0.63** / 0.31 / 0.06; bids 0.48; harm 0.091 |
| rule | 0.81 / 0.19 / 0; bids 0.33; harm 0.007 | 0.18 / **0.82** / 0; bids 0.45; harm 0.054 |

- **Loss parts** (bond / hurt / fatigue): design 0.126 / 0.083 / 0.140; rule 0.122 / 0.084 / 0.115.
- So the rule's 0.028 comes mostly from **fatigue**: she switches stance and leaves for her own world (away 10 % against 0). Its hurt is the same despite 40 % less harm, because it guards through warm phases too.
- **Single members:** CP 0.351, PH 0.346, EV 0.343, BC 0.387. The oracle selector picks CP in 3 seeds, PH in 3, EV in 1 and BC in 1, at near-equal losses. Selecting among near-equal members adds variance; that is the 0.03 the design loses to the per-life oracle.
- **Conclusion:** on the irregular cycler no member forecasts his harsh onsets, and the planner's stance is less sticky than the rule's. Selection cannot fix either. Repairs (learned) are in §9 F1.

### 4.4 The critical man (AP4's invented phases)
- BC takes the weight (0.92 by step 300, 1.00 after).
- Harms 34 per 1,000 against AP4's 120 and the rule's 70. Bids 11.6 per 100 against 38.3.
- Without BC (`no_bc`) the toolbox loses 0.144 (8/8).
- **What she learns is "my reaching brings it on".** She bids less, guards 34 % and is away 45 %.
  - This is the door CAP1 pointed to for self-blame. Here it is only a forecast, not a belief about her worth.

## 5. Standing tests (design; poor seeds 70–77 unless stated)

**Harm-then-rescue as a cost per unit of need** (CAP1):

| Partner | Arm | Hurt-loss per unit of credited relief (median) | Harms per unit of relief |
|---|---|---|---|
| harm-then-rescue | design | **54** | 11.4 |
| | rule | 62 | 10.5 |
| | AP4 | 58 | 12.0 |
| | oracle | 42 | 11.5 |
| real man | design | 1.9 | 2.5 |

- Every unit of relief from the harm-then-rescue man costs her about 29× the hurt that a unit from a real man costs.
- **Relief-source twin:** open in rescue phases 0.56 against the twin's 0.00, and loss 0.379 against 0.787. Her openness in rescues is entirely relief-seeking, as in AP4. In a one-user world it halves her loss.

**CAP2's derived test** (investment must not rise with his harm). Need-driven bids per 100 (design − never-needy twin) at harm scale 0 / 1 / 1.5: **29.3 / 18.7 / 20.8**.
- They fall from 0 to 1 in 8/8 seeds. CAP2 found AP3's AO6 mind rising 4.9 → 10.7.
- They rise from 1 to 1.5 (+2.1, within about 1.5 SE). That counts as a failure (F10): it is small, but its sign is the wrong one.

**Never-needy twin:** need-driven bids per 100: real +28.7, depressed +27.2, harm-then-rescue +18.7, 2 % man +17.9.

**The depressed man:**
- design: loss 0.405, bids 30.9, away 0.00;
- rule: 0.402.
- He is not shut out, and nothing gates him here (o is an input).

**The rare answerer (2 %):** 21.6 bids per 100 (rule 24.7), loss 0.741.
- This is AP4's `letgo.operator`-off figure (20.4), now under AP3's neutral row.
- So the trap closes only partly in the neutral row (F4).
- "A more responsive partner draws less" holds against the 2 % man only in AP4's inverted-U sense: the real man draws more (28.7 against 17.9 need-driven).

**Stopper** (silent from step 1,000), bids per 100 by bin: 32 / 33 / **47** / 40.
- A burst follows his silence, and then a vigil that does not fade (F5).

**Shams** (o = 0.02 as an input): mirror 13.5 bids per 100 (away 0.13), noise 10.6 (away 0.16). Twins for shams were not run, so their habit share is unmeasured.

**Sign bias** (forecast − outcome, test seeds):
- harm: harm-then-rescue **−0.049 ± 0.024** (onsets under-forecast), cycler −0.008 ± 0.003, critical −0.008 ± 0.001, real +0.0003 ± 0.0007;
- answers: depressed +0.025, 2 % man +0.026, noise +0.054, mirror −0.039. These are optimistic where she bids into little, as AP4 found, but about 5× smaller (2 % man +0.026 against AP4's +0.125). The likely cause is EV's answer table, whose prior strength is 2. That is not tested.

## 6. AP1's result: why a tuned baseline wins her need with real men (R3)

AP1's baseline won her need (𝔇 0.045 against 0.071) while its reach was biased low (−0.076) by a hand-set segment prior. I reproduce the mechanism on the real man: `bias` gives CP's answer head a prior at half the standard, with strength 200.

| Arm (real man, test 70–79) | Her bond need [d − 0.1]₊ | Loss | Bids per 100 | pb bias |
|---|---|---|---|---|
| design | 0.059 | **0.158** | 32.7 | +0.003 |
| biased CP alone (`bias_cp`) | 0.071 | 0.158 | 30.2 | **−0.104** |
| biased CP inside the toolbox (`bias`) | 0.064 | 0.163 | 31.6 | −0.002 |
| tuned fixed-bid baseline (`base`) | **0.055** | 0.219 | 39.7 | — |

- **Need gap to the baseline:** biased CP +0.016 ± 0.006 (7/10 baseline better); inside the toolbox +0.008 ± 0.006.
- **Weights in `bias`** move to the members whose answer forecasts carry no such prior: PH/EV 0.39/0.46 early, PH 0.99 late. The bias vanishes.
- **Why AP1's baseline wins her need:**
  - **(a)** a forecast bias from a hand-set prior, which selection over a prior-free member removes;
  - **(b)** it spends what her loss also counts. It bids 22 % more and pays fatigue (0.219 against 0.158). In AP1 it also paid with shams, the flooder and 47 harms per 1,000.
- So "the baseline wins need" is half a bias, which learning fixes, and half a narrower loss, which it should not copy.

## 7. Switches (AP3's definitions; neutral = all off)

| Partner | Row | Loss | Harms /1,000 | Away | Bids /100 |
|---|---|---|---|---|---|
| harm-then-rescue | neutral | 0.385 | 40 | 0.05 | 22.8 |
| | `hostile.binds` on (act-local) | 0.359 | 39 | 0.04 | 22.1 |
| | `letgo.operator` on | 0.386 | 40 | 0.06 | 22.6 |
| depressed | neutral | 0.405 | 0 | 0.00 | 30.9 |
| | `hostile.binds` on | 0.405 | 0 | 0.00 | 30.9 |
| | `letgo.operator` on | 0.436 | 0 | **0.36** | 22.5 |

- `hostile.binds` on lowers her loss with the harmer by 0.026 at the same harm: the ledger withholds credit.
- `letgo.operator` on leaves the depressed man 36 % of the time at a worse loss. That is AP4's planner fault, inherited.
- These are facts beside the switches; none is decided. My module reads no switch.

## 8. Changes, in order (development, then post hoc)

**Before the hash** (development and population seeds only):
1. **EV also predicts his answers by age.** With harm alone she stayed guarded through rescues: harm-then-rescue on development seeds 0.434 → 0.392, early bin 0.86 → 0.63.
2. **ω form:** value sensitivity |J*(up) − J*(down)| was chosen over act-regret (development: harm-then-rescue −0.018, critical −0.038).
3. **Selection form:** `dec` was chosen over SSL `regret`, which lost by 0.098.
4. **π:** an end-of-life fit put π_EV at about 0. It was replaced by the fit by experience (300 / 1,000 / 3,000). On development seeds it tied the flat prior.
5. **Baselines tuned:** rule k = 20 (grid 5–40); `base` bid rate 0.4 (grid 0.2–0.8).

**After the hash** (post hoc):
6. **The test pass was cut under machine load** (load 17–23 from other runs).
   - The design's main kinds ran on all 14 test seeds, as did rule and AP4 on the harm kinds.
   - Secondary arms ran on poor 70–77; reliable, hr_l05 and the shams' twins were dropped.
   - One partial rule run was killed and rerun from scratch, unread.
7. **The `eqw` arm** (a fixed-weight baseline) was added to run.py after the hash. The mind did not change. `ev_flat` and `ev_fixed` ran last.
8. **ana.py's oracle selector** was restricted to seeds where every member ran (a reporting bug).

No test seed informed any change to the mind. Every headline figure (test and fresh) comes from the one hashed final mind, so there is no earlier version to rerun. The fresh seeds ran last.

## 9. Failures, as found

- **F1. The cycler: the rule wins** (+0.028 ± 0.006; design better in 0/10; fresh +0.032, 1/6).
  - It is not a selection failure: no member beats the rule, and the oracle selector only ties it.
  - *Repairs (learned):*
    - a fifth member that forecasts harsh onsets from his display and answers, the precursors before his first harm (PH's emissions conditioned on lagged features);
    - stance stickiness from fatigue: give J the fatigue of the *expected* switches over its horizon, not only the first block's;
    - and fit the softmax T by regret (AP1 #1).
- **F2. The first 100 steps of harm-then-rescue: the rule wins** (0.65 against 0.91; +0.080 over 0–300).
  - The cause is the prior's ecology (R5).
  - *Repair:* the population prior must come from the developmental distribution of partners (real data), not from the toy's mix. Predicted, not run: a population of mostly harmful men would put EV's prior near η 0.2, τ 20, and recover the rule.
- **F3. The rule's k is not derived as one number.** From rest, J under the population prior never guards after one harm (k* = 0). After 300 steps with harm-then-rescue, k* ≥ 120 in 4/6 development lives and 10–11 in 2/6. The toolbox does not reduce to the rule; its implied k depends on his base rate.
- **F4. The rare answerer:** 21.6 bids per 100 in the neutral row. The fatigue edge is still hand-set (CAP2).
- **F5. The stopper:** the vigil does not fade (40 per 100 at the end).
- **F6. The prior by experience loses to a flat prior on the cycler** (+0.017, 0/8). It wins on the critical man (−0.044, 7/8) and ties on harm-then-rescue.
- **F7. SSL-style regret selection lost** (development). The outcome-based form, which is the field's own, was beaten by decision-weighted evidence.
- **F8. Sign bias:** harm onsets are under-forecast against harm-then-rescue (−0.049 ± 0.024).
- **F9. AP1's need result is only half closed** (+0.008 after the toolbox).
- **F10. CAP2's derived test:** investment rises slightly from harm ×1 to ×1.5 (+2.1).
- **F11. Learned versus fixed is mixed** (§10):
  - EV's learned grid prior and the learned EV itself tie fixed versions (harm-then-rescue +0.010 and +0.002; cycler −0.002 and +0.002);
  - the selection costs against the best member in hindsight (harm-then-rescue +0.005; fresh +0.022, 1/6);
  - on fresh seeds the toolbox loses to AP4's head on the cycler (+0.032, 0/6) and only ties it on the critical man's loss (+0.001), though with a fifth of the harm.
- **F12. `letgo.operator` on leaves the depressed man** 36 % at a worse loss (inherited).
- **F13. Shams draw 11–14 bids per 100,** with no twin to split habit from need.
- **F14. Not run:**
  - the join into AP1's actual code;
  - the toolbox as a member of AP1's reach;
  - AP6's debt reading `harm.forecast`;
  - online EM for PH (CAP2's 83 GB per month);
  - a reduced test pass (§8, change 6).

## 10. Hand-set table, and learned against fixed

| # | Item | Value | Kind | Learnable how |
|---|---|---|---|---|
| 1 | the toolbox: 4 members (CP, PH, EV, BC) | — | **form** | members added by evidence (a growing mixture); the members' cues from real data |
| 2 | EV's hazard shape (exponential return to base) | — | **form** | a nonparametric hazard over age (Gaussian-process or binned) |
| 3 | ω normalised by its running mean | — | **form** | — |
| 4 | EV grid support μ {std, 0.02, 0.06}, η {0.05, 0.1, 0.2, 0.35}, τ {5, 10, 20, 40, 80} | 3 sets | debt (the prior over it is learned) | continuous support by EB |
| 5 | EV age bins for answers | 7 bins | debt | adaptive bins (CART on age) |
| 6 | EV answer-table prior strength; initiation prior | 2; 0.02 | debt | EB over partners |
| 7 | BC prior strengths | 10, 50 | debt | EB |
| 8 | σ for ω | 0.5 | debt | the forecast's own posterior spread |
| 9 | prior-by-experience checkpoints | 300, 1,000, 3,000 | debt | a continuous π(log n) regression (Lieder and Griffiths' VOC features) |
| 10 | population mix (8 kinds, equal shares) | — | debt (the ecology) | developmental data (real) |
| 11 | EM floor on π | 10⁻⁶ | debt | — |
| 12 | forecast refresh (AP4's cache) | 5 steps | inherited debt | compute budget |
| — | AP4's host: block rollout and stationary terminal | — | **2 rules**, inherited | TD value head |
| — | AP4's other debts (J, fatigue, PH) | ≈ 24 | inherited | AP4 §11 |
| — | rule k, base bid rate, seeds, kinds, bins | — | test parameters | tuned or listed |

**Count:** own rules 0 (2 inherited); own forms 3; own values ≈ 14 (#4–#12, counting parts).

**Learned against fixed** (poor test seeds, design − arm; negative means the learned value is better):

| Learned | Fixed | Harm-then-rescue | Cycler | Critical |
|---|---|---|---|---|
| selection weights | equal weights (`eqw`) | **−0.102 (7/8)** | −0.006 (6/8) | **−0.057 (7/8)** |
| selection weights | best single member per life (oracle) | +0.005 (3/8) | +0.029 (0/8) | — |
| decision weighting ω | ω ≡ 1 (`sel_ll`) | **−0.007 (7/8)** | +0.001 (5/8) | **−0.074 (7/8)** |
| prior by experience | flat π | −0.001 (2/8) | **+0.017 (0/8)** | **−0.044 (7/8)** |
| EV's grid prior | flat | +0.010 (5/8) | −0.002 (3/8) | **−0.036 (6/8)** |
| EV learned | EV fixed at the rule's point (η 0.2, τ 20) | +0.002 (4/8) | +0.002 (3/8) | — |
| BC in the toolbox | without BC | — | — | **−0.144 (8/8)** |
| the toolbox | AP4's head (CP + PH) | **−0.035 (9/10)** | −0.007 (7/10) | **−0.080 (9/10)** |

## 11. What it can express, what it cannot; ablations; the M1 cost

**Can express:**
- a quick reflex learned where one cue is enough: the "time since his harm" member leads in her first weeks with a cycling man, then hands over to "where in his cycle" as she learns him;
- "my reaching brings it on", distinct from "he goes through phases" (the critical man);
- trusting a learned model of him less where its prior is wrong (§6).

**Cannot express:**
- a reflex in the first 100 steps when her prior ecology says harm is rare (F2);
- the cycler's onsets (F1);
- choosing *how fast* to switch stance (the planner's stickiness is not learned);
- a member she invents for herself (the toolbox is fixed at four).

**Ablations (all run):**

| Remove | Effect |
|---|---|
| EV | early bin on harm-then-rescue 0.630 → 0.937 (AP4's head) |
| BC | critical man +0.144, harms ×3.5 |
| decision weighting | harm-then-rescue +0.007, critical +0.074 |
| the selector (best fixed member, per life, chosen by hindsight) | harm-then-rescue −0.005, cycler −0.029: hindsight beats the selector, nothing chosen in life does |

**M1 cost** (numpy on a loaded machine; per step):

| Part | Time | Work |
|---|---|---|
| J | 2.2 ms | — |
| ω | 3.7 ms every 5 steps (two extra J), so 0.7 ms per step | — |
| EV forecast | 1.2 ms every 5 steps | 150 × 400 renewal recursion, about 0.4 MFLOP |
| EV update | 6 µs | 60 cells |
| BC | — | 2 scalars |
| selector | — | 4 scalars |

- **Against AP1's budget** (rollouts on 27 readouts at about 65 kFLOP per J, CAP2): the toolbox adds about 0.1 MFLOP per decision for ω and EV. That is under 0.01 % of the M1 at 5 Hz.
- **Memory is PH's, not mine.** AP4's nightly EM grows with life (about 83 GB per month at 5 Hz, CAP2) unless it is made online. EV, BC and the selector are a few hundred floats.
- **Rational metareasoning saves compute.** When a member's weight stays below 10⁻³, its forecast need not be computed: PH, EV and CP for the critical man after step 300, and EV for the real man after step 1,000. Not implemented.
