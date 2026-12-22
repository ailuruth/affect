# FN3: what one guess forgets, and what it learns faster

Designer FN3, round FN, 2026-12-22. Starts from CCFM1 §4b, CCFM3 §4b and FM1 §3.1. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence. "Rough" means to leading order.

**In short**
1. **P cannot stay in doubt.** With one mean for all arrangements, "either his face or his mood" decides itself, although nothing he shows speaks for either side.
2. **M's many means are not needed.** Between turns they all lie on one plane. One mean and a short table of *ties* (one vector for each part) say exactly the same. That is about 2,060 running numbers per person, against 1,000, 17,000 and 185,000 for P, M and J.
3. **All three forget the same important thing.** While she is undecided, the event that would settle the question is his turn. P, M, J and the ties all blur it. J even leans the wrong way half of the time.
4. **The same ties learn how easily he is moved from a whole turn.** This is FL6's refused seventh assignment, but small.
5. **P and M have no gap between life and score. J has one.** It goes if her amounts are not drawn.

**My recommendation: P with ties.** The scored forecast hardly notices the difference. So this is a choice for an honest guess, not a finding.

---

## 1. The operation

$$
\textbf{(1)}\quad \Lambda^r_g[s,\hat p s]=e^{\,\ell_{p s_p}}\sum_{\bar s}c^{\bar r}(\bar s)\;e^{\,L_{p s_p}\cdot\left(g\,\odot\, n_s\odot\,\nu_{\bar s}\odot\,[\,Q^{\top}\xi^{\bar r},\,1\,]\right)}
$$

$$
\textbf{(2)}\quad (c,z,B,S)^r\leftarrow\mathcal G\Big[\frac1{p^r}\;\big(c^r e^{\Delta t\,\sigma\Lambda^r_g}\ast\mathcal N_\lambda^{\sigma}\big)\;D^r_s(y^r\,|\,u)^{\,a^r}\Big],\qquad u\,|\,s\;\sim\;\mathcal N\big(z^r+B^r s,\;S^r\big)
$$

$$
\textbf{(3)}\quad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ},\qquad y^\circ\sim p^\circ(\,\cdot\,|\,s^\circ)
$$

**In words**
- **u** holds a person's amounts: 16 directions of the face at several lifetimes, loudness, restlessness and g. **s** says which of nine parts are on, written as nine zeros and ones.
- **B s** is what is new. Column p of B says: *if part p is on, by how much must I think differently of everything else about him?* For a mood that lowers the brow, the column says "if he is in it, his ordinary brow is higher than I thought". I call these columns **ties**.
- **Line (1)** is P's.
- **Line (2).** Let the guess drift. A turn is likelier for people with a larger g. Let the amounts fade (𝒩_λ), weigh by the look, and divide by the forecast p. 𝒢 then keeps four things: the shares c, the mean, the ties and one spread. It keeps the mean of u, the mean of u together with each part, and the mean of u with itself. That is the closest guess of this form in the usual sense (Kullback and Leibler).
- **Line (3).** Her place turns. Her look is drawn from the forecast at that place. Her amounts are not drawn.
- **D_s(y | u)** is, as in P, one kind of small move around C·(sum of the amounts) + P(l ⊙ a_s).

**Marks.** *Heard:* a = 1. *Lost while together:* a = 0 and ξ = 0. The guess drifts, S grows, the ties loosen (§3.2). *Absent:* the same. What she does is not heard by her table, and σ is untrained (`own.time`). *In one sentence:* how long an "either-or" about him lasts through a real absence is left to σ and the learned speeds, and nothing teaches it.

**Count.** Three equations. **Six assignments** by CCFM2's rule: Λ, c, p, the amounts (z with B and S), her place, her look. Seven if the ties count apart. Recordings use the first four. Nothing is added between meetings but the clock.

---

## 2. What is learned

**Nothing beyond P: about 2,210 numbers.** Ties are part of the guess, like S. They start at zero for a stranger. In the seat, *today*, *this person*, loudness, restlessness and g stand still, so their ties are zero there.

| | P | **P with ties** | M | J |
|---|---|---|---|---|
| Shares | 512 | 512 | 512 | 128 |
| Means | 119 | 119 + 9 · 119 = 1,190 | 15,360 | 128 sets |
| Spreads | about 360 | about 360 | 1,080 | 16 tables |
| **Running, per person** | about 1,000 | **about 2,060** | about 17,000 | about 185,000 |

