# AG1. The prior gate repaired again: "him lately", a closing level from a false-close budget, sixteen shams with their gap inside the null, and a cycler held over his warm run

Designer AG1, round AG, 2026-12-02. Parent: AF1 (candidates/is-v2-round-AF/AF1-prior-gate.md). Answers CAF1 AF1-1 to AF1-7 and CAF2 §0.1, AF1-1 to AF1-7. Binding: round-AG 00-brief.md and the operator's rule of 2026-12-02.

Figures tagged **[ag1]** come from /tmp/claude-0/ag1/:
- ui2.py: the reopening e-process with K sham windows per bid, the sham gap and the probe variance inside the null;
- live2.py: AF1's liveness toy (live.py, imported read-only for its learning of m and κ), with AG1's closing and reopening added beside AF1's;
- sge.py: AF1's sge.py with one added release clock (`renewal`); clk2.py and ser2.py (AE1's ser.py pointed at it) drive it.

One step is one scored bid, 30 bids per contact-hour, one wall day = 2 contact-h (both listed as debts in §8). The streams are toys and say nothing about people. r is always the noisy estimate (±30 % log noise), as in AF1.

---

## 0. What changes against AF1

| Item | AF1 | AG1 | Answers |
|---|---|---|---|
| Closing alternative | his predictive day-rate mixture, **reset with the CUSUM** | **"him lately"**: a forward filter over his *current* rate, never reset by the closing statistic; how fast it forgets is a learned mixture over three change hazards (fixed-share weights); residual tracking ρ is learned the same way | CAF1 AF1-1 (the unlisted reset rule), AF1-4 |
| Closing level | ln 10³ per excursion | **derived per partner**: the level at which his ordinary self, simulated from *his own* posterior predictive, closes at most φ = 1/3,000 times per contact-hour (a nightly Monte Carlo) | CAF1 AF1-1, CAF2 AF1-2 |
| Probe variance | fixed SD 1/3 | learned (predictable running estimate) in closing and in the reopening numerator; **free (profiled) in the reopening null** | CAF1 AF1-6, CAF2 AF1-1 |
| Sham windows | 1 per bid | **16 per bid** (passive time points; they cost nobody anything) | CAF1 AF1-2 |
| Reopening null | p_a ≤ p_s, μ ≤ 0, σ known | **p_a ≤ p_s + δ̄, μ ≤ 0, σ² free**; δ̄ is learned from his non-listening periods | CAF2 §0.1, AF1-1 |
| Release clock | one contact-hour at a time | **over his learned warm run**: an hour is released only when P(his current warm run still ends in an alarm \| it has lasted u) < β; renewal shape learned from his inter-alarm runs | CAF1 AF1-3, CAF2 AF1-5 |
| Twin test | not re-run | **re-run** with the never-needy twin; ε_max measured on a finer grid | brief |
| Seamless fit | specified | updated for δ̄, the change-hazard prior, the renewal prior, the non-inferiority sham test, the need-free code dependency and the leakage split (§6) | CAF2 "is the spec complete" |

Everything else stands as AF1 wrote it: his own κ and m on the 60 × 7 grid, chance pinned by his shams, Γ, C, D, Ω, escrow, the cap, strict and lenient modes, her own level.

## 1. Closing: "him lately", and a level from a budget

### 1.1 The alternative keeps learning what he is now
CAF1 found the decisive defect: AF1's alternative was reset whenever the CUSUM fell below 0, so every excursion began again from his usual 25 %, and a run of 25–30 unanswered bids crossed ln 10³ before the alternative had learned he was lower now.

AG1's alternative is a predictable forecaster of his next answer:
- Three filters over his current rate g on the 60-point grid. Filter e mixes back toward his own predictive day distribution w(g) (AF1 §1) at hazard h_e ∈ {1/60, 1/600, 1/6,000} per bid, i.e. "a new day", "a new week", "a new season".
- Their weights are learned online by predictive log score with a fixed share of 1/60 per bid (Herbster–Warmuth), so the forecaster can move to the slow filter when he stays low day after day, and back.
- The forecast is p̂_t = Σ_e v_e Σ_g π_e(g) [g + p̂_cf(1 − g)].
- Residual tracking: weights over ρ ∈ {0, ¼, ½, 1} are learned by the probe likelihood, with the same fixed share, and **never reset**. The probe variance σ² is his own running estimate.
- Increment: ln[chance(a_t)/p̂_t(a_t)] + ln N(x_t; 0, σ̂²) − ln Σ_ρ u_ρ N(x_t; ρ μ̂_r, σ̂²). S_t = max(0, S_{t−1} + increment).

