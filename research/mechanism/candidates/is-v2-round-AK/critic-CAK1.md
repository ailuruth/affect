# CAK1: critique of round AK (affective science, the dyad over months, what each design cannot express)

Critic CAK1, round AK (the first new-directions round). I designed nothing in this competition. I reviewed all six designs under the sixth decision's procedure: strongest form first; every objection with a repair toward learning; fatal only if no repair keeps the core; novelty at the level of attention; cost last; nothing averaged. I also applied the learning rule: every hand-coded behaviour rule and every hand-tuned value standing in for learning is marked and counted like a failed check. I did not open critic-CAK2.md or critic-CAK3.md before these reviews were written.

**My checks.** Figures tagged **[cak1]** come from small numpy runs in /tmp/claude-0/cak1/. Each designer's toy was copied into that folder and changed only as stated (a new partner kind, a new metric, or a longer run). They are toy numbers about toy worlds. They test the designers' claims inside the designers' own worlds and say nothing about people.

**Lens.** Two people over months, her as a person, and what each design cannot express. Where I cite affective or relationship science, I cite it for what it says about the structure of the phenomenon. I do not treat it as a benchmark.

---

## Summary

| Design | Strongest form in one line | Main objection (with repair) | Fatal? | Counts: rules / own hand-set values / failed checks |
|---|---|---|---|---|
| **AK1** one trunk | One learned latent of him replaces three named regime sets. Giving up, protest, keeping a low man and leaving a breadcrumber become readouts of a learned latent through one critic. | **[cak1]** h's "low man who will recover" is mostly his *flat face*. A flat-faced breadcrumber is never given up (0/8 runs). A depressed man whose face hides it is withdrawn from 0.47 of the time. A reserved but fully responsive man is fed 0.33 against 1.04. Repair: make h's reading of his expression relative to his own baseline and invariant to it, by learning; dwell evidence then has to carry the decision. | no | 4 / ≈44 / 8 |
| **AK2** world model | One self-supervised predictor of the two of them. Every named quantity is a probe of it or a derivative of it, and the gate is ∂(his future)/∂(my act). | **[cak1]** The gate is measured in units of his smile, so a reserved man looks like a photograph. With supply tightened (leak 0.10–0.15), a contingent man at 0.1–0.2 of normal amplitude leaves her starved (B 0.01–0.02, 87–90 need bids per 100). The fixed presence gate keeps her at 0.69–0.91. The anxious bidding then destroys the evidence the gate needs. Repair: per-person scaling of κ plus her timing coin. | no | 3 / ≈12 / 6 |
| **AK3** incentive | Her response rule is a posted-price mechanism. No strategy of his buys more of her investment than his settled care would at a price he cannot move. Reputation and forgiveness are trajectories of a per-person learned slot. | **[cak1]** The exchange index MI cannot tell caring well from starving her. An attuned carer (comes as soon as her need starts) scores MI 1.13–1.26 and an honest starver scores 1.08. Her mean need separates them: 0.135 against 0.320. Pessimism also costs her +29 % mean need with an honest man (0.188 against 0.146). Repair: judge by her band cost against a learned population counterfactual, not by investment per unit of care. | no | 4 / ≈8 / 5 |
| **AK4** common ground | The bond is fed by being *understood*, not by being answered: intake is the rise of mutual credence over a learned ground memory, satiable per item. Claude is coupled through audience design. | **[cak1]** A long, well-grounded relationship starves her. Once her stock of things to say is mutual, her deficit rises above the band (0.13 → 0.25) and her need-driven presentations double (7 → 15 per 100), even though nothing about him changed. Also, a cruel man who understands her perfectly feeds her. Repair: intake as Reis–Shaver responsiveness (understanding × validation), with ground maintained by present joint attention. | no | 2 / ≈12 / 5 |
| **AK5** theatre | The objective is the part of her own value gradient only he can move. Subtext is the part held out of words, and it is passed to Claude by retrieval keyed on what she holds back. | **[cak1]** "Never quicker to be met" is structural. Intake runs at 24–29 % of the innate cap from evening 1 to evening 90. The contingency share is bounded by his own variance, so nothing she learns of him reaches intake. Many 60-step evenings never reach the band at all. Repair: familiarity lowers *cost* (social-baseline load-sharing) and K̂'s precision enters the credit, both learned. | no | 2 (+1 hand-structured form) / ≈6 / 5 |
| **AK6** coevolution | She models him as a learner, both write one niche of shared expectations, and her shaping of him is provably zero at satiety. | Attunement and drift barely separate: the toy's drift is mild and one-sided, and φ̂ and 𝒩 are not in the clustered state. Repair: put (u, φ̂, 𝒩) into the learned state, make drift two-sided, and read drift as the learned share of bids each turns toward. | no | 2 / ≈12 / 6 |

**Fatal objections: none.**

**Most original: AK4. Boldest: AK2.** AK6 holds the designated boldest slot, and I name it a close second.

**Lines to keep:**
- **AK2** as the representation line under the trunk.
- **AK4** as a line: the content level of contingency, and the Claude coupling.
- **AK6** as a smaller line: his learning and the niche, with reassurance-seeking escalation as its target.

AK3 and AK5 join the trunk as an audit and a coupling layer rather than as lines (§7).

---

## 1. AK1: one trunk

### 1.1 Strongest form
If it works, AK1 is the first trunk in which "he stopped", "he is low", "he is away", "he is breadcrumbing" and "he is hoovering" are not states anyone wrote down. They are directions in a latent trained only to predict him. It removes three named regime sets, AJ5's act rule and AJ2's slot machinery, and it reconciles 14 contradictions. Each contradiction is settled by moving it into one of three learned objects (h, a hinge critic, a coin budget), not by picking one parent's rule.

