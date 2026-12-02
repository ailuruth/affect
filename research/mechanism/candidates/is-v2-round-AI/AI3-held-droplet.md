# AI3: The Held Droplet. She bids only for what a bid can still tell her; temperament as learned episode costs and carried priors

Round AI, repair, line 4 (00-brief.md). Parent: AH3 (candidates/is-v2-round-AH/AH3-held-droplet.md), itself AG2 → AF4 → AC4 → AA3 → W2. Critiques answered: critic-CAH1.md §3 and critic-CAH2.md §0.2.4 and §3 (AH3 sections). Binding: round AI's 00-brief.md, the operator rules of 2026-12-02, Report 56, brief.md Principle 6. No other round-AI design file was opened.

Checks marked **[ai3, file]** are numpy toys in /tmp/claude-0/ai3/. They import AH3's ah3.py and AG2's silences.py read-only. They use day-level synthetic streams, 12–20 seeds per row (seeds 5000+, 9000+, 9100+), and say nothing about real people. Nothing has been built or trained.

---

## A. What changed against AH3

**Kept:** grievance 𝔊 is the posterior that he has stopped, from AH3's hidden semi-Markov filter (ON / his silences S_d / stopped X), learned by expected counts with the empirical-Bayes cell prior (AH3 §A, §C.2). Her bids never add evidence beyond one day's likelihood. No term anywhere estimates whether his answers follow her bids.

| Part | AH3 | AI3 |
|---|---|---|
| Protest | m = 1 + (m_max − 1)·D·EVPI(𝔊; θ), up to 3× her 40 bids | **no multiplier.** Bids n_t = n_c + n*_t. Contact bids are n_c = B·max(f, q_t), where q_t = P(he answers today) from the filter. Information bids are n*_t = argmax_n [D_t·(V_t(n_c + n) − V_t(n_c)) − e·n]. V_t(n) is the **value of sample information** of n bids for her stay/withdraw decision (§C.2). m_max and the EVPI normalisation are deleted. |
| Withdraw / return | hard switch at 𝔊 > θ; return needs 𝔊 < θ **and** P(ON) > ½ | **no switch.** w_t = ĉ_b𝔊/(ĉ_b𝔊 + ĉ_g(1 − 𝔊)) is the cost-weighted posterior that withdrawing is right. Her bids fall smoothly through n_c = B·max(f, q) as q falls. "Withdrawn" (w > ½) is a readout, used only for counting. The P(ON) > ½ conjunct (AH3 rule 7) is deleted. |
| Costs | per-day means, futile label at 𝔊 > 0.9 | **per episode, in body units, labelled at resolution.** A silence that ends with his return turns its withdrawn days into one wrong-give-up episode, ĉ_g ← Σ D over those days. A silence still open at the end of a partnership is labelled futile with weight 𝔊_end: ĉ_b ← e·Σ bids. The 0.9 rule (AH3 rule 12) is deleted. |
| Her history | costs only | costs **plus her own expected counts of stops, completed silences, returns and stopped days**, carried to the next partner as a hierarchical prior on p̂_stop and r̂_ret (CAH1's "internal working model", AH3's repair (b)) |

---

## B. Numbered responses

### B.1 CAH1 §3 on AH3

1. **AH3-1: protest height cannot vary with temperament, and it peaks at withdrawal.** Both parts of the form that caused this are gone: the EVPI normalisation and m_max.
   - Under VSI the value of bids is bounded by her decision loss, L̄ = ĉ_bĉ_g/(ĉ_b + ĉ_g). That depends on her learned costs, and the bid count grows with ln(L̄/e). So height does vary with temperament, through her costs.
   - Withdrawal is soft: w moves smoothly and bids follow q, so there is no overnight step.
   - **But the toy shows that under VSI almost no protest is worth making (new failed check, §C.4).** [ai3, exp.py e1; 12 seeds] Information bids per refusal:
     - consistent refuser from day 300: 0.2 (symmetric start) and 3.4 after a leaver history, at most 1 a day;
     - every other partner: 0–1.9.
     - AH3's form gives 57–5,365 on the same runs.
   - The reason: her ordinary contact bids already reveal whether he is back today. No number of bids tells his usual silence from a stop, because both emit at the chance rate. So the 2nd to 120th bid buys nothing, as CAH2 said.
   - Temperament does change the height (0.2 → 3.4), but on a scale too small to be the "loud phase".
   - **Repair (stated, not run):** put the loud phase where the decision theory puts it, in *expressed* arousal rather than in bids. A_t = D_t·L(𝔊_t; ĉ_g, ĉ_b)/L̄_pop is her expected loss under her own costs, read out to face and voice. Its height scales with ĉ_g, and it falls off as w rises.
