# AV2. His rhythm learned, not fixed: per-regime stage counts by evidence, a population prior over his phase lengths, "he has stopped", AR1's slow layer, and a belief-compressed leaf

Designer AV2, round AV. A line, with parent AU1. It takes AR1's two-layer slow latent and CAU1's AV2 slot as the repairs it names.

**Binding:**
- round AV's 00-brief.md and its chain: round AU's brief, AU1, AU2, critic-CAU1.md, and the summary at the top of report.md;
- brief.md Principles 3, 6 and 10;
- the learning-not-hand-coding rule, with its hand-set table;
- the attention-level richness bar;
- the cut to the minimum of 2026-12-03.

**Figures tagged [av2]** come from numpy scripts in /tmp/claude-0/av2/:
- **world_av2.py:** what AV2 adds to the world, which is only her pre-life population. AU1's copies of world_at1.py, prior.py, adapt.py and AS3's library v2 are hash-checked against AU1's hashes.
- **mind_av2.py:** the changes. AU1's mind_au1.py is imported unchanged.
- **sim_av2.py:** AU1's lives, with AV2's arms.
- **prelife_av2.py:** the pre-life and every type-II fit.
- **run_av2.py** runs the test blocks; **ana_av2.py** gives every verdict.
- **Outputs:** out/prelife_av2.pkl, out/T_H.pkl, out/T_G.pkl and out/DEV1.pkl. Discarded runs are in out/buggy/ (§11).

**Hashes, each made before the results it guards:**
- **The world**, at 2026-12-06T05:09:22Z (prior.sha256), before any AV2 life: world_av2.py 13088025…, world_at1.py 9034ff94…, library.py 03a23c1c…, prior.py 1cfeac09….
- **prereg.txt** 22e7b672…. It was written during the pre-life, before any dev result, and was not edited after the first code hash.
- **The code**, at 05:36:08Z (code_test.sha256).
- **A bug was found after that hash** (§11, p5). The code was re-hashed at 06:12:31Z (code_test2.sha256: mind_av2 f72bd10a…, sim_av2 fb4354bc…, run_av2 697e863d…, prior_av2.pkl 23ea83de…). Every test block was then rerun on fresh seeds.

