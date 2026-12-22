# FW4: do two near states of her stay near?

Designer FW4, round FW, 2026-12-22. Algebra is by hand. *Example* illustrates a formula and is no evidence. *Rough* means leading order. "Carried" is the operation of the FW brief.

**Leave the lines as they are. One sentence about her changes.**

1. **What she shows plainly never drives two near states of her apart.** For one strength and any number of plainly seen things, their distance falls on average by λ per window or faster, whatever training makes of the speeds (§3.1).
2. **While she is in doubt about a thing, 𝒢 can push them apart.** I give the pair (§3.3). It takes two disagreements at once: *how likely the thing is*, and *how the amounts would stand if it were on*, or how sure those amounts are. Without the first it never happens (§3.2).
3. **"A few new cases among many old ones" is not enough.** If no look follows, merging them costs nothing, ever (§3.4).
4. **There is no better 𝒢.** Any fixed rule that leaves simple guesses alone and never separates two guesses would have to be the carried one, and the carried one does separate some (§3.5). Only a lot escapes, on average, and its price is known.
5. **What falls:** "any two states of her surely grow together" may not be said for the minutes in which she is undecided. That her strengths fall back on average stands untouched.

**Main doubt.** I bound the push in each window. I do not prove that pushes in many doubtful windows cannot add up.

---

## 1. The operation

Carried without a change.

