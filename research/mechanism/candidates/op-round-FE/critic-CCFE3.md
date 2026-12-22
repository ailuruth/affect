# Critic CCFE3, round FE: consistency and hand-coding

2026-12-22. All six designs were read in full. Algebra is by hand.

**Main findings**
- **All six stay.** None names a situation, and none rewards holding or an expression.
- **FE1's J should be kept, for a stronger reason than FE1 gives.** Without it, two trained models with *identical forecasts* would give her two different lives (§4c).
- **A law nobody lists: a still face can never say anything.** It sits in FD5 and in five of the six. The repair needs no assignment, and it also closes FE2's first open question (T1).
- **FE4 cuts her off from her own picture of him.** Nothing he is thought to hold reaches her. Repairable.
- **FE5 undoes its own best claim,** that guess and course stay together, by letting nothing tell her drawn row.
- **FE6 credits a goodbye look with what he does at the next meeting,** if the clock stands still in between.
- **FE2's condition depends on the units in which looks are measured.** Repairable.

## 1. Counting

I count every named quantity that a line needs, also one defined only in the text. The zero-sum diagonal is counted for nobody; it would add one where it is not written out (FD5, FE1, FE3, FE4). A condition on weights is listed but is not an assignment.

| Design | Equations | Claimed | My count | Against FD5 (6) |
|---|---|---|---|---|
| FE1 | 3 | 7 (8 with J) | **8:** Λ, u, φ, c, z, read, s, J. Six of them are trained | longer by 2 |
| FE2 | 3 | 7 | **6 and one condition:** Λ, χ, a, c, z, read | equal, with 20 numbers fewer per pool |
| FE3 | 3 | 6 | **6:** χ, a, Λ, J, z, read | equal; 25 places per pool for 5 |
| FE4 | 3 | 7 | **8:** χ, Λ, τ, J̃, w, J, z, read. τ is "short for", but lines use it | longer by 2 |
| FE5 | 3 | 7 | **7:** u, χ, Λ, c, the draw, z, read | longer by 1, the draw |
| FE6 | 3 | 7 (8) | **8:** q, Λ, c, read, w, y, N, G | longer by 2 |

## 2. The designs

**The test, as before.** A choice is **structure** if it says *how* things compete or what a word means. It is **a law about people** if it settles, for every training result, something that could have been otherwise between two people. **Size** is a limit that a larger copy would lift.

### Where the six stand on shared points

| | FE1 | FE2 | FE3 | FE4 | FE5 | FE6 |
|---|---|---|---|---|---|---|
| May her own look enter her rates? | no | all but one direction | no | no | no | no |
| How one own part hears another | averaged | exponent | exponent | by the place of the whole | averaged | exponent |
| His telling reaches her lived row | as moves | left to FE1 | no | no | no | no |
| In living, his row reads her *place* | no | left to FE1 | **yes** | no | **yes** | **yes** |
| Her picture of him reaches her | yes | yes | yes | **no** | yes | yes |
| A seen, still face can tell | **no** | **no** | **no** | **no** | **no** | partly, through K |
| Her lasting numbers keep their start | yes | yes | yes | yes | yes | yes |

### Points shared by several designs

**T1. Two silences are treated as one.** E and F have no constant, "so silence tells nothing". That is right when a person is *hidden*. But a *seen* person whose summary ξ is zero then also tells nothing.

*By hand.* One pool, two places, unit noise per window. The quiet place has its looks around 0, the other around m. The true evidence of a look ξ for the loud place is

> m·ξ − ½m².

E can hold the first term and not the second. Someone at the quiet place shows ξ ≈ 0 on average and is told *nothing* on average, for however long. The truth is ½m² per window in favour of quiet. ∎

