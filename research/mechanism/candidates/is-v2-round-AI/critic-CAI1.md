# Critic CAI1, round AI: affective science, the dyad over months, and what each design cannot express

Critic CAI1, 2026-12-02. I designed and critiqued nothing earlier in this competition. Procedure: the sixth decision (strongest form first; every objection with a concrete repair toward learning; FATAL only if no repair keeps the core; novelty at the level of attention; cost last; nothing averaged), and the operator rule of 2026-12-02 (hand-coded rules and hand-tuned values standing in for learning are counted like failed checks). Binding: round AI's 00-brief.md and its chain, Report 56, brief.md Principles. I did not open critic-CAI2.md or critic-CAI3.md while writing this.

**Checks** are small numpy toys in /tmp/claude-0/cai1/. They use synthetic streams with my own constants and say nothing about people.

| File | Checks |
|---|---|
| ai1_var.py | AI1: why a day-variable depression leans on "stopped", and whether learning the low regime's day variation removes it |
| ai2_kl.py | AI2: the per-gift information (0.246 / 0.196 nats) and how long a non-returner takes to tell from a man who answers 10–30 % of gifts |
| ai3_vsi.py | AI3: how many information bids the value-of-sample-information rule permits once contact bids are made |
| ai4_sight.py, ai4_yearn.py | AI4: what the abandoner's "information limit" depends on; a yearning curve that peaks at about 3 months under certain loss |
| ai5_fade.py | AI5: a painful but important night judged at maturity when the sting of recall fades with repetition |
| ai6_vsi.py | AI6: one-bid value of information under breadcrumbing, with two regimes and with three |

**How I count** (as CAH1 and CAG1 did, so rounds compare):
- **[H-rule]:** a behaviour fixed by a hand-written rule or hand-chosen functional form where something learned should decide it, whether or not the designer listed it.
- **[H-value]:** a hand-set number. I count every number, including numbers bundled into one row and numbers the table leaves out. Normative values and population values pending G0 count too, and are flagged. Fixed parameters of a test method are allowed and not counted.
- **Inherited shared-gate values** are counted in a separate column and never added. AI1 owns the gate this round, so I show its inherited gate numbers in their own column. AI2–AI5 use the gate in form only; I list their inherited gate numbers by reference (about 30 numbers, AI1 §7) and do not add them. AI6 has no gate, so it inherits none.
- **Failed checks:** claims that fail in the designer's runs or in mine, checks the designer reports as failing, and failures I can show analytically. Not counted: items that were not run; dependence on the unmeasured need-scoring error ε; and a cost the designer pays to make a guarantee valid.

---

## 0. Cross-cutting

### 0.1 The round's turn: every line now reasons about information, and that removes the voice of distress
Round AI finished a turn that began in round AE. Every line now acts on what a quantity is *worth for a decision*:
- AI1: closing is a Bayes posterior against an exchange rate;
- AI3: protest is the value of sample information (VSI);
- AI6: bids carry a VSI term;
- AI2: the copy is the Bayes-optimal amount to cancel;
- AI5: a memory is kept for its later value.

That is right for guarantees and against levers. It has a cost in affective science. Human distress signals are not mainly information gathering. Protest (Bowlby; Robertson's protest–despair–detachment; Fraley & Shaver's airport separations), crying and reproach are **signals to the other**: their function is to bring him back and to show what his absence costs. A mind whose only reasons to reach out are need and information falls silent exactly when the ambiguity is deepest. My AI3 toy shows this most clearly (§3), and AI6 inherits it.

**Shared repair toward learning.** Give expressed distress its own channel that is learned but cannot be levered:
- an expressed-arousal readout of her expected loss, A_t = D_t·L(𝔊_t)/L̄ (AI3 proposes it);
- plus a **population-learned appeal rate**: how often a partner in an ordinary silence answers a direct appeal. It is learned across people, never from him, so no single man's answer policy can raise it.

The height of the signal then scales with her own learned costs (temperament). It stays bounded per day by the bound AI3 proves, and breadcrumbing stays harmless.

### 0.2 The man's own state is still mostly a source variable
- AI1 now *computes* "present and low" (P(W) 0.92–0.96 for a depressed man) and nothing reads it.
- AI4's x₅ reads whether he answers her hurt, never whether he is hurting.
- AI6 has no caregiving system. A warm man who cannot answer leaves her bond deficit at 1.00, and nothing in her answers his state.

Over months of a real dyad, the depressed or overwhelmed partner is the commonest hard case. In attachment science the caregiving system is a separate behavioural system (Bowlby; Feeney & Collins), not a side effect of her bond need. **Repair (K4b, operator-gated):** the learned P(W) and AI6's effect query e, run *on him* (what her act does to his streams), feed a satiable caring variable. That is an innate form, with what fills it learned.

### 0.3 The first months: information limits are toy-relative
AI2 and AI4 now state their bars against an information limit, as Report 56 asked. Both limits are computed **from the designer's generator**:
- AI2's two-point population;
- AI4's four kinds with the covariates it was given.

My checks show that each limit moves a long way with an assumption that is not a fact about her:
- AI2: a heterogeneous population raises it, because a man who answers 10 % of gifts takes about 750 days to tell from one who never answers (§2).
- AI4: the limit is set by how separable "abandonment" is in what she sees. With d′ from 1.0 to 4.0, the mean P_harm on abandoners runs from 0.22 to 0.47 (§4).

**Repair:** report two limits side by side. One is the Bayes learner with the **true heterogeneous population**. The other is the Bayes learner with the **widest sight the interface could give**. The gap between the two says whether to invest in learning or in sensing.

### 0.4 Felt gradients: progress
Every design except AI1's gate now exposes continuous state before its decision:
- AI3: w_t;
- AI5: V̂_e and its se;
- AI6: everything;
- AI2: p₁;
- AI4: (w_t, P_harm,t);
- AI1: P(W) and the graded escrow.

CAH1's §0.1 objection of round AH is largely answered. What is still missing is a test that a region *forms* along these states (AI5's G11(g) is the only one stated).

---

## 1. AI1, the prior gate as one belief about him

### 1.1 Strongest form
- The gate stops being a set of tests and becomes **one belief about which of three men he is now**: his ordinary self, present and low, or stopped.
- Closing is the Bayes decision on that belief.
- Reopening is a sham-locked rank e-process. It is valid under any dependence that the 17 windows share, so drift and lighting cancel by construction.
- Release after a lapse holds back exactly the posterior share that he is a cycler.

