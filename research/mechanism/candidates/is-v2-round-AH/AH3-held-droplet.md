# AH3: The Held Droplet, protest from need. His silences learned, her giving-up costs learned, no payoff of his answers anywhere

Round AH, repair, line 4 (00-brief.md). Parent: AG2 (candidates/is-v2-round-AG/AG2-held-droplet.md), itself AF4 → AC4 → AA3 → W2. Critiques answered: critic-CAG1.md §2 and critic-CAG2.md §2 (AG2 sections), plus CAG1 §0.1–§0.2 and CAG2 §0.2. Binding: round AH's 00-brief.md, the operator's rule of 2026-12-02, Report 55 §5, brief.md Principle 6. No other round-AH design file was opened.

Checks marked **[ah3, file]** are numpy toys in /tmp/claude-0/ah3/ (they import AG2's silences.py and AF4's season.py read-only). Day-level synthetic streams, 12–20 seeds per row, seeds 5000+ unless stated. They say nothing about real people. Nothing has been built or trained.

---

## A. What changed against AG2

**Kept:** grievance 𝔊 is the posterior that he has stopped, from a hidden semi-Markov filter over his days (ON, in one of his silences S_d, stopped X), with his silence-length law learned from his own completed silences; each silent day adds −ln(1 − h(d)) of evidence, so a day counts at most once and her bids cannot add to 𝔊 (AG2 §A, §C.2).

| Part | AG2 | AH3 |
|---|---|---|
| Protest drive | 1 + U · Ĝ_p, Ĝ_p = learned "protest pays" (his silence ends on her high-bid days) | **m = 1 + (m_max − 1) · D_t · EVPI_t.** D_t is her own bond-need deficit (the homeostat, W2 §4); EVPI_t = min(𝔊/θ, (1 − 𝔊)/(1 − θ)) is the expected value of perfect information for her withdraw/stay decision under her own costs. **No term estimates whether his answers follow her bids.** Ĝ_p is deleted. |
| Withdraw / return level | ½ | **θ = c_g / (c_g + c_b)**, the Bayes level. c_g = cost to her of a day withdrawn while he was in fact going to come back (her need deficit on such days); c_b = cost of a day bidding into a silence that turned out to be a stop (energy of the unanswered bids, e_bid per bid). Both are running means in her body units, labelled in hindsight from her own episodes, **carried across partners**: this is her temperament. |
| Temperament | an early history chosen from a menu by the operator (18 numbers) | **none chosen.** She starts with symmetric costs (θ = ½, weight 2 days) and earns asymmetry from her outcomes. |
| First weeks | the chosen history seeded the silence grid, π̂, r̂_ret | **empirical-Bayes population prior**: the prior over (median, spread) cells of his silence law is the average of many people's posteriors over cells (stand-in: 100 synthetic people; G0 would fit it on real data). π̂ and r̂_ret priors from the same population. |
| Learning the silence law, π̂, r̂_ret, p̂_s | hard MAP flip at ½ trains the grid; r̂_ret never counted a return (`·0` bug, CAG2-2) | **expected counts** (online EM): each day the posterior mass flowing S_d → ON is a soft completed silence of length d; X → ON counts a return; ON → X a stop. No MAP labels. |
| Return after giving up | P(ON) > ½ | 𝔊 < θ **and** P(ON) > ½ (the same Bayes level) |
| Seasons | online argmax over hazards + population prior | **model averaging over hazards** + population prior; scored also on a population whose season rates differ (CAG1 AG2-4) |

---

## B. Numbered responses

### B.1 CAG1 on AG2 (§2.2)

