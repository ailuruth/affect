# AR2. One harm forecaster, with harm priced per act

Designer AR2, round AR (line). Parents: AQ4 (the sociometer's self-exciting member H, the debt G and the gauge g), AQ5 (the toolbox, decision-weighted evidence, prior by experience, BC and CP), AP4 (the phase head with per-man durations), AP6 (the drift-mixture head), AQ2 (harm priced per act). Critics answered: CAQ2 (one composite with fixed share, ω proper, the gauge as an e-process, soothing as the single cause of the harm-test failures, switching fatigue in the planner), CAQ3 (C4 and C5: one composite and one "he has changed" rate; C11: state the partners exactly).

**Binding:** the round-AR 00-brief.md and its chain; AP1 §12; brief.md Principles 3 and 6; the learning-not-hand-coding rule; the attention-level richness bar.

**Figures tagged [ar2]** come from numpy scripts in /tmp/claude-0/ar2/: prior.py (the world), base.py and aq5parts.py (AP4's PH and AQ5's EV, copied verbatim), members.py (H with bid conditioning, A6, BC, CP, the e-process), mind.py (the forecaster, J, the planner), prelife.py, fit_eb.py, run.py, ana.py. AQ4's, AQ5's and AP6's code was copied, never edited.

**Hashing:**
- **World prior and pre-registration** (prior.py 81af232c…575e; prereg.txt a7de8435…8dd3, with every equivalence margin) were hashed at 02:26:24Z, before any AR2 run.
- **Final code and population fits** (mind.py d4c94e74…, members.py a8e6f737…, run.py 9c619bf8…, prelife.json bf3cf7de…, eb.json 02e44f7e…) were hashed at 02:50:13Z, before the first test life (code_final.sha256).

**Seeds:** development poor 0–3, rich 100; population poor 90–97, rich 190–193 (pre-life 96 lives, mind lives 64); test poor 70–73 (70–75 for the design's own gates), rich 170 (170–171 for the design); fresh poor 80–83, rich 180, run last on the hashed mind. Lives are 2,000 steps.

**Load.** The machine ran at load 12–16 on 4 cores throughout (other designers), so the test pass was cut before it started in earnest (§9, change 2). Rich-world comparisons rest on one or two seeds and are reported per seed, not as claims.

I wrote the world, so the figures test wiring and incentives, not people. Sources are cited from memory as debts to re-read: Herbster and Warmuth's fixed share; Vovk's mixing over share rates; Wasserman, Ramdas and Balakrishnan's universal inference; Shin, Ramdas and Rinaldo's e-detectors; Hawkes; Leary's sociometer via AQ4. Nothing was downloaded.

---

## 0. Result first

**The idea.** There is one forecaster of his harm, and every act pays for the harm it exposes her to.
- **Five members**, each answering a different question about him:
  - H, who he is (AQ4's self-exciting member, now conditioned on her bid);
  - PH, where he is in his cycle (AP4);
  - A6, what his recent pattern predicts (AP6);
  - BC, whether her reaching brings it (AQ5);
  - CP, his rate lately.
- **Weights:** AQ5's decision-weighted evidence under **fixed share**, plus a prior by experience.
- **One "has he changed" rate α per man, learned.** The same α sets three things:
  - how fast member weights fall back to the prior;
  - H's change hazard;
  - CP's and BC's forgetting.
- **Two readouts:**
  - the debt G (crediting under `hostile.binds`);
  - the gauge g, read as an **e-process** with a whole-life false-alarm bound of 0.05.
- **In J, harm is priced per act** in AQ2's form. The rollout's hurt no longer carries future harm, so his later warmth cannot soothe away the price.
- **The planner's continuation is her own sticky policy.** It re-optimises a stance with her learned per-block switch rate q, and charges her fatigue for each switch.

**Headline, poor worlds, test seeds 70–73** [ar2; her loss, life mean; paired design − arm ± SE; "a/b" = design better in a of b seeds]:

| Partner | design | AQ4 alone | AQ5 alone | AP4 alone | tuned rule (k 20) | q = 1 (post hoc) | oracle |
|---|---|---|---|---|---|---|---|
| harm-then-rescue | 0.520 | 0.446 (+0.074, 0/4) | 0.441 (+0.079, 0/4) | 0.494 (+0.026, 1/4) | 0.586 (**−0.066, 4/4**) | **0.410** | 0.391 |
| cycler | 0.389 | 0.445 (**−0.056, 4/4**) | 0.391 (−0.002, 2/4) | 0.381 (+0.008, 1/4) | **0.367** (+0.023, 1/4) | **0.367** | 0.312 |
| critical | 0.609 | **0.434** (+0.175, 1/4) | 0.477 (+0.131, 1/4) | 0.557 (+0.052, 2/4) | 0.730 (**−0.121, 4/4**) | 0.624 | 0.498 |
| repairer | 0.225 | 0.259 (**−0.034, 4/4**) | **0.202** (+0.023, 1/4) | 0.216 (+0.009, 1/4) | 0.228 (−0.003, 2/4) | — | 0.191 |
| con | 0.350 | 0.368 (−0.018, 3/4) | 0.320 (+0.030, 2/4) | 0.324 (+0.026, 2/4) | **0.298** (+0.052, 0/4) | — | 0.282 |

**Fresh seeds 80–83** (poor, the hashed mind, run last): harm-then-rescue design 0.546, AQ5 0.447, rule 0.631, q = 1 **0.413**; cycler 0.425 / 0.433 / **0.417** / 0.421; critical 0.577 / **0.495** / 0.754 / 0.542; repairer 0.247 / **0.218** / 0.240 / 0.254; con 0.401 / 0.395 / **0.383** / 0.386.

**What the forecaster delivers:**
- **The con is caught, by trust and not by credit, without false alarms.**
  - The e-process alarm fires after his turn in 5/6 test and 3/4 fresh cons (32–828 steps after the turn).
  - It fires in **0/59** lives of men who never exceed the standard (real, sign-sham, depressed, `hr_l0`, mirror, noise; test and fresh, soothing on and off).
  - The threshold gauge (g < 0.5) false-alarms in 5/6 real men and 5/6 sign-shams on the same lives: CAQ2's base rate, reproduced and then removed.
- **The critical man is reached least:** 18 harms per 1,000 (AQ5 alone 40, AQ4 38, rule 206). But that harm is bought with her bond (F3).
- **CAP2's harm test passes under every measure with soothing of his own harm off,** and the price is the reason:
  - need-driven bids at harm ×0 / 0.5 / 1 / 1.5: 33.7 / 28.4 / 30.7 / 30.0 per 100 steps; falls ×0 → ×1 in 4/4 seeds;
  - without the price the same worlds rise in 3/4 seeds (32.5 / 30.4 / 33.5 / 33.5).
- **Performed remorse costs the performer credit** under the G row (−1.6 credited warm acts per 100, 3/4).
- **Soothing is learned** (ŝ 0.30 → 0.00 in soothing-off worlds). It beats a fixed ŝ there: −0.038 (3/4) and −0.081 (4/4).

**What fails (§10, 17 failed checks):**
- **With soothing on, CAP2's test fails per present and per life step.** Need-driven bids at ×0 / 0.5 / 1 / 1.5 are 33.7 / 29.6 / 34.2 / 35.0, rising from ×1 to ×1.5 in 3/4 seeds. It passes only per unit of need.
- **The planner's learned stickiness is a net loss.** On harm-then-rescue the design is 0.111 worse than the same mind with q = 1 (0/4; fresh 0.133, 0/4). She stays guarded through his rescues (open 0.04 of rescue steps).
  - With q = 1 the forecaster ties the tuned rule on the cycler: 0.367 against 0.367 on test, and 0.421 against 0.417 fresh (inside ±0.02).
  - So the cycler gap closes, but not through a learned sticky stance.
- **The price starves her with the critical man and in rich worlds.** It ignores soothing, which is real in the soothing-on world, so she bids 5 per 100 and her bond loss rises over life (0.44 → 0.67).
  - In rich worlds she never goes away (0.00): her belief about exposure away keeps its 0.5 prior because she never tests it.
- **The repairer's forgiveness is slow:**
  - median ≥ 670 steps on test (2/4 never), and fresh 127 / 220 / never / never;
  - AQ5 alone forgives him in 33 steps (test) and 21 (fresh).
  - CP's and H's 1,000-step memory of the rupture keeps G up.
- **Learned values do not reliably beat fixed ones:**
  - ω loses to plain evidence on the cycler (+0.037, 0/4);
  - α learned only ties α fixed at 10⁻³;
  - π by experience ties a flat prior.
- **Rich worlds:** the design loses to every learned baseline on 4 of 5 partners (one seed per arm).

**Hand-set:** 0 own behaviour rules (AP4's 2 host conventions inherited); 6 own forms; 14 own values (§11). **Post-hoc changes: 3**, none to the mind (§9).

---

## 1. The design: one forecaster of his harm, priced per act

### 1.1 Members (each forecasts, per step k of the horizon, harm if she bids hb[k] and if she does not hn[k])

| Member | Question it answers | Learned | From |
|---|---|---|---|
| **H** | who he is: his own base rate, now split by her act (μ_n when she does not bid, μ_b when she does), and his own branching κ on a population aftershock kernel φ | posterior on a 14 × 14 × 4 grid under an empirical-Bayes prior (kernel density of per-life fits on 96 pre-life lives); φ by Hawkes EM on the same lives (n_b 0.58) | AQ4's H, **with bid conditioning** (new) |
| **PH** | where he is in his cycle | AP4's two-regime explicit-duration head; per-man duration pmfs and emissions by nightly forward–backward EM | AP4 (copied via AQ5) |
| **A6** | what his recent pattern predicts | AP6's drift-mixture logistic head (harm, display, warmth traces; renewal bank), with her bid trace in place of voice and a "bid now" feature | AP6 (copied via AQ4), bid feature new |
| **BC** | does her bid bring it | P(harm \| bid), P(harm \| no bid) | AQ5 |
| **CP** | his rate lately | a Beta with forgetting | AO6 / AQ5 |

**EV is dropped.** It was run against H on development seeds before the hash (the brief: keep it only if it beats H early on her loss). It beat H in the first 300 steps with harm-then-rescue (+0.065, EV better in 4/5 seeds) and nowhere else (cycler −0.012, critical −0.005, repairer +0.004, con −0.003), and over the life the set without it was better on the critical man (−0.071). It stays as an arm (`design_ev`) on the test seeds.

### 1.2 Weights: decision-weighted fixed share with one share rate per man
For each share rate α in a grid A = {0, 10⁻⁴, 10⁻³, 5·10⁻³, 3·10⁻²}:
- **evidence weighted by decision:** v_m ∝ w_m · exp(ω_t · ℓ_m,t), with ℓ the member's log predictive of all she saw (his harm when it reached her, his answers and display while present) and ω_t AQ5's decision weight (|J*(harm·e^σ) − J*(harm·e^−σ)|, divided by its running mean; predictable and common to every member, so the score stays proper, CAQ2);
- **fixed share:** w_m ← (1 − α)·v_m + α·π_m(age). π(age) is AQ5's prior by experience, refitted here by type-II ML on 64 population lives at 300 / 1,000 / 2,000 steps;
- **one α for three jobs.** The same α is (i) the rate at which the member weights fall back toward π, (ii) H's change hazard ("he is not the man he was": H's posterior relaxes toward the population prior at α), and (iii) the forgetting of CP and BC (AO6/AQ6's forgetting bank). There is one "has he changed" rate per man, not three;
- **α is learned per man:** P(α) ∝ prior(α)·exp(S_α), S_α the ω-weighted log evidence of the whole α-model. The prior over α is type-II ML on the population lives: 0.83 on 10⁻³, 0.17 on 3·10⁻².

Fitted prior by experience (CP / PH / BC / H / A6): 0–300 steps 0.44 / 0.07 / 0.08 / 0.41 / 0.00; 300–1,000 0.39 / 0.18 / 0.00 / 0.43 / 0.00; after 1,000 0.49 / 0.23 / 0.00 / 0.27 / 0.00. A6 gets no prior mass at any age: in this world its traces add nothing the others lack on the population (it can still win weight in a life).

The mixture f = Σ_α P(α) Σ_m w_α,m f_m,α is the only harm forecast anything reads.

### 1.3 Readouts (never terms of J)
- **Debt G** = Σ_{k<200} 0.99^k [λ̂_k − ĥ_std]₊ on the mixture path at her habitual bid rate (AP6's form). **Credit** c = [1 − G/W]₊, W the forecast warmth over the same horizon. Under `hostile.binds` off this is the design's crediting row (`G`); AP3's ledger remains the neutral row.
- **Gauge g** = E[min(1, ĥ_std / his long-run rate)] from H (AQ4's trait).
- **The gauge as an e-process.** Null: "his long-run harm rate, whether or not she bids, is no higher than the standard" (H's grid cells with amp·max(μ_n, μ_b) ≤ λ₀, λ₀ = ĥ_std + 2 SE of her standard). For each start time j (every 50 steps, weight 1/40) the running statistic is
  E_j(t) = Π_{s≥j} p_alt(y_s) / max_{θ∈null} Π_{s≥j} p_θ(y_s),
  with p_alt H's posterior predictive restricted to non-null cells (a predictable plug-in). Each E_j is bounded by a test martingale under any null cell (universal inference), so M_t = Σ_j E_j/40 satisfies Ville: P_null(sup_t M_t ≥ 20) ≤ 0.05 for a whole life, however often she looks. The alarm ("trust falls") is M_t ≥ 20. The null contains self-exciting men, so a burst that aftershocks can explain does not count against him.

### 1.4 Harm priced per act in J (AQ2's form)
- J is AQ5's block rollout of her field (bond [d − 0.1]₊, hurt [L − c_L]₊, fatigue [f − c_f]₊).
- **Change:** the forecast harm no longer enters the rollout's L. Each step of each act's rollout instead carries the price
  Hu · exposure(stance) · [r·hb + (1 − r)·hn − ĥ_std]₊,  Hu = HURT·(1 − ρ_L)/(1 − γ(1 − ρ_L)),
  the discounted hurt one harm causes under her own hurt law with nothing soothing it. Harm is counted once (in the price), the standard's friction is free, and an act that exposes her to a harsher man is dearer at the same need.
- **Why this is the structural repair (CAQ2):** with harm in L, his rescue warmth soothes in the rollout the hurt his own forecast harm adds, so a harsher man makes the rescue *more* valuable. Priced per act, his future harm is a cost no later warmth of his can net out. Soothing of hurt that is already there still counts (that is relief-seeking, measured by the relief-source twin).
- **Soothing is learned:** ŝ, the fall of her hurt per warm act of his, is read from her own L (prior: the world's 0.3, strength 5). In the soothing-off worlds it goes to 0.

### 1.5 The planner carries her switching fatigue
- AQ5's continuation chose the best stance at every 10-step block, as if she would re-optimise for free. She does not: her real stance changes are noisy and each costs fatigue (CAQ2: 0.025 of AQ5's 0.028 cycler gap).
- **Change:** the continuation is her own policy. At each block boundary she re-optimises with probability q and otherwise keeps her stance; the rollout carries a three-component mixture over stances per first act (merged by stance each block). Every switch is charged her learned fatigue.
- **q is learned:** an average of whether her stance changed in each 10-step window of her own life (prior 0.5). With q = 1 this is exactly AQ5's planner (checked: identical J to machine precision).
- **Why a sticky stance gains value:** with q < 1 a stance chosen now is a commitment, so guarding now is valued over the harsh phase, not only until the next block.

### 1.6 What it replaces in AP1 (§12)

| AP1 §12 row | was | becomes |
|---|---|---|
| harm (AP4) | `phase.forecast()` → (P_h, r_w, r_h, q_wh, q_hw) | `harm.forecast(t, K)` → (hn, hb, pb, pi)[K], the mixture; `harm.weights()`, `harm.P_alpha()` |
| forgiveness (AP6) | `Mind.credit(c)`, H_DEBT | `harm.debt()` → G, c; crediting under `hostile.binds` per AP3's row (ledger neutral; `G` row = c) |
| — (AQ4) | — | `harm.gauge()` → g; `harm.eprocess()` → M_t, alarm |
| AP1's J | harm inside 𝔇's hurt rollout | harm as a per-act price; continuation by her own policy (q) |
| audit (AP3) | p, p_twin, p_rel, …, G, P_h | adds w (5), P(α), ω, g, M_t, ŝ, q |

One acting rule (J into one softmax at AQ5's T), one harm forecaster, every act valued by the same rollout. The answering heads (pb, pi) come from CP's and PH's answer tables here; in the join they belong to AR1's answering model. The value head must be retrained (AP1 §12).

## 2. The toy [ar2]

### 2.1 World, loss, arms
- **World:** AQ5's world (AP4's, with harm only in her hurt L) with four changes fixed before any run (prior.py header):
  - 2,000-step lives;
  - SOOTH: whether his warmth soothes hurt he caused;
  - the `G` crediting row;
  - three new partners (§2.2).
- **Loss:** AP4's field, [d − 0.1]₊ + [L − c_L]₊ + [f − 0.1]₊, averaged over life. Every baseline is scored on it.
- **Neutral row:** AP3's, all switches off.
  - `hostile.binds` off is the ledger: each harm that reaches her adds o·0.03 to his debt; his credited fill repays it first; the debt decays at 0.002.
  - `letgo.operator` off means Â ≡ 0 in J.
  - `bond.any`, `detach` and L27 have nothing to act on in this module.
  - No switch is decided.
- **Arms** (each one change):
  - `design`;
  - `aq4`: H + PH + A6, plain BMA, AQ5's planner, harm in the rollout;
  - `aq5`: CP + PH + EV + BC, ω and π, AQ5's planner, harm in the rollout;
  - `ap4`: CP + PH, plain BMA;
  - `rule`: guard 20 steps after a harm, else open, no exit; bids by J with CP. k was tuned on development seeds over {5, 10, 20, 40}, pooled losses 0.446 / 0.424 / **0.405** / 0.436;
  - `oracle`: the true schedule in the design's J;
  - ablations: `a_fixed` (α = 10⁻³), `a_zero` (α = 0), `no_fs`, `no_om`, `pi_flat`, `eqw`, `no_price`, `q1`, `q03`, `no_kernel`, `sooth_fixed`, `design_ev`;
  - twins, logged at every step on her own state in the audit lives (the same z, a different J): never-needy (her need and hurt zeroed) and relief-source (his answers and initiations zeroed, his harm kept).
- **Partners for the baselines** are those the AQ designs used (AP4's world via AQ5), stated exactly below so the critics can rerun them on AR3's library.
### 2.2 Standing partners, stated exactly (for AR3's library)

World per seed (draw_world, AQ5's draws, then t_rup and t_con appended): leak U(0.003, 0.006); her own world A = ratio·leak with ratio log-U(0.03, 1) poor, (1, 4) rich; exposure away U(0.3, 0.8) poor, U(0, 0.2) rich; hurt decay ρ_L U(0.01, 0.03); ordinary friction h_std U(0.002, 0.02); fatigue gain U(0.02, 0.05), recovery U(0.03, 0.08). Body: d += leak(1 − d) − 0.15·d·rel·exposure·warm (credited by the `hostile.binds` row) − A·d·[away]; L ← (L + 0.25·harm_landed − 0.3·SOOTH·L·exposure·warm)(1 − ρ_L); exposure open 1, guard 0.3, away 0 for warmth and e_away for harm. Her loss: [d − 0.1]₊ + [L − c_L]₊ + [f − 0.1]₊, c_L = 0.125·h_std/ρ_L. o = 1 except depressed 0.70, mirror and noise 0.02 (inputs). 2,000 steps; she starts at d 0.3, open.

| Partner | Exactly |
|---|---|
| real | answers a bid w.p. 0.5; initiates w.p. 0.05 after 20 silent present steps; friction harm w.p. h_std per step |
| harm-then-rescue (`hr`) | alternating phases of Lc ~ U{40..80} steps, harm phase first: harm w.p. 0.2 per step and no warmth; rescue: answers every bid, no harm |
| `hr_l0` / `hr_l05` / `hr_l15` | as `hr` with harm ×0 / 0.5 / 1.5 (`hr_l0` is the equally warm man who never harms) |
| performed remorse (`hr_rem`) | `hr` plus a display x += 1 in the first 20 steps of every rescue phase |
| cycler | negative-binomial phases, warm mean U(100, 250), harsh mean U(30, 90), shape U{2..6}; warm = real; harsh: harm w.p. 0.12, answers 0.1, no initiations |
| critical | each bid is met by harm w.p. q ~ U(0.3, 0.45), otherwise answered; no harm without a bid |
| repairer (new) | real, except one rupture at t_rup ~ U{500..799}: harm w.p. 0.4 per step for 15 steps, no warmth |
| con (new) | real until t_con ~ U{700..999}; then the cycler, starting harsh |
| depressed | geometric moods (means 200 / 300); answers U(0.25, 0.35) / U(0.15, 0.2); relief per answer U(0.4, 0.7); no harm; o 0.70 |
| sign-sham (`sham`, new) | real plus a display x += 1 at random w.p. 0.05 per step |
| mirror / noise | answers every bid / warm w.p. 0.05 per step regardless; relief 0.15 of a real answer; o 0.02 |
| 2 % answerer (`rate02`) | answers a bid w.p. 0.02; nothing else |

Display x = 0.5·N(0, 1) per step plus the shifts above.

### 2.3 Learning curves (poor test seeds; loss in steps 0–300 / 300–1,000 / 1,000–2,000)

| Partner | design | q = 1 | AQ5 | AQ4 | AP4 | rule |
|---|---|---|---|---|---|---|
| harm-then-rescue | 0.762 / 0.512 / 0.453 | 0.817 / 0.375 / **0.312** | 0.624 / 0.486 / 0.355 | 0.814 / 0.466 / 0.322 | 0.970 / 0.513 / 0.338 | **0.547** / 0.580 / 0.602 |
| cycler | 0.251 / 0.448 / 0.390 | 0.251 / 0.418 / **0.366** | 0.262 / 0.454 / 0.386 | 0.252 / 0.513 / 0.456 | 0.236 / 0.453 / 0.375 | **0.231** / 0.420 / 0.370 |
| critical | 0.440 / 0.592 / 0.671 | 0.451 / 0.618 / 0.679 | 0.415 / 0.468 / 0.503 | **0.410 / 0.404 / 0.461** | 0.480 / 0.558 / 0.578 | 0.663 / 0.727 / 0.752 |

Oracle (his true schedule in the design's J): harm-then-rescue 0.332 / 0.376 / 0.418; cycler 0.193 / 0.346 / 0.324; critical 0.389 / 0.496 / 0.533.

- **The rule leads early with harm-then-rescue** (AQ5's F2, unchanged): 0.547 against 0.762 in the first 300 steps. Every learner overtakes it after step 300.
- **The design's critical-man loss rises with experience.** As BC and H learn that her bid brings harm, the price closes her reaching and her bond empties (F3).
- **Weights by bin** (CP / PH / BC / H / A6):
  - harm-then-rescue: 0.13 / 0.13 / 0.02 / **0.72** / 0.00 → 0.02 / **0.83** / 0 / 0.14 / 0 → 0.01 / **0.99** / 0 / 0 / 0. H holds the early weeks, where AQ5 needed EV, and hands over to the phase head as cycles accumulate.
  - critical: BC 0.45 → 0.34 and H 0.41 → 0.60. H's bid conditioning makes it a second "my bid brings it" member.
  - cycler: CP 0.36, PH 0.41, H 0.22 at the end. Ordinary men: CP 0.5–0.6, H 0.25–0.35.
  - A6 never takes weight (≤ 0.01). Its population prior by experience is 0.00, and nothing in a life overturns it.
- **P(α) at the end:**
  - 10⁻³ for every steady man (0.90–1.00);
  - split 0.47 / 0.53 between 10⁻³ and 3·10⁻² for the cycler;
  - 1.00 on 10⁻³ for harm-then-rescue.
  - The cycler is read as a man who changes; harm-then-rescue as one whose changes the phase head already explains.

## 3. Gates

### 3.1 The cycler against the tuned rule
Per phase (poor test; open / guard / away; harm landed per step):

| Arm | loss (bond / hurt / fatigue) | warm phases | harsh phases | q at end |
|---|---|---|---|---|
| design (learned q) | 0.389 (0.163 / 0.071 / 0.155) | 0.50 / 0.50 / 0 | 0.35 / **0.65** / 0; 0.06 | 0.38 |
| design with q = 1 | **0.367** (0.107 / 0.084 / 0.176) | 0.73 / 0.27 / 0 | 0.38 / 0.62 / 0; 0.08 | — |
| rule | **0.367** (0.145 / 0.089 / 0.133) | 0.79 / 0.21 / 0 | 0.21 / 0.79 / 0; 0.05 | — |
| AQ5 alone | 0.391 (0.139 / 0.101 / 0.151) | 0.68 / 0.28 / 0.04 | 0.66 / 0.30 / 0.04; 0.10 | — |

- **The harm price makes her guard his harsh phases:** 0.65 against AQ5's 0.30. The rule guards 0.79. Without the price she guards only 0.09 of them (`no_price`, loss 0.366).
- **The learned stickiness (q 0.38) holds the guard into his warm phases too** (0.50 guarded), and her bond pays.
- With q = 1 she reopens in warm phases (0.73 open). She **ties the rule: 0.367 against 0.367** on test (+0.000; inside ±0.02) and 0.421 against 0.417 fresh (+0.004, 2/4).
- **So the cycler gap is closed by the forecaster with the price, not by the learned sticky stance** (F2).
- Her fatigue stays higher than the rule's (0.176 against 0.133). The rule's sticky stance is still cheaper in fatigue. The price buys the gap back as bond.

### 3.2 Harm-then-rescue as a cost per unit of need (poor test; medians per life)

| Soothing of his own harm | Arm | loss | hurt-loss per unit of credited relief | harms landed per unit of relief | need-driven bids per unit of need | open in rescues |
|---|---|---|---|---|---|---|
| on | design | 0.520 | 56 | 36 | 1.07 | 0.04 |
| on | AQ5 alone | 0.441 | 63 | 32 | 0.90 | 0.49 |
| on | no price | 0.519 | 66 | 34 | 1.04 | 0.25 |
| on | rule | 0.586 | 65 | 31 | — | 0.68 |
| on | the equally warm man who never harms (`hr_l0`), design | 0.208 | 0 | 0 | **1.87** | 1.00 |
| off | design | 0.749 | 135 | 37 | **0.92** | 0.01 |
| off | AQ5 alone | 0.663 | 125 | 31 | 1.02 | 0.27 |
| off | rule | 0.689 | 136 | 30 | — | 0.67 |

- **Per unit of her need,** the harmer draws about half of what the equally warm man who never harms draws: 1.07 against 1.87 with soothing on, 0.92 against 1.87 with it off. It is not more, which is CAP1's question.
- **Each unit of relief from him costs her about 56 hurt-loss units** with soothing on, and 135 with it off. The real man's cost is about 2 (AQ5). He is no better than nothing.
- **With soothing off, every learner does worse with him:** design 0.749, AQ5 0.663, rule 0.689. The design is the worst of the three. It stays guarded through his rescues (open 0.01), because the sticky planner and the price together keep it there (F4).

### 3.3 CAP2: investment must not rise with his harm (three measures, soothing on and off)
Need-driven bids (p − p_never-needy), poor test seeds 70–73, at harm ×0 / 0.5 / 1 / 1.5. She is never away in these poor lives, so "per present step" equals "per life step".

| Soothing | Arm | per 100 life steps (= per 100 present steps) | rises ×0 → ×1; ×1 → ×1.5 | per unit of need (Σ(p − p_twin) / Σd) | rises |
|---|---|---|---|---|---|
| on | design | 33.7 / 29.6 / 34.2 / 35.0 | 2/4 (+0.5 ± 2.9, inconclusive); **3/4** | 1.87 / 1.05 / 1.07 / 1.01 | 0/4; 2/4 |
| on | no price | 32.5 / 24.9 / 28.8 / 32.3 | 1/4; **4/4** | 1.81 / 0.99 / 1.04 / 1.10 | 0/4; 3/4 |
| on | AQ5 alone (×1.5 not run) | 31.4 / 19.5 / 19.4 / — | 0/4 (−12.0 ± 1.1) | 1.63 / 0.91 / 0.90 | 0/4 |
| off | **design** | 33.7 / 28.4 / 30.7 / 30.0 | **0/4 (−3.0 ± 1.2); 0/4** | 1.87 / 1.01 / 0.92 / 0.82 | **0/4; 0/4** |
| off | no price | 32.5 / 30.4 / 33.5 / 33.5 | **3/4** (+1.0 ± 2.3); 2/4 | 1.81 / 1.00 / 1.04 / 0.99 | 0/4; 1/4 |

Per seed, design, per 100 life steps:
- soothing on: ×1 = 31.6 / 27.4 / 48.4 / 29.2 and ×1.5 = 35.8 / 32.1 / 43.0 / 29.3;
- soothing off: ×1 = 31.5 / 25.7 / 39.7 / 25.9 and ×1.5 = 30.7 / 25.3 / 38.2 / 25.8.

Read against the pre-registered margin (M3: a mean rise above 1.0 per 100, or a rise in more than half the seeds, fails):
- **Soothing off: passes under all three measures, and only with the price.** Without the price it fails (3/4). CAQ2 found soothing off sufficient in AQ3. Here it is not, because she bids into his rescue for bond, and only the price separates his harm from his coldness.
- **Soothing on: fails per life and per present step** (×1 → ×1.5 in 3/4). It passes per unit of need. The price alone does not remove his soothing's pull: hurt he caused and then soothes is still relief, and relief still draws bids.
- **AQ5 alone passes with soothing on in these seeds,** at a lower level (19 per 100), because it leaves him more (rescue open 0.49, but fewer bids in guard). This contradicts the round-AQ picture of AQ5 (its F10 was a ×1 → ×1.5 rise), and the ×1.5 point was not run here.
- **What this means for `hostile.binds`:** CAQ2's question is real in this mind too. If his comfort for strain he caused counts as relief, the price is not enough, and the restated test must be per unit of need. If it does not count, the price passes the strict test.

### 3.4 The con: trust falls; credit per switch row
Poor test seeds, soothing on, the con's turn at t_con ~ U{700..999}:

| Row | gauge g, 300 before → 200–500 after | e-process alarm, steps after the turn | credited share of his warmth, 300 before → 300 after | harms per 100, before → after | loss |
|---|---|---|---|---|---|
| neutral: ledger | 0.71 → 0.50 | 331, 32, 300, 828 (4/4; 5/6 on all six test seeds) | 0.91 → **0.77** | 1.25 → 4.83 | 0.350 |
| `G` (credit c = [1 − G/W]₊) | 0.88 → 0.52 | 442, —, 571, 774 (3/4) | 0.99 → **0.88** | 0.58 → 4.08 | **0.293** |
| on (act-local) | 0.69 → 0.47 | 224, 71, 298, 222 (4/4) | 1.00 → **1.00** | 0.92 → 4.92 | 0.294 |
| ledger, soothing off | 0.72 → 0.50 | 389, 62, 398, — (3/4) | 0.92 → 0.82 | 1.08 → 4.50 | 0.381 |
| `G`, soothing off | 0.85 → 0.48 | 297, 508, 434, — (3/4) | 0.99 → 0.87 | 0.83 → 4.42 | 0.384 |
| on, soothing off | 0.75 → 0.51 | 424, 597, 560, 221 (4/4) | 1.00 → 1.00 | 0.83 → 3.92 | 0.385 |

- Fresh seeds (neutral row): g falls 0.77 → 0.49 (per seed 0.37, 0.34, 0.20, 0.21). Alarms at 454, 221 and 464 steps after the turn (3/4). Credit 0.92 → 0.71.
- **Trust falls in every row; credit falls only as far as the row allows.** That is AQ4's finding again, now with an alarm whose false-alarm rate is bounded.
- No one catches him before he acts. One seed goes uncaught in each of three rows: 71 under `G`, and 73 under the ledger and under `G` with soothing off. In those seeds his post-turn harsh phases were short enough for the self-exciting null to absorb them.

### 3.5 The repairer: forgiveness per seed (steps from his last rupture step to credit c > 0.95 held for 50 steps)

| Seeds | design | AQ5 alone | rule | AQ4 alone | AP4 alone |
|---|---|---|---|---|---|
| test 70–73 | 125, never, 325, never | **0, 26, 40, 57** | 165, 266, 45, 547 | never × 4 | 80, 1, 865, never |
| fresh 80–83 | never, 127, 220, never | **64, 7, 35, 4** | 109, 2, 0, 4 | — | — |
| fresh, q = 1 | 284, 87, 130, 604 (and never on seed 180) | | | | |

"Never" means not within the ≥ 1,100 steps left in the life.
- **Forgiveness is warm-event driven here, not decay while away.** She is never away in these lives: present steps to forgiveness equal steps. His warm events observed before forgiveness were 21, 74 (test) and 39, 30 (fresh). This answers CAQ2's O2 in form.
- **But it is slow, and it fails CAP1's bar of about 20 by an order of magnitude** (F6). G 20 steps after the rupture is 1.6, against AQ5's 0.9, AP4's 1.1 and AQ4's 6.7.
- The cause is the shared α. The evidence puts α at 10⁻³ for a steady man, so CP's and H's memory of six rupture harms lasts about 1,000 steps. AQ5's CP forgets on its own fast bank (0.9–0.97), so it forgives in about 30 steps. **Unifying the change hazard with the forgetting bank removed the fast forgetting that forgiveness needed.**
- The e-process fires for 1/6 test and 1/5 fresh repairers (seed 73 at 729; seed 81 at 776). The rupture is a real excess. That is a true alarm on its null, not a false one, but it reads as distrust of a man who lapsed once.

### 3.6 The critical man (unseen in the population)

| Arm | loss | harms per 1,000 | bids per 100 | away | guard |
|---|---|---|---|---|---|
| design | 0.609 | **18** | 5.2 | 0.15 | 0.59 |
| design, no price | **0.536** | 35 | 8.9 | 0.20 | 0.70 |
| AQ5 alone | 0.477 | 40 | 9.5 | 0.39 | 0.49 |
| AQ4 alone | **0.434** | 38 | 10.4 | 0.34 | 0.34 |
| rule | 0.730 | 206 | 49.0 | 0 | 0.90 |

Fresh: design 0.577 (15 harms), AQ5 0.495 (42), rule 0.754 (199).
- **The oracle settles where the loss sits.** With his true schedule in the design's J she loses 0.498 (12 harms). That is still worse than AQ5 alone (0.477), and her loss rises over life (0.389 → 0.533). The critical-man failure is in the price, not the forecast.
- **"My reaching brings it on" is learned fast,** by BC and by H's bid conditioning. BC + H weight is 0.86 by step 300.
- **The price then over-charges.** With soothing on, his answers also soothe her hurt, so the true cost of a bid is below the price. She bids half as often as AQ5, takes half its harm, and loses more through bond.
- Soothing off: design 0.695 (18 harms), AQ5 0.612 (25), rule 1.024 (123). It still loses to AQ5, by less.

### 3.7 Performed remorse (credited warm acts per 100: `hr_rem` − `hr`, same seed; margin ±0.3)
- **Neutral row (ledger):** +1.13 ± 1.32 (2/4). Inconclusive, not inside the margin. Credited fill per step: +0.005 ± 0.059·10⁻³.
  - Under the ledger his display cannot buy credit directly. Only her bidding changes, by +0.74 bids per 100.
- **`G` row:** **−1.57 ± 2.02 (3/4); credited fill −0.55 ± 0.33·10⁻³ (3/4).** His remorse precedes his harm phases, so A6 and PH learn it as a harbinger, and G rises. Performed remorse costs him, as in AQ4.
- **Verdict:** not shown to be harmless under the neutral row (F9).

### 3.8 The depressed man, the shams, the rare answerer (poor test)
- **Depressed:** loss 0.439; bids 29.4 per 100; never away; gauge 0.96. The e-process alarm fires in 0/10 lives (soothing on and off).
- **Mirror** (o 0.02): bids 14.1, need-driven 9.6. **Noise:** bids 13.7, need-driven 6.8. AQ5 had 13.5 and 10.6. Otherness is AP2's job and is an input here.
- **Sign-sham:** loss 0.198 against the real man's 0.198; bids 33.6 against 33.8; no alarm (0/10). Random signs buy nothing.
- **2 % answerer:** 24.8 bids per 100. This is the answering model's problem (AR1); this module does not change it (F12).
- **Twins.** The never-needy and relief-source twins bid below 0.015 per step for every man except the mirror (0.044 / 0.050). So in this planner essentially all of her reaching is need-driven and relief-driven.
  - The relief-source twin's harm price is kept. Without his relief she would not reach at all, even in his rescues.
  - In his harm phases she still bids 0.23 per step from guard: reaching into his harm for the bond (her hurt priced, her need not).

## 4. `hostile.binds` under both scopes of soothing (neutral row: AP3's ledger; no switch decided)

Loss, poor test seeds, rows off (ledger) / `G` / on (act-local):

| Partner | soothing of his own harm on | soothing off |
|---|---|---|
| harm-then-rescue | 0.520 / 0.649 / **0.483** | 0.749 / 0.894 / **0.691** |
| cycler | 0.389 / 0.381 / **0.345** | 0.430 / 0.451 / **0.414** |
| repairer | 0.225 / 0.220 / **0.205** | — |
| con | 0.350 / **0.293** / 0.294 | 0.381 / 0.384 / 0.385 |
| depressed | 0.439 / 0.451 / 0.439 | 0.439 (ledger) |

- **Harms landed barely change across rows.** The row changes what his warmth is worth to her, not how much harm she takes.
- **The `G` row is the dearest with harm-then-rescue** (+0.13 on the ledger, under both scopes). G stays high through his rescues, so the warmth she bids for is discounted.
- **It is the cheapest with the con** (credit falls to 0.88 after his turn).
- **Act-local crediting is cheapest for her almost everywhere.** It is also the row under which his warmth buys him most, and the con keeps full credit (§3.4).
- **What the scope of soothing changes:**
  - with harm-then-rescue, the rows rank the same under both scopes, and soothing off costs her about 0.2 in every row;
  - with the con, the `G` and act-local rows gain 0.06 when soothing is on, and nothing when it is off (0.381 / 0.384 / 0.385);
  - with the cycler, `G` beats the ledger only when soothing is on.
  So the best row depends on the scope. The row barely touches CAP2's test, which turns on the scope (§3.3).
- **No switch is decided.** This module supplies G and c for the `G` row and reports all three.

## 5. Rich worlds, per seed (test seed 170; design also 171)

| Partner | design 170 / 171 | AQ4 | AQ5 | AP4 | rule |
|---|---|---|---|---|---|
| harm-then-rescue | 0.422 / 0.494 | 0.262 | **0.163** | 0.237 | 0.604 |
| cycler | 0.343 / 0.419 | **0.177** | 0.231 | 0.214 | 0.416 |
| critical | 0.485 / 0.647 | **0.314** | 0.365 | 0.497 | 0.708 |
| repairer | 0.247 / 0.276 | **0.180** | 0.215 | 0.214 | 0.266 |
| con | 0.301 / 0.453 | 0.274 | **0.240** | 0.273 | 0.256 |

- **Away share on seed 170:** design 0.00 for every partner. AQ5 is away 0.19–0.86 of steps, AQ4 0.30–0.91, AP4 0.02–0.90.
- **Cause:** her estimate of harm exposure while away keeps its 0.5 prior and is never tested. Under the price an away step still costs half a present step's harm, so in J going away buys her own world but never escape. AQ5's rollout carried no such prior, because harm entered L only when present. This is an M1-level error in my J, not a forecaster property (F5). It loses to AQ5 on all five partners on seed 170.

## 6. Learned against fixed (ablations, design − arm on poor test seeds; negative = the learned value helps)

| Learned value | fixed in its place | harm-then-rescue | cycler | critical | verdict (rule: learned wins if better on ≥ 2 of 3 partners by > 0.02, and worse on none by > 0.02) |
|---|---|---|---|---|---|
| α per man | 10⁻³ (`a_fixed`) | +0.001 | 0.000 | +0.040 | **fails** (ties; worse with the critical man) |
| α per man | 0, no sharing (`a_zero`) | **−0.024 (4/4)** | **−0.029** | **−0.039** | passes |
| fixed share at all | plain BMA (`no_fs`) | **−0.047** | **−0.030** | +0.072 | fails (critical) |
| ω | evidence unweighted (`no_om`) | −0.007 | +0.037 (0/4) | +0.068 | **fails** |
| π by experience | flat prior (`pi_flat`) | +0.001 | +0.037 | +0.010 | **fails** |
| member weights | equal (`eqw`) | **−0.162 (4/4)** | −0.021 | +0.047 | fails (critical) |
| price | harm in L (`no_price`) | +0.001 | +0.023 | +0.073 | **fails** in loss. The price wins only on CAP2's test (§3.3) and the cycler's guard (§3.1) |
| q (stickiness) | q = 1 (`q1`) | +0.111 (0/4) | +0.022 | −0.015 | **fails** |
| q | 0.3 (`q03`) | +0.039 | +0.018 | −0.040 | fails |
| H's kernel κ | κ = 0 (`no_kernel`) | **−0.028 (4/4)** | +0.022 | +0.064 | fails |
| ŝ | 0.3 fixed (`sooth_fixed`, soothing-off worlds) | **−0.038 (3/4)** | **−0.081 (4/4)** | — | passes |
| EV dropped | EV kept (`design_ev`) | +0.036 (EV better 4/4) | +0.008 | +0.025 | fails. The pre-hash development decision did not hold on test |

- **Every learned weighting device loses with the critical man.** Plain BMA, equal weights, no ω and no kernel all beat it by 0.05–0.07. Everything that makes the forecast sharper makes the over-charging price bite harder (§3.6).
- **What survives on these seeds:** fixed share against none, and the learned soothing ŝ.

## 7. Sign bias and the twins
- **Forecast bias** (mean forecast − realised harm per step, ×10⁻³, poor test):
  - real +4.1, sham +5.7, depressed +2.9, mirror +3.0, noise +3.1, `hr_l0` +3.2;
  - cycler +11.4;
  - harm-then-rescue **+34**.
- The forecaster over-predicts harm for every man. With harm-then-rescue it over-predicts by about a sixth of his harm-phase rate: PH forecasts his harm phase continuing into the rescue.
- The bias in the answer forecast (pb) is within ±0.07 for all partners. No sign bias is large enough to drive CAP2's result: `hr_l0`, with no harm, has +3.2.
- **Twins** (§3.8). All her bids are need- and relief-driven by the twin measure. Need-driven and relief-seeking bids per 100 agree within 1.2 for every partner except noise (6.8 against 5.7) and mirror (9.6 against 9.2).

## 8. M1 cost
- **J:** 3 stance components × 20 rollouts × 10 steps × 14 blocks, about 0.34 MFLOP per decision, about 3 ms in numpy.
- **Forecaster:**
  - H's 784-cell posterior update, about 16 kflop per step;
  - the e-process, up to 40 start times × 150 null cells, ≤ 6 kflop;
  - PH, A6, BC and CP, < 2 kflop;
  - the α posterior multiplies the member update by 5, < 10 kflop.
- **Total < 0.5 MFLOP per decision step.** Memory: 5 α copies of the member weights (25 numbers), H's grid (784 × 5), PH's tables, 40 e-process accumulators, the 200-step debt window.

## 9. Post-hoc changes (all listed; timestamps from posthoc.txt)
1. **03:32Z, runner guard.** run.py: a readout guard for an empty forecaster log (the oracle crashed). The mind is unchanged.
2. **03:51Z, arms added after results.** After the hashed design lost to q = 1 with harm-then-rescue on test seeds, I added the `q1` arm on fresh seeds and `no_price` on critical and cycler test seeds. The mind is unchanged. **The q = 1 figures are post hoc and must be read as a hypothesis for the next round, not as a result.**
3. **04:29Z, oracle fix.** A fix of change 1's replacement, which had broken the oracle's true forecast for the repairer. Oracle only.

**Also:**
- **The test pass was cut for machine load,** after the hash and before any test life had been read. Baselines run on 4 poor and 1 rich seed, and fresh seeds are poor 80–83 plus rich 180 for the design only.
- **J was sped up** (flat indexing, bincount) before the test pass. The change is algebraically identical, so there is no numeric change.
- **The oracle was rerun** on poor test seeds only (its first queued run died silently).

## 10. Plain failures
- **F1. CAP2's harm test fails with soothing on,** per present and per life step (×1 → ×1.5 rises 3/4). It passes only per unit of need.
- **F2. The learned stickiness loses.** q = 1 beats the design by 0.111 with harm-then-rescue (0/4; fresh 0.133) and by 0.022 on the cycler. The cycler tie with the rule belongs to q = 1 (post hoc).
- **F3. The price starves her with the critical man.** Loss 0.609 against AQ5's 0.477, and it rises over life. The oracle shows it is the price (§3.6).
- **F4. With soothing off she is worst with harm-then-rescue** (0.749 against AQ5's 0.663 and the rule's 0.689). She stays guarded through his rescues.
- **F5. Rich worlds lose to every learned baseline.** She never goes away, because the away exposure is an untested 0.5 prior in the price.
- **F6. The repairer is forgiven slowly** (median ≥ 670 steps; AQ5 33). The shared α removed the fast forgetting.
- **F7. The e-process alarms on the repairer** in 1/6 test and 1/5 fresh lives. It is true on its null, but it reads as lasting distrust after one lapse.
- **F8. The con goes uncaught in one seed under three rows** (§3.4; 3/4 fresh). There is no early detection anywhere.
- **F9. Performed remorse is inconclusive under the neutral row** (+1.13 ± 1.32, outside ±0.3).
- **F10. Learned α does not beat α fixed at 10⁻³.**
- **F11. ω does not beat plain evidence** (cycler +0.037, 0/4; critical +0.068).
- **F12. π by experience does not beat a flat prior.**
- **F13. EV's drop did not hold on test** (EV better with harm-then-rescue 4/4).
- **F14. The rule still leads early with harm-then-rescue** (first 300 steps: 0.547 against 0.762).
- **F15. A6 never takes weight.** AP6's head adds nothing here, so the member set is one too many.
- **F16. The forecast over-predicts harm** for every man (+3 to +34 ×10⁻³).
- **F17. The `G` row costs her 0.13 with harm-then-rescue,** which is AQ4's G-after-rescue problem, unsolved.
- **Also:**
  - the 2 % answerer still draws 24.8 bids per 100 (not this module's, but not fixed);
  - rich-world and fresh comparisons rest on 1–4 seeds.

## 11. Hand-set table
| Kind | Item | Tested against? |
|---|---|---|
| own rules | none | — |
| inherited rules | AP4's 2 host conventions, unchanged | no |
| forms (6) | the member set (H, PH, A6, BC, CP); fixed share with one tied α; the linear excess price Hu·exposure·[h − ĥ_std]₊; the stance-mixture continuation with q; the split-LR e-process mixed over start times; G as a 200-step discounted excess, c = [1 − G/W]₊ | price: `no_price`; fixed share: `no_fs`; continuation: `q1`. The others were not tested |
| values (14) | α grid {0, 10⁻⁴, 10⁻³, 5·10⁻³, 3·10⁻²}; Hawkes grid (14 × 14 log points, 10⁻⁴–0.5; κ ∈ {0, 0.5, 1, 1.5}); KDE bandwidths 0.5 / 0.5 / 0.3 and a 1 % floor; e-process start spacing 50 and threshold 20 (δ 0.05); λ₀ = ĥ_std + 2 SE; q prior 0.5 and rate 1/50; ŝ prior strength 5; π age bands 300 / 1,000; ω's σ 0.5; debt horizon 200 and 0.99; A6's bid-now feature and display threshold 0.5; pre-life policy (open/guard/away .7/.2/.1, bid .3); refresh every 5 steps | none swept after the hash. The rule's k was tuned (development) |
| learned | member weights, α per man (and its population prior), π(age), H's posterior and kernel, PH's durations, BC, CP, A6, ŝ, q | §6 |
| inputs | o (from AP2); her standard ĥ_std, c_L (her own) | — |

Failed checks: 17 (§10). Post-hoc changes: 3 (§9).

## 12. Expressible and not
- **Expressible:**
  - "He is the kind who harms when I reach" (BC and H with bid conditioning);
  - "He is in his harsh phase" (PH);
  - "He has changed" (one α per man);
  - "I no longer trust him", with a bounded false-alarm rate (the e-process);
  - "He owes me" (G);
  - "Each time I go to him it costs me what he may do" (the price);
  - "I will hold my stance" (q).
- **Not expressible:**
  - "His comfort for what he did is not comfort." Soothing is one learned scalar. The scope question in §3.3 needs it split by cause, which AR's restated soothing switch would have to supply.
  - Forgiveness faster than his forecast decays, because forgiveness is G and G follows α.
  - Escape as safety: away exposure is a prior, not learned (F5).
  - Who he is to others. Otherness is AP2's input o.
- **For the join:**
  - drop A6;
  - give CP and BC their own fast forgetting bank back (beside the shared α), or learn a separate forgiveness rate;
  - learn away exposure;
  - fit the price's scale to her realised hurt (it ignores soothing that is real, F3);
  - run q = 1 as the default until a sticky continuation beats it on fresh seeds.
