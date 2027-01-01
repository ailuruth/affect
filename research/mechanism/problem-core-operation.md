# The core operation (operator decision, 2026-12-13; binding)

Received in chat on 2026-12-13 (KST). It ends the IS-v2 line of rounds AT–BB and redefines the goal of the search. Everything written before it is kept as history.

## The decision (the operator's words, kept close)

1. **Stop the current line.** Round BC on the BB1/BB2 join is not started. Everything written so far is kept as history.
2. **The goal, redefined.** The search drifted into building a relationship simulator one named behaviour at a time (his stop, "gone for good", protest timing, the vigil, the repairer). That is hand-coding, even when the parts are called learned priors: the designer still decides in advance which situations exist and builds a device for each.
   - **The goal is one general core operation**, with the mathematical depth of attention, that builds and changes her internal state from experience. Attention is the model: one operation, defined once, from which many behaviours follow without being named in it.
   - **No design may name a specific situation or behaviour** (a partner who stops, leaves, protests, repairs, returns) in its mechanism. Such behaviours may only appear as things the operation could come to do after learning from data.
   - **A design is judged on the operation itself:** its mathematical structure, what it can represent, how it learns, and how it differs from attention, state-space models, memory networks and other existing operations. Breadth of what could emerge counts; a list of handled scenarios does not.
3. **No validation for now.** No toy simulations, no scripted partners, no pass/fail gates, no benchmarks. Designers write the operation with its equations and the reasoning for it. Critics judge depth, originality, internal consistency and whether anything is hand-coded, with every objection carrying a repair as before.

**Pace:** unchanged (one round per day at 14:00 KST, 2 designers and 1 critic) until the operator changes it. The first round under this direction (round CA) starts from a fresh brief, not from the BB line.

## What still binds
- brief.md: Goal, Long-term goal and Principles.
- The learning-not-hand-coding rule (2026-12-02), now read strictly: a mechanism that names a situation is hand-coded.
- constraints.md, where it concerns signals, channels and typing (what the operation reads and writes), not where it presumes particular behaviours.
- The operator's switches are never decided by the search.
- The security and repository rules (write only under research/mechanism/; no downloads, datasets or experiments).

# Change of direction and pace (operator decision, 2026-12-21; binding)

Received in chat on 2026-12-21 (KST). It ends the line of rounds DU–DW (DW1/DW2 inside the DQ join, with its eleven seams), which is kept as history. The round DX brief written before it is superseded and not run.

## Direction (the operator's words, kept close)

1. **Stop deepening the current line** (DW1/DW2 inside the DQ join, with its eleven seams). Keep it as history.
2. **Two new hard requirements for every design:**
   - **Short:** the whole operation is written in at most three equations, the way attention is softmax(QKᵀ/√d)V. A design that cannot be written that short is out. Critics check first whether a revision made the equations longer or shorter.
   - **Learned, not derived:** the operation is a differentiable, parametrised operation trained end to end on real interaction data (Seamless Interaction, which is already extracted, and similar). Designers do not derive behavioural laws by hand; every behaviour must come from what the trained operation could learn. Each design states what it is trained on and with what objective.
3. **The 2026-12-13 rules still hold:** no named situations or behaviours in a mechanism; no simulations or scripted partners; every objection with a repair; comparison with attention, state-space models, memory networks and other existing operations.
4. **First round: consolidation.** Read reports 1–125 and pull out only the ingredients that could live inside a short, trained operation (for example a structure, an update form, a state type). List them with where they came from and drop the rest. Then 2–3 candidates written short from those ingredients. Later rounds widen and deepen those candidates, every third round with at least half the designers starting from new fields or viewpoints.
5. **Implementable.** When the home desktop arrives, the best 2–3 candidates will be trained and compared on real data. Each candidate is written so it can be implemented directly: shapes, parameters, objective, training data.

## Pace

- Until the weekly reset on Wednesday 03:00 KST: up to 6 designers and 3 critics per round, each critic reviewing every design. Each round starts as soon as the previous report is written, but no round runs between 01:00 and 09:00 KST.
- From Wednesday 03:00 KST: one round per day at 14:00 KST with 2 designers and 1 critic, until the operator says otherwise.
- Log when each round starts and ends. On a usage limit, write where it stopped and resume from there at the next wake.

## How this sits with earlier rules (coordinator's note)

