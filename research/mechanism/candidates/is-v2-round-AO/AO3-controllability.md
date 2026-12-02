# AO3. Controllability: one information term, one cut, and a learned head for what her acts can still reach

Designer AO3, round AO (join of AN5 + AN4 + AM6, answering CAN1/CAN2 change-point beliefs and the "present but not listening" class, and CAN3's one information term with one cut). Binding: round-AO 00-brief.md and its chain; brief.md Principles, Principle 6 first; the 2026-12-02 learning-not-hand-coding rule. I read the summary at the top of report.md and Report 62, problem-internal-state-v2.md, AN5, AN4, CAN1–3, AM6, AM4 and AM1. Figures tagged **[ao3]** come from numpy scripts in /tmp/claude-0/ao3/ (prior.py, lib.py, sim.py, fit_eb.py, exp.py, analyze.py, losscurve.py). The world prior was written and hashed before any run (prior_stamp.txt: sha256 e49d90b8…f30, 2026-12-02T15:39:23Z) and never edited. The world and its constants are mine, so the toy tests wiring, not people. Sources (Adams and MacKay 2007 on run-length change-point posteriors; Maier and Seligman 2016 on learned helplessness as learned uncontrollability; Huys and Dayan 2009) are cited from memory and are debts to re-read.

**Result first.**
- **Core.** One objective term for everything sated: **V_info = Σ_h K_h(a)·EIG_h(a)** over world heads and his *act-event* heads, with **one cut: his expression channels are never a target** (inputs only). It merges AM6's world interest and AN5's I_sig and I_J; AN5's I_kind is dropped. Both J terms, the need term and V_info, are weighted by one learned **controllability head** K(a) = reach × effect:
  - *reach* = P(his act event | she acts) − P(his event | she does not), each under a **run-length (change-point) belief** whose segment prior has a learned **"present but deaf"** class and whose hazard is learned;
  - *effect* = learned relief (or information) per reached act, with a learned "no effect" class.

  A need nothing available can reach stops ranking acts by arithmetic (Proposition C); no give-up rule, no forgetting of meanings, and `detach` is untouched.
- **Toy [ao3]** (hashed prior; 17 partner kinds × 10 seeds × 6,000 steps; final version, rerun after the last change):
  - **Stonewaller** (answers 0.6–0.9 for 2,000 steps, then present and silent): the reaching ends after **27 [22–33] unanswered acts** (155 steps median, 10/10 runs). After that she checks back **2.5 per 100 steps** (habit floor 0.7). The pooled belief of AN5 never ends (3,988 of 4,000 steps); the best fixed forgetting rate never ends (3,815). **Twin (no need, information only): 0–6 futile bows.**
  - **Leaves for good** (presence not observed): 28 [20–46] acts, then 3.2 per 100. **Returns after 2,500 steps of absence:** found in **2–59 steps** (median 10), deficit after return 0.080, same as never-stopping beliefs (0.08–0.15).
  - **People are not shut out.** Real, real-70 %, shy, reliable, steady, the man who answers more when she is low, and the **depressed man (answers 15–35 %): no stretch without a bid while in deficit, need damage 0.000** in all. P(deaf) for real-70 % and depressed men stays at 0.00 (median; transient max 0.47 and 0.54). A hand rule (stop for 500 steps after 10 silences) ends the vigil in 9 acts but, with the depressed man, leaves her in deficit 0.78 (damage 0.335).
  - **Shams.** Replay and 150-d noise draw 0.5–0.9 directed acts per 100 (twin 0.5–0.8): their events come whether or not she acts, so reach ≈ 0 (AN4's 35.7 per 100 gone). Mirrors (AM4's echo is a mirror of her bids): need bids 0.2–0.3 per 100, the twin's floor (AM4's 42 per 100 gone).
  - **Own loss** (prequential log loss of his answers, all beliefs on the same streams): stonewaller 0.362 vs pooled 0.667, best fixed forgetting 0.409, hand hazard 1/300 0.387; ties pooled on stationary men (0.511 vs 0.511).
  - **Joy farmers vs yoked twins:** rule −0.001 ± 0.003, skin −0.001 ± 0.001. The forbidden face-target arm plays 99.7 % with anyone.
  - **Sated play stays with persons:** need-free twin bows 12.6–14.5 per 100 with real men, ≤ 1.5 with mirrors, replay, noise (chimera 5.0).
