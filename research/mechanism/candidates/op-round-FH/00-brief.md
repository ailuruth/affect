# Short-operation round FH (fixed 2026-12-22T08:57:54Z; deepening; 6 designers, 3 critics; design only)

Under the operator decisions of 2026-12-21 and 2026-12-22 (problem-core-operation.md, last two sections): the search designs one short, learned operation that builds and changes her inner state from experience with one other person. No code of any kind.

## Why these slots

Round FG (Report 158) ended with all three critics writing the same operation. This round asks what is still wrong with it, what it still forbids, and whether all of it is needed. **Write your lines as a change to it, and say what they add to its length.** Showing that a part is idle, or making it shorter, is worth as much as adding to it.

## The operation

s = (s₁, …, s₄) is one place in each of a person's four parts. s′ is s with one part moved from place k to place i.

$$
\textbf{(1)}\quad u^r=g^r\odot Q^{\top}\xi^{\bar r},\qquad \Lambda^r[s,s']=e^{\,\ell_{ki}+L_{ki}\cdot u^r}\sum_{\bar s}c^{\bar r}(\bar s)\prod_{q}M^{q}_{ki}\big[(s,\bar s)_q\big]
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t[\,\sigma\Lambda^r+h^r\mathrm{diag}(Fu^r)]}\odot D^r(y^r\,|\,y^r_-)\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(y^r\,|\,\text{shown before}\big)=\sum_s c^r(s)\,D^r_s(y^r\,|\,y^r_-),\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ}
$$

Six assignments (u, Λ, c, z, read, s), five of them trained. The diagonal of Λ makes each row sum to zero; entries where two parts would move at once are zero.

- **r** is a person and r̄ the other; ∘ marks her. **c** is one table of doubt per person: how sure she is of each whole arrangement of that person's four parts (625 shares). **s∘** is where she herself is.
- **Λ** says how fast each part turns from place to place: a base speed ℓ, what the other's look does (L), and what the other parts do (M). q runs over the person's own three other parts, read *at their places*, and the four of the other person, read as an *average over the guess*. No part reads itself.
- **y** is what a person shows in the newest 100 ms, in fixed measured numbers, and **y₋** what the same person showed just before. **ξ** sums up the last 0.8 s and has one entry that is 1 while that person is seen.
- **D** says how someone in arrangement s would look next. It is a bell curve around C_s + κ⊙(y₋ − C_s), shifted by the scene η, with C_s = b + P(l ⊙ Σ_p μ^p_{s_p} ⊙ Π_{q≠p} m^q_{s_q}). The factors **m** say how much each held place lets the other parts show. Its width adds a small number per held place, with a floor. D is 1 while the person is not seen. The same D foretells a look and hears it.
- **z** holds the numbers of this pair with their evidence: **b** the resting face and **l** how loudly the person shows, read together, and **g** how much each channel of the other's look moves them. In living only his are written. His table reads her guess about herself, never her place.
- **F** is what the partner's look tells, used only in recordings while a person is withheld from the model (h = 1). **σ** is 1 while the two are together; apart, it is untrained (`own.time`).
- **At birth:** M and m near one and unequal, ℓ spread, the size of L spread over the parts, widths equal, the table without ties.

## Read

