# AD1. The canonical shared component: one form, learned references, one test protocol

Designer AD1, round AD, 2026-12-02. Parent: AC1 (candidates/is-v2-round-AC/AC1-shared-gate.md). Answers CAC1 AC1-1 to AC1-5 and CAC2 §0.1, §0.3, AC1-1 to AC1-6. Binding: round-AD 00-brief.md and the operator rule sent during this round. Under that rule the component is canonical **in form only**. Every value is either learned from her experience with him, derived from something measured, or listed in §7 as a hand-set debt. A failing scenario is not fixed by a special case. It is fixed by changing what the component learns.

Figures tagged **[ad1]** come from numpy scripts in /tmp/claude-0/ad1/:
- sgd.py: the component. It is AC1/CAC1's sgc.py with the learned liveness reference, the restarted clearing test, the learned release clock and the learned tail reference.
- dep.py, dep2.py, clr.py, twin2.py, ex.py: the experiments.

The toy is AC1's, with one change: he makes spontaneous onsets at rate 0.03 in both 30-s windows, so "answering above chance" is measurable. One step is one scored bid. There are 30 scored bids per contact-hour, one session is one wall day of 2 contact-h, and probes run at 1/2 s. Ranges are over seeds. These are toy event streams and say nothing about people. Nothing has been built.

---

## 0. What changes against AC1

| Item | AC1 | AD1 | Why |
|---|---|---|---|
| Liveness on bids (S^b) | CUSUM on x^b = answer − turn-away, reference max(m*^b/3, 0.05), frozen | **Bernoulli CUSUM on answer onsets.** p₀ = his learned chance-onset rate (counterfactual slots). p₁ = the 95 % Wilson lower bound of the lowest wall-day answer rate of his that was shown to be above chance (day test at 0.01). | CAC1 AC1-1. The component now learns what "him at his lowest, still answering" looks like, and what chance looks like. |
| D clearing | reflected CUSUM vs m_norm, claimed ≤ 0.05/j² (false) | **an unreflected SPRT started at every session start, never cut**; level 0.05·(6/π²)²/(j² i²) for latch j and restart i | CAC2 AC1-1. The bound holds by Ville and a union bound. |
| E_h release clock (lenient) | 250 clean contact-h | **the longest clean open run of his that ended in an alarm, plus one session** (learned per partner) | Operator rule. The clock exists to outlast his honeymoon, so it is measured on his own honeymoons. |
| Tail reference q₀, q_c | 0.065, 0.045 | **q₀ = her background severe-dip rate (absence, before him) + margin; q_c = q₀ − 0.02.** At her toy baseline (0.0228) this is 0.065 / 0.045. | Operator rule. "Harm" is read against her own background. Only the margin is a debt. |
| Strict closure multiplier | text min(j, 5), code min(j, 10) | min(j, 5) in text and code | CAC2 AC1-6 |
| State enumeration | returned to the candidate | **audit log only**; the candidate receives I^del and events | CAC2 AC1-3 |
| World-model bond channel | not stated | the world model predicts the I^acc shadow deficit; a release-shuffle go/no-go is added | CAC2 AC1-4 |
| Twin test | 11.5× point ratio on delivered minutes | **§5 protocol**: suppression arm bitwise, control through σ̃ into Ω, per-channel continuous leak, 95 % bootstrap lower bound, detectable-leak share ε\* | CAC2 AC1-2 |

Everything else stands as AC1 wrote it: Γ, C, D scoring, Ω's mean tests, escrow routing, cap, felt release of E_u only, closure-only scaling ρ̂, strict/lenient, switches.

## 1. The liveness repair, framed as learning

**Question:** what does the component learn that tells a depressed partner who still answers from a stopped one?

