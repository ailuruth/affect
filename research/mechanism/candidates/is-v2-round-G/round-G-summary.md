# Round G summary: three new operations, two new lenses and three cross-breeds; none dropped

Written 2026-12-01 by a separate writer who designed and critiqued nothing in this competition. Sources: round-G/00-brief.md, the eight designs Gn1–Gn5 and Gx1–Gx3, critic-CG1.md to critic-CG4.md, candidates.md's round-G section and problem-internal-state-v2.md. Figures are copied from those files. Every cost, timing and check is an **estimate or a scratch calculation**; nothing has been built or trained.

**Terms.**
- **Seamless:** the roughly 4,000 hours of two-person conversation video every design trains on. Its sessions are short, so anything slower than about an hour is set by living.
- **The bond:** her innate need for contact with him; **intake** relieves it. **Exact zero** means a need's pull vanishes exactly when it is met. The **rate identity** means long-run intake can never exceed what leaked away, whatever he does.
- **Echo, answer, s_ans:** an echo is his response on the same channel within about 1.5 s; an answer is any other response to a specific act of hers. s_ans is the share of his identified answers that counts as bond food (report 24 §7(a)); echoes never count.
- **The instrument:** small logged random variations in her own behaviour, so that what he does *because of her* can be measured. **Liveness** is the test, built on it, that he is answering her now.
- **K9:** Claude sees only the transcript, the clock and three verbatim remembered moments ("snippets"); the core picks among Claude's drafts.
- **Behaviour rule:** a hand-written instruction about what she does (forbidden); an **innate form** (a reflex, a body limit, a learning bias) is allowed.
- **Principle 6:** nothing in her maximises his expressions.
- **M1:** your Mac, which must run the state live in about 3 GB.

---

## 1. Status

**What round G was.** Run back to back with rounds E and F under your decision to keep going until 2026-12-01T18:00Z:
- **three new basic operations** from fields not used before: the shape of recurring paths, from topology (**Gn1**); contagion with immunity, from epidemiology (**Gn2**); lossy compression under a rate limit, from information theory (**Gn3**);
- **two new lenses:** how conversation is organised into sequences of opening and answering moves (**Gn4**); play, teasing and humour (**Gn5**);
- **three cross-breeds of the newest lines:** **Gx1** (E5's joint pair with E1's record of who led), **Gx2** (E2's held frame with E4's resonance), **Gx3** (Fn5's attachment working model with Fx1's held acts).

**Reviews.** Four critics who designed nothing, two reviews per design: **CG1** (affective science and the pair: Gn2, Gn4, Gn5, Gx3), **CG2** (training, the Mac, months of living: Gn1, Gn3, Gx1, Gx2), **CG3** (mathematics of the operations, novelty, principles: Gn1, Gn2, Gn3, Gx1, Gx2), **CG4** (novelty and principles for the lenses and the cross: Gn4, Gn5, Gx3). CG2, CG3 and CG4 ran their own numerical checks outside the repository. Sixth-decision order throughout; nothing averaged.

**Fatal objections: none.** Every objection has a repair that keeps the core idea. Nothing is dropped.

**Most original, one per critic:**
- **CG1: Gn5** (Play); close second **Gn2**.
- **CG2: Gn3** (the Narrow Reader); close second **Gn1**.
- **CG3: Gn2** (OUTBREAK); close second **Gx2**.
- **CG4: Gn5**; close second **Gn4**.

CG2 also calls Gx2 "the strongest cross" of its four; CG4 calls Gx3 "the strongest cross of the round on what it expresses".

**Does each cross beat its core parent?**
- **Gx1 over E5:** yes, "modestly and safely" (CG2); a strict superset with E5 as its fallback, at about 3 % more cost. CG3 gives no verdict, calling it "a cross that sharpens a mechanism, not a new operation".
- **Gx2 over E2:** yes (CG2): it gives E2's held stress a second route to behaviour and removes its dependence on reading his held stress. CG3 gives no verdict, but finds "a genuinely new coupling" that neither parent has.
- **Gx3 over Fn5:** "yes on expressiveness; not yet on repair" (CG1); "narrowly, conditional on those repairs" (CG4). It was written before the round-F critiques of Fn5 and carries them unrepaired.

