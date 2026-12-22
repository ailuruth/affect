# FO3: does everything fade?

Designer FO3, round FO, 2026-12-22. Attacks the operation carried on from round FN. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence. *Rough* means to leading order.

**The answer in short**

*The test:* two courses of one person get the same looks. Does their difference shrink by at least a fixed share in every window?

1. **As written, no.** Three pairs of courses stay apart for ever, all while he simply sits there:
   - **the endless blink:** a plain, quick move and a shifted level explain each other. The fault is in 𝒢 and needs no gate (§3.3);
   - **the mood that holds its own gate:** the ordering forbids a *push* through the gate, but not a *turn* whose look is then explained by the mood (§3.4);
   - **two people who hold each other,** with nothing shown on either face (§3.5).
2. **The parts fade.** The table alone does. The amounts alone do, though CCFN1's proof needs a fuller spread than the operation keeps. Two people with one silent thing each always do, and the reason is a pretty one: *the average over the other is taken last.*
3. **In her own life it is milder.** Her looks come from her own forecast, and then her slow amounts fade on average exactly by λ, whatever the gates (§3.6). The first two pairs harm her picture of *him*. The third reaches her too.
4. **A small change removes the second pair.** Speeds and ears read *what has been shown*, a fading sum of looks, and no longer the guess m. It costs one assignment, about 40 running numbers and no learned one. For the first pair I have only a reserve. The third I would keep and name.

## 1. The operation, with the change

Everything is as in the brief except **g**, which takes the place of m in line (1).

