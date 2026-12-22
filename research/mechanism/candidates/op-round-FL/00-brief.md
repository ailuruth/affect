# Short-operation round FL (fixed 2026-12-22T10:01:46Z; deepening; 6 designers, 3 critics; design only)

Under the operator decisions of 2026-12-21 and 2026-12-22 (problem-core-operation.md, last two sections): the search designs one short, learned operation that builds and changes her inner state from experience with one other person. No code of any kind.

## Why these slots

Round FK made the operation shorter: nine parts of two places, a new D with a proof, and training that treats the person in her seat as she will live (Report 162). All three critics call the lines stable and name three weak points: what the nine parts would really hold (FL1), how long she stays anything (FL2), and how he reaches her (FL3). FL4 and FL5 ask what the new shape can say, and what in it is about *him*. FL6 writes the whole down once and removes what it can. **A design that only makes the operation longer needs a very good reason.** Showing that the present lines already do something, or cannot, is a full result.

## The operation carried on so far

s = (s₁, …, s₉) says of each of a person's nine parts which of its two places it is in. p̂s is s with part p turned over. ∘ is she, or whoever sits in her seat in a recording; • is the other; r is either of them and r̄ the one opposite.

$$
\textbf{(1)}\quad \Lambda^r[s,\hat p s]=e^{\,\ell_{p s_p}}\sum_{\bar s}c^{\bar r}(\bar s)\;e^{\,L_{p s_p}\cdot\left(g^r\odot\, n_s\odot\,\nu_{\bar s}\odot\,[\,Q^{\top}\xi^{\bar r},\,1\,]\right)}
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t\,\sigma\Lambda^r}\odot D^r(y^r\,|\,y^r_-)^{\,a^r}\Big),\qquad z^\bullet\leftarrow z^\bullet+a^\bullet\Delta t\,\psi\big(\xi^\bullet,\xi^\circ,c^\bullet,c^\circ\big)
$$

$$
\textbf{(3)}\quad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ},\qquad y^\circ\sim D^\circ_{s^\circ}
$$

**The forecast** of a look, p(y^r | shown before), is the number that *norm* divides by when a = 1.

Six assignments: Λ, c, its divisor p, z^•, her place, her look. Recordings use the first four. The diagonal of Λ makes each row sum to zero; all entries not named in (1) are zero.

- **c** is one table of doubt per person: how sure she is of each whole arrangement of that person's nine parts (512 shares). **s∘** is where she herself is.
- **Line (1) in words.** *How readily does this part turn over now?* That depends on five things, multiplied channel by channel: what this turn listens for (**L**), how strongly this person is moved (**g**), what else the person holds (**n_s** = Π_{q≠p} n^q_{s_q}, read at their own places), what the other is taken to hold (**ν_s̄** = Π_q ν^q_{s̄_q}, averaged over the guess, last), and what the other has just shown (**Q⊤ξ**). ℓ is the ordinary speed.
- **Fourteen channels.** Eight hear only the other's looks. Six hear only the constant 1; one of these has n and ν at one, so g there is the person's *pace*, and the other five carry ties between held places. n and ν lie between 0 and 1, the larger of each two is one: *how much gets through*.
- **y** is what a person shows in the newest 100 ms, in fixed measured numbers; **y₋** the same person's last look; **ξ** a summary of the last 0.8 s. Where a look of the other is missing, their resting face stands in ξ. Nothing is ever drawn for him.
- **D** says how someone in arrangement s would look next, and hears looks by the same description. Behind a look stand a centre C_s = b + P(l ⊙ a_s), one **kind of small move** (a blink, a mouth shape) and a **drift**. D describes two looks in a row at a held place, J_s(y₋, y), and divides by the chance of the first, M_s(y₋). The next kind follows the last by a learned table T, but with the fixed chance 1 − ρ\*² it is drawn afresh, with odds that read a_s and the person's usual restlessness. Each direction of the drift keeps at most ρ\*. The scatter is free and has a floor. a_s = Σ_p μ^p_{s_p} ⊙ Π_{q≠p} m^q_{s_q} has eight numbers.
- **What this D guarantees** (proof in FK1 §3): *while the place stands, nothing about a look, whatever one measures in it, goes together with anything in the last look by more than ρ\*.* After a second a tenth is left. ρ\* = 0.8 is our choice of time, not something learned.
- **z** holds the numbers of a person with their evidence: **b** the resting face, **l** how loudly the person shows when nothing holds back, how restless they usually are, and **g**. Only the other's are written. His table reads her guess about herself, never her place.
- **Three marks.** *Heard* (a = 1): the table weighs the look. *Lost while together,* or not measured: a is 0 and the look reaches nobody. *Absent:* the same, what she does is not heard by her table either, and σ, which is 1 while the two are together, is untrained (`own.time`).
- **At birth:** n, ν and m within a few hundredths of one and unequal; L on the constant channels wide and of both signs, on the look channels spread; ℓ spread; g and l at one; each part with a learned starting share, without ties. D learns first, then the parts open.

