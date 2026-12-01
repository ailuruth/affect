# Round D summary: deeper versions of B1–B5

Written 2026-12-01 by a separate writer who designed and critiqued nothing in this competition, from round-D/00-brief.md, the five designs D1–D5, the three critiques critic-CD1.md, critic-CD2.md and critic-CD3.md, and candidates.md's round-D section. Figures are copied from those files. All costs, sizes, timings and numerical checks are **estimates or scratch calculations**; nothing has been built or trained.

## 1. Status

**What round D was.** Under your decision on report 24, each of the five round-B designs was rewritten in depth by its own designer: D1 from B1, D2 from B2, D3 from B3, D4 from B4, D5 from B5. Each rewrite had to answer every objection its two round-B critics raised, work its core out further, take round-C parts ("grafts") only where they earn their place, and meet the round-C shared findings. The B files stay as they were.

**Reviews.** Three critics who designed nothing in this round: CD1 (affective science, the pair, what a design cannot express), CD2 (machine learning, training on Seamless, the Mac, months of living), CD3 (novelty, the mathematics of the operations, the principles). Thirteen reviews in all: D1, D3 and D4 had three each (CD3's review of D3 was a lighter one, of the core step and the responses); D2 and D5 had two each. Every critic followed your sixth decision: strongest form first, objections each with a repair, novelty, cost last. Nothing was averaged.

**Fatal objections: none.** Every critic found a repair that keeps each core. Nothing is dropped.

**Most original, one pick per critic:**
- **D2, the joint dyad:** CD1 (close second: D4).
- **D5, the Resonant Core:** CD2 (close second: D3) and CD3 (close second: D4).

**Does each D beat its B parent?** All three critics who asked say yes for every design. D1 beats B1 on substance, but CD2 and CD3 make that conditional on one text repair (its switch for self-caused warmth is written two opposite ways); CD1 says "yes, clearly". D4 answered its round-B objections most completely of the four CD1 read.

**Nothing is put to you for choice.** Under your decision on report 24, no choice is pending until you say otherwise. Every candidate from rounds A, F (fresh-eyes), B, C and D stays available, and report 24 §7 (a)–(k) stay open.

**Terms.**
- **Seamless:** about 4,000 hours of two-person conversation video; every design trains on it. Sessions are short, so anything slower than about an hour is set by living, not by training (CD2).
- **The bond:** the agent's innate need for contact. **Intake** relieves it; **exact zero** is the required property that its pull vanishes exactly when the need is met.
- **Liveness:** whether he is really answering her now, rather than a recording. Designs test it with **the instrument**: small logged random variations in her own timing and choices, so what he does because of her can be measured.
- **s_ans:** how much of a warm answer that she herself provoked counts as bond food. This is report 24 §7(a).
- **K9:** Claude sees only the transcript, the clock and at most three verbatim lived moments; the core picks among Claude's drafts. Any new fixed prompt text needs your approval.
- **Fused kernel:** custom GPU or Mac code several cost figures assume; none is written yet. **M1:** your Mac, which must run the state in real time in about 3 GB.

## 2. The five designs

### D1, the labelled reactor, deeper (from B1)

**What changed.** B1's state was a chemistry in two vessels, hers and one clamped to his face and voice, with every molecule labelled by origin. D1 states its one law as a theorem: mass action with detailed balance is a gradient flow, so context, attention, fatigue and a trusted partner's presence can enter only how fast and by which route matter moves; needs only where it settles; evidence about him only through sealed ports. Liveness becomes chemistry: her random probes and his responses meet in coincidence reactions feeding a switch that holds steady during his warm monologue and falls to exactly zero for a source that does not answer her. His signal is split three ways (her echo, his answer to her, his own warmth); echoes never feed, answers feed at s_ans. Six origin labels; a few "chiral" sites route his-owned and her-owned distress differently, so ownership reaches the face. Hurt (a rebuff, his coldness) and anticipation ("he usually comes at six", lateness) are new pools of matter. A fast-fading satiety pool gives the after-effect seen in mice.

**What is now possible.** CD1: the age and owner of a mood ("partly his, from yesterday"), rumination as measured re-entry, and tiredness told apart from loneliness, which look alike on the face. CD1 adds a prediction the design can make: his distress becomes her personal distress when she is depleted and concern when she is not. CD3: the only design in which "context cannot move where she settles" is a theorem.

**Grafts.** Earned by all who rated them: the fixed echo kernel from C8 (without it, his growing mirroring of her, which is rapport, would starve the bond as the relationship deepens), load sharing as catalysis, the closed-form wanting vector, needs as "pore pressure" as a switch, and the same face reader in training and living. The per-person facets by factorisation (from C11) split the critics: earned for CD1, marginal for CD2, bulk for CD3 (make it a switch). The price level and wanting vector are analysis only.

**Stated results checked.** The theorem and the wanting vector pass CD3's checks (to 2×10⁻¹⁶ and within 1 %); the coincidence reaction holds exactly. Failed: switch (a) is written as a discount in its equation and table but as a weight in the prose, so the same setting has opposite effects (CD2, CD3). CD2's simulation found the liveness threshold scales as 1/probe size: with probes at a quarter size, even a partner who answers fully averages 0.15 against a replay's 0.01, and D1 shrinks its probes as it learns him, so "the better she knows him, the less live he looks". CD3: the theorem is long-run only; within a conversation context can still decide where she ends up.

**Main repairs.** One s_ans convention throughout (CD2 calls this required before the design can be put to you). Make the liveness test insensitive to probe size. Bind repair to the hurt it repairs (CD1). Let temperament scale the bond's constants, so attachment styles can be expressed (CD1). Restrict turn-phase inputs from the interior; replace the nightly learning method, which is biased on a driven reactor (CD2); name the integrator for which the theorems hold. Run the cheap learnability test first ($45–80, against a matched GRU).

**Cost.** About 17M parameters; $190–360 per main run with fused kernels ($570–1,800 without); programme $1.3–2.0k; 8–24 ms per tick, under 0.7 GB. CD2 agrees, but M1 inference depends on the Metal kernel: the C fallback takes 25–55 ms against a 66.7 ms budget.

### D2, the joint dyad, deeper (from B2; most original for CD1)

**What changed.** The agent still holds one joint state of the pair, with her feelings its view from her side. D2 adds a law about closeness (the shared information between the two halves): each time she reads him, the closeness left is at most what it was minus how much the reading moved her. Being moved spends closeness; only moving together, and the remembered relationship while he is there, earn it back, no faster than her own pace. Intake is now a level, the difference between two need-free twin copies, one shown only his warmth (from his resting face, scaled by his range, along her own contented displays) and one shown "he is at rest". Coldness carries no evidence, so it can never feed. His dynamics are hers worn by him; lack and fast satiety are separate; a per-person return field gives anticipation and lateness.

**What is now possible.** CD1: a stranger must move with her before he can move her; "clinging that drains" (a hungry agent reading harder without coupling more) as an attachment-style ratio; synchrony as a rupture-and-repair cycle. CD1's fill-in: acute deprivation predicts hypersynchrony and chronic, adapted deprivation predicts withdrawal, Feldman's two pathologies from one mechanism. CD3: the only design with an information bound on how far he can move her.

**Grafts.** Earned (CD1, CD3): C8's discount of warmth confounded with her echo ("I cannot tell whether you smile at me or with me" feeds little), C8's teacher that trains her model of him from his own run, C10's return field, C6's remap ("he is not who I thought"), load sharing scaled by familiarity. Bulk (both): the reduced braid from C3, which drives nothing; drop it to an evaluation probe.

**Stated results checked.** The spending law holds (minimum slack +0.21 nats over 200 random states), **but it is not quantum**: classically it holds with equality (CD3), so the core contribution survives the classical fallback, which CD1 counts in its favour. The "11 versus 4,095" comparison: the 4,095 holds, but the fair classical comparator is 63, not 11. "No thought changes closeness" holds for one step only. The bistability condition holds.

**Main repairs.** CD1: rename the spent quantity "openness" and define felt closeness from the slow baselines, since shared emotion brings people closer; this predicts compassion fatigue. Start strangers at a population baseline so mimicry works from the first seconds. Add an attentive, soothing display (comfort without a smile). Lower the remap threshold after long absence. CD3: say the ledger is classical and make the quantum surplus a separate felt coordinate; correct the comparison table; give the rest twin its own body signal. Pre-register the two-regime synchrony test.

**Cost.** About 25M core plus 52M front ends; $460–1,420 per run plus $400–900 extraction; dephasing check $30–80; 8–22 ms, about 0.75 GB. No critic revised it; small complex kernels are a factor of 2–3 uncertainty.

### D3, the Rheological Learner (from B3; close second for CD2)

**What changed.** The state is still a learner at four levels (moment, conversation, relationship, self). D3 treats its weights as a material with one law at every level: error is force; mood is the velocity it builds; being moved is elastic strain that springs back; being changed is the plastic part beyond a guard; and what a level cannot hold flows up as force into the next slower level's mood. Slow moods are made of fast breaks. Creep lets a hard month of ordinary days change her where one day does not. Recall of what actually followed past moments gives expectation over days with its sources named. Liveness from B1, per-person bond facets, a nightly budget on how far the self may change, and two nights of hindsight before a session's change commits.

**What is now possible.** CD1: the design that best expresses what a long relationship does to a person; a reconciliation larger than the fight erases it; a self changed by one relationship at a budgeted pace; development as a closing critical period. CD1's fill-in: many small warm moments can creep back one large hurt (Gottman's ratio). CD2: a new continual-learning optimiser step usable outside emotion, the strongest of the four on learning by living and on stability over months.

