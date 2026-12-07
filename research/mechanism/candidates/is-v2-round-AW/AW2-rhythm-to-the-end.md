# AW2. His rhythm learned to the end: "gone" with a learned way back, a stop state with its own counts, a hazard bank, an adaptive length grid, and the leaf carried along options

Designer AW2, round AW. A line, with parent AV2. It takes CAV1's AW2 slot (O1, O3, O4, O5, O7) as the repairs it names, and fixes CAV1's O2 (the γ path).

**Binding:**
- round AW's 00-brief.md and everything it calls binding: round AV's brief, AV1, AV2 and critic-CAV1.md, and the summary at the top of report.md;
- brief.md Principles 3, 6 and 10;
- the learning-not-hand-coding rule, with its hand-set table;
- the attention-level richness bar;
- the cut to the minimum of 2026-12-03.

**Figures tagged [aw2]** come from numpy scripts in /tmp/claude-0/aw2/:
- **world_aw2.py:** her pre-life population and her youth's exploration. AV2's copies of world_at1.py, prior.py and AS3's library v2 are hash-checked.
- **mind_aw2.py:** the mind. AV2's mind_av2.py and AU1's mind_au1.py are imported unchanged.
- **sim_aw2.py:** AV2's lives, with AW2's arms.
- **prelife_aw2.py:** the pre-life and every type-II fit.
- **run_aw2.py** runs the test blocks; **ana_aw2.py** gives every verdict.
- **Post-hoc, analysis and diagnostics only:** ana_cmp.py and x_away.py (§11).
- **Outputs:** out/prelife_aw2.pkl, prior_aw2.pkl, out/T1.pkl and out/XA.pkl.

**Hashes, each made before the results it guards:**
- **The world**, at 2026-12-07T05:06:46Z (prior.sha256): world_aw2.py 279acf4f…, world_at1.py 9034ff94…, library.py 03a23c1c…, prior.py 1cfeac09….
- **The pre-life code**, at 05:11:01Z (code_pre.sha256).
- **prereg.txt** 64206ae1…, at 05:11:40Z. It was written while the pre-life ran, before its fit was read and before any dev or test life.
- **The fitted prior** prior_aw2.pkl dc0f7151…, and **the test code** at 05:20:13Z (code_test.sha256: mind_aw2 3ef3374a…, sim_aw2 f5348506…, run_aw2 803093f5…).

**Seeds:** her pre-life, draw_blind men 800–831 with world_aw2's overlays; dev, seed 9006; **test, library v2 seeds 10900–10907**, never run by anyone, each poor and rich.

I wrote the additions to the world, so the figures test wiring and incentives, not people. Nothing was downloaded and no real data was used.

**Runs** (all on 2 processes; AW1 shared the four cores):
- 32 pre-life lives, 359 s wall;
- 5 smoke and dev lives, about 3.5 min;
- 136 test lives, 3,041 s wall (6,032 process-seconds);
- 4 diagnostic lives, about 75 s.

**About 62 minutes of wall time in all.** To hold the hour I cut against round AV (prereg, §11):
- 16 → 8 worlds for model class, guard exposure and the repairer;
- 12 → 8 for the spell farmer;
- FIXN, QMDP, D0, the AU1 arm, the con alarm and `hostile.binds` not run;
- L∞ not built;
- at T 0.03, design only, on 4 worlds per partner.

---

## 0. Result first

**The idea.** CAV1 found that every remaining failure of AV2's rhythm had one of four causes. **She learns what he does, but not what ends it:**
- **"gone" was final by construction**, so a lapse that protest ends read as an ending;
- **"he has stopped" borrowed the warm law's counts**, with a hand-set hazard;
- **his lengths lived on a 20 % grid;**
- **information value lived one Bellman step deep.**

AW2 gives each a learned form:
- **W1, "gone" is a regime with a way back:** he returns at hazard ρ_G, and a protest at G brings him back with probability q_G;
- **W2, R has its own counts;**
- **W3, a hazard bank:** (ρ_R, ρ_G, q_G) on a 27-point grid, learned by evidence from 27 stage filters, with a population pmf fitted on a pre-life in which silent men come back, some for good, some on protest;
- **W4, an adaptive 4 % length grid** around the posterior mode, rebuilt by refiltering her history;
- **W5, options "do a until he does something"**, exact in her joint belief. Every branch ends in the leaf at its own coordinates, so the leaf is carried along the option;
- **W6, the protest coordinate** asks "does protest bring him back from silence?";
- **a pre-life that explores** (ε 0.1), with the whole prior refitted.

**The operator and setting are parameters** (`temp`, `gamma_fixed`, `pi0`), run at A = T 0.003, γ 0.995 (AV1's) and B = T 0.03, γ 0.995 (AU1's T). Every arm, the oracles included, reads them from one cfg.

**Toy headlines** [aw2; library v2 behind AQ3Him; seeds 10900–10907; worlds = seed × poor/rich; setting A unless stated]:

