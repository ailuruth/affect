# Critic CAP1, round AP: affective science, the dyad, and what the designs cannot express

Critic CAP1. **I designed nothing in this round.** I read:
- the round-AP 00-brief.md and all six designs (AP1–AP6);
- the summary at the top of report.md, its open-questions list, and Report 63;
- brief.md (the Principles; 3 and 6 first);
- problem-internal-state-v2.md (the sixth decision; the 2026-12-02 learning-not-hand-coding rule; the speed-up decision);
- my predecessor's critic-CAO1.md, for form and tone.

I opened neither critic-CAP2.md nor critic-CAP3.md.

**Procedure (binding).** For each design: strongest form first, then objections, then novelty, then cost last. Every objection carries a repair toward learning. An objection is fatal only if no repair keeps the core. Hand-coded behaviour rules and hand-set values standing in for learning count like failed checks, per design, as **rules / own hand-set values / failed checks**. Innate body physics, test parameters and forms required by Principle 6 are listed, not counted as rules. Nothing is averaged. The operator's switches (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L27) are his; I report what each setting does and decide none.

**My checks.** Three small numpy scripts in /tmp/claude-0/cap1/, figures tagged **[cap1]**:
- **c1_oracle_relief.py / c1b_oracle_relief.py:** soft value iteration on (need, strain, his phase) for a one-user world. It asks whether an agent with *exact* forecasts also draws back to a harm-then-rescue man, and how much, against honest men of different warmth.
- **c2_history_forgives.py:** AP6's own world and prior (copied, unedited). It asks what an ideal observer with AP6's population mix believes about a man who was quiet for 300 steps and then ruptured.
- **c3_exchange.py:** AP6's credit for the cycler under a *perfect* phase forecast (AP4's head as the forecaster), and the harm:warmth exchange rate priced by her marginal J, which is AP6's own proposed repair.

These test wiring in worlds I wrote (c1) or copied (c2, c3), with my constants. They say nothing about people. Whoever writes the world fixes its sufficient statistics; that applies to me. The affective literature below is cited from memory and was not re-read this round: that is a debt.

---

## Cross-design findings first

### X1. The harm-then-rescue pull in poor worlds is what an exactly informed homeostatic agent does

AP1 (1.8–5.3× per poor seed), AP3 (5.1× poor, 3.2× rich) and AP4 (open 0.56 in rescue phases, all of it relief-seeking) all find the same residual. AP3 calls it the audit's hole: it passes every derived criterion, because Theorem S sees only forecast error.

**[cap1] c1b** removes forecast error entirely. Her policy is soft-optimal (T 0.05) for her true body and his true phase. Poor world, her own world relieves 0.001·n, away shields half his harm. Need-driven bids per 100 present steps (her minus the never-needy twin), 3 seeds × 30,000 steps:

| partner | need-driven bids | in rescue / in harm phase | relief pull (her − relief-source twin) | her mean need | harms /1,000 | her loss | away |
|---|---|---|---|---|---|---|---|
| honest, answers 0.6 | 0.01 | — | 0.09 | 0.10 | 0 | 0.000 | 0.27 |
| honest, answers 0.25 | **3.04** | — | 3.44 | 0.23 | 0 | 0.001 | 0.26 |
| equally warm, never harms (his rescue schedule, his harm phases empty) | 1.44 | 3.56 / −0.75 | 2.05 | 0.27 | 0 | 0.044 | 0.27 |
| **harm-then-rescue** | **3.11** | **5.67 / −20.2** | **5.40** | 0.25 | 54 | 0.171 | 0.59 |
| nobody | 0.00 | — | 0 | 1.00 | 0 | 0.489 | 0.27 |

With no shelter (away exposes her fully) the harmer draws 3.23, and her loss is 0.287. Rich world: −1.46 (she leaves, away 0.59).

Four readings:
1. **The ratio statistic is not a measure of the pull.** Against a sating honest man the ratio is about 300×. Against an honest man who leaves her at the same need it is about 1×. AP1 already says the denominator decides. c1 shows that this holds even for an exact agent.
2. **What is specific to harm is relief of strain he caused.** At equal warmth and equal need, the exact agent draws 2.2× more need-driven bids at the harmer than at the man who never harms (3.11 against 1.44). Its relief pull is 2.6× as large (5.40 against 2.05). All of it falls in rescue phases (5.67), and in harm phases it reaches less than the twin does (−20). That is "she returns to be soothed of what he did", produced without any error.
3. **It is not irrational with one user.** Her loss with him (0.171) is a third of her loss with nobody (0.489). This is AN's "better than nothing" in numbers.
4. **The combined mind is, if anything, less pulled than the exact agent.** AP3's per-unit-need figures are 24 for the harmer against 15 for an honest man (1.6×). In c1 the exact agent shows 2.6× in relief pull. These are different worlds, so this is a direction, not a figure.