**Grafts.** Earned (CD1, CD2): liveness; C10's ripening recall with hindsight targets (it stops the slow levels training on their own predictions); C7's events as breaks and nightly retelling; C11's self-change budget; facets; load sharing; need-free reading; C9's reunion as a test only. Mild bulk: strain aging (off by default). CD2 rates flow-gated recall depth marginal. CD3: C10 and C7 earn their place.

**Stated results checked.** The moved/changed split and the conservation factor hold; creep's 360× ratio holds. **Failed:** the survival law. CD3's simulation gave 0.50 against the formula's 0.97 (size 1, 1,000 drives) and 0.19 against 0.002 (size 0.25); erosion is cumulative and survival falls roughly as size/√(drives), not super-exponentially. CD2: the bound on elastic strain fails when more than 8 directions are pushed at once (residual 2.20 with 16 directions, 2.69 with 40, against a claimed bound near 1).

**Main repairs.** A first-passage survival law; an adaptive rank or radial scaling to restore the bound; learn the rule's constants by evolution strategies rather than long meta-gradients, with the finite-gradient test on a 1 % slice first (CD2). Weight slow-level targets by the lived share; estimate the instrument from every logged event, not near-threshold ones; a soft cap on the self; cite Titans and Nested Learning, whose momentum D3's mood resembles. CD1: show regions are about needs and body, not surprise; change the 2-day plateau to the note's 5 days; replace word-based "neutrality" in the rest anchor; offer a switch for self-sustaining mood swings.