*(The sizes of the four forms differ. Ties for M's own sizes would be 6 · 240 = 1,440 numbers in place of 15,360.)*

In: the looks of both. Out: the forecast of the next look, and in life her place and her look.

---

## 3. What can be shown by hand

*One example throughout.* One part with speeds α (on) and β (off) and share p for "on". It shifts the look by δ scatter widths. One amount, his face, is known from N looks. Time is counted in *independent* looks. At a carry-over of 0.8 one of them is about nine windows. A stay of two minutes is then some 133 looks, and α = β = ε₀ = 0.0075.

### 3.1 Between turns, the ties are exact

**Claim 1.** *While no part turns, let every arrangement start with the same mean and spread. Then for ever*

> **m_s = m_ref − H P a_s,**

*with one table H for all arrangements.*
*Proof.* The spread does not depend on s, since s only shifts the centre of a look. So the gain K is common, and m_s ← λm_s + K(y − P a_s − Cλm_s). This is linear in a_s with the same factors for every s. Hence H ← (1 − KC)λH + K. ∎

So M carries 64 means that are really one mean and one small table. If parts do not muffle each other, P a_s is a sum over parts, and the columns of B say it exactly. With strong muffling (m far below one) the ties are the best sum and not exact. The same holds for loudness, because l multiplies a_s. There one common spread is also an approximation. M shares this fault, and J does not.

M's 0.33 therefore costs 1,071 more numbers than P, not 16,000.

### 3.2 How long does "either his face or his mood" live?

He looks lower by δ. Either a mood came, or his face is lower than she thought. Suppose both explain the looks equally well by now. **Honestly, the odds then stay where they are,** apart from α − β per look, until something new happens.

**P decides alone.** With one mean, "mood" and "no mood" foretell looks that differ by δ. Both cannot be right about the same looks. Let x be how far the mean stands above the balance point, and e the log odds for the mood. Then, for small x and e,

> x ← x + K(δe/4 − x),  e ← e + δx.

Whoever leads slightly pulls the mean to their side, and the mean then speaks for them. The lead grows by the factor e^μ per look, with

> **μ = (√(K² + Kδ²) − K)/2.** ∎

*Example,* N = 25, a further 100 looks (a minute and a half), the pull of the speeds taken off: a lead grows about **a hundredfold** at δ = 1 and **fivefold** at δ = 0.5 (rough). Also, single looks jostle the odds by about δ each, so there is always a lead. This breaks the rule that a best guess never grows surer by itself. FL6's 4.8δ² is the same fault seen at its start.

**With ties, or with M.** A turn mixes the two accounts. In each look the share

> ε_on = α(1 − p)/p  of the account "on", and  ε_off = βp/(1 − p)  of the account "off"

is new and comes from the other side. ∎ Without looks, the tie (the mean of u with s) shrinks by exactly 1 − α − β per step, whatever p is. ∎ So **when he is out of sight, an either-or lives about 1/(α + β).** At equal speeds that is half an ordinary stay.

*While he is seen it lives longer.* CCFM1 §4b left this out: the looks pull the two accounts apart again. The gap settles at

> **d = δ·K/(K + ε_on + ε_off).** ∎ *(Each account's error is what mixing did to it, divided by K. The two errors differ by δ − d.)*

Mixing also widens the common spread by [α(1 − p) + βp]d² per look, so K cannot fall below about d√ε̄, with ε̄ = α(1 − p) + βp. Put this in. The false evidence then is (ε_off² − ε_on²)/2ε̄ per look, and the pull of the speeds, beyond the honest α − β, is ε_on − ε_off. **At even odds these two cancel to first order, for any α and β.** ∎ For equal speeds the odds e then move only by

> 2ε₀ sinh e·(cosh e − 1) ≈ **ε₀e³** per look.

| The doubt stands at | leaves its place in about (*example*, rough) |
|---|---|
| even | not by itself |
| 1.6 : 1 | 270 looks, four minutes |
| 3 : 1 | 50 to 60 looks, under a minute |
| 4 : 1 or more | half a minute, towards the likelier side |

So ties hold an *even* doubt well and a *lopsided* one badly. The reason can be said in words: **the likelier account overwrites the less likely one.** This works only if 𝒢 adds the mixing to the spread. M's sentence that the spread "never depends on the look" is true only between turns.

**J is not better here.** Its unlikelier account gets the wider spread, and a spread that is wider than needed costs K/4 per look. The odds then drift by δ(√ε_off − √ε_on)/4 − (ε_off − ε_on)/2 per look, again towards the likelier side. In the example that is about 0.014·e near even (M: almost nothing) and 0.011 at 4 : 1 (M: 0.032). So M is steadier near even and J steadier when the doubt is lopsided. Neither holds a doubt far beyond an ordinary stay or two unless it is close to even.

### 3.3 The turn that would settle it

He was low for an hour, and she was never sure whether that is his face. Now his look rises by δ. **A person would say: "Ah, it was a mood."** A face does not jump.

The honest guess does say this. A third history, *on until just now*, foretells the new look at once. It starts at pβ and gains δ²/2 per look. It wins after about 2 ln(1/β)/δ² looks: ten at δ = 1, three at δ = 2.

**No form here can say it.** This history lands in the account "off". There it is mixed with "never was on", in the ratio β to one, and disappears in one mean. Both accounts now miss by δ, both slowly raise the face, and **the odds stay where they were.** ∎ In the end she holds, at the old odds, "no mood, face as I first knew it" or "still in the mood, and his face is higher by δ". The second is wrong, and only the ordinary speeds wear it down.

*When is it caught?* Lines (2) of M and J, and mine, weigh the look first and merge afterwards. So one look of hindsight is included. The new history is caught if **a single look gives δ²/2 > ln(1/ε).** *Example:* δ > 3.1 widths. A smile that takes a second to form does not reach this.

*What J does.* The unlikelier account has the wider spread and so follows the jump faster. It gains δ²/4 · (1/K_on − 1/K_off).

| Before the jump | Truth after it | J says (*example*, δ = 1) |
|---|---|---|
| mood 4 : 1 | mood over | mood over, about 18 : 1. **Right** |
| mood 1 : 4 | mood over | mood *on*, about 18 : 1. **Wrong** |

After any jump, J believes what it believed less. ∎ **A spread remembers that something may have happened, but not which way.** So 185,000 numbers do not buy this honesty.

**How much does this matter?** *In her:* nothing about who she is, since those numbers stand still. *About him:* only while she is undecided, which means first evenings and faint moods. Once she knows his face well, the odds are plain. The account "off" is then filled from "on" at every turn, and his turns are heard correctly. ∎ *(ε_off is large when p is near one.)*

**Will training mend it?** Hardly. By tool 1 of CCFM2, following a jump with an amount costs as much as a place at δ²/q ≈ 100. My example stands at 133. Exactly where the guess is wrong, the forecast is about equally good.

### 3.4 What it would take

*A turn keeps its own account for a while.* One extra mark says which part turned last, if that was lately. The account "just went off" then has its own tie, namely that of "on", and nothing blurs it. It must be kept longer than the look needs to speak: δ²/2 per look must exceed the rate ϕ at which marks fade.

*Example.* δ = 2 and ϕ = 0.1: settled in about three looks, as in the honest guess. δ = 1: marks of ten looks only bring it to about even, and marks of fifty settle it in about a dozen. ∎ (Rough.)

*Price.* No new line or assignment, since a mark is one more thing a place can be. Ten times the shares (5,120) and three ties per part, together about **8,800** running numbers. One learned rate, and nine learned chances that a part may claim the mark. Without those chances every blink-like part would wipe it.

*Doubt.* These ten numbers are paid only by undecided turns, which are few. I therefore keep this **in reserve.** It is still twenty times cheaper than J, and it repairs the thing J was expected to repair.

### 3.5 What a turn tells about how easily he is moved

Let his g have doubt V, and let the look now push a part with weight v, so that its speed is e^{ℓ + vg}.

**Claim 2** (CCFM3's shift). *A turn multiplies the guess by e^{vg}, and so moves its mean by Vv. Not turning moves it by −Vv times the turns that were expected.* ∎

In line (2) this enters the tie by itself. In one window the mean of g together with the part grows by (1 − p)·q·Vv, where q is the chance of the turn. When looks later raise the share from p to p⁺,

> **the mean of g moves by b·(p⁺ − p),** with b the tie. ∎ *(The mean is z + Σ_s c(s)Bs.)*

She waits until she knows *whether* he turned, and then learns *what it says about him*. This is the derivative that FL6 refused to carry at 14 · 512 numbers. Here it takes 14 · 9 = 126.

**How much is kept?** The account "on" also holds share from turns that came before the push. If the push lasts k windows and raises an ordinary speed by the factor G, and the looks need w = 2/d² windows to tell, what is kept is about

> **Gk/(Gk + w).** ∎ (Rough.)

**How much does P keep?** P's step sees each window alone. Summed over a push of k windows, its share of the honest information is

> **q(e^{d²} − 1)·(k + 1)²/4,** while this is small. ∎ *(Expected pull per unit of g: q²v²(e^{d²} − 1)·k(k + 1)/2. Its variance: kq²v²(e^{d²} − 1). Honest information: kqv². Square the first, divide by the other two.)*

FL6 wrote (1 + k)². The quarter is there because a turn comes on average in the middle of the push.

| *Example:* q = 0.005, k = 8, G = 5 | P | ties, M or J |
|---|---|---|
| shows by d = 1 per window | about 17 % | about 95 % |
| d = 0.3 | about 1 % | about 64 % |

So the gain is about sixfold for plain turns and much larger for faint ones. *M as CCFM1 wrote it does not have this,* since g stands outside its guess and takes FL6's step.

**What does it mix up?** (1) All channels that pushed at that moment share the credit, by V times v. One turn cannot tell them apart. (2) "He is quicker in general" and "this look moves him" part only over many looks. (3) Something unseen that struck both is still booked as g. (4) For a stranger, averaging e^{vg} gives e^{vm + ½v²V}, so he is expected to be livelier than average.

After the turn is plain, merging does no harm here. The account he then stands in is nearly the whole guess, and it carries the lesson along.

### 3.6 Is the law she lives by the law that was scored?

**Claim 3.** *Yes, for P, for M and for the ties, whatever 𝒢 throws away. It needs three things: her speeds read only her place and what was shown, her look is drawn from p∘(· | s∘), and her table starts as her place does.*
*Proof.* z∘, B∘ and S∘ are computed from what was shown. So z∘ + B∘s∘ is a function of what was shown and of her place. Suppose that, given what was shown, her place has the chances c∘. It moves by Λ∘ and then has the chances c∘e^{ΔtσΛ∘}. Her look comes from p∘(· | s∘), and line (2) weighs each place by that same number. So the chances are again c∘, and the look has the law p∘. 𝒢 leaves the shares untouched. ∎

This also holds while he simply sits there.

**J fails the second condition.** It draws her amounts from K and never merges them, but it scores the merged guess. Its speeds also read her hidden amounts, which the shares know only on average. *Repair:* do not draw them. Then Claim 3 holds for J too. What is lost is an amount of her own that has not shown yet. That is FN5's question.

**The other side of this.** No gap means that she shares the fault of §3.3. If her table is undecided about herself, her two accounts foretell nearly the same look, by d ≈ δ. When such a mood of hers ends, **her face hardly moves,** although her place has turned. In the seat this can happen only through lifetimes shorter than *today*. In P, where the longest is ten seconds, it is slight. On a full ladder (M, J) it is real. This speaks for P's gap.

---

## 4. The cheapest that is honest enough

| | P | **ties** | M | J |
|---|---|---|---|---|
| Holds an even either-or while he is seen | no | yes | yes | about one stay |
| Holds a lopsided one | no | under a minute | under a minute | somewhat longer |
| When he is lost | no tie to lose | 1/(α + β) | the same | the same |
| A mood beats his face (FL6's race) from | 0.54 | 0.33 | 0.33 | 0.33 |
| Hears the turn that settles it | no | no; yes with marks | no | leans to the unlikelier side |
| Learns g from a whole turn | no | yes | no, as written | yes |
| Life is what was scored | yes | yes | yes | no, repairable |
| Loudness: spread for each place | no | no | no | yes |
| Learned / running numbers | 2,210 / 1,000 | **2,210 / 2,060** | 2,890 / 17,000 | 2,720 / 185,000 |

P is too forgetful: it breaks a standing rule. M is right but says one thing 64 times. J pays for spreads per place, which help loudness and little else.

---

## 5. Training data and objective

Single Seamless Interaction recordings, both people in full view, 100 ms windows, one of the two by lot in her seat, as in the brief. The objective is CCFB2's equation in CCFD2's chained form, with nothing rewarded:

$$
\mathcal L=\mathbb E\Big[-\sum_{r,j}\ln p\big(y^r_j\,\big|\,y^r_{<j},\,y^{\bar r}_{<j},\,\eta_E\big)\Big]
$$

**Why would training lead there?** The ties need no training. They follow from C, P and the speeds, whatever those become. So no part of the queue changes: spreads and C first, then small moves, then halves that show, then L, then n and ν.

**What pays for them.** Little, and I say so. In an either-or both sides foretell the same looks. The score gains only (a) where P's false certainty meets a surprise, and (b) in the *other* person, whose g is learned faster within a recording. The seated person's g is given.

**Beyond a portrait and a slow graded state** the operation is paid for the same thing as before: the same look does something else a minute later. **Would FM5 say it as well?** Its forecast, yes. Our reason for the form is that shares and ties *mean* something: she is this sure, and if it was the mood, then his face is higher.

**What would training rather do?** It could use c's sureness, false or not, to sharpen forecasts. That is why the rule must sit in the form.

**Removal (Principle 5).** *Set B to zero:* she makes up her mind about a new person within a minute or two without a reason, and the same evening with small differences ends in different opinions of him. She also takes far longer to learn how easily he is moved.

### What could no training result show, because this forbids it?

| Forbidden | Kind |
|---|---|
| that what she thinks of his face depends on two parts *together* | size; one tie per pair would free it |
| two peaks within one arrangement, hence §3.3 | **form,** from 𝒢; marks free it in part |
| that she is surer of his face in one arrangement than in another | form; J frees it |
| that *how sure she is* is itself right | no score on looks shows it |
| two men taken for the same move her the same; no turning together for one unseen reason | as at present |

*State or law?* The ties belong to the state about him. They fade at α + β, or are held up by his looks. Forgetting for the whole of line (2) is **not** shown. *Two symbols for one thing?* z and B s could trade a constant. "Off is zero" fixes it: z is what she thinks when nothing is held.

---

## 6. How it differs

- **Attention** compares a question with stored moments. Nothing is stored here. A tie is a stored *if*, not a stored moment.
- **State-space models** carry amounts and at best one spread. They cannot say "either-or". A gated one can imitate the forecast.
- **Memory networks** would keep the evening and read it again. That would solve §3.3, at the price of keeping it.
- **Nearest earlier design:** P. P is this operation with B = 0.

**Close relatives, plainly. The kinds of filter are old.** P's single bell is the first-order generalised pseudo-Bayesian filter. J is the second-order one, or the interacting multiple model filter of Blom and Bar-Shalom, depending on whether one merges after or before the look. M is the same with one common spread. The literature reports that the interacting filter comes close to the second-order one at about the first one's price. Its judges are position errors, not sureness, and §3.3 concerns the second. Bells with one spread and means that add over parts are known from mixed graphical models (from memory, Lauritzen). Marks are close to filters that use the *time since the last switch* (Svensson and Svensson 2010, where a switch cannot follow at once on another).

*Possibly new, each small:* that M's means between turns are one mean and one table; the rate μ at which a single bell decides alone; the cancelling at even odds; and that a jump leaves the odds unchanged under one mean per place, while a spread per place favours the unlikelier side. I found none of them in three searches, which is weak evidence.

---

## 7. Verdict

**Take the ties into the rival.** They cost no learned number, no equation and about a thousand running numbers. They give M's either-or and J's lesson from a turn. **M and J as such are then not needed,** except J's spread per place if FN6 finds that loudness requires it. **Marks stay in reserve.**

**This does not show that the rival should replace the present operation.** In the present form the numbers about him stand beside the table, as in P, so it has the fault of §3.2 as well. Ties could be added there too, and the comparison should then be repeated.

**Main doubt.** The most telling moment of a first evening, when his mood lifts and one understands that it *was* a mood, is lost in every affordable form, and the score will not complain. I can repair it by marks, but not say that training would use them.

**Open**
1. §3.2's table assumes that the spread has settled, which takes 10 to 20 looks. With fewer looks the false deciding is faster.
2. The cancelling is shown for one part and one amount. For nine parts in the same direction I have not worked it out.
3. Whether spreads kept separately for each direction spoil the ties. Mixing also links directions.
4. How much is lost where parts strongly muffle each other.

## Sources and what was read

**In full:** the common instructions, the FN brief, Report 164, the three critiques of round FM, FM1, FM5, FL6. **In part:** brief.md (Goal, Principles and part of the foundations section), problem-core-operation.md, FG3 (§3.1 and nearby lines), CCFL2 §2.0, CCFB2 §1.3, CCFD2 §2.0, the first part of research/seamless-interaction.md. **Not read:** FM2, FM3, FM4, FM6, the other files of this round, and earlier rounds. A word search shows that collapsing filters were discussed in rounds CC to EJ. I did not open those files.

**On the web, search extracts only; no paper was opened:** [lecture notes on multiple-model filters](https://webee.technion.ac.il/people/shimkin/Estimation09/ch9_multimodel.pdf); [Blom and Bar-Shalom, record](https://repository.tudelft.nl/record/uuid:f08e0b04-6d46-44f7-b71a-7201479a9252); [Murphy on switching Kalman filters](https://www.cs.ubc.ca/~murphyk/Papers/skf.pdf), whose extract supports matching mean and spread; [Svensson and Svensson 2010](https://research.chalmers.se/en/publication/105580).

**Taken over unchecked:** the running and learned numbers of P, M and J, FL6's 4.8δ² and 0.54, CCFM1's 0.33, CCFM2's border at 100.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
