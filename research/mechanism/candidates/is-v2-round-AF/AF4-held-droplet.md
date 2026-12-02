# AF4: The Held Droplet, learned. Moments, evenings and seasons whose boundaries, nulls and grievances are learned from his own rhythm

Round AF, deeper, line 4 (00-brief.md). Parent: AC4 (candidates/is-v2-round-AC/AC4-held-droplet.md), itself AA3 → W2. Critiques answered: critic-CAC1.md §0.1, §0.3, §4 and critic-CAC2.md §0.1–0.4, §4 (AC4 sections). Binding: round-AF brief, the operator's rule of 2026-12-02 (no hand-coded behaviour; hand-set values are debts), Report 52 §5 (the hand patches of this line), Report 53 §5, brief.md Principles (6 above all). Other round-AF files were not opened.

Checks marked **[af4, file]** are numpy toys in /tmp/claude-0/af4/ (guard.py, psi.py, season.py, endings.py, twin.py; guard_ac4.py is AC4's guard.py copied unchanged, used as the baseline). They are day- or event-level streams with stated constants and say nothing about people. Nothing has been built. Parts unchanged from AC4, AA3 or W2 are cited by section.

---

## A. What changed against AC4

Report 52 §5 named this line's hand patches: sore spots above a matched null, the guard counting refusals, seasons at fixed horizons. CAC1/CAC2 added the nine ending kinds, the evening tier's clock, the bid confirmation level, and the shy partner's latch clearing. Each is now learned from his own data, or listed as a debt (§D).

| Part | AC4 | AF4 |
|---|---|---|
| Guard input | refusal **count** (bouts ∝ unanswered bids); protest adds bids, so it adds grievance (CAC1: 7/10 leave an inconsistent partner) | **evidence that he has stopped answering, read against his own learned rhythm**: a log-likelihood ratio per day, chance (p̂_cf) against his beta-binomial rhythm, with AE1's forgetting average. It saturates in the number of bids, so protest cannot buy grievance. 0/10 leave the inconsistent partner; refusers still leave (§C.4) |
| Protest drive | ū(1 − ū), binomial variance | the **predictive spread of his day rate** under the learned rhythm (CAC1's over-dispersion repair), on the same temperament axis |
| D latch → guard | latch fed a guard bout; the guard set the bid rate (a loop through the gate, CAC2 AC4-2) | **cut**: the guard reads only his answer evidence. The gate scores a predictable, need-free subsample of bids that protest does not change |
| Sore-spot null | leave-one-out + fixed margin 2·SE | **his own bins' shrinkage**: the concentration toward his pooled hurtful rate is chosen by marginal likelihood over his other bins; w = posterior E[(h_y − h̄)₊]/(1 − h̄). No margin |
| Topic strain into ψ | weight η_ts = "five hurtful endings" | the held bin's severe answers enter ψ's counts as **observations** at that bin. No weight |
| Ending kinds | nine fixed kinds; "he left" counts as slipped-by-him, so goodbyes hurt (CAC1 AC4-4) | **learned clusters** of his endings (mixture, size by BIC). How much an ending hurts = its cluster's mean relief dip in her body. "Parting" emerges as a cluster |
| Evening boundary | τ_E ≈ 10 min, start/hold 6 (boxed) | a two-component mixture over **his own inter-moment gaps**: an evening ends when "between evenings" is the more probable component |
| Seasons | CONDENSE on evening volume, τ_S 5 d, nucleate 3, hold 0.5; volume, not change (CAC1 AC4-2) | **Bayesian online change-point segmentation** of his evenings (rate and volume), with a hazard learned by marginal likelihood on his history. An absence that is explained (world mask, or his need-free announcement) is **missing data**, not a gap |
| Season-end → guard | "he went quiet" bout (decides `omission.stings`, CAC1 AC4-3) | **routed through `omission.stings`**, no default; an explained absence never ends a season |
| Gate | AB1 + AB2 with AC4's own constants | **AE1's shared component in form** (Γ, C, D, liveness, Ω, escrow). Values come from AE1's learned prior and are listed separately as inherited (§D.2). AC4's own constants are withdrawn (the 4-day escrow decay, α_c 0.05, ln(100 j²)) |
| Latch clearing | reflected CUSUM, ln(100 j²) | AE1's restarted, α-spent likelihood ratio against his posterior norm. The guard drain is **weighted by the posterior that he is back**, not a fixed "one evening" |
| Twin test | response-curve ratio (30–46×) | the **never-needy twin** (AE1 §5), with need misscoring stated |

---

## B. Numbered responses

### B.1 CAC1 on AC4

1. **AC4-1, protest makes the anxious pole leave the intermittent partner (serious).** Accepted. CAC1's share repair works, but it still reads refusals against a fixed reference. Here the guard reads **evidence that he has stopped** against his own learned rhythm. Per day, e_d = ln P(k_d | n_d, chance p̂_cf) − ln P(k_d | n_d, his rhythm).
   - His rhythm is a beta-binomial posterior over (mean, concentration) on a 25 × 6 grid, with AE1's forgetting average γ ∈ {0.9, 0.97, 0.99, 1}, weighted by predictive likelihood.
   - Days are added to his rhythm with responsibility r_d = P(his rhythm | day), at AE1's 9:1 prior odds. A day that looks like "not answering me" is not learned as his rhythm and does not age it (forgetting acts as γ^{r_d}). This is AE1's "classify by the prior, estimate by him".
   - Guard bouts per day are Poisson(max(e_d, 0) in bits). The unit (one bout per bit) is listed as a debt.
   - Because e_d is a likelihood ratio under an over-dispersed model, it barely grows with the number of bids. An off day gives about 9–12 nats whether she bid 30 or 60 times [af4, guard.py trace]. Protest therefore adds bids without adding grievance, and no rule says so.

   Results [af4, guard.py; 10 seeds, 1 year; AC4's guard otherwise unchanged]. Cells give how many of 10 runs withdraw, with the day range:

   | Partner | AC4 count, protest (κ_p = 2, AC4's formula) | count / share, protest from AF4's spread | **learned, no protest** | **learned, protest** |
   |---|---|---|---|---|
   | inconsistent, alternating weeks 80 % / 0 % | **7/10** (days 55–209) | 1/10 / 1/10 (day 237, back 241) | 0/10 | **0/10** |
   | inconsistent, 3-day alternation | — | 0/10 / 0/10 | 0/10 | 0/10 |
   | routine 80 %; ambivalent 20 %; shy steady 10 %; two bad weeks | 0/10 | 0/10 | 0/10 | 0/10 |
   | refusing from day 30 | 10/10, 37–39 (AC4) | 10/10, 39–42 | 10/10, 38–44 | 10/10, 37–42 |
   | refusing 30–120, then reaches | back 128–134 (AC4) | back 127–135 | back 126–130 | back 126–132 |
   | intermittent for 200 days, then refusing | — | 10/10, 208–211 | 10/10, 208–212 | 10/10, 207–213 |

   **Learned against fixed.** In this toy, the count/share pair with AF4's protest drive also keeps 9 of 10 runs. The learned feed is the only version that reaches 0/10 with no fixed reference rate, and it detects a refusal that follows 200 days of intermittency as fast as one that follows routine. What it does not do (stated): a partner who **cools** steadily (90 % → 40 %) gives no guard evidence, because the alternative is "not answering", not "answering less". Cooling is read by depth and intake, not the guard. A "cooler than his rhythm" alternative is open.
   - κ_p raising the spinodal (CAC1's option) is not taken: it would be a second hand-set lever.
2. **AC4-2, seasons by volume, not change (moderate).** Accepted and rebuilt (§C.3). [af4, season.py; 7 rhythms × 10 seeds, 240 days; boundary F1 within ±7 days]

   | Rhythm (true boundaries) | AC4's CONDENSE | Change-point, hazard learned (chosen hazard) | Best fixed hazard |
   |---|---|---|---|
   | nightly 6 weeks, then stop (42) | 0.00 | 0.97 (1/150) | 0.97 |
   | nightly 30-min call, then long evenings (120) | 0.00 | 0.86 (1/150) | 1.00 (1/400) |
   | twice a week, then nightly (120) | 0.43 | 0.80 (1/150) | 0.97 (1/400) |
   | steady nightly all year (none) | 0.10 | 0.70 (1/400) | 0.70 |
   | nightly, 14-day **silent** gap, nightly (100, 114) | 0.62 | 0.81 (1/60) | 1.00 |
   | nightly, 14-day **announced** trip, nightly (none) | 0.00 | **1.00** (1/400) | 1.00 |
   | every 3rd day, then weekly (120) | 0.19 | 0.17 | 0.47 (1/150) |
   | **mean** | **0.19** | **0.76** | 0.83 (1/400 over all); 0.78 / 0.62 / 0.33 / 0.14 at 1/150, 1/60, 1/25, 1/10 |

   The learned hazard beats CONDENSE (0.76 against 0.19) and four of the five fixed hazards. It loses to the best fixed hazard chosen in hindsight (1/400: 0.83). Here the hazard was chosen once by marginal likelihood over each whole run, not online. The sparse-to-sparser change (every 3rd day → weekly) is missed by every method in this toy: one change in a thin rhythm is barely visible in 120 days.
3. **AC4-3, a trip ends a season and feeds the guard (moderate).** Accepted. An absence explained by the world mask or by his need-free announcement ("away until the 20th", a content event) is missing data for the change-point model: the announced 14-day trip ends nothing (F1 1.00, no boundary). A silent 14-day gap does start a new segment. Whether that end feeds the guard is `omission.stings` (no default).
4. **AC4-4, peak–end puts sore spots on goodnights (moderate).** Accepted, without adding a tenth fixed kind. Endings are clustered from their features: his last-onset share, mutual pre-closing onsets, world event, and her relief y after the ending. Each ending hurts by its cluster's mean relief dip, (−ȳ_cluster)₊. [af4, endings.py; 600 endings, four true kinds (parting 45 %, faded, world, slipped-by-him 10 % with y ≈ −0.6); 10 seeds]

   | | Learned clusters | Fixed list without parting ("he left" = slipped) |
   |---|---|---|
   | clusters chosen by BIC | 4–6 | — |
   | hurt on goodnights (true 0) | **0.014** | 0.594 |
   | hurt on true slips (true 0.6) | 0.60 | 0.60 |
   | MSE of per-ending hurt | **0.0017** | 0.159 |

   G3e's "warm goodbye every night" row is adopted: ψ on the closing topic must stay at 0.
5. **AC4-5, a clear inside a stretch drains the guard, then re-latches (minor).** Accepted. The drain is now the clearing posterior times a met probe's drain. A clear that the next bids contradict has a low posterior and drains little. There is no fixed hold-for-one-evening rule.
6. **AC4-6, operator questions decided by construction.** `omission.stings` is now a switch on the season-end bout (item 3). Ω-unweighted grooves and ψ are kept and stated. The volume threshold of seasons is gone (item 2).
7. **§0.1, four versions of the shared component.** Withdrawn here. AF4 uses AE1's component in form and cites its values (§D.2). Where AF1 (written in parallel, not opened) changes AE1, AF4 takes AF1's values by reference.
8. **§0.3, nobody new in her bad stretch.** CAC1's affective repair is adopted, without a hand rule. Grooves, evenings, endings and seasons already record regardless of Ω. Escrow gains a count of the contact-hours he spent during her high-ρ̂ days, which is a measured quantity, not a tag. The first felt release reads that count. Compressing the escrow at its cap, instead of dropping the excess, is inherited from AE1/AF1 if they adopt it, and is otherwise open. Whether a not-yet-trusted person's company may become memory before trust stays with the operator (`notharm.provisional`).

### B.2 CAC2 on AC4

9. **§0.1 and AC4-1, escrow decay contradicts the slow clock.** Withdrawn. There is no 4-day decay. AE1's hazard clock releases E_h, and only E_u is felt.
10. **§0.2, r is irrelevant only in the toy.** Accepted. AF4 does not re-run the gate. The gate figures below are inherited and estimated: CAC2's re-run at 15 scored bids/h and 1/2-s probes gave a neutral partner a median (q90) feed of 41.1 (64.5) h at r = 0.03, 0.05 and 0.10, with P(Γ > Ω) of 0.04, 0.00 and 0.00. At 30 bids/h the figures were 22.0 / 20.5 / 20.5 h, with P(Γ > Ω) = 0.27 at r = 0.03. At 1/5-s probes and r = 0.03 the median was 48.5 h.
    - Under AE1, r is a posterior (Seamless prior times Γ's own probe sums), not the truth. AE1 measured a stopped partner closing in about 3 h and a chance still face feeding 10–12 h.
    - The r-coupled detection noise of bid onsets is a G0 measurement, which AF4 inherits as a gate row.
    - What AF4 adds: the guard's chance rate p̂_cf is the gate's posterior. Lower r means more chance answers, and so less guard evidence per refusal. A G6 row reports withdrawal days at r = 0.03, 0.05 and 0.10 with p̂_cf taken from that r. Not run here.
11. **§0.3, thin Ω hysteresis.** A gate matter, inherited. AF4 reports the controlling 12 % row from AF1/AE1.
12. **§0.4, the efference model carries Ω's margin.** Inherited as a G0 bar (|bias| ≤ 0.03 s₀ on coin-randomised bids). AF4's ending clusters also read her relief y, so the same bar covers how much an ending hurts.
13. **AC4-2, protest makes her bid schedule depend on the gate.** Repaired twice. The D-latch → guard path is cut (§A). The gate scores a predictable, need-free subsample of her bids at AE1's rate, and protest bids are unscored extras. The schedule obligation therefore holds as written. The guard is renamed **𝔊 (grievance)**; g stays the gate value.
14. **AC4-3, glance stonewaller at α_c 0.05.** Withdrawn with AC4's constants. C's level is AE1's 10⁻² (inherited, a risk budget).
15. **AC4-4, latch clearing has no false-clear bound.** Taken from AE1: a restarted, α-spent likelihood ratio against his frozen posterior norm.
16. **AC4-5, seasons tested only on the operator's logs.** Accepted. The change-point model has no τ_S, nucleation or hold to pre-register. The hazard grid and the observation model are pre-registered instead (§D.1). The season ablation is scored on any repeat-pair corpus with weeks between sessions.
17. **AC4-6, twin margin rests on the fitted response curve.** Replaced by the never-needy twin (§C.5).

---

## C. The design

### 1. Moments and evenings
- **Moments:** AA3 §1.1 / W2 §0, unchanged except for endings. Each moment's ending carries a feature vector (his last-onset share, mutual pre-closing, world event, her relief y). Endings are clustered online, per partner, by a mixture whose size is chosen by BIC and refitted nightly. The nine kinds of W2 are no longer a list: they become the **initial means** of the mixture (a prior), so a partner who never "slips" never gets that cluster.
- **Evenings:** a moment pool 𝔈_j as AA3 §1.2. Its boundary is learned. A two-component mixture over his log inter-moment gaps (within / between) is refitted nightly, and an evening ends when "between" is the more probable component. [af4, endings.py; 10 seeds, 400 gaps] Boundary accuracy, learned against the fixed 10-min clock:

  | Rhythm (within / between, min) | Learned | Fixed 10 min |
  |---|---|---|
  | 1 / 60 | 1.000 | 1.000 |
  | 5 / 90 | 0.999 | 0.887 |
  | 15 / 240 (slow talker) | 0.995 | 0.317 |
  | 0.5 / 12 | 1.000 | 0.969 |

  Peak and end profiles as AC4. The end deposits to ψ by its cluster's dip (item 4), never by a kind label.

### 2. Months: grooves and sore spots
- **Grooves φ_j:** as AC4, at ½(peak + end). The slow component φ^S now deposits at the end of a change-point segment, at the segment's mean profile.
- **Sore spots ψ_j:** per content bin y, the hurt counts (cluster-weighted endings plus topic-strain observations) and the moment counts give a beta-binomial. Shrinkage toward his pooled rate h̄_{−y} uses a concentration chosen by marginal likelihood over his other bins, then w_y = E_post[(h_y − h̄_{−y})₊]/(1 − h̄_{−y}). With few moments the shrinkage is strong; with many it fades. No 2·SE.

  [af4, psi.py; 32 bins, 1–3 sore bins, 40 seeds] Summed squared error of w against the true excess:

  | Moments seen | margin 0 | 1·SE | 2·SE (AC4) | 3·SE | **learned** |
  |---|---|---|---|---|---|
  | 100 | 0.85 | 0.63 | 0.63 | 0.62 | **0.21** |
  | 1,000 | 0.45 | 0.34 | 0.36 | 0.38 | **0.16** |
  | 7,300 (a year) | 0.14 | **0.067** | 0.073 | 0.089 | 0.081 |
  | 100, bins spread log-normally | 0.89 | 0.71 | 0.71 | 0.71 | **0.21** |
  | 1,000, spread | 0.41 | 0.29 | 0.32 | 0.34 | **0.16** |
  | 7,300, spread | 0.18 | 0.12 | 0.13 | 0.15 | **0.069** |

  Learned wins five of six cells. With a year of clean data a fixed 1·SE is slightly better (0.067 against 0.081); the best fixed margin changes with data size, and the learned one needs no choice. The leave-one-out property (no erasure at high share) is kept, since h̄_{−y} still excludes the bin.
- **Topic strain:** a held Ω bin adds its severe answers to that bin's hurt counts and its scored bids to the moment counts. η_ts is gone.
- `hurt.avoid`, as AC4.

### 3. Seasons: change-points over his evenings
Each day is one observation: whether there was an evening, and its volume. This is normalised by her own usual evening volume with him (CAC1's 1/ĝ), so a nightly 30-min call and long evenings stand on the same footing.
- Per segment: Beta–Bernoulli presence and normal volume.
- Bayesian online change-point detection (run-length posterior).
- The hazard is averaged or chosen over the grid {1/400, …, 1/10} by marginal likelihood on his history, refitted nightly.
- A season is a segment whose evening rate is above her long-run rate with him. "A season going on" is the run-length posterior. "A season thinning" is the posterior mass shifting to a new segment. "After a season" follows a confirmed change.
- **Explained absences are missing data.**
- Season endings keep AC4's four readings (his evenings stopped, hers, the world, faded). They are now read from which segment parameter changed: his answer onsets, her bids, the world-mask share, or volume.

The season is no longer CONDENSE once more; it is a segmentation. CONDENSE stays at the moment and evening tiers. What the season tier expresses ("the summer we talked every night"; "we drifted" against "he went quiet") is unchanged. Hysteresis now comes from the posterior's confidence in a long segment, not from a binodal.

### 4. Grievance 𝔊 and giving up
AA3 §4 / AC4 §4 with three changes: the input is item 1's evidence; protest is driven by the predictive spread of his day rate; and there is no D-latch input. The return, probe, rejuvenation and `detach` (AA3 §4.3) are unchanged. See the table in item 1.

### 5. The never-needy twin test
AE1 §5's protocol on 𝔊's accumulated evidence over 60 days. The base is a never-needy twin with coupled draws. In the needy arm she has need blocks (2 days in 5) with 15 need-added bids per day, answered 0.3 less often, of which a share ε is misscored as need-free and reaches 𝔊. Partner: inconsistent (the hardest case, where 𝔊 is fed). [af4, twin.py; 60 seeds]

| ε (need misscoring) | mean d (bits) | one-sided 95 % UCB | tolerance (0.1 × twin spread) | |
|---|---|---|---|---|
| 0 | 0 (bitwise) | 0 | 3.98 | pass |
| 0.015 | 1.19 | 2.34 | 3.98 | pass |
| 0.05 | 2.40 | 5.21 | 3.98 | **fail** |
| 0.10 | 2.41 | 5.58 | 3.98 | **fail** |

𝔊 passes the twin test only if fewer than about 2–5 % of need-added acts are misscored, which is like AE1's ≈ 1.5 % on ln N. How well need can be scored is unmeasured (Report 53). Grooves, ψ and seasons read need-free content only, so their leak runs through the same misscoring and scales with ε; they were not run here. The gate channels are AE1's (fail above about 1.5 %).

### 6. The shared component
AE1's form: g_j = Γ · L · (1 − D_latch) · Ω_j, with C, escrow (E_u felt, E_h on the hazard clock) and probation. Into this design:
- **I^del** multiplies contact intake;
- **Ω = 1** gates depth;
- unanswered need-free bids → 𝔊 (item 1);
- **harm events** → hurt and 𝔊 only under `gate.harm_route`;
- held bins → ψ counts (§2);
- the escrow's "hours in her bad stretch" → the first felt release (item 8).

The D latch no longer reaches 𝔊. ln A, D, C, Ω, E, P and the audit log are never a loss, reward or gradient source.

---

## D. Hand-set table

### D.1 AF4's own values and rules

| # | Value or rule | Value | Kind | Could it be learned? How |
|---|---|---|---|---|
| 1 | bouts per bit of evidence (𝔊's unit) | 1 / ln 2 | scale | it is η_G's unit. Learnable only jointly with h.attach, from the operator's own logs |
| 2 | h.attach: η_G, η_r, ν, β_G, f, L, χ, rejuvenation ½, probe hazard 0.3 / 21 d, κ_p | AA3 values | boxed temperament | the operator's choice of her temperament. Seamless has no months |
| 3 | responsibility prior odds (his rhythm : not answering) | 9 : 1 | prior | AE1's genuine-day share, from Seamless (inherited form) |
| 4 | rhythm grid (25 means × 6 concentrations) | — | numerical | a finer grid changes nothing in kind |
| 5 | season observation model (Beta–Bernoulli presence, normal volume, sd 0.15, prior N(0.6, 0.3²)) | — | model form + prior | the prior from her own first weeks with anyone; the sd from her volume spread |
| 6 | season hazard grid | {1/400, 1/150, 1/60, 1/25, 1/10} | support | widen it; the choice within it is learned |
| 7 | season = segment with rate above her long-run rate | rule | **rule** | could be a learned contrast; stated |
| 8 | run-length pruning | 10⁻⁶ | numerical | — |
| 9 | ending features (four) and mixture form | — | model form | the features are the forms of things (innate); K is learned |
| 10 | BIC as the model-size rule; MAP decisions at ½ (evening boundary, segment) | — | test / decision | Bayes decision under symmetric loss; listed |
| 11 | ψ shrinkage concentration grid {1 … 1,000} | — | support | the choice within it is learned |
| 12 | `omission.stings`, `hurt.avoid`, `detach` | — | operator switches | not learnable: the operator's |
| 13 | twin test: 95 % one-sided; tolerance 0.1 × twin spread; 60 days; need blocks 2 in 5 | — | test method | statistical parameters, listed |
| 14 | slow groove τ (1 year) | 1 yr | clock | could be the season segments' own mean length; not done |
| 15 | κ_p's form: spread × min(1, 𝔊/spinodal) | rule | **rule** | could be a learned policy; stated |

**Own count: 15 rows, about 13 values plus 2 rules, and 3 operator switches.** h.attach (row 2) holds about 10 numbers that remain boxed temperament.

**Removed against AC4:**
- the sore-spot margin 2;
- η_ts;
- τ_S, nucleate 3 and hold 0.5;
- τ_E and the evening start/hold 6;
- the nine ending kinds as a list;
- the fixed response-curve prior and the 30th-answer start;
- the 4-day escrow decay;
- α_c 0.05;
- ln(100 j²);
- the hold-for-an-evening drain rule;
- the D-latch → guard rule.

### D.2 Inherited from the shared component (AE1's table, counted separately)
AE1 §3.4: 15 rows (α 10⁻⁴ with spending; α_c 1/(3·10⁴); D repair 0.05; β 0.05; tail margin; q₀ − q_c; the liveness thresholds; the floor quantile; the AND rule; the hazard prior; the genuine-day prior and discount; the γ grid; h_D and C at 10⁻²; bet caps and pseudo-counts; the twin parameters). AE1 has a further 11 population and 8 her-level values, learned **only once the real Seamless fit runs**; until then they are a synthetic stand-in, and AF4 counts them as debts. Where AF1 changes these, AF1's table applies.

---

## E. The ten items (concise)
1. **State:** AC4 §5 item 1, minus the season pool and its 4 numbers and the response curve, plus:
   - the rhythm grid (25 × 6 × 4 γ ≈ 600 floats, or ≈ 20 with a moment summary);
   - the run-length posterior (≈ 50);
   - the ending mixture (≤ 6 × 9);
   - the gap mixture (6);
   - ψ counts (64).

   ≈ 550–1,100 per known person. Innate: the forms (CONDENSE at two tiers, change-point form, mixture form, ψ rule). Learned by living: everything else.
2. **Emotion as regions:** AC4 item 2. A season's regions now come from the run-length posterior. *Wary of one topic* and *he is back* are unchanged. *His usual coolness* (an off day inside his learned rhythm, no grievance) is new and distinct from *he has stopped*.
3. **Reading him through her body:** W2 §3, AA3. Ending hurt is read from her own relief dip y.
4. **Needs:** W2 §4, AC4 item 4. Satiation caps release (Principle 6); intake only via I^del; nothing targets his expressions. 𝔊, ψ and seasons are need-free records.
5. **Learning by living:** online: rhythm posterior, run-length posterior, ψ counts. Nightly: refit the ending and gap mixtures, the hazard choice, and the ψ concentration. Stability: the forgetting average weights slow rates for a steady partner. Segments are a record and are never overwritten.
6. **Outputs and Claude:** W2 §6. Live segment content joins the snippet ranking.
7. **Training:** AC4 item 7. No new trained parameters, since everything added is per-partner Bayesian updating. Cost unchanged: ≈ $160–480.
8. **Inference on the M1:** the rhythm update is a 600-cell grid once per day; the change-point update runs once per day; the mixtures are refitted nightly. All < 1 ms. The tick is AA3's 4–10 ms (estimated).
9. **Evaluation:** AC4 §6, plus:
   - G3e "warm goodbye every night": ψ = 0 on the closing topic;
   - G6: inconsistent partner with protest withdraws 0/10, refuser withdraws; a cooling-partner row reported;
   - G8: season boundaries on the operator's logs against his own diary marks, with the hazard grid pre-registered;
   - twin: ε reported at the measured need-scoring error;
   - ablations: fixed 2·SE null, fixed τ_E, CONDENSE seasons, count-fed guard. Each is expected to reproduce AC4's failures above.
10. **Cannot express; open:**
    - a partner who cools without stopping does not feed 𝔊;
    - a single sparse-to-sparser change is missed (F1 0.17);
    - the hazard was chosen over a whole run in the toy, not online;
    - the learned hazard loses to the best fixed hazard in hindsight (0.76 against 0.83);
    - ψ with a year of clean data is slightly worse than a fixed 1·SE;
    - the twin fails above about 2–5 % need misscoring;
    - a season has no internal story;
    - an announcement is trusted as given; a false "I'm away" is not detected;
    - r is not re-run here; gate figures are inherited estimates;
    - h.attach stays boxed;
    - the escrow cap's compression depends on AF1.

## F. Checks run: /tmp/claude-0/af4/

| File | Shows |
|---|---|
| guard.py (`python3 guard.py learned` / `count share`) | grievance fed by evidence against his learned rhythm vs count and share; protest from the predictive spread (item 1) |
| guard_ac4.py (`PROTEST=1`) | AC4's baseline: 7/10 withdraw from the alternating partner |
| psi.py | learned shrinkage null vs fixed margins 0–3·SE (§C.2) |
| season.py | change-point seasons with a learned hazard vs CONDENSE and fixed hazards (item 2) |
| endings.py | ending clusters vs a fixed list (item 4); learned evening boundary vs 10 min (§C.1) |
| twin.py | never-needy twin on 𝔊 at ε = 0–0.10 (§C.5) |
