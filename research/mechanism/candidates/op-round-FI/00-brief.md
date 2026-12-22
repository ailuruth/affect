# Short-operation round FI (fixed 2026-12-22T09:12:22Z; deepening; 6 designers, 3 critics; design only)

Under the operator decisions of 2026-12-21 and 2026-12-22 (problem-core-operation.md, last two sections): the search designs one short, learned operation that builds and changes her inner state from experience with one other person. No code of any kind.

## Why these slots

Round FH (Report 159) made the operation shorter and left a few sharp faults: places may be spent on what is quick; a common cause passes for influence, support or firmness; people who differ pass for people who change; a new face is heard as if it were known. **Write your lines as a change to the operation below, and say what they add to its length.** Taking something out, or showing that a fault needs no cure, is worth as much as adding.

## The operation

s = (s₁, …, s₄) is one place in each of a person's four parts. s′ is s with one part moved from place k to place i.

$$
\textbf{(1)}\quad \Lambda^r[s,s']=e^{\,\ell_{ki}+L_{ki}\cdot(g^r\odot Q^{\top}\xi^{\bar r})}\sum_{\bar s}c^{\bar r}(\bar s)\prod_{q}M^{q}_{ki}\big[(s,\bar s)_q\big]
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t\,\sigma\Lambda^r}\odot D^r(y^r\,|\,y^r_-)\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(y^r\,|\,\text{shown before}\big)=\sum_s c^r(s)\,D^r_s(y^r\,|\,y^r_-),\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ},\qquad y\sim\begin{cases}D^\circ_{s^\circ}&\text{her own look, in living}\\ p&\text{a hidden look, in recordings only}\end{cases}
$$

Six assignments: Λ, c, z, read, her place, the look. The diagonal of Λ makes each row sum to zero; entries where two parts would move at once are zero.

- **r** is a person and r̄ the other; ∘ marks her. **c** is one table of doubt per person: how sure she is of each whole arrangement of that person's four parts (625 shares). **s∘** is where she herself is.
- **Λ** says how fast each part turns from place to place: a base speed ℓ, what the other's look does (L, through the channels Q), and what the other parts do (M). q runs over the person's own three other parts, read *at their places*, and the four of the other person, read as an *average over the guess*. No part reads itself.
- **y** is what a person shows in the newest 100 ms, in fixed measured numbers, and **y₋** what the same person showed just before. **ξ** sums up the last 0.8 s and has one entry that is 1 while the two are *together*; through g it carries a person's pace.
- **D** says how someone in arrangement s would look next. It is a bell curve around C_s + κ⊙(y₋ − C_s), shifted by the scene η. Each arrangement has nine numbers, a_s = Σ_p μ^p_{s_p} ⊙ Π_{q≠p} m^q_{s_q}: eight for *where* the look goes, C_s = b + P(l ⊙ a_s[1…8]), and one for *how restless* it is, added to the log-width, with a floor. The factors **m** say how much each held place lets the other parts show. The scatter has two shares: one of each measured number by itself, and one that runs along the eight directions of P *(this second share comes from one critic and is examined in FI1)*. What was not measured counts as 1. The same D foretells a look and hears it.
- **z** holds the numbers of this pair with their evidence: **b** the resting face and **l** how loudly the person shows, read together, and **g** how much each channel of the other's look moves them. In living only his are written. His table reads her guess about herself, never her place.
- **The three marks.** *Seen:* D weighs the look. *Hidden, in recordings only:* the look is drawn from the forecast and both people respond to it as if seen; several such courses run side by side, each with its own z, and the first real look at a return is scored without y₋. *Not seen while together, in living:* nothing is ever drawn for him; D is 1 and he pushes nothing. *Absent:* the same, and σ, which is 1 while the two are together, is untrained (`own.time`).
- **At birth:** M and m near one and unequal, one factor in each voice fixed, ℓ spread, the size of L spread over the parts, widths equal, g and l at one, the table without ties.

**In reserve, in this order:** a second road (FH2), which lets a part move for more than one reason; firmness of him (FH6), a place that never moves.

## Read

