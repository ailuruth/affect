# FN5: the opponent, amounts only

Designer FN5, round FN, 2026-12-22. Starts from CCFM3's idea 6, FM5 and FM1 §3.6. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The result in short.** It can be written: three equations, six assignments, no places. She has amounts of her own that have not shown yet, two held amounts can act together, her guess stays honest when he is lost, and she lives by exactly the law that was scored. The step that makes this possible is to approximate *the law* and not *the guess*.

One thing cannot be had along with the rest: **two things that both have not shown yet cannot act together as a reason.** They act together as chance of the right size. Places can do this. No recording pays for it.

So for how someone is, for moods that show, and for a state of her own, places are unnecessary. They remain necessary for a silent "both", for being in one thing *and not* another, and, as a quick table only, for the order of small moves.

## 1. The operation

∘ is she, • is he, r is either, r̄ the one opposite. **u** holds a person's amounts, each with a direction and a lifetime. **c** is the guess about u, a bell with mean **m** and spread **P**.

$$
\textbf{(1)}\quad K^r(\cdot\,|\,u)=\mathcal G_{c^r}\Big[\mathcal N\big(\lambda\odot u+O\,(f^r\odot(1+\varrho\,u)\odot(1+\tilde\varrho\,u)),\ Q\big)\Big],\qquad f^r=\tanh(\theta\,\kappa\,m^{\bar r}+k)
$$

$$
\textbf{(2)}\quad c^r\leftarrow\frac{1}{p^r}\;\mathcal N(y^r;\,Cu,\,R)^{\,a^r}\int (K^r)^{\sigma}\,c^r
$$

$$
\textbf{(3)}\quad u^\circ\sim(K^\circ)^{\sigma}(\cdot\,|\,u^\circ),\qquad y^\circ\sim\mathcal N(Cu^\circ,R)
$$

**Line (1): what do the amounts do next?** Each fades at the pace of its lifetime (λ). Fourteen ears f hear what the other is taken to hold (κm), or a constant (k). What an ear hears is multiplied by *two* gates, each reading what this person holds, and lands through O on amounts of any lifetime.

**𝒢_c, the only new piece.** It replaces a law by the straight, bell-shaped law that has the same means, spreads and ties between now and next, for somebody described by c. For our product it is short. Write g = 1 + ϱm and g̃ = 1 + ϱ̃m for the gates as they have shown themselves, and v = u − m for what has not shown. Then

> (1 + ϱu)(1 + ϱ̃u) becomes **g g̃ + ϱPϱ̃ᵀ + g̃·ϱv + g·ϱ̃v + chance,** where the chance has the spread of the missing term (ϱv)(ϱ̃v), namely (ϱPϱᵀ)(ϱ̃Pϱ̃ᵀ) + (ϱPϱ̃ᵀ)². ∎

*(For a bell the best straight slope is the mean slope, and all odd moments of v vanish.)* Read it aloud: **what has shown acts by the full product. What has not shown acts in proportion to what has.**

**Two layers.** The gates read only *first* amounts. Ears with both gates land only on *second* amounts, which show and last but gate nothing. Ears that land on first amounts have ϱ̃ = 0. Without this the products would feed on themselves and could run away.

**Line (2): what is there?** The guess follows line (1), is weighed by the look and divided by **p**, the forecast of that look. Since the law is straight and bell-shaped once the earlier looks are given, this is exact.

**Line (3): she lives** by the same K, from her own amounts, known to her alone.

**Marks.** *Heard:* a = 1, θ = 1, σ = 1. *Lost while together:* his a = 0; his brief amounts fade in her guess, lasting ones go on reaching her. *Absent:* a = θ = 0 for both, and σ is untrained (`own.time`), as is the lifetime of the rung *today*.

**Count.** Three equations, **six assignments:** f, K, c (with m and P), p, her amounts, her look. Recordings use the first four. Nothing is added between meetings. 𝒢 is a named primitive (statistical linearization).

## 2. What is learned

*Example sizes:* 30 first directions at nine lifetimes (seven from 0.2 s to 200 s, *today*, *this person*); 6 second directions at the seven short ones; 312 amounts; 8 ears for the first layer, 6 for the second. Each reading or landing of an ear is one weighting over directions and one over lifetimes. The two top rungs are not pushed.

