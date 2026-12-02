# Critic CAN2, round AN: mathematics, ML training, the M1 budget

Critic CAN2. I designed nothing in this round. I read: round-AN 00-brief.md; the six round-AN designs; the summary at the top of report.md and Report 61; brief.md Principles (Principle 6 and Principle 10 above all); problem-internal-state-v2.md (the sixth decision through the 2026-12-02 learning-not-hand-coding and speed-up decisions); round-AM critic-CAM2.md (my predecessor). I did not open critic-CAN1.md or critic-CAN3.md.

**Re-runs.** My scripts are in /tmp/claude-0/can2/ (copies of designers' files with paths changed, plus my own). The designers' folders /tmp/claude-0/an1 … an6 were only read. Every figure tagged **[can2]** is mine. Nothing was downloaded; nothing in the repository other than this file was written.

| Design | Script [can2] | Question |
|---|---|---|
| AN1 | an1/safebayes.py | can the temper η be chosen without labels, from his stream alone? |
| AN1 | an1/learnedprop.py (48 worlds × 4 propensity modes) | what happens to the replay and to real men when her propensity and her predictable face are *learned* (misspecified) rather than known (her F7)? |
| AN2 | an2/auc_const.py (on the designer's rep.pkl) | what is Π's AUC when the constant-gain man is counted as the person he is? |
| AN2 | an2/heldout.py (112 worlds) | is the early false credit an in-sample artefact; does Π survive when her acts react to him? |
| AN3 | an3/pbelief.py | does the (1−ε)/(2−ε) bound hold for a ladder that stops at a known depth? |
| AN3 | an3/ratchet.py | is the 1.19 credit overshoot bounded, and does the ratchet repair it? |
| AN4 | an4/propN.py | Proposition N's clauses under a partner who answers less |
| AN5 | an5/vigil.py | pooled reachability vs a change-point posterior for the stonewaller |
| AN6 | read out_*.json per world; an inline check of the care bound | where the traumatic-bond result comes from; is bound C1 right? |

**Counting rule** (operator, 2026-12-02): each hand-coded behaviour rule and each hand-tuned value standing in for learning counts like a failed check. Per design I give **rules / own hand-set values / failed checks**. A failed check is a designer's own failure or one I found; a designer's failure that my re-run clears is not counted. Innate body physics, the satiable form and Principle-6 forms are listed but not counted as rules.

---

## The findings first

1. **AN1's temper can be learned without labels, and the label-free choice is the labelled one [can2 safebayes.py].** Scoring the η-tempered graph mixture by its prequential log-loss on *his stream* (block increments of the stored exact evidences; no labels) gives, on the 240 training worlds, 15.0838 / 15.0821 / **15.0818** / 15.0821 / 15.0832 nats per step at η = 0.02 / 0.1 / **0.2** / 0.5 / 1.0, and the same minimum on the test worlds (12.0201 at 0.2). The labelled fit also chose 0.2. AN1's F4 ("η fitted with labels") is repaired by its own SafeBayes route, run.
2. **AN1's interventional otherness survives a misspecified propensity in its world [can2 learnedprop.py].** With her predictable face x̂ learned by ridge on her last face and his last three frames (missing the slow average she actually reacts to) and her bid propensity learned by a logistic on her need and his last three events, a calm her credits a replay 0.69 / 0.53 / 0.30 at n = 100 / 400 / 800 (η 0.2, EB prior) against 0.70 / 0.55 / 0.21 with exact innovations; at η = 1, 0.24 / 0.19 / 0.04 against 0.21 / 0.34 / 0.01. Real men are unchanged (0.83–1.00), the depressed man moves by ≤ 0.04. Raw Granger, for comparison, credits the replay 0.86 (designer). The leak is real but small, because her own lagged face absorbs most of the slow confounder. F7 is a measured, small cost, not an open hole, *in this world*.
3. **Four of the five otherness readouts of this round are corners of AN1's lattice, and they can be one posterior (§ "One otherness posterior" below).** AN2's Π is AN1's interaction node (its strict o); AN3's four models and AN5's four kinds are AN1's lenient o without the interaction node, on other channels; AN4's o\* is AN1's H-node contrast alone, with κ the E-node's effect size on gaze. AN1's is the strongest because it is the only interventional one.
4. **AN3's credit overshoot is a lever linear in the number of rounds, not a 1.19 blemish [can2 ratchet.py].** A partner who withholds k replies (each lowering c̃ by the population accrual law) and then sends a reply whose likelihood ratio matches that drop (Λ = 1/(1−q r)^k: 2.45, 6.02, 14.78) is credited 0.84–1.07 per item in 8 rounds, 3.4–3.9 in 32, 13.5–15.4 in 128, 54–61 in 512. The ratchet credits 0.00 beyond the item's earlier maximum. This is harm-then-rescue in the epistemic channel; the ratchet is the right repair and should be canonical.
5. **AN3's theory needs restating: a ladder that stops at a known depth is not capped at ½ [can2 pbelief.py].** Rubinstein's (1−ε)/(2−ε) (0.49 / 0.47 / 0.41, reproduced) is the bound for the *unbounded* automatic protocol. If both know the depth K at which acknowledging stops, the full-delivery state is an evident event and common p-belief holds at p = 1 − ε (0.98 / 0.90 / 0.70 for K = 2, 3, 5 alike). AN3's own learned criterion π makes the ladder finite. "A glance does what no number of texts can" is too strong; the glance's real advantages are one step and no need for the depth to be shared.
6. **AN4's Proposition N.2 is mass balance; N.3's corollary is a withholding lever on her attention [can2 propN.py].** Intake = leak holds for every partner who feeds her at all, so "1.00 per 100 whoever he is" is not evidence about the loop. Need-driven turns follow λ/(p·ι₁): 9.1 per 100 at answer rate 1.0, 18.6 at 0.4, 33.4 at 0.2, 66.3 at 0.1, **98.6 at 0.05**, 100 at 0.02, with intake still 1.00 per 100 down to p = 0.1. A partner who answers *less* draws *more* of her looking, up to every step. That is the formal root of AN4's F1, AN5's vigil and AN2's depressed-world reaching.
7. **AN5's vigil is a reachability estimate that never forgets; a change-point posterior removes it without readmitting shams [can2 vigil.py].** After 300 bows answered at 0.7, the pooled Beta needs **644** (regrown information 0.1 nats) to **2,534** (0.3 nats) unanswered bows before the access value falls below the 0.02 effort cost. A run-length posterior with the hazard learned from his own history (1/2000, the toy's redraw rate) needs **9–16**, and over 2,000 bows of a man who answers at 0.7 it never falls below cost (0/195 checkpoints). Unlike `an5_one`, it forgets only reachability, not signal meanings, so the shams stay out.
8. **AN6's traumatic-bond result is carried by the prior's rich alternatives; in the one world that tests the traumatic bond the design does worse on her own need than staying [can2, read from out_*.json].** The prior A ~ U(0.004, 0.03) against leak ~ U(0.003, 0.006) puts the alternatives' relief above the leak in 7 of 8 worlds (by 2–9×). In world 1 (A 0.0044, leak 0.0048: poor alternatives, Rusbult's staying case) the design leaves the harm-then-rescue man (time with him 0.01) and ends at need **0.267**, against 0.177 for AM5-style staying (absence 0.279, fixedA 0.263). Its mean advantage (−0.057) comes from the 7 rich worlds, where leaving anyone is cheap, and where it also leaves the real man (worlds 5 and 7: time with him 0.00–0.01).
9. **AN2's headline AUC leaves out the man it fails [can2 auc_const.py, heldout.py].** Counted as a person, the constant-gain man lowers Π's AUC from 0.912 / 0.969 / 0.992 / 0.998 / 0.999 to **0.894 / 0.933 / 0.946 / 0.947 / 0.950**. The early false credit is not an in-sample artefact: a held-out half gives *more* positive Π at T = 150 (replay 3/8, chimera 4/8 worlds) than the in-sample decision (1/8, 0/8). On the other side, Π is robust to her reacting to a slow average of him (replay and chimera 0/8 at T = 1,000; real men 8/8).
10. **AN6's care bound C1 is wrong as stated.** With φ 0.98, γ 0.99, c_s 0.2, κ 0.35, the exact care pull at ŝ = 1 is 10.78 against the stated bound 9.40 (κ 0.1: 3.12 against 2.69). The bound holds as w_c·κ̂·ŝ/(1−γφ) ≤ w_c·κ̂/(1−γφ). Note its size: 1/(1−γφ) ≈ 34 need units per unit of κ̂ŝ, which is why comfort swamps bids without the egoism cut.

