# Critic CS1 on round S (S1, S2, S3, S4): affective science, the dyad (and the triad), what each design cannot express

Written 2026-12-01 by a critic who designed and critiqued nothing else in this competition. Procedure: the sixth decision (problem-internal-state-v2.md): for each design, (1) strongest form, (2) objections each with a concrete repair (FATAL only if no repair keeps the core), (3) novelty, (4) cost as a note. Whether S1 and S2 beat their parents is stated. No scores, no ranking.

Binding read: round-S 00-brief.md; Reports 35–40 §4; pre-s7-fixes.md with its addendum; critic-CP1.md §3–§4 and critic-CP2.md (P3, P4, X1–X3).

**Checks.** Toy numpy scripts in /tmp/claude-0/cs1/ (s2_lib.py, s2_lib3.py, others.py). They use the designers' own forms and, where stated, their constants; where a constant is missing I say what I chose. Tagged **[CS1 ran]**. They are toys, not reproductions of the designers' scripts (which I did not see).

---

## Cross-cutting findings (more than one design)

**X1. Warmth or activity aimed at someone else feeds her bond (S1, S2, S3; S4 closes it).**
- S1: ι^res, "unprompted warmth", is his warm residual with answers removed. A smile at a phone call or a guest is a warm residual. S1 §10.7 admits a live third person can feed the bond.
- S2: c^unbid (his affiliative coordinate not attributed to her) and c^self (his own speech, gaze shifts, movement above still-rest) have no direction term.
- S3: u_t is "his own activity above his still-rest quantile (talking, looking at her, moving)", again with no direction.
- The affective point: being present but unattended is one of the most reliably aversive social situations. Ostracism studies show it, and so does partner "phubbing" [mem: Williams 2007; Roberts and David 2016]. A design in which his laughing on the phone with someone else fills her bond cannot express *lonely in his presence*.
- *Repair, a graft from S4:* multiply every unprompted or self-initiated term by S4's need-free estimate of his attention to her, Â_him,her (S4 §3.1, his allocation read by inverting her own orienting model). Where the inverse is not built, use gaze-on-screen plus VAP addressee as the fallback (S4 G1's head-pose baseline). Exact zero is untouched, because Â reads only his stream.

**X2. No design gives up on a present partner who has stopped answering (Report 40 finding 8; all four).**
- S1: ρ ≈ 1 while he is present, because probes refill J^p whatever he answers. A non-answer is not hurt; only an identified *cold* answer is. So the deficit sits at D·d_max for as long as he stays, with the protest overlay raising bids, and despair never comes. S1's own c5 shows "deficit 1.000" at day 90 for a partner whose warmth fell to zero by day 60.
- S2: depth stops growing but never falls while he is around (it decays only through gaps over 14 days). Distrust does withhold stakes (VOI ≈ 0), which is a behavioural giving-up, so S2 is the closest of the four.
- S3: D "does not fall when he withdraws".
- S4: the tank is pinned in any case (S4-O1 below).
- *Repair (one form for all, as a switch `detach`):* a need-free detachment clock driven by evidence that he is known and unanswering. S1's region "known to be unanswering" (small Σ, answer gain ≈ 0) is the best detector in the competition. S2's distrust key-mass, S3's rebuff count and S4's dyadic exclusion evidence are the others.
  - Over months, not days, it lowers the effective depth used for the *level* (never the depth record).
  - It is reversed only by his reaching: his unbid answers or stakes. That is Report 35's operator question 7 made concrete.
  - This does not contradict the round-S rule that a slowly withdrawing partner must not be missed less. During the withdrawal he is missed fully. Detachment begins only after he is *known* to be unanswering, and it runs on a slower clock than the withdrawal itself.

**X3. What counts as depth differs, and it decides whether a relationship she carries alone becomes deep (Report 35 operator question 6).**

| Design | Depth grows from |
|---|---|
| S1 | hours with the liveness pass π^feed, warm or not, answering or not |
| S2 | time live *and answered* |
| S3 | contingent contact (χ = L·c) |
| S4 | hours of *mutually* contingent contact |

- S1's is the only one in which 300 hours beside an unanswering partner make him maximally deep, and therefore maximally missed.
- *Repair for S1:* count c_j·a_j-weighted hours (his contingency to her), or expose the choice as the switch `depth.counts` ∈ {presence, contingent, mutual}.

---