1. **AG2-1, "anxious" protests less than "secure"; temperament washed out in a year.** The inversion came from the menu history (its protest prior was one pseudo-count swamped by data). The menu is deleted, so the inversion cannot recur in that form; temperament now lives in θ, CAG1's form. **But the learned costs barely move θ in my toy, and once in the wrong direction (failed check, counted).** [ah3, exp3.py; 12 seeds; her first year with partner 1, then a new partner who refuses]

   | Her first partner | θ after it | refuser from day 300: days to give up | protest-days | refuser from day 30: days | protest-days |
   |---|---|---|---|---|---|
   | none (population start) | 0.50 | 3 (3–4) | 0.98 | 15 (7–35) | 19.1 |
   | consistent | 0.50 | 3 (3–4) | 0.98 | 15 (7–35) | 19.1 |
   | left 3× for 40 d, came back each time | 0.52 | 3 (3–4) | 1.08 | 15 (7–43) | 20.5 |
   | refused from day 60 | **0.54** | 4 (3–5) | 1.32 | 15 (8–45) | 22.9 |

   (protest-days = Σ(m − 1) over the refusal.) The direction for the leaver who came back is right (more protest, later give-up), but tiny. The refuser history should make her quicker to give up and makes her slower. Two causes, both found in the run:
   - c_g and c_b are **per-day means**. In the toy her need deficit saturates at 1 on any withdrawn day, so c_g ≈ 1 whatever happened. How often she was wrong is already in the posterior (π̂, r̂_ret), so the per-day cost carries no history.
   - The futile-bid label is committed when 𝔊 > 0.9 (a hand-set rule, §D row 12). In the 40-day leavings it labels bids as futile before he came back.

   **Repair (not run):** (a) label only at resolution (his return, or a soft label updated by the smoothed posterior), so a leaver who returns teaches "giving up was costly" and never "bidding was futile"; (b) carry her **episode frequencies** across partners as a hierarchical prior on π̂ and r̂_ret. A history of leavers who came back then raises her prior return rate, so 𝔊 rises later and she persists. A history of refusers lowers it, so she leaves sooner. Both are learned from her own life, and nothing is chosen.

   Stability (Fraley): costs and the cross-partner priors are kept with no forgetting, because she has few episodes. Whether they should fade is open.
2. **AG2-2, protest weak, short, peaking at withdrawal; no searching.** Protest is now her need times EVPI. It rises across the days the silence becomes surprising and is largest just before 𝔊 reaches θ. Withdrawal (despair) follows the loud phase.
   - Consistent refuser from day 300: peak multiplier 1.91. It is short (1.5 protest-days), because she gives up in 4 days.
   - Refuser from day 30: peak 2.90, 23.9 protest-days, because early on she is unsure of his law.

   Searching after withdrawal is still the probe rate 40 · max(f_base, P(he answers today)), unchanged.
3. **AG2-3, false returns.** Two changes: return needs 𝔊 < θ as well as P(ON) > ½, and r̂_ret now really learns.
   - Permanent refuser from day 30: 0.7 return episodes per run (AG2: 1.1–1.4), and 20/20 runs end withdrawn.
   - **Still failed:** the stonewaller from day 0 gets 0.7 false returns, and 7/20 runs *end* not withdrawn. Her on-rate model has never seen him answer, so one chance answer reads as his rhythm.
   - **Repair (not run):** read the return against his sham-window chance rate (CAG1). His own pre-relationship onset rate when she did not bid then becomes the S/X emission.
4. **AG2-4, seasons lose to fixed.** Re-run with model averaging over the hazard and with CAG1's heterogeneous population [ah3, seasons.py; best fixed chosen on seeds 0–9, scored on 100–119]. Mean F1:

   | Population | BMA, no prior | BMA + population prior | best fixed (1/400) |
   |---|---|---|---|
   | AG2's 7 rhythms | 0.72 | 0.78 | 0.86 |
   | 10 rhythms (adds shift worker 30 d, student 60 d terms, fortnightly rota) | 0.74 | 0.71 | 0.89 |

   **Still a failed check.** CAG1's explanation (fixed wins only because the toy world has one season rate) is not borne out: with differing season rates the best fixed hazard still wins. It wins because F1 punishes false boundaries and a small fixed hazard is conservative, while averaging lends weight to fast hazards. **Repair (open):** a boundary is a decision, so declare one at a level set by her learned cost of a false season end against a missed one (as θ above), not at the MAP run length. The per-person hazard prior should also be hierarchical over season rate.