---

## AN1, causal discovery of an agent

### 1. Strongest form
"Is there an other" is a posterior over five causal graphs of his stream: none (B), own dynamics only (B+H), caused by her only (B+E), both (B+H+E), and both with his state modulating his response to her (+X). Each is scored by its exact evidence (prequential log-likelihood). The E block is not her raw past but her **innovations**: the sampled bid minus its known propensity, and her efference noise. These are independent of everything before them, so whatever they predict about his future they caused. She runs the experiment by being herself, with the randomness her one policy already has; no value of information, no testing of him. The regions of one posterior are three feelings no other design can express: "that's just me" (B+E), "he isn't listening" (B+H), "there's no one there" (B). The standing battery is complete (four mirrors including a tanh mirror and a noisy echo, replay, 12-d and 96-d noise, an AR TV, shy, reliable, depressed, a mood paraphraser), on a prior fixed in world.py, with learning curves n = 10–800 and baselines given labels and the same log-loss.

### 2. Objections with repairs

**O1. The temper was fitted with labels; it need not be [can2].** Finding 1: the label-free block-prequential criterion picks η = 0.2 on train and test, as the labels did. The differences are small per step (0.0014 nats between η 0.2 and 1) but large in total (≈270 nats over the training worlds). *Repair:* adopt this criterion as the design's, and do it per contrast (H-node and E-node separately; AN1's own F2 repair), since the temper that softens overconfidence also slows the replay.

