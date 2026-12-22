# FK1: what it means for a look to be held

Designer FK1, round FK, 2026-12-22. Builds on §4g of CCFJ1, CCFJ2 and CCFJ3, and on FI1. Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The answer in one sentence.** *While the place stands, nothing about a look, whatever one chooses to measure in it, may go together with the same or anything else in the look before by more than a fixed correlation ρ\*.*

**What comes out**
- **All three rules can be broken by hand** (§3.1). The pinned average lets a fidgety spell keep itself going. The floor lets a smile stay for about a hundred seconds. CCFJ3's stricter condition does *not* close the gap, as Report 161 hoped: its proof leaves out the widths of the kinds.
- **The sentence above is the loosest rule,** exactly so for any D that runs alike forwards and backwards (§3.2).
- **D can obey it by its form,** without a check or a penalty (§3.3). The lines stay as they are. The pinned average, the free odds and the special case "no last look" go.
- **The time cannot follow from the recordings.** Training always wants it longer (§3.4). It stays one choice, but it need not be a *second* one: ξ already says how long "just now" is.
- **The price is real** (§3.5). Gazes and tilted heads may outbid moods for the places. This is the main doubt.

## 1. The operation

The three lines are the brief's, unchanged.

$$
\textbf{(1)}\quad \Lambda^r[s,s']=e^{\,\ell_{ki}}\sum_{\bar s}c^{\bar r}(\bar s)\;e^{\,L_{ki}\cdot\left(g^r\odot\, n_s\odot\,\nu_{\bar s}\odot\,[\,Q^{\top}\xi^{\bar r},\,1\,]\right)}
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t\,\sigma\Lambda^r}\odot D^r(y^r\,|\,y^r_-)^{\,a^r}\Big),\qquad z^r\leftarrow z^r+a^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ},\qquad y^\circ\sim D^\circ_{s^\circ}
$$

**Six assignments,** as in the brief, and four in recordings. What changes is the table D.

**What D is now.** It describes *two looks in a row* at a held place, and foretells the second from the first. Two things are behind a look: a kind of small move j, and a smooth drift u. The look stands at C_s + B_j + e^{h_j}·G u.
- **The kind.** The next kind follows the last one by a learned table T. *But with the fixed chance q it is drawn afresh, from the place alone,* with odds φ = softmax(o + H a_s).
- **The drift.** Each direction u_k keeps the share κ_k of itself and gets fresh scatter for the rest. So κ_k ≤ ρ\*.
- **One number for both:** q = 1 − ρ\*². With ρ\* = 0.8, q is 0.36.

Nobody keeps the kind. D guesses it from the last look: if J_s is the law of two neighbouring looks and M_s the law of one, then **D_s(y | y₋) = J_s(y₋, y) / M_s(y₋).** All of this is sums of bells, so it is exact, also for a half-measured face.

**In words:** *she looks at the last face, says what small move that probably was, and lets it run on, but never for sure.*

Three things follow at once.
- **Without a last look, D is M_s.** No extra odds and no approximation are needed.
- **The average offset need not be taken out.** What the kinds add on average is Σ π_j B_j, with π the resting odds of the kinds at this place. That belongs to the place.
- **A kind that ends leaves nothing behind.** κ carries only the drift, not the offset of the last kind. §3.1 shows why this matters.

**Marks,** as in the brief. *Heard:* a = 1. *Lost while together,* or not measured: a = 0, his resting face stands in ξ, nothing is drawn, and D is M_s for the first look after it. *Absent:* the same, her table does not hear her own looks either, and σ is untrained (`own.time`). A share says *how sure* she is, a place *which*.

## 2. What is learned

With 30 measured numbers and eight kinds (*example* sizes):

| | Brief's D (CCFI2's count) | Here |
|---|---|---|
| each kind | 72: offset 30, width 1, odds 41 | 41: offset 30, width 1, odds 10 |
| T | – | 56 |
| scatter and carry-over | 495 | G 900, κ 30 |
| in all | about 1,070 | about 1,310 |

If one κ serves all directions, G is needed only as the scatter GGᵀ, and the total is about 850. I would keep a κ for each direction, because a jaw and a head do not move at one pace. *By hand:* a number whose true carry-over is 0.3, foretold with 0.6, costs ½ ln(1.00/0.91) = 0.047 nat per window, some 110 per recording. Places would be spent on that.

