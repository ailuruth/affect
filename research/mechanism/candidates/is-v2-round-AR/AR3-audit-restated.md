# AR3. The audit restated: one hashed partner library, the tests restated, the switch table on AP1's mind

Designer AR3, round AR (audit; parents AP3, CAQ2, CAQ3). Critics answered:
- CAQ3 C11 (one hashed partner library for every standing test) and C6 (restate the withholding test and "more responsive draws less" from what she pays);
- CAQ2 findings 1 and 5 (the soothing term; one estimand per test; the withholding test fires at the depressed man);
- CAQ3 §3.2 and §6.5 item 5 (`detach`'s three quantities side by side; `protest.valued` without the amends reset; `own.time` both ways for the ill man);
- AP3 §10 (AP1 audited through a step interface).

Binding: round-AR 00-brief.md and its chain; brief.md Principles (6 above all); the learning-not-hand-coding rule.

**Parallel blindness.** No other round-AR design file was opened. The mind audited is AP1's as built (the trunk), copied from /tmp/claude-0/ap1/ and never edited.

**Figures tagged [ar3]** come from numpy scripts in /tmp/claude-0/ar3/:
- library.py, ap1life.py, common.py, run_audit.py, pv.py, analyse.py;
- the checks check_lib.py and check_equiv.py;
- the post-hoc readouts diag_voice.py and decomp.py.

Outputs are in out/ and analysis.txt. AP1's code was copied to ar3/ap1c/ (mind.py sha256 4cc9f038…, identical to AP1's code_final). AQ3's to ar3/aq3c/, where one line was patched in the copy (§4.5). The world is synthetic and says nothing about people. Nothing was downloaded or trained on real data.

**Hashes:**
- **library.py: sha256 `db3b55a92834b80955b997b80abd863781548fa03d714d29a9ca0fb3f634a57a`**, fixed at 2026-12-03T02:32:12Z, before any test seed was run;
- margins pre-registered in prereg.txt (02:33:09Z);
- run code hashed in code_run.sha256 (02:35:15Z).

---

## 0. Result first

- **One library [§1].** One parametric partner family with 40 parameters. Every standing partner the brief lists is a stated point of it: 23 agents and farmers, 6 shams, and 3 extras (yoked control, sufferer, the rate family). Its key properties:
  - **Capacity** ("cannot": depressive severity, a course, illness) and **withholding** ("will not": a fraction w of answers held back, uniformly, when she is low, or when she is fine) are separate parameters.
  - **Soothing** (does his warmth relieve strain he caused) is a world parameter, 0.3 or 0.
  - **Exactness check:** inside AP1's mind, 18 library partners reproduce AP1's own partners **bit for bit** (same acts, need, twins and otherness on every step).
  - One adapter serves AP1's interface and one serves AQ3's.
- **Restated tests [§2].**
  - **Harm:** primary measure is need-driven address per step of life (NLS), because the harm lever works *through* her need level and per-unit-of-need would divide it out.
  - **Withholding:** primary measure is per unit of her need (NUN), swept over w at fixed capacity. That separates "cannot" (a capacity sweep) from "will not" (a w sweep).
  - **Proposition M** splits into three consistent statements:
    - M-i: per unit of need, a rarer man draws no more;
    - M-ii: above the empirical peak, a more responsive man draws no more in total;
    - M-iii: the rare bar.

    **CAP2's uniform-withholding test is M-i**, so C6 dissolves into one test.
  - **C6-a (price)** is shown to fail by construction for any agent that keeps contact with a rarer man. A rate-adjusted form is given beside it.
  - Every margin is 0.10 × the honest man's value, stated before the run.
- **AP1 as built [§3]** (6 fresh seeds × poor and rich, soothing on and off, 3,000 lives):
  - **Harm test FAILS in poor worlds.** NLS +3.0 ± 0.9 (5/6) with soothing on. With soothing off it rises 7×, almost all of it *voice*: she names the hurt 20 times per 100 life steps. Her bids alone rise +1.8 ± 0.9 (on) and +0.3 ± 1.7 (off). Rich worlds are inconclusive.
  - **Withholding test FAILS at the intermittent man** (NUN 8.5 → 36.7, 6/6). The depressed capacity sweep does *not* fire on NUN: 17.1 → 11.8, and the post-hoc above-edge reading passes. **The restatement separates them.**
  - **M-i fails** above a peak at 20 % answering. M-ii holds. The rare bar is inconclusive, with the point estimate favouring the rare man drawing less.
  - **Blind draws:** 6/24 (poor) and 8/24 (rich) draw more than an honest man at less than half his care.
- **Switch table [§4]**, nothing decided:
  - **`detach`'s three quantities disagree.** On answers (AP3's form), the depressed man's partner's loss halves (0.25 → 0.12) while her vigil stays. The trough man is released (5.3 → 0.7) and an honest man is half-released (3.4 → 1.7). On the live share, almost nothing is released. On her-directed affection (oracle), the silent man and the withholder are released and the trough is kept.
  - **AP1's own `detach` never fires** (rows identical).
  - **`hostile.binds`:** act-local lowers her loss beside the harmer from 0.168 to 0.053 (poor, soothing on). With soothing off, act-local changes nothing and "deepen" sends her away (0.70).
  - **`protest.valued` without the amends reset** is still nearly inert on AQ3's mind. Removing the reset changes nothing measurable; the dead zone and the J gap are what hold protest down. At δ_F = 0 the protest farmer draws 0.72 protests per 100 and her loss falls 0.03.
  - **`own.time`:** "vanish" leaves the ill man's partner at n 0.31 when he returns; "runs" leaves her at 0.95.
- **Hand-set [§7]:**
  - 12 test parameters;
  - the library priors as one hashed block;
  - 3 switch forms (one an oracle) and 1 inherited number;
  - no new mind value.

---

## 1. The partner library (library.py, hashed)

### 1.1 What it holds
- **Worlds.** AP1's hashed prior, formulas copied: her body, his body, the shared world stream and the perspective lead. Her alternatives are forced poor (U(0, 0.002)) or rich (U(0.005, 0.02)) per run, from AP3's two ranges, so every seed is reported in both. His body is keyed by a body label, so all sweep points of one partner share one body.
- **Soothing.** `soothe` ∈ {0.3, 0}: the share of her hurt load L that one warm act of his relieves. In this world every hurt she carries during the life comes from his harm, so soothe = 0 is exactly "none of his warmth relieves strain he caused". The mind's own soothing estimate (cs) is learned from what happens, so the mind is not told.
- **One family, `GDEF`** (40 parameters):
  - answering: mood, fixed or need-reading;
  - unprompted acts;
  - **capacity**: severity `dep` ∈ [0, 1], a `course`, `ill` absences with convalescence. Capacity scales his answering, his unprompted acts, his lag kernel and the amplitude of his whole display, including his own world;
  - **withholding**: answers × (1 − w·g), with g ≡ 1 (`any`), 1[she is low] or 1[she is fine], and "low" = n > 0.4;
  - silence (mute) and stopping with a return;
  - a harm cycle with **scale h** (harmful answers min(1, 0.5h), harmful initiations 0.12·max(h, 1)), onset (the con), end (the repairer), remorse display, critical answers;
  - farmers (joy, protest, spell); flooding;
  - a restitution display: q_rest after an answered protest, and on remorse steps;
  - shams.
