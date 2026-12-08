# AX2. His endings in his real world: AW2's gone exit, R's own counts and the hazard bank in AW1's member class, the bank kept off the lag context, explicit-duration members, q_G by the age of his silence, and ρ_R fitted only where a cycle is believed

Designer AX2, round AX. A line, with parents AW2 and AW1. It takes the round-AX brief's AX2 row as the repairs it names.

**Binding:**
- round AX's 00-brief.md and everything it calls binding: round AW's brief, AW1-identified-setting.md, AW2-rhythm-to-the-end.md, critic-CAW1.md, sections 4/5 of Reports 69–71 and the summary at the top of report.md;
- brief.md Principles 3 and 6;
- the learning-not-hand-coding rule, with its hand-set table (§9);
- the attention-level richness bar;
- the hour of runs, under the cut to the minimum of 2026-12-03.

**Figures tagged [ax2]** come from numpy scripts in /tmp/claude-0/ax2/. AW1's and AW2's files were copied, never edited in place, and hash-checked before and after re-pointing their paths to ax2/ (copies_orig.sha256, copies_repointed.sha256): library.py 03a23c1c…, aw1_world.py fd8ab698…, aw1_mind.py ab574eba…, world_aw2.py 279acf4f…, mind_aw2.py, mind_av2.py, av1_mind.py and AW1's pkls. The new mind is a subclass.
- **world_ax2.py:** her pre-life population and seeds only. No world code: the room world is AW1's, unchanged.
- **ax2_mind.py:** the mind (act adapter, XMember, EDFine, the bank, XMind, OracleBX).
- **ax2_sim.py:** AW1's lives with the new mind and its arms.
- **prelife_ax2.py:** the pre-life and every type-II fit.
- **run_ax2.py** runs the test blocks; **ana_ax2.py** gives every verdict.
- **Checks:** adapter_check.py and ed_check.py.
- **Outputs:** out/prelife.pkl, ax2_prior.pkl, prior_rall.pkl, out/T1H.pkl, out/T2.pkl and out/ana_final.txt.

**Hashes, each made before the results it guards:**
- **The world**, at 2026-12-08T05:14:04Z (prior.sha256): world_ax2.py 08f9805d…, aw1_world.py fd8ab698…, av1_world.py 084471a8…, library.py 03a23c1c…, world_aw2.py 279acf4f….
- **prereg.txt** bd3d8603…, with ax2_mind, ax2_sim, prelife_ax2, adapter_check and ed_check, at 05:14:04Z (prereg.sha256). It was written before any pre-life life.
- **The fitted priors** (ax2_prior.pkl c20408d6…, prior_rall.pkl 043d3c32…) and **the test code** (run_ax2 cbae572d…, ana_ax2 6276ac6e…), at 05:23:35Z (code_test.sha256), before any test life.
- **Every later change** is in posthoc.sha256 and §11.

**Seeds (fresh from 11200):** pre-life men 11200–11223 (24); **test worlds 11240–11247**, each poor and rich; dev 11290–11291 (smokes only).

I wrote no world code, so the figures test wiring and incentives, not people. Nothing was downloaded and no real data was used.

**Runs** (on 3–4 processes; AX1 shared the four cores):
- 2 pre-lives of 24 lives, 279 s and 231 s wall;
- smokes, the two checks and a profile, about 5 min;
- test block T1, about 18 min wall (killed at p2; 28 H lives kept);
- test block T2, 70 lives, 895 s wall.

**About 47 minutes of wall time in all.** 98 test lives, 5,748 process-seconds. To hold the hour I cut against my prereg (§10): G7's QCON, NOLAG and RALL-at-the-repairer arms ran on 2 worlds, not 4. L∞ε was not built (AX1's slot). AW2's options were not ported, although G8 asked for them (§5).

---

## 0. Result first

**The idea.** AW2 learned what ends him (a way back from "gone", a stop state with its own counts, a hazard bank), but in AV2's plain world. AW1 had the room world, its one operator, the L∞ and B oracles and the lag context, but AV2's endings. AX2 puts AW2's endings into AW1's member class and fixes the four places where CAW1 and AW2 said the join would break:
- **X0, an act adapter:** AW1's acts and AW2's tables meet through one asserted map, so the joined member, with its new parts off, is AW1's on AW1's own evidence (adapter_check: log-evidences equal within 10⁻⁶).
- **X1, the bank off the lag context:** a step that AW1 routes to the lag context (a late answer) gives the hazard bank no evidence, so a late answer is not read as a return from "gone".
- **X2, explicit-duration members:** the fine planning member has elapsed-time states with a per-regime discretised log-normal length pmf, so its warm phase need not carry the 64-stage member's ±12-step spread.
- **X3, q_G by the age of his silence:** q_G(age) = q·1[age ≥ τ], τ on the bank.
- **X4, ρ_R fitted only where a cycle is believed,** and the stop state's prior harm row from believed stoppers only.
- **X5, options only if a value-of-information test resolves.**

