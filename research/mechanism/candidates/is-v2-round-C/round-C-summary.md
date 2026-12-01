# IS-v2 round C: summary for the operator

Written 2026-12-01 by a separate writer who designed and critiqued nothing in this competition, from the round-C brief, designs and critiques. Figures are copied from those files. All costs, sizes and timings are **estimates**; nothing has been built or measured.

## 1. Status

**What round C was.** Your decision on report 24 asked for more exploration. Eleven designers worked without seeing each other:
- **five new basic operations** from fields not used before: C1 geomorphology, C2 optics (holograms), C3 braid theory, C4 structural mechanics (prestressed frames), C5 fault mechanics (earthquakes);
- **two new lenses:** C6, a mental map of the relationship; C7, event segmentation and narrative;
- **four cross-breeds** of round-A candidates that were not shortlisted: C8 (A7 × F7 × A3), C9 (A5 × P4 × F8/P5), C10 (A8 × F3 × A1), C11 (P6 × P8 × F1).

**Reviews.** Five critics who designed nothing in this round: CC1 (affective science), CC2 (machine learning, training, the Mac), CC3 (novelty and the principles), CC4 (the mathematics of the operations), CC5 (what a design cannot express: development, clinical and individual differences, long relationships). Each design had two reviews under your sixth decision (strongest form first, objections with repairs, novelty, cost last); nothing was averaged.

**Fatal objections: none.** Every critic found a repair that keeps each core. Nothing is dropped.

**Most original, one pick per critic:**
- **C1, the Watershed:** CC1 (its close second: C6);
- **C3, the Braided Dyad:** CC3 and CC4 (close seconds: C5 for CC3, C1 for CC4);
- **C4, the Held Frame:** CC2 and CC5 (close seconds: C2 for CC2, C10 for CC5; CC5 also gives C7 an honourable mention).

**Nothing is put to you for choice.** Under your decision on report 24, no choice is pending until you say otherwise. Every candidate from rounds A, B and C stays available, and report 24 §7 (a)–(k) stay open. Round D (deeper B1–B5) may take the grafts in section 4.

**Terms.**
- **Seamless:** about 4,000 hours of recorded two-person conversations; every design trains on it.
- **The bond:** the agent's innate need for contact. **Intake** relieves it; the **deficit** is what it lacks; the **pull** is the push a need puts on attention and behaviour. **Exact zero:** the required property that the pull vanishes exactly when the need is met.
- **The converged repairs:** the bond is fed only by his warmth read through her own body, bounded, only while he is present, read before the need can bend the reading, her own voice masked, against a per-person baseline lasting weeks.
- **K9:** Claude gets the transcript, the clock and at most three verbatim lived snippets, never numbers or words about the state; the core picks among a few Claude drafts by how likely it would be to say each. **Principle 6:** nothing may work to maximise his expressions.
- **The instrument:** small random variations in her own timing and expression from a logged seed, used to measure what she causes in him.
- **Imitator codes:** the face codes shipped with Seamless; their encoder is not released, so they cannot read the operator live.
- **Report 24 §7:** your open questions. Recurring here: (a) whether warmth she provoked counts; (e) whether rejection may ever raise how much bond she can take in; (g) whether a pair that answers smiles with non-smiles can still feed the bond. Designs must leave them as **switches**.
- **Fused kernel:** custom GPU code several cost figures assume; none exists yet.

## 2. The eleven designs

**C1, the Watershed (geomorphology; most original for CC1).** The state is a landscape of about 16,000 cells. Everything that reaches her (his signals read through her body, recalled moments, need inflow) falls as rain, runs downhill along routes the terrain sets, and carves the ground where enough water gathers. Slow water lays down dated sediment; a later strong flood cuts down and puts old layers back into the water. Needs are lakes: a deficit lowers the lake and exposes valleys carved by what preceded relief; at zero deficit nothing is exposed. **Strongest form** (CC1, CC4): memory written as routes by the state's own traffic; only a big present reaches old material; each region's inertia is set by how deep its channel is, which living changes; brooding is concentration rising in a closed basin; exact bookkeeping of how much water is his, hers or recalled. **Main objections.** CC4: soft routing has cycles, so the 5 % loss per step needed for convergence limits reach to tens of cells, not hundreds (repair: downhill-only routing that fades continuously at divides, exact and cheaper); fast and settled forms differ by up to 52 % and pits leak (bookkeeping repair); routing ignores content (repairs from the field make recall content-addressed). CC1: dilution undoes earlier feeling whatever its sign, against the cited evidence (repair: a learned opponent map); lakes are not about a person. **Closest:** A2, F5/B3, P1; C1 adds a landscape written by living. **Cost:** about 35M trainable plus 22M frozen; about 0.2 GB, 5–10 ms per tick; $360–840 per run, 3–5× without a fused kernel; programme $1.0–2.1k.