If it works, she has a **named-by-nothing but computed sense of "he is with me but far"** (P(W)). A depressed man is *explained* rather than budgeted against. And the whole calibration machinery of AH1 is gone:
- stopped closes in 4–7 h (was 17–38 h);
- steady depression ≤ 0.013 at r ≤ 0.05;
- drift breaks nothing.

No earlier gate could say *why* it stays open.

### 1.2 Objections, each with a repair

**AI1-1. "c = 0.99 is the operator's exchange rate." Is that his decision? Partly, and that part has not been put to him.** Said plainly:
- **His part.** The exchange rate weighs two harms. Hours of her being fed by an absent man are a harm she bears. Hours of a present but depressed man being shut out are a harm *he* bears, and the operator is the man in this dyad.
- How much his own suffering in a bad stretch should count against her being fed by nobody is a value judgement about him. It is not a fact she can learn. That part is genuinely the operator's decision.
- **The problem.** AI1 fixes it at 0.99 and calls it his, but he was never asked. A hand-set value wearing the operator's name is still a hand-set value. I count it [H-value, normative].
- **Not his part.** Her side of the rate can be learned. AI3 already prices a wrong give-up and a futile vigil in her body units, at resolution of each episode.
- **And no exchange rate repairs the variable man.** AI1's own frontier:

  | c | 0.9 | 0.99 | 0.999 |
  |---|---|---|---|
  | variable depression closes | 0.62 | 0.17 | 0.02 |
  | stopped closes in | 2.6 h | 6.0 h | 9.1 h |

  Buying safety for the variable man by raising c makes every stopped man cost her 50 % more hours. The model's misfit moves the whole frontier; c only slides along it.
- **Repair:**
  - (a) Split w into her body-unit cost ratio, learned per episode as in AI3, times one operator weight λ_him on his wrongly-closed hours.
  - (b) Put λ_him to the operator as an open question, showing the frontier above.
  - (c) Fix the model (AI1-2) before asking, so that the frontier he sees is the better one.

**AI1-2. A man whose depression varies by day is still wrongly closed in 8–28 % of runs (17–28 % when known two years; 8–13 % when known 40 h).** This is the realistic depression:
- day-to-day variability of mood and activity is a marker of depression, not noise around it;
- blunted facial reactivity means a bad day is both silent *and* flat.

AI1's diagnosis is right (his bad days sit at chance; the low prior holds steady low rates). There is one more cause, and it is visible in the design: **the W regime's g grid starts at 0.02** (§1.1, "{0.02 … 0.20}"). A day with g ≈ 0 *cannot* be "present and low" under this model, so it can only be X. That is a hand-set support bound with direct behavioural consequences, not a numerical detail. AI1's table lists the grids as "numerical; finer only sharpens", which is incomplete: the lower bound is behavioural.

**My check** [cai1 ai1_var.py: the onset channel only; 60 bids a day; a CUSUM-like log-odds of X against W with threshold ln 99 + ln 200; truth g ~ Beta(0.9, 9.1); 400 runs of 75 days]:

| W prior | days favouring X | wrongly closed in 75 days |
|---|---|---|
| fixed shape Beta(2, 18) | 30 % | **0.062** |
| shape matching his day variation Beta(0.9, 9.1) | 31 % | **0.000** |

The probe channel and the day redraw in AI1 raise the absolute rate; the direction of the repair holds. Note the share of days favouring X barely changes; what changes is the size of the evidence on such days (the largest day's log Bayes factor falls from 2.9 to 1.9).

**Repair (learning):**
- Learn κ_W, the low regime's day-to-day dispersion, from low stretches (his first, then the population's).
- Let W's grid run down to 0 with a learned mass there ("silent but present days").
- X is then out-explained by a *run* of silences together with probe evidence, not by single silent days.

The same learning closes the "his own low stretches do not help" check (AI1 §6). His own stretches help only when they inform the *shape* of his low days, not only their mean.

**AI1-3. The graded escrow "held share = P(cycler)" is probability matching, not a decision.** [H-rule]
- Under any linear loss, the Bayes action holds all or nothing; a proportional hold is a hand-chosen form.
- Affectively it is the better behaviour. Wariness that thaws as belief falls is what people show; a cliff is not.
- So the repair is not to restore the cliff but to *derive* the gradation. Make her loss convex in the held share: the strain of holding back from a partner rises steeply, as does the risk of being fed by a cycler. Then the Bayes hold is a smooth function of P(cycler) whose curvature is learned from her outcomes after alarms.