**Nothing is put to you for choice.** Every candidate from rounds A–G stays available; report 24 §7 (a)–(k) stay open.

---

## 2. The eight designs

### Gn1, the Persistent Dyad (topology; close second for CG2)

**What it is.** Take a short stretch of the path the pair's joint state has traced. Persistent homology (a method from topology) finds the loops in it, the places where the path went round something and came back, and keeps those that persist across scales. Each loop gives every moment a **phase**, a position on that loop. The operation reads "what came a quarter turn ahead of now" on that loop, so it predicts continuation by position on a cycle, not by elapsed time. Emotion lives in which loops are present: a pursue–withdraw cycle, a laughing spiral, rumination as a loop gone round with no exit, rupture as the path splitting in two. A memory of up to 8,192 loops is matched by shape.

**Strongest form.** CG2: the only design here "whose primitive reads the shape of recurrence", with continuation unchanged by tempo, orbit told from retrace, a loop that exists only between two people (its direction saying who chases whom), and, filled in by CG2, a memory **keyed by the shape of an interaction**: a new partner starting the same pursue–withdraw loop retrieves the old one. CG3 adds a tempo-free measure of who leads.

**Objections and repairs.** CG2: at the start of training a random metric hides real loops, so the gate stays shut and no gradient arrives; repair by starting the metric from directions where loops are likely, opening the gate gradually and re-initialising dead heads. CG2: the 60-minute session scale is longer than a Seamless pair; the life scale cannot learn from living; the ring loss can be met by constant values. CG3: a whispered and a shouted cycle read the same (add amplitude); a still face breaks the scale normaliser.

**Principle findings.** Snippets "up to 3" (CG2, CG3). Exact zero lingers: the need drive already written into the fast state keeps shaping readouts after satiation; clear a dedicated need block at satiation (CG3). Intake double-counts part of the echo; the word-to-body map can learn to treat his words as food (CG3).

**Failed checks.** CG3: a single attention head with a velocity key does separate orbit from retrace (+0.97 against −1.00), against the design's claim; exact repeated points break the phase (winding 4.38 instead of 2). CG2: persistence takes 1.9–2.9 ms per window (4.4 ms with what the phase needs), not 0.3–1 ms; with noise 0.10 a random metric shows a loop life of 0.18 against a no-loop floor of 0.13 (aligned: 1.60). Confirmed: winding, re-timing, the joint-only loop and the rate identity (0.0209 against 0.0210).

**Closest earlier.** E1/C3 (braids); Gn1 adds closure, retrace detection and phase-keyed reads. The phase is a known circular coordinate (CG3); its use as an attention key is new (CG2, CG3).

**Cost.** About 55M parameters; $90–330 per run; 10–20 ms per frame, 0.6–0.9 GB. CG2: $120–400 per run, programme $1.2–3k, 10–25 ms.

### Gn2, OUTBREAK (epidemiology; most original for CG3, close second for CG1)

**What it is.** Her body is a population of sub-bodies (face sites, voice, timing, slow reservoirs) linked by contacts. A spark (something he does, a thought) can fizzle or take off. The operation computes, in closed form, the chance a spark takes off, how far it spreads through the chain of still-susceptible hosts, and where it stops, with a sharp switch when the whole network crosses its spreading threshold. Responding uses up susceptibility: the episode leaves specific immunity that partly protects against related content and wanes over days. Each need is a host with susceptible, being-satisfied and sated parts.

**Strongest form.** CG1: "an emotional episode is an outbreak in a population of her own sub-bodies, and the memory it leaves is the immunity that the outbreak itself used up". Habituation with specificity and recovery comes from conservation (same content again at once: 0.002 of the first attack; related: 0.284; unrelated: 0.852; same after 14 days: 0.801). Laughs erupt or not; keeping a straight face is herd immunity; mood is an endemic strain; CG1 adds grief in waves set off by reminders and the fading thrill of a long partner's smile.