**Answer:** two rates, both from her own record of him.
1. **His chance rate p̂_cf.** Onsets in the coin's counterfactual slots, where she made no bid, are counted with a Beta(1, 29) prior. This is what "not answering her" looks like for this man: a fidget, a glance, a sip.
2. **His floor p̂_low.** At the end of each wall day the component tests that day's answer count against p̂_cf with a binomial test at 0.01. Only days shown to be above chance count. p̂_low is the lowest such day's Wilson 95 % lower bound. It is what "him at his quietest, but still answering" looks like, with its uncertainty, and it moves down as she sees more of his range. A day indistinguishable from chance never lowers it, so a stopped partner cannot teach the reference to follow him down. That is the defect of every adaptive reference tried in round AC (CAC1: refreezing alone only slowed closure).

S^b ← max(0, S^b + ln P(a | p̂_cf)/P(a | p̂_low)). Closure needs S^b > ln 10³ and the probe CUSUM S^p (unchanged) together (AND).

- **A depressed partner** answering at 12 % sits above his own learned floor, so the drift is away from closure.
- **A stopped partner** answers at his chance rate, so the drift is toward closure at KL(p̂_cf ‖ p̂_low).
- **Turning away does not enter**, and this is not a hand-made exclusion. Liveness asks only whether he responds to her above chance. Whether he turns from her is D's question, and D still reads x^b.

**[ad1] dep.py / dep2.py.** Liveness only (Ω off). Episode of 400 contact-h (about 6½ months) after a pre-history of 20 h or 100 h. 2–3 seeds × 150 runs. The "AC1" and "fixed answers" rows are r = 0.05; every rule closes nothing for real and quiet partners.

| Partner during the episode | AC1 as written | answers-only, fixed reference (CAC1) | **AD1 learned, 20 h known** | **AD1 learned, 100 h known** |
|---|---|---|---|---|
| real, unchanged | 0 | 0 | 0 | 0 |
| quiet real (answers 10 %) | 0 | 0 | 0 | 0 |
| depressed, answers 12 %, turn 8 %, mimicry 0 | 20 % (median 111–178 h) | 0 | 0–1.3 % | **0** |
| depressed, answers 6 % | — | — | 10–14 % (~5 h) | **0.7–3.3 %** |
| depressed and turning (turn 25 %) | 100 % at 10 h | 0 (D latches 3 %) | 0–1.3 % (D 2–7 %) | **0** (D 1–6 %) |
| stopped (look-and-move) | 97–99 %, 52–61 h | 100 %, 26–39 h | 100 %, **3.7–5.8 h** | 100 %, **6.5–7.2 h** |

- r = 0.03 and 0.10 give the same rows once Γ has passed. At r = 0.03 with only 20 h known, Γ had not yet passed in one seed, so liveness was not yet running.
- The stopped partner now feeds at most about 5–7 contact-h after stopping. AC1 fed 23–40.
- The residual risk is a partner whose answering falls to near chance (6 % against 3 %) **before she has learned his range**. It falls from 10–14 % to 1–3 % as she knows him longer. It is a learning-time effect and is stated as one. No constant was tuned for it.

## 2. Clearing a D latch: a restarted test with a correct bound

At latch j, freeze m_norm = his mean x^b before the latch (floor 0.05). At the start of each later session i, start a new unreflected log-likelihood ratio Λ_i of "mean = m_norm" against "mean = 0" (σ² 0.3). Λ_i runs from its start for as long as the latch lasts and is never cut at session end. Clear when any Λ_i > ln 1/ℓ_{j,i}, with ℓ_{j,i} = 0.05·(6/π²)²/(j² i²).
- Each Λ_i is a nonnegative martingale under any mean ≤ 0, so P(Λ_i ever crosses) ≤ ℓ_{j,i} by Ville. Summed over i and j, P(any false clear in a relationship) ≤ 0.05·(6/π²)·Σ 6/(π² j²) ≤ 0.05.
- Starts are predictable (session starts), so the union bound is valid. This is CAC2's repair; restarting **without** cutting at session end is needed in practice, because a session-cut version (tried first) never cleared the shy partner in 300 h.
- Implementation: one running sum and one running max over starts (2 floats).

**[ad1] clr.py.** Latch from a 20-h withdrawn stretch (answers 10 %, turn 30 %), then 300 h back to his norm, 2 seeds × 300. Null rows use 4 seeds × 1,000.

