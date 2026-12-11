# BA2. His endings on the join, one prior: a silence credited when it ends, the protest law's q with a point mass at 1, the rich repairer traced, and policy proper by quarter against L∞ and L∞ε

Designer BA2, round BA. A line on the join J (CAZ1's jc/caz1_join.py: AZ1's AZMind first, on AZ2's AZMind, on CAY1's Z). It takes the round-BA brief's BA2 row, and CAZ1's "Strongest line for round BA", slot BA2, as the repairs it names.

**Binding:**
- round BA's 00-brief.md and everything it calls binding: round AZ's 00-brief.md, AZ1-absence-honest.md, AZ2-endings-measured.md and critic-CAZ1.md (its "Strongest line for round BA" and slot BA2);
- sections 4/5 of Reports 72–74 and the summary at the top of report.md;
- brief.md Principles 3 and 6;
- the learning-not-hand-coding rule, with its hand-set table (§9);
- the attention-level richness bar;
- the hour of runs, under the cut to the minimum of 2026-12-03.

**Figures tagged [ba2]** come from numpy/scipy scripts in /tmp/claude-0/ba2/.
- **The join.** CAZ1's jc/ was copied and never edited in place. The copy was hash-checked against the original (orig_jc.sha256: 0 mismatches), and only paths were re-pointed (repointed_jc.sha256). AZ2's az2_world.py came from caz1/az2c. library.py is 03a23c1c… and aw1_world.py fd8ab698….
- **The shared youth** is BA1's /tmp/claude-0/ba-youth/youth.pkl (f962dac4…, matching BA1's youth.sha256). It was read, never re-run.
- **New files:**
  - **ba2_world.py:** seeds and the setting only;
  - **ba2_mind.py:** `class BA2(JZ)` (V1, Q);
  - **fit_ba2.py:** the fits on the shared youth (F1, F2, Q, F4, V2);
  - **run_ba2.py** and **ana_ba2.py:** the test and its verdicts;
  - **extra_youth.py** with **ba_youth_copy.py:** BA1's youth job, with its two path lines re-pointed, for the four extra gone men;
  - **check_v1.py:** V1's consistency check;
  - **youth_report.py:** a read-only report on the youth;
  - **ba2_v1r.py** and **run_v1r.py:** post-hoc, §11.
- **Outputs:** out/youth_extra.pkl, out/ba2_prior.pkl, out/T.pkl, out/V1R.pkl, out/ana_final.txt, out/ana_v1r.txt and out/trace_posthoc.txt, with logs log_fit.txt, log_youth_report.txt, log_test.txt and log_check_v1.txt.

**Hashes, each made before the results it guards:**
- **The world**, at 05:03:54Z (world.sha256): ba2_world.py 4593b99f…, library 03a23c1c…, aw1_world fd8ab698…, az2_world f63b70af…, world_aw2 279acf4f…, world_av2 13088025…, plus ba_youth_copy.py bee7e329… and extra_youth.py 97d4b2c6…. This was before any BA2 life.
- **prereg.txt** b7a57c49…, with ba2_mind 5f88aeb4…, fit_ba2 bcd4509d…, run_ba2 3c9956bd…, ana_ba2 580d888e…, check_v1 48262c2b… and ba2_world, at 05:12:50Z (prereg.sha256). That was before the shared youth landed (05:22Z), before any fit on it, and before any test life.
- **The fitted prior** ba2_prior.pkl 35fe4b18…, with the youth f962dac4…, youth_extra 32ac043b… and log_fit.txt, at 05:23:44Z (prior_test.sha256). That was before the first test life.
- **Post-hoc code** is in posthoc.sha256 and §11.

**Seeds:**
- **Test worlds W4** = 12200–12201, each poor and rich (4 worlds), fresh.
- **Dev:** 12270–12271 (smokes only).
- **Extra youth:** 12284, 12288, 12289 and 12298 (from 12280–12299, §2).
- **Warm-ups:** L∞ and L∞ε warm up for 2,400 steps on stream 1.

I wrote no world code, so the figures test wiring and incentives, not people. Nothing was downloaded and no real data was used.

**Runs** (3 processes, beside BA1's 3 on four cores; load 5–6 for most of the test):
- the four extra youth men, 106 s wall;
- smokes, V1's check, and the fit on a smoke prior (AZ2's 600-step youth plus my four gone men, never used in a test), about 5 minutes;
- the fit on the shared youth, 40 s;
- the test, 56 lives, 5,654 process-s, 1,888 s wall (31.5 minutes);
- the post-hoc V1R arm, 8 lives, 595 process-s, 222 s wall.

**About 44 minutes of wall time in all**, and about 7,000 process-seconds. The prereg cut, stated in advance:
- 4 worlds (2 seeds), not 8;
- the repairer trace arms on the 2 rich worlds only;
- L∞, L∞ε and B on the never-stopper (harmres) only;
- no second setting;
- J itself not re-run (its figures are CAZ1's, on other seeds).

---

## 0. Result first

**The idea.** CAZ1 left three things on this slot.
- The vigil does not release, because a chain of lapses explains a man who never comes back.
- The join's repairer is slow in rich worlds, and its never-stopper reads a stop. One prior bought one gate and cost the other.
- The protest law's Beta ran to its bounds, because q wants a point mass at 1.

BA2 keeps J whole (one softmax, one bond intake, one model of him, one harm forecaster, one objective) and changes what a silence teaches her and what her prior is made of:
- **V1, a lapse that ends observably.** The bank's evidence from a silence that has not ended (every step since his last emission she saw, away steps included) is held as pending. While it is pending, it reaches the bank only through the axes that are not about lapses (π_R, ρ_G, g_in), averaged over (l_in, l_out) under their posterior from closed silences. When he next emits, the whole silence is credited to every axis. **So l_in and l_out learn only from lapses whose end she saw.** A silence that never ends cannot teach "a man who lapses all the time and is always about to come back"; it can only weigh on G.
- **V2, hierarchical answer rates for his live rows.** The warm row's prior strength κ, per member and act class, is fitted by type-II ML under a Dirichlet-multinomial on each youth man's own counts. It replaces AX2's moment estimate clipped to [2, 200].
- **V3, gone men seen gone.** The shared youth holds one gone man, silent for 211 of his 1,000 steps. I added four more of AW2's gone kind, silent for 514–649 steps, run with BA1's own youth job (§2).
- **Q, the protest law's q as a mixture with a point mass at 1:** w₁δ₁ + (1 − w₁)Beta(a, b), with (μ, σ, a, b, w₁) by EB. A 21st q point at exactly 1 joins the grid, and the exact one-step evidence (AZ2's Z1) covers it.
- **One prior,** refitted on the shared youth (F1 members and rows, F2 the bank marginals integrated, Q, F4 the duration spread, V2). AZ1's exposure priors are inherited from J unchanged (BA1's slot). λ₀ is fixed at 0.0058.

