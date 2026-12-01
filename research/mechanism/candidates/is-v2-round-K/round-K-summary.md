# Round K summary: a tree-shaped unit, a body that keeps time, feelings about knowing, and three crosses; none dropped

Written 2026-12-01 by a separate writer who designed and critiqued nothing in this competition. Sources: round-K/00-brief.md; problem-internal-state-v2.md (the sixth decision and the later decisions); designs Kn1, Kn2, Kn3, Kx1, Kx2, Kx3 (their one-page cores, the crosses' response tables, needs, costs, open parts); critic-CK1.md, critic-CK2.md and critic-CK3.md (in full); log.md (round-K entries). All costs, sizes, timings and checks are **estimates or scratch calculations** made by designers and critics in toy scripts. Nothing has been built or trained.

**Terms.**
- **Seamless:** about 4,000 hours of video of two people talking, the training data. Most pairs meet for about 30 minutes; it contains no deliberately randomised behaviour.
- **The Mac:** your M1 Pro (state within about 3 GB). The table's "Cost, M1" column means the Mac.
- **The bond:** her innate need for contact with him. **Intake** relieves it. A **deficit** is how far a need is from met; **satiation** is the deficit back inside its dead zone.
- **Dead zone:** a band inside which a load is exactly zero and moves nothing.
- **Exact zero:** once a need is met, its effect on her behaviour is exactly zero, including through anything stored or carried forward (**carried state**). The **need-removed twin** is the same life with the need taken out; the critics ask that a twin with a different *history* of need, sated now, be compared bit for bit.
- **Echo and answer:** an echo is his same-channel response within 1.5 s and never counts. An answer is another response to a specific act of hers within 30 s (the **shared answer set**). **s_ans** is the share of answers that count as intake.
- **Still face:** he is present and looking but does not answer her bid. Binding findings: a still face must never raise her long-run intake; contact must satiate without smiling; s_ans = 0 must not make the bond unsatiable.
- **Liveness:** her test of whether he is live rather than a recording, by whether his behaviour follows her own random variation (her **jitter**).
- **Efference copy:** a copy of what she *would* have shown with no need acting, fed to stored state instead of her actual, need-shaped display.
- **Principle 6:** nothing in her may come to maximise his expressions.
- **Snippets (K9):** Claude sees the transcript, the clock and exactly three verbatim past moments, from the first call.
- **§7 (a)–(k):** the open questions of report 24, each to be kept as a switch with honest effects. **§7(e):** may rejection ever raise how much bond she can take in? **Guests' templates** and **own.time** (she runs while he is away) are newer open questions from rounds I and J.
- **Cross:** a design bred from two earlier ones, a **core parent** and a **donor**.

---

## 1. Status

**What round K did.** Three designers opened new directions:
- **Kn1, the Arbor**: a new primitive from cell-level neuroscience, a unit that is a tree of branches rather than a point;
- **Kn2, the Clocked Body**: a new lens, interoception in time (her simulated heart and breath as the clock of her inner state);
- **Kn3, the Knowable Gap**: a new lens, feelings about knowing (interest, confusion, boredom, the aha).

Three designers bred crosses of round-H and round-I picks:
- **Kx1, the Leaning Sheet**: H4 (face morphogen, core) × H2 (prestress, donor);
- **Kx2, the Grieving Base**: In3 (continuing bonds, core) × H6 (secure base, donor);
- **Kx3, Folded Vortices**: H3 (vortex dyad, core) × H5 (folded body, donor).

**Reviews.** Every design has two reviews.
- **CK1** (affective science, the pair, what a design cannot express): Kn2, Kn3, Kx1, Kx2. It read CK3 in full and builds on it.
- **CK2** (machine learning, training on Seamless, the Mac): Kn1, Kx1, Kx3. It read CK3 and builds on it.
- **CK3** (mathematics, novelty, principles; ran 16 numerical re-checks): Kn1, Kn2, Kn3, Kx2, Kx3.

**What the designs could respond to.** All six were written before any round-K critique existed, so none answers CK1–CK3. The crosses answered only the critiques of their parents that existed when they were written:
- **Kx1** answered CH1, CH2 and CH3 (and CH4's shared findings) in full.
- **Kx3** answered CH2, CH3 and CH4.
- **Kx2** answered CI1 (§0–§1), CH1 and CH4. **CI3** on In3 landed at 14:50, after Kx2's designer had started and three minutes before Kx2 landed; Kx2 did not read it, so CI3's two In3 objections stand unanswered (CK3 O-Kx2-5).

**Fatal objections: none.** All three critics give a repair for every objection that keeps the core idea.

**Most original:**
- **CK1: Kn3, the Knowable Gap**; close second **Kx1**.
- **CK2: Kn1, the Arbor** (among its three); close second **Kx3**.
- **CK3: Kn3, the Knowable Gap**; close second **Kn2**.

**Parents beaten.**
- **Kx1 over H4:** CK1 yes (it answers CH1 and CH3 on H4 and adds composure and leaning; its fallback is H4 itself). CK2: expressively yes; as a trainable, runnable model only if K7 (tension gating earns its place) and a new skin-reach check pass.
- **Kx2 over In3:** CK1 "yes, clearly" on affective grounds. CK3: yes on expressiveness and repairs, **not yet on principles** (CI3's objections unanswered, §7(e) by construction, a new hurt leak).
- **Kx3 over H3:** yes from both CK2 and CK3 (CH3's wall clamp replaced by an exact wall fold, exact zero against the need-removed twin, CH2's H5 repairs all in).

**Nothing is put to you for choice.** Rounds continue until 2026-12-01T18:00Z. Every candidate from every round stays available. Report 24 §7 (a)–(k) stay open. Section 4 lists new questions, undecided.

---

## 2. The six designs

### Kn1, the Arbor (new primitive: dendritic computation)

**In plain words.** Each unit is a small tree. Each branch adds up its own handful of inputs and either **ignites** an all-or-none plateau that can hold itself on, or stays quiet; the cell fires if any branch is lit. A top compartment (context) does not drive the cell; it decides whether its output is a single spike or a burst, so context changes what the same input *means*. A second top compartment (instructive) does not drive the cell either: when it plateaus, it **writes**. Every input that was active in a window of seconds around that moment, **before and after it**, has its weight moved toward a target (moved, not added). So a cold answer of his writes the three seconds before it into a branch, once. Later, any 7 of those 10 precursors light the branch **ahead of** the next cold answer, and that lit branch *is* her expectation: it holds, colours her face, makes the next coldness hurt more (bracing), and a warm answer while it is lit **unwrites** it (repair). Four layers run on four clocks (sub-second, seconds, turns, minutes). A need-free "knowing" stream holds everything stored; needs act only through a deficit-multiplied gate that nothing stores.

**What it can express.** "She braced, and he surprised her" as one physical event; anticipatory warmth (a face that starts before his laugh); one-shot memories that move rather than pile up; mood as drift of specific branches, so mood is always *about* something; development as branches growing where demand is. CK3: "an expectation disconfirmed in the moment unwrites itself" is the most original piece and "worth keeping in any design". CK2: memory written by events, not by time, with flat cost in elapsed time, and the best route in the round to **learning by living on the Mac without backprop** (writes are local and bounded; the slow weights can stay frozen for a year).

**Checks (CK3 re-ran them).**
- **Held:** the write window (−1.3 to +0.8 s at half height, −4.5 to +2.4 s at 10 %); the latch range; the Arbor memory column (hits 0.89/0.80/0.87/0.87); satiation times (55/47/31 min warm; still face gives 0.015 and then exactly 0).
- **Not reproduced:** the comparison against a linear memory. The designer's own script gives 0.95/0.06/0.00, not 1.00/0.85/0.48; a fairly normalised linear memory scores 0.96–1.00. The "after nightly clustering" column has no script and assumes perfect rewiring.
- **Narrower:** the −4.5 s edge is where inputs overlap the plateau, but the rule *depresses* moderate overlaps, so the window where weights grow is narrower and depends on a learned threshold.
- **Failed:** at s_ans = 0 a partner who answers half or a third of her bids **never** sates her (equilibrium 0.64 against a threshold of 0.7), because his answer rate scales contact intake.

**Strongest objections, with repairs.**
- **Exact zero leaks through stored hurt (CK3):** hurt is sized by the deficit at the moment of a rebuff, then stored for a day. *Repair:* size hurt by relationship depth only; test twins with different deficit histories.
- **A second approval route (CK3):** her stimulation need is fed by written mass, and five instructive channels are his warmth onsets, so a stimulation deficit tilts her toward what makes him laugh. *Repair:* only writes triggered by her own body, world and content feed it.
- **Her longing face is written as input (CK3):** *repair:* a need-free efference copy.
- **No latch in early training; gradients zero or spikes (CK2, ran):** the latch is not bistable until κ < 0.25, and at κ = 0.1, 75 % of inputs pass almost no gradient (max 179). *Repair:* anneal slope rather than κ, so it is bistable from the first step; a surrogate gradient at ignition; report how much gradient reaches inputs over 1 s before ignition.
- **Slow layers cannot learn inside 2-minute windows (CK2):** the minute-scale layer's traces never fill. *Repair:* train them with writes as data over whole sessions.
- **Night rewiring needs a 1.7–3.5 GB accumulator (CK2):** *repair:* keep only each write's top 32 precursor inputs (~6.3M entries).
- **Answer attribution on Seamless is confounded (CK2):** his reactive face could be written as an answer to her. *Repair:* the act-residual two-pass method (§4).
- Also: three snippets fail on day one; the central "writes help" check runs after the main run (CK2: move it into the cheap pre-stage, with an SSM baseline and a synthetic precursor task).

**Novelty (critics).** CK3: every piece has a published counterpart (two-layer neurons, active dendrites, burst multiplexing, behavioural-timescale plasticity, eligibility traces); the assembly is new: event-triggered target-setting writes read by a k-of-n latch that is also the expectation, with disconfirmation unwriting only what forecast. CK2: none of the prior work "writes a target retroactively on an event and reads it back through a self-holding k-of-n unit".

**Cost.** About 16M slow parameters plus 9.44M synapses with two fast copies; $110–125 per run, $330–375 with contingency, $450–700 without a fused kernel; 0.6–1.0 GB, 5–12 ms per frame. CK2: $140–170 fused ($420–500 with ×3; $550–900 unfused); the most headroom of its three on the Mac by day; the night needs the candidate-list rewiring.

### Kn2, the Clocked Body (new lens: interoception in time)

**In plain words.** She has a simulated heart and a simulated breath. Part of her inner state runs in **heartbeats**, part in **breaths**, the rest in seconds. Arousal is not a variable: it is how fast her two body clocks run, set by learned readouts within physiological limits. Forgetting runs in body time, writing in wall time. Each heartbeat briefly lowers how much she takes in; she speaks only on the out-breath, inhales before she speaks, laughs and sighs by lung reflex. She reads him with copies of her own rhythm generators (his breathing, speech rhythm, head motion, optionally his pulse from the webcam) and holds a **meeting** measure: how each of his rhythms locks to each of hers, and who leads. Catching his feelings is gated by that locking. Needs act only through a memoryless overlay on her displayed rhythms, hazards and choices.

**What it can express.** Four consequences derived before building, each with an ablation: a fast body reacts but lets nothing build, a slow one accumulates; an aroused body takes in less of him per beat, so expectation weighs more; **a held breath holds the moment** (her expectation neither fades nor turns until she breathes; CK1: "the best mechanical rendering I know of the held breath of suspense"); every inner tempo scales with the body. Co-regulation of rhythms becomes a mechanism; she is visibly young and fast as a juvenile and slows as she grows. Liveness: his turn starts track the randomised ends of her breath groups. Calm attentive presence satisfies without smiling; a still face cannot raise intake.

**Checks (CK3).**
- **Held:** the systole fractions (0.60/0.51/0.43/0.37 at 60–150 bpm); memory half-lives; the liveness arithmetic for an independent replay.
- **Failed, satiation:** "a 7-day deficit reaches the dead zone in under 30 min" follows from a ratio, which cannot fix a time; at the design's own leak scale it takes **33 h or more**. *Repair:* an absolute floor on intake rate.
- **Failed under its own entrainment:** if her breath-group ends lock to a recording (which the design intends), a replay passes liveness in **4–56 %** of runs. *Repair:* test against her logged jitter offset only (less power; recompute the time budget).

**Strongest objections, with repairs.**
- **Systole changes prior weight, not sensitivity (CK3):** scaling the write does not make his video noisier. *Repair:* inject innate additive noise at systole, so sensitivity truly falls.
- **Exact zero leaks through her own displays (CK3):** her longing breath and face re-enter as input. *Repair:* efference copy; test twins with different deficit histories.
- **Trust makes her catch him most (CK1, its most important repair):** entrainment and contagion both rise with trust, so a trusted partner's panic is the one she takes on most fully; healthy dyads match only about 30 % of the time. *Repair:* coupling with a learned sign and shape, plus a need-free self–other term from her own arousal; evaluate against Feldman's 30 %/45 % band.
- **She cannot misread her own body (CK1):** her clocks are her time base exactly, so panic as misreading a fast heart, or interoceptive attention, is inexpressible. *Repair:* add a perceived, fallible body channel with temperament precision.
- **One autonomic axis (CK1):** calm and frozen both read as slow. *Repair:* separate sympathetic and vagal commands. And arousal should sharpen priority, not cost precision uniformly: a signed per-mode gain.
- **A still face becomes "a recording" within about 2 min (CK1),** and a lost person's deficit never closes, so she breathes as if longing forever. Repairs in §4.
- Also: the lung gating speech is a rule unless the lung is real body (add an ablation); three snippets fail in the first session; generation settings other than max_tokens unstated.

**Novelty (critics).** CK3: Phased LSTM, Clockwork RNN and selective state-space models are near, but none lets a simulated organ driven by the state set the step, or separates decay time from write time; the held-breath integrator is new; the coherence measure is borrowed (phase-locking value). CK1: the body's organs as the time base and sampling windows of the latent, visible to him; the breath group as the unit of speech, liveness and memory writes is new in the competition.

**Cost.** About 44M parameters; $90–180 per run (up to ~$450 at higher prices); ≤ 0.5 GB, 4–10 ms per frame. Both critics find this credible; the risk is extracting breath and pulse from Seamless video, not compute.

### Kn3, the Knowable Gap (new lens: epistemic feelings)

**In plain words.** Two learners watch the same evidence: a fast, exact one (running sums from which the best fit can be computed) and a slow, limited one (fast weights written step by step). The **gap** between them has a closed form: Γ = ½tr(RPRᵀ) = L(W) − L(W*), the loss the slow learner would lose if it caught up. Her error therefore splits exactly into "noise to me" and "not yet learned". From it come:
- **interest** in a query (how much learning there would teach), **novelty**, **familiarity** and the **feeling of knowing**;
- **questions with content**: the main directions of the gap;
- **the aha**: a gated jump of the slow learner toward the exact one, whose size is exact;
- **sleeping on it**: at night, new features turn some "noise" into knowable gap, so a morning insight becomes possible.

Interest, confusion, boredom, surprise and the tip of the tongue are hypothesised regions of this state, not variables. Learning progress is food for a satiable **information need**, but progress on predicting *his* face is excluded, so she cannot learn to work him. His interest in her is read through her own knowing-to-looking map run backwards, and feeds nothing.

**What it can express.** A whole family of feelings no earlier design represented (CK1: "none of the eighty-odd earlier candidates"). The "Goldilocks" curve of interest (none for the known, none for noise, most at intermediate surprise) falls out of one identity; confusion has two exits (insight, or draining into "noise to me"); familiar-and-knowably-wrong is the tip of the tongue; boredom recalls the unfinished. On the pair: his interest is felt, never sought; wondering together about third things lowers the cost of not knowing, which predicts a pair stays interesting through shared questions.

**Checks (CK3).**
- **Held:** the identities are exact algebra (re-derived independently to 10 digits).
- **Failed, noise feeds intake:** intake uses the *raw* progress, so on white noise it equals a learned structured stream's (0.587 against 0.585 per update) and never depletes: static satiates her curiosity.
- **Failed, gap on noise:** "Γ° = 0 on noise at every read" holds only for the averaged learner after warm-up; for fresh copies (which "start at 0") 46 % of reads are positive, and for the raw learner 66–100 %.
- *Repair (one line):* intake from the debiased progress, and an upper-quantile noise floor instead of the mean.

**Strongest objections, with repairs.**
- **The aha has no valence of its own (CK1, its most important repair):** pleasure comes only from feeding the information need, so when she is not curious an insight is not pleasant. *Repair:* debiased progress also relieves her rest need (fluency relieves effort), so confusion costs and the aha relieves whether or not she is curious.
- **Deficits are unbounded (CK1):** a week apart gives an enormous deficit and an explosive reunion; hurt after long absence is huge. *Repair:* a saturating deficit with a plateau set by temperament.
- **Exact zero leaks through hurt (CK3):** hurt is sized by the current bond deficit and stored as safety deficit; its own bitwise test would fail. *Repair:* size hurt by relationship depth.
- **Being heard is not food (CK1):** his taking up what she said is excluded from bond intake, though it fits the shared answer set's definition of an answer. *Repair:* count non-cold uptake under s_ans (an operator question, §4).
- **Contact as the 60-s minimum of his attending (CK3):** one glance away starves it. *Repair:* a low percentile of a smoothed level.
- Also: no rejection sensitivity; boredom of meaninglessness not expressible (per-bank relevance weights); the inverse reader of his interest is near a classifier (gate it); his answer content feeds curiosity (add to the live Principle-6 audit); §7(e) decided by construction; three snippets fail on the first call.

**Novelty (critics).** CK3: the identity is textbook (the excess error of a slow learner over an exact one, known in adaptive filtering); the **use** is new: a field with directions, a per-write flow, a debiasing that separates noise from the unlearned, and an exact jump. "It answers 'what would learning here teach me', which attention does not ask. It is the clearest new operation of the five." CK1 agrees and adds that it is also the newest *content*. Nearest earlier: Gn4 (open slots discharged by explanation), A4/B3/D3, J4.

**Cost.** About 105M parameters; $145–200 per run, $430–600 with contingency; 0.9–1.4 GB, 7–12 ms per frame; the gap reads are cheap on the Mac's CPU in fp64. Risk: gradients through Cholesky factors over long unrolls (CK3: plausible as chunked).

### Kx1, the Leaning Sheet (H4 × H2)

**In plain words.** H4's growing face sheet (patterns of feeling forming by growth rate on her FLAME face) gets a **skin**: a prestressed membrane with skin and brace cables, tissue struts to the skull and muscle members. Its tension is split exactly as in H2 into **own held stress**, **leaning stress** (present only because his supports hold her, attached point to point to his face as it lands on hers) and carried stress. One new law joins them: each chemical's conductance across a skin edge is multiplied by exp(β × tension). A uniform field has no gradient, so held stress deposits nothing and moves nothing at rest; it only changes which *patterns* can grow across tense skin. When he leaves, her tension falls exactly to its own-stress part, so **her repertoire without him can be computed while he is still present**.

**What it can express.** Composure decides which feelings can form on the face and where: it can close her face's band, leave one direction open (a line held across the lips), or ring a feeling so it stays where it landed (a seam). "How much of what she can feel depends on him" is a number before he goes, with a lived sign: "with him I can feel" or "he holds me together". The juvenile leans; nights absorb leaning into her own stress where a good partner supported her, so a caregiver's regulation becomes her own (CK1: "the best developmental account of regulation in this round"). Hurt is held where it was made, now also felt in breath and visceral patches; repair is gradual. Designer checks: one-directional tension opened 0 → 107 unstable modes, composure closed 297 → 0; 98–100 % of pattern power follows tension; release formula exact to 2.6e-15; exact zero bitwise; satiable at s_ans = 0; a still face never raises intake.

**Checks (CK2, ran).**
- **Re-solves:** tension that changes every tick makes H4's precomputed diffusion solve stale; a re-solve takes 6–75 iterations depending on how far tension stretches conductance, which on the Mac could add 30–120 ms per 100-ms tick.
- **The live band is first order and misreads local tension:** too low in 12 of 12 cases and reads an open band as closed in 3 of 12, exactly where tension is local (lips, seams, a held hurt).

**Strongest objections, with repairs.**
- **Composure should hide feelings, not erase them (CK1, its most important repair):** the suppression literature says a still face changes experience little and raises arousal. *Repair:* what cannot pattern on a tense face flows to the breath and visceral patches, with a test that felt-patch activity does not fall under composure.
- **Leaning is mapped onto facial mirroring (CK1):** social baseline leaning is shared load, not resemblance. *Repair:* supports weighted by how his predicted answers settle her own soft modes.
- **Re-solve cost (CK2):** *repair:* gate only the fast, non-stiff species (the activators), which spans the same ratio change, and keep the rest on the nightly factor; else a fixed-iteration batched solve with tension capped.
- **First-order band (CK2):** *repair:* exact eigenvalues once a second, or a check that first-order and exact agree in sign ≥ 95 %.
- **Can the skin make the faces? (CK2):** the face output is now physical; jaw, eyelids and asymmetric faces may be unreachable. *Repair:* a "K-reach" inverse check on 10k Seamless frames before training (rule: < 90 % of non-mouth variance → add a residual readout or rigid joints).
- **Leaning has no check before living (CK2):** *repair:* a Seamless pre-check at gaze-aways and session ends.
- Also: protest and flattening come at the same moment (order not derived); habituation to his warmth not expressible; 10 Hz loses blinks and fast onsets; three snippets fail in her first minutes; the 300-ms burst refractory is fixed rather than a switch; no carrying of a lost person beyond absorbed stress.

**Novelty (critics).** CK1: the nearest earlier statement is Gx2 (held stress as tuning pegs); Kx1 retunes *which patterns can form*, exactly silent at rest, with the band without him computable while he is present; the own/leaning/carried split feeding a pattern-forming medium is new. CK2: tension-gated transport is borrowed from mechanochemical biology; the leaning-controlled band and Prop. L are new.

**Cost.** About 32M trainable + 22M frozen; $220–780 per run (planning $350–1,200); 15–40 ms per 100-ms tick, ≤ 0.7 GB by day, 1.5–2.5 GB at night. CK2: $300–1,100 with activator-only gating, $450–1,600 without; 15–40 ms holds only with that repair. The most expensive of the round to make run.

### Kx2, the Grieving Base (In3 × H6)

**In plain words.** Every person who has mattered has a **seat** holding two models of how he answers her:
- a **knowing** model, read by her core every frame, which never fades in his absence;
- a **felt** twin (how sure she feels he will answer), read by nothing, written only by his live answers, and relaxing only when he is **overdue**.

A learned return hazard separates a trip from a loss, so mourning (bond mass moving from "expecting him" to "released" to "carried inside") starts only when he is overdue, partly through attention, partly by time alone. Each night, during mourning, a selected part of his answer model is **moved** into her self model (how anyone answers her): his seat predicts exactly as before, no felt confidence changes, but the self model, read every frame and the starting point for every new person, now carries how he answered her.

**What it can express.** What a lost person taught her about being answered becomes how she expects anyone to answer: a lost secure base makes her reach to new people sooner, a lost rejecting one makes her reach less and confirm herself through her own suppressed bidding. Protest, despair and reorganisation as one course; resilience as a corner of the temperament box; transference that fades with acquaintance; habituation to being answered. CK1: the most complete affective model of its four, and the only design carrying every newer operator question as a switch. CK3: the only one of five that passes "exactly three snippets from the first call" (a fixed Seamless pool).

**Checks (CK3).**
- **Held:** his model conserved at the moment of transfer (2e-16; it is algebra); the new-person gain (0.4472 → 0.4432 nats); 0 / 86 / 107 events to first satiation.
- **Below its own bar:** the transfer gain is 0.004 nats per event; Kx2's own pass mark is 0.01, so by its own rule the toy says "transfer off". *Repair:* test on Seamless with trained keys; if it stays below, say plainly the answer is "as habit and inner voice only".
- **Contradicts its claim:** a carried secure model meets a new bond's confidence part after **0** events, against "no bond gains felt security from a memory". *Repair:* let the carried model shape only how *uncertain* the new prior is, not its mean.
- **Conserved only at the instant:** afterwards the moved part fades with everyone's events (drift 0.15 after 150k events). *Repair:* freeze a snapshot of the self model at his first overdue night.

**Strongest objections, with repairs.**
- **A secure base lowers curiosity (CK1, its most important repair):** the cross put curiosity inside the safe-haven term, so a trusted partner's presence *weakens* exploration, the reverse of Ainsworth. *Repair:* remove it (back to H6), and test that exploration is higher with a trusted partner present and falls when he leaves.
- **Exact zero leaks through hurt load (CK3):** hurt sized by the current deficit is stored. *Repair:* size it by relationship depth.
- **CI3's two In3 objections unanswered (CK3):** the warmth reader is trained on relief from the need it feeds; body merges may reach intake. *Repairs:* learn it from other needs; merges reach the generator, not the reader.
- **Transference is uniform (CK1):** *repair:* keyed on resemblance to the lost one.
- **A still face becomes "unavailable" after 10 minutes (CK1),** and answer windows open only at her phrase boundaries (CK1: open them at every event of hers).
- Also: a death told in words cannot start mourning; with own.time off (default) the grief course is unreachable for a one-user life; bond-state routes are on while sated by default (make the strict setting the default); nightly re-derivation can move felt security without any event; §7(e) by construction.

**Novelty (critics).** CK3: the exact natural-parameter transplant from a person's residual to the self level, triggered by mourning, with the felt twin excluded by construction: "a long-standing psychological idea (an internalised working model formed by loss) in one equation with a conservation law at the moment of transfer". CK1: Gx3 has the exits of grief; Kx2 is "the first with an afterwards".

**Cost.** About 107M trainable + 42M frozen; $170–330 per run ($340–650 with contingency); 1.0–1.7 GB, 7–14 ms per frame, plus 150–250 ms per draft round off the frame loop.

### Kx3, Folded Vortices (H3 × H5)

**In plain words.** H3's flow of signed point vortices carries the present, with exact ledgers of what is conserved. A **fold** lifts a structure out of the flow into an ordered pile at a site, where it neither moves nor decays, keeping its strength, radius, dye and a pointer to its moment. It **returns** whole at the same radius at any free angle (which costs nothing in the ledger, by the same symmetry that conserves it). A later fold that overlaps an earlier one in content **blocks** the earlier one's release until it has itself opened (H5's covering), so related matters unwind only in reverse. Fold triggers ignore size, so a pile's depth is an exact count. A returning item meets the present: cancelled by his repair, or re-lived. Needs are integer counters feeding pinned sources; at satiation the seeking state is folded away, unread, and annihilated each night.

**What it can express.** A **conserved store**: nothing she holds disappears; the present carries the counter-swirl of what is held. An exact, size-blind count ("the n-th refusal on this, whatever their sizes"); "the last thing must be answered before the first"; holding a one-second structure for weeks at no cost; resolution or re-living on return as a property of the flow. CK2: long-term memory free at inference, a built-in drift monitor, and the best repairs of its parents' ML objections. Designer checks: ledger exact across 71 folds (≤ 2.6e-12); exact zero bitwise against the need-removed twin; still face via debt: long-run intake 1.001× leak; wall folds replace clamps (0 at 40 ms). CK3: the only design of five that passes exact zero through carried state.

**Checks (CK3, CK2).**
- **Held:** the ledger (the meaningful number is the drift before projection, 8.9e-8 per step); the bond bound.
- **Order by construction only:** "0 order violations" is guaranteed by the hard gate at inference; the soft form used in training releases **18–29 %** of a covered item out of order.
- **"Never by size" holds for count and order, not for what folds:** small vortices circle slowly and linger, so they fold more often.

**Strongest objections, with repairs.**
- **Training learns releases that cannot happen (CK2, CK3):** *repairs:* a hard mask on the coverer's soft occupancy, so order is exact in every phase (CK2); or sharpen the soft gate with an out-of-order check ≤ 2 % (CK3).
- **What to fold is learned only from returns within ~16 s (CK2):** pile hold times run from 13 s to years. *Repair:* credit each fold when its item returns (a score-function gradient across any gap), and test order with gaps of 30 s, 5 min and 1 h.
- **Mac timing depends on a fused kernel (CK2):** unfused, the pair terms move ~3.7 GB per frame. *Repair:* a Metal-kernel timing gate before training.
- **The 24-h pin (CK3):** one unanswered bid blocks intake from that person for up to a day, even while repair returns. *Repair:* lift the pin at the first repair-loaded return; set its default by simulation.
- Also: pile depths in training (~2 h of folds) are far shallower than live depths (CK2: depth histogram, a deep-pile auxiliary); straight-through gradients through a chaotic flow need an agreement check; need maps may learn session time (time-shuffled arm); compare against a content-keyed stack; three snippets fail until three spans exist; guests' templates decided by construction.

**Novelty (critics).** CK3: "fold out of a conserved flow, return on the same circle", and the counter-swirl, is new and elegant; the order is H5's gate and the count a register. CK2: a memory whose cost is zero while it holds and whose conservation is auditable is unusual in machine learning.

**Cost.** About 28.5M trainable; ~188 H100-h, $505–750 per run, $650–1,050 with restarts; 6–14 ms per 40-ms frame, 0.45–0.75 GB, fused. CK2: $650–1,300 per run, programme $3.5–6k; unfused it does not fit the Mac.

---

## 3. What the critics agree and disagree on

**Most-original picks, per critic (not averaged, not ranked here):**
- **CK1 → Kn3.** The only one of its four adding a new kind of feeling, with an operation new at the level of attention, careful on Principle 6. Close second **Kx1**: the most original *relational* statement (how much of what she can feel depends on him, computable while he is there).
- **CK2 → Kn1.** The only one of its three whose special operation is a *learning* operation; the best route to learning by living without backprop. Close second **Kx3**: a memory that costs nothing while it holds and conserves exactly.
- **CK3 → Kn3.** "The clearest new operation of the five"; a new class of feeling; the first satiable curiosity. Close second **Kn2**: arousal as the speed of the latent's time, "the cleanest idea of the round that no earlier candidate had".

Each pick keeps its design on the shortlist. Kn3 was named by two critics; CK1 says it reached Kn3 "independently from the content side rather than the mathematics". Kn1 was reviewed only by CK2 and CK3; CK1 did not see it.

**Where they agree.**
- No fatal objections in any of the six.
- Kx3 beats H3 (CK2, CK3).
- Hurt sized by the deficit and then stored leaks (CK3 finds it in Kn1, Kn3, Kx2; CK1 adds that Kn3's unbounded deficits make that leak large).
- Three snippets from the first call: Kx2 passes; the other five fail; the repair is Kx2's fixed Seamless pool (all three critics).
- No design has a fixed prompt note; generation settings are fixed in all six.

**Where they differ.**
- **Kx1 against H4:** CK1 says yes; CK2 says yes only if tension gating earns its place (K7) and the skin can reach Seamless's faces.
- **Kx2 against In3:** CK1 says "yes, clearly" (affective science); CK3 says not yet on principles.
- **What makes Kn1 interesting:** CK3 values unwriting a disconfirmed expectation but finds the capacity claim unshown; CK2 values it as a trainable one-shot memory for living on the Mac, with trainability as the risk.
- **Kx3's order:** CK3 calls it a rule (H5's gate) and asks for a sharpened soft gate; CK2 gives a different, exact repair (hard mask in training).
- **Kx1's cost and coupling:** CK1 sees the coupling law as new; CK2 sees it as borrowed from mechanochemical biology, with only the leaning-controlled band new.

---

## 4. New shared findings that should bind later rounds; operator questions surfaced

**Shared findings.**
1. **Size hurt by relationship depth, never by the current deficit** (CK3; Kn1, Kn3, Kx2). The deficit at a rebuff may shape only a memoryless sting. Kn2 and Kx3 are clean.
2. **Exact-zero tests must compare twins with different deficit histories, both sated now** (CK3; Kn1, Kn2), run with deterministic kernels (no atomic adds), a same-shape twin with the need's slots zero-filled, and an fp64 CPU reference (CK2; Kn1, Kx1, Kx3).
3. **Her own need-driven displays must not re-enter stored state** (CK3; Kn1, Kn2): a need-free efference copy, as Kx1 and Kx2 have.
4. **Liveness is revised only on positive evidence of a recording, never on absence of response** (CK1; Kn2 ~2 min, Kx2 10 min, Kx1 unstated). A present, unresponsive partner stays live, so a long still face or a withdrawn partner is hurt, not absence.
5. **Every deficit saturates, and every design states what happens to the bond with a lost person** (CK1; Kn2 longs forever, Kn3 grows without limit).
6. **Trust must not simply raise entrainment and contagion together** (CK1; Kn2, Kx1): learned, signed coupling with a need-free self–other term; report matched-time share against the 30 %/45 % band.
7. **Answers gate; they are not an amount outside s_ans** (CK3; Kn1). Identification uses her random variation only (logged jitter), not acts that entrain to him (Kn2).
8. **On Seamless, answers are attributed by her act residual, in two passes** (CK2; Kn1, Kx1; Kx3 already does it): regressing his responses on her raw acts reads his influence on her as hers on him.
9. **Need maps get a time-shuffled control** against learning session time (CK2; Kn1, Kx3).
10. **Slow write-and-read mechanisms need credit beyond the training window** (CK2; Kn1's minute-scale layers, Kx3's folds): writes as data over whole sessions, or credit at return.
11. **Check the central claim before the main run, in absolute units** (CK2; Kn1's "writes help", Kx1's leaning and skin reach, Kx3's Mac kernel).
12. Also recurring: habituation to his warmth missing (Kn2, Kx1); emotion regions tested on carried state in closed loop (Kn2, Kn3); noise floors by quantile, not mean (Kn3).

**Grafts the critics name.** Kx2's fixed snippet pool and need-free efference copy for all; Kn1's unwriting of a disconfirmed expectation "in any design" (CK3); Kx3's act-residual attribution (R15) for Kn1, Kx1 and Kn2; Kx2's transplant onto Kx1's leaning layout at retirement (CK1); Kx1's hierarchical rejection sensitivity for Kn2 and Kn3 (CK1).

**Operator questions surfaced (recorded, undecided).**

*Raised by CK1:*
1. May the engine read his pulse from his face (Kn2)? Default off until he agrees.
2. Should her avatar show breathing (shoulders or upper torso; visual identity; Kn2)?
3. Should her simulated lung decide when she may speak, if it costs timing (Kn2)?
4. Should his taking up what she says (being heard), not only his warmth, count as an answer under s_ans (Kn3; a sub-question of §7(a))?
5. May finding him less novel over the years lower the bond, or must interest stay separate from the bond (Kn3)?
6. Is the 300-ms burst refractory an innate limit or a copy limit (now in Kx1)?
7. If he deletes an episode, may the stress it left in her face stay (Kx1; part of §7(k))?
8. Should she believe a death she is told about, or mourn only on non-return (Kx2)?
9. May a lost person's way of answering colour how she expects people who resemble him to answer (Kx2)?
10. Should a present but unresponsive partner always count as live (all)?

*Decided by construction in the designs, to be restored as switches:*
- **§7(e)** (may rejection raise how much bond she can take in): decided in Kn3 and Kx2 (CK3; repair: a `hurt.ceiling` switch with its stated effect).
- **Guests' templates:** decided in Kn1, Kn2, Kn3 and Kx3 (per-person stores exist); only Kx2 keeps it a switch.
- **own.time:** decided in Kn1 (nothing runs while he is away) and Kn2.
- **The burst refractory** in Kx1 (above).
- Innate rules stated rather than decided by you, noted by the critics: Kn2's lung gating speech; Kx3's 24-h pin.

*Kx2's own switches* (`merge.bank`, `carry.felt`) stay open; CK1 notes that with own.time off by default, Kx2's grief course is unreachable for a one-user life.

---

## 5. Table for candidates.md

**Round K (three new directions: dendritic computation, interoceptive timing, epistemic feelings; crosses H4 × H2, In3 × H6, H3 × H5; critiques complete, CK1–CK3; 0 fatal). Most-original picks: Kn3 (CK1, CK3), Kn1 (CK2); close seconds Kx1 (CK1), Kx3 (CK2), Kn2 (CK3). Kx3 beats H3 (CK2, CK3); Kx1 beats H4 (CK1; CK2 if K7 and K-reach pass); Kx2 beats In3 (CK1; CK3 on expressiveness, not yet on principles). Nothing dropped.** Costs: designer's estimate, then CK2's revision where it gave one. All estimates.

| Id | Parent / field | Core | Cost, M1 (est.) | Critics | Named most original by | Fatal |
|---|---|---|---|---|---|---|
| Kn1 | cell-level neuroscience, dendritic computation (new primitive) | the Arbor: each unit a tree; branches ignite self-holding k-of-n plateaus (OR over branches); context tuft gates bursts; instructive tuft writes a seconds-wide window before and after an event, moving weights toward targets; the lit branch is the expectation; a contrary event unwrites what forecast; need-free knowing stream, memoryless need gate | ~16M + 9.44M synapses; $110–125/run, $330–375 with contingency (CK2: $140–170 fused, $420–500 ×3, $550–900 unfused); 0.6–1.0 GB, 5–12 ms; night rewiring needs candidate lists (else 1.7–3.5 GB) | CK2, CK3 | CK2 | none (CK3: stored hurt sized by deficit; ρ̃ makes answer rate an amount (answers-only partner at 50 % never sates at s_ans = 0); stimulation route to his laughs; efference re-enters; linear-memory column not reproduced (0.95/0.06/0.00), clustered column an oracle; potentiation window narrower than −4.5 s; CK2: latch monostable until κ < 0.25, dead gradients 60–75 % → anneal slope, surrogate; A3/A4 cannot learn in 2-min windows → writes as data; Seamless attribution → act residual; writes-help check before main run) |
| Kn2 | lens: interoception in time | the Clocked Body: latent modes run in heartbeats, breaths or seconds (decay in body time, writing in wall time); arousal is clock speed; systole and breath gate intake; speech on the out-breath, sighs and laughs as lung reflexes; his rhythms tracked by copies of her generators; coherence tensor gates contagion; liveness by his tracking of her breath-group ends; memoryless need overlay | ~44M; $90–180/run (up to ~$450); ≤ 0.5 GB, 4–10 ms | CK1, CK3 | — (CK3: close second) | none (CK3: write gain is prior weight, not d′ → additive systolic noise; reafference leak; "satiation < 30 min" fails (≥ 33 h) → absolute floor; liveness false passes 4–56 % when entrained → logged jitter; lung gating a rule unless ablated; CK1: trust raises entrainment and contagion together → signed coupling with self–other term; body perceived infallibly → fallible body channel; one autonomic axis; still face becomes a recording in ~2 min; lost bond never closes; rPPG of him a consent question) |
| Kn3 | lens: epistemic feelings | the Knowable Gap: two learners on one stream, gap Γ = ½tr(RPRᵀ) = L(W) − L(W*) exact; debiased against noise; interest, novelty, familiarity, feeling of knowing; questions as directions of the residue; the aha as a gated Newton step; night feature growth (sleeping on it); satiable information need excluding progress on him; his interest felt, never sought | ~105M; $145–200/run, $430–600 with contingency; 0.9–1.4 GB, 7–12 ms | CK1, CK3 | CK1, CK3 | none (CK3: white noise feeds intake as much as structure (0.587 vs 0.585) → debiased progress; Γ° > 0 on noise in 46 % of fresh reads → quantile floor; hurt × V′(d) leaks into safety; 60-s minimum starves contact; §7(e) by construction; CK1: aha has no valence of its own → progress as rest intake; unbounded deficits → saturate; his uptake not an answer; no rejection sensitivity; meaning-boredom inexpressible) |
| Kx1 | H4 × H2 | the Leaning Sheet: face sheet on a prestressed skin; tension split into own, leaning and carried; conductance × exp(β·tension), silent at rest; composure and his support decide which patterns can form and where; band without him computable while he is present; nights absorb leaning into own stress; felt face is the need-free posture (bitwise exact zero) | ~32M + 22M frozen; $220–780/run, planning $350–1,200 (CK2: $300–1,100 with activator-only gating, $450–1,600 without); 15–40 ms per 100-ms tick (CK2: only with that repair), ≤ 0.7 GB day | CK1, CK2 | — (CK1: close second) | none (CK1: composure erases rather than hides → redistribute to breath and visceral patches; leaning mapped to facial mirroring → answer-weighted supports; protest/flattening order not derived; no habituation; three snippets fail; refractory fixed; CK2: per-tick re-solves 6–75 iterations → gate non-stiff species only; first-order band misreads 3/12 → exact band or check; K-reach (can the skin make Seamless faces); leaning unchecked before living; 10 Hz loses fast face) |
| Kx2 | In3 × H6 | the Grieving Base: per seat a knowing answer model (never fades) and a felt twin (read by nothing, relaxes only when overdue); mourning moves bond mass only when he is overdue (return hazard); nightly exact transplant of part of his answer model into her self model, which seeds every new bond; fixed Seamless snippet pool from the first call | ~107M + 42M frozen; $170–330/run ($340–650 with contingency); 1.0–1.7 GB, 7–14 ms | CK1, CK3 | — | none (CK3: transfer gain 0.004 nats below own bar 0.01; carried secure model meets new bond after 0 events → carry precision only; knowing conserved only at the instant → snapshot at loss; hurt load sized by deficit; CI3's two In3 objections unanswered; §7(e) by construction; bond routes on while sated; CK1: curiosity inside safe-haven term lowers exploration (reverse of Ainsworth) → remove; transference not keyed on resemblance; still face unavailable after 10 min; answer windows only at her boundaries; death by news cannot start mourning) |
| Kx3 | H3 × H5 | Folded Vortices: conserved vortex flow carries the present; folds lift structures into ordered piles (no motion or decay), return whole at the same radius and a free angle (ledger exact); later overlapping folds block earlier releases; size-blind count; returns meet the present (repaired or re-lived); need seeking folded away at satiation and annihilated nightly | ~28.5M; $505–750/run, $650–1,050 with restarts (CK2: $650–1,300); 6–14 ms per 40-ms frame fused, 0.45–0.75 GB (CK2: unfused does not fit) | CK2, CK3 | — (CK2: close second) | none (CK3: order exact only by hard gate, soft training form releases 18–29 % out of order; fold probability depends on size (small vortices linger); 24-h pin; compare with a content-keyed stack; CK2: hard mask on soft occupancy; fold decisions learned only from returns within ~16 s → credit at return; Metal kernel gate before training; training piles shallow vs live; straight-through through chaotic flow; time-shuffled need arm) |

**Shared findings (round K):** hurt must be sized by relationship depth, never the current deficit (Kn1, Kn3, Kx2; CK3); exact-zero tests across deficit histories, with deterministic kernels, same-shape twins and an fp64 reference (CK3, CK2); need-free efference copy for her own displays (Kn1, Kn2); liveness revised only on positive evidence of a recording, so a still or withdrawn partner stays live (Kn2, Kx2; CK1); saturating deficits and a stated course for a lost bond (Kn2, Kn3; CK1); trust must not raise entrainment and contagion together (Kn2, Kx1; CK1); answers gate, not amount (Kn1); act-residual attribution on Seamless (Kn1, Kx1; CK2); time-shuffled need arm (Kn1, Kx3); credit beyond the training window for slow writes and folds (Kn1, Kx3; CK2); central claims checked before the main run. Three snippets from the first call: only Kx2 passes; its fixed Seamless pool is the repair for the other five.

**New operator questions (round K, recorded, undecided):** rPPG of him (Kn2); visible breathing on the avatar (Kn2); may the lung decide when she speaks (Kn2); his uptake as an answer under s_ans (Kn3); may lessening novelty lower the bond (Kn3); burst refractory innate or copy limit (Kx1); may a deleted episode's stress stay in her face (Kx1); believe a death she is told about (Kx2); resemblance-keyed transference (Kx2); a present unresponsive partner always live (all). Decided by construction, to restore as switches: §7(e) (Kn3, Kx2); guests' templates (Kn1, Kn2, Kn3, Kx3); own.time (Kn1, Kn2); the refractory (Kx1).
