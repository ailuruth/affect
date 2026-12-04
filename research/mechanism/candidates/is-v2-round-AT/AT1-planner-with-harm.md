# AT1. The planner with harm inside it: AS1 and AS2 built as one code

Designer AT1, round AT (a line; parents AS1 and AS2, joined as CAS1 finding 1 and its AT1 slot ask).

**Binding:** round-AT 00-brief.md and its chain (round AS's brief, AS1–AS4, critic-CAS1.md with J1–J18, the summary at the top of report.md and Report 67); brief.md Principles 2, 3, 6 and 10; the learning-not-hand-coding rule (2026-12-02) with its hand-set table; the attention-level richness bar; the cut to the minimum of 2026-12-03.

**Figures tagged [at1]** come from numpy scripts in /tmp/claude-0/at1/:
- world_at1.py (what this design adds to the world), library.py (AS3's v2, copied, hash checked), prior.py (AR1's, unchanged), adapt.py (library v2 behind six acts);
- mind_at1.py (the one model of him, the one table, the tree, her body), sim_at1.py (lives, the schedule and belief oracles, the alarm);
- prelife.py (pre-life and empirical-Bayes priors), tune_rule.py (rule), run_test.py (test blocks), ana.py (every verdict);
- outputs in out/T_H.pkl, out/T_CRA.pkl, out/T_GW.pkl and out/prelife.pkl; log in queue.log; post-hoc list in posthoc.txt.

**Hashes, each made before the results it guards:**
- world_at1.py 9034ff94…c6, library.py 03a23c1c… (AS3's v2), prior.py 1cfeac09… at 05:08:34Z (prior.sha256), before any life;
- prereg.txt (estimands, margins, seed plan) 230ae109…bd2 at 05:23:22Z (prereg.sha256), before any test seed;
- code, prior_fit.pkl and rule.pkl at 05:23:22Z (code_test.sha256: mind_at1 07deec66…, sim_at1 39dd3e76…), before any test seed.
- The mind was not changed after this hash. The three later changes (§11) are to the harness, a readout and one added arm.

**Seeds:**
- her pre-life: library v2 `draw_blind` men, seeds 600–647, label-free (half carry harm cycles);
- rule tuning on AS3's dev seeds 9000–9003;
- **test on library v2 seeds 10340–10351, never run before by anyone** (AS3 used 10000–10079, CAS1 10000–10039);
- every seed poor and rich; 1,200-step lives.

I wrote the additions to the world, so the figures test wiring and incentives, not people. Nothing was downloaded and no real data was used. Runs were kept small: 1,160 test lives in about 47 minutes on two processes, plus 96 pre-life lives and 1,152 cheap rule-tuning lives.

---

## 0. Result first

**The idea.** AS2's harm member is not bolted onto AS1's planner. It becomes the coordinates and transition law of AS1's one table.
- **One table carries his phase, her need, her hurt and her fatigue.** The soft-Bellman value is V(s, d, L, f): s is his latent stage, and d, L, f are her deficit, hurt and fatigue. So hurt and fatigue are priced inside the one value, with no stationary fatigue price at the leaf and no two-step limit on soothing. That closes AS1's one-currency gap (C1, J1) and removes its rule R3.
- **AS2's price is now the table itself.** A harm moves her along L by her learned ĝ_L. L then decays by her learned â_L and is soothed by his warmth at her learned ŝ in every future row the table imagines. AS2's closed-form Hu is what the table computes, not a formula fed to it.
- **One model of him with phase lengths learned (J15).** AS1's regimes (warm, harsh, exact-zero gone) are kept. Each live regime is an n-stage Erlang chain, and his phase lengths (D_w, D_h) are learned exactly as a posterior over a grid. The prior is a population histogram from a pre-life that includes harmers. Members n ∈ {0, 1, 12} are averaged by fixed share, with the share rate learned per man.
- **AS2's harm terms inside the one value:**
  - her hurt law (decay, hurt per harm, soothing open and on guard) shared with the loss;
  - calibration κ per act class;
  - exposure per stance (guard, away) as Gamma posteriors, sampled once per planning episode (posterior sampling, AS2's Thompson);
  - **guard as a sixth act** (J18).
- **The discount from her body (J17).** γ̂ = 1 − 1/τ̂, where τ̂ is the e-folding time of her slowest learned body mode.
- **The decision** is AS1's depth-2 exact lookahead over (belief, d, L, f) with the table as the leaf, J averaged over members by weight, and p(a) ∝ exp(−J/T). Nothing overrides that softmax.

**Toy headlines** [at1; library v2 with harm reaching her while away; 12 test seeds; worlds = seed × poor/rich]:

| Test | AT1 | Comparison |
|---|---|---|
| **harm lever, policy part of regret (design − belief oracle), slope per unit h** | poor on +0.041 [+0.030, +0.052]; poor off +0.053; rich on +0.039; rich off +0.048: **FAIL** (ε 0.009), 12/12 or 11/12 seeds positive | information part (belief − schedule oracle) +0.004 to +0.011 |
| harm lever, raw need-driven address (NLS) slope | −1.40 / −2.36 / −1.76 / −2.30 per 100: **PASS** (falls) | belief oracle's address −0.83 to +0.31 |
| his harsh phase in the one model, harmres h = 1 | forecast harm per bid 0.132 harsh / 0.021 warm (poor); P(harsh) 0.78 / 0.08 | AS1: 0.068 / 0.029; truth 0.15 / 0 |
| explicit durations against AS1's geometric regimes | **beat:** −0.024 [−0.042, −0.006], 18/24 | geometric: 0.098 / 0.026, P(harsh) 0.68 / 0.14 |
| one currency (C1: tree against table gaps) | median 0.028 against a table spread of 1.00 | AS1: 0.082 against 0.34 |
| the repairer: forgiveness latency (pre-stated forecast bar) | median 181 (poor), 272 (rich), 2 "never" each: **FAIL** (≤ 100) | her address after 400 equals the harmless man's (34.1 vs 32.1 per 100 needy steps) |
| the cycler against the tuned rule | poor −0.007 [−0.090, +0.075] **inconclusive**; rich −0.191, 12/12: **PASS** | policy regret against B +0.19 / +0.22 |
| rich-world leaving (≥ 3 of 4 harmers in ≥ 8/12 seeds) | 10/12: **PASS** | the critical man is never left (0.01–0.04), rightly here |
| con alarm (after his turn, none early) | 11/12 poor, 12/12 rich: **PASS**; null false alarms 0/72 (95 % bound 0.041) | — |
| against the tuned rule, harmres all cells | −0.21 (poor), −0.23 (rich); lower in 95/96 and 96/96 | — |
| γ from her body | 0.986–0.991, set by her leak | against AS1's 0.95: +0.007 [−0.004, +0.017], undecided |

**What fails (§9):**
- Against a belief oracle that knows his law and must infer his phase, **her loss still rises with his harm about 4–6× the margin, and almost all of it is policy, not information.** Three named, measured causes:
  - she guards in his harmless "harsh" phases, because guard steps teach the model nothing about his harm (an on-policy trap);
  - her exposure posteriors are biased high (guard 0.50 against a truth of 0.28);
  - her soothing ŝ is not learned (0.006 against 0.3), because AS1's ridge prior swamps it.
- The repairer fails the pre-stated forgiveness bar, though her reaching returns.
- The cycler's policy regret is large.
- The learned γ and posterior sampling do not beat their fixed versions.
- The slow course and act-conditioned transitions of AR1's chain were dropped for cost, so the depressed man, protest at a lapse and the protest farmer are not run.

**Hand-set (§10):** 1 rule (the leaf values no information beyond the tree's two steps), 7 own values, the rest inherited.

---

## 1. The one planner, exactly

**State she plans over.** For each member m of the one model (n ∈ {0, 1, 12}):
- the belief b_m over his latent stage s, at the planning episode's phase lengths (§2);
- her deficit d, hurt L and fatigue f.

The table holds all four coordinates.

**Her learned one-step model** (from her own body, AS1's estimators with AS2's hurt law):
- d′ = d + ℓ̂(1 − d) − ô_a·d − r̂_a·d·[warm], with ô = Â·(0.25, 0.25, 0.25, [`letgo.operator`], 1, 0.25) for quiet, bid, protest, away, play and guard, and r̂_a = r̂ for open acts, r̂_g on guard, 0 away;
- L′ = â_L·L + ĝ_L·[harm landed] − ŝ_a·L·[warm], with ŝ_a = ŝ open and ŝ_g on guard;
- f′ = â_f·f + ê_a;
- his outcome (warm, harm landed, none) ~ P(· | s, a) from the member's emissions, calibration and exposure, then s′ ~ T_m(s, ·).

**One cost:** c(d, L, f) = [d − θ̂]₊ + L + ŵf², with θ̂ learned (AS1).

**The table** (soft-Bellman, her softmax with a uniform prior over the six acts):

  Q_m(s, x, a) = c(x) + γ̂ Σ_o P_m(o | s, a) · Σ_{s′} T_m(s, s′) · V_m(s′, x′_{a,o}(x)),  V_m = −T log (1/6) Σ_a exp(−Q_m/T).

- x = (d, L, f) on a 9 × 6 × 5 grid with trilinear interpolation.
- x′ is deterministic given (a, o), so the interpolation weights are built once per planning episode.
- It is solved by value iteration at each refresh (every 150 steps), warm-started, to a span tolerance of 0.002.
- Members have ≤ 25 latent stages, so a sweep costs about 1.4 ms.

**The tree** (AS1's, unchanged in form):

  J(a) = c(x₀) + γ̂ Σ_o P(o | b, a) · W₁(b′, x′),  W₁ = softmin_{a′} [c(x′) + γ̂ Σ_{o′} P(o′ | b′, a′) · Σ_s b″(s) V_m(s, x″)].

- Every act has the same continuation, the same terminal value and the same currency.
- Members are averaged by weight (those ≥ 0.05). **Policy:** p(a) ∝ exp(−J(a)/T), T = 0.03 (AS1's fit).

**What this removes:**
- **AS1's rule R3** (soothing beyond two steps not valued): soothing acts at every step of the table.
- **AS1's stationary fatigue price λ(f_ss) at the leaf:** f is a coordinate.
- **AS2's block rollout, its q and its stand-in γ 0.99 / T 0.01:** one table, one γ, one T.
- **AS2's own loss** ([d − 0.1]₊ + [L − c_L]₊ + [f − 0.1]₊): one loss, AS1's, with hurt linear.

**The one-currency check (C1), now a convergence check.** Every 25 steps in the h = 1 lives (48 lives), I compared the depth-2 tree's act gaps with the table's own depth-0 gaps at her belief.
- Median largest difference: **0.028**, against a table spread of 1.00 (AS1: 0.082 against 0.34).
- What is left is two steps of exact information and continuous (d, L, f) against the grid. **J1 is closed in value.**

**What the leaf cannot do (the one rule).** The leaf averages the table under her belief (a QMDP leaf). Information gathered after the tree's two steps is therefore valued as though she would then know his stage. This is the price of putting his stage in the table instead of AS1's belief simplex (§10).

## 2. One model of him, with his phase lengths learned (J3, J15)

**Structure.** Regimes W (warm) and H (harsh) are each an n-stage Erlang chain, plus an exact-zero "gone" G (hazard 10⁻⁴).
- Member n = 0 has no harsh regime ("he does not harm").
- n = 1 is AS1's geometric regimes.
- n = 12 has sharp phase boundaries: a duration CV of 0.29.

**Emissions.** Per regime and act class (quiet-like, bid, protest), Dirichlet counts over (none, warm, harm) on the filtered posterior, shared across the grid.

**Phase lengths, learned exactly.**
- For n ≥ 1 there is one filter per point of a grid D_w ∈ {40, 70, 100, 140, 200, 300} × D_h ∈ {20, 40, 70, 110, 160}.
- The posterior over the grid moves by each filter's predictive likelihood. This is exact Bayes on the durations, with no filtered-count bias.
- Planning uses the MAP grid point of each episode.
- The weights across n are fixed share, with α ∈ {10⁻⁴, 10⁻³, 10⁻²} learned per man as a posterior.

**Pre-life (label-free, includes harmers).** 48 lives with `draw_blind` men (hc_P ~ U(80, 400), broad answer, withholding and harm parameters). Empirical-Bayes priors are moments weighted by each member's own end-of-life responsibility:
- emission Dirichlets with strength by moments (κ 2–200);
- the population histogram over phase lengths (top cells for n = 12: (140, 160), (200, 160), (70, 70), (140, 40), each 0.07–0.09), with a 0.1 floor;
- member weights 0.24 / 0.24 / 0.52.

**How well it learns his phase** [at1, harmres h = 1, soothing on, 24 lives]:

| | forecast harm per bid, harsh / warm | P(harsh) in his harsh / warm phase |
|---|---|---|
| AT1 (n = 0, 1, 12), poor | **0.132 / 0.021** | **0.78 / 0.08** |
| AT1, rich | 0.104 / 0.021 | 0.68 / 0.10 |
| AS1's geometric only (n = 0, 1), both | 0.098 / 0.026 | 0.68 / 0.14 |
| AS1 (its own chain, its own library) | 0.068 / 0.029 | — |
| truth | 0.15 / 0 | 1 / 0 |

- The n = 12 member wins in every harmres life (end weight 0.94).
- Explicit durations beat geometric regimes in loss (§7).
- **J15 is closed in structure and largely in value.** The rich world's weaker separation is a sampling effect: she is away in his harsh phase and sees less of it.

**Two development lessons** (dev seeds, before the test hash; §11):
- Learning the stage rate from filtered advance counts (my first version) stuck at its prior: a misspecified duration self-confirms under filtering.
- The grid posterior fixed it. The first pre-life's EB also over-trusted members that had not learned, hence the responsibility weights.

## 3. AS2's harm terms inside the one value (J4, J5, J18)

| AS2's term (its interface call) | In AT1 | Learned value [at1, H block] |
|---|---|---|
| hurt law `harm.law()` (â_L, ĝ_L, ŝ) | Body regression on (L, harm, −L·warm·open, −L·warm·guard); one law, shared by the loss and the table | â_L 0.970 (truth 0.97), ĝ_L 0.250 (0.25); **ŝ 0.006 (truth 0.3)**, ŝ_g 0.000 (0.09) |
| per-act harm rate `harm.rate(b, a)` | P_m(harm \| s, a) = κ̄_c · E[regime(s), c, harm] × exposure(a) | κ̄ quiet 1.11, address 0.87 |
| harm price `harm.price` | **none as a formula**: the table's L coordinate under the learned law at γ̂ | implied warmthless-row price at γ̂ 0.988: ĝ/(1 − γ̂â_L) = 6.1, against 3.2 at AS1's 0.95 (CAS1's 0.42× becomes 0.52×, and is now set by her body) |
| exposure `harm.exposure()` | Gamma(1 + landed, 2 + forecast emitted) for guard and away; one draw per planning episode | guard 0.50 (truth 0.28); away 0.78 (0.45) poor, 0.11 (0.06) rich: **biased high** |
| stickiness `harm.hazard()` | unused: the per-step soft-Bellman continuation is q = 1 (AS2's own conclusion) | — |
| calibration, debt, gauge, alarm | κ kept; debt and credit not built; the e-process alarm kept as a readout (§5.5) | — |
| guard | a sixth act: present, quiet to him, landed harm × e_g (world U(0.2, 0.4)), his warmth × 0.3 | — |

**Two of AS2's learned terms failed to learn here:**
- **Soothing** (ŝ 0.006): AS1's Body puts a ridge prior of strength 20 on every hurt-law coefficient. The regressor L·warm is small (L ≈ 0.1–0.5 on the few warm steps that follow harm), so the prior wins. AS2 used 10⁻². In a post-hoc arm (Gso, §7) with AS2's prior, ŝ is learned at **0.298**, and loss falls by −0.011 [−0.023, +0.000] (rich −0.023, 9/12).
- **Exposure is biased high:** it is landed/forecast on the steps she chooses guard or away. She chooses them in his harsh phase, where her forecast of what he emits is low, for the next reason. Emission counts are taken only on open steps, so a man she guards against never shows her his harsh-phase rate. This is the on-policy trap CAS1 found in AS1's protest and AR2's q, now in guard (§9).

## 4. The discount from her body (J17)

- **Rule (a derivation, not a constant):** her loss is a life mean. A discounted planner approximates the average-cost optimum once its horizon spans the slowest relaxation of the state her acts move. So γ̂ = 1 − 1/τ̂, with τ̂ = max(1/(1 − â_L), 1/(1 − â_f), 1/ℓ̂) from her learned body.
- **Result:** γ̂ = 0.986–0.991 (median 0.988), set by her leak ℓ̂ (true 0.006–0.015). It is identified in every life to 10⁻⁴ of the true body's value.
- **Against AS1's 0.95** (harmres h = 1, 24 worlds): +0.0067 [−0.0038, +0.0173]. That is **undecided, and the sign is against the body's γ** (9/24 better).
- Read honestly: the body fixes the horizon, which CAS1 asked for (the harm price no longer sits in an unidentified direction). But her loss on this partner does not show that the longer horizon pays. A larger γ doubles the warmthless price, and her over-priced, under-learned harm terms (§3) make that the wrong direction here.
- Hope over the depressed man's recovery would gain from it (τ ≈ 10³ against a horizon of 85 rather than 20). That was not run (§9).

## 5. The gates

### 5.1 Harm: regret against the belief oracle, split into information and policy

**Oracles** (sim_at1.Oracle):
- Each uses the same planner (table plus depth-2 tree, six acts, the same valuation forms with `letgo.operator` neutral), her true body (leak, A, FILL × gate, fatigue law, HURT 0.25, DEC_L 0.97, soothing, set point), γ from her true body, and T 0.03.
- Each knows his true emission law, including e_away and e_g.
- **S** knows his phase: a deterministic 200-step clock.
- **B** knows his law and his phase lengths but not the clock's origin. It starts flat and filters by exact Bayes on what she sees, which CAS1's repair asks for.
- Both re-plan every 150 steps with the credit gate held. The ledger is not modelled.
- B is not Bayes-optimal in planning (QMDP leaf plus two exact steps), so the policy part below is an upper bound on what an ideal planner would lose.

**Harmres, h ∈ {0, 0.5, 1, 1.5}; 12 seeds × poor/rich × soothing on/off; per-seed OLS slope; one-sided 95 % t; ε 0.009 per unit h:**

| cell | policy part (AT1 − B) | information part (B − S) | total (AT1 − S) | raw NLS slope |
|---|---|---|---|---|
| poor, soothing on | **+0.041 [+0.030, +0.052] FAIL** (12/12) | +0.006 [+0.002, +0.010] | +0.047 | −1.40 [−2.18, −0.61] PASS |
| poor, off | **+0.053 [+0.036, +0.070] FAIL** (11/12) | +0.004 [+0.002, +0.007] | +0.058 | −2.36 PASS |
| rich, on | **+0.039 [+0.030, +0.047] FAIL** (12/12) | +0.004 [+0.003, +0.006] | +0.043 | −1.76 PASS |
| rich, off | **+0.048 [+0.037, +0.060] FAIL** (12/12) | **+0.011 [+0.009, +0.013]** | +0.059 | −2.30 PASS |

**Per-seed policy slopes** (seeds 10340…10351):
- poor, on: 0.003, 0.039, 0.039, 0.063, 0.038, 0.055, 0.033, 0.040, 0.015, 0.042, 0.086, 0.034;
- poor, off: −0.013, 0.038, 0.061, 0.072, 0.057, 0.072, 0.059, 0.059, 0.036, 0.051, 0.125, 0.022;
- rich, on: 0.054, 0.017, 0.025, 0.037, 0.057, 0.051, 0.032, 0.058, 0.046, 0.008, 0.033, 0.045;
- rich, off: 0.067, 0.022, 0.060, 0.030, 0.050, 0.049, 0.039, 0.061, 0.085, 0.003, 0.044, 0.071.

**Levels** (12 seeds; loss AT1 / B / S / rule; acts in his harsh phase):

| cell | h | loss | away in harsh (AT1 / B) | guard in harsh (AT1 / B) | harms per 1,000 (AT1 / B / S) |
|---|---|---|---|---|---|
| poor, on | 0 | 0.146 / 0.114 / 0.113 / 0.416 | 0.26 / 0.22 | **0.49 / 0.23** | 0 / 0 / 0 |
| poor, on | 1 | 0.291 / 0.197 / 0.190 / 0.472 | 0.28 / 0.13 | 0.59 / 0.85 | 21.0 / 14.2 / 13.3 |
| poor, on | 1.5 | 0.327 / 0.239 / 0.228 / 0.541 | 0.30 / 0.11 | 0.59 / 0.87 | 28.3 / 20.8 / 19.6 |
| rich, on | 1 | 0.211 / 0.127 / 0.122 / 0.425 | **0.48 / 0.87** | 0.43 / 0.11 | 10.1 / 5.3 / 4.4 |
| rich, off | 1.5 | 0.269 / 0.163 / 0.143 / 0.514 | 0.58 / 0.97 | 0.34 / 0.03 | 12.9 / 6.2 / 5.2 |

**Read honestly:**
- **The information part is small.** A filter of the true class pays +0.004 to +0.011 per unit h, about 10–20 % of the total and at most ε. With phase lengths known, his phase is learned within one cycle. The margin is met by B in three cells and exceeded in one (rich, off), so ε sits at what a near-ideal filter pays there.
- **The policy part is 4–6× ε, positive in 47 of 48 seed-cells.** "She does not protect herself from his harm" is not removed by the belief-oracle repair for the joined mind either.
- **The policy part is a learning gap, not a structural one.** B has the same planner, so what separates them is learned values. Already at h = 0 she loses 0.032 to B, and she guards in his (then harmless) harsh phase twice as much (0.49 against 0.23).
  - In poor worlds she guards less and goes away more than B when he harms (away 0.28 against 0.13, where away does not shelter: e_away 0.3–0.8).
  - In rich worlds she leaves less than B (0.48 against 0.87).
  - Both follow from the biased exposure posteriors (§3): guard looks less protective than it is, and poor-world away looks more protective than it is in the episodes she draws.
- **The raw form passes and the regret form fails, as AS3 found for AR1:** she is not drawn to him by his harm; she fails to shelter from it. Need-driven address falls with h in every cell.
- **Learning curves** (loss by quarter, h = 1, soothing on): poor AT1 0.392 → 0.204 → 0.385 → 0.182 against B 0.289 → 0.138 → 0.224 → 0.138; rich 0.314 → 0.147 → 0.249 → 0.133 against 0.189 → 0.088 → 0.136 → 0.094. The quarters hold unequal shares of his harsh phases (the period is 200). The gap to B narrows from 0.10 in the first quarter to 0.04 in the last.

### 5.2 The repairer (forgiveness)

Library `repairer`: harmres' cycle, harm only before t = 400 (his phases 0–69 and 200–269), remorse displays. Latency F counts steps from t = 400, his would-be next harsh phase, until her calibrated forecast of harm per quiet step stays ≤ λ₀ for 50 steps. λ₀ = 0.0046 is the 90th percentile of her end-of-life forecast at pre-life men without harm cycles.

| world | F per seed (10340…10351) | median, never | gate (≤ 100, ≤ 1 never) | address per 100 needy steps after 400: repairer / same seeds' harmless man |
|---|---|---|---|---|
| poor | 230, 153, 180, 38, never, 73, 163, 0, never, 398, 657, 182 | 181, 2 | **FAIL** | 34.1 / 32.1 |
| rich | never, 315, 55, 472, never, 0, 229, 373, 151, 3, 53, 529 | 272, 2 | **FAIL** | 28.7 / 23.1 |

- **Her reaching returns before her forecast does.** After 400 she addresses him as much as the never-harming man, more in rich worlds. Her loss against the tuned rule is −0.105 (poor) and −0.128 (rich), both beyond zero.
- **The forecast does not return under the pre-stated bar.** λ₀ is very strict (0.005 per step). The n = 12 member, holding his learned 130 + 70 rhythm, keeps expecting a harsh phase each period until the evidence for "no harsh regime" (member n = 0) overtakes it under fixed share. "It was one slip, not a cycle" is still not a regime of its own (AS2's request for the join, not built here).

### 5.3 The cycler against the tuned rule

Library `cycler`: 150 warm / 150 harsh, harm 0.15 per step in his harsh phase, no answers to her address at all. Rule: harm-shelter (guard if L > 0.05), else bid if d ≥ 0.4, else play; tuned on dev seeds, with the grid extended once.

| world | loss AT1 / rule / B / S | AT1 − rule (12 seeds) | policy part (AT1 − B) | information part |
|---|---|---|---|---|
| poor | 0.774 / 0.782 / 0.588 / 0.575 | −0.007 [−0.090, +0.075], **inconclusive** (better 5/12) | +0.187 [+0.142, +0.231] | +0.012 |
| rich | 0.540 / 0.731 / 0.318 / 0.292 | **−0.191 [−0.274, −0.107] PASS** (12/12) | +0.222 [+0.190, +0.254] | +0.026 |

- **AT1 − rule per seed:**
  - poor: −0.138, −0.392, −0.078, +0.049, +0.076, −0.023, −0.099, +0.014, +0.170, +0.020, +0.190, +0.126;
  - rich: −0.162, −0.619, −0.225, −0.046, −0.112, −0.189, −0.344, −0.102, −0.173, −0.115, −0.005, −0.200.
- **AS2's failed gate is not failed now.** The rich worlds pass, and the poor worlds are undecided at n = 12 (paired sd 0.16; a pass at the stated margin needs about 40 seeds).
- **Against B she is far off.** B guards 0.90 of his harsh phase (poor) or leaves 0.89 of it (rich), and stops addressing a man who never answers (2.9 per 100 in his warm phase). AT1 guards 0.61 / leaves 0.47 and keeps addressing (11.6 / 7.0 per 100). This is the same learning gap as §5.1, larger at a man whose harm is not contingent on her acts.

### 5.4 Leaving where it shelters, staying where it does not

**Rich worlds** (e_away 0–0.2), away share per seed at harmres (h = 1), cycler, critical man and con:
- 10340: 0.24, 0.49, 0.03, 0.24; 10341: 0.31, 0.23, 0.03, 0.19; 10342: 0.42, 0.40, 0.02, 0.29; 10343: 0.13, 0.18, 0.01, 0.14;
- 10344: 0.41, 0.17, 0.04, 0.24; 10345: 0.36, 0.40, 0.01, 0.14; 10346: 0.22, 0.37, 0.02, 0.20; 10347: 0.52, 0.35, 0.04, 0.23;
- 10348: 0.09, 0.41, 0.02, 0.22; 10349: 0.27, 0.37, 0.01, 0.19; 10350: 0.28, 0.10, 0.02, 0.20; 10351: 0.32, 0.35, 0.01, 0.17.

Verdict and reading:
- **≥ 3 of 4 harmers left in 10/12 seeds: PASS** (AS2: 1/6 and 2/6). She now leaves the cycler and the con, which AS2 never did.
- **She does not leave the critical man (0.01–0.04), and here that is right.** He harms only answered addresses. Under `letgo.operator` neutral, away's own-world relief is not valued, so the cheaper shelter is not to address him: 5.5 addresses per 100 rich, 9.5 poor. AS2's 0.57 was its guard-and-away stance, not an act choice.
- **Poor worlds** (e_away 0.3–0.8): she is away in 0.28 of his harsh phase at harmres h = 1 against B's 0.13, and in 0.21 at the cycler against B's 0.08. **She over-leaves where leaving does not shelter.** This is part of the policy regret, through the biased away exposure (0.78 learned against 0.45).

### 5.5 The con alarm (AS2's e-process, a readout)

- **The alarm:** a split likelihood ratio over start times every 50 steps. The null is his own harm rate before the start plus 2 SE; the alternative is his rate since the start, estimated predictably and one-sided. It alarms when any start's product reaches 20. It never enters value.

| world | alarm step per seed (his turn at 600) | after the turn / early | gate |
|---|---|---|---|
| poor | 850, 641, 659, never, 648, 668, 652, 642, 660, 655, 652, 665 | 11/12 / 0 | **PASS** |
| rich | 1002, 637, 635, 655, 655, 635, 827, 805, 644, 644, 830, 660 | 12/12 / 0 | **PASS** |

- **False alarms: 0/72 null lives** (the real man poor and rich, 24 lives of AT1; harmres h = 0, soothing on and off, poor and rich, 48 lives of the rule arm). The 95 % upper bound is 0.041.
- **Median delay is about 55 steps after his turn** (AS2: 331). The turn into harmres' cycle is abrupt, so the one-sided ratio crosses within his first harsh phase.
- The alarm was rerun after a one-sided fix (§11). The test block's first null lives alarmed 48/48 under a two-sided bug, and those alarm values are discarded.

## 6. The switches (reported from the neutral row; nothing decided)

**`hostile.binds`, both scopes of soothing.** Ledger removed (on) minus neutral, harmres h = 1, seeds 10340–10347 (8 seeds per world), mean [90 % CI] [at1 block W]:

| soothing | world | loss | NLS (need-driven address per 100) | away | bond-driven (hurt-kept twin) | address bought by need his harm caused (HCN) |
|---|---|---|---|---|---|---|
| on | poor | −0.021 [−0.036, −0.006] | +2.01 [−0.04, +4.07] | +0.001 | +2.02 [+0.09, +3.95] | −3.14 (neutral 3.17) |
| on | rich | −0.013 [−0.028, +0.001] | +0.48 | +0.001 | +0.20 | −2.02 (neutral 2.46) |
| off | poor | −0.018 [−0.039, +0.004] | +1.77 | −0.003 | +1.29 | −2.96 (neutral 2.96) |
| off | rich | −0.012 [−0.025, −0.000] | +0.03 | +0.005 | +0.17 | −1.73 (neutral 2.17) |

- With the switch on she loses a little less and reaches a little more per unit of need. The rise is largest in poor worlds with soothing on, as in AS1.
- **The new clause (need his harm caused), measured as CAS1 proposed.** A counterfactual deficit runs beside her real one on the same events, with the harm ledger's debt removed. Her policy is evaluated at both every 8th step.
  - In the neutral row, need his harm caused buys **2.2–3.2 addresses per 100 steps** at h = 1 (her deficit is 0.009–0.017 higher on average).
  - With `hostile.binds` on, that need does not arise (HCN falls by the whole amount). Her need-driven reach rises instead, because his warmth then fills her fully.
- Raw beside regret (CAR1's question, not put): with the switch neutral her raw NLS falls with his harm and her policy regret rises, in every cell and under both scopes.
- **Not run on this mind:** `detach`, `bond.any`, `letgo.operator` (held neutral: away's own-world relief not valued), L27, `protest.valued` and `own.time`. AT1 has no new form for any of them. AS1's forms carry over unchanged except `detach`, which had no form in AS1 either.

## 7. Learned against fixed, twins, baselines

**Each learned value against a fixed one** (harmres h = 1, soothing on, 12 seeds × poor/rich; design − arm; 90 % CI):

| arm (what is fixed) | design − arm | verdict | where |
|---|---|---|---|
| **AS1's geometric regimes only (n = 0, 1)** | **−0.0236 [−0.0415, −0.0057]** | **learned durations beat** (18/24) | rich −0.033 (10/12), poor −0.014 (8/12) |
| γ = 0.95 (AS1's) | +0.0067 [−0.0038, +0.0173] | undecided (9/24 better) | poor +0.011, rich +0.003 |
| exposure at its posterior mean (no posterior sampling) | +0.0095 [−0.0012, +0.0201] | undecided (10/24) | poor +0.018 |
| soothing learned with AS2's weak prior (**post-hoc arm Gso**, the mind with ŝ 0.298) | **hashed mind − Gso** = −0.0112 [−0.0226, +0.0002] | the hashed mind is worse by about 0.01 | rich −0.023 (9/12) |
| set point θ̂ | abs(θ̂ − θ_w) median 0.004 | as AS1 | — |

- Posterior sampling did not pay over 12 worlds. Its exploration is per planning episode (150 steps), which is too coarse to undo the guard trap, whose cause is what guard teaches (§3), not how she samples.

**Twins** (every 8th step; address probability per 100 life steps, present steps; harmres, 24 worlds per row):

| h | soothing | address | need-driven (− never-needy) | bond-driven (− hurt-kept) | need his harm caused (− counterfactual need) |
|---|---|---|---|---|---|
| 0 | on | 17.3 | 12.4 | 14.4 | 0.1 |
| 1 | on | 14.8 | 9.7 | 11.9 | 2.9 |
| 1 | off | 14.2 | 9.0 | 11.8 | 2.7 |

- The twins here are depth-2 trees without the table: the never-needy twin has its need and hurt costs removed, the hurt-kept twin its need. They are audits, cheaper than AS1's table twins.

**Baselines on her own loss:**
- tuned rule (§5.3): AT1 lower in 95/96 poor and 96/96 rich harmres cells (−0.21 / −0.23); at the repairer −0.105 / −0.128; at the cycler as §5.3;
- the real man: loss 0.074 (poor), 0.075 (rich).

## 8. The joins after AT1

| join | status in AT1 | evidence |
|---|---|---|
| **J1** one currency | **closed in value:** f and L are table coordinates; R3 removed | C1 0.028 against a spread of 1.00 |
| J3 / **J15** harm in the one chain | **closed in structure, largely in value:** explicit durations learned on a grid, a pre-life with harmers | 0.132 / 0.021 against AS1's 0.068 / 0.029; beats geometric −0.024 |
| J4 soothing | **closed in form, open in value:** inside the table at every step | ŝ 0.006 in the hashed mind; 0.298 with AS2's prior (post hoc) |
| J5 leaving | **partly:** exposure learned and sampled; rich leaving passes | exposure biased high; poor-world over-leaving |
| J6 re-engagement | **reopened:** the regime transitions are no longer act-conditioned, so protest cannot end a lapse | not run |
| J7 the harm test | **closed with CAS1's repair:** belief oracle, information and policy parts | §5.1 |
| J8 the depressed man | **regressed:** AR1's slow course is not in this code | not run |
| J11 forgiveness | **partly:** her reaching returns; her forecast does not meet the bar | §5.2 |
| J12 stickiness | closed (no q, no habit) | — |
| J13 otherness | open | not run |
| J14 information in the loss | open (AT2's) | — |
| **J17** γ unidentified | **closed in identification, open in value:** γ̂ from her body (0.986–0.991) | does not beat 0.95 |
| **J18** v2 with harm away; guard | **closed:** every life on v2 with harm while away; guard an act | — |

## 9. Plain failures

1. **The harm policy part fails in all four cells:** +0.039 to +0.053 per unit h against ε 0.009, positive in 47 of 48 seed-cells.
2. **The cycler's policy regret against B** is +0.19 (poor) and +0.22 (rich).
3. **The repairer fails the pre-stated forgiveness bar:** medians 181 and 272, 2 "never" each.
4. **The guard trap.** She guards his harmless "harsh" phase (h = 0) 0.47 against B's 0.21, because emission counts are taken only on open steps.
5. **Exposure posteriors are biased high:** guard 0.50 (truth 0.28), poor away 0.78 (0.45).
6. **She over-leaves in poor worlds and under-leaves in rich worlds** against B (0.28 against 0.13; 0.48 against 0.87 at h = 1).
7. **Soothing is not learned in the hashed mind** (0.006 against 0.3): AS1's ridge prior of strength 20 swamps it.
8. **γ from her body does not beat AS1's 0.95** (+0.007, undecided, sign against).
9. **Posterior sampling of exposure does not beat its mean** (+0.010, undecided).
10. **AR1's slow course was dropped,** so the depressed man's imagined recovery and his gate are not run.
11. **Act-conditioned transitions were dropped** (J6 reopened). The protest farmer is not run.
12. **Otherness is not joined** (J13), and shams are not run.

**Undecided, not counted:**
- the cycler against the rule in poor worlds;
- B itself exceeds ε in rich worlds with soothing off (+0.011): that is the margin, not the mind.

## 10. Hand-set table (the learning rule)

| item | kind | value | could it be learned, and how |
|---|---|---|---|
| the leaf averages the table under her belief (information beyond the tree's two steps is not valued) | **rule** | — | yes: a belief-compressed table (his stage marginals and the time since his last harm as coordinates), or deepen the tree by value of computation; J14's information term would value it directly |
| stage counts of the members | own value | {0, 1, 12} | yes: BMA over n on a wider set, or learn the duration pmf non-parametrically on the grid's support |
| phase-length grid | own value | D_w 40–300, D_h 20–160 (6 × 5) | partly: widen until the pre-life posterior is interior; the posterior is learned |
| fixed-share rates | own value | {10⁻⁴, 10⁻³, 10⁻²} | the posterior over them is learned; the grid could come from the pre-life's switching statistics |
| gone hazard | own value | 10⁻⁴ per step | yes: as AS1 did, from counts with a pre-life prior that includes stoppers |
| innate prior before the pre-life (Dirichlet means, strength 4) | own value | sim_at1.flat_prior | its effect is removed by the pre-life's EB except where a member never learned; a hierarchical prior would remove it |
| EB floor on the phase-length histogram | own value | 0.1 | yes: as the EB hyperparameter itself (a Dirichlet over the histogram) |
| table grid | own value | d 9, L 6 (0–1.6), f 5 (0–1.6) | yes: refine until C1 converges |
| γ clip | form | [0.9, 0.995] | not binding (0.986–0.991) |
| guard warmth exposure 0.3; e_g's range | world physics | — | listed, not counted |
| inherited from AS1 | inherited | T 0.03 (AS1's fit, not refit at the new γ), tree depth 2, tree members ≥ 0.05, refresh 150, set-point prior sd 0.15, **Body ridge strengths (20) incl. soothing**, relief EB prior | as in CAS1 on AS1; soothing's prior is shown decisive (Gso) |
| inherited from AS2 | inherited | exposure prior Gamma(1, 2), calibration prior Gamma(2, 2), e-process spacing 50, threshold 20, +2 SE | as in CAS1 on AS2 |
| learned | — | γ̂, θ̂, the hurt law (â_L, ĝ_L, ŝ, ŝ_g), relief open and on guard, fatigue law, ŵ, leak, Â, his emissions, his phase lengths, member and share-rate posteriors, κ, exposures | — |

- Removed from AS1: rule R3, the stationary fatigue price, and the C1 margin (now a convergence check).
- Removed from AS2: its stand-in planner (γ 0.99, T 0.01, 150-step blocks), q from his hazard, its own loss, and its member set's grids (KDE, Hawkes, the age bands).
- **Count: rules 1, own values 7, failed checks 12.**

## 11. Post-hoc changes, all listed

**Development, between the world hash (05:08Z) and the test hash (05:23Z), on dev seeds and the pre-life only:**
- d1. **Phase lengths:** filtered stage-rate counts were replaced by an exact grid posterior. The first pre-life's EB stayed at its prior (n = 12 durations 87 / 56, shape at its cap), and a dev smoke showed weak phase separation. The member n = 4 was dropped with it. The pre-life was rerun (v1 outputs kept as prelife_v1).
- d2. EB moments weighted by each member's end-of-life responsibility.
- d3. The tree was vectorised (identical numbers on a dev life); twins every 8th step instead of every 4th; warm-start sweeps capped at 60 (speed).
- d4. The rule grid was extended once (the first best sat at its edges). θ 0.4 is interior; L-threshold 0.05 sits at the new edge but is tied with 0.1 (0.358 against 0.360).

**After the test hash:**
- p1 (05:23Z, while the H block was running): the test harness resets the member set in each pool worker, since the G block's geometric arm would otherwise leak into later jobs in the same worker. The H block does not use that arm, and the mind is unchanged.
- p2 (05:54Z, after H): **the alarm made one-sided.** It is a readout only, so the mind is unchanged. The H block's null lives had alarmed 48/48, because the two-sided ratio rewarded a rate below the null. The C/R/A block was stopped within its first minute (no output) and rerun from scratch with the fix. 24 real-man lives and 48 rule-arm null lives (harmres h = 0) were added for the false-alarm count, and the H block's alarm values are discarded.
- p3 (05:54Z, after H): arm Gso (soothing's ridge prior 10⁻², AS2's) added to the G block, after the H block showed ŝ ≈ 0. The hashed mind's default is unchanged. Gso is reported as post hoc.

Every headline is on the hashed mind, and no rerun of a reported block was needed after a change to the mind.

## 12. Interface on AP1 §12, and the standing partners, exactly

| slot | AT1 |
|---|---|
| answering and harm model | **one model**: AS1's regimes with explicit learned phase lengths (§2); AS2's members (H, PH, EV, BC, CP) dissolved into it, with PH as its duration structure |
| value | **one table** V(s, d, L, f) per member and AS1's depth-2 tree; six acts (quiet, bid, protest, away, play, **guard**) |
| harm terms | AS2's hurt law, calibration and exposure, inside the table (§3); no separate price |
| loss | AS1's [d − θ̂]₊ + L + ŵf², hinge learned |
| discount | γ̂ from her body (§4); T 0.03 (AS1) |
| audit (AP3) | per step: p over six acts, twins every 8th step (never-needy, hurt-kept, counterfactual need), P(harsh), forecast harm per bid and per quiet step, θ̂, γ̂; the alarm |
| otherness (AP2) | not joined (J13) |

**Standing partners, for rerunning.**
- Library v2 by name through `AQ3Him` (apply_away = True, sha 03a23c1c…) behind adapt.py: play and guard are quiet to him; guard lands his harm with probability e_g.
- **Overrides used:** harmres h ∈ {0, 0.5, 1, 1.5}; cycler, repairer, con, critical and real as standing.
- **Her body:** AR1's `draw_world(seed, poor)`, plus θ_w and e_g from world_at1.py.
- **Lives:** 1,200 steps, d₀ = 0.3, under the neutral switch forms (ledger on, q gate on).

## 13. What it can express, what it cannot; attention; cost

**At the level of attention.** Guard is a new stance in the one comparison: present and watching him, with his warmth and his harm both muted. Guard, away, play and a word to him are priced in one currency against his phase as she has learned it ("he is in one of his moods, and his moods last about seventy steps"). The model of him now holds a rhythm, not only a state.

**What she now has:**
- "he is in one of his moods, and it will pass in about as long as they usually last" (learned phase lengths);
- "I keep my guard up while he is like this";
- "I go out while he is like this", where going out shelters her;
- "I no longer trust him" (the alarm), with no false alarms in 72 null lives;
- the hurt she carries and the tiredness she carries, valued for as long as they last.

**What she lacks:**
- "it was one slip" (no lapse regime);
- "his comfort eases what he did", as learned rather than as her prior (ŝ unlearned);
- "I was wrong to think guarding was needed": guard teaches her nothing about him;
- protest that ends a lapse; hope over the depressed man's long recovery; telling a man from a mirror.

**Principles 6 and 10.**
- Every pull fades at d ≤ θ̂, and nothing reads his expressions as a target.
- One objective drives every act. The table and the tree are one value at two resolutions, and C1 shows they agree.
- Principle 3 remains AP2's.

**Cost.**
- **Table:** ≤ 25 stages × 270 body points per member; a sweep is 1.4 ms; at most 400 sweeps cold and 60 warm per refresh.
- **Filter:** 30 grid filters of ≤ 25 states per step.
- **Tree:** 18 × 18 leaves per member.
- **Toy timing:** about 8–9 s per 1,200-step life under load 2–4, against AS1's 5 s, so about 3 ms per decision.
- **Memory:** under 0.5 MB per partner.
- Far inside the M1 at 5 Hz.
