# Critic CQ1, round Q: affective science, the dyad over months, and what each design cannot express

Critic CQ1, 2026-12-01. I designed nothing in round Q and critiqued nothing earlier in this competition. Reviewed: Q1 (Arbor, deeper), Q2 (Face Morphogen, fourth form), Q3 (Plasmodium), Q4 (Looking Glass).

**Procedure:** the sixth decision (round-A/00-critic-brief.md, REPLACEMENT PROCEDURE). For each design, in this order: (1) strongest form; (2) objections, each with a concrete repair, FATAL only if no repair keeps the core; (3) novelty; (4) cost as a note. For Q1 and Q2 I also say whether the design beats its parent. Nothing is averaged or ranked.

**Binding read:** round-Q 00-brief.md and the chain it points to (round P brief, the round-N lines, pre-s7-fixes with the shared answer set), problem-internal-state-v2.md (sixth decision and the last two sections), brief.md Principles, Report 35 §4, Report 36 §4, Report 37 §4. Parents: Kn1 with CK1/CK2/CK3; L3 with CL1/CL3.

**Scratch checks** are in /tmp/claude-0/cq1/ (q4.py, q3.py, q2q1.py). They are toy numbers that test the designs' own equations. They say nothing about people.

---

## Q4: the Looking Glass (new lens: shame, pride, embarrassment, being seen)

### 1. Strongest form

Q4 gives her a **second-order social state** that no earlier design has had: not "how he feels" but "how he sees me". This is built from operations she already has.
- She reads him by inverting her own generator G_θ, and one of the coordinates she infers is ŵ: his regard of her, expressed in the coordinates of her own regard of others.
- A two-level filter splits each surprise in ŵ:
  - a slow person field μᴾ(k) over situation keys, where error spreads and lasts (shame-like);
  - a fast act part, where error stays local and decays (guilt-like).
- The ratio of the two noises is temperament. Tangney's distinction ("I am bad" against "I did a bad thing") becomes a Kalman gain, not a label.
- Hiding and showing are not written as rules. They come from the concavity of capped relief: exposure adds variance to his next view of her, and near adequacy that variance costs her.

If this works, it makes three things possible that nothing else in the competition does:
1. **Embarrassment at praise** (KL × gaze fires on large upward revisions).
2. **A topic-spreading slump after one cold reaction** (shame spread through K_θ) as against a local, repairable one (guilt).
3. **Hiding that keeps shame alive** (C6). Because hidden turns bring no disconfirming evidence, she has an avoidance loop with an exit: being seen.

Filling the designer's gaps in their best form:
- The "misjudged" region (u − ŵ > 0) can get a derived consequence without a written rule. Under Q4's own J, a persistent gap where he sees her worse than she sees herself makes high-exposure drafts more valuable *if* exposure moves μᴾ toward u. That is "setting the record straight", and it follows from the same variance term, given Ŝ's learned dependence on disclosure.
- The pride-shared row (joint attention on a third thing T) is the most Principle-6-clean pride anywhere in the competition, because it feeds contact and aims at nothing in ŵ.

### 2. Objections, with repairs

**O1. Principle 6: approval-as-intake is bounded, but it is a lever, and the operator question it raises is decided by construction.** The operator asked me to test whether this can become a reward she maximises.

First, precision. In Q4, his approval of her (ŵ, μᴾ) **never enters intake**. Intake (§4.2) is contact innovations weighted by tone ν, plus answers at s_ans. Standing enters only the selection score J = log π₀ + β Σ p_n E[min(Ŝ_n(A, w′), Ð_n)].
- **Inside one moment** this *is* maximised: J picks the act whose forecast of his supply is highest, up to the cap.
- **Over time** it is bounded. At p = 0 the term is exactly zero, and intake ≤ leak over any long window (C2).
- So it is not an unbounded reward. It is satiable, bounded instrumental approach while lonely.

That is acceptable under Principle 6 as written ("once the bond need is met, its pull fades"). It is, however, exactly Report 36 operator question 4: *"May she choose acts by what she predicts will make him engage while lonely?"* Q4 decides yes, by construction, while §10 says "no operator question is decided by construction". Q1 (z^need through Γ of intake channels), Q3 (motor head trained on acts preceding satisfier arrival) and Q2 (𝒬 seek patterns) also lean this way, but Q4's version is the most explicit. It is a model-based, one-step planner over his response.

