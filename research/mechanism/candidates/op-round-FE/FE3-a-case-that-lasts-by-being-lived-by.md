# FE3: a case that lasts by being lived by

Designer FE3, round FE, 2026-12-22. Builds on FD3 (what that moment was, against what is now) and on FD5's movement, and answers CCFD1, CCFD2 and CCFD3 on FD3.

**The idea.** A standing case can be overturned only while she is away from it. So how long it stands depends on whether she comes *back* before the new thing takes over. That makes one number, the chance of coming back in time, the measure of a case. When it is small, the table only remembers where she is coming from. When it is large, the case governs through many comings and goings.

**What comes out**
- **Lasting is returning.** The mean life of a case has an exact form (§3.1). If what brings her back is an occasion from the other person, the case lapses when the occasions stop. No line has to say so.
- **Being followed does not by itself make a case firmer.** A plain case is firmest when it is fresh (§3.2).
- **It can become firmer, and FD3's table can already say how:** by being decided again in a firmer edition. The critics' repair, letting the rates see what stands, works less well than hoped (§3.3).
- **How long cases last can never show whether following made them firmer** or whether the firm ones are simply left over. Only followings that put nothing at risk can show it (§3.4).
- **Two plain pools do as well in three situations out of four** (§3.6). The table is needed for a *guess*, soon after an act whose effect depends on the case. For her own lived course it is needed much less.

## 1. The operation

r is a person, r̄ the other. In each pool, J[k,i] is the share of "k stands, and i is now". The present is c[i] = Σ_k J[k,i], what stands is b[k] = Σ_i J[k,i]. From a place (k,i) there are two kinds of move and no others: **the present changes,** (k,i) → (k,j), and **the present takes over,** (k,i) → (i,i) for i ≠ k. Call either one m.

$$
\textbf{(1) rates}\quad \Lambda^r[ki\to m]=\exp\big(L_{ki,m}\cdot\chi^r\big),\qquad \chi^r=\big(\omega^r,\ J^r,\ a^r\odot Q^{\top}[\omega^{\bar r};\xi^{\bar r};J^{\bar r}]\big),\qquad a^r=z^r_{1:8}/z^r_{9:16}
$$

$$
\textbf{(2) state}\quad J^r\leftarrow\mathrm{norm}\Big(J^r e^{\Delta t[\sigma\Lambda^r+\mathrm{diag}_i(E\xi^r+g^rF_{\omega^r}\xi^{\bar r})]}\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,J^r,Q^{\top}[\omega^{\bar r};\xi^{\bar r};J^{\bar r}]\big)
$$

$$
\textbf{(3) read}\quad p\big(Y^r_j\mid Y^r_{<j}\big)=D\big(\textstyle\sum_k J^r[k,\cdot],\ \eta^r\big)
$$

**Six assignments:** χ, a, Λ, J, z, read. **Seven** with the diagonal, which makes the rows of Λ sum to zero. By CCFD3's strictest rule the sum inside line (3) is an eighth. FD3 needed two tables of rates and a rule to join them. Here both kinds of move are entries of one table, so FD3 costs FD5 no further assignment. It costs size.

- **Marks.** ω^r and ω^{r̄} say *seen*, *hidden* or *absent*, for each person. ξ is what is shown, and zero when that person is not seen. σ is 1 while the two are together, seen or hidden. When they are apart it is untrained (`own.time`).
- **g** is 1 in recordings. In living it is 0 for his row, so her own act is not news about him.
- **v** is 1 while both are seen. In living it is 0 for her row, so only his z is written.
- **Telling speaks about the present only:** diag_i adds the same amount to J[1,i], J[2,i] and so on.
- **What r shows is not in r's rates** (CCFD1's repair). So an act that settles something for her is his act. What she shows only tells. That is a price, and FE2 may find a weaker condition.
- **A share means *how sure*.**

"His row guessed, her row drawn as one course" is laid over this unchanged (FE1). Her place is then one pair (k,i), and nothing tells her where she is.

## 2. What is learned

- **State.** J: per person, four pools of 5 × 5 shares. z: per person sixteen numbers, as in FD5.
- **Input.** ξ: 32 numbers for a person's last 0.8 s. ω: three marks.
- **L.** Per pool 25 places, each with four changes of the present, and 20 of them with a taking-over: 120 weight vectors over χ (3 marks, 100 shares, 8 channels).
- **Q** is 135 × 8. **E** is 20 × 32. **F** is two tables of that size. **ψ, D, η** are as in FD5.
- **At birth.** The weights on J are zero. The five laws are equal. The constants for taking over are spread, so that some pools begin with a good chance of coming back in time and some with a poor one.