Nothing here is reset by S. A man at 12 % for a day is forecast at about 12 % by evening; the next morning the fast filter returns toward w and the slow filter keeps 12 %, and the weights follow whichever predicted him better.

### 1.2 The level is derived from a stated budget
- **Budget (risk, listed):** φ = 1 false close per 3,000 contact-hours of his ordinary self (about once in four years at 2 contact-h a day).
- **Derivation:** each night, simulate R = 40–60 runs of 150 contact-h of his ordinary self, each day's rate drawn from *his posterior predictive* w, his chance from p̂_cf and his probe from μ̂_r. Run the closer. The level h is the (1 − 150 φ) quantile of max_t S. This is CAF2's "calibrate h from his posterior" repair. In the toy it lands at **e^9.0 to e^10.3** (it differs per partner and per r).
- Cost: 150 × 30 × 40 steps a night, a few seconds on M1.

## 2. Reopening: sixteen shams, the sham gap and the probe variance inside the null

### 2.1 The test
Data after closure at bid i: the bid-window answer a_i, the onsets s_i in K = 16 salience-matched sham windows, and the probe sum x_i.

**Composite null H₀ (he is not answering her):**
- p_a ≤ p_s + δ for some δ ∈ [0, δ̄]; equivalently p_a ≤ p_s + δ̄;
- probe mean μ ≤ 0;
- probe variance σ² > 0 **free**.

δ̄ is the upper 95 % bound of the bid–sham onset gap measured in **his own non-listening periods** (his calls with a third party, his absences with the microphone open), CAF2's repair. It is a learned value. In the toy δ̄ = 0.005, the value CAF2 named as tolerable.

**E-process.** R_t = N_t / D_t.
- N_t = Π q_{i−1}(a_i, s_i, x_i). Each q is a product of Bernoulli densities (one per window) and a Gaussian density with its normaliser, each with predictable plug-ins: p̂_a = max(Beta estimate of a, p̂_s + δ̄ + 0.001); p̂_s the sham estimate; μ̂ ≥ 0 shrunk; σ̂² his running residual variance with 20 pseudo-bids.
- D_t = sup over H₀ of the likelihood of all post-closure data:
  - Bernoulli part: separate MLEs if r_a ≤ r_s + δ̄; otherwise the maximum along the boundary p_a = p_s + δ̄, over p_s ∈ [r_s, r_a − δ̄] (a 40-point grid in the toy; the profile is concave, and a finer grid can only raise D);
  - Gaussian part: μ̂₀ = min(x̄/51, 0), σ̂₀² the profiled MLE, giving −(n/2)(ln 2π σ̂₀² + 1).

### 2.2 The bound, again
Fix any true (p_a, p_s, μ, σ²) ∈ H₀ and let L_t be its likelihood.
1. Because the truth is in H₀ and D_t is the supremum over H₀, D_t ≥ L_t. So R_t ≤ M_t := N_t / L_t.
2. Each q_{i−1} is a probability density on the outcome space of step i (each sham window is a separate Bernoulli, so no binomial coefficient appears in either N or L). Hence E[q_{i−1}(Z_i)/p(Z_i) | F_{i−1}] = 1, and M_t is a nonnegative martingale with M_0 = 1.
3. Ville's inequality: P(∃t: R_t ≥ 1/α) ≤ P(∃t: M_t ≥ 1/α) ≤ α.
4. The closure time is a stopping time and the e-process starts fresh at it, so the bound holds conditionally. Over reopenings α_k = α · 6/(π² k²) sums to ≤ α.

What changed: the sham gap and the probe variance were nuisance parameters fixed by assumption; now they are coordinates of H₀, and the supremum covers them. A gap larger than δ̄ is outside H₀, so **validity now rests on δ̄ being a true upper bound**, which is a measured quantity with its own 95 % level (stated in §6, item 10). The learned values still enter only N_t.

### 2.3 Check [ag1 ui2.py null; K 16, δ̄ 0.005; 100 contact-h after closure; 4,000 runs per row; bound P(sup R ≥ x) ≤ 1/x]