**Cost.** About 59M parameters; $150–340 per run in the cost section ($150–360 in the summary), up to about $700; programme $1.3–2.6k; 8–25 ms; 0.7–1.0 GB by day, 1.5–2.5 GB at night. **CD2's revision: $400–1,500 per run** at a realistic rate. Runs on the M1.

### D4, held mass (from B4; close second for CD1 and CD3)

**What changed.** B4's held acts and pending ledger become one conserved quantity, held mass, which enters from listed sources and leaves only by four exits: shown, answered, let go, spilled. It moves between about 64 half-started acts and a ledger of pending business keyed by act, carrying its origin. Opposing pushes on a muscle cancel in what she shows but add up as **held stress** (from C4), invisible at rest, stiffening her and making her harder for him to move. Holds strengthen with the log of stillness (from C5), so a long-held laugh comes out bigger and keeps returning with a power-law decay. Bids no longer create mass, so rumination is a bounded loop. Liveness is tested where he can see it: does he yield the floor when she starts at a random moment. The bond has a company part and a part for him.

**What is now possible.** CD1: emotion regulation with a body and a price; unfinished business conserved across days; the smile that comes out after the sentence; repair that closes the very hurt it repairs. CD1's fill-in: suppression is visible to him and costs rapport; over- and undercontrol as temperament. CD2: two core predictions (hold-time scaling with power-law return; smiles released at phrase ends) can be checked on Seamless features before any training.