**C2, the Conjugate Hologram (optics; close second for CC2).** The state is a light field in a laser-like ring cavity. Memory is written as interference patterns in stacked media (fast, fixed with a conserved budget, one per partner) and read by diffraction. Her body is a stack of phase screens; his expression is sent back through it, and where it focuses is where she would have had to be to make it. Needs are pumps below a threshold. **Strongest form** (CC2, CC4): the window over which events are bound is set by her own regularity (calm binds what he said a minute ago to now; agitated binds only near-simultaneous events), which no other design has; a focus-quality number, "how much of you my body can make"; recall costs the store, giving a closed-form forgetting law. **Main objections.** CC4: inversion "with no inverse weights" holds only for the linear part (repair: Gerchberg–Saxton iterations through her body); the claimed "beat" does not follow (repair: cross-line detectors). CC2: the interference memory may record nothing while the loss looks fine (repair: phase-consistency loss and a stop rule against a scrambled control); about 32 strong traces in the live medium (repair: one medium per month or person). **Closest:** B5; A8 for memory. **Cost:** about 6M plus 22M frozen; 0.3–0.5 GB, 6–15 ms; about $200 per run, programme $1.4–3.9k, extraction $300–600. CC2's revision: $300–700 per run at 64×64, $60–150 at 32×32, and 10–40 ms on the Mac at 64×64, so start at 32×32.

