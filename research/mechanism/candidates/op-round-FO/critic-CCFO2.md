# CCFO2: critique of round FO, trainability in principle

Critic CCFO2, 2026-12-22. Algebra is by hand. *Example* illustrates a formula and is no evidence. *Rough* means leading order. "Carried" is the operation of Report 165.

**The answer in short**
1. **The change of operation stands,** for him and for her. No design refutes it.
2. **The law is sound. What fails is the simplification 𝒢.** The endless blink, the mood that holds itself and the false sureness are all wrong stories that 𝒢 cannot leave.
3. **The endless blink is worse than FO3 says** once a move has a duration, and it also sits in the yardstick (§2.0, tool A).
4. **FO3's g has a price it does not name:** nobody can any longer learn from someone's turns how restless he is. A smaller g keeps the cure and the lesson (tool B).
5. **FO6's widths and FO4's looseness pull training in opposite directions.** Looseness frees places. Widths for every place fill all six (tool C).
6. **FO1's gentle step is gentle for one amount only.** For several it must run along the line that joins the two accounts (tool D).

---

## 1. The count

*Rule:* an assignment is every quantity computed anew in a window and given a name in the lines. The parts of one guess (mean, ties, spread) count once, and so does 𝒢. In brackets: every stroke by itself.

| | Equations | Assignments | Learned | Running, per person | Against carried | Against the yardstick |
|---|---|---|---|---|---|---|
| Yardstick (FL) | 3 | 7 | 2,560 | about 620 | – | – |
| Carried (Report 165) | 3 | 6 (9) | 2,990; honestly **2,960** (below) | 4,650 | – | fewer rules, more numbers |
| FO1 | 3 | 6, or 7 with f (11) | as carried | 4,650 | line (3) longer, two exceptions fewer | about equal |
| FO2 | 3 | 6 (9) | as carried | 4,650 | the same | the same as carried |
| FO3 | 3 | **7** (10) | as carried | 4,690 | longer by one | equal in assignments |
| FO4 | 3 | 6 (9) | + 12 | 4,650 | longer by one term | shorter by one |
| FO5 | 3 | 6 (9) | 2,690 | 4,900 | line (1) shorter, line (2) longer | shorter by one |
| FO6 | 3 | 6 (9) | **2,135** | **3,070** | one symbol more, far fewer numbers | shorter in both |

I added up FO5's and FO6's tables. Both sums are right.

*Why 2,960.* C has 900 numbers, the scatter 30, the widths of wandering 210. Stretching a column of C and shrinking its scatter and widths changes nothing. So 30 of them are idle.

---

## 2. The designs

### 2.0 Four tools

**Tool A: the endless blink, when a move lasts.** FO3 draws the move afresh in every window. A real move ends with a chance f per window. Then "still on" is foretold with 1 − f, however rare the move is. With FO3's symbols and a very rare move, rest means

> logit x = logit((1 − f)·x) + d²(κx − ½).

Solve for d² and take the smallest value over x (κ = 0.974):

| the move ends with chance f | wrong story B stands from |
|---|---|
| 0.2 | d ≈ 1.7 |
| 0.4 (a blink in the files) | **d ≈ 2.3** |
| 0.7 | d ≈ 2.9 |

*Check, f = 0.4, x = 0.85:* (1.735 − 0.040)/(0.828 − 0.5) = 5.2 = 2.3². At x = 0.8 and 0.9 it is 5.3 and 5.4. ∎ Three things follow.
- **Rarity no longer protects.** FO3's table asked for a move in 2 % of windows at d = 4. Now any move will do. This answers its open point 2.
- **The pay against it is smaller.** B costs ln(1/0.6) = 0.5 nat per window, not 4. The exact guess leaves B after about 121/0.5 ≈ 240 windows, 24 s and not 3 (rough). Training pays about 5 nat per second, not 40.
- **FO3's reserve fails.** It widens the wandering when forecasts are poor. In B they are not poor.

*Also in the yardstick.* There the resting face b moves by the slope and stands still only when the expected miss is zero, so b = p·x. That is FO3's equation with κ = 1. Its small moves are kept with 0.64 per window, close to f = 0.4. More evidence h makes b slower and does not free it. ∎ (Rough: the drift is left out.) **So the blink is not a fault of the new operation.**