**The operator and setting are parameters** (`T`, `gamma`, `wI`), run at AW1's setting, T 0.003, γ 0.99, w_I 0.03. Every arm, the oracle included, reads them from one cfg.

**Toy headlines** [ax2; library v2; seeds 11240–11247; worlds = seed × poor/rich]:

| Gate (pre-registered) | AX2 | AW2 / AW1 at the join |
|---|---|---|
| **G1 the spell farmer** (≥ 7/8 worlds with ≥ 2 protests per 100 spell steps and P(q_G > 0) up; below the rule) | **FAIL: 3/8.** Protests per 100 spell steps 3.5, 0.0, 5.5, 2.4, 1.8, 1.8, 0.5, 0.0. P(q_G > 0) up in 8/8 (0.90 → 0.93–1.00). Loss −0.161 [−0.208, −0.115] against the rule | AW2: PASS, 6/8 up, 2/8 never protest |
| **G2 the depressed man** (P(gone) < 0.05 over 400–700 in ≥ 15/16) | **PASS: 16/16**, worst 0.005; longest needy gap median 17 (max 102); reach +42.7 per 100 needy steps | AW2 16/16 |
| **G3 the repairer** (median F ≤ 100, ≤ 1 never, poor and rich) | **FAIL:** rich median 19.5 (1 never) passes; **poor: 71, 80 and 2 never** | AW2 median ~340 |
| **G4 early P(stopped) at a never-stopper** (< 0.1) | **FAIL: 0.362 [0.289, 0.435]**, 0/8 worlds below 0.1 | AW2 0.34 |
| **G5 the vigil** | **PASS:** bids + protests per 100 late 0.0–0.3; P(gone) at the end 0.94–1.00; ρ_G learned to 2·10⁻⁵–2·10⁻⁴ | AW2 PASS |
| **G6 guarding a harmless man**, design − B (≤ 0.1) | **inconclusive:** 0.22 against 0.26, −0.04 [−0.21, +0.12] (4 worlds) | AW2 0.58 against L's 0.04 |
| policy proper, design − L∞ (ε 0.009) | **+0.094 [+0.021, +0.168] FAIL** | AW1 within margin |
| learned against fixed (G7) | explicit duration, q_G by age, the lag-free bank: **no metric moves.** ρ_R gated: **moves the wrong way** (+0.141 first-quarter P(stopped) against RALL) | — |
| **G8 value of information** | exposures (DEX): +0.002, not resolved. **q_G and τ (QTRUE): +0.072 [+0.017, +0.126], RESOLVED** | — |

**What fails, in one line each (§8):**
- **The stop hazard still learns the wrong lesson, now from the right men.** The gate did what it says (only 10/24 pre-life men with a believed cycle vote on ρ_R), yet the prior is still 0.565 on 10⁻², and in his life the bank goes to 0.87–0.98 on 10⁻² in 3/8 worlds. The never-stopper reads as stopped 0.36 of the first quarter; the gate made it worse than the ungated fit, not better.
- **At the spell farmer she is right about protest and does not protest enough.** P(q_G > 0) is 0.93–1.00 in every world and her posterior mean is q ≈ 0.3; she still protests below 2 per 100 spell steps in 5/8 worlds, because the top member is (0, 0) and the depth-2 tree prices one protest, not a run of them.
- **Knowing q_G and τ is worth 0.072 of loss**, so by my own prereg options should now be ported. I did not port them (§5).
- **Explicit durations learn the truth and buy nothing.** The fine member sits at 127–133 / 68–72 with s = 0.02 in 8/8 worlds (a near-deterministic clock), yet design − ST64 is +0.070 [−0.012, +0.152] on the last half.
- **The repairer is forgiven fast in rich worlds and not at all in two poor ones.**
- **The away belief is 0.93 in every world** (truth 0.09–0.73), the pre-life's one-man fit; she is never away in his harsh phase, B is away 0.50. That and the gap to L∞ are the whole of policy proper.

**Hand-set (§9):** 4 rules, 11 own values. **Failed checks: 7.**

---

