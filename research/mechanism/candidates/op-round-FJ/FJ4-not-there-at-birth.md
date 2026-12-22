# FJ4: a condition that was not there at birth

Designer FJ4, round FJ, 2026-12-22. New fields: how cells commit to a fate; how bare ground is settled plant by plant. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The answer in short**

1. **Opening and closing is already in the lines.** A held place can lock a way against every look, or release it (§3.1). One part can even decide what the places of all the other parts *mean* (§3.2). No line is needed for that.
2. **"Not open yet" and "rarely reached" are different things, and can be told apart.** In the first, pushes come and fail. The sign is that the first wait is longer than the second, *in the same person* (§3.3).
3. **What is missing is a birth.** Today every table starts even. So a stranger may be, from the first moment, in conditions that nobody could have come to, and nothing he shows tells what he must have been through. She herself is drawn from the same even table (§3.4).
4. **The change:** everyone begins in one and the same arrangement. A person in a recording has been carried away from it by the same law for a learned time T₀. *This adds one learned number and no assignment.* The three lines stay.
5. **What can be new in her life** is an arrangement no recording holds, reached through openings that recordings do hold, each on its own (§3.5).

## 1. The operation

s = (s₁, …, s₄) is one place in each part. s′ is s with part p moved from place k to place i.

$$
\textbf{(1)}\quad \Lambda^r[s,s']=e^{\,\ell_{ki}}\sum_{\bar s}c^{\bar r}(\bar s)\;e^{\,L_{ki}\cdot\left(g^r\odot\, n_s\odot\,\nu_{\bar s}\odot\,[\,Q^{\top}\xi^{\bar r},\,1\,]\right)}
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t\,\sigma\Lambda^r}\odot D^r(y^r\,|\,y^r_-)^{\,a^r}\Big),\qquad z^r\leftarrow z^r+a^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ},\qquad y^\circ\sim D^\circ_{s^\circ}
$$

The forecast p(y^r | shown before) is the number that *norm* divides by when a = 1.

**What is new is only where line (2) starts.**

> **The start.** All of c^r lies on one arrangement, the *origin*, where every part is in its first place. For a person who arrives, line (2) then runs for a time **T₀** with nothing heard (a = 0, resting faces in ξ, σ = 1), for both people side by side. What results is the table at the first window.

- **The origin costs no number.** Before training the places of a part differ only by their random starts, so calling one of them "first" decides nothing about what it will be. That everybody begins *alike* is a law (§5).
- **T₀** is one number for all people. At the birth of training it is long against most of the spread speeds. If ℓ starts equal for each way and its way back, the table then starts nearly even, as today.
- **Nothing is drawn for the past.** It is a guess carried forward, not an invented history.
- **Count:** three equations, six assignments, 625 shares per person, one learned number more. The start uses line (2) as it stands.

**Marks.** *Heard:* a = 1. *Skipped,* in recordings only: a = 0 for the asked person, and the other still got the looks. *Lost while together:* a = 0, his resting face stands in ξ. *Absent:* the same, what she does is not heard by her table either, and σ is untrained (`own.time`). *The past* is a fourth case with a = 0. It ends before the first window.

## 2. What is learned

- **State:** per person 625 shares (*how sure*) and z with its evidence; for her also a place (*which*).
- **Inputs:** what each person shows in 100 ms, its 0.8 s summary ξ, the last look. **Outputs:** the chance of the next look; in living, her place and her look.
- **Parameters:** as in the brief (ℓ, L, Q, n, ν, D with μ and m, ψ, the starts of z), and T₀.
- **At birth of training,** as in the brief. No way starts locked. Doors have to be learned *by closing*. The slope of the loss in the logarithm of a speed is (moves seen) − (moves expected). An open way that nobody takes is therefore corrected in every window. A way that starts shut is corrected only by the rare move, and only if that move is noticed at all.

## 3. What can be shown by hand

### 3.1 A held place can lock one way against every look

Biologists call a cell *competent* when it can answer a signal. The same signal does nothing earlier or elsewhere. Often some factor has first opened what the signal needs.