All weights are shared by both rows and all pairs. Only J and z belong to anyone.

## 3. What can be shown by hand

Results hold for given rates. They are exact while the weights on J are zero, and otherwise approximate.

### 3.1 Which laws renew their own case

Under case k, call the present *home* when it is k and *away* otherwise. Treat all places away as one. Let α be the rate of leaving home, β the rate of coming back and γ the rate of taking over while away. A new case starts at home. Its mean life T satisfies

> T = 1/α + 1/(β+γ) + β/(β+γ) · T, so **T = 1/α + (1/γ) · (α+β)/α.** ∎

The second term is CCFD1's Γ(1 − q) read as a life, since the share of time away is α/(α+β). The first term was missing. It matters when cases are short.

Each time she is away, she comes back in time with chance

> **ϱ = β/(β+γ),** and a case survives β/γ departures on average.

So a case can last in three ways: she seldom strays, she soon returns, or the new thing is slow to take hold. *A law renews its own case when it brings her back faster than anything else can settle.* With several places away, ϱ becomes one number for each of them: the chance to reach home from there before a taking-over. These numbers can be read from the weights.

**A case can lapse because nobody lives by it.** All three rates hear the other person. Suppose β is small in itself and raised by certain of his acts. *Example,* per second: α = 1/600, γ = 1/300.

| | β | mean life of the case |
|---|---|---|
| no occasion comes | 0 | 900 s, a quarter of an hour |
| an occasion about every 20 s | 1/20 | 9,900 s, 2¾ hours |

Nothing in the lines says "unused cases expire". It follows if training finds that occasions bring people back. What governs after the lapse is whatever she was in meanwhile. If one of the five quantities comes to mean "nothing much" (CCFD3), its law is what remains when no case is left.

**Hours from minutes.** α and β are seen often within a recording. Only γ is rare, and it is learned by counting takings-over against time spent away, over many recordings. A life of hours is then a product of learned rates. That the same rates hold at hour three is still form.

### 3.2 A plain case is firmest when it is fresh

Let a be the chance of being away, given that the case still stands. The chance per second that it falls is γa, and

> a′ = α(1 − a) − (β+γ)a + γa², with a = 0 at the start.

At a = 0 the right side is α > 0, and at a = 1 it is −β ≤ 0. So a rises towards the smaller root and never falls back. ∎ **Under fixed rates its hazard starts at zero and only grows,** until it is level. CCFD1's sentence stands: a followed case is renewed. But it is not strengthened. It even loses a little of its first firmness.

### 3.3 Following can make it firmer, without a second state

**The table already sees that a case is followed.** Its rates carry both k and i, so "home" is a place of its own and can have its own moves.

**The critics' repair, tried by hand.** CCFD3 lets a second pool see the margins b and c, so that it can move from *fresh* to *tested*. Take two cases, and let the second pool's rate depend on what stands and what is now through e^{u_k + w_i}. Then

> (rate at 1,1) · (rate at 2,2) = (rate at 1,2) · (rate at 2,1).

Both sides are e^{u₁+u₂+w₁+w₂}. ∎ So, over the two cases, following cannot count for more than straying. *The margins cannot say "followed", because "followed" is an agreement between them.*

That is why χ holds J itself. It adds columns, not an assignment. A second fault remains: a new case and an old one look alike once she is home. So the second pool must start afresh at *every* departure, or it credits a new case with the age of the old one.

**The shorter way: a case is decided again.** Let two of the five quantities, 1 and 1⁺, look alike in behaviour. Under law 1, an occasion met at home moves the present from 1 to 1⁺. Then 1⁺ takes over, by the ordinary move. Under law 1⁺ she strays less, returns sooner, or is overturned more slowly.

- Living by the case writes its firmer edition. A departure does not.
- The old edition is gone, so nothing is credited to the wrong case. A new case starts in its own first edition.
- If the move to 1⁺ is raised by occasions, following counts. If it runs by itself, only time counts. The weights say which.

So FD3's most serious admission, that no result could ever show a case growing firmer by being followed, was too strict. What is form is only the *number* of editions: two cases with two editions fill four of five quantities. Firmness grows in steps and then stops.

This also answers CCFD3's point that the same thing happening again does nothing. It can do something: it can move 1 to 1⁺.

### 3.4 Firmer, or only left over?

A guess about him can grow firmer without anything in him doing so. Some cases are loose and some firm from the start. The loose ones fall early. What still stands is probably firm.