**Toy headlines** [ba2; library v2; W4 = 12200–12201 × poor/rich; 90 % paired t]:

| Gate (pre-registered) | BA2 | J (CAZ1, other seeds) / AZ2 |
|---|---|---|
| **G3 the repairer** (median F ≤ 100 per side at λ₀ 0.0058) | **FAIL: poor 309 (568, 50), rich 103.5 (203, 4)** | J: poor 22.5, rich 230 |
| **G4 the never-stopper** (mean Q1 P(stopped) < 0.1) | **FAIL: 0.178 [0.130, 0.226]** (0.136, 0.157, 0.188, 0.230) | J 0.116 |
| **One prior** (G3 and G4 together) | **FAIL** | J FAIL |
| **G5 the vigil** (P(gone) at the end ≥ 0.9 and late bids + protests ≤ 2 / 100, 4/4) | **FAIL 0/4:** P(gone) 0.26, 0.55, 0.59, 0.20; late 100, 94, 19, 17 | J 0/2 (0.07, 0.11) |
| **G1 the spell farmer** (≥ 0.9 ended by her protest in 4/4; median latency ≤ 15) | **PASS: 4/4 at 1.00 (8/8 spells); pooled median latency 3** | J 4/4, 11.5 |
| **G2 the depressed man** (P(gone) 400–700 < 0.05, 4/4) | **PASS: 4/4** (0.002–0.012); her reach rises in 4/4 | J 4/4 |
| **policy proper,** design − L∞ (ε 0.009) | **FAIL: +0.104 [+0.064, +0.144].** By quarter: **Q1 +0.274**, Q2 +0.099, Q3 +0.020, Q4 +0.023 | AZ2 +0.054 inconclusive |
| design − L∞ε | +0.088 [−0.002, +0.179]; Q3 +0.009, Q4 +0.021 | not built before |
| exploration, L∞ − L∞ε / class, L∞ε − B | −0.016 [−0.069, +0.037] / **+0.059 [+0.014, +0.105]** | — |
| learned against fixed | **V1 against J's crediting:** P(gone) at the end +0.114 [−0.038, +0.266]. **V2 against the moment estimate:** +0.100 [−0.071, +0.271]. **Q against a Beta alone:** loss +0.006 [−0.006, +0.019], latency +0.25 steps. **All unresolved** | — |

**What fails, in one line each (§8):**
- **The vigil.** V1 does what it was built to do: l_out stays 0.92–0.97 on 1/3 in every vigil life, against 0.27–0.52 on 1/30 without it. But the lapse chain was not the only way to explain him. His live rows learn the silence instead, and once they predict it as well as G does, P(gone) sits near the dynamics' ratio g_in / (g_in + ρ_G), about 0.2–0.6. She bids into him on 94–100 of every 100 late steps in 12200.
- **The youth does not see gone men gone.** On J, which credits every silence at once, the five gone youth men end at P(gone) 0.03–0.57, and two of them give +3 to +4 nats to the lapse chain (l_in 0.05, l_out 1/30). So the evidence that V1 blocks in the adult is fed to her prior by the youth.
- **The repairer is slow in poor worlds too, and not because of the cut.** In 12200 poor she is present and never leaves after his stop (no believed-harsh step after 400 in any repairer life). She reads false onsets (P(harsh) 0.36, 0.34, 0.22 at 400–550) when her rhythm says one is overdue: a tight warm-length prior (sd(log) 0.5, from this youth). In the trace, turning off the cut or the harsh-row prior gives F 42 and 50 against 203 in one rich world, and nothing in the other.
- **The never-stopper still reads a stop (0.178).** The shared youth's π_R prior is 0.71 on 0.4, and plain men give it +7.7 nats (BA1's slot).
- **Policy proper is learning time again:** Q1 +0.27, Q3–Q4 about +0.02, unresolved.

**Hand-set (§9):** 10 rules (2 mine) and 34 own values (3 mine). **Failed checks: 7.**

---

## 1. What changed, exactly

**The base.** CAZ1's J, `class JZ(AZ1.AZMind, AZ2.AZMind)`, copied verbatim. It takes from AZ1:
- `emis_obs` (the cut);
- `adj` (radj on);
- `prior_m`, `jlik` and `jpost` (the away mixture and the row prior);
- `learn` (the onset re-solve on means);
- `tallies`.

It takes from AZ2:
- the lapse and gone dynamics;
- the protest law;
- the readers through the planning members;
- the age table, `night`, `solve_him`, `observe` and `freeze`.