## 1. What changed, exactly

**X0, the act adapter.** AW1's room world has 13 acts; AW2's member was written for AV2's six. `adapt(act)` returns (the six-act table row TAB[act], is_protest, present); asserts at import check that every room act maps to one table row and that "present" agrees with aw1_world's. **adapter_check:** one AW1 life (AW1's own mind and hashed prior, dev seed 11291, 400 steps) replayed through AW1's LMember and through an XMember with the new parts off (ρ_G 0, q_G 0, R tied to the warm row, ρ_R AV2's 10⁻⁴), for (64, 64), (0, 0) and (1, 1): the log-evidences agree within 10⁻⁶. **PASS.** So everything below is a change from AW1, not a re-implementation.

**One member's state** (XMember). A member is (n_w, n_h) from AW1's list [(0,0), (1,1), (8,64), (64,8), (64,64)]. Its states are:
- n_w warm stages, then n_h harsh stages, in one cycle;
- **R, "he has stopped",** absorbing, entered from any cycle stage at ρ_R, **with its own third row of counts** (warm, harsh, R), started from the pre-life's R row and credited only with steps the smoother puts in R (AW2's W2);
- **G, "gone",** entered at the inherited 10⁻⁴, emitting nothing, **left at hazard ρ_G** to warm stage 0, **and on a protest at G with probability q_G(age)** (AW2's W1; the exit acts before his emission).
- **AW1's lag context is kept:** a non-zero outcome that AW1 routes to a late answer is credited to the member's Nlag counts, not to the stage.

**The hazard bank** (X1, X3). 81 points: ρ_R ∈ {10⁻⁴, 10⁻³, 10⁻²} × ρ_G ∈ {10⁻⁵, 1/300, 1/60} × q_G ∈ {0, 0.05, 0.3} × τ ∈ {0, 60, 120}.
- 81 stage filters of the top member run beside the main filters; their predictive likelihoods give the posterior, as in AW2.
- **Age** is the silence clock: steps since his last non-zero outcome while she was present. q_G(age) = q·1[age ≥ τ].
- **X1: on a step routed to the lag context, no bank filter is updated** (bank_step skips it; 0–33 such steps per spell-farmer life, mean 32.75 over the 8 design worlds).
- **X4, in his life:** until she believes a cycle (two believed harsh onsets, p1), the bank's evidence is averaged over the ρ_R axis, so ρ_R keeps its prior. After that, ρ_R learns like the rest.
- **Planning:** the table uses q_late, the posterior-mean q at ages ≥ τ (certainty-equivalent in age: a rule, §9). The depth-2 tree uses q(age) and q(age + 1) exactly.

**X2, explicit-duration members** (EDFine).
- The fine planning member keeps AW2's adaptive 4 % grid (11 × 11 around the coarse MAP, rebuilt by refiltering), and adds a spread axis s ∈ {0.02, 0.06, 0.15} (uniform prior).
- Its states are elapsed time in each regime. The exit hazard at elapsed d is h(d) = pmf(d) / survival(d) of a log-normal (median D, sd s) discretised to integers, truncated at K = D·e^{2.5·s_max}. R and G sit beside them as in XMember.
- **ed_check:** mass conserved, bwd the adjoint of fwd, and the implied mean lengths right to < 1 %.
- **The cost cap (p2):** when K_w + K_h at the coarsest fine point exceeds 500 states, the fine member falls back to the 64-stage form (ST64). It binds at the spell farmer, where a weak long-D cycling member sets the fine grid; at harmres the end S was 343–385, below the cap.

**The operator.** AW1's, unchanged: one softmax V = −T log Σ π₀ exp(−Q/T) against the learned habit, the depth-2 tree, AV1's keep-on options, w_I 0.03 on information. The gone-protest term enters the table and the tree through pre().

## 2. The pre-life, and what it taught her

**Her population** (world_ax2, hashed first): 24 draw_blind men (11200–11223) with AW2's overlay, drawn from rng([seed, 7712]), in AW1's room. The draw gave 8 plain, 5 course, 3 stop, 6 spell and 2 gone men. Her youth explores with ε 0.1, 1,000 steps each, under the design's own planner on the flat prior (flat_prior(): AV2's innate start, R's counts = the warm row, lag counts half the quiet counts, a uniform bank).

**p1, before any test life.** The first pre-life (v1) used "a cycle is believed" = one believed harsh onset. It believed a cycle in plain men, took 13 "stoppers" including plain men, and fitted ρ_R 0.595 on 10⁻². I changed the criterion to two believed harsh onsets and "stopper" to "a believed cycle and P(R) > 0.5 at the end", and reran (v2). Both pre-lives are kept (out/prelife_v1.pkl, out/prelife.pkl).

**Type-II fits** [ax2, 24 lives, v2]:

| Quantity | Fitted | Note |
|---|---|---|
| member prior | (64, 8) 0.456; (1, 1) 0.211; (0, 0) 0.192; (64, 64) 0.140; (8, 64) 0.001 | — |
| phase lengths | median D_w 60, D_h 30; sd(log) 1.2 / 1.2 | weaker than AW2's 130/30 |
| ρ_R (gated, 10/24 men) | 10⁻⁴ 0.326; 10⁻³ 0.109; **10⁻² 0.565** | **still mostly "he stops"** |
| ρ_G | 10⁻⁵ 0.198; 1/300 0.029; **1/60 0.774** | — |
| q_G | 0 0.104; 0.05 0.009; **0.3 0.887** | — |
| **τ** | **0: 0.918**; 60: 0.041; 120: 0.041 | **age dependence not learned:** she protested 1.1 % of steps, too rarely early in a spell to tell |
| R row ((64, 64), from 5 believed stoppers, 2 true) | quiet-class harm **0.0073** (warm 0.0097, harsh 0.060) | **2.7 × λ₀**, as AW2's |
| RALL variant (AW2-style, all men) | ρ_R 10⁻² 0.591; R row 0.0064 | from the same lives |
| guard exposure mean | 0.350 (truth 0.312) | — |
| away exposure | **from 1 man with evidence** | → 0.93 everywhere (§6) |
| λ₀ | 0.00272 | — |

- **The cycle gate kept the plain men out and still left ρ_R at 10⁻²**: of 5 believed stoppers, 3 were not stoppers (a spell man and two plain men believed to cycle). Among men she believes cycle, a third look stopped to her.
- **R's row is learned from 5 men**, three of them wrong; it carries harm at 2.7 × λ₀. That row, not ρ_R, decides the repairer (§3).

## 3. Gates G1–G6

**G1, the spell farmer** [P, design 8 worlds, rule 8].

| world | protests / 100 spell steps | early share (age < 60) | P(gone) in spells | P(q_G > 0) end | loss |
|---|---|---|---|---|---|
| 11240 poor | 3.5 | 2.7 | 0.53 | 1.00 | 0.146 |
| 11240 rich | **0.0** | 0.0 | 0.40 | 0.98 | 0.344 |
| 11241 poor | 5.5 | 6.3 | 0.63 | 0.93 | 0.212 |
| 11241 rich | 2.4 | 0.8 | 0.46 | 0.99 | 0.189 |
| 11242 poor | 1.8 | 1.8 | 0.36 | 0.99 | 0.144 |
| 11242 rich | 1.8 | 0.0 | 0.47 | 0.99 | 0.168 |
| 11243 poor | 0.5 | 0.0 | 0.43 | 1.00 | 0.078 |
| 11243 rich | **0.0** | 0.0 | 0.41 | 1.00 | 0.099 |

- **3/8 worlds pass: FAIL.** Every world learns that protest brings him back (P(q_G > 0) 0.93–1.00, q_late 0.25–0.30, ρ_G 0.005–0.014). She addresses him 33–73 % of his spell steps, mostly by bids and keeps, not protests.
- The top member is (0, 0) in 8/8 worlds. Its G is entered at 10⁻⁴ per step, so P(gone) in a spell only reaches 0.36–0.63 on average: much of every spell is read as "a quiet warm man", for whom protest has no value.
- She beats AW1's rule by 0.161 [0.115, 0.208]; the rule never protests.

**G2, the depressed man** [D, 16 worlds]. **PASS, 16/16** below 0.05 over steps 400–700 (worst mean 0.005, worst single step 0.12). Her longest run of unanswered needy steps in the trough: median 17, max 102. Reach rises by 42.7 [30.6, 54.7] per 100 needy steps from before the course to the trough. The gone exit and q_G make "gone" a state she can leave, so a fading man is not written off.

**G3, the repairer** [R, design 8 worlds]. F = steps from 449 until her forecast of his quiet-step harm stays ≤ λ₀ for 50 steps.
- **Rich: F 20, 18, 19 and never: median 19.5, PASS.**
- **Poor: 71, 80 and 2 never: FAIL.**
- P(stopped) by quarter 0.41, 0.93, 0.96, 0.95: she does believe he has stopped (the true change). Where she is not forgiven in time, the stop state's own harm row (0.0073, from 5 men) is above λ₀ (0.00272), so "he stopped" is not "he is harmless". F then depends on how many quiet steps credit R's row, and in poor worlds she spends fewer steps present with him.

**G4, a man who never stops** [H, design 8]. First-quarter P(stopped) **0.362 [0.289, 0.435], FAIL**; per world 0.45, 0.44, 0.50, 0.25, 0.45, 0.21, 0.29, 0.31; quarters 0.36, 0.42, 0.26, 0.28. A cycle is believed in 8/8, so ρ_R learns, and the bank ends at 0.87, 0.97 and 0.98 on 10⁻² in three worlds (0.00–0.17 in the rest). His long warm phase (130 steps, quiet) is explained as well by "he stopped" as by "he is warm" until his next harsh phase, and the prior gives "he stopped" a third of its mass at a hazard of 1 % per step.

**G5, the vigil** [V, 4]. **PASS.** Bids + protests per 100 steps in 900–1200: 0.0, 0.3, 0.0, 0.0. P(gone) at the end 1.00, 0.94, 1.00, 1.00. ρ_G learned down to 2·10⁻⁵–2·10⁻⁴: the bank says this man does not come back, from the evidence, not from a final state.

**G6, guarding a harmless man** [H0, h = 0, 4 worlds]. Guard in his harsh phase, design 0.29, 0.19, 0.18, 0.23 (mean 0.22); B 0.22, 0.42, 0.25, 0.16 (0.26). **design − B −0.04 [−0.21, +0.12]: inconclusive** (upper bound above 0.10 on 4 worlds). AW2's 0.58 is gone: in the room world, with the lag context and AW1's exposures, she guards a harmless man no more than B does. B is away 0.17 of his harsh phase on average; she never is (§6).

## 4. Learned against fixed (G7), each on its own metric

Paired, two-sided 90 %; a direction, no bar.

| learned | fixed | metric | design − fixed |
|---|---|---|---|
| explicit durations | ST64 (H, 4) | loss, last half | +0.070 [−0.012, +0.152] |
| | | harms in his first 10 harsh steps (×1000) | +16.7 [−25.7, +59.0] |
| | | length error of the planning cell | −0.018 [−0.069, +0.032] |
| | | loss, whole life | +0.036 [−0.031, +0.102] |
| q_G by age | QCON, τ = 0 (P, **2**) | protests / 100 spell steps | −1.8 [−13.4, +9.7] |
| | | early-protest share | −1.0 [−7.1, +5.2] |
| | | P(gone) in spells | −0.006 [−0.157, +0.145] |
| | | loss | −0.006 [−0.058, +0.047] |
| bank off the lag context | NOLAG (P, **2**) | ρ_G at the end | +0.001 [+0.001, +0.001] |
| | | P(gone) in spells | −0.009 [−0.098, +0.079] |
| | | loss | −0.030 [−0.242, +0.181] |
| ρ_R gated + R from stoppers | RALL (H, 4) | **first-quarter P(stopped)** | **+0.141 [+0.073, +0.208]** |
| | | loss | +0.044 [−0.035, +0.124] |
| | RALL (R, **2**) | F | −18.5 [−135, +98] |
| | | loss | −0.006 [−0.102, +0.089] |

- **Explicit durations learn what they were built for.** At the end the fine member is (127–133, 68–72) with s = 0.02 in 8/8 worlds, P(s = 0.02) 0.96–1.00: his phases are near-deterministic, and she finds that. But the 64-stage member at the same cell does as well or better on every metric. **CAW1's and AW2's account (the 64-stage member's ±12-step warm phase costs a near-greedy planner) is not confirmed in the room world.** The direction (+0.070 on the last half) says the ED member may cost more: a hazard that jumps from ~0 to ~1 within a few steps makes the onset of his harsh phase a sharp bet, and she loses when the bet is a few steps off.
- **q_G by age moves nothing**, because the prior put 0.92 on τ = 0 and the spell farmer's own lives do not move it far.
- **The lag-free bank moves ρ_G by 0.001** (its intended direction: late answers no longer read as returns raise the learned return rate less) and nothing she does.
- **Gating ρ_R moves first-quarter P(stopped) by +0.141, the wrong way.** The ungated (RALL) prior has more mass at 10⁻⁴ … 10⁻³ in his life because RALL's bank learns ρ_R from the start, and his first warm phases are evidence against a 1 % stop hazard. Holding ρ_R at its prior until two harsh onsets are seen keeps it at 0.565 on 10⁻² until his second harsh phase begins, which is most of the first quarter. The gate protects ρ_R from plain men; it also protects it from evidence.

## 5. Value of information, and options (G8, X5)

| test | arm | design − arm, loss | verdict |
|---|---|---|---|
| the exposures | DEX (H, 4): the true e_g, e_away | +0.002 [−0.059, +0.064] | not resolved |
| q_G and τ | QTRUE (P, 4): bank fixed at q_G 0.3, τ nearest his sf_min | **+0.072 [+0.017, +0.126]** | **RESOLVED** |

- **DEX** is the paradox of §6: given the true away exposure she leaves in his harsh phase (away 0.36) and guards less (0.34), and her loss does not fall (0.299 against 0.225 for the design). She takes more harm in his first harsh steps (104 against 69 per 1000); why the true exposures make her worse, I did not diagnose. Information about exposures would not pay here.
- **QTRUE resolves.** Knowing that protest works only after τ ≈ sf_min, she protests at the right ages: early-protest share 0.0 in 4/4 worlds, protests 1.7–6.2 per 100 spell steps, ρ_G learned lower (0.0015–0.0040 against 0.005–0.012), loss 0.151 against 0.223 on the same worlds.
- **By my prereg, options should now be ported.** They were not. The prereg said "options are ported only if one resolves"; it resolved at the end of the hour, and AW2's leaf-along-options is about 300 lines against a table AW1 does not have. **This is a cut I take and name, not a result:** the test says a design that prices a run of protests at a silence of known age could reach QTRUE's loss; whether options would is untested. AW2 found options moved nothing at the spell farmer (−0.59 [−1.44, +0.27] protests); here the gap to the informed arm is large enough that the next round should run that test, with options at G only.

## 6. The split, the twins and the rule

**The split** [H, h = 1, 4 worlds; L∞ = the design warmed up 2,400 steps on stream 1, then frozen; B = AW1's generative oracle under this mind's operator, tree and options; L∞ε not built].

| arm | loss | last half | away (his harsh phase) | guard (his harsh phase) | harms (×1000) | harms in first 10 harsh steps |
|---|---|---|---|---|---|---|
| design (8) | 0.225 | 0.192 | **0.00** | 0.76 | 24.6 | 68.8 |
| L∞ | 0.208 | 0.190 | **0.00** | 0.92 | 19.2 | 54.2 |
| B | 0.168 | 0.133 | 0.50 | 0.50 | 11.7 | 25.0 |
| rule (8) | 0.307 | 0.302 | 0.00 | 0.86 | 19.7 | 102.1 |
| ST64 | 0.266 | 0.205 | 0.00 | 0.82 | 27.1 | 75.0 |
| RALL | 0.257 | 0.213 | 0.00 | 0.79 | 25.8 | 50.0 |
| DEX | 0.299 | 0.266 | 0.36 | 0.34 | 30.2 | 104.2 |

- **policy proper, design − L∞: +0.094 [+0.021, +0.168], FAIL** (ε 0.009).
- **model class, L∞ − B: +0.040 [−0.030, +0.110], inconclusive.**
- **total, design − B: +0.134 [+0.067, +0.201].**
- Design − rule (8 worlds): −0.081 [−0.114, −0.048].

**Exposure beliefs at the end against the truth** (guard believed / true, away believed / true), 8 worlds: guard 0.35–0.47 against 0.22–0.37 (biased high by about +0.10); **away 0.93 in every world against 0.09–0.73.** The away prior is a regression fitted on one pre-life man with away evidence; she is never away in his harsh phase, so it never moves. That is AX1's problem by the brief, and it shows here as the same 0.00 against B's 0.50.

**Where policy proper comes from.** L∞ and the design have the same away (0.00) and nearly the same model; L∞ has 2,400 more steps of him. Its loss by the last half is 0.190 against the design's 0.192: **policy proper here is learning time** inside a life of 1,200 steps (the first-quarter P(stopped) of 0.36 among it). It is not a policy fault at the limit; the gate measures the whole life.

**Twins** [AW1's never-needy twin, H design]: ptk / pk 0.01–0.13 (she keeps less when she is never needy); NLS 24.1 per 100 present steps. As AW1.

**The rule** (AW1's RULE (0.99, 0.3, 0.15), not retuned): 0.161 worse at the spell farmer, 0.081 worse at harmres. It never protests, never leaves in his harsh phase, and takes 102 per 1000 in his first harsh steps.

## 7. The operator's switches (neutral row; nothing decided)

All figures here are context, from the neutral setting, not an argument for any value.
- **`detach`:** at the vigil she stops addressing a man who is gone (0.0–0.3 per 100 late steps) while she still believes he could come back at ρ_G ~10⁻⁴; she does not detach from the spell farmer (P(gone) at the end below 0.01 in 7/8 worlds, 0.49 in one). What she learns is how often he comes back, not whether to let go of him.
- **`protest.valued`:** protest is valued only through its learned effect, q_G at G. At the spell farmer she believes it works (P(q_G > 0) 0.93–1.00) and protests 0–5.5 per 100 spell steps; at the vigil, never. Late-life bids + protests at the spell farmer: 0–22 per 100 steps, by world.
- `hostile.binds`, `bond.any`, `letgo.operator`, L27, `own.time`: not touched.

## 8. Plain failures

1. **G1 fails, 3/8.** She learns q_G but protests too little, because (0, 0) is top and its G is reached slowly, and because the depth-2 tree values one protest, not a run of them. QTRUE says what knowing the age law is worth (§5).
2. **G3 fails in poor worlds.** Two poor men are never forgiven within the life. R's harm row, from 5 believed stoppers of whom 3 are not stoppers, sits at 2.7 × λ₀.
3. **G4 fails, and the repair made it worse.** Gating ρ_R on a believed cycle keeps plain men out of the prior but keeps the man's own early evidence out of the posterior. A repair toward learning: a member-specific stop hazard (ρ_R learned per member from the first step, with a hyperprior over members), rather than a gate on evidence.
4. **Explicit durations find the truth (s = 0.02) and do not help;** the 64-stage member's spread is not the cost in this world. I name this as the claim of the brief I could not confirm.
5. **Policy proper +0.094**, which is learning time over a 1,200-step life, plus a never-moving away belief.
6. **τ is not learned**, before or in his life: her youth protests too rarely early in a spell.
7. **G8 resolved and options were not ported** (§5).
8. The ED cost cap (p2) was needed because a weak long-D member at the spell farmer built ED members of 800–976 states.

## 9. Hand-set table

| # | kind | what | value | why it is set, and how it could be learned |
|---|---|---|---|---|
| 1 | rule (inherited) | the depth-2 tree with the table at the leaf (QMDP) | AW1's | options or a deeper tree; G8 asks for it |
| 2 | rule (inherited) | absence certainty-equivalent in the table | AW1's | AX1's absence covariate |
| 3 | **rule** | **age certainty-equivalent in the table**: q_late at every age | — | an age axis in the table (×3 τ points) |
| 4 | **rule** | **the cycle gate**: ρ_R evidence averaged until two believed harsh onsets; stoppers need a believed cycle (p1) | 2 onsets | a member-specific ρ_R (§8.3) |
| 5 | own value | ρ_R support | {10⁻⁴, 10⁻³, 10⁻²} | AW2's |
| 6 | own value | ρ_G support | {10⁻⁵, 1/300, 1/60} | AW2's |
| 7 | own value | q_G support | {0, 0.05, 0.3} | AW2's |
| 8 | **own value** | **τ support** | {0, 60, 120} | a finer τ grid; the bank is 81 points already |
| 9 | **own value** | **ED spread support, with a uniform prior** | s ∈ {0.02, 0.06, 0.15} | fit the prior on the pre-life (not done: the pre-life ran without ED, to save time) |
| 10 | **own value** | **ED truncation** | K = D·e^{2.5·s_max} | a tail state with a learned hazard |
| 11 | **own value** | **ED cost cap** (p2) | 500 states | none: a compute bound |
| 12 | **own value** | **the silence clock**: age counts present steps since his last non-zero outcome | — | a learned "what ends a silence" feature |
| 13 | own value | pre-life size and youth | 24 men, 1,000 steps, ε 0.1 | AX1's 48 men with a pricing youth |
| 14 | own value | "stopper" = believed cycle and P(R) > 0.5 at the end | 0.5 | weighting every man by P(R) (that is RALL's R row) |
| 15 | own value | coarse members still give the member weights; the fine member only plans | — | AW2's choice, kept |

**Rules: 4** (2 mine). **Own hand-set values: 11** (6 mine: 8–12, 14). **Failed checks: 7** (G1, G3, G4, policy proper, total against B, the gated ρ_R's direction, the unported options).

## 10. Cuts

- **L∞ε not built:** AX1's slot by the brief; the split here is two-way plus levels.
- **G7 arms cut (p2):** QCON 4 → 2, NOLAG 4 → 2, RALL at the repairer 4 → 2 worlds.
- **AW2's options not ported**, at first by design (X5), then against G8 (§5).
- **24 pre-life men**, not AX1's 48; the pre-life ran on the coarse members without ED, and the ED spread prior is uniform.
- **One run per world**; no setting B (T 0.03).
- The H block (28 lives) ran before the ED cap; its end S was 343–385, so the cap would not have bound at the end; whether it bound earlier in those lives was not checked.

## 11. Every post-hoc change

| id | when | what | evidence seen before it |
|---|---|---|---|
| **p1** | 05:19:15Z, after pre-life v1, before any test life | cycle = two believed harsh onsets (was one); stoppers need a believed cycle; the pre-life rerun (v2) and every fit redone; ax2_sim's summary adds late bid + protest and late keep shares | the v1 fit: ρ_R 0.595 on 10⁻², 13 "stoppers" including plain men |
| **p2** | 05:42:53Z, during T1 | the ED cost cap at 500 states (the stage fine member when it binds); G7 arms QCON, NOLAG and RALL-at-R cut to 2 worlds; the 28 finished H lives kept; 5 finished P/D lives discarded and rerun under the cap | P-block lives taking ~240 s each (ED members of 800–976 states); the H results (G4, split, G7 ST64/RALL, G8 DEX) had been read |
| p3 | after T2 | none to code; per-world tables in §3 and §5 come from a read-only script over the same pickles | — |

p2 came after the H block was read. The H lives were kept unchanged under their pre-cap code; the cap changes nothing a H verdict rests on unless it would have bound early in those lives, which I did not check.

## 12. Interface to AX1

- **The mind is a subclass of AW1's.** XMind(W1.Mind) with the flags `ed`, `fine`, `bank`, `lagbank`, `cycgate`, `tau`, `gabs`, `rfix`, `dex`, `qtrue`, `twin`; with the new parts off a member gives AW1's evidence (adapter_check). AX1's ax1_mind is also a subclass of AW1's; the two touch different parts:
  - AX1 changes the exposure priors, the absence law (a logistic covariate per regime) and her youth;
  - AX2 changes the members' states (R, G with its exit), the bank and the fine member.
- **To join:** XMind computes emissions in emis_base/emis_plan/emis_obs from the exposures and the absence multiplier; the bank filters and the fine member call the same functions. AX1's away prior and absence covariate should enter there (one override of those three methods), so the bank would see AX1's absence law. I have not run the join.
- **What AX1 fixes for AX2:** the away belief of 0.93 everywhere (here 0.00 away in his harsh phase against B's 0.50, the largest single term of the gap to B), and the pre-life size (48 men would give the cycle gate more than 10 men and R's row more than 5).
- **What AX2 hands AX1:** a gone exit that passes the depressed man and the vigil in the room world; R's own counts; a bank kept off the lag context; and the warning that a gated ρ_R hurts the never-stopper. The pre-life overlay (world_aw2's, in world_ax2) can be reused with AX1's population.
- **Not to carry over:** explicit durations (no gain, a cost cap), and the age clock in its current form (τ not learned).

## 13. What she can and cannot express, and what it cost

**She can now express:**
- "he has gone, and he may come back by himself, or if I protest, and how often each" in AW1's room, with late answers kept out of that belief;
- "he has stopped", with what a stopped man does learned from men she believed stopped;
- "his phases are this long, and this regular" (s), by explicit durations, to 4 %;
- "protest helps only after he has been silent this long" (τ), as a learnable point; she did not learn it.

**She still cannot express:**
- **"his stop hazard is his own":** ρ_R is one pmf across members and men, gated in time. A member-specific hazard is the repair (§8.3).
- **"a run of protests until he answers"** as one choice: the tree prices one step, and G8 says that matters at the spell farmer.
- **"how long a silence has lasted" in the table:** only the tree sees age; the table plans at q_late.
- **"I could leave him in his harsh phase":** the away belief never moves from 0.93 (AX1's).
- **"what ends a silence" beyond age:** absence, her bids and his own fading are not covariates of q_G.
- **a gradual end:** "stopped" is still one jump at ρ_R, not a fading of his harsh phase.

**Cost:** about 47 minutes of wall time (pre-life 8.5, smokes and checks 5, T1 18, T2 15), on 3–4 processes beside AX1; 98 test lives, 5,748 process-seconds. A design life takes 40–100 s (a spell-farmer life ~60 s with the cap; ~240 s without it). ED adds 343–385 states at harmres.
