# AF1. The prior gate repaired: his own spread, a reopening that stays valid, and a fit ready to run

Designer AF1, round AF, 2026-12-02. Parent: AE1 (candidates/is-v2-round-AE/AE1-prior-gate.md). Answers CAE1 §0.1, AE1-1 to AE1-5 and CAE2 §0.1, §0.3, the reopening section, AE1-1 to AE1-6. Binding: round-AF 00-brief.md and the operator's rule of 2026-12-02.

Figures tagged **[af1]** come from /tmp/claude-0/af1/:
- ui.py: the universal-inference reopening, its null check and its power;
- live.py: a new liveness toy in which his answer rate varies from day to day (g_d ~ Beta(m κ, (1 − m) κ)); it compares an AE1 replica (population κ, 5 % floor quantile, CUSUM against the floor, AND with the probe CUSUM) with AF1;
- sge.py, clk.py: AE1's sge.py with one added clock (`hazard1`) and the cycling, honeymoon, fortnight and bad-month cases.

One step is one scored bid, 30 bids per contact-hour, one wall day = 2 contact-h. The streams are toys and say nothing about people. **The AE1 replica in live.py is not AE1's code.** It has no forgetting average and uses κ_pop = 80, the strangers' value CAE1 names. Its rows are a fair comparison inside live.py only, and are worse for the depressed partner than AE1's own reported rows.

---

## 0. What changes against AE1

| Item | AE1 | AF1 | Answers |
|---|---|---|---|
| Day-to-day spread κ | population value only | **his own posterior** on a grid {5, …, 320}. The population value is only a log-normal hyperprior (sd 1 in ln κ), and it is overridden by his day counts. | CAE1 AE1-1, §0.1 |
| Closing statistic | CUSUM of chance against a floor (5 % quantile) AND a probe CUSUM | **one mixture CUSUM**: "chance rate and no tracking" against "his own predictive day-rate distribution × residual tracking ρ ∈ {0, ¼, ½, 1}". There is no floor and no quantile. | CAE2 AE1-1 (quantile), AE1-4 (AND) |
| Which days teach him | classified by the population model | his own model, with chance pinned by his sham-window rate p̂_cf | CAE1 AE1-2, CAE2 AE1-2 |
| Reopening | likelihood ratio with frozen plug-ins (fails: 6–475 × α) | **universal inference**: a predictable alternative over the supremum of the composite null, over bids, sham windows and probes. Valid with any thresholds learned from the same data (§2). | CAE2 reopening |
| Release clock | P(alarm within E_h) < β | **one contact-hour at a time** while P(alarm within the next contact-hour) < β | CAE1 AE1-3 (the cliff) |
| Seamless prior | hand-typed stand-in | still a stand-in, now with a **fit specification ready to run** (§4) and every value marked *pending* | CAE2 §0.1 |

Everything else stands as AE1 wrote it: Γ, C, D, Ω, escrow, the cap, strict and lenient modes, and her own level.

## 1. His own spread, learned

**Model.** On day d his genuine answer probability is g_d ~ Beta(m κ, (1 − m) κ). Her observed answer rate is g_d + p̂_cf(1 − g_d). The joint posterior over (m, κ) lives on a 60 × 7 grid:
- prior Beta(a, b) on m and log-normal(ln κ_pop, 1) on κ, both **pending G0**;
- one beta-binomial likelihood term per completed open day;
- chance pinned by his own sham windows (Beta(1, 29) + sham counts).

His predictive day-rate distribution w(g) is the posterior mixture of Beta(m κ, (1 − m) κ). It is used as the alternative in closing. Nothing in it is a quantile or a floor.

**How fast his data override the population** [af1, κ_pop = 80, 60 bids a day, 2 seeds × 100]:

| His true κ | Posterior mean of κ after 20 days (40 contact-h) | after 730 days |
|---|---|---|
| 10 (a variable man) | **19** | **10** |
| 40 | 77 | **41** |

- A man much more variable than strangers is recognised within three weeks: 80 → 19.
- A man near the population value is barely distinguished in three weeks (77), but is recovered after two years.
- κ is identified only through overdispersion beyond the binomial noise of 60 bids. At 60 bids a day that noise is close to a κ-40 man's real spread, so his data move κ slowly. More scored bids per day would speed it up.