$$
\textbf{(1)}\quad \Lambda^r[s,s']=\sum_{\bar s}c^{\bar r}(\bar s)\,e^{\,\ell_{ss'}+L_{ss'}\cdot e^r_{\bar s}(g^r)},\qquad e^r_{\bar s}(v)=(1+\varrho v)\odot n_s\odot\tanh\!\big(Q\,[\,b^{\bar r}g^{\bar r},\;b^{\bar r}\bar s,\;1\,]\big)
$$

$$
\textbf{(2)}\quad g^r\leftarrow\lambda^{\sigma}\odot g^r+(1-\lambda^{\sigma})\,a^r y^r,\qquad c^r\leftarrow\mathcal G\Big[\frac1{p^r}D(y^r|s,u)^{a^r}\Big(e^{\Delta t\Lambda^r}\ast\mathcal N\big(\lambda\odot u+O\,\bar e^r(u),(1-\lambda^2)\odot w^2\big)\Big)^{\sigma}c^r\Big]
$$

$$
\textbf{(3)}\quad (s,u)^\circ\leftarrow\mathcal T^\circ(s,u)^\circ,\qquad y^\circ\sim D(\,\cdot\,|\,s^\circ,u^\circ)
$$

- **g, what has been shown:** a person's looks, counted from the ordinary face, along the eight ways in which held things show, averaged over each of the five fading lifetimes. Its other entries (*today*, *this person*, the strengths) are what is known of this person *when the meeting begins*. They stand still during it.
- **A speed reads g. A push reads u.** The same e, asked once with what has shown and once with what is there. So an unshown amount still acts on pushes in proportion, and still decides no turn.
- **Marks.** *Heard:* a = b = σ = 1. *Lost while together:* a = 0, b = 1; his g fades, its lasting entries stay, and what he is taken to hold goes on reaching her. *Absent:* a = b = 0 for both, and σ is untrained (`own.time`).

**Count.** Three equations and **seven assignments:** e, Λ, g, c, p, her state, her look. (Ten if mean, spread and ties count apart.) That is one more than the operation carried on. Recordings use the first five.

## 2. What is learned

As in the brief: about 2,990 numbers. g adds none, because its lifetimes are the ladder's and ϱ and Q read it where they read m. Running numbers per person: about 4,650 and 40 more. In come the two people's looks, out goes the chance of the next look.

## 3. What can be shown by hand

### 3.1 The table alone fades

> **Claim 1.** *Let the speeds be the same in both courses. Then the shares of the two courses draw together by at least a fixed share in every window, whatever the looks.*

*Proof.* Measure the distance of two tables by the logarithm of the largest ratio of their shares over the smallest. Weighing by a look multiplies both tables by the same numbers and leaves this distance as it is. Letting time pass multiplies by e^{ΔtΛ}. All its entries are positive, since every arrangement can be reached from every other. Such a matrix shrinks this distance by a fixed factor below one (Birkhoff). ∎

*How large?* For one thing that comes with chance r and goes with chance f in a window, the factor is about 1 − 2√(rf). *Example:* stays of one minute and gaps of five give 0.15 % per window, or a factor e in about 67 s, under the worst possible looks. For six things together the proof still gives a share above zero, but one too small to be worth stating.

### 3.2 The amounts alone fade, with a condition nobody stated

CCFN1 §4b: without a table, two courses differ by the error rule of the ordinary linear filter, so they grow together whatever ϱ and O are. **Right, and simpler than its proof.** By the ordering, the course of the amounts is triangular with the λ on its diagonal, and what is heard is bounded. It fades even unheard. With wandering on every fading amount, the filter's known theorem then applies.

**But that theorem needs the full spread.** The operation keeps spreads within a direction and drops those between directions, and between strengths and face. Then the gain is not the filter's own, and the usual measure of distance may grow at the step that drops them.

I checked the smallest case by itself: one strength (λ₁), one quick amount (λ₂), push slope β, no spread kept between them, coefficients held fixed. Let K be the quick amount's gain, and k = β²S₁/V the part of the forecast's spread V that comes through the strength, so 0 ≤ k < 1. The error step has

> trace λ₁ − k + (1 − K)λ₂, and determinant (1 − K)λ₁λ₂.

Both conditions for shrinking hold: (1 − λ₁)(1 − (1 − K)λ₂) + k > 0, and k < (1 + λ₁)(1 + (1 − K)λ₂). ∎ So this pair fades for any strength of the gate. *For many directions with changing pushes it is open.* CCFN3's version keeps the spreads between strengths and face, which is the safer side.

*Two exceptions, both harmless.* In her seat, *today* and *this person* are the same in both courses. In him they are estimates of something that stands still, so a difference falls like 1/n and not by a fixed share. That is a guess about a fact, not a state.

### 3.3 First pair: the endless blink

Take one level u with lifetime 1/(1 − λ) and one small move. When on, the move shifts the look by −p. Take the limit in which the move is drawn afresh in every window, with log odds β₀. He sits still: every look is 0. Two stories fit equally well:

> **A:** level 0, no move. **B:** level p, and the move on *in every window*.

Let S be the spread of the level before the look, V = 1 + S the forecast's spread in units of the scatter, K = S/V the gain, m the mean and x the share of "on" after the look. Lines (1) and (2), with 𝒢, give

> x = σ(β₀ + (p/V)(m − p/2)), m ← λ[m − K(m − p·x)].

Standing still requires m = κp·x with κ = λK/(1 − λ(1 − K)). Write **d = p/√V**, the size of the move in forecast widths. Then

> **x = σ(β₀ − d²/2 + κd²·x).**

This has one solution if κd² ≤ 4. **If κd² > 4 there is a band of β₀ with three, and the outer two hold themselves.** ∎ *(The step for m has slope λ(1 − K) + λK·κ⁻¹·[κd²x(1 − x)], which is below one exactly where κd²x(1 − x) < 1. The small change of S with x is left out. It vanishes near x = 0 and 1.)*

*Example:* a level of 70 s that wanders by one scatter width has K ≈ 0.053 and κ ≈ 0.974. Story B then holds itself whenever the move is ordinarily more frequent than

| the move shows by (forecast widths) | B stands if the move is on in more than |
|---|---|
| 3 | 23 % of windows |
| 4 | 2.0 % |
| 5 | 0.045 % |

**How does one get into B?** His lids stood high for a minute and then drop by p, for good. "A blink" explains the first low look best. The exact guess says so too, at first.

**What would the exact guess do next?** For d = 5 and a move at 1.8 % (β₀ = −4), B pays about 4 nat in *every* window for an unlikely move. The rival "his lids have come down" pays once, about 121 nat in all. After some 29 windows the rival wins. *(Rough.)* **So the truth leaves B after about three seconds, and the operation never does.**

**Why?** The account "no move" is refilled in every window from the account "move", and with it comes B's level. The history "it was over long ago and the level has come down since" has no place in 𝒢. A tie cannot hold it, because a tie lives only as long as the thing it is tied to. For things that stay for minutes this matters much less, since then the exact guess too remains in doubt for minutes.

**What ends it:** any look that only one story explains. Once his face really passes through p for a second or two, both courses agree. So does being lost for a while. The fault is exact under still looks and shorter under lively ones.

### 3.4 Second pair: the mood that holds its own gate

Now let the speeds read m, as in the operation carried on. Let one unit of the level add β₁ to the log odds of a place, that is β₁ = Σ (L_on − L_off)·ϱ·(what is heard). Take a place that turns within a second or two beside a level of 70 s. To leading order in K the same step gives

> x = σ(β₀ − d²/2 + A·x), **A = κp(p/V + β₁)**, and two self-holding courses can exist as soon as **A > 4.** ∎

*Example:* a place that shows by two scatter widths and is on a fifth of the time at rest, and a mood which, risen by two widths, multiplies the odds of that place by 20. Then A ≈ 6.6. While he sits still, the place is taken to be on with a share of either about 0.05 or about 0.95, for ever.

*In words:* she is taken to be in a higher mood that a held thing hides. Because the mood is high the thing is likely held, and because it is held the same quiet face speaks for a high mood.

- **The ordering is kept, and it does not help.** No push passes through the gate. The circle runs gate → turn → *explanation* → level → gate. CCFN3 saw that nobody had shown this circle safe.
- **CCFN2's bound is right, and it can be broken.** It asked for γ > −1. Here γ = −(A/κ)·x(1 − x), and γ < −1/κ is exactly the unstable middle. Nothing in the lines enforces the bound.
- **A rule was evaded.** "No share stands in an exponent." But m is corrected with the shares, and m stands in the exponent. The share is there after all, one window late.
- **Unlike the blink, this is not paid away.** In the example both courses foretell the still face equally well (each gives 80 % to the thing it believes). Training would not object.

**The repair is §1.** g hears only looks, so under the same looks a difference in g falls by exactly λ, whatever ϱ, L, O and 𝒢 do. After that both courses have the same own gates, β₁ drops out, and A falls back to κd². ∎ This is FN4's proof for its *while*. FN4 was right to want a gate that no guess corrects. It needed no separate silent amounts for it, only the shown ones.

**What g costs.** m says how someone is *once what they hold has been taken into account*. g says how they have looked, whatever the reason. "Visibly low, although only because of what she holds just now" was one sentence for m and is two factors, g and n, for g. And what a meeting teaches about his strengths reaches his *speeds* only in the next meeting. It reaches the pushes at once.

### 3.5 Third pair: two people who hold each other

Here no face takes part. Give each person places that do not show. Each table is moved by the average over the other's.

> **Claim 2.** *One silent place each: the two always settle in the same way, whatever ℓ, L, n and Q are.*

*Proof.* Let x and y be the two shares of "on". The average over the other is taken last, so each speed is a straight function of the other's share, for example on(y) = (1 − y)·on₀ + y·on₁. At rest x = on(y)/(on(y) + off(y)), a quotient of two straight functions, and y likewise in x. Putting one into the other gives such a quotient again, so x = M(x) is a quadratic with at most two solutions. All speeds are positive, so M maps the interval [0, 1] strictly inside itself. Its graph then crosses the diagonal an odd number of times. **Hence exactly once.** The motion cannot circle either, because ∂ẋ/∂x + ∂ẏ/∂y is negative everywhere (Bendixson). So every start leads there. ∎

*This gives "average last" a reason nobody had named.* With the average inside the exponent, x would be an S-shaped function of y, and two people could lock with a single thing each.

> **Claim 3.** *Two silent places each, where each turns on readily only if the other is taken to hold **both**: they can lock.*

*Proof by example.* Let off = 1 per minute, and on = 0.01 per minute if the other does not hold both, 10.01 if he does. Then on = 0.01 + 10y². If all four shares are equal to x, rest means

> (0.01 + 10x²)(1 − x) = x, with the solutions **0.011, 0.101 and 0.887.** ∎

The outer two hold. In the direction in which all shares move together the slope is negative there. Raising any share only raises the others, so that direction is the least stable one. The lines allow it: a question tanh(B(s̄₁ + s̄₂ − 1.5)) with large B, and L of about 3.5.

- **The smallest lock** of this kind needs a factor of more than 28 between the two speeds (the triple solution is at x = 1/3).
- **It lasts for ever, and no look ends it,** since these places do not show. Places that show plainly are tied to the looks, which are the same in both courses.
- **Both halves of it are hers.** The two tables are her guess about herself and her guess about him. He takes no part. *She is in it because she takes him to be in it, and she takes him to be so because she is.* Her own place follows her table.
- **It is not new.** The yardstick has the same average over the product ν and the same lock.

**When would training build it?** Rarely. By CCFN2's tool B a silent "both" is learned as *one* hidden thing, and then Claim 2 forbids the lock. It could still come about from things that also show at other times.

*With looks,* or with places whose looks shift a level, a circle can also run through both people. If both have the same shape as in §3.4, with own strengths A₁, A₂ and cross strengths B₁, B₂, two courses can part once (4 − A₁)(4 − A₂) < B₁B₂, though neither person could do it alone (*rough,* all at even odds). In §1 the ears read g, so the cross strength through *levels* is gone. The one through s̄ remains.

### 3.6 What happens in life, where looks are not given

"The same looks" is a test, not a life. She draws her own looks from her own forecast.

> **Claim 4.** *In life her slow amounts (70 s) fade on average by exactly λ in every window, whatever the table, the gates and 𝒢 do.*

*Proof.* Turning moves shares and carries their means along, so the overall mean stays. A look drawn from the forecast corrects the mean by nothing on average. 𝒢 keeps the overall mean. No push lands on 70 s. Only fading is left. ∎

So the first two locks need looks that she herself would not go on making:
- *The blink:* in story B with d = 5 she foretells her own next look at +p with 98 %. She makes it, and B is gone in a window or two.
- *The mood:* if her real level sinks, her face sinks with it, and the guess follows.

If the claim that she lives by the scored law stands (FO1), her place and her amounts have the law of her guess. **Then her state forgets when her guess does.** Nothing further has to be proved about line (3).

**Who is harmed?** Her picture of *him*, whose face does not follow her forecast, and through Q she herself. Also training, where both faces are given. The third pair does not need looks and reaches her in life.

## 4. What the change restores, and what stays open

| Under the same looks | As carried on | With g |
|---|---|---|
| gates and ears | can hold themselves | fade by λ, always |
| table, given the speeds | fades | fades |
| amounts, given the table | fade; the dropped spreads are open | the same |
| table and amounts explaining each other through 𝒢 | **can lock** (κd² > 4) | **can lock** |
| two people, one silent thing each | fade | fade |
| two people, silent pairs | **can lock** | **can lock** |

**For the blink, a reserve.** The lock shows itself: the forecast is poor in window after window. If poor forecasts widened the wandering w for the next window, V would grow and d shrink until B no longer stands. With d = 6, β₀ = −4 and κ ≈ 1, V must grow about 2.35 times, since B needs d² above about 15.3. It takes one learned number and no new state, because p is already there. *I do not put it into the lines.* It widens all thirty directions for the sake of one, and I have no proof that it always works. It would also free something listed as forbidden, *that surprise alone unsettles.*

**For the silent pair, no change.** The only certain cure is that nobody is moved by what the other is *taken to hold*, only by what the other has shown. That would shorten line (1) and save 182 numbers. It would also take away the one road by which her idea of him reaches her while he is out of sight. I would pay the lock rather than that price, and list it as a known law: *what neither face shows, two silent pairs may keep alive in her for as long as they are together.*

**The ordering, corrected.** *What opens a gate is never pushed through it* is not enough. It should read: **what opens a gate is neither pushed nor explained by what goes through it.**

## 5. Training data and objective

As in the brief: single Seamless Interaction recordings in windows of 100 ms, both people in view, one by lot in her seat, with CCFB2's equation in CCFD2's chained form. Each next look is scored, shown, and the one after is scored. Nothing else is rewarded:

$$
\mathcal L=\mathbb E\Big[-\sum_{r,j}\ln p\big(y^r_j\,\big|\,y^r_{<j},\,y^{\bar r}_{<j},\,\eta_E\big)\Big]
$$

**Why training would lead there.** The claim is about fading, and training does not have to find that. g's fading is form. What training has to find is ϱ, L and Q, and g makes this easier. g is a plain sum of looks, so their slopes no longer run back through a long chain of corrections, and they start from the first window.

**What g may lose in the score.** m is the better estimate of a level, above all at the quick lifetimes, where g has a fixed gain. The loss is paid in every window but is limited to the ears, since the forecast itself still uses m. I cannot say by hand how large it is.

**What pays against each lock**
- *The blink:* about 40 nat per second for d = 5, so early and well. But no learned number can mend 𝒢. Training can only avoid the lock, for example with a place for "lids down". That is no bad solution.
- *The mood:* nothing, as both courses foretell equally well.
- *The silent pair:* nothing, and nothing pays for building it either.

**Beyond a portrait and a slow graded state,** g pays for what FN4's gate paid for: the same look does something else a minute later. FM5's graded state says that as well. Our reason for the form is the guarantee.

**A real absence, in one sentence:** g empties on her own clock, what she knew of him at the start waits, and nothing here teaches how fast.

**Removal (Principle 5).** *Put m back in place of g:* two evenings with the same looks can end in different moods of the picture. *Take the average over s̄ into the exponent:* two people with one silent thing each can lock.

## 6. What no training result could show, because this forbids it

| Forbidden | Kind |
|---|---|
| that a state keeps itself alive through its own gate | **law,** on purpose: this is what "everything fades" means |
| that a speed reads a mood corrected for what is held | form, the price of g |
| that what tonight teaches about his strengths changes his speeds tonight | form, to keep the exponent free of guesses |
| that an unshown amount decides a turn | form, as before |

**A mood that truly holds itself is therefore not learnable as an amount.** People may have such moods. In this operation only a place with a slow speed can say it, and that too ends.

**Is this an argument for a state of her own, or for places?** Neither. It is about the law. If anything it speaks *against* quick plain places beside slow levels, since only they make the blink.

## 7. How it differs

- **Attention** has no state that could fail to fade. It forgets by its window.
- **State-space models.** Linear ones fade if their λ are below one. Gated ones need a condition. Here the gate reads an input sum, as a selective state-space model's gate reads its input. *It cannot represent more than such a model.* It has a guarantee for the gates, and doubt.
- **Memory networks** keep what was written, and fading is not asked of them.
- **Nearest earlier designs.** FN4's *while* is the forerunner of g. CCFN3's ξ is g with one lifetime. New is that both are needed for one reason, and that all ears and speeds then use one symbol.

**Close relatives, plainly.** Claim 1 is known: the distance used and its shrinking factor are the standard tools for showing that filters forget their start ([Atar and Zeitouni 1997](https://www.numdam.org/item/AIHPB_1997__33_6_697_0.pdf); [Le Gland and Oudjane](https://www.irisa.fr/aspi/legland/pub/hilbert-aap.pdf)). Chains whose speeds depend on their own shares are *nonlinear Markov chains*, and it is known that they may have several resting states ([Butkovsky](https://arxiv.org/html/1311.6367)). Stability of collapsed bell-shaped filters has been studied under bounded error ([a paper of 2018](https://arxiv.org/pdf/1809.05667)). For a collapsed switching filter that locks onto a wrong story I found no source in one search. I expect it to be known in radar tracking. *Possibly new, each small:* the condition κd² > 4; that averaging last forbids a lock between two people with one hidden thing each; "neither pushed nor explained".

## 8. Verdict

**Does everything fade? No.** What a gate reads must be something shown, or the gate can hold itself. With g it is repaired. Two locks stay: one in 𝒢 that spoils her picture of a still man, and one between silent pairs that nothing pays for.

**Does the change of operation still stand?** I think so. The blink is the only lock that the new operation brings with it. It comes from placing small moves beside slow levels under one shared mean, and in life it ends when he moves. The yardstick already has the silent pair.

**Main doubt.** Whether real recordings hold still enough for the blink to matter, and whether g's cruder reading costs more than the guarantee is worth. If FO6 needs the assignment back, one can keep m and *say* that A may exceed 4.

**Open**
1. Fading of all thirty directions under changing pushes with the spreads that are dropped.
2. The blink's condition for moves that last a few windows. I expect the lock to stand there too, but I have shown it only for moves drawn afresh.
3. Two people with several places that show faintly.
4. Whether widening by surprise always ends the blink.

## Sources and what was read

**In full:** the common instructions, the FO brief, problem-core-operation.md, Report 165, the three critiques of round FN, FN1, FN4. **In part:** brief.md (Goal, Principles, foundations), Report 164, the first half of FN5, CCFB2 §1.3, CCFD2 §2.0, single lines of CCFJ1. **Not read:** FN2, FN3 and FN6 themselves, FM and FL files, CCFE2, CCFG2, FK1, seamless-interaction.md, the other files of this round. A word search shows that Hilbert's or Birkhoff's distance occurs in ten or more earlier files. I did not open them, so Claim 1 may have been written there already.

**On the web, three searches, extracts only; no paper was opened.** **From memory:** Birkhoff's factor, Bendixson's rule, the theorem on the linear filter. **Taken over unchecked:** the learned total of 2,990, tool B, FO1's subject (that she lives by the scored law). **Rough:** the 29 windows, the cross condition in §3.5, and §3.4 beyond leading order.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