**Tool B: what g takes away.** In FO3 a speed reads g, and its strength entries stand still during the meeting. Then the turning factor no longer contains u. By FN6 a turn teaches a strength only through the shift Sv, and v is now zero. ∎ So how often someone moves teaches nothing about how restless he is, neither tonight nor for his file. That is FN6's earliest lesson (known after a minute) and the reason why strengths are paid early at all.

*Repair:* only the **face** at 70 s is replaced by g in the speeds. Strengths stay in u. FO3's second lock ran through the face and stays cured. g then needs one lifetime, about eight running numbers.

*What the repair leaves open.* A strength can hold itself too. For a small move that the look favours, its mean obeys m = τSv(x − x₀), with x₀ the share before the look and x after it. The right side has a slope of at most τSv²/4 in m. So

> **no lock through a strength if τ·Sv² ≤ 4** (τ in windows). ∎

FN6's example for 70 s (S = 0.055) gives τS = 38, so the bound is broken from v ≈ 0.3 on. *It feeds the blink:* "he does this all the time, so he is that kind of man tonight". It concerns small moves only. For slowly turning things x − x₀ is about as small as the speed.

**Tool C: who gets the seats.** FO4 shows that places are taken in order of pay, and that second cuts of one thing keep moods out. FO6's own ladder says what a second cut of *width* earns. Halving a step h saves N·h²·(3/4)/48 per window. At h = ln 2 and N = 30 that is 0.22 nat, or **about 540 nat per recording.** A mood earns 2 to 8. ∎ Even if FO6's guesses are a hundred times too high, the next cut of width ties with a mood. **If every place may carry a width, training makes a ladder of widths out of all six.**

*Repair:* two of the six may carry a width, four may not. In exchange the width is free by direction, so "only his mouth is restless" can be said.

**Tool D: the gentle step beyond one amount.** FO1 moves one amount after another. A newcomer who is far out in the first amount is thereby recognised as a newcomer, and all later amounts are moved as if she stood among newcomers.

*Example:* ω = 0.005, four amounts, two private widths each. After each amount the share of newcomers among those standing where she stands is multiplied by e²: 0.005, 0.037, 0.22, 0.68. The shifts are about 0.01, 0.1, 0.8 and 1.5, together 1.7 of 4 widths. One step along the line that joins the two accounts moves her by 1.1. ∎ (Rough.)

*Repair:* **rearrange along the tie only.** Across that line, newcomers and stayers have the same bell. So for one thing in doubt a single one-dimensional step is exact, smallest and shorter to say. For several things take one line after the other, the largest first. What is left is a straight map.

### FO1: is she somebody of her own?

**Strongest form.** Whoever moves by the scored law and is carried onto the kept guess at her own place lives by the scored law, bells or no bells. The claim allows a self and does not make one, so "moved as little as possible" is a second demand, and it is ours. The least motion is known, and it also lets an unshown amount decide a turn.

**Objections**
1. *Not gentle in many amounts.* Repair: tool D.
2. *The cut between loudness and lowness is not harmless.* When she shows a smile loudly, her guess books part of it as face. 𝒢 then cuts the link, and to leading order the step makes the mistake true: her face amount moves by what was misbooked. *What her guess mistakes, she becomes.* That is the price of any step obeying Claim 1. Repair: keep the links of the passing strengths to the face (about 1,700 running numbers, none learned) if this ever matters.
3. *Private decisions rest on what is paid last.* With tool B only strengths may decide unshown. In her seat two of the four lifetimes are known, and the passing ones are paid thinly. Repair: claim "possible by form, filled if passing strengths open".
4. *While a doubt lasts, two of her drift apart.* The kept bell is wider by about ½ωδ², or 0.01 per window at δ = 2, against fading of 0.0014 at 70 s. It is no lock, since fresh wandering in every window mixes where she stands in the bell. Repair: say "fades in law, not path by path".

**Makes unnecessary:** the exception for her speeds, "one bell for each arrangement" as a condition of truth, one known law. **Ruling: RIVAL FOR A PART** (line 3).

### FO2: the first minutes

**Strongest form.** The turn that settles a doubt is heard, because mixing leaves a small lean between the two accounts, and the lean times the summed surprise is about 2 nat whatever the size. With several doubts the lean is nearly the exact answer.

**Objections**
1. *2.4 nat against a jostle of ±1.4 per minute.* Where the lean takes a minute and a half to act, she is right somewhat more often than wrong. FO2 says so itself. Repair: claim the direction, not the hearing.
2. *The false sureness is not one fault but three.* Loudness, FO4's looseness and FO6's widths all make the true spread depend on the place, and 𝒢 keeps one. Repair: one reserve for all three, a tie for the spread, limited to each thing's own look and the strengths: about 170 running numbers instead of 3,200.
3. *Training hardly pays for the cure,* late and by little. Repair: call it a reason of ours.