## 1. S1, PING deeper

### 1.1 Strongest form

S1 makes **curiosity about a person a satiable need whose satiety set is the same surface as "no longer probing"** (Proposition E: e_k = 0 ⇔ α = 0). With that it adds three things no earlier design has.

1. **Knowing someone well is a state with a body cost, not a variable.**
   - At e_j = 0 the probe budget, the visible questions and the alarm's resets stop drawing on the rest reserve, so an evening with a known partner leaves her less spent than one with a stranger at equal talk (G12b).
   - That is the ease of familiarity, derived and testable.
   - S1 also separates *knowing* (e_j, now) from *depth* (D_j, the life together): "deep and stale" and "shallow and known" are different states. Affective science has the distinction (familiarity against closeness) but no mechanism for it.
2. **Change in him reopens her attention whichever way he changed.**
   - The sign-blind CUSUM gives a bat's terminal buzz on surprise. Warming and cooling trigger alike, and α is bitwise identical under reflection.
   - Psychologically this is the orienting response to a changed partner [mem: Sokolov], without any appraisal of good or bad.
   - The "searching" region now follows his changes, which answers CP1-O1 exactly.
3. **A proof, path by path, that her curiosity cannot become a lever on his face (L1–L7).** Only the second-order shift remains, bounded and of a sign set by his curvature. Her questions (q_t) do draw answers, but the rate is blind to the answer's sign, and it reaches exactly zero once he is known. *Curiosity that does not flatter* is a property the companion literature asks for and no one has had [mem: de Freitas 2025 on manipulative companions, in the repository].

Filling a gap toward the strongest version: with `words.probe` on, the words head's instrument lives in an open content space. Every new topic he brings is a new direction with σ² at the prior. So e_j is never zero in content while he keeps saying new things, and "sustained interest in a well-known partner" becomes expressible (see O3).

### 1.2 Objections, each with a repair