| Gate (pre-registered) | AW2 | AV2 / CAV1 at the join |
|---|---|---|
| **model class L − LLEN** (h = 1, 8 worlds; ε 0.009) | whole **+0.024 [+0.013, +0.035] FAIL**; last half +0.011 [+0.002, +0.019] inconclusive | AV2's L − LCLK +0.022; CAV1 +0.026 |
| **model class LLEN − LCLK** | whole +0.011 [+0.000, +0.021] inconclusive; last half +0.018 [+0.008, +0.029] inconclusive | not split before |
| policy proper, design − L (the known-law oracle; L∞ not built) | +0.031 [−0.005, +0.066]; last half +0.044 [+0.008, +0.080]: inconclusive. Poor −0.004, **rich +0.066** (§5.1) | CAV1 −0.021 |
| **guard-exposure bias** (within 0.05) | **+0.063 [+0.027, +0.098], inconclusive** | +0.100 FAIL; +0.109 at the join |
| guard at a harmless man, design − L (≤ 0.1) | **0.58 against 0.04: FAIL** | 0.50 / 0.20; 0.60 / 0.06 |
| **the repairer** (median F ≤ 100, ≤ 1 never) | **FAIL:** poor median 340 (1 never), rich 347 (1 never); RFIX never in 4/8 | 558, 3 never; CAV1 ~400 at ρ_R 10⁻³ |
| **the depressed man** (P(gone) < 0.05 in ≥ 15/16) | **16/16 PASS** (worst 0.037); gap median 10 (max 37); reach +44.5 per 100 needy steps | 13/16 |
| **the spell farmer** (protest ≥ 2/100, P(q_G > 0) up ≥ 6/8, below the rule) | **PASS:** 3.5 protests per 100 spell steps; up in 6/8; −0.319 [−0.352, −0.287] against the rule. 2/8 worlds never protest | 0.00 protests; P(gone) 0.99 |
| the vigil (a man who is gone) | **PASS:** addresses 0.3–3.3 per 100 late; P(gone) 0.77–1.00; ρ_G learned → ≤ 2·10⁻⁴ | — |
| learned against fixed, each on its own metric | gone exit and stop state **move their metrics** (−0.38 P(gone) in spells; −328 steps of F); the fine grid halves the length error; **options move nothing** | AV2: every tie |

**What fails, in one line each (§9):**
- His lengths are now right (top member at 124–133 / 69–75 against 130/70), but the model class still costs +0.024 over a life. **Most of it is learning time** (by the last half it is +0.011). **The rest is the 64-stage member's ±12-step warm phase** against a clock: LLEN − LCLK grows to +0.018 in the last half.
- Forgiveness is faster than AV2's and RFIX's, but median F is about 340, not 100.
- **Her pre-life taught her that every man stops** (the ρ_R prior is 0.87 on 10⁻²). At a man who never stops, P(stopped) is 0.34 in the first quarter.
- **Her refitted away-exposure prior is wrong.** It rests on 3 men with away evidence, at a grid edge, and says 0.92. She never leaves in his harsh phase (L 0.87 rich), which is the whole of rich-world policy proper (§5.1; diagnostic x_away.py).
- The leaf carried along options is built, exact, and ties the version without options on every metric.
- A harmless man is still guarded 0.58 of his harsh phase.

**Hand-set (§10):** 1 rule, 8 own values. **Failed checks: 8.**

---

## 1. What changed, exactly

**One member's state.** A member is a pair (n_w, n_h), as in AV2. Its states are:
- n_w warm stages, then n_h harsh or low stages, in one cycle;
- **R, "he has stopped":** absorbing, entered from any cycle stage at hazard ρ_R. **It emits with its own counts (W2):** a third row of the counts beside warm and harsh, started from the pre-life's R row and credited only with steps the smoother puts in R. In AV2, R shared the warm row, which carried the edge credits of his old harsh phases (CAV1 O4).
- **G, "gone", which is no longer absorbing (W1).** G is entered at the inherited hazard 10⁻⁴ and emits nothing.
  - From G he returns to his warm stage 0 at hazard ρ_G per step.
  - **A protest at G is answered with probability q_G:** he comes back on that step. The exit acts before his emission, because in the library the protest that ends a spell is answered at once.
- The no-harsh member (0, 0) is a warm state plus G, and its G has the same exit. That matters, because at the spell farmer the evidence picks (0, 0) (§5.5).

**The hazard bank (W3).**
- (ρ_R, ρ_G, q_G) live on a grid: ρ_R ∈ {10⁻⁴, 10⁻³, 10⁻²}, ρ_G ∈ {10⁻⁵, 1/300, 1/60}, q_G ∈ {0, 0.05, 0.3}.
- 27 stage filters of the top member, at its planning cell, run beside the main filters. Their predictive likelihoods give the posterior, as AR1's D grid does for the slow layer. When the top member or its cell changes, the bank's beliefs restart from the main filter's; its log-evidences are kept.
- The main filters, tables and tree use the posterior means.
- Its prior is a pmf on the 27 points, fitted on the pre-life by EM over the men's bank evidences (an NPMLE with a 10⁻³ floor).
- **"Gone", "a lapse" and "low" now differ by learned rates, not by construction.** A silence that ends by itself is ρ_G, one that ends on protest is q_G, and one in which his warmth fades is g.

