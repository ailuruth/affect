# FM2: load and giving way

Designer FM2, round FM, 2026-12-22. Field: bundles of fibres that share a load. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The idea.** In a bundle, whoever lets go leaves more for those who stay. So how long something lasts is not written anywhere. It follows from *how many still carry it*. I take this as the whole state: a person has a fixed number of like units, and what they hold is **how many units are at each of a few places**. One learned curve per place says how readily a unit leaves when m of them are there.

**What comes out**
- **Lasting and sudden change do come from one curve.** *Example:* a lone unit leaves after 1 s, a full place stays more than half full for about ten minutes, and once it is half empty the matter is decided in 11 s. No long time was put in (§3.2).
- **What mends?** Nothing extra. A unit that has let go must be somewhere, and lone units do not stay long (§3.2).
- **The curve's direction decides between wandering and holding** (§3.3). That is one question where the present form has two homes.
- **Against FG3 (mutual support):** for equal parts there is *no difference at all*. FG3's own example is this operation with two places (§3.4). The difference begins at three places.
- **Main doubt:** a fixed total cannot hold many separate things. And from outside, a bundle that mends well looks just like a half with an ordinary speed (§3.5).

**My verdict:** a rival in form, with a shorter line (1). It is better at *how much* and weaker at *how many things*. I would not put it in place of the nine halves as it stands.

## 1. The operation

x = (x₀, x₁, …, x₄) says how many of a person's **eight units** are at each of five places, so Σ x_k = 8. Place 0 shows nothing. x − k + i is x after one unit has gone from k to i. ∘ is she or whoever sits in her seat, • is the other, r is either and r̄ the one opposite.

$$
\textbf{(1)}\quad \Lambda^r[x,\;x-k+i]=\varrho_k(x_k)\;e^{\,L_{ki}\cdot(g^r\odot[\,Q^{\top}\xi^{\bar r},\,1\,])}\sum_{\bar x}c^{\bar r}(\bar x)\,e^{\,V_{ki}\cdot\bar x}
$$

$$
\textbf{(2)}\quad c^r\leftarrow\frac{1}{p^r}\;c^r e^{\Delta t\,\sigma\Lambda^r}\odot D^r(y^r\,|\,y^r_-)^{\,a^r},\qquad z^\bullet\leftarrow z^\bullet+\frac{1}{h^\bullet}\odot\nabla_{z^\bullet}\ln p^\bullet
$$

$$
\textbf{(3)}\quad x^\circ\sim x^\circ e^{\Delta t\,\sigma\Lambda^\circ},\qquad y^\circ\sim D^\circ_{x^\circ}
$$

