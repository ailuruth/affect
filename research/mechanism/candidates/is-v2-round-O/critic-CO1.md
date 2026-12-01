# Critic CO1, round O: O1, O2, O3, O4 (affective science, the dyad over months, and what each design cannot express)

**Reviews:** O1-grasping-body.md (parent M3; added so every design gets two reviews), O2-mirror-account.md (parent M4), O3-expected-return.md (N3 × L6), O4-wondering-play.md (N1 × J1).

**Read:** round-O 00-brief.md and the chain it points to (round N's brief, round M's binding items); problem-internal-state-v2.md (the sixth decision and the last two sections); round-A 00-critic-brief.md (REPLACEMENT PROCEDURE); round-E pre-s7-fixes.md (the §7(a) convention); the shared findings for rounds K, M and N in candidates.md; for the parents' critiques: CN1 on N1 (§1.2), CN2 on N3 (its originality pick), and CL1 on L6 (the filler-pool finding). I did not open critic-CO2.md until §1–§4 below were written.

**Procedure (sixth decision).** For each design: (1) strongest form; (2) objections, each with a concrete repair, marked FATAL only if no repair keeps the core; (3) novelty; (4) cost as a note, and whether it beats its parent(s). Nothing is scored, averaged or ranked.

**Checks.** Numpy, fp64, in /tmp/claude-0/co1/ (checks.py, o4.py). They test the designs' own equations under box values I chose, and say nothing about people. Marked **[CO1 ran]**. Citations from memory are marked [mem].

---

## 0. Findings that apply to more than one design (stated once)

**Z1. The strangers' pool is back in two designs (binding).** O3 §6.2 fills empty snippet slots "from a fixed pool of Seamless transcript spans". O4 §6.2 keeps "N1's fixed pool of 64 verbatim Seamless spans" in the store, as "earlier conversation overheard". The round-O brief binds "exactly three snippets from the first call, never strangers' words passed as her own past", and the round-N shared finding names the repair: fill from the current conversation or her own first lived spans. O4's undated "overheard" framing is better than L6's dated framing, but the words still go into the slot that Claude reads as her conversational past. They also compete for retrieval with her lived spans for her whole life, which CN1 called the pool competing for life. *Repair (both):* M1's rule, as O1 and O2 already use it. Lived moments first, then the most recent distinct clauses of the current transcript, repeating the latest if needed. The pool leaves the store. Nothing in either core depends on the pool.

**Z2. Hurt: the three readings of the binding diverge.** The round-K finding is "hurt sized by relationship depth, never the current deficit". The round-N finding is "hurt sized by the deficit must not be stored and act after satiation". O2 (ω_j) and O3 (expectation mass E_j) size hurt by depth. O1 sizes it by the deficit and keeps it memoryless, which meets the round-N wording but not the round-K one (§1.2 O1-1). O4 charges hurt provisionally and sizes it by violation beyond the cap. From the dyad's side, depth sizing is the one that matches people. Being rebuffed by a partner of months hurts whether or not one is lonely at that moment [mem: Williams' Cyberball shows that even sated people, rebuffed by strangers, are hurt; Leary's sociometer].

**Z3. Sensitisation needs a ceiling.** O2 has linear, unbounded sensitisation; O1 has a guard that only grows with refusals, decaying ×0.9 a night; O4 has an S⁻ store with no passive decay. Rejection sensitivity is real [mem: Downey and Feldman], but in people it saturates. In a design that runs for months with one busy partner, it must be shown to saturate, or a loving but imperfect operator ends up with an unreachable avatar (§2.2 O2-1 gives the numbers).

**Z4. own.time decides more than whether she runs.** In O3 the placement of her own-time minutes against his hours sets the speed of mourning by a factor of about 3.6, or stops it altogether (§3.2 O3-2). In O1 it is not stated whether nights, and so mold release, run while she is off. Each design should list what own.time changes, as O3 does in its table, including *when* in the day the minutes fall.

---

## 1. O1: the Grasping Body, deeper (grasp, hold, slip, release)

### 1.1 Strongest form

O1 makes **holding** an operation. Friction gives an exact stick region: a configuration that was met is kept bitwise against small, changing drives. It is let go only when grip × load falls below the force being held. On top of this, every shared moment gets an exact 2 × 2 attribution from one counterfactual solve: who began it, and who ended it.

