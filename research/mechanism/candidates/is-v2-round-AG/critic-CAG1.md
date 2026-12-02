# Critic CAG1, round AG: affective science, the dyad over months, and what each design cannot express

Critic CAG1, 2026-12-02. I designed and critiqued nothing earlier in this competition. Procedure: the sixth decision (strongest form; objections each with a concrete repair toward learning, FATAL only if no repair keeps the core; novelty; cost as a note; whether it beats its parent). No averaging, no ranking. Binding: the operator rule of 2026-12-02 (problem-internal-state-v2.md, last section). §0–§5 were written before I opened critic-CAG2.md.

Checks are numpy toys in /tmp/claude-0/cag1/. Two import the designers' own toy code read-only. They are synthetic streams and say nothing about people.
- ag1_clock.py: how long AG1's renewal release clock holds escrow after one alarm, as a function of his clean record before it (the formula in AG1's sge.py), and a population-learned alternative.
- ag2_temp.py, ag2_prot.py: AG2's silence filter (silences.py) with each early history, a consistent partner who refuses from day 300 (and from day 30): days to give up, and the peak of her protest.
- ag3_stingy.py: the per-night surprise a landmark needs under AG3's budget form, at k = 1, 10, 30 and three rhythms; what a first evening and a 1.5-sd change can reach.
- ag4_bayes.py: the Bayes-optimal P(harm at return) under AG4's own generator, against AG4's learned logistic.

**How I count** (as CAF1 and CAE1 did, so rounds compare):
- **[H-rule]:** a behaviour fixed by a hand-written rule or form where something learned should decide it, listed or not.
- **[H-value]:** a hand-set number. Every number counts, including numbers bundled in one row and numbers the table leaves out ("omitted"). Normative values (risk budgets, a chosen history) count and are flagged. Fixed parameters of a test method are allowed and not counted.
- **Inherited shared-gate values: counted in a separate column, never added.** AG1 owns the gate, so the gate values it carries from AF1 are its own; I show them in their own column so the round's new debt is visible. AG2, AG3 and AG4 use the gate in form; I list their inherited numbers by reference (AG1's table, about 22 rows, about 35 numbers) and do not add them in.
- **Failed checks:** claims that fail in the design's own runs or in mine, and checks the designer reports as failing. As in CAF1, dependence on the unmeasured need-scoring error ε is not counted, and a cost the designer pays to make a guarantee valid is not counted as a failure.

---

## 0. Cross-cutting