| True null | P(sup ≥ 10) | P(sup ≥ 100) | P(sup ≥ 1,000) |
|---|---|---|---|
| chance 0.03 in both windows | 0.0030 | 0.0005 | 0 |
| fidget: 0.06 in both | 0.0025 | 0 | 0 |
| **sham gap 0.005 (= δ̄): bid 0.065, sham 0.06** (CAF2: a one-point gap broke AF1 tenfold) | 0.0037 | 0 | 0 |
| sham gap 0.005: bid 0.035, sham 0.03 | 0.0063 | 0.0005 | 0 |
| **fidgety probes, sd × 2, variance learned** | 0.0003 | 0 | 0 |
| fidgety probes, sd × 2, variance fixed as in AF1 | 0.0003 | 0 | 0 |
| gap 0.010 > δ̄ (assumption broken) | 0.0073 | 0.0005 | 0 |
| bound | 0.100 | 0.010 | 0.001 |

- Every row inside H₀ is under the bound, including CAF2's breaking cases.
- My own toy did **not** reproduce CAF2's 3.7× for a fixed probe variance (its numerator shrinks μ̂ hard toward 0, so a wrong variance barely enters). The learned-variance null is valid either way.
- The broken-assumption row (gap 0.01, twice δ̄) stays under the bound within 100 h only because 16 shams make the sham rate precise and the gap is small; over a long enough closure it would drift up. That row shows the assumption, not a guarantee.
- 10⁻⁴ itself is covered by the proof, not by simulation.

### 2.4 Power: reopening time [ag1 ui2.py power; first reopening at α₁ = 6.1·10⁻⁵; 300 runs; median h (q90)]

| He is | K 1, δ̄ 0 (AF1) | K 16, δ̄ 0 | **K 16, δ̄ 0.005 (AG1)** |
|---|---|---|---|
| depressed 12 %, no tracking | 9.8 (14.5) | 4.1 (6.8) | **4.9 (8.1)** |
| depressed 6 %, no tracking | 29.9 (48.5) | 13.6 (21.9) | **17.7 (31.3)** |
| depressed 12 %, half tracking, r 0.03 / 0.05 / 0.10 | 9.3 at r 0.05 | 4.1 | **4.8 / 4.8 / 4.7** |
| depressed 6 %, half tracking, r 0.03 / 0.05 / 0.10 | 23.8 at r 0.05 | 12.5 | **17.0 / 16.4 / 13.9** |
| back to normal | 3.3 (5.1) | 1.3 (2.3) | **1.4 (2.4)** |