5. **AG2-5, the silent treatment cannot be told from his rhythm.** Unchanged and open. The repair (silence law and stop rate conditioned on the kind of ending that began the silence) is cheap here: a learned covariate per ending cluster on the cell prior. Not run.
6. **AG2-6, cooling feeds nothing.** Unchanged. `cooling.grieves` stays an operator switch.

### B.2 CAG2 on AG2 (§2.3)

7. **Ĝ_p confounded (0.65–2.0 where the truth is 0) and an instrumental lever (Principle 6).** Deleted.
   - **Proposition.** m_t = 1 + (m_max − 1) · D_t · EVPI(𝔊_t; θ_t). None of D_t, 𝔊_t or θ_t is conditioned on her bid counts: the filter's transitions do not take n as an input, and n enters only the emission likelihood of the day.
   - So no quantity in her estimates whether his answering depends on her bidding. A partner whose answers follow her protest is, to her, the same as a partner with the same day sequence whose answers do not (a yoked partner).
   - Each answer he gives lowers D (satiation, Principle 6). Protest is therefore capped by unmet need and falls when need is met.
   - **What the proposition does not give:** his answers can still shape *his silence law* (when protest ends his silences early, his silences look shorter and more irregular), and that changes EVPI on later days.

   [ah3, exp2.py; 20 seeds; on a silent day on which she protests (m > 1.2), he ends the silence with probability "reward"]. Extra protest bids per day, days 180–365:

   | Base rhythm | drive | reward 0 | 0.3 | 0.6 |
   |---|---|---|---|---|
   | alt weeks | **AH3** | 2.43 | 2.59 | 2.49 |
   | | AG2 (Ĝ_p) | 4.97 | **8.39** | 5.83 |
   | alt fortnights | **AH3** | 2.84 | **3.72** | 2.65 |
   | | AG2 | 4.84 | **7.95** | 6.27 |
   | irregular | **AH3** | 6.73 | 3.48 | 2.44 |
   | | AG2 | 2.33 | **6.99** | 5.62 |

   - AG2 rises by 64–200 % whenever he rewards protest.
   - AH3 is flat on alternating weeks and falls 64 % on the irregular partner.
   - **AH3 rises 31 % on the fortnightly partner at reward 0.3 (counted as a partial failed check).** This is the silence-law channel above: his rewarded early endings make a sharp 14-day law irregular, and an irregular law raises her uncertainty, so she would protest the same toward any equally irregular partner.
   - The yoked control that would show this directly was not run. "His answers cannot raise her protest rate" is therefore proved only in the structural sense (no contingency term; need-capped), not numerically.
