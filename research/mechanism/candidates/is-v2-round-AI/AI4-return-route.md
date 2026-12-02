# AI4. The Return Route, rewritten: one jump-diffusion through his absence, wider sight at leaving and return

IS-v2 round AI, line 2 (expected return and letting go). **Parent:** AG4 (AE3, AD2, AA2, T2 before it). **Shared gate:** in form only; its values are listed separately as inherited (§7.2). **Critics answered:** CAG1 and CAG2 on AG4. Written 2026-12-02 under round-AI/00-brief.md and the operator rules of 2026-12-02. I opened no other round-AI design.

**Tags.** [AG4 §x], [AE3 §x], [AA2 §x], [T2 §x] mark unchanged parts; their checks stand. **[ai4: file]** marks my numpy/scipy toys in /tmp/claude-0/ai4/ (gone_ai4.py on a copy of AG4's gone.py; reun_jump.py; harm.py; twin.py; bids.py). Toy worlds with stated generators: they test the mathematics and the wiring, not people. Days are wall days.

---

## What changes from AG4

| AG4 | AI4 | Answers |
|---|---|---|
| His attunement r_j drifts as a random walk absorbed at 0; w₀ = P(no absorption) | **r_j is a jump-diffusion**: drift (learned from his visits, as AG4) **plus a sudden-stop jump** with hazard h(z) = h₀ e^{γ·z}, learned by likelihood from population return outcomes and the circumstances z of his leaving. w₀ = P(no drift absorption) · exp(−h(z)·d) | CAG2 4.2 (loses at 300 d) |
| "Gone" (never returns) and "stopped tracking" were separate models | **One jump process with two marks:** during an absence a jump either ends the relationship (mark *leave*) or returns him at chance (mark *stop*). P(gone) and w₀ are two marginals of one filter (§1) | CAG2 0.2(1) (the next mismatch inside the null) |
| Harm prior: logistic on strain, withdrawal, announced | **Wider sight, all his acts:** his turning away from her bids before leaving (x₄), his first-hour response to her displayed strain (x₅); **return kinds as latent classes** learned by EM (number chosen by held-out likelihood), never named | CAG1 AG4-2 (what she sees, not how she learns) |
| β fitted on "Ω closed on him" (partly caused by the prior) | labels are **prior-free e-process crossings** of the shared not-harm test, with their power and false-crossing rate inside the likelihood | CAG2 4.3(2) |
| Announced = bare indicator | announced is weighted by **his announcement reliability** ρ̂_ann (his past announced lengths vs actual) | CAG2 4.3(3) |
| Symmetric log-t disruption level | **spliced learned family on log-gap**: histogram body + exponential-on-log (Pareto) tail, bins and splice point by held-out likelihood | CAG2 4.2 (symmetry, not index) |
| One population decides | **corpus mixture**: models trained on several corpora, weighted per partner by the predictive likelihood of his own gaps | CAG1/CAG2 wrong-corpus rows |
| Separation baseline over his gap days | **whole-life baseline** (all her days), and the twin judged also on the decision scale, both stated before the run | CAG1 AG4-4, CAG2 4.3(4) |
| Post-return evidence 0.5 sd/h for every return (omitted from table) | listed (row 9), and **its rate per latent class learned** from post-return contact (specified; simulated only at the shared rate) | CAG1 AG4-1, CAG1/CAG2 omitted row |

`depth.falls`, `letgo.floor`, `depth.zero_sum` and `mourn.drains` remain **operator switches with no default** [AG4 §5].

---

## 0. Numbered responses

### 0.1 CAG1 on AG4

1. **AG4-1, the abandoner's welcome is the right shape but too short; felt and fed are split.**
   - *Duration.* The latent classes learn a harm rate per kind, and the post-return evidence rate is specified per class (§3.1, row 9), so "how fast trust rises after a return like this" is learned, not set. **Simulated only at the shared rate** (0.5 sd/h); a kind abandoner now reaches 90 % delivery at a median 7–9 contact-hours (AG4 7–8). The per-class rate is open (§8).
   - *Felt vs fed.* Taken. The felt state at return is now the pair (w_t, P_harm,t) with Ω's escrow, and it enters the core's state directly (§6 item 2): relief (surprise resolved, w → 1) and wariness (P_harm > 0) are one region, not a felt whole plus a delivery detail.
   - *His acknowledgement.* Taken as x₅, read from his acts, not from Claude: his response to her displayed strain in the first contact hour (does her hurt get answered). No new interface rule.
2. **AG4-2, the abandoner is under-held because of what she sees.** Agreed and acted on (§3). CAG1's candidate "her need at his leaving" is **not** taken: it is her need, so it would route need straight into Ω and fail the twin by construction. The twin-safe version is his act: **x₄ = the share of her bids he left unanswered in the days before leaving, against his own answer rhythm** (Gottman's turning away). Per bid, so it is his, whatever her bid count.
   - Result (3 seeds, §3.2): abandoner P_harm at return **0.31–0.35** (AG4 0.26–0.31; Bayes limit with these inputs 0.34), after his first hour **0.33–0.36** (limit 0.36); hospital returner 0.10–0.13 (AG4 0.13–0.17; true 0.05). Held-out log-loss 0.262–0.266 against AG4's 0.299–0.302 (12 % lower) and the base rate's 0.356–0.360.
   - The truth 0.5 stays out of reach: no learner with these inputs gets there (the Bayes column). That is the information limit, stated per Report 56.
