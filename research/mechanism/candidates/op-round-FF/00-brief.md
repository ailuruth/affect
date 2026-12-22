# Short-operation round FF (fixed 2026-12-22T08:28:38Z; deepening; 6 designers, 3 critics; design only)

Under the operator decisions of 2026-12-21 and 2026-12-22 (problem-core-operation.md, last two sections): the search designs one short, learned operation that builds and changes her inner state from experience with one other person. No code of any kind.

## Why these slots

Round FE (Report 156) ended in one operation, which two critics wrote independently. This round tests and deepens it. **Write your lines as a change to that operation, and say what they add to its length.** Making it shorter, or showing that a part of it is idle, is worth as much as adding to it.

## The operation

$$
\textbf{(1)}\quad u^r=\frac{z^r_{1:8}}{z^r_{9:16}}\odot Q^{\top}\xi^{\bar r},\qquad \Lambda^r[k,i]=e^{\,L_{ki}\cdot(\omega^r,\,\omega^{\bar r},\,u^r)}\prod_{q}\big(M^{q}_{ki}\cdot c_q\big)
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t[\,\sigma\Lambda^r+\mathrm{diag}(E\xi^r+h^rFu^r)]}\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(Y^r_j\mid Y^r_{<j}\big)=\sum_{s}c^r(s)\,D(s,\eta^r)_j,\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ_s}
$$

Six assignments (u, Λ, c, z, read, s), five of them trained. The diagonal of Λ makes each row sum to zero.

- **r** is a person and r̄ the other; ∘ marks her. **c** is the guess about a person: four pools of five shares, each share saying *how sure*. **s** is where she herself is: one place in each pool.
- **ξ** is what a person shows, with one entry more that is 1 while that person is seen (CCFE3), so a still face can say something. ξ is zero when the person is not seen. **ω** is *seen*, *hidden* or *absent*, one mark per person.
- **Λ** says how fast each place turns into each other place. The marks and his acts drive it, and so does the average over what is held elsewhere (q: her three other pools, and the four pools held for him). No pool reads itself.
- **E** is what a person's own look tells about that person. **F** is what the partner's look tells, and **h** is 1 only in recordings and only while r is withheld from the model.
- **z** holds the numbers that belong to this pair. In living only his are written. His row reads her guess about herself, never her place.
- **σ** is 1 while the two are together. Apart, it is untrained (`own.time`).

## Read

brief.md at the repository root (Goal and Principles); the two operator decisions; Report 156 in report.md; the three critiques of round FE (op-round-FE/critic-CCFE1.md, critic-CCFE2.md, critic-CCFE3.md); FE1 in full; and the designs your row builds on, in full.

## What a design file contains, and nothing else

1. **The operation** in at most three equations, first. Standard primitives may be used by name. Count honestly how many assignments are packed into the lines, and aim for **seven or fewer**.
2. **What is learned:** state, inputs, outputs and parameters, with shapes in prose.
3. **The training data and the objective,** and why training would lead to the ability the design claims.
4. **How it differs** from attention, state-space models, memory networks and the nearest earlier design: what it can represent that they cannot, or a plain statement that it cannot. Look for close relatives by web search.

Hand proofs and reasoning that support these belong with them. Answer the critics' objections to the designs you build on in the text, where they apply. A file a person can read in ten minutes.

**Not in a file:** code, pseudo-code, listings, interfaces, test procedures, prices, token counts, tables of settings.

## Rules