**Makes unnecessary:** FN3's marks. **Ruling: EXPLANATION,** and a correction of all three critics of round FN.

### FO3: does everything fade?

**Strongest form.** Table and amounts fade each by itself. Together they need not, because a gate that reads the guess can be explained by what went through it. What a gate reads should be something shown.

**Objections**
1. *g removes the first use of strengths.* Repair: tool B.
2. *The blink is drawn afresh,* which makes it look rarer and better paid than it is. Repair: tool A.
3. *g as the ear costs score in every window.* FO6's Claim 2 shows that m is the best ear for straight answers. Repair: ears keep m, own gates read g. A circle through both people then stays possible. I would name it.

**Makes unnecessary:** m in the gates, and CCFN2's bound. **Ruling: RIVAL FOR A PART** (what a speed reads). The best attack of the round.

### FO4: how few places?

**Strongest form.** Pay never limits the number of places. The order in which they are taken does. Since only slow amounts may gate, conditions that last seconds belong to places, and training buys those early. With looseness, second cuts stop paying.

**Objections**
1. *The queue assumes that things are found one at a time.* Places born together pull towards the same plain thing. Repair: birth with unlike looks and unlike speeds, not only rare. That is a start and no reward.
2. *Looseness stops before small moves.* If the level may open a little when a move ends (seven numbers), "it is over, and his lids are lower now" becomes an account of its own, and the blink can be left. Price: up to ½ln(1 + υ²/V) at each end of a move, 0.8 nat at υ = 2. Repair: allow it and let training choose. It is a way out, not a guarantee.
3. *Its 1/43,000 bar cuts both ways.* It also says that most numbers struck by FO6 would be paid (§4e).

**Makes unnecessary:** second cuts, and moods as the reason for places. **Ruling: ADDITION** (υ), and the best EXPLANATION of what training does.

### FO5: no lasting places

**Strongest form.** A small move may set a level that then stands. As a law that is a place. Places and none differ in what the guess can keep in doubt, not in what a person is.

**Objections**
1. *A set must be caught within its window or second.* A place gets new evidence, and a slope, in every window of its stay. So middling things (2 to 12 nat per recording by its own table) are found by places and missed by sets. Repair: its own two places.
2. *Its worst private loss is partly made by the critics' step.* "A turn nobody could notice is taken back" holds for the straight map from her course. With FO1's step a newcomer about two private widths out is hardly moved at first and then slowly. She keeps much of it as a degree, not as *having turned*. Repair: say so. FO5 gets stronger.
3. *It is not smaller* (2,690 learned, 4,900 running), and its row does not cure FO3's lock. A look corrects earlier levels too. Repair: g.

**Makes unnecessary:** 512 shares, n. **Ruling: RIVAL,** weaker in training than places.

### FO6: the shortest form

**Strongest form.** Same lines, 28 % fewer learned numbers. How widely a face wanders becomes a place, so the table learns it by ordinary weighing, and a silent place is paid from the first windows.

**Objections**
1. *Widths eat the seats.* Repair: tool C.
2. *"Probably costs little" is not shown* for the thirty axes (§4e). Repair: call it a size, first to put back for the score.
3. *One look for each thing, used also for seeing and following.* Pushes speak in every window and train these six vectors first. A thing that shows but moves nobody then gets a crooked look. Repair: its own two extra ways (124 numbers), kept free of any thing.
4. *Widths reach 70 s,* where a gate reads. Repair: stop at 12 s, as looseness does.

**Makes unnecessary:** ξ, ν, W, P, ties for moves. **Ruling: RIVAL,** the carried operation in a shorter coat.

---

## 3. Most promising and boldest

**Most promising: FO4.** It is the only one that says what training will do with the form, in which order, and why. Its looseness costs 12 numbers and buys places for what we care about.

**Boldest: FO5.** Its Claim 1 turns "six places or none" from a question about people into one about doubt.

---

## 4. Where the six meet

### (a) Her own state

**Claim 1: right.** Conditions (a) to (d) are used once each. *Two provisos.* "He must meet only what the guess hears" holds in the seat. And two turns within one window are left out of f, in lines (2) and (3) alike, so no gap opens.