**Training:** forecast each next look of either person in the recordings, and score it, always with both in view. In every recording one of the two, by lot, sits in her seat. *All* that person's numbers, the resting face included, are what the other recordings of the same session say, and stand still. The other starts from their other days. What a prompt or a role does to people in general is given to training as known and is no part of the operation; it leans the seated person's given numbers. If a session has no other recording, nobody sits, and that recording teaches faces and ψ but not speeds. Nothing else is rewarded.

**In reserve, in this order:** who he is, as one half that never moves and looks like a mood, with a silent half that says "this holds" (FK3); "something happened", a yes or no for one window that belongs to neither person (FI2); a limit on how much old evidence about him counts (FK5 §3.2, CCFK1 on it); expected things show less (FJ3, as repaired in CCFJ1 §2).

## Read

brief.md at the repository root (Goal and Principles); the two operator decisions; Report 162 in report.md; the three critiques of round FK (op-round-FK/critic-CCFK1.md, critic-CCFK2.md, critic-CCFK3.md); FK1 §§1 and 3 and FK6 in full; the designs named in your row.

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
- **Eight channels hear looks, six hear the constant 1,** and none hears both. The form of line (1) goes on while the two are apart; σ alone says how fast.
- **What a rate reads.** A rate may read the places that its own table keeps together. Everything else, above all the other person, it reads as a guess, averaged last. No share stands in an exponent. No part reads itself. Ask of every average that remains: *whose law changes when the model looks away?*
- **One table foretells and hears.** A look is heard with the same D that foretells it. No separate telling table.
- **The read sees the asked person's own last look,** never the partner's. What she does is either heard by the state or comes from her place.
- **What training asks:** always both people in view. In every recording one of the two, by lot, sits in her seat: all their numbers are what the other recordings of the same session say, and stand still. The scene or role is given as known and is no part of the operation. What was not measured counts as 1.
- **Who ended the stay,** the person or the scene? (CCFK2 §2.0) More than half of the recordings with measured faces are played scenes.
- **Does each pay count the other homes,** also where they win only in part? (CCFK1)
- **Before calling something forbidden, try to build it from the halves there are.** (CCFK3)
- **What is known to be law here:** two men she takes for the same, with the same looks, move her the same; what fills a whole session is no condition; his lasting numbers never forget; two people never turn together for one unseen reason.
- **Is that home open in her?** (CCFJ2 §2.0) Whatever training can put into a person's numbers is learned for him and lost for her.
- **A look that lasts must be held by a place.** D's form sees to it (FK1 §3). Its time ρ\* is our choice and must be called one.
- **State or law?** A difference in state must fade by at least a fixed share in every window under the same looks (CCFJ1 on FJ2).
- **Does it still hold while he simply sits there,** with share flowing between the places? (CCFJ1 on FJ5)
- **Which symbol in the lines reads this?** (CCFJ3) A sentence about her that no symbol reads stands in words only.
- **Would the last look alone tell it?** Then it earns no place (FI1 §3.1).
- **Say what is left for a new part** once the last look, the resting face and the known scene have been used.
- **Does a new ability pay for its own numbers?** (tool 2 in section 2.0 of op-round-FG/critic-CCFG2.md)
- **Say how each new part is paid** (section 2.0 of op-round-FE/critic-CCFE2.md): from the first step, or only after it has been inferred from its own effects. If the second, name its first use.
- **What else would training rather do with a part?** There are nine, and speaking, gaze, tilted heads and smiles bid before moods (CCFK2 on FK1).
- **Every sign must hold the second time, in the same person** (FI3), and in one life rather than on average (CCFI1). Whatever says how people *differ* is learned from about 1,300 people, not from 43,000 recordings (CCFI2).
- **Add no reward for holding, firmness or change.** The Principles ask for none.
- **No simulations, experiments or data access; no scripts, not even private ones.** Algebra is by hand and shown. What cannot be shown by hand is written as open.
- **No operator switch decided;** if the operation depends on one, say so in a sentence. No fixed text for Claude.

