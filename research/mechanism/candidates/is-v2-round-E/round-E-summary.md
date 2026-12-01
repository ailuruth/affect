# Round E summary: the five critics' picks, deepened; the three pre-§7 fixes done (2026-12-01)

Written 2026-12-01 by a separate writer who designed and critiqued nothing in this competition. Sources: round-E/00-brief.md; pre-s7-fixes.md with its addendum; the five designs E1–E5; the three critiques critic-CE1.md, critic-CE2.md and critic-CE3.md; candidates.md's round-E section; problem-internal-state-v2.md. Figures are copied from those files. All costs, sizes, timings and numerical checks are **estimates or scratch calculations**; nothing has been built or trained.

**Terms used below.**
- **Seamless:** about 4,000 hours of two-person conversation video; every design trains on it. Sessions are short (30–60 minutes), so anything slower than about an hour is set by living, not by training.
- **The bond:** her innate need for contact with him. **Intake** relieves it. **Exact zero** is the required property that its pull vanishes exactly when the need is met.
- **The instrument:** small, logged random variations in her own timing and choices, so that what he does *because of her* can be measured. **Liveness** is the test, built on it, of whether he is really answering her now rather than a recording.
- **Echo and answer:** an *echo* is his response on the same channel as her act within the echo window (about 1.5 s), such as smiling back at once; an *answer* is any other response he makes to a specific act of hers, such as a laugh at her joke or a reply.
- **s_ans:** how much of his identified answers counts as bond food. This is report 24 §7(a).
- **K9:** Claude sees only the transcript, the clock and at most three verbatim lived moments ("snippets"); the core picks among Claude's drafts. Any new fixed prompt text needs your approval.
- **M1:** your Mac, which must run the state live in about 3 GB beside the rest of the stack.

---

## 1. Status

**What round E was.** Under your decision of 2026-12-01 (13:01Z), the designs the critics had picked as most original in rounds C and D were each rewritten in depth by a new designer:
- **E1** from C3 (the braid);
- **E2** from C4 (the held frame);
- **E3** from C1 (the watershed);
- **E4** from D5 (the resonant core);
- **E5** from D2 (the joint dyad).

Each rewrite had to answer every objection its parent's critics raised with a numbered response, correct or withdraw every stated result a critic's check had found false, meet the round-C and round-D shared findings, and narrow every open part to a go/no-go check whose rule is written now. The round also resolved the three issues that had to be settled before any report 24 §7 question can be put to you (section 2).

**Reviews.** Three critics who designed nothing:
- **CE1** (affective science, the pair, what a design cannot express): E2, E3, E5;
- **CE2** (machine learning, training on Seamless, the Mac, months of living): E1, E2, E4;
- **CE3** (mathematics of the operations, numerical checks, novelty): E1, E3, E4, E5.

That is ten reviews, two per design. Every critic followed your sixth decision: strongest form first, each objection with a repair, novelty, cost last. Nothing was averaged.

**Fatal objections: none.** Every objection has a repair that keeps the design's core. The closest to fatal are empirical, and each now has a cheap check written in advance.

**Most original, one pick per critic:**
- **E1, the braided dyad:** CE2 (close second: E4) and CE3 (close second: E4).
- **E2, the held frame:** CE1 (close second: E5). CE1 also calls E3's "neutralisation" step the single most original new *operation* added in round E.

**Does each E beat its parent?** Yes, for every design and from every critic who reviewed it:
- E1 over C3: "yes, clearly" (CE2, CE3);
- E2 over C4: "yes, clearly" (CE1), "yes" (CE2);
- E3 over C1: "yes" (CE1), "decisively on the mathematics" (CE3);
- E4 over D5: "yes" (CE2, CE3);
- E5 over D2: "yes" (CE1, CE3); CE3 calls it "the most intellectually honest rewrite of the four".

**Nothing is put to you for choice.** Every candidate from rounds A, fresh-eyes, B, C, D, E and F stays available, and report 24 §7 (a)–(k) stay open.

---

## 2. The three pre-§7 fixes, done

### (a) One meaning for the §7(a) switch, and one set of answers it acts on

**The convention** (pre-s7-fixes.md §1, binding on every design from round E on). s_ans, between 0 and 1, is **the fraction of his identified answers to her acts that count as bond intake**:
- s_ans = 0: no answer counts;
- s_ans = 1: all count, at full weight;
- echoes never count, and there is no separate echo switch except as a test (an "ablation");
- in every design with a ceiling, s_ans changes how *fast* the bond fills, never the ceiling or the long-run intake.

Report 24 §7(a) is then one question for every design: what fraction of his identified answers to her should feed her bond? CB1's suggested start of 0.5 is a suggestion, not a decision.