**Claim.** From how long cases last, the two cannot be told apart.

*Proof.* **Made firm:** a fresh case falls at rate h and becomes firm at rate f. A firm one falls at rate h⁺ < h. The chance that it still stands after time t is

> (1 − B) e^{−(h+f)t} + B e^{−h⁺t}, with B = f/(h + f − h⁺).

Since h > h⁺, B lies between 0 and 1. This is exactly **left over:** a share B is firm from birth and falls at h⁺, and the rest falls at h + f. Conversely, every such mixture, with rates H > h⁺, comes from f = B(H − h⁺) and h = H − f, which is larger than h⁺. ∎

If one kind of occasion speeds up all these rates alike, only the clock changes, and counting occasions does not help either.

**What does tell them apart: followings that put nothing at risk.** Let there be a stretch in which the case is followed but could not have fallen, so both falling rates are zero. If following makes firm, the share of firm cases rises to 1 − e^{−ft}. If firm cases are only left over, nothing falls, so nothing is sorted, and the share stays B. **An easy following proves nothing about a case. If the case is nevertheless harder to overturn afterwards, the following has made it so.** ∎

So the difference is learnable only if easy and hard occasions both occur, and in the same table. Otherwise training picks one of the two stories by accident of birth, and I would read neither.

**For her own lived course** the first story is a move she makes, and the second a place drawn once. To someone watching durations, she looks the same.

**Three kinds of firmness, then.** *Surer:* he has been seen to follow it often, so re-reading is hard. *Left over:* it is probably the lasting kind. *Made firm:* a new edition stands. In a hidden stretch the first never happens, because nothing tells.

### 3.5 When direction turns into precedent

CCFD2 fears that k becomes a lagging copy: only where she was a moment ago. The number ϱ places it.

| ϱ, over ordinary moments | what k is |
|---|---|
| near 0 | **Direction.** The first departure already replaces it |
| about ½ | Even odds that she is back in time |
| near 1 | **It governs** through many departures |

There is no jump. The turning point is **ϱ = ½, β = γ:** from there a case outlives at least one departure on average.

Within the lower rows there are again two kinds, by what makes γ large:
- **Custom.** Taking over hears nothing. What has been the case long enough becomes the rule.
- **A settling act.** Taking over is slow in ordinary moments and quick with some of his acts. This is CCFD2's sign, and I keep it.

Direction may be a stepping stone and not a trap. It needs laws that differ by k. Once they differ, the rate of taking over has a first-order gradient: the share at (k,i) times how much better the later forecast is under k than under i. If the old law is still the right one after she has come home, this gradient lowers γ. I have not shown that training goes this way.

### 3.6 When two plain parts do as well

The rival is FD5 with a slow pool for what stands and a quick pool for what is now, each reading the other.

**1. In a lived course they do almost as well.** Each pool is at one place. The slow pool's rate from k to i′ has its own weight for every place i of the quick pool. So copying, i′ = i, is one setting of it (the other rates go to zero as a limit). The quick pool's rate from i to j has its own weight for every k. **One thing is missing.** There, the rate is e^{L_ij·ξ + w_ijk}, so an act multiplies it by the same factor under every case. With two quantities, an act then shifts the resting balance ln(rate 1→2 / rate 2→1) by the same amount whatever stands. In the table the shift belongs to the case and may change sign. ∎

**2. In a guess they lose the tie.** With margins only, telling about the present never moves what stands (FD3 §3.3c). The slow pool can be told directly instead. The exact multiplier for case k is Σ_i p(i|k) g_i, where g_i is how well "now i" fits the look. *Once the present has come to rest under each case,* p(i|k) depends on k alone. The multiplier then depends only on k and the look, and direct telling can come close to it. **At rest, two pools do as well.**

**3. Soon after an act they do not.** *Example.* Two cases, even odds. An act leads to "now 1" with chance 0.9 under case A and 0.1 under case B. A look is four times as likely under "now 1" (0.8 against 0.2). It has chance 0.74 under A and 0.26 under B, so

> it tells ln 2 − H(0.74) = 0.693 − 0.573 = **0.12 nat** about what stands.

After an act of the opposite effect, the same look speaks for the other case. Direct telling, which sees only the look, gets nothing if both acts are equally common. When the first act comes again, she expects that look at 0.615 instead of 0.5, worth ln 2 − H(0.615) ≈ **0.027 nat**. That is little, but it returns with every such act.