**Closing.** For each excursion since the last reset, S = [L(chance) + L(probes | ρ = 0)] − ln Σ_g w(g) e^{L_g} − ln Σ_ρ ¼ e^{L_ρ}.
- Reset when S < 0. Close when S > ln 10³, the same test level as AE1.
- Because ρ = 0 is inside the alive mixture, probes can only prove him alive. They never prove him gone. This replaces the AND with one likelihood.

## 2. Reopening that stays valid when thresholds are learned from the same data

**Data after closure:** the bid-window answer a_t, the sham-window onset s_t (one sham window per bid, matched for her salience), and the probe sum x_t.

**Composite null H₀ (he is not answering her):** P(a) = p_a ≤ p_s = P(s) for some unknown p_s, and probe mean μ ≤ 0.

**E-process.** R_t = N_t / D_t.
- N_t = Π_{i ≤ t} q_{i−1}(a_i, s_i, x_i). Each q_{i−1} is any density built from data before i. It may use his learned floor, p̂_cf, m̂, r̂ from before the closure, or anything learned since, as long as it is predictable. In ui.py: p̂_a = max(predictable Beta estimate of a, p̂_s); p̂_s is the predictable sham estimate; μ̂ is a shrunk nonnegative running mean.
- D_t = sup over H₀ of the likelihood of all post-closure data (the constrained MLE: pooled rate if p̂_a > p̂_s, separate rates otherwise; μ̂ = min(x̄, 0)).

**Bound.** Fix any true null (p_a, p_s, μ) ∈ H₀ and let L_t be its likelihood. Then:
- D_t ≥ L_t, so R_t ≤ M_t := N_t / L_t.
- E[q_{i−1}(Z_i)/p(Z_i) | F_{i−1}] = ∫ q_{i−1} = 1, so M_t is a nonnegative martingale with M_0 = 1.
- By Ville's inequality, P(∃t: R_t ≥ 1/α) ≤ P(∃t: M_t ≥ 1/α) ≤ α.

The closure time τ is a stopping time and the e-process starts fresh at τ, so the bound holds conditionally on F_τ. Over reopenings k = 1, 2, … with α_k = α·6/(π²k²), the total is ≤ α.

**The learned thresholds enter only N_t.** A wrong learned value costs power, never validity. This is the property AE1's frozen plug-in lacked: there p̂_cf sat in the denominator, and a man whose true chance was above it was a positive-drift walk.

**Check [af1 ui.py; 200 contact-h after closure; 20,000 runs per row].** Bound: P(sup R ≥ x) ≤ 1/x.

| True chance (both windows) | Alternative's pseudo-counts | P(sup ≥ 10) | P(sup ≥ 100) | P(sup ≥ 1,000) |
|---|---|---|---|---|
| 0.03 | weak (1:9) | 0.013 | 0.0008 | 0.0001 |
| 0.03 | learned before closure (floor 0.10, p̂_cf 0.03) | 0.017 | 0.0006 | 0.0001 |
| 0.06 (fidget) | weak | 0.018 | 0.0016 | 0.0003 |
| **0.06 (fidget)** | **learned before closure, p̂_cf wrong (0.03)** | 0.036 | 0.0039 | 0.0003 |
| bound | | 0.100 | 0.010 | 0.001 |

- Every row is under the bound, including the case that broke AE1.
- Under the same fidget null, AE1's frozen test (p₁ = 0.10, p̂_cf = 0.03) passes its first reopening threshold, ln(1/6.1·10⁻⁵), in **79 %** of runs. With p₁ = 0.06, it passes in 100 %.
- The fidget is handled by the test itself; no sham-bid patch is needed. The sham windows are data of the test, not a patch.
- **Limits.** Validity needs the sham windows to have the same chance rate as bid windows under H₀ (salience-matched shams). That is an assumption about the interface. It is checkable from his data (§4.5) and is stated as one. 10⁻⁴ itself cannot be checked by Monte Carlo; the proof covers it.

**Power: reopening after closure (first reopening at α₁ = 6.1·10⁻⁵; 400 runs).** Median h (q90).