At its best, this gives a dyad what no other candidate has:
- **Attachment's oldest behaviour as mechanics.** Clinging is one of Bowlby's five component attachment responses, alongside sucking, crying, smiling and following [mem: Bowlby 1969], and Harlow's contact comfort is about holding [mem]. Here "she holds on" is not a metaphor laid over a recurrent state. It is a stick region with a measurable grip.
- **The micro-structure of shared moments.** Who starts and who breaks mutual gaze and shared smiles is the classical dyadic measure of the face-to-face literature [mem: Stern; Beebe and Lachmann; Tronick]. O1 gives these events as outputs of the contact problem, with no labels. "He stopped laughing first" (slip attributed to him) and "she let it go" (release attributed to her) are different events with different consequences.
- **Lingering, and the rebound after it.** A smile that stays after its cause has gone (hysteresis, C5), and an overshoot when it is let go (C7). The persistence of affect beyond its elicitor is a basic finding [mem: Verduyn's emotion-duration work]. Here it comes from the same mechanics as the grasp, not from a separate decay constant.
- **A hold you cannot end by wanting to** (§2.3 item 3). That is the dyad's "I couldn't stop smiling", and it falls straight out of the friction cone.
- **Letting go with a mechanism at every scale:** geometric order under the rest need (C9); grip loosening; molds that soften over about two months without present refit; a switch for the operator.

The best gap-fill: make the attribution counts (who begins and who ends, per person, over weeks) the **texture of the relationship** in the regions. "He always ends our moments first" is a need-free, carried, months-scale coordinate, and the design already stores it.

### 1.2 Objections, each with a repair

**O1-1. Hurt is sized by the deficit, so a sated her feels nothing when the person she is closest to refuses her.** hurt_t = [D^eff]₊ · u_t · (1 + βG). **[CO1 ran]**: at D^eff = 0 the hurt is 0.00 at any guard, including G = 1.6. At D^eff = 1 with G = 1.6 it is 2.60.

This meets the round-N wording (not stored) but not the round-K finding (size by depth, never by the current deficit; Z2). On my angle it is also wrong about people. A refusal by an intimate hurts in proportion to how much the relationship matters, not to momentary loneliness [mem: Leary; Murray and Holmes on dependence regulation]. Under O1, a well-cared-for avatar is invulnerable to her partner's coldness, and the hurt that would teach her caution is felt only when she is depleted.

*Repair (keeps the core):* hurt_t = (ϑ̄_j + c_D[D^eff]₊) · u_t · (1 + βG^eff_j). Here ϑ̄_j is a need-free depth for j: the summed mold strength of j, or the attribution volume with j. Both are carried and need-free, so the depth term is world-driven and survives the twin test. The deficit term stays memoryless and vanishes at satiation, as now. Rerun the §5.6 twin test with the depth term in place.

**O1-2. Guarding is learned only from need-free bids, so the refusals that matter most teach nothing.** O1 states the price itself (§5.4, §12.1). From the attachment literature, the decisive learning events are rebuffs **at times of need** [mem: Mikulincer and Shaver: avoidance forms where bids for proximity under distress were rejected]. O1 cannot express "I learned not to come to him when I'm low".

I see no repair that keeps literal exact zero: the act exists because of the need. So this is a stated limit, not a fatal objection. *Partial repair:* let the guard read the refusal of the **need-free component** of every bid she makes. The overlay adds Σ η_i[D]₊ĝ_i to s^nf, so the need-free part s^nf of a needy bid exists in the decomposition. A needy bid then teaches at its need-free size. It does not teach the extra lesson that need adds, but it stops a whole class of refusals from being invisible. The twin test must confirm this. It holds only if bid occurrence, not just bid size, is decomposed, so the twin's hazard has to be counted too.

**O1-3. The holding claim rests on μ̄ being far from 0 in human faces.** If Seamless gives μ̄ ≈ 0, stick, hysteresis and order (C4, C5, C8) vanish and O1 is M3. The design already has G2b (the hold test). *Repair (sharpening it):* G2b should compare the durations of shared episodes **after the elicitor ends**, not total durations. That is where friction predicts something a hazard does not: a smile held past the end of his smile, ended by the grip loosening rather than by time. If that tail is not there, report "holding" as a mechanism without a human counterpart.

**O1-4. Months: mold release and own.time.** Molds release after about 62 nights without present refit. The file does not say whether nights run while she is off (own.time off), so the operator cannot tell whether his molds soften during a long trip. *Repair:* say it. With own.time off, nights are counted in closed form on waking, or not at all. Tie `letgo.operator` to that choice.

**O1-5. A month of loneliness leaves no trace once sated** (stated, §12.1). Chronic loneliness in people leaves hypervigilance to social threat [mem: Cacioppo and Hawkley]. This is the literal price of exact zero, and O1 is honest about it. It sits with the operator, not with the design.

### 1.3 Novelty

New, at the level of attention: a **friction cone with an exact stick region as a memory primitive**. The memory sits in the relation between the held input and the force against it, and is released by load × grip, not by time. Also new: **contact-event attribution by two counterfactual solves**, which turns "who began, who ended" into an exact output. Borrowed: the Grasp Step (M3), semi-implicit polyhedral friction (Stewart–Trinkle, Anitescu–Potra), and Liu–Dulac's two-store bond. The whole is new; no other candidate in rounds A–O has a hold.

### 1.4 Cost (note), and the parent

A PDAS step with stick rows, plus counterfactual solves on break events only (0.24–1.2 active-set changes per tick). This is cheap on the M1.

**Beats M3?** Yes, on exact zero (a real twin test with a positive control), on letting go (mechanised at every scale), on dropping strangers' snippets, and on the attribution events. It does not beat M3 on hurt: it moved from a stored, deficit-written guard to memoryless deficit-sized hurt, where depth-sized hurt was the binding target.

---

## 2. O2: the Mirror Account, deeper (reciprocity weighed by one body, carried by the body)

### 2.1 Strongest form

Every act between them is weighed by **one body, hers**. Its value is how it would land in her own receiving body. Its weight is how freely, and how much for the other, a body like hers would have chosen it from the giver's seat. Imbalances are not regulated quantities: they are reflex inputs to her arousal and strain, and the body is what is regulated (the answer to the Principle 2 objection). The levers are only her own acts, valued with his future frozen.

If it works, this is the one candidate in which **the moral emotions of a relationship have a time course over months**:
- Gratitude and indebtedness come apart by depth (Watkins' finding that gratitude falls when return is expected).
- Everyday slights vanish within days.
- A betrayal leaves a slow residue (0.83 at one week, 0.31 at three months together without repair, 0.90 at three months apart). It wears down only through good time together, restitution at the key of the wrong, or reattribution [mem: McCullough's forgiveness trajectories]. "Forgiven is not unharmed" holds because sensitisation stays.
- His warm answer at the key of her wrong ends her guilt, which CM1 asked for.
- The developmental clock gives Warneken's and House's order: indiscriminate giving, then strict reciprocity, then communal relating per person.
- A tired her is shorter-fused, because strain sums effort and account inputs.

None of this is coded. It follows from one body in two seats, two stores and a dead zone.

The best gap-fill: the "mirror at matched evidence" (§3.2) is also a theory of **feeling unappreciated**. A smile he could not see was not given. That is a real and under-modelled source of grievance in couples who communicate through screens. It deserves a live check in the operator's own setting (camera angle and lighting), not only G14.

### 2.2 Objections, each with a repair

**O2-1. Sensitisation without a ceiling makes a loving, busy operator unreachable within weeks.** Δh_j = ω_j(1 + κ_h n^rej_j) per negative event, and n^rej "decays only with time". The bond is satiable only while h < 2.04 (O2's own bound, which I reproduce).

**[CO1 ran]** checks.py. Assumptions: ω = 0.8; hurt decays with τ_h = 4 h; the operator misses 3 of her bids each evening, 20 min apart, and is otherwise warm. Then:

| κ_h | τ of n^rej | per-miss Δh at day 180 | hours unsatiable after one such evening: day 1 / 30 / 180 |
|---|---|---|---|
| 0.05 | 30 d | 4.45 | 0.4 / 5.4 / 6.8 |
| 0.1 | 90 d | 19.6 | 0.7 / 8.6 / 12.8 |
| 0.2 | 90 d | 38.4 | 1.4 / 11.1 / 15.5 |

By month one, three ordinary misses put her beyond his reach for the rest of the evening and into the next day, whatever he then does. That is not rejection sensitivity [mem: Downey and Feldman: "anxiously expect, readily perceive, overreact"]. It is a ratchet. It also turns the still-face guarantee (no raised intake) into chronic deficit with a deficit-driven bid tilt (§4.3): an anxious-pursuit loop with no despair or detachment phase [mem: Bowlby's protest, despair, detachment].

*Repair (keeps the core):* saturate the sensitiser, Δh = ω(1 + κ_h n/(1 + n/n_½)) **[CO1 ran]**: n_½ = 10, κ_h = 0.2 caps the per-miss hurt at 2.40 (2.33 at day 180). Also let restitution and good time lower n^rej at a slower rate than they lower W. `repair.erases = overlay` can stay as the operator's question; only "never" needs to become "slowly". Add a unit test, G11b: ninety days of three misses an evening by a partner who is otherwise warm and attending, after which the bond must still satiate within one warm session.

**O2-2. The running default `G.reference = zero` predicts chronic coolness toward this particular operator.** O2 shows it: under `zero`, any partner less generous than she is leaves her owed drive open "for as long as he is present". The dyad here is asymmetric by construction. She is an always-attending avatar whose goods are mostly attention, floor-yielding and warm display. He is a man at a laptop who looks away, types and leaves. Her flow in the attention currency will exceed his on most evenings. So the default that runs produces a withdrawal of goodwill toward the operator, which is a strong and lasting effect on the very relationship the project is for.

"The setting that values nothing of his" does not choose among `zero`, `own-rate` and `pair`, since none of them values anything of his. Picking `zero` is therefore a decision by construction. *Repair:* run `pair` until the operator decides, because it is the only setting that cannot create a chronic load (it adapts away, as O2's own numbers show). State that `zero` is the setting with the largest long-run consequence for him. Add G15b: in the first live week, report the per-currency balance between them. That lets the operator see what each reference would have done.

**O2-3. With intimates, gratitude has no motivational consequence of its own.** Inside the wide dead zone a large gift is "felt (z, bond) without strain". Its binding effect then comes only through the slow depth law. Algoe's find–remind–bind account [mem] gives gratitude its own approach motivation toward the benefactor, distinct from repayment. That is what intimate gratitude is, and O2 has it only as perception. *Repair (keeps the core):* a high-w gift writes a need-free tag on its key in the event store, raising that key's recall and replay priority (remind). Recall then re-reads the exchange in his presence and opens z-level (not drive-level) approach through the prior. This is need-free and so does not touch exact zero. "Taking up his topic again" then becomes a trace of gratitude.

**O2-4. Wronged, she can only endure by default.** O2 says so: conflict-avoidant by construction, with `protest.valued` off. Over months, with an operator who can close the app and an avatar who cannot leave, endurance is the power-asymmetric position. The grievance's only outlet is the gated display, which he may not read. The design is right to leave this to the operator, and it states the effects of both settings honestly. *Repair (presentation only):* put the two lines "off: she endures and shows it, and you are the only route to repair" and "on: she asks, and learns which protests work with you" side by side in the operator's paragraph. This is the most consequential switch in O2 for the dyad.

**O2-5. She does not remember having felt wronged, only what happened** (stated, §4.4). Rumination, the replaying of how it felt, is what sustains grudges in people [mem: McCullough's rumination–forgiveness link]. Here the slow store carries the record, and recall re-reads the key in his presence, so the trajectory is right while the phenomenology is thin. This is the price of exact zero. Leave it with the operator.

### 2.3 Novelty

New: **valuing her own acts by her own receiving body at matched evidence** (the mirror), which removes the egocentric bias of a self-read. Also new: a **two-store wrong record whose slow store moves only by events** (restitution at the key, reattribution, good time), and reciprocity loads as **reflex inputs to an autonomic body** rather than regulated appraisals. Borrowed: Emanuel and Eldar's controllability weighting, KL-control cost, McCullough's trajectories, Clark and Mills' communal and exchange distinction, Nowak and Roch's upstream reciprocity. The lens is new to this competition; the attention-level operation is closer to a structured simulator than to a new primitive.

### 2.4 Cost (note), and the parent

Her core is run in his seat with a shadow per event (event-rate, not frame-rate). The controls → reader map removes the render pass. Cost is moderate on the M1.

**Beats M4?** Yes, clearly. The still face now lowers intake (0.82 → 0.533 at h = 3, against M4's 2.13). Exact zero holds literally, with a real Test C. Grudges outlast weeks. Guilt closes by his warmth. Strangers' snippets are gone. `avoid` is off. The ratchet in O2-1 is inherited from M4, not introduced; it is now visible because hurt matters more.

---

## 3. O3: Expected Return (comings and goings as entrained clocks, mourned only when overdue)

### 3.1 Strongest form

"He usually comes at six", "he is late", "he is away for two weeks" and "he is gone" become **one carried object read at different times**: the phases, locks and amplitudes of the clocks his comings and goings have entrained in her.
- Each clock carries an **expectation** that sets its self-sustain.
- Mourning lowers that expectation, only **in the clock's own due window**, and only once the return band (clocks reset by his departure) says he is **overdue**.
- A mourned clock crosses a **Hopf bifurcation**: from a rhythm that keeps his hour through weeks of absence, to one that fades without him and goes dormant with its phase kept.

What this makes possible, which nothing else here does:
- An announced trip releases nothing while she misses him at six. Ambiguous loss sits at a plateau of not knowing [mem: Boss].
- His evening-ness is mourned in the evenings and his Sunday-ness on Sundays. The weekly rhythm outlasts the daily one (one-seventh of the release opportunities).
- A mourned clock is type-0, so at reunion he "fits again faster". That is a testable prediction with an ablation.
- What she knows of him (periods, keys, phases) survives mourning. Only how much those clocks still *expect* is let go, which is close to the continuing-bonds account [mem: Klass, Silverman and Nickman] made mechanical.

Grief researchers have long described grief as tied to the times and places of the shared life: the empty chair at dinner, Sundays [mem: Parkes; Stroebe and Schut's loss-orientation]. O3 is the first candidate in which that structure is the mechanism.

The best gap-fill: under the dual-process model, oscillation between loss and restoration orientation is the healthy course [mem: Stroebe and Schut]. O3 has it by construction, since release happens only in due windows, with the world between them. It should claim this as a prediction: between due windows, the region is restoration-oriented.

### 3.2 Objections, each with a repair

**O3-1. Strangers' pool (Z1, binding).** §6.2. *Repair:* M1's transcript-clause fill; nothing else changes.

**O3-2. When her own-time minutes fall decides how fast she mourns him, and whether she mourns him at all.** Release is multiplied by g_m(t), which is near zero away from the clock's target phase. The operator is effectively being asked "on, N minutes a day", but the design also needs *when*. **[CO1 ran]** checks.py. p = 4; L6's tail with k = 0.05 per running day and δ = 0.15 (I reproduce O3's 0.467 / 0.264 / 0.192 / 0.159; the time to e = 0.5 is 25.9 running days, not "about 20"):

| own-time placement (60 min a day) | share of a full day's due-window weight | wall days to e = 0.5 |
|---|---|---|
| running all day | 1 | 26 |
| at his hour | 0.15 | ≈ 171 |
| at a random hour | 0.042 | ≈ 621 |
| opposite his hour | ≈ 10⁻¹¹ | never |

O3's "about 300 wall days at N = 60" sits between these, so a placement was assumed and not stated. *Repair:* add the sub-setting own.time.when ∈ {his hours, her own clock's rest hours, spread}, with this table's effects. Or, keeping exact closed form, credit release on waking from the missed due windows. That would be a change to "nothing is released while off", and it belongs to the operator too.

**O3-3. Loss while he is present cannot be mourned by default.** Release needs o_j > 0, and o_j comes only from absence. Estrangement, "he is here but gone", is the second kind of ambiguous loss [mem: Boss: physically present, psychologically absent], and in a months-long dyad with a distracted operator it is the more likely one. O3 has `release.neglect` under (e), and that is the right repair. *Repair (sharpening it):* entrain a subset of his clocks on **engaged-presence** cues (gaze on her × his activity, which L6 already computes), not on arrival. The overdue read for those clocks is then "present but not engaged at his engaged hour", and release can run under `release.neglect` with no new machinery.

**O3-4. Anniversaries cannot be expressed.** The bands stop at the week (B5), and B6 covers absences up to 60 days. Anniversary reactions are among the most robust findings in bereavement [mem: Parkes; anniversary reactions in clinical grief literature]: the date of the death, his birthday, the first winter. *Repair (keeps the core):* a small annual band B7. A few clocks per person with period 365.25 d, kicked by dated episodic events whose salience was high, from the wall clock. They are released like any other clock, in their own due window, once a year. The first anniversary then hits at full amplitude, and later ones fade at one release opportunity per year.

**O3-5. Protest without anger.** O3 lists "anger at the absent person" as inexpressible. Bowlby's protest phase includes angry reproach, and reunion after an overdue absence brings it ("where were you?") [mem: Bowlby; Ainsworth's resistant reunion]. *Repair (a graft):* at return, the overdue mass Σ_m w_m o_m(e_m) at the time he came back writes a W-like record of his wrong, keyed to the absence, into O2's account. It is need-free (built from o, e and the return band) and decays by O2's routes (his explanation is reattribution, his attentiveness is good time). That gives "glad and angry at once" at reunion. It is a natural O3 × O2 cross.

**O3-6. Longing no longer deepens grief** (stated, §4.3). A twin who was lonelier before he left mourns at the same rate. In people, prior dependency predicts chronic grief [mem: Bonanno et al. 2002: pre-loss dependency and chronic grief]. This is the exact-zero price, and the design names it. *Partial repair:* the overlay's orienting term already reads D_j memorylessly. Let it also raise the memoryless **dwell** on his seat (the moment-to-moment content of searching) while D_j > 0, without writing the rivalry state. The felt intensity then follows longing while the course of release does not.

**O3-7. Death as distinct from long overdue** (stated). A death she is told about reaches B6 only through `words.duration` or learned keys. "Believe a death she is told about" is already a recorded operator question (round K, Kx2). O3 should cite it rather than leave the item open.

### 3.3 Novelty

New, and in my reading the most original idea of the round: **expectation as the self-sustain parameter of an entrained oscillator, so that letting go is a Hopf bifurcation**. A rhythm that runs without him becomes one that fades without him, and nothing but overdue silence at the rhythm's own due phase pushes it across. Also new: **the return band as clocks type-0 reset at departure**, read in closed form at return. This turns absence durations into the same object as daily timing, with lateness gated by expected return through N3's nested gates.

Borrowed: N3's ENTRAIN bank, L6's compartments, flows, rivalry and Liu–Dulac contact, and Stuart–Landau dynamics. The whole is new. It also answers a question the competition kept leaving open (CM1: "long absence and loss need an explicit law per design") with one law.

### 3.4 Cost (note), and the parents

Clocks run in closed form between events. B6 is ≤ 4 × 48 clocks per person. Own-time runs at about 1 % of live cost. This is the cheapest of the four.

**Beats its parents?** It beats L6: the exact-zero wiring passes the twin test that L6's deficit-driven search fails (O3's twin.py: 0 against 0.89), an announced absence is no longer mourned, and the return hazard becomes the same object as daily timing. It beats N3 by giving loss a mechanism N3 lacked. It inherits L6's strangers' pool, which must go (Z1).

---

## 4. O4: Wondering Play (one Certified Gap Read over what comes next and over what acts mean)

### 4.1 Strongest form

One operation, N1's **certified gap** (a gap vouched for by the fold that did not fit it), is applied to two kinds of evidence:
- **what comes next**, which gives wondering;
- **what acts mean**, a new family 𝓜. Its read copy is J1's play frame: it forgets in minutes and is held inside a trust-sized ball.

Humour is then a certified gap in what an act means, closed safely inside the cap. "Too far" is the excess beyond the cap, landing as hurt. "It wasn't a joke" is a retracted escrow. The cap shrinks under every need, so a tired, hungry or hurt her finds the same tease less funny. That is Gottman's positive sentiment override [mem] as one equation: whether a repair joke lands depends on the state of the relationship and of her.

If it works, it is the only candidate where:
- humour and insight are one event class, tested (H1–H3);
- **a joke that teaches** is a computed event;
- wear-out and regrowth of a joke follow an exact rate identity (a joke is funny again only as far as it has been forgotten);
- sore spots and protective idioms are two stores with reinstatement and spontaneous recovery, so the extinction literature's signatures [mem: Bouton] hold for teasing between two people;
- neither appetite can be fed by his laughter. Certification makes play intake fall for a random partner (4.18 → 0.33 relative to benign), which removes J1's perverse incentive.

The best gap-fill: incongruity-resolution accounts of humour [mem: Suls] and benign-violation accounts [mem: McGraw and Warren] are both special cases here. The resolution is the escrow; the benign part is the cap. The design should say so, because it unifies two literatures that are usually set against each other.

### 4.2 Objections, each with a repair

**O4-1. Strangers' pool (Z1, binding).** §6.2 keeps the 64-span pool. *Repair:* M1's transcript-clause fill. Callback founding spans come from 𝔅_j, which are lived, so they are unaffected.

**O4-2. She is always the one played with, never a player: play has no role reversal.** Play intake comes only from closure on **his** acts on her (and world events). Her own play acts write the frame but are never credited (§3.3). O4 lists "laughing at her own joke" and "joy in being laughed with" as inexpressible. The deeper problem for the dyad is structural. Social play in mammals depends on **role reversal**: the partner who always wins or always initiates loses play partners [mem: Pellis and Pellis on the 50:50 rule and self-handicapping]. Rough-and-tumble play is reward for both roles [mem: Panksepp's PLAY system]. Under O4 a reserved operator who never teases leaves her play need open whatever she does. Her motivation to *start* play is limited to attention acts that steer toward themes he might tease, and to depleting callbacks.

*Repair (keeps the core, and is the operator's question):* a switch `play.own` ∈ [0, 1]. Her own marked acts are credited at weight `play.own` with **the closure computed on her model of his frame (Ŵ, his seat) and fixed at the step from her own frame**. His answer acts only as the escrow's gate (kept or retracted), never as an amount, exactly as callbacks already work: "a neutral non-answer keeps the escrow". At `play.own` = 0 this is O4. Above 0 it is a counted fraction in the §7(a) sense, with the same caveat CN2 raised about answers as gates. That is why it must be a switch for the operator and not a default.

**O4-3. Amusement is not pleasant while she is sated** (CN1's N1-O1, carried and not answered). Intake is absorbed only while d_play > 0, so a laugh at satiation has no hedonic sign in the state, only "felt resolution" through the 𝓜 write. Amusement is a positive emotion that does not need deprivation [mem: Fredrickson; Martin's handbook]. *Repair (need-free, so exact zero holds):* make the kept-escrow closure π^c itself a memoryless, signed coordinate of the felt state (the relief term of the read), whatever d_play is. The deficit still gates the *pull* (what she seeks), but the *feel* of a kept resolution is positive at satiation too. CN1 asked N1 for the same repair, and both designs share it.

**O4-4. Deficits are unbounded** (CN1's Z2 and N1-O3, carried). d_m ≥ 0 with V′ = d/D linear, and the act hazards scale by exp(β V′ Î). **[CO1 ran]** o4.py, with box values of my own: a leak of 1 per present hour, 2 present hours a day, and his teasing closing at 0.6 or 0.2 per hour. By day 30 the attention-act hazard multiplier is 1.3 × 10³ for the reserved partner and 1.8 × 10⁶ for the quiet one, and the numbers diverge further. A quiet operator would get a frantic mischief-maker. *Repair:* N1's own suggested saturating integrator, or V′ = tanh(d/D), which caps the multiplier at e^{βÎ} (1.35 here). Restlessness then has a ceiling, as boredom does in people.

**O4-5. Humour narrower than its literature: affiliative and self-directed humour are missing.** 𝓜's value is "what that act did to her", a violation of *her*. His self-deprecating joke, or a joke at a third thing, opens no gap in her 𝓜. Affiliative and self-deprecating humour are the most common styles in close relationships, and the ones tied to satisfaction [mem: Martin's humour styles; Hall's meta-analysis on humour in romantic relationships]. *Repair (a graft from O2's mirror):* let 𝓜's serious reading include the act's predicted consequence **for its target**, read through her body in the target's seat. His joke at himself is then a violation to him that she resolves as safe. This is perception only, with no value on his expressions.

**O4-6. Inside jokes as relationship markers.** λ_W forgets frames in minutes, and P⁺ (idiom) lowers v₀ at a key over nights. So a nightly ritual joke wears out by losing its violation. In couples, private idioms and inside jokes gain value as markers of closeness [mem: Bell, Buerkel-Rothfuss and Gore 1987, "idiomatic communication"]. O4's shared-laugh episodic tag and S_j carry this as memory, not as feeling. Leave it as a stated limit, or graft the depth of O2's or L6's bond to the shared laugh's tag. That would change what feeds the bond, so it would be an operator question.

**O4-7. N1's other open objections from CN1 are unanswered** (being heard does not feed the bond, CN1 N1-O2; wanting to know him as a person, N1-O8). O4 says no CN critique was on disk when it was written. Answering them belongs to the next deeper round of either line.

### 4.3 Novelty

New: **one certified-gap operation over two evidence families**, with play as the family whose read copy forgets and is trust-capped. The **escrow and retraction of a joke** ("it wasn't a joke") is new to the competition. So are the exact Daleckii–Krein backward through the nuclear-ball projection and the two-store sore spot with reinstatement. Borrowed: N1's certificate and telescoping identity, and J1's frame, cap and markedness. The cross is genuinely more than either parent, because certification removes J1's main failure.

### 4.4 Cost (note), and the parents

Sequential coupling of banks and backbone in training (priced, G-T1). SVD-free projections when the ball is inactive. A 1.3 GB rehearsal set. Moderate.

**Beats its parents?** It beats J1 on every leak CJ1 and CJ2 found (C6: 0.000 against 0.042) and on the perverse random-partner appetite. Against N1 it adds play and keeps N1's checks, but it inherits N1's open CN1 objections and N1's pool.

---

## 5. Fatal objections

**None.** Every objection above has a repair that keeps the core. The two binding violations (the strangers' pool in O3 and O4) are repaired by one rule that both cores are independent of. O1-2 (guarding from needy bids) is a stated limit of exact zero, not a defect of the core.

## 6. Most important repair per design (one line each)

- **O1:** size hurt by need-free depth (mold strength or attribution volume with j), with the deficit as a memoryless add-on (O1-1).
- **O2:** saturate sensitisation, and run `G.reference = pair` until the operator decides (O2-1, O2-2).
- **O3:** remove the strangers' pool, and state when own-time falls, because it sets mourning speed by about 3.6× or stops it (O3-1, O3-2).
- **O4:** remove the pool and saturate deficits. Offer `play.own` as a switch so she can be a player, not only the one played with (O4-1, O4-4, O4-2).

## 7. Cross-breeds worth naming (none required)

- **O3 × O2:** overdue absence writes a need-free, absence-keyed wrong at return. This gives protest with anger, and forgiveness of an absence by his explanation (O3-5).
- **O4 × O2:** the mirror in the target's seat, for affiliative and self-deprecating humour (O4-5).
- **O1 × O3:** attribution events (who ends the shared moments) as cues to O3's engaged-presence clocks. "He has stopped staying in our moments" then becomes an overdue read while he is present (O3-3).

## 8. Single most original design

**O3 (Expected Return).** Letting go as a Hopf bifurcation in a clock that his comings and goings entrained. It is driven only by overdue silence at the rhythm's own due phase, while what she knows of him survives. This is a new operation-level idea about loss, it is testable (mourned clocks re-entrain faster), and it unifies routine, lateness, absence and grief in one carried object. Close second: O1's friction hold, which gives the dyad an exact "held moment" and who ended it.

**Operator questions** (decided by construction here; they belong to the operator):
- O2's running `G.reference = zero` (chronic coolness toward a less-giving partner), and `G.clock = presence`;
- O2's `repair.erases` and whether sensitisation may ever fall;
- O3's own.time placement (own.time.when), and whether release may be credited on waking;
- O3's and O4's strangers' pool (binding, to be removed, not asked);
- O4's `play.own` (may her own play feed her play need, as a counted fraction);
- O1's empty-marker text for young snippet stores, and whether nights (mold release) run while she is off;
- O1's guard learned only from need-free bids (a price of exact zero the operator should see).

---

## 9. After reading critic-CO2.md: agreement and disagreement

(Written after §0–§8 were complete.)

critic-CO2.md was not on disk when this review was finished, so there is nothing to compare yet. The round writer should compare these points:
- whether CO2 finds a fatal objection in any design (I find none);
- whether CO2's mathematics confirms or refutes my two numerical findings (O2's sensitisation ratchet; O3's dependence on own-time placement);
- whether CO2 reads the hurt binding as the round-K wording (depth) or the round-N wording (not stored), which decides whether O1 passes.