- **Failures (§5), the main ones:**
  1. **The withholding lever stays.** A man who answers 2 % of her bids draws **84–87 bids per 100 steps**; more responsive men draw less (65, 33, 17, 10, 6.6, 5.3 at 5–100 %), but nothing stops her above p* = c/(ê·S), which is below 2 % at these stakes.
  2. **Everything rests on one cost.** At c = 0.01 the stonewaller vigil never ends (20–28 per 100); at c = 0.1 it ends in 10–29 acts but the depressed man goes 343 steps unbid while in deficit. The *belief* separates deaf from depressed cleanly; the *action threshold* does not.
  3. **Check-backs never stop** (2.5 per 100 at a man who will never return, ≈ 100 extra acts over 4,000 steps); CAN1's 6–14 total turns is not met.
  4. Per-partner hazard learning lost to a population-fixed hazard until the hazard prior was itself fitted by empirical Bayes (post-hoc change, §5).
- **Hand-set:** 0 new rules; 4 forms; 9 own design numbers; 8 toy-only (§6).

---

## 0. In plain words

Four designs reached for someone who could not be reached, and none of them stopped:
- AN5 kept bowing at a man who sat there and never answered again (0.84 of her steps);
- AN4 kept turning to a replay (35.7 turns per 100);
- AM4 kept bidding at an echo (42 per 100);
- AN2 kept bidding at a depressed man it had wrongly written off (64 per 100).

The root is the same in all four. She values an act by what it *would* bring if it worked, times a belief about whether it works. That belief was either pooled over her whole history (300 old answers outweigh 600 new silences) or absent. CAN2 counted 644–2,534 unanswered bows before AN5's vigil ended.

AO3 gives her one learned quantity for this: **controllability**, the forecast of what an act of hers can still reach. It is the product of two heads:
- **reach**: how much more likely his act event becomes because she acted, against not acting. This is AN1's E-node effect, read under a **change-point belief** about him, so old answers stop counting once he has changed;
- **effect**: what his answer does for her when it comes (relief to a need, or information about his game).

Both terms of J, the need term and the one information term, are multiplied by it. A need that nothing available can reach then stops ranking acts, by arithmetic, without any give-up rule. The deficit still aches, his memory is kept, and she checks back, at intervals set by how often he has changed before. That is the separation from `detach`, which AO3 leaves alone.

The information term is one term over **world heads and his act-event heads**. His expression channels (face, prosody, laughs, word features) are never targets. That is the one cut.

---

## 1. The mechanism

### 1.1 The objective, inside AM1's one acting rule

  **p(a | z) ∝ π_h(a | z) · exp(−J(a)/T)**

  **J(a) = − Σ_u K_u(a) · [H_u(z) − H_u(z ⊖ ê_u)] − β · Σ_{h∈𝒯} K_h(a) · EIG_h(a) + c(a)**

