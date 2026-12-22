# Short-operation round FG (fixed 2026-12-22T08:44:01Z; widening; 6 designers, four from new fields; 3 critics; design only)

Under the operator decisions of 2026-12-21 and 2026-12-22 (problem-core-operation.md, last two sections): the search designs one short, learned operation that builds and changes her inner state from experience with one other person. No code of any kind.

## Why these slots

Round FF (Report 157) kept one operation and made it hear a look as it would foretell it. This round widens. **FG1 to FG4 start from fields not used in rounds FA to FF.** They ask what the operation cannot do at all. They may change any line, or replace the operation, if the result stays as short. **FG5 and FG6 deepen it.** All say what their lines add to its length, and what they would remove.

## The operation

$$
\textbf{(1)}\quad u^r=g^r\odot Q^{\top}\xi^{\bar r},\qquad \Lambda^r[k,i]=e^{\,\ell_{ki}+L_{ki}\cdot u^r}\prod_q\big(M^q_{ki}\cdot c_q\big)
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t[\,\sigma\Lambda^r+h^r\mathrm{diag}(Fu^r)]}\odot\big\langle D^r_s(y^r\,|\,y^r_-)\big\rangle\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(y^r\,|\,\text{shown before}\big)=\sum_s c^r(s)\,D^r_s(y^r\,|\,y^r_-),\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ}
$$

Six assignments (u, Λ, c, z, read, s), five of them trained. The diagonal of Λ makes each row sum to zero.

- **r** is a person and r̄ the other; ∘ marks her. **c** is the guess about a person: four pools of five shares, each share saying *how sure*. **s** is where she herself is: one place in each pool.
- **y** is what a person shows in the newest 100 ms, in fixed measured numbers, and **y₋** what the same person showed just before. **ξ** sums up a person's last 0.8 s and has one entry that is 1 while that person is seen.
- **D** says how someone at places s would look next. It is a bell curve around C_s + κ⊙(y₋ − C_s), with C_s = b + P(l⊙μ_s), shifted by the scene η. Without a y₋ it stands on C_s at its full width. **⟨D⟩** averages it over where the person's other pools may be, and is 1 while the person is not seen. The same D foretells a look (line 3) and hears it (line 2).
- **Λ** says how fast each place turns into each other place: a base speed ℓ, what the other's look does (L), and an average over what is held elsewhere (M; q runs over the person's three other pools and the four held for the other). No pool reads itself. All rates read guesses, hers too.
- **z** holds the numbers of this pair, each with its evidence: **b** the resting face, **l** how loudly the person shows, **g** how much each channel of the other's look moves them. ψ reads the guess from before the look is heard. In living only his are written. His row reads her guess about herself, never her place.
- **F** is what the partner's look tells, used only in recordings while a person is withheld from the model (h = 1). **σ** is 1 while the two are together; apart, it is untrained (`own.time`).

## Read

brief.md at the repository root (Goal and Principles); the two operator decisions; Report 157 in report.md; the three critiques of round FF (op-round-FF/critic-CCFF1.md, critic-CCFF2.md, critic-CCFF3.md). FG5 and FG6 also read in full the designs their row builds on. FG1 to FG4 read first in their own field, with web search for primary sources, and only then the operation.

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
- **One table foretells and hears.** A look is heard with the same D that foretells it. No separate telling table.
- **The read sees the asked person's own last look,** never the partner's. All rates read guesses. What she does is either heard by the state or comes from her place.
- **What training asks:** both seen; one plain and then acted on; one hidden; both hidden; and some with the asked person's numbers held at their start.
- **Say what is left for a new part** once the last look, the resting face and the scene have been used.
- **Say how each new part is paid** (section 2.0 of op-round-FE/critic-CCFE2.md): from the first step, or only after it has been inferred from its own effects. If the second, name its first use.
- **Add no reward for holding, firmness or change.** The Principles ask for none.
- **No simulations, experiments or data access; no scripts, not even private ones.** Algebra is by hand and shown. What cannot be shown by hand is written as open.
- **No operator switch decided;** if the operation depends on one, say so in a sentence. No fixed text for Claude.

## Designs

| File | Origin | The idea and its questions |
|---|---|---|
| FG1 | **new field: music, metre, playing together** | **When.** A pool knows what comes next but not when, and a guess loses its place in a round within one turn (FF6). What small state expects a *moment*, so that the same look early, on time, late or not at all does different things? It must not count time by a rule we set, and the read is still not told how much time has passed. |
| FG2 | **new field: the craft of acting, mask and rite** | **What is shown and what is held.** Here a place has one way of showing, and nothing she shows changes her. What is the smallest form in which what is shown can differ from what is held, and in which showing may come to change the one who shows, without her acts feeding on themselves and without counting as news about him? What in recordings of ordinary talk could teach it? |
| FG3 | **new field: structures that hold themselves up (arches, reefs, plant cover on dry ground)** | **Mutual support.** Parts that agree may last longer together than alone. Is there a form in which this is so, and a guess about it still stays honest, with no firm opinion out of nothing? What makes such a structure give way all at once, and does it have to be rebuilt in an order? |
| FG4 | **new field: animal behaviour, acts in conflict** | **Pulled two ways.** The operation averages opposed pulls or lets one win. An animal pulled two ways often does a third thing. What form lets opposed pulls bring out something that neither would, learned and unnamed? How does it differ from a pool that was simply trained with that place? |
| FG5 | FF2, FF6, CCFF1 §4b, CCFF2 (FF2), CCFF3 (FF2) | **How parts hear each other.** The averaged product against added draws whose offer and rate hear his look. Can draws let a quick reaction leave something lasting without making a slow part forget? Can the product be kept from a stuck life, now that her rates read her guess? Decide by hand where you can, and say which trained result would decide the rest. |
| FG6 | FF4, FF5, CCFF1 §4a, CCFF2 (FF4, FF5), CCFF3 §2.0 | **To hear is to foretell.** How far do guess and place drift apart when pools show in the same aspect of a look, and is there a cheap cure? How much of a slow and *faint* condition can be learned at all, beside who is speaking? When do his resting face, his loudness and the shares trade against each other within one evening, and which moments part them? |

Needs (the unwritten FB2) are not part of this round and wait for the operator's answer. Do not design them here.

## Critique (three critics, each reading every design in full)

- **CCFG1, depth and originality:** is the central claim true by hand; what is new against attention, state-space models, memory networks, earlier designs and the literature of its field.
- **CCFG2, trainability in principle:** what in the objective pays for the claimed ability, and in which order; do gradients reach it from birth; what simpler solution would training prefer.
- **CCFG3, consistency and hand-coding:** do equations, words and claims agree; fit to the Principles; what could no training result ever show, because the form forbids it.

Each critic counts the equations and assignments first; gives each design's strongest form; pairs every objection with a repair; names one most promising and one boldest design; says for each result whether it changes the operation, explains it, waits in reserve or should be set aside; writes out the operation to carry on, in at most three equations and seven assignments; and proposes ideas for round FH, which deepens. Critics do not review code, prices or interfaces, and write no scripts.