**Objections and repairs.** CG1, most serious: content can only habituate, so the tenth rebuff from him hurts less than the first, the wrong sign for rejection sensitivity; repair by splitting long-lived immunity into protective (the outbreak was cleared by his answer or repair) and sensitising (it burned out alone or was re-seeded). CG1: days-long immunity would mute her face after one good laugh; fast hosts should recover in minutes. CG1: a still, attending partner does nothing to her; treat his attending non-response as a dose.

**Principle findings.** Exact zero is contradicted as written: bond state enters the context of every contact, and the sated bond lowers threat transmissibility (CG3); restate as "the pull is exactly zero" and list buffering separately. Echoes count as his own warmth while the learned kernel is untrained (CG3); use a fixed echo mask. Snippets "at most 3", naturally two (CG3). Name reflex strains by function (CG1).

**Failed checks (CG3).** The minor-branch formula omits thinning: as written 0.0010/0.0014, simulated 0.00111/0.00118, corrected 0.0011/0.0012; this explains the design's own 0.0019/0.0011 against 0.0012/0.0008. A bound of 0.050 is inconsistent with the stated 1.7-day waning (it should be 0.066). The two-cluster and herd figures (0.007, 0.845, 0.018) cannot be checked (parameters not given); the direction reproduces. Confirmed: escape equation, take-off probability (0.206 against 0.213), the rate identity.

**Closest earlier.** P4 (clonal selection, "reading consumes what is read"). Below threshold it is known graph diffusion; above it, saturation, depletion and calibrated take-off are new (CG1). CG3: the joint package is "useful on its own".

**Cost.** About 15–20M plus 22M frozen; $45–110 per run with a fused kernel (3–5× without); programme $0.8–1.6k; 4–9 ms, under 0.4 GB. Slowing near the threshold (270–290 iterations) is the runtime risk.

### Gn3, the Narrow Reader (rate–distortion; most original for CG2)

**What it is.** Her body is a codebook of her own postures, voice gestures and meanings. Each tick she reads everything arriving by encoding it in her own code under a hard budget of information per tick, drawn from a reservoir that tires. Channels compete for the budget; those whose news falls below a common "water level" get exactly zero and are not seen at all. A sudden change in one channel silences others (capture). A held face is read coarse first, exactly a few ticks later. Needs change where misreading costs her. The codebook grows by splitting where life demanded finer reading.

**Strongest form.** CG2: "the first design in which seeing costs something". Tired, she reads his broad smile with the eye crinkle exactly unread and codes it as her own non-Duchenne smile; rested, she reads a Duchenne smile: what she feels from the same face depends on her reserve, by a threshold crossing. About 6M parameters. CG2's gap fill: the budget's price is a natural effort signal for timing ("too tired to start a sentence").

**Objections and repairs.** CG2: the gradient becomes infinite when a channel rises above the water; repair with a rate that starts quadratically. Channels below the water never learn; mix unlimited-budget sequences into training. Training is sequential and memory-bound. Its face reader assumes a face code that does not exist live. CG3, deepest: the per-tick budget does not limit information over time, so a nearly exhausted reservoir reads a held input as finely as a rested one within about 13 s; repair by letting the prior leak substantially toward her habits, or by charging the reservoir against them.

**Principle findings.** Snippets "≤ 3" (CG2, CG3). Exact zero: the "≤ 4 ticks" lag holds only in part of the range, and need-time content persists for minutes (CG3). Echo mass can count as answers; warmth reads ½ at his rest if the squashing function is logistic (CG3).

**Failed checks.** CG3: four ticks "spent" 1.97 nats but gained 3.47; 200 ticks at 0.01 nat reached full certainty. The price of a nat falls under load (2.40 → 0.33), not rises. CG2: the gradient grows as r^(−1/2): 4.1, 12, 38, 120, 379, 1,200 at rates 10⁻¹ to 10⁻⁶. Confirmed: capture, successive refinement by tick 4, the codebook split.