*Why a κ for each direction and not for each measured number?* Because the second would break the rule. Let number 1 have κ = 0.8, number 2 have κ = 0, and let them correlate at 0.6. Then number 1 less 0.6 times number 2 is, in the next window, fully settled by number 1 now: its variance is 1 − 0.36 = 0.64, and what is carried over has 0.8² = 0.64. ∎

**State:** the same 625 shares and the same z. The usual restlessness of a person enters φ beside the ninth number. In living none of D's shared numbers moves. The scatter keeps its floor.

## 3. What can be shown by hand

### 3.1 The three rules, broken

**The pinned average (CCFJ2).** Its Claim 1 is right: the *expected* deviation falls as κⁿ. But that is a statement about averages and about nothing else.

*Take one measured number with κ = 0,* one still kind, and four restless ones: two jump to +B and two to −B. One of each pair has odds that rise with x₋, the other odds that fall with it. The two jumps are equally likely at every x₋, so the average offset is always zero. The odds of any restless kind against the still one are 4e^{o}·cosh(αx₋). Let this be 1 to 1000 at x₋ = 0 and 400 to one at x₋ = ±B.

> A spell then begins once in 100 seconds and lasts 40. Nothing holds it, and no average has moved. ∎

The same can be done with *whether two numbers move together or apart.* Economists know the pattern: a series can be unforeseeable on average while its unrest feeds itself (ARCH models). There, too, long unrest has been traced to unseen shifts which the model did not hold as a state (Lamoureux and Lastrapes 1990). That is our case exactly.

**The floor (CCFJ1).** One kind is plain (no offset, only κ) and never falls below the share q.
- *It says a look that no place holds breaks off after about 1/q windows. That needs κ = 0.* With κ = 0.8 a plain window only takes the smile from Δ to 0.8Δ. The odds still read "smiling", and the holding kind pulls it up again.
- *Example,* q = 0.1, the odds turn at Δ/2, the holding kind leads back to Δ. From the usual height of about 0.9Δ three plain windows in a row are needed: 0.72, 0.58, 0.46. That happens about once in a thousand windows. **The smile lasts about 100 seconds, not one** (rough).
- Its *charge* stands: such a smile still costs −ln(1 − q) more per window than a held one. So the floor pays places, but does not keep its promise in living.
- *Where the fault lies:* κ carries the offset of the last kind along as if it were drift.

**The leash (CCFJ3).** It limits offsets and odds together, Σ β_iR_i/(4(ρ − κ_i)) ≤ 1. Its proof draws both courses "with the same scatter". But kinds also differ in **width**, and the condition does not see it.
- *Example.* All offsets are equal, so β = 0 and the condition holds for any odds. Besides the still kind there are eight, ten times as wide. For each of four numbers one listens for "far up" and one for "far down", beyond 3.5 still widths. By chance a still face sets this off with 4 × 0.00047 = 0.0019 per window. It stops only when all four numbers fall inside at once: 0.274⁴ = 0.0056.
> A restless spell begins about once a minute and lasts 18 seconds, on the leash. ∎

- *Repair:* add to β_i the largest difference between two widths in that number, times 0.8 (the mean size of a unit scatter). The proof then goes through.
- *It stays stricter than it must be.* A blink uses ln 22 = 3.1 of the 3.6 it allows. A second, independent move of the same kind on the mouth would be forbidden, though two independent things together forget no more slowly than the slower one.

So each rule limits something that can be *seen* to last (an average, a hold, a distance), and the rest escapes.

### 3.2 The loosest rule

Say that a feature f of the look *lasts* if knowing it now still tells something about the look n windows later. A rule that leaves no way round must speak of **every** feature. For one step the measure is an old one, the *maximal correlation* (Hirschfeld, Gebelein, Rényi): the largest correlation between any feature of one look and any feature of the next.

> **The rule.** At every held place, the maximal correlation of two looks in a row is at most ρ\*.

**It is enough.** Let D_s work on features with average zero under M_s: it turns f into "what is expected of f next". The rule says that this shrinks the spread of f to at most ρ\* of what it was. After n steps it is at most ρ\*ⁿ. So nothing in a look correlates with anything n windows later by more than ρ\*ⁿ. ∎ At 0.8, a tenth is left after one second, *of everything:* where the face is, how restless it is, what moves with what.

**It is the loosest, if D runs alike forwards and backwards.** Suppose D broke the rule. Then some feature f of unit spread would keep r > ρ\* of its spread in one step. For such a D the correlation of f with itself after 2m steps is the average of λ^{2m} over a spread of rates λ whose average square is r². An average of powers is never below the power of the average, so it is at least r^{2m}. That feature outlasts ρ\*ⁿ at every even n. ∎ *So the rule forbids nothing except what lasts.* For a D that does have a direction in time it is enough, but it may be a little stricter than needed.

