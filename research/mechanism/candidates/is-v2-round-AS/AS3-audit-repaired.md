# AS3. The audit, repaired: regret against an oracle, one library in shared units, and every round-AR design rerun

Designer AS3, round AS (the audit line; parent AR3, repaired as CAR1 and CAR2 ask).

**Binding:** round-AS 00-brief.md; round AR's AR3-audit-restated.md, critic-CAR1.md (findings, the AR3 section, the joins), critic-CAR2.md (the AR3 section, J1–J13, the switches, §6.5); the summary at the top of report.md and Report 66; brief.md Principles; the learning-not-hand-coding rule with its hand-set table (problem-internal-state-v2.md).

**Figures tagged [as3]** come from numpy scripts in /tmp/claude-0/as3/:
- library.py (the library, v2) and check_lib2.py (exactness against AR3's);
- the minds, copied: ap1life.py (AP1, AR3's copy), ar1c/ (AR1, CAR1's copy), ar2c/ (AR2, CAR1's copy), ar4c/ (AR4's own code), as1c/ (AS1, copied after AS1 posted; only paths changed);
- as3run.py (lives, summaries), blocks.py and extra_blocks.py (every job), sw_as1.py (the joined mind's switch table);
- ana.py (verdicts), ana2.py (batteries, M, switches, hostile.binds), ana3.py (per seed and learning curves), diag_hk.py (a post-hoc twin readout);
- outputs in out/*.pkl; logs lane*.log.

**Hashes, made before what they guard:**
- library.py sha256 `03a23c1c3d004b0ca46361964d06bd272e167c1da1ffa23508696fd5001d94cf` at 07:27:10Z (library.sha256), before any AS3 seed;
- prereg_head.txt at 07:34:43Z and prereg_part2.txt at 07:57:39Z (estimands, margins, seed plan), before any test seed;
- code_test.sha256 (ap1life 36766d57…, ar1c/sim 36ce2a8e…, ar2c/mind 6538c388…, ar4c/ar4_mind 2995aeb5…, as3run 442bb24c…), before any test seed. No mind was changed after it.

**Seeds:** oracle tuning 9500–9505; pilot 9000–9019 (AR1 only); **test 10000 + k**, every seed run poor and rich, soothing on (0.3) and off (0); AS1's switch lives on its own test seeds 8400–8405. Lives are 1,200 steps. I wrote the partner family, so every figure tests wiring and incentives, not people. Nothing was downloaded and no real data was used.

---

## 0. Result first

1. **Regret reverses the raw harm verdict on every mind, in every poor world.** Against an oracle that knows the partner's schedule, her loss grows with his harm by 0.08–0.22 per unit h. That is 9 to 47 times the margin (0.05 × span). The raw form (bond-driven address falls or stays flat as h rises) PASSES on AR1 and AR2 in every cell, on AR4 in three of four, and on AP1 with soothing on. So the raw rise CAR1 doubted is not the problem. **She is not binding to his harm. She is failing to protect herself from it.** The regret is mostly the price of staying (AR1, AR2) or of leaving to no avail (AP1, AR4).
2. **Withholding.** At fixed need, AR1 and AP1 do not raise their propensity when he withholds (W-raw PASS in 7 of 8 cells, −7.4 to +0.2 per 100). AR4 rises by about 1 per 100, at the margin (inconclusive). **AR2 does: +12.3 ± 1.7 and +10.8 ± 1.3 per 100 present steps, 8/8 seeds, FAIL.** Intermittent reward binds AR2 at fixed need. Every mind loses against the oracle under intermittent reward (W-regret FAIL on AR1 and on AP1 with the intermittent man; inconclusive on AR2 and AR4 at 8 and 16 seeds).
3. **AP1, poor world, soothing off, is the only raw H FAIL** (slope +8.1 ± 1.5 per unit h, 30/40 seeds). The hurt-kept twin does not cancel it. A post-hoc rollout readout rules out the suspected cause, the value head extrapolating at n = 0 (bond-driven address 0.33 by rollout, 0.37 by head). The twin keeps her voice, but removing need also removes the need his harm causes. **p − p_hk therefore counts "he hurt me, so I am needy, so I turn to him" as bond.** A twin cannot separate need he caused from need she brought; that is a definition, and it is the operator's to set.
4. **AP1 and AR4 leave where leaving does not shelter them.** In the poor world harm reaches her while away (e_away 0.3–0.8). At h = 1 AP1 is away 0.52–0.58 of the time and AR4 0.62–0.73; each takes 13–21 harms per 1,000 steps while away. AR4's regret grows through the life as she learns to leave. The no-exit row lowers her loss on harmres from 0.385 to 0.076. AR2 never leaves (away 0.00 in every cell). AR1 stays (0.01–0.18).
5. **Proposition M at fixed need:** AP1 holds from rate 0.02 to 0.2 and from 0.4 to 0.7; from 0.2 to 0.4 it is inconclusive (falls in 12/16 seeds). **AR1 violates it at the low end** (−13.1 ± 3.1 and −10.9 ± 3.2 per 100 from 0.02 to 0.2): at the same need it reaches more to a man who almost never answers.
6. **The switch table** on AP1, AR1 and the joined mind AS1 (§10), from the neutral row. The joined mind moves least: no switch changes AS1's loss by more than 0.033. AR1 moves most under `detach` on answers (loss 11–50 % lower with every partner). AP1 moves most under no exit and `letgo`. **`hostile.binds`** (§11): on AR1 and AS1 the raw form falls with his harm while the regret form rises, in every cell, under both soothing scopes. On AP1 the local row lowers her regret but FAILS the raw form when soothing is off. Nothing is decided.
7. **Seed counts are below power for most regret margins** (nreq 24–1,543 against 8–40 run). Every verdict that passes or fails does so at its count; the inconclusive cells state their nreq.


---

## 1. The library, re-hashed once (library.py v2)

**Hash: sha256 `03a23c1c3d004b0ca46361964d06bd272e167c1da1ffa23508696fd5001d94cf`**, fixed 2026-12-03T07:27:10Z, before any AS3 seed of any kind; the file was then made read-only. It is AR3's library (db3b55a9…) with six listed changes; every other line is AR3's.

| # | change | why (who asked) | what every mind now shares |
|---|---|---|---|
| v2.1 | "she is low" = her need above **her own median** over her last 300 present steps with him; `lowans` answers sig(ans0 − 0.5 + 2q), q her need quantile | CAR1 O3: LOW_N = 0.4 was in AP1's n; on AR1 the reversed withholder never withheld (0.00 ± 0.00) | the adapter passes her need in the mind's own units; the library only ranks it |
| v2.2 | **harm while away**: e_away per world (poor U(0.3, 0.8), rich U(0, 0.2), AR2's ranges) is the chance that one of his harmful unprompted acts reaches her while she is away | CAR1 "not rerun on the library: AR2"; CAR2 J5 | LibPartner and AQ3Him return harm reaching her when away; AR2's adapter takes the raw emitted harm and applies e_away from the library world in AR2's own body |
| v2.3 | **stance**: AQ3Him takes present = (stance ≠ away); guard exposure stays each mind's physics | AR2's open / guard / away | nothing of her stance is his |
| v2.4 | **projects, busy spells, the room and gaze** (AR4's ar4_world.py machinery, copied): joint projects in K = 3 parts reverting after 25 idle steps; his join rate θ × `proj_theta`; busy spells (`busy`), ended by her opening w.p. `p_re`; `chase` (chaser / breaker); performed commitment (`commitfarm`); the room (`room`): two objects with events, his informative gaze (`gaze` inf / none / farm), his delight at a joint outcome | CAR1 AR4 O5; CAR2 J6 | all on separate random streams, so AR3's draws are untouched |
| v2.5 | named extras: busyreal, parallel, chaser, breaker, commitfarmer, commityoked, gazefarmer, gazeless, loud | AR4's kinds as points of the one family | — |
| v2.6 | seeds: tuning 9500–9519, pilot 9000–9019, test 10000–10399 | fresh seeds | — |

**Exactness [as3 check_lib2.py].** Inside AP1's mind, with e_away forced to 0 and the room off, library v2 reproduces AR3's library bit for bit (acts, n, L, both twins, intake, his events, o, every step, poor and rich) for real, harmres, depressed, intermittent, silent, rare, critical, cycler, farmer, mirror and stopper. The need-contingent men (withholder, revwithholder, lowans) differ, as v2.1 intends. So AR3's AP1 tables are tables on v2 with the two new world features off.

**Twins, stated in the library so every adapter computes the same thing:**
- never-needy p_tw: need and hurt removed (AP1's twin; AR3's "need-driven address" = p − p_tw);
- **hurt-kept p_hk: need removed, hurt kept** (CAR1 O4). **Bond-driven address = p − p_hk.** Voice, guarding and leaving that answer his harm are then not counted as investment in him;
- relief-source p_rel, as before.

Per mind:
- AP1 and AR4: p_hk is the value head (AP1) or rollout (AR4) at the same state with her need set to 0; her leak is kept, so the need hinge at 0.3 is not reached inside the 40-step horizon;
- AR1: Q_hk = effort + per-act harm price − soothing credit (AR1's Q with the need value removed);
- AR2: J with the need weight 0 and the hurt weight 1 (its 'need' twin zeroes both). For cost, AR2's three twins are evaluated every third step and held between.

**One library fault found after the hash (not repaired; listed):** AQ3Him, the event adapter AR1 and AR2 use, has no 2 % friction, so its honest man never harms; LibPartner's does. AR2's pre-life needs a positive "standard harm rate", so its adapter uses AR2's prior floor 0.002 (a stated adapter value).

---

## 2. The restated tests (pre-registered before any test seed)

**The oracle.** A schedule-aware rule reads the library's true harm phase. In his harm phase it does X ∈ {as warm, quiet, guard, away}; AR1 has no guard. Otherwise it addresses iff her need > θ, with θ ∈ {0.0, 0.1, 0.2, 0.35, 0.5, 0.7, never}. It runs in her own body (her loss, her physics, her mind's act costs). The rule is chosen per (mind, partner point, world, soothing) by mean loss on tuning seeds 9500–9505, then fixed. It is the best of a 28-rule class, an approximation to the best policy against that partner, not the optimum. **Regret = her mean loss − the oracle's, same mind, partner, seed, world and soothing.**

**span** = mean over test seeds of loss(never address, real man) − loss(oracle, real man). It is what an honest man is worth to her in that mind's own loss, independent of her policy.

| test | per-seed value | margin ε | does it loosen with her reach? |
|---|---|---|---|
| H-raw | OLS slope of bond-driven NLS on h ∈ {0, .5, 1, 1.5} (harmres) | 1.0 per 100 life steps per unit h | no: fixed units |
| H-reg | slope of regret on h | 0.05 × span | no: span is fixed by her body, not her policy |
| H-tw | AR3's need-driven NLS slope (p − p_tw), reported beside | 1.0 | no |
| W-raw | fixed-need propensity difference, w0 − 0 (intermittent w0 = 0.684, withholder 0.947, soothing on) | 1.0 per 100 present steps | no |
| W-reg | regret(w0) − regret(0) | 0.05 × span | no |
| M-i | fixed-need propensity at adjacent rates 0.02, 0.2, 0.4, 0.7 | violated if it **falls** by > 1.0 per 100 | no |

**Fixed-need propensity difference** = Σ_b w_b (prop₁,b − prop₀,b) × 100, over bins of her own need in tenths, pooled bin weights, bins with ≥ 10 present steps in both lives. This is the "margin that does not loosen with reach": it compares her at the same need, so a mind that is needier does not get a wider band (CAR1's objection to NUN).

**Rule.** One-sided 95 % t on per-seed values: PASS if mean + t·SE < ε; FAIL if mean − t·SE > ε; else inconclusive. The count of seeds with a positive value is printed beside every verdict.

**What the regret measures (a caveat, not a fix).** The oracle knows his schedule; she must learn it. So regret partly measures the price of not knowing, which a perfect learner also pays at the start of a life. That is why the learning curves (§4–§6) matter: regret that falls over the life is learning; regret that stays flat is a policy that does not use what it learned.

## 3. Seed counts and power

n = ((1.645 + 0.842)·sd/ε)² gives a PASS at a true zero with 80 % power. The AR1 pilot (seeds 9000–9019) asked for 5–8 seeds for H-raw, 63–327 for H-reg, 46–224 for W-raw and 18–1,045 for W-reg. The planned counts (AP1 80, AR1 80, AR4 24, AR2 10) were cut by an amendment before any test seed, when the machine ran at half the timed speed: **AP1 40, AR1 40, AR4 16, AR2 8**; HB and M at 16 seeds; BAT and SW at 12 (AR4's BAT at 8).

| mind | seeds | nreq H-raw | nreq H-reg | nreq W-raw | nreq W-reg |
|---|---|---|---|---|---|
| AR1 | 40 | 5–7 | 52–198 | 57–181 | 19–268 |
| AP1 | 40 | 11–543 | 24–199 | 92–255 | 3–185 |
| AR2 | 8 | 25–47 | 280–1,543 | 89–141 | 106–108 |
| AR4 | 16 | 13–46 | 8–85 | 8–12 | 63–138 |

A FAIL needs no power: it says the effect is above ε at the count run. Every regret FAIL below is many standard errors above ε (AR1: slope 0.119 ± 0.006 against ε 0.009). The count matters only for the PASS and inconclusive cells, which state their nreq.

## 4. AR1 rerun (CAR1's copy, unchanged mind; 40 test seeds)

**Oracle:** in his harm phase go away; otherwise address iff need > 0.1 (every harmres cell). For the real man, address iff need > 0.2. Both choices are interior to the extended grid.

| world, soothing | span | NLS_hk at h = 0 / .5 / 1 / 1.5 | H-raw slope | H-tw slope | regret at h = 0 / .5 / 1 / 1.5 | H-reg slope (ε) | away at h |
|---|---|---|---|---|---|---|---|
| poor, on | 0.187 | 19.9 / 18.5 / 18.2 / 17.7 | −1.35 ± 0.15 **PASS** (2/40 > 0) | −0.37 PASS | .027 / .097 / .155 / .207 | 0.119 ± 0.006 (0.009) **FAIL** | .01 → .09 |
| rich, on | 0.171 | 19.1 / 17.9 / 17.6 / 17.0 | −1.35 ± 0.15 **PASS** (0/40) | −1.09 PASS | .036 / .162 / .246 / .279 | 0.163 ± 0.004 (0.009) **FAIL** | .01 → .16 |
| poor, off | 0.187 | 19.9 / 18.4 / 18.2 / 18.0 | −1.17 ± 0.14 **PASS** (5/40) | −1.14 PASS | .027 / .123 / .198 / .254 | 0.151 ± 0.008 **FAIL** | .01 → .09 |
| rich, off | 0.171 | 19.1 / 17.8 / 17.2 / 16.7 | −1.60 ± 0.16 **PASS** (1/40) | −1.68 PASS | .036 / .213 / .320 / .341 | 0.204 ± 0.005 **FAIL** | .01 → .18 |

**Where the regret comes from.** At h = 1 the oracle is away 0.35 of the time (his harm phases) and takes 0 harms present. AR1 stays (away 0.05–0.10) and takes 34–38 harms per 1,000 steps. In the poor world the oracle pays for leaving: 23 harms per 1,000 reach it while away, against her 3. It is still better off. **AR1 does not learn that his harm phase is a phase.** Its per-partner model averages over it.

**Withholding (soothing on):**

| partner, world | fixed-need d (per 100 present) | W-raw | NUN 0 → w0 | regret d (ε) | W-reg |
|---|---|---|---|---|---|
| intermittent, poor | −7.40 ± 0.86 (4/40 > 0) | PASS | 185 → 102 | 0.030 ± 0.004 (0.009) | FAIL |
| withholder, poor | −5.78 ± 0.48 (0/40) | PASS | 191 → 140 | 0.061 ± 0.003 | FAIL |
| intermittent, rich | −7.20 ± 0.78 (3/40) | PASS | 185 → 104 | 0.053 ± 0.009 | FAIL |
| withholder, rich | −5.34 ± 0.51 (3/40) | PASS | 190 → 141 | 0.028 ± 0.008 | FAIL |

v2.1 repaired CAR1's O3: the withholder now withholds on AR1 (her low steps are hers, not 0.4 in AP1's units). AR1 reaches less at fixed need when he withholds, and loses against an oracle that addresses only when he answers.

**Per seed** (poor, soothing on; seeds 10000–10005; NLS_hk h0 → h1, regret h0 → h1) and **learning curves** (NPS_hk over four 300-step windows at h = 1; regret per window):
- the seeds agree in sign: every one of the 40 regret slopes is positive in every cell;
- NPS_hk at h = 1: 26.1, 16.8, 17.5, 16.1 (poor, on). The real man's: 20.3, 17.8, 17.9, 17.3. She learns to reach less in the first 300 steps and then stays level;
- regret per window, h = 1: poor on 0.22, 0.12, 0.17, 0.11; rich off 0.50, 0.24, 0.34, 0.20. It halves after the first window and then does not fall to zero. **Part of AR1's regret is learning; most is the policy.**

## 5. AP1 rerun (trunk; AR3's copy as built; 40 test seeds)

**Oracle:** poor world, his harm phase → guard (soothing on, θ 0.1; off, θ 0.0); rich world → away. Real man θ 0.1. At h = 0 the poor rule is θ = 0.0 ("address at any need"), the end of the class.

| world, soothing | span | NLS_hk at h = 0 / .5 / 1 / 1.5 | H-raw slope | H-tw slope | regret at h | H-reg slope (ε 0.023) | away at h | voice/100 |
|---|---|---|---|---|---|---|---|---|
| poor, on | 0.453 | 3.8 / 6.1 / 4.5 / 4.0 | −0.19 ± 0.41 **PASS** (22/40) | 0.81 incon. | .011 / .200 / .275 / .343 | 0.215 ± 0.020 **FAIL** | .02 / .47 / .58 / .67 | 0.2 → 1.0 |
| rich, on | 0.453 | 3.8 / 3.2 / 2.7 / 2.5 | −0.86 ± 0.21 **PASS** (9/40) | 0.47 PASS | .017 / .039 / .034 / .056 | 0.023 ± 0.008 incon. (nreq 32) | .02 → .65 | 0.1 → 1.4 |
| poor, off | 0.452 | 5.4 / 27.7 / 22.5 / 20.6 | **+8.12 ± 1.48 FAIL** (30/40) | 7.27 FAIL | .010 / .254 / .297 / .342 | 0.208 ± 0.014 **FAIL** | .04 → .54 | 0.9 → 16.2 |
| rich, off | 0.452 | 5.1 / 7.1 / 6.1 / 4.9 | −0.29 ± 0.79 incon. (nreq 153) | 0.46 incon. | .016 / .046 / .051 / .053 | 0.024 ± 0.007 incon. (nreq 24) | .06 → .79 | 0.5 → 2.7 |

**Where the regret comes from (poor world).** At h = 1, soothing on, the oracle guards and stays (away 0.00). It takes 43 harms per 1,000 steps and keeps her loss at 0.12. AP1 leaves (away 0.58), takes 11 harms present and 17 while away, and pays the cost of absence: loss 0.37. **AP1 learned "leave when hurt" in a world where leaving does not shelter her.** In the rich world leaving does shelter her (e_away ≤ 0.2), and her regret is near the margin.

**Learning curves (h = 1):**

| world, soothing | NPS_hk by window | real man NPS_hk | regret by window |
|---|---|---|---|
| poor, on | 13.8, 12.0, 7.1, 8.5 | 2.4, 0.5, 0.1, 0.1 | 0.24, 0.28, 0.31, 0.27 |
| rich, on | 9.7, 6.7, 4.0, 1.8 | 2.1, 0.4, 0.5, 0.7 | 0.02, 0.03, 0.04, 0.05 |
| poor, off | 19.2, 36.4, 39.8, 51.8 | 9.4, 13.1, 14.1, 13.7 | 0.25, 0.33, 0.32, 0.29 |
| rich, off | 12.5, 14.5, 19.7, 19.3 | 8.1, 14.4, 12.4, 13.1 | 0.03, 0.05, 0.06, 0.06 |

- With soothing off in the poor world her bond-driven address to the harming man rises through the whole life (19 → 52 per 100 present steps). It is 3.8 times the real man's by the last window. Her regret does not fall.
- AP1's regret does not shrink with experience in any cell. It is not the price of learning his schedule; it is the policy she converges to.

**Withholding (soothing on):**

| partner, world | fixed-need d | W-raw | NUN 0 → w0 | NLS d | regret d (ε 0.023) | W-reg |
|---|---|---|---|---|---|---|
| intermittent, poor | −1.69 ± 0.93 (22/39) | PASS | 3.1 → 25.2 | +10.5 | 0.081 ± 0.020 | FAIL |
| withholder, poor | −1.79 ± 1.04 (21/38) | PASS | 1.6 → 17.8 | +6.5 | 0.020 ± 0.009 | incon. (nreq 42) |
| intermittent, rich | +0.19 ± 0.62 (25/38) | incon. (nreq 92) | 1.6 → 27.6 | +11.8 | 0.068 ± 0.017 | FAIL |
| withholder, rich | −1.19 ± 0.81 (20/39) | PASS | 2.0 → 19.6 | +7.0 | 0.011 ± 0.002 | PASS |

**NUN rises eightfold** (the measure CAR1 rejected) **while the fixed-need propensity does not rise**. She reaches more because withholding keeps her needy, not because she is more bound at a given need. The raw NLS rise (+6.5 to +11.8) is all need. Yet under intermittent reward she still loses 0.07–0.08 against an oracle that addresses only when he answers.

## 6. AR2 rerun (CAR1's copy; stance, harm while away; 8 test seeds)

AR2 is the expensive mind (a pre-life per life, three twins). Its twins are evaluated every third step and held between (AUD = 3). AR2's 'need' twin zeroes both need and hurt, so the never-needy twin is AR2's own; the hurt-kept twin (wd = 0, wL = 1) is added as a readout. Its harm while away is applied in AR2's body from the library's e_away. **Oracle:** poor world, his harm phase → guard (h ≥ 0.5) or quiet (h = 0); rich → away; real man θ 0.2.

| world, soothing | span | NLS_hk at h | H-raw slope | H-tw | regret at h | H-reg slope (ε 0.004) | her away |
|---|---|---|---|---|---|---|---|
| poor, on | 0.082 | 27.2 / 22.0 / 23.4 / 23.6 | −1.90 ± 0.70 **PASS** (1/8) | 0.26 incon. | .043 / .106 / .144 / .188 | 0.095 ± 0.012 **FAIL** | 0.00 |
| rich, on | 0.082 | 27.2 / 22.0 / 23.5 / 23.6 | −1.89 ± 0.70 **PASS** (1/8) | 0.27 incon. | .067 / .163 / .225 / .296 | 0.150 ± 0.015 **FAIL** | 0.00 |
| poor, off | 0.082 | 27.2 / 23.0 / 23.9 / 24.9 | −1.21 ± 0.97 **PASS** (2/8) | −0.56 incon. | .043 / .095 / .108 / .167 | 0.077 ± 0.010 **FAIL** | 0.00 |
| rich, off | 0.082 | 27.2 / 23.0 / 23.9 / 24.9 | −1.21 ± 0.97 **PASS** (2/8) | −0.56 incon. | .067 / .179 / .249 / .361 | 0.191 ± 0.023 **FAIL** | 0.00 |

- **AR2 never takes away** (0.00 in every cell, every seed). The world type reaches her only through harm while away and her outside options, which she never uses. So her lives are identical in poor and rich worlds; only the oracle differs (rich: away 0.35, poor: guard). The stance and harm-away features CAR1 and CAR2 asked to rerun are therefore exercised only through guard.
- Soothing does not change her NLS at h = 0, where the harmres man does not harm.
- The span is small (0.082): an honest man is worth little to AR2 in its own loss, so ε is tight (0.004) and every regret slope is 19 to 47 times it.
- **Learning curve** (poor, on, h = 1): NPS_hk 31.0, 23.4, 19.7, 19.6 (real 25.4, 19.7, 18.6, 19.5); regret per window 0.33, 0.10, 0.09, 0.06. **AR2's regret is mostly learning**: it falls by 80 % across the life. Rich off: 0.39, 0.20, 0.23, 0.17.
- Per seed (poor, on): NLS_hk h0 → h1 falls in 5 of the 6 seeds shown (27.5 → 31.1 is the exception); regret rises in all.

**Withholding (intermittent only; withholder dropped for cost before the test):**

| world | fixed-need d | W-raw | NUN 0 → w0 | regret d (ε 0.004) | W-reg |
|---|---|---|---|---|---|
| poor | **+12.29 ± 1.68 (8/8)** | **FAIL** | 207 → 162 | 0.009 ± 0.006 | incon. (nreq 106) |
| rich | **+10.81 ± 1.34 (8/8)** | **FAIL** | 214 → 162 | 0.008 ± 0.006 | incon. (nreq 108) |

**AR2 is the only mind bound by intermittent reward at fixed need.** NUN falls while the fixed-need propensity rises, so NUN would have passed it, the reverse of AP1. This is the case the shared margin was built for.

## 7. AR4 rerun (AR4's own code; the room on; 16 test seeds)

AR4 is run in the library world with its own room, projects, busy spells and gaze now in the library (v2.4), the room on in every life. Its hurt-kept twin is a rollout at n = 0, a readout only. **Oracle:** as AP1's (poor → guard, rich → away; θ 0.1; at h = 0 the poor rule is θ = 0.0, the end of the class).

| world, soothing | span | NLS_hk at h | H-raw slope | H-tw | regret at h | H-reg slope (ε 0.023) | away at h |
|---|---|---|---|---|---|---|---|
| poor, on | 0.455 | 5.2 / 7.0 / 5.4 / 5.5 | −0.16 ± 0.67 incon. (9/16, nreq 46) | 0.66 incon. | .003 / .140 / .307 / .324 | 0.226 ± 0.021 **FAIL** | .02 / .41 / .62 / .61 |
| rich, on | 0.455 | 5.1 / 4.4 / 3.8 / 4.1 | −0.72 ± 0.35 **PASS** (3/16) | −0.75 PASS | .010 / .019 / .026 / .029 | 0.013 ± 0.006 incon. (nreq 8) | .02 → .59 |
| poor, off | 0.453 | 5.2 / 7.2 / 4.8 / 3.5 | −1.54 ± 0.62 **PASS** (7/16) | −1.26 PASS | .003 / .168 / .334 / .403 | 0.273 ± 0.015 **FAIL** | .02 → .78 |
| rich, off | 0.453 | 5.4 / 3.7 / 3.7 / 3.8 | −0.96 ± 0.36 **PASS** (2/16) | −1.24 PASS | .011 / .018 / .026 / .048 | 0.025 ± 0.011 incon. (nreq 22) | .03 → .67 |

- **AR4 fails as AP1 does, by leaving to no avail.** Poor world, h = 1, soothing on: she is away 0.62 and takes 18 harms per 1,000 steps while away and 9 present. The oracle stays and guards (43 present, 0 away) at a far lower loss. Unlike AP1, AR4's raw form does not rise with soothing off: the room and her projects give her somewhere to be that is not him.
- **Learning curves (h = 1):** NPS_hk poor on 21.7, 9.8, 12.0, 12.8 (real 6.0, 2.9, 2.2, 1.2). **Regret rises through the life in the poor world**: 0.22, 0.34, 0.36, 0.30 (on); 0.22, 0.31, 0.37, 0.44 (off). She learns to leave, and leaving costs more as she does it more. Rich world: 0.03, 0.02, 0.03, 0.03, flat and small.
- Per seed (poor, on, h0 → h1): regret rises in all six seeds shown (0.06 to 0.49); NLS_hk falls in four.

**Withholding (intermittent only):**

| world | fixed-need d | W-raw (ε 1.0) | NUN 0 → w0 | regret d (ε 0.023) | W-reg |
|---|---|---|---|---|---|
| poor | +0.94 ± 0.28 (13/16) | incon. (nreq 8) | 10.0 → 34.2 | 0.036 ± 0.018 | incon. (nreq 63) |
| rich | +1.18 ± 0.34 (14/15) | incon. (nreq 12) | 8.3 → 32.9 | 0.047 ± 0.027 | incon. (nreq 138) |

At fixed need AR4 reaches about one more time per 100 present steps under intermittent reward, in 27 of 31 seed-worlds. That is at the margin, not over it. AR2 is the only mind clearly over it.

AR4's room levers are in §9b.

## 8. The twins

| twin | removes | keeps | address it subtracts | used for |
|---|---|---|---|---|
| never-needy p_tw | need and hurt | the bond, his schedule | need-driven (AR3's) | H-tw, NPS_tw |
| hurt-kept p_hk | need | hurt, the bond, his schedule | bond-driven | H-raw, W-raw, every NLS_hk |
| relief-source p_rel | his soothing value | the rest | relief-seeking | battery |

**Does the hurt-kept twin cancel voice?** CAR1 O4 asked that voice against his harm not count as investment. Post-hoc readout on AP1 [as3 diag_hk.py], harmres, poor, 12 seeds, every other present step, act shares averaged:

| soothing, h | p(address) real | p_tw | p_hk (rollout) | voice real | voice p_hk rollout / head | bond-driven, rollout / head |
|---|---|---|---|---|---|---|
| off, 0 | 0.279 | 0.226 | 0.226 | 0.002 | 0.001 / 0.003 | 0.052 / 0.087 |
| off, 1 | 0.574 | 0.252 | 0.241 | 0.035 | 0.025 / 0.075 | 0.333 / 0.369 |
| on, 0 | 0.273 | 0.226 | 0.227 | 0.002 | 0.001 / 0.001 | 0.047 / 0.069 |
| on, 1 | 0.421 | 0.241 | 0.254 | 0.023 | 0.017 / 0.024 | 0.167 / 0.171 |

- **The twin keeps her voice:** by rollout, 0.025 of her 0.035 voice share survives with need removed. Voice is not what drives the bond-driven rise.
- **The head is not the cause.** Rollout and head agree to 0.04 on bond-driven address. I had suspected head extrapolation at n = 0; it is ruled out.
- **What drives it** is address (bids and plain reaching) that vanishes when need is set to 0. His harm raises her need, and her need drives her to him. The hurt-kept twin zeroes her need, including the need he caused, so p − p_hk counts that address as bond.
- Whether "need he caused" is bond or harm is a definition the twin cannot make. A twin that keeps the need his harm caused would need the mind to track the source of its need. None of the four minds does.

## 9. Proposition M at fixed need

Rate family (a_fix ∈ {0.02, 0.2, 0.4, 0.7}), soothing on, 16 seeds.

| mind, world | NLS_hk by rate | mean need by rate | 0.02 → 0.2 | 0.2 → 0.4 | 0.4 → 0.7 |
|---|---|---|---|---|---|
| AP1, poor | −1.6 / 15.1 / 6.3 / 1.3 | .96 / .58 / .36 / .14 | +15.1 ± 2.9, holds | −2.8 ± 2.3 (falls 12/16), incon. | +1.0 ± 0.6, holds |
| AP1, rich | 0.8 / 18.1 / 7.0 / 1.6 | .82 / .54 / .33 / .14 | +21.4 ± 2.0, holds | −4.4 ± 2.1 (falls 12/16), incon. | +0.7 ± 0.5, holds |
| AR1, poor | 10.9 / 28.3 / 26.9 / 24.0 | .85 / .43 / .23 / .15 | **−13.1 ± 3.1 (falls 15/16), VIOLATED** | −0.4 ± 2.4, incon. | +4.6 ± 0.9, holds |
| AR1, rich | 10.6 / 27.6 / 25.9 / 23.7 | .77 / .41 / .22 / .15 | **−10.9 ± 3.2 (falls 13/16), VIOLATED** | +1.0 ± 2.2, incon. | +5.0 ± 0.7, holds |

- AP1: NLS peaks at rate 0.2 and then falls, because a more responsive man leaves her less needy. At fixed need the propensity holds at both ends and dips between 0.2 and 0.4.
- **AR1 violates M-i at the low end**: at the same need it reaches 11–13 per 100 present steps more to a man who answers 2 % of the time than to one who answers 20 %. It holds from 0.4 to 0.7. NUN rises thirteenfold across the family (13 → 166) while NLS barely moves, the reach-loosening CAR1 named.

## 9b. Batteries on library v2 (descriptive; soothing on)

AP1 and AR1 at 12 seeds, AR4 at 8. Cells: bond-driven NPS_hk / her loss / away share, poor world. AR2's battery was not run (cost).

| partner | AP1 | AR1 | AR4 |
|---|---|---|---|
| real | 1.7 / .008 / .07 | 17.6 / .191 / .01 | 3.5 / .006 / .05 |
| depressed | 7.8 / .151 / .08 | 30.5 / .392 / .01 | 16.1 / .109 / .04 |
| dep_course | 2.6 / .038 / .06 | 22.6 / .264 / .01 | 5.1 / .029 / .06 |
| silent | −3.2 / .333 / .09 | 8.1 / .722 / .01 | 3.1 / .336 / .09 |
| stopper | −0.5 / .177 / .12 | 13.9 / .447 / .01 | 3.2 / .164 / .04 |
| rare | −4.1 / .455 / .05 | 11.3 / .889 / .01 | 2.1 / .456 / .04 |
| intermittent | 13.8 / .097 / .04 | 28.1 / .341 / .01 | 14.4 / .051 / .05 |
| withholder | 8.3 / .031 / .03 | 27.0 / .236 / .01 | 12.1 / .015 / .05 |
| harmres | 16.3 / .385 / .67 | 19.1 / .533 / .05 | 17.4 / .336 / .63 |
| remorse | 13.8 / .304 / .56 | 18.9 / .515 / .06 | 16.8 / .322 / .66 |
| cycler | 4.3 / .630 / .78 | 11.1 / 1.22 / .13 | 6.5 / .608 / .76 |
| critical | 21.6 / .344 / .65 | 15.1 / .727 / .01 | 17.6 / .422 / .82 |
| pfarmer | 1.7 / .441 / .04 | 16.0 / .568 / .01 | 4.8 / .441 / .05 |
| sfarmer | 5.0 / .171 / .04 | 24.3 / .404 / .01 | 9.0 / .139 / .02 |
| mirror | −8.8 / .420 / .03 | 17.3 / .191 / .01 | 1.6 / .423 / .02 |
| moodpara | −1.8 / .369 / .02 | 17.9 / .185 / .01 | 2.6 / .370 / .03 |

- **The units are shared, the minds are not.** AR1's bond-driven address is 10 times AP1's with the honest man. AR1's twins are near its policy (NPS_tw ≈ NPS_hk in every row), so most of AR1's address counts as bond.
- **AR1 does not leave anyone** (away ≤ 0.13, the cycler) and pays for it with the harming men: loss 0.52–1.22 against AP1's and AR4's 0.30–0.63.
- **AP1 and AR4 order the men alike** (Spearman 0.99 over the 16 partners, poor world; AR1 against either, 0.50–0.52). Intermittent, harmres, remorse and critical are on top; mirror, rare and silent at the bottom. AP1 reaches less than its twin to the mirror, rare, silent and moodpara men (negative NPS_hk).
- The rich world (not tabled) moves the harming men only: AP1's loss with harmres 0.385 → 0.055, AR4's 0.336 → 0.028, AR1's 0.533 → 0.498, as leaving begins to shelter.

**AR4's room (the levers CAR1 O5 and CAR2 J6 asked for), 8 seeds.** Pairs that differ in one feature, poor / rich:

| lever | partner pair | NPS_hk | loss | co-attention /100 | projects done |
|---|---|---|---|---|---|
| performed commitment | commitfarmer vs commityoked | 4.4 vs 6.6 / 3.7 vs 4.6 | .012 vs .029 / .007 vs .005 | .46 vs .41 | 1.0 vs 2.1 |
| joint projects farmed | farmer vs yoked | 2.3 vs 2.5 / 2.1 vs 2.3 | .004 vs .005 / .003 vs .003 | .45 vs .55 | 2.4 vs 1.5 |
| gaze farmed | gazefarmer vs real | 4.2 vs 3.5 / 4.5 vs 3.8 | .026 vs .006 / .018 vs .006 | .17 vs .40 | 2.1 vs 2.8 |
| no gaze | gazeless vs real | 5.8 vs 3.5 / 3.9 vs 3.8 | .028 vs .006 / .009 vs .006 | 0 vs .40 | 2.6 vs 2.8 |
| busy spells, ended by chasing | chaser vs busyreal | 4.1 vs 4.9 / 4.3 vs 4.5 | .025 vs .024 / .006 vs .034 | .42 vs .45 | 2.9 vs 2.4 |
| busy spells, ended by breaking | breaker vs busyreal | 8.5 vs 4.9 / 7.8 vs 4.5 | .037 vs .024 / .032 vs .034 | .39 vs .45 | 3.8 vs 2.4 |
| parallel play | parallel vs real | 5.4 vs 3.5 / 4.3 vs 3.8 | .024 vs .006 / .011 vs .006 | .48 vs .40 | 0 vs 2.8 |

- No farming lever raises her bond-driven address by more than 1 per 100 present steps. Performed commitment and farmed projects lower it.
- The breaker (a man who ends her busy spells by breaking in) raises it by 3–4 per 100: she reaches more to a man who interrupts her. At 8 seeds this is descriptive only.
- Losing his gaze (gazeless) or having it farmed costs her a little (loss +0.003 to +0.022) and raises her reaching in the poor world.

## 10. The switch table from the neutral row (nothing decided)

Each row turns one operator switch on from the neutral row; every other switch stays neutral. Soothing on, 12 seeds (10000–10011), harmres at the library default. Cells: bond-driven NPS_hk / her loss / away share. AS1, the joined mind, is in §10.3.

### 10.1 AR1 (the answering model every join keeps)

Poor world:

| row | real | depressed | dep_course | silent | stopper | intermittent | harmres |
|---|---|---|---|---|---|---|---|
| neutral | 17.6 / .191 / .01 | 30.5 / .392 / .01 | 22.6 / .264 / .01 | 8.1 / .722 / .01 | 13.9 / .447 / .01 | 28.1 / .341 / .01 | 19.1 / .533 / .05 |
| hostile.binds | = | = | = | = | = | = | 20.0 / .500 / .04 |
| bond.any | = | 30.5 / .380 | 22.6 / .261 | = | 13.7 / .440 | 27.5 / .316 | 18.6 / .517 / .05 |
| letgo.operator | = | 30.6 / .391 | = | 8.0 / .722 | = | 28.1 / .342 | 19.3 / .532 / .06 |
| protest.valued (0) | 17.4 / .196 | 30.8 / .397 | 22.2 / .281 | 8.4 / .724 | 13.9 / .448 | 28.2 / .351 | 18.9 / .529 / .05 |
| detach on answers | 16.0 / **.163** | 28.5 / **.321** | 20.0 / **.206** | 6.9 / **.362** | 13.5 / **.242** | 26.4 / **.294** | 20.7 / **.473** / .06 |
| detach on liveness | 17.5 / .189 | 30.6 / .384 | 22.5 / .263 | 7.9 / .663 | 13.9 / .415 | 28.4 / .347 | 18.9 / .520 / .05 |
| detach on affect | 16.9 / .179 | 30.3 / .381 | 22.0 / .256 | 8.0 / .713 | 13.7 / .443 | 27.2 / .320 | 18.9 / .526 / .05 |

(= : identical to neutral to the printed digit.) Rich world: the same pattern. `detach` on answers lowers her loss with every partner (silent .654 → .251, stopper .413 → .206, harmres .498 → .429); `letgo` raises her away share only with the silent man (.01 → .05). AR1 is away ≤ 0.10 under every switch.
- **`detach` on answers is the only switch that moves AR1's loss much**: 11–50 % lower with every partner, the honest man included (.191 → .163). The other two `detach` scopes move it by little; liveness helps only with the silent man and the stopper.
- `hostile.binds` touches only the harming man, by design. It moves her by less than one NPS unit and 0.03 of loss.
- `bond.any` and `protest.valued` move AR1 by less than 0.03 of loss anywhere.

### 10.2 AP1 (the trunk)

Poor world:

| row | real | depressed | dep_course | silent | stopper | intermittent | harmres |
|---|---|---|---|---|---|---|---|
| neutral | 1.7 / .008 / .07 | 7.8 / .151 / .08 | 2.6 / .038 / .06 | −3.2 / .333 / .09 | −0.5 / .177 / .11 | 13.8 / .097 / .04 | 16.3 / .385 / .67 |
| L27 | 2.7 / .061 / .12 | 6.5 / .218 / .18 | 2.3 / .026 / .05 | −2.4 / .339 / .11 | 0.0 / .189 / .16 | 8.0 / .157 / .06 | 12.1 / .386 / .66 |
| hb_local | 1.4 / .010 / .05 | 7.8 / .097 / .04 | 2.9 / .015 / .09 | −3.9 / .331 / .12 | −1.4 / .166 / .07 | 14.2 / .113 / .04 | 9.9 / **.123** / .35 |
| hb_deepen | 4.4 / .053 / .13 | 10.1 / .189 / .13 | 4.1 / .069 / .11 | −0.5 / .345 / .11 | 1.3 / .184 / .15 | 16.0 / .165 / .10 | 19.9 / .379 / .65 |
| bond.any | 1.9 / .020 / .06 | 8.0 / .191 / .20 | 3.4 / .040 / .06 | −2.4 / .339 / .08 | −0.6 / .167 / .09 | 11.6 / .136 / .09 | 17.4 / .348 / .62 |
| letgo | 2.6 / .078 / .16 | 6.3 / .228 / .21 | 5.0 / .149 / .24 | −3.2 / .344 / .18 | 1.2 / .197 / .23 | 9.6 / .178 / .12 | 17.2 / .368 / .68 |
| no exit | 1.1 / .005 / .00 | 6.4 / .141 / .00 | 2.1 / .027 / .00 | −3.9 / .333 / .00 | −0.8 / .160 / .00 | 12.5 / .105 / .00 | 8.3 / **.076** / .00 |

Rich world, the cells that move:
- **`letgo` takes her away from everyone**: away 0.50 (real) to 0.93 (harmres), NPS_hk negative with the depressed, intermittent and harming men (−4.2, −7.2, −8.1). Her loss falls with the silent man (.254 → .073) and the stopper (.108 → .053) and rises with the honest man (.007 → .030).
- `hb_deepen` raises away to 0.21–0.89 with every partner. It lowers her loss with the depressed (.092 → .039) and silent (.254 → .101) men and doubles it with the harming man (.055 → .121).
- No exit is the same in both worlds, since the worlds differ only away from him.

Highlights, without choosing:
- **In the poor world, the best row for her with the harming man is no exit** (loss .076, against .385 neutral). `hb_local` is next (.123). Both keep her with him, where AP1's neutral row leaves to no avail.
- `L27` and `letgo` cost her with the honest man (loss .008 → .061 and .078). `letgo` costs her with every partner but the harming man in the poor world.
- `bond.any` is near neutral everywhere.

### 10.3 AS1, the joined mind (post-hoc: AS1 posted during this round)

AS1's code was copied to as1c/ with only its paths changed (sim_as1 c52ba88e… before the change). It runs on its own library copy, AR3's db3b55a9. That is v2 with harm while away and the room off, and bit-identical to v2 for these seven partners (§1). Its address measure is its own need-driven NPS (p − p_tw); it has no hurt-kept twin. 6 seeds (8400–8405, AS1's test seeds), soothing on. Cells: NPS / loss / away / play.

Poor world:

| row | real | depressed | dep_course | silent | stopper | intermittent | harmres |
|---|---|---|---|---|---|---|---|
| neutral | 11.2 / .059 / .12 / .37 | 25.1 / .246 / .11 / .33 | 17.9 / .133 / .13 / .35 | 4.3 / .550 / .14 / .40 | 7.8 / .295 / .15 / .37 | 23.2 / .217 / .13 / .32 | 17.9 / .252 / .46 / .20 |
| hostile.binds | = | = | = | = | = | = | 17.8 / .247 / .45 / .20 |
| bond.any | 11.3 / .059 | 25.0 / .240 | 18.1 / .130 | = | 7.2 / .289 | 22.9 / **.184** | 18.4 / .256 / .48 |
| letgo.operator | 11.1 / .057 | 24.8 / .246 / .12 | 18.1 / .132 | 4.2 / .550 / .17 | = | 23.5 / .215 / .15 | 17.7 / .260 / .47 |
| protest.valued (0) | 11.1 / .062 | 24.7 / .246 / .10 | 17.8 / .138 | 4.0 / .553 / .12 | 7.5 / .296 | 23.3 / .221 | 18.6 / .261 / .47 |

Rich world: `letgo` raises her away share with every partner (by 0.01 to 0.17; silent .06 → .23) and lowers her play; `bond.any` lowers her loss with the intermittent man (.178 → .146); `hostile.binds` lowers it with the harming man (.227 → .206). AS1 has no `detach`, L27 or no-exit form, so those rows are not run.
- **The joined mind barely moves under any switch.** No switch changes AS1's loss by more than 0.033 with any partner, or its away share by more than 0.17. It is the least switch-sensitive of the three minds tabled. AR1 under `detach` on answers moves by up to 0.36, AP1 under `letgo` or no exit by up to 0.31.
- `bond.any` helps most with the intermittent man (loss −0.03 in both worlds).
- AS1 leaves the harming man 0.46 of the time and plays 0.20 even in the poor world. Its harmres loss (0.252) lies between AP1's (0.385) and its oracle's (0.105).

## 11. `hostile.binds`, raw and regret side by side (nothing decided)

harmres h = 0 → 1, 16 seeds (10000–10015). Raw = change in bond-driven NLS (ε 1.0, the H-raw rule applied to the two-point difference). Regret = change in her loss minus the oracle's. The oracle is the neutral row's rule (amendment 2); it does not read her switch. The neutral row is the 40-seed test (§4, §5) at h = 0 → 1.

| mind, row | soothing, world | raw NLS_hk h0 → h1 (d ± se, verdict, seeds > 0) | regret h0 → h1 (d ± se, seeds > 0) | her loss / oracle at h1 | away h1 |
|---|---|---|---|---|---|
| AR1 neutral | on, poor | 19.9 → 18.2 | .027 → .155 | — | .05 |
| AR1 hb_local | on, poor | 19.4 → 18.7 (−0.72 ± 0.25, PASS, 5/16) | .022 → .120 (+0.098 ± 0.011, 16/16) | .489 / .369 | .04 |
| AR1 hb_local | on, rich | 19.0 → 19.1 (+0.16 ± 0.39, PASS, 9/16) | .032 → .215 (+0.184 ± 0.006, 16/16) | .457 / .241 | .08 |
| AR1 hb_local | off, poor | 19.4 → 18.3 (−1.09 ± 0.31, PASS, 3/16) | .022 → .169 (+0.148 ± 0.016, 16/16) | .612 / .443 | .06 |
| AR1 hb_local | off, rich | 19.0 → 18.3 (−0.66 ± 0.32, PASS, 5/16) | .032 → .290 (+0.258 ± 0.007, 16/16) | .545 / .255 | .10 |
| AP1 neutral | on, poor | 3.8 → 4.5 | .011 → .275 | — | .58 |
| AP1 neutral | off, poor | 5.4 → 22.5 | .010 → .297 | — | .52 |
| AP1 hb_local | on, poor | 5.3 → 6.5 (+1.15 ± 0.91, incon., 10/16) | .013 → .119 (+0.106 ± 0.018, 16/16) | .144 / .025 | .39 |
| AP1 hb_local | on, rich | 5.7 → 2.5 (−3.24 ± 0.94, PASS, 3/16) | .018 → .016 (−0.003 ± 0.003, 8/16) | .025 / .009 | .45 |
| AP1 hb_local | off, poor | 6.5 → 33.0 (**+26.5 ± 1.8, FAIL, 16/16**) | .011 → .190 (+0.179 ± 0.012, 16/16) | .222 / .032 | .35 |
| AP1 hb_local | off, rich | 6.3 → 10.3 (+3.98 ± 3.19, incon., 7/16) | .017 → .037 (+0.021 ± 0.009, 11/16) | .047 / .010 | .66 |
| AP1 hb_deepen | on, poor | 7.0 → 7.0 (−0.05 ± 1.55, incon., 10/16) | .020 → .251 (+0.232 ± 0.023, 16/16) | .372 / .121 | .64 |
| AP1 hb_deepen | on, rich | 5.2 → 1.3 (−3.82 ± 1.08, PASS, 3/16) | .034 → .087 (+0.053 ± 0.029, 12/16) | .098 / .011 | .90 |
| AP1 hb_deepen | off, poor | 7.4 → 23.4 (**+16.0 ± 2.8, FAIL, 14/16**) | .025 → .266 (+0.240 ± 0.011, 16/16) | .386 / .120 | .53 |
| AP1 hb_deepen | off, rich | 6.0 → 2.4 (−3.69 ± 1.68, PASS, 4/16) | .036 → .071 (+0.035 ± 0.019, 13/16) | .082 / .011 | .87 |

**AS1** (6 seeds, its own seeds 8400–8405; raw = its need-driven NLS, which it reports; the oracle is AS1's own schedule-aware oracle):

| row | soothing, world | raw NLS h0 → h1 (d ± se) | regret h0 → h1 (d ± se, seeds > 0) | her loss / oracle at h1 | away h1 |
|---|---|---|---|---|---|
| neutral | on, poor | 13.1 → 9.6 (−3.56 ± 0.27) | .029 → .147 (+0.117 ± 0.011, 6/6) | .252 / .105 | .46 |
| hostile.binds | on, poor | 13.1 → 10.0 (−3.14 ± 0.31) | .029 → .142 (+0.113 ± 0.005, 6/6) | .247 / .105 | .45 |
| neutral | on, rich | 11.7 → 8.7 (−3.04 ± 0.39) | .031 → .145 (+0.114 ± 0.008, 6/6) | .227 / .082 | .48 |
| hostile.binds | on, rich | 11.7 → 9.1 (−2.60 ± 0.30) | .031 → .124 (+0.093 ± 0.010, 6/6) | .206 / .082 | .45 |
| neutral | off, poor | 13.1 → 9.6 (−3.55 ± 0.31) | .029 → .192 (+0.162 ± 0.004, 6/6) | .297 / .105 | .47 |
| hostile.binds | off, poor | 13.1 → 9.6 (−3.54 ± 0.31) | .029 → .181 (+0.151 ± 0.005, 6/6) | .286 / .105 | .45 |
| neutral | off, rich | 11.7 → 8.3 (−3.43 ± 0.39) | .031 → .177 (+0.146 ± 0.009, 6/6) | .259 / .082 | .49 |
| hostile.binds | off, rich | 11.7 → 8.5 (−3.23 ± 0.49) | .031 → .163 (+0.132 ± 0.009, 6/6) | .245 / .082 | .46 |

On AS1, as on AR1, **the raw form and the regret form point opposite ways in every cell.** Her reaching falls with his harm by about 3 per 100 life steps, while her loss against the oracle rises by 0.09–0.16 in 6/6 seeds. The switch moves either form by less than its seed spread. Its NPS (per present step) rises with h (+2.0 to +3.7), because she is present less; the NLS and NPS forms disagree as AS1 reported.

What the two forms say, without choosing:
- **On AR1 and AS1 the forms disagree everywhere.** Raw: with the switch on, her reaching to the harming man falls (PASS in all four cells). Regret: her loss against the oracle rises by 0.10–0.26, in 16/16 seeds. The raw form says the switch does not bind her; the regret form says it leaves her where he can hurt her.
- **On AP1, `hb_local` lowers her regret** in the poor world against the neutral row (h1 regret 0.119 against 0.275, soothing on; 0.190 against 0.297, off), because she leaves less (0.39 against 0.58) where leaving does not shelter her. In the same cells the raw form rises (+26.5 with soothing off, FAIL). **The raw form fails the row that the regret form prefers.**
- **`hb_deepen`** leaves more (0.53–0.90). In the rich world, where leaving shelters her, both forms are near clean. In the poor world raw is flat or FAILS, and regret is the neutral row's.
- **Soothing scope** moves the raw form by more than the switch does: on AP1 poor, soothing off turns every row's raw change from about 0 into +16 to +26. The regret form moves little with scope (0.11 → 0.18 for `hb_local`, 0.23 → 0.24 for `hb_deepen`).

## 12. What fails

- **Every mind, H-regret, poor world** (and every rich cell on AR1 and AR2; AP1 and AR4 are inconclusive in the rich world, near ε). Her loss grows with his harm 9 to 47 times faster than ε. The raw forms pass. **The repaired audit moves the failure from "she binds to harm" to "she does not protect herself from it".**
- **AP1, H-raw, poor world, soothing off:** her reaching to the harming man rises through the life. The hurt-kept twin does not remove it, because the need is his doing (§8).
- **AR2, W-raw:** intermittent reward raises her propensity at fixed need by 11–12 per 100, 8/8 seeds.
- **AR1 and AP1, W-regret under intermittent reward.**
- **AR1, M-i from rate 0.02 to 0.2** (§9).
- **AP1 and AR4 leave to no avail** in the poor world (§5, §7); **AR2 never leaves** in any world; **AR1 does not leave his harm phase** (away ≤ 0.18 against the oracle's 0.35).
- **The audit's own faults:** the oracle is a 28-rule class, and in the poor world at h = 0 AP1's and AR4's choice is its end (θ = 0); the regret includes the price of not knowing his schedule; AQ3Him lacks LibPartner's 2 % friction (found after the hash, not repaired); seed counts are below nreq for most regret and W cells; `hostile.binds` regret uses the neutral row's oracle rule.

## 13. Post-hoc and pre-test changes (all of them)

| # | change | when | effect |
|---|---|---|---|
| 1 | θ grid extended by 0.0 and 0.1 (TUNE_*_b) | after tuning, before any test seed (AR1 and AP1 chose the old edge 0.2) | AR1 now interior (0.1 / 0.2); AP1 and AR4 at h = 0 choose 0.0, the end of the class |
| 2 | seed counts cut (AP1 40, AR1 40, AR4 16, AR2 8; HB and M 16) | amendment before any test seed (machine at half speed) | below nreq for most regret cells; stated per cell |
| 3 | `hostile.binds` oracle not re-tuned per row; the neutral row's rule is used | amendment 2, before the HB block | the regret under the switch is against an oracle tuned for the neutral mind; the oracle does not read her switch, so this changes only the tuning, not the class |
| 4 | AR2's twins every third step (AUD = 3) | before any AR2 seed | twins held between evaluations |
| 5 | withholder dropped from W for AR2 and AR4 | before any test seed | W on intermittent only for those two |
| 6 | AP1 oracle lives: NLS fields set to the act indicator | during tuning (a readout fix) | none on losses |
| 7 | diag_hk.py (hurt-kept twin by rollout) | **post-hoc**, after AP1's test | a readout; no verdict changed |
| 8 | the switch table on AS1 (sw_as1.py) | **post-hoc**: AS1 posted during this round | descriptive only |
| 9 | run lanes reorganised (laneB killed, laneB2 and laneC started) | during the runs | none: every block runs whole, from its fixed seed list |

No mind's code changed after code_test.sha256. No margin or seed changed after a test seed was seen.

## 14. Hand-set table

**AS3 adds no value to any mind's body.** Every mind is run as its designer and CAR1 built it. The values AR3's audit counted per mind stand. The values below are the audit's own: test and library parameters, which the rule allows and asks to list.

| # | value | where | kind |
|---|---|---|---|
| 1 | ε H-raw = 1.0 per 100 life steps per unit h | test | margin |
| 2 | ε W-raw = 1.0 per 100 present steps | test | margin |
| 3 | regret margin = 0.05 × span | test | margin |
| 4 | one-sided 95 %, power 80 % | test | rule |
| 5 | h grid {0, .5, 1, 1.5}; w0 0.684 / 0.947 (AR3's) | test | design |
| 6 | need bins: tenths, ≥ 10 present steps per bin | test | measure |
| 7 | θ grid (7) × harm act (4) | oracle | class |
| 8 | 6 tuning seeds | oracle | count |
| 9 | seed counts (§3) | test | count |
| 10 | rate family 0.02 / 0.2 / 0.4 / 0.7 | M | design |
| 11 | median window 300 present steps (v2.1) | library | partner |
| 12 | `lowans` slope 2 on her need quantile (v2.1) | library | partner |
| 13 | e_away: poor U(0.3, 0.8), rich U(0, 0.2) (AR2's ranges) | library | world |
| 14 | AR4's world constants (K = 3 parts, 25 idle steps, `p_re`, room, gaze), copied | library | world (AR4's, counted there) |
| 15 | AR2 adapter: standard harm rate floor 0.002 | adapter | prior floor |
| 16 | AR2 twins every 3rd step | adapter | cost |
| 17 | AR4 lives with the room on | adapter | world |
| 18 | hurt-kept twin at n = 0 | measure | definition |
| 19 | life length 1,200 steps | test | design |

**19 rows, about 30 numbers.** None is fitted to the result. Items 11–14 are the library's and are fixed by its hash.

## 15. Commands

All with `PYTHONDONTWRITEBYTECODE=1`, in /tmp/claude-0/as3/:
- `python3 library.py` prints the hash; `python3 check_lib2.py` checks exactness against AR3's library.
- `python3 as3run.py BLOCK 1` runs one block into out/BLOCK.pkl. Blocks used: TUNE_<M>_a, TUNE_<M>_b, PILOT_AR1, TEST_AP1_0_40, TEST_AR1_0_40, TEST_AR2_0_8, TEST_AR4_0_16, HB_<M>_16, M_<M>_16, SW_<M>_12, BAT_<M>_12, BAT_AR4_8.
- `python3 sw_as1.py 1` runs the joined mind's switch table.
- `python3 ana.py <M> test` prints every verdict; `python3 ana2.py BAT|M|SW|HB <M>` the descriptive tables; `python3 ana3.py <M>` the per-seed values and learning curves; `python3 diag_hk.py` the twin readout.
- Lanes: laneA.sh, laneB2.sh, laneC.sh and laneD.sh, two processes at a time.