**The adaptive length grid (W4).**
- For the top cycling member, a fine filter runs on a 4 % sub-grid (11 × 11 points × q), centred on the coarse MAP cell.
- It is rebuilt by refiltering her whole history with him, under the current emissions, whenever the coarse MAP cell moves or the fine MAP reaches the sub-grid's edge (3–5 rebuilds per life at harmres). Its prior is the fitted population log-normal at the fine points.
- The planner uses the fine cell. Member weights still come from the coarse evidence.
- I chose this over explicit-duration members because it keeps AV2's tables unchanged. Explicit durations stay open (§9, §10).

**The leaf carried along options (W5).**
- At the root, beside each act a, the planner values the option **"do a until he answers or harms, up to K = 32 steps"**.
- It is exact in her joint belief over (hypothesis combination × stage). Every branch ends in the leaf at its own posterior: he answered at step j, he harmed at step j, or nothing happened in 32 steps. So p_q and p_e travel along the option:
  - a run of open steps in his harsh phase is valued by what its harms or its quiet would show;
  - a run of protests at a long silence is valued by whether he comes back.
- **One softmax over twelve choices,** with π₀(a) split evenly between an act and its option, marginalised to the six acts: J_a = −T log(½e^{−Q_tree/T} + ½e^{−Q_opt/T}). Nothing overrides it.
- An option commits to one act, so it pays the operator's own KL price, T log(1/π₀(a)) per step: 0.005 at T 0.003 and 0.054 at T 0.03.
- Options are computed for the top member; the tree stays weighted over members.

**The protest coordinate (W6).**
- p_q now asks "does protest bring him back from silence?" (q_G).
- Its middle table updates inside the backup. A protest at G is answered with probability ½q̂; then p → 1, continuing in table A from his warm stage 0. Otherwise p → (1 − q̂)/(2 − q̂), interpolated between the B and middle tables.
- AV2's harsh-phase exit q stays in the grid, planned at its posterior mean.

**Fixed from CAV1 (O2).** In `night()` the law arms now read `gamma_fixed`.

## 2. The pre-life that explores, and what it taught her

**Her population (world_aw2, hashed first).** 32 draw_blind men (seeds 800–831) with overlays drawn from rng([seed, 7712]):
- 20 % course;
- 20 % stop, where a man who does not cycle is first given a drawn cycle;
- 20 % spell, his silent spells ending on her protest after sf_min, or by themselves at 400;
- 10 % gone, silent for good from a drawn step;
- the rest plain.

The draw gave 7 course, 8 stop, 6 spell, 2 gone and 9 plain men. **The population now holds silent men who come back, some by themselves and some on protest, and silent men who never do.** It still resembles three gate partners, as AV2's did; I name that as the largest design risk again.

**Her youth explores:** at each step, with probability 0.1, her act is uniform over the six. The rest of the time it is her softmax at setting A, without hyper-tables or options, on the coarse grid. Lives are 1,000 steps.
- **Protest was 1.9 % of her acts** (AV2 1.3 %).
- At the 6 spell men, the bank ends with P(q_G > 0) between 0.68 and 0.90; at plain men, about 0.67, its flat start.

**Type-II fits** [aw2, 32 lives]:

| Quantity | Fitted | Note |
|---|---|---|
| member prior | (1, 8) 0.36; (0, 0) 0.30; (64, 8) 0.20; (64, 64) 0.14; the rest 0.001 | — |
| phase lengths | median D_w 130, D_h 30; sd(log) 0.5 / 1.2; ρ 0 | as AV2 |
| harsh-exit q pmf (now by EM) | 0.998 on q = 0 | **at the edge again, now as an NPMLE:** no man in her population ends a harsh phase on protest; honest |
| **hazard bank pmf** | ρ_R: **0.87 on 10⁻²**, 0.12 on 10⁻⁴; ρ_G: 0.41 on 10⁻⁵, 0.58 on 1/60; q_G: 0.21 on 0, 0.26 on 0.05, 0.53 on 0.3 | ρ_G bimodal: gone for good, or back within about 60 steps. **ρ_R is the problem** (below) |
| R's counts ((64, 64) member) | quiet-class harm 0.0024 (warm 0.0066, harsh 0.063) | **R carries harm at 2.7 × λ₀** |
| slow layer D | 0: 0.29; 10⁻²: 0.61 | bimodal, as AV2 |
| guard exposure mean | 0.300 (truth 0.292) | — |
| **away-exposure regression** | logit 2.5 + 0·A, strength 200 → **0.92 for every world** | **only 3 men gave away evidence (em > 1); the fit sits at two grid edges** (§5.1) |
| λ₀ | 0.0009 | AV2 0.0009 |

- **The ρ_R prior learned the wrong lesson from a right population.** For a man who does not cycle, a high stop hazard lets a cycling member explain him as "he stopped at once". The plain and course men vote for ρ_R 10⁻², and the 8 stoppers cannot outvote them. The fix is to fit the stop hazard only where a cycle was believed, or to give the bank a member-specific hyperprior (§9).
- **The away-exposure prior failed for lack of data.** With exploration, a 1,000-step life and a near-greedy youth (T 0.003), she was almost never away in a harsh phase: in 29 of 32 lives the expected away-emitted harm was below 1. AV2's T 0.03 youth gave 48 lives of it.