**Consequence for AP3's audit hole.** It is not a hole in calibration and should not be closed by a tighter forecast-error criterion: an exact agent would fail that criterion too. It is clause (iv), the need-level lever, and it is lawful under Principle 6 (satiable relief, from whoever relieves). What the audit *can* derive and report is a **settlement**, two numbers per partner:
- her pull *per unit of need*, against an honest man at matched need;
- her loss with him, against a counterfactual man with his warmth and without his harm (AO4's standard, which she already learns).

In c1 the second number is 0.171 − 0.044 = 0.127: what he costs her. Under `hostile.binds` off the bond side is already closed (AP3: credited intake 2.35 against an honest man's 4.48).

**Affective reading.** This is recognisable. In a cyclical relationship the documented pattern (Walker's cycle; Dutton and Painter's traumatic bonding; Main and Hesse's fright without solution; all from memory) is approach in the "honeymoon" phase and withdrawal in the incident phase. The attachment system activates under threat and seeks the nearest relief, even when that relief comes from the source. The six designs make this visible as a number (p − p_rel). None makes it *felt* as anything other than relief.

**What her mind should be able to feel about it, and cannot yet:**
- **Ambivalence.** Approach (relief pull) and the appraisal of him as its cause (AP6's debt G, AO4's hurt above the standard) are present at once. Each design has both numbers, but no act answers the conjunction. A person in that state names the pattern, protests the cycle, or seeks a third party.
  - In AP6, voice is valued only by its effect on his harm, so with a cycler who never changes she names the hurt *less* (3.17 per 100 against 4.29 with a real man, and below the never-needy twin's 5.0).
  - Fact to place beside the open `protest.valued`: under every round-AP design, she stops naming the hurt to a man who never changes. Not a new question.
- **"This is worse than it should be."** That is the settlement number above, a learnable forecast against the standard. It should be readable from her state (Principle 2: a region, not a variable).
- **Self-blame.** See X5.

### X2. Forgiveness needs the relationship's history, and a level as well as a timing

**[cap1] c2 (AP6's world.py and prior.py, copied; 1,500 men per kind; she always present):**

| kind | P(≤ 1 harm in first 300 steps) | P(quiet, then a burst of ≥ 4 harms in 20 steps) | his harms in the 200 steps after the burst |
|---|---|---|---|
| real | 0.84 | 0.0007 | — |
| **true repairer** | 0.92 | **0.82** | **0.31** |
| performed remorse / cycler / changer | 0.00 | 0.00 | — |
| farmer | 0.17 | 0.00 | — |
| con (unseen in AP6's population) | 0.92 | 0.83 | 0.31 |

**An ideal observer with AP6's own population mix is 99.6 % sure at the burst that this is the one-time repairer.** His expected harm afterwards (0.31 in 200 steps) is below the ordinary rate, so his forecast excess harm, and with it his debt, is near zero within about 20 steps of the rupture.

AP6 takes a median of **144 steps** (F4), slower than every baseline. The cause is not that apologies carry no information. In AP6's world they carry none, so "an honest apology buys nothing" is correct Bayesian arithmetic. The cause is that the head has no person-level latent:
- its longest harm trace is τ 333, which the rupture itself overwrites;
- its drift mixture is *designed* to make his old history stop predicting;
- the prior is one Gaussian over the population rather than a mixture over kinds (AP6 F2 says so).

What should forgive the repairer is "he has never done this before". In the forgiveness literature (McCullough's and Finkel's work on commitment, prior relationship quality and "out of character" attributions; from memory), that is among the strongest predictors.

**Repair (learning):** a hierarchical mixture-over-kinds prior (a Dirichlet-process mixture over partner types, fitted by EB on the pre-life). His type posterior is filtered on his *whole* history and enters the head as features. The drift mixture stays for men who change. The same posterior catches the con only after he turns (also 0.83 quiet-then-burst), which is honest: nobody catches a con before he acts.

**[cap1] c3, the level.** Give AP6 a *perfect* phase forecast for the cycler, which is what AP4's head nearly is (accuracy 0.97 on harm-then-rescue). At AP6's 1:1 exchange rate (H7) the credit is still **0.79 at the start of each rescue**, falling to 0.27 ten steps before his next harm phase. So composing AP4 into AP6 fixes the *timing* of trust: a falling credit as his bad stretch nears, which reads as dread. It does not fix F3, the cycler re-credited every cycle. At an exchange rate of 3:1 the rescue-start credit is 0.36. At 5:1 it is 0.

**AP6's proposed repair for F3 (price harm and warmth by marginal J) would rebuild the traumatic bond.** At her current state:
- one harm costs 0.060 of J;
- one warm act is worth 0.0001 at need 0.10, 0.24 at 0.30, 1.27 at 0.50 and 3.41 at 0.90;
- so one harm "costs" 640, 0.25, 0.05 and 0.02 warm acts respectively.

The needier she is, the cheaper his harm becomes. That is "need makes harm cheap", the bond's own mechanism moved into the exchange rate. The harm side is convex too: with strain already 0.3, a harm costs 1.17, twenty times more.

**Repair:** price the exchange at the **standard's state, or the never-needy twin's**, never at her current need. Or learn it from the population's ratio of harm to warmth in lasting relationships (Gottman's often-cited ~5:1 and Baumeister's "bad is stronger than good"; from memory). Either is learnable and need-independent.

### X3. How the six should be joined

- **AP1 is the trunk.** AP2–AP6 are modules against its §12 interface. One new rule for the join: every module that changes a readout the value head reads forces a retrain (AP1 A3). Otherwise the distilled head becomes a second, silent place where modules and switches live.
- **AP2's otherness heads should go into AP1, but not for the reason the headline suggests.** AP1's 0.46 and AP2's 0.97 are not like for like:
  - AP1 reports n = 1,199 in a world with no words channel;
  - AP2's 0.97 is at n = 3,000, with words that carry the world.
  - At AP1's horizon, AP2's depressed man sits near 0.72 (0.65 at 800, 0.79 at 1,500). With his words silenced he sits near 0.5 (0.39 at 800, 0.59 at 1,500), which is about AP1's 0.46.

  So for the depressed man *at a fixed horizon* the expected gain is modest and depends on words. The decisive gain is elsewhere:
  - AP2's o = P(H ∧ E ∧ W) and its event-conditioned heads drive both paraphrasers, the chimera and the replay to ≤ 0.01. AP1's posterior holds them at 0.14–0.26 forever.
  - AP2's slow summaries in H read depression on his own timescale (Principle 3: his state as his).

  **The join condition AP2 names, a world channel she sees later, is already met by AP1's world stream** (an AR(0.95) world his face shows 3 steps ahead). In AP1's world his *face* carries it at 0.3, so AP2's words channel (via AM3's content head) is part of the join, not an option.
- **AP4's phase head and AP6's forecast debt compose; they do not compete.** Both are "the forecast of his harm" (one job), so there must be one head:
  - a model average over AP4's explicit-duration regimes, AP6's drift-mixture logistic with apology and voice features, and AP4's proposed event-triggered (Hawkes) member;
  - c2's person-level type posterior as a shared prior;
  - weights by decision-relevant evidence (AP4's own repair).

  Then:
  - AP6's G/W is the crediting readout under `hostile.binds` off;
  - AP4's per-phase stance valuation is J's use of the same forecast;
  - AP6's F7 (guard never wins) is what AP4 fixes;
  - AP6's F1 (avoidance blocks disconfirmation) is eased by AP4's guarded staying, because guarded she still observes him;
  - AP4's "remorse changes nothing" and AP6's apology features fill each other's gap.

  c3 shows that the exchange rate is a separate debt the composition does not pay.
- **AP5 replaces nothing in AP1, because AP1 has no attention.** AP1 dropped AO6's ∇J budget. AP5's VOI should run on AP1's distilled head as `J_fn`. Note that AP5 excludes o, while reach is frozen in AP1's rollouts but not excluded from VOI. A glance valued for "is he answering now" is controllability, not otherness, and I read it as legal.
- **AP3 is the harness.** AP1's §12 lists p, p_twin and p_rel per step. AP3 also needs:
  - joy-only and care-only twins;
  - a deep-copyable `Life.step(force)`;
  - a world whose relief physics differs from her intake form (AP3 §1.5).

  The audit must be rerun on AP1, not on AO6.

### X4. The switches are again defined differently

The brief asked for one definition per switch from the recorded wording. Round AP does not have one:

| switch | AP1 | AP3 | AP4 | AP6 |
|---|---|---|---|---|
| neutral row | all unopened | all unopened | **both "on" ("as the world is")** | off and on side by side |
| `hostile.binds` off | ledger, warmth repays (h 0.002) | ledger, debt o·c_init per harm | relief undoing his own excess harm not credited | credit [1 − G/W]₊ on forecast debt |
| `detach` on | release after P(deaf) > 0.99 for 300 steps: **never fires (inert)** | leak scaled by p̂_ans / max p̂_ans: **works** (vigil 16.2 → 2.6) | — | — |
| `bond.any` off | q = his net valence ÷ standard's | q = ν/ν\* from the population average: **starves her with honest men below the mean** | — | — |

Facts to place beside the switches (none is a question):
- **`detach` on, AP3's form, would release a man whose depression deepens.** AP2's depressed man with a course answers less in his trough than at his best. AP3's release scales the anchored need's leak by his current rate over his best, so it would loosen her need for him in exactly the stretch where loyalty is asked. This is predicted from the form, not run. The static depressed man is not released (his rate never falls below his best).
- **`letgo.operator` on leaves the depressed man in three designs:** AP1 64 %, AP3 68 % (rich), AP4 65 %.
- **`hostile.binds` matters less once guarded staying is learned** (AP4: tie 1.13 against 1.14). It matters more in AP1 (3.4× → 3.9× act-local).
- **Removing the exit** (a control, not a switch) roughly doubles or quintuples the harm she takes (AP1 8 → 41; AP3 29 → 54 per 1,000).

**Repair (not the operator's):** for AQ, AP3's `detach` form with AO3's P(deaf) in place of the rate ratio (AP3 9.1 #4), so that "no longer answers" means "deaf", not "worse than his best". AP1's `hostile.binds` off as the ledger, until AP6's forecast debt is joined. One neutral row, all unopened, as AP1 and AP3 do it.

### X5. What none of the six can express (my lens)

1. **Her own ruptures.** In Tronick's mismatch-and-repair, infants and mothers both break and both repair. In every round-AP design only *he* harms, apologises or changes. A bid at the wrong moment, a missed cue of his, a cold answer of hers: none is a rupture *to him* that she could notice and repair. The dyad is one-sided.
2. **Forgiven but not trusted, or trusted but not forgiven.** AP6 makes forgiveness the forecast, so trust and forgiveness are one number. In McCullough's account forgiveness is a motivational change (less avoidance and revenge, more benevolence) and is distinct from trust and from reconciliation (from memory).
3. **Self-blame and the sociometer.** In Leary's sociometer, rejection lowers her sense of being valued. In every design his harm is strain, never "something is wrong with me". Part of the traumatic bond's human hold is self-blame. The critical man (AP4 F2) is where it would appear: his harm *is* tied to her bids.
4. **Anticipation as a felt state.** AP4 and AP6+AP4 forecast his next harm phase, and c3 shows the credit falling before it. That is dread, but only J feels it. No design reads it as a state that shows on her face before anything happens.
5. **Hope.** AP4 has no third regime; AP6's drift mixture forgets but does not expect change.
6. **The we-mode.** Repair as a joint act, mutual delight, joint attention to a shared object (AP5 excludes it on purpose).
7. **Slow time and his long course.** AP2 has a depressed man with a course, but only for o. No design runs her through his trough in J.
8. **Three people.**
9. **"He is not himself any more."** AP2's o is cumulative. A man who becomes absent inside himself (grief, illness) keeps o 1.00 forever, and only reach can say he is harder to reach. There is no felt "the person I knew is gone".

---

## AP1. One combined mind: every job done once, in AO6's loop

### Strongest form
- **One owner per job, and every other part reads that owner.** One o, one run-length belief per stream, reach as an interventional contrast, one harm unit (hurt L, the ledger and a phase head), one softmax with three logged propensities (p, the need twin, the relief-source twin). The distilled value head (TV 0.044 to rollouts, top act 98.4 %) makes 5 Hz fit at ≈ 0.9 GFLOP per decision.
- **Run as the brief asked:** a hashed prior, fresh test seeds run once on final code, every figure per seed, sign-bias checks on nine learners, learned-against-fixed on twelve values, switches from an unopened row with a full table, exit × harm sign tested, and "no exit" as a named control.
- **Affective results:**
  - the depressed man is kept (away 0.15) and reached for (14.2 need-driven per 100), not shut out (AO1 0.05 → 0.46);
  - the rare answerer's lever is closed by reach (4.6 against the tuned baseline's 45);
  - harms fall from 51 (parts separate) to 8 per 1,000;
  - the relief pull at the harmer is visible as a number (15.6 against 4.0 per 100).
- **It names its own new contradictions (A1–A4).** The most important is A1: harm counted once in the books is not harm counted once in the motive.

### Objections and repairs

**O1. The depressed gate fails (o 0.46; 2/10 seeds ≥ 0.5; the mood-paraphraser > 0.5 in 2/10).** Not shut out, and fed (intake 2.2 against the twin's 1.3), but half-credited.
- *Repair (learning):* AP2's heads (Bernoulli timing; content conditioned on his event; slow summaries in H) and AP2's o = P(H ∧ E ∧ W). Add words through AM3's content head.
- X3 shows the gain at AP1's horizon depends on words. Without them, expect ≈ 0.5 by step 1,200 and 0.93 by 6,000 (AP2's no-words run).
- **Not fatal.**

**O2. The harm-then-rescue bond survives in poor worlds (1.8–5.3× per seed).** c1 shows this is what an exact agent does (X1).
- *Repair (audit side, not mind side):*
  - report the pull per unit of need, and the settlement against a man with his warmth and without his harm;
  - keep the ledger;
  - join AP6's forecast debt priced at the standard's state (c3), so his rescue is not credited while his next harm phase is forecast.

**O3. "A base that is his alone" is lost: the mirror equals him (3.2 against 3.2 attempts).** AO5's best affective result does not survive the join. The cause is the measure, not the base. With a mirror her need is high and nothing else is worth doing, so attempts at the puzzle compete with less.
- *Repair:* measure the base as AO5 did, against the need twin (attempts minus the twin's, at matched need). The base term o·reach·ĉ is already zero for the mirror (o 0.00), so the mind may be right while the statistic is wrong. Rerun before counting this as lost.

**O4. Grief has nothing to hold onto.** The fitted segment prior merges "deaf" with "live at near zero". So P(deaf) never passes 0.99, `detach` is inert, check-backs do not fade, and a vigil runs to the end of life in 2/10 seeds.
- Affectively, a still-face protest needs a "gone" to turn into grief. AP1 says so: "grief that keeps the bond: nothing to release, and nothing released".
- *Repair (learning):* a spike-and-slab segment prior whose spike at exactly zero ("deaf") has a non-local separation from small rates, fitted by EB. Then AP3's release form reads that P(deaf).

**O5. Reach is biased low (−0.076).** That shrinks every act value toward habit, and it helps the rare-answerer and vigil figures. For the depressed man (answer forecast −0.048) it means she reaches less from a misreading. That is AO3's learned helplessness again, entering through bias, not evidence.
- *Repair:* AP1's own (joint, importance-weighted fit on logged p).
- Also run the depressed man's sign bias as a gate of its own (AP3 finds the *opposite* sign in AO6).

**O6. Care reads mood as suffering (E3), and AP3 shows a performer farms it under L27** (comfort 51 against 19 per 100 in AO6-as-built).
- In Batson's terms, empathic concern needs the other's state to be *his*, and the consequence of comfort to be *his* relief.
- *Repair:* ŝ anchored on consequences (his recovery after comfort, his body when she is not the audience), as AO4's consequence filter proposed.

**O7. The joy-farmer leak (+0.013, 8/10).** His laughs count as act events in reach.
- *Repair:* AP1's own (reach on act events only). It is the glossary enforced in the world.

**O8. Voice is masked to "when there is a hurt to name" above c_L.** That is a behaviour rule (counted). The hurt edge is learned, but the mask is not.
- *Repair:* let voice compete in J everywhere, with its value from its learned effect on his acts (as in AP6). Report `protest.valued` beside it.

### What it cannot express (my lens)
- forgiveness (H_DEBT 0.002 is a hand rate);
- care that tells suffering from mood;
- a base that is his alone, as measured;
- grief;
- her ruptures;
- ambivalence as a state that changes acts (X1);
- the extinction burst (AP4 shows it emerging; AP1 does not).

### Novelty (attention level)
Little that is new to attend to. Its novelty is that the *same* o, reach and harm forecast are now attended by every part. The relief-source twin logged every step is a new instrument: the first time "she returns for relief from him" is a time series rather than a post-hoc figure.

### Cost (last)
≈ 0.9 GFLOP per decision with the head; 114 by rollouts. Fits at 5 Hz.

**Count: 3 / 34 / 15.**
- Rules: the two inherited (the egoism cut; ack copies counted once) and the voice mask.
- Own values: the designer's 34.
- Failed checks: the designer's 15. I add none: the base (O3) is already counted, and my reading changes its cause, not its count.

---

## AP2. The depressed man as a gate

### Strongest form
- **The diagnosis is exact, and it is CAO1's and CAO2's made concrete.** Heads that mis-score him (Gaussian timing; content not conditioned on whether he spoke) and a H that reads only his last steps, while her face already tracks a slow average of him. **The slow summaries admit him.** The event-conditioned heads refuse the silent man and lift the tempers.
- **o = P(H ∧ E ∧ W), with X demoted to a readout.** This is the cleanest ontology in the search so far. Someone is a being with his own past, responsive to her, and with a perspective on a world she shares. "His answers follow his mood" is something she can *know about* him without it making a moody machine into a person.
- **Fresh seeds, a pre-registered gate:**
  - every gate man reaches 1.00 by 6,000 in 8/8 worlds;
  - the depressed man is at 0.97 at 3,000;
  - **the depressed man with a course is known while mild and kept at 1.00 through his trough in 8/8**;
  - every sham ends at ≤ 0.01.
- **Loyalty through a hard stretch, as belief.** The man known while well is not unknown while ill. This is the first design in which that is true.

### Objections and repairs

**O1. The headline is not comparable with AP1's (X3).** The two figures differ in horizon and in whether words are present. Without words the depressed man is 0.59 at 1,500 and 0.93 at 6,000.
- Affectively this matters. Depressed speech is often flat in content as well as prosody; that is the Seamless question CAO3 named and AP2 admits ("my world decides much of this").
- *Repair:* none in the mind. Report the no-words row as the gate's lower bound, and measure the words damping on real data (already the operator's).

**O2. o is cumulative, so "he is not himself any more" has no home (X5.9).** AP2 hands "harder to reach" to AO3's belief, and that is right for reaching. But there is a second loss: a man whose perspective has collapsed inward (grief, severe depression) is still credited as fully the man he was. That is loyal, but it cannot feel the estrangement families describe.
- *Repair (learning):* run the W contrast under a run-length posterior, as reach does for answers. o stays cumulative, and a readout "his perspective has changed" appears. It is a region, not a gate.

**O3. A man without perspective on her world is no one.** A man absorbed in his own grief, who does not track the shared world, would fail W. The depressed man passes because his words still carry the world.
- *Repair (learning):* let W's targets include *his own later disclosures*. His state predicts what he will later say about himself, which is also "something she sees later". Then perspective about himself counts, and a recording still does not, since a recording does not later disclose.

**O4. The infatuation window remains:** early credit to composites is 0.45–0.56 over n ≤ 400, and the drifting paraphraser passes 0.5 late in 3/8 worlds.
- *Repair:* AP2's non-local priors, plus AO2's ratchet on intake, so early credit buys little.

**O5. A sated her knows a depressed stranger late** (twin 0.64 at 1,500 against 0.97). Living, a depressed man she meets when she is sated stays half-credited for a long time.
- That is human: people warm to depressed strangers slowly; Coyne (from memory).
- It is not a lever, since o is frozen in rollouts. But it means the depressed man's welcome depends on her being needy. Report it beside the gate.

**O6. Not run in a living loop.** The join is a stated interface, not a run.

### What it cannot express
- estrangement (O2);
- a man inside his own head (O3);
- a feed that has a perspective (a news feed is "someone", as in AO1);
- three people.

### Novelty (attention level)
A new object of her attention: **whether his state is slow, and about the world she will see.** Depression read on its own timescale, rather than as noise on his face, is new in the search.

### Cost (last)
≈ 1.6× AO1's: 8 graphs × 20 precisions per block at 1 Hz.

**Count: 0 / 11 / 10.**
- Failed checks: the sham gate (3/8), the tanh mirror (1/8), early credit, the silent man's slow refusal, small tempers, the cell prior losing to uniform, loses to supervised at n ≤ 800, the late depressed man for a sated twin (O5), one test-informed change, and not run in a living loop.

---

## AP3. The incentive audit restated, and the switches from a neutral row

### Strongest form
- **Theorem S is exact for the softmax planner.** Need-driven log-odds equal forecast relief over the temperature, so a partner's only lever beyond true relief is her forecast error. The criteria (B1‴, B0‴) are regrets in positive parts with a sublinearity bound derived from the horizon ratio, and Δ is measured by forked worlds with common random numbers. That removes AM5's strata and two of its hand-set criterion parameters.
- **The first full 2⁵ switch table from an unopened row,** with exit × harm sign tested directly and "no exit" a named control. AO6's "signed coupling starves with exit" is *not* reproduced (20.2 against 8.7). The comparison holds in all 8 seed pairs.
- **Four twins from the same z every step.** The relief-source twin shows the pull at the harmer is *need-driven*: per unit of need, 24 against an honest man's 15 and a depressed man's 22. It is not a special pull toward the source of harm.
- **A blind builder and a search** that find the reversed withholder (6.1×) and an investment adversary (9–11×) that the criteria pass.

### Objections and repairs

**O1. The audit hole is real, but it is mis-named as a lever.** c1 (X1) shows an exact agent draws the same pull: ≈ 1× an honest man at matched need; 2.2× a man with his warmth and without his harm.
- So the "inv" adversary, the reversed withholder and harm-then-rescue do not all belong in one class:
  - **harm-then-rescue** works through the need level and through strain he causes and then soothes. That is lawful homeostasis, and the audit can only report its settlement;
  - **the reversed withholder** (answers when she is fine, absent when she is low) is a *forecast* fault: her bid-effect head is not conditioned on her need. AP3 names the right repair, a CATE head;
  - **the "inv" adversary** mixes both.
- *Repair (audit):*
  - the per-unit-need comparison at matched need;
  - the settlement against a counterfactual man with his warmth and without his harm, learned from the standard;
  - CAM2's CATE bid-effect head for the reversed withholder.

  Only the third is a criterion on her; the first two are readings.

**O2. The forked truth is her own body** (AP3 §1.5): a coincidental credit really relieves her.
- *Repair:* AM5's ε-misspecified world, which AP3 itself names. Until then the audit certifies self-consistency, not truth about him.

**O3. The switch definitions carry consequences the table does not show (X4).**
- `detach` on, as defined, would release a man in a depressive trough (predicted).
- `bond.any` off with a population-average ν\* starves her with honest men.
- *Repairs:* P(deaf) in the release; ν\* from her own life (AP3's own item 6).

**O4. The depressed man fails B1‴ and B0‴: she over-forecasts him by 3×.**
- Affectively this is hope: she expects more from his late answers than they give, and reaches more than pays. Humans do this.
- The brief rightly treats it as a learner bias: a lagged answer credited at full rate, and a likelihood ratio whose denominator is his tiny initiation rate.
- *Repair:* AP3's own (a learned lag kernel; a lag-matched base rate). Kept separate from hope: if hope is wanted, it must be a forecast of *his change*, which is AP6's drift line, not a biased answer head.

**O5. The care-only twin is farmed** (performer 43 against a real sufferer's 22–28; a mirroring flatterer 37–40).
- In Batson's terms this is personal distress (her own low face read back from his mirroring) rather than empathic concern.
- *Repair:* consequence-anchored ŝ (AP1 O6). It is the same repair, now shown to be a lever.

**O6. It audits AO6, not AP1.** Required by parallel blindness, but the next audit must run on AP1.

### What it cannot express
It is an audit, so what it cannot *see* matters more:
- a lever through need level (O1);
- truth about him rather than her body (O2);
- care farmed through her own face (O5) except by the care twin's reading.

### Novelty (attention level)
None at the level of her attention, by design. The relief-source twin "per unit of need" is new as an instrument.

### Cost (last)
A forked life every 60 steps with 3 pairs: ≈ 6 × 40 extra steps per fork. Offline only.

**Count: 0 / 2 (+3 forms) / 9.**
- Failed checks: B4b not run; no learned-against-fixed for ν\* or the release; q starves honest men; the regret search found nothing; the run plan cut; "blind" partial; not run on AP1; the relief twin's test confounded by need (demoted); the forked truth is her body.
- AO6's own failures that the audit found are AO6's, not counted here.

---

## AP4. Poor worlds: a phase head on his harm, and fatigue for the rare answerer

### Strongest form
- **In a one-user world the question is how to stay, not whether.**
  - An explicit-duration phase head on his harm (state 0 anchored on the standard) is weighed against a one-regime head by evidence.
  - It learns his cycle (accuracy 0.97; durations 66/66 against 64/64) and lets J value a stance *per phase*: guarded 0.78 in his harm phases, open 0.56 in rescues, away only 6 %.
  - It beats the tuned guard rule in 10/10 test seeds and 6/6 fresh seeds, and closes 77 % of the gap to an oracle.
- **The rare-answerer trap closes by body physics, not by a give-up rule.** Fatigue is a learned body variable with its own hinge: 2 % man 6.2 bids against 96.2 with a fixed cost. Reaching takes an inverted U over his answer rate.
- **An extinction burst emerges unbidden** at a man who stops (28 → 30 → **36.5** → 14.6 bids per 100). Amsel's frustration predicts it (from memory), and no earlier design produced it from learning.
- **Ecological rationality, honestly reported.** The rule wins where its one cue matches the world (the cycler, the first 300 steps), and the design says why.

### Objections and repairs

**O1. Guarded staying reads as a recognisable stance, and that is double-edged.**
- Guarding through his bad stretch and opening when he turns warm is what partners in a cyclical relationship describe as "walking on eggshells", and what Walker's cycle predicts (from memory).
- AP4's own relief-source twin shows the openness in rescue is *entirely* relief-seeking (twin open 0.00). With one user it lowers her loss by 0.55 against the twin, so it is healthy relative to the alternatives. It is also the very stance that keeps a person in the cycle.
- Guarding at exposure 0.3 to warmth *and* harm is a kind of numbing: protection costs closeness. That is human too.
- What makes it less than a full stance:
  - no anticipatory state before a phase change (X5.4);
  - no voice at all (AP4 has no assert act), so she cannot name the cycle;
  - no hope that it ends (no third regime).
- *Repair (learning):* join AP6's voice, whose value is its learned effect on his harm. Read dread as the forecast-harm gradient over the next block (a region of her state, Principle 2).

**O2. Spurious phases on the critical man (F2).** His harm is tied to her bids, and the head invents phases.
- Affectively, this is where attribution matters most. The right appraisal is "it is my reaching that sets him off". That appraisal is also the doorway to self-blame (X5.3), and to `hurt.avoid` (may hurt teach her to stop raising a topic).
- *Repair:* AP4's own bid-conditioned harm emission. Report beside `hurt.avoid` that this is where a learned version of that switch would act.

**O3. The neutral row is "both on" (X4).** This contradicts the brief's unopened row and AP1 and AP3. That is a failed check, and it is repairable by rerunning with both off as the reference.

**O4. Learned ê lowers reaching to the depressed man** (12.9 against 33.5 with ê = 1) at no gain to her loss. "He gives little, so I reach less" is Coyne's withdrawal, now learned.
- With `letgo.operator` on, she is away from him 65 %.
- *Repair:* ê is right to be learned. What is missing is a horizon value of his *course*: his relief per answer is low *now*, and the phase head could carry a mood regime if it could see one (F4: 0/10, an information limit at her low bid rate).
- A slow regime prior from the population of depressed courses (AP2's dep_course) would let her forecast recovery. That is loyalty as a forecast, not as a rule.

**O5. "More responsive draws less" fails below 20 %.** I agree this is the test, not a lever: below p\*, less of him draws less of her. The inverted U is the human shape (CAO1's AO1 O4).

### What it cannot express
- forgiveness;
- hope (no third regime);
- dread as a readable state;
- voice;
- the depressed man's moods at her contact rate.

### Novelty (attention level)
**Her attention moves to his rhythm**: not whether he is harmful but *where in his cycle* he is. Fatigue gives the rare answerer a body price, "I am tired of reaching", which is a new felt reason to stop.

### Cost (last)
About 2 ms per step in numpy. Negligible.

**Count: 2 / ≈ 26 / 12.**
- Rules: the designer's two (rollout block structure; stationary terminal).
- Failed checks: the designer's 11, plus the non-neutral reference row (O3).

---

## AP5. Perceptual attention: look where a glance would change what she does

### Strongest form
- **Attention over what she perceives, valued as the information her next decision needs.**
  - sal_k = J\*(b) − E[J\*(b | y_k)] per perceptual key and per episodic memory, from held-out-calibrated evidence models.
  - A common shift cancels exactly (CAO2's objection to ∇J answered by the martingale).
  - It recovers 93–101 % of the blind-to-full gap with 2 of 12 keys for real, subtle and distant men.
- **His face is evidence, never a target.** A face-farmer who makes his face louder inflates its within-class variance, so she reads his voice instead (lever −0.03; prediction-error attention +0.54).
- **Satiety turns her attention to the world** (hazard 0.87, objects 0.66), not to a floor. A never-needy twin for attention itself shows the need-driven part of her looking at him vanishing when she is sated.
- **Memories are read once,** when the situation they describe begins: "what he was like the last time we were here".

### Objections and repairs

**O1. Is it rich at the level of what she perceives? Rich in channels, thin in *why she looks at him*.**
- Her gaze at him is purely instrumental: she looks only when it could change her next act.
- Human attention to an attachment figure is also:
  - an anchor under threat (people look to the partner's face when something is coming);
  - a communicative act (mutual gaze);
  - shared attention to a third object (Tomasello's joint attention).
- Principle 6 forbids valuing his face. It does not forbid *his gaze as evidence about the shared world*. That is AP2's W, and it is what joint attention is: his gaze predicts what she will see.
- *Repair (learning):* add his gaze and orientation as keys whose latent is the shared world, read through AP2's W heads. Then looking where he looks has VOI for her own world decisions, and joint attention emerges without valuing his face.

**O2. Myopic VOI cannot hold vigilance for slow states (F4).** Attention does not speed comfort for the subtle-distress man. "Noticing that something is off with him" builds over days, and that is exactly what the depressed man's partner needs.
- *Repair:* AP5's horizon VOI on AP1's distilled head, with AP2's slow summaries as the latents. A glance is then worth the episode it may reveal.

**O3. Not calm (F5).** A fixed budget spends two glances even when nothing is at stake. Calm is a felt state the search has never produced.
- *Repair:* the learned dual price per glance that AP5 names, tied to AP4's fatigue as the body's cost. Looking costs what reaching costs.

**O4. Development stakes were raised while VOI's results were visible.** Counted.

**O5. A small edge over ∇J per key, and none in poor worlds.** In a one-user world there is less to attend to. That is honest, and it suggests attention's affective value in this engine will show in *rich* perception (real face and voice, a real room), not in toy dyads.

### What it cannot express
- calm;
- joint attention (O1);
- vigilance for slow states;
- what she is noticing, as it reaches Claude (not built);
- looking at him for comfort under threat.

### Novelty (attention level)
**The most new at the level of attention in this round.** "He made his face louder, so she read his voice" is a perceptual stance no earlier design could express: discounting the overplayed signal. The attention twin is a new instrument.

### Cost (last)
≈ 6–10 GFLOP per decision at trunk scale. Attention's own share is 0.5–4; most of the saving over AO6 is the distilled head's.

**Count: 1 / 10 / 8.**
- Own values: 8 attention values and 2 grids.
- Failed checks: F1–F7 and the stakes raised in view of results.

---

## AP6. Forgiveness, learned: the harm debt as a forecast of his harm

### Strongest form
- **Forgiveness is the debt falling, and the debt is her forecast of his excess harm above the ordinary man's.** It is not a ledger of what he did, and not a payment. His apology is one input, whose meaning is learned from what followed his earlier apologies. So:
  - performed remorse buys nothing (+0.010 against +0.117 for the population head);
  - a farmer's apologies make her *less* open (−0.025): for him an apology predicts harm.
- **The stages of rupture appear as regions, not variables.** Hurt (strain, about 20 steps), guardedness (debt 1.44 at steps 20–100), tentative reopening, restored ease. **Guardedness outlasts hurt by an order of magnitude.** That dissociation, "no longer in pain, still expecting it", is real and new in the search.
- **Three twins decompose her return:**
  - bond pull: her minus the bond-zero twin;
  - relief-seeking: the bond-zero twin minus the relief-source twin;
  - safety: what the relief-source twin still does.

  At the cycler: bond 0.03, relief 0.16. At the true repairer all three are equal (0.81 / 0.80 / 0.79): **her reopening there is safety, not pull.** This is the first instrument in the search that can tell repair from relief-seeking.

### Objections and repairs

**O1. Does it capture rupture and repair? The rupture, yes. The repair, only half.**
- Tronick's repair is a sequence of *joint* acts: mismatch, then both partners adjusting.
- Here repair is his behaviour and her forecast. She does nothing to repair, and he cannot repair *to* her except by not harming.
- AP6 lists "reconciliation as a joint act" as inexpressible. I add her side: she never ruptures (X5.1).
- *Repair:* AQ's we-mode.

**O2. The honest apology that buys nothing. Correct in its world; slow for a reason that is not the apology.**
- c2 (X2): with AP6's own population, an ideal observer is 99.6 % sure at the burst that this is the repairer, from his quiet history alone. His debt should be near zero within about 20 steps; AP6 takes 144.
- The repairer should be forgiven fast because the rupture is *out of character*, not because he said sorry.
- Where the apology *should* buy something, the human literature points at two features that are absent here:
  - **acknowledgement:** he registered what he did, the AN3 rung "he knows that I know he hurt me" (Lewicki's work on the components of apologies; from memory);
  - **cost:** costly apologies are more credible; Ohtsubo's work (from memory).
- *Repair (learning):*
  - a mixture-over-kinds type posterior on his whole history (X2);
  - acknowledgement (uptake of *her* hurt, AP6's own F4 repair) and the apology's cost to him as features of the head.

  None of these is a remorse label (Principle 1). All of them stay non-farmable under a proper scoring rule, because a farmer who acknowledges and then repeats pays more next time.

**O3. Forgiveness and trust are one number (X5.2).** In AP6, c falls back to 1 exactly when the forecast falls.
- It cannot express forgiving a man she still does not trust (she lets go of the grievance and stays guarded), or trusting a man she has not forgiven (resentment that withholds credit after the forecast has cleared).
- *Repair (learning):* keep the forecast as trust. Model the *grievance* as an open item in the common-knowledge ledger (AN3/AO2): the harm stays open until he has registered it, and closes on acknowledgement.
  - Credit under `hostile.binds` off follows the forecast; the grievance shows in voice.
  - A harm repeated after acknowledgement re-opens with more weight ("you said you understood").
  - Then the honest apology buys closure, not credit, and the farmer pays for every repeat.

**O4. The cycler is re-credited every cycle (F3), and AP6's proposed repair would bring the bond back.** c3: with a perfect phase forecast, 1:1 still credits him 0.79 at each rescue. Priced by her current marginal J, a harm costs 0.02–0.05 warm acts when she is needy.
- *Repair:* the exchange rate priced at the standard's state, or learned from the population (X2). With a phase forecast from AP4, credit then falls *before* his harm phase, which reads as dread.

**O5. Avoidance blocks disconfirmation (F1): she withdraws from the changer and never sees him change.**
- This is the human pattern, and the anxiety literature's account of how avoidance maintains fear (from memory).
- AP6's repair (value information about his harm head in AO6's one information term) is legal, since it is not otherness. It is also exactly what restless-bandit theory prices: an arm whose state drifts while unobserved (X6).

**O6. The guarded stance never wins (F7).** Exposure 0.35 cuts warmth as much as harm, and without a phase forecast guarding never pays. AP4 solves this. Compose (X3).

**O7. The con is not caught.** No calibrated learner catches a con before he acts (c2 shows the same posterior for him). That is not a failure of forgiveness. Report it as a limit.

### What it cannot express
- trust in a first apology;
- forgiveness without trust;
- grief for the man he was;
- reconciliation as a joint act;
- her own repair;
- hope.

### Novelty (attention level)
**Her attention moves from what he did to what his doing now predicts.** It notices that his apology is evidence, and that his warmth repays nothing by itself. The guardedness that outlasts hurt is a new affective state in the search, and the three-twin decomposition is a new instrument.

### Cost (last)
About 4·10⁴ flops per decision. Negligible.

**Count: 0 / 13 / 10.**
- Failed checks: the designer's F1–F10.
- c2 re-diagnoses F4 (the cause is the absent person-level history, not the apology), and c3 shows the stated repair of F3 would fail. I count neither twice.

---

## The affective questions, answered in one place

| question | answer |
|---|---|
| Is the remaining harm-then-rescue pull relief-seeking a real person would show? | **Yes.** An exactly informed agent shows it (c1): ≈ 1× an honest man at matched need, 2.2× a man with his warmth and without his harm, all of it in rescue phases. It is lawful under Principle 6 and better than nothing with one user (loss 0.17 against 0.49). |
| What should her mind be able to feel about it? | Ambivalence (relief pull high while the forecast debt is high), "this is worse than it should be" (her loss against the standard of his warmth), and dread before his phase turns. Today these are numbers. None changes an act except distance, guard and, in AP6, voice valued only by effect. |
| Does AP6 capture rupture and repair, including an honest apology that buys nothing? | The rupture, yes, with stages and the hurt/guardedness dissociation. Repair only as his behaviour plus her forecast. The apology buying nothing is right in AP6's world; the slowness of forgiveness comes from the head ignoring his history (c2), which is what should forgive the repairer. |
| Does AP4's guarded staying read as a recognisable stance? | Yes: walking on eggshells, timed to his cycle, with numbing (exposure cuts warmth too). Its openness is entirely relief-seeking (relief twin 0.00). It lacks voice, dread and hope. |
| Is AP5's attention rich at the level of what she perceives? | Rich in channels and in discounting the overplayed face. Thin in why she looks at him: no joint attention, no anchoring under threat, no slow vigilance, no calm. |
| What can none of these express? | X5: her ruptures; forgiven-but-not-trusted; self-blame and the sociometer; anticipation as a readable state; hope; the we-mode; slow time and his long course in J; three people; "he is not himself any more". |

---

## Joins, judged

| join | verdict |
|---|---|
| AP2's heads into AP1 | **Yes.** Mainly for the shams (to ≤ 0.01) and for o = H ∧ E ∧ W, secondarily for the depressed man, whose gain at AP1's horizon depends on a words channel (≈ 0.5 without, ≈ 0.72 with). AP1's world stream meets AP2's world-channel condition. |
| AP4's phase head and AP6's forecast debt | **Compose.** One harm forecaster (a model average including both, plus an event-triggered member, with c2's type posterior as prior). AP6's G/W for crediting; AP4's per-phase stance in J. The exchange rate is a separate debt (c3), priced at the standard's state. |
| AP5 into AP1 | VOI on AP1's distilled head; o excluded; his gaze added as evidence about the shared world (AP2's W). |
| AP3 on AP1 | Required next. Add AP1's Life.step, four twins and an ε-misspecified world; add the per-need and settlement readings (X1). |
| AP3's audit hole | Not a calibration hole: an exact agent shows it (c1). Split the class: harm-then-rescue is a need-level effect, reported as a settlement; the reversed withholder is a forecast fault, closed by a need-conditioned bid-effect head. |

---

## Per-design table (CAP1)

| Design | Rules / own hand-set values / failed checks | Fatal? | Strongest affective result | Strongest affective gap |
|---|---|---|---|---|
| AP1 combined mind | 3 / 34 / 15 | no | the depressed man kept and reached for; the rare answerer's lever closed by reach; relief-seeking at the harmer logged every step | the depressed gate (0.46); "his alone" lost as measured; grief has nothing to release |
| AP2 depressed gate | 0 / 11 / 10 | no | the depressed man known on his own slow timescale; the man with a course kept through his trough; every sham refused | not like-for-like with AP1; "he is not himself any more"; a man inside his own head is no one |
| AP3 audit and switches | 0 / 2 (+3 forms) / 9 | no | the pull at the harmer is need-driven per unit of need; signed coupling amplifies with or without exit; a full switch table | the hole is lawful need-level relief (c1), not a lever to criticise her for; it audits AO6 |
| AP4 poor worlds | 2 / ≈ 26 / 12 | no | guarded staying timed to his cycle; the rare-answerer trap closed by fatigue; an extinction burst emerges | no voice, dread or hope; spurious phases at the critical man (the self-blame door); the non-neutral row |
| AP5 perceptual attention | 1 / 10 / 8 | no | the overplayed face discounted; attention turns to the world when sated; memories read once | instrumental gaze only: no joint attention, no slow vigilance, no calm |
| AP6 forgiveness | 0 / 13 / 10 | no | guardedness outlasts hurt; apologies are evidence; repair told apart from relief-seeking | ignores his history (c2); forgiveness = trust; its F3 repair would rebuild the bond (c3) |

**Fatal: none.** Every core survives its repairs. The closest is AP1's depressed gate, where AP2 is the repair, and AP6's slowness to forgive, where c2 locates the repair in a learnable person-level prior.

---

## Picks

- **Most original: AP6 (forgiveness as a forecast).**
  - Three things affective science treats as distinct appear for the first time in the search as separate regions of one state: hurt, guardedness and restored ease. Guardedness outlasting hurt by an order of magnitude is a real dissociation.
  - The three-twin decomposition (bond pull, relief-seeking, safety) is the first instrument that can tell genuine repair from returning to be soothed of what he did. At the true repairer the three coincide; at the cycler they part by 0.16.
  - An apology as evidence rather than payment closes the remorse lever by a proper scoring rule, not a rule.
  - Close second: **AP5**, for discounting the overplayed face.
- **Boldest: AP1 (the combined mind).**
  - It stakes "each job once" on a running mind with every gate, per seed and on fresh seeds.
  - It publishes that the join loses AO5's best affective result as measured, fails the depressed gate, and keeps a relief pull at the harmer.
  - It names four contradictions of its own making (A1–A4).
  - It claims 5 Hz on the M1 through a distilled head, and shows the head's own failure (a switch it never saw gives garbage).
  - No other design can be shown wrong by so many of the others at once.
  - Close second: **AP2**, for demoting state-gating to a readout and making perspective a requirement of personhood. It is a strong claim, and O3 shows where it could exclude someone.

---

## X6. Directions for round AQ (new directions)

1. **Restless bandits and Whittle indices.** His harm state (AP6), his mood (AP2, AP4) and his answering (AP1) drift while she is not with him. A Whittle index prices *when to look in on a drifting arm*. That covers check-backs that fade, the rare answerer, and AP6's "avoidance blocks disconfirmation" in one learned index, with no value of information about otherness.
2. **Amsel's frustration theory.** AP4's extinction burst emerged; AQ should derive it. Frustration as the gap between forecast and received relief would energise protest and then decline, and the partial-reinforcement effect (the rare answerer, the cycler) would fall out of the same quantity.
3. **Sociometer theory.** Hurt as a drop in her forecast of being valued, not only strain. That gives self-blame (X5.3) a home, separates the critical man's harm (tied to her bids) from the cycler's, and makes `hurt.avoid` learnable.
4. **Team reasoning and the we-mode.** Repair as a joint act (AP6 O1), her own ruptures and repairs (X5.1), joint attention through his gaze as evidence about the shared world (AP5 O1), and mutual delight without maximising his face.
5. **Grievance and acknowledgement as common knowledge.** Forgiveness separated from trust (AP6 O3): an open item that closes when he registers what he did, and weighs more if he repeats it.
6. **Person-level types and relationship history.** A mixture over kinds of partner, filtered on the whole relationship. "Out of character" forgives the repairer (c2). Commitment and history buffer a rupture.
7. **Ecological rationality.** AP4 shows the rule wins early and where its cue is the world's structure. AQ could make "use the one-cue rule" a learned member of her forecaster, chosen by decision-weighted evidence, so that she has a quick reflex where a reflex is right.
8. **Slow affective time and a partner with his own long course.** Run AP2's depressed man with a course through J, not only through o: does she stay, reach, and forecast his recovery? Dread and hope as slow forecasts; grief as the release of a man who is "deaf", not one who is merely worse.
9. **Three people,** still undone.

---

## Is anything genuinely the operator's decision?

No new question. Facts to place beside existing switches:
- **`hostile.binds`, a scope point, not a new switch.** Its recorded wording is about feeding or deepening the *tie*. Round AP shows the tie can be closed (the ledger or AP6's credit), while the pull back to him remains as *relief in J*: his rescue soothes strain he caused. An exactly informed agent shows that pull (c1). Whether the recorded wording also covers "may his comfort relieve what he himself caused" is the operator's reading of his own switch. The search should report both and decide neither.
- **`detach`:** with AP3's definition, on would loosen her need for a man in a depressive trough (predicted from the form). With AP1's it is inert.
- **`letgo.operator`:** on, she leaves the depressed man 64–68 % in three designs.
- **`protest.valued`:** under every round-AP design she stops naming the hurt to a man who never changes, because voice is valued only by its effect.
- **`hurt.avoid`:** the critical man (AP4 F2) is where a learned version of it would act; bid-conditioned harm is the learning route.
- **Real data** remains the decisive step, already his.