**Claim.** One channel that hears only the constant can lock any chosen ways, and leave all others alone.
*Proof.* On this channel let L_ki = −B for the chosen ways and 0 for the rest. Let n = 0 at the opener's place and 1 at every other place. While the opener is not held, each chosen way is slower by e^{−B}, whatever is seen. While it is held, the factor is 1. If looks can speed the way at most by e^{X}, it stays slower than its ordinary speed whenever B > X. ∎ *Example:* B = 7 makes it about a thousand times slower.

- *Either of two openers is enough:* both have n = 0. *Both are needed:* two channels, one lock each.
- *Two locks are not one weaker lock.* With both on, nothing happens. With one released, still nothing.
- **It can be kept and yet not regained.** Let the opener leave after the way was taken. The place now stays for its own time, since only the way *in* is locked. Once left, it does not come back until the opener does. ∎ Two people who look alike and hold the same opener place now can thus differ by what they went through.
- **Commitment, by the field's own test.** A piece of tissue is called *specified* if it goes its way in neutral surroundings, and *determined* if it does so among other tissue as well. Here: the place lasts when the opener is gone and he is plain; the place lasts against his strongest look. Both can be read from trained speeds.

**The limit is size.** Each separate condition for opening needs a channel. There are three quiet ones with ties. Within a part, order costs nothing: if place 3 is entered only from place 2, place 2 is its opener.

### 3.2 One part can decide what the others mean

A cell's fates differ although the genome is the same, because a different part of it can be read. The factors n and m can do just this.

**Claim.** Let part 1 have two places, A and B. Then the places of parts 2 to 4 can have, under A and under B, unrelated looks, unrelated laws and unrelated effects on others.
*Proof.* Divide the channels, and the eight numbers of *where*, into two halves. Let n¹, ν¹ and m¹ be 1 on the first half and 0 on the second at A, and the reverse at B. Write μ²_i = (u_i, v_i) and L_ki = (L′_ki, L″_ki).
- Part 2 at place i adds (u_i, 0) to the centre under A and (0, v_i) under B.
- Its speeds have the exponent ℓ_ki + L′_ki·(…) under A and ℓ_ki + L″_ki·(…) under B. A quiet channel in each half lets the ordinary speeds differ too.
- What it lets through to others is n²_i on one half or on the other. The same holds for ν².

The u, v, L′ and L″ are free of each other. ∎

So *"the twenty places are the same for everyone" is true of their names only.* What place 3 of part 2 is depends on what else is held. The price is again size: two such worlds have half the channels each.

**One turn then re-means everything.** When part 1 turns, no other part moves, and yet all of them now stand for something else. Whether faces jump at that moment is left to training. If part 1 is locked until the others are at places with u_i = v_i, they do not.

### 3.3 Not open yet, or merely rare

| | A push of the right kind | After it has once been left |
|---|---|---|
| **rare** | works whenever it comes | comes back no quicker than the first time |
| **not open yet** | comes and fails, until something else is held | comes back quicker, as long as the opener stays |
| **new** (§3.5) | – | no recording holds it |

**Claim.** Suppose people differ in any way, but nobody changes. Then a first wait W₁ and a second wait W₂ for the same condition are equally often the longer one. With an opener, W₁ is more often longer.
*Proof.* If each person has a fixed speed λ, the two waits are independent draws with that λ. Mixing over λ leaves them exchangeable. Counting only people whose two waits both fit into the recording treats the two alike, so it keeps this. Now let an opener come at rate α and stay, and let the open way be taken at rate η. Then W₁ = X + Y and W₂ has the law of Y. The chance that W₂ > X + Y is ½·E[e^{−ηX}] = ½·α/(α + η). ∎

> P(W₁ > W₂) = 1 − ½·α/(α + η). *Example:* α = η/3 gives 7/8. If a share π of people have the opener at the start, it is 1 − ½·[π + (1 − π)α/(α + η)].

This holds in one life as a lean, not as a proof: 7 to 1 here, and near even when most doors are open already. *Two cautions.* Count the pushes that failed and not the seconds, since conversations warm up. And a wait that is not of the forgetful kind is cut at the start of the recording, which can make either one longer.