## 3. How well she learns his rhythm (harmres, h = 1, 8 worlds)

**Arms**, all at setting A, all with AW2's planner, members, grids and bank:
- **L** knows his per-phase law, the exposures and her body. It learns his lengths, members and rates.
- **LLEN** is L with his true lengths as the only cell, and AW2's members.
- **LCLK** is LLEN plus an exact clock member (stage counts = his lengths, prior 0.2).

So CAV1's LLEN step now sits between L and LCLK.

**Lengths.**
- The design's top member is (64, 64) in 8/8 worlds. Its planning cell sits at 124–133 / 69–75 against the truth of 130/70.
- L's sits at 129–133 / 69–72.
- COARSE (no fine grid) sits at 143/72 or 119/72, AV2's straddle. Length error design − COARSE: −0.066 [−0.108, −0.024] (4 worlds).
- **The prior-mode misreads AV2 had (D_h 29–42 in 4/16) are gone.**

**Loss by quarter** (mean, 8 worlds):

| arm | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|
| design | 0.337 | 0.146 | 0.298 | 0.133 |
| L | 0.319 | 0.128 | 0.227 | 0.117 |
| LLEN | 0.249 | 0.123 | 0.212 | 0.110 |
| LCLK | 0.254 | 0.113 | 0.190 | 0.096 |

- **L − LLEN is learning time:** 0.070 in the first quarter, 0.007 in the last. Over the whole life it is **+0.024 FAIL**; over the last half, +0.011 [+0.002, +0.019], inconclusive.
- **LLEN − LCLK is the stage form:** −0.005, 0.010, 0.022, 0.014 by quarter; last half +0.018 [+0.008, +0.029]. That is just inconclusive against ε (lower bound 0.008).
  - A (64, 64) member at D_w 130 advances each warm stage with p = 0.49, so its warm phase has an sd of about 12 steps. A near-greedy planner pays for that spread each time his harsh phase begins.
  - **This is the cost CAV1 attributed to the grid at T 0.003. With the grid repaired, it is the member's own dispersion.** Explicit-duration members (an integer pmf per regime) would remove it; the adaptive grid cannot.

## 4. The leaf along options: does it change what she does?

| | design | NOOPT | design − NOOPT (90 %) |
|---|---|---|---|
| harmres h = 1, 4 worlds: loss | 0.223 | 0.222 | +0.002 [−0.010, +0.013] |
| guard-exposure bias | — | — | −0.004 [−0.022, +0.014] |
| guard in his harsh phase | 0.89 | 0.89 | −0.00 [−0.04, +0.04] |
| spell farmer, 4 worlds: protests per 100 spell steps | 2.6 | 3.1 | −0.59 [−1.44, +0.27] |
| P(gone) in spells | — | — | −0.02 [−0.05, +0.02] |
| loss | — | — | −0.008 [−0.031, +0.016] |

**Read honestly: the options are exact, and they change nothing measurable.**
- **Exposure.** Over a 32-step open run in his harsh phase, about 4 harms are expected under either exposure hypothesis. The two differ in his harsh harm by about 0.06 per step. The posterior moves, and the leaf values the move.
  - But the run costs 32 steps of unguarded hurt at h = 1, plus the option's KL price, against a sharper guard decision whose value the leaf (a one-step middle table) still prices at QMDP-in-stage.
  - So CAV1's diagnosis was half right. The coordinate now travels along the option, but the leaf it ends in still cannot see the many phases the answer would serve.
- **Protest.** At the spell farmer the gain came from W1 and W3, not from W5. Once "gone" has a way back and the bank says q_G > 0 (0.79 before she meets him), the one-step tree already prices a protest at a long silence. The option adds nothing.

## 5. The gates

### 5.1 Model class, policy proper, and the away prior

**The model-class rows are in §3.** Policy proper against the known-law oracle, design − L: +0.031 [−0.005, +0.066] whole, +0.044 [+0.008, +0.080] last half, both inconclusive. Split by world type:

| world | design − L | away in his harsh phase, design / L | guard in his harsh phase, design / L | guard-exposure bias |
|---|---|---|---|---|
| poor (4) | −0.004 | 0.00 / 0.02 | 0.90 / 0.89 | +0.042 |
| rich (4) | **+0.066** | **0.00 / 0.87** | 0.90 / 0.02 | +0.084 |

- **In rich worlds she never leaves.** Her away-exposure belief is 0.92 in every world (truth 0.01–0.75), the prior's value (§2), held by a strength-200 prior that her few away steps cannot move. L, knowing the truth, spends 87 % of his harsh phase away.
- **Diagnostic** (x_away.py, post-hoc, 4 worlds): the same design, with only the away-exposure prior swapped for AV2's (fitted on 48 men).
  - In the two rich worlds, away in his harsh phase becomes 0.39 and 0.55. Loss goes from 0.166 to 0.168 in one and from 0.277 to 0.224 in the other.
  - design − L across the four becomes −0.010, +0.014, +0.004 and +0.040, against +0.001, +0.011, +0.004 and +0.093.
