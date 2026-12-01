# Round E summary: the critics' picks deepened; the three pre-§7 fixes done (2026-12-01)

Written 2026-12-01 by a separate writer who designed and critiqued nothing in this competition, from round-E/00-brief.md, pre-s7-fixes.md (with its addendum), the designs E1–E5, critic-CE1.md, critic-CE2.md, critic-CE3.md and candidates.md's round-E section. Figures are copied from those files. All costs, sizes, timings and checks are **estimates or scratch calculations**; nothing has been built or trained.

**Terms.**
- **Seamless:** about 4,000 hours of two-person conversation video; sessions are short, so anything slower than about an hour is set by living.
- **The bond:** her innate need for contact with him; **intake** relieves it; **exact zero** means its pull vanishes exactly when the need is met.
- **The instrument:** small logged random variations in her own timing and choices, so that what he does *because of her* can be measured. **Liveness** is the test, built on it, that he is answering her now rather than playing back.
- **Echo, answer:** an echo is his response on the same channel within about 1.5 s (smiling back at once); an answer is any other response to a specific act of hers (a laugh at her joke, a reply).
- **s_ans:** how much of his identified answers counts as bond food (report 24 §7(a)).
- **K9:** Claude sees only the transcript, the clock and at most three verbatim lived moments ("snippets"); the core picks among Claude's drafts; any new fixed prompt text needs your approval.
- **M1:** your Mac, which must run the state live in about 3 GB.

---

## 1. Status

**What round E was.** Under your decision of 13:01Z, the designs the critics had picked as most original in rounds C and D were rewritten in depth by new designers: **E1** from C3 (the braid), **E2** from C4 (the held frame), **E3** from C1 (the watershed), **E4** from D5 (the resonant core), **E5** from D2 (the joint dyad). Each answered every parent objection by number, corrected or withdrew every result found false, and narrowed each open part to a go/no-go check with its rule written now. The round also settled the three issues that block any report 24 §7 question (section 2).

**Reviews.** Ten, two per design: **CE1** (affective science) on E2, E3, E5; **CE2** (machine learning, the Mac, months of living) on E1, E2, E4; **CE3** (mathematics, checks, novelty) on E1, E3, E4, E5. All followed your sixth decision; nothing was averaged.

**Fatal objections: none.** Every objection has a repair that keeps the core; the nearest to fatal are empirical and each has a cheap check written in advance.

**Most original, one per critic:**
- **E1, the braided dyad:** CE2 and CE3 (close second for both: **E4**).
- **E2, the held frame:** CE1 (close second: **E5**). CE1 also names E3's "neutralisation" the single most original new *operation* of the round.

**Does each E beat its parent?** Yes, from every critic who reviewed it: E1 "clearly" (CE2, CE3); E2 "clearly" (CE1) and "yes" (CE2); E3 "yes" (CE1) and "decisively on the mathematics" (CE3); E4 "yes" (CE2, CE3); E5 "yes" (CE1, CE3; CE3 calls it "the most intellectually honest rewrite of the four").

**Nothing is put to you for choice.** Every candidate from rounds A, fresh-eyes, B, C, D, E and F stays available, and report 24 §7 (a)–(k) stay open.

---

## 2. The three pre-§7 fixes, done

### (a) One meaning for the §7(a) switch, and one answer set

**The convention** (pre-s7-fixes.md §1, binding from round E on): s_ans ∈ [0, 1] is **the fraction of his identified answers to her acts that count as bond intake**. At 0 none count; at 1 all count at full weight. Echoes never count; counting them exists only as a test. Wherever a design has a ceiling, s_ans changes how fast the bond fills, never the ceiling. Report 24 §7(a) is now one question for every design: what fraction of his answers to her should feed her bond?

**D1** wrote s_ans as a discount in its equation and table (1 = answers excluded) but as the counted share in its prose. It was converted in place to the count form; its behaviour is unchanged. **C1** had the same conflict (discount equation, count table). It was not edited; E3, its descendant, writes the count form, which CE1 and CE3 confirm. pre-s7-fixes.md maps every earlier design onto the convention and carries four conflicts in old designs: C1's equation, C3's equation (no s_ans in it), C5's "full" setting and D4's "echo on" switch (both count echoes, now a test only), and B1's single switch.