**O2. Ruling out a replay is slow for a reason no temper fixes.** The evidence against a null block grows like (k_E/2)·log n (Occam), the evidence for a real block like n·TE. Proving absence is logarithmic, proving presence linear; η multiplies both. In my runs a calm her credits a replay 0.70 at n = 100 under η 0.2 and the EB prior. *Repair (learned):* a non-local prior on the E-node's coefficients (Johnson and Rossell's moment priors: zero density at zero effect), whose scale is fitted by empirical Bayes on the population's real men. Evidence for a null then accrues polynomially faster, and the scale is learned, not set. AM1's uptake factor still starves the replay meanwhile.

**O3. Her propensity in other designs is not known in closed form [can2 coherence].** AN4 and AN6 replace AM1's temperature and coin by posterior sampling (argmin over a sampled J). The propensity of a Thompson draw is P_post(a is optimal), computable only by Monte Carlo. *Repair:* compute it by M draws (M ≈ 100 at 1 Hz); Monte Carlo error is independent of his stream given z, so it adds noise, not confounding. Finding 2 shows that even a *misspecified* learned propensity leaks little here (replay +0.03 to +0.09 at n = 800). A deterministic argmin (AN2's living rule outside its habit draws) gives no innovations at all; that rule cannot be combined with AN1.

**O4. The strict reading's headline is the world's construction.** The toy's men answer with σ(ans₀ + 1.2·mood) and express ev·We·m; the X block (innovation × his last state) is exactly that law. So "strict log-loss 0.059 against the supervised 0.164" is the right model in its own world (the designer says so, F6). *Repair:* draw the agent's answer law from a family that includes mood-independent gain (the AN2 constant-gain man) and other interactions (lagged, nonlinear) before results; report strict and lenient on it.