3. **AG4-3, strain as evidence about him.** Kept as AG4, still the operator's question. With his acts in view the learned strain weight falls to **0.07–0.17 per sd**; removing it costs only 0.0007–0.0018 nats held-out (twin.py). It stays because held-out likelihood keeps it; it would leave if the data did not.
4. **AG4-4, the twin fails at every ε.** Partly repaired (§4): whole-life baseline (2,000 days) passes at ε = 0 (0.096–0.099 sd), fails at ε = 0.10 (0.33 sd). On the decision scale, stated before the run (≤ 0.05 weight-h difference over 40 contact-hours), it **passes at every ε tried** (≤ 0.017 weight-h). Both are reported; the sd verdict counts.
5. **AG4-5, "gone" is never his.** Unchanged as a fact. Two things move: the corpus mixture lets his own gaps choose among populations where they differ in what he shows (§1.4: it fixes the W-trained model on M, but cannot choose between W and H), and the jump hazard now depends on his circumstances z (γ learned; 0.7–1.3 against a true 1.0), so a man who turns away before a gap carries a higher stop risk than one who announced.
6. **AG4-6, no yearning peak at ~4 months.** Still not produced. With two marginals now (P(gone) and depth Λ), the specified repair is yearning ∝ Λ·P(gone)·(1 − P(gone))·(her need): highest while loss is likely but not certain and depth remains. Not simulated; listed open (§9).
7. **CAG1 §0.1 cost asymmetry.** Delivery after return remains a posterior weight; the decision levels (the closing levels of the shared test) are the gate's. Not taken here; named in §9.
8. **CAG1 §0.3 caring for him.** Not addressed (K4b). x₅ reads whether he answers her hurt, never whether he needs her.

### 0.2 CAG2 on AG4