**Would the last look tell it?** No. The door does not show. Only that something came earlier, or that pushes failed, tells it.

### 3.4 Today nobody has a past

**Claim 1.** Start from the even table, and let the parts show in separate numbers, with m at one. Then someone's first look at part p tells nothing about his part q, even if by the learned law p can be entered only while q is held.
*Proof.* The even table is a product. A look that depends on p alone multiplies it by a function of s_p. It stays a product, and the share of q is unchanged. ∎

**Claim 2.** The even start contradicts the learned doors. If place i of p opens only at one of the five places of q, then four fifths of the starting share of i lies where the way in is locked. ∎ Some may rightly be there, because the opener has left. But the law says how many, and the start does not ask it.

Ecologists know communities that hold together once they exist and yet cannot be built up by adding species one at a time. An even start is a crowd of such cases.

**With a past.** *Example.* Half of all people hold the opener q. Those who do are at p in 60 % of cases, the others in 2 %. Someone is seen at p in the first second.

> The past says: he holds q with chance 0.30/0.31 = **0.97**. Today's operation says **0.5**.

So she knows which of his doors stand open before any of them is used. The tie between p and q is worth H(0.31) − ½[H(0.6) + H(0.02)] = 0.619 − 0.386 = **0.23 nat** for each person. That is an upper bound, reached only if q matters plainly later.

**Claim 3: a guess spread evenly is not an undecided person.** She is always *somewhere*. Drawn from the even table, she begins at one of 625 arrangements by lot, perhaps behind a locked way. Drawn from a stranger's table, she begins as somebody who has already become something. Only an arrangement *from which* the others are reached is a beginning. That is the origin with no past. ∎

*What this leaves to the operator:* whether she begins at the origin (T = 0, she becomes someone by living) or with a stranger's past. The form allows both. I do not decide it.

### 3.5 What a year can add

**What a year leaves in herself is small.** Her own numbers keep their start. So apart from her guess about him, his numbers and her guess about herself, a year leaves *which of 625 arrangements she is in*: log₂ 625 = **9.3 bits**. ∎ Dividing the table into other parts does not change this. Only a larger table does.

**New conditions come from joining learned openings.** Training sees places and channels, not every arrangement. Line (1) gives a definite law to an arrangement no recording holds. If one pair shows that A opens B, and another that B opens C, she can go from A to C.

*How much do recordings hold? (example)* About 43,000 person-recordings of some 240 s make 1.03·10⁷ s, or 119 days. A year with one hour a day is 365 hours, an eighth of that.
- A turn that comes **once in such a year** occurs about 8 times in the recordings, times the share of time in which people stand where it begins.
- **Two such turns in a row within one recording** are expected 43,000 · ½(1.8·10⁻⁴)² ≈ **0.0007** times.

> So the links can be in the data while the chain is in none of it. That is the exact sense in which a condition can be new here. The law it then follows is an *extension by the form*, checked by nothing.

Eight cases hardly stand out from misheard looks. For slow doors the recordings themselves are therefore weak teachers. The start is a second one.

### 3.6 What a crowd of adults can and cannot teach about becoming

Ecologists compare grounds of different ages to learn how one ground changes. Biologists do the same with cells caught at one moment. Weinreb and others (2018) show what such pictures leave open. The start has the same strength and the same limits.

- **It teaches ratios.** If a place is entered at rate α and left at β, a long past leaves the share α/(α + β). With 1,300 people at even shares, the logarithm of α/β is known to about 2/√1300 = 0.06, if the place shows plainly. Not one turn need be seen. ∎
- **It teaches which way people went from a place nobody holds any more.** If the origin is left for good in several directions, the shares of the fates are in the ratio of the speeds. ∎ Not how a look would have steered them.
- **It does not teach speed.** After a long past, only products such as T₀e^{ℓ} enter. The moves inside recordings must set the scale.
- **It does not teach the direction of a circle.** Let three places follow each other at rate a one way and b the other. The shares are ⅓ each, whatever a and b are. ∎ Where the ways form a tree, no net flow is possible, and the ratios fix everything but the scale.