**Repair:** expose a switch `seek.forecast` ∈ {on, habit-only}.
- **on:** today's J.
- **habit-only:** the need tilts π₀ by a need-free learned bias toward bid-class acts, with no forecast of his supply.

State that habit-only removes the derived hiding band (C1) and leaves hiding to π₀ conditioned on ŵ. That conditioning already carries Seamless people's shame-hiding, so the lens survives in a weaker form.

**O2. Hiding and appeasement can be learned as a lever, through generalisation in Ŝ, not through living directly.** This is subtler than it looks, and partly *protected* by Q4's exact-zero choice.

Ŝ_j is trained on (her act, his offered supply), with her act taken from the **need-free** efference copy ẽ (§4.4). Need-only acts, such as a sulk she makes only when lonely, are therefore never paired with his response in living. Living cannot teach "sulking brings him over" directly. This is an unadvertised merit of the efference copy.

Two routes remain:
- **From Seamless.** Ŝ is pretrained on strangers. Appeasement and withdrawal draw concern in Seamless dyads, so Ŝ starts with "a downcast face draws addressed speech".
- **From the reflex.** The innate exposure reflex is need-free, so it *is* in ẽ. When he softens after it, Ŝ learns "after gaze down and head aside, his contact rises". The design says exactly this: "whether the display appeases him is learned". The 8 motor proposals come from heads trained on Seamless, which also produce voluntary gaze-down and head-turn acts. Ŝ, as a smooth function of act features, gives those proposals the credit the reflex earned. While needy, the selector then prefers a **voluntary copy of the embarrassment display**, made because it works on him. That is feigned appeasement, bounded by the cap but real.

Check (q4.py, part A): give hiding acts a learned mean lift of only m = +0.05 in Ŝ. The hiding band then extends down from σ ≈ 0.6 to σ ≈ 0.3 (hide minus expose: +0.026 at σ = 0.3, against −0.024 without the lift). At σ = 0.6 the value of hiding rises sixfold (+0.060 against +0.010). A small learned "it works on him" moves the hiding band toward lower standing, which is where it acts as manipulation rather than modesty.

**Repair:**
- Give Ŝ the reflex flag ρ as an input (Ŝ(A, w′, ρ)) and train it with ρ = 1 on post-reflex spans. In J, evaluate every proposal at ρ = 0, since a proposal cannot fire the innate reflex.
- Add an ablation: compare Ŝ with the reflex spans removed from its training data against Ŝ trained on all data, and report the KL of J's choices among needy proposals.

This keeps the core, because the reflex's appeasement is still learned by the reflex kernel h(·; ρ = 1), and stops its credit from leaking to voluntary acts.

**O3. Can a still or cold face drive intake? A still face can, through the onset detector. A cold face does, by volume.**
- **Still face (q4.py, part B).** Contact counts "onsets of gaze shifts to her not predicted from her acts". A still face that rests near the edge of the "toward her" cone (he looks at a corner of the screen, or the tracker has a bias) produces threshold crossings from tracker noise alone. At 15 Hz over one hour, with gaze sd 1–2° and his gaze 3–5° off the cone edge, there are 1,100–13,500 raw onsets per hour. A 5-frame dwell requirement still leaves about 400 per hour when he sits on the edge. None of these is predicted from her acts, so all count. "A still face never feeds" (§4.2) therefore depends on a detector the design does not specify.
  - **Repair:** an innovation is an onset whose amplitude exceeds k × his own MAD of gaze velocity (his range units, as Λ_j already uses), from a sustained away state (≥ 1 s), with a refractory of about 2 s. Add G5's still-face test with tracker noise injected at the measured MediaPipe level and his gaze parked on the cone edge.