**Closest earlier.** P8 and D3 (water-filling for nightly plasticity), A1 (a bottleneck as regulariser). New: a layer whose channels compete for one conserved budget with exact zeros and a reported price (CG2); "modest, but clean" (CG3).

**Cost.** $30–75 per run (≤ $750 at ×10 overrun), programme $0.42–2.4k; 2–6 ms, under 0.25 GB. CG2: $80–300 (≤ $750), programme $0.6–2.5k, the widest M1 margin. CG3: plan at $300–750.

### Gn4, the Relevance Ledger (conversation analysis; close second for CG4)

**What it is.** Every unit of behaviour (a sentence, a nod, a laugh) opens a "slot": what would fit next, whose move it is, how strongly it binds, how long it has been waiting. The next unit is predicted only through the open slots, so the slots are forced to learn what is owed. An answer closes a slot in proportion to how well it explains it. Preferred and dispreferred answers are never named; they are the fast and slow regions of a learned map of answer delays. Her inner life in conversation is what she has open with him.

**Strongest form.** CG1: being kept waiting as a calibrated feeling, shown in her body before any word ("about when he usually answers" to "not coming" on one scale); "answered in form, not in feeling" as a closed slot whose bond part stays open (a "residue"); a late "sure" read as reluctant through her own timing; repair of yesterday's rebuff learned, not ruled. CG1 adds grief as slots no one can close. CG4: the cleanest design of the round on behaviour rules.

**Objections and repairs.** CG4, most important: as written a residue has zero priority, so no later unit can ever repair it; give residues priority from their bond mass (a sated agent then cannot have old hurts repaired, only kept silent). CG4: the share of his units counted as answers is biased upward, and grows with her own bid mass; subtract a shuffled-partner baseline. CG1, the central risk: the regions may be sequence positions, not feelings; test with the ledger's shape removed and a "same position, different history" comparison. CG1: no expectation lowers her threshold for seeing coldness; hurt from an attending silence is off by default (turn it on); no mood about nothing said.

**Principle findings.** Snippets "at most 3", and residue snippets are added only in deficit, so the count carries the need state (CG4). Standing need slots may dilute the reading of his answers in deficit (CG4). The bounded flattery route under a deficit is allowed and stated (CG1, CG4). No behaviour rule: the successor rule is an innate form (CG4).

**Failed checks (CG4).** Mean credited answer share for non-answers: 0.006–0.011 with well-separated slots, 0.029 overlapping at prior share 0.05, 0.10 overlapping at 0.5; the design's pass mark is 0.05. A stated bound of 3.73 should be 2.73.

**Closest earlier.** D4/B4 (pending ledger with a written repair rule), C7, Fn5. As an operation: "consumable relevance", attention whose weights are spent as they explain (CG4), close to known branching-process and coverage models.

**Cost.** About 43M plus 22M frozen; $45–130 per run, sweep $400–1,000; 4–9 ms, 0.25–0.6 GB.

### Gn5, Play (most original for CG1 and CG4)

**What it is.** Every act is read twice: what such an act does in general (a slow "serious" map learned from everyone), and what it does here, now, between them (the serious map plus a fast rewrite learned from what acts actually did). There is no "play" variable: the frame is the current rewrite. She holds her rewrite and a model of his, and the two pull together, so she cannot hold a frame he does not. The total rewrite is capped per relationship. A mock insult is defused up to the cap; past it, every further increment lands as real hurt.

**Strongest form.** CG1: "the meaning of acts as state"; the moment teasing goes too far is where the cap runs out, proved and checked; sincerity read through her own body (a play face is marked because it departs from how she would make the face if she meant it); running jokes stored per person and restored by one word; CG1 adds the bittersweet callback after a loss, a frame held alone. CG4: a capacity-bounded, jointly held rewrite "useful outside affect".

