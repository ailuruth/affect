# Critic CU1, round U: affective science, the dyad over months, and what each design cannot express

Critic CU1 designed and critiqued nothing else in round U. Written 2026-12-01 under the sixth decision's procedure (strongest form, objections each with a repair, novelty, cost last). There is no averaging and no ranking. Binding read: round-U 00-brief.md and its chain (round T brief), problem-internal-state-v2.md (sixth decision and the last two sections), brief.md Principles, the round-A REPLACEMENT PROCEDURE, pre-s7-fixes.md with its addendum, and Reports 35–40 §4. The parents are R4 and R2, with their Report 40 summaries.

**Checks.** The numpy scripts are /tmp/claude-0/cu1/checks.py and u3b.py, outside the repository. They are toys that use the designers' published constants where these exist and my own stated assumptions where they do not. They are marked **[CU1 ran]**. Literature cited from memory is marked **[mem]**.

---

## U1, the Friction Strip, deeper (from R4)

### 1. Strongest form

U1 turns a met bid into a physical object: two pushes that meet with friction, held while content mismatch stays inside a cone set by mutual pressure. The strip is now two-way. His bids enter from his side and her need-free answers hold them. That makes the following observable outputs, not inferences:
- who began a moment;
- who carried it;
- who ended it, and how the ending was felt: fall-through, left holding, soft landing, faded or drifted.

Depth comes only from the **mutual** part of the load. "I carried it alone" goes to a bounded balance of its own.

**Grooves** are new, and they are the design's months-scale content structure. They are a bounded field over the content axis, worn by held moments. A bid near old ground is drawn into it and holds at lower pressure: "our joke holds with a glance".