| | |
|---|---|
| C, from directions to the face, the same at all lifetimes (30 × 36) | 1,080 |
| scatter of a look | 30 |
| a spread for each amount | 312 |
| κ (14 × 45) and k | 644 |
| ϱ (14 × 39) and ϱ̃ (6 × 39) | 780 |
| O (8 × 37 and 6 × 13) | 374 |
| the ordinary face | 30 |
| **all** | **3,250** (present: about 2,560) |

**Running state per person:** 312 means and 48,828 spreads. That is far more than the present 512 shares, and is the price of one honest guess over everything. **In** go the two faces, **out** comes a forecast of the next look. Thirty directions, not FM1's sixteen, answer CCFM1's objection that fourteen directions of the face would lose their last look.

## 3. What can be shown by hand

### 3.1 No gap, and still a state of her own

**Claim 1.** *Given everything shown so far, her own amounts have exactly the law c∘, and her next look has exactly the law p∘ that training scored.*
*Proof.* Let it hold now. f∘ and 𝒢_{c∘} are computed from m^• and c∘, hence from things shown. So K∘ is a known straight law with bell-shaped scatter, u∘ goes to exactly the bell that line (2) computes, and her look is straight in u∘. Weighing by it gives line (2) again. It holds at the start if she is drawn from her starting guess. ∎

FM1 collapses the *guess*, and she lives by the uncollapsed law; that was CCFM2's gap. CCFM2 closed it by giving up her private amounts. Here the collapse sits in the law, the same for recording and living, and both are kept.

**How much of her has not shown?** Take one amount that fades with lifetime τ and whose ordinary spread shows by δ widths. With FL6's discount of nine for looks that resemble each other, the share g of its spread that stays private settles where

> 2(1 − g)/τ = δ²g²/9. ∎

*Example:* τ = 60 s, that is 600 windows. To compare with FM5's place, let d be the distance between off and on, so δ = d/2; a place that turns every two minutes on average has the same τ.

| shows by d | amount: private share | place (FM5) |
|---|---|---|
| 0.25 | 73 % | 66 to 73 % |
| 0.5 | 49 % | 32 to 49 % |
| 1 | 29 % | 11 to 29 % |

It is the upper end of FM5's bracket each time, and must be: that end is what a straight guess attains for the same fading. ∎ **So an amount keeps at least as much to itself as a place.** The words of a second reader and her next look then go together beyond what has shown, as CCFM1 wanted, through the same private spread. *All arguments for a state of her own are arguments for line (3), and none is an argument for places.*

### 3.2 "Both" can be said

FM1's law was straight in what is held, so effect(A and B) − A − B + neither = 0. Here the shown parts give (ϱm)(ϱ̃m) in full. "His smile reaches her only if she is rested and sure of him" can be said, for him and for her, as far as rest and sureness have shown.

If one factor is *known without spread*, nothing is lost at all. In her seat *today* and *this person* are such. So **"her nature and her present mood together" is a full reason, however silent the mood.** ∎

Two losses of FM1 are repaired on the way:
- *Loudness.* A constant ear with one gate on a lasting amount ("shows much") and one on a mood lands on a quick second amount that shows. That is loudness times mood. It is limited to six ears, and comes a window late.
- *What lasts because of what is held.* In FM1 a look's effect on a slow rung could depend on what is held only by the fraction 1 − λ. That bound protects first amounts from themselves. Second amounts gate nothing and need no such bound. "This smile stays with her for minutes because she was low" can now be said.

The other's side is freer still. κm is a known number, so f may bend it as it likes. "Only when she takes him to hold both" is a threshold k.

### 3.3 When he is lost

FM5's graded state could go from 0.1 to 0.96 by itself. Compare here the guess without looks with the average of all guesses that looks might have led to, with what the ears hear given.

**Claim 2.** *First amounts: the two agree entirely, for as long as he is lost. Second amounts: the means agree for as long as he is lost.*
*Proof.* First amounts move by a straight law with given coefficients, whatever was seen; averaging over looks gives back their course. For the second, the mean push is the average of (1 + ϱu)(1 + ϱ̃u) over the guess. Averaged over looks this is its average over the course of the first amounts, which is the same in both cases. The term ϱPϱ̃ᵀ is what makes it so: spread that a look would have turned into mean is already counted. ∎