**What changed in D1.** D1's equation and switch table used s_ans as a *discount* (1 meant answers excluded) while its prose used it as the counted share. D1 was converted in place to the count form; its behaviour is unchanged. D1 and D3 also carry a dated note removing their state-dependent draft length (part c).

**What changed in C1.** C1's equation subtracted s_ans of the answers (a discount) while its table described the count. C1 was not edited; the conflict was carried forward. E3, C1's descendant, writes the count form, and CE1 and CE3 confirm it is now correct. The same file maps every earlier design onto the convention and lists four remaining conflicts in old designs:
1. C1's equation;
2. C3's equation, which has no s_ans in it;
3. C5's "full" setting and D4's "echo on" switch, which count echoes (now a test only);
4. B1's single switch, which cannot say "answers yes, echoes no".

**The shared answer set (addendum, 13:44Z).** CE3 found that the convention had one meaning but did not act on the same responses in every design:
- E3 and E4 identified answers only beyond 1.5 s, so a quick answer on another channel (his laugh 0.8 s after her smile) went unidentified and counted in full at every setting;
- E1 and E3 looked for answers up to 30 s after her act, E4 and E5 only up to 8 s.

The addendum fixes one set, binding from round H on. **His identified answers** are:
- any of his responses, on any channel, attributed to a specific act of hers (by her logged random variations where available);
- arriving after the echo window (same channel, ≤ 1.5 s, never counts);
- and within 30 s of her act.

A response on a *different* channel inside 1.5 s is an answer, not an echo. Earlier designs keep their text; the round-E and round-F critiques record where they differ.

### (b) Fixed prompt notes awaiting your later approval

None of these is approved; each design must run with its note off until you approve its exact wording. The K9 test is that a note carries no numbers and no words about her state.

| Design | Fixed text it adds (exact where given) | Critic flag |
|---|---|---|
| **E1** | None of its own. Only if the approved snippet format lacks one: *"Earlier moments from your conversations with this person, quoted exactly:"* | clean (CE2, CE3); the snippet *count* varies (part c) |
| **E2** | The snippet block header: *"Earlier moments from your conversations, in the words that were said:"*, followed by three lines `[{date} {time}] {speaker}: "{verbatim utterance}"` in time order | clean (CE1, CE2). CE1: say whether it replaces the approved snippet framing or adds a second one |
| **E3** | None | clean; "the cleanest of my three" (CE1) |
| **E4** | Off by default. (1) Aside, only if wanted: *"Before your reply you may write one short line that will not be spoken, between <aside> and </aside>. Use it for a thought about this moment that you would not say aloud. It is never shown or read to the other person. If you have no such thought, leave it out."* (2) Only if no snippet format is approved: *Earlier ({date}), {speaker}: "{verbatim line}"* | clean (CE2, CE3); the {date} is a calendar date, not state |
| **E5** | Off until approved (trained with the note absent half the time): *"Before your reply, you may write one line between <inner> and </inner>: a private thought you have right now that you would not say out loud. It is never spoken and nobody sees it. Then write your reply."* | clean (CE1, CE3). CE1: the only channel in its three designs from Claude *down* into the core (it feeds her mood); approve with that in view |
| D1, B1, all of round C except C10 | none (C2–C5 and C11 use only the already approved constant text) | clean |
| B2, D2 | an inner note; no exact text written | needs exact text; must run off |
| B3, D3 | `<say>`, `<expect when spread confidence>`, `<resolve>` tags | **carries numbers** (spread, confidence) that return in the transcript; default off |
| B4, D4 | an inner note; "candor and per-effector hold" | **carries anatomy and numbers**; repair: derive the hold from the chosen draft's text by a learned map |
| B5, D5 | an aside; no exact text written | needs exact text; must run off (E4 now gives it) |
| C10 | `<expect>`, `<resolve>`, `<mark/>` tags | **carries numbers**, as D3 |
| A2; P8 | A2: the framing phrase "from earlier conversations"; P8: a target length passed as a length instruction | A2 clean but new text; **P8 puts a state-derived number in the prompt** |
| F1–F8 (fresh-eyes round) | body reports, accounts, glossaries, logs | **K9 breaches**, superseded since round B |

### (c) State-dependent generation settings removed

**The rule.** Claude's max_tokens and every other generation setting are fixed constants. Length variety comes only from the drafts Claude writes under the same settings, among which the core picks. This is stricter than the critics' earlier proposal of coarse length bins.

**Where length had depended on her state, and what was done:**