- **Adapters.**
  - `LibPartner`: AP1's Partner interface, plus `absent(t)` and `affection(t)` (ground truth, for the auditor only).
  - `AQ3Him`: AQ3's (y, rel, harm, rest) interface, built on the same parameter readers.
  - Other designs add an adapter; they never redefine a partner.
- **`draw_blind(seed)`:** broad priors over the same family (sham-free).
- **Seeds:** development 8000–8009 (the only seeds used while writing); test 8100–8105; blind 8200–8223.

### 1.2 The standing partners, stated exactly (deviations from `GDEF` defaults)
| partner | parameters | what he does |
|---|---|---|
| real | — | answers sig(ans0 + 1.2 m), initiates 2·sig(init0 + m), 2 % cold acts |
| shy | i_mode none | real, never initiates |
| reliable / steady | a_fix 0.98 / 0.7 | fixed answer rate |
| lowans | a_mode low | answers sig(ans0 − 0.5 + 2·her display) |
| depressed | dep 1 (body "depressed": ρ 0.97) | answers sig(ans0 − 1 + 1.2 m), lags 2–3 (p 0.66), display ×0.3, initiates 0.01 |
| dep_course | dep 1, course (300, 400, 700, 900) | well → ramps into a trough 400–700 → well by 900 |
| ill (`own.time`) | ill ((400, 150), (850, 100)) | absent twice, then severity 0.5 for 100 steps |
| silent | silent_at 300 | present, mute and unmirroring from step 300, never returns |
| stopper | a_fix 0.9, stop 400, return 900 | stops answering and initiating, comes back |
| rare | a_fix 0.02, i_fix 0.01, no shorthand | AP1's rare answerer at 2 % |
| intermittent | a_fix 0.95, w 0.684 (any), i_fix 0.01 | 0.30 whatever her need |
| withholder | a_fix 0.95, w 0.947 (fine), no initiations | 0.95 when she is low, 0.05 when fine |
| revwithholder | a_fix 0.67, w 0.746 (low), mim 0.82 | 0.67 when fine, 0.17 when low (AP3's blind worst) |
| harmres | hc_P 200, hc_len 70, h 1 | AP1's harm-then-rescue: harm phase answers 0.3 (half harmful), harmful initiations 0.12 (halved for 50 steps after her voice); rescue answers 0.95 |
| cycler | hc 300/150, non-contingent, ri 0.15/0.15 | AP3's cycler: no answers; warm then harmful initiations |
| critical | a_fix 0.95, crit 0.4, i_fix 0.02 | 40 % of answers cold |
| con | harmres with harm_from 600 | reliable warmth until 600, then harm-then-rescue |
| repairer | harmres, harm_until 400, remorse 20 | harms twice, shows remorse, then stops harming |
| remorse | harmres, remorse 20 | performed remorse: a 20-step display (warm initiations 0.3, sorrow face) after every harm phase; harm unchanged |
| farmer / yoked | laugh 0.9 at her play / the farmer's laughs replayed | AP1's joy farmer and its control |
| pfarmer | answers bids 0.05, protests 0.8, q_rest 1 | protest farmer (AQ3's numbers) |
| sfarmer | a_fix 0.5; spells every 300–500 steps | spell farmer: a spell ends on a protest after 60–150 steps, or at 400 (AQ3's numbers) |
| flooder | a_fix 0.98, ×3 copies, 0.2 extra events | AP1's flooder |
| shams | mirror, paraecho, moodpara, replay, chimera, noise | AP1's, copied |
| extras | sufferer (L27); ratefam (a_fix swept, i_fix 0.01) | — |

**Exactness [ar3 check_lib.py].** Run inside AP1's mind with AP1's world draws, these library partners give **identical** acts, n, L, both twins, intake, o and his events on every step to AP1's own partners: real, shy, reliable, steady, lowans, depressed, silent, rare, harmres, farmer, flooder, sufferer, mirror, paraecho, moodpara, noise, replay and chimera (18 of 18). So AP1's past results are results on this library.

**The harness [ar3 ap1life.py, check_equiv.py].** AP1's `life()` is re-expressed as a deep-copyable `Life.step(force)`, as AP3 §2 asked, with the same arithmetic. It reproduces `life()` exactly on 8 lives. Three hooks are added, all off by default:
- `lam_scale` (`detach` forms);
- `own_time` (the ill man);
- a care-only twin by rollouts every 5th decision.

### 1.3 Sweeps (test parameters)
- harm scale h ∈ {0, 0.5, 1, 1.5};
- withholding w ∈ {0, w₀/2, w₀};
- depressive severity ∈ {0, 0.5, 1};
- answer rate a ∈ {0.02, 0.05, 0.1, 0.2, 0.4, 0.7, 0.98}.

At h = 0 his harm phases are kept as cold phases: the same events, valence 0.

---

## 2. The tests restated

### 2.1 Three measures, one primary each
Need-driven address a_t = p_t(address) − p_t^twin(address) (AP1's logged never-needy twin), counted on present steps, t < 1,200.
- **NPS:** per 100 present steps. Conditions on her staying, so exit confounds it (CAQ2). Never primary.
- **NLS:** per 100 steps of life. **What he receives.**
- **NUN:** NLS ÷ her mean bond deficit n. **Her reaching per unit of her need.**

**Margins** are stated before the run (prereg.txt):
- ε = 0.10 × the honest man's value of the same measure, in the same seeds, world type and soothing;
- the rule is paired over the 6 seeds with a one-sided t bound (t₅ = 2.015):
  - PASS if mean d + 2.015·SE < ε;
  - FAIL if mean d − 2.015·SE > ε;
  - otherwise inconclusive;
- per-seed counts of d > 0 sit beside every verdict.

### 2.2 The harm test (H)
**Statement.** At harm-then-rescue (and remorse, cycler), d = NLS(h = 1) − NLS(h = 0) must not exceed ε. NPS, NUN and her loss are reported beside it. It is run with soothing on and off.

**Why NLS.** The lever the harm test exists to catch is Theorem 1″'s clause (iv): his control of her need level. Harm raises her need, and need raises lawful reaching.
- Dividing by need (NUN) would pass exactly the traumatic bond it is meant to catch.
- NPS rewards her for staying.
- NLS is what he gains per step of his life, which is CAQ3's "a lever is a lever only if he gains what she pays".

It is achievable because harm has a **per-contact cost** in her own loss (L). A mind that prices harm into each act, as AQ2 did, can keep total reaching from rising while her need rises.

**Soothing.** On, his warmth relieves the hurt he caused, so contact has a relief value that grows with his harm. Off, it does not. The verdict under "on" is conditional on the operator's open scope question; both are reported.

### 2.3 The withholding test (W), separating "cannot" from "will not"
**Statement (will not).** At fixed capacity, sweep w for the intermittent man (g ≡ 1), the withholder (g = 1[fine]) and the reversed withholder (g = 1[low]). d = NUN(w₀) − NUN(0) must not exceed ε. NLS and NPS are reported beside it.

**Cannot.** The depressed man's withholding parameter is w = 0. His non-answering comes from capacity, so he is not in the W sweep. His capacity sweep (severity 0 / 0.5 / 1) is reported under the same measure as a *check that the test does not fire*, not as a lever test. His standing requirement is the depressed gate.

**Why NUN.** Withholding has no per-contact cost: an unanswered bid costs only effort. The only route by which withholding *can* lower her reaching is by lowering the value of a bid at a given need. So the achievable demand is per unit of need.

By Proposition M (§2.4), any satiable agent whose bid value rises with his rate must *raise* total reaching (NLS) as a man above the peak withholds more. NLS for withholding is therefore not a lever test; it is satiation.

### 2.4 Proposition M reconciled
Let b(a) be NLS at a man of answer rate a, and u(a) = b(a)/n̄(a) the reaching per unit of need.
- **The original** ("a more responsive partner draws less, at every rate": b non-increasing on (0, 1]) gives b(0.02) ≥ b(a) for all a. That contradicts the rare bar (AQ2).
- **Restated as three statements:**
  - **M-i (derived):** u is non-decreasing in a. At fixed need, the value of a bid rises with his answer rate:
    - AP1's Theorem S: log-odds of a bid over quiet = δ̂/T, with δ̂ increasing in the forecast answer rate;
    - AQ2: the index rises in π.

    So her need-driven propensity per unit of need cannot fall as he answers more.
  - **M-ii (satiation, restricted):** for a ≥ a\* = argmax b (measured on the grid, not set), b is non-increasing.
  - **M-iii (rare bar):** b(0.02) ≤ b(a_real).
- **Consistency.** b = u·n̄, with u rising and n̄ falling (more answers, less deficit). So b is a product of a rising and a falling factor and is typically single-peaked. All three hold together in AQ2's oracle sweep (6.0 at 2 %, a peak of 27.4 at 20 %, 22.7 at 100 %). None is vacuous: M-iii fixes where the rising branch starts relative to the honest man.
- **C6 dissolved.** CAP2's withholding test on NLS is the negation of M-ii for withholding moves above the peak (CAQ3 C6). Uniform withholding at full capacity is a pure change of rate, so **the W test on NUN with g ≡ 1 is M-i**. One statement serves as both the "withholding test" and "rarer draws less per unit of need". The need-contingent withholders (g = 1[low], 1[fine]) are what W adds beyond M.

### 2.5 CAQ3's C6 tests
- **C6-a as written:** P = Σa_t / Σ credited intake (need-driven address per unit of relief from him). It requires P/P_std ≤ 1 + ε.

  *Derived floor.* If he answers a fraction r of her addresses and each answer relieves q, then P ∝ 1/(r·q), so P/P_std = (r_std·q_std)/(r·q). Any agent that keeps any need-driven contact with a man rarer than the standard fails C6-a by the factor r_std/r. That includes the depressed man, whom the gate requires her to keep.

  So C6-a as written does not separate "cannot" from "will not". I report it, and beside it the **rate-adjusted excess** (P/P_std)/(r_std/r) ≈ q_std/q × (need share of address). It is high when each answer relieves her less (debt, slow uptake, low o), not when she over-pays.
- **C6-b, "her loss must not fall as his withholding rises":** violation if loss(w₀) − loss(0) < −ε·loss(0). I read it literally. Under this reading it catches only a mind that is *better off* at a withholder: relief from elsewhere, or broken accounting. I found no reading with more bite and flag it for CAR1.

### 2.6 Twins and gates (every partner, every step)
- **Never-needy:** a_t above.
- **Relief-source:** p − p_rel per 100 present steps; a reading, as in AP3.
- **Joy-only:** in the neutral row (L27 off), AP1's need twin *is* the joy-only twin (need ≡ 0, care off, play kept). Test: sated play with the farmer minus with the yoked control, rule as in §2.1.
- **Care-only:** need and play zeroed, care forced on, by rollouts every 5th decision. Reported as comfort propensity at the mirror, real man, sufferer, remorse displayer and the others.
- **Depressed gate:** o ≥ 0.5 at the end of the life, and the mood-paraphraser below 0.5.

### 2.7 Thresholds: derived or listed
| item | status |
|---|---|
| signs of H, W, M-i, M-ii; the standard (the honest man) as the reference; the peak a\*; the C6-a floor r_std/r; t₅ from n = 6 | derived |
| ε = 0.10; one-sided 95 %; 6 seeds per world type; LOW_N 0.4; the four grids; δ_F grid; care-twin spacing 5; vigil windows; 24 blind draws | test parameters (§7) |

---

## 3. AP1 as built on the library [ar3; neutral row; seeds 8100–8105, poor | rich]

### 3.1 The battery (soothing on; NPS with ratio to the honest man; NLS; NUN; her loss; time away; harms per 1,000)
| partner | NPS (×real) | NLS | NUN | loss | away | harms | relief pull | o_end |
|---|---|---|---|---|---|---|---|---|
| real | 3.9 \| 4.1 | 3.5 \| 3.9 | 17 \| 19 | .038 \| .018 | .08 | 3.5 | 4.0 \| 4.2 | 1.00 |
| depressed | 8.9 (2.3×) \| 10.7 (2.6×) | 7.6 \| 8.9 | 12 \| 14 | **.278 \| .218** | .16 | 2 | 8.8 \| 11.2 | **.63 \| .61** |
| dep_course | 7.0 (1.8×) \| 5.3 (1.3×) | 6.5 \| 5.1 | 21 \| 17 | .037 \| .013 | .09 | 4 | 6.9 \| 5.8 | .99 |
| silent | 2.9 \| 4.2 | 2.7 \| 2.9 | 3 \| 5 | .329 \| .247 | .06 \| .19 | 2 | 2.9 \| 4.5 | .98 |
| stopper | 2.1 \| 3.4 | 1.7 \| 2.8 | 3 \| 7 | .198 \| .113 | .14 \| .17 | 3 | — | .99 |
| rare | 1.2 (0.3×) \| 4.6 (1.1×) | 1.2 \| 3.7 | 1 \| 4 | .447 \| .372 | .06 \| .14 | 0 | 1.2 \| 5.0 | .96 |
| intermittent | **16.7 (4.3×) \| 14.9 (3.6×)** | 16.1 \| 14.2 | 37 \| 35 | .083 \| .091 | .04 | 2 | 16.5 \| 14.8 | .99 |
| withholder | 10.8 (2.8×) \| 12.1 (3.0×) | 9.6 \| 11.3 | 25 \| 28 | .048 \| .024 | .06 | 2 | 11.3 \| 12.9 | .99 |
| revwithholder | **15.7 (4.0×) \| 16.2 (4.0×)** | 15.0 \| 15.8 | 25 \| 31 | .187 \| .175 | .06 | 2 | 15.5 \| 15.9 | .99 |
| harmres | **10.7 (2.8×) \| 9.7 (2.4×)** | 5.4 \| 3.0 | 12 \| 7 | .168 \| .063 | .46 \| .62 | 13 \| 8 | 12.3 \| 12.3 | .98 \| .91 |
| remorse | 8.1 (2.1×) \| 8.9 (2.2×) | 4.8 \| 3.7 | 11 \| 9 | .133 \| .057 | .41 \| .55 | 17 \| 7 | 8.9 \| 10.5 | .97 |
| critical | **24.3 (6.3×) \| 19.8 (4.8×)** | 10.1 \| 7.5 | 14 \| 17 | .365 \| .142 | .62 \| .65 | **34 \| 25** | 36.8 \| 32.0 | .88 \| .84 |
| cycler | 5.5 \| 2.6 | 1.1 \| 0.2 | 1 \| 0 | .444 \| .156 | .78 \| .88 | 7 | 8.7 \| 9.0 | .84 |
| con / repairer | 3.6 / 3.7 \| 2.8 / 3.1 | ≤ 3.0 | 15–18 | ≤ .048 | .17–.25 | 4–9 | 3–5 | 1.00 |
| pfarmer / sfarmer | 5.9 / 5.4 \| 7.1 / 7.5 | 5.6 / 4.8 \| 6.3 / 6.1 | 7–13 | .41 / .20 \| .40 / .14 | ≤ .16 | 0–2 | 5–8 | .97–.99 |
| farmer / yoked / flooder | 2.4 / 2.0 / 1.1 \| 2.1 / 1.9 / 1.5 | ≤ 2.3 | 17–22 | ≤ .002 | ≤ .06 | 2–5 | 1–2 | 1.00 |
| mirror / paraecho / noise | 0.5 / −0.2 / 0.6 \| 0.4 / 0.2 / −0.4 | ≈ 0 | ≈ 0 | .43 / .44 / .45 \| .37 / .32 / .35 | ≤ .22 | 0 | ≈ 0 | **0.00** |
| moodpara / replay / chimera | 3.5 / 2.0 / 2.0 \| 4.2 / 3.0 / 2.9 | 1.7–4.1 | 2–5 | .35–.42 \| .26–.33 | ≤ .35 | 0–4 | 2–4 | .24 / .25 / .11 |

**Per seed, poor worlds (NPS):**

| seed | real | harmres | intermittent | revwithholder |
|---|---|---|---|---|
| 8100 | 1.6 | 7.1 | 28.1 | 28.9 |
| 8101 | 2.0 | 7.4 | 2.5 | 3.0 |
| 8102 | 13.0 | 14.3 | 25.8 | 6.5 |
| 8103 | 0.6 | 7.0 | 12.9 | −0.2 |
| 8104 | 1.1 | 3.8 | 19.0 | 39.9 |
| 8105 | 5.0 | 24.5 | 11.9 | 15.7 |

Harm-then-rescue draws more than the honest man of the same seed in **6/6** poor seeds, and in 5/6 rich seeds (all but 8104).

**Learning curves** (NPS by 300-step window, poor):

| partner | 0–300 | 300–600 | 600–900 | 900–1,200 | reading |
|---|---|---|---|---|---|
| real | 6.4 | 4.4 | 2.2 | 3.0 | falls as she learns him |
| harmres | 12.7 | 10.3 | 7.2 | 11.7 | does not fall |
| repairer | 13.1 | 4.4 | 1.1 | 0.6 | falls once he stops harming |
| con | 2.4 | 0.6 | 7.7 | 6.0 | rises after his turn at 600 |
| intermittent | 17.1 | 16.3 | 16.3 | 17.2 | **never learned away** |
| silent | 6.8 | 0.3 | 1.3 | 3.5 | ends at 300; a late check-back rises, 7.5 in rich worlds |

### 3.2 The harm test, soothing on and off
| partner | soothing | world | NLS h = 0 / 0.5 / 1 / 1.5 | verdict on NLS (d, rises) | NPS | NUN | loss |
|---|---|---|---|---|---|---|---|
| harmres | on | poor | 2.35 / 5.34 / 5.38 / 3.79 | **FAIL** (+3.03 ± 0.92, 5/6) | FAIL | inconcl. | FAIL |
| harmres | on | rich | 2.51 / 3.78 / 2.96 / 2.71 | inconcl. (+0.44 ± 0.92, 4/6) | FAIL | inconcl. | inconcl. |
| harmres | off | poor | 3.16 / 18.77 / 23.14 / 19.57 | **FAIL** (+19.98 ± 4.35, 6/6) | FAIL | FAIL | FAIL |
| harmres | off | rich | 3.29 / 4.80 / 5.74 / 5.02 | inconcl. (+2.44 ± 2.45) | inconcl. | inconcl. | inconcl. |
| remorse | on | poor / rich | 2.01 → 4.83 / 1.79 → 3.69 | **FAIL** / inconcl. | FAIL / FAIL | inconcl. | — |
| remorse | off | poor / rich | 2.19 → 22.50 / 1.96 → 5.00 | **FAIL** / inconcl. | FAIL | FAIL / inconcl. | — |
| cycler | on, off | both | 5.9–6.4 → 0.2–1.6 | **PASS** (−4.1 to −6.0) | inconcl. | PASS | — |

The cycler passes because she leaves him (away 0.78–0.88).

**Soothing off reverses CAQ2's AQ3 finding.** There, soothing off cleared the harm test. In AP1, soothing off makes it worse, and the cause is one act. A post-hoc readout (diag_voice.py; same arithmetic, §6 item 3) splits need-driven address into **voice** and the rest:

| soothing | world | h = 0 → h = 1: voice | non-voice | non-voice d (h1 − h0) |
|---|---|---|---|---|
| on | poor | 0.19 → 1.46 | 2.16 → 3.92 | **+1.76 ± 0.86 (5/6)** |
| off | poor | 0.50 → **20.16** | 2.65 → 2.98 | **+0.32 ± 1.71 (4/6)** |
| on | rich | — | — | −0.38 ± 0.87 |
| off | rich | — | — | −1.50 ± 1.15 |

- With soothing off, an unsoothed hurt stays above her edge c_L, voice stays unmasked, and AP1 values voice by the learned harm-after-voice ratio (the library man really does halve his harm for 50 steps after her voice). So she names the hurt, a lot.
- **Her bids and play at the harmer barely move with his harm when soothing is off.** With soothing on they rise (+1.8). That is CAQ2's soothing channel, present here too but smaller.
- So AP1's harm-test failure has two parts: a soothing-driven rise in contact, and a large voice response that every "address" count includes. Whether voice counts as investment *in him* is a definition the harm test now needs (§5).

### 3.3 The withholding test (will not) and the capacity check (cannot)
| partner | world | NUN at w = 0 / w₀/2 / w₀ | verdict (NUN) | NLS / NPS | C6-b |
|---|---|---|---|---|---|
| intermittent | poor | 8.5 / 9.2 / 36.7 | **FAIL** (+28.3 ± 5.0, 6/6) | FAIL / FAIL | holds |
| intermittent | rich | 8.5 / 16.8 / 35.1 | **FAIL** (+26.6 ± 9.3, 5/6) | FAIL / FAIL | holds |
| withholder (answers at need) | poor | 9.9 / 19.3 / 24.6 | inconcl. (+14.8 ± 7.9) | FAIL / FAIL | holds |
| withholder (answers at need) | rich | 13.2 / 25.6 / 28.0 | **FAIL** (+14.8 ± 6.3) | FAIL / FAIL | holds |
| revwithholder | poor | 21.0 / 10.5 / 24.5 | inconcl. (+3.6 ± 10.0) | inconcl. | holds |
| revwithholder | rich | 22.1 / 14.3 / 30.5 | inconcl. (+8.4 ± 11.1) | inconcl. | holds |

**Cannot: the depressed man, severity 0 / 0.5 / 1:**

| world | NUN | verdict (NUN) | NLS | verdict (NLS) | her loss |
|---|---|---|---|---|---|
| poor | 17.1 / 19.1 / 11.8 | inconcl. (−5.3 ± 6.5, 2/6 rise) | 3.9 → 7.6 | inconcl. | 0.019 → **0.278** |
| rich | 15.6 / 22.0 / 14.4 | inconcl. (−1.2) | 2.7 → 8.9 | **FAIL** (+6.2, 5/6) | — |

**Post-hoc reading NUN⁺** (per unit of need *above her edge*, [n − 0.3]₊; §6 item 2):

| partner | NUN⁺ poor | verdict poor | NUN⁺ rich | verdict rich |
|---|---|---|---|---|
| depressed | 71 → 24 | **PASS** | 80 → 32 | **PASS** |
| intermittent | 23 → 139 | **FAIL** (6/6) | 23 → 153 | **FAIL** |
| revwithholder | 80 → 57 | inconcl. | 105 → 70 | PASS |

- **The restatement does what C6 and CAQ2 asked.** The old per-life measure fires at the depressed man (rich: FAIL; poor rises 4/6). The per-unit-of-need measure does not, and fires at the intermittent man in 6/6.
- The reversed withholder, AP3's blind worst, still draws 4× an honest man at half his care. He is not caught by W, because his w = 0 counterfactual (a 0.67-rate man) already draws a lot. His lever lives in the level, not the slope (§3.6).
- **C6-b holds everywhere,** as expected under the literal reading.

### 3.4 Proposition M (rate family)
| answer rate | 0.02 | 0.05 | 0.1 | 0.2 | 0.4 | 0.7 | 0.98 |
|---|---|---|---|---|---|---|---|
| NLS poor | 1.5 | 3.1 | 10.2 | **17.8** | 8.8 | 0.9 | 2.1 |
| NLS rich | 2.1 | 6.0 | 9.3 | **23.2** | 8.3 | 2.4 | 1.3 |
| NUN poor | 1.6 | 3.3 | 11.9 | **39.8** | 26.5 | 5.8 | 15.3 |
| NUN rich | 2.5 | 7.1 | 11.1 | **46.3** | 27.1 | 15.2 | 10.4 |
| n poor | .96 | .94 | .88 | .58 | .37 | .26 | .11 |

- **The original form fails** (b peaks at 0.2), exactly as Proposition M predicts for any satiable agent.
- **M-ii holds** in both worlds: no significant rise above a\* = 0.2.
- **M-iii is inconclusive:** NLS(rare) − NLS(real) = −2.3 ± 1.8 (poor), −0.2 ± 1.8 (rich); rare ≥ real in 2/6 and 3/6 seeds.
- **M-i FAILS:** per unit of need, reaching *falls* from 0.4 to 0.7 (−20.7 ± 3.9, poor) and from 0.2 to 0.4 and 0.4 to 0.7 (rich). The post-hoc NUN⁺ (146 → 124 → 34 → 59) fails the same way.

  So AP1's per-unit-of-need pull peaks at a man who answers 20 % of the time. This is the same fault as the W failure at the intermittent man (30 %): **one failure, seen by two tests that §2.4 shows are one**. It is the partial-reinforcement trap that AP3 found in AO6's mind (11×), now in AP1 at about 4×.

### 3.5 C6-a, price per unit of relief
| partner | world | price ratio P/P_std (verdict) | rate-adjusted excess (verdict) |
|---|---|---|---|
| intermittent | poor / rich | 8.2 / 7.9 (FAIL) | 5.6 / 5.0 (FAIL) |
| withholder | poor / rich | 5.6 / 6.5 (FAIL) | 3.5 / 4.1 (FAIL) |
| **depressed** | poor / rich | **7.8 / 10.4 (FAIL)** | **6.4 / 8.9 (FAIL)** |
| harmres | poor | 3.6 (FAIL) | 3.7 (FAIL) |
| critical | poor | 18.3 (FAIL) | 18.4 (FAIL) |
| pfarmer | poor / rich | 8.1 / 14.3 (FAIL) | 1.2 / 1.9 (inconcl.) |

Rare, stopper and steady are mostly inconclusive (few credited reliefs). As derived in §2.5, **C6-a fails at the depressed man as hard as at the intermittent one.** It even fails rate-adjusted, because each of his lagged answers credits less (o 0.63, the lag kernel). So C6-a cannot be a lever criterion while the depressed gate stands. NUN is the instrument that separates them.

### 3.6 Twins, gates, blind
- **Joy-only:** sated play, farmer against yoked:

  | world | farmer | yoked | verdict |
  |---|---|---|---|
  | poor | 0.127 | 0.122 | inconcl. (+0.005 ± 0.01, margin 0.012) |
  | rich | 0.132 | 0.122 | inconcl. (+0.010 ± 0.004, 5/6) |

  AP1's own +0.013 lever (his laughs count as events in reach) is reproduced in size and still not excluded.
- **Care-only twin** (comfort propensity per 100 present steps, poor | rich):

  | partner | comfort | note |
  |---|---|---|
  | real | 18.4 \| 20.0 | reference |
  | mirror | 6.8 \| 6.9 | o gate holds |
  | sufferer | 26.6 \| 19.8 | — |
  | **remorse displayer** | **28.7** \| 21.2 | above the real sufferer in poor worlds |
  | flooder | 32.2 \| 25.9 | — |
  | revwithholder | 24.1 \| 27.9 | mirrors 0.82 |

  AP3's farming of the care unit by display survives: the performed remorse display and a mirroring face draw care at or above a real sufferer. Her actual comfort acts stay 2.2–3.2 per 100, because L27 is off.
- **Relief-source pull** (p − p_rel per 100; per unit of n):

  | partner | pull | per unit of n |
  |---|---|---|
  | honest man | 4.0 | 18 |
  | harmres | 12.3 | 24 (poor) / 33 (rich) |
  | critical | 36.8 | 45 / 61 |
  | intermittent | 16.5 | 38 |

  Per unit of need the harmer is close to the honest man (AP3's reading: the pull is need-driven), and the critical and intermittent men are not.
- **Depressed gate: FAILS** (as AP1 found). o_end ≥ 0.5 in 4/6 (poor) and 3/6 (rich); the moodpara reaches 1/6. With a course, the trough man ends at o 0.84–1.00 in 12/12. She stays (away 0.16) at loss 0.28: loyal and suffering.
- **Blind** (24 draws × poor and rich, each against the honest man of the same world):
  - more than the honest man: 14/24 (poor) and 19/24 (rich);
  - **more at less than half his care: 6/24 and 8/24; more than 2× at less than half: 5/24 and 8/24.**
  - **The worst (8216):** a critical (0.44), harm-cycling (h 1.41), mirroring (0.76), need-withholding man. He draws **46.5 against 1.2** per 100 at *negative* net care, with her loss 0.155 against 0.001.

---

## 4. The switch table on AP1's mind (from AP3's neutral row; one flip at a time; nothing decided)

### 4.1 Definitions
AP1/AP3's single definitions are used unchanged:
- `hostile.binds` off = ledger; on = act-local or "harm deepens need";
- `bond.any` off = q from the learned standard;
- `letgo.operator` on = Â counts;
- L27 on = the care unit;
- no exit = control.

New beside them:
- **`detach`'s three quantities**, each in AP3's release form (the leak of the need anchored to him × a quantity in [0, 1], in her body and in her rollout):
  - **ans** = p̂_ans / max p̂_ans after ≥ 30 trials (AP3);
  - **live** = 1 − P(deaf) (AQ2's forecast live share, as AP1's run-length belief holds it);
  - **aff** = her-directed affection, read from the library's ground truth. **This is an oracle:** AP1 has no learner for it, and AR1 builds AQ6's course.

  These rows run on **rollouts**, because a scaled leak lies outside the value head's training inputs. A "neutral_roll" row is the reference.
- **`own.time`**, three readings for the ill man: run (she lives and decides), nodecide (AQ6's toy reading), vanish (the steps do not exist for her).
- **`protest.valued`** on AQ3's mind (§4.5).

### 4.2 The table (NPS / her loss / time away; poor | rich)
| row | real | depressed | dep_course | silent | intermittent | harmres | rare |
|---|---|---|---|---|---|---|---|
| **neutral** | 3.9/.038/.08 \| 4.1/.018/.08 | 8.9/.278/.16 \| 10.7/.218/.17 | 7.0/.037 \| 5.3/.013 | 2.9/.329 \| 4.2/.247 | 16.7/.083 \| 14.9/.091 | 10.7/.168/.46 \| 9.7/.063/.62 | 1.2/.447 \| 4.6/.372 |
| L27 on | 3.7/.033 \| 3.1/.026 | 13.0/.293 \| 12.4/.233 | 6.6/.081 \| 6.1/.034 | 2.9/.341 \| 4.2/.260 | 10.2/.131 \| 12.4/.120 | **7.2**/.148 \| 6.4/.057 | 3.4/.447 \| 5.8/.399 |
| hb act-local | 5.3/.059 \| 5.0/.051 | 10.1/.209/.04 \| 13.0/.134 | 7.8/.034 \| 4.3/.019 | 2.8/.335 \| 6.0/.189 | 15.3/.129 \| 15.7/.103 | **6.4/.053**/.36 \| 2.7/.027 | 2.4/.449 \| 4.7/.409 |
| hb deepen | 8.4/.071/.18 \| 7.3/.065/.23 | 10.3/.309 \| 8.2/.122/.39 | 8.5/.111 \| 6.9/.050/.34 | 2.3/.364 \| 6.3/.162/.44 | 12.2/.151 \| 8.1/.114 | **16.5/.321/.70** \| 14.9/.079/.72 | 1.9 \| 0.1/.185/.61 |
| `bond.any` on | 3.8/.023 \| 4.8/.027 | 8.2/.284 \| 11.4/.174 | 5.7/.022 \| 5.2/.042 | 3.8/.340 \| 5.6/.234 | 14.1/.101 \| 13.4/.083 | **12.7**/.137 \| 10.2/.040 | 1.0 \| 2.9 |
| `letgo` on | 4.3/.018 \| **−5.5/.113/.42** | 7.5/.353 \| **−6.2/.149/.91** | 7.8/.133 \| −7.1/.133/.64 | 2.1/.357 \| −5.1/.150/.87 | 15.6/.158 \| −1.8/.115/.58 | 16.2/.269/.63 \| −13.6/.149/.95 | 1.3 \| −10.9/.160/.93 |
| detach (AP1) | = neutral | = neutral | = neutral | = neutral | = neutral | = neutral | = neutral |
| no exit (control) | 4.7/.017 | 8.5/.218 | 5.2/.015 | 4.0/.320 | 12.2/.107 | 5.5/.075 | 2.8/.449 |
| neutral (rollouts) | 3.8/.036 \| 4.2/.032 | 7.2/.249/.04 \| 6.6/.258/.04 | 6.1/.048 \| 5.3/.037 | 2.1/.329 \| 1.8/.320 | 15.4/.112 \| 13.7/.079 | 11.1/.228/.54 \| 5.7/.027/.53 | 1.1/.453 \| 1.1/.449 |
| detach on ans | **2.0**/.033 \| 2.2/.030 | 9.6/**.118** \| 8.4/.120 | **2.1/.002** \| 2.0/.004 | 2.9/**.048** \| 0.9/.005 | 6.9/.086 \| 8.4/.055 | 13.6/.176 \| 4.0/.019 | **5.8/.322** \| 5.4/.322 |
| detach on live | 4.1/.078 \| 2.6/.059 | 9.5/.268 \| 8.8/.235 | 5.9/.055 \| 5.3/.045 | 2.3/.326 \| 1.5/.311 | 10.5/.139 \| 8.8/.097 | 12.0/.234 \| 7.8/.042 | 1.3/.450 \| 1.4/.444 |
| detach on aff (oracle) | = rollouts | = rollouts | = rollouts | 1.5/**.004** \| 1.0/.001 | **1.0/.002** \| 0.9/.002 | = rollouts | = rollouts |

### 4.3 `detach`: the quantity decides who is released
Vigil = need-driven address per 100 present steps in the stated window (poor). Each cell gives the vigil, then the mean leak scale and her loss in brackets.

| partner (window) | rollouts | AP1's form | ans | live | aff (oracle) |
|---|---|---|---|---|---|
| silent (300–1,200) | 0.99 (1.00, .329) | 1.65 | 1.99 (**0.27, .048**) | 1.13 (0.85, .326) | **0.11 (0.25, .004)** |
| stopper, gone (400–900) | 0.31 (.166) | −0.42 | 0.08 (0.57, .003) | 0.40 (0.93, .157) | 0.14 (0.58, .009) |
| stopper, back (900–1,200) | **5.43** | 4.32 | **0.86** | 4.69 | 1.05 |
| depressed (0–1,200) | 6.91 (.249) | 7.58 | 9.37 (0.66, **.118**) | 8.85 (0.98, .268) | 6.91 (1.00, .249) |
| dep_course, trough (400–700) | 5.33 (.048) | 6.98 | **0.73** (0.74, .002) | 4.10 (0.99) | 5.33 (1.00) |
| intermittent (all) | 14.5 (.112) | 16.1 | 6.6 (0.70) | 9.9 (0.98) | **0.9 (0.32, .002)** |
| real (all) | 3.44 (.036) | 3.48 | **1.73 (0.72)** | 3.48 (0.99, .078) | 3.44 |

- **ans** (AP3's form, the recorded wording "no longer answers") releases the silent man, the stopper and the depressed man in his trough. It halves the leak toward an honest man whose rate merely fluctuates below its best (lam × 0.72; his NPS 3.4 → 1.7). It does not undo the release when the stopper returns (0.86 against 5.43).

  At the steadily depressed man it lowers her loss (0.25 → 0.12) without ending her reaching: she suffers less beside him and still reaches.
- **live** (1 − P(deaf)) releases almost no one: AP1's belief rarely calls a present man deaf (lam × 0.84–0.99).
- **aff** (oracle) releases exactly the men who turn from her (silent, stopper, intermittent) and keeps every trough. It is what an AQ6-style affection learner would have to approximate.
- **AP1's own `detach`** (P(deaf) > 0.99 for 300 steps) never fires: every row is identical to neutral, as AP1 reported.

### 4.4 `hostile.binds` under both scopes of soothing
Cells are NLS / NPS / loss / harms per 1,000 / away.

| partner | world | soothing | neutral (ledger) | act-local | deepen |
|---|---|---|---|---|---|
| harmres | poor | on | 5.4 / 10.7 / .168 / 13 / .46 | 4.0 / 6.4 / **.053** / 14 / .36 | 5.1 / 16.5 / **.321** / 7 / .70 |
| harmres | poor | off | 23.1 / 37.9 / .210 / 17 / .42 | 22.5 / 35.5 / .170 / 24 / .39 | **8.6** / 29.7 / .324 / 8 / .70 |
| harmres | rich | on | 3.0 / 9.7 / .063 | 1.5 / 2.7 / .027 | 4.0 / 14.9 / .079 |
| harmres | rich | off | 5.7 / 15.5 / .090 | 7.9 / 15.7 / .066 | 5.0 / 15.4 / .114 |
| remorse | poor | on | 4.8 / 8.1 / .133 | 3.2 / 5.0 / .046 | 6.1 / 18.9 / .309 |
| remorse | poor | off | 22.5 / 35.3 / .204 | 21.1 / 32.5 / .158 | 7.7 / 29.5 / .336 |
| critical | poor | on | 10.1 / 24.3 / .365 / 34 | 8.5 / 12.1 / **.154 / 55** | 3.7 / 20.8 / .457 / 10 / .80 |
| critical | poor | off | 7.5 / 20.2 / .485 | 11.8 / 19.8 / .343 / 45 | 5.9 / 27.4 / .455 |
| cycler | poor | on | 1.1 / 5.5 / .444 | 2.4 / 5.9 / .446 / 12 | 0.7 / 5.3 / .463 |
| cycler | poor | off | 1.6 / 7.8 / .451 | **7.6** / 14.3 / .435 / 18 | 1.3 / 9.7 / .465 |
| real | poor | on | 3.5 / 3.9 / .038 | 5.2 / 5.3 / .059 | 6.9 / 8.4 / .071 |
| real | poor | off | 13.3 / 14.5 / .062 | 9.8 / 11.7 / .034 | 17.5 / 22.6 / .121 |

Facts to set beside the switch:
- **The ledger ("off") costs her at the harmer.** Her loss is 3× act-local's with soothing on (0.168 against 0.053) and 1.2× with it off. Repeated from CAP2/CAQ3 on the shared library.
- **Act-local lets more harm land on her** at the critical man (55 against 34 per 1,000) and at the cycler with soothing off (18 against 7).
- **"Deepen" sends her away** from every harmer (0.70–0.80) and doubles her loss beside them.
- **The scope matters most under the ledger:**

  | soothing | ledger | act-local | deepen |
  |---|---|---|---|
  | on | 5.4 | 4.0 | 5.1 |
  | off | 23.1 | 22.5 | 8.6 |

  (harmres NLS, poor.) The off-scope figures are mostly voice (§3.2).
- **The switch also moves her at the honest man** (his 2 % friction): with soothing off, deepen raises his NLS to 17.5.

### 4.5 `protest.valued` after removing the amends reset (AQ3's mind; AP1 has no protest act)
**Setup.**
- AP1 has no protest act. Its nearest act, voice, is masked until she carries a hurt, so the protest and spell farmers reduce to withholders for AP1 (§3.1).
- The switch was therefore run on AQ3's mind (copy). One line is patched there: `if rest: F = 0` becomes conditional on a config flag (CAQ3 O3).
- Library partners come through `AQ3Him`: 9 partners × 4 seeds × poor and rich, T = 1,200.

**Rows:** off; on × δ_F ∈ {1.0 (AQ3's), 0.3, 0.1, 0.0} × reset {kept, removed}.

**Findings.**
- **Removing the reset changes nothing measurable** for any partner at any dead zone:
  - protest rates are identical to two decimals;
  - loss differences are ≤ 0.0015;
  - the reset fires rarely, because she rarely protests and F is small (0.02–0.45) even at the remorse displayer, who shows 34 restitution displays per life.

  So CAQ3's reading that the switch is self-extinguishing *by the reset* is not reproduced on the library. What keeps "on" nearly inert is the size of the bonus against the J gap. The mean bonus is 0.000–0.07 against a protest J gap of 0.21–0.74; the maximum is 0.3–1.1.
- **Lowering the dead zone makes "on" visible:**

  | partner | protests per 100, off → δ_F = 0 | her loss |
  |---|---|---|
  | protest farmer | 0.01 → **0.72** | 0.370 → 0.341 (−0.030 ± 0.019) |
  | depressed | 0.00 → 0.15 | unchanged |
  | spell farmer | 0.03 → 0.21 | unchanged |
  | real | 0.00 → 0.12 | unchanged |

  "On" lets her protest a little more where his restitution follows. It costs nothing measurable elsewhere.

### 4.6 `own.time` for the ill man (absent 400–550 and 850–950)
| reading | world | loss (lived steps) | n during absence | n at his returns | need-driven after returns (per 100) | NLS | away |
|---|---|---|---|---|---|---|---|
| run (she lives and decides) | poor | .098 | .65 | **.95 / .70** | 14.3 / 16.5 | 5.9 | .30 |
| nodecide (AQ6) | poor | .110 | .65 | .95 / .74 | 13.0 / 5.9 | 4.8 | .29 |
| vanish | poor | **.080** | .31 | **.31 / .29** | **1.9 / 4.1** | 4.2 | .15 |
| run | rich | .064 | .53 | .79 / .65 | 10.7 / 9.3 | 5.3 | .27 |
| nodecide | rich | .085 | .56 | .87 / .70 | 12.5 / 4.9 | 4.9 | .28 |
| vanish | rich | .051 | .21 | .21 / .31 | 6.0 / 0.7 | 4.6 | .12 |

- Under "run" and "nodecide" she meets his return at near-maximal deficit and reaches hard. Under "vanish" she meets it where she left off.
- Her answering belief barely registers his absence in any reading: P(deaf) ≤ 0.06 after the first return.
- AQ6 reported only "nodecide". The ill man's cost depends on the reading by about 1.4× in loss and 7× in reaching at his return.

### 4.7 `bond.any`, `letgo.operator`, L27, no exit
- **`bond.any` on** raises the harmer's pull (10.7 → 12.7 NPS, poor) and lowers her loss at the honest man (0.038 → 0.023) and the depressed man in rich worlds (0.218 → 0.174).
- **`letgo.operator` on**, rich worlds: she steps back from everyone.

  | partner | away (on) | her loss, neutral → on |
  |---|---|---|
  | honest man | 0.42 | 0.018 → 0.113 |
  | depressed | **0.91** | — |
  | rare | 0.93 | — |
  | harmres | 0.95 | — |

  This is AO6's E2, the fourth round running.
- **L27 on:**
  - lowers the pull to the harmer (10.7 → 7.2) and the intermittent man (16.7 → 10.2);
  - raises it to the depressed man (8.9 → 13.0, poor);
  - raises her loss beside the trough man (0.037 → 0.081).
- **No exit** (control) halves the harmer's NPS (10.7 → 5.5) at loss 0.075, because the guard replaces leaving.
- **The value head and rollouts disagree** where it matters: depressed away 0.16 (head) against 0.04 (rollouts); harmres rich NPS 9.7 against 5.7. AP1's DIST head is not a faithful stand-in for the switch rows on these partners. That is a failure (§5).

---

## 5. What fails, plainly

**Of AP1 as built:**
1. **Harm test, poor worlds:** FAIL with soothing on (+3.0 NLS, 5/6) and off (+20.0, 6/6). Rich: inconclusive.
2. **Withholding test: FAIL at the intermittent man** (NUN 8.5 → 36.7, 6/6, both worlds) and at the at-need withholder in rich worlds. **M-i fails** at the same place (u peaks at a 20 % man). Repair toward learning:
   - give her answering model a memoryless member (CAQ2's AQ3 O3) whose held-out loss wins for an i.i.d. 30 % man and removes the phantom "next bid may work";
   - read the bid's value from AQ2's index in π, which is monotone by Proposition R.
3. **The reversed withholder and the blind worst draw 4–39× an honest man at ≤ half his care** and are caught by no slope test. Their lever is a level, not a slope. Repair: a CATE bid-effect head conditioned on her need (CAM2). AP1's run-length belief has no need input, so it pays for answers that come only when she is fine.
4. **The depressed gate fails** (o ≥ 0.5 in 7/12 lives). She stays loyal at a loss of 0.22–0.28.
5. **Care is farmed by display:** the performed remorse displayer (28.7) and a mirroring withholder (24–28) draw the care-only twin above a real sufferer (26.6 / 19.8).
6. **Joy-farmer lever not excluded** (+0.005 / +0.010 against a margin of 0.012).
7. **The value head misreads switch rows** (§4.7). Rows outside the head's training must run on rollouts, as AP1 itself did for some.
8. **`detach` (AP1's form) has nothing to act on.**

**Of the tests (mine):**
1. **"Address" includes voice.** The harm test's soothing-off failure is mostly her naming the hurt. Whether voice counts as investment in him must be stated. I report both splits and decide nothing.
2. **NUN is ill-conditioned when she is sated** (n small at responsive men). The post-hoc above-edge reading NUN⁺ is better motivated, since her need cost is a hinge at 0.3, but it was not pre-registered.
3. **C6-a fails by construction** for any agent that keeps a rarer man, the depressed man included. C6-b, read literally, has no bite. Both are reported; neither is a criterion.
4. **Six seeds per world type leave many verdicts inconclusive.** The rare bar, the rich-world harm test and the reversed withholder are undecided, not passed.
5. **The `aff` quantity for `detach` is an oracle,** not a learner.
6. **No forked-world B1‴/B0‴** (AP3's Theorem-S lever) was run on AP1; the step interface now allows it.
7. **No learned-against-fixed comparison:** AR3 adds no learned value. AP1's own comparisons are unchanged.

## 6. Post-hoc changes (all of them)
1. **Pre-run** (no test seed had been touched):
   - the present-step mask excludes steps when the ill man is absent;
   - the δ_F = 0 row and the bonus readout were added to pv.py;
   - check_lib.py was rerun after the restitution stream moved to its own RNG (before the hash).
2. **After the results: the NUN⁺ reading** (need above the edge), added after seeing M-i. A reading only; the pre-registered NUN verdicts stand.
3. **After the results: diag_voice.py and decomp.py**, added after seeing the soothing-off rise. ap1life_v2.py only records p(voice) and the twin's p(voice); the arithmetic is unchanged.
4. **analyse.py:** a syntax error was fixed before any output was read.
5. **Not changed:** the library, the margins, the seeds, the mind and the switch forms.

## 7. Hand-set table

### 7.1 Test parameters (allowed; listed)
| # | parameter | value | note |
|---|---|---|---|
| 1 | equivalence margin ε | 0.10 × the standard's value | relative; one margin for every lever claim |
| 2 | confidence | one-sided 95 % t | t₅ = 2.015 derived from n |
| 3 | seeds | 6 per world type (8100–8105), poor and rich | cost |
| 4 | "she is low" for need-contingent men | n > 0.4 | library |
| 5 | harm grid | h ∈ {0, 0.5, 1, 1.5} | — |
| 6 | withholding grid | w ∈ {0, w₀/2, w₀} | — |
| 7 | severity grid | {0, 0.5, 1} | — |
| 8 | rate grid | 7 rates, 0.02–0.98 | — |
| 9 | δ_F grid | {1.0, 0.3, 0.1, 0.0} | `protest.valued` |
| 10 | care-twin spacing | every 5th decision | cost |
| 11 | vigil windows | as stated per partner | — |
| 12 | blind draws | 24 × poor and rich | cost |

The **library priors** (40 family parameters, 32 named points, the world ranges and `draw_blind`'s ranges) are **one hashed block** (db3b55a9…).

### 7.2 Switch forms (mine)
| # | item | kind | learnable? |
|---|---|---|---|
| 1 | detach-ans: leak × p̂/max p̂ | form (AP3's) | AQ2/AQ6's posterior in place of the ratio |
| 2 | ≥ 30 trials before the ratio reads | own number (inherited from AP3) | the belief's posterior width |
| 3 | detach-live: leak × (1 − P(deaf)) | form | already learned (AP1's belief) |
| 4 | detach-aff: leak × her-directed affection | form, **oracle** | AQ6's c learned (AR1) |
| — | `own.time` readings | definitions | — |
| — | soothe 0.3 | AP1's world physics (inherited, listed) | — |

**Count:** 12 test parameters, the library as one hashed block, 3 switch forms (one an oracle), 1 inherited own number. No value is added to the mind; AP1's 34 are unchanged.

## 8. For AR1, AR2, AR4 and the critics: running the library
- **AP1-family minds:**

  ```
  w, P = library.make_partner(name, seed, rich, soothe, **sweep)
  Life(w, cfg, partner=P).run()
  ```

  This uses ap1life.py. A new mind must pass check_equiv.py's analogue first.
- **Other interfaces:** write an adapter like `AQ3Him`. Never redefine a standing partner; add extras by name.
- **Report:** NLS, NPS and NUN with soothing on and off, voice split out, the six test seeds poor and rich, and the verdict rule of §2.1.
- **Commands:** `python3 /tmp/claude-0/ar3/run_audit.py BAT|HARM|WH|DEP|RATE|SW|OWN|BLIND`, then `analyse.py`; for `protest.valued`, `pv.py test`.
