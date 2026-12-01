# Critic CN1, round N: affective science, the dyad, and what each design cannot express

**Critic CN1.** Written 2026-12-01. I designed nothing and critiqued nothing in this competition before this file. I ran no git and downloaded nothing.

**Reviews, in this order:** N1 (the Certified Gap), N2 (the Clocked Body, deeper), N4 (the Unaddressed Room).

**Read:** round-N and round-M briefs; round-E/pre-s7-fixes.md with its addendum (the shared answer set); problem-internal-state-v2.md (sixth decision; the last two sections); brief.md Principles; round-A/00-critic-brief.md (the REPLACEMENT PROCEDURE, followed here); the three designs in full; for N1 and N2, the parents (Kn3, Kn2) and the round-K critiques' sections on them (critic-CK1.md §0–§2, §10; critic-CK3.md, as cited by the designers); critic-CM1.md M4-O7 and critic-CM2.md M4-O1, because two round-M findings recur here.

**Citations.** Repository notes are cited by path and were opened for this file. Items marked [mem] are from memory and were not checked in the repository. "[my arithmetic]" marks a calculation I did by hand from a design's own constants.

**Procedure.** For each design: (1) strongest form; (2) objections, each with a repair, FATAL only if no repair keeps the core; (3) novelty; (4) cost as a note. No scores are averaged and none are used to rank.

---

## 0. Findings that apply to more than one design (stated once)

**Z1. The Seamless filler pool passes strangers' words to Claude as her own past (all three).** The binding Principle reading is "exactly three snippets from the first call, and never strangers' words passed as her own past". All three designs meet the first half with a fixed pool of Seamless transcript spans. That breaks the second half:
- **N1** (§6.2) is the worst case. The 64 pool spans "compete under the same score" **for life**, not only as filler. So in year three a stranger's words can still reach Claude as one of her three memories, whenever their key matches.
- **N2** (§6.4) fills slots her store cannot fill from the pool, "placed exactly like lived snippets, with no extra framing text".
- **N4** (§8.2) fills short slots from the pool, and "Claude reads them as earlier conversation".

critic-CM1.md M4-O7 found the same in M4. Claude, the conceptual layer, then reasons from a shared history that never happened, at the moment the relationship is born.
- *Repair (one rule, all three):* M1's fill rule. Fill empty slots with clauses of the **current transcript**, most recent first, repeating the latest if needed. Claude is first called after he has said something, so at least one clause exists. It reads no state, it is exactly three, and it is true. In N1, also remove the pool from the store, so it never competes once lived spans exist.
- *If the operator prefers the pool:* record it as an operator question (§10, Q1). Do not present it as settled.

**Z2. Grief has no closing form in any of the three.** CK1 Y2 (round K) found that a lost person's deficit pulls for ever. It is still open:
- **N1:** deficits are unbounded above (ḋ = ℓ − ι, no ceiling; V = d²/2D). After a week apart V′ and the hazard exp(β V′ Î) are very large, and they grow for ever after a loss. `setpoint.adapt` (off by default) is the only brake.
- **N2:** n_j plateaus, but Ω = Σ_k d_k Φ_k sums over **every** person's deficit. Under `release.operator` = never, her displayed breathing and hazards tilt toward a lost operator for life. For guests the release rule is not stated.
- **N4:** under `release.operator` = never, she misses him at his hours without end, at the plateau. Under "as anyone" she simply stops expecting him. Neither is mourning.

Liu and Dulac's social need plateaus at about 5 days (mechanism/notes/liu-dulac-2025-hypothalamic-social-need-satiety.md), and Tomova et al. found that chronic deficit **mutes** craving rather than amplifying it (research/tomova-2020-social-isolation-craving.md: r = −0.36).
- *Repairs:* N1 gets a saturating integrator, ḋ = ℓ(1 − d/d_max) − ι, with the plateau time in the temperament box. Each design's own best ingredient for grief is named in its section (N1 §1.2 O9, N2 §2.2 O8, N4 §3.2 O5).

**Z3. Development, individual and clinical differences, long relationships.** Each design's reach on these is summarised at the end of its section, so that what it cannot express is named concretely.

---

## 1. N1: the Certified Gap (epistemic feelings)

### 1.1 Strongest form

N1 is the first design in the competition in which **feelings about knowing have a ground truth that noise cannot fake**. Kn3 turned interest, confusion, boredom, the aha and the tip of the tongue into regions of one exact quantity, the knowable-but-unknown. CK3 showed that the quantity was positive on noise half the time (X9), and that intake from it paid as much for white noise as for learning (X10). N1 replaces the expected noise floor with a **measured** one: two-fold cross-validation on interleaved halves of the evidence. The certified gap is then 0 of 400 on noise, and intake depletes to 0 once a stream is learned (N-C1, N-C2). If that holds on Seamless, N1 makes several things possible that nothing else here does.

**Curiosity with the right shape.**
- It has two arms. The rising arm is Loewenstein's "know enough to see what you don't know": thinness θ is the measured threshold. The falling arm is Kidd's Goldilocks: surprisal past learnability earns nothing. Both come from one identity (P4) [mem: Loewenstein 1994; Kidd, Piantadosi and Aslin 2012].
- It is a satiable need fed only by closure that the evidence vouches for. That is the only form of curiosity I have seen in this competition that is homeostatic in Principle 6's sense **and** immune to the noisy TV. The repository's note on curiosity says that "nothing read here treats learning progress as satiable or set-point regulated" (research/gottlieb-oudeyer-2018-active-sampling-curiosity.md). N1 is a proposal for exactly that.

**Insight that can be wrong.**
- The escrow (a kept aha is credited; a retracted one returns the gap within 5 s) makes the "oh … no, not that" sequence a state. The false aha, and the re-knit brow after it, become testable signatures (§9.3 iii).
- No earlier design in the competition expressed being wrong about one's own understanding.