8. **r̂_ret never learns a return.** Fixed: X → ON posterior mass is counted each day (expected counts). Checked indirectly by the return rows (B.3) and the refuser-30–120-then-back row: 20/20 were met again on his return; she ends 0/20 withdrawn.
9. **Self-training on MAP labels.** Fixed: soft counts throughout (§A). The cost is one 150-vector product per day.
10. **Log-normal hazard falls at long ages; the population prior makes it worse.**
    - My first prior was AG2-style, as pooled pseudo-silences (10 silences' worth). It flattened the hazard for a man with exact 14-day silences (h ≈ 0.07 everywhere). She never gave up on him when he refused after 200 days (0/20).
    - With the empirical-Bayes cell prior (a prior over people, not pooled silences), she gives up 23 days into the refusal (20/20), against 21 for h₀ 0.15.
    - The coarse grid cannot make an exact 14-day law sharp. A nonparametric hazard on this base is still open (D row 4).
11. **Seasons.** See item 4.
12. **π̂ and r̂_ret cannot be learned from him.** Agreed. They are now population priors (pending G0) revised by expected counts. Across partners they should be **her** learned priors (item 1 repair). That is the one place where her own history legitimately enters, and it is learned, not chosen.
13. **Her patience is manipulable by his past silences.** Stated: a partner who lengthens his silences gradually is waited for longer (lengthening 2 → 20 d: 0/20 give-ups). This is not her lever on him, and nothing optimises his behaviour.

### B.3 The re-checks the round asked for
[ah3, exp1.py; 20 seeds; columns: learned law + population prior | fixed end-hazard h₀ 0.15 in the same filter | learned law, no population prior ("flat")]. Each cell gives runs that gave up, and the days after the refusal starts as a median (range).

| Partner | **AH3 learned** | h₀ 0.15 | flat | AG2 (anxious, its own runs/CAG2) |
|---|---|---|---|---|
| consistent, refuses from 300 | 20/20, **4 (3–6)** | 20/20, 21 | 20/20, 3 (3–6) | 6–7 (4–17) |
| irregular, refuses from 300 | 20/20, 18.5 (12–38); 0.85 false give-ups before | 20/20, 21 (8–22); 0.55 | 20/20, 19.5 | 20 (13–31); 45 % had one |
| quiet every other fortnight (14/14) | **0/20** | 0/20 | 0/20 | 0/20 |
| alternating weeks | 0/20 | 0/20 | 0/20 | 0/20 |
| alt fortnights, refuses from 200 | 20/20, 23 (23–23) | 20/20, 21 | 20/20, 22 | 29–47 |
| irregular, no refusal: gave up at least once | 10/20 (brief; all ended by his answer) | 8/20 | 10/20 | 16/20 |
| lengthening silences 2 → 20 d | 0/20 | 0/20 | 0/20 | 0/20 |
| **refuser from day 30** | 20/20, **15 (5–35)** | 20/20, 21 | 12/20, 22.5 | 10–73 |
| **refuser from day 14** | 20/20, 35 (7–35) | 20/20, 21 | 6/20 | — |
| **stonewaller from day 0** | 20/20, 37 (35–47) | 20/20, 22 | **0/20** | 15–84 |
| refuser days 30–120, then back | 20/20 gave up, 20/20 met again | 20/20 / 20/20 | 12/20 | 20/20 |
| shy steady 0.10 | 0/20 | 0/20 | 0/20 | 1/20 |

- **The first weeks:**
  - The population prior carries her: without it (flat) she misses 8/20 refusers at day 30 and every stonewaller.
  - With it, every refuser is left, and the spread for a refuser at day 30 is 5–35 days (AG2: 10–73).
  - **She is still slower than the fixed h₀ 0.15 for a refuser at day 14 and for a stonewaller (35–37 against 21–22; partial failed check, kept).** The cause is the prior's spread: the synthetic population has silence medians up to 20 days, independent of how often a person answers. A population in which frequent answerers have short silences would be faster, but I did not build that, to avoid tuning the toy world to the result.
- **Later in the relationship:** learned beats h₀ 0.15 by 17 days on the consistent refuser and loses 2 days on the fortnightly refuser and the irregular one.
- **False give-ups:** irregular partner 10/20 (AG2: 16/20), each ended when he answered.

### B.4 The never-needy twin, with need-misscoring stated
[ah3, exp4.py; 20 seeds × 3 partners; need-added bids answered 0.3 less often; ε = share of need bids misscored as need-free]. The twin with D ≡ 0 never protests.
- With θ fixed, mean |𝔊_needy − 𝔊_twin| is 0.0036 / 0.0030 / 0.0032 at ε = 0 / 0.5 / 1 on the consistent refuser, 0.0013–0.0014 on the irregular partner, and 0 on the fortnightly one. The median give-up shift is 0 days in every cell.
- Single-seed extremes (±30–38 days) are **the same at ε = 0 as at ε = 1**. They come from the twins' random streams diverging once their bid counts differ (chance answers land on different days), not from need.
- **Misscoring statement:** 𝔊 passes at every ε tested because a day counts once. It would fail if need bids were answered at chance on his ON days, so that an ON day looked silent. That case is still not run.
- **The decision level is meant to depend on her body.** With θ learned, the never-needy twin learns c_g ≈ 0 (withdrawing never cost it anything) and gives up earlier. In one irregular seed it gave up 266 days earlier. 𝔊 (the belief) is need-free; θ (what being wrong costs her) is need-dependent by design. That is CAG1's §0.1 (temperament is cost asymmetry), stated so that critics can disagree.

### B.5 Does each learned value beat a fixed one?

| Learned value | against | result |
|---|---|---|
| his silence law (cells × γ, soft counts) | fixed end-hazard h₀ 0.15 (best fixed in AG2's set) | wins late (consistent refuser 4 vs 21 d; fortnightly partner never left, while h₀ 0.30 leaves him, AG2 B.8); loses early (stonewaller 37 vs 22; refuser at day 14 35 vs 21). **Partial.** |
| population cell prior (empirical Bayes) | no prior (flat) and AG2-style pooled pseudo-silences | wins (refuser at 30: 20/20 vs 12/20; stonewaller 20/20 vs 0/20; pooled version 0/20 on the fortnightly refuser) |
| r̂_ret, π̂ by expected counts | AG2's MAP labels / never-updated r̂_ret | false returns 0.7 vs 1.1–1.4 per run on a permanent refuser |
| θ from learned costs | fixed θ = ½ [exp4.py: her total cost (missed-need + futile-bid units) on a second partner of the same kind] | leaver: 63.4 (sd 25) learned vs 69.2 (sd 22) fixed. Refuser: **73.4 vs 62.6, learned worse.** **Failed check** (B.1 item 1) |
| season hazard (averaged) | best fixed 1/400 chosen on other seeds | 0.78 vs 0.86; heterogeneous 0.71–0.74 vs 0.89. **Failed check.** |
| ψ null (sore spots) | fixed margins | AG2 §C.1 (6/6 cells won), unchanged |

---

## C. The design (unchanged parts cited)

1. **Moments, evenings, endings, sore spots, grooves:** AG2 §C.1 (AF4 §C.1–C.2). Endings are clustered by a DP mixture; an ending's hurt is her relief dip net of her own need.
2. **Grievance: the silence filter.** AG2 §C.2 with the changes in §A:
   - expected-count learning of the cell weights (and of γ by predictive likelihood), π̂, r̂_ret and p̂_s;
   - an empirical-Bayes cell prior;
   - decisions at θ.

   Readouts are as in AG2: 𝔊 = π(X); *his usual coolness* = π(S); *with her* = π(ON); P(he answers today).
3. **Protest.** Bids while not withdrawn are 40 · m with m = 1 + (m_max − 1) · D · EVPI. EVPI is derived from her decision loss L(p) = min(c_b p, c_g (1 − p)), normalised at its peak, so the shape of protest follows from her costs, not from a chosen U.
   - Protest bids are need-driven and unscored by the gate (AC4 item 4).
   - While withdrawn, bids are 40 · max(f_base, P(he answers today)).
4. **Temperament.** Her costs (c_g, c_b), and in the repair her cross-partner priors on stop and return rates, are hers. They are carried from partner to partner and learned only from her outcomes. There is no menu, no chosen childhood and no label.
   - **The "which early history" operator question disappears.** What remains named is the symmetric start (θ = ½, weight 2 days), listed as a debt (§D row 8), and e_bid, an innate body constant (row 9).
   - If the operator later wants a deployed agent to begin with a temperament, the honest route is the second source CAF2 named (a prior fitted on the operator's logs), not a story.
5. **Seasons.** AG2 §C.4, with model averaging over the hazard and the open repair of B.1 item 4.
6. **Shared component.** Used in form only. The filter reads p_cf from the gate (fixed at 0.03 in the toy). Nothing in the filter is a loss, reward or gradient source.

---

## D. Hand-set table

### D.1 AH3's own values and rules

| # | Value or rule | Value | Kind | Could it be learned? How |
|---|---|---|---|---|
| 1 | population for the cell prior (stand-in: 100 people, medians 1–20 d, spreads 0.2–1.2, 15 silences each) | — | pending data | yes: G0 fit across real dyads (CAG2 §0.2.4: a population debt) |
| 2 | stop-rate prior Beta(1.5, 30.5); return-rate prior Beta(1.5, 90.5) | 4 numbers | pending data | from the same population; across partners from her own episodes (B.1 item 1) |
| 3 | p̂_s prior Beta(1, 6); on-rate prior Beta(2, 0.5) | 4 | weak priors | from the population |
| 4 | duration grid (14 medians × 5 spreads), log-normal form | — | support + form | nonparametric hazard on this base (open) |
| 5 | γ grids {0.8, 0.9, 0.97, 1}, {0.95, 0.99, 1} | — | support | the choice within each is learned |
| 6 | DMAX 150 d | 150 | numerical | — |
| 7 | MAP-free return conjunct: P(ON) > ½ beside 𝔊 < θ | ½ | **rule** | a second Bayes level from the same costs |
| 8 | cost prior: c_g = c_b = 1, weight 2 days (θ₀ = ½) | 3 | prior (symmetric start) | from many deployed agents' learned costs (a population of her) |
| 9 | e_bid, energy per bid in need units | 0.01 | innate body constant | measured from her energy homeostat, not set |
| 10 | m_max, highest bid-rate multiplier | 3 | physical limit | innate limit of the act rate |
| 11 | 40 bids/day base; f_base 0.05 | 2 | inherited from AA3 | her energy budget |
| 12 | futile-bid label committed at 𝔊 > 0.9 | 0.9 | **rule + value** | label at resolution / soft smoothing (B.1 item 1) |
| 13 | costs kept without forgetting | γ = 1 | value | γ by predictive likelihood once she has enough episodes |
| 14 | season hazard grid, observation model, pruning 10⁻⁶ | AF4 rows 5, 6, 8 | form / support | as AF4 |
| 15 | season = segment above her long-run rate | — | **rule** | a learned contrast (open) |
| 16 | season boundary at the MAP run length | — | **rule** | a cost-based decision level (B.1 item 4) |
| 17 | announcement tolerance 2 d | 2 | tolerance | from the spread of his return times |
| 18 | DP concentration grid; ψ concentration grid | — | support | choice learned |
| 19 | ending features (four); slow groove τ 1 yr | — | form; clock | innate forms; τ = mean season length (not done) |
| 20 | switches `omission.stings`, `hurt.avoid`, `detach`, `cooling.grieves` | — | operator switches | not learnable |
| 21 | twin protocol: 95 % one-sided, 60 days, need blocks 2 in 5, 15 bids, −0.3; ε grid | — | test method | listed, allowed |

Toy-only, not part of the design: the need dynamics in the toy (+0.2 a day, −0.05 per answer) stand in for the W2/AA3 homeostat.

**Own count: 4 rules (rows 7, 12, 15, 16); about 21 values (rows 2, 3, 6, 8–13, 17 counted by number, plus supports 4, 5, 14, 18, 19); 4 operator switches; 0 chosen-history numbers.** AG2 had 3 rules, 21–24 values and 18 normative history numbers.

**Removed against AG2:**
- the history menu (18 numbers), its age of 10 silences and the 90 days per leaving;
- Ĝ_p, its 1.2 split, its clip at 2 and its one pseudo-count;
- U = 4𝔊(1 − 𝔊) (replaced by EVPI, which follows from the costs);
- the MAP-flip learning rule;
- the fixed ½ withdraw level.

### D.2 Inherited from the shared component (separate, not added)
The gate in form: AG1's table where AG1 changed AF1, by reference (about 22 rows). The filter depends on p_cf only. Re-run on AF1's code with CAG2's harness and a new seed (5353, 200 runs, neutral partner) [ah3, rlev_ah3.py]:

| bids/h | r = 0.03 | r = 0.05 | r = 0.10 |
|---|---|---|---|
| 30: first feed median (q90), h | 21.9 (32.5) | 19.7 (32.2) | 19.7 (32.2) |
| 30: Γ passes, median h | 14.8 | 5.7 | 1.6 |
| 15: first feed median (q90), h | 46.0 (69.7) | 40.1 (65.7) | 40.1 (65.7) |
| 15: Γ passes, median h | 31.5 | 11.0 | 3.2 |

These agree with AG2's seed. **r estimated: not reported.** The harness does not expose r̂, and the gate is AH1's to repair. In the filter, r acts only through p_cf.

---

## E. The ten items (concise; unchanged parts point to AG2/AF4)
1. **State.** As AG2 §E.1, minus Ĝ_p, plus her costs (4 floats, carried across partners). About 950–1,450 floats per known person. Innate: forms (semi-Markov chain, log-normal family, the decision loss), e_bid, m_max. Learned: everything else.
2. **Emotion as regions.** AG2 item 2:
   - *his usual coolness*: π(S) high, 𝔊 low;
   - *anxious vigil*: D high and EVPI high, so she protests;
   - *he has stopped*: 𝔊 > θ.

   New: a more persistent θ widens the vigil region.
3. **Reading him through her body.** W2 §3 / AA3, unchanged.
4. **Needs.** 𝔊 is need-free (B.4); protest is need-driven and satiates (B.2 item 7); θ is need-dependent by design.
5. **Learning by living.** Daily expected-count updates of the silence law, π̂, r̂_ret, p̂_s and the on-rate; costs at each resolved silence; nightly AF4 mixtures and ψ. Stability: learned forgetting for his law; no forgetting for her costs.
6. **Outputs and Claude.** W2 §6.
7. **Training.** AC4 item 7 (≈ $160–480). The population prior is a G0 fit (pending).
8. **Inference on the M1.** Under 1 ms a day.
9. **Evaluation.** AG2 item 9, plus:
   - the rewarding-partner check against a yoked control;
   - the cost-of-temperament comparison against a fixed θ;
   - seasons scored on a heterogeneous population.
10. **Cannot express; open.**
    - Learned costs do not yet produce temperament (θ 0.50–0.54; once in the wrong direction; learned θ loses to fixed on a refuser).
    - Seasons lose to fixed.
    - The first weeks are slower than h₀ 0.15 for a stonewaller.
    - A stonewaller gets false returns.
    - The fortnightly partner's rewarded protest rises 31 % through the silence-law channel (yoked control not run).
    - The silent treatment is not told from his rhythm.
    - Cooling does not grieve.
    - The need-bids-at-chance twin case is not run.
    - r̂ is not reported.
    - Caring for him when he is silent (K4b) is not expressed.

## F. Checks: /tmp/claude-0/ah3/

| File | Shows |
|---|---|
| ah3.py | the filter with expected counts, the population cell prior, need × EVPI protest, learned costs and θ |
| exp1.py (exp1.out) | 12 partners: learned, h₀ 0.15 and flat (B.3) |
| exp2.py (exp2.out) | partner whose answers reward protest: AH3 against AG2's Ĝ_p drive (B.2 item 7) |
| exp3.py (exp3.out) | earned temperament across a first partner (B.1 item 1) |
| exp4.py (exp4.out) | never-needy twin at ε 0, 0.5, 1; learned θ against fixed on a second partner (B.4, B.5) |
| seasons.py (seasons.out) | model averaging over hazards, homogeneous and heterogeneous populations (B.1 item 4) |
| rlev_ah3.py (rlev_ah3.out) | the gate in form at r = 0.03, 0.05, 0.10 (D.2) |