**Objections and repairs.** CG1: a joke never wears out; feed the play appetite from how much an act newly rewrites, so repeats stale and callbacks recover. CG1: play during separation distress is left to data Seamless may lack; shrink the cap by bond deficit and recent hurt as an innate form. CG1: her laughter should be mostly temperament (Wood et al.: 56 % actor, 4 % partner). Seamless may hold little play. CG4: the cap's update rule writes "what counts as trust" by hand; fit it nightly by prediction.

**Principle findings (CG4).** The penalty that pulls her punches in Claude's drafts is a behaviour rule as written (the motor version is an allowed innate reflex); feed it to the likelihood as features instead. Her model of his rewrite reaches draft scoring, so the claim "the choice score contains no prediction of his response" is false as written. His echoed laughter feeds her stimulation need. The §7(a) row overclaims. Snippets "at most 3". CG1 checked the Principle 6 argument and found it holds.

**Failed checks.** None numerical; CG4 notes the tipping theorem is a lower bound ("at least"), not an equality.

**Closest earlier.** A4/B3/D3 (fast-weight learners), the v3 ethology sketch's play softmax, E5. The parts are known; a bounded meaning rewrite as a frame, with overflow as the moment play breaks, is new (CG1, CG4).

**Cost.** About 65M plus 22M frozen; 35–55 A100-hours, $120–200 per run; sweep $0.8–1.6k; at most 0.6 GB and 10 ms per step.

### Gx1, Braided Openness (E5 × E1)

**What it is.** E5's joint pair, where closeness is written by moving together, but closeness is now written only by **exchange**: he moved her *and* her lead moved him, matched within about 20 s. Who led is measured by the signed area between her motion and his (from E1), which is unchanged by re-timing and blind to exact copying. Being in step, being mirrored and one-way contagion write no closeness.

**Strongest form.** CG2: closeness that a mirroring partner, a recording or plain time together cannot write; E5's coupling direction becomes measured; an E5 weak spot (closeness written by its own echo) is removed. A finding for E1: its mirror heads carry no lead information over varied geometry (34 %, chance) while the signed area is right 94–100 %. CG2's gap fill: "he moved me; I have not answered" should raise her turn hazard.

**Objections and repairs.** CG2: the deciding test cannot see week-scale closeness inside 30-minute pairs (the week baseline moves about 0.3 % of its live change); state the assumption and test it on repeat pairs. CG2 (also CE1 on E5): a fight is pure exchange and would write closeness at full weight; weight by settling. CG2, CG3: applying the four blocks in a random order changes E5's law; compute attribution on a discarded copy. CG3, most serious: the area confuses lead with polarity, so a complementary answer (his brow lowers as hers rises) reads as his lead, and cross-channel signs are arbitrary; polarity-align or use a polarity-free statistic. CG3: slow conversational answers leave little area; use several lags.

**Principle findings.** Snippets "≤ 3", inherited from E5 (CG2, CG3). No intake breach (CG3).

**Failed checks.** CG3: the 94–100 % holds only noise-free and at short lags; at 15 % per-frame noise the sign stays right 95–98 % but credit above the noise floor is 0–5 %; at a 2-s lag the sign is at chance (0.52); an inverted answer flips the sign (−0.631 against +0.631). CG2: random block order moves the state by 2, 5, 11 and 26 % of the step. Confirmed: the exchange bound (3,903.75 ≤ 3,905.87).

**Closest earlier.** E5, E1, D2/B2. The signed-area lead matrix is known (cyclicity analysis); new is a relationship memory written only by matched two-way influence, not a new operation (CG2, CG3).

**Cost.** E5 plus about 3 %: $490–1,500 per run, programme $1.45–4.5k; 10–25 ms, 0.79 GB. CG2: $550–1,800 (up to $3.5k), programme $1.6–5k, 12–35 ms.

### Gx2, the Tuned Frame (E2 × E4; close second for CG3)

**What it is.** In E2 her body is a frame of members under held tension that moves no node and so is invisible at rest. That tension still changes every vibration frequency of the frame, as tightening a string raises its pitch. Gx2 makes the frame's own vibration modes E4's resonating strings. Held stress becomes **tuning pegs**: silent at rest, audible when anything strikes her. How much of his movement rings in her depends on how she holds herself; she can come into tune with him without moving a visible muscle.