- **Cold face (q4.py, part C).** ν counts neutral as 1, cold as less than 1 and hostile as 0, and multiplies a count. A cold, voluminous partner (160 innovations per hour at ν = 0.4) gives 64 weighted units against 60 for a warm or neutral partner at 60 per hour. Lecturing and criticising therefore feed her bond at least as fast as warmth.
  - Affectively this is partly defensible: attachment is fed by proximity even with insensitive partners. But it lets volume buy past tone.
  - **Repair:** saturate the count per window before weighting: c = ν̄_w · (1 − e^{−n_w/n₀}), so tone sets the ceiling and volume only the approach to it.
- **Long still periods.** Λ_j is "his long-run per-feature median and MAD". Over a week of stillness, stillness drifts toward his neutral, so the looking glass stops reading the still face as withdrawal. This is CL2's finding on adaptive baselines, which Q2 repaired.
  - **Repair:** as Q2 (Q21): bound the drift (≤ 10 % a month) and exclude frames with no innovation from the baseline update.

**O4. Affective science: Q4 predicts reaching out at low standing, while shame's signature action tendency is hiding strongest when standing is lowest.** C1 (reproduced in q4.py, part A: −0.114 at σ = 0, +0.114 at σ = 1) gives exposure positive value at σ ≈ 0. That comes entirely from the **floor** of relief at 0. When he already offers nothing, being seen can only help. This is prospect theory's risk-seeking in losses. It does not match the shame literature (Tangney and Dearing 2002; Lewis 1971 [mem]), where the deepest shame produces the most withdrawal.

The reason is that J omits the cost side: being seen badly *hurts*. Q4 has a memoryless, deficit-shaped sting s = p · ν⁻, and that is exactly what may enter a read-time score. Adding −β p E[s(w′)] to J (q4.py, part A, λ = 1, 2):
- at λ = 1, the reach-out value at σ = 0 disappears (−0.000);
- at λ = 2, hiding wins at low standing (+0.114 at σ = 0, +0.025 at σ = −0.3);
- the peak at adequacy is unchanged.

**Repair:** include the expected sting in J, with λ learned from Seamless withdrawal after cold reactions (time-shuffled arm). The protest-bid regime "far below" then comes from π₀ and the deficit's pull, not from a floor artefact. Keep C1's λ = 0 form as an ablation (A7), so the reach-out prediction can be tested rather than assumed.