- *Kind:* **a law about people:** calm is never recognised by its calm, and a face that has gone still is no news. FD5 does not list it either. It holds unless the summary ξ happens to carry a constant, which no design says.
- *Repair, no assignment:* let ξ carry one more entry: **1 while its owner is seen, 0 otherwise.** Hidden stretches still tell nothing, and they are all that the proof about silence uses (FD5 §3.1, FE2 §3.1).
- *What it gives besides:*
  - FE2 asks what happens if "warmth has its look while its absence has none". Then the absence, plainly seen, speaks against warmth at ½m² per window. FE2's f₋ is no longer zero, and its range closes.
  - FE1's condition (b) needs places whose signs are equally strong. Within one pool the constant removes that need. Between pools a cross term of the centres remains.

**T2. His row reads her place.** FE1 §3.3 is right: he cannot have seen it. In FE3, FE5 and FE6 the partner's state stands in the rates, and in living that state is a place.
*Repair:* keep her guess c^∘ beside her place, as FE1 does, and let his row read only the guess.

**T3. An act aims the same way whatever her other parts hold.** In all six, the act and the *other* parts enter a rate as separate factors. So an act shifts the resting balance ln(rate 1→2 / rate 2→1) by the same amount under every state of every other part. FE3 proves this for the rival it compares itself with. It holds for FE1, FE2, FE4, FE5 and FE6 as well, and for FE3 between pools.
- *Kind:* **a law,** partly open. Inside one pool the aim may turn with the place held.
- *Repair:* say so. FE3's case is the form that lifts it for one pool. In FE4, one set of channel weights per whole would do it; that is size.

**T4. Doubt itself never moves her.** This comes with averaged rates and is nowhere listed. At even odds between two readings of him, she does the even mixture of what she would do under each. Hesitating *because* she does not know how he is cannot be learned.
- *For her own parts this is structure:* it follows from what a share means.
- *For his parts it is a choice.* FE1 calls the average "the right rate for someone who does not know". That would be so if his hidden place acted on her. By FE1's own condition (c), people answer only what is shown. Then his guess is a number both could know, and *any* use of it is honest.
- *Repair:* list it as form. Freeing it is an idea for FF (§6).

---

### FE1: held as a guess, lived as a course

**Strongest form.** One table is averaged for what can be known from outside and drawn once for where she is. What an onlooker would be told, she must do. Then her life follows the trained law exactly, as long as her parts read only the guess. I rechecked the J identity, 0.86, 2λe^{−J₀}, nt > 1, 0.28 against 0.04, and 1.4 against 5. They agree.

**1. What J lays down about her.** FE1 lists "a sign is only a sign". Two more follow from J[k,i] = c_i(φ_i − φ_k)₊.
- *He can move her by this road only towards what she already looks like.* **A law,** softened by L, which has no such limit.
- *What she hides best is talked away most easily.* Let her be at 1 and look 99 % like 2. His look for 2 then carries her over at nearly full strength. The pretence, once answered, becomes true. **A law about people.** Some may be like that, but nothing could show it.
- *Repair:* list both. I would keep them, since they are the price of a life that follows the forecasts.

**2. J is one of many.** Any flow with the same net gain p_i(φ_i − φ̄) would serve. For instance, only places below the average are left, and only those above it are entered. FE1's choice moves her more often than needed. Under its §3.1 no act shows the difference.
*Repair:* say "a cure", not "the exact cure".

**3. "Faithful" and "coherent" are two different lives.** §3.1 needs rates that read the guess. Line (3) lets them read her places (Λ_s). FE1 says this, but its opening promises the first and its lines give the second.
*Repair:* one sentence at the top: "exact while her parts read the guess; the lines choose the other, for the sake of the ties".

**4. Length.** *Repair:* write Fu where φ stands. Seven remain.

**Structure:** the average, the kept guess, g, the place kept out of his row. **Size:** products over pools.

**Ruling: stays. Most promising.**

### FE2: what fixes the quantities

**Strongest form.** The doubt between "told" and "changed" is one number per ordered pair. Loud looks for *and* against close it to about λf/f₋. So only that one number needs fixing, and 31 of 32 weights can stay free. I rechecked §3.2, both ends, 0.0033, and the proof of §3.3. They agree.

