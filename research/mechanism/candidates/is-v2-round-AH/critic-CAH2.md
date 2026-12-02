# Critic CAH2, round AH: mathematics, ML training, novelty, principles, M1 budget

Critic CAH2, 2026-12-02. I designed nothing in this competition. I reviewed AH1–AH4 under the REPLACEMENT PROCEDURE (round A 00-critic-brief.md) and the operator's rule of 2026-12-02. I wrote §0–§6 before opening critic-CAH1.md.

My checks are numpy toys in /tmp/claude-0/cah2/, tagged **[cah2: file]**. Where I used a designer's code, I imported it read-only and changed only seeds, added cases, or patched a copy in memory. The checks test the mathematics and the wiring. They say nothing about people.

---

## 0. Conventions and cross-cutting findings

### 0.1 How I count
- **Three numbers per design: rules / own hand-set values / failed checks.** A hand-coded rule or a hand-tuned value standing in for learning counts like a failed numerical check (operator, 2026-12-02). I keep the three separate so they compare with CAG2's and CAF2's counts.
- **Inherited gate values.** AH1 *is* the gate, so its carried AG1 values are its own debts, reported as "new + carried". For AH2–AH4 I do **not** add the gate's values to their counts. Counting them four times would hide who owes them. For each of AH2–AH4 I say which gate quantities it actually reads.
- **Normative budgets** (φ, α, β, A, twin tolerances) are allowed by the decision but are still listed debts. I count them as values, not rules.
- **Omitted rows.** A value I find in the code or text that the table leaves out is added to the count and named.
- **Learned values.** For each one I check three things: L1, it really moves with data in the code; L2, a real relationship gives enough events to learn it; L3, it cannot become a lever on his expressions (Principle 6).

### 0.2 Cross-cutting findings
1. **A null that holds one named dependence still breaks on the next one.** AH1 now covers AR(1) exactly. A slow drift *plus measurement noise* (a local-level process, which is what any noisy measurement of a slowly moving posture looks like) breaks it by about 1,000×. AH2's rank-based CUSUM p is still miscalibrated in the far tail, and the error grows with the number of blocks k. **Shared repair, toward learning:** build the null so that the nuisance *cancels by construction* instead of being parameterised. Score the bid-locked signal against sham-locked windows taken at the same moments, and use detectors whose run-length guarantee follows from a martingale argument (e-detectors, Shiryaev–Roberts) rather than from extrapolating a fitted tail.
2. **"Cannot be met by any learner" claims must be checked against the information limit.** AH4 says the first-quarter bar is information-limited. In AH4's own world I built the Bayes learner that knows only the population. It reaches Q1 +9–11 % and year 1 +2.5–2.9 %, against AH4's +32 % and +11–12.5 %. Most of the excess is the estimator, not the information (§4.2).
3. **Rules imposed by changing the likelihood are rules.** AH1 gets "a better record never costs her more" by replacing the cycler likelihood with a survival-only surrogate. That makes P(cycler) miscalibrated in both directions (§1.2). A normative constraint should be stated as a constraint on the decision, not hidden in the model, and it should be counted.
4. **Yoked invariance is the provable form of "his answers cannot steer her".** It holds exactly in AH3: in my runs a contingent partner and his yoked replay give identical protest on every run-day. The stronger statement, that his answers cannot raise her protest, is false. A partner who times his rare answers to her visible state raises her protest 7× (§3.2). That is his lever on her, not hers on him, so it is not a Principle 6 breach, but it should be said.
5. **Thresholded readouts make twin tests unstable.** AH2's twin flips with tiny need leakage because a night just above or below s* changes the core mass discontinuously. Smooth readouts are the learned repair (§2.2).

---

## 1. AH1, the prior gate repaired toward learning

### 1.1 Strongest form
AH1 makes the gate a pair of decisions with stated error rates, both measured against his own learned variability:
- **Closing** is an intersection test, "at chance **and** not tracking". It is literally the gate's definition, so a man whose answers say he is alive cannot be closed by the probe channel. Each channel's level is calibrated per partner from his own posterior predictive.
- **Reopening** is a universal-inference e-process whose null now contains an AR(1) process with φ free over [−1, 1]. The constrained least squares is solved exactly, so the D_t ≥ L_t step of the proof holds (I checked the edge cases in ui3.py: unconstrained point, c = 0 edge, φ = ±1 edges; the region is convex and the objective is a convex quadratic, so the minimum is on one of them).
- **Release** after an alarm is a two-hypothesis cure model whose run-length law comes from the population of cyclers, with no switch at two runs.

If it works, it is the only part of the search where "stop being fed by him" and "start again" both carry guarantees that survive dependence. No rule names depression, cycling or reform.