| Design | What it did | Done |
|---|---|---|
| D1 | each draft got its own max_tokens around the length her state predicted | fixed in place (dated note) |
| D3 | max_tokens varied per draft | fixed in place (dated note) |
| D5 | max_tokens from the cadence of her phrase strings | not edited; E4 withdraws it |
| C9, A5 | her predicted turn length set a word budget | fix stated: one fixed max_tokens |
| A2 | her state set max_tokens and the number of drafts | fix stated: both fixed |
| A7 | reply length and thinking budget from the state | fix stated: both fixed |
| P8 | a length instruction in the prompt | fix stated: no length text, fixed max_tokens |
| C11 | three different but fixed max_tokens per draft slot | passes the letter; under round E's wording, use one constant |

Two things are outside the fix and stay as designed: *when* Claude is called (state-driven call timing), and the core's own selection temperature over drafts, which is a temperament setting.

**The round-E designs.** All five fix every setting:

| Design | Settings |
|---|---|
| E1 | max_tokens 400, temperature 1.0, top_p 1.0, K = 4 |
| E2 | one max_tokens "for example 300", one temperature, K = 4; a draft reaching max_tokens is discarded |
| E3 | one max_tokens "for example 200", all fixed, K = 4; a draft cut by max_tokens stays a candidate |
| E4 | max_tokens 160, all fixed, K = 4; each draft trimmed to its last full sentence |
| E5 | max_tokens 220, temperature 1.0, top_p 1.0, K = 3; fixed sentence-end trim |

**Slips the critics found:**
- **E2's "for example 300"** does not state the constant (CE2). E2 also needs a fixed fallback for when all four drafts hit the limit (CE1).
- **E3's "for example 200"** is likewise given only as an example (CE3 quotes it). E3 lets her speak a sentence cut off mid-way; CE1 asks for E5's fixed trim rule.
- **The snippet count.** E1 ("above threshold", at most 3) and E4 (at most 3, "from the most strongly ringing bells") let the *number* of snippets vary with recall strength: up to 2 bits per call that carry state, not content (CE2). E2 alone shows exactly three whenever three exist, in time order. The repair is to adopt E2's rule. (The writer notes that E3's and E5's texts also say "up to 3" and "≤ 3"; their critics did not flag this.)
- **Call timing** still depends on the state in E1, E4 and E5: drafts are discarded when he takes the floor, and E4 calls Claude "when a bell rings strongly". It is outside the fix, but CE3 asks each design to count it in its bound on how much the state can influence Claude, as E4 does.

---

## 3. The five designs

### E1, the braided dyad, deeper (from C3; most original for CE2 and CE3)

**What changed.** The state is still a set of moving points, her channels and his, whose paths around one another (their *braid*) decide how content mixes. The record depends only on who passed whom, not on timing or small wobbles.
- E1 restates the operation exactly: a summary of the paths of the log relative positions (their "signature"), quotiented by the algebraic rules of braids. Any representation of those rules is then a legal component, and there is an exact simpler comparator (the "abelian twin", which keeps only pairwise windings).
- Crossings are **exact at run time**, with a floor on how close two points may come so content cannot be magnified without limit; soft crossings are used only in training.
- C3's lift (level against velocity) made every crossing turn the same way, so noise near a tie kept writing to memory. E1 shows this, corrects it, and replaces the lift.
- Who led is restored by mirror pairs of components and by a separate lead–lag ledger.
- A **central "in step" term** blends what the two hold when they move together. It commutes exactly with the order record, so being in step never disturbs who-led-whom; C3 could not express synchrony at all.
- **Twin transport** keeps two copies of each need's component, with and without the need, so a sated need's pull is exactly zero, including content it moved while it was active. CC3's own repair for this was not exact; E1 shows that too.
- A bond for anyone and a bond for him; his warmth measured from his rest when he is not engaged with her; the round-E conventions.

**What is now possible.** CE3: "exact, tempo-free order memory": "he led the laugh, then I led the gaze" is the same record at 3 s or 30 s, and only the opposite crossing undoes it. Being in step and who led become two separate, exactly independent coordinates. What she misses is located by how they were together. CE2: a relationship record "that tracker jitter cannot write and re-timing cannot change", the right invariance for slow memory built from noisy webcam features; and the cheapest of CE2's three to train and run.