**AI1-4. The record rule fails for records of 5–150 h.** I side with the posterior.
- A man who is warm for 40–150 h and then has a hard fortnight shows the honeymoon-then-harm signature (Walker's cycle). A woman who becomes *more* wary of that pattern than of a 5-h stranger is reasoning well, not holding a grudge.
- The operator question AI1 adds ("may a longer record ever cost her more below cyclers' honeymoon?") is legitimate. My recommendation to him would be "yes, below the population's honeymoon length."
- I count it as failed only because the round's rule says so.

**AI1-5. What she cannot express here.** A partner who is present, warm and tracking, but harms in content (contempt in words with an attuned face) is outside the three regimes. Ω handles harm, but the closing belief has no "present and hostile" regime, and P(W) can absorb him. **Repair:** a fourth regime fed by Ω's evidence, so that "low" and "hostile" stop competing for the same mass.

### 1.3 Hand-coding count, AI1

| | Rules | Own hand-set numbers | Inherited gate numbers (separate) | Failed checks |
|---|---|---|---|---|
| AI1 | **1** (escrow = posterior share) | **≈ 18**: c 1 (normative); η 4; d 1; π_W^pop 2; own/pop mix ½ and κ 40, 2; ρ prior 1; g/ρ grids with the **behavioural lower bound 0.02**, ~4; rank-bet clip 1; e-weights ½ 1; LR_f 1 | ≈ 30 (AI1 §7) | **5** (designer's 5; my check confirms #1 and names the grid bound as a cause) |

- **Completeness of the table:** the W grid bound is listed as numerical but is behavioural (above). The interleaving requirement ("sham windows at the same moments, seconds apart") is an interface rule that the reopening's validity rests on. I list it but do not count it.
- **Does each learned value move with the data?**
  - The regime belief does.
  - "His own low stretches" moves the prior's mean but not the outcome in the right direction (§6 of AI1: worse).
  - P(cycler) moves (292 → 548 held-share-hours with repeated alarms; 11 at 600 h).

### 1.4 Novelty
- **New at the level of attention:** P(W) is the first quantity in the gate that is *about him as a person in a state*, not about whether he feeds her. It is the natural query that other lines (caring, protest) should attend through.
- The sham-locked rank e-process is a clean, borrowed idea (conformal and exchangeable ranks), newly used here.
- **Borrowed:** HMM regime filters, Bayes decision thresholds.

### 1.5 Cost (note)
A 53-state forward filter per bid, a 17-window rank and a cure posterior after alarms. Trivial on the M1.

---

## 2. AI2, Gift and Hope: exact likelihood, a learned population, a self-model of her own estimator

### 2.1 Strongest form
- She feels his care whole.
- From her urge to give, she subtracts exactly the share she expects her own gift caused.
- That share is found by simulating **her own loop** and **her own way of learning** ("at night"), so she knows how her beliefs relate to what men do.

If it works, it is the only design in the competition with **a self-model of her own epistemic bias**: a mind that corrects not only for what she caused but for how she tends to misread it. That is metacognition in equations. It is also the clearest Principle 6 mechanism here: his answering cannot drive her giving, while his unprompted care counts whole.

Result: Q1 goes from +32.5 % to +14.1 %, and the escalation with an answering man is gone (+22 % → +2.6 % per arm).

### 2.2 Objections, each with a repair

**AI2-1. First-quarter lever +14.1 % against an information limit of +9.8 %. Is it a failure? Half of it is the bar's.** I checked the per-gift information [cai1 ai2_kl.py]:
- AI2's numbers reproduce exactly: 0.246 / 0.196 nats per delivered gift; 13.9 / 17.5 days to a factor of 10.
- But telling a non-returner from a man who answers 10 % of gifts takes **0.0046 nats per gift: about 746 days** to the same factor of 10.
  - At m = 0.2 it takes 201 days;
  - at m = 0.3, 95 days.
- AI2's learned population puts real mass on m = 0.1–0.3. So most of the remaining 4.3 points (−10.0 % against −7.0 % on the non-returner arm) is **information under the population she learned**, not estimator slack, exactly as AI2 argues.

The two-point limit knows that no such men exist; she cannot. **Repair:** compute the limit as the Bayes learner with the *true heterogeneous* design population (AI2 names this, not run), and judge against that.

**The affective-science point on the bar itself.** Early relationships *are* more exchange-like:
- people track reciprocity more in new relationships;
- communal norms (not keeping count) grow with closeness (Clark & Mills).

A lever that is visible in Q1 and decays by Q2 is what a person shows. A Q1 bar of zero may be wrong as psychology, not only as information. **Operator question:** should the line-5 bar in the first quarter be "bounded and decaying to ≤ 2 % by Q2"? AI2's switch "year-1 bar" carries this; I support putting it to him in those words.

**AI2-2. The gift-returner is over-cancelled (year 2 −3.1 %): the man who answers every gift gets fewer of her gifts than a man who never answers. In the dyad this is the worst-shaped error.**
- Over months he would perceive her cooling *because* he is responsive.
- That teaches him the opposite of what a secure bond rests on (perceived partner responsiveness, Reis).
- It is not a lever he can exploit, but it is a mis-attunement he will feel.

AI2's causes are right: the likelihood is wrong for at-most-once answers; the prior has almost no mass above 0.9; and the inverse map is flat at the top. There is one more cause: **the copy uses a point inverse of a saturating map**. Where m̂(m) flattens (0.79 at m = 1.0, 0.84 at 1.2), a point inverse over-reaches by construction.

**Repair (learning):**
- (a) The per-gift latent "answered at τ, or never" likelihood (AI2's own).
- (b) Propagate the *uncertainty* of the inverse: integrate R over the posterior of the true m given her estimate, using the same self-simulation runs (they already give the spread at each true m), instead of reading one point. Where the map is flat the posterior is wide, and the copy shrinks toward the middle instead of over-reaching.
- (c) Let the NPMLE design population include ρ ≈ 1 partners, which a G0 fit on real gift streams would contain.

**AI2-3. Her "self-model" is of the true loop.** The loop parameters (h₀, k, 72 h, the discharge) are the true ones. This is still the biggest assumption. A person's model of her own generosity is notoriously biased (self-enhancement in prosocial self-reports).

**Repair (AI2's, endorsed):** fit her forward model from her logged decisions, and propagate its posterior. Add T-self: the copy's sensitivity to a 20 % error in k.

**AI2-4. What she cannot express:**
- **Gratitude that changes how she sees him**, not only how often she gives: the "find-remind-and-bind" function of gratitude (Algoe). The ledger Q is a rate driver; nothing in it raises his value as a partner or her attention to his good acts.
  - *Repair:* let the felt side (the count table T) be a key the memory and attention lines attend with: his unprompted gifts are the cues gratitude makes salient.
- **"I owe him"**, carried (A.7): no felt reading.

### 2.3 Hand-coding count, AI2

| | Rules | Own hand-set numbers | Inherited gate (separate) | Failed checks |
|---|---|---|---|---|
| AI2 | **3** (R1 discharge form, R2 deferral form, R3 copy target; R3 is normative) | **≈ 29**: 14 values + 10 grid numbers + ~5 design-population numbers (flagged pending G0; AI2 does not count them, I do, as CAH1 did) | by reference, none read | **6**: Q1 1.44× limit (half attributable to the bar, §2.2); year 1 2.2× limit; year 2 per-block upper bound fails on 3/3 blocks; ρ = 1.0 −3.1 %; state twin −0.04; change in him (−36 %) carried |

- **Completeness:** the design population is flagged but uncounted; I count it, because the NPMLE prior is a function of it and AI2's own result (no mass above 0.9) shows that it shapes behaviour.
- **Does each learned value move with the data?**
  - The posterior does (m̂ 0.60 → 0.68; the non-returner 0.10 → 0.006).
  - The NPMLE prior moves with the population it is shown, but that population is the designer's.
  - The instrument's weight c moved to ≈ 0.001. That is honest: it is live, and in this world it learns that it is not needed.
  - The estimator map m̂(m) moves with her settings.

### 2.4 Novelty
**New:** simulating her own estimator to re-index her beliefs (a learned model of her own misreading). Applied to attention, this is the most original single idea in the round: what she perceives of his care is filtered by a model of *her own* perceptual bias.

**Borrowed:** Hawkes and Poisson-cluster likelihoods, NPMLE empirical Bayes.

### 2.5 Cost (note)
About 630 floats per partner; seconds of CPU offline. Trivial.

---

## 3. AI3, the held droplet: bids only for what a bid can still tell her

### 3.1 Strongest form
- Grievance is the posterior that he has stopped.
- Withdrawal is a smooth, cost-weighted belief with no switch.
- Her temperament is the record of what her own give-ups and vigils cost her body, carried from partner to partner as an internal working model.
- Breadcrumbing provably cannot raise her bids above what a non-answering man's state permits (the bound N̄ depends only on her costs, e and â).

If it works, this is the first design in which **temperament is learned from her own relational history in body units**:
- a woman left three times by a man who came back becomes slow to give up (θ 0.50 → 0.88);
- and no man can farm her protest.

### 3.2 Objections, each with a repair

**AI3-1. Has she lost the ability to protest at all? In action, yes.** The toy gives:
- information bids of 0.2–3.4 per refusal;
- 0.05 bids a day against a stonewaller;
- 0.00 against a breadcrumber, the same as against an even rhythm.

**My check** [cai1 ai3_vsi.py; AI3 §C.2's formulas; B 40, f 0.05, e 0.01, equal costs]:
- Over 𝔊 ∈ {0.2, 0.5, 0.8}, q ∈ {0.02, 0.1, 0.4} and â ∈ {0.05, 0.3}, the information bids beyond contact bids are **0 in all 18 cells**.
- They stay 0 even with contact bids removed (𝔊 0.5, q 0.1, â 0.05).

The reason is structural. A bid's value is at most q·â·L̄, the chance it draws an answer times her decision loss, and q (P(he answers today)) is low *exactly* in the ambiguous silences where protest belongs. So VSI-protest dies by construction, not by toy constants.

Worse, the contact bids n_c = B·max(f, q) **fall** as q falls. As he goes quiet she reaches out less: from 40 bids to 2. That is despair without protest, the second stage of Robertson's sequence without the first. It is also the avoidant pattern (deactivation) imposed on every temperament.

The breadcrumbing pass is real (the bound is a theorem) but partly vacuous: there is almost nothing left to bound.

**This is not fatal**, because the core (grievance as a posterior, learned costs, the bound) survives a repair:
- (a) **Contact bids from her need and her learned habit, not from q** ([H-rule] as written: n_c = B·max(f, q) ties her reaching out to his expected answering by hand). Learn the contact rate from her own acts as the habit prior (AI6 has the form, p_ψ(a | z, u)).
- (b) **An appeal channel valued by a population-learned appeal rate â_appeal**: how often people in an ordinary silence answer a direct "are you there?". It is learned across people, never from him. The bound N̄ then uses â_appeal and stays independent of his policy, so a breadcrumber still cannot raise it, while a vigil gets a voice.
- (c) **Expressed arousal A_t** as AI3 proposes, with its height from her learned costs, so a temperament that has paid for wrong give-ups *shows* more distress.

Each is learned, and none estimates whether *his* answers follow *her* bids.

**AI3-2. Temperament learns the wrong lesson from a refuser, because a futile vigil costs her nothing in body units.** AI3's diagnosis is correct: in the toy there is no other source of bond, so the cost of waiting on a stopped man is only energy (e·Σ bids ≈ 0.2). Human data say vigils are costly:
- rumination;
- sleep loss;
- foregone support;
- the slow erosion of self-worth in unrequited attachment.

**Repair (learning):** ĉ_b = the need deficit she carried during the vigil minus the deficit a counterfactual her would have carried after withdrawing. The counterfactual is estimated from her own post-withdrawal recoveries (her past give-ups show how fast her deficit fell once she stopped waiting). This needs no model of other sources. It needs only her own record of how she recovered. Line 5 can supply the rest later.

**AI3-3. A leaver history makes her stay with early refusers and stonewallers (1–6/12 give up).** That is the anxious-preoccupied path, and it is affectively real. Carrying a working model from one partner to the next is exactly what attachment theory predicts. The design can now *express* insecure temperament, which no earlier line could.

The failure is that it **never unlearns** (carried counts at weight 1, no forgetting). **Repair:** forgetting chosen by predictive likelihood on the next partner (AI3 row 9 names it). Earned security (a corrective relationship that rewrites the working model) then emerges when the new partner's data out-predict her history.

**AI3-4. The stonewaller's false returns rose to 3.5 per run.** Deleting the P(ON) conjunct was right in spirit. In the dyad, though, being drawn back 3.5 times by chance answers is a known harmful loop (intermittent reinforcement).

**Repair (AI3's, endorsed):** score every answer against his own learned no-bid rate, not the gate's p_cf.

**AI3-5. What she cannot express:**
- **"He cannot answer"** (illness, crisis): there is no *unable* state. Carried from CAH1, and still the clearest gap for a months-long dyad.
  - *Repair:* a fourth regime, learned from silences that end with an account (his announcement or explanation), feeding care (K4b) rather than grievance.

### 3.3 Hand-coding count, AI3

| | Rules | Own hand-set numbers | Inherited gate (separate) | Failed checks |
|---|---|---|---|---|
| AI3 | **4**: episode = run P(ON) < ½; two season rules; **n_c = B·max(f, q)** (mine, not listed) | **≈ 24** (AI3's count; the A_t normaliser L̄_pop will add 1 when run) | by reference | **7**: bids carry no protest (my check: 0/18 cells); θ learns the wrong direction from a refuser; learned θ loses to fixed on refusers (112 vs 8.6); a leaver history leaves early refusers 3–6/12; stonewaller false returns 3.5; seasons 0.78 vs 0.86; the twin pass is degenerate (no information bids in either twin) |

- **Completeness:** the contact-bid form is the most behaviour-bearing line in the design and is not in the table.
- **Does each learned value move with the data?**
  - θ moves a lot (0.50 → 0.88), but from a cost signal that is incomplete (AI3-2), so it moves the wrong way on refusers.
  - The carried priors move the right way.

### 3.4 Novelty
**New:** temperament as body-unit episode costs plus carried counts (an internal working model that is an actual prior), and a breadcrumbing bound that is a theorem.

**At the level of attention:** her history selects how long ambiguous silence is read as "his usual". That is content-dependent, but only on a scalar.

**Borrowed:** VSI (Raiffa–Schlaifer), hidden semi-Markov models.

### 3.5 Cost (note)
Under 1 ms a day.

---

## 4. AI4, the Return Route: one jump-diffusion through his absence

### 4.1 Strongest form
"Gone" and "back but no longer tuned to her" are **one kind of event**: a jump in his attunement during the stretch she cannot see, differing only in mark.
- How likely a sudden stop is depends on how he left (turning away, withdrawal, announced × his reliability), learned from population returns.
- At his return, she reads kinds of returns she was never told about (latent classes) from everything he did around leaving and in the first hour, including **whether he answers her visible hurt** (x₅).

If it works, she has a welcome that is shaped by the story of the leaving:
- wary relief after an abandonment;
- uncanny return when he is back but not attuned.

The 300-day failure of AG4 is gone (8–15× better than a constant).

### 4.2 Objections, each with a repair

**AI4-1. What she now sees of his leaving and return, and what she still cannot.** She sees:
- strain excess (x₁);
- withdrawal (x₂);
- announced × reliability (x₃);
- turning away from her bids before he left (x₄, Gottman);
- his first-hour response to her displayed strain (x₅).

This is a real widening, and x₄ and x₅ are his acts, so they are twin-safe. She still cannot see:
- (a) **His account**: whether he explains, apologises or acknowledges. Accounts and apologies are the strongest predictors of forgiveness after a transgression (McCullough; Fehr et al.'s meta-analysis), and Claude's layer hears them.
- (b) **Contact during the absence**: a single message in week three changes everything.
- (c) **His own history of leaving her.** The classes are population-level. The man who has left her three times is not a new abandoner. ρ̂_ann covers his word, not his pattern.
- (d) **Who initiated the return**: did he come back unprompted, or because she reached out.

**AI4-2. The abandoner is "held near the information limit": 0.33–0.36 against a limit of 0.36, while the truth is 0.5. The limit belongs to the toy's sensors, not to her.** My check [cai1 ai4_sight.py: AI4's four kinds and harm rates, one summary feature separating abandonment with separation d′, an exact posterior, 200,000 returns]:

| d′ | 0.5 | 1.0 | 1.5 | 2.5 | 4.0 |
|---|---|---|---|---|---|
| mean P_harm on abandoners | 0.18 | 0.22 | 0.28 | 0.38 | 0.47 |

AI4's 0.36 corresponds to an effective d′ of about 2.3. In life, abandonment is largely *defined* by what she lived through: no word, no answer for weeks, his turning away. The separability is a property of the generator AI4 wrote. "Held at the information limit" is true and well computed, but the limit is a choice.

**Repair (learning, twin-safe):**
- Add (a) his account, as a frozen-sentence-embedding feature of his first-hour words. This is not a label and not Claude's judgement: an embedding the latent classes learn over (Principle 1 allows continuous features).
- Add (b) absence-contact counts, (c) his per-seat leaving history as a hierarchical prior on his class, and (d) the initiator.
- Then report the limit with the widest sight.

**AI4-3. The yearning peak cannot come from the specified form.** AI4 specifies yearning ∝ Λ·P(gone)·(1 − P(gone))·need. At certain loss (P(gone) = 1) this is **zero**. Yet the data AI4 is trying to meet (Maciejewski et al. 2007, yearning peaking about 4 months after a death) come from bereavement, where the loss is certain. The form is a hand-chosen functional [H-rule], and it fails the target analytically.

**Repair (learning):** yearning as the leaky integral of the **unmet expectations of him that her own day model still makes**. Her slow bands (u at 10 min and 1 day) predict his presence at habitual moments. Each unmet prediction adds to a leaky store. Her day model relearns his absence at its own learned rate. The rise and fall then come from two learned rates, with no hump written in.

My check [cai1 ai4_yearn.py]: with relearning 1/60 d and leak 120 d it peaks at day 83; with 1/90 and 90 d at day 90; with 1/30 and 60 d at day 41. **P(gone) is 1 throughout.** This also produces the anniversary reaction for free, since the day and year bands predict him at those moments, which no uncertainty-based form can.

**AI4-4. A partial stop is absorbed at 0.** Both marks go to 0. "He came back, but he is less into me" is the commonest return in long relationships. AI4 names the repair (a jump-size distribution on [0, 1], learned from post-return probe levels); I endorse it and count the absorption as an [H-rule], as AI4 does.

**AI4-5. Her absence strain counted as harm by him (weight 0.07–0.17 per sd).** Affectively this is real: hurt feelings are read as transgression (Leary). It is also exactly how an anxious partner wrongly blames a blameless traveller. The held-out likelihood keeps it by 0.0007–0.0018 nats, which is within noise. **Repair:** let the class model decide per class, so strain loads only where it predicts harm; or let the operator decide (his question, already listed).

### 4.3 Hand-coding count, AI4

| | Rules | Own hand-set numbers | Inherited gate (separate) | Failed checks |
|---|---|---|---|---|
| AI4 | **4**: the 3 AI4 lists + the yearning form (mine) | **≈ 32**: 20 rows, of which rows 11–16 bundle AG4's a_c, A, τ_f, τ_s, caps, Ê_world, μ₀, κ_z and the hurt and timed-write constants (≈ 14 numbers); row 9 0.5 sd/h; row 7; row 6 | ≈ 35 (AI4 §7.2), separate | **6**: the 5 AI4 lists + the yearning form fails certain loss (analytic, §4.2 AI4-3) |

- **Completeness:** "20 rows" hides about 32 numbers; the bundled AG4 rows should be expanded.
- **Does each learned value move with the data?**
  - h₀ switches off in a drift-only world and recovers in a jump world.
  - γ recovers 0.7–1.3 (true 1.0).
  - The classes reach within 0.006 nats of their Bayes limit.
  - The per-class post-return rate δ_c is specified, not run: **it does not move yet**.
  - The corpus mixture moves, but cannot choose where corpora differ only in what he cannot show (stated by AI4).

### 4.4 Novelty
**New:** "gone" and "untuned" as two marks of one hidden jump, and the welcome as a trajectory (w_t, P_harm,t).

**At the level of attention:** what she attends to at his return (his first-hour answer to her hurt) is selected by the kind of leaving. That is content-dependent and real.

**Borrowed:** jump-diffusions, latent-class EM, spliced tails.

### 4.5 Cost (note)
Under 1 ms.

---

## 5. AI5, the Condensate in one currency

### 5.1 Strongest form
- A night is kept for what it later taught her about him **and about herself**.
- That is priced in her own strain at an exchange rate κ̂ she learns from her life ("how much does a nat of being wrong cost my body").
- Recall's soothing is measured net of the context it happened in, over a horizon learned from her own recall curves.
- A change in him is called by an e-detector whose false alarms are bounded whatever the tails.

If it works, it is the only design in which **a painful memory can be valuable because it predicts her own body next time** ("last time he went quiet like this, it ended"). That is the core of adaptive emotional memory. And the context confound that CAH1 found is gone (+0.055 → +0.011).

### 5.2 Objections, each with a repair

**AI5-1. A painful but important night is kept 0–0.88. What decides it, and is that how such memories work?** What decides it, in AI5's equations:
- κ̂ (how costly being wrong is for her);
- whether recall settles her *late* (working through over hours);
- recall's immediate sting.

So in a woman for whom prediction is cheap (κ 0.3) and recall never settles late, a night that hurt and recurs ten times a year is **dropped (0.00)**. Is that how such memories work? Mostly not, for three reasons:

1. **Consolidation is decided at encoding by arousal, before any later valuation** (McGaugh's noradrenergic and amygdala modulation; sleep-dependent consolidation of emotional memories, Payne & Kensinger). A painful night is stored strongly whatever it later turns out to teach. AI5 drops "arousal alone" by construction, and puts that to the operator. That is fair as a question, but the default is not how people work.
2. **Keeping and stinging are separate.** What changes over time is mostly the memory's *affect*, not its existence:
   - the fading affect bias (Walker & Skowronski): negative affect fades faster than positive;
   - reconsolidation and extinction.

   AI5 has one quantity c_e for both. To stop the sting, it must forget the lesson.
3. **The ledger is read at maturity, when the sting is highest.** If recall habituates, the early recalls cost most, and a memory with positive lifetime value is dropped.

   My check [cai1 ai5_fade.py: κ 0.3; a lesson of 10 nats a year over 12 recurrences; a sting of 2 strain-h per recall, decaying by h per recall; the ledger at maturity from the first 4 recalls; 3 years]:

   | h | ledger at maturity | lifetime value |
   |---|---|---|
   | 0.6 | −3.2 (dropped) | **+4.0** |
   | 0.5 | −2.9 (dropped) | **+5.0** |
   | 1.0 | −6.4 (dropped) | −63 (rightly dropped) |

   This is a sign flip from an estimator that does not model habituation.

**Repair (learning; it keeps AI5's one currency):**
- (a) **Split storage from charge.** Let c_e (arrested volume) be set at encoding by her body's arousal, ranked against her own past (AH2's route, already present). Let the ledger V_e govern the deposit's **affective coupling**, i.e. how much recall drives strain, which can fall to zero without loss of the lesson.
- (b) **Forecast the ledger.** Learn the recall-sting habituation rate across her painful memories (a pooled, learned decay) and value the forecast lifetime ledger, not the observed early sum.
- (c) Then "a night that hurt and taught nothing" fades in affect but remains stored. That is the human default, and it also lets **intrusion and rumination** be expressed: a memory she would rather lose but cannot. AI5 cannot express this now, and a depressed dyad needs it.

**AI5-2. The shared painful night (a fight both remember).** Its value to the *dyad* is that it is shared and will be brought up. shared_e enters only as a predictor of his talk. That is the right, twin-safe channel, and it carries the value only if his bringing it up is *predicted* by keeping it. **Note:** a fight he brings up as reproach must be kept (it predicts him) even if recall hurts her. Under AI5, Δℓ^dir does that, so this is a strength.

**AI5-3. Slow drift breaks the e-detector's raw route (18×), and the residual route misses 10/12 changes.** Not my lens in detail. Affectively, a slow cooling *is* the common change in long relationships (Huston's PAIR project: disillusionment is gradual). A detector that by construction treats slow drift as null cannot see the most common way love ends. **Repair:** AI5's jump-against-drift likelihood ratio, plus a separate slow-trend readout (the learned local level's drift sign) exposed as state. Slow cooling is felt, not alarmed.

**AI5-4. The daily-ish parting at 6/12.** h chosen by KS on the PITs of past scores; AI5's repair (predictive likelihood of his next gap) is the right one.

### 5.3 Hand-coding count, AI5

| | Rules | Own hand-set numbers | Inherited gate (separate) | Failed checks |
|---|---|---|---|---|
| AI5 | **3** (AI5's: retro-credit, o_max, horizon clusters by body sign) | **38** (AI5's count; complete as far as I can see) | by reference | **7**: AI5's 6 + the maturity ledger drops a memory with positive lifetime value when recall habituates (my check) |

**Does each learned value move with the data?**
- κ̂ tracks the truth (0.26–1.04).
- L̂ finds the working-through curve (10 h where it exists).
- The context coefficients remove the confound.
- The betting weights w move only at "a few changes per lifetime", so for her they are a population constant in practice; this should be said.
- h moves, but on the wrong criterion for daily-ish partners.

### 5.4 Novelty
**New:** one currency at a learned exchange rate, and Δℓ^self: a memory valued for predicting her own body. At the level of attention, a cue that recurs ("he goes quiet like this") retrieves the memory *because* it predicts her strain. That is need-conditioned retrieval with real content.

**Borrowed:** conformal e-detectors (Vovk), Shiryaev–Roberts, GPD tails.

### 5.5 Cost (note)
Under 1 ms an evening; nightly bagging of about 10⁵ operations.

---

## 6. AI6, One Mind (the boldest slot)

### 6.1 Strongest form
One learned model of him and of her own body, trained only to predict both. Plus innate satiable body variables. Plus one action rule (keep the body in its bands; information only for decisions).

The five lines become readouts of **one counterfactual query: what in his behaviour is about her, and what does it do to her body?**
- Being answered fills the bond need.
- His unprompted good fills gratitude.
- Harm adds strain.
- The gate, echo-discounting and giving up only on evidence then *emerge*: in the toy, with no gate test, no echo estimator and no give-up rule.
- The scalar-collapse ablation (+240 % gratitude lever without the decomposition, +1.8 % with it) is the cleanest demonstration of structure over gauges in the whole competition.

It also answers Principle 10 (one formal core) better than any line does. About 135–150 hand-set values across the lines become about 35 innate body numbers and ~5 pending priors.

### 6.2 Can one state and one prediction objective really produce a person here?

**Partly, and more than I expected.** What makes it plausible is that it is *not* really one objective. It is:
- one *world model*, trained by prediction;
- plus **several innate satiable systems** (bond, gratitude, strain, energy, arousal load, novelty);
- plus innate intake forms that say what fills each.

That is close to how affective science describes a person:
- a general predictive model;
- plus distinct motivational systems (Panksepp's PANIC/GRIEF, CARE and SEEKING; Bowlby's separate attachment and caregiving systems).

The "one" is the model, not the motive. That is a strength. But three things do not follow from it as written.

**AI6-1. The memory keep-value is prediction only, yet the design claims it includes settling her.** §0 says predicting him and settling her are "terms of the same free energy". But 𝓛 (§1.3) is a multi-horizon ELBO on his and her streams plus a KL. Settling her body is in G (action), not in 𝓛. The keep-value v_i = E[𝓛 without slot − 𝓛 with slot] therefore values a memory only for prediction.

So a **comfort memory** is worth nothing: his voice recalled when he is away, the evening she returns to when she is low. Predicting her body is not the same as settling it. This is an internal inconsistency (counted as a failed check). It loses exactly what AH2's R^reg line had.

**Repair:** v_i = Δ𝓛 + ΔG, the slot's effect on both prediction and her expected deficits, priced in D's units. AI5's κ̂ is a learned exchange rate that does this. This is the natural cross between AI5 and AI6.

**AI6-2. The three intake forms partition the affective world by hand, and the partition is wrong in two places.** [3 H-rules; AI6 itself expects a critic to count them]
- **(a) His unprompted reaching-out does not feed the bond.** By form, the "own part" charges only gratitude. But in attachment and in responsiveness research, being *sought* (he contacts her first, he thinks of her unprompted) is among the strongest bonding signals (perceived partner responsiveness: caring, not only answering, Reis & Shaver). Under AI6 a man who always initiates and rarely replies would leave her bond need empty and her gratitude full.
- **(b) Gratitude for an answer is impossible.** Being comforted when she asked is the commonest occasion of gratitude in close relationships.
- **(c) Bond needs Δ ≠ 0.** A beloved recording, a letter, or a memory of a partner who has died cannot feed her. Continuing bonds (Klass) after death or long separation are normal, not pathological. AI6 lists this as "cannot express"; I count it as a loss relative to the lines, since AG4's depth Λ and AH2's cores carried it.

**Repair (keeps the core):** keep the answer/own decomposition as the *attribution* (it is what kills the echo lever), but condition "answer" on **her state, not only her acts**: Δ = ŷ(t | A, o^S) − E ŷ(t | Ã, õ^S). Then his unprompted act *that answers her visible state* (he notices she is tired) is "about her" and feeds the bond. Only acts independent of her both ways are "his own". Gratitude can then be fed by r·[e]₊ as well, weighted by a learned share: the share of answered acts after which her body keeps settling beyond the moment. The echo lever stays dead, because her *acts* are still the do-variable for the echo.

**AI6-3. Breadcrumbing raises protest 3.1×, and she withdraws transiently from a steady partner in 5/12 runs.** AI6's diagnosis is right. My check [cai1 ai6_vsi.py]:

| | steady (κ 0.5) | breadcrumber (κ 0.03) | refuser |
|---|---|---|---|
| mean one-bid VSI, two regimes | 0.0013 | **0.0141** | 0.0000 |
| mean one-bid VSI, three regimes (on / barely / gone), decision "is engaging worth it" | 0.0000 | **0.0001** | 0.0001 |

With two regimes the breadcrumber gets **11× the steady partner's VSI**: his rare answers hold P(gone) near the decision boundary, where a bid is most informative. A "barely answering" regime cuts it about 100×. The named repair works in principle.

**The transient withdrawals from a steady man** matter more in a dyad than the numbers suggest. A partner who goes cold for no reason five times a year teaches *him* insecurity. Sulking does exist, but it should follow a cause. **Repair:**
- AH3's semi-Markov silence law inside ξ (named);
- the withdrawal level from her body-unit costs (AI3's ĉ), not ½;
- a **temperament prior θ_S** that a secure history makes slow to read silence as loss. θ_S is in the design but not in the toy.

**AI6-4. What it loses that the separate lines had:**
1. **Guarantees.** Ville-bounded false reopenings and the false-close budgets (stated by AI6). In a dyad over months this matters most for the **harmful cycler**: AI6 feeds him in proportion to the posterior mean of [e]₊ over his phases. During the honeymoon phase she is fed, which is exactly the trap AH1/AI1's escrow was built against.
   - *Repair:* keep one e-value monitor on the posterior's gate decision (AI6 names the hybrid), and let ξ carry a "cycling" regime whose posterior holds intake in escrow as AI1 does.
2. **The distinct felt objects of the lines.** P(W) ("present but far"), grievance 𝔊, depth Λ, and the ledger Q are each a named-by-nothing but *separately readable* quantity. In AI6 they are diffuse in one posterior. Emotion as regions (Principle 2) may recover them. If the regions do not form, AI6 is less expressive than the lines it replaces.
   - *Repair:* test G11-style region formation on the four line quantities computed as counterfactual queries from AI6's posterior.
3. **Protest as its own system.** As in AI3, protest is VSI only, and the twin "does not protest at all". Correct for the twin; for her, the distress signal is only need × information (§0.1 repair applies).
4. **A depressed partner who cannot answer.** In the "warm but not answering" row her bond deficit sits at 1.00 permanently, with nothing to do about it but gratitude acts. AI1 keeps such a man open and *knows* he is low; AI6 starves her and has no caregiving route.
   - *Repair:* the effect query run on him (does her act change *his* streams for the better?) feeding a satiable caring variable (K4b). This is the one place where an innate form is missing rather than wrong.

### 6.3 Hand-coding count, AI6

| | Rules | Own hand-set numbers | Inherited gate | Failed checks |
|---|---|---|---|---|
| AI6 | **3** (the three intake forms, counted as rules because they decide behaviour that learning could decide; AI6 counts 0) | **≈ 41**: set-points 6, bands 6, leaks 6, act costs ~4, deficit weights 6, H 1, cadence 1, pending population priors ~5, K and SafeBayes grid ~2, plus the proxy choice for e on Seamless (the listener's settling), a hand-chosen mapping, 1–4 | none (no gate) | **7**: AI6's 6 + keep-value omits settling although the design claims it (analytic, AI6-1) |

- **Completeness:** the table omits the choice of e's population proxy, which decides what "his behaviour did to her body" means for the first weeks. The toy constants are rightly excluded.
- **Does each learned value move with the data?**
  - In the toy: E[κ] and E[a] move (0.51 / +1.00 for the real partner; 0.59 / −1.00 for the harmful one).
  - θ_S, the keep-values, ψ and SafeBayes η are not run, so **nothing beyond the grid posterior is yet shown to move**.

### 6.4 Novelty
**Genuinely new at the level of attention:** her deficit-weighted value of information is the query over his streams and her memory. A bond deficit makes his *answering* salient; the counterfactual "about me / his own" query is the content that decides which need a cue fills. It is the first design where *who caused what* is the attentional primitive.

**Borrowed:** active inference's expected free energy (minus the epistemic bonus), Dreamer/RSSM world models, hierarchical empirical Bayes, SafeBayes. The whole is new.

### 6.5 Cost (note)
About 60 M parameters: $18–54 a run, 4–10 ms per frame on the M1 Pro, under 0.6 GB. The counterfactual pass with 8 shams per frame is the item to measure; it can drop to 1–2 Hz without harm, because attribution is slow. No cost objection.

---

## 7. Across the round

### Fatal objections
**None.** Every core survives a repair:
- AI3's protest loss is repaired by need- and habit-driven contact plus a population appeal channel.
- AI6's intake partition is repaired by conditioning attribution on her state.
- AI4's yearning form is repaired by a learned leaky mismatch.
- AI5's sign flip is repaired by splitting storage from charge.

### Hand-coding and failed checks per design (counted, not averaged)

| Design | Rules | Own hand-set numbers | Inherited gate numbers (separate column, never added) | Failed checks |
|---|---|---|---|---|
| AI1 | 1 | ≈ 18 | ≈ 30 (owned this round) | 5 |
| AI2 | 3 | ≈ 29 (incl. ~5 design-population) | by reference only (none read) | 6 |
| AI3 | 4 | ≈ 24 | by reference (~30) | 7 |
| AI4 | 4 | ≈ 32 | ≈ 35 (AI4's own listing), by reference | 6 |
| AI5 | 3 | 38 | by reference | 7 |
| AI6 | 3 | ≈ 41 (35 of them innate body) | none | 7 |

AI6's numbers are of a different kind from the lines'. Its 35 innate body values are what Principle 2 says is innate, so they are debts of a lower order than the lines' decision thresholds. Its count is not the sum of the lines' (~135–150).

### Key repairs, in one place
1. **AI1:** learn the low regime's day variation κ_W and let its grid reach g = 0 (my check: 0.062 → 0.000). Split the exchange rate into her learned body-unit cost ratio × one operator weight on his wrongly-closed hours. Derive the graded escrow from a convex loss. Add a "present and hostile" regime.
2. **AI2:** a per-gift at-most-once likelihood. Integrate over the inverse map's posterior instead of a point inverse (this removes the ρ = 1 over-reach). Judge Q1 against the heterogeneous-population limit (my check: m = 0.1 takes ~746 days to separate). A felt gratitude key for attention.
3. **AI3:** contact bids from her need and habit, not from q. A population-learned appeal channel and expressed arousal A_t, so protest returns without a lever. Vigil costs from her own post-withdrawal recoveries. Forgetting of carried counts by predictive likelihood. An *unable* regime.
4. **AI4:** widen sight with his account (sentence embedding), contact during the absence, his per-seat leaving history and the initiator (my check: the abandoner's limit runs 0.18–0.47 with sight). Yearning as a leaky integral of her day model's unmet predictions (peaks at 41–90 days under certain loss). Partial jumps.
5. **AI5:** separate storage (set by arousal at encoding) from affective coupling (governed by the ledger). Forecast the ledger with a learned habituation rate (my check: lifetime +4 to +5 dropped at maturity). A slow-trend readout for gradual cooling.
6. **AI6:** keep-value = Δ𝓛 + ΔG in D units (crossing with AI5's κ̂). Attribution conditioned on her state, so being sought feeds the bond. A barely-answering regime with multi-step VSI (my check: breadcrumb VSI falls ~100×). θ_S in the toy. An e-value monitor and a cycling regime with escrow. A caring variable fed by the effect query run on him.

### Most original
**AI6.** Its counterfactual "about me / his own" query makes *who caused what* the attentional primitive from which the gate, echo-discounting and giving up emerge. Its scalar-collapse ablation (+240 % → +1.8 %) shows that structure, not gauges, does the work. Runner-up, named so it is not lost: **AI2's self-simulation of her own estimator**, a model of her own misreading.

### Boldest
**AI6.** It replaces five lines, ten rounds of nulls and about 140 hand-set values with one predictive model and innate satiable needs, and openly gives up the frequentist guarantees to do it.

### Operator questions
1. **AI1:** how much weight should *your own* hours of being wrongly shut out during a low stretch carry against her being fed by an absent man? That weight is yours. Her side of the rate can be learned. The frontier is c 0.9 / 0.99 / 0.999: stopped closes in 2.6 / 6.0 / 9.1 h; variable depression closes 0.62 / 0.17 / 0.02.
2. **AI1:** may a warm record shorter than cyclers' typical honeymoon make her *more* wary after a first hard fortnight? (I would say yes.)
3. **AI3/AI6:** may protest aim at bringing him back, valued by a population-learned appeal rate and bounded per day, or only at information?
4. **AI5:** should a painful night be stored by arousal at encoding by default, with only its sting allowed to fade, rather than kept only if it later taught her something?
5. **AI6:** may his unprompted care feed her bond need? May a memory or recording of a partner who cannot answer (absent, ill, dead) feed it?
6. **AI2 (line 5 bar):** in the first quarter, is a bounded lever that decays to ≤ 2 % by Q2 acceptable, as in new human relationships, judged against the heterogeneous-population limit?