$$
\textbf{(1)}\quad \Lambda^r_{\zeta}[s,s']=\sum_{\bar s}c^{\bar r}(\bar s)\,e^{\,\ell_{ss'}+L_{ss'}\cdot e^r_{s\bar s}(\zeta)},\qquad e^r_{s\bar s}(v)=n_s\odot\Big((1+\Gamma v)\odot h_{\bar s}+\chi\,b^{\bar r}\,\Gamma\bar\zeta^{\,\bar r}_{\bar s}\odot(h_{\bar s}-h_0)\Big)
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathcal G f^r,\qquad f^r=\frac1{p^r}\,D_{g^r}(y^r\,|\,s,u)^{a^r}\Big(e^{\Delta t\Lambda^r_\zeta}\ast\mathcal N\big(\lambda\odot u+(1-\lambda)\odot[\,O_s\,\bar e^r_s(\zeta+H_su)+P_s\,(1+\Gamma\zeta_L)\odot(\bar h^r-h_0)\,],\;(1-\lambda^2)\odot(\kappa_s w)^2+\upsilon^2_{ss'}\big)\Big)^{\sigma}c^r
$$

$$
\textbf{(3)}\quad y^\circ\sim p^\circ(\cdot)
$$

Three equations, six assignments (e, Λ, f, p, c, her look). Marks as carried: *heard* a = b = σ = 1; *lost while together, in her life* a• = 0, b• = 1, b∘ = 0; *not measured in a recording* a = 0, b = 1; *absent* a = b = 0 for both, σ untrained (`own.time`).

**What 𝒢 is.** It keeps the share of every arrangement, the average of every amount, its average while each thing is on, and the average squares and products of the amounts that are held together. It takes the one guess of the simple form that agrees with f in all of these. That form is of the exponential kind if every amount held together with a tied one has its own tie. The count of ties says this holds nearly throughout.

## 2. What is learned

As carried: about 2,131 numbers. *In:* both people's looks, thirty numbers per 100 ms. *Out:* the chance of each next look and, in life, her look. *Running:* about 2,564 per person. Nothing is added.

---

## 3. What can be shown by hand

**The setting.** Two states of her, close together. Both hear the same looks, drawn from the first. Her readings of him are equal, so his pushes cancel. What never fades is known. Windows are small. κ = 1/lifetime is the speed of fading per window, V an amount's ordinary variance, S ≤ V what is still in doubt about it.

### 3.1 Plain things: nothing pushes them apart

One strength with mean m and doubt S. Some thing begins at the speed F = e^{α + vm + ½v²S}, and everyone sees it begin. Let M and B be the differences of the two states in m and in S.

> **Claim 1.** *The average of* **M² + B²/(2S)** *falls at least by the factor λ² per window. This holds for every v and every speed, however strongly a look teaches, and for any number of such things at once.*

*Proof.* Keeping mean and spread gives two rules. While nothing begins, m loses F·S·v and S loses F·S²v² per window, beside fading. When it begins, m gains S·v and S stays. The two speeds differ by the share L = vM + ½v²B. So while nothing begins,

> M changes by −κM − vF(SL + B), B by −2κB − v²F(S²L + 2SB), S by 2κ(V − S) − v²FS²,

and with chance F, M gains vB. Averaging, the terms in F are

- from M²: −2vFSML − 2vFMB + (2vFMB + v²FB²) = −2vFSML + v²FB²,
- from B²/(2S): −v²FSBL − 2v²FB² + ½v²FB².

Their sum is −2FSL·(vM + ½v²B) − ½v²FB² = **−2FSL² − ½v²FB².** Fading gives −2κM² − κB²/S − κVB²/S², which is at most −2κ(M² + B²/(2S)). No term is positive. Several things simply add up. A look that reads the strength directly, with sharpness R, adds −2RSM² − ½RB². ∎

**What this adds to FU5.** FU5 had the average of the *signed* difference, and certainty only for equal spreads. Here spreads may differ, and it is the *size* that falls. So in her own life the lock at τSv² > 4 does not exist for near states and plain things, for any v. For *given* looks that bound stays.

*Limits.* One strength. For several of one lifetime I get the same only while the doubt S has settled. Strengths of 12 and 70 s together are open.

**Why merging does no harm here.** The line weighs first and simplifies afterwards. After a plain look the guess holds only newcomers, or only stayers. Few new cases are never mixed with many old ones.

### 3.2 A thing in doubt: the exact push

One thing, on with the share x, off with w = 1 − x. One amount. **δ** is how far its mean "if on" lies above its mean "if off", in private widths √S. Two near states differ by

- **Y** in the log-odds that the thing is on,
- **p** in the mean if on, **r** in the mean if off (in widths), **D = p − r**,
- **a**, the share by which S differs.

Twice the relative entropy between them is **Q = xw·Y² + xp² + wr² + ½a².** Let the share F₊ turn on and F₋ turn off in this window, at speeds that do not read the amount.

> **Claim 2.** *To first order in what turns, time and 𝒢 together change Q by*
>
> **F₊·[−Y² + 2δpY − (D − δa)² − δ²(xp² + wr²) − xδ²aY] + F₋·[−Y² + 2δrY − (D − δa)² − δ²(xp² + wr²) + wδ²aY].**

*Proof.* Keeping the averages gives, for F₊ alone: x grows by F₊, the mean if on falls by (F₊/x)·δ√S, the mean if off stays, S grows by F₊δ²S. Take differences of these four and put them into Q. For example the terms in p and r are −2F₊pD + F₊(p² − r²) = −F₊D². F₋ is the same with on and off exchanged. ∎

> **Corollary.** *(a) If both states find the thing equally likely (Y = 0), 𝒢 never pushes them apart. (b) Neither does it if D = 0 and a = 0. (c) Neither does it if the thing is as often on as off and the shares are at rest.*

*Proof.* (a) Only −(D − δa)² and −δ²(…) remain. (b) Then p = r, and each bracket is −(Y − δp)². (c) With F₊ = F₋ and x = w = ½ the sum is 2F·[−(Y − δ(p + r)/2)² − ¼δ²D² − (D − δa)²]. ∎

(a) also holds for many amounts, and when 𝒢 drops the links between them. Dropped links are a second source of push where Y ≠ 0: a thing that shows in n separate directions is then overcounted up to n-fold. I leave its size open.

> **Claim 3 (a bound).** *Let ω be the larger of the two shares of newcomers, F₊/x and F₋/w, and ρ the larger of the two speeds of turning. Then Q grows per window by at most the share* **δω + 0.35·δ²ρ,** *before looks and fading take anything away.*

*Proof.* The positive part beyond squares comes from 2δDY(wF₊ − xF₋) and δ²aY(wF₋ − xF₊). In each the two flows pull against each other. Use 2|DY|·xw ≤ xw(D² + Y²), xp² + wr² ≥ xwD², xw ≤ ¼, and √(xw)·|aY| ≤ (xwY² + ½a²)/√2. ∎

### 3.3 The pair for which it happens

*Example.* A thing lasts ten seconds and is on a tenth of the time (F₊ = F₋ = 0.001). In the first state the amount stands 3 widths higher if the thing is on. Both columns are in widths of the first state.

| | share on | mean if off | mean if on | doubt S |
|---|---|---|---|---|
| first | 0.100 | 0 | 3 | 1 |
| second | 0.109 | 0.024 | 3.115 | 1.030 |

By Claim 2, **Q grows by 1.6 % in this window.** ∎ *(The exact formula in the four differences; I computed it in two ways.)*

*In words:* the second state thinks the thing likelier, and stands higher for it. Newcomers from "off" enter both. They pull down the mean "if on" less where that share is already larger, and they widen the doubt more. Both make the two states less alike than the exact guess would.

**Is it more than what else goes on?** Against it stand fading and what looks teach. With S = ½V, both together take from this pair about 3.5 % per window if the amount lasts 12 s, and 0.6 % if it lasts 70 s. So:

| amounts of | no near pair is pushed apart, in any window, while δ stays below |
|---|---|
| 12 s | about 2.9 widths |
| 70 s | about 1.6 widths |
| 70 s, if the thing lasts a minute | about 2.9 widths |

*(Rough. One amount, one thing, a tenth of the time on, S = ½V.)* FO1 put δ for an open doubt about 70 s amounts at 2 to 4. **So the case is real: a slow face, and a brief thing she cannot make out.** For 12 s amounts it is marginal.

**How much can it do?** In the example the net growth is about 1 % per window. If the pair stayed in that worst direction for ten doubtful seconds, its distance in widths would grow 1.6-fold. It does not stay there, since fading and turning act on Y, D and a differently. When the doubt ends, §3.1 takes over.

### 3.4 Merging alone never does it

> **Claim 4.** *Let speeds not read what is in doubt, and let no look be weighed for k windows. Then simplifying in every window gives exactly the same guess as simplifying once at the end. Any two states then come together: x at the speed of turning, the averages at λ, the squares at λ².*

*Proof.* What 𝒢 keeps are averages. Without a look, their values one window later are straight in their values now, for one thing with steady speeds. So nothing 𝒢 dropped is ever asked for. ∎

*So where does the push of §3.3 come from?* Without a look it is only passing: the distance grows for some windows and must then fall. It can last only if looks keep turning the pair back into the direction that grows. A look alone lowers Q on average, by what it teaches. *Merging without looks is harmless, looks without merging are harmless, and only their alternation is open.*

**Two corrections to CCFV3 §4k.** *(i)* Step 4 says that for means the two scatters are equal. That is so for the *overall* mean. For the mean *if on* they differ, and so do they wherever 𝒢 drops a link. *(ii)* Heavy tails are needed but do not suffice: by the corollary the pair must also disagree about the share.

### 3.5 Is there a better 𝒢?

> **Claim 5.** *Let 𝒢′ be any smooth fixed rule that turns a guess into one of the simple form and leaves simple guesses as they are. If it never drove two guesses apart, it would have to agree with 𝒢 to first order. But then it drives the pair of §3.3 apart. So no such rule exists.*

*Proof.* Take a simple guess q and small changes of it. Measure them by relative entropy, which for small changes is a squared length. The derivative of 𝒢′ at q leaves changes within the simple form alone, and it may lengthen none. Such a projection must be the perpendicular one, and that is the one that keeps the averages: 𝒢. In a small window f differs from a simple guess only to first order in what has turned, so Claim 2 reads nothing of 𝒢′ but this derivative. ∎

This holds for the carried simple form and for any other that is not closed under turning. **The push is the price of having a simple guess at all,** not a mistake in how it is made.

**What escapes**
- *A lot in place of the average.* For each arrangement, draw whether the bell of the stayers or that of the newcomers is kept, by their shares. Then **the average distance never grows.** *Proof.* Name with each case where it came from. The distance of the named guesses is no more than before the turn. It splits into the distance of the names and the average distance of the bells. ∎ It would be as short to write. But each arrangement then needs a mean of its own, and the ties go. And FQ1's price returns: a faint new thing is mostly thrown away before it can show itself. For §3.3 alone that is far too much.
- *Keeping more,* such as two bells for each thing in doubt. It postpones the merge and does not end it.

**Ruling: keep 𝒢, and keep "weigh first, then simplify".** Claim 1 now gives a second reason for that order.

### 3.6 What falls about her, and what does not

| Sentence | Now |
|---|---|
| Her passing strengths fall back by exactly λ on average (FU5) | **stands.** It needs only that 𝒢 keeps averages |
| Plain things: near states grow together | **new,** for one strength (Claim 1) |
| An ordinary face for some minutes brings any two states close (CCFV3) | stands for things that show by about four widths |
| Once close, they stay close | **yes,** with a plain face and with 12 s amounts. **Not in every window** with 70 s amounts during a doubt |
| She has one long-run law, whatever her start | **open** |

**The sentence I propose for the limits:** *"While she cannot tell what she is in, two nearly equal states of her can drift apart for some seconds. They must disagree both about how likely it is and about how she would then stand. When it becomes plain, they come together again."*

**In his picture** the looks are his and not drawn from her guess. Claims 2 to 5 speak only of time and 𝒢 and hold there too. Claim 1 does not, except as far as he moves as she foretells.

**While he simply sits there** nothing changes, since his pushes were the same for both states from the start. *All looks turned over:* only the signs of δ, p and r turn, so every claim stays as it is.

---

## 4. Training data and objective

**Data:** single Seamless Interaction recordings in 100 ms windows, both in view, one by lot in her seat. **Objective,** as carried:

$$
\mathcal L=\mathbb E\Big[-\sum_{r,j}\ln p\big(y^r_j\,\big|\,y^r_{<j},\,y^{\bar r}_{<j},\,\eta_E\big)\Big]
$$

- **Nothing pays for nearness.** Claims 1, 4 and 5 hold for whatever is learned. Claims 2 and 3 depend on what is learned through δ, x and the speeds.
- **What training could do with it.** It scores the simplified recursion. If slow doubts cost score, it will prefer things that show plainly, or slow amounts that do not lean on brief things. Both make δ small. I expect it, but have not shown it.
- **A real absence, in one sentence:** no look is weighed, so Claim 4 holds while speeds do not read what is in doubt, and how fast the states come together is untrained.

**Removal (Principle 5).** *Simplify before weighing:* plain turns are blurred with old cases, and Claim 1 loses its ground. *Draw her look from the mean instead of from p∘:* Claim 1 fails, because beginnings then come at another rate than she expects.

## 5. How it differs

**No new operation, so no new ability.** This is an explanation of the carried one.

- *Attention and gated state-space models* run on their own draws have no such claim. Nothing ties what they expect to how a draw corrects them. Claim 1 rests on exactly that tie.
- *Memory networks* store events, so the question does not arise in this form.
- *Closest relatives.* Simplifying a guess by its averages after each step is assumed density filtering. That time brings two guesses closer in relative entropy while simplifying adds an error is the setting of [Boyen and Koller 1998](https://arxiv.org/pdf/1301.7362). They compare an exact guess with a simplified one; here two simplified ones are compared. That a length-keeping projection must be perpendicular is textbook knowledge.
- *Possibly new, each small:* Claim 1 with its measure M² + B²/(2S), the corollary (a), and Claim 5. Two searches found no such statement, which is weak evidence.
- *Earlier designs:* FU5 Claims 1 to 4, CCFV3 §4k, FQ1 for the lot, FO1 for "weigh first" and for δ.

## 6. Open

1. **Do pushes add up over many doubtful windows?** What is missing is a measure for doubtful things like the one in Claim 1, which falls on average through turn, merge and look together. If one exists, this gap closes.
2. Several strengths of different lifetimes in Claim 1.
3. Speeds that read a strength *while* the thing is in doubt. Claim 2 leaves them out.
4. The size of the push from dropped links.
5. Large distances. All claims except 4 and the one about the lot are for near states.
6. One very telling look within a doubt. Claim 2 counts what turns as small, which fails in the few windows where a single look decides.

## Sources and what was read

**In full:** the common instructions, the FW brief, problem-core-operation.md, Report 173, FU5, CCFV3 §4k, §5 and §6, FV6. **Nearly in full:** FO1. **In part:** brief.md (Goal, Principles, much of the foundations section), FQ5 §3.4 and §3.5 with Claim 7, CCFR3 §4a and §4b, the first half of FQ1, single lines of the FQ critiques. **Not read:** sections 4 to 6 of CCFV1 and CCFV2 beyond their openings, the rest of CCFV3, seamless-interaction.md, CCFB2 and CCFD2 (the objective is taken from FU5), all other earlier designs, the other files of this round.

**On the web:** two searches, extracts only. Boyen and Koller is cited from extracts and from memory.

**Exact under their stated conditions, in the limit of small windows where turns are involved:** Claims 1, 2, 4 and 5, the corollary, the bound in Claim 3, the lot. **Rough:** the table of widths, all percentages of loss, the 1.6-fold. **Taken over unchecked:** the carried counts, FO1's range of δ.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