## 4. Training data and objective

**Data.** Single Seamless Interaction recordings, both people, 100 ms windows, never joined in time. Each person in turn takes her place.

**Objective.** CCFB2's equation in CCFD2's chained form, nearly always in full view, with one question in twenty a short skip:

$$
\mathcal L=\mathbb E\Big[-\sum_j\log p\big(y^r_j\,\big|\,y^r_{<j},\ \Phi(c_{\text{start}}(T_0),z;\,x_{\setminus H})^r,\ \eta\big)\Big]
$$

Nothing is added, and no reward for holding or for becoming.

| Part | How it is paid | First use |
|---|---|---|
| a lock whose opener shows | by the square, once L on its channel is wide | *speaking* closes ways that looks open while listening |
| a lock whose opener is silent | by the fourth power, but doors are large effects | none of its own |
| **T₀** | from the first step, by how unevenly places are filled in the first windows | which plain conditions are common |
| ties at the start | once locks or ties exist | what shows first tells what does not show |
| slow ways | in the start, by the crowd; in the recording, by few moves | the usual share of a lasting place |

**What a door earns beyond a trait.** Two pushes come. A door is open with chance ½ at first and opens in between with chance ¼. An open door lets a push through half the time. "Fails, then works" has chance 0.1875, and "works, then fails" 0.125. No account by fixed differences between people can tell these two apart. It loses 0.1875·ln 1.2 − 0.125·ln 1.25 = **0.0063 nat** for each such pair of pushes. At ten pairs per recording that is some 2,700 nat in all, for a few dozen numbers. It pays, thinly.

**What T₀ earns.** At most 0.23 nat per person in the example, so some 300 nat over 1,300 people, for one number. This counts people and not recordings.

**Beyond a portrait and a slow graded state:** *that the same look did nothing before and does something now, because of something in between.* A portrait has no before. An added slow state shifts the answer to every look, also to none. A gated one can imitate the lock.

**What would training rather do?**
1. **Put the opening into z.** ψ reads the table and may write g. So it can learn "after this, he is moved more" as a change of *his numbers*. For him that works. **She would then lack the ability altogether,** because her g keeps its start, although the score was fine. *Remedy, already in the brief:* the questions that hold the asked person's numbers at their start. They are the ones that train *her* life, and there an opening can live only in places. They should hold the numbers through the whole recording. If the forecast loses much under them, openings sit in z.
2. **Call a door that stays open or shut for four minutes a trait** (FI3, Claim 4). It is one, for training. Only doors that turn within recordings are learned as doors. The rest comes through the start.
3. **Use the quiet channels for speech and turns.** Then doors are few, and that is a finding.

**A real absence, in one sentence.** The form says that doors stand as the held places leave them, and that she can go on becoming while he is away, at a speed (`own.time`) that nothing here teaches.

**Removal (Principle 5).** *T₀ and origin replaced by the even table:* the first look at one condition tells nothing about another, and slow shares are too even for minutes. *n at one on the quiet channels:* the first wait is no longer longer than the second.

## 5. What could no training result show, because this forbids it?

| Forbidden | Kind |
|---|---|
| that people begin differently | **law.** With a long past little of it is felt. FJ6's still part is its proper home |
| that the past held looks: here it is quiet | **law, and the weakest point.** Ways that only looks open are used too little in it. Drawing a past would lift this, and is not allowed |
| that some people's past is longer | size; one number |
| more than three separate quiet conditions for opening | size |
| that a way gets easier by being used | **law,** and for her the standing rule: that would be a changed law, not a changed state |
| that an opening lasts when no part keeps it | **law.** Every opening that outlasts its cause takes up a place |
| more than 625 conditions of one person | size |

## 6. What I tried and set aside

- **A mark for each place, open or shut, kept beside the table.** This is closest to the cell. It would lift the 9.3 bits. But an honest table over marks is 2²⁰ times larger. Kept as separate guesses, the marks would be read as guesses, and "open" would again be "half open". A part that serves as opener is the same thing inside the honest table.
- **A slow soil:** a number per channel that held places build up and that fades. That is g written by ψ. For him it exists already. For her the standing rule holds it still.
- **Blank places whose look and law are written by living.** For her this changes the law by which she is moved. For him it is possible, but nothing of hers could be moved by it, since ν for a blank place is shared. It belongs with FJ3.