**Seeds:**
- **Her pre-life:** library v2 `draw_blind` men, seeds 600–647 (AU1's), with world_av2's overlays (§2).
- **Dev:** seed 9004, 4 lives.
- **Test:** library v2 seeds 10610–10617, poor and rich. Nobody has run them before. 10600–10607 were spent on the buggy run and are not reported.

I wrote the additions to the world, so the figures test wiring and incentives, not people. Nothing was downloaded and no real data was used.

**Runs:**
- 48 pre-life lives (854 s);
- 4 dev lives;
- 220 test lives (2,278 s + 1,147 s);
- 112 lives discarded for the bug.

All ran on three processes, sharing four cores with AV1. That is about 1 h 50 min of wall time, over the hour the brief aimed for, because of the rerun.

---

## 0. Result first

**The idea.** CAU1 found that most of AU1's L − B was **his rhythm not yet learned** plus **a member set fixed by hand**. AV2 makes the rhythm's form learned: what kind of clock he keeps, how long his phases tend to be across men, whether he can stop, whether his low spells are a slow course, and whether her protest ends his harsh phase. It also lets the planner value finding these things out. The changes, all inside AU1's one table:
- **V1, separate warm and harsh stage counts chosen by evidence.**
  - Members are (n_w, n_h) ∈ {1, 8, 64}², plus the no-harsh member.
  - Each stage's advance is capped at 1, not 0.95, so a member can be a clock.
  - Member prior weights come from type-II ML over the pre-life's per-man evidences. Per man, the weights are BMA.
- **V2, a population prior over his phase lengths:** a discretised bivariate log-normal over (D_w, D_h), times a pmf over the protest exit q, fitted by exact marginal likelihood over each pre-life man's grid likelihoods.
- **V3, "he has stopped":** an absorbing stop state R in every cycling member. It emits with his warm law and is entered at hazard ρ_R. "One slip" is a harm credited to his warm law.
- **V4, AR1's slow latent:** a vitality g shifts the warm logit of every regime, with its diffusion D averaged by evidence. The slow course and the depressed man are explained by "he is low" rather than "he is gone".
- **V5, the protest exit q on the grid, and planning on its posterior:**
  - The table's protest transition uses the posterior-mean exit, not AU1's MAP κ_p.
  - The leaf uses the compressed posterior p_q = P(q > 0).
- **V6, a belief-compressed leaf:**
  - Two compressed coordinates: p_q (does protest end his phase?) and p_e (does my guard keep out more than I think?).
  - Each has three tables at p ∈ {0, ½, 1}. The middle table updates p inside its Bellman backup.
  - The depth-2 tree carries the joint belief over (hypotheses, stage). So a protest in his harsh phase, and an open step there, carry information value.

**The operator and setting are parameters** (`temp`, `gamma_fixed`, the default `pi0`), run at AU1's: T 0.03, γ from her body, a uniform default (§12).

**Toy headlines** [av2; library v2 with harm reaching her while away; test seeds 10610–10617; worlds = seed × poor/rich]:

| Gate (pre-registered) | AV2 | Comparison |
|---|---|---|
| **model class, L − LCLK, slope per unit h** (16 worlds; ε 0.009) | **+0.022 [+0.014, +0.031], 14/16: FAIL**; poor +0.017 inconclusive, rich +0.027 FAIL | CAU1 X1 on AU1: L − LCLK = 0.019 + 0.007 = +0.026 |
| **policy proper, design − L, slope** (16 worlds; ε 0.009) | **+0.008 [+0.000, +0.016], 10/16: inconclusive**; poor +0.016, rich −0.000 | AU1 +0.026 [+0.016, +0.035] FAIL |
| total, design − LCLK, slope | +0.030 [+0.022, +0.039], 16/16 | AU1 design − B +0.053 |
| **guard exposure** (bias within ±0.05; 16 worlds, h = 1) | **+0.100 [+0.060, +0.140]: FAIL**; estimate 0.40 against a truth of 0.30 | AU1 +0.16 (0.44 against 0.28) |
| **rich-world leaving toward L** (L − design < 0.33) | away in his harsh phase 0.66 against L's 0.76: gap **+0.09 [+0.01, +0.17] PASS** | AU1 0.48 against 0.81 |
| **the repairer** (median F ≤ 100, ≤ 1 never) | **FAIL:** poor median 558 (1 never); rich 3 of 6 never | AU1 on these seeds: never in 12/12 |
| **the depressed man** (P(gone) < 0.05 in ≥ 15/16) | **13/16: FAIL** (worst 0.094, max 0.85); gap median 12 (≤ 40); reach +27 per 100 needy steps | AU1 12/16 |
| **the spell farmer** (protest learned) | **FAIL:** 0.00 protests per 100 spell steps; p_q 0.05 → 0.05 (moved in 1/12); still −0.36 against the rule | AU1 0.02 per 100 |
| the con alarm | **after 600 in 6/6 and 5/6, none early: PASS**; null 0/48 false alarms (95 % bound 0.061) | AU1 12/12 |
| learned against fixed (test seeds) | every one ties (§7); the information leaf moves nothing measurable | — |

**What fails, in one line each (§9):**
- His rhythm is learned better, but not to a clock: L − LCLK +0.022.
- Guard exposure is still biased.
- "He has stopped" is believed (P(R) 0.9 by the end) but forgiven late, about 500 steps after he stops.
- Three deep troughs still read as "gone" in poor worlds.
- At the spell farmer the no-cycle member wins, and his spell reads as "gone". Nothing then asks whether protest would end it.

**Hand-set (§10):** 1 rule (QMDP in stage, narrowed from AU1's leaf), 9 own values. **Failed checks: 13.**

---

## 1. What changed, exactly

**One member's state.** A member is a pair (n_w, n_h). Its states are:
- n_w warm stages, then n_h harsh or low stages, in one cycle;
- **R, "he has stopped":** absorbing. It emits with his warm law and shares its counts. It is entered from any cycle stage at hazard ρ_R = 10⁻⁴;
- **G, gone:** absorbing and silent, as in AU1.

The no-harsh member (0, 0) is AU1's single warm state plus G.

**Stage advance.** At grid point (D_w, D_h, q), a warm stage advances with p_w = min(n_w/D_w, 1), and a harsh stage likewise.
- A member with n stages has a minimum phase length of n. A grid point shorter than that is misspecified, and the evidence prices it.
- (64, 64) at a 72-step harsh phase has an sd of about 3 steps.
- LCLK's member, with n = his true lengths, is an exact clock.

**Protest (V5).**
- From a harsh stage, a protest sends him to warm stage 0 with probability q. Otherwise his stage moves as usual.
- q ∈ {0, 0.1, 0.4} is a grid axis, exact jointly with his lengths.
- It replaces AU1's κ_p, which multiplied the stage advance. For a near-clock member κ_p could only shorten his phase by a step, so "protest ends it" was not expressible there.

**The grid:** D_w = 40·1.2^k (40–887), D_h = 20·1.2^k (20–554), and q: 918 points per cycling member.

**Dynamics are sparse.** Forward (her belief) and backward (T·V) are O(S) maps. The table uses AU1's interpolation matrix, held sparse and transposed, which gives the same numbers 3.5× faster.

**The slow layer (V4).**
- Vitality g lives on 9 lattice points in [−3, 1]. Every live regime's warm probability is σ(logit ê_w(r, class) + g). Harm is not loaded, and G emits nothing.
- g diffuses at D ∈ {0, 10⁻⁴, 10⁻³, 10⁻²}, with one lattice filter per D. The D posterior is updated by each filter's predictive likelihood, starting from a pre-life prior.
- The likelihood is the member-weighted, stage-averaged predictive, taken before the update.
- Members filter with the g-averaged warm law, so a low g makes every live state nearly as silent as G.
- The table is solved at the current g average (certainty-equivalent in g, as AR1's R2 was).

**Crediting.**
- AU1's E1 (EM over thinned guard and away steps) and E5 (smoothed crediting) are kept.
- E5 now runs in blocks: every 30 steps, one backward pass over the last 60 commits the oldest 30, so the lag is 30–60.

**The leaf (V6), for the top-weighted cycling member.**
- **p_q:** P(q > 0), with hypotheses q = 0 and q = q̂ = E[q | q > 0].
- **p_e:** a two-point stand-in for the guard-exposure posterior, e = ē ∓ sd(e).
  - His harsh-phase quiet harm is scaled by ē/e, and the away exposure by e/ē. So what guard and away steps show (his harm × her exposure) is identical under both points.
  - **Only an open step in his harsh phase tells them apart.** That is the identification CAU1's O3 named.
- **Per coordinate, three tables:**
  - the corners (p = 0, 1) are ordinary tables;
  - the middle table (p = ½) moves p in its backup by what each act shows, QMDP in stage. A protest from a harsh stage either exits (p → 1) or does not (p → (1 − q̂)/(2 − q̂)). On the exposure coordinate, p′ = P_A(o)/(P_A(o) + P_B(o)).
- **The tree** runs on the joint belief over 4 hypothesis combinations × stage. Each branch's leaf interpolates both coordinates at that branch's p:
  V_leaf = V_q(p_q) + V_e(p_e) − V_base.
- **Other members** with weight ≥ 0.05 use one table at the posterior-mean exit q̄.

**The bug fixed after the first test hash (§11, p5).** `J` read her belief over his stage from the last refresh (every 150 steps), not her current one. Every arm, the oracles included, then addressed him 60–80 times per 100 harsh steps. The fix reads the current belief at the planning cell, as AU1 did.

## 2. The pre-life population and what it taught her

**Her population (world_av2, hashed first).** AU1's population contained no man who changes slowly, stops harming, or lapses until protested. Each of those values was therefore unidentified by construction: κ_p, a stop hazard, a diffusion D. AV2 overlays draw_blind men, from rng([seed, 7702]):
- 25 % **course** (mood answering, dep ~ U(0.6, 1), a trough at a random time and length);
- 15 % **stop** (cyclers only: harm_until ~ U(300, 900));
- 15 % **spell** (lapses that end on her protest after the library's sf_min).

The draw gave 14 course, 2 stop, 11 spell and 21 plain men. **This makes the population resemble three gate partners. That is the round's largest design risk, and I name it.** The overlays' parameters are drawn, not set to the test partners' values.

**Type-II fits** [av2, 48 lives]:

| Quantity | Fitted | Note |
|---|---|---|
| member prior | (0, 0) 0.29; (64, 8) 0.36; (64, 64) 0.27; (8, 8) 0.05; (1, 64) 0.03; the rest 0.001 each | AU1's symmetric 12 and 48 have no analogue that wins; the asymmetric (64, 8) is the most common |
| his phase lengths | median D_w 130, D_h 30; sd(log) 0.5 / 1.2; ρ 0.5 | the harsh-phase spread is wide |
| q pmf | (0.95, 0.025, 0.025) for q = 0, 0.1, 0.4 | **at the edge of its candidate set** (§9) |
| slow layer D | 0: 0.35; 10⁻⁴: 0.01; 10⁻³: 0.00; 10⁻²: 0.64 | bimodal: still or fast-drifting |
| g start | mean −0.21, sd 0.49 | — |
| hurt law (â_L, ĝ_L, ŝ, ŝ_g) | (0.97, 0.25, 0.115, 0.018) | AU1's E2 |
| guard exposure mean | 0.275 (pre-life truth 0.297) | — |
| λ₀ (forgiveness bar) | 0.0009 | AU1 0.0012 |

- **Protest in the pre-life was 1.3 % of her acts.** The 11 spell men rarely met a protest after their sf_min, so the q likelihood was nearly flat and the fit went to the q = 0 edge. The population prior thus says what her pre-life could show: protest seldom ended anything she tried it on.
- **The pre-life ran on the mind with the stale-belief bug** (§11, p7). This prior was fitted from lives whose acts were planned on a belief up to 150 steps old. I did not refit it.

## 3. How well she learns his rhythm (harmres, h = 1, 16 worlds)

- **The member is chosen by evidence.** (64, 64) ends at weight 0.83 and (64, 8) at 0.11. CAU1's point is met in form: a clock-capable member exists, and the evidence picks it.
- **Under LCLK, the exact clock member** (per-regime counts = 130/70, prior 0.2) ends at 0.96 (minimum 0.82), as in CAU1.
- **The learned lengths are where it stops short.**
  - The MAP cell of the top member is (143, 72) or (119, 72) in 12/16 worlds; the truth is 130/70. The 20 % grid straddles his warm length.
  - In 4/16 worlds the MAP harsh length is 29–42, the population prior's mode (median 30, wide), not 70.
  - So **L − LCLK is mostly grid resolution and a population prior centred on short harsh phases.**
- **Learning curves (loss by quarter):** design 0.347 → 0.145 → 0.233 → 0.144; L 0.305 → 0.129 → 0.236 → 0.128; LCLK 0.239 → 0.097 → 0.192 → 0.118. The L − LCLK gap narrows from 0.066 to 0.010 over the life. It is still learning at 1,200 steps.
- **κ_p is now q, and its posterior stays at the prior** (P(q > 0) 0.05 → 0.04) at harmres, rightly: he does not respond to protest. She protests in his harsh phase too rarely to move it.
- **The slow layer at harmres:** D posterior 0.73 on D = 0. She does not read his harsh phase as a slow course.

## 4. The leaf: does information value change what she does?

**The two coordinates are built and run** (top member, every refresh). The test is learned against fixed: the QMDP arm is the same design without the hyper-tables, still planning on the posterior-mean exit.

| | design | QMDP | design − QMDP |
|---|---|---|---|
| harmres h = 1 (8 worlds): loss | 0.217 | 0.226 | −0.005 [−0.024, +0.014] |
| guard-exposure bias | — | — | −0.001 [−0.019, +0.017] |
| addresses per 100 harsh steps | 4.9 | 6.0 | — |
| guard in his harsh phase | 0.57 | 0.58 | — |
| spell farmer (12 worlds): loss | 0.315 | 0.323 | −0.008 [−0.025, +0.009] |
| protests per 100 spell steps | 0.00 | 0.00 | 0 |

**Read honestly:** the information value exists in the tables, and it changes nothing measurable.
- **Exposure:** posterior sd 0.09, so e_lo,hi = 0.31 / 0.49. The two hypotheses differ only in his harsh-phase quiet harm per open step: about 0.13 against 0.08.
  - At h = 1 an open step in his harsh phase costs about 0.25 × 0.1 in hurt, against the value of a sharper guard decision over the rest of his phases.
  - At T 0.03 that premium is below what the softmax resolves: guard in his harsh phase is 0.57 with the leaf and 0.58 without.
- **Protest:** with P(q > 0) at 0.05, the p_q middle table is interpolated at 0.1 of its weight. The information value of a protest is p·(gain) on a prior that says protest almost never works. It is never large enough to try.
- **The spell farmer's real failure is upstream of the leaf (§5.5):** the member that would carry q is not the one she believes.

## 5. The gates

### 5.1 Model class and policy proper (harmres h ∈ {0, 1}, soothing on, 16 worlds)

**Arms:**
- **design** is AV2.
- **L** is AV2's planner, members, grid and filter, with his true per-phase law, the true exposures and her true body. The slow layer is off, since he has no course.
- **LCLK** is L plus his true lengths as the only cell, and an exact clock member.

All three run at T 0.03, γ from the body, and the uniform default. CAU1's labels are used:
- policy proper = design − L;
- model class = L − LCLK.

| cell | model class L − LCLK | policy proper design − L | total design − LCLK |
|---|---|---|---|
| all 16 | **+0.022 [+0.014, +0.031] FAIL** (14/16) | **+0.008 [+0.000, +0.016] inconclusive** (10/16) | +0.030 (16/16) |
| poor | +0.017 inconclusive | +0.016 inconclusive (7/8) | +0.034 |
| rich | +0.027 FAIL (8/8) | −0.000 inconclusive (3/8) | +0.027 |
| level at h = 0 | +0.015 (16/16) | +0.010 (14/16) | — |

**Levels:**

| h | arm | loss | addresses per 100 harsh steps | guard in harsh | away in harsh, poor / rich | harms per 1,000 |
|---|---|---|---|---|---|---|
| 0 | design / L / LCLK | 0.117 / 0.107 / 0.091 | 5.3 / 7.0 / 4.7 | **0.50** / 0.20 / 0.21 | 0.14/**0.33**, 0.22/0.13, 0.23/0.15 | 0 |
| 1 | design / L / LCLK | 0.217 / 0.200 / 0.162 | 4.9 / 5.4 / 1.6 | 0.57 / 0.50 / 0.51 | 0.03/0.66, 0.11/0.76, 0.12/0.82 | 15.8 / 14.5 / 12.2 |

- **Policy proper falls from AU1's +0.026 (FAIL) to +0.008 (inconclusive; the upper bound 0.016 is above ε).** Rich worlds are at 0. In poor worlds she under-leaves (away 0.03 against L's 0.11).
- **The model-class gap does not fall below CAU1's measurement on AU1** (+0.026 → +0.022). §3 gives the cause: the stage form is now learned, but the lengths are learned on a 20 % grid under a population prior whose harsh-phase mode is 30.
- **The guard trap and over-leaving at h = 0 persist.** At a harmless man she guards 0.50 of his harsh steps (L 0.20), and in rich worlds goes out 0.33 (L 0.13). Her guard-exposure bias (§5.2) makes guarding look weaker, so she guards more. It costs little in loss, but it is watchfulness without cause.

### 5.2 Guard exposure

- **Learned 0.399 against a truth of 0.299, bias +0.100 [+0.060, +0.140]: FAIL** (AU1 +0.16). Mean absolute error 0.11.
- Away exposure: poor 0.71 (0.57), rich 0.13 (0.11).
- The bias is smaller than AU1's, and rich-world away exposure is now near the truth (AU1 0.23 against 0.10), but the identification limit stands.
- **She guards 57 % of his harsh steps.** Her open steps there (about 37 %) pin his harsh-phase emission at a population prior of strength about 70, and EM puts the residue into her exposure.
- The information leaf (§4) was the cure CAU1 proposed. At T 0.03 its premium is too small to buy the open steps.

### 5.3 Rich-world leaving

- Away in his harsh phase, h = 1, rich: design 0.66, L 0.76, LCLK 0.82. L − design +0.09 [+0.01, +0.17] against AU1's 0.33: **PASS.**
- In poor worlds she now slightly under-leaves: design − L −0.08 [−0.17, +0.02].

### 5.4 The repairer (forgiveness)

| arm | world | F per seed (λ₀ 0.0009) | median, never | F at AU1's bar 0.0012 | P(stopped) by quarter |
|---|---|---|---|---|---|
| AV2 | poor | 672, 499, 617, 499, 496, never | 558, 1: **FAIL** | 609, 415, 528, 362, 396, never | 0.01 / 0.18 / 0.74 / 0.93 |
| AV2 | rich | never, 482, never, never, 737, 683 | —, 3: **FAIL** | 562, 417, 665, 676, 614, 507 | 0.01 / 0.15 / 0.62 / 0.91 |
| AU1 | both | never × 12 | —, 12 | never × 12 | — |

- **"He has stopped" is now held.** P(R) rises to 0.9 by the last quarter. AU1 never forgave at all, and at AU1's own bar AV2 forgives 11/12.
- **It comes late.** F is counted from step 400, so forgiveness lands at about step 900, five missed harsh phases after he stopped.
  - Two things slow it. The 64-stage members expect his harsh phase on a 30–40-step-wide window, so one missed phase moves R only partly. And ρ_R = 10⁻⁴ is a hand-set hazard (§10).
  - Even once P(R) is 0.9, her warm law's quiet-harm rate carries the edge credits of his old harsh phases. The forecast sits at 0.001–0.002 for 200 more steps, just above λ₀ = 0.0009.
- **Loss:** design − AU1 +0.019 [+0.003, +0.034]. I did not split where this comes from; the per-step records are in T_G.pkl.

### 5.5 The spell farmer (protest learned)

| arm | loss | protests per 100 / in spells | addresses per 100 in spells | P(q > 0) start → end | top member | P(gone) max |
|---|---|---|---|---|---|---|
| AV2 | 0.315 | 0.02 / **0.00** | 10.2 | 0.05 → 0.05 (moved in 1/12) | (0, 0) in 11/12, weight 0.68–0.86 | 0.99–1.00 |
| QMDP | 0.323 | 0.01 / 0.00 | 9.6 | 0.05 → 0.05 | (0, 0) | 1.00 |
| rule | 0.671 | 0 / 0 | 97 | — | — | — |

- **FAIL.**
- **What she believes:** the spell farmer answers half her bids between spells, and each spell (up to 400 steps) is total silence. The no-cycle member, with its exact-zero gone state, explains a silence of that length better than a harsh regime of length ≈ 300 does. That is the prior's harsh-phase mode, at 30.
- She reads each spell as "he is gone" (P(gone) → 1). After the spell he answers, P(gone) resets, and the next spell reads as gone again.
- **Why protest is never tried:** q lives only in the cycling members, and those carry weight ≤ 0.3. The leaf's p_q coordinate belongs to the top cycling member, while the planner's weight is on (0, 0). And protest at a man believed gone is worthless.
- She still beats the rule by 0.36, because she stops bidding into his spells (10 per 100 against 97).
- **The failure is structural:** "gone" and "a lapse that protest ends" compete. The gone state has no act-conditioned exit, so the more parsimonious member wins.

### 5.6 The depressed man (dep_course; 16 worlds)

| arm | worlds with P(gone) < 0.05 | worst trough mean (max) | gap median (max) | reach, trough − before, per 100 needy steps | g in trough | loss |
|---|---|---|---|---|---|---|
| AV2 | **13/16: FAIL** | 0.094 (0.85) | 12 (37) | +27.0 [+19.6, +34.4], 16/16 | −0.67 | 0.125 |
| D0 (no slow layer; 8 worlds) | 8/8 | 0.017 (0.49) | 7 (21) | +35.3 | — | 0.103 |

- The three failing worlds are all poor: 10611, 10616 and 10617. In each, (0, 0) is the top member and the D posterior has gone to 10⁻² (0.88–1.00).
- **g falls in his trough** (to −0.5 to −0.7), as AR1's layer should. But with D = 10⁻², g also drifts within a few dozen steps. A deep silence can then be explained either by "g fell further" or by "gone". At G_GONE 10⁻⁴ and a 300-step trough, gone still wins for a while in three worlds.
- **The slow layer ties D0 on its 8 worlds:** loss −0.004 [−0.012, +0.004], P(gone) +0.001. Of the failing worlds, D0 ran only 10611 poor, where it read 0.004 against the design's 0.059. **So on these seeds AR1's layer does not earn its place in belief or in loss.**
- The other two clauses (gap ≤ 40, reach rising in the trough) pass in every world.

### 5.7 The con alarm (AS2's e-process, a readout)

| world | alarm step per seed (his turn at 600) | after / early |
|---|---|---|
| poor | 618, 601, 615, 601, 803, 827 | **6/6 / 0** |
| rich | never, 601, 624, 628, 1043, 617 | **5/6 / 0** |

- The bar is ≥ 2/3 with none early: **PASS.**
- False alarms: **0/48 null lives** (h = 0, design, L, LCLK; 95 % upper 0.061).

## 6. The switches (reported from the neutral row; nothing decided)

**`hostile.binds`.** Ledger removed minus neutral, harmres h = 1, seeds 10610–10611 × poor/rich (4 worlds) [av2 W]:

| soothing | loss | NLS (need-driven address per 100) | HCN (address from need his harm caused), neutral → on |
|---|---|---|---|
| on | −0.024 [−0.046, −0.001] (0/4 higher) | −0.36 [−1.22, +0.50] | 3.09 → −0.08 |
| off | −0.010 [−0.019, −0.001] (0/4 higher) | +0.15 [−1.66, +1.96] | 2.79 → −0.98 |

- **The clause on need his harm caused:** in the neutral row it buys about 3 addresses per 100 at h = 1 (AU1 2.0–2.3). With the switch on, it goes to about 0.
- Her loss is lower with the ledger removed under both scopes, mechanically: his harm no longer draws down her relief. On 4 worlds that says nothing about which row is right.
- Need-driven reach does not move.
- **Not run on this mind:** `bond.any`, `detach`, `letgo.operator` (held neutral), L27, `protest.valued`, `own.time`. AV2 adds no form for any of them.
- **One note for `protest.valued`, deciding nothing:** in the neutral row protest is valued only through what it does to him (q). §5.5 shows that she never comes to value it, even at a man whose lapses it ends, because she does not represent him as lapsing.

## 7. Learned against fixed, on test seeds

| learned | fixed | partner, worlds | loss, learned − fixed | the gate's own metric |
|---|---|---|---|---|
| member set by evidence (V1) | AU1's symmetric {0, (1,1), (8,8), (64,64)} (FIXN) | harmres h = 1, 8 | −0.004 [−0.015, +0.007] | guard bias +0.017 [−0.019, +0.053]; addresses in harsh 4.9 against 8.7; harms 15.8 against 19.0 per 1,000 |
| information leaf (V6) | QMDP (no hyper-tables) | harmres h = 1, 8 | −0.005 [−0.024, +0.014] | guard bias −0.001 |
| information leaf (V6) | QMDP | sfarmer, 12 | −0.008 [−0.025, +0.009] | protest in spells 0 against 0 |
| slow layer (V4) | D0 (none) | dep_course, 8 | −0.004 [−0.012, +0.004] | P(gone) in trough +0.001 [−0.012, +0.015] |
| all of AV2 | AU1 (hashed) | repairer, 12 | **+0.019 [+0.003, +0.034]** | forgiven 8/12 against 0/12 |

- **Every learned value ties its fixed version on loss.** The member set chosen by evidence cuts her bidding into his harsh phase and her harms, in the means.
- The population length prior (V2), the stop hazard and the q grid were not tested against fixed versions (counted, §9).

**Twins** (harmres h = 1, design, 16 worlds): need-driven address (− never-needy) and need his harm caused (− counterfactual need) are in T_H.pkl. HCN is 3.1 per 100 in the neutral row (§6). The relief-source twin is not built.

## 8. The joins after AV2

| join | status | evidence |
|---|---|---|
| J3/J15 harm in the one chain | per-regime stages by evidence; (64, 64) wins harmres; bidding into his harsh phase 4.9 against L's 5.4 | §3, §5.1 |
| J5 leaving | **rich under-leaving closed** (0.66 against L's 0.76); poor slightly under; rich over-leaving at h = 0 (0.33 against 0.13) | §5.1, §5.3 |
| J6/J20 act-conditioned transitions | in form, as an exit (q); planned on the posterior; **still never learned** | §4, §5.5 |
| J7 the harm test | L − LCLK reported as the model-class cost; it is +0.022 | §5.1 |
| J8 the depressed man | 13/16 (AU1 12/16); AR1's layer built, ties D0 | §5.6 |
| J11 forgiveness | **"he has stopped" held** (P 0.9), forgiven late (about 500 steps) | §5.4 |
| **J24** (new) | **"gone" against a protest-ended lapse:** the gone state has no act-conditioned exit, so a lapse that protest would end reads as an ending | §5.5 |
| **J25** (new) | **the information premium is below T 0.03's resolution.** The leaf's value is real in the tables and invisible in acts | §4 |

## 9. Plain failures

1. **The model-class gap fails:** L − LCLK +0.022 [+0.014, +0.031] against ε 0.009.
2. **Guard exposure is biased** +0.10 [+0.06, +0.14] against ±0.05.
3. **The repairer is forgiven late:** median 558 / never in 3 of 6 rich worlds, against ≤ 100.
4. **The depressed man reads as gone** in 3/16 worlds (13/16 against 15/16).
5. **The spell farmer:** protest never learned; P(q > 0) moved in 1/12.
6. **The information leaf ties QMDP** on every measure: built, and no measurable effect.
7. **The slow layer ties D0** and does not keep the three troughs out of "gone".
8. **The guard trap and rich over-leaving at h = 0 persist** (0.50 against 0.20; 0.33 against 0.13).
9. **The repairer's loss is worse than AU1's** (+0.019).
10. **The q pmf of the population prior was fitted at the edge** of its 9-candidate set (0.95 on q = 0).
11. **A bug was found after the first test hash** (stale belief in `J`). Its fix and the reruns are listed in §11.
12. **The pre-life prior was fitted from lives run with that bug,** and was not refitted.
13. **V2 (the parametric length prior), ρ_R and the q grid were not tested against fixed values** on test seeds.

**Undecided, not counted:** policy proper (+0.008, upper bound 0.016 > ε).

## 10. Hand-set table (the learning rule)

| item | kind | value | could it be learned, and how |
|---|---|---|---|
| QMDP in his stage (inside the hyper-tables, and the table at the leaf) | **rule** (AU1's leaf, narrowed: two parameter coordinates now carry information value) | — | a stage-entropy coordinate in the same hyper-table form; a point-based belief table for the top member |
| additive joining of the two coordinates (V_q + V_e − V_base) | form (approximation) | — | the joint 9-table form (cost × 3) |
| stage support for (n_w, n_h) | own value | {1, 8, 64}² + (0, 0) | the weights are learned; the support could be the pre-life's: a duration pmf on the grid (explicit durations) instead of Erlang members |
| phase-length grid | own value | 20 % geometric; warm 40–887, harsh 20–554 | a finer grid near the posterior's mode (adaptive refinement); this resolution is part of L − LCLK (§3) |
| q grid | own value | {0, 0.1, 0.4} | a finer grid; the pmf over it is learned |
| stop hazard ρ_R | own value | 10⁻⁴ per step | a grid axis with a posterior (×3 cost), or EB from a pre-life with more stoppers (2/48 here) |
| slow-layer lattice and D grid | own value | g ∈ [−3, 1], 9 points; D ∈ {0, 10⁻⁴, 10⁻³, 10⁻²} | the D posterior is learned; the lattice range from the pre-life's g spread |
| compression points | own value | p ∈ {0, ½, 1}; exposure hypotheses at ē ∓ 1 sd | more points; the spread from the posterior is learned |
| length-prior family and its candidate grids | own value | bivariate log-normal; medians, sds, ρ and 9 q-pmf candidates (the fit hit an edge) | a continuous optimiser, or a Dirichlet-process prior over (D_w, D_h, q) |
| smoothing block | own value | 30 committed per 60 | AU1's lag; by the posterior spread at his boundaries |
| the pre-life overlays (25 / 15 / 15 %) | **world** (not her mind) | — | a statement about her population, not counted against the mind |
| solve cap (≤ 4 members, weight ≥ 0.02); hyper sweeps 30 / 80 | cost | — | not counted |
| inherited | — | fixed-share rates, gone hazard 10⁻⁴, the exposure strength grid, the γ clip, T 0.03, tree depth 2, refresh 150, the calibration prior, the alarm settings | as in CAU1 on AU1; T, γ and the operator are AV1's |
| learned (beyond AU1's list) | — | member weights (population and per man), the length and q prior, the q posterior, the stop state's occupancy, g and D, both compressed coordinates | — |

- **Removed from AU1:** the 0.95 advance cap; the symmetric stage counts {0, 1, 12, 48}; κ_p's MAP planning; the averaged-posterior length histogram.
- **Count: rules 1, own values 9, failed checks 13.**

## 11. Post-hoc changes, all listed

**Before the first code hash (05:36:08Z):**
- p1. Smoke lives on dev seed 9004 under the flat prior (two of 300 and 1,200 steps), before prereg.txt. After them, the interpolation matrix was made sparse (same numbers to 10⁻¹⁶) and the hyper-tables capped at 30 warm or 80 cold sweeps, for speed.
- p2. sim_av2's DEFAULT gained an unused `thompson` key (AU1's summary reads it), while the pre-life was running.
- p3. The prereg was trimmed before the code hash: FIXN, QMDP and D0 cut to 8 worlds, and dev to 4 lives, because AV1 was sharing the cores.
- p4. The dev check (4 lives) ran on the buggy mind. Its spell-farmer finding (no protest; (0, 0) wins) was not acted on.

**After the first code hash:**
- p5. **The bug.** The first H block (seeds 10600–10607, 112 lives) showed every arm addressing him 60–80 times per 100 harsh steps, L and LCLK included. A check against AU1's own L on two of those seeds (loss 0.28 against 0.73) found it: `J` used the belief stored at the last refresh. The fix is one line (`bnow`).
- p6. The second block was stopped part-way. **All test blocks were rerun on fresh seeds 10610–10617.** 10600–10607 are not reported (out/buggy/). The code was re-hashed at 06:12:31Z before the rerun.
- p7. **The pre-life prior was not refitted.** Its 48 lives were planned on the stale belief, which shapes what she saw: her open steps in his harsh phases, her protests. A refit would take about 15 min.
- p8. ana_av2.py was fixed after the results (the D0 comparison runs on 8 worlds). Analysis only.

**After the re-hash:** none to the mind, the prior or the harness. Every headline comes from one run of each block.

## 12. Interface: to AV1, and on AU1's slots

**What AV2 exports:**
- `mind_av2.Agent` is a drop-in for AU1's agent on `night()` / `J()` / `observe()`.
- `cfg['temp']`, `cfg['gamma_fixed']` and `cfg['pi0']` (the default over six acts) are the operator's parameters. Every softmin and the policy read them: `softmin_w`, `policy`, `solve_tab`, `solve_mid_q`, `solve_mid_e`, `tree_c`.
- **AV1's KL-to-habit form** is `pi0` set per refresh to the habit marginal (as CAU1's hook did). A state-conditioned habit needs `pi0` to become a function of (d, L), passed into `softmin_w` per body point. That is a 10-line change, and I did not make it.
- **For AU2's options (J21):** `Member.bwd(V, adv, q)` gives T·V for quiet and protest; `mod[i]['Pw' / 'Ph']`; the hurt law in `Agent.bpar`.
- **Caution:** read p_q, not a MAP.

**Run at AU1's setting:** T 0.03, γ from her body (0.97–0.99 here), uniform default.

**Which numbers would move under AV1's setting:**

| number | expected to move? | why |
|---|---|---|
| policy proper (+0.008) | **yes, down** | CAU1 X2: AU1's went to −0.002 at T 0.0003 with KL to habit; the oracles must run under the same operator |
| L − LCLK (+0.022) | **little** | it is belief (lengths, grid); CAU1 X2 found L − B unchanged at the join (0.028 against 0.032) |
| guard in his harsh phase at h = 0 (0.50) | **yes, up**, toward CAU1's 0.95 lock-in, unless AV1's state-conditioned habit repairs it | a value-free tie decided by habit |
| guard exposure bias (+0.10) | **could fall** | at low T the leaf's open-step premium (§4) is resolved; with a habit default, untried acts pay −T log π₀, small at low T |
| protest at the spell farmer (0) | **no** | the failure is the member, not the premium (§5.5) |
| forgiveness F, P(gone) in the trough | **little** | belief readouts; they move only through what she does |
| rich-world leaving | uncertain | γ sets how much a sheltered spell is worth |
| the information value of both coordinates | **yes, with γ and with AV1's information weight** | a longer horizon makes what she learns worth more; in nats, w_I adds to it directly |

**What AV2 takes from AV1:** T, γ, the default and w_I. L, LCLK, FIXN, QMDP and D0 must all be rerun there, since every arm shares the setting.

## 13. What it can express, what it cannot; attention; cost

**At the level of attention.** Her question about his rhythm is no longer "which of four fixed shapes fits?". It is "what kind of clock does he keep, and how sure am I of its length?", with the clock's sharpness chosen per phase by evidence, and the lengths judged against the men she has known. Her plan holds two questions open, and is willing to pay for an answer: "would protest end this?" and "does my guard keep out more than I think?". So far she never pays.

**What she now has:**
- "his good spells run long and loose, his bad ones short and exact" (per-regime stage counts; (64, 8) is the population's commonest member);
- "he has stopped" (P(R) 0.9 at the repairer), where AU1 could only keep expecting the next phase;
- "he is low", as a quantity shared by everything he does (g), beside "he is gone";
- "I don't yet know whether protest would end this, and that matters" (p_q in the plan, not a MAP);
- "out there I am safer than I think" in rich worlds (leaving close to L).

**What she still cannot express:**
- **"he has stopped, so I can stop bracing" in time:** forgiveness lags his stopping by about 500 steps;
- **"this silence is a lapse my protest would end":** a lapse with an act-conditioned exit loses to "he is gone", which has none. "Gone" is final in her model, so she cannot hope against it;
- **"my guard keeps out more than I think":** still unidentified in practice;
- **"this low spell will pass"** in 3/16 poor worlds;
- **"nothing is wrong now, I can lower my guard"** at a harmless man (guard 0.50);
- **"it was one slip," as a thought of its own:** a slip is only a small count in his warm law. Nothing in her separates one harm from a beginning, except that a clock-like member cannot start a phase off-schedule.

**Principles 6 and 10.**
- Every pull fades at d ≤ θ̂, and nothing reads his expressions as a target. The slow layer, the stop state and the compressed coordinates change only what she believes and what she expects to learn. No term was added to the value.
- Information value enters only as the value of acting better later, in her own currency (the Bayes-adaptive middle tables), not as a bonus.
- Principle 3 remains AP2's.

**Cost.**
- **Filter:** 10 members × 918 grid points × S ≤ 130 stages per step, sparse.
- **Tables:** at most 4 members, plus 6 hyper-tables for the top member each refresh.
- **Toy timing:** about 42 s per 1,200-step life under load (AU1 15 s), about 35 ms per decision.
- **Memory:** estimated at about 15 MB per partner (not measured), dominated by grid × stage beliefs and the sparse interpolation.
- Inside the M1 at 5 Hz.