## Designs

| File | Starts from | The question |
|---|---|---|
| FL1 | FK1 §3.5; CCFK2 on FK1 and FK6; CCFK1 §4g | **What earns a part.** All rules now make parts *necessary* for lasting looks. None makes them *matter*. Rank speaking, gaze, tilted heads, smiles and moods by what they pay, through the looks and through line (1). Is there a form in which a posture that touches nothing costs no part, although nobody names it and training is not given a reason to make itself deaf? What becomes of her when moods get no part? |
| FL2 | FK2 §3.2; CCFK2 §2.0; FK5 §3.5 | **How long she stays, and who ends a stay.** The ordinary speed ℓ says how long she is anything. It takes every turn whose reason is not seen, and every end that a scene cuts off. What can the recordings honestly teach about it: one recording, the recordings of one session, played and unplayed scenes side by side? Can a stay held by the scene be told from one held by the person? What must be left open, and how should the form say so? |
| FL3 | FK4; CCFK3 §4g; CCFK1 on FK4 | **How he reaches her.** Two ways lead from him to her: his raw looks through L, and her picture of him through ν. The raw look ignores how he usually looks and how much he usually shows. Should ξ count from his own measure, without her ceasing to feel someone who has been sad for long (the objection of round FI)? What is left for ν once the day is known? Work out the late answer with one half of his that shows and one that does not. |
| FL4 | FK6; CCFK3 §2 on FK5 and FK6; CCFK1 on FK5 | **What nine halves can say together.** Halves that shut each other out, that call each other back, that hold a third one silent, that turn together, and small things that add up until something turns. Which of these share a channel and which cannot? What can nine halves and five free quiet channels hold at once at most? Which would training build from recordings of four minutes, and from what first use? |
| FL5 | FK4 §3.5; FK5 §§3.1, 3.2; CCFK1 on both | **What is specific to him.** Two men she takes for the same do the same to her. Prove the widest version of what a relationship can be under the standing rule. How does her picture of him grow over months: what sharpens, what hardens, what should be let go of, and what counts as one meeting? What is the smallest reading of what she knows of him that would make it *his* without changing the law by which she is moved, and is there one? What touches the operator's question goes into one sentence and is not decided. |
| FL6 | all; CCFK1 §6, idea 6 | **The whole on one page.** Write the operation so that a person outside this search can read it in one page, with D inside. Count everything again. Then remove once more: T or a κ for each direction, L beside n and ν, l beside m, the table about herself, ψ's inputs, the bare channel. Show for each what is lost, and say which part you understand least. |

Needs (the unwritten FB2) are not part of this round and wait for the operator's answer. Do not design them here.

## Critique (three critics, each reading every design in full)

- **CCFL1, depth and originality:** is the central claim true by hand, also while he simply sits there and also where rival homes win only in part; what is new against attention, state-space models, memory networks, earlier designs and the literature.
- **CCFL2, trainability in principle:** what in the objective pays for the claimed ability, and in which order; do gradients reach it from birth; what simpler solution would training prefer; who ended the stays it learns from.
- **CCFL3, consistency and hand-coding:** do equations, words and claims agree; which symbol reads each sentence about her; what could no training result ever show, because the form forbids it, and can it be built from the halves there are.

Each critic counts the equations and assignments first; gives each design's strongest form; pairs every objection with a repair; names one most promising and one boldest design; says for each result whether it changes the operation, explains it, waits in reserve or should be set aside; weighs all it takes together; writes out the operation to carry on, in at most three equations and seven assignments; and proposes ideas for round FM, which widens (at least half its slots from new fields or viewpoints). Critics do not review code, prices or interfaces, and write no scripts.