**It treats jumps and drift alike.** For a two-valued move, the largest correlation is k − p (chance to stay "shut" less chance to turn "shut"), as in CCFJ2's Claim 2. For a bell with carry-over κ it is κ.

**It does not add up.** For two independent moves the features split into those of the first, those of the second, and products. They shrink by a, by b and by ab. The largest is the larger of a and b. ∎

**What it does not promise.** A face that is very rare *at this place* starts far away and takes longer: about ln(how rare)/ln(1/ρ\*) windows more. This is also what is wanted. When her place leaves a smile, the smile fades over about a second instead of being cut.

### 3.3 This D obeys, for every setting of its learned numbers

*Kinds.* Let P = qφ + (1 − q)T be the table of steps between kinds, and π its resting odds. For a feature f with average zero, the expected f next is a constant plus (1 − q)·Tf. Its spread is at most (1 − q)²·Σ π_i(Tf²)_i. And (1 − q)·πT = π − qφ, which is at most π. So the spread squared shrinks at least by 1 − q, and the correlation is at most √(1 − q) = ρ\*. ∎

*Drift.* Each direction has κ_k ≤ ρ\*, and the directions are independent. By §3.2 the largest counts.

*Both together* are independent, so again the larger. *The look* is made from the two, and a feature of the look is a feature of them. So J_s obeys. D_s is J_s read forwards, and M_s is its law of rest. ∎

**The holes of §3.1 are closed by one thing:** kind and drift are kept apart, and the kind is *guessed* and not read off by free odds. A restless kind cannot make itself sure, since it was fresh with chance q like any other.

**How long can a kind go on?** A group of kinds that gets the share Φ of the fresh draws goes on with chance at most 0.64 + 0.36Φ, wherever the kinds are well apart. If Φ is small, that is 2.8 windows on average, and one in a hundred spells outlasts a second. If Φ is large, the place itself says "he does this often". That is held.

**Is it as loose as the rule?** Not quite. A two-valued move may keep only 0.64, where the rule would allow 0.8. This pays for T being free. If T were left out ("the same again, or fresh"), kinds could keep 0.8, but no move could have an order. The lid needs one: closing takes about a tenth of a second and opening clearly longer. *Example:* if every blink ends in one half-open window, a D without direction confuses "just closing" with "just opening" twice, about 1.4 nat per blink or 140 per recording. That would buy a place. So T stays.

### 3.4 Can the time follow from something?

**Not from the recordings.** Every D allowed at ρ\* is also allowed at a larger one. So the best score never gets worse as ρ\* grows, whatever people are like. ∎ A learned ρ\* runs to one, and faces hold themselves again. In full view, "the last look carries it" and "a place carries it" can foretell the same.

**Not from the places.** A natural idea: *no small move may outlast the quickest place.* Then no number is chosen. But training can slow all its places and so buy D a longer memory. A smile of thirty seconds then needs no place, as long as every place stays longer. ∎ The border would follow the score and not the meaning.

**It can be the same choice as one already made.** ξ gathers "the last 0.8 s". This is what one person's rates may hear of the other as happening *just now*. Let D's memory be that same *just now*. At ρ\* = 0.8, a sixth is left at the end of ξ (0.8⁸ = 0.17). So one span is chosen, once: *what is still going on when "just now" has passed must be held by something.*

There is a reason for this size, though it is no derivation. Rates hear ξ. Something shorter is over before it can have moved the other by more than a passing push. Something longer can be met and answered while it stands. If she shows it, something in her should know it.

**How much hangs on the number?** Little for what clearly lasts, more near the border. Where a kind must foretell a look that truly goes on with chance k, it loses at least

> k·ln(k/0.64) + (1 − k)·ln((1 − k)/0.36) nat per window, and nothing if k is below 0.64. ∎

| lasts on average | 0.28 s | 0.5 s | 1 s | 2 s | 4 s | 30 s |
|---|---|---|---|---|---|---|
| a place earns up to, per window | 0 | 0.06 | 0.18 | 0.28 | 0.34 | 0.43 |

It begins at zero and rises gently. There is no cliff at a second that people would have to respect. With ρ\* = 0.87 the 2-second entry is 0.14 instead of 0.28, and the 30-second entry stays large.

### 3.5 What this takes from the places