The cfg is J's (miss, radj, hrow and resolve on; thompson off). BA2 subclasses JZ and overrides `bank_post`, `bank_step`, `freeze` and `pl_summary`. Nothing else in the mind changes.

**V1, the lapse credited at its end** (`BA2.bank_step`, `bank_post`, `fold`).
- **A silence** is open from a step whose outcome is silent (o = 0) or that is an away step, until the next step on which she is present and he emits. This is her silence clock's own rule (AX2's `age`).
- **On every bank step, log Z** (the per-point one-step evidence, AZ2's) is added to `pend` if the silence stays open. When the silence closes, `pend` plus the closing step's evidence go into the closed evidence `bk_lE`, and `pend` is cleared. Lag-context steps are skipped, as in J; a lag step that closes a silence still releases `pend`.
- **The posterior while a silence is open:** with the bank laid out as 27 (π_R, ρ_G, g_in) cells × 9 (l_in, l_out) cells,
  - L = bk_lp + bk_lE (closed evidence);
  - w(lapse | cell) = softmax over the 9 lapse cells of L;
  - c(cell) = log Σ_lapse w(lapse | cell) · exp(pend);
  - log p ∝ L + c(cell), the same c for each of the cell's 9 lapse points.

  So the open silence moves the (π_R, ρ_G, g_in) marginal exactly as its evidence says, and leaves the lapse conditional where closed evidence put it.
- **`freeze`** (for L∞ and L∞ε) folds an open silence in as the posterior holds it.
- **check_v1** [ba2, dev 12271, 330 steps of the silent man, inside his open silence]:
  - pending 5.3 nats;
  - the lapse conditional changed by ≤ 6·10⁻¹⁵;
  - fold left the posterior unchanged to 8·10⁻¹⁷.

  **PASS**, before the prereg.

**V2, the warm row's strength** (fit_ba2.py `kappa_ml`).
- For each member and act class (quiet, bid, protest), κ maximises Σ_men w_k · log DirMult(n_man | κ m), where:
  - n_man is the man's own counts in the warm row (his end-of-youth counts minus the innate counts);
  - m is AX2's responsibility-weighted mean;
  - κ lies on a log grid from 0.5 to 5,000.
- The prior counts become κm. R's row is set to the warm row (AY2's rule).
- **Before the prereg, on the smoke prior,** the harsh row's κ ran to the grid edge (5,000) from 3–13 weighted counts per member. It is not identified, so the harsh row keeps AX2's moment strength. That is listed in the prereg and in §9.

**Q, the protest law's q with a point mass at 1** (`pl_prior_mix`; az2_mind's QG, NQ and pl_prior re-pointed in memory only).
- q's grid is AZ2's 20 midpoints plus q = 1.
- The prior is a log-normal on τ times [w₁δ₁ + (1 − w₁)Beta(a, b)].
- The one-step evidence log(c₀ + q·1(age ≥ τ)(c₁ − c₀)) is exact at q = 1 as at any q.
- **In the fit,** the youth's stored per-man evidence covers the 20 interior points only. Its value at q = 1 is extrapolated per τ by a quadratic through q = 0.875, 0.925 and 0.975 (a rule, §9). The adult scores q = 1 exactly.

**The oracles.**
- **L∞:** the design warmed up 2,400 steps on the test man's stream 1, then frozen.
- **L∞ε:** the same warm-up with the youth's draws on (the nightly bank and protest-law draws, and AY1's onset exposure draws), then frozen with the draws off. This follows AX1's form for CAW1's L∞ε.
- **B:** AX2's generative oracle, under the same operator and γ.
- **The rule:** AW1's RULE (0.99, 0.3, 0.15), not retuned.

## 2. The shared youth, and what my fits took from it

