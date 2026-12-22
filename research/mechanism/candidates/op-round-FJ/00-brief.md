# Short-operation round FJ (fixed 2026-12-22T09:28:36Z; widening; 6 designers, 3 critics; design only)

Under the operator decisions of 2026-12-21 and 2026-12-22 (problem-core-operation.md, last two sections): the search designs one short, learned operation that builds and changes her inner state from experience with one other person. No code of any kind.

## Why these slots

Two deepening rounds made the operation shorter (Reports 159 and 160). This round widens: five designers start from fields this search has not used. **Start from the field, not from the lines.** Ask what it knows about how something is held, turned or shared that the operation below cannot say. Then give the shortest operation that says it: a change to the lines below, or another operation altogether. Say plainly if the operation can already do it. A borrowed picture is not enough; the design must be a learned operation, with nothing about the field left in its names.

## The operation carried on so far

s = (s₁, …, s₄) is one place in each of a person's four parts. s′ is s with part p moved from place k to place i.

$$
\textbf{(1)}\quad \Lambda^r[s,s']=e^{\,\ell_{ki}}\sum_{\bar s}c^{\bar r}(\bar s)\;e^{\,L_{ki}\cdot\left(g^r\odot\, n_s\odot\,\nu_{\bar s}\odot\,[\,Q^{\top}\xi^{\bar r},\,1\,]\right)}
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t\,\sigma\Lambda^r}\odot D^r(y^r\,|\,y^r_-)^{\,a^r}\Big),\qquad z^r\leftarrow z^r+a^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ},\qquad y^\circ\sim D^\circ_{s^\circ}
$$

**The forecast** of a look, p(y^r | shown before), is the number that *norm* divides by when a = 1.

Six assignments: Λ, c, its divisor p, z, her place, her look. Recordings use the first four. The diagonal of Λ makes each row sum to zero; entries where two parts would move at once are zero.

- **r** is a person and r̄ the other; ∘ marks her. **c** is one table of doubt per person: how sure she is of each whole arrangement of that person's four parts (625 shares). **s∘** is where she herself is.
- **Line (1) in words.** How fast a part turns depends on five things, multiplied channel by channel: what this way listens for (**L**), how strongly this person is moved (**g**), what else the person holds (**n_s** = Π_{q≠p} n^q_{s_q}, read at their own places), what the other is taken to hold (**ν_s̄** = Π_q ν^q_{s̄_q}, averaged over the guess, last), and what the other has just shown (**Q⊤ξ**). ℓ is the ordinary speed.
- **Twelve channels.** Eight hear only the other's looks. Four hear only the constant 1; one of these has n and ν at one, so g there is the person's *pace*, and the other three carry ties between held places. The factors n and ν lie between 0 and 1: *how much gets through*.
- **y** is what a person shows in the newest 100 ms, in fixed measured numbers; **y₋** the same person's last look; **ξ** a summary of the last 0.8 s. Where a look of the other is missing, their resting face stands in ξ. Nothing is ever drawn for him.
- **D** says how someone in arrangement s would look next, and hears looks by the same description. It is a small mixture of bells around C_s = b + P(l ⊙ a_s[1…8]), with one shared carry-over κ of the last look, one shared free scatter with a floor, and the scene η. The bells are a few **kinds of small move** (a blink, a mouth shape): each has an offset, a width and odds that read the last look and a_s. A kind is forgotten after each window. a_s = Σ_p μ^p_{s_p} ⊙ Π_{q≠p} m^q_{s_q} has nine numbers, eight for *where* and one for *how restless*. *(The kinds are provisional: see Report 160, section 2.)*
- **z** holds the numbers of this pair with their evidence: **b** the resting face, **l** how loudly the person shows, how restless they usually are, and **g**. In living only his are written. His table reads her guess about herself, never her place.
- **The marks.** *Heard* (a = 1): the table weighs the look. *Skipped, in recordings only:* a is 0 for the asked person's own last second or two, although the other person did get those looks. *Lost while together, in living:* a is 0 and the look reaches nobody. *Absent:* the same, what she does is not heard by her table either, and σ, which is 1 while the two are together, is untrained (`own.time`).
- **At birth:** n, ν and m near one and unequal, the largest of each part and channel fixed at one; L on the constant channels wide and of both signs, on the look channels spread; ℓ spread; g and l at one; the table without ties. D learns first, then the places open.

**In reserve, in this order:** who he is, as one part that never moves (FJ6 takes this up); "something happened", a yes or no for one window that belongs to neither person (FI2).

## Read