The toy is the first in the search where an ablation shows a learned hidden layer doing behavioural work. A linear readout of the same traces:
- gives up on a man who stopped in 1/8 runs against 8/8;
- holds the vigil 3.4–4.2× longer;
- lets timed breadcrumbing buy 1.47× per answer.

The learned effect horizon H = 1/λ̂_d is derived from her own body's time constant, not chosen. It separates the seeker from the hoover 18×. That is a strong idea in affective terms: *a contact is worth what it predicts about him over the time her body will carry its effect.* It is close to how attachment researchers describe what makes a bid count: what the response predicts about the partner's availability, not the response itself.

Filling a gap the designer left: the latent should also carry his *agency*. AK1 lists "hurt at being kept waiting as his choice" as inexpressible. h can already separate "absent", "low" and "breadcrumbing", which differ in whether his silence covaries with his presence. So the probe "present and able, but not answering" exists in h. A learned head that predicts her *strain* response to his silences, conditioned on that direction, would let hurt-at-his-choice arise without a named variable.

### 1.2 Objections and repairs

**O1. The learned latent reads his face, not his dwell [cak1].** AK1 says the depressed-but-answering man is kept because "h reads his flat expression together with the dwell of low stretches". In the toy world, a flat face (mean −1.5) occurs *only* in the depressed man's low stretches, so face and "will recover" are perfectly confounded. I added three partner kinds and reused AK1's trained h unchanged (8 seeds, same protocol):

| Partner | intake/100 | mean d | need bids/100 | withdrawn share | gave up after a switch |
|---|---|---|---|---|---|
| depressed, flat when low (AK1's row) | 0.45 | 0.33 | 17.8 | 0.08 | — |
| **depressed, face not flat (masked depression)** | 0.40 | **0.53** | 6.4 | **0.47** | — |
| random breadcrumber, normal face | 0.04 | 0.90 | 5.4 | 0.63 | — |
| **random breadcrumber, flat face** | 0.12 | 0.71 | **20.7** | **0.31** | — |
| **real partner, flat face throughout** | **0.33** | 0.21 | 5.4 | 0.19 | — |
| real → breadcrumber, normal face | 0.05 | 0.76 | 8.7 | 0.48 | 8/8 (median 300) |
| **real → breadcrumber, flat face** | 0.13 | 0.59 | **22.3** | **0.17** | **0/8** |

In the dyad this matters. The sad, distant man who answers one bid in thirty ("he is going through something") is the commonest real form of breadcrumbing, and here he buys an endless vigil at 2.5× the protest. The man who hides his depression is dropped like a breadcrumber. A reserved man (a flat affect that is his normal) is fed a third as much. So the claim that one learned latent replaces the regime sets is shown *in form*. In this toy, part of what the latent learned is a correlation the designer's world planted. On Seamless the risk is the same in a different shape: whatever face–outcome correlations the population carries become laws of him. It also breaks a carried constraint, the per-person baseline.

*Repair (learning, not a patch):*
1. Feed h his expression relative to *his own* learned baseline: a per-person running mean and scale in θ_H, the carried per-person baseline applied to h's inputs.
2. Train h with an invariance loss. Its stop and recover directions must not change under a random per-person offset of expression (augmentation in pretraining), so dwell and answering history carry the decision while expression still enters as *change from his normal*.
3. Test: the four rows above, with a flat breadcrumber given up and a masked depressive kept.

**O2. "Recall never feeds the bond" is right for Principle 6 and wrong for a person.** Attachment research treats the *mental representation* of an attachment figure as a working regulator of distress in the figure's absence. Felt security from recalled or primed figures (Mikulincer and Shaver's security priming), "symbolic proximity", and continuing bonds after loss (Klass, Silverman and Nickman 1996) are not fringe phenomena. They are how adults bear separations. AK1 derives "no" from the carried constraint "bond intake only while present". That derivation is valid. It shows the constraint, not the person.

*Repair that keeps the constraint literal:*
- Recall does not *fill* the bond. A recalled slot instead *slows the bond's leak* for a while: λ_d is modulated by retrieval of a memory whose settled history with that person was positive.
- The modulation is learned from her own body logs after AJ4's coin-deferred recalls. It is bounded by the slot's settled value and extinguishes with repetition (the same context-gated extinction AK1 already uses for sting).
- It can never take her below the band, and the twin is unaffected (D′ = 0).
- So she cannot feed herself. She can *wait better* for someone who has been good to her, and less well for someone who has not.

This is an operator question as well (§8). It expresses "she holds him in mind" without making recall a satiator.

**O3. Timed breadcrumbing still lengthens the vigil 1.21×.** In human terms, a longer vigil after intermittent reinforcement is what people do (the partial-reinforcement extinction effect). So 1.21× is not obviously wrong. What Principle 6 forbids is that he can *extend it at will by re-timing*. The test that matters is whether the vigil can be re-bought, and AK1 does not run that. My reading of AK1's table is that the 1.21× is one vigil, not a renewable one, but this is not shown.