**Strongest form.** CG2: "an exact physical reason for E4's tunings to exist inside E2's body"; a slow tunable register and a fast fixed one emerge from the frame; resonance no longer needs his held stress, which E2 could not read from a webcam. Guarded is tuned away, attuned is in tune, longing tunes toward him, grief is tuned to someone absent. CG2's gap fill: the tracked modes are exactly the preconditioner E2's solver was found to need. CG3: a state provably invisible in shape that decides which inputs resonate.

**Objections and repairs.** CG3, most serious: E2's frame is over-braced at its size (6,400 members against 6,123), so the tunable register may be empty; build the frame deliberately under-braced, with 64–128 mechanisms. CG2: the once-a-second mode refresh costs 5–30 GFLOP, not 1.2; factorise the keel once per refresh. CG2: exact silence needs a projection that does not converge in budget; retune in an explicit basis of self-stresses, which makes silence exact with no solve. Both: near-crossings of modes make the tracked basis jump; refresh on closing gaps, smooth selections.

**Principle findings.** The only design with exactly three snippets. Exact zero: tension the need moved while she sought keeps shaping what rings after satiation; CG3's repair (tag the need's share of held stress and release it at slack) is shape-silent, "no other design here can do that". If all four drafts reach max_tokens there is no draft; add a fixed fallback (CG2).

**Failed checks.** CG3: the single-mode pitch derivative errs by 65 % at near-degenerate modes (cluster sums 4.6 %); "in the same tick" excludes need-driven held stress already in place. CG2: retune projection 101–1,917 iterations against a 10⁻¹⁰ silence target. Confirmed: peg map ≥ 0, force-free self-stress (residual 2 × 10⁻¹⁹), in-plane slope 0.0165 against 0.016.

**Closest earlier.** E2 and C4, E4/D5/B5, P1. The tuning-peg fact is old in structural mechanics; its use for guardedness and attunement is new (CG2).

**Cost.** About 19.1M; $175–440 per run (planning $300–1,000), programme $1.1–3.4k; 12–35 ms per tick, about 0.4 GB. CG2: $400–1,500, programme $1.6–4.5k, 20–50 ms, the least M1 margin.

### Gx3, Secure Holding (Fn5 × Fx1)

**What it is.** The urge to reach for him is held mass on half-started acts, as in Fx1, steered by Fn5's learned model of how her acts get answered: the deficit charges the mass, expected success routes it, expected coldness brakes it (which shows as held stress), and security or futility decides when an unasked bid is let go. Each released bid is a logged lottery draw, so every bid is a small experiment on him. A bid held back writes nothing.

**Strongest form.** CG1: deactivation gets a body (stiffness, lowered response to him); "I wanted to tell you yesterday" exists as a withheld bid answered later at its old key; protest, despair and detachment are three exits of one ledger; the still face is handled. Its real finding: an insecure model **seals itself**, because a model that stops asking stops learning; escape time grows as 1/q (days to months), the known "hot stove" effect found inside attachment (CG1, CG4).

**Objections and repairs.** Both critics: the innate floor of one bid every 10 minutes in deficit is a behaviour rule; CG1 prefers a need-free spontaneous-release floor on all acts plus curiosity about stale estimates, CG4 prefers leakage of held bids by tremor under held stress, and asks first whether his unbidden approaches alone recover a sealed agent. Both: every round-F objection to Fn5 stands (an intermittent partner leaves a deficit of 0.19 while bidding 0.24 per minute; a bound on changeability is needed). CG1: no lowered threshold for seeing coldness; held stress may be motor preparation, not feeling. CG4: about twenty innate constants may design the attachment corners rather than let them emerge; test with them pinned.

**Principle findings (CG4, with CG1).** The bid floor (behaviour rule); overlap probes (placement rule, inherited); the exploration insurance reads his predicted state while sated, so exact zero fails at draft choice (inherited); a named "security" statistic feeds the core (inherited); an "urgency" switch described as a protesting temperament; snippets "at most 3".