**The shared answer set (addendum, 13:44Z).** CE3 found the meaning was shared but the responses it acted on were not. E3 and E4 identified answers only after 1.5 s, so a quick answer on another channel (his laugh 0.8 s after her smile) counted in full at every setting; and E1 and E3 looked for answers up to 30 s, E4 and E5 only to 8 s. From round H on, **his identified answers** are his responses on any channel attributed to a specific act of hers, arriving after the echo window (same channel, ≤ 1.5 s) and within 30 s; a different-channel response inside 1.5 s is an answer, not an echo.

### (b) Fixed prompt notes awaiting your later approval

None is approved; every design must run with its note off until you approve exact wording. The K9 test: no numbers, no words about her state.

| Design | Fixed text it adds | Critic flag |
|---|---|---|
| **E1** | none of its own; only if the approved snippet format lacks one: *"Earlier moments from your conversations with this person, quoted exactly:"* | clean (CE2, CE3); snippet *count* varies (c) |
| **E2** | snippet header *"Earlier moments from your conversations, in the words that were said:"* then three lines `[{date} {time}] {speaker}: "{verbatim utterance}"` in time order | clean (CE1, CE2); CE1: say whether it replaces the approved framing or adds a second |
| **E3** | none | clean |
| **E4** | off by default. Aside: *"Before your reply you may write one short line that will not be spoken, between <aside> and </aside>. Use it for a thought about this moment that you would not say aloud. It is never shown or read to the other person. If you have no such thought, leave it out."* Snippet wrapper only if none is approved: *Earlier ({date}), {speaker}: "{verbatim line}"* | clean (CE2, CE3) |
| **E5** | off until approved: *"Before your reply, you may write one line between <inner> and </inner>: a private thought you have right now that you would not say out loud. It is never spoken and nobody sees it. Then write your reply."* | clean (CE1, CE3); CE1: a channel from Claude *down* into her mood, to approve with that in view |
| B2, D2 | inner note; no exact text | needs text; run off |
| B3, D3; C10 | `<expect when spread confidence>`, `<resolve>` (C10 also `<mark/>`) | **carry numbers** (spread, confidence); default off |
| B4, D4 | inner note; "candor and per-effector hold" | **anatomy and numbers**; derive the hold from the draft's text instead |
| B5, D5 | aside; no exact text | needs text (E4 now gives one) |
| P8; F1–F8 | a length instruction; body reports and glossaries | **state in the prompt**; superseded since round B |
| D1, B1, all other round-C designs | none beyond the approved constant text | clean |

### (c) State-dependent generation settings removed

The rule: max_tokens and every other generation setting are fixed constants; length variety comes only from drafts written under one setting, among which the core picks. Fixed in place in **D1** and **D3** (dated notes); **D5**'s cadence-set max_tokens is withdrawn by E4; fixes are stated for C9, A5, A2, A7 and P8; C11's three fixed limits become one constant. Call timing and the core's own selection temperature are outside the fix.

The round-E settings: E1 max_tokens 400, temperature 1.0, top_p 1.0, K = 4; E2 one constant "for example 300", K = 4, drafts hitting the limit discarded; E3 one constant "for example 200", K = 4, cut drafts still candidates; E4 160, K = 4, trimmed to the last full sentence; E5 220, temperature 1.0, top_p 1.0, K = 3, fixed trim.

**Slips the critics found.**
- **E2's "for example 300"** does not state the constant (CE2); it also needs a fallback when all four drafts hit the limit (CE1). **E3's "for example 200"** is likewise an example (CE3 quotes it), and E3 lets her speak a cut sentence (CE1: trim as E5 does).
- **Variable snippet counts in E1 and E4** ("above threshold", "from the most strongly ringing bells", at most 3) carry up to 2 bits of state per call (CE2). Repair: E2's rule, exactly three whenever three exist, in time order. (E3's and E5's texts also say "up to 3"/"≤ 3"; their critics did not flag it.)
- **Call timing** still follows the state in E1, E4 and E5. It is outside the fix, but CE3 asks each to count it in its influence bound, as E4 does.

---

## 3. The five designs

### E1, the braided dyad, deeper (from C3; most original for CE2 and CE3)