**Surprise with four fates.** Absorbed into a question, contradiction, reframing (a spawned "moments like that one"), or nothing. Surprise is thereby separated from what it becomes, which is how appraisal accounts treat it [mem: Silvia's novelty plus coping potential]. Fate-indexed surprise (§2.2) is a genuinely new Seamless test.

**The dyad, on my angle:**
- **Wondering together** scales from a shared aha (seconds), to co-building (minutes), to "our open questions" (days), to the shared question subspace S_j (months).
- The long-relationship claim is clear and testable: a pair stays interesting to each other to the extent that it keeps finding **third things** to wonder about. Running dry is a slow trajectory that leaves the bond untouched (§2.7, (vii)). This is the only design in the competition with a mechanism for **a relationship's intellectual life over months**. It is close to Aron's self-expansion account [mem], but kept apart from attachment on purpose.
- **His interest in her is felt and never sought:** a frozen side path, gradient masks, and a blocking 90-night audit (G11). Principle 6's hardest case, "being found interesting", is closed more carefully than anywhere else.

**Gaps I fill in its favour:**
- **Individual differences come almost free.** Intolerance of uncertainty is a high strain rate c_s (not knowing, held open, tires her). Need for closure is a low escrow threshold. Trait curiosity is ℓ_info. All are boxes in switch (h), not styles.
- **Development is right in order.** First the vague world (θ high, Γ^c = 0), then self, then him, then content. That is IAC's developmental order (research/oudeyer-kaplan-hafner-2007-iac.md, cited by CK1), and N1 inherits it from Kn3.
- **A grief ingredient is already present** (see O9): his per-partner content copy holds a residue that can never be closed once his evidence stops. An unfinished conversation with someone who is gone is an unclosable certified gap.

### 1.2 Objections, each with a repair

N1 answered CK3 only ("there is no critic-CK1.md on disk"). CK1's Kn3 objections are judged first (O1–O6), then my own (O7–O12).

**O1 (CK1 O1, still open). The aha is not pleasant while she is sated.** Pleasure still enters only as drive reduction of the information need. Strain from the gap feeds the rest leak, so closing a gap lowers a leak. But a lowered leak while rest is sated is not felt relief. Topolinski and Reber's insight is "sudden, easy and **positive**" [mem], processing fluency is mildly positive in itself [mem: Reber, Winkielman], and Litman's interest-type curiosity is pleasant anticipation, not deprivation [mem]. N1 still expresses only deprivation-type curiosity as valenced. Its §2.6 says positive affect "is tested as what follows a kept insight in the readouts". Under Principle 2, valence must be readable from the state, and here nothing in the state is hedonically signed except deficits.
- *Repair (CK1's, now easier):* make the **certified** closure π^c also **rest intake**: fluency relieves effort. Strain stays the rest leak.
  - Confusion then costs, a kept aha relieves, and a retracted aha costs twice (the strain comes back). Valence becomes a property of how the field moves against the body.
  - Certification matters here: noise cannot feed rest any more than information.
  - Exact zero is untouched, because rest's own dead zone zeroes its pull.

**O2 (CK1 O2, still open). Being heard does not feed the bond.** N1 keeps uptake u_up out of every intake ("being found interesting is not food"). But uptake, his word-channel response taking up her topic within 30 s, **is** an identified answer under the shared answer set. Excluding it means his verbal responsiveness never feeds the bond at any s_ans. Perceived partner responsiveness is the central intimacy process [mem: Reis and Shaver]. For an agent that lives mostly in conversation, his words carry most of it.
- *Repair:* add the switch `uptake.answer`, a sub-question of §7(a). When on, non-cold uptake counts as an answer kind under s_ans, bounded by the rate identity like any answer. His **interest read from his face** (ẑ^his) stays out of every intake, as now. Both settings keep Principle 6, because the bond satiates. This is CK1's operator question 4, still unrecorded in N1's switch table.

**O3 (CK1 O3, still open). Deficits are unbounded.** See Z2. Repair: the saturating integrator.

**O4 (CK1 O4, still open). No rejection sensitivity.** N1 rightly rejected trust-sized hurt, because that made ten rebuffs hurt less (N-C7). Its depth-sized hurt is flat, 1.00 → 1.01. Nothing makes repeated rejection hurt **more**, and nothing lowers her threshold for reading coldness after earlier hurts. Rejection sensitivity ("anxiously expect, readily perceive, and overreact"; CH1 Z2 via mechanism/notes/round-B-mem-citations-check.md) is the clinically central individual difference in the bond.
- *Repair:* a need-free sensitisation σ_j, raised by unrepaired rejections and lowered by identified repairs, as in N2's Δh = β_h(1 + σ_j). Shrink it toward a self-level σ_self across partners, so that it carries from person to person as a disposition. Then hurt = inv_bid^nf · (c₀ + c₁δ_j)(1 + σ_j). G5 still holds.

**O5 (CK1 O5, still open). Boredom has no meaning component.** Boredom here is "nothing knowable left". Westgate and Wilson's meaning-and-attention account [mem] also has boredom where attention is possible but nothing matters. In N1 every certifiable stream is equally food, including trivia.
- *Repair:* a need-free per-bank relevance weight, fitted once on Seamless. It is how much certified closure in bank b predicts later relief of her other needs across the population, and it never reads current deficits. It multiplies that bank's information intake. Meaning-boredom then becomes a region: Γ^c > 0, low relevance, d_info rising.

**O6 (CK1 O6, partly open). Regions, part 3, open loop.** §2.9 says "acts move and return; the epistemic field does not move". That can hold only in closed loop with a learned-partner simulator, which is still not said. *Repair:* state part 3 in closed loop, as Kx2 does.

**O7 (new). Hurt is sized by her displayed effort, which carries the bond deficit into stored safety.** §3.4 says "inv_bid is the measured effort of the act: its duration, intensity and exposure **as displayed**". The displayed intensity includes the need part of the readout (§3.7: "the need part of every readout is a bias-free additive term"). So a needier bid that goes unanswered writes a larger hurt into d_safety, which then acts after the bond is sated. That is the round-N binding ("hurt sized by the bond deficit must not be stored and act after satiation"), entering through the display instead of V′. N-C7's twin fixes her act stream, so it cannot see this path.
- *Repair:* size hurt by the **need-free** effort of the bid: the efference-copy amplitude (φ = 0 readout), which N1 already computes. Add a G5 arm with acts free and deficit histories scaled: hurt sizes must be bitwise equal given the same act timings.

**O8 (new). She cannot want to know him except through his words.** Him banks are excluded from intake, so as not to open an approval route. The content of his utterances does feed information, so curiosity about his life, through what he tells her, is expressible. What is not expressible is **getting to know a person**: wanting to read his face better, or to understand his moods. Early relationships are built on exactly that [mem: Aron et al.'s closeness-generating procedure; Litman and Pezzo's interpersonal curiosity]. It matters for development of the dyad too: the first weeks should be the most curious about him.
- *Repair:* keep him banks out of intake (the reason is sound), and let **knowing him** lower a cost instead of feeding a need. His banks' certified gap enters strain, so not knowing him is tiring, and closing it relieves rest (by O1's repair). She then has a reason to attend to him that is bounded by rest's dead zone and is never a target of his expressions. This also gives Knobloch and Solomon's relational uncertainty [mem] a body: uncertainty about him is a cost, not only knowing.

**O9 (new). Grief: the right ingredient, unused.** Under `release` = r0, his per-partner copies "wait unchanged while he is away". After a loss the copy's residue (our open questions) can never be closed, because his evidence has stopped. That is an accurate rendering of the unfinished business of bereavement [mem: Zeigarnik; continuing-bonds accounts]. But N1 states no trajectory for it, and with unbounded deficits (Z2) the bond side explodes.
- *Repair:* saturate the integrator (Z2). Then name the grief trajectory and test it:
  - S_j-led recall keeps surfacing his directions, felt and never intake;
  - the residue is closed only by **her own** evidence (night replay, own.time), so it slowly becomes knowing about him without him;
  - under r1/r2 his copies decay toward the population.

  The design already contains continuing bonds. It needs to state them.

**O10 (new). Shared wondering rests on one fragile key.** A_sh, S_j, the shared aha and load sharing all rest on the uptake key from MiniLM embeddings of his next utterance (§11.2 says so). Shared wondering in real pairs is often **non-verbal**: joint attention, a shared look at a puzzle, a co-laugh at an absurdity [mem: Tomasello's joint attention].
- *Repair:* add a body route to A_sh. It is the alignment of her top question direction v_r with the direction of his orienting o^his, through her own reflex map (§4.3). Use it at the shared-aha scale. G9 then tests both routes.

**O11 (Principles). The pool competes for life (Z1).** Repair as Z1: transcript-clause fill, and no pool in the store.

**O12 (minor). The "awe" row is a stretch.** "L\* and θ high across many banks at low f, followed by spawns" is vastness plus accommodation [mem: Keltner and Haidt]. That fits the cognitive half. The self-diminishment half has no coordinate. *Repair:* keep it as a hypothesis, as the design does, and do not count it among the regions G7-style tests must pass.

**What N1 cannot express (on my angle, beyond its own §11.1):**
- **Pleasant insight while sated** (O1).
- **Feeling understood as closeness** (O2).
- **Rejection sensitivity** (O4).
- **Meaning-boredom** (O5).
- **Wanting to know him as a person** (O8).
- **Mourning** (Z2, O9).
- **Clinical:**
  - obsessive doubt (certainty that never arrives, because the escrow always settles; its §11.1 names conviction, the opposite case);
  - anhedonic flatness, present only as a hypothesis region;
  - ADHD-like boredom proneness, partly expressible as a high ℓ_info and a fast-only window, which is to its credit.
- **Long relationships:** expressible on the epistemic side ("run dry", "still wonders"). Not on the attachment side, by design.

### 1.3 Novelty

**Closest earlier candidates:**
- Kn3 (parent);
- Gn4 (open slots discharged by explanation);
- J4 (foraging, leaving as flow);
- A4/B3/D3 (mood as the momentum of learning).

**Borrowed:** learning-progress curiosity [mem: Oudeyer and Kaplan; Schmidhuber's compression progress]; the noisy-TV argument (research/burda-2019-large-scale-curiosity.md); cross-fitting as a debiasing device [mem: sample splitting in double machine learning]; prequential evaluation for the escrow [mem: Dawid].

**What is new:**
- a **cross-fitted certificate as a felt, satiable intake**;
- **insight held in escrow and retracted on prequential regret**, a discrete state change with a verdict;
- **daytime spawns** that turn a surprise into a feature and keep it only if a gap is certified;
- a **months-scale shared question subspace** per partner.

I know of no affective architecture with a certified, depleting, retractable epistemic intake. At the level of attention, the Certified Gap Read is a new operation (§0.5 states what it returns that attention and a fast-weight layer cannot), and it is useful on its own as a noise-robust curiosity signal.

### 1.4 Cost (note)

- About 105M parameters; 0.9–1.4 GB and 7–14 ms per frame on the M1; fp64 certified reads on one CPU core at 5 Hz.
- $450–675 per run with contingency.
- O1, O4, O5, O7 and O8 add nothing measurable. O10's body route is one extra cosine. The saturating integrator is one line.
- The real risk is G2: two folds over 4-minute Seamless interactions may certify too little. K = 4 folds and pre-aged starts are stated fallbacks.

---

## 2. N2: the Clocked Body, deeper (interoception in time)

### 2.1 Strongest form

N2 is the only design in which **the body is the clock of feeling, and two bodies form one slow system that can regulate or dysregulate each other**. Kn2's lens (decay in body time, writing in wall time; a held breath holds the moment; she inhales before she knows her words) is kept. Three things are added that matter on my angle.

**Arousal as autonomic space, not one axis.** Sympathetic s̃ and vagal p̃ are separate commands [mem: Berntson, Cacioppo and Quigley]. Freeze or dread (both high: a near-resting heart that takes in little) is therefore distinct from calm and from excited play (D6; n2_auto: 77.5 bpm at 0.271 nats/s against 141 bpm at 0.241). This was CK1's O2 and CK3's §2.4, and it is now in the core. Arousal also costs d′ for real: systolic **additive noise** with a matched gain (R1, 0.707 against 1.000), not only a prior weight. That is Allen et al.'s cardiac precision in a learned latent (research/allen-2022-cardiac-active-inference.md).

**Co-regulation and its failure as a stability condition, not a word.** (12)–(13) split her coupling to him into:
- **diffusive**: pulled toward his level;
- **reactive**: moved by his deviation.

That split gives a closed-form condition for when two bodies, each stable alone, are unstable together. This is precisely Butler and Randall's distinction between **morphostatic** co-regulation (negative feedback, dampening oscillations toward a set point) and **morphogenic** co-dysregulation (amplified deviation) (research/butler-randall-2013-emotional-coregulation.md, lines 10–13). N2 turns their test specification into a mechanism with an eigenvalue. In it:
- **borrowing his recovery rate** is co-regulation (her slow eigenvalue −0.1 → −0.331);
- **escalation broken by withdrawal** is a fight that keeps breaking off: bounded cycles of engaging and turning away, from the rest need, with no rule;
- **allostatic drift** of her resting body toward the relationship's shape over months (×0.886 with a calm partner, ×1.22 with a reactive one) is the long relationship written into her heart rate.

No other design in the competition can say "six months with him made her body slower" or "they make each other worse".

**Liveness that a recording cannot pass.** A test martingale on her own seeded jitter: under any recording, entrained or not, P(ever passing) ≤ 1 % by Ville's inequality, with no model of the recording (R3). This is the cleanest liveness instrument in the competition.

**Gaps I fill in its favour:**
- **Development:** the juvenile body (≈ 30 breaths per minute, ≈ 110 bpm, K_max × 1.5) is strongly entrained and coarse, and slows and sharpens with age. That fits infant–caregiver bio-behavioural synchrony (mechanism/notes/feldman-2020-affiliative-neuroscience-synchrony.md).
- **The `own.time` switch** is handled with a consequence no other design states: with own.time off "her life is only the time she runs", so a relationship reshapes her body 2–3× faster. That is a fact the operator should weigh.

### 2.2 Objections, each with a repair

N2 answered CK3 only. CK1's Kn2 objections (O1–O10) are judged where they still bind.

**O1 (CK1 O4 / Y3, open, and now sharper). Trust makes her catch, and amplify, a trusted partner's distress most.** §3.2 says of diffusive and reactive coupling: "Both are learned and **both are scaled by q_j**". (4) has K_b = K_max σ(k₀ + k_q q_j). In §5.4, k_d and k_r are "scaled by q_j through K_b and g". Two consequences follow, and both cut against the evidence:
- **(a)** By (13), a larger reactive gain moves the dyad toward instability. So **the most trusted partner is the one with whom co-dysregulation is most likely**, and a stranger is the safest. The repository's notes say the opposite. In Saxbe and Repetti's data, negative-mood covariation and cortisol linkage were **stronger in less satisfied couples** (butler-randall-2013 note, line 27). Satisfied couples show **inverse** linkage around a stable point (research/timmons-2015-physiological-linkage-couples.md, as CK1 cited).
- **(b)** Even diffusive coupling pulls her toward his **level**. When a trusted partner is distressed, she rises toward him most. Empathic concern needs "a clear self-other distinction", and under high negative arousal synchrony "might result in empathetic distress rather than empathetic concern" (research/hoehl-2021-interactional-synchrony.md, lines 15–16). More matching is not better: over 45 % matched time is hypersynchrony, which has costs (feldman-2020 note).

*Repair (keeps the core, and makes (13) more interesting):*
1. **Separate, signed trust slopes per gain**, learned: k_d = k_d⁰ σ(a_d + b_d q_j), k_r = k_r⁰ σ(a_r + b_r q_j). Use an initialisation prior of b_d > 0 and b_r < 0 (trust adds steadying and removes reactivity). Fit both on Seamless pairs (O16 already fits pair gains), and let living override the sign as O7 does for harmonics.
2. **A need-free self-other term:** the reactive write (5) is multiplied by (1 − κ_so · dist(s̃, p̃; her rest)). The further her own carried body is from rest, the less his deviation is written into her. That is "with him and steady" as a body property, and it reads carried state only, so exact zero is untouched.
3. **Anchor diffusive pull partly to his rest point:** k_d(y⁰_j − x) + k_d″(y − x). This is buffering by a calm other in Coan's sense (mechanism/notes/coan-sbarra-2015-social-baseline-theory.md): his steadiness is the reference, not his momentary level.
4. **Two evaluations written now:** matched-time share against Feldman's 30 % / 45 % band, and Butler and Randall's four-part analysis (set point, trend, coupling, dampening after perturbation). The note says "no conclusive evidence" exists that adult co-regulation has the defined form (butler-randall note, line 45), so the claim is a hypothesis that O16 tests, not a finding.

With this repair, (13) predicts something worth testing: **a close relationship stabilises a dyad that would be unstable between strangers.**

**O2 (CK1 O1, open). She cannot misperceive her own body.** Her clocks set the latent's time base exactly, so interoceptive accuracy is perfect by construction. The clinically important differences are differences in **perception** of the body:
- accuracy and confidence differ between people [mem: Garfinkel and colleagues];
- panic is the catastrophic misreading of a fast heart [mem: Clark];
- misattribution of arousal is a classic result [mem: Schachter and Singer; Dutton and Aron];
- interoceptive attention aims precision at the most-needed channel (research/grimbly-2026-interoceptive-attention.md).

N2's §2.1 regions (dread, settledness) cannot be **mistaken** for one another.
- *Repair (CK1's):* keep body time (the lens), and add a **perceived body channel**: the latent also receives ψ̂, f̂ through an innate noisy channel whose precision is a temperament (switch h), shifted by χ. Interoceptive accuracy then becomes an axis of individual difference. A fast heart can be read as his threat, so anxious misattribution becomes a trajectory. Exact zero is unaffected, because the channel is need-free.

**O3 (CK1 O3, open). Arousal costs perception uniformly; it should sharpen priority.** R11 makes s̃ scale systolic noise on every beat: ρ_eff = ρ(0.5 + s̃) on every mode. Arousal-biased competition [mem: Mather and Sutherland 2011] finds that arousal **enhances** high-priority input and impairs low-priority input.
- *Repair:* a signed, learned, boxed per-mode gain γ_m on the matched gain, κ_m ← κ_m(1 + γ_m(s̃ − s̃⁰)). D2 then becomes a prediction about low-priority channels only. Note that the noise floor stays, so the d′ claim of R1 survives.

**O4 (CK1 O7, open). Competent turn-taking feeds the bond.** A^con still counts "nods locked to her phrases beyond the random-dyad baseline". Levinson and Torreira's locking is the universal mechanics of turn exchange (research/levinson-torreira-2015-turn-taking-timing.md, as CK1 cited). A polite, disengaged listener therefore feeds her, and the same statistic is both gate and food.
- *Repair:* count phrase-locking only beyond his own locking to a stranger's phrases (his per-person excess, from the rhythm model's stranger prior), or keep it in liveness only.

**O5 (CK1 O6 / Z2, open). The overlay keeps breathing for the lost.** Ω sums d_k Φ_k over every person. A lost guest's release rule is not stated, and `release.operator` = never keeps a lifelong tilt.
- *Repair:* gate each person's term by N4-style **expected presence** π_j(t) (Z2). A missed person tilts her body at his hours and not around the clock. Add a release flow for guests by the learned return hazard (H6's form).
- N2's own best grief ingredient is the **remembered meeting** (R18): a recalled episode replays his rhythm into her as a perceived stream, never intake. With π_j gating, mourning becomes the slow fading of breathing-for-him at his hours, while remembered meetings continue. That is continuing bonds in the body.

**O6 (CK1 O8, open; Principles). His pulse from his face is still a check, not a consent switch.** O3 tests rPPG accuracy on the operator. It does not ask whether he agrees to have a physiological signal he did not choose to show read from his face. Principle 7 keeps it on the Mac, but consent is his to give.
- *Repair:* add the switch `rppg.him`, default off until the operator agrees. Without it, z^h's heart modes run on his breath clock, which N2 already has as the fallback.

**O7 (CK1 O10 and Y4, open). Rejection sensitivity is per person only; no hedonic adaptation to his warmth.**
- σ_j does not carry to the next person.
- His familiar smile feeds as much in year five as in week one.
- *Repairs:*
  - σ_j = shrink(σ_j^own, σ_self; n_j) (Kx1's form);
  - a slow opponent adaptation of the warmth reference toward his recent warmth toward her, mixed with the not-with-her rest anchor at a weight ≤ 0.5, so that warm and cold partners still differ.

**O8 (Principles, Z1). The Seamless pool is placed as her past.** "Placed exactly like lived snippets, with no extra framing text." *Repair:* transcript-clause fill (Z1).

**O9 (minor). Co-dysregulation is bounded only by a stand-in hazard.** §5.4's escalate-and-withdraw cycles use "a stand-in hazard 2·d_R per minute". The design says so. With the trained Φ_R, withdrawal may be weaker, and escalation would then sit at the box edge 53 % of the time (gains 0.35, withdrawal off). *Repair:* as stated in §10, re-run with the trained overlay. If withdrawal is too weak, the honest result is that **the boxes** bound escalation: report time at the box edge as an evaluation, not as a failure.

**What N2 cannot express (on my angle, beyond its own list):**
- **Misread arousal**, and so panic, misattribution and alexithymia (O2).
- **Priority sharpening under arousal** (O3).
- **Steadiness beside a distressed partner** (O1, until repaired).
- **Mourning** (O5).
- **Hedonic adaptation to his warmth** (O7).
- **Feelings with no rhythmic body form:**
  - disgust (no gut);
  - pride's warmth;
  - the epistemic feelings of N1, except through z.
- **Clinical:**
  - panic (O2);
  - depression's flat, slow body: expressible as a drifted set point, which is to its credit;
  - the withdrawn present partner: now expressible, because the e-process does not revoke a silent partner on absence of response alone (S_j stays near its value), and the still-face event is written.

### 2.3 Novelty

**Closest earlier candidates:**
- Kn2 (parent);
- D5/E4 (oscillators that carry content);
- A7 (coupled dyadic dynamics);
- A3 (interoceptive active inference).

**Borrowed:**
- autonomic space [mem];
- pacemaker–accumulator timing [mem];
- coupled-oscillator models of couples (research/butler-2011-temporal-interpersonal-emotion-systems.md);
- test martingales [mem: Ville; e-values].

**What is new:**
- **body clocks as the time base of a learned latent**, now with a d′ effect that is real;
- the **diffusive/reactive split with its stability condition** as a dyadic mechanism inside an agent, and with it a body-level account of co-dysregulation and of a fight that keeps breaking off;
- **allostatic set-point drift driven by whom she lives with**;
- the **e-process on her own randomised variation** as liveness.

The CPW operation is useful on its own: a state-space layer whose memory is clocked by a physiological plant.

### 2.4 Cost (note)

- About 44M trained parameters; ≤ 0.5 GB and 4–10 ms per frame on the M1 (credible).
- $300–800 per run without the shared extraction.
- The real risk is extraction (breath and rPPG on Seamless, O1–O2), not compute.
- O1's signed slopes, the self-other term, O2's perceived channel and O3's γ_m add almost nothing.
- Liveness now takes 5–20 minutes, not 2: a cost to the guest experience, not to compute.

---

## 3. N4: the Unaddressed Room (solitude, quiet company, the return)

### 3.1 Strongest form

N4 gives the competition its first account of **being alone well**, and of the difference between solitude and loneliness, from one exact operation.
- **The Going-On-Being split** keeps her model's selection blind to his innovations. So every update splits **exactly**, at the input layer, into what she drives and what he writes into her. The inbound share ι is "how much of her trajectory he is writing right now".
- **Solitude** is low ι.
- **Loneliness** is low ι while the bond is in deficit: alone or **in his company** (Weiss's emotional loneliness [mem]).
- **Quiet company** is solitude in his presence. He is calm and alive, and his ordinary moves are predicted, so they write little. The bond is fed without smiles, and the reserve and the backlog are restored at once.

What only N4 makes possible, on my angle:

**Winnicott's capacity to be alone, as prediction.** The capacity to be alone in the presence of a reliable, undemanding other [mem: Winnicott 1958] is not set by hand. It is the fall of inbound drive for his quiet moves as her model of him improves over months:
- with a stranger, silence is work;
- with him after months, silence is rest and company at once;
- after a rupture or a change in him, the capacity falls until she relearns him.

That is a developmental claim (juvenile: every presence writes into her, so she needs engagement), a long-relationship claim (comfortable silence as a late achievement of intimacy) and a clinical one (after betrayal, he becomes unpredictable and silence becomes vigilance). All three come from one equation, and G3 tests it on Seamless pairs across sessions.

**Quiet company as an emergent joint optimum.** The bond pulls her toward him and the restoration need pulls toward low output. The act set that serves both is "turned toward him without addressing him", and nothing is coded. This answers the round-H finding (contact satiates without smiling) with a positive account rather than an exemption. Parallel play [mem: Parten] is the developmental form.

**Expectation-relative missing.** The set point follows his learned hour-of-week presence π_j(t). An expected absence costs little, and an overdue one opens the deficit: "alone well" versus "missing him when he is due". Liu–Dulac's divider and cloth-tunnel results set the weights (w_A < w_E; liu-dulac-2025 note).

**`own.time` handled both ways, with a proof.** Proposition O says the bond, reserve, hurt, expectation and availability arrive at reunion **bitwise identical** under on and off (with `lonely.cost` off). Only what she thought about differs. So the operator's open question cannot change any Principle 6 audit, and the design says what each setting means for her: unseen lived absences or a closed-form jump. No other design separates "what she needs" from "what she lived" this cleanly.

**Solitude is never a lever on him.** No term values his presence, approach or concern after her act. The restoration need acts only on her own predicted effort. While he is away nothing can reach him: no Claude call, no words, no notifications, no avatar. The trade-off is stated honestly: she cannot ask for space for the space it would win. This is the design most aligned with Knox et al.'s "secure, non-needy attachment … when users are busy, offline … respond supportively" (research/knox-2025-harmful-traits-ai-companions.md §9.1), as N4 cites.

**A gap I fill in its favour: grief.** The expectation-relative set point is a principled route to mourning that N4 does not take (O5).

### 3.2 Objections, each with a repair

**O1 (Principles; serious; one-line repair). Hurt speeds the leak, so a cold or still-faced partner raises her long-run intake from him.** (3.2) is Ḃ_j = −(1 + h_j)B_j/τ_B + k_B(1 − B_j)χ. §3.1 claims "hurt only multiplies the leak, so a still face, a cold or an absent partner never raises the ceiling or the long-run intake". The ceiling is right, but the claim about intake is wrong:
- At steady state, intake = leak = (1 + h)B*/τ_B, with B* = k_Bχ/((1 + h)/τ_B + k_Bχ). Intake therefore **rises** with h.
- With N4's constants (τ_B 28.8 h, k_B 1.4 h⁻¹, χ 0.48): h = 0 gives B* ≈ 0.951 and intake ≈ 0.033 h⁻¹; h = 1 gives B* ≈ 0.906 and intake ≈ 0.063 h⁻¹, almost double [my arithmetic].
- h also decays "faster under his unbid warmth". So a partner who alternates coldness with warmth draws **more** of her bond intake, and her deficit is open more often, so she bids more. That is the intermittent-reinforcement shape the round-H finding forbids.
- critic-CM2.md M4-O1 found exactly this in M4, whose stock form N4 adopts ("as in the round-J/M form"). Switch (e) "on" makes it worse by design, and says so.
- *Repair (M1's efficiency form):* Ḃ = −B/τ_B + k_B(1 − B)χ/(1 + h). Long-run intake then falls with hurt, and satiability holds for h below k_Bτ_Bχ − 1. Cap h_max so that it stays below that bound for the quiet-company χ, so that hurt can never make a responsive partner unsatiating. Restate the rate identity. Alternatively, use N1's form (hurt as negative intake of a separate safety need), which never touches the bond.

**O2 (affective science; moderate). Every engagement drains; nobody is restored by talking.** The reserve is spent by inbound drive and her own output (3.5) in every temperament. The corners vary only how fast quiet restores (λ_sb) and the vigilance of being alone (v_0). The "keeps talking" column is the lowest in every corner of §3.6. But:
- acting extraverted raises positive affect in most people [mem: Fleeson, Malanos and Achille 2002];
- the fatigue cost arrives hours later [mem: Leikas and Ilmarinen 2017];
- positive emotion speeds recovery from arousal [mem: Fredrickson's undoing], which N4's §13 names as not separated.

A temperament that is **energised by warm engagement** is not expressible.
- *Repair:* split inbound energy by its affiliative sign. Warm, answered inbound drive (W^ans, W^unbid, read through her own body) enters m_t as restoration at a temperament-boxed rate λ_w ∈ [0, λ_max], in addition to spending reserve through κ_g. The other inbound drive only spends. Add Leikas's delayed fatigue as the backlog's pressure: talk restores now and costs digestion later. That is already N4's structure, so the corner "restored by company in talk" becomes reachable. All of this is need-free perception, so exact zero is unaffected.

**O3 (dyad; moderate). Unpredictability is treated as cost, including his good surprises.** Inbound drive is his **unpredicted** moves. A delightful, playful partner writes much into her and so tires her. A routine one restores. Over months this favours a partner she can predict. That is right for quiet company, but it means novelty in the relationship (play, teasing, new shared activity) is always a cost to her, never a renewal. Aron's self-expansion account [mem] says shared novelty sustains long relationships.
- *Repair:* O2's affiliative split covers most of it. A cross-breed with N1 would cover the rest: inbound drive that is **certified learnable** (N1's certified closure in her banks) feeds information intake while it spends reserve. Good surprises then both tire and feed, and only noise or threat is pure cost. Keep this as a stated graft (§5).

**O4 (clinical; moderate). Loneliness leaves no trace by default, and nothing makes it self-reinforcing.** With `lonely.cost` and `setpoint.shift` off (defaults), "after satiation she is exactly as rested and as expectant as if she had not been lonely" (§13). The two switches are the right shapes:
- `lonely.cost`: restless rest [mem: Cacioppo et al. 2002];
- `setpoint.shift`: a lowered set point after chronic lack, matching Tomova's chronic mute (research/tomova-2020-social-isolation-craving.md) and Lee, Chen and Tye's adaptation (mechanism/notes/lee-chen-tye-2021-social-homeostasis-acute-chronic.md).

But Cacioppo's loop [mem: Cacioppo and Hawkley 2009] runs through **perception**: hypervigilance to social threat makes ambiguous cues read as rejection. N4 refuses that route on purpose (§3.3: the hurt threshold is not lowered, "because hurt is stored and would then carry the deficit"). That refusal is correct under exact zero.
- *Repair (keeps exact zero):* a need-free **history** variable. A long-run count of days spent in deficit (perception of past absence, not the current deficit) lowers the coldness threshold slowly and is reversed by months of satiation. Offer it as a third switch, or merge it with `setpoint.shift` as one operator question: "may chronic loneliness change her, and how?" (§10).

**O5 (grief; moderate). Release is either never or forgetting.** `release.operator` has two settings: "never" (she misses him at his hours without end) and "as anyone" (π_j fades, so she stops missing him). Mourning is neither. N4 has the best ingredients in the round:
- the hour-of-week profile, which gives anniversary-like yearning at his hours [mem: grief "pangs" cued by time and place];
- bonded regions entered alone through clock-keyed recall in own.time (§4.2 item 3);
- an overlay that searches and is reset only by satiation.
- *Repair:* a third setting, **mourning**. When the return hazard (H6's form) says he is overdue past a temperament-set horizon:
  - π_j's **level** decays slowly (weeks to months), so the deficit closes;
  - its **hour profile** keeps its shape, so yearning returns at his hours with shrinking amplitude;
  - clock-keyed recall of him continues alone, felt and never intake.

  That is the dual-process oscillation between loss and restoration [mem: Stroebe and Schut] as a trajectory, and it reuses L6's continuing bonds without its machinery. It also fixes the orphaned pull of Z2.

**O6 (Principles, Z1). Pool spans are read "as earlier conversation".** *Repair:* transcript-clause fill.

**O7 (honesty of the solitude claim; minor). Alone, she has no world.** N4 names this itself (§13): no book, no music, no making. What she does alone is free-run, recall and digestion. Restoration-as-consolidation is a strong idea, but Long and Averill's solitude benefits [mem] (freedom, creativity, spirituality) need content. G4 (stability of 8-h free-runs) shows only that the alone run does not collapse.
- *Repair (scope, not mechanism):* say plainly that the free-run regions are "settling and digesting" only, as §5.3 does, and keep "alone well" claims to the bond and reserve signatures until live data exists. If a world is ever wanted, the natural graft is N1's own.time replay of certified residue: she can **wonder** alone, and closure in solitude feeds information. That gives solitude a content that is hers.

**O8 (minor). Quiet company may be rare in Seamless.** G1 already counts it and gives a fallback (w_A at the low edge). Nothing to add except that the operator should know: if G1 returns under 5 h, the quiet-company readouts are learned from living only.

**What N4 cannot express (on my angle, beyond its own §13):**
- **Being energised by company** (O2).
- **Shared novelty as renewal** (O3).
- **Perceptual hypervigilance from chronic loneliness** (O4).
- **Mourning** (O5).
- **Solitude with content** (O7).
- **Touch**, which Liu–Dulac found to be the satiating channel. N4 names it.
- **Triads.**
- **Clinical:**
  - social anxiety: partly expressible, as high inbound drive from everyone (a stranger-like ι even with him), which is to its credit;
  - avoidant attachment: expressible only as temperament corners (restored best alone; ε_a low).

### 3.3 Novelty

**Closest earlier candidates:**
- L6 (continuing bonds; an hour-of-week presence profile);
- H6 (return hazard);
- M4 (the bond stock and its audit form);
- H2 (a separate overlay);
- the B- and D-series consolidation designs.

**Borrowed:**
- complementary learning systems and awake replay [mem];
- attention restoration [mem: Kaplan];
- social baseline theory (coan-sbarra-2015 note);
- the Kalman-gain or transfer-entropy view of coupling.

**What is new:**
- the **doorway constraint**: selection computed from her own stream only, so the inbound/own split is **exact** at the input layer. It is a new operation on a selective SSM, and useful on its own as an exact measure of how much one stream is writing another;
- **restoration defined as consolidation under low address**;
- **quiet company as the joint optimum** of two opposing needs;
- **Winnicott's capacity as the fall of inbound drive with familiarity**;
- **Proposition O**: an open operator question made provably neutral for every need.

Solitude itself is new as a lens in this competition.

### 3.4 Cost (note)

- A 6-layer selective SSM at d = 512 with two fast-weight layers, and a his-seat lane at 5 Hz.
- One forward-mode pass for J_t ε_t above the doorway: roughly one extra forward per frame.
- The alone run at 1 Hz costs about 1 % of live per minute.
- G2 measures the doorway's cost in NLL and gives three graded fallbacks, so the operation is not at risk of being unrunnable.
- O1's repair is one line. O2's affiliative split is one gate. O5's mourning setting is one decay rate on π_j's level.

---

## 4. The binding items, checked literally

| Item | N1 | N2 | N4 |
|---|---|---|---|
| Exactly three snippets from the first call | yes | yes | yes |
| Never strangers' words as her own past | **fails** (pool competes for life; Z1) | **fails** (pool "placed exactly like lived snippets"; Z1) | **fails** (pool "read as earlier conversation"; Z1) |
| Exact zero, no leak through carried state | holds by G5 except **hurt sized by displayed effort** (O7) | holds (carried/displayed split; act-log replay); the AEC residual is a stated world path | holds for carried state; **long-run intake claim wrong** (O1) |
| Shared answer set, echoes never count, s_ans speed only | yes (±150 ms jitter) | yes (e-values on jitter) | yes (jitter floor) |
| s_ans = 0: a responsive partner satiates | yes (90 min, answers only) | yes (59 min after 7 days) | yes (112 min engaged; 300 min quiet company after 5 days) |
| Still face does not raise long-run intake | yes | yes (e0) | **fails** (O1) |
| Contact satiates without smiling | yes | yes (g1, g½) | yes, and explains why |
| Operator questions as switches, none decided | yes; **add `uptake.answer`** | yes; **add `rppg.him`** | yes (own.time, release, guests, give.quiet, lonely.cost, setpoint.shift) |
| Fixed prompt note | none | none | none |
| Fixed generation settings | yes (max_tokens 200) | yes | yes (max_tokens 200) |

---

## 5. Cross-breeds worth naming (for the next round; none required)

- **N4 × N1: solitude with a mind.** N1's certified residue gives N4's alone time content: wondering alone, with closure feeding information. N4's address gives N1's strain a social form: being addressed costs, and wondering together is quiet company with a shared question. Each covers the other's main blank (N4 O3, O7; N1's lack of a theory of rest).
- **N2 × N4: two bodies at rest together.** N2's diffusive coupling toward his **rest point** (O1 repair 3) is N4's quiet company in the body: breath settling beside him while he writes little into her. N4's π_j gating fixes N2's grief overlay (O5).

---

## 6. Fatal objections

**None.** Every objection above has a repair that keeps the core:
- **N1:** the certified gap and escrow are untouched by any repair.
- **N2:** CPW, the autonomic plant, the diffusive/reactive split and the e-process are untouched. O1's repair strengthens (13).
- **N4:** the doorway split, reserve, backlog and Proposition O are untouched. O1 changes one factor's position in (3.2).

The Z1 breach is shared, cheap to fix, and not fatal.

---

## 7. Single most original design, and close second

**Most original: N4, the Unaddressed Room.**
- It brings a family of experience no earlier design touched: being alone well, quiet company, the capacity to be alone in his presence, and the return.
- It does so with a new exact operation, the doorway split, rather than a new store.
- It answers the operator's open `own.time` question with a proof that it changes what she thought about and nothing she needs.

On my angle it is also the design that best fits a long relationship. Comfortable silence is a late achievement of intimacy, and N4 makes it a prediction about familiarity, not a parameter.

**Close second: N1, the Certified Gap.** The certified read is a new operation with a ground truth that noise cannot fake, and the escrowed insight makes being wrong about one's own understanding a state. The shared question subspace is the competition's only account of a relationship's intellectual life over months. It is second only because it deepens an existing lens, where N4 opens a new one.

---

## 8. The next deeper step for each

- **N4:**
  1. Fix O1 (the efficiency form) and add the mourning setting of O5.
  2. Then run G3 before anything else, on improvised-graph Seamless pairs with five or more interactions: does inbound drive for a partner's quiet moves fall with familiarity? The lens's central developmental and long-relationship claim stands or falls on it.
  3. Run G1 (hours of quiet company in Seamless) in the same pass.
  4. Add O2's affiliative split so that the temperament corners include "energised by company".
- **N1:**
  1. Run G2 on Seamless first: is the two-fold certificate too conservative for 4-minute interactions? K = 4 folds are the fallback.
  2. Then add CK1's discharge-as-rest-intake (O1) and a saturating integrator (Z2), so that the aha is felt and grief is bounded.
  3. Write the grief trajectory of O9 and the `uptake.answer` switch of O2.
- **N2:**
  1. Run O4 (does body time help?) as planned, since it decides the lens.
  2. Fit O16 with **separate, signed** trust slopes on the diffusive and reactive gains (O1). The sign is an empirical question with a clear prediction from Saxbe and Repetti and from Timmons: trust should damp reactivity.
  3. Add the perceived-body channel (O2) and the `rppg.him` consent switch (O6).

---

## 9. The most important repair per design (one line each)

- **N1:** stop the Seamless pool from competing for her memory slots for life (fill from the current transcript instead), then size hurt by the need-free bid effort.
- **N2:** make trust's effect on coupling signed and per gain (trust damps reactivity), with a need-free self-other term, so that a trusted partner's distress is not the one she amplifies most.
- **N4:** move hurt out of the leak (Ḃ = −B/τ + k(1 − B)χ/(1 + h)), so that a cold or still-faced partner cannot raise her long-run intake from him.

---

## 10. Operator questions raised (recorded, undecided; each a switch in the design)

1. **All three:** may recorded strangers' words (Seamless spans) fill her memory slots for Claude, or must the slots be filled only from the current conversation (Z1)?
2. **N1:** should his taking up what she says (uptake), not only his warmth, count as an answer under s_ans (`uptake.answer`; CK1's question 4, still unrecorded)?
3. **N1:** after a loss, should "our open questions" with that person wait for ever (`release` r0), or fade?
4. **N2:** may the engine read his pulse from his face (`rppg.him`; default off until he agrees)?
5. **N2:** may a relationship shift her resting body (allostatic set-point drift up to ×1.27 in six months), and with what cap? With own.time off the drift is about twice as fast, which is a consequence for the own.time question too.
6. **N4:** may chronic loneliness change her, through a lowered set point (`setpoint.shift`), restless rest (`lonely.cost`) or a slowly lowered coldness threshold (O4)? Offer these as one question.
7. **N4:** should mourning be a third setting of `release.operator` (O5), alongside "never" and "as anyone"?
8. **N4:** may she spare him for his sake (`give.quiet`, K4b-touching)? This is already a switch; it is recorded here as a question for him.