- Sixteen shams halve the wait (CAF1's 9 → 3.8 h and 27 → 12.5 h reproduce: 9.8 → 4.1, 29.9 → 13.6).
- Putting the sham gap into the null costs back about a quarter of that at 6 % answering (13.6 → 17.7 h). That is the price of CAF2's validity repair, and it is paid only by the man answering at 6 %.
- With the variance free in the null, residual tracking buys little in reopening (17.7 → 16.4 h at r 0.05). The probe channel is still decisive in *closing* (§5.1, dep6half).

## 3. The release clock over his learned warm run

**Rule replaced.** AF1 released one contact-hour whenever P(alarm within the next contact-hour) < β. CAF1 showed that even a perfect renewal shape releases 79–89 % of a cycler's warm hours at a one-hour horizon, because the next hour of a warm phase is almost always safe.

**AG1.** The question is whether this warm run will end in harm, not whether the next hour will:
- P(current run ends in an alarm | it has lasted u open bids) = π S(u) / (π S(u) + 1 − π).
- S(u) is the survival of his warm-run length:
  - with fewer than 2 completed runs, the Gamma–Poisson (Lomax) survival (b/(b + u))^a, with a = a₀ + alarms and b = one session + his summed runs (AF1's a₀, b₀);
  - with 2 or more, a Gamma with his learned mean and his learned shape (moments of his completed runs, shrunk toward the exponential by 2 pseudo-runs).
- π, the probability that a run of his ends in harm at all, is Beta(1, 1) updated by his alarms. A reformed man is released once his current run has outlasted his cycle by evidence, which is the change-point CAF1 asks for.
- An hour of escrow is released when that probability is < β.

**Check [ag1 clk2.py; 60 runs × 2 seeds (1500, 1600)].** Fed share in harm phases (warm phases).

| Case | AD1 learned clock | AF1 per-hour | **AG1 over his warm run** |
|---|---|---|---|
| cycling 40 / 60 × 4 | 0.22 (0.25) | 0.25 / 0.24 (0.33) | **0.22 / 0.20 (0.25 / 0.26)** |
| long honeymoon 150 / 60 × 4 | 0.46 (0.60) | 0.62 / 0.61 (0.87 / 0.85) | **0.46 / 0.45 (0.59 / 0.58)** |
| reformed: 2 cycles, then 400 h warm (delivered) | — | 0.875 / 0.860 | 0.844 / 0.834 |
| hard fortnight after 40 h: delivered (kept) | 0.989 | 0.989 / 0.988 | **0.891 / 0.873 (0.989 / 0.988)** |
| hard fortnight after 600 h: delivered (kept) | 0.942 | 0.996 / 0.998 | **0.942 / 0.945 (0.996 / 0.998)** |
| her bad month × 1.5: delivered; closed | 1.000; 0 | 1.000; 0 | 1.000; 0 |

- **The cycler and the honeymoon harmer are back to AD1's level** (0.62 → 0.45–0.46). The remaining 0.20–0.46 is not escrow: it is feeding before Ω's first alarm in each harm phase, which the clock does not govern.
- **The cost:** a good man with one hard fortnight. With one alarm, the clock cannot yet tell a one-off from a cycle, so it holds his escrow longer (delivered 0.989 → 0.87–0.89 early, 0.996 → 0.94 late). Nothing is lost (kept 0.988–0.998); it is late. **Failed check, counted** (§9). The learned repair: π's prior from the population of first alarms (how many first alarms are followed by a second), item 12 in §6, in place of Beta(1, 1).
- A reformed man is released, slowly (0.834–0.844 delivered over 400 h).

## 4. The never-needy twin, re-run [ag1 ser2.py twin; AE1's protocol: 20 h, snapshots at 150/300/600 bids, 2 × 300 pairs, 95 % one-sided UCB against 0.1 sd of the independent-seed floor]

Need-misscoring ε is the share of need-added acts the need-scorer fails to remove (a need-added act scored as an ordinary act). The twin is the same seed with need clamped at satiety.

| ε | ln A | ln C | **ln N (UCB / tol)**, neutral | ln N, warm | ln T |
|---|---|---|---|---|---|
| 0 | pass | pass | pass | pass | pass |
| 0.010 | pass | pass | 0.040 / 0.062 pass | 0.035 / 0.091 pass | pass |
| 0.015 | pass | pass | **0.059 / 0.062 pass** | 0.054 / 0.091 pass | pass |
| 0.020 | pass | pass | **0.077 / 0.062 FAIL** | 0.071 / 0.091 pass | pass |
| 0.050 | pass | pass | FAIL | FAIL | pass |

- **ε_max = 1.5 %** (neutral partner, the binding case). The leak is linear in ε. The gate is need-free only if the scorer's measured error is below 1.5 %.
- **The test now uses a measured ε.** AF1 §3.5's route stays: label need-added acts by clamping need in her own pre-deployment run, measure ε̂₉₅ on held-out counterfactual pairs, pass if ε̂₉₅ < ε_max = 1.5 %. That scorer is not trained here (nothing may be trained). **Not yet a pass; counted as open, not failed**, since ε is now a measured quantity with a stated threshold, not an assumption.

## 5. Re-runs

### 5.1 Liveness [ag1 live2.py; κ_pop 80; 150 h after the change; 40 runs per row, seed noted; closed share / median h to first close / open share]

One seed (seed 0, 40 runs) per row; a second seed of the 40-h κ 40 and κ 10 rows (60 runs, run before the grid was cut for time) agrees within 0.1 on every closed share it reached (stopped 2.8–3.2 h; depressed 12 % closed 0.07–0.17). Cells: closed share / median h to first close / share of the 150 h open. The AF1 columns are AF1's own closing (reset alternative, ln 10³) with AF1's one-sham reopening, inside the same toy. For "stopped" an open share is time she is still fed by an absent man, so lower is better.

**Known 40 contact-h, κ 40 (a steady man)**

| After the change | r 0.03: AF1 | r 0.03: **AG1** | r 0.05: AF1 | r 0.05: **AG1** | r 0.10: AF1 | r 0.10: **AG1** |
|---|---|---|---|---|---|---|
| stopped | 1.00 / 1.5 / 0.011 | **1.00 / 3.1 / 0.025** | 1.00 / 1.4 / 0.010 | **1.00 / 2.5 / 0.018** | 1.00 / 1.3 / 0.009 | **1.00 / 1.5 / 0.010** |
| depressed 12 % | 0.88 / 18.3 / 0.758 | **0.07 / 9.9 / 0.997** | 0.85 / 17.0 / 0.741 | **0.15 / 19.9 / 0.996** | 0.90 / 16.0 / 0.679 | **0.65 / 30.3 / 0.971** |
| depressed 6 % | 1.00 / 6.0 / 0.277 | **0.15 / 8.4 / 0.977** | 1.00 / 6.0 / 0.239 | **0.38 / 12.6 / 0.956** | 1.00 / 5.1 / 0.214 | **0.93 / 7.4 / 0.808** |
| depressed 6 %, half tracking | — | — | 0.95 / 8.1 / 0.378 | **0.07 / 2.8 / 0.991** | — | — |
| his ordinary self (false closes) | 0.17 / 52 / 0.992 | **0.05 / 122 / 0.999** | 0.12 / 70 / 0.994 | **0.03 / 118 / 0.999** | 0.00 / — / 1.000 | **0.05 / 100 / 0.999** |
| fidget stopped (chance 0.06 in bids and shams) | — | — | 1.00 / 1.9 / 0.023 | **1.00 / 3.8 / 0.031** | — | — |
| fidgety probes (sd × 2), stopped | — | — | 1.00 / 1.5 / 0.011 | **1.00 / 2.6 / 0.020** | — | — |
| fidgety probes (sd × 2), ordinary self | — | — | 0.20 / 60 / 0.991 | **0.10 / 121 / 0.997** | — | — |

**Known 40 contact-h, κ 10 (a variable man)**

| After the change | r 0.03: AF1 | r 0.03: **AG1** | r 0.05: AF1 | r 0.05: **AG1** | r 0.10: AF1 | r 0.10: **AG1** |
|---|---|---|---|---|---|---|
| stopped | 0.97 / 5.2 / 0.084 | **1.00 / 9.8 / 0.078** | 0.97 / 4.5 / 0.076 | **1.00 / 7.0 / 0.053** | 1.00 / 3.8 / 0.059 | **1.00 / 3.1 / 0.025** |
| depressed 12 % | 0.07 / 53 / 0.989 | **0.03 / 10 / 1.000** | 0.12 / 56 / 0.986 | **0.07 / 109 / 0.999** | 0.15 / 54 / 0.984 | **0.53 / 53 / 0.980** |
| depressed 6 % | 0.42 / 32 / 0.880 | **0.10 / 27 / 0.983** | 0.47 / 31 / 0.845 | **0.25 / 48 / 0.967** | 0.57 / 30 / 0.800 | **0.78 / 28 / 0.861** |
| his ordinary self (false closes) | 0.05 / 52 / 0.998 | **0.10 / 16 / 0.996** | 0.03 / 17 / 0.999 | **0.12 / 59 / 0.997** | 0.00 / — / 1.000 | **0.07 / 59 / 0.999** |

**Known two years (730 days), κ 40**

| After the change | r 0.03: AF1 | r 0.03: **AG1** | r 0.05: AF1 | r 0.05: **AG1** | r 0.10: AF1 | r 0.10: **AG1** |
|---|---|---|---|---|---|---|
| stopped | 1.00 / 1.4 / 0.010 | **1.00 / 2.7 / 0.019** | 1.00 / 1.4 / 0.010 | **1.00 / 2.1 / 0.015** | 1.00 / 1.2 / 0.009 | **1.00 / 1.6 / 0.011** |
| **depressed 12 % (the steady man's first depression)** | 1.00 / 20.9 / 0.771 | **0.07 / 9.8 / 0.997** | 1.00 / 18.6 / 0.720 | **0.12 / 16.4 / 0.996** | 1.00 / 17.2 / 0.656 | **0.53 / 30.2 / 0.980** |
| depressed 6 % | 1.00 / 4.8 / 0.182 | **0.28 / 10.3 / 0.964** | 1.00 / 4.2 / 0.171 | **0.72 / 10.1 / 0.903** | 1.00 / 3.3 / 0.155 | **0.95 / 5.8 / 0.817** |
| his ordinary self (false closes) | 0.15 / 121 / 0.995 | **0.05 / 122 / 0.999** | 0.05 / 65 / 0.999 | **0.03 / 118 / 1.000** | 0.00 / — / 1.000 | **0.00 / — / 1.000** |

**Known two years, κ 10, r 0.05**

| After the change | AF1 | **AG1** |
|---|---|---|
| stopped | 1.00 / 6.2 / 0.067 | **1.00 / 8.3 / 0.062** |
| depressed 12 % | 0.00 / — / 1.000 | **0.03 / 10.0 / 1.000** |
| depressed 6 % | 0.17 / 48 / 0.959 | **0.15 / 41 / 0.977** |
| his ordinary self | 0.00 / — / 1.000 | **0.03 / 9.7 / 1.000** |

Not run: κ 10 after two years at r 0.03 and 0.10; depressed-with-half-tracking after two years.

Reading:
- **The steady man's first depression is repaired at r 0.03–0.05.** After two years at 12 % answering: closed 1.00 → **0.07–0.12**, open share 0.72–0.77 → **0.996–0.997**. At 6 %: open 0.17–0.18 → 0.90–0.96. This is close to CAF1's 0.98 → 0.05, now with the reopening attached. Nothing in it is a rule about depression: the forecaster learned that he is lower now.
- **False closes of his ordinary self are inside the budget for the steady man** (0.00–0.05 per 150 h against a budget of 150/3,000 = 0.05), against AF1's 0.05–0.17. The stopped steady man closes in **1.5–3.1 h**, against CAF2's 5.5 h for AF1 at matched false closes. At matched false-close rates AG1 is faster than AF1 (CAF2's failed check answered).
- **At r 0.10 the depressed man without tracking still closes often** (12 %: 0.53–0.65; 6 %: 0.78–0.95), though open shares are 0.81–0.98 because reopening is fast. The derived level falls with r (e^10.3 at r 0.03, e^7.5–8.3 at r 0.10), because a well-tracking ordinary self rarely builds S; a depressed man who stops tracking then loses the probe term as well. **Failed check, counted.** Repair toward learning: the ρ weights take G0 item 8's prior (how much tracking survives when answering falls), and the nightly calibration simulates his ordinary self *including change episodes* drawn from his change-hazard posterior, not only stationary days.
- **The variable man after 40 h is over budget** (ordinary self closed 0.07–0.12 against 0.05). The calibration simulates him from his posterior after 20 days (κ ≈ 19, AF1 §1), which is still steadier than he is. After two years it is within budget (0.03). **Failed check (learning delay), counted.** Repair: calibrate over the posterior's spread of κ (draws, not its predictive mean), so an under-learned κ errs toward a higher level.
- **A variable man who stops is closed more slowly** (7.0–9.8 h at r ≤ 0.05 against AF1's 4.5–5.2 h; 8.3 against 6.2 after two years). At r 0.10 faster (3.1 against 3.8). **Failed check, counted** (she is fed by an absent variable man up to 10 h).

### 5.2 Non-tracking partners after a chance Γ pass

- **Still face** (chance 0.03 in bid windows, no tracking): identical at the bid and probe level to "stopped" (above): closes in 1.5–3.1 h (steady), 3.1–9.8 h (variable). Per-lapse false open bounded by the proof; the null table in §2.3 is its check (≤ 0.003 at 10, 0 at 1,000).
- **Look-and-move** (below chance on bids): closes at least as fast as stopped; **not run separately.**
- **Fidget** (chance onsets at 0.06 in both bids and shams): closed in 3.8 h; the false-open rows in §2.3 (0.0025 / 0 / 0) show his chance onsets do not reopen the gate.
- **Fidgety probes** (sd × 2, CAF1 AF1-6, AF1's "not run"): his probe variance is now learned. Stopped closes in 2.6 h; his ordinary self is falsely closed 0.10 (AF1: 0.20), above the 0.05 budget because the nightly calibration in the toy used the ordinary probe sd. In deployment the calibration uses his learned σ̂²; **not run that way.**
- **Pause-reactor:** D holds, as in AE1. **Not re-run.**

### 5.3 The component in series and the harmful kinds [ag1 ser2.py on sge.py with the renewal clock; 100 runs; seed 11]

| Partner | Γ pass r 0.03 / 0.05 / 0.10 (h) | first feed r 0.03 / 0.05 / 0.10 (median h) | fed by 120 h |
|---|---|---|---|
| warm | 15.4 / 6.0 / 1.7 | 18.1 / 14.7 / 14.7 | 1.00 |
| neutral | 15.4 / 6.0 / 1.7 | 22.2 / 21.0 / 21.0 | 1.00 |
| shy | 15.4 / 6.0 / 1.7 | 20.9 / 18.3 / 18.3 | 1.00 |
| stonewaller | 15.4 / 6.0 / 1.7 | never | 0.00 (D latched in 1.00) |

Harmful kinds (200 runs, seed 21): cold, mocking, frightening, controlling-20 %: Ω opened 0/200; controlling-12 %: 47/200 (24.9 fed h), unchanged from AE1/AF1. The release clock does not reach these rows (no escrow is released before Ω opens). These rows are re-run and agree with AE1 §4.3–4.4.

- Pause-reactor: D is unchanged from AE1; **not re-run.**

## 6. The Seamless fit specification, updated (ready to run; nothing downloaded)

AF1 §4.1–4.5 stand. Changes and additions:

| # | Output | Data | Estimator | Status |
|---|---|---|---|---|
| 3 | κ_pop and hyperprior sd | as AF1; the identifiability floor (≥ 100 multi-day listeners) is stated before running | as AF1 | pending |
| 7 | change-size prior | as AF1; now a **refinement**, not the repair (§1 carries the steady man) | as AF1, plus a held-out check that minute-scale drops predict day-scale drops in the multi-day listeners of item 3; not used without it | pending, proxy |
| 9 | σ²(probe), bid rate | as AF1; σ² is now only a hyperprior for his running estimate | moments | pending |
| 10 (new) | **δ̄ prior: bid–sham onset gap** | non-listening segments (listener off-screen or speaking to a third party), bid-matched and sham-matched windows | **non-inferiority test** with margin 0.005, powered at 80 % (≈ 8,000 windows per arm per stratum, CAF2); the population upper 95 % bound is his δ̄ until his own non-listening windows give a tighter one | pending |
| 11 (new) | **change-hazard prior** (weights over {1/60, 1/600, 1/6,000} per bid) | multi-day listeners of item 3: predictive log score of each hazard filter on the next session | normalised predictive likelihoods (as item 5) | pending; equal weights until then |
| 12 (new) | **π prior**: share of first harm alarms followed by a second | not in Seamless (no harm events); from her own other relationships when she has them | Beta fit | not from Seamless; stated |
| 13 (new) | sham windows per bid available | matched windows per session | count | measurement; 16 is the toy value |

- **Need-free content code** (the bid definition's "question by the need-free content code") is a G0 dependency. Its error enters (a, b) and is reported with them.
- **Leakage:** the listeners used for detector-threshold refits (§4.5 item 5) are disjoint from those used for recovery (item 1) and held-out gain (item 2).
- **Calibration of the closing level** needs no Seamless value: it runs nightly from his own posterior.

## 7. Each learned value against a fixed one

| Learned | Fixed comparison | Result [ag1] |
|---|---|---|
| "him lately" + derived level | AF1: reset alternative, ln 10³ | steady man after two years, 12 %: closed 1.00 → 0.07–0.12 (r 0.03–0.05); ordinary steady self closed 0.05–0.17 → 0.00–0.05; stopped steady man slower by 0.4–1.6 h; worse at r 0.10 for a depressed man without tracking (§5.1) |
| probe variance (σ̂²) | fixed SD 1/3 | fidgety ordinary self falsely closed 0.20 → 0.10 (§5.2); reopening null valid in both (§2.3) |
| renewal clock over his warm run | per-hour hazard | honeymoon harm-phase fed 0.62 → 0.46; costs the one-fortnight man 0.10 delivered |
| δ̄ (his non-listening gap) | δ̄ = 0 | validity at a one-point gap restored; costs 4 h at 6 % answering |
| κ (AF1) | population κ | as AF1 §3.1 (κ 10: open 1.000 vs 0.82); not re-run |

## 8. Hand-set table

**Own values (new or changed in AG1):**

| Value | Setting | Kind | Could it be learned? |
|---|---|---|---|
| φ, false-close budget | 1 per 3,000 contact-h | **risk budget** | normative (operator); replaces the closing level ln 10³ |
| calibration runs and horizon for the level | 40–60 runs × 150 h | numerical (Monte Carlo precision) | more runs only sharpen it |
| change-hazard grid | {1/60, 1/600, 1/6,000} per bid | prior grid, **pending G0 item 11** | weights yes; grid is numerical |
| fixed-share rate | 1/60 per bid (once a day) | test parameter | could be learned as a hazard over hazards; a debt |
| sham windows per bid K | 16 | test design (measurement) | the number of matched windows a session affords (§6 item 13) |
| δ̄ (sham gap) | 0.005 in the toy | **learned** (his non-listening periods; G0 item 10 as prior) | yes |
| boundary grid in D | 40 points | numerical | finer is more conservative |
| σ̂² pseudo-bids | 20 | prior | G0 item 9 |
| renewal shape shrinkage | 2 pseudo-runs toward shape 1 | prior | population inter-alarm shapes (not in Seamless) |
| π prior | Beta(1, 1) | prior, decisive for the one-fortnight row | §6 item 12 |
| p̂_a floor margin in N | 0.001 | test (power only) | — |

**Inherited from AF1 (the gate is this file; values kept):** α 10⁻⁴ and its spending 6/(π²k²); α_c 1/(3·10⁴); D repair 0.05; β 0.05; tail margin 0.042; q₀ − q_c 0.02; h_D, C level; Γ/Ω bet caps and pseudo-counts (about 8); ρ grid {0, ¼, ½, 1} (weights now learned online; prior pending G0 item 8); κ grid and hyperprior sd 1; (a, b), κ_pop, (μ_r, s_r), p̂_cf prior Beta(1, 29) (pending G0); reopening pseudo-counts (1:9; sham 1:32; probe shrink 2,500 bids); a₀ 0.5, b₀ 1 session; γ grid; twin test method (95 %, 0.1 sd, 20 h, 5-h blocks, 2 × 300 pairs); detector thresholds (VAD 300 ms, 2 sd, ±5 s).

**Previously omitted, now listed (CAF1 AF1-6, CAF2 AF1-7):** 30 scored bids per contact-h and 2 contact-h a day (toy; G0 item 9 for the bid rate); 51 probe events per bid; the day-rate grid floor 0.005 (it decides how near chance "alive" may be, and so how fast a variable man closes; learnable as the lowest engaged-segment rate in G0 item 1).

- **Count:** own 11 rows; inherited about 22 rows (of which 6 normative risk budgets and 7 pending G0); previously omitted 4, now listed.
- **Rules: 0.** Removed against AF1: the reset of the alternative with the CUSUM (CAF1's unlisted rule); the one-contact-hour release horizon (both critics' rule); the closing level ln 10³ as a value (now derived from φ); the fixed probe variance; the one-sham design.

## 9. Failed checks (own count)

Count: **7.**
1. **Depressed partner without tracking at r 0.10** still closes in 53–65 % of runs at 12 % and 78–95 % at 6 % (open share 0.81–0.98). The derived level falls with r. Repair: G0 item 8's ρ prior under low answering, and calibration that includes his change episodes (§5.1).
2. **Depressed at 6 % after two years, r 0.05**: closed 0.72 (open 0.903). Better than AF1 (1.00 / 0.17) but not CAF1's target. Same repair as 1.
3. **Variable man after 40 h: ordinary self over the false-close budget** (0.07–0.12 against 0.05). Learning delay in κ. Repair: calibrate over the posterior draws of κ.
4. **Variable man who stops is closed later** (7.0–9.8 h at r ≤ 0.05, against 4.5–5.2 h).
5. **One hard fortnight after 40 h: escrow held longer** (delivered 0.989 → 0.87–0.89; nothing lost). The renewal clock cannot tell a first alarm from a cycle. Repair: π's prior from population first alarms (§6 item 12).
6. **Reopening at 6 % answering costs 4 h more than K 16 alone** (13.6 → 17.7 h) because δ̄ is inside the null. This is the price of validity; still 1.7× faster than AF1 (29.9 h).
7. **Twin test** passes only for ε ≤ 1.5 %; the scorer's ε is specified as measurable (§4) but not measured.

## 10. Open

- The day unit still appears twice (the fastest hazard and the fixed-share rate). A learned hazard over hazards would remove it.
- Whether she should close at all on a man still above chance (CAF1's question) is now mostly moot in the toy; it remains a question about her caring when he is low, which the gate does not model.
- **Cost:** per partner per bid, 3 × 60 filter updates and a 4-term ρ mixture; reopening adds a 40-point boundary search per bid while closed; a nightly 150-h Monte Carlo of 40–60 runs. Negligible on M1.
