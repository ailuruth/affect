# The internal-state problem, widened (operator decision, 2026-12-01, second; binding)

This **amends** problem-internal-state.md. Received in chat on 2026-12-01 at about 07:30Z.
- **IS-9 (to-test/internal-state.md) is no longer the design.** It is kept as history and as a source of constraints (below).
- **Q-IS1 and Q-IS2 (reports 16–18) are superseded by this decision**, to the extent they concerned IS-9's form.

## The decision (the operator's words, kept close)

**1. What is wrong with IS-9.** Read plainly, it is:
- five scalar needs;
- two linear delta-rule memories (value dimension about 130);
- a 64-dimensional recurrence;
- an episodic store;
- fixed innate readouts.

That is the "few variables plus linear maps" design ruled out from the start. Emotion is meant to emerge from a rich learned state. Here the state is small, and almost nothing large is learned.

**Keep IS-9's results as constraints where they still hold:**
- the pull fading to zero at satiation;
- per-person baselines;
- bond intake only while the partner is present.

Do not treat IS-9 as the design.

**2. The critique loop changes.**
- **Provability and numerical checkability are no longer criteria** for keeping or dropping a design. Proofs need not be rigorous. Derivations and arguments are welcome where they help, but **a design is not to be shrunk to make it provable**.
- **Judge candidates by:**
  - the richness of the state and of what it learns;
  - how well they serve the goal: emotion that emerges from the state, reading the partner through the agent's own body, and learning by living;
  - the novelty of the core mechanism, on the level of attention;
  - whether they can be trained and run under the compute below.
- **Critiques should name what a design cannot express,** not only what cannot be proved.

**3. Compute changes.**
- **Training** runs on rented cloud GPUs, which are cheap. Tens of dollars per run is acceptable, and more for the main model if justified. Seamless Interaction can be processed, and the models trained, in full on GPUs.
- **Only live inference** must fit the M1 Pro 16 GB: the whole stack at or under 12 GB, in real time. A model of tens of millions of parameters at inference is fine, and a larger one is fine if it is measured to run.
- **Training specs are written for GPU training,** with the expected GPU type, hours and cost.

**4. Directions to explore** (not a prescription):
- a **large learned latent state** (hundreds to thousands of dimensions; a state-space or attention-based sequence model) **trained on the whole of Seamless**, in which emotion appears as **regions and trajectories**, not named variables;
- **needs as structure inside that state:** homeostatic vector fields or an energy landscape over the latent space, with **satiation a property of that structure**, not five scalars;
- **learned readouts** to face, voice and timing, not fixed innate weights. Keep only innate physical limits and innate reflexes;
- **continual learning built into the core, not attached:** test-time-training or fast-weight layers inside the state model, with consolidation and replay, and a stated account of stability against forgetting over weeks to months;
- **the coupling to Claude** without numbers or words about the state.

**5. Evaluation.**
- Published benchmarks and protocols, as published.
- That includes **established continual-learning evaluation protocols** for the long-horizon learning.
- **Long-horizon tests built from Seamless sessions in sequence.**