**4. One plain pool can hold a small table.** Two cases times two presents are four quantities. FD5's pool of five, with a free rate for each pair of places, contains that table exactly. *So a design without this file could still come to have precedent.* What the present form adds is room (25 places for 120 rates instead of 600), and that telling and read are tied to the present.

**In one sentence:** the table is worth having where an act does something else under each case, and where one is unsure which case stands. *What that was shows in how he takes the next thing.*

### 3.7 The same condition gives a case its meaning

CCFD1 showed that quantities can be mixed without changing any forecast. For cases the danger is greater, since no look tells about k directly.

**Claim.** Let the rows of E differ, and let what r shows be absent from r's rates. Suppose that for each present i there is a change i → j, and two moments, between which the factor on its rate differs from case to case. Then the cases can only be renamed, not mixed.

*Proof.* As CCFD1 showed, telling through E lets a mixing T act only among places with the same i. So T consists of one block T_i for each present. Taking over leaves i as it is. So the part of the table that leads from i to j ≠ i comes only from changes of the present, and these keep k. It is a diagonal matrix D(χ). A mixed table of the same form needs T_i⁻¹D(χ)T_j diagonal at every moment. Multiply this at one moment by the inverse of it at another: T_i⁻¹[D(χ)D(χ′)⁻¹]T_i is diagonal. By assumption the entries in the bracket all differ. So T_i only renames. ∎

**In words:** if the cases differ only in constants, "what stands" has no fixed meaning in the trained model. It has one where *some act does something else under each case*. This is what the two pools in §3.6 cannot say. So the case means something exactly where it is needed.

A limit: 1 and 1⁺ of §3.3 look alike, so their rows of E are nearly equal and the claim does not cover them. An edition can be read only from later endings.

## 4. Training data and objective

**Data.** Seamless Interaction, both people, single recordings, never joined. Each person in turn takes her place. z comes from the session's other recordings, as in FD5.

**Objective.** CCFB2's equation in CCFD2's chained form:

$$
\mathcal L=\mathbb E_{(r,t,h,H,E)}\Big[-\sum_j\log p\big(Y^{r}_{j}\mid \Phi_h(s_t;\,x_{\setminus H},\,Y^r_{<j})^{r},\ \eta_E\big)\Big]
$$

One person is mostly hidden. A piece is scored, shown, and the next is scored. The read sees the present only and is not told h. Nothing rewards holding.

**What it pays for beyond a portrait and a slow graded state**
- *A portrait* knows who they are and how they are today. It cannot say that the same act does one thing before some moment and another after it.
- *A slow graded state* with a fixed input map gives an act the same effect whatever is held. It misses acts whose effect turns round with the case.
- *The chain* matters here. Under a hidden case, a piece shown soon after an act is evidence about what stands, and the next act uses it (§3.6, point 3).

**Which stretches teach which part**
1. *Act, piece, act, piece:* the tie, and laws that differ.
2. *Gone and back again, then an act:* whether what stood still stands. This teaches ϱ. The stretch must hold a departure and a return, so about 1/α + 1/β.
3. *Occasions that could overturn, and occasions that could not:* firmness by following (§3.4).

**How likely this is.** The first is ordinary. The second fits into some recordings, if cases are light matters. The third will be rare, and I expect training to leave editions alone.

**What simpler solution would training prefer?** First, k as a label for how these two are today: a constant that is inferred and never changes. Next, direction. Then a small table inside one plain pool. Each is useful, and each earns part of the pay. I cannot show by hand that these recordings pay for more.

**A real absence.** Nothing here teaches it. With σ = 0 every case stands as it was. At any other speed, cases also lapse for want of occasions, at rates learned in company.

## 5. When she lives by it

- **Her own row.** What stands for her may change by what he does, and with it which of her laws applies. The laws do not change, and no lasting number of hers is written. By the letter this keeps CCFD3's rule. It does come near its edge: he can bring her to live by another case.
- **She cannot re-read her own past.** Her lived row is not told anything, so for her a case can be set aside but not discovered to have been something else. Only about him can she say "so that is what it was". That follows from the lived course and not from this table. If the operator wants it for her, her k would have to stay a guess while her i is lived.
- **The pair's numbers and the case** do different work. z says how strongly these two move each other in general. A case says what an act does *now*.

**Removal (Principle 5).** Make the five laws equal: after going away and coming back, she answers the same act the same way whatever stood before. Set only the laws' weights on the partner's channels equal: an act no longer tests a case, and what re-reading is left is the kind two plain pools can do.

## 6. What could no training result ever show?