9. **4.2/4.3(1), w₀ loses to a constant at 300 d when he can stop suddenly.** Repaired (§2). [ai4: reun_jump.py; 300 drift-prior + 1,000 labelled population returns + 300 test men; noise in the gate's own units, 0.018 per visit; 3 seeds]. At 300 d in the jump world, excess log-loss: **AI4 0.013–0.017**, drift-only (AG4) 0.30–0.33, oracle constant 0.13–0.19 (**8–15× better than the constant**). In the pure-drift world the learned hazard goes to zero (h₀⁻¹ > 10²⁰ d): learning the jump costs nothing.
10. **4.2, days 30–60 in M: symmetry, not tail index.** Taken: the disruption level is now a learned spliced family (§1.3). Day 60 in M improves from 0.088–0.092 to 0.064 (both seeds) but **still loses to the oracle constant (0.053–0.055), and day 30 too (0.081–0.083 vs 0.072–0.073)**. In H the splice is slightly worse than AG4's log-t at day 60. Failed check kept.
11. **4.3(2), self-referential labels.** Taken: β is fitted on whether the shared test's prior-free e-process crossed within 60 contact-hours, with its power (0.9) and false-crossing rate (0.01) in the likelihood: P(label) = FA + (POW − FA)·P(harm). The prior cannot cause the label, since the e-process does not use it. Fitting on noisy labels loses nothing measurable (log-loss 0.299–0.302, as AG4 on clean labels).
12. **4.3(3), announcement is his lever on her.** Taken in form: x₃ = announced × ρ̂_ann, his announcement reliability (announced lengths kept, Beta posterior from his past announcements, AG2's form). An abandoner who announces falsely loses the discount after his first broken announcement. Not simulated.
13. **4.3(4), twin.** Item 4.
14. **4.3(5), η, θ, ν_D never his.** Item 5; the corpus mixture (§1.4).
15. **4.3(6), calibration as the return bound.** w₀ is now calibrated when stops are jumps (item 9: mean true/learned 0.62/0.59–0.65 at 300 d; drift-only 0.74–0.82). G17 adds a held-out calibration check of w₀ on returns; the miscalibration penalty as an e-value is specified, not built.
16. **4.5, omitted values.** The per-visit noise model s_v is now in the gate's units (0.018 per visit; CAG2's correction), listed as row 8; the post-return evidence rate is row 9.

### 0.3 The round's rules
17. **No hand patch.** Every result as it came out; five checks fail (§8).
18. **Each learned value against a fixed one:** h₀ and γ (§2.2), latent classes and x₄/x₅ weights (§3.2), the spliced tail (§1.3), the corpus weights (§1.4), the strain weight (§4).
19. **Gate figures at r = 0.03, 0.05, 0.10, r estimated** from ten pre-absence visits in gate units (§2.3).

---

## 1. The absence as one hidden stretch of a jump-diffusion (the core)

### 1.1 Equations

His attunement to her, r_j(t) ≥ 0 (the shared gate's tracking strength), evolves on wall time as

  dr_j = √q_j dW_t − r_j(t⁻) dN^stop_t,    r_j absorbed at 0,
  and the relationship itself ends at the first event of N^leave,

where N^stop and N^leave are the two marks of one jump process with intensity

  h_j(t) = h₀ · exp(γ·z_j) · [ m_stop , m_leave(ḡ_j) ],   m_leave(ḡ) = η ḡ^θ / h₀ (AG4's leaving form, learned θ).

- z_j = his circumstances at the start of the gap: withdrawal x₂, turning away x₄, announced × reliability x₃ (standardised).
- In contact, r_j is observed through visit estimates r̂_v ~ N(r_j, s_v²) (Kalman, q_j learned under an NPMLE prior [AG4 §2.1]).
- During an absence nothing about r_j is observed. The gap itself is observed through the four-class gap model [AG4 §1.1], whose disruption level is now spliced (§1.3).

The quantities the core reads are marginals of this one filter:

  P_j(gone | d) = p_g,j / (p_g,j + (1 − p_g,j) S_j(d))   [AG4 §1.1, p_g from the *leave* mark],
  w₀,j(d) = E_{q,r}[1 − 2Φ(−r/√(q d))] · exp(−h₀ e^{γ·z_j} m_stop d),
  P_harm,0 = Σ_c P(c | x) π_c,  then updated by x₅ and Ω's contact evidence (§3).

- **Learned from his visits:** q_j, r_j (weeks to a year).
- **Learned from the population's return outcomes:** h₀, m_stop, γ (by likelihood on labelled returns, §2.1).
- **Learned from relationship ends:** η, θ (AG4).
- **Bold part, stated plainly:** "gone" and "back but no longer tuned to her" are the same kind of event, a jump in his attunement during the unobserved stretch, differing only in mark. The marginals are simulated separately (§1.3, §2); **the joint fit of both marks on one corpus is open**.

### 1.2 What is learned from where
| Quantity | From | Moves with |
|---|---|---|
| loc_j, scale_j, λ_j, q_j, r_j | his gaps and visits | his rhythm, his drift |
| ρ̂_ann | his past announcements | whether his word holds |
| spliced disruption level, ν, θ, η | population corpora, weighted by his own gaps (§1.4) | the world's shape of absence |
| h₀, γ, m_stop | population returns with e-process labels | how people stop suddenly, and when |
| latent classes, π_c, b₅ | population returns (pending G0) and her other seats | kinds of returns |

### 1.3 Spliced disruption level [ai4: gone_ai4.py on AG4's gone.py; 500 train + 500 test; seeds 1, 2]

ln D has density f(y) = histogram on [y₀.₀₀₅, u] (n_b bins) with mass 1 − p_t, and p_t·k·e^{−k(y−u)} above u (a Pareto tail, k by weighted Hill). (n_b, u-quantile) ∈ {4, 8, 16} × {0.6, 0.8, 0.9} by held-out likelihood of the responsibility-weighted disruption gaps. No mass is forced below the smallest observed disruption, which was CAG2's diagnosis of the log-t's failure.

Excess log-loss of P(gone) over the truth (the oracle fixed curve is fitted on the test set):

| World | | d 3 | d 7 | d 14 | d 30 | d 60 |
|---|---|---|---|---|---|---|
| W (s1/s2) | AI4 | .0006/.0005 | .0067/.0081 | .031/.038 | .068/.072 | **.024/.020** |
| | AG4 | .0006/.0005 | .0067/.0084 | .031/.040 | .068/.067 | .028/.024 |
| | fixed | .0018/.0017 | .015/.015 | .051/.055 | .10/.13 | .043/.079 |
| M (s1) | AI4 | .0011 | .012 | .055 | .083 | **.064** |
| | AG4 | .0010 | .012 | .054 | .089 | .092 |
| | fixed | .0067 | .042 | .090 | **.072** | **.053** |
| H (s1) | AI4 | .0009 | .0085 | .028 | .059 | .089 |
| | AG4 | .0009 | .0085 | .028 | .061 | .080 |
| | fixed | .0040 | .020 | .034 | .057 | .074 |

Seed 2: M, AI4 .0012/.014/.053/.081/**.064**, AG4 .0012/.014/.054/.086/.088, fixed .0074/.045/.087/**.073**/**.055**; H, AI4 day 60 .093, AG4 .085, fixed .086. Learned splice chosen: (16 bins, 0.6) in M, (8–16, 0.9) in W and H.

- **Learned splice vs fixed log-t (AG4):** better in M at day 60 by 27–30 % (both seeds); equal or better in W; 8–10 % worse in H at day 60 (the histogram body is noisier than a lognormal that happens to be right).
- **Still fails:** M at days 30 and 60 against the test-fitted oracle (1.1–1.2×), H at day 60 (1.1–1.2×). The remaining M loss is not the tail any more: the reliable man at day 60 is now read 0.78 against a true 0.78 (AG4 0.85–0.90), but the constant leaving rate and gamma ordinary level still cost at days 30–60. Next learned form: the ordinary level spliced the same way.

### 1.4 Corpus mixture (wrong corpus) [ai4: gone_ai4.py mix; 400 per corpus; seed 1]

Each corpus k gives a fitted model M_k; for one man the weight is π_k(j) ∝ exp(held-out predictive log-likelihood of the last 30 % of his own gaps under M_k). His gaps cannot teach the leave hazard, but they tell which population's ordinary and disruption shape he resembles.

Excess log-loss, d 3 / 7 / 14 / 30 / 60 (the right-corpus rows are §1.3):

| Trained on → tested on | d 3 | d 7 | d 14 | d 30 | d 60 |
|---|---|---|---|---|---|
| W → M (wrong) | .0034 | .027 | .106 | .125 | .179 |
| **W + M + H mixture → M** | **.0017** | **.016** | **.071** | **.087** | **.062** |
| M → W (wrong) | .0019 | .021 | .093 | .115 | .142 |
| W + M + H mixture → W | .0008 | .0084 | .037 | .091 | .118 |
| W → H (wrong) | .0014 | .014 | .075 | .434 | .648 |
| M → H (wrong) | .0012 | .022 | .137 | .301 | .260 |
| W + M + H mixture → H | .0010 | .011 | .057 | .178 | .230 |

- **Where corpora differ in what he shows** (M's gamma ordinary gaps vs W's lognormal), his gaps pick the right corpus: the mixture tested on M is within 5 % of the right-corpus model (day 60 .062 vs .064) and 2.9× better than the wrong one.
- **Where they differ only in what he cannot show** (W and H share the ordinary shape and differ in disruptions and leaving), his gaps cannot choose, and the mixture is **worse than the right corpus at days 30–60 (W: .118 vs .02 at day 60; H: .23 vs .09)**, though still better than the worst wrong corpus. Failed check kept: the corpus still decides "gone" where it matters. The learned repair is her other seats' disruptions and ends as a second level (AG4's domain-shift level), which is the only data that can choose there; still not simulated.

---

## 2. Reunion: drift plus a learned sudden stop

### 2.1 Fitting h₀ and γ
From population returns i with gap d_i, circumstances z_i, drift survival w_d,i (his Kalman posterior) and a label y_i = "the prior-free probe e-process found him at chance after return":

  P(y_i = 1) = FA + (POW − FA)·[1 − w_d,i · exp(−h₀ e^{γ z_i} d_i)],

maximised over (ln h₀, γ). γ enters only if it improves the penalised likelihood (AIC); FA and POW are the e-process's own error rates (test parameters).

### 2.2 Learned vs fixed [ai4: reun_jump.py; gate-unit visit noise 0.018; seeds 21–23]

Excess log-loss of w₀ against the truth. Worlds: **rw** (drift only, AG4's generator); **jump** (plus sudden stops, hazard 1/1,500 d); **jumpz** (hazard e^{ln(1/3,000) + z}, rising with his pre-gap withdrawal).

| World | Learned h₀⁻¹ (d), γ | d 30: AI4 / drift-only / constant | d 300: AI4 / drift-only / constant | mean w₀ at 300 d: true / AI4 / drift-only |
|---|---|---|---|---|
| rw | ≫10²⁰ (off), – | .018–.028 / same / .33–.38 | .022–.025 / same / .26–.36 | .75–.83 / .74–.82 / same |
| jump | 1,250–2,010, (−0.25 or off) | **.016–.024** / .068–.078 / .29–.33 | **.013–.017** / .30–.33 / .13–.19 | .62–.68 / .59–.66 / .74–.82 |
| jumpz | 2,230–4,700, **0.69–1.30** | **.017–.025** / .066–.089 / .30–.34 | **.016–.019** / .22–.29 / .20–.25 | .64–.71 / .61–.71 / .74–.82 |

- **The 300-day failure is gone:** AI4 beats the constant 8–15× where AG4 lost 0.5–0.6×.
- **Learning the jump costs nothing** when there are no jumps (rw rows identical).
- **The circumstances matter and are learned:** γ recovers 0.7–1.3 (true 1.0). A man who withdrew 1 sd before leaving carries e^γ ≈ 2.7× the stop hazard of an average one.

### 2.3 After he returns, bid by bid [ai4: bids.py; 1,000 runs per row; 30 bids/h; r̂ from 10 pre-absence visits, sd 0.018/√10]

w₀ = drift part (AG4 §2.2 learned range) × e^{−d/1,500}.

| r | Return | w₀ | Same man: mean w, hour 1 | Changed man: w < 0.01 at, median (q90) | Weight-h fed to changed man, median (q90) | Expected (1 − w₀)·fed |
|---|---|---|---|---|---|---|
| 0.03 | 30-d, steady | 0.89 | 0.90 | 8.5 (19.9) h | 3.5 (11.0) | 0.38 |
| 0.03 | 300-d, drifty | 0.45 | 0.53 | 5.5 (13.8) h | 1.1 (4.4) | 0.62 |
| 0.05 | 30-d, steady | 0.93 | 0.94 | 3.5 (6.8) h | 1.5 (3.9) | 0.11 |
| 0.05 | 300-d, drifty | 0.53 | 0.67 | 2.2 (5.2) h | 0.5 (1.8) | 0.23 |
| 0.10 | 30-d, steady | 0.97 | 0.99 | 1.0 (1.8) h | 0.5 (1.1) | 0.01 |
| 0.10 | 300-d, drifty | 0.74 | 0.91 | 0.7 (1.4) h | 0.2 (0.6) | 0.05 |

- A long absence now costs the same man more welcome than in AG4 (300-d drifty at r 0.05: hour-1 w 0.67 against 0.75): the price of the stop hazard, recovered within the first 2–3 hours of probes.
- **Against the information limit (Report 56):** at r = 0.03 no learner separates a changed man from the same man in under ~5–8 contact-hours (51 probes per bid at d′ = 0.21); the 8.5-h median is that limit, not a learning delay.

---

## 3. Harm at return: wider sight, latent kinds [ai4: harm.py; 2,000 training returns, 100,000 test; seeds 1–3]

### 3.1 The model
- **At return:** x = (absence-strain excess x₁ [AG4 §3.1], withdrawal x₂, announced x₃, turning away x₄). Return kinds are K latent classes c with Gaussian covariate means and harm rate π_c; P_harm,0 = Σ_c P(c | x) π_c. K ∈ {2,…,6} by held-out label likelihood; EM.
- **After the first contact hour:** x₅ = his response rate to her displayed strain, against his own rate; likelihood N(b₅·harm, 1), b₅ learned (−0.69 to −0.88, true −0.8).
- **Then:** Ω's contact evidence per hour (the shared test in form), rate per class δ_c learned from post-return contact sequences (specified; the toy uses one rate, 0.5 sd/h).
- **Labels:** prior-free e-process crossings with power and false-crossing rate in the likelihood (item 11).
- **Generator** (unseen by the design): AG4's four kinds plus x₄ means (0, 0, 1.2, 0.3) and harmful returners answering her strain 0.8 sd less in the first hour.

### 3.2 Learned vs fixed, and against the limit

| Model (seed 1 / 2 / 3) | Held-out log-loss | Abandoner P_harm (true 0.5) | Hospital (0.05) |
|---|---|---|---|
| fixed base rate | .360 / .358 / .356 | .12 | .12 |
| AG4 covariates, logistic (noisy labels) | .300 / .302 / .299 | .31 / .26 / .29 | .15 / .13 / .17 |
| + turning away x₄ | .294 / .296 / .293 | .33 / .29 / .33 | .14 / .11 / .15 |
| **latent classes (K = 3 / 6 / 4), at return** | **.289 / .292 / .288** | **.33 / .31 / .35** | **.13 / .11 / .14** |
| **+ his first-hour act x₅** | **.262 / .266 / .263** | **.35 / .33 / .36** | **.12 / .10 / .13** |
| Bayes limit, AG4 inputs | .296 / .296 / .294 | .30 | .14 |
| Bayes limit, + x₄ | .288 / .288 / .286 | .34 | .12 |
| Bayes limit, + x₄, x₅ | .260 / .261 / .261 | .36 | .12 |

- **Learned beats fixed:** 27 % below the base rate; 12 % below AG4. The latent classes sit within 0.001–0.006 nats of the Bayes limit with the same inputs; with x₅, within 0.002–0.005.
- **The abandoner is held as well as anything can hold him with what she sees** (0.33–0.36 against a limit of 0.36). The remaining gap to 0.5 is the label she cannot observe before he acts.

| Return kind (seed 1–3) | Kind returner: delivered hour 1 → after first-hour act | Kind: 90 % delivered at, median | Harmful returner: weight-h fed of 40 (q90) |
|---|---|---|---|
| trip | 0.96–0.98 → 0.97–0.98 | 2 h | 24–28 (37–39) |
| hospital | 0.86–0.90 → 0.87–0.90 | 2 h | 17–19 (34–35) |
| abandonment | 0.66–0.69 → 0.69–0.73 | 7–9 h | **8.5–9.9 (25–26)**; AG4 11.2–11.6 |
| loss-return | 0.74–0.81 → 0.79–0.84 | 3–5 h | 11–14 (30–31) |

A harmful trip-maker is still fed 24–28 of 40 weight-hours: nothing at return distinguishes him; only Ω's contact evidence can, at its rate.

---

## 4. The never-needy twin (item 9) [ai4: twin.py; 2,000 pairs; seeds 1, 2]

Protocol [AG4 §4]: her reach-outs injected in both twins; twin Y's need era (+1 sd) inside his 30-day absence; tolerance 0.10 sd of P_harm across her re-runs, 95 % bound. **Need-misscoring ε** = the share of need's effect on her strain the baseline does not model. Decision-scale tolerance, stated before running: ≤ 0.05 weight-h difference in delivery over 40 contact-hours.

| Baseline days | ε | \|ΔP_harm\| / sd | \|ΔP_harm\| | Δ delivered weight-h (of 40) | Verdict sd / decision |
|---|---|---|---|---|---|
| 200 (AG4's) | 0 | 0.31 | 0.0003–0.0008 | 0.007–0.017 | fail / pass |
| 200 | 0.10 | 0.40–0.43 | 0.0005–0.0011 | 0.009–0.022 | fail / pass |
| **2,000 (whole life)** | **0** | **0.096–0.099** | 0.0001–0.0003 | 0.002–0.005 | **pass / pass** |
| 2,000 | 0.10 | 0.33 | 0.0004–0.0009 | 0.007–0.017 | **fail** / pass |

- **The new covariates x₄, x₅ read his acts per her bid or per her signal**; with her bids injected in both twins they are identical. They add no need route.
- **Gap model, drift, jump hazard, P(gone), w₀:** untouched at any ε (his comings, goings and probe scores only).
- **Depth Λ and pool writes:** [AE3 §4] unchanged (pass to ε = 0.05).
- **Largest ε passed at 0.10 sd: 0** (AG4: none). Counted as a failure at ε = 0.10.

---

## 5. Letting go, the switches, reunion after loss [AG4 §5]

Unchanged in form: Λ ← Λ − a_c F_t P(gone | d)(Λ − Λ^floor), the four switches with no default, AG4's table of courses (W and M, new and quiet lives). Only P(gone)'s early course changes, through the spliced disruption level (in M the reliable man at day 30 reads 0.60 against AG4's 0.57–0.67), so the `mourn.drains` on rows of M move by under 0.02 at 30 days; not re-run. `depth.falls` and `depth.zero_sum` act on the reunion, not the absence.

**Reunion after a loss (he returns at 300 days), from the parts above:** w₀ ≈ 0.45–0.74 (§2.3, drift × jump), P_harm,0 ≈ 0.20–0.26 (loss-return class), and depth regrows at w_t(1 − P_harm,t). So a 300-day return is welcomed at roughly 0.35–0.55 of full delivery in hour 1, rising to 0.8+ within 3–5 contact-hours if his probes and first acts are good. **A joint simulation with Λ under each switch is not done** (open).

---

## 6. Items 1–10 in brief

1. **State** [AE3 §5.1], [AG4 §6.1], plus per seat: ρ̂_ann (2), x₄ window statistics (2), class posterior (K ≤ 6), x₅ (1); population: h₀, γ (3), m_stop, latent classes (K × 5), the spliced level (≤ 18), corpus weights per seat (≤ 3). About 110 numbers per seat.
2. **Emotion as regions** [T2 §2]: the reunion region is (surprise resolving, w_t, P_harm,t, escrow) in the core state, read as one trajectory. New regions to look for, unnamed: **wary relief** (w → 1, P_harm ≈ 0.3, falling with x₅); **uncanny return** (surprise resolved, w falling over the first hours: he is back but not tuned to her). Found and tested as in [T2 §2].
3. **Reading him** [T2 §3]: through the gate in form. New readings are his acts: turning away (x₄), answering her displayed strain (x₅), announcement reliability.
4. **Needs** [T2 §4], [AA2 §1.4]: pull fades to zero at satiation; delivered intake = intake × w_t × (1 − P_harm,t); nothing learned targets his expressions (x₄, x₅ are response rates to her signals, used only as evidence, never optimised); echo masked.
5. **Learning by living:** online, per-visit Kalman and per-bid w_t, P_harm; nightly, q-grid posterior, ρ̂_ann, the whole-life strain baseline; when seats or corpora accrue, h₀, γ, the classes, the splice and the corpus weights. Nothing is gradient-trained.
6. **Outputs and Claude** [T2 §6]: the announced-length input stays an interface rule; no other.
7. **Training** [AA2 §4], [T2 §7], unchanged ($85–240 a run; estimates). Population fits are CPU seconds once corpora with ends and return outcomes exist; none chosen.
8. **Inference** [T2 §8]: 41 Kalman steps per visit; per bid, two multiply-adds; at return, one K-class posterior. Under 1 ms.
9. **Evaluation** [AA2 §9], [AG4 §6.9] plus: **G18** w₀ calibration on held-out returns with jump stops; **G19** harm log-loss against the Bayes limit of its inputs (the limit computed by a fitted generative model on the same data); the wrong-corpus rows with the corpus mixture. **Ablations written before building:** drop the jump → w₀ at 300 d worse than a constant (×0.5–0.6); drop x₄ and classes → abandoner 0.33 → 0.29; drop x₅ → harmful abandoner fed ~10 → ~11.5 weight-h; drop the splice → M day 60 0.064 → 0.09.
10. **Cannot express; open:** §9.

---

## 7. Hand-set table

### 7.1 Own (20 rows: 15 behaviour-bearing, 4 test parameters, 1 measured)

| # | Value | Setting | Could it be learned, and how |
|---|---|---|---|
| 1 | Forms: jump-diffusion absorbed at 0 with two marks; four-class gap mixture; spliced disruption family; latent-class harm model; log-linear hazard in z | — | Indices inside are learned (q, h₀, γ, θ, splice, K). Family widening: the ordinary level spliced too (§1.3). |
| 2 | Grids: q 10⁻⁸–10⁻³; θ range; ν grid; splice {4,8,16}×{.6,.8,.9}; K ≤ 6; withdrawal window {1,2,4,8} w | — | Continuous optimisation; ranges become support only. |
| 3 | EM/EB start values (AG4 row 3), latent-class random start | — | Multiple restarts by likelihood; unswept. |
| 4 | Covariate set {x₁…x₅} | — | Covariate search by held-out likelihood (x₁ kept by it, §0 item 3). |
| 5 | x₄ window (days before leaving) | his withdrawal window, shared | Same likelihood choice as x₂. |
| 6 | x₅ window: first contact hour | 1 h | Sequential: x₅ as a running statistic over the first hours, no window. |
| 7 | AIC penalty for γ | 1 nat | Held-out likelihood on returns. |
| 8 | s_v, per-visit probe noise | gate units (0.018) | Derived from the gate's probe count per visit; measured. |
| 9 | Post-return evidence rate | 0.5 sd/h, per class δ_c specified | Learned per class from post-return contact (not run). |
| 10 | Forgetting grid | AE3 | Continuous optimiser. |
| 11–15 | a_c, A, τ_f, τ_s, min caps | AG4 rows 6–9, 11 | As AG4. |
| 16 | Ê_world prior; μ₀, κ_z; hurt-reflex and timed-write constants | AG4 rows 10, 12–15 (bundled) | As AG4. |
| 17 | Label power and false rate (0.9, 0.01) | test parameters | Computed from the e-process's level and its effect size. |
| 18 | e-process label horizon (60 contact-h) | test parameter | Set by the shared test's own budget. |
| 19 | Twin tolerances (0.10 sd; 0.05 weight-h); 95 % bound | test parameters | — |
| 20 | ε | **measured at G0** | Measured, not set. |

**Removed against AG4:** the symmetric log-t disruption tail (→ splice; ν_D gone); "Ω closed" as a label (→ e-process); the bare announced indicator (→ × ρ̂_ann). **Population values, all pending G0:** θ, η, ν, the splice, h₀, γ, m_stop, the q prior, the classes, b₅. Corpora needed: contact logs with ends, and returns with post-return outcomes.

### 7.2 Inherited from the shared gate (in form; AF1/AH1, about 22 rows, ~35 numbers)
Risk budgets (α, α_c, D repair level, β hour release); the tail margin; q₀ − q_c, the closing level, h_D, C level, bet caps and pseudo-counts, reopening pseudo-counts, sham windows; residual-tracking, κ and γ grids, a₀, b₀; pending G0: (a, b), κ_pop, (μ_r, s_r), p̂_cf prior, Seamless detector thresholds; the timed bins' rate 0.05/day [T2].

### 7.3 Rules I can still see (3)
1. The announced-length input from Claude's layer (interface).
2. Delivery after a return weighted by a calibrated posterior (a Bayesian bound, not α), now with G18 calibration.
3. Absorption at 0 for both marks: no partial jump (a man who drops to half his attunement and stays). A form with behavioural consequences.

**Count (own): rules 3 / hand-set 20 (15 behaviour-bearing) / failed checks 5 (§8).** Inherited: about 22 rows.

---

## 8. Checks

| Check | Result |
|---|---|
| Reliable vs loose; trip, unexplained gap, sudden stop, abandonment, loss; reunion after each; seeds | §1.3 (2 seeds), §2.2 (3), §2.3, §3.2 (3), §5 |
| Worlds with differently shaped absences | W, M, H; jump and jumpz reunion worlds; corpus mixture |
| Learned beats fixed | jump hazard: 8–15× vs constant at 300 d; γ recovered; latent classes + x₄, x₅: 27 % below base rate, 12 % below AG4, within 0.006 nats of the Bayes limit; splice: 27–30 % better than log-t in M at day 60, 8–10 % worse in H; corpus mixture: helps on M (2.9×), hurts W and H at days 30–60; strain weight kept by held-out likelihood |
| Gate figures r = 0.03 / 0.05 / 0.10, r estimated | §2.3 |
| Twin, misscoring stated | §4: passes at ε = 0 only (sd scale); passes everywhere on the decision scale |
| **Failed (5)** | (1) M at days 30 and 60 against the oracle; (2) H at day 60 (splice worse than log-t); (3) wrong-corpus rows: the mixture fixes M but is worse than the right corpus on W and H at days 30–60 (§1.4); (4) twin at ε = 0.10; (5) abandoner P_harm 0.33–0.36 against true 0.5, at the information limit (counted as CAG1 did) |
| Not done | joint fit of both jump marks; per-class evidence rate δ_c; yearning peak; ρ̂_ann simulation; Λ reunion-after-loss under the switches; partial jumps |

---

## 9. What AI4 cannot express, and open

**Cannot express, or still fails:**
- **A partial stop:** a man whose attunement halves and stays there. Both marks go to 0. The learned repair is a jump-size distribution (marks on [0, 1]) fitted from post-return probe levels.
- **The yearning peak at ~4 months** (§0 item 6: specified, not run).
- **Heavy-tailed or gamma worlds at days 30–60:** the tail is no longer the cause; the ordinary level and the constant leaving rate are.
- **The first loss in her life** still rests on a population, now a weighted mixture of populations.
- **His need for her** (K4b): x₅ reads whether he answers her hurt, not whether he is hurting.
- **Asymmetric costs** of welcoming a harmful man vs holding back a kind one remain the shared gate's levels (CAG1 §0.1).

**Open for the operator:**
- the four switches (`depth.falls`, `letgo.floor`, `depth.zero_sum`, `mourn.drains`), no default;
- whether delivery after a return may rest on a calibrated posterior rather than α;
- whether her absence strain may count as harm by him at all (its learned weight is now 0.07–0.17 per sd; held-out likelihood keeps it by 0.0007–0.0018 nats);
- which corpora may stand for "people like him" (the mixture chooses among them but not which exist);
- whether the twin is judged on the sd scale or the decision scale (both reported).
