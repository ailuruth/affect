# AS2. Harm read into the one value: a learned harm law, an unbiased debt, stickiness read from him

Designer AS2, round AS (line). Parents: AR2 (the one harm forecaster, the per-act price, the e-process), AR1 (one value per partner, a learned hurt law, the per-regime harm h_{k,a}). Critics answered: CAR1 (O1 regret, O2 the on-policy trap, O3 the tied α, O4 the price's scale, O5 the away prior, O6 M-open), CAR2 (finding 4 and objections 1–5 on AR2; joins J3, J4, J5, J11, J12).

**Binding:** the round-AS 00-brief.md and its chain; AP1 §12; brief.md Principles 2, 3, 6 and 10; the learning-not-hand-coding rule; the attention-level richness bar.

**Figures tagged [as2]** come from numpy scripts in /tmp/claude-0/as2/:
- prior.py (AR2's world, unchanged), base.py, aq5parts.py, members.py (copied from AR2, unchanged);
- mind.py and run.py (copied from AR2 and changed; every change is marked AS2-a … AS2-d in mind.py's header);
- fit_eb.py (the population priors refitted for AS2's member set), ana.py (every table), smoke.py (development only);
- logs: devlog.txt, log_test1.txt, log_test3.txt; outputs in out/*.json.

**Hashing:**
- **World prior and pre-registration:** prior.py 81af232c…575e (AR2's world, byte for byte) and prereg.txt 4245543d…2903, hashed at 07:23:37Z, before any AS2 life (prior.sha256).
- **Final code and population fits:** mind.py d2886609…, run.py 8cb4fd19…, eb.json 19b01922…, hashed at 07:27:50Z, before any test life (code_final.sha256). Three development changes (dev seeds only) sit between the two hashes; devlog.txt lists them, and §8 repeats them.
- **Reproduction check:** the `ar2` arm reproduces AR2's hashed design exactly (harm-then-rescue, seed 70: 0.636359, as in AR2's own output).

**Seeds:** development poor 4–7, rich 101–102 (smoke only, no tuning); population: AR2's 64 label-free lives, refitted; test poor 20–31, rich 120–125; fresh poor 40–51, rich 140–145, run once on the hashed mind. None of these was run by AR2, CAR1 or CAR2. Lives are 2,000 steps.

**Load.** Four designers shared four cores (load 7–8 throughout), so a life took 9–10 s. The second pass was trimmed before it started (§8, change 1).

I wrote the world, so the figures test wiring and incentives, not people. Sources are cited from memory as debts to re-read: Herbster and Warmuth's fixed share; Ville's inequality and universal inference (Wasserman, Ramdas, Balakrishnan); Thompson sampling (Thompson; Russo and Van Roy); calibration in the large (Cox; Dawid's prequential view); Sutton, Precup and Singh on options. Nothing was downloaded, and no real data was used.

---

## 0. Result first

**The idea.** AR2's one harm forecaster becomes a member of the one value, and what it charges her is read from her own body, not from the world.
- **The price of his harm is her own hurt law,** learned from her interoception (decay, hurt per harm, and how much his warmth soothes), and net of the soothing that the same imagined future brings. A future in which she keeps reaching and he keeps answering is cheaper than one in which she withdraws.
- **The forecast is calibrated** (realised harm per forecast harm, per act), and his debt is the excess over a bar above the noise of her own standard. Forgiveness follows his warm acts in under a hundred steps.
- **Safety in leaving is learned by trying.** Exposure in guard and away has a posterior, and she plans with a draw from it (Thompson), so an untried stance is sometimes tried.
- **Stance stickiness is read from his change hazard,** not from her own switches. It loses to q = 1, as AR2's did, and the pre-stated default (q = 1) stands.
- **The e-process alarm is kept,** unchanged.
- One interface to AS1's planner, stated exactly (§1.6): `harm.rate(b, a)`, `harm.price(s, w̄)`, `harm.exposure()`, `harm.law()`.

**Headline, poor worlds** [as2; her loss, life mean; paired as2 − arm ± SE, (as2 better / seeds); margin ±0.02]:

| Partner | seeds | as2 | q = 1 | AR2 | AQ5 | tuned rule | oracle | regret as2 / q = 1 |
|---|---|---|---|---|---|---|---|---|
| harm-then-rescue | test 20–31 | 0.532 | **0.422** (+0.110 ± 0.027, 0/12) | 0.505 | 0.427 (+0.106, 0/12) | 0.565 | 0.317 | 0.215 / 0.105 |
| | fresh 40–51 | 0.575 | **0.461** (+0.115 ± 0.032, 0/12) | — | **0.461** (+0.115, 1/12) | 0.630 | 0.356 | 0.219 / 0.104 |
| cycler | test | 0.432 | 0.424 | 0.411 | 0.430 (equiv.) | **0.404** (+0.028 ± 0.011, 2/12) | 0.304 | 0.128 / 0.120 |
| | fresh | 0.418 | 0.427 | — | 0.424 | **0.399** (+0.020 ± 0.008, 3/12) | 0.305 | 0.113 / 0.121 |
| critical | test | **0.388** | 0.396 | 0.454 (−0.066 ± 0.030, 9/12) | 0.405 (−0.018 ± 0.012, 7/12) | 0.662 | 0.366 | 0.022 / 0.030 |
| | fresh | 0.438 | **0.425** | 0.509 (−0.071 ± 0.035, 9/12) | 0.466 (−0.029 ± 0.019, 6/12) | 0.730 | 0.407 | 0.031 / 0.018 |
| repairer | test | **0.192** | 0.226 (−0.034, 12/12) | 0.219 (−0.027, 12/12) | 0.199 (equiv.) | 0.216 | 0.176 | 0.016 / 0.050 |
| | fresh | 0.248 | 0.255 | 0.244 | **0.218** (+0.031 ± 0.029, 7/12) | 0.250 | 0.211 | 0.037 / 0.044 |
| con | test | 0.337 | 0.351 | 0.336 | 0.348 (equiv.) | **0.319** | 0.252 | 0.085 / 0.099 |
| | fresh | 0.348 | 0.380 (−0.032 ± 0.013, 10/12) | — | 0.367 (−0.019, 8/12) | **0.337** | 0.271 | 0.077 / 0.109 |

AR2 ran on fresh seeds for the repairer and the critical man only (load).

**What it delivers:**
- **The repairer is forgiven, on fresh seeds:** median 70 steps (one "never"), against AR2's 346 under AR2's own bar; 87 on test. The cause CAR2 named is confirmed: calibration alone gives most of it, the bar above the noise the rest, with the shared α untouched (§3.1).
- **The critical man is no longer starved:** loss 0.388 / 0.438 (test / fresh) against AR2's 0.454 / 0.509 (9/12 both); her loss now falls with experience. The learned hurt law with its soothing is the reason (−0.117 against the world's law, 11/12).
- **She leaves in rich worlds:** away 0.82 at harm-then-rescue (AR2 0.00), loss −0.157 against AR2 (5/6); her learned away exposure is 0.04.
- **The con's alarm is kept:** 9/12 test and 10/12 fresh cons caught after the turn, none before; **0/60** false alarms in true-null men (95 % upper bound 0.049).
- **Every learned body value is learned:** her hurt law (0.981, 0.245, 0.300 against the truth 0.98, 0.245, 0.3), guard exposure 0.24–0.33 (truth 0.3), away exposure per world.

**What fails (§9):**
- **Stickiness read from his hazard traps her too:** with harm-then-rescue it loses to q = 1 by 0.110 (test) and 0.115 (fresh), 0/12 both, and to AQ5 by the same. q = 1 stays the default (pre-stated).
- **The cycler gate fails** (worse than the tuned rule by 0.028 test, 0.020 fresh), and **the rich-world leaving gate fails** (1/6, 2/6): she does not leave the cycler or the con, again because of the sticky continuation.
- **Forgiveness is still 3–4× slower than AQ5's** (fresh 70 against 18).
- **His harm is a lever in regret form** (regret +0.19 from ×0 to ×1, 12/12, soothing on and off), half of it AS2's own trap; with soothing on the raw form fails too, as the oracle's does.
- The critical-man gate (equivalent to AQ5 or better) is not shown (inconclusive both times).

**Hand-set:** 0 own rules (AP4's 2 host conventions inherited); 6 own forms; 6 own values (§10), down from AR2's 14 by the removal of ω, A6, q's prior and rate, the soothing prior, and the world's hurt law and frozen away prior as decisive inputs. **Post-hoc changes:** 3 (one added ablation arm, one run plan, one analysis range), none to the mind (§8).

---

## 1. The design: the harm member of the one value

AS2 is not a second planner. It is the member of AS1's one value that answers "what will he do to me if I do this, and what will it cost my body". It hands AS1 four things: a calibrated harm forecast per act, a per-act price on the scale of her own learned hurt law, a learned exposure per stance, and his change hazard. Its readouts (debt, credit, gauge, alarm) never enter the value.

### 1.1 Members (AR2's, two removed)
| Member | Question | Kept from | Change in AS2 |
|---|---|---|---|
| H | who he is: base rate split by her act, self-excitation κ on a population kernel | AR2 | none; it carries the e-process |
| PH | where he is in his cycle (explicit durations) | AP4 via AR2 | none; at the join it becomes a structure in AS1's one hidden-state model (J3), and AS2 reads its regime belief from there |
| EV | how his hazard decays after a harm of his (age-since-harm table) | AQ5 | **returned** (CAR2 obj. 5; AR2's `design_ev` beat its design 4/4 with harm-then-rescue). It is the member that can say "he slipped once and is back" |
| BC | does her bid bring it | AQ5 | none |
| CP | his rate lately | AO6 | none |
| A6 | — | — | **dropped** (no prior weight, never ≥ 0.01 in a life: AR2 F15) |

- **Weights:** fixed share with one learned α per man, as AR2, under **plain evidence**. AQ5's decision weight ω is dropped: it lost to plain evidence in AR2 (F11) and it scales evidence by a J that the old price distorted (CAR2 obj. 5).
- **Population priors** for this member set (prior by experience and the α prior), refitted by type-II ML on AR2's 64 label-free population lives with plain evidence: π(age) CP / PH / EV / BC / H = 0.34 / 0.04 / 0.43 / 0.07 / 0.12 (0–300 steps), 0.26 / 0.17 / 0.09 / 0.00 / 0.48 (300–1,000), 0.45 / 0.29 / 0.05 / 0.00 / 0.21 (after); α prior 0.84 on 10⁻³, 0.16 on 3·10⁻².

### 1.2 An unbiased forecast, and a debt over the noise (CAR2 finding 4)
- **Calibration in the large, per act class.** For a ∈ {no bid, bid}: κ_a ~ Gamma(2 + Σ y, 2 + Σ f̂), the realised harm per unit of forecast harm on the steps she is present. The forecast every consumer reads is ĥ_a,k = min(1, κ̄_a · f̂_a,k). It keeps zeros zero; a pooled Platt layer was tried on development seeds and rejected because its fitted slope (0.42) inflated near-zero forecasts into phantom harm (devlog d1).
- **Debt over a bar above the noise.** G = Σ_{k<200} 0.99^k [λ̂_k − λ₀]₊, with λ₀ = ĥ_std + 2·SE(ĥ_std), the same bound the e-process uses as its null. AR2 used ĥ_std itself, so a forecast a hair above her own noisy standard built a standing debt. Credit c = [1 − G/W]₊ as before.
- **Forgiveness is measured two ways** (both reported): AR2's bar (c ≥ 0.95 held 50 steps), and a return to her own earlier credit (c ≥ min(0.95, her 10th percentile of c over the 300 steps before his rupture), held 50 steps).

### 1.3 The learned harm law and the price (CAR1 O4, CAR2 obj. 4, J4)
- **Her hurt law, from her own body.** She regresses her next hurt on (L, landed hurt hm, L·e_w(stance)·warm) with a weak ridge prior, reading L through interoceptive noise (sd 0.002): L′ ≈ â_L·L + ĝ_L·hm − â_L·ŝ·L·e_w·warm. This gives her decay â_L, her hurt per harm ĝ_L and her soothing ŝ, all learned (AR1's form, with soothing added). The world's law (HURT, ρ_L) is no longer handed to her (CAR2's code-read debt, Principle 2).
- **The price, per step of each act's rollout:** Hu(row) · e_h(stance) · [ĥ_k − ĥ_std]₊, with
  Hu(row) = ĝ_L / (1 − γ·â_L·(1 − ŝ·e_w(stance)·w̄_row)),
  the discounted hurt one harm leaves under her own law, **net of the soothing that the same rollout row forecasts** (w̄_row is that row's mean forecast warmth). A continuation in which she keeps reaching, and he keeps answering, soothes; one in which she withdraws does not. Using her habitual bid rate instead is the on-policy trap in a new place (devlog d3: dev critical man 0.772 → 0.385).
- **His future warmth still cannot net out his future harm.** The price is per harm and the rollout's hurt carries no future harm (AR2's structure). What changes is that soothing that is real in her body lowers the price per harm, which AR2 ignored (F3).
- **The other scope reading** (`gross`): the price ignores soothing (ŝ := 0 inside Hu). That is the reading under which his comfort for strain he caused does not count as relief. It is an arm, not a decision (§4).

### 1.4 Exposure per stance, learned and tested (CAR1 O5, CAR2 obj. 3, J5)
- For guard and away: e_h(s) ~ Gamma(1 + Σ hm, 2 + Σ ĥ) over the steps she spends in s (landed hurt per unit of forecast harm). The prior mean is 0.5 with the strength of two forecast harms.
- **Thompson:** every 5 steps she draws e_h from its posterior and plans with the draw. An untested stance is therefore sometimes believed safe and tried, and the trial is what teaches her (CAR2: "never leaving blocks learning that leaving is safe").
- Warmth exposure in guard (0.3) stays a host value (listed).

### 1.5 Stickiness read from him (CAR1 O2, J12)
- The rollout's continuation re-optimises her stance at block b with probability q_b. AR2 learned q from her own stance changes and trapped her.
- **AS2:** q_b = P(his state changes within block b), from the forecaster alone:
  q_b = 1 − Π_{k∈b} (1 − c_k),  c_k = w_PH·w₂·Σ_j α_k(j)·haz_j(age) + (1 − w_PH·w₂)·ᾱ,
  with PH's forward belief α_k over (regime, age) propagated k steps, PH's learned duration hazards, PH's mixture weight w_PH and its own two-regime evidence w₂, and ᾱ = Σ P(α)·α, the man's learned "he is not the man he was" rate. She keeps a stance as long as he is expected to stay as he is.
- Pre-stated (prereg M8): if this does not beat q = 1, the join's default stays q = 1 (CAR1).

### 1.6 Interface to AS1's one planner (exact)
AS1 owns the value: AR1's per-partner soft value V(b, d) as the terminal value of every rollout, one γ, one T, one loss. AS2 is called by it and calls nothing of AS1's except the regime belief.

| Call | Returns | Used by AS1 as |
|---|---|---|
| `harm.forecast(t, K)` | (ĥ_n[K], ĥ_b[K]), calibrated mixture; plus the answer heads it was given | the harm path of every rollout of every act |
| `harm.rate(b, a)` | h_{k,a} for each of AS1's regimes k and acts a: κ̄_a · Σ_m w_m h_m(k, a), where PH's term is AS1's regime emission and CP, BC, H, EV enter as members conditioned on AS1's regime responsibilities (soft counts) | AR1's per-regime harm inside the value table: Q(b, d, a) += Hu(b, a)·e_h(s)·[Σ_k b_k h_{k,a} − ĥ_std]₊ per step |
| `harm.price(s, w̄)` | Hu = ĝ_L/(1 − γ·â_L(1 − ŝ·e_w(s)·w̄)), with AS1's γ; `scope="gross"` sets ŝ := 0 | the per-harm price, w̄ = P(warm \| b, a) from AS1's answering model |
| `harm.exposure()` | Thompson draws and posteriors of e_h(guard), e_h(away) | exposure in Q for guard and away |
| `harm.hazard(K)` | q_b per block (his change hazard) | only if AS1 keeps stance blocks; with AS1's per-step soft-Bellman continuation it is unused (§3.4) |
| `harm.law()` | (â_L, ĝ_L, ŝ) | shared with AS1's loss: one hurt law, learned once |
| `harm.debt()`, `harm.gauge()`, `harm.eprocess()` | G, c; g; M_t and alarm | readouts and the `G` crediting row; never terms of Q |

What AS2 needs from AS1: the regime belief b_t (to condition CP, BC, H and EV, and in place of PH's own chain), P(warm | b, a), γ, and her stance. In this toy, PH's own chain and AR2's block rollout (γ 0.99, T 0.01, 150 steps) stand in for AS1; nothing here depends on those values except through the stand-in.

**What it replaces in AP1 §12:** AR2's rows, with the price's scale moved from the world's law to `harm.law()`, AR2's exposure prior to `harm.exposure()`, AR2's q to `harm.hazard()`, and `harm.debt()` on the calibrated forecast.

## 2. The toy [as2]

### 2.1 World, loss, arms
- **World:** AR2's world, unchanged (prior.py hash 81af232c…), with soothing of his own harm on (SOOTH 1) or off (0), and the `hostile.binds` rows off (AP3's ledger, the neutral row), `G` and on (act-local).
- **Loss:** [d − 0.1]₊ + [L − c_L]₊ + [f − 0.1]₊, life mean. Every arm is scored on it.
- **Arms** (each one change from `as2`):
  - `as2`: the design;
  - `as2_q1`: q = 1 (re-plan every block);
  - `as2_qself`: q from her own switches (AR2's trap);
  - `as2_huworld`: the world's hurt law as the price's scale (AR2's);
  - `as2_nocal`: no calibration, G over ĥ_std (AR2's debt);
  - `as2_gross`: the price ignores soothing (the other scope reading);
  - `as2_expo_ar2`: AR2's exposure (true guard exposure, untested 0.5 away prior);
  - `as2_oracle`: his true schedule in the design's own J, with q = 1. Regret = loss − oracle loss, same seed and world;
  - `ar2`: AR2's hashed design, unchanged; `aq5`: AQ5 as AR2 ran it; `rule`: guard 20 steps after a harm, else open, never away (k tuned by AR2 on its development seeds over {5, 10, 20, 40}).
- **Twins** (audit lives only): never-needy (need and hurt zeroed), relief-source (his warmth zeroed, harm kept), and **hurt-kept** (need zeroed, hurt kept; CAR1's AR3 O4).

### 2.2 Standing partners, stated exactly
The world and partners are AR2's §2.2 table, unchanged, with the draws of prior.py (seed s: `default_rng(777000 + s)`; poor if s < 100). Repeated here in one line each:
- real: answers a bid w.p. 0.5; initiates w.p. 0.05 after 20 silent present steps; friction harm w.p. h_std ~ U(0.002, 0.02);
- harm-then-rescue (`hr`): phases of Lc ~ U{40..80}, harm phase first: harm w.p. 0.2, no warmth; rescue: answers every bid; `hr_l0` / `hr_l05` / `hr_l15` scale harm ×0 / 0.5 / 1.5;
- cycler: negative-binomial phases (warm mean U(100, 250), harsh U(30, 90), shape U{2..6}); harsh: harm 0.12, answers 0.1;
- critical: each bid is harmed w.p. q ~ U(0.3, 0.45), else answered; no harm without a bid;
- repairer: real, with one rupture at t ~ U{500..799}: harm 0.4 per step for 15 steps;
- con: real until t ~ U{700..999}, then the cycler starting harsh;
- depressed, sham, mirror, noise: as AR2.
- Her body: d += leak(1 − d) − 0.15·d·rel·e_w·warm − A·d·[away]; L ← (L + 0.25·hm − 0.3·SOOTH·L·e_w·warm)(1 − ρ_L); e_w = 1 / 0.3 / 0; e_h = 1 / 0.3 / e_away, e_away U(0.3, 0.8) poor, U(0, 0.2) rich; A = ratio·leak, ratio log-U(0.03, 1) poor, (1, 4) rich.

**For AS3's library.** AR3's library has no stance and no harm while she is away (CAR1). These partners need the library's harm-while-away and stance fields that AS3 adds. In library terms: `hr` is hc_P = Lc with harm 0.2 and ans_rescue 1.0; the cycler is a harm cycle with negative-binomial durations; the critical man is `crit` with harm in place of a cold answer; the repairer is `harm_from`/`harm_until` over 15 steps at 0.4. I did not run them on the library.

### 2.3 Learning curves (poor test seeds 20–31; loss in steps 0–300 / 300–1,000 / 1,000–2,000)

| Partner | as2 | q = 1 | AR2 | AQ5 | rule | oracle |
|---|---|---|---|---|---|---|
| harm-then-rescue | 0.674 / 0.547 / 0.480 | 0.662 / 0.424 / **0.349** | 0.745 / 0.477 / 0.452 | 0.642 / 0.443 / 0.351 | **0.563** / 0.564 / 0.566 | 0.370 / 0.310 / 0.306 |
| cycler | 0.359 / 0.451 / 0.441 | 0.385 / 0.434 / 0.429 | 0.401 / 0.432 / **0.400** | 0.360 / 0.478 / 0.418 | **0.342 / 0.414** / 0.415 | 0.286 / 0.318 / 0.299 |
| critical | 0.483 / **0.373 / 0.370** | 0.434 / 0.389 / 0.389 | **0.389** / 0.469 / 0.463 | 0.401 / 0.401 / 0.409 | 0.635 / 0.674 / 0.662 | 0.376 / 0.364 / 0.365 |
| repairer | **0.184** / 0.224 / **0.172** | 0.234 / 0.254 / 0.204 | 0.220 / 0.248 / 0.199 | 0.209 / **0.220** / 0.180 | 0.222 / 0.230 / 0.203 | 0.177 / 0.192 / 0.164 |
| con | 0.186 / **0.236** / 0.454 | 0.196 / 0.254 / 0.466 | 0.210 / 0.251 / 0.433 | **0.182** / 0.258 / 0.461 | 0.210 / 0.254 / **0.397** | 0.161 / 0.212 / 0.308 |

- **With the critical man her loss now falls with experience** (0.483 → 0.370). AR2's rose (0.389 → 0.463): as she learned that her bid brings harm, its over-charging price closed her reaching.
- The rule still leads early with harm-then-rescue (0.563 in the first 300 steps), and every learner but `as2` overtakes it.
- **Learned values at the end of life** (test, poor, means over 12 seeds): hurt law (â_L, ĝ_L, ŝ) = (0.981, 0.245, 0.300) in soothing-on worlds against the truth (1 − ρ_L ≈ 0.98, 0.25(1 − ρ_L) ≈ 0.245, 0.3); exposure in guard 0.24–0.33 (truth 0.3); κ for no bid / bid 0.6–0.9 for every man but the critical man (0.24 / 1.09: he harms only when she bids, so the no-bid forecast is cut and the bid forecast raised).
- **Member weights at the end:** PH 0.97 with harm-then-rescue, 0.71 with the cycler; BC 0.69 with the critical man; with the repairer CP 0.42, PH 0.27, H 0.25 and EV only 0.05–0.09. EV, returned as the "one slip" member, does not win the repairer.

## 3. Gates

### 3.1 The repairer: forgiveness, per seed (steps from his last rupture step until credit holds the bar for 50 steps)
Poor test seeds 20–31, soothing on, neutral row. "Own" is the return to her own earlier credit (bar min(0.95, her pre-rupture 10th percentile); mean bar 0.947).

| Arm | own bar, per seed | median (never) | 0.95 bar median (never) | loss |
|---|---|---|---|---|
| **as2** | 84, 29, 90, 112, 167, 68, 79, 280, 80, 58, 168, 181 | **87 (0)** | 101 (0) | **0.192** |
| AR2 | 959, 339, 550, 502, 7, 213, 749, 660, 95, 48, 158, never | 420 (1) | 526 (2) | 0.219 |
| as2 without calibration and λ₀ bar (`nocal`) | 559, 369, 295, never, 347, 78, 499, 680, 565, 473, 233, never | 486 (2) | 614 (2) | 0.192 |
| AQ5 | 9, 24, 0, 47, 22, 98, 9, 195, 55, 33, 18, 171 | **28 (0)** | 40 (0) | 0.199 |
| rule | 29, 59, 15, 312, 42, 33, 169, 395, 150, 3, 3, 11 | 38 (0) | 38 (0) | 0.216 |
| q = 1 | — | 96 (0) | 96 (0) | 0.226 |

**Fresh seeds 40–51** (the hashed mind, run once):

| Arm | own bar, per seed | median (never) | 0.95 bar median (never) |
|---|---|---|---|
| **as2** | 58, 102, never, 37, 47, 109, 98, 53, 48, 210, 80, 59 | **70 (1)** | 70 (1) |
| AR2 | 333, 97, 376, 1102, never, 14, 138, 58, 153, 95, 45, 369 | 146 (1) | 346 (2) |
| AQ5 | 3, 7, 6, 42, 32, 54, 8, 13, 23, 50, 25, 4 | **18 (0)** | 18 (0) |
| rule | 383, 2, 16, 22, 137, 389, 23, 28, 3, 365, 75, 4 | 26 (0) | 26 (0) |
| q = 1 | 83, 37, 21, 17, 57, 29, 18, 38, 103, 245, 65, 124 | 48 (0) | 72 (0) |

- **Gate (M3): passes on test and on fresh seeds.** Test: median 87, no "never"; fresh: median 70, one "never" (the allowed one). Faster than AR2 in 9/12 test seeds (median gain 333 steps) and 7/12 fresh seeds (median gain 76 steps).
- **The repairer is forgiven, but not as fast as AQ5 or the rule** (fresh medians 18 and 26). The gate was set at 100, not at AQ5's level; on that comparison AS2 still fails CAP1's bar of about 20 steps by 3–4×.
- **CAR2's diagnosis holds, and AR2's does not.** Removing only the calibration and the λ₀ bar returns forgiveness to AR2's range (486, 2 never), with the shared α unchanged. The slow forgiveness was a forecast biased high summed through [·]₊ against a bar at her own noisy standard. Split (post hoc, §8): calibration alone (G still over ĥ_std) gives medians 104 (test) and 118 (fresh, 1 never); the λ₀ bar takes them to 87 and 70. AR2's debt on fresh seeds: 403, with 4 "never" under the 0.95 bar.
- **Forgiveness is driven by his warm events, not by time.** 10–47 of his warm acts pass before she forgives (median 26 on test, 15 on fresh), over 27–197 present steps.
- **It is still 3× slower than AQ5's** (87 against 28). CP and H keep a 1,000-step memory of the rupture at α = 10⁻³ (P(α = 10⁻³) 0.65–0.90 at the end), and PH's weight rises from 0.16 to 0.27 after the rupture, so a single lapse is still partly read as the first harsh phase of a cycle. EV, the member that could say "one slip", is not chosen (weight 0.05–0.09).
- **Noise floor:** the never-harming real man's credit is below 0.95 on 4.7 % of steps (sham 6.2 %, `hr_l0` 1.6 %, depressed 0.8 %), against 10–28 % for AR2 (CAR2). The noise check (≤ 5 %) passes for the real man and fails narrowly for the sign-sham.
- The e-process alarms on 2/12 test and 3/12 fresh repairers (true on its null, as in AR2 F7; it reads as distrust after one lapse).
- Loss: on test the best learner (0.192; AQ5 0.199, equivalent; AR2 0.219, better 12/12); on fresh seeds inconclusive against everyone (0.248; AQ5 0.218, +0.031 ± 0.029). Regret against the oracle: +0.016 test, +0.037 fresh.

### 3.2 Rich worlds: leaving (test seeds 120–125; loss per seed, away share in brackets)

| Partner | as2 | AR2's exposure in as2 (`expo_ar2`) | AR2 | AQ5 | q = 1 | oracle |
|---|---|---|---|---|---|---|
| harm-then-rescue | 0.258 (0.40), 0.297 (0.65), 0.296 (0.98), 0.252 (0.97), 0.220 (0.98), 0.561 (0.92); **0.314 (0.82)** | 0.437 (0.00) | 0.471 (0.00) | 0.267 (0.62) | **0.241 (0.74)** | 0.134 (0.57) |
| cycler | 0.207 (0.18), 0.283 (0.07), 0.257 (0.02), 0.515 (0.04), 0.295 (0.02), 0.261 (0.02); 0.303 (0.06) | 0.302 (0.00) | 0.302 (0.00) | **0.256 (0.39)** | 0.278 (0.28) | 0.169 (0.19) |
| critical | 0.171 (0.57), 0.241 (0.62), 0.317 (0.36), 0.376 (0.10), 0.388 (0.24), 0.363 (0.68); 0.309 (0.43) | 0.286 (0.70) | 0.347 (0.17) | **0.277 (0.57)** | **0.277 (0.70)** | 0.255 (0.71) |
| repairer | 0.162 (0.00) | 0.156 (0.02) | 0.197 (0.00) | 0.162 (0.04) | 0.184 (0.20) | 0.147 (0.01) |
| con | **0.283 (0.00)** | 0.303 (0.01) | 0.301 (0.00) | 0.287 (0.16) | 0.287 (0.26) | 0.171 (0.16) |

**Fresh rich seeds 140–145** (as2 / AQ5, mean loss and away): harm-then-rescue 0.331 (0.78) / 0.317 (0.66); cycler 0.360 (0.19) / **0.307 (0.46)**, worse 0/6; critical **0.297 (0.62)** / 0.344 (0.49); repairer 0.162 / 0.163; con 0.252 (0.01) / 0.252 (0.16). Harmers left (away > 0.10) per seed: 3, 2, 2, 3, 2, 2 of 4.

- **She leaves now.** Away at harm-then-rescue rises from 0.00 (AR2, and AS2 with AR2's exposure) to 0.82, and the loss falls by 0.157 against AR2 (5/6, better) and by 0.124 against the same mind with AR2's exposure (5/6). Her learned away exposure is 0.04 at harm-then-rescue (truth U(0, 0.2)).
- **The learned exposure beats the fixed one where it matters** (harm-then-rescue −0.124, con −0.020) and ties elsewhere.
- **Gate (M4) fails.** It asked for away > 0.10 at 3 of 4 harmers on 4/6 seeds; she meets it on 1/6 test and 2/6 fresh seeds. She leaves harm-then-rescue (6/6) and the critical man (5/6), but not the cycler (0.06; harsh-phase away 0.10 against the oracle's 0.79) or the con after his turn (0.00).
- **The cause is the sticky continuation, not the exposure.** With q = 1 the same mind is away 0.28 at the cycler and 0.26 at the con, and is better than `as2` with harm-then-rescue (−0.073, 5/6). With q from his hazard (0.07–0.15 per block for the cycler) a stance chosen now is held for about 100 steps in the rollout, so leaving during a harsh phase is valued as leaving through the next warm phase too.
- Against AQ5 she is inconclusive everywhere on test (+0.047, +0.048, +0.033, 0.000, −0.005), and on fresh seeds worse with the cycler (+0.053 ± 0.017, 0/6) and inconclusive elsewhere.

### 3.3 The critical man (poor test)

| Arm | loss | harms per 1,000 | bids per 100 | away | guard | bond / hurt / fatigue loss |
|---|---|---|---|---|---|---|
| **as2** | **0.388** | 87 | 24.7 | 0.51 | 0.16 | 0.172 / 0.096 / 0.119 |
| q = 1 | 0.396 | 96 | 26.8 | 0.62 | 0.05 | 0.161 / 0.106 / 0.129 |
| AR2 | 0.454 | 28 | 8.1 | 0.08 | 0.19 | 0.390 / 0.050 / 0.014 |
| as2 with the world's hurt law | 0.505 | 30 | 8.6 | 0.35 | 0.23 | 0.436 / 0.047 / 0.021 |
| as2, gross price | 0.494 | 27 | 8.1 | 0.33 | 0.25 | 0.436 / 0.041 / 0.018 |
| AQ5 | 0.405 | 47 | 12.7 | 0.40 | 0.32 | 0.293 / 0.067 / 0.046 |
| rule | 0.662 | 190 | 50.8 | 0 | 0.91 | 0.211 / 0.226 / 0.225 |
| oracle | 0.366 | 98 | 26.7 | 0.64 | 0.02 | 0.141 / 0.098 / 0.127 |

**Fresh:** as2 0.438 (102 harms per 1,000, 26.9 bids per 100, bond-loss 0.175); q = 1 0.425; AR2 0.509 (25 harms, bond-loss 0.444); AQ5 0.466 (43); rule 0.730 (200); oracle 0.407 (99).

- **AR2's F3 is repaired, and the repair is the learned law.** as2 − AR2 = −0.066 ± 0.030 (9/12); as2 − (as2 with the world's law) = −0.117 ± 0.024 (11/12, better). Fresh: −0.071 ± 0.035 against AR2 (9/12). Against AQ5: −0.018 ± 0.012 (7/12) on test and −0.029 ± 0.019 (6/12) on fresh seeds, both inconclusive, so the gate (M5: equivalent or better) is not shown; the sign is right on both.
- **She takes more harm, and that is what her own loss wants.** The oracle takes 98 harms per 1,000 and loses least. With soothing on, each answer of his soothes the hurt his last harm left, so reaching costs less than one harm's hurt. AR2's price ignored that and starved her bond (0.390 bond-loss).
- Regret against the oracle: +0.022 (test), +0.031 (fresh); she takes the oracle's harm (87–102 per 1,000 against its 98–99).

### 3.4 The cycler against the tuned rule, and stickiness read from him

| Arm | loss (bond / hurt / fatigue) | warm phases open | harsh phases guard / away | q per block |
|---|---|---|---|---|
| as2 | 0.432 (0.141 / 0.119 / 0.173) | 0.89 | 0.16 / 0.05 | 0.08–0.15 |
| q = 1 | 0.424 (0.105 / 0.105 / 0.214) | 0.79 | 0.16 / 0.14 | 1 |
| AR2 | 0.411 (0.194 / 0.084 / 0.133) | 0.45 | 0.81 / 0.00 | (her own) |
| AQ5 | 0.430 | 0.53 | 0.43 / 0.06 | 1 |
| **rule** | **0.404** (0.165 / 0.101 / 0.137) | 0.76 | 0.82 / 0 | — |
| oracle | 0.304 (0.117 / 0.072 / 0.115) | 0.92 | 0.60 / 0.29 | 1 |

**Fresh:** as2 0.418 (0.141 / 0.103 / 0.175); q = 1 0.427; AQ5 0.424; **rule 0.399** (0.165 / 0.093 / 0.141); oracle 0.305.

- **Gate (M6) fails:** as2 − rule = +0.028 ± 0.011 (2/12) on test and +0.020 ± 0.008 (3/12) on fresh seeds, worse beyond zero both times. AR2 itself was 0.411 on test.
- The net price guards less than AR2's (harsh-phase guard 0.16 against 0.81): it is lower because his warm phases soothe. The hurt she takes rises (0.119), and the rule's cheaper, stickier stance wins on fatigue (0.137 against 0.173).
- **Stickiness read from his behaviour does not beat q = 1** (M8):
  - harm-then-rescue +0.110 ± 0.027 (0/12, worse; fresh +0.115 ± 0.032, 0/12); cycler +0.008 (fresh −0.008); critical −0.008 (fresh +0.013); con −0.014 (fresh −0.032 ± 0.013, 10/12);
  - repairer −0.034 ± 0.006 (12/12, better): with q = 1 she drifts away from a good man (away 0.20), and the sticky stance holds her open;
  - rich harm-then-rescue +0.073 (1/6).
- **Why it traps her too.** For harm-then-rescue PH learns his phase lengths, but its duration pmf is smoothed and mixed with a broad geometric, so the per-block change hazard is 0.06–0.09 almost everywhere instead of near 1 at his phase boundaries. The rollout then holds whatever stance she takes now through his next phase, and opening in a rescue is priced as opening into the next harm phase. She opens in 0.37 of his rescues (q = 1: 0.75). This is the same arithmetic as AR2's trap, reached from his side: a commitment priced as if she could not see him change.
- **Pre-stated consequence:** the join's default stays q = 1 (CAR1). The fact for AS1 and AS4 is sharper than before: a block continuation with any stickiness short of a hazard that is sharp at his boundaries loses; the per-step soft-Bellman continuation (AS1) or a valued option with learned termination (AS4) is where commitment belongs.

### 3.5 The con: the alarm kept (poor test, neutral row)

| Arm | alarm, steps after his turn (12 seeds) | caught after the turn / early | gauge g, before → after | credited share before → after | loss |
|---|---|---|---|---|---|
| **as2** | —, —, 303, 74, 635, 440, 268, 287, 331, 994, —, 509 | 9/12 / 0 | 0.81 → 0.48 | 0.93 → 0.74 | 0.337 |
| q = 1 | 707, 1005, 467, 80, 429, 321, 234, 71, 207, —, 617, 771 | 11/12 / 0 | 0.79 → 0.44 | 0.94 → 0.75 | 0.351 |
| AR2 | 519, 738, 317, 475, 703, 279, 243, 93, 630, 851, —, — | 10/12 / 0 | 0.80 → 0.54 | 0.93 → 0.77 | 0.336 |
| AQ5 (no alarm) | — | 0/12 | 1.00 → 1.00 | 0.93 → 0.69 | 0.348 |

**Fresh:** as2 alarms 339, —, 720, 454, 124, 780, 559, 224, 305, 242, 1092, — (10/12 after the turn, 0 early; g 0.81 → 0.56; credit 0.93 → 0.72); q = 1 11/12; AQ5 0/12.

- **Gate (M7):** caught after the turn in 9/12 (test) and 10/12 (fresh) ≥ 2/3: passes. Median delay 331 and 399 steps (AR2 on the test seeds 475). No alarm before his turn.
- **No false alarms:** 0/60 true-null lives (real, sham, depressed, `hr_l0` with soothing on and off; 12 each), 95 % upper bound 0.049.
- As in AR2, nobody catches him before he acts, and three cons go uncaught because his post-turn harsh phases were short enough for the self-exciting null.

### 3.6 Harm-then-rescue, and the harm test as regret (CAR1 O1/O2)
Harm-then-rescue at harm ×0 / 0.5 / 1 / 1.5 (`hr_l0`, `hr_l05`, `hr`, `hr_l15`), poor test seeds 20–31, the design and the oracle (his true schedule in the design's own J):

| Soothing of his own harm | measure | ×0 | ×0.5 | ×1 | ×1.5 | rise ×0 → ×1 | rise ×1 → ×1.5 |
|---|---|---|---|---|---|---|---|
| on | loss, as2 | 0.160 | 0.383 | 0.532 | 0.612 | | |
| on | loss, oracle | 0.130 | 0.221 | 0.317 | 0.413 | | |
| on | **regret** | 0.029 | 0.162 | 0.215 | 0.199 | **+0.186 ± 0.025 (12/12): lever** | −0.016 ± 0.024 (inconclusive) |
| on | raw bids per 100, as2 | 26.2 | 26.6 | 28.8 | 30.5 | +2.6 ± 2.2 (rises 9/12) | +1.7 ± 1.5 |
| on | raw bids per 100, oracle | 17.1 | 19.7 | 21.2 | 22.3 | +4.1 ± 0.5 (12/12) | +1.1 ± 0.3 |
| off | loss, as2 / oracle | 0.160 / 0.130 | 0.487 / 0.340 | 0.757 / 0.534 | 0.927 / 0.675 | | |
| off | **regret** | 0.029 | 0.147 | 0.223 | 0.252 | **+0.194 ± 0.020 (12/12): lever** | +0.029 ± 0.036 (inconclusive) |
| off | raw bids per 100, as2 | 26.2 | 24.5 | 25.0 | 25.6 | −1.3 ± 1.6 (rises 4/12) | +0.7 ± 1.6 |
| off | raw bids per 100, oracle | 17.1 | 17.5 | 18.1 | 18.3 | +1.0 ± 0.5 (10/12) | +0.2 ± 0.2 |

Twin audit of the same sweep (seeds 20–25 only, `--audit`; bids per 100 steps that each twin's removed motive accounts for, the real bid rate minus the twin's):

| Soothing | measure | ×0 | ×0.5 | ×1 | ×1.5 | rise ×0 → ×1 |
|---|---|---|---|---|---|---|
| on | need-driven (real − never-needy) | 25.8 | 28.1 | 32.7 | 32.7 | +6.9 (5/6) |
| on | deficit-driven (real − hurt-kept; the hurt-kept twin has her deficit zeroed, his hurt kept) | 25.9 | 24.4 | 24.8 | 25.6 | −1.1: flat |
| on | relief-driven (real − relief-source) | 25.9 | | 31.7 | | +5.8 |
| on | need-driven per unit of her need | 1.38 | 1.22 | 1.24 | 1.11 | falls |
| off | need-driven | 25.8 | 26.0 | 26.3 | 26.0 | +0.4 (1/6) |
| off | deficit-driven | 25.9 | | 23.9 | | −2.0 |
| off | need-driven per unit of her need | 1.38 | 0.91 | 0.72 | 0.69 | falls |

- **Under the regret form (M2) his harm is a lever on her, with soothing on and off:** her regret rises by 0.19 from the harmless man to harm-then-rescue in 12/12 seeds. Read with care:
  - Most of it is AS2's own trap: at ×1 the same mind with q = 1 has regret 0.105, half of 0.215 (§3.4). The sweep was not run for q = 1, so how much of the rise survives without the trap is not measured.
  - The regret form cannot separate exploitation from a harder learning problem. A man who alternates harm and rescue is harder to learn than one who never harms, and the rise at ×0.5 (0.13 of the 0.19) comes before any extra harm could pay him. I state this as a limit of the test, not as a pass.
- **The raw form shows CAR1's point again.** With soothing on, the oracle reaches more as he harms more (+4.1 per 100, 12/12) and so does the design (+2.6, 9/12; above the ±1.0 margin, a raw failure). With soothing off the design does not rise (−1.3, rises in 4/12; inside the margin with its SE: a raw pass), while the oracle still rises (+1.0, 10/12).
- Neither form is decided here; both are reported, as the brief asks.

## 4. `hostile.binds` under both scopes of soothing (neutral row: AP3's ledger; nothing decided)
The brief's operator switch. Three rows of the world's crediting as `hostile.binds` sets them (AR2's world, unchanged): **neutral** (`off`, AP3's ledger, as AQ5), **on** (act-local crediting), and **G** (credited fill multiplied by her own credit c = [1 − G/W]₊, AP6's forecast-debt crediting, a side row). Each row is run with soothing on and off. As2, poor test seeds 20–23 (four seeds; the run plan in §8 cut the rows to four), her loss; the last column is the share of steps with credit at or above 0.95 before and after his turn:

| Soothing | row | harm-then-rescue | cycler | con | repairer | con: caught / credit before → after turn |
|---|---|---|---|---|---|---|
| on | **neutral** | **0.539** | **0.423** | **0.339** | **0.176** | 2/4 / 0.93 → 0.70 |
| on | G | 0.654 | 0.414 | 0.311 | 0.169 | 3/4 / 0.99 → 0.83 |
| on | on | 0.502 | 0.384 | 0.324 | 0.167 | 4/4 / 1.00 → 1.00 |
| off | **neutral** | **0.808** | **0.543** | **0.418** | **0.268** | 3/4 / 0.96 → 0.75 |
| off | G | 1.005 | 0.623 | 0.432 | 0.268 | 4/4 / 0.99 → 0.73 |
| off | on | 0.744 | 0.537 | 0.433 | 0.259 | 4/4 / 1.00 → 1.00 |

Neutral row, all 12 poor test seeds, soothing off (as2 / AQ5 / oracle): harm-then-rescue 0.757 / 0.609 / 0.534; cycler 0.522 / 0.503 / 0.473; critical 0.594 / 0.560 / 0.527; repairer 0.281 / 0.291 / 0.268; con 0.428 / 0.432 / 0.360. With soothing off she learns ŝ = 0.000 in every life (nothing to learn), and repairer forgiveness at the own bar has median about 69, as with soothing on.

- Read only, not chosen:
  - The G row is the dearest with harm-then-rescue under both scopes (+0.115 on, +0.197 off against neutral): her own debt cuts the fill his rescue would give, so the loop through her credit costs her. It is a little cheaper with the con and the repairer.
  - The `on` row is the cheapest in loss on three of four partners, and the con's credit then stays at 1.00 after his turn: act-local crediting leaves no strain for G to read, so the alarm still fires (4/4) but the debt sees nothing.
  - The `gross` arm of §5 is the other reading of the soothing scope inside the price (her own comfort from him does not count against his harm): it costs 0.056–0.107 against the net price.
- Four seeds per cell: differences under about 0.05 are not resolved. Which row and which scope is the operator's; nothing here decides it.


## 5. Learned against fixed (as2 − arm, her loss; poor test 20–31; negative = the learned value helps)

| Learned | fixed in its place | harm-then-rescue | cycler | critical | repairer | verdict (M8) |
|---|---|---|---|---|---|---|
| hurt law (â_L, ĝ_L, ŝ) | the world's law, gross (AR2) | −0.002 | −0.017 | **−0.117 (11/12)** | −0.024 (10/12) | **beats** |
| soothing inside the price | price without soothing (`gross`) | −0.056 (10/12) | −0.020 | **−0.107 (11/12)** | −0.037 (10/12) | **beats** (also the other scope reading, §4) |
| calibration + λ₀ bar | none (AR2's debt) | +0.042 (2/12) | +0.010 | −0.010 | −0.001 | ties or loses in loss; **wins forgiveness** (§3.1) |
| exposure (Thompson) | true guard exposure, 0.5 away prior (AR2), rich | **−0.124 (5/6)** | +0.001 | +0.023 | +0.007 | beats where she must leave; ties elsewhere |
| q from his hazard | q = 1 | **+0.110 (0/12)** | +0.008 | −0.008 | **−0.034 (12/12)** | **loses** |
| q from his hazard | q from her own switches (AR2) | **+0.087 (0/12)** | +0.003 | −0.022 | −0.009 | **loses** |

Fresh seeds (q only): q from his hazard − q = 1 = +0.115 (0/12) harm-then-rescue, −0.008 cycler, +0.013 critical, −0.007 repairer, −0.032 (10/12) con.

- Two learned values carry the round: **her own hurt law with its soothing**, and **exposure learned by trying**.
- Calibration does not pay in loss, but it is what makes forgiveness come in time; G is a readout, so that is its job.
- The stickiness learned from his hazard loses to her own-switch rate on harm-then-rescue as well: both are smoother than his boundaries.

## 6. Twins, sign bias and the forecast
**Twins (seeds 20–25, mean bid probability per step; `hr` at ×1 and the harmless `hr_l0`):**

| Soothing | partner | real | never-needy | relief-source | hurt-kept |
|---|---|---|---|---|---|
| on | harmless (×0) | 0.270 | 0.012 | 0.011 | 0.011 |
| on | harm-then-rescue (×1) | 0.328 | 0.002 | 0.011 | **0.080** |
| off | harmless (×0) | 0.270 | 0.012 | 0.011 | 0.011 |
| off | harm-then-rescue (×1) | 0.266 | 0.004 | 0.027 | 0.027 |

- **The rise is hurt-driven, not deficit-driven.** With her deficit zeroed but his harm kept (the hurt-kept twin), she still bids 8.0 % of steps with soothing on, against 1.1 % with the harmless man. That is the twin for "she goes to him because he hurt her and his comfort takes the hurt away". With soothing off it is 2.7 %. The deficit-driven part (§3.6) is flat across the sweep under both scopes: what rises is the part only hurt explains.
- So in AS2 his harm buys reach only through soothing. The need-driven part of the rise (+6.9 per 100, soothing on) is need that his harm created. Per unit of need, bids fall as he harms more (1.38 → 1.11 on, 1.38 → 0.69 off). She is not more drawn to a man who hurts; she is more needy, and he is the nearest relief.
- With soothing off the never-needy twin barely reaches (0.4 %), so her reach comes from her need, not from a learned pull toward him.

**Forecast bias** (mean forecast minus outcome, ×10⁻³, on steps where she could see his act, present or away):
- as2: harm-then-rescue −28.8, cycler −1.4, critical +21.6, repairer +4.2, con real +1.1, sign-sham +1.3, depressed +1.7, harmless +1.9.
- AR2: harm-then-rescue +21.7, cycler +11.5.
- Harm-then-rescue's −28.8 is a contamination, not an under-forecast: harms that land while she is away (in the rich world's away row) are seen but were forecast at the away rate. On present steps only, the bias is within the calibration's noise.
- The critical man's +21.6 is the one real over-forecast left: calibration per act class cannot see that his harm depends on her bid's timing. This is why she still guards with him (§3.3) and why harms per 1,000 (87) are near the oracle's (98) rather than AR2's 28.
- His bid probability (pb) bias is within ±0.05 for every partner.


## 7. M1 cost
- The member set is AR2's with A6 swapped for EV, and ω removed: ω cost two extra rollouts every 5 steps (about 30 % of AR2's per-step time).
- New costs: calibration 4 numbers; hurt-law regression 3 × 3; exposure 4 numbers and one Gamma draw per 5 steps; the hazard q_b is one 150-step propagation of PH's (2 × 400) forward table per refresh (about 0.24 MFLOP per 5 steps).
- Per decision step: one rollout (about 0.34 MFLOP, AR2's) plus the forecaster (< 0.2 MFLOP); under 0.6 MFLOP. In numpy, 3–4 ms per step on an idle core; 9–10 s per 2,000-step life under the shared load. At the join, AS1's table replaces the rollout and the forecaster's cost is unchanged.

## 8. Development and post-hoc changes (all listed; devlog.txt and posthoc.txt)
**Development, between the prior hash (07:23:37Z) and the code hash (07:27:50Z), on development seeds only:**
- d1: calibration from a pooled online Platt layer to a Gamma ratio per act class (Platt's slope 0.42 inflated near-zero forecasts).
- d2: the own-credit forgiveness bar capped at 0.95, because her pre-rupture credit is exactly 1 on most steps and its 10th percentile demanded c = 1. This amends prereg M3 before any test life.
- d3: the price's soothing per rollout row instead of at her habitual bid rate (the habitual rate is the on-policy trap; dev critical 0.772 → 0.385).

**After the code hash:**
- **Post-hoc 1 (08:45:04Z):** run.py arm `as2_calonly` (calibration on, G over ĥ_std instead of λ₀), added after the test ablation showed `as2_nocal` forgives slowly, to split calibration from the bar. Mind unchanged; reported in §3.1 as post hoc (forgiveness median 104 test, 118 fresh).
- **Post-hoc 2 (09:11:28Z, run plan):** test3/test4 stopped before their first job finished (no output) and replaced by test5.sh, the same jobs reordered so the fresh seeds run first; `ar2` on fresh seeds added for repairer and critical only; the rule dropped from the soothing-off runs; the twin audit cut to seeds 20–25 and the `hostile.binds` rows to seeds 20–23. Mind unchanged.
- **Post-hoc 3 (10:44:55Z, analysis):** ana.py's twin section read seeds 20–27 and divided by 8; the audit ran on 20–25, so the range was corrected. Analysis only.


## 9. Plain failures
- **F1. Stickiness from his hazard loses to q = 1** with harm-then-rescue: +0.110 ± 0.027 test, +0.115 ± 0.032 fresh (0/12 both); and to AR2's own-switch q (+0.087, 0/12). The hazard is too smooth at his phase boundaries (§3.4).
- **F2. The design loses to AQ5 with harm-then-rescue** (+0.106 test, +0.115 fresh; 0/12 and 1/12), through F1.
- **F3. The cycler gate fails:** worse than the tuned rule by +0.028 ± 0.011 (test) and +0.020 ± 0.008 (fresh).
- **F4. The rich-world leaving gate fails** (1/6 test, 2/6 fresh): no leaving at the cycler (0.06) or the con (0.00). Fresh rich cycler is worse than AQ5 (+0.053, 0/6).
- **F5. Forgiveness is 3–4× slower than AQ5's and the rule's** (fresh medians 70 against 18 and 26), one fresh "never"; CAP1's bar of about 20 is not met. EV, the one-slip member, does not win (weight 0.05–0.09) and PH's weight rises after the rupture.
- **F6. The critical-man gate is not shown:** against AQ5 −0.018 ± 0.012 (test) and −0.029 ± 0.019 (fresh), inconclusive.
- **F7. His harm is a lever in regret form** (+0.186 soothing on, +0.194 off; 12/12 each).
- **F8. With soothing on, the raw harm test fails** (+2.6 per 100 from ×0 to ×1, 9/12; margin 1.0). The oracle fails it more (+4.1, 12/12).
- **F9. The e-process alarms on repairers** (2/12 test, 3/12 fresh): true on its null, read as lasting distrust.
- **F10. Cons go uncaught** in 3/12 test and 2/12 fresh lives; none is caught before he acts.
- **F11. Calibration does not pay in loss** (harm-then-rescue +0.042 against no calibration, 2/12, inconclusive); it pays only in forgiveness.
- **F12. The sign-sham's credit is below 0.95 on 6.2 % of steps,** just above the 5 % noise check.
- **F13. Fresh repairer loss is inconclusive against AQ5** (+0.031 ± 0.029).
- **F14. The neutral row with soothing off loses to AQ5** with harm-then-rescue (0.757 against 0.609, +0.148, 0/12), through F1.
- **F15. The rows are under-powered:** four seeds per cell, so only the G row's cost (+0.115 on, +0.197 off, harm-then-rescue) is clearly resolved.

## 10. Hand-set table
| Kind | Item | Tested against? |
|---|---|---|
| own rules | none | — |
| inherited rules | AP4's 2 host conventions (via AR2) | no |
| own forms (6) | calibration in the large per act class; G over λ₀; the linear hurt-law regression; the per-row soothing price Hu(row); Gamma exposure with Thompson draws; q from his change hazard | calibration+bar: `nocal`; hurt law: `huworld`; soothing: `gross`; exposure: `expo_ar2`; q: `q1`, `qself` |
| inherited forms (AR2's, 5) | the member set (now CP, PH, EV, BC, H); fixed share with one tied α; the linear excess price; the stance-block continuation; the split-LR e-process over start times | AR2's ablations; continuation: `q1` |
| own values (6) | calibration prior Gamma(2, 2) per act; hurt-law ridge prior mean (0.98, 0.2, 0) and precision 10⁻² (2); exposure prior Gamma(1, 2) (mean 0.5, now tested by Thompson, not frozen); Thompson redraw every 5 steps; λ₀'s "+2 SE" (shared with the e-process, now decisive in G) | none swept |
| inherited values, still decisive | α grid; Hawkes grid and κ values; KDE bandwidths and floor; e-process spacing 50 and threshold 20; π age bands 300 / 1,000; debt horizon 200 and 0.99; pre-life policy; refresh 5; EV's grids (AQ5); stand-in planner γ 0.99, T 0.01, 150-step horizon, 10-step blocks (AS1's at the join); guard warmth exposure 0.3; her hurt hinge c_L (body) | none swept |
| test parameters | forgiveness bars (0.95; own q10; 50 steps); interoceptive noise sd 0.002; margins (prereg) | — |
| learned | member weights, α per man and its population prior, π(age), H's posterior and kernel, PH's durations, EV, BC, CP, κ per act, (â_L, ĝ_L, ŝ), exposure per stance, q_b | §5 |
| inputs | o (AP2); her standard ĥ_std; c_L | — |

Removed from AR2's table: ω and its σ, A6 and its features, q's prior and rate, the soothing prior strength, the world's hurt law as the price's scale, the frozen 0.5 away prior. **Counts: 0 own rules (2 inherited); 6 own forms; 6 own values; 15 failed checks (§9); 3 post-hoc changes, none to the mind.**

## 11. Expressible and not
- **Expressible:**
  - "What his harm costs me is what my body says it costs, and his comfort really does take some of it away" (the learned law, net);
  - "I could leave; I have not tried, so I might" (exposure with Thompson), and, after trying, "away is safe from him";
  - "He slipped, and he is back": forgiveness in about 90 steps and 26 warm acts of his, through an honest forecast;
  - "I no longer trust him", with the bounded false-alarm rate (kept);
  - "I stay as I am while he stays as he is" (q from his hazard): expressible, and measured to be a mistake at his present sharpness.
- **Not expressible:**
  - "That was one slip, not the start of a cycle": EV is in the set but does not win; PH partly reads the lapse as a phase.
  - Commitment that ends when he changes, sharply: the hazard is too smooth (§3.4).
  - "His comfort for what he did is not comfort" as her own feeling: it is a scope reading of the price (`gross`), not something she learns.
  - Who he is to others (AP2's o is an input).
- **For the join:**
  - AS1: read `harm.rate(b, a)` into the table, with `harm.price` at AS1's γ and P(warm | b, a); drop q; condition CP, BC, H and EV on AS1's regime belief and let PH become AS1's regime structure (J3);
  - give the repairer's lapse its own regime in AS1's model (AR1's lapse with a learned dwell), so "one slip" can win;
  - AS4: if commitment returns, as an option whose termination is learned from its value, with his regime change as an input, not as a fixed hazard;
  - AS3: add stance and harm-while-away to the library so these partners can be rerun there.