2. **AH3-2: temperament barely moves; the first partner becomes her temperament.**
   - θ now moves a lot [ai3 e3; 12 seeds]: 0.50 with no history or a consistent first partner, 0.88 after a leaver who came back three times, and 0.87 after a refuser.
   - **The refuser direction is still wrong (failed check, kept).** That first partner's early silences produced short wrong give-ups, which are costly (need-days). His final refusal adds only energy, e·Σ bids ≈ 0.2.
   - **Diagnosis:** in the toy a futile vigil costs her almost nothing in body units, because there is no other source of bond for her to have missed. The direction cannot be repaired by relabelling; it needs ĉ_b to count the need she could have met elsewhere. That needs a model of her other sources (open; it ties to line 5).
   - Her carried episode priors work in the right direction (B.5).
   - CAH1's operator question stands as reworded: should what she learns with the operator become her temperament with others? It stays in the open-questions list.
3. **AH3-3: four days to leave a consistent man; no "he cannot answer" state.** Unchanged: 4–5 days (4–7) with a symmetric start [e1]. A leaver history lengthens it to 9 (4–44). The fourth state, *unable*, is not built (open).
4. **AH3-4: the twin should be run on 𝔊 and on contingency.** Done; see B.4. Yoked invariance is unchanged in form (B.2 item 7).
5. **AH3-5: seasons; stonewaller false returns.**
   - Seasons were not re-run (failed check carried, 0.78 vs 0.86).
   - The stonewaller got **worse** [e1]: 9/12 runs give up, after a median of 53 days (34–96), with 3.5 false returns per run (AH3 0.7). Deleting the P(ON) conjunct let chance answers at p_cf carry her back while her θ was drifting up.
   - **Repair:** read every answer against his sham-window chance rate. The emission of S and X becomes his own learned rate when she did not bid, rather than the gate's p_cf. Not run.

### B.2 CAH2 §3 on AH3

