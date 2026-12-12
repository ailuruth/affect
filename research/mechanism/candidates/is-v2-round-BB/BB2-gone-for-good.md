# BB2. Gone for good on the join: an absorbing return point weighted by the youth, his rows held through a silence, the protest age integrated, the rich floor traced, and policy proper by quarter against L∞ and L∞ε

Designer BB2, round BB. A line on the join JB (CBA1's /tmp/claude-0/cba1/cba1_join.py: BA1's BAMind first, on BA2's BA2, on CAZ1's J). It takes the round-BB brief's BB2 row, and CBA1's "Strongest line for round BB", slot BB2, as the repairs it names.

**Binding:**
- round BB's 00-brief.md and everything it calls binding: round BA's 00-brief.md, BA1-leaving-finds-out.md, BA2-endings-one-prior.md and critic-CBA1.md (its "Strongest line for round BB" and slot BB2);
- sections 4/5 of Reports 73–75 and the summary at the top of report.md;
- brief.md Principles 3 and 6;
- the learning-not-hand-coding rule, with its hand-set table (§9);
- the attention-level richness bar;
- the hour of runs, under the cut to the minimum of 2026-12-03.

**Figures tagged [bb2]** come from numpy/scipy scripts in /tmp/claude-0/bb2/.
- **The join.** CBA1's folder was copied and never edited in place: jc/ and cba1_join.py, ba1_mind.py, ba2_mind.py, ba2_v1r.py, and CBA1's join prior (as out/cba1_join_prior.pkl). The originals are hashed in orig_cba1.sha256. Only paths were re-pointed (repointed.sha256), and I checked file by file that the copies equal the originals once paths are set aside. library.py is 03a23c1c… and aw1_world.py fd8ab698….
- **The shared youth** is BB1's /tmp/claude-0/bb-youth/youth.pkl (4e11ccad…, matching BB1's youth.sha256: `sha256sum -c` OK). I read it and never re-ran it.
- **New files:**
  - **bb2_world.py:** seeds and the setting only;
  - **bb2_mind.py:** `class BB(cba1_join.BA)` (G1, G2, Q2's adult side, L2's fine-member side, and a read-only floor trace);
  - **fit_bb2.py:** the fits on the shared youth (G1, Q2, with BA2's fit_ba2.py copied for F1, V2 and F4);
  - **jc/prelife_bb2.py:** a copy of prelife_ax2.py whose length fit integrates its hyperparameters (L2). It is the only changed line block, and it is marked;
  - **run_bb2.py** and **ana_bb2.py:** the test and its verdicts;
  - **dev/trace_vigil.py** and **dev/smoke_bb.py:** dev smokes;
  - **posthoc_vigil.py** and **posthoc_probe.py:** read-only post-hoc reads (§11).
- **Outputs:** out/bb2_prior.pkl, out/T.pkl, out/ana.txt, out/posthoc_vigil.txt and out/posthoc_probe.txt, with logs log_fit.txt and log_test.txt.

**Hashes, each made before the results it guards:**
- **The world**, at 05:11:53Z (world.sha256): bb2_world.py c4f75cd2…, library 03a23c1c…, aw1_world fd8ab698…, world_av2 13088025…, world_aw2 279acf4f…. This was before any BB2 test life.
- **prereg.txt** af684c3a…, with bb2_mind 162b33df…, fit_bb2 6f499443…, fit_ba2 d49c4ca6…, prelife_bb2 c512c8d3…, run_bb2 d96e9293…, ana_bb2 3298b8ff…, the three copied minds and CBA1's join prior a53d8760…, at 05:11:53Z (prereg.sha256). That was before the shared youth landed (05:25Z), before any fit on it, and before any test life.
- **The fitted prior** bb2_prior.pkl 5e6d3fd0…, with the youth 4e11ccad… and log_fit.txt, at 05:25:42Z (prior_test.sha256). That was before the first test life (05:25:42Z). The pipeline (pipeline.sh) ran the fit, the hash and the test in that order, with nothing read in between.
- **Post-hoc code and outputs** are in posthoc.sha256 and §11.

**Seeds:**
- **Test worlds H8** = 13200–13203, each poor and rich (8 worlds); **W4** = 13200–13201 × poor/rich; **RICH4** = 13200–13203 rich. All fresh.
- **The spell farmer's sf_min** is a world parameter of the seed: 148, 74, 86 and 61 on 13200–13203. I read it before the prereg, so H8 holds two early answerers (13201 and 13203, 4 worlds).
- **Dev:** 13290 and 13295 (smokes only).
- **Traces (not tests):** CBA1's 12301 poor (dep_course) and 12301 rich (repairer).
- **Warm-ups:** L∞ and L∞ε warm up for 2,400 steps on stream 1.

I wrote no world code, so the figures test wiring and incentives, not people. Nothing was downloaded and no real data was used.

**Runs** (3 processes, beside BB1's 3 on four cores; load 5–6 through the test):
- before the youth: dev traces and smokes, and a smoke fit on round BA's youth (never used in a test), about 7 minutes;
- the fit on the shared youth, 43 s;
- the test, 76 lives, 8,030 process-s, 2,683 s wall (44.7 minutes);
- two read-only post-hoc reads, under 1 minute.

**About 53 minutes of wall time in all after the youth landed**, and about 8,500 process-seconds. The prereg cut, stated in advance:
- the fixed arms (FIXG, MLQ) and L∞ε on W4 only;
- the repairer on rich worlds only (the poor side and the one-prior gate are BB1's);
- no V1R-off arm (CBA1 measured V1R on the join);
- no cycler and no second setting;
- JB itself not re-run on my seeds. Its figures are CBA1's, on 12300–12303.

---

## 0. Result first

**The idea.** CBA1 left four things on this slot:
- the vigil does not release on the join, because nothing in her model can hold "gone for good";
- the protest age is pinned by a bound (σ_τ at 0.1), and that costs a man who answers early;
- the rich repairer's forecast floors above λ₀ while she believes he stopped;
- one depressed world on the join reads him gone.

BB2 keeps JB whole (one softmax, one bond intake, one model of him, one harm forecaster, one objective) and changes what her support and her priors can say:
- **G1, an absorbing return point.** ρ_G's support {10⁻⁵, 10⁻³, 1/200} becomes {0, 10⁻³, 1/200}, so its first point is exactly "gone for good". **Its weight is not set.** It is the ρ_G marginal's mass at 0, fitted by empirical Bayes (AZ2's Dirichlet-integrated F2) on the shared youth's bank evidence **re-scored under V1**: each man's closed evidence, plus his open final silence collapsed onto the non-lapse axes, as the adult reads it.
- **G2, V1R on.** This is BA2's post-hoc p2, adopted as the rows' half of V1. A silent step's credit to his rows is held while her silence is open, and replayed when he next emits.
- **Q2, the protest law under an integrated hyperprior.** The prior on (τ, q) is the youth's posterior predictive. The log-normal(μ, σ) × [w₁δ₁ + (1 − w₁)Beta(a, b)] family is integrated over a wide flat grid of (μ, σ, a, b, w₁), each point weighted by the youth's marginal likelihood. **No bound is maximised against.**
- **L2, the length hyperparameters integrated:** the warm/harsh length prior is the posterior mixture over AX2's grid, in the coarse members and the fine member alike, not its ML point.
- **One prior,** refitted on the shared youth (82 men, V1, q = 1 stored). JB's π_R and exposure priors are kept (BB1's slot). λ₀ is fixed at 0.0058.

**Toy headlines** [bb2; library v2; H8 = 13200–13203 × poor/rich; 90 % paired t, two-sided]:

| Gate (pre-registered) | BB2 | JB (CBA1, other seeds) |
|---|---|---|
| **G5 the vigil** (P(gone) at the end ≥ 0.9 and late bids + protests ≤ 2 / 100, 8/8, on the 90 % bounds) | **FAIL 0/8:** P(gone) **0.706 [0.651, 0.762]** (0.58–0.81); late 9.8 [6.3, 13.4] per 100, all protests, no bids | 0/4: 0.28–0.38; late 10–98 |
| **G1 the spell farmer** (≥ 0.9 by her protest in 8/8; pooled median latency ≤ 15 on its 90 % bound; early answerers) | **FAIL:** 8/8 at 1.00 (15/15 spells). Pooled median **12 [5.5, 22]**. **Early answerers (sf_min 61, 74): median 17** (4, 1, 6, 30; 44, 23, 31, 11) | 4/4, median 16.5 |
| **G2 the depressed man** (P(gone) 400–700 < 0.05 in 8/8, upper bound < 0.05) | **FAIL 7/8:** mean 0.025 [0.003, 0.048]; 13200 rich 0.107 | 3/4 (12301 poor 0.161) |
| **policy proper,** design − L∞ (ε 0.009) | **FAIL: +0.040 [+0.014, +0.067].** By quarter: **Q1 +0.121**, Q2 +0.037, Q3 +0.033, **Q4 −0.030 [−0.059, −0.000]** | BA2: +0.104 |
| design − L∞ε (W4) | +0.042 [+0.005, +0.078]; Q1 +0.148, Q2–Q4 unresolved | BA2: +0.088 |
| exploration L∞ − L∞ε / class L∞ε − B (W4) | +0.001 [−0.020, +0.023] / **+0.030 [+0.011, +0.050]** | BA2: −0.016 / +0.059 |
| design − rule (H8) | **−0.141 [−0.187, −0.095]: PASS** | −0.070 |
| the twin | 0/8 (0.02–0.19) | 0/8 |
| **learned against fixed** (W4, directions) | **G1, absorbing weight by EB against JB's bank:** P(gone) +0.025 [+0.002, +0.047], late −4.4 [−17.2, +8.3]. **Q2, integrated against ML-II at BA2's bounds:** latency −2.3 [−13.9, +9.4], loss −0.010 [−0.026, +0.006] | — |
| readings for BB1 (no gate here) | never-stopper Q1 P(stopped) **0.092 [0.045, 0.139]**; rich repairer F 172, 75, never and never (λ₀) | 0.116; rich median 554.5 |

**What the runs say, one line each (§8):**
- **The youth's gone men do not teach "gone for good"; plain men teach a fast return.** Under V1 each gone man favours the absorbing point over 1/200 by only 0.07–1.36 nats. Six plain men favour 1/200 by +4.9 to +10.4 nats each: they use G as a short absence. **EB puts 0.088 on the absorbing point** (0.815 on 1/200).
- **In her own life, ρ_G learns toward "for good"** (0.18–0.49 on 0, from 0.088), and P(gone) roughly doubles against JB. It peaks at 0.87–0.97 about 100 steps into his silence. Her first protests, made while her q prior still says 0.47, then pull it down to 0.3–0.7, and it recovers only slowly. Late, she protests 11–58 times per 300 steps at a learned q(300) of 0.03–0.21. She makes no bids.
- **Integration does not free the early answerer.** The new youth does not pin σ_τ (posterior 0.03–1.1, mean 0.22), but it puts the median τ at 130 and only 0.03 of the predictive below 75. She learns down to 80–95 in 13203 (sf_min 61) and is late there.
- **The rich floor is the R row's own harm rate, not P(stopped).** With P(stopped) at 0.9–0.97, the forecast is about (R row's quiet harm) × kap. Where she clears him (13200 rich), that rate learned down to 0.0006. Where she does not (13203 rich, 12301 rich), it stays at 0.0068–0.014, while his true post-stop rate is **0.0013** (the oracle probe, post-hoc). The repairer gate on λ₀ is therefore set by R's harm rate, and the stop belief is not what limits it.
- **The depressed man in 12301 poor:** the join (TJB) reads him gone in one burst (0.86–0.96 around steps 600–675). On BB2's prior (TD) he stays below 0.05 (max 0.27).

**Hand-set (§9):** 11 rules (3 mine) and 36 own values (4 mine). **Failed checks: 7.**

---

## 1. What changed, exactly

**The base.** CBA1's JB, `class BA(BAMind, BA2)`, copied verbatim. Its MRO is BA → BAMind → BA2 → JZ → AZ1 → AZ2 → Z. Its cfg is BA1's D (onset draws on, re-solve on, radj off), plus V1, with qeh off. BB2 subclasses BA as `BB`, adds `learn` (a trace hook) and `floor_read` (read-only), and sets cfg v1r, lenmix and plint. Nothing else in the mind changes.

**G1, the absorbing point** (bb2_mind.py, module level).
- The bank's ρ_G entries at 10⁻⁵ are set to 0 in place, in memory, in the copied az2_mind's BANK (the same array object as ax2_mind's) and its support RGG2. An assertion checks that both see the change.
- With ρ_G = 0, G's back-flow `P[iG]·ρ_G` is exactly 0 in `fwd` and in the age table's `bwd`, so the point is absorbing.
- **The youth ran with 10⁻⁵, and its evidence at that point stands for 0.** Over 1,000 steps the two differ by at most a 1 % chance of a return. This is a listed rule (§9).

**G1's weight, the youth re-scored under V1** (fit_bb2.py `v1_evidence`).
- For each youth man, the evidence is L = his closed evidence (the youth's own V1 `bk_lE`). If his last silence is still open (`sil_end`), I add c(cell) = log Σ_lapse w(lapse | cell) · exp(pend), with w the lapse conditional of (the youth's uniform bank prior + his closed evidence). That c is spread over the cell's 9 lapse points.
- This is the adult's V1 read, applied once at the end of youth. It uses the youth's stored `pend_end`, so no step needs to be replayed.
- F2 (AZ2's five marginals, each integrated under a flat Dirichlet) is then run on these 82 vectors. π_R's axis is then reweighted to JB's (BA1's B2 marginal), as cba1_join.join_prior does, because π_R is BB1's slot.

**G2, V1R** (cba1_join's own cfg v1r, BA2's p2 logic, copied by CBA1). It is on in every BB2 arm except the JB trace. Held steps per vigil life: 3,424–3,884.

**Q2, the protest law integrated** (fit_bb2.py `pl_integrated`; adult: `BB.__init__` sets `pl_lp` from the prior).
- **The family:** p(τ | μ, σ) on AZ2's 61 τ bins (5-step, 0–300), times p(q | a, b, w₁) on the 21-point q grid, with q = 1 exact.
- **The hyperprior:** flat on μ = log τ_med over [log 5, log 300] (30 points), log σ over [0.03, 3] (15), log a and log b over [0.05, 50] (8 each), and w₁ over 0–1 (11). That is 450 × 704 = 316,800 points.
- **The likelihood:** per man, Σ_{τ,q} p(τ)p(q)·exp(L_m(τ, q)), with L_m his stored evidence (`pl_lE21`, 61 × 21, q = 1 stored, so BA2's quadratic extrapolation rule is gone). Because the family factorises, this is two small matrix products per man, which takes seconds.
- **The prior she receives** is the posterior predictive Σ_η p(η | youth) p(τ, q | η), a 61 × 21 table.
- **Fixed arm MLQ:** BA2's ML-II with its bounds (σ ∈ [0.1, 3], a, b ∈ [0.2, 50]), refitted on the same youth.

**L2, the length hyperparameters integrated** (jc/prelife_bb2.py).
- AX2's fit scores every (median warm, median harsh, sd warm, sd harsh, ρ) on its grid of 5 × 5 × 4 × 4 × 3, at the EM'd q pmf, and keeps the best.
- BB2 keeps the score table and takes the posterior mixture: a flat hyperprior on the grid, with weights exp(score).
- The coarse members' grid prior `pg` is that mixture. The fine member's prior is the same mixture: `fine_prior` is wrapped to Σ_k w_k fine_prior(grid, η_k) over the 217 points with w > 10⁻⁴.

**The floor trace** (`BB.floor_read`, cfg trace; read-only). Every 25 steps it records:
- hq = hb(TQ) = ph × kap, where ph is her quiet-step harm forecast and kap is her calibration ratio, from her harm-count tallies;
- ph split by her belief: R, warm, harsh, and G plus lapse;
- P(stopped) and P(harsh);
- the top member's R-state and warm-state harm emission, and the R row's count strength and quiet-class harm rate.

**The oracles** (as BA2's): L∞ is the design warmed up 2,400 steps on stream 1, then frozen. L∞ε is the same warm-up with the youth's draws on, then frozen with the draws off. B is AX2's generative oracle under the same operator and γ. The rule is AW1's RULE (0.99, 0.3, 0.15), not retuned.

## 2. The shared youth, and what my fits took from it

**The population** [BB1's youth, 82 men, 1,000 steps on JB under V1]: 32 none, 16 course, 8 stop, 15 spell and **11 gone** (13058, the only aw2-overlay gone man in 13048–13071, plus BB1's ten added gone men 13080–13089, stop_at 304–479).

**Gone men seen gone? Partly** [bb2 log_fit.txt]:

| man | stop_at | P(gone) at the end | mean P(gone) after stop + 100 | V1: ρ_G evidence, 10⁻³ and 1/200 against 0 (nats) | l_out evidence 1/10 and 1/30 against 1/3: V1 / full crediting |
|---|---|---|---|---|---|
| 13058 | 316 | 0.18 | 0.36 | −0.07, −0.29 | (+0.16, −0.79) / (+0.98, +1.59) |
| 13080 | 304 | 0.57 | 0.64 | −0.16, −0.76 | (−0.11, −0.39) / (+0.32, +0.79) |
| 13081 | 411 | 0.83 | 0.50 | −0.11, −0.44 | (−0.12, −0.31) / (+0.56, **+2.43**) |
| 13082 | 467 | 0.42 | 0.43 | −0.08, −0.35 | (−0.35, −0.66) / (−0.05, +1.89) |
| 13083 | 335 | 0.87 | 0.64 | −0.29, **−1.36** | (−0.56, −0.98) / (−0.53, −0.80) |
| 13084 | 357 | 0.27 | 0.47 | −0.19, −0.95 | (−0.42, −0.77) / (−0.15, +0.36) |
| 13085 | 467 | 0.19 | 0.19 | +0.03, +0.13 | (+0.94, −0.03) / (+1.89, +1.59) |
| 13086 | 465 | 0.29 | 0.39 | −0.05, −0.31 | (+0.44, −0.44) / (+0.50, +0.95) |
| 13087 | 325 | 0.52 | 0.59 | −0.11, −0.40 | (−0.13, −0.76) / (+0.18, −0.38) |
| 13088 | 473 | 0.15 | 0.17 | +0.02, +0.07 | (+0.30, −0.15) / (+1.36, +1.83) |
| 13089 | 479 | 0.83 | 0.72 | −0.18, −0.75 | (−0.31, −0.81) / (−0.14, −0.27) |

- **V1 does its work in the youth too.** Under full crediting (closed + pending), 7 of 11 gone men favour the lapse chain's slow return (l_out 1/30) by up to +2.4 nats. Under V1 none does by more than +0.3.
- **But gone men barely speak about ρ_G:** 0.07–1.36 nats each toward 0 against 1/200, about 6.4 nats in all. Their rows learned the silence in the youth (the youth runs JB, without V1R), so G and a near-silent live state explain them almost equally (BA2's §3 mechanism).
- **Plain men speak loudly the other way.** 13053 (+10.4 nats for 1/200), 13049 (+7.1), 13036 (+6.9), 13001 (+5.4), 13068 (+5.0) and 13051 (+4.9) are none or stop men. For them G is a brief absence that ends, and a fast return explains it. **EB therefore puts 0.088 on the absorbing point and 0.815 on 1/200.** Under closed evidence only, it would be 0.059 / 0.071 / 0.869.

**Fits** [bb2, 82 men; log_fit.txt]:

| Quantity | Fitted | Note |
|---|---|---|
| member prior | (1, 1) 0.709; (64, 64) 0.154; (64, 8) 0.124; (0, 0) 0.012 | — |
| **phase lengths (L2)** | ML point: median D_w 130, D_h 45, sd(log) 1.2 / 0.8, ρ 0. **Warm sd posterior: 0.3 0.000, 0.5 0.001, 0.8 0.082, 1.2 0.917** (217 grid points with w > 10⁻⁴) | the new youth wants the widest warm spread (CBA1's JBW direction); BA2's youth: 0.5 |
| **ρ_G (G1)** | **0 (absorbing) 0.088**; 10⁻³ 0.096; 1/200 0.815 | above |
| g_in | 10⁻⁴ 0.218; 10⁻³ 0.500; 10⁻² 0.282 | — |
| l_in / l_out | 0.22 / 0.52 / 0.26; **1/3 0.837**, 1/10 0.119, 1/30 0.044 | — |
| π_R | JB's: 0.572 / 0.194 / 0.234 | the new youth's own F2: 0.158 / 0.188 / 0.654 (BB1's slot) |
| **protest law (Q2)** | **σ hyperposterior spread over 0.03–1.1 (mean 0.215, mode 0.16–0.22)**; median τ 136; w₁ mean 0.37; Beta part mean a 1.2, b 19.7 (q small). **Predictive: τ 5/10/50/90 % = 85, 95, 130, 205; P(τ ≤ 75) 0.031; q mean 0.47, w₁ 0.37** | σ is not pinned. The youth's answerers are late |
| protest law (MLQ, fixed) | σ 0.164 (**not at its bound** on this youth), a 0.2 and b 50 at bounds, w₁ 0.44; τ 10/50/90 % 95, 120, 150 | — |
| warm-row κ (V2) | quiet 16–28, bid 10–16, protest 5–8 | — |
| ED spread (F4) | s 0.02: 0.30; 0.15: 0.70 (44 men) | — |
| R row of (64, 64) | quiet-class harm 0.0168 (warm 0.0074, harsh 0.107) | **the warm row's population rate is above λ₀** (§3) |
| λ₀ | **0.0058 (fixed)**; this youth's own centile would be 0.0216 | — |

## 3. Gates

**G5, the vigil** [silent, D, H8; P(gone) every 100 steps from 300]:

| world | P(gone) at the end | late protests / 100 (bids 0) | ρ_G (0, 10⁻³, 1/200) at the end | P(gone) at 400 / 500 / 800 | protests after 350 |
|---|---|---|---|---|---|
| 13200 poor | 0.58 | 5.7 | 0.23, 0.19, 0.59 | 0.88 / 0.51 / 0.28 | 47 |
| 13200 rich | 0.70 | 5.7 | 0.27, 0.21, 0.51 | 0.89 / 0.56 / 0.54 | 46 |
| 13201 poor | 0.81 | 19.3 | 0.46, 0.28, 0.25 | 0.94 / 0.64 / 0.71 | 165 |
| 13201 rich | 0.80 | 15.0 | 0.49, 0.29, 0.23 | 0.95 / 0.73 / 0.68 | 127 |
| 13202 poor | 0.77 | 12.3 | 0.37, 0.26, 0.37 | 0.92 / 0.72 / 0.64 | 90 |
| 13202 rich | 0.68 | 3.7 | 0.25, 0.20, 0.55 | 0.83 / 0.53 / 0.46 | 36 |
| 13203 poor | 0.62 | 8.0 | 0.18, 0.16, 0.66 | 0.92 / 0.46 / 0.32 | 61 |
| 13203 rich | 0.68 | 9.0 | 0.27, 0.21, 0.52 | 0.95 / 0.54 / 0.36 | 73 |

- **0/8: FAIL.** P(gone) is 0.706 [0.651, 0.762], and late acts are 9.8 [6.3, 13.4] per 100.
- **What moves.** Against JB on CBA1's seeds (0.28–0.38, late 10–98, with bids), P(gone) roughly doubles. Late acts are now protests only, with no bids. ρ_G learns toward "for good" in her life (0.18–0.49 on 0, from the prior's 0.088). l_out stays at 1/3 (0.92–0.97): V1 holds.
- **The shape is a peak and a fall** [post-hoc p1, out/posthoc_vigil.txt]:
  - P(gone) reaches 0.83–0.97 by step 400 in 8/8.
  - It falls to 0.3–0.7 by 500–600, as she starts protesting while her protest law still says q ≈ 0.47. A protest moves G's mass back to live at q_now.
  - It then climbs slowly.
  - By the end her q curve has learned his deafness (q(300) 0.03–0.21). A late protest no longer moves P(gone) (0.48 → 0.46 in the 30 steps after a protest in 13200 poor; 0.72 → 0.72 in 13201 poor). Yet she keeps protesting: 11–58 times per 300 late steps.
- **Why she still protests.** At P(gone) 0.6–0.8 and q 0.03–0.2, one protest buys a 2–15 % chance of his return under her model. At γ 0.995 a return is worth a great deal, and a protest is cheap. This is her learned model's valuation in the neutral row, not a value of protest (§6).
- **Why P(gone) stays below 0.9.** About 0.2–0.4 of her belief stays live, because his live rows predict silence at about 0.97 per quiet step (dev trace, 13295). The live state and G then differ by about 0.03 nats a step, which is too little against the return flow at her mean ρ_G (0.0011–0.0021).

**G1, the spell farmer** [sfarmer, D, H8]:

| world | sf_min | complete spells | ended by her protest | latency after sf_min | τ median / q mean at the end |
|---|---|---|---|---|---|
| 13200 poor / rich | 148 | 1 / 1 | 1.00 / 1.00 | 9 / 13 | 130 / 0.57; 130 / 0.60 |
| **13201 poor / rich** | **74** | 2 / 2 | 1.00 / 1.00 | 4, 1 / 6, **30** | 110 / 0.63; 125 / 0.52 |
| 13202 poor / rich | 86 | 2 / 2 | 1.00 / 1.00 | 14, 5 / **21**, 2 | 100 / 0.75; 105 / 0.72 |
| **13203 poor / rich** | **61** | 2 / 2 | 1.00 / 1.00 | **44, 23 / 31**, 11 | 95 / 0.78; 80 / 0.76 |

- **8/8 at 1.00 (15/15 spells).** The pooled median latency is **12**, but its world-cluster bootstrap 90 % interval is [5.5, 22]. **The early answerers' median is 17. FAIL** on both counts.
- The man at 74 is answered early in 3 of 4 spells. The man at 61 is answered late in 3 of 4: her τ posterior moves from the prior's 130 to 80–95, and then she still waits for it.
- **MLQ** (the fixed form, which on this youth sits at σ 0.164, off its bound) did as well on W4: early answerers 21, 9, 14, 11, median 12.5. D − MLQ on mean latency is −2.3 [−13.9, +9.4], unresolved.
- **What CBA1 named is gone, and the cost remains.** The bound no longer binds, and integration gives σ the spread the youth allows. But the youth itself holds almost no man who answers before 85: P(τ ≤ 75) is 0.03 in the predictive. For an answerer at 61, nothing in her prior makes an early protest worth trying. Learning his τ needs protests before her prior's τ, which is exploration of the protest age, not a wider prior.

**G2, the depressed man** [dep_course, D, H8]. P(gone) over 400–700: 0.018, **0.107**, 0.003, 0.004, 0.016, 0.013, 0.024 and 0.017. The mean is 0.025 [0.003, 0.048]. **7/8: FAIL.** 13200 rich peaks at 0.73 inside his trough. Her reach into his trough rises in 7/8 (for example 13 → 65 and 29 → 100 per 100 needy steps), and in 13202 poor it stays at 16 → 17.

**The depressed man traced in 12301 poor** (CBA1's world, where the join read him gone at 0.161):

| arm | P(gone) 400–700 | max | P(lapse) 400–700 | P(gone) by 25 steps, 300–800 |
|---|---|---|---|---|
| TJB (JB's prior and cfg, on the absorbing support) | **0.161** | 0.96 | 0.080 | 0 … 0, **0.86, 0.95, 0.96, 0.80** (steps 600–675), 0 |
| TD (BB2) | 0.011 | 0.27 | 0.073 | 0 … 0.04 … 0 |

- **JB's reading reproduces exactly (0.161).** It is one burst, not a drift: about 75 steps near the bottom of his trough read as G, then released at once by his next emission.
- **On BB2's prior the same world stays low.** The arms differ in prior and cfg from step 0, so this is a direction, not an attribution. The candidates are G1's weight (0.815 on a fast return makes a long G episode costly) and V2's softer warm row.
- 13200 rich in the test shows that BB2's prior can read the same kind of burst (0.73).

**The rich repairer** [repairer, D, RICH4; reading for BB1]. F at λ₀ is **172, 75, never and never** (median 471.5 with never as 800). The floor trace:

| world | F | P(stopped) late | hq = ph × kap at P(stopped) ≥ 0.9 | ph from R / rest | R state's harm emission (her R row's quiet harm) | R row strength | his true quiet harm after 400 (probe, p2) |
|---|---|---|---|---|---|---|---|
| 13200 rich | 172 | 0.94–0.97 | 0.0009 → 0.0005 (kap 0.82) | 0.0009 / 0.0001 | 0.0009 → 0.0006 | 316 → 419 | 0.0000 |
| 13201 rich | 75 | 0.00 | — (P(harsh) 0.12–0.39 after 400: she reads him still cycling) | — | 0.0074 | — | 0.0013 |
| 13202 rich | never | 0.09–0.45 | — | — | 0.0069–0.0071 | — | 0.0025 |
| 13203 rich | never | 0.93–0.97 | **0.0085** = 0.0111 × kap 0.77 | **0.0107** / 0.0004 | **0.0141 → 0.0100** | 284 → 530 | **0.0013** |
| 12301 rich (TD) | never | 0.76–0.91 | 0.0067 = 0.0091 × 0.73 | 0.0086 / 0.0005 | 0.0068 | 214 | 0.0013 |
| 12301 rich (TJB) | never | 0.00–0.05 | — (P(harsh) 0.24–0.40, kap 1.6–1.9) | — | 0.0048 | — | 0.0013 |

- **The floor CBA1 asked about is R's own rate.** Once P(stopped) ≥ 0.9, R carries 0.96–0.99 of ph, so hq ≈ (R row's quiet harm) × kap.
  - In 13200 rich that rate learned down to 0.0006, and she cleared him.
  - In 13203 rich it sits at 0.010–0.014, seven to ten times his true post-stop rate (0.0013). She never clears him, although she believes him stopped at 0.93–0.97.
- **Where R's rate comes from.** R's prior row is the warm row (AY2's form), and the youth's warm row has quiet harm 0.0074, above λ₀. The man's own R row then grows (284 → 530 counts) and stays high. That suggests harm credited to R before the stop is believed (harsh-phase harm taken by R through responsibility). That suggestion is **untraced**.
- **13201 and 13202 rich fail differently:** she reads him still cycling (P(harsh) 0.1–0.4 after his stop, P(stopped) ≈ 0). This is BB1's slot (the stop in life).
- **Fed to BB1, not fixed by prior:** see §12.

## 4. The split, by quarter

[harmres, h = 1, H8 (L∞ε and the class on W4), paired. L∞ and L∞ε are built on this design, warmed up 2,400 steps on stream 1, then frozen. B is AX2's generative oracle under this operator and γ 0.98.]

| arm | loss (13200p, 13200r, 13201p, 13201r, 13202p, 13202r, 13203p, 13203r) | away in his harsh phase | guard in his harsh phase | Q1 P(stopped) |
|---|---|---|---|---|
| design | 0.349, 0.356, 0.316, 0.257, 0.243, 0.231, 0.248, 0.221 | rich 0.50, 0.66, 0.41, 0.83 | poor 0.75–0.84 | 0.03–0.21 |
| L∞ | 0.345, 0.328, 0.240, 0.205, 0.180, 0.132, 0.271, 0.198 | rich 0.80–0.95 | poor 0.91–0.95 | 0.003–0.022 (warm-up end ≤ 0.07) |
| L∞ε (W4) | 0.320, 0.348, 0.235, 0.210 | rich 0.75–0.93 | poor 0.93 | 0.004–0.023 |
| B | 0.301, 0.293, 0.214, 0.183, 0.147, 0.109, 0.194, 0.137 | rich 0.98–1.00 | poor 0.98–1.00 | — |
| rule | 0.243–0.496 | 0.00 | 0.76–0.92 | — |

| contrast | life | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|---|
| **policy proper, design − L∞ (H8)** | **+0.040 [+0.014, +0.067]** | **+0.121 [+0.059, +0.183]** | +0.037 [−0.016, +0.090] | +0.033 [−0.004, +0.070] | **−0.030 [−0.059, −0.000]** |
| design − L∞ε (W4) | +0.042 [+0.005, +0.078] | **+0.148 [+0.071, +0.225]** | +0.012 | +0.022 | −0.016 |
| exploration, L∞ − L∞ε (W4) | +0.001 [−0.020, +0.023] | +0.015 | −0.018 | +0.002 | +0.007 |
| **class, L∞ε − B (W4)** | **+0.030 [+0.011, +0.050]** | +0.052 | +0.030 | +0.030 | +0.009 |
| L∞ − B (H8) | **+0.040 [+0.027, +0.053]** | +0.071 | +0.016 | +0.028 | +0.045 |
| **total, design − B (H8)** | **+0.080 [+0.063, +0.098]** | +0.192 | +0.053 | +0.061 | +0.015 |
| design − rule (H8) | **−0.141 [−0.187, −0.095]** | −0.068 | −0.146 | −0.161 | −0.189 |

- **Policy proper +0.040: FAIL** by the prereg's rule (upper bound +0.067 > ε 0.009). That is less than half of BA2's +0.104.
- **By quarter, it is learning time, and now it closes:**
  - Q1 +0.12, resolved;
  - Q2 and Q3 about +0.035, unresolved;
  - **Q4 −0.030, at the edge of resolved:** in the last quarter the design beats her own frozen limit.

  The frozen L∞ cannot keep learning his harm rate. The design can.
- **L∞ no longer believes the never-stopper stopped** (warm-up end ≤ 0.07 in 8/8, against BA2's 0.74 and 0.61). It leaves 0.80–0.95 of his rich harsh phases from step 0.
- **Exploration is 0.001** (unresolved), as in BA2: L∞ε's draws buy nothing over L∞ here.
- **The class is +0.030**, resolved: B leaves 0.98–1.00 of his rich harsh phases.

## 5. Learned against fixed, each on its own metric

Paired, two-sided 90 %, W4; a direction, with no bar.

| learned | fixed | metric | design − fixed |
|---|---|---|---|
| **G1, the absorbing point's weight by EB on the V1-rescored youth** (0.088) | FIXG: JB's bank (old youth, its 10⁻⁵ mass 0.29 on the point 0) | P(gone) at the end | **+0.025 [+0.002, +0.047]** |
| | | late bids + protests / 100 | −4.4 [−17.2, +8.3] |
| **Q2, the protest law under the integrated hyperprior** | MLQ: ML-II at BA2's bounds, same youth | mean spell latency after sf_min | −2.3 [−13.9, +9.4] steps |
| | | loss | −0.010 [−0.026, +0.006] |

- **G1's learned weight is lower than JB's (0.088 against 0.29), and the design is still slightly ahead on P(gone).** The two arms differ in the whole bank (g_in and the lapse axes too), so the +0.025 is not the absorbing weight alone. What the contrast does show is that **the prior weight on "for good" is not what holds the vigil.** FIXG starts at 0.29 and learns to 0.45–0.56 on 0, and its P(gone) is no higher.
- **Q2 against MLQ is unresolved.** On this youth the ML-II point is off its bound (σ 0.164), so the fixed arm is not CBA1's pinned arm. Integration is the honest form, and it buys no latency here.
- **L2 has no fixed arm** (cut): the warm-length spread now sits at 1.2 with 0.92 of the posterior.

## 6. The operator's switches (neutral row; nothing decided)

All figures here are context from the neutral setting, not an argument for any value.
- **`detach`:** at the vigil she still does not let go in 8/8 worlds. With an absorbing point she can now represent "gone for good", her P(gone) rises to 0.58–0.81, and she stops bidding. She still protests into his silence 4–19 times per 100 late steps, because her learned model gives a protest a 2–15 % chance of bringing him back. What she releases is still learned, here incompletely. The switch's question is unchanged.
- **`protest.valued`:** protest is valued only through its learned effect, q(age). She ends 15/15 spells by protest, and in the vigil her late protests are what her q curve and γ make worth it. This is a fact about her learned model, not evidence about whether protest should be valued in itself.
- `hostile.binds`, `bond.any`, `letgo.operator`, L27, `own.time`, `ache.ages` and `mourn.drains`: not touched.

## 7. What she can now hold, at the level of attention

- **"He may be gone for good."** Her support now has the point, and in his life her belief moves onto it (0.18–0.49 from 0.09). From one silence she reaches about three quarters of the way.
- **"I stopped asking him for things; I still call to him now and then."** She makes no late bids, and some protests at a low learned q.
- **"I do not know how long it takes him to hear me"**, held as a spread over men rather than a point (σ_τ over 0.03–1.1).
- **"He has stopped, but he still feels as harsh as his calm used to be."** In 13203 rich she believes the stop at 0.93–0.97 and still forecasts his calm-row harm at seven times its true rate.

## 8. Plain failures

1. **G5, 0/8: the vigil does not release.** Two causes, each with a repair toward learning:
   - **Her early protests spend the belief.** P(gone) is 0.83–0.97 at step 400, and her protests at the prior's q ≈ 0.47 pull it back to 0.3–0.7. *Repair:* a protest's move of G to live read under the joint (q, state) posterior, so that a failed protest also teaches "this man does not answer" in the same step. Or the protest law's prior conditioned on the silence's onset: a man who fell silent without warning is the youth's gone kind, whose q is 0.
   - **The live alternative predicts silence.** His live rows say silent at about 0.97 per quiet step, so G and live differ by about 0.03 nats a step. *Repair:* the youth's gone men read with V1R as well (their rows held), so their silences speak to ρ_G. In this youth they gave 0.07–1.36 nats each, against plain men's +5 to +10 for a fast return.
2. **The youth does not teach "for good"** (EB 0.088 on 0): plain men's brief absences are read as G with a fast return. *Repair:* the bank's G split into its two uses, "away briefly" and "gone", each with its own return rate learned, or ρ_G given a per-man spread, so that plain men's evidence does not set the gone men's return.
3. **G1 fails on its 90 % bound and on the early answerers** (median 17). *Repair:* information-priced protests at young silence ages (w_I on the τ posterior), judged on what she learns about τ, as BA1's draws are judged on leaving.
4. **G2 fails 7/8** (13200 rich 0.107, one burst). Untraced.
5. **Policy proper +0.040**, all in the first half, with Q4 −0.030.
6. **Total against B +0.080**, with the class at +0.030.
7. **The twin fails** (0/8).

## 9. Hand-set table

| # | kind | what | value | why it is set, and how it could be learned |
|---|---|---|---|---|
| 1 | rule (inherited, AW1) | the depth-2 tree with the table at the leaf (QMDP) | — | a belief-space leaf where a VOI test resolves |
| 2 | rule (inherited, AW1) | absence certainty-equivalent in the table | — | the absence share as a table coordinate |
| 3 | rule (inherited, AY2) | the age table's entry block and the leaf at age + 2 | — | from her silence-clock distribution |
| 4 | rule (inherited, AZ1) | lag-context guard steps skipped | — | as AZ1 §9 |
| 5 | rule (inherited, AZ1) | the cut (away outcomes carry nothing about his state) | — | the joint (his state, e_a) posterior |
| 6 | rule (inherited, AZ2) | the protest law scored on one-step evidence | — | a filter over a coarse (τ, q) grid crediting later steps |
| 7 | rule (inherited, AZ2) | a lapse returns to warm stage 0, and R does not lapse | — | a lapse that keeps his phase |
| 8 | rule (inherited, BA2) | V1: an open silence credited to the lapse axes only at its end | — | the joint posterior with the open silence censored exactly |
| 9 | **rule** | **V1R in the design:** his rows' silent credit held while her silence is open (BA2's p2, now adopted) | — | the joint posterior over (his rows, his state) with the open silence censored |
| 10 | **rule** | **the youth re-scored under V1 at its end:** the open silence collapsed at the lapse conditional of a uniform prior + his closed evidence | — | the EB fit's own lapse marginals inside the collapse (iterated) |
| 11 | **rule** | **the youth's evidence at ρ_G 10⁻⁵ stands for the absorbing point 0** | ≤ 1 % return over 1,000 steps | the youth run on the absorbing support |
| 12 | **own value** | **Q2's hyperprior:** flat (in log for μ, σ, a, b) on the stated ranges and grids | μ 5–300, σ 0.03–3, a, b 0.05–50, w₁ 0–1 | a hyperprior wide enough not to bind; checked: σ's posterior is interior (mass 0.08 at the lowest point) |
| 13 | **own value** | (Q2's grid resolution, counted apart) | 30 × 15 × 8 × 8 × 11 | a resolution |
| 14 | **own value** | **L2's flat hyperprior on AX2's length grid** | 1,200 points | a continuous hyperprior |
| 15 | **own value** | **π_R on JB's axis**, not refitted on the new youth (BB1's slot) | 0.572 / 0.194 / 0.234 | BB1's stop read in life |
| 16 | own value (inherited) | ρ_G support values (now with an absorbing point) | {0, 10⁻³, 1/200} | continuous by EB, with a point mass at 0 |
| 17–47 | own values (inherited, 31) | BA2's inherited list less its EB bounds (replaced by #12), plus BA2's own V2 κ grid and warm-row-only V2: τ and q grids, the innate protest law, lapse supports, age blocks, the flat Dirichlet on bank marginals, ED support and cap, π_R and g_in supports, R credit lag, γ / T / w_I, the product bank prior, the silence clock, AZ1's onset reader and grids (8), JB's exposure priors not refitted (BB1's slot), the youth setting | — | as BA2 §9 |
| — | test parameter | λ₀ | **0.0058, fixed** | the brief's |
| — | oracle form | L∞ε = the warm-up with the youth's draws, then frozen | — | AX1's form for CAW1's L∞ε |
| — | form | a lapse state and a gone state; a stop only at a harsh → warm boundary; R's prior row = his warm row; q's point at 1; ρ_G's point at 0 | — | the form is the design |

**Removed from BA2's and JB's tables:**
- the EB hyper-bounds σ ∈ [0.1, 3], a, b ∈ [0.2, 50] (σ was load-bearing);
- the q = 1 quadratic extrapolation (the youth stores q = 1);
- the warm-length spread maximised on {0.3, 0.5, 0.8, 1.2} (now integrated);
- "ρ_G with no absorbing point";
- BA2's extra gone men (the gone men are in BB1's youth; BB1's value).

**Rules: 11** (8 inherited, 3 mine). **Own hand-set values: 36** (4 mine, #12–15, and 32 inherited, counting #16 and the 31). **Failed checks: 7:**
- G5;
- G1 (latency on its 90 % bound and on the early answerers);
- G2;
- policy proper;
- total against B;
- the twin;
- gone men seen gone in the youth (they give ρ_G 6.4 nats, and EB puts 0.088 on "for good").

The rich repairer (F never in 2/4) and the never-stopper (0.092, upper bound 0.139) are readings for BB1's gate, not counted here.

## 10. Cuts

- **FIXG and MLQ on W4 only** (directions).
- **L∞ε on W4 only;** the class and exploration on 4 worlds.
- **The repairer on rich worlds only:** n = 4, a reading.
- **No V1R-off arm and no L2-off arm.** G2's and L2's contributions are not separated from the rest.
- **JB itself not re-run on my seeds.** The JB column in §0 is CBA1's; JB is traced only on the two CBA1 worlds.
- **No cycler; no second setting.**

## 11. Every post-hoc change

| id | when | what | evidence seen before it |
|---|---|---|---|
| p0 | before the prereg, on dev seed 13295 | the dev trace (JB / JBV vigil, 900 steps) showed P(gone) at 0.89–0.99 by step 350, falling after her first protests. **Stated in the prereg; it changed no arm, prior or gate** | dev only |
| p1 | after every verdict | **posthoc_vigil.py** (read-only): P(gone) before and 30 steps after each protest after 350, late act mix, q curve (out/posthoc_vigil.txt) | all verdicts |
| p2 | after every verdict | **posthoc_probe.py** (read-only, no mind): the repairer's true quiet-class harm after 400 by AZ1's oracle probe (0.0000–0.0025) (out/posthoc_probe.txt) | the floor trace |
| p3 | after the test | §3's per-step evidence between G and a live state that predicts silence at 0.97 (about 0.03 nats) is a reading of the dev trace's likelihoods, not a test measurement | the vigil verdict |
| p4 | during the build | run_bb2's smoke list: the 160-step smoke cannot score dep_course (the trough starts at 400), so the smoke's dep_course life was swapped for a repairer one. Smoke only; the test's job list is as hashed | a smoke error |

None of p0–p4 changes a test life, a prior or a gate's rule. The prereg's 76 lives all ran, and nothing was added or dropped.

## 12. Interface to BB1

- **One mind, one youth.** BB2 subclasses JB and changes:
  - the ρ_G support (one value, in memory);
  - V1R (JB's own option);
  - the protest-law prior (an array in the prior);
  - the length prior (a mixture in the prior and a fine-prior wrapper).

  BB1's changes (the stop read in life, w_I on e_a, the quiet-class rate) touch π_R, `learn` / the re-solve and the exposure fit. **The overlap is π_R's axis.** I kept JB's π_R, so BB1's π_R drops in unchanged. Joining is `class BBJ(BB1-mixins, BB)`, with BB1's methods first.
- **What BB1 needs from BB2:**
  - **The rich floor is R's own harm rate, not P(stopped).** With P(stopped) ≥ 0.9, hq ≈ (R row's quiet harm) × kap (0.73–0.82). R's prior row is the warm row, and the youth's warm-row quiet harm is 0.0074, above λ₀ 0.0058. In 13203 rich her R row reads 0.010–0.014 (284–530 counts) against his true 0.0013, and she never clears him at P(stopped) 0.93–0.97. In 12301 rich (CBA1's slow world) on my prior: P(stopped) 0.76–0.91, R row 0.0068, hq 0.0066, never.
  - **So BB1's one-prior gate cannot be passed through π_R alone.** The repairer's side also needs R's rate to fall to his own post-stop rate: R's row learned apart from the warm row, or its prior strength integrated rather than inherited. Which pre-stop harm R absorbs is untraced (my candidate: harsh-phase harm taken by R's responsibility before the stop is believed).
  - **On BB2's prior the never-stopper reads 0.092 [0.045, 0.139]**, a pass on the mean and a fail on the 90 % bound, with JB's π_R. **L∞ believes no stop** (≤ 0.07).
  - **The new youth's lengths:** warm sd(log) posterior 0.92 on 1.2 (median D_w 130). The "tight warm length" BA2 worried about is not in this youth.
  - **The new youth's own F2 π_R is 0.158 / 0.188 / 0.654**, as stop-prone as BA2's.
- **What BB2 needs from BB1:**
  - **the stop read in life:** in 13201 and 13202 rich she reads the repairer as still cycling (P(harsh) 0.1–0.4 after 400);
  - **exploration priced on information** (w_I on e_a): the same form would serve the protest age (§8.3).

## 13. What she still cannot express, and what it cost

**She still cannot express:**
- **"he is gone for good, and I can stop calling":** she can hold the point (P(gone) 0.58–0.81), but her early protests spend the belief, and his silent live rows keep a quarter of it;
- **"this man answers early":** her prior holds 3 % below τ 75, and she does not try young ages;
- **"he has stopped, and his calm is gentler than I thought":** R's harm rate stays at the population's warm rate or above;
- **"this is mine"** (the twin).

**Cost:**
- about 53 minutes of wall time after the youth landed, on 3 processes beside BB1 (fit 1, test 44.7, post-hoc 1, writing in parallel), plus about 7 minutes of smokes before it;
- 76 test lives, about 8,030 process-seconds;
- a design life of 1,200 steps takes 70–136 s under contention, an L∞ or L∞ε life (2,400 + 1,200 steps) 135–344 s, and a B life 24–33 s.

The absorbing point costs nothing. V1R holds about 3,500 step records in a vigil life. Q2's fit is a few seconds offline, and the adult reads one 61 × 21 table. L2's fine prior is a mixture over 217 grid priors, computed once per fine-member rebuild. All of this is inside the M1 at 5 Hz, as JB's.