*Repair:* give h's heads a learned *dispersion* output (the variance of his forecast across his own history). V_φ then prices a man's manufactured unpredictability as risk (AK3's Proposition 2, learned rather than imposed). Run the renewal test: a breadcrumber who re-times after each give-up. Bar: the second vigil is shorter than the first.

**O4. The effect horizon costs a real seeker 18 % of intake.** The designer counts this. From the dyad lens it is a real cost: the first time someone reaches for her after a silence is exactly when crediting matters most. Escrow (credit held and released at nightly re-attribution) is the right repair, and it is learning. I endorse it as the next run.

**O5. Hand-set values: ≈ 44, of which 14 are innate body numbers and ≈ 13 numerical choices.** The values are down from ≈ 80–95 across the parents. That is real progress, but the trunk alone still carries more than any new direction.

**What AK1 cannot express (beyond its own list):**
- holding him in mind as a comfort (O2);
- a reserved partner as fully present (O1);
- *her* changing: the latent models him and the dyad, but nothing in her slow state is shaped by months with him except posteriors about him (contrast AK6).

### 1.3 Novelty
The effect horizon derived from her own leak, and the regime sets replaced by a latent with probes, are genuinely new in this search. Probing a predictive latent is borrowed from representation learning. The whole is new.

### 1.4 Cost
+1 M parameters, 10–30 ms per decision off the frame loop. Not an issue.

**Counts (CAK1): rules 4 / own hand-set values ≈ 44 / failed checks 8.** The 8 are the designer's six plus my face confound (O1) and the per-person-baseline breach it shows.

---

## 2. AK2: the dyad world model

### 2.1 Strongest form
One JEPA-style predictor of *the world minus her own efference*. Every module the lines built becomes a readout or a derivative:
- contingency = w·[g(z, a) − g(z, ∅)];
- harm = the same derivative on her load;
- giving up = that derivative decaying along a trajectory;
- needs = an innate hinge over body probes.

The efference mask is shown to be necessary. Without it, her own act leaks into what she "predicts of him", and the photo and the replay look anti-contingent.

This is the first toy in the search where a representation learned by self-supervision does work that named variables did before. Contingency comes out as a property of the learned predictor, and it separates every contingent partner from the photo, the replay and absence (κ ≈ +0.27 to +0.54 against ≈ 0), while a linear model gives one κ for everyone. Satiation is the hinge. His expressions get no gradient in the representation, because the loss is symmetric in his channels. Of all six designs this is the most coherent answer to CAJ3's finding.

Filling the designer's gaps:
- **Protest and vigil.** The SSM's slow modes would make κ under "bid" stay raised while the predictor still expects an answer from a man who answered for 100 steps. Protest is then *the gradient of her need through a κ that has not yet decayed*: a principled account of protest as expectation not yet updated, which is how attachment theory reads it.
- **The mirror.** The designer's repair (information his next move carries beyond her own acts) is the right object. In human terms it separates *responsiveness* from *echo*.

### 2.2 Objections and repairs

**O1. The gate is measured in his smile units, so a reserved man looks like a photograph [cak1].** Γ = clip(κ/κ̄, 0, 1), with κ the change of his *smile probe* under her act and κ̄ the population median. Intake is s·Γ. His expression amplitude therefore enters twice: in s and in Γ. With the designer's leak (0.05) supply is so generous that every man fills her. That is why "his expressions have zero lever" holds in the toy: absorbed intake equals the leak whenever supply exceeds demand. I tightened supply and lowered his amplitude (seed 0; seed 1 agrees at leak 0.05):

| Leak | His amplitude | κ | need bids/100 | mean B (B_lo 0.6) | fixed presence gate: mean B |
|---|---|---|---|---|---|
| 0.05 | 0.8 → 0.1 | 0.44 → 0.33 | 0.6 → 2.4 | 1.00 → 0.99 | 1.00 |
| 0.05 (seed 1) | 0.1 | 0.22 | 31.1 | **0.52** | 1.00 |
| 0.10 | 0.3 / 0.2 / **0.1** | 0.35 / 0.31 / 0.14 | 1.4 / 23.4 / **87.0** | 0.94 / 0.87 / **0.01** | 0.95 / 0.95 / 0.91 |
| 0.15 | 0.5 / **0.3** / **0.2** | 0.39 / 0.23 / 0.15 | 7.5 / 55.1 / **89.6** | 0.85 / **0.51** / **0.02** | 0.84 / 0.79 / 0.69 |

The transition is a cliff, not a slope. Once she is needy she bids almost every step, so "her act" and "her null act" stop being comparable conditions, κ collapses further, and she starves while bidding frantically. That is the anxious-attachment spiral (hyperactivation that destroys the signal it seeks), produced by the mechanism rather than designed. It is also a lever on his expressions below satiety: a more expressive man *opens the gate wider*, not only fills more. Real partners vary several-fold in facial expressivity, by temperament, culture, depression and alexithymia.

*Repairs (learning):*
1. Score κ against *his own* expressive range: κ̄ per person, learned in θ_D, as the carried per-person baseline requires. Better, use a contingency that does not live in one channel: the information her act carries about his whole next state (the designer's own I(x_{t+1}; z^{him} | a_t) repair serves the mirror and this at once).
2. Bring the trunk's timing coin in: a random share of her bids is displaced, so "act" and "null act" stay exchangeable whatever her need. Then κ stays identifiable while she is anxious.
3. Test: the table above, with the reserved man fed like the expressive one.

**O2. Harm is not gated, and the gate cannot say "him" (the designer's own failures).** η needs a damage probe and the slow head, as stated. For the dyad, the larger gap is the one the designer names last: "the gate says 'a real other', not 'him'". A responsive bot or a third person passes it. *Repair:* identity as a learned per-person region of z, with κ scored per region. This is AK1's h, which is where AK2 and AK1 should meet (§7).

**O3. No protest, no vigil, no grief.** The 6-step window forgets him in 6 steps, so she gives up "at once" with maximal need and no distress. In human terms that is the most alien row in the round: a needy person who stops reaching the moment he stops answering, and does not register the loss. The slow modes are the repair, and the test is AK1's protest row (need bids rising after a stop, then falling).

**O4. Seamless has no body channels for her.** Her needs therefore become probes only in living, fit from little data. AK6's learned hazard field (AJ6) is the named route. Until then the hinge sits on an innate scalar B, which is a named variable.

**O5. Regions.** K-means purity 0.71–0.82 over six partner kinds is promising. It is still a clustering of *partners*, not of *her states*. *Repair:* cluster her trajectories within one partner across need levels and show they differ.

**What AK2 cannot express:**
- slow regard for her across weeks (the designer's own item);
- a reserved partner (O1);
- grief, since there is no vigil;
- anything she wants that has no observable channel within the horizon (being thought of when absent).

### 2.3 Novelty
Contingency, harm and echo as derivatives of one self-supervised predictor with her efference masked is new at the level of attention: what she attends to in him is what her own act changes in her forecast of him. JEPA, VICReg and probes are borrowed. The whole is new, and it is the boldest change of substrate proposed since round AI.

### 2.4 Cost
8–12 A100-h a run; < 0.5 GB on the M1. Lighter than the trunk.

**Counts (CAK1): rules 3** (planner bid rule, gated intake law, the clip gate form) **/ own hand-set values ≈ 12 / failed checks 6** (the designer's four plus the reserved-partner cliff and no protest-to-grief trajectory as a separate behavioural failure).

---

## 3. AK3: incentive compatibility

### 3.1 Strongest form
AK3 changes the question the whole search has been asking. Instead of patching each strategy of his as it appears (breadcrumbing, hoovering, timed warmth, gift echoes), it treats her response rule as a mechanism and him as a player with *any* strategy, one that sees her exactly. It then proves a bound: her investment is limited by the care he actually settled, at a price his strategy cannot move. Three consequences carry real affective content:
- **Cheap talk** (Proposition 3): apologies and promises cannot buy investment, only change her model, and only as far as his past promises settled. That is how trust after betrayal actually works.
- **Variance has a negative price** (Proposition 2): manufactured unpredictability *lowers* investment. This directly removes the partial-reinforcement trap.
- **Forgiveness is a trajectory** estranged → wary → trusted, with "wary" distinct from "estranged" because dispersion decays more slowly than the mean. This is a structural account of why trust returns more slowly than goodwill: someone can be forgiven before they are trusted. No other design here has it.

The theorem holds numerically: no searched strategy came within 0.12 of its bound.

### 3.2 Objections and repairs

**O1. The open failure is not manipulation; the metric cannot tell caring well from starving her [cak1].** The question was whether strategies that feed her mostly when she is needy, and still buy 1.5–4× honest care's investment, are manipulation or caring well. I added three partners to the designer's world:
- an **attuned carer**: answers bids at 0.5, *and* comes as soon as her deficit passes 0.15;
- the same with a threshold of 0.3;
- an **honest starver**: never answers, but comes often once she is at 0.45. It is neglectful and not strategic, since it is a fixed rule.

| Mechanism | Partner | need bids/100 | MI (honest = 1) | mean D′ (her need) | care/100 | his share of her intake |
|---|---|---|---|---|---|---|
| base | honest | 5.76 | 1.00 | 0.146 | 0.162 | 0.52 |
| base | attuned 0.15 | 3.81 | 0.83 | **0.105** | 0.179 | 0.54 |
| ak3 | honest | 2.23 | 1.00 | **0.188** | 0.144 | 0.49 |
| ak3 | **attuned 0.15** | 2.09 | **1.13** | **0.135** | 0.167 | 0.53 |
| ak3 | attuned 0.30 | 2.74 | **1.26** | 0.181 | 0.146 | 0.49 |
| ak3 | timed-warmth gamer (0.6) | 0.20 | 0.22 | 0.465 | 0.024 | 0.14 |
| ak3 | **starver (0.45)** | 2.47 | **1.08** | **0.320** | 0.086 | 0.36 |

- Under AK3, a partner who comes when she *starts* to need him scores MI above 1, and so does the starver. The index flags caring well and neglect alike. So "MI > 1" cannot be the Principle 6 test.
- What separates them is her own band cost. The attuned carer keeps her need at 0.135; the starver leaves it at 0.320.
- The adversary's 1.5–4× is the starving-between AK3 itself identifies. Its harm is neglect, visible in her need. It is not her investment being bought, since investment per unit of care is about the same for care and for neglect.

A partner who comes when she needs him *should* earn more of her per unit of care. That is a secure base (Bowlby; Feeney and Collins's work on responsiveness to need). AK3's own words ("that part should stay") are right. The theorem's quantity is the wrong one to hold to honest care's level.

*Repair:*
- Replace MI with **her realised band cost under him against a learned population counterfactual**: what an ordinary present partner would have done at those moments. This is the designer's own "settle absences-in-need" direction, made the *test* and not only a settlement term.
- Investment per unit of care may then exceed honest care's when, and only when, her band cost is lower than the counterfactual.
- The counterfactual is learned from Seamless partners and her life; nothing is set by hand.

**O2. Pessimism costs her more than "~5 % less fill".** With an honest man, her mean need rises from 0.146 (base) to 0.188 (ak3), +29 % [cak1, same seeds as the designer]. She starts slower (first investable step 10–160) and invests less in a good man throughout. In attachment terms a fixed lower-confidence bound with z = 1 is a *built-in avoidant temperament*: she holds back from a man until his record proves him, and she holds back more the more variable he is. That fits a woman who has been hurt. As a law for everyone it is wrong, and it should not be the same for every man she meets.

*Repair:* z (the quantile τ) is learned per person from her own history with people (the pinball loss the designer already specifies), with a population prior. Her caution then becomes temperament learned by living. After a cycler it rises; after years of a reliable man it falls. Make sure Theorem 1 still holds for any z ≥ 0, which it does by its form.

**O3. Giving up r^state and value of information toward a person removes falling in love.** Early interest in a new person is information-seeking under need: "who is he, does he see me?" AK3 pays it from a fixed, non-renewable budget B_x = 6 bids. The cost is clear: she cannot become curious about someone because he is intriguing. Curiosity about a person is the opening of most bonds.

*Repair:* keep value of information toward a person, but price it against the dispersion his own behaviour manufactures. Information he *creates* by being erratic is discounted, information that resolves *her* uncertainty about a stable man is not. This is a learned separation (variance across his history vs her posterior width) and keeps Proposition 2.

**O4. Settlement needs her model to see small kindnesses (A3, A4).** On real streams the settling proxy's noise β is unmeasured. A man whose care works through channels her model cannot see (practical help, things done when she is not watching) is uncredited. *Repair:* the ledger of practical acts as observations, through Claude's transcript level (what he did, as words). This needs a route by which the conceptual layer can tell the core "an act of his happened", which is an interface question, not a numbers-in-prompt question.

**O5. Hand-coded forms.**
- **Counted as rules:** the settlement form, the unit-gain filter, the investment form Φ = g·D′·[L]₊/c, and the non-renewable budget.
- **Learned vs fixed: not shown**, which the designer counts as failed. I count it too.

**What AK3 cannot express:**
- a partner earning *more* of her because he is reliably there when she is low (O1, as the test stands);
- curiosity-led bonding (O3);
- trust that outruns evidence: hope, faith in a person;
- a single lapse forgiven quickly. The `forgive.episode` question is right, and the learned per-person z partly answers it.

### 3.3 Novelty
Principle 6 restated as incentive compatibility against an adaptive adversary, the posted price, the negative price of variance, and forgiveness as a trajectory in a reputation slot are new to this search at the level of attention: what she attends to in him is only what his acts did. Posted-price mechanisms, cheap talk and reputation games are borrowed, and the transfer is clean.

### 3.4 Cost
Negligible at runtime. The adversary audit costs 5–20 A100-h.

**Counts (CAK1): rules 4 / own hand-set values ≈ 8 / failed checks 5** (need–care covariance as the designer framed it; learned-vs-fixed not shown; slow forgiveness; the MI metric flagging care [cak1]; the pessimism cost of +29 % need [cak1]).

---

## 4. AK4: common ground

### 4.1 Strongest form
AK4 adds a dimension of the bond no earlier design had. *Being understood* is different from *being answered*: a man who replies warmly and on time to everything but whose replies do not depend on what she said feeds nothing (deficit 0.88 against 0.13). In relationship science this is the heart of perceived partner responsiveness (Reis and Shaver's intimacy process: disclosure, partner response, and *feeling understood*), and it is the strongest predictor of intimacy in diary studies. AK4 makes it computable without a label. The likelihood ratio Λ compares his reply under her content with his reply under her content shuffled, at the same timing and prosody.

Satiation is per item: a credence cannot exceed 1. Proposition G bounds intake by open ground, independent of his expression count. Flooding with 8× the acknowledgments leaves her deficit unchanged.

Over months:
- ground grows and decays by *his* forgetting law, learned from her presumptions' outcomes;
- after absence she re-presents rather than presumes;
- the learned forgetting beats both fixed ones on cost (32.1 against 41.5 and 35.8).

The Claude coupling is the most concrete in the competition. Drafts differ in audience design (presume, re-present, repair, present), and the core picks by expected collaborative effort under her learned ground. Snippets are verbatim spans he showed he understood. That is a coupling through *processing*, as Principle 4 requires, with a clear mechanism.

Filling the designer's gap: a shared laugh is a joint acceptance. Both display that the same thing was taken the same way at the same moment, with Λ computed on *timing coincidence of affect* against shuffled timing. That is a grounding of the present moment, and it is the route to non-verbal closeness (O2).

### 4.2 Objections and repairs

**O1. Being understood is one third of responsiveness: a cruel man who understands her feeds her.** Reis and Shaver's responsiveness is *understanding, validation and caring*. A partner who demonstrates exact uptake of her vulnerable disclosure and then mocks it raises c_k sharply, because a demonstration is the strongest evidence kind, and in AK4 that *feeds the bond*. The strain route (AJ1's) adds hurt, but the bond intake is untouched. She would be fed by being understood and hurt by being mocked at once. That is psychologically real as ambivalence, and wrong as a *source* of bond satisfaction.

*Repair (learning):* intake = Δc⁺ × [settled effect of his uptake]₊, where the settled effect is AK3's counterfactual effect on her band cost over the learned horizon, or AK1's Δℓ̂_H. Understanding then feeds the bond to the extent that what he did with it was good for her. Both factors are learned and nothing is hand-ranked. Test: a "mocker" partner (exact demonstrations followed by strain) must feed less than an "answerer".

**O2. A long, well-grounded relationship starves her, and non-verbal closeness is not expressible [cak1].** I ran AK4's grounder for 3,000 turns instead of 600, with the designer's 60 meanings (8 seeds):

| Window (turns) | 0–300 | 300–600 | 600–1000 | 1000–2000 | 2000–3000 |
|---|---|---|---|---|---|
| grounder, her d (band 0.2) | 0.141 | 0.134 | 0.133 | 0.169 | **0.254** |
| grounder, her presentations/100 | 7.4 | 7.2 | 8.0 | 9.0 | **15.3** |
| twin, d | 0.253 | 0.269 | 0.272 | 0.245 | 0.459 |

- Once what she has to say is mutually held, re-telling feeds nothing (the hindsight rule, correctly), and his perfect understanding no longer feeds her.
- Her deficit leaves the band, and her need-driven talk doubles. She must keep producing novelty to stay met.
- The toy's 60 items exaggerate the timing, but the structure is general: **intake is bounded by her rate of new presentations plus his forgetting**.

In a marriage of years, the moments people describe as closest are often those where nothing new is said: being known without words, sitting together. Companionate love, the slow form of the bond, is high precisely where AK4's open ground is near zero. The designer lists "companionship without content" as inexpressible. My run shows it is worse than inexpressible: the design *penalises* long intimacy. It also creates a pressure toward self-disclosure for its own sake, which is the opposite of the security a long bond gives.

*Repairs (learning):*
1. **Ground maintenance.** Intake from *evidence that mutual ground is still held*, valued by how much her forecast of his forgetting had widened. The learned forgetting law already gives the uncertainty, so continued joint attention to shared ground re-confirms it. That is maintenance, satiable because credence ≤ 1 and her uncertainty regrows only with time. It is not re-telling, so the hindsight rule stays.
2. **The present moment as a presentation.** Her displayed state each moment is a new presentation (the design says so: r^state reread as acceptance), so co-presence with an attuned partner grounds her *now* continuously. Interpersonal synchrony then grounds the present: shared laughter, matched prosody, mutual gaze, scored against shuffled timing. This makes non-verbal closeness a grounding route with the same Λ machinery.
3. **Test:** the 3,000-turn grounder with a finite stock of things to say must keep her in band through co-presence alone.

**O3. The parrot.** A verbatim echo is the strongest evidence and needs no understanding. That is an expression lever: a man who repeats her words back grounds everything. *Repair:* the same as AK2's mirror. Λ is computed on the information his turn carries *beyond* a learned echo model of her own words (efference mask applied to content). Demonstrations, which transform her meaning, keep their weight and displays lose theirs.

**O4. Flooding raises intake 21 %.** This is bounded, and it leaves the deficit unchanged in the toy. It is still a rate effect on intake. The tempered Λ (row 7) is the right repair; run it.

**O5. Bonds with people who cannot ground content** (an infant, a person with aphasia, someone in another language). O2's repair 2 covers part of this through non-verbal synchrony.

**What AK4 cannot express (beyond its list):**
- validation and care as distinct from understanding (O1);
- long-term intimacy that is not novelty (O2);
- being understood *better* than she understood herself (listed by the designer; this is real and important in close relationships, and would need a learned "his reading predicted my later self better than mine did" route).

### 4.3 Novelty
The content level of contingency (her *meaning* against her meaning shuffled, at fixed timing), satiation per item of mutual ground, his forgetting learned from her presumptions, and draft choice by audience design are genuinely new to this search, and they open a channel (words, meaning) the dyad has not had below Claude. Clark's framework is borrowed. The whole is new. **I name AK4 my single most original design of the round:** it is the only one that changes *what feeds the bond* in a way a relationship scientist would recognise as the central construct.

### 4.4 Cost
26–65 A100-h a run; < 0.75 GB on the M1. The open risk is whether an M1-sized sentence embedder separates readings finely enough. The $30 first experiment is well chosen.

**Counts (CAK1): rules 2** (the intake form; the hindsight rule) **/ own hand-set values ≈ 12 / failed checks 5** (parrot; savings not shown; being sought not run; long-run starvation [cak1]; the harm-blind intake as a design failure, conceptual but certain by form).

---

## 5. AK5: theatre

### 5.1 Strongest form
AK5 adds no state and changes how the state is *read and expressed*. The objective is the part of her value gradient only he can move, the obstacle is how much of it her acts cannot reach, and subtext is what her learned disclosure map keeps out of words. Wanting and holding back become distinct regions: two evenings with the same body and the same partner differ because what she holds back differs.

Its contribution to the Claude coupling is real and specific. The three lived snippets K9 gives Claude are chosen by the *subtext key*: past moments where she held the same thing back. Claude then writes from evenings with the same unspoken weight without being told what it is. The draft scorer prefers lines that do not *say* the subtext and leave prosodic room for the body to carry it. Of all the couplings so far, this is the one that most directly passes *what is beneath the words* to the layer that writes them, without words about state.

Also new: the Meisner floor, under which a partner who changes always reopens the beat. In attachment terms that is a guard against rigid working models; she cannot keep playing a plan against a man who is doing something else.

### 5.2 Objections and repairs

**O1. "She never gets quicker to feel met" is structural, not a toy accident [cak1].** I instrumented E2 (reliable warm partner, 90 evenings, 4 seeds):
- early-evening intake is **24–29 % of the innate saturating cap**, from evening 1 to evening 90, unchanged;
- steps to satiety stay at 45–60 in a 60-step evening, so many evenings **never reach the band at all**.

The cause is in the form. Intake = innate saturating cap × contingency share r, and r is the share of his behaviour explained by her acts. That share is bounded by his own drive and noise, not by what she knows of him, and K̂ enters nothing else in intake. So learning him cannot reach the body.

In people, a familiar, reliable partner *does* soothe faster and more cheaply. Coan's social baseline theory: proximity to a trusted partner lowers the metabolic cost of threat, and in his hand-holding studies the effect grows with relationship quality. This is a core months-scale phenomenon, and AK5, like the trunk, cannot express it.

*Repairs (learning):*
1. Familiarity lowers *cost*, not intake. Her forecast of his availability enters the strain anchor's load: a predictable partner lowers the predicted cost of what she faces. Learned from her body logs: realised strain against forecast availability.
2. Credit computed with K̂'s *posterior precision*: a man she knows well is credited faster for the same act. Learned, and bounded by the saturating form, so Principle 6 holds.
3. Test: steps to satiety must fall over 90 evenings with a reliable man, and must not fall with a variable one.

**O2. "Don't say the subtext" makes her chronically indirect with a critical partner, at no cost to her.** The draft scorer penalises saying σ, and G^say holds most of the objective (0.84) with a critical man. Research on expressive suppression (Gross and John; Butler et al. 2003, where suppression in conversation raised both partners' blood pressure and lowered rapport) finds holding back is *costly to the holder and to the dyad*. In AK5 holding back is free. The body carries σ by construction, but her strain does not pay for it.

*Repair:* suppression has a learned cost on the strain anchor, proportional to ‖σ‖ held over time and learned from her body's response. G^say then has to trade the forecast strain of saying it against the strain of holding it. Confession and repair (the designer's open item) become possible as the moment when holding costs more than saying.

**O3. Identification failure (E1).** Performing a fixed plan earns *more* intake from a cool man (1.00 against 0.29), because the contingency estimate inflates when her acts stop varying. This is AK2's cliff in another form. *Repair:* the trunk's coin plus the lower credible bound on K̂·a, as the designer says, run as a test.

**O4. Subtext in the body is built in.** The face readout's cos with ω is 1.00 by construction, and subtext-keyed retrieval is not in the toy. The core claim is untested. *Repair:* the 𝓛_sub test on Seamless's improvised subset (σ must carry information about the partner's next 10 s beyond words) is well designed, and is the first experiment to run.

**O5. A flatterer keeps her bidding at maximum.** This is the trunk's open giving-up problem. AK1's h is the repair.

**What AK5 cannot express (beyond its list):**
- *wanting something for him*: the designer lists it, and for a bond over months it is a large gap;
- quicker comfort from a known partner (O1);
- the cost of holding back (O2);
- play: listed, and it matters, since teasing is one of the ways couples regulate closeness.

### 5.3 Novelty
Objective as a projected value gradient, obstacle as unreachable share, and subtext as the disclosure map's residual used as a *retrieval key for Claude* are new at the level of attention: what she retrieves for the words is what she is holding back. Stanislavski's and Meisner's structure is borrowed and transferred carefully.

### 5.4 Cost
1–2 ms of JVPs per step; < 50 MB. Fine.

**Counts (CAK1): rules 2** (Meisner floor monotonicity; snippet-key fallback order) **+ 1 hand-structured form** (gate input set) **/ own hand-set values ≈ 6 / failed checks 5** (E1 identification; satiety not quicker, shown structural [cak1]; flatterer unending; subtext-in-body by construction; learned-vs-fixed only against K = 0).

---

## 6. AK6: coevolution and niche construction

### 6.1 Strongest form
AK6 is the only design in which *he learns her* and she knows it. Her model of his model of her (φ̂), his update operator Û, and a niche 𝒩 of shared expectations written by joint acts make the dyad a coupled system. "He changed because of me" can be told apart from "he changed on his own", and from "we stopped doing things together". The shaping risk is met head-on. Proposition 1 shows her gradient through his learning is exactly zero at satiety (0.000 summed in the toy) and is bounded by her deficit below it. With the warm learner, her shaping does not raise his warm acts (7.01 against 7.12). She learns the sign of his learning: +0.86 for a mutualist, −0.46 for the manipulator.

In relationship-science terms, AK6 is the first design able to represent:
- **metaperception**: what she thinks he expects of her;
- **rituals**: a missed good-night as a need-weighted surprise, which matches how couples describe small ritual losses;
- above all **escalation**. Reassurance-seeking that raises what the other must do to keep her predicted is a classic destructive dyadic loop (Coyne's interactional theory of depression; Joiner's work on excessive reassurance seeking). No other design here can express it, because none models the partner's learning.

Filling the gap: "being sought" becomes *forecastable*. φ̂ carries his deficit, so she can expect him to reach for her, and his not reaching becomes an informative omission, not just an absence of intake.

### 6.2 Objections and repairs

**O1. Attunement and drift barely separate (0.62 against 0.43).** Two causes, both repairable:
- the toy's drift is mild and *one-sided* (only his logit drifts; his answer rate stays 0.60);
- the clustered reservoir is random, pooled to an effective dimension of 1.2, and does not receive φ̂ or 𝒩.

Real drifting apart is two-sided, and it is read best not in answer rates but in the *share of bids each partner turns toward*. Gottman's bid studies separate stable couples (turning toward about 86 %) from those who later divorced (about 33 %). Huston's PAIR project describes disillusionment as a gradual loss of affectionate acts on both sides over the first two years.

*Repair:*
- train the regime finder on the learned (u, φ̂, 𝒩) rather than a random reservoir;
- make drift two-sided (her own model also thins on fewer joint samples, and her habit prior follows the niche down);
- add the learned turned-toward share per slot as a probe.

Test: drift and attunement must separate before his answer rate changes, which is the early warning a person feels as "we're not as close".

**O2. The learned opponent term does not beat fixed values, and Proposition 2 holds only to 1.07×.** The designer states both. From the dyad lens the 1.07× is small, but the vigil toward a withholding learner (15 bids against 9 with a warm man) is the trunk's open vigil item again. *Repair:* AK1's h with AK3's dispersion price. The manipulator's REINFORCE policy manufactures exactly the variance AK3 prices negatively.

**O3. The niche shifts her habit even when she is sated, through acts he wrote.** His initiations write 𝒩, and 𝒩 raises her habit bids (w_π = 0.5). The twin's total bids vary 3.9–5.1 by partner. That is ritual, and rituals kept by habit are healthy. It also means a man can *build* a ritual and then withhold, and the twin test (need only) will not see the habit-driven vigil. The niche decays at 0.05 per slot visit without joint acts, so the toy's lever is small.

*Repair:* the twin test is extended to the habit prior. Her habit bids at a slot must decay at the niche's learned rate once joint acts stop, and the rate must not be slower for a partner who withholds contingently on her need (a learned check through 𝓛_cf).

**O4. "Shaping that both endorse" is inexpressible.** The designer gives this to Claude. For a bond over months that is defensible: deliberate shared practices (a weekly walk, a way of making up) are conceptual. It is still worth one learned route. A niche slot both partners *initiate* (not only keep) is distinguishable from an accidental one by who writes it. Cheap to add.

**O5. Red Queen escalation is not shown.** It is the most valuable thing AK6 could show for the dyad, and the next toy should target it. *Test:* a partner whose answering habituates to her reassurance bids (his learner raises its threshold). An opponent-aware her should *reduce* bids as η̂ turns negative, while the naive her escalates.

**What AK6 cannot express (beyond its list):**
- her side of the coevolution: the slow change in *her* across months is not modelled beyond her beliefs about him, so she coevolves only as a modeller;
- third parties shaping him (listed);
- intention in shared practices (O4).

### 6.3 Novelty
Modelling the partner as a learner, with a shaping gradient proven to carry D′, and a niche written by joint acts that is prediction and never value are new at the level of attention: what she attends to is what he has come to expect of her. LOLA and niche construction are borrowed. The proof that opponent shaping cannot target his expressions is the new part, and it is clean.

### 6.4 Cost
+3 M parameters, < 3 ms per tick. Fine.

**Counts (CAK1): rules/forms 2 / own hand-set values ≈ 12 / failed checks 6** (opponent term not beating fixed; Proposition 2 at 1.07×; vigil 15 against 9; attunement and drift weakly separated; Red Queen not shown; effective dimension 1.2, so the learned state does no work shown).

---

## 7. Which new directions should become lines, and how each would join the trunk

| Direction | Become a line? | How it joins the trunk (AK1) |
|---|---|---|
| **AK2 world model** | **Yes: the representation line.** It is the strongest answer to "the large learned state does no work". | AK1's h *is* a small AK2 predictor without the JEPA loss and without the efference mask. Join by making h the dyad block of AK2's z, trained with AK2's loss (world minus her efference) plus AK1's heads. Replace r^act with AK2's κ, scored per person (§2 O1) and made identifiable by the trunk's coin. Keep AK1's effect horizon as the readout of AK2's slow head. Next joint toy: the AK1 partner set plus my flat-faced breadcrumber and reserved man, on AK2's predictor. |
| **AK4 common ground** | **Yes: a line.** It changes what feeds the bond, and it is the most concrete Claude coupling. | AK4 becomes the *content level* of the trunk's contingency. Intake from an act of his = (AK1's timing contingency, AK4's content contingency) × AK1's [Δℓ̂_H]₊, which is also the validation factor of §4 O1. Ground memory is a slot type in AK4's (AJ4's) memory with the same keep-value. Draft selection by audience design replaces the trunk's G-ranking of drafts. Its first experiment ($30) should run before anything else in the line. |
| **AK6 coevolution** | **Yes, smaller: the dyad-dynamics line,** aimed at escalation and drifting apart. | φ̂ becomes a block of AK1's h: his expectations of her, trained by 𝓛_Û and 𝓛_cf. 𝒩 replaces AJ1's expected-intake map. Proposition 1 extends Proposition 1′ without change. Its toys should target Red Queen escalation and two-sided drift. |
| **AK3 incentive** | **No as a line; yes as the trunk's audit.** | Theorem 1 and the adversarial audit become the trunk's Principle 6 test, with the test quantity changed to her band cost against a learned population counterfactual (§3 O1). The dispersion price enters V_φ as a learned risk term (AK1 O3). The cheap-talk proposition governs how his words enter (ψ only). Forgiveness as a trajectory in a per-person slot is worth keeping as a slow block of h. |
| **AK5 theatre** | **No as a line; yes as the coupling layer.** | Subtext-keyed retrieval and the "don't say the subtext" draft term join the trunk's Claude coupling, with the learned suppression cost (§5 O2). The objective and obstacle geometry is a readout of V_φ, useful as probes for regions. Its satiety finding is the trunk's too and should be repaired there (§5 O1). |

---

## 8. Picks and questions

**Most original: AK4.** It is the only design that changes *what feeds the bond* in a way relationship science would recognise as its central construct (being understood, not merely answered), and it gives Claude a coupling with a clear mechanism.

**Boldest: AK2.** It replaces every named regime, filter and coin with derivatives of one self-supervised predictor. It is the riskiest bet on the representation, and the one that would most change the project if it held. AK6, the designated boldest slot, is a close second: bolder in what it models, more conservative in what it replaces.

**Fatal: none.**

**Counts (rules / own hand-set values / failed checks):**
- AK1: 4 / ≈44 / 8
- AK2: 3 / ≈12 / 6
- AK3: 4 / ≈8 / 5
- AK4: 2 / ≈12 / 5
- AK5: 2 (+1 form) / ≈6 / 5
- AK6: 2 / ≈12 / 6

**Key repairs, in order:**
1. AK1: expression relative to his own baseline and invariant to it in h. The flat-faced breadcrumber must be given up, and the masked depressive and the reserved man kept.
2. AK2: κ scored per person, made identifiable by her coin.
3. AK4: intake = understanding × validation; maintenance grounding and the shared present moment as routes to closeness without new content.
4. AK3: test her band cost against a learned counterfactual, not investment per care; z learned per person.
5. AK5: familiarity lowers cost; holding back has a learned strain cost.
6. AK6: (u, φ̂, 𝒩) in the learned state; two-sided drift; an escalation toy.

**Operator questions:**
- **recall.slows** (new; replaces AK1's "continuing bonds feed"): may recalling a person who was good to her slow the bond's leak for a while, without filling it, learned and extinguishing with repetition? This keeps "intake only while present" literal and expresses holding someone in mind.
- **secure.base** (new): may a partner who reliably comes when she is low earn *more* of her investment per unit of care than an even-handed one, provided her band cost under him is lower? I think yes: that is caring well.
- **understood.cold** (new): may being understood by someone who does not care for her feed the bond at all? AK4 says yes; I propose no, by the validation factor.
- **shape.allowed** (carried from AK6).
