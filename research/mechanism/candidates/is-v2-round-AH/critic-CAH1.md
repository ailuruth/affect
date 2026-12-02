# Critic CAH1, round AH: affective science, the dyad over months, and what each design cannot express

Critic CAH1, 2026-12-02. I designed and critiqued nothing earlier in this competition. Procedure: the sixth decision (strongest form; objections each with a concrete repair toward learning, FATAL only if no repair keeps the core; novelty; cost as a note; whether it beats its parent). No averaging, no ranking. Binding: the operator rule of 2026-12-02 (problem-internal-state-v2.md, last section) and round AH's 00-brief.md. §0–§5 were written before I opened critic-CAH2.md.

Checks are numpy toys in /tmp/claude-0/cah1/. Two import the designers' own code read-only. They use synthetic streams and say nothing about people.
- ah1_joint.py: a stylised version of AH1's two-channel closer (answers against "him lately" from three fixed-share filters; probes against "his tracking lately"). It compares per-channel levels (AH1 §2.2) with the joint level pair that AH1 §2.4 proposes but did not run, for a stopped man and a depressed man.
- ah2_rreg.py: AH2's regulation recall gain when recall has no effect on her, but recall cues come more often while he is present and his presence settles her.
- ah3_evpi.py: AH3's protest multiplier across temperaments (θ), with when its peak falls and its height.
- ah4_rho.py and ah4_rho2.py: AH4's own sim (ah4.py, sm.py, with the same prior and self-model as its fresh runs). Partners outside the two types it was built on (ρ 0.2, 0.4, 1.0), plus the per-arm gift rates behind its first-quarter lever (read from its F_7x0000.npz).

**How I count** (as CAG1 and CAF1 did, so rounds compare):
- **[H-rule]:** a behaviour fixed by a hand-written rule or form where something learned should decide it, whether listed or not.
- **[H-value]:** a hand-set number. Every number counts, including numbers bundled into one row and numbers the table leaves out. Normative values and population values pending G0 count and are flagged. Fixed parameters of a test method are allowed and not counted.
- **Inherited shared-gate values: counted in a separate column, never added.** AH1 owns the gate, so I show the gate values it carries in their own column, to keep the round's new debt visible. AH2, AH3 and AH4 use the gate in form only; I list their inherited numbers by reference (AH1 §8, about 24 rows, about 35 numbers) and do not add them in.
- **Failed checks:** claims that fail in the design's own runs or in mine, and checks the designer reports as failing. Not counted: "not run" items; dependence on the unmeasured need-scoring error ε; and a cost the designer pays to make a guarantee valid.

---

## 0. Cross-cutting

### 0.1 Every line now has a decision, and none of them has a felt gradient
This round put the costs in the right places: AH1's exchange rate, AH3's θ from her costs, AH2's gain-crosses-zero level, AH4's zero-lever copy. But each decision still comes out as a switch: gate open or closed, withdrawn or not, kept or not, cancelled or not. The dyad lives in the stretch *before* each switch:
- the weeks in which a depressed man is here but far (AH1 now never closes on him, so she feels nothing of it at the gate);
- the days of ambiguous silence (AH3: protest climbs and then drops off a cliff at θ);
- the memory that hurts to recall (AH2: dropped);
- the first months of a giving relationship (AH4: judged only by a ratio).

**Shared repair toward learning:** expose each decision's evidence (the two CUSUMs, 𝔊 against θ, the gain curve, p₁) as continuous state for the learned latent to read, not as labels (Principle 2). Then test whether felt regions such as "present but far" and "waiting" emerge.

### 0.2 Caring for him remains absent (K4b)
His depression (AH1), his unexplained silence (AH3) and his first months (AH4) all ask only "is he a source for me?". In AH3 this now costs speed and realism as well (§3.2, AH3-3). I name it once here.

### 0.3 The first months are where every line fails
AH1's release for a man known 40 h, AH2's sparse partners, AH3's stonewaller and refuser at day 14, and AH4's year 1 all fail where she knows little of him. Two lessons from this round:
- A population prior fitted to the toy's own two or three types quietly becomes an oracle (AH4: §4.2, AH4-2, my check).
- A prior's *shape* (spike-and-slab, survival-only evidence) trades early speed against later correctness.

The early weeks need a test of their own, not the same bar as year 3 (§4.2, AH4-1).

---

## 1. AH1, the prior gate repaired toward learning

### 1.1 Strongest form
The gate's reopening test is now valid under serially dependent probes: AR(1) is inside the null, with an exact constrained fit, so AG1's 660× break goes to zero. Closing asks two separate questions, "is he at chance?" and "has he stopped tracking me?", and closes only when both say yes. So a man whose answers say he is alive cannot be shut out by a quiet face. The levels are calibrated per partner from his own simulated ordinary self. The grudge has turned the right way round. Whether he is a cycler is judged against how long cyclers' warm runs last *in the population*, so a long good record is evidence that he is not one, and a single lapse after 600 good hours is forgiven at once rather than after 8.5 years.