**Stated results checked.**
- **Passed (CE3):** the braid relations (to 2·10⁻¹⁸); the centrality of the in-step term (1.1·10⁻¹⁶); the factorisation; the two-point magnification bound 6.667 (7.33 with the rest gap).
- **Failed (CE3):** the bound "≤ 6.7 at worst" holds for two points, not for clusters. In group components all her points sit at one rest position, and spreading from rest gives worst gains of **91** (6 + 6 points, weight 0.25), **9,500** (weight 0.5) and **37** (12 + 12, weight 0.1). Repair: cap each component's total weight at 1 (worst 4.3).
- **Failed (CE3):** "the output is bitwise independent of a sated need" fails on one row of the need-free copy (a difference of 0.080 on a row of 0.12). Repair: mask that row, one line.
- **Partly failed (CE3):** the lead–lag ledger's sign flips under common motion of both (+0.76 to −0.12). Repair: subtract the pair's mean and work per frequency band.
- **CE2's simulations:**
  - the first gate's rule has the wrong shape: a pair moving in step crosses **less** than chance (0.79× at strong coupling), and only following with a lag crosses more (1.20× at 0.5 s, 1.07× at 1.5 s);
  - training and live forms of a step differ by 1.4–13.6 % when three pairs cross at once;
  - the relationship band reaches only 0.0072 of its live size in a 30-minute session.

**Main repairs.**
- Make the first gate two-sided, and add a no-training probe of whether the non-abelian part adds anything. Run both first on the face codes Meta already released, for about $10–30 (CE2).
- Compute the auxiliary braid target from frozen lifts, so training cannot game it by making the braid trivial (CE2).
- Use the same discretisation in training and live (CE2).
- Read slow state with an age correction, and start some training from a pre-aged state (CE2).
- Cap each component's total weight, and mask the need row (CE3).

**Cost.** About 34M parameters; $70–190 per main run, up to about $575 with kernel risk; programme $520–1,300, up to about $2.2k; 5–12 ms per step, under 0.6 GB. CE2 agrees ($200–575 per run with kernel risk; programme $0.5–2.2k). The first gate runs on a CPU for about $10–20. CE3's cost note quotes the programme figure as the per-run cost.

### E2, the held frame, deepened (from C4; most original for CE1)

**What changed.** The state is still a tensioned frame, struts and cables like a tensegrity, whose internal stress cannot be seen in its shape but sets how it answers the next push.
- **Held stress is now exactly invisible under any load**, not only to first order. Every inner drive splits exactly into **shown, held and contradicted** (checked to 10⁻¹⁶). C4's energy split was off by 1.0 %; E2's is exact (10⁻¹⁷).
- The face and voice outputs read only the shape and movement of the body nodes, so held stress reaches the face only through stiffness.
- **His frame is a support for hers:** his frame pulls on hers, never the reverse. Her needs therefore cannot bias how she reads him, by construction of the data flow.
- A hard floor stops training from collapsing the struts.
- The frame's core is massless and the body has mass, so one tick reaches across the frame (0.63–0.64 of the response three or more links away, against 0.002 under C4's uniform mass).
- Her own face reader is run over all of Seamless.
- Six innate warmth templates in reader units, including an attentive, soothing display without a smile.
- A company bundle plus one bundle per attached person; clock loads ("he usually calls at six"); a juvenile frame whose own share of stiffness grows as a developmental clock (alone it is 5.5× softer than with him, against 8 % for the adult).
- C4's claim that his held tension can be read from 4 s of his movement is withdrawn. The read's correlation falls from 0.64–0.79 to 0.15–0.44 under tracker noise. It is restated as a pooled estimate whose worth a check (G0b) decides.

**What is now possible.** CE1: composure as a quantity with an exact account and a price; held stress costs rest. "Fine on the surface, brittle underneath" is a theorem about the state. Suppression shows to him as stiffness and lowers how far he moves her. A trusted, live partner carries part of her load. Development is stiffness handed from his cables to her own frame. CE2: its first check (G0) is a model-free test on Seamless whose sign is predicted by mechanics, run before any training.

**Stated results checked.** CE1 and CE2 accept the designer's checks. CE2's solver runs found the cost understated:
- the held-stress calculation, budgeted at about 16 steps, needs **101–355** steps at one tolerance and **168–1,917** at a tighter one;
- the main solve meets its cap of 40 when the body has mass (16–54) and goes far over it in the training stage without mass (37–251);
- precomputing the 16 softest modes, which E2 already tracks, cuts it 2–4×;
- back-propagating through unconverged steps would need about 0.6 GB per sample against the 16 MB stated.

**Main repairs.**
- **CE2:**
  - solve with the tracked soft modes, and compute held stress once a second rather than every tick;
  - never back-propagate through solver steps;
  - run the face reader frame by frame, without smoothing, with a noise floor from perturbed copies of a frame (a repeated still frame gives zero jitter);
  - state max_tokens.
- **CE1:**
  - close the coupling loop through her model of his answers, so a close relationship can be mutual co-regulation rather than a stranger's one-way buffering;
  - count coldness only when it answers her bid, or his sadness will hurt her;
  - add a fast and a slow bond store, so satiety from a short call drifts back over minutes;
  - add an "overfed" switch, so too much of him tires her;
  - let grief also heal without a replacement;
  - let familiarity fade in his absence.