- **That a case comes from anything but her present.** Every other move is missing from the table. *Form.* Freeing it gives 600 rates per pool, and k would no longer be a past.
- **That an old case comes back by itself.** It returns only by being lived again, in its first edition. *Form.*
- **More than one case per pool, or many editions.** *Size.*
- **That behaviour speaks about the past directly.** Someone who says outright what that evening was tells only about now. *Form,* and a real loss. Freeing it (one row of E for each place) would let k be paid as a portrait of the day.
- **That her own act settles something for her.** *Form,* from taking her look out of her rates.
- **That a case wears out by a schedule.** Only as far as editions can count.
- **That single people live by different laws.** *Form.* z scales the channels but not the laws.

A need is not served here.

## 7. How it differs

- **Attention** can recompute all of this if the whole past is stored. It keeps no fact that stands, and nothing in it is renewed by use.
- **State-space models.** With the weights on J at zero, this is a positive one with a table chosen by the input. The common diagonal ones cannot let an act's effect depend on what is held.
- **Memory networks** keep a slot until something is written there. Here a case is kept by what happens to the *present*, and unused cases lapse because of it.
- **Gated networks** can imitate all of it. Gained are numbers one can read: ϱ, the life of a case, and which act takes over.
- **FD3.** One table of rates instead of two and a joining rule. New are renewal, lapse, editions, the line between direction and precedent, and where the table is needed.
- **FD5.** Same lines and count, larger pools with a fixed pattern of moves. FD5 with four quantities already contains the smallest case.

**Close relatives, plainly**
- *Markov chains with killing* and *regime-switching models:* §3.1 and §3.2 are elementary facts about them.
- *True and spurious duration dependence.* Economists have long asked §3.4's question. Elbers and Ridder (1982) show that, in a proportional hazard model, observed influences on the hazard can separate the two. My claim agrees: without different kinds of occasion they cannot be separated, and with them they can. I found no "easy following" test, in one search.
- *Job matching* (Jovanovic 1979): people leave less the longer they have stayed, because bad matches show early. This is "left over".
- *Memory in cells* (Dodd and others 2007): marks on the DNA packaging recruit enzymes that write the same marks nearby. There, too, a state lasts by being re-made. It rests on many parts and cooperation, where here one table suffices.
- *The law itself.* Spriggs and Hansford's study of overruled decisions finds age nearly irrelevant to the risk, and each earlier negative treatment to raise it by 57 %. That fits a level hazard which acts change, better than firmness by age. It is no evidence about two people.
- *Context-sensitive hidden Markov models* keep earlier symbols in a store and let them set later chances. They do not let the present become its own governor.

**What may be new,** in small steps: the chance of coming back in time as the line between direction and precedent; firmness by following as a case decided again in a firmer edition; the product identity against seeing it from margins; and §3.7, which fixes the meaning of a case by the acts that test it.

## 8. Open

1. Do people have cases that turn an act's effect round *within* a few minutes? Without them, two plain pools suffice and this file adds an explanation, not an ability.
2. Does training move from direction to precedent, or stop there?
3. How much false firmness enters once the weights on J grow? FE4's question. It is worse here, since J has more columns.
4. §3.1 treats all places away as one. With several places, only the chances of return carry over as stated.
5. §3.7 assumes that telling fixes the presents. If E is weak, it does so only weakly.

## Sources

**In the repository, in full:** the common instructions, the FE brief, problem-core-operation.md, Report 155, FC2, FD3, FD5, and CCFD1, CCFD2 and CCFD3. **In part:** brief.md (Goal, Principles, most of the foundations section), CCFB2 (section 1), Report 154, research/seamless-interaction.md (lines on sessions, partners and lengths), CCFC3 (search hits). **Not read:** the other designs, except through critics, and the other files of this round.

**On the web, abstracts or search extracts only:** [Elbers and Ridder 1982](https://econpapers.repec.org/RePEc:oup:restud:v:49:y:1982:i:3:p:403-409.); [Dodd, Micheelsen, Sneppen and Thon 2007](https://www.cell.com/fulltext/S0092-8674(07)00458-8); [Spriggs and Hansford, on overruled precedent](https://escholarship.org/content/qt4ht6r11q/qt4ht6r11q_noSplash_a9f4442574e02b521a8ad9b4442247d2.pdf?t=krn7ud); [context-sensitive hidden Markov models, in a review](https://pmc.ncbi.nlm.nih.gov/articles/PMC2766791/). Jovanovic 1979 through extracts of papers that cite it. One search per topic, so "I did not find" is weak evidence.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