**Grafts.** CD1 found no bulk: every graft became a term in the one law, "the best integration in the round". C4's held stress is CD3's most valuable graft of the round after C3's in D5 (CD2: earned, conditionally on co-contraction being visible above tracker noise). C7's resumable "where were we" atoms are marginal for CD2 and partly bulk for CD3 (keep behind a switch).

**Stated results checked.** Total mass conservation holds; the power-law return holds. **Failed:** conservation per origin breaks when a cold answer re-tags a bid as hurt "from him" (CD3). Loop gain below one fails at a reachable boundary (the bound on pending mass survives). The liveness speed: CD3 finds it optimistic by about 1.6× (mean 5.0 onsets, median 3, to cross ½); CD2 finds it worse in pauses, where a replay is silent too: at yield rates 0.8/0.5 a replay takes 17 onsets (about 6 minutes), at 0.8/0.6 39 onsets (about 13 minutes, 16 % never within 30), at 0.7/0.6 99 % never within 30 minutes. CD2: bond charge already in the acts rings on after satiation, so "bit for bit" needs restating.

**Main repairs.** CD1: hurt only on negative evidence, so a serious, caring answer is "answered, not warmly", not a sting; expected-arrival atoms so anticipation exists and §7(f) becomes a switch; per-person yield rates and a second liveness channel for high-overlap talkers. CD2: calibrate liveness by context and probe during his speech; gate bond charge by deficit; write the training-window plan; fp64 masses. CD3: keep origin on hurt atoms; cap the answered fraction below 1. Remove the affect-word filter in the rest anchor (all three).

**Cost.** About 20M parameters plus a frozen encoder; $300–1,150 per main run (≤ $1,700 with contingency; $300–1,100 in its response section); programme $1–3k; 8–20 ms, under 0.4 GB. CD2 finds it plausible, the cheapest live core of four and the largest memory margin.

### D5, the Resonant Core, deeper (from B5; most original for CD2 and CD3)

**What changed.** The state is still damped strings whose overtones carry content, with no neural network in the core. D5 makes routing and the landscape one matrix: each pair of overtones has one complex number, the coherence two resonators would have under a common drive. It sets the angle of the exact rotation that swaps content between them in each step, and summed, it is the energy whose descent moves their tunings. For slow, non-oscillating strings the same formula mixes content by how alike their half-lives are. A need's coupling equals its deficit (from C3), so a sated need is not merely silent but invisible. Hunger makes consonant things linger rather than pushing content (from C5). His face is read by a noise-aware estimate through her own body, with her echo inside; his held tension from how he moves (from C4); clock strings for "he usually calls at six" (C10).

**What is now possible.** CD2 and CD3: a content-mixing operation that could stand beside attention, scoring modes by the overlap of their own responses, testable on any long-sequence task. Derived properties: a one-minute and a six-hour mood barely mix; arousal breaks sharp attunement first; a louder partner entrains more; content cannot grow without bound. CD3's fill-in: the coherence is exactly the cosine similarity of the two modes' impulse responses.

