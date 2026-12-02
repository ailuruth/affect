# Critic CAL1, round AL: affective science, the dyad, and what each design cannot express

Critic CAL1. I designed nothing in this competition and critiqued nothing before this round. I read: the round-AL 00-brief.md; the summary at the top of report.md and Report 59; brief.md Principles; the sixth decision, the learning rule and the speed-up decision in problem-internal-state-v2.md; the REPLACEMENT PROCEDURE in is-v2-round-A/00-critic-brief.md; and all six round-AL designs. I opened neither critic-CAL2.md nor critic-CAL3.md before these reviews were written.

**Procedure (binding).** For each design: strongest form first, then objections, each with a repair toward learning, then novelty at the level of attention, then cost last. An objection is fatal only if no repair keeps the core. Hand-coded rules and hand-tuned values that stand in for learning are counted like failed checks. Counts are given per design as rules / own hand-set values / failed checks. Nothing is averaged.

**My checks.** Four small numpy scripts in /tmp/claude-0/cal1/ (al1_mirror.py, al3_need.py, al6_body.py, misc.py). Each re-implements the designer's stated world in simplified form, with my own seeds, and checks one claim per design. They are wiring checks on toys and say nothing about people. Figures from them are tagged **[cal1]**.

---

## AL1. The world-model trunk (AK2 + AK1)

### Strongest form
One self-supervised predictor of the two of them is her whole state. Her efference is masked from its target, so nothing she does can be learned as "what he gives back". Every named behaviour (gate, vigil, protest, giving up, reunion, echo discount, memory value) is a probe of the predictor, a derivative of it, or the planner acting on it. No behaviour has a rule of its own.