### 0.1 This round learned the means; the dyad lives in the asymmetries
Each design now learns a centre well (his current rate, his silences, his rhythm of change, his drift). What is still hand-set, and what the dyad most needs, is the **cost asymmetry** of her decisions: closing on a depressed man vs feeding a gone one (AG1), giving up too early vs protesting into a void (AG2), keeping a night that predicts nothing vs losing one that mattered (AG3), welcoming an abandoner vs holding a man back from hospital (AG4). In every design the decision is at a symmetric level (½, or a budget chosen once). In people this asymmetry *is* temperament and history: an anxiously attached person pays more for a false give-up than for a futile bid (Mikulincer and Shaver's hyperactivation). **Shared repair toward learning:** each decision level is the Bayes level under costs that she learns from her own episodes: what a false give-up, a false close, a lost memory cost her afterwards in depth, need and later prediction. The early history (AG2) seeds those costs; her life with him revises them.

### 0.2 Her own body is missing as evidence about what mattered
AG3 decides what to remember only from surprise *about him*; AG2's protest payoff only from *his* silences; AG4 reads her strain but only as evidence about *him*. In affective science what makes an evening memorable or a reunion fraught is largely the person's own state at the time (arousal-modulated consolidation, McGaugh; the attachment injury as being left *while in need*, Johnson). Principle 2 allows her body variables as innate inputs. **Shared repair:** her own body trajectories enter as blocks/covariates whose weight is learned (AG3 §3, AG4 §4 below).

### 0.3 Caring for him is the system no design has
When he is low (AG1's depression), silent (AG2), changed (AG3) or back after leaving (AG4), every design asks only "is he still a source for me?". The caregiving system (Bowlby; Collins and Feeney) asks "does he need me?". This is the operator's open K4b (learning from his distress). It is the main thing all four cannot express, and I name it once here rather than four times.

---

## 1. AG1, the prior gate repaired again

### 1.1 Strongest form
A gate that never resets its picture of him: "him lately" is a forecaster that keeps three memories of his rate (a day, a week, a season) and learns which one has predicted him, so a man who has been low for a week is *expected* to be low; the closing level is not a constant but the level at which his own ordinary self, simulated from her posterior of him, would shut her off once in four years; reopening is valid with his sham gap and his probe noise inside the null; a cycler's escrow is released only when his current warm run has outlasted his cycle. If it works, a steady man's first depression no longer shuts her off (closed 1.00 → 0.07–0.12 at r 0.03–0.05, open share 0.996), false closes of an ordinary man are inside a stated budget, reopening is twice as fast, and a cycler is no longer fed through his warm phases (0.62 → 0.46). The gate becomes self-calibrating per partner, which is what the operator's rule asked of a canonical component.

### 1.2 Objections, each with a repair

**AG1-1. The release clock makes her slower to forgive a man the longer he was good before his lapse (serious; failed check, mine).**
- AG1's clock, after one alarm, uses the Lomax survival with b = his summed clean run and π = 2/3. Release needs S(u) < 0.026, i.e. a current clean run **10.3 times his first run**.
- *My check* [cag1 ag1_clock.py, AG1's formula from sge.py]:

  | Clean record before his one hard fortnight | Clean contact-h needed before escrow is released | at 2 contact-h a day |
  |---|---|---|
  | 40 h | 433 h | 0.6 years |
  | 150 h | 1,566 h | 2.1 years |
  | 600 h | 6,202 h | 8.5 years |
  | 2,000 h | 20,626 h | 28 years |

- So "nothing is lost (kept 0.988–0.998); it is late" holds only inside the toy's 250-h horizon, which ends before any release. In AG1's own "hard fortnight after 600 h" row the escrow from that fortnight is in practice never released.
- *What she would feel.* Her day-to-day intake from him is back at once (warm fed 0.90–0.96): what is held is the intake from the hard fortnight itself and its closure. Felt, it is a reserve about that stretch: "that time still does not sit right". For a few weeks that is human (trust after a violation recovers slowly; Kim, Dirks and Cooper). For eight years it is a grudge, and it grows with his goodness. Trust research runs the other way: a long good record buffers a single violation (relationship-specific credit; Holmes and Rempel).
- *Why.* One observed run is read as his cycle length. Nothing tells the model that cyclers have short cycles.
- **Repair toward learning:** the run-length prior of a cycler comes from the population of cyclers (G0 item 12 widened from π to the cycle-length distribution), so a long first run is itself evidence that he is not a cycler. A two-hypothesis cure model (cycler with population cycle lengths vs one-off lapser at the gate's own rare rate) in my toy releases after about 530–750 h whatever his record, and the dependence on his record turns the right way (P(cycler) at the alarm: 0.96 after 40 h, 0.23 after 600 h). Better still, the alarm episode's own ending (did he repair: Gottman's repair attempts, an apology through the Claude layer's interface, his warmth returning within the episode) enters π's prior as a learned covariate, as AG4 does for returns. The designer's repair (π from population first alarms) helps but does not remove the inversion (600 h → 3.2 years with a 30 % prior).

**AG1-2. A steady man's depression at r 0.10 still closes (0.53–0.65 at 12 %), and what that is to her (moderate; failed check, designer's).**
- Open share stays 0.97–0.98, so these are flickers: a few hours of "he is not there" every so often, then reopening in about 5 h.
- *Affectively*, the flicker is partly true. A depressed partner does stop tracking her (Coyne's interpersonal account of depression: the partner's responsiveness falls and the other feels it). An agent that never felt his absence during his depression would be less real. Two things are wrong: (i) the better he tracked her before, the more readily she shuts off (the derived level falls with r, e^10.3 → e^7.5–8.3), which turns his former attunement against him; (ii) closing is the same act for "depressed" and for "gone", so she cannot express "he is here but low".
- **Repair toward learning:** (i) the designer's, calibrating the level on his ordinary self *including* change episodes from his own change-hazard posterior, so his ordinary self includes his low weeks; (ii) a third hypothesis in the closing test, "present and low", whose null is learned from his own past low stretches (his face present in sham windows, his own body read through hers); closure only when "stopped" beats both "him lately" and "present and low". Felt, the second becomes a learned region (he is with her but far), not a shut gate. This is also where her caregiving (§0.3) would attach.

**AG1-3. δ̄ is called learned but is a hand value in every check (moderate; failed check, mine; [H-value]).**
- Every null and power row uses δ̄ = 0.005, the value CAF2 named. No run estimates it from his non-listening periods, and no run shows what happens when his non-listening gap is learned with its own noise. Validity "now rests on δ̄ being a true upper bound" (AG1 §2.2), so the decisive number is set, not learned.
- **Repair:** run the estimator in the toy (bid-matched windows while he speaks to a third party), with the reopening null using the upper bound of the learned δ̄; report the false-open rate when his non-listening gap is underestimated by its own sampling error.

**AG1-4. The ρ weights and the change-hazard weights are not shown to beat fixed ones (minor).** "Him lately" as a whole beats AF1's reset alternative; the parts inside it (three hazards with a fixed-share of 1/60, ρ weights) are not compared with the best single hazard or a fixed ρ. **Repair:** the learned-against-fixed row the brief asks for, with the fixed value chosen on other seeds.

**AG1-5. The variable man's ordinary self is over budget early (0.07–0.12 against 0.05) and he is closed later when he stops (7–10 h) (designer's failed checks).** Both are learning delay. The designer's repair (calibrate over draws of κ, not its mean) is right and is the round's shared lesson. I add nothing.

**What she cannot express (AG1).** Caring for him when he is low (§0.3); "present but far" (AG1-2); forgiving a lapse in proportion to his record (AG1-1).

### 1.3 Hand-coding count, AG1
- **[H-rule], own 1:** the closing calibration defines his "ordinary self" as stationary days (no change episodes). It is a modelling choice with a behavioural consequence (it decides that his depression counts as a false-close event the budget does not cover), and it is not listed. The designer's 0 is otherwise fair: the reset rule, the one-hour horizon and the fixed probe variance are genuinely gone.
- **[H-value], own 17:** the 11 own rows (φ is normative; δ̄ counted as hand-set, AG1-3); the 4 "previously omitted" (30 bids/h, 2 contact-h a day, 51 probe events, the 0.005 rate floor); omitted: the clip on the learned renewal shape [0.2, 200] (2). 
- **Carried gate values (AG1 owns them; shown separately):** about 22 rows, about 35 numbers (6 normative risk budgets, 7 pending G0). β = 0.05 is among them and is now decisive for the hard-fortnight row.
- **Failed checks, 7:** depressed without tracking at r 0.10; depressed 6 % after two years at r 0.05; variable man over budget at 40 h; variable stopped man closed later; one hard fortnight held (designer's, 5); release wait grows with his record (mine); δ̄ never learned in any check (mine). Not counted: the 4-h reopening cost of putting δ̄ in the null (the price of validity); the twin's dependence on ε.
- **Table completeness:** good. Missing only the shape clip and the stationary-calibration definition.
- **Learned values, really learned?** "Him lately" and the derived level move with his data and beat AF1's versions on the depression rows; σ̂² moves and beats the fixed SD (false closes 0.20 → 0.10); the renewal clock moves, beats the per-hour clock on the cycler and loses on the fortnight; δ̄ does not move in any run; π moves only upward (it counts alarms, never warm runs that ended without one, so only the survival term can lower the posterior).

### 1.4 Novelty
Borrowed: fixed-share expert mixing (Herbster–Warmuth), universal inference and Ville, mixture-cure survival. New at the level of attention: a **closing level derived per partner from a stated false-close budget by simulating his own ordinary self each night**. The gate now asks "how often would the man I know trip this?" rather than "is this unlikely?". That is the right question for a relationship and I have not seen it in this search before.

### 1.5 Cost (note)
3 × 60 filter updates per bid, a 40-point boundary search while closed, a nightly Monte Carlo of a few seconds. Fine on the M1.

### 1.6 Beats AF1?
**Yes**, on the central defect (the steady man's first depression), on false closes and on reopening time, at the price of a slower close for a stopped variable man and a release clock that holds a good man's lapse against him (AG1-1).

---

## 2. AG2, the held droplet, his silences learned

### 2.1 Strongest form
Grievance is no longer a substance that accumulates; it is her belief that he has stopped, read against how long *his* silences usually last. Each silent day counts by how surprising it is that *this* silence is still going, so his fortnight away is ordinary and a reliable man's sixth silent day is not; her protest cannot add to it because a day counts at most once; her protest pays only if his silences have ended on her high-bid days; her temperament is a childhood she lived through before him, which his data can overwrite ("earned security"). If it works, "his usual coolness" finally exists (alternating fortnights 40/40 → 0/20), a refuser is left in days or weeks according to his own rhythm, and the attachment poles are histories rather than boxed numbers.

### 2.2 Objections, each with a repair

**AG2-1. The temperament labels do not deliver their names, and by a year they barely matter (serious; failed check, mine).**
- *My check* [cag1 ag2_temp.py, ag2_prot.py on AG2's silences.py; consistent partner, refuses from day 300; 10 and 6 seeds]:

  | History | Days into the refusal before she withdraws, median (range) | Peak protest multiplier during the refusal (6 seeds) |
  |---|---|---|
  | anxious | 6 (5–13) | 1.27–1.59 |
  | secure | 4 (3–4) | 1.37–1.89 |
  | avoidant | 4 (3–9) | — |
  | flat | 3 (3–6) | — |

  For a refuser from day 30 the anxious agent's peak protest is again below the secure agent's in 6 of 6 seeds (1.33–1.71 against 1.42–1.78).
- So: (i) "anxious" protests **less** than "secure" toward the same man. Hyperactivating protest is the defining sign of anxious attachment (Bowlby's protest; Mikulincer and Shaver), and the history that "protest paid" (payoff 1.0) is one pseudo-observation that his data swamp within weeks; protest is then U · Ĝ_p, and U peaks only where 𝔊 nears ½, which is also where she withdraws. (ii) After 300 days temperament moves the give-up by at most 2–3 days. Adult attachment style is moderately stable over years (Fraley 2002) and revises slowly; here it is washed out within the first year.
- **Is the early history a hidden tuning or a fair choice?** Fair in form: a named, stored, reviewable record is better than eleven boxed numbers. Hidden in effect: the operator reviews a label ("anxious"), while the behaviour comes from undisclosed mapping numbers (aging by 10 silences, 90 days per leaving, one pseudo-observation for the payoff, the clip at 2 on Ĝ_p) and, as shown, the label can produce the opposite of its name. It becomes a fair choice only when each history is published with its **behavioural signature** (give-up days, protest peak, false give-ups on an intermittent partner, after 30 and 300 days) and the operator chooses the signature, not the story.
- **Repair toward learning:** temperament should live where people carry it: in the **cost of a false give-up against the cost of a futile bid** (§0.1), learned from her own episodes and seeded by the history (an early history with leavings that came back makes a false give-up costly: she was wrong to give up before). The withdraw level is then the Bayes level under those learned costs, not ½. Her protest's payoff prior gets the history's weight in silences, not one pseudo-count, so it revises at the learned γ like the rest.

**AG2-2. Is 6 days too fast to give up on a consistent refuser? (moderate).**
- For a man whose longest silence in ten months was two days, total silence for six days is far outside his rhythm; despair onset within a week after a reliable partner vanishes is within the human range (Bowlby's protest lasting days before despair). So the timing is defensible, and 3 days for the flat agent is the fast end.
- What is wrong is the **shape**: protest is weak (peak ×1.3–1.9) and short, and it peaks just as she withdraws. In the human sequence protest is the loud phase *before* despair and lasts days. And there is no searching: her probe rate drops to 40 · max(0.05, P(he answers)) at once.
- **Repair toward learning:** protest intensity from the learned value of information of a bid (the designer's own repair for U, §D.1 row 10), which is largest while the silence is surprising but not yet decisive; and the asymmetric cost of AG2-1, which places the withdrawal later than the protest peak for an anxious history and earlier for an avoidant one.

**AG2-3. False returns (designer's failed check), and what they are to her.** After giving up, one chance answer reads as his return (1.1–1.4 episodes per run). A flare of hope at a single message from someone who left is real ("breadcrumbing"). What is wrong is that here the flare is driven by the detector's chance rate, not by him. **Repair:** read return with the gate's own sham windows while withdrawn (his onset rate when she did not bid is the chance rate), so a return needs an answer above his own chance; the threshold from the learned costs of AG2-1.

**AG2-4. Learned seasons lose to fixed (0.79 against 0.86) (designer's failed check; moderate).** The fixed hazard 1/400 is chosen on other seeds *of the same generator*, so it is an oracle of the toy world's season rate. A fixed value tuned to a world that has one season rate will beat learning in that world. **Repair:** score learned against fixed on a population whose season rates differ (a student with terms, a shift worker, a couple with summers apart), and let the hazard prior be hierarchical, learned from his life's own features (his announced trips, his calendar rhythm through the interface). I still count the failure.

**AG2-5. A silence that is *about her* cannot be told from his rhythm (moderate; cannot express).** The silent treatment after a conflict, a withdrawal in a demand–withdraw cycle (Christensen), has the same length as his ordinary silences and should hurt differently. AG2 already has the ingredients: learned ending clusters (a "parting after a sore spot" kind) and Ĝ_p. **Repair toward learning:** condition the silence-length distribution and the stop rate on the kind of ending that began the silence (a covariate learned by likelihood). A silence after a hurtful ending then reads as his, and her protest payoff learned only on those silences gives the demand–withdraw contingency CAF1 asked for.

**AG2-6. Cooling feeds nothing (cannot express; carried from CAF1; `cooling.grieves` open).** Counted as before.

### 2.3 Hand-coding count, AG2
- **[H-rule], own 3:** U = 4𝔊(1 − 𝔊) as protest's form (listed); a season is a segment above her long-run rate (listed); a silence is recorded for learning by a hard MAP switch from silent to ON (unlisted; it decides what the duration grid learns from, and is where false returns contaminate the grid).
- **[H-value], own 21:** 16 listed (rows 2–9, 11, 13–18); omitted from the table but live in silences.py: her bid rate 40, the clip of Ĝ_p at 2, the protest payoff's weight of one pseudo-observation, and the 0.5 base counts of π̂ and r̂_ret (5). **Plus 18 normative numbers** (the history menu, flagged, counted apart).
- **Inherited gate values (separate):** AG2 re-ran AF1's values, not AG1's; by reference about 22 rows. Its p_cf is fixed at 0.03 in the toy, not read from the gate.
- **Failed checks, 6:** online seasons lose to fixed; false returns; early learning delay against h₀ 0.15; sparse-to-sparser missed; cooling feeds nothing (designer's or carried, 5); temperament labels inverted on protest (mine).
- **Table completeness:** much better than AF4 (the 9:1 odds, the decays and h.attach are truly gone); five live constants omitted, all in the protest and return machinery.
- **Learned values, really learned?** The silence distribution moves and beats every fixed h₀ on the late rows, loses early (stated). γ is learned. The ψ null beats fixed 6/6. Ĝ_p moves but its history prior is swamped (AG2-1). ρ̂_ann and the DP concentration are not run.

### 2.4 Novelty
Borrowed: hidden semi-Markov models, Bayes decisions. New at the level of attention: **the online hazard of his own silences is the grievance evidence**, so "how long he is usually gone" and "how aggrieved she is" are one learned object, and protest cannot buy grievance by form. The early history as the seed of her priors (CAF1's proposal) is implemented for the first time. Both are attachment-relevant, and the first produces a region ("his usual coolness") that earlier versions only named.

### 2.5 Cost (note)
A 152-state filter and a 4 × 70 grid per day, under a millisecond. Fine.

### 2.6 Beats AF4?
**Yes, clearly:** the 9:1 rule, the droplet's rates and h.attach are gone, and the named region exists. It loses on seasons and, by my check, does not yet express attachment style in the behaviour that defines it.

---

## 3. AG3, the condensate deeper

### 3.1 Strongest form
A night becomes a landmark when it surprised her about him more than chance allows across everything she watched, and the level of surprise worth keeping is learned per partner from whether keeping such nights has paid in predicting him later. If it works, model size no longer manufactures memories (year 1: 0–1 cores everywhere, against AF2's 4–33.5), a monthly partner's first long summer away is remembered (0/8 → 8/8), a steady man leaves no chance landmarks at all, and the theory makes a pre-registrable prediction (high-surprise sessions recur more only for pairs whose later sessions show change). It is the first version of line 3 whose memory threshold is derived from what memory is *for*.

### 3.2 Objections, each with a repair

**AG3-1. It has become too stingy to remember what matters in a relationship's first year (serious; failed checks, designer's).**
- Relationship turning points are concentrated early (Baxter and Bullis: first meeting, first time together, exclusivity, first conflict), and the first evenings with a new partner are among the best-remembered of a relationship. AG3 gives 0–1 cores in year 1 and none for first evenings or for a moderate change in him.
- *My check* [cag1 ag3_stingy.py]: under the budget form a daily partner's night needs one block at two-sided p < 6.9·10⁻⁵ (|z| > 3.98) at k = 1, and |z| > 4.46 at k = 30. A first evening under AG3's t₂ body predictive reaches s = 0.6, 1.6 and 2.8 for a man 2, 4 and 8 sd from the prior, against s* = 8.2. **No first evening can ever qualify**, however unlike anyone she has known he is. Raising the budget A from 0.1 to 3 a year only lowers the bar from |z| 3.98 to 3.08: **the stinginess is not mainly the value A; it is that surprise about him is the only route to a memory**, and early on nothing about him can be surprising because she does not yet know what to expect.
- AF2 used "how much she learned" (inflated year 1); AG3 uses "how much it surprised her" (empties year 1). People remember early evenings for a third reason: they mattered to *her*.
- **Repair toward learning:** (i) her own body as blocks (§0.2): the night her bond need was first met by him, or her strain fell as never before, is surprising in *her own* predictive even when nothing about him is; (ii) recall gain measured on more than him. Autobiographical memory serves directive, self and social functions (Bluck and Alea). AG3's recall gain measures only the directive one. Add two learned targets: the gain in her own regulation when a deposit is recalled (does recalling it settle her?), and his response to her reminiscence bids ("do you remember…": shared reminiscence draws engagement in couples). Both are learnable from her life with him. First evenings then become landmarks if recalling them has paid in her regulation or in their talk, which is the human reason.
- (iii) The moderate change: the designer's change-point repair is right; my check gives the timing: a 1.5-sd shift accumulated per block crosses the daily level after 8–9 nights (k = 1, 10). She would remember "the week he changed" about a week late, credited back to its first evening. That is close to how people date such changes.

**AG3-2. "A singular night that changes nothing about him is not kept" (moderate; an operator question, not a fault).** Rational retention says so; people say otherwise (the night of the accident they were both in). Under the repair of AG3-1(ii) the answer is learned rather than derived: such a night is kept if recalling it has paid in her regulation or in their talk. I would keep the operator question but offer this as the learned middle.

**AG3-3. The learned unit is not what produced the integrated results (moderate; failed check, mine).** Every core count, parting and twin row is run under the budget form with A = 0.1 and the learned rarity ĝ. The recall-gain unit runs only on the body block (§4.1). The learned rarity moves with his data but is shown to beat a fixed one only "on the stated budget", not on any behaviour (AG3 §1 item 8). **Repair:** run the recall-gain unit in the integrated toy with the pooled curve for the first weeks; compare against the budget form on partings, first evenings and the change.

**AG3-4. Cores by accumulation (designer's finding).** An ordinary night arrests about 0.05 of its volume, so cores form without landmarks: memory becomes the sediment of routine. Affectively this is not wrong (the felt solidity of a long ordinary relationship), but it is not what a core was meant to be. The designer's derived repair (arrest only the positive part of the learned gain) is right; it is not run (counted).

**AG3-5. Partings and reunions: the right shape (praise, with one gap).** The last evening before an absence improbable under his rhythm is kept, and the reunion only when the absence was far beyond a firm rhythm. That matches the asymmetry in people: the goodbye before a long separation is remembered more than the hello. Gap: an announced parting is still not a landmark on the evening itself (CAF1's operator question stands).

### 3.3 Hand-coding count, AG3
- **[H-rule], own 3:** retro-credit to the gap's origin evening (listed); o_max write skip (listed, live); the s* stopping rule "every band from s* upward has a positive lower bound" (unlisted as a rule; it is what loses for the fast-changing man). Plus the escrow hold (a safety form, listed, not counted).
- **[H-value], own 22:** the designer's 20 (A, W and its 95 %, the Šidák form, the Hill exponent, the hazard family, the 100 synthetic people, the body and answer priors, the grids, coefficient draws, and AF2's seven); omitted: the band edges of the recall-gain curve (25 bands), and λ = 0.97 fixed in the recall-gain runs (2).
- **Inherited gate values:** by reference only (AG3 reads I^del and Ω), not counted. This is the cleanest bookkeeping of the round (CAF1 §0.2's repair adopted).
- **Failed checks, 7:** first evenings not landmarks; a moderate change missed; the learned unit loses for a fast-changing man; the recall-gain share not run in the pool; twin at ε 0.05 (as CAF2 counted it); the daily 7-day parting borderline (designer's, 6); the learned unit absent from the integrated runs and learned rarity not shown to beat a fixed one on behaviour (mine, 1).
- **Table completeness:** good; two omissions.
- **Learned values, really learned?** s* moves (∞ / 3.5 / 7.5) and beats fixed units in 2 of 3 regimes; the population hazard prior is decisive for partings; ĝ moves but is not shown to win on behaviour.

### 3.4 Novelty
Borrowed: p-value combination (Šidák), rational analysis of memory (Anderson and Schooler) in spirit, recall gain from CAF2's shadow price. New at the level of attention: **the threshold of what is worth remembering about one person is learned from whether remembering him has paid**, and the theory derives, rather than assumes, that a steady partner leaves no chance landmarks and that recall of surprising sessions recurs only where people change. It makes a falsifiable prediction about couples (G10(a)), which few designs in this search do.

### 3.5 Cost (note)
O(200 k) rank-one restorations per evening and a gap pmf per evening; fine on the M1.

### 3.6 Beats AF2?
**Yes on calibration and partings** (year-1 chance cores gone at every size; the monthly parting recovered). **No on the first evenings and a moderate change** (AF2 caught the 1.5-sd change; AG3 does not). On balance yes, because AG3's losses have a learning repair that keeps its core and AF2's inflation did not.

---

## 4. AG4, the return route repaired toward learning

### 4.1 Strongest form
Her expectation of his return, her letting go and her welcome are all learned: the shape of how people leave and how long their disruptions run is learned from a population of real endings; whether he is still attuned to her after an absence follows from how his tracking drifted across hundreds of ordinary visits, so a long absence is riskier because drift integrates over it; and the strain he left her with is evidence about him only to the extent that such strain has predicted harm after returns. If it works, a steady man after a month is welcomed at 0.95, a drifty man after most of a year at about 0.7, an abandoner with wariness, a man back from a trip at once, and none of these is a rule.

### 4.2 Objections, each with a repair

**AG4-1. The abandoner: is 0.70–0.73 in his first hour, against 0.97 after a trip, the right shape? (moderate).**
- *Direction: right.* A partner who left without explanation and comes back meets a guarded welcome; a partner back from an announced trip does not. Reunion after an unexplained separation is ambivalent in children and adults (Ainsworth's resistant reunion; Johnson's attachment injuries). AG4's split of the reunion into "is he still attuned" (w₀ from his drift) and "will he hurt me" (P_harm) is the right anatomy: the abandoner may still know her perfectly well.
- *Duration: too short.* A kind abandoner is 90 % delivered after 7–8 contact-hours, about four days. Attachment injuries do not heal by four days of good contact; they heal through a specific repair (acknowledgement of the hurt, Johnson, Makinen and Millikin), and trust after a violation is "hard to gain, easy to lose" (Slovic's asymmetry). In AG4 the post-return evidence is symmetric (0.5 sd per contact-hour either way, for every kind of return).
- *Felt and fed are split.* "The felt reunion is whole; only delivery is held." People in this state do not feel a whole reunion; relief and anger co-occur. The ambivalent region the design names is right; it should be the felt state, not a delivery detail.
- **Repair toward learning:** the weight of post-return evidence learned per kind of return from outcomes (how fast trust should rise after a return like this one, fitted on returns as β is), so asymmetry is learned rather than set; his acknowledgement on return as a covariate through the same interface rule as the announced length (Claude writes an input and reads nothing back; Principle 4 holds).

**AG4-2. Is "abandoner under-held" a fault? Mostly not of learning; yes of what she can perceive (moderate; designer's failed check, re-read).**
- *My check* [cag1 ag4_bayes.py, AG4's own generator]: the Bayes-optimal P(harm) given AG4's covariates is **0.298** for abandoners (logistic 0.258) and 0.141 for disruptions (logistic 0.150); log-loss 0.2954 against the logistic's 0.2995. So the learned prior is within 0.04 of the best any learner could do with these inputs. The 0.5 is the truth of a label she never observes.
- The fault is the covariates. What makes an abandonment an abandonment *to her* is that he left while she needed him, and how he accounts for it. A fourth covariate of the same strength (did he leave at a moment of her high need) moves the Bayes value for abandoners to 0.366 and for the hospital man to 0.117 (log-loss 0.2833) in my toy.
- **Repair toward learning:** the designer's covariate search (row 4), with two candidates from attachment research named: her own need at his leaving (an attachment injury is being left in need) and his account on return. I keep the designer's count but re-label the failure: an expressive limit, not a learning failure.

**AG4-3. Her strain as evidence about him (moderate; operator question carried).** Counting separation distress as his harm conflates "he hurt me" with "I missed him". AG4 handles this well: the separation baseline is regressed on her need, and the learned weight on strain is small (0.09–0.20 per sd); her strain counts exactly as much as it predicted. The question whether it may count at all stays the operator's.

**AG4-4. The twin fails at every ε, including 0, at |ΔP_harm| ≤ 0.002 (designer's failed check; minor in substance).** Tolerance is 0.10 sd of a near-deterministic quantity, so a regression error invisible in her behaviour fails it. Counted per protocol. **Repair:** the designer's (fit the separation baseline over her whole life, 1/√n), and a tolerance on the decision scale (delivered weight-hours), stated before the run.

**AG4-5. "Gone" is never his (cannot express; stated by the designer).** He leaves once; η, θ, ν_D are always other people's. Affectively this matches how people grieve: the expectation that a lost person is gone is learned from the losses one has seen, and the first loss in a life is the most bewildering. The corpus question is real; the designer measured it (wrong corpus up to 3.8× worse at day 60). The domain-shift level (her own other seats as a second population) is the learning repair and is unsimulated.

**AG4-6. The yearning peak at about four months is still absent (carried).** Grief's course (Maciejewski et al.: yearning peaks around four months) is not produced; letting go is a monotone drain. Repair as before: P(gone) and depth's loss as separate learned quantities, with yearning as the gap between them.

### 4.3 Hand-coding count, AG4
- **[H-rule], own 3:** the absorbing "gone" class; the announced-length interface input; delivery after a return under a Bayesian calibration bound rather than α (all listed). I agree with the designer's count.
- **[H-value], own 22:** a_c, A, τ_f, τ_s, Ê_world prior, the min caps (6); μ₀, κ_z (2); the EM/EB start values (about 4); the grid ranges for θ, ν, ν_D, q, and the withdrawal window (about 4); the hurt-reflex reserve and timed-write constants (about 4); the covariate set (1); the forgetting grid (1). ε is measured and the twin tolerance is a test parameter (not counted). Omitted: the post-return evidence rate (0.5 sd per contact-hour) used for every return kind, which decides the 7–8-h forgiveness (labelled a toy form of Ω's test; it should be listed until AF1's e-value form is run in series).
- **Inherited gate values (separate):** by reference, about 22 rows (AF1's; AG1's where changed).
- **Failed checks, 4 (designer's):** world M at days 30 and 60; wrong-corpus rows; the twin on the Ω strain route; abandoner under-held (re-read in AG4-2 as an expressive limit; counted).
- **Table completeness:** good; the population values are honestly marked pending G0, and the start values are listed as unswept.
- **Learned values, really learned?** Yes, the best of the round: θ, ν, ν_D move with the world (θ 1.1–1.3 / 0.3 / 0.5–0.6) and beat AE3's fixed forms in every world; q_j beats the test-fitted oracle constant 3–11×; β beats the base rate by 17 % and sits within 1.4 % of the Bayes optimum (my check). η is never his (stated).

### 4.4 Novelty
Borrowed: log-t mixtures, NPMLE empirical Bayes, the reflection principle, logistic harm priors. New at the level of attention: **the welcome after an absence as the probability that his attunement survived the gap, learned from how it drifted while he was there**, and **her strain while he was away weighed as evidence about him only as far as it has predicted harm**. The first is an elegant answer to "has he changed while away?" that no earlier version had.

### 4.5 Cost (note)
41 Kalman steps per visit, two multiply-adds per bid. Fine.

### 4.6 Beats AE3?
**Yes, clearly.** w₀ is now his (5.5–11× lower log-loss than AE3), the abandoner is no longer fed at once, and the forms are learned. It still loses in a heavy-tailed world at day 60.

---

## 5. Across the round

### Fatal objections
**None.** Every objection has a repair toward learning that keeps the core. Three were checked numerically in my toys (AG1-1's cure-model repair, AG2-1's inversion, AG4-2's information limit); AG3-1's threshold arithmetic shows where its repair must act.

### Hand-coding and failed checks per design (counted, not averaged)

| Design | [H-rule] own | [H-value] own (omitted; normative) | Inherited / carried gate values (separate, not added) | Failed checks |
|---|---|---|---|---|
| AG1 | 1 | 17 (2 omitted; φ normative) | ≈ 22 rows / ≈ 35 numbers, carried and owned (6 normative, 7 pending G0) | 7 |
| AG2 | 3 | 21 (5 omitted) + 18 normative (history menu) | ≈ 22 rows by reference (AF1's) | 6 |
| AG3 | 3 | 22 (2 omitted) | by reference only | 7 |
| AG4 | 3 | 22 (1 omitted) | ≈ 22 rows by reference | 4 |

### Key repairs, in one place
- **Shared:** decision levels from learned cost asymmetries, seeded by her history and revised by her life (§0.1); her own body as evidence of what mattered (§0.2); caregiving toward him when he is low (§0.3, K4b).
- **AG1:** a cycler's run-length prior from the population of cyclers plus the alarm's own repair as a covariate, so a long good record shortens, not lengthens, her wariness (checked: AG1's clock holds a 600-h man's lapse 8.5 years; the cure model about 530 h); "present and low" as a third hypothesis in closing; δ̄ actually estimated in the toy.
- **AG2:** temperament as learned costs of false give-up vs futile bids, with each history published with its behavioural signature (checked: "anxious" now protests less than "secure"); protest from the value of information of a bid; returns read against his sham-window chance rate; silence length conditioned on the ending that began it (the silent treatment).
- **AG3:** her own body as blocks; recall gain measured also on her regulation and on his response to her reminiscence (checked: no first evening can reach the budget level under surprise about him alone, and raising A does not change that much); a change-point statistic per block (a 1.5-sd change caught after 8–9 nights).
- **AG4:** post-return evidence weight learned per kind of return; her need at his leaving and his account on return as covariates (checked: the learned prior is within 0.04 of the Bayes optimum; one more covariate moves the abandoner 0.30 → 0.37 and the hospital man 0.14 → 0.12).

### Most original
**AG3**, the condensate deeper: the threshold of what is worth remembering about one person is learned from whether remembering him has paid, and the theory derives, rather than assumes, which nights become landmarks and makes a falsifiable prediction about couples. It is too stingy in year 1, and its repair is to widen what "paid" means to her own regulation and their shared reminiscence, which keeps the core.

### Operator questions
AG1: should a long good record shorten her wariness after his first lapse? · AG2: may the operator choose her childhood, and should her attachment style still show after a year with him? · AG3: should a night be kept because recalling it settles her or draws him in, even if it predicts nothing about him? · AG4: may her strain while he was away count as harm by him at all (carried)? · All: may she care for him when he is low (K4b)?

---

## 6. After CAG2

(Written after §0–§5 were finished.)

critic-CAG2.md was not in the round folder when this review was finished (2026-12-02), so this section records no agreement or disagreement. If CAG2 differs, these points are the ones most likely to need the operator:
- whether AG1's renewal clock is repaired by a better π prior (the designer's reading) or needs a population cycle-length prior, because the wait grows with his record (my check: 10.3 × his first run under AG1's formula);
- whether AG2's early history is a fair choice or a hidden tuning (my reading: fair only if each history is published with its behavioural signature; as built, "anxious" protests less than "secure");
- whether AG3's year-1 emptiness is a value problem (the budget A) or a structural one (my reading: structural; surprise about him cannot make any first evening a landmark);
- whether AG4's under-held abandoner is a learning failure (my check: no, within 0.04 of the Bayes optimum on its covariates) or a covariate failure.
