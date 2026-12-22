# FP4: a way out of a wrong story

Designer FP4, round FP, 2026-12-22. Starts from idea 4 of CCFO2 and of CCFO3, FO3 §3.3 and CCFO1 §4b. Algebra is by hand. *Example* illustrates a formula and is no evidence. *Rough* means leading order.

**The answer in short**

1. **A simplification that always forgets exists, and we do not want it.** It must stop keeping a mean that moves freely (§3.1).
2. **One line explains the locks we know:** *an amount can lock only if a look can leave her less sure of it than she was* (§3.2).
3. **"Always draw together, in every window" is the wrong wish.** Whoever holds a level through a blink and also draws together in every window is deaf to every change up to the size of a blink (§3.3).
4. **What is missing is a count.** The first window of a blink and the thousandth look the same to our guess. Something has to grow while a story is being told (§3.3).
5. **The covering move has such a count, but it stops too early.** It ends FO3's endless blink. A new one stands where the face really rests at the height of the move, and that one does harm (§3.4).
6. **The repair: what is covered grows uncertain for as long as it is covered.** Seven learned numbers, no new symbol, no new assignment (§3.5).
7. **No alarm.** For moves that last, the forecast p could notice such a lock only after some 25 seconds, and would not say where it sits (§3.6).

## 1. The operation

The lines are those of the brief. The changes are in what υ means for small moves and in D.