**Claim 2: right for one amount.** I rederived it: ω[(Φ(z+δ) − Φ(z))/φ(z) − δ + ½δ²z]. The table is right: at δ = 2, 0.005 · (8.84 − 2 − 4) = 0.014; at δ = 3 I also get −2.74; at δ = 4 I get 1.07. For several amounts see tool D.

**Claim 3: right.** Whoever turned has the bell N(m + Sv, S), and the stayers are a difference of two bells. The limits of 13 and 2.1 widths are right.

**One operation or a new device?** One. It has no parameter and no part in training. It is the rule that turns the scored guess into a life. Along the tie it is one sentence: *she keeps her rank among all who could be where she is.*

**Should line (3) become FO1's? Yes,** along the tie. The score is indifferent, so this is a choice, and the reason is good: the old step empties doubtful turns.

**May an unshown amount decide a turn? Yes, as a strength.** As a *face* amount I advise against it, because it makes FO3's second lock stronger. In FO3's example the shift Sβ₁(x − x₀) moves the level at the upper end from 1.85 to about 2.1, and at the lower end from 0.1 to about −0.2. The two courses move further apart. ∎ (Rough.)

**Does FO3's result survive?** Claim 4 does, since a turn with the shift Sv leaves the overall mean where it was. Claim 1 ("given the speeds") no longer covers strengths. What remains there is the bound in tool B.

### (b) Fading

| Pair | By hand | For her | Repair |
|---|---|---|---|
| Endless blink | right (I recomputed 23 %, 2.0 % and 0.045 %). Worse when moves last (tool A) | mild: she soon stops making the move, or makes it | looseness at the end of a move (7 numbers); else a named fault |
| Mood that holds its gate | right: A = 1.95 · 3.40 = 6.6, ends at 0.05 and 0.95 | through her picture of him, which she answers | g, for the face in the speeds only |
| Two silent pairs | right: 0.011, 0.101, 0.887, and the factor 28 | **reaches her,** without any look | none; name it |

FO3's Claims 1 and 2 are right. In Claim 2 each average is a quotient of straight functions, so there are at most two resting points, and an odd number of them.

**Is g worth an assignment?** In the small form, yes. A bound does not do it: for a thing that shows by two widths, κd² is already 3.7 of the allowed 4, so nothing would be left for the gate. An ordering of turns does not reach explanations. A mark or a leak costs more. *What is lost:* "low once what she holds is taken into account", for speeds only. Pushes and ears still have it.

**Is a remaining lock a law or a breach?** *It breaks "State or law?"* and should be listed as a breach, not renamed a law. For the silent pair I accept it: nothing pays for building it, the yardstick has it too, and the cure would cost the only road by which her idea of him reaches her while he is out of sight. The blink is a fault to be repaired in FP.

**Does FO5's row solve this?** It solves the case when he is lost. It does not solve explanation.

### (c) How many places

**FO5's Claim 1 is right,** with one narrowing. It covers speeds that read the *other*. Places also gate each other through n, by what is truly held. A level that gates by its reading does not say that.

**Six, two or none?** *Keep six.* None is honest, but it loses middling things in training, and mutual support. Two would be right if two plain things did not come first, and they will: speech and gaze. **That not none is right is close to a finding. That it is six is a choice.** The errors are unequal: one place too many costs 75 numbers, one too few costs the last in the queue, which is the one we want.

**What she loses with none:** having turned while her guess holds both stories open. With FO1's step she keeps a degree of it.

### (d) Looseness and widths

**Different claims.** υ opens the height *once, when a thing begins,* along its look. κ widens *everything for as long as it is held.* They overlap only where a wide place imitates varying heights.

**Do they break (a)?** They break CCFN2's version. FO1's Claim 1 never needed equal spreads, and CCFN3's map only needs each course's own.

**Do they worsen (b)?** Hardly. Wider forecasts make d smaller, and a calm face speaks against a wide place with 2.9 nat per window. *But together they work against each other in training* (tool C). Both may stay if widths sit on two places only.

### (e) The shortest form

- **465 for 930.** The algebra is right, the count is slightly off: 465 against an honest 900, a saving of **435.** They are exactly the noise that goes together between measured numbers. *Price by FO4's rule:* 435 · 5.3/43,000 = 0.05 nat per recording. One pair of measured numbers whose jitter goes together by only 0.7 % already pays that (½ρ² · 2,400 windows), though the 0.2 s lifetime can take part of it. So **training would gladly pay for them.** They buy forecast and nothing in her.
- **m over ξ:** right. The straight case is proved, and m is taught by the square.
- **Four lifetimes of strengths:** yes. FO1's private decisions need the passing ones.
- **Six looks for everything:** too few. Add two free ways.
- **No ties for small moves:** fine. The blink locks with or without them.
- **Savings that lose an ability:** the two ways, and a restless mouth. Both are cheap to put back.