*What is not right:* the **spread** of second amounts. The missing term (ϱv)(ϱ̃v) really lasts as long as the two amounts do, but 𝒢 makes it fresh chance in every window, and fresh chance averages out. So she is a little too sure of what the two together have done. *Example:* two independent gates, each of spread P around one. The push has variance 2P + P², and after many windows only 2P is still counted. At most the share

> **P/(2 + P)** ∎

is missing: 11 % at P = 0.25, 33 % at P = 1. In widths that is 6 % and 18 % too narrow. It is bounded and never moves her best guess. The table has no such error, so it stays slightly better here.

*Whose law changes when the model looks away?* Hers, since m^• stands inside a tanh: unseen, he moves her differently than he would have on average. That is a fact about being unseen, and it holds of the present ν too.

### 3.4 Everything fades, and her nature is guarded

**Claim 3.** *Let every row a of |O||ϱ| in the first layer sum to at most (1 − ε)(1 − λ_a). Two courses of the same person under the same readings and scatter approach each other.*
*Proof.* First layer: FM1's Claim 2. Second layer: the difference obeys e ← λ ⊙ e + (a slope set by the readings) · e_first. With bounded readings the last term dies out, and then e does. ∎

The two top rungs stand still within a meeting, are not pushed, and have no spread in her seat. So he does not rewrite the law by which she is moved, and she does not find out by accident who she is (FM5 §3.7).

## 4. Exactly where it fails

### 4.1 Two silent things together

The term (ϱv)(ϱ̃v) is chance here. If nothing has shown yet, the share P/(2 + P) of what two held things do to her has no reason in her. *She was low and she was unsure of him, neither had shown, he smiled, and just these two together kept it from reaching her:* the table says that sentence. This operation says "it did not quite reach her" with the right frequency.

**Can it be repaired?** She could live by the law inside 𝒢 with the true product. Then both are reasons again, but her law is no longer the scored one, and the gap is just this term. Three wishes stand against each other:

> *(i) two silent amounts act together; (ii) what this does can be seen; (iii) a guess of fixed size is exact.*