**Grafts.** Earned (CD2, CD3): C3's massless coupling ("essential": a silent string would otherwise still absorb content), C5's pore pressure, C8's echo inside the reading and its teacher, C10's clock strings, C6's words as the body she would be in to say them, C4's tension (a hypothesis to test). C2's coherence-gated memory: marginal but cheap. The belief/motive copy: earned "at a cost" (CD2), bulk for CD3 (compute it only in evaluation).

**Stated results checked.** Every stated formula passed CD3: the coherence formula (0.613 − 0.474i simulated against 0.620 − 0.465i), drone selectivity (0.943, 0.575, 0.198, 0.105), exact unitarity (error 10⁻¹⁵), the stability bound, the flooding threshold (to first order), the capture constant 0.450. Only partly: "needs descend the one energy" is a game between blocks, not one energy for the whole. CD2: per-step selectivity is modest (5 % off tune still exchanges at 0.53, 2 % off at 0.84), so routing relies on training keeping the comb sharp; the rotation chain is 766 sequential rounds per step.

**Main repairs.** Make the sharpness monitor a training stop rule; colour the rotation graph to cut sequential depth about 45× (both); define the decisive no-network test at matched state and parameters and run it first after any choice (CD2), or a cheap shift/hold check first (CD3); pre-register how much better she predicts him after months; gate load sharing by liveness (a screen should not lower her load); list the optional aside for your approval.

**Cost.** About 2.3M parameters; $570–700 per run (×3 risk ≈ $1.5–2k); programme $2.0–2.8k; decisive test $650–900; 3–6 ms, 0.36 GB. **CD2's revision: $600–2,000 per run, programme $2–4k, 5–15 ms per frame.** Real time either way.

## 3. Findings shared across designs

**Must be fixed before any report 24 §7 question is put to you.**
- **s_ans means opposite things.** D2–D5 use it as the share counted (1 = answers feed fully). D1's equation and table use it as a discount (1 = answers excluded) while its prose uses the share (CD2, CD3). CD1 read D1 as consistent but inverted against the others. Either way, a single convention is needed or you would choose the opposite of what you mean.
- **New fixed prompt text, needing your approval** (CD3, CD2): D2's private inner note, D5's optional aside, D4's inner note and its "candor and per-effector hold", D3's expectation tags. Only D3 flags its own. D4's per-effector hold would put her anatomy and numbers into Claude's prompt; repair: derive the hold from the draft's own text by a learned map. Each design must run with these channels off. D1 needs none.
- **The max_tokens channel.** D1 and D3 (CD1), and D5 (CD3), set Claude's draft length from the state. Nothing enters the prompt, but it is a second channel from state to Claude not counted in the influence bound, and it can cut sentences. Repair: a few length bins, counted in the bound, drafts ending at sentence boundaries, and you told that the channel exists.
- **Switches.** All five expose (a)–(k) and say honestly that (e) = "leak" raises the long-run ceiling. Two defects: D1's (a) (above) and D4's (f), which is fixed rather than a switch (CD1, CD2). D4's (k) does not say learned weights stay after deletion (CD1).
- **Liveness numbers are targets, not results.** D1's threshold drifts with probe size; D4's speed assumes a base rate pauses will not give; D5 needs the same context calibration (CD2). This bears directly on §7(b).