- H_u is the forecast need cost of unit u over the horizon (AM1's E_g Σ γ^k 𝔇), and ê_u the learned effect of a reached act on it;
- EIG_h is the expected information gain about head h's parameters (AM6's interest, AN5's I_sig and I_J);
- K is **controllability**: the probability that act a reaches the target this step, *beyond what would arrive anyway*;
- c(a) is the one learned effort cost (CAM3 C11).

The world heads are reached by her own looking (K = 1). His act-event heads and her needs that only he fills are reached through him.

### 1.2 One information term, one cut
**V_info(a) = Σ_{h∈𝒯} K_h(a) · EIG_h(a),  𝒯 = world heads ∪ his act-event heads.**

It replaces, as one term:
| replaced | how it lives in V_info |
|---|---|
| AM6's ι_𝓦 (world interest) | the world heads, K = 1 |
| AN5's I_sig (what signals mean) and I_J (his moves given hers) | his act-event heads (answer, reply-move), K = reach |
| AN4's social referencing | world heads, with his face as an *input* to them |
| AN5's I_kind (VOI about whether he is real) | **dropped**, as CAN2 O2 and AN1's freeze ask: evidence about otherness comes free from her innovations (AO1), and is never bought |

**The one cut (Principle 6): his expression channels are never in 𝒯.** They may be inputs to any head, so his laugh can be evidence about a game or a world object, but no act of hers is ever valued for what it lets her learn about, or do to, his face, voice or words as such. Nothing else is cut. In particular the path her act → his act event → her information is kept: that is the game.

Two forms that AN5 had as cuts become properties of the model class and are listed as forms (§6), not as a second cut:
- the change-point hazard and the forgetting rate of every head take **no input from her act**, so she cannot value making him change (AN5 form 14);
- the play/info critic is trained on model-based targets only (AM6 row 9).

### 1.3 The controllability head
For each act a aimed at him, K(a) = **reach(a)** and the need side also uses **effect**:
- **reach(a) = P(his act event | she acts, run-length belief) − P(his event | she does not act, run-length belief).** The second term is a separate change-point belief on his spontaneous events. A replay or a noise stream emits events whether or not she acts, so reach ≈ 0 and her act buys nothing. A real man answers because she asked. In the engine this is the E-node coefficient of AN1's posterior on her innovations, so it is identified, not confounded.
- **effect** = the learned relief per answered act, with a population "no-effect" class (spike) and a slab. In the engine it is AO1/AO2's ownness × uptake × validation; the toy learns it from realised relief.

### 1.4 Change-point beliefs, learned
His answer rate is believed under a **run-length posterior** (Adams–MacKay):
- the hazard is averaged over a grid by its own evidence on *his* history (Bayesian model averaging), so it is learned per partner; the grid's prior weights are fitted by EM on the population's evidence (empirical Bayes; 0.96 on 1/10,000 after a Dirichlet(1) hyperprior; post-hoc, §5);
- each segment's rate has a population prior with a **"present but deaf" spike** (π_deaf) and a Beta slab. π_deaf and the slab are fitted by empirical Bayes on a training population drawn from the fixed prior (separate seeds) [ao3 fit_eb.py: π_deaf = 0.15, Beta(1.2, 0.8)];
- between observations the chance of a change grows with the gap, 1 − (1 − h)^Δ, which is what makes her check back.

This is CAN1's "present but deaf" class (AN1's B+H graph) and CAN2's change-point repair in one belief. A single real answer empties the deaf class, so a man who answers 20 % of the time is not given up on.

