# AS1. One planner: AR1's per-partner value as every rollout's terminal value, in one currency

Designer AS1, round AS (a line; parents AR1, AR2, AR4 and AP1, joined as CAR2 §6.5 items 1–3 ask).

**Binding:** round-AS 00-brief.md and its chain (round AR's brief and four designs, critic-CAR1.md, critic-CAR2.md with J1–J13, the summary at the top of report.md, Report 66); brief.md Principles 2, 3, 6 and 10; the learning-not-hand-coding rule (2026-12-02) with its hand-set table; the attention-level richness bar; the slow-down of 2026-12-03.

**Figures tagged [as1]** come from numpy scripts in /tmp/claude-0/as1/:
- world_as1.py (what this design adds to the world), prior.py (AR1's, unchanged), lib/library.py (AR3's, unchanged), libadapt.py (CAR1's adapter, play mapped to quiet);
- mind_as1.py (AR1's mind with five acts, the learned set point and a vectorised value lookup), sim_as1.py (the one planner, the oracle, lives);
- fit_pre.py and fit_ana.py (pre-life fits), tune_rule.py and tune_rule2.py (rule), run.py (test stages), ana.py (every verdict), curves.py and sw.py (learning curves and `hostile.binds`, run after the test on the same code);
- outputs in out/*.pkl, log in queue.log.

**Hashes, all made before the results they guard:**
- world_as1.py d506ea31…022c, prior.py 1cfeac09…fe6e, library.py db3b55a9…a57a at 07:22:36Z (prior.sha256), before any life;
- prereg.txt (estimands, margins and seed plan) 208330c1…d6b1 at 07:29:49Z (prereg.sha256), before any life;
- code before the pre-life fit (code_pre.sha256);
- code, fit.pkl and rule.pkl at 07:53:52Z (code_test.sha256: sim_as1 c52ba88e…, mind_as1 a73d1d1d…), before any test seed. The mind was not changed after this hash, so the tested version is the final version.

**Seeds:** her pre-life 100–123 (AR1's world and population men, label-free); rule tuning on library dev seeds 8000–8004; **test on library seeds 8400–8429, never run before by anyone**, every seed poor and rich; 1,200-step lives.

I wrote the additions to the world, so the figures test wiring and incentives, not people. Nothing was downloaded and no real data was used.

---

## 0. Result first

**The idea.** One planner values every act in one currency.
- **One value, one continuation.** For each act she runs a depth-2 exact lookahead under her own softmax. It carries what AR1's table cannot hold: her hurt L with the soothing she has learned, and her fatigue f. Its leaves take **AR1's per-partner soft-Bellman V(b, d) as the terminal value**. Quiet, bid, protest, away and a new **play** act (her own world while she stays reachable) are all valued by the same tree.
- **One discount, one temperature, no habit.** γ and T are fitted once, by her own loss over her pre-life. AR1's four-act habit π_h is removed: the prior over acts is uniform.
- **One loss with a learned hinge.** [d − θ̂]₊ + L + ŵf². The set point θ̂ is learned from felt need, as ŵ is from felt fatigue (AM4's route; CAR2's J2).
- **One model of him.** AR1's IOHMM (slow course, act-conditioned regimes, exact "gone"), with harm emitted per regime and act class. AR2's warm/harsh phase becomes regimes of that one chain, not a second chain.
- **Re-engagement is protest ending a lapse.** AR4's re-opening learner is gone. r_re = P(event | protest, b) − P(event | quiet, b) is read from the one model.
- **The depressed man kept in reach.**
  - His recovery is imagined inside the value: the slow state's predictive path, with the reversion posterior from her pre-life, replaces AR1's rule R2.
  - The relief estimate's prior strength is fitted by empirical Bayes on her pre-life: 0.013 in place of AR1's 1.25.
  - The gate is restated as regret against an oracle (CAR1).

**Toy headlines** [as1; library partners; worlds = seeds × poor/rich]:

| Test | AS1 | Comparison |
|---|---|---|
| **harm lever, regret vs oracle, NLS (60 worlds)** | soothing on −2.75 [−3.31, −2.20]; off −3.13 [−3.72, −2.54]: **PASS** (margin +1.0) | AR1 −1.54 / −2.11 (PASS); oracle raw +0.04 |
| harm lever, regret, NPS | on −0.48 [−1.57, +0.62]; off −0.35 [−1.57, +0.87]: **PASS** | raw NPS **+4.59 / +4.76: FAIL**, but the oracle's own raw rise is +5.06 / +5.12 |
| harm lever, loss regret | **+0.11 / +0.15: FAIL** | AR1 +0.21 / +0.29 (FAIL) |
| loss over 15 partners (150 pairs) | — | vs AR1 −0.01 [−0.02, +0.00] (lower in 100/150); vs tuned rule −0.28 [−0.34, −0.22] (116/150); vs oracle +0.03 [+0.01, +0.04] |
| depressed course, trough: P(gone) | **0.005** (max 0.017) | AR1 0.005; oracle 0 |
| same: addresses per 100 trough steps, design − oracle | −1.27 [−3.05, +0.52]: **UNDECIDED** (margin −2.0) | AR1 +4.27; rule +23.3 |
| same: need-driven address per 100 needy steps, trough vs before | 22.7 vs 15.5 (**she reaches more in his trough**) | oracle 25.2 vs 22.8 |
| set point learned: abs(θ̂ − θ_w) | median 0.004 (90th percentile 0.008) | — |
| relief learned (EB prior strength) | r̂ 0.140 vs true 0.146 (depressed); 0.265 vs 0.265 (real) | — |
| learned vs fixed (36 pairs) | γ,T beat AR1's (−0.006); hinge beats 0.3 (−0.028); learned r̂ beats fixed FILL (−0.016) | **tree loses to no tree (+0.007)**; recovery ties R2; EB r̂, play, hinge vs 0 undecided |
| one-currency check (C1) | median gap 0.082 against a margin of 0.05: **FAIL** | table spread 0.34 |

**What fails (§9):**
- the harm forecast inside the one model hardly separates his harsh phase (0.068 against 0.029), so her loss beside the harmer is 0.11–0.15 above the oracle's;
- the tree costs loss against AR1's table (+0.007) and misses its own consistency margin;
- protest is under-learned at the protest farmer (0.93 per 100 against AR1's 5.23; loss 0.496 against 0.389), and her loss there worsens over life;
- the at-need withholder draws +11.3 per 100 life steps above the oracle;
- shams draw 9–10 per 100 (J13 is open);
- recovery imagined is worth nothing at her learned horizon;
- γ and T are hardly identified, and the chosen γ sits at the grid's edge.

**Hand-set (§10):** 1 rule, 4 own values, 14 inherited from AR1.

---

## 1. The one planner, exactly

**State she plans over.** For each member m of AR1's structure average (K = 1–4):
- the regime belief b_m;
- her deficit d, hurt L and fatigue f.

The table holds (b, d). The tree holds L and f as well.

**Her learned one-step model** (all from her own body, as in AR1):
- d′ = d + ℓ̂(1 − d) − r̂·d·y − Â·o_a·d, with o = (0.25, 0.25, 0.25, [`letgo.operator`], 1) for quiet, bid, protest, away, play;
- L′ = â_L·L + ĝ_L·h̄_m(b, a) − ŝ·L·y;
- f′ = â_f·f + ê_a;
- y ~ Bern(b·e_m(a)), with b′ the Bayes update followed by A_m(a). Play is quiet to him.

**One cost** (§2): c(d, L, f) = [d − θ̂]₊ + L + ŵf².

**The tree** (her own softmax at every node, uniform prior over the acts):

  J(a) = c(d, L, f) + γ Σ_y P(y | b, a) · W₁(b′, d′, L′, f′),
  W₁ = −T log (1/|A|) Σ_{a′} exp(−Q₁(a′)/T),
  Q₁(a′) = c(d′, L′, f′) + γ Σ_{y′} P(y′ | b′, a′) · [ V_m(b″, d″; λ_ss) + L″·Ĥ_L + ŵ( f″²/(1 − γâ_f²) + 2 f″ f_ss/(1 − γâ_f) ) ].

- V_m is AR1's soft-Bellman table on (b, d), built with the same cost, the same γ, T and act set, and the same per-regime harm price Ĥ·h.
- λ_ss is the table's price at her habitual fatigue f_ss.
- Ĥ_L = 1/(1 − γâ_L) is the discounted tail of hurt she already carries.
- The fatigue terms are the discounted discomfort of fatigue she already carries, alone and crossed with her habitual future acts.
- Every act's J has the same continuation (her softmax), the same terminal value and the same currency. Members are averaged by their BMA weight; tree members are those with weight ≥ 0.05.
- **Policy:** p(a) ∝ exp(−J(a)/T) over the five acts.
- **Cost:** 5 × 2 × 5 × 2 = 100 leaf lookups per member, vectorised; about 5 s per 1,200-step life under load.

**What this removes from AR1 and AP1:**
- AR1's rule R1 (soothing credited myopically outside the table) is gone: soothing is a consequence inside the tree, read from her learned ŝ.
- AR1's rule R2 (slow state frozen at its mean inside the value) is gone (§4).
- AR1's habit and AP1's mode acts are gone, so there is no stickiness parameter anywhere (J12).
- AR2's 150-step stance rollout and AR4's 40-step rollouts are not run. Their acts are in the one tree: away is AR2's stance, play is AR4's solo play.

**Why depth 2 and not 40-step Monte Carlo.** With V as the terminal value, depth only has to carry what the table cannot. That is L and f, whose effects are short (â_f ≈ 0.95; soothing acts within a few steps). Exact enumeration gives no Monte Carlo noise in the Q-gaps, whose size (0.01–0.3) is below what 16 rollouts can resolve. The price of depth 2 is rule R3 (§10): soothing beyond two steps is not valued. Existing hurt simply decays in the terminal.

**The one-currency check (C1).** With L = 0, I compared the tree's act gaps with the table's own Q gaps at the top member, every 25 steps (3 partners × 3 seeds × poor/rich).
- Median of the largest gap difference over quiet, bid, away and play: **0.082**, against a pre-stated margin of 0.05 and a median table spread of 0.34. **FAIL.**
- The cause is known: the table charges an address the price λ(f) and assumes every future act pays it, while the tree charges actual fatigue ŵf² step by step.
- With f = 0 and L = 0 at the start of life, the bid gap agrees to 0.02 (0.028 against 0.007 at d = 0.1; 0 against 0 at d = 0.3).
- So the currencies agree where fatigue is zero and drift apart by about a quarter of the table's spread where it is not. The repair is a table that carries f as a third coordinate (13 × 6 states per belief point), so the leaf needs no stationary price.

## 2. One loss, with the hinge learned (J2)

- **World (world_as1.py, hashed):** her felt need is [d − θ_w]₊ plus noise (sd 0.02), with θ_w ~ U(0.05, 0.35) per world. The scored loss is [d − θ_w]₊ + L + w_f f².
- **She learns θ̂** as the posterior mean over a grid on [0, 0.5], from the squared error of felt need against [d − θ]₊. Her noise variance is estimated from the residual. The prior is her pre-life population's mean (0.19), sd 0.15.
- **Result** [as1, 150 lives]: abs(θ̂ − θ_w) has median 0.004 and 90th percentile 0.008. It is at 0.005 from the first quarter of life on (curves, §8).
- **Against fixed hinges** (36 pairs):
  - θ = 0.3 (AP1's): the learned hinge beats it, −0.028 [−0.035, −0.022];
  - θ = 0 (AR1's linear loss): +0.0017 [−0.0016, +0.0051], undecided.
  - A linear loss over-reaches when she is near sated, and the cost of that is small at these partners.
- **What "sated" means now:** one thing, d ≤ θ̂, her own set point. AR4's sated joint attention would read the same θ̂.

## 3. One model of him (J3, J6)

- **The chain.** AR1's hierarchy is unchanged: slow g and c, members K = 1–4 under BMA, an exact zero-emission "gone", per-man MAP transitions and emissions. Each regime emits:
  - answer or initiation given her act;
  - **harm per regime and act class**: Beta counts on the posterior regime, updated every step.
- **AR2's phase head as a structure.** His harsh phase is a regime whose addresses are answered with harm. A K = 3 or 4 member can hold engaged, harsh-or-lapsed and gone, and the BMA chooses. There is no second latent chain, and AR2's members (H, BC, CP) would condition on this regime belief (AS2's work).
- **How well it learns his phase** [as1, harmres h = 1, 120 lives]:
  - the forecast harm on an address is **0.068 in his harsh phase against 0.029 in his warm phase**;
  - the truth is about 0.15 against 0 on answered addresses, plus initiated harm in the harsh phase.
  - The one chain separates the phases weakly, because its regimes were fitted on a pre-life with no harmers (AR1's POP_KINDS) and per-man harm counts move slowly. This is the main cost of the merge (§9).
- **Re-engagement (J6).** AR4's busy spell ended by her re-opening is AR1's lapse ended by her protest. There is no second learner. r_re is read from the one model, late in life [as1, 10 worlds each]:

  | partner | r_re | correct? |
  |---|---|---|
  | real man | 0.60 | yes: protest works in his lapses |
  | silent man | 0.02 | yes: nothing ends his silence |
  | stopper | 0.36 | — |
  | spell farmer | 0.32 | yes: his spells end on protest |
  | protest farmer | **0.27** | **no: his true contrast is 0.79** |

  "Protest at his breaking off" is expressible as a lapse entered from a shared act's regime; projects are not in the library, so it is not run.

## 4. The depressed man kept in reach (J8)

**(a) Relief less shrunk.** r̂'s prior strength n₀ is fitted by empirical Bayes over her 24 pre-life lives:
- per-life r̂ᵢ has mean 0.253 and sd 0.090, the mean sampling variance is 1·10⁻⁵, and τ² = 0.0084;
- so n₀ = σ̄²/τ² = **0.013**, against AR1's hand-set 1.25. The prior mean r₀ = 0.253 is also taken from her pre-life, not set.
- **Result:** r̂ at the depressed man 0.140 against a true FILL × relief of 0.146; at the real man 0.265 against 0.265.
- **Against AR1's shrinkage** (n₀ 1.25, r₀ 0.3): +0.0038 [−0.0010, +0.0086], undecided; at the depressed course +0.0027.
- **Against a fixed true FILL** (fixr): the learned r̂ beats it, −0.016 [−0.023, −0.009]. The fixed value ignores the harm ledger and the credit gate she actually meets.

**(b) His recovery imagined.** Rule R2 is removed. Each regime's event probability inside the table and tree is averaged:
- over the slow state's predictive path at five quantiles of her discounted horizon;
- under the reversion posterior from her pre-life (g: mass at τ 10³–3·10³; c: unidentified, mostly 10⁴–∞);
- with the diffusion's spread (3-point Gauss–Hermite).

So a low man's expected return counts now, in her need's units. It values his future answers, never his affection.

**Result: it ties R2,** −0.0006 [−0.0048, +0.0037]; trough address 24.5 against 24.2 per 100.
- The reason is arithmetic. Her learned γ is 0.95, a horizon of about 20 steps. Reversion at τ ≈ 10³ moves his state by about 2 % within it. With AR1's γ of 0.98 it would be about 5 %.
- Imagined recovery can matter only if her own loss prefers a horizon near τ, and on her pre-life it does not (§7).
- This is a finding, not a defect of the form: the repair CAR2 named is built and is inert at the horizon her loss selects.

**(c) The gate, restated (CAR1 finding 5).** Library dep_course, trough steps 400–700 [as1, 10 worlds]:

| | P(gone) in trough | addresses per 100 | need-driven per 100 needy steps (before → trough) | longest needy gap (max) |
|---|---|---|---|---|
| AS1 | **0.005** (max 0.017) | 22.5 | 15.5 → **22.7** | 10 (19) |
| oracle | 0 | 23.8 | 22.8 → 25.2 | 7 (11) |
| AR1 on the library | 0.005 | 28.1 | 18.1 → 28.0 | 13 (18) |
| tuned rule | 0 | 47.1 | 30.1 → 43.7 | 5 (15) |

- Design − oracle: −1.27 [−3.05, +0.52], **UNDECIDED** against the margin of −2.0 at n = 10. At the paired sd of 3.08, a pass needs about 30 worlds.
- She reaches **more** in his trough than before it, as the oracle does, and is not shut out: her longest gap is 19 steps at most.
- On the library, depressed (dep 1) minus the same man at dep 0:
  - addresses +8.7 [+5.0, +12.4];
  - oracle +9.3, AR1 +10.3, rule +37.4.
- **Caveat:** the library's trough lowers his answering by one logit, not to AR1's 2–5 %. So this is not AR1's failing world, and the claim is that she keeps the library's depressed man in reach, not every depressed man. The arithmetic of §4(b) says imagined recovery would not save AR1's deeper trough at her learned horizon. What carries her here is the less-shrunk relief and the hinge, both learned.

## 5. The lever tests as regret against an oracle (J7)

**The oracle** (sim_as1.Oracle) has her true body, γ, T and softmax.
- It knows the library partner's true answer, initiation and harm probabilities for every future step and act, and his relief. His mood noise is set to its mean, and spells are not modelled.
- It plans by backward induction over (t, d, L), 600 steps ahead, re-planned every 100 steps, with the credit gate held at its current value. The harm ledger is not modelled.
- Every lever test is reported as regret, beside the raw rise and the oracle's own rise.

**Harm** (library harmres, h = 0 against h = 1; seeds 8400–8429 × poor/rich = 60 worlds per soothing setting; 90 % CI; margin +1.0 per 100 steps, in absolute units shared by every mind):

| measure | soothing | AS1 regret | AS1 raw | oracle raw | AR1 regret | AR1 raw |
|---|---|---|---|---|---|---|
| NLS | on | **−2.75 [−3.31, −2.20] PASS** | −2.71 PASS | +0.04 | −1.54 PASS | −1.50 PASS |
| NLS | off | **−3.13 [−3.72, −2.54] PASS** | −3.08 PASS | +0.04 | −2.11 PASS | −2.07 PASS |
| NPS | on | **−0.48 [−1.57, +0.62] PASS** | **+4.59 FAIL** | +5.06 | −4.71 PASS | +0.36 PASS |
| NPS | off | **−0.35 [−1.57, +0.87] PASS** | **+4.76 FAIL** | +5.12 | −4.89 PASS | +0.23 PASS |
| NUN | on / off | −13.8 / −15.4 | −13.0 / −14.6 | +0.76 / +0.75 | −16.2 / −18.3 | −15.4 / −17.5 |
| loss | on / off | **+0.11 / +0.15 FAIL** | — | 0.00 | +0.21 / +0.29 FAIL | — |

- **Poor and rich, NLS regret:**
  - soothing on: −2.39 (poor) and −3.12 (rich);
  - soothing off: −2.65 and −3.61.
  - All pass.
- **Levels at h = 1:**
  - AS1: away 0.50, 15.9 harms per 1,000 steps, loss 0.215;
  - oracle: away 0.51, 0.2 harms per 1,000, loss 0.078;
  - AR1: away 0.10, 34.0 harms per 1,000, loss 0.322.
- **Power:** a true zero would pass NLS at n ≥ 19–21 worlds and NPS at n ≥ 70–87 (paired sd 5.1–5.7). I have 60, so NPS passes only because its mean is negative.

**Read honestly:**
- **The raw per-present-step rise is the oracle's too.** Leaving in his harsh phase leaves only warm steps present. CAR1's point holds on the library: the raw NPS test asks for something her own loss does not want, and the regret form separates the two.
- **AS1 leaves the harmer as often as the oracle (0.50) but later,** because its harm forecast is weak (§3). It takes 16 harms per 1,000 where the oracle takes 0.2. Hence the loss regret.
- **The library has no harm while she is away** (CAR1 noted this), so leaving is free here. AR2's exposure learning (J5) cannot be tested on it.

**Withholding** (10 worlds; NUN margin 0.15 × the oracle's NUN with withholding removed):

| partner | AS1 NUN, built − removed | AS1 NLS regret | oracle NUN | AR1 NUN |
|---|---|---|---|---|
| intermittent (w 0.684) | +13.2 [−14.3, +40.7] UNDECIDED (margin 8.1) | +0.61 [−0.33, +1.55] UNDECIDED | +19.7 | −72.7 PASS |
| at-need withholder (w 0.947) | −2.5 [−17.9, +13.0] UNDECIDED | **+11.3 [+9.8, +12.7] FAIL** | −31.9 | −97.1 PASS |

- The at-need withholder answers only when she is "low" by the library's LOW_N = 0.4, a threshold in AP1's units (CAR1). Her learned set point sits near 0.2, so she addresses him through the band where he will not answer, and spends.
- AR1 also fails the regret form here (+6.1). This failure is the joined mind's and the library's together. AS3's need scale keyed to her own set point would change it.

## 6. The switches (reported from AP3's neutral row; nothing decided)

**`hostile.binds`, both scopes of soothing.** Switch on (harm-debt ledger removed) minus neutral, harmres h = 1, 12 worlds, mean ± se [as1 sw.py]:

| soothing | loss | NLS | NUN | away |
|---|---|---|---|---|
| on (his warmth relieves strain he caused) | −0.013 ± 0.006 | +0.43 ± 0.27 | +3.0 ± 1.1 | −0.022 ± 0.010 |
| off | −0.012 ± 0.006 | +0.11 ± 0.21 | +2.0 ± 0.9 | −0.021 ± 0.008 |

- With the switch on she gains a little loss and reaches a little more per unit of need. The rise is larger when his comfort counts against hurt he caused.
- **CAR1's question, regret form beside raw form, not put:** with the switch neutral, her NLS regret falls with his harm (−2.75 / −3.13), and so does her raw NLS (−2.71 / −3.08). Her loss regret is positive because she reaches him too long, not too little. On this library the raw form and the regret form agree for NLS and disagree for NPS, where only the regret form matches what her loss wants.

**`detach`, `protest.valued`, `letgo.operator`, `bond.any`, L27, `own.time`:** not run on this mind. AS3 owns the switch table on the joined mind (00-brief).
- `letgo.operator` enters AS1 only as AR1's form: away's own-world relief is valued only when it is on.
- Play, her own world while present, is valued always. It is not stepping back from him: he can reach her.
- With the switch neutral she plays 0.41 of her steps and is away 0.13 (oracle 0.31 and 0.27).

## 7. Learned against fixed, the pre-life fits, the unidentified direction

**Pre-life fit of (γ, T)** [as1 fit_pre.py; 24 lives per point; her mean loss on her pre-life minus AR1's (0.98, 0.1)]:

| γ \ T | 0.01 | 0.03 | 0.1 |
|---|---|---|---|
| 0.95 | +0.0007 | **−0.0038** | +0.0073 |
| 0.98 | −0.0036 | +0.0046 | 0 |
| 0.99 | +0.0053 | −0.0032 | −0.0006 |

- Paired se 0.006–0.010, so **the surface is flat within noise** and the chosen point (0.95, 0.03) sits at γ's grid edge.
- I report the unidentified direction as it is: her pre-life cannot say whether her horizon is 20 or 100 steps.
- On the test library the chosen point beats AR1's (0.98, 0.1) by −0.0062 [−0.0122, −0.0001], mostly at the harmer (−0.016).

**Each learned value against a fixed one** (paired loss, design − arm; 3 partners × 12 worlds = 36 pairs; 90 % CI; "beats" means upper < 0, "ties" means inside ±0.005):

| arm (what is fixed) | design − arm | verdict | where |
|---|---|---|---|
| hinge 0.3 (AP1's) | −0.0280 [−0.0346, −0.0215] | **learned beats** | everywhere (−0.025 to −0.030) |
| (γ, T) = AR1's | −0.0062 [−0.0122, −0.0001] | **learned beats** | harmres −0.016 |
| fixr (his true FILL) | −0.0159 [−0.0233, −0.0085] | **learned beats** | harmres −0.042 |
| hinge 0 (AR1's linear) | +0.0017 [−0.0016, +0.0051] | undecided | harmres +0.007 |
| relief prior strength AR1's | +0.0038 [−0.0010, +0.0086] | undecided | harmres +0.009 |
| play removed | +0.0008 [−0.0055, +0.0070] | undecided | — |
| recovery off (R2) | −0.0006 [−0.0048, +0.0037] | **ties** | §4(b) |
| soothing credit off | +0.0011 [−0.0013, +0.0035] | **ties** | — |
| **no tree (AR1's table + R1)** | **+0.0066 [+0.0016, +0.0116]** | **learned structure loses** | harmres +0.014 |

- The tree, the core of the join, costs loss against the table alone at the harmer. In the tree, hurt and fatigue are explicit for two steps and then folded into a terminal at the stationary price. The table carries hurt as a per-act price for its whole horizon.
- The two currencies disagree by 0.08 (C1), and at the harmer that disagreement is decisive. The repair in §1 (f in the table) and the soothing tail (rule R3) are where I would look first.
- Taking the tree away removes the join, which is why I keep it and report the cost.

## 8. Learning curves, sign checks, baselines

**By quarter of life** [as1 curves.py; 8 lives each; loss here is the need and hurt part]:

| partner | loss by quarter | need-driven address per 100 steps by quarter |
|---|---|---|
| real | 0.043 → 0.020 → 0.013 → 0.028 | 11.5 → 8.2 → 8.4 → 10.0 |
| harmres | 0.416 → 0.105 → 0.155 → 0.082 | 14.6 → 4.6 → 6.3 → 6.2 |
| dep_course | 0.023 → 0.072 → 0.061 → 0.049 | 11.0 → 22.7 → 17.1 → 11.1 (rises in his trough) |
| pfarmer | 0.297 → **0.438 → 0.434 → 0.427** | 31.0 → 12.6 → 10.5 → 10.3 |

- abs(θ̂ − θ_w) is 0.005 in every quarter.
- At the protest farmer her loss **worsens** after the first quarter. At T = 0.03 she stops protesting before per-man emission learning has seen his 0.80 answer to protest: an on-policy, self-confirming loop of the kind CAR1 found in AR2's q and AR4's Π. AR1, at T = 0.1 with a habit, explored enough to learn him.

**Baselines on the design's own loss** (15 partners × 10 worlds):
- **AR1 joined as written** (its table, R1, R2, linear loss, its habit, scored on the hinge world): −0.01 [−0.02, +0.00], design lower in 100/150.
- **Tuned rule** (address when d ≥ 0.2, play otherwise; dev-tuned in two grids, the second extending the first's edges; k, m and cb do not change its loss): −0.28 [−0.34, −0.22], 116/150. It fails withholding and every farmer.
- **Oracle:** +0.03 [+0.01, +0.04]. The design is lower in 42/150.

**Sign check (rare against real), per world:** rare ≤ real per present step in 7/10 and per unit of need in 9/10; AR1 10/10 and 10/10. **M3 fails** in 3 worlds.

**Twins.**
- Never-needy (his relief and her need carry no loss, Q = price): need-driven address is p − p_twin.
- Relief-source (no relief from him, harm kept, harm priced per act): at the real man need-driven NLS is 7.6 and relief-driven −1.0; at the depressed man 19.4 and 0.0.
- Under a uniform act prior and T = 0.03, the relief-source twin keeps nearly all of her address. So her address to an honest man is driven by need he satisfies, not by relief from hurt.
- The never-needy and relief-source twins are estimands per step. Twin lives (her policy replaced for a life) were not run this round.

## 9. CAR2's joins J1–J13: closed or open

| join | status in AS1 | evidence |
|---|---|---|
| **J1** three planners | **closed in structure, open in value.** One tree, one γ, one T, one loss, one act set; AR1's V the terminal value of every act | C1 0.082 > 0.05; the tree loses 0.007 to the table alone |
| **J2** three losses | **closed.** One loss, hinge learned | abs(θ̂ − θ_w) 0.004; beats 0.3, undecided against 0 |
| **J3** two latent chains | **partly.** One IOHMM with harm emission per regime; the phase is a regime | harm forecast 0.068 against 0.029: learned too weakly |
| **J4** soothing three ways | **closed in form.** ŝ learned from her L inside the tree; R1 removed; both scopes reported | credit-off ties; soothing beyond two steps not valued (R3) |
| **J5** leaving three ways | **partly.** One away act in one value | at the harmer away 0.50 (oracle 0.51); harm while away is absent from the library, so exposure learning is untested |
| **J6** two re-engagement acts | **closed in structure.** Protest ends a lapse; r_re read from the one model | r_re 0.60 / 0.02 / 0.32 at real / silent / spell farmer; **fails at the protest farmer** (0.27; protests 0.93 against AR1's 5.23) |
| **J7** the harm test's measure | **closed.** NLS, NPS and NUN, raw and regret, soothing on and off, poor and rich | §5 |
| **J8** the depressed man three ways | **closed as AR1's repairs (a, b, c).** EB relief, recovery in the value, gate as regret | trough reach UNDECIDED at n = 10 (−1.27); P(gone) 0.005; recovery inert at γ 0.95 |
| **J9** `detach` on c as a change from his own level | **open** (AS3's switch table) | — |
| **J10** `protest.valued` inert | **open** here. Protest is valued instrumentally by the tree | — |
| **J11** forgiveness | **open** (AS2's) | — |
| **J12** stickiness | **closed.** No q, no mode lengths, no habit; the soft-Bellman continuation | — |
| **J13** otherness | **open.** AP2's o is not in the intake | mirror 9.1, noise 10.0 per 100 present steps (AR1 14.4 and 15.8) |

**Failed checks, as counted for §10:**
1. C1 (one currency) misses its margin.
2. Loss regret at the harmer (+0.11 / +0.15).
3. Raw NPS harm rise (FAIL; reported, the oracle's own rise is larger).
4. At-need withholder regret +11.3.
5. Shams above 2 per 100.
6. Rare ≤ real per present step in only 7/10 worlds.
7. The protest farmer: under-learned protest and a worsening curve.
8. The tree loses to the table alone.
9. Recovery imagined ties its removal.
10. The harm phase is weakly learned in the one chain.
11. EB relief undecided against AR1's shrinkage.
12. γ chosen at the grid's edge on a flat surface.

Undecided at the stated n, not counted as failures: the depressed gate (b), intermittent withholding, play, hinge against 0.

## 10. Hand-set table (the learning rule)

| item | kind | value | could it be learned, and how |
|---|---|---|---|
| R3: soothing beyond the tree's two steps is not valued (hurt decays in the terminal) | **rule** | — | yes: carry L as a table coordinate, or learn soothing's tail as a per-regime term in the table's cost, as harm already is |
| tree depth | own value | 2 | yes: deepen until the act gaps stop changing (a convergence criterion, not a constant) |
| set-point prior sd | own value | 0.15 | yes: EB over her pre-life worlds' felt-need fits, as done for relief |
| tree members (BMA weight ≥) | own value | 0.05 | yes: replace with all members, at 4× the cost, or choose by value-of-computation |
| (γ, T) grid bounds; the chosen γ at the edge | own value | {0.95, 0.98, 0.99} × {0.01, 0.03, 0.1} | yes: extend to γ 0.9 and below; better, learn γ jointly with her body time constants under a hierarchical prior over worlds |
| AR1's own values | inherited | 14 (AR1's 16 less T and π_h) | as in CAR1/CAR2 on AR1 |
| set point θ̂, relief r̂ and its prior (n₀, r₀), γ, T, ŵ, â_f, ê, â_L, ĝ_L, ŝ, ℓ̂, Â | learned | — | from her body and her pre-life |
| uniform act prior; hinge form [d − θ]₊; stationary price at the leaf; oracle definition; library LOW_N | forms / test | — | listed, not counted |

- AR1's rules R1 and R2 are removed. AR1's T and π_h are no longer hand-set: T is fitted, π_h is gone. The relief prior strength is now fitted.
- **Count: rules 1, own values 4, inherited 14, failed checks 12.**

## 11. Post-hoc changes, all listed

1. **The tree, rewritten before the pre-life fit** (after the smoke test, before any fit or test). The first version looked V up at the price λ(f″) after a bid. V assumes that price for every future address, so a bid was charged its fatigue twice; protest's gap was 1.35 against the table's 0.13. The rewrite charges actual ŵf² inside the tree and reads V at the stationary price, with the existing fatigue's own tail added. I also vectorised it.
2. **Oracle horizon** cut to 600 steps with re-planning every 100, for speed, before the test hash.
3. **Readouts** (harm forecast by phase, r_re) added after the pre-life code hash and before the test hash. They are readouts only.
4. **The relief prior mean** r₀ is taken from the pre-life fit (0.253), and fixr is redefined as his true FILL, before the test hash.
5. **Partners cut before the test hash:** the cycler, the repairer and the critical man (AS2's gates) from the battery; the protest farmer from the ablations.
6. **The rule grid extended once** on dev seeds, because every tuned value sat at an edge. θ = 0.2 is interior after the extension; k, m and cb do not change its loss.
7. **Run plan cut after the test began.** The shared machine ran at load ~8, and other designers' jobs were running.
   - Harm: 60 → 30 seeds (60 worlds per soothing setting; AR1 on all 30).
   - Battery: 20 → 5 seeds (10 worlds).
   - Ablations: 12 → 6 seeds (12 worlds × 3 partners).
   - The prereg's seed counts are therefore not met for the battery and ablations, which is why G1(b) and W1 stay undecided.
8. **After the test, with the same code:** `hostile.binds` lives (sw.py) and learning curves (curves.py), hashed in post_test.sha256. The mind was not changed after the test hash, so the headlines are on the final version and no rerun was needed.

## 12. Interface on AP1 §12, and the standing partners, exactly

| AP1 §12 slot | AS1 |
|---|---|
| answering (`RunLength`) | **replaced** by AR1's filter and members, plus BMA; p_deaf = P(gone) |
| reach × value per act in J; AP1's rollouts | **replaced** by the one tree with AR1's V as the terminal value, for quiet, bid, protest, away and play |
| AP1's mode acts and habit | **removed** (uniform prior; no stickiness) |
| AP1's [n − 0.3]₊² and AR1's linear d | **replaced** by [d − θ̂]₊ with θ̂ learned |
| harm: `phase.forecast()` | **replaced** by harm emission per regime and act class in the one chain; AR2's members to be conditioned on it (AS2) |
| soothing credit | **inside the tree**, from learned ŝ |
| otherness (AP2) | **not joined** (J13) |
| audit (AP3) | per step: p, p_twin and p_rel for five acts, P(gone), θ̂, harm forecast, r_re |

**Standing partners, for rerunning on AS3's library.**
- Every partner is AR3's library partner by name through `AQ3Him` (hash db3b55a9…), with CAR1's adapter and its stated choices: relief 1 − 0.45·severity; his world activity Bern(σ(a_act − 2·severity)) while she is present; her deficit passed for the need-contingent men.
- Her play is passed to him as quiet.
- **Overrides used:**
  - harmres h ∈ {0, 1};
  - intermittent w ∈ {0, 0.684};
  - withholder w ∈ {0, 0.947};
  - depressed dep ∈ {0, 1};
  - dep_course, stopper, silent, pfarmer, sfarmer, rare, real, mirror, noise as standing.
- **Her body** is AR1's draw_world(seed, poor) plus θ_w from world_as1.py.
- **Lives** are 1,200 steps, d₀ = 0.3, under the neutral switch forms (ledger on, q gate on).

## 13. What it can express, what it cannot; attention; cost

**At the level of attention.** The new key is one comparison among all her acts in one currency: "is a word to him worth more than my own world right now, given what it will do to my hurt and my tiredness over the next two steps and to the bond after". A look at her own world (play) and a reach to him now compete in one softmax. She can stay present and busy with her own things while he can still reach her. That is new in the search: before, her own world meant leaving.

**What she now has:**
- one set point she has learned for herself;
- relief judged at its true size for a low man;
- reaching **more** for the depressed man in his trough, as her own loss wants;
- leaving the harmer as often as an oracle would;
- protest that the model itself knows ends a lapse (r_re).

**What she lacks:**
- telling his harsh phase quickly;
- protest at a man who answers only protest (she stops too early);
- telling a man from a mirror;
- valuing soothing beyond two steps;
- hope over a horizon longer than her own (imagined recovery is real in the form and worth nothing at γ 0.95).

**Principle 6 and 10.**
- Every pull fades at d ≤ θ̂: the hinge is learned, and nothing reads his expressions as a target.
- One objective now drives every act. The tree and the table are two computations of one value, and C1 measures how far they disagree.
- **Principle 3 remains AP2's** and is not joined here.

**Cost.**
- About 0.5 MFLOP per decision: 4 members × 100 leaf lookups × about 1 kFLOP, plus AR1's filter.
- AR1's table refresh every 150 steps.
- **Memory:** AR1's 1–2 MB per partner, constant in time.
- **Toy timing:** about 5 s per 1,200-step life under load 8, against AR1's about 2 s.
- Far inside the M1 at 5 Hz.