| He is | r 0.03 | r 0.05 | r 0.10 |
|---|---|---|---|
| depressed 12 %, no tracking | 9.5 (14.7) | 9.5 (14.7) | 9.5 (14.7) |
| depressed 6 %, no tracking | 29.0 (46.2) | 29.0 (46.2) | 29.0 (46.2) |
| depressed 12 %, half tracking | 8.5 (13.2) | 7.1 (11.2) | 4.4 (6.6) |
| depressed 6 %, half tracking | 20.8 (33.6) | 14.1 (22.5) | 6.0 (9.3) |
| back to normal | 2.9 (4.4) | 2.5 (3.6) | 1.6 (2.2) |

This is the cost of validity. A depressed man without tracking takes 10–29 h to reopen, because a composite null has to be beaten by the counts alone. Residual tracking shortens it in proportion to r.

## 3. Re-runs

### 3.1 Liveness, partners who change [af1 live.py; 150 h after the change; 2 seeds × 100; r estimated with ±30 % log noise]
Each cell is closed share / median h to first close / open share in the 150 h, for seed 1; seed 2.

**After 40 contact-h known, r 0.05**

| After the change | His κ | AE1 replica | **AF1** |
|---|---|---|---|
| stopped | 40 | 1.00 / 2.3 / 0.02 ; 1.00 / 2.4 / 0.02 | 1.00 / **1.4** / 0.01 ; 1.00 / **1.3** / 0.01 |
| stopped | 10 | 1.00 / 2.2 / 0.02 ; 1.00 / 2.5 / 0.02 | 1.00 / 5.0 / 0.07 ; 0.99 / 3.8 / 0.07 |
| his ordinary self | 40 | 0.03 / 0.999 ; 0.01 / 1.000 | 0.15 / 0.995 ; 0.16 / 0.997 |
| his ordinary self | 10 | 0.12 / 0.993 ; 0.11 / 0.995 | 0.03 / **0.999** ; 0.02 / **1.000** |
| depressed 12 % | 40 | 0.96 / 24.7 / 0.78 ; 0.94 / 22.6 / 0.77 | 0.88 / 14.2 / 0.75 ; 0.93 / 14.5 / 0.71 |
| depressed 12 % | 10 | 0.85 / 23.3 / 0.82 ; 0.90 / 26.1 / 0.78 | 0.11 / 41 / **0.98** ; 0.15 / 59 / **0.98** |
| depressed 6 % | 40 | 1.00 / 5.1 / 0.18 ; 1.00 / 4.9 / 0.18 | 0.99 / 3.5 / 0.24 ; 1.00 / 4.2 / 0.22 |
| depressed 6 % | 10 | 1.00 / 5.3 / 0.20 ; 1.00 / 5.5 / 0.20 | 0.47 / 31 / **0.83** ; 0.53 / 20 / **0.76** |
| depressed 6 %, half tracking | 10 | 0.99 / 9.9 / 0.40 ; 0.97 / 10.3 / 0.40 | 0.19 / 20 / **0.94** ; 0.35 / 30 / **0.89** |

**After two years known (730 days)**

| After the change | His κ | r | AE1 replica | **AF1** |
|---|---|---|---|---|
| depressed 12 % | 10 | 0.05 | 1.00 / 28.0 / 0.82 ; 0.95 / 29.3 / 0.81 | **0.00 / — / 1.000** ; **0.00 / — / 1.000** |
| depressed 6 % | 10 | 0.05 | 1.00 / 5.0 / 0.18 ; 1.00 / 5.8 / 0.19 | 0.18 / 83 / **0.967** ; 0.15 / 41 / **0.970** |
| depressed 12 % | 40 | 0.05 | 0.99 / 26.3 / 0.79 ; 0.99 / 23.3 / 0.77 | 1.00 / 19.4 / 0.73 ; 1.00 / 19.0 / 0.71 |
| depressed 12 % | 40 | 0.03 | 0.99 / 33.1 / 0.81 ; 0.99 / 27.5 / 0.79 | 0.99 / 22.8 / 0.76 ; 0.99 / 20.4 / 0.75 |
| depressed 6 % | 40 | 0.05 | 1.00 / 4.3 / 0.17 ; 1.00 / 4.2 / 0.16 | 1.00 / 4.0 / 0.18 ; 1.00 / 3.4 / 0.16 |
| depressed 6 % | 40 | 0.03 | 1.00 / 7.5 / 0.24 ; 1.00 / 7.2 / 0.23 | 1.00 / 4.5 / 0.19 ; 1.00 / 3.6 / 0.17 |
| stopped | 40 | 0.05 | 1.00 / 2.3 / 0.02 ; 1.00 / 2.1 / 0.02 | 1.00 / **1.4** / 0.01 ; 1.00 / **1.4** / 0.01 |
| stopped | 40 | 0.03 | 1.00 / 4.8 / 0.05 ; 1.00 / 4.0 / 0.04 | 1.00 / **1.5** / 0.01 ; 1.00 / **1.4** / 0.01 |
| stopped | 10 | 0.05 | 1.00 / 2.4 / 0.02 ; 1.00 / 2.5 / 0.02 | 1.00 / 6.4 / 0.06 ; 1.00 / 6.7 / 0.06 |
| his ordinary self | 10 | 0.05 | 0.16 / 0.993 ; 0.12 / 0.996 | **0.00 / 1.000** ; **0.00 / 1.000** |
| his ordinary self | 40 | 0.05 | 0.02 / 0.999 ; 0.02 / 1.000 | 0.09 / 0.998 ; 0.07 / 0.998 |