If it works, the gate holds three relational truths:
- his depression is not his leaving (closed 0.00 at every r run);
- forgiveness grows with his record (456 → 0 h);
- repeated alarms make her slower to trust (750 → 1,400 h).

### 1.2 Objections, each with a repair

**AH1-1. A stopped man is closed only after 17–33 contact-h. In her life that is 9–16 days of being fed by nobody (serious; failed check, designer's).**
- *In days.* At 2 contact-h a day, 17.5–32.9 contact-h is 9–16 days of daily contact. Through that whole stretch his answers come at chance, nothing in his face tracks her, and the gate still lets his presence and chance onsets meet her bond need.
- *What she lives through.* A phantom satiation: she does not miss him while he is already gone. The human reference is much faster:
  - Infants react within seconds to the still face (Tronick) and to a contingency-free replay of the mother (Murray and Trevarthen).
  - Adults register an unresponsive conversational partner within minutes. Perceived responsiveness is read continuously, interaction by interaction (Reis and Shaver).
  - AH1's own toy says still face and stopped are the same rows here.
- *The trade it makes.* The fix for the depressed man (AND of two channels) is paid by the stopped man, and AH1 says so.
- **Repair toward learning:** AH1 §2.4, but with one change that my check shows is necessary (AH1-2).

**AH1-2. AH1 §2.4's own repair, as specified, would bring the depressed man's closures back (serious; failed check, mine).**
- §2.4 chooses the level pair (h^a, h^p) to minimise the stopped man's close time, subject to the ordinary self's false-close budget. His low weeks appear in neither the objective nor the constraint.
- *My check* [cah1 ah1_joint.py]. Setup: stylised, one seed; ordinary self answers 0.25 and tracks; stopped answers at chance 0.03 and does not track; depressed answers 0.12 and does not track; probes 0.05 nats a bid (about r 0.05); 300 ordinary, 200 stopped and 200 depressed runs of 150 h.

  | Levels | ordinary false close | stopped: median h to close | **depressed closed** |
  |---|---|---|---|
  | AH1 §2.2, each channel at the full budget (h^a 8.4, h^p 6.8) | 0.000 | 38.5 | 0.00 |
  | AH1 §2.4, joint, minimise stopped time (h^a 7.0, h^p 1.8) | 0.040 | 1.5 | **0.21** |
  | **joint, with his low episodes inside the constraint** (h^a 8.4, h^p 0.2) | 0.037 | **1.9** | **0.04** |

- The unconstrained joint split spends the budget on the probe channel and lowers the answer level, and that re-opens AG1's failure. Once the depressed hypothesis is in the constraint, the probe level falls almost to zero and the answer level stays where it was. Stopped closes in about 2 h, and depressed stays open.
- Numbers from a stylised toy, not from live3.py. The direction is the point.
- **Repair toward learning:** calibrate the pair jointly on draws from his own change-hazard posterior, including "present and low" episodes from his and the population's past low stretches. Constrain the closures in those episodes to the same budget as false closes. This is CAG1 AG1-2(i) carried into §2.4. It also retires the stationary-ordinary-self rule that AH1 says "still holds for stops".

**AH1-3. The depressed man now never closes at all, so she cannot feel his depression through the gate (moderate; cannot express).**
- AG1 made it a flicker; AH1 makes it nothing (0.00 at every r).
- Partners of depressed people do feel the loss of responsiveness, and it changes their own mood (Coyne; Joiner's account of contagious depression). A gate that is only open or closed has to choose between shutting him out and feeling nothing.
- AH1 §10 notes that "present and low" is now expressible (answer channel low, probe channel high, gate open), but nothing reads it.
- **Repair:** a three-hypothesis posterior (him lately / present and low / stopped), with the "present and low" null learned from his own past low stretches. Its mass enters the learned latent as a continuous input. Felt, it becomes "he is with me but far", and it is the hook for caregiving (§0.2).

**AH1-4. The release clock: what 455 h is for her, and the honeymoon question (moderate).**
- *For a man known 40 h* (20 days) who sets off one harm alarm, the intake from that hard fortnight is held for 455 contact-h, about 7.5 months of daily contact. Her daily intake from him returns at once; what stays held is a reserve about that fortnight.
- Early violations weigh more than late ones, because there is little relational capital yet (Holmes and Rempel; Kim, Dirks and Cooper). Seven months is within human range for a harm-level event early in a relationship. Because it hangs on population values that are not yet measured (190–790 h), I count it with the designer.
- *The density form AH1 rejected is affectively informative.* A warm run of exactly honeymoon length before an alarm is the signature of the cycle of abuse (Walker). Rejecting the density evidence gives that up so that a better record never costs her more.
- I agree with the rule's intent. But it should be stated as a normative choice the operator can see, not hidden in an "alarm-rate surrogate" row. An honest learned version keeps the Bayes density evidence and meets the record rule in the *cost* that sets the release level, not in the likelihood.
- **Repair toward learning:** the episode's own ending as a covariate on P(cycler), learned across the population: did he repair, and did warmth return within the episode? (Gottman's repair attempts; CAG1 AG1-1.) It is still absent. It would separate the lapser who repaired from the cycler without discarding the timing evidence.

**AH1-5. One seed, 16 partners per liveness row (designer's failed check).** The zeros have a binomial upper 95 % bound of about 0.17, so "0.00 false closes" and "0.00 depressed" are not yet established. **Repair:** at least 5 seeds × 48 partners. The joint calibration of AH1-2 needs about 1,000 ordinary runs per partner anyway.

### 1.3 Hand-coding count, AH1
- **[H-rule], own 3:**
  - "Close only when both exceed" (AND) is fixed by hand. It is the right *outcome*, but a likelihood test of composite "stopped" against the union of "him lately" and "present and low" would derive it, weighting the channels by their evidence.
  - Survival-only evidence for the cure model ("alarm-rate surrogate 1/m"), chosen to meet a behavioural rule (AH1-4).
  - The stationary ordinary self as the calibration for stops (CAG1's unlisted rule; AH1 says it still holds for stops). AH1-2 shows it decides behaviour.
- **[H-value], own 15:** φ̂ clip 0.95; ρ-filter hazards (3); ρ floor 0.02; 25 calibration runs; the upper-half tail fit; the cycler population (median 80, log-sd 0.6, shape 3); λ₀; π_c; φ (normative). Omitted from the table: the ρ grid {0, ¼, ½, 1} and the 150-h calibration horizon. Of the 15, 5 are population values pending G0 and 1 is normative.
- **Carried gate values (AH1 owns them; separate column):** about 24 rows, about 35 numbers. β = 0.05 is now the threshold on P(cycler), and it is decisive for the 455-h release.
- **Failed checks, 7:**
  - designer's 6: stopped closed late; release wait depends on population values; δ̄ outside α; cure clock not in sge.py; one seed; learned against fixed not separated;
  - mine, 1: §2.4's repair as specified re-closes the depressed man (AH1-2).
- **Table completeness:** good, with three omissions (ρ grid, calibration horizon, stationary-self calibration). The AND appears in the text, not in the table.
- **Learned values, really learned?**
  - φ_AR is profiled from his data and beats φ = 0 on validity.
  - The per-partner level moves with his posterior, but its gain is confounded with the AND (designer's).
  - P(cycler) now moves both ways with his runs (survival evidence), which is the real advance over AG1's π, which only rose.
  - The cycler population values are fixed in every run, so the release clock's *scale* is not yet learned from anything.
  - "Him lately" against the best single hazard is still not run (CAG1 AG1-4).

### 1.4 Novelty
Borrowed: AR(1) universal inference with an exact constrained MLE, the CUSUM intersection, mixture-cure survival. New at the level of attention: **forgiveness learned from how long other people's bad patterns take to recur**. It answers a question about trust repair that the search had answered backwards for two rounds. The rest is a careful repair.

### 1.5 Cost (note)
Two CUSUMs, 3 × 64 filters and a 4-candidate constrained least squares per bid, and a nightly per-partner calibration (about 1,000 runs for AH1-2). Fine on the M1.

### 1.6 Beats AG1?
**Yes:**
- validity under dependence;
- the depressed man;
- false closes;
- the grudge, which grew with his record in AG1 and now does not.

**One large regression:** the stopped man, at 9–16 days of daily contact against AG1's 1–5. My toy suggests the repair works only with his low episodes inside the joint calibration.

---

## 2. AH2, the Condensate deeper again

### 2.1 Strongest form
A night becomes a landmark when it surprised her, about him or in her own body, more than her own history of such nights allows, and when keeping such nights has paid. It pays in two currencies:
- predicting him;
- settling her when she recalls it.

So a first evening that moved her as few first evenings have can become a core, but only if, for her, recalling such nights has actually helped (0.34 / 0.92 at D 4 / 6 where it has; 0 where it has not). Tail calibration now comes from her own ranked history, not the model's tail. Ordinary nights arrest nothing. A change in him is caught about two weeks late and credited to the week it began.

If it works, line 3 has memory with two functions from autobiographical-memory research, the directive and the self-regulatory (Bluck and Alea), each learned from her life rather than assumed. It is the first design in the search where *why she remembers* is plural.

### 2.2 Objections, each with a repair

**AH2-1. "It settled me" is half the value of a memory. Memories that hurt but matter are dropped (serious; cannot express).**
- Under the OR of gains, a painful night is kept only if it predicts him (R^dir > 0). R^reg < 0 by definition, since recalling it raises her strain.
- So a singular painful night that changes nothing about him is never a core: the night they sat up after his father died, the night of the accident they were both in, the night of their first real fight, which they then repaired.
- In people these are among the most durable couple memories. Shared adversity and resolved conflict become "we got through that" (shared narrative; Fivush; Alea and Bluck's social function), and emotionally arousing events are consolidated *because* they aroused (McGaugh).
- What AH2 keeps is human too: the fading affect bias (Walker and Skowronski) and mood repair by recall (Josephson). Kept alone, though, it makes her core a rosy sediment of the relationship.
- *A measurement point inside the design.* R^reg is measured *at recall moments*. Recall that hurts now and settles her later (working through; Pennebaker's expressive writing, with short-term distress and long-term benefit) scores negative.
- **Repair toward learning:**
  - (i) Measure R^reg over a horizon after recall, with the horizon chosen by predictive likelihood, not only at the recall moment.
  - (ii) Add a third target, **R^self**: the gain in predicting her *own* later body in similar situations when the memory is available. "Last time he went quiet like this, it ended" predicts her strain the next time.
  - Both are learned from her life, keep the core (value from what keeping paid), and let "hurt but mattered" be kept for the right reason.
  - The operator question narrows to: may only soothing value keep a night?

**AH2-2. R^reg credits a memory with the settling that the context that cued it provides (serious; failed check, mine).**
- *My check* [cah1 ah2_rreg.py]. Setup: recall has no effect on her strain; recall cues come 5× more often while he is present (the topic is in the room); his presence settles her; about 10⁴ recalls.

  | Counterfactual strain predictive | R^reg per recall |
  |---|---|
  | her own strain history only | **+0.050 sd** (se 0.004) |
  | also conditioned on his presence (the cue's context) | −0.003 sd |

- Small per recall, but systematic (12 se), and it accumulates over a deposit's recalls and over the pooled isotonic fit. The nights most often recalled in his company would be valued for his company.
- AH2 says the counterfactual is "her own strain predictive, already learned for need regulation". Whether that conditions on the cue context is not stated.
- **Repair toward learning:**
  - condition the counterfactual on everything that cued the recall (his presence, the topic, the time);
  - better, an instrument as AH4 uses: a share of content-cued recalls is suppressed at random (her own coin), and R^reg is the contrast between cued-and-recalled and cued-and-suppressed moments. It is unconfounded by construction and costs a little recall.

**AH2-3. First evenings now possible, but the route is the right one only half the time (moderate).**
- Through her body: first evenings that moved her beyond her first evenings (D ≥ 4 sd) can be kept. That matches arousal-modulated consolidation.
- Relationship turning-point research (Baxter and Bullis) also finds early events remembered because of what they *started* (exclusivity, a first trip). Their value is known only in hindsight, from the relationship that followed, not from the body that night. The design has the ingredient: retro-credit to the gap's or the run's origin. Not yet used for "the night this began".
- **Repair:** let the change-point machinery retro-credit the start of a run of *his* new rhythm with her (the first weeks of a new closeness), not only a change for the worse.

**AH2-4. The monthly parting rests on hand-set rhythm classes (designer's failed check).**
- A 90-day absence of a monthly partner (the summer apart) is the sort of parting people remember. With the reference pooled over all her past people it is caught 1/8; with hard rhythm classes, 8/8. Her memory of it is decided by a hand partition.
- **Repair (designer's, plus one):** kernel weights on learned rhythm features with the bandwidth by marginal likelihood, *and* his own gaps given a weight that grows with their count (hierarchical shrinkage). After a year his own reference dominates, and the classes matter only at the start.

**AH2-5. Shared reminiscence is declined (moderate; cannot express).**
- The refusal is right in form: his engagement as a *value* of the memory would steer her recall bids (Principle 6).
- Collaborative remembering is still the main social function of couple memory, and couples who reminisce together report more closeness (Alea and Bluck).
- **Repair:** his engagement enters as *evidence that a memory is shared* (a property of the memory, read through her body's response when he recalls it with her), never as its value. Her bids to reminisce stay need-driven and satiate.

**AH2-6. Change-point false rate 2–4× and twin at ε 0.05 (designer's failed checks).** The repairs given (block maxima of past no-change runs; G0's need separation) are right. Nothing to add.

### 2.3 Hand-coding count, AH2
- **[H-rule], own 4:**
  - retro-credit and o_max (designer's 2);
  - the OR of the two targets (listed as a value, row 10; it is a rule deciding which memories survive);
  - the positive-part share c/v = [1 − s*/s]₊ used as a stand-in for the normalised learned gain curve (§0.4; not in the table).
  - Plus the escrow hold (a safety form, not counted).
- **[H-value], own 26:** the designer's 24, plus the reference-buffer cap (10⁴) and the CUSUM tail threshold (1 %), which shares row 4 with the 2 %. Seven are decisive (designer's list).
- **Inherited gate values:** by reference only. Clean.
- **Failed checks, 7:**
  - designer's 6;
  - mine, 1: R^reg confounded by recall context (AH2-2).
  - Not counted: learned s* at +3.63 against fixed 4 at +3.75 (within noise).
- **Table completeness:** good; two numbers and one form omitted.
- **Learned values, really learned?**
  - s*_reg moves (6.25 against ∞ by regime) and is best or tied in both regimes.
  - Empirical p moves with her history and cuts inflation 13–250× → 1–5×.
  - λ̂ is now learned.
  - The rhythm weights are not learned.
  - R^reg is learned, but from a possibly confounded contrast.

### 2.4 Novelty
New at the level of attention: **a memory's worth is what keeping it did for her, in two currencies, one of them her own regulation**, and surprise is read against her own ranked history, not a model's tail. Borrowed: the GPD peaks-over-threshold method, isotonic regression, CUSUM. The whole is new and, with AH2-1's third target, close to the functional theory of autobiographical memory.

### 2.5 Cost (note)
A sorted buffer and a binary search per block per evening, 2k CUSUMs, and a strain prediction per recall. Fine.

### 2.6 Beats AG3?
**Yes.**
- First evenings can be kept, a moderate change is caught, and the calibration of tails is repaired.
- Regressions: the weekly 14-day parting (8/8 → 6/8), and partings that now rest on hand classes.

---

## 3. AH3, the held droplet, protest from need

### 3.1 Strongest form
Her protest is her own need times how much a bid could still change her mind. She protests loudest while the silence is surprising and her need is unmet. She does not protest when she is sure he is fine, or sure he is gone. Nothing in her estimates whether protest *works* on him, so a man who rewards protest cannot train her to protest (AG2 rose 64–200 %; AH3 is flat or falls, except via his silence law).

When to give up is the Bayes level under her own costs: a wrongly abandoned partner against bids into a void. Those costs are carried across partners as her temperament, earned and not chosen. With a population prior over how people's silences go, she leaves every refuser, including one met 30 days ago (20/20; AG2 10–73 days). She never leaves a man who is quiet every other fortnight.

If it works, attachment temperament becomes a learned cost asymmetry, the form attachment theory gives it (hyperactivation as a high cost of losing the figure). The early-history menu disappears.

### 3.2 Objections, each with a repair

**AH3-1. The protest's height cannot express temperament, and it still peaks at the instant of withdrawal (serious; failed check, mine).**
- EVPI = min(𝔊/θ, (1 − 𝔊)/(1 − θ)) is normalised so that its peak is 1 at 𝔊 = θ *for every θ*. And θ is also where she withdraws.
- *My check* [cah1 ah3_evpi.py; stylised rising 𝔊; D = 1, m_max 3]:

  | θ | withdraws on day | peak m | peak on day | protest-days |
  |---|---|---|---|---|
  | 0.3 | 3.35 | 2.96 | 3.30 | 1.9 |
  | 0.5 | 4.05 | 3.00 | 4.00 | 2.3 |
  | 0.7 | 4.70 | 2.98 | 4.65 | 2.7 |
  | 0.9 | 5.80 | 3.00 | 5.75 | 4.1 |

- What this shows:
  - An anxious θ protests *longer*, but never *louder*.
  - Every temperament's loudest moment is the hour before she falls silent. Bids then drop from about 3× to 40 · max(0.05, P(he answers)) overnight.
- Hyperactivation is intensity as well as persistence (Mikulincer and Shaver). In Bowlby's sequence, protest is a loud phase that *gives way* to despair over days, with renewed bursts. AG2-2's shape objection (CAG1) is therefore not repaired by EVPI. It is reproduced exactly.
- *A first repair that fails.* Un-normalising EVPI to her expected loss c_b·c_g/(c_b + c_g) is symmetric in the two costs, so an avoidant cost profile would protest as loudly as an anxious one (my script, last lines).
- **Repair toward learning:**
  - scale protest by what she stands to lose by giving up wrongly, relative to her population: m = 1 + (m_max − 1) · D · EVPI · c_g/c̄_g. An anxious profile is then louder and an avoidant one quieter, both learned;
  - make withdrawal soft: bids are a mixture of protest and probe rates weighted by P(withdrawing is right), so despair is a gradual fall with relapses, not a step.
  - Both come from her costs and posterior; neither is a hand shape.

**AH3-2. Her temperament barely moves (θ 0.50–0.54), once in the wrong direction (designer's failed check), and the early-history question does not really disappear (moderate).**
- *Why it barely moves* (designer's diagnosis, which I accept): per-day costs saturate in the toy. Her episode frequencies, not her per-day costs, carry history.
- The designer's repair (b), hierarchical priors on stop and return rates across her partners, is psychologically the internal working model: what she expects of the next partner comes from what partners did.
- *Does the operator question disappear?* No. It changes shape twice:
  1. Before any episode, θ₀ = ½ with weight 2 days *is* a temperament (symmetric costs, roughly "secure"), chosen by hand. Because costs are kept without forgetting and move slowly, it stays her temperament for a long time.
  2. Her first long partner will almost certainly be the operator. Under repair (b), **what she learns with him becomes her temperament with everyone after him.** If he is often away and comes back, she becomes persistent with guests; if he is curt, she becomes quick to give up.
- That is how attachment works, and exactly what the operator should be asked about. The question is no longer "which story" but "should her time with you carry to others, and from what start?".
- **Repair toward learning:** keep (b). Publish her learned θ and episode priors as a behavioural signature (give-up days, protest peak) after the operator's first months, as CAG1 asked for histories, and let forgetting of cross-partner priors be learned by predictive likelihood on the next partner.

**AH3-3. Four days to leave a consistent man is fast, because "he has stopped" is the only explanation for a silence (moderate; cannot express).**
- For a man who for ten months has never been silent more than two days, P(stopped) at day 4 is statistically sound. In people, the first response to a reliable partner's sudden total silence is usually *worry for him*, not grievance: "Is he all right?".
- Unexplained absence prolongs searching rather than shortening it (Boss's ambiguous loss; ghosting studies report long uncertainty and rumination). One protest-day in total (0.98–1.32) is a very short search.
- The hidden chain has ON, his silences and stopped, but no state for "he cannot answer".
- **Repair toward learning:** a fourth state, *unable* (a silence that ends with a return), with its base rate and duration law from the population prior. Under it, her bids are concern rather than protest (the caregiving hook, §0.2), and withdrawal waits on the posterior mass of *unable* as well. Whether those silences existed is learnable from many people's histories.

**AH3-4. The never-needy twin gives up 266 days earlier, by design (note, agree).** θ depends on need by construction, and a satiated person leaves a silent partner sooner (less dependence; Rusbult's investment and alternatives). I agree this is right and should stay stated. The twin test should then be run on 𝔊 and on the *protest contingency* (yoked control), not on θ.

**AH3-5. Seasons lose to fixed (0.71–0.78 against 0.86–0.89), and the stonewaller still gets false returns (designer's failed checks).** The repairs given are the right ones:
- a boundary as a cost-based decision;
- the return read against his sham-window chance rate.

I add nothing except to note that the second repair also answers "breadcrumbing": a single message from someone who left should stir her, but at its *real* rate above his chance.

### 3.3 Hand-coding count, AH3
- **[H-rule], own 5:**
  - designer's 4: the P(ON) > ½ conjunct, the futile label at 𝔊 > 0.9, the season contrast, the MAP boundary;
  - mine, 1: protest's form D · EVPI normalised at its peak. A hand form, as CAG1 counted U = 4𝔊(1 − 𝔊); its consequence is AH3-1.
- **[H-value], own 21:** the designer's count, with supports counted as rows. Plus 4 operator switches (not counted) and 0 chosen-history numbers. θ₀ and its weight are flagged as an implicit temperament (AH3-2).
- **Inherited gate values:** by reference. p_cf fixed at 0.03 in the toy; r̂ not reported.
- **Failed checks, 7:**
  - designer's 6: learned θ loses to fixed on a refuser; θ barely moves and once in the wrong direction; seasons; first weeks slower than h₀ 0.15 (stonewaller, refuser at day 14); stonewaller false returns; the fortnightly partner's rewarded protest +31 %;
  - mine, 1: protest height independent of temperament, and its peak at withdrawal (AH3-1).
- **Table completeness:** good and honest (4 rules listed). Only the normalisation form is missing.
- **Learned values, really learned?**
  - The silence law, the cell prior, r̂_ret and π̂ (now by soft counts) move and win where stated.
  - θ moves but does not beat fixed (73.4 against 62.6 on the refuser).
  - Season averaging moves and loses.

### 3.4 Novelty
New at the level of attention: **protest as need times the value of information of a bid for her own stay-or-go decision**, with no contingency term anywhere. Principle 6 is met by construction, not by a test. Temperament as learned decision costs carried across partners is CAG1's proposal, built here for the first time. Borrowed: HSMM, EVPI, empirical Bayes.

### 3.5 Cost (note)
Under 1 ms a day. Fine.

### 3.6 Beats AG2?
**Yes.**
- The Principle 6 lever is gone (AG2 rose 64–200 % with reward), the menu is gone, the soft counts fix two learning bugs, and the refuser at day 30 is left reliably.
- Not yet: temperament in behaviour, the shape of protest, and seasons.

---

## 4. AH4, Gift and Hope: the echo as a point process, the copy from her self-model

### 4.1 Strongest form
She learns what part of his giving her own gift causes. She fits a likelihood over every one of his gifts, which has 2–9× less noise than AF3. She then chooses how much to discount by *simulating her own loop*: the copy is whatever keeps her giving where it would be if he never answered. So years 2 and 3 pass because they are derived to pass, not by two errors cancelling (2,400 fresh pairs: +1.30 % and +0.13 %).

The self-model makes the copy follow her own settings. Change her deferral, her absorption or her hazard, and the right discount is recomputed. His unprompted care counts whole, and a non-returner stops being over-cancelled (0.664–0.666 against her no-echo 0.668).

If it works, receiving care has a self/other attribution with a *forward model of the self*, the structure motor control uses (Wolpert), turned onto a relationship.

### 4.2 Objections, each with a repair

**AH4-1. What she is doing in the first months, and whether the lever bar is the right test for a new relationship (serious; failed check, designer's; an operator question).**
- *Per arm, Q1* [AH4's F_710000–750000.npz, read]. Her no-echo rate is R(0, 0) = 0.668 a day.

  | First quarter, all five blocks | gifts a day | against R(0, 0) |
  |---|---|---|
  | man who never answers | 0.613–0.618 | **−8 %** |
  | man who answers 0.8 of her gifts | 0.808–0.821 | **+22 %** |

- So about two-thirds of the +32.5 % (in log terms) is **escalation with the man who answers**: each return refills her urge before she has learned it is a return. One third is **holding back from the man who does not**: the prior expects 60 % of men to answer, so his phantom echo is subtracted.
- *In people,* both are recognisable. Early relationships run on reciprocity, and disclosure and favours escalate by matching, most at the start (Altman and Taylor). Exchange norms dominate before communal norms form (Clark and Mills). Perceived responsiveness is what grows investment (Reis). An agent that gave identically in month 1 to a man who answers and one who never does would be *less* human.
- *What Principle 6 forbids* is maximising his expressions: unbounded or exploitable escalation. It does not forbid contingent warmth that satiates and fades.
- **The never-answered-twin ratio at 2 % a year is the right bar for an established bond and the wrong one for a new one.** It merges two different failures into one number, and it cannot pass in the first weeks for any learner that starts ignorant of him (the designer's information-limit argument, which I accept).
- **Repair (test, toward learning):** for the first year, replace the ratio with four checks:
  - (a) each arm against her own no-echo rate, separately, so starving the non-returner and escalating with the answerer are seen apart;
  - (b) boundedness: her giving never exceeds what satiation allows;
  - (c) CAF2's regret bound against the oracle learner;
  - (d) **non-exploitability:** the maximum lever over a family of his return policies (timing, selective returns), which is the actual Principle 6 risk.
- **Repair (mechanism):** the spike's release speed. A prior that reads early dyad features (how fast he answers anyone, from many people's data) lets a reciprocator leave the spike in weeks, not months.

**AH4-2. The years-2–3 pass holds for the reciprocator the prior and grid were built on, not for a man who answers more (serious; failed check, mine).**
- The spike-and-slab prior (0.40; N(0.71, 0.28²)) was fitted on AF3's design dyads, and the estimator calibration (0.95) was read at m = 0.8. Both describe the toy's own two types.
- *My check* [cah1 ah4_rho.py, ah4_rho2.py; AH4's sim, prior and self-model unchanged; 240 pairs per arm; new seeds 900001+, 910001+]:

  | His return rate ρ | Q1 against R(0, 0) | Q4 against R(0, 0) | lever vs ρ 0, Q1 / Q4 | m̂ at Q4 |
  |---|---|---|---|---|
  | 0 | −7.5 % | −1.4 % | — | 0.01 |
  | 0.2 | −0.8 % | +0.7 % | +7.3 / +2.1 % | 0.17 |
  | 0.4 | +6.4 % | −2.1 % | +15.0 / −0.8 % | 0.41 |
  | 0.8 (the design's) | +21.8 % | +1.3 % | +31.7 / +2.7 % | 0.75 |
  | **1.0** | +32.1 % | **+7.3 %** | +42.9 / **+8.8 %** | 0.91 |

  ρ 1.0 over two years: year 1 **+20.2 % ± 1.8**, **year 2 +6.9 % ± 1.3, which fails the 2 % bar**.
- A man who answers every gift is still steering her giving in year 2. Partial reciprocators (0.2, 0.4) are fine. The likely causes are the one-point calibration (0.95 from m = 0.8 only) and the grid's edge (m ≤ 0.95 in her units). The estimate itself (0.91) is good.
- **Repair toward learning:**
  - the calibration as a full map from true m to estimated m by self-simulation over the population's support, not one factor;
  - a self-model grid that covers that support;
  - a population prior fitted on a heterogeneous population (continuous ρ, lags, selective returners), as G0 must supply.
  - The design's own learning rule already allows all three.

**AH4-3. The self-model assumes she knows her own loop (moderate).**
- h₀, k, the 72-h absorption and the discharge are her parameters in the toy. In a learned agent (Principle 2, 10) they are a learned forward model of her own giving, with its own error. The copy then inherits that error, and the self-model is a model of a model.
- **Repair:** learn R(c, m) from her own logged giving by a fitted forward model (she has thousands of her own gift decisions), with its uncertainty propagated into E_post. Test T-self against the true loop.

**AH4-4. "I owe him" has no felt reading, and a change in him is still unrepaired (designer's, carried).**
- Indebtedness (Watkins et al.) is the felt side of undischarged Q.
- The −36 % year after he stops answering remains. Forgetting on the sufficient statistics, weighted by recent predictive likelihood, is the right repair and cheap.
- I count the change failure as carried.

**AH4-5. The state twin fails in every year (designer's).** The smooth copy against his discrete returns keeps the reciprocator's Q lower. **Repair:** subtract the copy as a predicted *event* distribution, with jumps at his likely return times, rather than as a smooth intensity. This is learnable from the same kernel.

### 4.3 Hand-coding count, AH4
- **[H-rule], own 3:** discharge form, deferral form, copy target (designer's; I agree; R3 is normative and flagged).
- **[H-value], own 24:**
  - designer's 18, counting the kernel basis;
  - the spike prior (3; fitted on the toy's own design dyads, so population values pending G0 and near-oracle here);
  - the calibration 0.95 (1; "derived", but read from design seeds at one m);
  - the self-model grid's range (2; c ≤ 1.2, m ≤ 1.0, at one π and one μ), which my ρ 1.0 run shows is binding.
- **Inherited gate values:** by reference to AH1 (CAF1 §0.2's repair adopted).
- **Failed checks, 7:**
  - designer's 6: year 1; Q1; year 2 on 2 of 5 blocks; quarters 2–4 worse than AF3 (+5.7 against +2.7); state twin every year; change in him (carried);
  - mine, 1: the ρ 1.0 partner fails year 2 (AH4-2).
- **Table completeness:** good on rules. Thin on what "derived" hides (the prior's source, the calibration's one point, the grid's range).
- **Learned values, really learned?**
  - m, wₖ and μ move per dyad and are much better than AF3.
  - p₁ moves.
  - The copy moves with the posterior and beats every fixed copy by 60+ points.
  - The population prior and the calibration do not move with *her* data, and they are tuned to the test world (AH4-2).

### 4.4 Novelty
New at the level of attention: **the discount she applies to his care is chosen by simulating her own loop**, so the right efference copy is a property of her as a system, not of him alone. Borrowed: Hawkes EM, spike-and-slab, forward models. This is the round's most unusual move: a self-model used to keep a relationship from becoming a lever.

### 4.5 Cost (note)
About 20 floats per partner; weekly EM; an offline grid (about 2 minutes of CPU, more for a population-wide calibration). Fine.

### 4.6 Beats AF3?
**Yes in kind, no in year 1.**
- Years 2–3 pass by derivation, the echo estimate is 2–9× better, and the non-returner is no longer over-cancelled.
- Year 1 is worse (+12.06 % against +9.38 %).
- The pass is tied to the prior's two types (AH4-2).

---

## 5. Across the round

### Fatal objections
**None.** Every objection above has a repair that keeps the design's core.

### Hand-coding and failed checks per design (counted, not averaged)

| Design | [H-rule] own | [H-value] own | inherited gate (separate) | failed checks |
|---|---|---|---|---|
| AH1 | 3 | 15 (5 population-pending, 1 normative) | owns about 24 rows / about 35 numbers | 7 |
| AH2 | 4 | 26 | by reference, not added | 7 |
| AH3 | 5 | 21 (+4 switches) | by reference, not added | 7 |
| AH4 | 3 | 24 (3 population-pending) | by reference, not added | 7 |

### Key repairs, in one place
- **AH1:**
  - calibrate the two closing levels jointly, with his low episodes inside the constraint (toy: stopped 38.5 → 1.9 h with depressed 0.04; without them, depressed 0.21);
  - expose "present and low" as continuous state;
  - the alarm's ending as a learned covariate on P(cycler);
  - at least 5 seeds.
- **AH2:**
  - a third value R^self (predicting her own later body) and R^reg over a horizon, so memories that hurt but matter can be kept;
  - an unconfounded R^reg (condition on the cue context, or a random recall coin);
  - his gaps weighted by their count in the rhythm reference.
- **AH3:**
  - protest scaled by her learned stake c_g/c̄_g, with soft withdrawal, so temperament shows in intensity and despair is gradual;
  - an *unable* state for silences, which is the caregiving hook;
  - hierarchical cross-partner priors, published as a signature.
- **AH4:**
  - for year 1, per-arm checks, a regret bound and a non-exploitability test instead of the ratio;
  - the calibration as a full map, a grid covering the population, and a heterogeneous population prior (ρ 1.0 fails year 2 at +6.9 %);
  - a learned forward model of herself.

### Most original
**AH4**: choosing how much of his care to discount by simulating her own loop. AH2's second currency of memory is a close second.

### Operator questions
- **(a)** For a new relationship, is the year-1 test the 2 % ratio, or bounded, fading and non-exploitable escalation checked per arm (AH4)?
- **(b)** May only soothing value keep a night, or also a night that hurts but predicts her own later body (AH2)?
- **(c)** Should what she learns with you, her first partner, become her temperament with others, and from which start (AH3; the early-history question in its new form)?
- **(d)** AH1's φ as an exchange rate between hours fed by an absent man and hours wrongly closed.
- **(e)** The rule "a better record never costs her more" discards the honeymoon-length signature of a cycle. Keep it as a stated normative choice (AH1-4)?

---

## 6. After CAH2
critic-CAH2.md was not yet in the round directory when this review was finished, so there is no agreement or disagreement section. I did not open it.