**Failed checks.** "More warmth from him can only reduce her bidding" is false by its own check (0 bids per minute with a neglecting partner, 0.24 intermittent, 0.008 responsive); only the upper bound holds (CG4). It repeats Fn5's false ceiling statement (CF4: estimates cap near 0.88) (CG1, CG4).

**Closest earlier.** Fn5, Fx1, D4, B4. New: censoring by her own restraint as the mechanism that keeps insecure models, and withheld queries with delayed writes (CG1, CG4); parts elsewhere are "relocated" (CG4).

**Cost.** About 120M; $310–1,050 per run (≤ $1,600), programme $1.2–3.2k; 0.9–1.4 GB, 7–14 ms per 66-ms frame plus 150–250 ms per draft round; assumes a fused kernel not yet written (×3 without). The costliest of the round.

---

## 3. Findings shared across designs

- **Snippet count.** Every design except Gx2 lets the count vary ("up to 3" or "at most 3"), which leaks state; Gn4's residue snippets do so through the need. Repair: Gx2's rule, exactly three whenever three exist (CG2, CG3, CG4).
- **Rejection sensitivity** (people high in it "anxiously expect, readily perceive, and overreact" to rejection): wrong sign in Gn2 (repeated coldness immunises her); missing in Gn4 (fixed threshold); half right in Gx3 (anxious expectation yes, lowered threshold no) (CG1).
- **The still face** (a partner present, attending and unresponsive): Gx3 passes; Gn4 half (waiting, but hurt off by default); Gn2 and Gn5 fail (CG1).
- **Regions or turn phases?** Gn4's ledger is sequence position by construction; Gn2's "bursts" resemble speaking; Gx3 inherits Fx1's speaking-turn signature. All four of CG1's designs use the five-part protocol in name; the need-dependence part must carry it (CG1, CG4).
- **Exact zero lingers through carried state** in Gn1 (fast state), Gn3 (prior and payload), Gx2 (held stress the need moved); Gn2 states it falsely; each has a cheap repair (CG3).
- **Echoes counted by accident** where echo exclusion is learned or misordered: Gn2 at the juvenile start, Gn3's answer formula, Gn5's laughter into stimulation (CG3, CG4).
- **Slow state trained far below live size** (Gx1's week baseline about 0.3 % within a pair; Gn1's session scale longer than the data); **gates in relative units** should be absolute (CG2).
- **Answer horizons differ** (8 s, 32 s, inherited); the shared 30-s set binds from round H (CG2, CG3, CG4).
- **Meta's face code cannot run live;** Gn3 assumes it (CG2).
- **Check the central property before the main run:** Gx1's G-B0 and Gx2's GT0 are model-free and cheap; Gn1's and Gn3's need a fixed-metric or model-free version first (CG2).
- **Laughter is mostly the laugher's temperament** (56 % actor, 4 % partner); any design reading his laugh as warmth must read it against his own rate (CG1).

---

## 4. Grafts round G offers other lines

- **Gn2:** protective against sensitising memory set by whether a rupture was repaired (for Fx2, D4/Fx1, Gx3); composure as herd protection; a closed-form 30-s forecast as a training target without long backpropagation.
- **Gn3:** a hard, shared perception budget with exact zeros (capture, tiredness); its price as an effort signal for timing (CG2); codebook growth by splitting where life demanded finer reading.
- **Gn4:** calibrated absence surprisal (waiting on one scale per person) for the still-face gap in Gn2, Gn5 and round-F designs; residues, "answered in form, not in feeling"; CG4 proposes Gn4's slots as the carrier of Gn5's frames, so "this is play" has a sequential scope.
- **Gn5:** a capped, jointly held rewrite of meaning; markedness read as departure from her own expression manifold; the per-person bank of running jokes.
- **Gn1:** memory keyed by the shape of an interaction; a tempo-free phase lag for who leads (CG3).
- **Gx1:** the correction to E1 (the signed area, not the mirror heads, carries who led); exchange debts as timing inputs (CG2).
- **Gx2:** the tracked modes as E2's missing preconditioner (CG2); need-tagged held stress released at slack, a literal exact zero (CG3).
- **Gx3:** self-sealing of withheld queries and delayed writes at the original key; the release lottery as the instrument; a Principle 6 bound by conservation of mass.