brief.md at the repository root (Goal and Principles); the two operator decisions; Report 159 in report.md; the three critiques of round FH (op-round-FH/critic-CCFH1.md, critic-CCFH2.md, critic-CCFH3.md); FH1 in full; and the designs your row builds on, in full.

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
- **A hidden stretch is not an absence.** In a hidden stretch the people went on unseen by the model only, so their looks are drawn from the forecast, several courses side by side, each with its own z. **In living nothing is ever drawn for him.**
- **The objective** is CCFB2's one equation (section 1.3 of op-round-FB/critic-CCFB2.md), with CCFD2's chained form (section 2.0 of op-round-FD/critic-CCFD2.md): score a piece, show it, score the next. Keep hiding one person beside it. Say what it pays for that neither a portrait of the two people nor a slow graded state would already give.
- **"She" is only a label in the recordings.** Weights shared by all pairs cannot show that one person is moved more than the other. Such a claim needs numbers that belong to the pair, starting from a learned value and not from zero.
- **Seen, hidden and absent are three marks,** and all three must appear in the lines, not only in the words. The speed in a real absence is untrained: say so.
- **Say what a share means:** *how sure* she is, or *how much* of something a person holds. A best guess never grows surer by itself (FC2, CCFC1, CCFC2), so strength is paid only in the second meaning or where a small state stands for many parts.
- **The read is not told how much time has passed.** The state itself must carry it.
- **What living may change:** the states, and the lasting numbers *about him*. *His response may change what she takes him to be; it may not change the law by which she is moved* (CCFD3). So her own lasting numbers keep their start, and shared weights never move. Her own act is not news about him.
- **The clock depends on whether the two are together,** not on whether someone is seen. Each person has their own mark, and the other's mark must reach the lines too. Her clock while he is away is the operator's `own.time`.
- **The entry in what a person shows** is 1 while the two are together. It carries pace, and says nothing about whether the model sees.
- **What a rate reads.** A rate may read the places that its own table keeps together. Everything else, above all the other person, it reads as a guess, averaged last. No share stands in an exponent. No part reads itself. Ask of every average that remains: *whose law changes when the model looks away?*
- **One table foretells and hears.** A look is heard with the same D that foretells it. No separate telling table.
- **The read sees the asked person's own last look,** never the partner's. What she does is either heard by the state or comes from her place.
- **What training asks:** mostly both people in view. Hiding someone adds no evidence, only emphasis on what lasts (CCFH1 §4a, CCFH3 §4a); after a gap only a short piece is scored. Some questions hold the asked person's numbers at their start. What was not measured counts as 1.
- **Say what is left for a new part** once the last look, the resting face and the scene have been used.
- **Does a new ability pay for its own numbers?** (tool 2 in section 2.0 of op-round-FG/critic-CCFG2.md)
- **Say how each new part is paid** (section 2.0 of op-round-FE/critic-CCFE2.md): from the first step, or only after it has been inferred from its own effects. If the second, name its first use.
- **What else would training rather do with a place?** Places are scarce, four parts of five (section 2.0 of op-round-FH/critic-CCFH2.md).
- **Would a mixture of different people show the same sign?** Ask it of every sign you claim (CCFH1, on FH4).
- **Add no reward for holding, firmness or change.** The Principles ask for none.
- **No simulations, experiments or data access; no scripts, not even private ones.** Algebra is by hand and shown. What cannot be shown by hand is written as open.
- **No operator switch decided;** if the operation depends on one, say so in a sentence. No fixed text for Claude.

## Designs

| File | Builds on | The idea and its questions |
|---|---|---|
| FI1 | CCFH2 §2.0, FH4, FG6 | **What a place is for.** Faces move as wholes, and quick places are paid far better than lasting ones. Is the scatter along P right, enough, and the shortest form? What in the *form* of D could take what is quick (mouth shapes, blinks), so that places are left for what lasts, without a rule about speed set by us? What would a trained table look like if it failed? |
| FI2 | CCFH1 §4e, CCFH3 §4h, FH1, FH5, FH6 | **Something happened.** A joke, a noise or a new turn strikes two parts, or two people, at once, and is booked as one moving the other. What is the smallest form in which one unseen cause can strike several, without naming it? What parts it from influence, support and firmness? What would she then live differently? |
| FI3 | CCFH1 §2 (FH4) and §6, FH3 §3.4, FH6, FH4 §3.4 | **People who differ, people who change.** Pace, readiness to open, loudness and firmness differ between people, and a mixture of people can look like a change within one. Which signs survive? Where should pace live: in g on the "together" entry, in z, or as a place that never moves? Can one number carry two of these honestly? |
| FI4 | FH4 §3.3, FG6, CCFH2 §2 (FH4), CCFH3 §2 (FH4) | **A face not yet known.** z keeps how sure she is of his resting face, and hearing ignores it, so at the start of every acquaintance she is too sure of what she sees. Can D use that doubt, without a resting face for each arrangement? What does getting to know someone then look like, and what is left when the resting face itself drifts? |
| FI5 | FH1, FH5 §3.4, CCFH1 §4a, CCFH2 §2.0 and §6, CCFH3 §4a | **What hiding is for.** If hiding holds no evidence, which slow things does full view drown out when the operation is too small, which way does the emphasis bend them, and how little is enough? Could the draw leave the lines altogether? And in living, when his face is lost for ten seconds while they are together: what should happen, and is anything trained for it? |
| FI6 | CCFH3 §4g, FH5 §3.5, FG3 | **The smallest operation.** Take out own ties, or the other person's voices, or the draw, or her place, one at a time. Which ability that the Principles ask for is missing first, and what brings back just that? What does her own place do that her guess about herself cannot, if no look of hers can show it? Can she and a hidden person be one and the same rule? |

Needs (the unwritten FB2) are not part of this round and wait for the operator's answer. Do not design them here.

## Critique (three critics, each reading every design in full)

- **CCFI1, depth and originality:** is the central claim true by hand; what is new against attention, state-space models, memory networks, earlier designs and the literature.
- **CCFI2, trainability in principle:** what in the objective pays for the claimed ability, and in which order; do gradients reach it from birth; what simpler solution would training prefer; does it pay for its numbers and its places.
- **CCFI3, consistency and hand-coding:** do equations, words and claims agree; fit to the Principles; what could no training result ever show, because the form forbids it; what stands in words only.

Each critic counts the equations and assignments first; gives each design's strongest form; pairs every objection with a repair; names one most promising and one boldest design; says for each result whether it changes the operation, explains it, waits in reserve or should be set aside; writes out the operation to carry on, in at most three equations and seven assignments; and proposes ideas for round FJ, which widens: at least half its slots start from new fields or viewpoints. Critics do not review code, prices or interfaces, and write no scripts.