A plain look can also be carried by drift. That costs ½(0.2Δ)² = 0.02Δ² per window, with Δ counted in widths of one window's fresh scatter. So a place earns at most **the smaller of the table and 0.02Δ².** The table counts from Δ ≈ 4.7 on; at Δ = 3 the cap is 0.18.

| *Example*, four minutes | Held windows | A place earns up to |
|---|---|---|
| a hundred blinks, quick mouth shapes | – | **0** |
| twenty smiles of 2 s | 400 | 110 nat |
| one smile of 30 s | 300 | 130 |
| fifty glances away of 2 s, if gaze is measured | 1,000 | **280** |
| a head tilted for a minute | 600 | **260** |
| a half-plain mood through the whole recording (CCFJ2) | 2,400 | 65 |

- **Blinks.** They cost no place. The floor charges for them and the leash runs out of room for them; here, as with the pinned average, they are free.
- **Brief smiles.** They now want a place, and should. A 2-second smile is mostly an answer to someone, and L acts only on places. They do **not** compete with long smiles: *what costs places is the number of different looks, not of occasions.* Both are the same place, and another part, through n, makes it one that is left soon or late.
- **Restless spells** cost no new place either. A place leans the fresh draws towards restless kinds through its ninth number, and that lasts as long as the place.
- **Gazes and tilted heads are the trouble.** They are plain and frequent, and five directions fill one part of four. They will be learned *before* moods. If they mean nothing, a quarter of her inner state is spent on where a head points.

**What to do about it.** I would exempt nothing beforehand. To say "a tilted head shows nothing" is a law about people, and a sunk head is a good counterexample. But there is a sign after training: *a part whose places differ along head and gaze only, and which L, n and ν pass by.* It is held and touches nothing. Then the drift directions that move only those numbers can be freed from ρ\*. If no kind touches those numbers, by offset or by width, the rest keeps its promise exactly (§3.2), since independent things do not lend each other memory.

### 3.6 Who else can carry a look?

The rule of §3.2 closes D. Three other roads remain, and "nothing lasts without a place" is true only with them named.
- **The resting face b.** A long mood can be booked there, in recordings and for him. She has no such road (FK2).
- **The other person.** Her smile moves him, his moves her. Each step goes through a place, so this is held.
- **The scene η.** It stands still through a recording, and in living it is not her.

*Does it hold while he simply sits there?* Yes. The rule speaks of one held place at a time, and share that flows between places brings its own C_s with it. A look of his that goes on moves her guess about him, instead of explaining itself.

*State or law?* D's memory fades by a fixed share in every window. It is neither.

## 4. Training data and objective

**Data and objective** are the brief's: single Seamless Interaction recordings, both people in view, CCFB2's equation in CCFD2's chained form, one of the two by lot in her seat. Nothing is rewarded for holding.

**Order.** D is paid from the first window, by hundreds of nats: resting face, G, κ, the kinds. Kinds and T come before the places open, so a blink finds its home first (CCFI2 showed that a place would otherwise start ahead). Then what is plain and lasts over a second is paid in every window, by the square, because D *cannot* say it. Gazes and smiles will come first, half-plain moods later.

**Would training go round the rule?** Inside D it cannot, since §3.3 holds for every setting. It will press against the limit: I expect several κ at 0.8 and T near "the same again". That is no failure. It shows which directions want places, and could be read as such.

**What the objective pays for** beyond a portrait and a slow graded state: a look that goes on tells which place he is in, and the place then changes what the partner's next look does. The better score of D alone is, as in FI1, no evidence for a state.

**A real absence, in one sentence:** D plays no part in it, because he shows nothing, and what goes on is held by places and lasting numbers at a speed nothing here teaches.

**Removal (Principle 5).** *Without the limit* she can go on smiling although no part of her holds a smile, and taking the place away does not end the smile.

## 5. How it differs

- **Attention** can copy any earlier look for as long as it is in reach. It has no bound that covers every feature.
- **State-space models.** A linear one with bells and independent directions keeps this rule when every rate is below ρ\*. A gated or switching one does not, for the reason in §3.1: its gate reads what it gates. *D here is a small switching model whose switch is thrown away after each window and may never be sure.*
- **Memory networks** store looks. Here the limit is on what a look may do without being stored.
- **The brief's D** with a pinned average can hold unrest and togetherness. This one cannot, and it can say order among small moves, which the other can say only through free odds.