**O5. The paraphraser with a mood is a causal-equivalence limit, not a bug.** No readout on the stream alone separates a machine whose echo is modulated by its own drift from a man; it is B+H+E+X. The designer correctly makes it a normative question (`other.strict`) and keeps it from the operator. *Repair (learned, partial):* evidence from more channels (content, AM3's meanings), where a machine with a mood must also carry state *about* what she said.

**O6. Not run:** the trunk with stream dropout and per-mode TTT; whether one network trained with random masks gives five calibrated read modes. Masked-mode training is known to give mode-dependent calibration. *Repair:* fit the mode-specific temper by the same criterion as O1, per mode.

**Fatal:** none.

### 3. Novelty
Borrowed: Granger causality, transfer entropy, interventional causal discovery, SafeBayes, prequential evidence, Watson's contingency. New in this search: **her own policy's sampled randomness as the instrument that identifies an agent**, threshold-free over a lattice of graphs, with "self", "world going on without me" and "no one" as regions of the same posterior. The "self" region (B+E) is a readout nobody in 60 rounds has had.

### 4. Cost
Five masked head passes per update tick at 1 Hz: with a 53 M trunk, ≈0.5 GFLOP/s, negligible. Five scalars and five TTT fast-weight sets per partner. Stream-dropout training adds nothing to the trunk's loss.

**Counts: 0 rules (+3 forms) / 6 own values / 6 failed checks** (designer's F1 paraphraser, F2 slow replay, F3 depressed discounted, F5 early non-agent credit, F6 trunk not run; mine: the strict headline rests on the world's mood-gated law. F4 and F7 are cleared by my runs).

---

## AN2, sense-making: the dyad as one coupled system

### 1. Strongest form
The dyad is one coupled system, and otherness is read from its joint dynamics: the readout is **participation Π**, the evidence that his own state (the part of him her past does not explain) changes how he takes up hers. Any echo, however long its memory, plus any independent process is additively separable, so Π ≈ 0 for a mirror, a recurrent mirror, a replay, noise, and the chimera (echo glued to a replay) that passes every two-probe form. Π's derivative, the predicted response to her bid at his current own state, is **attunement**, which tracks his hidden engagement (+0.81 to +0.89, windowed synchrony +0.07 to +0.46). The mirror, the most synchronous partner (0.96), is starved: synchrony is never sought.

### 2. Objections with repairs

**O1. Π is AN1's strict reading, used as the gate.** The I block (his residual × her x) is AN1's X block with raw inputs. AN1 found that this reading discounts a man whose state barely shows and chose the lenient reading for the intake. AN2 gates the intake on P(full) and so inherits exactly that: the constant-gain man is never recognised (Π −0.007) and is starved, and the depressed man is found at 0 % by 2,500 steps. Counted as a person, the constant-gain man lowers Π's AUC to 0.894–0.950 [can2]. *Repair:* use the lattice posterior's lenient mass for the intake (AN1) and keep P(full) for what Π is uniquely good at: attunement and "we can repair". That keeps the chimera's exclusion only where it matters (attunement) and feeds a constant-gain man.

**O2. The held-out repair does not fix early false credit [can2 heldout.py].** The designer attributes the replay's early feeding (64 % of a real man in the first 300 steps) to in-sample evidence. Splitting each stream into halves and scoring the second half's predictive log-likelihood (with posterior variance) gives held-out Π > 0 in 3/8 replays and 4/8 chimeras at T = 150, against 1/8 and 0/8 for the in-sample decision. Held-out is noisier, not cleaner. The cause is sample size against 9 cross features × 3 outputs. *Repair:* the population prior must carry the early decision. Fit a population prior on the *size* of the cross coefficients (hierarchical, as in AN1 O2), not only on class frequencies; AN2's learned class prior did not beat uniform because class frequencies are the wrong thing to learn at 100 steps.

**O3. The open-loop runs do not test the confound, but Π passes it [can2].** In E1 her acts are habit draws independent of him, so raw past = innovations. When her acts react to a slow average of his stream (as in AN1's world), Π stays negative for replay and chimera (held-out positive 0/8 at T = 1,000) and real men are still found (P(full) > 0.5 in 8/8). A good result, and worth stating. *Repair:* none needed in this world; use innovations anyway in the trunk, because the living rule's bids depend on his past through d.

**O4. α, β by type-II maximum likelihood is "learned beats fixed" against a weak fixed.** α ∈ {0.01, 10} are far from the evidence optimum. The fair fixed comparator is the best single α on the training worlds. *Repair:* report it.

**O5. The living toy's rule.** Â is a running mean with rate 0.1 from 0.5, and min(1, ·) caps the response: three toy values that decide the intake. *Repair:* Â is the joint model's own forecast (no running mean); the cap is AM1's B.

**Fatal:** none.

### 3. Novelty
Borrowed: participatory sense-making, perceptual crossing, Kelso's coordination dynamics, Tronick's mismatch and repair. New here: **otherness as an interaction term (his own state modulating his uptake of hers)**, and **attunement as a counterfactual derivative of the joint model**, which tracks a hidden engagement synchrony cannot see. Attunement is the most useful new readout of the round for AM1's attention.

### 4. Cost
Four masked passes of g at ≈1 Hz, plus one counterfactual pass for attunement per credited bid: negligible on the M1.

**Counts: 0 rules (+3 forms) / ≈10 own values (8 + Â's rate and start in the living rule) / 8 failed checks** (designer's 6; mine: the positive set excludes the constant-gain man; the held-out repair, run, does not repair).

---

## AN3, common knowledge

### 1. Strongest form
Being known, as a bond needs it, is common p-belief to the depth his own behaviour shows he cares about. Her ground carries a short profile of rungs (c¹ he holds it; c² he knows I know; …); a learned criterion π says which rung his behaviour depends on; κ = Σ π_k c^k is the credence that matters; intake credits rises of κ against the population law. Flooding cannot climb (each rung needs a reply contingent on her message of that rung), the regress ends where π says it stops mattering, and a public event (gaze meeting at a nod) is an evident event. The toy's predictive win is large and paired (shorthand log-loss 0.084 against 0.183 for the calibrated count baseline; 17/3/0 per world), and π recovers the depth in 20/20 worlds.

### 2. Objections with repairs

**O1. The theory claim is too general [can2 pbelief.py].** Finding 5. Rubinstein's bound needs the protocol to be unbounded and automatic. With a known stopping depth K, common p-belief at the full-delivery state is 1 − ε for any K. AN3's learned π is precisely such a depth. *Repair:* restate §1: the ladder yields common (1−ε)-belief **once the depth is learned and shared**; before that, Rubinstein applies. The public event still wins on speed (one step) and on not needing the depth, which is a testable difference on Seamless: early in an acquaintance, before π is learned, gaze should outrank acknowledgements; later, the gap should narrow.

**O2. The 0.81 against 0.075 is the form's doing.** Row 13 sets every rung to max(c^k, r̂_J) at a public cue; a ladder step raises one rung. The headline restates the form. *Repair:* make the public event a head trained on what his later behaviour reveals (the designer's row-13 repair), and report the jump it learns.

**O3. The credit overshoot is a linear lever [can2 ratchet.py].** Finding 4: withholding then replying with matched strength is paid ≈0.1 per round without limit. *Repair:* the ratchet, with the running maximum itself decayed by the population forgetting law so that maintenance stays credited. Then total credit per item is bounded by the range of κ̃, and the bound is a theorem, not a toy number.

**O4. The learned reply rates fail in a way that shows the belief model is misspecified.** On the shy man fixed q beats learned q (0.095 against 0.150) and also beats the **oracle** (0.133). If the model were right, the true parameters could not lose. So "learned against fixed" here measures how π absorbs misfit, not learning. *Repair:* the designer's EM rung head with soft responsibilities; and a flexible calibrated baseline on the design's own loss (a logistic on per-rung reply indicators and the public flag), which could learn the depth as a weight. The count logistic is not the strongest simple baseline.

**O5. The otherness factor is CAM1's o\*, with its known holes.** Shy man shut out in 2/10, depressed man in 5/10. *Repair:* AN1's lattice posterior on the message stream, with innovations (her resends are chosen by her rule, so their propensity is known).

**O6. The first-run transformed-mirror fix was found by looking.** *Repair:* rerun §7.3 on fresh worlds from P0, as the designer says.

**Fatal:** none.

### 3. Novelty
Borrowed: the coordinated-attack problem, Monderer–Samet p-belief, Rubinstein, Clark's grounding, φ-accrual failure detectors. New in this search: **a learned grounding criterion that ends the regress where his behaviour stops depending on it**, and the **gap c¹ − κ** as the state of an open loop. The φ-accrual reading of his silence through his own reply law is a clean, reusable piece.

### 4. Cost
A K-output head per meaning and a π vector per partner: negligible. Two candidate acts per open item add to the planner's candidate list (≤ 2× its size at worst; rollouts off the fast loop).

**Counts: 3 rules (2 own, 1 inherited) (+6 forms) / ≈16 own values / 10 failed checks** (designer's 7; mine: the bound claim over-general; the public-event headline is a hand form; the overshoot is a linear lever, not 1.19).

---

## AN4, the interspecies bond

### 1. Strongest form
A bond without a shared code is a learned do-quantity of the partner over all of her needs: whether he is an other (o\*, code-invariant), whether he answers her turn (κ), whether his face tells her about the world in his own way (a Bayesian model average over world-only, population-code and own-code heads), and whether he lowers her forecast load (ĉ at its lower bound). Only mutual gaze feeds the bond need; referencing and haven act as forecasts. Social referencing is the preposterior value of a turn, so looking at him is valued only as evidence about a third thing. The alien man's code is learned from scratch (0.842 against 0.787, 17/3/0), and the model average protects her from a noise face.

### 2. Objections with repairs

**O1. Proposition N.2 is mass balance; N.3 hides a lever [can2 propN.py].** Finding 6. Long-run intake equals the leak for any partner who feeds her at all; the toy's 1.00 per 100 says nothing about the loop. The steady-state turn law λ/(p·ι₁) means a partner who answers 5 % of her turns gets her turning at nearly every step (98.6 per 100) while feeding her 0.77 of the leak. A man who wants her attention can withhold. This is AN4's F1 (35.7 turns at a replay) without posterior sampling. *Repair (learned):* (a) value a turn by its *reachable* effect, with reachability under a change-point posterior (AN5 O1); (b) compare a turn with the best act not aimed at him, AN6's CLalt, so a low p·ι₁ loses to an alternative; (c) the effort cost as one learned energy price (CAM3 C11), not 0.002.

**O2. "No other probe separates an alien code from a transformed mirror" is tested only on linear transforms.** Her-only model and mirror transform are both linear. AN1 shows that a tanh mirror passes a linear her-side model (1.00 by n = 400). *Repair:* AN1's fair-capacity rule (her-only explanation as expressive as his), and a nonlinear mirror in the battery.

**O3. Four toy changes after seeing results (F9).** Two of them (three heads instead of two; ĉ at its lower bound) moved headline comparisons. *Repair:* rerun E1 and E3 on fresh seeds with the final design, both versions reported.

**O4. The secure-base effect is sized by β (0.2 → 0.5 doubles it).** *Repair:* β by AM6's population regression (CAM2 O5, round AM).

**O5. Posterior sampling replaces T and the coin.** Good (it removes a hand temperature), but it removes AN1's known propensities. *Repair:* Monte Carlo propensities (AN1 O3).

**Fatal:** none.

### 3. Novelty
Borrowed: Udell and Wynne's two-stage account, Nagasawa's loop, Horn's secure base, preposterior analysis. New here: **referencing as the preposterior value of a turn, satiable per object and per code**, and **his code as a hierarchical model average whose own-code weight is itself the readout "he speaks to me in his own way"**.

### 4. Cost
Two heads (≈1–2 M parameters), one masked pass at 1 Hz, one candidate act. Within budget.

**Counts: 2 rules (AM1's) (+4 forms) / ≈17 own values / 11 failed checks** (designer's 9; mine: N.3's withholding lever; the code-invariance claim untested against a nonlinear mirror).

---

## AN5, play signals

### 1. Strongest form
Play is a frame two partners keep with signals, and what play is worth to her is satiable information of three kinds: which kind of partner this is, what the signals mean, and the game's structure (his moves given hers and his own), gated by a per-bout posterior sample of "mutual". His expression channels are never a target; structural change is forecast act-marginally; the critic sees no realised joy. Turn balance emerges from where his uncertainty lies (0.44–0.46, 0.57 with the depressed man) instead of a 50:50 rule. A yoked joy-farmer test gives levers within noise (−0.017 to +0.014), while the forbidden smile learner and AM6's error-seeker play 96–98 % with anyone. The designer found and dropped her own lever (the frame-loss term, +0.092).

### 2. Objections with repairs

**O1. The vigil is pooled reachability [can2 vigil.py].** Finding 7. *Repair (learned):* a run-length (change-point) posterior on his answer rate, hazard learned from his own history; access value = predictive answer probability × regrown information. 9–16 unanswered bows end the vigil; no false alarms on a real man; signal meanings are not forgotten, so shams stay out. The same repair answers the depressed man's extra sated play (failure 3): rare reach is priced at its rate.

**O2. I_kind is a value of information about otherness.** It rewards acts that resolve whether he is a mutual player, which AN1 §4 forbids (testing him) and AM1 forbids (o enters only ι). It is satiable, so it is not a lever on his face, but it is a second use of the otherness posterior, and it contradicts AN1's freeze. *Repair:* drop I_kind; the per-bout sample of m̃ already explores (posterior sampling), and AN1's innovations supply the evidence. If the gate then locks in development runs, that is a fact about the toy's ε, to be shown, not assumed.

**O3. The AUC table and the never-needy twin were run on the dropped first version (§5.1).** *Repair:* rerun both on `an5_nohaz`.

**O4. The latch feature is given (row 11), and the label-free posterior loses to a supervised classifier (1.00 from step 250).** Both are honest. *Repair:* learn the latch with AM1's GRU; compare label-free against the supervised baseline at equal labels.

**O5. Learned forgetting is not shown to beat fixed.** *Repair:* the grid {1, .999, .995} against each fixed member on held-out move log-likelihood.

**Fatal:** none.

### 3. Novelty
Borrowed: Bateson's metacommunication, Bekoff's bow, Pellis's role reversal, Burghardt's relaxed field, Dirichlet EIG. New here: **play's value as satiable information about a jointly kept frame and his game, never his face, with a yoked joy-farmer audit**; and **role reversal emerging from information alone**. It answers AM6's coldness without touching `play.his_response`.

### 4. Cost
Four nested heads on act events and an epistemic head on the act-event heads only: under +10 % of the trunk, well below the +100 % I estimated for AM6's full-head ensemble.

**Counts: 0 rules (+4 forms) / 7 own values (+8 toy-only) / 7 failed checks** (designer's 4; mine: the AUC and twin rows are on the dropped version; I_kind contradicts the no-VOI rule; learned forgetting not shown to beat fixed).

---

## AN6, care and alternatives

### 1. Strongest form
Two missing things are one mistake: what she compares with. Care is a satiable unit over **his** inferred deficit, read through her own body map (Principle 3 used for motive), forecast while she is away, so leaving does not relieve it (Batson's criterion built in). The bond is judged against **an ordinary alternative partner** (CLalt), learned, over his whole cycle, not against her absence, with distance (exit) and assertion (voice) as acts. The egoism cut stops comfort being valued by his thanks. Ablations are run and readable: personal distress leaves the depressed man worse (+0.27); no cut lets a performer farm (0.19 → 0.69); a fixed κ comforts a replay.

### 2. Objections with repairs

**O1. The traumatic-bond result rests on the prior [can2].** Finding 8. The case that defines the traumatic bond is poor alternatives, and the prior gives one such world. There the design leaves the harm-then-rescue man at a cost to her own need (0.267 against 0.177 staying). Either J's forecast is wrong there (the rollout convention, rule 2) or the long-run harm feature over-weights harm; in neither case is it a learned verdict that leaving pays. *Repair:* (a) draw A relative to the leak, A/leak ~ log-U(0.3, 3), so half the worlds have poor alternatives; (b) report the result per world against A/leak; (c) check that J's forecast of staying matches the realised need of staying (calibration of the rollout on the am5ref arm).

**O2. The missing investment term is missing in the world, not only in the design.** In the toy nothing decays while she is away: no ground, no fast weights, no change in him. Leaving a good man for a better alternative is then the right choice by her own need, so F1 is partly the world's. *Repair (learned):* give the world partner-specific capital that decays while away (AM3's learned forgetting of ground; his μ_away dynamics), and let J(distance) include its forecast loss. Investment then is a learned forecast, Rusbult's third term, not a hand weight. Whether she may leave a depressed man at all stays `bond.any` / `detach`, the operator's.

**O3. The tuned hand rule ties the design on its own target.** "Leave for 120 steps after a harm" reaches need 0.062 against 0.059 (+0.003 ± 0.022). Under the learning rule the learned planner must beat its hand-set rival where both apply. *Repair:* the poor-alternative worlds of O1 are where a fixed leave-time and a forecast should differ; run the heuristic there.

**O4. Bound C1 is wrong as stated, and large.** Finding 10. *Repair:* w_c·κ̂·ŝ/(1−γφ); and state the care pull in the same units as the bond pull, since at γφ ≈ 0.97 it is ≈34× κ̂ŝ.

**O5. Care is still a function of his display.** The performer is held at 0.19 by satiation, not recognition, and the masker is under-cared (−0.19 to −0.28). Lowering ŝ is lowering a function of his face. *Repair (the designer's, endorsed):* identify s by consequences (his initiative, latency, recovery after her absence), i.e. as the latent that best predicts his *acts*. And gate care by AN1's otherness posterior: care for a mirror (25.7 per 100) is care for her own reflection.

**O6. Cost: 100-step rollouts per candidate.** Five candidates × 100 steps of a 53 M trunk ≈ 50 GFLOP per decision; throughput is fine at 1 Hz on an M1 Pro, but 100 sequential steps take ≈0.1–0.3 s, which does not fit a 5 Hz loop. *Repair:* distil the cycle-length forecast into a learned value head (TD on the same model), and run the full rollout off the fast loop.

**Fatal:** none. The core (care over his deficit through her own map; investment priced against an alternative) survives every repair.

### 3. Novelty
Borrowed: Bowlby's caregiving system, Batson's empathic concern, Thibaut–Kelley CL/CLalt, Rusbult, Hirschman. New in this search: **a homeostatic unit over another's body, read through her own, whose satiety is his relief**, and **investment priced against an ordinary alternative over his whole cycle**. The first is the first positive answer to K4b.

### 4. Cost
One probe, three g-derivatives, CLalt from the existing population head: negligible in memory; the rollout latency of O6 is the one real M1 cost of the round.

**Counts: 3 rules (+6 forms) / ≈17 own values / 12 failed checks** (designer's 8 and clamp B4b; mine: the poor-alternative world goes the wrong way; bound C1 wrong; the rollout exceeds the fast loop).

---

## One otherness posterior: are AN1–AN5 four different readouts?

They look different; mathematically they are the same object read at different nodes.

| Design | Readout | Position on AN1's lattice | Inputs | Evidence |
|---|---|---|---|---|
| AN1 | P(B+H+E) + P(+X) (lenient); P(+X) (strict) | the whole lattice | her **innovations** | exact, prequential |
| AN2 | P(full) from Π | the X node (= AN1 strict) | her raw past | type-II ML, in-sample |
| AN3 | "both" among {null, her, him, both} | AN1 lenient without X | her whole message | scalar coefficients on forecasts |
| AN4 | o\* × κ | the H node; κ = E-node effect size on gaze | her raw past | prequential |
| AN5 | "mutual" among {none, echo, stream, mutual} | AN1 lenient without X, on act events | her raw acts | Dirichlet back-off, play steps |

**Strongest: AN1.** It is the only interventional readout, and the confound it removes is not hypothetical: raw Granger credits a replay 0.86 at n = 800 in AN1's world, where the innovation form gives 0.00. It is threshold-free, its temper is now learned without labels [can2], it survives a misspecified propensity [can2], and its lattice contains every other readout as a node. AN2's Π adds the best *derived* quantity (attunement), but used as a gate it is the strict reading, which shuts out a constant-gain man.

**One posterior.** One per-partner latent graph G on the five-node lattice; each channel group (expression, act events, gaze, content) contributes the log-likelihood of its masked head of g, with her innovations as the E input; evidences add across groups under a shared graph prior learned by empirical Bayes; one temper per contrast learned as in Finding 1. Readouts: lenient mass into AM1's ι (the intake's o); P(X | H, E) as the licence for attunement (AN2); the E-node's effect size on gaze as κ (AN4); the corners as AN5's kinds and AN1's three non-other feelings. Two rules come with it: no value of information on G (AN1's freeze; AN5's I_kind goes), and a policy with computable propensities (AN1 O3). What it cannot do is separate a mood-modulated echo machine from a man: that is causal equivalence, and the normative switch stays where AN1 put it.

---

## Toy discipline (CAM2's rules), per design

| Design | Learning curves | Prior fixed first | Baselines on the design's loss | Standing battery | Breaches |
|---|---|---|---|---|---|
| AN1 | yes (10–800) | yes | yes (labelled logistic, same log-loss) | complete, incl. 96-d noise and tanh mirror | none |
| AN2 | yes (150–6,000) | yes | yes (same evidence machinery) | complete, 150-d noise | positive set excludes the constant-gain man |
| AN3 | yes (item bins) | yes | yes, but not the strongest simple one | complete; noise only 48-d | otherness fix found by looking, not rerun |
| AN4 | yes in E1; bins in living | yes (hashed) | yes | complete, 150-d noise; mirrors only linear | four post-hoc toy changes |
| AN5 | bins | yes | yes | complete, 150-d face | AUC and twin on the dropped version; five post-hoc changes |
| AN6 | bins | yes | yes, incl. a tuned heuristic | complete | prior puts alternatives above the leak in 7/8 worlds; 8 worlds |

---

## Summary table (rules / own hand-set values / failed checks; nothing averaged)

| Design | Rules (+ forms) | Own values | Failed checks | Fatal | My sharpest finding |
|---|---|---|---|---|---|
| AN1 | 0 (+3) | 6 | 6 | none | η is learned label-free (SafeBayes picks 0.2, as labels did); a learned propensity leaks little (replay 0.21 → 0.30 at n = 800) |
| AN2 | 0 (+3) | ≈10 | 8 | none | Π is AN1's strict node; with the constant-gain man counted, AUC 0.95, not 0.999; held-out evidence does not fix early credit |
| AN3 | 3 (+6) | ≈16 | 10 | none | the credit overshoot is linear in rounds (54–61 per item at 512); a known-depth ladder reaches 1 − ε, not ½ |
| AN4 | 2 (+4) | ≈17 | 11 | none | N.2 is mass balance; N.3 means a partner answering 5 % gets her turning 98.6 per 100 |
| AN5 | 0 (+4) | 7 | 7 | none | a change-point reachability ends the vigil in 9–16 bows (pooled: 644–2,534) with no sham readmitted |
| AN6 | 3 (+6) | ≈17 | 12 | none | in the one poor-alternative world it leaves the harm-then-rescue man at need 0.267 against 0.177 staying |

**"Learned" values that could become levers (Principle 6):**
- AN2: P(full) can be raised by a partner who gates his echo by a private drift (the mood paraphraser in multiplicative form): causal equivalence.
- AN3: the reply likelihood ratio Λ, if a partner can tune it to the accrual drop (the withholder), until the ratchet is in.
- AN4: her turn rate, through his answer rate (N.3).
- AN5: the regrowth of I_J under learned forgetting, by a partner whose game keeps changing (the designer's stated residual risk).
- AN6: ŝ through his display (performer, masker), until s is identified by consequences.

**Most original: AN1.** It turns the one thing every mind here already has, the randomness of her own acting, into the experiment that identifies an agent, with exact evidence and no threshold. The lattice it introduces is the frame in which the round's five otherness readouts become one posterior, and its B+E region ("that's just me") is a new kind of state. Under my re-runs it also holds up best: its one label-dependent value is learned without labels, and its one unmeasured hole (learned propensity) is small.

**Boldest: AN6.** It is the only design that gives her an act against him: leaving. It adds a homeostatic unit over another's body and makes the bond relative to what else the world offers. That is the riskiest move of the round, and the toy shows both sides of the risk: it ends the harm-then-rescue payment, and it also leaves good men when alternatives are rich and leaves the abuser even where staying would have cost her less. The repairs (investment as decaying partner-specific capital; poor-alternative worlds) keep the core.

---

## Strongest lines for rounds AO and AP

1. **One otherness posterior on AN1's lattice (AO).** Masked heads of g with stream dropout, her innovations as the E input (Monte Carlo propensities for posterior-sampling planners), evidences summed over channel groups, per-contrast temper by the label-free criterion of Finding 1, and a non-local, empirically fitted prior on effect sizes so that replays are ruled out faster. Battery additions: the constant-gain man, a nonlinear mirror, a multiplicative mood paraphraser, a world whose agents' answers do not depend on mood.
2. **Reachability as a change-point posterior, and acts priced against an alternative (AO).** One repair for AN4's withholding lever, AN5's vigil, AN3's unreleased depressed man and AN2's futile reaching: value every partner-directed act by its *reachable* effect under a learned hazard, and compare it with AN6's CLalt. Prove the bound: need-driven turns ≤ λ/max(p̂·ι₁, Â·d).
3. **The ratchet as a canonical credit form (AO).** For every intake whose credited quantity the partner can lower and raise (AN3's κ̃, harm-then-rescue in AN6, AM1's Δ𝔇̂): credit only rises above the running maximum, the maximum decaying by the population forgetting law. Theorem: credit per item ≤ the range of the quantity.
4. **Investment as learned partner-specific capital (AP).** Worlds where ground, fast weights and his attachment decay while she is away; J(distance) carries their forecast loss; alternatives drawn relative to the leak so half the worlds are poor. That is where the traumatic bond and loyalty through a hard stretch can both be tested.
5. **Attunement (AN2) and care by consequences (AN6) as two counterfactual reads of the same joint model (AP).** Attunement is the predicted response to her bid at his current own state; his deficit should be the latent that best predicts his acts and recovery. Both are derivatives of g; both should be in the audit.
6. **Toy discipline additions.** Positive sets include every kind the readout fails; headline tables are rerun on the final version; priors cover the region where the theory's hard case lives (poor alternatives, unknown protocol depth).
7. **Real data remains the decisive step.** AN3's prediction (gaze outranks acknowledgements early in an acquaintance, less later) and AN1's (innovations identify a partner in Seamless dyads faster than own-past gain) are both checkable on Seamless.

**Operator questions:** none new from this lens. `other.strict` (AN1) is correctly kept from the operator; `bond.any` and `detach` are touched by AN6's leaving and stay where they are.