**1. "At right angles" depends on units.** Measure one of the 32 numbers in half the unit. Its values double, its weights in L and E halve, and its part of L·(E_i − E_k) falls to a quarter. So a table that met the condition no longer does, though nothing about people has changed. The condition picks *one* version, but which one is an accident of how looks are scaled.
*Repair, no assignment:* ask that the two readings be **uncorrelated over the looks that occur:** L^own_ki·ξ and (E_i − E_k)·ξ. This is the same in all units. The first-order argument of §3.4 still holds, since sliding along E_i − E_k always creates such a correlation if that reading varies at all.

**2. What is fixed is a convention, and should be called one.** The headline asks when the words "mean one thing". §4 says rightly that no forecast can prefer the true version.
*Repair:* "when they mean nearly one thing, and which one we take inside the rest".

**3. Own and partner's shares stand in the exponent.** So its §3.1 stays open exactly where false firmness enters. *Repair:* averaged rates (§4b).

**4. The removal prediction is about readings.** "Two trainings may disagree" is not a change of behaviour. *Repair:* use its better half: her picture of him drifts with her own acts.

**Law it keeps:** one aspect of a look does not both tell of a change and bring it. Named. It is far smaller than the law it replaces.

**Ruling: stays.** It should be laid over every other design.

### FE3: a case that lasts by being lived by

**Strongest form.** A case can fall only while she is away from it. So its life is a race between coming back and taking over, and it lapses by itself when nothing brings her back. An easy following tells "made firm" from "left over". I rechecked T, 900 s and 9,900 s, the product identity, both halves of §3.4, 0.12 and 0.027. They agree.

**1. A wrong sentence.** "In a hidden stretch the first never happens, because nothing tells." If r is hidden and the other is seen, F still tells about r. *Repair:* "when both are hidden".

**2. The edge of the standing rule.** FE3 says he can bring her to live by another case, and that this keeps the rule by the letter. I agree: the five laws stand still, and a case is a state. But a case has no longest life, and it decides what his next act does to her. **So this is a way in which living changes how she is moved, for as long as the case stands.**
- *Repair:* none is needed within the rule. It bears on the question already before the operator, and should be mentioned there.

**3. Its price for her** comes from the borrowed ban on her own look: "her own act settles nothing for her". *Repair:* FE2's condition lifts most of it.

**4. Reading the table in the exponent,** with 100 columns, invites false firmness more than any other design. *Repair:* averages over the places of the other tables. The product identity of §3.3 survives, since factors still multiply.

**Laws it names:** a case comes only from her present; it never returns by itself; behaviour never speaks of the past directly. **Size:** one case per pool, few editions.

**Ruling: stays. Boldest.**

### FE4: doubt that parts share

**Strongest form.** The number thrown away in rescaling says how well a part foresaw what came. Passed once to the others, it lets a guess say "all here or all there", and makes explained news say little. I rechecked 0.78 against 2.20 as a bound, the ±2.20 table, 59.4 %, 68 %, 19 % and the laggards. They agree.

**1. Her picture of him is idle.** Row r reads the marks, its own whole and ξ^{r̄}. J^{r̄} stands nowhere in it, not even in ψ. In living, his row could be deleted and nothing she does would change. FE4 lists "what he holds, unshown, does not move her", but not this consequence. It fails Principle 5, and it empties Principle 3 of its use.
*Repair, no assignment:* multiply the rates by an average over his whole, b^{r̄}. For r's own row that is a number from outside, so §3.1's exactness stands.

**2. Its main number is about the exponent, not about shares.** "Reading shares always lends false firmness" is shown for e^{w·share}. With averaged rates, the same example gives

> m₁′ = −2λ[cosh(w/2)·m₁ − sinh(w/2)·m₂],

which is the truth (FE1 §3.2). So the table 1.50, 1.00, 0 does not count against FE1 or FE5.
*Repair:* rest the tie on what averaging cannot do: news that crosses between parts (§3.3), and three or more parts.