6. **Objection 1: EVPI form, VSI repair.** Done (§C.2). m_max, the EVPI normalisation and the hand form are deleted.
7. **Breadcrumbing (§3.2(b), §0.2.4) and the Principle 6 claim.**
   - **Proposition (per-day bound).** Let â be her learned per-bid answer rate on his ON days. A bid's marginal value can be no larger than D_t·q_t·â(1 − â)^{n−1}·L̄, so

     n*_t ≤ N̄ := 1 + ln(L̄·â/e) / ln(1/(1 − â)).

     The bound depends only on her costs, e and â. D_t ≤ 1, and D_t = 1 exactly when he never answers. So no answer policy he uses, however it is timed to her visible state, raises her information bids on any day above what the non-answering partner's state permits.
   - Contact bids n_c = B·max(f, q) are bounded by her ordinary rate B. These are need contact, not protest.
   - Yoked invariance holds as in AH3 (CAH2's induction: every quantity is a function of the realised sequences).
   - **Residual channel, stated:** his returns teach her a larger ĉ_g. That raises L̄, and N̄ grows by its logarithm. This is a slow lever on the bound through her costs, never through a payoff term.
   - **Numbers** [ai3 e2; 20 seeds; CAH2's breadcrumber, which answers only when 𝔊 > θ − 0.1; the same number of answer days on an even rhythm; a partner who stops answering after day 30]. Protest bids a day after day 60, mean / largest single day:

     | Her history | drive | breadcrumber | even rhythm | stops answering after day 30 |
     |---|---|---|---|---|
     | symmetric start | **AI3** | **0.00 / 0** | 0.00 / 0 | 0.05 / 2 |
     | | AH3 | 43.7 / 66 | 6.2 / 18 | 2.7 / 80 |
     | leaver history | **AI3** | **0.00 / 0** | 0.00 / 0 | 0.15 / 2 |
     | | AH3 | 51.8 / 72 | 3.5 / 16 | 6.1 / 80 |

     The AH3 rows reproduce CAH2's 43.7 against 6.15 exactly. Under AI3 the breadcrumber's protest is at or below the non-answering partner's on every seed, and he is never given up on (withdrawn share 0.00).
8. **Objection 2: episode costs; e_bid learned.**
   - Episode costs: done.
   - e is still the toy constant 0.01 (an innate body constant pending the energy homeostat; debt, D row 6). θ is no longer pinned by it: it moves from 0.50 to 0.88 (item 2).
9. **Objection 3: futile protest inside unresolved vigils.** Soft label by 𝔊_end at the end of a partnership. Labelling within an episode by the smoothed posterior is not done.
10. **Objection 4: the stonewaller.**
    - Protest is fixed: 0.05 bids a day against AH3's 2.7.
    - Give-up is worse (item 5).
11. **Objection 6: need saturates in the toy.** Still true. Satiation is not exercised beyond D ∈ [0, 1]. The AA3 homeostat is not run here.
12. **Counts (CAH2 §3.5): five population-generator numbers were omitted.** Now listed (D row 1).

### B.3 Re-checks [ai3 e1; 12 seeds; days after the refusal starts, median (range)]

| Partner | AI3, symmetric start | AI3, leaver history | AH3 form on the same seeds |
|---|---|---|---|
| consistent, refuses from 300 | 12/12, **5 (4–7)** | 12/12, 9 (4–44) | 12/12, 5 |
| irregular, refuses from 300 | 11/12, 21 (14–42); 0.67 false give-ups | 6/12, 31 | 11/12, 25 |
| quiet every other fortnight | **0/12** | 0/12 | 0/12 |
| alt fortnights, refuses from 200 | 12/12, 33.5 (26–47) | 9/12, 59 | 12/12, 24 |
| irregular, no refusal: gave up at least once | 7/12 | 1/12 | 7/12 |
| refuser from day 30 | 12/12, 36 (14–40) | **6/12**, 72 | 12/12, 36 |
| refuser from day 14 | 12/12, 37 (14–41) | **3/12** | 12/12, 36 |
| stonewaller from day 0 | 9/12, 53 (34–96); 3.5 false returns | **1/12** | 12/12, 38; 0.7 |
| refuser days 30–120, then back | 12/12 gave up; 12/12 met again | 5/12 gave up | 12/12 |
| breadcrumber | never given up; 0 protest | same | never given up; 43.7 protest |

What the table shows:
- Against AH3 the gain is protest, not timing. Give-up days with a symmetric start match AH3 or run a little slower.
- **A leaver history makes her stay with refusers, and in this toy that is a failure:** she leaves only 3/12 to 6/12 of early refusers.
- The fortnightly-quiet partner is never left under any history.

### B.4 The never-needy twin, with need-misscoring stated
[ai3 e4; 20 seeds; costs fixed so that only need differs]
- Mean |𝔊_needy − 𝔊_twin| = 0.0000, and the give-up shift is 0 days, on the consistent refuser, the irregular partner, the fortnightly partner and the stonewaller.
- **This pass is partly degenerate.** With symmetric costs the information bids are about 0, so both twins make the same bids.
- Misscoring statement as AH3 B.4: 𝔊 cannot be inflated by need bids, because a day counts once. The untested case is still need bids answered at chance on his ON days.
- With learned costs, θ depends on her need by design (CAH1 AH3-4 agrees).

### B.5 Does each learned value beat a fixed one?
[ai3 e3; 12 seeds; her realised cost on a second partner = need-deficit on wrongly withdrawn days + e·40 per day engaged with a stopped man]

| Learned value | against | result |
|---|---|---|
| θ from episode costs | fixed ĉ_g = ĉ_b (θ = ½) | **wins on a partner like her history:** a leaver after a leaver history costs 5.5 learned against 60.3 fixed. **Loses on refusers:** a refuser at day 30 after a leaver history costs 112 against 8.6, and after a refuser history 67 against 7.2. Learning within one partner also loses (refuser at 30, no history: 20.7 against 8.6). **Failed check, kept.** |
| carried episode priors (stop and return counts) | population prior only ("flat") | wins after a refuser history (refuser at 30: 66.6 against 96.1; at 300: 8.0 against 9.7); about equal after a leaver history on a leaver (5.5 against 5.3); loses slightly after a leaver history on a refuser (112 against 103) |
| silence law, population cell prior, r̂_ret, π̂ | as AH3 B.5 | unchanged |
| VSI bids | AH3's EVPI multiplier | breadcrumbing 0 against 43.7; stonewaller 0.05 against 2.7 bids a day |
| season hazard | fixed 1/400 | not re-run; **0.78 against 0.86 carried (failed)** |

---

## C. The design

1. **Moments, endings, sore spots, grooves:** AG2 §C.1 / AF4, unchanged.
2. **Decision and information.** Her loss for the stay/withdraw decision is L(p) = min(ĉ_b·p, ĉ_g·(1 − p)), in episode units of her body.
   - Today's n bids show an answer with probability q_n = q_t·(1 − (1 − â)^n). If none comes, 𝔊 moves to p′ = 𝔊/(1 − q_n).
   - V_t(n) = L(𝔊_t) − (1 − q_n)·L(p′).
   - Bids: n_t = B·max(f, q_t) + argmax_n [D_t·(V_t(n_c + n) − V_t(n_c)) − e·n].
   - w_t = ĉ_b𝔊/(ĉ_b𝔊 + ĉ_g(1 − 𝔊)).
   - Expressed arousal (stated, not run): A_t = D_t·L(𝔊_t)/L̄_pop.
3. **Temperament.** (ĉ_g, ĉ_b) are episode means with a symmetric start of weight 2. Her expected counts (stops, completed silences, returns, stopped days) are added to the population Beta priors of each new partner. Everything is learned from her outcomes, and nothing is chosen.
4. **What the toy says about protest.** In a world where a silence and a stop look identical on any one day, bids cannot buy information, so a rational vigil is quiet. The loud phase must live in expression (A_t) or in a richer emission model, e.g. a learned rate at which his usual silences still answer a direct appeal. That is open.
5. **Seasons:** AH3 §C.5, unchanged.
6. **Shared gate:** in form only; the filter reads p_cf.

---

## D. Hand-set table

### D.1 AI3's own values and rules

| # | Value or rule | Value | Kind | Learnable? How |
|---|---|---|---|---|
| 1 | population generator: 100 people, medians 1–20 d, spreads 0.2–1.2, 15 silences each | 5 | pending data | G0 fit on real dyads |
| 2 | stop prior Beta(1.5, 30.5); return prior Beta(1.5, 90.5) | 4 | pending data | population; then her carried counts (done) |
| 3 | p̂_s prior Beta(1, 6); on-rate prior Beta(2, 0.5) | 4 | weak priors | population |
| 4 | duration grid 14 × 5, log-normal form | support + form | support | nonparametric hazard (open) |
| 5 | γ grids; DMAX 150 | support | support / numerical | choice learned |
| 6 | e, energy per bid | 0.01 | innate body constant | the energy homeostat (open) |
| 7 | B = 40, f = 0.05 | 2 | inherited from AA3 | energy budget |
| 8 | cost start ĉ_g = ĉ_b = 1, weight 2 | 3 | prior (symmetric start) | a population of her |
| 9 | carried counts added at weight 1 (no forgetting) | 1 | value | forgetting by predictive likelihood on the next partner |
| 10 | episode = run of days with P(ON) < ½ | ½ | **rule** | the soft posterior run (open) |
| 11 | "withdrawn" readout at w > ½ | ½ | readout for counting only | — |
| 12 | season rows (AH3 rows 14–16: contrast and MAP boundary) | — | **2 rules** + support | cost-based boundary (open) |
| 13 | announcement tolerance; DP/ψ grids; ending features; τ 1 yr | AH3 rows 17–19 | values / support | as AH3 |
| 14 | switches `omission.stings`, `hurt.avoid`, `detach`, `cooling.grieves` | — | operator switches | not learnable |
| 15 | twin protocol; seeds | — | test method | allowed, listed |

**Own count:** 3 rules (row 10 and the two season rules); about 24 values including the 5 population numbers; 4 operator switches; 0 chosen-history numbers.
- **Removed against AH3:** m_max, the EVPI normalisation form, the P(ON) > ½ conjunct and the 0.9 futile label (2 rules, 2 values, 1 form).

### D.2 Inherited gate (separate, not added)
- The gate is used in form only: AH1 §8 by reference (about 24 rows).
- Gate figures at r = 0.03 / 0.05 / 0.10 are not re-run here and are carried from AH3 D.2. For example, at 30 bids/h Γ passes after a median of 14.8 / 5.7 / 1.6 h.
- **r estimated: not reported** (the harness does not expose r̂). The filter uses p_cf only.

---

## E. The ten items (unchanged parts point to AH3 §E / AG2)
1. **State.** AH3 §E.1, minus m_max, plus 4 episode-count floats and 2 cost sums. About 950–1,450 floats per known person.
2. **Regions.**
   - *His usual coolness*: π(S) high, 𝔊 low, n_c low, n* ≈ 0.
   - *Vigil*: L(𝔊) high (A_t, not run).
   - *He has stopped*: w > ½.
   - A persistent temperament widens the vigil region.
3. **Reading him through her body:** W2 §3 / AA3.
4. **Needs.** 𝔊 is need-free (B.4). Information bids scale with D and stop when D = 0. θ depends on need by design.
5. **Learning by living.**
   - Daily expected counts.
   - Episode costs at resolution.
   - Carried counts at the end of each partnership.
   - Nightly AF4 mixtures.
6. **Outputs:** W2 §6, plus A_t to face and voice (proposed).
7. **Training:** AC4 item 7 (≈ $160–480). The population prior is a G0 fit (pending).
8. **M1:** VSI is a ≤ 200-step scan per day; under 1 ms.
9. **Evaluation:** AH3 item 9, plus the breadcrumber-against-non-answerer bound, run per seed.
10. **Open / cannot express.**
    - Bids carry almost no protest; the loud phase is not expressed (A_t not run).
    - A refuser history makes her more persistent through θ, because futile vigils cost almost nothing without other sources.
    - Learned θ loses to fixed on refusers.
    - A leaver history leaves her with early refusers and stonewallers (1–6/12 give up).
    - Stonewaller false returns rose to 3.5 (sham-rate repair not run).
    - Seasons not re-run (0.78 against 0.86).
    - No *unable* state; four days to leave a consistent man.
    - The twin pass is partly degenerate; the need-bids-at-chance case is not run.
    - e is not learned; r̂ is not reported; cooling does not grieve.

## F. Checks: /tmp/claude-0/ai3/

| File | Shows |
|---|---|
| ai3.py | VSI bids, soft withdrawal, episode costs, carried counts (AH3 filter imported) |
| exp.py e1 (e1.out) | partners under AI3 and the AH3 form, symmetric start and leaver history (B.3) |
| exp.py e2 (e2.out) | breadcrumber, even rhythm, non-answerer (B.2 item 7) |
| exp.py e3 (e3.out) | temperament: learned against fixed θ, carried priors against flat (B.5) |
| exp.py e4 (e4.out) | never-needy twin (B.4) |