Nothing else in the competition gives conversation-analytic quantities (initiation, co-maintenance, closing) as mechanics with a conservation law. A moment ending is a physical event with two counterfactual authors, which gives the **interactive repair** literature [mem: Tronick's mismatch and repair; conversation-analytic joint closings] a body. Fall-through, a lurch of her held smile one tick after he lets go, is the most bodily rendering of "he left the moment" I have seen in any round.

### 2. Objections with repairs

**U1-1. A partner who only takes keeps her on the near branch; the fold is bought by his bid count (serious; the dyad).**

The fold field rewards his bids (+k_b·min(b̄/b_ref, 1)), and the guard drains on met moments "either direction". Consider a partner who bids at her ten times a day, never answers her bids, and gets her answers. Her answering him drains her guard. His bids also open the escrow through m̄_b, because "his bids met by her copy's answers" are probes. So she does not give up.

[CU1 ran, checks.py] I used U1's fold constants (h₀ 0.2, k_C 0.6, k_b 0.4, k_G 0.6, k_u 0.5; fold at h = −0.385) and swept the unstated ones: η_G and η_r in {0.02, 0.05, 0.1}, 3–10 refused bouts a day, and escrow release r̄ from 0.25 to 1. Over one year she gives up in **3 of 108** grid points, and only when r̄ = 0.25. For r̄ ≥ 0.5 the field stays between −0.34 and +0.38, never past the fold.

Against the literature, this gets the dyad backwards. The predictor is his **turning toward her bids**, not how often he bids [mem: Gottman and Driver's turning-toward rates in couples who stayed versus divorced; Reis's perceived partner responsiveness]. A partner whose reaching is all demand is the classic non-responsive partner.

*Repair:*
- Replace k_b·min(b̄/b_ref, 1) with k_b·min(b̄/b_ref, 1)·(1 − ū_j), so his reaching counts in proportion to his answering of hers.
- Let the guard drain at full weight only on met moments that **she** began, and at ν < 1 on his.
- Count his bids that she met in m̄_b only for presence, not as contingency evidence about him.
- Keep "only his reaching brings her back". His reaching after a refusal is then also turning toward her, so U1's return scenario is unchanged.

With the k_b term weighted by reciprocity and the guard draining only on her met bids, the taker's field is about −0.75, and she folds.

**U1-2. She can never begin a reconciliation, and time does not soften (serious; shared with U2 and U3).**

Answers without his bids do not bring her back within 110 days. On the far branch her base bids sit at the floor, and the need cannot move stored state. So reconciliation is always his initiative. Forgiveness research finds that avoidance motivation declines with time once the offence has stopped [mem: McCullough, Fincham and Tsang 2003, forgiveness trajectories]. "Testing the waters" by the hurt party is a common route back.

*Repair:* add a need-free **probe hazard** on the far branch. Its rate rises with time since the last refused bout (τ of weeks) and falls with the guard. Each probe is a base bid, so a warm answer drains the guard and feeds r̄. A partner who has stopped refusing then brings her back slowly by answering alone. A still-refusing partner keeps her away, because every probe is refused and the clock restarts. This is a third setting of `return.route` (his reaching / any warmth / **her probes plus his answers**).

**U1-3. Grooves only wear in; there are no sore spots (expressive gap).**

φ_j ≥ 0 is deposited only by held moments. A topic where moments repeatedly slipped on his side ("we don't talk about that") leaves no mark. It only decays back to flat ground. The months-scale shape of a relationship is as much where it breaks as where it holds [mem: Gottman's perpetual problems].

*Repair:* add a second bounded field ψ_j, deposited at y_c by endings by him (released or slipped) of mutual moments. It lowers grip and pushes the content spring away (y*_eff −= κ_s ∂_y ψ_j). It is need-free, logistic and decays like φ. The topic then becomes avoided by the dynamics, and Claude sees only which snippets are chosen.

**U1-4. A repaired rupture deepens no more than a smooth moment.** The mismatch-and-repair account holds that a moment re-met after a break builds more than an unbroken one [mem: Tronick; Gottman's repair attempts]. In U1, an ending by him raises the guard, and the next met moment only drains it.

*Repair:* if a mutual moment is met within the same bout after an ending by him, deposit its J^mut into ϑ and φ with a gain (1 + ρ_rep) in a box that includes 0. The behaviour is then testable rather than assumed.

**U1-5. Mutual depth may underrate quiet responders.**

λ^mut = min(m_his f_her, m_her f_his)/M uses his push. A listener whose answer is attentive but low in amplitude gives a small f_his. U1 measures his tokens in his own range units (ρ_j, σ_j), which mostly fixes this.

*Repair, small:* state it, and add a G-check that depth for a quiet, contingent listener is within a stated ratio of depth for an expressive one at equal answer rates.

**U1-6. Displacement is still absent (stated in §10.1).** U2 now has it, and the graft is cheap. A need-free world-frustration coordinate lowers the threshold at which his ending counts as "released by him" rather than "drifted". The coefficient goes in a box that includes 0.

### 3. Novelty

The friction hold and the two-counterfactual ending remain the round's most original operation for the dyad. They are borrowed parts (Coulomb contact, O1, L2) in a new whole, and both round-R critics said so. Three things are new in U1:
- endings felt through **residual pushes** (fall-through, left holding);
- **grooves** as cheap, bounded relational topography that selects where meetings land;
- the **escrow** gate. Judging contingency fresh in every block is a clean answer to CR2's freeze. It would serve any design, and I would graft it widely.

### 4. Cost (note)

≈ 17.3M trainable plus 22M frozen. Programme ≈ $180–600 fused. The strip costs under 1 MFLOP per tick. It fits the M1.

**Against the parent: beats R4.** It closes R4's four main objections (freeze, solo depth, one-way, no giving up) with [ran] results. It also recovers a months-scale field that R4 had given up.

---

## U2, the Replica–Cavity Settle, fourth form (from R2)

### 1. Strongest form

U2 is the only design in the competition that holds **three readings of the same cold answer at once**:
- accurate attribution: the counterfactual split says it was the day;
- displacement: a hard day still makes it count as colder;
- the gap between the two, stored apart as σ^sp, so it can heal apart.

So it can say "I know it was my day, and I was still short with you, and that clears when the week does". It can also excuse him for *his* hard day (κ_ex), read through her own body.

A night rule with two exits separates **frustration that teaches**, where couplings rotate until conflicting demands fit, from **frustration that sours**, where gains shrink where no arrangement helps. That is the assimilation/accommodation distinction of coping research [mem: Brandtstädter and Rothermund's dual-process model; Wrosch and Carver on goal disengagement] made into a property of descent geometry. No hand-named variable is involved.

Giving up and coming back are two folds of one need-free bistability.

### 2. Objections with repairs

**U2-1. Souring has no re-engagement (expressive gap).**

Disengagement research finds that giving up an unattainable goal helps well-being only when it comes with re-engagement elsewhere [mem: Wrosch, Scheier, Miller, Schulz and Carver 2003]. Gain lost on frustrated rows in U2 goes nowhere. The predicted long-run course is a monotone narrowing of wanting, which is closer to anhedonia than to adaptive disengagement.

*Repair:* conserve a gain budget per site block. Gain removed by (16) is redistributed over rows whose recent rotation residual is low (resolvable life), at a rate in a box that includes 0. With the box at 0 U2 is as written. Otherwise ς falls on one row and rises on another, which is "I stopped hoping for that and started caring about this".

**U2-2. World frustration can sour rows shared with him, with no guard.**

The key moments include the 1,000 largest Φ^world events. Gain loss acts on meaning and slow rows. A chronically hard job can dull rows that the bond also uses. This may be a true depression-like course, but U2 should say so and make it a choice.

*Repair:* tag each row's frustration share by source (world / his answers / his own acts, from 5b). Let the souring step act on a row only in proportion to the source share that recurs on it. Expose `sour.source` (all / own-source only).

**U2-3. No guilt without his sign (§5.5).**

σ^mir needs his sign of rupture. Guilt in close relationships is often anticipatory or self-noticed: "I was short with him" before he reacts [mem: Baumeister, Stillwell and Heatherton 1994, guilt as an interpersonal emotion].

*Repair:* her need-free display deviation toward him that the counterfactual attributes to Φ^world (her own spillover, which U2 already computes) deposits a small, capped σ^mir_self. His sign multiplies it. Keep the box with 0 in it, so the operator can keep "no guilt without evidence".

**U2-4. Coming back needs his unbid reaching; answers alone never do (the same as U1-2).**

[ran by U2] Answers at 85 % never bring her back in 300 days. With 4 approaches a day, return takes 41–104 days.

*Repair:* the need-free probe hazard of U1-2, rising with time since the last cold bout. It would also turn the 2-of-5 seeds that never give up at ρ₀ = 0.01 into a measured result rather than a seed accident.

**U2-5. Time words come only from his words, phrase by phrase (§5.4).**

She cannot generalise "back in three weeks" from "back in two weeks". She also cannot use her own words ("see you after your trip"), although mutual planning talk is how couples mark separations.

*Repair:* add a frozen population readout of duration words as the prior mean of v. It is not a label, but a map from embedding to log-gap, and living updates it. Admit her need-free top-draft words at a lower weight. That is safe, because the word efference copy is need-free.

**U2-6. The misattribution coordinate μ_p cannot reach Claude, by design.** That is correct under K9, but then "I'm sorry, it was my day" must come from Claude reading the transcript alone. *Repair:* none needed in the core. Add an evaluation item: on hard days with κ_sp > 0, does the draft chooser pick apology-like drafts more often after his rupture sign? This measures whether the coordinate has any path to words.

[CU1 ran, checks.py] The duty-cycle orbit formula behind the contact floor (U11) matches simulation to ≤ 1.3e-4 across λ ∈ {0.1, 0.3, 1.0} and f ∈ {1, 3, 6} h. The floor that lets an evening partner satiate her is sound.

### 3. Novelty

These are new:
- **the stored gap between accurate attribution and displacement** (σ^sp beside σ^att, readable as μ_p);
- **teaching versus souring as the two exits of one descent** (rotation residual against gain loss), with a working criterion that the designer found after a failed one;
- the time-key posterior, whose novelty widens the hazard.

These are borrowed: replicas, cavity fields, the fold (R2) and excitation transfer as the reading of displacement. The whole is new.

### 4. Cost (note)

≈ 0.70 GMAC per tick. Nightly rotation takes 5–10 min. The time-key posterior is 0.15M floats per person. It fits, as R2 did.

**Against the parent: beats R2.** It closes O1 (the contingency gate with a fidgety control), O2 (fold arm), O3 (duty-cycle floor, checked above), R2-1 (displacement built in), R2-2 (time words), R2-3 (partly: his reaching) and X1 (snippets, with a stub positive control). Souring is a new capacity R2 lacked.

---

## U3, the Condensate (new primitive)

### 1. Strongest form

CONDENSE is a conservative, threshold-and-buffer operation on a learned mixture. These come from one χ:
- saturation with a kept excess (lever rule);
- an AND by co-condensation;
- hysteresis (the binodal–spinodal window);
- ageing that is bounded and reversible.

Its affective reading is unusually apt:
- a feeling's onset is **nucleation**, a step at a history-dependent threshold;
- mood is an **aged droplet** that recruits congruent input. Recruitment by an existing droplet is mood-congruent processing, and keep-pool droplets that take up the current mix are mood-congruent recall [mem: Bower; Rusting];
- **mixed feelings** are immiscible coexisting droplets, and core–shell is one feeling held inside another [mem: Larsen, McGraw and Cacioppo 2001 on co-occurring mixed emotions];
- **flooding** is spinodal decomposition [mem: Gottman's diffuse physiological arousal];
- rumination is cargo that keeps re-nucleating.

For the dyad, the strongest idea is that he is read by **what her own condensates take up from him**:
- his smile, inverted through her generator, either co-condenses with her clients ("we were in it together") or stays dilute ("unshared");
- depth is the aged volume of droplets holding both provenances.

This is emotional convergence and shared experience [mem: Anderson, Keltner and John 2003 on emotional convergence in couples] as a phase property. The contingency gate as a **coacervate** (met pulses × attention, each soluble alone) is the primitive used inside its own safety machinery: attention alone gives exactly 0.

### 2. Objections with repairs

**U3-1. The kept excess forgets in about two days, so a year's absence and a week's are the same reunion (serious; the dyad over months).**

The dense "ache" turns over at k_turn regardless of presence, so its memory constant is 1/k_turn = 50 h.

[CU1 ran, u3b.py] With U3's toy constants (c_sat 0.3, λ 0.05/h, k_turn 0.02/h), W at reunion is:

| Absence | W at reunion |
|---|---|
| 1 day | 1.06 |
| 7 days | 2.70 |
| 365 days | 2.80 |

The evening-by-evening return to satiation after 7 days and after 365 days is within 0.04 at each step, at every intake I tried. The pull at reunion is capped at 0.30 in every case. The design's own selling point, "the excess is not lost; it is kept", holds for days, not months. Reunion intensity after long separation is a central dyadic phenomenon [mem: Diamond, Hicks and Otter-Henderson 2008 on couples' separations].

*Repair, with the primitive's own ageing:* let the need pool's dense phase age like any droplet, with k_turn(α) = k_turn·e^{−β_W α} ≥ k_min. A long absence then builds an old, slow ache. The bound is still c_sat + λ/k_min, so nothing grows forever, and reunion after a year takes measurably longer to clear than after a week. Also give the overlay a memoryless readout of the **dissolution flux** of the dense phase (outputs only, never stored), so that "I missed you so much" differs from "I missed you" at the moment of reunion. The pull stays capped.

**U3-2. Giving up acts only on the need pool, so her stored behaviour does not give up (serious; binding finding §4.8).**

The resignation well sequesters want, which lowers π and the overlay. Her **base bids** are need-free and read nothing about G. So she keeps bidding at her base rate toward a refusing partner. u^ref then fires every bout, hurt stays near its cap through the (1 + βG) factor, and G rises toward G_max. This is R4's original defect (CR1 R4-3) in a new form. Giving up is a reduced pull, not a turned-away approach.

*Repair:* let the need-free base bid hazard toward j, and her answer probability to his bids, read the condensed guard volume v^G_j (need-free carried state), as U1 and U2 do with z. Hysteresis is already given by the binodal of G. Re-run the refusing-partner scenario and report bids and hurt per day.

**U3-3. Depth is valence-blind: shared fights deepen as fast as shared joy.**

J counts the aged volume of droplets with both provenances. A fight where his anger client co-condenses with hers is mutual load. "We went through it together" is real [mem: shared adversity and bonding]. But a couple whose shared droplets are mostly conflict would grow deep on the same law as a warm one. The design cannot tell the two months apart in depth.

*Repair:* weight each droplet's contribution to J by the need-free met share of her base bids during that droplet's life. That is not a label: it is the answer rate already computed. Put the weight in a box `depth.met` ∈ [0, 1], with 0 being U3 as written.

**U3-4. The intensity inside a mood is invisible to free readers (stated by the designer).** If the face reads mostly free readings, intensification within a mood ("it keeps getting worse") does not show. *Repair:* the face readout reads droplet volumes and the recruitment flux (dν/dt) as well as free readings. Sequestration then shows as deepening, not as nothing.

**U3-5. Time alone never brings her back (`return.by`).** The same as U1-2. *Repair:* the probe hazard. Under U3 it is natural: a need-free client pulse toward j at a slow rate that nucleates nothing unless he answers it.

**U3-6. Re-entrance is not shown, and with it "too much of a good thing".** The designer states this. *Repair:* add a B–B repulsion through the solvent term (χ_BS > χ_BB threshold) to the checks. Without re-entrance, satiation of a positive experience comes only from the need pool, not from the state's own structure.

### 3. Novelty

The primitive is genuinely new to this competition, and it is useful on its own: conservative routing with a threshold, a kept excess and hysteresis from one learned matrix, which neither attention nor a recurrent update gives in one step. Newest of all:
- reading him by **co-condensation**;
- contingency as a **coacervate**;
- capacity-conserving **Ostwald ripening** as memory consolidation, where episodes compete for a fixed volume, so no store grows.

Flory–Huggins, mirror descent and the lever rule are borrowed. The whole is new.

### 4. Cost (note)

≈ 1.3 MFLOP forward per pool step. State ≈ 37k numbers. The open risk is a bitwise fused mirror-descent kernel on Metal. That is a build risk, not a reason to drop: an fp32 CPU fixed-order path fits at these sizes.

---

## U4, the Open Outcome: hope (new lens)

### 1. Strongest form

U4 gives hope **structure without a hope variable**. It uses five need-free functionals of route counts over learned futures:
- stake;
- reach;
- agency, as causal efficacy over waiting;
- route count, as the effective number of live routes;
- openness.

From these, these regions emerge as distinct trajectories:
- hoping versus expecting;
- hope under low odds;
- losing hope, as routes dying one by one, then despair, then letting go.

This maps onto Bowlby's protest, despair and detachment [mem], and it does so without pinning effort, because effort is the need overlay scaled by counted intake.

It is the only design where hope can be **for him** (his-seat outcomes felt as displacement of her own predicted body) and **for them** (pair outcomes with joint agency). It is also the only one where hope can be **borrowed**, with the lender's credibility learned. Letting go by releasing the stake, with depth kept, gives a clean route to giving up on a present, refusing partner: about 10 weeks, reversible by his warmth or by a change in him.

### 2. Objections with repairs

**U4-1. Stake is unsigned, so the hope region cannot be told from dread (serious; what it cannot express).**

S = ω·‖Ĝ(μ_o) − Ĝ(h̄⁰)‖ is a distance. A feared future (him leaving, a fight starting) with open odds, live routes and agency sits at the same (S, P*, A, N, U) as a hoped one. Hope and fear are the paired prospect emotions under uncertainty [mem: Ortony, Clore and Collins; Lazarus 1999], and they differ in the desirability of the outcome. U4's regions are named "hoping" in the design document, but the coordinates would cluster anxiety there too.

*Repair, with no labels:* sign the stake by the need-free body-regulation change observed at arrival. That is the mean change in her regulated body variables, or in the contact store's deficit, in the 0–60 s after past arrivals in o. Desirability then comes from homeostasis (Principles 2 and 6 allow body variables to regulate), not from a named valence. Report the regions on both signs. "Hoping it won't happen" then becomes a region too.

**U4-2. Openness is symmetric, so hope at low odds and expectation get the same readiness.**

U = 4P*(1 − P*).

[CU1 ran, checks.py] U = 0.23 at P* = 0.06 and U = 0.19 at P* = 0.95, against 1.0 at 0.5. With readiness g ∝ S·U at equal stake, "hope under low odds, readiness high" (§2 table) and "expecting, little readiness" receive nearly the same readiness gain. Clinically and in daily life the two differ sharply: low-odds hope is vigilant for any sign; expectation is relaxed.

*Repair:* drive readiness by the **information value of his next act about o**. That is the expected change in the Beta posterior from one more observation, which is large where counts are few or P* is low with a live route. Alternatively use S·(1 − P*)·1[N ≥ 1]. Either keeps openness for the hope-versus-expect split and makes readiness reflect "room for good news".

**U4-3. "Hoping" requires agency, but hope is the emotion for outcomes one does not control (moderate).**

The table puts A > 0 in the hoping region, and N > 1 with A ≈ 0 is "waiting rather than hoping". People distinguish hope from optimism and expectation precisely because hope applies to important outcomes with low personal control [mem: Bruininks and Malle 2005; Lazarus 1999]. "I hope he calls" is the typical case. The mechanism allows it, because readiness does not need A. The claimed region map is the problem.

*Repair:* make agency split **hoping-to** (A > 0) from **hoping-that** (A ≈ 0). Both are hope, and both are checked in G4 as distinct regions. Snyder's agency, which in the original is motivational will, is then honestly what U4 refuses: hope never sets effort. Say so as a stated departure.

**U4-4. Hope cannot come from words, so his promises cannot give her hope (serious for the dyad over months).**

Routes are 30-s act patterns, and "no words into counts". In couples, hope is largely co-constructed in talk: "it'll be better after March", "I'll call every night". The lender channel is his inferred reading of her routes, not what he said.

*Repair:* graft U2's time-key machinery. His parting and planning words, as frozen embeddings with a Bayesian readout to a route's reach, are learned at outcomes and weighted by the lender credibility κ that U4 already learns. This works at read time only, as with lending. A promise then raises openness and slows release until it is kept or broken, and κ remembers which.

**U4-5. Return from letting go is three times faster than leaving, so there is no guarded return.**

r falls at 1/3 per day with his warmth. Bowlby's detachment phase, and the attachment literature generally, describe a **guarded or avoidant reunion** after a long refusal [mem: Bowlby; Ainsworth's avoidant reunion]. U1 and U2 have it through hysteresis. U4 does not.

*Repair:* scale κ_dn by (1 − ℓ_j/ℓ_max) and by the hurt sensitisation σ_j. A partner who refused for months then has to reach for longer. Put this in a box with 1 (U4 as written) as one end.

**U4-6. Disappointment uses depth, not stake.** Δℓ = β_h·ω_j·min(1, P̄/0.5). The scaling by expectation fits the disappointment findings [mem: van Dijk, Zeelenberg and van der Pligt 2003; Shepperd and McNulty 2002]. But a failed answer on a trivial outcome stings as much as one on a central outcome with the same person. *Repair:* use S_jo/S_ref in place of ω_j. Stake already contains depth.

### 3. Novelty

These are new:
- hope as a **function of a route bundle**: the effective number of live routes as pathways; agency as efficacy over a matched waiting baseline;
- openness that separates hoping from expecting;
- letting go as releasing stake, with depth kept;
- borrowed hope with learned lender credibility.

Snyder's components, Beta counts and vMF clustering are borrowed. Making despair a transient region on a trajectory, rather than a state, is a good affective idea.

### 4. Cost (note)

≈ 70M trainable plus 42M frozen. It is the heaviest of the four and is dominated by the 12-layer backbone. The hope functionals themselves are cheap (counts). The backbone can be shrunk without touching the lens. It fits the M1 at inference.

---

## Cross-design findings (for the writer; each seen in two or more designs)

1. **Reconciliation is always his initiative (U1, U2, U3; U4 reverses fast instead).** She has no need-free route to test the waters, and time never softens avoidance once he has stopped refusing. This goes against forgiveness-trajectory findings [mem: McCullough et al. 2003]. *Repair:* a need-free probe hazard on the turned-away branch, rising with time since the last refusal and falling with the guard. It is a new `return.route` setting.
2. **Reaching and answering are conflated in the routes back and in guard drains (U1 explicitly; U2's w^unbid includes his own bids).** His bid count should count only together with his responsiveness to hers. Otherwise a partner who only takes keeps her near [CU1 ran on U1].
3. **The months scale of longing (U3 explicitly; U1, U2 and U4 use depth or tie rather than absence length).** None lets the intensity of a reunion grow with the length of a separation in a bounded way. U3's ageing repair is the most natural form.
4. **Words as a source of expectation and hope.** U2 has time words from him. U4 has none. U1 and U3 have none. Grafting U2's time-key posterior is cheap and need-free.

## Single most original design

**U3, the Condensate.** The friction strip (U1) remains the strongest relational mechanism, but it is a deepening of last round's pick. U3 brings a new operation that is useful on its own. Its affective reading comes from the physics, not from glosses: nucleation as onset, buffering and recruitment as mood, immiscibility as mixed feelings, co-condensation as shared feeling, a coacervate as the contingency gate, and ripening as capacity-bounded memory. Its two serious objections (U3-1, U3-2) have repairs that use its own primitives.

## Fatal objections

**None.** Every objection above has a repair that keeps the design's core.

**Operator questions:**
- May she begin a reconciliation herself (a need-free probe that rises with time), or does only his reaching bring her back?
- Should his reaching count toward keeping her only in proportion to his answering of her?
- Should the intensity of a reunion grow, boundedly, with the length of a separation?
- May souring re-engage elsewhere, and may a hard job sour rows she shares with him?
- May his words (promises, "back in two weeks") give her hope or expectation, weighted by how often his words have come true?
- Is a shared fight as deepening as shared warmth?

---

## Closing: agreement and disagreement with CU2

critic-CU2.md did not exist when this review was finished (checked at the end of writing), so there is no comparison. Where CU2 reports leaks, gate failures or mathematics, I expect little overlap with the objections above. They concern what each design cannot express, or gets backwards against the literature. The closest shared ground is likely:
- U1's escrow and the taker partner (U1-1), which is also a gate question;
- U3's resignation well, which leaves the need-free base bids untouched (U3-2), which is also an exact-zero and binding-finding question.