**3. The whole hears no part.** A person struck in every part is, altogether, as before. **A law,** and named. The cost is large: nothing small can ever grow into a change of the whole, except through a rate of the whole itself.

**4. Its drawn row is told nothing,** so it is deaf to what was booked as telling. *Repair:* FE1's J, with (whole, part) as the place.

**Structure:** hearing the others and not oneself. **Size:** five wholes.

**Ruling: stays,** as an addition for *his* row (§4).

### FE5: small acts that do not add up

**Strongest form.** Healing and lasting together need two speeds of return, so no steep rate can replace a place one comes back from. "Small" then means "slower than she settles". Nothing in the lines marks such a place. I rechecked claims 1 to 3, (2v + r)/v², 5.9 against 1.5, and 0.004 nat. They agree.

**1. The course parts from the guess after all.** Change 2 is offered as what keeps the two together. But ℓ = 0 lets no telling reach her row. So whenever he shows anything that F reads, they part at first order.
*Repair:* FE1's J in place of ℓ, at one assignment. "Small signs" then act on her as small acts, and §3.4's last sentence has to go.

**2. Claim 4 is too wide.** "An act after which *both* are less sure must be a change" fails with a third place. *Example:* (0.8, 0.1, 0.1) and (0.1, 0.8, 0.1), both told for the third place by a factor 4. They become (0.62, 0.08, 0.31) and (0.08, 0.62, 0.31). Both are less sure, by telling alone.
*Repair:* "whose odds *between 1 and 2* both move towards even". The class of moments offered to FE2 must be stated in those odds.

**3. The table and the formula differ.** At 1 s apart the printed bound gives 0.02·(1 + 5·5.02) + 0.008 ≈ 53 %. The table says 31 %, which is right for a finite string of ten.
*Repair:* say that the table sums ten acts only.

**4. "One is not unsettled by one's own act"** is called a real price. *Repair:* FE2's condition lifts it.

**Laws, all named:** something always remains; a constant rate of return; no degrees of being shaken within a pool. The free sign of G is exemplary: "prepares", "hardens" and "nothing" are all open.

**Ruling: stays,** mostly as an account of what the table can already do.

### FE6: what a look has come to do

**Strongest form.** She keeps a small dictionary about him: what his looks say, and what hers do to him. Its entries firm up with use and rest without it. The one crossing it needs, from what he means to what moves him, concerns him alone. I rechecked the four tellings, the bound ln(N/N⁰), 1 ± √(1 − π₀) and 17 %. They agree.

**1. A trace that waits.** q fades with σβ. When the two are apart, σ may be zero. Then the last looks before the parting are still "in the air" when they meet again. v turns to 1, and *what he does at the reunion is written into the column of her goodbye look.* In the recordings q starts fresh each time, so training never meets this.
*Repair, no assignment:* q starts empty at each meeting. It belongs to hearing, not to what she holds.

**2. "Exactly as they are"** is not exact. A trace fades but does not end. *Repair:* "what is still written after T seconds of disuse has the factor e^{−βT}".

**3. Does it keep the rule? Yes.** G^∘ stays at its start, and G^• is read only in his row. FD4's fault is gone.

**4. One surprise is written into every column in the air,** his own look's and hers alike. Which of the two was meant is sorted out only by many uses. So "what her look does" and "how he goes on after his own look" stay mixed while evidence is thin.
*Repair:* list it beside its "simpler solutions".

**5. The experiment of §3.5** holds between looks given *from the same state*. ψ sees both guesses, not her place. *Repair:* add the place to its first limit.

**Laws named:** meaning does not wear off; late use counts no more than early; one table for all his conditions. **Size:** eight kinds of look.

**Ruling: stays as an ingredient.**

### Principles at a glance

| | 1, 2, 4 | 3: reads him through her own law | 5: removal predicted | 10: one core |
|---|---|---|---|---|
| FE1 | yes | yes | yes, three | yes; J follows from living the trained law |
| FE2 | yes | yes | weak | yes; the condition is an explicit constraint |
| FE3 | yes | yes, except T2 | yes, two | yes |
| FE4 | yes | **reads him to no effect** | yes, but his row fails it | yes |
| FE5 | yes | yes, except T2 | yes | yes |
| FE6 | yes | yes, and asks for his dictionary | yes, three | yes |

