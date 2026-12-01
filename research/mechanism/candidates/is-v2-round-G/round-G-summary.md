# Round G summary: three new operations, two new lenses and three cross-breeds; none dropped

Written 2026-12-01 by a separate writer who designed and critiqued nothing in this competition, from round-G/00-brief.md, the designs Gn1–Gn5 and Gx1–Gx3, critic-CG1.md to critic-CG4.md, candidates.md's round-G section and problem-internal-state-v2.md. Figures are copied from those files. Every cost, timing and check is an **estimate or a scratch calculation**; nothing has been built or trained.

**Terms.** **Seamless:** the roughly 4,000 hours of two-person video every design trains on; its sessions are short, so anything slower than about an hour is set by living. **The bond:** her need for contact with him, relieved by **intake**; **exact zero:** a need's pull vanishes exactly when met; **rate identity:** long-run intake never exceeds what leaked. **Echo:** his response on the same channel within about 1.5 s; **answer:** any other response to a specific act of hers; **s_ans:** the share of answers counted as bond food (echoes never count). **Instrument, liveness:** her logged random variations, and the test built on them that he is answering her now. **K9:** Claude sees transcript, clock and three verbatim remembered moments ("snippets"); the core picks among Claude's drafts. **Behaviour rule:** a hand-written instruction about what she does (forbidden), unlike an innate form such as a reflex or body limit. **Principle 6:** nothing in her maximises his expressions. **M1:** your Mac, live in about 3 GB.

---

## 1. Status

**What round G was.** Run back to back with rounds E and F under your decision to keep going until 2026-12-01T18:00Z:
- **three new operations:** the shape of recurring paths, from topology (**Gn1**); contagion with immunity, from epidemiology (**Gn2**); lossy compression under a rate limit, from information theory (**Gn3**);
- **two new lenses:** how conversation is organised into opening and answering moves (**Gn4**); play and teasing (**Gn5**);
- **three cross-breeds:** **Gx1** (E5's joint pair × E1's record of who led), **Gx2** (E2's held frame × E4's resonance), **Gx3** (Fn5's attachment working model × Fx1's held acts).

**Reviews.** Four critics who designed nothing, two reviews per design: CG1 (affective science: Gn2, Gn4, Gn5, Gx3), CG2 (training and the Mac: Gn1, Gn3, Gx1, Gx2), CG3 (mathematics and principles: Gn1, Gn2, Gn3, Gx1, Gx2), CG4 (novelty and principles: Gn4, Gn5, Gx3). CG2–CG4 ran their own numerical checks. Nothing averaged.

**Fatal objections: none.** Nothing is dropped.

**Most original, one per critic:** **Gn5** (CG1, close second Gn2; CG4, close second Gn4); **Gn3** (CG2, close second Gn1); **Gn2** (CG3, close second Gx2). CG2 calls Gx2 its strongest cross; CG4 calls Gx3 the round's strongest cross on what it expresses.

**Does each cross beat its core parent?** Gx1 beats E5 "modestly and safely" (CG2; CG3 gives no verdict: "a cross that sharpens a mechanism, not a new operation"). Gx2 beats E2 (CG2; CG3 finds "a genuinely new coupling"). Gx3 beats Fn5 "on expressiveness; not yet on repair" (CG1) and "narrowly, conditional on those repairs" (CG4).

**Nothing is put to you for choice.** Every candidate from rounds A–G stays available; report 24 §7 (a)–(k) stay open.

---

## 2. The eight designs

### Gn1, the Persistent Dyad (topology; close second for CG2)

**What it is.** Persistent homology, a method from topology, finds the loops in the recent joint path of the pair: places where it went round something and came back, kept if they persist across scales. Each loop gives every moment a **phase**, and the operation reads "what came a quarter turn ahead of now", so continuation is by position on a cycle, not elapsed time. Pursue–withdraw, a laughing spiral, rumination and rupture become loop shapes; a memory of up to 8,192 loops is matched by shape.