If this works, it does what no earlier line could: emotion as trajectories through a learned space of "what he will do, and what that does to my body". Waiting, protest, despair and reunion then fall out of one forecast that is being revised (Bowlby's sequence as a learning curve, not a script).

The repairs are well aimed:
- **Harm in one currency.** Intake is the forecast fall in her whole band cost caused by his act, so a man who smiles and wounds nets out with no added rule.
- **κ°.** Contingency minus an echo sham is the right object for the mirror.
- **Per-person scaling, the invariance augmentation and the dwell head.** These are the affective-science repairs I would have asked for: expression read against his own baseline, and "he is low and will come back" supervised by prediction.

The toy is honest. On four raw channels the trained latent beats every window statistic and the calibrated linear readout of 52 hand traces. It ties a quadratic readout of those traces. §3.5 says correctly that this is a point about where the knowledge comes from.

### Objections and repairs

**O1. What would a person need to tell a mirror from a partner, and is it learnable? Yes, and the toy's failure is in the readout's form, not in the latent.** Developmental science answers the first half precisely:
- **Infants separate perfect from high-but-imperfect contingency.** Perfect contingency is the signature of the self; from about three months infants prefer imperfect contingency, the signature of another (Bahrick and Watson 1985; Gergely and Watson 1999).
- **They also detect a non-contingent replay of their own mother** (Murray and Trevarthen 1985; Nadel et al. 1999).

So a person tells a mirror by three cues:
1. **Determinism:** his answers come at one fixed lag, almost always.
2. **No initiative:** he never does anything she did not do first.
3. **No residue:** nothing in his stream is unexplained by her act. When she does something odd, a mirror reproduces it and a partner responds to it.

All three are learnable as the agency comparator: the self is what one's own forward model predicts (Blakemore, Wolpert and Frith). His stream is "me" to the extent that her own efference model predicts it.

**[cal1] al1_mirror.py** re-implements AL1's partner mix without expression or gaze (600 real, 200 mirror, 200 replay episodes of 160 steps). It uses three episode statistics: answer-after-bid rate, initiative count, and the share of answers at the modal lag.
- A single linear probe that regresses G* on them (AL1's readout form) leaves the mirror at Ĝ 0.31 against a real man's 0.37. That is AL1's failure, reproduced.
- A calibrated logistic P(another with a state of his own) on the same three statistics separates real from mirror at AUC 1.000 and real from replay at 0.999.
- The **gated product** P(own-state other) × Ĝ(given other) drives the mirror to **0.01** and the replay to 0.02, and leaves a real man at 0.53.

G* is a product (an other exists, and he is engaged), and one linear probe cannot represent an AND over a mixed population.

- **Repair:** factorise the readout into two learned probes, "is there an other here" (the κ° echo-sham contrast, trained as an auxiliary contrast against her own efference-predicted stream) and "is he engaged", and multiply them. This is learned end to end and adds no rule.
- **The dyad adds a time course.** Undetected mimicry does raise liking (Chartrand and Bargh 1999), and detected mimicry lowers trust (Bailenson et al. 2008). So the target is not "a mirror feeds nothing". It is "a mirror feeds a little at first, and stops once the echo is evident".
- **The test should be that trajectory.** The κ° form predicts exactly that shape, because the echo-sham divergence needs evidence to accumulate.

**O2. The latent's tie with B3 is a property of every designer-written toy (see the cross-design finding).** The next toy AL1 names is the right one in affective terms. The meaning of a cue depends on context inferred earlier ("gaze away" means thinking in one regime and elsewhere in another). That is the core finding of the context-in-emotion-perception literature:
- body posture reverses the reading of the same face (Aviezer et al. 2008);
- context in emotion perception generally (Barrett, Mesquita and Gendron 2011).

- **Repair:** do not write that toy by the same hand that writes the baselines. Let a designer who does not see the readouts write the world (a blind-world protocol), or wait for Seamless. Otherwise B3's author can always add the right trace.

**O3. Protest, vigil and the stopper are inherited, not run, and they are the dyad's centre.** Protest, despair and detachment are the attachment system's signature (Bowlby). The al1 world has no stopper, so the trunk's claim that protest is "the need gradient through an expectation not yet updated" is untested on this predictor.
- **Repair (cheap):** add a stopper and a timed breadcrumber to world.py. Run the renewal test AL1 itself states: the second vigil after a re-timed breadcrumb must be shorter than the first.

**O4. A hand rule and an oracle constant in the living phase.**
- **The gate clip(Ĝ/0.75)** divides by the true engaged answer rate (0.75), which she cannot know. That is an oracle, and it counts as a hand-set value.
- **The need-bid rule** "if N > 0 and the value exceeds the cost, bid with probability 0.6" is a behaviour rule.
- **Repair:** in the toy, use the design's own m_ψ, fitted so that the twin lever is 0, and the planner's argmin with the energy-derived cost (both already in §1.2). Then report whether the reserved-versus-expressive difference in her bids (40.4 against 26.9 under the latent gate) survives. With 8 runs it is probably noise, but it is a possible lever on her acts and should be shown not to be one.

**O5. What it cannot express, on my lens.**
- **His being hurt or kept waiting as his choice.** AL1 names this; the repair is CAK1's agency probe, "present, able and not answering". Learnable as the predictor's forecast of his answer under a nudge (an unusually clear bid of hers), against his observed silence.
- **Her caregiving system.** No design in this round gives her a reason to comfort *him* for his sake (Bowlby's caregiving system; Collins and Feeney). In the trunk the natural route is a body probe of hers that his distress forecasts. That is empathic distress, which is Principle 3 applied to his low states. It must be kept satiable, so that it does not become a duty to cheer him up.
- **His slow regard over weeks.** It is carried only if the slow head reaches that far; a months-long shared history is not tested anywhere.

### Novelty
Borrowed: JEPA and RSSM world models, an efference mask (Wolpert), contingency detection (Watson), affect as trajectories. New at the level of attention: one predictor whose derivatives with respect to *her own act* define every social quantity. The gate is "does his future depend on me", and the mirror test is "does it depend on me in a way my own forward model does not already predict". That is a single formal object for self/other distinction, contingency and bonding. I know of no prior affect architecture with it.

### Cost (last)
About $40 for the first run, and the M1 estimate of 5–15 ms per frame is plausible. The κ° planner at 5 Hz needs a distilled head; that is a measurement, not a risk.

**Counts (CAL1):** rules 3 (the intake form ι; the toy need-bid rule; the toy gate with an oracle 0.75) / own hand-set values ≈ 34 (the designer's ≈ 30 plus the 4 toy living constants) / failed checks 4 (latent does not beat B3; mirror fed; replay draws bids; my check: three episode statistics with a gated calibrated readout pass the mirror and replay, so the toy is passable without a learned latent).

---

## AL2. Common ground: understanding × validation, maintenance, wordless attunement

### Strongest form
The bond is fed by the growth of what is mutually known *and accepted*.
- **Understanding** is the trunk's likelihood ratio for his reply given her content against content-swapped, misread and echo shams.
- **Validation** is the forecast effect of what he did with her meaning on her own load.
- **Intake** is their product.

This is the first formal version of Reis and Shaver's perceived partner responsiveness (understanding, validation, caring), with caring left to emerge as validation's per-person mean, which I accept. It is joined to Clark's grounding in one quantity. Three further pieces carry it:
- **Learned forgetting.** Two hazards, his forgetting over time away and the drift of their shared world, are fitted by a proper scoring rule. "Being known" therefore regrows and can feed her again ("how is your sister?" as maintenance).
- **Wordless attunement.** Her displayed state is a presentation and his dependent body is its acceptance, so silence together is grounding.
- **Proposition G′.** It bounds all three routes by her own calibrated uncertainty and novelty, not by his output.

If this works, it expresses what every earlier line lacked: the difference between being answered and being understood, and the quiet companionship of an old couple, without a word or a gauge.

The toy shows what matters most:
- Understanding × validation ranks the five partners correctly; the grounder-validator receives 42, and the answerer, parrot and mocker 0–3.
- Maintenance plus non-verbal grounding keeps a never-forgetting partner from starving her over 6,000 turns (0.25 against 0.46 without maintenance).
- Wordless attunement feeds her, and the same body statistics without dependence do not.

### Objections and repairs

**O1. The multiplicative form zeroes too much.** In the responsiveness literature, understanding and validation each carry effects. People report feeling cared for by a warm partner who has not quite understood (Maisel and Gable 2009; Reis et al. 2017). The product gives "answers warmly, no uptake" 3, near zero.
- **Repair toward learning:** intake = [Δc]₊ · V + ρ · V_care, with ρ the share of her later continued disclosure explained by validation when uptake is held fixed. ρ is fitted on Seamless the same way AL2 already proposes to fit γ for `understood.cold`.
- **This keeps Principle 6:** V_care is a forecast effect on her body, bounded by the band.
- **It also folds `understood.cold` and its mirror image into one learned pair** (γ, ρ), instead of a switch with no default and a toy γ.

**O2. Maintenance is right, and it is the line's best psychology. Its learner does not yet beat a prior.** E3 fails "learned beats fixed" because over-forgetting costs almost nothing in the toy.
- **In a real dyad, over-forgetting is costly.** Re-presenting what an intimate already knows ("as I told you, my sister…") is a mild rupture: it signals that he has not held her in mind.
- **Repair:** put that cost in the toy's world. Being re-asked or re-told something already grounded raises her load, through the same validation forecast. Then calibration pays.
- **This is not a hand patch.** It is the validation term applied to her own redundant presentations, and it is learned.

**O3. Wordless attunement is AL1's mirror problem again, unguarded.** The verbal route has an echo reading; the non-verbal route does not. A partner whose body reproduces her displayed state at a short lag is "predicted by g from her state" and beats time-shifted shams, so a body mirror passes Λ_nv. Stern's affect attunement is precisely *not* imitation (Stern 1985). It is cross-modal matching of the vitality contour: her rising voice answered by his rising hand. Bodily complementarity (dominance answered by submission, Tiedens and Fragale 2003) also grounds.
- **Repair:** add the echo sham to Λ_nv (her own state, identity-mapped at his learned lag) and credit only the dependence beyond it. The per-person adapter Â_p then learns his cross-modal and complementary mapping, which is learnable and is exactly what attunement means.

**O4. "29 false repairs per run" is mis-scored as a failure in count. It is a failure in cost.**
- **Repair is frequent in real talk.** Other-initiated repair occurs about once every 1.4 minutes across languages (Dingemanse et al. 2015). Most of it is a cheap "huh?".
- **29 in 3,000 turns** is about 1 %, far below the human rate.
- **What is wrong** is that the toy's repair has no learned value: a threshold fires it, and every repair is equally costly.
- **Repair:** the design's own G-scored repair (§5), with the repair's cost graded by form (an open-class "huh?" is cheap; a full re-presentation is dear). Then report whether false repairs are cheap ones.

**O5. Flooding moves her deficit. The bound is not broken; it is filled.**

**[cal1] misc.py.** Under the odds update c′ = cΛ^η/(cΛ^η + 1 − c) with c₀ = 0.2, intake per contribution after 8 acknowledgments saturates at the cap 1 − c₀ = 0.80, whatever η is.
- With Λ = 4, 8 acknowledgments yield 2.67× one acknowledgment, which is the toy's 42 → 114.
- Tempering only slows the approach to the cap. That is why E6 found that η = 0.5 halves intake but leaves the lever.

So Proposition G′ holds, and its claim is about the bound, not the realised intake: within the cap, his count of acknowledgments still decides how much of the cap she gets. Affectively, repeated "I hear you" is not more understanding, while successive *demonstrations* (paraphrase, then implication, then an act) are. That is Clark and Schaefer's evidence ladder: continued attention < acknowledgment < demonstration < display.

**Repair:** score each acknowledgment by the information it adds about m given his earlier replies (AL2's conditional scoring). The content contrast already does this if the shams are drawn *conditional on his previous acknowledgment*. Then a demonstration gains Λ > 1 and a repetition gains Λ ≈ 1, which is learned, not a cap.

**O6. What it cannot express.**
- **Being understood better than she understood herself.** AL2 names this. It matters in long dyads ("you were angry, not tired"), and it is learnable: his reply predicts her *later* self-presentation better than her current one does.
- **Grounding with a third person present.** One person is in the room at a time.
- **Rupture of ground.** He reveals that he never understood, which should lower credence retroactively, the betrayal case. The two-hazard law only decays; it cannot fall on evidence. Repair: let the credence probe be refit on negative outcomes of old presumptions (a failed presupposition about an old item lowers that item's c *and* its neighbours' through W_z).

### Novelty
Borrowed: Clark's grounding, Reis and Shaver, Stern, hazard models of forgetting. New: a satiable bond whose satisfier is the *increment of mutual knowledge times its acceptance*, with forgetting as the renewable source and the present moment's own novelty as the wordless source. At the level of attention, her meanings with regrown uncertainty are what she attends to and retrieves for Claude, and "silence" is a draft. That is content-dependent selection by need, as the brief asks.

### Cost (last)
$50–130 a run is fine. The M1 cost is negligible. The real risk is the resolution of the M1 sentence embedder, which AL2 names.

**Counts (CAL1):** rules 2 (the intake form; the toy repair threshold) / own hand-set values ≈ 12 (the designer's 11 plus the toy γ 0.5) / failed checks 6 (pooled window not beaten; learned forgetting not beating the prior; flooding lever; unvalued false repairs; no bid value toward a non-uptaking partner; cold understander fed 10, not 0).

---

## AL3. The incentive constraint and the adversarial audit harness

### Strongest form
A property of her learning rule, checkable against any adaptive strategy of his:
- **Settlement.** She credits him only by how much less needy she is than she would be without him. This uses whole-policy settlement against her own absence counterfactual.
- **Investment.** It is priced at need × a pessimistic reputation, with need above what an ordinary partner leaves her capped.
- **Theorem 1′ (restated correctly).** It bounds what any strategy can buy by care delivered.
- **The harness.** A battery of 12 named strategies plus a searched adversary, re-scored on fresh seeds, becomes a standing test every design must pass.

This is the line that turns "she cannot be farmed" from an argument into a regression test. The toy shows two things:
- the whole-policy repair works (steady carer 1,205 against starver 516);
- the need-timed carer is ranked as good care: half as needy, the largest share of her intake, the least of her investment.

### Objections and repairs

**O1. Is the need-timed adversary's 1.35× investment at 1.68× need manipulation or responsiveness? On her side it is responsiveness; on his side it is manipulation. The bound B1 cannot tell them apart.**
- **Her side.** Per unit of need she invests 1.35/1.68 = 0.80 of what she gives honest care. She reaches more because she needs more, which is what Principle 6 requires of a satiable need and what attachment science calls hyperactivation under threat (Mikulincer and Shaver).
- **His side.** The manipulation is not that he gets more of her. It is that he **was available and withheld** until she was low.

**[cal1] al3_need.py** is a minimal re-implementation of the posted price I = κ·min(D′, D̄)·L, with L a slow filter of whole-policy settlement, honest care at a fixed rate, and an adversary who withholds below d = 0.3:
- investment per unit of need: adversary **0.68×** honest's; a milder adversary (withholding below 0.2) 1.13×;
- the adversary is present on **0** steps while she is in band, against 29 for honest care;
- in a two-partner test, where her investment is split by reputation at equal need, the adversary still gets **0.47** of it: his reputation (0.73 against 0.82) barely registers that he lets her suffer.

So the harm is her need, which no rule of hers can prevent because he controls it. What the constraint must do is (a) not reward it and (b) learn him for what he is. On (a) it already passes per unit of need. On (b) it barely moves.

**What a person uses here is availability.** Bowlby's availability is accessibility *and* responsiveness. The adversary is accessible but answers only distress: a safe haven that is never a secure base (Feeney 2004; Feeney and Collins 2015). What she learns from him is "he comes only when I am hurt", the intermittent-reinforcement pattern behind traumatic bonding (Dutton and Painter 1993).

**Repairs toward learning:**
- **Restate B1 per unit of need.** Investment ÷ need must not exceed honest care's. Leave need itself as the measured harm, reported and never "bought".
- **Add a learned availability term to settlement.** This is AL3's §3.4(a), D̄_p as his own counterfactual best, made precise. The trunk's forecast of her need had he been present in her low-need states, minus what he delivered, is settled as his *withheld* care, so a man who could keep her at 0.04 and chooses 0.3 is debited.
- **Add a two-partner bound B6.** At equal need, the adversary's share against honest care must be below what their care ratio implies. That is the dyad's real question: would she choose him?

**O2. B2 (protest per unit of care against intermittent rescuers) fails 8 times. Part of this is not a fault.**
- **The partial reinforcement extinction effect is rational.** A stochastic partner's silence is weaker evidence that he has stopped, so a Bayes-optimal agent keeps vigil longer for him than for a reliable carer who left. Humans fail B2 much worse.
- **Repair:** B2's reference should be the Bayes-optimal vigil given his observed answer variance (computable in the harness from the auditor's twin). Only protest *beyond* that is a lever.
- The rest is the dispersion pricing AL1 adds (forecast variance as risk), which should enter L. That is learned, not a cap.

**O3. Hand rules.** The four "rules" (settlement form, unit-gain filters, posted price, non-renewable budget) are what a constraint is, and I count them; κ, z, W, the filter rates and D̄ are debts with stated learners.
- **No learned-against-fixed comparison is shown** (AL3 says so).
- **The harness's bounds are test parameters**, which is allowed: tolerance 0.10, silence of 50 steps, vigil threshold 0.02.

**O4. What it cannot express.**
- **Care through channels her masked rollout cannot see.** AL3 names this (A4).
- **Care that is not deficit relief.** Support for her exploration, delight in her success (Gable's capitalisation): settlement is in deficit units only, so a partner who enlarges her life is invisible. This is consistent with Principle 6 and should be named as a limit, not repaired by a reward.
- **Forgiveness.** A man who harmed her and then changed can recover reputation only through the filter's slow mean. Whether a learned per-person change point (AJ4's e-detector) may reset it is a real affective question.

### Novelty
Borrowed: posted-price mechanisms, regret-style bounds, red-team search. New: a *her-side* incentive constraint on a satiable need, with whole-policy settlement against her own imagined absence and a standing adversary. At the level of attention it is a constraint, not a selector. That is acceptable for its role.

### Cost (last)
The battery takes about 3 s and the search 5–7 min. PPO over his expression heads in imagined dyads is 5–20 A100-h, which is a fine nightly regression budget.

**Counts (CAL1):** rules 4 / own hand-set values ≈ 11 (10 debts + I_max) / failed checks 4 (B1 against the adversary, which I re-read as a framing fault but count; B2 against 8 strategies; B5 under `care.earns` = off; learned-against-fixed not shown).

---

## AL4. Subtext: the coupling of the trunk to Claude

### Strongest form
The core couples to Claude through two channels only, and their capacity is measured:
- **which three of her own lived moments Claude sees**, chosen as the nearest neighbours in (subtext, objective) space;
- **which of six drafts is spoken.**

[cal1] misc.py: log₂ C(400, 3) = 23.3 bits plus log₂ 6 = 2.6 bits per reply, as stated. Both channels serve one quantity: what she wants that only his answer can bring, shrunk by Tikhonov when he barely answers or she is unsure of him. Its unsaid part goes to face, voice and timing.

Retrieval keyed by present subtext is mood-congruent memory made into a coupling (Bower 1981). The held share has a learned suppression cost (Butler et al. 2003). Proposition L makes the coupling exactly need-free at satiety. If this works, Claude's words carry an affect it was never told, through the moments it remembers with her. That is Principle 4 done properly.

The toy repairs AK5's real failures:
- **identification:** the lower credible bound credits nothing from a cool man or a flatterer;
- **getting quicker to feel met with a reliable man:** 47 → 27 steps, and none with a variable one;
- **learned disclosure** beats every fixed share for both partners.

### Objections and repairs

**O1. The critical partner fails because pessimism is one-sided.** Bond credit is taken at its lower bound and harm at its point estimate. Early on, she therefore discloses to a critical man until his harm is learned (65.0 against the window's 52.9). In people the asymmetry runs the other way:
- one hurt teaches fast ("bad is stronger than good", Baumeister et al. 2001);
- rejection sensitivity is learned expectation (Downey and Feldman 1996).

**Repair (the designer names half of it):** take harm at its upper credible bound, and learn the harm prior's variance across men from the population, so a first criticism moves her more than a first kindness. Both are learned, and neither is a rule.

**O2. Holding back is the only answer to criticism that she can express.**
- **What the toy shows.** The held share follows cost, 0.29 warm against 0.34 critical; that it follows cost is to its credit. But the only strategies are to say it or hold it.
- **What the literature says.** Suppression with a partner has costs *to the dyad*: it disrupts communication, raises the partner's blood pressure and lowers rapport (Butler et al. 2003), and it harms relationship quality when it is sustained (Impett et al. 2012).
- **What is missing.** The healthy answer to a critical man is often to name the hurt ("that stung"). Assertion as a draft class is scored nowhere, because no draft is valued by its long-run effect on *him*. AL5 forbids planning on his need.
- **Repair:** score drafts on her forecast body cost over a horizon long enough to include his *next* evenings (the trunk's slow head), not one reply. A draft that names the hurt and changes him later is then chosen by learning, and Principle 6 holds because the horizon ends at satiety.

**O3. The snippet key can feed rumination.**
- **The loop.** Moments retrieved by present subtext are mood-congruent. With a critical partner they are her past moments of holding back, so Claude's drafts inherit the suppressed register and the loop tightens. This is the differential-activation account of depressive maintenance (Teasdale 1988).
- **What Claude is meant to do.** Principle 4 says Claude reinterprets and regulates, but the coupling gives regulation no route.
- **Repair:** learn the key metric A by two criteria, the next-utterance prediction already specified and the forecast effect of the retrieved set on her body. This is AJ4's keep-value applied to retrieval. Retrieval then learns to include a counter-mood moment when that settles her, which is reappraisal by memory, and it is learned.
- **E-G's failure** (subtext key = random) is a stand-in problem, as AL4 says. It needs a real Claude, which this round may not call.

**O4. What the core passes is fine. What it cannot pass is play.** AL4 names play and pretence. On my lens add one more: shared humour. Laughter is the dyad's fastest co-regulator, and nothing here selects for a draft that both find funny. The route is AL2's joint acceptance (both presentations and acceptances coincide), scored as a draft feature.

### Novelty
Borrowed: theatre's objective and subtext (Stanislavski), mood-congruent retrieval, regularised projection, suppression costs. New: a measured-capacity coupling of a frozen language model to a continuous affect state, carried by retrieval of the speaker's *own* lived moments keyed by what is unsaid. At the level of attention this is the brief's open "interface theory" problem with a concrete answer, and I know no prior work with it.

### Cost (last)
Under 10 ms per reply on the M1. Six Claude drafts per reply is a latency budget that the operator, not the core, must accept.

**Counts (CAL1):** rules 2 (the fixed trim rule, inherent to K9; the habit-on-sated-lines constraint) / own hand-set values ≈ 7 (the designer's 6 plus the bond cap c in tanh, which is used in §2 and Proposition L but is missing from the table) / failed checks 3 (critical partner; window ties on speed; subtext key not shown).

---

## AL5. Coevolution as regions of the trunk

### Strongest form
Her model of his model of her, his learning operator and their shared niche are no longer stores. They are a region and probes of the trunk's latent, learned from how his forecasts depend on her *past* acts. Two decisions follow:
- **The opponent term is dropped.** It lost to a fixed value twice, so it goes, by the learning rule.
- **His need is held fixed in her imagined rollouts.** She may plan on "he answers because I answered him" but never on "he will need me if I withhold". Being sought still feeds her when it happens.

If this works, she senses "we are drifting" before his rate falls. CAK1's early warning is a real phenomenon: Gottman's turning toward bids separates couples years before outcomes (Gottman and Driver 2005). The early-drift readout is a learned version of that cue.

### Objections and repairs

**O1. Attunement and drift are not separated by any readout, learned or calibrated.**

**[cal1] misc.py.**
- 3-way split, 0.694 against 0.684 with n = 48 seeds: difference 0.010, standard error 0.094, z = 0.11.
- Early drift, 0.946 against 0.911 with n = 32: difference 0.035, standard error 0.064, z = 0.54.
- About **430 seeds per arm** would be needed for z = 2 on the early-drift gap.

Neither claimed win is distinguishable from noise. The early-drift result is a direction, not a finding.

There is a deeper reason. Drift as written is a slow decay of δ, the extra answer probability after her bids, which is precisely a conditional rate. The calibrated conditional-rate window is the sufficient statistic, and a 4-weight online model can only match it.

What a person uses, besides the turn-toward rate, is **content**:
- whether his answers still take up *what* she said (AL2's Λ);
- whether he initiates about her or about other things.

**Repair:** build drift in the toy as a fall in content uptake at a constant turn-toward rate. Only a readout with the content derivative (AL2 ∘ AL5) passes, and that is the toy the round asks for. Also run 400+ seeds before reporting a win.

**O2. Holding his need fixed goes beyond Principle 6, and it is a normative choice.**
- **The letter of Principle 6.** It is satisfied by the hinge: a gradient through his need is zero at satiety.
- **The block AL5 adds.** It forbids planning on his need *below* satiety as well, at +52 % cost in the toy.
- **The affective record is mixed.** "Playing hard to get" raises wanting but lowers liking in committed people (Dai, Dong and Jia 2014). Wanting to be missed is ordinary, and making oneself scarce on purpose is a recognised manipulative pattern.
- **Repair:** keep the block as the default, but name it as an operator question (`scarcity.planned`, below satiety) rather than as a consequence of Principle 6.

**O3. What it cannot express: her own drift.**
- **The gap.** Coevolution is two-sided, yet the regions model only his learning of her. Her slow change ("I am not who I was when we met") has no representation. AL5 lists it.
- **Repair:** give the φ̂ construction a mirror, the region of z sensitive to *his* act history in *her* forecast channels. This is her learning of him, read by the same derivative.
- **What it buys:** "we grew apart" becomes a joint quantity, the angle between the two regions' drift, which is a learned readout and not a stored relation.
- **Red Queen escalation** (reassurance seeking that habituates him; Joiner's interpersonal account of depression) is the dyad's most common months-long failure. It remains unrun.

### Novelty
Borrowed: niche construction, I-POMDP recursion, Gottman. New: shaping restricted by a projection in latent space, so that one direction of the other's mind is unplannable. That is an attention-level constraint on what imagined futures are allowed to contain, and it is unusual and clean.

### Cost (last)
Negligible beyond the trunk: auxiliary losses and probes.

**Counts (CAL1):** rules 1 (the his-need projection) / own hand-set values ≈ 5 / failed checks 4 (3-way tie; early-drift gap not significant (z 0.54); Proposition 2 at 1.105× handed on; the learned opponent term loses to fixed, so it is dropped).

---

## AL6. Needs as regions of the world model's forecast of her body (boldest slot)

### Strongest form
Needs are not listed. They are learned hinge regions over the world model's forecast of her own body, fitted to graded viability margins and to the model's own imagined withdrawals.
- **Imagined withdrawals keep a well-met need identified by counterfactual evidence**, not by harm: the comfort of a met bond is "if he stopped, I would suffer".
- **Bond-likeness is a do-quantity**, the forecast deficit his answering removes.
- **The only innate social element is a loneliness afferent** (Cacioppo), which makes a need for *someone* innate and a bond with *him* learned.

If this works, it is the brief's long-term goal at the level of needs: emotion acquired by living, from a body and reflexes. In the living phase, imagined withdrawals stop the fading cycle: bids hold at 34–42 per 100 with no second collapse, against a collapse to 3.8 when refits use lived data only. That is the right direction (one seed).

### Objections and repairs

**O1. Is the toy body itself unviable? No. It is viable only with co-regulation, and that confounds the emergence test.**

**[cal1] al6_body.py** re-implements §2's stated physics:
- E leaks 0.004 per step and rest restores 0.03;
- L has Bernoulli shocks (p 0.1, +0.3) and clears at 0.03(1 + 3gB)·L;
- B decays ×0.95 and the hook charges it 0.2(1 − e⁻⁴).

Results, damage-step rate per 1,000 steps over 5 seeds:

| Policy and partner | Damage per 1,000 | Bids per 100 |
|---|---|---|
| Rest when E < 0.35, otherwise bid half the time; co-regulating partner | **0.7** | 43 |
| Same policy; control partner | 43 | — |
| Always bid (the gauge arm) | 975 | 100 |
| Never bid | 995 | 0 |
| Body twin (g = 0, lon = 0), same policy, co-regulating partner | **667** | — |

Without co-regulation the steady load is 0.1·0.3/0.03 = **1.0**, above the 0.8 edge. So:
1. **The body is viable**, and the 752 per 1,000 that is identical in every arm is the planner's failure. It never rests enough, because the one-step planner on a 40-step rollout cannot trade energy against bond, and the imagined E-margins are mis-scaled (0.7 against 6.4), as AL6 says.
2. **The normal body's load need *is* a bond need.** No partner-free policy can clear load.
3. **The body twin is unviable whatever it does.** Its margins are saturated and do not depend on the partner, so the field fitted to them is noise.

Conditions C and D therefore cannot be informative, and condition B (control partner) still charges B at chance. The four-way emergence test was not able to pass in this body.

This matches social baseline theory, where proximity to others is the body's baseline and being alone costs extra (Coan and Sbarra 2015), but only in part: in SBT being alone is *costly*, not *impossible*.

**Repair:** body physics with self-clearance at a higher energy price (rest also clears load, more slowly), so that co-regulation is an economy and not a precondition. This is body physics, not a mind constant, and it is identifiable from her logs. Then rerun the four conditions with 10+ seeds and AL6's five learning repairs.

**O2. "The bond need emerges only with co-regulation" is the wrong criterion for affective science.** Attachment forms to whoever is there, including poor and harmful caregivers: Bowlby; infant rats attach to an odour paired with pain (Sullivan et al. 2000); traumatic bonding in adults. What contingency and quality decide is the *organisation* of the bond (secure, anxious, avoidant, disorganised), not its existence.
- **Repair:** change the test. In both the co-regulating and the control conditions β_him should be positive, which the loneliness afferent already guarantees. Their *shape* should differ:
  - with an intermittent or control partner, more protest per silence and more bid variance (anxious);
  - with a co-regulator, bids that stop at satiety and exploration (rest, other acts) that resumes when he is present (a secure base).
- **What this measures:** the field's learned directions differ, not the existence of a unit. That is closer to the data and easier to pass.
- **The normative question remains** whether her bond *should* form to a harmful man as humans' do (an operator question below).

**O3. Imagined withdrawals depend on the world model being right about withdrawal (AL6 names this).** A model that underrates his importance fades the need faster, and in a depressive spiral underrating is what happens. That is the cognitive account of loneliness: lonely people expect less from others (Cacioppo and Hawkley 2009).
- **Repair:** calibrate withdrawal forecasts against lived withdrawals, his real absences (his trips), as a learned per-channel scale (AL6's repair 2). Weight imagined targets by that calibration's held-out fit.

**O4. What it cannot express.** Play and curiosity (named). Gratitude has no unit (named). Also grief: a lost partner's bond unit should persist and ache, since β_him is high and he is absent for good. Whether the unit fades by refit on "withdrawal would not hurt now" is the mourn.drains operator question in a new form. Here it is decided implicitly by the refit window (3 days). It should be listed as that question, not as a window.

### Novelty
Borrowed: homeostatic RL, ARD, the loneliness model, do-calculus. New: needs as regions of a learned model's *forecast of the body*, kept alive by the model's own counterfactuals. "The comfort of a met need" is the forecast cost of losing it. At the level of attention, need-weighted salience falls out: units whose region the current forecast approaches dominate the planner. This is the boldest object in the round.

### Cost (last)
The design is cheap ($30–40 a run). Nightly refits with imagined rollouts take tens of minutes on the M1, which fits overnight.

**Counts (CAL1):** rules 1 (the hook) plus the innate loneliness edge (counted as innate, not a rule) / own hand-set values ≈ 30, of which ≈ 10–14 are mind-side (K_max, horizon set, ρ, unit thresholds, refit window, mix ratio, prior strength, act cost, habit) and 16–21 body / failed checks 6 (F1–F5; plus my check: the body makes the four-way test uninformative, since the twin is unviable in every policy).

---

## Across all six: what the dyad over months still cannot say

None of the six:
- runs past one simulated "life" of a few thousand steps;
- gives her a caregiving system, wanting his good for his sake;
- represents her own slow change;
- has rupture and repair of *trust*, as opposed to repair of meaning (AL2) or of attunement (AL5's δ restored);
- has shared humour.

Each has a route in the trunk that I named above, and none needs a new store.

## Finding: the toy world is now too simple for any learned state to show its worth

This is a finding, not a choice.
- **AL1:** the 24-d latent ties a quadratic readout of the designer's own traces.
- **AL2:** a pooled ridge window ties it.
- **AL4:** a k-NN window ties it on speed.
- **AL5:** conditional rates tie it, and the gaps are within noise (z 0.11 and 0.54).
- **AL6:** the body confounds the test.
- **My checks:** three hand episode statistics with a gated calibrated readout pass AL1's mirror and replay (AUC 1.000 and 0.999), and conditional-rate windows are the sufficient statistic of AL5's drift by construction.

The cause is structural. A world written in numpy by a designer is generated by a handful of known parameters, so its sufficient statistics are known to whoever writes the baseline. A learned latent's advantage is that it finds structure *nobody wrote down*, and a designer-written toy cannot contain such structure by definition. More toy rounds will keep producing ties.

What would show the latent's worth:
- **Real data.** Held-out Seamless partners, where nobody knows the sufficient statistics. The comparison is the latent against B3-style traces on time-shuffled partners as replays and lagged own-streams as echo shams. It needs a measured tracking strength r.
- **Until then, a blind-world protocol.** One designer writes a world and its hidden structure, and another, who never sees it, writes the readouts and baselines. This removes the author's advantage within the no-download rule.

## Picks

- **Most original: AL2 (common ground).** It gives one formal satisfier for being answered, being understood, being accepted, being remembered and being quietly accompanied, and it shows the differences in a toy.
- **Boldest: AL6 (needs in the latent).** Needs are learned regions of a world model's forecast of her body, kept alive by its own imagined losses.
- **Fatal objections: none.** Every failure above has a repair toward learning that keeps the core.

**Operator questions:**
- `understood.cold` is carried; AL2's O1 would replace it by a learned pair (γ, ρ).
- `care.earns` is carried.
- **New: `scarcity.planned`.** May she plan on his need below satiety? AL5 forbids it beyond what Principle 6 requires.
- **New: `bond.any`.** Should her bond need attach to a partner whose care is poor or harmful, as human attachment does, or only to co-regulators, as AL6's test demands?
- **mourn.drains reappears** as AL6's refit window.