**Relatives, plainly.** The parts are known.
- Maximal correlation as a measure of how fast a chain forgets is textbook matter ("ρ-mixing"; Bradley's survey). A fresh draw with a fixed chance is Doeblin's old condition.
- Autoregressive hidden Markov models are the nearest model: slow states over a carry-over. Their usual cure is to make the *states* sticky. I found nobody limiting the *carry-over* so that the state must do the work.
- **Nearest in purpose:** decoders with a short view, so that a latent must hold what is global (Chen and others 2017, in FI1), and *δ-VAE* (Razavi and others 2019), which forces a least amount of information into the latent. The first limits how far back a decoder *sees*. As §3.1 shows, a view of one look is already enough to hold a smile for ever. What matters is how much of that look may be passed on.

**What may be new,** in small steps: the rule as a definition of *held*; that limits on the average, the odds or the distance each leave a way round; a D that obeys by form for every setting. I searched once per topic, so this is weak.

## 6. What could no training result ever show, because this forbids it?

| Forbidden | Kind |
|---|---|
| that a look, or a way of being restless, goes on past about a second with nothing held | **form, on purpose:** our meaning of *held* |
| that the right border is another one than ρ\* | **form.** Full view cannot test it (§3.4) |
| that a two-valued small move keeps more than 0.64 per window | **form,** a little stricter than the rule needs |
| that a place changes how small moves *follow* each other | **law:** T reads no place. The place reaches the kinds only through the fresh draws, which are 36 % of all. q may be learned upwards from there |
| that people have small moves of their own | **law,** as in the brief |
| that two kinds happen at once, a blink within a passing mouth shape | **size:** it takes a kind for the pair. By §3.2 kinds for eyes and mouth could run side by side without loosening the rule. I do not take it, since it is longer |

## 7. Verdict

- **This changes the operation,** inside D only: three equations, six assignments, 625 shares. The pinned average, the free odds on the last look and the odds for "no last look" go. T, G and one sentence come. It is about as long as before.
- **If it is found too long,** keep the brief's D and add its smallest repair: CCFJ3's condition with the widths counted in. That is safe, but it forbids more than it must, and the sum over numbers would soon leave no room for kinds.
- **What stays true whatever is taken:** pinning the average is not enough.

**The main doubt.** Twenty places may go to where heads and eyes point. The rule makes lasting looks need a place. It cannot make them *worth* one.

**Open**
1. Whether real small moves fit in 0.64 per window. A passing mouth shape probably does; a slow nod may not.
2. How plainly real gazes and tilts stand out. All figures here are upper bounds from examples.
3. The bound of §3.3 is on correlation over the usual run of looks. How a very unusual face fades step by step I have shown only roughly.
4. Whether a place that takes both brief and long smiles learns to leave late by n, or whether training spends a second place on it.

## Sources and what was read

**In the repository, in full:** the common instructions, brief.md (Goal, Principles, foundations up to the rules for files), problem-core-operation.md, the FK brief, Reports 160 (in part) and 161, the three critiques of round FJ, FI1, CCFB2 §1.3, CCFD2 §2.0. **In part:** CCFI2 (§2 on FI1, §4c, §5), seamless-interaction.md, CCFG2 and CCFH2 §2.0. **Not read:** the six FJ designs themselves, FI2 to FI6, CCFE2, earlier rounds (some used Dobrushin's and Doeblin's conditions for other purposes), the other files of this round.

**On the web, search extracts only; no paper was read, in full or as an abstract page:** [Razavi and others 2019](https://arxiv.org/abs/1901.03416); [Lamoureux and Lastrapes 1990](https://ideas.repec.org/a/bes/jnlbes/v8y1990i2p225-34.html); [Bradley's survey of mixing](https://arxiv.org/abs/math/0511078) (I could not open its text); [reversible chains and ρ-mixing](https://arxiv.org/pdf/1910.01495); [Schmidt and Cohn 2001](https://sites.pitt.edu/~jeffcohn/biblio/SchmidtCohn2001.pdf) (spontaneous smiles of 0.67 to 4 s); [Rogers and others 2018](https://pubmed.ncbi.nlm.nih.gov/29523822/) (mutual gaze, 2.2 s on average); [Sforza and others 2008](https://pubmed.ncbi.nlm.nih.gov/18565090/) (lids close 40 to 47 % faster than they open). **From memory:** that the maximal correlation of a two-dimensional bell is its ordinary correlation, ARCH, Doeblin's condition. The rule for independent pairs is proved above.

**Rough:** the 100 seconds in §3.1; the 140 nat for a blink without direction; every figure in §3.5, which assumes looks well apart and a place that is known.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