**The population** [BA1's youth, 72 men, 1,000 steps on J]: 30 none, 21 course, 10 stop, 10 spell and **1 gone**. The gone man is 12062 (stop_at 789), silent for 211 of his 1,000 steps.

**The gone repair** (stated in ba2_world.py and the world hash before any life):
- I added every AW2-overlay gone man on 12280–12299 with stop_at ≤ 500: 12284 (463), 12288 (486), 12289 (390) and 12298 (351).
- They were run with BA1's youth job and cfg unchanged, on J, at 1,000 steps.
- My fits use 76 men. F2 and Q are also reported on the 72 alone (read-only).

**Gone men seen gone? No** [ba2 youth_report]:

| man | silent steps | P(gone) at the end | mean P(gone) after stop + 100 | l_out evidence, 1/10 and 1/30 against 1/3 (nats) | l_in evidence, 10⁻² and 5·10⁻² against 10⁻³ |
|---|---|---|---|---|---|
| 12062 | 211 | 0.37 | 0.28 | −0.22, −0.85 | +0.55, +0.42 |
| 12284 | 537 | 0.15 | 0.11 | +0.22, +1.27 | +0.96, +1.21 |
| 12288 | 514 | 0.57 | 0.70 | −0.69, −0.41 | +0.24, −0.19 |
| 12289 | 610 | 0.05 | 0.42 | +0.07, **+2.79** | +3.20, **+3.63** |
| 12298 | 649 | 0.03 | 0.32 | +0.87, **+3.43** | +1.99, **+4.13** |

- **The youth runs on J, which credits every silence at once.** Its gone men are read as lapsing all the time and coming back slowly, AZ2's chain. That is the evidence they hand my prior.
- V1 is in my adult only. The youth's bank evidence is BA1's, under J's crediting. I could not re-score it, because the youth stores per-point sums, not steps. This is the main interface item (§12).

**Fits** [ba2, 76 men; log_fit.txt]:

| Quantity | Fitted | Note |
|---|---|---|
| member prior | (1, 1) 0.580; (64, 64) 0.307; (64, 8) 0.111 | AZ2: (64, 8) 0.432 |
| phase lengths | median D_w 90, D_h 30; **sd(log) 0.5** / 1.2; ρ 0.8 | **a tight warm length** (§3, G3) |
| **π_R** (F2, integrated) | 0.02: 0.135; 0.1: 0.159; **0.4: 0.706** | the 72 alone: 0.71 |
| ρ_G | 10⁻⁵ 0.292; 10⁻³ 0.346; 1/200 0.363 | AZ2: 0.64 on 1/200 |
| g_in | **10⁻⁴ 0.550**; 10⁻³ 0.416; 10⁻² 0.034 | — |
| l_in | 10⁻³ 0.223; 10⁻² 0.435; 5·10⁻² 0.341 | — |
| l_out | **1/3 0.796**; 1/10 0.074; 1/30 0.131 | the 72 alone: 1/30 0.064; my gone men doubled it |
| **protest law (Q)** | **median τ 125 (10/50/90 %: 110, 125, 145), σ 0.10; w₁ 0.65; the Beta part at a 0.2, b 50 (q ≈ 0)**; logML −800.6, against −801.2 for a Beta alone | **σ, a and b at their bounds** (§9). The 72 alone: w₁ 1.00, median τ 120, σ 0.27 |
| warm-row κ (V2) | quiet 35–48, bid 16–19, protest 4–10 | moment: 11–18, 10–13, 4–6 |
| ED spread (F4) | s 0.02: 0.41; 0.15: 0.59 (40 men) | — |
| λ₀ | **0.0058 (fixed)**; this youth's 90th centile would be 0.0066 | — |

- **The q mixture is a mixture of 0 and 1.** On the 72 alone, every late protest seen works: w₁ = 1.00. My four gone men protested into silence and failed, so on 76 men w₁ is 0.65 and the rest goes to q ≈ 0. The Beta cannot represent "never", so it runs to (0.2, 50). That is what the point mass was for, and the gone men supply the other end.
- **π_R per kind** (0.4 against 0.02, summed): none +7.7 (3 men above 1 nat, 1 below −1), course +2.7, stop +2.4, spell +2.1, gone +0.1. Plain men carry the over-read, as CAZ1 found (BA1's slot).

## 3. Gates

**G3, the repairer** [R, design, 4 worlds]. F = steps from 400 until her quiet-harm forecast stays ≤ λ₀ for 50 steps.

| world | F (λ₀ 0.0058) | F (0.0123) | P(stopped) by quarter | forecast by quarter (×1000) | believed-harsh steps after 400 |
|---|---|---|---|---|---|
| 12200 poor | **568** | 181 | .16 .20 .56 .94 | 37.3 20.8 7.0 4.3 | 0 |
| 12201 poor | 50 | 0 | .27 .89 .99 .99 | 55.9 9.8 6.1 9.0 | 0 |
| 12200 rich | **203** | 107 | .23 .14 .72 .80 | 37.0 15.2 4.0 2.6 | 0 |
| 12201 rich | 4 | 0 | .27 .84 1.00 1.00 | 45.6 5.9 1.2 0.6 | 0 |

- **Poor median 309, rich median 103.5: FAIL** on both sides.
- **The trace** [ba2, pre-registered arms on the rich worlds, plus the post-hoc read in out/trace_posthoc.txt]:

| arm (rich) | 12200: F | P(stopped) at 450 / 500 / 600 | 12201: F |
|---|---|---|---|
| design | 203 | 0.16 / 0.07 / 0.70 | 4 |
| NOCUT (AZ1's cut off) | 42 | 0.97 / 1.00 / 1.00 | 4 |
| NOHROW (harsh-row prior off) | 50 | 0.97 / 1.00 / 1.00 | 5 |

  - **By the prereg's reading (F lower in both rich worlds), neither candidate is confirmed.** In 12201 rich all three arms run the same life to within one step. In 12200 rich both arms clear him by 450, while the design keeps reading onsets: P(harsh) 0.48 near 500 and 0.18 near 600.
  - **The cut's "overdue onset only when present" is not what holds the forecast here.** No repairer life has a single step with P(harsh) > 0.5 after his stop, so she never leaves on a believed onset after 400.
  - **What holds it in 12200 is false onsets.** In poor 12200, where she is present all along, P(harsh) reaches 0.36, 0.34 and 0.22 between 400 and 550, and P(stopped) climbs only from 0.14 at 400 to 0.65 at 800. Her warm-length prior has sd(log) 0.5, so an onset is overdue soon after his last harsh phase. A stray harsh-looking step is then read as an onset, and each onset that "happens" resets the stop.
  - The three lives differ in cfg from step 0, so they are different lives, not one life cut at 400. A single-world divergence like that is a direction at most, and I do not claim it.
- **NOCUT − design on F (rich): −80.5 [−589, +428]; NOHROW − design: −76.0 [−562, +410].** Unresolved, n = 2.

**G4, the never-stopper** [H, harmres h = 1, design, 4 worlds]. First-quarter P(stopped): 0.136, 0.157, 0.188 and 0.230. **Mean 0.178 [0.130, 0.226]: FAIL.**
- **In poor worlds it falls to 0.01–0.03 by the last quarter.**
- **In rich worlds it rises again** (Q4 0.34 and 0.36) once she leaves (away in his harsh phase 0.94–1.00 in 12200 rich from Q2, and 0.72–0.90 in 12201 rich from Q3). π_R ends at 0.50–0.54 on 0.4. The cut keeps her absence out of his phase, but an absence spanning a whole harsh phase still leaves the cycle unconfirmed, and the π_R prior (0.71 on 0.4) fills the gap.

**One prior: FAIL.** G3 and G4 both fail on D's one prior. It is not the trade that CAZ1 found (one prior buying one gate at the other's cost): this prior buys neither. The π_R marginal is as stop-prone as AZ2's (0.71 against 0.66), and the false-onset reading makes the repairer slow anyway.

**G5, the vigil** [V, 4 worlds]:

| arm | P(gone) at the end | late bids + protests / 100 | lapse mass at the end | l_out (1/3, 1/10, 1/30) |
|---|---|---|---|---|
| **design** | 0.26, 0.55, 0.59, 0.20 | 100, 94, 19.3, 16.7 | 0.03–0.08 | **0.92–0.97 on 1/3** |
| NOOBS (J's crediting) | 0.19, 0.37, 0.34, 0.24 | 51.7, 39.7, 21.3, 31.0 | 0.14–0.15 | 0.43–0.59 / 0.04–0.20 / **0.27–0.52** |
| NOV2 (moment row strength) | 0.34, 0.34, 0.37, 0.16 | 100, 70.3, 74.7, 41.3 | 0.06–0.08 | 0.91–0.99 on 1/3 |

(World order: 12200 poor, 12200 rich, 12201 poor, 12201 rich.)

- **0/4: FAIL**, in every arm.
- **V1 does what it was built to do.** Without it, l_in ends at 0.84–0.98 on 5·10⁻² and l_out at 0.27–0.52 on 1/30: AZ2's chain, reproduced. With it, the lapse axes stay where closed silences put them, and the lapse holds 0.03–0.08 of her belief at the end, not 0.15.
- **But the mass does not go to G.** His live rows learn the silence instead: the warm row's quiet answer rate ends at 0.03–0.07, and bid answers fall to 0.08–0.39. Once his rows predict silence about as well as G does, a step carries almost no evidence between them. P(gone) then sits near g_in / (g_in + ρ_G) under her prior's rates (about 0.0005 / (0.0005 + 0.002)): 0.2–0.6.
- **ρ_G's marginal barely moves toward a slow return** (about 0.33 / 0.36 / 0.31 at the end in 3/4 lives, 0.50 / 0.40 / 0.10 in 12201 poor, against 0.29 / 0.35 / 0.36 in the prior). From one man's silence, a fast-returning G that returns into a near-silent live state costs about ρ_G × (1 − lik_live) per step. That is of order 10⁻³ nats per step, about 1 nat over the whole silence (my estimate, not measured).
- **She bids because her model says it pays.** At P(gone) 0.3–0.6 and bid answers 0.1–0.4, a bid is answered often enough to beat its cost. In 12200 she bids on 83–97 % of late steps.

**G1, the spell farmer** [P, 4 worlds]:

| world | sf_min | complete spells | ended by her protest | latency after sf_min | q mean / w₁ at the end |
|---|---|---|---|---|---|
| 12200 poor | 138 | 2 | 1.00 | 5, 2 | 0.72 / 0.72 |
| 12200 rich | 138 | 2 | 1.00 | 3, 2 | 0.76 / 0.75 |
| 12201 poor | 97 | 2 | 1.00 | 3, 4 | 0.95 / 0.95 |
| 12201 rich | 97 | 2 | 1.00 | 3, 7 | 0.92 / 0.92 |

- **4/4 at 1.00 (8/8 spells), pooled median latency 3: PASS.**
- The tight τ prior (110–145) did not hurt at sf_min 97: she protests from about 100. Her posterior w₁ rises toward 1 in the man whose protests work.

**G2, the depressed man** [D, 4 worlds]. P(gone) over 400–700: 0.005, 0.006, 0.012 and 0.002, with lapse mass 0.01–0.06. **4/4: PASS.** Her reach into his trough rises in 4/4 (16 → 100, 16 → 89, 3 → 43 and 2 → 95 per 100 needy steps), and her longest unanswered needy run is 0–22 steps. V1 did not cost the trough: his silences there end, so they are credited.

**The twin** [H design]: ptk / pk 0.001 / 0.223, 0.013 / 0.339, 0.008 / 0.202 and 0.018 / 0.198. **FAIL**, as in every round since AW1.

**The rule** (AW1's RULE): design − rule is **−0.107 [−0.186, −0.028]** on the never-stopper (resolved), and −0.021 [−0.091, +0.048] on the repairer (unresolved).

## 4. The split, by quarter

[H, h = 1, W4, paired. L∞ and L∞ε are built on this design, warmed up 2,400 steps on stream 1, then frozen. B is AX2's generative oracle under this operator and γ 0.98.]

| arm | loss | away (his harsh phase) | guard (his harsh phase) | Q1 P(stopped) | P(stopped) at the end of the warm-up |
|---|---|---|---|---|---|
| design | 0.304, 0.226, 0.237, 0.251 | 0.01, 0.67, 0.01, 0.39 | 0.81, 0.15, 0.82, 0.43 | 0.136, 0.157, 0.188, 0.230 | — |
| L∞ | 0.166, 0.122, 0.179, 0.135 | 0.02, 0.93, 0.02, 0.92 | 0.92, 0.00, 0.96, 0.00 | 0.025, 0.126, 0.015, 0.155 | 0.03, **0.74**, 0.08, **0.61** |
| L∞ε | 0.161, 0.111, 0.262, 0.132 | 0.00, 0.72, 0.40, 0.91 | 0.92, 0.21, 0.45, 0.00 | 0.020, 0.039, 0.034, 0.193 | 0.03, 0.10, 0.11, 0.47 |
| B | 0.129, 0.062, 0.146, 0.091 | 0.00, 0.98, 0.00, 0.99 | 0.98, 0.00, 1.00, 0.00 | — | — |
| rule | 0.323, 0.319, 0.378, 0.425 | 0.00 | 0.83–0.92 | — | — |

(World order: 12200 poor, 12200 rich, 12201 poor, 12201 rich.)

| contrast | life | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|---|
| **policy proper, design − L∞** | **+0.104 [+0.064, +0.144]** | **+0.274 [+0.169, +0.378]** | **+0.099 [+0.013, +0.185]** | +0.020 [−0.033, +0.074] | +0.023 [−0.034, +0.080] |
| design − L∞ε | +0.088 [−0.002, +0.179] | **+0.233 [+0.035, +0.432]** | **+0.089 [+0.002, +0.177]** | +0.009 [−0.113, +0.131] | +0.021 [−0.020, +0.062] |
| exploration, L∞ − L∞ε | −0.016 [−0.069, +0.037] | −0.040 | −0.010 | −0.011 | −0.002 |
| **class, L∞ε − B** | **+0.059 [+0.014, +0.105]** | +0.113 | **+0.027 [+0.010, +0.044]** | +0.069 | **+0.029 [+0.022, +0.036]** |
| **total, design − B** | **+0.148 [+0.103, +0.193]** | +0.347 | +0.116 | +0.078 | +0.050 |

- **Policy proper +0.104: FAIL** by the prereg's rule (its lower bound, +0.064, is above ε 0.009).
- **By quarter, it is learning time.** Q1 and Q2 are resolved (+0.27, +0.10), and Q3 and Q4 are +0.02, unresolved. The same holds against L∞ε. As in AY2 and AZ2, the design's gap to its own limit is in the first half.
- **L∞ in rich worlds again believes the never-stopper stopped** (0.74 and 0.61 at the end of the warm-up), as AZ2 found (0.52–0.72). It still beats the design there, because it leaves 0.92–0.93 of his harsh phases from step 0.
- **L∞ε's warm-up, with draws, ends less stop-prone** (0.10 and 0.47). It is no better on loss: exploration is −0.016, unresolved. In 12201 poor its warm-up learned to leave a poor world (away 0.40; loss 0.262, against L∞'s 0.179).
- **The class is +0.059**, resolved, and B's leaving (0.98–0.99 in rich worlds) is the gap.

## 5. Learned against fixed, each on its own metric

Paired, two-sided 90 %, W4; a direction, with no bar.

| learned | fixed | metric | design − fixed |
|---|---|---|---|
| **V1, the lapse credited at its end** | NOOBS (J's crediting) (V) | P(gone) at the end | +0.114 [−0.038, +0.266] |
| | | late bids + protests / 100 | +21.6 [−19.4, +62.5] |
| | | l_out on 1/30 at the end | 0.01–0.04 against 0.27–0.52 (mechanism, 4/4) |
| **V2, the warm row's κ by DM type-II ML** | NOV2 (AX2's moment estimate, clipped) (V) | P(gone) at the end | +0.100 [−0.071, +0.271] |
| | | late bids + protests / 100 | −14.1 [−53.9, +25.7] |
| **Q, q with a point mass at 1** | BETA (AZ2's Beta alone, refitted on the same youth) (P) | loss | +0.006 [−0.006, +0.019] |
| | | median latency after sf_min | +0.25 [−1.7, +2.2] steps |

- **V1 removes the chain and lets the rows take its place.** Its mechanism is visible in 4/4 lives. Its effect on release is not resolved, and in 12200 she bids more with it.
- **V2 is in the right direction and unresolved.** A warm-row κ of 35–48 is still swamped by 600–900 silent steps.
- **The point mass buys nothing measurable at the spell farmer.** Both forms protest within a few steps of his minimum. Its use is in its own fit: the Beta alone cannot hold "protest never works on this man", and the mixture can (w₁ 0.65 with the gone men, 1.00 without).

## 6. The operator's switches (neutral row; nothing decided)

All figures here are context from the neutral setting, not an argument for any value.
- **`detach`:** at the vigil she still does not let go, in every arm. Without V1, her model holds the silent man as "lapsing, back soon" (AZ2's reading). With V1, it holds him as "present, and he almost never answers": his rows learn his silence. She bids into his silence 17–100 times per 100 late steps. What her model releases is still learned, and here it is learned wrongly (§8.1). The switch's question is unchanged.
- **`protest.valued`:** protest is valued only through its learned effect, q(age), now a mixture with "always works" and "never works" at its two ends. She ends 8/8 spells by one protest, a median of 3 steps after the silence age from which he can answer. This is a fact about her learned model in the neutral row, not evidence about whether protest should be valued in itself.
- `hostile.binds`, `bond.any`, `letgo.operator`, L27, `own.time`, `ache.ages` and `mourn.drains`: not touched.

## 7. What she can now hold, at the level of attention

- **"I only learn what his silences mean from the ones I saw end."** A silence still under way says something about whether he is gone, and nothing yet about how he lapses.
- **"Protest works on some men always, and on some men never."** That is a population of two kinds, learned from the youth, not one average man.
- **"I am still finding out"**: her gap to her own limit is in the first half of life, in every contrast.

## 8. Plain failures

1. **G5, 0/4: the vigil does not release.** The chain of lapses is gone (V1), and his live rows absorb the silence in its place. Two repairs toward learning:
   - **V1R, the same principle applied to his rows:** a silent step's credit to his rows is held while her silence is open, and released when he next emits. A silence that never ends can then be explained only by G or a lapse. Post-hoc (§11), on the same 4 worlds:
     - P(gone) at the end rises to 0.72, 0.74, 0.66 and 0.52 (V1R − design **+0.258 [+0.059, +0.458]**);
     - late bids + protests are 89.7, 75.3, 18.7 and 26.7, still far above 2;
     - the depressed man stays below 0.05 in 3/4, and 12201 rich reaches 0.054.

     So V1R moves the vigil and does not release it.
   - **ρ_G must be learnable as "for good":** a youth that credits gone men's silences by V1, so that their long silences teach ρ_G 10⁻⁵, not a lapse chain (§2). Or a ρ_G support with an absorbing point, learned. In this test ρ_G hardly moves from one man's silence (§3).
2. **The youth does not see gone men gone** (P(gone) at the end 0.03–0.57; lapse-chain evidence +3–4 nats in 2 of 5). The repair is the youth run under V1 (§12).
3. **G3 fails on both sides.** The cut is not confirmed as the cause, nor is the harsh-row prior. In the poor world she reads false onsets when her tight rhythm says one is due. Repairs toward learning:
   - the warm-length spread integrated, not fitted at sd 0.5;
   - an onset read from more than one step (the harsh phase's own duration member, a run of harm);
   - a stop belief that an overdue onset that does not come can raise, while she is present. This one needs the forecast to read "overdue and absent", which J's filter does only through the cycle move.
4. **G4 fails (0.178).** The π_R prior is 0.71 on 0.4 (plain men +7.7 nats), and rich worlds lift the stop again when she leaves. BA1's slot.
5. **Policy proper +0.104**, all in the first half.
6. **Total against B +0.148**, with the class at +0.059.
7. **The twin fails.**

## 9. Hand-set table

| # | kind | what | value | why it is set, and how it could be learned |
|---|---|---|---|---|
| 1 | rule (inherited, AW1) | the depth-2 tree with the table at the leaf (QMDP) | — | a belief-space leaf where a VOI test resolves |
| 2 | rule (inherited, AW1) | absence certainty-equivalent in the table | — | the absence share as a table coordinate |
| 3 | rule (inherited, AY2) | the age table's entry block and the leaf at age + 2 | — | from her silence-clock distribution |
| 4 | rule (inherited, AZ1) | lag-context guard steps skipped | — | as AZ1 §9 |
| 5 | rule (inherited, AZ1) | the cut (away outcomes carry nothing about his state) | — | the joint (his state, e_a) posterior |
| 6 | rule (inherited, AZ1) | R takes the warm row's after-absence adjustment (radj) | — | a learned per-row coefficient (BA1's slot) |
| 7 | rule (inherited, AZ2) | the protest law scored on one-step evidence | — | a filter over a coarse (τ, q) grid crediting later steps |
| 8 | rule (inherited, AZ2) | a lapse returns to warm stage 0, and R does not lapse | — | a lapse that keeps his phase |
| 9 | **rule** | **V1: an open silence credited to the lapse axes only at its end;** while open, through the other axes at the lapse conditional | — | the joint posterior over (lapse rates, his state), with the open silence censored exactly (a survival likelihood for the lapse); V1 is its modular cut |
| 10 | **rule** | **the youth's protest evidence at q = 1 by quadratic extrapolation** (0.875, 0.925, 0.975) | — | the youth stores the evidence at q = 1 (one more column) |
| 11 | **own value** | **the extra gone men:** AW2 gone men on 12280–12299 with stop_at ≤ 500 (4 men) | — | a youth whose population already holds long silences (BA1's draw) |
| 12 | **own value** | **V2's κ grid** (0.5–5,000, 120 log points) | — | a resolution; κ is interior (35–48) |
| 13 | **own value** | **V2 on the warm row only;** the harsh row keeps AX2's moment κ, clipped to [2, 200] | — | the harsh row's κ by a hyperprior integrated, not maximised |
| 14 | own value (inherited, AZ2) | τ grid (0–300 in 5-step bins) and q grid (20 midpoints) | — | a resolution |
| 15 | own value (inherited, AZ2) | **EB hyper-bounds** σ ∈ [0.1, 3], a, b ∈ [0.2, 50] | **σ 0.1, a 0.2, b 50 at their bounds** | a hyperprior integrated (as F2) |
| 16 | own value (inherited, AZ2) | the innate protest law (the youth's start) | (log 60, 1.5, 1, 1) | — |
| 17 | own value (inherited, AZ2) | lapse supports l_in {10⁻³, 10⁻², 5·10⁻²}, l_out {1/3, 1/10, 1/30} | — | continuous by EB |
| 18 | own value (inherited, AZ2) | ρ_G support {10⁻⁵, 10⁻³, 1/200}, with no absorbing point | — | **load-bearing in G5** (§8.1) |
| 19 | own value (inherited, AZ2) | age blocks 16 × 10 steps | — | exact ages |
| 20 | own value (inherited, AZ2) | the bank marginals integrated under a flat Dirichlet | — | the concentration by EB |
| 21 | own value (inherited, AZ2) | the ED spread support and truncation; cost cap 500 | — | a tail state; the cap is a compute bound |
| 22 | own value (inherited, AY2) | π_R and g_in supports | (2 values) | a Beta and a log-normal by EB |
| 23 | own value (inherited, AY2) | R credit lag 30 | — | K by evidence |
| 24 | own value (inherited) | γ per kind; T; w_I | (3 values) | AX1's K4 |
| 25 | own value (inherited) | the bank prior as a product of five marginals | — | a joint prior with π_R and phase length (BA1) |
| 26 | own value (inherited, AX2) | the silence clock; coarse members weigh, the fine member plans | (2 values) | a learned "what ends a silence" |
| 27 | own value (inherited, AZ1) | τ prior and grid for the onset reader; fit grids; row-prior form; absence EB not refitted; σ_n; onset reader; re-solve cadence; quadrature | (8 values) | as AZ1 §9 |
| 28 | own value (inherited, J) | AZ1's exposure priors (expo, expo_mix, hrow, aw) taken from J, not refitted on the shared youth | — | BA1's slot |
| 29 | own value (inherited) | the youth setting (BA1's: ε 0.1, γ 0.99, w_I 0.1, draws on, room on) | — | ε by her own uncertainty |
| — | test parameter | λ₀ | **0.0058, fixed** | the brief's |
| — | oracle form | L∞ε = the warm-up with the youth's draws, then frozen | — | AX1's form for CAW1's L∞ε |
| — | form | a lapse state and a gone state; a stop only at a harsh → warm boundary; R's prior row = his warm row; q's point at 1 | — | the form is the design |

**Removed from J's table:**
- λ₀ as the design's youth centile (now fixed);
- the youth at 600 / 700 steps (one shared youth at 1,000);
- the q Beta alone (now with a point mass at 1).

**Rules: 10** (8 inherited, 2 mine: V1 and the q = 1 extrapolation). **Own hand-set values: 34**: 3 mine (items 11–13) and 31 inherited, counting items 22, 24, 26 and 27 by their parts. **Failed checks: 7**:
- G3;
- G4 (one prior, which is G3 and G4 together, is not counted twice);
- G5;
- policy proper;
- total against B;
- the twin;
- gone men seen gone in the youth (the slot's own sub-item; the youth reads them as lapsing).

## 10. Cuts

- **4 worlds** (2 seeds), not 8 (prereg).
- **The trace arms on the 2 rich worlds only:** n = 2, a direction.
- **L∞, L∞ε and B on the never-stopper only.**
- **J itself not re-run:** its column in §0 is CAZ1's, on other seeds.
- **The youth's bank evidence not re-scored under V1:** the youth stores sums, not steps (§2).
- **No second setting.**

## 11. Every post-hoc change

| id | when | what | evidence seen before it |
|---|---|---|---|
| p0 | before the prereg, on the smoke prior | V2 restricted to the warm row (the harsh row's κ ran to the grid edge, unidentified); listed in the prereg | the smoke fit (AZ2's youth + my 4 gone men); no test life |
| p1 | after the test | **the prereg's count of lives says 60;** the arms it lists make 56, and 56 ran. No arm was added or dropped | — |
| **p2** | after every verdict above | **V1R** (ba2_v1r.py, run_v1r.py; posthoc.sha256): V1's rule applied to his rows (silent steps' row credit held while her silence is open, replayed at its end). On the vigil and the depressed man, W4, 8 lives. A held lag-context quiet step is replayed onto his ordinary counts, not his lag counts (an approximation) | every gate's verdict, and the trace showing the rows learning his silence |
| p3 | after the test | read-only traces: the repairer's P(stopped), P(harsh) and forecast every 50 steps; the vigil's late acts, protest law and warm-row answer rates; lag skips (11–166 per vigil life, not the cause) (out/trace_posthoc.txt) | the verdicts |
| p4 | after the test | §3's estimate of ρ_G's per-step evidence (about 10⁻³ nats per step) is a back-of-envelope reading, not a measurement | the vigil's marginals |

None of p1–p4 changes a test life, a prior or a gate's rule. V1R is reported in §8 as a direction, not as the design.

## 12. Interface to BA1

- **One mind, one youth.**
  - BA2 subclasses CAZ1's JZ and touches only the bank's evidence bookkeeping (`bank_step`, `bank_post`, `freeze`) and the protest law's q grid and prior. V2 and V3 are prior changes.
  - BA1's changes (exploration judged on information, π_R as a Beta integrated jointly with phase length, eh on the quiet class, radj) touch `learn` / `solve_him`, the π_R axis of the bank prior, and the exposure fit.
  - **The overlap is one point:** the π_R axis. V1's collapse treats π_R as a non-lapse axis, credited at once, so BA1's joint π_R prior drops in unchanged.
  - Joining is `class BA(BA1-mixins, BA2)`, with BA1's methods first.
- **What BA1 needs from BA2:**
  - **the youth should run under V1** (or store per-step bank increments), so that its gone men's silences are credited to G and ρ_G, not to a lapse chain. On J, the shared youth's five gone men end at P(gone) 0.03–0.57;
  - **the shared youth has one gone man, silent for 211 steps.** My four extra (12284, 12288, 12289, 12298; out/youth_extra.pkl) are there for the next shared youth;
  - **the youth's fitted warm-length spread is 0.5** (sd log). On my repairer it makes false onsets when one is overdue (§3). BA1's joint π_R / phase-length prior is where that spread is decided;
  - **L∞ in rich worlds again believes the never-stopper stopped** (0.74, 0.61). L∞ε's draws lower that (0.10, 0.47) without a loss gain.
- **What BA2 needs from BA1:**
  - an honest π_R (plain men's evidence ≤ 0). With the 0.71-on-0.4 prior, the never-stopper fails here at 0.178;
  - exploration that finds out in rich worlds. Her loss gap to L∞ and B in rich worlds is leaving: 0.67 and 0.39 of his harsh phases, against 0.92–0.99.

## 13. What she still cannot express, and what it cost

**She still cannot express:**
- **"he is gone for good, and I can stop calling":** V1 stops the lapse chain, and his rows take the silence. Even with his rows held (V1R), G returns at a rate she cannot learn from one silence (§8.1);
- **"his phase is overdue, but he has stopped":** an overdue onset plus one stray step reads as an onset (§3);
- **"he has not stopped; his warm phases are just long":** BA1's slot;
- **"this is mine"** (the twin).

**Cost:**
- about 44 minutes of wall time on 3 processes beside BA1 (extra youth 2, smokes and fits 6, test 31.5, post-hoc 4);
- 56 test lives, 8 post-hoc lives and 4 extra youth lives, about 7,000 process-seconds;
- a design life of 1,200 steps takes 47–157 s under contention, and an L∞ or L∞ε life (2,400 + 1,200 steps) 211–327 s.

V1 adds one 243-float vector, and one 27 × 9 log-sum-exp per bank read while a silence is open. The q grid grows from 61 × 20 to 61 × 21. That is inside the M1 at 5 Hz, as J's.