$$
\textbf{(1)}\quad \Lambda^r_{\zeta}[s,s']=\sum_{\bar s}c^{\bar r}(\bar s)\,e^{\,\ell_{ss'}+L_{ss'}\cdot e^r_{s\bar s}(\zeta)},\qquad e^r_{s\bar s}(v)=(1+\Gamma v)\odot n_s\odot\tanh\!\big(Q\,[\,b^{\bar r}m^{\bar r}_{\bar s},\;b^{\bar r}\bar s,\;1\,]\big)
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathcal G f^r,\qquad f^r=\frac1{p^r}\,D(y^r\,|\,s,u)^{a^r}\Big(e^{\Delta t\Lambda^r_\zeta}\ast\mathcal N\big(\lambda\odot u+O\,\bar e^r_s(\zeta+Hu),\;(1-\lambda^2)\odot(\kappa_s w)^2+\boldsymbol{\upsilon^2_{ss'}}\big)\Big)^{\sigma}c^r
$$

$$
\textbf{(3)}\quad (s,u)^\circ\sim\big(e^{\Delta t\Lambda^\circ_\zeta}\ast\mathcal N\big)^{\sigma}(\cdot\,|\,s^\circ,u^\circ),\quad y^\circ\sim D(\cdot\,|\,s^\circ,u^\circ),\quad u^\circ\leftarrow\mathcal T\big[f^\circ_{s^\circ}\!\to\mathcal Gf^\circ_{s^\circ}\big](u^\circ)
$$

- **υ, for the six things: as before.** The height opens once, when the thing turns.
- **υ, for a small move: new.** It opens the 12 s amounts along that move's look *in every window in which the move is on*, also when it merely stays on. *In words: nobody knows what goes on behind closed lids, and the longer they are closed the less one knows.*
- **D:** three of the seven small moves that have a look **cover**: while such a move is on, the amounts along its look do not show. The other four **add**, as the six things do. Which movement takes which seat is learned.
- **Marks:** unchanged. *Heard:* a = b = σ = 1. *Lost while together:* a = 0, b = 1. *Absent:* a = b = 0 for both, σ untrained (`own.time`).

**Count.** Three equations, seven assignments (e, Λ, f, p, c, her state, her look; six if f is not counted), like the operation carried on. The reserve "looseness at the end of small moves" becomes unnecessary (§3.5).

## 2. What is learned

As in the brief, plus one number for each of the seven small moves that have a look: how fast the amounts beneath it open. That makes about **2,290** learned numbers. Running numbers per person stay at about 3,070. Inputs are both people's looks, thirty numbers per window. The output is the chance of each next look and, in life, her own look.

## 3. What can be shown by hand

### 3.1 A simplification that always forgets

> **Claim 1.** *Let the simplification be a fixed blur: every exact guess is replaced by a mixture of fixed shapes, in shares that depend on the guess in a straight way. Then whatever forgets without it also forgets with it, under all looks, moves of any length included.*

*Proof.* Use FO3's distance between two guesses, the logarithm of the largest over the smallest ratio. A straight map that keeps shares positive never increases it (Birkhoff). Weighing by a look leaves it as it is, and time shrinks it. So the whole step shrinks it. ∎ *(The amounts must be bounded, or time need not shrink it by a fixed factor.)*

**What must it stop keeping?** Its freedom to move. With N fixed shapes the guess is a table of N shares, and the operation is an ordinary table with N states. For seven lifetimes at ten heights each, *one* direction of the face already needs ten million shares. Our 𝒢 is cheap because its one mean may go anywhere, and that is just what is not straight: the mean of a mixture is pulled by shares that themselves depend on the mean.

The condition is sufficient, not necessary. But I found no form in between that is both cheap and proved.

### 3.2 When can an amount lock?

> **Claim 2.** *Let the prior for an amount be a bell with mean m and spread S (a variance), without ties. Whatever the look, and whatever else is in doubt, the mean in the next window obeys*
>
> **∂m′/∂m = λ · (spread after the look) / S.**

*Proof.* The mean after the look is ∫u·l(u)N(u; m, S)du / ∫l(u)N(u; m, S)du, where l says how well each height explains the look. The derivative of N with respect to m is N·(u − m)/S. So the derivative of the quotient is the covariance of u and u/S after the look, which is its spread over S. Fading multiplies by λ. ∎ For many amounts the spread becomes a table, and S⁻¹ its inverse.

*In words:* two courses of an amount move apart only in a window in which **the look leaves her less sure than she was before it.** If l has a single peak in the sense that ln l curves downwards everywhere, this never happens. It needs a look with two readings.

**The known bounds are special cases.** Let a move with share x shift the look by p, let V = 1 + S and K = S/V. The spread after the look is S[1 − K + K(p²/V)·x(1 − x)]. With x(1 − x) ≤ ¼:

- *FO3's endless blink:* no lock if κd² ≤ 4, with κ = λK/(1 − λ + λK). The same number.
- *CCFO2's strength that holds itself:* a turn whose log odds change by v per unit of strength adds Sv²·x(1 − x). Over a lifetime of τ windows this gives τSv² ≤ 4. The same number.

∎ So these are not separate faults. A blink is dangerous for the level, and a turn for a strength, for one reason. *Not covered:* two silent pairs, since no amount is part of that lock.

### 3.3 Why "always, in every window" is the wrong wish

> **Claim 3.** *Let a guess about one level keep only a mean m, its spread being at rest. Suppose (a) a level that fits the look only fades, (b) a drop by p is at once taken for a move and leaves the level alone, and (c) two courses with the same look always draw together by at least λ. Then for every level between "fits" and "one move higher" the look does nothing at all.*

*Proof.* Let the look be y, and let F(m) be the next mean. By (a) F(y) = λy. By (b) F(y + p) = λ(y + p). The two ends are thus exactly λp apart. By (c) the pieces between may add up to no more than λp, so each piece must use its full allowance. Hence F(m) = λm all the way. ∎

*In words:* such a guess forgets perfectly because it does not listen. **Forgetting is cheap, and deafness has it for nothing.** Two courses can draw together and be wrong together. So I propose to reword the rule "State or law?" for amounts under a small move:

> *Two courses with the same looks must **end** together, and end where the looks are. For some windows on the way they may part, because whoever can change her mind has a moment in which a little decides.*

**What must such a guess have?** Something that is different in the thousandth window of a closed eye from what it was in the first. In the endless blink the mean, the spread and the shares all return to themselves. The exact guess pays about ln(1/0.6) = 0.5 nat per window for "still blinking", *and adds it up*, until the one-time price of another story is reached. 𝒢 pays the same price each time and forgets that it has paid. Three things could run:
- *an account of its own* for each rival story, never merged. It costs a second guess;
- *an age* for each move. It costs a running number each and a law for reading it;
- *the spread*, which is already there. The next two sections use it.

### 3.4 Does the covering move end the endless blink?

**FO3's: yes.** While the move is on, the look says nothing about the level along it. So "level p, always blinking" foretells the look of the *move*, a fixed height h, and not "level minus p". His lids stood high and have come down to ordinary: the covering story has no share in that look. ∎

**And it brings a count.** What is covered is not heard, so its spread grows by itself from the small resting value towards w², the spread of a level about which nothing is known. The story "it is over, and his lids are now low" thereby becomes easier in every window.

**But the count stops at w².** Let him really sit at y = h, a distance p from ordinary, and let the guess say "level ordinary, always covered". Off foretells the look with a bell of spread V = 1 + S, on foretells it exactly. A move goes on with chance 0.6 per window. With D² = p²/V the share of "off" is about 0.67·V^(−½)·e^(−D²/2). The level is pulled down by K times this share and faded back towards ordinary. A small shift a makes "off" likelier by e^(ap/V), so rest means a = a₀·e^(ap/V). This has a solution only if a₀p/V ≤ 1/e, that is

> **a lock stands if** (λ/(1 − λ))·K·0.67·V^(−½)·D²·e^(−D²/2) ≤ 0.37. *(Rough: small a.)* ∎

*Example:* a level of 70 s (λ/(1 − λ) = 700) that wanders by one scatter width (S = 1, V = 2, K = ½). The bracket is 165·D²e^(−D²/2), and the lock begins at D² ≈ 18.

| | FO3's look: the level seems p too high | a face that rests at the height of the move |
|---|---|---|
| the move adds | lock from 2.4 widths (CCFO2, tool A) | lock from 2.4 widths, the same story turned round |
| the move covers | **none** | lock from **6** widths; from 4.4 if he rests somewhat beyond h |

**Is the wrong word harmless there, as CCFO1 says? No.**
- A man who lowers or closes his eyes for minutes is taken to be blinking. His slow face *is not learned*, and the slow face is what gates her pushes.
- A smile that lies close to a mouth shape is taken for an endless mouth shape. For this operation it then is no smile that lasts.
- It costs half a nat in every window. It is not free for training either.

**A second price of covering.** If faces really add, a covered window costs about ½a² nat, where a is how far the amounts stand along the move's look, in widths. For lids during blinks this is small: half a width in 7 % of windows is some 20 nat per recording of 2,400 windows. For mouth shapes it is not: one width in 30 % of windows is about **360 nat.** Someone who smiles while speaking is the ordinary case. Training would then flee: it would seat mouth shapes among the six things, which add, and take places away from everything slow.

**May each move choose by a learned share ρ how much still shows? No.** CCFO1's formula gives a level of ρG/(1 + ρ²G) times p in the locked story, with G ≈ 37. This is largest in between: about three times p at ρ = 0.16. Every path from adding to covering leads through worse locks than either end. **So it must be two sorts by form,** and training chooses which movement sits where. Three and four is a size and no finding.

### 3.5 The repair: what is covered grows uncertain

Let the 12 s amounts beneath a move open by υ² in each window in which it is on. Their spread then grows as nυ² at first and rests near w² + 60υ². The count now runs as far as υ lets it.

> **Claim 4 (rough).** *For a covering move of size p and an amount of 12 s, no steady look at the height of the move holds the wrong story if* **υ ≥ p/30.**

*Derivation.* Take the condition of §3.4 with λ/(1 − λ) = 120. For p = 10 it is broken once D² ≤ 13.7, that is V ≥ 7.3, so S ≥ 6.3. From 60υ² = 6.3 follows υ = 0.32, or p/31. For p = 5 less is enough. ∎ So the opening per window may be tiny, a thirtieth of the move.

*How long does it take?* For υ = p/20 and p = 10 the share of "off" is about 0.0006 after four seconds, 0.002 after six and 0.003 after eight. The level has gone an eighth of the way after about ten seconds, and from there it runs by itself. **So: about ten seconds** *(rough, one level)*. The exact guess under the same law needs two or three. Close to the limit p/30 it takes much longer.

**What does it cost if faces come back from a blink exactly as they were?** A blink of three windows costs ½ln(1 + 3υ²/V):

| | per blink (p = 10) | per recording (about 100 blinks) |
|---|---|---|
| opening with time, υ = p/30 | 0.14 nat | 14 nat |
| opening with time, υ = p/20 | 0.27 nat | 27 nat |
| opening once at the end (CCFO2, CCFO3), wide enough for the same way out | 0.95 nat | 95 nat |

Opening once charges every blink the full price of leaving a wrong story. Opening with time charges the short ones little and the long ones much. This is also the plainer claim about people: after a tenth of a second the lids come back to where they were, after three seconds perhaps not.

**It works only under a cover.** If the level still shows while the move is on, its spread is held small by every look, however large υ is. *Doubt grows only where nothing is heard.* The two halves need each other: a cover without opening stops counting too early, and opening without a cover never starts.

**How does a wrong story end here, and who pays for it?** She does not notice that she is wrong. She only knows less and less about what is hidden, until the look itself is the better witness. Each blink pays for it, by a tenth to a quarter of a nat.

### 3.6 Could p notice that she is stuck?

CCFO3 is right that no symbol reads p. But p knows little. For thirty directions the score of an ordinary window jumps by about ½√60 = 3.9 nat from window to window, by chance alone. A lock with a lasting move costs 0.5 nat per window more. To stand out by two such widths it needs n windows with 0.5n = 2·3.9·√n:

> **n ≈ 240 windows, about 25 seconds.** ∎ For a move drawn afresh, at 4 nat per window, four windows are enough. But real moves last.

And then p says only *that* something is poorly foretold, not where. Whoever reads it must loosen all thirty directions or keep a score for each. It would be an alarm, and it would ring for every lively guest. §3.5 is slow too, but it opens one direction, the right one, and it needs no threshold. **I do not take the reader of p.**

### 3.7 What stays

- **Adding moves of more than about 2.4 widths** can still lock. Training has a reason to give such movements a covering seat, since a lock costs it 5 nat per second. A lively mouth also makes V large, and that raises the limit.
- **A quick thing among the six** is an adding small move under another name. If it lasts a second or less, FO3's lock is back in that seat.
- **A slow thing among the six** can be a wrong story for minutes: "his face is higher, and he is in something that lowers it". That is not a fault of 𝒢. At a stay of 10 s this story costs 0.01 nat per window against some 121 nat for the way out (d = 5), so the exact guess would keep it for the rest of the meeting as well. *Here the doubt is honest.*
- **Strengths:** the bound τSv² ≤ 4 stands. Covering neither helps nor harms.
- **Two silent pairs:** untouched.
- **Looks spread over several directions.** 𝒢 keeps no spread between directions. A look shared evenly by k directions gets only 1/k of the opening along itself, so υ must be √k times larger, or each covering move keeps the spread along its look as one running number (three in all).

**In her own life** the endless blink is short in any case. She draws her own look. If her guess says "blinking", her true move ends as fast as moves end, and she sees it. What the opening adds in her is small but real: *while she blinks, her own 12 s amounts drift along the lids a little faster, and nobody, not even she, sees it before she opens her eyes.* The symbol that says it before her face does is u∘.

**Fading twice.** *Under the same looks:* υ is the same in both courses and adds no difference, and Claim 4 removes the second resting place for a steady look. For arbitrary looks I have no proof. *In a life:* FO3's Claim 4 still holds, since the opening has mean zero.

## 4. Training data and objective

As in the brief: single Seamless Interaction recordings in windows of 100 ms, both people in view, one by lot in her seat, with CCFB2's equation in CCFD2's chained form. Each next look is scored, shown, and the one after is scored. Nothing else is rewarded.

$$
\mathcal L=\mathbb E\Big[-\sum_{r,j}\ln p\big(y^r_j\,\big|\,y^r_{<j},\,y^{\bar r}_{<j},\,\eta_E\big)\Big]
$$

**What pays for υ?** Every end of a small move. The first look after it says how far the hidden amount has moved, and the slope is there from the first windows, because small moves are among the first things found. Long moves teach the growth, short ones hold it down. This is an ordinary fact about faces and does not have to wait for a lock.

**Does the way out pay?** A lock costs 5 nat per second. At υ = p/30 the opening costs at most 14 nat per recording. So it is paid if an average recording would otherwise hold more than about **three seconds** of a wrongly told closed eye or held mouth. Whether it does, I cannot say by hand. If not, υ may become smaller than p/30 and the lock stays as a rare fault. *I set no lower limit,* since that would forbid training to find that faces come back exactly.

**What would training rather do?** Use one of the six places for "eyes down". That is a good solution and no loss, except for the seat.

**Beyond a portrait and a slow graded state:** the gain is that a slow state stays *right* after something quick has hidden it. FM5's graded state without small moves has no such lock, and no blinks either.

**A real absence, in one sentence:** nothing opens while they are apart, and the form leaves the speed of everything to her untrained clock.

**Removal (Principle 5).** *Set υ to zero for small moves:* the longer a mouth or an eye has been held, the more wrongly the first look afterwards is foretold, and a face that really rests at the height of a large move is not learned. *Let all moves add:* FO3's endless blink returns. *Let all cover:* smiles during speech are foretold worse.

## 5. What no training could show, because this forbids it

| Forbidden | Kind |
|---|---|
| that a move covers partly | form: in between lie the worst locks (§3.4) |
| more than three covering moves | size |
| that what is covered changes in one direction rather than the other | form: opening has mean zero |
| that opening depends on who the person is or on the other's face | form, seven numbers for all |
| that surprise alone unsettles | form, on purpose (§3.6) |

No body part, mood or situation is named. "Blink", "lids" and "mouth" stand in the words only.

## 6. How it differs

- **Attention** keeps all looks in its window and can weigh them anew. It has no wrong story that holds itself, but also no state that outlasts the window.
- **State-space models:** a linear one has only looks with one peak and always forgets (Claim 2). A gated one can lock or not, and nothing in it says which.
- **Memory networks** keep what was written. A wrong entry stays until it is overwritten.
- **Nearest earlier designs:** CCFO1's covering move, FO4's looseness, and CCFO2's and CCFO3's looseness at the end of a move. New here is that the opening grows with time and works only under a cover.

**Close relatives, plainly.** Letting doubt grow while a target is hidden is standard in tracking, and a recent paper lets it grow with the length of the occlusion ([arXiv 2609.17427](https://arxiv.org/pdf/2609.17427)). **So the repair is not new as a kind.** Merging bells after each step is the standard filter for switching linear models, whose stability has been shown for special classes only ([a paper on such filters](https://skoge.folk.ntnu.no/prost/proceedings/acc08/data/papers/0233.pdf)). That the error of a simplified guess stays bounded on average was shown for tables by [Boyen and Koller 1998](https://arxiv.org/pdf/1301.7362). Their result concerns the distance from the exact guess and not two courses that explain each other. The identity in Claim 2 is a textbook property of bells. I found no source that uses it for locks, which after one search says little. *Possibly new, each small:* one condition for the blink and for the strength; Claim 3; that partial covering is worse than either end.

**Another operation, or another picture?** Neither. It is the operation carried on, with one meaning extended and one narrowed.

## 7. Verdict

**Is there a simplification after which two courses always draw together?** Yes: fixed shapes, at a price nobody can pay. With a mean that moves, drawing together in *every* window means deafness.

**What to take:**
1. The covering move stays, for three of the seven small moves.
2. υ opens beneath a small move in every window it lasts (seven numbers). It replaces the looseness at its end.
3. Claim 2 as a tool: *can a look here leave her less sure than she was?* If not, that amount cannot lock.
4. The rule "State or law?" says *end together, where the looks are* for amounts under a small move.

**Main doubt.** Whether wrong stories of this kind are frequent enough in the recordings to keep υ above p/30. Then: everything in §3.4 and §3.5 is worked out for one level and one move. The operation has seven lifetimes that share a look, and quick ones may take the drop first and hand it on. I expect that to help, but have not shown it.

**Open**
1. Uniqueness for looks that are not steady.
2. Several lifetimes at once, and looks that lie across directions.
3. A quick thing that takes one of the six seats.
4. Whether three covering seats are the right number.

## Sources and what was read

**In full:** the common instructions, problem-core-operation.md, the FP brief, Reports 164 to 166, FO3, CCFO2, CCFO3. **Nearly in full:** CCFO1 (the last lines of its section 7 were cut), brief.md (its last part was cut by the display). **In part:** single lines of FO4 on looseness and blinks. **Not read:** FO1, FO2, FO5, FO6 themselves, CCFB2, CCFD2 and CCFE2, seamless-interaction.md, all earlier rounds, and the other files of this round.

**On the web:** four searches, extracts only. No paper was opened. The abstract of Boyen and Koller was seen only as quoted there. **From memory:** Birkhoff's theorem. **Taken over:** the learned total of 2,280, 26 blinks per minute, the chance of 0.6 that a move goes on, CCFO2's limit of about 2.3 forecast widths (2.4 scatter widths here), CCFO1's formula for ρ. **My own guesses, not from data:** the shares of windows (7 % and 30 %), half a width for lids and one width for mouths.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
