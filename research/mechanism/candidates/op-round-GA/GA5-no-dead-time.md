# GA5: does every answer begin at once?

Designer GA5, round GA, 2026-12-22. Algebra is by hand. *Example* illustrates a formula and is no evidence. *Rough* means leading order or resting on assumed sizes. "Carried" is the operation of the GA brief.

**The attack half succeeds.**

1. **It fails against the lines.** A *push* begins at once, but an *answer* need not. The parts that are there can say "not yet", on the face (§3.1) and for things (§3.3). No symbol is missing. The sentence *"every answer begins at once"* in our list is false and falls.
2. **It succeeds against the reading.** The lines tell a wait only up to about half a second. Beyond that, answers are learned too slow and too large (§3.2). And whoever moves first is made the leader, whatever the reason (§3.4).
3. **An attempt to shorten also fails.** O's entry at 0.2 s looks like the first to strike, since nobody answers that fast. It is the entry that says "not yet" (§3.5).
4. **One gain:** the sign of that entry is a witness we thought we did not have. A true answer that waits writes it negative. A strike that reaches both at about the same time does not (§3.4).

**Main doubt.** My answer curve (0.35 s of nothing, then a rise over 0.6 s) is assumed. So is that his look and her own course swing at about the same tempi. Grain changes the sizes, though not the principle.

---

## 1. The operation

Unchanged:

