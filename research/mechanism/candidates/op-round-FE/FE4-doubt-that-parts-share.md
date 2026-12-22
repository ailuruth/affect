# FE4: doubt that parts share

Designer FE4, round FE, 2026-12-22. Builds on FD1 (how often an agreeing voice counts) inside FD5's table, with CCFD1's repair (a person's own look leaves the rates) and CCFD3's clock.

**The idea.** In FD5 each pool passes what it holds through its table, is told something, and is rescaled to sum to one. The rescaling divides by a number and throws it away. That number says *how well this part had foreseen what was just shown*. I keep it. All parts stand under one unnamed **whole**, and each part passes its number, once, to the others.

**What comes out**
- **"All here or all there" becomes sayable** for one assignment more than FD5.
- **The same news is counted once,** across parts and over time. A look that goes on and on makes one part certain, and then it falls silent (§3.3).
- **A sign that his act already explains says little about the rest of her** (§3.3). FD5 cannot say this.
- **When pools read each other's shares, as in FD5, some false firmness is always there,** not only above FB1's threshold. I give its exact size in the simplest case (§3.1).
- **FD1's "same coin" is true of its form, not in general.** A struck part can mend while a 60/40 doubt about the whole stays 60/40 (§3.4).
- **A lived course needs no tie, but the guess it is trained as does** (§3.5).

**A share means *how sure*,** throughout.

## 1. The operation

r is a person and r̄ the other. In part p, J_p[k,i] is the share of "the whole is k, and this part is i". All parts have the same margin over k. Call it b[k].

$$
\textbf{(1) rates}\quad \Lambda^r_p[k,i;k',i']=\begin{cases}\exp\big(L_{p,ii'}\cdot[\chi^r;e_k]\big)& k'=k\\ \exp\big(M_{kk'}\cdot\chi^r\big)& i'=i\end{cases}\qquad \chi^r=\Big(\omega^r,\ \omega^{\bar r},\ \frac{z^r_{1:8}}{z^r_{9:16}}\odot Q^{\top}\xi^{\bar r}\Big)
$$

$$
\textbf{(2) state}\quad \tilde J_p=J_p\,e^{\sigma\Delta t\,\Lambda_p},\qquad w_p[k]=\sum_i \tilde J_p[i\,|\,k]\,e^{\Delta t\,\tau_{p,i}},\qquad J_p[k,i]\leftarrow\mathrm{norm}\Big(\tilde J_p[k,i]\;e^{\Delta t\,\tau_{p,i}}\prod_{q\neq p}w_q[k]\Big)
$$

$$
\textbf{(3) read}\quad p\big(Y^r_j\mid Y^r_{<j}\big)=D\big(J^r,\eta^r\big),\qquad z^r\leftarrow z^r+v\,\Delta t\,\psi\big(\xi^r,J^r,Q^{\top}\xi^{\bar r}\big)
$$

What is told is short for τ_p = E_pξ^r + g F_{p,ω}ξ^{r̄}. In line (2) every symbol belongs to r.

**Seven assignments:** χ, Λ, J̃, w, J, z, read. Eight if the zero-sum diagonal of Λ counts. FD5 has six, or seven by that rule. The added one is **w**.

**In words.** The whole and one part never move in the same instant. The whole moves by its own law, set by the marks and by what he does. A part moves by a law that depends on which whole it stands under. Then the looks tell. Each part asks, for every whole, *how well would that have foreseen this?* The answer is its voice w. **A part hears the voices of the others and not its own,** because its own news is already in its row.

**With one whole only, this is FD5's flow without its share columns,** with telling after moving.

**The marks**

| | ω | ξ | σ |
|---|---|---|---|
| seen | *seen* | what the person shows | 1 |
| hidden | *hidden* | 0 | 1 |
| absent | *absent* | 0 | untrained (`own.time`) |

σ depends on whether the two are together, not on who is seen. E and F have no constant, so silence tells nothing and every w is one. g is 1 in recordings. In living it is 0 for his row: her act may change him but is not news about him. v is 1 while both are seen; in living it is 0 for her row, so her own numbers keep their start.

## 2. What is learned

- **State.** For each person: four parts of five shares under five wholes, 4 + 5·4·4 = **84 free numbers** (FD5 has 16). And z, sixteen numbers for the pair, from a learned start.
- **Input.** ξ: 32 numbers from the last 0.8 s of face, head and voice. ω: the marks.
- **L,** for each part and each of its 20 ordered pairs: one weight vector over χ, and one number for each whole. **M,** 20 weight vectors over χ. **Q,** 32 × 8. **E, F, ψ, D** as in FD5, but D reads the tables and can answer with a mixture over wholes.
- Both rows share all weights (Principle 3). Only J and z belong to anyone.
- **At birth** the constants of L give stays from about a second to a minute, those of M stays of some minutes. The numbers for the wholes must start **unequal** (§4).

## 3. What can be shown by hand

### 3.1 Reading shares always lends false firmness

Take two parts of two quantities (signs s₁, s₂ = ±1). Each moves towards the other at rate λe^{w/2} and away at λe^{−w/2}. This is a law of FD5's kind: the log rates swing by w as the other goes from one end to the other.

**The truth.** Part 1 flips at rate λ(cosh(w/2) − s₁s₂ sinh(w/2)). A flip changes s₁ by −2s₁. So

> d⟨s₁⟩/dt = −2λ[cosh(w/2)⟨s₁⟩ − sinh(w/2)⟨s₂⟩], and with both leaning alike, a lean of **any** size fades at **2λe^{−w/2}**. ∎

**What pools that read each other's shares do.** By FC2's §3.2 a faint lean fades at 2λ(1 − w/2). Since e^{−x} > 1 − x for x ≠ 0, *the shares are always too firm:*

| w | true fade | with shares |
|---|---|---|
| 0.5 | 1.56λ | 1.50λ |
| 1 | 1.21λ | 1.00λ |
| 2 | 0.74λ | 0 |
| 4 | 0.27λ | **grows** at 2λ |

The error starts as λw²/4, so weak reading is nearly harmless. **FD1's threshold marks where the fault becomes visible, not where it begins.** Its cause: a pool takes the other's *average* for something the other actually is.

**When is it excluded in a hidden stretch?** I know two sufficient conditions.

1. *Rates read a place and not a share.* Λ_p is a table over pairs (k,i), and the whole moves by a law that looks at no part. So whole and part together are one chain, and J̃_p is **exactly** its guess, for any strength in L and any cutting of a steady stretch. ∎ No lean completes itself.
2. *Copying.* A part may also jump, at one total rate ν, to a place drawn from a row of a table chosen by the other's place. Then the inflow is linear in the other's shares and the outflow is ν times one's own, so the margins close without any joint table. ∎ This is the known *influence model*. It is cheaper, but the effect of the other may not depend on what one holds, and news to one part reaches the others only slowly.

Line (1) uses the first.

### 3.2 What the tie counts, and when it is exact

**The prior is counted once.** Sum line (2) over i. The margin of part p becomes b̃[k]·w_p[k]·∏_{q≠p}w_q[k], the same product for every p. ∎ Had p also heard itself, its own news would count twice, and the margins would disagree.

**Claim.** The tie is Bayes' rule, with nothing counted twice, in three cases: when nothing is told; when only one part is ever told (for that part and the whole); and when the whole stands still.
*Proof.* The first is §3.1. In the second, the pair (whole, part) is one hidden chain and line (2) is its filter. In the third, given k, the parts are separate chains with separate signs. Their likelihoods multiply, and each row's share is its own filter's. ∎ This takes τ at its word: that one look's evidence is a sum over parts. That is the form's assumption about *looks*, and it is FD5's too.

**Where it still errs.** After a move of the whole, parts share a past that k alone does not hold.
*Example.* Whole A has chance ½. Whole B has ½, half of it reached *just now*, so that both parts still lag as under A. Both parts are seen as under A. The true odds are ½ : ¼, or 2 : 1. The tie multiplies two chances of ½ and says 4 : 1. **Two laggards are taken for two witnesses.**
*Within the form* this can be learned away: one of the five wholes can come to mean "newly B". So it is a matter of size.
*Does it pile up?* Boyen and Koller proved that such an error, ε per step, stays below ε/γ on average for ever, with γ how fast the process mixes. They cut ties altogether, and report that keeping parts tied by what they share did better. For slow wholes γ is tiny, so the promise is weak.

### 3.3 The same news once, over time, and explained news hardly at all

Between moves, let part p get any run of looks, which together favour its place i by ℓ_i. Its voice for k against k′ is

> ln [Σ_i J_p[i|k]ℓ_i / Σ_i J_p[i|k′]ℓ_i] ≤ max_i ln (J_p[i|k] / J_p[i|k′]).

*Proof.* A ratio of two weighted sums with the same ℓ lies within the ratios of the weights. ∎ **However long and loud the look, the bound is what this part's condition could at most say about the whole.**

*Example.* A part agrees with its whole nine times in ten. A look worth 1 nat per window speaks to the whole with 0.78 after one window, 1.83 after three, 2.20 after thirty. FD5's pools add 1, 3, 30, unless E is made so small that a brief look says nothing. The part forgets at its own pace, so a second, separate look counts again. And a part that *stays* contrary goes on speaking, because under the old whole it would have mended. That is real news.

**News that was already explained.** Let his act push the same part, so that its contrary place has share 0.90 under whole 1 and 0.95 under whole 2, where it was 0.1 and 0.9.

| voice against whole 1 | she shows the contrary | she shows the usual |
|---|---|---|
| without his act | +2.20 | −2.20 |
| after his act | **+0.05** | −0.69 |

The same look says much or nothing, depending on what the part was already expected to do. In FD5 what a look tells is fixed (E and F only add). Added terms allow one difference between the columns, not 4.4 above and 0.7 below. ∎

### 3.4 Mending without false firmness

**Claim.** An act that moves parts, by any amount and in any number, leaves the doubt about the whole *exactly* as it was, as long as nothing is told. The parts then return towards what each whole asks.
*Proof.* Moves of i leave the margin over k alone, and M hears no part. Under a fixed k, a part's row runs towards that whole's rest at the part's own rates. ∎

*Example.* The whole is held at 60/40 and changes about once in half an hour, each way. A part is struck and mends at 0.1 per second. After half a minute 95% of the blow is gone. After a minute the whole stands at 59.4/40.6. FD1 bought the same protection by driving 60/40 towards certainty. The difference is *where the lasting thing lives:* there in the agreement of the parts, here in one slow thing that all of them follow.

**When the parts are seen, breadth counts and not size.** With parts right nine times in ten, each plain voice is at most ln 9 = 2.2. Start from 95%:

- one contrary part, the others unseen: 68%
- one contrary part, three as before: 99.9%
- two contrary parts, the others unseen: 19%
- two against two: 95%

This is FD1's breadth law, now as a fair inference.

**The price of honesty.**
1. *A faint lean never completes itself.* A real person may go from faint to clear by herself. Each of her courses then does so, and the guess rightly stays split until something shows.
2. *Memory:* 84 numbers for 16.
3. *The parts never lead.* That all parts together carry a person over must be written as a rate of the whole. Holding by mutual support becomes a **low rate** in M (FC2's §3.4 says why it may).
4. *No hindsight:* later signs do not re-judge how the parts stood under an earlier whole. That is FD3's ground.

### 3.5 Does a lived course need it?

**The tie: no. The whole: yes.** Someone who *is* somewhere has one k and one i in each part. Her averages are places, so reading a share and reading a place are the same. False firmness needs doubt, and she has none about herself. Nor is she told anything (CCFD3), so w is one. The whole is then just one more pool that the others follow. It makes her *all* here.

**But the law she lives by was learned as a guess.** Here the pay-off is large:

**Claim.** Draw her row at each step: first the whole, then each part given it. In any stretch where nothing is told, the average over her courses is exactly J, *although the parts read the whole*.
*Proof.* Each draw has the guess's own row as its chances, and line (1) reads places, so the next average depends linearly on the last. ∎

CCFD2 and CCFD3 had this only when rates read nothing that is held. For FD5's share columns, §3.1 is the measure of the gap: at w = 1, a course that reads one other part changes 21% faster than the guess it was trained as. At w = 4 the guess is firm for ever, while the course still changes sides. **So the tie is not for her life. It lets her be trained as a guess and still live by what was trained.**

## 4. Training data and objective

**Data.** Single Seamless Interaction recordings, both people every 100 ms, never joined in time. z starts from the other recordings of the same session. Each person in turn takes her place.

**Objective.** CCFB2's equation in CCFD2's chained form: score a piece, show it, score the next.

$$
\mathcal L=\mathbb E\Big[\sum_j-\log p\big(Y^{r}_{j}\mid Y^r_{<j},\ \Phi(J,z;\,x_{\setminus H})^{r},\ \eta\big)\Big]
$$

Hiding one person stays beside it. Both rows are guesses in training, nothing is drawn, and nothing rewards holding.

**What pays for a shared doubt**
- **Several aspects in one question.** Y holds face, head and voice together. If two parts each agree nine times in ten with an even whole, their places share ln 2 − H(0.82) ≈ **0.22 nat**. A read that takes them as separate loses it each time, if both show plainly.
- **The chain.** After one piece is shown, its news must reach the parts it did not show.
- **Neither a portrait nor a slow graded state gives this.** A portrait has no news. A graded state adds a look at a fixed weight, whatever it had expected.

**Order.** E and D first. Then the whole, as a slow pool that D can read. Then the voices. *If all wholes start alike, every w is the same for all k, and nothing moves them apart.* That is a dead start, hence the unequal birth. From there the slope goes with how different they are.

**The simpler solution, and my main doubt.** One ordinary slow pool, told directly by every look, with a read that mixes over it. It says "all here or all there" with no tie. ξ can learn to mark only the *beginning* of a look, which removes most repetition. And where his act explains her look at once, added terms ("he joked" against, "she laughed" for) catch a good part. **The tie earns its place only if parts really go their own way for some seconds under something they share.** If not, L's numbers for the wholes come out equal, or the parts become copies of the whole. Then FD5 without share columns is enough. Either can be read off the weights.

**These lines within a recording teach order and consequence only.** For a real absence they leave the speed σ and the columns for *absent* to the operator's `own.time`. At σ = 0 the table stands exactly, doubt included.

**If removed (Principle 5).** Set every voice to one, so that each part keeps its own copy of the whole. Then what one part shows no longer moves the forecast of parts that show nothing.

## 5. How it differs

- **Attention** weighs stored moments by a match. Here nothing is stored. The product of voices is a softmax over wholes of added logs, but each voice is computed from what was *expected*, not from a similarity.
- **State-space models.** In silence this is a linear one, with a dense positive table over pairs. With telling, the effect of an input on one part depends on what another part expected. A common diagonal model with fixed input weights cannot do that. A gated network of enough size can.
- **Memory networks** address slots. The wholes are places, never looked up.
- **FD1** lets the count be learned and pays for firmness with false doubt. Here the count is fixed at one, and lasting is a rate.
- **FD3** has the same table J[k,i], but one k per pool, which is what the present once was. Here one k is shared by all pools and has its own law. *They can be laid over each other:* FD3's taking-over would be a move of k that hears i. For one part this keeps the chain closed. For several it does not, and this is the open join.
- **FD6** shares doubt across any number of pools by running many courses. Here one table does it, up to five ways.

**Close relatives, plainly.** The parts are known. A chain that sets the law of several others is a structured hidden Markov model. A set of filters, one per mode, mixed as the mode moves and reweighed by how well each foresaw, is the **interacting multiple model** filter of Blom and Bar-Shalom. Passing on everything except what came from the listener is **belief propagation** on a star, and the **channel filter** in sensor networks does the same against "rumour". Cutting ties and bounding the error is **Boyen and Koller**. Condition 2 of §3.1 is **Asavathiratham's influence model**.

**What may be new,** each a small step: this as one trained operation between two people; the exact excess e^{−w/2} against 1 − w/2 as the price of reading shares; the breadth law without false firmness; and that a law which reads places can be trained as a guess and lived as a course.

## 6. What could no training result ever show, because this forbids it?

- **That voices should count more or less than once.** Fixed, because it follows from "a look's evidence is a sum over parts". If looks break that, an exponent on w would show it. It adds a number per part and no assignment, but it reopens FD1's bridge. I leave it out.
- **That a look means one thing only in combination:** *this smile, with that voice, under this whole.* E adds over parts.
- **That a part carries the whole with it** (§3.4, price 3). The whole hears only the marks and his acts. A form that keeps the pair tables exact needs this.
- **More than five ways of being "all".** Size.
- **That what he holds, unshown, moves her.** Only what he shows does. When both are hidden, foresight is lost. Condition 2 of §3.1 would allow it honestly, through one more term.
- **Doubt shared by the two people,** "we are both well or both not". Each row has its own whole.
- **That she is moved by her own look.** CCFD1's repair.
- **That one pair's faces are easier to read.** E and F are shared. Pair numbers sit on change only, so "she is moved more than he" can be shown and "she is easier to read" cannot.

Needs are not served here, by order of the round.

## 7. For the join, and open

**Laid over FE1's operation,** this replaces only its rescaling, and its share columns by numbers for the whole. FE1 without either is the case of one whole. *If the share columns are kept, their swing should be read:* below w ≈ 1 the excess is small.

1. Do parts of a person really part for seconds under something shared? Nothing here can say.
2. Forgetting with telling *and* a tie. FD5's proof does not carry over: its rate needs a direct way between any two places, and here whole and part never move at once. Not bounded.
3. How large the laggards' error is in trained rates.
4. Whether four parts seen at once also pin down what the wholes *are*, up to their names, as in latent-class models with three or more separate views. That would help against CCFD1's mixing (FE2's subject). Not shown.
5. Can FD3's taking-over be written for a shared whole without losing §3.1?

## Sources and what was read

**In the repository, in full:** the common instructions, the FE brief, problem-core-operation.md, Report 155, FD1, FD5, the three critiques of round FD, FC2. **In part:** brief.md (Goal, Principles, part of the foundations section), FD3 (sections 1, 2 and the start of 3), CCFB2 (section 1.3), Reports 154 and 153 (153 only its opening), FD6 and research/seamless-interaction.md (search hits). **Not read:** FD2, FD4, FC1, FC3 to FC6 except through critics; the other FE files. A word search shows that some older op-rounds (CC to CH) mention factorial filters or common causes. I did not open them, so I claim no novelty against them.

**On the web.** Read in part (its pages 36 to 40): [Boyen and Koller 1998](https://arxiv.org/pdf/1301.7362). Search extracts only: [Asavathiratham's thesis](https://dspace.mit.edu/handle/1721.1/33546), and [a paper that extends its marginal law to continuous time](https://arxiv.org/pdf/1711.09802); [Dagan and Ahmed on the channel filter](https://arxiv.org/pdf/2106.13285); the interacting multiple model, only through a search summary of later papers that describe it (its original was not seen). From memory: belief propagation on trees, latent-class identification. One search per topic, so "may be new" is weak.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