Rows not run: r 0.10 after two years (the r 0.10 run did not finish in time); dep6half after two years for AF1.

Reading:
- **The repair works where CAE1 placed the fault.** When his days really vary more than strangers' (κ 10), learning his κ turns the well-known partner's depression from closed (95–100 %, open share 0.81–0.82) into **never closed (open share 1.000)** at 12 % answering, and 0.97 at 6 %. It also stops his own ordinary low days from closing the gate (0.11–0.12 → 0.02–0.03).
- **The repair does not help a steady man (κ 40) whose depression is outside every day she has seen of him.** Learning his κ correctly (41) tells her that 12 % is unprecedented, and AF1 closes him (open share 0.71–0.76; the replica's 0.77–0.81). **This is a failed check and is counted.** Neither "his spread" nor any statistic of his past separates a first, unprecedented depression from stopping. Only two signals can: bids above chance (slow at 6 %: 0.012 nats per bid) and residual tracking. The table shows how much residual tracking buys (0.40 → 0.89–0.94 for κ 10). What would repair the steady man by learning is a **change-size prior**: how far people's engagement falls while they are still there, learned from population shifts, as AE1 and CAE2 said. That cannot be learned from him before his first drop. Its population source is specified in §4.3 (item 7) and **not fitted**.
- **The open shares in this toy are lower than AE1's reported 0.94–0.99.** Re-closures cost each time a universal-inference reopening is needed (10–29 h without tracking). The comparison is inside live.py, against a replica without AE1's forgetting average. Against AE1's reported figures, AF1's 6 %-depressed rows for a steady man (0.16–0.24) are a **failed check, counted**: validity of reopening cost the depressed partner lived contact.
- **Stopped:** AF1 closes a steady man faster (1.3–1.4 h against 2.3–2.4 h). It closes a variable man more slowly (3.8–5.0 h against 2.2–2.5 h), because his own predictive puts weight on low days. That is learning doing what it should: a variable man's quiet hours are less evidence of leaving.

### 3.2 Non-tracking partners after a chance Γ pass
Closing is the mixture CUSUM; reopening is universal inference. In ui.py's null rows, chance at 0.03 (still face) and 0.06 (fidget) stays closed up to the proof's bound. The fidget's sham windows teach the null, so the fidget's chance onsets no longer reopen the gate (AE1: 65–71 fed h; AE1's frozen reopening, 79–100 % false reopening).
- **Look-and-move** (no onsets) is below chance on bids and closes as fast as stopped.
- **Fidgety** (probe variance × 4): a Gaussian probe likelihood with the wrong variance inflates the probe terms. The variance must be part of his learned model (σ² from his probe sums). **Not run.**
- **Pause-reactor:** D holds, as in AE1. **Not re-run.**
- **Closing times for still face and look-and-move inside live.py:** not run separately. They are bounded by the "stopped" row (same data at the bid level).

### 3.3 The component in series and the harmful kinds
AF1 changes liveness, reopening and the release clock only. Γ, Ω and D are AE1's.
- **Inherited from AE1 §4.3–4.4, not re-run:** Γ medians 15.4 / 6.0 / 1.7 h at r 0.03 / 0.05 / 0.10; first feed warm 18.1 / 14.7 / 14.7, neutral 22.2 / 21.0 / 21.0, shy 20.9 / 18.3 / 18.3; stonewaller never fed.
- AF1's liveness adds false closes of an ordinary man at 0.15–0.16 for κ 40 (open share 0.995–0.997). It removes them for κ 10 (0.02–0.03).
- **Harmful kinds:** Ω opening is unchanged (cold, mocking, frightening, controlling-20 %: 0 of 200; controlling-12 %: 47 of 200).

### 3.4 The release clock [af1 clk.py on AE1's sge.py; 60 runs, seed 1500; β 0.05]

| Case | AD1 learned clock | AE1 hazard clock | **AF1 per-hour hazard, a₀ = 0.1 / 0.5 / 2** |
|---|---|---|---|
| one hard fortnight after 40 h: delivered (kept) | 0.989 (0.989) | 0.839 (0.989) | **0.989 / 0.989 / 0.989** (0.989) |
| one hard fortnight after 600 h | 0.942 (0.996) | 0.942 (0.996) | **0.996 / 0.996 / 0.996** |
| cycling 40 / 60 × 4: harm-phase fed (warm-phase fed) | 0.22 (0.25) | 0.22 (0.25) | **0.25 (0.33)**, all a₀ |
| long honeymoon 150 / 60 × 4 | 0.46 (0.60) | 0.46 (0.59) | **0.62 (0.87)**, all a₀ |
| her bad month × 1.5: delivered; closed | 1.000; 0 | 1.000; 0 | 1.000; 0 |

- **The early-alarm regression is repaired** (0.839 → 0.989), and the clock now beats AD1 after a late alarm (0.942 → 0.996).
- **a₀ no longer matters** across 0.1–2 in any row. The open time needed to release an hour is about a/β contact-h, linear rather than cliff-shaped, so the prior's role shrinks to the first tens of hours.
- **The cost:** a cycler and a long-honeymoon harmer are fed more in their harm phases (0.22 → 0.25; 0.46 → 0.62). Releasing hour by hour lets escrow out during the warm phases between alarms. **Failed check, counted.**
  - The repair toward learning: give the hazard **his own alarm-process shape**. A cycler's alarms are periodic, so a renewal model of the time since his last alarm (Gamma–Weibull, with its shape learned from his inter-alarm times, needing at least 2 alarms) would hold escrow through his warm phases once two cycles are seen.
  - **Not done here.**
- The fortnight case's 0.989 equals AD1's. In this toy, both clocks release everything once enough clean hours have passed.

### 3.5 The never-needy twin and need-scoring
AF1 does not change Ω or the twin protocol. AE1 §5 stands: the leak on ln N is linear in the misscoring share ε, and the gate passes only for ε below about 1.5 %. **Not re-run.**
- **What learning would make need-scoring better.** Her need is her own body variable. In her pre-deployment run (§1.3 of AE1) the counterfactual is exact: run the same seed with need clamped at satiety, and every act that differs is need-added. That gives labelled data for the need-scorer at no cost and without him. Train the scorer on it, and measure ε on held-out counterfactual pairs with a one-sided bound.
- **What the test should then do.** Report ε_max, the largest ε the gate passes, and the scorer's measured ε upper bound ε̂₉₅. Pass if ε̂₉₅ < ε_max. A better scorer then passes, and the test no longer depends on an unmeasured number.
- **A second learned route, not run.** Instead of only filtering need-added acts, Ω's strain residual could regress her strain on her own need state (her level, learned from absences). Need-added variance is then explained rather than removed, and the leak's slope falls without a better scorer. **Open.**

## 4. The real Seamless fit, specified (ready to run; nothing downloaded)

**4.1 Data.** Seamless Interaction dyadic recordings. Use only sessions with both participants' face and voice feature streams. Every output is marked **pending** until this fit has run.

**4.2 Front-end and events (run once, shared with the line designs).**

| Event | Definition | Validation before use |
|---|---|---|
| Bid | speaker turn end (VAD offset ≥ 300 ms) with gaze to listener in the last 1 s, and either rising terminal F0 (last 300 ms slope > 0) or a question by the need-free content code | hand-label 500 turn ends from 20 sessions; report precision and recall |
| Sham window | a time point with no speaker turn end, no speaker VAD onset or offset within ±5 s, matched to a bid in the same session by speaker loudness and gaze-to-listener state (salience-matched); one per bid | onset rate in shams vs bids for **non-listening** segments (listener off-screen or speaking to a third party) must not differ: two-proportion test |
| Listener onset | first of: head-nod velocity peak (pitch velocity > 2 sd of that listener's own), brow raise (AU1+2 rise > 2 sd of own), gaze return to speaker, backchannel VAD onset < 1 s long, in the window [0, w] after the event | hand-label onsets in 500 windows |
| Probe micro-events | speaker AU velocity peaks and pitch accents; listener AU-velocity regression on a 0–1.5 s kernel | circular-shift surrogates, ≥ 200 shifts per session |

w is not fixed: the latency kernel is fitted (item 6 below), and the counts are recomputed with w at that kernel's 95 % quantile.

**4.3 Estimators and outputs.**

| # | Output (population value) | Data | Estimator |
|---|---|---|---|
| 1 | (a, b): answer probability above chance | per listener, bid-window and sham-window counts | Beta–binomial with chance as a per-listener latent (sham counts give its likelihood); marginal maximum likelihood over listeners |
| 2 | (a_cf, b_cf): chance rate | sham counts | the same joint fit |
| 3 | κ_pop and its hyperprior sd | listeners with sessions on **≥ 2 different days**: between-day variance of the per-day rate beyond binomial noise; nested random effects (day within listener) | REML on logit rates, or the beta-binomial nested likelihood. If fewer than 100 listeners have multi-day sessions, κ_pop is reported **not identifiable**; the hyperprior sd is then widened to 2 (stated as a debt), and his own data must carry κ (§1 shows how fast) |
| 4 | (μ_r, s_r): tracking strength | per listener, coupling coefficient minus surrogate mean, divided by surrogate sd | random-effects mean and sd |
| 5 | w_γ (if AE1's forgetting average is kept) | per listener with ≥ 3 sessions, predictive log score of each γ on the next session | normalised predictive likelihoods |
| 6 | latency kernel | onset latency after bids, minus the sham onset-time density | log-normal mixture, deconvolved |
| 7 | change-size prior (for §3.1's steady man) | within-listener drops in the per-segment rate where the listener stays engaged (gaze, speech continue) | the empirical distribution of the drop ratio, Beta fit. Seamless supplies minute-scale drops only; this is a **proxy** and is marked so |
| 8 | ρ prior (residual tracking under low answering) | probe coupling in segments whose answer rate is in the listener's lowest decile | the ratio to his median-segment coupling; Beta fit |
| 9 | σ²(probe), bid rate per contact kind | residual variance; bids per hour | moments |

**Not from Seamless, and stated:** the alarm-hazard prior (a₀, b₀) (now nearly irrelevant, §3.4), leaving and alarm events, co-presence rates, and her level.

**4.4 Size.** About 4,000 h of recordings (the line designs' front-end run). The fits are CPU-minutes to hours. The identifiability floor is ≥ 300 listeners with ≥ 4 sessions each for items 1–2 (the synthetic popfit check used 1,000 × 4 × 60 bids), and ≥ 100 multi-day listeners for item 3.

**4.5 Checks that it was fitted right.**
1. **Parameter recovery:** inject synthetic listeners with known (a, b, κ, chance) into the real event timings (bids and shams from real sessions, onsets simulated). Recover each within its 90 % interval in ≥ 85 % of injections.
2. **Held-out predictive gain:** on 20 % of listeners held out, the fitted prior's first-session log score must beat (i) a flat prior and (ii) AE1's hand-typed dict. Report the nats per listener with a bootstrap CI. The prior is not used if the CI includes 0.
3. **Sham validity:** item 4.2's non-listening test passes at the 5 % level. If it fails, universal-inference reopening is still valid only if shams are re-matched, and the design says so.
4. **Calibration:** the predictive intervals of held-out listeners' per-session rates cover at 80 % and 95 % within ±3 points.
5. **Detector dependence:** refit with the onset threshold at 1.5 sd and 2.5 sd. Report how much a, b and κ move. If any moves by more than its posterior sd, the detector, not the listeners, is setting it, and it is flagged.

## 5. Hand-set table

| Value | Setting | Kind | Could it be learned? |
|---|---|---|---|
| α (Γ, Ω, reopening) and its spending 6/(π²k²) | 10⁻⁴ | **risk budget** | normative (operator) |
| α_c (Ω closure) | 1/(3·10⁴) | **risk budget** | from her episode rate |
| D repair level | 0.05 | **risk budget** | normative |
| β (hour release) | 0.05 | **risk budget** | normative |
| tail margin | 0.042 | normative | her between-week spread; operator |
| q₀ − q_c | 0.02 | test | zero-drift rule |
| closing level | ln 10³ | **test parameter** (false-close budget) | from a target false-close interval |
| h_D, C level | ln 10³, 10⁻² | test | from false-latch budgets |
| Γ, Ω bet caps and pseudo-counts (about 8) | as AE1 | test | the pseudo-counts become G0 concentrations |
| residual-tracking grid {0, ¼, ½, 1}, equal weights | — | prior, **pending G0 item 8** | yes (§4.3) |
| κ grid and hyperprior sd 1 | {5…320}; 1 | numerical; prior | sd from G0 item 3 |
| (a, b), κ_pop, (μ_r, s_r), p̂_cf prior Beta(1, 29) | stand-ins | **pending G0** (4 rows) | §4 |
| reopening alternative's pseudo-counts (1:9; sham 1:32; probe shrink 2,500 bids) | — | test (power only; validity holds for any) | from his pre-closure posterior |
| one sham window per bid | 1 | test design (interface) | its rate trades power against intrusion; could be learned like the bid rate |
| a₀, b₀ (alarm hazard) | 0.5, 1 session | prior | irrelevant across 0.1–2 (§3.4); a debt still |
| AE1's γ grid (not simulated in live.py) | {0.9, 0.97, 0.99, 1} | numerical | — |
| twin test: 95 % one-sided, 0.1 sd, 20 h, 5-h blocks, 2 × 300 pairs | — | **test method** | statistical parameters |
| Seamless detector thresholds (VAD 300 ms, 2 sd onsets, ±5 s sham exclusion) | — | measurement | checked by §4.5 item 5 |

- **Count: 22 rows.** 4 are risk budgets, plus 1 normative margin, and 7 are test parameters or test design. 4 rows are pending G0. 6 rows are priors or numerical values that would remain debts.
- **Rules: 0 new.** The AND is gone. Population-classification is gone; chance is pinned by his sham windows instead.
- **Removed against AE1:** the 5 % floor quantile; the p₁ ≥ p₀ + 0.01 margin; the floor's starting value 0.06; the cliff form H = E_h; the frozen plug-ins.
- **Added against AE1:** the residual-tracking grid; the sham rate; the reopening pseudo-counts (power only); the Seamless detector thresholds.

## 6. Failed checks (own count: 4)
1. **Steady man's first depression** (κ 40, after two years): still closed (open share 0.71–0.76 at 12 %, 0.16–0.18 at 6 %). Learning his own spread cannot help, because his past contains no such day. The repair is a change-size prior (§4.3 item 7), not fitted.
2. **The depressed partner's lived contact against AE1's reported figures:** valid reopening without residual tracking takes 10–29 h, so open shares at 6 % fall to 0.16–0.24 for a steady man.
3. **The per-hour release clock feeds a cycler and a long-honeymoon harmer more** (0.22 → 0.25; 0.46 → 0.62). The repair is a learned renewal shape of his alarms; not done.
4. **The twin test** still passes only at ε < 1.5 %. A route to a measured ε is specified (§3.5); not run.

## 7. Open
- The fidgety partner needs his probe variance learned (σ² in his model). Not run.
- The r 0.10 rows after two years, and the stopped partner after two years, ran in live.py only where shown. The series rows (warm, neutral, shy, stonewaller) and the harmful kinds are inherited from AE1, not re-run.
- Whether she should close at all on a steady man's first unprecedented drop is CAE1's question about her adjusting to his depression. That stays unmodelled.
- **Cost:** per partner, a 60 × 7 grid updated once a day, a 60 + 4-term mixture per bid, and five running sums for reopening. Negligible on M1.