**C3, the Braided Dyad (braid theory; most original for CC3 and CC4).** Her 12 body channels and his 12, read through her body, are strands that braid over time. Content moves between strands only as far as they have wound around each other: unchanged by any re-timing or wobble that leaves who-passed-whom intact, yet order-sensitive ("he led the laugh, then I led the gaze" differs from the reverse even when every pairwise count nets to zero). A need is a puncture whose mass is its deficit; a massless strand is exactly invisible, so a sated need vanishes. The bond amount is conserved; where it sits reflects how the two were entwined. **Strongest form** (CC3, CC4): a relationship record that jitter cannot write and small later motion cannot undo, with a falsifiable test on human pairs; CC4 finds it the only operation of the round whose defining property survives reduction to known operations. **Main objections.** CC3: content a need moved into slow memory stays for days after satiation (repair: a separate slice per need, read only while charged); being in step without crossing leaves no trace (repair: a symmetric closeness channel). CC4: exact invariance holds only at zero softness, the design runs at 0.02 (repair: exact crossing detection at inference); transport can magnify content about 100× (repair: renormalise or clip); a hand-written crossing detector computes the same thing, so the novelty is an exact invariance, not a new capability. **Closest:** P1 (curved transport; C3's is flat, over time). **Cost:** about 34M; under 0.5 GB, 4–10 ms; $150–260 per run ($450–780 with a naive kernel); programme $450–700, up to about $1.3k.

**C4, the Held Frame (structural mechanics; most original for CC2 and CC5).** The state is a prestressed frame of 1,024 nodes and 6,400 cables and struts, brought to equilibrium each tick. Besides where the nodes go, it returns the **held stress**: tension that puts no force on any node, invisible at rest, yet setting how stiffly and how far she answers the next push. A copy of the frame reads him; coupling cables carry the relationship. Needs are tendons that go slack when met: exactly zero force and stiffness. **Strongest form** (CC2, CC5): "fine on the surface, brittle underneath" as a theorem about the state; every inner drive split exactly into shown and held; his held tension read from how he moves, not his shape; a deficit re-stiffening the whole frame. CC5 adds development as stiffness passing from his cables to her own. **Main objections.** CC2: the face readout reads member tensions, defeating the silent state (repair: read only shape and velocity); coupling cables let her need-tensed frame bias the reading of him (repair: an uncoupled shadow copy for intake). CC5: one bond number, so a friend's warmth ends missing him (repair: a tendon bundle per attached person); no clock (repair: clock loads, so waiting is held stress building on schedule). **Closest:** P1 (its cable-only special case); B4/F4 (held acts). **Cost:** about 18M; under 0.5 GB, 5–15 ms; $130–520 per run, programme $500–1,800. CC2's revision: $300–1,000 per run, programme $1–2.5k; the cheapest to run on the Mac.

**C5, the Fault Body (fault mechanics; close second for CC3).** A sheet of 4,096 frictional patches is loaded by the input. Strength heals with the logarithm of stillness and weakens with slip; a slipping patch moves its neighbours' stress up or down, setting off cascades or quiet "shadows". Needs act like water pressure in a fault: they never push, only weaken patches in a footprint that spreads with how long the lack has lasted. **Strongest form** (CC3, CC4): holding and release as one law across six decades of time ("the laugh held all meeting" and "the reunion after weeks" are one mechanism); the same remark does nothing early in a cycle and sets her off late ("the last straw"); re-entry decays like aftershocks over a time that shortens when she is driven harder; depth and duration of deprivation told apart. **Main objections.** CC4: the claimed cascade bound is false; a simulation gave mean 11.5 against the claimed 10, maximum 580 events (repair: bound by stored stress). Both: intake reads an inversion dominated by her forecast of him, so expected warmth can feed the bond (repair: intake from observed signals only); her effect on him is judged from timing alone (repair: the instrument). CC3: the losses may not reward stick-and-slip (repair: event-time losses and an early test). **Closest:** F4/B4; F5, F6 as cousins. **Cost:** about 41M plus 22M frozen; ≤ 0.6 GB, 8–12 ms; $25–80 per run with a fused kernel (which does not exist, CC3), $250–800 without; programme $450–1,000 fused, $1,400–4,000 unfused.

**C6, the Social Map (lens; close second for CC1).** The relationship is a place. Both people's moves, read through her body, are tracked on a learned grid map at six clocks from 100 ms to a night: where she is, where he is, and where he is relative to her. Memory is bound to places. **Occupancy attention** computes in closed form where the pair is expected to spend time, seconds to weeks ahead, and weights recall by it. Each need's satiety is a field over the map. **Strongest form** (CC1, CC3): feelings with an "about" in relational space; anticipation and longing as the forecast flowing toward or away from where warmth has come; **local satiation**, "sated of play, still hungry for being understood", unique to C6; being in step as his relative position standing still; "he is not who I thought" as a remap. **Main objections.** Both: exact zero needs every stored place sated, which almost never happens (repairs: CC3, the overall level decides whether she is hungry and the local field for what; CC1, count only places the forecast reaches); needs are switched on only at deployment, into a network that never saw them (repair: run them in training). CC3: drafts are scored by where his warmth is expected, the strongest instrumental route here (repair: let the need shift her position instead; a switch). CC3: the novelty is in the account of affect more than the operation. **Closest:** the dropped dyadic-map-memory; A8 with F3; B2 in spirit. **Cost:** about 70M training, 96M live; about 0.6 GB, 8–15 ms; $100–140 per run, programme $0.7–1.1k.

**C7, the Holding Story (lens; CC5 honourable mention).** The state is six nested event models held open at once, from a glance to the story of the relationship. Each predicts, bends to keep fitting, strains, and breaks when another event explains the present better; an unexpected break propagates upward. Interrupted events wait on a stack. Needs exist only as events bound to a partner; a closed need-event does not exist (exact zero). At night the day is re-segmented with hindsight. **Strongest form** (CC1, CC5): intensity as how far up a break travels; mood as events beginning already bent; unfinished business as an object ("where were we" is exact); missing *him*, not loneliness; meaning that changes after the fact; the richest carriers here for rupture, repair, chapters and alexithymia. **Main objections.** CC1: one intake channel reads her need-tilted segmentation, a route for imagined satiety (repair: an untilted shadow filter); warmth read by fixed templates (repair: invert her own predictor). CC5: the top levels have no training data (repair: time-stretched session chains); per-person counts never decay, so relationships ossify; one reservoir, so anyone's warmth ends grief; no clock. Both: her effect on him is guessed, not measured. Event-cognition sources are all from memory. **Closest:** B4; A8. **Cost:** about 62M; ≤ 1.5 GB after months, 5–12 ms; $200–290 per run, up to $2–3k unfused.

**C8, the Coupled Fix (A7 × F7 × A3).** Faces stop being inputs. Each person is a hidden drive feeding A7's coupled two-body system; faces, voices and gaze are what it emits. His face over a short window is then linear in his drive, through her own body's response, with her own echo as an offset, so reading him is an exact constrained solve (F7). A3's teacher trains the hidden directions toward the partner's own first-person solve using his next 300 ms of movement, planned words and what he did next. **Strongest form** (CC2, CC3): "did he smile at me or with me?" as geometry: where her echo and his drive overlap, certainty falls and only warmth beyond it feeds the bond; privacy as a measured residual; the only design whose training and live face readers are the same, frozen instrument; the cleanest Principle 6 posture. **Beats A7** per both critics. **Main objections.** CC3: the echo runs through the live coupling, which entrains on rapport, so the more in step they are, the less his warmth feeds her (repair: a fixed coupling for intake, plus a planted-rapport test); her relief directions drift toward his habits (repair: freeze them). CC2: gradients through eigendecompositions blow up (repair: a Cholesky-based solve). Both: its (e) text says no setting raises the cap, but "leak" does. **Closest:** A7, F7; B2. **Cost:** about 72M; under 1.2 GB, 8–15 ms; $400–780 per run, programme $3.3–5k, extraction $400–900. CC2's revision: $700–1,500 per run, programme $4–8k; reduced first run $150–400.

**C9, Modulated Selection (A5 × P4 × F8/P5).** Twelve learned global "chemicals" set the selection pressures on about 10,000 competing "ways of being" (species) plus a dormant seed bank of about 20,000. Species are born where something stays unexplained, sleep when their food is gone, wake when it returns. The fast population always has one stable equilibrium; lasting moods live in a 72-number slow loop. **Strongest form** (CC1, CC5): a mood with a "how" (climate) and an "about" (dominant species); reading him as "which climate would my repertoire need to grow into what he does", the most literal reading through her own body; warmth defined as what accompanies her own relief; missing him as rebound plus his guild asleep in her seed bank, and his return as germination, a testable reunion prediction. **Main objections.** CC1: intake is a fraction, so a faint smile can feed like a laugh (repair: scale by amount against his baseline); living drifts the niches that read his warmth (repair: frozen niches for intake). CC5, the most serious from that angle: a nightly check shrinks any mood lasting beyond a day without supply, ruling out depression-like states and grief (repair: allow memory-supplied persistence; make the ceiling a switch); anyone's warmth ends grief (repair: a per-person licence). **Closest:** A5, P5/F8; B1. **Cost:** about 45M; 0.6–1.2 GB, 8–20 ms fused; about $145 per run fused, about $430 unfused; extraction $250–600; programme $1.0–1.9k.

**C10, the Recollective Horizon (A8 × F3 × A1; close second for CC5).** The present is where recall over her lived moments settles (A8). Each remembered moment carries a ribbon at nine decades of time: what preceded it and, filled in by living past it, **what actually followed**. So expectation over hours and days is recalled, not predicted; a remembered minute can be slid along the time axis to stand for an hour or a day until days are lived. A1's world model of the pair supplies the fast future. Belief and motive are two separate settles; their difference, the wanting, is exactly zero when sated. **Strongest form** (CC4, CC5): clock-keyed anticipation ("he usually calls at six"), lateness and dread, each traceable to the past moments behind it; perception needs cannot bend; person-specific setpoints, so missing *him* differs from loneliness; fights whose futures held repair teach later fights to expect repair. **Main objections.** Both: exact zero needs every recalled location sated, so the pull almost always runs (repair: gate it on her present location; pull toward absent persons as a separate switch). CC4: unfilled future bands recall her own expectations (repair: weight 0). CC4: the operation is borrowed; new are memories that ripen. CC5: Claude tags need new fixed prompt text, yours to approve. **Closest:** A8; B3. **Cost:** about 92M; 10–20 ms; about 2.9 GB in RAM at the memory cap (at the edge of the ~3 GB budget) or 0.9 GB memory-mapped; $110–210 per run, programme $0.5–1.2k.

**C11, the Body Economy (P6 × P8 × F1).** The body clears a market ten times a second. Needs are households whose money is their deficit, so a sated need is exactly irrelevant. Expressions are manufactured from 140 actuators under physical limits, so a price equals undelivered demand. Attention is money minted from a finite energy reserve. He is read as a second economy with her weights. **Strongest form** (CC1, CC2): deprivation narrows what she notices and shows at high prices, exhaustion at the price floor, one observable that separates them, also in reading him ("tired" versus "held back"); a smile wanted while talking is held in escrow and released at the turn end; bond facets per person. **Beats P6** clearly, per CC2. **Main objections.** CC1: his presence costs her energy and she rests in his absence, the reverse of the evidence that a trusted partner lowers load (repair: trusted presence lowers cost floors); absent people's facets never fill, so grief never ends (repair: satiation per person, an optional slow widening). CC2: trained at converged equilibria but run with one or two steps (repair: train as run); money constants may fit to "always rich" or "always poor". **Closest:** P6, P8; B1. **Cost:** about 22M plus 22M frozen; under 0.4 GB, 5–12 ms; $230–470 per run, programme $450–850. CC2's revision: $400–1,200 per run, programme $1–2.5k.

## 3. Findings shared across designs

**Regions may be turn phases** (CC1): on Seamless, turn structure dominates, so the cheapest regions are who has the floor. Repair for all: turn state as a known input, and a test that moments in the same turn phase still land in different regions.

**What the bond lacks, across designs.**
- **A trusted partner lowers load** (CC1, from Coan and Sbarra): no design lets his presence lower the cost of her other needs; C11 does the reverse.
- **Chronic lack shifts the set point** (CC1, CC5, from Lee, Chen and Tye): no design does it. Repair: an off-by-default switch.
- **Level is invisible** (CC5): measured against his own running median, a warm and a cold partner feed alike and slow cooling never registers. Repair: zero at his resting state, scale by his range.
- **Grief collapses into loneliness** where the deficit is not tied to a person: C4, C7, C9 (CC5), and C1's lakes (CC1). C10 is the exception. Repair: a per-person bond component beside a general one.
- **No infant start** (CC5). Repair: a juvenile switch and a developmental clock in each design's own terms. CC5 also asks for alexithymia as a temperament setting.
- **Satiation is channel-specific** (CC1), which favours C1, C6, C9 and C11 over C7's single reservoir.

**Exact zero is often only formal.** Where satiety is local the pull rarely switches off: C6 (CC1, CC3), C10 (CC4, CC5), C11's absent-person facets (CC1); in C3, need content outlives satiation (CC3). Common repair: a global or present-location level decides whether she is hungry; local structure decides for what.

**Routes by which the need or her model feeds the bond:** C4's coupling cables (CC2), C7's alignment channel (CC1), C5's forecast-dominated inversion (CC3, CC4), C9's drifting niches (CC1), C8's rapport read as echo (CC3). **Her effect on him** is judged by timing in C5 and by her own model in C7 and C10; the instrument is the repair. **Steering by expected warmth while in deficit** (CC3): weakest in C8, then C3, C5, strongest in C6; none breaks Principle 6, and question (a) scales it.

**Training and the Mac** (CC2). Only C8 plans a live face reader identical to its training one; C1 and C4 assume Imitator codes live. Step-by-step designs cost 3–10× a parallel model, but after CC2's revisions none of its four exceeds about $1.5k per run. All eleven run on the M1 by the critics' reckoning.

**Report 24 §7 questions settled instead of left open.**
- **(e) closed by construction:** C1 (CC1), C9 (CC1, CC5), C10 (CC5). On C7 the critics differ: CC5 says it closes a branch; CC1 says it leaves (e) open. Only C4, among CC5's four, offers a setting where rejection raises the cap. Repair: a bounded, off-by-default setting in each; CC5 adds "deactivate" (avoidant-like) and "hyperactivate" (anxious-like) settings.
- **(g) decided:** C3 (CC3); C1 in effect, by calling it "not applicable" (CC1, CC4). Repair: a bounded per-relationship re-weighting. C9's (g) should become an actual switch (CC1).
- **K9:** C10's Claude tags need operator-approved prompt text (CC5).

**Corrections to the designs' own claims.**
- **"Leak" settings raise the ceiling** (CC2, CC3). Long-run intake is capped by the leak, so a setting where cold signals speed the leak raises that ceiling within a bound: hurt then warmth yields more relief than warmth alone. This holds in C3, C5, C6, C8 (CC3) and C8, C11 (CC2); C8 and C11 describe it as absent. Repair: name three settings honestly: none (ceiling fixed), leak (bounded rise), cap (explicit rise).
- C1: reach is tens of cells; fast and settled forms disagree; pits leak (CC4).
- C2: inversion without inverse weights only for the linear part; no beat; boundedness not automatic (CC4); amplitude screens break the claimed unitarity (CC2).
- C3: "an RNN could only approximate it" is false; invariance exact only at zero softness (CC4); the need field is described two incompatible ways (CC3).
- C5: the cascade bound is false (CC4). C8: "exact" holds for the first layer and a window (CC3). C10: an unstable point was called multistability (CC4).

**Early gates** (CC3): cheap tests before a full run for C3, C5, C6 and C8; CC2 adds training monitors for C2, C4 and C11.

## 4. Grafts round C offers round D

Merged from the critics' tables: donor part → hosts: what it adds (critics).

**C1**
- Recall by route and depth → B3, A8, C10: only a big present reaches far back (CC1, CC4).
- Exact his/hers/recalled tracers → B1, B4: provenance by bookkeeping (CC1, CC4).
- Drowned valleys → A2, B1: exact zero as learned structure (CC1, CC4).
- Recession time per region → evaluation of every design: an inertia test (CC1).

**C2**
- Binding window set by the state's regularity → B3, B5: memory under arousal (CC2, CC4).
- Budgeted fixed medium → B3: a closed-form forgetting law (CC2).
- Return through her own body with focus quality → B4, A8, C8: "I cannot read him" as a number (CC2, CC4).

**C3**
- Needs as massless punctures → B1, B2, B5: exact zero by structure (CC3, CC4).
- Braid transport as relationship memory → B2, B3: lead and lag that tempo cannot change (CC3, CC4).
- Braid transport for pending business → B4: conserved, located ledgers (CC4).
- Order (commutator) test and "a day as a knot" consolidation weight → B2, B3, A7 family (CC3).

**C4**
- Held stress, silent at rest → B4: the brake becomes a computed held part (CC2, CC5).
- Slack-tendon needs; deficit re-stiffening → B1, B5 (CC2), B2, B3 (CC5).
- His tension from his dynamics → B5, B2: "he looks fine but is not" (CC2, CC5).
- Development as stiffness transfer → B2, A6's line (CC5).

**C5**
- Log-time healing → B4, B3: larger, later release after a long hold (CC3, CC4).
- Aftershock re-entry → B1, B3, B4: rumination as a law (CC3, CC4).
- Needs as weakening pressure with a duration footprint → B1, B4, B5, A2: depth versus duration (CC3, CC4).
- Declustering who triggered whom, with the instrument → B1, B4, all designs using the instrument (CC3, CC4).

**C6**
- Local satiety fields → B1, B2, B3, B5: satiation with an "about" (CC1, CC3).
- Closed-form occupancy forecast → B2, B3: anticipation and longing at many horizons (CC1, CC3).
- Relative position and remap → B2: synchrony; "he is not who I thought" (CC1, CC3).
- Words as "the body she would be in to say them" → C9, B1, B5 (CC1; CC5 for C9).

**C7**
- Need-events bound to a partner → B1, B3, B4: missing *him*; exact zero by nonexistence (CC1, CC5).
- Suspended events resumed exactly → B3, B4: "where were we"; repair as closing (CC1, CC5).
- Cascade depth as intensity → B3 (CC1, CC5).
- Nightly hindsight retelling → B2, B3, B4 (CC1, CC5).
- Drafts discarded when an exchange breaks mid-draft → every design (CC1).

**C8**
- Echo subtraction with confound as lower certainty (fixed coupling for intake) → B1, B2, B4, B5 (CC2, CC3).
- Privileged and hindsight teacher → C4, B2, B3, B4, B5 (CC2, CC3).
- Own face reader over all Seamless video → every design: same sensor in training and live (CC2).
- Learned choice between graded and two-way reading → B3, B5: "joking or hurt" (CC3).
- Shadow intake path → C4 (CC2).

**C9**
- Warmth as what accompanies her own relief → B1, B2, B5 (CC1).
- Person-specific rebound, dormant guild, return as germination → B2, B3 (CC1, CC5).
- Release noise as instrument → B5 (CC1).
- Chemicals setting selection pressures, persistence in a slow loop → B1 (CC5).
- Rumination as a state-set dilution rate → B4 (CC5).

**C10**
- Hindsight-filled ribbons and time-stretch as shift → B2, B3: recalled expectation; a developmental clock (CC4, CC5).
- Belief/motive split → B1, B2, B3, B5: needs cannot bend perception (CC4, CC5).
- Person-specific setpoint from his share of relief → B1–B5, C4, C7, C9: grief distinct from loneliness (CC5).
- Clock-keyed anticipation → C4, C7, B5 (CC5).

**C11**
- Familiarity-weighted load sharing → B2, B3, B5 (CC1).
- Attention as money; price level separating fatigue from deficit → B1, B3, B5 (CC1, CC2).
- Escrow of undelivered expression → B4, B5, P8 descendants (CC1, CC2).
- Per-person bond facets → B1, B3, B5 (CC1).
- Nightly plasticity market → B3: budgeted consolidation (CC2).
- Draft length set in the request, not the prompt → every K9 design (CC2).

**For every round-D design:** the cross-cutting repairs of section 3 (CC1, CC3, CC5).

## 5. Numerical checks, and what still needs a repository note

**Checks CC4 ran** (numpy/scipy, outside the repository):
- C1: a 5 % loss per step leaves 0.36 of a contribution after 20 steps, 0.046 after 60, 0.006 after 100, 2·10⁻⁷ after 300; fast and settled forms differ by up to 52 % on a 60-cell terrain (corrected formula matches to 10⁻¹⁵); cells leak a further 8–12 % of outflow.
- C2: capacity reproduced (0.48/0.24, 0.71/0.45, 0.89/0.69, 0.95/0.87 for 1, 4, 16, 64 slices; full matrix 0.99/0.97), confirming the designer's 0.41/0.25, 0.70/0.44, 0.89/0.69, 0.96/0.87; no beat at the output (intensity variation 2·10⁻¹⁶ per line).
- C3: wobble invariance to 1.6·10⁻⁷–1.7·10⁻⁶ at zero softness, degrading to 2.6·10⁻² at 0.02; two-strand transport as predicted (5.195).
- C5: at branching ratio 0.9, mean cascade 11.5, 99th percentile 163, maximum 580 (57 % of the sheet).
- Algebra checked by hand for C1, C3, C5 and C10.

CC2 did arithmetic only; designers' scratch checks are not committed.

**From memory; notes needed before reliance.**
- C7's event-cognition sources (Zacks, event models, Baldassano, change-point detection): CC1 and CC5 both ask for notes before any hand-off.
- Whether Seamless has clean per-participant audio, which C8's teacher needs (CC2).
- CC1's attachment claims (specificity of missing someone, protest and yearning, warmth intensity); CC5's Bonanno and TAS-20 alexithymia (its Bowlby, Ainsworth, Downey and Feldman, and Gottman are in an existing check note).
- The mathematics and ML used in the reductions (signatures, Physarum, Hopfield retrieval, Gerchberg–Saxton, Hawkes processes, CUDA and MLX limits), and every design's home field.

**Errors or gaps in candidates.md's round-C section.** Picks, reviewers, fatal column and designers' figures check out. To correct:
1. The shared line says only C3 decides (g); CC1 and CC4 say C1 does too, in effect.
2. It lists C7 among designs that rule out (e); that is CC5's view, and CC1 disagrees.
3. C6's "global level decides hunger" repair is CC3's, not "both"; CC1's repair differs.
4. C5's "outside jitter" is unclear; CC3's repair is to add the instrument.
5. The header promises critics' cost figures where given, but none appear: C2 ($300–700 at 64×64, $60–150 at 32×32), C4 ($300–1,000), C8 ($700–1,500), C11 ($400–1,200), all from CC2.