- **Learned, not derived;** no named situation, behaviour or emotion category; nothing rewards the other person's expressions, and the forecast never trains her own acts through his response.
- **The question to ask of every constant, sign, range and tied weight** (from CCFA3): *what could no training result ever show, because this forbids it?* Free it, or say plainly that it is form and why.
- **What the recordings are** (research/seamless-interaction.md): 100 ms windows of two people, recordings of about three to five minutes, each from a new prompt. Session order, order within a session and dates were **not** released. So: order and consequence can be learned only inside one recording; joining recordings teaches only what is the same in both; nothing here teaches what longer time apart does. Say in one sentence what your design leaves to the form for a real absence.
- **A hidden stretch is not an absence.** In a hidden stretch the people went on unseen. The operation is told which of the two it is.
- **The objective** is CCFB2's one equation (section 1.3 of op-round-FB/critic-CCFB2.md), with CCFD2's chained form (section 2.0 of op-round-FD/critic-CCFD2.md): score a piece, show it, score the next. Keep hiding one person beside it. Say what it pays for that neither a portrait of the two people nor a slow graded state would already give.
- **"She" is only a label in the recordings.** Weights shared by all pairs cannot show that one person is moved more than the other. Such a claim needs numbers that belong to the pair, starting from a learned value and not from zero.
- **Seen, hidden and absent are three marks,** and all three must appear in the lines, not only in the words. The speed in a real absence is untrained: say so.
- **Say what a share means:** *how sure* she is, or *how much* of something a person holds. A best guess never grows surer by itself (FC2, CCFC1, CCFC2), so strength is paid only in the second meaning or where a small state stands for many parts.
- **The read is not told how much time has passed.** The state itself must carry it.
- **What living may change:** the states, and the lasting numbers *about him*. *His response may change what she takes him to be; it may not change the law by which she is moved* (CCFD3). So her own lasting numbers keep their start, and shared weights never move. Her own act is not news about him.
- **The clock depends on whether the two are together,** not on whether someone is seen. Each person has their own mark, and the other's mark must reach the lines too. Her clock while he is away is the operator's `own.time`.
- **What is seen needs no witness.** The partner's look *tells* about a person only while that person is withheld from the model, and only in recordings. Otherwise it can only *move* them.
- **What a person shows has one entry that says "seen",** so a still face can tell something and a hidden one cannot.
- **Rates average over what other parts hold.** No share stands in an exponent. No pool reads itself.
- **Say how each new part is paid** (section 2.0 of op-round-FE/critic-CCFE2.md): from the first step, or only after it has been inferred from its own effects. If the second, name its first use.
- **Add no reward for holding, firmness or change.** The Principles ask for none.
- **No simulations, experiments or data access; no scripts, not even private ones.** Algebra is by hand and shown. What cannot be shown by hand is written as open.
- **No operator switch decided;** if the operation depends on one, say so in a sentence. No fixed text for Claude.

## Designs

| File | Builds on | The idea and its questions |
|---|---|---|
| FF1 | FE1, FE2, CCFE1 §4c, CCFE2 §2.1 | **What is seen needs no witness.** Does the rule on F really move his effect into the table she lives by, also in slow pools? How large does false influence become when he saw more than the model did, or when one event moved both? What does the "seen" entry earn, and how far does it fix the quantities by itself? Answer CCFE3 §4c: could two models with the same forecasts still give her two different lives? |
| FF2 | FE1, FE4, FE5, CCFE1 §4b | **Where, but not how fast.** Another part may decide where she is drawn, but not how fast she leaves: that is the class in which doubt stays exact. What is the smallest departure that still allows being shaken? How far does the averaged product err with several unequal voices? For which ways of hearing is the average of her courses exactly the guess? |
| FF3 | FE1 §3.5, CCFE3 T4 | **What only she knows.** When does a place that never shows change what she later does? Is her place worth its length, against CCFE3's five-assignment form? And the other side: can her *not knowing* how he is move her by itself, honestly, and what must be true of people for a recording to show it? |
| FF4 | FE3, FE4, CCFE2 §2.0 | **A first use for hidden things.** What must be inferred from its own effects has no pull at birth. Find the general shape that gives a hidden thing a use from the first step, as FE3's case has. Try it on a whole that several parts share. Can what governs come from the present and also be shared? |
| FF5 | FE6, CCFE1, CCFE2 §4d | **His own dictionary, and her looks as an experiment.** Numbers for what *his own* look says about him: when are they more than "he goes on as he is", and how little ordinary behaviour anchors them? In living her looks are drawn from her state: what can they teach about him that no recording can, within the rule that only numbers about him are written? |
| FF6 | FE3, CCFE1 §2, CCFE3 T3 | **Cases that follow one another.** A law may rest elsewhere than at its own case, so one case can lead to another, and a round of cases becomes possible. Which orders can one pool of five come to have, and how are they read from the weights? When must another part's state turn an act's aim round, and what is the smallest term that allows it? |

Needs (the unwritten FB2) are not part of this round and wait for the operator's answer. Do not design them here.

## Critique (three critics, each reading every design in full)

- **CCFF1, depth and originality:** is the central claim true by hand; what is new against attention, state-space models, memory networks, earlier designs and the literature.
- **CCFF2, trainability in principle:** what in the objective pays for the claimed ability, and in which order; do gradients reach it from birth; what simpler solution would training prefer.
- **CCFF3, consistency and hand-coding:** do equations, words and claims agree; fit to the Principles; what could no training result ever show, because the form forbids it.

Each critic counts the equations and assignments first; gives each design's strongest form; pairs every objection with a repair; names one most promising and one boldest design; says for each result whether it changes the operation, explains it, or should be set aside; writes out the operation to carry on, in at most three equations and seven assignments; and proposes fields and viewpoints for round FG, which widens: at least half of its designers start from new ones. Critics do not review code, prices or interfaces, and write no scripts.