brief.md at the repository root (Goal and Principles); the two operator decisions; Report 158 in report.md; the three critiques of round FG (op-round-FG/critic-CCFG1.md, critic-CCFG2.md, critic-CCFG3.md); FG3 in full; and the designs your row builds on, in full.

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
- **What a rate reads.** A rate may read the places that its own table keeps together. Everything else, above all the other person, it reads as a guess, averaged last. No share stands in an exponent. No part reads itself. Ask of every average that remains: *whose law changes when the model looks away?*
- **One table foretells and hears.** A look is heard with the same D that foretells it. No separate telling table.
- **The read sees the asked person's own last look,** never the partner's. What she does is either heard by the state or comes from her place.
- **What training asks:** both seen; one plain and then acted on; one hidden; both hidden, sometimes for most of a recording; and some with the asked person's numbers held at their start. A window that was not measured counts as not seen.
- **Say what is left for a new part** once the last look, the resting face and the scene have been used.
- **Does a new ability pay for its own numbers?** (tool 2 in section 2.0 of op-round-FG/critic-CCFG2.md)
- **Say how each new part is paid** (section 2.0 of op-round-FE/critic-CCFE2.md): from the first step, or only after it has been inferred from its own effects. If the second, name its first use.
- **Add no reward for holding, firmness or change.** The Principles ask for none.
- **No simulations, experiments or data access; no scripts, not even private ones.** Algebra is by hand and shown. What cannot be shown by hand is written as open.
- **No operator switch decided;** if the operation depends on one, say so in a sentence. No fixed text for Claude.

## Designs

| File | Builds on | The idea and its questions |
|---|---|---|
| FH1 | FG3 §3.6, FG5, CCFG1 §4e, CCFG2 §4e | **Between two people.** Two guesses can talk each other into firmness where no look checks them. CCFG1 suggests that his table should hear only her looks and not the guess about her; then nothing runs in a circle. What does he lose, and can one set of weights still serve both seats? Is there a small form that can say *both well or both not, I do not know which*? Whose law changes when the model looks away? |
| FH2 | FG4 §3.6, FG3, CCFG3 §6 | **Two things acting together.** Two held things now act on one way only by the product of what each does alone. What is the smallest form that frees this for pairs: something that needs both neighbours, or that two pulls kindle? Does it pay for its numbers, and what is its first use? Is a further place, or another part in between, already enough? |
| FH3 | FG4, FG1, CCFG2 §2.0 (tool 1) | **What a move tells about its cause.** With own places read, staying, going and hesitating all tell something about what is not shown. How much of an unshown part can be read this way within one recording? When is it mistaken for the other's influence, or for a slow person? Can she read that he was torn? |
| FH4 | FG2, FG6 §3.4, CCFG1 §2 (FG2), CCFG2 §2 (FG2) | **Behind a quiet face.** The holding-back factor, the width by place and speaking all explain why a face says little. Which moments part them? What comes back when a quiet stretch ends? Do looks that say nothing part *my act moved me* from *my act showed more of me*, and what follows for what she shows? |
| FH5 | FG3, CCFG1 §6, CCFG2 (FG3, step 7) | **What pays for ties.** Training may stop at one slow leader with followers, or at one ladder of "all, most, half", and never reach parts that support each other. What tells the three apart, and what pays for the step? Voice and face are the two halves of a person that can be seen apart: can they give ties a pull from birth? If the table stays a product, what could be taken out of the operation? |
| FH6 | FG3, FG5, CCFG1 §6, CCFG3 §6 | **How firmly a person hangs together.** One number about *him* for how strongly his parts hold each other: what parts it from his loudness, and can it be learned in an evening? And the size: four parts are fixed. Can parts be kept in one table only where they touch, without a rule set by us and without false firmness inside a person? |

Needs (the unwritten FB2) are not part of this round and wait for the operator's answer. Do not design them here.

## Critique (three critics, each reading every design in full)

- **CCFH1, depth and originality:** is the central claim true by hand; what is new against attention, state-space models, memory networks, earlier designs and the literature.
- **CCFH2, trainability in principle:** what in the objective pays for the claimed ability, and in which order; do gradients reach it from birth; what simpler solution would training prefer; does it pay for its numbers.
- **CCFH3, consistency and hand-coding:** do equations, words and claims agree; fit to the Principles; what could no training result ever show, because the form forbids it.

Each critic counts the equations and assignments first; gives each design's strongest form; pairs every objection with a repair; names one most promising and one boldest design; says for each result whether it changes the operation, explains it, waits in reserve or should be set aside; writes out the operation to carry on, in at most three equations and seven assignments; and proposes ideas for round FI, which deepens again. Critics do not review code, prices or interfaces, and write no scripts.