## 7. How it differs

- **Attention.** What was seen earlier can change what a look does now, through a second layer. But nothing holds unless the past is kept, and there is no difference between "not yet" and "seldom".
- **State-space models.** Gated ones can lock. Their state is a graded sum with a start of its own, usually zero. It does not say what someone met today must have been through.
- **Memory networks** get new entries by writing. That is another sense of *new*: what is stored is new, not what can be held.
- **Nearest earlier designs.** The brief's own line has the locks. EF4 opened a new *cause* in a memory when nothing fitted. Its new cause has learned contents but no road to it, so nothing had to come first.
- **Close relatives.** That a chain starts at the resting law of its own moves is standard for hidden Markov models. Economists know the start of a course seen only in part as the *initial-conditions problem*. **What may be new,** in small steps: a finite past from one shared origin, so that the same law gives adults their ties and her a beginning; reading n and m as what makes places mean different things; the bound on what a year leaves; and the count that puts the links in the data and the chain outside it.

## 8. Verdict and open points

**Recommended:** the start, as one number, *after or together with* FJ6's still part. §§3.1 to 3.3 explain the present lines and need no change.

1. **The main doubt: traits look like doors.** If lively people both laugh and talk with their hands, the crowd shows the two together. The start can take that for "one opens the other". The false tie then works in her too. The still part would give traits a home first. Without it I would not add T₀.
2. **The past makes her quicker to judge a stranger.** 0.97 from one look is right only if the learned doors are right. This adds to FI4's fault and does not cure it.
3. **Nothing teaches the origin itself.** The longer the past, the less any recording says about where it began. If she begins there, her first days are mostly form. In each part, though, some adults will stand in the first place, and from them the ways out are learned.
4. Whether a slope through a long T₀ stays calm in training is open.
5. If nothing within recordings ever locks, all this is idle, and T₀ only says how common each place is.

## Sources and what was read

**In the repository, in full:** the common instructions, the FJ brief, problem-core-operation.md, Report 160, FI6, the critiques CCFI1, CCFI2 and CCFI3. **In part:** brief.md (Goal, Principles, part of the foundations section), Reports 154 to 159, EF4 (its first part), FI4 (its opening and §3.3), CCFB2 §1.3, CCFD2 §2.0, CCFE2 §2.0, CCFG2 §2.0, CCFH2 §2.0, seamless-interaction.md (search hits). **Not read:** FI1, FI2, FI3 and FI5, which I know through the critics; all other earlier designs; the other files of this round. A word search of rounds EZ to FI found no start with a past. It could miss other names.

**On the web.** Through a summary of the full text, not read line by line: [Weinreb and others 2018, limits of inference from snapshots](https://pmc.ncbi.nlm.nih.gov/articles/PMC5878004/). Search extracts only: [Connell and Slatyer 1977, on succession](https://www.journals.uchicago.edu/doi/10.1086/283241); [Iwafuchi-Doi and Zaret, on factors that open closed chromatin](https://pmc.ncbi.nlm.nih.gov/articles/PMC4265672); [Law and Morton 1996, on assembling communities](https://zendy.io/title/10.2307/2265500), and [a 2006 Oikos paper on communities that cannot be rebuilt one species at a time](https://schreiber.faculty.ucdavis.edu/wp-content/uploads/sites/568/2021/12/oikos2006.pdf); [hmmTMB, on the resting law as a start](https://arxiv.org/pdf/2211.14139); [a hidden Markov model of travel behaviour, on initial conditions](https://arxiv.org/pdf/1707.09133). **From memory:** the test of *specified* against *determined*, and the comparison of grounds of different ages. Five searches in all, so "may be new" is weak.

**Not checked:** the length of 240 s and the 1,300 people are round figures. The latter is taken from the critics. The number of pushes per recording is assumed.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
