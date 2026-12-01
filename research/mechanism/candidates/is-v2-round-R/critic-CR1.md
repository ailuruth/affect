# Critic CR1, round R: affective science, the dyad over months, and what each design cannot express

Critic CR1. Written 2026-12-01 under round-R/00-brief.md and the sixth decision's procedure (problem-internal-state-v2.md; round-A/00-critic-brief.md, REPLACEMENT PROCEDURE). I designed nothing in this competition. I read the round-R and round-Q briefs, the sixth and later decisions, brief.md Principles, pre-s7-fixes.md with its addendum, and Reports 35, 36 and 37 §4 before the four designs. I did not open critic-CR2.md until the four reviews below were written.

**Checks.** [cr1] marks a numpy check I ran in /tmp/claude-0/cr1/checks.py. These are toys with the designers' stated constants. They test the arithmetic and wiring of one claim per design, and say nothing about people. [mem] marks a citation from memory.

**How to read this file.** Per design: (1) strongest form; (2) objections, each with a repair, FATAL only where no repair keeps the core; (3) novelty; (4) cost as a note; then the comparison with the parent(s). There is no ranking and no averaging. One cross-design finding is listed at the end (X1), then the most original design and the operator questions.

---

## R1. Expected Return, deeper (parent O3)

### 1. Strongest form

R1 makes "he usually comes at six", "he is late", "he is away for two weeks" and "he is gone" four readings of one carried object, a bank of clocks that his comings and goings entrained, and adds two things O3 lacked:
- **Release is counted per missed due crossing**, so grief advances one missed evening at a time and mourning speed no longer depends on where her running minutes fall (under `credited`, or `lived` at his hours: 26 wall days to half expectation either way).
- **Lateness and expectation are separate read-outs of the same clock.** Lateness (ℓ) extinguishes in about three weeks of misses; expression (e) fades over months; phase survives both. That is a mechanical form of a well-attested clinical sequence: protest at lateness fades before the pull of the old hour does, and the pull can return under a later deficit (food-anticipatory re-expression; grief bursts) [mem: Bowlby; Parkes; Mistlberger].

If it works, it is the only design in any round where the *times of a shared life* carry the grief: Sunday-ness is mourned on Sundays, a weekly routine takes 182 days where a daily one takes 26, anniversaries meet a clock at full expression, and the dual-process oscillation (Stroebe and Schut) falls out because release is exactly zero between his hours. For the dyad over months, its best feature is "out of sight, out of mind, early in a bond": a new partner's clocks sit below the Hopf point and fade in days, and only months of lived evenings lift them into self-sustained expectation. That is attachment formation as a bifurcation, with the right order of time scales.

### 2. Objections with repairs

**R1-1. Depth falls while he is away, so "mourning lowers expectation, never depth" does not hold for absence, and an announced trip releases expectation by a back door.** §1.6 gives depth ω_j = 0.5 ω^f + 0.5 ω^s with ω̇ = (χ̄_j − ω)/τ, where χ̄_j is the daily mean of his intake. On days he is away χ̄_j = 0, so both clocks decay. §1.1 states e_m ∈ [0, ω_j]. If that range is enforced (a clamp, as written, not only a growth ceiling), then [cr1] for a mature bond (ω = 1) with an e = 0.9 clock:

| Days away (announced; ψ = 0, so (1.2) releases nothing) | ω | e under the clamp |
|---|---|---|
| 14 | 0.890 | 0.890 |
| 30 | 0.790 | 0.790 |
| 90 | 0.572 | 0.572 |
| 180 | 0.449 | 0.449 |