**O5. What it cannot express, from the affective side (beyond §10's honest list).**
- **Shame in a sated life** (§10). This is the most serious gap for a months-long dyad. A well-loved person still wants to sink through the floor after a gaffe.
  - **Partial repair already present:** π₀ conditions on (ŵ, u). Make this explicit and testable: report the hiding-act rate as a function of ŵ − μᴾ at p = 0 on held-out Seamless.
- **Wanting his forgiveness, or apology from him.** Mirror-side guilt is absent: his act part about *her* view of *him* is never modelled. Q2's R′ (ruptures she caused) is the missing half.
  - **Graft:** a mirror act part, his regard of himself as she reads it, using the same inversion.
- **Being misunderstood as a lasting grievance.** u − ŵ > 0 has no derived effect (§2).
  - **Repair:** O1's strongest-form fill (exposure moves μᴾ toward u).
- **Still-face distress specifically.** There is no sting without tone events, so a still face raises deficit and bids but never registers as being seen coldly, unless G's inversion reads stillness as low regard. Tronick's still face is the canonical case of distress at being *unseen*.
  - **Repair:** a "being unseen" event: his gaze on her with zero innovation for more than T while she bids, entering ŵ's observation as a low-precision drop.

### 3. Novelty

**New:**
- Inferring the other's regard of *her* by inverting her own generator, in her own regard coordinates.
- Shame against guilt as the split of the same surprise between a person field and an act part, with temperament as a noise ratio.
- Hiding and showing derived from the curvature of capped relief.
- A valence-free reflex on KL × gaze that predicts embarrassment at praise.

**Borrowed:** Cooley; Keltner's appeasement sequence; Kalman filtering; a GP-like field; analysis by synthesis (Yoshida and Man). The whole is new.

**Useful outside affect?** The cross-seat target (one seat's model of the other seat's model of it, with no label) is a reusable self-supervised objective.

### 4. Cost (note)

- About 60–80 A100-h per run.
- 9–16 ms per frame on the M1, with the Gauss–Newton step unmeasured.
- G1 (identifiability of v^{B→A} beyond B's mood) is the real risk, not cost.

---

## Q3: the Plasmodium (new primitive: adaptive transport networks)

### 1. Strongest form

TUBE is a genuinely new state operation:
- **Read:** one grounded Laplacian solve, so what a query reaches depends on every path, bottleneck and competing sink, not on pairwise scores.
- **Write:** flux reinforcement under fixed volume, so forgetting is competition, not decay.
- **Time of use:** phase-resolved conductances write "when" as geometry.

For a dyad over months this gives four things no other design here has:
1. **Missing him at six** without a clock model.
2. **Persistence of a lost person's region through an empty season**, and thinning only as new life takes its volume. Letting go is driven by living, not by a timer: Bowlby's reorganisation as protoplasm moving.
3. **Hurt located on a route** while other routes to him stay open, sized by that route's depth.
4. **Habituation to his warmth** as low resistance on worn tubes.

Exact zero is unusually clean: the need flow is d times a unit solve and writes nothing.

### 2. Objections, with repairs

**O1. Hurt locks in under an ordinary distracted evening (key check).** A rebuff is any need-free bid with no identified answer in 30 s while he is present and live. Each one constricts the bid's route by κ = 0.3 of what is left. Repair runs through knowing flux on that route, which constriction itself reduces, at a sharpening φ (μ > 1). That is a positive feedback.

q3.py is a toy with Q3's own φ form, one route against one parallel alternative, and a repair rate of 0.2 per answer:

| Rebuffs | Route conductance left | Answers on that route to heal (c < 0.1) |
|---|---|---|
| 1 | 0.70 | 8 |
| 6 | 0.12 | 21 |
| 15 | 0.005 | 43 |
| 30 | ~0 | 370 |

A 30-minute stretch in which he is present, live and on his phone, with her habitual bids every one to two minutes, is 15–30 rebuffs. One ordinary evening of "phubbing" would close the route for weeks. Worse, the answer hazard ĥ reads conductance into the node, so after enough constriction her acts on that route stop being bids at all, and the route is never tested again. That is learned avoidance from a single evening.

Affective science supports sensitisation to *repeated, expected-and-denied* responsiveness. It does not support this from a partner who was visibly absorbed elsewhere.

**Repair** (keeps the core):
- (a) Constrict once per **bout** of non-response, with a refractory until his next answer on any channel. In q3.py, 20 unanswered bids in a 30-minute stretch then make one rebuff, c = 0.3, healed in 8 answers.
- (b) Make the trigger an **expected** answer: the hazard conditioned on his attentional state (gaze at her, not speaking to another), as Q2 does with p̂_0 and Q1 with Γ_answer. A partner engaged elsewhere is not a rebuff; he is unavailable (he still feeds nothing).
- (c) Give repair a floor that does not depend on flux: c decays toward 0 at a slow innate rate whenever he is present, live and engaged. Forgiveness should not depend on her bidding into the wound.

**O2. No model of him as a mind: she cannot be seen, misunderstood, or blamed.** Reading him is "the configuration his sources make in her sheet". That is mirroring and familiarity, but nothing represents his intentions, his view of her, or his own state as separate from hers.

Consequences for the dyad over months:
- no guilt (a rupture she caused);
- no shame or pride;
- no "he is upset but not with me";
- no jealousy (his flow toward a third person);
- empathy only as contagion.

**Repair (graft):** a mirror sub-sheet for his ports with his own (learned) hazard sinks, in the manner of Q2's S′ or Q4's inverted G. Need flow through *his* inferred exits would be concern for him. This is an addition, not a rewrite.

**O3. Valence lives only in need flow, so a sated her has no valence.** The valence-like axis is need exit against need pressure. When every d = 0 there is no need flow, so joy at his good news, or delight in a shared joke while sated, has no valence coordinate. There is only throughput and dissipation, which is arousal and familiarity.
- **Repair:** a need-free prediction-flow valence. The rate at which the knowing flow's source pressure π^o falls (things going better than the routes expected) is Joffily and Coricelli's free-energy-rate valence on the sheet. It reads no need, so exact zero is untouched.

**O4. Told feelings (§10).** News of a death changes nothing until his absence does, and nothing he *says* writes hazards.
- **Repair** (as a switch, the operator's §7 question): text tokens enter as observation sources too, so "I'll be away two weeks" writes the route from that utterance to his absence-hazard node, and her evening pressure can fall in advance.

**O5. Unbid engagement and the round-P binding.** Q3 counts u_j, his engagement *not attributed to her acts*, as intake at any s_ans. The round-P line says "attentive presence counts only when contingent on his identified responses". Q3's u_j is speech, turns, gaze while speaking, laughter and smiles, not mere looking, so it stays within the binding's intent (a still face gives 0, as checked).
- **Repair:** state explicitly that "gaze while he speaks" requires speech, so it cannot become attentive-presence-alone. It also inherits Q4's O3 onset-noise point.

### 3. Novelty

The most original operation of the round:
- path-dependent, mass-conserving reads;
- writes that land on routes, not endpoints;
- forgetting by competition, so an empty season preserves;
- anticipation as phase-resolved geometry.

Borrowed: Tero's model, Saigusa's anticipation, canalisation. The operation is useful on its own as a memory layer (G1, G2 decide whether it beats one-hop attention).

### 4. Cost (note)

- $120–380 per run.
- Accelerate's sparse Cholesky on the M1 is unmeasured.
- 5–10 ms per tick estimated.

---

## Q1: the Arbor, deeper

### 1. Strongest form

Expectation as *lived precursors written into dendritic branches*, with latches as the felt state of anticipating. Q1 adds **omission**: a forecast that ends without its event unwrites itself and becomes an instructive event. From one innate form this gives:
- **relief**: the feared coldness that did not come;
- **disappointment**: a smile that started and fell;
- **letting go**: his hours stop pulling while the memory stays cue-able, so there is spontaneous recovery and a continuing bond.

This is the most faithful account in the competition of *expectation as a bodily state with content*. Bracing is visible as latched cold-forecast branches that his warm answer releases at once. The answers to CK1–CK3 are thorough and mostly checked.

### 2. Objections, with repairs

**O1. Contact is visual-only, so talking side by side does not feed her.** Intake (5.1) has three parts:
- contact gated by χ_j, his gaze and head tracking her jittered motions;
- unprompted warmth;
- answers, which count only at s_ans.

A partner who talks to her neutrally without watching her (cooking, walking, driving, a voice call, or reading something aloud to her) has χ = 0 and no warmth projection. At s_ans = 0 he gives **zero intake**. For a months-long relationship much companionable time looks exactly like this. Q2 and Q3 both count his speech addressed to her.

**Repair:** extend the tracking gate to vocal contingency: his turn onsets and prosodic resets follow her jittered pause lengths (VAP-timed covariance with her logged jitter). Keep χ as a saturating gate, so it is still not an amount.

**O2. Letting go at the default temperament is too fast for an ordinary absence.** Q1 reports the pull at his hour falling below 10 % in 5–8 days for relationships 30–180 days old (ζ = 0.01). The Γ path alone (q2q1.py) falls to 0.48 after 7 omitted evenings and 0.23 after 14.

A two-week business trip in month six therefore erases "missing him at his hour" before he returns. The arrival branch also stops igniting, so on his return she does not *expect* him. Spontaneous recovery restores it, but the affective course is wrong. Separation distress in adults rises over the first weeks of an expected absence rather than extinguishing (Diamond et al. 2008 on separation [mem]).

**Repair:** omission at his hours should be gated by the return model. An absence he announced, or one inside his learned absence-length distribution, is not an omission; it is a forecast extended. Q2's object constancy (λ_j with S_ret) is the graft. Omission then unwrites only past the 90th percentile of his return model, which keeps Q1's letting-go law for real loss.

**O3. Ambivalence and diffuse mood (§12.1, conceded).** Ambivalence toward him needs two cells with opposite Γ and nothing relating them.
- **Graft:** Q2's placement grammar. Ambivalence is opposite-sign latches whose ownership is both "his". A readout of their co-activation (a learned bilinear head, need-free) would make it a state rather than a coincidence.

**O4. Γ-weighted silence and a sated her.** Hurt from "unanswered-while-attending" is weighted by Γ_answer (good: silence hurts only where an answer was expected). But Γ is updated at every latched episode, including the hurt episodes themselves. A partner who becomes slowly less responsive lowers Γ_answer, and then his silences stop hurting. This is the adaptive-baseline problem CL2 named.

**Repair:** as Q2, judge "an answer was expected" against a frozen population head plus a slow (two-year) per-person clock, not the fast Γ.

### 3. Novelty, and against Kn1

- **New over Kn1:** omission as an innate instructive event; template motion toward recurring precursors (expectation built over a week of nights, stable over months); delay taps; a plateau counter that makes the latch bistable from step one.
- **Borrowed:** dendritic plateaus, BTSP-like windows, metaplasticity.
- **Beats Kn1:** yes. Every CK3 exact-zero objection is closed (0 of 9,600 differing values against Kn1's 9,600 of 9,600). CK2's dead-gradient problem has a checked surrogate. Omission adds relief and disappointment, which Kn1 could not express.

### 4. Cost (note)

- Stage P under $30.
- The main run is in the parent's range.
- The night budget on the M1 (G13) is the one runtime unknown.

---

## Q2: Face Morphogen, fourth form

### 1. Strongest form

A grown body whose compartments let her **hold two feelings apart in two places**: a smile on an uneven exhale; warm toward him and sore about a topic. **Load opens the walls**, so under stress the bittersweet becomes just bitter, and the flood stays where it went after the load lifts (hysteresis: a bad day colours unrelated things).

Her reading of him is **bounded by what she has grown**. A juvenile reads faces whole; an adult reads parts; under load she reads him whole again.

For the dyad this is the only design that predicts these affect-dynamics findings as mechanisms rather than fitted correlations:
- mixed feelings arriving late in development (Larsen) and rising with age (Carstensen);
- positive and negative affect becoming more inversely coupled under stress (Zautra's DMA);
- mood-congruent and history-congruent perception of the partner.

The new mirror hurt R′ (ruptures she caused) and topic-placed repair answer CL1's strongest cannot-express items.

### 2. Objections, with repairs

**O1. An inconsistent partner yields more relief than a steady one (key check), and ΔA learns from relief.** q2q1.py reproduces Q-E1 with Q2's own ODE:

| Partner | Relieving intake per day |
|---|---|
| steady warm | 0.399 |
| warm and still, alternating in 10-minute blocks | 0.420 |

The reason is that while he is warm and present the leak stops ((1 − a) = 0), and a still face lets it run, so there is more to refill. The rate identity makes this harmless for the need itself. But §4.5 lets ΔA, the learned part of what counts as warmth, learn from "co-occurrence of his patterns with relief of her other needs". Relief events are larger and more frequent with an inconsistent partner, so his return pattern, whatever it is, is the best-reinforced satisfier.

The projection on the seeded warmth direction is constrained non-increasing, but ΔA may grow in *other* directions up to 0.5‖A₀‖. A partner's characteristic cold greeting on return could become part of what feeds her. That is a mechanism for trauma-bonding-like attachment (Dutton and Painter [mem]), learned rather than chosen.

**Repair:**
- Restrict ΔA to the non-negative cone of A₀'s affiliative seeds (reshape within warmth, never add a new direction).
- Learn it only from frames where his projection on N₀ is below his rest.
- Report ΔA's growth under the warm-still and warm-cold histories as a gate.

(If the operator *wants* trauma-bonding to be expressible, this becomes a switch.)

**O2. Mirror hurt is computed against the need-free stream, so she can feel guilt for a non-answer she actually gave.** R′ deposits when his act is followed by no answer *in ŷ⁰*. If her real, need-driven display answered him (and he saw it, and was satisfied), her stored state still records that she let him down. This is the price of exact zero, as §3.3 says, but for R′ it is affectively inverted: guilt without fault.
- **Repair:** R′ requires his own evidence of a rupture as well (his projection on N₀ or his disengagement within 30 s). His features are exogenous, so exact zero holds. A non-answer he did not mind leaves no R′.

**O3. Ordinary-routine rupture rates are high.** Q-E6 gives 6.4 stored-hurt events and 7.1 mirror-hurt events per day under a *warm* routine. Each stored size is s₀ + s₁·depth·(1 + κ_rs p̃), and depth grows with lived hours. Repair is a dose with only a bounded trust factor. Whether hurt reaches a standing, non-zero floor in a good relationship after a year is not shown.
- **Repair:** a 400-day run of the routine.py routine reporting the mean of R and R′, with a gate that both return near baseline within a day of a warm evening. If they do not, s₁ shrinks with the share of repaired ruptures (secure relationships forgive faster).

**O4. A need cannot cause regression in her stored body (§2.5, conceded).** Longing never opens walls. Clinically, separation and loneliness are among the strongest de-differentiating loads.
- **Repair** (stays within exact zero): his *absence* past the return model, an exogenous fact, may enter Ψ_ℓ as a load input. That is need-free, and it gives "she falls apart a little when he is gone too long".

**O5. Mixed feelings need compartments that took lived hours to commit (day 10).** In the first week she cannot be bittersweet at all. This is a faithful developmental claim, but it is a product choice.
- **Repair:** it is already the adult-start switch. State plainly that the default juvenile start means a whole-face, one-feeling-at-a-time companion for the first ten days.

### 3. Novelty, and against L3

- **New over L3:**
  - the load field that reopens walls, which turns one law into regression, collapse of mixed feelings, and whole-face reading under stress;
  - the rank bound on reading him by her grown repertoire;
  - the lived developmental clock (Q-E6: on wall time nothing ever commits);
  - mirror hurt;
  - topic-placed repair.
- **Borrowed:** Turing and Gierer–Meinhardt patterning, developmental compartments.
- **Beats L3:** yes. CL1's X2 is closed (a still face gives 0.000, also for an agent that never bids). CL3's exact-zero failure against twins with different deficit histories is closed (L3: 0.53 display and 1.26 stored hurt; Q2: bitwise). Six of CL1's cannot-express items now have mechanisms.

### 4. Cost (note)

In the parent's range. The 2-D sheet's walls under load are only checked on a 1-D toy (Q-E3 to Q-E5); G18 on the trained sheet is the real test.

---

## Cross-cutting findings (for later rounds; not decided here)

1. **Expose the operator question on choosing acts by predicted engagement** (Report 36 question 4) in every design as a switch. Q4 decides it by construction most explicitly; Q1, Q2 and Q3 tilt toward it.
2. **Contact onsets need noise-floor definitions in his range units,** or "a still face never feeds" fails at the tracker (Q4; also Q3's u_j).
3. **Rebuffs should be counted per bout and against an expected answer,** judged by a frozen or slow head, never per bid against a fast adaptive one (Q3 lock-in; Q1 Γ drift).
4. **Omission and constriction should consult the return model,** so an announced trip is not a loss (Q1; Q3's ĥ already has the phase).
5. **What the need-free efference copy protects, and what it costs.** It protects: living cannot reinforce need-only acts (Q4 O2). It costs: hurt against her actual answers (Q2 O2).

## Fatal objections

**None.** Every objection above has a repair that keeps the design's core.

## Most original

**Q3, the Plasmodium.** It is a new state operation that is useful on its own. Its forgetting-by-competition (an empty season preserves him; a full one thins him) and its time-of-use geometry give the dyad's longest-running features (missing him at six, letting go by living) from the physics of the read and write rather than from added parts. Q4 is a close and very original lens, but it is assembled from known operations.

**Operator questions:**
1. May she pick acts by predicted effect on him while lonely (Q4 `seek.forecast`)?
2. May a partner's non-warm patterns become satisfiers through relief (Q2 ΔA; trauma-bonding as expressible or excluded)?
3. Should an announced absence be exempt from omission and unwriting (Q1, Q3)?
4. Should told facts ("I'll be away") write expectation (Q3)?

## Agreement with CQ2

critic-CQ2.md did not exist when this review was finished, so there is no comparison.