---

## 5. The map after rounds A–G

Neutral; no choice implied. Each line with the next deeper step its critics name.

- **Recurring shape (Gn1).** Next: the loop test in a fixed metric on released features against surrogates, with velocity-key and angle baselines; loop-seeking start; session scale resized to the data; amplitude added; need block cleared at satiation.
- **Contagion and immunity (Gn2).** Next: fix the minor branch; fixed echo mask; bond state out of the context; sensitising immunity and fast-host refractoriness; Seamless checks for bimodal episode sizes and per-channel sensitisation.
- **Rate-limited reading (Gn3).** Next: quadratic-onset rate; a budget that binds over time (prior leak toward habits); mixed unlimited-budget training; the shared webcam reader; the model-free capture test first.
- **Sequence organisation (Gn4).** Next: residue priority from bond mass; a shuffled-partner baseline for answers; need slots out of the reading; the ledger-information check and the need-dependence test with bond mass removed.
- **Play (Gn5).** Next: appetite from what an act newly writes; cap shrunk by deficit and hurt; the punch-pulling term as likelihood features; his model out of the scoring head; the Seamless play check and the laugh-track test first.
- **The joint pair (F2 → B2 → D2 → E5 → Gx1).** Next: run G-B0 on released features (about $10); polarity-aligned, smoothed, multi-lag areas with a surrogate floor; a settling weight; attribution on a copy.
- **The held frame and resonance (C4 → E2; P7 → B5 → D5 → E4; joined in Gx2).** Next: form-find the frame with deliberate mechanisms and measure refresh cost there; retune in self-stress coordinates; cluster-wise derivatives; need-tagged held stress; GT0 on released features.
- **Held acts and attachment (F4 → B4 → D4 → Fx1; Fn5; joined in Gx3).** Next: adopt the round-F repairs to Fn5; replace the bid floor by tremor leakage or a spontaneous floor, after testing whether his approaches alone suffice; onset jitter for probes; Seamless checks G1 and G3 (G3 decides whether the cross is more than its core).
- **Braids (C3 → E1), watershed (C1 → E3), living learner (D3 → Fx2), chemistry (D1 → Fx3), Fn1–Fn4.** Not deepened in round G; their next steps stand as in reports 27 and 28.

---

## Errors or gaps in candidates.md's round-G section

Picks, close seconds, reviewers, the fatal column and most figures check out. To correct:
1. **Gx1:** "who-led accuracy collapses with noise or lag" is inexact. Under 15 % noise the sign stays right 95–98 %; what collapses is credit above the noise floor (0–5 %); under a 2-s lag the sign falls to chance. The row also omits CG3's main objection (lead confused with polarity) and CG2's finding that random block order changes E5's law.
2. **Gn4:** "answer share biased up 0.03–0.10" covers only overlapping slots; with well-separated slots the bias is 0.006–0.011. "Hurt from attending silence on by default" is CG1's repair; the design has it off by default.
3. **Gx3:** "→ spontaneous release floor on all acts" is CG1's repair; CG4 prefers leakage by tremor under held stress. Memory is 0.9–1.4 GB, not "~1.4 GB". Omits the false monotonicity sentence (CG4).
4. **Shared findings:** the snippet finding is also CG3's (who flags Gn1, Gn2, Gn3, Gx1). Omitted: rejection sensitivity and the still face (CG1), exact zero lingering through carried state (CG3), regions as turn phases (CG1, CG4), face code not live for Gn3 (CG2).
5. **Row omissions:** Gn2: CG1's still face and CG3's A8 inconsistency; Gn3: CG3's warmth of ½ at rest and the limited "≤ 4 ticks"; Gn5: CG1's play-under-distress cap.