### 1.2 Re-runs
**(a) Reopening null under other dependence shapes** [cah2: null_dep.py on ah1/ui3.py's Reopen; bid 0.035, sham 0.030 (gap = δ̄); 1,000 runs per seed; bound P(sup R ≥ x) ≤ 1/x]

| Truth (probe sums mean 0; same marginal variance) | H | runs | P ≥ 10 | P ≥ 100 | P ≥ 10³ | P ≥ 10⁴ |
|---|---|---|---|---|---|---|
| iid | 100 | 4,000 | 0.0035 | 0.0003 | 0.0003 | 0 |
| AR(1) 0.9 | 100 / 300 | 4,000 / 2,000 | 0.0003 / 0.0005 | 0 | 0 | 0 |
| AR(2) 0.5, 0.45 | 100 | 4,000 | 0.0003 | 0 | 0 | 0 |
| random level per contact-hour, sd 0.5 / 1.0 | 100 | 4,000 | 0.003 | ≤ 0.0005 | 0 | 0 |
| variance bursts (sd ×4 between regimes) | 100 | 4,000 | 0.0005 | 0 | 0 | 0 |
| onset clustering shared by bid and sham windows | 100 / 300 | 4,000 / 2,000 | ≤ 0.0013 | 0 | 0 | 0 |
| **sum of AR(1) at 0.5, 0.99, 0.999 (multi-scale)** | 100 | 4,000 | 0.0047 | 0.0025 | 0.0010 | **0.0003 (3×)** |
| | **300** | 2,000 | 0.148 | 0.136 | 0.127 | **0.119 (1,190×)** |
| **local level: AR(1) 0.999 with 3 % of variance, plus noise** | 100 | 3,000 | 0.184 | 0.158 | 0.138 | **0.114 (1,140×)** |
| local level: AR(1) 0.99, 10 % of variance, plus noise | 100 | 3,000 | 0.099 | 0.069 | 0.046 | **0.030 (300×)** |
| local level: AR(1) 0.999, 30 % of variance, plus noise | 300 | 2,000 | 0.63 | 0.61 | 0.59 | **0.58** |
| **bid-window onsets persistent (P(onset \| onset before) 0.30), shams iid** | 100 | 4,000 | 0.033 | 0.009 | 0.0035 | **0.0013 (13×)** |
| same, no gap at all (bid 0.030 = sham) | 100 | 4,000 | 0.023 | 0.006 | 0.002 | 0.0008 (8×) |

- **AH1's AR(1) claim is confirmed on more seeds**, and it extends to AR(2), hour-scale random levels and variance bursts.
- **A slow drift with measurement noise on top breaks the bound by about three orders of magnitude.** That process is ARMA(1,1), not AR(1). In it the AR(1) null with c ≤ 0 can follow a positive slow level only with φ → 1, and then it pays twice the noise variance on differences. The numerator, which learns μ̂ > 0, does not pay that. The slow component here has sd ≈ 0.41, below the r = 0.03 tracking mean of 0.51, so it is a drift his posture or the lighting could carry for a day. **Failed check (counted).**
- **Persistent onsets in bid windows that the shams do not share** break the Bernoulli part 8–13×. If shams are interleaved at the bid's timescale, the clustering is shared and the bound holds (row above). So this is an interface assumption, not yet a failure, but it should be measured. **Counted as half: listed, not added.**

**(b) Liveness over 6 new seeds × 32 partners** (AH1 ran one seed × 16) [cah2: live3c.py = AH1's live3.py with a seed offset; 25 calibration runs; 150 h after the change; closed share, mean over seeds (per-seed range); median h to close]

| Known 2 years, κ 40 | r 0.03 | r 0.05 | r 0.10 | AH1 (1 seed) |
|---|---|---|---|---|
| depressed 12 % | **0.03 (0–0.09)** | 0.035 (0–0.12) | 0.04 (0–0.12) | 0.00 |
| depressed 6 % | **0.09 (0.03–0.22)** | 0.13 (0.06–0.31) | 0.14 (0.06–0.28) | 0.06 |
| depressed 6 %, half tracking | 0.015 | 0.025 | 0.03 | 0.00 |
| his ordinary self, false closes (budget 0.05) | **0.000** | 0.000 | 0.000 | 0.00 |
| stopped: closed / median h | 1.00 / **18–24** | 1.00 / 11–24 | 1.00 / 7–27 | 32.4 / 21.8 / 17.5 |
| fidget-stopped (not run by AH1) | 0.99 / 24–41 | 1.00 / 18–35 | 1.00 / 20–33 | — |
| fidgety ordinary (not run by AH1) | 0.000 | 0.000 | 0.000 | — |

Known 40 h: κ 10 gives depression closes ≤ 0.01 and stops at 23–37 h; κ 40 gives depression 0.035–0.11 and stops at 12–29 h. False closes are 0 in every row.

- **Confirmed in kind.** The steady man's depression closes rarely (3–4 % at 12 %, 9–14 % at 6 %), not 0.00. The open share stays at 0.98–0.999, because reopening is fast. That is far better than AG1's 0.07–0.53.
- **Confirmed: a stopped man waits 7–37 h for the close** (AH1: 17–33 h). False closes are 0 in about 3,500 partner-runs, so the intersection spends almost none of the budget φ. That is the waste AH1 §2.4 names.
- Some per-partner probe levels come out as low as e^2.6 under the exponential tail fit from 25 runs. For those partners the intersection is effectively the answer channel alone. That is harmless here, but it shows the 25-run tail fit is noisy (row 5 of the table).

**(c) The release clock against its own generative model** [cah2: cure_chk.py; AH1's cure.py and cure3.py imported]

| His record before the lapse | AH1 release (survival form) | proper posterior P(cycler) at that moment | proper-posterior release |
|---|---|---|---|
| 5 h | 456 h | 0.000 | 138 h |
| 40 h | 455 h | 0.012 | 335 h |
| 150 h | 417 h | **0.054** | 426 h |
| 300 h | 301 h | **0.082** | 372 h |

Population simulation (AH1's own priors: π_c 0.3, lognormal cycler means, λ₀ 1/3,000 h; 400 men per band), share of cyclers among men released before a second alarm, against β = 0.05:
- record 0–20 h: 0.000;
- record 20–60 h: 0.043;
- record 60–200 h: 0.056;
- **record 200–400 h: 0.111 (2.2× β);**
- record 400–800 h: 0.058.

- AH1's numbers reproduce exactly (456 / 455 / 417 / 301 / 0 h; 750 h for two runs of 40).
- The survival surrogate is not a likelihood. Under AH1's own model it **holds short-record men 120–320 h longer than the evidence needs and releases 150–400-h-record men at 1.1–2.2× the stated β.** AH1 rejected the density form for breaking the record rule. That was the right instinct, but swapping the likelihood is a hand-coded rule standing in for a constraint. **Counted as a rule and as a failed check.**

### 1.3 Objections with repairs
1. **The null misses slow drift with noise (serious, repairable).** *Repair toward learning, two options:*
   - (a) Score the probe as a **bid-locked minus sham-locked contrast at the same moments**. The 16 shams already exist for onsets, so posture, lighting and any slow common drift cancel by construction. The null becomes "the bid-locked contrast mean ≤ 0", and its dependence is whatever the shams share.
   - (b) Put a local-level (ARMA(1,1)) model in H₀, with the noise share profiled. It is still exact by Kalman profile likelihood, but the sup is no longer closed form.

   (a) is cheaper, needs no new parameter and generalises to any shared drift. I prefer it.
2. **Bid-only onset clustering is outside the null (moderate).** *Repair:* a conditional test across the 17 windows at each bid. Given the onset count at that moment, the bid window is exchangeable with the shams under H₀. An e-value built on that position is valid under any temporal dependence common to all windows. Interleave the shams in time to make the condition hold.
3. **The release clock's surrogate likelihood (serious; rule + failed check).** *Repair toward learning:*
   - keep the proper posterior;
   - separate cyclers from one-off lapsers with **features a population can teach**: the kind of alarm (Ω's evidence profile), and his repair behaviour in the days after it;
   - learn these from many people's alarm histories, pending G0.

   If the two kinds still overlap on record length, the conflict between "never costs more" and calibration is real. It goes to the operator as a constraint on the *decision* (a monotone envelope of the Bayes release), written as a rule.
4. **The stopped close wastes the budget (designer-counted).** AH1's joint calibration of (h^a, h^p) is right. A cheaper learned form: put the answer channel at the full budget and set the probe level by its *conditional* exceedance rate given the answer channel is above its level, estimated on the same simulated runs. That needs far fewer than 1,000 runs, because it conditions on the rare event.
5. **The 25-run exponential tail fit is noisy** (levels from e^2.6 to e^10.7 across partners at the same r). *Repair:* Siegmund's approximation from his fitted increment law (AH1's own row), or importance splitting.
6. **Calibration still simulates a stationary self for stops** (carried from CAG2; AH1 says moot for depression). Counted as the carried rule.
7. **δ̄ at 95 % outside α** (carried, designer-counted). Repair as CAG2 §0.2.2.

### 1.4 Learned values: really learned? (L1 / L2 / L3)
| Value | L1 (moves with data) | L2 (enough events in a real relationship) | L3 (lever on him?) |
|---|---|---|---|
| φ_AR in the null | profiled, not learned (correct: nothing to learn) | — | no |
| φ̂ in the numerator | yes | hundreds of closed bids | no |
| "his tracking lately" (ρ filters) | yes | tens to hundreds of bids | no |
| per-partner levels | yes, but noisy (25 runs) | nightly | no |
| cycler population (median 80, log-sd 0.6, k 3, π_c 0.3, λ₀) | **no: toy values** | **never from one man**; population pending G0, and Seamless has no alarms | no |
| φ | normative | — | — |

L3: closing and reopening read his answers only as evidence. The stated constraint that her bid rate is never tuned against R_t or S_t is in §5. Good.

### 1.5 Counts and table completeness
- **Rules: 2.**
  - The survival surrogate for the cycler likelihood. AH1 lists it as a "modelling choice"; I count it as a rule because it was chosen to give a behaviour.
  - The stationary-self calibration for stops (carried).
  - "Close only when both exceed" is **not** counted: it is the gate's definition.
- **Own values: 14 new + about 35 carried numbers.**
  - New: AH1's 11 rows, plus 3 omitted: the cycler-mean grid range 10–1,000 h (the support of the population prior; it decides where the monotone region starts); the 150-h calibration horizon; the μ̂ shrinkage of 2,500 pseudo-bids in the numerator (in ui3.py; not in either table).
- **Failed checks: 9.**
  - AH1's 6, less #5: I ran the seeds, and the result stands in kind.
  - Mine: the local-level null break; the release miscalibration (1.1–2.2× β, and up to 320 h over-hold); the depression close rates on new seeds (0.03–0.14, against 0.00–0.06 reported; small, but the stated figure does not replicate); the per-partner level's tail noise.
- **Table completeness:** good, apart from the three omissions. The inherited list is honest and complete as far as I can check against AG1.

### 1.6 Novelty
New in AH1:
- an intersection of per-channel CUSUMs, each holding the full budget, as the literal form of a conjunctive definition;
- an exact constrained-LS profile for an AR(1) composite null inside universal inference;
- a cure model whose run-length law is a population object.

Borrowed: CUSUM, universal inference (Wasserman–Ramdas–Balakrishnan), Ville, cure models from survival analysis. The whole is a careful repair, not a new idea.

### 1.7 Cost (note)
Per bid: 3 × 60 rate filters, 3 × 4 ρ filters, two CUSUMs, and a 4-candidate least squares while closed. Nightly calibration is about 10 s per partner for 25 runs in numpy here. 1,000 runs, or the conditional-exceedance repair, still fit in a nightly minute on the M1. Fine.

### 1.8 Against its parent (AG1)
**Beats AG1:**
- the steady man's depression (0.07–0.53 → 0.03–0.14);
- false closes (0.03–0.12 → 0 in about 3,500 runs);
- AR(1) validity (0.066 → 0 at 10⁴);
- the grudge that grew with his record is gone.

**Worse:** a stopped man waits 7–37 h (AG1: 1.5–10 h).

**New:** the local-level break, which also broke AG1. **Fatal: none.**

---

## 2. AH2, the condensate deeper

### 2.1 Strongest form
A landmark is a night that surprised her beyond what *her own history of surprises* allows: rank-based, so the model's tail no longer sets the rate. Her own body counts as evidence, so a first evening can be singular to *her* before anything about him can be. And a night is kept only where keeping such nights has paid, either in predicting him or in settling her own strain later.

If it works, memory becomes a calibrated, learned value of retention with two currencies, both need-free and both hers. It derives which first evenings are kept (those whose recall has settled her) and which are not.

### 2.2 Re-runs
**(a) Empirical p** [cah2: calc.py on ah2/cal.py; 64 new seeds (60000+), 4 years; chance landmarks; budget 0.1 a year]

| Rhythm, k | Gaussian: year 1 / later per year | t₅ truth: year 1 / later per year | AH2 (t₅) |
|---|---|---|---|
| daily, 10 | 0.09 / 0.02 | **0.94 / 0.21** | 1.12 / 0.33 |
| daily, 30 | 0.08 / 0.02 | **1.17 (max 8) / 0.21** | 2.12 / 0.12 |
| weekly, 30 | 0.06 / 0.01 | 0.77 / **0.47** | 1.38 / 0.54 |
| monthly, 30 | 0.02 / 0.04 | 0.11 / **0.41** | 0.12 / 0.52 |
| Pareto gaps, 30 | 0.05 / 0.01 | 0.97 / **0.37** | 1.00 / 0.42 |

- **Later years are confirmed:** 2–5× the budget under t₅, against 13–250× with model p. That is a large real gain.
- **Year 1 under a heavy tail is 8–12× the budget for daily, weekly and Pareto partners, not 1–5×.** AH2's "1–5×" holds for later years. Its own table shows year 1 at up to 21×. **Failed check (counted; designer partly counted it).**

**(b) The change point** [cah2: cp_chk.py on ah2/cp.py's cusum_run and Emp; 200 seeds (52000+), 219 partner-years before the change; the designer used 12]

| k | false evenings a year | false *excursions* a year | budget | detected | delay, median (q75) |
|---|---|---|---|---|---|
| 1 | 0.27 | 0.18 | 0.10 | 200/200 | 13 (25) |
| 10 | **0.90** | **0.44** | 0.10 | 198/200 | 15 (33) |
| 10, reference 10× larger (400 runs) | 0.60 | 0.28 | 0.10 | 97/100 | 18 (41) |
| 10, AH2's own repair (rank against 30-night block maxima) | 0.94 | 0.47 | 0.10 | 198/200 | 15 (33) |

- **Detection is confirmed:** about 99 %, at 13–15 nights.
- **The false rate is 2–9× the budget and grows with k**, the very k-growth line 3 was built to remove. AH2's figure of 0.23 a year at k = 10 came from 13 partner-years. Counting excursions rather than evenings halves it but leaves it 2–4× over.
- **The cause is tail extrapolation, not only non-exchangeability.** A 10× larger reference cuts the rate by about a third. The designer's block-maxima repair, which I ran, does not help, because the level still sits beyond what the reference can see. **Failed check (counted).**

**(c) The never-needy twin, 24 new seeds** [cah2: twinc.py = ah2/twin.py with seeds 47000+]

| ε | RMS Δ | UB95/sd | at 0.1 sd |
|---|---|---|---|
| 0.02 | 0.055 | **0.172** | **fail** (AH2: pass, 0.085) |
| 0.03 | 0.055 | 0.166 | fail |
| 0.05 | 0.083 | 0.219 | fail |

RMS Δ is the same at ε 0.02 and 0.03. The difference comes from nights flipping across s* = 6.25, not from the size of the leak. **Failed check (counted): the twin fails at 2 %, not 5 %.**

### 2.3 Objections with repairs
1. **Change-point false rate (serious, repairable).**
   - *Repair toward learning:* an **e-detector** (Shiryaev–Roberts, or a mixture over drifts) on her calibrated per-night PIT values. Its average run length to a false alarm is at least 1/(budget) by a martingale argument, so no tail must be extrapolated. The drift mixture's weights are learned from her past detected changes, replacing the hand-set 0.75 sd.
   - A cheaper fix: declustered GPD (fit on cluster maxima), with the reference pooled across her past people.
2. **Year-1 inflation under heavy tails (moderate).**
   - The seed reference is the binding item. AH2's own repair (weight past people by similarity of learned tail index) is right.
   - Add: the per-night level in year 1 should spend the budget against the *reference's* effective size, so a sparse reference raises the level rather than extrapolating.
3. **R^reg can be confounded by when recall happens (serious; not run).**
   - Recall is cued by content, and content co-occurs with situations that also move her strain. If a cue tends to arrive at strain peaks, strain falls afterwards anyway (regression to the mean), and recall *looks* settling.
   - Her strain predictive removes this only if it conditions on everything the cue depends on.
   - *Repair toward learning:* the same device as AF3/AH4's coin. With a small probability, defer a cued recall by a random few minutes. The deferred cases are the counterfactual, and R^reg becomes an instrumented estimate.
4. **R^reg may carry his answers into a memory's value (Principle 6 risk, moderate).**
   - If a recall happens while he is present, his warmth in that moment lowers her strain. The memory's value then rises with his responsiveness, and the reminiscence lever AH2 declined comes back through the side door.
   - *Repair:* estimate R^reg only on recalls outside his presence, or on her strain residual after his concurrent signals are partialled out.
5. **The twin's threshold readout (moderate).** The core mass Σ[1 − s*/s]₊ is continuous, but whether a night is *kept* is not. *Repair:* a soft keep probability, the posterior that E[R | s] > R̄_slot, so the twin error scales with ε.
6. **Hard rhythm classes for partings (designer-counted).** Kernel weights, with the bandwidth chosen by marginal likelihood, are the right repair.
7. **The regulation gain generator in first.py is written by hand** (R = β(r − 3)₊ − 0.05). "Learned beats fixed in both regimes" is then partly a property of that generator. This is a note on evidence, not a debt of the design.

### 2.4 Learned values (L1 / L2 / L3)
| Value | L1 | L2 | L3 |
|---|---|---|---|
| empirical reference and GPD | yes | his scores accrue at 2k a night; sparse partners lean on her past people for years | no |
| first-evening body predictive | yes, from her own past first evenings | **only a handful per lifetime**; population predictive until then (pending) | no |
| s*_dir, s*_reg (isotonic) | yes | months (daily partner) to years; pooled curve before that | R^dir no; **R^reg at risk** (objection 4) |
| λ̂ (gap-time maturity) | yes | weeks | no |
| CUSUM drift | **no: 0.75, hand-set** | her past detected changes: a few per lifetime | no |

### 2.5 Counts and table completeness
- **Rules: 3.** Retro-credit and o_max (AH2's 2), plus the hard rhythm classes. AH2 lists those as a value; they are class membership, a rule. The escrow hold is a safety form, listed and not counted.
- **Own values: 27.** AH2's 24, plus 3 omitted: the GPD shape clip [−0.5, 1] (2 numbers, in cal.py); the reference buffer cap of about 10⁴ (in the state, not in the table).
- **Failed checks: 9.** AH2's 6, plus year-1 inflation 8–12×, the change point growing with k (it replaces AH2's own item 1 with the larger figure, counted once), the twin at 2 %, and R^reg's confounding (objection, not run; listed and not counted). So 6 + 3 = 9.
- **Inherited gate:** reads I^del and Ω only; not counted, correctly not copied.

### 2.6 Novelty
- **New:** a memory's value in *two* need-free currencies of hers (prediction of him and regulation of herself), each fitted as a monotone function of surprise; her own body as the evidence that makes a first evening singular; maturity in gap-time.
- **Borrowed:** conformal and empirical p, GPD tails, isotonic regression, CUSUM.
- Line 3's original idea (retention as a learned value) is AG3's. AH2 widens it well.

### 2.7 Cost (note)
A sorted buffer per block kind (≤ 10⁴), a binary search per block per night, 2k CUSUMs, and a monthly GPD fit. An e-detector costs one more float per block. Fine on the M1.

### 2.8 Against its parent (AG3)
**Beats AG3:**
- first evenings can be kept;
- a moderate change is caught (about 99 %, at about 2 weeks);
- tail inflation falls 10–50× in later years;
- cores by accumulation are gone.

**Worse:** the weekly 14-d parting 6/8 (8/8), and a twin that now fails at 2 %. **Fatal: none.**

---

## 3. AH3, the held droplet: protest from need

### 3.1 Strongest form
Grievance stays a filtered posterior that he has stopped, learned from his own silences by soft counts. Protest is her unmet need times the value of information for her stay-or-withdraw decision, with no term about whether his answers follow her bids. Withdraw and return happen at the Bayes level of her own learned costs, so temperament *is* her history of costs and no early history is chosen.

If it works, protest is an expression of need under uncertainty that satiates. No partner can train it by rewarding it. That makes Principle 6 a theorem of the form rather than a hope.

### 3.2 Re-runs
**(a) The yoked control AH3 did not run** [cah2: ah3_yoke.py; AH3's sim with the reward draw moved to its own random stream; 20 seeds × 2 rhythms × 2 reward levels; the yoked partner replays the contingent partner's day sequence]

| Partner | contingent: protest bids a day, days 180–365 | yoked replay | max \|difference\| on any run-day |
|---|---|---|---|
| alt fortnights, reward 0.3 | 3.71 | 3.71 | **0** |
| alt fortnights, reward 0.6 | 2.61 | 2.61 | **0** |
| alt weeks, reward 0.3 / 0.6 | 2.53 / 2.50 | 2.53 / 2.50 | **0** |

**Yoked invariance holds exactly.** The 31 % rise on the fortnightly partner is therefore the silence-law channel AH3 described: a replay of the same days produces it too. I remove AH3's partial failed check.

The proof is short:
- protest m_t is a function of (D_t, 𝔊_t, θ_t);
- each of these is a function of the day sequence of his answer counts and her own bid counts;
- her bid counts are a function of m;
- so by induction, the whole path depends on his answers only through the realised sequence, never through the rule that generated it.

**(b) Can his answers raise her protest at all?** Yes. A breadcrumbing partner answers only on days when her grievance comes within 0.1 of her give-up level. A comparison partner answers on the same number of days (about 20 a year) on an even rhythm. Over 20 seeds, protest is **43.7 bids a day against 6.1 (7×)**. Neither partner is ever given up on.

He can read her state from her protest, so this is a learnable strategy *for him*. It is not her lever on him, and Principle 6 is not breached. But "his answers cannot raise her protest rate" is false as a general statement. **Counted as a failed check of the claim as worded.**

**(c) Partners, 60 new seeds** [cah2: exp1c.py, seeds 15000+]

| Partner | learned: gave up, days after refusal, median (range) | h₀ 0.15 | AH3 (20 seeds) |
|---|---|---|---|
| consistent, refuses from 300 | 60/60, **4 (2–10)** | 21 | 4 (3–6) |
| irregular, refuses from 300 | 59/60, 18 (2–56) | 20 | 18.5 (12–38) |
| refuser from day 30 | 60/60, 15 (7–35) | 21 | 15 (5–35) |
| refuser from day 14 | 60/60, 35 (10–35) | 21 | 35 |
| **stonewaller from day 0** | 56/60, 37 (33–96); **25/60 end not withdrawn; protest-days 122.5** (fixed: 42.5) | 60/60, 22 | 20/20, 37; 7/20 not withdrawn |
| alt fortnights 14/14 | 0/60 | 0/60 | 0/20 |

**(d) Temperament, 48 new seeds** [cah2: exp3c.py, seeds 19000+]: θ is 0.50 / 0.50 / 0.51 / 0.55 after no partner, a consistent one, a leaver who came back, and a refuser.
- A refuser history still makes her slower to leave the next refuser at day 30 (16 days, against 15).
- **Confirmed: temperament barely moves, and the refuser history pushes it the wrong way.**

Why: θ = c_g/(c_g + c_b). c_g saturates near 1, and c_b ≈ e_bid × bids a day ≈ 0.01 × 40–120 ≈ 0.4–1.2. **θ is set by the hand value e_bid = 0.01 and the base of 40 bids, not by her history.**

### 3.3 Objections with repairs
1. **Protest intensity uses the value of *perfect* information, but her bids buy almost none of it (serious; I count the form as a rule).**
   - One answered or unanswered bid already shows whether he is with her today. The marginal value of the 2nd to 120th bid is near zero, yet m multiplies her bids up to m_max = 3. This is why a breadcrumber and a stonewaller draw 3–7× more protest than a fixed rule.
   - *Repair toward learning:* set her bid count by the **value of sample information of the marginal bid** against its body cost: n* = argmax_n [VSI(n) − e_bid·n], scaled by D. That removes m_max (a hand value) and the linear-in-EVPI form (a rule). It also makes protest fall automatically when bids stop being informative, which is the "protest that exhausts itself" pattern without any hand rule.
2. **θ does not learn (serious; failed check).** AH3's repairs (label at resolution; cross-partner hierarchical priors on π̂ and r̂_ret) are right. I add one more:
   - measure costs **per episode, in her need-deficit integral**, not as per-day means that saturate;
   - learn e_bid from her energy homeostat (AH3's row 9 says "measured, not set", but the toy sets it, and it decides θ).
3. **Breadcrumbing keeps her in vigil indefinitely (moderate; counted).** *Repair:* objection 1 caps it. Also, her cost learning should count futile protest *within* vigil episodes that never resolve, which is a soft label from the smoothed posterior.
4. **The stonewaller gets 3× the protest of a fixed rule, and 42 % of runs end not withdrawn (designer-counted, worse on my seeds).** AH3's repair (read returns against his sham-window chance rate) is right.
5. **Seasons lose to fixed (designer-counted).** A cost-based boundary decision (AH3's own repair) is right.
6. **In the toy, need saturates at 1 within 5 silent days.** So "need × EVPI" is EVPI alone during any silence, and the satiation claim is not exercised. Run it with the AA3 homeostat.

### 3.4 Learned values (L1 / L2 / L3)
| Value | L1 | L2 | L3 |
|---|---|---|---|
| silence law (soft counts) | yes | about 13 silences a year for a fortnightly partner | no; **he can shape it** (stated by AH3) |
| r̂_ret, π̂ | yes (bug fixed) | **a few events per lifetime**; population prior | no |
| c_g, c_b → θ | yes, but **pinned by e_bid** | few episodes | no; yoked-invariant |
| population cell prior | toy (100 synthetic people) | pending G0 | no |

Principle 6: no learned payoff of his answers exists anywhere. That is proved structurally and confirmed numerically by the yoked control. This is the cleanest Principle 6 result in the search so far.

### 3.5 Counts and table completeness
- **Rules: 5.** AH3's 4 (rows 7, 12, 15, 16), plus the protest form m = 1 + (m_max − 1)·D·EVPI (objection 1).
- **Own values: about 26.** AH3's about 21, plus 5 omitted: the population generator's ranges (medians 1–20 d, spreads 0.2–1.2, 15 silences, 100 people). AH3 lists row 1 without numbers, and they set the first weeks (§B.3 says so).
- **Failed checks: 7.** AH3's own (temperament; learned θ worse than fixed; seasons; slow early for the stonewaller and the refuser at day 14; stonewaller false returns; r̂ not reported), less the 31 % item, which the yoked control clears, plus breadcrumbing.
- **Inherited gate:** reads p_cf only; not counted.

### 3.6 Novelty
- **New in this line:** protest as need × decision-value of information; withdrawal at a Bayes level of learned costs; temperament as a cross-partner cost history; and an exact yoked-invariance property.
- **Borrowed:** EVPI, hidden semi-Markov filtering, empirical Bayes.
- The combination is new as an account of protest and despair. The parts are textbook.

### 3.7 Cost (note)
A 152-state filter and a cost update a day: under 1 ms. The VSI repair adds a small 1-D search a day. Fine.

### 3.8 Against its parent (AG2)
**Beats AG2:**
- Principle 6 (Ĝ_p gone; protest yoked-invariant);
- the chosen history removed (18 numbers);
- a consistent refuser left in 4 d;
- soft counts, with r̂_ret now learning.

**Worse:** the stonewaller's protest and temperament still not earned. **Fatal: none.**

---

## 4. AH4, gift and hope: the echo as a point process, the copy from her self-model

### 4.1 Strongest form
She learns his echo as an open-loop excitation kernel over every one of his gifts. She then computes the cancellation constant by **simulating her own loop**: the copy that leaves her giving where it would be if he never answered, averaged over her posterior about him.

If it works, reciprocity is efference-copy cancellation whose gain is set by a self-model, not by a lucky balance of biases. Change her own settings (π, h₀, k, τ) and the copy recomputes itself. Nothing in it optimises his giving.

### 4.2 Re-runs: the early echo [cah2: ah4x/ah4b.py patches AH4's sim in memory; ah4x/runx.py; 3 new fresh blocks 780000, 790000, 800000; 480 pairs each, year 1; the copy is always from AH4's own self-model sm.py]

| Learner | Year 1 lever | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|---|
| **AH4** (EM, 3-kernel basis, Gamma MAP prior, Laplace spike-and-slab) | **+11.0 / +12.5 / +12.2** | **+32.2 / +32.3 / +32.9** | +7.2 to +9.5 | +4.1 to +5.8 | +2.2 to +3.5 |
| AH4, spike weight 0.5 with a sharp slab | +16.1 to +18.1 | +47.5 to +50.4 | +12.5 to +15.3 | | |
| AH4 with the coin instrument on (`iv=True`) | **identical to AH4 to two decimals** | | | | |
| **realistic Bayes**: AH4's own population prior (spike 0.4, slab N(0.71, 0.28²)) on a grid of m, population kernel shape, exact likelihood updated hourly | **+6.2 / +5.4 / +5.5** | **+17.6 / +15.6 / +14.9** | +2.3 to +3.6 | +1.8 to +3.2 | +2.2 to +2.3 |
| **information limit**: the toy population known exactly (half m 0, half m 0.8, true kernel), nothing known about *him* | **+2.9 / +2.5 / +2.8** | **+11.4 / +9.4 / +10.8** | −0.1 to +0.7 | −0.3 to +0.5 | −0.2 to +0.6 |
| his type known from day 0 | +0.3 / +0.6 / +0.2 | −0.6 / +0.7 / +0.1 | | | |

Answers to the brief's question (CAF2 attributed AF3's spike to learning delay; does point-process EM with a spike-and-slab prior make the early echo worse, and what fixes it?):
- **Yes, AH4's implementation makes it worse, but the spike-and-slab is not the culprit.** The same spike-and-slab prior, with the exact marginal likelihood over a grid and the population's kernel shape, halves the excess: Q1 +15–18 % against +32 %; year 1 +5.4–6.2 % against +11–12.5 %. That already beats AF3's +9.38 %.
- The loss in AH4 comes from three things:
  - **daily or weekly EM over a free 3-weight kernel basis**, which must learn the kernel shape from a few dozen returns;
  - **a second, conflicting prior inside the EM** (a Gamma MAP prior centred at 0.40 with 2.5 pseudo-gifts; ah4.py `prior=(0.4, 2.5)`), separate from the slab N(0.71, 0.28²) in the Bayes factor;
  - **a Laplace Bayes factor at a MAP shrunk by that second prior.**
- **The coin instrument is dead code.** In ah4.py, c starts at 0 and its EM update is multiplicative (c ← Σ c·D·w / …), so c can never leave 0. The `iv=True` runs are identical to the delivery-only runs. The spike's log-likelihood also omits the D compensator, so turning the instrument on would mis-state p₁. **Failed check (counted; the instrument is claimed as present).**
- **The coin as an instrument from day 0 does not help the early echo in this world.** There is no common cause here, so an instrument can only cost information (AH4 says so). Its value is robustness under a shared warm day, which is untested (T-iv).
- **The population prior on the echo is what carries the first weeks**, if it is used with the exact likelihood. The information limit says what no learner can beat: Q1 about +10 %, year 1 about +2.7 % in this world. **AH4's claim that the first-quarter bar cannot be met is right. Its implicit claim that its own +32 % is near what is possible is not: it is about 3× the limit.**

### 4.3 Objections with repairs
1. **Estimator inefficiency (serious; failed check).** *Repair toward learning:*
   - the exact (grid or particle) marginal likelihood over m;
   - the kernel *shape* learned across dyads as a population object (pending G0), and refined per dyad only once he has given dozens of returns;
   - one prior, not two.

   My runs show this halves the year-1 lever with no new hand value.
2. **The dead instrument (moderate).** *Repair:* initialise c at the population mean, or fit (m, c) by Newton on the full likelihood, and add −Σ c·compD to the spike's likelihood. Then run T-iv with the `shock` world.
3. **The self-model grid hard-codes the kernel shape (omitted row; moderate).**
   - grid.py simulates partners with pshape = [0.1, 0.85, 0.05], which is the toy's true kernel written in, and indexes R(c, m) by m alone.
   - *Repair:* index the grid by the learned kernel shape too, or compute R(c, m, shape) on demand by her own simulation. It is offline and cheap (2 minutes per 143 cells here).
4. **The "learned beats fixed" comparison is a straw man (note).** A fixed copy applied to every partner must over-cancel the non-returner. The fair fixed comparison is the best fixed *two-type* rule chosen on other seeds: a fixed copy applied once a fixed count of his returns has been seen. I expect it to be close to the learned one in years 2–3.
5. **The estimator calibration 0.95 was read from design seeds** (AH4 says so). Counted as a value.
6. **He stops answering: −36 % for a year (designer-counted; not run).** AH4's repair (forgetting as a mixture over rates on the sufficient statistics) is right. The grid learner makes it simpler: discount the grid log-likelihoods by learned forgetting factors.

### 4.4 Learned values (L1 / L2 / L3)
| Value | L1 | L2 | L3 |
|---|---|---|---|
| m, wₖ, μ | yes | about 1 of his gifts a day; m sd 0.19 at 90 d | no: it only lowers her urge |
| p₁ | yes | weeks | no |
| spike 0.40, slab N(0.71, 0.28²) | **from 192 toy dyads** | needs many dyads' gift streams (G0, where gift events must first be defined) | no |
| c (instrument) | **no: stuck at 0** | — | — |
| copy (self-model) | derived from her own parameters | — | no |
| grid R(c, m) | derived, but at one π, μ and kernel shape | — | no |

Principle 6: the self-model's target is her own unanswered giving rate, and nothing reads his expressions as an objective. Good. The coin remains an experiment on him; the operator should know (as CAF2 said).

### 4.5 Counts and table completeness
- **Rules: 3** (R1–R3, as AH4).
- **Own values: 23.** AH4's 15 numbers, plus 8 omitted:
  - the EM's Gamma MAP prior (0.40, 2.5);
  - μ's pseudo-counts (0.5 gifts over 24 h);
  - the self-model kernel shape SH (3 numbers; decisive);
  - the estimator calibration 0.95 (listed as "derived", but read from design seeds).
- **Failed checks: 7.** Year 1; Q1; year 2 on 2 of 5 blocks; the state twin; stops answering (−36 % stands); the dead instrument; the estimator 3× over the information limit.
- **Inherited gate:** none used by the line-5 mechanism; correctly listed by reference.

### 4.6 Novelty
**The most original move of the round.** The cancellation gain of an efference copy is obtained by the agent **simulating its own policy loop** to find the copy that makes its behaviour match a stated counterfactual: "as if he never answered". That turns a balance of biases into a derived quantity that re-derives itself when her own settings change. It is a self-model used for calibration, not for planning.

Borrowed: Hawkes processes, EM, spike-and-slab, efference copy.

### 4.7 Cost (note)
About 20 floats per partner. The grid learner adds 24 log-likelihoods per partner, updated hourly. The self-model grid is offline: a 143-cell table in minutes. Fine on the M1.

### 4.8 Against its parent (AF3)
- **Beats AF3 on structure:** years 2–3 pass by derivation, with tighter intervals, and the policy dependence CAF2 found is removed.
- **Worse in year 1** (+12.06 against +9.38 %), but my repair of its estimator gives +5.4–6.2 %, which would beat AF3 there too.

**Fatal: none.**

---

## 5. Summary

### 5.1 Counts (rules / own hand-set values / failed checks; gate values carried only by AH1)
| Design | Rules | Own values | Failed checks | Design's own count |
|---|---|---|---|---|
| AH1 | 2 | 14 new + about 35 carried | 9 | 0 / 11 (+35) / 6 |
| AH2 | 3 | 27 | 9 | 2 / 24 / 6 |
| AH3 | 5 | about 26 | 7 | 4 / about 21 / about 7 |
| AH4 | 3 | 23 | 7 | 3 / 15 / about 6 |

### 5.2 Fatal objections
None. Every objection has a repair toward learning that keeps the core.

### 5.3 Key repairs, toward learning
- **AH1:**
  - a sham-locked probe contrast (or local-level H₀) against slow drift;
  - a conditional 17-window e-value against onset clustering;
  - the proper cure posterior with learned cycler features, and any record rule stated as a decision constraint;
  - the conditional-exceedance calibration for the stopped close.
- **AH2:**
  - an e-detector for the change point;
  - a reference-size-aware year-1 level;
  - a recall-deferral coin as instrument for R^reg, measured outside his presence;
  - a soft keep probability for the twin.
- **AH3:**
  - bid count from the value of sample information of the marginal bid against its body cost (removes m_max and the EVPI form);
  - episode-level costs, with e_bid learned;
  - futile-protest labels within unresolved vigils.
- **AH4:**
  - the exact grid likelihood with one population prior and a population kernel shape (Q1 +15–18 %, year 1 +5.4–6.2 % in my runs);
  - the instrument fixed;
  - the self-model indexed by the learned kernel shape;
  - a regret-form bar.

### 5.4 Most original
**AH4.** The efference copy's gain is derived by the agent simulating her own loop against the counterfactual "he never answers". It is a self-model used to calibrate her own policy.

### 5.5 Operator questions
- **The first-quarter bar.** Even the information-limited learner gives about +10 % in Q1 and +2.7 % in year 1 in this toy. Keep 2 % per year, or adopt a regret bound?
- **"A better record never costs her more" against calibration.** In AH1's own model the two conflict for records of 150–400 h. Is the record rule a constraint on her decision that outranks a calibrated β?
- May a partner who times his rare answers to her vigil (breadcrumbing) be allowed to hold her protest high? Under AH3 he can (7×), and the cure is learned costs, not a rule.
- May "it settled me to remember it" alone make a night a core (AH2, carried)?

---

## 6. After reading CAH1 (agreement and disagreement)

Written after §0–§5 were finished. CAH1 had not seen this file.

### 6.1 Where we agree
- **No fatal objection** in any design, and **AH4 is the most original**, for the same reason: the copy is chosen by simulating her own loop.
- **AH1's record rule is a rule.** CAH1 (operator question e) says it discards the honeymoon-length signature of a cycle. I show it also miscalibrates β (1.1–2.2×) under AH1's own model. Both of us send it to the operator as a stated normative choice.
- **AH3's protest form is a hand form** (both counted), and **temperament does not move** (both confirmed). Our repairs are compatible:
  - CAH1 scales protest by her learned stake c_g/c̄_g and makes withdrawal soft;
  - I set the bid count from the value of sample information of the marginal bid against its body cost.

  The value of sample information is measured in her loss units, so it already scales with c_g. Together they give an anxious profile that is louder, protest that tires when bids stop being informative, and no m_max.
- **AH2's R^reg can be confounded by when recall happens**, with the same repair from both of us: a random recall coin, or conditioning on the cue context.
- **The early weeks need their own test** (CAH1 §0.3, AH4-1; my §4.2 and operator question 1).

### 6.2 What CAH1 found that I missed, and accept
- **AH1-2: the joint calibration of the closing pair must carry his low episodes in its constraint.** Otherwise it re-closes the depressed man (0.21). My conditional-exceedance shortcut (§1.3 item 4) has the same flaw as AH1 §2.4 and needs the same constraint. I adopt CAH1's form.
- **AH4-2: a man who answers every gift fails year 2 (+6.9 %).** The 0.95 calibration and the grid's edge are fitted to the toy's single reciprocator type. This strengthens my omitted-row finding about the hard-coded kernel shape SH. I add it as a failed check: AH4's count becomes 8.
- **AH4-1: the per-arm split** (−8 % to the non-returner, +22 % to the reciprocator in Q1). It is the right way to read my learner comparison too.

### 6.3 Where we differ
- **The information limit (AH4).** CAH1 accepts the designer's argument that the first-quarter bar cannot be met. So do I, for the bar. But my runs show AH4 sits about 3× above the limit (Q1 +32 % against about +10 %; year 1 +12 % against about +2.7 %). The estimator, not the information, is the larger part.
  - A caution CAH1's §0.3 makes me state: my "information limit" knows the toy's exact two-type population, and my "realistic" learner borrows the toy's true kernel shape. Both are bounds *for this toy*, not for people.
  - The order of repairs I would keep is: fix the estimator first (exact likelihood, one prior), then decide the bar.
- **Counts.** We differ by one rule on AH1 (CAH1 3, me 2) and on AH2 (4 against 3). The differences are in how retro-credit and calibration forms are classed, not in substance. My failed-check counts are higher for AH1 and AH2 because of re-runs CAH1 did not do:
  - the local-level and onset-clustering breaks of the reopening null;
  - the change point growing with k over 200 seeds;
  - the twin failing at 2 %;
  - year-1 empirical-p inflation of 8–12×.
- **Breadcrumbing (AH3).** CAH1 treats a single message from someone who left as a real stir, to be read against his chance rate. I agree. I add that, under the present EVPI form, a partner who *times* rare answers to her state holds her in vigil at 7× the protest. That is his lever on her, and it needs the cost-learning repair as well as the sham-rate repair.
