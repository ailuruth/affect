# Short-operation round FK (fixed 2026-12-22T09:45:08Z; deepening; 6 designers, 3 critics; design only)

Under the operator decisions of 2026-12-21 and 2026-12-22 (problem-core-operation.md, last two sections): the search designs one short, learned operation that builds and changes her inner state from experience with one other person. No code of any kind.

## Why these slots

Round FJ widened, and the three lines held (Report 161). What it changed is around them: how long a face may carry itself, and how training treats the person who stands for her. This round takes both apart, makes the first item of the reserve ready, and asks again what can go. **A design that only makes the operation longer needs a very good reason.** Showing that the present lines already do something, or cannot, is a full result.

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
- **D** says how someone in arrangement s would look next, and hears looks by the same description. It is a small mixture of bells around C_s = b + P(l ⊙ a_s[1…8]), with one shared carry-over κ of the last look, one shared free scatter with a floor, and the scene η. The bells are a few lean **kinds of small move** (a blink, a mouth shape). Each has an offset, a width and odds that read the last look and a_s, and is forgotten after each window. **Their average offset is taken out again:** a kind may say that the next look will be *here or there*, but not that it will on average be further out. With κ at most 0.8, a deviation that no place holds is on average down to a tenth after one second. a_s = Σ_p μ^p_{s_p} ⊙ Π_{q≠p} m^q_{s_q} has nine numbers, eight for *where* and one for *how restless*. *(The exact form of this limit is provisional: Report 161, section 2.)*
- **z** holds the numbers of this pair with their evidence: **b** the resting face, **l** how loudly the person shows, how restless they usually are, and **g**. **Two seats:** in every recording one of the two, by lot, sits in her seat. That person's g, loudness and usual restlessness stand still at what their *other* recordings say. The resting face is still written. In living she sits there, and only his numbers are written. His table reads her guess about herself, never her place.
- **Three marks.** *Heard* (a = 1): the table weighs the look. *Lost while together,* or not measured: a is 0 and the look reaches nobody. *Absent:* the same, what she does is not heard by her table either, and σ, which is 1 while the two are together, is untrained (`own.time`).
- **At birth:** n, ν and m near one and unequal, the largest of each part and channel fixed at one; L on the constant channels wide and of both signs, on the look channels spread; ℓ spread; g and l at one; the table without ties, each part with learned starting shares. D learns first, then the places open.

**In reserve, in this order:** who he is, as a part that never moves and looks like a mood (FJ6, small form; FK3 takes it up); "something happened", a yes or no for one window that belongs to neither person (FI2); expected things show less (FJ3, as repaired in CCFJ1 §2).

## Read