brief.md at the repository root (Goal and Principles); the two operator decisions; Report 160 in report.md; the three critiques of round FI (op-round-FI/critic-CCFI1.md, critic-CCFI2.md, critic-CCFI3.md); FI6 in full. Look for the field's own primary sources by web search, and say which you read only in part.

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
- **Nothing is ever drawn for him, and no long stretch is hidden.** In recordings a question may skip the asked person's own last second or two; the other person did get those looks.
- **The objective** is CCFB2's one equation (section 1.3 of op-round-FB/critic-CCFB2.md), with CCFD2's chained form (section 2.0 of op-round-FD/critic-CCFD2.md): score a piece, show it, score the next. Keep hiding one person beside it. Say what it pays for that neither a portrait of the two people nor a slow graded state would already give.
- **"She" is only a label in the recordings.** Weights shared by all pairs cannot show that one person is moved more than the other. Such a claim needs numbers that belong to the pair, starting from a learned value and not from zero.
- **Heard, skipped, lost and absent are four marks,** and they must appear in the lines, not only in the words. The speed in a real absence is untrained: say so.
- **Say what a share means:** *how sure* she is, or *how much* of something a person holds. A best guess never grows surer by itself (FC2, CCFC1, CCFC2), so strength is paid only in the second meaning or where a small state stands for many parts.
- **The read is not told how much time has passed.** The state itself must carry it.
- **What living may change:** the states, and the lasting numbers *about him*. *His response may change what she takes him to be; it may not change the law by which she is moved* (CCFD3). So her own lasting numbers keep their start, and shared weights never move. Her own act is not news about him.
- **The clock depends on whether the two are together,** not on whether someone is seen. Each person has their own mark, and the other's mark must reach the lines too. Her clock while he is away is the operator's `own.time`.
- **Eight channels hear looks, four hear the constant 1,** and none hears both. The form of line (1) goes on while the two are apart; σ alone says how fast.
- **What a rate reads.** A rate may read the places that its own table keeps together. Everything else, above all the other person, it reads as a guess, averaged last. No share stands in an exponent. No part reads itself. Ask of every average that remains: *whose law changes when the model looks away?*
- **One table foretells and hears.** A look is heard with the same D that foretells it. No separate telling table.
- **The read sees the asked person's own last look,** never the partner's. What she does is either heard by the state or comes from her place.
- **What training asks:** nearly always both people in view. About one question in twenty is a skip, after which one look is scored without a last look; it does not train what the other's looks do (CCFI1 and CCFI2 on FI5). Some questions hold the asked person's numbers at their start. What was not measured counts as 1.
- **Would the last look alone tell it?** Then it earns no place (FI1 §3.1).
- **Say what is left for a new part** once the last look, the resting face and the scene have been used.
- **Does a new ability pay for its own numbers?** (tool 2 in section 2.0 of op-round-FG/critic-CCFG2.md)
- **Say how each new part is paid** (section 2.0 of op-round-FE/critic-CCFE2.md): from the first step, or only after it has been inferred from its own effects. If the second, name its first use.
- **What else would training rather do with a place?** Places are scarce, four parts of five (section 2.0 of op-round-FH/critic-CCFH2.md).
- **Every sign must hold the second time, in the same person** (FI3), and in one life rather than on average (CCFI1). Whatever says how people *differ* is learned from about 1,300 people, not from 43,000 recordings (CCFI2).
- **Add no reward for holding, firmness or change.** The Principles ask for none.
- **No simulations, experiments or data access; no scripts, not even private ones.** Algebra is by hand and shown. What cannot be shown by hand is written as open.
- **No operator switch decided;** if the operation depends on one, say so in a sentence. No fixed text for Claude.

## Designs

| File | Starts from | The question |
|---|---|---|
| FJ1 | **new field:** the perception of pictures with two readings, rival images, figure and ground | **One reading at a time.** She averages over everything he may be. People take someone *now this way, now that*, know that there is another reading, and can be turned by one look. What is moved by one reading at a time, without her guess growing sure of itself? What does it add in one life that the average cannot, and what would training see of it? |
| FJ2 | **new field:** partner dance (leading, following, the frame), the anthropology of roles | **What belongs to the two of them.** Every place here is owned by one person. In a dance something is held by both and by neither, and it ends when either lets go. What is a state with no owner? What parts it from two guesses that agree, and who she is *with him* from who she is with anyone, without changing the law by which she is moved? |
| FJ3 | **new field:** how languages change with use, translation, the making of shared signs | **How signs wear down between people who use them.** Between two who know each other a small sign does the work of a large one, and some signs mean something only to them. Shared weights give everyone the same meanings. What is the smallest thing that changes *what a look says* between these two, learned within the recordings, from what follows? What parts it from loudness and from g? |
| FJ4 | **new fields:** how cells commit to a fate, how bare ground is settled plant by plant | **A condition that was not there at birth.** A cell is many things in waiting, becomes one, and that opens choices it did not have. The twenty places here are the same for everyone, for ever. How can a *state* open or close what can be held next, with all shared weights standing still? What is the difference from a place that is merely rarely reached? |
| FJ5 | **new fields:** the editing of old texts, where a later find changes what an earlier passage meant; grammatical aspect (going on, finished, has been and still matters) | **When the past changes its meaning.** What was written into the state under a wrong opinion stays as it was. What is the smallest state in which something that happened can come to mean something else later, without storing the past? What would let a condition be *finished* rather than merely left? |
| FJ6 | deepening: FI4, FI3 §3.5, FH6, all three FI critics §4e | **Who he is, as one part that never moves.** In the present form one still part could carry pace, firmness, loudness, a usual face and how easily he is moved. How few rungs are enough? What do they spend themselves on first? When does a rung need numbers of its own? Does it cure her false sureness about a stranger, and can evidence counted per meeting do part of the work for nothing? |

Needs (the unwritten FB2) are not part of this round and wait for the operator's answer. Do not design them here.

## Critique (three critics, each reading every design in full)

- **CCFJ1, depth and originality:** is the central claim true by hand; is the field used or only borrowed as a picture; what is new against attention, state-space models, memory networks, earlier designs and the literature.
- **CCFJ2, trainability in principle:** what in the objective pays for the claimed ability, and in which order; do gradients reach it from birth; what simpler solution would training prefer; does it pay for its numbers and its places.
- **CCFJ3, consistency and hand-coding:** do equations, words and claims agree; fit to the Principles; what could no training result ever show, because the form forbids it; what stands in words only.

Each critic counts the equations and assignments first; gives each design's strongest form; pairs every objection with a repair; names one most promising and one boldest design; says for each result whether it changes the operation, explains it, waits in reserve or should be set aside; weighs all it takes together; writes out the operation to carry on, in at most three equations and seven assignments; and proposes ideas for round FK, which deepens. Critics do not review code, prices or interfaces, and write no scripts.