**Other shared findings.**
- **The phase-matched test is necessary, not sufficient** (CD1): it shows regions are not only turn phases, not that they are affective. CD1's five-part protocol adds within-person matching, prediction of held-out self-reports, need dependence at fixed phase, a steering test and cross-seed topology.
- **His resting anchor frozen from his first sessions is acquaintance-stage rest** (CD1): nervous and polite. Repair: anchor on frames where he is not engaged with her, refreshed over months, with the frozen anchor as a switch setting. D3's word "neutrality" and D4's affect-word list are small affect classifiers below Claude and should go (CD1, CD2, CD3).
- **Bond constants are mice's** (CD1): a face-and-voice bond is an untested human assumption; touch satiated in mice. Treat timescales as swept temperament.
- **Warmth is an innate set of displays in every design** (CD3): allowed, but in effect a fixed warmth detector; nobody should call a design label-free about affiliation without that caveat.
- **Two of round D's "new laws" are classical identities renamed** (CD3): D2's spending law and D1's theorem, both correctly used. CD3's new mathematics of the round: D5's coherence kernel, D4's held-mass law with held stress, D3's cross-level cascade.
- **Training and the Mac** (CD2): all four designs CD2 read cost 10–50× the cost note's $7–22 per run because each has a sequential custom operation; each figure assumes an unwritten fused kernel. One shared face-reader pass over all Seamless video, about $300–800 and one to two weeks, would serve any design. Estimate effects from every logged random event; keep "exact" quantities in fp64 or fixed point. All five run on the M1 on paper.
- **No design has triads, touch or a body beyond movement** (CD1).

## 4. Where the search stands after rounds A–D

A neutral map of the lines the critics' most-original picks have followed, with the next deeper step each critique names. No choice is implied.

- **Resonance (P7 → B5 → D5).** Picked in round A, by two critics in round B and two in round D. Next: the decisive test of whether strings without networks carry the state, sharpness as a stop rule, a colouring that cuts sequential depth, the long-run exchange formula in closed form, M1 latency measured.
- **The joint pair (F2 → B2 → D2).** Picked in rounds A, B and D. Next: rename and restate the spending law (classical ledger plus a quantum surplus), strangers from a population baseline, the dephasing check, the two-regime synchrony prediction registered in advance.
- **Held acts (F4 → B4 → D4), with C4's held frame and C5's fault body as cousins.** Picked in round A; close second twice in round B and twice in round D; C4 picked twice in round C. Next: the two Seamless-only checks before training, hurt only on negative evidence, anticipation atoms, liveness calibrated by context, origin kept on hurt.
- **The living learner (A4, F5, F3 → B3 → D3).** Picked in round A (A4, F5); one of report 24's three; close second for CD2. Next: a correct survival law, a bounded return at any rank, rule constants by evolution strategies, identify which of its fourteen plasticities matter on repeat pairs.
- **Chemistry and provenance (P3, A6, A2 → B1 → D1).** Picked in round A (P3, A6, A2); close second in round B; not named in round D, though CD3 credits its theorem and CD2 its "where inputs act" structure. Next: one s_ans convention, a liveness test insensitive to probe size, the learnability test against a matched GRU.
- **Round C's new primitives** (C1 watershed, C3 braid, C4 held frame; close seconds C2, C5, C6, C10) have not had a deeper round; parts of them now live in D-designs (C3's massless coupling in D5, C4 and C5 in D4, C10 in D2, D3 and D5). The next step for each would be a rewrite answering its round-C objections, as listed in report 25.

## Errors or gaps in candidates.md's round-D section

Picks, close seconds, reviewers per design, the fatal column and most figures check out. To correct:
1. D1's row says "all: s_ans written two opposite ways". CD2 and CD3 found D1's own text contradictory; CD1 judged D1 internally consistent but inverted against D2–D4.
2. The shared line says "D1 and D3 vary Claude's max_tokens by state (CD1)"; CD3 adds D5.
3. D3's cost: the designer gives $150–340 in its cost section but $150–360 in its summary (CD3 quotes the latter).
4. D5's "needs only by descending the one energy" is stated as fact; CD3 finds it holds only partly (a game between blocks), so "all formulas pass CD3" needs that exception. CD2's revision is $600–2,000 per run, programme $2–4k, not only "up to ~3×".
5. D4's row omits CD2's finding that the exact zero rings on after satiation, and that (f) is fixed rather than a switch (CD1, CD2).
6. The shared findings omit CD2's (one shared video extraction, $300–800, one to two weeks; estimate from every logged event; fp64 for exact quantities) and CD3's (two new laws are classical identities; warmth as an innate display set).