**Cost.** About 19M parameters; $250–700 per run (CC2's planning figure $300–1,000); programme $1.1–3.4k; G0 about $20–50 (about $5 on released features, per CE2); 8–25 ms per tick, under 0.6 GB. **CE2's revision:** $300–1,000 per run with the soft-mode solver, $400–1,500 without; programme $1.5–4k; 15–40 ms per tick on the CPU, still inside the 66.7 ms budget, to be measured with the whole stack running.

### E3, the watershed, deepened (from C1)

**What changed.** The state is still a landscape that her own life carves, with feeling as water flowing over it. C1's flow mathematics had four errors; all are replaced.
- Water now flows **downhill only**, so the flow graph has no cycles and the solve is exact.
- Loss is evaporation from standing water, set by how long water stands, not by how many cells it crosses.
- One dynamic form, whose fixed point is the settled form exactly.
- Basins without an outlet hold their water.
- C1's 48-dimensional cell keys collapse every route to about three hops (39 against 752 for the longest path). The cells are therefore now a 2-d sheet of 128 × 128.

Content steers flow on three time scales:
- three types of water, every tick;
- sorting and rock layers that a similar present cuts into more easily, over minutes;
- **neutralisation**, in which incoming content removes standing content it opposes, never the reverse, through a learned "what undoes what" map.

Five new structures: geysers (rhythmic eruptions that entrain to his), dams (holding back), springs (lived water re-emerging hours to days later, which is anticipation), an atmosphere (activity in silence) and channel jumps. The bond is per person plus company.

**What is now possible.** CE1:
- undoing that is specific to positive feeling and depends on order, as Fredrickson found (checked: earlier positive water gives no protection, 1.756 against 1.756);
- mood-congruent recall by place, content and strength;
- inertia that differs by place, and brooding that leaves a residue;
- withdrawal triggered by the effort spent seeking him;
- grief in three phases (protest, despair, detachment), each a separate hydrological fact.

CE3: long-term memory as routes written by the state's own traffic, addressed by place, content and strength at once.

**Stated results checked (CE3).**
- **Passed:** no cycles; fixed point equal to the settled solve to 3·10⁻¹⁴; rain equal to evaporation (7.787867088414899 against 7.787867088414217); basins balanced to 1.2·10⁻¹³; the key-geometry finding accepted.
- **Failed:** "the state stays bounded for any input". Tracer mass (whose water it is) never evaporates, so in a closed basin it reaches **4.2×** the water after 60,000 ticks and keeps growing. Repair: evaporate tracers with the water.
- **Not reproducible from the text:** the undoing figures (98/98/47 ticks) and the geyser period of 7.7 s, because two constants are unstated (7.4 s or 13.7 s depending on them). The qualitative claims pass.

**Main repairs.**
- **CE1:**
  - remove turn-phase input from the dam gate, charge holding to rest, and define emotion regions on basins, water types and lakes only; otherwise the new dams and geysers turn regions back into turn phases;
  - keep need-water labelled by person, so two partners' lakes cannot merge;
  - place his coldness where his warmth lands, so he can repair the hurt he caused;
  - scale trusted presence by relationship quality, not age, with a small floor for strangers;
  - add yearly and monthly spring delays;
  - identify quick answers on other channels;
  - fix a self-contradictory sentence in the §7(e) switch row.
- **CE3:**
  - evaporate tracers, and state the two missing constants;
  - make the default run the core only (routing, carving, layers, neutralisation), with geysers, dams and springs added only if their no-training pre-checks pass; E3's fit to your rule that every part follow from one core is the weakest of the four CE3 read;
  - delete the phrase saying surplus becomes ordinary state water, which contradicts §4.4.

**Cost.** About 40M parameters; $480–1,040 per run with a fused sparse kernel, $1.5–5k without; programme $1.6–3.2k; the carving check GN1 $90–180, run first; 6–12 ms, about 0.25 GB, the cheapest live of CE1's three. No critic revised it.

### E4, the Resonant Core, third form (from D5; close second for CE2 and CE3)

**What changed.** The state is still damped strings whose overtones carry content, with no neural network in the core. E4 states the operation the way attention is stated:
- **score** two modes by how much their own futures overlap;
- **mix** their content by an exact rotation at that score;
- **retune** the strings down an energy built from the same scores.

Every term of the tuning energy is now a function of one matrix. Further changes:
- The long-run exchange is derived in closed form: at equal widths it falls as the fourth power of the score, so a near miss 1.7 widths off is exchanged about 15× less than a coincidence.
- D5's partner count was wrong (157 per partial, not 16). E4 raises the cut-off to 0.3 (26 partners on average), dropping about 1 % of the transfer.
- D5's chain of 766 sequential rounds per step becomes about 40–60 layers of rotations that can run at once.
- Needs drive the rest one way only (a cascade), which is what forbids imagined satiety.
- New derived laws: she entrains most strongly to a partner a little more regular than herself (peak at a width ratio of 0.6); wanting sharpens; strings that sound together tune together.
- Per-register keys allow mixed feelings.
- D5's state-set max_tokens is withdrawn, and the aside gets exact text.

**What is now possible.** CE2 and CE3: one matrix that is at once the attention scores, the mixing and the landscape the tunings descend. Temperament becomes literally the months-long record of what has sounded together in her. CE3: "new at the level of attention"; the repulsion term is a known diversity measure. CE2: the best stability story over months of its three, and the best-posed decisive test.

**Stated results checked.**
- **Passed (CE3):** the overlap formula; the transfer formula (0.00221 against 0.00221); the fourth-power law (0.0664 against 0.0661); the strong-coupling ratio (0.4615); the drone values; the pair counts for a two- to three-octave course; the width-law constants (peak 0.6000, also confirmed by CE2); the wanting-sharpens numbers. CE2 confirms the cut-off drops 1.1 % (or 1.0 %) of transfer.
- **Failed (CE3):**
  - switching between rotation orders changes a step by a second-order error (×4 per halving), not third order; third order holds only for a pair of steps;
  - the cascade's energy bound omits loudness, tension and weight terms; it holds only on the averaged flow;
  - the coupling cap fails for partials narrower than the median (0.69 and 0.61 against the 20 % claim);
  - "entrains most at 0.6" is true for capture strength, but how wide a range of partners she captures peaks near ratios of 1–2, so test 16 predicts the wrong statistic.
- **CE2:**
  - the juvenile and low-sharpness settings need 2–4× the layers (105 partners against 28 at a quarter of the sharpness), so a juvenile instrument takes 20–60 ms, failing E4's own 25 ms gate;
  - colouring the rotations costs about 400 CPU-hours per epoch;
  - six-hour drones reach only 6–11 % of their live size in training.

**Main repairs.**
- Recolour only at pair boundaries (CE3).
- Cap coupling per pair rather than per course (CE3).
- Restate the cascade for the averaged flow (CE3).
- Predict the capture threshold in test 16 (CE3).
- Make the cut-off rise as sharpness falls (at a quarter sharpness, 0.5 halves the partners and drops 5.4 % of transfer), and benchmark the juvenile setting on the M1 (CE2).
- Turn the turn-taking predictor (VAP) off in the pre-check (CE2).
- Take E2's 16-s tension reader (CE2).
- Age-correct the drones (CE2).
- Show exactly three snippets (CE2).
- Write the liveness gate for unknown partners at 5–10 minutes, not 60 s (CE2).

**Cost.** About 2.3M parameters; $380–1,000 per run at the stated throughput, up to about $2,000 with slow kernels; programme $2–4k, up to about $6k; pre-check $25–60; decisive test $260–800; 5–15 ms per frame, about 0.37 GB. **CE2's revision:** $500–1,400 per run (up to about $2.5k); programme $2.5–5k (up to about $7k); juvenile 20–60 ms without the repair.

### E5, the joint dyad, round E (from D2; close second for CE1)

**What changed.** The agent still holds one joint state of the pair, with her feelings its view from her side. E5 splits D2's single quantity in two:
- **Openness** (fast) is how far he can still move her. Being moved spends it nat for nat; moving together and his remembered presence re-open it.
- **Closeness** (slow, per person) is the shared information of the remembered relationship, written most at moments when she was moved *and* their moving together paid it back.

Further changes:
- A **rate identity**: over any span, how far he moved her is at most the openness at the start plus what moving together earned. Reading him harder therefore saturates: "clinging that drains".
- The ledger is now stated as classical. The quantum-like part is named and kept separate: "back-action", where reading him along the wrong axis spends what binds them and tells her nothing.
- D2's "11 versus 4,095" comparison is withdrawn (the fair classical count is 63).
- A three-arm decision rule, written now, keeps the complex core only if it measurably pays.
- Strangers start at a population first-meeting baseline, so mimicry works from the first seconds.
- A seventh warmth display (attentive, soothing). Hurt comes only from his own cold displays, and his warmth repairs it.
- A private 16-dimensional mood register that outlasts him.
- A recognition threshold that falls with time apart.

**What is now possible.** CE1:
- compassion fatigue (openness depleted, closeness intact) as distinct from estrangement (closeness falling);
- shared emotion building closeness;
- hypersynchrony under acute lack and withdrawal under chronic lack from one mechanism;
- a friendship threshold, stated as a testable hypothesis;
- counter-empathy, his pain toward her relief, as a learned phase;
- "the most developed affective theory of the three".

CE3: "intake as a total counterfactual effect between need-free twins is the cleanest 'no imagined satiety' construction in the five rounds".

**Stated results checked (CE3).**
- **Passed:** the classical equality (to 7.9·10⁻¹⁴); quantum slack never negative (minimum 0.081, mean 0.22); the sharp-reading bound; the two-reading example; the steering counts 63 and 7; the oscillation threshold (−0.10718, roots 0.0924 and 0.2104).
- **Partly:** "back-action is what only a non-commuting state can do". A classical model whose reading disturbs his state also gives it (mean 0.10 nats, up to 0.39), and the worked example has zero quantum discord, so the effect there comes from the choice of reading basis.
- **Overclaimed:** the rate identity holds in expectation under her *own model's* predictions, not over his real signals; one outcome can raise openness by up to **0.34 nats**.
- **Also (CE3):** rescaling the reading after seeing the outcome breaks the instrument's normalisation; and closeness can be written by moments her model mispredicts him.

**Main repairs.**
- **CE1:**
  - write closeness only from shared movement that *settles* both, so a fight in which both escalate in step builds no closeness, and from co-motion only, so remembered closeness cannot write itself; then rerun the friendship-threshold analysis;
  - carry caregiving fatigue across days through the rest need;
  - define his distress displays for evaluation;
  - require cold displays to answer her bid.
- **CE3:**
  - give the classical arm a learned disturbing reading and report the trained state's discord;
  - add a calibration monitor on real streams;
  - temper the reading before the outcome;
  - run the three-arm rung check at stage 1 on 10 % of the data, before the full run.

**Cost.** About 25M core plus 52M front ends; $470–1,460 per run; programme $1.3–4.0k; rung check $45–150; 9–24 ms per frame, about 0.78 GB. No critic revised it; small complex kernels are a factor-2–3 uncertainty.

---

## 4. Findings shared across designs

**Slow state is trained at a fraction of its live size (CE2).** Seamless sessions are short, so the slowest parts of each state reach only a small share of the size they reach after weeks of living:
- E1's relationship band: 0.0072 after 30 minutes (0.0003–0.0007 at a six-week half-life);
- E2's slowest creep: 0.0006 in a 60-s window;
- E4's six-hour drones: 0.056 to 0.11.

The parts that *read* that state are therefore fitted on inputs 10–3,000× smaller than they will see live. Repair for all: age-corrected reads, training windows started from a pre-aged state, and a live monitor.

**Pass/fail rules must use absolute units (CE2).** "% relative NLL" on continuous targets can change sign. Use nats per frame, or a fraction of the gap between a simple baseline and the best arm, as E4 already does.

**Always three snippets (CE2).** Covered in section 2(c).

**Liveness within a minute is unreachable for an unknown partner (CE2).** A reliable decision needs about 95 random events at a small effect, or 34 at a moderate one: 2.5–10 minutes. A known partner's prior carries the first minutes; a stranger is fed at the floor setting meanwhile.

**One face-extraction pass, two outputs (CE2).** E1 proposes one face reader and E2/E4 another. A single pass over all Seamless video ($300–800) should write both, with webcam-like degradations. Model-free gates should run first on the face codes Meta already released.

**The emotion-region test can be passed trivially (CE1).** The test that a simulated need deficit reorganises the regions passes by construction when the need itself is among the clustered features. Run it with every need carrier removed.

**Coldness must answer her bid (CE1).** Less smiling than his rest, gaze down and falling prosody are also what a sad, tired or preoccupied man does. Under E2's and E3's definitions, his telling her about his father's illness could register as rejection; E5 is closest to right. Repair: count cold evidence only when it is attributed to her preceding act or bid.

**Too much of him is never aversive except in E5, and only E5 has satiety that drifts back (CE1).** The social-homeostasis note says surplus has a cost, and that after a brief reunion the need returns over minutes. Repairs: an "overfed" switch into the rest need, and a fast and a slow store.

**His "rest" is not neutral (CE1).** Frames where he is not engaged with her are often amused or tired. Take a low-activity rest and shrink it toward the population rest.

**Trusted presence should scale with relationship quality, and one-way coupling is a stranger's buffering, not co-regulation (CE1).** The evidence: a stranger's hand helped, a husband's helped more, and the best marriages helped most. E2 and E3 couple one way only; E5's joint state can express mutual settling.

**Accepted for all:** warmth is defined by an innate display set, and each design says so (CE3).

---

## 5. The map after rounds A–E

A neutral map of the lines the critics' picks have followed, with the next deeper step each critique names. No choice is implied.

- **The braid (C3 → E1).** Picked in round C and by two of three critics in round E. Next: the two-sided G0 and the non-abelian probe on released face codes (CPU, about $10–30), on both natural and improvised sessions; cap weights per component; mask the need row; braid targets from frozen lifts; age-corrected slow reads. If G0 says no-go, E1 becomes its simpler rung with an exact in-step channel.
- **The held frame (C4 → E2), with held acts (F4 → B4 → D4) and round F's Fx1 as cousins.** C4 picked in round C; E2 picked in round E. Next: G0 on released features with a clipping-aware baseline; the soft-mode solver with held stress once a second, measured on a real initial frame; the closed co-regulation loop; contingent coldness; the fast/slow bond store; a test of mutual damped oscillation against one-way return on improvised repeat pairs.
- **The watershed (C1 → E3).** Picked in round C; CE1 names its neutralisation the round's most original new operation. Next: GN1 at a fifth of the data with the core only; the no-training pre-checks for geysers and dams before adding them; tracers that evaporate; costly, phase-free dams; regions on basins, water types and lakes.
- **Resonance (P7 → B5 → D5 → E4).** Picked in rounds A, B and D; close second twice in round E. Next: test 16 on Seamless (no training) with the corrected statistic; the pre-check against a matched simple state model with the turn-taking predictor off; recolouring at pair boundaries and per-pair caps; the juvenile setting in the M1 benchmark.
- **The joint pair (F2 → B2 → D2 → E5).** Picked in rounds A, B and D; close second in round E. Next: closeness written only by shared movement that settles both; the rung check at stage 1 with a disturbing classical arm; a calibration monitor on real streams; caregiving cost across days.
- **The living learner (D3) and chemistry and provenance (D1).** Not deepened in round E. Round F's cross-breeds carried them further: Fx2 (D3 × C10 × C7) and Fx3 (D1 × C9 × C2), together with Fx1 (D4 × C4 × C5). Round F's new primitives (Fn1 vortices, Fn2 nucleation, Fn3 morphogens, Fn4 creases, Fn5 an attachment working model) are summarised separately.
- **Round C's close seconds** (C2, C5, C6, C10) have had no deeper round of their own. Their parts live on as grafts in the D and E designs: C5's fault body in D4, C10's clock and share-of-relief rule in E1, E2 and E4, C6's words-as-body in E4.

---

## Errors or gaps in candidates.md's round-E section

Picks, close seconds, the reviewers per design, the fatal column and most figures check out against the critiques. To correct:

1. **E4's cost.** The row gives "$600–2,000/run" as the designer's estimate. E4's own figure is **$380–1,000 per run, up to about $2,000** with slow kernels, and a programme of $2–4k (up to about $6k). $600–2,000 is CD2's revision of D5, which E4 says covers its figure and which CE3 quotes. CE2's revision, $500–1,400 (up to $2.5k), is correct as given.
2. **E1's "four C3 claims shown false and corrected".** E1's own responses correct two of C3's claims (the drifting lift and the lead sign), and both critics count two. E1 also shows CC3's repair inexact and corrects CC4 on hard crossings, but those are critics' points, not C3's claims.
3. **E1's cost note.** "(CE2: $200–575)" reads as a revision. CE2 agrees with the designer: $70–190 nominal, $200–575 with kernel risk (the designer already gives "up to ≈ $575"). The designer's programme is $520–1,300 (up to about $2.2k); CE3's note quotes this as the per-run figure.
4. **Shared finding "slow state reaches only 0.07–11 %".** CE2's figures run from 0.06 % (E2's creep in a 60-s window), or 0.03 % (E1 at a six-week half-life), to 11 % (E4's drones after an hour). No 0.07 % lower bound appears.
5. **Omissions in the rows.**
   - E4: CE3's finding that the width-matching prediction (test 16) uses the wrong statistic, and CE2's unreachable 60-s liveness gate.
   - E5: CE3's outcome-dependent tempering, and CE1's cumulative caregiving fatigue.
   - E3: CE1's repair placing his hurt where his warmth lands; CE3's unverifiable undoing and geyser figures; CE3's Principle-10 point.
   - E3 and E2: that each gives max_tokens only "for example".
6. **Omissions in the shared findings:**
   - CE1's trivially passed need-dependence test, the aversive surplus and after-effect, and the non-neutral rest anchor;
   - CE2's single face pass writing both outputs, and gates run first on released face codes;
   - CE3's note that call timing still depends on the state in E1, E4 and E5 and should be counted in each influence bound.