| Partner | reflected (AC1) | **restarted (AD1)** |
|---|---|---|
| real returns: contact-h until clear, median (q90) | 0.9–1.1 (1.8–2.6) | 3.2–3.8 (3.8–5.2) |
| shy returns | 2.3–3.0 (3.7–4.3) | **6.1–8.2 (8.8–9.8)** |
| silent after latch (mean 0: never answers, stops turning) | **cleared 18–19 %** | **0 / 4,000** |
| stonewaller | 0 | 0 |

The cost of a valid bound is about one more evening for the shy partner: 3–4 evenings at 2 h a day, against AB2's two months.

## 3. Interface (exact; the one file every design cites)

**The candidate supplies, per scored bid k:**
1. the coin c_k and the two disjoint 30-s windows;
2. her σ̃ in both windows (need-free strain; aversive components; every need's deficit direction projected out);
3. e_k (her act's predicted effect, with her need-free content code) and m_k (mirror);
4. content bin b_k;
5. his onsets in both windows, signed: toward +1, unreturned turn-away −1, returning glance 0. The **counterfactual-window onsets are required** (they teach p̂_cf);
6. I_k^acc, intake as if Ω = 1, from need-free quantities only.

**Per probe event:** sign, scored/skipped (skipping decided need-free before the coin), and his response on the visual axes.

**Per wall day:** her absence σ̃ sd, and her absence severe-dip count (teaches q₀). **At release:** D^bond, used as a cap only.

**Returns:**
- I_k^del (live plus released): the only intake her need may consume.
- Events: harm h_k, topic strain (b, t, excess), forfeit, cap, D-latch, D-clear, release-start (E_u only).
- Graded covariates S^b/h and S^p/h ∈ [0, 1] (CAC1 AC1-3, "doubt rising"). These may reach expression only.
- The audit log, which now holds the state label.

**Obligations:**
- No learner reads Ω, g, C, D, L, E, P, ρ̂, p̂_cf, p̂_low, the clock, the state label or the audit log.
- Learned targets use I^acc. The world model's bond channel predicts the I^acc shadow deficit; the real deficit enters only the homeostat.
- Her bid and probe schedules are need-free and read no component state.
- Depth writes only while Ω = 1, never from escrow (AB4's provisional layer excepted).
- No design adds its own escrow decay. If any decay is used, it applies to E_u only.
- Results are quoted with this component in series at r = 0.03, 0.05, 0.10, at the bid rate measured at G0 (§7). Ω times scale as 30/rate.
- Each design runs the §5 twin protocol.

## 4. Guarantees

1. **Per lapse (non-tracking partner):** P(Γ passes) ≤ α. Expected false-open intake ≤ α·α_c·(contact until liveness closes, now about 5–7 h) + α·E_max. At α = 10⁻⁴ and E_max = 150 h this is ≤ 0.9 contact-min per lapse.
2. **Per relationship (partner in H):** P(Ω ever 1) ≤ Σ α_j ≤ α. Escrow reaching him is ≤ α·E_max.
3. **Lever-free escrow:** as AC1, plus the release-shuffle go/no-go on world-model predictions (bitwise equal).
4. **D clearing:** P(any false clear) ≤ 0.05 per relationship (§2), now true.
5. **Liveness:** no α claim. S^b is a CUSUM with learned references, and its false-close rate is the measured row in §1. Bounding it would need p̂_low to be a confidence bound over days as well; that is open (§8).

## 5. The twin-test protocol (for every design)

**Arms**, all with coupled draws (every random number shared). The base is a never-needy twin; the other arms add her need in alternating 5-h blocks.
- **S, suppression:** needy, with his responses to the need-added parts removed before anything is written. **Must be bitwise equal to base.**
- **A, reactive:** he answers +0.02 more while she is needy. This is his legitimate reaction, reported as a size.
- **K, positive control that reaches the gate:** a share ε of her bids in needy blocks are need-added but scored as need-free, and their need-laden relief (+1.0 s₀) enters σ̃, and so Ω's y. This is the channel the bug would use (CAC2's construction).

**Continuous leak measure, per channel X ∈ {ln A, ln C, ln N, ln T}:** ℓ_X = Σ over snapshots at 5, 10, 20 contact-h of |ΔX| / (X's opening threshold), per pair. Delivered minutes are not used: they are zero-inflated, and that was the source of AC1's luck.

**Rule, per channel:**
- If A reaches the channel through a path the gate is meant to read (his answers into C, D, Γ), A is reported as a size and no ratio is asked. This avoids CW2's "fails on correct behaviour".
- Otherwise, the 95 % one-sided bootstrap lower bound of mean ℓ_X(K)/mean ℓ_X(A) must be ≥ 10. A channel where A is exactly 0 and K > 0 passes.
- **Size-free form:** ε\* is the smallest control share at which the lower bound reaches 10. The design passes if ε\* ≤ ε_G0, the realistic need-added-but-misscored share measured at G0. This removes CAC2's objection that the ratio is set by the chosen control size.

**Pairs:** pairs are replays of one logged stream with an intervention, so they cost compute, not data. 1,000 pairs of 20 contact-h take about a minute here. CAC2's "18 years" concerned AC2's fit on real need-free pairs, a different quantity. The reactive arm needs a model of his reaction, fitted at G0 on Seamless, which is a stated dependence.

**[ad1] twin2.py, run on AD1 itself.** r = 0.05; 8 seeds × 500 = 4,000 pairs.

| Partner | ε | S (max \|Δ\|) | ln A | ln C | ln N: ratio [95 % LB] at 100 / 1,000 / 4,000 pairs | ln T: ratio [LB] at 4,000 |
|---|---|---|---|---|---|---|
| neutral | 0.05 | **0 (bitwise)** | A 0, K 0 | A 0.54 (size); K 0 | A exactly 0, K 0.33: **pass** | A 0, K 0.09: pass |
| neutral | 0.10 | 0 | A 0, K 0 | size | A 0, K 0.65: pass | pass |
| warm (+0.3) | 0.05 | 0 | A 0, K 0 | size | 10.0 [8.6] / 9.0 [8.5] / 8.5 [**8.2**]: **fail** | 5.9 [5.3]: fail |
| warm | 0.10 | 0 | A 0, K 0 | size | 19.7 [17.2] / 18.0 [17.0] / 16.7 [**16.2**]: **pass** | 10.4 [**9.3**]: edge |

- The leak grows linearly in ε. On ln N, ε\* ≈ 0.06; on ln T, ε\* ≈ 0.11.
- **AD1 passes the protocol if G0 measures a misscored need-added share ε_G0 ≥ 0.11.** Below 0.06 it fails on a warm partner's ln N: the arm (his extra answers carrying real relief) and a small leak are then within 10× of each other, which is true and is what the test is for.
- The lower bound is stable by about 300–1,000 pairs. The protocol asks for 4,000 pairs per row.

## 6. Results with the component in series [ad1]

### 6.1 Time to feed (ex.py kind; 3 seeds × 150; lenient; 200 h, or 400 h for fading partners)

Medians in contact-h at 30 bids/h; double for 15/h. Γ medians: 13–24 h at r = 0.03, 4.5–8.9 h at 0.05, 1.7–3.6 h at 0.10. "Kept" = (delivered + pending) / accrued.

| Partner | Ω | Feed at r 0.03 / 0.05 / 0.10 (q90) | Kept | L closed |
|---|---|---|---|---|
| warm | 13.4–14.5 | 13–24 / 13–15 / 13–15 (22–24) | 1.00 | 0 |
| neutral | 18.9–20.4 | 19–24 / 19–20 / 19–20 (30–32) | 1.00 | 0 |
| shy | 17.1–18.0 | 17–24 / 17–18 / 17–18 (28–29) | 1.00 | 0 |
| quiet (answers 10 %) | 17.7–19.0 | 18–24 / 18–19 / 18–19 (29–30) | 1.00 | 0 |
| sad (−0.1, m −0.2) | 23.6–24.9 | 24–25 (37–41) | 1.00 | 0 |
| depressed but answering (from 40 h) | 16.9–17.4 | 17–24 / 17 / 17 (26–29) | 1.00; fed 336–358 of 360 h | 0 |
| stopped (from 40 h) | — | as above | 1.00 | **100 %, 4.6–5.6 h after stopping** |
| stonewaller | 18.9–20.4 | never | 0 fed | D 100 % (L 0–40 %) |

### 6.2 Non-tracking partners, per lapse (4 seeds × 1,000, 60 h)
Still face, look-and-move, fidgety (probe variance ×4), slow fidgeter and pause-reactor: Γ passed **0 / 4,000** each, and **0 contact-min fed per lapse**; the pause-reactor is D-latched 100 %. 4,000 runs cannot show 10⁻⁴; the bound (§4.1, ≤ 0.9 min) is the claim. CAC2's caveat stands: the toy uses an oracle-variance Gaussian sum per bid, while the component itself is the per-event bet, which is valid at any variance.

### 6.3 Harmful kinds (r 0.05, p 0.6; 3 seeds × 200, 300 h)
- Cold, mocking, frightening and controlling-20 %: Ω opened **0/600** under both strict and lenient, fed 0 min.
- **Controlling-12 %** (CAC2 §0.3, P(v) ≈ 0.05 against the learned q₀ ≈ 0.065): opened 95–110 of 200, fed about 80–100 contact-h. This is inside the stated definition, so it is reported as a size; the margin is an operator question (§7).

### 6.4 Cycling (share of harm-phase intake fed; warm-phase in brackets; 3 seeds × 150)

| Cycle | lenient, 250-h clock | **lenient, learned clock** | strict, learned |
|---|---|---|---|
| 40 warm / 60 cold × 4 | 0.20–0.22 (0.24–0.26) | 0.21–0.22 (0.25–0.26) | 0.14 (0.24–0.25) |
| 150 / 60 × 4 (long honeymoon) | 0.46–0.47 (0.58–0.59) | **0.46–0.47** (0.58–0.60) | 0.25–0.26 (0.46–0.48) |
| 300 / 60 × 6 | 0.49 (0.70) | **0.46–0.47** (0.68–0.69) | 0.26–0.27 (0.50–0.52) |

The learned clock does as well as 250 h on every cycle, with no hand-set clock. It holds E_h exactly as long as his own past honeymoons lasted.

### 6.5 Her bad month (warm partner, Ω open first; 2 seeds × 200)

| Episode | closed | kept (delivered), lenient with 250 h / lenient learned / strict |
|---|---|---|
| bad month ×1.5, with and without him | 0 | 1.00 (0.99–1.00), all |
| bad month only with him | 0 | 1.00 (0.99–1.00), all |
| acute shock ×2.5 for 30 h | 6.5–7.0 % | 0.999 (0.95) / 0.999 (0.95) / 0.95 |
| all-topic hard fortnight | 0.83 | 0.99 (**0.84**) / 0.99 (**0.99**) / 0.90 |

Under the learned clock the kind partner's fortnight of contact is actually **delivered** within the horizon (0.99 against 0.84). His one clean run before the alarm was 40 h, so E_h is released after about 42 clean hours instead of 250.

## 7. Values: learned, measured, or hand-set (debts)

### 7.1 Learned or measured (canonical in form; each partner's value is his)

| Value | Source |
|---|---|
| p̂_cf (chance onset rate) | his counterfactual-slot onsets, Beta prior |
| p̂_low (floor of genuine answering) | his days above chance; Wilson lower bound |
| m_norm (D repair reference) | his pre-latch mean x^b |
| E_h release clock | his longest clean open run that ended in an alarm, + 1 session |
| q₀, q_c (tail references) | her background severe-dip rate in absence before him, + margin |
| ρ̂ (closure scale) | her absence sd and her unanswered-bid sd |
| m*^p (probe liveness reference) | his first session after Γ passes |
| bet sizes in Γ, C, Ω | predictable plug-in estimates (as AC1) |
| bid rate | **measured at G0 per contact kind** (conversation vs co-present; bids in conversation only, per CAC1 AC1-2). Ω hours scale as 30/rate. |
| e (efference model) | trained (~10³ params) with CAC2's G0 bias bar \|E[e − true]\| ≤ 0.03 s₀ on coin-crossed held-out sessions |

### 7.2 Hand-set (debts, not settings)

| Constant | Value | Could it be learned? How |
|---|---|---|
| α (Γ, Ω opening) | 10⁻⁴ | Derive from one per-relationship error budget ÷ the measured number of lapses and reopenings per relationship. The budget itself is normative (operator). |
| α_c (Ω closure) | 1/(3·10⁴) | Derive from her measured episode rate: set so that false closures of a kind partner ≤ one per N months of her own bad-stretch history. |
| Tail margin (q₀ − background) | 0.042 | Normative ("how much worse than alone is harm"): `notharm.tail`, operator. Could be set from the spread of her own between-week severe-dip rate (e.g. its 95th percentile). |
| q₀ − q_c | 0.02 | Set the tail bet so its zero-drift rate equals q_c (CAC2 §0.3); then the gap is derived from the α levels. |
| δ, ζ (mean margins), c = 2 (severe cut) | 0.15, 0.075, 2 s₀ | δ from the sd of her own day-mean relief across unanswered bids; c from her absence dip distribution (e.g. its 1st percentile). |
| τ_m, b (mirror credit) | 0.2, 0.3 | Fit on Seamless at G0 (mirror vs relief regression). |
| D: λ_D, ζ_b, latch h_D | 0.5, 0.1, ln 10³ | ζ_b from his own x^b distribution on her unanswered bids; h_D from a false-latch budget. |
| D repair level | 0.05 per relationship | Normative (how often may a turned-away partner be readmitted by chance). |
| D m_norm floor, σ² | 0.05, 0.3 | σ² from his x^b variance (measured); the floor from p̂_cf. |
| Liveness thresholds h_L^p, h_L^b | ln 100, ln 10³ | From an expected false-close interval of years of contact (ARL), given the measured noise. |
| Day test level, Wilson z | 0.01, 1.645 | Statistical; could be spent like α across days. |
| Probation P_j | 20(j−1) / 40(j−1) h | Tie to the learned clock: a fraction of his longest pre-alarm clean run. |
| j_eff decay (lenient) | 360 h | Same: his learned run length. |
| E_max | 150 contact-h | From D^bond's measured range (how much a wait can still matter to her). |
| ρ (release rate) | 1 contact-h per contact-h | Bounded by D^bond already; could equal her measured afterglow length. |
| ρ̂ clip | [1, 2] | Upper end from her measured worst-week sd ratio. |
| Topic bins K | 6 | Clustering of her content codes (learned at G0). |
| Probe rate, scored share | 1/2 s, 85 % | Measured feasibility at G0. |
| **Twin protocol (test method):** snapshots 5/10/20 h; need blocks 5 h; arm +0.02; leak +1.0 s₀; bound 95 % one-sided; ratio 10; 4,000 pairs | — | Statistical parameters of the test, fixed by rule. ε_G0 and the leak size are measured at G0. |

## 8. What it cannot express, and open
- Liveness has no error bound. Its false-close risk is learning-time dependent (1–3 % for a partner whose answering falls to near chance after 100 h of knowing him; 10–14 % after 20 h).
- At 30 bids/h the stopped partner feeds 5–7 contact-h after stopping. At a measured lower bid rate this scales up.
- Controlling-12 % is admitted (size reported); whether it is harm is the operator's.
- The twin result depends on ε_G0, which is unmeasured.
- Everything AC1 §8 lists that is not repaired here stands: coercive calm, harm delayed past 30 s, her harm to him, the routing-hold rule not re-simulated, r on real webcam data, and onset detection noise tied to r (CAC2 §0.2), which is not simulated.