$$
\textbf{(1)}\quad \Lambda^r_{\zeta}[s,s']=\sum_{\bar s}c^{\bar r}(\bar s)\,e^{\,\ell_{ss'}+L_{ss'}\cdot(A_s(\zeta)\odot h_{\bar s})},\qquad A_s(v)=n_s\odot(1+\Gamma v)
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathcal G f^r,\qquad f^r=\frac1{p^r}\,D_{g^r}(y^r\,|\,s,u)^{a^r}\Big(e^{\Delta t\Lambda^r_\zeta}\ast\mathcal N\big(\lambda\odot(u-\beta V_{ss'})+(1-\lambda)\odot\big(O\,\langle A_s(\zeta+Hu)\rangle+P\big)(\bar h^r-h_0),\;(1-\lambda^2)\odot(\kappa_s w)^2+\upsilon^2_{ss'}\big)\Big)^{\sigma}c^r
$$

$$
\textbf{(3)}\quad y^\circ\sim p^\circ(\cdot)
$$

**Marks** as carried. *Heard:* a = b = σ = 1. *Lost while together, in her life:* a• = 0, b• = 1, b∘ = 0. *Not measured in a recording:* a = 0, b = 1. *Absent:* a = b = 0 for both, σ untrained (`own.time`).

**Count.** Three equations, six assignments (A, Λ, f, p, c, her look), about 1,970 learned and 2,510 running numbers per person, all as carried.

## 2. What is learned

*In:* two looks of thirty numbers per 100 ms. *Out:* the chance of each next look and, in life, her look. At issue are three tables, all of free sign:

- **O**, 10 ears × (8 ways + 4 lifetimes) = 120 numbers. Each ear has *one* profile over 0.2, 0.6, 2 and 12 s, used for all eight ways it writes.
- **Q**, 10 × 17 numbers: which ways, which of his lifetimes, and how much of W.
- **L**, how each ear changes the speed of each turn.

*(I read "8 + 4" and "17" off the counts of FO6 and CCFZ2.)*

---

## 3. What can be shown by hand

### 3.1 Lifetimes of opposite sign are a wait

Let an ear hear his whole look, and let it push the same way of her face with weights o_j at the lifetimes T_j. If his look steps up and stays, her face goes to Σ o_j(1 − e^(−t/T_j)). It begins with the slope Σ o_j/T_j.

> **Claim 1.** *Weights 3/2 at 0.6 s and −1/2 at 0.2 s give exactly the answer of two stages in a row, 0.6 s after 0.2 s. It begins with slope zero. In general, n lifetimes with suitable signs give n stages in a row.*

*Proof.* 1/((1 + T₁s)(1 + T₂s)) = [T₁/(1 + T₁s) − T₂/(1 + T₂s)]/(T₁ − T₂), by partial fractions. The general case is the same expansion. ∎

So "no dead time" is true of each amount and false of their sum. CCFZ1 said in passing that O could imitate a wait in this way. Here is what training makes of it.

> **Claim 2 (what training wants).** *Let him not answer her. Let his look and her own course have the same spectrum up to a factor, be seen clearly, and let the ear hear his whole look. If people truly answer by the course g(t), with transform G(s) = ∫g(t)e^(−st)dt, then the best O is the one whose answer Ĝ satisfies*
>
> **Ĝ(1/T_j) = G(1/T_j) for every lifetime T_j.**

*Proof.* A wrong answer costs ½∫|Ĝ − G|²·(his spectrum/her own spectrum) dω/2π per second beyond the best forecast. If the ratio is constant this is, by Parseval, the squared distance between ĝ and g over time. The nearest ĝ made of the curves e^(−t/T_j) leaves a rest that is orthogonal to each of them. "Orthogonal to e^(−t/T_j)" means that the transform of the rest vanishes at s = 1/T_j. ∎

*In words:* training does not match the first tenth of a second. It matches answers weighed over 0.2, 0.6, 2 and 12 s. **How much and how late on the whole come out nearly right. Only the exact shape of the start is form.**

### 3.2 How well, and up to where

*Example.* People do nothing for d = 0.35 s and then approach full height with 0.6 s. So G(s) = e^(−ds)/(1 + 0.6s). Claim 2 for 0.2, 0.6 and 2 s gives three equations with the entries T_i/(T_i + T_j). Solved, per unit of true height:

> **o = −0.71 at 0.2 s, +1.49 at 0.6 s, +0.29 at 2 s.**

| Seconds after his look | 0.1 | 0.2 | 0.35 | 0.5 | 0.7 | 1 | 2 | 3 |
|---|---|---|---|---|---|---|---|---|
| people | 0 | 0 | 0 | 0.22 | 0.44 | 0.66 | 0.94 | 0.99 |
| lines, as trained | −0.04 | 0.00 | 0.12 | 0.25 | 0.42 | 0.62 | 0.91 | 1.00 |

That is close. The final height is 1.07 (0.93 if the 12 s lifetime takes part). The price is a slip the wrong way for the first tenth of a second, by 4 % of the answer. If she answers a smile of three widths by a third, that is 0.04 of a width. Nobody would see it.

**What the score gets.** The share of the answer's pay that is reached is Σ o_jG(1/T_j)/T_j divided by ∫g²:

| | reached |
|---|---|
| free signs | **76 %** (12 s adds almost nothing) |
| no weight below zero | **50 %.** Then all goes to 2 s, at height 1.29 |
| 0.6 s alone, with the right decay but no wait | 31 % |
| free signs, but people wait 0.7 s | 50 %, all but a little at 2 s, height 1.34 |

*(In row two, only 2 s has a slope left that asks for more; I checked the other three.)*

So the signs matter. Without them she would be **slow and too warm, and not hasty**. The same happens if waits are long: past about half a second the quick lifetimes cannot hold back any more. A short wait is told, a long one is told as sluggishness.

**Is it paid?** An answer of size G is worth at most ½G²∫g² per second and direction: for 0.3 about 9 nat in four minutes, of which the signs bring about a quarter. *(Rough and an upper figure: clear faces.)* It is also learned *second*. First comes a positive weight at 0.6 or 2 s, and the hold at 0.2 s has a slope only once there is something to hold back.

**Grain.** Over grain, quick movement tells less, so the match shifts toward the slow side and the start is learned less exactly. But grain also brings a wait of its own. A faint 2 s amount seen through grain of its own size is believed late: the miss shrinks by λ(1 − K) = 0.73 per window, a lag of some 0.27 s. ∎ *(K = P/(1 + P), P² = 1 − λ², as in FZ1.)* For faint looks the lines are thus rather too late than too early.

### 3.3 Things: a truer wait, and β is its clock

For a turn, the ear stands in an exponent. When a smile of his has just come on, W says at once *he is smiling*. His amounts at that moment hold what the smile still owes: −β_j of its look, wearing off with T_j. An ear that also weighs his quick amounts therefore hears

> tanh(q − K·e^(−t/T_j)),  K = (weight on the quick amount) × β_j × (his look).

> **Claim 3.** *The speed of her turn after his smile is e^ℓ·exp(L·tanh(q − K e^(−t/T))). If K > q, the ear first speaks* against *turning and passes zero at* **t₀ = T·ln(K/q).** ∎

*Example,* K = 3, q = 1.5, L = 4, T = 0.2 s. The ear is against for the first 0.14 s. Half of the full speed is reached after about 0.33 s. It is under 0.001 of full speed at the start, some 0.03 at 0.14 s, and nearly full after 0.7 s. With T = 0.6 s all times are three times as long. **That is almost a real dead time,** because an exponent of an exponential is nearly a step. The same term makes her wait before she takes his smile for ended.

Two things follow.

- **β has a second job, which nobody has named:** it is how the ears know that something has *just begun*. (For GA1: whoever strikes β must say what tells her this instead. υ leaves a jolt of either sign, and that is no clock.) On smoothed looks this clock is the tracker's.
- **A silent thing "on the way" is not needed.** It would cost one of four seats, and things hasten one another only through the ears' word to silence.

*Limits.* Her guess that he smiles must be right quickly. 𝒢 must not mix "just begun" with "long on"; the tie of the amounts to the thing protects this while he has been in it for one stretch, and I have not worked out more. The ear must be wide enough to bend.

### 3.4 Whom it makes leader, and what it books

> **Claim 4.** *If he moves by himself and she answers after any wait, training books nothing the other way,* provided her past adds nothing to the forecast of his looks once his own past is used. *Proof.* Then the best forecast of him does not contain her. ∎

**A missing wait therefore never turns the leader round.** What does is an *order that is not an answer*:

| What happened | Booked as | Trace |
|---|---|---|
| she answers his look after a wait | her answer. Right | − at 0.2 s |
| she foresees his smile from *his face* and comes first | that part is an answer to an older look of his. Right. But he then also "answers" her, as far as his own past did not foretell him | none |
| she foresees it from *the words* and comes first | **he follows her.** The one who foresees is made leader | none |
| something strikes both, each with their own delay | **the slower one answers the quicker.** With mean waits of 0.3 and 0.6 s (exponential) the quicker is first in 2 of 3 cases | not negative at 0.2 s |
| words strike the speaker, then the listener | the listener answers | − at 0.2 s, as if it were true |
| a clock offset between the two cameras | the one whose clock runs early leads | none of its own; a true wait looks shorter one way |

**The witness.** FU1's strike with independent, alike delays gives the answer H = (a − b)/(2s + a + b), one plain lifetime near 0.5 s without a wait. For the lifetime 0.51 s, Claim 2 gives per unit of height:

| | 0.2 s | 0.6 s | 2 s | ratio of the first two |
|---|---|---|---|---|
| answer that waits | −0.71 | 1.49 | 0.29 | **−0.48** |
| strike of both | +0.07 | 1.04 | −0.13 | **+0.06** |
| half and half | −0.32 | 1.27 | 0.08 | **−0.25** |

So the entry at 0.2 s beside that at 0.6 s says roughly how the mixture stands. This corrects CCFZ3 ("read from the recordings, never from O") and CCFZ1 on FZ1. *It remains weak:* an answer without a full wait but with two stages gives −1/3, smoothing and clock offset move it, and **words in turn look exactly like answers.** A ratio near zero speaks against answering. A negative one does not prove it.

**An unwelcome reading of the same table.** In a half-and-half world she learns the sum, and it does begin at once: after 0.1 s she is 7 % of the way to her final height. She is a little too eager, by two or three hundredths of his look. *The haste itself is too small to see. The false height behind it (half, in this row) is what counts, and a wait would not take it off.*

**Do eight shared ways make it worse?** The eight ways do not. The *one profile per ear* does. Whatever an ear writes, it writes with one timing: the same smile, another look, a nod. If a nod comes back after 0.2 s and a smile after 0.5 s, that takes two ears of ten. And if true answers and strikes go through one ear, their entries at 0.2 s partly cancel, and the witness can be read only for the mixture. Openness A multiplies the whole profile, so *how open she is never changes how long she waits.* That is form.

### 3.5 What would fall if a wait were told truly?

**(a) FV3's wait (ears hear what was d windows ago).** It would make the negative entries unnecessary. It costs about 2,800 running numbers, by FV3's count. Its argument "our ears answer after one window" is now half gone. What is left is that it refuses to book the earliest strikes. *It stays in reserve, with one reason in place of two.*

**(b) Striking O's 0.2 s entry** (ten numbers). This is the tempting cut, because no person answers so fast. It fails: with 0.6, 2 and 12 s alone nothing is left to hold the 0.6 s amount back, and we land near the 50 % row, slow and too warm. ∎ *(In the example 0.6 s then even gets a small negative weight and 2 s carries the rest.)*

**(c) Forbidding any answer in the first window.** Tie the 0.2 s entry to the others so that Σ o_j/T_j = 0. This too saves ten numbers and is true of bodies. Its cost is ĝ(0)²/(2Σ1/T_j), because that sum is the largest squared start which unit weight on these curves can give. For the waiting answer this is 7 % of its pay, for the strike 27 %. It sounds like a filter against strikes. It is not:

> *The change it makes to an answer has the transform (1 − B(s))·(−ĝ(0))/(2Σ1/T_j), with B(s) = Π(1 − T_js)/(1 + T_js). At s = 0, B = 1 and the change is zero.* ∎

**The false height stays whole.** Only its first tenths of a second move. So (c) would erase the witness and clean nothing. *Refused.*

### 3.6 What she looks like, and which proofs are touched

- **With him.** He smiles. For some tenths of a second her face shows nothing, while two pushes in her already cancel. *Something is on its way in her before it shows.* If he stops at once, it still comes, small and late. While he simply sits there with a pleasant face, all this has long run out and only the height counts.
- **In her life the wait may count twice.** The learned wait lies between two faces. Her camera and her drawing add their own.
- **Falling back** (FU5, FZ2) concerns strengths. O does not reach them, and for P (12 and 70 s) a third of a second is under 3 %. Untouched.
- **The shared smile that stays** depends on heights. In the example its circle comes out between 0.86 and 1.15 times the true one, so *answers just below the bar can be learned as just above it.* A new, small reason for care near one.
- **Fading of amounts** with both looks given is λ, whatever the signs of O.

---

## 4. Training data and objective

**Unchanged.** Seamless Interaction in 100 ms windows, both people in view, one by lot in her seat, with all the brief's rules. CCFB2's equation in CCFD2's chained form, nothing else rewarded:

$$
\mathcal L=\mathbb E\Big[-\sum_{r,j}\ln p\big(y^r_j\,\big|\,y^r_{<j},\,y^{\bar r}_{<j},\,\eta_E\big)\Big]
$$

- **Why training leads to the wait:** Claim 2 and the 76 against 50 %. It needs signs that are free at birth. "Unequal and not at zero" already allows that. O's lifetimes should start with *both signs* inside an ear, or be free to cross zero.
- **Who bids first?** Talk. How a listener's nod follows a phrase will set several profiles.
- **Beyond a portrait and a slow graded state:** that nothing follows his look at first and something does half a second later. Neither can say that.
- **A real absence, in one sentence:** all pushes are silent then, and nothing here teaches how fast what is on its way runs out.
- **Removal (Principle 5).** *No negative entries in O and Q:* her face follows his more slowly and further, and her smiles after his are most frequent at once rather than after some tenths of a second.

| What no training result could show, because this forbids it | Kind |
|---|---|
| a wait of more than about half a second for a faint answer | form: seven fixed lifetimes. For things, T·ln(K/q) reaches further |
| that she waits longer when she is less open | form: A multiplies the whole profile |
| that one ear waits differently for two looks | form, for shortness: 10 × (8 + 4) |
| that an early start was no answer | limit of the recordings, for words in turn |

## 5. How it differs

- **From the carried operation:** not at all in the lines.
- **Attention** over past looks holds any wait exactly, since it can look at what was three windows ago. That is a real advantage over us. It pays by keeping the looks, and books strikes and words just as we do.
- **State-space models** make waits as we do, out of fading parts with mixed signs. Ordinary there.
- **Memory networks** add nothing for tenths of a second.
- **Outside.** Fitting delays with fixed decays (Laguerre and Kautz functions) is textbook system identification, and matching at mirrored points is its known property. My search found neighbours ([delays in Laguerre form](https://arxiv.org/pdf/2306.11805)) and not the statement itself. *Possibly new, small:* the sign at 0.2 s as a mark between answering and being struck, and β as the ears' clock.

## 6. Verdict

**Leave the lines. Strike one limit. Take nothing in.**

| In our list now | Instead |
|---|---|
| *Form: every answer begins at once. People take a third of a second or more.* | *A push begins at once, an answer need not: two lifetimes of opposite sign, or an ear that hears "just begun", can wait. Up to about half a second this is learned well. Longer waits come out as slow and too large.* |
| *(the witness of FZ1's Claim 3 "never from O")* | *O's entry at 0.2 s, beside that at 0.6 s, hints at it: clearly negative for answers that wait, about zero for what struck both together. Words in turn look like answers.* |
| *(new)* | *Whoever moves first is taken for the leader, also if they only foresaw it from the words.* |

**In plain words.** *When he smiles, nothing should happen on her face for a moment, and then a smile may come. We feared our lines could not say that. They can: something in her starts and something else holds it back, and the holding wears off sooner. What the lines cannot know is why one of two people was first. If she got the joke before he did, the recordings will say that he followed her.*

**Open**
1. Whether faces in talk wait like the example. If waits scatter widely from time to time, the average start is softer and the match gets better.
2. The match under real grain and with both people answering. Claim 2 is then only first order.
3. Whether training finds the small negative entry when talk, smiles and nods share one ear.
4. "Just begun" after 𝒢 has mixed several beginnings (GA1's question).

## Sources and what was read

**In full:** the common instructions, the GA brief, problem-core-operation.md, Report 177, FZ1, FZ3, FU1, FU4, FO6, FV3. **Nearly in full:** CCFZ1 and CCFZ3 (without their last pages), brief.md (as it stands). **In part:** Report 176, CCFZ2 and the critiques CCFU1 and CCFV1 (single lines by word search). **Not read:** CCFB2, CCFD2, FR5, FQ5, FU2, the other files of this round.

**On the web:** two searches, seen only as search summaries, no paper opened. They confirm that facial reactions to faces are measured in steps of 100 ms and come within hundreds of milliseconds ([a paper on mimicry](https://pmc.ncbi.nlm.nih.gov/articles/PMC5204153)). **They did not confirm the usual 300 to 400 ms;** I take that figure over from FZ1 and FV3. **From memory:** partial fractions, Parseval, Laguerre and Kautz functions, the formula for the largest start.

**Exact under their stated conditions:** Claims 1 to 4, the cost and the zero in §3.5(c), the 0.27 s. **By hand to two or three digits:** all tables of §3.2 and §3.4, from three lifetimes; the four-lifetime solution was done for the waiting answer only. In (c), the 27 % takes the strike's start from its true curve. **Rough:** the 9 nat. **Assumed:** 0.35, 0.6 and 0.51 s, all heights, K, q and L. **Taken over unchecked:** the counts, FU1's H, FV3's 2,800.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
