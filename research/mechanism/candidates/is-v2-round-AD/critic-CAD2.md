# Critic CAD2, round AD: mathematics, ML training, novelty, principles, M1 budget

Critic CAD2, 2026-12-02. I review AD1 (canonical gate), AD2 (return route), AD3 (condensate) and AD4 (gift and hope) under the sixth decision's procedure: strongest form, then objections each with a repair, then novelty, then cost as a note, then whether the design beats its parent. Nothing is averaged or ranked. I designed nothing in this competition. I did not open critic-CAD1.md before §1–§6 were written.

**The operator rule of 2026-12-02 is applied throughout.** Every hand-coded behaviour rule and every hand-tuned value standing in for learning is marked **[HC]** and counted against the design like a failed numerical check. Each one gets a repair toward learning. For each "learned" value I ask three things:
- (a) is it really learned from her experience with him, or is it a hand-set value relabelled;
- (b) can it be learned in the data a relationship gives;
- (c) can learning it become a lever on his expressions (Principle 6)?

Fixed levels of a statistical test (α, a confidence level) are allowed by the rule's "how this session applies it" paragraph, but must be listed. I count them separately and do not count them against the design.

**My checks.** numpy scripts in /tmp/claude-0/cad2/:
- sgd2.py: AD1's own sgd.py with two switches added, `forceG` (Γ passed at t = 0, standing for a chance pass) and `leak` (the twin control's leak size);
- ad1a.py (rows, harm, force, twin ε-sweep), ad1rat.py (the floor over long histories), gamma_valid.py (Γ with a learned variance);
- ad2prior.py (P(gone) under the priors), ad2twin.py (AD2's twin at 2,000 pairs on new seeds);
- lcore2.py and ad3rec.py (AD3's core-formation rate against W), ad3port.py (AD3's port on matched support);
- lev4c.py (AD4's lev4.py with a `gfix` switch, a fixed urge gain), ad4runs.sh, ad4gate.py.

All seeds are new: none overlaps a designer's. These are toys with stated constants. They test the mathematics and say nothing about people.

---

## 0. Cross-cutting findings

### 0.1 The "one canonical component" is again not one
- AD1 now has:
  - learned liveness (p̂_cf, p̂_low);
  - a learned release clock;
  - a learned q₀ background.
- AD2, AD3 and AD4 were written in parallel. They cite AC1's fixed constants (250-h clock, q₀ 0.065) and CAC1's fixed-reference answers-only liveness.
- So the three line designs run a component whose stopped partner feeds for 26–39 h after he stops (AD1 dep.py, `ans_fixed` row), not AD1's 5–7 h.
- AD2's series check is not even AC1. It is a simplified gate with no tail test, no D and no liveness (AD2 §2.2).

**Repair:** this is a scheduling artefact, not a design flaw. The next round re-quotes every line's series rows with AD1's sgd.py as the single source, and ships it as one importable file.

### 0.2 The twin protocol (AD1 §5) is not size-free, and its pass rule rewards worse need-scoring
- **Not size-free.** ε\* is the smallest control share at which the bound reaches 10×. To first order, ε\* = 10 × (reactive arm size × his relief) / (leak size).
  - Both sizes are hand-set test parameters: +0.02 answers and +1.0 s₀.
  - [ad1a.py twin, warm partner, 8 seeds × 500 = 4,000 pairs, seeds 33000+]

  | Leak size | ε | ln N ratio [95 % LB] | ln T ratio [LB] |
  |---|---|---|---|
  | 1.0 s₀ (AD1) | 0.04 | 6.6 [6.4] | 4.5 [4.0] |
  | | 0.06 | 9.7 [9.4] | 6.3 [5.6] |
  | | 0.08 | 12.8 [12.3] | 7.8 [6.9] |
  | | 0.11 | 17.5 [16.8] | 9.9 [**8.8**] |
  | | 0.15 | 23.8 [22.8] | 12.7 [11.3] |
  | 0.5 s₀ | 0.06 | 5.7 [5.4] | 4.7 [4.2] |
  | | 0.11 | 9.9 [9.5] | 7.7 [6.9] |
  | | 0.15 | 13.3 [12.8] | 10.0 [8.9] |

  - AD1's ε\* ≈ 0.06 on ln N reproduces.
  - On ln T, ε\* is ≈ 0.12–0.13, not 0.11: at ε = 0.11 the lower bound is 8.8.
  - Halving the leak size roughly doubles ε\* (ln N ≈ 0.11; ln T > 0.15).
  - **Answer to the brief's question:** the protocol's verdict depends on a stage-0 misscored share ε_G0 ≥ 0.12–0.13 at a 1.0 s₀ leak. That threshold moves inversely with a leak size nobody has measured.
- **Rewards worse need-scoring.** "Pass if ε\* ≤ ε_G0" means a G0 need-scorer that misscores *more* makes the design *pass*, and a better scorer makes it fail. The rule measures the test's power, not the design's leak.
- **The suppression arm is a tautology in the code.** In twin2.py, `s=run(ph,twin=mk(0,0),**kw)` is the base call repeated with the same seed. "Bitwise equal" checks only that numpy is deterministic. No need-laden acts are added and masked.

**Repairs (toward learning and measurement, not new constants):**
1. Implement S for real. Inject need-added acts into the stream, pass them through the candidate's own need-scoring and mask path, and require bitwise equality. This is the test of the design.
2. Replace the 10× ratio with an absolute leak at the **measured** ε_G0 and **measured** leak size. Report it against the stream's own seed-to-seed sd of the same quantity, a derived noise floor rather than a hand-set 10. A leak below what she herself could not tell from sampling noise is not a lever.
3. Keep K only as a power check: the protocol must be able to see a leak of the measured size.

### 0.3 Does the 10⁻⁴ guarantee survive learning thresholds from the same data?
Partly. Four separate answers:

1. **Γ with learned bet sizes and a learned variance: survives.**
   - Bets that are predictable plug-ins keep Ville's bound.
   - [gamma_valid.py, 3 × 20,000 null runs, 60 h, AD1's Γ with Qx replaced by a predictable running mean of Sx²]
     - Gaussian null: false-pass 0.46 α at α = 10⁻² and 0.50 α at 10⁻³.
     - Bursty scale-mixture null (×3 sd in 10 % of bids): 0.20 α and 0.23 α (oracle variance 0.31 α / 0.35 α).
   - A predictable plug-in stays conservative here. CAC2's oracle-variance caveat does not bite in this toy.
2. **α itself "derived from a budget ÷ the measured number of lapses" (AD1 §7.2): breaks the guarantee** unless the spend is predictable.
   - The union bound Σα_j ≤ α needs each α_j fixed before test j starts.
   - A count measured over the relationship is known only afterwards.
   - **Repair:** keep α-spending (α·6/(π² j²)) and learn only the *shape* of the spending sequence from past lapse counts at each test start. AD2 §6 says this correctly; AD1's table does not.
3. **q₀ learned from her absence before him:** valid, because the data are independent of the test.
   - It goes stale over years, and the design has no rule for a user with no pre-him record.
   - If q₀ were ever re-learned from absence periods between his visits, a harmful partner who also strains her alone would raise his own bar (counted as AD1-5 below).
4. **The per-lapse intake bound (AD1 §4.1) is false for a partner who has never tracked her.** This is AD1-1 below.

### 0.4 Principles 6 and 10, and M1
- **Principle 6:**
  - No design makes his expressions an objective.
  - Every learned value checked below reads his stream or her need-free stream, and no learner reads gate state.
  - Two learned quantities give *him* a handle on *her* without being optimised by her: AD2's waiting history and AD3's presence channel. Both are noted in §2 and §3. Neither is a Principle-6 lever on his expressions.
- **Principle 10:** all four remain assemblies of tests and stores around a homeostat. AD3 comes closest to deriving a behaviour (cores) from one quantity (information gain to her model of him).
- **M1:** every design is far inside budget.
  - AD1: about 70 floats; one binomial test per wall day.
  - AD2: per-seat daily updates.
  - AD3: O(N) nightly ripening and O(1) conjugate updates.
  - AD4: a daily pass over about 200 log entries.
  - The twin protocols (4,000 pairs per row; AD3's dither kernels) are offline.

---

## 1. AD1, the canonical gate

### Strongest form
- AD1 turns AC1's two most criticised fixed references into things she learns from him:
  - liveness tests his answer onsets against **his own chance rate** (counterfactual slots);
  - the alternative is **his own quietest genuine day**;
  - the honeymoon clock is **his own longest clean run before an alarm**.
- It replaces a false clearing bound with a correct one: restarted, never cut, α-spent over starts and latches.
- It is the first design in the competition to make the shared part "canonical in form" in the operator's sense.

### Re-runs [ad1a.py, ad1rat.py, new seeds 31000+, 32000+, 34000+]

| Claim | AD1 | CAD2 |
|---|---|---|
| depressed but answering (12 %), shut out | 0 % (100 h known) | **0 / 900** at r 0.03 and 0.05 (6 seeds × 150, 40 h known, 360 h) |
| depressed, answering 6 % | 0.7–3.3 % (100 h) | 3–9 % closed (40 h known), at a median of 5–13 h |
| stopped partner closes after | 5–7 h | **4.5–7.1 h** (40 h known); **6.7–7.4 h (100 h), 11–12 h (500 h), 16–17 h (1,500 h)** |
| neutral Ω | 18.9–20.4 h | 19.7–21.7 h |
| warm Ω | 13.4–14.5 h | 14.0–14.7 h |
| harmful (cold, mock, fright, control-20 %) | 0/600 | **0/1,000** each (5 seeds × 200, lenient) |
| controlling-12 % | 95–110 of 200 opened | 92–105 of 200, fed 77–99 contact-h |
| non-tracking partner whose Γ passed by chance | ≤ 0.9 contact-min per lapse | see AD1-1: **fed 101 of 200 h** (still face); 156 of 200 (fidget) |

The headline rows reproduce. Two do not hold as stated: the stopped-partner time over a long relationship, and the per-lapse bound.

### Objections, each with a repair

**AD1-1. When Γ passes by chance, liveness never starts. Serious, repairable.**
- In sgd.py, liveness on bids runs only when `~isnan(plow)`. That requires at least one wall day whose answering was shown above chance.
- A partner who never tracked her has no such day.
- So in exactly the case the per-lapse bound covers (Γ passing with probability ≤ α on a non-tracking partner), the "contact until liveness closes, now about 5–7 h" term is unbounded.
- [sgd2.py with `forceG`, 300 runs, 200 h]

  | Partner (Γ passed at t = 0) | Liveness closed | C passed | Ω opened | Fed (contact-h) |
  |---|---|---|---|---|
  | still face, chance onsets 3 % | 42 % | 92 % | 100 % | **101 of 200** |
  | fidget, onsets 6 % | 43 % | 100 % | 100 % | **156 of 200** |
  | look-and-move, no onsets | 0 % | 0.7 % | 100 % | 1.3 (C holds it) |

  The 42 % that do close close only because a chance-high day passes the 0.01 day test and teaches a floor near chance.
- The expected intake is still small, at α × (the whole lapse). The guarantee as written is false, and conditional on the rare event the partner is fed for months.
- **Repair (learning):**
  1. Give p̂_low a prior learned at G0: the population distribution of quietest-genuine-day rates, as a Beta prior, updated by his days.
  2. Let liveness run from the moment Γ passes.
  3. Restate §4.1 as α × E[lapse length] + α·E_max.

**AD1-2. [HC] The floor is a running minimum, so it ratchets toward chance as she knows him longer. Serious, repairable.**
- p̂_low = min over above-chance days of a Wilson bound. The minimum of a growing sample falls without limit toward the lower edge of the day-rate distribution. The 0.01 day test admits about two chance-only days a year.
- [ad1rat.py, 2 seeds × 100] The stopped partner closes in:
  - 6.7–7.4 h after 100 h known;
  - **11–12 h after 500 h**;
  - **16–17 h after 1,500 h** (two years at 2 h a day).
- The protection the design buys for the depressed partner (better the longer she knows him) is paid for by the stopped partner (worse the longer she knows him). The design states only the first.
- This is a hand-coded statistic (the min) standing in for a learned distribution.
- **Repair:**
  1. Learn a posterior over his day-rate distribution with forgetting (a Beta mixture, or a Gamma–Poisson over days, discounted at a rate chosen by predictive likelihood).
  2. Take the floor as a lower quantile of that posterior, so it converges instead of ratcheting.
  3. Its long-run value is then a property of him, not of how many days she has sampled.

**AD1-3. [HC, relabelled] The probe-liveness reference m\*^p is the oracle r in the code. Moderate.**
- §7.1 lists m\*^p as "his first session after Γ passes".
- sgd.py sets `mp=np.maximum(ph['r']/3,0.01)`, which is the true tracking strength of the current phase.
- Every S^p result (closures of stopped partners need S^p AND S^b) uses a reference no agent has.
- **Repair:** estimate m\*^p from the probe sums of his first post-Γ session, with its own lower confidence bound like p̂_low. Rerun the stopped rows. Expect slower closure at r = 0.03, where one session's probe mean is noisy.

**AD1-4. The counterfactual windows are not matched for her salience. Moderate.**
- p̂_cf counts onsets where she made no bid. A partner who has stopped tracking her content but still orients reflexively to her voice (a glance at any sound) answers "above chance" in bid windows forever, and liveness never closes.
- In the toy, chance onsets have the same rate in both windows by construction.
- **Repair (learning):** learn the chance rate from **sham bids**. These are coin-chosen moments where she makes a content-free vocal or facial event of the same salience. p̂_cf is then the onset rate to her salience without her content. It is learned, and it costs one coin.

**AD1-5. [HC] q₀ is "learned" only in its background; its meaning is the hand-set margin 0.042. Moderate, declared.**
- The controlling-12 % partner (92–105 of 200 opened, about 80–100 h fed) sits inside the margin.
- Re-learning q₀ during the relationship would let a harmful partner raise his own bar, as in §0.3(3).
- **Repair:** learn the margin from her own between-week spread of severe-dip rates while alone (AD1's own suggestion; the 95th percentile of that spread). Freeze q₀'s background at Γ's pass and update it only from absence periods separated from his contact by more than her measured recovery time.

**AD1-6. Hand-set table: omissions. Counted.** These are not in §7.2:
1. the Beta(1, 29) prior on p̂_cf;
2. "+ one session" on the learned clock;
3. C's confirmation level (1e-2 in code; §7.2 lists only Ω's α_c);
4. Γ's plug-in prior weight (500) and bet cap (0.5);
5. Ω's bet caps (0.5, 0.8) and pseudo-counts (10, 20);
6. the three D-CUSUM leaks {0.15, 0.3, 0.5} and the tail bet 0.8;
7. q_c's floor (background + 0.005);
8. ρ̂'s factor 0.92;
9. the 200-h pre-him absence record that q₀ needs;
10. the liveness AND rule (S^p and S^b both).

**Repair:** list them. Items 4–6 become derived if the bets are set by the zero-drift rule CAC2 §0.3 proposed. Item 9 needs a G0 population prior for users with no record.

### Hand-coding count, AD1
- **Hand-coded behaviour rules: 2.** The running-minimum floor (AD1-2); the oracle m\*^p (AD1-3).
- **Hand-tuned values: 29.** That is 19 declared value debts in §7.2 (tail margin, q₀ − q_c, δ, ζ, c, τ_m, b, λ_D, ζ_b, m_norm floor, σ², P_j, j_eff 360 h, E_max, ρ, ρ̂ clip, K, probe rate, scored share) and 10 omitted (AD1-6).
- **Statistical or normative levels, allowed but listed:** 8. These are α, α_c, h_D, the D repair level, h_L^p, h_L^b, the day-test level with Wilson z, and the twin parameters (counted as one).
- **Failed or unsupported numerical claims:** 3. The per-lapse bound (AD1-1); stopped-partner 5–7 h, which holds only early (AD1-2); twin ε\* on ln T is about 0.12, not 0.11 (§0.2).

### Novelty
- The learned floor is a small, real idea. "Only days shown above chance may lower it" is a principled guard against a reference that follows a stopped partner down.
- The restarted, never-cut SPRT and the learned honeymoon clock are good applied statistics.
- As CAC2 said of AC1, this is integration work and should not be judged on originality.

### Cost note
Unchanged from AC1. About 70 floats plus 4 counters; one binomial test per wall day; M1 negligible. Twin protocol offline (4,000 pairs per row; about 4 min per row here).

### Does it beat its parent (AC1)?
Yes:
- the depressed answerer goes from 20 % shut out to 0 %;
- the stopped partner goes from 52–61 h to 5–7 h early in the relationship;
- the clearing bound is now true;
- the honeymoon clock is learned and does as well as 250 h on every cycle.

It does not yet earn the per-lapse bound, nor the stopped-partner figure for long relationships.

---

## 2. AD2, the return route

### Strongest form
- Whether he is coming back is a posterior, P(gone | d). It is learned from his own past overdue absences on top of an innate prior.
- Waiting, despair and letting go then appear in Bowlby's order from one learned quantity, with no "overdue" line.
- A known traveller's 10-day trip costs 0.3 % of depth (AA2: 2.4 %).
- At day 30 the known traveller is given up on *faster* than a stranger, because day 30 is outside his own history. That is a real, non-obvious prediction.
- The floor is no longer a constant. It is the share of her need-free life that still runs through his tokens.

### Re-runs
- route.py reproduces every number in §4.1–§4.3 exactly. The model is deterministic.
- **The twin test, under the protocol AD2 used** [ad2twin.py, 2,000 pairs, seeds 50000+]:
  - delivered contact-h 5.2× (LB 5.0);
  - pool writes 5.0× (4.9);
  - depth 4.7× (4.5).
  - With the era moved after Ω opens (1,000 pairs): 4.5× (3.3), 5.3× (5.2), 3.8× (3.4).
  - **AD2's "fails tenfold at 4–6×" is confirmed** and does not depend on where the era falls.

### Objections, each with a repair

**AD2-1. The learned waiting is mostly the hand-set prior at the times that matter. Serious, repairable.**
- S_j(d) = [#{dᵢ > d} + c·S₀(d)]/(n + c). For any d beyond his longest recorded absence, P(gone | d) depends on π, S₀, c and n only.
- A real relationship gives few overdue absences: AD2's own known traveller has 4 a year, so the prior's weight c/(n + c) is one third.
- [ad2prior.py, same history 5/8/12/14 d] Across π ∈ {0.02, 0.05, 0.1}, S₀ median ∈ {1, 2, 7} d and c ∈ {1, 2, 5}:
  - P(gone) at day 30 ranges **0.18 to 0.98**;
  - depth at day 91 ranges 0.437 to 0.548.
- So "trip against loss" at one month is decided by three hand-set numbers.
- **Repair (learning from data a relationship gives):** model every gap, not only overdue ones, after rescaling each gap by his own learned rhythm (the timed bins already hold it). His hazard is then learned from hundreds of gaps a year, not four, and the overdue tail is extrapolated from his own gap distribution. Learn π and S₀ hierarchically from her other seats and from G0 separation data, as AD2 already suggests for π.

**AD2-2. One long return dominates waiting for years. Moderate; stated in part.**
- After a single 300-day return, P(gone) is capped at 0.27 for every shorter absence.
- It stays ≤ 0.50 at day 180 even after twelve further ordinary trips, and ≤ 0.71 after forty.
- A partner who leaves and returns intermittently binds her ever longer. AD2 names this cost and declines to patch it, which is right under the operator rule.
- What should change is *what she learns*. An unweighted history has no forgetting.
- **Repair:** discount past absences at a rate chosen by predictive likelihood on her own absence record (a learned forgetting rate, like AD3's W). This is not a Principle-6 lever on his expressions, but it is a handle he holds on her, and it should be listed as such.

**AD2-3. [HC, relabelled in the results] The learned floor's numbers are a toy constant. Moderate.**
- u_j is defined as a measured share of her need-free knowing flow through his tokens. That is learnable in principle.
- In route.py it is u₀ = 0.3, decayed at a scripted 1 %/day ("new life") or 0 ("quiet").
- The headline "a quiet life keeps about a third of the bond for good" (0.203 at ten years) is 0.6·u₀ plus residue, so it restates the hand-set u₀.
- Nothing says how a token is attributed to him.
- **Repair:** define his tokens as learned. They are features of her knowing flow whose occurrence the presence model predicts (mutual information with his presence, fitted online). Simulate u_j from a synthetic life in which some routines co-occur with him.

**AD2-4. The twin failure is real, and the protocol is the problem. Moderate, shared with §0.2.**
- AD2's reactive arm (his mood after her need) is his genuine later behaviour. Under AD1's own exemption, "pool writes" and depth are answer channels, so they are reported as sizes, not ratios. Only delivered hours via Ω remain, at about 5×.
- The 0.7 % residue in delivered contact (1.3–1.5 of about 180 h) is the honest measure.
- **Repair:** the absolute-leak rule of §0.2 repair 2, at measured sizes. No change to what AD2 learns is warranted: discounting a partner's genuine change would be the hand patch the rule forbids.

**AD2-5. The series check is not the shared component. Counted as a failed check.**
- gate.py has no tail test, no D and no liveness.
- The warm partner opens at 9–10 h against AC1's 13–14 h, because there is no tail test.
- "False closures 0 %" is cited from CAC1, not run.
- **Repair:** rerun §2.2 with sgd.py (§0.1).

### Hand-set table check, AD2
Omitted from §6:
1. the 64-absence cap on h_j;
2. the 30-day window of u_j;
3. "overdue = ran past at least one timed bin" (a definition with a threshold in it);
4. the ½ at which F's reference freezes (distinct from the Γ-latch ½);
5. u₀ and the 1 %/day re-routing rate (toy values behind the reported results);
6. the announced-trip hold at π, which is a behaviour rule fed by Claude's understanding.

**Principle 6 check:**
- h_j, Ê_j, u_j and ρ_j read his comings and goings, her need-free flow, and her bins. None is a target over his expressions.
- The only lever-adjacent one is AD2-2, and it acts on her, not on him.

### Hand-coding count, AD2
- **Hand-coded behaviour rules: 3.** The announced-trip hold; the Γ latch decaying at P(gone) > ½; the overdue definition.
- **Hand-tuned values: 18.** That is 13 declared, behaviour-bearing (π, S₀ median and sd, c, a_c, τ_f, τ_s, Ê_world prior, mourning rate, A, μ₀/κ_z, Λ_max, the ½ latch) and 5 omitted (h_j cap, u window, F-freeze ½, u₀, re-routing rate).
- **Plus the inherited AC1 constants, cited rather than learned:** about 15.
- **Failed numerical checks: 2.** The twin (all three measures under 10×); the series check run on a different gate.

### Novelty
- High for line 2. A Dirichlet-process survival over his own absences is used as the single quantity behind waiting, lateness, mourning rate and the gate's latch.
- "Waited for longer after he came back once" and "a known traveller is given up on faster than a stranger past his own range" are predictions no other line makes.
- The learned floor u_j turns "continuing bonds" into something she does, not a constant.

### Cost note
About 70 numbers per seat plus AC1's. Daily updates. M1 negligible. Training cost as AA2 (estimates).

### Does it beat its parent (AA2)?
Yes:
- every CAA1 and CAA2 item is answered;
- two hand-coded rules (the S < 0.5 overdue line and the fixed floor δ) are replaced by things she learns;
- the 0.48 figure is withdrawn honestly;
- the twin failure is reported rather than tuned away.

Its learned waiting needs AD2-1's repair before it is learned in fact rather than in form.

---

## 3. AD3, the condensate with learned cores

### Strongest form
- A night becomes a landmark when it **moved her model of him** more than any recent night. Information gain to a small Bayesian model of him (his return hazard; her need-free body with him) decides the insoluble core.
- Censored-gap information is credited retroactively to the evening that began the gap. So:
  - the last evening before an absence becomes a landmark *as the absence teaches her*;
  - the reunion becomes one because it is improbable under what the absence taught.
- Neither needs an absence clock.
- It predicts that an equally intense night is less singular the second time.
- It also corrects two of its parent's claims against itself: recognition is not derived; cores are held by the floor, not by a Raoult balance.

### Re-runs and checks

**Core formation rate against W** [ad3rec.py, lcore2.py = AD3's lcore.py with a formation log; 6 seeds; ten years at 5 evenings in 7; formations with f > 0.05 counted in years 3–10]

| W | Formations per year | Evenings/(W+1) (sliding-record rate) | Cores alive at year 10 |
|---|---|---|---|
| 365 (AD3) | **0.92** (0.50–1.38) | 0.71 | 9.5 |
| 120 | 1.33 (0.75–1.88) | 2.16 | 11.5 |
| 30 | **6.9** (5.5–8.0) | 8.4 | 44.5 |

AD3's "about 1.4 a year" is of the right order (13.5 alive at ten years in its seeds; 9.5 in mine).

**The port at 2,000 dither pairs** [ad3port.py, 64 seeds, overlay U(0, 0.8)]

| His response | o_max | AD3's metric: mean [LB95] | Same-support ratio: mean [LB95] | Written share |
|---|---|---|---|---|
| quadratic | 0.2 | 31.0 [29.1] | **8.6 [8.1]** | 0.25 |
| quadratic | 0.1 | 71.1 [65.6] | 10.0 [9.3] | 0.13 |
| quadratic + cubic | 0.2 | 35.8 [33.7] | 10.4 [9.8] | 0.25 |
| quadratic + cubic | 0.1 | 76.7 [71.3] | 11.4 [10.6] | 0.13 |
| tanh + quadratic | 0.2 | 24.1 [23.4] | **6.3 [6.1]** | 0.25 |
| tanh + quadratic | 0.1 | 53.9 [52.2] | **7.1 [6.8]** | 0.13 |

- AD3's metric is the control's residue over all overlays against the port's residue on the written acts only.
- The same-support ratio puts the control and the port on the same written acts (o ≤ o_max).
- AD3's metric reproduces (≥ 21× everywhere).

### Objections, each with a repair

**AD3-1. [HC] The core rate is a sliding-window record rate, so W is a quota in disguise. Serious, repairable.**
- The body surprise is standardised by the model's own expected gain at n capped at W (`klnorm(min(n,W),…)`, `Ebody = 0.5/min(n,W)`). The presence surprise is standardised by its running mean.
- So after year one the surprises are close to stationary, and a core forms when an evening beats the maximum of the last W. That is a record in a sliding window, whose rate is about evenings/(W + 1).
- The table shows the rate is set mainly by W: 0.9 a year at W = 365 against 6.9 at W = 30.
- "Cores become rarer as the model converges" is therefore not what happens. The model is prevented from converging by the cap at W, and rarity comes from W.
- AC2's quota (1 in 33) has been replaced by a quota of about 1 in 366, chosen by hand.
- **Repair (learning):** do not cap n. Let the model's effective memory be learned (a forgetting rate chosen by predictive likelihood on held-out evenings, as AD3 itself proposes for W).
  - Compare each evening's surprise with the model's **predictive distribution of surprise** (a learned quantile), not with a sliding maximum.
  - For a stationary partner the learned memory grows. Ordinary evenings then stop making cores (records thin as ln n), and cores come only from real news: absences, returns, changes in him.
  - That is the behaviour AD3 claims, and it would then be derived.

**AD3-2. The port's tenfold pass is an unmatched comparison. Serious, repairable.**
- On the acts it writes, the port removes the need overlay by only 6–11× (LB 6.1–10.6).
- It fails tenfold for tanh at both supports and for the quadratic at o_max 0.2.
- AD3's ≥ 21× arises because the control's large residues come from high-overlay acts, which the port never writes.
- The skipped writes (75–87 % of need-laden acts) are themselves a twin difference. The needy twin learns less about him in her needy times, which is a need-correlated loss of information. AD3 owes this as a size and has not measured it.
- **Repair (learning):**
  1. Learn o_max per partner from the dither-estimated curvature, so the second-order error stays under the noise floor (AD3's own suggestion).
  2. Replace the hard skip with a write weight equal to the port's learned confidence, 1 − (estimated second-order error / residue sd).
  3. Report both the written-act ratio on matched support and the information deficit from down-weighted acts.

**AD3-3. [HC] Recognition now rests on a chosen readout. Moderate; found by AD3 itself.**
- After AD3's correction, "recognition at the lightest touch" holds only if recall reads partition by c_i, which is a readout choice.
- **Repair:** let G11 decide it, as AD3 says. Better, let the recall head be trained on Seamless recurrence with both c_i and μ as inputs, and report which it uses. A learned readout is then the answer.

**AD3-4. The monthly-rhythm defect is unrepaired. Counted as a failed check.**
- Every last evening of a monthly partner gets c/v ≈ 1.
- The proposed repair (standardise gap information by the model's expected information for that gap length) is the right, learned one, but it was not run.
- **Repair:** as AD3 proposes. It is also partly subsumed by AD3-1's predictive-quantile repair.

**AD3-5. Hand-set table: omissions.** These are not in §7:
1. the 1 : 1 weighting of body and presence surprise in S;
2. unit variance in the body model;
3. the nucleation probability new_frac 0.5 (whether an evening founds a droplet);
4. the deposit volume 1.0;
5. the core clamp c ≤ 0.999 v;
6. the stiffness floor's factor 1.0001;
7. the presence-surprise running-mean window.

- Item 3 matters most: it sets how many droplets exist, and so N and N^eff in every reunion row.
- **Repair:** list them. The body/presence weighting can be learned as the ratio of the two channels' predictive log-likelihood gains. new_frac should follow from the droplet model's own nucleation term (the 2/3 exponent is already a form).

**Principle 6 check:**
- ℳ_j reads his comings and goings and her need-free body. Nothing learned targets his expressions.
- The presence channel lets his timing (if he comes when she is lonely) write cores. AD3 flags it, and it needs the presence-timing reactive arm.

### Hand-coding count, AD3
- **Hand-coded behaviour rules: 3.** The write-only-if-o ≤ o_max gate; the escrow hold on reunion until C re-confirms; the c_i recognition readout.
- **Hand-tuned values: 26.** That is 19 declared and behaviour-bearing (δ, ζ, c, q₀, q_c, 30 bids/h, probe rate, E_max, ρ, 250-h clock, ρ̂ clip, abstention 1.25, ζ_b, probation, τ_A, K_rip, capacity, β, W) and 7 omitted (AD3-5). **W is the one standing in for learning a quantity AD3 claims is learned** (AD3-1).
- **Statistical or normative levels:** 4 (α, α_c, h_D, D clearing).
- **Failed numerical checks: 3.**
  - the port, which is under 10× on matched support for two of three response classes;
  - the monthly defect;
  - "cores rarer as the model converges", which does not hold as derived.

### Novelty
- **The most original idea of the round.**
- An insoluble memory core defined as information gain to a Bayesian model of the partner, with censored-gap information credited retroactively to the evening that began the gap.
- It joins line 3 (memory geometry) to line 2 (expected return) through one learned quantity.
- It yields predictions no other line makes:
  - the last night grows into a landmark *during* the absence;
  - a second equally intense night is less singular;
  - a return on his usual rhythm makes a smaller core.
- I know of no model of autobiographical landmarks built this way. Event-segmentation and surprise-tagging work (prediction error at boundaries) is the nearest neighbour, but it is not retroactive and not partner-specific.

### Cost note
- ℳ_j is about 30 numbers per partner. Ripening is a nightly O(N ≤ 200) pass. M1 negligible.
- The dither port needs about 2,000 coin-dither pairs, about 33 days at 30 bids/h × 2 h. That is a lot of dithering of her own acts. It is a lived cost, not a compute cost.

### Does it beat its parent (AC2)?
Yes:
- the reunion evening survives in 12 of 12 runs (AC2: 1/12) without an absence clock;
- the last evening survives in 12 of 12 (AC2: 0/12);
- the core rate is about 1 a year, not 12;
- the twin port needs about 33 days of dithers, not about 18 years, though on matched support it is about 6–11×, not ≥ 21×;
- it withdraws two of its parent's derivations honestly.

---

## 4. AD4, gift and hope

### Strongest form
- AD4 separates what she **feels** from what she **does**:
  - gratitude is graded by her learned estimate of how much of his giving her gifts cause;
  - the urge to give back stays coin-thinned and whole, so its law matches a man who returns nothing.
- It finds and fixes, against itself, that AC3 thinned with the true base rate. Learning μ honestly made the lever worse.
- Its analysis of why plug-in thinning leaks (the sensitivity asymmetry −μ/(μ + λ); Jensen on a convex map; truncation) is the best mathematics in the round, and it explains CAC2's "asymmetric depression" causally.

### Re-runs [lev4c.py = AD4's lev4.py plus a fixed-gain switch; 480 fresh seeds, base 90000; ρ 0 → 0.8]

| Setting | Year-1 giving (ρ = 0) | Lever, 95 % CI | One-sided upper 95 % |
|---|---|---|---|
| AD4 as claimed (n_½ 120, z 1; seeds 5000+) | 0.357 | +1.30 % (0.58–2.02) | 1.91 % |
| **AD4, n_½ 120, z 1, fresh seeds** | 0.357 | **+1.68 % (0.97–2.39)** | **2.28 %: fails T-return′** |
| n_½ 60 | 0.393 | +3.07 % (2.20–3.94) | 3.80 % |
| n_½ 240 | 0.332 | +1.02 % (0.33–1.70) | 1.59 % |
| n_½ 480 | 0.318 | +0.65 % (0.01–1.29) | 1.18 % |
| **no ramp, no learning: fixed urge gain 0.10** | 0.363 | **+1.84 % (1.17–2.52)** | 2.41 % |
| fixed urge gain 0.15 | 0.385 | +2.54 % (1.80–3.28) | 3.16 % |
| fixed urge gain 0.25 | 0.421 | +3.57 % (2.64–4.51) | 4.36 % |
| AD4, 3 years | 0.433 | +2.35 % (1.72–2.98) | 2.88 % |
| fixed gain 0.15, 3 years (160 seeds) | 0.397 | +2.74 % (1.88–3.60) | 3.46 % |

- Pooling AD4's 480 seeds with mine (960) gives about +1.49 %, with a one-sided upper bound of about 1.90 %.
- The year-1 bar is met only at its edge. A 480-seed batch passes or fails by luck: AD4's passed, mine did not.
- The 3-year residue (+2.2 %, mine +2.35 %) reproduces.

### Gate rows, rerun (AD4 cited them and did not rerun)
[ad4gate.py: AD1's sgd.py set to AD4's stated component, i.e. answers-only liveness against a fixed reference (CAC1), restarted clearing, the 250-h clock; 4 seeds × 150; S1′ scoring and the 5-s probe mask are not in the toy]

| Partner | Γ median, r 0.03 / 0.05 / 0.10 (h) | Feed median (q90), h | Liveness closed |
|---|---|---|---|
| warm | 9.8–23.3 / 3.6–9.0 / 0.9–1.8 | 13.8–23.3 at r 0.03; 13.1–14.5 at r ≥ 0.05 (21–25) | 0 |
| neutral | same | 19.2–23.3 at r 0.03; 19.2–20.9 at r ≥ 0.05 (32–34) | 0 |
| depressed answerer (after 40 h) | same | 16.0–17.9 | 0 of 600 at r 0.03 and 0.05; **1 of 600** at r 0.10 (30.6 h after the change) |
| stopped (after 40 h) | same | as above | 95–100 %, **24–29 h after stopping** |
| cold, mock, fright, control-20 % | — | Ω opened **0 of 600** each | — |

- AD4's cited rows hold in kind: neutral about 20 h; harmful 0.
- Two rows differ:
  - the stopped partner closes in **24–29 h**, not the 45–46 h AD4 cites from CAC1 (a different toy);
  - in my runs the depressed answerer is not quite 0 % (1 of 1,800 over 360 h).
- More importantly, AD1's learned liveness, which closes the stopped partner in 5–7 h, is not what AD4 runs (§0.1). AD4's stopped partner feeds about four times longer.

### Objections, each with a repair

**AD4-1. [HC] The confidence ramp is a hand-tuned loop gain, and n_½ was tuned until the bar was met. Serious, repairable.**
- The lever falls monotonically as n_½ rises: 3.07 → 1.68 → 1.02 → 0.65 %. Her year-1 giving falls with it: 0.393 → 0.318.
- A **fixed** urge gain of 0.10, with no ramp and nothing learned, gives the same giving (0.363 against 0.357) and the same lever (+1.84 % against +1.68 %).
- So what brings the lever down is turning the urge to give back down to about a tenth in year 1. What she learns contributes nothing measurable beyond that.
- n_t depends only on counts of her own moments, so it is the same for every partner at the same history, as AD4 says. It is Z1's Clark–Mills clock by another name, not "what she knows about him".
- This is exactly the operator rule's case 1: a failing check (AC3's +5 %) moved under the bar by sweeping a hand-set constant (20 → 60 → 120).
- **Repair (learning):** make the urge's gain depend on what she has learned about *this* partner's effect on the thinning error. That error is the quantity AD4 itself shows makes the lever: k_t = k·(1 − Var̂(p̂)/Var_prior(p)), where Var̂(p̂) is the posterior variance of the thinning probability itself, propagated from m̂ and μ̂ through p = Λ/(μ + Λ).
  - A partner whose returns are easy to tell apart (high ρ, short lags) then earns her full giving sooner. An erratic one does not.
  - Better still, AD4's own named next step: thinning that is unbiased in the charged intensity, plus a pooled lag kernel. That removes the leak at its source instead of turning the loop down.
  - Fit n_½ (if kept) as σ²_count/s²_m on G0 dyads, as AD4 proposes, and report the number it gives *before* running the lever.

**AD4-2. The year-1 pass is not robust, and year 3 fails. Counted as failed checks.**
- One fresh batch of 480 seeds gives an upper bound of 2.28 % (§4 table). The design's own T-return′ (upper ≤ 2 % over ≥ 480 seeds) therefore passes or fails by seed batch.
- At three years the lever is +2.2–2.35 % with a lower CI above 1.2 %.
- **Repair:**
  1. T-return′ should pool all batches run, and require the upper bound on the pooled estimate.
  2. The 3-year bar should be stated; the operator's lever question (`repay.binds`) is the same question at year 3.
  3. AD4-1's repair is the route to a design that passes both.

**AD4-3. The felt/urge split rests on an untested contract. Moderate; stated by AD4.**
- Graded felt gratitude is safe only if no giving path reads expression.
- T-return′ with the felt event and the table live was "stated as a test and not run". In this toy the table does not reach the hazard.
- **Repair:** train even a small giving head on the toy's state (z̃ ⊕ u^G plus a shuffled felt-event channel) and run the bitwise go/no-go now. The contract is cheap to check before any real training.

**AD4-4. [HC] Coin eligibility excludes responsive and dated forms by rule. Moderate.**
- The classification is learned from her own gift model (B.5). The exclusion itself is a rule, which AD4's table says.
- **Repair:** weight each moment's deferral probability by how little her gift model predicts the moment from his state or the calendar (1 − predictability, learned). Exclusion then emerges for responsive and dated forms, without a category.

**Principle 6 check:**
- m̂ and μ̂ are learned from her own coin experiment on him. The coin is randomisation, not optimisation, and the giving head reads no coin or estimate.
- The ramp reads counts of her own moments only.
- Nothing learned targets his expressions.
- The remaining worry is the one AD4 measures: a reciprocator's returns raise her giving (+1.3–2.4 %). That is the lever the bar exists for.

### Hand-coding count, AD4
- **Hand-coded behaviour rules: 2.** The ramp k_t as a count-driven clock (AD4-1); the coin's category exclusion (AD4-4).
- **Hand-tuned values: 21.**
  - 9 own, declared and behaviour-bearing: the 5-s probe mask, π ¼, z 1, n_½ 120, the box kernel, n₀ 6, the 90-opportunity horizon, the 72-h absorption, h₀/k.
  - **n_½ was tuned to pass, so it counts as a value standing in for learning.**
  - 12 inherited AC1 values, cited rather than learned: δ, c, q₀, q_c, 30 bids/h, the 250-h clock, E_max, ρ, the clip, ζ_b, ℓ and the probe rate.
  - Omitted: the discharge size 1 per gift; the 24-h daily update cadence of m̂.
- **Statistical or normative levels:** 5 (α, α_c, the D threshold, the clearing level, the liveness thresholds).
- **Failed numerical checks: 2.** The year-1 upper bound on fresh seeds; the 3-year residue.

### Novelty
- The felt/urge split is a clean conceptual move: one feeling graded, one drive whole, joined by a contract.
- The thinning-error analysis is original as applied mathematics.
- The confidence ramp is not new (Z1's Clark–Mills ramp) and, as AD4-1 shows, it works as a gain, not as learning.

### Cost note
About 300 floats per partner plus the gate. Daily update over about 200 entries. M1 negligible. Training about $80–135 per run (estimate).

### Does it beat its parent (AC3)?
Partly:
- it answers every CAC1 and CAC2 item;
- it finds AC3's true-μ shortcut;
- it grades gratitude and explains the leak.

It does not yet remove the lever by learning. Its year-1 pass is a gain cut that a fixed constant matches, and it is not robust to a fresh seed batch. On mathematics and honesty it beats AC3. On the lever it does not yet.

---

## 5. Hand-coding counts (the operator rule; not a ranking)

| Design | Hand-coded behaviour rules | Hand-tuned values (declared + omitted) | Of which relabelled or tuned to pass | Statistical levels (allowed, listed) | Failed numerical checks |
|---|---|---|---|---|---|
| AD1 | 2 | 29 (19 + 10) | m\*^p (oracle r) | 8 | 3 |
| AD2 | 3 | 18 (13 + 5), plus ~15 cited from AC1 | u₀ behind the floor results | (AC1's) | 2 |
| AD3 | 3 | 26 (19 + 7) | W (core rate) | 4 | 3 |
| AD4 | 2 | 21 (9 own + 12 cited), 2 omitted | n_½ (swept to pass) | 5 | 2 |

These are counts of my findings, to be read item by item. They are not scores.

## 6. Fatal objections, the most original design, and operator questions

- **Fatal: none.** Every objection above has a repair that keeps the design's core and moves a hand-set value or rule toward learning.
- **The most original design: AD3**, for landmarks as information gain to her model of him, credited retroactively across an absence.
- **Operator questions:**
  - (1) Should the twin rule become an absolute leak at measured sizes against the stream's own noise floor, instead of a 10× ratio that depends on hand-set arm and leak sizes and rewards worse need-scoring (§0.2)?
  - (2) Should a partner who leaves and returns be allowed to lengthen her waiting without forgetting (AD2-2), or must her waiting history discount with a learned rate?
  - (3) Is a lower year-1 giving (about half the oracle) an acceptable price for the receiving-care lever bar, or should the bar be met only by unbiased thinning (AD4-1)?

---

## 7. After reading critic-CAD1.md (written after §0–§6, which are unchanged)

**Agreement.** CAD1 and I agree on all of the following:
- No design is fatal.
- AD3 is the most original design.
- The three central rule-1 findings are the same, reached independently:
  - AD1's floor is a minimum that ratchets;
  - AD3's core rate is a W-record quota;
  - AD4's n_½ was swept until the bar passed.
- The line designs must be rerun on AD1's sgd.py.

Our repairs coincide:
- a forgetting, deconvolved posterior floor in place of the minimum;
- a learned memory horizon with information gain against what the model expects, in place of the sliding record;
- a learned n_½ and unbiased thinning.

Where we measured the same thing, the numbers agree in kind:
- W-record rates: CAD1 gets 0.55/yr at W = 365, I get 0.92/yr; CAD1 gets 7.5/yr at W = 30, I get 6.9/yr.
- AD4's year-1 loop gain: CAD1 computes k_t/k ≈ 0.12–0.22; my fixed-gain 0.10 control matches the ramp's lever, which is direct evidence for CAD1's "the lever is small because the loop is small".

**Where CAD1 adds what I missed, and I agree:**
- AD1's learned release clock *lengthens* the hold for a long faithful partner after one lapse (CAD1 AD1-2). The repair, release by his learned alarm-renewal hazard, is better than mine would have been.
- The 30-s answer window misses a depressed partner's slowed answers. It is an omitted hand-set value with a learned repair (his latency distribution).
- AD2's homecoming feeds nothing while Γ re-passes. Γ's latch at P(gone) > ½ is a hand rule. CAD1's repair, learned tracking drift across absences, is the learning route AD2 itself pointed to.
- AD4's felt formula (1 − p̂)·Δq is a named variable written into expression. I accept this as a further [HC] rule in AD4 (my count rises to 3) and as a Principle-2 tension.

**Where I add what CAD1 does not have:**
- AD1's liveness never starts for a partner whose Γ passed by chance (AD1-1). The per-lapse bound is false as written.
- AD1's m\*^p is the oracle r in code (AD1-3).
- The twin protocol's ε\* scales with hand-set arm and leak sizes, and "pass if ε\* ≤ ε_G0" rewards worse need-scoring. AD1's suppression arm is a repeated base run (§0.2).
- AD3's port passes ≥ 10× only on unmatched support: on matched support it is 6–11×.
- AD2's P(gone) at day 30 is set by π, S₀ and c (0.18–0.98 across plausible priors).
- AD4's year-1 bound fails on a fresh 480-seed batch (upper 2.28 %). It passes only when pooled (about 1.90 %).

**Small differences, none needing the operator:**
- **Magnitude of AD1's ratchet.** CAD1's analytic boundary gives about 38 contact-h by year 1. AD1's own code (sgd.py, with S^p AND S^b) gives 11–12 h after 500 h known and 16–17 h after 1,500 h. Both grow without limit, and the direction is the finding.
- **AD3's retroactive gap crediting.** CAD1 counts it as a hand rule. I read it as the design's form, with CAD1's learned version (credit by which parameters the observation updates) as a refinement rather than a debt.
- **CAD1's cause-blind twin** (inject his reaction into the never-needy twin; require bitwise equality) is the right test of the *design*, and better than my absolute-leak rule for that purpose. It still needs a positive control through the real misscoring path, at the measured ε_G0, to show the test can see the bug. The two proposals combine: cause-blind bitwise equality as the pass rule, and the K arm as a power check only.