Principle 6 is unserved by order of the round. Principles 7 to 9 are not touched.

## 3. Most promising and boldest

**Most promising: FE1.** It alone asks whether the life she leads is the one that was trained, and it says when the answer is yes.

**Boldest: FE3.** It turns "how long does it stand" from a constant into a race, and it names the one observation that would show that following makes firm.

## 4. Where the six meet

**(a) May her own look enter her rates? Yes, under FE2's condition as repaired.** Removing it altogether settles a real question about people: that a face put on, or a word of one's own, never changes anyone. Three designs call this a real price. FE2 shows that one number was in doubt, not 32. FE1's §3.1 does not need the removal: her look is *shown*, so rates may read it and the proof stands.

**(b) How one part hears another: by an average of rates.** FE1 and FE5 reached it independently. The exponent is out for her own parts, because it lends firmness that no course has.
- *A drawn place* is the same law at a corner. That is right for her course.
- *A voice passed once* answers another question: how *news* crosses, not how *states* act. It can be added.
- For his parts the average is a choice (T4). I keep it for shortness.

**(c) Should telling her become moving her? Yes.**
- FE2 shows that a trained model can book an effect of his as telling or as changing, within a range, and forecast the same. If telling is dropped from her lived row, the two bookings give two different lives. With J they give one: her acts then have exactly the forecast's chances (FE1 §3.1, §3.6), and the forecasts agree. **So J makes her life independent of our bookkeeping.**
- "But a sign may be only a sign" is true, and it is equally true of L. A learned rate is a forecast too. Living turns *all* of it into cause. Refusing this for F alone would be the arbitrary step.
- *Limits.* Independence is exact only while her parts read the guess. For **his** row the booking still matters, because g silences F and not L. FE2's condition is needed there.

**(d) Eight numbers or a table? Eight numbers.** FE6's own figures put a look's own part at 0.005 nat per use, after the common part. What the numbers cannot do: bind an old look to a new effect, or promise that an unused meaning rests. *What to take from FE6 now:* its warning that only differences between looks are causal. *What to take next:* that **his own look** may say something special about him (§6).

**Laid over each other, or not**

| | Over FE1's operation |
|---|---|
| FE2 | **Yes, fully.** A condition on weights |
| FE5 | **Already inside,** once FE1's averages are there. Its passing places are something training may or may not find |
| FE4 | **Yes, for his row.** By FE1 §3.2 her course needs no tie, but her guess about herself is also mended |
| FE3 | **Yes, in one pool,** as a fixed pattern of moves with averaged rates |
| FE6 | **Yes,** in place of z |

**Excluding each other:** FE3 and FE4 use the same 5 × 5 table for different things, a pool's own past and a shared whole. FE4 says itself that the join is open. FE5's ℓ = 0 and FE1's J exclude each other. FE5 and FE6 can both follow a string of looks, one by a place and one by a trace, and one of the two is enough.

**Not worth their length now:** FE4's second table for *her* row; FE6's evidence per entry; FE3's editions.

## 5. The one operation I would carry on

r is a person, r̄ the other; ∘ marks hers. ξ carries its "seen" entry (T1).

$$
\textbf{(1)}\quad \Lambda^r[k,i]=e^{\,L_{ki}\cdot(\omega^r,\,\omega^{\bar r},\,\xi^r,\,u^r)}\prod_q\big(M^q_{ki}\cdot c_q\big),\qquad u^r=\frac{z^r_{1:8}}{z^r_{9:16}}\odot Q^{\top}\xi^{\bar r}
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t[\sigma(\Lambda^r-\mathrm{diag}(\Lambda^r\mathbf 1))+\mathrm{diag}(E\xi^r+g^rF_{\omega^r}u^r)]}\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi(\xi^r,\xi^{\bar r},c^r,c^{\bar r})
$$