**Line (1) in words.** *How readily does a unit go from k to i now?* Three things are multiplied: how many are at k (**ϱ**), what the other has just shown (**L**, with this person's own g), and what the other is taken to hold (**V**, averaged over the guess, last). ϱ_k(0) = 0. The diagonal makes each row sum to zero.

**Lines (2) and (3)** are the present ones. D is the present D with one change: the centre of a look is C_x = b + P(l ⊙ Σ_{k≥1} x_k μ_k). A place shows as strongly as it is full.

**Count.** Three equations, **seven assignments**: Λ, c, p, z^•, her place, her look, and once between meetings his file. Recordings use the first four. This is no shorter in assignments than the present operation. Line (1) loses n and ν, D loses m, and the nine separate ordinary speeds become one curve for each place.

**Where the bundle is.** Let something at place k weigh W, and let m units carry it equally. If each lets go at the rate (W/m)^ρ, the place loses units at

> ϱ(m) = m·(W/m)^ρ = W^ρ · m^{1−ρ}.

So ρ = 0 means that units ignore each other and ϱ rises in a straight line. ρ = 1 is a flat curve. For ρ > 1 the curve falls: *the more who carry, the more seldom anyone lets go.* The table ϱ is free, and none of this is imposed. What he shows multiplies ϱ, which means that he puts load on or takes it off.

**Marks.** *Heard:* a = 1, σ = 1. *Lost while together,* or not measured: a = 0 and ξ = 0, so this look moves nobody and his numbers wait. *Absent:* the same, and her own acts are not heard by her table either. σ is then untrained (`own.time`). The form leaves one thing to a real absence: her units go on moving by the same curves, at a speed that no recording has taught.

**What a share means.** c says *how sure*. x says *how much*. Both stand in one state and cannot be confused. A best guess that grows surer is not a stronger holding.

## 2. What is learned

**State.** For each person, one share for each arrangement of eight units at five places. That is 12·11·10·9/24 = **495** shares, where the present table has 512. In living there are also her own arrangement and 48 numbers about him with their evidence. **Input:** both people's looks each 100 ms. **Output:** the chance of the next look.

| Learned | Size | Present |
|---|---|---|
| ϱ: five places, one to eight units | 40 | ℓ: 18 |
| L: twenty ways, eight look channels and the constant | 180 | 252 |
| Q | 256 | 256 |
| V: twenty ways, four places of the other | 80 | n, ν: 234 |
| μ; P | 32; 240 | 72; 240 |
| m | none | 72 |
| rest of D | 1,314 | 1,314 |
| starting leans | 4 | 9 |
| starts of z, and the between-meeting numbers | 86 | about 92 |
| **all** | **about 2,230** | **about 2,560** |

**At birth** every ϱ is *flat*. Units are then neither drawn together nor apart, and every arrangement is about equally likely. This matters. If units began by ignoring each other, with even directions, a given place would hold all eight only 5⁻⁸ of the time, about three in a million. The upper end of the curve would then never be taught. When flat, some place holds six or more for 5·(10+4+1)/495 = 15 % of the time.

**Eight units at four showing places is a choice of size.** Four units at eight showing places need the same 495 shares, but have 72 ways and so about 900 more numbers.

## 3. What can be shown by hand

### 3.1 The long run splits into *where to* and *how many*

**Claim 1.** *Let the looks and the guess about the other stand still. Write a_ki for everything in line (1) except ϱ, and let θ be where a single wandering unit would be found in the long run under a. Then the only rest of a person's table is*

> **w(x) ∝ Π_k θ_k^{x_k} / (ϱ_k(1)·ϱ_k(2)·…·ϱ_k(x_k)).**

*Proof.* Units leave x at the rate Σ_k ϱ_k(x_k)A_k, with A_k = Σ_i a_ki. Units arrive at x from x + k − i. There w is w(x)·θ_k ϱ_i(x_i)/(θ_i ϱ_k(x_k+1)), and the rate is ϱ_k(x_k+1)a_ki. The sum over k and i is w(x)·Σ_i (ϱ_i(x_i)/θ_i)·Σ_k θ_k a_ki, and Σ_k θ_k a_ki = θ_i A_i because θ is at rest. So as much comes as goes. Every arrangement can be reached from every other, so there is no second rest. ∎

This is Spitzer's old result for the *zero-range process.* It needs no balance between ways, so order and one-way rounds are allowed.

- **He decides where, the curves decide whether.** His looks act on θ, and ϱ says whether units gather.
- **A small steady lean counts once for every unit.** The odds of "all at A" to "all at B" hold (θ_A/θ_B)⁸. A lean of 10 % becomes 2.1.
- *Doubt stays honest.* With steady input no guess grows firm out of nothing. As in FG3, this does not cover two tables that nobody sees.
- *Her life has the law that was scored.* FG3 §3.1 applies word for word, since her rates read her own arrangement, what was shown, and a guess that depends only on what was shown.

### 3.2 Lasting, giving way and mending, from one curve

*Example, used throughout.* Two places A and B, eight units, ϱ(m) = 1/m per second at both. This is the bundle with ρ = 2. A lone unit leaves after one second.

*Weights at rest* for 8, 7, 6, 5, 4 units at A: 1, 1/8, 1/28, 1/56, 1/70. The mean time to go from x to x − 1 is (the weights of x and above) / (the weight of x · ϱ(x)):

| step | 8→7 | 7→6 | 6→5 | 5→4 | in all |
|---|---|---|---|---|---|
| seconds | 8 | 63 | 195 | 330 | **596** |

- **It lasts.** From full to half takes ten minutes on average. With ρ = 1 it is 10 s, and with ρ = 0 it is 0.8 s. The same lone unit, the same second.
- **It is decided quickly.** From four and four, either place is full after 2 + 4.2 + 3.4 + 1.5 = **11 s** on average. ∎
- **It mends by itself.** With seven at A, the next move is the stray's return seven times in eight.
- **Runs of different depth.** Start with one unit gone. The chance that things go further before A is whole again:

| gone in all | 2 | 3 | 4 | all 8 |
|---|---|---|---|---|
| chance | 1/8 | 1/29 | 1/64 | 1/128 |

*(The four steps down have the resistances 8, 56, 168, 280, and the next four the same in reverse, 1,024 in all.)* Each further unit is likelier to be lost than the one before: 1/8, then 0.28, then 0.45. That is a run. *It is not the field's law.* Fibre bundles with equal sharing show runs with a tail of power 5/2 (Hemmer and Hansen). Eight units cannot, and I claim no "runs of all sizes".

- **A push that lasts.** If something he does doubles the leaving from A, ten minutes become 4 + 17.5 + 29 + 27 = **78 s**, a factor of nearly eight for a push of two.
- **Almost counts, but briefly.** Two units gone means a chance of 1/16 to lose all, three 0.23, four ½. So a look that did not suffice leaves her easier to move. But the gap closes within seconds unless something keeps it open.
- **An ordinary speed remains, as I must say.** ϱ_k(1) is one. What disappears is a separate speed for *lasting*. At places with one common power law, a change of load rescales the clock and nothing else.

**Without mending** (what leaves does not come back) the same curve gives wear instead. The steps last 8, 7, …, 1 s, 36 s in all. Half the units are gone after 26 s and the rest follow in 10. The length is fairly regular: spread over mean is √204/36 = 0.40, against 1 for a half with a fixed speed. So **chance and near-punctuality are two ends of one learned thing,** depending on whether units come back.

### 3.3 Wandering or holding is the direction of the curve

**Claim 2.** *Let units pass between k and i while all else stands. If both curves rise, one split is likeliest and all others fall away from it. If both fall, only the two ends are likely.*
*Proof.* By Claim 1, w(x+1)·w(x−1)/w(x)² = [ϱ_k(x_k)/ϱ_k(x_k+1)]·[ϱ_i(x_i)/ϱ_i(x_i+1)]. This is below 1 everywhere if both rise, and above 1 everywhere if both fall. ∎

**Claim 3.** *If all curves are straight lines through zero, she is a graded state: with the looks and the other's guess given, the mean of x follows a linear equation.*
*Proof.* Then each unit moves alone by a_ki times the slope, whatever the others do. ∎

So everything this operation has beyond a slow graded state lies in how far ϱ is from a straight line, and it can be read there. *Wandering* is a rising curve and *mood* a falling one. Two of the four homes that all critics named become one question. The other two, resting face and day, do not: b and the file stay as they are, and so does ρ\* in D.

### 3.4 Against FG3, and against the present operation

**With equal parts, sharing is support.** FG3's four equal parts have these rates for one falling when 1, 2, 3, 4 stand: 0.27, 0.18, 0.09, 0.04. The rates for one rising when 1, 2, 3, 4 are down are the same four. That is exactly line (1) with two places, four units and ϱ = (0.27, 0.18, 0.09, 0.04) at both. ∎ FG3's curve is m·3^{1−m}, the bundle's is m^{1−ρ}. The table allows either. *Two places give every ladder there is,* since each step down and each step up has its own free number.

**Where they part**

| | FG3 | Here |
|---|---|---|
| what a part reads | *which* others stand | *how many* are with it |
| where a dropped part goes | nowhere, it is off | somewhere, and it counts there |
| what mends | help that must be learned | the total stays the same |
| an unequal partner in the arch | yes | no, units are alike |
| three or more rival holdings | each needs its own ties | one curve for each place |

**Which present things are contained?** *Let ϱ₀ be flat, and let places trade only with place 0. While place 0 is not empty, all places live independently.* For then the arrivals at k do not depend on the rest. ∎ *If also ϱ_k(2) is very large, place k is a half,* on or off, with its own two speeds. So up to four halves without ties are inside, as a limit. The fixed total can be learned away until the units run out.

**What the present operation can build of this.** Eight like halves on one counting channel (FL4 §3.2) make one ladder, nearly. That uses up the table, and nothing is left for a second place that receives what the first drops. So the ability is not forbidden there. It is too dear there.

### 3.5 What outsiders can see

This is the hard result against my own design. While A mends well, nearly every loss is repaired, so each serious try starts almost afresh. **The time until it gives way is then almost memoryless, exactly like a half that turns at 1/T.** The example's ten minutes can be given to a half with one number. Three things differ, and each is small or hidden:
- *Warnings.* Before it gives way, units go one by one. But one unit of eight changes the look by an eighth. If full and empty are three widths apart, that is 0.38 widths, or 0.02·0.38² = 0.003 nat per window by CCFL2's rule. It takes over half a minute to notice. *She* carries the warning in her place, but her picture of him hardly does.
- *Bunched against spaced pushes.* FG3's price for the same ability is 0.04 nat per double push.
- *Regular lengths,* which exist only where little is mended.

## 4. Training data and objective

**Data.** Single Seamless Interaction recordings of three to five minutes, with both people in view and never joined in time. One of the two, by lot, sits in her seat. As in the present operation, that person's numbers come from the other recordings of the session and stand still, and the role is given as known.

**Objective.** CCFB2's equation in CCFD2's chained form: forecast each next look of either person, score it, show it, go on.

$$
\mathcal L=-\,\mathbb E\sum_t\sum_r a^r_t\,\ln p^r_t\big(y^r_t\,\big|\,\text{everything shown before}\big)
$$

Nothing rewards holding or change.

**What is paid, in order**
1. *Looks at places,* from the first step. A place carries a graded level in up to eight steps, for which the present form needs two or three halves (cuts of 275, 105 and 36 nat, CCFK2). Small steps cost little: a move that can be placed only to within w windows costs ln w less (CCFL2), and here w is some hundred.
2. *L,* as soon as places show. Paid directly.
3. *The curves.* Since amounts show, ϱ is learned from visible amounts and has a slope from the flat start. Its first use is to say how a level wanders. A falling curve comes when something is seen mostly at two ends.
4. *Regular stays.* A length with a spread of 0.40 instead of 1 is worth roughly 1 − 0.5 = **0.5 nat for each stay** that ends in plain view (the entropy of the two shapes at equal mean, taking the first as bell-shaped). At thirty such stays that is about 15 nat per recording. Whether people's stays are this regular I do not know. Halves can do it too, at one half for each step.
5. *V and the long stays,* last. Ten-minute stays are taught by how rarely they end over many recordings, just as with ℓ. They are not proved by the quick moves inside, which hardly show.

**Beyond a portrait or a slow graded state:** by Claim 3, exactly what a bent curve adds, which is staying at an end and leaving it at once. *Would the last look tell it?* It tells the amount roughly. It does not tell whether that amount will stay.

**What training would rather do.** *Likely:* use the places for talking, gaze and slow tilts of the head. Then the fixed total bites. A tilt that rests in mid-range ties up four units all the time. Two of these leave nothing for a mood. Nine halves are crowded too, but one half's place is never another's. **This is my main doubt, and I have no price for it.** Eight showing places with four units help with separate things and make each holding coarser.

## 5. What could no result ever show, because this forbids it?

| | Kind |
|---|---|
| that two things are both held in full, if together they need more than eight units | **law**, the dearest one. A learned limit per place (ϱ_k large above m) softens it |
| that a third thing she holds makes her deaf to a look, unless it has taken the units | **law**. Repair: let V read her own x as well, for 80 more numbers and the same line. Claim 1 is then lost |
| that something held muffles how another shows (m) | **law**. C_x always lies between b and the eightfold looks of the places |
| that some units are stronger, or that what has once borne much will bear it again | **law**. Real bundles have both, since fibres differ. Here units are alike and keep no history |
| that a whole load jumps at once | form: one unit at a time, though many may follow within a window |
| that people differ in their curves | **law**, a pity. ϱ is shared, and only g differs. In living only his could move |
| that he adds something to her and not only moves what is there | **law** of the fixed total |
| that what she holds unshown moves him, except by what he takes her to hold | as at present |

## 6. The three questions

| | Present | Here |
|---|---|---|
| **What lasts, and why?** | each half has its speed, and ties may slow it | what many units carry. Long times come out of short ones |
| **What is in doubt, and how?** | which of 512 arrangements | which of 495, and amounts are part of it |
| **How does he reach her?** | by looks and by what he is taken to hold, gated by what she holds | by both, but only where she has units. The same look does something else once they have moved |

**What becomes unnecessary:** n, ν, m, the quiet channels, and separate speeds for lasting. **What does not:** b, z, his file, ρ\*, D.

## 7. How it differs from other operations

- **Attention** shares out a fixed total afresh at each moment. Here the total is also fixed, but what matters is where the units *were*. Two equal queries after different pasts find different arrangements.
- **State-space models.** By Claim 3 the straight-line case *is* one for her mean. For given looks the table itself always follows a linear equation before each look is heard, with 495 numbers and a structured matrix. A free matrix of that size could copy it. A graded state with few numbers has one rest under steady input if it is linear, and cannot stay at either of two ends.
- **Memory networks** look up what was stored. Nothing is stored or looked up here.
- **A large gated network** can imitate all of it. What it lacks is the exact doubt and curves that can be read.
- **Nearest earlier designs.** *EZ2* also divides a fixed total among unnamed places, as smooth amounts. There, what is held speeds conversion *towards* itself. Here it slows *leaving*, units are counted, and doubt about them is carried. EZ2's `free` setting, where outflow levels off as amounts grow, is the smooth form of a flat curve. *FA2* has fixed totals and leads that end by themselves, again without doubt. *FG3* is this operation where parts are equal (§3.4).
- **In the literature.** Line (1) without the other person is a *zero-range process* with learned rates. That units gather at one place when leaving slows with number is known there as *condensation*. In fibre bundles, Roy (2021) adds rejoining to a mean-field bundle and finds a lasting steady state above a critical strength of healing, and full breaking below it. Line (2) is exact filtering of a jump process. Networks that learn such processes exist (Seifner and Sánchez 2023). A short search found none with these rates used as a learned hidden state of two people. *New here is only the combination,* and the reading of ϱ's slope as wandering against holding.

**Removal (Principle 5).** Make every ϱ a straight line with the same ϱ_k(1). Nothing gathers then. Her looks become graded and wander, and nothing stays at an end.

## 8. Open

1. Do several slow graded looks use up the units? This decides the design, and needs data.
2. How large is the error in long times? Going from ρ = 1 to 2 multiplied the time by sixty. So an error of 0.1 in ρ is about half as much again.
3. Two tables that nobody sees may talk each other firm. FG3's bound (14t there) should be sharper here, since what gathers is moved more by faint pulls. I have not worked it out.
4. If only one thing is carried on, I would take the *curve*. In the present lines it is one group of like halves whose speeds read how many of them are on. That is an addition, not a rival.

## Sources and what was read

**In the repository, in full:** the common instructions, the FM brief, problem-core-operation.md, FG3. **In part:** brief.md (Goal, Principles, part of the foundations section), Report 163 and the start of 162, FL6 (to §4), section 4 and the ideas of CCFL1 to CCFL3, CCFL2 §2.0, the FG3 passages of CCFG1 to CCFG3, CCFG2 §2.0, CCFE2 §2.0, CCFB2 §1.3 (first part), CCFD2 §2.0 (first part), FL4 (to §3.3), EZ2 (to §2), FA2 (to §3.3). By search hits only: CCFK2, FG1, seamless-interaction.md. **Not read:** FL1 to FL3, FL5, all other designs, and the other FM files. A word search for fibre bundles found only CCFG1's mention of load-sharing in reliability and CCFL1's idea.

**On the web, search extracts only, no paper opened:** [Hemmer, Hansen and Pradhan, review of fibre bundles](https://arxiv.org/pdf/cond-mat/0602371); [Burst avalanches in solvable models of fibrous materials](https://arxiv.org/pdf/cond-mat/9703170); [Roy 2021, creep failure with healing](https://ar5iv.labs.arxiv.org/html/2101.04990); [Evans and Hanney 2005, the zero-range process](https://arxiv.org/abs/cond-mat/0501338); [Neural Markov Jump Processes](https://arxiv.org/pdf/2305.19744). **From memory:** the power law for the breaking rate, Spitzer's result (proved again above), and that gathering needs slowing departures. The searches were few, so "found none" is weak.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