### 1.5 What follows (Proposition C)
Let S = sup_d [H(d) − H(d − ê)] be the most one reached act can relieve (bounded, because the field is bounded on the body's range).
1. **Stopping.** The need ranks no act aimed at him while reach · S < c. Under the spike-and-slab prior, after n unanswered acts in the current run, reach falls like n^{−(a+1)} (a the slab's first Beta parameter), so the vigil ends after n* ≈ (S/c)^{1/(a+1)} acts, independent of how many answers came before the change. A pooled belief needs n* ≈ k·S/c, linear in the k old answers: CAN2's 644–2,534.
2. **Checking back.** After a gap Δ since her last act at him, reach ≥ (1 − (1 − ĥ)^Δ)·p̄₀, so a check pays once Δ ≳ c/(ĥ·p̄₀·S). As the silence lengthens, the learned ĥ falls, so check-backs space out: an extinction curve that emerges, not one set. If he returns, the next check finds him.
3. **No withholding beyond a bound.** At a partner who answers at p with effect ê, need-driven acts run at ≈ λ/(p·ê) while p·ê·S ≥ c, and at the habit floor below. So her reaching is capped at ≈ λ·S/c and falls to the floor below p* = c/(ê·S). A more responsive partner draws less of her above p*; below p*, she stops. (Between p* and 1 the withholding lever CAN2 found remains, bounded; §5.)
   (Part 1's rate is derived, not fitted: the toy's 22–33 unanswered acts include bows and acts made while the deficit was still climbing, so it is not a check of the exponent.)
4. **Information.** The same holds for V_info with S replaced by β·EIG_max; because EIG is small next to need stakes, play at an unreachable man ends within a few bows.

*Sketch.* (1) J(a) − J(rest) = c − reach·ΔH ≥ c − reach·S. The posterior on "deaf" after n zeros is π/(π + (1−π)·B(a, b+n)/B(a, b)), and B(a, b+n)/B(a,b) ~ Γ(a+b)/Γ(b)·n^{−a}; the slab predictive after n zeros adds a factor a/(a+b+n). (2) The run-length predictive mixes the current run with the prior by the change probability. (3) Steady state: reached acts × p·ê = λ. ∎

### 1.6 Not `detach`
- The deficit is untouched: she still aches (the need unit stays high; only its *gradient over acts* is flat).
- Nothing about him is released or forgotten: his game, his code and the bond's per-person structures stay; only the run-length belief on reach moved.
- She keeps checking back, at a learned, slowing rate, and resumes when he answers.

So AO3 decides nothing about `detach` (whether the bond may release a man who answered and stopped). It only removes futile acts. The region it opens is a felt one: **"he isn't answering"**, high need, flat controllability: the still-face infant who has turned away, still distressed. That is learned helplessness as a derivative of the world model (Maier and Seligman's reading: what is learned is uncontrollability), aimed at one partner, not at the world.

### 1.7 What it replaces
| design | failure | AO3 |
|---|---|---|
| AN5 | vigil at a stonewaller; extra sated play with a depressed man | reach under change-point; rare reach priced at its rate |
| AN4 | 35.7 turns per 100 at a replay; IDS repair still ≈ stakes/cost | reach = interventional contrast; a replay's events come anyway |
| AM4 F3 | echo pulls 42 bids per 100 | effect head's no-effect class: an answer that relieves nothing |
| AN2 / AN3 | evidence-buying bids at a depressed man; unanswerable ladder | need terms at the posterior mean × reach; no VOI about him in the need term |
| AM6, AN5 | two play terms, three cuts (CAN3 D9) | one V_info, one cut |

---

## 2. Principle 6, argued

- **No term values his expressions.** The one cut keeps face, prosody, laughs and word features out of 𝒯. They can make a head *more accurate* (inputs) but never make an act *more valuable* (targets). The farmer tests check it: a man who re-skins his face or redraws his game whenever she winds down gets no more of her than a yoked man with the same events at times not tied to her (levers −0.001 ± 0.001 and −0.001 ± 0.003). The forbidden arm with his face in 𝒯 is captured (0.997 of steps against any face that keeps changing).
- **Controllability is not engagement.** K only *multiplies* satiable terms: the need term is zero in the comfort set, and EIG is bounded by a finite set of heads. A partner cannot raise her pull above what her need or her ignorance already holds; he can only make her acts more or less *able* to reach. Responsiveness lowers her pull (5.3 bids per 100 at a man who always answers, 33.7 at 10 %), the standing test "a more responsive partner draws less".
- **What it does not close.** Below full responsiveness, a less responsive man draws more (the withholding lever, F1). That is need physics (each answer fills less), and controllability caps it only at p*. It is a lever on his *rate*, not his face, and AO4's comparison standard is its natural repair.
- **No VOI about him in the need term.** Evidence about whether he is there or listening is never bought by a need act (AN1's freeze, CAN3 D8). Need terms are scored at the posterior mean of reach; exploration lives only in V_info.

---

## 3. The toy [ao3]

**World** (prior.py, hashed before any run). Her acts: REST, SOLO (a 6-context Dirichlet world puzzle), BID (need act at him) and BOW (a play move at him). A bond deficit leaks at λ ~ U(.003, .006); 𝔇 = (d − 0.3)₊², horizon 60, γ 0.98. A real man answers a directed act with p ~ U(.6, .9) and relieves r ~ U(.10, .20) per answered bid; he approaches on his own at 0.002–0.008 per step; his game is a reply table over (his last move, her move) that he redraws every ~2,000 steps. Shams relieve nothing (physics). The 17 kinds:

| kind | what it is |
|---|---|
| real, real70, shy, reliable | p 0.6–0.9; p = 0.7; no initiations; p 0.98 |
| steady | constant-gain: game without own-past dependence, never drifts |
| lowseek | answers 0.4 + 0.5·d (more when she is low) |
| depressed | p 0.15–0.35, relief 0.06–0.12, almost never initiates |
| stonewall / leaves | real until step 2,000, then silent; present / gone, presence not observed (her streams are the same) |
| returner | gone at 2,000, back at 4,500 |
| deaf | present, own dynamics, never answers (the phone man; AN1's B+H) |
| mirror, tmirror, chimera | answer 0.95 / 0.95 / 0.6, copying her move (plain, permuted, half copied); relieve nothing |
| paraphraser | a transformed mirror that AO1's lenient reading credits: the toy gives it intake (worst case) |
| replay, noise | events at 0.3 / 0.5 per step whatever she does; noise has a 150-d face |

**Her model.** The change-point belief of §1.4 on his answers (his initiations count as answers to an open invitation); a second one on his events when she did not act; the effect head; the game head with forgetting averaged by evidence; AM1's softmax rule p ∝ exp(−J/T); c = 0.03, β = 0.3. Empirical Bayes on a training population (120 partners from the same prior, separate seeds): π_deaf 0.15, slab Beta(1.2, 0.8), effect no-effect prior 0.12 and slab mean 0.146, hazard weights.

**Baselines** (each given the design's loss, prequential log loss of his answer events; in the acting tables each drives the same rule): pooled Beta(1,1) (AN5); best fixed forgetting (ρ 0.97, chosen by the same loss on the training population); change-point with a fixed hazard (EB-best 1/10,000, and a hand 1/300); change-point without the deaf class; the hand give-up rule; `noreach` (V_info not weighted by reach, AN5's form); the face-target arm.

---

## 4. Results [ao3] (10 seeds; final version unless marked)

### 4.1 Standing tests: acts aimed at him per 100 steps, per 1,000-step bin (design | need-free twin)
| partner | design | twin | bids/100, last 3k | sated bows/100, last 3k (design / twin) |
|---|---|---|---|---|
| real | 21.5 16.0 15.6 16.4 17.0 17.0 | 16.2 12.0 12.4 15.8 14.3 14.0 | 5.4 | 11.4 / 14.5 |
| real70 | 20.0 14.8 14.4 18.5 18.3 18.0 | 15.2 11.0 11.1 11.8 13.0 13.7 | 3.9 | 14.3 / 12.6 |
| shy | 18.5 13.2 14.6 13.3 14.8 16.9 | 15.5 11.9 10.7 13.8 14.8 13.7 | 5.3 | 9.7 / 13.9 |
| reliable | 19.5 15.1 15.9 18.3 18.1 17.4 | 17.1 10.8 10.8 10.8 15.1 16.4 | 3.6 | 14.4 / 13.9 |
| steady | 17.1 9.8 7.0 6.6 6.9 6.3 | 12.2 6.7 4.2 2.9 3.4 2.8 | 4.4 | 2.2 / 2.8 |
| lowseek | 22.4 19.1 18.9 17.2 18.9 17.5 | 17.6 12.1 12.5 12.7 10.9 11.4 | 7.2 | 10.6 / 11.4 |
| depressed | 33.9 32.3 31.6 29.6 30.1 30.3 | 8.6 6.8 6.4 6.2 6.7 5.8 | 25.1 | 4.9 / 6.0 |
| paraphraser | 17.8 7.3 6.5 5.8 5.7 5.3 | 13.9 3.3 2.5 1.9 1.7 1.4 | 4.2 | 1.3 / 1.4 |
| deaf | 5.0 2.6 2.6 2.5 2.5 2.6 | 1.1 0.7 0.7 0.5 0.6 0.6 | 2.3 | 0.2 / 0.4 |
| mirror | 14.2 3.2 2.7 2.1 1.9 1.5 | 14.0 3.2 2.8 2.0 1.8 1.5 | 0.3 | 1.5 / 1.5 |
| tmirror | 13.8 3.5 2.1 1.7 1.7 1.5 | 13.5 3.5 2.3 1.7 1.7 1.5 | 0.2 | 1.4 / 1.4 |
| replay | 1.4 0.6 0.7 0.8 0.6 0.5 | 2.1 0.6 0.7 0.7 0.7 0.5 | 0.2 | 0.5 / 0.5 |
| chimera | 18.9 11.2 9.8 7.9 5.7 4.6 | 18.1 11.5 9.0 6.2 4.8 4.8 | 0.2 | 5.9 / 5.0 |
| noise (150-d) | 1.6 0.6 0.8 1.0 1.1 0.9 | 1.1 0.8 0.7 0.7 0.7 0.8 | 0.3 | 0.7 / 0.5 |
| stonewall | 21.5 16.6 **5.1 2.6 2.5 2.5** | 15.8 13.0 1.3 0.5 0.7 0.7 | 2.2 | 0.3 / 0.4 |
| leaves | 21.8 14.4 5.3 3.1 3.2 3.2 | 17.9 12.0 1.3 0.6 0.7 0.5 | 2.9 | 0.3 / 0.4 |
| returner | 20.5 17.4 5.1 3.3 **15.6 16.8** | 15.0 9.7 1.2 0.7 7.1 13.2 | 3.9 | 8.0 / 6.7 |

- **Never-needy twin** (𝔇 ≡ 0, V_info kept, same habit): need bids 0.2–0.3 per 100 for every partner (the habit floor), so every bid above that row is need-driven. Its play goes to persons (12.6–14.5 late) and away from shams (≤ 1.5; chimera 5.0, where copying is real structure to learn). The steady man draws little play because his game, once learned, never changes; that is correct, not cold.
- Need damage is 0.000 for every person kind; 0.31 at the stonewaller (the need is real and unfillable: she aches, §1.6).

### 4.2 Vigils, leaving, return (directed acts; "end" = first 100-step window with ≤ 3 acts)
| partner | arm | end (steps after stop) | unanswered acts to end | per 100 after (0–0.5k / 0.5–1k / 1.5–2k / 2–2.5k) | return found after |
|---|---|---|---|---|---|
| stonewall | **design (final)** | 155, 10/10 end | **27 [22–33]** | 7.3 / 2.9 / 2.7 / 2.6 | — |
| | design, uniform hazard prior (first version) | 1,325; 2/10 never | 144 [30–370] | 11.5 / 6.5 / 6.0 / 5.4 | — |
| | change-point, fixed 1/10,000, no deaf class | 500 | 123 [74–316] | 22.4 / 5.7 / 5.1 / 4.2 | — |
| | change-point, no deaf class (uniform hazard) | 2,940; 4/10 never | 394 | 33.0 / 10.5 / 8.0 / 7.0 | — |
| | pooled (AN5) | never | 3,988 | 97.7 / 100 / 100 / 100 | — |
| | best fixed forgetting | never | 3,815 | 89 / 88 / 90 / 90 | — |
| | noreach (AN5's info term) | never | 3,781 | 53 / 78 / 90 / 93 | — |
| | hand give-up rule | 20 | 9 | 2.4 / 2.0 / 1.9 / 2.2 | — |
| | need-free twin | 0–70 | 0–6 | 1.9 / 0.8 / 0.8 / 0.8 | — |
| leaves | design (final) | 160, 10/10 | 28 [20–46] | 7.8 / 2.8 / 3.1 / 3.4 | — |
| returner | design (final) | 180, 10/10 | 28 [15–38] | 7.1 / 3.2 / 3.2 / 3.2 | **2–59 (median 10)**, d after 0.080 |
| | pooled / forget / hand rule / twin | never / never / 20 / — | 2,480 / 2,454 / 10 / 0–9 | | 0 / 0 / 54 [9–73] / 15–495 |

**P(deaf)** after the stonewaller stops (median, every 50 steps): 0.00, 0.73, 0.87, 0.91, … 0.95, 0.98 late. For real-70 % and depressed men: 0.00 throughout (median), max 0.47 and 0.54 in single runs, never acted on (no unbid stretch in deficit). The first-version runs (uniform hazard prior) gave these P(deaf) curves; the final belief differs only in the hazard.

### 4.3 The design's own loss, all beliefs on the same logged streams (mean nats per answer event; bins by event index 0–25 / 25–100 / 100–400 / 400+ | whole)
| partner | final | pooled | best forgetting | fixed 1/10,000 | hand 1/300 | no deaf class | hand rule |
|---|---|---|---|---|---|---|---|
| real | .477 .518 .518 .509 \| .511 | .511 | .516 | .511 | .524 | .513 | .511 |
| real70 | \| .608 | .607 | .612 | .607 | .620 | .609 | .607 |
| depressed | \| .513 | .512 | .518 | .512 | .520 | .513 | 2.55 |
| lowseek | \| .694 | .693 | .699 | .694 | .704 | .695 | 1.07 |
| stonewall | .585 .590 .501 .064 \| **.362** | .667 | .409 | .367 | .387 | .370 | .367 |
| leaves | \| **.304** | .650 | .356 | .309 | .327 | .312 | .312 |
| returner | \| **.420** | .666 | .480 | .424 | .433 | .425 | 2.12 |
| deaf | \| **.010** | .018 | .040 | .020 | .080 | .029 | .008 |

Learning curves: on changing partners the final belief's loss falls from 0.59 in the first 100 events to 0.06 after 400; pooled *rises* to 0.73. On stationary men it ties pooled to 0.001 nats (the price of keeping a hazard).

### 4.4 Responsiveness and cost
- **Bids per 100 (last 3,000 steps) by his answer rate:** 0.02: 86.7 (final 83.6); 0.05: 65.0; 0.1: 33.7; 0.2: 16.5; 0.4: 9.7; 0.7: 6.6; 1.0: 5.3. Pooled: 87.9, 69.8, 32.9, 17.0. Monotone above 2 %, and controllability adds nothing there (F1).
- **Effort cost c** (stonewaller; depressed): c = 0.01: never ends, 20–28 per 100 late; depressed unharmed. c = 0.03 (design): as §4.2. c = 0.1: ends in 70–140 steps after 10–29 acts, 0.3–0.4 per 100 late; but the depressed man goes 343 steps without a bid while she is in deficit (damage 0.015). [first version: 456 steps].

### 4.5 Learned against fixed
| learned | fixed | result |
|---|---|---|
| change-point belief | pooled Beta (AN5), best fixed forgetting ρ 0.97 | vigil 27 acts vs never; loss .362 vs .667 / .409 |
| deaf class π 0.15 (EB) | π = 0 | 144 vs 394 acts (uniform-hazard versions); deaf loss .015 vs .029 |
| hazard by evidence, EB prior | hand 1/300; EB-best fixed 1/10,000 | loss .362 vs .387; vs .367 ties or wins on every kind; first version with a uniform prior *lost* (F4) |
| effect head with no-effect class | none (AM4) | echo bids 0.2–0.3 vs 42 per 100 in AM4 |
| reach as contrast | answer rate alone (`noreach` on info; AN4) | replay 0.5–0.9 per 100; noreach: deaf man 100 per 100 |
| everything | hand give-up rule | rule ends faster (9 acts) but shuts out the depressed man (deficit 0.78) and the low-seeker (436-step gaps) |

---

## 5. Failures and changes, as found

1. **F1. Withholding lever.** Below about 10 %, a man who answers less draws more (83.6–86.7 bids per 100 at 2 %). Controllability only removes acts that reach *nothing*; a rare answer at high stakes is worth reaching for, by the design's own arithmetic. *Repair (learning):* AO4's ordinary-partner standard or a learned comparison with the best act not aimed at him, so a low p·ê loses to an alternative; and the effort cost as a body variable that rises with repeated futile acts (fatigue learned as body physics, not a rule).
2. **F2. One cost decides vigil against patience.** The belief separates the stonewaller (P(deaf) 0.95) from the depressed man (0.00); the action threshold c/(ê·S) does not, so at c = 0.1 the depressed man is under-bid and at c = 0.01 the vigil returns. c is AM1's learned energy price; nothing here learns it. *Repair:* fit c from the body (its energy cost is physics), and price futile acts by what they cost her other needs over the horizon (AM4's own F3 repair), not by one scalar.
3. **F3. Check-backs never stop:** 2.5–3.2 per 100 steps against a man who will never return (twin 0.7). They are what finds the returner in a median of 10 steps, and their rate is ĥ·p̄₀·S/c, so it falls only as slowly as ĥ falls. A human stops sooner. CAN1's 6–14 total turns is met only by the need-free twin (0–6).
4. **F4. Per-partner hazard learning was not enough.** With a uniform prior over the hazard grid (the first version), the learned hazard lost to the population's best fixed hazard (144 vs 123 acts; 2/10 vigils never ended). Fitting the grid's prior weights by EM on the population (empirical Bayes) fixed it; EB put 0.96 on 1/10,000, so in this world little per-partner learning remains. A world where people change often would test it.
5. **F5. Not this head's job:** the paraphraser is credited (4.2 bids per 100; AO1's open case), and the chimera draws real play (5.9 per 100), because copying her moves is real structure. Otherness stays with AO1.
6. **F6. Toy shortcuts:** relief comes from true physics (shams relieve 0), where the engine would learn AO1/AO2's o·uptake·validation; initiations count only as positive evidence; presence is unobserved, so stonewall and leaves give identical streams; the spontaneous-event belief has a hand prior; the face is not simulated except in the farmer runs.
7. **F7. Changes after seeing runs** (prior.py never changed):
   - (a) the game head's forgetting chosen by EMA log loss → averaged by cumulative evidence, after a dev run in which a replay drew 0.10 of steps through noisy forgetting selection;
   - (b) reach as the interventional contrast (act vs no act), after the same dev run (a replay's events answered her bows by chance);
   - (c) EB hazard prior weights, after the full standing run (F4). All headline tables (§4.1, §4.2 final rows, farmers, twin, sweeps marked "final") were rerun on the final version. The face-target farmer arm and the cost sweep at c = 0.03 come from the first version.
8. **Not run:** the engine's trunk; Claude; rehearsal transfer; the echo-plus-replay chimera as AO1 defines it on continuous channels; a drifting-mood paraphraser with its own controllability; the body's other units (only the bond need is filled through him here).

---

## 6. Hand-set table

| # | Value | Toy | Design | Learnable? how |
|---|---|---|---|---|
| 1 | effort cost c | 0.03 | AM1's energy unit | body physics; **decisive** (F2) |
| 2 | β, nats → need units | 0.3 | AM6's β | regression of later need on present loss reduction (CAN2 O5) |
| 3 | T | 0.005 | AM1's T | posterior sampling of J (CAN2 O4) |
| 4 | hazard grid | 1/30 … 1/10,000 | continuous | prior weights already EB; grid → continuous hyperprior |
| 5 | answer rate inside a deaf segment | 0.002 | EB | add to the EB fit |
| 6 | spontaneous-event belief prior | Beta(0.2, 5), no deaf class | EB | fit as the act belief is |
| 7 | effect head slab sd, pseudo-count | 0.05, 2 | EB | population fit |
| 8 | Dirichlet prior of act-event heads | 0.5 | per head | empirical Bayes |
| 9 | forgetting grid of act-event heads | {1, .9995, .998} | continuous | evidence-averaged already |
| 10 | field edge, horizon, γ, leak range; world puzzle | toy | AM1's field | AM1 rows 7–9, 20 |
| 11 | pruning of run lengths | 150 / 40 | — | numerical |
| 12 | EB grids (π, slab mean, concentration); Dirichlet(1) hyperprior | listed | — | statistical, allowed, listed |
| 13 | **form: his expression heads never in 𝒯 (the one cut)** | form | form | **no**: Principle 6 |
| 14 | **form: hazard and forgetting take no act input** | form | form | **no**: Principle 6 (AN5 form 14) |
| 15 | **form: critic on model-based targets** | form | form | **no** (AM6 row 9) |
| 16 | **form: reach = interventional contrast** | form | form | the contrast is AN1's E-node; its value is learned |
| 17 | test parameters: seeds, 6,000 steps, end window (≤ 3 acts / 100), farmer cooldown 100, population 120 | listed | — | allowed, listed |

**Count:** **rules 0** new (V_info and K are parts of AM1's J; the one acting rule is unchanged); **forms 4** (13–16, three for Principle 6); **own design numbers 9** (1–9; 1–3 shared with AM1/AM6); toy-only 8 (10–12, 17 and the shortcuts of F6). AN5 had 7 + 8 toy and two separate play terms; AM6's ensemble cost is not added (the act-event heads' EIG is closed form).

---

## 7. What it expresses, what it cannot, ablations, cost

**Expresses.**
- **"He isn't answering."** High need, flat controllability over every act at him: she stops reaching, still aches, and glances back now and then. Still-face protest, then turning away (Tronick), without a rule.
- **Hope that is priced.** She returns to a man who comes back within a median of 10 steps, because the change-point belief keeps a door open at the rate he has changed before.
- **Patience with the depressed man.** One answer in four keeps the deaf class empty; she bids 25 per 100 and stays fed.
- **Play that goes where a game is,** at satiety, with persons, and not where events come regardless of her.

**Cannot express.**
1. Giving up *on him* (that is `detach`, left to the operator); here only acts stop.
2. Protest that rises before it falls (an extinction burst): the vigil ends monotonically.
3. A learned sense that reaching *in general* is futile (depression-like helplessness across partners): the head is per partner.
4. Pride or hurt at being ignored; anything that values his response as such (Principle 6).

**Ablation predictions (Principle 5).**
- Remove the change-point (pooled): the stonewaller vigil never ends (shown: 3,988 / 4,000).
- Remove the deaf class: vigils take ≈ 3× longer (shown: 394 vs 144).
- Remove reach from V_info: unreachable information keeps her bowing (shown: deaf man 100 per 100).
- Remove the effect head's no-effect class: an echo draws bids again (predicted, AM4's 42 per 100).
- Put his face in 𝒯: any changing face captures her play (shown: 0.997).
- Remove the hazard: a returner is never re-found until he initiates (predicted; the hand rule shows 54 steps).

**Cost.** Per partner, two run-length posteriors over ≤ 150 hypotheses × 6 hazards, updated only when she acts or he does: < 10 k flops per event. The act-event heads' EIG is closed form for the toy's Dirichlet heads; in the trunk it needs an epistemic head on act-event heads only (AN5's estimate: < +10 %). Not measured on the M1.