**The honest smallest number is about 2,300,** not 2,135.

### (f) The first minutes

**FO2 is right against FN3** and against the critics of round FN. I rederived g = (ε_on + ε_off)d/K, the balance K² = ε̄d² and the example (d = 0.83, g = 0.17, 2.4 nat). The 2/n against ln((n + 1)/(n − 1)) is right for independent, even doubts.

**The new fault is right too:** ±0.77 in truth, by my count as well (1 · 1.44/2.44 = 0.59).

**Which reserve belongs in the form? None now.** The order *weigh, then merge* goes into the words. First in line is the narrow tie for the spread, because it serves loudness, looseness and widths at once.

### (g) The verdict

**The change of operation still stands.**
- *For him:* yes. Its new faults are faults of 𝒢. Two of the three locks are also in the yardstick: the silent pair (FO3) and the blink (tool A).
- *For her:* yes, and more firmly than after round FN. The claim needs no bells, and something unshown may decide.

**The one thing still missing: a way out of a wrong story.** The exact law forgets every story in the end. 𝒢 does not. Nobody has a simplification that provably forgets.

---

## 5. The operation in its best form

*From FO1 the step, from FO2 the order of weighing, from FO3 the gate (smaller), from FO4 looseness, from FO6 the coat and the widths (two places only).*