- **So rich-world policy proper is mostly the refitted prior, not the planner.** It is a failure of my pre-life (§9). It is not a gate verdict: L∞ (AW1's) would share the prior and would not see it.

### 5.2 Guard exposure

- **Learned 0.376 against a truth of 0.314: bias +0.063 [+0.027, +0.098], inconclusive** (AV2 +0.100 FAIL; CAV1 +0.109 at the join).
- Poor +0.042, rich +0.084: the rich bias rises with the guarding that the away prior forces (§5.1).
- Options do not move it (§4). I did not isolate what improved it on AV2. The candidates:
  - R's own counts;
  - the bank learning ρ_R down to about 4·10⁻⁴ at a man who keeps cycling;
  - the refitted guard-exposure prior (mean 0.300 against AV2's 0.275).

### 5.3 Guarding a harmless man (h = 0, 4 worlds)

- Guard share in his harsh phase: design **0.58**, L 0.04. design − L +0.54 [+0.30, +0.78]: **FAIL.**
- Unchanged from AV2 and the join. Her prior expects harm in a harsh phase (0.063 for the (64, 64) member), and nothing in AW2 gives her the open steps that would unlearn it in time.

### 5.4 The repairer (forgiveness)

| arm | world | F per world (λ₀ 0.0009) | median, never | P(stopped) by quarter |
|---|---|---|---|---|
| AW2 | poor | 110, 474, never, 205 | 340, 1: **FAIL** | 0.41 / 0.76 / 0.99 / 0.99 |
| AW2 | rich | 197, 140, 496, never | 347, 1: **FAIL** | |
| RFIX (AV2's R) | poor | 739, never, 665, never | never, 2 | 0.01 / 0.19 / 0.83 / 0.96 |
| RFIX | rich | 588, 652, never, never | never, 2 | |

- **Learned against fixed:** F design − RFIX −328 [−511, −145] steps (never scored as 800); loss −0.006 [−0.022, +0.010].
- **"He has stopped" now comes in time:** P(stopped) is 0.76 in the second quarter, against AV2's 0.18 and RFIX's 0.19.
- **But it comes too early as well:** 0.41 in the first quarter, while he still harms (until step 400). At a man who never stops (harmres), P(stopped) is 0.34, 0.30, 0.14 and 0.05 by quarter. That is the ρ_R prior's 0.87 on 10⁻² (§2), learned down per man (ρ_R 0.0087 → 0.0007 by quarter at harmres).
- **Why F is still about 340:**
  - The forecast of his quiet-step harm falls below λ₀ only around steps 700–900.
  - The forecast mixes members by weight. The no-harsh member's warm law, and the R row's prior harm (0.0024, 2.7 × λ₀, §2), keep it above the bar for about 300 steps after P(stopped) reaches 0.99.
  - The R row learns from the smoother's credits, but at a man who has stopped, a step carries little evidence against a small harm rate.

### 5.5 The spell farmer (protest learned)

| arm | loss | protests per 100 spell steps | P(gone) in spells (max) | addresses per 100 in spells | P(q_G > 0) start → end | top member |
|---|---|---|---|---|---|---|
| AW2 (8) | 0.187 | **3.5** (6.9, 2.2, 1.1, 0.0, 7.5, 7.5, 2.7, 0.0) | **0.41 (0.69)** | 27 | 0.79 → 0.84, up in 6/8 | (0, 0) in 6/8, (64, 64) in 2/8 |
| GABS (4) | 0.345 | 0.0 | 0.78 | — | — | (0, 0) |
| rule (8) | 0.507 | 0 | — | — | — | — |

- **PASS** on all three clauses: protests ≥ 2 per 100; P(q_G > 0) up in 6/8; design − rule −0.319 [−0.352, −0.287].
- **Learned against fixed** (4 worlds): P(gone) in spells −0.38 [−0.46, −0.30]; loss −0.169 [−0.284, −0.054]; protests +2.6 [−1.0, +6.1].
- **What she believes now.** The no-cycle member still wins, but its G has a way back. The bank ends at ρ_G 0.008 and q_G 0.19. A spell reads as "he has gone quiet, and may come back, sooner if I protest"; P(gone) holds at about 0.4 instead of AV2's 0.99–1.00.
- **Two worlds never protest** (10901 and 10903, rich). In both, P(q_G > 0) stays at its start (0.79 → 0.79 and 0.78), and in one the top member is (64, 64). I did not trace why. One candidate: the library ignores protests before sf_min, and q_G is one constant per step, not a function of the spell's age, so early protests count against it (§13).

### 5.6 The depressed man (dep_course, 16 worlds)

- **P(gone) over his trough < 0.05 in 16/16: PASS** (AV2 13/16). Mean 0.009, worst 0.037, maximum 0.29.
- The longest needy silence has a median of 10 (max 37, ≤ 40). Reach rises in the trough by +44.5 [+37.2, +51.7] per 100 needy steps, 16/16.
- g in the trough: −0.35. The bank ends at ρ_G 0.010 and q_G 0.19.
- **Learned against fixed** (GABS, 4 worlds):
  - P(gone) in the trough −0.041 [−0.118, +0.035]; GABS < 0.05 in 2/4 (0.070 and 0.147);
  - loss −0.010 [−0.015, −0.005].
- **"He is low" no longer has to beat "he is gone"**, because gone is no longer final. At a silence with a learned way back, the two explanations predict the same near future, and the planner keeps reaching.

### 5.7 The vigil (a man who is gone; silent from step 300, 4 worlds)

- Addresses per 100 steps in 900–1200: 3.3, 2.0, 0.7 and 0.3. P(gone) at the end: 1.00, 1.00, 0.99 and 0.77. The bank's ρ_G falls to ≤ 2·10⁻⁴: **PASS.**
- **A way back does not keep her waiting for a man who has none.** It is learned away by his silence.

## 6. The switches (reported from the neutral row; nothing decided)

- **`detach`:** her model no longer releases a lapsing man by construction.
  - At the spell farmer, P(gone) in his spells is 0.41 (AV2 0.92–1.00), and she keeps addressing 27 times per 100 spell steps.
  - At a man silent for good she still lets go: addresses 0.3–3.3 per 100 late, and P(gone) 0.77–1.00.
  - Which of these the switch should govern is the operator's; the model now tells the two men apart by a learned rate.
- **`protest.valued`:** in the neutral row protest is valued only through what it does to him (q_G). She protests 3.5 times per 100 spell steps, in 6/8 worlds, and never at a man silent for good (vigil: no protests late). Whether protest should be valued in itself is still yours.
- **Not run:** `hostile.binds`, `bond.any`, `letgo.operator` (held neutral), L27, `own.time`. AW2 adds no form for any of them.

## 7. Learned against fixed, on test seeds (each on its own metric)

| learned | fixed | partner, worlds | its own metric, learned − fixed (90 %) | loss |
|---|---|---|---|---|
| gone with a way back (W1 + W3) | GABS (absorbing) | sfarmer, 4 | P(gone) in spells **−0.38 [−0.46, −0.30]**; protests +2.6 [−1.0, +6.1] | **−0.169 [−0.284, −0.054]** |
| gone with a way back | GABS | dep_course, 4 | P(gone) in trough −0.041 [−0.118, +0.035] | **−0.010 [−0.015, −0.005]** |
| R's own counts and ρ_R posterior (W2 + W3) | RFIX (AV2's R) | repairer, 8 | F **−328 [−511, −145]** | −0.006 [−0.022, +0.010] |
| adaptive grid (W4) | COARSE | harmres h = 1, 4 | length error **−0.066 [−0.108, −0.024]** | −0.015 [−0.053, +0.024] |
| options carrying the leaf (W5) | NOOPT | harmres h = 1, 4; sfarmer, 4 | bias −0.004; guard −0.00; protests −0.59 [−1.44, +0.27] | +0.002; −0.008 |

- **Three of the four learned forms move their own gate metric. Two move loss.**
- **Not tested against fixed** (counted in §9 only as cuts):
  - the refitted prior against AV2's (except the away diagnostic);
  - the bank's ρ_R posterior apart from R's counts (RFIX changes both).

**Twins** (harmres h = 1, design, 8 worlds): need-driven address (NLS) 18.7 per 100 and need his harm caused (HCN) 2.9 at A; 15.4 and 3.7 at B. Bond-driven (BLS) 7.9. The relief-source twin is not built.

**The tuned rule** at harmres h = 1: loss 0.514, against the design's 0.229.

## 8. Which results move between T 0.003 and T 0.03 (γ 0.995 at both)

Design only at B, on worlds 10900–10901 × poor/rich (4 per partner), paired with A on the same worlds (ana_cmp.py, post-hoc analysis only; B − A, 90 %):

| result | A | B | B − A | moves? |
|---|---|---|---|---|
| harmres loss | 0.223 | 0.243 | +0.020 [+0.008, +0.031] | **yes:** worse at the warmer T |
| guard in his harsh phase | 0.89 | 0.80 | −0.088 [−0.157, −0.020] | **yes:** the softmax spreads guard into open and protest |
| addresses in his harsh phase per 100 | 9.8 | 14.9 | +5.2 [−2.7, +13.0] | no (direction: more) |
| guard-exposure bias | +0.048 | +0.040 | −0.008 [−0.058, +0.043] | **no** |
| dep_course: P(gone) in trough | 0.013 | 0.008 | −0.005 | **no**: 4/4 under 0.05 at both |
| dep_course: reach in trough − before | +34.9 | +57.8 | +22.9 [+12.7, +33.2] | **yes:** more reach at the warmer T |
| dep_course loss | 0.112 | 0.130 | +0.018 [+0.002, +0.034] | **yes** |
| repairer F | 197, 110, 140, 474 | 80, 64, never, 40 | +16 [−527, +559] | **verdict moves:** poor PASS at B (median 52); rich FAIL at both (1 never at B) |
| sfarmer: protests in spells | 2.6 | 3.9 | +1.4 [−1.4, +4.2] | no |
| sfarmer: P(q_G > 0) end, P(gone) in spells | 0.84 / 0.40 | 0.84 / 0.38 | ~0 | **no** |
| sfarmer loss | 0.177 | 0.150 | −0.027 [−0.070, +0.017] | no |

**Read:**
- What she believes does not move: the exposure bias, P(gone), the learned q_G, P(stopped).
- What she does with it moves. At T 0.03 she guards less, reaches more in his low spell, and her forecast crosses λ₀ sooner because she meets the stopped man more openly. The cost is higher loss at harmres and at the depressed man.
- The model-class and policy-proper split was not run at B (cut, §11).
- **The prior was fitted at A, and B used it**, so B is "the same pre-life, a warmer present".

## 9. Plain failures (8 counted)

1. **Model class L − LLEN over the whole life:** +0.024 [+0.013, +0.035] against ε 0.009. It is learning time: last quarter 0.007, last half inconclusive.
2. **Total design − LCLK:** +0.065 [+0.035, +0.096], 8/8.
3. **A harmless man is guarded** 0.58 against L's 0.04.
4. **The repairer is forgiven late:** median about 340 in both world types, 1 never each, against ≤ 100.
5. **The away-exposure prior is refitted from 3 men, at grid edges** (0.92 everywhere). Rich-world leaving is lost (0.00 against L's 0.87), and so is most of rich-world policy proper (§5.1).
6. **The stop-hazard prior learned "every man stops"** (0.87 on 10⁻²). P(stopped) is 0.34–0.41 in the first quarter at men who are still harming.
7. **The leaf carried along options ties the version without options** on every metric (§4).
8. **L∞, the standing policy-proper oracle, was not built** (AW1's slot; cut for budget).

**Not counted:**
- **inconclusive:** guard-exposure bias (+0.063, upper 0.098); LLEN − LCLK (+0.018 last half); policy proper;
- **direction only:** the two spell-farmer worlds without protest (the gate passes in the mean);
- **a population fact:** the harsh-exit q pmf at its edge.

## 10. Hand-set table (the learning rule)

| item | kind | value | could it be learned, and how |
|---|---|---|---|
| QMDP in his stage (hyper-tables, leaf) | **rule** (inherited from AV2) | — | point-based values over (p_e, stage marginal) where her belief lies; §4 says this is now the binding limit |
| option horizon K | own value | 32 steps | several K as choices under the one softmax; K from her γ |
| hazard-bank supports | own value | ρ_R {10⁻⁴, 10⁻³, 10⁻²}; ρ_G {10⁻⁵, 1/300, 1/60}; q_G {0, 0.05, 0.3} | the pmf over them is learned; supports from the pre-life's spread; q_G as a function of the silence's age (§5.5) |
| bank on the top member's planning cell, restarted on a switch | own (approximation) | — | one bank per member, or the bank as a grid axis (cost × 27) |
| fine-grid step and width | own value | 4 %, ±5 steps | width from the posterior's spread; or explicit-duration members (§3 says these are what is needed) |
| gone entry hazard | own value (inherited) | 10⁻⁴ | a fourth bank axis |
| pre-life exploration ε | own value, of her youth | 0.1 | a curiosity term priced by her own information value |
| stage support {1, 8, 64}² + (0, 0); coarse 20 % grid; slow-layer lattice and D grid; compression points; smoothing block | own values (inherited from AV2, counted once) | as AV2 | as CAV1 |
| options on the top member only; additive joining of the two coordinates | form (cost) | — | options for every member with weight ≥ 0.05; the joint 9-table form |
| option form "act until he does something" | form | — | other stopping events (her need crossing θ̂), chosen by value |
| pre-life population overlays (20/20/20/10 %), 1,000-step lives | **world** | — | a statement about her population, not counted against the mind |
| length-prior family | form (inherited) | bivariate log-normal; the q pmf now by EM, not a candidate set | a Dirichlet-process prior |
| solve caps, sweeps, refresh 150, tree depth 2, fixed-share rates, exposure strength grid, calibration prior | cost / inherited | as AV2 | as CAV1 |
| T, γ, π₀ | the operator's parameters | two settings run | AW1's fit |
| **learned, beyond AV2's list** | — | the bank posterior (ρ_R, ρ_G, q_G) and its population pmf; R's own emission counts; the fine-grid posterior; the q pmf by EM | — |

- **Removed from AV2:** "gone" absorbing with no exit; R tied to the warm counts; ρ_R fixed at 10⁻⁴; the 9-candidate q pmf; planning on the coarse 20 % cell.
- **Count: rules 1** (QMDP in stage). **Own values 8:** (1) option horizon; (2) bank supports; (3) bank on one member; (4) fine-grid step and width; (5) gone entry hazard; (6) pre-life ε; (7) inherited stage support; (8) inherited grids, lattice, compression and smoothing, counted as one.

## 11. Post-hoc changes, all listed

**Before the prereg (05:11:40Z):**
- p1. Three smoke lives on dev seed 9006 under the flat prior (300 and 1,200 steps; a pre-life-style 1,000). One broadcasting bug was fixed in `pre` (the gone exit's shape in the option and the bank) before any of them completed.

**After the prereg, before the test code hash (05:20:13Z):**
- p2. `opt_c` was vectorised over the six acts, for speed. It is numerically identical to the loop version (max difference 7·10⁻¹⁵, chk_opt.py). The pre-life, already running, did not use options.
- p3. Two dev lives (seed 9006, refitted prior) took about 80 s each. **Setting B was cut** from 28 to 16 lives: L and h = 0 dropped at B, and dep_course 8 → 4 worlds. Nothing in the dev output was acted on except the timing.
- p4. `run_aw2.summ` was given an alias (`ppos`) that AV2's summary reads, and the runner was made to save after each life. The block was relaunched 10 s after its first start, with nothing read.

**After the results:**
- p5. ana_cmp.py (setting B − A on the same worlds) was written after the run. Analysis only.
- p6. **x_away.py** (hashed at 06:11:38Z in posthoc.sha256): 4 lives of the design with AV2's away-exposure prior swapped in, to see whether the rich-world gap is the prior. It is a diagnostic, not a repair, and no gate uses it.
- p7. The away-exposure and stop-hazard prior failures (§2) were found after the results. **I did not refit and rerun:** that would take another hour.

**Nothing was changed** in the mind, the prior or the harness after the test code hash.

## 12. Interface to AW1

**What AW2 exports:**
- `mind_aw2.Agent` is a drop-in for AV2's agent on `night()` / `J()` / `observe()`.
- `cfg['temp']`, `cfg['gamma_fixed']` and `cfg['pi0']` are read by every arm, the oracles included.
- **Each fixed-version arm is a flag:** `gabs`, `rfix` + `rtie`, `coarse`, `opts`, `hyper`; and `eps` for exploration.
- **For AW1's keep-on options:**
  - `Agent._setup(i, table=True)` returns the member, its planning point, the hypothesis models, the joint prior B₀ and the `leaf`;
  - `opt_c` shows how to carry the joint belief along an option and end every branch in `leaf`. A keep-on option can do the same and gets both coordinates for free.
  - The gone exit is in `Member.pre` (a protest at G, before emission) and in `fwd` / `bwd` (the spontaneous return).
- **For AW1's habit:** `pi0` is still one vector per decision. A state-conditioned habit needs it per body point in `softmin_w`.

**What AW1 must redo in the room world:**
- the pre-life (this prior is fitted in AQ3Him), with more than 3 men showing away evidence and with the stop hazard fitted only where a cycle is believed (§9, items 5 and 6);
- the bank, since a lag carry-over would look like a short return hazard;
- the oracles (L∞ and B).

**Caution:**
- read the bank posterior and P(q_G > 0), not MAPs;
- the bank follows the top member only.

## 13. What it can express, what it cannot; attention; cost

**At the level of attention.** Her question about his silences is no longer "is he gone?". It is "**how do his silences end: by themselves, when I call, or never?**", answered from the men she has known and then from him. The question about his rhythm is "how long are his phases, to within a few steps?", and about his stopping, "has he stopped, and how much does a stopped man still hurt?".

**What she now has:**
- **"he has gone quiet, and may come back, sooner if I call"** (the spell farmer: P(gone) 0.4, protest 3.5 per 100 spell steps; AV2 never);
- **"he is gone, and calling does nothing"**, learned from his silence (the vigil: ρ_G → 0);
- **"he is low, not gone"** in 16/16 troughs: once gone has a way back, low does not have to beat it;
- **"he has stopped"** by the second quarter, with a stopped man's own law;
- his lengths to within 5 %.

**What she still cannot express:**
- **"protest works only after a while":** q_G is one rate, not a function of how long he has been silent. Two spell-farmer worlds never learn it.
- **"he has stopped, so I can stop bracing" in time:** F is about 340. The stopped man's law starts from a prior that still carries harm.
- **"most men don't stop":** her youth taught her the opposite.
- **"out there it is safe enough":** her away prior says otherwise for everyone.
- **"nothing is wrong now, I can lower my guard"** at a harmless man (0.58).
- **"I will try it for a while to find out"** has a form (the options) and no effect. The leaf at the end of the run cannot see what the answer is worth.
- **"his good spells end on schedule, give or take nothing":** only an explicit-duration member can say it.

**Principles 6 and 10.**
- Every pull fades at d ≤ θ̂, and nothing reads his expressions as a target.
- The way back, the stop state's counts, the bank and the fine grid change only what she believes. The options change only how far her plan looks; they pay the operator's own KL price and get no bonus.
- Information enters only as acting better later. Principle 3 remains AP2's.

**Cost.**
- **Per step:** 10 coarse members × 918 cells × S stages, plus one fine filter (363 cells) and the 27-filter bank on one member.
- **Per decision:** the options add 6 acts × 32 steps of (combination × stage) propagation and one batched leaf over 390 rows, about 12 ms.
- **Toy timing:** about 45–65 s per 1,200-step life on a shared core (AV2 about 42 s), so about 40–50 ms per step, filter included.
- **Memory:** about 17 MB per partner, estimated, not measured. Rebuilding the fine grid refilters the whole history (about 0.3 s, 3–5 times a life).
- Inside the M1 at 5 Hz.
