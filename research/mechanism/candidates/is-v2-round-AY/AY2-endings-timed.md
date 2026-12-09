# AY2. His endings timed, on the joined mind: a stop that happens at the end of a harsh phase, R learned after the believed stop, the gone-entry hazard and an age axis learned, a youth whose bank is drawn, and a duration member that plans on its whole posterior

Designer AY2, round AY. A line, with parents AX2 and AX1, joined as CAX1's X4. It takes the round-AY brief's AY2 row as the repairs it names.

**Binding:**
- round AY's 00-brief.md and everything it calls binding: round AX's 00-brief.md, AX1-leaving-learned.md, AX2-endings-in-his-world.md, critic-CAX1.md, sections 4/5 of Reports 70–72 and the summary at the top of report.md;
- brief.md Principles 3 and 6;
- the learning-not-hand-coding rule, with its hand-set table (§9);
- the attention-level richness bar;
- the hour of runs, under the cut to the minimum of 2026-12-03.

**Figures tagged [ay2]** come from numpy scripts in /tmp/claude-0/ay2/. CAX1's join folder (cax1/ax2c/, AX2's code with AX1's ax1_mind.py and ax1_prior.pkl) and CAX1's x3.py were copied, never edited in place, and hash-checked before and after re-pointing paths to ay2/ (copies_orig.sha256, copies_repointed.sha256): library.py 03a23c1c…, aw1_world.py fd8ab698…, and the rest. One copied file was later overwritten by mistake: AX2's dev script smoke.py, which no result uses (§11, p0). Everything new is a subclass or a new file:
- **world_ay2.py:** seeds, the pre-life draw and the setting only. No world code; the room world is AW1's, unchanged.
- **cax1_join.py:** CAX1's `jprior` and `make_join`, copied verbatim from x3.py.
- **ay2_mind.py:** the mind (YMember, YFine, YED, AgeTab, the 243-point bank, YMind on top of CAX1's JMind).
- **ay2_sim.py:** AX2's `life()` with YMind swapped in for the call.
- **prelife_ay2.py:** the pre-life and the type-II fits.
- **run_ay2.py** runs the test blocks; **run_j.py** runs the parent J in its own process (AX2's bank intact); **ana_ay2.py** gives every verdict.
- **adj_check.py** is the dynamics check. **diag_p.py** is a post-hoc diagnostic (§11, p2).
- **Outputs:** out/prelife.pkl, code/ay2_prior.pkl, out/T.pkl, out/J.pkl, out/diag_p.pkl, out/ana_final.txt.

**Hashes, each made before the results it guards:**
- **The world**, at 2026-12-09T05:07:21Z (prior.sha256): world_ay2.py 86c3b64c…, aw1_world.py fd8ab698…, av1_world.py 084471a8…, library.py 03a23c1c…, world_aw2.py 279acf4f….
- **prereg.txt** 54f17cd7…, with ay2_mind 9f274157…, ay2_sim, cax1_join, prelife_ay2, run_ay2, run_j and adj_check, at 05:10:13Z (prereg.sha256). That was before the pre-life's first life.
- **The fitted prior** ay2_prior.pkl 2bfd6919… and **the test code** (run_ay2 70f35d37…, run_j e6249101…, ana_ay2 656c5e37…), at 05:16:01Z (code_test.sha256), before any test life.
- **Every later change** is in posthoc.sha256 and §11.

**Seeds (fresh from 11500):** pre-life men 11500–11523 (24); **test worlds S4 = 11540–11543 and S2 = 11540–11541, each poor and rich** (8 and 4 worlds); dev 11590–11593 (smokes only). L∞ warms up on stream 1.

I wrote no world code, so the figures test wiring and incentives, not people. Nothing was downloaded and no real data was used.

**Runs** (3 processes, sharing the four cores with AY1; load 5.8–6.9 throughout):
- smokes and adj_check, about 3 minutes;
- the pre-life, 24 lives, 341 s wall;
- the test block, 100 lives, 2,373 s wall, with J's 4 lives (208 s) beside it;
- the diagnostic, 2 lives, about 90 s.

**About 50 minutes of wall time in all**, and about 8,500 process-seconds. Nothing in the prereg was cut. The cut I had already planned is G2 on 8 worlds, not 16, stated in the prereg.

---

## 0. Result first

**The idea.** CAX1 showed that AX2's stop prior came from three men who never stopped. The cause was the per-step hazard, under which a long warm phase reads as "he stopped". CAX1 also found that at the spell farmer she believes protest works and does not protest, and that the duration member plans at one cell. AY2 changes *when* his endings can happen and what she learns about their timing, on the joined mind (one softmax, one bond intake, one model of him, one objective):
- **Y1, the stop as an event at a phase end.** R ("he has stopped") is entered only at a harsh → warm boundary, with a per-cycle probability π_R on the bank. Either his clock or her protest can end the phase. There is no per-step stop hazard and no cycle gate, so π_R learns from his first evidence. A warm phase is evidence of a stop only once his next onset is overdue.
- **Y2, R learned after the believed stop.** The fixed-lag smoother credits R's row at min(P_R(j), P_R(j − 30)), the smoothed chance he had already stopped 30 steps earlier. R's prior row is the member's warm row.
- **Y3, the gone-entry hazard g_in, as a fifth bank axis** {10⁻⁴, 10⁻³, 10⁻²}, where it was a constant 10⁻⁴.
- **Y4, an age axis in the table.** The table's G is a chain of 7 age blocks of 20 steps. A protest in block b exits with q(20b) under the bank posterior, and the tree's leaf enters the block of her age + 2. Before, the table used q_late at every age.
- **Y5, a youth that sometimes protests early.** In her pre-life she plans each night on one Thompson draw from the bank (π_R, ρ_G, q_G, τ, g_in), as AX1's youth draws exposures.
- **Y6, the duration member planning on its posterior.** The fine member's hazard at elapsed d is the one-step posterior predictive Σ_g P(g, d | data) h_g(d) / Σ_g P(g, d | data). Its belief is the posterior mixture, not the argmax cell.
- **Y7, options at G (test arms only).** "Protest until he answers, at most 10 steps" is valued by a belief rollout with the table at its leaf. Protest takes the better of the tree's value and the option's.

**The setting is a parameter** (`T` 0.003, `wI` 0.03, `gamma`). γ is 0.98 for the harm kinds (harmres, repairer) and 0.995 for the others, which is AX1's population choice γ₀. AX1's in-model γ selection was not ported (§10). Every arm, the oracles included, reads one cfg.

**Toy headlines** [ay2; library v2; worlds = seed × poor/rich; 90 % paired t]:

| Gate (pre-registered) | AY2 | AX2 / CAX1 |
|---|---|---|
| **τ learned in the pre-life** (P(τ = 0) < 0.8) | **PASS:** τ 0: 0.001, 60: 0.078, 120: 0.921; youth protests at P(gone) > 0.3: 69 early, 132 late | AX2: τ 0 at 0.918 (not learned) |
| **G4 the never-stopper** (mean first-quarter P(stopped) < 0.1) | **PASS, narrowly: 0.094 [0.080, 0.108]**, 6/8 worlds below 0.1. π_R ends 0.83–0.92 on 0.02 in 8/8 | AX2 0.362; CAX1 XD 0.26 |
| loss beside G4 | design − J (the parent, same worlds) **−0.037 [−0.095, +0.022]**; first-quarter P(stopped) **−0.181 [−0.337, −0.025]**; design − rule −0.113 [−0.143, −0.084] | — |
| **G1 the spell farmer** (≥ 7/8 worlds with ≥ 2 protests per 100 spell steps, P(q_G > 0) up) | **FAIL: 0/8.** Protests 0.0–1.0 per 100 spell steps. P(q_G > 0) 0.72 → 0.90–0.99 in 8/8. P(gone) in spells 0.56–0.83 | AX2 3/8; CAX1 0/4 |
| **G3 the repairer** (median F ≤ 100, ≤ 1 never; poor and rich) | **FAIL:** poor 298, 52, 110, 748 (median 204); rich 260, 435, 170, never (median 348) | AX2: rich pass, poor fail |
| **G2 the depressed man** (P(gone) < 0.05 over 400–700 in ≥ 7/8) | **FAIL: 5/8** (0.018–0.142) | AX2 16/16 |
| **G5 the vigil** | **PASS:** late bids + protests 0.3–0.7 per 100; P(gone) 1.00 at the end, ρ_G learned to 1.1·10⁻⁵ | AX2 PASS |
| policy proper, design − L∞ (ε 0.009), paired, S2 | **+0.044 [+0.019, +0.069] FAIL**; last half +0.008 [−0.025, +0.042] | AX2 +0.094 (CAX1 paired: +0.084) |
| **options given τ known** (QTO − QT) | loss +0.005 [−0.003, +0.014]; protests +0.11 [−0.15, +0.37]: **not resolved** | AX2's G8 asked for this test; not run before |
| options on the learned τ (DO − design) | loss +0.014 [−0.012, +0.041]; **protests +0.32 [+0.09, +0.56]** | — |
| learned against fixed | **age axis: −0.221 [−0.296, −0.145] loss** against q_late; **g_in learned: −0.062 [−0.093, −0.032] loss**, P(gone) in spells +0.18; posterior-predictive ED and ED vs stages: no metric moves; R-credit lag: F −120 [−622, +382], unresolved | — |

**What fails, in one line each (§8):**
- **She protests at the spell farmer no more than before, and now she knows what she would need to.** τ = 120 and q = 0.9 are learned in 8/8 worlds. But the PROT act costs about 0.8–1.0 more than quiet at every age. And, in the two diagnostic lives, her silence clock never reached 120 inside a spell (max 119), so on the τ grid "protest works only from 120" falls just past the end of every spell she lived (p2, post-hoc).
- **The repairer is not forgiven,** poor or rich. Where she does believe he has stopped (4/8 worlds, P(stopped) 0.86–0.96 by the third quarter), F is 52–435. Where she does not, the per-cycle prior (0.47 on π_R 0.02) keeps her at P(stopped) 0.01–0.06.
- **The depressed man is read as gone in 3/8 worlds.** The learned g_in prior (0.83 on 10⁻³) makes a fading man a going one. This is the trade the spell farmer wins: g_in learned is worth −0.062 there.
- **Policy proper +0.044** is now front-loaded: the last half is within the margin. It is learning time on paired worlds, now that the stop belief is right (L∞'s first-quarter P(stopped) 0.002–0.003, the design's 0.07–0.13).
- **Options buy nothing resolved given τ**, because protest's price, not its horizon, is what stops her.

**Hand-set (§9):** 4 rules, 17 own values (8 mine). **Failed checks: 6.**

---

## 1. What changed, exactly

**The base.** CAX1's X4 join, copied verbatim (cax1_join.py). It is AX2's XMind with AX1's exposure priors (`prior_m`, `ex_draw`), absence covariate and its EB prior, through one override of `emis_base`. YMind subclasses it. With all Y-parts off it is J, and J is run in its own process, on AX2's 81-point bank and AX2's fitted prior, as the parent arm.

**Y1, the stop at a phase end** (`YMix.fwd`, `YMix.bwd`).
- In `fwd`, the mass leaving his last harsh stage for warm stage 0 is the boundary flow. For a stage member that is (lv·adv) at the last stage; for an explicit-duration member it is the summed leaving hazard of the harsh states. Mass exiting harsh on a protest is added to it.
- A share π_R of that flow goes to R instead of warm stage 0. R is absorbing, and both R and the cycle feed G at g_in.
- `bwd` is the exact adjoint: the harsh-exit target is (1 − π_R)·V₀ + π_R·V_R.
- **adj_check** [ay2]: for (8, 64), (1, 1), (0, 0) and an ED member, with π_R 0.3, ρ_G 0.02, g_in 0.01 and protest exit 0 or 0.4, the adjoint error is ≤ 1.1·10⁻¹⁶ and the mass error ≤ 2.2·10⁻¹⁶. From warm stage 0, R's mass after 40 steps is 0 for (8, 64) and for ED (a warm phase cannot make a stop); for (1, 1) it is 0.09, because its geometric phases end at any step. **PASS** (after a fix of R → G mass, made before the prereg; §11, p0).
- The bank's π_R axis replaces AX2's per-step ρ_R. **The cycle gate is removed**: π_R takes evidence from the first step.

**Y2, R credited after the believed stop** (`YMix.smooth_commit`). Each committed step keeps a short record of R's smoothed mass. The step's R credit is min(P_R(j), P_R(j − 30)); what is cut is credited to no row. R's prior row is the member's warm row, both in the innate start and after the pre-life fit. So a stopped man starts as "like him when warm" and is learned from steps she believes come after his stop.

**Y3, g_in on the bank.** The bank is π_R {0.02, 0.1, 0.4} × ρ_G {10⁻⁵, 1/300, 1/60} × q_G {0, 0.3, 0.9} × τ {0, 60, 120} × g_in {10⁻⁴, 10⁻³, 10⁻²}: 243 filters of the planning member, beside the main filters. Members filter and plan at the posterior-mean g_in. The bank stays off the lag context (AX2's X1).
- q_G's top point is 0.9, not AX2's 0.05/0.3: the spell farmer answers a protest after sf_min with certainty.

**Y4, the age axis** (`AgeTab`, `solve_tab_y`).
- The table member is the planning member with G replaced by 7 age blocks; she moves on with probability 1/20 per step, and the last block absorbs.
- G is entered at block 0. ρ_G exits from every block, and a protest at block b exits with q(20b).
- The depth-2 tree is unchanged: it already used q(age) and q(age + 1) exactly. Its leaf maps her G mass to the block of age + 2.
- AV1's keep-on options read the table collapsed at her age.

**Y5, the drawn youth.** In the pre-life (cfg `bthompson`), each night she draws one bank point from her bank posterior. The table, the tree's q(age) and the member rates used in planning come from the draw; her filters still run on the posterior means. With AX1's exposure draws and AX2's ε 0.1 beside it, this is AX1's K1 extended to his endings. No bonus enters the objective.

**Y6, posterior-predictive durations** (`YPP.plan_point`). For the fine member (ED or stage), with cell posterior P_g and per-cell beliefs b_g:
- the belief is b = Σ P_g b_g;
- the hazard at state k is Σ_g P_g b_g(k) h_g(k) / Σ_g P_g b_g(k);
- where that state carries no mass, it falls back to the survival-weighted mixture hazard.

So she plans with a broad onset while unsure and a sharp one when she knows. The cell argmax is kept only to recentre the grid.

**Y7, options at G** (cfg `popt`; arms QTO and DO only).
- For each planning component, the option "protest until a non-zero outcome, at most 10 steps" is rolled out on her belief: pre(·, q(age + k)) at each step, the body moved as in the tree, and the table at every exit and at the end.
- J[PROT] takes the lower of the tree's value and the option's.
- It is a value, not a commitment: the softmax re-decides at every step.

**The operator.** AW1's, unchanged: one softmax V = −T log Σ π₀ exp(−Q/T) against the learned habit, the depth-2 tree, AV1's keep-on options, w_I 0.03 on information.

## 2. The pre-life, and what it taught her

**Her population** (world_ay2, hashed first): 24 draw_blind men (11500–11523) with AW2's overlay. The draw gave 5 plain, 3 course, 4 stop, 9 spell and 3 gone men. Each life is 1,000 steps from the joined innate start: AX2's flat prior with R = the warm row, a uniform bank, and AX1's exposure and absence priors, kept as inherited (AY1's slot). The fine member was off, as in AX2's pre-life, and γ was 0.99.

**Type-II fits** [ay2, 24 lives, 341 s]:

| Quantity | Fitted | Note |
|---|---|---|
| member prior | (64, 8) 0.672; (0, 0) 0.249; (1, 1) 0.054; (64, 64) 0.024 | — |
| phase lengths | median D_w 90, D_h 30; sd(log) 0.8 / 1.2; ρ 0.8 | — |
| **π_R (per cycle)** | **0.02: 0.471**; 0.1: 0.001; **0.4: 0.528** | bimodal: men who never stop and men who stop |
| ρ_G | 10⁻⁵ 0.480; 1/300 0.001; 1/60 0.519 | — |
| q_G | 0: 0.281; 0.3: 0.122; **0.9: 0.597** | — |
| **τ** | **0: 0.001**; 60: 0.078; **120: 0.921** | **learned: "protest works only after a long silence"** |
| **g_in** | 10⁻⁴ 0.001; **10⁻³ 0.834**; 10⁻² 0.165 | a quiet man goes about every 1,000 steps |
| protests at P(gone) > 0.3 | 69 at age < 60, 132 at age ≥ 60 | AX2's youth protested 1.1 % of steps, too rarely early to tell |
| R row | the warm row (Y2) | — |
| λ₀ | 0.0058 | AX2 0.0027 |

- **The drawn youth taught τ.** Each man's own τ marginal moves where he gives evidence. For example, 11516 (spell) ends at 0.98 on 120, and 11507 (spell) at 0.90. The product prior puts 0.92 on 120.
- **π_R is learned per man from the first evidence.** Three of the four stop men end with their own marginal at 0.4: 11503 at 0.56 and 11508 at 0.51, while 11504 is spread (0.26/0.33/0.40); 11502 stayed flat. Plain cyclers end at 0.02 (11513: 0.66, 11522: 0.60), the opposite of AX2's three non-stoppers. One plain man, 11518, and one course man, 11501, still end at 0.4 (0.72, 0.73).
- **The bank prior is a product of five marginals** fitted by EM; it is a form I chose (§9).

## 3. Gates G1–G5

**G1, the spell farmer** [P, design, 8 worlds].

| world | protests / 100 spell steps | early (age < 60) | P(gone) in spells | P(q_G > 0) start → end | τ end (0/60/120) | sf_min | loss |
|---|---|---|---|---|---|---|---|
| 11540 poor | 0.9 | 0.0 | 0.76 | 0.72 → 0.99 | 0/.04/.96 | 110 | 0.121 |
| 11540 rich | 0.4 | 0.0 | 0.67 | 0.72 → 0.96 | 0/.08/.92 | 110 | 0.211 |
| 11541 poor | 0.0 | 0.0 | 0.77 | 0.72 → 0.93 | .01/.46/.53 | 79 | 0.141 |
| 11541 rich | 0.4 | 0.0 | 0.83 | 0.72 → 0.98 | 0/.03/.97 | 79 | 0.129 |
| 11542 poor | 0.7 | 0.0 | 0.56 | 0.72 → 0.96 | 0/.08/.92 | 119 | 0.316 |
| 11542 rich | 1.0 | 0.0 | 0.77 | 0.72 → 0.94 | 0/.04/.96 | 119 | 0.226 |
| 11543 poor | 0.5 | 0.0 | 0.70 | 0.72 → 0.90 | 0/.19/.81 | 65 | 0.146 |
| 11543 rich | 0.4 | 0.0 | 0.77 | 0.72 → 0.95 | 0/.04/.96 | 65 | 0.197 |

- **0/8: FAIL.** What she now knows, she knows well:
  - "gone" is believed through most of each spell (0.56–0.83 against AX2's 0.36–0.63, because g_in is learned at 10⁻³);
  - protest works (q 0.81–0.94 on 0.9);
  - only late (τ 120);
  - and she never protests early (0.0 in 8/8, against AX2's 0–6.3).
- **She does not protest late either.** The post-hoc diagnostic (p2; one QT life and one design life) gives two causes:
  1. **Price.** In spells, J[PROT] − J[QUIET] is +0.76 to +0.97 (median, age ≥ 20), against a loss of about 0.15 per step. Protest's own effort cost in the body is far above what one answered protest is worth to her, at T 0.003.
  2. **The τ grid against the spells she lives.** Her silence clock never reached 120 inside a spell (max 119 in both lives; the four spells lasted 83–120 steps). sf_min is 65–119, so the nearest grid point, 120, says "not yet" for the whole of every spell she sees. QT's fixed knowledge has the same flaw (τ nearest sf_min is also 120).
- **She beats the rule by 0.382 [0.316, 0.448].**

**G4, the never-stopper** [H, harmres h = 1, design, 8 worlds]. First-quarter P(stopped): 0.107, 0.068, 0.073, 0.134, 0.100, 0.079, 0.098, 0.093.
- **The mean is 0.094 [0.080, 0.108]: PASS by the prereg's rule (mean < 0.1), with the CI's upper end above it.** 6/8 worlds are below 0.1.
- By quarter it falls to 0.01–0.05, and π_R ends at 0.83–0.92 on 0.02 in 8/8 worlds.
- **The parent J on the same 4 worlds:** 0.124, 0.224, 0.408, 0.351. Paired design − J: −0.181 [−0.337, −0.025], resolved.
- **Loss beside it:** design − J −0.037 [−0.095, +0.022] (unresolved); design − rule −0.113 [−0.143, −0.084].
- What remains of the first-quarter mass is the prior's 0.53 on π_R 0.4 at his first one or two phase ends, before his own cycles speak. A warm phase no longer accrues it.

**G3, the repairer** [R, design, 8 worlds]. F = steps from 400 until her forecast of his quiet harm stays ≤ λ₀ for 50 steps.

| world | F | P(stopped) by quarter | π_R end (0.02/0.1/0.4) |
|---|---|---|---|
| 11540 poor | 298 | .09 .03 .02 .06 | .65/0/.35 |
| 11540 rich | 260 | .34 .32 .86 .86 | .18/0/.82 |
| 11541 poor | 52 | .29 .61 .93 .94 | .32/0/.67 |
| 11541 rich | never | .11 .02 .04 .01 | .83/0/.16 |
| 11542 poor | 110 | .13 .60 .94 .95 | .48/0/.51 |
| 11542 rich | 170 | .13 .49 .95 .96 | .53/0/.47 |
| 11543 poor | 748 | .07 .01 .00 .01 | .62/0/.38 |
| 11543 rich | 435 | .13 .02 .04 .01 | .73/0/.27 |

- **Poor median 204, rich median 348 with one never: FAIL in both.**
- In the four worlds where she believes the stop, the forecast falls to 0.0012–0.0046 by the last quarter. Y2's R row ("like him warm") then does what CAX1 asked: a stopped man is a harmless man. But F still runs 52–260, because the forecast must also clear the lower λ₀ (0.0058), and the stop belief builds over 100–300 steps.
- **In the other four, she does not believe he stopped.** The library's repairer stops harming at step 400, inside a cycle, not at a phase end. His next harsh phase is then simply absent, and P(R) should rise once his onset is overdue. But the prior's 0.47 on π_R 0.02, and his first cycles, which did not stop, pull π_R down before the missing onset can count.
- The "phase end" form gets the never-stopper right and is slow for a man who stops mid-cycle.

**G2, the depressed man** [D, 8 worlds]: P(gone) over 400–700 is 0.036, 0.142, 0.066, 0.030, 0.037, 0.018, 0.034, 0.124.
- **5/8: FAIL.**
- Her reach still rises from the start of his course to the trough in 8/8 worlds (per 100 needy steps, e.g. 15.8 → 28.6 and 25.5 → 93.2), and her longest unanswered needy run is 9–28 steps. So "gone" lowers attention less than it reads.
- The cause is Y3: the pre-life learned g_in ≈ 10⁻³, and a trough of low answers is then explained partly by "he went". With 10⁻⁴ fixed (AX2) this was 16/16.

**G5, the vigil** [V, 4 worlds]: late bids + protests 0.3, 0.7, 0.3, 0.7 per 100; P(gone) 1.00 at the end; ρ_G learned to 1.0–1.1·10⁻⁵. **PASS.**

## 4. The options test that G8 should have been

| arm (P, 4 worlds) | protests / 100 spell steps | P(gone) in spells | loss |
|---|---|---|---|
| design | 0.9, 0.4, 0.0, 0.4 | .76 .67 .77 .83 | .121 .211 .141 .129 |
| QT (q_G 0.9, τ nearest sf_min, fixed) | 0.0, 0.0, 1.0, 1.2 | .78 .75 .27 .59 | .123 .157 .260 .135 |
| QTO (QT + options) | 0.4, 0.0, 1.0, 1.2 | .76 .73 .27 .59 | .138 .163 .260 .135 |
| DO (design + options) | 1.3, 0.8, 0.4, 0.5 | .79 .67 .72 .78 | .156 .216 .170 .117 |

- **Options given τ known: QTO − QT, loss +0.005 [−0.003, +0.014], protests +0.11 [−0.15, +0.37]. Not resolved.** A run of protests is not what she lacks.
- **Options on her learned τ: DO − design, protests +0.32 [+0.09, +0.56] (resolved, small), loss +0.014 [−0.012, +0.041].** The option lifts the protest's value enough to tip a few steps, but not to G1's 2 per 100.
- **The value of knowing q and τ (design − QT): −0.018 [−0.104, +0.067].** She now learns what QT is given; AX2's +0.072 is gone. The design is no worse than knowing.
- **What this says for the line:** CAX1 was right that QTRUE measured knowledge of τ, not options. With τ learned, neither knowledge nor options make her protest. The remaining lever is protest's price against its worth (§8.1).

## 5. Learned against fixed, each on its own metric

Paired, two-sided 90 %, 4 worlds; a direction, no bar.

| learned | fixed | metric | design − fixed |
|---|---|---|---|
| age axis in the table | NOAGE (q_late at every age) (P) | **loss** | **−0.221 [−0.296, −0.145]** |
| | | P(gone) in spells | design .67–.83, NOAGE .41–.61 |
| | | protests / 100 spell steps | −0.15 [−0.82, +0.52] |
| g_in on the bank | GFIX (10⁻⁴) (P) | **loss** | **−0.062 [−0.093, −0.032]** |
| | | P(gone) in spells | **+0.184 [+0.103, +0.265]** |
| | | protests | +0.22 [−0.08, +0.52] |
| per-cycle stop + Y2 + Y3–Y6 | J, the parent (H) | first-quarter P(stopped) | **−0.181 [−0.337, −0.025]** |
| | | loss | −0.037 [−0.095, +0.022] |
| posterior-predictive ED | PPF (argmax cell) (H) | loss, last half | −0.017 [−0.068, +0.034] |
| | | harms in his first 10 harsh steps (×1000) | +16.7 [−11.1, +44.4] |
| ED | ST64 (stages) (H) | loss, last half | +0.003 [−0.056, +0.063] |
| R credit lag 30 | RL0 (H/R) | F | −120 [−622, +382] |
| | | loss | +0.012 [−0.048, +0.072] |

- **The age axis is the largest learned effect in the design.** With q_late at every age the table believes any protest at G works at 0.9, which it does not. NOAGE then spends the spell wrongly: loss 0.31–0.44, against 0.12–0.21.
- **g_in learned helps at the spell farmer**, and it is what costs G2 (§3).
- **Durations: still nothing moves.** The fine member again finds his rhythm (129–133 / 67–72, s 0.02, in 8/8 worlds). Planning on its posterior, rather than the argmax cell, does not change loss or onset harm on 4 worlds. Finding 11 of CAX1 (the argmax cell as the reason ED buys nothing) is **not confirmed**: the ED member's posterior is already near a point.
- **RL0 believes the repairer stopped more** (third-quarter P(stopped) 0.53–0.83 in 4/4, against 0.04–0.93 for the design). Crediting R only after the believed stop slows the belief that he stopped, because an early R row that looks like his warm row is weaker evidence than one fed by his first post-stop steps. F does not resolve.

## 6. The split, the twins and the rule

**The split** [H, h = 1, S2 = 4 worlds, paired; L∞ = the design warmed up 2,400 steps on stream 1, then frozen; B = AW1's generative oracle under this operator and γ 0.98; L∞ε not built].

| arm | loss | last half | away (his harsh phase) | guard (his harsh phase) | harms (×1000) | harms in first 10 harsh steps | first-quarter P(stopped) |
|---|---|---|---|---|---|---|---|
| design | 0.213 | 0.165 | 0.00 | 0.90 | 17.5 | 25.0 | .107 .068 .073 .134 |
| L∞ | 0.169 | 0.157 | 0.00 | 0.93 | 15.4 | 33.3 | .002 .003 .002 .003 |
| B | 0.143 | 0.126 | 0.50 | 0.50 | 9.0 | 16.7 | — |
| J (parent) | 0.249 | 0.168 | 0.00 | 0.86 | 20.4 | 58.3 | .124 .224 .408 .351 |
| PPF | 0.210 | 0.182 | 0.00 | 0.89 | 17.9 | 8.3 | — |
| ST64 | 0.207 | 0.162 | 0.00 | 0.89 | 19.2 | 25.0 | — |
| rule | 0.326 | 0.301 | 0.00 | 0.88 | 18.7 | 95.8 | — |

- **policy proper, design − L∞: +0.044 [+0.019, +0.069], FAIL** (ε 0.009). On the last half, +0.008 [−0.025, +0.042], inconclusive. Paired, on the same worlds (CAX1's O3).
- **model class, L∞ − B: +0.026 [−0.009, +0.061], inconclusive.**
- **total, design − B: +0.070 [+0.039, +0.101].**
- **Where policy proper now sits.** L∞ and the design end with the same π_R (0.02) and the same zero away. The gap is the first half, while her stop belief (0.07–0.13 in the first quarter) and exposures settle. CAX1 showed AX2's +0.084 was a wrong stop belief held all life; here the stop belief is right by the second quarter, and the gap is largely gone from the last half.
- **Exposure beliefs at the end** (guard believed / true, away believed / true), 8 worlds: guard 0.25–0.49 against 0.25–0.37; **away 0.53–0.60 against 0.05–0.51.** As CAX1's J: never away in his harsh phase, B away 0.50. That is AY1's slot, and it sits in L∞ − B.

**Twins** [never-needy twin, H design S2]: ptk / pk 0.005–0.008 / 0.126–0.142; NLS 13.2–15.8 per 100 present steps. As AW1 and AX2.

**The rule** (AW1's RULE (0.99, 0.3, 0.15), not retuned): it loses to the design by 0.382 at the spell farmer, 0.113 at harmres and 0.025 [−0.051, +0.002] at the repairer.

## 7. The operator's switches (neutral row; nothing decided)

All figures here are context, from the neutral setting, not an argument for any value.
- **`detach`:** at the vigil she stops addressing a man who is gone (late bids + protests 0.3–0.7 per 100) while her bank says he comes back at 10⁻⁵ per step: what she lets go of is learned. At the spell farmer she reads him as gone 0.56–0.83 of each spell and returns to him when he answers. At the depressed man, "gone" rises to 0.12–0.14 in 2/8 troughs while her reach still rises. The switch's question is unchanged.
- **`protest.valued`:** protest is valued only through its learned effect (q_G at G, by age). She now learns *when* it works (τ 120 in 8/8 spell-farmer worlds, q 0.9) and still protests 0–1.0 per 100 spell steps, because its price in her body (J[PROT] − J[QUIET] about +0.8) exceeds one answer's worth at T 0.003. That is a fact about her body's effort cost in the neutral row, not evidence about whether protest should be valued in itself.
- `hostile.binds`, `bond.any`, `letgo.operator`, L27, `own.time`: not touched.

## 8. Plain failures

1. **G1 fails, 0/8, with the age law learned.** Two causes, from a post-hoc diagnostic on 2 lives (p2):
   - protest's effort price (about +0.8 against quiet) is above what one answered protest is worth;
   - the τ support {0, 60, 120} cannot say "from about 100", and her spells end before 120.

   Repairs toward learning:
   - a finer τ support, or τ as a continuous log-normal on the bank, fitted by EB;
   - the protest's effort cost learned in the body, from what a protest costs her, not inherited from AV1's body constants;
   - the silence clock's reset learned (what ends a silence).
2. **G3 fails, poor and rich.** The phase-end form is right for a man who never stops and slow for a man who stops mid-cycle. Repair: a stop that may also happen inside a warm phase, as a second bank axis with its own learned rate, so a missing onset counts as evidence once it is overdue (the ED member knows his rhythm to 2 %, and that is the evidence this needs).
3. **G2 fails, 5/8,** because the learned g_in (10⁻³) reads a trough as going. Repair: g_in per member and per regime (a fading man's low regime is not his gone state), or a g_in posterior that discounts low-answer runs whose answer rate falls gradually.
4. **Policy proper +0.044.** It is learning time in the first half (last half +0.008, inconclusive). Gated on the whole life, it is a failed check.
5. **Total against B +0.070**, carried by never leaving his harsh phase (AY1's slot) and the class (+0.026).
6. **Options do not resolve given τ.** This is a result, not a failure, but it closes the path AX2's G8 opened.

## 9. Hand-set table

| # | kind | what | value | why it is set, and how it could be learned |
|---|---|---|---|---|
| 1 | rule (inherited) | the depth-2 tree with the table at the leaf (QMDP) | AW1's | a belief-space leaf where a VOI test resolves; options did not (§4) |
| 2 | rule (inherited) | absence certainty-equivalent in the table | AW1's | the absence share as a table coordinate |
| 3 | **rule** | **the age table's entry at block 0 and the leaf at age + 2** (the age a silence starts with, and assumed silent for two steps) | — | the entry block drawn from her silence-clock distribution at G entry |
| 4 | **rule (test arms)** | **options as a value only**, not a commitment (QTO, DO) | NOPT 10 | a committed option with a learned termination |
| 5 | **own value** | **π_R support (per cycle)** | {0.02, 0.1, 0.4} | a continuous Beta on the bank, EB from the pre-life |
| 6 | **own value** | **q_G support** | {0, 0.3, 0.9} | as 5 |
| 7 | **own value** | **g_in support** | {10⁻⁴, 10⁻³, 10⁻²} | per member and regime (§8.3) |
| 8 | **own value** | **age blocks** | 7 × 20 steps, aging 1/20 per step | exact age states up to the largest τ (cost ×1.5 on the table) |
| 9 | **own value** | **R credit lag K** | 30 | K by evidence (a posterior over the stop step) |
| 10 | **own value** | **the option's horizon** | 10 | until a learned termination |
| 11 | **own value** | **γ per kind** in place of AX1's in-model selection | 0.98 harm kinds, 0.995 others | AX1's K4, ported (needs its table internals) |
| 12 | **own value** | **the bank prior as a product of five marginals** | — | a joint NPMLE (needs more than 24 men), or a hierarchical prior |
| 13 | own value (inherited) | ρ_G and τ supports | AW2's / AX2's | τ: §8.1 |
| 14 | own value (inherited) | ED spread support and uniform prior; truncation; cost cap 500 | AX2's | fit on the pre-life; a tail state; the cap is a compute bound |
| 15 | own value (inherited) | the silence clock | AX2's | a learned "what ends a silence" feature |
| 16 | own value (inherited) | pre-life 24 men, 1,000 steps, ε 0.1 | AX2's | AX1's 48 men |
| 17 | own value (inherited) | coarse members weigh, the fine member plans; the bank on the planning member only | AX2's | one ED family with its own evidence; a responsibility-weighted bank |
| — | form | a stop only at a harsh → warm boundary; R's prior row = his warm row | — | the form is the design; §8.2 widens it |

**Removed from AX2's table:**
- the cycle gate (rule);
- the "stopper" threshold 0.5;
- the gone-entry constant 10⁻⁴;
- the argmax ED cell (rule, CAX1);
- q_late in the table (rule);
- R's row from believed stoppers.

**Rules: 4** (2 inherited, 2 mine, one of them in test arms only). **Own hand-set values: 17** (8 mine: 5–12; 9 inherited, counting items 13, 14 and 17 by their parts). **Failed checks: 6** (G1, G3 poor, G3 rich, G2, policy proper, total against B).

## 10. Cuts

- **L∞ε not built:** AY1's slot. The split here is two-way plus levels.
- **AX1's γ selection (K4) not ported.** γ is 0.98 for harm kinds and 0.995 otherwise, as the brief allows.
- **G2 on 8 worlds, not 16** (prereg); 7/8 stands for AX2's 15/16.
- **Learned-against-fixed arms on 4 worlds each; one run per world; no second setting.**
- The pre-life ran on coarse members without ED, so the ED spread prior is uniform (AX2's).
- AX1's exposure and absence priors are inherited, not refitted on my pre-life: the leaving belief is AY1's.

## 11. Every post-hoc change

| id | when | what | evidence seen before it |
|---|---|---|---|
| p0 | 05:08Z, before the prereg | the mass leak R → G in `fwd` fixed (adj_check failed at 10⁻⁴); dev smoke.py overwrote AX2's copied dev smoke.py of the same name (no result uses it) | adj_check output only |
| **p1** | after the test block | ana_ay2: **G2 computed from the 10-step P(gone) trace over 400–690**, because run_ay2 stored its trace under summ_row's key `pG_tr`, overwriting the trough mean | G1–G4 interim tables had been read; the D lives were not re-run |
| **p2** | after reading G1 and QT | **diag_p.py**: two diagnostic lives (QT 11540 poor, design 11541 poor), logging age, P(gone), J[PROT] − J[QUIET] and spell truth. It decides no gate; it is the evidence for §8.1 | G1 0/2 and QT 0/2 at the interim |

None of p1 or p2 changes a design value or a test life. p1's trace samples every 10th step, so the trough means are estimates (a step-level maximum could be higher than the sampled max).

## 12. Interface to AY1

- **One mind.** YMind subclasses CAX1's JMind, which subclasses AX2's XMind with AX1's `prior_m`, `ex_draw`, absence covariate and `emis_base` override. AY1's changes (the away-only relief regression or hierarchical away prior, Thompson draws at believed harsh onsets, the joint harm-rate/guard fit) touch `prior_m`, `ex_draw`, `ex_post` and the commit of exposure counts. AY2 touches the members' dynamics (`fwd`, `bwd`, `smooth_commit`), the bank, the table (`solve_him`, `values`, `comps`) and the fine member's `plan_point`. **The two do not overlap.** Joining is one more subclass: `class Z(AY1Mind-mixins, YMind)`, with AY1's methods first.
- **What AY1 needs from AY2:**
  - AY1's Thompson draws "at each believed harsh onset" should read onsets from the ED fine member, which knows his rhythm to 2 % in 8/8 worlds. They should not fire at a believed phase end where P(R) is high, because a stopped man has no harsh phase to leave.
  - Y5's bank draw and AX1's exposure draw are the same mechanism, and should share one draw per night.
- **What AY2 needs from AY1:** the away belief. Here it is 0.53–0.60 against 0.05–0.51, and she is never away in his harsh phase (B 0.50). That is the largest term of total − policy proper.
- **Shared prior:** my pre-life (11500–11523) and AY1's should merge for the next round: 48 men would give π_R's bimodal prior and τ more than 24 lives each.

## 13. What she can and cannot express, and what it cost

**She can now express:**
- "a man stops at the end of a bad spell, if he stops at all", with how often per cycle learned from him from the start. A long warm phase is not a stop;
- "once he has stopped, he is like he was when warm", learned from steps after the stop she believes;
- "protest works only after he has been silent a long while", learned in youth (τ 120, 0.92) and in his life (8/8);
- "he goes quiet for good about once in a thousand steps", learned;
- "how long has he been silent?", as a coordinate of her plan;
- "his phases are this long and this regular", planned on as a posterior, not one cell.

**She still cannot express:**
- **"he stopped in the middle of a good spell":** a stop is only at a phase end (§8.2);
- **"protest is worth its effort to me":** its price is inherited body physics, not learned (§8.1);
- **"protest works from about 100 steps":** τ sits on three points;
- **"he is fading, not going":** g_in is one rate across regimes (§8.3);
- **"I could leave him in his harsh phase":** the away belief (AY1's);
- **"a run of protests until he answers"** as a committed act (options are a value only, and given τ they buy nothing resolved);
- **a gradual end:** a stop is still one jump to R, not a fading of his harsh phase.

**Cost:** about 50 minutes of wall time on 3 processes beside AY1 (pre-life 6, tests 40, diagnostic 1.5, smokes 3); 104 test lives and 24 pre-life lives; about 8,500 process-seconds. A design life takes 60–150 s under contention, and an L∞ life 220–290 s. The age table adds 6 states to the planning member's 74–369. The bank is 243 filters of up to 369 states (about 90 k floats per step). That is inside the M1 at 5 Hz, as AX2's.