brief.md at the repository root (Goal and Principles); the two operator decisions; Report 161 in report.md; the three critiques of round FJ (op-round-FJ/critic-CCFJ1.md, critic-CCFJ2.md, critic-CCFJ3.md); the designs named in your row.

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
- **Nothing is ever drawn for him, and nothing is hidden or skipped on purpose.** Every question is asked in full view.
- **The objective** is CCFB2's one equation (section 1.3 of op-round-FB/critic-CCFB2.md), with CCFD2's chained form (section 2.0 of op-round-FD/critic-CCFD2.md): score a piece, show it, score the next. Say what it pays for that neither a portrait of the two people nor a slow graded state would already give.
- **"She" is only a label in the recordings.** Weights shared by all pairs cannot show that one person is moved more than the other. Such a claim needs numbers that belong to the pair, starting from a learned value and not from zero.
- **Heard, lost and absent are three marks,** and they must appear in the lines, not only in the words. The speed in a real absence is untrained: say so.
- **Say what a share means:** *how sure* she is, or *how much* of something a person holds. A best guess never grows surer by itself (FC2, CCFC1, CCFC2), so strength is paid only in the second meaning or where a small state stands for many parts.
- **The read is not told how much time has passed.** The state itself must carry it.
- **What living may change:** the states, and the lasting numbers *about him*. *His response may change what she takes him to be; it may not change the law by which she is moved* (CCFD3). So her own lasting numbers keep their start, and shared weights never move. Her own act is not news about him.
- **The clock depends on whether the two are together,** not on whether someone is seen. Each person has their own mark, and the other's mark must reach the lines too. Her clock while he is away is the operator's `own.time`.
- **Eight channels hear looks, four hear the constant 1,** and none hears both. The form of line (1) goes on while the two are apart; σ alone says how fast.
- **What a rate reads.** A rate may read the places that its own table keeps together. Everything else, above all the other person, it reads as a guess, averaged last. No share stands in an exponent. No part reads itself. Ask of every average that remains: *whose law changes when the model looks away?*
- **One table foretells and hears.** A look is heard with the same D that foretells it. No separate telling table.
- **The read sees the asked person's own last look,** never the partner's. What she does is either heard by the state or comes from her place.
- **What training asks:** always both people in view. In every recording one of the two, by lot, sits in her seat: g, loudness and usual restlessness stand still at what that person's other recordings say. What was not measured counts as 1.
- **Is that home open in her?** (CCFJ2 §2.0) Whatever training can put into a person's numbers is learned for him and lost for her.
- **A look that lasts must be held by a place.** The last look may carry a face for about a second. This limit is our choice and must be called one.
- **State or law?** A difference in state must fade by at least a fixed share in every window under the same looks (CCFJ1 on FJ2).
- **Does it still hold while he simply sits there,** with share flowing between the places? (CCFJ1 on FJ5)
- **Which symbol in the lines reads this?** (CCFJ3) A sentence about her that no symbol reads stands in words only.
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
| FK1 | §4g of all three critiques; FI1 | **What it means for a look to be held.** Three rules stand side by side: a floor on the plain move, a pinned average, a condition that the last look is forgotten. The one carried on limits where a face is headed and not how restless it is, so a fidgety spell might keep itself going. Try to break each. What is the loosest rule, in one sentence about D, under which nothing lasts without a place? Can its time follow from something, so that nobody chooses it? What do blinks, brief smiles, resting gazes and tilted heads then take from the places? |
| FK2 | FJ2 §3.1; CCFJ2 §2.0; CCFJ3 §4e; CCFJ1 §2 (FJ4, point 2) | **As she will live.** Go through every home that is open in recordings and closed in her. What do the two seats move into places, and what do they fail to move? A long mood may still sit in the resting face: how can it come back to the places without paying for tilted cameras? Which numbers are taught by differences *between* people although they are used as laws *within* one? |
| FK3 | FJ6; CCFJ1 §2 and CCFJ2 §2, §4a on it; FI4 | **Who he is, the small form made ready.** What makes training *use* the rungs? How does one sad evening stop short of becoming his character: long and short stays that look alike, evidence counted once per meeting, a sureness that stops? Choose one, and show what it costs. When would the doubt it keeps begin to move her? |
| FK4 | FI6; FJ1; FJ4 §§3.1, 3.2; CCFJ1 §2 (FJ1, point 1) | **What her condition and her picture of him come to do.** Everything she learns of him reaches her through ν, and what she holds acts through n. What pays each, and what would take the work away from them? Read locks, meanings and one reading at a time as one ability. Can what she holds change how she *uses* her guess and never what she believes? What sign would show it in one person, the second time? |
| FK5 | FJ4 §3.6; FJ5 §3.4; CCFJ1 §2 (FJ4, point 4) | **What a year leaves in her.** Her places forget at a fixed share per window. State exactly what lasts, for how long, and what lives only in her picture of him. What makes a lasting temperament, and one that is hers, in the present lines? What is the smallest state that would last longer *without* changing the law by which she is moved, and is there one? What touches the operator's question goes into one sentence and is not decided. |
| FK6 | FI6; CCFJ2 §6; CCFJ3 §6 | **The smallest operation, again.** Lasting postures now need places, and there are twenty. Are four parts of five the right shape for the same 625 shares or fewer? With the new limit and the two seats, which of m, l, the ninth number, the scene, n, ν and the twelve channels say something that nothing else can say? Remove what you can, and show what is lost each time. |

Needs (the unwritten FB2) are not part of this round and wait for the operator's answer. Do not design them here.

## Critique (three critics, each reading every design in full)

- **CCFK1, depth and originality:** is the central claim true by hand, also while he simply sits there; what is new against attention, state-space models, memory networks, earlier designs and the literature.
- **CCFK2, trainability in principle:** what in the objective pays for the claimed ability, and in which order; do gradients reach it from birth; what simpler solution would training prefer; which question closes the homes she does not have.
- **CCFK3, consistency and hand-coding:** do equations, words and claims agree; which symbol reads each sentence about her; what could no training result ever show, because the form forbids it.

Each critic counts the equations and assignments first; gives each design's strongest form; pairs every objection with a repair; names one most promising and one boldest design; says for each result whether it changes the operation, explains it, waits in reserve or should be set aside; weighs all it takes together; writes out the operation to carry on, in at most three equations and seven assignments; and proposes ideas for round FL, which deepens. Critics do not review code, prices or interfaces, and write no scripts.