**Rules that stay:**
- no emotion labels or classifiers below Claude;
- no hand-coded behaviour rules;
- copying is not prevented;
- Principle 6 as rewritten (social bonding as a satiable need; nothing maximises the user's expressions).

**Process:** read, design several candidates, critique, iterate. Hand off to research/mechanism/to-test/. Write only under research/mechanism/.

## Constraints carried from IS-9 (they still hold)

| From IS-9 | Kept as |
|---|---|
| The pull fades to exactly zero at satiation (P2 iv) | a required property of the new needs' structure: at satiation, the need's effect on behaviour vanishes |
| Per-person baselines (T_j: his long-run median and MAD) | the partner is read relative to his own long-run baseline |
| Bond intake only while he is present (the presence gate) | required |
| No learned component targets his expressions; L25 as narrowed | required (Principle 6) |
| The own-voice echo is masked from intake | required |
| The rate identity: relieving intake ≤ the leak in the long run | expected of any satiable need structure; to be shown in the new form, by argument |
| The stated limits: replays and third parties can feed the bond | still true of any design without a contingency test; stated |
| The avatar's readable range (a mouth-smile read) | a body limit, until the face work (D173) widens it |
| Live stack measured at 8.9 GB without the state | the inference budget: about 3 GB for the state model |

## What changes for the search

- **New criteria:** problem 2 above. internal-state-obligations.md gets a v2 section.
- **New reading:**
  - large latent sequence and world models trained on dyadic data;
  - continual learning inside sequence models;
  - continual-learning evaluation protocols;
  - energy and vector-field structure over learned latents;
  - GPU training costs for models of this size.
- **New candidates (IS-v2-…)**, critiqued for **expressiveness and goal fit**, not provability.
- **M6** stays the harness. Its n_t slot takes the new latent state.

## Operator decision, 2026-12-01 (third): design in parallel, then compete (binding; received about 07:40Z, recorded 2026-12-01T07:34:50Z)

**Process from now on:**
1. **3–4 independent designer subagents in parallel**, each in its own direction, for example:
   - a large state-space or attention sequence model with learned latent dynamics;
   - an energy-landscape or homeostatic vector field over a learned latent;
   - an active-inference / predictive-processing model of the agent's own body, with the partner as a cause;
   - a test-time-training / fast-weight model in which learning by living is the core.

   Designers do **not** see each other's work until their first full candidate is written. Each follows the second decision (richness over provability; GPU training is cheap; only inference must fit the M1).
2. **Independent critic subagents that designed nothing** judge every candidate by the same criteria:
   - what the state can express and learn;
   - goal fit: emotion emerging from the state, reading the partner through the agent's own body, learning by living;
   - novelty of the core mechanism, on the level of attention;
   - trainability and runtime under the compute rules.

   Critics name what a design **cannot express**.
3. **Comparison on the published benchmarks and protocols prepared by the evaluation session under research/eval/.** This session reads them and never writes there.
4. **Keep the two strongest, cross-breed where it helps, iterate.**
5. **Report each round:** the candidates, the critiques, the scores, what was kept and why.

**State of research/eval/ at recording.** It holds the earlier falsifier registry only: F15, F16, F22, F24, and M.couple_pre (protocols, predictions, runs, results). There are **no internal-state benchmark protocols there yet.** Until the evaluation session adds them, candidates are compared on the published protocols named in problem-internal-state-v2.md and in M6's harness (measurements/state-uptake.md v3), and the comparison is redone when research/eval/ has them.

**Round naming:** IS-v2 round A (the first parallel designs), round B, and so on. Each round has a file candidates/is-v2-round-X/ with designer files, critic files, and a scoring summary.

## Operator decision, 2026-12-01 (fourth): design is the main work; no benchmark selection, no small trial training (binding; recorded 2026-12-01T07:47:37Z)

1. **Candidates are not compared** on benchmarks or on M6's harness, and are not trained at reduced scale to choose between them. Those steps are dropped from the competition. This supersedes step 3 of the third decision. research/eval/ is not used for selection.
2. **Each round:**
   - the four independent designers;
   - then the independent critics, who judge:
     - what each design can express and learn;
     - how well it serves the goal;
     - the novelty of the core mechanism, on the level of attention;
     - whether it can be trained on cloud GPUs and run live on the M1;
   - then cross-breeding and the next round.

   **The effort goes into the designs themselves.**
3. **When the strongest two or three candidates have stabilised,** they go to the operator **side by side, in plain language, with their critiques.** The operator chooses one.
4. **Only the chosen design is trained,** on the whole of Seamless on cloud GPUs, with a full training spec (GPU type, hours, cost). It is judged:
   - **first by the operator talking to it live,** and by what appears inside its learned state;
   - **then by published benchmarks,** used only as a **floor** (no worse than published models on basic timing and listener-response skills) and for outside comparison.
5. **If the chosen design fails in training,** return to the next candidate. That risk is accepted.

**Consequences for the search:**
- Critics do not score candidates on benchmark predictions or on M6.
- Each designer's evaluation section is kept as information for after the choice.
- M6 continues as a measurement of the present engine only if the build session wants it. It is not a selection tool.

## Operator decision, 2026-12-01 (fifth): sixteen designers, half starting from a new primitive (binding; recorded 2026-12-01T07:58:26Z)

1. **IS-v2 round A uses 16 independent designers.**
   - The four already finished (A1–A4) are kept, and twelve are added, each on a lens none of the others covers. They run in waves.
2. **Eight start from a lens on the problem.** A lens is adjusted only if it duplicates one already running, and the change is recorded. The lenses:
   - A1, a large state-space/attention sequence model with learned latent dynamics (done);
   - A2, an energy landscape or homeostatic vector field over a learned latent, with satiable needs, social bonding among them (done);
   - A3, active inference / predictive processing of the agent's own body, with the partner as a hidden cause (done);
   - A4, test-time training / fast weights, where learning by living is the core (done);
   - **A5, neuromodulation:** a few learned global signals that gate plasticity, attention and dynamics across a rich state;
   - **A6, development:** an infant–caregiver dyad, in which interoception and emotion are learned through co-regulation;
   - **A7, a dyadic dynamical system:** the two bodies coupled as one system (synchrony, entrainment, Koopman/operator views), with the partner read through how the agent's own body responds;
   - **A8, memory-centric:** associative/episodic memory (modern Hopfield, retrieval geometry), in which emotion comes from what is recalled and how.
3. **Eight start from a new primitive, the way attention did.**
   - Attention came from aligning words in translation and became a general operation: score by a query, then mix by the scores.
   - These designers do **not** start from emotion, the brain or existing agent architectures. Each starts from an assigned field, **invents one new differentiable operation** from it, and builds the core mechanism around it.
   - **The fields:**
     - P1 physics (fields, interference, symmetry and gauge, renormalization);
     - P2 pure mathematics (topology, geometry, category/sheaf structure, transport);
     - P3 chemistry (reaction networks, catalysis, equilibria);
     - P4 biology outside the brain (immune memory, gene regulation, morphogenesis);
     - P5 ecology and evolution (populations, niches, selection);
     - P6 economics and game theory (markets, prices, bargaining, mechanism design);
     - P7 language and music (prosody, rhythm, harmony, turn structure);
     - P8 engineering (control, signal processing, coding and information theory).
   - **Each states the operation on its own,** as one would state attention:
     - inputs, outputs and the equation;
     - what it can compute that attention or a recurrent update cannot;
     - how it is trained.

     Then it shows how emotion, reading the partner through the agent's own body, and learning by living come out of a state built on it. The field is a starting point, not decoration.
4. **No cross-viewing** until a first full candidate is written. Decisions 2–4 apply: richness over provability; cheap cloud training; inference on the M1 (live stack ≤ 12 GB); no benchmark selection, no small trial training.
5. **Critique** by at least 4 independent critics who designed nothing.
   - Each candidate is reviewed by **two critics**, and every critic sees candidates **from both groups**.
   - **The same criteria for all:**
     - what the state can express and learn, and what it cannot;
     - goal fit;
     - the novelty of the core mechanism, on the level of attention. **For the new-primitive group: whether the operation is useful on its own, or is only an existing one renamed;**
     - cloud-trainable and M1-runnable.
6. **Narrowing:**
   - a shortlist of about 6 from the critiques;
   - cross-breeding where it helps (a new primitive may be placed inside another designer's mechanism);
   - the critics review the shortlist and the cross-breeds once more;
   - **bring the operator the 2–3 strongest.** For each: what it is in plain words, its key equations, what it can and cannot express, the critics' strongest objection, and its training and runtime cost.
   - **The operator chooses; nothing is trained before that.**
7. **Report round A in report.md:**
   - all sixteen candidates, one paragraph each;
   - the critiques;
   - the shortlist;
   - why the 2–3 were kept.

**Critic plan, set by this session:**
- The three critics already running review A1–A4 (each candidate gets three reviews; the lens group only).
- **Eight further critics then review the 12 new candidates plus A1–A4 again.** Each reviews 4 candidates: 2 from the lens group and 2 from the new-primitive group. So every one of the 16 gets two reviews from this set, and every critic sees both groups.

## Operator decision, 2026-12-01 (sixth): the critique stopped rewarding safe designs (binding; recorded 2026-12-01T08:05:52Z; applies to round A from now on, including critiques already written)

**Why** (the operator's judgement): creative ideas were being dropped.
- Critics were asked only what a design cannot express, so unfamiliar ideas looked full of holes and familiar ones looked sound.
- Designers judged their own work a recombination and played safe.
- Averaging scores across critics cut the ideas one critic loves and another rejects, which are usually the newest.
- Cost and trainability were judged from the first pass, so fixable problems became reasons to drop.

**Designers:**
- Aim for the **boldest mechanism you can still state in equations.**
- Do **not** judge your own novelty, and do not hedge toward known designs: the critics and the operator judge that.
- A design may be strange, partly specified or expensive. **Say plainly which parts are open, and go on.**

**Critics, in this order, for every candidate:**
1. **Strongest form.** Before any objection, write the candidate in its strongest form: if it works, what does it make possible that nothing else here does? Where the designer left a gap, fill it the best way you can.
2. **Objections with repairs.** Each objection comes with at least one concrete repair. Mark an objection **fatal** only if no repair keeps the core idea, and say why.
3. **Novelty.** Say what is genuinely new, at the level of attention, and what is borrowed. A borrowed part is not a fault if the whole is new.
4. **Cost last.** Training and runtime cost is a note, not a reason to drop, unless no repair can make it run on the M1 at inference.

**Narrowing:**
- **Scores are not averaged.** Each critic names their **single most original** candidate, and every candidate so named stays on the shortlist automatically.
- A candidate is dropped only for a **fatal objection that survives a second critic's attempt at repair**.
- **The 2–3 brought to the operator include at least one "boldest" slot:** the most original surviving candidate, even if riskier than the others.
- **The operator sees all sixteen,** one paragraph each in plain words, with the critics' strongest form and their main objection. The operator may pick any of them, including ones the critics dropped.

**This supersedes**, for round A onward: the fifth decision's critic criteria order and scoring as a selection device (scores may still be reported, but are never averaged or used to cut), and section 6's "shortlist of about 6 from the critiques" where it conflicts with the narrowing rules above.

## Operator decision, 2026-12-01 (eighth): fresh-eyes candidates and a literature sweep from two parallel sessions (binding; recorded 2026-12-01T08:24:13Z)

**The operator's text:** "Two parallel sessions will add material: fresh-eyes candidates in research/mechanism/candidates/is-v2-fresh/ (designed without reading the repository) and a literature sweep in research/mechanism/notes/sweep-2026-12/. Treat each fresh candidate as a round A candidate under the sixth decision's critique rules, and use the sweep's SYNTHESIS.md as material for round B."

**How this session applies it:**
- Each file in candidates/is-v2-fresh/ gets the same treatment as A1–A8 and P1–P8:
  - **two reviews** by critics who designed nothing, under the REPLACEMENT PROCEDURE of 00-critic-brief.md (strongest form, objections with repairs, novelty, cost last);
  - each critic names a single most original candidate, which joins the shortlist automatically;
  - drop only for a fatal objection that survives a second critic's repair.
- Fresh candidates are labelled F1, F2, … in the order they land, and are written up for the operator alongside the sixteen, one paragraph each.
- **This session does not edit is-v2-fresh/ or notes/sweep-2026-12/**; it only reads them, and its critics write under candidates/is-v2-round-A/.
- **Round B** (cross-breeding of the shortlist) reads notes/sweep-2026-12/SYNTHESIS.md as design material: cross-breed designers are given it alongside the shortlisted candidates and their critiques.
- **Timing:** the round A report waits for the fresh candidates that have landed by the time the sixteen's critiques are complete. If more arrive later, they are critiqued and added to the round A record before round B is narrowed.

## Operator decision, 2026-12-01, on report 24: too early to choose; keep exploring (binding; recorded 2026-12-01T10:40:22Z)

**The operator's text:** "Operator decision: it is too early to choose. Do not converge yet; keep exploring until the operator says otherwise. Run more rounds: new designs from directions not yet tried (new primitives, new fields), cross-breeds that include the candidates not shortlisted, and deeper versions of B2, B3, B5, B1 and B4. Use the sixth decision's critique rules. After each round, add what is new to report.md, and keep every candidate available. The questions in report 24 §7 stay open for later."

**How this session applies it:**
- **No choice is put to the operator** until the operator says otherwise. Report 24's offer of B3, B2 and B5 stands as a record, not as a pending decision. Nothing is trained.
- **Round C:** designers in directions not yet tried: new primitives from fields not used in rounds A and B, two new lenses, and cross-breeds built mainly from candidates that were not shortlisted (A1, A3, A5, A7, A8, P1, P4, P5, P6, P8, F1, F3, F6, F7, F8).
- **Round D:** deeper versions of B2, B3, B5, B1 and B4, each answering its round-B critiques and free to take grafts from round C.
- **Critique:** the sixth decision's procedure (strongest form; objections each with a repair; novelty; cost last; each critic names one most original; drop only for a fatal objection that survives a second critic's repair; no averaging). Every design gets two reviews by critics who designed nothing in that round.
- **After each round** a separate writer adds what is new to report.md. Every candidate from every round stays available.
- **Report 24 §7 (a)–(k) stay open.** Designers do not decide them; where a design depends on one, it exposes the choice as a switch and says what each setting does.

## Operator decision, 2026-12-01: round E now, then round after round until Wednesday 03:00 KST (binding; recorded 2026-12-01T13:01:28Z)

**The operator's text (kept close):** tokens reset at Wednesday 03:00 KST (2026-12-01T18:00Z), so do not save them; start round E now and keep going round after round until then, without waiting. Round E deepens the critics' picks C3 (braids), C4 (prestressed frame), C1 (carved landscape), D5 (resonant core) and D2 (joint dyad); builds in every repair the round C and D critics found, including the failed numerical results; and resolves the three pre-§7 issues: make the §7(a) switch mean one thing across designs and write it one way only in D1; list each design's fixed prompt note together for his later approval; remove the leak where draft length depends on her state. After round E, continue with new directions, cross-breeds and deeper rounds as the critics' maps suggest, under the sixth decision. Report each round in report.md. Nothing is put to him for a choice yet. Commit identity: author ailuruth with the Claude Co-Authored-By trailer is the rule and is what is used; the committer field does not need to change; git config is not to be changed.

**How this session applies it:** rounds run back to back until 2026-12-01T18:00Z. Each round: designers in parallel, critics under the sixth decision (two reviews per design), a separate writer, a report in report.md, the candidates table updated. The §7(a) convention is fixed in candidates/is-v2-round-E/pre-s7-fixes.md and binds every later design.

## Operator decision, 2026-12-01: slow down; finish round Z, then stop (binding; recorded 2026-12-01T17:36:25Z)

**The operator's text (kept close):** slow down. Finish the round in progress, write its report, and then stop launching new rounds. Write a short summary at the top of report.md: the strongest lines so far, the open questions for the operator, and what the next round would do. Then cancel all scheduled wake-ups and wait for the operator's instruction.

**How this session applies it:** round Z (Z1, Z2; critics CZ1, CZ2 already running) is finished and reported as Report 48. No round after Z is launched. A short summary goes at the top of report.md above Report 48. This session has no scheduled wake-ups of its own; triggers belonging to other sessions are reported to the operator, not changed. Then the session waits.

## Operator decision, 2026-12-01: resume at a slow pace, one small round at a time (binding; recorded 2026-12-01T23:02:25Z)

**The operator's text (kept close):** resume at a slow pace. Run one round at a time, smaller than before: at most 4 designers and 2 critics per round, under the sixth decision's critique rules. Start from the summary at the top of report.md and the critics' map of strongest lines: deepen the strongest lines first, and add one new direction per round only if the map suggests one. After each round, write its report in report.md and update the summary at the top. Then wait about an hour before starting the next round (wake about every 60 minutes, not every 2). Nothing is put to the operator for a choice yet; keep collecting the open questions in one list.

**How this session applies it:** rounds are named AA, AB, AC, …; each has at most 4 designers and 2 critics (each critic reviews every design of the round, so every design has two reviews); the coordinator writes the round report and updates the top summary itself (no separate writer); then one wake-up is scheduled about 60 minutes later, and the next round starts on that wake. The open questions are kept in one list in the top summary of report.md.

## Operator decision, 2026-12-02: learning, not hand-coding; hand-set values are debts (binding for round AD and every later round; recorded 2026-12-02T03:36:11Z)

**The operator's text (kept close):**
1. No hand-coded behaviour. When a critic finds a failure in a scenario (the depressed partner shut out by the shared gate, for example), do not patch it by changing a rule, an input or a constant by hand. First ask whether the design can come to the right behaviour by learning from its own experience with him. If it cannot, that is a flaw in the mechanism, and the repair is a change to what it learns or how, not a special case.
2. Hand-set values are debts, not settings. Every constant, threshold, rate, clock or gate a designer fixes by hand (for example the shared gate's α 1e-4, q₀ 0.065, q_c 0.045, 30 bids/h, 250-h release clock) is listed per design in a "hand-set" table, with a note on whether it could be learned, and how. Do not make the shared gate a canonical component with fixed constants. Make it canonical only in form, with its values learned or derived.
3. Critics check this. Each critic marks any part of a design that is a hand-coded behaviour rule or a hand-tuned value standing in for learning, and counts it against the design the same way as a failed numerical check. As before, every objection still comes with a repair, and creative ideas are not dropped for this; they are repaired toward learning.
4. Apply this to the earlier lines too. In the round-AD report, list which repairs from rounds AA to AC were hand patches of this kind, and what a learned version of each would be.

**How this session applies it:** the four round-AD designers, already running, were sent the rule at once (it overrides the brief's "cite AC1's constants exactly" paragraph and AD1's "canonical constants"); every design from round AD on carries a hand-set table; both critics of every round check rule 1 and rule 2 and count violations like failed checks, each with a repair toward learning; the round-AD report contains a section listing the hand patches of rounds AA–AC and a learned version of each. Fixed statistical parameters of a test method (e.g. the twin-test protocol's confidence level) are allowed but are listed in the hand-set table too.

## Operator decision, 2026-12-02: speed up the mechanism search (binding; recorded 2026-12-02T10:51:06Z)

**The operator's text (kept close):** speed up the mechanism search; the build loop is paused until the desktop arrives, so this session can use more of the budget.
- Pace: start each round as soon as the previous report is written; no waiting interval between rounds. If round AG has stalled, resume it now.
- Size: up to 6 designers and 3 critics per round, each critic reviewing every design.
- Keep every rule as it stands: the sixth decision's critique rules (strongest form first, every objection with a repair, no averaging, a "boldest" slot, all candidates shown), the learning-not-hand-coding rule with its hand-set table, and the attention-level richness bar.
- Every third round, one round goes to new directions instead of deepening: designers start from fields or viewpoints not used so far, alongside the lines in progress.
- Still put nothing to the operator for a choice unless a decision is genuinely theirs; collect questions in the single open-questions list as now.
- If a usage limit is hit, write where the search stopped in the log and resume from there at the next wake.

**How this session applies it:** round AG was not stalled (it finished as Report 55; round AH as Report 56). The scheduled 11:24Z wake for round AI was cancelled and round AI starts at once. Rounds run back to back, each with up to 6 designers and 3 critics (CRx1 affective science and the dyad; CRx2 mathematics, ML and the M1; CRx3 novelty and richness at the level of attention, whole-system coherence and principles); every critic reviews every design, names a single most original design and a boldest design; the round report shows every design. Rounds AI and AJ deepen; round AK is the first new-directions round; then every third round (AN, AQ, …). Each designer slot is either a line in progress or, in one slot per round, a "boldest" design. The coordinator writes each report and updates the top summary and the single open-questions list, then starts the next round. On a usage limit, the log records the exact stopping point and a wake resumes from it.

## Operator decision, 2026-12-03: slow the mechanism search down (binding; replaces the pace, size and new-directions cadence of the 2026-12-02 speed-up; recorded 2026-12-02T23:52:50Z)

**The operator's text (kept close):** slow the mechanism search down; the weekly usage is at 33 % a day and a half after the reset, which is too fast.
- Size: at most 4 designers and 2 critics per round.
- Pace: wait 2 hours after each report before starting the next round (about one round every 3 hours).
- Drop the extra "new directions every third round"; new directions only when the critics ask for them.
- Keep every rule as it stands: the sixth decision's critique rules, the learning-not-hand-coding rule with its hand-set table, and the attention-level richness bar.
- If a usage limit is hit, write where the search stopped in the log and resume from there at the next wake.

**How this session applies it:**
- **Round AQ, already running.** Its six designs had landed. Of its three critics, CAQ1 (affective science) was stopped before it wrote anything, so the round has two critics: CAQ2 (mathematics, ML and the M1) and CAQ3 (novelty, coherence and principles). Report 65 is written from those two.
- **From round AR on:**
  - Each round has up to 4 designers, one of them the boldest slot.
  - Each round has 2 critics, each reviewing every design. The affective angle (the dyad, what she cannot express) is folded into the coherence critic's brief.
  - The next round starts 2 hours after each report is written, through a scheduled wake.
- **No fixed new-directions cadence.** A round goes to new directions only when a report's critics ask for it.

## Operator decision, 2026-12-03: cut the mechanism search to the minimum (binding; replaces the size and pace of the earlier 2026-12-03 slow-down; recorded 2026-12-03T10:07:59Z)

**The operator's text (kept close):** cut the mechanism search to the minimum; weekly usage is at 44 % and must last until the reset on Wednesday 03:00 KST.
- One round per day, starting at 14:00 KST; cancel every other scheduled wake-up.
- Each round: 2 designers and 1 critic. The critic reviews both designs.
- Deepen only the strongest line(s) from the latest report; no new directions.
- Keep the log short: one line per round in log.md, and the report as usual.
- Keep every rule as it stands (the sixth decision's critique rules, learning-not-hand-coding, the attention-level richness bar).
- If a round is in progress now, let it finish and then wait for 14:00 tomorrow.

**How this session applies it:**
- **Round AS, in progress.** Its four designers were already running and are left to finish. It gets one critic (CAS1), reviewing all four, with mathematics, ML and the M1 plus coherence, principles and richness in one brief. Report 67 is written from that critique.
- **No other wake is scheduled.** The only wake is round AT's, at 2026-12-04 14:00 KST; after that, one wake per day at 14:00 KST.
- **From round AT on:** 2 designers (both deepening the strongest line or lines of the latest report; no boldest slot unless it deepens that line), 1 critic reviewing both, no new-directions rounds.
- **Log:** one line per round.