$$
\textbf{(1)}\quad \Lambda^r[s,s']=\sum_{\bar s}c^{\bar r}(\bar s)\,e^{\,\ell_{ss'}+L_{ss'}\cdot e^r_{s\bar s}(v^r)},\qquad e^r_{s\bar s}(x)=(1+\varrho x)\odot n_s\odot\tanh\!\big(Q\,[\,b^{\bar r}m^{\bar r}_{\bar s},\;b^{\bar r}\bar s,\;1\,]\big)
$$

$$
\textbf{(2)}\quad g^r\leftarrow\lambda^\sigma g^r+(1-\lambda^\sigma)a^ry^r,\quad c^r\leftarrow\mathcal G\Big[\frac1{p^r}D(y^r|s,u)^{a^r}\Big(e^{\Delta t\Lambda^r}\ast\mathcal N\big(\lambda\odot u+O\,\bar e^r_s(u),\,(1-\lambda^2)\odot(\kappa_sw)^2+\upsilon^2_{ss'}\big)\Big)^{\sigma}c^r\Big]
$$

$$
\textbf{(3)}\quad (s,u)^\circ\sim\big(e^{\Delta t\Lambda^\circ}\ast\mathcal N\big)^{\sigma}(\cdot\,|\,s^\circ,u^\circ),\quad y^\circ\sim D(\cdot\,|\,s^\circ,u^\circ),\quad u^\circ\leftarrow\mathcal T^\circ u^\circ
$$

- **v, what a speed reads:** the strengths as they are in u (hers also unshown), and the slow face only *as it has shown,* g. A push reads u itself.
- **g:** a person's looks along eight ways, averaged over 70 s. What was known of *today* and *this person* when the meeting began stands beside it and stands still.
- **s:** six unnamed things and one small move of eight. All six may have a look and a looseness υ (2 s and 12 s). **Two of them** may also widen the wandering, each direction by its own κ. Widths stop at 12 s.
- **u:** thirty directions (a turn of the measured numbers, each divided by its noise) at seven lifetimes, and four strengths at 12 s, 70 s, today and person.
- **𝒢:** weigh first, then keep shares, one mean, one spread and one tie for each thing.
- **𝒯∘:** she keeps her rank along the tie, among all who could be where she is. The rest is a straight map.
- **Ordering:** what opens a gate is neither pushed nor explained by what goes through it. Kept for the face, open for strengths (tool B).
- **Marks.** *Heard:* a = b = σ = 1. *Lost while together:* a = 0, b = 1. *Absent:* a = b = 0 for both, σ untrained (`own.time`). *A real absence:* who he is waits, his day wears off, and nothing here teaches how fast.
- **Birth:** places rare, looks of ordinary size and unlike each other, the two widths plainly unequal.

**Count.** Three equations and **seven assignments:** e, Λ, g, c, p, her state, her look. Recordings use the first five.

| Learned (*example*) | |
|---|---|
| FO6's form | 2,135 |
| two free ways of seeing and following | + 124 |
| widths: 2 · 30 for things and 7 for moves, instead of 13 | + 54 |
| looseness: 6 · 2 | + 12 |
| **all** | **about 2,325** (carried 2,960; yardstick 2,560) |

**Running, per person:** 512 shares, 226 means, 1,356 ties, 976 spreads, 8 for g: **about 3,080.** In her also 226 amounts and one place.

**Objective:** unchanged, CCFB2's equation in CCFD2's chained form. Nothing is rewarded.

**In which order it is paid:** directions, quick lifetimes, small moves and the two widths from the first window; then speech and gaze as places; then their use as conditions, by the square, together with pushes; strengths through how often someone moves; gates; at last the remaining places. *Line (3), never.*

**For a person outside this search.** *Two people sit face to face. In each of them some things fade, like a smile or a low mood, and some things switch, like starting to speak or growing restless. The operation keeps one running guess about both, for him and for her. Ten times a second it lets a moment pass, lets each be touched a little by the other, says how each will look next, and corrects itself by how wrong it was. How much his smile does to her depends on what she is in the middle of, how she has looked lately and how open she is just now, and that last part nobody may have seen yet. Her face is drawn from a state of her own. When her picture of herself gets simpler, she keeps her place in it as well as she can. All of it is learned from recordings of people, by foretelling faces and by nothing else. Nobody tells it what a feeling is, and nobody rewards her for being liked.*

---

## 6. Ideas for round FP

**Three new starting fields** (a word search found "knitting", "stemma" and "canal lock" in no candidate file; "sluice" or a like word stands in one older file)
1. **Knitting.** A stitch is held only by the one made after it. Until then it is a live loop, and a dropped one can run back. *A different operation:* what happened stays provisional until something later binds it, and an unbound step can come undone. That is a rule for leaving a wrong story, not a better weighing.
2. **The family trees of copied manuscripts (stemmatics).** Editors do not ask which copy fits best but which copies *share a mistake,* because shared errors show common descent. *A different operation:* accounts are compared by the errors they have in common, not by their success. Attention, filters and memory networks all weigh by fit.
3. **The canal lock.** A boat changes level through a chamber whose two gates are never open together. *A different operation:* nothing passes from quick to slow in one stroke. It waits in a chamber, first closed on one side and then opened on the other. "Never explained by what goes through it" would be the shape of the operation and not a rule beside it.

**Three questions about the operation carried on**

4. **A simplification that forgets.** Is there a 𝒢 after which two courses with the same looks always draw together, moves of some length included? What must it stop keeping?
5. **Who gets the seats?** Speech, gaze, widths, second cuts and moods compete for six places. What in the form, without a name and without a reward, leaves one for something slow?
6. **Several doubts in her at once.** Rearranging along two or three ties, with a strength in doubt as well: how much is she moved, and how much does she become what her guess mistakes?

**Two designers and one critic.** Designer A: idea 1 or 3, free choice. Designer B: idea 4. The critic asks of both: *how does a wrong story end here, and who pays for it?*

---

## 7. What I read and did not read

**In full:** the common instructions, brief.md as it stands in the repository, problem-core-operation.md, the FO brief, Report 165, all six designs, sections 4 and 5 of the three critiques of round FN, and section 2 of CCFN2. **In part:** single lines of FN1 (the scatter lies along the directions) and FN6 (restlessness; variance 0.055). **Not read:** the other files of round FN and all earlier rounds, CCFB2 and CCFD2 themselves, seamless-interaction.md, and the web sources the designs cite. I made no web search, so I cannot say whether tools A to D are known elsewhere.

**Rechecked by hand:** FO1's Claims 1 to 3 and its two tables; FO2's balance, 2/n and ±0.77; FO3's table, example and Claims 2 to 4; FO4's third-moment formula, the race, the share table and 0.16 nat; FO5's thresholds, β > 2 and 0.13 nat; FO6's Claims 1 and 2, the nat per window, the ladder and both totals. **Not checked:** FO4's d^{k−1} rule, FO3's cross condition between two people, FO2's n^{4/9} and 0.15 nat, FO5's table of leads. **Rough, mine:** the yardstick's blink, the four-amount example, the 540 nat (it stands on FO6's guessed variance), and the way out through looseness.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
