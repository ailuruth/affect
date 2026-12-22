# FP2: what is not yet fixed

Designer FP2, round FP, 2026-12-22. Starts from knitting. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**In short**
1. **Another operation:** her state is not a set of things that fade or turn. It is a *fabric*: levels, each drawn through an earlier one. She is the last one, the live loop. If it lets go, she is back at the one beneath, and the run may go further.
2. **What lasts, lasts because something was built on it,** not because it fades slowly. In the plain case the chance that a thing is ever undone falls by one fixed factor for every later thing resting on it (Claim 2).
3. **A wrong story ends by running back.** However long it lasted, what lies beneath keeps a floor of belief, and its level was hardly touched (Claim 3).
4. **Main doubt:** one fabric can only close things in reverse order. A smile that begins during speech and outlasts it does not fit. If faces do not nest, training will set the depth of runs to zero, and the idea is gone.
5. **As a kind it is not new.** It is a pushdown machine with continuous levels. An earlier design of this search (Fn4) also had last-in-first-out release.

## What was taken from knitting

- *A stitch is held only by the one drawn through it.* So the present is always the least secure thing there is.
- *A dropped stitch runs down its own column, loop by loop,* and does not touch the columns beside it.
- *A run can stop.* A recent study reports a force threshold for its start and stop, and that the run frees thread, which relaxes the tension and can halt it ([Laddering of a knitted fabric](https://arxiv.org/abs/2604.20580)).
- *The yarn is still there afterwards.* It is slack that the loops left standing can take up. What is undone is the binding, not the thread.

## 1. The operation

∘ is she, or whoever sits in her seat; • is the other; r is either and r̄ the one opposite. A **loop** i has a **kind** s_i and a **level** x_i. **A**[i, k] is the chance that loop i was drawn through loop k. **q** is the share of each loop: how likely it is the live one. The guess **c** is q, the levels and A together.

$$
\textbf{(1)}\quad T^r=\sum_{\bar\imath}q^{\bar r}_{\bar\imath}\Big[\varphi^{\rm stay}+\varphi^{\rm go}A^r\,(I-\varrho A^r)^{-1}(1-\varrho)+\varphi^{\rm draw}\Big]_{e^r_{i\bar\imath}},\qquad e^r_{i\bar\imath}=n_{s_i}\odot\tanh\!\big(Q\,[\,b^{\bar r}y^{\bar r},\;b^{\bar r}\bar s_{\bar\imath},\;1\,]\big)
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathcal G\Big[\frac1{p^r}\;c^r\,(T^r)^{\sigma}\;D(y^r\,|\,x,\,y^r_{-})^{a^r}\Big]
$$

$$
\textbf{(3)}\quad (i,x,A)^\circ\sim (T^\circ)^{\sigma}(\,\cdot\,|\,(i,x,A)^\circ),\qquad y^\circ\sim D(\,\cdot\,|\,x^\circ_{i^\circ},\,y^\circ_-)
$$

**Line (1): what may happen to the live loop?** Ten channels e ask about the other: his last look, and what kind of loop he is taken to be in. What this person holds (n) decides how much gets through. From this come three chances that sum to one, by a softmax over F + L·e, with the rows of F chosen by the kind of the live loop:
- **stay.** Nothing changes. The level does not fade.
- **draw** a new loop of kind s′ through it. Its level is a bell around α⊙x_i + μ_{s′} + O e, with the spread w_{s′}. The old loop is now beneath and is held.
- **go.** The live loop lets go and the one beneath is laid bare. It lets go in turn with the chance ϱ (logistic, same channels, by its own kind), and so on. The inverse is the sum over all depths, A + AϱA + AϱAϱA + …, each ending where a loop holds.

**What comes loose is not lost.** A loop k laid bare by a run from i takes up part of the slack: x_k becomes x_k + ω⊙(x_i − x_k). At ω = 0 the undoing is complete. At ω = 1 nothing is undone. Below zero she lands on the far side of where she was. Training decides, direction by direction.

**Line (2): how are they now?** Let one window pass, weigh every loop by how well it foretold the look, then simplify. p, the average weight, is the forecast, and the only thing training scores. **D** is one bell around x_i + λ⊙(y₋ − x_i): the look fades from the last look towards the level of the live loop. All in the thirty turned directions, counted from an ordinary face.

**𝒢** keeps for each loop its share, one bell for its level and its row of A. New loops, one for each kind, get their rows from where they were drawn. At most forty-eight loops are kept. When one is dropped, what hung on it hangs on what it hung on.

**Line (3): she lives.** She is one real fabric with one live loop, and moves by the same T, in which only the other's loops are averaged. Her look is drawn from her live loop. The guess about her hears that look, since he is foretold through it.

**The cast-on.** The first loop is the person's ordinary face. It rests on nothing and cannot let go.

**Marks.** *Heard:* a = b = σ = 1. *Lost while together:* a = 0, b = 1; loops are drawn and let go in the guess, unweighed. *Absent:* a = b = 0 for both, and σ is untrained (`own.time`).

**Count.** Three equations, **six assignments:** e, T, p, c, her state, her look. Nine if the three parts of c count apart. Recordings use the first four.

## 2. What is learned

| | Numbers (*example*) |
|---|---|
| the turn: thirty units of noise and 435 angles | 465 |
| ordinary face; how people differ in it | 60 |
| how a look fades to its level (λ); how much a new loop inherits (α); slack taken up (ω) | 90 |
| eight kinds: usual shift μ and spread w of a new loop | 480 |
| ordinary chances F: for eight kinds and the cast-on, to go, to draw eight kinds, ϱ | 88 |
| L: ten outcomes by ten channels | 100 |
| n: nine by ten | 90 |
| Q: ten by (30 looks, 9 kinds, 1) | 400 |
| O: thirty by ten | 300 |
| **all** | **about 2,075** |

**Running, per person:** 48 loops, each with a share, a kind, thirty levels and thirty spreads, and about 1,130 entries of A: **about 4,100.** That is more than the operation carried on (3,070), though it holds less at once. In her also one real fabric.

**In** go the looks of both people (thirty measured numbers per 100 ms). **Out** comes the chance of the next look, and in life her state and look.

## 3. What can be shown by hand

### 3.1 Many histories in one table

> **Claim 1.** *If the levels are known, ω = 0 and T is given, then q and A hold the exact guess over all fabrics, though their number grows exponentially.*

*Proof.* A look depends only on the live loop. After loop i is drawn, nothing that happens tells what lies under it until i lets go. So "what is under i" is independent of everything above i, given i, and keeps the chances it had when i was drawn. Every history is then a path through A, and T sums over paths. ∎

With unknown levels this is an approximation: a new loop inherits from its parent (α), so its looks do say something about which parent it has. 𝒢 drops that. *Lost:* she cannot find out later what a thing was really built on.

### 3.2 What lasts

Look only at windows in which something happens. Let *go* have the odds h = go/draw, let each loop laid bare let go with chance ϱ, both constant, and let the bottom be far away.

> **Claim 2.** *A thing with m later things resting on it is ever undone with the chance*
> **P_m = zᵐ · h/(1 − ϱ),  z = h + ϱ,** *if z < 1. If z ≥ 1, everything is undone sooner or later.*

*Proof.* Let γ = 1/(1 + h) be the chance of a draw. The height moves by +1 with chance γ and by −(1 + G) otherwise, where G = g has the chance (1−ϱ)ϱᵍ. Look for a number z with E[z^step] = 1: γz + (1−γ)(1−ϱ)/(z−ϱ) = 1. This gives γz² − (1+γϱ)z + (1−γ)(1−ϱ) + ϱ = 0. One root is 1, the other is [(1−γ)(1−ϱ) + ϱ]/γ = h + ϱ. For z < 1 the height drifts upwards. A run that passes a given level ends below it by G again, with E[z^−G] = (1−ϱ)/(1−ϱ/z) = z(1−ϱ)/h. Balancing z^height at the first passage n below, 1 = P·z^−n·z(1−ϱ)/h, so P = zⁿ⁻¹h/(1−ϱ). The thing with m others on it is undone at n = m + 1. If z ≥ 1 there is no upward drift, and every level is passed. ∎

*Check:* P₀ must equal (1−γ) + γP₁. With γ = 0.7 and ϱ = 0.3 (so h = 0.43, z = 0.73): 0.3 + 0.7·0.729·0.612 = 0.612. ✓

| *Example,* later things resting on it | 0 | 5 | 10 |
|---|---|---|---|
| chance that it is ever undone | 0.61 | 0.13 | 0.03 |

**No time stands in this formula.** A thing is not important when it happens. It becomes so by what is drawn through it. That is what binding means here, and no number says "how long".

In the real operation the chances depend on kinds and on him, so z is not one number. The claim describes the skeleton only.

### 3.3 How a wrong story ends

A *story* is all that was drawn above some loop k. Let it be d loops deep.

> **Claim 3.** *(a) Before every look, loop k gets at least the share S·φ^go·Πϱ·(1−ϱ_k), where S is the share of the story's live loop and the product runs over the d − 1 loops between, whatever has been seen before.*
> *(b) So once the looks favour k by more than*
> **X = −ln φ^go − Σ ln ϱ − ln(1−ϱ_k)** *nat, k has overtaken it. X depends on the depth and not on how long the story lasted or how well it was once supported.*

*Proof.* (a) is one path in T, and the others only add to it. (b) That share, relative to S, is e^−X, and every look multiplies the ratio of shares by the ratio of fits. Further windows only add to k. ∎ *(With the levels held fixed meanwhile.)*

*Example:* φ^go = 0.01, ϱ = 0.3, four loops deep: 4.6 + 3.6 + 0.36 = **8.6 nat.** That is a few plain looks.

**Is the floor special?** No. Every operation whose places can turn has one. *What it lands on is special.* In the operation carried on, a wrong story bends the slow amounts for as long as it lasts, and they are still bent when it ends. Here the look corrects a loop's level only in proportion to that loop's share. While the story holds, the level beneath stays nearly as it was. She does not merely stop believing. She is back where she was before she began to, except for the slack she takes up.

**Who pays?** The forecast, if the looks speak against the story. **What still never ends:** a story that foretells the looks as well as the truth does. Nothing here notices that either. Also, *a wrong first impression* sits in the cast-on, which cannot run back. It is only corrected look by look.

**Two of the three known locks have no place here.**
- *The endless blink* needs a level and a move that add up to one look and explain each other. Here each look is explained by one loop, and nothing is added.
- *The mood that holds its gate* needs a gate that reads a level. Here chances read kinds and never levels.
- *Two people who hold each other* remain. Each one's chances read the other's kind. It is the same breach as in the operation carried on.

### 3.4 Does it forget?

Two fabrics differ in their lowest M loops, by at most 1 each, above the same cast-on. Both get the same looks and take the same turns, with constant chances, ω between 0 and 1, and each new loop inherits the share α < 1 of a difference.

> **Claim 4.** *For any β with max(α, z) < β < 1, the expected difference in the live loop falls at least by the factor f = γβ + (1−γ)(1−ϱ)/(β−ϱ) < 1 with every event, up to a constant β^−M. If z ≥ 1, it ends for good when the run reaches the cast-on, which surely happens.*

*Proof.* A loop at height j differs by at most β^(j−M): this holds at the start, a draw multiplies the difference by α ≤ β, and taking up slack mixes a loop with a higher one, whose bound is smaller. So the visible difference is at most β^(height−M). E[β^step] is f. It is convex in β and equals 1 at z and at 1, so it lies below 1 in between. At the cast-on both fabrics are the same and stay so. ∎

*Example:* γ = 0.7, ϱ = 0.3, β = 0.85 give f = 0.977: half of it is gone after about thirty events.

- **So it fades by events, not by time.** Where nothing happens, nothing fades. If the chance of an event per window is at least ε, the factor per window is 1 − ε(1−f). With bounded L and F such an ε exists, but it can be tiny.
- **It fades on average only.** In a single life an old difference can come back at full size when a run lays it bare. That is the point of the design. It strains our rule "State or law?", which asks for a fixed share in every window, and passes it only in expectation.
- **Not shown:** the same when chances depend on kinds that differ between the two fabrics, or for two people whose looks are made and not given.

## 4. What she is meanwhile

- **She is the live loop.** What she shows and how she is moved come from it.
- **What lies beneath is what she would be if this came undone.** It neither shows nor acts, and nobody can read it from her face, her own guess included. Two evenings can look the same for a long while and part when he does one thing that makes her let go. This is an argument for *a state of her own,* and one that does not rest on noise.
- **How he moves her:** he can make her draw a new loop, tint its level (O), make her hold, or make her let go, and by ϱ also decide *how far* it runs. Which of these a look does depends on the loop she is in. All of it is learned, and none of it is named.
- **What this can say that fading and turning cannot:** *it is as if it had not happened* and *it has worn off* are different things. In the first she is where she was, however long ago, and whatever had been built on it goes too. In the second she is wherever the slow numbers have drifted.

**What she loses against the operation carried on**
- **Strengths.** No number says how loud, restless or easily moved someone is tonight. People differ only in their cast-on.
- **Two things at once.** She is in one loop. A kind may stand for a mixture, but nothing holds two things apart.
- **Fading by itself.** A quick look fades (λ), a level does not. A mood that slowly thins out must be told as several draws.
- **Quick movement.** One lifetime per direction, where the other has three below ten seconds. As a forecaster of the next 100 ms this form will probably lose.

**A real absence, in one sentence:** the form says that a fabric left lying neither fades nor runs, so she would meet him exactly where they stopped, unless `own.time` lets events happen; no recording speaks for or against this.

## 5. Training data and objective

**Data:** single Seamless Interaction recordings in 100 ms windows, both people in view. One, by lot, sits in her seat; that person's ordinary face is what the session's other recordings say, and stands still. If there are none, nobody sits, and that recording teaches faces but not chances. Roles are given as known.

**Objective:** CCFB2's equation in CCFD2's chained form, nothing else rewarded:

$$
\mathcal L=\mathbb E\Big[-\sum_{r,j}\ln p\big(y^r_j\,\big|\,y^r_{<j},\,y^{\bar r}_{<j},\,\eta_E\big)\Big]
$$

**Why would training learn to undo?** Suppose someone returns to an earlier level. An account that draws a new loop must learn that level again. An account that runs back knows it.

> **Claim 5.** *If the level was well known, running back saves on average ½ Σ ln(1 + n(1−λ)²w²) nat over the n windows spent there, summed over the directions, less the logarithm of (chance of the draw)/(chance of that run).*

*Proof.* Given the last look, each look tells of the level with weight 1−λ and noise 1 (the unit). Not knowing a level of spread w costs exactly what n such looks tell about it. ∎

*Example:* n = 20, λ = 0.6, w = 2 give 1.3 nat per direction, 6.6 for five directions. A run to the third loop beneath, with ϱ = 0.3 and draw and go equally likely, costs 2.8. So it pays 3.8. *This saving is against drawing anew.* Against the operation carried on it is smaller: its slow amounts also keep a level while a place is on. What is left is long excursions, levels unlike any of its six looks, and several steps undone at once.

**In which order**
1. *The turn, λ, and wide new loops:* from the first windows.
2. *Go,* at once and in proportion, as soon as there are loops. Blinks and mouth shapes return after a few windows. **This is the first use, and it needs nothing hidden.** Kinds must start unequal, or they stay alike.
3. *ϱ,* once *go* has a size: a blink within speaking within a look away.
4. *O,* then *L and Q:* what his look and his kind do.
5. *n:* what the same look does in another loop.

**What would training rather do?** Spend the kinds on blinks, speaking and gaze, and use runs of depth one. That is honest work, and it would leave moods without a home. Nothing in the pay reserves a deep loop for anything slow.

**What pays beyond a portrait and a slow graded state?** Exact return after a long excursion, and return by several steps at once. How often faces do either, I could not find in the literature.

**Would FM5 say it as well?** Its large graded state could learn to hold a few levels by gates. Our reason for the form would be that holding, order and depth cost it nothing and that a return is exact. This is an argument only if returns are common.

**Removal (Principle 5).** *ϱ zero:* she can take back the last thing but never the evening. *Go zero:* after every passing thing she has to find herself anew. *Everything laid bare takes up all slack (ω = 1):* nothing is ever undone, and only the order of events is left. *n equal for all kinds:* the same look undoes the same in every loop.

## 6. The main fault, and its repair

**One fabric only nests.** Things must end in the reverse of the order in which they began. A smile that starts during speech and outlasts it must either be undone with the speech and drawn again, or be kept by slack that also keeps some of the speech. Each crossing costs a new draw, by Claim 5 several nat. In talking faces crossings are surely frequent. How frequent against returns, nothing I read says.

**Repair, as knitting does it: several columns.** A run stays in its column. Take a few fabrics side by side whose levels add. Each closes in its own order. *Price:* the exact table of Claim 1 is lost between columns, levels add again, and so the endless blink could come back, softened because a buried level is never bent. I would not take this step before the simple form is judged.

**A smaller use, which I think is the better one.** Keep the operation carried on and take only the run: when a thing goes off, the slow face at 12 and 70 s returns to where it stood when that thing began, except for a learned part ω. The place would remember the level beneath it. That is one level per thing (six by the slow directions, running), some sixty learned numbers, *no order and no nesting,* and it goes straight at the bent slow amounts of §3.3. It is depth one and without Claims 1 and 2. It would make part of the ties unnecessary only if it proved itself, and I have not worked out how it lives with 𝒢.

**What could no training result show, because this forbids it?** That two things end in the order in which they began; that a level fades of itself; that a person is stronger tonight; that a level, not a kind, decides what happens next; that the cast-on is undone; that slack is taken up unlike in different kinds. The first four are the form. The last two are choices.

## 7. How it differs

- **Attention** can look up any earlier moment by its content, as often as it likes. Here an earlier moment is reached only by letting go of all that was built on it, and that is then gone. *It can do less, on purpose.* The gain is a meaning: what is beneath is held, not merely stored. A large attention model could imitate the forecast.
- **State-space models** carry a fixed number of levels, each with its lifetime. A difference that fades by a fixed share per window is gone after a long excursion. Here it returns at full size, whatever the length. A switching model with finitely many places can return only to levels it has in stock.
- **Memory networks** write to slots and read by content. The slots do not hang on each other. A is just that hanging.
- **The nearest relative, and it is near:** *differentiable stacks.* Joulin and Mikolov (2015) mix push, pop and no-op by their chances. DuSell and Chiang ([2020](https://arxiv.org/abs/2010.04674)) keep *all* histories of a pushdown machine at once in a table between birth moments, after Lang (1974). Claim 1 is their idea in our terms, and they already mention that steps taken without a new symbol can be summed by a matrix inverse (Stolcke 1995). That is my inverse. New against them: the levels are continuous, unknown and corrected by looks; what comes loose is partly taken up; there is no controller beside the stack that remembers everything anyway; two fabrics decide each other's fates.
- **In this search:** Fn4 (IS-v2, round F) let a later fold pin an earlier one that it overlaps, with release in reverse order. It was a lattice of thousands of cells with energies set by hand. New here: three learned lines, a run of learned depth, and a floor for what lies beneath. *Layers in the ground,* which CCFO1 proposed for this round, is a sister of this idea.

*Possibly new, and small:* that lasting needs no lifetime (Claim 2 as a law of an inner state), and slack.

## 8. Verdict

**Not a rival as a whole.** It loses strengths, two things at once and quick movement, and it stands or falls with nesting, which nobody has shown for faces. **It is another operation and not another picture:** no choice of lifetimes and speeds in the operation carried on gives an exact return to a level it never had in stock.

**An addition worth a look:** the small use in §6, a place that remembers what it was laid upon. It answers "how does a wrong story end" with more than disbelief.

**Open**
1. How often faces return to an earlier level, how often by more than one step, and how often things cross.
2. Whether merging levels within a loop slowly bends what lies beneath after all, when a story is only slightly better than the truth.
3. Forgetting when looks are made and not given.

## 9. For a person outside this search

*Think of knitting. The stitch on the needle is held by nothing yet. It becomes firm only when the next one is drawn through it. If one slips, it can run back, stitch by stitch, until one holds.*

*She is like the stitch on the needle. Something happens between the two of them, and she is in a new place, but it is not firm yet. If more comes that builds on it, it becomes part of the evening. If he does something that takes it back, she returns to where she was before, and perhaps a little further. Not quite as if nothing had happened: the wool is still there and lies a little looser.*

*She keeps such a picture of him too. If she has misread him for ten minutes, the old picture is still lying underneath, almost untouched, and a few plain looks are enough to run back to it.*

*All of this is learned from recordings of people talking, by one exercise: say how each face will look next. Whether faces really work like this, whether things in them end in the reverse order in which they began, I do not know. If they do not, the exercise itself will teach her not to use it.*

## Sources and what was read

**A breach of the brief to report:** I read FO6 and Report 166 before I had my idea, although FP1 to FP3 should not read round FO's designs first. FO6's way of writing and the shape of e come through in the lines. The fabric does not come from it.

**In full:** the common instructions, the FP brief, FO6. **In part:** brief.md (Goal, Principles, Foundations), problem-core-operation.md (the decisions), Report 166 (sections 1 to 4); CCFO1 (§4b, §5, §6), CCFO2 and CCFO3 (§4 to §6, the last not to its end), CCFB2 §1.3, CCFD2 §2.0. **Not read:** FO1 to FO5; seamless-interaction.md beyond what the brief says of it. A word search of the candidates found Fn4 and its critics; I read only the matching lines.

**On the web:** DuSell and Chiang 2020, the background and the algorithm in the paper itself, not the experiments. The laddering study only as a summary of its abstract. Joulin and Mikolov, Lang and Stolcke only as DuSell and Chiang describe them. A search for hidden Markov or switching linear models with a stack found none, which does not show that there are none. A search for return to an earlier level in faces found no study of it.

**Rough or unproved:** that the level beneath is "nearly" untouched (§3.3), the sizes in §2, the small use in §6.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