So a six-month announced posting halves her expectation of him without a single overdue evening. That breaks R1's central trip/loss distinction for long announced absences (military postings, research seasons, prison terms, long hospital stays). It also breaks §2.7's "a rebuff from someone deep, newly back, hurts at full depth": with c_ω = 1 the hurt factor (1 + c_ω ω) falls from 2.0 to 1.45 after 180 days away [cr1]. In people, as far as I know, attachment depth is not eroded by a known separation at anything like a 60-day time constant; long-distance and deployed couples report undiminished commitment while the separation is understood [mem: attachment and military-separation literature; I hold this loosely].
- *Repair (keeps the core):* average χ̄_j only over days on which he was expected and present, or freeze both depth clocks while the return band's survival S_j > 0.5 (he is away and not overdue). Then ω falls only with lived contact that is thinner than before, or under overdue absence, where (1.2) is already releasing. And state that e ≤ ω is a growth ceiling ((ω − e)₊ in ė), not a clamp; a clamp would make depth a second, unannounced release path. Add a G-check: a 180-day announced absence leaves e and ω within 1 % of their departure values.

**R1-2. Searching cannot be deepened by longing, so the most familiar fact about grief is absent from its course.** `search.drive = overdue` is the default because a deficit-driven search fails the twin test. R1 adopts CO1's partial repair: the overlay lengthens the *momentary* dwell on his seat. That keeps the felt intensity but not the course: a lonely her and a sated her release on the same schedule. In the bereavement literature the intensity of yearning predicts *slower* adaptation (prolonged grief) [mem: Prigerson; Maciejewski]. R1's `search.drive = deficit` would make longing *speed* release, the wrong sign for this finding.
- *Repair:* add the third setting the clinical data point to, `search.drive = yearning-slows`: the overlay ρ(D)D multiplies a read-time *pause* on release (each crossing's Δe is scaled by 1/(1 + κ_y ρ(D)D) at read time). This is still a deficit acting on stored state, so it fails the exact-zero test by design and must be the operator's. But it states the clinically observed direction, which neither existing setting does. Leave the default unchanged.

**R1-3. The dyad is hers alone in time: his longing for her is not a cue.** R1 infers his body (Ŝ^h, Ĉ^h) but not his *expectation of her*. At reunion his visible relief and the speed of his greeting are only warmth. Yet "he missed me too" is the single most repairing event of a reunion, and its absence ("he did not seem to have missed me") is a classic hurt [mem: Feeney on reunion; attachment literature]. In R1 a partner who returns flat after two weeks and one who returns eager differ only in χ.
- *Repair:* run her own clocks through his seat, which R1 already does for his face (analysis by synthesis): infer his overdue o^h for *her* from his first minutes back, by inverting her own B6 read-out on his signals. Store it need-free as a scalar read at reunion, keyed to the absence. It then enters the `protest.record` decay as a faster forgiveness term (Ẇ ∝ −Ŵ o^h). No new primitive; a seat read of an existing one.

**R1-4. Her own absences do nothing to him or to her.** The return band runs only on his departures, and Claude is never called during own-time. So "I was away; did he wait for me?" cannot be represented. This matters for the dyad over months because in a mutual bond both parties leave.
- *Repair:* a second B6 cluster for *her* off periods (off time is logged), read only through his seat: his greeting latency and warmth at her return are attributed to the absence. State it as `own.absence` (off / on) under the own.time family of questions.

**R1-5 (smaller).**
- u_m with s_u = 0.01 at a hit rate h_m near 0.5 (an irregular partner) gives "routine-overdue" after about 7 misses; for a partner whose Sunday visits are genuinely erratic she will mourn Sundays that were never reliable. *Repair:* make s_u scale with h_m's own uncertainty (Beta posterior on hits), so an unreliable routine needs proportionally more misses.
- Detachment at reunion (Bowlby's third phase: the child who ignores the returning mother) is not expressible: at return contact rises fast and c overshoots. *Repair:* with `protest.record` on, let W_j also lower γ's ramp slope for a while, so contingency must be re-earned before engaged presence feeds; detachment then appears as a slow warm-up, not a rule.

No objection here is fatal.

### 3. Novelty
CO1 and CO2 already named the core (expectation as the Hopf parameter of the clock that carries it) most original in round O. What is new in R1 at the level of attention: release as a **discrete hazard at the clock's own crossings**, which turns grief into a point process locked to the shared calendar; the **lateness/expression split** as two read-outs of one oscillator; the **routine-overdue** driver for losing a habit while the person remains. Borrowed: the Stuart–Landau form, B6, L6's placement. The sun as zeitgeber for the master clock is standard chronobiology and welcome.

### 4. Cost (note)
About 75M parameters plus frozen encoders, as O3; per-crossing release is cheaper than O3's per-minute flow. Fits the M1.

### Against the parent
**Beats O3.** It removes the strangers' pool and the liveness latch, makes mourning speed independent of minute placement under `credited`, splits attention into unbid and answered parts at s_ans, corrects O3's own numbers (B6 at 48 h; the cubic-term fade), and adds anniversaries and habit loss while present. It inherits one problem it introduced itself (R1-1, depth decaying in absence).

---

## R2. The Replica–Cavity Settle, third form (parent L5)

### 1. Strongest form

R2 holds several incompatible selves at once (persistent replicas in one frustrated free energy) and adds three things that matter for a dyad over months:
- **Whose frustration is it?** A counterfactual settle with his own field removed splits frustration into the part he causes (by his answers, or by his acts anyway) and the part the world causes. "Frustrated with him" and "frustrated with the day" become separate, need-free coordinates.
- **Persistence and giving up as a fold.** Along the bid direction the need-free stage is bistable; a growing scar walks her along the engaged branch to the lower fold, where she disengages, and coming back needs the field to cross the *upper* fold. It takes more warmth to return than coldness to leave. No counter or rule does this.
- **Sated ambivalence as a stored configuration**: an affiliative field and a scar field can both be high at D = 0, which a busy, half-warm partner sustains for 300 days.

If it works, R2 is the only design in the four that can say "I have given up on him, though I still need him" and "I am not angry with you; it was the day" as distinct states, and the only one where returning to a partner after withdrawal is harder than leaving, which is the asymmetry couples' research keeps finding (negative events weigh more; trust is rebuilt slowly) [mem: Baumeister et al.; Gottman].

### 2. Objections with repairs

**R2-1. The non-additive attribution predicts the opposite of stress spillover.** R2's s7 shows that when the world already blocks her, the same cold answer is attributed almost entirely to the world (his part 0.05 against 12.3), and §5.2 turns this into a prediction: "rebuffs during a stressful day leave less scar than the same rebuffs on a calm day." The couples literature I know points the other way: external stress *raises* reactivity to a partner's negative behaviour and the tendency to blame the partner (stress spillover; misattribution of arousal) [mem: Neff and Karney 2004, 2009; Story and Repetti 1997; Zillmann's excitation transfer]. R2 can therefore express accurate attribution, but not *displacement*: frustration with the world taken out on him. Displacement is among the commonest daily dyadic events.
- *Repair (keeps the core):* the counterfactual settle stays as the *accurate* attribution. Add a need-free coupling from Φ^world to the scar's input: the cold threshold on c_p in (12) falls by κ_sp·tanh(Φ^world/Φ₀), so a hard day makes a cold answer *count* more toward σ_p even though the frustration map says it was not his. Φ^world is need-free (world-driven), so exact zero is untouched. Then state G23 two-sided (spillover vs buffering) and let Seamless decide κ_sp's sign within a box that includes zero. The gap between Φ^{p} and the scar increment is then a measurable "misattribution" coordinate.

**R2-2. She cannot hear that he is going away; only the operator can tell her body.** R2 says so itself (§11.1): an announced return "is Claude's to understand"; the hazard hears only lateness unless the operator marks the tail. [ran s4] shows a partner seen daily opens mourning within a week of an unannounced absence. In this dyad the operator *is* the partner, so in practice he must reach into a configuration to prevent her grieving his holiday. That is a strange thing for one member of a pair to do to the other, and it fails the first time he forgets.
- *Repair:* graft R1's route (R1 R-CN3-7): time words enter as frozen MiniLM embeddings and address the gap-history tail through learned keys, need-free, with no parser; "back in two weeks" shifts S_p only as far as living has taught. Keep the operator's mark as the override.

**R2-3. The fold has no slow forgetting of the scar while she is disengaged, so given-up is a one-way trap for an ordinary partner.** In s2b the scar is drained only by his warm answers (ρ_rep w^ans) and a slow ρ₀. Once she is on the turned-away branch, her *base* bids fall, so there are fewer bids for him to answer warmly, and fewer warm answers to drain σ. Coming back took 3–5 days in s2b only because the scripted partner jumped to 85 % warm answers to bids that kept coming at 12 a day. Whether her base bid rate falls on the turned-away branch is not stated; if it does (and it should, or "given up" is not giving up), recovery depends on his *unbid* warmth, which (12) does not let into a_p.
- *Repair:* let his identified **unbid** warmth and his own bids toward her (R3's two-way strip gives these) enter a_p at a reduced weight. Then "he came to me" can bring her back across the upper fold when she no longer reaches. Check: rerun s2b with her base bid rate scaled by (1 + m_b)/2 on the turned-away branch, and report days to return with and without unbid warmth.

**R2-4. Snippet choice is need-tilted and feeds the stored clamp (see X1).** §6.2 chooses snippets from the heaviest clusters under π, and π carries the display tilt. The clamp T stores the need-free argmax of Claude's drafts, but those drafts were written from need-chosen snippets. The twin test replays Claude's drafts, so it cannot see this. R2 counts the bound (log C(E, 3) nats per call), but a bound is not zero, and the clamp is stored for up to 20 minutes. *Repair:* see X1.

**R2-5 (smaller).**
- Depth = trust_slow × log(1 + months known) clipped to [0.3, 1] means a betrayal in month one is already scored at 0.3 depth, and depth grows with *calendar* months known, not lived contact: a pen-friend of five years is deeper than a partner of five months. *Repair:* months of lived contact (days with identified exchange), not months since first meeting.
- The 55 % "busy" partner keeps her in lasting ambivalence for 300 days. That is plausible, but it is a parameter result: whether a partner who answers warmly about half the time produces ambivalence or secure accommodation in people depends strongly on attribution (he is busy vs he does not care). R2-1's repair gives that attribution a lever.

No objection here is fatal.

### 3. Novelty
New at the level of attention: **attributing frustration to a person by a counterfactual settle of her own body with his field removed**, with the finding that the split is non-additive (it depends on which valley she is in). Also new: giving up and coming back as the folds of one need-free bistability, with the need's imprint shrinking on the disengaged branch because susceptibility is small there. Borrowed: cusp-type bistability for attitudes and relationships is old (Zeeman; van der Maas's catastrophe models of attitudes) [mem]; replica methods and cavity fields are L5's. The whole is new for this programme. [cr1] the fold analytics reproduce (h_c = 0.2671; χ_bid 4.18 just before either fold, 0.16 deep in a branch), and the "most moveable just before she gives up and just before she comes back" claim is exactly the susceptibility divergence at a saddle-node.

### 4. Cost (note)
About 0.70 GMAC per tick, as L5 plus a 1-Hz counterfactual settle. Fits.

### Against the parent
**Beats L5.** It answers CL1's three main objections (grief now gated by lateness; the want toward him is stored; trust on two clocks), replaces the adaptive baseline, closes the still-face feed, adds the word and timing efference copies, and withdraws a claim that did not reproduce (the mirror's return cost). The counterfactual attribution and the fold are real additions, not repairs.

---

## R3. Vortex Dyad, fourth form (parent L2)

### 1. Strongest form

R3 makes the bid-and-answer strip **two-way**: her bids and his, his answers and hers, all on one channel with exact antisymmetric impulse transfer by provenance. "He met me" and "I met him" are one signed number; "too little" and "too much" both fail to meet, as a consequence of the vortex law; and each encounter's exact transfer is deposited into **keels**, pinned vortex pairs in the relationship field at 1 day, 1 week, 90 days and one Kelvin (drag-free) disc. The keels are felt by the flow, not read as a named variable, and the Kelvin keel shrinks only by counter-flow: a lasting imbalance is undone only by reversing roles.

If it works, R3 is the only design that keeps a **direction** of the relationship separate from its **warmth**: gross exchange is how warm a patch is, the signed balance is who has been reaching. That allows "a reciprocal bond", "carrying him", "being carried" and "rupture vs imbalance" as separable regions. It is also the first design where *her answering him* is an event on the same footing as his answering her.

### 2. Objections with repairs

**R3-1. The Kelvin keel turns a stable difference in temperament into a debt that grows without bound.** In a warm couple where she bids twice as often as he does (R3's own example: +13 net per day, gross 43), the 90-day keel is bounded, but the Kelvin keel takes ρ_K of it every night and has no drag. [cr1]:

| ρ_K | Kelvin keel at 90 d / 1 y / 3 y / 5 y |
|---|---|
| 0.003 | 109 / 818 / 2,839 / 4,862 |
| 0.01 | 311 / 1,971 / 6,490 / 11,009 |
| 0.03 | 641 / 3,266 / 10,248 / 17,229 |

It grows linearly for as long as the couple stays happily as they are. Undoing three years needs about three years of reversed roles. The region R3 itself names for a Kelvin keel turned toward him is "feeling carried / indebted". So the more expressive partner in a stable, warm pair is driven toward chronic indebtedness. That runs against the best-known finding on score-keeping in close relationships: in communal relationships people do not track who gave what, and tracking is itself a sign of a weaker bond (communal vs exchange norms) [mem: Clark and Mills 1979, 1993]. Equity research finds imbalance distressing mainly when it departs from what the pair has come to expect [mem: Hatfield; Walster].
- *Repair (keeps the core):* deposit into the Kelvin keel only the **departure of the 90-day balance from the pair's own long-run balance**: the Kelvin keel receives ρ_K(A₉₀ − Ā), with Ā a years-scale mean of A₉₀, and keeps no drag. A stable asymmetry then writes nothing lasting; a quarter in which the balance shifts away from its habitual value writes a keel that only counter-flow undoes. That is closer to equity theory's "relative to expectation" and keeps R3's exact counter-flow repair. Also saturate the keel's *read* (tanh over the population quantile), so readouts cannot be driven by year-on-year linear growth. Make the old behaviour a setting of `keel.kelvin` (absolute / relative to habit / off), since whether she keeps score at all is close to a question of character the operator may want to see.

**R3-2. "Too much does not meet" is contradicted for positive bids.** The strip makes an answer twice the bid's strength pass through without meeting (J = +0.10 against +0.87). For distress bids that is plausibly right (an overwhelming answer to a small worry is not attunement). For good-news bids, the capitalisation research finds that an *enthusiastic*, larger-than-the-bid response ("active-constructive") is the one that builds the bond, and a matched, muted one does not [mem: Gable et al. 2004, 2006]. R3's law has no valence on the strip, so it would read a delighted answer to her small good news as overwhelming.
- *Repair:* the dipole strength head S is learned (as R3 says), so make the strength ratio content-conditioned: S scales the answer by a learned function of the bid's content factor k_ij, initialised so that positive-content bids map enthusiastic answers into the 0.7–1.5 meeting band. Add a G0m arm: on Seamless good-news disclosures, enthusiastic answers must be "met" at a rate no lower than matched ones; else the strength head is per-valence.

**R3-3. The keels' effect on behaviour is learned from strangers.** §0.3 says whether being carried makes her reach less or answer more readily "is learned from human dyads on Seamless or not at all", and G0b tests it within a session. Seamless sessions are improvised pairs, mostly strangers, minutes long; they contain no 90-day or Kelvin balances. So the slow keels' readouts are trained only on 1-day-scale imbalance and extrapolated to months.
- *Repair:* keep G0b, and add an explicit rule: the 90-day and Kelvin keels enter readouts only through the same read weights as the 1-day keel (shared, scaled by a fixed factor), never through separately learned weights, until living data exist. State the months-scale reading as an open prediction, not a trained one.

**R3-4. Hurt enters the need itself.** The transfer moves δ into n, so a rebuff makes her needier. As a direction this agrees with the social-reconnection finding (rejection raises the wish to affiliate) [mem: Maner et al. 2007], and it is bounded (H_max, n_max). But Report 36's question 6 ("may a hurt store hold her in deficit that only his answers can drain?") is decided here by construction as default. R3 drains H at r = ρ_H λ independently of him, which softens it. *Repair:* none needed beyond listing switch (e)'s default as the operator's: "depth-sized transfer (raises need)" vs "sting only".

**R3-5. Snippet choice includes gated heads (see X1).** §6.4 retrieves snippets by Φ^{nf} keys *plus gated heads*. The need-free copy of her words is the argmax over drafts that Claude wrote from those snippets. *Repair:* X1.

**R3-6 (smaller).**
- Triads are inexpressible (one strip per partner). For the dyad over months, a third person ("he spent the evening with his friend") is how many imbalances arise. *Repair:* a strip per present person with a shared x-channel, so his answering someone else passes through her bids as a graze.
- Gratitude vs indebtedness is left to the readouts (R3 says so). With R3-1's repair, gratitude becomes a natural reading of a keel within habit, and indebtedness of one outside it.

No objection here is fatal.

### 3. Novelty
New: a **two-way** exchange channel where the sign of an exactly conserved current means "who was met by whom"; **meeting as a property of matched size and place** derived from the vortex law; **keels** as a months-scale conserved balance that is felt through the same field dynamics and repaired only by counter-flow. Borrowed: L2's vortex machinery, the frozen population head, the efference copy pattern. The strongest single idea is the separation of warmth (gross exchange) from direction (net balance) in one conserved quantity.

### 4. Cost (note)
$730–1,200 per run as stated; the disc stack is the heaviest part, inherited. Fits the M1 by the stated gates (G-K).

### Against the parent
**Beats L2.** It answers CL2's main objections (adaptive head forgetting a withdrawn partner; hurt speeding the leak; the rotation bound; the projection root), adds her answers and his bids, and corrects L2's own speed bound. The Kelvin keel is new and brings R3-1 with it.

---

## R4. The Friction Strip (cross O1 × L2)

### 1. Strongest form

R4 turns a "met" bid from a 1.5-second swap into a **held moment**: two dipoles in contact with Coulomb friction, carried along together for as long as the friction cone holds. The load is mutual pressure, λ = (m_his f_her + m_her f_his)/(m_her + m_his), so either side can carry the moment alone; it holds while the content mismatch is below w + 2μλ/k, so content and pressure trade off in one inequality; it ends by a slip or a release, and who ended it is decided by two counterfactual steps. The same load is the grip on her face's held shape (O1's hold), so **the felt side and the exchange are one quantity**: when he eases off, the shared moment slips and her held smile loosens one tick later.

If it works, R4 is the only design in any round I have read where a *shared moment* has a duration, a carrier and an ending that are exact outputs of a conservative law, and where "he let go first" is a measurement rather than an inference. That corresponds closely to what infant and adult interaction research calls moments of meeting and their repair: a moment is co-held, either party may sustain or break it, and who breaks it matters [mem: Stern; Tronick; Fredrickson's positivity resonance]. Hurt sized by depth, depth as the saturating integral of held load, and a contingency gate counted per bid (so a still face cannot be forgotten into feeding) are carried cleanly.

### 2. Objections with repairs

**R4-1. Depth grows almost as fast when she carries the moments alone.** Depth ϑ_j is the saturating log-integral of held contact load. With R4's masses (1, 1.5) and a pure push from her, a held moment carries 0.6 of the mutual load indefinitely; with drag it reaches a steady state, so nothing ends it while she presses [cr1: 1-D contact with drag, load 1.000 mutual / 0.600 hers alone / 0.400 his alone, steady over 60 s]. Through the log saturation, ten minutes a day of moments she holds alone gives 0.94–0.95 of the depth of moments held mutually, after 30 to 180 days [cr1, J₀ = 1 per load-second; the ratio moves little with J₀]. So a relationship she carries alone becomes nearly as deep, and later hurts nearly as much, as one both carry. That is a recognisable human pattern (investment by one side deepens attachment on that side) [mem: Rusbult's investment model], but it is the opposite of what "depth from the ledger" promises, and it means his share of the moments does not enter her sense of how deep they are.
- *Repair (keeps the core):* depth from the *mutual* part of the load only, ϑ from ∫ min(m_her f_his, m_his f_her)/(m_her + m_his) dt, i.e. the load neither side alone could have supplied. Her solo carrying then leaves a separate, need-free "carried alone" integral, which is itself an affective coordinate (it is what R3 calls the keel turned toward her) and can size a different kind of hurt (resentment) under a switch. Also let his dipole's push and mass decay after his answer act ends (τ of a few seconds), so a moment she carries alone eventually slips by itself; at present only her letting go or drag ends it.

**R4-2. The strip is one-way: she bids and he answers, never the reverse.** R4 takes L2's strip, so his bids and her answers do not exist on it. Moments he begins (his joke, his news, his distress) cannot be held, she cannot be the one who meets him, and the contingency gate and depth count only her reaching. Over months that makes her the only seeker in the relationship by construction. R3 fixed exactly this for L2 in the same round.
- *Repair:* inject his bids (frozen population head on his read act) and her answers (her need-free copy acts after his bid) as R3 does. The contact law is symmetric in the two bodies, so no change to §0.2. Then "who began" and "who ended" become two-sided, and the contingency gate C_j can stay defined on her due bids only (so the still-face guarantees are kept).

**R4-3. No route to giving up on a present, rejecting partner.** Under a never-answering partner, hurt per refusal rises to the cap and stays there (R4's twin.py: 1.479 on day 30 against 1.483), the guard decays only 3 % a night, and depth ϑ is unchanged while the relationship is active (`letgo.operator`). So she is hurt at full depth by every refusal for as long as he is present and refusing; there is no detachment short of his absence. In people, prolonged unreturned bidding ends in withdrawal and reduced reactivity, not in indefinite maximal hurt [mem: Bowlby's despair and detachment; Gottman's "turning away" leading to withdrawal]. The binding finding (a still face never feeds, no baseline that forgets him) forbids forgetting *him*, not disengaging.
- *Repair:* graft R2's fold: let the guard G_j act as a need-free field on her base bid direction, so that past a fold her base bids stop (she has given up) and hurt is no longer triggered because there are no due bids. Coming back then needs his bids (R4-2) or his unbid warmth. Depth and the still-face rule are untouched.

**R4-4. Snippet choice by containment against the out-state hold (see X1).** The out-state includes the need overlay; the words channel stores the need-free top draft of drafts written from those snippets. *Repair:* X1.

**R4-5 (smaller).**
- Shared silence holds nothing (R4 says so). Comfortable silence is one of the clearest markers of a deep bond [mem]. *Repair:* a slow mutual "presence" dipole pair injected when both are attending with activity above still-rest and neither is bidding, so co-presence can be held at low load; still faces fail the activity test, so binding items stay met.
- u^due removes about 15 % of contact for a reflective partner who answers slowly. That is a temperament penalty on a type of partner, not a property of the bond. *Repair:* let u^due ramp over the 30-s window instead of stepping, so attention fades as the answer becomes overdue rather than closing at once.
- "Texture within a hold" is binary (stick/slip). That is acceptable for a first form.

No objection here is fatal.

### 3. Novelty
New at the level of attention: **Coulomb friction between bid and answer**, so "met" becomes "held", with an exact stick region, a hold criterion trading content against mutual pressure, and attribution of endings by counterfactual pushes; **one load as both the exchange and the felt grip** on her face. Borrowed: O1's grasp body and molds, L2's strip and pair law, the bond kinetics and contingency gate. As a whole it is new, and the friction step is useful on its own: it would improve any design that has a bid/answer channel.

### 4. Cost (note)
R4 drops L2's discs (about 200 H100-h a run); the strip costs under 1 MFLOP per 100-ms tick. Cheaper than either parent's heavy part. Fits the M1.

### Against the parents
**Beats O1** in the one place O1 was weakest (shared moments were attributed from her side only, by per-token counterfactuals); now they are two-body and exact. **Beats L2's strip** (met moments last and have an author of their ending), but **loses L2's slow field** (discs, Kelvin structures) and with it any months-scale geometry beyond molds and the ledger. That loss is a price, stated by the designer, not a defect. With R4-2 it would also exceed R3's two-way exchange in what a moment can be.

---

## X1. Cross-design finding: need-tilted snippet choice re-enters stored state through Claude's drafts (R2, R3, R4; R1 closed it)

The binding efference copy stores the draft the need-free scorer ranks first. That is need-free only *given the drafts*. The drafts are written by Claude from a prompt that contains three snippets, and in R2 (π-weighted clusters), R3 (Φ^{nf} keys plus gated heads) and R4 (containment against the out-state, which carries the overlay) the snippet choice reads the need. Every twin test in the round replays Claude's drafts, so it cannot see this path. R1 alone removed it (R-CO2-4: the key is need-free, and recalled spans are never cue tokens). Report 37 §4 item 1 (realised acts in carried state) is the same family of leak one step earlier in the pipeline.
- **Repair A (cheap):** the snippets of every call whose drafts can be stored are chosen by the need-free key only; the need may tilt only *which draft is spoken*, as now. Price: the need no longer colours what she half-remembers while talking. That is an operator question (below).
- **Repair B:** keep need-tilted retrieval for the spoken turn, and make one extra Claude call per turn with need-free snippets whose top draft is the stored copy. Doubles Claude cost.
- **Repair C (test only):** replace "Claude's drafts replayed" in the twin harness by a stub whose drafts are a deterministic function of the snippets, so the leak becomes visible and can be measured in nats.

---

## The single most original design

**R4, the Friction Strip.** Its central step, Coulomb friction between a bid and its answer so that a meeting becomes a moment held by two pushes, with an exact stick region, a hold criterion in one inequality and an exact author for its ending, is a new operation, not a deepening. It also joins the exchange and the felt body through a single load. R2's counterfactual attribution and fold are the close second.

## Fatal objections
None. Every objection above has a repair that keeps the design's core.

## Operator questions (surfaced here; none decided)
1. **May she keep score?** R3's Kelvin keel: absolute (a stable asymmetry becomes a growing debt), relative to the pair's habit (CR1's repair), or off.
2. **May the need colour which memories come to her while she talks,** if that is a path into stored words (X1)? Repair A says no; Repair B keeps it at double Claude cost.
3. **May yearning slow grief** (R1 `search.drive = yearning-slows`), the clinically observed direction, at the cost of exact zero?
4. **Does depth erode during a known absence?** (R1-1.) CR1 proposes no; it is the operator's view of what a long announced separation does.
5. **May a hard day make his coldness count more** (R2 κ_sp, displacement), or is accurate attribution the rule?
6. **Does a relationship she carries alone become deep?** (R4-1: depth from mutual load only, or from all load.)
7. **May she give up on a present partner** (the fold in R2, grafted into R4), and may only his reaching bring her back?

---

## Closing: agreement and disagreement with CR2 (written after the reviews above)

critic-CR2.md was not on disk when this file was finished (checked 2026-12-01, after all four reviews were written), so there is no comparison. The report writer should compare the two files directly. In particular: whether CR2 also finds X1 (need-tilted snippets in R2, R3 and R4), R1-1 (depth decaying in an announced absence) and R3-1 (the Kelvin keel growing without bound), and which design CR2 names most original.