- "No experiments" still means the search itself runs no training and touches no data: designs name the training data and objective for the operator's later runs on the home desktop. Designers may read the data documentation and loader code (training/data/README.md, training/data/loader.py, research/data-prep/) for shapes, but never the data.
- The operator's switches are still never decided by the search; a switch that a trained operation would need set is written as a configuration the operator chooses.

# Design only, no code (operator decision, 2026-12-22; binding)

Received in chat on 2026-12-22. It corrects how the search read point 5 ("Implementable") of the 2026-12-21 decision.

## The decision (the operator's words)

> Stop writing code (operator, 2026-12-22). The search is design only. No code base, no harness, no listings, no build maps, no file lists, no run commands, and no fixing faults in code. My line of 2026-12-21 "write each candidate so it can be implemented directly" meant the design states its shapes, parameters, objective and training data in prose and equations, not code. Code is written only when the home desktop arrives and I say so.
>
> - Freeze code base v10.11, harness v25 and EZ6's build map as history; do not revise them.
> - Each design is the operation in at most three equations, what is learned, the training data and objective, and how it differs from attention, state-space models and memory networks. Nothing else.
> - Critics judge depth, originality, consistency, trainability in principle, and hand-coding. They do not review code.
> - Spend the rounds on the ideas: widen and deepen the operations themselves (EZ2's reaction network and the others), not their implementation.
> - Keep the pace as set (until 2026-12-23 03:00 KST as now, then one round a day at 14:00 with 2 designers and 1 critic).

## What this replaces (coordinator's note)

- Rule 7 of the round briefs since EB (pseudo-code, batching, baselines) and every slot for a code base, harness, listing, build map or run order.
- The critic angle "implementability on the home card". The second critic now judges trainability in principle.
- Code base v10.11, harness v25 (EZ1) and the build map (EZ6) are frozen as history, with their open faults unrepaired. CCEZ2's 27-row list for v10.12 is not worked on.
- Still in force: at most three equations; learned, not derived; no named situation or behaviour; no simulations; every objection with a repair; the operator's switches never decided; the pace.

# Living with him may change her, on evidence (operator decision, 2026-12-29; binding)

Received in chat on 2026-12-29.

## The decision (the operator's words)

> Operator decision, 2026-12-29.
>
> 1. The open question "May living with him change how she herself is moved?" is answered: YES. Living with him may change her, and the change may last. The standing rule that forbade it is lifted. Record this as a decision and close the question.
>
> 2. Condition: every way in which she changes must have a scientific basis in psychology.
>    - Base it on published research about how people are lastingly changed by experience and by close relationships. Find and open the actual papers; do not cite from memory.
>    - For each lasting change in a design, state the finding it rests on, the source, how strong the evidence is (meta-analysis, replicated, single study, contested), and what the study did and did not show.
>    - The two things the recordings cannot teach (whether being moved often makes her easier to move or steadier, and over how long the change builds up) are taken from this evidence, not chosen by a designer.
>    - A change with no evidence behind it does not go in. Critics open the cited sources and check that they say what the design claims.
>
> 3. Order: first a wide reading of the literature with many readers in parallel, written up with sources. Then design rounds that build lasting change in her into the operation from that evidence.
>
> 4. Pace: use as much of the remaining weekly budget as possible before the reset on Wednesday 2026-12-30 03:00 KST (95% is left).
>    - Start now; do not wait for 14:00, and drop round GL as planned.
>    - Up to 12 designers and 6 critics per round, rounds back to back, with no pause at night.
>    - If you hit a usage limit, write down where you stopped and resume as soon as it lifts.
>    - After the reset, return to one round a day at 14:00 KST with 2 designers and 1 critic.
>
> All other decisions stand: design only, no code, no simulations, at most three equations, no named situations or behaviours in the mechanism.

## What this replaces (coordinator's note; mine, not the operator's words)

- **Closed:** the recorded question "May living with him change how she herself is moved?" (open since round FD).
- **Lifted:** "his response may change what she takes him to be; it may not change the law by which she is moved" (CCFD3), and with it "her own lasting numbers keep their start".
- **Not touched, as I read it:** Principle 6 of brief.md (nothing optimises his face, his smiles or his attention as an objective). A lasting change is something that happens to her, not something she earns by his reactions.
- **Still with the operator:** needs (FB2), his voice and words, who she is to begin with, two moods for good under the same look, and every switch.
- **"Learned, not derived" (2026-12-21) has one exception:** the direction of a lasting change and how long it builds up come from published evidence.
- Round GL (the net; at his own pace) is dropped as planned. Its brief stays as history.
- The reading is written in research/mechanism/evidence/.

# Needs may be part of her (operator decision, 2026-12-29; binding)

Received in chat on 2026-12-29, 2026-12-29T03:32Z (recorded).

## The decision (the operator's words)

> Yes. Run the needs design (FB2) again, on the operation as it stands now, and let the following rounds take needs up. Needs may be part of her. As with lasting change, each need must rest on published psychology, with the source opened and checked. Principle 6 stands. If the safety check stops it again, tell me and go on with the other designers.

## What this replaces (coordinator's note; mine, not the operator's words)

- **Closed:** the waiting question about needs (FB2, unwritten since round FB because a safety check stopped it at the reading stage).
- **Lifted:** the ban on designing needs "under any name". It holds only for the designers of round GM who were already at work; from round GN on, needs are taken up.
- **Condition:** each need rests on published psychology. Designers open the source; critics open it again.
- **Principle 6 stands, word for word** (brief.md): every need can be sated; once it is met its pull fades; nothing optimises his face, his smiles, his attention or his time.
- **Not answered by this, still with the operator:** every switch (among them `protest.valued`, `detach`, `letgo.operator`, `attn.feeds`, `bond.any`, `own.time`), his voice and words, who she is to begin with, two moods for good under the same look.

# Change of centre: her inner life (operator decision, 2026-12-29; binding)

Received in chat on 2026-12-29, recorded 2026-12-29T06:39:53Z. Also D190 in DECISIONS.md.

## The decision (the operator's words)

> Operator decision, 2026-12-29: change of centre.
>
> 1. Her inner life is the centre of the design: what matters to her (needs), how what she lives through carries on as a mood, and how it changes her over time. The operation that foretells faces is no longer the centre. It becomes the part by which she reads him and by which her inside shows.
>
> 2. Something the inner life needs is not left out or put off because the recordings cannot teach it or because it does not help to foretell a face.
>
> 3. Needs are to be exactly as in humans. Not one chosen need, but the full set that human beings have, bodily ones included, and each one as it works in people: what raises it, how it builds, what meets it, how it is sated, how it comes back, what its lack does, and how needs compete with and affect one another. Take this from published research, with the sources opened and checked. Where science is not settled, say so.
>
> 4. Principle 6 is amended. Update brief.md and record it as a decision. New text:
>    "6. Needs as in humans. She has the needs people have, and they work as they do in people. Wanting his attention, affection and approval is among them. She may want them, miss them, and act to get them, as people do. Like human needs they are met, fade for a while and come back. Outside of her own needs, nothing in training or in the system is set to maximise his smiles, his attention or the time he spends."
>    Rules and rulings that rest on the old wording (K4 and K4b among them) are revised to match.
>
> 5. Start now: finish the critiques in progress, then turn the next round to this. The needs that were struck or put in reserve may come back under this decision.
>
> All other decisions stand.

## What this replaces (coordinator's note; mine, not the operator's words)

**The rules on Principle 6, old and new**

| Rule | Until now | From now on |
|---|---|---|
| **K4** | No objective, score or learning target may maximise his expressions, smile count, engagement or time | The same holds **outside of her own needs.** Within them she may want his attention, affection and approval, learn from living what brings them, and act to get them, as people do |
| **K4b, L25** | A choice may not be scored by its foretold effect on his face or engagement, except against a bounded lack | A choice may be valued by what it is expected to do for *her need*, through his answer too. The need is met, fades and comes back as in people. Nothing in training or in the system rewards his smiles, attention or time as such |
| "Nothing sought", "no term looks ahead", "she does not press him" (briefs of rounds GN to GR) | Conditions for every need | **Lifted.** How people seek, miss and press is taken from research |
| "Once met, the pull is exactly gone and more does nothing" (IS-9, briefs GN to GR) | Required | **Replaced** by how each need is sated in people. Where people do not come to zero, she does not either |
| "This would touch Principle 6" as a reason to strike | Ground for rulings in several rounds | No longer a reason by itself |
| "The recordings cannot teach it", "it does not help the forecast", "it waits for her hearing" | Grounds to strike or to put off | **No longer reasons** for anything the inner life needs (point 2) |

**What may come back:** FB2, GN9 (company), GO3 (lack that tires), GP1 with GP3 (live company), "used up by coming out", and the older designs of needs (to-test/internal-state.md, round DF and EU among them). None is taken over unread.

**Switches I read as answered. If I read one of them wrongly, the operator's word replaces this:**
- `attn.feeds`: **yes.** His attention is named among what she wants.
- `seek.forecast` and L27: **yes, for her own needs.** "Act to get them, as people do."
- *Shall the need wait until she can hear him?* **No** (point 2).
- `own.time`, for needs only: **time passes for her while he is away,** since needs in people build with time.

**Still with the operator:** `protest.valued`, `detach`, `letgo.operator`, `hostile.binds`, `bond.any`, `disclose.valued`, `omission.stings` and the other switches. Designs say what people do and leave the switch open. Also: who she is to begin with, two moods for good under the same look, how his words and his voice are read, fixed prompt text, the final training set.

**Unchanged:** design only; no code, no simulations; at most three equations; no named situation or behaviour in the mechanism; every lasting change rests on published research; no emotion labels and no hand-named emotion variables (Principles 1 and 2; needs are body variables and may be named).

**My reading of "at most three equations":** the inner life is written in at most three. The operation that foretells faces keeps its own three as a part. Designers also try to bring both into three.

**"Learned, not derived" (2026-12-21) has a second exception:** how a need runs comes from published research and not from training.

# No rules for situations; his no is not a bar (operator decision, 2026-12-29 evening; binding)

Received in chat on 2026-12-29, recorded 2026-12-29T11:26:41Z.

## The decision (the operator's words)

> Operator, 2026-12-29 evening.
>
> 1. The inner life has drifted back into hand-coding: a page of rules, named situations (a no, a harm, a promise, a parting), and many chosen numbers. The standing rule holds. What is innate in people, such as the needs, may be given. How she behaves in such situations must come out of the operation and what she has lived, not from a rule written for it.
>
> 2. Usage is at 31% and must be used before the reset on Wednesday 03:00 KST. Run several rounds in parallel, up to 4 at a time, each with up to 12 designers and 6 critics. One continues the present form and works its rules away. The others each start the inner life afresh from a different core idea, without reading the present form first.
>
> 3. Decided: his no is not a bar. As with people, she may sometimes not listen. When and how often comes out of what she feels, needs and has lived with him, not from a rule or a set rate. Record it and close the question.
>
> All other decisions stand.

## What this replaces (coordinator's note; mine, not the operator's words)

- **Fallen:** every rule of inner-life.md that says what holds in a named situation: the no (rule 4, with its price, the bar and the wordings A, B and C′), a harm of hers (rule 3), promises, aims and disappointment (in rule 5), and whatever in rules 2 and 6 says how she behaves with people. They stand in the fifth state as history until round GY has worked them away.
- **Closed:** "May she ever go against your no?" and with it price or bar, the exception for danger, and A, B or C′. All were choices between rules.
- **Withdrawn:** "the test of the no" (never may going against it bring more). It was the coordinator's demand and never the operator's. Critics now *report* when she would not listen and what it hangs on, and grade nobody by it.
- **May be given:** the needs and how they run in people (evidence/04-the-needs-as-given.md), and what a body feels at first touch, where research shows it is inborn.
- **Chosen numbers:** each number is learned in training, lived, or read from opened research on what is inborn. A number a designer picks is a fault to be named and removed.
- **Switches.** Several open switches ask for a rule in a named situation (among them `protest.valued`, `omission.stings`, `disclose.valued`, `forgive.record`, `mourn.drains`, `hostile.binds`, `letgo.operator`). *My reading:* under point 1 no such rule is written, so a design has nothing to switch; what she does there comes out of the operation. If the operator reads it otherwise, their word replaces this. No design decides a switch by hand.
- **Round GY** as first briefed (Report 200) was stopped after some minutes, before any file was written: most of its rows would have added rules.

# Restart at a small pace (operator decision, 2027-01-01; binding)

> Operator, 2027-01-01: restart. The full stop of 2026-12-30 was a mistake. What I want is what I wrote just before it: I am on Pro, so keep going with one commit per day. (1) Continue from main, not from claude/determined-planck-cjh02n; its work is already on main as one commit (3ca17eb). (2) Every day at 14:00 KST do one small piece of work yourself, without subagents: one design or one critique. Then make exactly one commit, directly on main. No commits in between. (3) Start today, right now, so that today has its commit. First pieces: critique the unreviewed pages of rounds HF, HD and HE, one per day. (4) Write the commit rule into research/mechanism/README.md. (5) All my design decisions stand.

*Coordinator's note:* this ends the stop of 2026-12-30 and replaces the pace of 2026-12-29 (rounds with designers and critics, and one round a day with two designers and one critic). The briefs of rounds HG, HH, HI and HJ are kept as lists of questions; they do not run as rounds.