$$
\textbf{(3)}\quad p(Y^r_j\,|\,Y^r_{<j})=\sum_s c^r(s)\,D(s,\eta^r)_j,\qquad s^\circ\sim s^\circ e^{\Delta t[\sigma\Lambda^\circ_s+J]},\quad J[k,i]=c^\circ_i\big((Fu^\circ)_i-(Fu^\circ)_k\big)_+
$$

**Seven assignments:** Λ, u, c, z, read, s, J. **Five are trained.** Rows of Λ_s and J sum to zero. **One condition:** L^own_ki·ξ and (E_i − E_k)·ξ are uncorrelated over the looks that occur.

- q runs over r's other pools and all of the other's. No pool reads itself. Λ_s has her own other places in place of her guess.
- **Marks as FE1's.** σ is 1 while together and untrained when apart (`own.time`). In living, g is 0 for his row and v is 0 for hers.
- **Objective:** CCFB2's, chained, nothing added. A share means *how sure*, a place *which*.
- **The seen entry gives back** what CCFD2's shared channels had lost: a channel may read that he is there at all, so pairs can again differ in how long things last in each other's company.

**A shorter form exists.** Leave out s and J, and let her guess draw each next act and hear it. That has five assignments. By FE1 §3.5 nobody outside could tell the difference while her parts read the guess. It forbids one thing: *she could keep nothing that her looks do not already imply.* For the Goal's "internal state" I would pay the two assignments. But it should stay in view as the honest zero point.

**What no result could show in it:** that a sign from him is only a sign; that what she hides resists being answered (FE1, 1); that doubt about him moves her by itself (T4); that an act's aim turns with another part (T3); that one aspect of her look both tells and brings; that she is of two minds or keeps a fine shade; that "all here or all there" is held about him; that living changes the law by which she is moved. The last is the standing rule.

## 6. Ideas for round FF

**Six designers**
1. **What stillness says.** A seen face that shows nothing, against a hidden one. What does the constant earn, and how far does it fix the quantities by itself?
2. **All lives with the same forecasts.** Which ways of moving her place fit one trained guess? Is there a least-movement choice, and what does each say about hiding something from him?
3. **When not knowing matters.** Let her rates bend with her *doubt* about him, honestly. What must be true of people for a recording to show it?
4. **An act whose aim turns.** FE3's case as a fixed pattern in one pool, with averaged rates. When does another pool's state need to turn an act round, and what is the smallest term?
5. **All here or all there, about him.** FE4's voice for his row only, with her picture of him reaching her again.
6. **How loudly he speaks.** FE6's private telling in eight numbers: his own look through channels scaled for him. How is it told apart from an ordinary habit of movement?

**Two designers and one critic**
- *Designer 1:* ideas 1 and 2, in the operation of §5.
- *Designer 2:* idea 4, or idea 5 if CCFE2 finds that cases are not paid for.
- *Critic:* asks of each fixed choice whether two models with the same forecasts would live differently under it.

Needs are not designed here. FE3's cases bear on the question already before the operator: they let living change how she is moved without touching her law.

## 7. Read and not read

**In full:** the common instructions, problem-core-operation.md, the FE brief, Report 155, all six FE designs, FD5, CCFD1, CCFD2, CCFD3. **In part:** brief.md (Goal, long-term goal, prior work, Principles, and the first lines of the foundations section). **Not read:** FD1 to FD4 and FD6, FC2 and CCFB2, except through the files above; every cited paper; the other two critiques of this round. No web search was made.

**Not rechecked:** FE1's Birkhoff step and its two statements about the mean of κ; FE2's argument against curved renamings; FE3's §3.7 and its claim about gradients; FE4's use of Boyen and Koller; FE5's comparison with FD6; FE6's shrinkage formula. T1 assumes a plain bell-shaped density. Whether training would arrive, and novelty, are left to CCFE2 and CCFE1.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