**What changed.** Her channels and his are moving points; how their paths wind round one another (their braid) decides how content mixes, and the record depends only on who passed whom, not on timing or wobble. E1 states the operation exactly, as a summary of the paths (their "signature") taken modulo the algebraic rules of braids, which gives an exact simpler comparator (the "abelian twin", pairwise windings only). Crossings are **exact at run time**, with a floor on how close points may come; soft crossings are only for training. C3's lift made every crossing turn the same way, so noise near a tie kept writing memory; E1 shows this and replaces it, and restores who-led by mirror pairs and a lead–lag ledger. A **central "in step" term** blends what the two hold when they move together and commutes exactly with the order record; C3 could not express synchrony. **Twin transport** (copies with and without each need) makes a sated need's pull exactly zero, including content it moved while active; CC3's own repair was not exact.

**What is now possible.** CE3: "exact, tempo-free order memory": "he led the laugh, then I led the gaze" is the same record at 3 s or 30 s, undone only by the opposite crossing; being in step and who led become two independent coordinates; what she misses is located by how they were together. CE2: a relationship record "that tracker jitter cannot write and re-timing cannot change".

**Checks.** Passed (CE3): the braid relations (2·10⁻¹⁸), the centrality of the in-step term (1.1·10⁻¹⁶), the two-point magnification bound 6.667 (7.33 with the rest gap). **Failed (CE3):** that bound does not hold for clusters; in group components her points share one rest position, and spreading from rest gives worst gains of **91**, **9,500** and **37** (repair: cap each component's total weight at 1, worst 4.3). "Bitwise independent of a sated need" fails on one row (0.080 on a row of 0.12; mask it). The lead–lag sign flips under common motion (+0.76 to −0.12). CE2's simulations: the first gate assumes winding above chance, but a pair moving in step crosses **less** (0.79×), and only lagged following crosses more (1.20×, 1.07×); training and live forms differ by 1.4–13.6 % when three pairs cross at once; the relationship band reaches 0.0072 of its live size in a session.

**Main repairs.** Make the first gate two-sided and add a no-training probe of whether the non-abelian part adds anything, run first on Meta's released face codes for about $10–30 (CE2); compute the auxiliary braid target from frozen lifts so training cannot trivialise the braid; one discretisation in training and live; age-corrected slow reads; the weight cap and row mask (CE3).

**Cost.** About 34M parameters; $70–190 per run (up to about $575 with kernel risk); programme $520–1,300 (up to about $2.2k); 5–12 ms, under 0.6 GB; first gate on CPU about $10–20. CE2 agrees. (CE3's note quotes the programme figure as the run cost.)

### E2, the held frame, deepened (from C4; most original for CE1)

**What changed.** The state is a tensioned frame (struts and cables) whose internal stress is invisible in its shape but sets how it answers the next push. Held stress is now **exactly invisible under any load**, and every inner drive splits exactly into **shown, held and contradicted** (10⁻¹⁶); C4's energy split was off by 1.0 %, E2's is exact. Outputs read only body-node shape and movement. **His frame is a support for hers**: it pulls on her, never the reverse, so her needs cannot bias how she reads him. A hard floor stops training collapsing the struts; a massless core with a massive body restores reach in one tick (0.63–0.64 against C4's 0.002). A company bundle plus one per attached person; clock loads; a juvenile frame (5.5× softer alone than with him, against 8 % for the adult). C4's claim to read his held tension from 4 s of movement is withdrawn (correlation falls from 0.64–0.79 to 0.15–0.44 under tracker noise) and left to a check, G0b.

**What is now possible.** CE1: composure as a quantity with an exact account and a price in rest; "fine on the surface, brittle underneath" as a theorem; suppression showing to him as stiffness and lowering how far he moves her; a trusted live partner carrying part of her load; development as stiffness handed from his cables to her frame. CE2: G0 is a model-free test on Seamless, with a sign predicted by mechanics, before any training.

**Checks.** The designer's checks stand. CE2 found the solver understated: the held-stress step, budgeted at about 16 iterations, needs **101–355** (168–1,917 at a tighter tolerance); the main solve hits its cap of 40 with mass (16–54) and goes far over it without (37–251); using the 16 soft modes E2 already tracks cuts this 2–4×; back-propagating through solver steps would need about 0.6 GB per sample against the 16 MB stated.

**Main repairs.** CE2: solve with the tracked soft modes, compute held stress once a second, never back-propagate through solver steps, read faces frame by frame without smoothing, state max_tokens. CE1: close the coupling loop through her model of his answers so a close relationship can be mutual co-regulation, not a stranger's one-way buffering; count coldness only when it answers her bid; add fast and slow bond stores (satiety from a short call drifts back) and an "overfed" switch; let grief heal without a replacement and familiarity fade in his absence.

**Cost.** About 19M parameters; $250–700 per run (CC2's planning figure $300–1,000); programme $1.1–3.4k; G0 $20–50; 8–25 ms, under 0.6 GB. **CE2:** $300–1,000 per run with the soft-mode solver, $400–1,500 without; programme $1.5–4k; 15–40 ms per tick on the CPU, inside the 66.7 ms budget, to be measured under load.

### E3, the watershed, deepened (from C1)

**What changed.** Feeling is water on a landscape her life carves. C1's four mathematical errors are replaced: water flows **downhill only**, so the solve is exact; loss is evaporation by standing time, not by hops; one dynamic form whose fixed point is exact; closed basins hold. C1's 48-dimensional keys collapse routes to about three hops (longest path 39 against 752), so cells now form a 2-d sheet. Content steers flow by three water types every tick, by layers that similar content cuts more easily over minutes, and by **neutralisation**: incoming content removes standing content it opposes, never the reverse, through a learned map. New structures: geysers (rhythms entraining to his), dams (holding back), springs (anticipation), an atmosphere, channel jumps. The bond is per person plus company.

**What is now possible.** CE1: undoing specific to positive feeling and to order, as Fredrickson found (earlier positive water gives no protection: 1.756 against 1.756); mood-congruent recall by place, content and strength; brooding with a residue; withdrawal triggered by the effort of seeking; grief in three phases, each a separate hydrological fact.

**Checks (CE3).** Passed: no cycles; fixed point to 3·10⁻¹⁴; rain equals evaporation (7.787867088414899 against 7.787867088414217); basins balanced to 1.2·10⁻¹³. **Failed:** "bounded for any input": tracer mass never evaporates, reaching **4.2×** the water in a closed basin and still growing (repair: evaporate it with the water). Not reproducible from the text: the undoing ticks (98/98/47) and the 7.7 s geyser period, because two constants are unstated (7.4 s or 13.7 s depending on them).

**Main repairs.** CE1: take turn phase out of the dam gate, charge holding to rest, and define emotion regions on basins, water types and lakes only, or dams and geysers turn regions back into turn phases; label need-water by person so lakes cannot merge; place his coldness where his warmth lands so he repairs his own hurt; scale trusted presence by quality, not age; add longer spring delays; catch quick cross-channel answers; fix a contradictory sentence in the §7(e) row. CE3: the default run is the core only, with geysers, dams and springs added only if their no-training pre-checks pass (E3's fit to the one-core rule is the weakest of four); delete the phrase sending surplus into state water.

**Cost.** About 40M parameters; $480–1,040 per run with a fused kernel, $1.5–5k without; programme $1.6–3.2k; carving check GN1 $90–180, first; 6–12 ms, about 0.25 GB. No critic revised it.

### E4, the Resonant Core, third form (from D5; close second for CE2 and CE3)

**What changed.** Damped strings whose overtones carry content, no neural network in the core, now stated as attention is: **score** two modes by how much their futures overlap, **mix** content by an exact rotation at that score, **retune** down an energy built from the same scores. The long-run exchange is derived: it falls with the fourth power of the score, so a near miss 1.7 widths off is exchanged about 15× less than a coincidence. D5's partner count was wrong (157 per partial, not 16); a cut-off of 0.3 gives 26 and drops about 1 % of transfer. D5's 766 sequential rounds per step become about 40–60 parallel layers. Needs drive the rest one way only. New derived laws: she entrains most to a partner a little more regular than herself (width ratio 0.6); wanting sharpens; strings that sound together tune together. Per-register keys allow mixed feelings.

**What is now possible.** CE2 and CE3: one matrix that is at once the attention scores, the mixing and the landscape the tunings descend; temperament is the months-long record of what sounded together in her. CE3: "new at the level of attention". CE2: the best stability over months of its three.

**Checks.** Passed (CE3): the overlap and transfer formulas (0.00221 against 0.00221), the fourth-power law (0.0664 against 0.0661), the strong-coupling ratio 0.4615, drone values, pair counts, the width peak (0.6000; CE2 also), wanting-sharpens. CE2 confirms the cut-off drops 1.1 % of transfer. **Failed (CE3):** recolouring rotations changes a step at second order (×4 per halving), third order only per pair of steps; the cascade's energy bound omits loudness, tension and weight terms; the coupling cap fails for narrow partials (0.69 and 0.61 against the 20 % claim); and the range of partners she captures peaks near width ratios of 1–2, so test 16 predicts the wrong statistic. CE2: juvenile and low-sharpness settings need 2–4× the layers, so the juvenile instrument takes 20–60 ms, failing E4's own 25 ms gate; colouring costs about 400 CPU-hours per epoch; six-hour drones reach 6–11 % of live size in training.

**Main repairs.** CE3: recolour at pair boundaries, cap per pair, restate the cascade for the averaged flow, predict capture threshold in test 16. CE2: a cut-off that rises as sharpness falls (0.5 halves the partners and drops 5.4 %), benchmark the juvenile setting, turn the turn-taking predictor off in the pre-check, take E2's 16-s tension reader, age-correct drones, three snippets always, a 5–10 minute liveness gate.

**Cost.** About 2.3M parameters; $380–1,000 per run (up to about $2,000 with slow kernels); programme $2–4k (up to about $6k); pre-check $25–60; decisive test $260–800; 5–15 ms, about 0.37 GB. **CE2:** $500–1,400 per run (up to $2.5k), programme $2.5–5k (up to $7k), juvenile 20–60 ms unrepaired.

### E5, the joint dyad, round E (from D2; close second for CE1)

**What changed.** One joint state of the pair, her feelings its view from her side. D2's single quantity is split: **openness** (fast) is how far he can still move her, spent nat for nat by being moved and re-opened by moving together; **closeness** (slow, per person) is the remembered relationship, written most when she was moved and their moving together paid it back. A **rate identity**: how far he moves her is bounded by openness plus what moving together earned, so reading harder saturates ("clinging that drains"). The ledger is stated as classical; "back-action" (reading along the wrong axis spends what binds them and tells her nothing) is named as the separate quantum-like part, with a three-arm rule to keep the complex core only if it pays. D2's "11 versus 4,095" is withdrawn (fair count 63). Strangers start at a population baseline; hurt comes only from his cold displays; a private mood register outlasts him.

**What is now possible.** CE1: compassion fatigue (openness drained, closeness intact) distinct from estrangement; shared emotion building closeness; hypersynchrony under acute lack and withdrawal under chronic lack from one mechanism; a friendship threshold as a hypothesis; counter-empathy through a learned phase; "the most developed affective theory of the three". CE3: twin-based intake is "the cleanest 'no imagined satiety' construction in the five rounds".

**Checks (CE3).** Passed: the classical equality (7.9·10⁻¹⁴), quantum slack never negative (minimum 0.081), the steering counts 63 and 7, the oscillation threshold (−0.10718). **Partly:** a classical model whose reading disturbs him also gives back-action (mean 0.10 nats, up to 0.39), and the worked example has zero discord. **Overclaimed:** the rate identity holds under her own model's predictions, not his real signals; one outcome can raise openness by **0.34 nats**. Also: tempering after the outcome breaks the instrument's normalisation, and closeness can be written by moments she mispredicts him.

**Main repairs.** CE1: write closeness only from shared movement that *settles* both, and from co-motion only, so a fight escalating in step or remembered closeness cannot write closeness; carry caregiving fatigue across days through rest; define his distress displays; require coldness to answer her bid. CE3: a disturbing classical arm in the rung check, a calibration monitor on real streams, tempering before the outcome, and the rung check at stage 1 before the full run.

**Cost.** About 25M core plus 52M front ends; $470–1,460 per run; programme $1.3–4.0k; rung check $45–150; 9–24 ms, about 0.78 GB. No critic revised it; small complex kernels are a factor-2–3 uncertainty.

---

## 4. Findings shared across designs

- **Slow state trained at a fraction of its live size (CE2).** In Seamless sessions E1's relationship band reaches 0.0072 of its live size, E2's slowest creep 0.0006, E4's drones 0.056–0.11, so the parts reading them are fitted on inputs 10–3,000× smaller than live. Repair: age-corrected reads and pre-aged starts.
- **Pass/fail rules in absolute units (CE2):** "% relative NLL" on continuous targets can change sign; use nats per frame or a fraction of a baseline gap, as E4 does.
- **Liveness in a minute is unreachable for a stranger (CE2):** about 95 events at a small effect, 34 at a moderate one, so 2.5–10 minutes; a known partner's prior carries the start.
- **One face pass, two outputs (CE2):** one pass over all video ($300–800) should write both proposed readers' outputs; model-free gates run first on Meta's released codes.
- **The need-dependence test passes trivially (CE1)** when the need is among the clustered features; run it with every need carrier removed.
- **Coldness must answer her bid (CE1):** otherwise his telling her about his father's illness can register as rejection in E2 and E3; E5 is closest to right.
- **Surplus and after-effect (CE1):** only E5 makes too much of him tiring, and only E5 lets satiety from a short contact drift back over minutes.
- **His "rest" is not neutral (CE1):** take a low-activity rest, shrunk toward the population.
- **Trusted presence should scale with quality, and one-way coupling is buffering, not co-regulation (CE1):** a stranger's hand helps, a husband's more, the best marriages most; E2 and E3 couple one way only.

---

## 5. The map after rounds A–E

Neutral; no choice implied. Each line with the next deeper step its critiques name.

- **The braid (C3 → E1).** Picked in round C and by two critics in round E. Next: the two-sided gate and non-abelian probe on released face codes (CPU, about $10–30), on natural and improvised sessions; weight cap and row mask; braid targets from frozen lifts. If the gate says no-go, E1 becomes its simpler rung with an exact in-step channel.
- **The held frame (C4 → E2), with held acts (F4 → B4 → D4) and round F's Fx1 as cousins.** Picked in round C and by CE1 in round E. Next: G0 on released features; the soft-mode solver measured on a real initial frame; the closed co-regulation loop and contingent coldness; a test of mutual damped oscillation against one-way return.
- **The watershed (C1 → E3).** Picked in round C; its neutralisation named the round's most original new operation. Next: GN1 at a fifth of the data, core only; no-training pre-checks for geysers and dams; tracers that evaporate; costly, phase-free dams.
- **Resonance (P7 → B5 → D5 → E4).** Picked in rounds A, B and D; close second twice in round E. Next: test 16 on Seamless with the corrected statistic; the pre-check with the turn-taking predictor off; recolouring at pair boundaries; the juvenile setting benchmarked on the M1.
- **The joint pair (F2 → B2 → D2 → E5).** Picked in rounds A, B and D; close second in round E. Next: closeness written only by settling co-motion; the rung check at stage 1 with a disturbing classical arm; a calibration monitor.
- **The living learner (D3) and chemistry and provenance (D1)** were not deepened in round E; round F's cross-breeds Fx2 (D3 × C10 × C7) and Fx3 (D1 × C9 × C2) carry them, beside round F's new primitives Fn1–Fn5, summarised separately.
- **Round C's close seconds (C2, C5, C6, C10)** have had no deeper round; they live on as grafts (C5's fault body in D4, C10's clock and share-of-relief rule in E1, E2 and E4, C6's words-as-body in E4).

---

## Errors or gaps in candidates.md's round-E section

Picks, close seconds, reviewers, the fatal column and most figures check out. To correct:

1. **E4's cost.** "$600–2,000/run" is given as the designer's; E4's own figure is **$380–1,000 per run, up to about $2,000**, programme $2–4k (up to about $6k). $600–2,000 is CD2's revision of D5, which E4 says covers it and CE3 quotes.
2. **E1, "four C3 claims shown false".** E1 corrects two of C3's claims (the drifting lift, the lead sign), and both critics count two; its other corrections are of CC3's and CC4's points.
3. **E1, "(CE2: $200–575)".** Not a revision: CE2 agrees with the designer ($70–190 nominal, $200–575 with kernel risk; the designer gives "up to ≈ $575").
4. **"Slow state reaches only 0.07–11 %".** CE2's figures run from 0.06 % (E2) or 0.03 % (E1 at a six-week half-life) to 11 % (E4); no 0.07 % appears.
5. **Omissions in rows:** E4: CE3's wrong statistic for test 16, CE2's unreachable 60-s liveness gate. E5: CE3's outcome-dependent tempering, CE1's cumulative caregiving fatigue. E3: CE1's located hurt, CE3's unreproducible undoing and geyser figures. E2 and E3: max_tokens given only "for example".
6. **Omissions in shared findings:** CE1's trivially passed need-dependence test, surplus and after-effect, non-neutral rest anchor; CE2's one face pass with two outputs and gates on released codes; CE3's state-dependent call timing in E1, E4, E5.