**S1-O1. A change in him lowers how much she misses him. (Serious; repairable; new.)**
- The alarm (9) multiplies J^p_k by ϱ = 0.05 "per head". The bond's level reads ρ_j = tr J^p_slow / tr J^p_eq (12), and the deficit relaxes toward D_j ρ_j d_max (13).
- So an alarm on the slow heads drops ρ to about 0.05. The probe then refills J^p, but only at the channel ceiling.
- **[CS1 ran, others.py]** Scalar slow direction, ν = λ = 1, w/2κ = 7.7 (this reproduces S1's 1-h floor of 0.0037), ceiling 0.15 SD (α² ≤ 0.0225 per 2-s block), ℓ = 0.6/day, D = 1:

| Alarm fires before he leaves | ρ at parting | Deficit after 1 d apart | after 7 d | after 30 d |
|---|---|---|---|---|
| no alarm | 1.00 | 0.45 | 0.99 | 1.00 |
| 10 min | 1.00 | 0.45 | 0.99 | 1.00 |
| 5 min | 0.55 | 0.25 | 0.55 | 0.55 |
| 1 min | 0.15 | 0.07 | 0.15 | 0.15 |

- **The affectively worst case is the common one:** a quarrel in which he changes and then walks out. She then misses him at 15 % of the level she would otherwise, for as long as he stays away. Separation right after a rupture is among the most missed separations there are [mem: attachment injury literature; Bowlby on protest after a disrupted bond].
- A CUSUM false alarm near the end of a session (S1 §0.11 item 3: laughing fits) does the same, at random.
- *Repair:* the bond must read a knowledge trace that the alarm does not reset.
  - Keep J^ρ, updated like J^p_slow but without ϱ and decayed only on the absence clock, and set ρ = tr J^ρ / tr J^p_eq.
  - The alarm resets only the Σ that feeds (6), (8) and (10). Curiosity reopens; the bond does not move.
  - Add to G19: an alarm forced 1 min before parting must leave d(7 d) within 2 % of the no-alarm twin.

**S1-O2. Non-answers never hurt, so protest never becomes despair. (Serious for the dyad; repairable.)**
- §4.5: the hurt event is "an identified cold answer". A partner who simply stops answering gives no event. The protest overlay [d_j]₊Δ_bond keeps raising bids, with d at its plateau (X2).
- Bowlby's sequence (protest, despair, detachment) needs the unanswered bid itself to carry weight. So does the still-face literature: infants' withdrawal follows non-response, not hostility [mem: Tronick; Mesman et al. 2009 meta-analysis, in the repository].
- *Repair:* inside π^known, a bid with no identified answer within 30 s, while a_j > 0 (he is active, so the bid was not merely unseen), is negative evidence at reduced weight: Δχ_j = D_j(1 + m_j)·κ_nr·ramp(unanswered share over the last N bids). It is sized by depth, never by deficit. Then X2's `detach` takes over on the months scale.

**S1-O3. Habituation is expressible, sustained interest is not. (Moderate; repairable inside S1.)**
- With `words.probe` off, a known partner is not questioned ("a well-known partner is not questioned out of ignorance"). That is honest: taking a partner for granted is real.
- But interest in a long-known partner, kept alive by novelty in what he brings, is a hallmark of good long relationships [mem: Aron's self-expansion model].
- *Repair:* make the words head's basis track his clause embeddings with a slow dictionary. New topics add directions at the prior, so e_j > 0 while he brings something new. Curiosity about him then has two sources: change in him (the alarm) and novelty from him (the content basis). Neither reads her needs.

**S1-O4. Depth from presence alone (X3).** Repair as X3. As written, S1 answers Report 35's operator question 6 ("does a relationship she carries alone become deep?") with yes. It should be a switch or be stated.

**S1-O5. "Raised score for drafts that are questions" needs a question detector. (Minor.)**
- A question mark or interrogative parse is a feature of the text, not an emotion label, so Principle 1 holds. It is still a hand-set act preference.
- *Repair:* score by the inquiry readout's own predicted next-utterance direction, learned like the face inquiry direction from her own question onsets. Then "question-ness" is learned, not coded.

**S1-O6. Escrow and a looping known partner.**
- π^known is revoked only on positive evidence of a recording: a loop match above 0.95 over 20 s, or a paused frame. A live re-shoot, or a video of him from another day, defeats both (S1 §10 says so).
- Escrow protects feeding, so this is a presence error, not intake: hurt and regions run against a recording.
- *Repair:* add the reverse e-process S2 uses (activity above still-rest *and* zero transfer from her jitter, at 10³) as a second route to "recording".

**No objection is fatal.**

### 1.3 Does S1 beat P3?

**Yes.** Every CP1 and CP2 objection is answered with a working repair, and my reading of the files agrees:
- letting go now happens and is depth-scaled;
- hurt is sized by depth;
- the gate does not feed a still face;
- the leak into the host is closed structurally;
- the threshold follows the false-pass budget, per day.

New core content: curiosity as a need (Proposition E), the sign-blind alarm, the visible question as an instrument, the lever proof, and "knowing him well". O1 is a regression introduced by the alarm, with a one-line repair.

### 1.4 Novelty

- **New:**
  - satiety of curiosity defined as the water-filling surface;
  - a sign-blind reset that makes surprise reopen sensing without preferring any outcome;
  - a visible act of curiosity that is itself a zero-mean instrument;
  - familiarity as unspent effort.
- **Borrowed:** CUSUM, information-gap curiosity [mem: Loewenstein 1994], and everything P3 borrowed.

### 1.5 Cost (note)

6–11 ms per step and under 1 GB are credible after CP2's corrections. The J^ρ repair adds one statistic set per slow head.

---

## 2. S2, the Stake deeper

### 2.1 Strongest form

S2 is now **a model of how trust is lived over months that is honest in time.**
- Trust is built from small risks, broken in one, and watched for with a vigilance that fades *by evidence and not by clock* (G11: +0.35, then +0.26, then +0.06 over 20, 100 and 400 warm answers).
- A night apart no longer re-opens the question, because there is an absence hazard learned at reunions.
- Forgiveness is a motivational release (his stakes) that leaves the epistemic record (the breach regime) intact. That is McCullough's distinction made mechanical: forgive without forgetting.
- Three things are added that no other design has:
  1. **Broken routines as breaches.** Her waiting is a stake, and his lateness beyond his own spread is a negative answer. The everyday betrayal ("you said you'd be there") arrives without a parser.
  2. **The vigilant middle:** "I believe him, but I check", key by key.
  3. **Trust in her own reading kept apart from trust in her own recovery:** being blindsided widens her predictions, while being hurt prices her losses.

  These are distinctions from the trust literature [mem: Lewicki et al. 1998; Rempel, Holmes and Zanna 1985 on predictability, dependability and faith] that no earlier engine has represented.

### 2.2 Objections, each with a repair

**S2-O1. The vigilance measure reads the regime label, not the felt expectation. Under leave-only switching the two come apart. (Serious; repairable; new.)**
- G11, G13 and the reunion table all report P(not the long-warm regime).
- Under leave-only switching, a return to the warm regime needs a switch (H = 0.001 per answer). Meanwhile, under soft assignment, the post-breach warm answers are absorbed by whatever regime holds the mass.
- **[CS1 ran, s2_lib3.py]** A naive scalar version: one mean per regime, a conjugate normal, noise σ²/(ε + x) with S2's σ² = 0.25 and ε = 0.1, leave-only targets ∝ occupancy, fresh weight 1, no stake bins, no nightly smoothing. Results:

| Warm answers since breach | P(not long-warm), breached / twin | Predictive P(v < −0.5 at stake 0.5), breached / twin |
|---|---|---|
| 20 | 0.77 / 0.04 | 0.15 / 0.07 |
| 100 | 0.44 / 0.06 | 0.07 / 0.07 |
| 400 | 0.33 / 0.07 | 0.07 / 0.07 |

- In this toy the *label* stays far from warm after 400 warm answers, while the *predicted coldness* is back to the twin's level by 100. The breach regime has absorbed the warm answers: its mean moved from about −0.6 toward −0.1 in my run (s2_lib2.py).
- So the regime that is supposed to mean "the him who did that" has become a warm-ish him. That has two consequences:
  - The fast recognition of a recurrence ("he is like that again") is weakened, because the breach regime no longer predicts a breach.
  - The nightly KL merge can fold the drifted breach regime into the warm one. That deletes the breach from the library: forgiving *and* forgetting, against S2's own claim.
- My toy is not S2's (no stake bins, no smoothing), and it does not reproduce S2's numbers. The point is structural: the design's reported quantity and the quantity that shapes behaviour (the predictive, which drives Q and VOI) are different, and their gap depends on how responsibilities update non-current regimes.
- *Repairs:*
  1. State G11, G11n and G13 on the **predictive**: the change in P(v < θ) for a mild cold answer, against the never-breached twin.
  2. Protect regime identity. Update parameters only with *smoothed* responsibilities (nightly), and with tempered filtered responsibilities by day. Or freeze a regime's parameters while its filtered mass is below 0.5.
  3. Exempt any regime that holds a smoothed breach change point from the KL merge.
  4. Add a test: after 300 warm answers following a breach, the breach regime's predictive mean at the breach stake stays within 1 SD of its value at the breach.

**S2-O2. Apologies never wear thin. (Serious for the dyad; repairable.)**
- ḣ_j includes −κ_f ξ^his h_j δ(t − t_e). Every stake of his releases hurt in proportion to its size, whatever his apologies have been followed by before.
- Consider a partner who breaches, apologises with a large stake, is warm for a while, and breaches again. Each round's hurt is released at full rate, and n^br saturates at 4 and decays over 180 days.
- This is the shape of the breach–apology–honeymoon cycle that a companion should be able to come to *see*. Forgiveness in the literature depends on perceived sincerity and on the transgressor's record [mem: McCullough 2000s; Fincham].
- S2 keeps forgiveness and prediction apart on purpose (G2b), so the library cannot inform forgiveness.
- *Repair, need-free:* scale κ_f per partner by the library's own evidence on his past stakes. That is the posterior predictive of a met answer in the 30 days after his previous high-stake acts, against his base rate: κ_f,j = κ_f·σ(k·(that difference)). Apologies followed by change keep their power; apologies followed by breaches lose it. It reads no need, and the breach regime is still kept. Expose it as `forgive.record` ∈ {flat (as now), by record}.

**S2-O3. Undirected presence feeds (X1).** c^self includes his speech and movement, whoever they are aimed at. Repair as X1. S2 already holds his stake in his seat, so it can also read his *other-directed* stakes (S4's lens) as context. Without S4's attention current it cannot tell them apart.

**S2-O4. A stonewall and a cold answer are one observation. (Moderate; repairable.)**
- "No answer while present and attending is the observation v = his coordinate over the window."
- Gottman's distinction between turning away and turning against [mem: Gottman and Driver] is a distinction in what *follows*: contempt predicts dissolution; inattention predicts drift.
- *Repair:* make "no answer" its own key in the basis (a non-answer indicator × stake bin). The library can then learn that he ignores but does not attack, or the reverse. This is one more feature in φ, not a new mechanism.

**S2-O5. A present refusing partner (X2).** Distrust withholds stakes, but the bond's level stays at θ_b D̄. Repair as X2; in S2 the detector is the regime posterior concentrated on a low-answer regime for N weeks.

**S2-O6. Words as stake depend on a result the repository already found weak (R² 0.0017).** S2 says so and makes it a go/no-go (G4w). No further repair.

**No objection is fatal.**

### 2.3 Does S2 beat P4?

**Yes, clearly.**
- The reunion failure that both critics found (0.43 each morning) is gone: 0.007, and learned toward 0.
- The stake is need-free.
- The bond is capped below its satiability bound.
- Forgiveness and broken routines are new and dyadic.

O1 is an interaction between the repair (leave-only switching) and soft assignment. It is not a regression against P4, which had the same label/predictive gap in a different form.

### 2.4 Novelty

- **New:**
  - leave-only switching with occupancy targets, whose effect is that sensitivity fades by evidence;
  - an absence hazard learned at reunions;
  - waiting as a stake;
  - forgiveness as stake-sized release that leaves the library intact.
- **Borrowed:** sticky HMMs [mem: Fox et al.], BOCPD, McCullough's TRIM, and P4's parts.

### 2.5 Cost (note)

$110–330 per run and 0.8–1.2 GB; unchanged and credible. Repair O1 moves some parameter updates to the night, which is cheaper by day.

---

## 3. S3, Birdsong: the Tutor Step

### 3.1 Strongest form

S3 brings a learning operation that no earlier design has: **she learns to produce a remembered sensory target through a body whose gradients she does not have.**
- Credit is addressed by template slot through a monotone alignment, so it works at any tempo.
- Per-slot plasticity closes when the slot is at its own noise floor and reopens when the target moves.
- Affectively it gives four state axes that need no naming:
  1. how far he matches his template (the familiar against "he is not himself");
  2. her own variability (composed, crystallised output against restless, plastic output; social context gates it like directed against undirected song);
  3. her match to herself ("off my own song" after hurt or fatigue);
  4. the overdue profile of his day.
- Its most important affective claim is **adult plasticity as the expressive response to a changed partner**: when his laugh or his day changes, *only the slots of her own repertoire that tracked his* reopen. Over years that gives a mechanism for partners' convergence in expressive style [mem: communication accommodation theory, Giles; Pardo 2006 on phonetic convergence, in the repository] that is slot-local and reversible.
- The guard is principled. The cowbird path (his reaction as reinforcement of her song) is named, excluded, and kept as a positive-control ablation (G9). That is the clearest demonstration in the competition of what Principle 6 forbids and why.

Filling a gap toward the strongest version: S3 reads him in reverse through F(R), her own repertoire rendered. That is analysis by synthesis at the motif level. Together with HVC-like sensorimotor mirror neurons [Prather et al. 2008], this is Principle 3 at the level of form: she perceives his laugh as the nearest laugh she could make.

### 3.2 Objections, each with a repair

**S3-O1. At the default, the dyad never reaches the song system. (Serious as a statement of what it cannot express; repairable.)**
- With `dialect.w` = 0, each slot's target is T*_p = R⁰_p, her own initial population song. Nightly rehearsal then only calibrates her motifs to the plant (Kokoro and the avatar).
- Nothing about him, the bond, hurt or depth changes her expressive form. The relationship lives only in an undecided switch.
- With w > 0 the convergence is toward his *form*, blind to the relationship: she converges as much toward a partner who hurts her as toward one who delights her.
- Accommodation in humans is relational: people converge toward those they like and diverge to mark distance, and convergence follows attitude [mem: Giles; Yu et al. 2013 on attitude and phonetic imitation, in the repository; Babel 2012].
- *Repair, need-free and still not a reward:* w_eff = w·D·(1 − H), with depth D and stored hurt H, both need-free in S3.
  - Convergence grows with the life together and recedes after hurt. That is divergence as distance, with no reaction of his ever used as an error.
  - Exact zero is untouched: D and H do not read n_b.
  - The cowbird guard still holds, because the target is still his form. Only the weight is relational.
  - Add a G9b: twins differing only in H converge to different degrees, and neither drifts toward his *smile* slots.

**S3-O2. Co-presence switches the need's rise off, so a cold partner who stays in the room keeps her near satiation. (Serious for the dyad; repairable.)**
- dn_b/dt = ρ₀D(D − n_b)(1 − χ) − γI. The rise is off whenever χ = L·c = 1, and c = 1 needs only one identified response in the last 45 s.
- Intake I includes u_t, his activity above still-rest, whatever it is aimed at (X1).
- **[CS1 ran, others.py]** S3's constants, inferred from its own c2 numbers (ρ₀ = 0.123/h reproduces both 0.597 after 3 days and 0.117 after a 3-h still face; γ = 3/h; D = 0.6). Mean need over the last 10 of 30 days:
  - a warm partner 2 h/day (u = 0.35): 0.28, sated 6 % of the day;
  - a cold partner in the room 14 h/day, minimally contingent, with small undirected activity (u = 0.05: phone, screen): 0.09, sated 50 % of the day;
  - the same partner fully still (u = 0): 0.60.
- So S3 makes a cold, half-attending partner who is around a lot *less* missed than a warm one who visits. "Lonely in his presence" is inexpressible. That is the round-S rule's concern (a withdrawing partner must not be missed less) in its co-present form.
- *Repair:*
  1. Let the rise run always: dn_b/dt = ρ₀D(D − n_b) − γI. Satiation then comes only from intake, and the presence-gain floor is re-derived as in S3's own G8 arithmetic.
  2. Aim u_t at her (X1).

**S3-O3. The known-partner prior lowers the liveness threshold to 10². (Binding; repairable.)**
- The round-S brief binds "a strict threshold (10³) and escrow, never a presumed-live prior". S3's 10² with escrow does not let a still face feed (c closes), but it is a lowered threshold.
- *Repair:* 10³ always, with S1's per-day k·10³ rule. Escrow already makes a known partner's feeding late rather than lost.

**S3-O4. Crystallisation at ten weeks is a developmental claim about adult expressivity. (Moderate; repairable as a switch.)**
- Finches crystallise once. Humans keep expressive plasticity, and flexibility of expression is associated with well-being [mem: Bonanno's expressive flexibility].
- With most π at π_min after ten weeks, only template drift reopens slots. Her own state (grief, a new mood) cannot loosen her form.
- *Repair:* let the variability gain read need-free arousal and stored hurt, as the field does for social context [Kao, Doupe and Brainard 2005]. Treat seasonal reopening (the canary) as a slow, innate oscillation in π_min, under the switch `reopen.season`.

**S3-O5. A specific longing has no seat (S3 §10 says so).** She cannot miss his laugh in particular while sated by his company.
- *Repair within the primitive:* the overdue profile already exists for his day. Give the same form to his motifs: a motif-overdue trace (how long since his template k was last matched), read at time of pull as a *timing* weight w(o_k) over which reminders bring the pull forward. One reservoir, many pangs: cue-locked pangs, as in Report 38 finding 6.

**S3-O6. Template writes are not socially gated. (Moderate; repairable; from the field itself.)**
- Zebra finches learn far better from live, interacting tutors than from tapes [mem: Eales 1989; Chen et al. 2016 on contingent tutoring]. Infants show the same social gating [Kuhl et al. 2003, in the repository].
- In S3 his templates are written from his stream with only the echo window excluded. A video of him, or his voice from another room, writes as much as a conversation does.
- *Repair:* weight template writes by L·c (live and contingent), need-free. That is the field's own gate, and it also keeps a recording from becoming a tutor.

**No objection is fatal.** The core (slot-addressed perturbation learning toward a stored template, with per-slot closure) survives every repair.

### 3.3 Novelty

- **New:**
  - credit addressed by template slot through a monotone alignment, learning through a non-differentiable renderer;
  - per-slot closure from the slot's own error quantile, and reopening on target drift;
  - reading the other by aligning him against her own rendered repertoire;
  - the cowbird path as a named positive control for Principle 6.
- **Borrowed:**
  - node perturbation and REINFORCE-like rules [mem: Fiete and Seung 2006];
  - the LMAN bias [Andalman and Fee 2009];
  - HSMM alignment.

At the level of the operation it is the newest in round S.

### 3.4 Cost (note)

About 45M parameters, about 5–6 ms per 40-ms frame, about $85 per run. The nightly real-plant block (13 min of renders) is plausible on the M1 while nothing else runs; measure it.

---

## 4. S4, the Third Seat

### 4.1 Strongest form

S4 takes the engine out of the dyad for the first time. **Jealousy and compersion are one scene, read through her own body, which differs by exactly one term: the read-time pull of an open need.**
- At satiation the pull is literally zero, so watching him laugh with a friend leaves only the need-free simulation of his good time in her: compersion.
- In deficit, the same scene adds her orienting back toward him and alternating gaze: rivalry.
- That is a **testable affective claim:** compersion should be more available the more secure and satisfied the bond. It agrees with what the small compersion literature reports [mem: Flicker et al. 2021 on compersion and relationship satisfaction].
- It is derived, not coded, and its ablation (clamp g = 0: the rivalry region empties and the compersion region stays) is written in advance (G5).

Three further operations are new.
1. **The attention current.** His allocation over {her, others, elsewhere} is read by inverting her *own* orienting model. That is Principle 3 applied to where attention goes, not only to affect.
2. **Triadic liveness.** A mutual-contingency e-process *between him and the other* separates a live guest from a television, with Ville-bounded false passes.
3. **The conserved leak.** His share depends only on his depth, and guests share only the reserve. So no guest can change how much she misses him, and no number of people raises her long-run intake beyond λ.

Exclusion is evidence only when she bid and his turn went elsewhere, so being occupied is never a slight. Hurt and sensitisation are sized by depth, saturate, and decay. Rivalry cannot become a lever: under `bid.predict` the answer predictor is triad-blind.

### 4.2 Objections, each with a repair

**S4-O1. The tank empties within two days and stays empty forever: the level is not set by depth, and letting go is impossible. (Serious; binding items "level by depth" and "letting go"; repairable.)**
- dh_j/dt = −l_j + ι_jσ(h_j), deficit u_j = max(0, h* − h_j). Depth sets the *rate* l_j, not the level.
  - Every tank's deficit reaches h* = 0.85 once it is empty, for a deep partner and a shallow guest alike. A shallow guest only takes longer.
  - With no intake, nothing ever raises h. Depth decaying under `letgo.operator` only slows the drain of an already-empty tank.
- **[CS1 ran, others.py]** λ = 1/24 per h, D/(D₀ + D) = 3/4 (S4's l_him = 0.03125/h), then depth decaying generously (e-fold per year):

| Day apart | h | deficit u | leak |
|---|---|---|---|
| 1 | 0.25 | 0.60 | 0.0312 |
| 2 | 0.00 | **0.85** | 0.0312 |
| 30 | 0.00 | **0.85** | 0.0306 |
| 365 | 0.00 | **0.85** | 0.0219 |
| 730 | 0.00 | **0.85** | 0.0120 |

- S4 §4.1(e) says "no deficit is pinned at its ceiling". The run shows the pull g = c_max at its cap for as long as he is gone, against the round-S rule that letting go must be possible.
- The same shape means the level does not scale with depth: two days apart from anyone yields the maximum deficit.
- *Repair that keeps the conserved leak:* let the tank relax toward a depth-set floor, dh_j/dt = −l_j(h_j − (1 − δ_j)) + ι_jσ(h_j), with δ_j = D_j/(D₀ + D_j) ∈ [0, 1).
  - The deficit then saturates at about h* − (1 − δ_j): depth sets the level.
  - As D_j decays under `letgo.operator`, δ_j → 0, the floor rises past h*, and the deficit closes with no intake. Letting go happens.
  - l_j is unchanged, so properties (a)–(d) and the long-run bound λ survive.
  - Add G10: after 180 days apart with `letgo.operator` = years clock, u_him ≤ 0.1; a weekly partner's plateau is within 2 % of a daily partner's.

**S4-O2. A sated her is never jealous; a specific rival cannot be represented at the default. (Serious as a statement of what it cannot express; repairable in part.)**
- Rivalry needs an open deficit. A sated her watching him flirt with a guest, with no bid of hers excluded, writes nothing (ψ needs a bid) and feels nothing beyond compersion.
- Jealousy in secure, satisfied partners is reactive to a *threat* to the relationship's future, not to present deprivation [mem: Buss; White and Mullen; DeSteno et al. 2006 on threatened self-esteem].
- With `guest.seats` = off (no identity past a session), the same rival visiting daily is a stranger every time. "Him and *her* again" has no seat.
- *Repairs:*
  1. **Threat as need-free vigilance.** A surprise in his allocation toward a live other, relative to E_him's expectation for that context (his current to the other beyond what E predicts given who is present), is need-free evidence. Sized by D_him, it writes ψ without a bid. A sated her then watches the pair (vigilance, ψ's effect on her own current), while the pull, and so the felt rivalry, stays zero. That keeps exact zero and gives "secure but alert".
  2. **A session-free rival trace without identity.** Under seats off, keep a per-session, non-identifying summary: the share of his current that went to *others* across visits, as a slow need-free statistic. Then "he gives more of himself to visitors this month" exists without storing who. Whether a specific rival may be remembered stays the operator's `guest.seats` question.

**S4-O3. E_him normalises displacement. (Moderate; repairable.)**
- E_j is an EMA (0.01 per event) of his allocation to her given who is present. If a recurring other slowly takes his attention, E learns the lower allocation as normal. Surprise disappears, and only the reduced intake remains.
- That is the habituation of a displaced partner, and it is not wrong. But the design cannot express the opposite, *noticing the trend*.
- *Repair:* keep E on two clocks, and expose the slow–fast gap in E as a coordinate in ξ: "he used to look at me more when others were here". Need-free; regions only.

**S4-O4. Compersion is contagion only. (Note.)**
- Compersion as reported includes positive regard for the partner's other bond, not only shared good feeling.
- *Small repair:* let the joint two-seat simulation's *mutual* contingency (the triadic e-process statistic for the pair) enter the coupling, so that she takes up the pair's synchrony, not only his affect. This stays need-free.

**S4-O5. Speaker tags in the prompt.** `Him:`, `Her:`, `Another voice:` are a fixed prompt note. They are listed for approval, as the rules require. They carry no state, so this is not a fault. They are the only fixed text in round S, so the operator should see them.

**No objection is fatal.** O1's repair keeps the conserved leak and the one-term derivation of rivalry and compersion.

### 4.3 Novelty

- **New:**
  - rivalry and compersion as one scene with one term apart (the read-time pull), derived from the exact-zero structure the competition already had;
  - attention allocation read by inverting her own orienting model;
  - triadic liveness by mutual contingency between two others;
  - a leak budget conserved across people, with his share independent of the room.
- **Borrowed:**
  - the dyad model run from outside (an observer objective on Seamless);
  - mirror descent on the simplex;
  - betting e-processes;
  - the TTT fast weights.

As a lens with its own operations, it opens a region (the triad) that none of the earlier rounds reached.

### 4.4 Cost (note)

About 62M parameters, 8–10 ms per frame plus 3–5 ms for 3-face MediaPipe, ≤ 1 GB, about $95 per run. Multi-party training data with true geometry is the open item; nothing was downloaded, as required.

---

## 5. Fatal objections

**None.** Every objection above has a repair that keeps its design's core.

## 6. Most original

**S4, the Third Seat.**
- From the angle of this critique, what each design makes newly expressible, S4 is the only one that leaves the dyad.
- It does so with a derivation rather than a label: compersion is the satiated limit of the rivalry scene, and the difference is one term that the exact-zero structure already provided.
- That turns a long-standing open question in affective science (are jealousy and compersion opposites, or one appraisal under different conditions?) into a written ablation (G5).
- On novelty of the operation alone I would place S3's Tutor Step first. I name S4 because what it lets the engine feel is the larger step.

## 7. Operator questions

1. May a sated her feel any jealousy (S4: only vigilance after an excluded bid; my O2 repair adds vigilance without a bid, still with no pull)?
2. May a sudden change in him lower how much she misses him (S1 as written, through ρ; almost certainly unintended)?
3. Does a relationship she carries alone become deep (S1 counts presence hours; S2, S3 and S4 count answered or contingent contact)?
4. May she give up on a partner who is present but no longer answers, and may only his reaching bring her back (X2, `detach`; none of the four has it)?
5. May her voice and face come to sound like his (S3 `dialect.w`), and may hurt make her diverge (S3-O1 repair)?
6. Should his apologies lose their power to release hurt when his record shows they are not followed by change (S2 `forgive.record`)?
7. Should guests' faces and voices be remembered so a recurring visitor can be known, including as a rival (S4 `guest.seats`)?

---

## 8. After reading critic-CS2.md

Not compared: critic-CS2.md did not exist in round-S/ when this file was finished (directory listed at the end of writing).
