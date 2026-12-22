# FQ5: two people who answer each other

Designer FQ5, round FQ, 2026-12-22. Starts from CCFP1 §4.0, CCFP2 §2 (FP5), CCFP3 §4b and FP5. Algebra is by hand. *Example* illustrates a formula and is no evidence. *Rough* means leading order. "Carried" is the operation of the brief.

**The answer in short**
1. **How it begins, stays and ends** (§3.1, §3.2). With deep ears, one short smile starts nothing. In the example, some forty seconds of shared smiling do. After that the pair survives a pause of about a minute. In an unequal pair, the depth of the more reserved one decides.
2. **A man who has stopped answering** (§3.3). CCFP1's condition GG•ρ > 1 says when she *can* go on smiling. She cannot *rest* there: she is still learning how open he is today, and his still face teaches her that he is not. The cure is already in the lines, but slow. One tie, a part of what stands second in reserve, makes it several times faster.
3. **Does the fit keep answers from holding too long?** (§3.4) Within the length of a recording, and if the form can say what people do: yes, exactly, gates and large smiles included. If the form is wrong: no. CCFP2's bound does not survive large smiles, and I give a counterexample.
4. **Exact fading** (§3.5). Hold her readings of him fixed. Without simplification, everything in her fades *together*, however her spreads and shares react to looks. Only 𝒯 and one small reading stand in the way of saying so of the carried form.

**The operation needs no new line.** This is mostly an explanation, with one small addition.

## 1. The operation

As carried on. ∘ is she, • the other, r either, r̄ the one opposite.