**Strongest form.** CG2: the only design reading "the shape of recurrence": tempo-free continuation, orbit told from retrace, a loop that exists only between two people with a direction saying who chases whom, and (CG2's addition) a memory keyed by the shape of an interaction, so a new partner starting the same cycle recalls the old one.

**Objections, repairs, principles.** CG2: at initialisation a random metric hides real loops, so no gradient arrives; start from loop-likely directions and open the gate gradually. The session scale (60 min) is longer than a Seamless pair. CG3: a whispered and a shouted cycle read the same; a still face breaks the scale normaliser. Principles: snippets "up to 3" (CG2, CG3); the need drive lingers in the fast state after satiation; intake double-counts part of the echo (CG3).

**Failed checks.** CG3: a velocity-keyed attention head does separate orbit from retrace (+0.97 against −1.00); exact repeated points break the phase (winding 4.38, not 2). CG2: 1.9–2.9 ms per window (4.4 with what the phase needs), not 0.3–1 ms; at noise 0.10 a random metric shows life 0.18 against a no-loop floor of 0.13 (aligned 1.60). Confirmed: winding, re-timing, the joint-only loop, the rate identity (0.0209 against 0.0210).

**Closest earlier.** E1/C3 braids. The phase is a known circular coordinate; using it as an attention key is new (CG2, CG3).

**Cost.** About 55M; $90–330 per run; 10–20 ms, 0.6–0.9 GB. CG2: $120–400, programme $1.2–3k, 10–25 ms.

### Gn2, OUTBREAK (epidemiology; most original for CG3, close second for CG1)

**What it is.** Her body is a population of sub-bodies (face sites, voice, timing, slow reservoirs) linked by contacts. A spark fizzles or takes off; the operation computes in closed form the take-off chance, how far it spreads through still-susceptible hosts, and a sharp switch when the network crosses its spreading threshold. Responding uses up susceptibility, leaving specific immunity that cross-protects and wanes over days. Needs are hosts with susceptible, being-satisfied and sated parts.

**Strongest form.** CG1: "the memory it leaves is the immunity that the outbreak itself used up". Habituation, generalisation and recovery from conservation (same content at once 0.002 of the first attack, related 0.284, unrelated 0.852, same after 14 days 0.801); laughs that erupt or not; a straight face as herd immunity; mood as an endemic strain; CG1 adds grief in waves set off by reminders.

**Objections, repairs, principles.** CG1, most serious: content can only habituate, so the tenth rebuff hurts less than the first, the wrong sign for rejection sensitivity; split long-lived immunity into protective (cleared by his repair) and sensitising (burned out alone). Days-long immunity would mute her face after one laugh; fast hosts should recover in minutes. A still, attending partner does nothing to her. Principles (CG3): exact zero is contradicted, since bond state enters every contact and the sated bond lowers threat transmission (restate as "the pull is zero", list buffering separately); echoes count while the learned kernel is untrained (use a fixed mask); snippets "at most 3", naturally two.

**Failed checks (CG3).** The minor-branch formula omits thinning: as written 0.0010/0.0014, simulated 0.00111/0.00118, corrected 0.0011/0.0012 (explaining the design's 0.0019/0.0011 against 0.0012/0.0008). A bound of 0.050 is inconsistent with 1.7-day waning (should be 0.066). 0.007/0.845/0.018 cannot be checked; the direction reproduces. Confirmed: take-off probability (0.206 against 0.213), the rate identity.

**Closest earlier.** P4 (clonal selection). Below threshold it is known graph diffusion; saturation, depletion and calibrated take-off are new, "useful on its own" (CG1, CG3).

**Cost.** About 15–20M plus 22M frozen; $45–110 per run with a fused kernel (3–5× without), programme $0.8–1.6k; 4–9 ms, under 0.4 GB.

### Gn3, the Narrow Reader (rate–distortion; most original for CG2)

**What it is.** Her body is a codebook of her own postures, voice gestures and meanings. Each tick she reads everything by encoding it in her own code under a hard information budget drawn from a reservoir that tires. Channels whose news falls below a common "water level" get exactly zero and are not seen; a sudden change in one channel silences others; a held face is read coarse, then exactly. Needs change where misreading costs her; the codebook grows by splitting where life demanded finer reading.

**Strongest form.** CG2: "the first design in which seeing costs something". Tired, she reads his smile with the eye crinkle exactly unread and codes it as her own non-Duchenne smile; rested, as Duchenne: what she feels from the same face depends on her reserve, by a threshold crossing. CG2 adds the budget's price as an effort signal for timing.

**Objections, repairs, principles.** CG2: the gradient becomes infinite where a channel crosses the water (repair: a quadratic onset); channels below the water never learn; training is sequential; it assumes a face code not available live. CG3, deepest: the per-tick budget does not limit information over time, so an exhausted reservoir reads a held input finely within about 13 s; let the prior leak toward her habits. Principles (CG3): snippets "≤ 3" (also CG2); need-time content persists for minutes after satiation; echo mass can count as answers; warmth reads ½ at his rest if the squashing is logistic.

**Failed checks.** CG3: four ticks "spent" 1.97 nats but gained 3.47; the price of a nat falls under load (2.40 → 0.33). CG2: the gradient grows as r^(−1/2), 4.1 to 1,200 as the rate falls from 10⁻¹ to 10⁻⁶. Confirmed: capture, refinement by tick 4, the codebook split.

**Closest earlier.** P8 and D3 (water-filling for nightly plasticity), A1. New: channels competing for one budget with exact zeros and a reported price (CG2); "modest, but clean" (CG3).

**Cost.** About 6M; $30–75 per run (≤ $750 at ×10), programme $0.42–2.4k; 2–6 ms, under 0.25 GB. CG2: $80–300, programme $0.6–2.5k, widest M1 margin.

### Gn4, the Relevance Ledger (conversation analysis; close second for CG4)

**What it is.** Every unit of behaviour opens a "slot": what would fit next, whose move it is, how long it has waited. The next unit is predicted only through open slots, so they must learn what is owed; answers close slots by how well they explain them. Preferred and dispreferred answers are never named: they are the fast and slow regions of a learned map of answer delays. Her inner life in conversation is what she has open with him.

**Strongest form.** CG1: being kept waiting as a calibrated feeling shown in her body; "answered in form, not in feeling" as a slot closed in sequence with its bond part still open (a "residue"); a late "sure" read as reluctant through her own timing; repair of yesterday's rebuff learned, not ruled; grief as slots no one can close. CG4: the cleanest design of the round on behaviour rules.

**Objections, repairs, principles.** CG4, most important: as written residues have zero priority, so nothing can repair them; give them priority from bond mass. The share of his units credited as answers is biased upward and grows with her own bids; subtract a shuffled-partner baseline. CG1, central risk: regions may be sequence positions; test at fixed ledger shape and with "same position, different history". CG1: no history lowers her threshold for coldness; hurt from an attending silence is off by default (turn on). Principles (CG4): snippets "at most 3", and residue snippets appear only in deficit, so the count carries the need; need slots may bend the reading of answers. The bounded flattery route under deficit is allowed and stated (CG1, CG4).

**Failed checks (CG4).** Mean credited answer share for non-answers 0.006–0.011 (separated slots), 0.029 and 0.10 (overlapping), against a pass mark of 0.05. A stated bound of 3.73 should be 2.73.

**Closest earlier.** D4/B4 (a ledger with a written repair rule), C7, Fn5; as an operation, "consumable relevance", close to branching-process and coverage models (CG4).

**Cost.** About 43M plus 22M frozen; $45–130 per run; 4–9 ms, 0.25–0.6 GB.

### Gn5, Play (most original for CG1 and CG4)

**What it is.** Every act is read twice: what such an act does in general, and what it does here between them (the general reading plus a fast rewrite learned from what acts actually did). There is no "play" variable; the frame is the current rewrite. She holds her rewrite and a model of his, pulled together, so she cannot hold a frame he does not. The total rewrite is capped per relationship: a mock insult is defused up to the cap, and past it every increment lands as hurt.

**Strongest form.** CG1: "the meaning of acts as state"; where teasing goes too far is where the cap runs out (proved and checked); sincerity read through her own body (a play face departs from how she would make it if she meant it); running jokes restored by one word; the bittersweet callback after a loss. CG4: an operation "useful outside affect".

**Objections, repairs, principles.** CG1: a joke never wears out; feed the play appetite from how much an act newly rewrites. Play under separation distress is left to data Seamless may lack; shrink the cap by deficit and hurt. Her laughter should be mostly temperament (56 % actor, 4 % partner, Wood et al.). Seamless may hold little play. CG4: the cap's update writes trust by hand; fit it by prediction. Principles (CG4): the punch-pulling penalty on Claude's drafts is a behaviour rule (its motor form is an allowed reflex); her model of his rewrite reaches draft scoring; his echoed laughter feeds her stimulation need; snippets "at most 3". CG1 found the Principle 6 argument holds.

**Failed checks.** None numerical; the tipping theorem is a lower bound, not an equality (CG4).

**Closest earlier.** A4/B3/D3 fast-weight learners, the v3 ethology play softmax, E5. A bounded meaning rewrite as a frame is new (CG1, CG4).

**Cost.** About 65M plus 22M frozen; $120–200 per run; at most 0.6 GB and 10 ms per step.

### Gx1, Braided Openness (E5 × E1)

**What it is.** E5's joint pair, but closeness is written only by **exchange**: he moved her and her lead moved him, matched within about 20 s. Who led is the signed area between their motions (from E1). Being in step, being mirrored and one-way contagion write no closeness.

**Strongest form.** CG2: closeness that a mirroring partner, a recording or time alone cannot write; E5's coupling direction is measured; E5's closeness-by-own-echo is removed. A finding for E1: its mirror heads carry no lead information (34 %, chance) while the signed area is right 94–100 %.

**Objections, repairs, principles.** CG2: the deciding test cannot see week-scale closeness inside 30-minute pairs (the week baseline moves about 0.3 %); a fight is pure exchange and would write closeness (weight by settling); random block order changes E5's law (attribute on a discarded copy). CG3, most serious: the area confuses lead with polarity, so a complementary answer reads as his lead; polarity-align, and use several lags for slow answers. Snippets "≤ 3", inherited (CG2, CG3).

**Failed checks.** CG3: at 15 % noise the sign stays right 95–98 % but credit above the floor is 0–5 %; at a 2-s lag the sign is at chance (0.52); an inverted answer flips it. CG2: random order moves the state 2–26 % of a step. Confirmed: the exchange bound.

**Closest earlier.** E5, E1, D2. A known lead statistic; new is a relationship memory written only by matched two-way influence (CG2, CG3).

**Cost.** $490–1,500 per run, programme $1.45–4.5k; 10–25 ms, 0.79 GB. CG2: $550–1,800 (up to $3.5k), 12–35 ms.

### Gx2, the Tuned Frame (E2 × E4; close second for CG3)

**What it is.** E2's held tension moves no node and is invisible at rest, but it changes every vibration frequency of the frame, as tightening a string raises its pitch. Gx2 makes the frame's own vibration modes E4's resonating strings: held stress becomes **tuning pegs**, silent at rest, audible when struck. How much of his movement rings in her depends on how she holds herself; she can come into tune with him without moving a visible muscle.

**Strongest form.** CG2: "an exact physical reason for E4's tunings to exist inside E2's body"; tunable and fixed registers emerge; resonance no longer needs his held stress, which E2 could not read from a webcam; guarded is tuned away, longing tunes toward him. CG2 adds that the tracked modes are the preconditioner E2's solver needs.

**Objections, repairs, principles.** CG3, most serious: E2's frame is over-braced at its size (6,400 members against 6,123), so the tunable register may be empty; build it under-braced with 64–128 mechanisms. CG2: the mode refresh costs 5–30 GFLOP, not 1.2 (factorise once per refresh); exact silence needs a projection that does not converge in budget (retune in an explicit self-stress basis); near-crossings make the basis jump. The only design with exactly three snippets. Exact zero: tension the need moved lingers after satiation; CG3's repair, releasing the need-tagged share at slack, is shape-silent.

**Failed checks.** CG3: the single-mode pitch derivative errs 65 % at near-degenerate modes (cluster sums 4.6 %). CG2: retune projection needs 101–1,917 iterations against a 10⁻¹⁰ target. Confirmed: peg map, force-free self-stress, in-plane slope (0.0165 against 0.016).

**Closest earlier.** E2/C4, E4/D5/B5, P1. The tuning-peg fact is old in mechanics; its use for attunement is new (CG2, CG3).

**Cost.** About 19.1M; $175–440 per run (planning $300–1,000), programme $1.1–3.4k; 12–35 ms, about 0.4 GB. CG2: $400–1,500, 20–50 ms, least M1 margin.

### Gx3, Secure Holding (Fn5 × Fx1)

**What it is.** The urge to reach for him is held mass on half-started acts (Fx1), steered by Fn5's learned model of how her acts get answered: the deficit charges it, expected success routes it, expected coldness brakes it (shown as held stress), and security or futility decides when an unasked bid is let go. Each released bid is a logged lottery draw, an experiment on him; a bid held back writes nothing.

**Strongest form.** CG1: deactivation gets a body; "I wanted to tell you yesterday" is a withheld bid answered later at its old key; protest, despair and detachment are exits of one ledger; the still face is handled. Its finding: an insecure model **seals itself**, because a model that stops asking stops learning (escape time grows as 1/q), the "hot stove" effect found inside attachment (CG1, CG4).

**Objections, repairs, principles.** Both: the floor of one bid per 10 minutes in deficit is a behaviour rule; CG1 prefers a need-free spontaneous release on all acts, CG4 leakage by tremor under held stress, after testing whether his unbidden approaches alone suffice. Both: the round-F objections to Fn5 stand (an intermittent partner leaves deficit 0.19 at 0.24 bids per minute). CG1: no lowered threshold for coldness. CG4: about twenty innate constants may design the attachment corners; test with them pinned. Further principle findings (CG4, CG1): inherited overlap probes and insurance reading his predicted state while sated (exact zero fails at draft choice); a style-like "urgency" switch; snippets "at most 3".

**Failed checks.** "More warmth can only reduce her bidding" is false by its own check (0, 0.24, 0.008 bids per minute for neglecting, intermittent, responsive) (CG4). It repeats Fn5's false ceiling statement (CG1, CG4).

**Closest earlier.** Fn5, Fx1, D4. New: censoring by her own restraint, withheld queries with delayed writes (CG1, CG4).

**Cost.** About 120M; $310–1,050 per run (≤ $1,600), programme $1.2–3.2k; 0.9–1.4 GB, 7–14 ms per frame plus 150–250 ms per draft round; ×3 without a fused kernel not yet written.

---

## 3. Findings shared across designs

- **Snippet count:** all but Gx2 let it vary, which leaks state; adopt Gx2's "exactly three whenever three exist" (CG2, CG3, CG4).
- **Rejection sensitivity:** wrong sign in Gn2, missing in Gn4, half right in Gx3 (CG1).
- **The still face** (present, attending, unresponsive): Gx3 passes, Gn4 half, Gn2 and Gn5 fail (CG1).
- **Regions or turn phases?** Most exposed in Gn4, also Gn2 and Gx3; the need-dependence test must carry it (CG1, CG4).
- **Exact zero lingers through carried state** in Gn1, Gn3, Gx2, and is stated falsely in Gn2 (CG3).
- **Echoes counted by accident** in Gn2, Gn3 and Gn5 (CG3, CG4).
- **Slow state trained far below live size; relative-unit gates** (CG2). **Answer horizons differ** until round H's shared 30-s set (CG2, CG3, CG4).
- **Check the central property before the main run;** Gx1's and Gx2's gates are model-free (CG2).
- **Laughter is mostly the laugher's temperament** (CG1).

---

## 4. Grafts round G offers other lines

- **Gn2:** protective against sensitising memory set by whether a rupture was repaired; composure as herd protection; a 30-s forecast as a training target.
- **Gn3:** a shared perception budget with exact zeros; its price as an effort signal; codebook growth by splitting.
- **Gn4:** calibrated waiting for the still-face gaps elsewhere; residues; CG4 proposes Gn4's slots as the carrier of Gn5's frames, giving play a sequential scope.
- **Gn5:** a capped, jointly held rewrite of meaning; markedness read against her own expressions; per-person running jokes.
- **Gn1:** memory keyed by the shape of an interaction; a tempo-free phase lag for who leads (CG3).
- **Gx1:** the correction to E1 (the signed area carries lead); exchange debts as timing inputs.
- **Gx2:** tracked modes as E2's preconditioner; need-tagged held stress released at slack, a literal exact zero.
- **Gx3:** self-sealing and delayed writes; the release lottery as instrument; a Principle 6 bound by conservation of mass.

---

## 5. The map after rounds A–G

Neutral; no choice implied. Each line with the next step its critics name.

- **Recurring shape (Gn1):** the loop test in a fixed metric on released features against surrogates and simpler baselines; loop-seeking start; session scale resized; amplitude added.
- **Contagion and immunity (Gn2):** fix the minor branch; fixed echo mask; sensitising immunity; Seamless checks for all-or-none episodes and per-channel sensitisation.
- **Rate-limited reading (Gn3):** quadratic onset; a budget that binds over time; the shared webcam reader; the model-free capture test first.
- **Sequence organisation (Gn4):** residue priority; a shuffled-partner baseline; the ledger-information check and need-dependence test with bond mass removed.
- **Play (Gn5):** appetite from new writes; cap shrunk by deficit and hurt; punch-pulling as likelihood features; the Seamless play check and laugh-track test first.
- **The joint pair (F2 → B2 → D2 → E5 → Gx1):** G-B0 on released features (about $10); polarity-aligned, multi-lag areas; a settling weight.
- **Held frame and resonance (C4 → E2; P7 → B5 → D5 → E4; joined in Gx2):** form-find a frame with mechanisms and measure there; retune in self-stress coordinates; need-tagged held stress.
- **Held acts and attachment (F4 → B4 → D4 → Fx1; Fn5; joined in Gx3):** the round-F repairs to Fn5; replace the bid floor; Seamless checks G1 and G3 (G3 decides whether the cross is more than its core).
- **Braids (C3 → E1), watershed (C1 → E3), living learner (D3 → Fx2), chemistry (D1 → Fx3), Fn1–Fn4:** not deepened here; next steps stand as in reports 27 and 28.

---

## Errors or gaps in candidates.md's round-G section

Picks, close seconds, reviewers, the fatal column and most figures check out. To correct:
1. **Gx1:** "who-led accuracy collapses with noise or lag" is inexact: under 15 % noise the sign stays right 95–98 % and what collapses is credit above the noise floor (0–5 %); under a 2-s lag the sign falls to chance. Omits CG3's polarity objection and CG2's block-order finding.
2. **Gn4:** "biased up 0.03–0.10" covers only overlapping slots (separated: 0.006–0.011). "Hurt from attending silence on by default" is CG1's repair; the design has it off.
3. **Gx3:** "→ spontaneous release floor on all acts" is CG1's repair; CG4 prefers tremor leakage. Memory is 0.9–1.4 GB. Omits the false monotonicity sentence (CG4).
4. **Shared findings:** the snippet finding is also CG3's (Gn1, Gn2, Gn3, Gx1). Omitted: rejection sensitivity and the still face (CG1), exact zero through carried state (CG3), regions as turn phases (CG1, CG4), Gn3's face code not live (CG2).
5. **Row omissions:** Gn2: the still face (CG1), the A8 inconsistency (CG3); Gn3: warmth ½ at rest and the limited "≤ 4 ticks" (CG3); Gn5: the cap shrunk under distress (CG1).