Any two can be had. Without (iii): the true product. Without (i): this file. Without (ii): if a product of plain amounts never shows, exact guesses of fixed size exist (Marcus and Willsky's class). But then training could never find it.

That all three together are impossible I have *not* proved. What I can show is what goes wrong. Let A and B be bells of spread one around zero, and let only their product show, y = AB + noise of variance r. Along A = B = t the log chance is −t² − (y − t²)²/2r. Its slope vanishes at t = 0 and at t² = y − r. So **for y > r the honest guess has two peaks:** both high, or both low. ∎ Two peaks are a yes-or-no. *An honest guess about a visible "both" makes a place by itself.*

In fairness: this bites only where gates change sign. For gates around one the other peak lies at −1, where the prior weighs it down by about e^{−4/P}: 2 % at P = 1, nothing at P = 0.25. For gates that stay mostly open the bell is a good guess.

**What does the score say?** Nothing. The silent part is a difference between reason and chance *inside* her, and by FM5 §3.3 nobody who watches can tell. What the score does pay is the shown part. If a share r of each gate's spread has shown, the pair term earns rP/(2 + rP) of what the gates earn. ∎

### 4.2 In this and not in that

A bell can say "his face and his mood together make what I see". It cannot say "one of the two, not both, and not half of each". The middle is always at least as likely as the ends. For him this is a loss of doubt, and for her a loss of being: she can be more or less low, but never *in* something that excludes something else, and there is nothing she comes back to as the same.

By CCFM2's tool 1 (rough) this costs, for each turn, ½√x against ln(x/2) + 1, where x is the evidence one stay gathers. For a two-minute mood x ≈ 133 d². So the two are equal at d ≈ 0.87. At d = 0.5 the amount is cheaper by 0.9 nat, at d = 1 the place by 0.6. A plain pose (x = 277) loses 2.4 nat per turn, some 19 per recording at eight turns. *These figures already include that a calm ladder follows a sudden change slowly.* If plain poses are common, training would buy places for them. It would hardly buy them for moods.

### 4.3 Small moves with an order

A blink is large, short and has a course. A bell-shaped forecast loses the 2 to 4.8 nat per blink that the files count, probably the largest loss in plain forecasting. A quick table of eight small moves would repair it, with a small gap in her own amounts wherever a look leaves the kind of move in doubt. That is a table for fractions of a second and no home for a mood. I leave it out and count it as a loss, so that "amounts only" means what it says.

### 4.4 Firm

*Can this form tell deaf from firm?* Deaf, yes: a closed gate. Firm, no: λ is fixed, so nothing she holds makes another thing last longer. λ could read m, which keeps Claim 1 and weakens Claim 2. In the present operation held things reach the constant channels, so it can say both.

## 5. The balance

| Said in favour of places | Holds against this file? |
|---|---|
| the same look does something else a minute later | no (§3.2) |
| she feels something she has not shown | no (§3.1) |
| face and words from one state in one moment | no (§3.1) |
| losing him only adds doubt | nearly no: means exact, spread off by at most P/(2 + P) of what gates contribute |
| what he set going fades; he does not rewrite her | no (§3.4) |
| the law she lives by is the law scored | no (Claim 1) |
| several conditions together | **half:** shown yes, silent no |
| in this and not in that; the same place again | **yes** |
| something makes another thing last | **yes,** repairable |
| order in small moves | **yes,** by a quick table |

**Would FM5 say it as well?** What shows, yes. This file differs in what FM5 could not have: something true of her before it shows, a symbol for how sure she is (P), honest best guesses when he is lost, and 3,250 numbers in place of 163,914.

**What becomes unnecessary beside the present operation:** the shares, nine parts, ℓ, L, n, ν, μ, m, Q⊤ξ, ρ\*, z with its evidence, the file rule.

**Verdict.** *A state of her own does not need places.* Whoever keeps them should do so for one sentence: **several silent things can come together in her, and she can be in one thing and not in another.** That is a choice about what she is, not a finding about people. If the choice is made, few places suffice, and P, M or J should be cut to those that serve it. If not, this file is enough for moods.

## 6. Training data and objective

**Data:** single Seamless Interaction recordings, 100 ms windows, both people in full view. One, by lot, sits in her seat; for that person *today* and *this person* are what line (2) reaches on the session's other recordings, and stand still without spread. Those rungs do not fade in a recording, so no order is needed. The other starts from their other days. A role is given as known, as in the brief.

**Objective** (CCFB2's equation in CCFD2's chained form), nothing else rewarded:

$$
\mathcal L=\mathbb E\Big[-\sum_{r,j}\ln p\big(y^r_j\,\big|\,y^r_{<j},\,y^{\bar r}_{<j},\,\eta_E\big)\Big]
$$

**What pays, in order**
1. C and the quick rungs, from the first window; then the slow rungs. Spreads have a slope at birth.
2. O and κ, by the square of what looks do.
3. ϱ and ϱ̃. Because each gate is *one plus* something, each has a slope as soon as O is not zero, without the other. Gates on amounts that show, or on a day known from other recordings, are paid by the square.
4. The pair term, as far as both have shown (§4.1).
5. Amounts that show nowhere: by the fourth power (CCFE2). Few will open. So what is private in her will mostly be *the unshown part of things that do show*, a third to a half for faint ones, and seldom a wholly silent thing. For silent places the same holds.

**Beyond a portrait and a slow graded state** it pays for one thing: the same look does something else later because of what is held, now also because of two things held.

**What would training rather do?** Give directions to speech, gaze and head tilt. They have thirty, so moods are crowded less than among nine parts. The six double ears are scarce and will go first to loudness of speech.

**A real absence, in one sentence:** all fading beyond a few minutes, and the whole pace while the two are apart, are left to the form and to the operator's `own.time`.

**Removals (Principle 5).** *ϱ̃ = 0:* no two held things work together. *Let her not hear herself:* she goes on as she was, unlike FM5's graded state. *Draw her look from p∘ instead of from u∘:* no watcher notices, and what she has not shown is gone.

## 7. What could no training result show, because this forbids it?

| Forbidden | Kind |
|---|---|
| that two unshown things work together as a reason | **law of the form** (§4.1), the most serious |
| that a person is in one thing and not in another; two peaks of doubt | form |
| that something held makes another thing last | form; repair in §4.4 |
| that what came about through two gates is itself a gate | form (two layers); a third layer is possible and heavier |
| three things together | size |
| that a held amount makes the scatter wider (restlessness) | form; Q could read f or m without harm to Claim 1 |
| rhythm | form |
| that he moves her *today* or her nature | on purpose (CCFD3) |
| that both turn for one unseen reason; that two men taken for the same move her differently | as at present. "Taken for the same" now covers face, day and mood |

*Known laws escaped:* what fills a session can be a gate, in her too; a mood taken for his face may still reach her through κ's weight on that rung. That weight, like every *push* that stands still through a session, is hardly taught (CCFM2).

**The brief's warning** that a core which reduces to linear maps is only a sketch: given all readings, this law *is* linear in what is unshown. The richness lies in how the readings set it. I think that is enough for how he reaches her, and too little for what several silent things do in her. It is §4.1 again.

## 8. How it differs

- **Attention** can look back and copy a stored moment; this cannot. f ⊙ (1 + ϱu) ⊙ (1 + ϱ̃u) is a match of what is heard with two things held, where attention matches one query with one key.
- **State-space models.** This is one, with gates set by readings. *As a map from looks to forecasts a large selective state-space model could imitate it.* The form adds an explicit doubt, and a private state whose law is the scored one.
- **Memory networks:** nothing is stored but the top rungs.
- **Nearest earlier design:** FM1. New against it: the second gate, the collapse moved from the guess into the law, private amounts without a gap. Lost against it: its sudden kinds, which would open the gap again.

**Close relatives, plainly.** Laws that are bell-shaped given what was seen, with exact filters, are Liptser and Shiryaev's *conditionally Gaussian sequences*. Replacing a bent law by its best straight one is statistical linearization, and filters built on it exist (Sinitsyn and others). That products of plain amounts have exact finite guesses *if the product itself does not show* belongs to Marcus and Willsky (1978). That the cubic sensor has no finite exact filter was shown by Hazewinkel, Marcus and Sussmann (1983). It warns about wish (iii) and does not prove my case. **None of the parts is new.** Possibly new, each small: using the linearized law as *the law a second self lives by*, so that private state and scored law agree; the sentence "what has shown acts by the product, what has not acts in proportion"; and the match between the private share of amounts and FM5's bracket.

**Main doubt.** Whether a silent "both" is worth keeping places for. I could show that it is lost, and that nothing in the data asks for it. I could not show that it matters.

**Open:** a proof that the three wishes exclude each other; how often gates go far enough below one for the second peak to count; whether six double ears are enough; how much the blinks cost in all.

## Sources and what was read

**In full:** the common instructions, the FN brief, problem-core-operation.md, Report 164, FM1, FM5, CCFM2. **Nearly in full:** CCFM1 (a stretch in the middle was cut) and CCFM3. **In part:** brief.md, CCFB2 §1.3, CCFD2 §2.0, CCFE2 §2.0, the first part of seamless-interaction.md. **By word search only:** earlier rounds, for conditionally Gaussian laws and statistical linearization. Many files touch moment matching, and I did not open them, so newness within the search is unchecked. **Not read:** FM2, FM3, FM4, FM6, FL6 itself, the other files of this round.

**On the web, search extracts only; no paper was opened:** [Marcus and Willsky 1978](https://scilit.com/publications/b8e06910ec3e19797850aca2312834db); [Liptser and Shiryaev, conditionally Gaussian sequences](https://rd.springer.com/chapter/10.1007/978-1-4757-4293-0_3); [Hazewinkel, Marcus and Sussmann 1983](https://ir.cwi.nl/pub/10178/); [Sinitsyn's journal, by way of the search summary](https://www.mathnet.ru/eng/ia366). One search for a sequence model with a product of two hidden amounts and a bell-shaped guess found none, which is weak evidence.

**Taken over unchecked:** CCFM2's tool 1, the nat per blink, the discount of nine for looks that resemble each other.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