$$
\textbf{(1)}\quad \Lambda^r_{\zeta}[s,s']=\sum_{\bar s}c^{\bar r}(\bar s)\,e^{\,\ell_{ss'}+L_{ss'}\cdot e^r_{s\bar s}(\zeta)},\qquad e^r_{s\bar s}(v)=(1+\Gamma v)\odot n_s\odot\Big(\tanh Q\big[\,b^{\bar r}m^{\bar r}_{\bar s},\;b^{\bar r}W_{\bar s},\;1\,\big]-\delta\odot\tanh Q\big[0,0,1\big]\Big)
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathcal G f^r,\qquad f^r=\frac1{p^r}\,D(y^r\,|\,s,u)^{a^r}\Big(e^{\Delta t\Lambda^r_\zeta}\ast\mathcal N\big(\lambda\odot u+O\,\bar e^r_s(\zeta+Hu),\;(1-\lambda^2)\odot(\kappa_s w)^2+\upsilon^2_{ss'}\big)\Big)^{\sigma}c^r
$$

$$
\textbf{(3)}\quad (s,u)^\circ\sim\big(e^{\Delta t\Lambda^\circ_\zeta}\ast\mathcal N\big)^{\sigma}(\cdot\,|\,s^\circ,u^\circ),\quad y^\circ\sim D(\cdot\,|\,s^\circ,u^\circ),\quad u^\circ\leftarrow\mathcal T\big[f^\circ_{s^\circ}\!\to\mathcal Gf^\circ_{s^\circ}\big](u^\circ)
$$

**The one change is in what 𝒢 keeps.** The carried 𝒢 keeps the spreads between strengths, and those within one direction of the face. It drops those between the two. I keep one more kind of tie: *how much higher his 12 s amounts would be if he were more open today*. It has the same form as the tie of a thing: the 12 s amounts are written as their mean, plus the tie times (his strength *today* minus its mean), plus the rest.

**Marks** as carried. *Heard:* a = b = σ = 1. *Lost while together, in her life:* a• = 0, b• = 1, b∘ = 0. *Not measured in a recording:* a = 0, b = 1. *Absent:* a = b = 0 for both, σ untrained (`own.time`).

**Count.** Three equations and the same seven assignments (e, Λ, f, p, c, her state, her look). **Learned: about 2,120,** unchanged. **Running:** four strengths *today* times thirty directions, 120 more, so about 2,350 per person instead of 2,230.

## 2. What is learned

Nothing is added or removed. *In:* the two looks of a window, thirty numbers each. *Out:* the chance of the next look, and in life her state and her look. The numbers this file speaks of are O and Q (how much of the other's smile someone comes to show), Γ (how strengths open the ears), the deep rows of O, and the learned spread of *today* among people.

## 3. What can be shown by hand

**The skeleton.** x is her smile and y his, in units in which the other's ear begins to fill up. G is her answer at ordinary openness and G• his. g and g• say how far a full deep push opens the near ear of each. At rest

> x = G·(1 + g·t_y)·t_y, y = G•·(1 + g•·t_x)·t_x, with t_x = tanh x and t_y = tanh y.

A smile fades with 12 s, a passing openness with up to 70 s.

### 3.1 Unequal people: whose depth counts

Let h(z; g) = z / [(1 + g·tanh z)·tanh z] and let h\*(g) be its smallest value. CCFP3 has the numbers: h\*(0) = 1, h\*(½) = 0.88, h\*(1) = 0.72.

> **Claim 1.** *A held smile needs* **G·G• ≥ h\*(g)·h\*(g•).** *If one of the two shows very little, so that y stays small, it needs* **G·G• > h\*(g•)** *instead: only the reserved one's depth counts.*

*Proof.* Multiply the two conditions of rest. This gives GG• = h(x; g•)·h(y; g), and each factor is at least its smallest value. If y is small, then t_y ≈ y and 1 + g·t_y ≈ 1, so x = Gy = GG•(1 + g•t_x)t_x. That is h(x; g•) = GG•. ∎

The first condition is necessary but not sufficient. It is reached only if both can stand at their best height at once.

*Example,* g = g• = 1, so the first bound is 0.52 and the second 0.72:

| G | G• | product | held smile |
|---|---|---|---|
| 1.2 | 0.6 | 0.72 | yes: x ≈ 1.72, y ≈ 1.09; it begins from about x = 0.23 |
| 2.4 | 0.25 | 0.60 | yes: x ≈ 1.17, y ≈ 0.38 |
| 4 | 0.14 | 0.56 | **no,** although 0.56 > 0.52 |

*In words:* two people of like readiness need the least. If she answers easily and he hardly does, it matters little how deeply *she* can be warmed, because his smile never gets big enough to warm her. It matters how deeply he can.

**Who tips it?** Near the threshold, with ordinary ears, a small chance smile of one person grows or dies by its share in the direction that lasts. This share is (√G•, √G) for (hers, his). ∎ *(It is the left eigenvector of the pair of linear equations.)* So **a nudge from him counts √(G/G•) times as much as one from her.** In the first row that is 1.4 times. Of two unequal people, the one who answers less has more say in whether it begins, and in whether it ends.

### 3.2 It begins slowly and survives a pause

Smiles are quick and openness is slow. Take two alike people with G < 1 whose openness q follows the smile at 70 s, and let the ears be open by 1 + g·q. A *small* smile grows by itself only while G(1 + g·q) > 1, that is q > q₁ = (1 − G)/(gG).

> **Claim 2 (rough: smile much quicker than openness).** *(a) A smile kept up at height t from outside starts the pair after* **70 s · ln[t/(t − q₁)],** *and never if t < q₁. (b) A held pair with resting height t\* survives a pause, in which neither answers, of* **70 s · ln(t\*/q₁).** ∎

*Proof.* Openness rises as t(1 − e^{−T/70}) and falls as t\*e^{−T/70}. Set each equal to q₁. ∎

*Example,* G = 0.9 and g = ½: q₁ = 0.22 and t\* = 0.64. At t = ½ the pair catches after about **41 s,** and it survives a pause of about **74 s.** With G = 0.75 and g = 1 (q₁ = 0.33, t\* = 0.77) the pause is 59 s.

*In words:* one smile starts nothing. Forty seconds in which something else makes both of them smile can carry them over. When he looks away for half a minute, both smiles are gone, and a small one brings everything back. After two minutes it does not. **This, rather than the 0.72, is what deep ears add: the hold now has a memory for having been interrupted.** Without them, a pair with G < 1 has no hold at all, and with G > 1 any chance smile sets it off.

**How it ends.** By chance alone, with fixed gates and alike people, the time until a held smile tips over grows as

> ln T ≈ 2B/w² + something slow, B = G·ln cosh x\* − x\*²/2,

where w is the usual size of chance smiles. *(Rough. The factor 2 is there because both must be moved.)* With w = 1, B = 0.17 at G = 1.5 and 2.43 at G = 3. That gives a few minutes and a few hours, as FP5 says. With deep ears a chance dip has to last about as long as the pause of Claim 2, so it ends more rarely still. If he truly stops, the next section applies.

### 3.3 The man who has stopped answering

He is in view and sits still. CCFP1: her picture of him follows a push only by the share ρ, so a hold can exist if GG•ρ > 1. In his worst example ρ = 0.26: the 12 s share of the picture is lifted, and a quicker share sinks to make up for it.

*Is that hold a rest?* CCFP1's formula holds G• fixed. But G• contains (1 + Γζ•), and one of his strengths is *today*. In her life that is a guess, and it does not fade.

> **Claim 3.** *Let him sit still, let her guess settle on one arrangement of his places that hides nothing, and let his strength* today *be still in doubt and open the ears in question. Then no smile of his that only she keeps up can rest in her picture. At any rest, either he is foretold to look as he does look, or he is taken to be deaf to her.*

*Proof.* Nothing pushes *today*, and it does not fade within an evening. So its mean moves only by (its tie to the look) × (seen minus foretold). At rest this product is zero. If the ears are open and she smiles, he is foretold to smile more the more open he is, so the tie is not zero. Then seen equals foretold.

Now let σ be the sum of his amounts along the smile. At rest an unpushed amount is −g_j·σ and a pushed one is P_j − g_j·σ, with g_j = λ_jK_j/(1 − λ_j). Foretold equals seen, and he looks ordinary, so σ = 0. Then every unpushed amount is zero and the pushed ones equal P_j and sum to zero. If all pushes go the same way, each is zero. ∎

If the doubt about *today* shrinks like 1/n, its steps still add up without limit, so the conclusion stands. What it says is the well-known reason why a controller with an integrating part leaves no lasting error.

**In words.** *She takes him to be smiling faintly beneath a still face because she smiles and he usually answers. Each window in which he does not is a small reason to think that he is not answering today. Those reasons add up, because nothing makes her forget them this evening.*

**How long does it take?** Let r be how much people differ from day to day in this openness (one spread, relative), V the forecast's spread, P₀ the full push at rest, and k = 1 + Σg_j.

- *As carried,* the tie between openness and face is dropped after each window. Only this window's push, (1 − λ)P₀, speaks of his openness. Openness then falls as e^{−n/N} with **N = kV / [r²(1 − λ)P₀²].**
- *With the tie kept,* the whole picture speaks of it. The openness after n windows is about 1/(1 + n·r²P₀²/(k²V)).

*Example:* CCFP1's case (GG•ρ = 2.3, k = 11.2), r = 0.3, V = 1.2, 12 s:

| full push P₀ | as carried | with the tie |
|---|---|---|
| 8 scatter widths | about 24 s | about 3 s |
| 3 scatter widths | about 3 min | about 25 s |

After that her own smile falls with 12 s and her openness with 70 s. *(Rough: one direction, all ties of the pushed amounts kept, r assumed.)*

**So CCFP1's named fault is real for the length of the first column, and it is not a rest.** That is my reason for the tie. It costs 120 running numbers and nothing learned. It keeps the ordering: *today* is not pushed, and it is explained by a push in one way only, since the push is a known number times the strength (FP4, Claim 2).

**What Claim 3 leaves open**
1. *A held thing that hides.* "He is smiling behind a set mouth" foretells the still face perfectly. This story lives as long as such a thing usually lasts. When the thing should have ended, the smile should show, and it does not. *(Argued, not proved.)* It takes one usual stay.
2. *Covering small moves.* FP4's opening ends these in about ten seconds.
3. *Two pushes of opposite sign* at two lifetimes in the same direction, which cancel in his face while an ear hears only one of them. The form allows it. I know no reason why training would build it.
4. *Someone whose openness she no longer doubts.* If all people answered alike on all days, r would be zero and the cure would not exist.

**The price.** *Today* is remembered. If he was only lost in thought for two minutes, she expects less answer from him for a while. She still responds to every smile he does show, since her own answer G is untouched. I find that right and not regrettable.

**FP1's order of descent** would make "he can end it" exact in every window, for a second guess of about 2,230 running numbers. Claim 3 makes it exact at rest, for 120. I would not buy the order for this purpose.

### 3.4 Does the fit keep answers from holding too long?

**First layer: if she foretells people well, she lives as people do.** By FO1's Claim 1 her looks have exactly the law p∘, simplification included. Scores of successive looks add up. So:

> **Claim 4.** *Let her share of the score lie ε nat per recording above the best possible. Let her meet a man who answers as people in recordings do. Then for any event within the length of a recording, for example "both smile without a break for two minutes", its chance q among people and q̂ in her life obey*
>
> **q·ln(q/q̂) + (1 − q)·ln[(1 − q)/(1 − q̂)] ≤ ε.**

*Proof.* The two laws of the whole course differ only in her half. Their divergence is the sum of her excess scores, which is ε. Looking only at whether the event happened cannot increase it. ∎

At ε = 0, holds are as frequent and as long as in people, whatever gates, places and tanh do, and whatever common causes there were. So FP5's sentence "the hold itself is never scored" is not right. It is scored, look by look.

*Honest limit:* ε counts every error about thirty directions in some 2,400 windows. It will be many nats, and then the bound says nothing about one rare event. So one must ask whether *this* error is heard.

**Second layer: a wrong length is heard.** ln T changes with G by 2·ln cosh x\* / w² (the slope of B in G is ln cosh x\*, since x\* is a rest). A recording of N lifetimes that shows the smile gives G to within w²/(N·E t²) in variance. Both together:

> **Claim 5 (rough).** *A held smile that lasts R times too long costs, per recording in which it occurs,* **N·E[t²]·w²·(ln R)² / (8·ln² cosh x\*)** *nat.* ∎

*Example,* w = 1, four minutes (N = 20), R = 2: about 1.6 nat at G = 1.5 and 0.2 nat at G = 3. By FO4's rule of thumb training hears about 0.0001 nat per number and recording. The smile must be read through noise and among other lifetimes, which may take away a factor of ten or more, and there is still room. **So FP5's "cheap in the forecast and large in a life" is too dark for the weights shared by all.** For one *pair* it stays true: from one recording, ln T is known to about ±0.4 at G = 1.5 and ±1.1 at G = 3, a factor of three.

**Third layer: if the form is wrong.** CCFP2 showed that a straight fit has a product of answers below one. Two things remain when pushes are not straight.

> **Claim 6 (balance).** *Let x fade by α and be pushed by P, any function at all of both people, their places and gates. Let α be fitted by least squares to stationary courses. Then*
>
> **E[x·P] = (1 − α)·E[x²] − ½·E[(x′ − x)²].**

*Proof.* The fit makes x′ − αx − P uncorrelated with x, so E[xP] = E[xx′] − αE[x²]. Stationarity gives E[xx′] = E[x²] − ½E[(x′ − x)²]. ∎

*In words:* averaged over the evenings it learned from, pushes always hold up less than fading takes down, for every gate and every size of smile. For alike people it follows that a fitted hold at height x\* cannot stand unless real pairs are at times *above* x\* or out of step. No hold can be fitted at a height that people never pass together.

**But this does not forbid a false hold.** *Counterexample.* In every recording a level lies on both faces (the scene), with a bell-shaped spread over recordings. Each face adds noise of its own. There is no answering, and there are not two kinds of evening. Let the common part be 0.9 of the variance (total 1). Fit x′ = αx + β·tanh y. For a bell, E[y·tanh y] = E[1 − tanh² y] = 0.606 and E[tanh² y] = 0.394. The two normal equations are

> α + 0.606·0.9·β = 0.9, 0.606·0.9·α + 0.394·β = 0.606·0.9,

with the solution β = 0.56, α = 0.59. **Their sum is 1.16, above one,** so the fitted pair has two rests, at x\* = ±1.1. ∎ (With a common part of ½ the sum is 0.85, and there is no hold.) The reason is that tanh levels off for large smiles, so a fit that is right on average must be too steep in the middle. CCFP2's bound holds for the average slope and not for the slope at rest.

- *What it means:* a scene that lasts can be learned as answering. This is FQ4's question in its sharpest form. Slow amounts and *today* take part of the scene away, but nothing in the lines says that the two share it.
- *What softens it.* In the example the false hold is shallow and lasts far shorter than the scene it stands for. I found none that lasts longer than what it was learned from, and I have no proof that none exists. And a real man does not follow her G. If he does not truly answer, a too large G∘ alone holds nothing. **She becomes too easily moved, not too hard to leave.** Through her picture of him it could still hold, and there Claim 3 ends it.

**Fourth layer: beyond the recording.** After about three times 70 s, nothing in the pair knows how long it has already lasted. So in the lines a smile that has held for five minutes ends at the same rate for ever. People probably tire, but no recording of five minutes shows it. **Longer than the recordings, the length of a shared smile is form and not a finding.** This has to be written down.

**The verdict on the question.** *No, not as a law.* It is a law where the form is right and the evening is as long as a recording. I would add no bound on G: it would decide by hand how long two people may smile.

### 3.5 Exact fading, as far as it goes

CCFP3 proved: one amount, one fixed spread, distance exactly λ. Two limits were left: spreads react to looks, and shares carry differences on. Both come from following her *guess*. Follow *her* instead.

> **Claim 7.** *Fix her readings of him and leave 𝒯 out (nothing is simplified). Let small moves end by true strengths. Then two evenings that start differently in any way grow together in law: strengths, places, face and all later looks. The difference in her passing strengths, and in her 70 s face, falls by exactly λ in each window.*

*Proof.* By line (3) her state moves by its own law, and her look is drawn from it afterwards. **Without 𝒯 no symbol of her own look, spread or share stands in the recursion of her state.** So what looks teach her about herself cannot matter to what she is. Now go up the ordering, with the same chance in both evenings.
1. *Slow face and passing strengths:* pushed by nothing, or by deep ears, which read only him and her lasting strengths. κ does not reach them. So the pushes are equal and the difference is multiplied by λ.
2. *Places:* speeds read strengths and him. Their difference is at most a multiple of what is left from step 1, and its sum is finite. While strengths stay in a bounded range, to which they always return, every arrangement can be reached from every other with at least some fixed chance in a window. So the places of the two evenings can be made to meet. Once they have met, the chance that they never part again is a product of factors with a finite sum of defects, hence above zero, and it tends to one the later they meet. If they part, they meet again. Sooner or later they agree for good.
3. *Quick face:* its pushes read strengths, slow face, places and him. Once the places agree, what is left differs by something that sums up and is multiplied by λ.
4. *Looks* are drawn by D from the state. ∎

This covers what was open: all parts moving at once, moves that last, spreads that react, loudness. FP5's Sv² ≤ 4 is not needed for her. Neither is CCFP3's fixed spread. A course in which one arrangement is *drawn* and nothing is merged (FQ1) lives by the same unsimplified law, if turns read the state as it is. Then Claim 7 is its theorem with no exception. That speaks for the lot.

**What stands between this and the carried form**
- *𝒯.* It moves her so that the simplified guess stays true of her, and it reads her guess, which depends on her looks. Since 𝒢 keeps the overall mean of every amount, **the average difference still falls by exactly λ.** What 𝒯 could keep up is a difference in *shape*: how widely the evenings scatter, or which amount goes with which place. Its steps are some hundredths of a private width, and only while a turn is in doubt (FO1). I cannot rule out that they add up.
- *Small moves end by strengths as they have shown.* That is a reading of her own looks. The circle is: move, look, guess of the strength, end of the move. It does not touch her true strengths, so step 1 stands. It touches how long small moves last.

**The three tests**

| | Strengths, slow face | Places, quick face | Needs equal readings of him? |
|---|---|---|---|
| looks given | a lock is possible in *his* picture (τSv² > 4) | the carried limits | – |
| she lives, he does not answer | exactly λ (without 𝒯); on average λ (with it) | fade (without 𝒯) | **yes.** Where her readings differ because of her, Claim 3 says they cannot rest |
| both live | may hold, by §3.1 | may hold | what holds is *theirs* |

Claims 3 and 7 are proved separately. The join of the two, her state and her picture of him moving at the same time while he sits still, is open.

## 4. Training data and objective

**Data:** single Seamless Interaction recordings in 100 ms windows, both people in view. One of them, by lot, sits in her seat, with *today* and *this person* from the session's other recordings. **Objective:** CCFB2's equation in CCFD2's chained form, and nothing else:

$$
\mathcal L=\mathbb E\Big[-\sum_{r,j}\ln p\big(y^r_j\,\big|\,y^r_{<j},\,y^{\bar r}_{<j},\,\eta_E\big)\Big]
$$

**Why training would lead there**
- *G* is paid from the first windows, and the length of a hold with it (Claim 5).
- *g,* the opening by deep ears, is paid later, once strengths have a use (FP6). It is told apart from a larger G by one thing: after a warm minute the *same small* smile goes further. The pause of Claim 2 is where this shows inside one recording.
- *The cure of §3.3* rests on r, the spread of openness between days. It is paid wherever the unseated person answers more or less than usual, and that takes only the first minute of a recording. The tie itself is not trained. It is what the exact calculation keeps.
- *Never paid:* line (3), the marks, and everything beyond five minutes.

**Beyond a portrait and a slow graded state:** that the same small smile does more after a warm minute, and that he is foretold to answer less once he has not answered. A large gated graded state could learn both. Our reason for the form is that §3.3 and §3.5 can be said of it.

**What would training rather do?** Use G for a lasting scene (§3.4). That is the main danger.

**A real absence, in one sentence:** all ears are closed, so the shared smile ends, her openness fades by her own untrained clock, and nothing here teaches how fast.

**Removal (Principle 5).** *Deep rows of O at zero:* no shared smile survives a pause longer than some seconds. *His strength* today *taken as known:* she can go on smiling for ever at a strongly answering man who has stopped.

**What no training result could show, because this forbids it**

| Forbidden | Kind |
|---|---|
| that two people tire of a shared smile after ten minutes, or that it grows firmer | limit of the recordings, and form |
| that his not answering lowers *her* openness in a lasting way | law: *today* and *this person* of hers stand still |
| that she keeps believing in his answer against a still face for ever | law, by Claim 3, on purpose |
| that both smile for one shared reason | form, and the source of false holds |

## 5. How it differs

- **Attention** fed with its own output can also hold a tone. Nothing in it says whether the other could end it.
- **State-space models.** The skeleton of §3 is two leaky sums and two slow gates. *The operation represents nothing here that a gated one could not.* What it adds is that the gate on his side is a guess that does not fade, and Claim 3 rests on that.
- **Memory networks** would look up the last warm minute. Here only the openness it left is kept.
- **Nearest earlier designs.** FP5 (Claim 4 and the three tests), FP6 (deep ears), CCFP1 (ρ). New against them: whose depth counts, the pause, the missing rest, the balance with its counterexample, and fading without following the guess.

**Relatives outside, plainly.** Two people with inertia and a filling influence on each other, with several resting states, are the marriage models of Gottman, Murray and others ([a summary of the original model](https://researchportal.bath.ac.uk/en/publications/mathematics-of-marital-conflict-qualitative-dynamic-mathematical-/)). My search did not turn up the unequal case with a slow gate, which is weak evidence. That a good one-step fit does not ensure the right long-run behaviour is discussed for learned dynamics in general ([teacher forcing in switching models](https://arxiv.org/pdf/2604.25904)). That an integrating part in an estimator removes a standing error is standard control ([Pannocchia and Rawlings, record](https://arpi.unipi.it/handle/11568/77644)). *Possibly new, each small:* reading that last fact as "he can end it", Claim 6, and Claim 7's step from the guess to her.

## 6. Verdict

**Keep the lines.** Take the tie from reserve, for the strengths *today* only. Replace the known fault "a strong exchange can outlast him" by: *it can outlast him for seconds to some minutes, and it cannot rest, unless something hides his face.* Add to the named limits: *a lasting scene can be learned as answering,* and *beyond five minutes the length of a shared smile is form.*

**In plain words.** *A shared smile needs a run-up. Once it stands, both can look away for half a minute and find it again. How easily it comes depends mostly on the more reserved of the two. If he stops answering, she may go on for a little while, because she still expects him to. But his face keeps telling her that today he does not, and then she lets go.*

**Main doubt.** The times in §3.3 hang on r, on how much the same person's readiness to answer differs between days, and nobody has measured it here. If it is small, the cure is slow. And §3.1 to §3.3 follow one direction of the face, while real faces move in many.

**Open**
1. Can a fitted hold ever last longer than what it was learned from?
2. Claim 7 with 𝒯, and Claims 3 and 7 together.
3. The story "he smiles behind a set mouth" (§3.3, 1), by proof.
4. Whether the tie to *today* is enough, or whether the 2 s amounts need one too.

## Sources and what was read

**In full:** the common instructions, the FQ brief, problem-core-operation.md, Report 167, FP5, FP6, CCFP1, CCFP2, CCFP3. **In part:** brief.md (the goal, the principles and most of the foundations section), Report 166, FP4 §3, FO3 §3, FO1 (Claims 1 and 3), CCFB2 §1.3 (its place in the file, not the equation itself, which I take from FP5 and FP6), CCFD2 (its summary), single lines of FO4 and of seamless-interaction.md. **Not read:** FP1 to FP3, FO2, FO5, FO6, all other earlier designs, and the other files of this round.

**On the web:** four searches, summaries only. No paper was opened, so all outside sources are cited from extracts. One search for how long mutual smiles last in people found no figures. **From memory:** the escape time over a barrier, the loss of divergence by looking at one event, E[y·tanh y] and E[tanh² y] for a bell (0.606 and 0.394). **Taken over unchecked:** h\* and its three values (rechecked only at g = ½), CCFP1's K and ρ, FO4's rule of thumb, the running counts, the size of 𝒯's steps. **Assumed:** r = 0.3, V = 1.2, the sizes of pushes. **Rough:** Claims 2 and 5, all times.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
