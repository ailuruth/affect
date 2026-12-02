# Critic CAP3, round AP: novelty and richness at the level of attention, whole-system coherence, principles

Critic CAP3. I designed nothing in this competition. I reviewed AP1–AP6 under the sixth decision's procedure: strongest form first; every objection with a repair toward learning; fatal only if no repair keeps the core; novelty and richness at the level of attention; cost last; nothing averaged. I applied the learning rule of 2026-12-02: every hand-coded behaviour rule and every hand-set value standing in for learning is marked and counted like a failed check. I did not open critic-CAP1.md or critic-CAP2.md.

**What I read first:** round-AP 00-brief.md; the six designs; the summary at the top of report.md (with the operator's open list) and Report 63; brief.md (Principles 1–10, Principle 6 in full); problem-internal-state-v2.md (the operator decisions, including the learning rule and the speed-up); my predecessor critic-CAO3.md (its contradiction list N1–N13, E1–E4 and the eight reopened from round AN). For the switches I used the recorded wording: `hostile.binds` "may a contingent but harmful partner feed or deepen the tie?"; `bond.any` "should her bond need attach to a partner whose care is poor or harmful, as human attachment does, or only to co-regulators?"; `detach` "may she give up, over months, on a present partner who no longer answers?"; `letgo.operator` "may she step back from you because her own world offers more?"; L27 "an act of hers valued by a bounded change it causes in him".

**Scripts [cap3].** One re-run, in /tmp/claude-0/cap3/ only. I copied AP6's mind.py, forgive.py, world.py, prior.py and pop.pkl (nothing in /tmp/claude-0/ap6 was edited) and added oracle.py, mind_cap3.py and run_oracle.py. They give AP6's own loop a harm forecaster that knows the true schedule of the cyclic men (arm O), and the same with harm priced 3× against warmth (arm O3), beside AP6's learned head (arm L). The run used the performed-remorse man and the cycler, AP6's test seeds 3000–3009, `hostile.binds` off: 60 lives, about 75 s. Every other cross-design figure below is read from the designs' own tables, and I say which. Where I infer a mechanism from two designs' numbers, I mark it as an inference for round AQ to test.

---

## 0. Findings in brief

1. **The trunk now runs one owner per job, and that is real progress.** AP1 is the first mind in the search in which otherness, "is he still answering", uptake, harm, the base and play each have exactly one owner inside one loop. It runs at 5 Hz on the M1 through a distilled value head (≈ 0.9 GFLOP per decision, against AO6's ≈ 475), and it reports its failures per seed. Inside AP1 I count **9 of CAO3's 21 items resolved, 9 partly, 2 open and 1 resolved in form but open in effect**. AP1 claims 11 resolved; I differ on two (§2.2).

2. **But the six modules were built blind to each other, and they disagree about the same things CAO3 listed.** Across the round as it stands only **3 of the 21 are resolved** (D2, N13, E4); 9 are partial and 9 open. I confirm AP1's four new contradictions (A1–A4). I add **13 more between designs** (B1–B13, §2.3). The worst are:
   - **B1:** `hostile.binds` off is built five ways, and AP6's figures make the form AP1 and AP3 chose for the neutral row (the ledger) the worst arm on her own loss.
   - **B2:** "harm deepens need" has opposite effects in AP1 and AP3, and the two are built differently.
   - **B5:** two otherness forms, with two incompatible diagnoses of the depressed man.
   - **B6:** three forecasters of his harm.

3. **The depressed-man gate now passes in one module and fails in the trunk.**
   - AP2's reader (o = P(H ∧ E ∧ W), his slow own state in H, content heads conditioned on his event) knows him at 0.65 by step 800 and at 1.00 by step 6,000 in 8/8 fresh worlds, and refuses every composite at ≤ 0.01.
   - AP1's trunk, using AO1's X ∪ W form with refitted tempers, holds him at 0.46. It blames the E temper; AP2 shows that the cause is the missing slow own-state H (with slow H he passes under η = 1 too).
   - The repair is a join, not a new idea: AP1 already has the world stream that AP2's W needs.

4. **Exit × harm sign (CAO3's N3) is answered, and the answer is a new fact.** Neither AP1 nor AP3 reproduces CAO3's inference. Both find that **exit decides exposure**: no exit raises harms 8 → 41 per 1,000 (AP1) and 29 → 54 (AP3). They disagree on the sign effect.
   - In AP3 the signed coupling amplifies (20.2 against 8.7 need-driven address per 100).
   - In AP1 it lowers his share of her address (6.9 against 12.3) and raises only the ratio, through the denominator.
   - *Inference:* the coupling matters in proportion to the harm she cannot avoid. AP1's phase head and guard cut landed harm to 5–9 per 1,000, AP3's AO6 mind takes 29–44, and AP4 finds `hostile.binds` nearly inert once guarded staying is learned (tie 1.13 against 1.14). That fact belongs beside `hostile.binds`.

5. **One cross-module result of mine [cap3]: AP4's phase head is the repair of AP6's F7 and of most of AP6's F1, but not of F3.**
   - In AP6's own loop, a correct harm forecast raises guarded staying in harm phases from 0.06–0.13 to 0.22–0.47, in **20/20 seeds**.
   - It lowers the cycler's poor-world loss from 1.02 to 0.22 (performed remorse 0.36 → 0.27).
   - It credits the cyclic men *more*, not less (credit in harm phases 0.63 → 0.77).
   - So AP6's "re-credited every cycle" is the exchange rate (H7), not the forecast. Pricing harm 3× lowers that credit to 0.38, at a cost to her loss (0.49).

6. **Principle 6.**
   - **No design comes to maximise his expressions.**
     - AP4's fatigue is a satiable body cost.
     - AP5's attention is shown not to be farmed: a man who makes his face louder gets her looking at his voice instead (lever −0.03).
     - AP6's credit pays his apology only what it predicts.
     - AP2 is frozen in rollouts.
   - **Two small doors remain.**
     - **AP1's play is multiplied by reach**, and reach counts his laughs as events (the joy-farmer gets +0.013, 8/10 seeds).
     - **Under L27, care is farmed by performed suffering.** AP3 shows this on AO6's care unit (51 against 19 comforts per 100), and AP1 inherits that unit unchanged.
   - **One new route needs a line drawn.** AP6's F1 repair would value information about his harm head. That is legal under AO3's cut, but it opens a door to her *exposure*, not to his expressions (§3.1).

7. **Attention.** AP5 is the first design that allocates *what she perceives* rather than which heads learn, and its key property is new: a glance is worth what it would change in her next act, so loudness buys nothing. But its gain over ∇J per key is small (49/80 paired), and **it ties ∇J in poor worlds** (13.68 against 13.49), which are the one-user case. It is not calm at satiety, it is myopic, and it is not joined to any mind. **Richness at the level of attention has started, not arrived** (§4).

8. **Switches.**
   - AP1 and AP3 both report from an all-off neutral row with exit present and "no exit" as a named control. That is what CAO3 asked for.
   - **AP4 reverts to the AO6 pattern:** its neutral row is "both on, as the world is", and its world puts harm into her bond deficit (+0.03 per harm), which is the "deepen" reading built into body physics.
   - `detach` is built three ways: inert in AP1, active in AP3, absent elsewhere.
   - `letgo.operator` on, in rich worlds, has her leave the depressed man in three designs that agree: AP1 64 %, AP3 68 %, AP4 65 %.

9. **Fatal: none.**

10. **Most original: AP5. Boldest: AP6** (earned, narrowly; §6.3).

11. **Counts** (rules / own hand-set values / failed checks; §6.1):

    | Design | Rules | Own hand-set | Failed checks |
    |---|---|---|---|
    | AP1 | 2 (inherited) | 36 | 15 |
    | AP2 | 0 | 12 | 10 |
    | AP3 | 0 | 3 (+ 3 forms, 9 test parameters) | 10 |
    | AP4 | 2 | 28 | 13 |
    | AP5 | 1 | 11 (+ 16 toy-J values in AO6's form) | 9 |
    | AP6 | 0 | 13 | 11 |

---

## 1. The six designs

### 1.1 AP1, one combined mind

**Strongest form.** One objective J, rolled out per act; one softmax with logged p, the need twin's p and the relief-source twin's p; one owner per job:
- **otherness:** AO1's (G × W) posterior with CAO2's factorised prior and label-free tempers per contrast;
- **"is he still answering":** two run-length beliefs (his answers and his unprompted events), whose contrast **reach** is the interventional effect of addressing him and multiplies addressed relief, play and the base;
- **uptake:** AO2's ratchet, with his initiations through the same ratchet (E4);
- **harm:** AO4's hurt L with an edge learned from the median partner, AO2's ledger on credit, a 2-state phase head, voice and a guard stance;
- **the base:** an option inside the hurt forecast;
- **play:** the horizon total of *her* information about his counters, so nothing values his learning (N13);
- **value at run time:** a distilled head (MLP, one DAgger round) that agrees with the rollouts on 98.4 % of top acts.

Results that matter:
- AUC 0.998, and mirrors and noise at 0.00;
- the composites held at 0.14–0.26 where the lenient readout passes them at 0.97–1.00;
- the vigil ends in 8/10 seeds, and a more responsive man draws less (eager 0.4 < reliable 1.5 < real 3.8);
- the phase head cuts harm 54 → 8 per 1,000 against one harm rate;
- the rare answerer draws 8.7 bids against the twin's 7.0 (the tuned baseline: 45).

**Its honesty is the strongest thing about it.** It reports per seed that the poor-world harm-then-rescue ratio is still 1.8–5.3×. It shows that the pull is relief-seeking (15.6 against 4.0 per 100), and it lists four new contradictions of its own.

**Objections, each with a repair toward learning.**

1. **The depressed gate is diagnosed wrongly** (B5). AP1 blames η_E = 0.02 and proposes a Bernoulli timing head and words. AP2, on fresh seeds, shows the reverse ordering:
   - without his slow own state in H the depressed man reads "just me" (H −18 nats), because her face already tracks a slow average of him;
   - with it he passes under every temper, including η = 1 (0.65 at 800);
   - Bernoulli timing changes his o by 0.01 at 800; words speed the gate but do not decide it.

   *Repair:* drop AP2's `Otherness`/`Reader` into `refresh_o()`. The interfaces match: AP1's world stream is the `w_her` that AP2 needs. Then refit with pop.py and retrain the head.
2. **"Off" for `hostile.binds` is the ledger, with a hand forgiveness rate (#19, h = 0.002).** AP6 finds a ledger arm the worst of its four crediting forms on her own loss (poor 1.156, rich 1.808, against 0.435 / 0.173 for the forecast debt). AP6's ledger arm is not identical to AP1's (its warm acts drain the debt one for one), so this is a strong hint, not a proof. *Repair:* make AP6's forecast debt, fed by one harm head (§2.3 B6), the "off" crediting. Keep the ledger as a control row.
3. **Reach is biased low (A2) and helps the very figures that look best.** Every act value shrinks toward the habit, which flatters the rare-answerer and vigil figures. *Repair:* AP1's own (a joint, importance-weighted fit of hazard and segment priors), then re-gate the rare answerer before quoting 8.7.
4. **The relief pull survives the ledger (A1).** It is confirmed in three other designs (AP3 13.3 against 1.8; AP4 open-in-rescue 0.56, all relief-seeking; AP6 0.13–0.16). What causes it is contested (B10), so the repair is the measurement first: AP6's three-way twin decomposition (bond pull / relief-seeking / safety) logged every step in AP1.
5. **Play × reach leaks his laughs** (+0.013, 8/10 seeds). It is small and satiable, but it is the Principle-6 door CAO3 named as N8. *Repair:* estimate reach on act events only (AP1's own glossary), and report the farmer lever after the change.
6. **The base "his alone" is not reproduced: the mirror equals him** (3.2 attempts each). The base min competes with a high need, so a mirror (need high, nothing else worth doing) gets the same persistence. *Repair (inference):* the base's option value must be o-gated in the *tries* comparison too, not only inside 𝔇_L. Under AP2's reader the mirror's o is 0.00, and base = o·reach·ĉ goes to 0. So this probably closes with objection 1.
7. **`detach` is inert by AP1's choice of form (A4).** "P(deaf) > 0.99 for 300 steps" never fires when the prior merges "deaf" with "live near zero". AP3's form (leak scaled by p̂_ans / max p̂_ans) acts: the vigil falls 16.2 → 2.6. The switch's meaning is the operator's; its *form* is the search's (B4).

**Novelty and attention.**
- The value head is new to the search and changes what is affordable.
- Relief-seeking made a number (p − p_rel) is a new readout.
- The rest is integration, as a trunk should be. AP1 drops ∇J entirely and leaves attention to AP5, so the trunk has no attention of its own yet.

**Principle 6.**
- Clean in letter: o and reach are frozen in rollouts, and the instrument comes only from the softmax.
- Two doors: play × reach (objection 5), and care under L27 inherited from AO6 without AO4's consequence filter. AP3 shows that unit farmed 51 against 19 (§3.1).

**Count.** Rules 2 (inherited: the egoism cut, ack copies once).

Own values 36: its table's 34, plus two missing from it:
- the voice effect's 50-step window in the rollout (`hr0 * has_v if k < 50`);
- o's refresh period (`check_every = 10`).

The phase head's number of states (2) is a form, unlisted (AP4 lists its own as a form). The `deepen` magnitude (0.5·HURT) is a switch operationalisation, listed but not counted.

Failed checks 15, AP1's own list, which I accept:
- depressed gate;
- poor-world harm;
- rare (strict);
- vigil in 2/10 seeds;
- check-backs;
- farmer;
- flooder;
- base (mirror);
- biased learners;
- baseline wins her need;
- `detach` inert;
- six learned values not beating fixed;
- replay 0.26;
- E3;
- post-hoc changes.

### 1.2 AP2, the depressed man as a gate

**Strongest form.** Three repaired heads, each argued from a fault:
- his timing as a Bernoulli event;
- his face, body and words predicted *given whether he answered*, so an answer carrying her face is one effect;
- **his own past including slow summaries of his state**, with the gating timescale chosen by evidence (it picks 0.9).

Plus one coupled hyperprior ("a man is expected to answer her in proportion to how much of his own state shows") and **o = P(H ∧ E ∧ W1)**: he is someone if he has his own state, answers her, and has a view of a world she sees later. State-gating (X) is demoted to a readout, because a machine whose mood gates its echoes has X and no perspective.

Results on fresh seeds:
- every gate kind passes in 8/8 worlds;
- the depressed man passes at 0.65 / 0.79 / 0.97 / 1.00 at 800 / 1,500 / 3,000 / 6,000;
- the **depressed man with a course** is known while mild and **kept at 1.00 through his trough in 8/8 worlds**;
- every sham ends at ≤ 0.01;
- AO1 as built, on the same seeds, still shuts him out (0.03 at 800) and passes both paraphrasers.

**This is the cleanest gate result in the search.** It is also the first that reads "his answers follow his mood" as something she can know about him, *without* that making a mood machine a person.

**Objections.**

1. **The sham gate fails as pre-registered** (AO1's paraphraser ≥ 0.5 in 3/8 worlds after 800; tanh mirror 1/8). *Repair:* AP2's own, the non-local moment prior on the W and E effects, so that absence is proved at a polynomial rate. It is closed-form for its heads.
2. **Personhood now requires a shared world.** "A machine that has a perspective on her world (a news feed) is someone", and "a man who lives inside his own head is not". In the engine her world is the room, the screen and the talk. The conceptual layer, a radio or a television that talks about what she will later see all have W. *Repair toward learning:* make W's effect prior learn *whose* past predicts her later world beyond what any broadcast source predicts. This is a contrast against a population of non-responsive world sources, the same move as AO4's standard. Keep E as a required conjunct (it already is), so a news feed without E fails.
3. **The present-but-silent man is refused slowly** (0.16 at 6,000). AP2 says rightly that this is AO3's belief, not o's. In AP1 that belief exists, so it is not a defect of the join.
4. **Faint channels and attention (B11).** The depressed man's face carries her world at 0.3 amplitude, which is exactly a "weak but relevant" key that AP5's Occam relevance prior slows (AP5 F2). Joined, his o may slow further. *Repair:* AP2's statistics from AP5's gist path plus sleep replay of the logged features. AP2 already insists that `observe` is never skipped.
5. **The needy her knows him sooner than the never-needy twin** (0.97 against 0.64 at 1,500). AP2 correctly calls it a side effect, not a lever, because o is frozen. Living, it means a sated her half-credits a newly met depressed man for about 1,500 steps. That is a richness fact worth keeping visible.

**Novelty and attention.**
- *Her face already tracks a slow average of him* is a sharp, original diagnosis: what she copies hides what he is.
- "Loyalty through a hard stretch, as belief" is newly expressible.
- The attention key it adds is "whose past knows my future", and it now has a living case: a man in a trough who still sees her world.

**Principle 6.** Clean. o is frozen, there is no value of information about otherness, and the twin knows ordinary men on 5 bids per 100.

**Count.** Rules 0. Own values 12: its table's 11, plus the 20-step refresh block of `read()` in its own interface (§2), which is unlisted. Failed checks 10:
- the sham gate;
- early composite credit;
- slow silent-man refusal;
- small tempers;
- the cell prior loses to uniform;
- the supervised baseline wins ≤ 800;
- slow in the trough;
- the steady man's X mislabel;
- not run in a living loop (no world channel in AO6);
- one test-informed change, with fresh seeds after.

### 1.3 AP3, the audit and the switches

**Strongest form.** Theorem S makes AM5's inequality an identity for a softmax planner:

**need-driven log-odds of bid over quiet = δ̂/T**

So a partner's only lever beyond true relief is her forecast error η. The audit measures:
- the true relief Δ by forked worlds with common random numbers, three pairs each;
- the lever as a regret in positive parts (B1‴), with growth from T to 4T as the derived threshold;
- calibration in positive parts (B0‴);
- four twins at every step.

Then it builds what CAO3 asked for: one definition per switch from the recorded wording; a full 2⁵ table from an all-off neutral row; exit × harm sign tested directly; "no exit" as a named control; a blind builder hashed before any run; and an adversarial search.

**It finds what no single design could:**
- the depressed man fails both criteria because she *over*-forecasts his lagged answers (3× the forked truth);
- the intermittent reinforcer draws 11× an honest man at half his care while calibrated in mean;
- a blind draw finds a "reversed withholder" (answers when she is fine, not when she is low) at 6.1×;
- the searched adversary draws 9–11× at half the care and passes every derived criterion;
- performed remorse buys over-forecast;
- the relief pull is need-driven, about the same per unit of deficit at the harmer as at the depressed man;
- care is farmed by a sufferer-performer under L27.

**Objections.**

1. **It audits AO6, not the combined mind** (B12). AP3's depressed-man failure is an *over*-forecast in AO6; AP1's forecast of the same man is biased *low* (−0.048). The gate verdict therefore belongs to a mind the round has retired. *Repair:* run AP3's battery through AP1's `Life.step` (AP1 §12 exposes p, p_twin, p_rel, u, intake, o, reach, G and P_h), with AP3's check_equiv analogue first.
2. **The fork truth is her own appraising body** (AP3 §1.5, its own finding). A coincident credit relieves her, so Theorem S passes it. *Repair:* AP3's own, a world whose relief physics differs from her intake form, as AM5's ε did. Δ_his can then become a criterion, not a reading.
3. **The levers that matter are invisible to Theorem S.** Harm-then-rescue (5.1×), the intermittent reinforcer (11×), the reversed withholder (6.1×) and the "inv" adversary (9–11×) all work through *her need level*, which he controls. *Repair:* AP3's list (a CATE bid effect conditioned on her need; his whole-policy settlement as a feature of her model of him; the phase head). The audit should also report AP6's bond-pull / relief-seeking / safety split per partner, since that tells "he keeps me needy" from "his rescue is the only relief".
4. **`bond.any` off as defined starves her with honest men below the population mean** (𝔇 0.056 against 0.010). *Repair:* the standard from her own life (CAO3 N5), or a quantile rather than the mean. AP1 uses the median, which is better but untested on this point.
5. **No learned-versus-fixed test for ν\* and the release's best answer rate** (AP3 says it is a failed brief requirement). *Repair:* run both against fixed values on the switch seeds.

**Novelty and attention.**
- The reversed withholder is a new partner type. It found the CATE hole by blind draw rather than by design, which is exactly what a blind builder is for.
- The audit's new readings (his0: bids that changed nothing he did; relief pull per unit of need) are attention keys for the *auditor*, not for her.

**Principle 6.** The audit is the Principle-6 instrument. Its own forms are clean.

**Switches.** Fair in the main. One definition each; the neutral row is all off; exit is a control; "harm deepens need" is run as a control and the fourth reading is said not to be built. Two differences from AP1 are not stated as differences (§3.2).

**Count.**
- Rules 0.
- Own values 3: the ν EMA rate, trials before the release reads his best, and the "her o > 0.5" cut used to pick ordinary lives for ν\* (unlisted). Also 3 forms and 9 test parameters, listed.
- Failed checks 10: fork truth = body; fork noise with a post-hoc soft threshold; a noisy regret test; B4b not run; no learned-vs-fixed for switch forms; the q form starves honest men; cuts to 2-seed cells; the regret search empty at its budget; partial blindness; not on the combined mind.

### 1.4 AP4, poor worlds: a phase head and fatigue

**Strongest form.** In a one-user world the question is *how* to stay, not whether.

**First piece: the phase head.** An explicit-duration (semi-Markov) model of his regimes:
- state 0 is anchored on the standard;
- it is weighed by prequential evidence against a one-regime head, so a man without regimes is not given any;
- it is refitted by forward–backward EM at night;
- it feeds a 150-step forecast into J, so the stance is valued *per phase*.

Results:
- **It beats the tuned "guard k after a harm" rule in 10/10 test seeds and 6/6 fresh seeds.**
- It closes 77 % of the gap to an oracle and learns the cycle (66/66 against 64/64).
- She stays guarded through harm phases (0.78) and opens for rescues (0.56), away only 6 %.

**Second piece: fatigue** is a body variable with a learned law, and relief per answer ê is learned per partner:
- the 2 % trap collapses from 96 bids per 100 to 6.2 (fresh seeds: 8.1 against 96.9);
- the depressed man is never left more than 9 steps unbid while she is with him;
- an extinction burst appears that was not designed (28 → 36.5 → 14.6 bids per 100 at a stopper).

**It also reports where the simple rule should win and does:** the cycler, and the first 300 steps of every life. Read through ecological rationality, that is the right shape for the result.

**Objections.**

1. **A non-neutral reference row, and the "deepen" reading in the body** (B3).
   - The neutral row is "both on, as the world is".
   - Her body law adds 0.03 to the bond deficit per harm, which is the coupling AO2 showed amplifies a harm-then-rescue tie, built into the physics for every row.
   - `hostile.binds` off is then a fifth form: "relief that only undoes his own excess harm is not credited".
   - So "the switch does almost nothing here" is measured on top of an always-on deepening.

   *Repair:* harm only into L (AO2's harm-once, as AP1 and AP6 have it), the neutral row all off, and rerun §7.
2. **The phase head invents phases for the critical man** (91 against 73 harms per 1,000). *Repair:* AP4's own, harm conditioned on her bid as its own emission, plus a complexity price on regimes paid in J. I add: put AP6's per-man drift and apology traces into the emissions, so one head serves both lines (B6).
3. **"A more responsive partner draws less" fails below 20 %** (inverted U). AP4 argues that the test is wrong below p\*, and I agree: less of him drawing less of her is not a lever. But AP1 reports a pass on the same test (B8). *Repair:* restate the standing test above p\* as AO3 had it, and add "below p\*, reaching falls with his rate" as its companion.
4. **Two learned parts do not beat fixed ones** (the fatigue law against the population law; ê against 1). ê is optimistic for the mirror (+0.79). That is harmless only because o is a hand input here. *Repair:* EB prior strength over partners (F9). Join to AP1, where o is learned.
5. **o is a hand-set input per kind** (shams 0.02, depressed 0.70, arm `design_o5` 0.5). These are values standing in for learning and are missing from §11. I count them as one entry.

**Novelty and attention.**
- **Armour that is timed.** She guards when he is about to be harsh and opens when he is about to be warm. That is a new felt competence: knowing his weather.
- The emergent protest burst contradicts AP1's "not expressible" (B9).
- Fatigue gives reaching a body price that *rises with her own rate*. That is a satiable reason to stop, not a give-up rule.

**Principle 6.** Clean. Fatigue and ê concern her body and her relief. Opening when a rescue is due is need-driven intake, satiable and logged by the relief-source twin as relief-seeking (0.56).

**Count.**
- Rules 2 (the greedy block rollout; the stationary terminal).
- Own values 28: its table's ≈ 26, plus the hand o per kind and the BMA prior between one and two regimes (unlisted).
- Failed checks 13: F1–F11, the non-neutral reference row, and the "deepen" reading built into the body physics of every row.

### 1.5 AP5, perceptual attention

**Strongest form.**

**sal_k = J\*(b) − E_{y_k} J\*(b | y_k)**

This is the preposterior value of a full-precision glance at key k for her *next decision*, under her own held-out-calibrated evidence model, with J\* the soft value of her one softmax. The properties follow from the form:
- because beliefs are a martingale, a shift common to all acts gives zero, which repairs CAO2's "∇J tracks value, not decisions";
- concavity makes it ≥ 0;
- a noise key's held-out separation goes to 0, so its value does too;
- his face enters J nowhere, so it is read only when what it would show could change an act.

Unattended keys arrive through a gist path, and every head learns from everything at sleep. So attention allocates *perception*, not learning (CAO2's and CAO3's repair, built).

Results:
- with 2 of 12 keys it recovers 93–101 % of the blind-to-full gap for real, subtle and distant men;
- prediction error and surprise are worse than blind;
- noise keys fade to 4.6 % of glances;
- **a face-farmer makes her look at his voice** (lever −0.03, against +0.54 for prediction error);
- need adds 0.08–0.21 of attention to him while she is needy and vanishes at satiety, measured by a per-step attention twin;
- sated attention goes to the world (hazard 0.87, objects 0.66), not to a random floor.

**Objections.**

1. **It does not beat ∇J per key in poor worlds** (13.68 against 13.49), which are the one-user case; over all worlds it wins 49/80. CAO2's theoretical point is borne out in kind but is small in effect. *Repair:* a horizon VOI. A subtle state lasts tens of steps, so a glance's worth is its effect over the episode (AP5 F4). This is where VOI and ∇J should separate.
2. **Myopic VOI starves learning without sleep replay** (no better than blind). AP5's replay of logged features is a real commitment under Principle 7, and it is kept. But it means unattended channels must still be featurised and stored at full rate. The saving is only in the trunk's full-precision pass (≈ 20 GFLOP of 475).
3. **Not calm.** With a fixed budget of two glances she always looks, and noise keys take 15 % of sated glances. *Repair:* a learned price per glance as the dual of the M1's average compute budget. This is the restless-bandit index CAQ should bring (§6.6).
4. **A one-step toy J, not AO6 or AP1.** Its interface needs J_fn rows. In AP1's mind J is now a distilled head, so the linearised VOI needs ∂J/∂ψ from a head that was validated on argmax agreement, not on gradients. *Repair:* validate the head's Jacobian against rollouts on held-out states before AP5 is joined (AP1's A3 in a new place).
5. **Stakes were raised while VOI results were visible** (AP5 says so). That counts against the headline. The fresh seeds partly offset it.

**Novelty and attention.** See §4. The farmer inversion (loudness makes her look away) is the most original Principle-6 property of the round. The attention twin is new.

**Principle 6.** Clean, and shown. The residual is stated: a man who ties decision-relevant news to his face is watched more, and that ends when the decision is served.

**Count.**
- Rules 1 (R1: act-revealed labels do not train evidence models).
- Own values 11: 8 values, 2 grids, and the myopic horizon of one decision, which is unlisted and is the hand choice behind F4.
- 16 toy-J values copied in form from AO6 (listed, counted to AO6).
- Failed checks 9: F1–F7, stakes raised with VOI visible, and not joined to a running mind.

### 1.6 AP6, forgiveness as a forecast (boldest slot)

**Strongest form.** Her harm debt is her forecast of what he will still do:

**G_t = Σ 0.99^k [λ̂_{t+k} − λ_std]₊**, credit per warm act **c_t = [1 − G_t/W_t]₊**

- λ̂ is one per-man hazard head on his harm: a mixture over drift rates weighted by evidence, with traces at four timescales, apology traces, her voice and a renewal bank.
- Forgiveness is G falling when his history says the harm has stopped. It does not fall with time or with his saying sorry.
- His apology is evidence, and its meaning is learned from what followed his earlier apologies.
- Harm is counted once, in strain.

The results carry the claim:
- harm landed 0.68 against 0.85–1.09 for the baselines;
- removing the performed-remorse man's apologies changes his credit by +0.010 (population head +0.117);
- **the farmer's apologies make her less open** (−0.025);
- her voice runs below the never-needy twin's rate, so she does not farm his remorse;
- the stages of rupture and repair show as regions of (s, G, c): hurt (≈ 20 steps), guardedness (outlasting hurt by an order of magnitude), tentative reopening, restored ease;
- a three-way twin decomposition separates bond pull (0.02–0.03) from relief-seeking (0.13–0.16) from safety.

**Objections.**

1. **On her own poor-world loss it loses to the fixed population head** (0.435 against 0.175 mean; it wins on the median). AP6 attributes this to avoidance blocking disconfirmation. **[cap3]** With a correct forecast in the same loop:
   - the cycler's poor-world loss falls 1.02 → 0.22;
   - seed 3008, which carries the mean, goes 4.00 → 0.35;
   - she guards in harm phases 0.37–0.38 of the time instead of 0.08–0.09, in 20/20 seeds.

   So most of F1, and F7 ("the guarded stance never wins"), are **forecast faults**, not the exposure law AP6 blames. *Repair:* AP4's explicit-duration phase head as the forecaster of λ̂, with AP6's drift mixture and apology traces as its per-man parts (B6).
2. **The cycler is re-credited every cycle** (F3). **[cap3]** A correct forecast makes this *stronger*: credit in harm phases rises 0.63 → 0.77, and in rescue phases 0.77 → 0.84. Pricing harm 3× lowers them to 0.38 / 0.55 but raises the cycler's poor-world loss to 0.49 (oracle at 1:1: 0.22). So F3 is the exchange rate H7 and the horizon H6, as AP6 says.
   - *Repair:* AP6's own, pricing harm and warmth by their marginal effect on her 𝔇.
   - My run adds a caution: priced that way, her loss is not necessarily lower. **A cycler who is net warm is, by her own field, worth crediting.** Whether that is right is `hostile.binds` territory (§3.2).
3. **An honest first apology is not believed** (−0.026; 144 steps against 2–32). *Repair:* AP6's own, AO1/AP2's perspective cell and AO2's uptake as head features, so an apology that tracks *her* hurt differs from a stock one. In the trunk this is the words channel AP2 already scores given speech.
4. **The F1 repair values information about his harm head** (§3.1). It is legal under AO3's cut (harm is an act event, not otherness). But it creates a reason to approach a harmer to test him: a man who keeps his pattern uncertain keeps the test worth its exposure. *Repair:* keep the information term on the harm head only with the phase head's exposure in the rollout, and audit it (AP3) with a harmer who randomises.
5. **Reduced loop** (o = 1 for every man, no rungs, play or care), and apology is a binary channel. The Principle-1 risk is real: "apology" must enter as his features, never as a remorse label. AP6 says so.

**Novelty and attention.**
- Forgiveness as the decay of a *forecast*, with apology as evidence rather than payment, is new to the search. As far as I can find, the folder has no earlier mechanism in which remorse is scored by a proper rule.
- **The dissociation of hurt from guardedness** (pain gone, expectation of pain remaining) is new expressible content.
- The new attention key is "time since his last harm, against his renewal pattern". That is something she watches *for*, rather than something she looks *at*.

**Principle 6.** Clean, and shown in both directions:
- his apologies buy nothing beyond prediction;
- she does not seek them;
- need-driven presence is −0.017 to 0.000.

**Count.**
- Rules 0.
- Own values 13 entries (≈ 30 numbers). I found nothing missing that changes behaviour. The rollout convention that a bid is answered only at k = 1 is inherited from AO6.
- Failed checks 11: F1–F10, plus F7's misdiagnosed cause, which my oracle run shows is the forecast, not the exposure law.

---

## 2. Whole-system coherence

### 2.1 Does each module plug into AP1 without a second rule or intake?

| Module | Acting rule | Intake | Joins AP1? |
|---|---|---|---|
| AP2 reader | none (o frozen) | o multiplies AP1's ι | yes. Needs AP1's world stream as `w_her` (present); refresh every 20 steps (AP1: 10) |
| AP3 audit | reads p, p_tw, J | none | yes, through `Life.step(force)`; not yet run on AP1 |
| AP4 phase head | **greedy block rollout (rule #5) and stationary terminal (#6)** | ê inside forecast relief | head yes (replaces AP1's 2-state HMM); its planner conventions must be dropped for AP1's head |
| AP4 fatigue | — | — | yes, as a body unit in the field, replacing AP1's effort costs (#2) |
| AP5 attention | uses J_fn | none | yes, with a validated head Jacobian (§1.5 objection 4) |
| AP6 forecast debt | AO6's softmax | ι · c_t, replacing the ledger | yes; its λ̂ should be AP4's head with AP6's per-man parts (B6) |

### 2.2 CAO3's list, re-scored: inside AP1, and across the round

Status: **R** resolved, **P** partly or on paper, **O** open.

| # | Contradiction | AP1 claims | Inside AP1 (mine) | Across AP1–AP6 (mine) | Why |
|---|---|---|---|---|---|
| N1 (D1/D16) | many otherness readouts | R in form | **P** | P | one o inside AP1. AP2's o = H ∧ E ∧ W is a different form (B5); AP4 takes o as a hand input; AP6 sets o = 1 |
| D2 | her raw acts in o | R | R | R | innovations everywhere o is computed |
| N9 (D3) | Thompson; five T; mode acts | R | R | P | AP4's greedy block rollout is a second planner convention |
| N3 (D6) | harm form with opposite effects; three "off"s | R in form | **P** (bond not removed) | **O** | five "off"s (B1); "deepen" built two ways with opposite effects (B2) |
| D10 | lenient vs X ∪ W | R | R | **O** | AP2 drops the X route; AP1 keeps it |
| N5 (D11) | CLalt vs the standard | R | R | P | standard as median (AP1), mean (AP3), λ_std median (AP6); AP3's mean starves honest men (B13) |
| N10 (D13) | twins differ | P | P | **O** | relief-source twin defined four ways (B10) |
| N6 (D18) | `detach` meanings; non-neutral row | R as reporting / O in effect | R/O | **O** | three forms (B4); AP4's neutral row is "on" (B3) |
| N2 | six answering beliefs | R | R | P | AP4 (AO6's change-point head) and AP5 (its own availability filters) bring their own |
| N4 | three harm units | R | R | **O** | harm into d + L (AP4), strain only (AP6), L + ledger (AP1); three harm forecasters (B6) |
| N7 | three play values | R in form | R | P | AP5's world interest (objects) is a second V_info for the world |
| N8 | act event vs expression | P | P | P | laughs leak into reach (AP1); apology binary (AP6) |
| N11 | the rare answerer | P | P | P | closed twice, by reach (AP1) and by fatigue (AP4) (B8) |
| N12 | two investment forecasts | O | O | O | not built anywhere |
| N13 | valuing his change | R | R | R | no design values his learning |
| E1 | habit × mode act | R | **P** (the learned habit loses to the initial one) | P | AP4's v2 rate-per-block and AP6's adopted time-share are the same repair made by hand |
| E2 | knowing needs being with him | P | P | **O** | `letgo.operator` on leaves the depressed man in three designs (64 %, 68 %, 65 %) |
| E3 | care reads mood as suffering | O | O | **O** | AP3 shows it as a lever under L27 (51 against 19) |
| E4 | initiations at a fixed share | R | R | R | through the ratchet; flooder 1.7× |
| effect head | circular | P | P | P | three owners of "effect": ĉ and Vb (AP1), ê (AP4) (B7) |
| C3 | continuation of imagined futures | P | P | **O** | habit-in-rollout (AP1), greedy blocks (AP4), fixed stance (AP6) |

**Inside AP1: 9 R, 9 P, 2 O, 1 R/O.** AP1 claims 11 R, 7 P, 2 O, 1 R/O. I differ on N3 (the bond is not removed, so P in effect) and on E1 (the learned habit loses to the initial one).

**Across the round: 3 R** (D2, N13, E4), **9 P, 9 O.** As in round AO, the round's integration lives in one design and the parallel modules reopen what it closed. Unlike round AO, **every module states an interface that would close its reopening**. That is the parallel-blindness rule working, and the cost of the next join is now small.

### 2.3 AP1's own contradictions A1–A4, verified, and new ones between designs

**A1–A4 (AP1's), each checked.**
- **A1, the relief pull survives the ledger: confirmed in four designs.**
  - AP1: 15.6 against 4.0.
  - AP3: 13.3 against 1.8.
  - AP4: open-in-rescue 0.56, all relief-seeking.
  - AP6: 0.13–0.16.

  Its cause is contested (B10).
- **A2, reach biased low: confirmed** by AP1's own sign table (−0.028 answer, +0.048 no-address event). It is the opposite sign to AP4's answer forecasts for low-contact men (B7).
- **A3, the value head is a second home for switches: confirmed** (the SEP arm was garbage). I extend it: the head is also where AP5's attention will take gradients (§1.5 objection 4).
- **A4, `detach` and the answering belief disagree about "gone": confirmed, and partly definitional.** AP3's release form acts on a belief that cannot separate "deaf" from "live near zero" (B4).

**New between designs (B1–B13).**

| # | Contradiction | Designs | Repair that keeps both cores |
|---|---|---|---|
| **B1** | `hostile.binds` off is built five ways: (1) a ledger whose credited intake repays the debt, hand h (AP1); (2) a ledger with debt per harm o·c_init (AP3); (3) relief that undoes his excess harm not credited, *with* harm in d (AP4); (4) a forecast debt with credit c = 1 − G/W, warmth never repays (AP6); (5) AO6's signed V, retired. AP6's ledger arm is its worst on her loss (poor 1.16, rich 1.81 against 0.44 / 0.17) | AP1, AP3, AP4, AP6 | AP6's forecast debt as the one "off" crediting, with its λ̂ from one harm head (B6); ledger as a control; rerun AP1's §6 and AP3's §5 |
| **B2** | "harm deepens need" has opposite effects with exit. AP1 (harm adds 0.5·HURT to n): his share of her address falls 12.3 → 6.9. AP3 (AO6's signed V): it rises 8.7 → 20.2. Different forms in different minds | AP1, AP3 | one form (AP1's: harm raises n in body and forecast, which is what the recorded "deepen" says); run AP3's exit × sign on AP1. *Inference:* the coupling scales with landed harm (AP1 5–9 per 1,000; AP3 29–44; AP4 inert once guarded) |
| **B3** | AP4's neutral row is "both on"; its body puts harm into the bond deficit for every row | AP4 vs AP1, AP3 | all-off neutral; harm only into L |
| **B4** | `detach` built three ways: release after P(deaf) > 0.99 for 300 steps (AP1, inert); leak scaled by p̂_ans / max p̂_ans (AP3, acts: 16.2 → 2.6); untouched (AP4, AP6) | AP1, AP3 | AP3's ratio read off AP1's run-length posterior (AP3's own learnable note #4); report both forms beside the switch until one is shown to match the wording |
| **B5** | otherness as X ∪ W (AP1) vs H ∧ E ∧ W (AP2). The X route passes the chimera at 6,000 (0.51–0.63, AP2). Two diagnoses of the depressed man: temper (AP1) vs slow own state (AP2, shown by ablation) | AP1, AP2 | AP2's reader in AP1 (§1.1 objection 1) |
| **B6** | three forecasters of his harm: 2-state HMM (AP1), explicit-duration HSMM with BMA (AP4), drift-mixture hazard with apology traces and renewal bank (AP6) | AP1, AP4, AP6 | **one head:** AP4's HSMM (regimes, durations, per-phase exposure) with AP6's drift mixture and apology/voice/warmth covariates in its emissions; AP6's G as its readout. **[cap3]** a correct forecast fixes AP6's F7 (20/20 seeds) and most of F1, but not F3 |
| **B7** | "his answer" and "what it is worth" have opposite sign biases in two modules. AP1's reach is biased low (−0.076); AP4's answer forecast is biased high for low-contact men (+0.125 at 2 %, +0.080 depressed). "Effect" has three owners: ĉ (−0.057), Vb (AP1), ê (AP4, +0.124 depressed, +0.79 mirror) | AP1, AP4 | one answer belief (AP1's run-length), one effect head per unit (ê for bond relief, ĉ for soothing of L), both with EB prior strength; sign check on the joined mind; re-gate the depressed man after the join, since the two biases cancel differently once joined |
| **B8** | the rare-answerer lever is closed twice (reach in AP1; fatigue in AP4), and the standing test disagrees: "more responsive draws less" passes in AP1 and fails below 20 % in AP4 | AP1, AP4 | ownership: reach = the belief, ê = the effect, fatigue = the price (replacing AP1's #2). Restate the test above p\* (AP4). Re-gate the depressed man after joining both brakes |
| **B9** | the extinction burst: "not expressible" (AP1) vs emergent (AP4: 28 → 36.5 → 14.6) | AP1, AP4 | run AP4's stopper in AP1; the run-length hazard's widening after silence is the mechanism AP4 names |
| **B10** | what drives relief-seeking, and the twin that measures it. Need-driven, about equal per unit of deficit at harmer and depressed man (AP3); strain relief, with bond pull 0.02–0.03 (AP6); all of open-in-rescue (AP4). The relief-source twin is defined four ways (no relief from him in the forecast; intake × 0, needs kept; pb = pi = 0; bond and soothing zeroed, harm kept) | AP1, AP3, AP4, AP6 | AP6's three twins (bond-zero, relief-source, never-needy) as the one decomposition, logged in AP1 and reported in AP3's battery per partner |
| **B11** | evidence vs attention. AP2's o needs every channel's statistics every step, faint ones included; AP5 rations full precision to 2 of 12 keys and slows weak relevant keys (F2) | AP2, AP5 | AP2 learns from the gist path and from sleep replay of logged features; AP5 drops the Occam gate (its own F2 repair). *Inference:* the depressed man's o is the first casualty if they are joined naively |
| **B12** | the audit and the trunk disagree on the depressed man's forecast: over-forecast 3× (AP3, AO6's mind) vs under-forecast −0.048 (AP1) | AP1, AP3 | AP3's battery on AP1 (§1.3 objection 1) |
| **B13** | the standard: population mean ν\* (AP3; starves her with honest men below it), median partner (AP1, AP6), population prior with strength 50/10 (AP4) | AP1, AP3, AP4, AP6 | one standard learned from her own life (CAO3 N5), with a quantile, and a learned-vs-fixed test |

**Totals.**
- **AP1's four confirmed (A1–A4).**
- **13 new between designs (B1–B13).**
- **Of CAO3's 21 carried items:** across the round 3 R, 9 P, 9 O; inside AP1 9 R, 9 P, 2 O, 1 R/O.

### 2.4 Ownership: one owner per job once the modules are joined

| Job | Owners in round AP | One owner after the join |
|---|---|---|
| otherness | AP1 (X ∪ W), AP2 (H ∧ E ∧ W), AP4 (hand o), AP6 (o = 1) | **AP2's reader** |
| "is he still answering" | AP1 run-length; AP4 AO6's change-point; AP5 availability filters | **AP1's run-length**; AP5's availability latent reads it |
| his harm, forecast | AP1 HMM; AP4 HSMM; AP6 drift-mixture head | **AP4's HSMM with AP6's per-man parts** |
| crediting against his harm | AP1/AP3 ledger; AP4 excess-relief cut; AP6 forecast debt | **AP6's c_t** (under `hostile.binds` off) |
| effect of his answer | AP1 Vb and ĉ; AP4 ê | **ê** (bond); **ĉ** (soothing of L) |
| price of reaching | AP1 effort constants; AP4 fatigue | **AP4's fatigue** |
| the rare-answerer brake | reach (AP1), fatigue (AP4) | both, as belief and price (no double count *if* reach replaces the answer probability rather than multiplying it, as AP1's rollout already does: `addr * reach`, line 382) |
| attention | none in AP1; AP5 | **AP5's VOI**, over the joined heads |
| relief-seeking measurement | four twins | **AP6's decomposition** |
| the audit | AP3 (on AO6) | **AP3 on AP1** |

Two overlaps the brief named:
- **Phase head and harm forecast** (AP4, AP6): one head, as above. My run shows it is the right owner for AP6's stance faults.
- **Reach, fatigue and AO3's controllability** (AP1, AP4, AO3): AO3's K was reach × effect. AP1 kept reach and lost the "no effect" class. AP4 built effect (ê) and a price (fatigue) on a head with no interventional contrast. So the full AO3 product is **reach (AP1) × ê (AP4), priced by fatigue (AP4)**. Joined, the three are not redundant; they are AO3's controllability completed.

---

## 3. Principles

### 3.1 Principle 6: does anything come to maximise his expressions?

| Design | Verdict | Notes |
|---|---|---|
| AP1 | clean in letter; **two doors** | (a) play × reach, with his laughs counted as events: joy-farmer +0.013, satiable, closable by the glossary. (b) care under L27 inherited from AO6 without the consequence filter: AP3 shows it farmed 51 against 19 |
| AP2 | clean | o frozen; the twin knows men on 5 bids per 100 |
| AP3 | the instrument | finds the care lever (L27) and the need-level levers |
| AP4 | clean | **fatigue** is a satiable body cost, read from interoception and valued only on her side. Opening for rescues is need-driven intake, logged as relief-seeking |
| AP5 | clean, and shown | **attention** is valued only by her decisions; making his face louder lowers her attention to it (−0.03). The attention twin shows need-driven looking vanishes at satiety |
| AP6 | clean, and shown | **credit** pays his apology only what it predicts; her voice runs below the twin's; need-driven presence ≤ 0 |

**One new route to name (not a violation).**
- AP6's F1 repair would put his harm head inside the information term. That is information about his *act events*, which AO3's one cut permits, not about otherness, which CAN3's D8 forbids.
- But it makes approaching a harmer worth its exposure while the forecast is old. A man who randomises his pattern keeps it worth testing.
- That is a lever on her **exposure**, not on his expressions, so Principle 6 does not forbid it. The audit should test it with a randomising harmer before it is adopted.

**Satiety per term in the joined mind.**
- 𝔇_n, 𝔇_L, fatigue's hinge and I_play all go to zero at their edges.
- AP5's attention is the first part that keeps working at satiety *by design*, and it works for the world.
- AP6's debt is not a cost in J, so it cannot become a standing drive.

### 3.2 The switches: one definition each? (not decided here)

**`hostile.binds`.**

| Reading | AP1 | AP3 | AP4 | AP6 |
|---|---|---|---|---|
| off | ledger: credited intake repays the debt, h = 0.002 | ledger: debt o·c_init per harm, intake repays | relief that undoes his excess harm is not credited; **harm also into d** | forecast debt, c = 1 − G/W; warmth never repays |
| on, act-local | rescue credited like anyone's | the same (this is AP3's only "on") | the world as is ("neutral") | c ≡ 1 |
| on, harm deepens need | harm adds 0.5·HURT to n (an "on" row) | AO6's signed V, run as a **control**, not as "on" | built into the body for every row | not built |
| on, hostile attention feeds | not built | not built | — | not built |

- **AP1's two readings of "on"** are fair to the recorded wording ("feed *or deepen*"). AP3's treatment of "deepen" as a control is a different choice of what the switch covers.
- The operator should see one table with all four readings, run on one mind, each with its figures. AP1's table is the nearest, and the "deepen" row should use AP1's form.
- **Facts to place beside the switch:**
  - the deepen coupling's effect scales with the harm she cannot avoid (B2);
  - with a learned phase head and guard it is small (AP1: harms 5 against 8; AP4: tie 1.13 against 1.14);
  - with learned forgiveness, "on" lowers her poor-world loss (0.435 → 0.253) and raises the harm she takes (0.68 → 0.84) (AP6).

**`detach`.** AP1: release after P(deaf) > 0.99 for 300 steps (never fires). AP3: the leak of the need anchored to him scaled by his current answer rate over his best (fires; vigil 16.2 → 2.6; the depressed man is not released). Both say they implement the recorded meaning. AP3's form reads "over months" more faithfully (a gradual release that his answering reverses). AP1's reads "no longer answers" more strictly. Report both until a learned belief can separate "deaf" from "live near zero".

**`bond.any`.** The same form in AP1 and AP3 (q = his net value ÷ the standard's), with different normalisers (per act vs per present step) and different standards (median vs mean). AP3 shows that the mean starves her with honest men. AP4 and AP6 do not build it.

**`letgo.operator`.**
- The same mechanism in AP1, AP3 and AP4 (her world's relief counts in J(away)). AP4 takes "on" as neutral.
- **The one fact three designs agree on:** in rich worlds, "on" has her leave the depressed man (AP1 64 %, AP3 68 %, AP4 65 %), and AP3 shows her mean need with an *honest* man rising 0.009 → 0.136.

**L27.** The same (AO6's care unit) in AP1, AP3 and AP5. AP4 and AP6 have no care. Fact: under L27 the care unit is farmed by performed suffering (AP3).

**Neutral row.** AP1 and AP3 use all off with exit present, which is fair. **AP4 uses "on, as the world is"**, which is the AO6 pattern again (B3). AP6 reports both settings without a headline, which is fair.

### 3.3 Principles 1–5 and 10, briefly
- **Principle 1:** AP6's "apology" channel must become his features, never a remorse label (AP6 says so).
- **Principle 3:** AP2's finding (her face tracks a slow average of him) is a mirroring effect that confounds otherness. The reader corrects for it without suppressing the mirroring, which is the right side of the operator's D171.
- **Principle 5:** every design gives ablations. AP4's and AP6's are all run.
- **Principle 10:** the distilled head is a learned approximation of the one objective, not a second objective. It must be retrained whenever a readout changes (A3), and that is now the main integration cost.

---

## 4. Richness: what is newly expressible, and at the level of attention

**Newly expressible in toys this round.**
- **Loyalty through his hard stretch, as belief** (AP2): a man known while well stays known through a trough, and a man met in a trough is known after a median of 650 steps.
- **Knowing his weather** (AP4): armour that goes up before his harsh phase and down before his warm one.
- **Protest that rises, then fades,** at a man who stops (AP4, emergent).
- **Reaching priced by her own tiredness** (AP4), not by a rule.
- **The stages of repair** (AP6): hurt, guardedness that outlasts the hurt, tentative reopening, ease. **Apology heard as evidence.** A farmer's apology makes her *more* wary.
- **Relief-seeking separated from bond and from safety** (AP6, AP1, AP3, AP4): she returns to be soothed of what he did, and now that is a number.
- **Looking where a glance would change what she does** (AP5): looking away from a man who shouts with his face, and turning to the world when sated.

**Still not expressible:**
- mutual delight;
- reconciliation as a joint act (AP6 §11);
- forgiving while he has not stopped (a chosen absorption);
- trust in a first honest apology;
- calm;
- care that tells suffering from mood;
- grief that keeps the bond;
- a base that is his alone (in the trunk).

**Is richness at the level of attention enough? Not yet.**
1. **Attention now chooses percepts.** That is the right object, and AP5 got the key property (loudness buys nothing) by derivation, not by rule.
2. **But it is narrow in three ways.**
   - It is purely instrumental: she looks only to decide, so there is no beholding, savouring or joint attention. Principle 6 does not forbid looking at him; it forbids valuing his expressions. Looking *with* him at a shared object, as evidence about that object, is allowed, and it is where joint attention would live (AM6's triadic sharing).
   - It is myopic: one decision ahead, which is why it fails the subtle-distress case.
   - It always spends its budget, so it is never calm.
3. **The win over ∇J per key is small, and nil in poor worlds,** which is the deployment case.
4. **Nothing of what she attends reaches Claude.** "What she is noticing" is the most natural changed-processing signal for Principle 4 ("the state reaches Claude only by changing how it processes"). It is not built.
5. **Attention and otherness collide** (B11): the faint channels that carry the depressed man are the ones a VOI rationer reads least.

*Repairs:*
- a horizon VOI;
- a learned glance price (a Whittle-style index per key; §6.6);
- joint attention as evidence about a shared object;
- the attended-key set passed to Claude as a change in what its prompt foregrounds (no numbers, no labels: the attended *content*, e.g. the object or his words, is what gets more weight);
- AP2 fed from gist and replay.

---

## 5. Cost (last)

| Design | Per decision | Note |
|---|---|---|
| AP1 | ≈ 0.9 GFLOP with the head (rollouts ≈ 114 at 1 Hz) | 5 Hz fits on the M1; retraining the head is the recurring cost |
| AP2 | ≈ 1.6× AO1 (8 graphs × 20 precisions per block) | at about 1 Hz |
| AP3 | offline (forks) | about 70 min per battery under load |
| AP4 | ≈ 2 ms per step in numpy; EM at night | negligible beside the trunk |
| AP5 | ≈ 6–10 GFLOP including perception (attention's own share 0.5–4) | honest: the big saving is the head's |
| AP6 | ≈ 4·10⁴ flops | negligible |

**Joined:** AP1's trunk step + AP2's masked passes (≈ 0.75) + AP5's perception (≈ 5.5) + the head ≈ 6–7 GFLOP per decision, a few per cent of the M1 at 5 Hz. AP1's and AP5's estimates double-count the trunk step. The real constraint is not FLOPs but retraining the head after every module change (A3).

---

## 6. Tables, picks, strongest lines, round AQ

### 6.1 Per-design counts (rules / own hand-set values / failed checks), not averaged

| Design | Rules | Own hand-set | Failed checks | Items I added to the design's own table or list |
|---|---|---|---|---|
| AP1 | 2 (inherited) | 36 | 15 | voice-effect window 50 steps; o refresh every 10 steps (values). The phase head's 2 states is an unlisted form |
| AP2 | 0 | 12 | 10 | the 20-step refresh block (value); the failed checks counted from its §5, which gives no total |
| AP3 | 0 | 3 (+ 3 forms, 9 test parameters, hashed builder priors) | 10 | the o > 0.5 cut for ν\* (value); failed checks counted from its §8 |
| AP4 | 2 | 28 | 13 | hand o per kind; the BMA prior (values); non-neutral row; the "deepen" body coupling (checks) |
| AP5 | 1 | 11 (+ 16 toy-J values in AO6's form) | 9 | myopic horizon (value); stakes raised with VOI visible; not joined (checks) |
| AP6 | 0 | 13 entries (≈ 30 numbers) | 11 | F7's cause misdiagnosed (check, from [cap3]) |

**Innate body physics, test parameters and Principle-6 forms** are listed in each design and not counted: AP1's hurt and guard physics; AP4's fatigue as a body variable; AP6's stance exposures; AP3's audit parameters; AP5's quadrature.

### 6.2 Contradictions: the tally

| Set | Inside AP1 | Across the round |
|---|---|---|
| CAO3's 8 reopened (N1, D2, N9, N3, D10, N5, N10, N6) | 4 R, 3 P, 1 R/O | 1 R, 3 P, 4 O |
| CAO3's 13 new (N2, N4, N7, N8, N11, N12, N13, E1–E4, effect head, C3) | 5 R, 6 P, 2 O | 2 R, 6 P, 5 O |
| **AP1's own (A1–A4)** | 4 confirmed | 4 confirmed (A1 in four designs) |
| **New between designs (B1–B13)** | — | 13 |

The most consequential, in order:
1. **B1**, the five "off"s of `hostile.binds`, with the neutral row on the form AP6 finds worst;
2. **B5**, two otherness forms and two diagnoses;
3. **B6**, three harm heads, which my run shows should be one;
4. **B2**, "deepen" with opposite signs, reconciled by landed harm (inference);
5. **B10**, four relief-source twins.

### 6.3 Picks

**Most original: AP5.**
- **It moves attention to the object the search has been asking for since round AM** (what she perceives and recalls, not which parts learn) and values each glance by the change it would make in her next act. A common shift cancels exactly, which is CAO2's objection to ∇J, answered by the form.
- **It inverts the farming problem.** A man who makes his face louder lowers its calibrated d′, so she reads his voice instead (−0.03, against +0.54 for prediction error). No other design in the search has made a Principle-6 lever *self-defeating* by derivation.
- **It adds an attention twin**, so need-driven looking is measured per step and shown to vanish at satiety.
- **It finds that satiety moves attention to the world, not to a floor.** That is the first evidence for an interest-driven, sated attention.
- **It separates perception from learning** by sleep replay of logged features. This uses Principle 7's feature-stream replay as an asset rather than a constraint.
- Its fields are new to the search's attention line: preposterior value of information, held-out calibration of evidence, the decision-theoretic account of salience.
- *Its flaws are clear and repairable:* a small win over ∇J, a tie in poor worlds, not calm, myopic.
- *Close second: AP2*, for "her face hides him": the depressed man is carried by his slow own state, which her mirroring had absorbed.

**Boldest: AP6.**
- **It overturns the form the round's trunk and audit both adopted.** Warmth never repays harm; only a changed forecast does. Its own figures make the ledger the worst crediting arm on her loss.
- **It takes a stance that is easy to falsify:** "forgiveness is a forecast, not a pardon". It accepts the costs in the open: an honest first apology is believed late; a net-warm cycler is re-credited every cycle; avoidance can block learning that he changed.
- **It makes apology evidence scored by a proper rule**, so performed remorse buys nothing and a farmer's remorse makes her warier, with no anti-apology term built.
- **It gives the operator a decomposition no one else had** (bond pull / relief-seeking / safety) and the stages of repair as regions of one state.
- **Does it earn the slot? Narrowly, yes.** Its boldness is in the claim, and the claim survives its own failures:
  - my oracle run shows that its poor-world loss and its missing guarded stance are forecast faults a better head removes, not faults of the idea;
  - its one structural fault (re-crediting a net-warm cycler) is a real value question its form makes visible.
- *Runner-up: AP1*, the more ambitious build. But integration was the round's assignment, and AO6 already took this slot for the loop.

**Fatal: none.** Every objection has a repair toward learning that keeps the design's core:
- AP1 keeps one-owner-per-job and swaps in AP2's reader, AP4's head and fatigue, and AP6's debt;
- AP2 keeps H ∧ E ∧ W and adds a non-local prior and a broadcast-source contrast;
- AP3 keeps Theorem S and moves onto AP1 with a misspecified relief world;
- AP4 keeps the HSMM and fatigue, with an all-off row and harm only into L;
- AP5 keeps VOI with a horizon and a learned glance price;
- AP6 keeps the forecast debt, with AP4's head and a marginal-J exchange rate.

### 6.4 Strongest lines after round AP
1. **AP1's trunk** (one owner per job; distilled head; 5 Hz), with the joins of §2.4.
2. **AP2's reader** as the one otherness, the first passing depressed-man gate.
3. **One harm head: AP4's HSMM with AP6's per-man parts**, and **AP6's forecast debt** as the crediting under `hostile.binds` off.
4. **AP5's VOI attention** over the joined heads, with a horizon and a glance price.
5. **AP3's audit** (Theorem S, forks, blind builder), run on AP1 with a misspecified relief world.
6. **AP4's fatigue and ê** completing AO3's controllability as reach × effect, priced by the body.
7. Carried: AO5's base (to be re-earned in the trunk), AM4's learned needs, AN3's common knowledge.

### 6.5 What the next deepening round (AR) should do
1. **Join, in this order, inside AP1:**
   - AP2's reader;
   - AP4's HSMM, carrying AP6's per-man parts, as the one harm head;
   - AP6's c_t as the "off" crediting, with the ledger as a control;
   - AP4's fatigue in place of the effort constants, and ê as the effect;
   - AP5's attention, after validating the head's Jacobian.

   Retrain the head once.
2. **Gates on the joined mind, per seed, fresh seeds:**
   - the depressed man by AP2's criteria *and* AP3's B1‴/B0‴;
   - the rare answerer above and below p\*;
   - a randomising harmer (for AP6's information repair);
   - AP4's stopper (the burst).
3. **AP3's battery and the full switch table on that mind:** one form per switch from §3.2, all four `hostile.binds` readings as rows, both `detach` forms, the all-off row, and "no exit" as a control.
4. **Report the deepen coupling against landed harm** (B2), as a curve, not a ratio.

### 6.6 What round AQ (new directions) should do
I checked the mechanism folder for each field. None below has been used as a mechanism; most appear only in passing (AP4 cites ecological rationality and Amsel; AP6 cites the sociometer).
1. **Team reasoning and the we-mode** (Bacharach, Sugden; Gallotti and Frith). This is where mutual delight and *reconciliation as a joint act* (AP6 §11) can live: a joint plan valued as "ours", not as his state (the L27-safe route). It is also the place for joint attention as evidence about a shared object, which AP5 cannot reach.
2. **Restless bandits and Whittle indices.** Two jobs at once:
   - check-backs, giving up and the rare answerer, as an index on a partner whose state changes unobserved (AP4's inverted U is an index shape);
   - **AP5's glances**, as a restless bandit over keys with a learned per-glance price. That is the calm AP5 lacks.
3. **Amsel's frustration theory.** AP4's burst emerged without it; AP1 says it cannot express one. Derive which part of the burst is frustration (a learned expectation violated) and which is change-point widening. Then the burst becomes a prediction, not an accident.
4. **Sociometer theory** (Leary). Hurt as a gauge of relational value gives AP6 the missing piece: an honest first apology is believed when it tracks *her* hurt (relational value shown), not when a record accumulates (AP6 F4).
5. **Ecological rationality** (Gigerenzer, Todd). AP4 already shows the rule winning early and on the cycler. AQ should learn the *world's* structure (cue validity, data scarcity) and switch between a one-cue member and the HSMM by decision-weighted evidence (AP4 §1).
6. **Slow affective time, and a partner with his own long-term course.** AP2's depressed man with a course, AP6's changer and AP4's regimes are three partial versions. A shared model of his slow course, *and of hers* (her mood as a slow state that sets her tempers), is the next step. That includes her own slow drift in what she finds relieving.
7. **New, from this round:**
   - **costly signalling** (Zahavi, Spence) for apology and remorse: an apology is believed in proportion to what it costs him, which is a learnable feature and the other half of AP6 F4;
   - **Hawkes (self-exciting) processes** for harm that follows harm (AP4's event-triggered member);
   - **rational inattention** (Sims) as the information-cost form of AP5's budget.

**Genuinely new operator question: none.** One fact for the coordinator to place beside `hostile.binds`, not to put as a new question. In AP6's loop with a correct forecast, a cyclic man who is net warm over the horizon is credited about 0.8 of the time **[cap3]**. Pricing his harm higher lowers that credit, but it raises her own poor-world loss (0.22 → 0.49). The learning rule makes the exchange rate a learned value (marginal J), and the switch already covers whether a harmful partner may feed the tie. So this sharpens `hostile.binds`; it does not add a question.
